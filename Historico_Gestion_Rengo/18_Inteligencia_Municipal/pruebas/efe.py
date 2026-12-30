# matriz de efecto real: ¿cada filtro cambia el contenido de cada vista? uso: efe.py parte de PUERTO
from desc import *
import json
k,n0,PT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);n=Nav(PT);p=n.pag();p.tam(1280,900);U='http://127.0.0.1:3031/index.html'
p.ir(U+'#historico-gestion/panorama/lugar=-',5)
V='tablero equidad proyectos atlas datos tiempo anio direccion eje finanzas biblioteca buscar/vereda informe graficos programas continuidad calor control flujos redes descargas comparar brechas/1 panorama localidad/loc-esmeralda tema cobertura calidad versiones convenios comunas planifica presentar pares investigar laboratorio unidades historias'.split()
V=[v for i,v in enumerate(V) if i%n0==k]
if len(sys.argv)>4:V=sys.argv[4].split()
FI=[('desde','2015'),('hasta','2015'),('lugar','loc-rosario'),('dir','DIDECO'),('eje','4'),('tema',None),('estado','Terminado'),('tipo','2'),('fondo','1'),('cob','exc'),('alc','conf'),('pend','1'),('doc','Resumen'),('cal','A'),('catp','3'),('enlace','no'),('q','escuela')]
p.js("""window.__go=async h=>{location.hash=h;let a='',q=0;for(let i=0;i<60;i++){await new Promise(r=>setTimeout(r,55));const z=document.querySelector('#historico-gestion .hg-z');if(!z||z.querySelector('.it-carga'))continue;const c=z.cloneNode(true);c.querySelectorAll('style,option,.cd-n,[data-nf]').forEach(e=>e.remove());const t=c.textContent.replace(/\\s+/g,' ');if(t===a&&t){if(++q>3)break;}else{q=0;a=t;}}return a};void 0""")
T0=p.js("Object.keys(window.Intel.hg.T)[0]")
for v in V:
    b='#historico-gestion/'+v;p.js("window.__b=await __go('%s/lugar=-');void 0"%b);r=[]
    for f,x in FI:
        if p.js("(await __go('%s/%s%s='+encodeURIComponent('%s')))!==window.__b"%(b,'' if f=='lugar' else 'lugar=-&',f,x or T0)):r.append(f)
    d=p.js("window.Intel.hg.efecto?JSON.stringify('%s'.split(' ').map(k=>[k,window.Intel.hg.efecto('%s',k).e])):null"%(' '.join(f for f,_ in FI),v.split('/')[0]))
    mal=[] if not d else [(k,e) for k,e in json.loads(d) if (e>0)!=(k in r)]
    print(v,r,'MAL' if mal else '',mal or '',flush=True)
print('ERR',p.err);n.fin()
