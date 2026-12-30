#!/usr/bin/env python3
"""Balances de la ejecución presupuestaria que vienen como imagen. Endereza, amplía, lee y arma cada fila;
la fila se acepta si presupuesto vigente − ejecutado = saldo. Uso: leer_balances.py ID [desde hasta [giro]]
Salida: 04_Tablas_Extraidas/balances/<ID>.jsonl (area, tipo, codigo, nombre, inicial, vigente, ejecutado, saldo, pendiente, cuadra)"""
import sys,json,subprocess,tempfile
from pathlib import Path
import fitz,numpy as np
from PIL import Image
from comun import *
def endereza(im):
    g=im.convert('L').resize((im.width//4,im.height//4));best=(0,0)
    for a in np.arange(-2,2.01,.2):
        m=255-np.asarray(g.rotate(a,fillcolor=255),dtype=float);p=m[:,m.shape[1]//5:-m.shape[1]//5].sum(1);s=((p[1:]-p[:-1])**2).sum()
        if s>best[0]*1.001:best=(s,a)
    a=best[1]
    for b in np.arange(a-.2,a+.21,.05):
        m=255-np.asarray(g.rotate(b,fillcolor=255),dtype=float);p=m[:,m.shape[1]//5:-m.shape[1]//5].sum(1);s=((p[1:]-p[:-1])**2).sum()
        if s>best[0]:best=(s,b)
    return im.rotate(best[1],fillcolor='white',resample=Image.BICUBIC),best[1]
NUM=re.compile(r'^-?[\dOolIBSLąęłžźśšŚŘîéçćó₴$§][\dOolIBSL.,: ąęłžźśšŚŘî₴§€]*$')
def cifra(t):
    t=t.strip().replace('L.','1.').replace('L,','1,');neg=t.startswith('-') or t.startswith('–')
    t=re.sub(r'[^\d.,OolI ]','',t).translate(str.maketrans('OolI','0011'));t=re.sub(r'\s','',t).strip('.,');d=re.sub(r'\D','',t)
    if not d:return None
    return -int(d) if neg else int(d)
def main():
    i=sys.argv[1];d=[x for x in documentos() if x['id_documento']==i][0];doc=fitz.open(RAIZ/d['ruta_archivo'])
    if len(sys.argv)>3:R=range(int(sys.argv[2]),int(sys.argv[3])+1)
    else:R=[]
    g=int(sys.argv[4]) if len(sys.argv)>4 else 0
    S=TAB/'balances';S.mkdir(exist_ok=True);out=[];area=tipo=''
    with tempfile.TemporaryDirectory() as T:
        P=[]
        for n in R:
            px=doc[n-1].get_pixmap(matrix=fitz.Matrix(4.5,4.5).prerotate(g));im=Image.frombytes('RGB',(px.width,px.height),px.samples);im,a=endereza(im)
            f=f'{T}/{n:03}.png';im.save(f);P.append(f)
        r=subprocess.run([str(Path(__file__).with_name('.ocr_vision')),*P],capture_output=True,text=True).stdout
        dim={int(Path(p).stem):Image.open(p).size for p in P}
    for l in r.splitlines():
        j=json.loads(l);n=int(Path(j['archivo']).stem);W,H=dim[n]
        L=[(w['t'].strip(),w['b'][0]*W,w['b'][1]*H,w['b'][2]*W,w['b'][3]*H) for w in j['lineas']];L=[(t,a,(b+e)/2,c,e-b) for t,a,b,c,e in L]
        nums=[(cifra(t),a,y,c,h) for t,a,y,c,h in L if NUM.match(t) and len(re.sub(r'\D','',t))>=4 and cifra(t) is not None or (t in('0','O','o') )]
        nums=[(0 if v is None else v,a,y,c,h) for v,a,y,c,h in nums]
        cab=sorted((y,norm(t)) for t,a,y,c,h in L if re.search(r'(ingresos|egresos) ano|^municipal\b|^educacion\b|^salud\b|^\W*(municipal|educacion|salud)\W*$',norm(t)))
        if not nums:continue
        hh=np.median([x[4] for x in nums])
        # columnas por borde derecho
        X=sorted(x[3] for x in nums if abs(x[0])>9999);G=[]
        for x in X:
            if G and x-G[-1][-1]<W*.02:G[-1].append(x)
            else:G.append([x])
        G=[g_ for g_ in G if len(g_)>=3];C=[float(np.median(g_)) for g_ in G][-5:]
        if len(C)<4:continue
        nom=[(t,y) for t,a,y,c,h in L if c<C[0]-W*.05 and re.search(r'[A-Za-z]{3}',t) and a>W*.08]
        F=[]
        for t,y in sorted(nom,key=lambda k:k[1]):F.append(dict(y=y,n=t,v={}))
        for v,a,y,c,h in nums:
            k=int(np.argmin([abs(c-q) for q in C]))
            if abs(C[k]-c)>W*.03 or not F:continue
            f=min(F,key=lambda f:abs(f['y']-y))
            if abs(f['y']-y)<hh*.62 and (k not in f['v'] or abs(f['y']-y)<f['v'][k][1]):f['v'][k]=(v,abs(f['y']-y))
        cod=[(t,y) for t,a,y,c,h in L if re.match(r'^[\d\s]{2,}$',t) and c<C[0]-W*.12]
        for f in F:
            while cab and cab[0][0]<f['y']:
                q=cab.pop(0)[1]
                if 'ingresos ano' in q:tipo='ingresos'
                elif 'egresos ano' in q:tipo='gastos'
                for z in('municipal','educacion','salud'):
                    if re.match(r'\W*'+z,q):area=z
            if len(f['v'])<3:continue
            z=[f['v'].get(k,(None,))[0] for k in range(len(C))]+[None]*(5-len(C));co=[t for t,y in cod if abs(y-f['y'])<hh*.6]
            ok=None not in z[1:4] and z[1]-z[2]==z[3]
            if not ok and None not in(z[1],z[2]) and z[3] is None:ok=None
            out.append(dict(pagina=n,area=area,tipo=tipo,codigo=' '.join(co),nombre=f['n'],inicial=z[0],vigente=z[1],ejecutado=z[2],saldo=z[3],pendiente=z[4],cuadra=ok))
    (S/f'{i}.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in out));print(i,len(out),'filas',sum(x['cuadra'] is True for x in out),'cuadran',{(x['area'],x['tipo']) for x in out})
if __name__=='__main__':main()
