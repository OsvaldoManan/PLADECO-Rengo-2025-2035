# -*- coding: utf-8 -*-
"""Arma nucleo/territorios.json y nucleo/unidades-vecinales.geojson: el catálogo territorial único del portal.
Uso: python3 territorios.py   (lee solo archivos del repositorio; no descarga nada)
Reglas: ningún registro se corrige en silencio. Lo que decía cada módulo antes de la unificación queda en «registros_previos»."""
import json, math, os, re, zipfile, html, glob, collections, sys
A = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(A); R = os.path.dirname(P)
HOY = '2026-12-27'
KX, KY = 91.9, 110.9
def j(f): return json.load(open(os.path.join(P, f), encoding='utf-8'))
def km(a, b): return round(math.hypot((a[0]-b[0])*KY, (a[1]-b[1])*KX), 2)

# ── fuentes ────────────────────────────────────────────────────────────────
F = {
 'mun-diag': {'nombre': 'Diagnóstico de unidades vecinales: 9 urbanas y 12 rurales', 'institucion': 'Municipalidad de Rengo, SECPLAC (proceso PLADECO 2025-2035)', 'anio': 2026, 'nota': 'Catastro de unidades vecinales y conjuntos habitacionales al 2 de abril de 2026. El propio documento indica que la estructura está en proceso de actualización.'},
 'mun-plano': {'nombre': 'Rectificación cartográfica, unidades vecinales 2026 (plano PLAD-UV-2026)', 'institucion': 'Municipalidad de Rengo, SECPLAC', 'anio': 2026, 'archivo': 'Cartografía/Unidades Vecinales/UnidadesVecinales_PolígonoComuna.jpg', 'nota': 'Abril de 2026, escala 1:270.000.'},
 'mds': {'nombre': 'Unidades vecinales', 'institucion': 'Ministerio de Desarrollo Social y Familia, servidas por el Ministerio de Vivienda y Urbanismo', 'anio': None, 'url': 'https://geoide.minvu.cl/server/rest/services/Informacion_Externa/Unidades_Vecinales_con_RSH/MapServer/0', 'nota': 'La fuente no indica la fecha del dato ni trae nombres. Descargada el 27 de diciembre de 2026.'},
 'censo24': {'nombre': 'Censo de Población y Vivienda 2024, base por manzana y entidad, y cartografía censal', 'institucion': 'Instituto Nacional de Estadísticas (INE)', 'anio': 2024, 'url': 'https://www.ine.gob.cl/'},
 'portal': {'nombre': 'Registros previos del portal, sin documento de respaldo identificado', 'institucion': 'Portal PLADECO', 'anio': None}}

# ── 21 unidades vecinales: nombres del diagnóstico municipal; código del ministerio por el número del plano ──
UV = [('U01','Valle del Claro Sur','0001'),('U02','Villa Deseada','0002'),('U03','Arturo Prat','0003'),('U04','La Isla','0004'),('U05','Juan Egenau','0005'),
 ('U06','La Central','0006'),('U07','Carlos Condell','0007'),('U08','Capitán Benigno Román','0008'),('U09','Rosario (Manuel Francisco Correa)','0009'),
 ('R01','Villa del Cóbil','001R'),('R02','Río Claro - Lo Cartagena','002R'),('R03','Rinconada de Malambo','003R'),('R04','La Chimba','004R'),('R05','La Progresista','005R'),
 ('R06','El Cerrillo','006R'),('R07','Lo de Lobo','007R'),('R08','Apalta','009R'),('R09','Pueblo Hundido - Los Gomeros','010R'),('R10','Campo Lindo','011R'),
 ('R11','Camarico - Las Pataguas','012R'),('R12','Chanqueahue','013R')]
ALT = {'U03':['Arturo Pratt'],'U05':['Juan Egenau Oriente'],'U09':['Rosario Urbano','Manuel Francisco Correa'],'R01':['Villa del Cobil'],'R06':["Bernardo O'Higgins El Cerrillo",'Cerrillos'],'R07':['Lo de Lobos'],'R10':['Esmeralda (antigua UV rural 11)'],'R11':['Camarico']}
OBS = {'U09':'Pasó de rural a urbana en la estructura 2026; corresponde a la antigua UV rural 8.','R08':'El plano de abril de 2026 la numera como rural 9; el diagnóstico la renumera como rural 8.',
 'R09':'El plano la numera como rural 10; el diagnóstico, como rural 9.','R10':'El plano la numera como rural 11; el diagnóstico, como rural 10. Reúne parte de la antigua UV Esmeralda.',
 'R11':'El plano la numera como rural 12 y la llama «Camarico»; el diagnóstico, como rural 11, «Camarico - Las Pataguas».','R12':'El plano la numera como rural 13; el diagnóstico, como rural 12.',
 'U06':'El diagnóstico indica que esta unidad vecinal y sus juntas de vecinos no se encuentran activas.'}
x = zipfile.ZipFile(glob.glob(os.path.join(R, 'Fuentes', 'DIAGN*UNIDADES VECINALES*'))[0]).read('word/document.xml').decode()
t = [html.unescape(re.sub('<[^>]+>', '', p)) for p in re.findall(r'<w:p[ >].*?</w:p>', x, re.S)]
sec = [a.split(':', 1)[1] for a in t if a.startswith('Sectores que componen la UV')]
assert len(sec) == 21, len(sec)
def partir(s):
    s = re.sub(r'\s+', ' ', s).strip(' .')
    return [q.strip(' .') for q in re.split(r'\s*·\s*|\s+-\s+', s) if q.strip(' .')]

# ── geometría ──────────────────────────────────────────────────────────────
geo = {f['properties']['uv']: f['geometry'] for f in j('07_Maqueta_3D/datos/nuevas/instituciones/unidades_vecinales.geojson')['features']}
def pols(g): return g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
def enr(p, r):
    c = False
    for (a, b), (d, e) in zip(r, r[1:]):
        if (b > p[1]) != (e > p[1]) and p[0] < (d-a)*(p[1]-b)/(e-b)+a: c = not c
    return c
def en(p, g): return any(enr(p, q[0]) and not any(enr(p, h) for h in q[1:]) for q in pols(g))
def cen(r):
    S = X = Y = 0; ox, oy = r[0]
    for (a, b), (c, d) in zip(r, r[1:]):
        a -= ox; c -= ox; b -= oy; d -= oy; k = a*d-c*b; S += k; X += (a+c)*k; Y += (b+d)*k
    return (S/2, ox+X/3/S, oy+Y/3/S) if S else (0, ox, oy)
def area(g): return round(sum(abs(cen(q[0])[0]) - sum(abs(cen(h)[0]) for h in q[1:]) for q in pols(g))*KX*KY, 2)
def donde(p):
    h = [k for k, g in geo.items() if en(p, g)]
    return h[0] if len(h) == 1 else None
def simple(r, e=0.00004):
    def dp(s):
        if len(s) < 3: return s
        (a, b), (c, d) = s[0], s[-1]; L = math.hypot(c-a, d-b); m = 0; k = 0
        for i in range(1, len(s)-1):
            q = abs((c-a)*(b-s[i][1])-(a-s[i][0])*(d-b))/L if L else math.hypot(s[i][0]-a, s[i][1]-b)
            if q > m: m = q; k = i
        return dp(s[:k+1])[:-1]+dp(s[k:]) if m > e else [s[0], s[-1]]
    m = len(r)//2; o = dp(r[:m+1])[:-1]+dp(r[m:])
    return [[round(a, 5), round(b, 5)] for a, b in (o if len(o) > 3 else r)]

# ── población por superposición: centro de cada manzana o entidad del Censo 2024 sobre los límites del ministerio ──
sys.setrecursionlimit(20000)
M = j('censo2024-manzanas.json'); pob = collections.Counter(); est2 = collections.defaultdict(lambda: [0]*6); ploc = collections.defaultdict(collections.Counter); tot = 0
centro = collections.defaultdict(lambda: [0, 0, 0])
for f in M['features']:
    v = (f['properties'].get('v') or [0])[0]
    if v is None or v <= 0: continue
    q = max(pols(f['geometry']), key=lambda q: abs(cen(q[0])[0]))[0]; _, a, b = cen(q); k = donde((a, b)); tot += v
    for i, q in enumerate((1, 2, 4, 5, 12)):   # 0-13 años, 60 y más, hogares, viviendas particulares, hogares con internet
        if f['properties']['v'][q] >= 0: est2[k][i] += f['properties']['v'][q]
    pob[k] += v; ploc[f['properties'].get('loc')][k] += v
c2u = {c: i for i, _, c in UV}
print('población ubicada', tot, 'sin unidad', pob[None], 'en códigos sin nombre', pob['0011'], pob['0012'])

ent = []
for (i, n, c), s in zip(UV, sec):
    q = max(pols(geo[c]), key=lambda q: abs(cen(q[0])[0]))[0]; _, a, b = cen(q)
    ent.append({'id': 'uv-'+i.lower(), 'codigo': ('UV %d %s' % (int(i[1:]), 'urbana' if i[0] == 'U' else 'rural')), 'codigo_ministerio': c, 'nombre': n, 'nombres_alternativos': ALT.get(i, []),
     'tipo': 'unidad vecinal', 'area': 'Urbano' if i[0] == 'U' else 'Rural', 'lat': round(b, 5), 'lng': round(a, 5), 'geometria': 'uv-'+i.lower(), 'superficie_km2': area(geo[c]),
     'sectores': partir(s), 'uv': [], 'localidades': [], 'poblacion_calculada': pob[c], 'ninos_0_13': est2[c][0], 'mayores_60': est2[c][1], 'hogares': est2[c][2], 'viviendas': est2[c][3], 'fuente': ['mun-diag', 'mun-plano', 'mds'], 'anio': 2026, 'actualizado': HOY,
     'precision': 'Límite del ministerio, sin fecha declarada; el centro es el del polígono, no un punto oficial.', 'estado': 'por confirmar por la municipalidad',
     'nota': (OBS.get(i, '')+' ' if i in OBS else '')+'Nombre y número según el diagnóstico municipal de 2026, que declara la estructura en actualización.'})
U = {e['id']: e for e in ent}

# ── localidades del Censo 2024 ─────────────────────────────────────────────
TR = {l['n']: l for l in j('vecinos/transporte.json')['localidades']}
s = open(os.path.join(P, 'index.html'), encoding='utf-8').read()
VIEJO = {m[0]: (float(m[1]), float(m[2])) for m in re.findall(r"\{loc:'([^']+)',lat:([-\d.]+),lng:([-\d.]+),pob:\d+,icp", s)}
if os.path.exists(os.path.join(A, 'territorios.json')):   # las coordenadas originales se conservan entre corridas
    for r in j('nucleo/territorios.json')['registros_previos']['localidades_mapa']: VIEJO[r['nombre']] = (r['lat'], r['lng'])
# relación por nombre en el diagnóstico municipal (sector citado con el nombre de la localidad)
DOC = {'Rosario': ['uv-u09'], 'Cóbil': ['uv-r01'], 'Villa las Hojas': ['uv-r01'], 'Lo Cartagena': ['uv-r02'], 'Las Rosas': ['uv-r02'], 'Malambo': ['uv-r03'], 'La Chimba': ['uv-r04'], 'Las Nieves': ['uv-r05'], 'Popeta': ['uv-r05'],
 'Cerrillos': ['uv-r06'], 'Lo de Lobo': ['uv-r07'], 'El Sauce': ['uv-r07'], 'El Llano': ['uv-r07'], 'Tipaume': ['uv-r07'], 'La Ariana': ['uv-r07'], 'Mendoza': ['uv-r07'], 'Los Césares': ['uv-r07'], 'Apalta': ['uv-r08'], 'El Retiro': ['uv-r08'],
 'Los Choapinos': ['uv-r08'], 'Los Gomeros': ['uv-r09'], 'Pueblo Hundido': ['uv-r09'], 'Naicura': ['uv-r10'], 'San Jorge': ['uv-r10'], 'El Delirio': ['uv-r10'], 'Esmeralda': ['uv-r10'], 'Las Pataguas': ['uv-r11'], 'Camarico': ['uv-r11'],
 'Chanqueahue': ['uv-r12']}
incon = []
for n, l in TR.items():
    d = ploc.get(n) or collections.Counter(); T = sum(d.values()) or 1
    rel = []
    for c, v in d.most_common():
        if v/T < .05: continue
        rel.append({'uv': 'uv-'+c2u[c].lower() if c in c2u else None, 'codigo_ministerio': c, 'pct': round(100*v/T)})
    esp = [r['uv'] for r in rel if r['uv']]; doc = DOC.get(n, [])
    prin = rel[0] if rel else None
    if n == 'Rengo': est, uv = 'validada', esp; nota = 'La ciudad de Rengo se reparte en varias unidades vecinales urbanas.'
    elif doc and prin and prin['uv'] == doc[0] and prin['pct'] >= 60: est, uv, nota = 'validada', doc, 'El diagnóstico municipal y la superposición con los límites del ministerio coinciden.'
    elif doc: est, uv, nota = 'pendiente', doc, 'El diagnóstico municipal la nombra en esta unidad vecinal, pero la mayor parte de su población censal cae en otro polígono del ministerio, en un polígono sin nombre o fuera de los límites.'
    else: est, uv, nota = 'pendiente', [], 'El diagnóstico municipal no la nombra; solo hay una ubicación por superposición, que no se usa para calcular.'
    e = {'id': 'loc-'+re.sub('[^a-z0-9]+', '-', n.lower().translate(str.maketrans('áéíóúñ', 'aeioun'))), 'codigo': None, 'nombre': n, 'nombres_alternativos': {'Lo de Lobo': ['Lo de Lobos'], 'Cerrillos': ['El Cerrillo'], 'Mendoza': ['Lo Mendoza'], 'Cóbil': ['Cobil'], 'Camarico': ['Camárico']}.get(n, []),
     'tipo': 'localidad censal', 'area': 'Urbano' if n in ('Rengo', 'Rosario', 'Esmeralda') else 'Rural', 'lat': l['y'], 'lng': l['x'], 'geometria': None, 'poblacion': l['p'], 'uv': uv, 'uv_por_superposicion': rel,
     'fuente': ['censo24']+(['mun-diag'] if doc else []), 'anio': 2024, 'actualizado': HOY, 'precision': 'Centro de la población censada, calculado con las manzanas y entidades del Censo 2024. No es un límite ni un punto oficial.', 'estado': est, 'nota': nota}
    ent.append(e)
    for u in uv: U[u]['localidades'].append(e['id'])
    if est != 'validada': incon.append({'tipo': 'localidad y unidad vecinal', 'territorio': n, 'detalle': nota, 'superposicion': rel, 'diagnostico': [U[u]['nombre'] for u in doc]})
    if n in VIEJO and km(VIEJO[n], (l['y'], l['x'])) >= 1: incon.append({'tipo': 'ubicación', 'territorio': n, 'detalle': 'El punto que mostraba el mapa estaba a %s km del centro de la población censada en 2024. Se usa el del Censo.' % str(km(VIEJO[n], (l['y'], l['x']))).replace('.', ',')})

# ── registros previos de cada módulo, tal como estaban ─────────────────────
prev = {'mapa': [dict(id=m[0], nombre=m[1], codigo=m[2], poblacion=int(m[3]), lat=float(m[4]), lng=float(m[5])) for m in re.findall(r'\{id:"([UR]\d\d)",name:"([^"]+)",tipo:"\w+",uv:"([^"]+)",pob:(\d+),.*?lat:([-\d.]+),lng:([-\d.]+)', s)],
 'calculadora': [dict(id=m[0], nombre=m[1], poblacion=int(m[2])) for m in re.findall(r"\{id:'(uv\d\d)',n:'([^']+)',tipo:'[^']+',pob:(\d+)", s)],
 'cuadernillo': [dict(id=m[0], nombre=html.unescape(m[1]), poblacion=int(m[2])) for m in re.findall(r"'(uv-[a-z]+)':\{nombre:'([^']+)',tipo:'\w+',pob:(\d+)", s)],
 'localidades_mapa': [dict(nombre=n, lat=a, lng=b) for n, (a, b) in VIEJO.items()]}
f0 = os.path.join(A, 'territorios.json')
if os.path.exists(f0):
    o = json.load(open(f0, encoding='utf-8'))['registros_previos']
    for k in ('mapa', 'calculadora', 'cuadernillo'):
        if o.get(k): prev[k] = o[k]
assert [len(prev[k]) for k in ('mapa', 'calculadora', 'cuadernillo')] == [25, 21, 21], [len(prev[k]) for k in prev]
for a in prev['mapa'][:21]:
    n = int(a['codigo'][3:]); c = prev['calculadora'][n-1]
    incon.append({'tipo': 'código repetido', 'territorio': a['codigo'], 'detalle': 'El mapa la llamaba «%s» y la calculadora «%s». Ninguno de los dos es el nombre del diagnóstico municipal.' % (a['nombre'], c['nombre'].split(' ', 1)[1])})
for c in ('0011', '0012'): incon.append({'tipo': 'polígono sin nombre', 'territorio': 'Código %s del ministerio' % c, 'detalle': 'El ministerio publica este polígono (%s km², %s personas censadas en 2024), pero el plano y el diagnóstico municipal de 2026 no tienen una unidad vecinal con ese código.' % (str(area(geo[c])).replace('.', ','), format(pob[c], ',').replace(',', '.'))})

cat = {'version': 1, 'actualizado': HOY, 'descripcion': 'Catálogo territorial único del portal: unidades vecinales y localidades, con su fuente, su precisión y su estado de validación.',
 'fuentes': F, 'metodo_poblacion_uv': 'Suma de las personas censadas en 2024 en las manzanas y entidades cuyo centro cae dentro del límite que publica el ministerio. Es un cálculo del portal, no una cifra oficial.', 'poblacion_ubicada': tot, 'poblacion_sin_unidad': pob[None]+pob['0011']+pob['0012'],
 'entidades': ent, 'registros_previos': prev, 'inconsistencias': incon}
json.dump(cat, open(f0, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# versión liviana que carga la página (sin registros previos ni inconsistencias)
js = {'actualizado': HOY, 'metodo': cat['metodo_poblacion_uv'], 'fuentes': {k: [v['institucion'], v['nombre'], v['anio'], v.get('url', '')] for k, v in F.items()},
 'uv': [dict(id=e['id'], c=e['codigo'], cm=e['codigo_ministerio'], n=e['nombre'], alt=e['nombres_alternativos'], a=e['area'], y=e['lat'], x=e['lng'], km2=e['superficie_km2'], s=e['sectores'], l=e['localidades'], p=e['poblacion_calculada'], n013=e['ninos_0_13'], n60=e['mayores_60'], h=e['hogares'], v=e['viviendas'], nota=e['nota']) for e in ent if e['tipo'] == 'unidad vecinal'],
 'loc': [dict(id=e['id'], n=e['nombre'], alt=e['nombres_alternativos'], a=e['area'], y=e['lat'], x=e['lng'], p=e['poblacion'], uv=e['uv'], ok=e['estado'] == 'validada', nota=e['nota']) for e in ent if e['tipo'] != 'unidad vecinal']}
open(os.path.join(A, 'territorios.js'), 'w', encoding='utf-8').write('/* Generado por nucleo/territorios.py. No editar a mano. */\nwindow.TERRITORIOS=' + json.dumps(js, ensure_ascii=False, separators=(',', ':')) + ';\n')
feat = [{'type': 'Feature', 'properties': {'id': c2u.get(c) and 'uv-'+c2u[c].lower(), 'codigo_ministerio': c, 'nombre': U['uv-'+c2u[c].lower()]['nombre'] if c in c2u else None}, 'geometry': {'type': 'MultiPolygon', 'coordinates': [[simple(r) for r in q] for q in pols(g)]}} for c, g in geo.items()]
json.dump({'type': 'FeatureCollection', 'features': feat}, open(os.path.join(A, 'unidades-vecinales.geojson'), 'w'), ensure_ascii=False, separators=(',', ':'))
for e in ent:
    print(e['id'], e['nombre'], e['estado'][:9], e.get('poblacion_calculada', e.get('poblacion')), e['uv'] or len(e.get('sectores', [])), [(r['codigo_ministerio'], r['pct']) for r in e.get('uv_por_superposicion', [])])
print(len(incon), collections.Counter(i['tipo'] for i in incon))
