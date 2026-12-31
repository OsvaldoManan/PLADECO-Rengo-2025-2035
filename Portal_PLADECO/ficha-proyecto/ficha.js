/* Historia de cada proyecto: una ficha por proyecto con lo que dicen el Banco Integrado, SUBDERE y las cuentas públicas. Datos: fichas.json (fichas.py). */
(function(){
var SEC=document.getElementById('historia-proyecto');if(!SEC)return;
var D=null,POR={},SEL='',PIDE='',n=12,F={q:'',f:'',r:false},CARGA=null,yaP=false;
var $=function(i){return document.getElementById(i);},
 e=function(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});},
 ll=function(t){return String(t||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();},
 nf=function(x,d){return x.toLocaleString('es-CL',{maximumFractionDigits:d||0,useGrouping:'always'});},
 MES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],
 fe=function(t){var m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(t||'');return m?(+m[3])+' de '+MES[m[2]-1]:'';},
 fa=function(t){return fe(t)?fe(t)+' de '+t.slice(0,4):'';},
 mm=function(p){if(!p)return '';var x=p/1e6;return x<1?'$'+nf(p):nf(x,x<100?1:0)+(nf(x,x<100?1:0)==='1'?' millón de pesos':' millones de pesos');},
 may=function(t){return t.charAt(0).toUpperCase()+t.slice(1);},
 an=function(p){return p.a[0]===p.a[1]?''+p.a[0]:p.a[0]+' a '+p.a[1];},
 FN={b:'Banco Integrado',s:'SUBDERE',m:'Cuentas públicas'},
 RES={RS:'Recomendado favorablemente.',OT:'Objetado técnicamente.',FI:'Le faltaba información.',IN:'Incumplía una norma.'},
 PAR={0:'perfil',1:'prefactibilidad',2:'factibilidad',3:'diseño',4:'ejecución',5:'operación'},
 ETB={Ejecucion:'Ejecución',Diseno:'Diseño'},
PRO={PMU:'Mejoramiento Urbano (PMU)',PMB:'Mejoramiento de Barrios (PMB)',PTRAC:'Tenencia Responsable de Animales',FRC:'Recuperación de Ciudades','PMB-IRA':'PMB tradicional'},
 COMO=['mismo código','mismo nombre y años compatibles','nombre, lugar y años revisados a mano'];
function fu(p){return ['b','s','m'].filter(function(k){return p[k];});}
function tags(p){return fu(p).map(function(k){return FN[k];}).join(', ');}
/* lo más reciente que informa cada fuente; nunca se deduce que una obra esté terminada */
function ultimo(p){
 if(p.h)return [p.h[0]+'.',p.b&&p.m?'Banco Integrado y Cuenta Pública 2025':p.s?'SUBDERE'+(p.m?' y cuentas públicas':''):p.m?'Cuentas públicas':'Banco Integrado, al 30 de noviembre de 2026'];
 var l=[],m=p.m&&p.m[p.m.length-1],s=p.s&&p.s[p.s.length-1],b=p.b&&p.b.h[p.b.h.length-1];
 var mt=(p.m||[]).filter(function(x){return x[1]==='Terminado';}).pop(),ex=mt&&s&&!s.r?' La cuenta pública '+D.docs[mt[3]][2]+' lo da por terminado.':'';
 if(s)return [(s.r?'Recibió una asignación en '+s.a+'. La fuente no dice si se hizo.':/^proyecto cerrado$/i.test(s.e)?'Proyecto cerrado administrativamente.':s.e.replace(/\.$/,'')+'.')+ex,s.r?'SUBDERE, registro 2009-2013':'SUBDERE, al 30 de diciembre de 2026'+(ex?', y cuentas públicas':'')];
 if(m&&(!b||m[0]>=b[0]))return [m[1]+' en '+m[0]+'.','Cuenta pública '+D.docs[m[3]][2]];
 return ['En el Banco figura en etapa de '+(ETB[p.b.e]||p.b.e).toLowerCase()+'. Se postuló por última vez para '+b[0]+'.','Banco Integrado de Proyectos'];}
/* línea de tiempo: [año, orden, fuente, texto, enlace] */
function linea(p){var l=[];
 if(p.b)p.b.h.forEach(function(h){var t=h[1]>=0?'Pidió fondos para '+PAR[h[1]]:'Figura entre las iniciativas del año';if(h[3])t+=': '+mm(h[3]*1000);if(h[4]&&h[4]!==h[3])t+=(h[3]?', de un costo total de ':', con un costo total de ')+mm(h[4]*1000);t+='.';
  t+=h[2]?' '+(RES[h[2]]||'Resultado «'+h[2]+'», que la fuente no describe.'):h[1]>=0?' Sin resultado informado.':'';l.push([h[0],0,'b',t,h[5]?'Fuente de recursos que pidió: '+h[5].toLowerCase()+'.':'']);});
 (p.s||[]).forEach(function(s){var u=p.s.length>1?', con el código '+s.c:'';if(s.r){l.push([s.a,1,'s','Se le asignaron '+mm(s.m)+u+'.','']);return;}
  [['pr','Se presentó'],['ap','Se aprobó'],['te','Terminaba el plazo del contrato'],['ci','Se cerró administrativamente']].forEach(function(k,i){if(s[k[0]])l.push([+s[k[0]].slice(0,4),1+ +s[k[0]].slice(5,7)/20+ +s[k[0]].slice(8)/1000,'s',k[1]+' el '+fe(s[k[0]])+u+'.','']);});
  if(!s.pr&&!s.ap&&!s.te&&!s.ci)l.push([s.a,1,'s','Figura en la plataforma'+u+'.','']);});
 var v={};(p.m||[]).forEach(function(m){var k=[m[0],m[1],m[2],m[3]].join('|');if(v[k]){v[k][5].push([m[3],m[4]]);return;}v[k]=[m[0],2,'m',m[1]+(m[2]?', '+mm(m[2]):'')+'.','',[[m[3],m[4]]]];l.push(v[k]);});
 return l.sort(function(a,b){return a[0]-b[0]||a[1]-b[1];});}
function pag(x){var d=D.docs[x[0]],t='Cuenta pública '+d[2]+', página '+x[1];return d[1]?'<a href="'+e(d[1])+'#page='+x[1]+'" target="_blank" rel="noopener noreferrer">'+t+'</a>':t;}
function montos(p){var r=[],b=p.b&&p.b.h.filter(function(h){return h[4];}).pop(),m=(p.m||[]).filter(function(x){return x[2];}).pop();
 if(b)r.push(['Banco Integrado','Costo total informado para '+b[0],mm(b[4]*1000)]);
 (p.s||[]).forEach(function(s){var u=p.s.length>1?', código '+s.c:'';if(s.m)r.push(['SUBDERE','Aporte'+u,mm(s.m)]);if(s.co)r.push(['SUBDERE','Contratado'+u,mm(s.co)]);if(s.tr)r.push(['SUBDERE','Entregado al municipio'+u,mm(s.tr)]);if(s.re)r.push(['SUBDERE','Rendido'+u,mm(s.re)]);if(s.rg)r.push(['SUBDERE','Devuelto'+u,mm(s.rg)]);});
 if(m)r.push(['Cuentas públicas','Último monto escrito, '+m[0],mm(m[2])]);return r;}
function enl(c){return '#historia-proyecto/'+encodeURIComponent(c);}
function ficha(p){var u=ultimo(p),L=linea(p),M=montos(p),f=function(t,v){return v?'<div><dt>'+t+'</dt><dd>'+v+'</dd></div>':'';},a=0,fa_='',un=[],r=p.r||[],nom={};
 (p.s||[]).forEach(function(s){if(s.u)un.push('SUBDERE '+s.c+': '+COMO[{codigo:0,nombre:1,revisado:2}[s.u]]+'.');});
 (p.m||[]).forEach(function(m){if(!nom[m[7]]){nom[m[7]]=1;un.push('Cuentas públicas, «'+m[5]+'»: '+COMO[m[6]]+'.');}});
 var rel=function(l){return '<ul class="hp-rel">'+l.map(function(x){return '<li>'+(x[5]?'<a href="#historico-gestion/proyecto/'+e(x[0])+'">':'<a href="'+enl(x[0])+'">')+e(x[2])+'</a> <small>'+(x[5]?'Cuentas públicas':x[1]==='Banco'?'Banco Integrado, código '+e(x[0]):e(x[1])+', código '+e(x[0]))+(x[4]?', '+x[4].replace('-',' a '):'')+'</small></li>';}).join('')+'</ul>';},po=r.filter(function(x){return x[3];}),ot=r.filter(function(x){return !x[3];}),
  mq=p.b?'bip='+p.c:p.s?'subdere='+encodeURIComponent(p.s[0].c):'';
 return '<button type="button" class="hp-bt hp-vol" id="hpVol">Volver a la lista</button><h3 id="hpT" tabindex="-1">'+e(p.n)+'</h3><p class="hp-cod">Código '+e(p.c)+(p.al?'. En SUBDERE: '+p.al.map(e).join(', '):'')+'</p>'+
 '<div class="hp-ult"><strong>Lo último que se sabe</strong><p>'+e(u[0])+'</p><small>'+e(u[1])+'</small></div>'+
 (p.av?'<div class="hp-av"><strong>Por revisar</strong>'+p.av.map(function(t){return '<p>'+e(t)+'</p>';}).join('')+'</div>':'')+
 '<h4>Qué pasó en cada año</h4><ol class="hp-li">'+L.map(function(x){var b=x[0]!==a?'<b>'+x[0]+'</b>':'<b class="sr-only">'+x[0]+'</b>',c=x[0]!==a?' class="hp-an"':'',o=x[0]===a&&x[2]===fa_;a=x[0];fa_=x[2];return '<li'+c+'>'+b+'<div><span class="'+(o?'sr-only':'hp-f hp-'+x[2])+'">'+FN[x[2]]+'</span><p>'+e(x[3])+'</p>'+(x[4]?'<small>'+e(x[4])+'</small>':'')+(x[5]?'<small>'+x[5].map(pag).join('; ')+'</small>':'')+'</div></li>';}).join('')+'</ol>'+
 (p.b&&!p.m&&!p.s?'<p class="hp-no">Estar en el Banco no prueba que la obra se haya aprobado o construido.</p>':'')+
 (M.length?'<h4>Montos según cada fuente</h4><ul class="hp-mo">'+M.map(function(x){return '<li><span>'+e(x[1])+'<small>'+x[0]+'</small></span><b>'+x[2]+'</b></li>';}).join('')+'</ul>'+(M.length>1?'<p class="hp-no">Son montos del mismo proyecto, de distintos años y sin actualizar. No se suman.</p>':''):'')+
 '<h4>Datos del proyecto</h4><dl class="hp-dl">'+f('Dónde',e(may(p.l[0]))+(p.l[1]?'<small>'+e(p.l[1])+'</small>':''))+f('Quién lo formuló',p.b&&e(p.b.q))+f('Sector en el Banco',p.b&&e(p.b.s))+f('Programa',p.s&&e(p.s.map(function(s){return PRO[s.p]||s.p;}).filter(function(x,i,l){return x&&l.indexOf(x)===i;}).join(', ')))+f('Nombre en el Banco',p.no&&e(p.no))+'</dl>'+
 (un.length?'<h4>Cómo se unieron los registros</h4><ul class="hp-un">'+un.map(function(t){return '<li>'+e(t)+'</li>';}).join('')+'</ul>':'')+
 (po.length?'<h4>Podrían ser del mismo proyecto</h4><p class="hp-no">El nombre se parece, pero falta confirmarlo. No están incluidos arriba.</p>'+rel(po):'')+(ot.length?'<h4>Otros proyectos con un nombre parecido</h4>'+rel(ot):'')+
 '<p class="hp-ac">'+(mq?'<a class="hp-bt" href="07_Maqueta_3D/maqueta_3d_rengo.html#'+mq+'">Ver en la maqueta 3D</a>':'')+'<button type="button" class="hp-bt" id="hpCo">Copiar el enlace</button><span id="hpCoR" role="status"></span></p>';}
function pasa(p){var k=fu(p);if(F.f==='3'&&k.length<3||F.f==='2'&&k.length<2||F.f.length===1&&/[bsm]/.test(F.f)&&!p[F.f])return false;if(F.r&&!(p.av||(p.r||[]).some(function(x){return x[3];})))return false;
 if(!F.q)return true;if(!p.x)p.x=ll([p.n,p.no,p.c,(p.al||[]).join(' '),p.l[0],an(p)].concat((p.m||[]).map(function(m){return m[5];})).join(' '));return ll(F.q).trim().split(/\s+/).every(function(w){return p.x.indexOf(w)>=0;});}
function lista(){var l=D.proyectos.filter(pasa),c=$('hpLi');$('hpN').textContent=l.length?nf(l.length)+(l.length===1?' proyecto':' proyectos')+(l.length<D.proyectos.length?' de '+nf(D.proyectos.length):''):'No hay proyectos con esa búsqueda. Prueba con menos palabras o elige «Todas las fuentes».';
 c.innerHTML=l.slice(0,n).map(function(p){return '<li><button type="button" data-c="'+e(p.c)+'"'+(p.c===SEL?' aria-current="true"':'')+'><b>'+e(p.n)+'</b><small>'+an(p)+'. '+tags(p)+'</small></button></li>';}).join('');$('hpMas').hidden=l.length<=n;$('hpMas').textContent='Ver más ('+nf(Math.max(0,l.length-n))+')';}
function abre(c,foco){c=String(c);if(!D){PIDE=c;carga();return;}var p=POR[c];$('hpG').classList.toggle('hp-ab',!!p);if(!p){SEL='';$('hpFi').innerHTML='<p class="hp-no">'+(c?'No hay un proyecto con el código '+e(c)+'. Búscalo por su nombre.':'Elige un proyecto de la lista para ver su historia.')+'</p>';lista();return;}
 SEL=p.c;$('hpFi').innerHTML=ficha(p);lista();
 $('hpVol').onclick=function(){$('hpG').classList.remove('hp-ab');var b=$('hpLi').querySelector('[aria-current]');SEC.scrollIntoView({block:'start'});if(b)b.focus();ruta('');};
 $('hpCo').onclick=function(){var u=location.href.split('#')[0]+enl(p.c),k=function(t){$('hpCoR').textContent=t;};if(navigator.clipboard)navigator.clipboard.writeText(u).then(function(){k('Enlace copiado.');},function(){k(u);});else k(u);};
 if(foco){$('hpT').focus({preventScroll:true});lleva();[400,1200].forEach(function(t){setTimeout(lleva,t);});}}
/* lleva la ficha arriba de la pantalla; se repite porque la página todavía se está acomodando. Se detiene si la persona ya se movió */
var mov=0;['wheel','touchstart','keydown','pointerdown'].forEach(function(t){addEventListener(t,function(){mov=1;},{passive:true});});
function lleva(){if(mov||!SEL)return;var y=$('hpFi').getBoundingClientRect().top-90;if(Math.abs(y)>4)window.scrollTo({top:Math.max(0,scrollY+y),behavior:'instant'});}
/* la dirección muestra el proyecto abierto, para compartirla o volver a ella */
function ruta(c){try{history.replaceState(null,'',c?enl(c):'#historia-proyecto');}catch(x){}}
function csv(){var q=function(t){return '"'+String(t==null?'':t).replace(/"/g,'""')+'"';},f=[['codigo','otros_codigos','proyecto','desde','hasta','fuentes','ultimo_estado','fuente_del_estado','lugar','costo_banco_pesos','aporte_subdere_pesos','ultimo_monto_cuenta_publica_pesos','por_revisar']];
 D.proyectos.filter(pasa).forEach(function(p){var u=ultimo(p),b=p.b&&p.b.h.filter(function(h){return h[4];}).pop(),m=(p.m||[]).filter(function(x){return x[2];}).pop();f.push([p.c,(p.al||[]).join(' | '),p.n,p.a[0],p.a[1],tags(p),u[0],u[1],p.l[0],b?b[4]*1000:'',p.s?p.s.map(function(s){return s.m||'';}).join(' | '):'',m?m[2]:'',(p.av||[]).join(' ')]);});
 return '\ufeff'+f.map(function(x){return x.map(q).join(';');}).join('\r\n');}
function pinta(){var r=D.resumen,dos=D.proyectos.filter(function(p){return fu(p).length>1;}).length;
 $('hpRe').textContent='Aquí están los '+nf(r.total)+' proyectos con código en el Banco o en SUBDERE. '+nf(dos)+' aparecen en más de una fuente, y '+nf(r.tres)+', en las tres.';
 $('hpMe').innerHTML='<p>Se comparan '+nf(r.bip)+' iniciativas del Banco Integrado, 143 registros de SUBDERE y 1.732 de las cuentas públicas. Un registro se une a un proyecto cuando tiene el mismo código ('+r.uniones.codigo+'), el mismo nombre en años compatibles ('+r.uniones.nombre+') o cuando una revisión uno a uno confirmó nombre, lugar y años ('+r.uniones.revisado+').</p><p>Las '+nf(r.posibles)+' coincidencias dudosas se muestran como posibles y no se unen. La revisión se hizo con apoyo de inteligencia artificial y falta que la SECPLAC la valide.</p><p>'+nf(r.sin_unir)+' registros de las cuentas públicas no tienen código ni un proyecto equivalente. Están en <a href="#historico-gestion">Rengo en el tiempo</a>.</p><p>El costo del Banco es lo que se pidió, no lo que se gastó. En SUBDERE, «entregado» es dinero transferido al municipio, no avance de la obra.</p><ul>'+D.fuentes.map(function(f){return '<li><a href="'+e(f[2].replace('../',''))+'"'+(/^http/.test(f[2])?' target="_blank" rel="noopener noreferrer"':'')+'>'+e(f[0])+'</a>. '+e(f[1])+'</li>';}).join('')+'</ul>';
 abre(PIDE,!!PIDE);}
function carga(){if(D||CARGA)return;$('hpFi').innerHTML='<p class="hp-no">Cargando los proyectos…</p>';CARGA=fetch('ficha-proyecto/fichas.json').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(d){D=d;d.proyectos.forEach(function(p){POR[p.c]=p;(p.al||[]).forEach(function(c){POR[c]=p;});});pinta();}).catch(function(){CARGA=null;$('hpFi').innerHTML='<p class="hp-no">No se pudieron cargar los proyectos. Revisa la conexión.</p><button type="button" class="hp-bt" id="hpRi">Intentar otra vez</button>';$('hpRi').onclick=carga;});}
$('hpQ').oninput=function(){F.q=this.value;n=12;if(D)lista();};$('hpF').onchange=function(){F.f=this.value;n=12;if(D)lista();};$('hpR').onchange=function(){F.r=this.checked;n=12;if(D)lista();};
$('hpMas').onclick=function(){var i=n;n+=24;lista();var b=$('hpLi').querySelectorAll('button')[i];if(b)b.focus();};
$('hpLi').onclick=function(x){var b=x.target.closest('button');if(!b)return;mov=0;abre(b.dataset.c,true);ruta(b.dataset.c);};
$('hpCs').onclick=function(){if(!D)return;var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv()],{type:'text/csv;charset=utf-8'}));a.download='historia-de-proyectos-rengo.csv';a.click();setTimeout(function(){URL.revokeObjectURL(a.href);},4000);};
/* rutas #historia-proyecto/CÓDIGO: el motor de vistas llama a aplicar() antes de mostrar la vista */
window.__pvSub=window.__pvSub||{};window.__pvSub['historia-proyecto']={aplicar:function(s){try{s=decodeURIComponent(s);}catch(x){}PIDE=s;mov=0;var ir=function(){if(D)abre(s,true);else carga();ruta(s);};setTimeout(ir,130);},estado:function(){return SEL;}};
if('IntersectionObserver' in window){var o=new IntersectionObserver(function(l){if(l.some(function(x){return x.isIntersecting;})){o.disconnect();carga();}},{rootMargin:'300px'});o.observe(SEC);}else carga();
/* la tabla del Banco enlaza cada código con su historia */
[].forEach.call(document.querySelectorAll('#bipT small'),function(s){var m=/^Código (\d+)$/.exec(s.textContent);if(m)s.innerHTML='<a href="'+enl(m[1])+'">Código '+m[1]+', ver su historia</a>';});
window.__historia={csv:csv,datos:function(){return D;},abre:abre,linea:linea,ultimo:ultimo};
/* si la página se abrió directo en un proyecto, el motor de vistas ya pasó antes de que este archivo cargara */
var h=/^#historia-proyecto\/(.+)$/.exec(window.__hashInicial||location.hash);if(h)window.__pvSub['historia-proyecto'].aplicar(h[1]);
})();
