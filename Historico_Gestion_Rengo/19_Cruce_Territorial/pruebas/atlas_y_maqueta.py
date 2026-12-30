import sys,json,time,os
sys.path.insert(0,os.path.dirname(__file__))
from cdp import Nav
port=int(sys.argv[1]);W=int(sys.argv[2]);out=sys.argv[3];U='http://localhost:3031/index.html'
n=Nav(port);p=n.pag();p.tam(W,900 if W>700 else 844,W<700);R=[]
def ok(t,x,e=None):
    R.append(x==e if e is not None else bool(x));print('ok ' if R[-1] else 'MAL',t,x,e if e is not None else '',flush=True)
js=p.js
def espera(e,s=25):
    for _ in range(s*4):
        try:
            if js(e):return True
        except Exception:pass
        time.sleep(.25)
    return False
FR="document.querySelector('.hg-3 iframe').contentWindow.__maq"
def h():return json.loads(js('JSON.stringify('+FR+'.hist())'))
try:
    p.ir(U+'#historico-gestion/atlas/lugar=loc-rosario&dir=SECPLAN',5)
    ok('atlas listo',espera("document.querySelector('[data-3d=\"1\"]')&&document.querySelector('.hg-res').textContent"))
    print(js("document.querySelector('.hg-res').textContent")[:120])
    js("document.querySelector('[data-3d=\"1\"]').click()");ok('maqueta lista',espera(FR+'&&'+FR+'.hist().Q.length'))
    time.sleep(2);q=h();ok('Rosario y SECPLAN en 3D',len(q['Q'][0]['ids']),49)
    js("location.hash='#historico-gestion/atlas/lugar=loc-rosario&eje=1'");time.sleep(1.5);ok('Eje 1',len(h()['Q'][0]['ids']),50)
    js("location.hash='#historico-gestion/atlas/lugar=-&q=zzzz'");time.sleep(1.5);ok('Selección vacía',len(h()['Q'][0]['ids']),0)
    js("location.hash='#historico-gestion/atlas/lugar=-&desde=2016&hasta=2016'");time.sleep(1.5);q=h();ok('Año 2016',(q['c'] if 'c' in q else q['Q'][0]['c']),[2016,2016]);n16=len(q['Q'][0]['ids']);print(n16)
    js(FR+".tabH('rev')");time.sleep(.5);p.foto(out+f'/{W}-atlas3d.png')
    js("document.querySelector('[data-3d=\"0\"]').click()");time.sleep(.5);js("document.querySelector('[data-3d=\"1\"]').click()");time.sleep(1);ok('2D y 3D conservan',[len(h()['Q'][0]['ids']),h()['E']['tab']],[n16,'rev'])
    js("location.hash='#historico-gestion/proyectos'");time.sleep(1.5);js("history.back()");ok('Al volver sigue en 3D',espera(FR+'&&'+FR+'.hist().Q.length'));time.sleep(1);q=h();ok('Con la misma consulta',[len(q['Q'][0]['ids']),q['E']['tab'],q['anio']],[n16,'rev',2016])
    js("document.querySelector('[data-nt3]').addEventListener('click',e=>e.preventDefault());document.querySelector('[data-nt3]').click()");u=js("document.querySelector('[data-nt3]').href");print(u[:200])
    a=n.pag();a.tam(W,900,W<700);a.ir(u,7);ok('Otra pestaña',len(json.loads(a.js('JSON.stringify(__maq.hist())'))['Q'][0]['ids']),n16)
    print(a.js("document.getElementById('h-pla').href"))
    a.ir(U.replace('index.html','07_Maqueta_3D/maqueta_3d_rengo.html')+'?x=1#mapa=historico&obra=2ea70a98',7);print(a.js("document.getElementById('ft').textContent"));a.foto(out+f'/{W}-obra.png')
    ok('Sin errores',p.err+a.err,[])
finally:n.fin()
print(sum(R),'de',len(R))
