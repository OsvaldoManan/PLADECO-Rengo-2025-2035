"""Lleva registros leídos en una copia a las páginas de la versión oficial: exige el mismo fragmento literal."""
import json,sys
from comun import *
import validar_registros as v
A,B=sys.argv[1],sys.argv[2]
pg=sorted(v.paginas(B));R=v.REG
for t in('obs','proy','otros'):
    ok=[];no=[]
    for l in open(R/f'copia_trabajo/{B}_1.{t}.jsonl'):
        if not l.strip():continue
        r=json.loads(l);p0=r['p'];c=[]
        for p in pg:
            r['p']=p
            if not v.revisar(r,t):c.append(p)
        if c:r['p']=min(c,key=lambda p:abs(p-p0*len(pg)/61));ok.append(r)
        else:r['p']=p0;no.append(r)
    (R/f'{B}_1.{t}.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in ok)+'\n')
    print(t,len(ok),'trasladados;',len(no),'sin calce')
    for x in no:print('  p',x['p'],x['n'][:60],'|',x['q'][:150])
