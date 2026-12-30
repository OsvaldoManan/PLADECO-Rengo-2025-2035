"""c15.py A|B|C|D PORT: quince casos de aceptación, con aprobado o fallo"""
from desc import *
import json,openpyxl,zipfile,csv
g=sys.argv[1];n=Nav(int(sys.argv[2]));p=n.pag();U='http://127.0.0.1:3031/index.html';H='#historico-gestion/';D='c15_'+g;os.makedirs(D,exist_ok=True);R=[]
Z="document.querySelector('#historico-gestion .hg-z')"
def ok(c,t,b,d=''):R.append([c,t,bool(b),str(d)[:260]]);print('OK ' if b else 'MAL',c,t,'' if b else str(d)[:400],flush=True)
def va(h,s=.9):
    p.js("void(location.hash=%r)"%(H+h));time.sleep(s)
    for _ in range(30):
        if not p.js("!!document.querySelector('#historico-gestion .it-carga')"):break
        time.sleep(.2)
tx=lambda q=Z:(p.js("(%s||{innerText:''}).innerText"%q) or '').replace('\n',' ')
cl=lambda s,t=.7:(p.js("(()=>{const e=document.querySelector(%r);if(!e)return 0;e.click();return 1})()"%s),time.sleep(t))[0]
def se(i,v,t=.6):p.js("(()=>{const e=document.getElementById(%r);e.value=%r;e.dispatchEvent(new Event('change',{bubbles:true}))})()"%(i,v));time.sleep(t)
def bajar():p.js("void([...document.querySelectorAll('#historico-gestion [data-fx=bajar]')].pop().click())");return saca(p,D,12)
def filas(f,h):return openpyxl.load_workbook(f)[h].max_row-1
def hojas(f):return openpyxl.load_workbook(f).sheetnames
p.tam(1440,900,False);p.ir(U+H+'panorama',4);p.js(HK)
if g=='A':
    va('proyectos/lugar=loc-rosario');t=tx();ok(1,'Rosario: 118 proyectos',re.search(r'\b118 proyectos',t),t[:300]) if (re:=__import__('re')) else 0
    ok(1,'110 exclusivos y 8 compartidos',re.search(r'\b110\b',t) and re.search(r'\b8\b también',t),t[:500]);a=bajar();ok(1,'exportación con 118 filas',a and filas(a[0],hojas(a[0])[0])==118,a and [(h,filas(a[0],h)) for h in hojas(a[0])])
    va('atlas/lugar=loc-rosario',2.5);ok(1,'mapa coherente',re.search(r'\b118\b',tx()),tx()[:400]);va('localidad/loc-rosario');ok(1,'ficha: 118 asociados',re.search(r'118 proyectos asociados a Rosario',tx()),tx()[:300])
    va('informe/lugar=loc-rosario',2);ok(1,'informe con 118',re.search(r'\b118\b',tx()),tx()[:500])
    va('proyectos/lugar=loc-rosario&pend=1');t=tx();f=tx("document.querySelector('#historico-gestion')");ok(2,'con exclusión: 73 proyectos',re.search(r'\b73 proyectos',t),t[:300]);ok(2,'la barra nombra el filtro',re.search(r'pendient',f),f[:300])
    va('proyectos/lugar=loc-rosario');ok(2,'al quitarlo vuelve a 118',re.search(r'\b118 proyectos',tx()),tx()[:200])
    va('programas/lugar=loc-rosario&eje=1');t=tx();ok(3,'Rosario y Eje 1: 16 programas',re.search(r'\b16 programas',t),t[:500])
    va('anio/2012');t=tx();ok(4,'2012 sin cuenta',re.search(r'no se encontr',t,re.I),t[:300]);ok(4,'cifras recuperadas con documento',re.search(r'página',t),t[:300])
    va('tablero');se('hgCv','inversion',1);ok(4,'2012 en trama en barras',p.js("document.querySelectorAll('#historico-gestion .cf-g rect[stroke-dasharray]').length")>0)
if g=='B':
    va('finanzas');t=tx();i=t.find('2014');ok(5,'aparece 2014',i>0);ok(5,'no hay porcentajes sobre base negativa',not re.search(r'(NaN|Infinity|undefined)',t) if (re:=__import__('re')) else 0)
    r=p.js("(()=>{const H=Intel.hg,k=Object.keys(H.S).find(k=>/super[aá]vit|d[eé]ficit/i.test(H.S[k].nom));return [k,H.S[k]&&H.S[k].v[2014],H.pct(-5,10),H.pct(10,-5)]})()");ok(5,'cambio de signo no calcula porcentaje',r[2] is None,r)
    va('datos/q=ayudas%20sociales&desde=2016&hasta=2025&dir=DIDECO',1.8);t=tx();ok(6,'consulta con resultados',re.search(r'\d+ (datos|registros)',t),t[:300]);c=cl('#historico-gestion .hg-z [data-ev]',1.8);e=tx("document.querySelector('dialog[open]')") or tx();ok(6,'evidencia con documento y página',c and re.search(r'página',e),e[:300])
    p.js("void(document.querySelectorAll('dialog[open]').forEach(d=>d.close()))");a=bajar();ok(6,'descarga',bool(a),a);va('comparar/series/DID_003',1.2);t=tx();ok(6,'valor nominal y sin inflación',re.search('2025',t) and re.search(r'inflaci|pesos de 2025',t),t[:400])
    va('redes/dl-3-fza/dir=DIDECO&lugar=loc-rosario',2);t=tx("document.querySelector('#historico-gestion')");ok(7,'dirección y localidad activas',re.search('Desarrollo Comunitario',t) and 'Rosario' in t,t[:300]);t=tx();ok(7,'explica el vínculo',re.search(r'(coordinaci|no prueba|misma|aparecen)',t),t[:300])
    for q in ('gml','lin','nod','mat','json'):
        cl('#historico-gestion [data-x=%s]'%q,.4);a=saca(p,D,8);ok(7,'descarga '+q,a and os.path.getsize(a[0])>100,a)
if g=='C':
    re=__import__('re');va('crear',1.5);t0=tx();p.js("(()=>{const e=document.getElementById('hgXa');if(e){e.value='2016';e.dispatchEvent(new Event('change',{bubbles:true}))}})()");time.sleep(.8);ok(8,'cambia al modificar el período',tx()!=t0)
    for q in ('xlsx','png'):
        cl('#historico-gestion [data-w=%s]'%q,.5);a=saca(p,D,10);ok(8,'exporta '+q,a and os.path.getsize(a[0])>2000,a)
    va('crear/lugar=loc-rosario',1.2);ok(8,'aplica o declara el territorio','Rosario' in tx("document.querySelector('#historico-gestion')"))
    va('tablero',1.2);cl('[data-t=edi]');o=p.js("[...document.querySelectorAll('.cf-g>li')].map(x=>x.dataset.id)");cl('.cf-g>li:nth-child(2) [data-mv="-1"]');q=p.js("[...document.querySelectorAll('.cf-g>li')].map(x=>x.dataset.id)");ok(9,'mover con botones',q[0]==o[1],[o[:3],q[:3]])
    p.js("""(()=>{const l=document.querySelectorAll('.cf-g>li'),d=new DataTransfer(),f=(e,t)=>e.dispatchEvent(new DragEvent(t,{bubbles:true,cancelable:true,dataTransfer:d}));f(l[0],'dragstart');f(l[2],'dragover');f(l[2],'drop');f(l[2],'dragend')})()""");time.sleep(.6);w=p.js("[...document.querySelectorAll('.cf-g>li')].map(x=>x.dataset.id)");ok(9,'arrastrar',w[2]==q[0],[q[:3],w[:3]])
    cl('.cf-g>li:nth-child(1) [data-mv="0"]');ok(9,'quitar',p.js("document.querySelectorAll('.cf-g>li').length")==len(o)-1);cl('[data-t=mas]');k=p.js("!!document.querySelector('dialog[open] fieldset')");p.js("(()=>{const c=[...document.querySelectorAll('dialog[open] input')].find(x=>x.value==='EDU_001');c.checked=true})()");cl('dialog[open] [data-ok]');ok(9,'elegir indicadores',k and 'EDU_001' in p.js("[...document.querySelectorAll('.cf-g>li')].map(x=>x.dataset.id)"));cl('[data-t=ori]');ok(9,'volver al original',p.js("[...document.querySelectorAll('.cf-g>li')].map(x=>x.dataset.id)")==o);cl('.it-fila [data-t=edi]')
    se('hgCv','salud');ok(9,'cambiar plantilla','salud' in p.js("location.hash"),p.js("[location.hash,[...document.querySelectorAll('#hgCv option')].map(x=>x.value)]"));cl('[data-t=png]');a=saca(p,D,10);ok(9,'imagen',a and os.path.getsize(a[0])>5000,a)
    b='#historico-gestion .cf-g [data-a=%s]';cl(b%'inf');cl(b%'ampliar');ok(9,'ampliar',p.js("!!document.querySelector('dialog.cf-am[open] svg')"));p.js("void(document.querySelector('dialog[open]').close())");cl(b%'ev',1.5);ok(9,'evidencia desde el tablero','página' in tx("document.querySelector('dialog[open]')"));p.js("void(document.querySelectorAll('dialog[open]').forEach(d=>d.close()))")
    va('informe',1.5);v=p.js("(()=>{const s=[...document.querySelectorAll('#historico-gestion .hg-z select')].find(s=>[...s.options].some(o=>o.value==='mio'));if(!s)return 0;s.value='mio';s.dispatchEvent(new Event('change',{bubbles:true}));return 1})()");time.sleep(1.5);cl('[data-i=ver]',2);h=p.js("(document.querySelector('.hg-vp div')||{shadowRoot:{textContent:''}}).shadowRoot.textContent")or'';ok(9,'Mi informe con lo elegido',v and len(h)>800,[v,h[:200]])
    va('presentar',1.2);r=cl('[data-ru]',2);ok(9,'presentación abre',p.js("!!document.querySelector('#prS')"));x=p.js("(document.querySelector('[data-p=\"1\"]').click(),document.querySelector('#prS').selectedIndex)");ok(9,'avanza de lámina',x==1,x)
if g=='D':
    re=__import__('re');va('biblioteca');t=tx();k=p.js("[Intel.hg.B.docs.length,Intel.hg.B.docs.filter(d=>d.u).length]");ok(10,'33 documentos, 26 con enlace',k==[33,26],k);ok(10,'sin enlace identificados',len(re.findall('Sin enlace público',t))==7,len(re.findall('Sin enlace público',t)))
    va('faltantes');ok(10,'inventario de faltantes',re.search('2012',tx()) and re.search('2008',tx()))
    va('proyectos/estado=Terminado&lugar=loc-rosario',1.2);t=tx();m=re.search(r'([\d.]+) proyectos',t);a=bajar();ok(11,'Excel coincide con la pantalla',a and filas(a[0],hojas(a[0])[0])==int(m[1].replace('.','')),[m and m[1],a and filas(a[0],hojas(a[0])[0])])
    w=openpyxl.load_workbook(a[0]);c=[x.value for x in next(w[w.sheetnames[0]].iter_rows())];ok(11,'columnas y tildes',any('Año' in str(x) or 'año' in str(x) for x in c),c)
    u=p.js("location.href");p2=n.pag();p2.tam(1440,900,False);p2.ir(u,5);time.sleep(1.5);b=(p2.js(Z+'.innerText') or '').replace('\n',' ');ok(12,'el enlace abre la misma consulta',b[:600]==t[:600],[t[:150],b[:150]])
    p.tam(1440,900,False);va('proyectos');p.js("document.querySelector('#historico-gestion [data-fab]').focus()");p.tecla('Enter','Enter',13,0,'\r');time.sleep(.5);ok(14,'Enter abre filtros',p.js("!document.querySelector('#hgFp').hidden"));p.tecla('Escape','Escape',27);time.sleep(.5);ok(14,'Escape cierra y devuelve el foco',p.js("document.querySelector('#hgFp').hidden&&document.activeElement.hasAttribute('data-fab')"),p.js("document.activeElement.outerHTML.slice(0,120)"))
    ok(14,'estados se anuncian',p.js("document.querySelectorAll('#historico-gestion [role=status],#historico-gestion [aria-live]').length")>0)
    p.js("void(Intel.hg.paleta?Intel.hg.paleta():0)")
ok(0,'sin errores de consola en grupo '+g,not p.err,p.err)
json.dump(R,open('c15_%s.json'%g,'w'),ensure_ascii=False,indent=0);print(sum(x[2] for x in R),'de',len(R));n.fin()
