"""Montos en pesos nominales y en pesos de 2025, y nivel de confianza de cada observación."""
import json
from comun import *
import validar_registros as v
IPC={int(a):b for a,b in json.load(open(BD/'ipc.json'))['anios'].items()}
def real(x,anio,tipo):
    if x is None or anio not in IPC:return None
    return round(x*IPC[anio]['factor_saldo_a_dic_2025' if tipo=='saldo' else 'factor_flujo_a_2025'])
import functools
@functools.lru_cache(None)
def digital(i,p):
    L=v.lectura(i).get(p,'').split('[OCR de la página]')[0]
    for l in _pag(i):
        if l['pagina']==p:return v.al(l.get('texto',''))+'§'+v.al(L)
    return ''
@functools.lru_cache(None)
def _pag(i):return [json.loads(l) for l in open(TXT/f'{i}.jsonl')]
def nivel(r):
    if r.get('vis'):return 'A'
    if r.get('du'):return 'D'
    D=digital(r['id'],r['p'])
    return 'B' if all(v.al(t) in D for t in re.split(r'\s*(?:…|\.\.\.)\s*',r['q']) if v.al(t)) else 'C'
