/* diseno/graficos.js · v45.470 · una sola voz para los gráficos: colores, letra, ejes y etiquetas emergentes.
   Solo cambia el aspecto: no toca valores, etiquetas ni escalas. Se carga antes del primer new Chart().
   Los colores oficiales de los ODS y las rampas de los mapas no se modifican. */
(function(){
  /* color antiguo → color del sistema. Las claves van en minúscula y sin transparencia. */
  var M={'#1f3864':'az','#2d9a4d':'ve','#f5921d':'oc','#4361ee':'az','#ef4444':'ro','#f59e0b':'oc','#990000':'ro','#22c55e':'ve','#94a3b8':'gr','#2e6f95':'ce',
    '#0072b2':'az','#b45309':'oc','#3fa7a0':'te','#d55e00':'na','#009e73':'ve','#e69f00':'oc','#15803d':'ve','#dc2626':'ro','#cc79a7':'mo','#56b4e9':'ce','#b91c1c':'ro','#aeb8c2':'gr','#c0392b':'ro',
    '#3d68ae':'ce','#db2777':'mo','#3b82f6':'ce','#9db3d1':'cl','#b42318':'ro','#d97706':'oc','#e07a2f':'na','#16a34a':'ve','#48c76e':'ve','#809fd2':'ce','#2a9d8f':'te','#8b5cf6':'mo','#fb923c':'na','#4ade80':'ve',
    '#e63946':'ro','#7b2cbf':'mo','#f4a261':'na','#65a30d':'li','#c2410c':'na','#c98a8a':'rc','#475569':'gr','#3730a3':'az','#d99300':'oc','#0891b2':'te','#0e7490':'te','#457b9d':'ce','#7bb274':'li','#1a3d8f':'az','#f97316':'na','#eab308':'oc'};
  var C={az:['#1E4976','#7FB0E6'],ve:['#2E8B57','#4CC38A'],ce:['#5B8FC7','#A9C8EC'],oc:['#C98A1B','#E8B54A'],ro:['#B4492F','#EE8A6E'],te:['#2F8C8C','#5CC4C0'],mo:['#7A5C8E','#C0A2D6'],na:['#CF6F2E','#F0A267'],li:['#7C9A2E','#B7D362'],gr:['#94A3B8','#8296B0'],cl:['#A9C0DA','#5C7CA3'],rc:['#CC9A8C','#A9705F']};
  function osc(){return !!(document.body&&document.body.classList.contains('dark'));}
  var INV={};for(var k in C){INV[C[k][0].toLowerCase()]=k;INV[C[k][1].toLowerCase()]=k;}
  function hex2(n){return ('0'+Math.round(n).toString(16)).slice(-2);}
  function uno(v){
    if(typeof v!=='string')return v;
    var s=v.trim().toLowerCase(),a='',b=s,m;
    if((m=/^rgba?\(\s*(\d+)[ ,]+(\d+)[ ,]+(\d+)(?:[ ,\/]+([\d.]+))?\s*\)$/.exec(s))){b='#'+hex2(+m[1])+hex2(+m[2])+hex2(+m[3]);a=m[4]!=null&&+m[4]<1?hex2(+m[4]*255):'';}
    else if(/^#[0-9a-f]{8}$/.test(s)){a=s.slice(7);b=s.slice(0,7);}
    var n=M[b]||INV[b];if(!n)return v;
    if(parseInt(a,16)>=0x88)a='';           /* las barras semitransparentes ensuciaban el color: quedan sólidas */
    return C[n][osc()?1:0]+a;
  }
  function col(v){return Array.isArray(v)?v.map(uno):uno(v);}
  function tinta(n){try{return getComputedStyle(document.body).getPropertyValue(n).trim();}catch(e){return '';}}
  var LETRA="'Instrument Sans',system-ui,-apple-system,'Segoe UI',sans-serif";
  var P=['backgroundColor','borderColor','pointBackgroundColor','pointBorderColor','hoverBackgroundColor'];
  /* un color por barra no significaba nada en estos gráficos (el nombre ya está en el eje): van de un solo color */
  var UNO=/^(fichaChartVacantes|fichaChartLaboral|chartInfra|chartSalud|chartFunnel|chartCensoMigra|chartAccEje|isChEje|chartPrioridadesInt|visitDailyChart|chartInstVolumen|chartInstDirecciones|chartNNA|chartNNAPartic|chartInstPersonas)$/;
  function parte(t){t=String(t);if(t.length<=16)return t;var r=[],l='';t.split(' ').forEach(function(w){if(l&&(l+' '+w).length>16){r.push(l);l=w;}else l=l?l+' '+w:w;});r.push(l);return r;}
  window.DS_GRAF=function(cfg,cv){
    try{
      if(!cfg||!cfg.data)return;var cel=window.innerWidth<700;var tipo=cfg.type,ods=cv&&/ods/i.test(cv.id||''),tx=tinta('--tx')||'#14243A',t2=tinta('--tx-2')||'#475569',rj=tinta('--chart-grid')||'rgba(20,36,58,.08)',sup=tinta('--superficie')||'#fff';
      (cfg.data.datasets||[]).forEach(function(d){
        var t=d.type||tipo;if(!ods)P.forEach(function(p){if(d[p]!=null&&typeof d[p]!=='function')d[p]=col(d[p]);});
        /* los tramos de edad tienen orden: van de claro a oscuro en un solo tono */
        if(cv&&cv.id==='chartNNAAge'){d.backgroundColor=osc()?['#DCE8F7','#A9C8EC','#5B8FC7']:['#A9C4E4','#5B8FC7','#1E4976'];}
        /* categorías del diagnóstico institucional que todavía usaban azules y negros fuera del sistema */
        if(cv&&/^chartInst/.test(cv.id)&&d.backgroundColor){var az=function(v){var m={'#2563eb':'az','#6087c7':'ce','#1e293b':'gr'}[String(v).toLowerCase().slice(0,7)];return m?C[m][osc()?1:0]:v;};d.backgroundColor=Array.isArray(d.backgroundColor)?d.backgroundColor.map(az):az(d.backgroundColor);}
        if(t==='bar'){if(cv&&UNO.test(cv.id)&&Array.isArray(d.backgroundColor))d.backgroundColor=C.az[osc()?1:0];if(typeof d.borderWidth!=='object')d.borderWidth=0;d.borderRadius=3;if(d.maxBarThickness==null)d.maxBarThickness=36;}
        if(t==='doughnut'||t==='pie'){d.borderColor=sup;d.borderWidth=2;d.hoverOffset=4;}
        if(t==='line'){if(d.borderWidth==null||d.borderWidth>2.5)d.borderWidth=2.5;d.borderCapStyle='round';d.borderJoinStyle='round';if(d.pointRadius==null||d.pointRadius>3)d.pointRadius=3;d.pointHoverRadius=6;}
      });
      var o=cfg.options=cfg.options||{};if(tipo==='doughnut'&&o.cutout==null)o.cutout='64%';
      /* los anillos ocupaban 420 px de alto para dos o tres categorías */
      if((tipo==='doughnut'||tipo==='pie')&&cv&&cv.style)cv.style.setProperty('max-height','280px','important');
      for(var k in (o.scales||{})){var s=o.scales[k];if(!s||typeof s!=='object')continue;
        s.ticks=s.ticks||{};if(typeof s.ticks.color!=='function')s.ticks.color=t2;var f=s.ticks.font||{};if(typeof f==='object')s.ticks.font={family:LETRA,size:Math.max(12,f.size||12),weight:'400'};
        s.border=s.border||{};s.border.display=false;if(s.grid&&s.grid.display===false){}else{s.grid=s.grid||{};if(typeof s.grid.color!=='function')s.grid.color=rj;s.grid.drawTicks=false;}
        if(s.ticks.padding==null)s.ticks.padding=8;
        if(s.title&&s.title.display){s.title.color=t2;s.title.font={family:LETRA,size:13,weight:'400'};}
        /* con muchas barras el eje saltaba un nombre de cada dos: se muestran todos y el alto acompaña */
        var nb=(cfg.data.labels||[]).length;
        if(tipo==='bar'&&k==='y'&&o.indexAxis==='y'&&nb>12){s.ticks.autoSkip=false;if(cv&&cv.style&&cv.closest&&cv.closest('.viz-card'))cv.style.setProperty('max-height',(nb*20+40)+'px','important');}
        /* en el celular los nombres largos se cortaban en el borde: se parten en líneas de hasta 16 letras */
        if(cel&&tipo==='bar'&&k==='y'&&o.indexAxis==='y'&&!s.ticks.callback)s.ticks.callback=function(v){return parte(this.getLabelForValue(v));};
        if(cel&&s.pointLabels&&!s.pointLabels.callback)s.pointLabels.callback=parte;
        if(s.pointLabels){s.pointLabels.color=tx;s.pointLabels.font={family:LETRA,size:cel?12:13};if(s.angleLines)s.angleLines.color=rj;}}
      var p=o.plugins=o.plugins||{};
      if(p.legend!==false){p.legend=p.legend||{};var l=p.legend.labels=p.legend.labels||{};l.color=tx;l.font={family:LETRA,size:13,weight:'400'};l.usePointStyle=true;l.pointStyle='rectRounded';l.boxWidth=10;l.boxHeight=10;l.padding=16;}
      var tt=p.tooltip;if(tt!==false){tt=p.tooltip=tt||{};tt.backgroundColor=tinta('--chart-tooltip-bg')||'#0B1F35';tt.titleColor='#fff';tt.bodyColor='#E3EAF2';tt.footerColor='#C9D6E4';tt.padding=12;tt.cornerRadius=8;tt.boxPadding=6;tt.titleFont={family:LETRA,size:14,weight:'700'};tt.bodyFont={family:LETRA,size:14};tt.footerFont={family:LETRA,size:13,weight:'400'};tt.usePointStyle=true;tt.borderWidth=0;}
      if(o.animation!==false&&!(o.animation&&o.animation.duration)){o.animation=matchMedia('(prefers-reduced-motion:reduce)').matches?false:{duration:500};}
    }catch(e){}
  };
  /* al cambiar de tema se vuelven a pedir los colores de cada gráfico ya dibujado */
  window.DS_GRAF_TEMA=function(ch){try{var c=ch.config&&ch.config._config||ch.config;window.DS_GRAF(c,ch.canvas);}catch(e){}};
})();
