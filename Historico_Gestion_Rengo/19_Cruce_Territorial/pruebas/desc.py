import base64,os,time,sys
from cdp import *
HK="""(()=>{window.__D=[];const o=URL.createObjectURL;URL.createObjectURL=b=>{window.__D.push(b);return o.call(URL,b)};HTMLAnchorElement.prototype.click=function(){if(this.download)window.__D[window.__D.length-1].nom=this.download;else HTMLElement.prototype.click.call(this)};window.print=()=>{window.__P=1};return 1})()"""
def saca(p,d,espera=20):
    t=time.time()
    while time.time()-t<espera and not p.js("window.__D.some(b=>b.nom)"):time.sleep(.3)
    r=p.js("await Promise.all(window.__D.filter(b=>b.nom).map(async b=>[b.nom,await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result.split(',')[1]);f.readAsDataURL(b)})]))")
    p.js("void(window.__D=[])");o=[]
    for n,b in r:
        f=os.path.join(d,n);open(f,'wb').write(base64.b64decode(b));o.append(f)
    return o
def pdf(p,f,espera=25):
    t=time.time()
    while time.time()-t<espera and not p.js("!!window.__P"):time.sleep(.3)
    r=p.c('Page.printToPDF',printBackground=True,preferCSSPageSize=True);open(f,'wb').write(base64.b64decode(r['data']));p.js("void(window.__P=0)");return f
