#!/usr/bin/env python3
"""Planillas y CSV del archivo histórico, a partir de Base_Historica_Rengo.sqlite. No calcula cifras nuevas: solo ordena lo que está en la base."""
import sqlite3,json,csv,re,collections,os
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as L
from openpyxl.chart import LineChart,BarChart,Reference
R=Path(os.environ.get('HIST_RAIZ') or Path(__file__).resolve().parent.parent);BD=R/'07_Bases_de_Datos'
C=sqlite3.connect(BD/'Base_Historica_Rengo.sqlite');C.row_factory=sqlite3.Row
q=lambda s,*a:[dict(r) for r in C.execute(s,a)]
DOCS={d['id_documento']:d for d in q('select * from "01_documentos"')}
AZ='1F3864';FU='Arial';BL=Side(style='thin',color='D0D5DD')
TIT={'id_observacion':'ID','id_documento':'Documento','anio_gestion':'Año','anio':'Año','direccion':'Dirección','unidad_historica':'Unidad según el documento','eje':'Eje PLADECO','indicador':'Indicador','nombre_original':'Nombre en el documento','valor_original':'Valor original','valor_numerico':'Valor','valor_clp_nominal':'Pesos de cada año','valor_clp_real_2025':'Pesos de 2025','area':'Área','paginas':'Páginas','pagina_pdf':'Página PDF','fragmento_respaldo':'Texto de respaldo','nivel_confianza':'Nivel','url':'Abrir fuente','area_financiera':'Área','codigo':'Código','unidad':'Unidad','lugar':'Lugar','tipo_vinculo':'Tipo de vínculo','comparabilidad':'Comparabilidad','observaciones':'Observaciones','metodo':'Método','estado_validacion':'Validación'}
ANCHO={'indicador':44,'nombre_original':48,'fragmento_respaldo':60,'observaciones':50,'nombre':60,'hito':70,'definicion':60,'accion':80,'objetivo':60,'materia':60,'programa':44,'nota':50,'tratamiento':44,'detalle':48,'nombre_historico':50,'texto':60,'tema':40,'nombre_distinto':44,'revision':38,'variable':44,'institucion':34,'url_original':50}
def url(i,p=None):
    d=DOCS.get(i);u=d and (d['url_original'] or d['url_alternativa'])
    if u and u.endswith('.zip'):u=d['url_alternativa'] or u
    return (u+(f'#page={p}' if p and u.lower().endswith('.pdf') else '')) if u else None
def hoja(W,n,F,cols=None,sub=None):
    S=W.create_sheet(n[:31]);cols=cols or (list(F[0]) if F else ['sin_registros'])
    S['A1']=re.sub(r'^\d+_','',n).replace('_',' ');S['A1'].font=Font(name=FU,size=14,bold=True,color=AZ)
    S['A2']=(sub+' ' if sub else '')+f'{len(F):,} registros.'.replace(',','.');S['A2'].font=Font(name=FU,size=9,color='555555')
    for j,c in enumerate(cols,1):
        x=S.cell(4,j,TIT.get(c,c.replace('_',' ').capitalize().replace('Anio','Año').replace('Clp','pesos')));x.font=Font(name=FU,size=10,bold=True,color='FFFFFF');x.fill=PatternFill('solid',fgColor=AZ);x.alignment=Alignment(wrap_text=True,vertical='center')
        S.column_dimensions[L(j)].width=ANCHO.get(c,min(30,max(12,2+max([len(str(r.get(c) or '')) for r in F[:200]] or [8]))))
    f1=Font(name=FU,size=10);fl=Font(name=FU,size=10,color='0563C1',underline='single')
    for i,r in enumerate(F,5):
        for j,c in enumerate(cols,1):
            v=r.get(c)
            if v is None:continue
            if c in('area','area_financiera'):v={'municipal':'Municipal','salud':'Salud','educacion':'Educación','consolidado':'Consolidado'}.get(v,v)
            if isinstance(v,str):
                v=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',v)
                if v[:1] in '=+-@' and not re.match(r'^[-+][\d$.,\s%]+$',v):v="'"+v
            x=S.cell(i,j,v);x.font=f1
            if c=='url':x.value='Abrir';x.hyperlink=v;x.font=fl
            elif c.startswith('url_'):x.hyperlink=v;x.font=fl
            elif isinstance(v,(int,float)) and not re.search(r'anio|pagina|^eje$|^num$|codigo_http',c):x.number_format='#,##0' if float(v).is_integer() else '#,##0.00'
    S.freeze_panes=S.cell(5,min(3,len(cols)));S.auto_filter.ref=f'A4:{L(len(cols))}{max(5,len(F)+4)}';S.sheet_view.showGridLines=False
    return S
def libro():
    W=Workbook();W.remove(W.active);return W
OBS=['id_observacion','anio_gestion','direccion','area_financiera','codigo','indicador','nombre_original','valor_original','valor_numerico','unidad','valor_clp_nominal','valor_clp_real_2025','lugar','unidad_historica','eje','tipo_vinculo','id_documento','pagina_pdf','url','fragmento_respaldo','nivel_confianza','metodo','comparabilidad','observaciones']
CORTA=[c for c in OBS if c not in('tipo_vinculo','metodo','comparabilidad','unidad_historica','eje')]
conurl=lambda F:[dict(r,url=url(r['id_documento'],r.get('pagina_pdf'))) for r in F]
SER=q('''select s.codigo,v.variable indicador,s.area,s.anio,o.valor_numerico valor,v.unidad,o.valor_clp_real_2025 pesos_2025,o.nivel_confianza nivel,o.id_documento,o.pagina_pdf,s.nota from "11_series_referencia" s join "10_observaciones" o using(id_observacion) join "09_diccionario_variables" v on v.codigo=s.codigo order by 1,3,4''')
def ancha(W,n,F):
    G=collections.OrderedDict()
    for r in F:G.setdefault((r['codigo'],r['indicador'],r['area'],r['unidad']),{})[r['anio']]=r['valor']
    S=hoja(W,n,[dict(codigo=k[0],indicador=k[1],area=k[2],unidad=k[3],**{str(a):v.get(a) for a in range(2010,2026)}) for k,v in G.items()],['codigo','indicador','area','unidad']+[str(a) for a in range(2010,2026)],'Un dato de referencia por año. La celda vacía significa sin dato, no cero. Montos en pesos de cada año.')
    S.freeze_panes='E5'
    for j in range(5,21):S.column_dimensions[L(j)].width=17
    return S
def grafico(S,T,filas,tit,pos,eje):
    g=LineChart();g.title=tit;g.height=8;g.width=20;g.y_axis.title=eje;g.x_axis.delete=False;g.y_axis.delete=False;g.y_axis.number_format='#,##0';g.display_blanks='gap'
    for f in filas:
        g.add_data(Reference(T,min_col=2,max_col=18,min_row=f),from_rows=True,titles_from_data=True)
    g.set_categories(Reference(T,min_col=3,max_col=18,min_row=4))
    for s,c in zip(g.series,('1F3864','C55A11')):s.graphicalProperties.line.solidFill=c;s.graphicalProperties.line.width=22000;s.smooth=False;s.marker.symbol='circle';s.marker.size=6;s.marker.graphicalProperties.solidFill=c
    g.legend.position='b';S.add_chart(g,pos)
def maestra():
    W=libro();I=W.create_sheet('00_Indice');D=[]
    def H(n,F,cols=None,sub=''):hoja(W,n,F,cols,sub);D.append((n,len(F),sub))
    H('01_Documentos',list(DOCS.values()),None,'Inventario de documentos leídos, con dirección de descarga y huella SHA-256.')
    ancha(W,'02_Series_anuales',SER);D.append(('02_Series_anuales',len({(r['codigo'],r['area']) for r in SER}),'Una fila por indicador y área, con los años en columnas.'))
    H('03_Series_con_fuente',[dict(r,url=url(r['id_documento'],r['pagina_pdf'])) for r in SER],None,'Las mismas series, una fila por dato, con documento y página.')
    H('04_Direcciones',q('select * from "03_direcciones"'),None,'Direcciones municipales normalizadas.')
    H('05_Unidades_historicas',q('select * from "04_unidades_historicas"'),None,'Nombres de cada unidad según los documentos y su equivalencia propuesta.')
    H('06_Programas',q('select * from "05_programas"'),None,'Programas identificados, sin repetir.');H('07_Programas_por_anio',conurl(q('select * from "06_programas_menciones"')),None,'Cada mención anual de un programa.')
    H('08_Proyectos',q('select * from "07_proyectos"'),None,'Banco de proyectos. No sume los montos: un mismo proyecto puede informar varios valores.');H('09_Proyectos_estados',conurl(q('select * from "08_proyectos_estados"')),None,'Estado y monto informados cada año.')
    H('10_Observaciones',conurl(q('select * from "10_observaciones"')),OBS,'Tabla maestra. Cada fila es una cifra con su página.');H('11_Diccionario',q('select * from "09_diccionario_variables"'),None,'Definición de cada variable.')
    for r in C.execute("select name from sqlite_master where type='view' order by name").fetchall():
        n=r[0];H(n[:3]+n[3:].capitalize(),conurl(q(f'select * from "{n}"')),CORTA)
    for a,b,s in(('34_Convenios','34_convenios','Convenios informados.'),('35_Hitos','35_hitos','Hechos con fecha.'),('36_PLADECO_objetivos','36_pladeco_objetivos','Objetivos del PLADECO 2025-2035.')):
        F=q(f'select * from "{b}"');H(a,conurl(F) if F and 'id_documento' in F[0] else F,None,s)
    H('37_Vinculos_PLADECO',VIN,None,'Relación temática. No significa cumplimiento retroactivo del plan.');H('38_Inconsistencias',q('select * from "38_inconsistencias"'),None,'Diferencias entre documentos o dentro de uno mismo. Ambos valores se conservan.');H('39_Datos_faltantes',q('select * from "39_datos_faltantes"'),None,'Situación de cada serie por año.')
    H('40_IPC',q('select * from "41_ipc"'),None,'Factores para llevar pesos de cada año a pesos de 2025.')
    M=W.create_sheet('41_Metodologia')
    for i,t in enumerate(METODO,1):
        c=M.cell(i,1,t);c.font=Font(name=FU,size=14 if i==1 else 10,bold=i==1,color=AZ if i==1 else '000000');c.alignment=Alignment(wrap_text=True,vertical='top')
    M.column_dimensions['A'].width=120;D.append(('41_Metodologia',len(METODO),'Reglas de lectura y límites.'))
    P=W.create_sheet('42_Graficos');P.sheet_view.showGridLines=False;P['A1']='Gráficos';P['A1'].font=Font(name=FU,size=14,bold=True,color=AZ);P['A2']='Los años sin dato quedan en blanco. Fuente: cuentas públicas de la Municipalidad de Rengo.';P['A2'].font=Font(name=FU,size=9)
    T=W.create_sheet('43_Datos_graficos');T['A1']='Datos de los gráficos';T.append([]);T.append([]);T.append(['Código','Serie']+list(range(2010,2026)))
    val={(r['codigo'],r['area'],r['anio']):r for r in SER}
    for c,a,n,rl in(('FIN_003','municipal','Ingresos percibidos',1),('FIN_004','municipal','Gastos devengados',1),('SAL_001',None,'Población inscrita en salud',0),('EDU_001',None,'Matrícula municipal',0),('TRA_001',None,'Permisos de circulación',0),('EDU_009',None,'Estudiantes en integración',0)):
        T.append([c,n]+[(lambda r:None if not r else round(r['pesos_2025']/1e6) if rl and r['pesos_2025'] else r['valor'])(val.get((c,a,y))) for y in range(2010,2026)])
    for r in T.iter_rows():
        for c in r:c.font=Font(name=FU,size=10,bold=c.row==4);c.number_format='#,##0' if c.row>4 else '0'
    T.column_dimensions['B'].width=34
    grafico(P,T,(5,6),'Ingresos y gastos municipales (millones de pesos de 2025)','A4','Millones de pesos de 2025');grafico(P,T,(7,),'Población inscrita en salud municipal','A22','Personas');grafico(P,T,(8,),'Matrícula municipal','L4','Estudiantes');grafico(P,T,(9,),'Permisos de circulación otorgados','L22','Permisos')
    D+= [('42_Graficos',4,'Gráficos de las series principales.'),('43_Datos_graficos',6,'Valores usados en los gráficos.')]
    I.sheet_view.showGridLines=False;I['A1']='Base histórica de la gestión municipal de Rengo, 2010-2025';I['A1'].font=Font(name=FU,size=16,bold=True,color=AZ);I['A2']='Elaborada a partir de las cuentas públicas de la Municipalidad de Rengo. Incluye la cuenta de 2007 como antecedente.';I['A2'].font=Font(name=FU,size=10)
    for j,t in enumerate(('Hoja','Registros','Contenido'),1):
        c=I.cell(4,j,t);c.font=Font(name=FU,size=10,bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor=AZ)
    for i,(n,k,s) in enumerate(D,5):
        c=I.cell(i,1,n[:31].replace('_',' '));c.hyperlink=f"#'{n[:31]}'!A1";c.font=Font(name=FU,size=10,color='0563C1',underline='single');c=I.cell(i,2,k);c.number_format='#,##0';c.font=Font(name=FU,size=10);I.cell(i,3,s).font=Font(name=FU,size=10)
    for a,b in(('A',38),('B',12),('C',90)):I.column_dimensions[a].width=b
    I.freeze_panes='A5';W.save(BD/'Base_Historica_Gestion_Municipal_Rengo_2010_2025.xlsx')
METODO=['Metodología','Cada cifra se tomó de una página concreta. El programa comprueba que el número y el texto de respaldo estén en esa página; si no están, el registro se rechaza.','Nivel A: valor explícito y comprobado en la imagen de la página. Nivel B: valor explícito en el texto o la tabla, con página. Nivel C: valor leído por reconocimiento de caracteres. Nivel D: valor ambiguo, con unidad dudosa o interpretada. El portal muestra A y B, salvo una excepción señalada: los ingresos municipales de 2010.','M$ se leyó como miles de pesos y MM$ como millones, según la convención comprobada en cada documento.','Los pesos de 2025 usan el IPC oficial: promedio anual para ingresos y gastos, diciembre para saldos, deuda y patrimonio.','Una celda vacía es un dato que no se encontró. No equivale a cero.','Los proyectos se agruparon por nombre, código BIP y lugar. Los montos de un proyecto no se suman entre años.','La relación con el PLADECO 2025-2035 es temática. No indica que una acción anterior haya cumplido el plan.','Cuando dos documentos difieren, se conservan ambos valores y se registra la diferencia.','No se encontró la cuenta pública de la gestión 2012, ni los resúmenes de 2020 y 2025. Los datos de 2012 provienen de cuentas posteriores.','La copia completa de 2023 proviene de la carpeta del equipo municipal y la de 2024 de una copia archivada del sitio municipal. Conviene que la municipalidad las confirme.','No se registraron RUT, domicilios, teléfonos, datos de salud ni nombres de personas beneficiarias.']
OBJ={o['id_objetivo']:o['objetivo'] for o in q('select * from "36_pladeco_objetivos"')}
VIN=[]
for t,s in(('Indicador','select indicador nombre,direccion,eje,id_objetivo,tipo_vinculo,count(*) registros,min(anio_gestion) primer_anio,max(anio_gestion) ultimo_anio from "10_observaciones" where codigo is not null group by 1,2,3,4,5'),('Proyecto','select nombre,direccion,eje,id_objetivo,tipo_vinculo,menciones registros,primer_anio,ultimo_anio from "07_proyectos"'),('Programa','select programa nombre,direccion,eje,id_objetivo,tipo_vinculo,menciones registros,primer_anio,ultimo_anio from "05_programas"')):
    VIN+=[dict(tipo=t,nombre=r['nombre'],direccion=r['direccion'],eje=r['eje'],id_objetivo=r['id_objetivo'],objetivo=OBJ.get(r['id_objetivo']),tipo_vinculo=r['tipo_vinculo'],primer_anio=r['primer_anio'],ultimo_anio=r['ultimo_anio'],registros=r['registros'],alcance='Antecedente histórico. No indica cumplimiento del plan.') for r in q(s)]
def suelto(ruta,*H):
    W=libro()
    for n,F,cols,sub in H:hoja(W,n,F,cols,sub)
    W.save(ruta)
def v(n):return conurl(q(f'select * from "{n}"'))
def otros():
    suelto(R/'09_Metodologia/Diccionario_Variables.xlsx',('Variables',q('select * from "09_diccionario_variables"'),None,''),('Codigos_de_faltantes',[dict(codigo=a,significado=b) for a,b in(('ND','No disponible'),('NR','No reportado en los documentos revisados'),('NA','No aplica'),('PV','Pendiente de verificar'),('INC','Incompleto: hay cifras parciales o de otra definición'),('ILEG','Ilegible en la copia'),('DOC','Documento no recuperado'),('CERO','El documento informa cero'))],None,''),('Niveles',[dict(nivel=x[6],descripcion=x) for x in ('Nivel A: valor explícito y comprobado en la imagen','Nivel B: valor explícito en texto o tabla, con página','Nivel C: reconocimiento de caracteres','Nivel D: ambiguo o interpretado')],None,''))
    suelto(R/'09_Metodologia/Catalogo_Direcciones_Historicas.xlsx',('Direcciones',q('select * from "03_direcciones"'),None,''),('Unidades_historicas',conurl(q('select * from "04_unidades_historicas"')),None,'La equivalencia es una propuesta y requiere confirmación municipal.'))
    suelto(BD/'Banco_Historico_Proyectos.xlsx',('Proyectos',q('select * from "07_proyectos"'),None,'No sume los montos entre proyectos ni entre años.'),('Estados_por_anio',conurl(q('select * from "08_proyectos_estados"')),None,''))
    fin=[r for r in SER if r['codigo'].startswith('FIN')]
    W=libro();ancha(W,'Series',fin);hoja(W,'Series_con_fuente',fin);[hoja(W,n,v(k),CORTA) for n,k in(('Presupuesto','12_finanzas_presupuesto'),('Ingresos','13_finanzas_ingresos'),('Gastos','14_finanzas_gastos'),('Resultado_y_deuda','15_finanzas_resultado_deuda'))];hoja(W,'IPC',q('select * from "41_ipc"'));W.save(BD/'Base_Historica_Finanzas.xlsx')
    suelto(BD/'Base_Historica_Inversion_Publica.xlsx',('Inversion_informada',v('16_inversion_publica'),CORTA,'Los totales de inversión usan definiciones distintas cada año. No forman una serie.'),('Proyectos_con_monto',conurl(q('select * from "08_proyectos_estados" where monto_clp is not null')),None,'Un mismo proyecto puede aparecer en varios años.'))
    suelto(BD/'Base_Historica_DIDECO.xlsx',*[(n,v(k),CORTA,'') for n,k in(('DIDECO_completo','17_desarrollo_comunitario'),('Ayudas_y_subsidios','18_ayudas_y_subsidios'),('Organizaciones','19_organizaciones_y_participacion'),('Mayores_discapacidad_infancia','20_personas_mayores_discapacidad_infancia'),('Vivienda','21_vivienda'),('Cultura_deporte_biblioteca','22_cultura_deporte_biblioteca'))],('Programas',q('''select * from "05_programas" where direccion='DIDECO' '''),None,''))
    suelto(BD/'Base_Historica_Indicadores_Sectoriales.xlsx',*[(n,v(k),CORTA,'') for n,k in(('Salud','28_salud'),('Educacion','29_educacion'),('Obras','24_obras_y_edificacion'),('Transito','25_transito'),('Seguridad','26_seguridad_y_emergencias'),('Aseo_y_ambiente','27_aseo_y_medio_ambiente'),('Desarrollo_economico','23_desarrollo_economico'),('Innovacion','33_innovacion_y_transparencia'),('Control_y_juzgado','32_control_juridica_juzgado'))])
    suelto(BD/'Matriz_Vinculacion_PLADECO.xlsx',('Vinculos',VIN,None,'Relación temática. No indica cumplimiento del plan.'),('Objetivos',q('select * from "36_pladeco_objetivos"'),None,''),('Acciones',q('select * from "37_pladeco_acciones"'),None,''))
    suelto(R/'10_Control_de_Calidad/Registro_Inconsistencias.xlsx',('Inconsistencias',q('select * from "38_inconsistencias"'),None,'Ambos valores se conservan.'),('Registros_rechazados',q('select * from "43_registros_rechazados"'),None,'Lecturas que no pasaron la comprobación contra la página.'))
    suelto(R/'10_Control_de_Calidad/Matriz_Datos_Faltantes.xlsx',('Faltantes',q('select * from "39_datos_faltantes"'),None,''))
    suelto(R/'07_Bases_de_Datos/Inventario_Cuentas_Publicas_Rengo.xlsx',('Inventario',list(DOCS.values()),None,''))
    (BD/'Inventario_Cuentas_Publicas_Rengo.json').write_text(json.dumps(list(DOCS.values()),ensure_ascii=False,indent=1))
def acsv(p,F):
    if not F:return
    p.parent.mkdir(parents=True,exist_ok=True)
    with open(p,'w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,list(F[0]),delimiter=';');w.writeheader();w.writerows(F)
def csvs():
    O=conurl(q('select * from "10_observaciones"'));acsv(BD/'Base_Maestra_Longitudinal.csv',O);acsv(BD/'Inventario_Cuentas_Publicas_Rengo.csv',list(DOCS.values()));acsv(BD/'csv/series_anuales.csv',SER)
    for k in('direccion','anio_gestion','eje'):
        G=collections.defaultdict(list)
        for o in O:
            if o[k] is not None:G[o[k]].append(o)
        for a,F in G.items():acsv(BD/'csv'/f"por_{k.replace('anio_gestion','anio')}"/f'{a}.csv',F)
    T={t['id_territorio']:t for t in q('select * from "42_territorios"')};F=[]
    for p in q('select * from "07_proyectos" where id_territorio is not null'):
        t=T.get(p['id_territorio'])
        if t and t['latitud']:F.append(dict(type='Feature',geometry=dict(type='Point',coordinates=[t['longitud'],t['latitud']]),properties=dict(p,localidad=t['localidad'],aviso='El punto es el centro de la localidad, no la ubicación de la obra.')))
    (R/'08_Cartografia/Base_Territorial_Historica.geojson').write_text(json.dumps(dict(type='FeatureCollection',name='Proyectos históricos por localidad',features=F),ensure_ascii=False));print('geojson',len(F))
if __name__=='__main__':csvs();otros();maestra()
