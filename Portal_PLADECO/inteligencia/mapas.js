/* inteligencia/mapas.js · atlas: galería, visor 2D, comparador, línea de tiempo y recorridos.
   Las capas salen de inteligencia/capas/ (las mismas de la maqueta 3D) y los indicadores de inteligencia/perfiles.json. */
(()=>{
'use strict';
const I=window.Intel,{esc,norm,ico,el,num,json}=I,$=(r,q)=>r.querySelector(q),$$=(r,q)=>[...r.querySelectorAll(q)];
const LIM=[[-34.613,-70.965],[-34.274,-70.462]],RENGO=[-34.405,-70.858];
const quieto=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
let AT=null,PE=null;
const base=()=>AT?Promise.resolve(AT):Promise.all([json('inteligencia/atlas.json'),I.perfiles(),esperaL()]).then(([a,p])=>{AT=a;AT.p={};a.m.forEach(m=>AT.p[m.k]=m);PE=p;extras();return a;});
const esperaL=()=>new Promise((ok,no)=>{let n=0;(function q(){window.L&&L.map?ok():n++<80?setTimeout(q,100):no(new Error('Leaflet'));})();});

/* ── capas que no están en la maqueta: puntos del portal e indicadores por territorio ── */
const X={
 'x-colegios':{t:'Colegios y escuelas',d:'Los establecimientos educacionales de la comuna, según quién los administra.',n:'Ubicación del directorio oficial. No incluye jardines infantiles.',f:'Ministerio de Educación, Directorio Oficial 2026.',i:'Ministerio de Educación',a:2026,p:'2026',c:'Comuna',r:'Puntos',l:[['#1E4976','Municipal'],['#C98A1B','Particular subvencionado'],['#7A5C8E','Particular pagado']],
  carga:()=>json('educacion-rengo.json').then(j=>({pt:j.est.filter(e=>e.la).map(e=>[e.dep??e.d??0,e.lo,e.la,e.n,(j.dep[e.dep??e.d]||'')+'.'])}))},
 'x-espacios':{t:'Plazas y espacios públicos catastrados',d:'Los espacios que revisó la SECPLAC, según su estado.',n:'Es una muestra: la comuna tiene más espacios públicos que los catastrados.',f:'SECPLAC, catastro de espacios públicos, abril de 2026.',i:'Municipalidad de Rengo',a:2026,p:'abril de 2026',c:'Espacios catastrados',r:'Puntos',l:[],
  carga(){const E=typeof ICT_ESPACIOS!=='undefined'?ICT_ESPACIOS:[],O=['Muy bueno','Bueno','Regular','Deficiente','Crítico'],C=['#0F6B3C','#58A66A','#E0A030','#D9602B','#8C1D2C'],e=O.filter(o=>E.some(x=>x.estado===o));[...new Set(E.map(x=>x.estado))].forEach(s=>{if(!e.includes(s))e.push(s);});
   this.l=e.map(s=>[C[O.indexOf(s)]||'#7A828F',s,String(E.filter(x=>x.estado===s).length)]);return Promise.resolve({pt:E.map(x=>[e.indexOf(x.estado),x.lng,x.lat,x.nombre,'Estado: '+x.estado.toLowerCase()+'.'])});}},
 'x-obras':{t:'Obras y proyectos con ubicación',d:'Obras, estudios y compras públicas que tienen un punto registrado, según su etapa.',n:'No todas las obras tienen ubicación registrada. Una etapa no indica avance físico.',f:'Banco Integrado de Proyectos, SUBDERE y Cuenta Pública 2025.',i:'Municipalidad de Rengo',a:2026,p:'2025 y 2026',c:'Obras con punto',r:'Puntos',l:[],
  carga(){const K=[['marcha','En marcha','#1E7B34'],['recursos','Con recursos asignados','#2F74B0'],['preparacion','En preparación','#E0A030'],['confirmar','Por confirmar','#7A828F'],['terminada','Terminada','#5946A8']];return json('vecinos/obras.json').then(j=>{const o=[];j.obras.forEach(x=>(x.p||[]).forEach(p=>o.push([K.findIndex(k=>k[0]===x.e),p[0],p[1],x.n,(x.d||'')+(x.m?' Monto registrado: '+num(x.m/1e6,1)+' millones de pesos.':'')])));this.l=K.map((k,i)=>[k[2],k[1],String(o.filter(z=>z[0]===i).length)]);return {pt:o};});}}
};
/* escala de un solo tono, cinco tramos con igual cantidad de territorios */
const AZ=['#D6E4F0','#A3C4DF','#6A9CC6','#33709F','#123F66'];
const redondo=(v,i)=>num(v,i[8])+(i[9]==='p'?' %':'');
function indicador(k,uv){const i=PE.ind[k],G=(uv?TERRITORIOS.uv:TERRITORIOS.loc),v=G.map(t=>[t,(PE.t[t.id]||{})[k]]),d=v.filter(x=>x[1]!=null).map(x=>x[1]).sort((a,b)=>a-b);if(d.length<9)return null;
  const cor=[...new Set([1,2,3,4].map(q=>d[Math.floor(d.length*q/5)]))].filter(c=>c>d[0]);if(!cor.length){const z=d.find(x=>x>d[0]);if(z!=null)cor.push(z);}   /* casi todos iguales: dos clases */
  const C=cor.length===4?AZ:AZ.slice(5-cor.length-1),cl=x=>x==null?-1:cor.filter(c=>x>=c).length;
  return {t:i[0]+(uv?', por unidad vecinal':', por localidad'),d:i[0]+' ('+i[1]+'). '+i[6],n:uv?PE.nota_uv+' El límite y el número de cada unidad están por confirmar por la municipalidad.':PE.nota_loc,f:I.fte(i)+'.',i:i[4],a:+(/\d{4}(?!.*\d{4})/.exec(i[5])||[0])[0],p:i[5],c:uv?'21 unidades vecinales':G.length+' localidades',r:uv?'Zonas':'Puntos',est:i[7]==='estimacion',
    l:C.map((c,j)=>[c,(j?redondo(cor[j-1],i)+' o más':!cor.length||cor[0]===d.find(x=>x>d[0])?redondo(d[0],i):'Menos de '+redondo(cor[0],i)),String(d.filter(x=>cl(x)===j).length)]).concat(v.length>d.length?[['#E3E6EA','Sin dato',String(v.length-d.length)]]:[]),
    carga:()=>uv?json('nucleo/unidades-vecinales.geojson').then(g=>({po:g.features.filter(f=>f.properties.id).map(f=>{const t=I.porId(f.properties.id),x=(PE.t[t.id]||{})[k],c=cl(x);return [c<0?C.length:c,I.corto(t),t.c+': '+(x==null?'sin dato':redondo(x,i)+(i[9]==='p'?'':' '+i[1].split(',')[0]))+'.',...f.geometry.coordinates.flat().map(r=>r.flat())];})})):Promise.resolve({pt:v.map(([t,x])=>[cl(x)<0?C.length:cl(x),t.x,t.y,I.corto(t),(x==null?'Sin dato':redondo(x,i)+(i[9]==='p'?'':' '+i[1].split(',')[0]))+'.'])})};
}
function extras(){Object.keys(PE.ind).forEach(k=>{[1,0].forEach(uv=>{const o=indicador(k,uv);if(o)X['i-'+(uv?'uv-':'loc-')+k]=o;});});Object.keys(X).forEach(k=>{X[k].k=k;AT.p[k]=X[k];});}
const G3=m=>m.g!=null;

/* ── mapa: fondo, límite de la comuna, escala, norte, coordenadas y territorio elegido ── */
const FONDO={claro:['Calles, claro','https://tile.openstreetmap.org/{z}/{x}/{y}.png','© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',19,'fclaro'],gris:['Calles, en grises','https://tile.openstreetmap.org/{z}/{x}/{y}.png','© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',19,'fgris'],
 satelite:['Imagen satelital','https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}','Imagen: Esri, Maxar, Earthstar Geographics',18,''],topo:['Topográfico','https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}','Esri, HERE, Garmin, FAO, NOAA, USGS',18,''],
 relieve:['Relieve','https://server.arcgisonline.com/ArcGIS/rest/services/World_Shaded_Relief/MapServer/tile/{z}/{y}/{x}','Relieve: Esri',13,''],nada:['Sin fondo, para imprimir',null,'',19,'']};
let np=0;
function Mapa(caja,o={}){
  const m=L.map(caja,{preferCanvas:true,zoomControl:false,attributionControl:true,maxZoom:18,minZoom:9,zoomSnap:.5,zoomAnimation:!quieto(),fadeAnimation:!quieto()});m.attributionControl.setPrefix('');
  L.control.zoom({position:'topright',zoomInTitle:'Acercar',zoomOutTitle:'Alejar'}).addTo(m);
  /* la escala y el norte los agrega el portal a todos los mapas */
  if(o.coord!==false){const c=el('<output class="at-coord" aria-hidden="true"></output>');caja.appendChild(c);m.on('mousemove',e=>{c.textContent=num(e.latlng.lat,4)+', '+num(e.latlng.lng,4);});m.on('mouseout',()=>{c.textContent='';});}
  let fondo=null;m.fondo=k=>{const f=FONDO[k]||FONDO.claro;if(fondo)fondo.remove();fondo=null;m.kf=FONDO[k]?k:'claro';if(f[1])fondo=L.tileLayer(f[1],{attribution:f[2],maxNativeZoom:f[3],maxZoom:18,crossOrigin:true,className:f[4]}).addTo(m);};m.fondo(o.fondo||'claro');
  m.createPane('lim').style.zIndex=620;m.getPane('lim').style.pointerEvents='none';const rl=L.canvas({pane:'lim'});
  json('rengo-limite.geojson').then(g=>{if(m._container)L.geoJSON(g,{pane:'lim',renderer:rl,interactive:false,style:{color:'#102D4A',weight:2,dashArray:'7 5',fill:false}}).addTo(m);}).catch(()=>{});
  let tr=null;m.territorio=(id,ir)=>{if(tr){tr.remove();tr=null;}const t=I.porId(id);if(!t)return;const s={pane:'lim',renderer:rl,interactive:false,color:'#B42318',weight:3,fill:false};
    if(I.esUV(t))json('nucleo/unidades-vecinales.geojson').then(g=>{if(!m._container)return;const f=g.features.find(x=>x.properties.id===id);if(!f)return;if(tr)tr.remove();tr=L.geoJSON(f,{pane:'lim',renderer:rl,interactive:false,style:s}).addTo(m);if(ir)m.fitBounds(tr.getBounds(),{padding:[30,30],animate:!quieto()});});
    else{tr=L.circle([t.y,t.x],{...s,radius:t.n==='Rengo'?2500:900}).addTo(m);if(ir)m.setView([t.y,t.x],14,{animate:!quieto()});}};
  m.inicio=()=>m.fitBounds(LIM,{animate:false,padding:[4,4]});m.inicio();
  new ResizeObserver(()=>{if(caja.isConnected&&caja.clientWidth)m.invalidateSize({animate:false});}).observe(caja);
  caja.setAttribute('role','region');return m;
}
/* centro denso: las capas urbanas se miran mejor cerca */
const CERCA=/^(mayores|ninez|escolaridad|internet|hacinamiento|mayores_calor|deficit|vivienda_social|barrios|areas_verdes|farmacias|reciclaje|transporte|bencineras|siniestros|aguas_lluvias|limite_urbano|crecimiento|edificios_nuevos|aire|x-colegios|x-espacios)$/;
const encuadre=(m,k)=>CERCA.test(k)?m.setView(RENGO,13,{animate:false}):m.inicio();

const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
/* pone la capa k en el mapa. Devuelve control de opacidad, año, clases visibles y recorte */
async function Capa(map,k){
  const M=AT.p[k];if(!M)throw new Error('capa '+k);
  const D=M.carga?await M.carga():await json('inteligencia/capas/'+k+'.json'),pn='c'+(++np);map.createPane(pn).style.zIndex=410+np%100;const R=L.canvas({pane:pn,padding:.3}),g=L.layerGroup().addTo(map),off=new Set(),it=[];
  const pane=map.getPane(pn),col=c=>(M.l[c]||['#7A828F'])[0];let y=null,ov=null,img=null,ops=1;
  const pop=(l,n,d,c)=>{l.on('click',e=>{L.DomEvent.stopPropagation(e);L.popup({maxWidth:300}).setLatLng(e.latlng).setContent('<p class="at-pp"><strong>'+esc(n)+'</strong>'+(M.l[c]&&M.l[c][1]!==n?'<span>'+esc(M.l[c][1])+'</span>':'')+esc(d||'')+'</p>').openOn(map);});};
  const pon=(l,c,a,n,d)=>{l.k=c;l.y=a;if(n)pop(l,n,d,c);it.push(l);};
  const pares=r=>{const o=[];for(let i=0;i<r.length;i+=2)o.push([r[i+1],r[i]]);return o;};
  (D.po||[]).forEach(p=>pon(L.polygon([p.slice(3).map(pares)],{pane:pn,renderer:R,color:col(p[0]),weight:1,opacity:.9,fillColor:col(p[0]),fillOpacity:.72,smoothFactor:.6}),p[0],null,p[1],p[2]));
  let Z=null;if(D.zc){Z=await json('inteligencia/capas/manzanas.json');D.zc.forEach(([c,i,d])=>pon(L.polygon([Z[i].slice(1).map(pares)],{pane:pn,renderer:R,color:'#fff',weight:.6,fillColor:col(c),fillOpacity:.86,smoothFactor:.6}),c,null,Z[i][0],d));}
  (D.li||[]).forEach(p=>pon(L.polyline(pares(p[3]),{pane:pn,renderer:R,color:col(p[0]),weight:4,opacity:.95}),p[0],null,p[1],p[2]));
  const punto=(la,lo,c,r)=>L.circleMarker([la,lo],{pane:pn,renderer:R,radius:r||7,color:'#fff',weight:1.5,fillColor:col(c),fillOpacity:.95});
  if(!(D.po&&D.pt&&D.po.length>=D.pt.length&&/^(barrios|unidades_vecinales|solares|glaciares)$/.test(k)))(D.pt||[]).forEach(p=>pon(punto(p[2],p[1],p[0],(D.pt.length>150?4:7)),p[0],null,p[3],p[4]));
  (D.p3||[]).forEach(p=>pon(punto(p[2],p[1],p[0],6),p[0],p[3],p[4]||'Accidente',M.l[p[0]][1]+'. '+String(p[5]||'').split('-').reverse().join('-')+'.'));
  (D.q3||[]).forEach(p=>pon(punto(p[1],p[0],p[5],Math.max(3,(p[3]-3)*5)),p[5],null,'Sismo de magnitud '+num(p[3],1),'A '+num(p[2])+' km de profundidad, el '+p[4].split('-').reverse().join('-')+'.'));
  if(D.im)ov=L.imageOverlay('inteligencia/capas/'+D.im.f,[[D.im.b[3],D.im.b[0]],[D.im.b[1],D.im.b[2]]],{pane:pn,crossOrigin:true}).addTo(g);
  if(D.r){img=await new Promise((ok,no)=>{const i=new Image();i.onload=()=>{const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0);ok({c,x,d:x.getImageData(0,0,i.width,i.height)});};i.onerror=no;i.src='inteligencia/capas/'+D.r.f;});}
  const uno=D.s&&D.s.m==='uno',ys=D.s?(D.s.p||D.y||rango(D.s.a,D.s.b)):null;
  function pinta(){
    it.forEach(l=>{const v=!off.has(l.k)&&(y==null||l.y==null||(uno?l.y===y:l.y<=y));if(v!==g.hasLayer(l))v?g.addLayer(l):g.removeLayer(l);});
    if(!img)return;const s=img.d.data,o=img.x.createImageData(img.c.width,img.c.height),q=o.data,T=[];
    for(let v=1;v<64;v++){let c=null,cl=D.lg?D.lg[v-1]:v-1;if(D.cy){c=(D.cy[y]||D.cy[ys[ys.length-1]])[v-1];cl=c?M.l.findIndex(z=>z[0]===c):-1;}else c=D.c?D.c[v-1]:(M.l[v-1]||[])[0];
      if(!c||off.has(cl)||(y!=null&&!D.cy&&D.y&&D.y[v-1]>y))continue;T[v]=hex(c);}
    for(let i=0;i<s.length;i+=4){const t=T[Math.round(s[i]/D.r.e)];if(t){q[i]=t[0];q[i+1]=t[1];q[i+2]=t[2];q[i+3]=225;}}
    const c=document.createElement('canvas');c.width=o.width;c.height=o.height;c.getContext('2d').putImageData(o,0,0);const u=c.toDataURL();
    if(ov)ov.setUrl(u);else ov=L.imageOverlay(u,[[D.r.b[3],D.r.b[0]],[D.r.b[1],D.r.b[2]]],{pane:pn,className:'at-px'}).addTo(g);
  }
  if(uno&&ys)y=null;pinta();
  return {k,M,D,Z,ys,uno,pane,n:it.length,anio(v){y=v==null?null:+v;pinta();},get y(){return y;},ver(c,on){on?off.delete(c):off.add(c);pinta();},opacidad(v){ops=v;pane.style.opacity=v;},quitar(){g.remove();R.remove();pane.remove();},
    cuenta(v){return it.filter(l=>l.y==null||(uno?l.y===v:l.y<=v)).length;}};
}
const rango=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i);

/* ── piezas de interfaz ── */
const leyenda=(M,tog)=>M.l.length?'<ul class="at-ley">'+M.l.map((l,i)=>'<li>'+(tog?'<label><input type="checkbox" checked data-cl="'+i+'">':'<span class="at-lf">')+'<i style="background:'+l[0]+'"></i><span>'+esc(l[1])+'</span>'+(l[2]&&l[2]!=='0'||l[2]==='0'?'<b>'+esc(l[2])+'</b>':'')+(tog?'</label>':'</span>')+'</li>').join('')+'</ul>':'';
const fuente=M=>'<p class="it-fte"><strong>Fuente:</strong> '+(M.u?'<a href="'+esc(M.u)+'" target="_blank" rel="noopener noreferrer">'+esc(M.f)+'</a>':esc(M.f))+(M.est?' Es una estimación, no un registro oficial.':'')+'</p>';
function opciones(sel){const o=(k,t)=>'<option value="'+k+'"'+(k===sel?' selected':'')+'>'+esc(t)+'</option>',gr=(t,l)=>l.length?'<optgroup label="'+esc(t)+'">'+l.map(m=>o(m.k,m.t)).join('')+'</optgroup>':'';
  return AT.g.map((g,i)=>gr(g,AT.m.filter(m=>m.g===i))).join('')+gr('Puntos del portal',Object.values(X).filter(m=>m.k[0]==='x'))+gr('Indicadores por unidad vecinal',Object.values(X).filter(m=>m.k.startsWith('i-uv')))+gr('Indicadores por localidad',Object.values(X).filter(m=>m.k.startsWith('i-loc')));}
const terrSel=(id)=>'<option value="">Toda la comuna</option><optgroup label="Unidades vecinales">'+TERRITORIOS.uv.map(t=>'<option value="'+t.id+'"'+(t.id===id?' selected':'')+'>'+esc(I.corto(t))+' ('+esc(t.c)+')</option>').join('')+'</optgroup><optgroup label="Localidades">'+TERRITORIOS.loc.map(t=>'<option value="'+t.id+'"'+(t.id===id?' selected':'')+'>'+esc(I.corto(t))+'</option>').join('')+'</optgroup>';
const mini=k=>'inteligencia/miniaturas/'+k+'.webp';
const baja=(n,b)=>{const a=document.createElement('a');a.href=b instanceof Blob?URL.createObjectURL(b):b;a.download=n;document.body.appendChild(a);a.click();a.remove();if(b instanceof Blob)setTimeout(()=>URL.revokeObjectURL(a.href),5000);};

/* ── exportar a imagen: junta lo que se ve en el mapa y le agrega título, leyenda, fuente, fecha, escala y norte ── */
async function imagen(maps,capas,titulo){
  const S=2,w=maps.map(m=>m._container.clientWidth),h=Math.max(...maps.map(m=>m._container.clientHeight)),W=Math.max(900,w.reduce((a,b)=>a+b,0)+12*(maps.length-1)),c=document.createElement('canvas'),x=c.getContext('2d');
  const F=(s,b)=>(b?'600 ':'')+s+'px "Instrument Sans",Arial,sans-serif';await document.fonts.ready;
  const corta=(t,a)=>{const o=[];let l='';String(t).split(' ').forEach(p=>{if(x.measureText(l+' '+p).width>a&&l){o.push(l);l=p;}else l=l?l+' '+p:p;});if(l)o.push(l);return o;};
  x.font=F(13);const col=(W-48-24*(capas.length-1))/capas.length,ley=capas.map(q=>({t:q.M.t+(q.y!=null?', '+q.y:''),l:q.M.l,f:corta('Fuente: '+q.M.f+' '+q.M.p.replace(/^./,z=>z.toUpperCase())+'.',col),n:corta(q.M.n,col)}));
  const alto=q=>26+Math.ceil(q.l.length/(col>420?2:1))*22+(q.f.length+q.n.length)*18+10,LH=Math.max(...ley.map(alto)),T=64,H=T+h+LH+58;c.width=W*S;c.height=H*S;x.scale(S,S);x.fillStyle='#fff';x.fillRect(0,0,W,H);
  x.fillStyle='#102D4A';x.font=F(22,1);x.fillText(titulo,24,40);let X0=0;
  for(const m of maps){const B=m._container.getBoundingClientRect();x.save();x.beginPath();x.rect(X0,T,B.width,B.height);x.clip();x.fillStyle='#EEF2F6';x.fillRect(X0,T,B.width,B.height);
    const el=[...m._container.querySelectorAll('.leaflet-tile-loaded,.leaflet-image-layer,canvas')].map(e=>({e,z:+getComputedStyle(e.closest('.leaflet-pane:not(.leaflet-map-pane):not(.leaflet-tile-pane .leaflet-layer)')||e).zIndex||200})).sort((a,b)=>a.z-b.z);
    for(const {e} of el){const r=e.getBoundingClientRect(),p=e.closest('.leaflet-pane');if(!r.width)continue;x.save();x.globalAlpha=+(p.style.opacity||1);const cp=p.dataset.cx;if(cp!=null){x.beginPath();x.rect(X0+ +cp,T,B.width,B.height);x.clip();}
      if(e.classList.contains('at-px'))x.imageSmoothingEnabled=false;const f=getComputedStyle(e.closest('.fclaro,.fgris')||e).filter;if(f&&f!=='none'&&'filter' in x)x.filter=f;try{x.drawImage(e,X0+r.left-B.left,T+r.top-B.top,r.width,r.height);}catch(_){}x.restore();}
    x.restore();
    const cen=m.getCenter(),mpp=40075016.7*Math.cos(cen.lat*Math.PI/180)/(256*2**m.getZoom()),max=mpp*140,b=10**Math.floor(Math.log10(max)),d=[5,3,2,1].map(q=>q*b).find(q=>q<=max),wpx=d/mpp;
    x.fillStyle='rgba(255,255,255,.9)';x.fillRect(X0+12,T+h-38,wpx+16,28);x.strokeStyle='#102D4A';x.lineWidth=2;x.beginPath();x.moveTo(X0+20,T+h-22);x.lineTo(X0+20,T+h-16);x.lineTo(X0+20+wpx,T+h-16);x.lineTo(X0+20+wpx,T+h-22);x.stroke();x.fillStyle='#102D4A';x.font=F(12);x.fillText(d>=1000?num(d/1000)+' km':d+' m',X0+24,T+h-22);
    x.fillStyle='rgba(255,255,255,.9)';x.fillRect(X0+B.width-40,T+10,30,42);x.fillStyle='#102D4A';x.beginPath();x.moveTo(X0+B.width-25,T+14);x.lineTo(X0+B.width-18,T+34);x.lineTo(X0+B.width-25,T+30);x.lineTo(X0+B.width-32,T+34);x.fill();x.font=F(11,1);x.fillText('N',X0+B.width-29,T+48);X0+=B.width+12;}
  ley.forEach((q,i)=>{const X1=24+i*(col+24);let y=T+h+26;x.fillStyle='#14243A';x.font=F(15,1);x.fillText(q.t,X1,y);y+=22;const n2=col>420?2:1;q.l.forEach((l,j)=>{const xx=X1+(j%n2)*(col/n2),yy=y+Math.floor(j/n2)*22;x.fillStyle=l[0];x.fillRect(xx,yy-11,14,14);x.strokeStyle='#7C8BA1';x.lineWidth=.5;x.strokeRect(xx,yy-11,14,14);x.fillStyle='#14243A';x.font=F(13);x.fillText(l[1]+(l[2]?': '+l[2]:''),xx+20,yy);});y+=Math.ceil(q.l.length/n2)*22;x.fillStyle='#475569';x.font=F(13);q.f.concat(q.n).forEach(t=>{x.fillText(t,X1,y);y+=18;});});
  x.fillStyle='#475569';x.font=F(12);const at=[...new Set(maps.map(m=>(FONDO[m.kf]||[])[2].replace(/<[^>]+>/g,'')).filter(Boolean))].join(', ');corta('Portal PLADECO, Municipalidad de Rengo. Generado el '+new Date().toLocaleDateString('es-CL')+' desde la plataforma. Mapa referencial, sin firma ni aprobación municipal.'+(at?' Fondo: '+at+'.':''),W-48).forEach((t,i)=>x.fillText(t,24,H-30+i*16));
  return new Promise(ok=>c.toBlob(ok,'image/png'));
}
const slug=s=>norm(s).replace(/ /g,'-').slice(0,60);
function geojson(q){const f=[],cl=c=>(q.M.l[c]||[])[1]||'',D=q.D,pa=r=>{const o=[];for(let i=0;i<r.length;i+=2)o.push([r[i],r[i+1]]);return o;},ad=(g,n,c,d,y)=>f.push({type:'Feature',properties:{nombre:n,clase:cl(c),detalle:d,...(y?{anio:y}:{})},geometry:g});
  const cie=r=>{const a=pa(r);if(String(a[0])!==String(a[a.length-1]))a.push(a[0]);return [a];};(D.zc||[]).forEach(([c,i,d])=>ad({type:'MultiPolygon',coordinates:q.Z[i].slice(1).map(cie)},q.Z[i][0],c,d));(D.po||[]).forEach(p=>ad({type:'MultiPolygon',coordinates:p.slice(3).map(cie)},p[1],p[0],p[2]));(D.li||[]).forEach(p=>ad({type:'LineString',coordinates:pa(p[3])},p[1],p[0],p[2]));(D.pt||[]).forEach(p=>ad({type:'Point',coordinates:[p[1],p[2]]},p[3],p[0],p[4]));(D.p3||[]).forEach(p=>ad({type:'Point',coordinates:[p[1],p[2]]},p[4],p[0],p[5],p[3]));(D.q3||[]).forEach(p=>ad({type:'Point',coordinates:[p[0],p[1]]},'Magnitud '+p[3],p[5],p[2]+' km de profundidad, '+p[4]));
  return {type:'FeatureCollection',titulo:q.M.t,fuente:q.M.f,periodo:q.M.p,limites:q.M.n,generado:new Date().toISOString().slice(0,10),features:f};}

/* ══ galería y visor ══ */
async function atlas_mapas(c,sub){
  await base();const E={q:'',g:'',i:'',a:'',c:'',o:'tema',f:false,v:'g'};let vis=null;
  c.innerHTML='<div class="at-gal"></div><div class="at-vis" hidden></div>';const ga=$(c,'.at-gal'),vi=$(c,'.at-vis');
  const uni=(f)=>[...new Set(AT.m.map(f))].filter(Boolean),op=(l,t)=>'<option value="">'+t+'</option>'+l.map(x=>Array.isArray(x)?'<option value="'+x[0]+'">'+esc(x[1])+'</option>':'<option>'+esc(x)+'</option>').join('');
  ga.innerHTML='<div class="it-fila at-fil"><div class="it-c at-bus"><label for="atQ">Buscar un mapa</label><input type="search" id="atQ" placeholder="Agua, colegios, riesgo…" autocomplete="off"></div>'
   +'<div class="it-c"><label for="atG">Tema</label><select id="atG" data-e="g">'+op(AT.g.map((g,i)=>[i,g]),'Todos')+'</select></div><div class="it-c"><label for="atI">Institución</label><select id="atI" data-e="i">'+op(uni(m=>m.i).sort((a,b)=>a.localeCompare(b,'es')),'Todas')+'</select></div>'
   +'<div class="it-c"><label for="atA">Año del dato más nuevo</label><select id="atA" data-e="a">'+op(uni(m=>m.a).sort((a,b)=>b-a).concat(AT.m.some(m=>!m.a)?[['0','Sin fecha declarada']]:[]),'Todos')+'</select></div><div class="it-c"><label for="atC">Cobertura</label><select id="atC" data-e="c">'+op(uni(m=>m.c),'Todas')+'</select></div>'
   +'<div class="it-c"><label for="atO">Orden</label><select id="atO" data-e="o"><option value="tema">Por tema</option><option value="az">De la A a la Z</option><option value="nuevo">Lo más actual primero</option></select></div></div>'
   +'<div class="at-bar"><p role="status" class="at-n"></p><button type="button" class="it-b2" data-x="f" aria-pressed="false">'+ico('star')+'Guardados</button><button type="button" class="it-b2" data-x="v" aria-pressed="false">Ver como lista</button></div><div class="at-lista"></div>'
   +'<p class="it-fte">Las imágenes son capturas de la <a href="#rengo-3d">maqueta 3D de Rengo</a>. Cada mapa indica su fuente al abrirlo.</p>';
  const tarjeta=m=>'<li class="at-t"><a href="#atlas-mapas/'+m.k+'" class="at-ti"><img src="'+mini(m.k)+'" width="480" height="320" loading="lazy" decoding="async" alt=""><strong>'+esc(m.t)+'</strong></a><p class="at-td">'+esc(m.d)+'</p><p class="at-tm">'+esc(m.i)+', '+esc(m.p.toLowerCase())+'. '+esc(m.r)+', '+esc(m.c.toLowerCase())+'.</p><div class="at-tb"><button type="button" data-fav="'+m.k+'" aria-pressed="'+I.tiene('mapas',m.k)+'" aria-label="Guardar el mapa '+esc(m.t)+'">'+ico(I.tiene('mapas',m.k)?'star-fill':'star')+'</button><button type="button" data-com="'+m.k+'" aria-label="Compartir el mapa '+esc(m.t)+'">'+ico('send')+'</button><a href="#atlas-comparar/'+m.k+'">Comparar</a></div></li>';
  function lista(){
    const n=norm(E.q).split(' ').filter(Boolean);let l=AT.m.filter(m=>(!n.length||n.every(w=>norm([m.t,m.d,m.i,AT.g[m.g],m.l.map(x=>x[1]).join(' ')].join(' ')).includes(w.length>4?w.replace(/e?s$/,''):w)))&&(E.g===''||m.g===+E.g)&&(!E.i||m.i===E.i)&&(E.a===''||m.a===+E.a)&&(!E.c||m.c===E.c)&&(!E.f||I.tiene('mapas',m.k)));
    if(E.o==='az')l.sort((a,b)=>a.t.localeCompare(b.t,'es'));if(E.o==='nuevo')l.sort((a,b)=>b.a-a.a);
    $(ga,'.at-n').textContent=l.length===1?'1 mapa':l.length+' mapas';const L_=$(ga,'.at-lista'),u=x=>'<ul class="at-g'+(E.v==='l'?' lista':'')+'">'+x.map(tarjeta).join('')+'</ul>';
    L_.innerHTML=!l.length?'<p class="it-n">'+(E.f?'Todavía no guardas mapas. Usa la estrella de cada mapa para dejarlos aquí.':'Ningún mapa coincide. Prueba con otra palabra o quita un filtro.')+'</p>':E.o==='tema'&&E.g===''?AT.g.map((g,i)=>{const x=l.filter(m=>m.g===i);return x.length?'<h3>'+esc(g)+'</h3>'+u(x):'';}).join(''):u(l);
  }
  ga.addEventListener('input',e=>{if(e.target.id==='atQ'){E.q=e.target.value;lista();}else if(e.target.dataset.e){E[e.target.dataset.e]=e.target.value;lista();}});
  ga.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.x==='f'){E.f=!E.f;b.setAttribute('aria-pressed',E.f);lista();}else if(b.dataset.x==='v'){E.v=E.v==='g'?'l':'g';b.setAttribute('aria-pressed',E.v==='l');lista();}else if(b.dataset.fav){const m=AT.p[b.dataset.fav],p=I.alternar('mapas',{id:m.k,t:m.t});b.setAttribute('aria-pressed',p);b.innerHTML=ico(p?'star-fill':'star');}else if(b.dataset.com)I.compartir(AT.p[b.dataset.com].t,location.origin+I.dir('','#atlas-mapas/'+b.dataset.com));});
  lista();
  /* visor */
  let q=null,m=null,turno=0;
  function arma(){
    vi.innerHTML='<div class="at-v" data-pantalla><aside class="at-pan" id="atPan"><div class="at-pan-s"><div class="it-c"><label for="atK">Mapa</label><select id="atK">'+opciones()+'</select></div><div class="at-inf"></div><div class="it-c at-anio" hidden><label for="atY">Año: <output id="atYo"></output></label><input type="range" id="atY"></div>'
     +'<div class="it-c"><label for="atT">Territorio</label><select id="atT">'+terrSel(MiTerritorio.actual())+'</select></div><div class="it-c"><label for="atF">Fondo</label><select id="atF">'+Object.keys(FONDO).map(k=>'<option value="'+k+'">'+FONDO[k][0]+'</option>').join('')+'</select></div><div class="it-c"><label for="atOp">Opacidad del mapa: <output id="atOpo">100 %</output></label><input type="range" id="atOp" min="10" max="100" value="100"></div><div class="at-fu"></div></div></aside>'
     +'<div class="at-mz"><div class="at-top"><a class="it-b2" href="#atlas-mapas">'+ico('chev-l')+'Todos los mapas</a><button type="button" class="it-b2" data-v="panel" aria-expanded="true" aria-controls="atPan">Leyenda y capas</button><span class="at-esp"></span><button type="button" class="it-b2" data-v="fav" aria-pressed="false">'+ico('star')+'<span>Guardar</span></button><button type="button" class="it-b2" data-v="com">'+ico('send')+'<span>Compartir</span></button><a class="it-b2" data-v="cmp">'+ico('scale')+'<span>Comparar</span></a><a class="it-b2" data-v="3d" target="_blank" rel="noopener">'+ico('mountain')+'<span>Ver en 3D</span></a><button type="button" class="it-b2" data-v="png">'+ico('image')+'<span>Imagen</span></button><button type="button" class="it-b2" data-v="geo">'+ico('download')+'<span>GeoJSON</span></button><button type="button" class="it-b2" data-v="ini">'+ico('cycle')+'<span>Restablecer</span></button></div><div class="at-m" id="atM" aria-label="Mapa"></div></div></div>';
    m=Mapa($(vi,'#atM'));if(innerWidth<800)panel(false);
    let mv;m.on('moveend',()=>{clearTimeout(mv);mv=setTimeout(estado,300);});
    m.on('click',async e=>{const d=await json('nucleo/unidades-vecinales.geojson').catch(()=>null);if(!d)return;const en=(p,r)=>{let k=false;for(let i=0,j=r.length-1;i<r.length;j=i++)if((r[i][1]>p[1])!==(r[j][1]>p[1])&&p[0]<(r[j][0]-r[i][0])*(p[1]-r[i][1])/(r[j][1]-r[i][1])+r[i][0])k=!k;return k;};const f=d.features.find(f=>f.properties.id&&f.geometry.coordinates.some(g=>en([e.latlng.lng,e.latlng.lat],g[0])));if(!f)return;const t=I.porId(f.properties.id);L.popup().setLatLng(e.latlng).setContent('<p class="at-pp"><strong>'+esc(I.corto(t))+'</strong><span>'+esc(t.c)+', límite por confirmar</span><a href="#ficha-territorio/'+t.id+'">Ver su ficha</a></p>').openOn(m);});
    vi.addEventListener('change',e=>{const t=e.target;if(t.id==='atK')abre(t.value);else if(t.id==='atT'){MiTerritorio.poner(t.value);m.territorio(t.value,true);if(!t.value)m.inicio();}else if(t.id==='atF'){m.fondo(t.value);estado();}else if(t.dataset.cl)q.ver(+t.dataset.cl,t.checked);});
    vi.addEventListener('input',e=>{const t=e.target;if(t.id==='atOp'){q.opacidad(t.value/100);$(vi,'#atOpo').textContent=t.value+' %';}else if(t.id==='atY'){pon(+t.value);estado();}});
    vi.addEventListener('click',async e=>{const b=e.target.closest('[data-v]');if(!b)return;const v=b.dataset.v;
      if(v==='panel')panel($(vi,'.at-v').classList.contains('sinpan'));else if(v==='ini'){m.closePopup();encuadre(m,q.k);$(vi,'#atOp').value=100;q.opacidad(1);$(vi,'#atOpo').textContent='100 %';$$(vi,'[data-cl]').forEach(x=>{if(!x.checked){x.checked=true;q.ver(+x.dataset.cl,true);}});}
      else if(v==='fav'){const p=I.alternar('mapas',{id:q.k,t:q.M.t});marca(p);}else if(v==='com')I.compartir(q.M.t);
      else if(v==='png'){b.disabled=true;try{baja('mapa-'+slug(q.M.t)+'.png',await imagen([m],[q],q.M.t));}catch(_){I.aviso('No se pudo crear la imagen. Prueba con el fondo «Sin fondo, para imprimir».','warning');}b.disabled=false;}
      else if(v==='geo')baja(slug(q.M.t)+'.geojson',new Blob([JSON.stringify(geojson(q))],{type:'application/geo+json'}));});
    document.addEventListener('miterritorio',e=>{if(m&&vi.getClientRects().length){$(vi,'#atT').value=e.detail.id;m.territorio(e.detail.id,true);}});
  }
  const panel=on=>{$(vi,'.at-v').classList.toggle('sinpan',!on);$(vi,'[data-v="panel"]').setAttribute('aria-expanded',on);};
  const marca=p=>{const b=$(vi,'[data-v="fav"]');b.setAttribute('aria-pressed',p);b.innerHTML=ico(p?'star-fill':'star')+'<span>'+(p?'Guardado':'Guardar')+'</span>';};
  const pon=i=>{q.anio(q.ys[i]);const j=q.D.y?q.D.y.indexOf(q.ys[i]):-1;$(vi,'#atYo').textContent=q.D.yn&&j>=0&&!/^(ya|entre)/.test(q.D.yn[j])?q.D.yn[j]:q.ys[i];};
  function estado(){if(!vi.getClientRects().length||!q)return;const z=m.getCenter();I.url('atlas-mapas',q.k+'/z='+m.getZoom()+','+z.lat.toFixed(4)+','+z.lng.toFixed(4)+(q.y!=null?'&y='+q.y:'')+(m.kf!=='claro'?'&f='+m.kf:''));}
  async function abre(k,p){
    const yo=++turno;ga.hidden=true;vi.hidden=false;if(!m)arma();const M=AT.p[k];$(vi,'.at-m').classList.add('cargando');$(vi,'#atK').value=k;let n;
    try{n=await Capa(m,k);}catch(e){if(window.console)console.error(e);I.aviso('No se pudo cargar este mapa. Revisa tu conexión e inténtalo de nuevo.','warning');$(vi,'.at-m').classList.remove('cargando');return;}
    if(yo!==turno){n.quitar();return;}if(q)q.quitar();m.closePopup();q=n;$(vi,'.at-m').classList.remove('cargando');$(vi,'#atM').setAttribute('aria-label','Mapa: '+M.t);
    $(vi,'.at-inf').innerHTML='<h3>'+esc(M.t)+'</h3><p>'+esc(M.d)+'</p>'+leyenda(M,true);$(vi,'.at-fu').innerHTML='<p class="it-fte"><strong>Qué no muestra.</strong> '+esc(M.n)+'</p>'+fuente(M)+'<p class="it-fte"><strong>Fecha:</strong> '+esc(M.p)+'. <strong>Cobertura:</strong> '+esc(M.c)+'.'+(M.lic?' <strong>Licencia:</strong> '+esc(M.lic)+'.':'')+'</p>';
    const a=$(vi,'.at-anio');a.hidden=!q.ys;if(q.ys){const r=$(vi,'#atY');r.min=0;r.max=q.ys.length-1;const i=p&&p.y?Math.max(0,q.ys.indexOf(+p.y)):q.ys.length-1;r.value=i;pon(i);}
    $(vi,'#atOp').value=100;$(vi,'#atOpo').textContent='100 %';marca(I.tiene('mapas',k));$(vi,'[data-v="cmp"]').href='#atlas-comparar/'+k;const d3=$(vi,'[data-v="3d"]');d3.hidden=!G3(M);d3.href='07_Maqueta_3D/maqueta_3d_rengo.html#mapa='+k;$(vi,'[data-v="geo"]').hidden=!q.n;
    if(p&&p.f&&FONDO[p.f]){m.fondo(p.f);$(vi,'#atF').value=p.f;}const z=p&&p.z?p.z.split(',').map(Number):null;m.invalidateSize({animate:false});const tt=MiTerritorio.actual();
    if(z&&z.length===3&&z.every(isFinite))m.setView([z[1],z[2]],z[0],{animate:false});else encuadre(m,k);m.territorio(tt,!z&&!!tt);estado();I.refrescar();
  }
  function ruta(s){const [k,r]=String(s||'').split('/');if(!k||!AT.p[k]){vi.hidden=true;ga.hidden=false;turno++;if(k)I.aviso('Ese mapa no está disponible: no hay datos suficientes para dibujarlo. Aquí están los demás.','info');return;}const p={};(r||'').split('&').forEach(z=>{const i=z.indexOf('=');if(i>0)p[z.slice(0,i)]=z.slice(i+1);});abre(k,p);}
  I.alCambiar('atlas-mapas',ruta);window.addEventListener('hashchange',e=>{if(/#(atlas\/)?(atlas-)?mapas$/.test(e.newURL))ruta('');});
  ruta(sub);
}

/* ══ comparador ══ */
const PARES=[['i-uv-icp','i-loc-ninv','Vulnerabilidad e inversión histórica'],['mayores','salud','Personas mayores y centros de salud'],['ninez','areas_verdes','Niñas, niños y áreas verdes'],['siniestros','x-colegios','Accidentes de tránsito y colegios'],['calor','cobertura','Calor del suelo y vegetación'],['crecimiento','salud','Crecimiento de la ciudad y servicios de salud'],['inundacion_2023','caminos','Zonas con agua en 2023 y caminos'],['i-uv-per','transporte','Población y paraderos'],['crecimiento','limite_urbano','Crecimiento medido por satélite y límite urbano'],['puntos_criticos','aguas_lluvias','Puntos críticos de invierno y sumideros'],['hacinamiento','x-obras','Hacinamiento y obras con ubicación']];
function avisos(A,B){
  const o=[],uni=M=>/^i-uv/.test(M.k)?'unidades vecinales':/^i-loc/.test(M.k)?'localidades censales':M.r==='Imagen de satélite'?'celdas de una imagen de satélite':M.v==='censo'?'manzanas y sectores del Censo':M.r==='Puntos'?'puntos':M.r==='Líneas'?'líneas':'zonas propias de la fuente',a=uni(A),b=uni(B);
  if(a!==b)o.push('Usan unidades distintas: '+a+' y '+b+'. Compara dónde está cada cosa, no sus cantidades.');
  if(!A.a||!B.a)o.push('Al menos uno no declara su fecha.');else if(Math.abs(A.a-B.a)>2)o.push('Son de fechas distintas: '+A.p+' y '+B.p+'.');
  if(A.c!==B.c)o.push('Cubren áreas distintas: '+A.c.toLowerCase()+' y '+B.c.toLowerCase()+'.');
  if([A,B].some(M=>M.est||M.r==='Imagen de satélite'))o.push('Al menos uno es una estimación hecha con imágenes de satélite.');
  if((A.k==='crecimiento'&&B.k==='limite_urbano')||(B.k==='crecimiento'&&A.k==='limite_urbano'))o.push('Uno mide lo construido por celdas de 30 metros y el otro el área que el ministerio reconoció como urbana: sus hectáreas no se comparan.');
  return o;
}
async function atlas_comparar(c,sub){
  await base();const MD={dos:'Lado a lado',linea:'Deslizador',encima:'Superpuestos',alterna:'Alternar'};let A='mayores',B='salud',md=innerWidth<700?'linea':'dos',M1,M2,qa,qb,turno=0,cx=.5,lock=false;
  c.innerHTML='<div class="it-fila cp-sel"><div class="it-c"><label for="cpP">Comparaciones sugeridas</label><select id="cpP"><option value="">Elige una</option>'+PARES.map((p,i)=>'<option value="'+i+'">'+esc(p[2])+'</option>').join('')+'</select></div>'
   +'<div class="it-c"><label for="cpA">Primer mapa</label><select id="cpA">'+opciones()+'</select></div><div class="it-c"><label for="cpB">Segundo mapa</label><select id="cpB">'+opciones()+'</select></div><button type="button" class="it-b2" data-c="cambia">Intercambiar</button><div class="it-c"><label for="cpT">Territorio</label><select id="cpT">'+terrSel(MiTerritorio.actual())+'</select></div></div>'
   +'<div class="at-top" role="group" aria-label="Forma de comparar">'+Object.keys(MD).map(k=>'<button type="button" class="it-b2" data-m="'+k+'">'+MD[k]+'</button>').join('')+'<span class="at-esp"></span><button type="button" class="it-b2" data-c="fav">'+ico('star')+'<span>Guardar</span></button><button type="button" class="it-b2" data-c="com">'+ico('send')+'<span>Compartir</span></button><button type="button" class="it-b2" data-c="png">'+ico('image')+'<span>Imagen</span></button><button type="button" class="it-b2" data-c="ini">'+ico('cycle')+'<span>Restablecer</span></button></div>'
   +'<div class="cp-z" data-pantalla><div class="cp-m" id="cp1" aria-label="Primer mapa"></div><div class="cp-m" id="cp2" aria-label="Segundo mapa"></div><input type="range" class="cp-linea" min="0" max="100" value="50" aria-label="Posición del deslizador entre los dos mapas"><div class="cp-raya" aria-hidden="true"></div></div>'
   +'<div class="cp-op" hidden><label for="cpO">Transparencia del segundo mapa: <output id="cpOo">50 %</output></label><input type="range" id="cpO" min="0" max="100" value="50"></div><div class="cp-al" hidden><button type="button" class="it-b" data-c="alt"></button></div><div class="it-av cp-av" role="note"></div><div class="cp-ley"></div>';
  M1=Mapa($(c,'#cp1'));M2=Mapa($(c,'#cp2'),{coord:false});
  const sig=(a,b)=>a.on('move',()=>{if(lock||md!=='dos')return;lock=true;b.setView(a.getCenter(),a.getZoom(),{animate:false});lock=false;});sig(M1,M2);sig(M2,M1);
  function corte(){if(md!=='linea'||!qb)return;const p=qb.pane,s=M1.getSize(),nw=M1.containerPointToLayerPoint([0,0]),x=s.x*cx;p.style.clip='rect('+nw.y+'px,'+(nw.x+s.x)+'px,'+(nw.y+s.y)+'px,'+(nw.x+x)+'px)';p.dataset.cx=x;$(c,'.cp-raya').style.left=(cx*100)+'%';}
  M1.on('move zoom resize',corte);
  let alt=false;function alterna(){qa.pane.style.display=alt?'none':'';qb.pane.style.display=alt?'':'none';$(c,'[data-c="alt"]').textContent='Ver: '+(alt?qa.M.t:qb.M.t);}
  async function pinta(cen){
    const yo=++turno,mb=md==='dos'?M2:M1,z=$(c,'.cp-z');z.dataset.md=md;$$(c,'[data-m]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===md));$(c,'#cpA').value=A;$(c,'#cpB').value=B;$(c,'.cp-op').hidden=md!=='encima';$(c,'.cp-al').hidden=md!=='alterna';
    z.classList.add('cargando');M1.invalidateSize({animate:false});M2.invalidateSize({animate:false});let a,b;
    try{a=await Capa(M1,A);b=await Capa(mb,B);}catch(e){z.classList.remove('cargando');I.aviso('No se pudo cargar la comparación. Revisa tu conexión.','warning');return;}
    if(yo!==turno){a.quitar();b.quitar();return;}if(qa)qa.quitar();if(qb)qb.quitar();qa=a;qb=b;z.classList.remove('cargando');
    [qa,qb].forEach(q=>{if(q.ys)q.anio(q.ys[q.ys.length-1]);});if(md==='encima')qb.opacidad(1-$(c,'#cpO').value/100);if(md==='alterna'){alt=false;alterna();}corte();
    const av=avisos(qa.M,qb.M);$(c,'.cp-av').innerHTML='<strong>Antes de comparar.</strong> '+(av.length?av.map(esc).join(' '):'Los dos usan la misma unidad y fechas cercanas.')+' Que dos cosas estén en el mismo lugar no prueba que una cause la otra.';
    $(c,'.cp-ley').innerHTML=[qa,qb].map((q,i)=>'<section><h3>'+(i?'Segundo mapa: ':'Primer mapa: ')+esc(q.M.t)+(q.y!=null?', '+q.y:'')+'</h3><p>'+esc(q.M.d)+'</p>'+leyenda(q.M)+'<p class="it-fte">'+esc(q.M.n)+'</p>'+fuente(q.M)+'<p class="it-fte"><strong>Fecha:</strong> '+esc(q.M.p)+'.</p></section>').join('');
    if(cen){CERCA.test(A)||CERCA.test(B)?M1.setView(RENGO,13,{animate:false}):M1.inicio();const t=MiTerritorio.actual();[M1,M2].forEach(m=>m.territorio(t,!!t));}
    M2.setView(M1.getCenter(),M1.getZoom(),{animate:false});I.url('atlas-comparar',A+'/'+B+'/'+md);const p=I.tiene('comparaciones',A+'/'+B);$(c,'[data-c="fav"]').setAttribute('aria-pressed',p);I.refrescar();
  }
  c.addEventListener('change',e=>{const t=e.target;if(t.id==='cpP'&&t.value!==''){[A,B]=PARES[t.value];pinta(true);}else if(t.id==='cpA'){A=t.value;pinta();}else if(t.id==='cpB'){B=t.value;pinta();}else if(t.id==='cpT')MiTerritorio.poner(t.value);});
  c.addEventListener('input',e=>{const t=e.target;if(t.classList.contains('cp-linea')){cx=t.value/100;corte();}else if(t.id==='cpO'){$(c,'#cpOo').textContent=t.value+' %';qb.opacidad(1-t.value/100);}});
  c.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.m){md=b.dataset.m;pinta();return;}const k=b.dataset.c;
    if(k==='cambia'){[A,B]=[B,A];pinta();}else if(k==='alt'){alt=!alt;alterna();}else if(k==='ini'){$(c,'.cp-linea').value=50;cx=.5;$(c,'#cpO').value=50;$(c,'#cpOo').textContent='50 %';pinta(true);}else if(k==='com')I.compartir(qa.M.t+' y '+qb.M.t);
    else if(k==='fav')b.setAttribute('aria-pressed',I.alternar('comparaciones',{id:A+'/'+B,t:qa.M.t+' y '+qb.M.t}));
    else if(k==='png'){b.disabled=true;try{baja('comparacion-de-mapas.png',await imagen(md==='dos'?[M1,M2]:[M1],[qa,qb],qa.M.t+' y '+qb.M.t));}catch(_){I.aviso('No se pudo crear la imagen.','warning');}b.disabled=false;}});
  document.addEventListener('miterritorio',e=>{$(c,'#cpT').value=e.detail.id;[M1,M2].forEach(m=>m.territorio(e.detail.id,true));});
  function ruta(s,ini){const p=String(s||'').split('/');if(AT.p[p[0]]){A=p[0];if(p[1]&&AT.p[p[1]])B=p[1];else if(B===A)B=A==='salud'?'mayores':'salud';if(MD[p[2]])md=p[2];pinta(true);}else if(ini)pinta(true);}
  I.alCambiar('atlas-comparar',s=>ruta(s,false));ruta(sub,true);
}

/* ══ a través del tiempo ══ */
const TIE=[['crecimiento','Crecimiento de la ciudad'],['limite_urbano','Límite urbano medido por el ministerio'],['edificios_nuevos','Edificios nuevos'],['arboles','Pérdida de árboles'],['luces','Luces de noche'],['siniestros','Accidentes con personas heridas'],['inversion','Proyectos de inversión pública'],['poblacion','Población en los censos']];
const NOT={limite_urbano:'<strong>Cambió lo que se mide.</strong> En 1993 solo se midió la ciudad de Rengo. Las otras localidades se sumaron después, así que un color nuevo puede ser un lugar que recién se empezó a medir. El límite de 2002 y el de 2006 es el mismo.',luces:'<strong>Cambió el método.</strong> La fuente procesó de otra forma 2014 y 2024. Entre medio no hay años cargados.',arboles:'<strong>Cuidado al comparar.</strong> La fuente mejoró su detección desde 2011: los años anteriores y posteriores no son iguales.',edificios_nuevos:'<strong>Años con dato:</strong> 2016, 2018, 2019, 2021 y 2023. Los demás no tienen registro.',inversion:'<strong>Qué significa el año.</strong> Es la primera solicitud de recursos registrada de cada proyecto, no el año en que se construyó. Solo aparecen los proyectos cuyo nombre identifica una localidad.',crecimiento:'<strong>Qué incluye.</strong> El primer año reúne todo lo construido hasta 1985.',poblacion:'<strong>Solo años de censo.</strong> Entre un censo y otro no se estiman valores.'};
async function atlas_tiempo(c,sub){
  await base();const [PI,PB]=await Promise.all([json('prioridad-inversion.json'),json('inteligencia/censos.json')]);let k='crecimiento',i=0,j=0,dos=false,vel=1200,t=null,m1,m2,q1,q2,turno=0,ys=[],b=[],lock=false,ci=[];
  c.innerHTML='<div class="at-top" role="group" aria-label="Tema">'+TIE.map(x=>'<button type="button" class="it-b2" data-k="'+x[0]+'">'+x[1]+'</button>').join('')+'</div><div class="ti-cab"><p class="ti-y" aria-live="polite"></p><p class="ti-d"></p></div>'
   +'<div class="ti-ctl"><button type="button" class="it-b2" data-t="ant" aria-label="Año anterior">'+ico('chev-l')+'</button><button type="button" class="it-b" data-t="play">Reproducir</button><button type="button" class="it-b2" data-t="sig" aria-label="Año siguiente">'+ico('chev-r')+'</button><div class="ti-r"><input type="range" id="tiR" aria-label="Año"><div class="ti-m" aria-hidden="true"></div></div><div class="it-c"><label for="tiV">Velocidad</label><select id="tiV"><option value="2200">Lenta</option><option value="1200" selected>Normal</option><option value="600">Rápida</option></select></div><label class="it-chk"><input type="checkbox" id="ti2"> Comparar con</label><select id="tiB" aria-label="Año para comparar" hidden></select><button type="button" class="it-b2" data-t="png">'+ico('image')+'Imagen</button><button type="button" class="it-b2" data-t="com">'+ico('send')+'Compartir</button></div>'
   +'<div class="cp-z" data-md="uno"><div class="cp-m" id="ti1m" aria-label="Mapa del año elegido"></div><div class="cp-m" id="ti2m" aria-label="Mapa del año de comparación"></div></div><div class="ti-b"></div><div class="it-av ti-n"></div><div class="ti-l"></div>';
  m1=Mapa($(c,'#ti1m'));m2=Mapa($(c,'#ti2m'),{coord:false});[[m1,m2],[m2,m1]].forEach(([a,b])=>a.on('move',()=>{if(lock||!dos)return;lock=true;b.setView(a.getCenter(),a.getZoom(),{animate:false});lock=false;}));
  const Y=()=>ys[i],serie=y=>{const z=b.find(x=>+x[0]===+y);return z?z[1]:null;};
  function circulos(m,y){const g=L.layerGroup().addTo(m),N={};PI.proyectos.filter(p=>p.l&&p.a0<=y).forEach(p=>{(N[p.l]=N[p.l]||[]).push(p);});Object.keys(N).forEach(l=>{const t=TERRITORIOS.loc.find(z=>norm(z.n)===norm(l));if(!t)return;const n=N[l].length;L.circleMarker([t.y,t.x],{radius:4+Math.sqrt(n)*3.4,color:'#fff',weight:1.5,fillColor:'#1E4976',fillOpacity:.75}).bindPopup('<p class="at-pp"><strong>'+esc(l)+'</strong>'+n+(n===1?' proyecto':' proyectos')+' con solicitud hasta '+y+'.</p>').addTo(g);});return g;}
  function pone(){
    const y=Y();$(c,'#tiR').value=i;$(c,'#tiR').setAttribute('aria-valuetext',y);const v=serie(y),bu=k==='inversion'?'proyectos con solicitud ese año':k==='poblacion'?'personas censadas':(AT.p[k]||{}).bu||'';$(c,'.ti-y').textContent=y+(dos?' y '+ys[j]:'');
    $(c,'.ti-d').textContent=(v!=null?num(v,v%1?1:0)+' '+bu+(dos&&serie(ys[j])!=null?' en '+y+'. En '+ys[j]+': '+num(serie(ys[j]),serie(ys[j])%1?1:0)+'.':'.'):k==='siniestros'?'':(AT.p[k]||{}).d||'');
    if(k==='inversion'){ci.forEach(x=>x.remove());ci=[circulos(m1,y)];if(dos)ci.push(circulos(m2,ys[j]));}else if(q1){q1.anio(y);if(q2)q2.anio(ys[j]);}
    $$(c,'.ti-b [data-y]').forEach(x=>x.classList.toggle('on',+x.dataset.y===y||(dos&&+x.dataset.y===ys[j])));I.url('atlas-tiempo',k+'/'+y+(dos?'/'+ys[j]:''));
  }
  function para(){clearInterval(t);t=null;$(c,'[data-t="play"]').textContent='Reproducir';}
  function anda(){if(i>=ys.length-1)i=0;$(c,'[data-t="play"]').textContent='Pausar';pone();t=setInterval(()=>{if(!c.isConnected||!c.getClientRects().length||i>=ys.length-1){para();return;}i++;pone();},vel);}
  async function tema(n,y,y2){
    para();k=n;const yo=++turno;$$(c,'[data-k]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.k===k));[q1,q2,...ci].forEach(x=>x&&(x.quitar?x.quitar():x.remove()));q1=q2=null;ci=[];const M=AT.p[k],zona=$(c,'.cp-z');zona.hidden=k==='poblacion';
    if(k==='inversion'){const N={};PI.proyectos.forEach(p=>{if(p.a0)N[p.a0]=(N[p.a0]||0)+1;});b=Object.keys(N).map(a=>[+a,N[a]]).sort((a,b)=>a[0]-b[0]);ys=b.map(x=>x[0]);}
    else if(k==='poblacion'){b=PB.comuna;ys=b.map(x=>x[0]);}
    else{const a=await Capa(m1,k);if(yo!==turno){a.quitar();return;}q1=a;ys=a.ys;b=M.b||[];const b2=await Capa(m2,k);if(yo!==turno){b2.quitar();return;}q2=b2;}
    if(k!=='poblacion'){zona.dataset.md=dos?'dos':'uno';[m1,m2].forEach(m=>m.invalidateSize({animate:false}));AT.p[k]?encuadre(m1,k):m1.setView([-34.40,-70.84],11.5,{animate:false});m1.territorio(MiTerritorio.actual());m2.setView(m1.getCenter(),m1.getZoom(),{animate:false});}
    i=y&&ys.includes(+y)?ys.indexOf(+y):ys.length-1;j=y2&&ys.includes(+y2)?ys.indexOf(+y2):0;const r=$(c,'#tiR');r.min=0;r.max=ys.length-1;$(c,'.ti-m').innerHTML='<span>'+ys[0]+'</span><span>'+ys[ys.length-1]+'</span>';$(c,'#tiB').innerHTML=ys.map((y,z)=>'<option value="'+z+'"'+(z===j?' selected':'')+'>'+y+'</option>').join('');
    const mx=Math.max(...b.map(x=>x[1]),1),tb=k==='inversion'?'Proyectos con solicitud por año':k==='poblacion'?'Personas censadas en la comuna':b.length?(M.bu||'').replace(/^./,z=>z.toUpperCase()):'';
    $(c,'.ti-b').innerHTML=b.length?'<h3>'+esc(tb)+'</h3><ol class="ti-ba">'+b.map(x=>'<li data-y="'+x[0]+'"><b>'+num(x[1],x[1]%1?1:0)+'</b><i style="height:'+Math.max(2,x[1]/mx*110)+'px"></i><span>'+x[0]+'</span></li>').join('')+'</ol>':'';
    $(c,'.ti-n').innerHTML='<p>'+(NOT[k]||'')+' Los años que no aparecen no tienen registro y no se estiman.</p>';
    $(c,'.ti-l').innerHTML=k==='inversion'?'<p class="it-fte">El tamaño del círculo indica cuántos proyectos suma la localidad hasta ese año. Incluye '+num(PI.proyectos.filter(p=>p.l).length)+' de '+num(PI.proyectos.length)+' proyectos: los demás son de toda la comuna o no indican lugar.</p><p class="it-fte"><strong>Fuente:</strong> Banco Integrado de Proyectos, 1997 a 2026.</p>':k==='poblacion'?'<p class="it-fte"><strong>Fuente:</strong> '+esc(PB.fuente)+'</p>':leyenda(M)+'<p class="it-fte">'+esc(M.n)+'</p>'+fuente(M);
    if(k==='siniestros')b=M.b;pone();I.refrescar();
  }
  c.addEventListener('click',async e=>{const x=e.target.closest('button');if(!x)return;if(x.dataset.k){tema(x.dataset.k);return;}const z=x.dataset.t;if(z==='play')t?para():anda();else if(z==='ant'||z==='sig'){para();i=Math.max(0,Math.min(ys.length-1,i+(z==='sig'?1:-1)));pone();}else if(z==='com')I.compartir('Rengo a través del tiempo');
    else if(z==='png'){if(k==='poblacion'||k==='inversion'){I.aviso('La imagen está disponible en los temas con mapa propio.','info');return;}x.disabled=true;try{baja('rengo-'+k+'-'+Y()+'.png',await imagen(dos?[m1,m2]:[m1],dos?[q1,q2]:[q1],AT.p[k].t+(dos?', '+Y()+' y '+ys[j]:', '+Y())));}catch(_){I.aviso('No se pudo crear la imagen.','warning');}x.disabled=false;}});
  c.addEventListener('input',e=>{if(e.target.id==='tiR'){para();i=+e.target.value;pone();}});
  c.addEventListener('change',e=>{const x=e.target;if(x.id==='tiV'){vel=+x.value;if(t){clearInterval(t);para();anda();}}else if(x.id==='ti2'){dos=x.checked;$(c,'#tiB').hidden=!dos;$(c,'.cp-z').dataset.md=dos?'dos':'uno';[m1,m2].forEach(m=>m.invalidateSize({animate:false}));m2.setView(m1.getCenter(),m1.getZoom(),{animate:false});pone();}else if(x.id==='tiB'){j=+x.value;pone();}});
  const ruta=s=>{const p=String(s||'').split('/');if(p[2]){dos=true;$(c,'#ti2').checked=true;$(c,'#tiB').hidden=false;}return tema(TIE.some(x=>x[0]===p[0])?p[0]:'crecimiento',p[1],p[2]);};I.alCambiar('atlas-tiempo',ruta);return ruta(sub);
}

/* ══ recorridos ══ */
async function atlas_recorridos(c,sub){
  await base();const R=await json('inteligencia/recorridos.json');let m=null,q=null,r=null,i=0,t=null,turno=0;
  const dato=d=>{const [k,id]=d.split('@'),x=PE.ind[k],v=(PE.t[id||'comuna']||{})[k];return '<div><dd>'+I.valor(PE.ind,PE.t[id||'comuna'],k)+'</dd><dt>'+esc(x[0])+(id?', '+esc(I.corto(I.porId(id))):', toda la comuna')+'</dt><p>'+esc(I.fte(x))+'.</p></div>';};
  const lee=x=>x.replace(/\{d:([a-z0-9_]+)\}/g,(_,k)=>esc(AT.p[k].d)).replace(/\{n:([a-z0-9_]+)\}/g,(_,k)=>esc(AT.p[k].n));
  const suelta=()=>{turno++;if(m){m.stop();m.remove();}m=null;q=null;};
  function portada(){para();suelta();c.innerHTML='<ul class="at-g re-g">'+R.map(x=>'<li class="at-t"><a class="at-ti" href="#atlas-recorridos/'+x.id+'"><img src="'+mini(x.e[0].k)+'" width="480" height="320" loading="lazy" decoding="async" alt=""><strong>'+esc(x.t)+'</strong></a><p class="at-td">'+esc(x.d)+'</p><p class="at-tm">'+x.e.length+' paradas, unos '+x.min+' minutos</p><div class="at-tb"><a href="#atlas-recorridos/'+x.id+'/leer">Leer de corrido</a></div></li>').join('')+'</ul>';m=null;q=null;}
  function leer(x){para();suelta();c.innerHTML='<p><a href="#atlas-recorridos">Todos los recorridos</a> · <a href="#atlas-recorridos/'+x.id+'">Verlo con el mapa</a></p><h3>'+esc(x.t)+'</h3><p>'+esc(x.d)+'</p>'+x.e.map((e,n)=>'<article class="re-l"><img src="'+mini(e.k)+'" width="480" height="320" loading="lazy" alt=""><div><h4>'+(n+1)+'. '+esc(e.t)+'</h4><p>'+lee(e.x)+'</p>'+(e.i?'<dl class="re-d">'+e.i.map(dato).join('')+'</dl>':'')+'<p class="it-fte">'+esc(AT.p[e.k].n)+'</p>'+fuente(AT.p[e.k])+'</div></article>').join('')+cierre(x);}
  const cierre=x=>'<h3>Para profundizar</h3><ul class="re-e">'+x.l.map(l=>'<li><a href="#'+l[0]+'">'+esc(l[1])+'</a></li>').join('')+'</ul>';
  function para(){clearInterval(t);t=null;const b=$(c,'[data-r="play"]');if(b)b.textContent='Avanzar solo';}
  async function paso(n){const yo=++turno;i=n;const fin=i>=r.e.length,e=r.e[Math.min(i,r.e.length-1)];$(c,'.re-p').innerHTML=fin?'<h3 tabindex="-1">Fin del recorrido</h3><p>'+esc(r.d)+'</p>'+cierre(r):'<p class="re-n">Parada '+(i+1)+' de '+r.e.length+'</p><h3 tabindex="-1">'+esc(e.t)+'</h3><p>'+lee(e.x)+'</p>'+(e.i?'<dl class="re-d">'+e.i.map(dato).join('')+'</dl>':'')+leyenda(AT.p[e.k])+'<p class="it-fte">'+esc(AT.p[e.k].n)+'</p>'+fuente(AT.p[e.k])+'<p><a href="#atlas-mapas/'+e.k+'">Abrir este mapa en el atlas</a></p>';
    $(c,'.re-bar i').style.width=(Math.min(i+1,r.e.length)/r.e.length*100)+'%';$(c,'[data-r="ant"]').disabled=!i;$(c,'[data-r="sig"]').disabled=fin;if(fin)para();I.url('atlas-recorridos',r.id+'/'+(i+1));if(fin)return;
    if(!q||q.k!==e.k){const a=await Capa(m,e.k);if(yo!==turno){a.quitar();return;}if(q)q.quitar();q=a;}if(q.ys)q.anio(e.y||q.ys[q.ys.length-1]);
    if(e.v)(quieto()?m.setView([e.v[0],e.v[1]],e.v[2],{animate:false}):m.flyTo([e.v[0],e.v[1]],e.v[2],{duration:1.4}));else encuadre(m,e.k);m.territorio(e.tt||'');}
  function ver(x,n){suelta();r=x;c.innerHTML='<div class="at-top"><a class="it-b2" href="#atlas-recorridos">'+ico('chev-l')+'Salir del recorrido</a><strong class="re-t">'+esc(x.t)+'</strong><span class="at-esp"></span><button type="button" class="it-b2" data-r="ant">Anterior</button><button type="button" class="it-b2" data-r="play">Avanzar solo</button><button type="button" class="it-b" data-r="sig">Siguiente</button><a class="it-b2" href="#atlas-recorridos/'+x.id+'/leer">Leer de corrido</a></div><div class="re-bar"><i></i></div><div class="re-z"><div class="re-p" aria-live="polite"></div><div class="at-m" id="reM" aria-label="Mapa del recorrido"></div></div>';q=null;m=Mapa($(c,'#reM'));return paso(n||0);}
  c.addEventListener('click',e=>{const b=e.target.closest('[data-r]');if(!b)return;const k=b.dataset.r;if(k==='play'){if(t)para();else{b.textContent='Pausar';t=setInterval(()=>{if(!c.getClientRects().length){para();return;}paso(i+1);},14000);}}else{para();paso(i+(k==='sig'?1:-1)).then(()=>{const h=$(c,'.re-p h3');if(h&&innerWidth<800)h.scrollIntoView({block:'nearest'});});}});
  const ruta=s=>{const [id,n]=String(s||'').split('/'),x=R.find(z=>z.id===id);if(!x)return portada();if(n==='leer')return leer(x);return ver(x,n?Math.max(0,Math.min(x.e.length-1,+n-1||0)):0);};
  I.alCambiar('atlas-recorridos',ruta);window.addEventListener('hashchange',e=>{if(/#(atlas\/)?(atlas-)?recorridos$/.test(e.newURL))ruta('');});return ruta(sub);
}
I.registra('mapas',{atlas_mapas,atlas_comparar,atlas_tiempo,atlas_recorridos,base,Mapa,Capa,imagen,baja,slug,leyenda,fuente,terrSel,encuadre,mini,AT:()=>AT,PE:()=>PE});
})();
