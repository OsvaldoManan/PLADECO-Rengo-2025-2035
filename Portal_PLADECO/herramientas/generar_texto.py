#!/usr/bin/env python3
"""Genera la versión en texto del portal (carpeta texto/) y el sitemap a partir de los datos del propio portal.
Uso, desde Portal_PLADECO:  python3 herramientas/generar_texto.py
Lee _POL de index.html, nucleo/territorios.json y vecinos/obras.json. No escribe datos a mano: si cambia una acción, se vuelve a ejecutar."""
import json,re,html,datetime,os,unicodedata
BASE='https://osvaldomanan.github.io/PLADECO-Rengo-2025-2035/Portal_PLADECO/'   # al migrar de dominio, se cambia solo aquí y en index.html
E=lambda t:html.escape(str(t if t is not None else ''),quote=True)
s=open('index.html',encoding='utf-8').read()
POL=json.JSONDecoder().raw_decode(s,s.index('var _POL=')+9)[0]
T=json.load(open('nucleo/territorios.json',encoding='utf-8'));TE=T['entidades']
EST=json.load(open('nucleo/estado-pladeco.json',encoding='utf-8'))['estado_instrumento'].lower()
HOY=datetime.date.today().isoformat();M='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
FE='%d de %s de %s'%(int(HOY[8:]),M[int(HOY[5:7])-1],HOY[:4])
EJ=[m[1] for m in re.findall(r'\{id:(\d),name:"([^"]+)",short:',s[s.index('const EJES = ['):])][:6]   # mismos nombres que usa el tablero
PL={'C':'Corto plazo','M':'Mediano plazo','L':'Largo plazo'}
CSS=open('herramientas/texto.css',encoding='utf-8').read()
def LD(ld):return '<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace('</','<\\/')+'</script>' if ld else ''
def pag(f,tit,desc,cuerpo,ruta,ld=None):
    d=f'''<!DOCTYPE html>
<html lang="es-CL"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(tit)} | PLADECO Rengo 2025-2035</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{BASE}texto/{f}"><meta name="theme-color" content="#102943"><link rel="icon" type="image/svg+xml" href="../escudo-rengo.svg">
<meta property="og:type" content="website"><meta property="og:locale" content="es_CL"><meta property="og:title" content="{E(tit)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{BASE}texto/{f}"><meta property="og:image" content="{BASE}og-image.jpg"><meta name="twitter:card" content="summary_large_image">
{LD(ld)}<style>{CSS}</style></head>
<body><a class="salto" href="#c">Saltar al contenido</a><header><a href="index.html">PLADECO Rengo 2025-2035, versión en texto</a><a href="../index.html{ruta}">Abrir en el portal completo</a></header>
<main id="c"><h1>{E(tit)}</h1>{cuerpo}</main>
<footer><p>Municipalidad de Rengo, SECPLAC. Generado el {FE} desde los mismos datos del portal. Estado del plan: {E(EST)}.</p><p><a href="mailto:contacto@municipalidadrengo.cl">contacto@municipalidadrengo.cl</a></p></footer></body></html>'''
    open('texto/'+f,'w',encoding='utf-8').write(d);return f
def campo(n,v):return f'<dt>{n}</dt><dd>{E(v)}</dd>' if v not in(None,'','S/N') else f'<dt>{n}</dt><dd>Sin información</dd>'
F=[]
for e in range(1,7):
    A=[p for p in POL if p[1]==e];O={}
    for p in A:O.setdefault(p[3],[]).append(p)
    c=f'<p>{len(A)} acciones en {len(O)} objetivos estratégicos. El portal no tiene reportes de avance de estas acciones.</p><nav aria-label="Objetivos"><ul>'+''.join(f'<li><a href="#o{i}">{E(o)}</a></li>' for i,o in enumerate(O))+'</ul></nav>'
    for i,(o,L) in enumerate(O.items()):
        c+=f'<h2 id="o{i}">{E(o)}</h2>'
        for p in L:
            c+=f'<article id="a{p[0]}"><h3>{p[0]}. {E(p[5])}</h3><p>{E(p[6])}</p><details><summary>Diagnóstico, metas, responsable y financiamiento</summary><dl>'+campo('Diagnóstico',p[7])+campo('Indicadores',p[8])+campo('Línea base',p[9])+campo('Meta 2028',p[10])+campo('Meta 2035',p[11])+campo('Plazo',PL.get(p[12],p[12]))+campo('Responsable',p[13])+campo('Fuente de financiamiento posible (no adjudicada)',p[14])+campo('ODS',p[15])+f'</dl><p><a href="../index.html#accion/{p[0]}">Ficha de la acción {p[0]}</a></p></details></article>'
    F.append((pag(f'acciones-eje-{e}.html',f'Eje {e}: {EJ[e-1]}',f'Las {len(A)} acciones del eje {e} del PLADECO de Rengo, con sus metas, responsables y fuentes de financiamiento posibles.',c,'#matriz'),f'Eje {e}: {EJ[e-1]}',f'{len(A)} acciones'))
fu=T['fuentes']
def nom(k):x=fu.get(k);return x['nombre']+(', '+str(x.get('anio')) if x.get('anio') else '') if x else str(k)
def terr(t):
    pb=t.get('poblacion');v=pb.get('valor') if isinstance(pb,dict) else pb
    c=f'<article id="{t["id"]}"><h3>{E(t["nombre"])}</h3><dl>'+campo('Código',t.get('codigo'))+campo('Área',t.get('area'))
    if v is not None:c+=campo('Personas censadas en 2024',f'{v:,}'.replace(',','.'))
    if t.get('sectores'):c+=campo('Sectores',', '.join(t['sectores']))
    return c+f'</dl><p><a href="../index.html#mapa/{t["id"]}">Ver {E(t["nombre"])} en el mapa</a></p></article>'
U=[t for t in TE if t['tipo']=='unidad vecinal'];L=[t for t in TE if t['tipo']!='unidad vecinal']
c=f'<p>{len(U)} unidades vecinales y {len(L)} localidades. {E(T["metodo_poblacion_uv"])}</p><h2>Unidades vecinales</h2>'+''.join(map(terr,U))+'<h2>Localidades</h2>'+''.join(map(terr,L))+'<h2>Fuentes</h2><ul>'+''.join(f'<li>{E(x["nombre"])}. {E(x["institucion"])}'+(f', {x["anio"]}' if x.get('anio') else '')+'.</li>' for x in fu.values())+'</ul>'
F.append((pag('territorios.html','Unidades vecinales y localidades de Rengo',f'Las {len(U)} unidades vecinales y {len(L)} localidades de Rengo, con sus sectores y población.',c,'#mapa'),'Unidades vecinales y localidades',f'{len(TE)} territorios'))
c='<p>Esta versión tiene solo texto. Pesa poco, se imprime bien y funciona con mala señal.</p><ul class="lista">'+''.join(f'<li><a href="{f}">{E(n)}</a> <span>{d}</span></li>' for f,n,d in F)+'</ul><p>Para mapas, gráficos y documentos, abre el <a href="../index.html">portal completo</a>.</p>'
pag('index.html','PLADECO de Rengo en texto','Versión en texto del Plan de Desarrollo Comunal de Rengo 2025-2035: 225 acciones, unidades vecinales y localidades.',c,'',{'@context':'https://schema.org','@type':'WebPage','name':'PLADECO de Rengo en texto','inLanguage':'es-CL','isPartOf':{'@type':'WebSite','name':'Portal PLADECO Rengo 2025-2035','url':BASE},'publisher':{'@type':'GovernmentOrganization','name':'Ilustre Municipalidad de Rengo'}})
U=['','texto/index.html']+['texto/'+f for f,_,_ in F]+[x for x in('analisis-territorial.html',) if os.path.exists(x)]
open('sitemap.xml','w',encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<!-- Generado por herramientas/generar_texto.py. Los buscadores ignoran lo que va después de «#», así que solo se listan páginas reales. -->\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{HOY}</lastmod></url>\n' for u in U)+'</urlset>\n')
print(len(POL),'acciones;',len(TE),'territorios;',[(f,os.path.getsize('texto/'+f)//1024) for f,_,_ in F])
