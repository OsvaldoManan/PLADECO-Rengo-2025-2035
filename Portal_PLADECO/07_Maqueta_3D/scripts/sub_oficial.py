"""Ordena la descarga del Portal Ciudadano de Inversión Local (SUBDERE en Línea) en un solo archivo, sin datos de contratistas.
Uso: python3 -I sub_oficial.py CARPETA   (rengo.xlsx, bd_asignado_2009_2013_PMU.xlsx, bd_asignado_2009_2013_PMB.xlsx y fichas_ord.json)
Escribe datos/subdere_oficial.json con tres partes:
 proyectos  los que la plataforma muestra para Rengo al 30-12-2026, con lo que dice cada ficha
 registro   los del «Banco de datos asignado 2009-2013» que la plataforma ya no muestra: solo nombre, año y monto
 repetidos  filas de ese registro que son el mismo proyecto de la plataforma
No se guardan RUT, nombres de contratistas ni observaciones internas."""
import sys,os,re,json,zipfile,datetime,xml.etree.ElementTree as X
A=os.path.dirname(os.path.abspath(__file__));D=sys.argv[1]
def lee(f):
    z=zipfile.ZipFile(f);n='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
    ss=[''.join(t.text or '' for t in i.iter(n+'t')) for i in X.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
    o=[]
    for r in X.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(n+'row'):
        q={}
        for c in r.iter(n+'c'):
            v=c.find(n+'v');k=re.sub(r'\d','',c.get('r'));t=c.get('t')
            q[k]=(''.join(x.text or '' for x in c.iter(n+'t')) if t=='inlineStr' else ss[int(v.text)] if t=='s' and v is not None else v.text if v is not None else '') or ''
        o.append(q)
    return o
h,*F=lee(os.path.join(D,'rengo.xlsx'));H={v:k for k,v in h.items()};FI=json.load(open(os.path.join(D,'fichas_ord.json'),encoding='utf-8'))
fe=lambda t:t if re.match(r'^(19|20)\d\d-\d\d-\d\d$',t or '') else ''
nu=lambda t:int(re.sub(r'\D','',t)) if re.sub(r'\D','',t or '') else 0
li=lambda t:'' if (t or '').strip().lower() in('','no aplica','no definido','no registra','ninguno') else re.sub(r'\s+',' ',t).strip()
P=[]
for r in F:
    g=lambda k:(r.get(H[k]) or '').strip()
    q=FI.get(g('CODIGO_PROYECTO'));p=(q or {}).get('presentacion',{});m=re.sub(r'\s*\[FET\]$','',g('CODIGO_PROYECTO'))
    d=dict(cod=g('CODIGO_PROYECTO'),nombre=re.sub(r'\s+',' ',g('NOMBRE_DE_PROYECTO')),etapa=g('ETAPA'),estado=g('ESTADO'),programa=g('PROGRAMA'),subprograma=li(g('SUBPROGRAMA')),tipologia=li(g('TIPOLOGIA')),anio=int(g('ANO_DE_CREACION')),
        presentado=fe(g('FECHA_PRESENTACION')),aprobado=fe(g('FECHA_RESOLUCION')),termino=fe(g('FECHA_TERMINO')),cierre=fe(g('FECHA_CIERRE')),aporte=nu(g('APORTE_TOTAL')) or nu(g('APORTE_SUBDERE')),modalidad=li(g('MODALIDAD_EJECUCION')),contratado=nu(g('MONTO_CONTRATADO')),contratos=nu(g('NUMERO_DE_CONTRATOS')),transferido=nu(g('TRANSFERENCIA_TOTAL')),rendido=nu(g('MONTO_RENDIDO')),reintegrado=nu(g('MONTO_REINTEGRADO')),
        ficha=1 if q else 0,localidades=li(p.get('Nombre Localidades')),descripcion=li(p.get('Descripción Solicitada')),bip=li(p.get('Código BIP')),x=(p.get('Coordenada X') or '').strip(),y=(p.get('Coordenada Y') or '').strip(),inicio=fe(p.get('Fecha Inicio Ejecución')),fin=fe(p.get('Fecha Fin Ejecución')))
    P.append(d)
C={p['cod'] for p in P};G=[];Z=[];IG={'Las Delicias de Rosario':'60188','El Abra Sector Naicura':'60265','La Granja de Popeta':'60282'}
for k in('PMU','PMB'):
    for r in lee(os.path.join(D,'bd_asignado_2009_2013_%s.xlsx'%k))[1:]:
        if r.get('F')!='RENGO':continue
        n=r['L'];c=re.search(r'(1)[|-]([A-Z])[|-](20\d\d)[|-](\d+)',r['K']+' '+n);c='-'.join(c.groups()) if c else r['K'].strip()
        c=next((v for a,v in IG.items() if a in n),c);n=re.sub(r'^\s*(MIN-)?\s*(\(rbd[^)]*\))?\s*(1[|-][A-Z][|-]\d{4}[|-]\d+)?[\s-]*','',n,flags=re.I);n=re.sub(r'\s*-+\s*Comuna de Rengo\s*$','',n);n=re.sub(r'\s+',' ',n).strip(' .')
        q=dict(cod=c,nombre=n,programa=k,anio=int(float(r['P'])),monto=int(float(r['N'] or 0)),inicial=int(float(r['M'] or 0)));(Z if c in C else G).append(q)
json.dump(dict(plataforma='2026-12-30',descarga='2026-12-31',url='https://inversionmunicipal.subdere.gov.cl/',proyectos=P,registro=G,repetidos=Z),open(A+'/../datos/subdere_oficial.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(P),'en la plataforma,',sum(p['ficha'] for p in P),'con ficha;',len(G),'solo en el registro 2009-2013;',len(Z),'filas repetidas')
