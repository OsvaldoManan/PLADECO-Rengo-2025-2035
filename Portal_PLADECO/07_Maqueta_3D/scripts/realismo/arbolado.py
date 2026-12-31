"""Ubica árboles y mide la cobertura de copas. Uso: python3 arbolado.py CARPETA_TEMPORAL
Lee por rangos (unos 110 MB, que quedan solo en la carpeta temporal):
 - altura de copas v2, puntos de 1 m: Meta y World Resources Institute (CC BY 4.0); la imagen de origen es de octubre y noviembre de 2019
 - Sentinel-2, 16-02-2026, bandas B04 y B08 de 10 m: Copernicus. Confirma que ahí sigue habiendo vegetación
Usa además edificios de Google Open Buildings, límites urbanos y catastro de áreas verdes del Minvu, árboles y parques de OpenStreetMap y manzanas del Censo 2024.
Escribe ../../datos/arbolado.json. La detección es automática: no reconoce especies ni reemplaza un catastro en terreno."""
import sys,os,json,math,csv,re,base64
import numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw
from cog import Cog
A=os.path.dirname(os.path.abspath(__file__));P=A+'/../../../';M3=P+'07_Maqueta_3D/datos/';TMP=sys.argv[1] if len(sys.argv)>1 else '.'
W,E,S,N=-70.965,-70.462,-34.613,-34.274;VALLE=(-70.965,-34.52,-70.72,-34.30);ALTO=3;VERDE=.3
R=6378137;s=1.1943285669558747;PX=s*math.cos(math.radians(-34.4))
B='https://dataforgood-fb-data.s3.amazonaws.com/forests/v2/global/dinov3_global_chm_v2_ml3/chm/%s.tif'
B2='https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/19/H/%s/2026/2/S2B_19H%s_20260216_0_L2A/%s.tif'
mx=lambda lo:np.radians(lo)*R;my=lambda la:np.log(np.tan(np.pi/4+np.radians(la)/2))*R
def org(q):
    x=y=0
    for c in q:x=x*2+(int(c)&1);y=y*2+(int(c)>>1)
    t=2*math.pi*R/2**len(q);return -math.pi*R+x*t,math.pi*R-y*t
GX,GY=org('2102312110');X0,X1=int((mx(VALLE[0])-GX)/s),int((mx(VALLE[2])-GX)/s);Y0,Y1=int((GY-my(VALLE[3]))/s),int((GY-my(VALLE[1]))/s);GX+=X0*s;GY-=Y0*s;AN,AL=X1-X0,Y1-Y0
ll=lambda c,f:(np.degrees((GX+(c+.5)*s)/R),np.degrees(2*np.arctan(np.exp((GY-(f+.5)*s)/R))-math.pi/2))
cf=lambda lo,la:((mx(lo)-GX)/s-.5,(GY-my(la))/s-.5)
def utm(lo,la):
    a=6378137.;f=1/298.257223563;e2=f*(2-f);ep=e2/(1-e2);k=.9996;p=np.radians(la);l=np.radians(lo+69)
    n=a/np.sqrt(1-e2*np.sin(p)**2);t=np.tan(p)**2;c=ep*np.cos(p)**2;q=np.cos(p)*l
    m=a*((1-e2/4-3*e2**2/64-5*e2**3/256)*p-(3*e2/8+3*e2**2/32+45*e2**3/1024)*np.sin(2*p)+(15*e2**2/256+45*e2**3/1024)*np.sin(4*p)-(35*e2**3/3072)*np.sin(6*p))
    return k*n*(q+(1-t+c)*q**3/6+(5-18*t+t*t+72*c-58*ep)*q**5/120)+500000,k*(m+n*np.tan(p)*(q*q/2+(5-t+9*c+4*c*c)*q**4/24+(61-58*t+t*t+600*c-330*ep)*q**6/720))+1e7
def baja():
    if not os.path.exists(TMP+'/chm.npy'):
        o=np.zeros((AL,AN),'u1')
        for q in('2102310332','2102312110'):
            gx,gy=org(q);c0,f0=round((gx-GX)/s),round((GY-gy)/s);a=[max(0,-c0),max(0,-f0),min(32768,AN-c0),min(32768,AL-f0)]
            im,(x,y)=Cog(B%q).win(0,*a);o[f0+y:f0+y+im.shape[0],c0+x:c0+x+im.shape[1]]=im[...,0]
        np.save(TMP+'/chm.npy',o)
    X,Y=utm(np.array([VALLE[0],VALLE[2]]*2),np.array([VALLE[3]]*2+[VALLE[1]]*2))
    for q in('CC','CB'):
        if os.path.exists(f'{TMP}/{q}.npz'):continue
        r=[]
        for z in('B04','B08'):
            c=Cog(B2%(q,q,z));_,_,_,gx,gy,_=c.ifd[0][33922];im,(x,y)=c.win(0,int((X.min()-gx)/10),int((gy-Y.max())/10),int((X.max()-gx)/10)+1,int((gy-Y.min())/10)+1);r.append(im[...,0].astype('f4'))
        np.savez(f'{TMP}/{q}.npz',nd=np.where(r[0]+r[1]>0,(r[1]-r[0])/np.maximum(r[0]+r[1],1),-1),o=(gx+x*10,gy-y*10))
_n={}
def verdor(lo,la):
    X,Y=utm(lo,la);r=np.full(X.shape,-1.)
    for q in('CC','CB'):
        if q not in _n:
            z=np.load(f'{TMP}/{q}.npz');a=np.pad(z['nd'],1,mode='edge');_n[q]=(np.max([a[i:i+z['nd'].shape[0],j:j+z['nd'].shape[1]] for i in range(3) for j in range(3)],0),z['o']) # el mayor de los 9 puntos vecinos
        a,(gx,gy)=_n[q];i=((X-gx)/10).astype(int);j=((gy-Y)/10).astype(int);k=(i>=0)&(j>=0)&(i<a.shape[1])&(j<a.shape[0]);r[k]=np.maximum(r[k],a[j[k],i[k]])
    return r
def maxi(a,r):
    p=np.pad(a,r)
    for ax in(0,1):
        q=p
        for i in range(1,r+1):q=np.maximum(q,np.maximum(np.roll(p,i,ax),np.roll(p,-i,ax)))
        p=q
    return p[r:-r,r:-r]
def banda(i0):
    "copas: punto más alto de su entorno; el radio es hasta donde la altura baja a la mitad o vuelve a subir"
    m=14;a0=max(0,i0-m);z=np.array(np.load(TMP+'/chm.npy',mmap_mode='r')[a0:i0+1200+m]);z[z==255]=0;f=z.astype('f4');g=np.pad(f,1,mode='edge');K=[1,2,1];q=sum(K[i]*K[j]*g[i:i+f.shape[0],j:j+f.shape[1]] for i in range(3) for j in range(3))/16;n=f.shape[1]
    q+=np.modf(np.sin((np.arange(a0,a0+f.shape[0])[:,None]*12.9898+np.arange(n)[None,:]*78.233))*43758.5453)[0].astype('f4')*5e-4
    pk=(z>=ALTO)&(((q==maxi(q,2))&(q<9))|((q==maxi(q,4))&(q>=9)));pk[:i0-a0]=0;pk[i0-a0+1200:]=0;F,C=np.nonzero(pk);h=z[F,C].astype(float);r=np.zeros(len(h))
    for a in range(8):
        dx,dy=math.cos(a*math.pi/4),math.sin(a*math.pi/4);v=np.ones(len(h),bool);d=np.zeros(len(h));pr=q[F,C].copy()
        for k in range(1,9):t=q[np.clip(np.rint(F+dy*k).astype(int),0,q.shape[0]-1),np.clip(np.rint(C+dx*k).astype(int),0,n-1)];v&=(t>=h*.5)&(t<=pr+.4);pr=t;d[v]=k
        r+=(d+.5)*PX/8
    return F+a0,C,h,r
def rast(ps,caja=None):
    x0,y0,w,a=caja or(0,0,AN,AL);im=Image.new('1',(w,a));d=ImageDraw.Draw(im)
    for p in ps:
        q=np.array(p)[:,:2];c,f=cf(q[:,0],q[:,1])
        if c.max()<x0 or f.max()<y0 or c.min()>x0+w or f.min()>y0+a:continue
        d.polygon([(float(x)-x0,float(y)-y0) for x,y in zip(c,f)],fill=1)
    return np.asarray(im)
ext=lambda g:[p[0] for p in(g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']])]
if __name__=='__main__':
    baja();o=np.load(TMP+'/chm.npy',mmap_mode='r')
    with Pool(5,maxtasksperchild=3) as p:F,C,h,r=[np.concatenate(q) for q in zip(*p.map(banda,range(0,AL,1200),1))]
    lo,la=ll(C,F);v=verdor(lo,la);r=np.minimum(np.minimum(r,.8+.36*h),6);gj=lambda f:json.load(open(f))['features']
    ed=rast([[tuple(map(float,q.split())) for q in re.findall(r'-?\d+\.?\d* -?\d+\.?\d*',w['geometry'])] for w in csv.DictReader(open(M3+'edificios_google.csv')) if float(w['confidence'])>=.75])
    com=rast(ext(gj(P+'06_Mapa_3D/datos/limite_comunal_rengo.geojson')[0]['geometry']));UR={f['properties']['NOM'][17:]:rast(ext(f['geometry'])) for f in gj(M3+'limite_urbano_minvu.geojson')};ur=np.any(list(UR.values()),0);iu=ur[F,C]
    sobre=ed[F,C];ok=com[F,C]&~sobre&(v>=VERDE)
    OS=np.array([f['geometry']['coordinates'] for f in gj(P+'06_Mapa_3D/datos/arbolado_puntos_filas.geojson') if f['geometry']['type']=='Point'])
    c,f=cf(OS[:,0],OS[:,1]);d=(c>5)&(f>5)&(c<AN-6)&(f<AL-6);OS,c,f=OS[d],c[d],f[d]
    # comparación con lo registrado en OpenStreetMap, dentro de la ciudad
    q=ur[f.astype(int),c.astype(int)];mide=lambda c,f:np.mean([np.array(o[int(b)-4:int(b)+5,int(a)-4:int(a)+5]).max()>=ALTO for a,b in zip(c,f)]);j,i=np.nonzero(ur[::7,::7]);k=np.random.default_rng(3).integers(0,len(i),4000)
    ctl={'osm':int(q.sum()),'acierto':round(100*mide(c[q],f[q])),'azar':round(100*mide(i[k]*7,j[k]*7)),'verdor':round(100*float((verdor(OS[q,0],OS[q,1])>=VERDE).mean()))}
    # sin repetir los de OpenStreetMap: se quita la copa que está a menos de 5 m
    rep=np.zeros(len(h),bool)
    for a,b in zip(c,f):rep|=(np.abs(C-a)<5/PX)&(np.abs(F-b)<5/PX)
    u_=ok&iu&~rep
    # valle: árboles altos. En hilera o aislados, uno cada 12 m; dentro de un bosque, uno cada 28 m. Junto a las casas, desde 7 m
    G=np.array(o[:AL//4*4,:AN//4*4]);G[G==255]=0;t=(G.reshape(AL//4,4,AN//4,4).max((1,3))>=10).astype('f4');I=np.pad(t,((9,8),(9,8))).cumsum(0).cumsum(1);H_,W_=t.shape;cub=((I[17:,17:]-I[:-17,17:]-I[17:,:-17]+I[:-17,:-17])/289)[:H_,:W_]
    e4=ed[:AL//4*4,:AN//4*4].reshape(AL//4,4,AN//4,4).any((1,3)).astype('f4');cas=maxi(e4,8)>0;f4,c4=np.minimum(F//4,H_-1),np.minimum(C//4,W_-1);cv,cc=cub[f4,c4],cas[f4,c4]
    def ralea(k,m):
        i=np.nonzero(k)[0];i=i[np.argsort(-h[i],kind='stable')];_,p=np.unique((F[i]//m).astype('i8')*100000+C[i]//m,return_index=True);z=np.zeros(len(h),bool);z[i[p]]=1;return z
    base=ok&~iu&~rep;hil=ralea(base&(h>=12)&(cv<.35),12);bos=ralea(base&(h>=12)&(cv>=.35),28);cer=ralea(base&(h>=7)&(h<12)&cc&(cv<.35),12);v_=hil|bos|cer
    print('ciudad',u_.sum(),'| valle: hileras y aislados',hil.sum(),'bosque',bos.sum(),'junto a casas',cer.sum());print(ctl,'sobre edificio',int((sobre&iu).sum()),'sin verdor',int((iu&~sobre&(v<VERDE)).sum()),'repetidos',int(rep.sum()))
    def cod(k):
        i=np.nonzero(k)[0];i=i[np.lexsort((C[i],F[i]//1000,C[i]//1000))];a=np.zeros(len(i),dtype=[('u','<u2'),('v','<u2'),('h','u1'),('r','u1')]);a['u']=np.rint((lo[i]-W)/(E-W)*65535);a['v']=np.rint((N-la[i])/(N-S)*65535);a['h']=np.minimum(h[i]*5,255);a['r']=np.rint(r[i]*25);return base64.b64encode(a.tobytes()).decode()
    # cobertura de copas por polígono: puntos de 3 m o más, con verdor y fuera de los edificios
    def copa(ps,borde=0):
        a=np.concatenate([np.array(p)[:,:2] for p in ps]);c,f=cf(a[:,0],a[:,1]);x0,y0,x1,y1=int(c.min())-1-borde,int(f.min())-1-borde,int(c.max())+2+borde,int(f.max())+2+borde
        if x0<0 or y0<0 or x1>AN or y1>AL:return None
        m=rast(ps,(x0,y0,x1-x0,y1-y0));m=maxi(m.astype('u1'),borde)>0 if borde else m;z=np.array(o[y0:y1,x0:x1]);y,x=np.nonzero(m&(z>=ALTO)&(z<255)&~ed[y0:y1,x0:x1]);n=int(m.sum())
        return (round(100*float((verdor(*ll(x+x0,y+y0))>=VERDE).sum())/n,1) if len(x) else 0.,round(n*PX*PX)) if n>20 else None
    mz={}
    for f in gj(P+'censo2024-manzanas.json'):
        if f['properties']['t'] in 'ma':
            k=copa(ext(f['geometry']),8) # con 8 m alrededor, para incluir la vereda
            if k:mz[f['properties']['id']]=k
    pz=[]
    for f in gj(M3+'nuevas/instituciones/areas_verdes.geojson'):pz.append(copa(ext(f['geometry'])))
    ci={n:copa(ext(f['geometry'])) for n,f in((f['properties']['NOM'][17:],f) for f in gj(M3+'limite_urbano_minvu.geojson'))}
    print('manzanas',len(mz),'plazas',len(pz),'ciudades',ci)
    json.dump({'fuente':'Detección automática propia (31-12-2026) con altura de copas v2 de Meta y World Resources Institute (CC BY 4.0; imagen de octubre y noviembre de 2019) y verdor de Sentinel-2 del 16-02-2026 (contiene datos modificados de Copernicus Sentinel 2026). Descarta copas sobre edificios de Google Open Buildings (CC BY 4.0). «manzanas», «plazas» y «ciudades»: [% cubierto por copas de 3 m o más, m²]; las manzanas incluyen 8 m alrededor, por los árboles de la vereda.',
     'control':ctl,'n':[int(u_.sum()),int(v_.sum())],'por_ciudad':{n:int((u_&k[F,C]).sum()) for n,k in UR.items()},'sin_verdor':int((iu&~sobre&(v<VERDE)).sum()),'formato':'por árbol: u y v en uint16 sobre el marco de la maqueta, alto en 1/5 m, radio de copa en 1/25 m','U':cod(u_),'V':cod(v_),'manzanas':mz,'plazas':pz,'ciudades':ci},open(M3+'arbolado.json','w'),ensure_ascii=False,separators=(',',':'))
    print('KB',os.path.getsize(M3+'arbolado.json')//1024)
