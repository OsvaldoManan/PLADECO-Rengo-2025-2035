#!/usr/bin/env python3
"""Lee TODAS las páginas de todos los documentos. Extrae texto digital en orden visual y aplica OCR
a las páginas sin texto, con poco texto o dominadas por imágenes. Salida: 03_Textos_Extraidos/<id>.jsonl y .txt.
Uso: python3 procesar_ocr.py [ID ...] (sin argumentos: solo lo que falta)"""
import sys,json,subprocess,tempfile,os
from concurrent.futures import ProcessPoolExecutor
import fitz
from comun import *
BIN=RAIZ/'12_Scripts/.ocr_vision'
fitz.TOOLS.mupdf_display_errors(False)
def compilar():
    if not BIN.exists():subprocess.run(['swiftc','-O',str(RAIZ/'12_Scripts/ocr_vision.swift'),'-o',str(BIN)],check=True)
def leer(p):
    """Texto en el orden de los bloques del PDF, sin rótulos girados (encabezados laterales)."""
    b=[]
    for x in p.get_text('dict',flags=fitz.TEXT_PRESERVE_LIGATURES|fitz.TEXT_PRESERVE_WHITESPACE)['blocks']:
        l=[''.join(s['text'] for s in y['spans']).strip() for y in x.get('lines',[]) if abs(y['dir'][1])<.3]
        l=[y for y in l if y]
        if l:b.append('\n'.join(l))
    return '\n\n'.join(b)
def bloque(a):
    ruta,pags,dpi=a;out=[];d=fitz.open(ruta)
    with tempfile.TemporaryDirectory() as t:
        im=[]
        for i in pags:
            p=d[i];A=abs(p.rect) or 1;tx=leer(p)
            info=p.get_image_info();cob=min(1,sum(abs(fitz.Rect(x['bbox'])&p.rect) for x in info)/A)
            r=dict(pagina=i+1,ancho=p.rect.width,alto=p.rect.height,texto=tx,caracteres=len(tx),imagenes=len(info),cobertura_imagen=round(cob,3),dibujos=len(p.get_cdrawings()) if len(tx)<4000 else -1)
            raros=sum(ord(c)>0xE000 or c=='\ufffd' for c in tx)
            r['ocr']=len(tx)<250 or cob>.35 or raros>len(tx)*.05
            if r['ocr']:
                z=min(dpi/72,4200/max(p.rect.width,p.rect.height));f=f'{t}/{i}.png';p.get_pixmap(matrix=fitz.Matrix(z,z),alpha=False).save(f);im.append(f)
            out.append(r)
        if im:
            res={}
            for l in subprocess.run([str(BIN)]+im,capture_output=True,text=True).stdout.splitlines():
                x=json.loads(l);res[int(os.path.basename(x['archivo'])[:-4])+1]=x.get('lineas',[])
            for r in out:
                if r['ocr']:
                    L=res.get(r['pagina'],[]);r['ocr_lineas']=[[x['t'],round(x['c'],2)]+[round(v,4) for v in x['b']] for x in L]
                    # reconstruye renglones: agrupa por altura y ordena de izquierda a derecha
                    fil=[]
                    for x in sorted(L,key=lambda x:(x['b'][1]+x['b'][3])/2):
                        m=(x['b'][1]+x['b'][3])/2;h=x['b'][3]-x['b'][1]
                        if fil and abs(fil[-1][0]-m)<h*.5:fil[-1][1].append(x)
                        else:fil.append([m,[x]])
                    r['texto_ocr']='\n'.join('   '.join(y['t'] for y in sorted(f[1],key=lambda y:y['b'][0])) for f in fil)
                    r['confianza_ocr']=round(sum(x['c'] for x in L)/len(L),3) if L else None
    return out
def main():
    compilar();TXT.mkdir(exist_ok=True)
    D=[d for d in documentos() if (d['id_documento'] in sys.argv[1:]) or (len(sys.argv)==1 and not (TXT/(d['id_documento']+'.jsonl')).exists())]
    with ProcessPoolExecutor(6) as ex:
        F={d['id_documento']:[ex.submit(bloque,(str(RAIZ/d['ruta_archivo']),list(range(a,min(a+8,d['numero_paginas']))),300)) for a in range(0,d['numero_paginas'],8)] for d in D}
        for d in D:
            P=[r for f in F[d['id_documento']] for r in f.result()]
            assert len(P)==d['numero_paginas']
            (TXT/(d['id_documento']+'.jsonl')).write_text('\n'.join(json.dumps(p,ensure_ascii=False) for p in P))
            t=''.join(f"\n\n===== {d['id_documento']} · página PDF {p['pagina']} =====\n"+(p['texto'] if p['caracteres']>=250 or not p['ocr'] else '')+(('\n--- OCR ---\n'+p.get('texto_ocr','')) if p['ocr'] else '') for p in P)
            (TXT/d['nombre_normalizado'].replace('.pdf','_Texto.txt')).write_text(t)
            print(d['id_documento'],len(P),'páginas · OCR',sum(p['ocr'] for p in P),flush=True)
if __name__=='__main__':main()
