import sys,json,time,os
sys.path.insert(0,os.path.dirname(__file__))
from cdp import Nav
port=int(sys.argv[1]);W=int(sys.argv[2]);out=sys.argv[3];os.makedirs(out,exist_ok=True)
U='http://localhost:3031/07_Maqueta_3D/maqueta_3d_rengo.html'
n=Nav(port);p=n.pag();p.tam(W,900 if W>700 else 844,W<700)
p.ir(U+'#mapa=historico',9)
R=[]
def ok(t,x,e=None):
    R.append((t,x,e));print('ok ' if (x==e if e is not None else x) else 'MAL',t,x,e if e is not None else '',flush=True)
def js(e):return p.js(e)
def h():return json.loads(js('JSON.stringify(__maq.hist())'))
def go(o):
    js('__maq.abreH('+json.dumps(o)+')');time.sleep(.5);return h()
def ne(q):return [len(x['ids']) for x in q['Q']]
try:
    ok('Todo hasta 2025',ne(h()),[952])
    p.foto(out+f'/{W}-inicio.png')
    ok('Rosario',ne(go({'lugar':'loc-rosario'})),[118]);time.sleep(2);p.foto(out+f'/{W}-rosario.png')
    ok('Rosario SECPLAN',ne(go({'lugar':'loc-rosario','dir':'SECPLAN','tab':'rev'})),[49]);p.foto(out+f'/{W}-revisar.png')
    ok('Rosario eje 1',ne(go({'lugar':'loc-rosario','eje':'1'})),[50])
    ok('Rosario exclusivos',ne(go({'lugar':'loc-rosario','alcance':'1'})),[110])
    ok('Rosario compartidos',ne(go({'lugar':'loc-rosario','alcance':'2'})),[8])
    ok('Rengo',ne(go({'lugar':'loc-rengo'})),[573]);ok('Esmeralda',ne(go({'lugar':'loc-esmeralda'})),[47])
    ok('Popeta',ne(go({'lugar':'loc-popeta'})),[23]);ok('Apalta',ne(go({'lugar':'loc-apalta'})),[17])
    ok('2007',ne(go({'modo':'anio','anio':'2007'})),[99]);ok('2025',ne(go({'modo':'anio','anio':'2025'})),[107])
    q=go({'modo':'anio','anio':'2012'});ok('2012 cero',ne(q),[0]);ok('2012 texto',js("document.getElementById('hco').textContent").startswith('Sin cuenta disponible'));ok('2012 leyenda s/d',js("document.querySelector('#h-ley b').textContent"),'s/d')
    ok('Selección vacía',ne(go({'ids':'','total':'0','de':''})),[0]);ok('Sin puntos',h()['puntos'],0)
    q=go({'lugar':'loc-rosario','q':'zzzz','tab':'rev'});ok('Sin resultados',ne(q),[0]);ok('Texto sin resultados','Sin resultados con estos filtros' in js("document.getElementById('hco').textContent"))
    a=ne(go({'q':'educación','tab':'rev'}));b=ne(go({'q':'EDUCACION','tab':'rev'}));ok('Búsqueda sin tildes',a==b and a[0]>0,True);print(a)
    q=go({'tab':'cmp','comparar':'loc','a':'loc-rosario','b':'loc-esmeralda'});c=js('__maq.conjH()');A,B=set(q['Q'][0]['ids']),set(q['Q'][1]['ids']);ok('Dos localidades',ne(q),[118,47]);ok('Conjuntos',c,[len(A&B),len(A-B),len(B-A)]);print('unión',len(A|B));time.sleep(2);p.foto(out+f'/{W}-dosloc.png')
    q=go({'tab':'cmp','comparar':'anio','a':'2016','b':'2025','lugar':'loc-rosario'});ok('Dos años',len(q['Q']),2);print(ne(q),js('__maq.conjH()'));time.sleep(2);p.foto(out+f'/{W}-dosanios.png')
    q=go({'tab':'cmp','comparar':'anio','a':'2012','b':'2025'});ok('Año sin cuenta no se compara','No se puede comparar' in js("document.getElementById('hco').textContent"));
    u=go({'tab':'rev','lugar':'loc-rosario','dir':'SECPLAN','modo':'entre','desde':'2015','anio':'2020','q':'sede'});ur=u['url'];js("location.hash='#mapa=calor'") ;time.sleep(.5)
    js("location.hash="+json.dumps(ur));time.sleep(1);v=h();ok('Enlace recupera la consulta',(v['Q'][0]['ids'],v['anio'],v['url'])==(u['Q'][0]['ids'],u['anio'],ur),True);print(ur,ne(v))
    go({'lugar':'loc-rosario','tab':'fue'});p.foto(out+f'/{W}-fuentes.png')
    go({'lugar':'loc-rosario','tab':'rev'});js("document.querySelector('#h-cu .hpr').click()");time.sleep(2.5);p.foto(out+f'/{W}-ficha.png')
    print(js("document.getElementById('fic').innerText")[:1500])
    js("location.hash='#mapa=historico&estado=5'");time.sleep(1);ok('Por verificar',ne(h())[0]>0);print(ne(h()))
    ok('Sin desborde',js('document.documentElement.scrollWidth<=innerWidth'));ok('Sin errores',p.err,[])
finally:n.fin()
print(sum(1 for t,x,e in R if (x==e if e is not None else x)),'de',len(R))
