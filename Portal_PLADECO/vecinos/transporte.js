/* «Cómo moverse en Rengo» (#como-moverse). Los datos se leen de transporte.json (ver README.md). */
(function(){
'use strict';
function $(i){return document.getElementById(i);}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;for(var i=3;i<arguments.length;i++)if(arguments[i])e.appendChild(arguments[i]);return e;}
function nf(n,d){return n.toLocaleString('es-CL',{minimumFractionDigits:d||0,maximumFractionDigits:d||0});}
function dis(m){return m<1000?nf(Math.max(50,Math.round(m/50)*50))+' metros':nf(m/1000,1)+' km';}
var sec=$('como-moverse');if(!sec)return;
function inicia(){
  var S=$('cm-loc'),R=$('cm-res'),T=$('cm-tabla'),st=$('cm-estado'),J,mapa,marca;
  function ficha(){
    var l=J.localidades.filter(function(x){return x.n===S.value;})[0];R.textContent='';
    if(!l){R.appendChild(el('h3','','Elige una localidad'));R.appendChild(el('p','','Verás la distancia al paradero registrado más cercano y el tiempo estimado en auto a la Plaza de Armas de Rengo.'));if(marca){marca.remove();marca=null;}return;}
    R.appendChild(el('h3','',l.n));R.appendChild(el('p','',nf(l.p)+' habitantes (Censo 2024).'));
    var d=el('dl','cm-dl');
    function fila(a,b,c){d.appendChild(el('dt','',a));d.appendChild(el('dd','',null,el('b','',b),c?el('span','cd-chica',c):null));}
    fila('Paradero registrado más cercano','A unos '+dis(l.d),'Distancia promedio en línea recta. '+(l.c===100?'Todas las personas viven':l.c?'El '+l.c+' % de las personas vive':'Nadie vive')+' a 800 metros o menos de un paradero registrado.');
    if(l.n==='Rengo')fila('En auto a la Plaza de Armas','Es la misma ciudad','El tiempo depende del barrio.');
    else if(l.m==null)fila('En auto a la Plaza de Armas','Sin estimación','El mapa de calles no registra un camino cerca de donde viven las personas.');
    else fila('En auto a la Plaza de Armas','Unos '+l.m+' minutos','Son '+nf(l.k,1)+' km, sin contar la congestión.');
    fila('En bus','Sin datos públicos','No encontramos recorridos ni horarios vigentes para calcularlo.');
    R.appendChild(d);
    if(l.d>1500)R.appendChild(el('p','cd-chica','Puede haber paraderos que nadie ha registrado en el mapa. La distancia no prueba que falte transporte.'));
    if(mapa){if(marca)marca.remove();marca=L.circleMarker([l.y,l.x],{radius:13,color:'#13294a',weight:3,fill:false,interactive:false}).addTo(mapa);mapa.setView([l.y,l.x],l.d>1500?12:14,{animate:false});}
  }
  function dibuja(){
    var m=$('cm-mapa');if(mapa||!m)return;
    mapa=L.map(m,{minZoom:9,maxZoom:18,scrollWheelZoom:false,preferCanvas:true}).setView([-34.40,-70.84],11);mapa.attributionControl.setPrefix(false);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',maxZoom:19}).addTo(mapa);
    J.paraderos.forEach(function(p){L.circleMarker([p[1],p[0]],{radius:5,color:'#fff',weight:1.5,fillColor:'#1a3d8f',fillOpacity:1}).bindPopup(el('span','',(p[3]||'Paradero')+(p[2]===1?'. Con techo.':p[2]===0?'. Sin techo.':''))).addTo(mapa);});
    J.lugares.forEach(function(p){L.circleMarker([p[2],p[1]],{radius:9,color:'#fff',weight:2,fillColor:p[3]==='t'?'#a63d2f':'#8a5a00',fillOpacity:1}).bindPopup(el('span','',p[0])).addTo(mapa);});
    if('ResizeObserver' in window)new ResizeObserver(function(){mapa.invalidateSize({animate:false});}).observe(m);
    if(S.value)ficha();
  }
  fetch('vecinos/transporte.json').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(j){
    J=j;st.textContent='';
    J.localidades.slice().sort(function(a,b){return a.n.localeCompare(b.n,'es');}).forEach(function(l){S.appendChild(new Option(l.n,l.n));});
    S.disabled=false;S.addEventListener('change',ficha);
    J.localidades.forEach(function(l){var h=el('td','',l.n);h.setAttribute('role','rowheader');T.appendChild(el('tr','',null,h,el('td','',nf(l.p)),el('td','',dis(l.d)),el('td','',l.m!=null?l.m+' min':l.n==='Rengo'?'Misma ciudad':'Sin estimación')));});
    ficha();if(typeof L!=='undefined'&&L.map)dibuja();else document.addEventListener('leaflet:listo',dibuja,{once:true});
  }).catch(function(){st.textContent='No se pudieron cargar los datos. ';var b=el('button','eel-btn','Volver a intentar');b.type='button';b.addEventListener('click',function(){st.textContent='';inicia();});st.appendChild(b);});
}
if(!('IntersectionObserver' in window)){inicia();return;}
var io=new IntersectionObserver(function(v){if(v.some(function(x){return x.isIntersecting;})){io.disconnect();inicia();}},{rootMargin:'300px'});io.observe(sec);
})();
