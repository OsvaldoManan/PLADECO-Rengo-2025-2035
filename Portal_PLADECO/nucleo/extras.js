/* nucleo/extras.js · herramientas comunes a todas las secciones: informar un error, encabezado de impresión, y aviso sin conexión.
   No guarda ni envía datos: «Informar un error» abre el correo de la persona con la sección y la versión escritas. */
(function(){
  'use strict';
  var CORREO='contacto@municipalidadrengo.cl',main=document.getElementById('main-content');if(!main)return;
  var h=document.createElement('div');h.id='herr';h.hidden=true;h.setAttribute('data-pv-global','');h.setAttribute('role','group');h.setAttribute('aria-label','Ayuda sobre esta sección');
  h.innerHTML='<a data-h="error" href="mailto:'+CORREO+'">Informar un error por correo</a><a href="#metodologia">Ver la metodología</a>';
  main.appendChild(h);
  function nombre(){var m=document.querySelector('#miga [aria-current="page"]');return m?m.textContent:document.title;}
  function version(){var v=document.getElementById('swVerTxt');return v?v.textContent.trim():'';}
  function pinta(){
    h.hidden=!window.PV||PV.actual()==='portada';if(h.hidden)return;
    h.querySelector('[data-h="error"]').href='mailto:'+CORREO+'?subject='+encodeURIComponent('Portal PLADECO: posible error en «'+nombre()+'»')+'&body='+encodeURIComponent('Sección: '+nombre()+'\nEnlace: '+location.href+'\n'+version()+'\n\nQué dato o texto está mal:\n\nQué debería decir y cuál es la fuente:\n');
  }
  ['pv:vista','fx:panel','hashchange'].forEach(function(ev){(ev==='hashchange'?window:document).addEventListener(ev,function(){setTimeout(pinta,30);});});
  setTimeout(pinta,0);
  /* encabezado de lo impreso: institución, sección, enlace y fecha */
  var ci=document.createElement('div');ci.id='cab-imp';ci.setAttribute('data-pv-global','');ci.setAttribute('aria-hidden','true');main.insertBefore(ci,main.firstChild);
  window.addEventListener('beforeprint',function(){ci.innerHTML='<b>Municipalidad de Rengo, PLADECO 2025-2035</b><br><span></span>';ci.lastChild.textContent=nombre()+'. '+location.href+'. Impreso el '+new Date().toLocaleDateString('es-CL',{day:'numeric',month:'long',year:'numeric'})+'.';});

  /* sin conexión: qué sigue funcionando y qué no */
  var r=document.createElement('div');r.id='sinred';r.hidden=true;r.setAttribute('role','status');document.body.appendChild(r);
  function red(){r.hidden=navigator.onLine!==false;r.textContent=r.hidden?'':'Sin conexión. Puedes seguir leyendo lo que ya se cargó. Los fondos de los mapas y los documentos vuelven cuando se recupere la señal.';}
  window.addEventListener('online',red);window.addEventListener('offline',red);red();


  /* asistente: al cerrarlo, el foco vuelve al control que lo abrió */
  var pc=document.getElementById('chatPanel'),desde=null,ab=false;
  document.addEventListener('focusin',function(e){if(pc&&!pc.contains(e.target))desde=e.target;});
  if(pc)new MutationObserver(function(){
    var a=pc.classList.contains('open');if(a===ab)return;ab=a;if(a)return;
    setTimeout(function(){var x=document.activeElement;if(x&&x!==document.body&&!pc.contains(x))return;if(desde&&desde.isConnected&&desde.getClientRects().length)desde.focus({preventScroll:true});},60);
  }).observe(pc,{attributes:true,attributeFilter:['class']});
})();
