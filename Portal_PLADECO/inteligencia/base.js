/* inteligencia/base.js · lo que comparten todas las vistas: «Mi territorio», la barra de herramientas y la carga por partes.
   Los módulos pesados (mapas, análisis, informes, gobernanza, modos) se piden recién cuando se abre su sección. */
(function(){
  'use strict';
  var T=window.TERRITORIOS||{uv:[],loc:[],actualizado:''},TODOS=T.uv.concat(T.loc),D=document;
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();}
  function ico(n){return '<svg class="ico" aria-hidden="true" viewBox="0 0 24 24"><use href="#ico-'+n+'"></use></svg>';}
  function el(h){var d=D.createElement('div');d.innerHTML=h;return d.firstElementChild;}
  function num(v,d){return v==null?'Sin dato':Number(v).toLocaleString('es-CL',{maximumFractionDigits:d||0,minimumFractionDigits:d||0});}
  function porId(id){return TODOS.filter(function(t){return t.id===id;})[0]||null;}
  function esUV(t){return !!t&&t.id.indexOf('uv-')===0;}
  function tipo(t){return esUV(t)?'unidad vecinal '+t.c.replace('UV ',''):'localidad censal';}
  function corto(t){return t.n.split(' (')[0];}
  function aviso(m,k){if(window.showToast)showToast(esc(m),k||'info');}

  /* ── archivos y módulos: una sola petición por recurso; si falla, se puede reintentar ── */
  var P={};
  function json(u){return P[u]||(P[u]=fetch(u).then(function(r){if(!r.ok)throw new Error(u+' '+r.status);return r.json();}).catch(function(e){delete P[u];throw e;}));}
  function script(u){return P[u]||(P[u]=new Promise(function(ok,mal){var s=D.createElement('script');s.src=u;s.onload=ok;s.onerror=function(){delete P[u];s.remove();mal(new Error(u));};D.head.appendChild(s);}));}
  var MOD={};
  function modulo(n){return script('inteligencia/'+n+'.js').then(function(){return MOD[n];});}

  /* ── guardados en este equipo ── */
  var GK='pladeco.mirengo';
  function guardados(){try{return JSON.parse(localStorage.getItem(GK))||{};}catch(e){return {};}}
  function guardaTodo(o){try{localStorage.setItem(GK,JSON.stringify(o));return true;}catch(e){aviso('Este navegador no permite guardar datos.','warning');return false;}}
  function lista(k){return guardados()[k]||[];}
  function tiene(k,id){return lista(k).some(function(x){return x.id===id;});}
  function alternar(k,x){var g=guardados(),l=g[k]||[],n=l.filter(function(y){return y.id!==x.id;}),pon=n.length===l.length;if(pon)n.push(x);g[k]=n;if(guardaTodo(g))aviso(pon?'Guardado en Mi Rengo.':'Quitado de Mi Rengo.','success');D.dispatchEvent(new CustomEvent('mirengo'));return pon;}

  /* ── Mi territorio: un solo estado. La dirección manda; luego la pestaña; luego lo que la persona pidió recordar ── */
  var SK='pladeco.t',LK='pladeco.territorio',act='';
  function deURL(){try{var i=new URLSearchParams(location.search).get('territorio');return porId(i)?i:'';}catch(e){return '';}}
  function lee(s,k){try{return s.getItem(k)||'';}catch(e){return '';}}
  function recuerda(){return !!lee(localStorage,LK);}
  function escribe(id,rec){try{id?sessionStorage.setItem(SK,id):sessionStorage.setItem(SK,'-');if(rec===true||(rec==null&&recuerda()))id?localStorage.setItem(LK,id):localStorage.removeItem(LK);else if(rec===false)localStorage.removeItem(LK);}catch(e){}}
  function dir(id,hash){var q=new URLSearchParams(location.search);id?q.set('territorio',id):q.delete('territorio');q=q.toString();return location.pathname+(q?'?'+q:'')+(hash==null?location.hash:hash);}
  function poner(id,o){
    o=o||{};if(id&&!porId(id))return false;if(id===act&&!o.fuerza){if(o.rec!=null)escribe(id,o.rec);return true;}
    act=id;escribe(id,o.rec);
    if(o.url!==false)try{history[o.apila?'pushState':'replaceState'](history.state,'',dir(id));enURL=id;}catch(e){}
    pintaBarra();D.dispatchEvent(new CustomEvent('miterritorio',{detail:{id:id,territorio:porId(id)}}));
    [].forEach.call(D.querySelectorAll('select[data-territorio]'),function(x){if([].some.call(x.options,function(y){return y.value===id;}))x.value=id;});
    if(!o.eco&&window.Territorio){if(panel()==='mapa')id?Territorio.elegir(id,{}):Territorio.quitar();else if(id)D.dispatchEvent(new CustomEvent('territorio',{detail:{id:id,territorio:porId(id),eco:true}}));}
    return true;
  }
  act=deURL()||(lee(sessionStorage,SK)==='-'?'':lee(sessionStorage,SK)||lee(localStorage,LK));if(!porId(act))act='';if(act)escribe(act);
  var enURL=deURL();   /* «Atrás» también vuelve a «sin territorio», pero solo si la dirección cambió */
  window.addEventListener('popstate',function(){var u=deURL();if(u===enURL)return;enURL=u;if(u!==act)poner(u,{url:false});});

  D.addEventListener('territorio',function(e){var d=e.detail||{};if(!d.eco&&d.id)poner(d.id,{eco:true});});

  /* cuadro para elegir: busca por nombre, sector o código; si una localidad toca varias unidades vecinales, pregunta cuál */
  var dlg=null,luego=null;
  function dialogo(){
    if(dlg)return dlg;
    dlg=el('<dialog class="it-dlg" aria-labelledby="itDlgT"><form method="dialog" class="it-dlg-c"><h2 id="itDlgT">Elige tu territorio</h2><button class="it-x" value="" aria-label="Cerrar">×</button></form>'
      +'<label class="it-lab" for="itBus">Escribe tu localidad, villa o unidad vecinal</label><input type="search" id="itBus" autocomplete="off" placeholder="Por ejemplo: Rosario, Villa Oriente, Apalta">'
      +'<div class="it-dlg-l" id="itLista"></div><label class="it-chk"><input type="checkbox" id="itRec"> Recordar mi elección en este equipo</label></dialog>');
    D.body.appendChild(dlg);var b=dlg.querySelector('#itBus');
    b.addEventListener('input',function(){listar(b.value);});
    b.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();var x=dlg.querySelector('[data-el]');if(x&&b.value)x.click();}});
    dlg.addEventListener('click',function(e){
      if(e.target===dlg){dlg.close();return;}var x=e.target.closest('[data-el]');if(!x)return;
      var t=porId(x.getAttribute('data-el')),rec=dlg.querySelector('#itRec').checked;
      if(!esUV(t)&&t.uv.length>1&&!x.hasAttribute('data-ya')&&!luego){varias(t);return;}
      dlg.close();if(luego){var f=luego;luego=null;f(t.id);}else poner(t.id,{apila:true,rec:rec});
    });
    dlg.addEventListener('close',function(){luego=null;});
    return dlg;
  }
  function fila(t,x,ya){return '<li><button type="button" data-el="'+t.id+'"'+(ya?' data-ya':'')+'><strong>'+esc(corto(t))+'</strong><span>'+esc(tipo(t).replace(/^./,function(c){return c.toUpperCase();}))+(x?'. '+esc(x):'')+'</span></button></li>';}
  function varias(t){dlg.querySelector('#itLista').innerHTML='<p class="it-n">La población de '+esc(corto(t))+' se reparte en '+t.uv.length+' unidades vecinales. ¿Qué quieres ver?</p><ul>'+fila(t,'Todo el lugar, según el Censo 2024',1)+t.uv.map(function(i){return fila(porId(i),porId(i).s.slice(0,5).join(', '),1);}).join('')+'</ul>';}
  function listar(q){
    var n=norm(q),h='';
    function pasa(t){if(!n)return '-';if((' '+norm([t.n].concat(t.alt||[],t.c||'').join(' '))).indexOf(' '+n)>=0)return '-';var s=(t.s||[]).filter(function(x){return (' '+norm(x)).indexOf(' '+n)>=0;});return s.length?'Incluye '+s.slice(0,3).join(', '):'';}
    [['Localidades del Censo 2024',T.loc],['Unidades vecinales',T.uv]].forEach(function(g){var l=g[1].map(function(t){var p=pasa(t);return p?fila(t,p==='-'?'':p):'';}).join('');if(l)h+='<p class="it-gr">'+g[0]+'</p><ul>'+l+'</ul>';});
    dlg.querySelector('#itLista').innerHTML=h||'<p class="it-n">No hay un territorio con ese nombre. Prueba con el nombre de tu villa o con la localidad más cercana, o <a href="#consulta-direccion">busca tu dirección</a>.</p>';
  }
  function elegir(f){dialogo();luego=f||null;dlg.querySelector('#itBus').value='';listar('');dlg.querySelector('#itRec').checked=recuerda();dlg.querySelector('.it-chk').hidden=!!f;dlg.showModal();dlg.querySelector('#itBus').focus();}

  /* ── barra «Estás explorando…» y datos del lugar para el tema abierto ── */
  /* sección → indicadores con dato por territorio. Sin entrada: la sección no habla de territorios. [] = habla de la comuna y no hay detalle */
  var SEC={censo:['per','hog','p013','p60','pmig'],'antes-despues':[],'proyeccion-poblacion':[],colegios:['nedu','mat','njar','esc'],'estadisticas-ine':[],dashboard:['per','icp','bht','ppar'],'datos-vivo':[],graficos:[],'ficha-comunal':[],'campo-agricultura':[],
    'mbht-bienestar':['bht'],'bienestar-sectores':['bht'],'bienestar-mapa':['bht'],'analisis-estrategico-censo':['icp','phac','pagua','pint'],desigualdad:['icp','phac','pagua','pint'],'territorial-adv':['icp','phac','pagua'],'territorios-prioritarios':['icp','ninv','inv'],
    'clima-diagnostico':[],'clima-proyecciones':[],'clima-calor':['temp','n60','p60lejos'],'clima-campo':[],'estrategia-energetica':[],'ict-espacios-publicos':['nesp','espm','nver','pver'],'seguridad-publica':['neme'],'seguridad-vial':['nsin','nsinh'],'movilidad-vial':['npar','ppar'],'como-moverse':['npar','ppar','thos'],
    'inversion-bip-sni':['ninv','inv'],financiamiento:[],'inversion-subdere':[],'situacion-financiera':[],'cuenta-publica':[],voz:[],suenos:[],'sociedad-civil':[],etnografia:[],nna:['n013','p013'],'participacion-electoral':[],propuestas:[],participa:[],'que-se-esta-haciendo':'obras',poa:'acciones',matriz:'acciones',gestion:'acciones'};
  function fte(i){return i[4].indexOf(i[5])>=0?i[4]:i[4]+', '+i[5];}
  var barra=null,caja=null;
  function panel(){var a=window.PV?PV.actual():'';if(!a||a==='portada')return '';var h=D.getElementById(a),p=h&&h.querySelector('.fx-panel:not([hidden])>section[id]');return p?p.id:a;}
  function pintaBarra(){
    var mg=D.getElementById('miga');if(!mg)return;
    if(!barra){barra=el('<div id="it-terr" data-pv-global role="region" aria-label="Mi territorio"></div>');mg.parentNode.insertBefore(barra,mg);
      barra.addEventListener('click',function(e){var b=e.target.closest('[data-t]');if(!b)return;var k=b.getAttribute('data-t');if(k==='cambiar')elegir();else if(k==='todo'){poner('',{apila:true});aviso('Ahora ves toda la comuna.');}});}
    var t=porId(act);barra.hidden=!t;D.body.classList.toggle('con-terr',!!t);
    if(t)barra.innerHTML='<div class="it-terr-c">'+ico('pin')+'<p><span class="it-terr-e">Estás explorando</span> <strong>'+esc(corto(t))+'</strong> <span class="it-terr-t">'+esc(tipo(t))+', Censo 2024'+(t.ok===false||esUV(t)?', límite por confirmar':'')+'</span></p><a href="#ficha-territorio/'+t.id+'">Ver su ficha</a><button type="button" data-t="cambiar">Cambiar<span>&nbsp;territorio</span></button><button type="button" data-t="todo">Ver toda la comuna</button></div>';
    datos();
  }
  function valor(I,q,k){var i=I[k],v=q?q[k]:null;return v==null?'Sin dato':num(v,i[8])+(i[9]==='p'?' %':'');}
  function datos(){
    var id=panel(),k=SEC[id],t=porId(act),s=D.getElementById(id);if(caja){caja.remove();caja=null;}
    if(!t||k===undefined||!s)return;
    caja=el('<aside class="it-dato" aria-label="Datos de '+esc(corto(t))+' en este tema"></aside>');
    var cab=s.querySelector(':scope>.sec-header');if(cab)cab.parentNode.insertBefore(caja,cab.nextSibling);else s.insertBefore(caja,s.firstChild);
    var c=caja;
    function vacio(){c.innerHTML='<p><strong>'+esc(corto(t))+'.</strong> No existe información desagregada disponible para este territorio. Lo que ves aquí corresponde a toda la comuna.</p>';}
    if(k==='obras'||k==='acciones'){
      if(!window.Territorio){vacio();return;}
      Territorio.traerObras().then(function(){Territorio.geo().then(function(){
        var l=k==='obras'?Territorio.obras(t):Territorio.acciones(t);
        if(l===null){vacio();return;}
        c.innerHTML='<p><strong>'+esc(corto(t))+'.</strong> '+(k==='obras'?(l.length?l.length+(l.length===1?' obra con ubicación registrada':' obras con ubicación registrada')+' en este lugar.':'Ninguna obra tiene una ubicación registrada en este lugar.')+' No todas las obras tienen un punto en el mapa.':(l.length?l.length+(l.length===1?' acción lo nombra':' acciones lo nombran')+' en su texto: '+l.map(function(p){return '<a href="#accion/'+p[0]+'">'+p[0]+'</a>';}).join(', ')+'.':'Ninguna acción lo nombra en su texto.')+' La matriz del plan no registra el lugar de cada acción.')+' <a href="#ficha-territorio/'+t.id+'">Ver la ficha</a></p>';});});
      return;}
    if(!k.length){vacio();return;}
    json('inteligencia/perfiles.json').then(function(P){
      var q=P.t[t.id],h=k.filter(function(x){return P.ind[x];});if(!q){vacio();return;}
      c.innerHTML='<p class="it-dato-t">'+esc(corto(t))+' en este tema</p><dl>'+h.map(function(x){var i=P.ind[x];return '<div><dt>'+esc(i[0])+'</dt><dd>'+valor(P.ind,q,x)+'</dd><p>'+(i[9]==='p'||i[9]==='i'||i[9]==='r'?'Comuna: '+valor(P.ind,P.t.comuna,x)+'. ':'')+esc(fte(i))+'.</p></div>';}).join('')+'</dl><p class="it-n">'+(pocos(q)?'<strong>'+esc(pocos(q))+'</strong> ':'')+esc(esUV(t)?P.nota_uv:P.nota_loc)+' <a href="#ficha-territorio/'+t.id+'">Ver todos sus datos</a></p>';
    }).catch(vacio);
  }

  /* ── barra de herramientas: una por vista, en la fila de la ruta. Solo muestra lo que la vista permite ── */
  var her=null;
  function visible(x){return x.getClientRects().length>0;}
  function raiz(){var id=panel();return id?D.getElementById(id):null;}
  function nombre(){var m=D.querySelector('#miga [aria-current="page"]');return m?m.textContent.trim():D.title;}
  function descargas(){var r=raiz();if(!r)return [];return [].filter.call(r.querySelectorAll('a[download],button,a[href]'),function(b){return visible(b)&&!b.closest('.leaflet-container,.it-her')&&(b.hasAttribute('download')||/^\s*(descargar|exportar)/i.test(b.textContent));}).slice(0,12);}
  function fuente(){var r=raiz();return r&&[].filter.call(r.querySelectorAll('.sec-fuente,[class*="fuente"],[class*="-fte"],.it-fte'),visible).pop();}
  function grande(){var r=raiz();return r&&[].filter.call(r.querySelectorAll('[data-pantalla],.leaflet-container,.eel-marco'),visible)[0];}
  function enlace(){return location.origin+dir(act);}
  function copiar(u,m){u=u||enlace();var ok=function(){aviso(m||'Enlace copiado.','success');},mal=function(){window.prompt('Copia este enlace:',u);};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(ok,mal);else mal();}
  function compartir(t,u){u=u||enlace();if(navigator.share)navigator.share({title:(t||nombre())+' · PLADECO Rengo',url:u}).catch(function(){});else copiar(u);}
  var ACC={guardar:['Guardar','star'],compartir:['Compartir','send'],copiar:['Copiar enlace','link'],descargar:['Descargar','download'],imprimir:['Imprimir','printer'],fuentes:['Fuentes','books'],pantalla:['Pantalla completa','laptop']};
  function pintaHer(){
    var mg=D.getElementById('miga');if(!mg||mg.hidden)return;
    var id=panel(),f=window.getFavs?getFavs().some(function(x){return x.id===(id==='accion'&&/^#accion\/\d+/.test(location.hash)?location.hash.slice(1).split('/').slice(0,2).join('/'):id);}):false,l=['guardar','compartir','copiar'];
    if(descargas().length)l.push('descargar');l.push('imprimir');if(fuente())l.push('fuentes');if(grande()&&D.fullscreenEnabled)l.push('pantalla');
    var firma=l.join()+f+act+id;if(her&&her.isConnected&&her.dataset.f===firma)return;if(her)her.remove();
    her=el('<div class="it-her"><button type="button" class="it-her-m" aria-expanded="false" aria-controls="itHerL">'+ico('menu')+'<span>Herramientas</span></button><div class="it-her-l" id="itHerL" role="group" aria-label="Herramientas de esta sección">'+(act?'':'<button type="button" data-a="territorio" class="it-her-t">'+ico('pin')+'<span>Elegir mi territorio</span></button>')
      +l.map(function(k){var n=k==='guardar'&&f?'Guardada':ACC[k][0];return '<button type="button" data-a="'+k+'" title="'+n+'"'+(k==='guardar'?' aria-pressed="'+f+'"':'')+'>'+ico(k==='guardar'&&f?'star-fill':ACC[k][1])+'<span>'+n+'</span></button>';}).join('')+'</div></div>');
    her.dataset.f=firma;mg.appendChild(her);
  }
  function abreMenu(on){if(!her)return;her.classList.toggle('abierta',on);her.querySelector('.it-her-m').setAttribute('aria-expanded',on);}
  function menuDescargas(b){
    var l=descargas(),v=D.getElementById('itDes');if(v){v.remove();return;}
    if(l.length===1){l[0].click();return;}
    v=el('<div id="itDes" class="it-des" role="group" aria-label="Qué puedes descargar en esta sección">'+l.map(function(x,i){return '<button type="button" data-d="'+i+'">'+esc((x.getAttribute('aria-label')||x.textContent).replace(/\s+/g,' ').trim().slice(0,80))+'</button>';}).join('')+'</div>');
    v.addEventListener('click',function(e){var x=e.target.closest('[data-d]');if(x){v.remove();l[+x.getAttribute('data-d')].click();b.focus();}});
    b.parentNode.appendChild(v);v.querySelector('button').focus();
  }
  D.addEventListener('click',function(e){
    var t=e.target.closest?e.target:null;if(!t)return;
    var v=D.getElementById('itDes');if(v&&!t.closest('#itDes,[data-a="descargar"]'))v.remove();
    if(t.closest('.it-her-m')){abreMenu(!her.classList.contains('abierta'));return;}
    if(her&&her.classList.contains('abierta')&&!t.closest('.it-her'))abreMenu(false);
    if(t.closest('[data-elige-territorio]')){elegir();return;}
    var b=t.closest('[data-a]');if(!b||!b.closest('.it-her'))return;var a=b.getAttribute('data-a'),id=panel(),x;
    if(a==='descargar'){menuDescargas(b);return;}
    abreMenu(false);
    if(a==='territorio')elegir();
    else if(a==='guardar'&&window.toggleFav){var s=D.querySelector('#'+CSS.escape(id)+' h2');var ac=id==='accion'&&/^#accion\/(\d+)/.exec(location.hash),ti=ac&&window.Avances&&Avances.acciones().find(function(q){return q.id===+ac[1];});toggleFav(ac?'accion/'+ac[1]:id,ti?'Acción '+ti.id+'. '+ti.titulo:s?s.textContent.replace(/\s+/g,' ').trim():nombre());pintaHer();her.querySelector('[data-a="guardar"]').focus();}
    else if(a==='compartir')compartir();else if(a==='copiar')copiar();else if(a==='imprimir')window.print();
    else if(a==='fuentes'&&(x=fuente())){x.tabIndex=-1;x.scrollIntoView({block:'center'});x.focus({preventScroll:true});}
    else if(a==='pantalla'&&(x=grande()))x.requestFullscreen().catch(function(){aviso('Este navegador no permite la pantalla completa.','warning');});
  });
  D.addEventListener('keydown',function(e){if(e.key!=='Escape')return;var v=D.getElementById('itDes');if(v){v.remove();return;}if(her&&her.classList.contains('abierta')){abreMenu(false);her.querySelector('.it-her-m').focus();}});

  /* ── encabezado operativo: las vistas de trabajo llegan antes al contenido ── */
  var OP=/^(mapa|territorio|comparador-uv|territorios-prioritarios|calculadora-uv|cuadernillo|consulta-direccion|como-moverse|rengo-3d|historico-gestion|que-se-esta-haciendo|poa|accion|semaforo|metas-trayectoria|bienestar-mapa|datos-abiertos|documentos|bienestar-sectores|comparador|ficha-territorio|atlas.*|brechas-oportunidades|simulador-prioridad|calidad-datos|construye-informe|una-pagina|infografias|presentar|planificacion-integrada|gobernanza-institucional|para-investigar|mi-rengo|ict-espacios-publicos|seguridad-vial|movilidad-vial|gestion|visualizaciones-avanzadas|inversion-subdere)$/;
  function montar(){
    var id=panel(),s=D.getElementById(id);D.body.classList.toggle('ve-op',OP.test(id));
    pintaBarra();pintaHer();clearTimeout(montar.t);montar.t=setTimeout(pintaHer,900);
    var m=s&&s.getAttribute('data-mod');if(!m||s.dataset.listo)return;s.dataset.listo='1';
    var c=s.querySelector('.it-app')||s.appendChild(el('<div class="it-app"></div>'));c.innerHTML='<p class="it-carga" role="status">Cargando…</p>';
    modulo(m).then(function(M){return M[id.replace(/-/g,'_')](c,SUB[id]||'');}).then(function(){pintaHer();}).catch(function(e){delete s.dataset.listo;if(window.console)console.error(e);c.innerHTML='<div class="it-error" role="alert"><p>No se pudo cargar esta sección. Revisa tu conexión.</p><button type="button" class="it-b">Reintentar</button></div>';c.querySelector('button').addEventListener('click',montar);});
  }
  /* #seccion/algo: el módulo registra cómo aplicarlo; mientras no esté cargado, queda guardado */
  var SUB={},APL={};window.__pvSub=window.__pvSub||{};
  function ruta(id){window.__pvSub[id]={aplicar:function(s){SUB[id]=s;if(APL[id])setTimeout(function(){APL[id](s);},0);},estado:function(){return '';}};}
  [].forEach.call(D.querySelectorAll('section[data-mod]'),function(s){ruta(s.id);});
  (function(){var m=/^#([a-z0-9-]+)\/(.+)$/.exec(window.__hashInicial||location.hash);if(m&&window.__pvSub[m[1]]&&D.getElementById(m[1])&&D.getElementById(m[1]).hasAttribute('data-mod'))SUB[m[1]]=m[2];})();
  function url(id,sub){SUB[id]=sub;var v=D.getElementById(id);if(v&&!v.getClientRects().length)return;   /* una vista oculta no toca la dirección */
    try{history.replaceState(history.state,'',dir(act,'#'+id+(sub?'/'+sub:'')));}catch(e){}}

  /* aviso único para lugares con poca población */
  function pocos(q){return q&&q.per!=null&&q.per<200?'Aquí viven '+num(q.per)+(q.per===1?' persona':' personas')+': un porcentaje cambia mucho con muy poca gente.':'';}
  window.Intel={pocos:pocos,esc:esc,norm:norm,ico:ico,el:el,num:num,json:json,script:script,modulo:modulo,registra:function(n,o){MOD[n]=o;},alCambiar:function(id,f){APL[id]=f;},url:url,porId:porId,esUV:esUV,tipo:tipo,corto:corto,aviso:aviso,copiar:copiar,compartir:compartir,enlace:enlace,dir:dir,
    lista:lista,tiene:tiene,alternar:alternar,guardados:guardados,guardaTodo:guardaTodo,panel:panel,valor:valor,fte:fte,refrescar:pintaHer,perfiles:function(){return json('inteligencia/perfiles.json');}};
  window.MiTerritorio={actual:function(){return act;},objeto:function(){return porId(act);},poner:poner,elegir:elegir,recuerda:recuerda,recordar:function(on){escribe(act,!!on);}};
  ['pv:vista','fx:panel'].forEach(function(v){D.addEventListener(v,function(){setTimeout(montar,20);});});
  D.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-porque]');if(b)modulo('porque').then(function(M){M.abrir(b.getAttribute('data-porque')||act);}).catch(function(){aviso('No se pudo abrir la explicación. Revisa tu conexión.','warning');});});
  if(act&&window.Territorio&&panel()==='mapa')setTimeout(function(){Territorio.elegir(act,{url:false});},0);
  setTimeout(montar,0);
})();
