"""Arma maqueta_3d_rengo.html: relieve recortado al límite comunal, usos del suelo, aguas, vías, manzanas del Censo 2024 y nombres.
Lee los datos ya descargados en ../06_Mapa_3D/datos y ../censo2024-manzanas.json. No descarga nada."""
import os,json,math,glob,base64,re
import numpy as np
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__)); D=A+'/../../06_Mapa_3D/datos'; P=A+'/../..'
W,E,S,N=-70.965,-70.462,-34.613,-34.274
KX=111.320*math.cos(math.radians((S+N)/2)); KY=110.922; KW,KH=(E-W)*KX,(N-S)*KY; Q=30000
NC,NR=int(round(KW/.1))+1,int(round(KH/.1))+1
g=lambda n:json.load(open(f'{D}/{n}.geojson'))['features']
u=lambda x:(x-W)/(E-W); v=lambda y:(N-y)/(N-S)
def partes(ge):
    t,c=ge['type'],ge['coordinates']
    return [c] if t=='LineString' else c if t=='Polygon' else [r for p in c for r in p] if t=='MultiPolygon' else []
lim=[np.array(p[0]) for p in g('limite_comunal_rengo')[0]['geometry']['coordinates']]
def dentro(x,y):
    r=lim[0];x1,y1=r[:-1].T;x2,y2=r[1:].T
    with np.errstate(all='ignore'): return bool((((y1>y)!=(y2>y))&(x<(x2-x1)*(y-y1)/(y2-y1)+x1)).sum()%2)
# relieve: teselas Terrarium zoom 12, media 3x3 y bilineal a unos 100 m
z=12;n=2**z;fl=[os.path.basename(f)[:-4].split('_') for f in glob.glob(D+'/crudos/terrarium/*.png')]
X=sorted({int(a[1]) for a in fl});Y=sorted({int(a[2]) for a in fl});M=np.zeros((len(Y)*256,len(X)*256))
for x in X:
    for y in Y:
        a=np.asarray(Image.open(f'{D}/crudos/terrarium/{z}_{x}_{y}.png').convert('RGB')).astype(float)
        M[(y-Y[0])*256:(y-Y[0]+1)*256,(x-X[0])*256:(x-X[0]+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
F=np.pad(M,1,mode='edge');M=sum(F[i:i+M.shape[0],j:j+M.shape[1]] for i in range(3) for j in range(3))/9
lon=np.linspace(W,E,NC);lat=np.linspace(N,S,NR)
px=((lon+180)/360*n-X[0])*256-.5;py=((1-np.arcsinh(np.tan(np.radians(lat)))/math.pi)/2*n-Y[0])*256-.5
x0=np.floor(px).astype(int);y0=np.floor(py).astype(int);fx=(px-x0)[None,:];fy=(py-y0)[:,None];q=lambda a,b:M[np.ix_(y0+a,x0+b)]
H=(q(0,0)*(1-fx)+q(0,1)*fx)*(1-fy)+(q(1,0)*(1-fx)+q(1,1)*fx)*fy
XX,YY=np.meshgrid(lon,lat);mk=np.zeros(H.shape,bool)
for r in lim:
    for (x1,y1),(x2,y2) in zip(r[:-1],r[1:]):
        if y1!=y2: mk^=((y1>YY)!=(y2>YY))&(XX<(x2-x1)*(YY-y1)/(y2-y1)+x1)
c=H[mk]
def dp(P_,t):
    if len(P_)<3 or t<=0: return P_
    k=np.zeros(len(P_),bool);k[0]=k[-1]=True;st=[(0,len(P_)-1)];Z=P_*np.array([KW,KH])*1000
    while st:
        a,b=st.pop()
        if b-a<2: continue
        d=Z[b]-Z[a];L=math.hypot(*d);w=Z[a+1:b]-Z[a];s=np.abs(d[0]*w[:,1]-d[1]*w[:,0])/L if L>1e-6 else np.hypot(w[:,0],w[:,1]);i=int(s.argmax())
        if s[i]>t: i+=a+1;k[i]=True;st+=[(a,i),(i,b)]
    return P_[k]
def enc(r,t):
    p=np.rint(dp(np.array([[u(x),v(y)] for x,y in r]),t)*Q).astype(int);p=p[np.r_[True,(np.diff(p,axis=0)!=0).any(1)]]
    return None if len(p)<2 else np.vstack([p[:1],np.diff(p,axis=0)]).ravel().tolist()
def toca(r):
    a=np.array(r);return not(a[:,0].max()<W or a[:,0].min()>E or a[:,1].max()<S or a[:,1].min()>N)
def capa(fs,tipo,t=12):
    o=[]
    for f in fs:
        k=tipo(f['properties'])
        if k is None: continue
        rs=partes(f['geometry'])
        if not any(toca(r) for r in rs): continue
        e=[x for x in (enc(r,t) for r in rs) if x]
        if e:o.append([k]+e)
    return o
def corta(fs,tipo,t):
    """Líneas: solo los tramos dentro de la comuna."""
    o=[]
    for f in fs:
        k=tipo(f['properties'])
        if k is None or f['geometry']['type']!='LineString': continue
        c_=f['geometry']['coordinates']
        if not toca(c_): continue
        p=[]
        for a,b in zip(c_,c_[1:]):
            m=max(1,int(math.hypot((b[0]-a[0])*KX,(b[1]-a[1])*KY)/.04));p+=[(a[0]+(b[0]-a[0])*i/m,a[1]+(b[1]-a[1])*i/m) for i in range(m)]
        p.append(c_[-1]);t_=[]
        for w in p+[None]:
            if w and dentro(*w): t_.append(w)
            else:
                if len(t_)>1:
                    e=enc(t_,t)
                    if e:o.append([k,e])
                t_=[]
    return o
ix=lambda k,l:lambda p:l.index(p[k]) if p.get(k) in l else None
es=lambda k,w:lambda p:0 if p.get(k)==w else None
ag=g('agricola_vinas_huertos');av=g('areas_verdes_vegetacion');vf=g('vias_ferrocarril')
def veg(p):
    if p.get('leisure') in('park','garden','playground'): return None
    return {'wood':0,'scrub':1,'grassland':2}.get(p.get('natural'),0 if p.get('landuse')=='forest' else None)
par=lambda p:0 if p.get('leisure') in('park','garden','playground') or (veg(p) is None and p.get('landuse') in('grass','recreation_ground')) else None
C={'veg':capa(av,veg,20),'cult':capa(ag,es('landuse','farmland')),'huer':capa(ag,es('landuse','orchard')),'vina':capa(ag,es('landuse','vineyard')),
 'urb':capa(g('zona_urbana_landuse'),ix('landuse',['residential','commercial','industrial','retail'])),'par':capa(av,par,5),'agua':capa(g('cuerpos_agua'),lambda p:0,8)}
pp_=[r_ for f in av if par(f['properties'])==0 for r_ in partes(f['geometry'])[:1]] # contornos de áreas verdes de OpenStreetMap
L={'hid':corta(g('hidrografia_lineas'),ix('waterway',['river','stream','canal','ditch']),8),
 'via':corta(vf,ix('highway',['motorway','trunk','primary','secondary','tertiary']),5),'fer':corta(vf,es('railway','rail'),5)}
# manzanas y aldeas del Censo 2024: [tipo, personas, hectáreas, localidad, anillos…]
cj=json.load(open(P+'/censo2024-manzanas.json'));assert cj['campos'][0]=='per';MZ=[];tot=dib=0
for f in cj['features']:
    p=f['properties'];w=(p.get('v') or [None])[0];tot+=w or 0
    if p['t']=='e': continue
    dib+=w or 0
    for po in f['geometry']['coordinates']:
        e=[x for x in (enc(r,2) for r in po) if x and len(x)>=8]
        if e: MZ.append([p['t'],w,p['ha'],p['loc'],(p.get('v') or [None]*6)[5],0 if 'v' in p else 1]+e)
# edificios de Google Open Buildings v3: rectángulo orientado de área mínima, confianza mínima en datos/umbral.txt (0,75: encuentra 722 de los 797 edificios de OSM)
import csv
UMBRAL=float(open(A+'/../datos/umbral.txt').read())
def dentro_v(px_,py_,r):
    c_=np.zeros(len(px_),bool)
    for (x1,y1),(x2,y2) in zip(r[:-1],r[1:]):
        if y1!=y2: c_^=((y1>py_)!=(y2>py_))&(px_<(x2-x1)*(py_-y1)/(y2-y1)+x1)
    return c_
csv.field_size_limit(10**9);GB=[];desc=0
for w in csv.DictReader(open(A+'/../datos/edificios_google.csv',encoding='utf-8')):
    if float(w['confidence'])<UMBRAL: desc+=1;continue
    GB.append((float(w['longitude']),float(w['latitude']),w['geometry']))
gx=np.array([w[0] for w in GB]);gy=np.array([w[1] for w in GB]);ok=dentro_v(gx,gy,np.array(lim[0]))
IDX=np.zeros(len(GB),int)
for k,m_ in enumerate(MZ):
    a_=np.array(m_[6]).reshape(-1,2).cumsum(0)/Q;ll=np.c_[W+a_[:,0]*(E-W),N-a_[:,1]*(N-S)];c_=np.nonzero((gx>=ll[:,0].min())&(gx<=ll[:,0].max())&(gy>=ll[:,1].min())&(gy<=ll[:,1].max()))[0]
    if len(c_): IDX[c_[dentro_v(gx[c_],gy[c_],ll)]]=k+1
ED=[]
for i_ in np.nonzero(ok)[0]:
    a=np.array([[float(q_) for q_ in t.split()] for t in re.findall(r'-?[\d.]+ -?[\d.]+',GB[i_][2])]);a=np.c_[(a[:,0]-W)*KX,(N-a[:,1])*KY];best=None
    for d in np.diff(a,axis=0):
        t=math.atan2(d[1],d[0])%(math.pi/2);co,si=math.cos(t),math.sin(t);b_=a@np.array([[co,-si],[si,co]]);lo,hi=b_.min(0),b_.max(0);ar=(hi-lo).prod()
        if best is None or ar<best[0]: best=(ar,t,lo,hi,co,si)
    _,t,lo,hi,co,si=best;m_=(lo+hi)/2;l1,l2=hi-lo
    if l2>l1: t+=math.pi/2;l1,l2=l2,l1
    ED.append((round(float(m_[0]*co-m_[1]*si)/KW*65535),round(float(m_[0]*si+m_[1]*co)/KH*65535),min(65535,round(float(l1)*1e4)),min(65535,round(float(l2)*1e4)),round(t/math.pi*65535)%65536,int(IDX[i_])))
print('edificios',len(ED),'en manzanas',sum(1 for q_ in ED if q_[5]),'descartados por confianza',desc)
# calles locales y nombres de calles
CL=json.load(open(A+'/../datos/calles_osm.json'))['elements']
CL=[{'properties':w.get('tags',{}),'geometry':{'type':'LineString','coordinates':[(o['lon'],o['lat']) for o in w['geometry']]}} for w in CL if len(w.get('geometry',[]))>1]
L['cal']=corta(CL,lambda p:1 if p['highway']=='service' else 0,2)
lg0=lambda k:sum(math.hypot((a[0]-b[0])*KX,(a[1]-b[1])*KY) for a,b in zip(k,k[1:]))
SN={}
for f in CL+vf:
    p=f['properties'];k=f['geometry']['coordinates']
    if p.get('name') and p.get('highway') not in(None,'motorway','trunk') and dentro(*k[len(k)//2]): SN.setdefault(p['name'],[]).append(k)
CN=[]
for nm,cs in SN.items():
    k=max(cs,key=lg0);t=sum(map(lg0,cs))
    if t>=.25:
        h_=lg0(k)/2;ac=0
        for a,b in zip(k,k[1:]):
            d=lg0([a,b])
            if ac+d>=h_: f_=(h_-ac)/d if d else 0;CN.append([nm,round(u(a[0]+(b[0]-a[0])*f_),6),round(v(a[1]+(b[1]-a[1])*f_),6),round(t,2)]);break
            ac+=d
CN.sort(key=lambda q_:-q_[3]);CN=CN[:420];print('calles',len(L['cal']),'nombres',len(CN))
AR=[[round(u(x),5),round(v(y),5)] for x,y in (f['geometry']['coordinates'] for f in g('arbolado_puntos_filas') if f['geometry']['type']=='Point') if dentro(x,y)]
hz=lambda x,y:float(H[int(round(v(y)*(NR-1))),int(round(u(x)*(NC-1)))])
PT=[];RG=(-70.8617,-34.4089)
for f in g('localidades'):
    x,y=f['geometry']['coordinates'];p=f['properties']
    if p.get('name') and dentro(x,y): PT.append(['c' if p['name']=='Esmeralda' else {'town':'c','village':'p','hamlet':'a'}.get(p['place'],'a'),p['name'],round(u(x),5),round(v(y),5),round(hz(x,y)),round(math.hypot((x-RG[0])*KX,(y-RG[1])*KY),1)])
for f in g('cumbres'):
    x,y=f['geometry']['coordinates'];p=f['properties'];a=re.sub(r'[^\d.]','',p.get('ele','').replace(',','.'))
    if p.get('name') and dentro(x,y): PT.append(['m',p['name'],round(u(x),5),round(v(y),5),round(float(a)) if a else 0,0])
rl={}
for f in g('hidrografia_lineas'):
    p=f['properties']
    if p.get('name') and p['waterway'] in('river','stream'):
        c_=[w for w in f['geometry']['coordinates'] if dentro(*w)]
        if len(c_)>1: rl.setdefault(p['name'],[]).append(c_)
lg=lambda k:sum(math.hypot((a[0]-b[0])*KX,(a[1]-b[1])*KY) for a,b in zip(k,k[1:]))
for nm,cs in rl.items():
    if sum(map(lg,cs))>=6: k=max(cs,key=lg);x,y=k[len(k)//2];PT.append(['r',nm,round(u(x),5),round(v(y),5),0,0])
# proyectos SUBDERE con ubicación (la del portal, aproximada), colegios (Mineduc) y salud (DEIS)
sd=open(P+'/subdere-data.js',encoding='utf-8').read();sd=json.JSONDecoder().raw_decode(sd[sd.index('{'):])[0];ge_={q_['id']:q_ for q_ in json.load(open(P+'/subdere-geo.json'))['proyectos']}
PR=[]
for q_ in sd['proyectos']:
    if q_['id'] in ge_ and 0<len(ge_[q_['id']]['puntos'])<4: # los que abarcan más lugares van solo en la capa «Proyectos SUBDERE»
        t=ge_[q_['id']]['puntos'][0];PR.append([re.sub(r'\s+',' ',q_['nombre']).strip(),q_['programa'],q_['estado'],int(q_['anio']),q_['monto'],round(u(t['lon']),6),round(v(t['lat']),6),t['prec'],len(ge_[q_['id']]['puntos']),q_['id']])
PR.sort(key=lambda q_:(q_[3],q_[0]));print('proyectos',len(PR),'de',len(sd['proyectos']),'monto máx',max(q_[4] or 0 for q_ in PR),'sin monto',sum(1 for q_ in PR if not q_[4]))
ed_=json.load(open(P+'/educacion-rengo.json'));EE=[[q_['n'],ed_['dep'][q_['d']],q_['m'][-1],round(u(q_['lo']),6),round(v(q_['la']),6)] for q_ in ed_['est'] if q_.get('la')];AE=ed_['anios'][-1]
SA=[[q_['n'],q_['tipo'],1 if q_['urg'] else 0,round(u(q_['lon']),6),round(v(q_['lat']),6),q_['dir'].replace(' ? ',' - ')] for q_ in json.load(open(P+'/calor-mayores.json'))['red']]
print('colegios',len(EE),'salud',len(SA))
# plan regulador (MINVU, IDE) y puntos clave (datos/puntos_clave.json)
GP=['ZCH','ZC','ZH','ZE','ZI','ZA','ZR'];pr_=json.load(open(A+'/../datos/prc_minvu.geojson'))['features'];PZ=[];haZ={};zon={}
def arh(r_): return abs(sum((a[0]*b_[1]-b_[0]*a[1]) for a,b_ in zip(r_,r_[1:])))/2*KX*KY*100
def har(g_): return sum(sum(arh(x) if i==0 else -arh(x) for i,x in enumerate(p_)) for p_ in ([g_['coordinates']] if g_['type']=='Polygon' else g_['coordinates']))
for i,f in enumerate(pr_):
    q_=f['properties'];q_['_i']=i;z_=q_['ZONA'].replace(' ','');h_=har(f['geometry']);li=lambda t:re.sub(r'\s+',' ',t or '').strip()
    PZ.append([next(k for k,g_ in enumerate(GP) if z_.startswith(g_)),li(q_['NOMBRE']),q_['LOCALIDAD'],round(h_,1),li(q_['UPERM']),li(q_['UPROH'])])
    haZ[z_[:2]]=haZ.get(z_[:2],0)+h_;ps=[f['geometry']['coordinates']] if f['geometry']['type']=='Polygon' else f['geometry']['coordinates'];zon[q_['LOCALIDAD'],z_]=(h_,max(ps,key=lambda p_:arh(p_[0]))[0])
C['prc']=capa(pr_,lambda p_:p_['_i'],2)
lu=json.load(open(A+'/../datos/limite_urbano_minvu.geojson'))['features'];C['urbl']=capa(lu,lambda p_:0,3);haU={f['properties']['NOM'].split()[-1]:har(f['geometry']) for f in lu}
def par(x,y,r_):
    c_=False
    for a,b_ in zip(r_,r_[1:]):
        if (a[1]>y)!=(b_[1]>y) and x<(b_[0]-a[0])*(y-a[1])/(b_[1]-a[1])+a[0]: c_=not c_
    return c_
rsU=[x for f in lu for x in partes(f['geometry'])]
# intercomunal, riesgo, patrimonio, espacios públicos y lugares
LUG=json.load(open(A+'/../datos/lugares_osm.json'));LUG=[q_ for q_ in LUG if dentro(q_['lon'],q_['lat'])];mu_=next(q_ for q_ in LUG if 'planta' in q_)
ED=[e_ for e_ in ED if not par(W+e_[0]/65535*(E-W),N-e_[1]/65535*(N-S),mu_['planta'])]
# edificios reconocibles: contorno de OpenStreetMap; reemplazan a los rectángulos que caen dentro
HJ=json.load(open(A+'/../datos/hitos_osm.json'))['hitos'];HI=[]
for q_ in HJ:
    r_=q_['planta'][0];cx_,cy_=sum(p_[0] for p_ in r_[:-1])/(len(r_)-1),sum(p_[1] for p_ in r_[:-1])/(len(r_)-1);assert dentro(cx_,cy_),q_['n']
    if (q_['alto'] or q_['clase']=='medialuna') and q_['clase']!='parroquial' and 'quita' not in q_: ED=[e_ for e_ in ED if not par(W+e_[0]/65535*(E-W),N-e_[1]/65535*(N-S),r_)]
    k_=next((k+1 for k,m_ in enumerate(MZ) if par(cx_,cy_,[(W+a_[0]*(E-W),N-a_[1]*(N-S)) for a_ in (np.array(m_[6]).reshape(-1,2).cumsum(0)/Q)])),0)
    HI.append([q_['n'],q_['clase'],q_['alto'],k_,[[round(w_,7) for x,y in p_ for w_ in((x-W)/(E-W),(N-y)/(N-S))] for p_ in q_['planta']]]+([[round((q_['frente'][0]-W)/(E-W),7),round((N-q_['frente'][1])/(N-S),7)]] if 'frente' in q_ else []))
MO=[[q_['tipo'],round((q_['lon']-W)/(E-W),7),round((N-q_['lat'])/(N-S),7),q_['rumbo'] or 0,q_.get('radio_m',0)] for q_ in json.load(open(A+'/../datos/mobiliario_osm.json'))['elementos']]
print('reconocibles',len(HI),'edificios restantes',len(ED))
gx,gy=np.meshgrid(np.linspace(W,E,NC),np.linspace(N,S,NR));mj=(mk.ravel()!=0);gp=np.c_[gx.ravel(),gy.ravel()][mj];cel=58410/len(gp)
eP=np.array([(W+e_[0]/65535*(E-W),N-e_[1]/65535*(N-S)) for e_ in ED])
def enp(pp,ge):
    o_=np.zeros(len(pp),bool)
    for R_ in partes(ge):
        a=np.array(R_)[:,:2]
        for (x1,y1),(x2,y2) in zip(a[:-1],a[1:]):
            if y1!=y2: o_^=((y1>pp[:,1])!=(y2>pp[:,1]))&(pp[:,0]<(x2-x1)*(pp[:,1]-y1)/(y2-y1)+x1)
    return o_
GI=[('ZUC',0),('ZP',1),('ZE',2),('AR3',3),('AR4',4),('AR5',5)];IZ={};pi_=json.load(open(A+'/../datos/pri_minvu.geojson'))['features'];fi_=[]
for f in pi_:
    q_=f['properties'];n_=enp(gp,f['geometry']).sum()
    if n_<2: continue
    z_=q_['ZONA'].replace(' ','');k_=z_;q_['_i']=None
    if k_ not in IZ: IZ[k_]=[len(IZ),next(g_ for p_,g_ in GI if z_.startswith(p_)),re.sub(r'\s+',' ',q_['NOMBRE']).strip(),0,li(q_['UPERM']),li(q_['UPROH'])]
    IZ[k_][3]+=n_*cel;q_['_i']=IZ[k_][0];fi_.append(f)
C['pri']=capa(fi_,lambda p_:p_['_i'],10);IZ=[[z_[1],z_[2],int(round(z_[3],-1)),z_[4],z_[5]] for z_ in sorted(IZ.values(),key=lambda z_:z_[0])]
ri_=json.load(open(A+'/../datos/pri_riesgo_minvu.geojson'))['features'];C['rie']=capa(ri_,lambda p_:int(p_['ZONA'][-1]),10)
def cu(t_):
    o_=np.zeros(len(eP),bool);h_=np.zeros(len(gp),bool)
    for f in ri_:
        if f['properties']['ZONA'].endswith(t_): o_|=enp(eP,f['geometry']);h_|=enp(gp,f['geometry'])
    return int(o_.sum()),int(round(h_.sum()*cel,-1))
rem,inu=cu('1'),cu('2');print('intercomunal',[(z_[1],z_[2]) for z_ in IZ],'remoción',rem,'inundación',inu)
def ctr(ge):
    R_=max(partes(ge),key=arh);return (min(x[0] for x in R_)+max(x[0] for x in R_))/2,(min(x[1] for x in R_)+max(x[1] for x in R_))/2
# el nombre de personas particulares del registro no se publica: va como inmueble y su dirección
PUB=re.compile(r'Edificio|Silos|Temsa|Hotel|Iglesia|Municipalidad|CGE|Hospital|FF\.CC|Sociedad');PA=[]
for f in json.load(open(A+'/../datos/patrimonio_minvu.geojson'))['features']:
    q_=f['properties'];x,y=ctr(f['geometry']);n_=q_['NOMBRE'].strip();n_={'Municipalidad de Rengo':'Oficina municipal de Rosario','Servivio de Salud (Hospital  Antiguo)':'Hospital antiguo','FF.CC. Bodega':'Bodega de ferrocarriles','CGE':'Edificio CGE','Iglesia-Basílica':'Iglesia Basílica'}.get(n_,n_)
    PA.append([n_ if PUB.search(q_['NOMBRE']) else 'Inmueble de conservación',q_['SECTOR'],(q_.get('DIRECCION') or '').strip(),round(u(x),6),round(v(y),6)])
ix_=open(P+'/index.html',encoding='utf-8').read();a_=ix_.index('var ICT_ESPACIOS=[')+17;t_=ix_[a_:ix_.index('];',a_)+1]
ES=json.loads(re.sub(r'([{,])\s*(id|nombre|tipologia|estado|lat|lng|problemas|propuestas|[a-z_]+):(?=["\[\d\-])',r'\1"\2":',re.sub(r',\s*\]',']',t_)))
# registros del catastro que son el mismo lugar (confirmado por el equipo): se cuenta una vez y se suman problemas y propuestas
DUP={63:56};NREG=len(ES)
for a_,b_ in DUP.items():
    o_,q_=(next(e_ for e_ in ES if e_['id']==i_) for i_ in(a_,b_));print('une',o_['nombre'],o_['estado'],o_['problemas'],o_['propuestas'],'→',q_['nombre'],q_['estado'],q_['problemas'],q_['propuestas']);assert o_['estado']==q_['estado']
    for k_ in('problemas','propuestas'): q_[k_]=q_[k_]+[x for x in o_[k_] if x not in q_[k_]]
    ES.remove(o_)
EO=['Excelente','Bueno','Regular','Deficiente','Crítico'];ES=[[q_['id'],q_['nombre'],q_['tipologia'],EO.index(q_['estado']),round(u(q_['lng']),6),round(v(q_['lat']),6),q_['problemas'],q_['propuestas']] for q_ in ES]
print('espacios',len(ES),[sum(q_[3]==k for q_ in ES) for k in range(5)],'fuera',sum(not dentro(W+q_[4]*(E-W),N-q_[5]*(N-S)) for q_ in ES),'patrimonio',len(PA),'lugares',len(LUG))
pz_=next(q_ for q_ in LUG if q_['n']=='Plaza de Armas de Rengo');dP=round(math.hypot((pz_['lon']-mu_['lon'])*KX,(pz_['lat']-mu_['lat'])*KY)*100)*10
LU=[[('Estación ' if q_['t']=='Estación de trenes' and not q_['n'].startswith('Est') else '')+q_['n'],q_['t'],round(u(q_['lon']),6),round(v(q_['lat']),6)] for q_ in LUG];MUN={'p':[round(w_,7) for x,y in mu_['planta'] for w_ in(u(x),v(y))],'n':mu_['pisos'],'u':round(u(mu_['lon']),6),'v':round(v(mu_['lat']),6)}
for q_,h_ in zip(HJ,HI):
    if q_['t'] in('Mercado','Gimnasio'): LU.append([q_['n'],q_['t'],round(sum(h_[4][0][:-2:2])/(len(h_[4][0])//2-1),6),round(sum(h_[4][0][1:-2:2])/(len(h_[4][0])//2-1),6)])
# ── dónde falta invertir: espacios deficientes o críticos, gente y proyectos a RAD km en línea recta ──
RAD=.4;PUBL=re.compile(r'plaza|[aá]reas? verdes?|cancha|parque|skate|patinaje|ode[oó]n|deportiv|gimnasio|medialuna|estaci[oó]n|juegos|mobiliario|arboriza|ilumina|luminaria',re.I) # las veredas quedan como «otros proyectos»: no recuperan el espacio
def cen(ge): R_=max(partes(ge),key=arh);R_=np.array(R_)[:,:2];return R_[:-1].mean(0)
CP=[(f,cen(f['geometry'])) for f in cj['features']]
PB=[(c_[0],c_[1],f['properties']['v'][0]) for f,c_ in CP if f['properties']['t']!='e' and f['properties'].get('v')]
IV=[]
for k_,q_ in enumerate(ES):
    if q_[3]<3: continue
    x,y=W+q_[4]*(E-W),N-q_[5]*(N-S);km=lambda a,b_:math.hypot((a-x)*KX,(b_-y)*KY)
    po=sum(p_[2] or 0 for p_ in PB if km(p_[0],p_[1])<=RAD);ce_=[]
    for j_,p_ in enumerate(PR):
        d_=[km(t['lon'],t['lat']) for t in ge_[p_[9]]['puntos'] if t['prec']!='localidad']
        if d_ and min(d_)<=RAD: ce_.append([j_,int(round(min(d_)*1000,-1)),1 if PUBL.search(p_[0]) else 0])
    ce_.sort(key=lambda t_:(-t_[2],t_[1]));ep=[PR[t_[0]] for t_ in ce_ if t_[2]]
    IV.append([k_,po,0 if not ep else 2 if any(p_[2]!='Cerrado' for p_ in ep) else 1,ce_])
IV.sort(key=lambda t_:(t_[2],-ES[t_[0]][3],-t_[1]))
for t_ in IV: print('  inv',t_[2],ES[t_[0]][1],'|',t_[1],[(PR[z_[0]][0][:50],PR[z_[0]][2],z_[1]) for z_ in t_[3] if z_[2]])
# ── ficha por sector: localidad del Censo 2024 ──
SEC={}
for f,c_ in CP: SEC.setdefault(f['properties']['loc'],[]).append((f,c_))
CJ=[(f['properties']['loc'],r_) for f,c_ in CP for r_ in [np.array(max(partes(f['geometry']),key=arh))[:,:2]]]
def locde(x,y):
    for f,c_ in CP:
        if sum(par(x,y,r_) for r_ in partes(f['geometry']))%2: return f['properties']['loc']
    return min(CJ,key=lambda t_:np.hypot((t_[1][:,0]-x)*KX,(t_[1][:,1]-y)*KY).min())[0]
def locs(pp):
    o_=np.full(len(pp),'',object)
    for f,c_ in CP:
        a=np.array(max(partes(f['geometry']),key=arh))[:,:2];c0=np.nonzero((o_=='')&(pp[:,0]>=a[:,0].min())&(pp[:,0]<=a[:,0].max())&(pp[:,1]>=a[:,1].min())&(pp[:,1]<=a[:,1].max()))[0]
        if len(c0): o_[c0[enp(pp[c0],f['geometry'])]]=f['properties']['loc']
    return o_
ll=lambda a,b_:(W+a*(E-W),N-b_*(N-S));lE=locs(eP);lG=locs(gp);print('edificios sin sector',int((lE=='').sum()),'celdas sin sector',int((lG=='').sum()))
rE=[np.any([enp(eP,f['geometry']) for f in ri_ if f['properties']['ZONA'].endswith(t_)],axis=0) for t_ in '12'];zG=np.full(len(gp),-1)
for f in fi_: zG[enp(gp,f['geometry'])]=f['properties']['_i']
aE=[locde(*ll(q_[3],q_[4])) for q_ in EE];aS=[locde(*ll(q_[3],q_[4])) for q_ in SA];aO=[locde(*ll(q_[4],q_[5])) for q_ in ES];aP=[sorted({locde(t['lon'],t['lat']) for t in ge_[p_[9]]['puntos']}) for p_ in PR]
for t_ in IV: t_.append(aO[t_[0]])
bip=json.load(open(P+'/prioridad-inversion.json'))['proyectos'];CI={k:i for i,k in enumerate(cj['campos'])}
def cens(fs):
    V=[f['properties']['v'] for f in fs if f['properties'].get('v')];t_=lambda k:sum(x[CI[k]] or 0 for x in V);es_=[x for x in V if x[CI['esc']] and x[CI['esc']]>0]
    return dict(per=t_('per'),n013=t_('n013'),n60=t_('n60'),hog=t_('hog'),vp=t_('vp'),hac=t_('hac'),vpmp=t_('vpmp'),int=t_('int'),agua=t_('agua'),esc=round(sum(x[CI['esc']]*x[CI['p18']] for x in es_)/max(1,sum(x[CI['p18']] for x in es_)),1))
SE=[]
for nm,fs in SEC.items():
    c0=cens([f for f,_ in fs])
    if nm=='Indeterminada' or c0['per']<100: continue
    w_=np.array([max(1,(f['properties'].get('v') or [1])[0] or 1) for f,_ in fs]);cc=(np.array([c_ for _,c_ in fs])*w_[:,None]).sum(0)/w_.sum();m_=lE==nm;g_=lG==nm
    u_=[i for i,z_ in enumerate(PZ) if z_[2]==nm];zp={}
    for i in u_: zp[PZ[i][0]]=zp.get(PZ[i][0],0)+PZ[i][3]
    zi={int(i):int(round((zG[g_]==i).sum()*cel)) for i in set(zG[g_]) if i>=0}
    R0=[] if nm in haU else [e_ for f,_ in fs for r_ in partes(f['geometry']) for e_ in [enc(r_,4)] if e_ and len(e_)>=8]
    d_=np.hypot((np.array([c_ for _,c_ in fs])[:,0]-cc[0])*KX,(np.array([c_ for _,c_ in fs])[:,1]-cc[1])*KY).max()
    SE.append(dict(n=nm,u=round(u(cc[0]),6),v=round(v(cc[1]),6),d=round(float(d_),2),c=c0,ed=int(m_.sum()),ri=[int((m_&rE[0]).sum()),int((m_&rE[1]).sum())],zp=sorted(([k,round(x,1)] for k,x in zp.items()),key=lambda t_:-t_[1]),zi=sorted(([k,x] for k,x in zi.items() if x>0),key=lambda t_:-t_[1]),E=[i for i,l_ in enumerate(aE) if l_==nm],S=[i for i,l_ in enumerate(aS) if l_==nm],O=[i for i,l_ in enumerate(aO) if l_==nm],P=[i for i,l_ in enumerate(aP) if nm in l_],b=sum(p_['u']=='loc' and p_['l']==nm for p_ in bip),r=R0))
SE.sort(key=lambda q_:-q_['c']['per']);CT=cens(cj['features'])
for q_ in SE: print('  sector',q_['n'],q_['c']['per'],'col',len(q_['E']),'sal',len(q_['S']),'esp',len(q_['O']),'pro',len(q_['P']),'bip',q_['b'],'edif',q_['ed'],'riesgo',q_['ri'],'d',q_['d'])
# ── qué queda cerca: distancia a pie por calles a escuela, salud y plaza ──
import cercania as CE
no_=('motorway','motorway_link','trunk','trunk_link')
VW=[f['geometry']['coordinates'] for f in CL+vf if f['properties'].get('highway') and f['properties']['highway'] not in no_ and f['properties'].get('access')!='no' and f['geometry']['type']=='LineString']+[w['geometry'] for w in json.load(open(A+'/../datos/peatonal_osm.json'))['vias']]
NP,NG=CE.red(VW,KX,KY);print('red: cortes unidos',CE.une(NP,NG,.015));ok_,cg_=CE.principal(NG);print('red',len(NP),'nodos; partes',cg_)
m2=np.nonzero(ok_)[0];nue=np.full(len(NP),-1);nue[m2]=range(len(m2));NG=[[(int(nue[b_]),w) for b_,w in NG[i]] for i in m2];NP=NP[m2]
esc_=[q_ for q_ in ed_['est'] if q_.get('la') and 'Enseñanza Básica' in q_['niv'] and 'Aula Hospitalaria' not in q_['n']]
def borde(ge):
    o_=[]
    for r_ in partes(ge):
        for a,b_ in zip(r_,r_[1:]):
            n_=max(1,math.ceil(math.hypot((b_[0]-a[0])*KX,(b_[1]-a[1])*KY)/.02));o_+=[(a[0]+(b_[0]-a[0])*i/n_,a[1]+(b_[1]-a[1])*i/n_) for i in range(n_)]
    return o_
plz=[f for f in av if f['properties'].get('leisure')=='park' and dentro(*partes(f['geometry'])[0][0][:2])]
ct_=[q_ for q_ in ES if re.match(r'(Plaza|Parque)',q_[2])]
SV=[[(q_['lo'],q_['la']) for q_ in esc_],[ll(q_[3],q_[4]) for q_ in SA],[p_ for f in plz for p_ in borde(f['geometry'])]+[ll(q_[4],q_[5]) for q_ in ct_]]
print('cercanía: escuelas',len(SV[0]),'salud',len(SV[1]),'plazas y parques OSM',len(plz),'del catastro',len(ct_))
PV=[]
for f in plz:
    r_=max(partes(f['geometry']),key=arh);PV.append([f['properties'].get('name') or 'Plaza o parque sin nombre en el mapa',round(u(sum(a[0] for a in r_)/len(r_)),6),round(v(sum(a[1] for a in r_)/len(r_)),6)])
for q_ in ct_:
    if min(math.hypot((q_[4]-t[1])*(E-W)*KX,(q_[5]-t[2])*(N-S)*KY) for t in PV[:len(plz)])>.1: PV.append([q_[1],q_[4],q_[5]])
DN=[]
for v_ in SV:
    i_,d_=CE.cercano(NP,np.array(v_)*[KX,KY]);DN.append(CE.desde(NG,i_,d_))
ed=np.array(ED);eb=np.c_[(W+ed[:,0]/65535*(E-W))*KX,(N-ed[:,1]/65535*(N-S))*KY];ei_,ed_d=CE.cercano(NP,eb)
KM=[];kf=[];
for n_,f in enumerate(cj['features']):
    if f['properties']['t']=='e': continue
    for po in f['geometry']['coordinates']:
        e=[x for x in (enc(r,2) for r in po) if x and len(x)>=8]
        if e: kf.append(n_)
assert len(kf)==len(MZ);cas_={}
for i,k_ in enumerate(ed[:,5]):
    if k_: cas_.setdefault(kf[k_-1],[]).append(i)
DF={};sc_=0
for n_ in sorted(set(kf)):
    if n_ in cas_: c_=cas_[n_];DF[n_]=[float(np.median(D_[ei_[c_]]+ed_d[c_]))*1000 for D_ in DN]
    else:
        sc_+=1;x,y=np.array(max(partes(cj['features'][n_]['geometry']),key=arh))[:,:2].mean(0);i_,d_=CE.cercano(NP,np.array([[x*KX,y*KY]]));DF[n_]=[float(D_[i_[0]]+d_[0])*1000 for D_ in DN]
bn=lambda d:sum(d>x for x in CE.BA)
for m_,n_ in zip(MZ,kf): KM.append([int(round(d,-1)) for d in DF[n_]])
CR=[]
for s_ in range(3):
    T_=[0]*4;Sx={}
    for n_,d in DF.items():
        p_=cj['features'][n_]['properties'];x=(p_.get('v') or [0]*14)[CI['n013'] if s_==0 else 0] or 0;T_[bn(d[s_])]+=x;q_=Sx.setdefault(p_['loc'],[0,0]);q_[0]+=x;q_[1]+=x if d[s_]>800 else 0
    CR.append([T_,sorted(([k_,x[1],x[0]] for k_,x in Sx.items() if x[1] and k_!='Indeterminada'),key=lambda t_:-t_[1])])
    print('cerca',s_,T_,sum(T_),CR[-1][1][:7])
lej=[(n_,float(np.median(ed_d[cas_[n_]]))) for n_ in cas_];print('cercanía: personas del Censo',tot,'dibujadas',dib,'niños',sum((f['properties'].get('v') or [0]*14)[CI['n013']] or 0 for f in cj['features']),'| manzanas con casas a más de 300 m de la red',sum(d>.3 for _,d in lej),'personas',sum((cj['features'][n_]['properties'].get('v') or [0])[0] or 0 for n_,d in lej if d>.3))
# ── qué hay en zonas de riesgo (plan intercomunal): personas según las casas de cada manzana, y lugares dentro o en el borde ──
def bordeR(t_):
    o_=[]
    for f in ri_:
        if f['properties']['ZONA'].endswith(t_): o_+=[(x*KX,y*KY,a_*KX,b_*KY) for r_ in partes(f['geometry']) for (x,y),(a_,b_) in zip([p[:2] for p in r_],[p[:2] for p in r_[1:]])]
    return np.array(o_)
def dseg(p_,B):
    d_=B[:,2:]-B[:,:2];t_=np.clip(((p_-B[:,:2])*d_).sum(1)/np.maximum((d_**2).sum(1),1e-15),0,1);return float(np.hypot(*(B[:,:2]+d_*t_[:,None]-p_).T).min())
BO=.05;RG=[]
for ti_,t_ in enumerate('12'):
    B=bordeR(t_);fr_=[f for f in ri_ if f['properties']['ZONA'].endswith(t_)];den_=lambda pts:np.any([enp(np.array(pts),f['geometry']) for f in fr_],axis=0)
    lu=[('e',i,ll(q_[3],q_[4])) for i,q_ in enumerate(EE)]+[('h',i,ll(q_[3],q_[4])) for i,q_ in enumerate(SA)]+[('o',i,ll(q_[4],q_[5])) for i,q_ in enumerate(ES)]
    di=den_([x[2] for x in lu]);L_=[]
    for (k_,i,p_),d_ in zip(lu,di):
        m_=dseg(np.array(p_)*[KX,KY],B)
        if d_ or m_<=BO: L_.append([k_,i,1 if d_ else 0,int(round(m_*1000,-1))])
    sx={};tp=0
    for n_ in set(kf):
        p_=cj['features'][n_]['properties'];per=(p_.get('v') or [0])[0] or 0
        if not per: continue
        if n_ in cas_: fr=float(rE[ti_][cas_[n_]].mean())
        else: fr=float(den_([np.array(max(partes(cj['features'][n_]['geometry']),key=arh))[:,:2].mean(0)])[0])
        if fr: tp+=per*fr;sx[p_['loc']]=sx.get(p_['loc'],0)+per*fr
    fue=int((rE[ti_]&(ed[:,5]==0)).sum());hu=[int(round((den_(gp)&enp(gp,f['geometry'])).sum()*cel)) for f in json.load(open(A+'/../datos/limite_urbano_minvu.geojson'))['features']]
    RG.append([int(round(tp)),int(rE[ti_].sum()),fue,sorted(([k_,int(round(x))] for k_,x in sx.items() if x>=5 and k_!='Indeterminada'),key=lambda z:-z[1]),sorted(L_,key=lambda z:(-z[2],'heo'.index(z[0])))])
    print('RIESGO',t_,RG[-1][:4],'ha dentro de limites urbanos',hu)
    for k_,i,d_,m_ in RG[-1][4]: print('RIESGO  ',k_,'dentro' if d_ else 'borde',m_,{'e':EE,'h':SA}.get(k_,ES)[i][0 if k_!='o' else 1])
# ── amenaza de incendio forestal (CONAF, 2024; celdas de 10 m, servicio de SENAPRED): 0 nula, 1 baja, 2 media, 3 alta, 4 muy alta ──
IFZ=np.array(Image.open(A+'/../datos/amenaza_incendio_conaf.png'));IX,IY=316676.73230172973,6209803.9430186
def utm19(lon,lat):
    a=6378137;f_=1/298.257223563;e2=f_*(2-f_);ep=e2/(1-e2);p=np.radians(lat);l=np.radians(np.asarray(lon)+69)
    n_=a/np.sqrt(1-e2*np.sin(p)**2);t=np.tan(p)**2;c=ep*np.cos(p)**2;q=l*np.cos(p);m=a*((1-e2/4-3*e2**2/64-5*e2**3/256)*p-(3*e2/8+3*e2**2/32+45*e2**3/1024)*np.sin(2*p)+(15*e2**2/256+45*e2**3/1024)*np.sin(4*p)-(35*e2**3/3072)*np.sin(6*p))
    return .9996*n_*(q+(1-t+c)*q**3/6+(5-18*t+t*t+72*c-58*ep)*q**5/120)+500000,.9996*(m+n_*np.tan(p)*(q*q/2+(5-t+9*c+4*c*c)*q**4/24+(61-58*t+t*t+600*c-330*ep)*q**6/720))+1e7
def pif(lon,lat):
    x_,y_=utm19(lon,lat);return np.floor((IY-y_)/10).astype(int),np.floor((x_-IX)/10).astype(int)
gx,gy=np.meshgrid(np.linspace(W,E,NC),np.linspace(N,S,NR));mj=(mk.ravel()!=0);gp=np.c_[gx.ravel(),gy.ravel()][mj];cel=58410/len(gp)
eP=np.array([(W+e_[0]/65535*(E-W),N-e_[1]/65535*(N-S)) for e_ in ED])
def enp(pp,ge):
    o_=np.zeros(len(pp),bool)
    for R_ in partes(ge):
        a=np.array(R_)[:,:2]
        for (x1,y1),(x2,y2) in zip(a[:-1],a[1:]):
            if y1!=y2: o_^=((y1>pp[:,1])!=(y2>pp[:,1]))&(pp[:,0]<(x2-x1)*(pp[:,1]-y1)/(y2-y1)+x1)
    return o_
GI=[('ZUC',0),('ZP',1),('ZE',2),('AR3',3),('AR4',4),('AR5',5)];IZ={};pi_=json.load(open(A+'/../datos/pri_minvu.geojson'))['features'];fi_=[]
for f in pi_:
    q_=f['properties'];n_=enp(gp,f['geometry']).sum()
    if n_<2: continue
    z_=q_['ZONA'].replace(' ','');k_=z_;q_['_i']=None
    if k_ not in IZ: IZ[k_]=[len(IZ),next(g_ for p_,g_ in GI if z_.startswith(p_)),re.sub(r'\s+',' ',q_['NOMBRE']).strip(),0,li(q_['UPERM']),li(q_['UPROH'])]
    IZ[k_][3]+=n_*cel;q_['_i']=IZ[k_][0];fi_.append(f)
C['pri']=capa(fi_,lambda p_:p_['_i'],10);IZ=[[z_[1],z_[2],int(round(z_[3],-1)),z_[4],z_[5]] for z_ in sorted(IZ.values(),key=lambda z_:z_[0])]
ri_=json.load(open(A+'/../datos/pri_riesgo_minvu.geojson'))['features'];C['rie']=capa(ri_,lambda p_:int(p_['ZONA'][-1]),10)
def cu(t_):
    o_=np.zeros(len(eP),bool);h_=np.zeros(len(gp),bool)
    for f in ri_:
        if f['properties']['ZONA'].endswith(t_): o_|=enp(eP,f['geometry']);h_|=enp(gp,f['geometry'])
    return int(o_.sum()),int(round(h_.sum()*cel,-1))
rem,inu=cu('1'),cu('2');print('intercomunal',[(z_[1],z_[2]) for z_ in IZ],'remoción',rem,'inundación',inu)
def ctr(ge):
    R_=max(partes(ge),key=arh);return (min(x[0] for x in R_)+max(x[0] for x in R_))/2,(min(x[1] for x in R_)+max(x[1] for x in R_))/2
# el nombre de personas particulares del registro no se publica: va como inmueble y su dirección
PUB=re.compile(r'Edificio|Silos|Temsa|Hotel|Iglesia|Municipalidad|CGE|Hospital|FF\.CC|Sociedad');PA=[]
for f in json.load(open(A+'/../datos/patrimonio_minvu.geojson'))['features']:
    q_=f['properties'];x,y=ctr(f['geometry']);n_=q_['NOMBRE'].strip();n_={'Municipalidad de Rengo':'Oficina municipal de Rosario','Servivio de Salud (Hospital  Antiguo)':'Hospital antiguo','FF.CC. Bodega':'Bodega de ferrocarriles','CGE':'Edificio CGE','Iglesia-Basílica':'Iglesia Basílica'}.get(n_,n_)
    PA.append([n_ if PUB.search(q_['NOMBRE']) else 'Inmueble de conservación',q_['SECTOR'],(q_.get('DIRECCION') or '').strip(),round(u(x),6),round(v(y),6)])
ix_=open(P+'/index.html',encoding='utf-8').read();a_=ix_.index('var ICT_ESPACIOS=[')+17;t_=ix_[a_:ix_.index('];',a_)+1]
ES=json.loads(re.sub(r'([{,])\s*(id|nombre|tipologia|estado|lat|lng|problemas|propuestas|[a-z_]+):(?=["\[\d\-])',r'\1"\2":',re.sub(r',\s*\]',']',t_)))
# registros del catastro que son el mismo lugar (confirmado por el equipo): se cuenta una vez y se suman problemas y propuestas
DUP={63:56};NREG=len(ES)
for a_,b_ in DUP.items():
    o_,q_=(next(e_ for e_ in ES if e_['id']==i_) for i_ in(a_,b_));print('une',o_['nombre'],o_['estado'],o_['problemas'],o_['propuestas'],'→',q_['nombre'],q_['estado'],q_['problemas'],q_['propuestas']);assert o_['estado']==q_['estado']
    for k_ in('problemas','propuestas'): q_[k_]=q_[k_]+[x for x in o_[k_] if x not in q_[k_]]
    ES.remove(o_)
EO=['Excelente','Bueno','Regular','Deficiente','Crítico'];ES=[[q_['id'],q_['nombre'],q_['tipologia'],EO.index(q_['estado']),round(u(q_['lng']),6),round(v(q_['lat']),6),q_['problemas'],q_['propuestas']] for q_ in ES]
print('espacios',len(ES),[sum(q_[3]==k for q_ in ES) for k in range(5)],'fuera',sum(not dentro(W+q_[4]*(E-W),N-q_[5]*(N-S)) for q_ in ES),'patrimonio',len(PA),'lugares',len(LUG))
pz_=next(q_ for q_ in LUG if q_['n']=='Plaza de Armas de Rengo');dP=round(math.hypot((pz_['lon']-mu_['lon'])*KX,(pz_['lat']-mu_['lat'])*KY)*100)*10
LU=[[('Estación ' if q_['t']=='Estación de trenes' and not q_['n'].startswith('Est') else '')+q_['n'],q_['t'],round(u(q_['lon']),6),round(v(q_['lat']),6)] for q_ in LUG];MUN={'p':[round(w_,7) for x,y in mu_['planta'] for w_ in(u(x),v(y))],'n':mu_['pisos'],'u':round(u(mu_['lon']),6),'v':round(v(mu_['lat']),6)}
for q_,h_ in zip(HJ,HI):
    if q_['t'] in('Mercado','Gimnasio'): LU.append([q_['n'],q_['t'],round(sum(h_[4][0][:-2:2])/(len(h_[4][0])//2-1),6),round(sum(h_[4][0][1:-2:2])/(len(h_[4][0])//2-1),6)])
# ── dónde falta invertir: espacios deficientes o críticos, gente y proyectos a RAD km en línea recta ──
RAD=.4;PUBL=re.compile(r'plaza|[aá]reas? verdes?|cancha|parque|skate|patinaje|ode[oó]n|deportiv|gimnasio|medialuna|estaci[oó]n|juegos|mobiliario|arboriza|ilumina|luminaria',re.I) # las veredas quedan como «otros proyectos»: no recuperan el espacio
def cen(ge): R_=max(partes(ge),key=arh);R_=np.array(R_)[:,:2];return R_[:-1].mean(0)
CP=[(f,cen(f['geometry'])) for f in cj['features']]
PB=[(c_[0],c_[1],f['properties']['v'][0]) for f,c_ in CP if f['properties']['t']!='e' and f['properties'].get('v')]
IV=[]
for k_,q_ in enumerate(ES):
    if q_[3]<3: continue
    x,y=W+q_[4]*(E-W),N-q_[5]*(N-S);km=lambda a,b_:math.hypot((a-x)*KX,(b_-y)*KY)
    po=sum(p_[2] or 0 for p_ in PB if km(p_[0],p_[1])<=RAD);ce_=[]
    for j_,p_ in enumerate(PR):
        d_=[km(t['lon'],t['lat']) for t in ge_[p_[9]]['puntos'] if t['prec']!='localidad']
        if d_ and min(d_)<=RAD: ce_.append([j_,int(round(min(d_)*1000,-1)),1 if PUBL.search(p_[0]) else 0])
    ce_.sort(key=lambda t_:(-t_[2],t_[1]));ep=[PR[t_[0]] for t_ in ce_ if t_[2]]
    IV.append([k_,po,0 if not ep else 2 if any(p_[2]!='Cerrado' for p_ in ep) else 1,ce_])
IV.sort(key=lambda t_:(t_[2],-ES[t_[0]][3],-t_[1]))
for t_ in IV: print('  inv',t_[2],ES[t_[0]][1],'|',t_[1],[(PR[z_[0]][0][:50],PR[z_[0]][2],z_[1]) for z_ in t_[3] if z_[2]])
# ── ficha por sector: localidad del Censo 2024 ──
SEC={}
for f,c_ in CP: SEC.setdefault(f['properties']['loc'],[]).append((f,c_))
CJ=[(f['properties']['loc'],r_) for f,c_ in CP for r_ in [np.array(max(partes(f['geometry']),key=arh))[:,:2]]]
def locde(x,y):
    for f,c_ in CP:
        if sum(par(x,y,r_) for r_ in partes(f['geometry']))%2: return f['properties']['loc']
    return min(CJ,key=lambda t_:np.hypot((t_[1][:,0]-x)*KX,(t_[1][:,1]-y)*KY).min())[0]
def locs(pp):
    o_=np.full(len(pp),'',object)
    for f,c_ in CP:
        a=np.array(max(partes(f['geometry']),key=arh))[:,:2];c0=np.nonzero((o_=='')&(pp[:,0]>=a[:,0].min())&(pp[:,0]<=a[:,0].max())&(pp[:,1]>=a[:,1].min())&(pp[:,1]<=a[:,1].max()))[0]
        if len(c0): o_[c0[enp(pp[c0],f['geometry'])]]=f['properties']['loc']
    return o_
ll=lambda a,b_:(W+a*(E-W),N-b_*(N-S));lE=locs(eP);lG=locs(gp);print('edificios sin sector',int((lE=='').sum()),'celdas sin sector',int((lG=='').sum()))
rE=[np.any([enp(eP,f['geometry']) for f in ri_ if f['properties']['ZONA'].endswith(t_)],axis=0) for t_ in '12'];zG=np.full(len(gp),-1)
for f in fi_: zG[enp(gp,f['geometry'])]=f['properties']['_i']
aE=[locde(*ll(q_[3],q_[4])) for q_ in EE];aS=[locde(*ll(q_[3],q_[4])) for q_ in SA];aO=[locde(*ll(q_[4],q_[5])) for q_ in ES];aP=[sorted({locde(t['lon'],t['lat']) for t in ge_[p_[9]]['puntos']}) for p_ in PR]
# el colegio o proyecto que nombra otra localidad no se atribuye a la localidad censal que lo contiene o queda más cerca
OTRA={'Colegio Municipal de Apalta':'Apalta','Extensión del agua potable rural El Abra, sector Naicura':'Naicura','Extensión de agua potable del loteo Villa El Sol, sector Apalta':'Apalta'}
assert set(OTRA)<={q_[0] for q_ in EE}|{q_[0] for q_ in PR},'cambió un nombre de OTRA'
print('OTRA antes',[(EE[i][0],l_) for i,l_ in enumerate(aE) if EE[i][0] in OTRA],[(PR[i][0],l_) for i,l_ in enumerate(aP) if PR[i][0] in OTRA])
aE=[OTRA.get(EE[i][0],l_) for i,l_ in enumerate(aE)];aP=[[OTRA[PR[i][0]]] if PR[i][0] in OTRA else l_ for i,l_ in enumerate(aP)]
for t_ in IV: t_.append(aO[t_[0]])
bip=json.load(open(P+'/prioridad-inversion.json'))['proyectos'];CI={k:i for i,k in enumerate(cj['campos'])}
def cens(fs):
    V=[f['properties']['v'] for f in fs if f['properties'].get('v')];t_=lambda k:sum(x[CI[k]] or 0 for x in V);es_=[x for x in V if x[CI['esc']] and x[CI['esc']]>0]
    return dict(per=t_('per'),n013=t_('n013'),n60=t_('n60'),hog=t_('hog'),vp=t_('vp'),hac=t_('hac'),vpmp=t_('vpmp'),int=t_('int'),agua=t_('agua'),esc=round(sum(x[CI['esc']]*x[CI['p18']] for x in es_)/max(1,sum(x[CI['p18']] for x in es_)),1))
SE=[]
for nm,fs in SEC.items():
    c0=cens([f for f,_ in fs])
    if nm=='Indeterminada' or c0['per']<100: continue
    w_=np.array([max(1,(f['properties'].get('v') or [1])[0] or 1) for f,_ in fs]);cc=(np.array([c_ for _,c_ in fs])*w_[:,None]).sum(0)/w_.sum();m_=lE==nm;g_=lG==nm
    u_=[i for i,z_ in enumerate(PZ) if z_[2]==nm];zp={}
    for i in u_: zp[PZ[i][0]]=zp.get(PZ[i][0],0)+PZ[i][3]
    zi={int(i):int(round((zG[g_]==i).sum()*cel)) for i in set(zG[g_]) if i>=0}
    R0=[] if nm in haU else [e_ for f,_ in fs for r_ in partes(f['geometry']) for e_ in [enc(r_,4)] if e_ and len(e_)>=8]
    d_=np.hypot((np.array([c_ for _,c_ in fs])[:,0]-cc[0])*KX,(np.array([c_ for _,c_ in fs])[:,1]-cc[1])*KY).max()
    SE.append(dict(n=nm,u=round(u(cc[0]),6),v=round(v(cc[1]),6),d=round(float(d_),2),c=c0,ed=int(m_.sum()),ri=[int((m_&rE[0]).sum()),int((m_&rE[1]).sum())],zp=sorted(([k,round(x,1)] for k,x in zp.items()),key=lambda t_:-t_[1]),zi=sorted(([k,x] for k,x in zi.items() if x>0),key=lambda t_:-t_[1]),E=[i for i,l_ in enumerate(aE) if l_==nm],S=[i for i,l_ in enumerate(aS) if l_==nm],O=[i for i,l_ in enumerate(aO) if l_==nm],P=[i for i,l_ in enumerate(aP) if nm in l_],b=sum(p_['u']=='loc' and p_['l']==nm for p_ in bip),r=R0))
SE.sort(key=lambda q_:-q_['c']['per']);CT=cens(cj['features'])
for q_ in SE: print('  sector',q_['n'],q_['c']['per'],'col',len(q_['E']),'sal',len(q_['S']),'esp',len(q_['O']),'pro',len(q_['P']),'bip',q_['b'],'edif',q_['ed'],'riesgo',q_['ri'],'d',q_['d'])
# ── qué queda cerca: distancia a pie por calles a escuela, salud y plaza ──
import cercania as CE
no_=('motorway','motorway_link','trunk','trunk_link')
VW=[f['geometry']['coordinates'] for f in CL+vf if f['properties'].get('highway') and f['properties']['highway'] not in no_ and f['properties'].get('access')!='no' and f['geometry']['type']=='LineString']+[w['geometry'] for w in json.load(open(A+'/../datos/peatonal_osm.json'))['vias']]
NP,NG=CE.red(VW,KX,KY);print('red: cortes unidos',CE.une(NP,NG,.015));ok_,cg_=CE.principal(NG);print('red',len(NP),'nodos; partes',cg_)
m2=np.nonzero(ok_)[0];nue=np.full(len(NP),-1);nue[m2]=range(len(m2));NG=[[(int(nue[b_]),w) for b_,w in NG[i]] for i in m2];NP=NP[m2]
esc_=[q_ for q_ in ed_['est'] if q_.get('la') and 'Enseñanza Básica' in q_['niv'] and 'Aula Hospitalaria' not in q_['n']]
def borde(ge):
    o_=[]
    for r_ in partes(ge):
        for a,b_ in zip(r_,r_[1:]):
            n_=max(1,math.ceil(math.hypot((b_[0]-a[0])*KX,(b_[1]-a[1])*KY)/.02));o_+=[(a[0]+(b_[0]-a[0])*i/n_,a[1]+(b_[1]-a[1])*i/n_) for i in range(n_)]
    return o_
plz=[f for f in av if f['properties'].get('leisure')=='park' and dentro(*partes(f['geometry'])[0][0][:2])]
ct_=[q_ for q_ in ES if re.match(r'(Plaza|Parque)',q_[2])]
SV=[[(q_['lo'],q_['la']) for q_ in esc_],[ll(q_[3],q_[4]) for q_ in SA],[p_ for f in plz for p_ in borde(f['geometry'])]+[ll(q_[4],q_[5]) for q_ in ct_]]
print('cercanía: escuelas',len(SV[0]),'salud',len(SV[1]),'plazas y parques OSM',len(plz),'del catastro',len(ct_))
PV=[]
for f in plz:
    r_=max(partes(f['geometry']),key=arh);PV.append([f['properties'].get('name') or 'Plaza o parque sin nombre en el mapa',round(u(sum(a[0] for a in r_)/len(r_)),6),round(v(sum(a[1] for a in r_)/len(r_)),6)])
for q_ in ct_:
    if min(math.hypot((q_[4]-t[1])*(E-W)*KX,(q_[5]-t[2])*(N-S)*KY) for t in PV[:len(plz)])>.1: PV.append([q_[1],q_[4],q_[5]])
DN=[]
for v_ in SV:
    i_,d_=CE.cercano(NP,np.array(v_)*[KX,KY]);DN.append(CE.desde(NG,i_,d_))
ed=np.array(ED);eb=np.c_[(W+ed[:,0]/65535*(E-W))*KX,(N-ed[:,1]/65535*(N-S))*KY];ei_,ed_d=CE.cercano(NP,eb)
KM=[];kf=[];
for n_,f in enumerate(cj['features']):
    if f['properties']['t']=='e': continue
    for po in f['geometry']['coordinates']:
        e=[x for x in (enc(r,2) for r in po) if x and len(x)>=8]
        if e: kf.append(n_)
assert len(kf)==len(MZ);cas_={}
for i,k_ in enumerate(ed[:,5]):
    if k_: cas_.setdefault(kf[k_-1],[]).append(i)
DF={};sc_=0
for n_ in sorted(set(kf)):
    if n_ in cas_: c_=cas_[n_];DF[n_]=[float(np.median(D_[ei_[c_]]+ed_d[c_]))*1000 for D_ in DN]
    else:
        sc_+=1;x,y=np.array(max(partes(cj['features'][n_]['geometry']),key=arh))[:,:2].mean(0);i_,d_=CE.cercano(NP,np.array([[x*KX,y*KY]]));DF[n_]=[float(D_[i_[0]]+d_[0])*1000 for D_ in DN]
bn=lambda d:sum(d>x for x in CE.BA)
for m_,n_ in zip(MZ,kf): KM.append([int(round(d,-1)) for d in DF[n_]])
CR=[]
for s_ in range(3):
    T_=[0]*4;Sx={}
    for n_,d in DF.items():
        p_=cj['features'][n_]['properties'];x=(p_.get('v') or [0]*14)[CI['n013'] if s_==0 else 0] or 0;T_[bn(d[s_])]+=x;q_=Sx.setdefault(p_['loc'],[0,0]);q_[0]+=x;q_[1]+=x if d[s_]>800 else 0
    CR.append([T_,sorted(([k_,x[1],x[0]] for k_,x in Sx.items() if x[1] and k_!='Indeterminada'),key=lambda t_:-t_[1])])
    print('cerca',s_,T_,sum(T_),CR[-1][1][:7])
lej=[(n_,float(np.median(ed_d[cas_[n_]]))) for n_ in cas_];print('cercanía: personas del Censo',tot,'dibujadas',dib,'niños',sum((f['properties'].get('v') or [0]*14)[CI['n013']] or 0 for f in cj['features']),'| manzanas con casas a más de 300 m de la red',sum(d>.3 for _,d in lej),'personas',sum((cj['features'][n_]['properties'].get('v') or [0])[0] or 0 for n_,d in lej if d>.3))
# ── qué hay en zonas de riesgo (plan intercomunal): personas según las casas de cada manzana, y lugares dentro o en el borde ──
def bordeR(t_):
    o_=[]
    for f in ri_:
        if f['properties']['ZONA'].endswith(t_): o_+=[(x*KX,y*KY,a_*KX,b_*KY) for r_ in partes(f['geometry']) for (x,y),(a_,b_) in zip([p[:2] for p in r_],[p[:2] for p in r_[1:]])]
    return np.array(o_)
def dseg(p_,B):
    d_=B[:,2:]-B[:,:2];t_=np.clip(((p_-B[:,:2])*d_).sum(1)/np.maximum((d_**2).sum(1),1e-15),0,1);return float(np.hypot(*(B[:,:2]+d_*t_[:,None]-p_).T).min())
BO=.05;RG=[]
for ti_,t_ in enumerate('12'):
    B=bordeR(t_);fr_=[f for f in ri_ if f['properties']['ZONA'].endswith(t_)];den_=lambda pts:np.any([enp(np.array(pts),f['geometry']) for f in fr_],axis=0)
    lu=[('e',i,ll(q_[3],q_[4])) for i,q_ in enumerate(EE)]+[('h',i,ll(q_[3],q_[4])) for i,q_ in enumerate(SA)]+[('o',i,ll(q_[4],q_[5])) for i,q_ in enumerate(ES)]
    di=den_([x[2] for x in lu]);L_=[]
    for (k_,i,p_),d_ in zip(lu,di):
        m_=dseg(np.array(p_)*[KX,KY],B)
        if d_ or m_<=BO: L_.append([k_,i,1 if d_ else 0,int(round(m_*1000,-1))])
    sx={};tp=0
    for n_ in set(kf):
        p_=cj['features'][n_]['properties'];per=(p_.get('v') or [0])[0] or 0
        if not per: continue
        if n_ in cas_: fr=float(rE[ti_][cas_[n_]].mean())
        else: fr=float(den_([np.array(max(partes(cj['features'][n_]['geometry']),key=arh))[:,:2].mean(0)])[0])
        if fr: tp+=per*fr;sx[p_['loc']]=sx.get(p_['loc'],0)+per*fr
    fue=int((rE[ti_]&(ed[:,5]==0)).sum());hu=[int(round((den_(gp)&enp(gp,f['geometry'])).sum()*cel)) for f in json.load(open(A+'/../datos/limite_urbano_minvu.geojson'))['features']]
    RG.append([int(round(tp)),int(rE[ti_].sum()),fue,sorted(([k_,int(round(x))] for k_,x in sx.items() if x>=5 and k_!='Indeterminada'),key=lambda z:-z[1]),sorted(L_,key=lambda z:(-z[2],'heo'.index(z[0])))])
    print('RIESGO',t_,RG[-1][:4],'ha dentro de limites urbanos',hu)
    for k_,i,d_,m_ in RG[-1][4]: print('RIESGO  ',k_,'dentro' if d_ else 'borde',m_,{'e':EE,'h':SA}.get(k_,ES)[i][0 if k_!='o' else 1])
# ── amenaza de incendio forestal (CONAF, 2024; celdas de 10 m, servicio de SENAPRED): 0 nula, 1 baja, 2 media, 3 alta, 4 muy alta ──
IFZ=np.array(Image.open(A+'/../datos/amenaza_incendio_conaf.png'));IX,IY=316676.73230172973,6209803.9430186
def utm19(lon,lat):
    a=6378137;f_=1/298.257223563;e2=f_*(2-f_);ep=e2/(1-e2);p=np.radians(lat);l=np.radians(np.asarray(lon)+69)
    n_=a/np.sqrt(1-e2*np.sin(p)**2);t=np.tan(p)**2;c=ep*np.cos(p)**2;q=l*np.cos(p);m=a*((1-e2/4-3*e2**2/64-5*e2**3/256)*p-(3*e2/8+3*e2**2/32+45*e2**3/1024)*np.sin(2*p)+(15*e2**2/256+45*e2**3/1024)*np.sin(4*p)-(35*e2**3/3072)*np.sin(6*p))
    return .9996*n_*(q+(1-t+c)*q**3/6+(5-18*t+t*t+72*c-58*ep)*q**5/120)+500000,.9996*(m+n_*np.tan(p)*(q*q/2+(5-t+9*c+4*c*c)*q**4/24+(61-58*t+t*t+600*c-330*ep)*q**6/720))+1e7
def pif(lon,lat):
    x_,y_=utm19(lon,lat);return np.floor((IY-y_)/10).astype(int),np.floor((x_-IX)/10).astype(int)
RIF=10;dy_,dx_=np.mgrid[-RIF:RIF+1,-RIF:RIF+1];cir=np.hypot(dy_,dx_)<=RIF;dy_,dx_=dy_[cir],dx_[cir];dm_=np.hypot(dy_,dx_)*10
def cercaIF(lon,lat):
    """Nivel propio, y distancia en m a la celda alta o muy alta más cercana (999 si está a más de 100 m)."""
    r_,c_=pif(np.asarray(lon),np.asarray(lat));d_=np.full(len(r_),999.)
    for a_,b_,m_ in zip(dy_,dx_,dm_): d_=np.where(IFZ[r_+a_,c_+b_]>=3,np.minimum(d_,m_),d_)
    return IFZ[r_,c_],d_
gx,gy=np.meshgrid(W+(np.arange(1540)+.5)/1540*(E-W),N-(np.arange(1254)+.5)/1254*(N-S));r_,c_=pif(gx,gy)
vt=np.zeros((5,)+gx.shape,np.uint8)
for a_ in(-1,0,1):
    for b_ in(-1,0,1):
        z_=IFZ[r_+a_,c_+b_]
        for k_ in range(5): vt[k_]+=z_==k_
IFM=vt.argmax(0).astype(np.uint8);ce_=IFZ[r_,c_];den=np.zeros(gx.size,bool);[np.logical_xor(den,enp(np.c_[gx.ravel(),gy.ravel()],{'type':'Polygon','coordinates':[r]}),out=den) for r in lim];den=den.reshape(gx.shape);IFM[~den]=0;IFM[IFM<3]=0
hc_=[int(round((den&(ce_==k_)).sum()/den.sum()*584.1*100)) for k_ in range(5)]
# Riesgo junto a las viviendas («zonas de interfaz»), calculado por CONAF; no se estiman personas ni se listan lugares: la fuente no lo permite con seriedad
IZF=json.load(open(A+'/../datos/interfaz_conaf_rengo.json'))['filas']
RG.append([0,0,0,[],[],hc_,[round(sum(x['sup_ha'] for x in IZF if x['risk_value']==k_)) for k_ in range(5)],round(sum(x['sup_ha'] for x in IZF))])
import io;im=Image.fromarray(IFM);im.putpalette([0,0,0]*3+[233,150,52, 110,24,66]+[0]*753);bf=io.BytesIO();im.save(bf,'PNG',optimize=True,transparency=bytes([0,0,0,255,255]));IFP=base64.b64encode(bf.getvalue()).decode()
print('INCENDIO ha',hc_,sum(hc_),'interfaz',RG[2][6],'png KB',len(IFP)//1024)
MZC=KM;print('manzanas sin casas',sc_,'mediana m',[round(float(np.median([d[k] for d in DF.values()]))) for k in range(3)])
print('comuna',CT,'sectores',len(SE),'personas',sum(q_['c']['per'] for q_ in SE));fu_=set(q_['n'] for q_ in SE)
print('fuera de ficha: colegios',[EE[i][0] for i,l_ in enumerate(aE) if l_ not in fu_],'salud',[SA[i][0] for i,l_ in enumerate(aS) if l_ not in fu_],'espacios',[(ES[i][1],l_) for i,l_ in enumerate(aO) if l_ not in fu_])
print('espacios rurales',[(ES[i][1],l_) for i,l_ in enumerate(aO) if l_!='Rengo'])
PG={k:w_ for k,w_ in json.load(open(A+'/../datos/paginas.json')).items() if k[0]!='_'}
for w_ in PG.values(): assert f'id="{w_[0]}"' in ix_,w_
eu=sum(1 for e_ in ED if sum(par(W+e_[0]/65535*(E-W),N-e_[1]/65535*(N-S),x) for x in rsU)%2)
mil=lambda x:f'{x:,}'.replace(',','.')
VA=dict(min=round(float(c.min())),ancho=round((lim[0][:,0].max()-lim[0][:,0].min())*KX),sobre1000=round(float((c>1000).mean()*100)),pctUrb=round(sum(haU.values())/584.1),pctEdif=round(100*eu/len(ED)),haZCH=zon['Rengo','ZCH'][0],haZI=round(haZ['ZI']),haRosario=round(haU['Rosario']),haEsmeralda=round(haU['Esmeralda']),pobEsmeralda=mil(next(q_['c']['per'] for q_ in SE if q_['n']=='Esmeralda')),haZR1=zon['Rengo','ZR1'][0],nSalud=len(SA),nCesfam=sum(q_[1]=='CESFAM' for q_ in SA),nPosta=sum(q_[1]=='Posta rural' for q_ in SA),nPro=len(PR),nPat=len(PA),zMuni=next((lambda t:t.split(' ',1)[0]+', de '+t.split('Zona de ',1)[-1].lower()+',')(PZ[i][1]) for i,f in enumerate(pr_) if sum(par(mu_['lon'],mu_['lat'],x) for x in partes(f['geometry']))%2),pisos=mu_['pisos'],dPlaza=dP,nEsp=len(ES),nReg=NREG,nMalos=sum(q_[3]>2 for q_ in ES),edInu=mil(inu[0]),edRem=mil(rem[0]),haAgro=mil(sum(z_[2] for z_ in IZ if z_[0]==1)),haMont=mil(sum(z_[2] for z_ in IZ if z_[0]==4)),nSinP=sum(t_[2]==0 for t_ in IV),nViejo=sum(t_[2]==1 for t_ in IV),nVig=sum(t_[2]==2 for t_ in IV),nProU=len(PR),nProT=len(sd['proyectos']),pobDib=f'{dib:,}'.replace(',','.'))
VA={k:(f'{x:.1f}'.replace('.',',') if isinstance(x,float) else x) for k,x in VA.items()};print('cifras',VA)
PC=[]
for q_ in json.load(open(A+'/../datos/puntos_clave.json'))['puntos']:
    o_={k:q_[k] for k in('titulo','vista','dist','az','el','muestra','fuente','pin') if k in q_};o_['texto']=q_['texto'].format(**VA)
    if 'zona' in q_: r_=zon[tuple(q_['zona'])][1];q_['lon']=(min(x[0] for x in r_)+max(x[0] for x in r_))/2;q_['lat']=(min(x[1] for x in r_)+max(x[1] for x in r_))/2
    if 'lat' in q_: o_['u'],o_['v']=round(u(q_['lon']),6),round(v(q_['lat']),6)
    PC.append(o_)
b=lambda a:base64.b64encode(a.tobytes()).decode()
meta=dict(w=W,e=E,s=S,n=N,nc=NC,nr=NR,kw=round(KW,4),kh=round(KH,4),q=Q,min=round(float(c.min())),max=round(float(c.max())),km2=584.1,sobre1000=round(float((c>1000).mean()*100)),ancho=round((lim[0][:,0].max()-lim[0][:,0].min())*KX),pob=tot,pobDib=dib,edif=len(ED),mz=len(MZ),prT=len(sd['proyectos']),prF=sd['actualizado'],ae=AE)
# accidentes y obras por calle (calles_accidentes.py)
ca_=json.load(open(A+'/../datos/calles_accidentes.json'));e_=lambda l:enc(l,.8)
CA_={'li':[[q_['n'],q_['t'],q_['les'],q_['gra'],round(u(q_['pt'][0]),6),round(v(q_['pt'][1]),6),q_['o']] for q_ in ca_['lista']],'tr':[[z_,i_,e_(l)] for z_,i_,l in ca_['tramos'] if e_(l)],
 'ob':[[q_['n'],q_['e'],q_['d'],q_['m'],q_['c'],q_['f']] for q_ in ca_['obras']],'ol':[[q_['e'],e_(l),next((i_ for i_,z_ in enumerate(ca_['lista']) if z_['c']==q_['calles'][min(j_,len(q_['calles'])-1)]),-1)] for q_ in ca_['obras'] for j_,l in enumerate(q_['lin']) if e_(l)],
 'sc':[[q_['n'],q_['m'],q_['c'],q_['f']] for q_ in ca_['sin_calle']],'k':[ca_[k_] for k_ in('total','con_punto','repetidos','usados','en_calle')]}
print('calles con accidentes u obras',len(CA_['li']),'tramos',len(CA_['tr']),'obras',len(CA_['ob']))
# construcciones de Google que ya están modeladas (salón parroquial, glorieta y las que «quita» de hitos_osm.json señala): no se dibujan, pero siguen en los conteos
gl_=next(q_ for q_ in json.load(open(A+'/../datos/mobiliario_osm.json'))['elementos'] if q_['tipo']=='glorieta');pa_=next(q_ for q_ in HJ if q_['clase']=='parroquial')['planta'][0];pa_=[pa_[i_] for i_ in (1,2,3,5,10,1)]
qt_=np.array([t_ for q_ in HJ for t_ in q_.get('quita',[])])
def modelada(e_):
    x_,y_=W+e_[0]/65535*(E-W),N-e_[1]/65535*(N-S);return par(x_,y_,pa_) or math.hypot((x_-gl_['lon'])*KX,(y_-gl_['lat'])*KY)<.009 or bool((np.hypot((qt_[:,0]-x_)*KX,(qt_[:,1]-y_)*KY)<.002).any())
EDV=[e_ for e_ in ED if not modelada(e_)];print('dibujadas',len(EDV),'de',len(ED))
O={'CA':CA_,'m':meta,'h':b(np.rint(H*10).astype('<u2')),'k':base64.b64encode(np.packbits(mk.ravel()).tobytes()).decode(),'lim':[enc(r,6) for r in lim],'C':C,'L':L,'MZ':MZ,'ED':b(np.array(EDV,'<u2')),'CN':CN,'PR':PR,'PZ':PZ,'IZ':IZ,'PA':PA,'ES':ES,'LU':LU,'MUN':MUN,'HI':HI,'MO':MO,'PG':PG,'RI':[rem,inu],'IV':IV,'NREG':NREG,'SE':SE,'CT':CT,'PC':PC,'RG':RG,'IFP':IFP,'CE':[CR,MZC,[len(SV[0]),len(SV[1]),len(plz),len(ct_)],[i for i,q_ in enumerate([x for x in ed_['est'] if x.get('la')]) if q_ in esc_],PV,CT['n013']],'EE':EE,'SA':SA,'AR':AR,'PT':PT}
# suelo satelital, árboles, recintos y superficie de calles (scripts/realismo/); accidentes por año, tipo y colegio
O.update(json.load(open(A+'/../datos/realismo.json')));assert len(O['PT_PAR'])==len(C['par']);AD_=json.load(open(A+'/../datos/arbolado.json'));O['AD']={k_:AD_[k_] for k_ in('U','V','n','control')};assert len(O['VS'])==len(L['cal']),'cambiaron las calles: volver a correr realismo/extra.py'
# áreas verdes del catastro del Minvu que no están en OpenStreetMap: se agregan al suelo verde
nv_=0
for f in json.load(open(A+'/../datos/nuevas/instituciones/areas_verdes.geojson'))['features']:
    r_=max(partes(f['geometry']),key=len);xs,ys=[q_[0] for q_ in r_],[q_[1] for q_ in r_];pt_=[(min(xs)+(max(xs)-min(xs))*(i_+.5)/9,min(ys)+(max(ys)-min(ys))*(j_+.5)/9) for i_ in range(9) for j_ in range(9)]
    pt_=[q_ for q_ in pt_ if dentro_v(np.array([q_[0]]),np.array([q_[1]]),np.array(r_)[:,:2])[0]];ce_=[z_ for z_ in pp_ if not(max(a_[0] for a_ in z_)<min(xs) or min(a_[0] for a_ in z_)>max(xs) or max(a_[1] for a_ in z_)<min(ys) or min(a_[1] for a_ in z_)>max(ys))]
    if not pt_ or sum(any(dentro_v(np.array([q_[0]]),np.array([q_[1]]),np.array(z_)[:,:2])[0] for z_ in ce_) for q_ in pt_)/len(pt_)>.25: continue
    e_=enc([q_[:2] for q_ in r_],1)
    if e_: C['par'].append([0,e_]);O['PT_PAR']+='2' if f['properties']['tipo']=='Plaza' else '1' if f['properties']['tipo']=='Parque' else '0';nv_+=1
print('áreas verdes agregadas del catastro',nv_,'de',len(C['par']))
O['CL']=[[l['y'],l['ti'],l['col']] for l in ca_['lista']];O['CC']=[[q_['t'],q_['atr'],q_['les'],q_['gra'],q_['o']] for q_ in ca_['colegios']];assert [q_['n'] for q_ in ca_['colegios']]==[x['n'] for x in ed_['est'] if x.get('la')],'cambió la lista de colegios: volver a correr calles_accidentes.py'
# mapas temáticos de la pestaña «Mapas» (mapas.py y mapas_tiempo.py; datos en ../datos/nuevas)
import mapas as MT
def mascara_(lo,la):
    m_=np.zeros((len(la),len(lo)),bool);r=lim[0];x1,y1=r[:-1].T;x2,y2=r[1:].T
    for i_,y in enumerate(la):
        k_=(y1>y)!=(y2>y)
        if k_.any(): m_[i_]=(lo[:,None]<((x2-x1)[k_]*(y-y1[k_])/(y2-y1)[k_]+x1[k_])).sum(1)%2>0
    return m_
hm_=dict(u=u,v=v,enc=enc,dentro=dentro,partes=partes,toca=toca,mascara=mascara_);O['MP']=MT.mapas(hm_);O['PLT']=hm_['plantar'];O['BIP']=hm_['bip'];O['SUB']=hm_['subdere'];print('mapas',len(O['MP']['m']),{m_['k']:len(json.dumps(m_))//1024 for m_ in O['MP']['m']})
import archivo_visual;O['AV']=archivo_visual.cargar()
V=D+'/crudos/vendor';sg=lambda s:s.replace('</script','<\\/script');rd=lambda f:open(f,encoding='utf-8').read()
h=rd(A+'/plantilla.html').replace('/*__HISTORICO__*/',rd(A+'/historico3d.js')).replace('/*__PLANTAR__*/',rd(A+'/plantar.js')).replace('/*__BIP__*/',rd(A+'/bip.js')).replace('/*__SUB__*/',rd(A+'/sub.js')).replace('/*__MOVER__*/',rd(A+'/mover.js')).replace('/*__SOMBRA__*/',rd(A+'/sombra.js').rstrip('\n')).replace('/*__PANEL__*/',rd(A+'/panel.js')).replace('/*__ARBOLADO__*/',rd(A+'/arbolado.js')).replace('/*__MODELOS__*/',rd(A+'/modelos_foto.js')).replace('/*__ARCHIVO__*/',rd(A+'/archivo_visual.js'));fo=lambda f:base64.b64encode(open(f'{P}/fonts/{f}-latin.woff','rb').read()).decode()
for a,w in (('/*__THREE__*/',sg(rd(V+'/three.min.js'))),('/*__ORBIT__*/',sg(rd(V+'/OrbitControls.js'))),('/*__DATOS__*/',sg(json.dumps(O,ensure_ascii=False,separators=(',',':')))),('__POP__',fo('Poppins-SemiBold')),('__INS__',fo('InstrumentSans-Regular')),('__INB__',fo('InstrumentSans-Bold')),('__LOGO__',base64.b64encode(open(P+'/logo-pladeco.webp','rb').read()).decode())):
    assert h.count(a)==1,a;h=h.replace(a,w)
open(A+'/../maqueta_3d_rengo.html','w',encoding='utf-8').write(h)
print(meta,'KB',len(h)//1024,{k:len(w) for k,w in {**C,**L}.items()},'nombres',len(PT))
