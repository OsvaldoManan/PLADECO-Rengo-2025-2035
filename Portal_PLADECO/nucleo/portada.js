/* nucleo/portada.js · cifras de la portada leídas de los datos, selector de territorio y resumen de seguimiento. */
(function(){
  'use strict';
  function n(k,v){var e=document.querySelector('.hz-n [data-n="'+k+'"]');if(e&&v)e.textContent=v;}
  if(typeof _POL!=='undefined'){var o={},j={};_POL.forEach(function(p){o[p[2]]=1;j[p[1]]=1;});n('acc',_POL.length);n('eje',Object.keys(j).length);n('oe',Object.keys(o).length);}
  var T=window.TERRITORIOS,s=document.getElementById('itSel');
  if(T){n('ter',T.uv.length+T.loc.length);
    if(s)s.insertAdjacentHTML('beforeend','<optgroup label="Localidades">'+T.loc.map(function(t){return '<option value="'+t.id+'">'+t.n+'</option>';}).join('')+'</optgroup><optgroup label="Unidades vecinales">'+T.uv.map(function(t){return '<option value="'+t.id+'">'+t.n+'</option>';}).join('')+'</optgroup>');}
  var f=document.getElementById('itForm');
  if(f)f.addEventListener('submit',function(e){e.preventDefault();if(!s.value){s.focus();return;}if(window.Territorio)Territorio.elegir(s.value,{ver:true});if(window.PV)PV.go('mapa');});
  function avance(){
    var k=document.getElementById('iaK');if(!k||!window.Avances)return;var r=Avances.resumen(),c=(100*r.rep/r.total).toLocaleString('es-CL',{maximumFractionDigits:1})+' %';
    k.innerHTML=[['Acciones planificadas',r.total],['Acciones con reporte',r.rep],['Cobertura del seguimiento',c],['Avance efectivo',r.fis?r.fis.v.toLocaleString('es-CL',{maximumFractionDigits:1})+' %':'Sin información suficiente']].map(function(x){return '<div><dt>'+x[0]+'</dt><dd'+(String(x[1]).length>8?' class="t"':'')+'>'+x[1]+'</dd></div>';}).join('');
  }
  avance();document.addEventListener('pv:vista',function(e){if(e.detail&&e.detail.id==='portada')avance();});
  var b=document.getElementById('hzBuscar'),q=document.getElementById('hzQ');
  function busca(t){if(window.Buscador)Buscador.abrir(t);else if(typeof openCmdPalette==='function'){openCmdPalette();var i=document.getElementById('cmdInput');if(i&&t){i.value=t;i.dispatchEvent(new Event('input',{bubbles:true}));}}}
  if(b){b.addEventListener('submit',function(e){e.preventDefault();busca(q.value);});b.addEventListener('click',function(e){var x=e.target.closest('.hz-ej button');if(x){q.value=x.textContent;busca(x.textContent);}});}
})();
