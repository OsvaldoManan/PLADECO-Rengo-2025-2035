/* nucleo/territorio.js · explorador territorial: un solo catálogo (nucleo/territorios.js) para el mapa, la ficha, la calculadora,
   el cuadernillo y el comparador. No escribe cifras: todo sale del catálogo, del Censo 2024 y de los registros que ya usa el portal. */
(function(){
  'use strict';
  var T=window.TERRITORIOS; if(!T) return;
  var UV=T.uv, LOC=T.loc, GEO=null, capa=null, actual='', obras=null;
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();}
  function num(n,d){return Number(n).toLocaleString('es-CL',{maximumFractionDigits:d||0});}
  function porId(id){return UV.concat(LOC).filter(function(t){return t.id===id;})[0]||null;}
  function esUV(t){return !!t&&t.id.indexOf('uv-')===0;}
  function etiqueta(t){return esUV(t)?t.n+' ('+t.c+')':t.n;}
  function km(a,b){return Math.hypot((a.y-b.y)*110.9,(a.x-b.x)*91.9);}
  function anillo(p,r){var c=false;for(var i=0,j=r.length-1;i<r.length;j=i++){if((r[i][1]>p[1])!==(r[j][1]>p[1])&&p[0]<(r[j][0]-r[i][0])*(p[1]-r[i][1])/(r[j][1]-r[i][1])+r[i][0])c=!c;}return c;}
  function dentro(p,g){return g.coordinates.some(function(q){return anillo(p,q[0])&&!q.slice(1).some(function(h){return anillo(p,h);});});}
  function geoDe(t){return GEO&&GEO.features.filter(function(f){return f.properties.id===t.id;})[0];}
  /* v45.475 · la elección vive en «Mi territorio» (inteligencia/base.js): la dirección, la pestaña o, si la persona lo pide, este equipo */
  function leer(){return window.MiTerritorio?MiTerritorio.actual():'';}
  function guardar(id){if(!id&&window.MiTerritorio)MiTerritorio.poner('',{eco:true});}
  var pGeo=null;function traerGeo(){return pGeo||(pGeo=fetch('nucleo/unidades-vecinales.geojson').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(g){GEO=g;return g;}).catch(function(){pGeo=null;return null;}));}
  var pOb=null;function traerObras(){return pOb||(pOb=fetch('vecinos/obras.json').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(o){obras=o;return o;}).catch(function(){pOb=null;return null;}));}

  /* espacios públicos: los que caen dentro del límite (unidad vecinal) o a 2 km o menos del centro (localidad) */
  function espacios(t){
    var E=(typeof ICT_ESPACIOS!=='undefined')?ICT_ESPACIOS:[],g=esUV(t)&&geoDe(t);
    return E.filter(function(e){return g?dentro([e.lng,e.lat],g.geometry):(!esUV(t)&&km(t,{y:e.lat,x:e.lng})<=2);});
  }
  function obrasDe(t){
    if(!obras) return [];
    var g=esUV(t)&&geoDe(t);
    return obras.obras.filter(function(o){return g?o.p.some(function(p){return dentro(p,g.geometry);}):norm(o.s)===norm(t.n)&&t.n!=='Rengo';});
  }
  /* la matriz no registra lugar: solo se citan las acciones cuyo propio texto nombra el territorio */
  function acciones(t){
    var P=(typeof _POL!=='undefined')?_POL:[],ns=[t.n].concat(t.alt||[],esUV(t)?t.l.map(function(i){return porId(i).n;}):[]);
    ns=ns.concat(esUV(t)?t.s.filter(function(s){return /^(villa|pob|población)/i.test(s);}):[]).map(norm).filter(function(n){return n.length>4&&n!=='rengo'&&n!=='apalta de'&&n!=='la isla'&&n!=='la central';});
    if(t.n==='Rengo') return null;
    return P.filter(function(p){var x=' '+norm(p[5]+' '+p[6]+' '+p[10]+' '+p[11])+' ';return ns.some(function(n){return x.indexOf(' '+n+' ')>=0;});});
  }
  function icp(t){
    var G=(typeof CENSO_LOCALIDADES_GEO!=='undefined')?CENSO_LOCALIDADES_GEO:[],o=G.slice().sort(function(a,b){return b.icp-a.icp;});
    var ids=esUV(t)?t.l.map(function(i){return porId(i).n;}):[t.n];
    return o.map(function(l,i){return {n:l.loc,v:l.icp,pos:i+1,tot:o.length};}).filter(function(l){return ids.indexOf(l.n)>=0;});
  }
  function dato(v,n,f){return '<div class="et-ind"><div class="et-ind-v">'+v+'</div><div class="et-ind-n">'+n+'</div><div class="et-ind-f">'+f+'</div></div>';}
  var ESTADO_OBRA={preparacion:'En preparación',confirmar:'Por confirmar',terminada:'Terminada',marcha:'En marcha',recursos:'Con recursos asignados'};

  function ficha(t){
    var uv=esUV(t),h='<div class="et-card'+(t.a==='Rural'?' is-rural':'')+'"><div class="et-head"><h3>'+esc(t.n)+'</h3><span class="et-tag">'+(uv?'Unidad vecinal '+esc(t.c.replace('UV ','')):'Localidad del Censo')+'</span><span class="et-tag">'+esc(t.a)+'</span></div>';
    h+='<p class="nt-estado '+(uv||!t.ok?'nt-pend':'nt-ok')+'"><strong>'+(uv?'Límite y número por confirmar.':t.ok?'Ubicación confirmada con dos fuentes.':'Unidad vecinal por confirmar.')+'</strong> '+esc(t.nota)+'</p>';
    h+='<div class="et-blk"><p class="et-blk-t">Población</p><div class="et-inds">'+dato(num(t.p),'personas','Censo 2024'+(uv?', cálculo del portal':''))
      +(uv?dato(num(t.n013),'de 0 a 13 años','Censo 2024, cálculo del portal')+dato(num(t.n60),'de 60 años o más','Censo 2024, cálculo del portal')+dato(num(t.h),'hogares','Censo 2024, cálculo del portal')+dato(num(t.km2,1)+' km²','de superficie','Límite del Ministerio de Desarrollo Social'):'')+'</div>'+(uv?'<p class="et-nota">'+esc(T.metodo)+'</p>':'')+'</div>';
    if(uv) h+='<div class="et-blk"><p class="et-blk-t">Villas, poblaciones y sectores</p><p class="nt-sect">'+t.s.map(esc).join(', ')+'.</p><p class="et-nota">Diagnóstico municipal de unidades vecinales, catastro al 2 de abril de 2026.</p></div>';
    var rel=uv?t.l:t.uv;
    if(rel.length) h+='<div class="et-blk"><p class="et-blk-t">'+(uv?'Localidades del Censo que la integran':'Unidad vecinal')+'</p><p class="nt-rel">'+rel.map(function(i){var r=porId(i);return '<button type="button" class="nt-lk" data-nt="'+i+'">'+esc(etiqueta(r))+'</button>'+((uv?r:t).ok?'':' <span class="nt-pc">por confirmar</span>');}).join(' ')+'</p></div>';
    var ic=icp(t);
    if(ic.length) h+='<div class="et-blk"><p class="et-blk-t">Vulnerabilidad</p>'+ic.map(function(c){return '<p class="et-icp"><span>'+esc(c.n)+': <b>'+String(c.v).replace('.',',')+'</b></span><span>lugar '+c.pos+' de '+c.tot+' localidades, de mayor a menor vulnerabilidad</span></p>';}).join('')+'<p class="et-nota">Índice compuesto de vulnerabilidad, elaboración propia del PLADECO con datos del Censo 2024. Está calculado por localidad, no por unidad vecinal.</p></div>';
    var es=espacios(t);
    if(es.length){var N={};es.forEach(function(e){N[e.estado]=(N[e.estado]||0)+1;});
      h+='<div class="et-blk"><p class="et-blk-t">Espacios públicos catastrados: '+es.length+'</p><p>'+Object.keys(N).map(function(k){return N[k]+' en estado '+k.toLowerCase();}).join(', ')+'.</p><details class="nt-det"><summary>Ver la lista</summary><ul>'+es.map(function(e){return '<li>'+esc(e.nombre)+', '+esc(e.estado.toLowerCase())+'</li>';}).join('')+'</ul></details><p class="et-nota">Catastro SECPLAC de espacios públicos, abril de 2026. '+(uv?'Son los puntos que caen dentro del límite.':'Son los puntos a 2 km o menos del centro de la localidad.')+'</p></div>';}
    var ob=obrasDe(t);
    if(ob.length) h+='<div class="et-blk"><p class="et-blk-t">Obras con ubicación registrada: '+ob.length+'</p><ul class="nt-ob">'+ob.map(function(o){return '<li><strong>'+esc(o.n)+'</strong><span>'+esc(ESTADO_OBRA[o.e]||o.e)+'. '+esc(o.d)+'</span></li>';}).join('')+'</ul><p class="et-nota">Banco Integrado de Proyectos, SUBDERE y Cuenta Pública 2025. No todas las obras de la comuna tienen un punto registrado.</p></div>';
    var ac=acciones(t);
    h+='<div class="et-blk"><p class="et-blk-t">Acciones del plan</p>';
    h+=ac&&ac.length?'<p>El texto de estas acciones nombra este territorio:</p><ul class="nt-ob">'+ac.map(function(p){return '<li><a href="#accion/'+p[0]+'">Acción '+p[0]+': '+esc(p[5])+'</a></li>';}).join('')+'</ul>':'<p>'+(ac?'Ninguna acción nombra este territorio en su texto.':'Las acciones del plan se aplican a la comuna.')+'</p>';
    h+='<p class="et-nota">La matriz del plan no registra el lugar de cada acción. Que una acción no lo nombre no significa que no llegue aquí.</p></div>';
    h+='<div class="nt-acc"><a class="et-mini" href="#ficha-territorio/'+t.id+'">Ver la ficha completa</a><button type="button" class="et-mini" data-porque="'+t.id+'">¿Por qué cambian estas cifras?</button><button type="button" class="et-mini" data-nt-a="copiar">Copiar enlace</button><button type="button" class="et-mini" data-nt-a="csv">Descargar datos (CSV)</button><button type="button" class="et-mini" data-nt-a="imprimir">Imprimir o guardar en PDF</button></div>';
    return h+'<p class="et-nota">'+(uv?'Límites sin fecha declarada por la fuente. ':'')+esc(uv?'El punto del mapa es el centro del límite, no una sede.':'El punto del mapa es el centro de la población censada, no un límite.')+' Catálogo actualizado el '+T.actualizado.split('-').reverse().join('-')+'.</p></div>';
  }

  /* ── descarga: una fila por dato, con su fuente ── */
  function bajar(nombre,filas){
    var c='\ufeff'+filas.map(function(f){return f.map(function(v){v=String(v==null?'':v);if(/^[=+\-@]/.test(v)&&isNaN(+v))v="'"+v;return /[;"\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v;}).join(';');}).join('\r\n');
    var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([c],{type:'text/csv;charset=utf-8'}));a.download=nombre;document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href);},4000);
  }
  function csv(t){
    var uv=esUV(t),f=[['territorio','dato','valor','fuente','estado']],e=uv?'por confirmar':t.ok?'validada':'pendiente',C='INE, Censo 2024'+(uv?' (cálculo del portal)':'');
    f.push([t.n,'Personas',t.p,C,e]);
    if(uv) f.push([t.n,'Código',t.c,'Diagnóstico municipal 2026',e],[t.n,'De 0 a 13 años',t.n013,C,e],[t.n,'De 60 años o más',t.n60,C,e],[t.n,'Hogares',t.h,C,e],[t.n,'Superficie (km²)',String(t.km2).replace('.',','),'Ministerio de Desarrollo Social y Familia',e],[t.n,'Sectores',t.s.join(', '),'Diagnóstico municipal 2026',e]);
    icp(t).forEach(function(c){f.push([t.n,'Índice de vulnerabilidad, '+c.n,String(c.v).replace('.',','),'Elaboración PLADECO con Censo 2024','']);});
    espacios(t).forEach(function(x){f.push([t.n,'Espacio público',x.nombre,'Catastro SECPLAC 2026',x.estado]);});
    obrasDe(t).forEach(function(o){f.push([t.n,'Obra',o.n,'BIP, SUBDERE y Cuenta Pública 2025',ESTADO_OBRA[o.e]||o.e]);});
    (acciones(t)||[]).forEach(function(p){f.push([t.n,'Acción que lo nombra',p[0]+': '+p[5],'Matriz del PLADECO','']);});
    bajar('territorio-'+t.id+'.csv',f);
  }
  function imprimir(t){
    var w=window.open('','_blank');if(!w)return false;
    w.document.write('<!DOCTYPE html><html lang="es-CL"><meta charset="utf-8"><title>'+esc(t.n)+' · PLADECO Rengo</title><style>body{font:15px/1.5 system-ui,sans-serif;max-width:720px;margin:24px auto;padding:0 16px;color:#172B4D}h1{font-size:22px;margin:0 0 4px}h3{font-size:20px}.et-inds{display:flex;flex-wrap:wrap;gap:8px 24px}.et-ind-v{font-size:22px;font-weight:700}.et-ind-f,.et-nota{font-size:12px;color:#344054}.et-blk{margin:16px 0;break-inside:avoid}.et-blk-t{font-weight:700;margin:0}.nt-acc,summary{display:none}.nt-lk{border:0;background:none;padding:0;font:inherit}.nt-ob span{display:block;font-size:13px}.et-tag{margin-right:10px;font-size:13px}</style><h1>Ficha territorial</h1><p>PLADECO Rengo 2025-2035. Municipalidad de Rengo.</p>'+ficha(t).replace(/<details[^>]*>/g,'<div>').replace(/<\/details>/g,'</div>')+'</html>');
    w.document.close();setTimeout(function(){w.print();},300);return true;
  }

  /* ── mapa ── */
  function mapa(){try{return (window.__leafletMaps||[]).filter(function(m){return m&&m._container&&m._container.id==='mapContainer';})[0]||null;}catch(e){return null;}}
  function estilo(id){var on=id&&id===actual;return {color:on?'#B42318':'#102943',weight:on?3:1.2,fillColor:id?(porId(id).a==='Urbano'?'#2563EB':'#147A45'):'#98A2B3',fillOpacity:on?.28:id?.1:.18,dashArray:id?null:'4 4'};}
  function dibujar(){
    var m=mapa();if(!m||!GEO||capa)return;
    capa=L.geoJSON(GEO,{style:function(f){return estilo(f.properties.id);},onEachFeature:function(f,l){
      var p=f.properties;l.bindTooltip(p.id?esc(etiqueta(porId(p.id))):'Polígono '+esc(p.codigo_ministerio)+' del ministerio: sin unidad vecinal con ese código en el plano municipal',{sticky:true});
      if(p.id)l.on('click',function(){elegir(p.id,{fly:false});});}}).addTo(m);
    capa.bringToBack();
  }
  function centrar(t,n){
    var m=mapa();if(!m){if((n||0)<15)setTimeout(function(){centrar(t,(n||0)+1);},300);return;}
    dibujar();var g=esUV(t)&&capa&&capa.getLayers().filter(function(l){return l.feature.properties.id===t.id;})[0],q=matchMedia('(prefers-reduced-motion: reduce)').matches;
    m.invalidateSize();
    if(g)m.fitBounds(g.getBounds(),{padding:[20,20],animate:!q});else m.setView([t.y,t.x],14,{animate:!q});
  }

  function elegir(id,o){
    o=o||{};var t=porId(id),box=document.getElementById('etFicha');if(!t)return false;
    actual=id;guardar(id);
    document.querySelectorAll('select[data-territorio]').forEach(function(s){if([].some.call(s.options,function(x){return x.value===id;}))s.value=id;});
    document.dispatchEvent(new CustomEvent('territorio',{detail:{id:id,territorio:t}}));
    if(!box)return true;
    function pinta(){if(actual===id)box.innerHTML=ficha(t);}
    pinta();Promise.all([traerGeo(),traerObras()]).then(function(){pinta();if(o.fly!==false)centrar(t);if(capa)capa.eachLayer(function(l){l.setStyle(estilo(l.feature.properties.id));if(l.feature.properties.id===id)l.bringToFront();});});
    document.querySelectorAll('.et-chip[data-nt]').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-nt')===id?'true':'false');});
    var x=document.querySelector('.et-clear');if(x)x.hidden=false;
    if(o.url!==false){try{history.replaceState(null,'',(window.Intel?Intel.dir(id,''):'')+'#mapa/'+id);}catch(e){}}
    if(o.ver){box.focus({preventScroll:true});var r=box.getBoundingClientRect();if(r.top<70||r.top>innerHeight-120)box.scrollIntoView({block:'start',behavior:'auto'});}
    return true;
  }
  function quitar(){
    actual='';guardar('');var b=document.getElementById('etFicha');if(b)b.innerHTML='<p class="et-vacio">Elige un territorio en la lista o en el mapa para ver su ficha.</p>';
    document.querySelectorAll('select[data-territorio]').forEach(function(s){s.value='';});document.querySelectorAll('.et-chip[data-nt]').forEach(function(c){c.setAttribute('aria-pressed','false');});
    if(capa)capa.setStyle(function(f){return estilo(f.properties.id);});var x=document.querySelector('.et-clear');if(x)x.hidden=true;
    try{history.replaceState(null,'',(window.Intel?Intel.dir('',''):'')+'#mapa');}catch(e){}
  }
  function opciones(soloUV){
    function o(l){return l.map(function(t){return '<option value="'+t.id+'">'+esc(etiqueta(t))+'</option>';}).join('');}
    var u=UV.filter(function(t){return t.a==='Urbano';}),r=UV.filter(function(t){return t.a==='Rural';});
    return '<option value="">Elige un territorio</option><optgroup label="Unidades vecinales urbanas">'+o(u)+'</optgroup><optgroup label="Unidades vecinales rurales">'+o(r)+'</optgroup>'+(soloUV?'':'<optgroup label="Localidades del Censo 2024">'+o(LOC)+'</optgroup>');
  }

  /* ── «Con el plan»: antes proyectaba puntajes sin fuente por unidad vecinal; ahora muestra lo verificable ── */
  function conElPlan(){
    var s=document.getElementById('cuvSelector'),b=document.getElementById('cuvResultado');if(!s||!b||s.hasAttribute('data-territorio'))return;
    s.setAttribute('data-territorio','');s.innerHTML=opciones(true);
    function ver(){var t=porId(s.value);b.classList.toggle('active',!!t);if(!t){b.innerHTML='';return;}
      Promise.all([traerGeo(),traerObras()]).then(function(){b.innerHTML=ficha(t);});}
    s.addEventListener('change',function(){if(s.value){actual=s.value;if(window.MiTerritorio)MiTerritorio.poner(s.value);}ver();});
    var x=document.getElementById('cuvReset');if(x)x.addEventListener('click',function(){s.value='';ver();});
    document.addEventListener('territorio',ver);
    if(esUV(porId(leer()))){s.value=leer();ver();}
  }
  function cuadernillo(){
    var s=document.getElementById('cuaUV');if(!s||s.hasAttribute('data-territorio'))return;
    s.setAttribute('data-territorio','');s.innerHTML=opciones(false);
    var b=document.getElementById('cuaBtn');function v(){if(b)b.disabled=!s.value;}s.onchange=v;document.addEventListener('territorio',v);
    if(porId(leer()))s.value=leer();v();
    window.generarCuadernillo=function(){var t=porId(s.value);if(!t)return;Promise.all([traerGeo(),traerObras()]).then(function(){if(!imprimir(t)&&window.showToast)showToast('El navegador bloqueó la ventana. Permite ventanas emergentes para este sitio.','warning');});};
  }

  function montar(){
    var sec=document.getElementById('mapa');if(!sec||sec.querySelector('.et-pick'))return;
    var wrap=sec.querySelector('.map-wrap'),barra=sec.querySelector('.map-controls');if(!wrap)return;
    function chips(l){return '<ul class="et-chips">'+l.map(function(t){return '<li><button type="button" class="et-chip" data-nt="'+t.id+'" aria-pressed="false">'+esc(t.n)+'</button></li>';}).join('')+'</ul>';}
    var box=document.createElement('div');
    box.innerHTML='<div class="et-pick"><div><label for="etSel">Elige tu unidad vecinal o localidad</label><select id="etSel" data-territorio>'+opciones(false)+'</select></div><button type="button" class="et-clear" hidden>Quitar selección</button></div>'
      +'<details class="et-lista"><summary>Ver todos los territorios en una lista</summary><div class="et-lista-body"><p class="et-grupo">Unidades vecinales ('+UV.length+')</p>'+chips(UV)+'<p class="et-grupo">Localidades del Censo 2024 ('+LOC.length+')</p>'+chips(LOC)+'</div></details>';
    var ref=barra||wrap;while(box.firstChild)sec.insertBefore(box.firstChild,ref);
    var nota=document.createElement('div');nota.className='terr-escala';nota.setAttribute('role','note');
    nota.innerHTML='<b>Qué muestra este mapa.</b> Los límites son los que publica el Ministerio de Desarrollo Social y los nombres son los del diagnóstico municipal de 2026. La municipalidad debe confirmarlos. Las capas de inversión usan otro registro, por localidad.';
    var f=document.createElement('div');f.id='etFicha';f.className='et-ficha';f.setAttribute('role','region');f.setAttribute('aria-label','Ficha del territorio elegido');f.setAttribute('aria-live','polite');f.tabIndex=-1;
    /* retícula de v45.362: mapa a un lado y ficha al otro desde 900 px; .map-meta sigue justo después del mapa */
    var ret=document.createElement('div'),cm=document.createElement('div'),cf=document.createElement('div');ret.className='et-reticula nt-ret';cm.className='et-col-mapa';cf.className='et-col-ficha';ret.appendChild(cf);ret.appendChild(cm);
    var meta=wrap.nextElementSibling;if(!(meta&&meta.classList.contains('map-meta')))meta=null;
    sec.insertBefore(ret,ref);[barra,wrap,meta,nota].forEach(function(n){if(n)cm.appendChild(n);});cf.appendChild(f);
    var ros=document.getElementById('ficha-rosario');if(ros&&ros.parentNode===sec&&(ret.compareDocumentPosition(ros)&Node.DOCUMENT_POSITION_PRECEDING))sec.insertBefore(ret,ros);
    function tope(){var n=document.getElementById('topnav');ret.style.setProperty('--et-tope',((n&&n.offsetHeight)||66)+12+'px');}tope();addEventListener('resize',tope,{passive:true});
    if('ResizeObserver' in window){var w0=0,es=null;new ResizeObserver(function(e){var w=Math.round(e[0].contentRect.width);if(!w||w===w0)return;w0=w;clearTimeout(es);es=setTimeout(function(){var m=mapa();if(m)m.invalidateSize();},150);}).observe(wrap);}
    f.innerHTML='<p class="et-vacio">Elige un territorio en la lista o en el mapa para ver su ficha.</p>';
    document.getElementById('etSel').addEventListener('change',function(e){e.target.value?elegir(e.target.value,{ver:true}):quitar();});
    sec.querySelector('.et-clear').addEventListener('click',quitar);
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('[data-nt],[data-nt-a]');if(!b)return;
    var id=b.getAttribute('data-nt');
    if(id){if(b.closest('#mapa'))elegir(id,{ver:true});else if(window.PV)PV.go('mapa',id);return;}
    var t=porId(actual)||porId(leer());if(!t)return;var a=b.getAttribute('data-nt-a');
    if(a==='csv')csv(t);else if(a==='imprimir'){if(!imprimir(t)&&window.showToast)showToast('El navegador bloqueó la ventana. Permite ventanas emergentes para este sitio.','warning');}
    else{var u=location.href.split('#')[0]+'#mapa/'+t.id,fin=function(x){b.textContent=x;setTimeout(function(){b.textContent='Copiar enlace';},2500);};
      if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(function(){fin('Enlace copiado');},function(){fin(u);});else fin(u);}
  });
  var espera=0;function capaLista(){traerGeo().then(function(){(function q(n){if(mapa())dibujar();else if(n<30)setTimeout(function(){q(n+1);},300);})(0);});}
  window.__pvSub=window.__pvSub||{};
  window.__pvSub.mapa={aplicar:function(s){var id=String(s||'').split('/')[0];montar();setTimeout(function(){elegir(id,{ver:true});},0);},estado:function(){return '';}};
  document.addEventListener('pv:vista',function(e){var id=e.detail&&e.detail.id;if(id!=='tu-barrio')return;montar();conElPlan();cuadernillo();capaLista();espera=1;if(porId(leer())&&actual!==leer())elegir(leer(),{url:false});});
  function inicio(){montar();conElPlan();cuadernillo();
    var m=/^#(?:tu-barrio\/)?mapa\/([a-z0-9-]+)$/.exec(window.__hashInicial||'');if(m&&porId(m[1])){espera=1;elegir(m[1],{ver:true});}if(window.PV&&PV.actual&&PV.actual()==='tu-barrio')capaLista();}
  if(document.readyState!=='loading')inicio();else addEventListener('DOMContentLoaded',inicio,{once:true});
  window.fichaTerritorial=function(id){return elegir(id,{});};
  window.Territorio={quitar:quitar,porId:porId,uv:UV,loc:LOC,etiqueta:etiqueta,norm:norm,elegir:elegir,actual:function(){return actual||leer();},bajar:bajar,acciones:acciones,espacios:espacios,obras:obrasDe,geo:traerGeo,traerObras:traerObras,relacionados:function(t){return (esUV(t)?t.l:t.uv).map(porId);}};
})();
