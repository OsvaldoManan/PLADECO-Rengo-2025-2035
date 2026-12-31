"""Ficha única por proyecto: une el Banco Integrado de Proyectos, SUBDERE y las cuentas públicas de Rengo sin sumar dos veces un monto.
Entradas: las bases ya publicadas del portal, la planilla «Proyectos BIP (1).xlsx» y uniones.txt. Salida: fichas.json."""
import json,re,csv,os,math,unicodedata,collections as C,openpyxl
A=os.path.dirname(os.path.abspath(__file__));P=A+'/../';R0=P+'../';H=R0+'Historico_Gestion_Rengo/19_Cruce_Territorial/datos/';D=P+'07_Maqueta_3D/datos/'
J=lambda f:json.load(open(f,encoding='utf-8'))
R=lambda n:list(csv.DictReader(open(H+n+'.csv',encoding='utf-8-sig'),delimiter=';'))
def llano(t):
    t=unicodedata.normalize('NFD',t.lower());return re.sub(r'[^a-z0-9]+',' ',''.join(c for c in t if unicodedata.category(c)!='Mn')).strip()
SW=set('de del la las los el en y a e con para por comuna rengo ciudad sector region sexta etapa proyecto obra obras diversos varios localidad municipal municipalidad calle avenida avda av villa poblacion pob n i ii iii o u al su se entre'.split())
AL={'construccion':'constr','const':'constr','constr':'constr','mejoramiento':'mejor','mejoram':'mejor','reposicion':'repos','repos':'repos','conservacion':'conserv','ampliacion':'ampl','reparacion':'repar','adquisicion':'adquis','instalacion':'instal','habilitacion':'habil','normalizacion':'normal','actualizacion':'actual','diseno':'disen'};GEN=set(AL.values())
pal=lambda t:{AL.get(x,x[:-1] if x.endswith('s') and len(x)>4 else x) for x in llano(t).split() if x not in SW and (len(x)>2 or x.isdigit())}
bip=J(D+'bip_lugares.json')['proyectos'];ofi=J(D+'bip_oficial.json');so=J(D+'subdere_oficial.json');geo=J(P+'subdere-geo.json');fic=J(P+'subdere-fichas.json')
sd=open(P+'subdere-data.js',encoding='utf-8').read();sd=json.JSONDecoder().raw_decode(sd[sd.index('{'):])[0]
cp=R('proyectos');obras=J(P+'vecinos/obras.json')['obras'];ofn={x['cod']:x['nombre'] for x in so['proyectos']+so['registro']}
S={x['id']:x for x in sd['proyectos']+sd['registro']+sd['retirados']};ret={x['id'] for x in sd['retirados']};CP={x['id_proyecto']:x for x in cp};B={x['c']:x for x in bip}
# ── parecido entre nombres, con más peso para las palabras poco frecuentes ──
N={('B',c):(x['n'],x['a0'],x['a1']) for c,x in B.items()}
N.update({('S',i):(ofn.get(x['cod'],x['nombre']),x['anio'],x['anio']) for i,x in S.items()});N.update({('C',i):(x['proyecto'],int(x['primer_anio']),int(x['ultimo_anio'])) for i,x in CP.items()})
W={k:pal(v[0]) for k,v in N.items()};df=C.Counter(t for s in W.values() for t in s);wt=lambda t:math.log(len(N)/df[t])*(.35 if t in GEN else 1);pe={k:sum(map(wt,s)) for k,s in W.items()}
def sim(a,b):
    c=W[a]&W[b];return 2*sum(map(wt,c))/(pe[a]+pe[b]) if c else 0
# ── uniones: primero el código, después lo revisado a mano y al final el nombre igual ──
pad={}                                   # registro -> proyecto
como={};pos=C.defaultdict(list);no=C.defaultdict(set);man={}
for l in open(A+'/uniones.txt',encoding='utf-8'):
    m=re.match(r'(\S+) ([=?x]) (.+)',l) if l[0] not in '#[\n' else None
    if m:
        k=('S',int(m[1][1:])) if re.fullmatch(r'S\d+',m[1]) else ('C',m[1]);assert k in N,m[1];d=[(z[0],z[1:] if z[0]=='B' else int(z[1:])) for z in m[3].split()]
        for z in d:assert z in N,z
        if m[2]=='=':man[k]=d[0]
        elif m[2]=='?':pos[k]+=d;no[k]|=set(d)
        else:no[k]|=set(d)
limpio=lambda c:re.sub(r'-0?.*$','',c) if re.match(r'\d{8}-',c) else c
porcod={x['cod']:('S',i) for i,x in S.items()};aviso=C.defaultdict(list);MAL={'304209278':'30429278'}
def une(k,d,c):pad[k]=d;como[k]=c
for i,x in S.items():
    b=limpio(x['cod'])
    if b in B:une(('S',i),('B',b),'codigo')
for k,d in man.items():
    if k[0]=='S' and k not in pad:une(k,d,'revisado')
solo={}                                  # códigos que solo aparecen en una cuenta pública
for i,x in CP.items():
    c=x['codigo_bip'];k=('C',i)
    if not c:continue
    if c in MAL:aviso[k].append('La cuenta pública escribe el código %s. Se corrigió a %s, que es el del Banco.'%(c,MAL[c]));c=MAL[c]
    d=('B',c) if c in B else porcod.get(c)
    if not d:d=('X',c);solo.setdefault(c,x)
    une(k,d,'codigo')
for k,d in man.items():
    if k[0]=='C' and k not in pad:une(k,d,'revisado')
base=[k for k in N if k[0]!='C'];dudosos=[]
for k in N:
    if k[0]!='C' or k in pad:continue
    c=sorted(((sim(k,d),d) for d in base if d not in no[k]),key=lambda q:(-q[0],q[1][0]!='B',str(q[1])))
    c=[q for q in c if q[0]>=.95 and N[q[1]][1]-2<=N[k][2] and N[k][1]<=N[q[1]][2]+6]
    if not c or k in pos and k not in man:continue
    # un mismo nombre en dos proyectos distintos no se une solo
    raiz={pad.get(q[1],q[1]) for q in c if q[0]>=c[0][0]-.02}
    if len(raiz)>1:dudosos.append((k,c[:3]));pos[k]+=[q[1] for q in c[:3]];continue
    une(k,c[0][1],'nombre')
def raiz(k):
    while k in pad:k=pad[k]
    return k
G=C.defaultdict(list)
for k in list(N)+[('X',c) for c in solo]:
    r=raiz(k)
    if r[0]!='C':G[r].append(k)
# ── historia en el Banco ──
hoja=openpyxl.load_workbook(R0+'Base de datos/Proyectos BIP (1).xlsx',read_only=True,data_only=True)['resultado'];hist=C.defaultdict(list);form={}
FU=lambda t:{'F.N.D.R.':'Fondo regional','SECTORIAL':'Ministerios','MUNICIPAL':'Municipal','EMPRESA':'Empresa','OTROS':'Otros','PRIVADO':'Privado'}.get(t.strip(),t.strip())
ET={'PERFIL':0,'PREFACTIBILIDAD':1,'FACTIBILIDAD':2,'DISEÑO':3,'EJECUCION':4,'OPERACION':5};ETN=['Perfil','Prefactibilidad','Factibilidad','Diseño','Ejecución','Operación']
RES={'RS','OT','FI','IN','RE','FA','AD','RA'}
for x in list(hoja.iter_rows(values_only=True))[1:]:
    if not x or not x[0]:continue
    c=str(x[0]).strip();m=re.search(r'Financiar:\s*(\d{4})-(.+)$',x[1] or '')
    if c not in B:raise SystemExit('código fuera de la lista: '+c)
    hist[c].append([int(x[2]),ET.get((m[2] if m else x[9]).strip(),-1),x[7] if x[7] in RES else '',round(x[8] or 0),round(x[12] or 0),' y '.join(FU(t) for t in (x[6] or '').split(' - '))]);form[c]=x[11]
for i in ofi['iniciativas']:
    c=i['c'];ya={h[0] for h in hist[c]};form[c]=i['i']
    for a,r in i['r']:
        if a not in ya:hist[c].append([a,-1,r if r in RES else '',0,i['m'] if a==i['a1'] else 0,'']);ya.add(a)
    if i['a1'] not in ya:hist[c].append([i['a1'],-1,'',0,i['m'],''])
for c in hist:hist[c].sort(key=lambda h:(h[0],h[1]))
# ── menciones de las cuentas públicas ──
docs={d['id_doc']:d for d in R('documentos')};men=C.defaultdict(list)
for m in R('menciones'):men[m['id_proyecto']].append(m)
gp={g['id']:g['puntos'] for g in geo['proyectos']};gs={g['id']:g['motivo'] for g in geo['sin_ubicacion']};obr={}
for o in obras:
    if o.get('c'):obr.setdefault(limpio(o['c']) if limpio(o['c']) in B else o['c'],o)
bonito={m[2]:m[1] for m in re.finditer(r'<td>([^<]+)<small>Código (\d{8})</small>',open(P+'index.html',encoding='utf-8').read())}   # nombres ya redactados en la tabla del Banco
APA={'k':'Abarca varios lugares o toda la comuna','v':'Abarca varios lugares o toda la comuna','n':'No se conoce el lugar'}
minus=lambda t:t if not t.isupper() else t
fichas=[];dn=sorted(docs);url=lambda m:docs[m['id_doc']]['url'] or m['url']
quien=lambda k:(k[1] if k[0]!='S' else S[k[1]]['cod'],{'B':'Banco','S':'SUBDERE','C':'Cuenta pública','X':'Cuenta pública'}[k[0]],S[k[1]]['nombre'] if k[0]=='S' else N[k][0] if k in N else solo[k[1]]['proyecto'])
rev=C.defaultdict(list)
for k,l in pos.items():
    for d in dict.fromkeys(l):
        if raiz(k)!=raiz(d):
            rev[raiz(d)].append(k)
            if raiz(k)[0]!='C':rev[raiz(k)].append(raiz(d))
SIT={'Terminado':'t','En ejecución':'e'}
for r,ks in G.items():
    b=B.get(r[1]) if r[0]=='B' else None;ss=sorted((S[k[1]] for k in ks if k[0]=='S'),key=lambda s:s['anio']);cc=[k for k in ks if k[0]=='C'];f={};av=[]
    f['c']=r[1] if r[0]!='S' else S[r[1]]['cod'];o=obr.get(f['c'])
    f['n']=o['n'] if o and o.get('n') else ss[-1]['nombre'] if ss else bonito.get(r[1],b['n']) if b else solo[r[1]]['proyecto']
    al=[s['cod'] for s in ss if s['cod']!=f['c']]
    if al:f['al']=al
    if b:
        if f['n']!=b['n']:f['no']=b['n']
        h=hist[r[1]];l=b['p'];se=ofi['sector'].get(r[1],'');f['b']={'h':h,'e':ofi['etapa'][r[1]][1],'q':form.get(r[1],''),'s':se}
        f['l']=[l.get('n') or APA.get(l['g'],'No se conoce el lugar'),'Lugar deducido' if l.get('d') else '']
    if ss:
        f['s']=[]
        for s in ss:
            z=fic.get(str(s['id']),{});t={'c':s['cod'],'a':s['anio'],'e':'Ya no figura en el listado al 30-12-2026. En junio de 2026: '+s['estado'].lower() if s['id'] in ret else s.get('detalle') or s['estado'],'m':s['monto'],'p':s.get('programa','')}
            for q,v in (('pr',s.get('fpres')),('ap',z.get('ap')),('te',s.get('fterm')),('ci',z.get('ci')),('co',z.get('co')),('tr',z.get('tr')),('re',z.get('re')),('rg',z.get('rg'))):
                if v:t[q]=v
            if s.get('reg'):t['r']=1
            if como.get(('S',s['id'])):t['u']=como['S',s['id']]
            f['s'].append(t)
        if 'l' not in f or not b.get('p',{}).get('n'):
            q=[u for s in ss for u in gp.get(s['id'],[])];f['l']=[q[0]['ref']+(' y %d más'%(len(q)-1) if len(q)>1 else ''),''] if q else f.get('l') or [gs.get(ss[-1]['id'],'No se conoce el lugar'),'']
    if cc:
        f['m']=[]
        for k in cc:
            for m in men[k[1]]:
                f['m'].append([int(m['anio_dato']),m['estado'] or 'Sin estado',int(float(m['monto_registrado'])) if m['monto_registrado'] else 0,dn.index(m['id_doc']),int(m['pagina'] or 0),CP[k[1]]['proyecto'],{'codigo':0,'nombre':1,'revisado':2}[como[k]],k[1]])
            av+=aviso[k]
            if CP[k[1]]['financiamiento'].startswith('SUBDERE') and not ss and r[0]=='B':av.append('Una cuenta pública lo atribuye a SUBDERE, pero no aparece en el listado que publica SUBDERE.')
        f['m'].sort(key=lambda m:(m[0],m[4]))
        ult=[m for m in f['m'] if m[0]==f['m'][-1][0]]
        cla={x['clase_estado'] for k in cc for x in men[k[1]] if x['clase_estado']=='Terminado'}
        if cla and b and f['b']['e'] in('Perfil','Diseño','Prefactibilidad'):av.append('Una cuenta pública lo da por terminado, pero en el Banco sigue en etapa de %s. Puede ser que el Banco no se haya actualizado o que se terminara solo una etapa.'%f['b']['e'].lower())
    if r[0]=='X':av.append('El código aparece en una cuenta pública, pero no en los listados del %s que usa el portal.'%('SUBDERE' if re.match(r'1-',r[1]) else 'Banco'));f['l']=['No se conoce el lugar','']
    if o:f['h']=[o['d'],o['e']]
    rel=[(z,1) for z in rev[r]]+[(z,0) for z in base if z!=r and raiz(z)!=r and pad.get(z) is None and z[0]==r[0] and r in W and len(W[r])>1 and sim(r,z)>=.8]
    v=[];ya=set()
    for z,q in rel:
        if z not in ya:ya.add(z);c,fu,n=quien(z);v.append([c,fu,n,q,'%d'%N[z][1] if z in N and N[z][1]==N[z][2] else '%d-%d'%N[z][1:3] if z in N else '',1 if z[0]=='C' else 0])
    if v:f['r']=v[:8]
    if av:f['av']=list(dict.fromkeys(av))
    a=[h[0] for h in f.get('b',{}).get('h',[])]+[s['a'] for s in f.get('s',[])]+[m[0] for m in f.get('m',[])];f['a']=[min(a),max(a)]
    fichas.append(f)
fichas.sort(key=lambda f:(-f['a'][1],-('b' in f)-('s' in f)-('m' in f),f['n']))
nf=lambda t:sum(1 for f in fichas if all(k in f for k in t));u=C.Counter(como[k] for k in como if raiz(k)[0]!='C')
res={'total':len(fichas),'bip':nf('b'),'subdere':nf('s'),'cuentas':nf('m'),'tres':nf('bsm'),'bip_subdere':nf('bs'),'bip_cuentas':nf('bm'),'subdere_cuentas':nf('sm'),'registros':len(bip)+len(S)+sum(1 for k in como if k[0]=='C'),'uniones':dict(u),'posibles':sum(len({raiz(d) for d in l if raiz(d)!=raiz(k)}) for k,l in pos.items()),'solo_cuenta':len(solo),'sin_unir':len(cp)-sum(1 for k in como if k[0]=='C')}
sal={'generado':'2026-12-31','resumen':res,'etapas':ETN,'docs':[[docs[d]['titulo'],docs[d]['url'],int(docs[d]['anio_gestion'])] for d in dn],
 'fuentes':[['Banco Integrado de Proyectos','Ministerio de Desarrollo Social y Familia. Postulaciones de 1997 a 2025 (planilla del equipo PLADECO) y datos abiertos al 30-11-2026.','https://bip.ministeriodesarrollosocial.gob.cl/'],['SUBDERE','Portal Ciudadano de Inversión Local, al 30-12-2026, y registro de asignaciones 2009-2013.','https://inversionmunicipal.subdere.gov.cl/'],['Cuentas públicas','Municipalidad de Rengo, 2007 a 2025. Faltan las de 2008, 2009 y 2012.','../#historico-gestion/biblioteca']],'proyectos':fichas}
json.dump(sal,open(A+'/fichas.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
if __name__=='__main__':
    print(json.dumps(res,ensure_ascii=False));print('dudosos',len(dudosos),[(N[k][0][:60],[(q[1],round(q[0],2)) for q in c]) for k,c in dudosos])
    print(os.path.getsize(A+'/fichas.json')//1024,'KB','avisos',C.Counter(re.sub(r'\d+|de \w+\.','',a)[:70] for f in fichas for a in f.get('av',[])))
    for c in('30043967','40031561','30111307'):print(json.dumps(next(f for f in fichas if f['c']==c),ensure_ascii=False)[:1800])
