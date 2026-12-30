#!/usr/bin/env python3
"""Control de consistencia del archivo histórico. Uso: python3 consistencia.py   (después de exportar_portal.py)
Clasifica las diferencias entre documentos, los proyectos parecidos, la precisión de cada ubicación y el alcance de los programas.
Reglas: no cambia ningún valor original, no une registros, no ubica en el centro de una localidad y no valida nada en nombre de la Municipalidad.
Se puede correr muchas veces: siempre parte de la base y vuelve a escribir los mismos archivos."""
import json,re,math,sqlite3,collections,datetime,sys
from difflib import SequenceMatcher
import clasificar as K, geografia as GEO
import exportar_portal as X
R=K.R;P=K.P;S=P/'inteligencia/historico';nor=K.nor
J=json.loads((R/'07_Bases_de_Datos/intermedio.json').read_text());HOY=datetime.date.today().isoformat()
IX={d['id_documento']:i for i,d in enumerate(J['inv'])};DOC={d['id_documento']:d for d in J['inv']}
# ══ 1. diferencias entre documentos ══
CAU=['Lectura de imagen (OCR)','Error de digitación','Diferencia de unidades','Diferencia de período','Diferencia metodológica','Actualización presupuestaria','Resumen y cuenta completa','Pesos de cada año y pesos sin inflación','Presupuesto y ejecución','Duplicidad','Causa desconocida','Cifra redondeada']
IO=collections.defaultdict(list)
for o in J['obs']:IO[o['id_documento'],o['pagina_pdf'],o['valor_original']].append(o)
CAT={l.split('\t')[0]:l.split('\t') for l in (R/'09_Metodologia/catalogo_indicadores.tsv').read_text().splitlines()}
def nro(t):
    """Número tal como está escrito, sin interpretar la unidad."""
    m=re.search(r'\d[\d.,]*',str(t or ''));
    if not m:return None
    q=m.group(0).rstrip('.,');q=re.sub(r'[.,](?=\d{3}(\D|$))','',q).replace(',','.')
    try:return float(q)
    except ValueError:return None
dig=lambda t:re.sub(r'\D','',(re.search(r'\d[\d.,]*',str(t or '')) or [''])[0]).rstrip('0') if re.search(r'\d',str(t or '')) else ''
def redondeo(a,b):
    """¿b es a con menos cifras? Solo cuenta si b tiene hasta tres cifras significativas y a tiene más."""
    if not a or not b:return False
    for x,y in((a,b),(b,a)):
        sy=dig('%.6f'%y if y<1 else '%f'%y if y!=int(y) else str(int(y)))
        sx=dig('%f'%x if x!=int(x) else str(int(x)))
        if len(sy)>3 or not(len(sx)>=4 or x!=int(x)) or len(sx)<=len(sy):continue
        for k in range(1,4):
            e=10**(math.floor(math.log10(abs(x)))-k+1)
            if abs(round(x/e)*e-y)<1e-6*abs(y) or abs(math.floor(x/e)*e-y)<1e-6*abs(y):
                if abs(x-y)/abs(x)<=.06 and x!=y:return True
    return False
def cambio(a,b):
    """Mismo largo y una sola cifra distinta, o dos cifras vecinas cambiadas de lugar; o falta una cifra."""
    a,b=re.sub(r'\D','',a),re.sub(r'\D','',b)
    if len(a)<3 or a==b:return ''
    if len(a)==len(b):
        d=[i for i in range(len(a)) if a[i]!=b[i]]
        if len(d)==2 and d[1]==d[0]+1 and a[d[0]]==b[d[1]] and a[d[1]]==b[d[0]]:return 'dos cifras cambiadas de lugar'
        if len(d)==1 and len(a)>4 and not(a.endswith('000') or b.endswith('000')):return 'una cifra distinta'
    elif abs(len(a)-len(b))==1:
        l,c=(a,b) if len(a)>len(b) else (b,a)
        if len(l)>5 and any(l[:i]+l[i+1:]==c for i in range(len(l))):return 'falta una cifra'
    return ''
def causa(x):
    a,b,da,db=str(x['valor_referencia'] or ''),str(x['valor_distinto'] or ''),x['documento_referencia'],x['documento_distinto'];nm=nor(x['nombre_distinto']);T=nor(a+' '+b+' '+x['nombre_distinto'])
    oa=next(iter(IO.get((da,x['pagina_referencia'],x['valor_referencia']),[])),None);ob=next(iter(IO.get((db,x['pagina_distinta'],x['valor_distinto']),[])),None)
    va,vb=(oa or {}).get('valor_numerico') or nro(a),(ob or {}).get('valor_numerico') or nro(b);ocr=any(o and o['metodo']!='Texto del documento' for o in(oa,ob))
    ta,tb=DOC[da]['tipo_documento'],DOC[db]['tipo_documento'];g=lambda c,j,e='P':(c,j,e)
    if x['tipo'].startswith('Contrad'):
        if re.search(r'es la cifra de \d{4}|es el de salud',T):return g(3,'El texto usa la cifra de otro año o de otra área, según se indica en el propio registro.')
        if 'error de escritura' in T:return g(1,'Uno de los valores tiene un punto de más; el otro está bien escrito.','E')
        if 'contrato' in T:return g(8,'Un valor es el contrato y el otro el costo total informado.')
        if re.search(r'ilegible|no se transcrib|no vienen|al cierre|textos repetidos|figura en diseno',T):return g(10,'No son dos cifras comparables: el documento está incompleto o se contradice en el texto.')
        if re.search(r'rotulo|magnitud',T):return g(2,'El rótulo dice miles de pesos y la magnitud corresponde a pesos.')
        if 'saldo inicial' in T:return g(4,'Un valor suma el saldo inicial de caja y el otro no.')
        if re.search(r'suma|detalle|partes|subtotales',T):return g(10,'El total escrito no coincide con la suma de sus partes en el mismo documento.')
    # millones escritos con palabras
    mm=lambda t:(nro(t) or 0)*(1e6 if re.search(r'mill|mill\b|\$\d+mill',str(t).lower()) else 1e3 if re.search(r'M\$',str(t)) else 1)
    pa,pb=(va,vb) if oa and ob else (mm(a),mm(b))
    if pa and pb and pa!=pb and redondeo(pa,pb):return g(11,'Es la misma cifra con menos detalle: un documento la redondea.','E')
    if pa and pb:
        r=abs(pa/pb)
        for q in(1e3,1e-3,1e6,1e-6):
            if abs(r/q-1)<.02:return g(2,'Un valor es mil o un millón de veces el otro.','E')
    if pa and pb and pa==pb:return g(2,'Es la misma cantidad escrita en unidades distintas.','E')
    if re.search(r'\b(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|semestre|trimestre|cuatrimestre|periodo|a la fecha|mensual)\b',nm):return g(3,'El nombre del dato indica que cubre solo una parte del año.')
    if re.search(r'presupuest|proyectad|estimad|programad|postulad|meta\b',nm) and not re.search(r'superavit|devengad',nm):return g(8,'Un valor es lo presupuestado y el otro lo ejecutado.')
    if re.search(r'aporte municipal|devengado|percibido',nm) and da!=db and (x['codigo'] or '').startswith('FIN'):return g(5,'Un documento posterior vuelve a informar la cifra del año.')
    c=cambio(a,b)
    if c:return g(0 if ocr else 1,('Una de las dos cifras se leyó desde una imagen: ' if ocr else 'Los números son casi iguales: ')+c+'.')
    if x['codigo']=='SAL_006':return g(4,'Las cuentas publican dos cálculos del aporte por persona inscrita, con una diferencia estable cada año.')
    if {ta,tb}&{'Resumen'} and ta!=tb and DOC[da]['anio_gestion']==DOC[db]['anio_gestion']:return g(6,'La cuenta completa y su resumen informan cifras distintas del mismo año.')
    if re.search(r'grafico|tabla|segun|cesfam|urbano|rural|escuelas|jardin|liceo|unidad|departamento|total comunal|catastro|activas|vigentes|solo|sin ',nm):return g(4,'El nombre del dato indica una definición o un alcance distinto.')
    if DOC[da]['anio_gestion']!=DOC[db]['anio_gestion'] and (x['codigo'] or '').startswith('FIN'):return g(5,'Una cuenta posterior vuelve a informar la cifra del año.')
    if da==db and x['codigo']:return g(4,'El mismo documento usa dos formas de contar el dato en páginas distintas.')
    return g(10,'Los documentos no permiten saber por qué difieren.')
UNI={'CLP':'pesos'}
# valores ya normalizados de cada serie, para saber cuántos documentos respaldan cada cifra
VS=collections.defaultdict(lambda:collections.defaultdict(set))
for o in J['obs']:
    if o['codigo'] and o['valor_numerico'] is not None and o['nivel_confianza'] in 'AB':VS[o['codigo'],o['area_financiera'] or '',o['anio_gestion']][round(o['valor_numerico'],2)].add(o['id_documento'])
def variacion(a,b):
    """Una tasa solo se calcula sobre una base positiva y sin cambio de signo. Devuelve (porcentaje, motivo)."""
    if a is None or b is None:return None,'Sin dos números comparables'
    if a*b<0:return None,'Cambia de signo'
    if a==0:return None,'La base es cero'
    if a<0:return None,'La base es negativa'
    return round((b-a)/a*100,1),''
def vecino(x,vb):
    """¿La cifra distinta es la que la serie informa para el año anterior o siguiente? Exige más de dos cifras significativas."""
    if vb is None or not x['codigo'] or not x['anio'] or len(dig(str(vb)))<3:return None
    for y in(x['anio']-1,x['anio']+1):
        if round(vb,2) in VS[x['codigo'],x['area'] or '',y] and round(vb,2)!=0:return y
PORC={c for c,l in CAT.items() if len(l)>2 and l[2]=='%'}
CONF_D={0:'Media',1:'Media',2:'Alta',3:'Media',4:'Media',5:'Media',6:'Media',7:'Media',8:'Media',9:'Baja',10:'Sin causa',11:'Alta'}
def diferencias():
    F=[]
    for x in J['dif']:
        c,j,e=causa(x);o=next(iter(IO.get((x['documento_distinto'],x['pagina_distinta'],x['valor_distinto']),[])),None);oa=next(iter(IO.get((x['documento_referencia'],x['pagina_referencia'],x['valor_referencia']),[])),None)
        cat=CAT.get(x['codigo'] or '');ad=round(o['valor_numerico']-oa['valor_numerico'],2) if o and oa and o['valor_numerico'] is not None and oa['valor_numerico'] is not None else None
        na,nb=(oa or {}).get('valor_numerico'),(o or {}).get('valor_numerico');pc,mo=variacion(na,nb) if (x['codigo'] or '') not in PORC else (None,'Es un porcentaje: la diferencia va en puntos');k=(x['codigo'],x['area'] or '',x['anio']);ra=len(VS[k].get(round(na,2),())) if na is not None and x['codigo'] else 0;rb=len(VS[k].get(round(nb,2),())) if nb is not None and x['codigo'] else 0
        y=vecino(x,nb) if c in(4,10) else None
        if y:c,j,e=3,'La misma cifra aparece como dato de %d. Un documento puede haberla puesto en otro año.'%y,'P'
        d=(cat[3] if cat else (o or {}).get('direccion')) or '';u=(cat[2] if cat else (o or {}).get('unidad')) or ''
        F.append(dict(id=x['id'],tipo=x['tipo'],anio=x['anio'],codigo=x['codigo'] or '',area=x['area'] or '',indicador=cat[1] if cat else x['nombre_distinto'],direccion=d,doc_a=x['documento_referencia'],pag_a=x['pagina_referencia'],valor_a=x['valor_referencia'],doc_b=x['documento_distinto'],pag_b=x['pagina_distinta'],valor_b=x['valor_distinto'],nombre_b=x['nombre_distinto'],
            dif_abs=ad,dif_pct=pc,motivo_sin_pct=mo,normal_a=na,normal_b=nb,documentos_a=ra,documentos_b=rb,confianza=CONF_D[c] if e!='E' else 'Alta',unidad=UNI.get(u,u),causa=CAU[c],causa_ix=c,estado='Explicada documentalmente' if e=='E' else 'Requiere revisión municipal' if c==10 else 'Explicación propuesta',valor_sel=x['valor_referencia'] if x['codigo'] else '',justificacion=j,evidencia=((o or {}).get('fragmento_respaldo') or '')[:200],fecha_validacion=''))
    return F
# ══ 2. proyectos parecidos ══
TPD=['Duplicado probable','Mismo proyecto en años distintos','Etapa o versión posterior','Cambio de monto o de contrato','Mismo proyecto con otro nombre','Iniciativa relacionada','Proyectos distintos con nombre parecido']
def duplicados():
    V={p['id_proyecto']:p for p in J['proy']};E=collections.defaultdict(list)
    for e in J['estados']:E[e['id_proyecto']].append(e)
    par=set()
    for a,l in K.parecidos([dict(id=p['id_proyecto'],n=p['nombre'],bip=p['bip']) for p in J['proy']]).items():
        for b in l:par.add(tuple(sorted((a,b),key=lambda i:(V[i]['primer_anio'],V[i]['ultimo_anio'],i))))
    MAN=re.compile(r'(?i)mantenci[oó]n|mejoramientos? (en|de espacios|en instalaciones|liceo|escuela|integral)|bacheo|calzada|reparaci[oó]n(es)? (de )?(bacheo|calzada)|demarcaci|[aá]reas verdes')
    F=[]
    for a,b in sorted(par):
        p,q=V[a],V[b];ma={e['monto_clp'] for e in E[a] if e['monto_clp']};mb={e['monto_clp'] for e in E[b] if e['monto_clp']};na,nb=nor(p['nombre']),nor(q['nombre']);sim=round(SequenceMatcher(None,na,nb).ratio(),2);ya,yb={e['anio'] for e in E[a]},{e['anio'] for e in E[b]}
        ig=bool(ma&mb);rel=min((abs(x-y)/max(x,y) for x in ma for y in mb),default=None);hue=max(0,q['primer_anio']-p['ultimo_anio']);dir_=p['direccion']==q['direccion'];cr=[]
        if ig:cr.append('mismo monto')
        elif rel is not None:cr.append('montos con %d %% de diferencia'%round(rel*100))
        else:cr.append('sin monto para comparar')
        cr.append('coinciden en un año' if ya&yb else 'años seguidos' if hue<=1 else '%d años entre uno y otro'%hue);cr.append('misma dirección' if dir_ else 'direcciones distintas');cr.append('nombre %d %% igual'%round(sim*100))
        gen=MAN.search(p['nombre']) or MAN.search(q['nombre'])
        if ig and ya&yb:t=0
        elif ig:t=1 if sim>=.8 else 4
        elif rel is None and ya&yb and sim>=.85:t=0
        elif gen and (hue>=1 or (rel or 0)>.12):t=5
        elif rel is not None and rel<=.35 and sim>=.7 and (ya&yb or hue<=2):t=3
        elif rel is None and hue<=2:t=4 if sim<.9 else 1
        elif hue>=3 or (rel or 0)>.35:t=5 if sim>=.8 else 6
        else:t=5
        F.append(dict(a=a,nombre_a=p['nombre'],anios_a=f"{p['primer_anio']}-{p['ultimo_anio']}",b=b,nombre_b=q['nombre'],anios_b=f"{q['primer_anio']}-{q['ultimo_anio']}",tipo=TPD[t],tipo_ix=t,criterios='; '.join(cr),similitud=sim,estado='Pendiente de revisión',decision='',fecha=''))
    return F
# ══ 3. ubicación de proyectos ══
SEG=X.SEG
def geo(prs):
    """prs: filas de proyectos.json. Devuelve la ubicación de cada una y completa la localidad cuando el recinto, la calle o la población la determinan."""
    sub=json.loads((P/'subdere-geo.json').read_text());t=(P/'subdere-data.js').read_text();SB={p['id']:p for p in json.JSONDecoder().raw_decode(t[t.index('{'):])[0]['proyectos']}
    st=lambda n:frozenset(re.sub(r'(es|s)$','',w) if len(w)>4 else w for w in nor(n).split() if w not in K.VACIO);SW=[(st(SB[p['id']]['nombre']),SB[p['id']],[q for q in p['puntos'] if q['prec']!='localidad']) for p in sub['proyectos']]
    OB={str(o['c']).split('-')[0]:o for o in json.loads((P/'vecinos/obras.json').read_text())['obras'] if re.match(r'\d{7,8}(-|$)',str(o['c'])) and o['p']}
    U={};LIN={};amb=0
    for p in prs:
        p[14]=[z for z in p[14] if z[1]!='G'];del p[23:]
        if SEG.search(p[1]) or re.search(r'(?i)alarma|c[aá]mara',p[1]):niv=7 if p[14] else 8 if p[16] else 9;p.append(niv);p.append(alc(p));continue
        loc=[i for i,b in p[14] if i.startswith('loc')];x=nor(p[1]+' '+p[11]);u=None
        if p[2].split('-')[0] in OB:
            o=OB[p[2].split('-')[0]];u=dict(n=o['n'],niv=4 if o.get('k') else 3,y=o['p'][0][1],x=o['p'][0][0],t='Obra con código BIP',f='Banco Integrado de Proyectos y '+GEO.OSM,fe='2026-12-25',m='Código BIP',c='Alta')
        if not u and p[15]>=0:
            r=K.REC[p[15]];u=dict(n=r['n'],niv=3,y=r['y'],x=r['x'],t='Escuela o centro de salud',f=r['f'],fe='2026',m='Nombre del recinto',c='Alta')
        if not u:
            w=st(p[1]);z=[(len(w&s)/len(w|s),k,s,o,pt) for k,(s,o,pt) in enumerate(SW) if pt and len(w)>=3 and abs((o['anio'] or 0)-p[3])<=6];z=max(z,default=None,key=lambda q:q[0])
            if z and z[0]>=.62:
                q=z[4][0];u=dict(n=q['ref'],niv={'tramo':4,'calle':4,'villa':5,'lugar':3}[q['prec']],y=q['lat'],x=q['lon'],t='Proyecto SUBDERE',f='SUBDERE y '+GEO.OSM,fe='2026-12-12',m='Nombre parecido en SUBDERE ('+z[3]['cod']+')',c='Media')
        if not u:
            r=GEO.recinto(x,loc)
            if r:u=dict(n=r['n'],niv=r['niv'],y=r['y'],x=r['x'],t=r['t'],f=r['f'],fe=r['fe'],m='Nombre del recinto' if r['niv']==3 else 'Nombre de la población o villa',c='Media')
        if not u:
            r=GEO.calle(x,loc)
            if r and 'amb' in r:amb+=1
            elif r:LIN[r['n']+'|'+r['l']]=r['g'];u=dict(n=r['n'],niv=4,y=r['y'],x=r['x'],t='Calle',f=r['f'],fe=r['fe'],m='Nombre de la calle',c='Media',g=r['n']+'|'+r['l'])
        if u and u['t']=='Barrio':u['niv']=6;u['m']='Nombre del barrio o sector'
        if u:
            uv=GEO.uv(u['y'],u['x']);l=GEO.locd(u['y'],u['x'],uv) if uv else ''
            if l and not any(i.startswith('loc') for i,b in p[14]):p[14].append([l,'G'])
            if uv and not any(i==uv for i,b in p[14]) and not any(i.startswith('uv') for i,b in p[14]):p[14].append([uv,'G'])
            U[p[0]]=[u['niv'],round(u['y'],5),round(u['x'],5),u['n'],u['t'],u['f'],u['fe'],u['m'],u['c'],1 if u['c']!='Alta' else 0]+([u['g']] if 'g' in u else [])
        p.append(u['niv'] if u else 7 if any(i.startswith('loc') for i,b in p[14]) else 6 if p[14] else 8 if p[16] else 9);p.append(alc(p))
    return U,LIN,amb
REG=re.compile(r'(?i)\b(provincia|provincial|cachapoal|intercomunal|universidad regional|dirigentes sociales regionales)\b')
def alc(p):
    """0 exclusivo de una localidad · 1 compartido · 2 comunal · 3 regional · 4 sin ubicación"""
    n=len({i for i,b in p[14] if i.startswith('loc')})
    return 3 if REG.search(p[1]) else 1 if n>1 else 0 if n==1 or p[14] else 2 if p[16] else 4
# ══ 4. alcance de los programas ══
POB=[('Personas mayores',r'adultos? mayor|personas? mayor|vinculos|autovalente'),('Niñez y adolescencia',r'ninez|ninos?|ninas?|infan|adolescen|jardin|preescolar|crece contigo|\boln\b|juguete|escolar|estudiant|escuela|liceo|\bsep\b|\bpie\b|preuniversitario|pro retencion|buen comienzo|habilidades para la vida|madis|\bjec\b'),('Mujeres',r'mujer|jefas de hogar|maternidad|embaraz|lactancia'),('Jóvenes',r'juvent|joven|jovenes'),('Personas con discapacidad',r'discapacidad|rehabilitacion|inclusion'),('Pueblos originarios',r'indigena|pueblos originarios|mapuche'),('Personas migrantes',r'migrante'),('Personas en situación de calle o de vulnerabilidad',r'calle\b|puente|etico familiar|seguridades y oportunidades|chile solidario|proteccion social|ayudas sociales|asistencial|familias? '),
 ('Personas que trabajan o emprenden',r'omil|empleo|emprend|microempresa|fomento|sercotec|sence|temporer|prodesal|agricultor|laboral'),('Vecinos y organizaciones',r'vecin|organizacion|fondeve|fondecu|dirigent|barrio|comunitari|quiero mi barrio|participa'),('Pacientes de la salud municipal',r'cesfam|salud|odontolog|ges\b|inmuniz|vacun|cardiovasc|ira era|resolutividad|sonrisas|oftalmolog|podolog'),('Funcionarios municipales',r'funcionari')]
SIGI={'SERNAM','SENDA','SENCE','JUNJI','INDAP','CONACE','MINSAL','MINEDUC','SERVIU','SERCOTEC','FOSIS','DIDECO','SENAMA','INJUV','CESFAM','DAEM','SERNAMEG','SUBDERE','MINVU'}
CAT_P=['Programa comunal','Programa territorializado','Programa con cobertura múltiple','Programa con población objetivo identificada','Programa sin cobertura geográfica documentada']
def programas():
    raw=json.loads((S/'programas.json').read_text());M=collections.defaultdict(list)
    for m in J['progm']:M[m['id_programa'][4:]].append(m)
    GN=set('programa programas plan proyecto taller talleres municipal municipales comunal rengo servicio apoyo atencion fondo departamento oficina escuela escuelas actividad actividades integral familiar comunitario comunitaria jornada'.split())
    OL=[(nor(o['nombre_original']+' '+(o['fragmento_respaldo'] or '')),o) for o in J['obs'] if o['nivel_confianza'] in 'AB'];O=[(t,o,K.territorio(o['nombre_original'],o['lugar'],o['id_territorio'] or '')[0]) for t,o in OL if len(t)<900]
    O=[(' '+t,o,l) for t,o,l in O if l];TOT=[' '+t for t,o in OL];A={}
    for p in raw['prog']:
        pid=p[7];n=nor(p[0]);w=[re.sub(r'(es|s|a|o)$','',x) if len(x)>5 else x for x in n.split() if len(x)>3 and x not in K.VACIO and x not in GN];sig=[x for x in re.findall(r'\(([A-ZÁÉÍÓÚ]{3,})\)',p[0]) if x not in SIGI];txt=' '.join(nor(m['nombre_en_documento']+' '+(m['fragmento_respaldo'] or '')) for m in M[pid]);L={};ev=[]
        for m in [None]+M[pid]:
            for i,b in K.territorio(p[0] if m is None else m['nombre_en_documento'],'','')[0]:
                if i.startswith('loc'):L[i]=1
                if m is None and not ev and i.startswith('loc'):ev.append([i,'El nombre del programa indica el lugar',M[pid][0]['anio'],IX[M[pid][0]['id_documento']],M[pid][0]['pagina_pdf']])
        # datos que nombran el programa completo y un lugar
        # una palabra genérica no basta: el nombre completo tiene que aparecer en pocos registros de la base
        tot=sum(all(' '+x in t for x in w) for t in TOT) if w else 0;ok=bool(w) and (len(w)>=2 and tot<=80 or len(w)==1 and len(w[0])>=7 and tot<=15);nomb=set(L)
        if ok or sig:
            for t,o,l in O:
                if (ok and all(' '+x in t for x in w)) or any(' '+nor(s)+' ' in t+' ' for s in sig if len(s)>3):
                    for i,b in l:
                        if i.startswith('loc') and i not in L:L[i]=1;ev.append([i,(o['nombre_original'])[:120],o['anio_gestion'],IX[o['id_documento']],o['pagina_pdf']])
        po=[k for k,(g,r) in enumerate(POB) if re.search(r'\b(?:'+r+')',n)]
        com=bool(re.search(r'toda la comuna|en la comuna|comunal|comuna de rengo',txt+' '+n));c=2 if len(L)>1 else 1 if nomb else 0 if com else 3 if po else 4
        A[pid]=[c,sorted(L),po,ev[:6]]
    return A
def nombres():
    """Nombres con que cada programa aparece y posibles equivalencias entre programas de la misma dirección. Nada se une."""
    c=collections.defaultdict(list);VA=set('programa programas plan de del la el los las en y a para con municipal comunal taller talleres proyecto fondo rengo'.split());cl=lambda n:frozenset(re.sub(r'(es|s)$','',w) for w in nor(n).split() if w not in VA and len(w)>1)
    for m in sorted(J['progm'],key=lambda m:m['anio']):
        l=c[m['id_programa'][4:]];n=m['nombre_en_documento']
        if not l or cl(l[-1][1])!=cl(n):l.append([m['anio'],n])
    N={k:v for k,v in c.items() if len(v)>1};P=[(p['id_programa'][4:],cl(p['programa']),p['direccion']) for p in J['prog']];E=[]
    for i,(a,x,d) in enumerate(P):
        for b,y,e in P[:i]:
            if d==e and x and y and not any(w.isdigit() for w in x^y) and len(x&y)/len(x|y)>=.7:E.append([b,a,round(len(x&y)/len(x|y),2)])
    return N,E
# ══ salida ══
def main():
    D=diferencias();U_=duplicados();prs=json.loads((S/'proyectos.json').read_text());antes=sum(1 for p in prs if any(b!='G' for i,b in p[14]));U,LIN,amb=geo(prs);PG=programas();c=collections.Counter
    X.esc(S/'proyectos.json',prs);dp=json.loads((S/'proyectos.json').read_text())
    BUST={p['id_proyecto'][4:] for p in J['proy']};assert BUST=={p[0] for p in prs}
    v=R/'07_Bases_de_Datos/validaciones.json';RV=json.loads(v.read_text()) if v.exists() else {};HV=RV.get('hojas',{})
    for x in D:
        q=HV.get('Discrepancias',{}).get(x['id'])
        if q:x['estado']={'Confirmar':'Validada institucionalmente','Corregir':'Validada institucionalmente','Rechazar asociación':'Descartada justificadamente','Requiere antecedentes':'En análisis'}[q['decision']];x['fecha_validacion']=q['fecha']
    for x in U_:
        q=HV.get('Duplicados',{}).get('DUP-%s-%s'%(x['a'][4:],x['b'][4:]))
        if q:x['decision'],x['fecha'],x['estado']=q['decision'],q['fecha'],'Revisado por la dirección'
    con=dict(fecha=HOY,cau=CAU,tpd=TPD,catp=CAT_P,pob=[x[0] for x in POB],niv=GEO.NIV,
        dif=[[x['id'],x['anio'],x['indicador'],x['direccion'],IX[x['doc_a']],x['pag_a'],x['valor_a'],IX[x['doc_b']],x['pag_b'],x['valor_b'],x['nombre_b'],x['dif_abs'],x['dif_pct'],x['unidad'],x['causa_ix'],{'Requiere revisión municipal':0,'Explicada documentalmente':1,'Explicación propuesta':2,'En análisis':3,'Validada institucionalmente':4,'Descartada justificadamente':5}[x['estado']],x['justificacion'],x['codigo'],x['area'],x['tipo'],x['normal_a'],x['normal_b'],x['motivo_sin_pct'],x['documentos_a'],x['documentos_b'],x['confianza'],x['evidencia']] for x in D],
        dup=[[x['a'][4:],x['b'][4:],x['tipo_ix'],x['criterios'],x['similitud']] for x in U_],prg=PG)
    fusion=len({tuple(sorted((x['a'],x['b']))) for x in U_ if x['tipo_ix'] in(0,1,4)})
    con['nom'],con['eqp']=nombres()
    con['k']=dict(nom=len(con['nom']),eqp=len(con['eqp']),antes_ub=antes,ub=sum(1 for p in prs if p[14]),amb=amb,reg=len(prs),ap=len(J['estados']),pares=len(U_),proy_dup=len({i for x in U_ for i in(x['a'],x['b'])}),fus=fusion,niv={k:v for k,v in sorted(c(p[23] for p in prs).items())},alc={k:v for k,v in sorted(c(p[24] for p in prs).items())},cau=c(x['causa'] for x in D),exp=sum(x['estado']=='Explicada documentalmente' for x in D),tpd=c(x['tipo'] for x in U_),catp=c(CAT_P[v[0]] for v in PG.values()))
    val=RV.get('decisiones',{})
    # medición de cada versión: la primera fila es la situación publicada antes de esta revisión
    con['ver']=[['Medida','45.481','45.482','45.483'],['Proyectos con localidad',674,952,con['k']['ub']],['Proyectos con un punto de recinto, calle o población',347,712,len(U)],['Diferencias con una causa propuesta',0,202,sum(x['causa']!='Causa desconocida' for x in D)],['Diferencias explicadas sin duda',0,18,con['k']['exp']],['Pares de proyectos parecidos con relación propuesta',0,42,len(U_)],['Programas con su alcance clasificado',0,623,len(PG)],['Programas que nombran una localidad',0,41,sum(bool(x[1]) for x in PG.values())],['Registros con relación al PLADECO validada por la Municipalidad',0,0,sum(x['decision']=='Confirmar' for x in val.values())]]
    X.esc(S/'control.json',con);X.esc(S/'ubicacion.json',dict(fecha=HOY,campos=['nivel','latitud','longitud','nombre en la fuente','tipo','fuente','fecha de la fuente','método','confianza','necesita revisión','calle'],p=U,calles=LIN,dic=[[g['n'],g['v'],g['t'],g['niv'],g['y'],g['x'],g['u'],g['l'],g['f'],g['fe']] for g in GEO.G]))
    b=json.loads((S/'base.json').read_text());b['k']['ub']=con['k']['ub'];b['k']['ub0']=antes;X.esc(S/'base.json',b)
    sql(D,U_,prs,U,PG);json.dump(dict(D=D,U=U_),open(R/'07_Bases_de_Datos/control.json','w'),ensure_ascii=False)
    print(json.dumps(con['k'],ensure_ascii=False,indent=1))
    return D,U_,prs,U,PG
def sql(D,U_,prs,U,PG):
    q=sqlite3.connect(R/'07_Bases_de_Datos/Base_Historica_Rengo.sqlite')
    def tab(n,cols,F):
        q.execute(f'drop table if exists "{n}"');q.execute(f'create table "{n}" ({",".join(chr(34)+c+chr(34) for c in cols)})');q.executemany(f'insert into "{n}" values ({",".join("?"*len(cols))})',F)
    kd=[k for k in D[0] if k!='causa_ix'];tab('20_control_diferencias',kd,[[x[k] for k in kd] for x in D])
    kd=[k for k in U_[0] if k!='tipo_ix'];tab('21_correspondencia_proyectos',kd,[[x[k] for k in kd] for x in U_])
    AL=['Exclusivo de una localidad','Compartido entre localidades','Alcance comunal','Alcance regional','Sin ubicación identificada']
    tab('22_ubicacion_proyectos',['id_proyecto','nivel','precision','alcance','latitud','longitud','nombre_en_la_fuente','tipo','fuente','fecha_fuente','metodo','confianza','necesita_revision','territorios'],[['PRY-'+p[0],p[23],GEO.NIV[p[23]],AL[p[24]],*(U.get(p[0]) and [U[p[0]][1],U[p[0]][2],*U[p[0]][3:10]] or [None]*9),' '.join(i+':'+b for i,b in p[14])] for p in prs])
    tab('23_diccionario_geografico',['nombre','variantes','tipo','nivel','latitud','longitud','unidad_vecinal','localidad','fuente','fecha'],[[g['n'],'; '.join(g['v']),g['t'],g['niv'],g['y'],g['x'],g['u'],g['l'],g['f'],g['fe']] for g in GEO.G])
    tab('24_alcance_programas',['id_programa','categoria','localidades','poblacion_objetivo','evidencia'],[['PRG-'+k,CAT_P[v[0]],' '.join(v[1]),'; '.join(POB[i][0] for i in v[2]),json.dumps(v[3],ensure_ascii=False)] for k,v in PG.items()])
    tab('25_codigos_ausencia',['codigo','significado'],[['0','Valor cero confirmado'],['SD','Sin dato'],['SDOC','Sin documento localizado'],['NA','No aplica'],['REC','Recuperado desde otra cuenta'],['PV','Pendiente de validación'],['OCR','Lectura de documento dudosa'],['NC','No comparable']]);q.commit();q.close()
if __name__=='__main__':main()
