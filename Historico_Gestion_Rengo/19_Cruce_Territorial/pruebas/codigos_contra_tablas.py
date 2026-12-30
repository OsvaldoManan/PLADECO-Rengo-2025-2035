# compara los códigos que elige la maqueta con los que salen de las tablas CSV, sin pasar por los totales
import sys,json,time,os,csv,collections
sys.path.insert(0,os.path.dirname(__file__))
from cdp import Nav
B=os.path.dirname(os.path.abspath(__file__))+'/../datos/'
R=lambda n:list(csv.DictReader(open(B+n+'.csv',encoding='utf-8-sig'),delimiter=';'))
L=collections.defaultdict(set)
for r in R('proyecto_localidad'):L[r['id_localidad']].add(r['id_proyecto'])
U=collections.defaultdict(set)
for r in R('proyecto_uv'):U[r['id_uv']].add(r['id_proyecto'])
T=set().union(*L.values());M=collections.defaultdict(set)
for r in R('menciones'):M[int(r['anio_dato'])].add(r['id_proyecto'])
SI={r['id_proyecto']:r['situacion'] for r in R('proyectos')};P={r['id_proyecto']:r for r in R('proyectos')}
n=Nav(int(sys.argv[1]))
try:
    p=n.pag();p.tam(1440,900,False);p.ir('http://localhost:3031/07_Maqueta_3D/maqueta_3d_rengo.html#mapa=historico',8)
    J=lambda o:json.loads(p.js("(function(){return JSON.stringify("+json.dumps(o)+".map(function(o){__maq.abreH(o);var h=__maq.hist();return h.Q.map(function(q){return [q.ids,q.t];});}));})()"))
    mal=0;tot=0
    def cmp(ops,esp,t):
        global mal,tot
        z=J(ops);b=[(o,len(set(a[0][0])^e)) for o,a,e in zip(ops,z,esp) if set(a[0][0])!=e or len(a[0][0])!=len(e) or sum(a[0][1])!=len(e)];tot+=len(ops);mal+=len(b);print(t,len(ops),'consultas, distintas:',len(b),b[:3],flush=True);return z
    t0=time.time()
    lo=sorted(k for k in L);cmp([dict(lugar=k) for k in lo],[L[k] for k in lo],'localidades')
    uv=sorted(U);cmp([dict(lugar=k) for k in uv],[U[k] for k in uv],'unidades vecinales')
    AN=range(2007,2026);cmp([dict(modo='anio',anio=str(a)) for a in AN],[M[a]&T for a in AN],'años')
    cmp([dict(anio=str(a)) for a in AN],[set().union(*[M[b] for b in M if b<=a])&T for a in AN],'hasta cada año')
    cmp([dict(modo='entre',desde=str(a),anio=str(a+3)) for a in range(2007,2023)],[set().union(*[M[b] for b in range(a,a+4)])&T for a in range(2007,2023)],'períodos')
    C=[(k,a) for k in ('loc-rosario','loc-rengo','loc-esmeralda','loc-popeta','loc-apalta') for a in AN];cmp([dict(lugar=k,modo='anio',anio=str(a)) for k,a in C],[L[k]&M[a] for k,a in C],'localidad y año')
    ns=['Terminado','En ejecución','Con recursos o en trámite','En formulación o postulado','Sin estado indicado','Estado por verificar'];cmp([dict(estado=str(i)) for i in range(6)],[{i for i in T if SI[i]==s} for s in ns],'situación')
    di=sorted({r['codigo_dir'] for r in P.values() if r['codigo_dir']});cmp([dict(dir=d) for d in di if any(P[i]['codigo_dir']==d for i in T)],[{i for i in T if P[i]['codigo_dir']==d} for d in di if any(P[i]['codigo_dir']==d for i in T)],'direcciones')
    print('dirección no válida o sin proyectos se trata aparte');print(tot-mal,'de',tot,round(time.time()-t0,1),'s',p.err)
    p.js("__maq.abreH({})");print('ms por cambio de filtro',p.js("(function(){var s=document.getElementById('h-loc'),t=[];['loc-rengo','loc-rosario','','loc-popeta',''].forEach(function(v){s=document.getElementById('h-loc');s.value=v;var a=performance.now();s.onchange();t.push(Math.round(performance.now()-a));});return t.join(',');})()"))
    print('capas',p.js("document.querySelectorAll('#a-map .mit').length"),p.js("__maq.mapas?__maq.mapas.length:''"))
finally:n.fin()
