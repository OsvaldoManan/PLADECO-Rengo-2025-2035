/* nucleo/portada.js · «Rengo en una mirada» y «Descubre tu territorio». Los valores salen de los datos del portal; el mapa y
   sus datos se piden recién cuando la sección se acerca a la pantalla. */
(function(){
'use strict';
var $=function(i){return document.getElementById(i);},n=function(v,d){return Number(v).toLocaleString('es-CL',{maximumFractionDigits:d||0});};
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();}
function pide(u){return fetch(u).then(function(r){if(!r.ok)throw r.status;return r.json();});}
/* ══ Rengo en una mirada ══ */
(function(){
  var g=$('miG'),C=typeof CENSO_2024!=='undefined'?CENSO_2024:null,T=window.TERRITORIOS;if(!g||!C||!T)return;
  var S=592,A=window.Avances?Avances.acciones().length:225,rep=window.Avances?Avances.resumen().rep:0,D={
    per:[n(C.poblacion_total),'Personas censadas en la comuna en 2024.','Ver el Censo 2024'],
    sup:[n(S)+' km²','Las fuentes no coinciden. La matriz del plan usa 592 km², la Biblioteca del Congreso publica 755 km² y la ficha del Censo del portal registra 683,7 km². Los límites publicados miden cerca de 585 km². La municipalidad debe confirmar la cifra oficial.','Ver el territorio'],
    urb:[n(C.urbano),'Personas censadas en áreas que el INE clasifica como urbanas. Son '+n(C.pct_urbano,1)+' de cada 100.','Ver la población'],
    rur:[n(C.rural),'Personas censadas en áreas que el INE clasifica como rurales. Son '+n(C.pct_rural,1)+' de cada 100.','Ver la población'],
    hog:[n(C.hogares),'Personas que comparten vivienda y presupuesto para la comida. En una vivienda puede haber más de un hogar.','Ver la población'],
    uv:[n(T.uv.length),'División del municipio para organizar a los vecinos: 9 urbanas y 12 rurales. Sus límites publicados son referenciales.','Ver las unidades vecinales'],
    loc:[n(T.loc.length),'Localidades que el portal pudo identificar en el Censo 2024. No es el total oficial de localidades de la comuna: otras fuentes usan otra lista.','Ver la ficha de cada una'],
    acc:[n(A),'Acciones escritas en la matriz del plan. Son planificadas. '+(rep?rep+' con un avance reportado al portal.':'Ninguna tiene todavía un avance reportado al portal.'),'Ver las acciones'],
    den:[n(C.poblacion_total/755)+' a '+n(C.poblacion_total/585),'Personas divididas por la superficie. Es un rango porque la superficie cambia según la fuente: 755 km² (Biblioteca del Congreso) o cerca de 585 km² (límites publicados).','Ver el territorio'],
    eje:['6','Los grandes temas en que se ordena el plan.','Ver los ejes'],
    map:[null,'Mapas que se pueden abrir, superponer y comparar en el atlas, cada uno con su fuente.','Abrir el atlas'],
    ind:[null,'Datos calculados para las unidades vecinales y las localidades. No todos existen en cada lugar.','Ver su calidad y su fuente']};
  g.classList.add('mi-js');var ab='',p=document.createElement('div');p.className='mi-d';p.id='miD';
  [].forEach.call(g.querySelectorAll('.mi-c'),function(a){var k=a.dataset.k,b=document.createElement('button');b.type='button';b.className='mi-c';b.dataset.k=k;if(a.hasAttribute('data-mas'))b.setAttribute('data-mas','');b.dataset.ir=a.getAttribute('href');b.innerHTML=a.innerHTML;if(D[k][0])b.querySelector('b').textContent=D[k][0];b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls','miD');a.replaceWith(b);});
  function cols(){return getComputedStyle(g).gridTemplateColumns.split(' ').length;}
  function abre(k){[].forEach.call(g.querySelectorAll('.mi-c'),function(b){b.setAttribute('aria-expanded',b.dataset.k===k);});ab=k;p.remove();if(!k)return;
    var V=[].filter.call(g.querySelectorAll('.mi-c'),function(b){return b.offsetWidth;}),b=g.querySelector('[data-k="'+k+'"]'),i=V.indexOf(b),c=cols(),u=V[Math.min(V.length,(Math.floor(i/c)+1)*c)-1],f=b.querySelector('.mi-f').textContent;
    p.innerHTML='<div><p><strong>'+esc(b.querySelector('.mi-n').textContent)+'.</strong> '+esc(D[k][1])+'</p><p class="mi-u">Fuente: '+esc(f)+'.</p><a href="'+b.dataset.ir+'">'+esc(D[k][2])+'</a></div>'+(k==='per'?'<div class="mi-tr" id="miTr"></div>':'');u.after(p);
    if(k==='per')pide('inteligencia/censos.json').then(function(j){var t=$('miTr'),mx=j.comuna[j.comuna.length-1][1];if(t)t.innerHTML=j.comuna.map(function(x){return '<div><span>'+x[0]+'</span><i style="width:'+(100*x[1]/mx)+'%"></i><span>'+n(x[1])+'</span></div>';}).join('')+'<p class="mi-u">Fuente: INE, Censos 2002, 2017 y 2024.</p>';}).catch(function(){});}
  g.addEventListener('click',function(e){var b=e.target.closest('.mi-c');if(b)abre(ab===b.dataset.k?'':b.dataset.k);});
  var m=$('miMas');m.hidden=false;m.setAttribute('aria-expanded','false');m.addEventListener('click',function(){var on=m.getAttribute('aria-expanded')!=='true';m.setAttribute('aria-expanded',on);m.textContent=on?'Ver menos cifras':'Ver más cifras';[].forEach.call(g.querySelectorAll('[data-mas]'),function(b){b.classList.toggle('v',on);});abre(!on&&/^(den|eje|map|ind)$/.test(ab)?'':ab);});
  var w=innerWidth;addEventListener('resize',function(){if(ab&&innerWidth!==w){w=innerWidth;abre(ab);}});
  window.__mira={pon:function(k,v){D[k][0]=n(v);var b=g.querySelector('[data-k="'+k+'"] b');if(b)b.textContent=n(v);}};
})();
/* ══ Descubre tu territorio ══ */
(function(){
  var s=$('descubre-territorio'),T=window.TERRITORIOS;if(!s||!T)return;
  var TE=['per','p60','icp','p60lejos','ppar','pver'],RA=['#E3EDF7','#B9D0E6','#86AFD3','#4E86B8','#1E4976'],P,U,LI,k='per',sel='',z='c',W=1000,H=806;
  function corto(t){return t.n.split(' (')[0];}
  var todos=T.loc.concat(T.uv);$('dtL').innerHTML=todos.map(function(t){return '<option value="'+esc(t.n+(t.c?', '+t.c:''))+'">';}).join('');
  $('dtF').addEventListener('submit',function(e){e.preventDefault();var q=norm($('dtQ').value),t=q&&(todos.find(function(x){return norm(x.n+' '+(x.c||''))===q||norm(x.n)===q||(x.alt||[]).some(function(a){return norm(a)===q;});})||todos.find(function(x){return norm(x.n).indexOf(q)===0;}));
    if(t){$('dtE').textContent='';location.hash='#ficha-territorio/'+t.id;}else $('dtE').textContent=q?'No encontramos ese lugar. Elige uno de la lista.':'Escribe tu localidad o tu unidad vecinal.';});
  function carga(){Promise.all([pide('inteligencia/perfiles.json'),pide('nucleo/unidades-vecinales.geojson'),pide('rengo-limite.geojson'),pide('inteligencia/atlas.json')]).then(function(r){P=r[0];U=r[1].features;LI=r[2];
      if(window.__mira){__mira.pon('map',Object.keys(r[3].m).length);__mira.pon('ind',Object.keys(P.ind).length);}
      $('dtI').innerHTML=TE.map(function(i){return '<option value="'+i+'">'+esc(P.ind[i][0])+(P.ind[i][9]==='p'?', porcentaje':'')+'</option>';}).join('');$('dtI').addEventListener('change',function(){k=this.value;pinta();lee();});pinta();
    }).catch(function(){$('dtS').innerHTML='<p style="padding:24px">No se pudo cargar el mapa. Busca tu territorio por su nombre.</p>';});}
  var cos=Math.cos(34.45*Math.PI/180);
  function pr(b){var e=Math.min(W/((b[2]-b[0])*cos),H/(b[3]-b[1]))*.94,ox=(W-(b[2]-b[0])*cos*e)/2,oy=(H-(b[3]-b[1])*e)/2;return function(c){return [ox+(c[0]-b[0])*cos*e,oy+(b[3]-c[1])*e];};}
  function via(g,f){return (g.type==='Polygon'?[g.coordinates]:g.coordinates).map(function(p){return p.map(function(r){var u=null;return 'M'+r.map(f).filter(function(c,i){if(i&&i<r.length-1&&Math.abs(c[0]-u[0])+Math.abs(c[1]-u[1])<1)return false;u=c;return true;}).map(function(c){return c[0].toFixed(1)+' '+c[1].toFixed(1);}).join('L')+'Z';}).join('');}).join('');}
  function fmt(v){var i=P.ind[k];return v==null?'sin dato':n(v,i[8]).replace(/$/,i[9]==='p'?'\u00a0%':'');}
  function pinta(){
    var f=pr(z==='c'?[-70.959,-34.6087,-70.467,-34.2792]:[-70.90,-34.445,-70.80,-34.318]),v=T.uv.map(function(t){return (P.t[t.id]||{})[k];}).filter(function(x){return x!=null;}).sort(function(a,b){return a-b;}),q=[1,2,3,4].map(function(i){return v[Math.floor(i*v.length/5)];});
    function cl(x){var i=0;while(i<4&&x>=q[i])i++;return i;}
    var L=T.loc.slice().sort(function(a,b){return b.p-a.p;}),pu=[],h='<svg viewBox="0 0 '+W+' '+H+'" aria-hidden="true"><defs><pattern id="dtN" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#fff"/><path d="M0 0V8" stroke="#94A3B8" stroke-width="2"/></pattern></defs>';
    U.forEach(function(u){var x=(P.t[u.properties.id]||{})[k];h+='<path class="u" data-id="'+u.properties.id+'" fill="'+(x==null?'url(#dtN)':RA[cl(x)])+'" d="'+via(u.geometry,f)+'"/>';});
    h+='<path d="'+via(LI.geometry,f)+'" fill="none" stroke="#102D4A" stroke-width="2" pointer-events="none"/>';
    L.forEach(function(t){var c=f([t.x,t.y]);if(c[0]<0||c[1]<0||c[0]>W||c[1]>H)return;h+='<circle class="l" data-id="'+t.id+'" cx="'+c[0].toFixed(1)+'" cy="'+c[1].toFixed(1)+'" r="'+Math.max(5,Math.min(15,Math.sqrt(t.p)/8)).toFixed(1)+'"/>';});
    var fs=innerWidth<700?32:21,no=[];L.forEach(function(t){var c=f([t.x,t.y]),w=corto(t).length*fs*.55,b=[c[0]+16,c[1]-fs/2,c[0]+16+w,c[1]+fs/2];if(c[0]<0||c[1]<0||b[2]>W||c[1]>H||no.some(function(o){return b[0]<o[2]+8&&b[2]+8>o[0]&&b[1]<o[3]+6&&b[3]+6>o[1];}))return;no.push(b);h+='<text x="'+b[0].toFixed(0)+'" y="'+(c[1]+fs*.33).toFixed(0)+'" font-size="'+fs+'" stroke-width="'+fs/5+'">'+esc(corto(t))+'</text>';});
    $('dtS').innerHTML=h+'</svg>';
    var i=P.ind[k],mn=v[0],mx=v[v.length-1],nu=T.uv.length-v.length,rg=[mn].concat(q,[mx]);
    $('dtY').innerHTML='<ul>'+RA.map(function(c,j){return rg[j]===rg[j+1]&&j<4?'':'<li><i style="background:'+c+'"></i>'+(j<4?'Desde '+fmt(rg[j])+' y menos de '+fmt(rg[j+1]):'Desde '+fmt(rg[4])+' hasta '+fmt(mx))+'</li>';}).join('')+(nu?'<li><i style="background:repeating-linear-gradient(45deg,#fff 0 3px,#94A3B8 3px 5px)"></i>Sin dato</li>':'')+'</ul><p>Color por unidad vecinal. Los círculos son localidades y crecen con su población. Fuente: '+esc(i[4].indexOf(i[5])>=0?i[4]:i[4]+', '+i[5])+'. Límites referenciales del Ministerio de Desarrollo Social.</p>';
    marca();
  }
  function marca(){[].forEach.call(document.querySelectorAll('#dtS [data-id]'),function(e){e.classList.toggle('on',e.dataset.id===sel);});}
  function lee(id){id=id||sel;var r=$('dtR'),t=todos.find(function(x){return x.id===id;});if(!t){r.textContent='';return;}var x=(P.t[id]||{})[k];r.innerHTML='<strong>'+esc(corto(t))+'</strong>, '+(t.c?esc(t.c):'localidad')+'. '+esc(P.ind[k][0])+': '+fmt(x)+'. <a href="#ficha-territorio/'+id+'">Abrir su ficha</a>';}
  $('dtS').addEventListener('click',function(e){var a=e.target.closest('[data-id]');if(a){sel=a.dataset.id;marca();lee();}});
  s.querySelector('.dt-v').addEventListener('click',function(e){var b=e.target.closest('button');if(!b||!P)return;z=b.dataset.z;[].forEach.call(this.children,function(x){x.setAttribute('aria-pressed',x===b);});pinta();});
  if(!('IntersectionObserver' in window))carga();else{var o=new IntersectionObserver(function(l){if(l.some(function(x){return x.isIntersecting;})){o.disconnect();carga();}},{rootMargin:'500px'});o.observe(s);}
})();
})();
