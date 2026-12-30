#!/usr/bin/env python3
"""Archivos de descarga del control de consistencia. Uso: python3 paquetes.py  (al final, después de exportar_portal.py, consistencia.py y validacion.py exportar)
Escribe en datos-abiertos/historico: planilla de control, ubicación en GeoJSON, base SQLite sin el texto de las páginas ni las lecturas dudosas, paquete CSV y JSON, y las planillas de revisión."""
import json,sqlite3,shutil,zipfile,tempfile,csv,io,collections
from pathlib import Path
import exportar_portal as X, geografia as GEO
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
R=X.R;D=X.D;S=X.S;C=json.loads((R/'07_Bases_de_Datos/control.json').read_text());K=json.loads((S/'control.json').read_text());P=json.loads((S/'proyectos.json').read_text());U=json.loads((S/'ubicacion.json').read_text())
AL=['Exclusivo de una localidad','Compartido entre localidades','Alcance comunal','Alcance regional','Sin ubicación identificada']
def hoja(wb,n,F,a=None):
    w=wb.create_sheet(n)
    for r in F:w.append([("'"+c if isinstance(c,str) and c[:1] in '=+@-' and not c[1:2].isdigit() else c) for c in r])
    for c in w[1]:c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='102D4A')
    for i,x in enumerate(a or [18]*len(F[0])):w.column_dimensions[w.cell(1,i+1).column_letter].width=x
    w.freeze_panes='A2'
LIM=['Los valores originales de las cuentas públicas no se modificaron.','Las causas de las diferencias son una propuesta hecha con reglas; solo las marcadas «Explicada» no requieren revisión.','Ningún proyecto parecido se unió.','Ninguna ubicación es la coordenada exacta de una obra: es la del recinto, la calle o la población que nombra el registro.','Los montos de un proyecto en distintos años no se suman.','Un registro ausente significa que no se encontró, no que sea cero.']
NOT=[['Fecha de los datos',K['fecha']],['Fuente','Cuentas públicas de la Municipalidad de Rengo, gestión 2007 y 2010 a 2025. Ubicación: OpenStreetMap (ODbL), Ministerio de Educación, Ministerio de Salud, MINVU, SUBDERE y Banco Integrado de Proyectos.'],['Método','Portal PLADECO, Observatorio histórico, sección Método y fuentes.'],['Reutilización','Se puede usar citando la fuente. Los datos de OpenStreetMap se rigen por la licencia ODbL.']]+[['Limitación',x] for x in LIM]+[['Código de ausencia','%s: %s'%x] for x in (('0','valor cero confirmado'),('SD','sin dato'),('SDOC','sin documento localizado'),('NA','no aplica'),('R','recuperado desde otra cuenta'),('P','pendiente de validación'),('OCR','lectura de documento dudosa'),('NC','no comparable'))]
def control():
    wb=Workbook();wb.remove(wb.active);hoja(wb,'Notas',[['Tema','Detalle']]+NOT,[24,120]);d=C['D'];k=[x for x in d[0] if x!='causa_ix']
    T=dict(id='Identificador',tipo='Tipo',anio='Año',codigo='Código',area='Área',indicador='Indicador',direccion='Dirección',doc_a='Documento A',pag_a='Página A',valor_a='Valor A',doc_b='Documento B',pag_b='Página B',valor_b='Valor B',nombre_b='Nombre en el documento B',dif_abs='Diferencia absoluta',dif_pct='Diferencia %',unidad='Unidad',motivo_sin_pct='Por qué no hay %',normal_a='Valor A en la unidad',normal_b='Valor B en la unidad',documentos_a='Documentos que dan A',documentos_b='Documentos que dan B',confianza='Confianza de la causa',causa='Posible causa',estado='Estado de revisión',valor_sel='Valor que usa la serie',justificacion='Justificación',evidencia='Evidencia',fecha_validacion='Fecha de validación')
    hoja(wb,'Diferencias',[[T[x] for x in k]]+[[x[y] for y in k] for x in d]);u=C['U'];k=[x for x in u[0] if x!='tipo_ix'];hoja(wb,'Proyectos parecidos',[['Proyecto A','Nombre A','Años A','Proyecto B','Nombre B','Años B','Relación propuesta','Criterios','Parecido del nombre','Estado','Decisión','Fecha']]+[[x[y] for y in k] for x in u],[14,50,12,14,50,12,30,50,12,22,16,14])
    hoja(wb,'Ubicación',[['Proyecto','Nombre','Precisión','Alcance','Latitud','Longitud','Nombre en la fuente','Fuente','Fecha de la fuente','Método','Confianza','Necesita revisión']]+[['PRY-'+p[0],p[1],K['niv'][str(p[23])],AL[p[24]],*((lambda q:[q[1],q[2],q[3],q[5],q[6],q[7],q[8],'Sí' if q[9] else 'No'])(U['p'][p[0]]) if p[0] in U['p'] else ['']*8)] for p in P],[14,60,30,28,11,11,34,36,14,34,10,10])
    G=json.loads((S/'programas.json').read_text())['prog'];hoja(wb,'Alcance de programas',[['Programa','Nombre','Categoría','Localidades que nombra','Población objetivo']]+[['PRG-'+p[7],p[0],K['catp'][K['prg'][p[7]][0]],', '.join(GEO.K.LOC[i]['n'] for i in K['prg'][p[7]][1]),', '.join(K['pob'][i] for i in K['prg'][p[7]][2])] for p in G],[14,60,40,40,40])
    hoja(wb,'Diccionario geográfico',[['Nombre','Otras formas de escribirlo','Tipo','Nivel','Latitud','Longitud','Unidad vecinal','Localidad','Fuente','Fecha']]+[[g[0],'; '.join(g[1]),*g[2:]] for g in U['dic']],[34,50,24,8,11,11,12,20,40,12]);wb.save(D/'Control_Consistencia.xlsx')
def geojson():
    F=[];I={p[0]:p for p in P}
    for i,q in U['p'].items():
        p=I[i];g=dict(type='Point',coordinates=[q[2],q[1]])
        if len(q)>10:g=dict(type='MultiLineString',coordinates=[[[b,a] for a,b in l] for l in U['calles'][q[10]]])
        F.append(dict(type='Feature',geometry=g,properties=dict(id='PRY-'+i,nombre=p[1],primer_anio=p[3],ultimo_anio=p[4],ultimo_estado=p[5],precision=K['niv'][str(q[0])],nombre_en_la_fuente=q[3],fuente=q[5],fecha_fuente=q[6],metodo=q[7],confianza=q[8],aviso='Ubicación del recinto, la calle o la población. No es la coordenada exacta de la obra.')))
    X.esc(D/'Ubicacion_Proyectos.geojson',dict(type='FeatureCollection',metadata={a:b for a,b in NOT[:4]},features=F))
LEE='\n'.join(['Base histórica de la gestión municipal de Rengo','']+['%s: %s'%tuple(x) for x in NOT])
def base():
    t=Path(tempfile.mkdtemp());f=t/'Base_Historica_Rengo.sqlite';shutil.copy(R/'07_Bases_de_Datos/Base_Historica_Rengo.sqlite',f);c=sqlite3.connect(f);tb=[x[0] for x in c.execute("select name from sqlite_master where type='table'")]
    # el texto completo de las páginas y el índice de búsqueda no se publican
    for x in ('busqueda','02_paginas'):
        if x in tb:c.execute(f'drop table "{x}"')
    tb=[x[0] for x in c.execute("select name from sqlite_master where type='table'")]
    c.execute('''delete from "10_observaciones" where nivel_confianza in ('C','D') and id_observacion not in (select id_observacion from "11_series_referencia")''');c.create_function('seg',1,lambda x:int(bool(X.SEG.search(x or ''))));c.create_function('res',1,X.reserva)
    for q,n in(('07_proyectos','nombre'),('08_proyectos_estados','nombre_en_documento')):
        cl={x[1] for x in c.execute(f'pragma table_info("{q}")')};c.execute(f'update "{q}" set '+','.join([f'"{n}"=res("{n}")']+[f'"{k}"=null' for k in('lugar','id_territorio','fragmento_respaldo') if k in cl])+f' where seg("{n}")')
    for q in [x for x in tb if x not in('07_proyectos','08_proyectos_estados')]:
        cl=[x[1] for x in c.execute(f'pragma table_info("{q}")')];oc=[k for k in cl if k in('fragmento_respaldo','evidencia','lugar','id_territorio','contexto','observaciones','nota')];tx=[k for k in cl if k in('nombre_original','indicador','nombre','programa','nombre_en_documento','materia','fragmento_respaldo','evidencia','nombre_b','nombre_distinto')]
        if oc and tx:c.execute(f'update "{q}" set '+','.join(f'"{k}"=null' for k in oc)+' where '+' or '.join(f'seg("{k}")' for k in tx))
    c.commit();c.execute('vacuum')
    with zipfile.ZipFile(D/'Base_Historica_SQLite.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:z.write(f,f.name);z.writestr('LEAME.txt',LEE);z.write(D/'Diccionario_Variables.xlsx','Diccionario_Variables.xlsx')
    with zipfile.ZipFile(D/'Base_Historica_CSV_JSON.zip','w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        z.writestr('LEAME.txt',LEE);z.write(D/'Diccionario_Variables.xlsx','Diccionario_Variables.xlsx')
        for q in sorted(x for x in tb if x!='02_paginas' and not x.startswith('sqlite')):
            cu=c.execute(f'select * from "{q}"');h=[x[0] for x in cu.description];F=cu.fetchall();s=io.StringIO();w=csv.writer(s);w.writerow(h);w.writerows(F);z.writestr(f'csv/{q}.csv','\ufeff'+s.getvalue());z.writestr(f'json/{q}.json',json.dumps([dict(zip(h,x)) for x in F],ensure_ascii=False))
    c.close();shutil.rmtree(t)
def revision():
    d=D/'revision';shutil.rmtree(d,ignore_errors=True);shutil.copytree(R/'17_Validacion_PLADECO/para_revisar',d,ignore=shutil.ignore_patterns('~*','.*'))
if __name__=='__main__':
    control();geojson();base();revision();L={str(f.relative_to(D)):f.stat().st_size for f in sorted(D.rglob('*')) if f.is_file() and f.name[0]!='.'};X.esc(S/'descargas.json',L)
    X.esc(S/'revision.json',json.loads((R/'17_Validacion_PLADECO/matriz_por_direccion.json').read_text()))
    shutil.rmtree(R/'14_Exportaciones_Portal',ignore_errors=True);shutil.copytree(S,R/'14_Exportaciones_Portal');print({k:v for k,v in L.items() if 'revision' not in k},sum(L.values()))
