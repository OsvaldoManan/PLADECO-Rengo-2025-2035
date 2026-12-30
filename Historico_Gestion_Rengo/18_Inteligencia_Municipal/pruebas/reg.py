from desc import *
k=int(sys.argv[1]);n=Nav(9780+k);p=n.pag();p.tam(1440,900,False);p.ir('http://127.0.0.1:3031/index.html',5)
L=p.js("[...document.querySelectorAll('#main-content section[id]')].filter(s=>s.parentElement.id==='main-content').map(s=>s.id)");M=L[k::4];b=[];t0=time.time();v=0
for i in M:
    if time.time()-t0>50:break
    p.js("void(location.hash='#%s')"%i);time.sleep(.75);x=p.js("(()=>{const s=document.getElementById('%s');return [s.getClientRects().length>0,s.offsetHeight,document.documentElement.scrollWidth-innerWidth]})()"%i);v+=1
    if not x[0] or x[2]>0:b.append((i,x))
print(len(L),'secciones; revisadas',v,'con reparo',b,'ERR',p.err[:5]);n.fin()
