"""Ubica los proyectos de Rengo financiados por la SUBDERE y escribe los datos del portal.
Lee datos/subdere_oficial.json (sub_oficial.py), sub_lugares.txt (la decisión revisada de cada lugar), datos/subdere_cartera_2026-06-12.js (la cartera
que tenía el portal: de ahí salen los id y el eje asignado por SECPLAC) y datos/subdere_ubicacion_previa.json (ubicaciones del portal de diciembre de 2026).
Escribe ../subdere-data.js, ../subdere-geo.json y ../subdere-fichas.json.   Uso: python3 sub_lugares.py
Orden de la evidencia: coordenada escrita en la ficha SUBDERE, si calza con el lugar que nombra el proyecto; lugares, calles y cruces que nombra la ficha
o el nombre; ubicación anterior del portal. Las coordenadas que caen en otro sector del nombrado no se usan."""
import json,os,re,math,sys,collections
import bip_lugares as B, bip
A=os.path.dirname(os.path.abspath(__file__));M=A+'/..';P=M+'/..'
LON=lambda u:round(u*.503-70.965,5);LAT=lambda v:round(-34.274-v*.339,5)
def utm(E,N):
    a,f,k=6378137.0,1/298.257223563,.9996;e=f*(2-f);p_=e/(1-e);x=E-5e5;m=(N-1e7)/k/(a*(1-e/4-3*e*e/64-5*e**3/256));h=(1-math.sqrt(1-e))/(1+math.sqrt(1-e))
    p=m+(3*h/2-27*h**3/32)*math.sin(2*m)+(21*h*h/16)*math.sin(4*m)+(151*h**3/96)*math.sin(6*m);C=p_*math.cos(p)**2;T=math.tan(p)**2;n=a/math.sqrt(1-e*math.sin(p)**2);r=a*(1-e)/(1-e*math.sin(p)**2)**1.5;D=x/(n*k)
    return math.degrees(p-(n*math.tan(p)/r)*(D*D/2-(5+3*T+10*C-4*C*C-9*p_)*D**4/24)),math.degrees((D-(1+2*T+C)*D**3/6)/math.cos(p))-69
def pares(s):
    """coordenadas escritas en la ficha: grados, minutos y segundos, o UTM huso 19 sur"""
    d=[(int(m[1]),int(m[1])+int(m[2])/60+float(m[3].replace(',','.'))/3600) for m in re.finditer(r"(3[34]|7[01])\s*[°º|]\s*(\d{1,2})\s*['´’]\s*(\d+(?:[.,]\d+)?)",s)]
    n=[float(x) for x in re.findall(r'(?<![\d.,])(\d{6,8}(?:\.\d+)?)(?![\d])',s)]
    return [(-a[1],-b[1]) for a,b in zip([x for x in d if x[0]<50],[x for x in d if x[0]>50])]+[utm(a,b) for a,b in zip([x for x in n if 3e5<x<3.6e5],[x for x in n if 6.1e6<x<6.25e6])]
def dentro(la,lo):
    y,x=int(B.V(la)*B.MK.shape[0]),int(B.U(lo)*B.MK.shape[1]);return 0<=y<B.MK.shape[0] and 0<=x<B.MK.shape[1] and bool(B.MK[y,x])
O=json.load(open(M+'/datos/subdere_oficial.json',encoding='utf-8'))
v=open(M+'/datos/subdere_cartera_2026-06-12.js',encoding='utf-8').read();V=json.JSONDecoder().raw_decode(v[v.index('{'):])[0]['proyectos'];VC={p['cod']:p for p in V}
G0={p['id']:p['puntos'] for p in json.load(open(M+'/datos/subdere_ubicacion_previa.json',encoding='utf-8'))['proyectos']};G0C={p['cod']:G0.get(p['id'],[]) for p in V}
T={}
for l in open(A+'/sub_lugares.txt',encoding='utf-8'):
    if l[0]!='#':c,n,w=l.rstrip('\n').split('|');assert c not in T,c;T[c]=(n,w)
OF={p['cod']:p for p in O['proyectos']};assert set(T)==set(OF)|{p['cod'] for p in O['registro']},set(T)^(set(OF)|{p['cod'] for p in O['registro']})
NIV={'r':'lugar','v':'villa','s':'localidad','c':'calle','x':'cruce'};AN={'k':'Es para toda la comuna.','v':'Abarca varios lugares.','n':'No hay evidencia del lugar.'}
def linea(ln):return [[[LAT(q[i+1]),LON(q[i])] for i in range(0,len(q),2)] for q in ln]
def lugares(c,w):
    if w[0]=='-':k,_,t=w[1:].partition(':');return [],[k,t or AN[k]]
    o=[];f=OF.get(c,{})
    for x in w.split(';;'):
        k,_,r=x.partition(':');q=None
        if k[0] in 'ot' and k[1:].isdigit():
            z=pares((f['x']+' ; '+f['y']) if k[0]=='o' else f['localidades'])[int(k[1:])-1];assert dentro(*z),(c,z);n,_,t=r.partition(':')
            q=dict(lat=round(z[0],5),lon=round(z[1],5),prec=NIV[n],ref=t,fuente='Coordenada escrita en la ficha SUBDERE',of=1)
        elif k[0]=='g':
            z=G0C[k[2:] or c];assert z,(c,k)
            for g in z:o.append(dict(lat=g['lat'],lon=g['lon'],prec=g['prec'],ref=r or re.sub(r'[«»]','',re.sub(r'\s*\([^)]*\)?','',g['ref'])).strip().replace('calle ','').capitalize() if False else (r or re.sub(r'\s*\([^)]*\)?','',g['ref'].replace('«','').replace('»','')).strip()),fuente='Ubicación anterior del portal, sobre OpenStreetMap (ODbL)'))
            continue
        elif k=='x':
            n,_,t=r.partition(':');n,_,z=n.partition('@');a,b=n.split(',');p=B.cruce(B.tramos(a,z or 'R'),B.tramos(b,z or 'R'))
            if not p:print('SIN CRUCE',c,n);continue
            q=dict(lat=LAT(p[1]),lon=LON(p[0]),prec='cruce',ref=t,fuente=B.OS)
        elif k=='c':
            n,_,t=r.partition(':');n,_,z=n.partition('@');s=B.calle(n.split(',')[0],z or 'R',*n.split(',')[1:])
            if not s:print('SIN CALLE',c,n);continue
            if ',' in n and not s[2]:print('SIN TRAMO',c,n)
            q=dict(lat=LAT(s[0][1]),lon=LON(s[0][0]),prec='tramo' if s[2] else 'calle',ref=t,fuente=B.OS,ln=linea(s[1]))
        else:
            n,_,t=r.partition(':');l=B.L.get(B.N(n))
            if not l:print('SIN LUGAR',c,n);continue
            q=dict(lat=LAT(l[2]),lon=LON(l[1]),prec=NIV[k],ref=t or re.sub(r'^(LOC|AV|VS|APR) ','',l[0]).replace('JI ','Jardín infantil '),fuente=l[3])
        o.append(q)
    for q in o:
        r=q['ref']
        for a,b in(('las Hojas','Las Hojas'),('Cobil','Cóbil'),('Asuncion','Asunción'),('Antilen','Antilén'),('Basica','Básica'),('Victor','Víctor'),('de Avila','de Ávila'),('Faundez','Faúndez'),('Valentin','Valentín')):r=r.replace(a,b)
        q['ref']=r[:1].upper()+r[1:]
    return o,None
PAR='La ficha nombra más puntos. Se marcan los que el mapa permite ubicar.'
NOTA={'1-B-2019-151':PAR,'1-C-2019-1327':PAR,'1-C-2017-875':PAR,'61150354':PAR,'61150146':PAR,'6115180901-C':PAR,'6115160901':PAR,'6115171001':PAR,
 '1-C-2022-1462':'La coordenada de la ficha cae cerca de Rosario, lejos de las dos villas, y no se usó.','1-C-2022-1216':'La coordenada de la ficha queda a 1,7 km del punto que el mapa da a El Sauce. Falta confirmarla.',
 '6115260701-C':'Otra ficha de SUBDERE ubica la Villa Los Alerces en Rosario. Falta confirmar que sea la misma.','1-C-2016-1476':'Las coordenadas son las que la ficha da para cada cancha.'}
EST={'PROYECTOS CERRADOS':'Cerrado','PROYECTOS EN EJECUCION':'En ejecución','PROYECTOS CON RECURSOS ASIGNADOS':'Recursos asignados','PROYECTOS ELEGIBLES':'Elegible','PROYECTOS EN EVALUACION TECNICA':'En evaluación técnica','PROYECTOS EN CREACION':'En creación'}
PRG=lambda t:re.match(r'\(([^)]+)\)',t)[1]
# nombres propios que ya se escribieron bien en la tabla, para pasar las descripciones a minúsculas
PR=dict(bip.PRO)
for n,w in T.values():
    for x in re.findall(r'(?<=\s)[A-ZÁÉÍÓÚÑ][a-záéíóúñü]{2,}',n+' '+w):
        if x not in('El','La','Los','Las','Del','Construcción','Abarca','Son','Está','Es','Calle','Edificio','Sector','Cancha','Área','Sede','Multicancha','Multicanchas','Población','Colegio','Escuela','Extensión','Avenida','Norte','Sur','Oriente'):PR.setdefault(x.lower(),x)
# ortografía de las descripciones de la fuente; el nombre oficial se conserva tal cual en la ficha
ORT=dict(q.split('>') for q in """instalcion>instalación,arbirizacion>arborización,contratcion>contratación,evalucion>evaluación,ademas>además,albañileria>albañilería,arboles>árboles,basicamente>básicamente,boleteria>boletería,callejon>callejón,camamrines>camarines,cesped>césped,chile>Chile,construira>construirá,consultorias>consultorías,diaz>Díaz,errazuriz>Errázuriz,escobar>Escobar,exitente>existente,funcionara>funcionará,futbol>fútbol,grafittis>grafitis,hara>hará,haza>Haza,hidrico>hídrico,hormigon>hormigón,implementara>implementará,abordara>abordará,ingenieria>ingeniería,metalica>metálica,multiple>múltiple,publicas>públicas,realizaran>realizarán,repititivas>repetitivas,senapred>Senapred,señaleticas>señaléticas,subdere>SUBDERE,subterraneas>subterráneas,subterraneo>subterráneo,tambien>también,tecnicas>técnicas,transito>tránsito,traves>través,vechicular>vehicular,epunewen>Epu Newen,deportivopueblo>deportivo Pueblo""".split(','))
def orto(l):return ORT.get(l) or (re.sub('cion$','ción',l) if re.search('[a-z]{3}cion$',l) else l)
def texto(t):
    if not t:return ''
    t=re.sub(r'\s+',' ',t);w=re.split(r"([^A-Za-zÁÉÍÓÚÑÜáéíóúñü]+)",t);o=[]
    for i,x in enumerate(w):
        l=x.lower();o.append(x if i%2 else x.upper() if x.upper() in('SSR','APR','LED','PVC','SERVIU','ESSBIO','DIDECO','VTF','JUNAEB','UOCT','RSD','PMB','PMU','II','III','IV') else PR.get(l) or bip.TILD.get(l) or orto(l))
    r=''.join(o);r=re.sub(r'\bi\. ?(l\. ?)?[Mm]unicipalidad','Municipalidad',r);r=re.sub(r'(^|[.!?:] +|[•*-] ?)([a-záéíóúñ])',lambda m:m[1]+m[2].upper(),r)
    if len(r)>620:r=r[:620].rsplit(' ',1)[0].rstrip(',;:')+'…'
    return r
D,GE,FI,SI=[],[],{},[];mid=max(p['id'] for p in V)
for p in O['proyectos']:
    z=VC.get(p['cod']);n,w=T[p['cod']]
    if z:i=z['id']
    else:mid+=1;i=mid
    q=dict(id=i,cod=p['cod'],nombre=n,programa=z['programa'] if z else PRG(p['programa']),sub=(z['sub'] if z else p['tipologia']),estado=EST[p['etapa']],detalle=p['estado'],anio=p['anio'],monto=p['aporte'] or None,eje=z['eje'] if z else None,fpres=p['presentado'],fterm=p['termino'])
    if z and(z['monto'] or 0)!=(p['aporte'] or 0):print('MONTO',p['cod'],z['monto'],p['aporte'])
    if z and z['anio']!=p['anio']:print('AÑO',p['cod'],z['anio'],p['anio'])
    D.append(q);l,s=lugares(p['cod'],w)
    if l:GE.append(dict(id=i,puntos=l,**({'nota':NOTA[p['cod']]} if p['cod'] in NOTA else {})))
    else:SI.append(dict(id=i,tipo=s[0],motivo=s[1]))
    f=dict(of=p['nombre'],ap=p['aprobado'],mo=p['modalidad'],co=p['contratado'],nc=p['contratos'],tr=p['transferido'],re=p['rendido'],rg=p['reintegrado'],ci=p['cierre'],bip=p['bip'],d=texto(p['descripcion']),fi=p['ficha']);FI[i]={k:x for k,x in f.items() if x not in('',0,None)}
for p in O['registro']:
    mid+=1;n,w=T[p['cod']];D.append(dict(id=mid,cod=p['cod'],nombre=n,programa=p['programa'],sub='',estado='Registro 2009-2013',detalle='Sin estado en la fuente',anio=p['anio'],monto=p['monto'] or None,eje=None,fpres='',fterm='',reg=1))
    l,s=lugares(p['cod'],w);FI[mid]=dict(of=p['nombre'])
    if l:GE.append(dict(id=mid,puntos=l))
    else:SI.append(dict(id=mid,tipo=s[0],motivo=s[1]))
D.sort(key=lambda q:q['id']);GE.sort(key=lambda q:q['id'])
RT=[dict(id=p['id'],cod=p['cod'],nombre=bip.natural(p['nombre']),estado=p['estado'],anio=p['anio'],monto=p['monto']) for p in V if p['cod'] not in OF]
NR={'1-C-2023-847':'Mejoramiento de señalización, demarcación y seguridad vial en varios sectores','1-C-2024-893':'Mejoramiento de las aceras de Fortunato Venegas y Errázuriz','1-C-2023-1910':'Cierros perimetrales de las multicanchas Domingo Paredes y Villa El Romeral','1-C-2023-2024':'Cierros perimetrales de la multicancha Villa Los Alerces y del Estadio de Rosario'}
for p in RT:p['nombre']=NR[p['cod']]
W=lambda f,o,pre='',post='':open(P+'/'+f,'w',encoding='utf-8').write(pre+json.dumps(o,ensure_ascii=False,separators=(',',':'))+post)
W('subdere-data.js',dict(actualizado=O['plataforma'],descarga=O['descarga'],fuente='Portal Ciudadano de Inversión Local, SUBDERE en Línea',comuna='Rengo (06115)',proyectos=[q for q in D if not q.get('reg')],registro=[q for q in D if q.get('reg')],retirados=RT),'window.SUBDERE_DATA=',';\n')
W('subdere-geo.json',dict(generado=O['descarga'],fuentes=[dict(nombre='Coordenadas escritas en las fichas de la SUBDERE',url=O['url'],licencia='Información pública',consulta=O['descarga'])]+json.load(open(M+'/datos/subdere_ubicacion_previa.json',encoding='utf-8'))['fuentes'],proyectos=GE,sin_ubicacion=SI))
W('subdere-fichas.json',FI)
C=collections.Counter
print(len(D),'proyectos;',len(GE),'ubicados en',sum(len(q['puntos']) for q in GE),'lugares;',len(SI),'aparte',C(s['tipo'] for s in SI));print('con coordenada oficial',sum(any(p.get('of') for p in q['puntos']) for q in GE),C(p['prec'] for q in GE for p in q['puntos']));R=[q['id'] for q in D if q.get('reg')];print('registro ubicados',sum(q['id'] in R for q in GE),'de',len(R));print('retirados',[r['cod'] for r in RT])
