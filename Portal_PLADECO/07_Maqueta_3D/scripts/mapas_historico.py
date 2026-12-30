"""Mapa «Evolución histórica de Rengo»: proyectos de las cuentas públicas por lugar, año y estado informado.
Lee ../../inteligencia/historico/{base,proyectos}.json (los crea Historico_Gestion_Rengo/12_Scripts/exportar_portal.py).
Las cuentas no informan coordenadas: el punto es el del recinto con ubicación oficial o el centro de la localidad."""
import json,math,os,collections
A=os.path.dirname(os.path.abspath(__file__))+'/../..'
CL=[('#5946A8','Terminado',{'Terminado'}),('#147A45','En ejecución',{'En ejecución'}),('#2F74B0','Con recursos o en trámite',{'Financiado','Aprobado','En licitación'}),('#C2571A','En formulación o postulado',{'Formulado','Postulado'}),('#7B8794','Sin estado indicado',{'Estado no indicado'})]
def mapas(h):
    R=lambda n:json.load(open(f'{A}/inteligencia/historico/{n}.json',encoding='utf-8'))
    B,P=R('base'),R('proyectos')
    js=open(f'{A}/nucleo/territorios.js',encoding='utf-8').read();T={q['id']:q for q in json.JSONDecoder().raw_decode(js,js.index('window.TERRITORIOS=')+19)[0]['loc']}
    G=collections.defaultdict(dict);años=collections.Counter()
    for p in P:
        lug=[('r',p[15])] if p[15]>=0 else [('l',x[0]) for x in p[14] if x[0].startswith('loc')]
        if not lug:continue
        ult={}
        for e in p[13]:ult[e[0]]=e[1]
        for a,e in ult.items():
            c=next(i for i,q in enumerate(CL) if e in q[2]);años[a]+=1
            for l in lug:G[l,a,c][p[0]]=p[1]
    o=[]
    for (l,a,c),ps in sorted(G.items(),key=lambda x:(x[0][1],str(x[0][0]),x[0][2])):
        if l[0]=='r':n,la,lo,_,f=B['rec'][l[1]];d='Ubicación oficial del recinto, no de la obra. '
        else:t=T[l[1]];n,la,lo=t['n'],t['y'],t['x'];d='Punto aproximado: centro de la localidad. '
        # los estados de un mismo lugar se separan unos metros para que se puedan tocar
        g=math.radians(90+72*c);la+=math.sin(g)*.0011;lo+=math.cos(g)*.0013
        nm=list(ps.values());k=len(nm)
        o.append([c,round(h['u'](lo),6),round(h['v'](la),6),a,f'{n}: {k} '+('proyecto' if k==1 else 'proyectos'),'',f'{CL[c][1]}, según la cuenta pública de {a}. '+'; '.join(nm[:3])+(f' y {k-3} más' if k>3 else '')+'. '+d,k])
    return [dict(k='historico',t='Evolución histórica de Rengo',d='Proyectos que nombró cada cuenta pública, por lugar y según el estado que informó ese año. Mueve el año o apaga un estado en la leyenda.',
      n='Es lo que informó cada cuenta, no lo construido ni el estado de hoy. Un proyecto se cuenta en cada año que se nombra. Si nombra dos lugares, aparece en ambos. Las cuentas no dan coordenadas: el punto es el de la escuela o el centro de salud, o el centro de la localidad. Solo aparecen los proyectos con lugar identificado. No se encontró la cuenta de 2012.',
      f='Cuentas públicas de la Municipalidad de Rengo, 2010-2025. Ubicación de recintos: Ministerio de Educación y Ministerio de Salud. Localidades: Censo 2024, INE.',u='https://osvaldomanan.github.io/PLADECO-Rengo-2025-2035/Portal_PLADECO/#historico-gestion/atlas',
      l=[[c[0],c[1],''] for c in CL],v='valle',p3=[q for q in o if q[3]>=2010],tg=1,s={'a':2010,'b':2025,'m':'uno','d':2025,'sin':1},b=[[a,años[a]] for a in range(2010,2026) if años[a]],bu='proyectos con lugar identificado, nombrados cada año')]
