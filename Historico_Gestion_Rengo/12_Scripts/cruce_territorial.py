"""Cruce entre las cuentas públicas, los territorios y el PLADECO 2025-2035.
Lee los archivos que publica el portal (inteligencia/historico y nucleo) y escribe tablas relacionadas por código.
No lee los PDF, no agrega proyectos y no cambia ningún dato. Ejecutarlo dos veces entrega lo mismo.
Uso: python3 cruce_territorial.py [carpeta de un cruce anterior, para compararlo]
La maqueta 3D usa construye() desde 07_Maqueta_3D/scripts/mapas_historico.py, así ambos cuentan igual."""
import collections,csv,io,json,os,re,sys,unicodedata,zipfile
from difflib import SequenceMatcher
A=os.path.dirname(os.path.abspath(__file__));P=os.path.normpath(A+'/../../Portal_PLADECO');S=os.path.normpath(A+'/../19_Cruce_Territorial')
SITIO='https://osvaldomanan.github.io/PLADECO-Rengo-2025-2035/Portal_PLADECO/#historico-gestion/'
SEG=re.compile(r'(?i)c[aá]maras? de (video ?)?(seguridad|vigilancia)|mantenimiento de c[aá]maras|alarma|televigilancia') # la misma regla de exportar_portal.py
CAT=['Educación','Salud','Pavimentos y veredas','Puentes y pasarelas','Plazas','Parques','Deporte','Sedes y equipamiento comunitario','Seguridad','Alumbrado público','Agua potable','Alcantarillado y saneamiento','Vivienda','Medio ambiente','Vialidad y tránsito','Otros proyectos']
EJE={1:'Social y salud',2:'Económico',3:'Educación',4:'Urbano y medio ambiente',5:'Seguridad',6:'Gestión municipal'}
CLASE=['Terminado','En ejecución','Con recursos o en trámite','En formulación o postulado','Sin estado indicado','Estado por verificar']
CLA={'Terminado':0,'En ejecución':1,'Financiado':2,'Aprobado':2,'En licitación':2,'Formulado':3,'Postulado':3,'Estado no indicado':4}
BASE={'C':'Lo indica el documento','N':'Lo nombra el título','E':'Nombra un recinto con ubicación oficial','G':'Por recinto o referencia','S':'Nombra un sector del catastro municipal','I':'Deducido de la lectura'}
NIV={3:'Recinto identificado',4:'Calle o tramo identificado',5:'Población o villa',6:'Sector',7:'Centro de la localidad'}
ALC=['Una localidad','Varias localidades','Alcance comunal','Alcance regional','Sin localidad publicable']
PLAN={'B':'Relación funcional documentada','C':'Coincidencia temática propuesta','D':'Pendiente de revisión'}
def norm(t):return re.sub(r'[^a-z0-9]+',' ',''.join(c for c in unicodedata.normalize('NFD',str(t).lower()) if not unicodedata.combining(c))).strip()
def cat(t,n):
    n=n.lower();h=lambda x:re.search(x,n)
    if h('puente|pasarela'):return 3
    if h('luminaria|alumbrado|iluminaci'):return 9
    if t==3:return 0
    if t==4:return 1
    if t==5:return 6
    if t==9:return 12
    if h('alcantarill|aguas? servidas|saneamiento|colector|uniones? domiciliaria|ptas'):return 11
    if t==2 or h('agua potable|apr\\b'):return 10
    if h('residuo|recicla|descontamina|punto limpio|ambiental|arboriza|microbasural|esteriliza'):return 13
    if h('paviment|vereda|asfalt|carpeta|acera'):return 2
    if t==8:return 5 if h('parque') else 4
    if t==10:return 7
    if t==7 or h('seguridad|patrulla|bomber'):return 8
    if t==6 or h('semáforo|semaforiza|vial|ciclov|calle|camino|cruce'):return 14
    return 15
ETAPA=[('Devengado','devengad'),('Pagado','pagad'),('Transferido','transferid|transferencia'),('Adjudicado','adjudic'),('Aprobado','aprobad'),('Presupuesto estimado','presupuest|estimad')]
def monto(t):
    n=norm(t);e=[k for k,x in ETAPA if re.search(x,n)];u=[]
    if re.search(r'(?i)\bU\.?F\b',t):u.append('UF')
    if re.search(r'(?i)MM\s*\$|millones',t):u.append('Millones de pesos')
    elif re.search(r'(?i)M\s*\$|miles',t):u.append('Miles de pesos')
    elif '$' in t:u.append('Pesos')
    return (e[0] if len(e)==1 else 'Más de una' if e else 'No especificada'),(' y '.join(u) or 'No escrita')
def situacion(ms):
    """Clase del último año informado en ms. Si ese año trae clases distintas, queda por verificar."""
    if not ms:return -1
    a=max(m[0] for m in ms);c={CLA[m[1]] for m in ms if m[0]==a}-{4}
    return 4 if not c else c.pop() if len(c)==1 else 5
def lee():
    R=lambda n:json.load(open(f'{P}/inteligencia/historico/{n}.json',encoding='utf-8'))
    js=open(P+'/nucleo/territorios.js',encoding='utf-8').read()
    d={k:R(k) for k in('base','proyectos','ubicacion','programas','control','convenios')}
    d['ter']=json.JSONDecoder().raw_decode(js,js.index('window.TERRITORIOS=')+19)[0];d['obs']={}
    for f in sorted(os.listdir(P+'/inteligencia/historico/obs')):d['obs'][int(f[:4])]=json.load(open(f'{P}/inteligencia/historico/obs/{f}',encoding='utf-8'))
    return d
def construye(d=None):
    d=d or lee();B,U,CT=d['base'],d['ubicacion']['p'],d['control'];D=B['docs'];LO={t['id']:t for t in d['ter']['loc']};UV={t['id']:t for t in d['ter']['uv']}
    DI={q['k']:q['n'] for q in B['dirs']};OB={o[0]:o[2] for o in B['obj']};T=collections.OrderedDict();Y=[]
    doc=lambda i,p:[D[i]['id'],D[i]['a'],p,D[i]['u'] or '']
    T['documentos']=(['id_doc','anio_gestion','anio_publicacion','tipo','titulo','paginas','url','disponibilidad','procedencia','fecha_consulta','huella_sha256'],
      [[q['id'],q['a'],q['ap'] or '',q['t'],'Cuenta pública de gestión %d'%q['a'] if q['id'][:2]=='CP' else 'Cuenta de Educación de gestión %d'%q['a'],q['pg'],q['u'] or '','En línea' if q['u'] else 'Copia del equipo, sin enlace público',q['ob'],q['fi'],q['h']] for q in D])
    pr,me,pl,pt,pu,fu,geo=[],[],[],[],[],[],[]
    for p in sorted(d['proyectos'],key=lambda p:p[0]):
        lo=list(dict.fromkeys(x[0] for x in p[14] if x[0] in LO));ba={}
        for x in p[14]:ba.setdefault(x[0],x[1])
        uv=[x[0] for x in p[14] if x[0] in UV];u=U.get(p[0]);ms=p[13];ul=max(e[0] for e in ms);si=situacion(ms);seg=bool(SEG.search(p[1]))
        if seg:lo,uv,u=[],[],None
        # la ubicación de referencia vale para un proyecto de una localidad; si nombra varias, cada una usa su centro
        pun=[]
        for l in lo:
            if len(lo)==1 and u and u[1] is not None:pun.append((round(u[1],5),round(u[2],5),u[3],u[0],u[5],str(u[6]),u[7],u[8],int(u[9])))
            else:pun.append((LO[l]['y'],LO[l]['x'],LO[l]['n'],7,'Censo 2024, INE','2024','Centro de la localidad','Media' if ba[l] in 'CN' else 'Baja',int(ba[l] in 'SI')))
        c=cat(p[18],p[1]);fon=B['fon'][p[17]] if p[17]>=0 else ''
        y=dict(p=p,id=p[0],lo=lo,uv=uv,ba=ba,pun=pun,cat=c,sit=si,ult=ul,ms=ms,alc=4 if seg else p[24]);Y.append(y)
        pr.append([p[0],p[1],norm(p[1]),CAT[c],p[9],DI.get(p[9],''),'',min(e[0] for e in ms),ul,p[6],fon,ALC[y['alc']],CLASE[si],' / '.join(dict.fromkeys(e[1] for e in ms if e[0]==ul)),p[2],len(ms),SITIO+'proyecto/'+p[0],'Nombrado en 2025' if ul>=2025 else 'Antecedente anterior al plan'])
        for i,e in enumerate(ms):
            et,un=monto(e[5]) if e[2] is not None else ('','')
            me.append([p[0]+'-'+str(i+1),p[0],e[0],e[1],CLASE[CLA[e[1]]],e[2] if e[2] is not None else '','CLP' if e[2] is not None else '',un,et,e[5],int(bool(e[2]) and et not in('','No especificada','Más de una') and ' y ' not in un)]+doc(e[3],e[4]))
        pl.append([p[0],p[9],p[10] or '',EJE.get(p[10],''),p[19],OB.get(p[19],''),'',p[20],PLAN[p[20]],{'B':'La unidad que informa cumple esa función en el plan','C':'El tema del proyecto coincide con el objetivo','D':'Solo coincide el eje de la dirección' if p[10] else 'Sin eje identificado'}[p[20]],'Sin validación municipal'])
        for l,q in zip(lo,pun):pt.append([p[0],p[1],l,LO[l]['n'],len(lo),BASE[ba[l]],q[2],NIV[q[3]],q[1],q[0],q[4],q[5],q[6],q[7],q[8],'|'.join(uv),0])
        for v in uv:pu.append([p[0],v,UV[v]['n'],'Código del registro',BASE[ba[v]]])
        for l in lo:
            v=LO[l].get('uv') or []
            if len(v)==1 and v[0] not in uv:pu.append([p[0],v[0],UV[v[0]]['n'],'La localidad pertenece a una sola unidad vecinal',LO[l]['n']])
        if not lo:fu.append([p[0],p[9],p[10] or '',min(e[0] for e in ms),ul,ALC[y['alc']]])
        else:
            co=[[q[1],q[0]] for q in pun]
            geo.append(dict(type='Feature',id=p[0],geometry=dict(type='Point',coordinates=co[0]) if len(co)==1 else dict(type='MultiPoint',coordinates=co),properties=dict(id=p[0],proyecto=p[1],codigo_dir=p[9],direccion=DI.get(p[9],''),eje=p[10] or None,nombre_eje=EJE.get(p[10],''),objetivo=p[19],vinculo_plan=p[20],categoria=CAT[c],financiamiento=fon,primer_anio=pr[-1][7],ultimo_anio=ul,situacion=CLASE[si],estados_ultimo_anio=pr[-1][13],menciones=len(ms),compartido=len(lo)>1,ids_localidad='|'.join(lo),localidades=' | '.join(LO[l]['n'] for l in lo),precision=NIV[pun[0][3]],fuente_ubicacion=pun[0][4],confianza=pun[0][7],revisar_ubicacion=bool(pun[0][8]),coordenada_exacta=False,ficha=pr[-1][16])))
    pu=sorted({(r[0],r[1]):r for r in reversed(pu)}.values())
    T['proyectos']=(['id_proyecto','proyecto','proyecto_normalizado','categoria','codigo_dir','direccion_informante','direccion_ejecutora','primer_anio','ultimo_anio','financiamiento_literal','financiamiento','cobertura','situacion','estados_ultimo_anio','codigo_bip','menciones','ficha','periodo_plan'],pr)
    T['menciones']=(['id_mencion','id_proyecto','anio_dato','estado','clase_estado','monto_registrado','moneda','unidad_escrita','etapa_monto','texto_monto','monto_comparable','id_doc','anio_documento','pagina','url'],me)
    T['proyecto_localidad']=(['id_proyecto','proyecto','id_localidad','localidad','n_localidades','evidencia_lugar','referencia','precision','longitud','latitud','fuente_ubicacion','fecha_fuente','metodo','confianza','revisar_ubicacion','uv_explicitas_proyecto','coordenada_exacta'],pt)
    T['proyecto_uv']=(['id_proyecto','id_uv','unidad_vecinal','metodo','fundamento'],pu)
    T['planificacion']=(['id_proyecto','codigo_dir','eje','nombre_eje','id_objetivo','objetivo','iniciativa_oficial','vinculo_plan','tipo_vinculo','fundamento','revision'],pl)
    T['fuera_del_mapa']=(['id_proyecto','direccion','eje','primer_anio','ultimo_anio','motivo'],fu)
    # contexto: describe la localidad, no se imputa a un proyecto
    ob,ho,hi,go=[],collections.Counter(),[],[]
    for a,l in d['obs'].items():
        for i,o in enumerate(l):
            for t in dict.fromkeys(x for x in o[16] if x in LO):ho[t]+=1;ob.append([t,'%d-%d'%(a,i),a,o[0],o[1],o[2],o[4],o[10],o[11] or '']+doc(o[7],o[8]))
    for i,h in enumerate(B['hitos']):
        for t in dict.fromkeys(x for x in h[6] if x in LO):hi.append([t,'H%03d'%(i+1),h[0],h[1]]+doc(h[3],h[4]))
    for g in d['programas']['prog']:
        q=CT['prg'].get(g[7])
        if not q:continue
        for t in q[1]:
            if t not in LO:continue
            s=[x for x in q[3] if x[0]==t] or [[t,'Falta la página que nombra el lugar',None,None,None]]
            for x in s:go.append([t,g[7],g[0],g[1],g[2] or '',x[1],x[2] or '']+(doc(x[3],x[4]) if x[3] is not None else ['','','','']))
    T['observaciones']=(['id_localidad','id_observacion','anio_dato','direccion','indicador','valor_reportado','unidad','evidencia','eje','id_doc','anio_documento','pagina','url'],sorted(ob,key=lambda r:(r[0],r[2],int(r[1].split('-')[1]))))
    T['hitos']=(['id_localidad','id_hito','anio','hito','id_doc','anio_documento','pagina','url'],sorted(hi,key=lambda r:(r[0],r[2],r[1])))
    T['programas']=(['id_localidad','id_programa','nombre','direccion','eje','evidencia','anio_dato','id_doc','anio_documento','pagina','url'],sorted(go,key=lambda r:(r[0],r[2],r[1])))
    # convenios que podrían financiar un proyecto: candidatos, sin sumar sus recursos
    N={y['id']:y for y in Y};cv=[];OR=lambda t:{w for w in norm(t).split() if w in('oriente','poniente','norte','sur')}
    for c in d['convenios']['conv']:
        y=N.get(c[10])
        if y:cv.append([y['id'],c[0],c[1],y['p'][1],c[2],c[3],round(SequenceMatcher(None,norm(y['p'][1]),norm(c[2])).ratio(),2),'Se contradicen en la orientación' if OR(y['p'][1]) and OR(c[2]) and OR(y['p'][1])!=OR(c[2]) else 'Candidato por verificar',int(bool(y['lo']))]+doc(c[6],c[7]))
    T['convenios_por_verificar']=(['id_proyecto','id_convenio','anio','proyecto','convenio','institucion','parecido','situacion','con_localidad','id_doc','anio_documento','pagina','url'],sorted(cv))
    # territorios
    C={t:[y for y in Y if t in y['lo']] for t in LO};con=lambda R,i:len({r[i] for r in R})
    lo=[]
    for t,q in LO.items():
        l=C[t];n=len(l);lo.append([t,q['n'],' | '.join(q.get('alt') or []),q['a'],q['p'],2024,q['x'],q['y'],n,sum(len(y['lo'])==1 for y in l),sum(len(y['lo'])>1 for y in l),sum(y['p'][20]=='D' for y in l),round(n/q['p']*1000,1) if q['p']>=200 and n else '',ho[t],con([r for r in go if r[0]==t],1),con([r for r in hi if r[0]==t],1),'|'.join(q.get('uv') or [])])
    T['localidades']=(['id_localidad','localidad','alias','area','poblacion','anio_poblacion','longitud_centro','latitud_centro','proyectos','exclusivos','compartidos','vinculo_plan_pendiente','proyectos_por_1000_hab','observaciones','programas','hitos','uv_asociadas'],lo)
    T['unidades_vecinales']=(['id_uv','codigo','nombre','area','longitud','latitud','proyectos'],[[k,q['c'],q['n'],q['a'],q['x'],q['y'],len({r[0] for r in pu if r[1]==k})] for k,q in UV.items()])
    # consultas
    x=collections.Counter((DI.get(y['p'][9],'Sin dirección indicada'),y['p'][10] or 0,y['p'][20]) for y in Y if y['lo'])
    T['direccion_eje']=(['direccion','eje','nombre_eje','vinculo_plan','proyectos_unicos'],[[a,b or '',EJE.get(b,''),c,n] for (a,b,c),n in sorted(x.items())])
    x=collections.Counter()
    for y in Y:
        for a in {e[0] for e in y['ms']}:
            for t in y['lo']:x[t,a,situacion([e for e in y['ms'] if e[0]==a])]+=1
    T['localidad_anio_estado']=(['id_localidad','localidad','anio','situacion','proyectos'],[[t,LO[t]['n'],a,CLASE[c],n] for (t,a,c),n in sorted(x.items())])
    x=collections.Counter((DI.get(y['p'][9],'Sin dirección indicada'),y['p'][10] or 0,t) for y in Y for t in y['lo'])
    T['direccion_eje_localidad']=(['direccion','eje','id_localidad','proyectos'],[[a,b or '',t,n] for (a,b,t),n in sorted(x.items())])
    eq={(e[0],e[7]):e for e in d['ubicacion']['dic'] if e[3]==3};x=collections.defaultdict(list)
    for y in Y:
        if len(y['lo'])==1 and y['pun'][0][3]==3 and (y['pun'][0][2],y['lo'][0]) in eq:x[y['pun'][0][2],y['lo'][0]].append(y['id'])
    T['uv_equipamiento']=(['id_uv','equipamiento','tipo','id_localidad','fuente','proyectos','ids_proyecto'],sorted([eq[k][6] or '',k[0],eq[k][2],k[1],eq[k][8],len(v),'|'.join(v)] for k,v in x.items()))
    x=collections.defaultdict(set);z=collections.Counter()
    pf={r[0]:r[10] or 'Sin indicar' for r in pr}
    for m in me:
        if m[5]!='':k=(pf[m[1]],m[8],m[7],m[2]);x[k].add(m[1]);z[k]+=1
    T['recursos_etapa_periodo']=(['financiamiento','etapa_monto','unidad_escrita','anio','proyectos','menciones_con_monto'],[[*k,len(x[k]),z[k]] for k in sorted(x)])
    # continuidad con la cartera vigente: solo el código BIP une; el nombre parecido queda como tentativa
    ca=json.load(open(P+'/prioridad-inversion.json',encoding='utf-8'))['proyectos'];ob_=json.load(open(P+'/vecinos/obras.json',encoding='utf-8'))['obras'];K=[]
    for q in ca:K.append((str(q.get('bip') or q.get('codigo') or q.get('c') or ''),q.get('nombre') or q.get('n') or '','Banco Integrado de Proyectos'))
    for q in ob_:K.append((str(q.get('c') or ''),q.get('n') or '','Registro de obras del portal'))
    bi,vis=[],set()
    for y in Y:
        b=re.sub(r'\D.*','',y['p'][2] or '');n=norm(y['p'][1]);w=set(n.split());GE=set('de del la el los las y en a rengo comuna construccion mejoramiento reposicion reparacion sector municipal'.split())
        for c,m,f in K:
            cb=re.sub(r'\D.*','',c);k=(y['id'],c,f)
            if k in vis:continue
            if b and len(b)>=7 and cb==b:vis.add(k);bi.append([y['id'],y['p'][1],y['p'][2],c,m,f,'Mismo código BIP',1.0])
            elif not b and len(w-GE)>=2 and w-GE==set(norm(m).split())-GE:
                s=SequenceMatcher(None,n,norm(m)).ratio()
                if s>=.8:vis.add(k);bi.append([y['id'],y['p'][1],'',c,m,f,'Nombre parecido, sin confirmar',round(s,2)])
    T['continuidad_cartera']=(['id_proyecto','proyecto','codigo_bip_cuenta','codigo_cartera','nombre_cartera','fuente','vinculo','parecido'],sorted(bi))
    # cola de revisión
    co=[]
    for y in Y:
        p=y['p'];r=lambda m,e,a:co.append([y['id'],p[9],m,e,a])
        if y['alc']==4:r('Sin localidad publicable',p[11] or 'El registro no nombra un lugar','Indicar la localidad, si corresponde')
        if y['pun'] and y['pun'][0][8]:r('Ubicación por confirmar',y['pun'][0][2]+'. '+y['pun'][0][6],'Confirmar el lugar')
        if y['sit']==5:r('Estados distintos en el último año',' / '.join('%s (%s, p. %s)'%(e[1],D[e[3]]['id'],e[4]) for e in y['ms'] if e[0]==y['ult']),'Decidir el estado con ambos documentos')
        if not p[9]:r('Sin dirección','La cuenta no la indica','Indicar la dirección que informa')
        if p[20]=='D':r('Vínculo con el plan pendiente',EJE.get(p[10],'Sin eje'),'Confirmar o descartar el objetivo del plan')
        if not any(D[e[3]]['u'] for e in y['ms']):r('Respaldo sin enlace público',', '.join(sorted({D[e[3]]['id']+', p. '+str(e[4]) for e in y['ms']})),'Publicar el documento')
    for a,b,t,m,s in CT['dup']:co.append([a,N[a]['p'][9],'Posible duplicado',b+': '+m,CT['tpd'][t]+'. Confirmar si son el mismo'])
    for r in cv:co.append([r[0],N[r[0]]['p'][9],'Convenio candidato',r[1]+' ('+r[9]+', p. '+str(r[11])+'). '+r[7],'Confirmar si financia este proyecto'])
    T['cola_revision']=(['id_proyecto','direccion','motivo','evidencia','accion'],sorted(co,key=lambda r:(r[2],r[0],r[3])))
    return dict(T=T,Y=Y,geo=dict(type='FeatureCollection',name='proyectos_rengo',features=geo),d=d,LO=LO,UV=UV,ho=ho)
def pruebas(c):
    T,Y=c['T'],c['Y'];L=[y for y in Y if y['lo']];r=[];ok=lambda n,x,e=None:r.append((n,x,e,(x==e) if e is not None else bool(x)))
    q=lambda t:[y for y in L if t in y['lo']];an=lambda a:sum(any(e[0]==a for e in y['ms']) for y in L);col=lambda t,k:[z[T[t][0].index(k)] for z in T[t][1]]
    for n,x,e in [('Documentos',len(T['documentos'][1]),33),('Proyectos',len(Y),1732),('Programas',len(c['d']['programas']['prog']),623),('Convenios',len(c['d']['convenios']['conv']),463),('Observaciones',sum(map(len,c['d']['obs'].values())),11377),('Proyectos con localidad',len(L),952),('Localidades con proyectos',len({t for y in L for t in y['lo']}),24),('Localidades del catálogo',len(c['LO']),40),('Unidades vecinales',len(c['UV']),21),('De una localidad',sum(len(y['lo'])==1 for y in L),929),('Compartidos',sum(len(y['lo'])>1 for y in L),23),('Relaciones proyecto y localidad',len(T['proyecto_localidad'][1]),981),('Menciones de proyectos con localidad',sum(len(y['ms']) for y in L),1412),('Fuera del mapa',len(T['fuera_del_mapa'][1]),780),('Fuera, comunal o regional',sum(y['alc'] in(2,3) for y in Y),103),('Fuera, sin localidad',sum(y['alc']==4 for y in Y),677),('Coincidencias temáticas con localidad',sum(y['p'][20]=='C' for y in L),667),('Vínculos pendientes con localidad',sum(y['p'][20]=='D' for y in L),285),('Programas con localidad',len(set(col('programas','id_programa'))),41),('Observaciones con localidad',len(set(col('observaciones','id_observacion'))),1880),('Relaciones de observaciones',len(T['observaciones'][1]),1900),('Rosario',len(q('loc-rosario')),118),('Rosario, exclusivos',sum(len(y['lo'])==1 for y in q('loc-rosario')),110),('Rosario, SECPLAN',sum(y['p'][9]=='SECPLAN' for y in q('loc-rosario')),49),('Rosario, eje 1',sum(y['p'][10]==1 for y in q('loc-rosario')),50),('Rengo, localidad',len(q('loc-rengo')),573),('Esmeralda',len(q('loc-esmeralda')),47),('Popeta',len(q('loc-popeta')),23),('Apalta',len(q('loc-apalta')),17),('Nombrados en 2007',an(2007),99),('Nombrados en 2012',an(2012),0),('Nombrados en 2025',an(2025),107)]:ok(n,x,e)
    ids=set(col('proyectos','id_proyecto'));dc=set(col('documentos','id_doc'));PG={z[0]:z[5] for z in T['documentos'][1]}
    ok('Códigos de proyecto sin repetir',len(ids)==len(Y));ok('Menciones sin repetir',len(set(col('menciones','id_mencion')))==len(T['menciones'][1]))
    ok('Pares proyecto y localidad sin repetir',len({(z[0],z[2]) for z in T['proyecto_localidad'][1]})==981)
    for t in T:
        H=T[t][0]
        if 'id_proyecto' in H:ok('Sin proyectos huérfanos: '+t,set(col(t,'id_proyecto'))<=ids)
        if 'id_localidad' in H:ok('Sin localidades huérfanas: '+t,set(col(t,'id_localidad'))<=set(c['LO']))
        if 'id_doc' in H and t!='documentos':ok('Documentos y páginas válidos: '+t,all(z[H.index('id_doc')]=='' or z[H.index('id_doc')] in dc and 1<=z[H.index('pagina')]<=PG[z[H.index('id_doc')]] for z in T[t][1]))
        ok('Filas del ancho correcto: '+t,all(len(z)==len(H) for z in T[t][1]))
    lim=json.load(open(P+'/06_Mapa_3D/datos/limite_comunal_rengo.geojson'))['features'][0]['geometry']['coordinates'] if os.path.exists(P+'/06_Mapa_3D/datos/limite_comunal_rengo.geojson') else None
    pts={(z[8],z[9]) for z in T['proyecto_localidad'][1]};ok('Puntos dentro del encuadre del relieve',all(-70.965<x<-70.462 and -34.613<y<-34.274 for x,y in pts))
    if lim:
        an_=[k for po in lim for k in po]
        def den(x,y):
            s=False
            for k in an_:
                for (a,b),(e,f) in zip([w[:2] for w in k],[w[:2] for w in k[1:]]):
                    if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a:s=not s
            return s
        fu=[p for p in pts if not den(*p)];ok('Puntos dentro del límite comunal',not fu);c['fuera_lim']=fu
    ok('Todas las columnas están en el diccionario',all(h in DIC for t in T for h in T[t][0]))
    ok('Un elemento por proyecto en el GeoJSON',len({f['id'] for f in c['geo']['features']})==len(c['geo']['features'])==len(L))
    ok('Cámaras y alarmas fuera del mapa',not any(SEG.search(y['p'][1]) for y in L))
    return r
DIC=dict(id_proyecto='Código del proyecto. Es el mismo en todas las tablas y en el portal',proyecto='Nombre en la cuenta pública',proyecto_normalizado='Nombre sin tildes ni signos, para buscar',categoria='Tipo de proyecto, deducido del nombre y del registro',codigo_dir='Código de la dirección municipal',direccion_informante='Dirección que informó el proyecto en la cuenta',direccion_ejecutora='Dirección que lo ejecutó. Vacío: las cuentas no lo indican',primer_anio='Primer año en que una cuenta lo nombra',ultimo_anio='Último año en que una cuenta lo nombra',financiamiento_literal='Fuente de recursos como está escrita',financiamiento='Fuente de recursos agrupada',cobertura='Una localidad, varias, alcance comunal, regional o sin localidad publicable',situacion='Clase del último año informado. Si ese año trae clases distintas, queda por verificar',estados_ultimo_anio='Estados escritos en el último año informado',codigo_bip='Código del Banco Integrado de Proyectos, si la cuenta lo trae',menciones='Veces que lo nombran las cuentas',ficha='Página del proyecto en el portal',periodo_plan='Los proyectos sin mención en 2025 son antecedentes. Ninguno mide el cumplimiento del plan',
 id_mencion='Código de la mención',anio_dato='Año al que se refiere el dato',estado='Estado escrito en el documento',clase_estado='Clase del estado, usada para el color y la forma',monto_registrado='Monto en pesos como quedó en el registro. No se suma entre años',moneda='CLP: pesos chilenos',unidad_escrita='Unidad que aparece en el documento',etapa_monto='Etapa del recurso que nombra el documento',texto_monto='Monto como está escrito',monto_comparable='1 si el monto tiene una etapa y una unidad claras',
 id_doc='Código del documento',anio_documento='Año de gestión del documento',pagina='Página del archivo PDF, contada desde 1',url='Enlace público. Vacío: no se encontró uno',anio_gestion='Año que informa el documento',anio_publicacion='Año en que se publicó',tipo='Tipo de documento o de recinto',titulo='Título del documento',paginas='Páginas del archivo',disponibilidad='Si tiene enlace público',procedencia='Observación sobre el origen del archivo',fecha_consulta='Fecha en que se revisó',huella_sha256='Huella digital del archivo',
 id_localidad='Código de la localidad',localidad='Nombre de la localidad',n_localidades='Localidades que nombra el proyecto',evidencia_lugar='Cómo se supo la localidad',referencia='Lugar que representa el punto',precision='Qué representa el punto: recinto, calle, población, sector o centro de la localidad',longitud='Longitud, WGS84',latitud='Latitud, WGS84',fuente_ubicacion='Quién publica la ubicación de la referencia',fecha_fuente='Fecha de esa fuente',metodo='Cómo se relacionó el proyecto con la referencia',confianza='Confianza en que el proyecto corresponde a ese lugar. No es la precisión del punto',revisar_ubicacion='1 si falta confirmar el lugar',uv_explicitas_proyecto='Unidades vecinales escritas en el registro',coordenada_exacta='Siempre 0: las cuentas no traen coordenadas',
 id_uv='Código de la unidad vecinal',unidad_vecinal='Nombre de la unidad vecinal',fundamento='En qué se apoya la relación',eje='Eje del PLADECO 2025-2035',nombre_eje='Nombre breve del eje',id_objetivo='Código del objetivo estratégico',objetivo='Objetivo estratégico propuesto',iniciativa_oficial='Iniciativa del plan. Vacío: no se ha confirmado ninguna',vinculo_plan='B: relación funcional. C: coincidencia temática propuesta. D: pendiente de revisión',tipo_vinculo='Nombre del vínculo',revision='Estado de la revisión municipal',direccion='Dirección municipal',motivo='Motivo',
 id_observacion='Año y número de fila del dato en el archivo',indicador='Qué se midió',valor_reportado='Valor como está escrito',unidad='Unidad de medida',evidencia='Observaciones: A, comprobado en la imagen; B, escrito en el texto. Programas: cómo se supo el lugar. Cola: respaldo',id_hito='Código del hito',anio='Año',hito='Descripción del hito',id_programa='Código del programa',nombre='Nombre',id_convenio='Código del convenio',convenio='Nombre del convenio',institucion='Institución como está escrita',parecido='Parecido entre los nombres, de 0 a 1',con_localidad='1 si el proyecto está en el mapa',
 alias='Otros nombres',area='Urbana o rural',poblacion='Habitantes, Censo 2024',anio_poblacion='Año de la población',longitud_centro='Longitud del centro de la localidad',latitud_centro='Latitud del centro de la localidad',proyectos='Proyectos distintos. No se suma entre localidades ni entre años',exclusivos='Proyectos que nombran solo esta localidad',compartidos='Proyectos que nombran también otra localidad',vinculo_plan_pendiente='Proyectos con vínculo D',proyectos_por_1000_hab='Proyectos de 2007 a 2025 por cada 1.000 habitantes de 2024. Vacío con menos de 200 habitantes o sin proyectos',observaciones='Datos del archivo que nombran la localidad',programas='Programas que nombran la localidad',hitos='Hitos que nombran la localidad',uv_asociadas='Unidades vecinales de la localidad',codigo='Código del ministerio',proyectos_unicos='Proyectos distintos',equipamiento='Recinto con ubicación oficial',fuente='Quién publica el dato',ids_proyecto='Códigos de los proyectos',menciones_con_monto='Menciones que traen un monto',codigo_bip_cuenta='Código BIP escrito en la cuenta',codigo_cartera='Código en la cartera vigente',nombre_cartera='Nombre en la cartera vigente',vinculo='Mismo código BIP, o nombre parecido sin confirmar',accion='Qué debe resolver la dirección')
PRI=('cola_revision',) # tablas de trabajo interno: no van en la descarga pública
def informe(c,R):
    T,Y=c['T'],c['Y'];n=lambda v:f'{v:,}'.replace(',','.');L=[y for y in Y if y['lo']];K=collections.Counter;o=[]
    tb=lambda h,f:'\n'.join(['| '+' | '.join(h)+' |','|'+'---|'*len(h)]+['| '+' | '.join(n(x) if isinstance(x,int) else str(x) for x in r)+' |' for r in f])+'\n'
    o.append('# Informe de cobertura del cruce territorial\n\nLo escribe `12_Scripts/cruce_territorial.py`. No se edita a mano.\n')
    o.append('## Qué se pudo ubicar\n\n'+tb(['Alcance','Proyectos'],[[ALC[k],v] for k,v in sorted(K(y['alc'] for y in Y).items())]+[['Total',len(Y)]]))
    o.append('## Qué representa cada punto\n\n'+tb(['Precisión','Relaciones de proyecto y localidad'],sorted(([k,v] for k,v in K(r[7] for r in T['proyecto_localidad'][1]).items()),key=lambda x:-x[1]))+'\nNinguno es la coordenada de una obra.\n')
    o.append('## Cómo se supo el lugar\n\n'+tb(['Evidencia','Relaciones'],sorted(([k,v] for k,v in K(r[5] for r in T['proyecto_localidad'][1]).items()),key=lambda x:-x[1])))
    o.append('## Localidades\n\n'+tb(['Localidad','Habitantes 2024','Proyectos','Exclusivos','Compartidos','Por 1.000 habitantes','Programas','Hitos','Datos'],[[r[1],r[4],r[8],r[9],r[10],str(r[12]).replace('.',',') or 'No se calcula',r[14],r[15],r[13]] for r in sorted(T['localidades'][1],key=lambda r:(-r[8],r[1]))])+'\nLa columna de proyectos no se suma: los compartidos aparecen en cada localidad que nombran.\n')
    a=K(x for y in L for x in {e[0] for e in y['ms']});an={r[1] for r in T['documentos'][1]}
    o.append('## Años\n\n'+tb(['Año','Proyectos con localidad que nombra la cuenta'],[[str(x),a[x] if x in an else 'Sin cuenta disponible'] for x in range(2007,2026)]))
    o.append('## Lo que falta revisar\n\n'+tb(['Motivo','Casos'],sorted(([k,v] for k,v in K(r[2] for r in T['cola_revision'][1]).items()),key=lambda x:-x[1]))+'\nEl detalle está en `datos/cola_revision.csv`.\n')
    m=T['menciones'][1];o.append('## Montos\n\n'+n(sum(x[5]!='' for x in m))+' de '+n(len(m))+' menciones traen un monto y '+n(sum(x[10] for x in m))+' dicen con claridad su etapa y su unidad. Por eso los montos no se suman ni se dibujan.\n')
    o.append('## Pruebas de datos\n\n'+n(sum(r[3] for r in R))+' de '+n(len(R))+' pasan. El detalle está en `pruebas_datos.json`.\n');return '\n'.join(o)
def paquete(c):
    """Descarga pública: siempre con la misma fecha interna, para que el archivo solo cambie si cambian los datos."""
    b=io.BytesIO();z=zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED)
    def pon(n,t):i=zipfile.ZipInfo(n,(2026,1,1,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;z.writestr(i,t.encode('utf-8'))
    pon('LEEME.txt','Cruce territorial de las cuentas públicas de Rengo, 2007 a 2025\r\n\r\nUn proyecto que nombra varias localidades aparece en cada una, con el mismo código. Cuente códigos distintos, no filas.\r\nNingún punto es la coordenada de una obra.\r\nLos montos no se suman entre años ni entre etapas.\r\nEl vínculo con el PLADECO es una propuesta sin validación municipal.\r\nLos nombres de las columnas están en diccionario.csv.\r\nLos CSV usan punto y coma y UTF-8.\r\n')
    for n,(H,F) in c['T'].items():
        if n not in PRI:pon(n+'.csv',texto(H,F))
    pon('diccionario.csv',texto(*dicc(c)));pon('proyectos_3d.geojson',json.dumps(c['geo'],ensure_ascii=False,separators=(',',':')));z.close();return b.getvalue()
def dicc(c):return ['tabla','columna','significado'],[[t,h,DIC.get(h,'')] for t,(H,F) in c['T'].items() for h in H if t not in PRI]
def texto(H,F):
    s=io.StringIO();w=csv.writer(s,delimiter=';',lineterminator='\r\n');w.writerow(H);w.writerows(F);return '\ufeff'+s.getvalue()
def compara(c,dir_):
    """Compara con un cruce anterior: por código, no por totales."""
    R=lambda n:list(csv.DictReader(open(f'{dir_}/{n}.csv',encoding='utf-8-sig'),delimiter=';'));T=c['T'];o=[]
    KE=dict(proyecto_localidad=('id_proyecto','id_localidad'),menciones=('id_proyecto','anio_dato','estado','id_doc','pagina'),localidades=('id_localidad','proyectos','exclusivos','compartidos','observaciones','programas','hitos'),direccion_eje=('direccion','eje','vinculo_plan','proyectos_unicos'),programas=('id_localidad','id_programa'),hitos=('id_localidad','anio','hito'),observaciones=('id_localidad','anio_dato','indicador','valor_reportado','pagina'),convenios_por_verificar=('id_proyecto','id_convenio'),fuera_del_mapa=('id_proyecto',))
    for n,k in KE.items():
        if not os.path.exists(f'{dir_}/{n}.csv'):o.append([n,'','','','','No viene']);continue
        a=collections.Counter(tuple(z[x] for x in k) for z in R(n));H,F=T[n];con_=None
        if n=='menciones':con_={y['id'] for y in c['Y'] if y['lo']}
        if n=='convenios_por_verificar':F=[f for f in F if f[H.index('con_localidad')] and f[H.index('situacion')][:4]=='Cand']
        b=collections.Counter(tuple(str(f[H.index(x)]) for x in k) for f in F if con_ is None or f[H.index('id_proyecto')] in con_)
        o.append([n,sum(a.values()),sum(b.values()),sum((b-a).values()),sum((a-b).values()),'; '.join(' '.join(x)[:90] for x in list((b-a))[:4]+list((a-b))[:4])])
    g={f['id']:f for f in json.load(open(dir_+'/proyectos_3d.geojson',encoding='utf-8'))['features']};m={f['id']:f for f in c['geo']['features']}
    pts=lambda f:sorted(map(tuple,[f['geometry']['coordinates']] if f['geometry']['type']=='Point' else f['geometry']['coordinates']))
    mv=[i for i in g if i in m and pts(g[i])!=pts(m[i])];cl=[i for i in g if i in m and (g[i]['properties']['vinculo_plan'],g[i]['properties']['eje'],g[i]['properties']['codigo_dir'])!=(m[i]['properties']['vinculo_plan'],m[i]['properties']['eje'],m[i]['properties']['codigo_dir'])]
    o.append(['proyectos_3d.geojson',len(g),len(m),len(set(m)-set(g)),len(set(g)-set(m)),'Cambian de ubicación %d y de clasificación %d%s'%(len(mv),len(cl),': '+', '.join(mv[:8]) if mv else '')]);return o
if __name__=='__main__':
    c=construye();R=pruebas(c);mal=[r for r in R if not r[3]]
    for r in mal:print('REVISAR',r[0],r[1],'se esperaba',r[2])
    os.makedirs(S+'/datos',exist_ok=True)
    for n,(H,F) in c['T'].items():open(f'{S}/datos/{n}.csv','w',encoding='utf-8',newline='').write(texto(H,F))
    json.dump(c['geo'],open(S+'/datos/proyectos_3d.geojson','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    json.dump([dict(prueba=r[0],resultado=r[1],esperado=r[2],pasa=r[3]) for r in R],open(S+'/pruebas_datos.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    open(S+'/datos/diccionario.csv','w',encoding='utf-8',newline='').write(texto(*dicc(c)))
    open(S+'/COBERTURA.md','w',encoding='utf-8').write(informe(c,R))
    if not mal:open(P+'/datos-abiertos/historico/cruce_territorial.zip','wb').write(paquete(c))
    print({n:len(F) for n,(H,F) in c['T'].items()});print(len(R)-len(mal),'de',len(R),'pruebas')
    if len(sys.argv)>1:
        o=compara(c,sys.argv[1]);open(S+'/datos/conciliacion.csv','w',encoding='utf-8',newline='').write(texto(['tabla','filas_antes','filas_ahora','solo_ahora','solo_antes','detalle'],o))
        for x in o:print(*x,sep=' | ')
    sys.exit(bool(mal))
