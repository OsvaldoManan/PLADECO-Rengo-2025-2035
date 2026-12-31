"""«Dónde plantar primero»: sombra, calor y población cercana, por manzana y por plaza. Lo usa armar.py; el puntaje se calcula en plantar.js."""
import json,os
import numpy as np
from PIL import Image
P=os.path.dirname(os.path.abspath(__file__))+'/../';RADIO=300;TOPE_M,TOPE_P=10,15
def datos(ids=None,u=None,v=None):
    # nombre de la calle más cercana, hasta 60 m del centro o del borde de la plaza
    CA=[(e['tags']['name'],np.array([[g['lon'],g['lat']] for g in e['geometry']])) for e in json.load(open(P+'datos/calles_osm.json'))['elements'] if e.get('tags',{}).get('name') and len(e.get('geometry') or [])>1]
    gj=lambda n:json.load(open(P+n));A=gj('datos/arbolado.json');C=gj('../censo2024-manzanas.json');k=C['campos'];ip,i1,i6=(k.index(x) for x in('per','n013','n60'))
    m=gj('datos/nuevas/tiempo/calor_superficie_verano.json');t=np.asarray(Image.open(P+'datos/nuevas/tiempo/calor_superficie_verano.png').convert('L'))/4.
    KX,KY=111320*np.cos(np.radians(34.4)),110950
    def anillo(g):
        q=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'];return max((np.array(z[0])[:,:2] for z in q),key=len)
    def centro(r):
        a=r[:-1]-r[0];b=np.roll(a,-1,0);w=a[:,0]*b[:,1]-b[:,0]*a[:,1];s=w.sum();return r[0]+((a+b)*w[:,None]).sum(0)/(3*s) if abs(s)>1e-14 else r[:-1].mean(0)
    def calor(r):
        x=(r[:,0]-m['oeste'])/(m['este']-m['oeste'])*t.shape[1];y=(m['norte']-r[:,1])/(m['norte']-m['sur'])*t.shape[0];b=t[int(y.min()):int(y.max())+1,int(x.min()):int(x.max())+1];b=b[b>0];return round(float(b.mean()),1) if b.size else None
    # personas: todas las manzanas y sectores con dato del Censo; None es dato reservado y no cero
    B=[(f['properties'],anillo(f['geometry'])) for f in C['features']];U=[(centro(r),p['v']) for p,r in B if p.get('v') and p['v'][ip] and p['t']!='e'];cc=np.array([c for c,_ in U]);n=np.array([[w[ip],w[i1] or 0,w[i6] or 0] for _,w in U])
    def calle(r):
        me,no=60.,''
        for nom,g in CA:
            if g[:,0].min()>r[:,0].max()+.001 or g[:,0].max()<r[:,0].min()-.001 or g[:,1].min()>r[:,1].max()+.001 or g[:,1].max()<r[:,1].min()-.001:continue
            a,b=g[:-1]*[KX,KY],g[1:]*[KX,KY]
            for q in r*[KX,KY]:
                w=b-a;s=np.clip(((q-a)*w).sum(1)/np.maximum((w*w).sum(1),1e-9),0,1);d=np.hypot(*(a+w*s[:,None]-q).T).min()
                if d<me:me,no=d,nom
        return no
    def cerca(c):
        d=np.hypot((cc[:,0]-c[0])*KX,(cc[:,1]-c[1])*KY)<=RADIO;return [int(x) for x in n[d].sum(0)]
    M=[]
    for p,r in B:
        if p['id'] in A['manzanas'] and p.get('v') and (p['v'][ip] or 0)>=20 and (ids is None or p['id'] in ids):
            c=calor(r);q=cerca(centro(r))
            if c:M.append([ids.index(p['id']) if ids else p['id'],A['manzanas'][p['id']][0],c,q[1]+q[2],p['z']])
    from mapas_instituciones import nombre_plaza
    Q=[];Zc=[(centro(r),p['z']) for p,r in B if p['z']!='rural']
    for f,a in zip(gj('datos/nuevas/instituciones/areas_verdes.geojson')['features'],A['plazas']):
        r=anillo(f['geometry']);c=centro(r);s=calor(r)
        if a is None or not s:continue
        z=min(Zc,key=lambda q:np.hypot(*((q[0]-c)*[KX,KY])));q=cerca(c);Q.append([nombre_plaza(f['properties']),z[1],round(u(c[0]),6) if u else float(c[0]),round(v(c[1]),6) if v else float(c[1]),int(f['properties']['m2']),a[0],s,q[1]+q[2],calle(r)])
    # extremos de la escala: se recorta el 5 % más bajo y el 5 % más alto de las candidatas
    ext=lambda L,i,tope:[round(float(x),1) for j in(1,2) for x in np.percentile([q[i+j] for q in L if q[i]<tope],[5,95])]
    res=sum(1 for p,_ in B if p.get('v') and p['t']!='e' and p['v'][ip] and (p['v'][i1] is None or p['v'][i6] is None));print('  plantar: manzanas',len(M),'plazas',len(Q),'con edad reservada',res)
    return {'e':[ext(M,1,TOPE_M),ext(Q,5,TOPE_P)],'m':M,'p':Q,'r':RADIO,'t':[TOPE_M,TOPE_P]}
def mapa(d,num):
    """El mapa: el color y el texto de cada manzana los pone plantar.js según el criterio elegido."""
    L=[['#6B1D3A','Primera prioridad'],['#C2553B','Segunda prioridad'],['#EDBE8C','Siguientes'],['#BFD8B8',f'Ya tienen {TOPE_M} % o más bajo copas'],['#1E5E3A','Plaza para estudiar primero']]
    return dict(k='plantar',vd=1,t='Dónde plantar primero',d='Manzanas donde coinciden poca sombra, suelo caliente en verano y muchos niños y personas mayores cerca. Los números señalan las plazas para estudiar primero.',
        n=f"Propuesta de trabajo: los criterios todavía no están acordados con la Municipalidad. Sirve para elegir dónde estudiar primero, no para decidir sola una plantación. Las copas vienen de una imagen de 2019 y puede haber árboles nuevos. El calor es el del suelo a media mañana, no el del aire. La distancia es de {RADIO} m en línea recta. No incluye los sectores rurales.",
        f='Cálculo propio con altura de copas de Meta y World Resources Institute (CC BY 4.0), Sentinel-2 (contiene datos modificados de Copernicus Sentinel 2026), calor de Landsat 8 y 9, veranos de 2022, 2023, 2025 y 2026 (USGS y NASA, dominio público), INE, Censo 2024 (CC BY-SA 4.0), catastro de áreas verdes del Ministerio de Vivienda y Urbanismo y © OpenStreetMap contributors (ODbL).',u='https://registry.opendata.aws/dataforgood-fb-forests/',
        l=[q+['0'] for q in L],v='rengo',zc=[[2,q[0],''] for q in d['m']],pt=[[4,q[2],q[3],q[0],''] for q in d['p']])
