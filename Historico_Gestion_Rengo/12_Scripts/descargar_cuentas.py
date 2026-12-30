#!/usr/bin/env python3
"""Detecta, descarga y verifica las cuentas públicas publicadas por la Municipalidad de Rengo.
Uso: python3 descargar_cuentas.py [--solo-revisar]
Es incremental: no vuelve a bajar lo que ya está íntegro. Reanuda descargas cortadas (HTTP Range).
No publica nada: solo escribe en 01_Documentos_Originales y 07_Bases_de_Datos/registro_descargas.json."""
import re,html,json,hashlib,time,sys,datetime,urllib.request,urllib.parse,urllib.error
from pathlib import Path
import fitz
RAIZ=Path(__file__).resolve().parent.parent
PAG='https://municipalidadrengo.cl/municipalidad/cuenta-publica'
REG=RAIZ/'07_Bases_de_Datos/registro_descargas.json'
UA={'User-Agent':'archivo-historico/1.0'}
PAUSA=2.0   # segundos entre archivos
def ahora():return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def abrir(u,h={},m='GET'):
    return urllib.request.urlopen(urllib.request.Request(u,headers={**UA,**h},method=m),timeout=90)
def clasificar(txt):
    t=re.sub(r'\s+',' ',txt).strip();a=re.search(r'(20\d\d)',t)
    if not a:return None
    a=int(a[1])
    if re.search('resumen',t,re.I):tp='Resumen'
    elif a<=2011:tp='Original'
    elif re.search(r'gesti|cuenta',t,re.I):tp='Completa'
    else:return None
    return a,tp,re.sub(r'\s*(Abrir|Ver).*','',t)
def detectar():
    s=abrir(PAG).read().decode('utf-8','replace')
    s=s[s.find('<main'):s.find('</main>')] if '<main' in s else s
    out=[];pos=0
    for m in re.finditer(r'<a[^>]+href="([^"]+\.pdf[^"]*)"[^>]*>(.*?)</a>',s,re.S|re.I):
        t=html.unescape(re.sub('<[^>]+>',' ',m[2]));c=clasificar(t)
        if not c and 'Ver documento' in t:      # tarjetas destacadas: el título está antes del enlace
            prev=html.unescape(re.sub('<[^>]+>',' ',s[max(0,m.start()-900):m.start()]))
            k=re.findall(r'(?:Gesti[óo]n|Resumen)\s+20\d\d',prev);c=clasificar(k[-1]) if k else None
        if c:out.append(dict(anio=c[0],tipo=c[1],rotulo=c[2],url=urllib.parse.urljoin(PAG,html.unescape(m[1]))))
    return out
def bajar(u,dest):
    part=dest.with_suffix('.part');err=None
    for i in range(4):
        try:
            ini=part.stat().st_size if part.exists() else 0
            r=abrir(u,{'Range':f'bytes={ini}-'} if ini else {});cod=r.status
            if ini and cod!=206:part.unlink();ini=0
            with open(part,'ab' if ini else 'wb') as f:
                while True:
                    b=r.read(1<<20)
                    if not b:break
                    f.write(b)
            tot=int(r.headers.get('Content-Length',0))+ini
            if tot and part.stat().st_size<tot:raise IOError('descarga incompleta')
            return cod,r.headers.get('Content-Type',''),r.headers.get('Last-Modified'),None
        except urllib.error.HTTPError as e:
            err=(e.code,str(e))
            if e.code==416 and part.exists():part.unlink()
            if e.code in(401,403,404):break
        except Exception as e:err=(0,repr(e))
        time.sleep(3*(i+1))
    return err[0],'',None,err[1]
def verificar(p):
    b=p.read_bytes();h=hashlib.sha256(b).hexdigest()
    d=dict(tamano_bytes=len(b),hash_sha256=h,firma_pdf=b[:1024].lstrip().startswith(b'%PDF'))
    try:
        with fitz.open(p) as x:d.update(numero_paginas=x.page_count,metadatos={k:v for k,v in (x.metadata or {}).items() if v})
    except Exception as e:d['error_apertura']=repr(e)
    return d
def main():
    reg=json.loads(REG.read_text()) if REG.exists() else {'documentos':[],'intentos_fallidos':[]}
    ya={d['url_original']:d for d in reg['documentos']};lista=detectar()
    print(len(lista),'documentos en la página municipal')
    for x in lista:
        if x['url'] in ya and (RAIZ/ya[x['url']]['ruta_archivo']).exists() and verificar(RAIZ/ya[x['url']]['ruta_archivo'])['hash_sha256']==ya[x['url']]['hash_sha256']:continue
        print('nuevo:',x['anio'],x['tipo'],x['url'],flush=True)
        if '--solo-revisar' in sys.argv:continue
        n=f"Rengo_Cuenta_Publica_Gestion_{x['anio']}_{x['tipo']}.pdf";d=RAIZ/'01_Documentos_Originales'/str(x['anio']);d.mkdir(parents=True,exist_ok=True)
        cod,mime,lm,err=bajar(x['url'],d/n)
        base=dict(anio_gestion=x['anio'],tipo=x['tipo'],rotulo_municipal=x['rotulo'],url_original=x['url'],nombre_original=x['url'].rsplit('/',1)[1],codigo_http=cod,mime=mime,ultima_modificacion=lm,fecha_descarga=ahora())
        if err:reg['intentos_fallidos'].append({**base,'motivo':err});print('  FALLO',err);continue
        part=(d/n).with_suffix('.part');v=verificar(part)
        if not v['firma_pdf'] or 'numero_paginas' not in v:
            reg['intentos_fallidos'].append({**base,**v,'motivo':'no es un PDF válido'});part.unlink();print('  NO ES PDF');continue
        if (d/n).exists():      # el municipio reemplazó el archivo: se guarda la versión anterior
            (d/n).rename(d/(n[:-4]+'_version_previa_'+hashlib.sha256((d/n).read_bytes()).hexdigest()[:8]+'.pdf'))
        part.rename(d/n)
        dup=[o['nombre_normalizado'] for o in reg['documentos'] if o['hash_sha256']==v['hash_sha256']]
        reg['documentos']=[o for o in reg['documentos'] if o['url_original']!=x['url']]+[{**base,**v,'nombre_normalizado':n,'ruta_archivo':str((d/n).relative_to(RAIZ)),'duplicado_de':dup}]
        print(f"  {v['numero_paginas']} páginas, {v['tamano_bytes']/1e6:.1f} MB",flush=True)
        REG.write_text(json.dumps(reg,ensure_ascii=False,indent=1));time.sleep(PAUSA)
    REG.write_text(json.dumps(reg,ensure_ascii=False,indent=1))
if __name__=='__main__':main()
