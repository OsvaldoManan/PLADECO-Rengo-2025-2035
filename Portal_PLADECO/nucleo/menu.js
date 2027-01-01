/* nucleo/menu.js · las siete categorías del portal, en un solo lugar. Cada entrada: [ruta, nombre].
   Lo leen la barra superior, el menú de celular, el cajón de secciones, las migas de pan y el buscador. */
window.MENU=[
  {n:'Conoce Rengo',id:'conoce',d:'Cómo es la comuna y qué dicen sus datos.',g:[
    ['La comuna',[['historia','Historia'],['poblacion','Población'],['indicadores','Indicadores comunales'],['ficha-comunal','Economía y empleo'],['campo-agricultura','Campo y agricultura'],['comparador','Rengo y sus comunas vecinas']]],
    ['Personas',[['brechas','Diagnóstico social'],['colegios','Educación'],['bienestar','Bienestar y salud'],['seguridad-publica','Seguridad pública']]],
    ['Ambiente y movilidad',[['clima','Clima y medio ambiente'],['estrategia-energetica','Energía'],['transito-movilidad','Tránsito y seguridad vial'],['territorial-adv','Ciudad y campo']]],
    ['Municipio',[['diagnostico-inst','Gestión municipal'],['red-actores','Cómo funcionan las instituciones']]]]},
  {n:'Mi territorio',id:'territorio',d:'Tu barrio, tu localidad y lo que hay cerca.',g:[
    ['Busca tu lugar',[['mapa','Mi barrio o localidad'],['ficha-territorio','Ficha de tu territorio'],['consulta-direccion','Buscar una dirección'],['territorio','Unidades vecinales'],['comparador-uv','Comparar territorios'],['rengo-3d','Rengo en 3D']]],
    ['Atlas',[['atlas-mapas','Mapas de Rengo'],['atlas-comparar','Comparar mapas'],['atlas-tiempo','A través del tiempo'],['atlas-recorridos','Recorridos guiados']]],
    ['Qué hay y qué falta',[['brechas-oportunidades','Brechas y oportunidades'],['simulador-prioridad','Simulador de prioridades'],['ict-espacios-publicos','Espacios públicos'],['como-moverse','Cómo moverse'],['desigualdad','Vulnerabilidad por localidad'],['territorios-prioritarios','Prioridades'],['bienestar-mapa','Bienestar por manzana']]],
    ['Proyectos',[['que-se-esta-haciendo','Obras e inversiones'],['calculadora-uv','Tu territorio con el plan'],['cuadernillo','Ficha para imprimir']]]]},
  {n:'El PLADECO',id:'pladeco',d:'Qué es el plan, qué propone y quién responde.',g:[
    ['Conoce el plan',[['que-es-pladeco','Qué es el PLADECO'],['estado-plan','Estado del plan'],['resumen','El plan en una mirada'],['mvv','Misión, visión y principios'],['por-que-este-plan','Por qué este plan']]],
    ['Qué propone',[['matriz','Ejes y objetivos'],['decisiones','Decisiones del plan'],['accion','Las 225 acciones'],['foda-escenarios','FODA y escenarios'],['region-ods','Región y ODS'],['trazabilidad-coherencia','Trazabilidad y coherencia'],['planificacion-integrada','Relación con otros planes']]],
    ['Cómo se hizo y quién responde',[['cronograma-gantt','Calendario de elaboración'],['comisiones','Comisiones y equipo'],['gestion','Responsables y recursos'],['gobernanza-institucional','Quién coordina con quién'],['concejo','Concejo Municipal'],['metodologia','Metodología']]]]},
  {n:'Participación',id:'participacion',d:'Qué dijo la comunidad y cómo participar.',g:[
    ['Lo que dijo la comunidad',[['voz','Vecinas y vecinos'],['nna','Niñas, niños y adolescentes'],['sociedad-civil','Organizaciones comunitarias'],['voz-institucional','Funcionarios municipales'],['suenos','Sueños 2035'],['etnografia','Trabajo de campo']]],
    ['Qué pasó después',[['propuestas','Qué pasó con las propuestas'],['tejer-comunes','Redes entre organizaciones'],['participacion-electoral','Participación electoral'],['galeria','Fotografías del proceso']]],
    ['Participa',[['participa','Cómo participar'],['encuesta','Encuesta'],['presupuesto-participativo','Presupuesto participativo']]]]},
  {n:'Avances',id:'avances-menu',d:'Qué se ha informado y con qué recursos.',g:[
    ['Seguimiento',[['poa','Tablero de seguimiento'],['accion','Ficha de cada acción'],['semaforo','Semáforo de metas'],['metas-trayectoria','Metas año a año'],['boletines-municipales','Boletines municipales'],['compromisos','Compromisos y riesgos'],['visualizaciones-avanzadas','Horizontes del plan']]],
    ['Recursos y obras',[['financiamiento','Financiamiento del plan'],['inversion-bip-sni','Proyectos de inversión (BIP)'],['inversion-subdere','Cartera SUBDERE'],['situacion-financiera','Finanzas del municipio'],['cuenta-publica','Cuenta pública'],['historico-gestion','Histórico 2010-2025'],['compras-publicas','Compras públicas']]]]},
  {n:'Datos abiertos',id:'datos',d:'Documentos, bases de datos y ayuda.',g:[
    ['Documentos y datos',[['documentos','Documentos'],['datos-abiertos','Bases de datos y cartografía'],['historico-gestion','Histórico de la gestión municipal'],['calidad-datos','Calidad de la información'],['para-investigar','Para investigar'],['bienestar-fuente','Cómo citar la matriz de bienestar']]],
    ['Informes',[['construye-informe','Construye tu informe'],['una-pagina','Rengo en una página'],['infografias','Infografías'],['presentar','Presentar en una reunión']]],
    ['Ayuda y portal',[['mi-rengo','Mi Rengo'],['faq','Preguntas frecuentes'],['glosario','Glosario'],['educacion','Aprende'],['bitacora','Historial de actualizaciones'],['institucional','Información del portal'],['visitas','Visitas al portal']]]]}
];
(function(){
  function esc(t){return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');}
  function host(id){var e=document.getElementById(id);if(!e)return null;var h=e.closest('.fx-host');return h?h.id:id;}
  /* de una sección a su categoría y nombre; la primera aparición manda */
  window.MENU_DE=function(id){for(var i=0;i<MENU.length;i++)for(var j=0;j<MENU[i].g.length;j++)for(var k=0;k<MENU[i].g[j][1].length;k++)if(MENU[i].g[j][1][k][0]===id)return {i:i,cat:MENU[i],n:MENU[i].g[j][1][k][1]};return null;};
  function num(i){return '<span class="tn-tab-num">'+(i+1)+'</span> ';}
  /* v45.470 · [rediseno] · ícono de línea por destino; sin entrada, el de documento */
  var IC={'ficha-territorio':'pin','atlas-mapas':'globe','atlas-comparar':'scale','atlas-tiempo':'clock','atlas-recorridos':'flag','brechas-oportunidades':'target','simulador-prioridad':'calculator','planificacion-integrada':'folder','gobernanza-institucional':'people','calidad-datos':'check','para-investigar':'flask','construye-informe':'note','una-pagina':'doc',infografias:'image',presentar:'video','mi-rengo':'star',historia:'scroll',poblacion:'people',indicadores:'chart','ficha-comunal':'briefcase','campo-agricultura':'wheat',comparador:'scale',brechas:'people',colegios:'education',bienestar:'health','seguridad-publica':'shield',clima:'leaf','estrategia-energetica':'bolt','transito-movilidad':'traffic','territorial-adv':'buildings','diagnostico-inst':'institution','red-actores':'link',
    mapa:'pin','consulta-direccion':'search',territorio:'map','comparador-uv':'scale','rengo-3d':'mountain','ict-espacios-publicos':'tree','como-moverse':'bike',desigualdad:'target','territorios-prioritarios':'flag','bienestar-mapa':'home','que-se-esta-haciendo':'buildings','calculadora-uv':'calculator',cuadernillo:'printer',
    'que-es-pladeco':'book','estado-plan':'info',resumen:'eye',mvv:'star','por-que-este-plan':'bulb',matriz:'target',decisiones:'scale',accion:'check','foda-escenarios':'puzzle','region-ods':'globe','trazabilidad-coherencia':'link','cronograma-gantt':'calendar',comisiones:'people',gestion:'gear',concejo:'institution',metodologia:'clipboard',
    voz:'megaphone',nna:'child','sociedad-civil':'people','voz-institucional':'briefcase',suenos:'star',etnografia:'note',propuestas:'cycle','tejer-comunes':'link','participacion-electoral':'vote',galeria:'image',participa:'chat',encuesta:'clipboard','presupuesto-participativo':'money',
    poa:'chart',semaforo:'traffic','metas-trayectoria':'trend','boletines-municipales':'note',compromisos:'check','visualizaciones-avanzadas':'clock',financiamiento:'money','inversion-bip-sni':'folder','inversion-subdere':'institution','situacion-financiera':'chart','cuenta-publica':'scroll','historico-gestion':'clock','compras-publicas':'store',
    documentos:'books','datos-abiertos':'download','bienestar-fuente':'quote',faq:'info',glosario:'book',educacion:'education',bitacora:'clock',institucional:'institution',visitas:'eye'};
  window.MENU_ICO=IC;
  window.MENU_HTML=function(){
    var car='<svg class="tn-tab-car" aria-hidden="true" viewBox="0 0 24 24"><use href="#ico-chev-d"></use></svg>',d='<a class="tn-tab-btn tn-inicio" href="#inicio">Inicio</a>',m='<a class="tn-minicio" href="#inicio">Inicio</a>';
    MENU.forEach(function(c,i){
      var g=c.g.map(function(x,k){return '<div class="tn-drop-group"><div class="tn-drop-group-head">'+esc(x[0])+'</div>'+x[1].map(function(e){return '<a href="#'+e[0]+'"><svg class="ico ds-mi" aria-hidden="true" viewBox="0 0 24 24"><use href="#ico-'+(IC[e[0]]||'doc')+'"></use></svg><span>'+esc(e[1])+'</span></a>';}).join('')+'</div>';}).join('');
      d+='<div class="tn-tab tn-macro" data-macro="'+i+'"><button class="tn-tab-btn" type="button" aria-expanded="false" aria-haspopup="true">'+num(i)+esc(c.n)+car+'</button><div class="tn-drop tn-drop-macro"><p class="ds-dintro">'+esc(c.d)+'</p>'+g+'</div></div>';
      var gm=g.replace(/<svg class="ico ds-mi".*?<\/svg>/g,'');
      m+='<div class="tn-mgroup tn-mgroup-macro"><button class="tn-mgroup-btn" type="button" aria-expanded="false"><span class="tn-mnom">'+num(i)+esc(c.n)+'</span><span class="tn-mchev" aria-hidden="true">&#9662;</span></button><div class="tn-mlinks">'+gm.replace(/tn-drop-group-head/g,'tn-m-sub-head').replace(/tn-drop-group/g,'tn-m-sub')+'</div></div>';
    });
    return {d:d,m:m};
  };
  /* ── sección abierta: menú activo, migas y botón volver ── */
  var abierto=null;
  function pinta(){
    var PV=window.PV,act=PV&&PV.actual?PV.actual():'portada',pan=null;
    if(act!=='portada'){var h=document.getElementById(act),p=h&&h.querySelector('.fx-panel:not([hidden])>section[id]');pan=p?p.id:null;}
    var m=act==='portada'?null:((pan&&MENU_DE(pan))||MENU_DE(act));
    [].forEach.call(document.querySelectorAll('#tnTabs .tn-tab'),function(t){var on=!!m&&+t.getAttribute('data-macro')===m.i;t.classList.toggle('active',on);var b=t.querySelector('.tn-tab-btn');if(on)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current');});
    [].forEach.call(document.querySelectorAll('.tn-inicio,.tn-minicio'),function(a){if(act==='portada')a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
    [].forEach.call(document.querySelectorAll('#tnTabs .tn-drop a,#tnMpanel .tn-mlinks a,#mobileDrawerBody a'),function(a){var i=a.getAttribute('href').slice(1),on=act!=='portada'&&(i===pan||i===act);if(on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});
    document.body.classList.toggle('ve-cap',/^#capitulo-/.test(location.hash)||(!window.__navego&&/^#capitulo-/.test(window.__hashInicial||'')));
    /* título principal de la vista para lectores de pantalla: cada sección tiene un solo nivel 1 */
    [].forEach.call(document.querySelectorAll('[data-t1]'),function(x){x.removeAttribute('data-t1');x.removeAttribute('aria-level');x.removeAttribute('role');});
    if(act!=='portada'){var t1=[].filter.call(document.querySelectorAll('#main-content h2'),function(x){return x.getClientRects().length&&!x.hasAttribute('role');})[0];if(t1){t1.setAttribute('role','heading');t1.setAttribute('aria-level','1');t1.setAttribute('data-t1','');}}
    var g=document.getElementById('miga');if(!g)return;
    g.hidden=act==='portada';if(g.hidden)return;
    var u=PV.units.filter(function(x){return x.id===act;})[0],nh=u?u.name:'',fin=m?m.n:nh;
    var medio=m?'<li><button type="button" data-miga="'+m.i+'">'+esc(m.cat.n)+'</button></li>':'';
    g.innerHTML='<button type="button" class="miga-v" data-volver><svg class="ico" aria-hidden="true" viewBox="0 0 24 24"><use href="#ico-chev-l"></use></svg>Volver</button><ol><li><a href="#inicio">Inicio</a></li>'+medio+'<li aria-current="page">'+esc(fin)+'</li></ol>';
  }
  document.addEventListener('pv:vista',function(){setTimeout(pinta,0);});
  document.addEventListener('fx:panel',function(){setTimeout(pinta,0);});
  document.addEventListener('click',function(e){
    var t=e.target.closest?e.target:null;if(!t)return;
    if(t.closest('[data-volver]')){if(history.length>1&&window.__navego)history.back();else location.hash='#inicio';return;}
    var b=t.closest('[data-miga]');
    if(b){var tab=document.querySelector('#tnTabs .tn-tab[data-macro="'+b.getAttribute('data-miga')+'"] .tn-tab-btn');if(tab&&tab.offsetParent)setTimeout(function(){tab.click();tab.focus();},0);else if(window.toggleMobileDrawer)toggleMobileDrawer(+b.getAttribute('data-miga'));return;}
    var a=t.closest('a[href^="#"]');if(a)window.__navego=true;
    setTimeout(function(){[].forEach.call(document.querySelectorAll('#tnTabs .tn-tab'),function(x){x.querySelector('.tn-tab-btn').setAttribute('aria-expanded',x.classList.contains('open')?'true':'false');});[].forEach.call(document.querySelectorAll('#tnMpanel .tn-mgroup'),function(x){x.querySelector('.tn-mgroup-btn').setAttribute('aria-expanded',x.classList.contains('open')?'true':'false');});},0);
  },true);
  /* teclado en la barra: flechas entre categorías, Abajo entra al menú, Esc cierra y devuelve el foco */
  document.addEventListener('keydown',function(e){
    var b=e.target.closest&&e.target.closest('#tnTabs .tn-tab-btn'),dr=e.target.closest&&e.target.closest('#tnTabs .tn-drop');
    if(b){var l=[].slice.call(document.querySelectorAll('#tnTabs .tn-tab-btn')),i=l.indexOf(b);
      if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();l[(i+(e.key==='ArrowRight'?1:-1)+l.length)%l.length].focus();}
      else if(e.key==='ArrowDown'&&b.parentElement.classList.contains('tn-tab')){e.preventDefault();if(!b.parentElement.classList.contains('open'))b.click();var a=b.parentElement.querySelector('.tn-drop a');if(a)setTimeout(function(){a.focus();},30);}}
    else if(dr&&e.key==='Escape'){var x=dr.parentElement.querySelector('.tn-tab-btn');if(x)x.focus();}
  });
  window.MENU_PINTA=pinta;
})();
