#!/usr/bin/env python3
"""Revisión de los registros por dirección municipal, en una planilla de diez hojas.
  python3 validacion.py exportar            escribe una planilla por dirección en 17_Validacion_PLADECO/para_revisar
  python3 validacion.py revisar ARCHIVO…    muestra qué cambiaría, sin guardar nada
  python3 validacion.py importar ARCHIVO…   comprueba códigos y cambios, y guarda las decisiones en validaciones.json, con historial
  python3 validacion.py prueba              comprueba el ciclo completo con una copia temporal, sin tocar la base
Solo una planilla con decisión, unidad que revisa y fecha sube un registro al nivel A. Nada sube solo. El portal no tiene controles para validar."""
import json,re,sys,datetime,collections,tempfile,hashlib,sqlite3
from pathlib import Path
import clasificar as K, exportar_portal as X
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment,Protection
from openpyxl.worksheet.datavalidation import DataValidation
R=K.R;V=R/'17_Validacion_PLADECO';F=R/'07_Bases_de_Datos/validaciones.json'
J=json.loads((R/'07_Bases_de_Datos/intermedio.json').read_text());AC=json.loads((R/'07_Bases_de_Datos/pladeco_acciones.json').read_text())
EJ={1:'Cultura, Turismo, Deportes, Recreación y Bienestar Social (Salud)',2:'Desarrollo Económico Comunal',3:'Educación y Capacitación para el Desarrollo Humano',4:'Desarrollo Urbano, Vivienda, Infraestructura, Vialidad y Medio Ambiente',5:'Seguridad Pública y Gestión de Riesgos y Emergencias',6:'Innovación, Modernización y Optimización de la Gestión Municipal'}
OBJ={o['id_objetivo']:o['objetivo'] for o in J['objetivos']};DIR={d['codigo']:d['direccion'] for d in X.q('select * from "03_direcciones"')}
NV={'Correspondencia funcional verificada':'B','Coincidencia temática':'C'};MET={'B':'La unidad que informa cumple esa función en el plan','C':'Palabras del registro que coinciden con el objetivo','D':'Solo coincide el eje de la dirección'}
CON={'B':'Media','C':'Baja','D':'Muy baja'}
DEC=['Confirmar','Corregir','Rechazar asociación','Requiere antecedentes']
# nombres con que consistencia.py y clasificar.py leen la relación con el plan
REL={'Confirmar':'Confirmar','Corregir':'Cambiar de eje u objetivo','Rechazar asociación':'Sin relación con el plan','Requiere antecedentes':'No se puede determinar'}
ED=['DECISIÓN','Valor corregido','Justificación','Fuente adicional','Fecha de revisión (AAAA-MM-DD)','Unidad responsable'];CTL='Control (no cambiar)'
VAC=K.VACIO|set('rengo municipal municipales comunal comuna programa programas proyecto total monto cantidad numero anual personas mejoramiento construccion plan desarrollo gestion nuevo nueva apoyo sistema'.split())
raiz=lambda t:{re.sub(r'(ciones|cion|es|s|a|o)$','',w):w for w in K.nor(t).split() if len(w)>4 and w not in VAC}
AW=[(a,raiz(a['accion']),raiz(a['accion']+' '+a['que']+' '+a['programa'])) for a in AC]
def accion(t,e):
    """La acción del mismo eje que comparte más palabras. Exige dos palabras y que al menos una esté en el nombre de la acción."""
    w=raiz(t);m=None
    for a,n,q in AW:
        if a['eje']!=e:continue
        c=set(w)&set(q);k=len(c)+len(set(w)&set(n))
        if len(c)>=2 and set(w)&set(n) and (not m or k>m[0]):m=(k,a,[w[x] for x in c])
    return ('Acción %d: %s'%(m[1]['num'],m[1]['accion']),', '.join(sorted(m[2]))) if m else ('','')
def filas():
    """Todo registro con eje sugerido, de cualquier nivel. Los datos de confianza C y D no se incluyen porque no se publican."""
    G=collections.defaultdict(list);DO={d['id_documento']:d['nombre_normalizado'].replace('_',' ').replace('.pdf','') for d in J['inv']};pe=collections.defaultdict(list);pm=collections.defaultdict(list)
    for e in J['estados']:pe[e['id_proyecto']].append(e)
    for m in J['progm']:pm[m['id_programa']].append(m)
    def f(i,t,n,a,o,tx,d,p):
        if not o['eje']:return
        v=NV.get(o['tipo_vinculo'],'D');ac,pc=accion(n+' '+(tx or ''),o['eje']);G[o['direccion'] or 'SIN'].append([i,t,n,a,v,'%d. %s'%(o['eje'],EJ[o['eje']]),OBJ.get(o['id_objetivo'],''),ac,pc,MET[v],(tx or '')[:220],DO.get(d,d),p,CON[v],None,None,None,None,None,None])
    for p in J['proy']:
        e=pe[p['id_proyecto']][-1];s=X.SEG.search(p['nombre']);f(p['id_proyecto'],'Proyecto',X.reserva(p['nombre']) if s else p['nombre'],e['anio'],p,'' if s else e['fragmento_respaldo'],e['id_documento'],e['pagina_pdf'])
    for p in J['prog']:
        m=pm[p['id_programa']][-1];f(p['id_programa'],'Programa',p['programa'],m['anio'],p,m['fragmento_respaldo'],m['id_documento'],m['pagina_pdf'])
    for o in J['obs']:
        if o['nivel_confianza'] in 'AB':f(o['id_observacion'],'Dato',o['nombre_original'],o['anio_gestion'],o,o['fragmento_respaldo'],o['id_documento'],o['pagina_pdf'])
    return G
def otras():
    """Las demás hojas, por dirección. Cada fila parte con el código del registro."""
    c=sqlite3.connect(R/'07_Bases_de_Datos/Base_Historica_Rengo.sqlite');c.row_factory=sqlite3.Row;q=lambda s:[dict(r) for r in c.execute(s)];H=collections.defaultdict(lambda:collections.defaultdict(list))
    DO={d['id_documento']:d for d in q('select * from "01_documentos"')};nd=lambda d:DO[d]['nombre_normalizado'].replace('_',' ').replace('.pdf','') if d in DO else d
    LO={t['id_territorio']:t['localidad'] for t in q('select * from "42_territorios"')};s_=lambda n:bool(X.SEG.search(n or ''))
    for r in q('select s.codigo,s.anio,s.area,s.nota,o.*,v.variable from "11_series_referencia" s join "10_observaciones" o using(id_observacion) left join "09_diccionario_variables" v on v.codigo=s.codigo order by s.codigo,s.anio'):
        H[r['direccion'] or 'SIN']['Indicadores'].append(['SER-%s-%s-%s'%(r['codigo'],r['area'] or 'x',r['anio']),r['variable'] or r['indicador'],r['area'] or '',r['anio'],r['valor_original'],r['valor_clp_nominal'] if r['valor_clp_nominal'] is not None else r['valor_numerico'],r['unidad'],nd(r['id_documento']),r['pagina_pdf'],r['nivel_confianza'],(r['fragmento_respaldo'] or '')[:220]])
    dp={}
    for r in q('select p.*,u.precision,u.nivel,u.alcance,u.nombre_en_la_fuente,u.metodo,u.confianza,u.territorios from "07_proyectos" p left join "22_ubicacion_proyectos" u using(id_proyecto) order by p.primer_anio desc'):
        k=r['direccion'] or 'SIN';dp[r['id_proyecto']]=k;s=s_(r['nombre']);n=X.reserva(r['nombre']) if s else r['nombre'];t=[x.split(':')[0] for x in (r['territorios'] or '').split()]
        H[k]['Proyectos'].append([r['id_proyecto'],n,r['bip'],r['primer_anio'],r['ultimo_anio'],r['ultimo_estado'],r['fuente_financiamiento'],r['monto_minimo_informado'],r['monto_maximo_informado'],r['menciones']])
        H[k]['Localidades'].append(['LUG-'+r['id_proyecto'][4:],n,'' if s else r['lugar'],'Reservado' if s else ', '.join(LO.get(x,x.replace('uv-','Unidad vecinal ').upper().replace('UNIDAD VECINAL','Unidad vecinal')) for x in t),r['alcance'],'%d. %s'%(r['nivel'],r['precision']),'' if s else r['nombre_en_la_fuente'],r['metodo'] or '',r['confianza'] or '','' if s or t else pista(r['nombre'])])
    AL={a['id_programa']:a for a in q('select * from "24_alcance_programas"')}
    for r in q('select * from "05_programas" order by programa'):
        a=AL.get(r['id_programa'],{});H[r['direccion'] or 'SIN']['Programas'].append([r['id_programa'],r['programa'],r['anios'],a.get('categoria',''),', '.join(LO.get(x,x) for x in (a.get('localidades') or '').split()),a.get('poblacion_objetivo','')])
    for r in q('select * from "20_control_diferencias"'):
        H[r['direccion'] or 'SIN']['Discrepancias'].append([r['id'],r['anio'],r['indicador'],r['valor_a'],nd(r['doc_a']),r['pag_a'],r['valor_b'],nd(r['doc_b']),r['pag_b'],r['dif_abs'],r['dif_pct'],r['unidad'],r['causa'],r['justificacion'],r['estado']])
    for r in q('select * from "21_correspondencia_proyectos"'):
        H[dp.get(r['a'],'SIN')]['Duplicados'].append(['DUP-%s-%s'%(r['a'][4:],r['b'][4:]),r['a'],r['nombre_a'],r['anios_a'],r['b'],r['nombre_b'],r['anios_b'],r['tipo'],r['criterios'],r['similitud']])
    dd=[['DOC-'+d['id_documento'],nd(d['id_documento']),d['anio_gestion'],d['tipo_documento'],d['numero_paginas'],d['url_original'] or 'Sin enlace público',d['estado_revision']] for d in DO.values()]+[['DOC-FALTA-%d'%a,'Cuenta pública %d'%a,a,'No localizado','','','Falta encontrarlo'] for a in (2008,2009,2012)]
    for k in list(DIR)+['SIN']:H[k]['Documentos']=[list(x) for x in dd]
    c.close();return H
LUGP=re.compile(r"(?i)\b(villa|poblaci[oó]n|barrio|calle|avenida|av\.|pasaje|camino|sector|escuela|liceo|sede|plaza|parque|puente|cancha|multicancha|estadio|junta de vecinos)\s+((?:(?:de|del|la|las|los|el|san|santa|[A-ZÁÉÍÓÚÑ][\w°]+)\s*){1,5})")
def pista(n):
    """Nombre de lugar que aparece escrito y que el diccionario geográfico no conoce. No ubica nada: sirve para preguntar."""
    m=[x.group(0).strip() for x in LUGP.finditer(n or '') if re.search('[A-ZÁÉÍÓÚÑ]',re.sub(r'(?i)^\S+\s','',x.group(0))) and not re.search(r'(?i)\brengo$',x.group(0).strip())];return '; '.join(dict.fromkeys(m))
HO=[('Indicadores',['Código','Indicador','Área','Año','Valor en el documento','Valor en la base','Unidad','Documento','Página','Confianza','Texto de respaldo'],[24,40,12,8,20,18,14,34,8,10,46]),
 ('Proyectos',['Código','Proyecto','Código BIP','Primer año','Último año','Último estado informado','Fuente de recursos','Monto menor','Monto mayor','Menciones'],[18,60,14,8,8,18,24,16,16,10]),
 ('Programas',['Código','Programa','Años en las cuentas','Alcance propuesto','Localidades que nombra','Población objetivo'],[18,54,30,34,30,34]),
 ('Discrepancias',['Código','Año','Indicador','Valor A','Documento A','Página A','Valor B','Documento B','Página B','Diferencia','Diferencia %','Unidad','Causa propuesta','Por qué se propone','Estado'],[12,8,34,18,30,8,18,30,8,16,10,12,28,40,26]),
 ('Duplicados',['Código','Código A','Proyecto A','Años A','Código B','Proyecto B','Años B','Relación propuesta','En qué se basa','Parecido'],[26,18,44,12,18,44,12,28,44,10]),
 ('Localidades',['Código','Proyecto','Lugar según la cuenta','Dónde lo ubica el portal','Alcance','Precisión','Punto que se usa','Método','Confianza','Nombre de lugar sin ubicar'],[18,50,26,34,26,26,30,28,12,34]),
 ('Vinculación PLADECO',['Código','Tipo','Registro','Año','Nivel actual','Eje sugerido','Objetivo sugerido','Acción que podría relacionarse','Palabras que coinciden','Por qué se sugiere','Texto de respaldo','Documento','Página','Confianza de la sugerencia'],[20,10,46,7,8,24,40,40,24,30,46,34,8,12]),
 ('Documentos',['Código','Documento','Gestión','Tipo','Páginas','Enlace','Estado'],[18,46,10,20,10,50,24])]
CORR={'Indicadores':'cifra correcta','Proyectos':'nombre, estado o monto correcto','Programas':'nombre o alcance correcto','Discrepancias':'cifra que vale','Duplicados':'relación correcta','Localidades':'localidad correcta','Vinculación PLADECO':'eje (1 a 6) o código del objetivo, por ejemplo 1.2','Documentos':'enlace o dato correcto'}
TOB=['Falta un registro','Error de escritura','Dato que no debe publicarse','Otra observación'];COB=['Código','Tipo de observación','Descripción','Año','Fuente adicional','Fecha de revisión (AAAA-MM-DD)','Unidad responsable']
sello=lambda h,r:hashlib.sha1((h+'|'+'|'.join('' if x is None else str(x) for x in r)).encode()).hexdigest()[:10]
def todo():
    H=otras();F_=filas()
    for k in list(DIR)+['SIN']:
        l=sorted(F_.get(k,[]),key=lambda r:({'Proyecto':0,'Programa':1,'Dato':2}[r[1]],'DCB'.index(r[4]),-(r[3] or 0)));H[k]['Vinculación PLADECO']=[r[:14] for r in l]
    return H
def lee():
    d=json.loads(F.read_text()) if F.exists() else {};d.setdefault('decisiones',{});d.setdefault('historial',[]);d.setdefault('hojas',{});d.setdefault('observaciones',[]);return d
def exportar(des=None,H=None):
    des=Path(des or V/'para_revisar');des.mkdir(parents=True,exist_ok=True);n=0;res=[];H=H or todo();d=lee()
    az=PatternFill('solid',fgColor='102D4A');am=PatternFill('solid',fgColor='FFF6DB');lib=Protection(locked=False);bl=Font(bold=True,color='FFFFFF');aj=Alignment(wrap_text=True,vertical='center');li=lambda c:"'"+c if isinstance(c,str) and c[:1] in '=+@' else c
    def protege(s):
        s.protection.sheet=True;s.protection.autoFilter=False;s.protection.formatColumns=False;s.protection.formatRows=False
    for k in list(DIR)+['SIN']:
        wb=Workbook();w=wb.active;w.title='Instrucciones';T={h:H[k][h] for h,_,_ in HO}
        for r in [['Revisión de los registros del Observatorio Histórico'],[DIR.get(k,'Registros sin dirección asignada')],[''],['1. Revise cada hoja. Solo se pueden escribir las columnas amarillas.'],['2. En «Decisión» elija Confirmar, Corregir, Rechazar asociación o Requiere antecedentes. Una fila sin decisión queda pendiente.'],['3. Si elige Corregir, escriba el dato correcto en «Valor corregido» y explique por qué en «Justificación».'],['4. Indique siempre la fecha y la unidad responsable. Sin esos dos datos la decisión no se incorpora.'],['5. No escriba nombres de personas, RUT, correos ni teléfonos.'],['6. En «Discrepancias», Confirmar significa que la causa propuesta es correcta. En «Duplicados», que la relación propuesta es correcta.'],['7. En «Vinculación PLADECO», Confirmar significa que el registro es un antecedente del eje y objetivo sugeridos. No cuenta como cumplimiento del plan.'],['8. En «Localidades», la última columna azul muestra nombres de lugar que el portal no pudo ubicar.'],['9. Use la hoja «Observaciones» para lo que falte. No cambie las columnas «Código» ni «Control».'],['10. Devuelva el archivo a la Secretaría Comunal de Planificación.'],[''],['Contenido de esta planilla']]+[['   %s: %s'%(h,format(len(T[h]),',').replace(',','.'))] for h in T]:w.append(r)
        w['A1'].font=Font(bold=True,size=14);w['A2'].font=Font(bold=True,size=12);w['A15'].font=Font(bold=True);w.column_dimensions['A'].width=120;protege(w)
        for h,cab,an in HO:
            l=T[h];s=wb.create_sheet(h);s.append(cab+ED+[CTL]);m=len(cab);N=len(l)+1;ya=d['decisiones'] if h=='Vinculación PLADECO' else d['hojas'].get(h,{})
            for r in l:
                q=ya.get(r[0]);e=[None]*6
                if q:e=[{v:x for x,v in REL.items()}.get(q['decision'],q['decision']),q.get('objetivo') or q.get('eje') or q.get('valor'),q.get('obs') or q.get('justificacion'),q.get('fuente'),q['fecha'],q['unidad']]
                s.append([li(c) for c in r+e]+[sello(h,r)])
            for c in s[1]:c.font=bl;c.fill=az;c.alignment=aj
            for i,a in enumerate(an+[22,28,36,28,16,26,14]):s.column_dimensions[s.cell(1,i+1).column_letter].width=a
            for f_ in s.iter_rows(min_row=2,min_col=m+1,max_col=m+6):
                for c in f_:c.fill=am;c.protection=lib
            if l:
                L=lambda i:s.cell(1,m+i).column_letter
                v=DataValidation(type='list',formula1='"%s"'%','.join(DEC),allow_blank=True);v.error='Elija una opción de la lista';s.add_data_validation(v);v.add(f'{L(1)}2:{L(1)}{N}')
                v=DataValidation(type='textLength',operator='lessThanOrEqual',formula1='300',allow_blank=True,promptTitle='Valor corregido',prompt='Escriba: '+CORR[h],showInputMessage=True);s.add_data_validation(v);v.add(f'{L(2)}2:{L(2)}{N}')
            s.freeze_panes='C2';s.auto_filter.ref=f'A1:{s.cell(1,m+7).column_letter}{N}';protege(s)
        s=wb.create_sheet('Observaciones');s.append(COB)
        for i in range(1,101):s.append(['OBS-%s-%03d'%(k,i)])
        for c in s[1]:c.font=bl;c.fill=az;c.alignment=aj
        for i,a in enumerate([22,30,80,10,40,18,30]):s.column_dimensions[chr(65+i)].width=a
        for f_ in s.iter_rows(min_row=2,min_col=2,max_col=7):
            for c in f_:c.fill=am;c.protection=lib
        v=DataValidation(type='list',formula1='"%s"'%','.join(TOB),allow_blank=True);s.add_data_validation(v);v.add('B2:B101');s.freeze_panes='B2';protege(s)
        wb.save(des/f'Revision_PLADECO_{k}.xlsx');l=T['Vinculación PLADECO'];n+=sum(len(x) for x in T.values());c=collections.Counter(r[4] for r in l);dh=d['hojas'];ej=[[sum(1 for r in l if r[5][:1]==str(e) and r[4]==v) for v in 'BCD']+[sum(1 for r in l if r[5][:1]==str(e) and r[0] in d['decisiones'])] for e in range(1,7)]
        res.append([k,DIR.get(k,'Sin dirección'),len(l),c['B'],c['C'],c['D'],sum(1 for r in l if r[7]),sum(1 for r in l if r[0] in d['decisiones']),[len(T[h]) for h,_,_ in HO],[sum(1 for r in T[h] if r[0] in (d['decisiones'] if h=='Vinculación PLADECO' else dh.get(h,{}))) for h,_,_ in HO],ej])
    if des.parent==V:(V/'matriz_por_direccion.json').write_text(json.dumps(res,ensure_ascii=False))
    print('planillas',len(res),'filas',n);return res
PRIV=re.compile(r'(?i)[\w.+-]+@[\w-]+\.\w+|\b\d{1,2}\.?\d{3}\.?\d{3}-[\dk]\b|\+?56 ?9 ?\d{4} ?\d{4}')
def importar(fs,dest=F,H=None,guarda=True):
    d=json.loads(dest.read_text()) if dest.exists() else {};d.setdefault('decisiones',{});d.setdefault('historial',[]);d.setdefault('hojas',{});d.setdefault('observaciones',[])
    H=H or todo();T=collections.Counter();mal=[];OBJC={re.search(r'[\d.]+\d',o).group(0):o for o in OBJ.values() if re.search(r'[\d.]+\d',o)}
    ID={(h,r[0]):r for k in H for h,_,_ in HO for r in H[k][h]};hoy=datetime.date.today().isoformat();fe_=lambda v:v.date().isoformat() if hasattr(v,'date') else str(v or '')[:10]
    def fecha_ok(f):
        try:return datetime.date.fromisoformat(f)<=datetime.date.today()
        except ValueError:return False
    for f in fs:
        wb=load_workbook(f,read_only=True,data_only=True);no=Path(f).name
        if not {h for h,_,_ in HO}<=set(wb.sheetnames):raise SystemExit(f'{f}: no es una planilla de revisión de diez hojas')
        for h,cab,_ in HO:
            it=wb[h].iter_rows(values_only=True);c=list(next(it));m=len(cab)
            if c[:m+7]!=cab+ED+[CTL]:raise SystemExit(f'{f}, hoja {h}: las columnas cambiaron')
            for r in it:
                r=list(r)+[None]*(m+7-len(r));de,va,ju,fu,fe,un=[x.strip() if isinstance(x,str) else x for x in r[m:m+6]];i=r[0]
                if not de:
                    if any((va,ju,fu,un)):mal.append([no,h,i,'falta la decisión']);T['rechazados']+=1
                    elif i:T['pendientes']+=1
                    continue
                fe=fe_(fe);b=ID.get((h,i));er='código desconocido' if not b else 'el registro cambió desde que se hizo la planilla' if sello(h,b)!=r[m+6] else 'decisión fuera de la lista' if de not in DEC else 'falta la unidad responsable' if not un else 'fecha ausente o no válida' if not fecha_ok(fe) else 'falta el valor corregido' if de=='Corregir' and va in (None,'') else 'falta la justificación' if de in('Corregir','Rechazar asociación') and not ju else 'contiene un dato personal' if any(PRIV.search(str(x)) for x in (va,ju,fu,un) if x) else ''
                ej=ob=None
                if not er and h=='Vinculación PLADECO' and de=='Corregir':
                    s=str(va).strip()
                    if re.fullmatch('[1-6]',s):ej=int(s)
                    elif re.sub(r'(?i)^oe\s*','',s) in OBJC:ob=OBJC[re.sub(r'(?i)^oe\s*','',s)]
                    else:er='el valor corregido no es un eje ni un objetivo del plan'
                if er:mal.append([no,h,i,er]);T['rechazados']+=1;continue
                if h=='Vinculación PLADECO':g=d['decisiones'];q=dict(decision=REL[de],eje=ej,objetivo=ob,unidad=un,fecha=fe,obs=ju,fuente=fu)
                else:g=d['hojas'].setdefault(h,{});q=dict(decision=de,valor=va,justificacion=ju,fuente=fu,unidad=un,fecha=fe)
                if g.get(i)==q:T['sin cambio']+=1;continue
                d['historial'].append(dict(hoja=h,id=i,antes=g.get(i),ahora=q,archivo=no,cargado=hoy));g[i]=q;T['incorporados']+=1
        for r in list(wb['Observaciones'].iter_rows(min_row=2,values_only=True)):
            r=(list(r)+[None]*7)[:7]
            if not r[2]:continue
            q=dict(id=r[0],tipo=r[1],descripcion=r[2],anio=r[3],fuente=r[4],fecha=fe_(r[5]),unidad=r[6]);er='falta la unidad responsable' if not r[6] else 'fecha ausente o no válida' if not fecha_ok(q['fecha']) else 'contiene un dato personal' if PRIV.search(' '.join(str(x) for x in r if x)) else ''
            if er:mal.append([no,'Observaciones',r[0],er]);T['rechazados']+=1
            elif q in d['observaciones']:T['sin cambio']+=1
            else:d['observaciones'].append(q);T['incorporados']+=1
    if guarda:dest.write_text(json.dumps(d,ensure_ascii=False,indent=1))
    print(('Guardado. ' if guarda else 'Solo revisión, no se guardó nada. ')+str(dict(T)));[print('rechazado',*m) for m in mal[:40]];return T,mal
def prueba():
    t=Path(tempfile.mkdtemp());H=todo();exportar(t/'x/para_revisar',H);f=t/'x/para_revisar/Revision_PLADECO_TRANSITO.xlsx';wb=load_workbook(f);assert len(wb.sheetnames)==10
    def pon(h,n,*v):
        s=wb[h];m=len(next(c for a,c,_ in HO if a==h))
        for i,x in enumerate(v):s.cell(n,m+1+i).value=x
    U='Unidad de prueba';pon('Vinculación PLADECO',2,'Confirmar',None,None,None,'2026-12-30',U);pon('Vinculación PLADECO',3,'Corregir','4','Corresponde al eje 4',None,'2026-12-30',U);pon('Vinculación PLADECO',4,'Confirmar');pon('Vinculación PLADECO',5,'Quizás',None,None,None,'2026-12-30',U)
    pon('Proyectos',2,'Corregir',None,'x',None,'2026-12-30',U);pon('Proyectos',3,'Confirmar',None,None,None,'2031-01-01',U);pon('Proyectos',4,'Confirmar',None,'Llamar a persona@ejemplo.cl',None,'2026-12-30',U);wb['Proyectos']['B5']='Nombre alterado'
    pon('Localidades',2,'Rechazar asociación',None,'No está en ese lugar',None,'2026-12-30',U);wb['Proyectos']['A6']='PRY-inventado';pon('Proyectos',6,'Confirmar',None,None,None,'2026-12-30',U);o=wb['Observaciones'];o['B2'],o['C2'],o['F2'],o['G2']='Falta un registro','Prueba','2026-12-30',U;wb.save(f)
    a,m=importar([f],t/'v.json',H,False);assert not (t/'v.json').exists();a,m=importar([f],t/'v.json',H);b,_=importar([f],t/'v.json',H);assert a['incorporados']==4 and a['rechazados']==6 and b['sin cambio']==4 and b['incorporados']==0,(a,b);print('ciclo correcto: 4 incorporados, 6 rechazados por motivos distintos, y repetir la carga no duplica')
if __name__=='__main__':
    a=sys.argv[1:] or ['exportar'];{'exportar':lambda:exportar(),'importar':lambda:importar(a[1:]),'revisar':lambda:importar(a[1:],guarda=False),'prueba':prueba}[a[0]]()
