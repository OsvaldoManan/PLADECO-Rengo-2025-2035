#!/usr/bin/env python3
"""Revisión de la relación con el PLADECO, por dirección municipal.
  python3 validacion.py exportar            escribe una planilla por dirección en 17_Validacion_PLADECO/para_revisar
  python3 validacion.py importar ARCHIVO…   lee planillas revisadas y guarda las decisiones en validaciones.json, con historial
  python3 validacion.py prueba              comprueba el ciclo completo con una copia temporal, sin tocar la base
Solo una planilla con decisión, unidad que revisa y fecha sube un registro al nivel A. Nada sube solo. El portal no tiene controles para validar."""
import json,re,sys,datetime,collections,tempfile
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
DEC=['Confirmar','Cambiar de eje u objetivo','Sin relación con el plan','No se puede determinar']
CAB=['Código','Tipo','Registro','Año','Nivel actual','Eje sugerido','Objetivo sugerido','Acción que podría relacionarse','Palabras que coinciden','Por qué se sugiere','Texto de respaldo','Documento','Página','Confianza de la sugerencia','DECISIÓN','Eje corregido (1 a 6)','Objetivo corregido','Unidad que revisa','Fecha de revisión (AAAA-MM-DD)','Observación']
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
def exportar(des=None):
    des=Path(des or V/'para_revisar');des.mkdir(parents=True,exist_ok=True);n=0;res=[]
    az=PatternFill('solid',fgColor='102D4A');am=PatternFill('solid',fgColor='FFF6DB');h=json.loads(F.read_text())['decisiones'] if F.exists() else {}
    for k,l in sorted(filas().items()):
        l.sort(key=lambda r:({'Proyecto':0,'Programa':1,'Dato':2}[r[1]],'DCB'.index(r[4]),-(r[3] or 0)));wb=Workbook();w=wb.active;w.title='Cómo revisar'
        for r in [['Revisión de la relación con el PLADECO 2025-2035'],[DIR.get(k,'Registros sin dirección')],['%d registros'%len(l)],[''],['1. Revise cada fila de la hoja «Registros». Las columnas amarillas son las que se completan.'],['2. En «Decisión» elija una opción de la lista. Si no elige ninguna, el registro queda pendiente.'],['3. «Confirmar» significa que el registro es un antecedente del eje y del objetivo sugeridos.'],['4. Indique la unidad que revisa y la fecha. Sin esos dos datos la decisión no se incorpora. No escriba nombres de personas.'],['5. Las actuaciones anteriores al plan son antecedentes. No se cuentan como cumplimiento.'],['6. No cambie la columna «Código»: es la que permite devolver la decisión a la base.'],['7. Devuelva el archivo a la Secretaría Comunal de Planificación.']]:w.append(r)
        w['A1'].font=Font(bold=True,size=14);w['A2'].font=Font(bold=True,size=12);w.column_dimensions['A'].width=110
        s=wb.create_sheet('Registros');s.append(CAB)
        for r in l:
            if r[0] in h:q=h[r[0]];r[14:20]=[q['decision'],q['eje'],q['objetivo'],q['unidad'],q['fecha'],q['obs']]
            s.append([("'"+c if isinstance(c,str) and c[:1] in '=+@' else c) for c in r])
        for c in s[1]:c.font=Font(bold=True,color='FFFFFF');c.fill=az;c.alignment=Alignment(wrap_text=True,vertical='center')
        for i,a in enumerate([20,10,46,7,8,24,40,40,24,30,46,34,8,12,22,11,34,24,16,30]):s.column_dimensions[chr(65+i)].width=a
        for fila in s.iter_rows(min_row=2,min_col=15,max_col=20):
            for c in fila:c.fill=am
        dv=DataValidation(type='list',formula1='"%s"'%','.join(DEC),allow_blank=True);dv.error='Elija una opción de la lista';s.add_data_validation(dv);dv.add(f'O2:O{len(l)+1}')
        ev=DataValidation(type='whole',operator='between',formula1='1',formula2='6',allow_blank=True);s.add_data_validation(ev);ev.add(f'P2:P{len(l)+1}')
        s.freeze_panes='D2';s.auto_filter.ref=f'A1:T{len(l)+1}';wb.save(des/f'Revision_PLADECO_{k}.xlsx');n+=len(l);c=collections.Counter(r[4] for r in l);res.append([k,DIR.get(k,'Sin dirección'),len(l),c['B'],c['C'],c['D'],sum(1 for r in l if r[7]),sum(1 for r in l if r[0] in h)])
    (des.parent/'matriz_por_direccion.json').write_text(json.dumps(res,ensure_ascii=False)) if des.parent==V else None
    print('planillas',len(res),'registros',n);return res
def importar(fs,dest=F):
    d=json.loads(dest.read_text()) if dest.exists() else dict(decisiones={},historial=[]);T=collections.Counter();ID={r[0]:r for l in filas().values() for r in l};mal=[]
    for f in fs:
        w=load_workbook(f,read_only=True,data_only=True)['Registros'];it=w.iter_rows(values_only=True);c=list(next(it))
        if c[:3]!=CAB[:3] or c[14]!='DECISIÓN':raise SystemExit(f'{f}: no es una planilla de revisión')
        for r in it:
            r=list(r)+[None]*(20-len(r))
            if not r[14]:T['pendientes']+=1;continue
            i,de,ej,ob,un,fe,obs=r[0],str(r[14]).strip(),r[15],r[16],str(r[17] or '').strip(),r[18],r[19];fe=fe.date().isoformat() if hasattr(fe,'date') else str(fe or '')[:10]
            er='código desconocido' if i not in ID else 'decisión fuera de la lista' if de not in DEC else 'falta la unidad que revisa' if not un else 'falta la fecha' if not re.fullmatch(r'\d{4}-\d\d-\d\d',fe) else 'falta el eje corregido' if de==DEC[1] and not ej and not ob else ''
            if er:mal.append([Path(f).name,i,er]);T['rechazados']+=1;continue
            q=dict(decision=de,eje=int(ej) if ej else None,objetivo=ob,unidad=un,fecha=fe,obs=obs)
            if d['decisiones'].get(i)==q:T['sin cambio']+=1;continue
            d['historial'].append(dict(id=i,antes=d['decisiones'].get(i),ahora=q,archivo=Path(f).name,cargado=datetime.date.today().isoformat()));d['decisiones'][i]=q;T['incorporados']+=1
    dest.write_text(json.dumps(d,ensure_ascii=False,indent=1));print(dict(T));[print('rechazado',*m) for m in mal[:30]];return T,mal
def prueba():
    t=Path(tempfile.mkdtemp());exportar(t/'x/para_revisar');f=t/'x/para_revisar/Revision_PLADECO_TRANSITO.xlsx' if (t/'x/para_revisar/Revision_PLADECO_TRANSITO.xlsx').exists() else next((t/'x/para_revisar').glob('*.xlsx'));wb=load_workbook(f);s=wb['Registros']
    s['O2'],s['R2'],s['S2']='Confirmar','Unidad de prueba','2026-12-30';s['O3']='Confirmar';s['O4'],s['R4'],s['S4']='Quizás','Unidad de prueba','2026-12-30';wb.save(f)
    a,m=importar([f],t/'v.json');b,_=importar([f],t/'v.json');assert a['incorporados']==1 and a['rechazados']==2 and b['sin cambio']==1 and b['incorporados']==0,(a,b);print('ciclo correcto: 1 incorporado, 2 rechazados, y repetir la carga no duplica')
if __name__=='__main__':
    a=sys.argv[1:] or ['exportar'];{'exportar':lambda:exportar(),'importar':lambda:importar(a[1:]),'prueba':prueba}[a[0]]()
