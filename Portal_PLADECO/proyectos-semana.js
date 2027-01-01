/* v45.497 · [proyectos-viernes] · PROYECTOS AL DÍA, CADA VIERNES. Pedido del usuario (31-12-2026): que los proyectos se actualicen una vez por
   semana y que el aviso esté siempre primero en las novedades. La tarea de GitHub (datos-externos/descargar.py) revisa los viernes el Banco
   Integrado de Proyectos y anota qué cambió; aquí solo se muestra. Si la rama «datos-externos» no responde, se usa la copia del portal, y si
   hay dos se elige la revisada más recientemente. El aviso dice la fecha de la revisión: no afirma que algo está al día si no se revisó.
   SUBDERE no entra: su sitio pide una verificación manual (captcha) y se actualiza a mano. */
(function(){
  'use strict';
  var REMOTO='https://raw.githubusercontent.com/OsvaldoManan/PLADECO-Rengo-2025-2035/datos-externos/rengo.json',LOCAL='datos-externos/rengo.json';
  var DIA=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'],MES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
  var ETAPA={EJECUCION:'Ejecución','DISEÑO':'Diseño',PREFACTIBILIDAD:'Prefactibilidad',FACTIBILIDAD:'Factibilidad',PERFIL:'Perfil',OPERACION:'Operación'};
  /* nombres abreviados de iniciativas que no están en la tabla escrita; las que no aparezcan aquí llevan el nombre oficial */
  var NOMBRE={'40085006':['Reposición y reconstrucción por las lluvias de julio de 2026',0],'40080188':['Construcción y mejoramiento de la circunvalación norte y del acceso al Hospital de Rengo',1]};
  /* v45.510 · [quien-es-quien] · nombres legibles de las instituciones. Van de la glosa más larga a la más corta; una que no esté aquí se muestra como viene */
  var OH=" REGION DEL LIBERTADOR GENERAL BERNARDO O'HIGGINS",INST=[
    ['GOBIERNO REGIONAL -'+OH,"Gobierno Regional de O'Higgins"],['SUBDIRECCION DE SERVICIOS SANITARIOS RURALES'+OH,"Subdirección de Servicios Sanitarios Rurales, MOP O'Higgins"],
    ['DIRECCION DE OBRAS HIDRAULICAS MOP'+OH,"Dirección de Obras Hidráulicas, MOP O'Higgins"],['SERVICIO VIVIENDA Y URBANIZACION'+OH,"Serviu O'Higgins"],['SEREMI VIVIENDA'+OH,"Seremi de Vivienda y Urbanismo de O'Higgins"],
    ['ARQUITECTURA MOP'+OH,"Dirección de Arquitectura, MOP O'Higgins"],['SUBSECRETARIA DESARROLLO REGIONAL Y ADMINISTRATIVO','Subdere'],['SUBDIRECCION DE SERVICIOS SANITARIOS RURALES MOP','Subdirección de Servicios Sanitarios Rurales, MOP'],
    ['CORPORACION ADMINISTRATIVA DEL PODER JUDICIAL','Corporación Administrativa del Poder Judicial'],['DIRECCION DE OBRAS HIDRAULICAS MOP','Dirección de Obras Hidráulicas, MOP'],['JUNTA NACIONAL DE JARDINES INFANTILES','Junji'],
    ['DIRECCION DE EDUCACION PUBLICA','Dirección de Educación Pública'],['SUBSECRETARIA DE EDUCACION','Subsecretaría de Educación'],['SERVICIO SALUD OHIGGINS',"Servicio de Salud O'Higgins"],['MUNICIPALIDAD DE RENGO','Municipalidad de Rengo'],['MUNICIPALIDAD DE MALLOA','Municipalidad de Malloa'],['SECTRA','Sectra, Ministerio de Transportes']];
  var FONDO={SECTORIAL:'Sectorial','F.N.D.R.':'FNDR',MUNICIPAL:'Municipal'};
  function inst(s){
    var t=String(s||'').toUpperCase(),o=[];if(!t.trim())return 'Sin dato';
    INST.forEach(function(i){var k=t.indexOf(i[0]);if(k>=0){o.push([k,i[1]]);t=t.replace(i[0],Array(i[0].length+1).join(' '));}});
    if(/[^\s-]/.test(t))return s;
    return lista(o.sort(function(a,b){return a[0]-b[0];}).map(function(x){return x[1];}));
  }
  function fondo(s){return s?lista(String(s).split(' - ').map(function(x){return FONDO[x]||x;})):'Sin dato';}
  /* mientras la copia más nueva no traiga quién ejecuta y quién financia, se toma de la otra por código y año */
  function completa(b,c){if(c)Object.keys(b.anios).forEach(function(a){var m={};((c.anios[a]||{}).iniciativas||[]).forEach(function(x){m[x.codigo]=x;});
    b.anios[a].iniciativas.forEach(function(x){var y=m[x.codigo];if(y&&x.institucion_tecnica===undefined){x.institucion_tecnica=y.institucion_tecnica;x.instituciones_financieras=y.instituciones_financieras;}});});return b;}
  var g=function(i){return document.getElementById(i);},mil=function(n){return Math.round(n).toLocaleString('es-CL',{useGrouping:'always'});},num=function(v){return typeof v==='number'&&isFinite(v);};
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
  function dia(f,sem){var m=/^(\d{4})-(\d{2})-(\d{2})/.exec(f||'');if(!m)return '';var d=new Date(+m[1],m[2]-1,+m[3]);return (sem?DIA[d.getDay()]+' ':'')+d.getDate()+' de '+MES[d.getMonth()]+' de '+m[1];}
  function lista(a){return a.length<2?a.join(''):a.slice(0,-1).join(', ')+' y '+a[a.length-1];}
  function cuenta(C){var o={};(C||[]).forEach(function(c){(o[c.tipo]=o[c.tipo]||{})[c.codigo]=1;});for(var k in o)o[k]=Object.keys(o[k]).length;return o;}
  function frase(C){
    var n=cuenta(C),p=[],s=function(k,u,v){if(n[k])p.push(n[k]===1?'1 '+u:n[k]+' '+v);};
    s('nuevo','nuevo','nuevos');s('etapa','cambió de etapa','cambiaron de etapa');s('costo','cambió de costo','cambiaron de costo');s('gasto','con nuevo gasto','con nuevo gasto');s('sale','salió de la lista','salieron de la lista');
    return p;
  }
  function pedir(u){return fetch(u,{cache:'no-cache'}).then(function(r){return r.ok?r.json():null;}).then(function(j){var b=j&&j.fuentes&&j.fuentes.bip;return b&&b.anios&&b.revisado?b:null;}).catch(function(){return null;});}

  /* v45.499 · [avisos-de-falla] · más de 9 días sin una revisión buena: falló un viernes completo y hay que decirlo */
  function atraso(b){var m=/^(\d{4})-(\d{2})-(\d{2})/.exec(b.revisado||'');return m?Math.floor((Date.now()-new Date(+m[1],m[2]-1,+m[3]).getTime())/864e5)>9:false;}

  function aviso(b){
    var h=(b.cambios||[])[0],hoy=h&&h.fecha===b.revisado,p=hoy?frase(h.cambios):[],n=b.iniciativas.length,t,x;
    if(hoy){t='Proyectos: '+lista(p.slice(0,2));x='Revisado el '+dia(b.revisado,1)+'. '+(p.length>2?'Además, '+lista(p.slice(2))+'. ':'');}
    else{t='Proyectos: '+n+' de Rengo en el Banco Integrado';x='Revisado el '+dia(b.revisado,1)+(b.anios&&b.cambios&&b.cambios.length?', sin cambios. El último fue el '+dia(h.fecha)+'. ':'. ');}
    window.__nvFija={fecha:b.revisado,titulo:t,texto:x+(atraso(b)?'La revisión semanal está atrasada: puede haber cambios que no aparecen aquí.':'Se revisa todos los viernes.'),enlace:'#inversion-bip-sni'};
    if(window.novedadesFija)window.novedadesFija();
  }

  var base=null;
  function seccion(b){
    var tb=g('bipT');if(!tb||!b)return;
    if(!base){base={};[].forEach.call(tb.rows,function(r){var c=/(\d{6,})/.exec(r.cells[0].querySelector('small').textContent);if(c)base[c[1]]={n:r.cells[0].firstChild.data,d:r.cells[1].textContent,v:r.hasAttribute('data-calle')};});}
    var nom=function(x){return base[x.codigo]?base[x.codigo].n:NOMBRE[x.codigo]?NOMBRE[x.codigo][0]:x.nombre;};
    var act=String(b.anio),An=Object.keys(b.anios).filter(function(a){return +a>=b.anio&&b.anios[a].iniciativas.length;}).sort();
    function pinta(a){
      var L=b.anios[a].iniciativas,tot=L.reduce(function(s,x){return s+(num(x.costo_total_mm)?x.costo_total_mm:0);},0),m=L[0],p=num(m.costo_total_mm)&&tot?Math.round(m.costo_total_mm/tot*100):0;
      tb.replaceChildren.apply(tb,L.map(function(x){
        var q=base[x.codigo],r=el('tr'),c=el('td','',nom(x));if(q?q.v:NOMBRE[x.codigo]&&NOMBRE[x.codigo][1])r.setAttribute('data-calle','');
        c.appendChild(el('small','','Código '+x.codigo));r.appendChild(c);r.appendChild(el('td','',q?q.d:a));r.appendChild(el('td','',ETAPA[x.etapa]||x.etapa||'Sin dato'));r.appendChild(el('td','',inst(x.institucion_responsable)));r.appendChild(el('td','',inst(x.institucion_tecnica)));c=el('td','',fondo(x.fuente_financiamiento));c.appendChild(el('small','',inst(x.instituciones_financieras)));r.appendChild(c);r.appendChild(el('td','',num(x.costo_total_mm)?mil(x.costo_total_mm/1000):'Sin dato'));return r;}));
      g('bipIntro').textContent=(L.length===1?'La iniciativa':'Las '+L.length+' iniciativas')+' de la comuna que '+(L.length===1?'postula':'postulan')+' a financiamiento en '+a+', con la etapa que piden financiar, quién las formula, las ejecuta y las financia, y su costo.';
      [].forEach.call(document.querySelectorAll('#bipEt [data-e]'),function(e){var n=L.filter(function(x){return x.etapa===e.dataset.e;}).length;e.textContent=n?n+(n===1?' iniciativa':' iniciativas')+' en '+a:'';});
      g('bipSuma').textContent='Suman '+mil(tot/1000)+' millones de pesos de costo total'+(L.length>1&&p>=20?'; el '+p+'\u00a0% corresponde a una sola: '+nom(m).charAt(0).toLowerCase()+nom(m).slice(1):'')+'. Estar en el Banco no significa que un proyecto esté aprobado o en obra: la etapa indica para qué se piden los recursos.';
      g('bipC').textContent='Solo calles y vías ('+tb.querySelectorAll('[data-calle]').length+')';g('bipM').textContent='Ver las '+L.length+' iniciativas';
      g('bipCap').textContent='Iniciativas de inversión de la comuna de Rengo en el Banco Integrado de Proyectos, '+a;
      [].forEach.call(g('bipA').children,function(e){e.setAttribute('aria-pressed',e.dataset.a===a);});
      if(window.bipVer)window.bipVer(true);
    }
    g('bipA').hidden=An.length<2;
    g('bipA').replaceChildren.apply(g('bipA'),An.map(function(a){var e=el('button','',a+' ('+b.anios[a].iniciativas.length+')');e.type='button';e.dataset.a=a;e.onclick=function(){pinta(a);};return e;}));
    pinta(act);
    if(b.corte)g('bipCorte').textContent=dia(b.corte);
    var W=g('bipRev');W.replaceChildren(el('h3','','Actualización semanal'));
    W.appendChild(el('p','','Revisado el '+dia(b.revisado,1)+'. '+(b.corte?'El Ministerio publicó estos datos con corte al '+dia(b.corte)+'. ':'')+'El portal consulta la fuente todos los viernes; el Ministerio la renueva cerca de una vez al mes, así que habrá semanas sin cambios.'));
    if(b.estado==='dato anterior'||atraso(b))W.appendChild(el('p','',(b.estado==='dato anterior'?'La última consulta falló. Se muestran los datos de la revisión anterior.':'La revisión semanal está atrasada: puede haber cambios que no aparecen aquí.')));
    var H=b.cambios||[];
    if(!H.length)W.appendChild(el('p','','Todavía no hay cambios registrados: la comparación comienza con esta revisión.'));
    H.slice(0,6).forEach(function(h,i){
      var d=el('details');if(!i)d.open=true;d.appendChild(el('summary','',dia(h.fecha)+': '+lista(frase(h.cambios))));
      var u=el('ul');h.cambios.forEach(function(c){
        var v=function(x){return x==null||x===''?'sin dato':c.tipo==='etapa'?ETAPA[x]||x:num(x)?'$'+mil(x/1000)+' millones':String(x);};
        var t=c.tipo==='nuevo'?'nueva en la lista '+c.anio:c.tipo==='sale'?'ya no aparece en la lista '+c.anio:({etapa:'etapa',costo:'costo total',gasto:'gasto del año'})[c.tipo]+' '+c.anio+', de '+v(c.antes)+' a '+v(c.ahora);
        var li=el('li','',nom(c)+': '+t+'. ');li.appendChild(el('small','','Código '+c.codigo));u.appendChild(li);});
      d.appendChild(u);W.appendChild(d);});
    var s=el('p','','Los proyectos de SUBDERE van aparte: su sitio pide una verificación manual y no se puede consultar solo. '),k=el('a','','Ver la cartera SUBDERE y su fecha');k.href='#inversion-subdere';s.appendChild(k);W.appendChild(s);W.hidden=false;
  }

  var vista='';
  function cargar(){
    Promise.all([pedir(REMOTO),pedir(LOCAL)]).then(function(r){
      var b=r[0]&&r[1]?(r[0].revisado>=r[1].revisado?r[0]:r[1]):r[0]||r[1];if(!b)return;completa(b,b===r[0]?r[1]:r[0]);
      var f=b.revisado+b.estado;if(f===vista)return;vista=f;aviso(b);seccion(b);});
  }
  cargar();setInterval(function(){if(!document.hidden)cargar();},3600000);
})();
