#!/usr/bin/env python3
"""Clasificaciones que usa el observatorio histórico, siempre a partir de lo que dice el registro. No cambia la base original.
territorio(): en qué lugares ubica un registro y con qué respaldo. C = el documento indica el lugar; N = lo nombra el título del registro;
E = nombra un recinto con coordenadas oficiales; S = nombra un sector que el catastro municipal de 2026 pone en una unidad vecinal; I = deducido en la lectura.
fondo(), tipo(): grupos para filtrar; el texto original se conserva aparte. parecidos(): posibles proyectos repetidos, para revisión de una persona."""
import json,re,math,unicodedata,collections
from pathlib import Path
R=Path(__file__).resolve().parent.parent;P=R.parent/'Portal_PLADECO'
sa=lambda t:''.join(c for c in unicodedata.normalize('NFD',str(t or '').lower()) if unicodedata.category(c)!='Mn')
nor=lambda t:' '.join(re.sub(r'[^a-z0-9]+',' ',sa(t)).split())
T=json.loads((R/'07_Bases_de_Datos/territorios_portal.json').read_text());LOC={t['id']:t for t in T['loc']}
# nombres que también son apellidos, calles o palabras comunes: solo valen si el registro los da como lugar
AMB={'loc-rengo','loc-mendoza','loc-las-rosas','loc-el-llano','loc-panamericana','loc-el-placer','loc-el-retiro','loc-el-delirio','loc-las-nieves','loc-el-sauce','loc-rosario-oriente','loc-rosario-poniente','loc-camino-a-malloa','loc-el-peruano','loc-el-baluarte'}
NOM=[(i,[nor(x) for x in [t['n']]+t['alt']]) for i,t in LOC.items()]
CALLE=r'(?:calle|avenida|av|pasaje|pje) '
def nombra(t,i,ns):
    for n in ns:
        for m in re.finditer(r'\b'+n+r'\b',t):
            if not re.search(CALLE+'$',t[:m.start()]):return True
    return False
def locs(t,amb=False):return [i for i,ns in NOM if (amb or i not in AMB) and nombra(t,i,ns)]
# ── recintos con coordenadas oficiales ──
EST=json.loads((P/'educacion-rengo.json').read_text())['est'];SAL=json.loads((P/'inteligencia/capas/salud.json').read_text())['pt']
CLA={'Colegio Manuel Francisco Correa':r'(manuel (francisco|fco) correa|francisco correa)','Escuela Basica Victor Nicoletti Tamanini':r'(escuela|colegio) (basica )?victor nicoletti','Escuela Carlos Condell de la Haza':r'(escuela|colegio) (basica )?carlos condell','Escuela Diferencial Teresa Naretto de Nicoletti':r'naretto','Escuela El Naranjal':r'(escuela|colegio) (basica )?(el )?naranjal','Escuela Fernanda Aedo Faundez':r'fernanda aedo','Escuela Gustavo Bisquertt S.':r'(escuela|colegio) (basica )?gustavo bisquertt?','Escuela La Isla Emma Escobar de Lagos':r'emma escobar','Escuela La Paz':r'escuela (basica )?la paz','Escuela Marta Avaria Salvatierra':r'marta avaria','Escuela Republica de Alemania':r'(republica de alemania|escuela alemania)','Escuela Santa Teresa de Avila':r'santa teresa de avila','Escuela Vicente Huidobro':r'vicente huidobro','Liceo Bicentenario de Excelencia Tomás Marín de Poveda':r'marin de poveda','Liceo Industrial Esteban Leyton Soto':r'(liceo industrial|esteban leyton)','Liceo Luis Urbina Flores':r'luis urbina','Liceo Oriente':r'liceo (bicentenario )?oriente','Colegio Municipal Luis Galdames':r'luis galdames'}
for x,k in(('Apalta','apalta'),('El Cerrillo','(el )?cerrillos?'),('La Esmeralda','(la |colonia )?esmeralda'),('Lo Cartagena','lo cartagena'),('Lo de Lobo','lo de lobos?'),('Los Choapinos','los choapinos')):CLA['Colegio Municipal '+x]=r'(escuela|colegio)( municipal| rural| basica| huilquio)* '+k
CLA['Colegio Municipal Villa del Cobil']=r'(escuela|colegio)( municipal| rural| basica)* (villa )?(del |el )?cobil'
REC=[]
for e in EST:
    if e['n'] in CLA:REC.append(dict(n=e['n'].replace('Basica','Básica').replace('Republica','República').replace('Faundez','Faúndez').replace('Avila','Ávila').replace('Victor','Víctor').replace('Cobil','Cóbil'),y=e['la'],x=e['lo'],r=CLA[e['n']],f='Ministerio de Educación'))
for q in SAL:
    n=q[3];k={'Posta rural Cerrillos':r'posta( rural| de salud rural)*( de| el)* cerrillos?','CESFAM Rosario':r'(cesfam|consultorio|centro de salud familiar|centro salud)( de)? rosario','SAPU Rosario':r'sapu( de)? rosario','CESFAM Rengo':r'(cesfam|consultorio)( de)? (rengo|dr rienzi valencia|rienzi valencia)','SAR Dr. Rienzi Valencia':r'\bsar( dr)?( rengo| rienzi)','CESFAM Concejal Gavino Martínez Maturana':r'gavino martinez'}.get(n)
    if n.startswith('Posta') and not k:k=r'posta( rural| de salud rural)*( de| en)? '+nor(n[12:])+r's?'
    if k and 'municipal' in q[4]:REC.append(dict(n=n,y=q[2],x=q[1],r=k,f='Ministerio de Salud'))
def cerca(y,x):return min(((math.hypot((t['y']-y)*111,(t['x']-x)*91.8),i) for i,t in LOC.items()))
for r in REC:r['d'],r['t']=cerca(r['y'],r['x'])
for r in REC:   # un recinto que lleva el nombre de una localidad pertenece a ella; el resto, a la ciudad si está dentro de su radio urbano
    l=locs(nor(r['n']))
    if l:r['t']=l[0]
    else:
        dr=math.hypot((LOC['loc-rengo']['y']-r['y'])*111,(LOC['loc-rengo']['x']-r['x'])*91.8)
        if dr<2.6:r['t']='loc-rengo'
        elif r['d']>2.6:r['t']=''
def recinto(t):return next((i for i,r in enumerate(REC) if re.search(r'\b'+r['r']+r'\b',t)),None)
# ── sectores del catastro municipal de unidades vecinales (2 de abril de 2026) ──
SEC=collections.defaultdict(set)
GEN=re.compile(r'\((distintas )?etapas?.*?\)|etapa .*|\bi y ii\b|\b1 y 2\b',re.I)
for u in T['uv']:
    for s in u['s']:
        k=nor(GEN.sub('',s))
        if not k.startswith('calle') and len(k)>5:SEC[k].add(u['id']);SEC[re.sub(r'^(pob|sector) ',lambda m:{'pob ':'poblacion ','sector ':''}[m.group(0)],k)].add(u['id'])
UV={u['id']:u for u in T['uv']};SEC={k:next(iter(v)) for k,v in SEC.items() if len(v)==1 and re.match(r'(villa|pob|poblacion|sector|condominio|condom|altos|valles|aleros|brisas|la isla)\b',k)}
def sector(t):
    c=[(len(k),v) for k,v in SEC.items() if re.search(r'\b'+k+r'\b',t)];return max(c)[1] if c else None
COM=re.compile(r'\b(toda la comuna|distintos sectores|diversos sectores|varios sectores|diferentes sectores|varias localidades|sectores rurales|sectores urbanos|zona rural|area rural|distintos puntos|diversos puntos|(comuna|ciudad) de rengo|comunal|varios establecimientos|establecimientos educacionales|todos los establecimientos|vehiculo|camion|camioneta|bus|ambulancia|maquinaria)\b')
def territorio(nombre,lugar,ident=''):
    """[[id,base]], índice del recinto o -1, 1 si es de alcance comunal"""
    n,l=nor(nombre),nor(lugar);o={}
    for i in locs(l):o[i]='C'
    if l:
        for i,ns in NOM:
            if i in AMB and any(l==x for x in ns):o.setdefault(i,'C')
    if ident and l and ident not in o and any(re.search(r'\b'+x+r'\b',l) for x in dict(NOM)[ident]):o[ident]='C'
    for i in locs(n):o.setdefault(i,'N')
    r=recinto(n);r=recinto(l) if r is None else r
    if r is not None and REC[r]['t']:o.setdefault(REC[r]['t'],'E')
    s=sector(l) or sector(n)
    if s:
        o.setdefault(s,'S')
        if len(UV[s]['l'])==1:o.setdefault(UV[s]['l'][0],'S')
    if ident and ident not in o:o[ident]='I'
    return [[k,v] for k,v in o.items()],-1 if r is None else r,int(not o and bool(COM.search(n+' '+l)))
# ── fondo y tipo ──
FON=[('Fondo Regional (FNDR, FRIL y Circular 33)',r'\bf ?n ?d ?r\b|fril\b|f r i l\b|gobierno regional|\bgore\b|desarrollo regional|iniciativa local|inversion local|circular 33|\bfic\b'),
 ('SUBDERE (PMU, PMB y otros)',r'subdere|\bpmu\b|\bpmb\b|mejoramiento urbano|mejoramiento de barrios|acciones concurrentes|iral\b'),
 ('Educación (MINEDUC, JUNJI, FAEP y otros)',r'mineduc|junji|integra\b|fagem|pgem|revitalizacion|faep|\bsep\b|educacion|vtf|\bdaem\b|movamonos|subvencion'),
 ('Vivienda y Urbanismo (MINVU y SERVIU)',r'minvu|serviu|vivienda|pavimentacion participativa|quiero mi barrio|recuperacion de barrios|\bds ?\d+|urbanizacion|habitacional'),
 ('Salud (MINSAL y Servicio de Salud)',r'minsal|salud'),('Transporte y obras públicas (SECTRA y MOP)',r'sectra|transporte|\bmop\b|obras publicas|vialidad'),
 ('Seguridad pública',r'seguridad publica|\bfnsp\b|prevencion del delito'),('Fondos municipales a vecinos (FONDEVE, FONDECU, FONDEPORTE)',r'fondeve|fondecu|fondeporte|subvencion municipal'),
 ('Convenio Casino Monticello',r'monticello|casino'),('Recursos municipales',r'municipal|propios|\bmunicipio\b')]
def fondo(t):
    n=nor(t);return next((k for k,(g,r) in enumerate(FON) if re.search(r,n)),len(FON)) if n else -1
TIP=[('Estudios, diseños y planes',r'\b(estudio|diagnostico|plan|diseno|actualizacion|asesoria|consultoria|catastro|levantamiento topografico|prefactibilidad)\b'),
 ('Vehículos y equipamiento',r'\b(adquisicion|compra|vehiculos?|camion|camioneta|bus|equipamiento|equipos|mobiliario|implementacion|computador\w*)\b'),
 ('Agua y alcantarillado',r'\b(alcantarillado|agua potable|apr|aguas lluvias|aguas servidas|colector|sanitari[ao]|casetas|planta de tratamiento|pozo)\b'),
 ('Educación',r'\b(escuelas?|colegios?|liceos?|jardin|jardines|jec|vtf|revitalizacion|kinder|prebasica|salas? cuna|sala cuna|establecimientos? educacional\w*|aulas?|sala de clases)\b'),
 ('Salud',r'\b(cesfam|cecosf|posta|consultorio|sapu|sar|salud|clinica|dental|farmacia)\b'),
 ('Deporte',r'\b(deportiv[oa]s?|canchas?|multicanchas?|rayuela|media ?luna|estadio|gimnasio|piscina|skate\w*|camarines|futbol)\b'),
 ('Calles, veredas y movilidad',r'\b(paviment\w*|repavimentacion|veredas?|aceras?|calles?|avenida|av|pasajes?|ciclovias?|semaforos?|resaltos?|lomos?|refugios?|paraderos?|puentes?|pasarela|viales|vial|calzada|camino|senaletica|demarcacion|bacheo|transito|movilidad)\b'),
 ('Alumbrado y seguridad',r'\b(luminarias?|alumbrado|iluminacion|camaras?|seguridad|alarmas?|televigilancia)\b'),
 ('Plazas, parques y espacios públicos',r'\b(plazas?|parques?|areas? verdes?|plazoleta|juegos infantiles|espacios? publicos?|maquinas de ejercicio|paseo|bandejon)\b'),
 ('Vivienda',r'\b(viviendas?|pppf|envolvente|banco de materiales|habitacional|viv|subsidios?|loteo|condominio social|comite)\b'),
 ('Sedes y edificios comunitarios',r'\b(sedes?|centro comunitario|juntas? de vecinos|club|bomberos|edificios?|cementerio|biblioteca|teatro|casa de la cultura|centro cultural|capilla|cierre|cierro)\b'),
 ('Programas, talleres y actividades',r'\b(taller(es)?|programas?|cursos?|capacitacion|orquesta|festival|fiesta|celebracion|campana|feria|encuentro|escuela de)\b')]
def tipo(t):
    n=nor(t);return next((k for k,(g,r) in enumerate(TIP) if re.search(r,n)),len(TIP))
VACIO=set('de del la el los las y en a con para por al comuna rengo proyecto sector programa'.split())
def parecidos(F):
    """Pares de proyectos con casi las mismas palabras en el nombre y los mismos números. No se unen: se muestran para revisión."""
    W=[(p['id'],frozenset(re.sub(r'(es|s)$','',w) if len(w)>4 and not w.isdigit() else w for w in nor(p['n']).split() if w not in VACIO),p['bip']) for p in F];ix=collections.defaultdict(set);o=collections.defaultdict(set)
    for i,(_,w,b) in enumerate(W):
        for x in w:ix[x].add(i)
    for i,(a,w,b) in enumerate(W):
        if len(w)<3:continue
        c=collections.Counter(j for x in w for j in ix[x] if j>i)
        for j,k in c.items():
            u=len(w|W[j][1])
            if k/u>=.8 and {x for x in w^W[j][1] if any(z.isdigit() for z in x) or len(x)<3}==set() and not(b and W[j][2] and b!=W[j][2]):o[a].add(W[j][0]);o[W[j][0]].add(a)
    return {k:sorted(v)[:6] for k,v in o.items()}
if __name__=='__main__':
    J=json.loads((R/'07_Bases_de_Datos/intermedio.json').read_text());H=[(p,territorio(p['nombre'],p['lugar'],p['id_territorio'] or '')) for p in J['proy']]
    print('recintos',[(r['n'],r['t'],round(r['d'],1)) for r in REC])
    c=collections.Counter()
    for p,(t,r,k) in H:c['con lugar' if t else 'comunal' if k else 'sin']+=1
    print(c,collections.Counter(b for p,(t,r,k) in H for i,b in t),'recinto',sum(r>=0 for _,(t,r,k) in H))
    print(collections.Counter(i for p,(t,r,k) in H for i,b in t).most_common(45))
    ro=[p for p,(t,r,k) in H if any(i=='loc-rosario' for i,_ in t)];tx=[p for p in J['proy'] if 'rosario' in sa(p['nombre']+' '+(p['lugar'] or ''))];print('Rosario',len(ro),'texto',len(tx),[p['nombre'] for p in tx if p not in ro])
    import random;random.seed(4)
    for b in 'SIE':print(b,[(p['nombre'][:70],p['lugar'],[i for i,x in t if x==b]) for p,(t,r,k) in (lambda z:random.sample(z,min(12,len(z))))([h for h in H if any(x==b for _,x in h[1][0])])])
    print([p['nombre'][:80] for p,(t,r,k) in H if any(i=='loc-esmeralda' and x=='N' for i,x in t)][:25])
    print([(TIP+[('Otros','')])[k][0]+' %d'%v for k,v in collections.Counter(tipo(p['nombre']) for p in J['proy']).most_common()]);print([((FON+[('Otras fuentes','')])[k][0] if k>=0 else 'Sin indicar',v) for k,v in collections.Counter(fondo(p['fuente_financiamiento']) for p in J['proy']).most_common()])
    print('otros',[p['nombre'][:60] for p in random.sample([p for p in J['proy'] if tipo(p['nombre'])==len(TIP)],25)]);print('fuentes otras',collections.Counter(p['fuente_financiamiento'] for p in J['proy'] if fondo(p['fuente_financiamiento'])==len(FON)).most_common(25))
    d=parecidos([dict(id=p['id_proyecto'],n=p['nombre'],bip=p['bip']) for p in J['proy']]);N={p['id_proyecto']:p['nombre'] for p in J['proy']};print('parecidos',len(d));[print('  ',N[k][:95],'==',[N[x][:95] for x in v]) for k,v in list(d.items())[:14]]
