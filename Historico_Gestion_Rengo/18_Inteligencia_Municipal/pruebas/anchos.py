from desc import *
VS='panorama tablero calor continuidad crear redes flujos equidad control control/validacion evidencia descargas investigar informe/academico historias/rosario comparar/varios localidad/loc-rosario proyectos calidad biblioteca anio/2012 presentar pares convenios comunas planifica versiones laboratorio programa/86d622c1 atlas'.split()
n=Nav(int(sys.argv[1]));p=n.pag();U='http://127.0.0.1:3031/index.html'
for i,W in enumerate(map(int,sys.argv[2].split(','))):
    p.tam(W,800,True);p.ir(U+'#historico-gestion',3.5);R=[]
    for v in VS:
        p.js("void(location.hash='#historico-gestion/%s')"%v);time.sleep(.55)
        for _ in range(20):
            if not p.js("!!document.querySelector('#historico-gestion .it-carga')"):break
            time.sleep(.2)
        x=p.js("""(()=>{const c=document.querySelector('#historico-gestion .hg'),o=document.documentElement.scrollWidth-innerWidth,sc=e=>{for(let q=e.parentElement;q&&q!==c;q=q.parentElement){const s=getComputedStyle(q);if(/auto|scroll|hidden/.test(s.overflowX))return 1}return 0};
        const f=[...c.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>innerWidth+1&&!sc(e)}).length;
        const t=[...c.querySelectorAll('button,select,input:not([type=checkbox]):not([type=range]),a.it-b,a.it-b2')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height<24}).map(e=>(e.textContent||e.id).slice(0,18)+Math.round(e.getBoundingClientRect().height));
        const s=[...c.querySelectorAll('p,li,td,th,span,a,button,label')].filter(e=>e.childNodes.length&&[...e.childNodes].some(q=>q.nodeType===3&&q.data.trim())&&e.getClientRects().length&&parseFloat(getComputedStyle(e).fontSize)<12.5).map(e=>e.className+':'+e.textContent.slice(0,14)+getComputedStyle(e).fontSize);return [o,f,t.slice(0,4),s.slice(0,3)]})()""")
        if x[0]>0 or x[1] or x[2] or x[3]:R.append((v,x))
    print(W,'vistas',len(VS),'con reparos',R)
print('ERR',p.err);n.fin()
