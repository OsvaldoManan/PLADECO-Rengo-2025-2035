#!/usr/bin/env python3
"""Reconstruye cada página en renglones (respeta columnas de tablas sin bordes), guarda esas grillas como tablas
por disposición y arma los cuadernos de lectura en 03_Textos_Extraidos/lectura/<id>_<n>.txt"""
import sys,json
from concurrent.futures import ProcessPoolExecutor
import fitz
from comun import *
fitz.TOOLS.mupdf_display_errors(False)
LEC=TXT/'lectura';MAX=190000
def filas(p):
    W=[]
    for b in p.get_text('rawdict')['blocks'] if False else []:pass
    rot=[fitz.Rect(l['bbox']) for b in p.get_text('dict')['blocks'] for l in b.get('lines',[]) if abs(l['dir'][1])>.3]
    for w in p.get_text('words'):
        r=fitz.Rect(w[:4])
        if any(q.contains(r.tl+(r.br-r.tl)*.5) for q in rot):continue
        W.append(w)
    F=[]
    for w in sorted(W,key=lambda w:((w[1]+w[3])/2,w[0])):
        m=(w[1]+w[3])/2;h=w[3]-w[1]
        if F and abs(F[-1][0]-m)<h*.45:F[-1][1].append(w)
        else:F.append([m,[w]])
    out=[]
    for m,ws in F:
        ws.sort(key=lambda w:w[0]);c=[ws[0][4]];x=ws[0][2]
        for w in ws[1:]:
            h=w[3]-w[1]
            if w[0]-x>max(5,h*.75):c.append(w[4])
            else:c[-1]+=' '+w[4]
            x=w[2]
        out.append(c)
    return out
def doc(d):
    i=d['id_documento'];x=fitz.open(RAIZ/d['ruta_archivo']);P=[json.loads(l) for l in open(TXT/f'{i}.jsonl')]
    T=[json.loads(l) for l in open(TAB/f'{i}.jsonl')];con={t['pagina'] for t in T if 'filas' in t and t.get('metodo')!='disposicion'}
    T=[t for t in T if t.get('metodo')!='disposicion'];pg=[]
    for r in P:
        n=r['pagina'];s=''
        if r['caracteres']>=30:
            f=filas(x[n-1]);g=[c for c in f if len(c)>=2 and any(re.search(r'\d',k) for k in c)]
            if len(g)>=4:
                s='\n'.join(' | '.join(c) for c in f)
                if n not in con:T.append(dict(pagina=n,tabla=1,metodo='disposicion',filas=g))
            else:s=r['texto']
        if r['ocr'] and r.get('texto_ocr') and (r['caracteres']<250 or len(r['texto_ocr'])>1.35*r['caracteres']):s+='\n[OCR de la página]\n'+r['texto_ocr']
        s=re.sub(r'\n{2,}','\n',re.sub(r'[ \t]+',' ',s));pg.append((n,s.strip()))
    (TAB/f'{i}.jsonl').write_text('\n'.join(json.dumps(t,ensure_ascii=False) for t in sorted(T,key=lambda t:(t['pagina'],t.get('tabla',0)))))
    tot=sum(len(s) for _,s in pg);k=max(1,-(-tot//MAX));lim=tot/k;par=[[]];ac=0
    for n,s in pg:
        if ac>lim*len(par) and len(par)<k:par.append([])
        par[-1].append(f'\n#### {i} PÁGINA {n}\n{s}');ac+=len(s)
    for j,q in enumerate(par,1):(LEC/f'{i}_{j}.txt').write_text(''.join(q))
    return i,tot,k,len([t for t in T if 'filas' in t])
if __name__=='__main__':
    LEC.mkdir(exist_ok=True)
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(doc,documentos()):print(*r)
