from desc import *
import fitz
k=int(sys.argv[1]);n=Nav(9651+k);p=n.pag();p.tam(1300,900)
PL='inversion gobernanza ejecutivo territorial'.split()[k::2]
os.makedirs('infs',exist_ok=True)
p.ir('http://127.0.0.1:3031/index.html#historico-gestion/informe',5);p.js(HK)
for i in PL:
    q='/lugar=loc-rosario' if i in('territorial','vecinos') else '/dir=DIDECO' if i=='direccion' else ''
    p.js("void(location.hash='#historico-gestion/informe/%s%s')"%(i,q));time.sleep(1.5)
    r=p.js("[...document.querySelectorAll('#historico-gestion .hg-z button')].filter(b=>/PDF/.test(b.textContent)).map(b=>(b.click(),b.textContent))")
    f='infs/%s.pdf'%i
    try:pdf(p,f,15);d=fitz.open(f);t=''.join(x.get_text() for x in d);print(i,r,len(d),'páginas',[round(x) for x in d[0].rect[2:]],'undefined' in t or 'NaN' in t,t[:90].replace('\n',' | '));d[0].get_pixmap(dpi=45).save('infs/%s.png'%i)
    except Exception as e:print(i,'FALLA',e)
print('ERR',p.err);n.fin()
