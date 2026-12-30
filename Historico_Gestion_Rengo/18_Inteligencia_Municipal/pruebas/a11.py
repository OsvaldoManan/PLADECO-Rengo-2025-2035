"""a11.py PORT W i/n: revisión automática de accesibilidad de cada vista del observatorio"""
from desc import *
W=int(sys.argv[2]);i,m=map(int,sys.argv[3].split('/'));n=Nav(int(sys.argv[1]));p=n.pag();p.tam(W,900,W<700)
VS='panorama tablero calor continuidad crear redes flujos equidad control control/validacion control/parecidos evidencia descargas investigar informe historias/rosario comparar comparar/series localidad/loc-rosario localidad proyectos calidad biblioteca anio/2012 presentar pares convenios comunas planifica versiones laboratorio programa/86d622c1 programas atlas tema finanzas direccion/DIDECO eje/1 brechas tiempo faltantes cobertura metodo guardados datos graficos unidades buscar/vereda'.split()[i::m]
p.ir('http://127.0.0.1:3031/index.html#historico-gestion/panorama',4);T={}
JS=r"""(()=>{const c=document.querySelector('#historico-gestion .hg'),v=e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden',r=[];
const nom=e=>(e.getAttribute('aria-label')||(e.getAttribute('aria-labelledby')||'').split(' ').map(i=>(document.getElementById(i)||{}).textContent||'').join('')||(e.labels&&[...e.labels].map(l=>l.textContent).join(''))||(e.matches('input,select')?'':e.textContent)||e.title||'').trim()||[...e.querySelectorAll('img[alt]')].map(x=>x.alt).join('').trim();
[...c.querySelectorAll('a[href],button,input,select,textarea,summary')].filter(v).forEach(e=>{if(!nom(e))r.push('sin nombre: '+e.outerHTML.slice(0,90))});
const ids={};c.querySelectorAll('[id]').forEach(e=>{ids[e.id]=(ids[e.id]||0)+1});Object.entries(ids).filter(x=>x[1]>1).forEach(x=>r.push('id repetido: '+x[0]));
c.querySelectorAll('[aria-controls],[aria-labelledby],[aria-describedby]').forEach(e=>['aria-controls','aria-labelledby','aria-describedby'].forEach(a=>(e.getAttribute(a)||'').split(' ').filter(Boolean).forEach(i=>{if(!document.getElementById(i))r.push(a+' apunta a nada: '+i)})));
let h=0;[...c.querySelectorAll('h2,h3,h4,h5,h6')].filter(v).forEach(e=>{const l=+e.tagName[1];if(h&&l>h+1)r.push('salto de título h'+h+' a h'+l+': '+e.textContent.slice(0,40));h=l});
[...c.querySelectorAll('svg')].filter(v).forEach(e=>{if(!e.closest('[aria-hidden=true]')&&!e.closest('[role=img][aria-label]')&&!(e.getAttribute('aria-label')||e.querySelector('title')))r.push('svg sin descripción: '+(e.getAttribute('class')||'')+' en '+(e.parentElement.className||e.parentElement.tagName))});
c.querySelectorAll('img:not([alt])').forEach(e=>r.push('img sin alt '+e.src));[...c.querySelectorAll('table')].filter(v).forEach(e=>{if(!e.querySelector('th[scope]'))r.push('tabla sin encabezado')});
const L=s=>{const q=s.match(/[\d.]+/g).map(Number),f=x=>{x/=255;return x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4)};return [.2126*f(q[0])+.7152*f(q[1])+.0722*f(q[2]),q[3]==null?1:q[3]]};
const vis={};[...c.querySelectorAll('p,li,a,button,td,th,span,b,strong,em,label,dt,dd,h3,h4,h5,select,summary,u,legend,figcaption')].filter(v).forEach(e=>{if(![...e.childNodes].some(t=>t.nodeType===3&&t.textContent.trim())||e.closest('[disabled],svg,.leaflet-container,.maplibregl-map'))return;const s=getComputedStyle(e);let b=null;for(let q=e;q;q=q.parentElement){const g=getComputedStyle(q);if(g.backgroundImage!=='none')return;if(L(g.backgroundColor)[1]>.9){b=L(g.backgroundColor)[0];break}if(L(g.backgroundColor)[1]>0)return}if(b==null)b=1;const t=L(s.color)[0],k=(Math.max(t,b)+.05)/(Math.min(t,b)+.05),z=parseFloat(s.fontSize),gr=z>=24||z>=18.66&&+s.fontWeight>=700;if(k<(gr?3:4.5)){const n='contraste '+k.toFixed(2)+' '+e.tagName+'.'+e.className+' «'+e.textContent.trim().slice(0,24)+'»';if(!vis[e.className])vis[e.className]=1,r.push(n)}if(z<12)r.push('letra '+z+' '+e.textContent.slice(0,20))});
[...c.querySelectorAll('button,select,input:not([type=checkbox]):not([type=radio]):not([type=range])')].filter(v).forEach(e=>{const b=e.getBoundingClientRect();if(b.height<24||b.width<24)r.push('objetivo chico '+Math.round(b.width)+'x'+Math.round(b.height)+' '+(e.textContent||e.id).slice(0,24))});
return [...new Set(r)].slice(0,14)})()"""
for v in VS:
    p.js("void(location.hash='#historico-gestion/%s')"%v);time.sleep(.7)
    for _ in range(25):
        if not p.js("!!document.querySelector('#historico-gestion .it-carga')"):break
        time.sleep(.2)
    for x in p.js(JS):T.setdefault(x,[]).append(v)
for x,l in T.items():print(W,len(l),x,'|',' '.join(l[:3]))
print(W,'vistas',len(VS),'ERR',p.err[:4]);n.fin()
