"""Revisa datos/archivo_visual.json y lo prepara para la maqueta. Uso directo: python3 archivo_visual.py (solo revisa)."""
import json,os,re,base64
RAIZ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
CAMPOS='id lugar proyecto localidad tipo fecha precision_fecha autor fuente licencia autorizacion credito orientacion descripcion alt miniatura ampliada revision'.split()
MIN_KB,AMP_KB,TOTAL_KB=40,220,2500
def cargar(ruta=None):
    A=json.load(open(ruta or RAIZ+'/datos/archivo_visual.json',encoding='utf-8'));L={l['id']:l for l in A['lugares']};ids=set();peso=0
    assert len(L)==len(A['lugares']),'hay lugares repetidos'
    def imagen(f,k,tope):
        nonlocal peso
        if not f[k]: return None
        p=os.path.join(RAIZ,f[k]);b=open(p,'rb').read()
        assert b[:4]==b'RIFF' and b[8:12]==b'WEBP',f'{f["id"]}: {k} debe ser WebP'
        assert not(b'EXIF' in b[:64] or b'EXIF' in b[-65536:] or b'XMP ' in b),f'{f["id"]}: {k} trae metadatos; quítalos'
        assert len(b)<=tope*1024,f'{f["id"]}: {k} pesa {len(b)//1024} KB y el máximo es {tope}'
        peso+=len(b)/1024;return 'data:image/webp;base64,'+base64.b64encode(b).decode()
    for l in A['lugares']:
        for v in l.get('vistas_calle',[]):
            assert v['url'].startswith(('https://www.google.com/maps/@?api=1&map_action=pano&','https://www.mapillary.com/app/?pKey=','https://www.mapillary.com/app/?lat=')),f'{l["id"]}: enlace de vista de calle no permitido'
            assert re.fullmatch(r'\d{4}-\d\d(-\d\d)?',v['fecha']) and v['autor'] and v['licencia'] and v['descripcion'],f'{l["id"]}: vista de calle incompleta'
    fs=[]
    for f in A['fotos']:
        i=f['id'];assert i not in ids,f'{i}: identificador repetido';ids.add(i)
        falta=[c for c in CAMPOS if c not in f];assert not falta,f'{i}: faltan los campos {falta}'
        assert f['lugar'] in L,f'{i}: el lugar «{f["lugar"]}» no existe'
        assert re.fullmatch({'día':r'\d{4}-\d\d-\d\d','mes':r'\d{4}-\d\d','año':r'\d{4}'}[f['precision_fecha']],f['fecha']),f'{i}: la fecha no calza con su precisión'
        assert f['autor'] and f['licencia'] and f['credito'] and f['alt'],f'{i}: falta autor, licencia, crédito o descripción accesible'
        assert bool(f['miniatura'])==bool(f['ampliada']),f'{i}: van las dos imágenes o ninguna'
        if f['miniatura']: assert f['revision'].startswith('Aprobada'),f'{i}: solo se incluyen imágenes con revisión «Aprobada»'
        q={'i':i,'l':f['lugar'],'f':f['fecha'],'d':f['descripcion'],'t':f['alt'],'a':f['autor'],'c':f['licencia'],'p':f.get('pagina'),'s':f['fuente'],'o':f['orientacion'],'pr':f['proyecto'],'e':f.get('encuadre'),'m':imagen(f,'miniatura',MIN_KB),'g':imagen(f,'ampliada',AMP_KB)}
        fs.append({k:v for k,v in q.items() if v})
    assert peso<=TOTAL_KB,f'las imágenes suman {peso:.0f} KB y el máximo es {TOTAL_KB}'
    fs.sort(key=lambda q:q['f'],reverse=True)
    print('archivo visual:',len(L),'lugares,',len(fs),'fotografías,',sum('m' in q for q in fs),f'incluidas ({peso:.0f} KB)')
    return {'l':[{'i':l['id'],'n':l['nombre'],'k':l['fichas'],'m':l['modelo'],'p':l['pendiente'],'v':l.get('vista'),'q':l.get('punto'),'c':[{'s':v['servicio'],'u':v['url'],'f':v['fecha'],'a':v['autor'],'l':v['licencia'],'d':v['descripcion']} for v in l.get('vistas_calle',[])]} for l in A['lugares']],'f':fs}
if __name__=='__main__': cargar()
