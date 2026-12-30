#!/usr/bin/env python3
"""Compara dos versiones del observatorio y escribe qué cambió. Uso: python3 informe_cambios.py <marca o commit inicial> [carpeta de salida]
Lee la versión inicial desde git y la final desde el disco. Recalcula todo: ninguna cifra está escrita a mano."""
import json,sys,subprocess,pathlib,collections,datetime,re,hashlib
R=pathlib.Path(__file__).resolve().parents[2];D='Portal_PLADECO/inteligencia/historico/';A=sys.argv[1] if len(sys.argv)>1 else 'respaldo-v45.482'
SAL=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else R/'Historico_Gestion_Rengo/18_Inteligencia_Municipal'
def git(*a):
    r=subprocess.run(['git','-c','filter.lfs.process=','-c','filter.lfs.required=false','-c','filter.lfs.smudge=cat','-c','core.quotepath=off',*a],cwd=R,capture_output=True);return r.stdout if r.returncode==0 else None
vie=lambda f:(lambda b:json.loads(b) if b else None)(git('show',A+':'+D+f));nue=lambda f:json.loads((R/D/f).read_text()) if (R/D/f).exists() else None
def mide(L):
    B,P,Q,C=L('base.json'),L('proyectos.json'),L('programas.json')['prog'],L('control.json');k=B['k'];T=json.loads((R/D/'../territorios.json').read_text()) if (R/D/'../territorios.json').exists() else {}
    o=collections.OrderedDict();o['Documentos históricos']=len(B['docs']);o['Documentos con enlace público']=sum(1 for d in B['docs'] if d['u']);o['Páginas procesadas']=k['pag'];o['Datos publicados']=k['pub'];o['Proyectos identificados']=len(P);o['Programas municipales']=len(Q);o['Series estadísticas']=len(B['series']);o['Direcciones con información']=len({s['d'] for s in B['series']}|{p[9] for p in P if p[9]}|{g[1] for g in Q if g[1]})
    loc=[p for p in P if any(re.match('loc|uv',x[0]) for x in p[14])];o['Proyectos con localidad']=len(loc);o['Proyectos sin localidad']=len(P)-len(loc);ros=[p for p in P if any(x[0]=='loc-rosario' for x in p[14])];o['Proyectos asociados a Rosario']=len(ros);o['  exclusivos de Rosario']=sum(1 for p in ros if p[24]==0);o['  compartidos con otra localidad']=sum(1 for p in ros if p[24]==1)
    o['Diferencias entre documentos']=len(C['dif']);o['  con causa propuesta']=sum(v for q,v in C['k']['cau'].items() if q!='Causa desconocida');o['Pares de proyectos parecidos']=len(C['dup']);o['Programas que nombran una localidad']=sum(1 for v in C['prg'].values() if v[1])
    cv=L('convenios.json');o['Convenios ordenados']=len(cv['conv']) if cv else None;cm=L('comunas.json');o['Comunas en el comparador']=len(cm.get('com') or cm.get('comunas') or []) if cm else None
    return o,{p[0]:p for p in P},{s['c']+'|'+(s.get('a') or ''):s for s in B['series']},C
a,PA,SA,CA=mide(vie);b,PB,SB,CB=mide(nue)
F=lambda x:'No existía' if x is None else f'{x:,}'.replace(',','.')
def dif(x,y):return '' if None in(x,y) else 'Sin cambio' if x==y else f'{y-x:+,}'.replace(',','.')
iguales=sum(1 for k in SA if k in SB and SA[k]['p']==SB[k]['p']);cam=[k for k in SA if k not in SB or SA[k]['p']!=SB[k]['p']]
lug=[k for k in PA if k in PB and PA[k][14]!=PB[k][14]];est=[k for k in PA if k in PB and (PA[k][5],PA[k][13])!=(PB[k][5],PB[k][13])]
ar=[l.split('\t') for l in git('diff','--name-status',A,'--','Portal_PLADECO','Historico_Gestion_Rengo').decode().splitlines()];suc={x[-1] for x in (l.split('\t') for l in (git('diff','--name-status','HEAD','--','Portal_PLADECO') or b'').decode().splitlines())}
mio=re.compile(r'Portal_PLADECO/(inteligencia|diseno|datos-abiertos/historico|index\.html|sw\.js|CHANGELOG|novedades|Manual)|Historico_Gestion_Rengo/');ar=[x for x in ar if mio.match(x[-1])];nv=[x for x in ar if x[0]=='A'];md=[x for x in ar if x[0]=='M'];br=[x for x in ar if x[0] not in 'AM']
m=[f'# Cambios del observatorio desde {A}','',f'Generado el {datetime.date.today():%d-%m-%Y} con `12_Scripts/informe_cambios.py`. Las cifras se cuentan en los archivos de cada versión.','','## Cifras de base','','| Qué se cuenta | Versión inicial | Versión nueva | Diferencia |','|---|---:|---:|---|']
m+=[f'| {k.strip() if k[0]!=" " else "– "+k.strip()} | {F(a[k])} | {F(b[k])} | {dif(a[k],b[k])} |' for k in a]
m+=['','## Datos que no se tocaron','',f'- Series por año con los mismos valores, documentos y páginas: {iguales} de {len(SA)}.',f'- Series con algún cambio: {len(cam)}{": "+", ".join(cam) if cam else ""}.',f'- Proyectos retirados: {len(set(PA)-set(PB))}. Proyectos agregados: {len(set(PB)-set(PA))}.',f'- Proyectos con otro estado u otras menciones: {len(est)}.',f'- Proyectos con otra localidad: {len(lug)}.']
m+=['','## Archivos','',f'{len(nv)} nuevos, {len(md)} modificados y {len(br)} retirados.','','| Estado | Archivo |','|---|---|']+[f'| {dict(A="Nuevo",M="Modificado",D="Retirado").get(x[0][0],x[0])} | {x[-1]} |' for x in sorted(ar,key=lambda x:x[-1])]
SAL.mkdir(exist_ok=True);(SAL/'Cambios_entre_versiones.md').write_text('\n'.join(m)+'\n');(SAL/'cambios_entre_versiones.json').write_text(json.dumps(dict(inicial=A,antes=a,despues=b,series_iguales=iguales,series_cambian=cam,proyectos_otra_localidad=lug),ensure_ascii=False,indent=1));print('\n'.join(m[:42]))
