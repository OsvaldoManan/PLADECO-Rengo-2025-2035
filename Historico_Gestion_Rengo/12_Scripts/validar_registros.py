#!/usr/bin/env python3
"""Comprueba cada registro contra la página citada: que el fragmento exista, que la cifra esté en el fragmento,
que el número normalizado corresponda a la cifra escrita y que no haya datos personales. Uso: validar_registros.py CUADERNO|--todos"""
import sys,json,functools
from comun import *
REG=TAB/'registros'
@functools.lru_cache(None)
def paginas(i):
    o={}
    for l in open(TXT/f'{i}.jsonl'):
        r=json.loads(l);o[r['pagina']]=r.get('texto','')+' '+r.get('texto_ocr','')
    return o
@functools.lru_cache(None)
def lectura(i):
    o={}
    for f in sorted((TXT/'lectura').glob(f'{i}_*.txt')):
        for b in re.split(r'\n(?=#### )',f.read_text()):
            m=re.match(r'\s*#### \S+ PÁGINA (\d+)\n?',b)
            if m:o[int(m[1])]=b[m.end():]
    return o
def al(s):return re.sub(r'[^a-z0-9]','',norm(s))
@functools.lru_cache(20000)
def pal(i,p):return al(paginas(i).get(p,'')),al(lectura(i).get(p,''))
CAT={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open(RAIZ/'09_Metodologia/catalogo_indicadores.tsv') if l.strip()}
RUT=re.compile(r'\b\d{1,2}\.?\d{3}\.?\d{3}-[\dkK]\b')
def numeros(v):
    o=[]
    for m in re.findall(r'\d[\d.,]*',v):
        m=m.rstrip('.,');s={float(re.sub(r'\D','',m) or 0)}
        for d in',.':
            if m.count(d)==1:
                e=m.replace(',' if d=='.' else '.','').replace(d,'.')
                try:s.add(float(e))
                except ValueError:pass
        o.append(s)
    return o
def revisar(r,tipo):
    e=[]
    for k in('id','p','a','n','q'):
        if r.get(k) in(None,''):return['falta '+k]
    if r['p'] not in paginas(r['id']):return['página inexistente']
    if not 1995<=int(r['a'])<=2036:e.append('año fuera de rango')
    A,B=pal(r['id'],r['p'])
    for t in re.split(r'\s*(?:…|\.\.\.)\s*',str(r['q'])):
        t=al(t)
        if t and not r.get('vis') and t not in A and t not in B:e.append('el fragmento no está en la página');break
    v=str(r.get('v') or '')
    if v or tipo=='obs':
        dv=solo_num(v)
        if not dv:e.append('valor sin cifra')
        elif dv not in solo_num(str(r['q'])):e.append('la cifra no está en el fragmento')
        x=r.get('x')
        if x is None:e.append('falta x')
        elif dv:
            c={a*k for s in numeros(v) for a in s for k in(1,1e3,1e6,1e9)}
            if not any(abs(abs(float(x))-y)<=max(1e-6,1e-6*y) for y in c):e.append(f'x={x} no corresponde a «{v}»')
    if r.get('c'):
        if r['c'] not in CAT:e.append('código desconocido')
        elif (CAT[r['c']][2]=='CLP')!=(r.get('u')=='CLP') or (CAT[r['c']][2]=='%')!=(r.get('u')=='%'):e.append('unidad incompatible con el código')
    if RUT.search(json.dumps(r,ensure_ascii=False)):e.append('contiene un RUT')
    return e
def main():
    C=sorted({f.name.split('.')[0] for f in REG.glob('*.jsonl')}) if '--todos' in sys.argv else sys.argv[1:]
    for c in C:
        for t in('obs','proy','otros'):
            f=REG/f'{c}.{t}.jsonl'
            if not f.exists():print(c,t,'sin archivo');continue
            n=m=0;vis=set()
            for i,l in enumerate(open(f),1):
                if not l.strip():continue
                n+=1
                try:r=json.loads(l)
                except Exception as x:print(f'  {f.name}:{i} JSON inválido {x}');m+=1;continue
                e=revisar(r,t);k=json.dumps(r,sort_keys=True)
                if k in vis:e.append('registro repetido')
                vis.add(k)
                if e:m+=1;'--todos' in sys.argv or print(f'  {f.name}:{i} p{r.get("p")} «{str(r.get("n"))[:60]}» {"; ".join(e)}')
            print(c,t,n,'registros,',m,'rechazados')
if __name__=='__main__':main()
