/* nucleo/avances.js · tablero de seguimiento, ficha de cada acción, estado del plan y trazabilidad de propuestas.
   Regla: sin reporte no hay avance. Un avance ausente es null y nunca se muestra ni se promedia como 0 %. */
(function(){
  'use strict';
  if(typeof _POL==='undefined'||!_POL.length) return;
  window.POA_ESTADO=window.POA_ESTADO||{};window.POA_META_LINK=window.POA_META_LINK||{};
  var EST={'sin reporte':'Sin reporte','programada':'Programada','no iniciada':'No iniciada, confirmada','en formulación':'En formulación','en ejecución':'En ejecución','suspendida':'Suspendida','atrasada':'Atrasada','finalizada':'Finalizada','cancelada':'Cancelada','no aplica':'No aplica'};
  var FIN=['idea','formulación','postulación','financiamiento aprobado','licitación','ejecución','recepción','cierre'];
  var PLAZO={C:'Corto plazo (2026 a 2028)',M:'Mediano plazo (2029 a 2031)',L:'Largo plazo (2032 a 2035)'},RANGO={C:[2026,2028],M:[2029,2031],L:[2032,2035]};
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();}
  function n1(v){return Number(v).toLocaleString('es-CL',{maximumFractionDigits:1});}
  function limpio(t){return String(t||'').replace(/O"H/g,'O’H').replace(/(\S?)"([^"]*)"/g,function(m,a,b){return (a&&a!=='('?a+' ':a)+'«'+b.trim()+'»';}).trim();}
  /* une solo variantes de escritura del mismo nombre */
  var DIR={'secplac':'SECPLAC','secplan':'SECPLAC','informatica':'Informática','unidad de informatica':'Informática','administracion':'Administración Municipal','administracion municipal':'Administración Municipal','secretaria municipal':'Secretaría Municipal','dir transito':'Dirección de Tránsito','direccion transito':'Dirección de Tránsito','transito':'Dirección de Tránsito','depto medio ambiente':'Depto. de Medio Ambiente','dpto medio ambiente':'Depto. de Medio Ambiente','dir seguridad publica':'Dirección de Seguridad Pública','direccion seguridad publica':'Dirección de Seguridad Pública','dsp':'Dirección de Seguridad Pública','proteccion civil':'Dirección de Protección Civil','direccion proteccion civil':'Dirección de Protección Civil','innovacion y gestion':'Innovación y Gestión','depto salud':'Depto. de Salud Municipal','depto salud municipal':'Depto. de Salud Municipal','direccion aseo y ornato':'Aseo y Ornato','concejo':'Concejo Municipal','juridica':'Asesoría Jurídica','asesoria juridica':'Asesoría Jurídica','dir des economico':'Desarrollo Económico','desarrollo economico':'Desarrollo Económico','depto deportes':'Depto. de Deportes','depto vivienda':'Depto. de Vivienda','unidad ma':'Unidad de Medio Ambiente (por crear)','unidad ma por crear':'Unidad de Medio Ambiente (por crear)','depto cultura':'Cultura'};
  function partes(t,mapa){var v={};String(t||'').split(/\s*\+\s*|\s*\/\s*|,\s*/).forEach(function(x){x=x.trim();if(x)v[(mapa&&mapa[norm(x)])||x.replace(/O"H/,'O’H')]=1;});return Object.keys(v);}
  /* v45.514 · las cifras de pobreza de la matriz son de la Casen 2022; la de 2024 usa otra metodología (BCN, Reporte Comunal 2026) */
  window.notaPobreza=function(x){return /pobreza/i.test(x)&&/(^|[^\d,.])(5,4|13,6) ?%/.test(x)?'<p class="nt-nota">Las cifras de pobreza de este texto son de la Casen 2022. En la Casen 2024 son 19,7 % por ingresos y 17,0 % multidimensional. No se comparan: el ministerio cambió la forma de medir la pobreza.</p>':'';};
  function ejeNom(i){var E=(typeof EJES!=='undefined')&&EJES[i-1];return E?E.name:'Eje '+i;}
  function ejeCorto(i){var E=(typeof EJES!=='undefined')&&EJES[i-1];return E?(E.short||E.name):'Eje '+i;}
  function armar(){return _POL.map(function(p){
    var o=POA_ESTADO[p[0]]||{},e=EST[o.estado]?o.estado:'sin reporte';
    return {id:p[0],eje:p[1],oe:p[2]||'',oeNom:String(p[3]||'').replace(/^OE \d+\.\d+\s*/,''),area:p[4]||'',titulo:limpio(p[5]),desc:limpio(p[6]),diag:limpio(p[7]),ind:p[8]||'',base:p[9]||'',m28:p[10]||'',m35:p[11]||'',
      plazo:String(p[12]||'').trim(),resp:String(p[13]||'').trim(),fin:String(p[14]||'').trim(),ods:String(p[15]||'').trim(),dirs:partes(p[13],DIR),fuentes:partes(p[14]),
      estado:e,avance:typeof o.avance==='number'?o.avance:null,avFin:typeof o.avFin==='number'?o.avFin:null,anio:o.anio||null,rep:o};
  });}
  var D=armar();window.accionesPOA=D;
  function rep(a){return a.estado!=='sin reporte';}
  function prom(l,k){var v=l.filter(function(a){return a[k]!==null;});return v.length?{v:v.reduce(function(t,a){return t+a[k];},0)/v.length,n:v.length}:null;}
  function pct(p){return p?n1(p.v)+' %':'Sin información suficiente';}

  /* ── avances informados en 2026 (boletines/boletines.json) · v45.504 · muestran actividad: no son reporte ni cambian estado o avance ── */
  var INF=null,INFJ=null,IE={hecho:'Realizado o entregado',marcha:'En marcha',gestion:'En gestión'};
  function infT(a){return (INF&&INF[a.id])||[];}
  /* v45.507 · fechas: cuenta la publicación de cada fuente. Un avance entra si alguna de sus fuentes se publicó en el período */
  function conFecha(){return !!(INF&&(F.desde||F.hasta));}
  function enRango(d){return (!F.desde||d>=F.desde)&&(!F.hasta||d<=F.hasta);}
  function fechaDe(h){var v=h.fuentes.map(function(f){return f.fecha;}).filter(enRango).sort();return v[v.length-1]||'';}
  function inf(a){var h=infT(a);return conFecha()?h.filter(fechaDe).sort(function(x,y){return fechaDe(y).localeCompare(fechaDe(x));}):h;}
  function ultima(a){return inf(a).map(fechaDe).sort().pop()||'';}
  function dia(s){return s?(+s.slice(8))+'-'+s.slice(5,7)+'-'+s.slice(0,4):'';}
  function periodo(){return F.desde&&F.hasta?'entre el '+dia(F.desde)+' y el '+dia(F.hasta):F.desde?'desde el '+dia(F.desde):F.hasta?'hasta el '+dia(F.hasta):'en 2026';}
  var TRI=[['Enero a marzo','2026-01-01','2026-03-31'],['Abril a junio','2026-04-01','2026-06-30'],['Julio a septiembre','2026-07-01','2026-09-30'],['Octubre a diciembre','2026-10-01','2026-12-31'],['Todo 2026','','']];
  function fechaOk(v){return v===''||/^20(2[6-9]|3[0-5])-\d\d-\d\d$/.test(v);}
  function marcaTri(){[].forEach.call(document.querySelectorAll('#avTablero [data-tri]'),function(b){var t=TRI[+b.getAttribute('data-tri')];b.setAttribute('aria-pressed',String(t[1]===F.desde&&t[2]===F.hasta));});}
  function conE(l,e){return l.filter(function(a){return inf(a).some(function(h){return h.estado===e;});}).length;}
  function conInf(l){return l.filter(function(a){return inf(a).length;}).length;}
  function pasaInf(a){var h=inf(a);if(conFecha()&&F.inf!=='no'&&!h.length)return false;return !INF||!F.inf||(F.inf==='no'?!h.length:F.inf==='si'?h.length>0:h.some(function(x){return x.estado===F.inf;}));}
  function celInf(a){var h=inf(a);return h.length?'<span class="av-i" data-e="'+h[0].estado+'">'+IE[h[0].estado]+'</span><small>'+esc(h[0].titulo)+(h.length>1?'. <a href="#accion/'+a.id+'">Y '+(h.length-1)+' más</a>':'')+'</small>':'Por informar';}
  function mesT(s){var p=String(s).split('-');return ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'][p[1]-1]+' de '+p[0];}
  function avisoInf(){
    var x=document.getElementById('poaInf');if(!x||!INF)return;var c={hecho:0,marcha:0,gestion:0},s=0,n=conInf(D);INFJ.hechos.forEach(function(h){c[h.estado]++;if(!h.accion)s++;});
    x.innerHTML='<div class="av-ip"><strong>'+n+' de las '+D.length+' acciones tienen avances informados en 2026.</strong> Son '+(INFJ.hechos.length-s)+' obras, entregas y gestiones publicadas por la Municipalidad, sus redes y la prensa. Otras '+s+' no corresponden a una acción del plan. En total hay '+c.hecho+' realizadas o entregadas, '+c.marcha+' en marcha y '+c.gestion+' en gestión.</div>'
      +'<div class="av-ip">Se actualiza cada tres meses, porque hay que recopilar la información y los antecedentes. Última revisión: '+(+INFJ.revisado.slice(8))+' de '+mesT(INFJ.revisado)+'. Próxima: '+mesT(INFJ.proxima_revision)+'.</div>'
      +'<div class="av-bar"><button type="button" class="av-btn" data-av="ver-inf">Ver las '+n+' acciones con avances</button><a class="av-btn" href="#boletines-municipales">Ver los avances por eje</a></div>';
    x.hidden=false;
  }
  function informar(j){
    if(INF)return;INFJ=j;INF={};j.hechos.forEach(function(h){if(h.accion)(INF[h.accion]=INF[h.accion]||[]).push(h);});
    avisoInf();var o=document.getElementById('avOrdC');if(o)o.hidden=false;var e=document.activeElement,k=e&&e.matches&&e.matches('#avTablero [data-f]')?e.getAttribute('data-f'):'';if(k==='q')F.q=e.value;pinta(k);
    var b=document.getElementById('avFicha');if(b&&b.getAttribute('data-id')){var ab=document.activeElement&&b.contains(document.activeElement);fichaAccion(b.getAttribute('data-id'));var h=ab&&b.querySelector('h3');if(h)h.focus({preventScroll:true});}
  }

  /* ── tablero ── */
  var F0={eje:'',oe:'',dir:'',inf:'',desde:'',hasta:'',estado:'',fin:'',plazo:'',anio:'',terr:'',q:''},F=Object.assign({},F0),AGR='eje',ORD='plan',TODAS=false;
  function terrIds(){var t=F.terr&&window.Territorio&&Territorio.porId(F.terr);if(!t)return null;return (Territorio.acciones(t)||[]).map(function(p){return p[0];});}
  function lista(){
    var q=norm(F.q),ids=terrIds();
    var z=D.filter(function(a){
      if(F.eje&&a.eje!==+F.eje||F.oe&&a.oe!==F.oe||F.dir&&a.dirs.indexOf(F.dir)<0||!pasaInf(a)||F.estado&&a.estado!==F.estado||F.fin&&a.fuentes.indexOf(F.fin)<0||F.plazo&&a.plazo!==F.plazo)return false;
      if(F.anio){var r=a.anio?[a.anio,a.anio]:RANGO[a.plazo];if(!r||+F.anio<r[0]||+F.anio>r[1])return false;}
      if(ids&&ids.indexOf(a.id)<0)return false;
      return !q||q===String(a.id)||q.split(' ').every(function(w){return norm(a.id+' '+a.titulo+' '+a.area+' '+a.oe+' '+a.oeNom+' '+a.resp+' '+a.ods).indexOf(w)>=0;});
    });
    return INF&&ORD==='fecha'?z.slice().sort(function(a,b){return ultima(b).localeCompare(ultima(a));}):z;
  }
  function cuenta(k){var c={};D.forEach(function(a){(Array.isArray(a[k])?a[k]:[a[k]]).forEach(function(v){c[v]=(c[v]||0)+1;});});return c;}
  function op(v,t,s){return '<option value="'+esc(v)+'"'+(String(s)===String(v)?' selected':'')+'>'+esc(t)+'</option>';}
  function campo(k,l,o){return '<label class="av-c"><span>'+l+'</span><select data-f="'+k+'">'+op('','Todos',F[k])+o+'</select></label>';}
  function filtros(){
    var oes={};D.forEach(function(a){if(!F.eje||a.eje===+F.eje)oes[a.oe]=a.oeNom;});
    var cd=cuenta('dirs'),cf=cuenta('fuentes'),ce=cuenta('estado'),al=function(a,b){return a.localeCompare(b,'es');},T=window.TERRITORIOS,an=[];for(var y=2026;y<=2035;y++)an.push(y);
    return '<label class="av-c av-q"><span>Buscar por número, nombre o tema</span><input type="search" data-f="q" value="'+esc(F.q)+'" placeholder="Por ejemplo: 91, ciclovías, veredas"></label>'
      +campo('eje','Eje',[1,2,3,4,5,6].map(function(i){return op(i,i+'. '+ejeCorto(i),F.eje);}).join(''))
      +campo('oe','Objetivo',Object.keys(oes).sort(function(a,b){return a.localeCompare(b,'es',{numeric:true});}).map(function(k){return op(k,k+' '+oes[k].slice(0,60),F.oe);}).join(''))
      +campo('dir','Dirección o unidad',Object.keys(cd).sort(al).map(function(k){return op(k,k+' ('+cd[k]+')',F.dir);}).join(''))
      +(INF?campo('inf','Avances informados en 2026',[['si','Con avances'],['hecho','Realizado o entregado'],['marcha','En marcha'],['gestion','En gestión'],['no','Por informar']].map(function(x){return op(x[0],x[1],F.inf);}).join(''))
        +'<div class="av-tri" role="group" aria-label="Elegir un período de 2026">'+['desde','hasta'].map(function(k){return '<label class="av-c"><span>Publicado '+k+'</span><input type="date" data-f="'+k+'" min="2026-01-01" value="'+esc(F[k])+'"></label>';}).join('')
        +TRI.map(function(t,i){return '<button type="button" class="av-btn" data-av="tri" data-tri="'+i+'" aria-pressed="false">'+t[0]+'</button>';}).join('')+'<div class="av-tn">Se usa la fecha en que se publicó cada avance, que puede ser posterior a cuando ocurrió.</div></div>':'')
      +(D.some(rep)||F.estado?campo('estado','Estado según SECPLAC',Object.keys(EST).map(function(k){return op(k,EST[k]+' ('+(ce[k]||0)+')',F.estado);}).join('')):'')
      +'<details class="av-mas"'+(F.fin||F.plazo||F.anio||F.terr?' open':'')+'><summary>Más filtros</summary><div class="av-filtros">'
      +campo('plazo','Horizonte',Object.keys(PLAZO).map(function(k){return op(k,PLAZO[k],F.plazo);}).join(''))
      +campo('anio','Año previsto',an.map(function(y){return op(y,y,F.anio);}).join(''))
      +campo('fin','Fuente posible de financiamiento',Object.keys(cf).sort(al).map(function(k){return op(k,k+' ('+cf[k]+')',F.fin);}).join(''))
      +campo('terr','Localidad o unidad vecinal que nombra',T?'<optgroup label="Localidades">'+T.loc.map(function(t){return op(t.id,t.n,F.terr);}).join('')+'</optgroup><optgroup label="Unidades vecinales">'+T.uv.map(function(t){return op(t.id,t.n+' ('+t.c+')',F.terr);}).join('')+'</optgroup>':'')+'</div></details>';
  }
  function kpi(v,t,s){return '<div class="av-k"><dt>'+t+'</dt><dd'+(String(v).length>8?' class="av-txt"':'')+'>'+v+'</dd>'+(s?'<p>'+s+'</p>':'')+'</div>';}
  function estadoTag(a){return '<span class="av-e" data-e="'+esc(a.estado)+'">'+EST[a.estado]+'</span>';}
  function grupos(l){
    var g={},nom={eje:function(k){return k+'. '+ejeCorto(k);},oe:function(k){return k;},dirs:String,plazo:function(k){return PLAZO[k]||'Sin plazo';},fuentes:String,estado:function(k){return EST[k];}}[AGR];
    l.forEach(function(a){(Array.isArray(a[AGR])?a[AGR]:[a[AGR]]).forEach(function(k){(g[k]=g[k]||[]).push(a);});});
    var ks=Object.keys(g);ks.sort(AGR==='eje'||AGR==='oe'?function(a,b){return a.localeCompare(b,'es',{numeric:true});}:AGR==='plazo'?function(a,b){return 'CML'.indexOf(a)-'CML'.indexOf(b);}:function(a,b){return g[b].length-g[a].length;});
    var hay=l.some(rep),mx=Math.max.apply(null,ks.map(function(k){return g[k].length;}).concat(1));
    return '<div class="av-scroll" tabindex="0" role="region" aria-label="Resumen por grupo"><table class="av-t"><thead><tr><th scope="col">Grupo</th><th scope="col">Acciones planificadas</th>'+(INF?'<th scope="col">Con avances'+(conFecha()?' en el período':' en 2026')+'</th><th scope="col">Realizado o entregado</th><th scope="col">En marcha</th><th scope="col">En gestión</th>':'')+(hay?'<th scope="col">Con reporte de SECPLAC</th><th scope="col">Avance físico</th>':'')+'</tr></thead><tbody>'
      +ks.map(function(k){var r=g[k].filter(rep).length;return '<tr><th scope="row">'+esc(nom(k))+'</th><td><span class="av-b"><i style="width:'+(100*g[k].length/mx)+'%"></i></span>'+g[k].length+'</td>'+(INF?'<td><strong>'+conInf(g[k])+'</strong></td><td>'+conE(g[k],'hecho')+'</td><td>'+conE(g[k],'marcha')+'</td><td>'+conE(g[k],'gestion')+'</td>':'')+(hay?'<td>'+r+'</td><td>'+(prom(g[k],'avance')?pct(prom(g[k],'avance')):'')+'</td>':'')+'</tr>';}).join('')+'</tbody></table></div>'
      +(INF?'<p class="nt-nota">La tabla cuenta acciones. Una acción puede tener a la vez algo realizado, algo en marcha y algo en gestión.</p>':'')
      +(AGR==='dirs'||AGR==='fuentes'?'<p class="nt-nota">Una acción puede tener varias '+(AGR==='dirs'?'unidades':'fuentes')+', así que la suma supera el total de acciones.'+(AGR==='fuentes'?' Son fuentes posibles que indica el plan. No significan que el dinero esté asignado.':'')+'</p>':'');
  }
  function pinta(foco){
    var box=document.getElementById('avTablero');if(!box)return;
    var l=lista(),r=l.filter(rep),filtrado=l.length!==D.length,S=window.seguimientoPlanilla&&seguimientoPlanilla.acciones,c={};l.forEach(function(a){c[a.estado]=(c[a.estado]||0)+1;});
    /* al escribir una fecha no se vuelven a dibujar los filtros: se perdería lo que se está escribiendo */
    if(foco!=='desde'&&foco!=='hasta')box.querySelector('.av-filtros').innerHTML=filtros();marcaTri();
    /* v45.505 · sin cobertura ni recuadros vacíos: lo que informa SECPLAC aparece solo cuando existe */
    box.querySelector('.av-res').innerHTML='<dl class="av-ks">'+kpi(l.length,'Acciones planificadas',filtrado?'de '+D.length+' en todo el plan':'')
      +(INF?kpi(conInf(l),'Con avances informados '+periodo(),'')+kpi(conE(l,'hecho'),'Con algo realizado o entregado','')+kpi(conE(l,'marcha'),'Con algo en marcha','')+kpi(conE(l,'gestion'),'Con algo en gestión',''):'')
      +(r.length?kpi(r.length,'Con reporte de SECPLAC',S&&S.corte?'Último reporte: '+S.corte.toLocaleDateString('es-CL'):''):'')
      +(prom(l,'avance')?kpi(pct(prom(l,'avance')),'Avance físico','Promedio simple de '+prom(l,'avance').n+' acciones que informan avance'):'')
      +(prom(l,'avFin')?kpi(pct(prom(l,'avFin')),'Avance financiero','Promedio simple de '+prom(l,'avFin').n+' acciones'):'')+'</dl>'
      +(r.length?'<p class="av-est"><strong>Por estado:</strong> '+Object.keys(EST).filter(function(k){return c[k];}).map(function(k){return EST[k].toLowerCase()+' '+c[k];}).join(', ')+'.</p>':'');
    var oe=document.querySelector('#avAgr option[value="estado"]');if(oe)oe.hidden=oe.disabled=!D.some(rep);
    box.querySelector('.av-grupos').innerHTML=l.length?grupos(l):'';
    var v=TODAS?l:l.slice(0,25);
    box.querySelector('.av-n').textContent=l.length===1?'1 acción':l.length+' acciones';
    box.querySelector('.av-lista').innerHTML=l.length?'<table class="av-t av-acc"><thead><tr><th scope="col">N.º</th><th scope="col">Acción</th><th scope="col">Eje</th><th scope="col">Unidad responsable</th><th scope="col">Horizonte</th>'+(INF?'<th scope="col">Informado en 2026</th><th scope="col">Fecha de publicación</th>':'')+''+(r.length?'<th scope="col">Estado según SECPLAC</th><th scope="col">Avance físico</th>':'')+'</tr></thead><tbody>'
      +v.map(function(a){return '<tr><td data-l="N.º">'+a.id+'</td><th scope="row"><a href="#accion/'+a.id+'">'+esc(a.titulo)+'</a></th><td data-l="Eje">'+esc(ejeCorto(a.eje))+'</td><td data-l="Unidad">'+esc(a.dirs.join(', '))+'</td><td data-l="Horizonte">'+esc((PLAZO[a.plazo]||'Sin plazo').replace(/ \(.*/,''))+'</td>'+(INF?'<td data-l="Informado en 2026">'+celInf(a)+'</td><td data-l="Fecha de publicación">'+dia(ultima(a))+'</td>':'')+(r.length?'<td data-l="Estado según SECPLAC">'+estadoTag(a)+'</td><td data-l="Avance físico">'+(a.avance===null?'Por informar':n1(a.avance)+' %')+'</td>':'')+'</tr>';}).join('')+'</tbody></table>'
      +(l.length>v.length?'<button type="button" class="av-btn" data-av="todas">Mostrar las '+l.length+' acciones</button>':''):'<p class="av-vacio">'+(F.desde&&F.hasta&&F.desde>F.hasta?'La fecha «desde» es posterior a la fecha «hasta». Cambia una de las dos. ':'Ninguna acción cumple con estos filtros. ')+'<button type="button" class="av-btn" data-av="limpiar">Quitar los filtros</button></p>';
    if(foco&&foco!=='desde'&&foco!=='hasta'){var e=box.querySelector('[data-f="'+foco+'"]');if(e){e.focus();if(foco==='q')e.setSelectionRange(e.value.length,e.value.length);}}
  }
  function consulta(){return Object.keys(F).filter(function(k){return F[k]!=='';}).map(function(k){return k+'='+encodeURIComponent(F[k]);}).join('&');}
  function url(){try{var c=consulta();history.replaceState(null,'','#poa'+(c?'/'+c:''));}catch(e){}}
  function csv(l,todo){
    var f=[['numero','accion','eje','objetivo','unidad_responsable','horizonte','fuentes_posibles','ods','avances_informados_2026','estado','avance_fisico','avance_financiero','fecha_corte','nota']];
    l.forEach(function(a){f.push([a.id,a.titulo,a.eje+'. '+ejeNom(a.eje),a.oe+' '+a.oeNom,a.resp,PLAZO[a.plazo]||'',a.fin,a.ods,(todo?infT(a):inf(a)).map(function(h){return IE[h.estado]+': '+h.titulo+' ('+(todo?h.fecha:fechaDe(h))+')';}).join(' | '),EST[a.estado],a.avance===null?'':n1(a.avance),a.avFin===null?'':n1(a.avFin),a.rep.corte||'',a.rep.nota||(rep(a)?'':'Sin reporte de seguimiento: no equivale a 0 %')]);});
    if(window.Territorio)Territorio.bajar('acciones-pladeco-rengo.csv',f);
  }
  function avisa(b,t){var x=b.textContent;b.textContent=t;setTimeout(function(){b.textContent=x;},2500);}
  function copiar(b,u){if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(function(){avisa(b,'Enlace copiado');},function(){avisa(b,u);});else avisa(b,u);}
  var RAIZ=location.href.split('#')[0];

  /* ── ficha de una acción ── */
  /* v45.508 · un dato que nadie ha informado no se muestra; aparece cuando la planilla de SECPLAC lo trae */
  function dl(f){return '<dl class="av-dl">'+f.filter(function(x){return x[1];}).map(function(x){return '<div><dt>'+x[0]+'</dt><dd>'+x[1]+'</dd></div>';}).join('')+'</dl>';}
  function fichaAccion(id){
    var a=D.filter(function(x){return x.id===+id;})[0],box=document.getElementById('avFicha');if(!box)return;
    var sel=document.getElementById('avSel');if(sel)sel.value=a?a.id:'';
    if(!a){box.innerHTML='<p class="av-vacio">Elige una acción en la lista para ver su ficha.</p>';return;}
    var r=a.rep,T=window.Territorio,ter=T?T.uv.concat(T.loc).filter(function(t){return (T.acciones(t)||[]).some(function(p){return p[0]===a.id;});}):[];
    var fi=FIN.indexOf(r.estadoFin),i=D.indexOf(a);
    var rel=D.filter(function(x){return x!==a&&x.oe===a.oe;}).slice(0,5),par=origenes(a);
    box.innerHTML='<article class="av-ficha"><header><p class="av-num">Acción '+a.id+' de '+D.length+'</p><h3 tabindex="-1">'+esc(a.titulo)+'</h3>'+(rep(a)?'<p>'+estadoTag(a)+'</p>':INF&&!infT(a).length?'<p><span class="av-i">Avances de 2026 por informar</span></p>':'')+'</header>'
      +'<section data-bol="'+a.id+'" hidden></section>'   /* lo llena nucleo/boletines.js si hay algún avance informado en 2026 sobre esta acción */
      +'<section><h4>Qué se propone</h4><p>'+esc(a.desc)+'</p></section><section><h4>Qué problema aborda</h4><p>'+esc(a.diag)+'</p><p class="nt-nota">Texto de la matriz del plan. Algunas de sus cifras no indican la fuente.</p>'+notaPobreza(a.diag)+'</section>'
      +'<section><h4>Ubicación en el plan</h4>'+dl([['Eje',a.eje+'. '+esc(ejeNom(a.eje))],['Objetivo',esc(a.oe+' '+a.oeNom)],['Área',esc(a.area)],['Objetivos de Desarrollo Sostenible',esc(a.ods)]])+'</section>'
      +'<section><h4>Quién responde y cuándo</h4>'+dl([['Unidades municipales',esc(a.dirs.join(', '))],['Horizonte',esc(PLAZO[a.plazo]||'')],['Fecha de inicio',esc(r.inicio)],['Fecha de término',esc(r.termino)],['Próximo hito',esc(r.hito)],['Último reporte',esc(r.corte)]])+'</section>'
      +'<section><h4>Cómo se medirá</h4>'+dl([['Indicadores',esc(a.ind)],['Línea base',esc(a.base)],['Meta 2028',esc(a.m28)],['Meta 2035',esc(a.m35)],['Avance físico',a.avance===null?'':n1(a.avance)+' %']])+'</section>'
      +'<section><h4>Financiamiento</h4>'+dl([['Fuentes posibles según el plan',esc(a.fuentes.join(', '))],['Presupuesto aprobado',esc(r.aprobado)],['Presupuesto ejecutado',esc(r.ejecutado)],['Avance financiero',a.avFin===null?'':n1(a.avFin)+' %'],['Código BIP',esc(r.bip)],['Mercado Público',esc(r.mp)]])
      +(fi>=0?'<ol class="av-fin" aria-label="Etapa del financiamiento">'+FIN.map(function(x,k){return '<li'+(k===fi?' aria-current="step"':'')+(k<fi?' class="ok"':'')+'>'+x+'</li>';}).join('')+'</ol>':'')
      +'<p class="nt-nota">Una fuente posible no es dinero asignado. La etapa de financiamiento aparece cuando la unidad responsable la informa.</p></section>'
      +(ter.length?'<section><h4>Territorio</h4><p>El texto de la acción nombra: '+ter.map(function(t){return '<a href="#mapa/'+t.id+'">'+esc(t.n)+'</a>';}).join(', ')+'.</p><p class="nt-nota">La matriz no registra el lugar donde se ejecutará cada acción.</p></section>':'')
      +(par.length?'<section><h4>Origen participativo</h4><p>Su justificación cita: '+par.map(function(o){return o.t.toLowerCase();}).join(', ')+'.</p></section>':'')
      +(r.nota||r.respaldo?'<section><h4>Reporte</h4><p>'+esc(r.nota)+'</p>'+(/^https:\/\//.test(r.respaldo||'')?'<p><a href="'+esc(r.respaldo)+'" target="_blank" rel="noopener">Documento de respaldo</a></p>':'')+'</section>':'')
      +(rel.length?'<section><h4>Otras acciones del mismo objetivo</h4><ul>'+rel.map(function(x){return '<li><a href="#accion/'+x.id+'">'+x.id+'. '+esc(x.titulo)+'</a></li>';}).join('')+'</ul></section>':'')
      +'<p class="nt-nota">Fuente: matriz estratégica del PLADECO 2025-2035 y planilla de seguimiento de SECPLAC. Las fechas, los montos y el porcentaje de avance se agregan cuando la unidad responsable los informa.</p>'
      +'<div class="nt-acc"><button type="button" class="av-btn" data-av="copiar-accion">Copiar enlace</button><button type="button" class="av-btn" data-av="csv-accion">Descargar (CSV)</button><button type="button" class="av-btn" data-av="imprimir">Imprimir</button>'
      +(i>0?'<a class="av-btn" href="#accion/'+D[i-1].id+'">Acción anterior</a>':'')+(i<D.length-1?'<a class="av-btn" href="#accion/'+D[i+1].id+'">Acción siguiente</a>':'')+'</div></article>';
    box.setAttribute('data-id',a.id);if(window.Boletines)Boletines.ficha();
  }

  /* ── propuestas de la comunidad: qué instrumento cita la justificación de cada acción ── */
  var ORI=[{k:'encuesta',t:'Encuesta ciudadana',p:'Vecinas y vecinos',r:/encuesta ciudadana|n=119/i},{k:'nna',t:'Encuesta a niñas, niños y adolescentes',p:'Niñas, niños y adolescentes',r:/encuesta NNA|n=21|NNA (evalúa|identifica|\(encuesta)|% (de )?NNA/i},{k:'jjvv',t:'Entrevistas a juntas de vecinos',p:'Organizaciones comunitarias',r:/JJVV[^.]{0,25}entrevistadas/i},{k:'etno',t:'Etnografía social',p:'Vecinas y vecinos',r:/etnograf[ií]a social/i},{k:'func',t:'Encuesta a funcionarios municipales',p:'Funcionarios municipales',r:/encuesta funcionaria|n=116|% de los funcionarios/i}];
  function origenes(a){return ORI.filter(function(o){return o.r.test(a.diag);});}
  var G={ori:'',eje:'',terr:'',tema:'',estado:''};
  function propuestas(foco){
    var box=document.getElementById('avPropuestas');if(!box)return;
    var con=D.filter(function(a){return origenes(a).length;}),t=G.terr&&window.Territorio?(Territorio.acciones(Territorio.porId(G.terr))||[]).map(function(p){return p[0];}):null;
    var l=con.filter(function(a){return (!G.ori||origenes(a).some(function(o){return o.k===G.ori;}))&&(!G.eje||a.eje===+G.eje)&&(!t||t.indexOf(a.id)>=0)&&(!G.tema||a.area===G.tema)&&(!G.estado||a.estado===G.estado);});
    var ar={};con.forEach(function(a){if(a.area)ar[a.area]=1;});
    function s(k,n,o){return '<label class="av-c"><span>'+n+'</span><select data-g="'+k+'">'+op('','Todos',G[k])+o+'</select></label>';}
    box.innerHTML='<div class="av-filtros">'+s('ori','Quién participó',ORI.map(function(o){return op(o.k,o.p+': '+o.t.toLowerCase(),G.ori);}).join(''))+s('eje','Eje',[1,2,3,4,5,6].map(function(i){return op(i,i+'. '+ejeCorto(i),G.eje);}).join(''))+s('tema','Tema',Object.keys(ar).sort().map(function(k){return op(k,k,G.tema);}).join(''))
      +s('terr','Territorio que nombra',window.TERRITORIOS?TERRITORIOS.loc.map(function(x){return op(x.id,x.n,G.terr);}).join(''):'')+s('estado','Estado',Object.keys(EST).map(function(k){return op(k,EST[k],G.estado);}).join(''))+'</div>'
      +'<p role="status"><strong>'+l.length+' de '+D.length+' acciones</strong> citan en su justificación un instrumento de participación'+(l.length!==con.length?' y cumplen con estos filtros':'')+'.</p>'
      +'<div class="av-scroll" tabindex="0" role="region" aria-label="Acciones con origen participativo"><table class="av-t av-acc"><thead><tr><th scope="col">Lo que dijo la comunidad</th><th scope="col">Acción del plan</th><th scope="col">Objetivo</th><th scope="col">Responsable</th><th scope="col">Fuentes posibles</th><th scope="col">Estado</th></tr></thead><tbody>'
      +l.slice(0,foco==='todas'?999:20).map(function(a){var o=origenes(a),fr=(a.diag.match(/[^.]+(?:\.\d[^.]*)*\./g)||[]).filter(function(x){return o[0].r.test(x);})[0]||'';
        return '<tr><td data-l="Dicho por">'+esc(fr.trim())+' <small>'+esc(o.map(function(x){return x.t;}).join(', '))+'</small></td><th scope="row"><a href="#accion/'+a.id+'">'+a.id+'. '+esc(a.titulo)+'</a></th><td data-l="Objetivo">'+esc(a.oe)+'</td><td data-l="Responsable">'+esc(a.dirs.join(', '))+'</td><td data-l="Fuentes">'+esc(a.fuentes.join(', '))+'</td><td data-l="Estado">'+estadoTag(a)+'</td></tr>';}).join('')+'</tbody></table></div>'
      +(foco!=='todas'&&l.length>20?'<button type="button" class="av-btn" data-av="prop-todas">Mostrar las '+l.length+'</button>':'');
    if(foco&&foco!=='todas'){var e=box.querySelector('[data-g="'+foco+'"]');if(e)e.focus();}
  }

  /* ── estado del plan: una sola fuente, nucleo/estado-pladeco.json ── */
  function etapas(){
    var b=[].slice.call(document.querySelectorAll('[data-estado-pladeco]'));if(!b.length)return;
    fetch('nucleo/estado-pladeco.json',{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(j){
      window.ESTADO_PLADECO=j;
      b.forEach(function(x){var corto=x.getAttribute('data-estado-pladeco')==='corto';
        x.innerHTML='<ol class="ep">'+j.etapas.map(function(e){var ok=e.estado==='Con respaldo publicado';
          return '<li class="'+(ok?'ok':'')+'"><strong>'+esc(e.etapa)+'</strong><span class="ep-e">'+esc(e.estado)+'</span>'+(corto?'':'<dl class="av-dl"><div><dt>Fecha</dt><dd>'+esc(e.fecha||'Sin fecha registrada')+'</dd></div><div><dt>Respaldo</dt><dd>'+(e.enlace?'<a href="'+esc(e.enlace)+'">'+esc(e.documento)+'</a>':'Sin documento registrado')+'</dd></div><div><dt>Unidad</dt><dd>'+esc(e.unidad||'Sin información')+'</dd></div></dl>'+(e.nota?'<p>'+esc(e.nota)+'</p>':''))+'</li>';}).join('')+'</ol>'
          +'<dl class="av-dl ep-f">'+j.fechas.map(function(f){return '<div><dt>'+esc(f.que)+'</dt><dd>'+esc(f.que==='Actualización del portal'&&window.versionInfo?versionInfo.ultimaActualizacion:f.fecha||'Sin fecha registrada')+'</dd></div>';}).join('')+'</dl>';});
    }).catch(function(){b.forEach(function(x){x.innerHTML='<p class="av-vacio">No se pudo cargar el estado del plan. Recarga la página para intentarlo otra vez.</p>';});});
  }

  /* ── eventos ── */
  var tq;
  document.addEventListener('input',function(e){if(e.target.matches&&e.target.matches('#avTablero input[data-f="q"]')){clearTimeout(tq);var v=e.target.value;tq=setTimeout(function(){F.q=v;TODAS=false;pinta('q');url();},250);}});
  document.addEventListener('change',function(e){
    var x=e.target;if(!x.matches)return;
    if(x.matches('#avTablero input[type=date]')){if(!x.validity.badInput&&fechaOk(x.value)){F[x.getAttribute('data-f')]=x.value;TODAS=false;pinta(x.getAttribute('data-f'));url();}return;}
    if(x.id==='avOrd'){ORD=x.value;pinta();return;}
    if(x.matches('#avTablero select[data-f]')){var k=x.getAttribute('data-f');F[k]=x.value;if(k==='eje')F.oe='';TODAS=false;pinta(k);url();}
    else if(x.id==='avAgr'){AGR=x.value;pinta();}
    else if(x.matches('[data-g]')){var g=x.getAttribute('data-g');G[g]=x.value;propuestas(g);}
    else if(x.id==='avSel'&&x.value)location.hash='#accion/'+x.value;
  });
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('[data-av]');if(!b)return;var k=b.getAttribute('data-av'),id=(document.getElementById('avFicha')||{getAttribute:function(){}}).getAttribute('data-id');
    if(k==='limpiar'){F=Object.assign({},F0);TODAS=false;pinta();url();}else if(k==='todas'){TODAS=true;pinta();}
    else if(k==='tri'){var t=TRI[+b.getAttribute('data-tri')],i=b.getAttribute('data-tri');F.desde=t[1];F.hasta=t[2];TODAS=false;pinta();url();var nb=document.querySelector('#avTablero [data-tri="'+i+'"]');if(nb)nb.focus({preventScroll:true});}
    else if(k==='ver-inf'){F=Object.assign({},F0,{inf:'si'});TODAS=true;pinta();url();var z=document.querySelector('#avTablero .av-n');if(z){z.tabIndex=-1;z.focus({preventScroll:true});z.parentNode.scrollIntoView({block:'center'});}}
    else if(k==='csv')csv(lista());else if(k==='csv-accion')csv(D.filter(function(a){return a.id===+id;}),true);
    else if(k==='copiar'){var c=consulta();copiar(b,RAIZ+'#poa'+(c?'/'+c:''));}else if(k==='copiar-accion')copiar(b,RAIZ+'#accion/'+id);
    else if(k==='imprimir')window.print();else if(k==='prop-todas')propuestas('todas');
  });
  window.__pvSub=window.__pvSub||{};
  window.__pvSub.poa={aplicar:function(s){F=Object.assign({},F0);String(s||'').split('&').forEach(function(p){var i=p.indexOf('='),k=p.slice(0,i);if(k in F0)try{F[k]=decodeURIComponent(p.slice(i+1));}catch(e){}});if(!fechaOk(F.desde))F.desde='';if(!fechaOk(F.hasta))F.hasta='';TODAS=false;pinta();setTimeout(url,0);},estado:function(){return '';}};
  window.__pvSub.accion={aplicar:function(s){fichaAccion(parseInt(s,10));setTimeout(function(){try{history.replaceState(null,'','#accion/'+parseInt(s,10));}catch(e){}var h=document.querySelector('#avFicha h3');if(h)h.focus({preventScroll:true});},120);},estado:function(){return '';}};
  window.__poaRecargar=function(){D=armar();window.accionesPOA=D;pinta();propuestas();var b=document.getElementById('avFicha');if(b&&b.getAttribute('data-id'))fichaAccion(b.getAttribute('data-id'));};
  window.__poaReset=function(){F=Object.assign({},F0);pinta();};
  window.Avances={informar:informar,estados:EST,acciones:function(){return D;},origenes:origenes,ejeNombre:ejeNom,ejeCorto:ejeCorto,plazo:PLAZO,filtrar:function(f){F=Object.assign({},F0,f);return lista();},resumen:function(){return {total:D.length,rep:D.filter(rep).length,fis:prom(D,'avance')};}};
  var hecho=false;
  function dibujar(){if(hecho)return;hecho=true;pinta();propuestas();etapas();var s=document.getElementById('avSel');if(s)s.innerHTML='<option value="">Elige una acción</option>'+D.map(function(a){return '<option value="'+a.id+'">'+a.id+'. '+esc(a.titulo)+'</option>';}).join('');var b=document.getElementById('avFicha');if(b&&!b.getAttribute('data-id'))fichaAccion(0);else if(b&&s)s.value=b.getAttribute('data-id');}
  /* el tablero se dibuja al abrir la vista de avances o la de propuestas, no en la portada */
  document.addEventListener('pv:vista',function(e){var i=e.detail&&e.detail.id;if(/^(avances|propuestas)$/.test(i))dibujar();else if(i==='portada'||i==='estado-plan')etapas();});
  /* este archivo se carga después del motor de vistas: se atiende la vista y la dirección con que se abrió el portal */
  if(window.PV&&PV.actual){
    var act=PV.actual(),h0=String(window.__hashInicial||location.hash).replace(/^#/,''),k0=h0.split('/')[0],r0=h0.slice(k0.length+1);
    if(/^(avances|propuestas)$/.test(act)){dibujar();if(r0&&(k0==='poa'||k0==='accion'))window.__pvSub[k0].aplicar(r0);}
    else if(act==='portada'||act==='estado-plan')etapas();
  }
})();
