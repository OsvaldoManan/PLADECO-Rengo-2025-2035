"""Rutas y utilidades compartidas."""
import json,re,unicodedata
from pathlib import Path
RAIZ=Path(__file__).resolve().parent.parent
BD=RAIZ/'07_Bases_de_Datos';TXT=RAIZ/'03_Textos_Extraidos';TAB=RAIZ/'04_Tablas_Extraidas'
def documentos():
    d=json.loads((BD/'registro_descargas.json').read_text())['documentos']
    c=BD/'documentos_complementarios.json'
    if c.exists():d=d+json.loads(c.read_text())
    out=[]
    for x in d:
        x=dict(x);x['id_documento']=x.get('id_documento') or f"CP{x['anio_gestion']}{x['tipo'][0]}";out.append(x)
    return sorted(out,key=lambda x:(x['anio_gestion'],x['tipo']))
def norm(s):
    s=unicodedata.normalize('NFD',str(s).lower());return re.sub(r'\s+',' ',''.join(c for c in s if unicodedata.category(c)!='Mn')).strip()
def solo_num(s):return re.sub(r'\D','',s)
