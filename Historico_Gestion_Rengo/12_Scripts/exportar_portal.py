#!/usr/bin/env python3
"""Archivos que lee la sección «Histórico de la gestión municipal» del Portal PLADECO. Uso: python3 exportar_portal.py
Publica solo datos con confianza A o B (más los puntos de serie marcados con advertencia). No publica el texto de las páginas:
el índice de palabras guarda en qué página aparece cada palabra, no las frases. No sube nada: solo escribe archivos."""
import json,re,sqlite3,collections,shutil,tempfile,subprocess,sys,os,unicodedata
from pathlib import Path
import clasificar as K
R=Path(__file__).resolve().parent.parent;BD=R/'07_Bases_de_Datos';P=R.parent/'Portal_PLADECO'
S=P/'inteligencia/historico';D=P/'datos-abiertos/historico'
J=json.loads((BD/'intermedio.json').read_text());C=sqlite3.connect(BD/'Base_Historica_Rengo.sqlite');C.row_factory=sqlite3.Row
q=lambda s:[dict(r) for r in C.execute(s)]
sa=lambda t:''.join(c for c in unicodedata.normalize('NFD',t.lower()) if unicodedata.category(c)!='Mn')
def corta(t,n):
    t=' '.join(str(t or '').split());return t if len(t)<=n else t[:n].rsplit(' ',1)[0]+'…'
def n(v):return int(v) if isinstance(v,float) and v==int(v) else v
def esc(f,o):
    f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(o,ensure_ascii=False,separators=(',',':')),encoding='utf-8');return f.stat().st_size
DOC=J['inv'];IX={d['id_documento']:i for i,d in enumerate(DOC)}
def enlace(d):
    u=d['url_original'] or d['url_alternativa']
    return (d['url_alternativa'] or u) if u and u.endswith('.zip') else u
OK=[o for o in J['obs'] if o['nivel_confianza'] in 'AB'];POR={o['id_observacion']:o for o in J['obs']}
def base():
    cat={}
    for l in (R/'09_Metodologia/catalogo_indicadores.tsv').read_text().splitlines():
        a=l.split('\t');cat[a[0]]=dict(n=a[1],u=a[2],d=a[3],t=a[4],x=a[5] if len(a)>5 else '')
    G=collections.defaultdict(list)
    for s in J['series']:
        o=POR[s['id_observacion']];G[(s['codigo'],s['area'] or '')].append([s['anio'],n(o['valor_numerico']),n(o['valor_clp_real_2025']),IX[o['id_documento']],o['pagina_pdf'],o['nivel_confianza'],s['nota'] or '',corta(o['fragmento_respaldo'],150)])
    ser=[dict(c=c,a=a,**{k:cat[c][k] for k in 'nudtx'},p=sorted(p)) for (c,a),p in sorted(G.items())]
    cta=collections.Counter((o['direccion'],o['anio_gestion']) for o in OK);dirs=[]
    uni=collections.defaultdict(lambda:collections.defaultdict(set))
    for u in J['unidades']:
        for a in re.findall(r'\d{4}',str(u['anios'])):uni[u['codigo_direccion']][u['nombre_historico']].add(int(a))
    for d in q('select * from "03_direcciones"'):
        k=d['codigo'];dirs.append(dict(k=k,n=d['direccion'],e=d['eje'],a={a:v for (x,a),v in sorted(cta.items(),key=str) if x==k},py=sum(p['direccion']==k for p in J['proy']),pr=sum(p['direccion']==k for p in J['prog']),
            h=[[nm,min(s),max(s)] for nm,s in sorted(uni[k].items(),key=lambda x:min(x[1])) if s]))
    docs=[dict(id=d['id_documento'],a=d['anio_gestion'],t=d['tipo_documento'],pg=d['numero_paginas'],mb=round(d['tamano_bytes']/1e6,1),u=enlace(d),nf=d['nombre_normalizado'],h=d['hash_sha256'],o=d['paginas_con_ocr'],ni=sum(1 for o in OK if o['id_documento']==d['id_documento']),py=d['cantidad_proyectos'],co=d['complementario'],ob=d['observaciones'] or '',dd=sorted({o['direccion'] for o in OK if o['id_documento']==d['id_documento'] and o['direccion']})) for d in DOC]
    falt=collections.defaultdict(dict)
    for f in J['faltantes']:
        if f['estado']!='OK':falt[f['codigo']+'|'+(f['area'] or '')][f['anio']]=f['estado']
    ejes=collections.Counter((o['eje'],o['tipo_vinculo']) for o in OK if o['eje']);vin={}
    for (e,t),v in ejes.items():vin.setdefault(e,{})[t]=v
    lv=collections.Counter(o['nivel_confianza'] for o in J['obs'])
    for x,d in zip(docs,DOC):x.update(ap=d['anio_publicacion'],fi=d['fecha_descarga'][:10],ev=d['estado_validacion'],oc=round(d['confianza_media_ocr'] or 0,2))
    uni=collections.defaultdict(list)   # nombres históricos: [nombre, primer año, último año, de quién dependía, documento, página]
    for u in J['unidades']:uni[u['codigo_direccion']].append([u['nombre_historico'],u['primer_anio'],u['ultimo_anio'],u['depende_de'] or '',IX.get(u['id_documento'],-1),u['pagina_pdf']])
    o=dict(fecha=DOC[0]['fecha_descarga'][:10],docs=docs,series=ser,dirs=dirs,falt=falt,vin=vin,obj=[[x['id_objetivo'],x['eje'],x['objetivo']] for x in J['objetivos']],
        uni={k:sorted(v,key=lambda x:(x[1] or 0,x[0])) for k,v in uni.items()},rec=[[x['n'],round(x['y'],6),round(x['x'],6),x['t'],x['f']] for x in K.REC],fon=[x[0] for x in K.FON]+['Otras fuentes'],tip=[x[0] for x in K.TIP]+['Otros'],
        hitos=[[h['anio'],h['hito'],h['eje'],IX[h['id_documento']],h['pagina_pdf'],h['lugar'] or '',[i for i,b in K.territorio(h['hito'],h['lugar'],h['id_territorio'] or '')[0]]] for h in sorted(J['hitos'],key=lambda h:h['anio'])],
        k=dict(docs=len(DOC),pag=sum(d['numero_paginas'] for d in DOC),ocr=sum(d['paginas_con_ocr'] for d in DOC),obs=len(J['obs']),pub=len(OK),py=len(J['proy']),pr=len(J['prog']),cv=len(J['conv']),dif=len(J['dif']),niv=lv,ser=len(ser),dat=len(J['series'])))
    print('base',esc(S/'base.json',o))
VIN={'Correspondencia funcional verificada':'B','Coincidencia temática':'C'}   # nadie ha validado institucionalmente un vínculo: no hay nivel A
def observaciones():
    G=collections.defaultdict(list)
    for o in OK:G[o['anio_gestion']].append([o['direccion'] or '',o['indicador'] if o['codigo'] else o['nombre_original'],o['valor_original'],n(o['valor_numerico']),o['unidad'] or '',o['codigo'] or '',o['area_financiera'] or '',IX[o['id_documento']],o['pagina_pdf'],corta(o['fragmento_respaldo'],140),o['nivel_confianza'],o['eje'],o['lugar'] or '',o['unidad_historica'] or '',corta(o['observaciones'],160),VIN.get(o['tipo_vinculo'],'D'),[i for i,b in K.territorio(o['nombre_original'],o['lugar'],o['id_territorio'] or '')[0]]])
    t=0
    for a,F in G.items():t+=esc(S/f'obs/{a}.json',sorted(F,key=lambda x:(x[0],x[7],x[8])))
    print('obs',sum(map(len,G.values())),t)
def fondo(t):
    v={}
    for x in re.split(r'\s*;\s*',t or ''):v.setdefault(re.sub(r'[^a-z0-9]','',sa(x)),x)
    return '; '.join(v.values())
SEG=re.compile(r'(?i)c[aá]maras? de (video ?)?(seguridad|vigilancia)|mantenimiento de c[aá]maras|alarma|televigilancia')
def reserva(t):
    """Seguridad: no se publica en qué recinto hay cámaras o alarmas."""
    return re.sub(r'\s+-\s+(Liceo|Escuela|Jard[ií]n|Sala|CESFAM|Posta|Colegio).*$','',t or '',flags=re.I)
def proyectos():
    E=collections.defaultdict(list)
    for e in J['estados']:E[e['id_proyecto']].append([e['anio'],e['estado'],n(e['monto_clp']),IX[e['id_documento']],e['pagina_pdf'],corta(e['fragmento_respaldo'],120),corta(e['nombre_en_documento'],160)])
    F=[[p['id_proyecto'][4:],p['nombre'],p['bip'] or '',p['primer_anio'],p['ultimo_anio'],p['ultimo_estado'],fondo(p['fuente_financiamiento']),n(p['monto_minimo_informado']),n(p['monto_maximo_informado']),p['direccion'] or '',p['eje'],p['lugar'] or '',p['id_territorio'] or '',sorted(E[p['id_proyecto']],key=lambda x:x[0])] for p in J['proy']]
    DUP=K.parecidos([dict(id=p['id_proyecto'],n=p['nombre'],bip=p['bip']) for p in J['proy']])
    for x,p in zip(F,J['proy']):
        t,rc,co=K.territorio(p['nombre'],p['lugar'],p['id_territorio'] or '')
        x+=[t,rc,co,K.fondo(p['fuente_financiamiento']),K.tipo(p['nombre']),p['id_objetivo'] or '',VIN.get(p['tipo_vinculo'],'D'),int('revisar' in p['revision']),[k[4:] for k in DUP.get(p['id_proyecto'],[])]]
    for x in F:
        if SEG.search(x[1]):x[14]=[];x[15]=-1;x[16]=0
        if SEG.search(x[1]):x[1]=reserva(x[1]);x[11]=x[12]='';x[13]=[[*e[:6],reserva(e[6])] for e in x[13]]
    b_=json.loads((S/'base.json').read_text());b_['k'].update(ub=sum(1 for x in F if x[14]),ps=sum(p['direccion']=='DIDECO' for p in J['prog']));esc(S/'base.json',b_)  # conteos que muestra la portada
    print('proyectos',len(F),esc(S/'proyectos.json',sorted(F,key=lambda x:(-x[4],x[1]))))
    M=collections.defaultdict(list)
    for m in J['progm']:M[m['id_programa']].append([m['anio'],IX[m['id_documento']],m['pagina_pdf']])
    print('programas',esc(S/'programas.json',dict(prog=[[p['programa'],p['direccion'] or '',p['eje'],sorted({x[0] for x in M[p['id_programa']]}),sorted(M[p['id_programa']]),VIN.get(p['tipo_vinculo'],'D'),p['id_objetivo'] or '',p['id_programa'][4:]] for p in sorted(J['prog'],key=lambda p:sa(p['programa']))],
        conv=[[c['anio'],c['materia'],c['institucion'] or '',n(c['monto_clp']),IX[c['id_documento']],c['pagina_pdf']] for c in sorted(J['conv'],key=lambda c:-c['anio'])])))
    ix=lambda k:IX.get(k,-1)
    print('diferencias',esc(S/'diferencias.json',[[x['tipo'],x['codigo'] or '',x['anio'],x['area'] or '',x['valor_referencia'],ix(x['documento_referencia']),x['pagina_referencia'],x['valor_distinto'],corta(x['nombre_distinto'],140),ix(x['documento_distinto']),x['pagina_distinta'],x['diferencia_pct'],x['tratamiento']] for x in J['dif']]))
VAC=set('que con los las del por para una uno unos unas como mas sus este esta estos estas ese esa sin son fue han sobre entre desde hasta tambien the and'.split())
def indice():
    """Solo entran palabras que en algún documento aparecen escritas en minúscula, o nombres de lugares: así no quedan apellidos ni nombres."""
    W=re.compile(r'[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{3,}');pg=q('select id_documento d,pagina_pdf p,texto t,con_ocr o from "02_paginas" order by 1,2')
    menor=set();T=json.loads((BD/'territorios_portal.json').read_text());lug={w for t in T['loc'] for w in sa(t['n']).split() if len(w)>2}
    V=collections.defaultdict(lambda:collections.defaultdict(set))
    for x in pg:
        for w in W.findall(x['t'] or ''):
            if w.islower():menor.add(sa(w))
            V[sa(w)][IX[x['d']]].add(x['p'])
    ap={sa(w) for w in (R/'09_Metodologia/palabras_reservadas.txt').read_text().split()} if (R/'09_Metodologia/palabras_reservadas.txt').exists() else set()
    G=collections.defaultdict(dict);b36=lambda i:str(i) if i<10 else ('' if i<36 else b36(i//36))+'0123456789abcdefghijklmnopqrstuvwxyz'[i%36]
    for w,ds in V.items():
        if (w not in menor and w not in lug) or w in VAC or w in ap or len(w)>24:continue
        if sum(map(len,ds.values()))<2:continue
        z=[]
        for d,ps in sorted(ds.items()):
            a=0;r=[]
            for p in sorted(ps):r.append(b36(p-a));a=p
            z.append(b36(d)+':'+'.'.join(r))
        G[w[0]][w]=';'.join(z)
    shutil.rmtree(S/'indice',ignore_errors=True);t=sum(esc(S/f'indice/{l}.json',v) for l,v in G.items());print('índice',sum(map(len,G.values())),'palabras',t)
def portadas():
    import fitz;from PIL import Image
    (S/'portadas').mkdir(parents=True,exist_ok=True);t=0
    for d in DOC:
        f=S/f"portadas/{d['id_documento']}.webp"
        if not f.exists():
            F=fitz.open(R/d['ruta_archivo']);g=next((h for h in F if len(set(h.get_pixmap(matrix=fitz.Matrix(.1,.1),alpha=False).samples))>40),F[0]);x=g.get_pixmap(matrix=fitz.Matrix(*(2*[420/g.rect.width])),alpha=False)
            Image.frombytes('RGB',(x.width,x.height),x.samples).save(f,'WEBP',quality=68,method=6)
        t+=f.stat().st_size
    print('portadas',t)
def descargas():
    """Las mismas planillas del archivo, sin los registros de confianza C y D."""
    T=Path(tempfile.mkdtemp())
    for k in('07_Bases_de_Datos/csv','08_Cartografia','09_Metodologia','10_Control_de_Calidad'):(T/k).mkdir(parents=True)
    for f in BD.glob('*.json'):
        if f.name!='intermedio.json':shutil.copy(f,T/'07_Bases_de_Datos')
    for f in (R/'09_Metodologia').glob('*.tsv'):shutil.copy(f,T/'09_Metodologia')
    shutil.copy(BD/'Base_Historica_Rengo.sqlite',T/'07_Bases_de_Datos');c=sqlite3.connect(T/'07_Bases_de_Datos/Base_Historica_Rengo.sqlite')
    c.execute('''delete from "10_observaciones" where nivel_confianza in ('C','D') and id_observacion not in (select id_observacion from "11_series_referencia")''');c.create_function('seg',1,lambda t:int(bool(SEG.search(t or ''))));c.create_function('res',1,reserva)
    col=lambda t:{x[1] for x in c.execute(f'pragma table_info("{t}")')}
    for t,nom in(('07_proyectos','nombre'),('08_proyectos_estados','nombre_en_documento')):
        v=[f'"{nom}"=res("{nom}")']+[f'"{k}"=null' for k in('lugar','id_territorio') if k in col(t)]
        c.execute(f'update "{t}" set {",".join(v)} where seg("{nom}")')
    c.commit();c.close()
    subprocess.run([sys.executable,'exportar_excel.py'],cwd=Path(__file__).parent,env=dict(os.environ,HIST_RAIZ=str(T)),check=True,stdout=subprocess.DEVNULL)
    shutil.rmtree(D,ignore_errors=True);D.mkdir(parents=True)
    for f in list((T/'07_Bases_de_Datos').glob('*.xlsx'))+list((T/'10_Control_de_Calidad').glob('*.xlsx'))+list((T/'09_Metodologia').glob('*.xlsx'))+[T/'07_Bases_de_Datos/csv/series_anuales.csv',T/'08_Cartografia/Base_Territorial_Historica.geojson',*(R/'11_Informes').glob('*.pdf')]:shutil.copy(f,D)
    shutil.rmtree(T);L={f.name:f.stat().st_size for f in sorted(D.iterdir())};esc(S/'descargas.json',L);print('descargas',len(L),sum(L.values()))
if __name__=='__main__':
    a=sys.argv[1:] or ['base','observaciones','proyectos','indice','portadas','descargas']
    for k in a:globals()[k]()
    Z=R/'14_Exportaciones_Portal';shutil.rmtree(Z,ignore_errors=True);shutil.copytree(S,Z)
