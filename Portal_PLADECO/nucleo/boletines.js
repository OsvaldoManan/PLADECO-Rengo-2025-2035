/* nucleo/boletines.js · v45.501 · [boletines] · lo que informan los boletines municipales, unido a los ejes y acciones del plan.
   Pedido del usuario (01-01-2027). Datos: boletines/boletines.json. Un boletín informa hechos, no mide el plan: esto NO cambia el estado ni el
   avance de las acciones (eso viene solo de la planilla de SECPLAC). Para sumar un boletín: agregar sus datos y sus hechos al JSON. */
(function(){
  'use strict';
  var EST={hecho:'Realizado o entregado',marcha:'En marcha',gestion:'En gestión'},J=null,pide=null,F={eje:'',est:''};
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function datos(){return pide||(pide=fetch('boletines/boletines.json',{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(j){return (J=j);}).catch(function(e){pide=null;throw e;}));}
  function acc(id){return (window.accionesPOA||[]).filter(function(a){return a.id===id;})[0];}
  function fuente(h){return h.fuentes.map(function(f){var b=J.boletines.filter(function(x){return x.n===f.boletin;})[0];return '<a href="'+esc(b.pdf)+'#page='+f.pagina+'" target="_blank" rel="noopener">Boletín '+esc(f.boletin)+', página '+f.pagina+'</a>';}).join(' · ');}
  function etiqueta(h){return '<span class="bo-e" data-e="'+h.estado+'">'+EST[h.estado]+'</span>';}
  function plan(h){
    var a=h.accion&&acc(h.accion);
    if(!a)return '<p class="bo-rel">Sin una acción específica en el plan</p>';
    return '<p class="bo-rel">'+(h.relacion==='indicador'?'Aporta a un indicador de la acción':'Trata el mismo tema que la acción')+'</p><p><a href="#accion/'+a.id+'">'+a.id+'. '+esc(a.titulo)+'</a></p>'
      +(h.relacion==='indicador'?'<p class="bo-ind"><b>Se mide con:</b> '+esc(a.ind.replace(/restauracion/g,'restauración').replace(/\/ano\b/g,'/año'))+'</p><p class="bo-ind"><b>Meta 2028:</b> '+esc(a.m28)+'</p>':'');
  }
  function fila(h){return '<li class="bo-h"><div class="bo-q"><h4>'+esc(h.titulo)+'</h4>'+etiqueta(h)+'<p>'+esc(h.texto)+'</p><p class="bo-f">Fuente: '+fuente(h)+'</p></div><div class="bo-p">'+plan(h)+'</div></li>';}
  function cuantas(l){var v={};l.forEach(function(h){if(h.accion)v[h.accion]=1;});return Object.keys(v).length;}
  function lista(){
    var l=J.hechos.filter(function(h){return (!F.eje||h.eje===+F.eje)&&(!F.est||h.estado===F.est);}),box=document.getElementById('boLista'),A=window.Avances,o='';
    [1,2,3,4,5,6].forEach(function(e){
      if(F.eje&&+F.eje!==e)return;
      var x=l.filter(function(h){return h.eje===e;}),t=(window.accionesPOA||[]).filter(function(a){return a.eje===e;}).length,n=cuantas(x);
      if(!x.length&&F.est&&!F.eje)return;
      o+='<section class="bo-eje" style="--c:var(--eje'+e+')"><h3>Eje '+e+'. '+esc(A.ejeNombre(e))+'</h3>'
        +(x.length?'<p class="bo-n">'+(x.length===1?'1 hecho':x.length+' hechos')+', relacionados con '+n+' de las '+t+' acciones del eje.</p><ul class="bo-ul">'+x.map(fila).join('')+'</ul>'
          :'<p class="bo-n">'+(F.est?'No hay hechos en esta situación.':'Estos boletines no informan hechos que se puedan ligar a sus '+t+' acciones. No significa que no haya avances.')+'</p>')+'</section>';
    });
    box.innerHTML=o;document.getElementById('boN').textContent=l.length===J.hechos.length?l.length+' hechos':l.length+' de '+J.hechos.length+' hechos';
  }
  function dibujar(){
    var b=document.getElementById('boCuerpo');if(!b||b.getAttribute('data-ok'))return;
    datos().then(function(){
      if(!window.Avances||b.getAttribute('data-ok'))return;b.setAttribute('data-ok','1');
      var n=J.boletines.map(function(x){return '<a href="'+esc(x.pdf)+'" target="_blank" rel="noopener">N.º '+esc(x.n)+', '+esc(x.mes)+'</a>';}),T=window.accionesPOA.length;
      b.innerHTML='<p class="bo-tx">Se revisaron los tres boletines que el municipio tiene publicados: '+n.slice(0,-1).join('; ')+' y '+n[n.length-1]+'. Informan <strong>'+J.hechos.length+' hechos</strong> relacionados con <strong>'+cuantas(J.hechos)+' de las '+T+' acciones</strong> del plan.</p>'
        +'<h3>Lo que se puede comparar con la meta 2028</h3><p class="bo-tx">Solo en estos indicadores el boletín y la meta cuentan lo mismo.</p><ul class="bo-cs">'
        +J.comparables.map(function(c){var p=Math.round(c.valor/c.meta*100);return '<li><p class="bo-ct"><a href="#accion/'+c.accion+'">'+esc(c.que)+'</a></p><p class="bo-cv"><b>'+c.valor+'</b> de '+c.meta+'</p><div class="bo-ba" aria-hidden="true"><i style="width:'+p+'%"></i></div><p class="bo-cn">Equivale al '+p+' % de esa cantidad.'+(c.nota?' '+esc(c.nota):'')+'</p></li>';}).join('')+'</ul>'
        +'<div class="av-cab"><h3>Qué se informó en cada eje</h3><span class="av-n" id="boN" role="status"></span></div><div class="av-filtros"><label class="av-c"><span>Eje</span><select data-bo="eje"><option value="">Todos</option>'+[1,2,3,4,5,6].map(function(i){return '<option value="'+i+'">'+i+'. '+esc(Avances.ejeCorto(i))+'</option>';}).join('')+'</select></label><label class="av-c"><span>Situación</span><select data-bo="est"><option value="">Todas</option>'+Object.keys(EST).map(function(k){return '<option value="'+k+'">'+EST[k]+'</option>';}).join('')+'</select></label></div><div id="boLista"></div>';
      lista();
    }).catch(function(){b.innerHTML='<p class="av-vacio">No se pudieron cargar los boletines. Recarga la página para intentarlo otra vez, o descárgalos en el <a href="https://municipalidadrengo.cl/" target="_blank" rel="noopener">sitio de la Municipalidad</a>.</p>';});
  }
  /* bloque dentro de la ficha de cada acción */
  function ficha(){
    var x=document.querySelector('#avFicha [data-bol]');if(!x)return;var id=+x.getAttribute('data-bol');
    datos().then(function(){
      var l=J.hechos.filter(function(h){return h.accion===id;});if(!l.length||!x.isConnected)return;
      x.innerHTML='<h4>Qué informan los boletines municipales</h4><ul class="bo-fi">'+l.map(function(h){return '<li><strong>'+esc(h.titulo)+'.</strong> '+esc(h.texto)+' <small>'+EST[h.estado]+'. '+fuente(h)+'</small></li>';}).join('')+'</ul><p class="nt-nota">Es información de difusión. No cambia el estado de la acción, que lo informa la unidad responsable. <a href="#boletines-municipales">Ver todos los hechos</a>.</p>';
      x.hidden=false;
    }).catch(function(){});
  }
  document.addEventListener('change',function(e){var k=e.target.getAttribute&&e.target.getAttribute('data-bo');if(k){F[k]=e.target.value;lista();}});
  document.addEventListener('pv:vista',function(e){if(e.detail&&e.detail.id==='avances')dibujar();});
  window.Boletines={ficha:ficha};
  if(window.PV&&PV.actual&&PV.actual()==='avances')dibujar();
  ficha();
})();
