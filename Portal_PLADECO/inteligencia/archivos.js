/* inteligencia/archivos.js · Excel (.xlsx), CSV, impresión y código QR hechos en el navegador, sin librerías externas. */
(()=>{
'use strict';
const I=window.Intel,x=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])).replace(/[\x00-\x08\x0b\x0c\x0e-\x1f]/g,'');
const baja=(n,b)=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=n;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),6000);};
const slug=s=>I.norm(s).replace(/ /g,'-').slice(0,70);
/* una celda que empieza con = + - @ se abre como fórmula en las planillas: se antepone un apóstrofo */
const seg=v=>typeof v==='string'&&/^[=+\-@\t]/.test(v)?"'"+v:v;
const csv=(n,filas)=>baja(slug(n)+'.csv',new Blob(['\ufeff'+filas.map(f=>f.map(v=>{v=v==null?'':typeof v==='number'?String(v).replace('.',','):String(seg(v));return /[;"\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v;}).join(';')).join('\r\n')],{type:'text/csv;charset=utf-8'}));
/* ── zip sin compresión ── */
const T=(()=>{const t=[];for(let n=0;n<256;n++){let c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;t[n]=c>>>0;}return t;})(),crc=b=>{let c=0xFFFFFFFF;for(const q of b)c=T[(c^q)&255]^(c>>>8);return (c^0xFFFFFFFF)>>>0;};
function zip(ar){const E=new TextEncoder(),P=[],C=[];let o=0;const d=new Date(),h=(d.getHours()<<11)|(d.getMinutes()<<5),f=((d.getFullYear()-1980)<<9)|((d.getMonth()+1)<<5)|d.getDate();
  const cab=(sig,n,b,extra)=>{const v=new DataView(new ArrayBuffer(sig===0x04034b50?30:46));let p=0;const w=(x,s)=>{s===4?v.setUint32(p,x,true):v.setUint16(p,x,true);p+=s;};w(sig,4);if(sig!==0x04034b50)w(20,2);w(20,2);w(0x800,2);w(0,2);w(h,2);w(f,2);w(crc(b),4);w(b.length,4);w(b.length,4);w(n.length,2);w(0,2);if(sig!==0x04034b50){w(0,2);w(0,2);w(0,2);w(0,4);w(extra,4);}return new Uint8Array(v.buffer);};
  ar.forEach(([n,t])=>{const N=E.encode(n),b=t instanceof Uint8Array?t:E.encode(t);C.push(cab(0x02014b50,N,b,o),N);const k=cab(0x04034b50,N,b);P.push(k,N,b);o+=k.length+N.length+b.length;});
  const tc=C.reduce((a,b)=>a+b.length,0),v=new DataView(new ArrayBuffer(22));v.setUint32(0,0x06054b50,true);v.setUint16(8,ar.length,true);v.setUint16(10,ar.length,true);v.setUint32(12,tc,true);v.setUint32(16,o,true);return new Blob([...P,...C,new Uint8Array(v.buffer)]);}
/* hojas: [{n:nombre, f:[[celdas]], a:[anchos]}]. La primera fila va en negrita y queda fija */
function xlsx(nombre,hojas){
  const col=i=>{let s='';for(i++;i;i=(i-1)/26|0)s=String.fromCharCode(65+(i-1)%26)+s;return s;},us={};
  hojas=hojas.map(h=>{let n=h.n.replace(/[\\/?*[\]:]/g,' ').slice(0,31),k=2;while(us[n])n=h.n.slice(0,28)+' '+k++;us[n]=1;return {...h,n};});
  const hoja=h=>{const A=h.a||(h.f[0]||[]).map((_,c)=>Math.min(60,Math.max(10,...h.f.slice(0,60).map(f=>String(f[c]??'').length+2))));return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>'+A.map((w,i)=>'<col min="'+(i+1)+'" max="'+(i+1)+'" width="'+w+'" customWidth="1"/>').join('')+'</cols><sheetData>'+h.f.map((f,r)=>'<row r="'+(r+1)+'">'+f.map((v,c)=>v==null||v===''?'':typeof v==='number'&&isFinite(v)?'<c r="'+col(c)+(r+1)+'" s="'+(v%1?2:3)+'"><v>'+v+'</v></c>':'<c r="'+col(c)+(r+1)+'" s="'+(r?4:1)+'" t="inlineStr"><is><t xml:space="preserve">'+x(v)+'</t></is></c>').join('')+'</row>').join('')+'</sheetData></worksheet>';};
  const R='http://schemas.openxmlformats.org/officeDocument/2006/relationships',P='http://schemas.openxmlformats.org/package/2006/',H='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',M='application/vnd.openxmlformats-officedocument.spreadsheetml.';
  const z=zip([['[Content_Types].xml',H+'<Types xmlns="'+P+'content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="'+M+'sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="'+M+'styles+xml"/>'+hojas.map((_,i)=>'<Override PartName="/xl/worksheets/sheet'+(i+1)+'.xml" ContentType="'+M+'worksheet+xml"/>').join('')+'</Types>'],
   ['_rels/.rels',H+'<Relationships xmlns="'+P+'relationships"><Relationship Id="rId1" Type="'+R+'/officeDocument" Target="xl/workbook.xml"/></Relationships>'],
   ['xl/workbook.xml',H+'<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="'+R+'"><sheets>'+hojas.map((h,i)=>'<sheet name="'+x(h.n)+'" sheetId="'+(i+1)+'" r:id="rId'+(i+1)+'"/>').join('')+'</sheets></workbook>'],
   ['xl/_rels/workbook.xml.rels',H+'<Relationships xmlns="'+P+'relationships">'+hojas.map((_,i)=>'<Relationship Id="rId'+(i+1)+'" Type="'+R+'/worksheet" Target="worksheets/sheet'+(i+1)+'.xml"/>').join('')+'<Relationship Id="rId'+(hojas.length+1)+'" Type="'+R+'/styles" Target="styles.xml"/></Relationships>'],
   ['xl/styles.xml',H+'<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><numFmts count="1"><numFmt numFmtId="164" formatCode="#,##0.0##"/></numFmts><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><color rgb="FFFFFFFF"/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF102D4A"/></patternFill></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="5"><xf/><xf fontId="1" fillId="2" applyFont="1" applyFill="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="164" applyNumberFormat="1"/><xf numFmtId="0" applyNumberFormat="1"/><xf applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs></styleSheet>'],
   ...hojas.map((h,i)=>['xl/worksheets/sheet'+(i+1)+'.xml',hoja(h)])]);
  baja(slug(nombre)+'.xlsx',new Blob([z],{type:'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'}));
}
/* ── código QR, modo byte, corrección M, versiones 1 a 12 ── */
const QC=[0,10,16,26,18,24,16,18,22,22,26,30,22],QB=[0,1,1,1,2,2,4,4,4,5,5,5,8],QT=[0,26,44,70,100,134,172,196,242,292,346,404,466];
function qr(txt){
  const D=[...new TextEncoder().encode(txt)];let v=1;const cap=v=>QT[v]-QC[v]*QB[v];while(v<13&&D.length+(v<10?2:3)>cap(v))v++;if(v>12)return null;
  const bits=[],pb=(n,l)=>{for(let i=l-1;i>=0;i--)bits.push(n>>>i&1);};pb(4,4);pb(D.length,v<10?8:16);D.forEach(b=>pb(b,8));const C=cap(v)*8;pb(0,Math.min(4,C-bits.length));while(bits.length%8)bits.push(0);for(let p=0xEC;bits.length<C;p^=0xEC^0x11)pb(p,8);
  const by=[];for(let i=0;i<bits.length;i+=8)by.push(parseInt(bits.slice(i,i+8).join(''),2));
  const mul=(a,b)=>{let z=0;for(let i=7;i>=0;i--){z=(z<<1)^((z>>>7)*0x11D);z^=((b>>>i)&1)*a;}return z;},g=Array(QC[v]).fill(0);g[QC[v]-1]=1;let r=1;for(let i=0;i<QC[v];i++){for(let j=0;j<g.length;j++){g[j]=mul(g[j],r);if(j+1<g.length)g[j]^=g[j+1];}r=mul(r,2);}
  const nb=QB[v],lg=Math.floor(QT[v]/nb),cortos=nb-QT[v]%nb,B=[];let k=0;for(let i=0;i<nb;i++){const l=lg-QC[v]+(i<cortos?0:1),d=by.slice(k,k+l);k+=l;const e=Array(QC[v]).fill(0);d.forEach(b=>{const f=b^e.shift();e.push(0);g.forEach((c,j)=>e[j]^=mul(c,f));});B.push([d,e]);}
  const F=[];for(let i=0;i<=lg;i++)B.forEach(b=>{if(i<b[0].length)F.push(b[0][i]);});for(let i=0;i<QC[v];i++)B.forEach(b=>F.push(b[1][i]));
  const n=v*4+17,M=Array.from({length:n},()=>Array(n).fill(0)),R=Array.from({length:n},()=>Array(n).fill(0)),s=(x,y,c)=>{if(x>=0&&y>=0&&x<n&&y<n){M[y][x]=c?1:0;R[y][x]=1;}};
  for(let i=0;i<n;i++){s(6,i,i%2===0);s(i,6,i%2===0);}[[3,3],[n-4,3],[3,n-4]].forEach(([cx,cy])=>{for(let y=-4;y<=4;y++)for(let x=-4;x<=4;x++){const d=Math.max(Math.abs(x),Math.abs(y));s(cx+x,cy+y,d!==2&&d!==4);}});
  if(v>1){const na=Math.floor(v/7)+2,st=v===32?26:Math.ceil((v*4+4)/(na*2-2))*2,P=[6];for(let p=n-7;P.length<na;p-=st)P.splice(1,0,p);P.forEach((a,i)=>P.forEach((b,j)=>{if((i===0&&j===0)||(i===0&&j===na-1)||(i===na-1&&j===0))return;for(let y=-2;y<=2;y++)for(let x=-2;x<=2;x++)s(a+x,b+y,Math.max(Math.abs(x),Math.abs(y))!==1);}));}
  const fmt=m=>{let d=m,r=d;for(let i=0;i<10;i++)r=(r<<1)^((r>>>9)*0x537);const b=(d<<10|r)^0x5412,z=i=>b>>>i&1;for(let i=0;i<=5;i++)s(8,i,z(i));s(8,7,z(6));s(8,8,z(7));s(7,8,z(8));for(let i=9;i<15;i++)s(14-i,8,z(i));for(let i=0;i<8;i++)s(n-1-i,8,z(i));for(let i=8;i<15;i++)s(8,n-15+i,z(i));s(8,n-8,1);};fmt(0);
  if(v>=7){let r=v;for(let i=0;i<12;i++)r=(r<<1)^((r>>>11)*0x1F25);const b=v<<12|r;for(let i=0;i<18;i++){const a=n-11+i%3,c=Math.floor(i/3);s(a,c,b>>>i&1);s(c,a,b>>>i&1);}}
  let i=0;for(let d=n-1;d>=1;d-=2){if(d===6)d=5;for(let q=0;q<n;q++)for(let j=0;j<2;j++){const x=d-j,y=((d+1)&2)===0?n-1-q:q;if(!R[y][x]&&i<F.length*8){M[y][x]=F[i>>>3]>>>(7-(i&7))&1;i++;}}}
  /* máscara 0: basta para lectores actuales; se elige la de menor penalización entre las 8 */
  const ms=[(x,y)=>(x+y)%2,(x,y)=>y%2,(x,y)=>x%3,(x,y)=>(x+y)%3,(x,y)=>(Math.floor(x/3)+Math.floor(y/2))%2,(x,y)=>x*y%2+x*y%3,(x,y)=>(x*y%2+x*y%3)%2,(x,y)=>((x+y)%2+x*y%3)%2];
  const ap=m=>{for(let y=0;y<n;y++)for(let x=0;x<n;x++)if(!R[y][x]&&ms[m](x,y)===0)M[y][x]^=1;},pen=()=>{let p=0,o=0;for(let y=0;y<n;y++){let a=1,b=1;for(let x=0;x<n;x++){o+=M[y][x];if(x){a=M[y][x]===M[y][x-1]?a+1:1;b=M[x][y]===M[x-1][y]?b+1:1;p+=(a===5?3:a>5?1:0)+(b===5?3:b>5?1:0);if(y&&M[y][x]===M[y-1][x]&&M[y][x]===M[y][x-1]&&M[y][x]===M[y-1][x-1])p+=3;}}}return p+Math.floor(Math.abs(o*20-n*n*10)/(n*n))*10;};
  let mejor=0,mp=1/0;for(let m=0;m<8;m++){ap(m);fmt(m);const p=pen();if(p<mp){mp=p;mejor=m;}ap(m);}ap(mejor);fmt(mejor);return M;
}
const qrSVG=(t,px)=>{const m=qr(t);if(!m)return '';const n=m.length+8;return '<svg viewBox="0 0 '+n+' '+n+'" width="'+(px||96)+'" height="'+(px||96)+'" role="img" aria-label="Código QR que abre esta página" shape-rendering="crispEdges"><path fill="#fff" d="M0 0h'+n+'v'+n+'H0z"/><path fill="#000" d="'+m.map((f,y)=>f.map((c,x)=>c?'M'+(x+4)+' '+(y+4)+'h1v1h-1z':'').join('')).join('')+'"/></svg>';};
/* ── impresión: se arma el documento aparte del portal y se manda a imprimir o guardar en PDF ── */
function imprime(html,o={}){
  let d=document.getElementById('it-imp');if(d)d.remove();d=document.createElement('div');d.id='it-imp';d.innerHTML='<style media="print">@page{size:'+(o.pagina||'letter portrait')+';margin:'+(o.margen||'16mm 15mm 18mm')+(o.pie===false?'':';@bottom-right{content:"Página " counter(page) " de " counter(pages);font:9pt "Instrument Sans",Arial}')+'}</style>'+html;document.body.appendChild(d);document.body.classList.add('it-imprime');
  const t=document.title;if(o.titulo)document.title=o.titulo;const fin=()=>{document.body.classList.remove('it-imprime');document.title=t;d.remove();removeEventListener('afterprint',fin);};addEventListener('afterprint',fin);
  const im=[...d.querySelectorAll('img')].map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r;}));return Promise.race([Promise.all(im),new Promise(r=>setTimeout(r,3000))]).then(()=>new Promise(r=>setTimeout(r,60))).then(()=>{window.print();setTimeout(fin,60000);});
}
const ver=()=>{const v=/v\d+\.\d+/.exec((document.getElementById('swVerTxt')||{}).textContent||'');return v?'versión '+v[0]:'versión en línea';};
const cabeza=(t,s)=>'<header class="im-cab"><img src="escudo-rengo.svg" alt="Municipalidad de Rengo" height="56"><img src="Logo-Pladeco-Color-420.webp" alt="PLADECO Rengo" height="44"><div><h1>'+I.esc(t)+'</h1>'+(s?'<p>'+I.esc(s)+'</p>':'')+'</div></header>';
const cola=(u,extra)=>'<footer class="im-pie"><div>'+(extra||'')+'<p>Documento generado el '+new Date().toLocaleString('es-CL',{dateStyle:'long',timeStyle:'short'})+' desde el Portal PLADECO, '+ver()+'. No tiene firma ni aprobación municipal. Verifica las cifras en sus fuentes antes de usarlas en un trámite.</p><p>'+I.esc(u)+'</p></div>'+qrSVG(u,96)+'</footer>';
I.registra('archivos',{baja,slug,csv,xlsx,qr,qrSVG,imprime,cabeza,cola,ver});
})();
