"""Mapa «Evolución histórica de Rengo»: proyectos de las cuentas públicas por lugar, año y estado informado.
Las reglas de cruce están en Historico_Gestion_Rengo/12_Scripts/cruce_territorial.py; aquí solo se ordenan para la maqueta.
Las cuentas no informan coordenadas: el punto es un recinto, una calle, un sector o el centro de la localidad.
Los proyectos de cámaras y alarmas no se ubican."""
import collections,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../../../Historico_Gestion_Rengo/12_Scripts')
import cruce_territorial as K
COL=['#5946A8','#147A45','#2F74B0','#C2571A','#7B8794','#9B2C5E']
NOE={1:'Social y salud',2:'Económico',3:'Educación',4:'Urbano y medio ambiente',5:'Seguridad',6:'Gestión municipal'}
def mapas(h):
    c=K.construye();d,LO,UV,Y=c['d'],c['LO'],c['UV'],c['Y'];B=d['base'];mal=[r[0] for r in K.pruebas(c) if not r[3]]
    if mal:print('REVISAR el cruce:',mal,file=sys.stderr)
    L,I,G,GI,EST=[],{},[],{},list(K.CLA);D=[q['k'] for q in B['dirs']];OB=[o[0] for o in B['obj']]
    def punto(n,la,lo,k):
        q=(round(la,5),round(lo,5),k)
        if q not in I:I[q]=len(L);L.append([n.strip('«»'),round(h['u'](lo),6),round(h['v'](la),6),k])
        return I[q]
    cen={t:punto(q['n'],q['y'],q['x'],7) for t,q in LO.items()};R=[];años=collections.Counter()
    CV=collections.defaultdict(list);dn={q['id']:i for i,q in enumerate(B['docs'])}
    for x in c['T']['convenios_por_verificar'][1]:
        if x[7][:4]=='Cand':CV[x[0]].append([x[4],dn[x[9]],x[11]])
    for y in Y:
        if not y['lo']:continue
        p=y['p'];q=y['pun'][0];g=(q[4],q[5],q[6],q[7],q[8])
        if g not in GI:GI[g]=len(G);G.append(list(g))
        for a in {e[0] for e in y['ms']}:años[a]+=1
        R.append([p[0],p[1],y['cat'],D.index(p[9]) if p[9] in D else -1,p[17],int(p[10] or 0),[punto(x[2],x[0],x[1],x[3]) for x in y['pun']],[[e[0],EST.index(e[1]),e[3],e[4]] for e in sorted(y['ms'],key=lambda e:e[0])],y['lo'],p[20],OB.index(p[19]) if p[19] in OB else -1,y['uv'],GI[g],''.join(y['ba'][t] for t in y['lo']),p[2]]+([CV[p[0]]] if p[0] in CV else []))
    ho=lambda t,n,i:[r for r in c['T'][t][1] if r[0]==n]
    did={q['id']:i for i,q in enumerate(B['docs'])}
    loc={}
    for t,q in LO.items():
        pg={}
        for r in ho('programas',t,0):pg.setdefault(r[1],[r[1],r[2],r[4] or 0,[]])[3]+=[[r[6],did[r[7]],r[9]]] if r[7] else []
        loc[t]=[q['n'],q['a'],q['p'],q.get('uv') or [],cen[t],c['ho'][t],list(pg.values()),[[r[2],r[3],did[r[4]],r[6]] for r in ho('hitos',t,0)],[x for x in q.get('alt') or []]]
    fu=collections.Counter(y['alc'] for y in Y if not y['lo'])
    dc=[[q['id'],q['a'],q['t'],q['u'] or ''] for q in B['docs']];con=sorted({q['a'] for q in B['docs']})
    print('Evolución histórica:',len(R),'proyectos en',len(L),'puntos;',len(G),'formas de ubicarlos',file=sys.stderr)
    return [dict(k='historico',t='Transformación histórica de Rengo',d='Proyectos que nombran las cuentas públicas, por lugar, año y estado.',
      n='Las figuras son símbolos, no edificios. Muestran lo que informó cada cuenta, no lo construido ni el estado de hoy. Las cuentas no traen coordenadas de las obras.',
      f='Cuentas públicas de la Municipalidad de Rengo, 2007 a 2025. Ubicación de recintos y sectores: Ministerio de Educación, Ministerio de Salud, JUNJI, Integra, MINVU, SUBDERE y OpenStreetMap (ODbL). Localidades: Censo 2024, INE.',u='https://municipalidadrengo.cl/municipalidad/cuenta-publica',
      l=[[a,b,''] for a,b in zip(COL,K.CLASE)],v='valle',s={'a':2007,'b':2025,'m':'hasta','d':2025,'sin':1,'p':con},
      hp=dict(p=L,c=K.CAT,d=[q['n'] for q in B['dirs']],dk=D,f=B['fon'],e=[[k,v] for k,v in NOE.items()],o=[[o[0],o[2]] for o in B['obj']],n=K.NIV,est=EST,cl=[K.CLA[e] for e in EST],docs=dc,loc=loc,uv={k:[q['c']+', '+q['n'],round(h['u'](q['x']),6),round(h['v'](q['y']),6)] for k,q in UV.items()},g=G,b=K.BASE,r=R,tot=len(Y),fu=[fu[2],fu[3],fu[4]],corte=d['ubicacion']['fecha']))]
