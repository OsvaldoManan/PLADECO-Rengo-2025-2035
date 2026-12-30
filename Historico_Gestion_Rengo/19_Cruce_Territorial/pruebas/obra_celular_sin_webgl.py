import sys,json,time,os
sys.path.insert(0,os.path.dirname(__file__))
from cdp import Nav
port=int(sys.argv[1]);out='../m1';U='http://localhost:3031/07_Maqueta_3D/maqueta_3d_rengo.html'
n=Nav(port)
try:
    p=n.pag();p.tam(1440,900,False);p.ir(U+'#mapa=historico&obra='+sys.argv[2],8);print('ficha',p.js("document.getElementById('ft').textContent"));p.foto(out+'/1440-obra.png')
    p.js("__maq.tabH('fue')");time.sleep(.6);p.js("document.querySelector('.htb').scrollIntoView()");p.foto(out+'/1440-fue.png')
    q=n.pag();q.tam(390,844,True);q.ir(U+'?a#mapa=historico&lugar=loc-rosario',8);q.js("document.getElementById('t3').click()");time.sleep(1.2);q.foto(out+'/390-panel.png')
    q.js("__maq.tabH('cmp')");time.sleep(1);q.foto(out+'/390-cmp.png');q.js("document.getElementById('hco').scrollIntoView()");time.sleep(.5);q.foto(out+'/390-cmp2.png')
    # sin WebGL
    w=n.pag();w.tam(390,844,True);w.c('Page.addScriptToEvaluateOnNewDocument',source="const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t){return /webgl/.test(t)?null:g.apply(this,arguments)};")
    w.ir(U+'?b#mapa=historico&lugar=loc-rosario',5);print('sin 3D',w.js("JSON.stringify([__maq.sin3d,__maq.elige().length,document.querySelector('.hgr').textContent,document.documentElement.scrollWidth])"),w.err);w.foto(out+'/390-singl.png')
    print(p.err,q.err)
finally:n.fin()
