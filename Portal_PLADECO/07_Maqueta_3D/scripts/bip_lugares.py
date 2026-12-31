"""Ubica en la maqueta los proyectos de Rengo del Banco Integrado de Proyectos (BIP).
El Banco no publica coordenadas. El lugar sale, en este orden, de: la ubicación que escribe la ficha oficial, el nombre del
proyecto y, si ninguno basta, una deducción con su motivo escrito. Lo que no tiene evidencia queda sin ubicar.
Uso: python3 bip_lugares.py  → datos/bip_lugares.json   (lee datos/bip_oficial.json y ../prioridad-inversion.json)
Niveles: r recinto, c calle, s sector o localidad; fuera del mapa: v varios lugares, k toda la comuna, n sin evidencia. ded=1: deducido."""
import json,os,re,sys,unicodedata,math,collections
A=os.path.dirname(os.path.abspath(__file__));M=os.path.dirname(A);J=lambda *p:json.load(open(os.path.join(M,*p),encoding='utf-8'))
def N(s):return re.sub(r'\s+',' ',re.sub(r'[^A-Z0-9 ]',' ',unicodedata.normalize('NFD',s.replace('±','N')).encode('ascii','ignore').decode().upper())).strip()
U=lambda lon:(lon+70.965)/.503
V=lambda lat:(-34.274-lat)/.339
KX,KY=.503*91.8,.339*110.9
def dis(a,b):return math.hypot((a[0]-b[0])*KX,(a[1]-b[1])*KY)
# ── lugares conocidos ──
L={}
import numpy as np
MK=np.load(os.path.join(M,'..','06_Mapa_3D','datos','mascara_comuna.npy'))
def pon(n,u,v,f):
    # solo lugares dentro de Rengo: el mapa base trae recintos de comunas vecinas con nombres parecidos
    y,x=int(v*MK.shape[0]),int(u*MK.shape[1])
    if 'Censo' in f or 0<=y<MK.shape[0] and 0<=x<MK.shape[1] and MK[y,x]:L.setdefault(N(n),(n,u,v,f))
OS,MI='OpenStreetMap (ODbL)','Ministerio de Vivienda y Urbanismo'
for q in J('datos','lugares_osm.json'):
    if 'Requ' not in q['n'] and 'Malloa' not in q['n']:pon(q['n'],U(q['lon']),V(q['lat']),OS)
def cen(g):
    c=[]
    def r(x):
        if isinstance(x[0],(int,float)):c.append(x)
        else:[r(y) for y in x]
    r(g['coordinates']);return sum(p[0] for p in c)/len(c),sum(p[1] for p in c)/len(c)
for w in J('datos','recintos_osm.json')['vias']:
    n=w['tags'].get('name')
    if n:g=w['geometry'];pon(n,U(sum(p[0] for p in g)/len(g)),V(sum(p[1] for p in g)/len(g)),OS)
for q in J('datos','hitos_osm.json')['hitos']:
    g=(q.get('planta') or [0])[0]
    if g:pon(q['n'],U(sum(p[0] for p in g)/len(g)),V(sum(p[1] for p in g)/len(g)),OS)
def geo(p,pre,f):
    for q in J(*p)['features']:
        n=q['properties'].get('nombre')
        if n:x,y=cen(q['geometry']);pon(pre+n,U(x),V(y),f)
geo(('datos','nuevas','instituciones','areas_verdes.geojson'),'AV ',MI)
geo(('datos','nuevas','instituciones','vivienda_social.geojson'),'VS ',MI)
geo(('datos','nuevas','ciudad','agua_potable_rural.geojson'),'APR ','Dirección de Obras Hidráulicas')
geo(('datos','nuevas','ciudad','jardines_infantiles.geojson'),'JI ','JUNJI e Integra')
D=json.load(open(os.environ['BIP_D'])) if os.environ.get('BIP_D') else None
if D is None:
    h=open(os.path.join(M,'maqueta_3d_rengo.html'),encoding='utf-8').read();D=json.JSONDecoder().raw_decode(h[h.index('window.DATOS=')+13:])[0]
for q in D['EE']:pon(q[0],q[3],q[4],'Ministerio de Educación')
for q in D['SA']:pon(q[0],q[3],q[4],'Ministerio de Salud')
for q in D['SE']:pon('LOC '+q['n'],q['u'],q['v'],'Localidad del Censo 2024, INE')
for q in J('..','06_Mapa_3D','datos','localidades.geojson')['features']:
    n=q['properties'].get('name') or q['properties'].get('nombre')
    if n:x,y=cen(q['geometry']);pon('LOC '+n,U(x),V(y),OS)
CEN={'R':(.2125,.395),'O':(.2495,.226)}
# ── calles ──
W=collections.defaultdict(list)
for e in J('datos','calles_osm.json')['elements']:
    n=e.get('tags',{}).get('name')
    if n and e.get('geometry'):W[N(n)].append([(U(p['lon']),V(p['lat'])) if isinstance(p,dict) else (U(p[0]),V(p[1])) for p in e['geometry']])
for q in J('..','06_Mapa_3D','datos','vias_ferrocarril.geojson')['features']:
    n=q['properties'].get('name')
    if n and q['geometry']['type']=='LineString':W[N(n)].append([(U(p[0]),V(p[1])) for p in q['geometry']['coordinates']])
def tramos(n,z,r=3.4):
    k=re.compile(r'^(AVENIDA |AV |CALLE |CALLEJON |DOCTOR |GENERAL MANUEL |PRESIDENTE (JOSE MANUEL |MANUEL |FEDERICO )?|JOSE |ERNESTO |ARTURO |IGNACIO |CORONEL |CARLOS |GENERAL )*'+n+'( LABRA)?$')
    s,vi=[],set()
    for q in W:
        if k.match(q):
            for g in W[q]:
                if all(dis(p,CEN[z])<r for p in (g[0],g[-1])) and (g[0],g[-1]) not in vi:vi.add((g[0],g[-1]));vi.add((g[-1],g[0]));s.append(g)
    return s
def cruce(a,b):
    m=min(((dis(p,q),p) for g in a for p in g for h in b for q in h),default=(9,None));return m[1] if m[0]<.06 else None
def calle(n,z='R',a=None,b=None):
    """tramo de la calle; con a y b, solo lo que queda entre esos cruces"""
    s=tramos(n,z)
    if not s:return None
    ok=''
    if a and b:
        p=cruce(s,tramos(a,z));q=min((g for h in s for g in h),key=lambda g:dis(g,b)) if isinstance(b,tuple) else cruce(s,tramos(b,z))
        if p and q and dis(p,q)>.05:
            dx,dy=(q[0]-p[0])*KX,(q[1]-p[1])*KY;d2=dx*dx+dy*dy
            t=lambda c:((c[0]-p[0])*KX*dx+(c[1]-p[1])*KY*dy)/d2
            o=[]
            for g in s:
                f=[]
                for i in range(len(g)-1):
                    for j in range(12):
                        c=(g[i][0]+(g[i+1][0]-g[i][0])*j/12,g[i][1]+(g[i+1][1]-g[i][1])*j/12)
                        if -.01<=t(c)<=1.01:f.append(c)
                        elif f:o.append(f);f=[]
                if f:o.append(f+([g[-1]] if -.01<=t(g[-1])<=1.01 else []))
            o=[g for g in o if len(g)>1]
            if o:s,ok=o,'tramo'
    P=[p for g in s for p in g];c=(sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P));c=min(P,key=lambda p:dis(p,c))
    ln=[]
    for g in s:
        f=[g[0]]
        for p in g[1:-1]:
            if dis(p,f[-1])>.04:f.append(p)
        ln.append([round(x,5) for p in f+[g[-1]] for x in p])
    return c,ln,ok
# ── reglas: (patrón, nivel, lugar o calle, motivo si es deducido). La primera que coincide decide ──
R=[
# por código, cuando el nombre no basta o engaña
('=40071117|=30081375|=30083085|=30085140|=30126644|=20145189|=40067368','s','LOC Rengo','Es un recinto penal. Se indica solo la ciudad, por seguridad.'),
('=30080203|=40018695','s','LOC Rengo','Es un cuartel policial. Se indica solo la ciudad, por seguridad.'),
('=30104673|=30112398','r','GIMNASIO POLIDEPORTIVO ORIENTE','El nombre dice «Complejo Polideportivo Oriente». Se marca el gimnasio polideportivo de ese recinto.'),
('=30365822|=40059556|=20142631|=30110778|=30063808|=30123381','s','GIMNASIO POLIDEPORTIVO ORIENTE','Está en el terreno municipal de Quintalba con República de Hungría. Se marca el polideportivo que hay en ese terreno.'),
('=30379279','r','RENGO','La ficha dice «Lote 5, recinto estación». Se marca la estación.'),
('=30485246','c','ARMANDO MARTINEZ',0),('=40067236','c','BISQUERT',0),
('=20108709|=20166055|=20134528','s','LOC Rengo','El liceo C-15 de esos años pudo funcionar en otro lugar.'),
('=30213573|=30103268|=20161188|=20169524|=20181004','k','Es para la cuenca del río Claro, sin un punto único.',0),
('=40010303|=20192011','s','LOC La Chimba','Las obras van desde el puente La Chimba aguas arriba. Se marca el punto de partida.'),
('=30222322','v','El proyecto da kilómetros de las rutas H-65 y H-579, sin plano del trazado.',0),
('=30451027|=30398487','v','El proyecto da kilómetros de la ruta, sin plano del tramo.',0),
('=40080188','c','REPUBLICA DE HUNGRIA','La ficha nombra Las Industrias, Las Torres y República de Hungría. Se marca esta última.'),
('=30011111|=40063606','c','GUANGUALI NORTE',0),('=40011495','c','GUANGUALI SUR',0),
('=40022722|=40065447|=20145235|=30078141|=30111679','r','PARQUE LA PISCINA',0),
('=40029912','r','JI PADRE HURTADO',0),('=40033376','r','JI LOS NARANJITOS',0),('=40054418','r','JI LOS LOBITOS',0),
('=30409875|=30159172','c','BALMACEDA','La ficha oficial da la dirección en avenida Balmaceda.'),
('=30410426|=30159624','s','VS VILLA SAN FRANCISCO II',0),('=30481948','s','VS PRIMAVERA ORIENTE I','La ficha dice «Primavera Oriente». Se marca la primera etapa del conjunto.'),
('=20127756','r','1 JUZGADO DE LETRAS',0),('=30420427','c','BISQUERT','La ficha da la dirección José Bisquertt 466. El mapa no tiene numeración, así que se marca la calle.'),
('=40085006','c','JOSE RAMIREZ ALLENDE',0),('=30486933','r','HOSPITAL DR RICARDO VALENZUELA SAEZ RENGO','La ficha no dice el terreno. Se marca el hospital actual.'),
('=40030986','r','POSTA DE SALUD RURAL ESMERALDA','Se marca la posta actual. La ficha considera comprar otro terreno para la nueva.'),
('=30046192|=30111307','s','LOC Rosario',0),('=30111388','s','LOC Lo Cartagena',0),('=30111373','s','VS EL DURAZNAL DE CHANQUEAHUE',0),('=20109892','s','LOC Rengo',0),('=30123705','v','Es un plan para varias calles de la ciudad.',0),
('=40053099','v','Es un vehículo municipal, no una obra.',0),
('=40004686','s','LOC MALAMBO',0),('=40005272','v','Son ambulancias, no una obra.',0),
('=40020645|=40018233|=40020689|=40084379|=40002997|=40075608|=40037018','v','La ficha nombra varios lugares.',0),
('=40030832|=30429278','r','SAR DR RIENZI VALENCIA',0),
('=30133823','r','CENTRO DE SALUD FAMILIAR RENGO CONSEJAL GAVINO MARTINEZ MATURANA','Es el Centro de Salud Familiar oriente. Se marca el centro que hoy atiende ese sector.'),
('=20176287|=20182113|=30123728|=30216473','s','LOC Rengo','El nombre indica el centro de salud de Rengo, sin decir en qué terreno.'),
('=30123715','s','LOC Rengo',0),('=30485260|=40053227','c','MANUEL RODRIGUEZ',0),('=30401774|=20142889','s','LOC Rengo',0),
('=40001814|=30103128|=30063604|=20182458','c','BISQUERT',0),
('=40062060','c',('BISQUERT','SAN MARTIN',(.1945,.39140)),0),
('=40041525|=40041535','c',('COLO COLO','BISQUERT','RIQUELME'),0),
('=40075610|=40075611','c',('CONDELL','TOMAS VALENCIA','MARZAN'),0),('=40075612','c',('DIEGO PORTALES','CONDELL','BALMACEDA'),0),
('=30058343','c',('JUAN EGENAU','SAN MARTIN','COLO COLO'),0),('=30058350','c',('DIEGO PORTALES','CONDELL','FORTUNATO VENEGAS'),0),
('=30042908|=30091419','c','JUAN EGENAU',0),('=30091420','c','LAUTARO',0),
('=30419226','v','La ficha nombra tramos de cinco calles del centro.',0),('=40031561|=30123523','v','Son colectores en varias calles del centro sur de Rengo.',0),
('=40023631','c',['GENERAL MANUEL BAQUEDANO','JOSE RAMIREZ ALLENDE','NUEVO AMANECER'],0),('=40076249','r','ESCUELA BASICA VICTOR NICOLETTI TAMANINI',0),
('=40075614','r','PLAZA PROFESOR MIGUEL MARCHANT',0),('=40075609','r','AV EL SALVADOR',0),
('=40044680|=30272625','r','PLAZA DE ARMAS DE RENGO',0),
('=30062133','n',0,0),('=30118917','r','SALON PARROQUIAL DE LA BASILICA SANTA ANA','El nombre dice «Parroquia de Rengo». Se marca el salón parroquial de la basílica.'),
('=30111732|=30111422','s','VS POBLACION DOMINGO PAREDES',0),('=30111483','r','AV POBLACION N 2',0),('=30111366','r','AV COPA DE AGUA',0),
('=30111594','r','AV EL ROMERAL',0),('=30111620','n','No hay una plaza con ese nombre en los catastros. Existe «Los Alerces del Bosque», pero no se puede asegurar que sea la misma.',0),
('=30111596','r','AV LA ISLA',0),('=30111684','r','CANCHA JUVENTUD GALES','El nombre dice «cancha El Gales». Se entiende que es la cancha Juventud Gales.'),
('=30111915|=20109904|=30110326|=30035471','s','JUNTA DE VECINOS LA ISLA',0),
('=30112022','r','PLAZA VALENTIN LETELIER',0),('=30112119','r','JUNTA DE VECINOS VALENTIN LETELIER','El proyecto es la sede de la población. Se marca la sede vecinal que registra el mapa.'),('=30112024|=30112029|=30112028|=30112030|=30112037|=30112039','v','El nombre reúne dos o más lugares.',0),
('=30110018','n','No hay un recinto con ese nombre dentro de la comuna en los catastros.',0),
('=30115314','r','CAMPO DEPORTIVO NACIONAL DE ROSARIO',0),('=30111934','r','CANCHA RINCONADA DE MALAMBO',0),
('=20109897','s','VS POBLACION RIENZI VALENCIA G',0),
('=30114863','s','VS POBLACION EL NARANJAL',0),('=20077736|=30063776','c','BISQUERT','El tramo es el de El Naranjal. Se marca la avenida completa.'),
('=20157404','c',['CALLEJON MICHIMALONCO','CHORRILLOS'],0),('=20191891','c','CALLEJON MICHIMALONCO',0),
('=20126950','c',['EL VILUCO LARGO','EL VILUCO CORTO'],0),('=30059749','s','LOC Los Choapinos',0),
('=20171414|=30091492','c',['BALMACEDA','CHAPETON'],0),('=30133818','c','CHAPETON',0),('=30043582','c',['BALMACEDA','TOMAS VALENCIA'],0),('=20179403','c','BALMACEDA',0),
('=30061220','c',['LAUTARO','LA PANDINA'],0),
('=30111526','c@O',['MANUEL FRANCISCO CORREA','BUQUES Y MADERAS'],0),('=20166849','c@O','BUQUES Y MADERAS',0),('=20166848','c@O','MANUEL FRANCISCO CORREA',0),('=20142568','c@O','LAS DELICIAS',0),('=20116456','c@O','MANUEL BULNES',0),('=40053046','c@O','LIBERTAD',0),
('=20157584','n','No hay una calle con ese nombre en el mapa de Rengo.',0),('=20133954','c','LAS INDUSTRIAS','El nombre dice «avenida Industrial». Se entiende que es avenida Las Industrias.'),
('=20107943','r','TEATRO MUNICIPAL DE RENGO',0),
('=30043967','r','ILUSTRE MUNICIPALIDAD DE RENGO',0),('=30038182','r','PLAZA DE ARMAS DE RENGO','El nombre no dice el lugar. Se marca la Plaza de Armas, donde está la estatua.'),
('=30088270','r','CUARTA COMISARIA RENGO',0),
('=30076555|=30100156','s','LOC Rengo',0),('=20185458','r','JUZGADO DE GARANTIA RENGO','Son los tribunales de la reforma judicial. Se marca el Juzgado de Garantía.'),
('=20127379','r','1 COMPANIA DE BOMBEROS DE RENGO',0),('=30072428','r','2 COMPANIA DE BOMBEROS DE RENGO BOMBA JACINTO CONTRERAS',0),('=20146715','r','3 COMPANIA DE BOMBEROS DE RENGO BOMBA ROSARIO',0),
('=30030001|=30027592|=40053798','r','ROSARIO',0),('=40060034','r','RENGO',0),
('=20192110|=20192056|=20157031|=20109716|=20112558|=30091805|=30005981','v',0,0),
('=20181830|=30008862|=20109352','n','No está en los catastros actuales de jardines con el nombre Bello Horizonte.',0),
('=30104226|=30104229','n',0,0),('=20083404','n','El nombre dice «Parque Municipal», sin indicar cuál.',0),
('=30111501','c','RENATO CORREA',0),('=30041111|=30083819','s','LOC Rengo',0),
('=30133816','n',0,0),('=30030002|=20058024','n',0,0),('=20067277|=40068399|=30083376','v','La obra recorre una vía que cruza varias localidades.',0),
('=20116875|=20121045|=20157998|=20145197|=20182766|=20182785|=20112683','v','Es un camino o cruce entre localidades, sin plano del trazado.',0),
('=20124444|=20110682','s','LOC Patria Joven',0),('=20181902|=20145164|=30129538|=30135397|=30058196|=20157401|=30080563|=20110700|=20145134|=20127064|=30051152','v','El nombre reúne dos o más localidades.',0),
('=20193368','s','LOC Esmeralda','El nombre dice «sector La Esmeralda, Rosario». Se marca Esmeralda.'),
('=30070574','s','LOC La Lechería',0),
('=40047771|=30432072','r','APR LA ALIANZA',0),('=20152650','s','GIMNASIO POLIDEPORTIVO ORIENTE','El proyecto es de una escuela en Parque Oriente, sin decir cuál. Se marca el sector.'),
('=30111332','r','APR LA ALIANZA','El equipo es del comité de Los Choapinos y La Alianza.'),
('=30028792','n','El nombre dice un canal, sin el lugar de la obra.',0),
('=30112115|=30131957|=30156122|=40021863|=30111524','v',0,0),
('=30005466|=30075709|=30076515|=30092633|=30107255','n','El nombre indica el edificio de la universidad junto a la Ruta 5, que no está identificado en el mapa.',0),
# bienes que no son obra y estudios
(r'ADQUISICION (DE )?(\d+ |DOS |UN )?(CAMION|CAMIONES|BUS|BUSES|MAQUINA|VACUO|CAMIONETA|VEHICULO|PROYECTO REGIONAL)|ADQUISICION VEH','v','Es un vehículo o equipo móvil, no una obra.',0),
(r'PLAN(O)? REGULADOR|PLAN DE DESARROLLO|PLAN DE MOVILIDAD|PLANES (MAESTROS )?DE GESTION|CATASTRO|MANEJO RECAUD|INVESTIGACION|AGUAS LLUVIAS( DE)?( LA CIUDAD)?( DE)? RENGO$|CAPACITACION|CONECCION|DIAGNOSTICO ALCANT','k','Es un estudio o programa para toda la comuna.',0),
# recintos
('TEATRO','r','TEATRO MUNICIPAL DE RENGO',0),(r'HOSPITAL|HOSP\b|HOSP RENGO','r','HOSPITAL DR RICARDO VALENZUELA SAEZ RENGO',0),
('PLAZA DE ARMAS','r','PLAZA DE ARMAS DE RENGO',0),
('NARETTO|DIFERENCIAL','r','ESCUELA DIFERENCIAL TERESA NARETTO DE NICOLETTI',0),('URBINA FLORES','r','LICEO LUIS URBINA FLORES',0),
('MARIN DE POVEDA','r','LICEO BICENTENARIO DE EXCELENCIA TOMAS MARIN DE POVEDA',0),('LICEO INDUSTRIAL','r','LICEO INDUSTRIAL ESTEBAN LEYTON SOTO',0),('LICEO ORIENTE','r','LICEO ORIENTE',0),
('GALDAME','r','COLEGIO MUNICIPAL LUIS GALDAMES',0),('CONDELL.*210|ESCUELA CARLOS','r','ESCUELA CARLOS CONDELL DE LA HAZA',0),
('G 195|VICENTE HUIDOBRO','r','ESCUELA VICENTE HUIDOBRO','El número G-195 es el de la Escuela Vicente Huidobro en otro proyecto del Banco.'),
('ALEMANIA','r','ESCUELA REPUBLICA DE ALEMANIA',0),('ESCUELA LA PAZ','r','ESCUELA LA PAZ',0),('ESCUELA EL NARANJAL','r','ESCUELA EL NARANJAL',0),
('MARTA AVARIA','r','ESCUELA MARTA AVARIA SALVATIERRA',0),('COLEGIO VILLA DEL COBIL','r','COLEGIO MUNICIPAL VILLA DEL COBIL',0),
('ESCUELA.*(LO DE LOBO)','r','COLEGIO MUNICIPAL LO DE LOBO',0),('ESCUELA LO CARTAGENA','r','COLEGIO MUNICIPAL LO CARTAGENA',0),
('ESCUELA.*ESMERALDA','r','COLEGIO MUNICIPAL LA ESMERALDA',0),('ESCUELA.*POPETA','r','ESCUELA GUSTAVO BISQUERTT S',0),('ESCUELA (DE )?APALTA','r','COLEGIO MUNICIPAL DE APALTA',0),
('SANTA TERESA','r','ESCUELA SANTA TERESA DE AVILA',0),('MANUEL FCO CORREA','r','COLEGIO MANUEL FRANCISCO CORREA',0),
('ESCUELA RIO CLARO','r','ESCUELA LA ISLA EMMA ESCOBAR DE LAGOS','La Escuela Río Claro estaba en La Isla. Se marca la escuela que hoy funciona en ese sector.'),
('ESCUELA HUILQ|ESCUELA HUILQUIO','s','LOC El Trebal Huilquío',0),('ESCUELA RINCONADA','s','LOC Malambo',0),
('POSTA.*POPETA','r','POSTA DE SALUD RURAL POPETA',0),('POSTA.*CARTAGENA','r','POSTA DE SALUD RURAL LO CARTAGENA',0),('POSTA.*(LO DE LOBO)','r','POSTA DE SALUD RURAL LO DE LOBOS',0),
('POSTA.*(ESMERALDA|ESMERLADA)','r','POSTA DE SALUD RURAL ESMERALDA',0),('POSTA.*CERRILLO','r','POSTA DE SALUD RURAL CERRILLOS RENGO',0),
('(CESFAM|SALUD|CONSULTORIO).*ROSARIO','r','CENTRO DE SALUD FAMILIAR ROSARIO',0),
('RETEN','r','RETEN POPETA',0),('GIMNASIO MUNICIP(AL)? DE RENGO|GIMNASIO MUNICIPAL RENGO|GIMNASIO MUNICIP','r','GIMNASIO MUNICIPAL DE RENGO',0),
('ESTADIO DE ROSARIO','r','ESTADIO MUNICIPAL DE ROSARIO',0),('COMPLEJO DEPORTIVO (DE )?ROSARIO','r','ESTADIO MUNICIPAL DE ROSARIO','El nombre dice «Complejo Deportivo de Rosario». Se marca el Estadio Municipal.'),
# agua potable rural
(r'(APR|A P R|SSR|SANITARIO RURAL|AGUA POTABLE).*PUEBLO HUNDIDO','r','APR PUEBLO HUNDIDO',0),(r'(APR|A P R|SSR|SANITARIO RURAL).*(LO CARTAGENA)','r','APR LO CARTAGENA',0),
(r'(APR|A P R|SSR).*(LO DE LOBOS)','r','APR LO DE LOBOS',0),(r'(APR|A P R).*(LA CHIMBA)','r','APR LA CHIMBA',0),(r'(APR|A P R).*CHANQUEAHUE','r','APR CHANQUEAHUE',0),
(r'(APR|A P R).*(HUILQUIO)','r','APR HUILQUIO',0),(r'(APR|A P R).*MALAMBO','r','APR RINCONADA DE MALAMBO',0),(r'(APR|A P R|SSR|AGUA POTABLE RURAL).*POPETA','r','APR POPETA',0),
(r'A P R.*ESMERALDA','r','APR COLONIA ESMERALDA',0),
# calles
('FRANCISCO RUIZ','c','FRANCISCO RUIZ',0),('AVENIDA MADRID','c','MADRID',0),('AV EL CIPRES','c','EL CIPRES',0),('COLO COLO','c','COLO COLO',0),('CALLE LIBERTAD','c','LIBERTAD',0),
('GUANGUALI NORTE','c','GUANGUALI NORTE',0),('GUANGUALI SUR','c','GUANGUALI SUR',0),('QUINTALBA','c','QUINTALBA',0),('EL RODEO','c','EL RODEO',0),('LAUTARO','c','LAUTARO( NORTE)?',0),
('LAS MERCEDES','c','LAS MERCEDES',0),('ESCRIBANOS','c','LOS ESCRIBANOS',0),('CAUPOLICAN','c','CAUPOLICAN',0),('ARAUCO','c','ARAUCO',0),('SAN MARTIN','c','SAN MARTIN',0),
('CHORRILLOS','c','CHORRILLOS',0),('LA ARAUCANA','c','LA ARAUCANA',0),('RIQUELME','c','RIQUELME',0),('TOMAS VALENCIA','c','TOMAS VALENCIA',0),('LAS TORRES','n','No hay una avenida con ese nombre en el mapa de Rengo.',0),
('ERCILLA','c','ALONSO DE ERCILLA',0),('CALLE RENGO','c','RENGO',0),
# sectores
('LA ISLA','s','JUNTA DE VECINOS LA ISLA',0),('LAS PATAGUAS','s','LOC Las Pataguas',0),('LAS NIEVES','s','LOC Las Nieves',0),('CHANQUEAHUE','s','LOC Chanqueahue',0),('LO CARTAGENA','s','LOC Lo Cartagena',0),
('LO DE LOBO|LA GLORIA LO','s','LOC Lo de Lobo',0),('HUILQU?IO','s','LOC El Trebal Huilquío',0),('CHOAPINOS','s','LOC Los Choapinos',0),('EL RETIRO','s','LOC El Retiro',0),('CAMARICO','s','LOC Camarico',0),
('GOMEROS','s','LOC Los Gomeros',0),('CESARES','s','LOC Los Césares',0),('CERRILLO','s','LOC Cerrillos',0),('MALAMBO','s','LOC Malambo',0),('LA CHIMBA','s','LOC La Chimba',0),('ESMERALDA','s','LOC Esmeralda',0),
('POPETA','s','LOC Popeta',0),('ROSARIO','s','LOC Rosario',0),('PARQUE ORIENTE','s','GIMNASIO POLIDEPORTIVO ORIENTE',0),
('RENGO URBANO|CIUDAD (DE )?RENGO|CALLES DE RENGO|AGUA POTABLE DE RENGO|RED ALCANTARILLADO RENGO|REGISTRO CIVIL|REG CIVIL','s','LOC Rengo',0),
('VARIOS SECTORES|DIVERSOS SECTORES|DIV SECTORES|3 SECTORES','v',0,0),
]
TIP={'v':'Reúne varios lugares.','k':'Es para toda la comuna.','n':'El nombre y la ficha no indican el lugar.'}
CAL={'BISQUERT':'avenida José Bisquertt','RIQUELME':'avenida Ernesto Riquelme','CONDELL':'Carlos Condell','TOMAS VALENCIA':'José Tomás Valencia','CALLEJON MICHIMALONCO':'callejón Michimalonco','COLO COLO':'Colo-Colo','GUANGUALI NORTE':'Guangualí Norte','GUANGUALI SUR':'Guangualí Sur','CAUPOLICAN':'Caupolicán','SAN MARTIN':'San Martín','MANUEL RODRIGUEZ':'Manuel Rodríguez','ARMANDO MARTINEZ':'Armando Martínez','REPUBLICA DE HUNGRIA':'avenida República de Hungría','ALONSO DE ERCILLA':'avenida Alonso de Ercilla','GENERAL MANUEL BAQUEDANO':'General Manuel Baquedano','JOSE RAMIREZ ALLENDE':'avenida José Ramírez Allende','CHAPETON':'El Chapetón','LAS INDUSTRIAS':'avenida Las Industrias','EL CIPRES':'El Ciprés','RENGO':'avenida Rengo','RENATO CORREA':'Doctor Renato Correa'}
def calles(t):
    o=[CAL.get(x) or ' '.join(w.capitalize() if i==0 or len(w)>3 else w.lower() for i,w in enumerate(x.split())) for x in ([t] if t=='BUQUES Y MADERAS' else re.split(r' Y (?!MADERAS)',t.split('(')[0].strip()))]
    o=[x.replace('Buques y maderas','Buques y Maderas') for x in o];return o[0] if len(o)<2 else ', '.join(o[:-1])+' y '+o[-1]
QUE={'LOC ':'la localidad de ','AV ':'el área verde ','VS ':'el conjunto ','APR ':'el servicio de agua potable rural de ','JI ':'el jardín infantil '}
def limpia(n):
    for k,t in QUE.items():
        if n.startswith(k):return t+n[4 if k in('LOC ','APR ') else 3:]
    return {'Junta de Vecinos La Isla':'el sector La Isla','Gimnasio Polideportivo Oriente':'el Gimnasio Polideportivo Oriente','Rengo':'la estación de trenes de Rengo','Rosario':'la estación de trenes de Rosario'}.get(n,n)
def ubica(c,nom,loc):
    t=N(nom);regla=next((r for r in R if (re.search('(^|\\|)='+c+'(\\||$)',r[0]) if r[0][0]=='=' else re.search(r[0],t))),None)
    if not regla:return dict(g='n',e=TIP['n'])
    p,g,l,m=regla;z='O' if g=='c@O' else 'R';g=g[0]
    if g in'vkn':return dict(g=g,e=l or TIP[g])
    fu='la ficha oficial' if loc and p[0]=='=' else 'el nombre del proyecto'
    if g=='c':
        a=l if isinstance(l,tuple) else (l,)
        if isinstance(l,list):
            h=[(x,calle(x,z)) for x in l];fa=[x for x,q in h if not q];h=[q for q in h if q[1]]
            if fa:print('FALTA',c,fa,file=sys.stderr)
            a=(' Y '.join(x for x,_ in h),);s=(h[0][1][0],[g for _,q in h for g in q[1]],'')
        else:s=calle(a[0],z,*a[1:])
        if not s:print('SIN CALLE',c,nom,l,file=sys.stderr);return dict(g='n',e='El mapa no trae el trazado de la calle que nombra el proyecto.')
        return dict(g='c',u=round(s[0][0],6),v=round(s[0][1],6),n=calles(a[0]),ln=s[1],d=1 if m else 0,t=1 if s[2] else 0,f=fu,e=m or ('La calle está en %s. Se marca %s.'%(fu,'solo el tramo indicado' if s[2] else 'el recorrido completo, aunque la obra pudo ser un tramo')))
    q=L.get(N(l))
    if not q:print('SIN LUGAR',c,nom,l,file=sys.stderr);return dict(g='n',e=TIP['n'])
    return dict(g=g,u=round(q[1],6),v=round(q[2],6),n=limpia(q[0]),d=1 if m and 'seguridad' not in m else 0,f=q[3],e=m or ('El lugar está en %s.'%fu if g=='r' else 'Solo se conoce el sector. El punto es una referencia.'))
if __name__=='__main__':
    P=J('..','prioridad-inversion.json')['proyectos'];O={q['c']:q for q in J('datos','bip_oficial.json')['iniciativas']};H={q['c'] for q in P}
    X=[dict(c=q['c'],n=q['n'],a0=q['a0'],a1=q['a1'],m=q['m'],e=q['e'],o=0) for q in P]+[dict(c=q['c'],n=q['n'],a0=q['a0'],a1=q['a1'],m=q['m'],e=q['e'],o=1) for q in O.values() if q['c'] not in H]
    for x in X:x['p']=ubica(x['c'],x['n'],(O.get(x['c']) or {}).get('l'))
    json.dump(dict(proyectos=X),open(os.path.join(M,'datos','bip_lugares.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    c=collections.Counter(x['p']['g'] for x in X);print(len(X),dict(c),'deducidos',sum(x['p'].get('d',0) for x in X))
