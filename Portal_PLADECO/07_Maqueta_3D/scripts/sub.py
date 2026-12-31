"""Proyectos SUBDERE en la maqueta. Los datos y lugares vienen de sub_lugares.py (../subdere-*.js y json del portal); aquí se agrupan por punto para sub.js."""
import json,os,re
P=os.path.dirname(os.path.abspath(__file__))+'/../../'
ES=[('En creación','En creación'),('En evaluación técnica','En evaluación'),('Elegible','Elegible'),('Recursos asignados','Con recursos asignados'),('En ejecución','En ejecución'),('Cerrado','Cerrado'),('*','Dejado sin efecto'),('Registro 2009-2013','Registro 2009-2013, sin estado')]
PG=[('PMU','Mejoramiento Urbano (PMU)'),('PMB','Mejoramiento de Barrios (PMB)'),('PTRAC','Tenencia Responsable de Animales'),('FRC','Recuperación de Ciudades'),('PMB-IRA','PMB tradicional')]
CEN=[(.2125,.395,3.6,'Rengo'),(.2495,.226,2.6,'Rosario'),(.131,.17,3.2,'Esmeralda')]
U=lambda lo:round((lo+70.965)/.503,6);V=lambda la:round((-34.274-la)/.339,6)
D=lambda a,b:(((a[0]-b[0])*46.2)**2+((a[1]-b[1])*37.6)**2)**.5
def datos():
    t=open(P+'subdere-data.js',encoding='utf-8').read();d=json.JSONDecoder().raw_decode(t[t.index('{'):])[0];G=json.load(open(P+'subdere-geo.json',encoding='utf-8'));F=json.load(open(P+'subdere-fichas.json',encoding='utf-8'))
    g={q['id']:q for q in G['proyectos']};s={q['id']:q for q in G['sin_ubicacion']};L,C,IC,R=[],[],{},[];pk=[a for a,_ in PG];ek=[a for a,_ in ES]
    for p in d['proyectos']+d['registro']:
        f=F.get(str(p['id']),{});l=[]
        for q in g.get(p['id'],{}).get('puntos',[]):
            u,v=U(q['lon']),V(q['lat']);n=0 if q['prec']=='lugar' else 1 if q['prec'] in('calle','tramo','cruce') else 2;c=-1
            # el mismo lugar se escribe distinto según el proyecto: a menos de 25 m y con la misma certeza se juntan
            i=next((j for j,o in enumerate(L) if D((u,v),o[1:3])<.025 and o[4]==n),-1)
            if i<0:i=len(L);L.append([re.sub(r'(\. (El mapa|La Villa|Es un).*|, (tres|cuatro|dos|14|varios) (tramos|puntos))$','',q['ref']),u,v,next((j for j,(a,b,r,_) in enumerate(CEN) if D((u,v),(a,b))<r),3),n])
            if q.get('ln'):
                k=json.dumps(q['ln'])
                if k not in IC:IC[k]=len(C);C.append([[x for la,lo in w for x in(round(U(lo),5),round(V(la),5))] for w in q['ln']])
                c=IC[k]
            l.append([i,n,1 if q.get('of') else 0,c,q['ref']])
        # 0 código, 1 nombre, 2 año, 3 monto, 4 estado, 5 programa, 6 lugares [punto, certeza, coordenada oficial, trazado, texto], 7 motivo o nota, 8 tipo si va aparte, 9 fechas y dinero, 10 qué era, 11 estado literal
        R.append([p['cod'],p['nombre'],p['anio'],p['monto'] or 0,ek.index('*') if 'Sin Efecto' in p['detalle'].title() else ek.index(p['estado']),pk.index(p['programa']),l,g[p['id']].get('nota','') if l else s[p['id']]['motivo'],'' if l else s[p['id']]['tipo'],[f.get('ap',''),p['fterm'],f.get('ci',''),f.get('tr',0),f.get('bip','')],f.get('d',''),p['detalle']])
    # dos calles o sectores con el mismo punto medio se tapan: el segundo se corre un poco
    for j,p in enumerate(L):
        k=0
        while any(D(p[1:3],o[1:3])<.06 for o in L[:j]) and k<6:p[1]=round(p[1]+.0011,6);k+=1
    R.sort(key=lambda q:(-q[2],q[0]));print('SUBDERE',len(R),'proyectos en',len(L),'puntos y',len(C),'trazados')
    return dict(p=L,c=C,r=R,e=[b for _,b in ES],g=[b for _,b in PG],z=[q[3] for q in CEN]+['Otras localidades'],a=[min(q[2] for q in R),max(q[2] for q in R)])
def mapa(d):
    return dict(k='subdere',t='Proyectos SUBDERE',d='Proyectos de Rengo entre %d y %d, en el lugar que indica su ficha o su nombre.'%tuple(d['a']),
        n='«Cerrado» es el estado administrativo en la SUBDERE. «Transferido» es dinero entregado al municipio, no avance de obra. El registro 2009-2013 no dice en qué quedó cada proyecto. Los montos son de cada año, sin actualizar.',
        f='Portal Ciudadano de Inversión Local, SUBDERE en Línea, al 30-12-2026, y su banco de asignaciones 2009-2013. Lugares: coordenadas de las fichas, OpenStreetMap (ODbL), ministerios de Educación, Salud y Vivienda, JUNJI, Integra e INE.',
        u='https://inversionmunicipal.subdere.gov.cl/',
        l=[['#147A45','Recinto o plaza','0'],['#2F74B0','Calle o cruce','0'],['#C2571A','Villa, sector o localidad','0']],v='valle')
if __name__=='__main__':
    d=datos()
    for q in d['p']:print(q)
