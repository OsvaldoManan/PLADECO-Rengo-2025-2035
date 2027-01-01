/* v45.500 · [ano-nuevo] · FUEGOS ARTIFICIALES DEL SALUDO DE AÑO NUEVO. Pedido del usuario (01-01-2027).
   El saludo #anoNuevo lo muestra u oculta el guion que va junto a ella en index.html, según la fecha de Chile; este archivo solo dibuja,
   sobre la foto aérea de la portada y detrás del texto: el lienzo no recibe toques y los enlaces y botones siguen funcionando igual.
   Parte con una secuencia de menos de 5 s y después queda quieta hasta que la persona toca la foto o usa el botón. Sin sonido.
   Con «reducir movimiento» no hay secuencia ni animación: cada toque deja un fuego artificial dibujado. Para retirarlo: borrar este archivo,
   el bloque #anoNuevo y su estilo. */
(function(){
  'use strict';
  var caja=document.getElementById('anoNuevo'),zona=document.querySelector('.hero-grid'),hero=document.querySelector('.hero-col-img');
  if(!caja||!zona||!hero||caja.hidden)return;
  var lienzo=document.createElement('canvas'),cx=lienzo.getContext('2d');if(!cx)return;
  lienzo.className='an-lienzo';lienzo.setAttribute('aria-hidden','true');hero.appendChild(lienzo);
  var quieto=window.matchMedia?matchMedia('(prefers-reduced-motion:reduce)'):{matches:false};
  var COL=[['#FFD76A','#FFF3C4'],['#7FE08F','#E3FFE6'],['#FF8A7A','#FFE0DA'],['#8CC8FF','#E6F4FF'],['#FFFFFF','#FFE9A8']];
  var W=0,H=0,cohetes=[],chispas=[],cuadro=0,antes=0,turno=0,MAX=1100;
  var az=function(a,b){return a+Math.random()*(b-a);};
  function medir(){
    var r=hero.getBoundingClientRect(),d=Math.min(window.devicePixelRatio||1,2);
    if(!r.width||(r.width===W&&r.height===H))return;
    W=r.width;H=r.height;lienzo.width=Math.round(W*d);lienzo.height=Math.round(H*d);cx.setTransform(d,0,0,d,0,0);
  }
  /* cuatro formas que se turnan: esfera, anillo, sauce y doble */
  function particulas(x,y){
    var f=turno%4,c=COL[turno%COL.length],v0=ver(),R=Math.min((v0[1]-v0[0])*.42,W*.5,240),n=f===1?44:f===2?60:78,a=[],i,g,v;turno++;
    for(i=0;i<n;i++){
      g=i/n*Math.PI*2+az(-.04,.04);
      v=f===1?R:f===3?(i%2?R:R*.5):R*Math.sqrt(az(.08,1));
      a.push({x:x,y:y,px:x,py:y,vx:Math.cos(g)*v,vy:Math.sin(g)*v*(f===1?.55:1),vida:0,dura:f===2?az(1.5,2.1):az(.9,1.5),peso:f===2?75:45,col:f===3&&i%2===0?c[1]:c[0]});
    }
    return a;
  }
  function estallar(x,y){if(chispas.length<MAX)chispas=chispas.concat(particulas(x,y));}
  function dibujoFijo(x,y){
    particulas(x,y).forEach(function(p){
      cx.strokeStyle=p.col;cx.lineWidth=1.6;cx.globalAlpha=.9;cx.beginPath();cx.moveTo(x+p.vx*.12,y+p.vy*.12);cx.lineTo(x+p.vx*.36,y+p.vy*.36);cx.stroke();
    });cx.globalAlpha=1;
  }
  function lanzar(x,y){
    medir();if(!W)return;
    x=Math.max(14,Math.min(W-14,x));y=Math.max(18,Math.min(H-20,y));
    if(quieto.matches){if(turno&&turno%5===0)cx.clearRect(0,0,W,H);dibujoFijo(x,y);return;}
    if(cohetes.length>11)return;
    cohetes.push({x0:x+az(-22,22),x:x,y:y,t:0,dura:az(.5,.68),base:ver()[1]});
    if(!cuadro){antes=0;cuadro=requestAnimationFrame(paso);}
  }
  /* tramo de la foto que se ve en la pantalla; los cohetes salen de su borde inferior */
  function ver(){var r=hero.getBoundingClientRect();return [Math.max(0,-r.top),Math.max(60,Math.min(H,innerHeight-r.top))];}
  function enVista(px,py){var v=ver();lanzar(W*px,v[0]+(v[1]-v[0])*py);}
  function azar(){enVista(az(.12,.92),az(.14,.5));}
  function paso(ms){
    var dt=antes?Math.min((ms-antes)/1000,.05):.016;antes=ms;
    /* la estela se borra de a poco, sin tapar la foto */
    cx.globalCompositeOperation='destination-out';cx.fillStyle='rgba(0,0,0,'+(1-Math.pow(.02,dt*1.6)).toFixed(3)+')';cx.fillRect(0,0,W,H);
    cx.globalCompositeOperation='lighter';cx.lineCap='round';
    cohetes=cohetes.filter(function(c){
      c.t+=dt;var k=Math.min(c.t/c.dura,1),e=1-(1-k)*(1-k),x=c.x0+(c.x-c.x0)*e,y=c.base+(c.y-c.base)*e;
      cx.fillStyle='#FFE9A8';cx.globalAlpha=.9;cx.beginPath();cx.arc(x,y,1.7,0,7);cx.fill();
      if(k<1)return true;estallar(c.x,c.y);return false;
    });
    var roce=Math.pow(.16,dt);
    chispas=chispas.filter(function(p){
      p.vida+=dt;if(p.vida>=p.dura)return false;
      p.px=p.x;p.py=p.y;p.vx*=roce;p.vy=p.vy*roce+p.peso*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;
      cx.globalAlpha=Math.pow(1-p.vida/p.dura,.8);cx.strokeStyle=p.col;cx.lineWidth=1.9;cx.beginPath();cx.moveTo(p.px,p.py);cx.lineTo(p.x,p.y);cx.stroke();
      return true;
    });
    cx.globalAlpha=1;cx.globalCompositeOperation='source-over';
    if(cohetes.length||chispas.length||ms-fin<700){if(cohetes.length||chispas.length)fin=ms;cuadro=requestAnimationFrame(paso);}
    else{cx.clearRect(0,0,W,H);cuadro=0;}
  }
  var fin=0;
  function tocar(e){
    if(e.target.closest('.an-lanzar')){azar();if(!quieto.matches){setTimeout(azar,170);setTimeout(azar,340);}return;}
    if(e.target.closest('a,button,input,select,textarea,summary,label,[role="button"]'))return;
    var s=window.getSelection&&String(getSelection());if(s)return;   /* estaba seleccionando texto */
    var r=hero.getBoundingClientRect();lanzar(e.clientX-r.left,e.clientY-r.top);
  }
  zona.addEventListener('click',tocar);
  window.__anoNuevoFin=function(){zona.removeEventListener('click',tocar);if(cuadro)cancelAnimationFrame(cuadro);cohetes=[];chispas=[];lanzar=function(){};lienzo.remove();};
  window.addEventListener('resize',medir);
  medir();
  function inicio(){
    medir();if(!W)return;
    if(quieto.matches){enVista(.5,.34);enVista(.93,.42);return;}
    [[.56,.3],[.94,.34],[.4,.2],[.72,.46],[.52,.44]].forEach(function(p,i){setTimeout(function(){if(!document.hidden)enVista(p[0],p[1]);},i*520);});
  }
  setTimeout(inicio,500);
})();
