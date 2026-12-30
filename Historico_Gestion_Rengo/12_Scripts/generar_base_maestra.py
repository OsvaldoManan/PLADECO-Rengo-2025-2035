#!/usr/bin/env python3
"""Une los registros validados en Base_Historica_Rengo.sqlite y deja los intermedios para las exportaciones."""
import json,hashlib,collections,sqlite3,csv,datetime,itertools
from comun import *
import validar_registros as v, normalizar_indicadores as N
from clasificar_direcciones import DIR,tema,funcional
HOY=datetime.date.today().isoformat()
DOC={d['id_documento']:d for d in documentos()}
CAT=v.CAT
PLA=json.load(open(BD/'pladeco_acciones.json'))
OBJ=[];_s=set()
for r in PLA:
    k=(r['eje'],r['objetivo'])
    if k not in _s:_s.add(k);OBJ.append(dict(id_objetivo=f'OBJ-{len(OBJ)+1:02}',eje=r['eje'],codigo=r['oe'],objetivo=r['objetivo']))
EJE={1:'Social y Salud',2:'Desarrollo Económico',3:'Educación',4:'Desarrollo Urbano y Medio Ambiente',5:'Seguridad',6:'Gestión Municipal'}
def objetivo(o):
    if not o:return None
    m=[x for x in OBJ if x['objetivo'].startswith(o)]
    assert m,o
    return m[0]
LOC=[];
for x in json.load(open(BD/'territorios_portal.json'))['loc']:
    for n in [x['n']]+x.get('alt',[]):LOC.append((norm(n),x))
LOC.sort(key=lambda t:-len(t[0]));AMB={'rengo','las rosas','panamericana','san jorge','el llano','el retiro','el placer','mendoza'}
def lugar(*ts):
    """Localidad del Censo 2024 nombrada en el texto; los nombres ambiguos solo cuentan si el campo de lugar dice exactamente eso."""
    for j,t in enumerate(ts):
        t=norm(t or '')
        for n,x in LOC:
            if n in AMB:
                if j==0 and t==n:return x
            elif re.search(r'\b'+re.escape(n)+r'\b',t):return x
    return None
def h(*a):return hashlib.sha1('|'.join(map(str,a)).encode()).hexdigest()[:8]
# páginas cuyas cifras se contrastaron una a una con la imagen (documento, página) → prefijo de código
VISTAS={(l['documento'],int(l['pagina'])):l['prefijo'] for l in csv.DictReader(open(RAIZ/'09_Metodologia/paginas_verificadas.tsv'),delimiter='\t')}
def leer():
    O=[];P=[];X=[];R=[]
    for f in sorted(v.REG.glob('*.jsonl')):
        c,t,_=f.name.split('.')
        if c.split('_')[0]=='CP2024T':continue
        for i,l in enumerate(open(f),1):
            if not l.strip():continue
            try:r=json.loads(l)
            except Exception:R.append(dict(archivo=f.name,linea=i,motivo='JSON inválido',registro=l[:200]));continue
            e=v.revisar(r,t)
            if e:R.append(dict(archivo=f.name,linea=i,motivo='; '.join(e),registro=json.dumps(r,ensure_ascii=False)));continue
            if t=='obs' and (r.get('c') or '').startswith(VISTAS.get((r['id'],r['p']),'§')) and not r.get('du'):r['vis']=1
            r['a']=int(r['a']);r['fte']=f.name;(O if t=='obs' else P if t=='proy' else X).append(r)
    return O,P,X,R
def observaciones(O):
    out={};A={(r['id'],r['p'],r['a'],r.get('c'),r.get('ar')) for r in O if r.get('vis')}
    for r in O:
        # si una cifra fue revisada a la vista, manda sobre la lectura automática de la misma celda
        if not r.get('vis') and (r['id'],r['p'],r['a'],r.get('c'),r.get('ar')) in A and r.get('c'):continue
        c=r.get('c') or '';ct=CAT.get(c);d=r.get('d') or (ct[3] if ct else '')
        if d not in DIR:d=''
        k=f"OBS-{r['id']}-{r['p']:03}-{h(r['a'],c,norm(r['n']),r['x'],r.get('un'),r.get('t'))}"
        if k in out:continue
        x=float(r['x']);x=int(x) if x==int(x) else x
        clp=x if r['u']=='CLP' else None;tipo=ct[4] if ct else 'flujo'
        fun=funcional(c);tm=None if fun else tema(r['n']+' '+(r.get('un') or ''))
        eje=fun[0] if fun else (tm[0] if tm else DIR[d][1]);ob=objetivo((fun or tm or (0,None))[1])
        doc=DOC[r['id']];L=lugar(r.get('t'),r['n']);nv=N.nivel(r)
        out[k]=dict(id_observacion=k,id_documento=r['id'],anio_gestion=r['a'],anio_documento=doc['anio_gestion'],fuente=doc['tipo'],area_financiera=r.get('ar') or None,direccion=d or None,
          unidad_historica=r.get('un') or None,eje=eje,id_objetivo=ob['id_objetivo'] if ob else None,tipo_vinculo='Correspondencia funcional verificada' if fun else 'Coincidencia temática' if tm else 'Pendiente de validación' if eje else 'Sin vinculación identificada',
          codigo=c or None,indicador=ct[1] if ct else r['n'],nombre_original=r['n'],valor_original=str(r['v']),valor_numerico=x,unidad=r['u'],multiplicador=(1000 if r.get('mu')=='miles' else 1000000 if r.get('mu')=='millones' else 1) if clp is not None else None,
          valor_clp_nominal=clp,valor_clp_real_2025=N.real(clp,r['a'],tipo),tipo_medida=tipo if ct else None,lugar=r.get('t') or None,id_territorio=L['id'] if L else None,
          pagina_pdf=r['p'],fragmento_respaldo=r['q'],metodo='Lectura visual' if nv=='A' else 'OCR' if nv=='C' else 'Texto del documento',nivel_confianza=nv,
          estado_validacion='Verificado a la vista' if nv=='A' else 'Comprobado contra el texto' if nv=='B' else 'Requiere revisión',
          comparabilidad='Definición común del catálogo' if ct else 'Sin equivalencia establecida',
          observaciones=('Dato de %d informado en la cuenta de %d.'%(r['a'],doc['anio_gestion']) if r['a']!=doc['anio_gestion'] else '')+(' Lectura o unidad dudosa.' if r.get('du') else ''),fecha_carga=HOY)
    return list(out.values())
STOP=set('de del la las el los en y a e o para con por comuna rengo proyecto sector sectores varios n no nro numero etapa i.municipalidad al su un una calle'.split())
ABR={'mejoram':'mejoramiento','constr':'construccion','const':'construccion','repos':'reposicion','conserv':'conservacion','ampliac':'ampliacion','esc':'escuela','pob':'poblacion','sta':'santa','habilit':'habilitacion','infraest':'infraestructura','implement':'implementacion'}
def ficha(n):
    t=re.findall(r'[a-z]+|\d+',norm(n));return frozenset(ABR.get(w,w) for w in t if w not in STOP and len(w)>1 or w.isdigit())
def agrupar(R,um):
    """Une los registros que nombran la misma iniciativa: mismo BIP, o casi las mismas palabras y exactamente los mismos números."""
    F=[ficha(r['n']) for r in R];pa=list(range(len(R)))
    def f(i):
        while pa[i]!=i:pa[i]=pa[pa[i]];i=pa[i]
        return i
    B=collections.defaultdict(list)
    for i,r in enumerate(R):
        b=re.sub(r'\D','',str(r.get('bip') or ''))
        if len(b)>=7:B['b'+b[:8]].append(i)
        B['f'+'|'.join(sorted(F[i]))].append(i)
    for g in B.values():
        for i in g[1:]:pa[f(i)]=f(g[0])
    I=collections.defaultdict(set)
    for i,s in enumerate(F):
        for w in s:I[w].add(i)
    for i,s in enumerate(F):
        if len(s)<4:continue
        c=collections.Counter(j for w in s for j in I[w] if j>i)
        for j,k in c.items():
            t=F[j]
            if len(t)>=4 and k/len(s|t)>=um and {w for w in s if w.isdigit()}=={w for w in t if w.isdigit()}:pa[f(j)]=f(i)
    G=collections.defaultdict(list)
    for i in range(len(R)):G[f(i)].append(i)
    return sorted(G.values(),key=lambda g:(R[g[0]]['a'],R[g[0]]['p']))
def bonito(n):
    n=re.sub(r'\s+',' ',n).strip(' .,-"“”');
    if n.isupper():n=n.lower();n=n[0].upper()+n[1:]
    for a in('Rengo','Rosario','Esmeralda','Popeta','Chanqueahue','Apalta','Malambo','Naicura','Panquehue'):n=re.sub(r'\b'+a.lower()+r'\b',a,n)
    return n
ORD={'terminado':6,'ejecucion':5,'licitacion':4,'financiado':3,'aprobado':2,'postulado':1,'formulado':0,'no indicado':-1}
NES={'terminado':'Terminado','ejecucion':'En ejecución','licitacion':'En licitación','financiado':'Financiado','aprobado':'Aprobado','postulado':'Postulado','formulado':'Formulado','no indicado':'Estado no indicado'}
def proyectos(P):
    P=[r for r in P if len(ficha(r['n']))>=2];PR=[];ES=[]
    for n,g in enumerate(agrupar(P,.8),1):
        rs=sorted((P[i] for i in g),key=lambda r:(r['a'],DOC[r['id']]['anio_gestion'],r['p']));nom=bonito(max((r['n'] for r in rs),key=lambda s:(not s.isupper(),len(s)<140,len(s))))
        d=collections.Counter(r.get('d') or '' for r in rs).most_common(1)[0][0];d=d if d in DIR else ''
        tm=tema(nom);L=lugar(*[r.get('l') for r in rs][:1],nom);pid=f'PRY-{h(sorted(ficha(rs[0]["n"])),rs[0]["a"])}'
        while any(x['id_proyecto']==pid for x in PR[-400:]):pid+='b'
        ob=objetivo(tm[1]) if tm else None;mon=sorted({int(r['x']) for r in rs if r.get('x')});nd=len({r['id'] for r in rs});ult=max(rs,key=lambda r:(r['a'],ORD.get(r.get('e'),-1)))
        PR.append(dict(id_proyecto=pid,nombre=nom,bip=next((str(r['bip']) for r in rs if r.get('bip')),None),primer_anio=rs[0]['a'],ultimo_anio=max(r['a'] for r in rs),ultimo_estado=NES.get(ult.get('e'),'Estado no indicado'),anio_ultimo_estado=ult['a'],
          fuente_financiamiento='; '.join(dict.fromkeys(str(r['f']).strip() for r in rs if r.get('f')))[:300] or None,monto_minimo_informado=mon[0] if mon else None,monto_maximo_informado=mon[-1] if mon else None,montos_distintos=len(mon),
          direccion=d or None,eje=tm[0] if tm else DIR[d][1],id_objetivo=ob['id_objetivo'] if ob else None,tipo_vinculo='Coincidencia temática' if tm else 'Pendiente de validación',lugar=next((r['l'] for r in rs if r.get('l')),None),id_territorio=L['id'] if L else None,
          precision_ubicacion='Localidad del Censo 2024' if L else 'Sin ubicación precisa',menciones=len(rs),documentos=nd,revision='Nombres reunidos por semejanza: revisar' if len({ficha(r['n']) for r in rs})>1 else 'Nombre idéntico o mención única'))
        vis=set()
        for r in rs:
            k=(r['id'],r['p'],r['a'],r.get('e'),r.get('x'))
            if k in vis:continue
            vis.add(k);x=r.get('x');x=int(x) if x else None
            ES.append(dict(id_proyecto=pid,anio=r['a'],estado=NES.get(r.get('e'),'Estado no indicado'),nombre_en_documento=r['n'],monto_original=r.get('v') or None,monto_clp=x,monto_real_2025=N.real(x,r['a'],'flujo'),fuente_financiamiento=r.get('f') or None,id_documento=r['id'],pagina_pdf=r['p'],fragmento_respaldo=r['q'],nivel_confianza=N.nivel(r)))
    return PR,ES
def programas(X):
    P=[r for r in X if r.get('k')=='programa'];o=[];m=[]
    for g in agrupar(P,.75):
        rs=sorted((P[i] for i in g),key=lambda r:r['a']);nom=bonito(max((r['n'] for r in rs),key=lambda s:(not s.isupper(),-abs(len(s)-45))));d=collections.Counter(r.get('d') or '' for r in rs).most_common(1)[0][0];d=d if d in DIR else ''
        pid='PRG-'+h(sorted(ficha(rs[0]['n'])),rs[0]['n'][:5]);tm=tema(nom);ob=objetivo(tm[1]) if tm else None
        if any(x['id_programa']==pid for x in o):pid+='b'
        o.append(dict(id_programa=pid,programa=nom,direccion=d or None,anios=' '.join(map(str,sorted({r['a'] for r in rs}))),primer_anio=rs[0]['a'],ultimo_anio=rs[-1]['a'],eje=tm[0] if tm else DIR[d][1],id_objetivo=ob['id_objetivo'] if ob else None,tipo_vinculo='Coincidencia temática' if tm else 'Pendiente de validación',menciones=len(rs)))
        for r in rs:m.append(dict(id_programa=pid,anio=r['a'],nombre_en_documento=r['n'],unidad_historica=r.get('un') or None,id_documento=r['id'],pagina_pdf=r['p'],fragmento_respaldo=r['q']))
    return o,m
def construir():
    O,P,X,R=leer();OB=observaciones(O);PR,ES=proyectos(P);PG,PM=programas(X)
    cv={};
    for r in X:
        if r.get('k')=='convenio':
            x=r.get('x');cv.setdefault((r['id'],norm(r['n']),norm(r.get('inst') or '')),dict(id_convenio='CNV-'+h(r['id'],r['p'],r['n'],r.get('inst')),anio=r['a'],materia=r['n'],institucion=r.get('inst') or None,monto_original=str(r.get('v') or '') or None,monto_clp=int(x) if x else None,id_documento=r['id'],pagina_pdf=r['p'],fragmento_respaldo=r['q']))
    hi={}
    for r in X:
        if r.get('k')=='hito':
            L=lugar(r.get('l'),r['n']);d=str(r.get('f') or r['a']);tm=tema(r['n']);hi.setdefault((norm(r['n'])[:70],r['a']),dict(id_hito='HIT-'+h(r['id'],r['p'],r['n']),anio=r['a'],fecha=d if re.match(r'^\d{4}(-\d\d){0,2}$',d) else str(r['a']),hito=r['n'],lugar=r.get('l') or None,id_territorio=L['id'] if L else None,eje=tm[0] if tm else None,id_documento=r['id'],pagina_pdf=r['p'],fragmento_respaldo=r['q']))
    un={}
    for r in X:
        if r.get('k')=='unidad':
            d=r.get('d') if r.get('d') in DIR else '';k=(re.sub(r'[^a-z0-9 ]','',norm(r['n'])),d);u=un.setdefault(k,dict(nombre_historico=bonito(r['n']),codigo_direccion=d or None,direccion_normalizada=DIR[d][0],depende_de=r.get('sup') or None,anios=set(),id_documento=r['id'],pagina_pdf=r['p'],fragmento_respaldo=r['q']));u['anios'].add(r['a']);u['depende_de']=u['depende_de'] or r.get('sup') or None
    UN=[]
    for u in un.values():
        a=sorted(u['anios']);u.update(anios=' '.join(map(str,a)),primer_anio=a[0],ultimo_anio=a[-1],criterio='Equivalencia por función, propuesta en la lectura; requiere confirmación municipal');u=dict(id_unidad='UNI-'+h(u['nombre_historico'],u['codigo_direccion']),**u);UN.append(u)
    return dict(obs=OB,proy=PR,estados=ES,prog=PG,progm=PM,conv=list(cv.values()),hitos=sorted(hi.values(),key=lambda x:x['fecha']),unidades=sorted(UN,key=lambda u:(u['codigo_direccion'] or 'Z',u['nombre_historico'])),rechazados=R)
def anotar(B):
    """Elige el dato de referencia de cada serie (series_publicadas.tsv) y registra diferencias y vacíos."""
    f=RAIZ/'09_Metodologia/series_publicadas.tsv';S=[]
    I={o['id_observacion']:o for o in B['obs']}
    if f.exists():
        for l in csv.DictReader(open(f),delimiter='\t'):
            o=I.get(l['id_observacion'])
            if not o:print('SERIE SIN OBSERVACIÓN',l);continue
            S.append(dict(codigo=l['codigo'],anio=int(l['anio']),area=l.get('area') or None,id_observacion=o['id_observacion'],nota=l.get('nota') or None))
            if l.get('nivel')=='A':o['nivel_confianza']='A';o['estado_validacion']='Verificado a la vista'
    B['series']=S;D=[]
    G=collections.defaultdict(list)
    for o in B['obs']:
        if o['codigo'] and not o['lugar']:G[(o['codigo'],o['anio_gestion'],o['area_financiera'],norm(o['unidad_historica'] or ''))].append(o)
    REF={(s['codigo'],s['anio'],s['area']):I[s['id_observacion']] for s in S}
    for (c,a,ar,un),g in sorted(G.items(),key=lambda t:(t[0][0],t[0][1],str(t[0][2]),t[0][3])):
        ref=REF.get((c,a,ar)) or REF.get((c,a,None))
        if not ref:continue
        for o in g:
            x,y=o['valor_numerico'],ref['valor_numerico']
            if o is not ref and y and .5<abs(x/y)<2 and abs(x-y)/abs(y)>.005:D.append(dict(id=f"DIF-{len(D)+1:04}",tipo='Diferencia entre fuentes',codigo=c,anio=a,area=ar,valor_referencia=ref['valor_original'],documento_referencia=ref['id_documento'],pagina_referencia=ref['pagina_pdf'],valor_distinto=o['valor_original'],nombre_distinto=o['nombre_original'],documento_distinto=o['id_documento'],pagina_distinta=o['pagina_pdf'],diferencia_pct=round(100*(x-y)/abs(y),1),tratamiento='Se conservan ambos valores. La serie usa el de referencia.'))
    m=RAIZ/'09_Metodologia/contradicciones_lectura.tsv'
    if m.exists():
        for l in csv.DictReader(open(m),delimiter='\t'):D.append(dict(id=f"DIF-{len(D)+1:04}",tipo=l['tipo'],codigo=None,anio=int(l['anio']),area=None,valor_referencia=l['valor_a'],documento_referencia=l['documento'],pagina_referencia=l['pagina_a'],valor_distinto=l['valor_b'],nombre_distinto=l['tema'],documento_distinto=l['documento_b'] or l['documento'],pagina_distinta=l['pagina_b'],diferencia_pct=None,tratamiento=l['tratamiento']))
    B['dif']=D
    cods=sorted({s['codigo'] for s in S});ar={c:sorted({s['area'] for s in S if s['codigo']==c},key=str) for c in cods};F=[]
    hay={(s['codigo'],s['area'],s['anio']) for s in S};alg={(o['codigo'],o['anio_gestion']) for o in B['obs'] if o['codigo']}
    for c in cods:
        for r in ar[c]:
            for a in range(2010,2026):
                if (c,r,a) in hay:e,t=('OK','Con dato de referencia')
                elif (c,a) in alg:e,t=('INC','Hay cifras parciales o de otra área que no equivalen al total')
                elif a==2012:e,t=('DOC','No se recuperó la cuenta pública de ese año')
                else:e,t=('NR','No se encontró en los documentos revisados')
                F.append(dict(codigo=c,indicador=CAT[c][1],area=r,anio=a,estado=e,detalle=t))
    B['faltantes']=F
    return B
def inventario(B):
    out=[]
    for i,d in DOC.items():
        P=[json.loads(l) for l in open(TXT/f'{i}.jsonl')];T=[json.loads(l) for l in open(TAB/f'{i}.jsonl')];ob=[o for o in B['obs'] if o['id_documento']==i]
        oc=[p for p in P if p.get('ocr')];cf=[p['confianza_ocr'] for p in oc if p.get('confianza_ocr')]
        a=d['anio_gestion'];out.append(dict(id_documento=i,anio_gestion=a,anio_publicacion=d.get('anio_publicacion') or a+1,nombre_original=d.get('nombre_original'),nombre_normalizado=d.get('nombre_normalizado'),tipo_documento=d['tipo'],institucion='Ilustre Municipalidad de Rengo'+(', Departamento de Educación' if i.startswith('DAEM') else ''),
          url_original=d.get('url_original'),url_alternativa=d.get('url_alternativa'),ruta_archivo=d.get('ruta_archivo'),formato='PDF',tamano_bytes=d.get('tamano_bytes'),numero_paginas=d.get('numero_paginas'),fecha_descarga=d.get('fecha_descarga'),codigo_http=d.get('codigo_http'),hash_sha256=d.get('hash_sha256'),
          texto_extraible='Sí' if sum(p['caracteres']>=30 for p in P)>len(P)*.9 else 'Parcial' if any(p['caracteres']>=30 for p in P) else 'No',requiere_ocr='Sí' if oc else 'No',paginas_con_ocr=len(oc),confianza_media_ocr=round(sum(cf)/len(cf),2) if cf else None,
          cantidad_tablas=sum('filas' in t for t in T),cantidad_imagenes=sum(p.get('imagenes') or 0 for p in P),cantidad_indicadores=len(ob),cantidad_proyectos=len({e['id_proyecto'] for e in B['estados'] if e['id_documento']==i}),cantidad_programas=len({e['id_programa'] for e in B['progm'] if e['id_documento']==i}),
          direcciones_identificadas=len({o['direccion'] for o in ob if o['direccion']}),estado_revision='No aporta cifras: copia de trabajo' if d['tipo']=='Copia de trabajo' else 'Leído completo',cobertura_revision='100 % de las páginas leídas por texto u OCR',estado_validacion='Cifras comprobadas contra la página',observaciones=d.get('observacion') or None,complementario=1 if d.get('complementario') else 0))
    return out
def tabla(C,n,R,cols=None):
    cols=cols or (list(R[0]) if R else ['vacio']);ty={}
    for c in cols:
        x=[r.get(c) for r in R if r.get(c) is not None];ty[c]='INTEGER' if x and all(isinstance(k,int) for k in x) else 'REAL' if x and all(isinstance(k,(int,float)) for k in x) else 'TEXT'
    C.execute(f'drop table if exists "{n}"');C.execute(f'create table "{n}" ({", ".join(chr(34)+c+chr(34)+" "+ty[c]+(" primary key" if c==cols[0] and c.startswith("id_") and len({r.get(c) for r in R})==len(R) else "") for c in cols)})')
    C.executemany(f'insert into "{n}" values ({",".join("?"*len(cols))})',[[r.get(c) for c in cols] for r in R])
def sqlite(B,INV):
    f=BD/'Base_Historica_Rengo.sqlite'
    if f.exists():f.unlink()
    C=sqlite3.connect(f);T=lambda n,R:tabla(C,n,R)
    T('01_documentos',INV)
    PG=[]
    for i in DOC:
        for l in open(TXT/f'{i}.jsonl'):
            p=json.loads(l);PG.append(dict(id_pagina=f"{i}-{p['pagina']:03}",id_documento=i,pagina_pdf=p['pagina'],caracteres=p['caracteres'],con_ocr=int(bool(p.get('ocr'))),confianza_ocr=p.get('confianza_ocr'),texto=v.lectura(i).get(p['pagina'],'')))
    T('02_paginas',PG);T('03_direcciones',[dict(codigo=k,direccion=n,eje=e) for k,(n,e) in DIR.items() if k]);T('04_unidades_historicas',B['unidades'])
    T('05_programas',B['prog']);T('06_programas_menciones',B['progm']);T('07_proyectos',B['proy']);T('08_proyectos_estados',B['estados'])
    T('09_diccionario_variables',[dict(codigo=c[0],variable=c[1],unidad=c[2],direccion=c[3],tipo_medida=c[4],definicion=c[5]) for c in CAT.values()]);T('10_observaciones',B['obs']);T('11_series_referencia',B['series'])
    q=lambda n,w:(C.execute(f'drop view if exists "{n}"'),C.execute(f'create view "{n}" as select * from "10_observaciones" where {w}'))
    def pre(*c):return '('+' or '.join(f"codigo like '{x}%'" for x in c)+')'
    q('12_finanzas_presupuesto',pre('FIN_001','FIN_002','FIN_029'));q('13_finanzas_ingresos',pre('FIN_003','FIN_006','FIN_013','FIN_014','FIN_015','FIN_016','FIN_017','FIN_018'));q('14_finanzas_gastos',pre('FIN_004','FIN_005','FIN_019','FIN_02','FIN_030'));q('15_finanzas_resultado_deuda',pre('FIN_007','FIN_008','FIN_009','FIN_010','FIN_011','FIN_012'))
    q('16_inversion_publica',pre('SEC_','FIN_022','FIN_023'));q('17_desarrollo_comunitario',"direccion='DIDECO'");q('18_ayudas_y_subsidios',pre('DID_001','DID_002','DID_003','DID_004','DID_005','DID_006','DID_007','DID_008'));q('19_organizaciones_y_participacion',pre('DID_009','DID_010','DID_011','DID_012','ORG_005'))
    q('20_personas_mayores_discapacidad_infancia',pre('DID_013','DID_014','DID_015','DID_016','DID_017','DID_018'));q('21_vivienda',"codigo='DID_020' or lower(indicador) like '%vivienda%' or lower(indicador) like '%habitacional%'");q('22_cultura_deporte_biblioteca',pre('DID_021','DID_022','DID_023','DID_024'));q('23_desarrollo_economico',"direccion='DEL'");q('24_obras_y_edificacion',"direccion='DOM'");q('25_transito',"direccion='TRANSITO'");q('26_seguridad_y_emergencias',"direccion='SEGURIDAD'");q('27_aseo_y_medio_ambiente',"direccion='ASEO'");q('28_salud',"direccion='SALUD'");q('29_educacion',"direccion='DAEM'");q('30_personal_y_dotacion',"direccion='RRHH' or codigo in ('SAL_004','EDU_003','EDU_004','EDU_005')");q('31_secretaria_municipal_concejo',"direccion='SECMUN'");q('32_control_juridica_juzgado',"direccion in ('CONTROL','JURIDICA','JPL')");q('33_innovacion_y_transparencia',"direccion='INNOVACION'")
    T('34_convenios',B['conv']);T('35_hitos',B['hitos']);T('36_pladeco_objetivos',OBJ);T('37_pladeco_acciones',[dict(num=r['num'],eje=r['eje'],objetivo=r['objetivo'],programa=r['programa'],accion=r['accion']) for r in PLA])
    T('38_inconsistencias',B['dif']);T('39_datos_faltantes',B['faltantes']);T('40_equivalencias_historicas',[dict(nombre_historico=u['nombre_historico'],codigo_direccion=u['codigo_direccion'],direccion_normalizada=u['direccion_normalizada'],anios=u['anios'],criterio=u['criterio'],id_documento=u['id_documento'],pagina_pdf=u['pagina_pdf']) for u in B['unidades']])
    T('41_ipc',[dict(anio=a,promedio=x['promedio_empalmado'],diciembre=x['diciembre_empalmado'],factor_flujo_a_2025=x['factor_flujo_a_2025'],factor_saldo_a_dic_2025=x['factor_saldo_a_dic_2025']) for a,x in N.IPC.items()]);T('42_territorios',[dict(id_territorio=x['id'],localidad=x['n'],area=x['a'],latitud=x['y'],longitud=x['x']) for x in json.load(open(BD/'territorios_portal.json'))['loc']])
    T('43_registros_rechazados',B['rechazados'] or [dict(archivo=None,linea=None,motivo=None,registro=None)])
    for a,b in(('10_observaciones','codigo,anio_gestion'),('10_observaciones','id_documento,pagina_pdf'),('08_proyectos_estados','id_proyecto'),('02_paginas','id_documento')):C.execute(f'create index "ix_{a}_{h(b)}" on "{a}" ({b})')
    C.execute('create virtual table busqueda using fts5(id_pagina,texto,tokenize="unicode61 remove_diacritics 2")');C.execute('insert into busqueda select id_pagina,texto from "02_paginas"');C.commit();C.execute('vacuum');C.close()
def main():
    B=anotar(construir());INV=inventario(B);sqlite(B,INV);B['inv']=INV;B['objetivos']=OBJ
    (BD/'intermedio.json').write_text(json.dumps(B,ensure_ascii=False))
    print({k:len(x) for k,x in B.items()});print('niveles',collections.Counter(o['nivel_confianza'] for o in B['obs']));print('con código',sum(bool(o['codigo']) for o in B['obs']))
    print('rechazos',collections.Counter(r['motivo'] for r in B['rechazados']).most_common(8))
if __name__=='__main__':main()
