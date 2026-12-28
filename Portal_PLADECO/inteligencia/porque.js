/* inteligencia/porque.js · «¿Por qué cambian estas cifras?»: compara la localidad del Censo con la unidad vecinal,
   manzana por manzana. No corrige ninguna cifra: muestra qué cuenta cada una. */
(()=>{
'use strict';
const I=window.Intel,{esc,num,norm}=I;let d=null,mapa=null;
const gen='<h3>Qué cuenta cada nombre</h3><dl class="pq-dl"><div><dt>Localidad del Censo</dt><dd>La dibuja el INE para contar personas. Su nombre es el que usa el Censo 2024.</dd></div><div><dt>Unidad vecinal</dt><dd>La define la municipalidad para organizar juntas de vecinos. Reúne manzanas y sectores que pueden tener otro nombre censal.</dd></div><div><dt>Barrio, villa o sector</dt><dd>Es un nombre de uso local. No tiene un límite publicado, así que el portal no calcula cifras para él.</dd></div><div><dt>Límite o distancia</dt><dd>En una unidad vecinal se cuentan los puntos que caen dentro del límite. En una localidad, que no tiene límite de obras, se usa el nombre del registro o una distancia de 2 kilómetros al centro.</dd></div><div><dt>Obra asociada u obra con ubicación</dt><dd>Un proyecto puede nombrar un lugar y no tener un punto en el mapa. Solo los que tienen punto se cuentan dentro de un límite.</dd></div><div><dt>Inversión registrada o ejecutada</dt><dd>El Banco Integrado de Proyectos registra lo solicitado y lo recomendado. No indica cuánto se gastó.</dd></div><div><dt>Año y fuente</dt><dd>La población es del Censo 2024. Las obras son de 2025 y 2026. La inversión reúne solicitudes desde 1997. Cada cifra lleva su año.</dd></div></dl>';
async function abrir(id){
  const t=I.porId(id);if(!t)return;
  if(!d){d=I.el('<dialog class="it-dlg pq" aria-labelledby="pqT"><form method="dialog" class="it-dlg-c"><h2 id="pqT">¿Por qué cambian estas cifras?</h2><button class="it-x" value="" aria-label="Cerrar">×</button></form><div class="it-app pq-c"></div></dialog>');document.body.appendChild(d);d.addEventListener('click',e=>{if(e.target===d||e.target.closest('a[href^="#"]'))d.close();});d.addEventListener('close',()=>{if(mapa){mapa.remove();mapa=null;}});}
  const c=d.querySelector('.pq-c');c.innerHTML='<p class="it-carga" role="status">Cargando…</p>';if(!d.open)d.showModal();
  const uv=I.esUV(t),rel=(uv?t.l:t.uv).map(I.porId).filter(Boolean);
  try{
    const [U,M]=await Promise.all([I.json('inteligencia/unidades.json'),I.modulo('mapas'),Territorio.geo(),Territorio.traerObras()]);await M.base();
    const k={};U.campos.forEach((x,i)=>k[x]=i);const n=v=>v==null||v<0?0:v;
    const par=rel.map(r=>{const u=uv?t:r,l=uv?r:t,en=[0,0,0],cu=[0,0,0],otras={};U.u.forEach(x=>{const a=x[k.loc]===l.n,b=x[k.uv]===u.id;if(!a&&!b)return;const z=a&&b?0:a?1:2;en[z]+=n(x[k.per]);cu[z]++;if(z===2)otras[x[k.loc]]=(otras[x[k.loc]]||0)+n(x[k.per]);if(z===1){const q='·'+(x[k.uv]||'');otras[q]=(otras[q]||0)+n(x[k.per]);}});return {u,l,en,cu,otras};}).filter(p=>p.cu[0]);
    let h='<p class="it-en">Las cifras son distintas porque cuentan áreas distintas. Ninguna está corregida.</p>';
    if(!par.length)h+='<p>'+esc(I.corto(t))+' no tiene otra delimitación con datos en el portal para comparar.</p>';
    par.forEach((p,i)=>{const f=(o,uvs)=>Object.keys(o).filter(q=>(q[0]==='·')===uvs&&o[q]>0).sort((a,b)=>o[b]-o[a]).map(q=>{const z=uvs?(I.porId(q.slice(1))||{}):null;return (uvs?(z.n?I.corto(z)+' ('+z.c+')':'sin unidad vecinal asignada'):q)+', '+num(o[q]);}).join('; ');
      h+='<div class="pq-s"><h3>'+esc(p.l.n)+': '+num(p.l.p)+' personas en la localidad y '+num(p.u.p)+' en la unidad vecinal</h3><div class="pq-g"><div class="at-m pq-m" data-i="'+i+'" aria-label="Mapa de las dos áreas"></div><div><ul class="at-ley"><li><span class="at-lf"><i style="background:#1E4976"></i><span>En las dos áreas</span><b>'+num(p.en[0])+' personas</b></span></li><li><span class="at-lf"><i style="background:#E0A030"></i><span>Solo en la localidad censal</span><b>'+num(p.en[1])+' personas</b></span></li><li><span class="at-lf"><i style="background:#4E9A63"></i><span>Solo en la unidad vecinal</span><b>'+num(p.en[2])+' personas</b></span></li><li><span class="at-lf"><i class="pq-l"></i><span>Límite de la '+esc(p.u.c)+', por confirmar</span></span></li></ul>'
       +(p.en[2]?'<p>La unidad vecinal suma manzanas y sectores que el Censo registra con otro nombre: '+esc(f(p.otras,false))+'.</p>':'')+(p.en[1]?'<p>Parte de la localidad queda en otra unidad vecinal: '+esc(f(p.otras,true))+'.</p>':'')
       +(Math.abs(p.en[0]+p.en[1]-p.l.p)>0||Math.abs(p.en[0]+p.en[2]-p.u.p)>0?'<p class="it-fte">La suma por manzana puede diferir en algunas personas del total publicado, porque el INE omite datos en manzanas con muy pocos habitantes.</p>':'')+'</div></div>';
      const A=Territorio.obras(p.l),B=Territorio.obras(p.u);if(A.length||B.length){const sa=A.filter(x=>!B.includes(x)),sb=B.filter(x=>!A.includes(x));h+='<p><strong>Obras: '+A.length+' en la localidad y '+B.length+' en la unidad vecinal.</strong> La primera cifra usa el lugar que nombra el registro y la segunda, los puntos dentro del límite.'+(sa.length?' Solo en la localidad: '+esc(sa.map(x=>x.n).join('; '))+'.':'')+(sb.length?' Solo en la unidad vecinal: '+esc(sb.map(x=>x.n).join('; '))+'.':'')+'</p>';}
      h+='</div>';});
    c.innerHTML=h+gen+'<p class="it-fte"><strong>Fuentes:</strong> INE, Censo 2024, base por manzana y entidad. Ministerio de Desarrollo Social, límites de unidades vecinales, sin fecha declarada. Municipalidad de Rengo, diagnóstico de unidades vecinales, abril de 2026.</p>';
    const Z=await I.json('inteligencia/capas/manzanas.json'),G=await I.json('censo2024-manzanas.json');
    const idx={};G.features.forEach(f=>idx[f.properties.id]=f);
    c.querySelectorAll('.pq-m').forEach(b=>{const p=par[b.dataset.i],m=M.Mapa(b,{coord:false}),r=L.canvas({padding:.3}),g=L.featureGroup();mapa=mapa?{remove:((a)=>()=>{a.remove();m.remove();})(mapa)}:m;
      U.u.forEach(x=>{const a=x[k.loc]===p.l.n,q=x[k.uv]===p.u.id;if(!a&&!q||!idx[x[k.id]])return;const col=a&&q?'#1E4976':a?'#E0A030':'#4E9A63';L.geoJSON(idx[x[k.id]],{renderer:r,style:{color:'#fff',weight:.6,fillColor:col,fillOpacity:.72}}).bindPopup('<p class="at-pp"><strong>'+esc(x[k.ent]||x[k.loc])+'</strong>'+(x[k.per]==null?'Sin dato publicado':num(x[k.per])+' personas')+'</p>').addTo(g);});
      g.addTo(m);m.territorio(p.u.id);setTimeout(()=>{m.invalidateSize();if(g.getLayers().length)m.fitBounds(g.getBounds(),{padding:[14,14],animate:false});},60);});
  }catch(e){if(window.console)console.error(e);c.innerHTML='<p>No se pudo cargar la comparación. Revisa tu conexión.</p>'+gen;}
}
I.registra('porque',{abrir});
})();
