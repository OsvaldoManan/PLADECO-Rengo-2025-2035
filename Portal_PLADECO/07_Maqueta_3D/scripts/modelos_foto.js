 /* ── modelos del centro según fotografías de Wikimedia Commons (ver datos/archivo_visual.json).
    La planta es de OpenStreetMap. Las medidas verticales y las proporciones se estimaron mirando las fotos: no son un levantamiento.
    B = volumen, siempre visible · F = detalle, solo de cerca · V = vidrio ── */
 var F=bulto(),V=bulto();
 /* marco local en metros: x a lo largo de la fachada, y hacia arriba, z hacia afuera */
 function marco(x,y,z,nx,nz){var o=new T.Object3D(),m={};o.position.set(x,y,z);o.rotation.y=Math.atan2(nx,nz);o.scale.setScalar(M);o.updateMatrix();
  m.pon=function(W,ge,c,a,b,d,r){var t=new T.Matrix4().makeTranslation(a||0,b||0,d||0);if(r)t.multiply(new T.Matrix4().makeRotationY(r));W.geo(ge,c,o.matrix.clone().multiply(t));};
  m.cubo=function(W,a,b,d,w,h,e,c){m.pon(W,new T.BoxGeometry(w,h,e),c,a,b+h/2,d);};
  m.ex=function(W,pt,z0,z1,c){var s=pt instanceof T.Shape?pt:new T.Shape(pt.map(function(q){return new T.Vector2(q[0],q[1]);}));m.pon(W,new T.ExtrudeGeometry(s,{depth:z1-z0,bevelEnabled:false,curveSegments:10}),c,0,0,z0);};
  /* banda inclinada a dos aguas: vértice en (0,yc), pendiente p, media luz w, espesor e */
  m.aguas=function(W,w,yc,p,e,z0,z1,c){m.ex(W,[[-w,yc-w*p],[0,yc],[w,yc-w*p],[w,yc-w*p-e],[0,yc-e],[-w,yc-w*p-e]],z0,z1,c);};
  return m;}
 /* fachada entre dos vértices de la planta; x parte en P */
 function dentroQ(q,x,z){var d=false;for(var i=0,j=q.length-1;i<q.length;j=i++)if((q[i][1]>z)!==(q[j][1]>z)&&x<(q[j][0]-q[i][0])*(z-q[i][1])/(q[j][1]-q[i][1])+q[i][0])d=!d;return d;}
 function fachada(P,Q,q,y){var dx=Q[0]-P[0],dz=Q[1]-P[1],l=Math.hypot(dx,dz),nx=-dz/l,nz=dx/l;if(dentroQ(q,(P[0]+Q[0])/2+nx*.0008,(P[1]+Q[1])/2+nz*.0008)){nx=-nx;nz=-nz;}
  var m=marco(P[0],y,P[1],nx,nz),s=nz*dx-nx*dz>=0?1:-1,c=m.cubo;m.L=l*1000;m.cubo=function(W,a,b,d,w,h,e,k){c(W,a*s,b,d,w,h,e,k);};m.s=s;return m;}
 function arco(w,h0){var s=new T.Shape();s.moveTo(-w,0);s.lineTo(w,0);s.lineTo(w,h0);s.absarc(0,h0,w,0,Math.PI,false);s.lineTo(-w,0);return s;}
 function luna(m,W,x,y,r,z,c){var g=new T.CircleGeometry(r,16,0,Math.PI);m.pon(W,g,c,x,y,z);}
 function cruz(m,x,y,z,h,c){m.cubo(F,x,y,z,.16,h,.16,c);m.cubo(F,x,y+h*.62,z,h*.5,.16,.16,c);}

 function basilicaF(q,s){
  var A=q[3],C=q[4],W=q[9],an=Math.hypot(A[0]-C[0],A[1]-C[1])*1000/2,ox=(A[0]+C[0])/2,oz=(A[1]+C[1])/2,nx=-(C[1]-A[1]),nz=C[0]-A[0];if(nx*(ox-W[0])+nz*(oz-W[1])<0){nx=-nx;nz=-nz;}
  var m=marco(ox,s,oz,nx,nz),cr='#E9D3A0',oc='#C79648',cl='#F3E4BC',ve='#54796A',ma='#5B3A24',vi='#39424A',P=.335,i,l;
  /* nave: alto y pendiente de referencia, sin fotografía de los costados */
  m.ex(B,[[-an+.4,0],[an-.4,0],[an-.4,9.3],[0,13.8],[-an+.4,9.3]],-44,-1.6,cr);m.aguas(B,an+.2,14.5,.335,.7,-44.4,-1.7,TE);
  /* frontis a dos aguas con coronación ocre y molduras escalonadas */
  m.ex(B,[[-11.4,0],[11.4,0],[11.4,12.55],[0,16.35],[-11.4,12.55]],-1.6,0,cr);m.aguas(B,11.6,16.9,P,.75,-1.9,.45,oc);
  m.aguas(F,8.4,15.55,P,.4,0,.3,cl);m.aguas(F,7.2,14.75,P,.35,0,.22,cl);m.aguas(F,6,14,P,.3,0,.16,cl);
  [-10.1,-4.7,4.7,10.1].forEach(function(x){m.cubo(F,x,6.4,.14,.42,Math.abs(x)>9?6.1:7.6,.28,oc);});
  /* rosetón de tres óculos */
  m.pon(F,new T.CircleGeometry(1.95,24),'#DDBB79',0,11.75,.05);[[0,12.6],[-.86,11.25],[.86,11.25]].forEach(function(t){m.pon(F,new T.CircleGeometry(.84,18),'#C9BFA6',t[0],t[1],.09);m.pon(F,new T.CircleGeometry(.7,18),vi,t[0],t[1],.13);m.cubo(F,t[0],t[1]-.7,.15,.07,1.4,.04,'#8E8A7C');m.cubo(F,t[0],t[1]-.035,.15,1.4,.07,.04,'#8E8A7C');});
  /* torres laterales */
  [-1,1].forEach(function(k){var x=k*(an-1.75);m.cubo(B,x,0,-1.35,3.5,13.9,3.5,cr);m.cubo(F,x-1.45,0,.45,.5,13.9,.2,oc);m.cubo(F,x+1.45,0,.45,.5,13.9,.2,oc);m.cubo(F,x,13.7,-1.35,3.9,.35,3.9,oc);
   m.pon(B,new T.CylinderGeometry(1.15,2.65,1.25,4,1,false,Math.PI/4),ve,x,14.65,-1.35);[-.45,.45].forEach(function(a){[-.45,.45].forEach(function(b){m.cubo(F,x+a,15.2,-1.35+b,.12,1.2,.12,'#E8E6DC');});});m.cubo(F,x,16.35,-1.35,1.2,.14,1.2,'#E8E6DC');
   m.pon(F,new T.SphereGeometry(.4,10,8),ve,x,16.9,-1.35);cruz(m,x,17.2,-1.35,1.5,'#4A4A44');
   /* puerta lateral en arco y media luna sobre la losa */
   m.ex(F,(function(){var h=arco(1.7,3.2);return h;})().getPoints(10).map(function(t){return [t.x+k*7.6,t.y];}),0,.14,ma);m.cubo(F,k*7.6,0,.16,.08,4.8,.06,'#3B2415');
   m.pon(F,new T.CircleGeometry(2.15,18,0,Math.PI),oc,k*7.6,6.5,.05);luna(m,V,k*7.6,6.5,1.8,.1,'#8FB3C4');for(i=1;i<4;i++)m.pon(F,new T.BoxGeometry(.07,1.75,.05).translate(0,.88,0).rotateZ(-Math.PI/2+i*Math.PI/4),'#E8E1C9',k*7.6,6.5,.14);});
  /* corredor: losa y pilares ocres */
  [-1,1].forEach(function(k){m.cubo(B,k*9.7,5.3,1.9,10.8,1.05,3.8,oc);[5.2,8,11,14.6].forEach(function(x){m.cubo(B,k*x,0,3.4,.62,5.3,.62,oc);});});
  /* portal con arco */
  var h=new T.Shape();h.moveTo(-4.35,0);h.lineTo(-2.6,0);h.lineTo(-2.6,5.4);h.absarc(0,5.4,2.6,Math.PI,0,true);h.lineTo(2.6,0);h.lineTo(4.35,0);h.lineTo(4.35,8);h.lineTo(0,9.75);h.lineTo(-4.35,8);h.lineTo(-4.35,0);m.ex(B,h,.1,4.1,cr);
  m.aguas(B,4.8,10.25,.4,.5,.1,4.45,oc);m.pon(F,new T.TorusGeometry(2.78,.2,5,18,Math.PI),oc,0,5.4,4.12);[-1,1].forEach(function(k){m.cubo(F,k*2.78,0,4.12,.4,5.4,.3,oc);});
  m.cubo(F,0,0,.18,4.6,4.5,.16,ma);for(i=-2;i<=2;i++)m.cubo(F,i*.92,0,.28,.07,4.5,.06,'#3B2415');m.cubo(F,0,4.5,.2,5.1,.7,.24,cr);luna(m,V,0,5.4,2.3,.22,'#4C6270');for(i=1;i<6;i++)m.pon(F,new T.BoxGeometry(.08,2.25,.05).translate(0,1.12,0).rotateZ(-Math.PI/2+i*Math.PI/6),'#2E2A25',0,5.4,.27);
  /* campanario metálico verde, de ocho lados y abierto */
  m.pon(B,new T.CylinderGeometry(2.35,2.5,.5,8),ve,0,16.6,-4);for(i=0;i<8;i++){l=i*Math.PI/4+Math.PI/8;m.cubo(B,2.15*Math.cos(l),16.6,-4+2.15*Math.sin(l),.3,4.6,.3,ve);
   var a=l,b=l+Math.PI/4,mx=2.15*(Math.cos(a)+Math.cos(b))/2,mz=2.15*(Math.sin(a)+Math.sin(b))/2,g=Math.atan2(mx,mz);[17.6,18.9,20.6].forEach(function(y){m.pon(F,new T.BoxGeometry(1.65,.14,.1),ve,mx,y,-4+mz,g);});[-1,1].forEach(function(k){m.pon(F,new T.BoxGeometry(.09,2,.07).rotateZ(k*.72),ve,mx,19.75,-4+mz,g);});}
  m.pon(F,new T.CylinderGeometry(.35,.6,.9,10),'#7A6A45',0,19.3,-4);m.pon(B,new T.CylinderGeometry(1.35,3,1.35,8),ve,0,21.85,-4);m.pon(B,new T.CylinderGeometry(.35,1.35,.55,8),ve,0,22.8,-4);m.pon(B,new T.SphereGeometry(.5,12,8),'#6B7F72',0,23.5,-4);
  m.cubo(B,0,23.9,-4,.18,2.5,.18,ve);m.cubo(B,0,25.3,-4,1.5,.18,.18,ve);
  /* reja del antejardín */
  for(i=-15.5;i<=15.5;i+=.5)m.cubo(F,i,.1,5.6,.05,Math.abs(i)<3?2.7-Math.abs(i)*.12:2.1,.05,'#2F3231');[.35,1.95].forEach(function(y){m.cubo(F,0,y,5.6,31,.07,.06,'#2F3231');});}

 /* salón parroquial: teja y corredor con pilares hacia la plaza */
 function parroquialF(rs,s,H){var q=rs[0],m=fachada(q[2],q[3],q,s),n=Math.round(m.L/3.1),i;faldon(rs,s+H,'#9A5E45');m.cubo(B,m.L/2,2.55,1.1,m.L,.16,2.6,'#9A5E45');m.cubo(F,m.L/2,2.7,.6,m.L,.16,1.6,'#A56A4F');
  for(i=0;i<=n;i++)m.cubo(F,.3+(m.L-.6)*i/n,0,2.1,.2,2.6,.2,'#5E4531');for(i=0;i<n;i++)m.cubo(F,(i+.5)*m.L/n,i%3===1?0:.8,.05,1.1,i%3===1?2.2:1.4,.1,'#54392A');m.cubo(F,m.L/2,0,.06,m.L,.5,.1,'#8C6B53');}

 /* teatro: volumen cerrado con costillas verticales y remate en voladizo; solo la fachada fotografiada */
 function teatroF(q,s,H){var o=D.MO.filter(function(e){return e[0]==='pileta';})[0],px=X(o[1]),pz=Z(o[2]),k=0,mn=9;q.forEach(function(a,i){var b=q[(i+1)%q.length],d=Math.hypot((a[0]+b[0])/2-px,(a[1]+b[1])/2-pz);if(d<mn){mn=d;k=i;}});
  var m=fachada(q[k],q[(k+1)%q.length],q,s),L=m.L,n=9,i;m.cubo(B,L/2,H-1.5,.7,L+.4,2.3,1.6,'#A8907B');m.cubo(F,L/2,H-1.62,.75,L+.2,.14,1.5,'#6F5D50');for(i=0;i<=n;i++)m.cubo(F,.3+(L-.6)*i/n,3.1,.35,.42,H-4.6,.7,'#9A826E');
  m.cubo(V,L/2,.1,.06,L-2,2.6,.1,'#46525A');for(i=0;i<=6;i++)m.cubo(F,1+(L-2)*i/6,0,.2,.28,2.9,.3,'#8A7462');m.cubo(F,L/2,2.8,1,L*.55,.25,2.2,'#8A7462');}

 /* estación: muros claros con zócalo ocre, techo de zinc y alero de madera */
 function estacionF(rs,s,H){var o=mete(rs[0],-1.5*M);faldon(rs,s+H,'#9BA0A0');if(o){B.plano([o],s+H-.05*M,'#8D9291');B.muro(o,s+H-.3*M,s+H-.05*M,'#7A5C40');}rs[0].forEach(function(a,i){var b=rs[0][(i+1)%rs[0].length],m=fachada(a,b,rs[0],s),n=Math.floor(m.L/3.4),j;m.cubo(F,m.L/2,0,.04,m.L,.8,.1,'#C89B47');for(j=0;j<n;j++){m.cubo(F,(j+.5)*m.L/n,j%2?.9:.1,.05,1.1,j%2?1.6:2.4,.1,'#6B4B32');if(o)m.cubo(F,(j+.5)*m.L/n,0,1.35,.16,H*1000-.3,.16,'#6B5038');}});}

 /* edificio consistorial: en las fotos se ven cuatro niveles; OpenStreetMap registra cinco. Se modela lo que se ve */
 function consistorialF(){var q=anillo(D.MUN.p),y=Math.max(alt(D.MUN.u,D.MUN.v)+ALTM,manz(D.MUN.p[0],D.MUN.p[1])),N=4,PB=4.3,P=3.7,H=PB+3*P,bl='#ECEAE4',so='#D5D3CC',me='#343C41',f=mete(q,-.12*M)||q,n=q.length;
  B.muro(q,y-.003,y+H*M,bl);azotea([q],y+H*M,'#BFC0BA',bl);
  function vid(m,x,b,z,w,h,k){var t=azar(k,Math.round(x*3),7),g=['#5B7C86','#4E6F78','#6E929B','#7FA6AE','#476A5F'][Math.floor(t*5)];m.cubo(V,x,b,z,w,h*.55,.06,g);m.cubo(V,x,b+h*.55,z,w,h*.45,.06,'#'+new T.Color(g).lerp(new T.Color('#B9D3DC'),.45).getHexString());}
  /* esquina: cuerpo blanco más alto, un ventanal por nivel en cada cara */
  function esquina(m,w){m.cubo(B,w/2,0,.15,w,H+1.7,.7,bl);for(var i=0;i<N;i++){var b=i?PB+(i-1)*P+.55:.5,h=i?2.7:3;vid(m,w*.52,b,.5,w*.62,h,i);[-.31,-.1,.12,.31].forEach(function(t){m.cubo(F,w*(.52+t),b,.55,.07,h,.08,me);});m.cubo(F,w*.52,b+h*.3,.55,w*.62,.07,.08,me);}}
  /* Av. Bisquertt: planta baja vidriada con pilares y muro cortina de tres niveles */
  var m=fachada(q[0],q[1],q,y),L=m.L,E=6.6,x0=E+.5,x1=L-1.2,i,j,k;esquina(m,E);
  m.cubo(B,(x0+x1)/2,PB-.55,.7,x1-x0,.75,1.7,bl);m.cubo(B,(x0+x1)/2,H-.35,.7,x1-x0,1.15,1.7,bl);m.cubo(B,x1-.2,PB,.7,.5,H-PB,1.7,bl);m.cubo(B,x0+.2,PB,.7,.5,H-PB,1.7,bl);
  k=Math.round((x1-x0-1)/1.5);for(j=0;j<3;j++){for(i=0;i<k;i++)vid(m,x0+.5+(i+.5)*(x1-x0-1)/k,PB+.2+j*(P-.1),1.15,(x1-x0-1)/k-.05,P-.35,j*50+i);m.cubo(F,(x0+x1)/2,PB+.02+j*(P-.1),1.22,x1-x0-1,.26,.14,me);}
  for(i=0;i<=k;i++)m.cubo(F,x0+.5+i*(x1-x0-1)/k,PB+.2,1.24,.07,H-PB-.55,.1,me);m.cubo(V,(x0+8+x1)/2,.35,.08,x1-x0-8.4,3.2,.08,'#4A5A60');for(i=0;i<=5;i++)m.cubo(B,x0+8+(x1-x0-8.4)*i/5,0,1.1,.55,PB-.5,.55,bl);for(i=0;i<15;i++)m.cubo(F,x0+8+(x1-x0-8.4)*i/14,.35,.16,.07,3.2,.07,me);m.cubo(F,(x0+x1)/2,0,.12,x1-x0,.32,.2,'#C0A05A');
  /* costado poniente: celosía rojiza sobre los niveles altos. Las fotos muestran su arranque; el resto del largo es supuesto */
  m=fachada(q[0],q[n-1],q,y);L=m.L;esquina(m,5.4);x0=6.2;x1=L-1;m.cubo(B,(x0+x1)/2,PB-.2,.35,x1-x0,.5,1.1,bl);m.cubo(B,(x0+x1)/2,H-.3,.35,x1-x0,.8,1.1,bl);m.cubo(B,(x0+x1)/2,PB+.3,.1,x1-x0,H-PB-.6,.3,'#4A2C22');
  k=Math.round((x1-x0)/.62);for(j=0;j<3;j++)for(i=0;i<k;i++)m.cubo(F,x0+(i+.5)*(x1-x0)/k,PB+.35+j*(P-.17),.55,.17,P-.35,.42,(i+j)%3?'#8A4A35':'#9C5840');
  k=Math.round((x1-x0)/2.6);for(i=0;i<k;i++)vid(m,x0+(i+.5)*(x1-x0)/k,.95,.1,(x1-x0)/k-.14,2.7,90+i);
  /* caras sin fotografía: ventanas de ritmo neutro */
  for(k=1;k<n-1;k++){m=fachada(q[k],q[k+1],q,y);j=Math.floor((m.L-2)/3);for(i=0;i<j*N;i++)m.cubo(V,1+(i%j+.5)*(m.L-2)/j,(i<j?1:PB+(Math.floor(i/j)-1)*P+.9),.05,2.3,1.7,.08,azar(i,k,3)>.5?'#5C717C':'#50646F');}}

 /* mobiliario de la Plaza de Armas: posición de OpenStreetMap; forma según fotografías; tamaños de referencia */
 function mobiliarioF(){D.MO.forEach(function(e){var t=e[0],y=nivel(e[1],e[2]),m=marco(X(e[1]),y,Z(e[2]),Math.sin((e[3]||0)*Math.PI/180),-Math.cos((e[3]||0)*Math.PI/180)),cy=function(W,a,b,h,c,yy,s){m.pon(W,new T.CylinderGeometry(a,b,h,s||20),c,0,yy+h/2,0);},i;
  if(t==='pileta'){cy(B,5.6,5.6,.06,'#CFC9BC',0,32);cy(B,3.6,3.7,.55,'#8C8378',.05,28);cy(B,3.75,3.75,.12,'#A79D90',.6,28);cy(V,3.15,3.15,.04,'#5FA3BD',.7,28);cy(F,.95,1.25,.35,'#4B4038',.7,8);cy(B,.42,.7,1.05,'#5A4C42',1.05,10);cy(B,1.35,.55,.42,'#66564A',2.05,18);cy(F,1.42,1.42,.07,'#7B6A5C',2.45,18);cy(B,.24,.36,.8,'#5A4C42',2.5,10);cy(B,.78,.28,.28,'#66564A',3.25,16);cy(F,.14,.22,.6,'#5A4C42',3.5,8);cy(F,.32,.12,.16,'#66564A',4.05,12);m.pon(F,new T.ConeGeometry(.09,.5,8),'#5A4C42',0,4.45,0);for(i=0;i<4;i++)m.pon(F,new T.BoxGeometry(.3,.75,.75),'#54463C',Math.cos(i*Math.PI/2)*.72,1.35,Math.sin(i*Math.PI/2)*.72,-i*Math.PI/2);}
  else if(t==='glorieta'){var R=e[4],g=Math.PI/8;m.pon(B,new T.CylinderGeometry(R,R,2.75,8,1,false,g),'#A7A7A2',0,1.375,0);m.pon(F,new T.CylinderGeometry(R+.12,R+.12,.4,8,1,false,g),'#E4E2DB',0,.2,0);m.pon(B,new T.CylinderGeometry(R+.12,R+.12,.22,8,1,false,g),'#E4E2DB',0,2.8,0);m.pon(B,new T.CylinderGeometry(R+.75,R+.75,.42,8,1,false,g),'#EFEDE6',0,5.75,0);m.pon(B,new T.CylinderGeometry(.5,R+.7,.45,8,1,false,g),'#E3E1DA',0,6.18,0);
   for(i=0;i<8;i++){var a=i*Math.PI/4,ax=Math.sin(a),az_=Math.cos(a),r2=R*Math.cos(Math.PI/8),u=a+g;m.pon(B,new T.BoxGeometry(.42,2.75,.42),'#8E8E8A',Math.sin(u)*(R-.25),4.2,Math.cos(u)*(R-.25),u);m.pon(F,new T.BoxGeometry(R*.72,.06,.06),'#2C2F30',ax*r2,3.85,az_*r2,a);m.pon(F,new T.BoxGeometry(R*.72,.05,.05),'#2C2F30',ax*r2,3.1,az_*r2,a);for(var j=-4;j<=4;j++)m.pon(F,new T.BoxGeometry(.035,.75,.035).translate(j*R*.08,0,0),'#2C2F30',ax*r2,3.45,az_*r2,a);[.95,1.85].forEach(function(h){m.pon(F,new T.BoxGeometry(R*.76,.035,.02),'#D7D6D1',ax*(r2+.01),h,az_*(r2+.01),a);});}}
  else if(t==='robot'){[-.85,.85].forEach(function(x){m.cubo(B,x,0,0,1.05,2.9,1.05,'#3E4448');});m.cubo(B,0,2.9,0,3.1,1.7,1.2,'#363B3F');[-1.35,1.35].forEach(function(x){m.pon(F,new T.BoxGeometry(.55,1.1,.8).rotateZ(x>0?.18:-.18),'#30353A',x,4.55,0);m.pon(F,new T.TorusGeometry(.5,.12,6,10).rotateY(Math.PI/2),'#4A5156',x*1.3,3.1,0);});[-.45,.45].forEach(function(x){m.cubo(F,x,3.2,.75,.6,.9,.4,'#50575C');});m.cubo(B,0,4.6,0,1.7,.45,.9,'#363B3F');m.cubo(F,0,5.05,0,.4,.25,.4,'#4A5156');m.cubo(B,0,5.25,0,.75,.65,.65,'#2E3336');}
  else if(t==='estatua'){m.cubo(B,0,0,0,2,.4,2,'#A39A8C');m.cubo(B,0,.4,0,1.3,1.7,1.3,'#8F867A');cy(F,.24,.32,1.25,'#4C4A3E',2.1,10);m.pon(F,new T.SphereGeometry(.17,8,6),'#4C4A3E',0,3.52,0);}
  else if(t==='busto'){m.cubo(F,0,0,0,.6,1.45,.6,'#A79E90');m.pon(F,new T.SphereGeometry(.24,8,6),'#5B5341',0,1.75,0);}
  else if(t==='escultura'){m.cubo(F,0,0,0,.9,.4,.9,'#A39A8C');cy(F,.3,.4,2,'#6E5A42',.4,8);}
  else if(t==='banco'){m.cubo(F,0,.42,0,1.9,.07,.5,'#6A4630');m.cubo(F,0,.55,-.27,1.9,.42,.07,'#6A4630');[-.8,.8].forEach(function(x){m.cubo(F,x,0,0,.08,.42,.5,'#26292A');});}
  else if(t==='farol'){cy(F,.05,.08,4.2,'#2B2E30',0,6);m.pon(F,new T.CylinderGeometry(.24,.14,.4,6),'#2B2E30',0,4.35,0);m.pon(F,new T.CylinderGeometry(.18,.18,.08,6),'#F4EBCB',0,4.12,0);}
  else if(t==='asta')cy(F,.05,.08,9,'#E3E3DF',0,6);});}

 /* ── parroquia de Rosario y mercado: adaptados de fotografías de Kaart_Local en Mapillary (CC BY-SA 4.0); estos dos modelos se comparten con la misma licencia ── */
 /* parroquia de Rosario: templo a dos aguas, casa a la calle y cobertizo de madera. El fondo no se ve desde la calle */
 function rosarioF(rs,s){var q=rs[0],co=q.slice(7,11),qq=q.slice(0,8).concat(q.slice(10)),r2=[qq].concat(rs.slice(1)),te='#A4553F',os='#8E4735',ma='#A9743A',vi='#39424A',re='#2F3231',TJ='#8D6350',i;
  r2.forEach(function(r){B.muro(r,s,s+3.5*M,te);});var al=mete(qq,-.5*M);faldon(al?[al].concat(rs.slice(1)):r2,s+3.5*M,TJ);
  var A=q[5],C=q[6],dx=C[0]-A[0],dz=C[1]-A[1],l=Math.hypot(dx,dz),an=l*500,nx=-dz/l,nz=dx/l;if(nz<0){nx=-nx;nz=-nz;}
  var m=marco((A[0]+C[0])/2,s,(A[1]+C[1])/2,nx,nz),P=.6,y1=4.7,y2=y1+an*P;
  m.ex(B,[[-an,0],[an,0],[an,y1],[0,y2],[-an,y1]],-28,0,te);m.aguas(B,an+.85,y2+.42,P,.24,-28.3,1,TJ);
  [-1.75,1.75].forEach(function(x){m.cubo(F,x,0,.12,.36,y2-1.45,.34,os);});for(i=-4;i<=4;i++)if(i)m.cubo(F,i*1.2,y2-Math.abs(i)*1.2*P-.1,.5,.13,.18,.95,ma);
  m.ex(F,arco(1.25,2).getPoints(10).map(function(t){return [t.x,t.y+.3];}),0,.12,ma);m.cubo(F,0,.3,.13,.06,3.1,.05,'#6B4522');m.cubo(F,0,0,.9,4.2,.3,1.8,'#8A4A3A');
  m.pon(F,new T.CircleGeometry(.62,20),'#D9C6A4',0,5.7,.04);m.pon(F,new T.CircleGeometry(.48,20),vi,0,5.7,.08);m.cubo(F,0,4.15,.45,.3,.7,.3,'#5B5341');
  for(i=-4.6;i<=4.6;i+=.4)m.cubo(F,i,0,5.4,.05,2.1,.05,re);[.3,1.8].forEach(function(y){m.cubo(F,0,y,5.4,9.3,.06,.06,re);});
  /* linterna octogonal con cruz; su lugar se estimó cruzando dos fotografías */
  m.cubo(B,-7.3,0,-30.2,3,7.6,3,'#9A5540');m.pon(B,new T.CylinderGeometry(1.25,1.25,2.6,8),'#A65C45',-7.3,8.9,-30.2);m.pon(B,new T.ConeGeometry(1.6,1.3,8),'#7E4334',-7.3,10.85,-30.2);cruz(m,-7.3,11.4,-30.2,1.2,'#4A4A44');
  /* casa parroquial: tres ventanas con reja y una puerta */
  var c=fachada(q[3],q[4],q,s);[.16,.42,.67].forEach(function(t){var x=c.L*t;c.cubo(F,x,1,.05,1.35,1.75,.1,ma);c.cubo(F,x,1.12,.1,1.05,1.5,.06,'#C9A26A');for(i=-3;i<=3;i++)c.cubo(F,x+i*.24,.9,.24,.035,1.95,.035,re);});c.cubo(F,c.L*.89,.1,.05,1.25,2.5,.1,'#6B4B32');c.cubo(F,c.L/2,0,.03,c.L,.35,.08,os);
  /* cobertizo abierto: pilares de madera y techo de teja */
  var o=mete(co,-.5*M)||co,cx=0,cz=0;o.forEach(function(p){cx+=p[0]/4;cz+=p[1]/4;});B.muro(o,s+2.95*M,s+3.75*M,TJ,o.map(function(p){return [cx+(p[0]-cx)*.35,cz+(p[1]-cz)*.35];}));B.plano(o.map(function(p){return [cx+(p[0]-cx)*.35,cz+(p[1]-cz)*.35];}),s+3.75*M,TJ);
  [[0,1],[3,2]].forEach(function(e){for(i=0;i<4;i++){var a=co[e[0]],b=co[e[1]],t=i/3;B.geo(new T.BoxGeometry(.2*M,3*M,.2*M),ma,new T.Matrix4().makeTranslation(a[0]+(b[0]-a[0])*t,s+1.5*M,a[1]+(b[1]-a[1])*t));}});}

 /* mercado: nave alta con ventanas corridas y corredor con pilares hacia calle Colo Colo; el lado oriente no se ve en las fotos */
 function mercadoF(q,s){var ve='#46B98A',os='#2F8F6C',gr='#8B9A9B',vi='#3E4F52',a=q[2],b=q[3],w=mete(q,-.8*M)||q,n=mete(q,4.4*M),i,x;
  B.muro(q,s+2.9*M,s+3.3*M,os);if(!n)return;B.muro(w,s+3.2*M,s+4.75*M,'#8F7D6B',n);B.muro(n,s+4.6*M,s+6.6*M,ve);
  var m=fachada(a,b,q,s),L=m.L;
  /* a es la esquina sur: ahí el muro llega a la calle; el resto es corredor */
  var W=fachada(q[1],q[2],q,s).L;m.cubo(B,L/2,0,-W/2-1.15,L,3.2,W-2.3,'#3FAE80');m.cubo(B,3.9,0,-1.15,7.8,3.2,2.3,gr);
  for(i=0;i<=7;i++)m.cubo(F,8+(L-8.2)*i/7,0,-.15,.32,3.2,.32,os);for(i=0;i<7;i++)m.cubo(F,8+(L-8.2)*(i+.5)/7,.1,-2.25,i%2?1.7:2.7,2.3,.1,i%2?'#2A3336':'#C9B98C');
  /* ventanas corridas de la nave alta */
  var A=n[2],C=n[3],k=fachada(A,C,n,s),kL=k.L,N=Math.round(kL/3);for(i=0;i<N;i++){k.cubo(V,(i+.5)*kL/N,5.35,.05,kL/N-.45,.95,.08,vi);k.cubo(F,i*kL/N+.05,4.7,.06,.22,1.9,.14,'#D8E4DC');}k.cubo(F,kL/2,6.3,.1,kL,.28,.2,'#D8E4DC');
  /* techo a dos aguas de la nave alta */
  var ex=(A[0]+n[1][0])/2,ez=(A[1]+n[1][1])/2,ux=A[0]-C[0],uz=A[1]-C[1],g=marco(ex,s,ez,ux,uz),h=Math.hypot(A[0]-n[1][0],A[1]-n[1][1])*500;
  g.ex(B,[[-h,6.5],[h,6.5],[0,6.5+h*.3]],-kL,0,ve);g.aguas(B,h+.6,6.85+h*.3,.3,.2,-kL-.6,.6,'#B08F74');}

 /* ── escuelas, salud y gimnasios municipales: adaptados de fotografías de Mapillary y Wikimedia Commons (CC BY-SA); se comparten con la misma licencia ──
    Planta: OpenStreetMap o Google Open Buildings. Frente: el lado que mira al punto desde donde se tomó la foto. Lo que no sale en las fotos lleva ventanas de ritmo neutro */
 /* lado que da a la foto; x corre de izquierda a derecha para quien lo mira. cerca=1: el lado más próximo */
 function ladoF(q,f,y,cerca){var fx=X(f[0]),fz=Z(f[1]),mj=-1,k=0;q.forEach(function(a,i){var b=q[(i+1)%q.length],m=fachada(a,b,q,y),dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz)||1,ux=fx-(a[0]+b[0])/2,uz=fz-(a[1]+b[1])/2,d=Math.hypot(ux,uz)||1,nx=-dz/l*m.s,nz=dx/l*m.s,c=Math.max(0,(nx*ux+nz*uz)/d),v=cerca?c/d:c*l;if(v>mj){mj=v;k=i;}});return {i:k,m:derecho(q[k],q[(k+1)%q.length],q,y)};}
 function derecho(a,b,q,y){var m=fachada(a,b,q,y);return m.s<0?fachada(b,a,q,y):m;}
 /* fila de ventanas entre x0 y x1: ancho w, alto h, paso p, marco c, nx por ny paños, vidrio g */
 function vanos(m,x0,x1,y,w,h,p,c,nx,ny,g){var n=Math.floor((x1-x0)/p+.01),i,j,x,e;for(i=0;i<n;i++){x=x0+(i+.5)*(x1-x0)/n;m.cubo(F,x,y-.1,.02,w+.2,h+.2,.1,c);m.cubo(V,x,y,.06,w,h,.08,g||'#50646F');for(j=1;j<nx;j++)m.cubo(F,x-w/2+w*j/nx,y,.1,.06,h,.06,c);for(j=1;j<ny;j++){e=y+h*j/ny;m.cubo(F,x,e-.03,.1,w,.06,.06,c);}}}
 function lados(q,y,fn){q.forEach(function(a,i){var m=derecho(a,q[(i+1)%q.length],q,y);fn(m,m.L,i);});}
 function asta(m,x,z){m.pon(F,new T.CylinderGeometry(.05,.08,8,6),'#E3E3DF',x,4,z);}
 function muniF(k,rs,s,H,f){var q=rs[0],o=ladoF(q,f,s,k==='isla'),m=o.m,l=m.L,P=H/2,y=s+H*M,i,x,BL='#F1EFE8',GR_='#9BA0A0',
   PA={urbina:'#2F62AE',galdames:'#EFEDE6',marin:'#D9D7D0',marinc:'#DFDDD6',industrial:'#DCDCD7',oriente:'#DD7630',alemania:'#EDB620',condell:'#ECE8DF',condella:'#A9452F',avaria:'#EFAE22',nicoletti:'#2C86CC',isla:'#B78A2C',naretto:'#D3DFB6',correa:'#B0684C',esmeralda:'#A4604C',esmeraldao:'#A4604C',cesfamr:'#DDBE9C',cesfamo:'#D8C7A6',gimnasio:'#C9C6BE',polideportivo:'#E2E3E0',apalta:'#E8A32E',apaltaa:'#E07A33'}[k];
  B.muro(q,s,y,PA);
  /* ventanas de los lados sin fotografía */
  function resto(w,h,p,c,pisos){lados(q,s,function(n,L,i){if(i===o.i||L<5)return;for(var j=0;j<pisos;j++)vanos(n,.8,L-.8,(pisos>1?j*P:0)+1,w,h,p,c,2,1);});}
  function faja(a,h,c,e){lados(q,s,function(n,L){n.cubo(F,L/2,a,.05,L+.1,h,e||.14,c);});}
  if(k==='urbina'){azotea(rs,y,GR_,PA);resto(2.6,1.7,3.6,BL,2);for(i=0;i<2;i++)vanos(m,.6,l-.6,i*P+.95,3,2,3.6,BL,4,3,'#6B7F8A');m.cubo(F,l/2,0,.16,2.2,2.7,.2,'#26303A');m.cubo(B,l/2,0,5,l+4,.9,.2,PA);for(i=-1;i<2;i++)asta(m,l/2+i*1.6,3.4);}
  else if(k==='galdames'){faldon(rs,y,GR_);resto(1.5,1.6,2.8,'#6E7376',2);faja(H-.28,.3,'#C58B33',.3);for(i=0;i<2;i++)vanos(m,9.5,l-.6,i*P+1,1.5,1.7,2.3,'#4A5054',2,3,'#39444B');
   /* volumen de acceso más alto, a la izquierda, con ventanas verticales */
   m.cubo(B,4.4,0,.2,8.4,H+2.4,2,PA);m.cubo(F,4.4,H+2.2,.25,8.7,.35,2.2,'#D8D4C8');for(i=-1;i<2;i++){m.cubo(V,4.4+i*2,3.4,1.2,.95,5,.08,'#39444B');for(x=0;x<5;x++)m.cubo(F,4.4+i*2,4.2+x,1.26,.95,.06,.05,'#4A5054');}m.cubo(F,4.4,0,1.22,3,2.7,.1,'#33424F');
   m.cubo(B,l/2,0,4.6,l,.8,.2,'#2F62AE');for(x=.2;x<l;x+=.6)m.cubo(F,x,.8,4.6,.05,.95,.05,BL);m.cubo(F,l/2,1.7,4.6,l,.07,.07,BL);}
  else if(k==='marin'||k==='marinc'){azotea(rs,y,GR_,'#A3402F');faja(H-.75,.75,'#A3402F');faja(P-.3,.5,'#A3402F');resto(2.4,1.7,3.2,BL,2);
   if(k==='marin')for(i=0;i<2;i++)vanos(m,.5,l-.5,i*P+1,2.6,1.75,3.1,BL,3,1,'#B9C2C0');
   else{vanos(m,.5,l-.5,P+1,2.4,1.9,3,BL,3,1,'#B9C2C0');m.cubo(B,l/2,0,.35,8,4.4,.9,'#A3402F');[-1.75,1.75].forEach(function(a){m.ex(F,arco(1.05,2.5).getPoints(10).map(function(t){return [t.x+l/2+a,t.y+.45];}),.8,.92,'#3B2A24');});m.cubo(F,l/2,0,1.7,9,.18,2.6,'#BDB9AF');m.cubo(F,l/2,.18,1.5,8.4,.18,1.9,'#C9C5BB');asta(m,l/2+6,4);}}
  else if(k==='industrial'){azotea(rs,y,'#B4B8B8',PA);lados(q,s,function(n,L,i){if(L<3)return;for(var j=0;j<2;j++)vanos(n,.4,L-.4,j*P+.8,1.15,2.1,2.1,BL,1,2,'#4F626C');
    /* patio de acceso, hacia avenida República de Hungría: paneles verdes */
    if(i>6&&i<14)for(var a=0;a<L-1;a+=4.2)n.cubo(F,a+.7,P-.1,.09,1.1,P-.3,.16,'#93BF3F');});
   /* acceso vidriado con marquesina, al centro del patio de paneles verdes; su lugar exacto es estimado */
   m=derecho(q[10],q[11],q,s);l=m.L;m.cubo(V,l/2,.1,.3,6,P+1.6,.3,'#5F7F8C');m.cubo(B,l/2,P+1.7,1.7,8,.3,3.6,BL);[-1,1].forEach(function(a){m.cubo(F,l/2+a*3.6,0,3.1,.3,P+1.7,.3,'#8F9699');});
   var cx=(q[3][0]+q[17][0])/2,cz=(q[3][1]+q[17][1])/2,c=marco(cx,s,cz,0,1);[-9,0,9].forEach(function(a){c.cubo(B,a,H,0,4,1.7,3,'#D9772F');});}
  else if(k==='oriente'){azotea(rs,y,GR_,PA);resto(2.2,1.4,3.4,BL,2);for(i=0;i<2;i++){m.cubo(F,l/2-1.5,i*P+1.05,.03,l-4.6,1.8,.1,BL);vanos(m,.8,l-3.8,i*P+1.2,2.5,1.5,2.75,BL,2,2,'#5C7079');}
   /* antepecho que sube hacia un costado y volumen ciego más claro */
   m.ex(B,[[0,H],[l,H],[l,H+2.4],[0,H+.7]],-.35,.1,PA);m.cubo(B,l-1.6,0,.3,3.2,H+1.6,.8,'#EC9A5C');[-2.4,2.4].forEach(function(a){m.cubo(B,l/2+a,0,6,.6,3,.6,PA);});}
  else if(k==='alemania'){var al=mete(q,-.8*M);if(al){B.muro(al,y,y+.25*M,'#E9E4D6');B.plano([al],y,'#CFC9BA');B.plano([al],y+.25*M,GR_);}else B.plano(rs,y,GR_);resto(2.2,1.4,3.4,BL,2);
   vanos(m,.6,l-.6,P+.9,2.8,2,3.4,BL,3,2,'#C3CBC9');vanos(m,.6,l-.6,1,2.6,1.4,3.4,BL,2,1,'#4A565D');for(x=.9;x<l-.8;x+=.34)m.cubo(F,x,.95,.2,.035,1.5,.035,'#33393C');m.cubo(B,l/2,0,3.2,l+6,2.1,.2,PA);}
  else if(k==='condell'){faldon(rs,y,'#A9ABA7');faja(0,1.05,'#A9452F');resto(1.3,1.2,3,BL,1);vanos(m,.6,l-.6,1.2,1.4,1.3,2.8,BL,2,2);}
  else if(k==='condella'){azotea(rs,y,GR_,PA);m.cubo(B,l/2,H-.55,1.5,l,.65,3,PA);x=Math.max(2,Math.round(l/3));for(i=0;i<=x;i++)m.cubo(B,.3+(l-.6)*i/x,0,2.7,.5,H-.5,.5,'#BD5239');m.cubo(V,l/2,.1,.06,l-1.6,2.5,.1,'#3B3331');m.cubo(B,l*.2,0,7,l*.9,1.7,.25,PA);}
  else if(k==='avaria'){faldon(rs,y,'#8CA391');lados(q,s,function(n,L){if(L<4)return;n.cubo(V,L/2,1.15,.04,L-.3,1.3,.1,'#5F88A6');for(var a=.2;a<L;a+=2.6)n.cubo(F,a,0,.08,.5,H,.2,PA);n.cubo(F,L/2,H-.3,.45,L,.12,1,'#7B927F');});}
  else if(k==='nicoletti'){azotea(rs,y,GR_,PA);resto(1.5,1.2,2.9,'#1F6199',1);vanos(m,.6,l-.6,1,1.7,1.4,2.7,'#1F6199',2,2,'#3C4B57');}
  else if(k==='isla'){azotea(rs,y,GR_,PA);resto(1.6,1.2,3.4,'#6B5A2E',1);x=Math.min(5.4,l*.55);m.cubo(V,l*.4,.05,.05,x,2.8,.12,'#2E2C28');for(i=0;i<=4;i++)m.cubo(F,l*.4-x/2+x*i/4,.05,.13,.08,2.8,.06,'#B9BDBB');m.cubo(F,l*.4,2.05,.13,x,.07,.06,'#B9BDBB');m.cubo(F,l/2,H+.75,0,l+.2,.12,.3,'#5A4A24');m.cubo(B,l*.92,0,4,l*.3,1.9,.2,PA);for(x=0;x<l*.75;x+=.35)m.cubo(F,x,.1,4,.05,1.9,.05,'#33302A');}
  else if(k==='apaltaa'){azotea(rs,y,GR_,BL);m.cubo(B,l/2,H*.5,.06,l+.1,H*.5+.8,.3,BL);for(i=0;i<4;i++)m.cubo(F,l*(.2+i*.2),H*.52,.23,.5,1.7,.06,'#4A565D');m.cubo(F,l/2,0,.05,2,2.4,.14,'#3B3331');resto(1.2,1.2,3,BL,1);}
  else if(k==='apalta'){faldon(rs,y,'#7C5A3E');faja(H-.35,.4,'#5E4531',.3);resto(1.6,1.3,3,BL,1);vanos(m,.6,l-.6,1.1,1.9,1.4,3,BL,2,2);}
  else if(k==='naretto'){faldon(rs,y,'#8C8478');faja(0,.5,'#9A7A5E');resto(1.8,1,3,'#7A7F74',1);vanos(m,.5,l-.5,1.45,2.3,.95,2.8,'#7A7F74',3,1,'#3F4A4C');
   /* pórtico de acceso con pilares de ladrillo y cubierta inclinada a franjas, a la derecha */
   [1,3.8,8.2,11].forEach(function(a){m.cubo(B,l+a,0,4,.9,3.1,.7,'#AE6849');});for(i=0;i<16;i++)m.cubo(B,l+.2+i*.75,3.15+i*.05,3.4,.75,.14,4.6,i%2?'#26292B':'#EDEDE8');}
  else if(k==='correa'){azotea(rs,y,'#A9ACA9','#DFA63A');lados(q,s,function(n,L){if(L<2.5)return;var c=Math.max(1,Math.round(L/3.5)),a,j;for(a=0;a<=c;a++)n.cubo(F,a*L/c,0,.1,.38,H,.26,'#DFA63A');for(j=0;j<3;j++)n.cubo(F,L/2,Math.max(0,j*P-.35),.09,L,.38,.24,'#DFA63A');if(L>5)for(j=0;j<2;j++)vanos(n,0,L,j*P+1.05,2.3,1.6,L/c,BL,3,2,'#53676F');});}
  else if(k==='esmeralda'||k==='esmeraldao'){azotea(rs,y,'#9A9C98',PA);resto(2.3,1.3,2.7,BL,2);for(i=0;i<2;i++)vanos(m,k==='esmeraldao'?6.6:.4,l-.4,i*P+1.15,2.45,1.4,2.6,BL,3,1,'#5A6A70');
   /* paño de celosía ocre del acceso */
   if(k==='esmeraldao'){m.cubo(B,3.2,0,.3,5.6,H+.5,.8,'#8A7340');for(x=.7;x<6;x+=.55)m.cubo(F,x,P*.8,.76,.16,H-P*.8,.14,'#C6A65A');m.cubo(V,3.2,.1,.74,3,2.4,.08,'#3E4A50');}}
  else if(k==='cesfamr'){faldon(rs,y,'#9A5C45');resto(1.4,1.2,3,BL,1);vanos(m,.5,l-.5,1,1.5,1.3,3,BL,2,1);
   var v=marcoC(m,l/2);v.aguas(B,3.4,H+1.9,.5,.22,-1,4.2,'#9A5C45');v.ex(F,[[-2.7,H-.1],[2.7,H-.1],[0,H+1.4]],3.5,3.6,'#A9743A');[-2.6,2.6].forEach(function(a){[.6,3.6].forEach(function(z){v.cubo(B,a,0,z,.28,H,.28,'#8A5A30');});});v.cubo(F,0,H-.35,3.6,5.4,.28,.24,'#8A5A30');v.cubo(F,0,H-1,3.65,3.4,.6,.08,BL);v.cubo(F,0,0,.1,2.4,2.4,.12,'#6B4B32');asta(m,l/2+5,4);}
  else if(k==='cesfamo'){azotea(rs,y,'#C5C7C4',BL);resto(1.8,1.3,3.4,BL,2);m.cubo(B,l/2,H-.55,.5,l+.6,.9,1.4,BL);m.cubo(B,l/2,P-.3,.4,l+.6,.4,1.1,BL);[0,l].forEach(function(a){m.cubo(B,a,0,.5,.5,H,1.4,BL);});m.cubo(V,l/2,P+.55,.1,l-1.4,2.1,.12,'#5F7E8B');for(x=1;x<l-.6;x+=1.5)m.cubo(F,x,P+.55,.18,.08,2.1,.08,'#39444B');vanos(m,1,l-1,1.3,.9,.9,2.6,'#39444B',1,1);}
  else if(k==='gimnasio'){faldon(rs,y,'#B7BBBC');lados(q,s,function(n,L){var c=Math.max(1,Math.round(L/1.6)),C=['#B93A32','#E0B63A','#DAD9D3'],a;for(a=0;a<c;a++)n.cubo(B,(a+.5)*L/c,3,.03,L/c,H-3,.2,C[a%3]);n.cubo(F,L/2,H-.3,.2,L,.35,.4,'#B93A32');});}
  else if(k==='polideportivo'){faldon(rs,y,'#B7BBBC');lados(q,s,function(n,L){var c=Math.max(1,Math.round(L/4)),C=['#C9CCCB','#F0F0EC','#C9CCCB','#D3532F'],a;for(a=0;a<c;a++)n.cubo(B,(a+.5)*L/c,.6,.03,L/c-.06,H-3,.2,C[a%4]);n.cubo(V,L/2,H-2.1,.06,L-1,1.5,.14,'#A9C2C9');for(a=0;a<=c;a++)n.cubo(F,a*L/c,H-2.1,.12,.12,1.5,.12,'#7F8789');});}
 }
 /* mismo marco, con el origen corrido a x=a */
 function marcoC(m,a){var c={};['pon','cubo'].forEach(function(n){c[n]=n==='pon'?function(W,g,k,x,y,z,r){m.pon(W,g,k,(x||0)+a,y,z,r);}:function(W,x,y,z,w,h,e,k){m.cubo(W,x+a,y,z,w,h,e,k);};});
  c.ex=function(W,pt,z0,z1,k){m.ex(W,pt.map(function(p){return [p[0]+a,p[1]];}),z0,z1,k);};c.aguas=function(W,w,yc,p,e,z0,z1,k){c.ex(W,[[-w,yc-w*p],[0,yc],[w,yc-w*p],[w,yc-w*p-e],[0,yc-e],[-w,yc-w*p-e]],z0,z1,k);};return c;}
