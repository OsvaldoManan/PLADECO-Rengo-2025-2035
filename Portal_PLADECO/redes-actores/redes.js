/* v45.409 · [tejer-comunes] · Figuras interactivas de la sección #tejer-comunes.
   Dibuja con SVG, sin librerías, a partir de redes-actores/redes.json, que copia sin cambios las tablas del análisis
   «Tejer comunes» (metricas_nodos, aristas, perfil_intereses y pares_todos). No calcula ninguna cifra que el
   documento no publique: los recuentos que muestra (quién nombra a quién, tríadas por rol, pares) se leen de esas
   tablas. Las posiciones de los actores se precalcularon (no vienen del documento). */
(function(){
  'use strict';
  var SEC=document.getElementById('tejer-comunes'); if(!SEC) return;
  var NS='http://www.w3.org/2000/svg', D=null;
  var ROLES=[['Representante','#F5B041'],['Guardián','#E74C3C'],['Enlace','#28B463'],['Coordinador','#5D6D7E'],['Consultor','#AF7AC5']];
  var ORDEN_ROLES={
    PLADECO:['Juntas de vecinos','Seguridad Pública municipal','DIDECO','Concejo Municipal','SEREMIs','SECPLAN','DDEL (Fomento productivo)','Alcaldía y Gabinete','DAF (Finanzas)','Educación municipal (DAEM)','Transporte público (buses y colectivos)','Salud municipal (DESAM/CESFAM)'],
    PLADETUR:['Concejo Municipal','DDEL (Fomento productivo)','Turismo de naturaleza y agroturismo','Gastronomía y comercio turístico','Viñas y enoturismo','SERNATUR','Consejo Regional (CORE)','EFE (Tren)','Creadores de contenido','Organizaciones comunitarias del turismo','Cultura municipal','Subsecretaría de Turismo']
  };
  var EGOS=['Juntas de vecinos','DIDECO','SECPLAN','Concejo Municipal','Alcaldía y Gabinete','COSOC'];
  var nf=new Intl.NumberFormat('es-CL');
  function dec(v,n){ return Number(v).toLocaleString('es-CL',{minimumFractionDigits:n,maximumFractionDigits:n}); }
  function esc(t){ return String(t==null?'':t).replace(/[&<>"]/g,function(m){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m];}); }
  function el(tag,at,par){ var e=document.createElementNS(NS,tag); for(var k in at) e.setAttribute(k,at[k]); if(par) par.appendChild(e); return e; }
  function col(s){ return D.colores[s]||'#999'; }
  /* v45.495 · nombres sin encimarse: cada uno prueba ocho lugares alrededor de su actor; el que no cabe se muestra al
     elegir el actor. En el celular el lienzo es más angosto para que la letra se lea. */
  var CEL=window.innerWidth<700;
  function rotulos(g,L,W,H,FS,cls){ var cajas=L.map(function(a){return [a.x-a.r,a.y-a.r,a.x+a.r,a.y+a.r];});
    L.filter(function(a){return a.t;}).forEach(function(a,k){ a.k=k; if(CEL&&k>9) a.f=0; var r=a.r,an=a.t.length*FS*0.55+4,ok=null;
      var op=[[0,-r-4,'middle'],[0,r+FS,'middle'],[r+4,FS*0.35,'start'],[-r-4,FS*0.35,'end'],[r*0.7,-r-1,'start'],[-r*0.7,-r-1,'end'],[r*0.7,r+FS*0.9,'start'],[-r*0.7,r+FS*0.9,'end']];
      if(a.f) [10,20,30,42].forEach(function(e){ op.push([0,-r-4-e,'middle'],[0,r+FS+e,'middle'],[r+4,-r-e,'start'],[-r-4,-r-e,'end'],[r+4,r+FS+e,'start'],[-r-4,r+FS+e,'end']); });
      [0,1].some(function(v){ if(v&&!(CEL&&a.k<5)) return false; return op.some(function(o){
        var x0=a.x+o[0]-(o[2]==='middle'?an/2:(o[2]==='end'?an:0)), y1=a.y+o[1]+3, c=[x0,y1-FS,x0+an,y1];
        if(c[0]<2||c[2]>W-2||c[1]<2||c[3]>H-2||cajas.slice(v?L.length:0).some(function(b){return c[0]<b[2]&&c[2]>b[0]&&c[1]<b[3]&&c[3]>b[1];})) return false;
        cajas.push(c); ok=o; return true; }); });
      var o=ok||[0,-r-4,a.x<W*0.2?'start':(a.x>W*0.8?'end':'middle')], t=el('text',{x:a.x+o[0],y:a.y+o[1],'text-anchor':o[2],'class':(cls||'')+(ok?'':' sin')},g);
      t.style.setProperty('font-size',FS+'px','important'); t.textContent=a.t; t._id=a.t; 
      if(ok&&op.indexOf(ok)>7){ var ly=ok[1]<0?a.y+ok[1]+3:a.y+ok[1]-FS+2, lx=a.x+ok[0], d=Math.sqrt((lx-a.x)*(lx-a.x)+(ly-a.y)*(ly-a.y))||1;
        el('line',{x1:a.x+(lx-a.x)*r/d,y1:a.y+(ly-a.y)*r/d,x2:lx,y2:ly,stroke:'#475569','stroke-width':1},g); } });
  }
  function corto(s){ return {'Administración municipal':'Adm. municipal','Administración regional y nacional':'Adm. regional y nacional','Sociedad civil organizada':'Sociedad civil'}[s]||s; }

  /* ── controles segmentados ── */
  function seg(fig,grupo,cb){
    var g=fig.querySelector('.tc-seg[data-grupo="'+grupo+'"]'); if(!g) return;
    g.addEventListener('click',function(e){ var b=e.target.closest('button'); if(!b) return;
      g.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false');}); cb(b.getAttribute('data-v')); });
  }
  function modo(fig){ seg(fig,'modo',function(v){ fig.querySelectorAll('.tc-vista').forEach(function(x){ x.hidden=x.getAttribute('data-modo')!==v; }); }); }

  /* ── Figura 1 ── */
  function fig1(){
    var fig=document.getElementById('tcF1'), svg=fig.querySelector('svg'), info=fig.querySelector('.tc-info'), subsBox=fig.querySelector('.tc-subs');
    var proc='PLADECO', apag={}, sel=null, W=CEL?560:1000, H=CEL?760:680;
    svg.setAttribute('viewBox','0 0 '+W+' '+H);
    function dibujar(){
      var P=D.procesos[proc]; svg.textContent=''; sel=null;
      var defs=el('defs',{},svg);
      D.subsistemas.forEach(function(s,i){ var m=el('marker',{id:'tcA'+i,viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:5,markerHeight:5,orient:'auto-start-reverse'},defs); el('path',{d:'M0,0L10,5L0,10z',fill:col(s)},m); });
      var N={}; P.nodos.forEach(function(n){ N[n.id]=n; });
      var X=function(n){return 30+n.xy[0]*(W-60);}, Y=function(n){return 34+n.xy[1]*(H-56);};
      var maxPR=Math.max.apply(null,P.nodos.map(function(n){return n.pagerank;}));
      var R=function(n){ return (CEL?6:4)+Math.sqrt(n.pagerank/maxPR)*18; };
      var gE=el('g',{'class':'tc-e'},svg), gN=el('g',{},svg), gL=el('g',{'class':'tc-lbl'},svg);
      var vis=P.aristas.filter(function(a){return a[2]>=P.umbral;});
      var maxW=Math.max.apply(null,vis.map(function(a){return a[2];}));
      var ePor={};
      vis.forEach(function(a){
        var s=N[a[0]], t=N[a[1]]; if(!s||!t) return;
        var x1=X(s),y1=Y(s),x2=X(t),y2=Y(t),dx=x2-x1,dy=y2-y1,L=Math.sqrt(dx*dx+dy*dy)||1, r=R(t)+2;
        var ex=x2-dx/L*r, ey=y2-dy/L*r, mx=(x1+ex)/2-dy*0.12, my=(y1+ey)/2+dx*0.12;
        var p=el('path',{d:'M'+x1.toFixed(1)+','+y1.toFixed(1)+' Q'+mx.toFixed(1)+','+my.toFixed(1)+' '+ex.toFixed(1)+','+ey.toFixed(1),
          stroke:col(s.sub),'stroke-width':(0.5+3.5*Math.sqrt(a[2]/maxW)).toFixed(2),fill:'none','marker-end':'url(#tcA'+D.subsistemas.indexOf(s.sub)+')'},gE);
        p._a=a; (ePor[a[0]]=ePor[a[0]]||[]).push(p); (ePor[a[1]]=ePor[a[1]]||[]).push(p);
      });
      var orden=P.nodos.slice().sort(function(a,b){return b.pagerank-a.pagerank;});
      var etiq={}; orden.slice(0,proc==='PLADECO'?14:12).forEach(function(n){etiq[n.id]=1;}); P.nodos.forEach(function(n){ if(n.nucleo) etiq[n.id]=1; });
      P.nodos.forEach(function(n){
        var x=X(n),y=Y(n),r=R(n), g=el('g',{'class':'tc-nodo',tabindex:0,role:'button','aria-label':n.id+', '+n.sub},gN), sh;
        if(n.centro) sh=el('rect',{x:x-r*0.89,y:y-r*0.89,width:r*1.78,height:r*1.78,fill:col(n.sub)},g);
        else sh=el('circle',{cx:x,cy:y,r:r,fill:col(n.sub)},g);
        sh.setAttribute('stroke',n.nucleo?'#111':'#fff'); sh.setAttribute('stroke-width',n.nucleo?2.4:1);
        g._n=n;
        function act(){ marcar(n.id); }
        g.addEventListener('mouseenter',act); g.addEventListener('focus',act); g.addEventListener('click',act);
        g.addEventListener('keydown',function(e){ if(e.key==='Enter'||e.key===' '){ e.preventDefault(); act(); } });
      });
      rotulos(gL,orden.filter(function(n){return etiq[n.id];}).concat(orden.filter(function(n){return !etiq[n.id];})).map(function(n){return {x:X(n),y:Y(n),r:R(n),t:n.id,f:etiq[n.id]};}),W,H,CEL?20:13);
      function marcar(id){
        sel=id; svg.classList.add('tc-foco');
        gE.querySelectorAll('path').forEach(function(p){ p.classList.toggle('on',p._a[0]===id||p._a[1]===id); });
        gN.querySelectorAll('.tc-nodo').forEach(function(g){ var o=g._n.id===id||P.aristas.some(function(a){return a[2]>=P.umbral&&((a[0]===id&&a[1]===g._n.id)||(a[1]===id&&a[0]===g._n.id));}); g.classList.toggle('on',o); });
        gL.querySelectorAll('text').forEach(function(t){ t.classList.toggle('on',t._id===id); });
        var n=N[id], entra=P.aristas.filter(function(a){return a[1]===id;}).sort(function(a,b){return b[2]-a[2];}), sale=P.aristas.filter(function(a){return a[0]===id;}).sort(function(a,b){return b[2]-a[2];});
        var lst=function(L,k){ return L.slice(0,6).map(function(a){return esc(a[k])+' ('+a[2]+')';}).join(', ')+(L.length>6?' y '+(L.length-6)+' más':''); };
        info.innerHTML='<p class="tc-info-t"><span class="tc-pt" style="background:'+col(n.sub)+'"></span>'+esc(n.id)+'</p>'+
          '<p>'+esc(n.sub)+(n.centro?' · centro de decisión':'')+(n.nucleo?' · núcleo de la red':'')+(n.entrevistado?'':' · no fue entrevistado')+'</p>'+
          '<p><strong>Lo nombran '+entra.length+' actores</strong>'+(entra.length?': '+lst(entra,0):'')+'.</p>'+
          (n.entrevistado?'<p><strong>Nombra a '+sale.length+' actores</strong>'+(sale.length?': '+lst(sale,1):'')+'.</p>':'')+
          '<p class="tc-nota">Entre paréntesis, respuestas con la mención (todas las menciones, también las que la figura no dibuja).</p>';
      }
      svg.onmouseleave=function(){ if(!sel) return; };
      aplicarFiltro();
    }
    function aplicarFiltro(){
      svg.querySelectorAll('.tc-nodo').forEach(function(g){ g.classList.toggle('off',!!apag[g._n.sub]); });
      svg.querySelectorAll('.tc-e path').forEach(function(p){ var P=D.procesos[proc], s=P.nodos.find(function(n){return n.id===p._a[0];}), t=P.nodos.find(function(n){return n.id===p._a[1];}); p.classList.toggle('off',!!(apag[s.sub]||apag[t.sub])); });
      svg.querySelectorAll('.tc-lbl text').forEach(function(t){ var n=D.procesos[proc].nodos.find(function(x){return x.id===t._id;}); t.classList.toggle('off',!!apag[n.sub]); });
    }
    function chips(){
      var presentes={}; D.procesos[proc].nodos.forEach(function(n){presentes[n.sub]=1;});
      subsBox.innerHTML=D.subsistemas.filter(function(s){return presentes[s];}).map(function(s){ return '<button type="button" aria-pressed="'+(!apag[s])+'" data-s="'+esc(s)+'"><span class="tc-pt" style="background:'+col(s)+'"></span>'+esc(corto(s))+'</button>'; }).join('');
    }
    subsBox.addEventListener('click',function(e){ var b=e.target.closest('button'); if(!b) return; var s=b.getAttribute('data-s'); apag[s]=!apag[s]; b.setAttribute('aria-pressed',String(!apag[s])); aplicarFiltro(); });
    seg(fig,'proc',function(v){ proc=v; apag={}; chips(); dibujar(); info.innerHTML='<p>Toca o pasa el cursor sobre un actor para ver quién lo nombra y a quién nombra.</p>'; });
    modo(fig); chips(); dibujar();
  }

  /* ── Figura 2 ── */
  function fig2(){
    var fig=document.getElementById('tcF2'), box=fig.querySelector('.tc-barras'), proc='PLADECO';
    function dibujar(){
      var P=D.procesos[proc], N={}; P.nodos.forEach(function(n){N[n.id]=n;});
      var filas=ORDEN_ROLES[proc].map(function(id){ var n=N[id]; var r=n?n.roles:{}; var tot=ROLES.reduce(function(s,x){return s+(r[x[0]]||0);},0); return {id:id,r:r,tot:tot}; });
      var max=Math.max.apply(null,filas.map(function(f){return f.tot;}))||1;
      box.innerHTML='<p class="tc-nota">Tríadas intermediadas por cada actor. Pasa el cursor o toca un tramo para ver su valor.</p>'+filas.map(function(f){
        var seg=ROLES.map(function(x){ var v=f.r[x[0]]||0; if(!v) return ''; var pct=f.tot?Math.round(v/f.tot*100):0;
          return '<span class="tc-seg-b" tabindex="0" style="width:'+(v/max*100)+'%;background:'+x[1]+'" title="'+esc(x[0])+': '+v+' tríadas ('+pct+' %)" aria-label="'+esc(x[0])+': '+v+' tríadas, '+pct+' %"></span>'; }).join('');
        return '<div class="tc-barra"><span class="tc-barra-n">'+esc(f.id)+'</span><span class="tc-barra-v">'+seg+'</span><b>'+nf.format(f.tot)+'</b></div>';
      }).join('')+
      '<details class="tc-det"><summary>Ver los valores en tabla</summary><div class="tc-tabla-wrap"><table class="tc-tabla"><thead><tr><th scope="col">Actor</th>'+ROLES.map(function(x){return '<th scope="col" class="n">'+x[0]+'</th>';}).join('')+'<th scope="col" class="n">Total</th></tr></thead><tbody>'+
      filas.map(function(f){ return '<tr><th scope="row">'+esc(f.id)+'</th>'+ROLES.map(function(x){return '<td class="n" data-l="'+x[0]+'">'+(f.r[x[0]]||0)+'</td>';}).join('')+'<td class="n" data-l="Total">'+f.tot+'</td></tr>'; }).join('')+'</tbody></table></div></details>';
    }
    box.addEventListener('click',function(e){ var s=e.target.closest('.tc-seg-b'); if(s) s.focus(); });
    seg(fig,'proc',function(v){proc=v;dibujar();}); modo(fig); dibujar();
  }

  /* ── temas compartidos ── */
  function temas(P,a,b){
    var pa={},pb={}; (P.perfil[a]||[]).forEach(function(x){pa[x[0]]=x[1];}); (P.perfil[b]||[]).forEach(function(x){pb[x[0]]=x[1];});
    return Object.keys(pa).filter(function(t){return pb[t]!=null;}).map(function(t){return [t,pa[t],pb[t]];})
      .sort(function(x,y){return Math.min(y[1],y[2])-Math.min(x[1],x[2]);}).slice(0,4);
  }
  function pct(v){ return Math.round(v*100)+' %'; }

  /* ── Figura 3 ── */
  function fig3(){
    var fig=document.getElementById('tcF3'), svg=fig.querySelector('svg'), info=fig.querySelector('.tc-info'), proc='PLADECO', nivel='todos', W=CEL?560:1000, H=CEL?820:660;
    svg.setAttribute('viewBox','0 0 '+W+' '+H);
    function dibujar(){
      var P=D.procesos[proc], ent=P.nodos.filter(function(n){return n.entrevistado&&n.xy3;}), N={}; ent.forEach(function(n){N[n.id]=n;});
      var X=function(n){return 60+n.xy3[0]*(W-120);}, Y=function(n){return 30+n.xy3[1]*(H-60);};
      var pares=P.pares.filter(function(p){return nivel==='todos'||p.holm;});
      var con={}; pares.forEach(function(p){con[p.a]=con[p.b]=1;});
      svg.textContent=''; var gE=el('g',{},svg), gN=el('g',{},svg);
      pares.forEach(function(p){ var a=N[p.a], b=N[p.b]; if(!a||!b) return; var tej=p.tipo==='Común tejido';
        var ln=el('line',{x1:X(a),y1:Y(a),x2:X(b),y2:Y(b),stroke:tej?'#1E8449':'#CB4335','stroke-width':p.holm?6:2,'stroke-dasharray':tej?'':(p.holm?'10 6':'5 4'),'stroke-linecap':'round','class':'tc-par'+(p.holm?' holm':''),tabindex:0,role:'button','aria-label':p.a+' y '+p.b+': '+p.tipo},gE);
        el('line',{x1:X(a),y1:Y(a),x2:X(b),y2:Y(b),stroke:'transparent','stroke-width':14,'class':'tc-hit'},gE)._p=p; ln._p=p;
      });
      ent.forEach(function(n){ var activo=!!con[n.id], g=el('g',{'class':'tc-nodo'+(activo?'':' gris'),tabindex:activo?0:-1},gN);
        el('circle',{cx:X(n),cy:Y(n),r:activo?8:4,fill:activo?col(n.sub):'#cbd5e1',stroke:activo?'#111':'none','stroke-width':.6},g);
        g._n=n;
      });
      var gT=el('g',{},svg), act=ent.filter(function(n){return con[n.id];});
      act.sort(function(a,b){var c=function(n){return pares.filter(function(p){return p.a===n.id||p.b===n.id;}).length+(pares.some(function(p){return p.holm&&(p.a===n.id||p.b===n.id);})?10:0);};return c(b)-c(a);});
      rotulos(gT,act.map(function(n){return {x:X(n),y:Y(n),r:8,t:n.id};}),W,H,CEL?19:13);
      svg.onclick=svg.onmouseover=function(e){ var t=e.target; var p=t._p; if(p) return verPar(p); var g=t.closest&&t.closest('.tc-nodo'); if(g&&g._n&&con[g._n.id]) verActor(g._n.id,pares); };
      svg.onfocusin=function(e){ if(e.target._p) verPar(e.target._p); else if(e.target._n) verActor(e.target._n.id,pares); };
      var tj=pares.filter(function(p){return p.tipo==='Común tejido';}).length;
      info.innerHTML='<p><strong>'+pares.length+' pares</strong> con afinidad significativa'+(nivel==='holm'?' confirmada con Holm':' (p &lt; 0,05)')+': '+tj+' tejidos y '+(pares.length-tj)+' latentes.'+(proc==='PLADETUR'&&nivel==='holm'?' Con 13 actores entrevistados el PLADETUR no alcanza a confirmar pares.':'')+'</p><p>Toca una línea o un actor para ver qué temas comparten.</p>';
    }
    function verPar(p){
      var P=D.procesos[proc], ts=temas(P,p.a,p.b);
      info.innerHTML='<p class="tc-info-t"><span class="tc-l '+(p.tipo==='Común tejido'?'tc-l--tejido':'tc-l--latente')+'"></span>'+esc(p.a)+' y '+esc(p.b)+'</p>'+
        '<p>'+esc(p.tipo)+(p.tipo==='Común tejido'?': comparten intereses y uno nombra al otro.':': comparten intereses, pero ninguno nombra al otro.')+' Afinidad distintiva '+dec(p.afinidad,2)+'; '+(p.holm?'confirmado con corrección de Holm.':'nivel exploratorio.')+'</p>'+
        (ts.length?'<p><strong>Temas que ambos tratan</strong> (proporción de respuestas de cada uno):</p><ul>'+ts.map(function(t){return '<li>'+esc(t[0])+': '+pct(t[1])+' y '+pct(t[2])+'</li>';}).join('')+'</ul>':'');
    }
    function verActor(id,pares){
      var L=pares.filter(function(p){return p.a===id||p.b===id;});
      info.innerHTML='<p class="tc-info-t">'+esc(id)+'</p><ul>'+L.map(function(p){var o=p.a===id?p.b:p.a; return '<li><span class="tc-l '+(p.tipo==='Común tejido'?'tc-l--tejido':'tc-l--latente')+'"></span>'+esc(o)+': '+esc(p.tipo.toLowerCase())+(p.holm?' (confirmado)':'')+'</li>';}).join('')+'</ul>';
    }
    seg(fig,'proc',function(v){proc=v;dibujar();}); seg(fig,'nivel',function(v){nivel=v;dibujar();}); modo(fig); dibujar();
  }

  /* ── Figura C2 ── */
  function fig4(){
    var fig=document.getElementById('tcF4'), svg=fig.querySelector('svg'), info=fig.querySelector('.tc-ego-info'), sb=fig.querySelector('.tc-seg[data-grupo="ego"]');
    sb.innerHTML=EGOS.map(function(e,i){return '<button type="button" aria-pressed="'+(i===0)+'" data-v="'+esc(e)+'">'+esc(e)+'</button>';}).join('');
    var DIR={'Recíproco':'#1F3A93','El ego lo nombra':'#E67E22','Lo nombra al ego':'#95A5A6'};
    svg.setAttribute('viewBox',CEL?'-330 -300 660 600':'-420 -250 840 500');
    function dibujar(eg){
      var P=D.procesos.PLADECO, N={}; P.nodos.forEach(function(n){N[n.id]=n;});
      var pf=(P.perfil[eg]||[]).slice().sort(function(a,b){return b[1]-a[1];}), top=pf.slice(0,4).map(function(x){return x[0];});
      /* mismo orden que full_join(sale, entra) en R: primero a quienes nombra, luego quienes solo lo nombran; el orden
         estable resuelve los empates igual que slice_max(with_ties = FALSE) */
      var v={}, ordenV=[];
      P.aristas.forEach(function(a){ if(a[0]===eg){ if(!v[a[1]]){v[a[1]]={o:0,i:0};ordenV.push(a[1]);} v[a[1]].o+=a[2]; } });
      P.aristas.forEach(function(a){ if(a[1]===eg){ if(!v[a[0]]){v[a[0]]={o:0,i:0};ordenV.push(a[0]);} v[a[0]].i+=a[2]; } });
      var vec=ordenV.map(function(k){ var x=v[k]; return {id:k,w:x.o+x.i,o:x.o,i:x.i,dir:x.o>0&&x.i>0?'Recíproco':(x.o>0?'El ego lo nombra':'Lo nombra al ego')}; })
        .sort(function(a,b){return b.w-a.w;}).slice(0,12);
      vec.forEach(function(x){ var pp={}; (P.perfil[x.id]||[]).forEach(function(t){pp[t[0]]=t[1];}); x.comp=top.filter(function(t){return (pp[t]||0)>=0.08;}); x.sub=(N[x.id]||{}).sub; });
      vec.sort(function(a,b){ var d=D.subsistemas.indexOf(a.sub)-D.subsistemas.indexOf(b.sub); return d||b.w-a.w; });
      var maxW=Math.max.apply(null,vec.map(function(x){return x.w;}))||1;
      svg.textContent='';
      vec.forEach(function(x,i){ var ang=(90-i*360/vec.length)*Math.PI/180, px=Math.cos(ang)*(CEL?155:210), py=-Math.sin(ang)*(CEL?230:190);
        el('line',{x1:0,y1:0,x2:px,y2:py,stroke:DIR[x.dir],'stroke-width':(1+7*x.w/maxW).toFixed(1)},svg);
        el('circle',{cx:px,cy:py,r:11,fill:col(x.sub),stroke:'#111','stroke-width':x.comp.length?3:.6},svg);
        var F=CEL?23:16, lado=Math.abs(px)>20, lin=[''], tope=CEL?13:18; x.id.split(' ').forEach(function(p){ var u=lin.length-1; if(lin[u]&&(lin[u]+' '+p).length>tope) lin.push(p); else lin[u]=lin[u]?lin[u]+' '+p:p; });
        var t=el('text',{'text-anchor':!lado?'middle':(px>0?'start':'end')},svg); t.style.setProperty('font-size',F+'px','important');
        lin.forEach(function(q,k){ var ts=el('tspan',{x:lado?px+(px>0?18:-18):px,y:lado?py+F*0.35+(k-(lin.length-1)/2)*F*1.1:(py<0?py-18-(lin.length-1-k)*F*1.1:py+18+F*0.8+k*F*1.1)},t); ts.textContent=q; });
      });
      var e=N[eg]; el('rect',{x:-20,y:-20,width:40,height:40,transform:'rotate(45)',fill:col(e.sub),stroke:'#111','stroke-width':1.2},svg);
      var cnt=top.map(function(t){ return t+' ('+vec.filter(function(x){return x.comp.indexOf(t)>=0;}).length+')'; });
      info.innerHTML='<p class="tc-info-t">'+esc(eg)+'</p><p><strong>Temas principales</strong> (actores de la red que también los tratan): '+esc(cnt.join(' · '))+'.</p>'+
        '<ul class="tc-ego-ley">'+Object.keys(DIR).map(function(k){return '<li><i style="background:'+DIR[k]+'"></i>'+(k==='El ego lo nombra'?esc(eg)+' lo nombra':(k==='Lo nombra al ego'?'Nombra a '+esc(eg):'Recíproco'))+'</li>';}).join('')+'</ul>'+
        '<p class="tc-nota">Grosor = menciones en ambos sentidos.</p>';
    }
    seg(fig,'ego',dibujar); modo(fig); dibujar(EGOS[0]);
  }

  /* ── cita ── */
  var bc=document.getElementById('tcCopiar');
  if(bc) bc.addEventListener('click',function(){ var t=document.getElementById('tcCita').textContent;
    var ok=function(){ bc.textContent='Cita copiada'; setTimeout(function(){bc.textContent='Copiar la cita';},2500); };
    if(navigator.clipboard&&navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(ok,function(){}); });

  fetch('redes-actores/redes.json',{cache:'no-cache'}).then(function(r){ if(!r.ok) throw 0; return r.json(); }).then(function(j){
    D=j; [fig1,fig2,fig3,fig4].forEach(function(f){ try{ f(); }catch(e){ if(window.console) console.warn('[tejer-comunes]',e); } });
  }).catch(function(){
    SEC.querySelectorAll('.tc-vista[data-modo="i"]').forEach(function(v){ v.hidden=true; });
    SEC.querySelectorAll('.tc-vista[data-modo="o"]').forEach(function(v){ v.hidden=false; });
    SEC.querySelectorAll('.tc-seg[data-grupo="modo"]').forEach(function(s){ s.hidden=true; });
  });
})();
