/* ── mover la maqueta · arrastrar lleva el terreno con el cursor; el mando hace lo mismo sin arrastrar ── */
var MOV=(function(){
var lz=$('lz'),cv=ren.domElement,B=document.body,GIR=0,ar=null,ine=0,nT=0,zq=0,zx=null,zR=0,usado=0,v=new T.Vector3(),ab={};
var dist=function(){return cam.position.distanceTo(ctl.target);};
function toma(){if(RUT)pausaR(1);delete AN.cam;ine=0;usado=1;}
/* punto del terreno bajo el cursor; fuera de la comuna, el plano a la altura de lo que se mira */
function suelo(px,py){ry.setFromCamera({x:px/innerWidth*2-1,y:1-py/innerHeight*2},cam);var o=ry.ray.origin,d=ry.ray.direction,D0=dist(),mx=Math.min(260,D0*6),ps=Math.max(.004,D0*.004),t,a,b;
 for(t=0;t<mx;t+=ps){var y=o.y+d.y*t;if(y<BASE*EX)break;a=(o.x+d.x*t)/KW+.5;b=(o.z+d.z*t)/KH+.5;if(a>0&&a<1&&b>0&&b<1&&K[Math.round(b*(NR-1))*NC+Math.round(a*(NC-1))]&&y<=alt(a,b)*EX)return new T.Vector3(o.x+d.x*t,y,o.z+d.z*t);}
 return plano(px,py,ctl.target.y);}
function plano(px,py,y){ry.setFromCamera({x:px/innerWidth*2-1,y:1-py/innerHeight*2},cam);var d=ry.ray.direction;if(d.y>-.03)return null;var t=(y-ry.ray.origin.y)/d.y;return t>0&&t<dist()*6?ry.ray.at(t,new T.Vector3()):null;}
function hAlt(x,z){var a=x/KW+.5,b=z/KH+.5;return a>0&&a<1&&b>0&&b<1&&K[Math.round(b*(NR-1))*NC+Math.round(a*(NC-1))]?alt(a,b)*EX:null;}
/* la cámara sigue el relieve y nunca queda bajo el suelo */
function asienta(){var D0=dist(),h=hAlt(ctl.target.x,ctl.target.z),y;if(h!==null&&D0<18){y=(h-ctl.target.y)*.14;ctl.target.y+=y;cam.position.y+=y;}h=hAlt(cam.position.x,cam.position.z);if(h!==null)cam.position.y=Math.max(cam.position.y,h+Math.min(.4,.02+D0*.06));}
/* no deja salir de la comuna, para no perder el mapa de vista */
function lleva(x,z){var t=ctl.target,a=Math.max(-KW/2,Math.min(KW/2,t.x+x))-t.x,b=Math.max(-KH/2,Math.min(KH/2,t.z+z))-t.z;t.x+=a;t.z+=b;cam.position.x+=a;cam.position.z+=b;asienta();pide();}
function ejes(){var f=ctl.target.clone().sub(cam.position);f.y=0;if(f.lengthSq()<1e-9){cam.getWorldDirection(f);f.copy(cam.up).applyQuaternion(cam.quaternion);f.y=0;}f.normalize();return [f,new T.Vector3(-f.z,0,f.x)];}
function gira(da,dp){var s=new T.Spherical().setFromVector3(cam.position.clone().sub(ctl.target));s.theta+=da;s.phi=Math.max(.03,Math.min(1.48,s.phi+dp));cam.position.setFromSpherical(s).add(ctl.target);asienta();pide();}
/* acerca hacia el punto señalado: ese punto no se mueve de la pantalla */
function paso(e){var d=dist(),f=Math.max(ctl.minDistance/d,Math.min(ctl.maxDistance/d,Math.exp(e))),G=zx||ctl.target.clone();if(Math.abs(f-1)<1e-5)return;
 cam.position.sub(G).multiplyScalar(f).add(G);ctl.target.sub(G).multiplyScalar(f).add(G);var x=Math.max(-KW/2,Math.min(KW/2,ctl.target.x))-ctl.target.x,z=Math.max(-KH/2,Math.min(KH/2,ctl.target.z))-ctl.target.z;ctl.target.x+=x;cam.position.x+=x;ctl.target.z+=z;cam.position.z+=z;asienta();pide();}
function suave(t0){if(zR)return;var a=performance.now();zR=1;(function c(t){var dt=Math.min(50,Math.max(1,t-a));a=t;var e=quieto?zq:zq*(1-Math.exp(-dt/65));zq-=e;paso(e);if(Math.abs(zq)>.002)requestAnimationFrame(c);else{zq=0;zR=0;}})(a+16);}
function acerca(e,px,py){toma();zx=px==null?null:suelo(px,py);zq=Math.max(-2.2,Math.min(2.2,zq+e));suave();}
/* ── arrastre ── */
function modoG(g,di){GIR=g?1:0;B.classList.toggle('gir',!!g);$('mm').setAttribute('aria-pressed',!g);$('mg').setAttribute('aria-pressed',!!g);ctl.touches.ONE=g?T.TOUCH.ROTATE:null;ctl.touches.TWO=g?T.TOUCH.DOLLY_PAN:T.TOUCH.DOLLY_ROTATE;
 var n=g?['Mirar más desde arriba','Girar a la izquierda','Girar a la derecha','Mirar más de lado']:['Mover hacia adelante','Mover a la izquierda','Mover a la derecha','Mover hacia atrás'];['fa','fi','fd','fb'].forEach(function(k,i){$(k).setAttribute('aria-label',n[i]);$(k).title=n[i];});if(di)avisa(g?'Ahora arrastras para girar.':'Ahora arrastras para mover.');}
lz.addEventListener('pointerdown',function(e){if(e.target!==cv)return;toma();ab[e.pointerId]=1;
 if(Object.keys(ab).length>1){ar=null;return;}var to=e.pointerType==='touch',al=e.shiftKey||e.ctrlKey||e.metaKey,mu=to?!GIR:e.button===2?!!GIR:e.button===0&&(!!GIR===al);
 if(!to){ctl.mouseButtons.LEFT=mu?null:T.MOUSE.ROTATE;ctl.mouseButtons.RIGHT=mu?null:T.MOUSE.ROTATE;if(al&&!mu)ctl.mouseButtons.LEFT=T.MOUSE.PAN;}
 if(mu)ar={id:e.pointerId,x:e.clientX,y:e.clientY,x0:e.clientX,y0:e.clientY,t:0,vx:0,vz:0,h:null,on:0};B.classList.add(mu?'lle':'gdo');},true);
addEventListener('pointermove',function(e){if(!ar||e.pointerId!==ar.id)return;if(!ar.on){if(Math.hypot(e.clientX-ar.x0,e.clientY-ar.y0)<4)return;ar.on=1;var g=suelo(ar.x,ar.y);ar.h=g?g.y:ctl.target.y;ar.t=performance.now();}
 cam.updateMatrixWorld();var a=plano(ar.x,ar.y,ar.h),b=plano(e.clientX,e.clientY,ar.h),x,z,D0=dist();
 if(a&&b){x=a.x-b.x;z=a.z-b.z;}else{var s=2*D0*Math.tan(cam.fov*Math.PI/360)/innerHeight,j=ejes(),dx=(ar.x-e.clientX)*s,dy=(e.clientY-ar.y)*s;x=j[1].x*dx+j[0].x*dy;z=j[1].z*dx+j[0].z*dy;}
 var L=Math.hypot(x,z),mx=D0*.6;if(L>mx){x*=mx/L;z*=mx/L;}var t=performance.now(),dt=Math.max(4,t-ar.t);ar.t=t;ar.vx=ar.vx*.6+x/dt*.4;ar.vz=ar.vz*.6+z/dt*.4;ar.x=e.clientX;ar.y=e.clientY;lleva(x,z);});
function suelta(e){delete ab[e.pointerId];B.classList.remove('lle','gdo');if(!ar||e.pointerId!==ar.id)return;var a=ar;ar=null;if(!a.on||quieto||e.type==='pointercancel'||performance.now()-a.t>70)return;
 var id=ine=++nT,u=performance.now();(function c(t){if(ine!==id)return;var dt=Math.min(40,Math.max(1,t-u)),k=Math.exp(-dt/210);u=t;a.vx*=k;a.vz*=k;lleva(a.vx*dt,a.vz*dt);if(Math.hypot(a.vx,a.vz)*16>dist()*4e-4)requestAnimationFrame(c);else ine=0;})(u+16);}
addEventListener('pointerup',suelta,true);addEventListener('pointercancel',suelta,true);addEventListener('blur',function(){ab={};ar=null;B.classList.remove('lle','gdo');});
var rw=[0,0,0];lz.addEventListener('wheel',function(e){if(e.target!==cv)return;e.preventDefault();e.stopPropagation();toma();var t=performance.now(),d=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?innerHeight:1)*(e.ctrlKey?.009:.0017);
 if(t-rw[0]>160||Math.hypot(e.clientX-rw[1],e.clientY-rw[2])>4){cam.updateMatrixWorld();zx=suelo(e.clientX,e.clientY);rw[1]=e.clientX;rw[2]=e.clientY;}rw[0]=t;zq=Math.max(-2.2,Math.min(2.2,zq+Math.max(-.5,Math.min(.5,d))));suave();},{passive:false,capture:true});
cv.addEventListener('dblclick',function(e){marca('');acerca(e.shiftKey?.8:-.8,e.clientX,e.clientY);});
/* ── mando y teclado: mientras se mantiene, sigue moviéndose ── */
var TE={},bu=0;function orden(k,dt){var d=dist(),j;if(k==='+'||k==='-'){zx=null;paso((k==='+'?-1.5:1.5)*dt);return;}
 if(k.charAt(0)==='g'){gira(k==='gi'?-1.05*dt:k==='gd'?1.05*dt:0,k==='ga'?-.6*dt:k==='gb'?.6*dt:0);return;}
 j=ejes();var s=d*.42*dt,f=k==='a'?1:k==='b'?-1:0,r=k==='d'?1:k==='i'?-1:0;lleva((j[0].x*f+j[1].x*r)*s,(j[0].z*f+j[1].z*r)*s);}
function anda(k,min){toma();marca('');TE[k]=performance.now()+(min||0);if(bu)return;bu=1;var u=performance.now();(function c(t){var dt=Math.min(.05,Math.max(.001,(t-u)/1000)),n=0;u=t;Object.keys(TE).forEach(function(q){if(TE[q]<0&&t>-TE[q]){delete TE[q];return;}n++;orden(q,dt);});if(n)requestAnimationFrame(c);else bu=0;})(u+16);}
function para_(k){if(TE[k]>0)TE[k]=-Math.max(TE[k],performance.now());}
[['fa','a','ga'],['fi','i','gi'],['fd','d','gd'],['fb','b','gb'],['zm','+','+'],['zn','-','-']].forEach(function(q){var b=$(q[0]),k=null,de=function(){if(k)para_(k);k=null;};
 b.addEventListener('pointerdown',function(e){if(e.button)return;k=GIR?q[2]:q[1];try{b.setPointerCapture(e.pointerId);}catch(x){}anda(k,160);});['pointerup','pointercancel','lostpointercapture'].forEach(function(n){b.addEventListener(n,de);});
 b.addEventListener('click',function(e){if(e.detail)return;var c=GIR?q[2]:q[1];anda(c,220);para_(c);});b.addEventListener('contextmenu',function(e){e.preventDefault();});});
var TK={ArrowUp:'a',ArrowDown:'b',ArrowLeft:'i',ArrowRight:'d','+':'+','=':'+','-':'-','_':'-',q:'gi',e:'gd'};
function tecla(e){return TK[e.key.length===1?e.key.toLowerCase():e.key];}
document.addEventListener('keydown',function(e){if(!(e.target===B||e.target.closest&&e.target.closest('#lz,#mov,#vis,#nom,#her'))||e.ctrlKey||e.metaKey||e.altKey)return;var k=tecla(e);if(!k)return;e.preventDefault();if(e.shiftKey&&/^[abid]$/.test(k))k='g'+k;if(!e.repeat||!TE[k])anda(k,90);});
document.addEventListener('keyup',function(e){if(e.key==='Shift'){['ga','gb','gi','gd'].forEach(para_);return;}var k=tecla(e);if(k){para_(k);para_('g'+k);}});addEventListener('blur',function(){TE={};});
$('mm').onclick=function(){modoG(0,1);};$('mg').onclick=function(){modoG(1,1);};
var MFD=$('mf').querySelector('path').getAttribute('d');$('mf').onclick=function(){var s=$('mov').classList.toggle('abi');this.setAttribute('aria-expanded',s);this.setAttribute('aria-label',s?'Ocultar las flechas':'Mostrar flechas para mover');this.querySelector('path').setAttribute('d',s?'M6 9l6 6 6-6':MFD);td=0;pide();};
modoG(0);
setTimeout(function(){if(usado||RUT||PRE>=0||B.classList.contains('solo')||B.classList.contains('exp'))return;avisa(matchMedia('(pointer:coarse)').matches?'Arrastra con un dedo para moverte y con dos para acercar o girar.':'Arrastra para moverte, usa la rueda para acercar y el botón derecho para girar.');},2600);
return {modo:modoG,acerca:acerca,suelo:suelo,cam:function(){return cam.position.toArray().concat(ctl.target.toArray());},hAlt:hAlt,gir:function(){return GIR;}};})();
/* el portal cambia de mapa sin volver a cargar la maqueta (#…&ir=n) */
function irA(o){if(PRE>=0)finPre();if(RUT)finRuta();cierra();pan(0);
 if(o.presentar==='1'){presenta(0);return;}
 if(o.mapa){var i=MP.findIndex(function(m){return m.k===o.mapa;});if(i<0)return;if(MP[i].hp)abreH(o);else verMapa(i);return;}
 if(o.prc==='1')verPlan();else if(o.riesgo){hs.riesgo=o.riesgo;hs.v_=0;plan('rie');if(RSEL===3)vista('comuna');}
 else if(o.invertir==='1'){verInv();herPon('inv');}else if(o.accidentes){verAcc();modoA(o.accidentes==='colegios'?1:0);herPon('acc');}
 else if(o.cerca){var c=['escuela','salud','plaza'].indexOf(o.cerca);if(c>=0&&!(ON.cer&&CEK===c))verCer(c);herPon('cer');}
 else if(o.subdere&&SBD)SBD.ver();else{pone({});vista(o.vista||'comuna');if(FI[o.vista])localidad(FI[o.vista]);}}
