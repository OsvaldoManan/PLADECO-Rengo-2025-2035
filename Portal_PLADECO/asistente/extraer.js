/* asistente/extraer.js · arma asistente/base.json con los textos que el portal ya publica. Se ejecuta dentro del portal abierto
   (lo llama generar.py); no agrega ni corrige nada. Cada trozo: [título, ruta, fuente, texto]. */
window.extraerBase=async function(parte,total){
  'use strict';
  var FUERA=/^(visitas|visitas-portada|portada|descubre-territorio|intro-|rutas-inicio|por-que-portal|desafios-plan|ejes-prioridades|cifras-franja|matriz|poa|accion|mapa|atlas|ficha-territorio|calculadora|simulador|consulta-direccion|galeria|descargas|metodologia|calidad-datos|para-investigar|construye-informe|una-pagina|infografias|presentar|mi-rengo|preguntas|encuesta|portal-cta|historico-gestion|glosario|faq$|acerca|datos-abiertos|institucional$)/;
  var BL=/^(P|LI|TR|DIV|SECTION|ARTICLE|UL|OL|TABLE|TBODY|THEAD|FIGURE|FIGCAPTION|DETAILS|SUMMARY|DL|DT|DD|BLOCKQUOTE|ASIDE|HEADER|FOOTER|CAPTION|BR|H5|H6)$/,NO=/^(SCRIPT|STYLE|SVG|CANVAS|BUTTON|NAV|SELECT|OPTION|INPUT|TEXTAREA|LABEL|NOSCRIPT|IFRAME|VIDEO|AUDIO|TEMPLATE)$/;
  var B=[],ya={};
  function lim(s){return String(s==null?'':s).replace(/[ \t\u00a0\u00ad]+/g,' ').replace(/ *\n[\n ]*/g,'\n').trim();}
  /* fuera avisos de carga, botones y correos de personas */
  function pon(t,u,f,x){x=lim(lim(x).replace(/^(Cargando .*|Cargando…|Ver fuentes|Fecha de corte por confirmar|Datos: .*Ver fuentes)$/gm,'').replace(/[\w.+-]+@[\w-]+\.[\w.]*\w/g,function(m){return /^contacto@/.test(m)?m:'';}));t=lim(t).replace(/\n/g,' ').slice(0,140);f=lim(f).replace(/\n/g,' ').slice(0,260);if(x.length<50)return;
    /* trozos de hasta 1.100 caracteres, cortados en fin de línea o de frase */
    var l=[],c='';x.split('\n').forEach(function(r){while(r.length>1100){var k=r.lastIndexOf('. ',1100);if(k<400)k=1099;r.slice(0,k+1)&&partes(r.slice(0,k+1));r=r.slice(k+1).trim();}partes(r);});if(c)l.push(c);
    function partes(r){if(!r)return;if(c&&c.length+r.length>1100){l.push(c);c='';}c+=(c?'\n':'')+r;}
    l.forEach(function(y){var k=y.toLowerCase().replace(/[^a-záéíóúñ0-9]/g,'');if(y.length<50||ya[k])return;ya[k]=1;B.push([t,u,f,y]);});}
  function esp(ms){return new Promise(function(r){setTimeout(r,ms);});}
  var S=[].slice.call(document.querySelectorAll('#main-content section[id]')).filter(function(s){return !FUERA.test(s.id);}).filter(function(s,i){return i%total===parte;}),lento=[];window.__lento=lento;
  /* primera vuelta: cada sección pide sus datos antes de leerla */
  for(var w=0;w<S.length;w++){try{PV.go(S[w].id);}catch(e){}await esp(120);}await esp(3000);
  for(var i=0;i<S.length;i++){var s=S[i],t0=performance.now();lento.push([s.id,0]);try{PV.go(s.id);}catch(e){}await esp(330);
    var h2=s.querySelector('h2'),nom=lim((window.MENU_DE&&MENU_DE(s.id)||{}).n||(h2?h2.textContent:s.id)),sub='',buf='',fu='',pie=s.querySelector('.sec-fuente');
    if(pie)fu=lim(pie.textContent).replace(/^\W*Fuentes?:\s*/i,'');
    var suelta=function(){pon(nom+(sub&&sub!==nom?': '+sub:''),'#'+s.id,fu,buf);buf='';};
    var rec=function(n){if(n.nodeType===3){buf+=n.nodeValue.replace(/\s+/g,' ');return;}if(n.nodeType!==1)return;var g=n.tagName.toUpperCase();
      if(NO.test(g)||(g==='SECTION'&&n.id)||n.classList.contains('sec-fuente')||n.classList.contains('sr-only')||n.classList.contains('leaflet-container')||n.getAttribute('aria-hidden')==='true')return;
      if(/^H[234]$/.test(g)){suelta();sub=lim(n.textContent).replace(/\n/g,' ');return;}
      if(g==='TD'||g==='TH'){if(buf&&!/\n$/.test(buf))buf+=' | ';[].forEach.call(n.childNodes,rec);return;}
      var b=BL.test(g);if(b)buf+='\n';[].forEach.call(n.childNodes,rec);if(b)buf+='\n';else buf+=' ';};
    [].forEach.call(s.childNodes,rec);suelta();lento[i][1]=Math.round(performance.now()-t0);}
  if(parte)return B;
  /* datos del portal: acciones, territorios, obras, preguntas, siglas, respuestas escritas, series y comunas */
  function n(v,d){return Number(v).toLocaleString('es-CL',{maximumFractionDigits:d==null?1:d});}
  var MZ='Matriz estratégica del PLADECO 2025-2035';
  Avances.acciones().forEach(function(a){pon('Acción '+a.id+': '+a.titulo,'#accion/'+a.id,MZ,'Acción '+a.id+' del eje '+a.eje+' ('+Avances.ejeNombre(a.eje)+'). '+a.titulo+'.\n'+a.desc+'\nResponsable: '+(a.resp||'sin indicar')+'. Financiamiento previsto: '+(a.fin||'sin indicar')+'. Plazo: '+(Avances.plazo[a.plazo]||a.plazo)+'.\nPunto de partida: '+a.base+'. Meta 2028: '+a.m28+'. Meta 2035: '+a.m35+'.\nEs una acción planificada. Estado: '+a.estado+'.');});
  TERRITORIOS.loc.concat(TERRITORIOS.uv).forEach(function(t){var uv=t.id.indexOf('uv-')===0;pon(t.n,'#mapa/'+t.id,uv?'Cálculo del portal con el Censo 2024 del INE':'Censo 2024, INE',(uv?'Unidad vecinal '+t.c.replace('UV ','')+': ':'Localidad: ')+t.n+', área '+String(t.a).toLowerCase()+'. Población: '+n(t.p)+' personas.'+(t.s?' Sectores: '+t.s.join(', ')+'.':'')+(t.nota?' '+t.nota:''));});
  var O=await Territorio.traerObras(),est={preparacion:'en preparación',confirmar:'por confirmar',terminada:'terminada',marcha:'en marcha',recursos:'con recursos asignados'};
  O.obras.forEach(function(o){pon(o.n,'#que-se-esta-haciendo','Banco Integrado de Proyectos, SUBDERE y Cuenta Pública 2025','Obra o inversión: '+o.n+'. Lugar: '+o.s+'. Estado: '+(est[o.e]||'por confirmar')+'. '+(o.d||'')+'.'+(o.m?' Costo informado: $'+n(o.m,0)+'.':'')+(o.k&&o.k.length?' Calles nombradas: '+o.k.join(', ')+'.':'')+(o.x?' '+o.x:''));});
  [].forEach.call(document.querySelectorAll('#faq .faq-item'),function(f){var q=f.querySelector('.faq-q span'),r=f.querySelector('.faq-a');if(q&&r)pon(q.textContent,'#faq','Preguntas frecuentes del portal',q.textContent+'\n'+r.textContent);});
  var gl='';[].forEach.call(document.querySelectorAll('#glosario .glosario-term'),function(g){var a=g.querySelector('.glosario-acronym'),h=g.querySelector('h3'),p=g.querySelector('p');if(h&&p)pon((a?a.textContent.trim()+': ':'')+h.textContent,'#glosario','Glosario del portal',(a?a.textContent.trim()+' significa ':'')+h.textContent.trim()+'. '+p.textContent);});
  CHATBOT_QA.forEach(function(q){if(q.ans&&q.sec)pon('Respuesta escrita: '+(q.keys||[]).slice(0,4).join(', '),'#'+q.sec,'Respuestas del asistente del portal',q.ans.replace(/\*\*/g,''));});
  var H=await (await fetch('inteligencia/historico/base.json')).json();
  H.series.forEach(function(x){pon(x.n+', por año','#historico-gestion/comparar/series/'+encodeURIComponent(x.c+(x.a?'|'+x.a:'')),'Cuentas públicas de la Municipalidad de Rengo',x.n+(x.a&&x.a!=='municipal'?' ('+x.a+')':'')+', en '+x.u+': '+x.p.map(function(p){return p[0]+': '+n(p[1],2);}).join('; ')+'.');});
  var K=await (await fetch('inteligencia/historico/comunas.json')).json(),R=K.com.filter(function(x){return x[1]==='Rengo';})[0][2];
  K.ind.forEach(function(d){var v=R[d[0]];if(!v)return;var u=d[4][d[4].length-1],o=K.com.map(function(c){var z=(c[2][d[0]]||[]).filter(function(p){return p[0]===u;})[0];return z&&[c[1],z[1]];}).filter(Boolean);
    pon(d[2]+' en Rengo y otras comunas','#historico-gestion/comunas',d[5],d[2]+' en Rengo, en '+d[3]+': '+v.map(function(p){return p[0]+': '+n(p[1]);}).join('; ')+'.\nOtras comunas en '+u+': '+o.filter(function(c){return c[0]!=='Rengo';}).map(function(c){return c[0]+' '+n(c[1]);}).join('; ')+'.');});
  return B;
};
