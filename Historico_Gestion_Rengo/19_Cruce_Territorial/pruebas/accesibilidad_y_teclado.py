"""m5.py PORT W: accesibilidad y teclado del panel de la maqueta"""
import re,sys,time,json
src=open('a11.py').read();JS=re.search(r'JS=r"""(.*?)"""',src,re.S).group(1).replace("document.querySelector('#historico-gestion .hg')","document.querySelector(window.__raiz)")
from desc import *
W=int(sys.argv[2]);n=Nav(int(sys.argv[1]));p=n.pag();p.tam(W,900,W<700);p.ir('http://localhost:3031/07_Maqueta_3D/maqueta_3d_rengo.html#mapa=historico&lugar=loc-rosario',8)
if W<700:p.js("document.getElementById('t3').click()");time.sleep(1)
for t in('loc','cmp','rev','fue'):
    p.js("window.__raiz='#pan';__maq.tabH('%s')"%t);p.js("document.querySelectorAll('#h-pan details').forEach(d=>d.open=true)");time.sleep(.4);print(W,t,p.js(JS),flush=True)
p.js("__maq.tabH('rev')");time.sleep(.3);p.js("document.querySelector('#h-cu .hpr').click()");time.sleep(1);p.js("window.__raiz='#fic'");print(W,'ficha',p.js(JS))
# teclado: flecha entre tareas, foco visible y Escape
p.js("document.getElementById('fx').click()");time.sleep(.3)
if W<700 and not p.js("document.body.classList.contains('pab')"):p.js("document.getElementById('t3').click()");time.sleep(.6)
p.js("document.getElementById('ht-rev').focus()")
for k in('ArrowRight',):
    p.c('Input.dispatchKeyEvent',type='keyDown',key=k,code=k,windowsVirtualKeyCode=39);p.c('Input.dispatchKeyEvent',type='keyUp',key=k,code=k,windowsVirtualKeyCode=39)
time.sleep(.4);print('flecha lleva a',p.js("document.activeElement.id"),p.js("getComputedStyle(document.activeElement).outlineStyle"))
# cambiar de mapa y volver
p.js("__maq.mapa('calor')");time.sleep(.6);print('otro mapa',p.js("location.hash"));p.js("document.getElementById('qui').click()");time.sleep(.3);print('sin mapa',repr(p.js("location.hash")))
p.c('Emulation.setEmulatedMedia',features=[{'name':'prefers-reduced-motion','value':'reduce'}]);p.js("__maq.abreH({comparar:'loc',a:'loc-rengo',b:'loc-popeta'})");time.sleep(.3);print('movimiento reducido',p.js("__maq.hist().Q.map(q=>q.ids.length).join()"),p.err)
p.js("__maq.mapa('historico')");time.sleep(.6);print('desde el panel',p.js("__maq.hist().Q.map(q=>q.ids.length).join()+' '+__maq.hist().anio+' capas '+__maq.MP.length"));n.fin()
