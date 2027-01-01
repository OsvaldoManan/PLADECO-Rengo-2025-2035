/* nucleo/buscador.js · buscador del portal. Un índice armado con los datos (territorios, acciones, obras, indicadores,
   secciones, documentos, espacios, preguntas y siglas), no con el texto de la página: así no entran botones, avisos de carga
   ni opciones de filtros. Dibuja dentro de la paleta #cmdPalette; abrir, cerrar y teclado siguen en index.html.
   Regla: una iniciativa solo se muestra «en» un territorio si su texto lo nombra o su punto cae dentro del límite. */
(function(){
  'use strict';
  var $=function(i){return document.getElementById(i);};
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();}
  function raiz(w){if(w.length<4)return w==='luz'?'luc':w;w=w.replace(/s$/,'').replace(/z$/,'c');return w.length>3?w.replace(/e$/,''):w;}
  function raices(s){var o={};norm(s).split(' ').forEach(function(w){if(w)o[raiz(w)]=1;});return Object.keys(o);}
  function miles(n,d){return Number(n).toLocaleString('es-CL',{maximumFractionDigits:d==null?1:d});}

  var CAT=[['terr','Territorios'],['acc','Acciones del plan'],['obra','Obras e inversiones'],['ind','Indicadores'],['sec','Secciones del portal'],['plan','Ejes, objetivos y unidades'],['esp','Espacios públicos'],['doc','Documentos y datos'],['faq','Preguntas frecuentes'],['gls','Siglas y conceptos'],['her','Herramientas']];
  var NOM={};CAT.forEach(function(c){NOM[c[0]]=c[1];});
  var VACIAS={};('a al ante con cual cuales cuando cuanto cuanta cuantos cuantas de del desde donde el en entre es esta estan este estos existe existen existir hay haber la las lo los me mi mis para por porque puedo que quien quienes se si sin sobre son su sus tiene tienen tener un una unas uno unos y o ver saber quiero conocer busca buscar informacion sector comuna comunal rengo pladeco contempla contemplan considera incluye hacer como fue ser sera hacen').split(' ').forEach(function(w){VACIAS[w]=1;});
  /* palabras que dicen qué tipo de cosa se busca, no de qué trata */
  var PISTA={proyecto:1,iniciativa:1,obra:1,accion:1,propuesta:1,programa:1};
  var FLOJA={publico:1,publica:1,municipal:1,nuevo:1,nueva:1,mejor:1};   /* acompañan, no deciden */
  var FRASES=[[/\bareas? verdes?\b/g,'areaverde'],[/\b(adultos? mayores?|personas? mayores|tercera edad)\b/g,'adultomayor'],[/\b(tarjeta vecino)\b/g,'tarjetavecino'],[/\b(av|avda|avenida)\b/g,'avenida']];
  var SIN=[['ciclovia','bicicleta','cicleta','ciclista','ciclopaseo'],['vereda','acera','peatonal'],['alumbrado','luminaria','iluminacion','luminico'],['areaverde','parque','plaza','arborizacion','arbolado'],['seguridad','delincuencia','delito','robo','patrullaje','televigilancia','prevencion'],['basura','residuo','reciclaje','aseo','microbasural'],['salud','cesfam','hospital','consultorio','posta','cecosf'],['colegio','escuela','liceo','educacion','educativo'],['adultomayor','envejecimiento'],['alcantarillado','saneamiento','agua','apr','sanitario'],['vivienda','habitacional','casa','campamento'],['trabajo','empleo','laboral','omil'],['inversion','bip','subdere','financiamiento','presupuesto'],['deporte','deportivo','cancha','multicancha','gimnasio'],['calle','pavimento','pavimentacion','vial','camino','vialidad'],['transporte','movilidad','micro','bus','recorrido','paradero'],['discapacidad','inclusion','accesibilidad'],['ninez','nna','infancia','nino','nina','adolescente'],['mascota','perro','animal','veterinaria'],['inundacion','riesgo','emergencia','desastre'],['habitante','poblacion','persona'],['turismo','turistico','enoturismo','vina'],['cultura','cultural','patrimonio','patrimonial'],['mujer','genero','vif'],['clima','climatico','sequia','calor'],['campo','rural','agricultura','agricola'],['participacion','participar','vecino','comunidad'],['delincuencia','seguridad']];
  var SINO={};SIN.forEach(function(g){g=g.map(raiz);g.forEach(function(w){SINO[w]=(SINO[w]||[]).concat(g.filter(function(x){return x!==w;}));});});
  function frases(s){s=norm(s);FRASES.forEach(function(f){s=s.replace(f[0],f[1]);});return s;}

  /* ── índice ── */
  var IX=null,VOC=null,extra=null;
  function E(c,t,sub,ir,cl,txt,o){var T=raices(frases(t)),e=Object.assign({c:c,t:t,s:sub,ir:ir,cl:cl||'',txt:txt||'',nt:norm(t),T:T,K:raices(frases(cl||'')),X:raices(frases(txt||''))},o||{});return e;}
  function limpiaH(el){if(!el)return '';var c=el.cloneNode(true);[].forEach.call(c.querySelectorAll('a[href^="#"],.anchor,.anchor-link,button,svg,.sr-only,[aria-hidden="true"]'),function(x){x.remove();});return c.textContent.replace(/\s+/g,' ').trim();}
  function abrirEn(id,fn){return function(){window.PV?PV.go(id):(location.hash='#'+id);setTimeout(fn,450);};}
  function indice(){
    if(IX)return IX;
    var L=[],T=window.TERRITORIOS,A=window.Avances?Avances.acciones():[];
    if(T)T.loc.concat(T.uv).forEach(function(t){var uv=t.id.indexOf('uv-')===0;L.push(E('terr',t.n,(uv?'Unidad vecinal '+t.c.replace('UV ',''):'Localidad')+', '+String(t.a).toLowerCase()+' · '+miles(t.p)+' personas',"#mapa/"+t.id,(t.alt||[]).join(' ')+(uv?' unidad vecinal '+t.c:' localidad sector barrio'),uv?t.s.join(' '):'',{id:t.id}));});
    A.forEach(function(a){L.push(E('acc',a.titulo,'Acción '+a.id+' · '+Avances.ejeCorto(a.eje)+' · '+(a.resp||'Sin responsable indicado'),'#accion/'+a.id,a.area+' '+a.oeNom+' '+a.dirs.join(' '),a.desc+' '+a.diag+' '+a.ind+' '+a.fin,{n:a.id,tema:a.eje,a:a}));});
    /* indicadores: la línea base y las metas tal como están en la matriz; ninguna es avance medido */
    var N={'Cob. Preescolar':'Cobertura preescolar (%)','Salud Mental NNA':'Salud mental de niñas, niños y adolescentes (%)','Bullying Habitual':'Bullying habitual (%)','Esp. Deportivos/1000':'Espacios deportivos por mil habitantes','Empleo Juvenil':'Empleo juvenil (%)','MIPYMES Formales':'Mipymes formales','Áreas Verdes m²/hab':'Áreas verdes por habitante (m²)','Reciclaje %':'Reciclaje (%)','APR Rural %':'Agua potable rural (%)','Caminos Pavim. km':'Caminos pavimentados (km)','Identidad NNA %':'Identidad de niñas, niños y adolescentes con la comuna (%)','Tasa Denuncias':'Tasa de denuncias','Ejec. PLADECO %':'Ejecución del PLADECO (%)','Trámites Digital %':'Trámites digitales (%)','Gini Territorial':'Gini territorial','Dep. FNDR %':'Dependencia del FNDR (%)'};
    if(typeof METAS!=='undefined')METAS.forEach(function(m){L.push(E('ind',N[m.n]||m.n,'Línea base '+miles(m.lb,3)+' · meta 2028: '+miles(m.m28,3)+' · meta 2035: '+miles(m.m35,3)+'. Meta del plan, no avance medido.','#metas-trayectoria',m.n+' meta indicador'));});
    if(typeof CENSO_2024!=='undefined'){var C=CENSO_2024;[['Población de Rengo',miles(C.poblacion_total)+' personas','poblacion','habitante personas cuantas viven gente',12],['Población urbana y rural',miles(C.urbano)+' urbana ('+miles(C.pct_urbano)+' %) y '+miles(C.rural)+' rural ('+miles(C.pct_rural)+' %)','poblacion','campo ciudad'],['Hogares',miles(C.hogares),'poblacion','familias'],['Viviendas',miles(C.viviendas_total),'poblacion','casas'],['Densidad de población',miles(C.densidad)+' habitantes por km²','poblacion','superficie'],['Edad mediana',miles(C.edad_mediana)+' años','poblacion',''],['Personas de 60 años o más',miles(C.mayores_60)+' ('+miles(C.pct_mayores_60)+' %)','poblacion','adulto mayor adultos mayores envejecimiento'],['Menores de 18 años',miles(C.menores_0_17)+' ('+miles(C.pct_menores_0_17)+' %)','poblacion','ninos ninas adolescentes infancia'],['Personas migrantes',miles(C.migrantes)+' ('+miles(C.pct_migrantes)+' %)','poblacion','extranjeros'],['Pueblos originarios',miles(C.pueblos_originarios)+' personas ('+miles(C.pct_pueblos_orig)+' %)','poblacion','mapuche'],['Personas con discapacidad',miles(C.discapacidad)+' ('+miles(C.pct_discapacidad)+' %)','poblacion','inclusion'],['Agua de la red pública',miles(C.agua_red)+' % de las viviendas','poblacion','agua potable'],['Alcantarillado',miles(C.alcantarillado)+' % de las viviendas','poblacion','saneamiento'],['Internet en la vivienda',miles(C.internet)+' %','poblacion','conexion'],['Hacinamiento',miles(C.hacinamiento_pct)+' % de las viviendas','poblacion',''],['Escolaridad promedio',miles(C.escolaridad_promedio)+' años','poblacion','educacion estudios'],['Desocupación',miles(C.tasa_desocupacion)+' %','poblacion','desempleo cesantia trabajo empleo']].forEach(function(x){L.push(E('ind',x[0],x[1]+' · Censo 2024, INE','#'+x[2],x[3]+' censo','',{b:x[4]}));});}
    /* secciones: nombre del menú, título visible y subtítulos */
    var D={},ya={};if(typeof CMD_SECTIONS!=='undefined')CMD_SECTIONS.forEach(function(s){D[s.id]=s;});
    [].forEach.call(document.querySelectorAll('#main-content section[id]'),function(s){
      var id=s.id;if(ya[id]||/^(inicio-|accion$|cifras|reconoc|novedades|por-que-portal|visitas-portada|ejes-pri|desafios|intro-|portada)/.test(id))return;ya[id]=1;
      var m=window.MENU_DE&&MENU_DE(id),h=limpiaH(s.querySelector('.sec-header h2')||s.querySelector('h2')),t=(m&&m.n)||h;if(!t)return;
      var p=s.closest('.fx-host'),hs=[].map.call(s.querySelectorAll('h3'),limpiaH).join(' ').slice(0,1500);
      L.push(E('sec',t,(D[id]&&D[id].desc)||(m?m.cat.n:'')||(h!==t?h:''),'#'+id,h+' '+((D[id]&&D[id].name+' '+D[id].desc)||''),hs,{menu:!!m}));
    });
    if(A.length){var J={},O={},U={};A.forEach(function(a){J[a.eje]=(J[a.eje]||0)+1;(O[a.oe]=O[a.oe]||{n:0,t:a.oeNom,e:a.eje}).n++;a.dirs.forEach(function(d){U[d]=(U[d]||0)+1;});});
      Object.keys(J).forEach(function(i){L.push(E('plan','Eje '+i+'. '+Avances.ejeCorto(+i),Avances.ejeNombre(+i)+' · '+J[i]+' acciones','#poa/eje='+i,Avances.ejeNombre(+i),'',{tema:+i}));});
      Object.keys(O).forEach(function(k){L.push(E('plan',k+' '+O[k].t,'Objetivo estratégico · '+O[k].n+(O[k].n===1?' acción':' acciones'),'#poa/oe='+encodeURIComponent(k),'objetivo','',{tema:O[k].e}));});
      Object.keys(U).forEach(function(k){L.push(E('plan',k,'Responsable o corresponsable de '+U[k]+(U[k]===1?' acción':' acciones'),'#poa/dir='+encodeURIComponent(k),'direccion unidad municipal responsable'));});}
    if(typeof ICT_ESPACIOS!=='undefined')ICT_ESPACIOS.forEach(function(e){var n=e.nombre||e.n||e.name;if(n)L.push(E('esp',n,'Estado '+String(e.estado).toLowerCase()+' · catastro municipal 2026','#ict-espacios-publicos',(e.tipo||'')+' areas verdes espacio publico '+(e.uv||'')+' '+(e.sector||''),'',{e:e,tema:4}));});
    [].forEach.call(document.querySelectorAll('#documentos a.tr-card[href]'),function(a){var n=a.querySelector('.tr-name'),m=a.querySelector('.tr-meta');if(n)L.push(E('doc',n.textContent.trim(),m?m.textContent.trim():'Documento',a.getAttribute('href'),'documento descargar pdf informe'));});
    [].forEach.call(document.querySelectorAll('#faq .faq-item'),function(f){var q=f.querySelector('.faq-q span'),r=f.querySelector('.faq-a');if(q)L.push(E('faq',q.textContent.trim(),r?r.textContent.replace(/\s+/g,' ').trim().slice(0,140)+'…':'',abrirEn('faq',function(){var b=f.querySelector('.faq-q');if(!f.classList.contains('open'))b.click();b.scrollIntoView({block:'center'});b.focus();}),'',r?r.textContent:''));});
    [].forEach.call(document.querySelectorAll('#glosario .glosario-term'),function(g){var a=g.querySelector('.glosario-acronym'),h=g.querySelector('h3'),p=g.querySelector('p');if(h)L.push(E('gls',(a?a.textContent.trim()+': ':'')+h.textContent.trim(),p?p.textContent.trim():'',abrirEn('glosario',function(){g.scrollIntoView({block:'center'});g.setAttribute('tabindex','-1');g.focus();}),g.getAttribute('data-keys')||'',p?p.textContent:''));});
    [['Accesibilidad y lectura','Tamaño del texto, contraste, lectura fácil y lectura en voz alta',function(){if(typeof toggleA11y==='function')toggleA11y();},'letra grande contraste daltonismo voz'],['Recorrido guiado','Las herramientas del portal, paso a paso',function(){if(typeof startTour==='function')startTour();},'tour ayuda'],['Atajos de teclado','',function(){if(typeof openKbdCheat==='function')openKbdCheat();},'teclas ayuda'],['Asistente Contigo Rengo','Responde preguntas con los datos del portal',function(){if(window.toggleChatbot)toggleChatbot();},'chat preguntar ayuda']].forEach(function(x){L.push(E('her',x[0],x[1],x[2],x[3]));});
    IX=L;vocab();
    /* obras y conjuntos de datos llegan aparte */
    extra=Promise.all([window.Territorio?Promise.all([Territorio.traerObras(),Territorio.geo()]).then(function(r){return r[0];}):null,fetch('datasets.json').then(function(r){return r.ok?r.json():null;}).catch(function(){return null;}),fetch('inteligencia/historico/base.json').then(function(r){return r.ok?r.json():null;}).catch(function(){return null;})]).then(function(r){
      var est={preparacion:'En preparación',confirmar:'Por confirmar',terminada:'Terminada',marcha:'En marcha',recursos:'Con recursos asignados'},tm={'Educación':3,'Salud':1,'Planes y estudios':6};
      if(r[0])_O=r[0];if(r[0])r[0].obras.forEach(function(o){L.push(E('obra',o.n,(est[o.e]||'')+' · '+o.s+(o.m?' · costo informado '+(o.m>=1e6?'$'+miles(o.m/1e6,0)+' millones':'$'+miles(o.m,0)):''),abrirEn('que-se-esta-haciendo',function(){obra(o);}),o.t+' '+(o.k||[]).join(' ')+' '+(o.c||'')+' '+o.s+' inversion',o.d+' '+(o.x||''),{o:o,tema:tm[o.t]||4}));});
      if(r[1])(r[1].dataset||[]).forEach(function(d){L.push(E('doc',d.name,'Conjunto de datos descargable','#datos-abiertos',(d.keywords||[]).join(' ')+' datos base',d.description));});
      if(r[2]){r[2].series.forEach(function(x){var u=x.p[x.p.length-1];L.push(E('ind',x.n+(x.a&&x.a!=='municipal'?' ('+x.a.replace('educacion','educación')+')':'')+', por año','Serie histórica de las cuentas públicas, '+x.p[0][0]+' a '+u[0],'#historico-gestion/comparar/series/'+encodeURIComponent(x.c+(x.a?'|'+x.a:'')),'historico historia evolucion cuenta publica',x.x));});
        r[2].docs.forEach(function(d){if(d.t==='Copia de trabajo')return;L.push(E('doc',(/^Educación/.test(d.t)?'Cuenta pública de Educación ':d.t==='Resumen'?'Resumen de la cuenta pública ':'Cuenta pública ')+d.a,d.pg+' páginas'+(d.u?'':', sin enlace público'),'#historico-gestion/biblioteca/'+d.id,'documento gestion informe anual'));});}
      vocab();
    });
    return L;
  }
  function obra(o){var b=document.querySelector('#qh-etapas [data-e="'+o.e+'"],#qh-etapas [value="'+o.e+'"]');if(b)b.click();var q=$('qh-busca');if(!q)return;q.value=o.n;q.dispatchEvent(new Event('input',{bubbles:true}));q.scrollIntoView({block:'center'});}
  function vocab(){VOC={};IX.forEach(function(e){e.T.concat(e.K,e.X).forEach(function(w){VOC[w]=(VOC[w]||0)+(e.T.indexOf(w)>=0?3:1);});});}
  function dist(a,b,mx){var n=a.length,m=b.length;if(Math.abs(n-m)>mx)return 9;var p=[],q,i,j;for(j=0;j<=m;j++)p[j]=j;var pp=null;for(i=1;i<=n;i++){q=[i];for(j=1;j<=m;j++){q[j]=Math.min(p[j]+1,q[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));if(pp&&i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])q[j]=Math.min(q[j],pp[j-2]+1);}pp=p;p=q;}return p[m];}
  function corrige(w){
    if(VOC[w]||SINO[w]||w.length<4||/\d/.test(w))return w;var k,mejor=null,md=9,mx=w.length>=8?2:1;
    for(k in VOC)if(k.length>w.length&&k.indexOf(w)===0)return w;
    for(k in VOC){if(k.length<4||VOC[k]<2&&w.length<7)continue;var d=dist(w,k,mx);if(d<=mx&&(d<md||d===md&&VOC[k]>VOC[mejor])){md=d;mejor=k;}}
    return mejor||w;
  }
  /* territorio nombrado en la consulta: la coincidencia más larga manda; admite una letra cambiada */
  function territorios(q){
    var T=window.TERRITORIOS,res=[],lar=0,x=' '+q+' ';if(!T)return {l:[],q:q};var fr='';
    T.loc.concat(T.uv).forEach(function(t){if(t.n==='Rengo')return;[t.n].concat(t.alt||[],/\(/.test(t.n)?[t.n.split(' (')[0]]:[],/ - /.test(t.n)?t.n.split(' - '):[]).map(norm).forEach(function(n){if(n.length>3&&x.indexOf(' '+n+' ')>=0){if(n.length>lar){lar=n.length;res=[];fr=n;}if(n.length===lar&&res.indexOf(t)<0)res.push(t);}});});
    if(!res.length)q.split(' ').forEach(function(w){if(w.length<5||res.length||VOC&&VOC[raiz(w)]>3)return;T.loc.concat(T.uv).forEach(function(t){var n=norm(t.n);if(n.indexOf(' ')<0&&n.length>4&&dist(w,n,1)<=1&&t.n!=='Rengo'){res.push(t);fr=w;}});});
    var m=q.match(/\b(?:uv|unidad vecinal) ?(?:n )?([ur])? ?(\d{1,2})\b/);if(m&&!res.length){T.uv.forEach(function(t){var c=norm(t.c).replace(/^uv /,'').replace(' ','');if(c.replace(/\D/g,'').replace(/^0/,'')===String(+m[2])&&(!m[1]||c.indexOf(m[1])>=0||t.id.indexOf('uv-'+m[1])===0))res.push(t);});fr=m[0];}
    return {l:res,q:fr?(' '+q+' ').replace(' '+fr+' ',' ').trim():q,fr:fr};
  }
  function analiza(txt){
    indice();var q=norm(txt),r={txt:txt,q:q,terr:[],tok:[],corr:[],pista:false};
    var m=q.match(/^(?:accion|n|numero)? ?(?:n |numero )?(\d{1,3})$/);if(m&&+m[1]>=1&&+m[1]<=225)r.accion=+m[1];
    else if((m=q.match(/\baccion (?:n |numero )?(\d{1,3})\b/))&&+m[1]>=1&&+m[1]<=225)r.accion=+m[1];
    var t=territorios(q);r.terr=t.l;r.fr=t.fr;
    frases(t.q).split(' ').forEach(function(w){if(!w||VACIAS[w])return;var z=raiz(w);if(PISTA[z]){r.pista=true;r.pal=z;return;}if(w.length<2)return;var c=corrige(z);if(c!==z)r.corr.push([w,c]);r.tok.push(c);});
    r.calle=/\b(av|avda|avenida|calle|pasaje|psje|camino)\b/.test(q)&&!!r.tok.length;
    return r;
  }
  function pts(e,w,ult){
    if(e.T.indexOf(w)>=0)return 10;if(e.K.indexOf(w)>=0)return 5;
    if(w.length>=4||ult&&w.length>=2){if(e.T.some(function(x){return x.indexOf(w)===0;}))return 8;if(w.length>=4&&e.K.some(function(x){return x.indexOf(w)===0;}))return 4;}
    if(e.X.indexOf(w)>=0)return 2;
    var s=SINO[w];if(s){if(s.some(function(x){return e.T.indexOf(x)>=0;}))return 3;if(s.some(function(x){return e.K.indexOf(x)>=0;}))return 1.5;}
    return 0;
  }
  function puntua(e,r){if(!r.tok.length)return 0;var t=0,n=0,ex=0,N=r.tok.filter(function(w){return !FLOJA[w];}),B=N.length?N:r.tok;
    B.forEach(function(w,i){var p=pts(e,w,i===B.length-1);if(p)n++;t+=p;});if(!n)return 0;
    if(N.length)r.tok.forEach(function(w){if(FLOJA[w]&&pts(e,w))ex+=1;});var s=t/B.length+ex+(e.b||0);if(n<B.length)return -n*s;
    if(r.tok.length&&e.nt.indexOf(r.lim)>=0)s+=6;if(e.nt===r.lim)s+=10;if(e.c==='sec'&&e.menu)s+=1;return s;}
  function enTerr(ts){
    /* conjuntos con respaldo: acciones que lo nombran, obras dentro del límite o de la localidad, espacios dentro o a 2 km */
    var S={acc:{},obra:[],esp:[]};if(!window.Territorio)return S;
    ts.forEach(function(t){(Territorio.acciones(t)||[]).forEach(function(p){S.acc[p[0]]=1;});S.obra=S.obra.concat(Territorio.obras(t)||[]);S.esp=S.esp.concat(Territorio.espacios(t)||[]);});return S;
  }
  function pertenece(e,S,ts){return e.c==='acc'?!!S.acc[e.n]:e.c==='obra'?S.obra.indexOf(e.o)>=0:e.c==='esp'?S.esp.indexOf(e.e)>=0:e.c==='terr'?ts.some(function(t){return t.id===e.id;}):false;}
  /* resultado: {r, grupos:[{k,tit,items,nota}], total} */
  function buscar(txt,f){
    f=f||{};var L=indice(),r=analiza(txt),G=[],ts=r.terr.slice();r.lim=norm(txt).split(' ').filter(function(w){return !VACIAS[w];}).join(' ');
    if(f.terr&&window.Territorio){var ft=Territorio.porId(f.terr);if(ft)ts=[ft];}
    if(!r.tok.length&&!ts.length&&!r.accion&&r.pista)r.tok=[r.pal];
    if(!r.tok.length&&!ts.length&&!r.accion&&r.q)r.tok=r.q.split(' ').map(raiz).filter(function(w){return w.length>1;});
    function filtra(l){return l.filter(function(x){return (!f.tema||x.e.tema===+f.tema)&&(!f.cat||x.e.c===f.cat);});}
    function agrupa(l,pre,k,nota,orden){var by={};filtra(l).forEach(function(x){(by[x.e.c]=by[x.e.c]||[]).push(x);});
      var ks=CAT.map(function(c){return c[0];}).filter(function(c){return by[c];});
      if(orden)ks.sort(function(a,b){return (orden.indexOf(a)<0?99:orden.indexOf(a))-(orden.indexOf(b)<0?99:orden.indexOf(b));});
      else ks.sort(function(a,b){function q(c){var m=Math.max.apply(null,by[c].map(function(x){return x.p;}));return m>=16?0:m>=8?1:m>=4?2:3;}return q(a)-q(b);});
      ks.forEach(function(c){G.push({k:k+c,c:c,tit:pre?NOM[c]+pre:NOM[c],items:by[c].sort(function(a,b){return b.p-a.p;}),nota:nota});nota='';});}
    var todo=r.tok.length?L.map(function(e){return {e:e,p:puntua(e,r)};}):[];
    var pleno=todo.filter(function(x){return x.p>0&&(r.pista?(x.e.c!=='faq'):true);});
    if(r.accion){var a=L.filter(function(e){return e.c==='acc'&&e.n===r.accion;})[0];if(a)G.push({k:'uno',c:'acc',tit:'Coincidencia exacta',items:[{e:a,p:99}]});if(!r.tok.length||/^\d+$/.test(r.tok.join('')))pleno=pleno.filter(function(x){return x.e!==a&&x.p>8;});}
    if(ts.length){
      var S=enTerr(ts),nom=ts[0].n.split(' (')[0],fic=L.filter(function(e){return e.c==='terr'&&ts.some(function(t){return t.id===e.id;});}).map(function(e){return {e:e,p:50};});
      if(r.tok.length){
        var en=pleno.filter(function(x){return x.e.c!=='terr'&&x.p>=3&&pertenece(x.e,S,ts);}),fu=pleno.filter(function(x){return !pertenece(x.e,S,ts)&&x.e.c!=='terr';});
        r.cruce=en.length;agrupa(en,' de este tema en '+nom,'en-');agrupa(fic,'','fic-');
        agrupa(fu,', en toda la comuna','fu-','Estos resultados tratan el tema, pero no nombran '+nom+'.');
        agrupa(L.filter(function(e){return e.c!=='terr'&&pertenece(e,S,ts)&&!en.some(function(x){return x.e===e;});}).map(function(e){return {e:e,p:1};}),' de otros temas en '+nom,'ot-');
      }else{
        var ord=r.pista?['acc','obra','terr','esp']:['terr','acc','obra','esp'];
        agrupa(fic.concat(L.filter(function(e){return e.c!=='terr'&&pertenece(e,S,ts);}).map(function(e){return {e:e,p:5};})),'','te-','',ord);
        var otros=L.filter(function(e){return e.c==='terr'&&!ts.some(function(t){return t.id===e.id;})&&(' '+e.nt+' '+norm(e.s)+' ').indexOf(' '+r.fr+' ')>=0;}).map(function(e){return {e:e,p:4};});agrupa(otros,' con nombre parecido','pa-');
      }
      r.S=S;r.ts=ts;
    }else{
      agrupa(pleno,'','',r.pista?'':'' ,r.pista?['acc','obra','esp','ind','plan','sec','doc']:null);
      if(r.tok.length>1&&pleno.length<4){var par=todo.filter(function(x){return x.p<-3;}).map(function(x){return {e:x.e,p:-x.p};}).sort(function(a,b){return b.p-a.p;}).slice(0,12);r.parcial=par.length;agrupa(par,' con parte de la búsqueda','pr-');}
    }
    if(r.calle)G.splice(Math.min(G.length,r.accion?1:G.length?1:0),0,{k:'calle',c:'her',tit:'Buscar como dirección',items:[{p:1,e:E('her','Ver «'+txt.trim()+'» en el mapa','Consulta la zona del plan regulador y lo que hay cerca',abrirEn('consulta-direccion',function(){var i=document.querySelector('#consulta-direccion input[type="search"],#consulta-direccion input[type="text"],#consulta-direccion input');if(i){i.value=txt.trim();i.dispatchEvent(new Event('input',{bubbles:true}));i.focus();}}))}]});
    var tot=0;G.forEach(function(g){tot+=g.items.length;});
    return {r:r,grupos:G,total:tot};
  }

  /* ── por qué aparece cada resultado: solo se dice lo que está escrito en el dato, con su fragmento ── */
  var CL={exa:'Coincidencia exacta',tt:'Coincidencia temática y territorial',te:'Coincidencia territorial',tm:'Coincidencia temática',co:'Resultado complementario',tx:'Texto relacionado'};
  function campos(e){
    if(e.a)return [['El título',e.a.titulo],['La descripción',e.a.desc],['El diagnóstico',e.a.diag],['El objetivo',e.a.oeNom],['El área',e.a.area],['El indicador',e.a.ind],['Entre los responsables figura',e.a.dirs.join(', ')],['El financiamiento',e.a.fin]];
    if(e.o)return [['El nombre',e.t],['La descripción',(e.o.d||'')+'. '+(e.o.x||'')],['El tipo de obra',e.o.t],['El registro','Inversión informada por '+(_O&&e.o.f[0]?_O.fuentes[e.o.f[0][0]][0]:'la fuente')],['Los lugares que registra',[e.o.s].concat(e.o.k||[]).join(', ')]];
    return [['El título',e.t],['El resumen',e.s],[e.c==='sec'?'Los subtítulos':e.c==='terr'?'Los sectores que incluye':'El texto',e.txt],['Las palabras clave del buscador',e.cl]];
  }
  function halla(t,w,exacto){if(!t)return null;var fr={areaverd:/[aá]reas? verdes?/i,adultomayor:/(adult[oa]s?|personas?) mayor(es)?|tercera edad/i,tarjetavecino:/tarjeta vecino/i}[w],m;
    if(fr){m=fr.exec(t);return m?[m.index,m[0].length]:null;}var R=/[0-9A-Za-zÀ-ÿ]+/g;while((m=R.exec(t))){var z=raiz(norm(m[0]));if(z===w||!exacto&&w.length>=4&&z.indexOf(w)===0)return [m.index,m[0].length];}return null;}
  function trozo(t,h){var a=Math.max(0,h[0]-55),b=Math.min(t.length,h[0]+h[1]+70);if(a>0){var i=t.indexOf(' ',a);a=i>=0&&i<h[0]?i+1:a;}if(b<t.length){var j=t.lastIndexOf(' ',b);b=j>h[0]+h[1]?j:b;}
    return (a>0?'…':'')+esc(t.slice(a,h[0]))+'<mark>'+esc(t.slice(h[0],h[0]+h[1]))+'</mark>'+esc(t.slice(h[0]+h[1],b))+(b<t.length?'…':'');}
  function nombres(t){var uv=t.id.indexOf('uv-')===0,l=[t.n].concat(t.alt||[]);if(uv)l=l.concat(t.l.map(function(i){return Territorio.porId(i).n;}),t.s.filter(function(x){return /^(villa|pob|población)/i.test(x);}));return l.filter(function(n){return norm(n).length>4;});}
  function porque(e,r){
    var o=[],C=campos(e);
    if(r.accion&&e.c==='acc'&&e.n===r.accion)o.push(['Es la acción número '+e.n+' de la matriz.']);
    r.tok.filter(function(w){return !FLOJA[w]||r.tok.length===1;}).forEach(function(w){var h,k,x;
      for(k=0;k<C.length;k++)if((h=halla(C[k][1],w))){o.push([C[k][0]+(k===C.length-1&&!e.a&&!e.o?' incluyen':/figura$/.test(C[k][0])?'':/^Los/.test(C[k][0])?' incluyen':' dice')+' «'+C[k][1].substr(h[0],h[1])+'».',C[k][0]==='Las palabras clave del buscador'?'':trozo(C[k][1],h)]);return;}
      var S=SINO[w]||[];for(k=0;k<C.length-(e.a||e.o?0:1);k++)for(x=0;x<S.length;x++)if((h=halla(C[k][1],S[x],true))){o.push([C[k][0]+' dice «'+C[k][1].substr(h[0],h[1])+'», un término cercano a «'+palabra(w)+'».',trozo(C[k][1],h)]);return;}});
    if(r.ts&&r.S)r.ts.slice(0,2).forEach(function(t){if(!pertenece(e,r.S,[t]))return;var n=t.n.split(' (')[0],uv=t.id.indexOf('uv-')===0;
      if(e.c==='terr')o.push(['Es el territorio que buscas: '+(uv?'unidad vecinal':'localidad')+' '+n+'.']);
      else if(e.c==='esp')o.push([uv?'Está dentro del límite referencial de '+n+'.':'Está a 2 kilómetros o menos del centro de '+n+'.']);
      else if(e.c==='obra')o.push([uv?'Tiene un punto en el mapa dentro del límite referencial de '+n+'.':'La fuente registra esta iniciativa en '+n+'.']);
      else if(e.c==='acc'){var h=null,f='',N=nombres(t);C.some(function(c){return N.some(function(q){var i=(' '+c[1]).search(new RegExp('(^|[^A-Za-zÀ-ÿ])'+q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'(?![A-Za-zÀ-ÿ])','i'));if(i<0)return false;h=[c[1].toLowerCase().indexOf(q.toLowerCase(),Math.max(0,i-1)),q.length];f=c[1];return h[0]>=0;});});o.push(['El texto de la acción nombra '+(h?'«'+f.substr(h[0],h[1])+'»':n)+(h&&norm(f.substr(h[0],h[1])).indexOf(norm(n))<0?', que está en '+n:'')+'.',h?trozo(f,h):'']);}});
    if(!o.length&&r.fr&&(' '+e.nt+' '+norm(e.s)+' ').indexOf(' '+r.fr+' ')>=0)o.push(['Su nombre o descripción contiene «'+(r.ts&&r.ts[0]?r.ts[0].n.split(' (')[0]:r.fr)+'». Es otro territorio.']);
    var ya={};return o.filter(function(x){return ya[x[0]+x[1]]?false:(ya[x[0]+x[1]]=1);});
  }
  function clase(x,r,g){var e=x.e;if(r.accion&&e.c==='acc'&&e.n===r.accion)return 'exa';if(g.k.indexOf('pr-')===0)return 'co';if(g.k.indexOf('pa-')===0)return 'tx';
    if(r.ts){var en=pertenece(e,r.S,r.ts);if(e.c==='terr'&&en)return r.tok.length?'te':'exa';if(g.k.indexOf('en-')===0)return 'tt';if(en)return 'te';return 'co';}
    if(e.nt===r.lim)return 'exa';if(e.c==='her')return 'co';
    return r.tok.some(function(w){return e.T.indexOf(w)>=0||e.K.indexOf(w)>=0||w.length>3&&e.T.concat(e.K).some(function(z){return z.indexOf(w)===0;});})?'tm':'tx';}
  var ICO={terr:'pin',acc:'target',obra:'briefcase',ind:'chart',sec:'book',plan:'flag',esp:'tree',doc:'doc',faq:'info',gls:'book',her:'compass'};ICO.her='gear';
  function ico(n){return '<svg class="ico" aria-hidden="true" viewBox="0 0 24 24"><use href="#ico-'+n+'"></use></svg>';}
  /* acciones rápidas: solo las que existen para ese dato */
  function favId(e){return e.c==='acc'?'accion/'+e.n:e.c==='sec'?e.ir.slice(1):'';}
  function esFav(e){if(e.c==='terr'&&window.Intel)return Intel.tiene('territorios',e.id);var i=favId(e);return !!i&&window.getFavs&&getFavs().some(function(f){return f.id===i;});}
  function botones(e){var b=[],h=typeof e.ir==='string'?e.ir:'';
    if(e.c==='terr'){b.push(['#ficha-territorio/'+e.id,'Abrir ficha','doc',1],['#mapa/'+e.id,'Abrir mapa','map'],['#construye-informe/ficha/'+e.id,'Crear su informe','download']);}
    else if(e.c==='doc'&&h[0]!=='#'){b.push([h,'Abrir documento','doc',1,1],[h,'Descargar','download',0,2]);}
    else b.push(['',e.c==='acc'?'Abrir ficha':e.c==='esp'?'Ver el catastro':'Abrir',ICO[e.c],1]);
    if(e.c==='acc')b.push(['#trazabilidad','Consultar fuente','books']);
    if(e.c==='ind')b.push(['#calidad-datos','Consultar fuente','books']);
    if(e.o&&e.o.f&&e.o.f[0]&&window.Territorio&&_O&&_O.fuentes[e.o.f[0][0]])b.push([_O.fuentes[e.o.f[0][0]][3],'Consultar fuente','books',0,1]);
    return b;}
  var _O=null;
  function detalle(e,r,cl){var j=porque(e,r),b=botones(e),f=favId(e)||e.c==='terr',on=f&&esFav(e);
    return '<p class="bq-ti">'+ico(ICO[e.c])+NOM[e.c]+'</p><h3>'+esc(e.t)+'</h3>'+(e.s?'<p>'+esc(e.s)+'</p>':'')+(e.a&&e.a.desc?'<p>'+esc(e.a.desc.length>260?e.a.desc.slice(0,e.a.desc.lastIndexOf(' ',260))+'…':e.a.desc)+'</p>':e.o&&e.o.d?'<p>'+esc(e.o.d)+'.</p>':'')
      +'<div class="bq-bt">'+b.map(function(x){return '<a'+(x[3]?' class="bq-p1"':'')+' href="'+esc(x[0]||'#')+'"'+(x[0]?x[4]?' target="_blank" rel="noopener"'+(x[4]===2?' download':''):' data-ve':' data-abre')+'>'+ico(x[2])+x[1]+'</a>';}).join('')+(f?'<button type="button" data-fav aria-pressed="'+!!on+'">'+ico(on?'star-fill':'star')+(on?'Guardado':'Guardar')+'</button>':'')+'</div>'
      +'<h4>¿Por qué aparece este resultado?</h4><p class="bq-cl">'+CL[cl]+'</p>'+(j.length?'<ul>'+j.map(function(x){return '<li>'+esc(x[0])+(x[1]?'<q>'+x[1]+'</q>':'')+'</li>';}).join('')+'</ul>':'<p>'+(cl==='co'?'Es una herramienta o un resultado cercano a tu búsqueda.':'Coincide con parte de tu búsqueda.')+'</p>');}
  function previa(){var v=$('cmdPrev');if(!v)return;var x=LIS[cmdIdx];if(!x||!x.c||!x._cl){v.innerHTML='';v.hidden=true;return;}v.hidden=false;if(v._x===x&&v.innerHTML&&v._r===_R)return;v._x=x;v._r=_R;v.innerHTML=detalle(x,_R,x._cl);v.scrollTop=0;}
  var _R=null,comp=false;

  /* ── interfaz ── */
  var F={terr:'',tema:'',cat:''},ab={},turno=0,REC='pladeco.busquedas';
  function recientes(){try{var v=JSON.parse(localStorage.getItem(REC));return v&&v.on?v:{on:false,l:[]};}catch(e){return {on:false,l:[]};}}
  function guardaRec(v){try{v.on?localStorage.setItem(REC,JSON.stringify(v)):localStorage.removeItem(REC);}catch(e){}}
  function anota(q){var v=recientes();q=q.trim();if(!v.on||q.length<3)return;v.l=[q].concat(v.l.filter(function(x){return norm(x)!==norm(q);})).slice(0,6);guardaRec(v);}
  function marca(t,r){var R=r.tok.concat(r.fr?r.fr.split(' ').map(raiz):[]),S={};r.tok.forEach(function(w){(SINO[w]||[]).forEach(function(x){S[x]=1;});});if(!R.length)return esc(t);
    return String(t).split(/([0-9A-Za-zÀ-ÿ]+)/).map(function(w,i){if(i%2===0)return esc(w);var z=raiz(norm(w));var ok=z.length>2&&(R.some(function(k){return z===k||k.length>=4&&z.indexOf(k)===0||k==='areaverd'&&(z==='area'||z==='verd');})||S[z]);return ok?'<mark>'+esc(w)+'</mark>':esc(w);}).join('');}
  var LIS=[];
  function item(x,r,g){x.e._cl=clase(x,r,g);LIS.push(x.e);var i=LIS.length-1,h=typeof x.e.ir==='string'?x.e.ir:'';var doc=h&&h[0]!=='#';
    return '<a class="cmd-item bq-i" id="bq-'+i+'" data-i="'+i+'" href="'+esc(h||'#')+'"'+(doc?' target="_blank" rel="noopener"':'')+'>'+ico(ICO[x.e.c])+'<span class="bq-c"><span class="bq-t">'+marca(x.e.t,r)+'</span>'+(x.e.s?'<span class="bq-s">'+marca(x.e.s,r)+'</span>':'')+'</span></a><button type="button" class="bq-pq" data-pq="'+i+'" aria-expanded="false" aria-label="Detalle de '+esc(x.e.t)+'">'+ico('chev-d')+'</button><div class="bq-det" id="bqd-'+i+'" hidden></div>';}
  function chips(tot,cu){var c=$('cmdCats');if(!c)return;c.innerHTML=tot==null?'':'<button type="button" data-cat="" aria-pressed="'+(!F.cat)+'">Todo <b>'+tot+'</b></button>'+CAT.filter(function(k){return cu[k[0]];}).map(function(k){return '<button type="button" data-cat="'+k[0]+'" aria-pressed="'+(F.cat===k[0])+'">'+k[1]+' <b>'+cu[k[0]]+'</b></button>';}).join('');}
  var EJ=['Rosario','Ciclovías','Seguridad en Rosario','Áreas verdes','Alumbrado público','¿Cuántas personas viven en Rengo?','Acción 91'];
  function vacio(){var v=recientes(),h='';
    if(v.on&&v.l.length)h+='<div class="cmd-group"><div class="cmd-group-label">Tus búsquedas recientes <button type="button" class="bq-lk" data-borra>Borrar</button></div>'+v.l.map(function(q){return '<button type="button" class="bq-ej" data-q="'+esc(q)+'">'+esc(q)+'</button>';}).join('')+'</div>';
    h+='<div class="cmd-group"><div class="cmd-group-label">Prueba con</div>'+EJ.map(function(q){return '<button type="button" class="bq-ej" data-q="'+esc(q)+'">'+esc(q)+'</button>';}).join('')+'</div>';
    if(window.MENU)h+='<div class="cmd-group"><div class="cmd-group-label">O entra por categoría</div>'+MENU.map(function(c){return '<button type="button" class="bq-ej" data-menu="'+c.g[0][1][0][0]+'">'+esc(c.n)+'</button>';}).join('')+'</div>';
    return h;}
  function sugiere(q){var n=norm(q);if(n.length<2)return [];var v={},o=[];IX.forEach(function(e){if(e.c==='faq'||e.c==='her')return;var p=(' '+e.nt).indexOf(' '+n);if(p<0||e.nt===n||e.t.length>60||v[e.nt])return;v[e.nt]=1;o.push({t:e.t.split(' (')[0],p:p+(e.c==='terr'?0:e.c==='sec'?5:20)+e.t.length/50});});return o.sort(function(a,b){return a.p-b.p;}).slice(0,4).map(function(x){return x.t;});}
  function pinta(){
    var res=$('cmdResults'),ctx=$('cmdContext'),inp=$('cmdInput');if(!res)return;var q=(inp?inp.value:'').trim(),yo=++turno;LIS=[];indice();filtros();
    var filtroSolo=!q&&(F.terr||F.tema);
    if(q.length<2&&!filtroSolo){chips(null);ctx.textContent='';res.innerHTML=vacio();$('cmdSug').innerHTML='';fin();return;}
    var B=buscar(filtroSolo&&F.tema&&!F.terr?'eje '+F.tema:q,{terr:F.terr,tema:F.tema}),cu={};B.grupos.forEach(function(g){cu[g.c]=(cu[g.c]||0)+g.items.length;});if(F.cat&&!cu[F.cat])F.cat='';
    chips(B.total,cu);var gs=F.cat?B.grupos.filter(function(g){return g.c===F.cat;}):B.grupos,h='';
    var r=B.r,q1=esc(q||'los filtros elegidos'),c;_R=r;
    if(r.ts&&r.tok.length&&r.cruce){var cc={},np={acc:['acción','acciones'],obra:['obra o estudio','obras y estudios'],esp:['espacio público','espacios públicos']},nl=[];B.grupos.forEach(function(g){if(g.k.indexOf('en-')===0)cc[g.c]=g.items.length;});Object.keys(cc).forEach(function(k){nl.push(cc[k]+' '+(np[k]||['resultado','resultados'])[cc[k]===1?0:1]);});
      c='<strong>'+nl.join(nl.length>2?', ':' y ')+'</strong> '+(r.cruce===1?'relacionado':'relacionados').replace(/o(s?)$/,nl.length===1&&cc.acc?'a$1':'o$1')+' con «'+esc(r.tok.map(palabra).join(' '))+'» en '+esc(r.ts[0].n.split(' (')[0]);}
    else c='<strong>'+B.total+'</strong> '+(B.total===1?'resultado':'resultados')+' para «'+q1+'»';
    if(r.corr.length)c+='. Se buscó «'+esc(r.corr.map(function(x){return palabra(x[1]);}).join(' '))+'» en vez de «'+esc(r.corr.map(function(x){return x[0];}).join(' '))+'»';
    if(r.ts&&r.tok.length&&!r.cruce)c+='. Ninguna iniciativa de este tema nombra '+esc(r.ts[0].n.split(' (')[0])+' en los datos del portal';
    ctx.innerHTML=c+'.';
    var sg=sugiere(q);$('cmdSug').innerHTML=sg.length?'<span>Quizás buscas</span>'+sg.map(function(s){return '<button type="button" data-q="'+esc(s)+'">'+esc(s)+'</button>';}).join(''):'';
    /* con territorio y tema, primero lo que cumple ambas cosas; el resto queda plegado bajo su conteo */
    var par=!F.cat&&r.ts&&r.tok.length&&r.cruce,nEn=0,corte=false;if(par)gs.forEach(function(g){if(g.k.indexOf('en-')===0)nEn+=g.items.length;});var nCo=B.total-nEn;
    gs.forEach(function(g){if(par&&g.k.indexOf('en-')!==0){if(!corte){corte=true;h+='<div class="bq-mas"><p>También encontramos '+nCo+' '+(nCo===1?'resultado complementario':'resultados complementarios')+'.</p><button type="button" class="bq-lk" data-comp aria-expanded="'+comp+'">'+(comp?'Ocultar':'Mostrar')+'</button></div>';}if(!comp)return;}var max=ab[g.k]||F.cat?60:(gs.length>3?4:8),l=g.items.slice(0,max);h+='<div class="cmd-group" role="group" aria-label="'+esc(g.tit)+'"><div class="cmd-group-label">'+esc(g.tit)+' <span>'+g.items.length+'</span></div>'+(g.nota?'<p class="bq-n">'+esc(g.nota)+'</p>':'')+l.map(function(x){return item(x,r,g);}).join('')+(g.items.length>max?'<button type="button" class="bq-lk" data-mas="'+esc(g.k)+'">Ver '+(g.items.length-max>52?'más':'los '+(g.items.length-max)+' restantes')+'</button>':'')+'</div>';});
    if(!B.total)h='<div class="bq-0"><p><strong>No hay resultados para «'+esc(q)+'».</strong></p><p>Prueba con una sola palabra, con el nombre de tu localidad o con el número de una acción.'+(F.terr||F.tema?' También puedes quitar los filtros.':'')+'</p></div>'+vacio();
    res.innerHTML='<div id="bqResp"></div>'+h+(q.length>2?'<div class="cmd-group bq-tx" id="bqTexto"><button type="button" class="bq-lk" data-texto>Buscar «'+esc(q)+'» también en el texto de todas las secciones</button> <a class="bq-lk" data-cierra href="#historico-gestion/buscar/'+encodeURIComponent(q)+'">Buscar «'+esc(q)+'» en las cuentas públicas, 2010 a 2025</a></div>':'');
    fin();
    if(q.length>3&&window.Respuestas)Respuestas(q,true).then(function(a){if(yo!==turno||!a)return;var b=$('bqResp');if(b)b.innerHTML='<div class="bq-r"><p class="bq-rc">'+esc(a.corto)+'</p>'+(a.fuente?'<p class="bq-n">Fuente: '+esc(a.fuente)+(a.fecha?'. '+esc(a.fecha):'')+'</p>':'')+(a.ir?'<a href="'+esc(a.ir[0])+'" class="bq-lk" data-cierra>'+esc(a.ir[1])+'</a>':'')+'</div>';});
    if(extra&&!extra.ok)extra.then(function(){extra.ok=1;if($('cmdPalette').classList.contains('open')&&yo===turno)pinta();});
  }
  function palabra(z){var F={areaverd:'áreas verdes',adultomayor:'adultos mayores',tarjetavecino:'tarjeta vecino'}[z];if(F)return F;var t='';IX.some(function(e){return (e.t+' '+e.s).split(/[^0-9A-Za-zÀ-ÿ]+/).some(function(w){if(raiz(norm(w))===z){t=w.toLowerCase();return true;}});});return t||z;}
  function fin(){var l=document.querySelectorAll('#cmdResults .cmd-item');cmdIdx=l.length?0:-1;activo();}
  function activo(){var l=document.querySelectorAll('#cmdResults .cmd-item'),_=0;[].forEach.call(l,function(x,k){x.classList.toggle('active',k===cmdIdx);});previa();}
  var puesto=false;
  function filtros(){var c=$('cmdFil');if(!c)return;if(!puesto){puesto=true;var T=window.TERRITORIOS;
      c.innerHTML='<label>Territorio <select data-f="terr"><option value="">Toda la comuna</option>'+(T?'<optgroup label="Localidades">'+T.loc.map(function(t){return '<option value="'+t.id+'">'+esc(t.n)+'</option>';}).join('')+'</optgroup><optgroup label="Unidades vecinales">'+T.uv.map(function(t){return '<option value="'+t.id+'">'+esc(t.n)+' ('+esc(t.c)+')</option>';}).join('')+'</optgroup>':'')+'</select></label><label>Tema <select data-f="tema"><option value="">Todos</option>'+[1,2,3,4,5,6].map(function(i){return '<option value="'+i+'">'+esc(window.Avances?Avances.ejeCorto(i):'Eje '+i)+'</option>';}).join('')+'</select></label>';
      c.addEventListener('change',function(e){F[e.target.getAttribute('data-f')]=e.target.value;F.cat='';pinta();});
      $('bqRec').checked=recientes().on;$('bqRec').addEventListener('change',function(){guardaRec({on:this.checked,l:[]});if(!$('cmdInput').value)pinta();});}
    [].forEach.call(c.querySelectorAll('select'),function(s){s.value=F[s.getAttribute('data-f')];});}
  /* en window y en captura: el enrutador atiende los enlaces «#» en document y detenía el clic antes de que el buscador se cerrara */
  window.addEventListener('click',function(e){
    var p=$('cmdPalette'),t=e.target.closest&&e.target.closest('button,a');if(!p||!t||!p.contains(t))return;var i=$('cmdInput'),v;
    if(t.classList.contains('bq-i')){var x=LIS[+t.getAttribute('data-i')];anota(i.value);if(typeof x.ir==='function'){e.preventDefault();e.stopPropagation();closeCmdPalette();x.ir();}else if(x.ir[0]==='#'){e.preventDefault();e.stopPropagation();var h=x.ir;closeCmdPalette();if(location.hash===h&&window.PV)PV.go(h.slice(1).split('/')[0]);location.hash=h;}return;}
    if(t.hasAttribute('data-abre')||t.hasAttribute('data-ve')||t.hasAttribute('data-fav')){var ca=t.closest('.bq-det'),ex=ca?LIS[+ca.id.slice(4)]:LIS[cmdIdx];
      if(t.hasAttribute('data-abre')){e.preventDefault();e.stopPropagation();document.getElementById('bq-'+LIS.indexOf(ex)).click();return;}
      if(t.hasAttribute('data-ve')){e.preventDefault();e.stopPropagation();anota(i.value);var hv=t.getAttribute('href');closeCmdPalette();location.hash=hv;return;}
      if(ex.c==='terr')Intel.alternar('territorios',{id:ex.id,t:ex.t});else toggleFav(favId(ex),ex.c==='acc'?'Acción '+ex.n+'. '+ex.t:ex.t);var on=esFav(ex);t.setAttribute('aria-pressed',on);t.innerHTML=ico(on?'star-fill':'star')+(on?'Guardado':'Guardar');return;}
    if((v=t.getAttribute('data-pq'))!==null){var de=$('bqd-'+v),ab2=de.hidden;de.hidden=!ab2;t.setAttribute('aria-expanded',ab2);if(ab2&&!de.innerHTML)de.innerHTML=detalle(LIS[+v],_R,LIS[+v]._cl);return;}
    if(t.hasAttribute('data-comp')){comp=!comp;pinta();var bc=document.querySelector('#cmdResults [data-comp]');if(bc)bc.focus();return;}
    if((v=t.getAttribute('data-q'))!==null){i.value=v;cmdQuery=v;F.cat='';ab={};comp=false;pinta();i.focus();}
    else if((v=t.getAttribute('data-cat'))!==null){F.cat=v;pinta();}
    else if((v=t.getAttribute('data-mas'))!==null){ab[v]=1;var n=document.querySelectorAll('#cmdResults .cmd-item').length;pinta();}
    else if((v=t.getAttribute('data-menu'))!==null){closeCmdPalette();location.hash='#'+v;}
    else if(t.hasAttribute('data-borra')){guardaRec({on:true,l:[]});pinta();}
    else if(t.hasAttribute('data-cierra'))closeCmdPalette();
    else if(t.hasAttribute('data-texto'))texto(i.value);
  },true);
  /* la vista previa sigue al puntero y al foco */
  function sobre(e){var a=e.target.closest&&e.target.closest('#cmdResults .cmd-item');if(!a)return;var k=[].indexOf.call(document.querySelectorAll('#cmdResults .cmd-item'),a);if(k!==cmdIdx){cmdIdx=k;activo();}}
  document.addEventListener('mouseover',sobre);document.addEventListener('focusin',sobre);
  function mueve(){activo();var l=document.querySelectorAll('#cmdResults .cmd-item')[cmdIdx];if(l)l.focus({preventScroll:true});}
  /* búsqueda en el texto completo: solo si se pide, porque obliga a dibujar las secciones que aún no se abren */
  function texto(q){var b=$('bqTexto'),yo=turno;b.innerHTML='<div class="cmd-group-label" role="status">Leyendo las secciones…</div>';
    (function mira(){if(yo!==turno)return;if(!_cmdTextoListo()){_cmdPrepararTexto();setTimeout(mira,250);return;}
      var l=searchPortal(q.trim());b.innerHTML='<div class="cmd-group-label">En el texto de las secciones <span>'+(searchPortal.total||0)+'</span></div>'+(l.length?l.map(function(s){LIS.push({ir:'#'+s.id});var i=LIS.length-1;return '<a class="cmd-item bq-i" id="bq-'+i+'" data-i="'+i+'" href="#'+s.id+'"><span class="bq-t">'+esc(s.title)+'</span><span class="bq-s">'+esc(s.snippet).replace(/&lt;(\/?)mark&gt;/g,'<$1mark>')+'</span></a>';}).join(''):'<p class="bq-n">Ninguna sección contiene esa frase exacta.</p>');})();}
  window.Buscador={abrir:function(t){openCmdPalette();F={terr:'',tema:'',cat:''};ab={};var i=$('cmdInput');if(t){i.value=t;cmdQuery=t;}pinta();},pinta:pinta,activo:mueve,porque:porque,clase:clase,buscar:buscar,analiza:analiza,listo:function(){indice();return extra;},limpiar:function(){F={terr:'',tema:'',cat:''};ab={};comp=false;},enTerr:enTerr};
})();
