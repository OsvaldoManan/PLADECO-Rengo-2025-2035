"""Mapas temáticos de la pestaña «Mapas». Lo usa armar.py: mapas(h) devuelve la lista D.MP.
Cada mapa: k clave, g grupo, t título, d qué muestra, n límites, f fuente, u enlace, l leyenda [color, nombre, valor], v vista,
po polígonos [clase, nombre, detalle, anillos], li líneas [clase, nombre, detalle, trazo], pt puntos [clase, u, v, nombre, detalle],
r ráster {p: PNG de clases, b: caja}, s línea de tiempo, b barras por año, x cifras sueltas."""
import json,os,io,base64
import numpy as np
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__));N_=A+'/../datos/nuevas/'
# temas y orden de los mapas: primero las personas, después la ciudad, el territorio y los cambios
TEMAS=[('Personas y hogares',['mayores','ninez','escolaridad','internet','agua_red','hacinamiento','mayores_calor']),
 ('Vivienda y barrios',['deficit','vivienda_social','barrios','unidades_vecinales','areas_verdes','arbolado_plazas','sombra_arboles','plantar']),
 ('Salud, educación y servicios',['salud','hospital','farmacias','jardines','agua_potable','reciclaje']),
 ('Caminos y transporte',['caminos','pavimento','transito','transporte','ciclovias','bencineras','siniestros']),
 ('Invierno, riesgos y obras',['puntos_criticos','aguas_lluvias','inundacion_2023','quemas','sismos','fallas','obras_mop','bip','subdere']),
 ('Agua y riego',['canales','bocatomas','estaciones','subcuencas','aguas','humedales','glaciares']),
 ('Naturaleza, suelo y clima',['cobertura','pendiente','biodiversidad','ecosistemas','calor','aire','otono','invierno','primavera']),
 ('Economía, energía y turismo',['atractivos','mineria','electrica','solares','ambiental']),
 ('Cómo ha cambiado',['historico','limite_urbano','crecimiento','edificios_nuevos','arboles','luces'])]
num=lambda x,d=0:f'{x:,.{d}f}'.replace(',','·').replace('.',',').replace('·','.')
def cap1(s): return s[:1].upper()+s[1:]
def mapas(h):
    u,v,enc,dentro,partes,toca=h['u'],h['v'],h['enc'],h['dentro'],h['partes'],h['toca'];o=[]
    gj=lambda p:json.load(open(N_+p+'.geojson'))['features']
    def po(fs,cl,no,de,t=12):
        r=[]
        for f in fs:
            c=cl(f['properties'])
            if c is None: continue
            a=[x for x in (enc(q,t) for q in partes(f['geometry']) if toca(q)) if x and len(x)>6]
            if a:r.append([c,no(f['properties']),de(f['properties'])]+a)
        return r
    def li(fs,cl,no,de,t=8,recorta=True):
        r=[]
        for f in fs:
            c=cl(f['properties'])
            if c is None: continue
            g=f['geometry'];ls=[g['coordinates']] if g['type']=='LineString' else g['coordinates'] if g['type']=='MultiLineString' else []
            for l in ls:
                t_=[]
                for w in list(l)+[None]:
                    if w and (not recorta or dentro(w[0],w[1])): t_.append(w[:2])
                    else:
                        if len(t_)>1:
                            e=enc(t_,t)
                            if e:r.append([c,no(f['properties']),de(f['properties']),e])
                        t_=[]
        return r
    def pt(fs,cl,no,de,solo=True):
        r=[]
        for f in fs:
            c=cl(f['properties'])
            if c is None: continue
            x,y=f['geometry']['coordinates'][:2]
            if solo and not dentro(x,y): continue
            r.append([c,round(u(x),6),round(v(y),6),no(f['properties']),de(f['properties'])])
        return r
    def ras(p,orden,ancho=None):
        """PNG de clases: valor i+1 = posición en «orden» (lista de listas de valores de origen); 0 = nada. Separados de 8 en 8 para resistir redondeos."""
        im=Image.open(N_+p+'.png');a=np.asarray(im if im.mode in('P','L','I;16','I') else im.convert('L'));m=json.load(open(N_+p+'.json'));q=np.zeros(a.shape,np.uint8)
        for i,vs in enumerate(orden):q[np.isin(a,vs)]=i+1
        W,E,S,N=m['oeste'],m['este'],m['sur'],m['norte']
        lo=W+(np.arange(a.shape[1])+.5)*(E-W)/a.shape[1];la=N-(np.arange(a.shape[0])+.5)*(N-S)/a.shape[0]
        q[~h['mascara'](lo,la)]=0
        if ancho and a.shape[1]>ancho:q=np.asarray(Image.fromarray(q).resize((ancho,round(a.shape[0]*ancho/a.shape[1])),Image.NEAREST))
        b=io.BytesIO();Image.fromarray(q*(8 if len(orden)<31 else 4)).save(b,'PNG',optimize=True)
        print('  ráster',p,q.shape,'KB',len(b.getvalue())//1024);return {'p':base64.b64encode(b.getvalue()).decode(),'b':[round(x,6) for x in(u(W),v(N),u(E),v(S))],'e':8 if len(orden)<31 else 4}
    def suma(**k):o.append(k)
    S=lambda s:lambda p:s
    NAC='Datos públicos servidos por '
    # ── agua y nieve
    f=gj('naturaleza/humedales');T=['vega andina','laguna','lago','río o estero','tranque','sin clasificar'];TL=[[ 'vega andina'],['laguna','lago'],['río o estero'],['tranque','sin clasificar']]
    en=[q for q in f]
    suma(k='humedales',g=1,t='Humedales',d='Vegas de altura, lagunas y orillas de ríos que guardan agua y vida silvestre. La fuente registra 146 en la comuna, con unas 444 hectáreas.',
      n='Estar en el inventario no significa tener protección legal como humedal urbano. Incluye algunos humedales artificiales.',f='Ministerio del Medio Ambiente, inventario de humedales, 2024. Servido por la Superintendencia del Medio Ambiente.',u='https://ide.sma.gob.cl',
      l=[['#3F9B5F','Vega andina'],['#1D6FD1','Laguna'],['#28A5B8','Río o estero'],['#7A6FB8','Tranque u otro']],v='cordillera',
      po=po(f,lambda p:next(i for i,z in enumerate(TL) if p['tipo'] in z),lambda p:p.get('nombre') or 'Humedal: '+p['tipo'],lambda p:cap1(p['tipo'])+f". Mide {num(p['ha'],2)} hectáreas.",4))
    f=[q for q in gj('naturaleza/glaciares') if q['properties']['comuna']=='Rengo'];kt=sum(q['properties']['km2'] for q in f)
    suma(k='glaciares',g=1,t='Glaciares',d=f'En la alta cordillera de Rengo hay {len(f)} glaciares pequeños. Suman {num(kt,2)} km² y están entre 2.694 y 3.664 metros de altura.',
      n='Son cuerpos muy pequeños, fotografiados entre 2016 y 2019. El inventario no mide cuánto han cambiado.',f='Dirección General de Aguas, Inventario Público de Glaciares 2022.',u='https://dga.mop.gob.cl',
      l=[['#4FB3E8','Glaciarete'],['#8A6FC0','Glaciar rocoso']],v='cordillera',po=po(f,lambda p:0 if p['tipo']=='glaciarete' else 1,lambda p:cap1(p['tipo']),lambda p:f"Mide {num(p['km2']*100,1)} hectáreas. Altura media: {num(p['alt_media'])} metros.",2),
      pt=[[0 if q['properties']['tipo']=='glaciarete' else 1,*[round(z,6) for z in (lambda c:(u(c[0]),v(c[1])))(np.array(partes(q['geometry'])[0])[:,:2].mean(0))],cap1(q['properties']['tipo']),f"Mide {num(q['properties']['km2']*100,1)} hectáreas. Altura media: {num(q['properties']['alt_media'])} metros."] for q in f],mudo=1)
    f=[q for q in gj('naturaleza/canales_riego') if q['properties']['km_comuna']>0];km=sum(q['properties']['km_comuna'] for q in f);OR=[['matriz o único','unificado'],['derivado'],['subderivado']]
    suma(k='canales',g=1,t='Canales de riego',d=f'La red que lleva el agua a los campos: {len(f)} canales y {num(km)} kilómetros dentro de la comuna.',
      n='El trazado es de referencia y puede estar corrido hasta unos 100 metros. No incluye acequias menores. Se omitieron nombres que parecen de personas.',f='Comisión Nacional de Riego, 2020. Servido por la Superintendencia del Medio Ambiente.',u='https://ide.sma.gob.cl',
      l=[['#0B4F9E','Canal matriz'],['#2F8FD8','Derivado'],['#7CC4E8','Subderivado']],v='valle',
      li=li(f,lambda p:next(i for i,z in enumerate(OR) if p['orden'] in z),lambda p:'Canal '+p['nombre'] if p.get('nombre') else 'Canal sin nombre en la fuente',lambda p:f"Toma agua de: {p.get('fuente_agua') or 'sin dato'}. Tiene {num(p['km_comuna'],1)} km dentro de la comuna.",12))
    f=gj('naturaleza/embalses')+[];e_=gj('naturaleza/estaciones_agua_clima')
    suma(k='estaciones',g=1,t='Embalses y estaciones de agua',d='Los dos embalses del catastro y las 21 estaciones que miden ríos, pozos, lluvia o clima en la comuna.',
      n='La vigencia de las estaciones es la del registro de 2022. Aquí no se muestran sus mediciones.',f='Dirección General de Aguas (red hidrométrica) y Dirección de Obras Hidráulicas, MOP.',u='https://ide.mop.gob.cl/',
      l=[['#0B4F9E','Embalse'],['#1E7B34','Estación vigente'],['#7A828F','Estación suspendida']],v='comuna',
      pt=pt([q for q in f if q['properties']['comuna']=='Rengo'],S(0),lambda p:'Embalse '+p['nombre'],lambda p:'Uso: '+p['uso']+'.',False)+pt([q for q in e_ if q['properties']['comuna']=='Rengo'],lambda p:1 if p['vigente'] else 2,lambda p:p['nombre'],lambda p:('Vigente' if p['vigente'] else 'Suspendida')+' según el registro de 2022'+(f". Mide desde {p['desde']}" if p.get('desde') else '')+'.',False))
    f=[q for q in gj('naturaleza/subcuencas') if q['properties']['pct_comuna']>=.5];f.sort(key=lambda q:-q['properties']['pct_comuna']);nm=[q['properties']['nombre'] for q in f]
    suma(k='subcuencas',g=1,t='Hacia dónde corre el agua',d='Cada color es una subcuenca: el territorio cuyas aguas bajan hacia un mismo río o estero.',n='Se omiten bordes de menos de 0,5 % de la comuna, que se deben al calce de los límites.',f='Dirección General de Aguas, Banco Nacional de Aguas. Servido por la Superintendencia del Medio Ambiente.',u='https://ide.sma.gob.cl',
      l=[[c,q['properties']['nombre'],num(q['properties']['pct_comuna'],1)+' %'] for c,q in zip(['#4C8FD0','#58B39A','#E0A44A','#B07CC6','#C9756B'],f)],v='comuna',po=po(f,lambda p:nm.index(p['nombre']),lambda p:p['nombre'],lambda p:f"Ocupa el {num(p['pct_comuna'],1)} % de la comuna.",25))
    f=gj('naturaleza/aguas_restringidas');CL={'zona de prohibición':0,'área de restricción':1};
    suma(k='aguas',g=1,t='Límites a nuevos derechos de agua',d='Sectores donde la autoridad limita pedir nuevos derechos para sacar agua subterránea.',
      n='Son figuras legales sobre nuevos derechos: no indican falta de agua potable en las casas. Además, el río Claro y sus afluentes tienen agotamiento declarado desde 2016. La vigencia se confirma en la DGA.',f='Dirección General de Aguas, actualización de julio de 2026.',u='https://dga.mop.gob.cl',
      l=[['#C2571A','Zona de prohibición','64,5 %'],['#E8B04B','Área de restricción','35,0 %']],v='comuna',po=po([q for q in f if q['properties']['tipo'] in CL],lambda p:CL[p['tipo']],lambda p:cap1(p['tipo'])+' '+p['nombre'],lambda p:'Aguas subterráneas. Resolución '+p['resolucion'].split(',')[0]+f", de {p['resolucion'].split(', ')[1][:4]}.",25))
    # ── naturaleza y suelo
    m=json.load(open(N_+'naturaleza/cobertura_suelo_10m.json'))['cifras_comuna'];K=[('árboles',10,'Árboles y huertos altos','#2F7D3B'),('matorral',20,'Matorral','#B9A14A'),('pradera o pasto',30,'Pradera o pasto','#C9DB7A'),('cultivos',40,'Cultivos','#E7A7C6'),('construido',50,'Construido','#C6352B'),('suelo desnudo o vegetación escasa',60,'Suelo desnudo','#B9AFA5'),('nieve o hielo',70,'Nieve o hielo','#EAF4FB'),('agua permanente',80,'Agua','#1D6FD1')]
    suma(k='cobertura',g=2,t='Qué cubre el suelo',d='Clasificación hecha con imágenes satelitales de 2021: árboles, matorral, cultivos, ciudad y otras superficies.',n='Es automática y tiene errores. «Árboles» incluye huertos frutales y plantaciones, no solo bosque nativo.',
      f='ESA WorldCover 2021 (CC BY 4.0). Contiene datos modificados de Copernicus Sentinel 2021.',u='https://esa-worldcover.org',l=[[c,n,num(m[k]['pct'],1)+' %'] if k in m else [c,n] for k,_,n,c in K],v='comuna',r=ras('naturaleza/cobertura_suelo_30m',[[z[1]] for z in K],1400))
    m=json.load(open(N_+'naturaleza/pendiente_30m.json'))
    suma(k='pendiente',g=2,t='Qué tan inclinado es el terreno',d='El valle es casi plano y la cordillera, muy empinada: más de un cuarto de la comuna supera los 30 grados.',n='No es un mapa de riesgo de derrumbes. En la ciudad y el bosque la inclinación es aproximada.',f='Cálculo propio con Copernicus DEM GLO-30. © DLR e.V. 2010-2014 y © Airbus Defence and Space GmbH 2014-2018, provisto por la Unión Europea y la ESA.',u='https://registry.opendata.aws/copernicus-dem/',
      l=[[c,cap1(q['nombre']),num(m['pct_comuna'][q['nombre']],1)+' %'] for c,q in zip(['#E8F0D8','#C7DCAA','#DEB86E','#BE783C','#6E3C28'],m['valores'].values())],v='comuna',r=ras('naturaleza/pendiente_30m',[[1],[2],[3],[4],[5]],1100))
    f=[q for q in gj('naturaleza/naturaleza_protegida') if q['properties']['ha_comuna']>200];f.sort(key=lambda q:-q['properties']['ha_comuna']);nm=[q['properties']['nombre'] for q in f]
    suma(k='biodiversidad',g=2,t='Sitios prioritarios de biodiversidad',d='Lugares que la estrategia regional recomienda cuidar por sus plantas y animales.',n='Un sitio prioritario no es un área protegida por ley. La lista nacional está en revisión.',f='Ministerio del Medio Ambiente, 2020. Servido por la Superintendencia del Medio Ambiente.',u='https://ide.sma.gob.cl',
      l=[[c,q['properties']['nombre'],num(q['properties']['ha_comuna'])+' ha'] for c,q in zip(['#2E7D4F','#6BA368','#2A9DA8','#C08A3E'],f)],v='comuna',po=po(f,lambda p:nm.index(p['nombre']),lambda p:p['nombre'],lambda p:f"Sitio prioritario, con {num(p['ha_comuna'])} hectáreas dentro de la comuna.",20))
    f=[q for q in gj('naturaleza/ecosistemas_potenciales') if q['properties']['ha_comuna']>0];FO=['Bosque espinoso','Bosque esclerofilo','Bosque caducifolio','Matorral bajo de altitud','Herbazal de altitud','Sin vegetación'];UI={'LC':'preocupación menor','VU':'vulnerable','EN':'en peligro'}
    hf=[sum(q['properties']['pct_comuna'] for q in f if q['properties']['formacion']==z) for z in FO];CO=['#C8A24A','#3F8A4C','#8DB255','#B98A62','#D9C9A0','#C9CCD1'];ok=[i for i,x in enumerate(hf) if x>0]
    suma(k='ecosistemas',g=2,t='Vegetación natural de cada zona',d='La vegetación que crecería en forma natural según el clima y la altura.',n='No es la vegetación de hoy: gran parte del valle es cultivo o ciudad. El estado de conservación es el del ecosistema en todo Chile.',f='Ministerio del Medio Ambiente, pisos vegetacionales de Luebert y Pliscoff. Servido por la Superintendencia del Medio Ambiente.',u='https://ide.sma.gob.cl',
      l=[[CO[i],FO[i],num(hf[i],1)+' %'] for i in ok],v='comuna',po=po(f,lambda p:ok.index(FO.index(p['formacion'])),lambda p:p['formacion'],lambda p:p['piso']+('. Estado del ecosistema en Chile: '+UI[p['uicn']] if p.get('uicn') in UI else '')+'.',25))
    # ── tierra y sismos
    f=gj('naturaleza/sismos');gr=gj('naturaleza/sismos_grandes');pc=lambda z:0 if z<35 else 1 if z<70 else 2 if z<=100 else 3
    LL=[['#E8A13A','Menos de 35 km'],['#D9602B','35 a 70 km'],['#B0305C','70 a 100 km'],['#5B2A86','Más de 100 km']]
    for i,q in enumerate(LL):q.append(str(sum(pc(z['properties']['prof_km'])==i for z in f)))
    suma(k='sismos',g=3,t='Sismos bajo la comuna',d='162 sismos de magnitud 4 o más a menos de 60 km de Rengo, entre 1972 y julio de 2025. Cada esfera va a la profundidad donde ocurrió; las más grandes son de mayor magnitud.',
      n='La profundidad está comprimida ocho veces para que quepa en pantalla. El catálogo no trae sismos de esta zona antes de 1972, lo que no significa que no ocurrieran. No sirve para predecir. En Chile, la fuente oficial es el Centro Sismológico Nacional.',f='Servicio Geológico de Estados Unidos (USGS), catálogo ComCat.',u='https://earthquake.usgs.gov/earthquakes/search/',l=LL,v='sismos',
      q3=[[round(u(q['geometry']['coordinates'][0]),5),round(v(q['geometry']['coordinates'][1]),5),q['properties']['prof_km'],q['properties']['magnitud'],q['properties']['fecha'][:10],pc(q['properties']['prof_km'])] for q in f],
      x=[['Grandes terremotos de la zona central',[[f"{q['properties']['nombre']}" ,'magnitud '+num(q['properties']['magnitud'],1)] for q in gr if q['properties'].get('nombre')]]])
    f=[q for q in gj('naturaleza/fallas_posibles') if q['properties']['largo_en_comuna_km']>0];SI={'WATF':'Frente del Cabalgamiento Andino Occidental','CAFS':'sistema Andino Central'}
    suma(k='fallas',g=3,t='Fallas geológicas en estudio',d='Dos trazos que la base científica nacional marca como «posibles» cruzan la comuna, con 5,3 y 4,5 km dentro.',n='«Posible» es el menor grado de certeza: no está comprobado que sean activas. No es una zona de riesgo oficial ni sirve para decidir sobre un terreno o una casa.',
      f='Maldonado y otros (2021), Scientific Data 8:20; Melnick, Maldonado y Contreras (2020), PANGAEA (CC BY 4.0).',u='https://doi.org/10.1594/PANGAEA.922241',l=[['#8A4B2A','Trazo posible, sin confirmar']],v='comuna',li=li(f,S(0),lambda p:'Falla posible'+(' '+p['nombre'] if p.get('nombre') else ''),lambda p:f"Pertenece al {SI[p['sistema']]}. Tiene {num(p['largo_en_comuna_km'],1)} km dentro de la comuna. Su trazado es aproximado.",10))
    # ── servicios
    f=gj('ciudad/jardines_infantiles')
    suma(k='jardines',g=4,t='Jardines infantiles y salas cuna',d='16 jardines públicos con 805 niños y niñas matriculados en 2025.',n='Faltan tres jardines de Integra cuya ubicación no es pública. No incluye jardines particulares ni los cursos de kínder de las escuelas. La ubicación es de 2021.',f='Ministerio de Educación, Centro de Estudios: matrícula 2025 y ubicación 2021.',u='https://datosabiertos.mineduc.cl',
      l=[['#C2417C','JUNJI',str(sum(q['properties']['red']=='JUNJI' for q in f))],['#2F57A0','Fundación Integra',str(sum(q['properties']['red']!='JUNJI' for q in f))]],v='valle',pt=pt(f,lambda p:0 if p['red']=='JUNJI' else 1,lambda p:p['nombre'],lambda p:f"Jardín de {p['red'].replace('Fundación','la Fundación')}, zona {p['zona'].lower()}. {num(p['ninos_2025'])} niños y niñas en 2025"+(f", {p['sala_cuna']} en sala cuna" if p['sala_cuna'] else '')+'.',False))
    f=gj('ciudad/farmacias')
    suma(k='farmacias',g=4,t='Farmacias',d='11 farmacias: 5 confirmadas en el registro de salud y 6 que solo aparecen en OpenStreetMap.',n='Consulta del 26-12-2026, un sábado: el registro solo entrega las que abren ese día, así que puede haber más. No indica la farmacia de turno.',f='Ministerio de Salud, Farmanet, y © OpenStreetMap contributors (ODbL).',u='https://datos.gob.cl/dataset/farmacias-en-chile',
      l=[['#1E7B34','Confirmada en el registro','5'],['#8FB79A','Solo en OpenStreetMap','6']],v='rengo',pt=pt(f,lambda p:0 if p['fuente']=='Minsal' else 1,lambda p:p['nombre'],lambda p:(p['direccion']+'. ' if p.get('direccion') else '')+('Confirmada en el registro del Ministerio de Salud.' if p['fuente']=='Minsal' else 'Aparece solo en OpenStreetMap: conviene confirmarla.'),False))
    f=gj('ciudad/puntos_reciclaje')
    suma(k='reciclaje',g=4,t='Puntos de reciclaje',d='38 puntos para llevar materiales: 27 de plástico y 11 de vidrio.',n='La fuente no indica cuándo se revisó cada punto. Conviene confirmar que siga en su lugar.',f='Ministerio del Medio Ambiente, Puntos Limpios. Consultado el 26-12-2026.',u='https://puntoslimpios.mma.gob.cl/',
      l=[['#D9862B','Plástico','27'],['#2A8C82','Vidrio','11']],v='rengo',pt=pt(f,lambda p:0 if 'pl' in p['materiales'] else 1,lambda p:' '.join(p['lugar'].split(';')[0].replace('Gimnacio','Gimnasio').split()),lambda p:'Recibe '+p['materiales']+'.'+(' '+' '.join(p['lugar'].split(';',1)[1].split())+'.' if ';' in p['lugar'] else ''),False))
    f=gj('ciudad/agua_potable_areas');ap=gj('ciudad/agua_potable_rural')
    suma(k='agua_potable',g=4,t='Quién entrega el agua potable',d='Once servicios de agua potable rural atienden cerca de 3.960 conexiones. Essbio atiende Rengo y Rosario.',n='Las áreas rurales son aproximadas. Fuera de ellas puede haber pozos u otra solución.',f='Dirección de Obras Hidráulicas, MOP (actualización indicada: 30-06-2026), y Superintendencia de Servicios Sanitarios.',u='https://ide.mop.gob.cl/',
      l=[['#2F74B0','Essbio, zona urbana','2'],['#2AA198','Servicio rural','11']],v='valle',po=po(f,lambda p:0 if 'urbana' in p['tipo'] else 1,lambda p:('Essbio, ' if 'urbana' in p['tipo'] else 'Agua potable rural ')+p['nombre'],lambda p:f"Cubre unas {num(p['ha'])} hectáreas."+(f" Tiene {num(p['arranques'])} conexiones y unas {num(p['beneficiarios_estimados'])} personas beneficiadas, según la fuente." if p.get('arranques') else ''),10),
      pt=pt(ap,S(1),lambda p:p['nombre'],lambda p:f"Servicio de agua potable rural. {num(p['arranques'])} conexiones y unas {num(p['beneficiarios_estimados'])} personas beneficiadas, según la fuente."+(f" Funciona desde {p['anio_puesta_en_marcha']}." if p.get('anio_puesta_en_marcha') else ''),False))
    # ── caminos y transporte
    f=gj('ciudad/red_vial_mop');CA=[['Pavimento de doble calzada'],['Pavimento','Pavimento básico'],['Ripio','Ripio tratado'],['Tierra'],['Sin información']]
    kc=[sum(q['properties']['km'] for q in f if q['properties']['carpeta'] in z) for z in CA];kc[0]/=2
    suma(k='caminos',g=5,t='Caminos según su superficie',d='Caminos públicos a cargo de Vialidad: cuáles tienen pavimento, ripio o tierra.',n='No incluye las calles urbanas, que son municipales, ni caminos privados.',f='Dirección de Vialidad, MOP. Consultado el 26-12-2026.',u='https://ide.mop.gob.cl/',
      l=[[c,n_,num(k_,1)+' km'] for c,n_,k_ in zip(['#1F3864','#4B6FAE','#D08A2E','#9A4B22','#8A909A'],['Autopista','Pavimento','Ripio','Tierra','Sin información'],kc)],v='valle',li=li(f,lambda p:next(i for i,z in enumerate(CA) if p['carpeta'] in z),lambda p:(p['rol'] if not p['rol'].startswith('S/R') else 'Camino sin rol')+', '+p['nombre'],lambda p:p['carpeta']+f". Tramo de {num(p['km'],1)} km.",8,False))
    f=gj('ciudad/puentes_mop');tr=gj('ciudad/transito_diario_mop')
    suma(k='transito',g=5,t='Puentes y vehículos por día',d='15 puentes de caminos públicos y 4 cruces donde Vialidad cuenta vehículos. El mayor flujo es de 8.629 al día en la ruta H-511.',n='El tránsito es una estimación de 2025 a partir de conteos de algunos días. La fuente no informa el estado de los puentes ni incluye los de la Ruta 5.',f='Dirección de Vialidad, MOP: puentes y Plan Nacional de Censos 2025.',u='https://vialidad.mop.gob.cl/plan-nacional-de-censo-vial/',
      l=[['#C2571A','Cruce con conteo','4'],['#37415A','Puente','15']],v='valle',pt=pt(tr,S(0),lambda p:num(p['maximo'])+' vehículos al día',lambda p:'Cruce con conteo de 2025. '+'; '.join(f"{r['rol']} hacia {r['hacia']}: {num(r['vehiculos_dia'])}"+(f" (en 2023, {num(r['anterior'])})" if r.get('anterior') else '') for r in p['ramas'])+' vehículos al día.',False)+pt(f,S(1),lambda p:p['nombre'].replace('Puente el','Puente El'),lambda p:f"Ruta {p['rol']}. Mide {num(p['largo_m'],0)} metros de largo"+(f", de {p['material'].lower().replace('hormigon','hormigón')}" if p.get('material') else '')+(f", construido en {p['anio']}" if p.get('anio') else '')+'.',False))
    f=gj('ciudad/ciclovias');T3=lambda p:2 if 'montaña' in p['tipo'] else 1 if 'MOP' in p['fuente'] else 0;kk=[sum(q['properties']['km'] for q in f if T3(q['properties'])==i) for i in range(3)]
    suma(k='ciclovias',g=5,t='Ciclovías',d='Ciclovías urbanas, ciclovías de caminos rurales y pistas de bicicleta de montaña.',n='Las rurales vienen del MOP y no aparecen en OpenStreetMap: falta confirmarlas en terreno. La fuente no informa ancho ni estado.',f='© OpenStreetMap contributors (ODbL) y Ministerio de Obras Públicas, abril de 2025.',u='https://ide.mop.gob.cl/',
      l=[[c,n_,num(k_,1)+' km'] for c,n_,k_ in zip(['#1E7B34','#6AA84F','#B5651D'],['Urbana','En caminos rurales','Pista de montaña'],kk)],v='valle',li=li(f,T3,lambda p:p.get('nombre') or p['tipo'],lambda p:(f"Tramo: {p['tramo']}. " if p.get('tramo') else '')+'Fuente: '+p['fuente']+'.',4,False))
    f=gj('ciudad/transporte_publico')
    suma(k='transporte',g=5,t='Paraderos y estaciones',d='105 paraderos, 2 estaciones de tren y el terminal de buses.',n='Lo registran voluntarios y pueden faltar paraderos. No hay recorridos de micros en datos abiertos para Rengo.',f='© OpenStreetMap contributors (ODbL), 26-12-2026.',u='https://www.openstreetmap.org/copyright',
      l=[['#B0611B','Paradero','105'],['#1F3864','Estación de tren','2'],['#7A2E7A','Terminal de buses','1']],v='rengo',pt=pt(f,lambda p:['Paradero','Estación de tren','Terminal de buses'].index(p['tipo']),lambda p:p.get('nombre') or p['tipo'],lambda p:p['tipo']+(', con techo' if p.get('techo')=='Sí' else '')+'.'+(' '+p['servicio']+'.' if p.get('servicio') else ''),False))
    sv=json.load(open(A+'/../../seguridad-vial.json'));cu={}
    for q in sv['points']:cu[(q['la'],q['lo'])]=cu.get((q['la'],q['lo']),0)+1
    rep={k_ for k_,n_ in cu.items() if n_>60};sl=sv['sevLabels'];oo=['Leve','Menos grave','Grave','Fatal'];ps=[q for q in sv['points'] if sl[q['s']] in oo and (q['la'],q['lo']) not in rep and dentro(q['lo'],q['la'])]
    PL=[['#3FA7A0','Heridas leves'],['#E0A030','Heridas menos graves'],['#D9602B','Heridas graves'],['#7A1022','Con personas fallecidas']]
    for i,q in enumerate(PL):q.append(str(sum(sl[z['s']]==oo[i] for z in ps)))
    print('  accidentes con víctimas dibujados',len(ps),'de',sum(sl[q['s']] in oo for q in sv['points']),'coordenadas repetidas fuera:',len(rep))
    suma(k='siniestros',g=5,t='Accidentes con personas heridas, por año',d=f'{len(ps)} accidentes de tránsito con personas heridas o fallecidas entre 2020 y 2024. Mueve el año para ver cada período.',n='Se omiten los registros que comparten una misma coordenada por defecto. No considera cuántos vehículos pasan, así que no mide qué tan peligrosa es una esquina.',f='CONASET y Carabineros de Chile, 2020-2024.',u='https://www.conaset.cl',l=PL,v='rengo',
      p3=[[oo.index(sl[q['s']]),round(u(q['lo']),6),round(v(q['la']),6),q['y'],q['t'].replace('Colision','Colisión'),q['f']] for q in ps],s={'a':2020,'b':2024,'m':'uno'},b=[[y,sum(q['y']==y for q in ps)] for y in range(2020,2025)],bu='accidentes con personas heridas o fallecidas')
    # ── energía y ambiente
    f=gj('ciudad/red_electrica');KV=[500,220,154,66]
    kv=[sum(q['properties']['km'] for q in f if q['properties'].get('tension_kv')==z and q['properties']['tipo'].startswith('Línea')) for z in KV]
    suma(k='electrica',g=6,t='Líneas de alta tensión',d='Las grandes líneas que cruzan la comuna y sus tres subestaciones.',n='No incluye los cables que llegan a las casas. Datos de 2018, contrastados con OpenStreetMap.',f='Ministerio de Energía, servido por la Superintendencia del Medio Ambiente, y © OpenStreetMap contributors (ODbL).',u='https://ide.sma.gob.cl',
      l=[[c,f'{z} kV',num(k_,1)+' km'] for c,z,k_ in zip(['#7A1E6C','#C0392B','#E08A2E','#D8C24A'],KV,kv)],v='valle',li=li(f,lambda p:KV.index(p['tension_kv']) if p['tipo'].startswith('Línea') else None,lambda p:'Línea de '+str(p['tension_kv'])+' kV',lambda p:p['nombre'].title().replace('Kv','kV')+'.',8),pt=pt(f if 0 else [q for q in f if q['geometry']['type']=='Point'],S(1),lambda p:p['nombre'],S('Subestación eléctrica.'),False))
    f=gj('ciudad/centrales_solares')
    suma(k='solares',g=6,t='Parques solares',d='10 parques solares en el valle. Los 9 con dato oficial suman 41,8 MW.',n='Queltehue y Pitotoy están juntos y las fuentes los rotulan al revés. Tricahue 1 no tiene potencia en el registro consultado.',f='Contorno: © OpenStreetMap contributors (ODbL). Potencia: Ministerio de Energía, 2024-2025.',u='https://energia.gob.cl',
      l=[['#22406E','Parque solar','10']],v='valle',po=po(f,S(0),lambda p:'Parque solar '+p['nombre'],lambda p:(f"Potencia: {num(p['potencia_mw'],1)} MW" if p.get('potencia_mw') else 'Sin potencia en el registro oficial consultado')+(f". Funciona desde {p['inicio']}" if p.get('inicio') else '')+'.',3),pt=[[0,round(u(np.array(partes(q['geometry'])[0])[:,0].mean()),6),round(v(np.array(partes(q['geometry'])[0])[:,1].mean()),6),q['properties']['nombre'],(f"Parque solar. Potencia: {num(q['properties']['potencia_mw'],1)} MW." if q['properties'].get('potencia_mw') else 'Parque solar sin potencia en el registro oficial consultado.')] for q in f])
    q=gj('ciudad/calidad_del_aire')[0];a=[z for z in q['properties']['mp25_por_anio'] if z['anio']<2026]
    suma(k='aire',g=6,t='Calidad del aire',d='La estación de Rengo mide partículas finas (MP2,5). En 2025 el promedio fue 19,8 µg/m³ y entre mayo y agosto subió a 39,5.',n='Mide el aire en ese punto de la ciudad, no en toda la comuna. Usa el dato validado y, si falta, el preliminar.',f='Ministerio del Medio Ambiente, SINCA, estación Rengo. Datos de 2017 a 2025.',u='https://sinca.mma.gob.cl/index.php/estacion/index/key/611',
      l=[['#8450B8','Estación de medición','1']],v='rengo',pt=pt([q],S(0),S('Estación Rengo'),S('Mide MP2,5, MP10 y ozono. En 2025 hubo 28 días con MP2,5 sobre 50 µg/m³.'),False),b=[[z['anio'],z['promedio_mayo_agosto']] for z in a],bu='µg/m³ de MP2,5 en promedio, de mayo a agosto')
    f=gj('ciudad/proyectos_evaluacion_ambiental')
    suma(k='ambiental',g=6,t='Proyectos con evaluación ambiental',d='24 instalaciones con proyectos aprobados entre 1998 y 2015.',n='El registro está incompleto: faltan, por ejemplo, parques solares. Aprobado no significa construido ni en funcionamiento.',f='Superintendencia del Medio Ambiente, registro de resoluciones de calificación ambiental.',u='https://snifa.sma.gob.cl/',
      l=[['#1E7B34','Instalación','24']],v='valle',pt=pt(f,S(0),lambda p:p['instalacion'],lambda p:p['sector']+'. '+'; '.join(z['nombre']+f" ({z['anio']})" for z in p['proyectos'][:4])+('; y otros' if len(p['proyectos'])>4 else '')+'.',False))
    f=gj('ciudad/bencineras')
    suma(k='bencineras',g=5,t='Bencineras',d='8 estaciones de servicio en la comuna. No hay cargadores eléctricos públicos registrados.',n='La marca puede haber cambiado. El cargador más cercano del registro oficial está en San Fernando.',f='© OpenStreetMap contributors (ODbL), contrastado con la Comisión Nacional de Energía.',u='https://www.openstreetmap.org/copyright',l=[['#B42318','Bencinera','8']],v='valle',pt=pt(f,S(0),lambda p:p['nombre'],S('Estación de servicio.'),False))
    try:
        import mapas_tiempo;o+=mapas_tiempo.mapas(dict(h,ras=ras,num=num,N_=N_))
    except ImportError: print('  sin mapas de tiempo')
    import mapas_instituciones;o+=mapas_instituciones.mapas(dict(h,num=num,N_=N_,po=po,li=li,pt=pt))
    Z=[];ids=[];import mapas_nuevos;o+=mapas_nuevos.mapas(dict(h,num=num,N_=N_,po=po,li=li,pt=pt,Z=Z,ids=ids))
    import mapas_verde;o+=mapas_verde.mapas(dict(num=num,N_=N_,po=po,Z=Z,ids=ids,NA=mapas_instituciones.nombre_plaza))
    import plantar;h['plantar']=plantar.datos(ids,u,v);o.append(plantar.mapa(h['plantar'],num))
    import bip;h['bip']=bip.datos();o.append(bip.mapa(h['bip']))
    import sub;h['subdere']=sub.datos();o.append(sub.mapa(h['subdere']))
    import mapas_historico;o+=mapas_historico.mapas(h)
    D={q['k']:q for q in o};ks=[k for _,l in TEMAS for k in l];assert len(ks)==len(set(ks))==len(o)==len(D) and set(ks)==set(D),set(ks)^set(D)
    for g,(_,l) in enumerate(TEMAS):
        for k in l:D[k]['g']=g
    return {'g':[t for t,_ in TEMAS],'m':[D[k] for k in ks],'z':Z}
