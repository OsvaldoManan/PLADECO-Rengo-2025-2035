# -*- coding: utf-8 -*-
"""Arma inteligencia/perfiles.json, unidades.json y atlas.json a partir de archivos del repositorio. No descarga nada.
Uso: python3 datos.py
Reglas: dato ausente = null (nunca 0). Una suma con datos reservados del INE informa cuánta población cubre.
Unidad vecinal: lo que cae dentro del límite del ministerio. Localidad censal: suma de sus manzanas y entidades; los puntos
se cuentan a 2 km o menos del centro de su población, porque la localidad no tiene un límite publicado."""
import json, os, re, math, collections
import numpy as np
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(A); N = '07_Maqueta_3D/datos/nuevas/'
HOY = '2026-12-28'; KX, KY = 91.9, 110.9
def j(f): return json.load(open(os.path.join(P, f), encoding='utf-8'))
def pols(g):
    return g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
def enr(p, r):
    c = False
    for a, d in zip(r, r[1:]+r[:1]):
        if (a[1] > p[1]) != (d[1] > p[1]) and p[0] < (d[0]-a[0])*(p[1]-a[1])/(d[1]-a[1])+a[0]: c = not c
    return c
def en(p, g): return any(enr(p, q[0]) and not any(enr(p, h) for h in q[1:]) for q in pols(g))
def cen(r):
    S = X = Y = 0; ox, oy = r[0][:2]
    for a, c in zip(r, r[1:]):
        x, y, z, w = a[0]-ox, a[1]-oy, c[0]-ox, c[1]-oy; k = x*w-z*y; S += k; X += (x+z)*k; Y += (y+w)*k
    return (S/2, ox+X/3/S, oy+Y/3/S) if S else (0, ox, oy)
def centro(g):
    q = max(pols(g), key=lambda q: abs(cen(q[0])[0]))[0]; return cen(q)[1:]
def area(g): return sum(abs(cen(q[0])[0])-sum(abs(cen(h)[0]) for h in q[1:]) for q in pols(g))*KX*KY
def km(a, b): return math.hypot((a[0]-b[0])*KX, (a[1]-b[1])*KY)
def pts(f, cond=lambda p: True):
    o = []
    for x in j(f)['features']:
        g = x['geometry']
        if not g or not cond(x['properties']): continue
        if g['type'] == 'Point': o.append((g['coordinates'][:2], x['properties']))
        elif g['type'] == 'MultiPoint': o.append((g['coordinates'][0][:2], x['properties']))
    return o
def masa(xs): return np.array([p[0] for p in xs]) if xs else np.zeros((0, 2))
def cerca(p, a): return float(np.min(np.hypot((a[:, 0]-p[0])*KX, (a[:, 1]-p[1])*KY)))*1000 if len(a) else None

class Raster:
    def __init__(s, png, meta): s.a = np.array(Image.open(os.path.join(P, png))); s.m = j(meta); s.h, s.w = s.a.shape[:2]
    def bajo(s, g):
        """valores de las celdas cuyo centro cae dentro de la geometría (o la celda del centro si es muy chica)"""
        m = s.m; fx = s.w/(m['este']-m['oeste']); fy = s.h/(m['norte']-m['sur'])
        T = lambda c: ((c[0]-m['oeste'])*fx, (m['norte']-c[1])*fy)
        R = [[[T(c) for c in r] for r in q] for q in pols(g)]
        xs = [c[0] for q in R for c in q[0]]; ys = [c[1] for q in R for c in q[0]]
        x0, x1 = max(0, int(min(xs))), min(s.w, int(max(xs))+2); y0, y1 = max(0, int(min(ys))), min(s.h, int(max(ys))+2)
        if x1 <= x0 or y1 <= y0: return np.array([])
        im = Image.new('1', (x1-x0, y1-y0)); d = ImageDraw.Draw(im)
        for q in R:
            d.polygon([(a-x0-.5, b-y0-.5) for a, b in q[0]], fill=1)
            for h in q[1:]: d.polygon([(a-x0-.5, b-y0-.5) for a, b in h], fill=0)
        v = s.a[y0:y1, x0:x1][np.array(im)]
        if not len(v):
            a, b = T(centro(g)); v = s.a[int(min(max(b, 0), s.h-1)):, int(min(max(a, 0), s.w-1)):][:1, :1].ravel()
        return v

UVG = {f['properties']['uv']: f['geometry'] for f in j(N+'instituciones/unidades_vecinales.geojson')['features']}
CAT = j('nucleo/territorios.json')['entidades']
UV = [e for e in CAT if e['tipo'] == 'unidad vecinal']; LOC = [e for e in CAT if e['tipo'] == 'localidad censal']
cod = {e['codigo_ministerio']: e['id'] for e in UV}
def uvde(p):
    h = [k for k, g in UVG.items() if en(p, g)]; return cod.get(h[0]) if len(h) == 1 else None

temp = Raster(N+'tiempo/calor_superficie_verano.png', N+'tiempo/calor_superficie_verano.json')
cob = Raster(N+'naturaleza/cobertura_suelo_10m.png', N+'naturaleza/cobertura_suelo_10m.json')
edi = Raster(N+'tiempo/edificios_2016_2023.png', N+'tiempo/edificios_2016_2023.json')
arb = Raster(N+'tiempo/perdida_arboles.png', N+'tiempo/perdida_arboles.json')
CL = [m for m in j(N+'instituciones/red_salud_emergencia.geojson')['features']]
SAL = pts(N+'instituciones/red_salud_emergencia.geojson', lambda p: p.get('dependencia') in ('Municipal', 'Servicio de Salud'))
EMER = pts(N+'instituciones/red_salud_emergencia.geojson', lambda p: p['tipo'] in ('Bomberos', 'SAMU'))
PAR = pts(N+'ciudad/transporte_publico.geojson'); FAR = pts(N+'ciudad/farmacias.geojson'); JAR = pts(N+'ciudad/jardines_infantiles.geojson')
RECI = pts(N+'ciudad/puntos_reciclaje.geojson'); PC = pts(N+'instituciones/puntos_criticos_invierno_2026.geojson')
AV = [(centro(f['geometry']), f['properties'], f['geometry']) for f in j(N+'instituciones/areas_verdes.geojson')['features']]
AVV = np.array([c[:2] for f in AV for q in pols(f[2]) for c in q[0]])
EDU = [((e['lo'], e['la']), e) for e in j('educacion-rengo.json')['est'] if e['la']]
SIN = [((s['lo'], s['la']), s) for s in j('seguridad-vial.json')['points']]
RIES = [(f['properties'], f['geometry']) for f in j('07_Maqueta_3D/datos/pri_riesgo_minvu.geojson')['features']]
INU = [f['geometry'] for f in j(N+'instituciones/inundacion_2023.geojson')['features']]
HOSP = pts(N+'instituciones/tiempo_hospital.geojson'); BR = j('brechas-manzanas.json')['features']; MB = j('mbht-manzanas.json')
INV = j('prioridad-inversion.json')['proyectos']; POLS = j('calor-mayores.json')['pol']
MAN = j('censo2024-manzanas.json')['features']; DEF = j(N+'instituciones/deficit_habitacional_2024.geojson')['features']
IESP = [((float(m[1]), float(m[0])), m[2]) for m in ()]
s = open(os.path.join(P, 'index.html'), encoding='utf-8').read()
b = s[s.index('var ICT_ESPACIOS=['):]; b = b[:b.index('\n];')]
ESP = [((float(m[2]), float(m[1])), m[0]) for m in re.findall(r'estado:"([^"]+)",lat:([-\d.]+),lng:([-\d.]+)', b)]
ICPL = {m[0]: float(m[1]) for m in re.findall(r"\{loc:'([^']+)',lat:[-\d.]+,lng:[-\d.]+,pob:\d+,icp:([\d.]+)", s)}

def veg(v): return round(100*float(np.isin(v, (10, 20, 30, 40)).mean()), 1) if len(v) else None
def tmp(v):
    v = v[v > 0]; return round(float(v.mean())/4, 1) if len(v) else None

# ── unidades del Censo 2024 (manzanas y entidades rurales) ─────────────────
deff = [(centro(f['geometry']), f['properties']['viviendas']) for f in DEF]; DA = np.array([d[0] for d in deff])
sp, pp, ap = masa(SAL), masa(PAR), np.array([e[0] for e in EDU]); U = []
for f in MAN:
    p, g = f['properties'], f['geometry']; v = p.get('v') or []
    if not v or not v[0] or v[0] < 0: continue
    c = centro(g); d = lambda i: v[i] if v[i] is not None and v[i] >= 0 else None
    k = POLS.get(p['id']); i = int(np.argmin(np.hypot((DA[:, 0]-c[0])*KX, (DA[:, 1]-c[1])*KY)))
    U.append({'id': p['id'], 't': p['t'], 'loc': p.get('loc'), 'ent': p.get('ent'), 'uv': uvde(c), 'c': [round(c[0], 5), round(c[1], 5)], 'per': v[0], 'n013': d(1), 'n60': d(2), 'mig': d(3), 'hog': d(4), 'viv': d(5), 'esc': d(6), 'p18': d(7), 'ocu': d(8), 'pet': d(9),
        'hac': d(10), 'vpmp': d(11), 'int': d(12), 'agua': d(13), 'ha': p.get('ha'), 'dsal': k[0] if k else round(cerca(c, sp)), 'dpar': round(cerca(c, pp)), 'dver': round(cerca(c, AVV)), 'dedu': round(cerca(c, ap)),
        'temp': tmp(temp.bajo(g)), 'veg': veg(cob.bajo(g)), 'ries': int(any(en(c, r[1]) for r in RIES)), 'inu': int(any(en(c, g2) for g2 in INU)),
        'def': deff[i][1] if km(deff[i][0], c) < .02 else None, 'sin': 0})
print('unidades', len(U), 'personas', sum(u['per'] for u in U), 'sin UV', sum(u['per'] for u in U if not u['uv']))

def suma(l, k): v = [u[k] for u in l if u[k] is not None]; return sum(v) if v else None
def razon(l, a, b, f=100):
    v = [(u[a], u[b]) for u in l if u[a] is not None and u[b]]; s = sum(x[1] for x in v)
    return round(f*sum(x[0] for x in v)/s, 1) if s else None
def media(l, k, w):
    v = [(u[k], u[w]) for u in l if u[k] is not None and u[w]]; s = sum(x[1] for x in v); return round(sum(a*b for a, b in v)/s, 1) if s else None
def parte(l, cond, w='per'):
    s = sum(u[w] or 0 for u in l); return round(100*sum(u[w] or 0 for u in l if cond(u))/s, 1) if s else None
ZO = j('censo2024-manzanas.json')['zonas']
def migra(l, zona=None):
    '''El INE reserva los conteos bajos: si solo se suman las manzanas con dato, el porcentaje sale inflado. Se usa el total oficial donde
    existe (comuna y tres zonas urbanas); en el resto se exige que el dato cubra al menos 90 % de la población.'''
    if zona: v = ZO[zona]['v']; return round(100*v[3]/v[0], 1)
    s = sum(u['per'] for u in l); return razon(l, 'mig', 'per') if s and sum(u['per'] for u in l if u['mig'] is not None)/s >= .9 else None
def urbanas(l):
    '''El catastro de áreas verdes solo cubre zonas urbanas: devuelve las manzanas urbanas, o nada si son menos de la mitad de la población.'''
    m = [u for u in l if u['t'] == 'm']; s = sum(u['per'] for u in l); return m if s and sum(u['per'] for u in m)/s >= .5 else []
def perfil(e, l, dentro, g=None):
    per = suma(l, 'per') or 0; q = {}; um = urbanas(l) if e else [u for u in l if u['t'] == 'm']; pu = sum(u['per'] for u in um)
    q['per'] = per; q['hog'] = suma(l, 'hog'); q['viv'] = suma(l, 'viv')
    for k, a, b in (('p013', 'n013', 'per'), ('p60', 'n60', 'per'), ('pocu', 'ocu', 'pet'), ('phac', 'hac', 'vpmp'), ('pint', 'int', 'vpmp'), ('pagua', 'agua', 'vpmp')): q[k] = razon(l, a, b)
    q['pmig'] = migra(l, None if e and e['nombre'] not in ZO or e and e['tipo'] == 'unidad vecinal' else e['nombre'] if e else 'comuna')
    q['n013'] = suma(l, 'n013'); q['n60'] = suma(l, 'n60'); q['esc'] = media(l, 'esc', 'p18'); q['def'] = suma(l, 'def')
    q['cob'] = round(100*sum(u['per'] for u in l if u['n60'] is not None)/per, 1) if per else None
    if g: q['km2'] = round(area(g), 2); q['dens'] = round(per/q['km2'], 1)
    q['dsal'] = round(media(l, 'dsal', 'per')) if per else None; q['p60lejos'] = parte(l, lambda u: u['dsal'] > 1500, 'n60')
    q['ppar'] = parte(l, lambda u: u['dpar'] <= 800); q['pver'] = parte(um, lambda u: u['dver'] <= 500) if um else None
    q['pries'] = parte(l, lambda u: u['ries']); q['pinu'] = parte(l, lambda u: u['inu'])
    q['temp'] = media(l, 'temp', 'per'); q['veg'] = veg(cob.bajo(g)) if g else None
    if g:
        v = edi.bajo(g); q['edn'] = round(100*float((v > 1).sum())/float((v > 0).sum()), 1) if (v > 0).sum() else None
        av = sum(x[1].get('m2') or 0 for x in AV if en(x[0], g)); q['m2ver'] = round(av/pu, 1) if pu else None
        q['nver'] = sum(1 for x in AV if en(x[0], g)) if um else None
    q['nesp'] = sum(1 for x in ESP if dentro(x[0])); q['espm'] = sum(1 for x in ESP if dentro(x[0]) and re.match('Defic|Cr', x[1]))
    for k, L in (('nsal', SAL), ('neme', EMER), ('npar', PAR), ('nfar', FAR), ('njar', JAR), ('nrec', RECI), ('npc', PC), ('nedu', EDU), ('nsin', SIN)): q[k] = sum(1 for x in L if dentro(x[0]))
    q['nsinh'] = sum(1 for x in SIN if dentro(x[0]) and x[1]['s'] > 0); q['mat'] = sum((x[1]['m'][-1] or 0) for x in EDU if dentro(x[0]))
    if q['nedu'] == 0: q['mat'] = None
    return q
def cercade(e): c = (e['lng'], e['lat']); return lambda p: km(p, c) <= 2
def ponder(fs, val, w='pob'):
    v = [(f[val], f[w]) for f in fs if f.get(val) is not None and f.get(w)]; s = sum(x[1] for x in v); return round(sum(a*b for a, b in v)/s, 3) if s else None
br = [dict(f['properties'], uv=uvde(f['properties']['xy'])) for f in BR]
mu = {}
for f in MB['features']:
    for i in f['properties'].get('un', []): mu[i] = f['properties']
mb = [dict(u, loc=mu[i]['loc'], uv=uvde(mu[i]['xy'])) for i, u in enumerate(MB['unidades']) if i in mu]
T = {}
for e in UV:
    g = UVG[e['codigo_ministerio']]; l = [u for u in U if u['uv'] == e['id']]; q = perfil(e, l, lambda p, g=g: en(p, g), g)
    q['icp'] = ponder([x for x in br if x['uv'] == e['id']], 'icp'); q['bht'] = ponder([x for x in mb if x['uv'] == e['id']], 'bht')
    h = [x[1] for x in HOSP if en(x[0], g) and x[1]['personas']]; q['thos'] = ponder(h, 'minutos', 'personas') if h else None
    q['inv'] = q['ninv'] = None; T[e['id']] = q
for e in LOC:
    l = [u for u in U if u['loc'] == e['nombre']]; q = perfil(e, l, cercade(e))
    q['icp'] = ICPL.get(e['nombre']); q['bht'] = ponder([x for x in mb if x['loc'] == e['nombre']], 'bht')
    h = [x[1] for x in HOSP if x[1].get('localidad') == e['nombre'] and x[1]['personas']]; q['thos'] = ponder(h, 'minutos', 'personas') if h else None
    iv = [x for x in INV if x['l'] == e['nombre']]; q['ninv'] = len(iv); q['inv'] = sum(x['m'] or 0 for x in iv) if iv else None
    q['invf'] = sum(x['m'] or 0 for x in iv if x['f']) if iv else None; T[e['id']] = q
com = perfil(None, U, lambda p: True)
com.update(icp=ponder(br, 'icp'), bht=ponder([dict(u) for u in MB['unidades']], 'bht'), thos=ponder([x[1] for x in HOSP if x[1]['personas']], 'minutos', 'personas'), ninv=len(INV), inv=sum(x['m'] or 0 for x in INV), km2=None, dens=None)
com['per'] = 63620; com['hog'] = 22338; com['viv'] = 25124; com['n013'] = 11220; com['n60'] = 12523   # totales oficiales de la comuna, no la suma ubicada
T['comuna'] = com
for t in T.values():
    for k in list(t):
        if isinstance(t[k], float) and math.isnan(t[k]): t[k] = None

C24 = 'INE, Censo de Población y Vivienda 2024'; CP = ' Cálculo del portal.'
# clave: [nombre, unidad, tema, sentido (1 = más es peor, -1 = más es mejor, 0 = descriptivo), fuente, fecha, método, clase, decimales, tipo]
IND = {
 'per': ['Población', 'personas', 'Población', 0, C24, '2024', 'Personas censadas.', 'oficial', 0, 'n'],
 'hog': ['Hogares', 'hogares', 'Población', 0, C24, '2024', 'Hogares censados.', 'oficial', 0, 'n'],
 'viv': ['Viviendas', 'viviendas', 'Población', 0, C24, '2024', 'Viviendas particulares.', 'oficial', 0, 'n'],
 'km2': ['Superficie', 'km²', 'Población', 0, 'Ministerio de Desarrollo Social y Familia', 'sin fecha declarada', 'Área del límite publicado.'+CP, 'propia', 2, 'n'],
 'dens': ['Densidad', 'personas por km²', 'Población', 0, C24+', y límite del Ministerio de Desarrollo Social', '2024', 'Personas divididas por la superficie.'+CP, 'propia', 0, 'r'],
 'n013': ['Niñas y niños de 0 a 13 años', 'personas', 'Población', 0, C24, '2024', 'Suma de manzanas y entidades sin reserva estadística.', 'oficial', 0, 'n'],
 'n60': ['Personas de 60 años o más', 'personas', 'Población', 0, C24, '2024', 'Suma de manzanas y entidades sin reserva estadística.', 'oficial', 0, 'n'],
 'p013': ['Niñas y niños de 0 a 13 años', '% de la población', 'Población', 0, C24, '2024', 'Porcentaje sobre la población con dato.'+CP, 'propia', 1, 'p'],
 'p60': ['Personas de 60 años o más', '% de la población', 'Población', 0, C24, '2024', 'Porcentaje sobre la población con dato.'+CP, 'propia', 1, 'p'],
 'pmig': ['Personas nacidas en otro país', '% de la población', 'Población', 0, C24, '2024', 'En la comuna y en las zonas urbanas de Rengo, Rosario y Esmeralda es el total del INE. En los demás lugares se muestra solo si el dato cubre al 90 % de la población, porque el INE reserva los conteos bajos.'+CP, 'propia', 1, 'p'],
 'icp': ['Índice compuesto de vulnerabilidad', 'de 0 a 1, más alto es más vulnerable', 'Vulnerabilidad', 1, 'PLADECO, estudio de vulnerabilidad con datos del Censo 2024', '2024', 'En las localidades es el valor del estudio. En las unidades vecinales es el promedio de sus manzanas y entidades, ponderado por población, calculado por el portal.', 'propia', 3, 'i'],
 'bht': ['Bienestar humano territorial', 'de 0 a 1, más alto es mejor', 'Vulnerabilidad', -1, 'Centro de Inteligencia Territorial, Universidad Adolfo Ibáñez', 'planillas sin fecha registrada', 'Promedio ponderado por población de las manzanas y entidades evaluadas.'+CP, 'propia', 3, 'i'],
 'phac': ['Viviendas hacinadas', '% de las viviendas ocupadas', 'Vivienda', 1, C24, '2024', 'Porcentaje sobre viviendas ocupadas con moradores presentes.'+CP, 'propia', 1, 'p'],
 'pagua': ['Viviendas con agua de la red pública', '% de las viviendas ocupadas', 'Vivienda', -1, C24, '2024', 'Porcentaje sobre viviendas ocupadas con moradores presentes.'+CP, 'propia', 1, 'p'],
 'def': ['Viviendas que faltan', 'viviendas', 'Vivienda', 1, 'Ministerio de Vivienda y Urbanismo, déficit habitacional cuantitativo', '2024', 'Suma de manzanas y entidades.', 'oficial', 0, 'n'],
 'esc': ['Años de estudio', 'años promedio, 18 años o más', 'Educación', -1, C24, '2024', 'Promedio ponderado por personas adultas.'+CP, 'propia', 1, 'i'],
 'pint': ['Viviendas con internet', '% de las viviendas ocupadas', 'Educación', -1, C24, '2024', 'Porcentaje sobre viviendas ocupadas con moradores presentes.'+CP, 'propia', 1, 'p'],
 'nedu': ['Establecimientos educacionales', 'establecimientos', 'Educación', 0, 'Ministerio de Educación, Directorio Oficial 2026', '2026', 'Conteo de puntos.', 'propia', 0, 'n'],
 'mat': ['Matrícula', 'estudiantes', 'Educación', 0, 'Ministerio de Educación', '30 de abril de 2026', 'Suma de los establecimientos ubicados en el territorio. No todos sus estudiantes viven ahí.', 'propia', 0, 'n'],
 'njar': ['Jardines infantiles', 'jardines', 'Educación', 0, 'Ministerio de Educación', 'matrícula 2025, ubicación 2021', 'Conteo de puntos. JUNJI e Integra.', 'propia', 0, 'n'],
 'nsal': ['Establecimientos públicos de salud', 'establecimientos', 'Salud', 0, 'Ministerio de Salud', 'junio de 2026', 'Conteo de puntos.', 'propia', 0, 'n'],
 'dsal': ['Distancia al centro público de salud más cercano', 'metros en línea recta, promedio por persona', 'Salud', 1, C24+' y Ministerio de Salud', '2024 y 2026', 'Distancia lineal desde el centro de cada manzana o entidad. No es un tiempo de viaje.'+CP, 'propia', 0, 'i'],
 'p60lejos': ['Personas mayores a más de 1,5 km de un centro público de salud', '% de las personas de 60 años o más', 'Salud', 1, C24+' y Ministerio de Salud', '2024 y 2026', 'Distancia en línea recta.'+CP, 'propia', 1, 'p'],
 'thos': ['Tiempo al hospital más cercano', 'minutos', 'Salud', 1, 'Ministerio de Salud', '2025', 'Promedio ponderado por personas. La fuente no explica el medio de transporte.', 'propia', 0, 'i'],
 'nfar': ['Farmacias', 'farmacias', 'Salud', 0, 'Ministerio de Salud y OpenStreetMap', 'diciembre de 2026', 'Conteo de puntos.', 'propia', 0, 'n'],
 'neme': ['Cuarteles de bomberos y SAMU', 'recintos', 'Seguridad', 0, 'Ministerio de Salud', '2023 a 2026', 'Conteo de puntos.', 'propia', 0, 'n'],
 'nsin': ['Accidentes de tránsito', 'accidentes entre 2020 y 2024', 'Seguridad', 1, 'CONASET y Carabineros de Chile', '2020 a 2024', 'Conteo de puntos con ubicación.', 'propia', 0, 'n'],
 'nsinh': ['Accidentes con personas heridas o fallecidas', 'accidentes entre 2020 y 2024', 'Seguridad', 1, 'CONASET y Carabineros de Chile', '2020 a 2024', 'Conteo de puntos con ubicación.', 'propia', 0, 'n'],
 'npar': ['Paraderos y estaciones', 'puntos', 'Movilidad', 0, 'OpenStreetMap', 'diciembre de 2026', 'Conteo de puntos. El registro es colaborativo y puede faltar alguno.', 'propia', 0, 'n'],
 'ppar': ['Personas a 800 m o menos de un paradero', '% de la población', 'Movilidad', -1, C24+' y OpenStreetMap', '2024 y 2026', 'Distancia en línea recta. No informa frecuencia ni horarios.'+CP, 'propia', 1, 'p'],
 'temp': ['Temperatura del suelo en verano', '°C, promedio por persona', 'Medio ambiente', 1, 'USGS y NASA, Landsat 8 y 9', 'veranos de 2022, 2023, 2025 y 2026', 'Mediana de 18 imágenes, cerca de las 11:30. Es el suelo, no el aire.'+CP, 'estimacion', 1, 'i'],
 'veg': ['Suelo con vegetación o cultivos', '% de la superficie', 'Medio ambiente', -1, 'Agencia Espacial Europea, WorldCover', '2021', 'Clases árboles, matorral, pradera y cultivos, en celdas de 10 m.'+CP, 'estimacion', 1, 'p'],
 'pries': ['Personas en zonas de riesgo del plan intercomunal', '% de la población', 'Medio ambiente', 1, 'Ministerio de Vivienda y Urbanismo, Plan Regulador Intercomunal Río Claro', 'instrumento vigente', 'Manzanas y entidades cuyo centro cae en la zona. Que un lugar no esté marcado no significa que no tenga riesgo.'+CP, 'propia', 1, 'p'],
 'npc': ['Puntos críticos de invierno', 'puntos', 'Medio ambiente', 1, 'Capa publicada por el Ministerio de Salud', 'julio de 2026', 'Conteo de puntos.', 'propia', 0, 'n'],
 'nrec': ['Puntos de reciclaje', 'puntos', 'Medio ambiente', 0, 'Ministerio del Medio Ambiente', 'diciembre de 2026', 'Conteo de puntos.', 'propia', 0, 'n'],
 'nesp': ['Espacios públicos catastrados', 'espacios', 'Espacios públicos', 0, 'SECPLAC, catastro de espacios públicos', 'abril de 2026', 'Conteo de puntos.', 'municipal', 0, 'n'],
 'espm': ['Espacios públicos en estado deficiente o crítico', 'espacios', 'Espacios públicos', 1, 'SECPLAC, catastro de espacios públicos', 'abril de 2026', 'Conteo de puntos.', 'municipal', 0, 'n'],
 'nver': ['Plazas y áreas verdes', 'áreas', 'Espacios públicos', 0, 'Ministerio de Vivienda y Urbanismo', 'cargado en 2020', 'Conteo de áreas. El catastro cubre solo zonas urbanas: en los lugares con mayoría de población rural no hay dato.', 'propia', 0, 'n'],
 'm2ver': ['Áreas verdes por habitante urbano', 'm² por habitante de zona urbana', 'Espacios públicos', -1, 'Ministerio de Vivienda y Urbanismo, y '+C24, '2020 y 2024', 'Superficie de áreas verdes dividida por la población de las manzanas urbanas. El catastro cubre solo zonas urbanas.'+CP, 'propia', 1, 'r'],
 'pver': ['Personas de zona urbana a 500 m o menos de un área verde', '% de la población urbana', 'Espacios públicos', -1, 'Ministerio de Vivienda y Urbanismo, y '+C24, '2020 y 2024', 'Distancia en línea recta al borde del área. Considera solo manzanas urbanas, porque el catastro no cubre el campo.'+CP, 'propia', 1, 'p'],
 'ninv': ['Proyectos históricos asociados', 'proyectos', 'Inversión', 0, 'Banco Integrado de Proyectos', '1997 a 2026', 'Proyectos cuyo nombre identifica la localidad.'+CP, 'propia', 0, 'n'],
 'inv': ['Costo registrado de esos proyectos', 'miles de pesos de cada año', 'Inversión', 0, 'Banco Integrado de Proyectos', '1997 a 2026', 'Suma de costos registrados, sin ajustar por inflación. No es dinero gastado.'+CP, 'propia', 0, 'n'],
 'edn': ['Superficie edificada que apareció entre 2016 y 2023', '% de lo edificado en 2023', 'Crecimiento', 0, 'Google Research, Open Buildings', '2016 a 2023', 'Detección automática en imágenes de satélite.'+CP, 'estimacion', 1, 'p']}
json.dump({'actualizado': HOY, 'ind': IND, 't': T, 'nota_uv': 'Se cuenta lo que cae dentro del límite que publica el Ministerio de Desarrollo Social.', 'nota_loc': 'La población suma las manzanas y entidades de la localidad. Los puntos, como colegios o paraderos, se cuentan a 2 km o menos del centro de su población, en línea recta. Dos localidades vecinas pueden contar el mismo punto.'}, open(os.path.join(A, 'perfiles.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
K = ['id', 'uv', 'loc', 'ent', 'per', 'n013', 'n60', 'dsal', 'dpar', 'dver', 'dedu', 'temp', 'veg', 'ries', 'inu', 'def', 'phac', 'vpmp']
for u in U:
    if u['t'] != 'm': u['dver'] = None
for u in U: u['phac'] = round(100*u['hac']/u['vpmp'], 1) if u['vpmp'] and u['hac'] is not None else None
json.dump({'campos': K, 'u': [[u[k] for k in K] for u in U]}, open(os.path.join(A, 'unidades.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for i in ('uv-u09', 'loc-rosario', 'loc-apalta', 'comuna'): print(i, T[i])
