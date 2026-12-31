/* ── archivo visual: fotografías por lugar, con fecha, autoría y licencia (datos/archivo_visual.json) ── */
var AVL={},ANA=0,MES=['ene.','feb.','mar.','abr.','may.','jun.','jul.','ago.','sept.','oct.','nov.','dic.'],VUE=null,VFO=null;
D.AV.l.forEach(function(l){l.fo=D.AV.f.filter(function(f){return f.l===l.i;});l.k.forEach(function(k){AVL[k]=l;});});
function fechaF(s){var p=s.split('-');return (p[2]?+p[2]+' ':'')+(p[1]?MES[p[1]-1]+' ':'')+p[0];}
function elem(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
function creditoF(f){return fechaF(f.f)+'. '+f.a+', '+f.c+'. Fuente: '+f.s+'.';}
function fotosF(t){var c=$('ffo'),l=AVL[t];c.textContent='';c.hidden=!l;if(!l)return;
 var im=l.fo.filter(function(f){return f.m;}),li=l.fo.filter(function(f){return !f.m;}),d,u;
 if(im[0]){var b=elem('button','fpr'),g=elem('img');g.src=im[0].m;g.alt=im[0].t;b.setAttribute('aria-label','Ampliar: '+im[0].t);b.appendChild(g);b.onclick=function(){abreF(im,0,b);};c.appendChild(b);c.appendChild(elem('p','fcr',creditoF(im[0])));
  var ac=elem('div','fac');im.slice(1).forEach(function(f,i){var b=elem('button','lk',fechaF(f.f));b.setAttribute('aria-label','Ampliar foto: '+f.t+' '+fechaF(f.f));b.onclick=function(){abreF(im,i+1,b);};ac.appendChild(b);});if(im.length>1){var k=elem('button','lk','Comparar dos fechas');k.onclick=function(){abreF(im,0,k,1);};ac.appendChild(k);}
  if(im[0].pr&&buscaH(im[0].pr)){var pr=elem('button','lk','Ver el proyecto');pr.onclick=function(){fichaP(buscaH(im[0].pr),null);};ac.appendChild(pr);}if(ac.children.length)c.appendChild(ac);}
 /* vistas de calle: solo enlaces; las condiciones de Google no permiten copiarlas ni calcarlas */
 if(l.c&&l.c.length){c.appendChild(elem('p','vct','Ver la calle'));u=elem('ul','vca');l.c.forEach(function(v){var i=elem('li'),a=elem('a','',v.s),g=v.s.indexOf('Google')===0;a.href=v.u;a.target='_blank';a.rel='noopener noreferrer';a.setAttribute('aria-label',v.s+': '+v.d+', '+fechaF(v.f)+'. Se abre en otra pestaña');i.appendChild(a);i.appendChild(elem('small','',v.d+', '+fechaF(v.f)+(g?', imagen de Google':', '+v.a+', '+v.l)));u.appendChild(i);});c.appendChild(u);}
 if(li.length){d=elem('details');d.appendChild(elem('summary','','Fotografías en Wikimedia Commons ('+li.length+')'));u=elem('ul');li.forEach(function(f){var i=elem('li'),a=elem('a','',f.d);a.href=f.p;a.target='_blank';a.rel='noopener noreferrer';a.setAttribute('aria-label',f.d+', '+fechaF(f.f)+'. Se abre en otra pestaña');i.appendChild(a);i.appendChild(elem('small','',fechaF(f.f)+', '+f.a+', '+f.c));u.appendChild(i);});d.appendChild(u);c.appendChild(d);}
 if(!l.fo.length)c.appendChild(elem('p','fcr','Aún no hay fotografías verificadas de este lugar'+(l.c&&l.c.length?'; puedes ver la calle en los enlaces.':'.')));
 if(l.m){d=elem('details');d.appendChild(elem('summary','','Cómo se hizo este modelo'));d.appendChild(elem('p','',l.m));c.appendChild(d);}}
/* ampliar y comparar: solo con imágenes incluidas en la maqueta */
function abreF(im,i,de,cmp){VFO={de:de};var o=$('vfo');o.hidden=false;[].forEach.call(document.body.children,function(e){if(e!==o)e.inert=true;});cmp?pintaC(im,im.length-1,0):pintaF(im,i);$('vfx').focus();}
function cierraF(){if(!VFO)return 0;var d=VFO.de;VFO=null;$('vfo').hidden=true;$('vfc').textContent='';[].forEach.call(document.body.children,function(e){e.inert=false;});if(d&&d.isConnected)d.focus();return 1;}
function imgF(f){var g=elem('img');g.src=f.g||f.m;g.alt=f.t+' '+fechaF(f.f)+'.';return g;}
function pintaF(im,i){var c=$('vfc'),f=im[i],g=elem('figure');c.textContent='';g.appendChild(imgF(f));g.appendChild(elem('figcaption','',f.d+'. '+creditoF(f)));c.appendChild(g);if(im.length>1){var p=elem('div','pas');[['Anterior',-1],['Siguiente',1]].forEach(function(q){var b=elem('button','b',q[0]);b.onclick=function(){pintaF(im,(i+q[1]+im.length)%im.length);[].forEach.call(c.querySelectorAll('.pas button'),function(x){if(x.textContent===q[0])x.focus();});};p.appendChild(b);});p.appendChild(elem('span','',(i+1)+' de '+im.length));c.appendChild(p);}}
function pintaC(im,a,b){var c=$('vfc'),A=im[a],B=im[b],s=elem('div','hf');c.textContent='';
 [['Antes',a],['Después',b]].forEach(function(q,k){var l=elem('label','',q[0]),e=elem('select');im.forEach(function(f,i){var o=elem('option','',fechaF(f.f)+', '+f.d);o.value=i;o.selected=i===q[1];e.appendChild(o);});e.onchange=function(){pintaC(im,k?a:+e.value,k?+e.value:b);$('vfc').querySelectorAll('select')[k].focus();};l.appendChild(e);s.appendChild(l);});c.appendChild(s);
 if(a!==b&&A.e&&A.e===B.e){var m=elem('div','fsl'),x=imgF(A),y=imgF(B),r=elem('input');r.type='range';r.min=0;r.max=100;r.value=50;r.setAttribute('aria-label','Cuánto se ve de cada fecha');m.appendChild(x);m.appendChild(y);(r.oninput=function(){y.style.clipPath='inset(0 0 0 '+r.value+'%)';m.style.setProperty('--c',r.value+'%');r.setAttribute('aria-valuetext',r.value+' % de '+fechaF(A.f));})();c.appendChild(m);c.appendChild(r);}
 else{var d=elem('div','fdo');[A,B].forEach(function(f){var g=elem('figure');g.appendChild(elem('b','',fechaF(f.f)));g.appendChild(imgF(f));d.appendChild(g);});c.appendChild(d);c.appendChild(elem('p','nota','Las fotos no tienen el mismo encuadre; por eso van una junto a la otra.'));}
 c.appendChild(elem('p','nota','Antes: '+creditoF(A)+' Después: '+creditoF(B)));}
$('vfx').onclick=cierraF;$('vfo').onclick=function(e){if(e.target===this)cierraF();};
$('vfo').addEventListener('keydown',function(e){if(e.key==='Escape'){cierraF();e.stopPropagation();}});
/* volver a la vista que se tenía antes de abrir la ficha */
function guardaV(){if(!VUE)VUE=[cam.position.clone(),ctl.target.clone(),EX];}
$('fvo').onclick=function(){var v=VUE;if(!v)return;cierra();var p=cam.position.clone(),o=ctl.target.clone();anima('cam',1300,function(t){if(t===1)aplEx(v[2]);ctl.target.lerpVectors(o,v[1],t);cam.position.lerpVectors(p,v[0],t);});};
/* dos modos: explorar (luz natural y fotografías) y analizar (luz pareja, fondo más claro, datos primero) */
function modoV(k){ANA=k?1:0;document.body.classList.toggle('ana',!!ANA);[].forEach.call($('g-mod').children,function(b,i){b.setAttribute('aria-pressed',i===ANA);});$('n-mod').textContent=ANA?'Luz pareja y fondo más claro, para leer los datos.':'Luz natural y lugares con fotografías.';pide();}
[].forEach.call($('g-mod').children,function(b,i){b.onclick=function(){modoV(i);};});
$('c-liv').onchange=function(){CALF=this.checked?1:0;calidad(this.checked?0:movil||(navigator.hardwareConcurrency||8)<=4?1:2);pide();};
/* el dato puede ser de un año y el terreno de fondo de otro: se avisa siempre que ocurra */
function avisoA(){var a=ON.map&&MAN?+MAN:ON.pro?+ANIO:0;return a&&a!==2026?'Los datos son de '+a+'. El suelo de fondo es una imagen del 16 de febrero de 2026.':'';}
function ponAviso(){var t=avisoA(),e=$('ava');if(e.textContent!==t){e.textContent=t;e.hidden=!t;}}
function miraF(q,d,a,e){var v=AVL[q[1]]&&AVL[q[1]].v;if(!v)return mira(q,d,a,e);
 /* el punto del Mineduc o del DEIS puede caer lejos del edificio: se encuadra el edificio */
 var o=AVL[q[1]].q;if(o)q=[q[0],q[1],(o[0]-M.w)/(M.e-M.w),(M.n-o[1])/(M.n-M.s)];var c=mira(q,v[0],v[1],v[2]);
 /* en pantalla angosta la ficha ocupa la mitad de abajo: el lugar se encuadra en la mitad de arriba */
 if(innerWidth<=760){var g=v[1]*Math.PI/180,k=.15*1.95*v[0]/Math.sin(v[2]*Math.PI/180);[c.o,c.p].forEach(function(p){p.x+=Math.sin(g)*k;p.z+=Math.cos(g)*k;});}
 /* en pantalla ancha se corre hacia un lado, para que la ficha no tape el lugar */
 else if(innerWidth>1000&&v[3]!==0){var h=v[1]*Math.PI/180,j=178*2*v[0]*Math.tan(cam.fov*Math.PI/360)/innerHeight;[c.o,c.p].forEach(function(p){p.x-=Math.cos(h)*j;p.z+=Math.sin(h)*j;});}return c;}
