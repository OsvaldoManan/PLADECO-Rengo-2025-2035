/* v45.463 · [visitas] · contador de la portada, origen de las visitas, «¿Desde dónde nos visitas?» y «¿Te sirvió esta sección?».
   No usa cookies, no consulta la IP ni servicios externos: todo va a la planilla del equipo (backend-appscript.js, versión 2).
   Si la planilla todavía usa la versión anterior (visits.v distinto de 2), no se muestra nada de esto. */
(function(){
  var LUGARES=[['rengo','Ciudad de Rengo'],['rosario','Rosario'],['otra-localidad','Otra localidad de Rengo'],['ohiggins','Otra comuna de O’Higgins'],['otra-region','Otra región de Chile'],['otro-pais','Otro país']];
  var MOTIVOS=[['no-encontre','No encontré lo que buscaba'],['no-se-entiende','No se entiende'],['dato-con-error','Hay un dato con error'],['no-funciono','Algo no funcionó']];
  var activo=false, vista='portada', vistaEl=null;
  function $(i){return document.getElementById(i);}
  function num(n){return (Number(n)||0).toLocaleString('es-CL');}
  function lee(k){try{return localStorage.getItem(k);}catch(e){return null;}}
  function graba(k,v){try{localStorage.setItem(k,v);}catch(e){}}
  function crea(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
  function fecha(iso){var p=String(iso||'').split('-');if(p.length!==3)return '';return Number(p[2])+' de '+['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'][Number(p[1])-1]+' de '+p[0];}
  function envia(d){return window.visitasPublicas&&window.visitasPublicas()?backendFetch(d.action,'POST',d):Promise.resolve({ok:true});}

  function barras(host,filas){
    host.textContent='';
    var tot=filas.reduce(function(a,f){return a+f[1];},0);
    if(!tot){host.appendChild(crea('p','vo-nota','Aún no hay datos.'));return;}
    var ul=crea('ul','vo-barras');
    filas.filter(function(f){return f[1]>0;}).sort(function(a,b){return b[1]-a[1];}).forEach(function(f){
      var pc=f[1]/tot*100, li=crea('li');
      li.appendChild(crea('span','vo-n',f[0]));
      li.appendChild(crea('span','vo-v',num(f[1])+' ('+(pc<1?'menos de 1':Math.round(pc))+' %)'));
      var b=crea('span','vo-b'), i=crea('i');i.style.width=Math.max(1,pc)+'%';b.setAttribute('aria-hidden','true');b.appendChild(i);li.appendChild(b);
      ul.appendChild(li);
    });
    host.appendChild(ul);
  }
  function pares(o){return Object.keys(o||{}).map(function(k){return [k,Number(o[k])||0];});}

  function pregunta(){
    var caja=$('vpLugar');if(!caja)return;
    caja.textContent='';
    if(lee('pladeco-lugar')){caja.appendChild(crea('p','vp-ok','Gracias por contarnos desde dónde nos visitas.'));return;}
    var fs=crea('fieldset'), lg=crea('legend',null,'¿Desde dónde nos visitas?');fs.appendChild(lg);
    var g=crea('div','vp-ops');
    LUGARES.forEach(function(l){var b=crea('button','vp-op',l[1]);b.type='button';b.addEventListener('click',function(){
      [].forEach.call(g.children,function(x){x.disabled=true;});
      envia({action:'lugar',lugar:l[0]}).then(function(r){
        if(r&&r.ok){graba('pladeco-lugar','1');pregunta();}
        else{[].forEach.call(g.children,function(x){x.disabled=false;});nota.textContent='No se guardó tu respuesta. Revisa tu conexión e inténtalo de nuevo.';}
      });});g.appendChild(b);});
    fs.appendChild(g);caja.appendChild(fs);
    var nota=crea('p','vp-nota','Es voluntario y anónimo.');caja.appendChild(nota);
  }

  window.visitasPintar=function(s){
    if(!s||s.v!==2)return;
    activo=true;
    var h=$('visitas-portada');
    if(h){
      $('vpEst').textContent='';$('vpEst').hidden=true;
      $('vpTxt').textContent='Total desde el '+fecha(s.desde);
      $('vpTotal').textContent=num(s.total);$('vpHoy').textContent=num(s.today);$('vpSem').textContent=num(s.week);$('vpMes').textContent=num(s.month);
      barras($('vpSitio'),pares(s.origenes));barras($('vpEquipo'),pares(s.dispositivos));pregunta();
    }
    var o=$('visitOrigen');
    if(o){
      o.hidden=false;
      barras($('voLugar'),LUGARES.map(function(l){return [l[1],Number((s.lugares||{})[l[0]])||0];}));
      barras($('voSitio'),pares(s.origenes));
      barras($('voEquipo'),pares(s.dispositivos));
      barras($('voPais'),pares(s.paises));
    }
    util();
  };

  function util(){
    var viejo=$('utilSeccion');if(viejo)viejo.remove();
    if(!activo||!vistaEl||vista==='portada'||vista==='visitas')return;
    var id=vista, k='pladeco-util-'+id, d=crea('div','us');d.id='utilSeccion';
    d.setAttribute('role','group');d.setAttribute('aria-labelledby','usP');
    var est=crea('p','us-e');est.setAttribute('role','status');
    function fin(){d.textContent='';est.textContent='Gracias, tu respuesta ayuda a mejorar el portal.';d.appendChild(est);}
    function manda(si,m){return envia({action:'util',seccion:id,util:si,motivo:m||''}).then(function(r){
      if(r&&r.ok){graba(k,'1');fin();}else{est.textContent='No se guardó tu respuesta. Revisa tu conexión e inténtalo de nuevo.';d.appendChild(est);}});}
    function fila(ops,rot){d.textContent='';var p=crea('p','us-p',rot);p.id='usP';d.appendChild(p);var g=crea('div','vp-ops');
      ops.forEach(function(o){var b=crea('button','vp-op',o[0]);b.type='button';b.addEventListener('click',o[1]);g.appendChild(b);});d.appendChild(g);return g;}
    if(lee(k))return;
    fila([['Sí',function(){manda(true);}],['No',function(){
      var g=fila(MOTIVOS.map(function(m){return [m[1],function(){manda(false,m[0]);}];}),'¿Qué faltó?');g.firstChild.focus();
    }]],'¿Te sirvió esta sección?');
    var nav=vistaEl;nav.insertBefore(d,nav.firstChild);
  }
  document.addEventListener('pv:vista',function(e){
    vista=e.detail.id;vistaEl=vista==='portada'?null:e.detail.els[e.detail.els.length-1];util();
  });
  document.addEventListener('visitas:error',function(){var e=$('vpEst');if(e&&!activo)e.textContent='No pudimos cargar las visitas. Recarga la página para intentarlo de nuevo.';});
  document.addEventListener('visitas:datos',function(e){window.visitasPintar(e.detail);});
  if(window.__visitas)window.visitasPintar(window.__visitas);
})();
