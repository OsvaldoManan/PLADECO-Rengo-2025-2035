/* «Consulta tu dirección» y «Qué se está haciendo». Los datos se leen de direccion.json y obras.json (ver README.md).
   La búsqueda ocurre en el equipo de la persona: no se envía ninguna dirección ni ubicación. */
(function(){
'use strict';
var ET=[['marcha','En marcha','La fuente registra gasto reciente o la declara en ejecución. Puede ser una obra, un estudio o una compra.'],
 ['recursos','Con recursos','Tiene dinero asignado, un convenio decretado o está en licitación. Todavía no consta que haya comenzado.'],
 ['preparacion','En preparación','Está en diseño, en evaluación o postula a fondos. Aparecer aquí no asegura que se construya.'],
 ['confirmar','Por confirmar','Su plazo ya venció sin que la fuente informe el cierre, o las fuentes no coinciden. Falta confirmarlo con el municipio.'],
 ['terminada','Terminadas','La Cuenta Pública 2025 las informa como ejecutadas o realizadas ese año, o la SUBDERE las cerró en 2026.']];
var FU={bip:['Banco Integrado de Proyectos, 2026','dato de noviembre de 2026'],bip25:['Banco Integrado de Proyectos, 2025','dato de noviembre de 2026'],sub:['SUBDERE','dato del 30 de diciembre de 2026'],cp:['Cuenta Pública 2025','dato al cierre de 2025']};
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;for(var i=3;i<arguments.length;i++)if(arguments[i])e.appendChild(arguments[i]);return e;}
function sa(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();}
function $(i){return document.getElementById(i);}
var pide={};function trae(f){return pide[f]=pide[f]||fetch('vecinos/'+f).then(function(r){if(!r.ok)throw new Error(f);return r.json();}).catch(function(e){delete pide[f];throw e;});}
function etapa(k){return ET.filter(function(e){return e[0]===k;})[0];}
function pesos(m){return m?'$'+m.toLocaleString('es-CL'):'Sin monto informado';}
function fuente(o){return 'Fuente: '+o.f.map(function(f){return FU[f[0]][0]+(f[1]?(/,/.test(f[1])?', págs. ':', pág. ')+f[1]:'')+' ('+FU[f[0]][1]+')';}).join('; ')+(o.c?'. Código '+o.c:'')+'.';}
function alVer(id,fn){var s=$(id);if(!s)return;if(!('IntersectionObserver' in window)){fn();return;}
  var io=new IntersectionObserver(function(v){if(v.some(function(x){return x.isIntersecting;})){io.disconnect();fn();}},{rootMargin:'300px'});io.observe(s);}

/* ── Qué se está haciendo ── */
alVer('que-se-esta-haciendo',function inicia(){
  var L=$('qh-lista'),B=$('qh-etapas'),S=$('qh-sector'),T=$('qh-tema'),Q=$('qh-busca'),st=$('qh-estado'),et='marcha',O;
  function pasa(o){var q=sa(Q.value.trim());return(!S.value||o.s===S.value)&&(!T.value||o.t===T.value)&&(!q||q.split(/\s+/).every(function(w){return sa([o.n,o.s,o.d,o.t,o.c,o.x||''].join(' ')).indexOf(w)>=0;}));}
  function pinta(){
    var V=O.filter(pasa);
    Array.prototype.forEach.call(B.children,function(b){var k=b.getAttribute('data-e'),n=k?V.filter(function(o){return o.e===k;}).length:V.length;b.setAttribute('aria-pressed',k===et?'true':'false');b.textContent=(k?etapa(k)[1]:'Todas')+' ('+n+')';});
    L.textContent='';var tot=0;
    ET.forEach(function(e){
      if(et&&e[0]!==et)return;var v=V.filter(function(o){return o.e===e[0];});if(!v.length&&!et)return;tot+=v.length;
      var g=el('div','qh-g',null,el('h3','',e[1]),el('p','',e[2])),u=el('ul','qh-ul');
      v.forEach(function(o){var a=el('div','',null,el('h4','',o.n),el('p','',o.s+'. '+o.d+'.'));if(o.x)a.appendChild(el('p','',o.x));a.appendChild(el('p','qh-f',fuente(o)));u.appendChild(el('li','',null,a,el('p',o.m?'qh-m':'qh-m qh-sm',pesos(o.m))));});
      if(v.length)g.appendChild(u);L.appendChild(g);
    });
    if(!tot)L.appendChild(el('p','','No hay resultados en esta etapa. Revisa las otras etapas o cambia los filtros.'));
    st.textContent=tot+(tot===1?' resultado':' resultados');
  }
  trae('obras.json').then(function(j){
    O=j.obras;function llena(s,k,pr){var v={};O.forEach(function(o){v[o[k]]=1;});Object.keys(v).sort(function(a,b){var i=pr.indexOf(a),j=pr.indexOf(b);return(i<0?9:i)-(j<0?9:j)||a.localeCompare(b,'es');}).forEach(function(x){s.appendChild(new Option(x,x));});}
    llena(S,'s',['Rengo','Rosario','Toda la comuna','Varios sectores']);llena(T,'t',[]);
    ET.map(function(e){return e[0];}).concat('').forEach(function(k){var b=el('button','eel-btn');b.type='button';b.setAttribute('data-e',k);b.addEventListener('click',function(){et=k;pinta();});B.appendChild(b);});
    [S,T].forEach(function(x){x.addEventListener('change',pinta);});Q.addEventListener('input',pinta);pinta();
  }).catch(function(){L.textContent='';var b=el('button','eel-btn','Volver a intentar');b.type='button';b.addEventListener('click',function(){L.textContent='';inicia();});L.appendChild(el('p','','No se pudo cargar la lista. Revisa tu conexión.'));L.appendChild(b);});
});

/* ── Consulta tu dirección ── */
var KX=0.919,KY=1.109; /* metros por unidad de 1e-5 grados en Rengo */
function dec(l){var a=l[0],b=l[1],o=[[a,b]];for(var i=2;i<l.length;i+=2){a+=l[i];b+=l[i+1];o.push([a,b]);}return o;}
function dentro(p,rs){var c=false;rs.forEach(function(r){for(var i=1;i<r.length;i++){var a=r[i-1],b=r[i];if((a[1]>p[1])!==(b[1]>p[1])&&p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0])c=!c;}});return c;}
function dist(p,rs){var m=1e9;rs.forEach(function(r){for(var i=1;i<r.length;i++){var ax=(r[i-1][0]-p[0])*KX,ay=(r[i-1][1]-p[1])*KY,dx=(r[i][0]-r[i-1][0])*KX,dy=(r[i][1]-r[i-1][1])*KY,q=dx*dx+dy*dy,t=q?Math.max(0,Math.min(1,-(ax*dx+ay*dy)/q)):0;m=Math.min(m,Math.hypot(ax+t*dx,ay+t*dy));}});return m;}
function largo(rs){var s=0;rs.forEach(function(r){for(var i=1;i<r.length;i++)s+=Math.hypot((r[i][0]-r[i-1][0])*KX,(r[i][1]-r[i-1][1])*KY);});return s;}
function ll(p){return[p[1]/1e5-35,p[0]/1e5-71];}
function mts(m){return m>=1000?(Math.round(m/100)/10).toLocaleString('es-CL')+' km':Math.max(10,Math.round(m/10)*10)+' m';}
function cn(s){return sa(s).replace(/^(avenida|calle) /,'').replace(/^jose /,'');}
var AR={'AR-1':['remoción en masa','derrumbes, deslizamientos o aluviones'],'AR-2':['inundación','crecidas de ríos, esteros o canales']};
function prepara(d){
  d.calles=d.calles.map(function(c){var g=c[2].map(dec);return{n:c[0],l:c[1],g:g,x:c[3],k:cn(c[0]),b:sa(c[0]),m:largo(g)};});
  var v={};d.calles.forEach(function(c){var k=c.n+'|'+c.l;v[k]=(v[k]||0)+1;});
  d.calles.forEach(function(c){c.r=v[c.n+'|'+c.l]>1;});
  d.prc.forEach(function(z){z[5]=z[5].map(dec);});d.pri.forEach(function(z){z[3]=z[3].map(dec);});d.rie.forEach(function(z){z[1]=z[1].map(dec);});d.urb.forEach(function(z){z[1]=z[1].map(dec);});
  d.lim=d.lim.map(dec);d.otras=d.otras.map(dec);d.ruta=d.ruta.map(dec);
  var a=0,b=0,p=d.pie,o=[];for(var i=0;i<p.length;i+=8){a+=p[i];b+=p[i+1];o.push([a,b,p[i+2],p[i+3]*10,p[i+4],p[i+5]*10,p[i+6],p[i+7]*10]);}d.pie=o;return d;
}
function analiza(d,O,p,cs){
  var r={fuera:!dentro(p,d.lim)};if(r.fuera)return r;
  r.urb=(d.urb.filter(function(u){return dentro(p,u[1]);})[0]||[''])[0];
  r.en=d.prc.filter(function(z){return dentro(p,z[5]);});
  r.junto=d.prc.filter(function(z){return r.en.indexOf(z)<0;}).map(function(z){return[dist(p,z[5]),z];}).filter(function(z){return z[0]<=25;}).sort(function(a,b){return a[0]-b[0];}).map(function(z){return z[1];});
  if(!r.en.length&&!r.junto.length)r.pri=d.pri.filter(function(z){return dentro(p,z[3]);});
  r.rie={};d.rie.forEach(function(z){var m=dentro(p,z[1])?0:dist(p,z[1]);if(m<=50&&(r.rie[z[0]]==null||m<r.rie[z[0]]))r.rie[z[0]]=m;});
  var m=1e9,q=null;d.pie.forEach(function(x){var e=Math.hypot((x[0]-p[0])*KX,(x[1]-p[1])*KY);if(e<m){m=e;q=x;}});
  if(m<=200)r.pie=[0,1,2].map(function(i){return[d.sitios[i][q[2+2*i]][0],q[3+2*i]+m];});
  cs=cs||d.calles.filter(function(c){return dist(p,c.g)<=25;});r.calles=cs;
  r.obras=O.map(function(o){
    var e=1e9;o.p.forEach(function(u){e=Math.min(e,Math.hypot(((u[0]+71)*1e5-p[0])*KX,((u[1]+35)*1e5-p[1])*KY));});
    var s=o.k.some(function(k){var w=k.split('@');return cs.some(function(c){return c.k===cn(w[0])&&c.l===(w[1]||'Rengo');});});
    return s||e<=400?{o:o,s:s,e:e}:null;}).filter(Boolean).sort(function(a,b){function i(x){return ET.map(function(e){return e[0];}).indexOf(x.o.e);}return i(a)-i(b)||a.e-b.e;});
  return r;
}
alVer('consulta-direccion',function inicia(){
  var I=$('cd-calle'),UL=$('cd-op'),X=$('cd-esq'),R=$('cd-res'),st=$('cd-estado'),D,O,calle=null,act=-1,ops=[],mapa=null,cz,cs,ck,ra;
  function aviso(t){st.textContent=t;}
  function nombre(c){return c.n+', '+c.l;}
  function cruces(c){return c.x.map(function(e){return[D.calles[e[0]].n,[e[1],e[2]],D.calles[e[0]]];}).sort(function(a,b){return a[0].localeCompare(b[0],'es');});}
  function cierra(){UL.hidden=true;I.setAttribute('aria-expanded','false');I.removeAttribute('aria-activedescendant');act=-1;}
  function sugiere(){
    var q=sa(I.value.trim()).replace(/^(avenida|avda|av|calle|pasaje|pje|psje)\.?\s+/,'').replace(/^(.*?\S)[\s,#]+(n[°º.]?\s*)?\d{2,}\b.*$/,'$1').trim();if(q.length<2)q=sa(I.value.trim());UL.textContent='';ops=[];act=-1;if(q.length<2){cierra();return;}
    var w=q.split(/[\s,]+/);
    ops=D.calles.filter(function(c){var h=c.b+' '+sa(c.l);return w.every(function(x){return h.indexOf(x)>=0;});}).sort(function(a,b){function s(c){var i=(' '+c.b).indexOf(' '+w[0]);return(c.k.indexOf(q)===0?0:i>=0?1:2)*2+(c.l==='Rengo'?0:1);}return s(a)-s(b)||b.m-a.m;}).slice(0,8);
    ops.forEach(function(c,i){var li=el('li','',nombre(c));li.id='cd-op-'+i;li.setAttribute('role','option');li.setAttribute('aria-selected','false');
      if(c.r){var e=cruces(c)[0];li.appendChild(el('small','',e?'Esquina con '+e[0]:'Sin esquinas con nombre'));}
      li.addEventListener('mousedown',function(ev){ev.preventDefault();elige(c);});UL.appendChild(li);});
    if(!ops.length){var n=el('li','cd-no','No encontramos esa calle. Revisa cómo está escrita o toca el mapa.');n.setAttribute('role','option');n.setAttribute('aria-disabled','true');UL.appendChild(n);}
    UL.hidden=false;I.setAttribute('aria-expanded','true');
  }
  function marca(n){var h=UL.children;if(!ops.length)return;if(h[act])h[act].setAttribute('aria-selected','false');act=(n+ops.length)%ops.length;h[act].setAttribute('aria-selected','true');I.setAttribute('aria-activedescendant',h[act].id);h[act].scrollIntoView({block:'nearest'});}
  function elige(c){
    calle=c;I.value=nombre(c);cierra();X.textContent='';var e=cruces(c);
    X.disabled=!e.length;X.appendChild(new Option(e.length?'Elige una esquina':'Sin esquinas con nombre en el mapa',''));e.forEach(function(q,i){X.appendChild(new Option(q[0],i));});
    destaca(c);if(mapa)mapa.fitBounds(ck.getBounds(),{maxZoom:17,padding:[24,24]});
    if(c.m<=250||!e.length){var g=c.g.reduce(function(a,b){return largo([b])>largo([a])?b:a;}),i=Math.floor((g.length-1)/2);muestra([Math.round((g[i][0]+g[i+1][0])/2),Math.round((g[i][1]+g[i+1][1])/2)],nombre(c),c.m>250?'El resultado corresponde a la mitad de la calle. Toca el mapa para ver otro punto.':'');}
    else{if(ra)ra.remove();R.textContent='';R.appendChild(el('h3','',nombre(c)));R.appendChild(el('p','','Esta calle es larga y puede cruzar varias zonas. Elige la esquina más cercana o toca el mapa.'));aviso('Calle encontrada. Falta elegir la esquina.');X.focus({preventScroll:true});}
  }
  function bloque(t,kids,f){var b=el('div','cd-b',null,el('h4','',t));kids.forEach(function(k){if(k)b.appendChild(k);});b.appendChild(el('p','qh-f',f));R.appendChild(b);}
  function lista(v){var u=el('ul');v.forEach(function(x){u.appendChild(typeof x==='string'?el('li','',x):x);});return u;}
  function usos(n,a,b){var e=el('details','',null,el('summary','','Usos permitidos y prohibidos en '+n));if(a)e.appendChild(el('p','','Permitidos: '+a));if(b)e.appendChild(el('p','','Prohibidos: '+b));return a||b?e:null;}
  function zn(z){return z[1].indexOf(z[0])===0?z[1].replace(/^\S+\s*/,z[0]+', '):z[0]+', '+z[1];}
  function muestra(p,tit,nota,cs){
    var r=analiza(D,O,p,cs);R.textContent='';R.appendChild(el('h3','',tit));if(nota)R.appendChild(el('p','',nota));
    if(mapa){if(ra)ra.remove();ra=L.circleMarker(ll(p),{radius:9,color:'#fff',weight:3,fillColor:'#B42318',fillOpacity:1,interactive:false,pane:'markerPane',renderer:L.svg({pane:'markerPane'})}).addTo(mapa);mapa.setView(ll(p),Math.max(mapa.getZoom(),16));}
    if(r.fuera){R.appendChild(el('p','','Ese punto está fuera de la comuna de Rengo. Esta consulta solo tiene datos de Rengo.'));aviso('El punto está fuera de la comuna.');return;}
    var F='Fuente: Plan Regulador Comunal de Rengo, publicado por el MINVU.',k=[];
    if(r.en.length){k.push(el('p','','Está en la zona '+r.en.map(zn).join(' y ')+'.'));if(r.junto.length)k.push(el('p','','Muy cerca empieza otra zona: '+r.junto.map(zn).join('; ')+'.'));}
    else if(r.junto.length){k.push(el('p','',r.junto.length>1?'Aquí se juntan varias zonas. La de cada terreno depende del lado de la calle:':'El punto está sobre la calle y colinda con la zona '+zn(r.junto[0])+'.'));if(r.junto.length>1)k.push(lista(r.junto.map(zn)));}
    else{F='Fuente: Plan Regulador Intercomunal Río Claro, publicado por el MINVU.';k.push(el('p','',(r.urb?'El plan regulador comunal no muestra una zona en este punto. ':'Está fuera del límite urbano del plan regulador comunal. ')+(r.pri.length?'En el plan intercomunal corresponde a: '+r.pri.map(function(z){return z[0];}).join('; ')+'.':'El plan intercomunal tampoco muestra una zona aquí.')));}
    r.en.concat(r.junto).forEach(function(z){k.push(usos(z[0],z[3],z[4]));});(r.pri||[]).forEach(function(z){k.push(usos(z[0],z[1],z[2]));});
    bloque('Zona del plan regulador',k,F);
    k=[];Object.keys(r.rie).sort().forEach(function(z){k.push(el('p','',r.rie[z]===0?'Está dentro de un área de riesgo de '+AR[z][0]+' ('+AR[z][1]+') definida para planificar. No es un aviso de emergencia.':'Está a unos '+mts(r.rie[z])+' de un área de riesgo de '+AR[z][0]+' ('+AR[z][1]+') definida para planificar.'));});
    if(!k.length)k.push(el('p','','No está dentro de un área de riesgo de inundación ni de remoción en masa del plan intercomunal. Eso no significa que esté libre de riesgo.'));
    var a=el('a','','Rengo en 3D');a.href='#rengo-3d';var q=el('p','','El peligro de incendio forestal se publica para zonas amplias y no por dirección. Puedes verlo en ',a);q.appendChild(document.createTextNode('.'));k.push(q);
    bloque('Áreas de riesgo',k,'Fuentes: Plan Regulador Intercomunal Río Claro, MINVU, 2010. Incendio forestal: CONAF, 2024.');
    bloque('Qué queda cerca a pie',r.pie?[lista(['Escuela con enseñanza básica: ','Centro de salud: ','Plaza o parque: '].map(function(t,i){return t+r.pie[i][0]+', a unos '+mts(r.pie[i][1])+'.';}))]:[el('p','','No hay una calle registrada a menos de 200 m, así que no se puede calcular la distancia.')],'Distancia aproximada por calles y pasajes. No considera cruces peligrosos ni falta de veredas. Fuentes: Mineduc, DEIS del Ministerio de Salud, OpenStreetMap y catastro de espacios públicos de 2026.');
    var v=r.obras.map(function(x){return el('li','',null,el('b','',x.o.n),document.createTextNode('. '+etapa(x.o.e)[1]+'. '+(x.s?'En esta calle':'A unos '+mts(x.e)+' en línea recta')+'. '),el('span','qh-f',fuente(x.o)));});k=[];
    if(!v.length)k.push(el('p','','No hay obras con ubicación conocida en esta calle ni a menos de 400 m.'));else{k.push(lista(v.slice(0,5)));if(v.length>5)k.push(el('details','',null,el('summary','',v.length-5===1?'Ver 1 más':'Ver '+(v.length-5)+' más'),lista(v.slice(5))));}
    a=el('a','','Qué se está haciendo');a.href='#que-se-esta-haciendo';q=el('p','','Las etapas se explican en ',a);q.appendChild(document.createTextNode('.'));k.push(q);
    bloque('Obras y proyectos del entorno',k,'Ubicación aproximada, por validar con la Secretaría de Planificación. Algunas obras no tienen ubicación en su fuente y no aparecen aquí.');
    aviso('Resultado listo para '+tit+'.');
  }
  function destaca(c){if(!mapa)return;if(ck)ck.remove();ck=c?L.polyline(c.g.map(function(g){return g.map(ll);}),{color:'#13294a',weight:5,interactive:false,renderer:cs}).addTo(mapa):null;}
  function punto(p,t){
    var m=1e9,c=null;D.calles.forEach(function(x){var e=dist(p,x.g);if(e<m){m=e;c=x;}});calle=null;I.value='';X.textContent='';X.disabled=true;X.appendChild(new Option('Primero elige la calle',''));destaca(null);
    muestra(p,t+(m<=150?', cerca de '+nombre(c):''),'');
  }
  function rotulos(g){
    g.clearLayers();if(mapa.getZoom()<16)return;var b=mapa.getSize(),oc=[],n=0;
    D.calles.slice().sort(function(a,b){return b.m-a.m;}).forEach(function(c){
      if(n>45)return;var W=c.n.length*6.4+8,me=null;
      c.g.forEach(function(l){var s=l.map(function(p){return mapa.latLngToContainerPoint(ll(p));});for(var i=1;i<s.length;i++){var a=s[i-1],e=s[i],L_=a.distanceTo(e),x=(a.x+e.x)/2,y=(a.y+e.y)/2;if(L_>W&&x>20&&y>10&&x<b.x-20&&y<b.y-10&&(!me||L_>me[0]))me=[L_,x,y,Math.atan2(e.y-a.y,e.x-a.x)];}});
      if(!me)return;var h=me[3];if(h>Math.PI/2)h-=Math.PI;if(h<-Math.PI/2)h+=Math.PI;var rx=Math.abs(Math.cos(h))*W/2+6,ry=Math.abs(Math.sin(h))*W/2+6;
      if(oc.some(function(o){return Math.abs(o[0]-me[1])<o[2]+rx&&Math.abs(o[1]-me[2])<o[3]+ry;}))return;oc.push([me[1],me[2],rx,ry]);n++;
      var s=el('span','',c.n);s.style.transform='translate(-50%,-50%) rotate('+(h*180/Math.PI).toFixed(1)+'deg)';
      L.marker(mapa.containerPointToLatLng([me[1],me[2]]),{icon:L.divIcon({className:'cd-rot',iconSize:[0,0],html:s}),interactive:false,keyboard:false}).addTo(g);
    });
  }
  function dibuja(){
    if(mapa||!D)return;var m=$('cd-mapa');m.textContent='';
    mapa=L.map(m,{preferCanvas:true,minZoom:11,maxZoom:18,scrollWheelZoom:false,attributionControl:true,zoomSnap:.5}).setView([-34.4063,-70.8586],15);mapa.attributionControl.setPrefix(false);mapa.attributionControl.addAttribution('© OpenStreetMap contributors, MINVU');
    mapa.createPane('cdz').style.zIndex=350;cz=L.canvas({pane:'cdz',padding:.3});cs=L.canvas({padding:.3});
    var co={ZC:'#F3DDB0',ZH:'#E3E9F4',ZE:'#D9E4F7',ZA:'#CFE6D2',ZP:'#CFE6D2',ZR:'#F1D9D3',ZI:'#DDD6E3'};
    function pol(r,o){return L.polygon(r.map(function(x){return x.map(ll);}),Object.assign({interactive:false,fillRule:'evenodd'},o));}
    pol(D.lim,{renderer:cz,color:'#6b7a90',weight:1.5,fill:false}).addTo(mapa);
    D.prc.forEach(function(z){pol(z[5],{renderer:cz,stroke:false,fillColor:co[z[0].slice(0,2)]||'#E9ECF1',fillOpacity:.9}).addTo(mapa);});
    D.rie.forEach(function(z){pol(z[1],{renderer:cz,color:'#1F5FA8',weight:1,opacity:.7,fillColor:z[0]==='AR-1'?'#A9672B':'#3F83C9',fillOpacity:.28}).addTo(mapa);});
    function lin(v,o){L.polyline(v.map(function(l){return l.map(ll);}),Object.assign({renderer:cs,interactive:false},o)).addTo(mapa);}
    var t=[];D.calles.forEach(function(c){t=t.concat(c.g);});lin(D.otras,{color:'#B9C2D0',weight:1.5});lin(t,{color:'#8C98AB',weight:2});lin(D.ruta,{color:'#5B6880',weight:4});
    var g=L.layerGroup().addTo(mapa);mapa.on('moveend',function(){rotulos(g);});rotulos(g);
    mapa.on('click',function(e){punto([Math.round((e.latlng.lng+71)*1e5),Math.round((e.latlng.lat+35)*1e5)],'Punto en el mapa');});
    setTimeout(function(){mapa.invalidateSize();rotulos(g);},200);if(calle)destaca(calle);
  }
  aviso('Cargando calles…');
  Promise.all([trae('direccion.json'),trae('obras.json')]).then(function(v){
    D=v[0].listo?v[0]:prepara(v[0]);D.listo=1;O=v[1].obras;window.__vecinos={d:D,analiza:function(p){return analiza(D,O,p);}}; /* para comprobar resultados desde la consola */
    I.disabled=false;aviso('');
    I.addEventListener('input',sugiere);I.addEventListener('blur',cierra);
    I.addEventListener('keydown',function(e){if(e.key==='Escape'){cierra();return;}if(UL.hidden)return;if(e.key==='ArrowDown'){e.preventDefault();marca(act+1);}else if(e.key==='ArrowUp'){e.preventDefault();marca(act<0?-1:act-1);}else if(e.key==='Enter'&&ops.length){e.preventDefault();elige(ops[act<0?0:act]);}});
    X.addEventListener('change',function(){if(!X.value||!calle)return;var e=cruces(calle)[+X.value];muestra(e[1],calle.n+' con '+e[0],'',[calle,e[2]]);});
    $('cd-ubi').addEventListener('click',function(){
      if(!navigator.geolocation){aviso('Este navegador no permite usar la ubicación. Busca tu calle o toca el mapa.');return;}aviso('Buscando tu ubicación…');
      navigator.geolocation.getCurrentPosition(function(g){var c=g.coords;punto([Math.round((c.longitude+71)*1e5),Math.round((c.latitude+35)*1e5)],'Tu ubicación, con un margen de '+mts(c.accuracy));},function(){aviso('No se pudo obtener la ubicación. Busca tu calle o toca el mapa.');},{timeout:12000});});
    if(typeof L!=='undefined'&&L.map)dibuja();else document.addEventListener('leaflet:listo',dibuja,{once:true});
  }).catch(function(e){if(window.console)console.warn(e);aviso('No se pudieron cargar los datos. Revisa tu conexión y vuelve a abrir la sección.');});
});
})();
