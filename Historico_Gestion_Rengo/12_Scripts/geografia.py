#!/usr/bin/env python3
"""Diccionario geográfico comunal y ubicación de proyectos. No inventa coordenadas: cada punto viene de una fuente abierta con nombre.
Niveles: 1 punto exacto verificado de la obra · 2 polígono o tramo verificado · 3 recinto identificado · 4 calle identificada ·
5 población o villa · 6 sector · 7 localidad · 8 alcance comunal · 9 ubicación desconocida.
Los niveles 1 y 2 quedan en cero: ninguna cuenta pública informa coordenadas y nadie ha verificado una obra en terreno."""
import json,re,math,collections
from pathlib import Path
import clasificar as K
P=K.P;nor=K.nor
J=lambda f:json.loads((P/f).read_text())
NIV={1:'Coordenada exacta verificada de la obra',2:'Polígono o tramo verificado',3:'Recinto identificado',4:'Calle identificada',5:'Población o villa',6:'Sector',7:'Localidad',8:'Alcance comunal',9:'Ubicación desconocida'}
UVG=[(f['properties']['id'],f['geometry']['coordinates'] if f['geometry']['type']=='MultiPolygon' else [f['geometry']['coordinates']]) for f in J('nucleo/unidades-vecinales.geojson')['features']]
def dentro(x,y,an):
    d=False;j=len(an)-1
    for i in range(len(an)):
        a,b=an[i],an[j]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:d=not d
        j=i
    return d
def uv(y,x):return next((i for i,m in UVG if any(dentro(x,y,p[0]) for p in m)),'')
def km(y,x,b,a):return math.hypot((y-b)*111,(x-a)*91.8)
def locd(y,x,u):
    """Localidad: la que declara la unidad vecinal si es una sola; si no, la más cercana dentro de 1,5 km o la ciudad si está en su radio."""
    l=K.UV[u]['l'] if u in K.UV else []
    if len(l)==1:return l[0]
    d,i=K.cerca(y,x);r=K.LOC['loc-rengo']
    if 'loc-rengo' in l or km(y,x,r['y'],r['x'])<2.6:return 'loc-rengo'
    return i if d<1.5 else ''
# ── diccionario geográfico: [nombre, variantes, tipo, nivel, lat, lon, unidad vecinal, localidad, fuente, fecha] ──
G=[];VISTO=set()
def add(n,var,t,niv,y,x,f,fe):
    u=uv(y,x)
    if not u:return
    k=(nor(n),round(y,3),round(x,3))
    if k in VISTO:return
    VISTO.add(k);G.append(dict(n=n,v=sorted({nor(z) for z in var if len(nor(z))>4}),t=t,niv=niv,y=round(y,5),x=round(x,5),u=u,l=locd(y,x,u),f=f,fe=fe))
OSM='OpenStreetMap (ODbL)';FO='2026-12-25'
for r in K.REC:add(r['n'],[r['n']],'Escuela o centro de salud',3,r['y'],r['x'],r['f'],'2026')
hit=J('07_Maqueta_3D/datos/hitos_osm.json')['hitos'];lug=[l for l in J('07_Maqueta_3D/datos/lugares_osm.json') if l.get('n')]
for h in hit:
    q=h['planta'][0] if h.get('planta') and isinstance(h['planta'][0][0],list) else h.get('planta')
    if q:add(h['n'],[h['n']],h['t'],3,sum(p[1] for p in q)/len(q),sum(p[0] for p in q)/len(q),OSM,FO)
for l in lug:add(l['n'],[l['n']],l['t'],3,l['lat'],l['lon'],OSM,FO)
for p in J('inteligencia/capas/jardines.json')['pt']:add('Jardín '+p[3],['jardin '+p[3],'jardin infantil '+p[3],'sala cuna '+p[3]],'Jardín infantil',3,p[2],p[1],'JUNJI e Integra','2025')
def cen(c):
    X,Y=c[0::2],c[1::2];return sum(Y)/len(Y),sum(X)/len(X)
# «Parque La Piscina» es un nombre propio; «plaza sin nombre» no sirve para reconocer nada
for p in J('inteligencia/capas/areas_verdes.json')['po']:
    if re.search(r'sin nombre|Plaza A\d+|Mercado',p[1]):continue
    y,x=cen(p[3]);add(p[1],[p[1]],'Plaza o parque',3,y,x,'Catastro de áreas verdes, Municipalidad de Rengo y MINVU','2026')
ET=re.compile(r',? (etapa\s*)?([ivx]+|\d+)$|, etapa.*$| del 79.*$',re.I)
cj=collections.defaultdict(list)
for p in J('inteligencia/capas/vivienda_social.json')['po']:
    y,x=cen(p[3]);b=ET.sub('',ET.sub('',p[1])).strip();b=re.sub(r'^Plaza – ','',b);cj[b].append((y,x))
for b,l in cj.items():
    y,x=sum(a for a,_ in l)/len(l),sum(c for _,c in l)/len(l)
    if max(km(y,x,a,c) for a,c in l)>.7:continue   # etapas muy separadas: un punto común no representaría a ninguna
    s=re.sub(r'^(Villa|Población|Conjunto|Proyecto Habitacional) ','',b);add(b,[b]+[t+' '+s for t in('villa','poblacion','pob','conjunto','condominio')],'Población o villa',5,y,x,'Catastro de vivienda social, MINVU','2025')
for p in J('inteligencia/capas/barrios.json')['po']:
    y,x=cen(p[3]);add('Barrio '+p[1],['barrio '+p[1],'quiero mi barrio '+p[1]],'Barrio',5,y,x,'Programa Quiero Mi Barrio, MINVU','2026')
# ── calles: solo el tramo que está dentro de la comuna; una calle con el mismo nombre en dos lugares queda separada ──
PRE=r'(?:calles?|avenidas?|avda|avd|av|pasajes?|psje|pje|caminos?|callejon|ruta)'
CL=collections.defaultdict(list)
# las cuentas y el mapa escriben distinto algunos nombres propios
VAR=[(r'^(jose )?bisquertt?$','bisquert'),(r'^(ernesto )?riquelme$','riquelme'),(r'^(arturo )?prat$','prat'),(r'^colo colo$','colo colo'),(r'^(doctor |dr )?renato correa( labra)?$','renato correa'),(r'^(carlos )?condell$','condell'),(r'^(general )?san martin$','san martin'),(r'^(ladron de )?guevara$','guevara'),(r"^(bernardo )?o ?higgins$",'o higgins'),(r'^coronel marzan$','coronel marzan')]
def clave(n):
    b=re.sub('^'+PRE+' ','',nor(n))
    for r,k in VAR:
        if re.match(r,b):return k
    return b
TV=[(r'\b(jose )?bisquertt?\b','bisquert'),(r'\bernesto riquelme\b','riquelme'),(r'\barturo prat\b','prat'),(r'\b(doctor |dr )?renato correa( labra)?\b','renato correa'),(r'\bcarlos condell\b','condell'),(r'\bgeneral san martin\b','san martin'),(r'\bladron de guevara\b','guevara'),(r'\bbernardo o higgins\b','o higgins')]
def vias():
    v=set()
    for e in J('07_Maqueta_3D/datos/calles_osm.json')['elements']:
        if e.get('tags',{}).get('name'):v.add(e['id']);yield e['tags']['name'],[(p['lat'],p['lon']) for p in e['geometry']]
    for e in J('06_Mapa_3D/datos/vias_ferrocarril.geojson')['features']:   # calles principales, que el archivo anterior no trae
        q=e['properties'];n=q.get('name');g=e['geometry']
        if n and q.get('highway') and g['type']=='LineString':yield n,[(p[1],p[0]) for p in g['coordinates']]
YA=set()
for n,g in vias():
    k=(nor(n),round(g[0][0],5),round(g[0][1],5),round(g[-1][0],5))
    if k in YA:continue
    YA.add(k);m=g[len(g)//2];u=uv(*m)
    if u:CL[clave(n)].append((n,g,m,u,locd(*m,u)))
CALLES={}
for b,l in CL.items():
    if len(b)<4 or b.isdigit() or b in('nueva','uno','dos','sur','norte','oriente','poniente','vecinal','principal','el cerro','1','2','a','b','rosario','malloa'):continue
    z=collections.defaultdict(list)
    for q in l:z[q[4] or q[3]].append(q)
    CALLES[b]=z
def simplifica(gs,mx=24):
    """Trazado liviano: hasta 24 puntos por calle, repartidos entre sus partes."""
    t=sum(map(len,gs));o=[]
    for g in gs:
        k=max(2,round(len(g)/t*mx));o.append([[round(a,5),round(b,5)] for a,b in (g if len(g)<=k else [g[round(i*(len(g)-1)/(k-1))] for i in range(k)])])
    return o[:12]
def calle(t,loc):
    """Busca «calle X» en el texto. Devuelve la calle si es una sola en la comuna o en la localidad indicada."""
    for a,b in TV:t=re.sub(a,b,t)
    t=re.sub(r'\b(varias |diferentes |distintas |diversas )?calles de rengo\b','',t)
    for m in re.finditer(r'\b(?:'+PRE+r'|ejes?|veredas?|aceras?) (?:de |la |el )?(?=\w)',t):
        ini=m.end();r=t[ini:];cand=[b for b in CALLES if (r==b or r.startswith(b+' ')) or (t[m.start():].split(' ',1)[1].startswith(b+' ') or t[m.start():].split(' ',1)[1]==b)]
        if not cand:continue
        b=max(cand,key=len);z=CALLES[b]
        if loc and any(k in loc for k in z):k=next(k for k in z if k in loc)
        elif loc:continue   # el registro da un lugar y la calle no está ahí
        elif len(z)==1:k=next(iter(z))
        else:
            # con varias, vale la que concentra casi todo el largo; si no, queda ambigua
            c={k:sum(km(*a,*b) for q in v for a,b in zip(q[1],q[1][1:])) for k,v in z.items()};k=max(c,key=c.get)
            if c[k]/sum(c.values())<.8:return dict(amb=z[k][0][0],n=len(z))
        v=z[k];pt=[q for x in v for q in x[1]];cy,cx=sum(p[0] for p in pt)/len(pt),sum(p[1] for p in pt)/len(pt);y,x=min(pt,key=lambda p:km(p[0],p[1],cy,cx));u=uv(y,x)
        return dict(n=v[0][0],niv=4,y=round(y,5),x=round(x,5),u=u,l=locd(y,x,u),f=OSM,fe=FO,t='Calle',g=simplifica([q[1] for q in v]))
    return None
VAGO={'plaza de armas de rengo','estadio','medialuna','sede comunitaria','plaza prat','rosario','rengo','parque rosario','biblioteca municipal'}
IXG=[(re.compile(r'\b'+re.escape(v)+r'\b'),g,len(v)) for g in G for v in g['v'] if v not in VAGO];IXG.sort(key=lambda z:-z[2])
BUS=lambda n:next((g for g in G if g['n']==n),None)
# nombres usuales que la fuente abierta escribe de otra forma. Solo recintos únicos en la comuna
ALI=[(r'\bplaza de armas\b(?!.*rosario)','Plaza de Armas de Rengo'),(r'\bplaza de armas\b.*rosario|plaza (de )?rosario','Plaza de Armas de Rosario'),(r'\bteatro municipal\b','Teatro Municipal de Rengo'),
 (r'\bgimnasio municipal\b(?!.*rosario)','Gimnasio Municipal de Rengo'),(r'\bestadio municipal\b(?!.*rosario)|estadio guillermo guzman','Estadio Municipal de Rengo'),(r'\bestadio municipal\b.*rosario','Estadio Municipal De Rosario'),
 (r'\bcementerio municipal\b','Cementerio Municipal'),(r'\bmercado municipal\b','Mercado Municipal'),(r'\bmedialuna\b.*rosario','Medialuna Municipal de Rosario'),(r'\bmedialuna (municipal )?(de )?rengo\b','Medialuna de Rengo'),
 (r'\b(polideportivo|gimnasio) (polideportivo )?oriente\b','Gimnasio Polideportivo Oriente'),(r'\bpiscina municipal\b|parque la piscina|parque municipal la piscina','Parque La Piscina'),(r'\b(edificio consistorial|casa consistorial)\b','Ilustre Municipalidad de Rengo'),(r'\bterminal (de buses|rodoviario)\b(?!.*rosario)','Terminal de Buses de Rengo')]
def recinto(t,loc):
    for r,n in ALI:
        if re.search(r,t) and BUS(n):
            g=BUS(n)
            if not loc or g['l'] in loc or n=='Mercado Municipal':return g
    for v,g,_ in IXG:
        m=v.search(t)
        if m and not (g['niv']==5 and re.search(PRE+r' $',t[:m.start()])):
            if loc and g['l'] and g['l'] not in loc:continue
            return g
    return None
