"""latencia de interacción en laboratorio (Event Timing), teléfono simulado con procesador 4 veces más lento"""
from desc import *
n=Nav(9721);p=n.pag();p.tam(390,844,True);p.c('Emulation.setCPUThrottlingRate',rate=4)
p.c('Page.addScriptToEvaluateOnNewDocument',source="window.__e=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(e.interactionId)__e.push([e.name,Math.round(e.duration),(e.target&&(e.target.id||e.target.className||e.target.tagName)+'').slice(0,30)])})).observe({type:'event',durationThreshold:16,buffered:true})")
p.ir('http://127.0.0.1:3031/index.html#historico-gestion/panorama',7)
def toca(s,t=1.6):
    r=p.js("(()=>{const e=document.querySelector(%r);if(!e)return null;e.scrollIntoView({block:'center'});const b=e.getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2]})()"%s)
    if not r:print('no está',s);return
    for ty in('mousePressed','mouseReleased'):p.c('Input.dispatchMouseEvent',type=ty,x=r[0],y=r[1],button='left',clickCount=1)
    time.sleep(t);x=p.js("__e.splice(0)");print(s,max([q[1] for q in x],default='<16'),'ms')
H='#historico-gestion '
toca(H+'[data-pm]')
for v,q in(('localidad/loc-rosario',['[data-ls=py]']),('investigar',['[data-g="1"]']),('equidad',['.hg-z a.it-b2'])):
    p.js("void(location.hash='#historico-gestion/%s')"%v);time.sleep(2.5);p.js("__e.splice(0)")
    for s in q:toca(H+s)
n.fin()
