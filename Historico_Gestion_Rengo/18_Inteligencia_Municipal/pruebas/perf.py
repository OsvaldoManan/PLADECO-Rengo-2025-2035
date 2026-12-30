from desc import *
import json
n=Nav(9752);U=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:3031/index.html'
for nom,W,m,cpu,red in(('escritorio',1440,False,1,None),('telefono',390,True,4,(1.6e6/8,150))):
    p=n.pag();p.tam(W,900,m);p.c('Network.enable');p.c('Network.setCacheDisabled',cacheDisabled=True);p.c('Emulation.setCPUThrottlingRate',rate=cpu)
    p.c('Page.addScriptToEvaluateOnNewDocument',source="window.__l={};new PerformanceObserver(l=>l.getEntries().forEach(e=>__l.lcp=Math.round(e.startTime))).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(!e.hadRecentInput)__l.cls=(__l.cls||0)+e.value})).observe({type:'layout-shift',buffered:true});new PerformanceObserver(l=>l.getEntries().forEach(e=>__l.tbt=(__l.tbt||0)+Math.max(0,e.duration-50))).observe({type:'longtask',buffered:true})")
    if red:p.c('Network.emulateNetworkConditions',offline=False,latency=red[1],downloadThroughput=red[0],uploadThroughput=red[0]/2)
    p.ir(U+'#historico-gestion',0);t=time.time()
    while time.time()-t<40 and not p.js("!!document.querySelector('#historico-gestion .hg-z h3,#historico-gestion .hg-z h4')"):time.sleep(.1)
    listo=time.time()-t;time.sleep(4);h=p.js("performance.getEntriesByType('resource').filter(e=>/inteligencia/.test(e.name)).map(e=>[e.name.split('/').pop().split('?')[0],Math.round((e.transferSize||e.encodedBodySize)/1024)])");print(nom,'portada lista s',round(listo,1),p.js("__l"),'KB del observatorio',sum(x[1] for x in h),h)
    for v in('proyectos','anio/2019','buscar/Rosario','atlas','graficos'):
        p.js("void(window.__t=performance.now(),location.hash='#historico-gestion/%s')"%v);t=time.time()
        while time.time()-t<30 and (p.js("!document.querySelector('#historico-gestion .hg-z')||!document.querySelector('#historico-gestion .hg-z').innerText.trim()||/Cargando|Buscando/.test(document.querySelector('#historico-gestion .hg-z').innerText)")):time.sleep(.08)
        print('  ',v,round(time.time()-t,2),'s')
    p.c('Network.emulateNetworkConditions',offline=False,latency=0,downloadThroughput=-1,uploadThroughput=-1);p.c('Emulation.setCPUThrottlingRate',rate=1)
print(p.err);n.fin()
