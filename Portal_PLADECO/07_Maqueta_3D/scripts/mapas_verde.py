"""Mapas de arbolado: sombra por manzana y copas en plazas. Datos: ../datos/arbolado.json. Lo usa mapas.py."""
import json
def mapas(h):
    num,po,Z,V,NA=h['num'],h['po'],h['Z'],h['ids'],h['NA'];d=json.load(open(h['N_']+'../arbolado.json'));k=d['control'];o=[]
    f='Cálculo propio con altura de copas de Meta y World Resources Institute (CC BY 4.0) y verdor de Sentinel-2 (contiene datos modificados de Copernicus Sentinel 2026)'
    n=f"Lo estima un modelo con una imagen de noviembre de 2019; el verdor se confirmó en febrero de 2026. En la ciudad reconoce cerca de {round(k['acierto']/10)} de cada 10 árboles registrados en OpenStreetMap. No cuenta los de menos de 3 metros ni los plantados después."
    u='https://registry.opendata.aws/dataforgood-fb-forests/'
    def tramos(cor,nom,col,v):
        L=[[c,x,0] for c,x in zip(col,nom)]
        for x in v:L[sum(x>=q for q in cor)][2]+=1
        return [[a,b,num(c)] for a,b,c in L]
    # por manzana habitada, con una franja de 8 m para incluir los árboles de la vereda
    M=d['manzanas'];cor=[3,10,20];q=[(i,M[z][0]) for i,z in enumerate(V) if z in M]
    zc=[[sum(x>=c for c in cor),i,f'Las copas de árboles cubren cerca de {num(x)} % de la manzana y sus veredas.' if x>=1 else 'Se detectaron muy pocas copas de árboles en la manzana y sus veredas.'] for i,x in q]
    L=tramos(cor,['Menos de 3 %','3 a 10 %','10 a 20 %','20 % o más'],['#E3C48C','#B9CC7A','#5FA052','#1C5E34'],[x for _,x in q])
    o.append(dict(k='sombra_arboles',g=7,vd=1,t='Sombra de árboles por manzana',d=f'Qué parte de cada manzana queda bajo copas de árboles. En {L[0][2]} de {num(len(q))} manzanas habitadas es menos de 3 %. El número indica cuántas manzanas hay en cada tramo.',
        n=n+' Incluye huertos y patios. Ayuda a elegir dónde estudiar nuevas plantaciones; no reemplaza una visita.',f=f+'. Manzanas: INE, Censo 2024 (CC BY-SA 4.0).',u=u,l=L,v='rengo',zc=zc))
    # plazas del catastro
    F=json.load(open(h['N_']+'instituciones/areas_verdes.geojson'))['features'];c2=[5,15,30];G=[(dict(a,properties=dict(a['properties'],copa=b[0]))) for a,b in zip(F,d['plazas']) if b]
    L=tramos(c2,['Menos de 5 %','5 a 15 %','15 a 30 %','30 % o más'],['#D9A441','#B9CC7A','#5FA052','#1C5E34'],[a['properties']['copa'] for a in G])
    o.append(dict(k='arbolado_plazas',g=7,vd=1,t='Árboles en plazas y áreas verdes',d=f'Qué parte de cada plaza queda bajo copas de árboles. En {L[0][2]} de {num(len(G))} es menos de 5 %.',
        n=n+' El catastro de plazas se cargó en 2020 y no incluye sectores rurales.',f=f+'. Áreas verdes: Ministerio de Vivienda y Urbanismo, SEREMI, catastro cargado en 2020.',u=u,l=L,v='rengo',
        po=po(G,lambda p:sum(p['copa']>=c for c in c2),NA,lambda p:f"Mide {num(p['m2'])} m². "+(f"Las copas cubren cerca de {num(p['copa'])} %." if p['copa']>=1 else 'Se detectaron muy pocas copas de árboles.'),1)))
    print('  arbolado',[x[2] for x in o[0]['l']],[x[2] for x in o[1]['l']]);return o
