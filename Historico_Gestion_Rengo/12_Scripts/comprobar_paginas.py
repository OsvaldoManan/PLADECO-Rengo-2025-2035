"""Comprueba que cada proyecto del mapa esté en la página que cita su cuenta pública.
Abre los PDF de 01_Documentos_Originales y cuenta cuántas palabras del nombre aparecen en esa página o en su lectura por imagen.
No cambia datos. Escribe 19_Cruce_Territorial/datos/paginas_citadas.csv"""
import collections,glob,json,os
import fitz
import cruce_territorial as K
A=os.path.dirname(os.path.abspath(__file__))+'/..';c=K.construye();D=c['d']['base']['docs'];F={os.path.basename(f):f for f in glob.glob(A+'/01_Documentos_Originales/**/*.pdf',recursive=True)}
V=set('de del la el los las y en a para por con'.split());pg=collections.defaultdict(list)
for y in c['Y']:
    if y['lo']:
        for e in y['ms']:pg[e[3]].append((y['id'],e[6] or y['p'][1],e[0],e[4]))
o=[]
for d,l in sorted(pg.items()):
    q=D[d];f=F.get(q['nf']);P=fitz.open(f) if f else None;tx={};j=A+'/03_Textos_Extraidos/'+q['id']+'.jsonl';im={int(x['pagina']):str(x['texto'])+' '+str(x.get('texto_ocr') or '') for x in map(json.loads,open(j,encoding='utf-8'))} if os.path.exists(j) else {}
    for i,n,a,p in l:
        if P is not None and p not in tx:tx[p]=set(K.norm(P[p-1].get_text()+' '+im.get(p,'')).split())
        w={x for x in K.norm(n).split() if x not in V and len(x)>2};t=tx.get(p,set());r=len(w&t)/max(1,len(w))
        s='Archivo no disponible' if P is None else 'Página sin texto, requiere mirarla' if len(t)<25 else 'Nombre en la página' if r>=.7 else 'Nombre parcial, requiere mirarla'
        o.append([i,n,a,q['id'],p,s,round(r,2) if P is not None else ''])
o.sort();open(A+'/19_Cruce_Territorial/datos/paginas_citadas.csv','w',encoding='utf-8',newline='').write(K.texto(['id_proyecto','proyecto','anio_dato','id_doc','pagina','resultado','parecido'],o))
print(len(o),dict(collections.Counter(x[5] for x in o)))
