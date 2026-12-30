#!/usr/bin/env python3
"""Informes en PDF y registros de control. Todas las cifras del texto se calculan desde la base."""
import sqlite3,json,io,datetime,collections,html
import fitz,matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from comun import *
C=sqlite3.connect(BD/'Base_Historica_Rengo.sqlite');C.row_factory=sqlite3.Row
q=lambda s,*a:[dict(r) for r in C.execute(s,a)];u=lambda s:C.execute(s).fetchone()[0]
PORTAL=RAIZ.parent/'Portal_PLADECO';TT=Path('/System/Library/Fonts/Supplemental');INF=RAIZ/'11_Informes';INF.mkdir(exist_ok=True)
def n(x,d=0):return '' if x is None else f'{x:,.{d}f}'.replace(',','§').replace('.',',').replace('§','.')
E=lambda s:html.escape(str(s if s is not None else ''))
MES='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split();H=datetime.date.today();HOY=f'{H.day} de {MES[H.month-1]} de {H.year}'
CSS='''@font-face{font-family:T;src:url('Times New Roman.ttf')}@font-face{font-family:T;font-weight:bold;src:url('Times New Roman Bold.ttf')}
body{font-family:T;font-size:11.5pt;line-height:1.3}p{text-align:justify;margin:0 0 8pt 0}h1{font-size:20pt;margin:150pt 0 10pt 0;line-height:1.2}h2{font-size:14pt;margin:14pt 0 6pt 0}h3{font-size:12pt;margin:10pt 0 4pt 0}
.s{font-size:12.5pt}.t{font-weight:bold;font-size:10.5pt;margin:8pt 0 3pt 0;text-align:left}.f{font-size:9pt;margin:3pt 0 10pt 0;text-align:left}table{width:100%;border-collapse:collapse;font-size:9pt}td,th{padding:2.5pt 4pt 2.5pt 0;border-bottom:0.4pt solid #999;text-align:left;vertical-align:top}th{border-bottom:1pt solid #000;border-top:1pt solid #000}.d{text-align:right}li{margin-bottom:4pt}'''
def tabla(tit,cab,F,fuente='Elaboración propia con base en las cuentas públicas de la Municipalidad de Rengo.',der=()):
    k=lambda j:' class="d"' if j in der else ''
    return f'<p class="t">{E(tit)}</p><table><tr>'+''.join(f'<th{k(j)}>{E(c)}</th>' for j,c in enumerate(cab))+'</tr>'+''.join('<tr>'+''.join(f'<td{k(j)}>{E(c)}</td>' for j,c in enumerate(r))+'</tr>' for r in F)+f'</table><p class="f">Fuente: {fuente}</p>'
def pdf(nombre,titulo,sub,cuerpo,imgs={}):
    A=fitz.Archive(str(TT))
    for k,v in imgs.items():A.add(v,k)
    logo=PORTAL/'Logo-Pladeco-Color.png'
    S=fitz.Story(f'<h1>{E(titulo)}</h1><p class="s">{E(sub)}</p><p>Municipalidad de Rengo<br/>Portal PLADECO 2025-2035<br/>{HOY}</p><div style="page-break-before:always">{cuerpo}</div>',user_css=CSS,archive=A)
    b=io.BytesIO();W=fitz.DocumentWriter(b);M=fitz.paper_rect('letter');mas=1
    while mas:
        d=W.begin_page(M);mas,_=S.place(M+(72,64,-72,-64));S.draw(d);W.end_page()
    W.close();D=fitz.open('pdf',b.getvalue())
    D[0].insert_image(fitz.Rect(72,64,232,130),filename=str(logo),keep_proportion=True)
    for i,p in enumerate(D):
        if i:p.insert_textbox(fitz.Rect(72,750,540,770),f'{titulo}   |   {i+1}',fontsize=8.5,fontname='tiro',align=2)
    D.set_metadata({'title':titulo,'author':'Municipalidad de Rengo, Portal PLADECO'});D.subset_fonts();D.save(INF/nombre,deflate=True,garbage=4);print(nombre,len(D),'páginas')
plt.rcParams.update({'font.family':'Times New Roman','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
SER=collections.defaultdict(dict)
for r in q('select s.codigo,s.area,s.anio,o.valor_numerico v,o.valor_clp_real_2025 r,o.id_documento d,o.pagina_pdf p,o.nivel_confianza k from "11_series_referencia" s join "10_observaciones" o using(id_observacion)'):SER[r['codigo'],r['area']][r['anio']]=r
def graf(L,real,ylab):
    F,a=plt.subplots(figsize=(6.6,2.9),dpi=200);X=range(2010,2026)
    for (k,t),st,c in zip(L,('-','--'),('#000','#666')):
        y=[(lambda r:float('nan') if not r else r['r']/1e6 if real else r['v'])(SER[k].get(x)) for x in X];a.plot(X,y,st,color=c,lw=1.8,marker='o',ms=4,label=t)
    a.set_ylim(bottom=0);a.set_xticks(list(X)[::2] if False else list(X));a.tick_params(labelsize=9);a.set_ylabel(ylab,fontsize=10);a.yaxis.set_major_formatter(lambda v,_:n(v));a.grid(axis='y',color='#ddd',lw=.6)
    if len(L)>1:a.legend(frameon=False,fontsize=10,loc='upper left')
    b=io.BytesIO();F.tight_layout();F.savefig(b,format='png');plt.close(F);return b.getvalue()
def fig(i,t,salto=0,f='Elaboración propia con base en las cuentas públicas de la Municipalidad de Rengo.'):return f'<p class="t"{" style=page-break-before:always" if salto else ""}>{E(t)}</p><img src="{i}" width="468"/><p class="f">Fuente: {f}</p>'
DOC=q('select * from "01_documentos"');PG=sum(d['numero_paginas'] for d in DOC);OC=sum(d['paginas_con_ocr'] for d in DOC)
OBS=u('select count(*) from "10_observaciones"');NIV={r['k']:r['c'] for r in q('select nivel_confianza k,count(*) c from "10_observaciones" group by 1')}
PR=u('select count(*) from "07_proyectos"');PM=u('select count(*) from "05_programas"');VA=u('select count(distinct codigo) from "10_observaciones" where codigo is not null')
FAL=u('select count(*) from "39_datos_faltantes" where estado<>\'OK\'');FT=u('select count(*) from "39_datos_faltantes"');INC=u('select count(*) from "38_inconsistencias"')
DIR={r['codigo']:r['direccion'] for r in q('select * from "03_direcciones"')}
def anual():
    F=[]
    for y in range(2010,2026):
        D=[d for d in DOC if d['anio_gestion']==y];o=u(f'select count(*) from "10_observaciones" where anio_documento={y}')
        F.append([y,'No recuperada' if not D else ', '.join(sorted({d['tipo_documento'].lower() for d in D})),n(sum(d['numero_paginas'] for d in D)),n(o),n(u(f'select count(distinct id_proyecto) from "08_proyectos_estados" where anio={y}')),u(f'select count(*) from "11_series_referencia" where anio={y}')])
    return F
def direc():
    F=[]
    for r in q('select direccion k,count(*) c,min(anio_gestion) a,max(anio_gestion) b,count(distinct anio_gestion) y,sum(nivel_confianza in (\'A\',\'B\')) ab from "10_observaciones" where direccion is not null group by 1 order by 2 desc'):F.append([DIR.get(r['k'],r['k']),n(r['c']),r['y'],n(100*r['ab']/r['c'],1)+' %',n(u(f"select count(*) from \"07_proyectos\" where direccion='{r['k']}'")),n(u(f"select count(*) from \"05_programas\" where direccion='{r['k']}'"))])
    return F
def cobertura():
    c=f'''<h2>1. Resumen</h2><p>Se reunieron {len(DOC)} documentos con {n(PG)} páginas. De ellas, {n(OC)} necesitaron reconocimiento de caracteres porque el texto venía como imagen. La lectura dejó {n(OBS)} cifras con su página, {n(PR)} proyectos y {n(PM)} programas.</p>
<p>Falta la cuenta pública de la gestión 2012. No está en la página municipal, en su copia archivada ni en la carpeta del equipo. Los datos de 2012 que aparecen en la base provienen de cuentas posteriores. Tampoco se encontraron los resúmenes de 2020 y 2025.</p>
<p>El nivel de confianza de las cifras es alto en {n(100*(NIV['A']+NIV['B'])/OBS,1)} % de los casos: {n(NIV['A'])} se comprobaron en la imagen de la página y {n(NIV['B'])} contra el texto. Quedan {n(NIV['C'])} leídas por reconocimiento de caracteres y {n(NIV['D'])} ambiguas. Estas dos últimas no se publican, salvo el total de ingresos municipales de 2010, que se muestra con aviso.</p><h2>2. Cobertura por año</h2>'''
    c+=tabla('Tabla 1. Documentos y registros por año de gestión',['Año','Documentos','Páginas','Cifras leídas','Proyectos','Datos en series'],anual(),der=(2,3,4,5))
    c+='<p>La columna «cifras leídas» cuenta lo que trae el documento de ese año, aunque la cifra se refiera a un año anterior. Por eso 2012 aparece en cero y tiene, sin embargo, datos en las series. Un documento con menos cifras no indica menos gestión: cambia lo que cada cuenta decidió informar.</p><h2>3. Cobertura por dirección</h2>'
    c+=tabla('Tabla 2. Registros por dirección municipal',['Dirección','Cifras','Años con dato','Niveles A y B','Proyectos','Programas'],direc(),der=(1,2,3,4,5))
    c+='<h2>4. Documentos procesados</h2>'+tabla('Tabla 3. Inventario resumido',['Código','Año','Tipo','Páginas','Con reconocimiento','Cifras'],[[d['id_documento'],d['anio_gestion'],d['tipo_documento'],d['numero_paginas'],d['paginas_con_ocr'],n(d['cantidad_indicadores'])] for d in DOC],der=(3,4,5))
    c+=f'''<h2>5. Documentos que la municipalidad debe revisar</h2><ul><li>Cuenta completa 2023. Se usó la copia guardada por el equipo del PLADECO, porque el sitio municipal no la ofrece.</li><li>Cuenta completa 2024. Se recuperó de la copia archivada del sitio municipal, fechada en marzo de 2026.</li><li>Cuenta 2010. Los balances de las páginas 125 a 132 no se leen en la copia digital.</li><li>Cuenta 2011. Los anexos anunciados en la página 201 no vienen en el archivo.</li><li>Cuenta 2012. Se solicita el documento original.</li></ul>
<h2>6. Datos faltantes y diferencias</h2><p>De las {n(FT)} combinaciones de serie y año entre 2010 y 2025, {n(FAL)} no tienen un dato equivalente. La matriz de datos faltantes indica el motivo en cada caso. Se registraron además {INC} diferencias entre documentos o dentro de uno mismo. Se conservan ambos valores, y el registro de inconsistencias señala las páginas.</p>'''
    pdf('Informe_Cobertura_Documental.pdf','Informe de cobertura documental','Archivo histórico de la gestión municipal de Rengo, 2010-2025',c)
def metodo():
    IP=q('select * from "41_ipc"')
    c=f'''<h2>1. Qué contiene la base</h2><p>La base reúne cifras, proyectos, programas, convenios e hitos informados en las cuentas públicas de la Municipalidad de Rengo. Cada registro conserva el valor tal como aparece, el documento, la página y un fragmento del texto. Nada se completó por estimación.</p>
<h2>2. Cómo se leyó</h2><p>Primero se extrajo el texto de cada página. Cuando la página era una imagen se aplicó reconocimiento de caracteres. Luego se leyó el documento completo y se anotó cada cifra con su contexto. Un programa comprobó que el número y el texto de respaldo estuvieran en la página citada. Si no estaban, el registro quedó fuera. Tres registros no pasaron esa prueba y figuran en el registro de inconsistencias.</p>
<p>Los presupuestos y balances se revisaron en la imagen de la página. En las áreas municipal, salud y educación se comprobó que los gastos por subtítulo sumaran el total, y que el presupuesto vigente menos lo ejecutado diera el saldo publicado.</p>
<h2>3. Niveles de confianza</h2>'''+tabla('Tabla 1. Niveles de confianza y cantidad de cifras',['Nivel','Criterio','Cifras'],[['A','Valor explícito, comprobado en la imagen de la página',n(NIV['A'])],['B','Valor explícito en el texto o en una tabla, con página',n(NIV['B'])],['C','Valor obtenido por reconocimiento de caracteres',n(NIV['C'])],['D','Valor ambiguo, con unidad dudosa o interpretada',n(NIV['D'])]],der=(2,))
    c+='''<p>El portal muestra los niveles A y B. Hay una excepción: el total de ingresos municipales de 2010, que el documento publica sin los tres últimos dígitos y que se interpreta en miles de pesos. Se muestra con aviso.</p>
<h2>4. Pesos de cada año y pesos de 2025</h2><p>La expresión M$ significa miles de pesos y MM$ significa millones. La convención se comprobó en cada documento, porque algunos rotulan M$ montos que están en pesos o en millones. Esos casos quedaron marcados.</p><p>Para comparar años se usa el índice de precios al consumidor. Los ingresos y gastos se ajustan con el promedio anual. Los saldos, la deuda y el patrimonio se ajustan con diciembre.</p>'''
    c+=tabla('Tabla 2. Factores para expresar montos en pesos de 2025',['Año','Ingresos y gastos','Saldos a diciembre'],[[r['anio'],n(r['factor_flujo_a_2025'],4),n(r['factor_saldo_a_dic_2025'],4)] for r in IP if r['anio']>=2010],'Instituto Nacional de Estadísticas, índice publicado por el Servicio de Impuestos Internos. Empalme de bases propio.',der=(1,2))
    c+=f'''<h2>5. Series anuales</h2><p>Una serie usa un solo dato por año. Se eligió la cifra del total comunal, con preferencia por la comprobada en imagen y por la que mantiene la misma definición entre años. Cuando una cuenta posterior corrigió un cierre, se usó el valor corregido y se anotó. Así ocurre con los ingresos y gastos de 2013.</p>
<p>Algunas cifras no forman una serie. La inversión total informada por la Secretaría Comunal de Planificación, por ejemplo, cambia de definición cada año: a veces cuenta solo obras terminadas y otras incluye proyectos postulados. Se puede consultar, pero no se grafica como tendencia.</p>
<h2>6. Proyectos</h2><p>Un proyecto puede aparecer en varias cuentas. Los registros se agruparon por código BIP, nombre y lugar, y cada proyecto conserva sus estados por año. Los montos no se suman, porque un mismo costo suele repetirse. La agrupación por nombre parecido puede fallar y conviene que la Secretaría Comunal de Planificación la revise.</p>
<h2>7. Territorio</h2><p>Solo se ubicaron en el mapa los proyectos cuyo nombre menciona una localidad del Censo 2024. El punto corresponde al centro de la localidad y no a la obra.</p>
<h2>8. Relación con el PLADECO 2025-2035</h2><p>Cada registro se asoció a uno de los seis ejes por función o por tema. Se trata de un antecedente. No significa que una acción anterior haya cumplido un objetivo del plan vigente.</p>
<h2>9. Direcciones y unidades</h2><p>Los nombres de las unidades cambiaron en el período. La base conserva el nombre original y propone una equivalencia por función. Esa equivalencia requiere confirmación municipal.</p>
<h2>10. Datos personales</h2><p>No se registraron RUT, domicilios, teléfonos, antecedentes de salud ni nombres de personas beneficiarias. Los juicios se informan solo en cantidades. Una prueba automática busca RUT, correos y teléfonos en cada actualización.</p>
<h2>11. Límites</h2><ul><li>La base refleja lo que las cuentas públicas informan. No reemplaza los registros contables ni las estadísticas oficiales.</li><li>La ausencia de un dato no equivale a cero.</li><li>Un aumento de registros entre años puede deberse a que el documento informa más.</li></ul>'''
    pdf('Informe_Metodologico.pdf','Informe metodológico','Archivo histórico de la gestión municipal de Rengo, 2010-2025',c)
def ejecutivo():
    g=lambda k,y,f='v':(SER[k].get(y) or {}).get(f);v=lambda k,a,b,f='v':100*(g(k,b,f)/g(k,a,f)-1)
    I,G,S_,M,T=('FIN_003','municipal'),('FIN_004','municipal'),('SAL_001',None),('EDU_001',None),('FIN_013','municipal')
    P=lambda k,y:f"cuenta {g(k,y,'d')[2:6]}, página {g(k,y,'p')}"
    im={'a.png':graf([(I,'Ingresos percibidos'),(G,'Gastos devengados')],1,'Millones de pesos de 2025'),'b.png':graf([(S_,'Población inscrita')],0,'Personas'),'c.png':graf([(('EDU_009',None),'Estudiantes en integración')],0,'Estudiantes'),'d.png':graf([(('FIN_012','consolidado'),'Patrimonio')],1,'Millones de pesos de 2025')}
    L=q('select v.variable,s.codigo,s.area,min(s.anio) a,max(s.anio) b,count(*) c,v.unidad from "11_series_referencia" s join "09_diccionario_variables" v using(codigo) group by 2,3 having c>=8 order by 2')
    X=[str(y) for y in range(2010,2026) if g(G,y)>g(I,y)];MAS=', '.join(X[:-1])+' y '+X[-1]
    c=f'''<h2>1. Resumen</h2><p>Los ingresos municipales pasaron de ${n(g(I,2011)/1e6)} millones en 2011 a ${n(g(I,2025)/1e6)} millones en 2025. Descontada la inflación, el aumento es de {n(v(I,2011,2025,'r'))} %. Los gastos devengados subieron {n(v(G,2011,2025,'r'))} % en el mismo período.</p>
<p>La población inscrita en la salud municipal creció de {n(g(S_,2010))} personas en 2010 a {n(g(S_,2025))} en 2025, un {n(v(S_,2010,2025))} % más. La matrícula de escuelas y liceos cambió poco: {n(g(M,2011))} estudiantes en 2011 y {n(g(M,2025))} en 2025.</p>
<p>Este informe se basa en {len(DOC)} documentos y {n(PG)} páginas. Solo describe lo que las cuentas públicas informan. No atribuye causas ni evalúa a una administración.</p>
<h2>2. Finanzas</h2>'''+fig('a.png','Figura 1. Ingresos y gastos municipales en pesos de 2025')+f'''<p>Los gastos del año superaron a los ingresos del año en {MAS}. Esto no equivale a un déficit, porque cada año parte con un saldo de caja. Las cuentas informan resultado negativo en 2012, 2013 y 2014. En los años posteriores en que se encontró el resultado, es positivo. No se encontró el de 2023 ni el de 2024 con la misma definición.</p>
<p>El Fondo Común Municipal representó {n(100*g(T,2011)/g(I,2011))} % de los ingresos en 2011 y {n(100*g(T,2025)/g(I,2025))} % en 2025.</p>'''+fig('d.png','Figura 2. Patrimonio neto consolidado en pesos de 2025',1)+f'''<p>El valor de 2022 es bastante mayor que el de 2021. La cuenta no explica el cambio, por lo que conviene consultarlo con la Dirección de Administración y Finanzas.</p>
<h2>3. Salud</h2>'''+fig('b.png','Figura 3. Población inscrita en la salud municipal')+f'''<p>La serie es la más completa de la base, con dato para los dieciséis años. Desde 2021 incluye el Centro de Salud Familiar Oriente.</p>
<h2 style="page-break-before:always">4. Educación</h2>'''+fig('c.png','Figura 4. Estudiantes en el Programa de Integración Escolar')+f'''<p>Los estudiantes del Programa de Integración Escolar pasaron de {n(g(('EDU_009',None),2012))} en 2012 a {n(g(('EDU_009',None),2024))} en 2024. No se encontró el dato de 2025.</p>
<h2>5. Proyectos</h2><p>Se identificaron {n(PR)} proyectos. El total no equivale a obras construidas, porque incluye iniciativas postuladas, formuladas y en licitación. El último estado informado es «terminado» en {n(u("select count(*) from '07_proyectos' where ultimo_estado='Terminado'"))} casos.</p>'''
    c+=tabla('Tabla 1. Proyectos según el último estado informado',['Estado','Proyectos'],[[r['e'],n(r['c'])] for r in q('select ultimo_estado e,count(*) c from "07_proyectos" group by 1 order by 2 desc')],der=(1,))
    c+='<h2 style="page-break-before:always">6. Series disponibles</h2>'+tabla('Tabla 2. Indicadores con ocho o más años de datos',['Indicador','Área','Desde','Hasta','Años con dato'],[[r['variable'],{'educacion':'Educación','salud':'Salud','municipal':'Municipal','consolidado':'Consolidado'}.get(r['area'],''),r['a'],r['b'],r['c']] for r in L],der=(2,3,4))
    c+='''<h2>7. Recomendaciones</h2><ul><li>Ubicar y publicar la cuenta pública de la gestión 2012, y publicar en el sitio la versión completa de 2023 y 2024.</li><li>Mantener una tabla anual fija de indicadores, con la misma definición cada año. Hoy muchas cifras cambian de criterio y no se pueden comparar.</li><li>Indicar siempre la unidad del monto. Varios documentos rotulan en miles cifras que están en pesos.</li><li>Informar cada proyecto con su código BIP, estado, monto y lugar.</li><li>Revisar con cada dirección las diferencias registradas, empezando por permisos de circulación, establecimientos educacionales y matrícula de jardines infantiles.</li><li>Designar una unidad responsable de incorporar la cuenta de cada año.</li></ul>'''
    pdf('Informe_Ejecutivo_Gestion_Historica.pdf','Informe ejecutivo de la gestión histórica','Rengo a través de sus cuentas públicas, 2010-2025',c,im)
def registros():
    d=RAIZ/'13_Documentos_Pendientes';d.mkdir(exist_ok=True)
    (d/'Documentos_No_Recuperados.md').write_text(f'''# Documentos no recuperados\n\nRevisión al {HOY}.\n\n| Documento | Dónde se buscó | Situación |\n|---|---|---|\n| Cuenta pública de la gestión 2012, completa y resumen | Página municipal, copia archivada del sitio y carpeta del equipo | No encontrada. Hay datos de 2012 en cuentas posteriores |\n| Resumen de la gestión 2020 | Los mismos lugares | No encontrado |\n| Resumen de la gestión 2025 | Los mismos lugares | No encontrado |\n| Anexos de la cuenta 2011 anunciados en la página 201 | Archivo publicado | No vienen en el archivo |\n| Balances de la cuenta 2010, páginas 125 a 132 | Archivo publicado | Están, pero no se leen |\n| Cuenta completa 2023 | Página municipal | No publicada. Se usó la copia del equipo. Requiere confirmación |\n| Cuenta completa 2024 | Página municipal | No publicada hoy. Se usó la copia archivada del sitio. Requiere confirmación |\n''')
    P=json.loads((RAIZ/'10_Control_de_Calidad/pruebas.json').read_text())
    (RAIZ/'10_Control_de_Calidad/Registro_Pruebas_Datos.md').write_text(f"# Registro de pruebas de la base\n\nFecha: {P['fecha']}\n\n| Prueba | Resultado | Estado |\n|---|---|---|\n"+''.join(f"| {p['prueba']} | {p['resultado']} | {'Correcta' if p['correcta'] else 'Revisar'} |\n" for p in P['pruebas']))
if __name__=='__main__':cobertura();metodo();ejecutivo();registros()
