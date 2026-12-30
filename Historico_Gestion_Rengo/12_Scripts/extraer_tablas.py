#!/usr/bin/env python3
"""Extrae todas las tablas con bordes o rejilla detectable. Salida: 04_Tablas_Extraidas/<id>.jsonl
(pagina, tabla, filas). Uso: python3 extraer_tablas.py [ID ...]"""
import sys,json
from concurrent.futures import ProcessPoolExecutor
import fitz
from comun import *
fitz.TOOLS.mupdf_display_errors(False)
def bloque(a):
    ruta,pags=a;d=fitz.open(ruta);o=[]
    for i in pags:
        p=d[i]
        try:T=p.find_tables().tables
        except Exception as e:o.append(dict(pagina=i+1,error=repr(e)[:120]));continue
        k=0
        for t in T:
            f=[[re.sub(r'\s+',' ',c or '').strip() for c in r] for r in t.extract()];f=[r for r in f if any(r)]
            if len(f)<2 or max(len([c for c in r if c]) for r in f)<2:continue
            k+=1;o.append(dict(pagina=i+1,tabla=k,filas=f,bbox=[round(v) for v in t.bbox]))
    return o
def main():
    TAB.mkdir(exist_ok=True)
    D=[d for d in documentos() if d['id_documento'] in sys.argv[1:] or (len(sys.argv)==1 and not (TAB/(d['id_documento']+'.jsonl')).exists())]
    with ProcessPoolExecutor(4) as ex:
        F={d['id_documento']:[ex.submit(bloque,(str(RAIZ/d['ruta_archivo']),list(range(a,min(a+8,d['numero_paginas']))))) for a in range(0,d['numero_paginas'],8)] for d in D}
        for d in D:
            r=[x for f in F[d['id_documento']] for x in f.result()]
            (TAB/(d['id_documento']+'.jsonl')).write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in r))
            print(d['id_documento'],sum('filas' in x for x in r),'tablas',sum('error' in x for x in r),'errores',flush=True)
if __name__=='__main__':main()
