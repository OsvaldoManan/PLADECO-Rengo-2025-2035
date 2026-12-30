"""Mapa «Evolución histórica de Rengo»: proyectos de las cuentas públicas por lugar, año y estado informado.
Lee ../../inteligencia/historico/{base,proyectos}.json (los crea Historico_Gestion_Rengo/12_Scripts/exportar_portal.py).
Las cuentas no informan coordenadas: el punto es un recinto, una calle, un sector o el centro de la localidad (inteligencia/historico/ubicacion.json).
Los proyectos de cámaras y alarmas no se ubican."""
import json,re,os,sys,collections
A=os.path.dirname(os.path.abspath(__file__))+'/../..'
CL=[('#5946A8','Terminado',{'Terminado'}),('#147A45','En ejecución',{'En ejecución'}),('#2F74B0','Con recursos o en trámite',{'Financiado','Aprobado','En licitación'}),('#C2571A','En formulación o postulado',{'Formulado','Postulado'}),('#7B8794','Sin estado indicado',{'Estado no indicado'})]
SEG=re.compile(r'(?i)c[aá]maras? de (video ?)?(seguridad|vigilancia)|mantenimiento de c[aá]maras|alarma|televigilancia') # la misma regla de exportar_portal.py
CAT=['Educación','Salud','Pavimentos y veredas','Puentes y pasarelas','Plazas','Parques','Deporte','Sedes y equipamiento comunitario','Seguridad','Alumbrado público','Agua potable','Alcantarillado y saneamiento','Vivienda','Medio ambiente','Vialidad y tránsito','Otros proyectos']
def cat(t,n):
    n=n.lower();h=lambda x:re.search(x,n)
    if h('puente|pasarela'):return 3
    if h('luminaria|alumbrado|iluminaci'):return 9
    if t==3:return 0
    if t==4:return 1
    if t==5:return 6
    if t==9:return 12
    if h('alcantarill|aguas? servidas|saneamiento|colector|uniones? domiciliaria|ptas'):return 11
    if t==2 or h('agua potable|apr\\b'):return 10
    if h('residuo|recicla|descontamina|punto limpio|ambiental|arboriza|microbasural|esteriliza'):return 13
    if h('paviment|vereda|asfalt|carpeta|acera'):return 2
    if t==8:return 5 if h('parque') else 4
    if t==10:return 7
    if t==7 or h('seguridad|patrulla|bomber'):return 8
    if t==6 or h('semáforo|semaforiza|vial|ciclov|calle|camino|cruce'):return 14
    return 15
EJE=[(1,'Desarrollo social'),(2,'Economía local'),(3,'Educación, cultura e identidad'),(4,'Infraestructura y medio ambiente'),(5,'Seguridad'),(6,'Modernización de la gestión')]
NIV={3:'Recinto con ubicación oficial',7:'Recinto ubicado en OpenStreetMap',4:'Calle identificada',5:'Sector o población',6:'Centro de la localidad'}
def mapas(h):
    R=lambda n:json.load(open(f'{A}/inteligencia/historico/{n}.json',encoding='utf-8'))
    B,P,U=R('base'),R('proyectos'),R('ubicacion')['p']
    js=open(f'{A}/nucleo/territorios.js',encoding='utf-8').read();T={q['id']:q for q in json.JSONDecoder().raw_decode(js,js.index('window.TERRITORIOS=')+19)[0]['loc']}
    L,I,F=[],{},[];D=[d['k'] for d in B['dirs']];años=collections.Counter();nc=collections.Counter()
    def lugar(n,la,lo,k):
        c=(round(la,5),round(lo,5),k)
        if c not in I:I[c]=len(L);L.append([n,round(h['u'](lo),6),round(h['v'](la),6),k])
        return I[c]
    for p in P:
        if SEG.search(p[1]):continue
        q=U.get(p[0])
        if q and q[1] is not None:l=[lugar(q[3],q[1],q[2],7 if q[0]==3 and 'OpenStreetMap' in q[5] else q[0])]
        else:l=[lugar(T[x[0]]['n'],T[x[0]]['y'],T[x[0]]['x'],6) for x in p[14] if x[0].startswith('loc')]
        if not l:continue
        ult={}
        for e in p[13]:
            if e[0]>=2010:ult[e[0]]=next(i for i,z in enumerate(CL) if e[1] in z[2])
        if not ult:continue
        for a in ult:años[a]+=1
        c=cat(p[18],p[1]);nc[c]+=1
        F.append([p[0],p[1],c,D.index(p[9]) if p[9] in D else -1,p[17],int(p[10] or 0),l,sorted(ult.items())])
    print('Evolución histórica:',len(F),'proyectos en',len(L),'lugares;',', '.join(f'{CAT[c]} {k}' for c,k in nc.most_common()),file=sys.stderr)
    return [dict(k='historico',t='Transformación histórica de Rengo',d='Proyectos que nombran las cuentas públicas, por lugar y estado. Elige qué ver, mueve el año o compara dos años.',
      n='Las figuras son símbolos, no edificios. Muestran lo que informó cada cuenta, no lo construido ni el estado de hoy. Las cuentas no traen coordenadas: el punto es un recinto, una calle, un sector o el centro de la localidad. Un proyecto que nombra dos lugares aparece en ambos. No se ubican los proyectos de cámaras y alarmas. No se encontró la cuenta de 2012.',
      f='Cuentas públicas de la Municipalidad de Rengo, 2010-2025. Ubicación de recintos y sectores: Ministerio de Educación, Ministerio de Salud, JUNJI, Integra, MINVU, SUBDERE y OpenStreetMap (ODbL). Localidades: Censo 2024, INE.',u='https://osvaldomanan.github.io/PLADECO-Rengo-2025-2035/Portal_PLADECO/#historico-gestion/atlas',
      l=[[c[0],c[1],''] for c in CL],v='valle',tg=1,s={'a':2010,'b':2025,'m':'hasta','d':2025,'sin':1},b=[[a,años[a]] for a in range(2010,2026) if años[a]],bu='proyectos con lugar identificado, nombrados cada año',
      hp=dict(p=L,c=CAT,d=[d['n'] for d in B['dirs']],f=B['fon'],e=EJE,n=NIV,r=F))]
