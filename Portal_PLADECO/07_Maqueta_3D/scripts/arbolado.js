/* ── arbolado detectado: datos/arbolado.json (scripts/realismo/arbolado.py). Lugar, alto y ancho de copa son estimados; la forma y el tono son de referencia ── */
var ARB=null;(function(){if(!D.AD)return;var g=GR.arb=new T.Group(),P={},o=new T.Object3D(),c=new T.Color(),TO=['#7C8F58','#6C834F','#8B9A61','#62794B','#82985C','#75894F'].map(function(t){return new T.Color(t).convertSRGBToLinear();});
 /* copa de radio 1 entre 0,2 y 1 de alto, con tronco; det 1 de cerca, 0 de lejos */
 function molde(det,r){var ic=new T.IcosahedronGeometry(1,det),p=ic.attributes.position,Q=[],N=[],C=[],i,a,b,e,f;for(i=0;i<p.count;i++){a=p.getX(i);b=p.getY(i);e=p.getZ(i);f=1+.12*Math.sin(a*5+1)*Math.cos(e*4.3+2)+.08*Math.sin(b*6+a*3);Q.push(a*f,.6+b*.4*f,e*f);N.push(a,b,e);f=.68+.42*(b+1)/2;C.push(f,f,f);}
  if(det)for(i=0;i<4;i++){a=i*Math.PI/2;b=a+Math.PI/2;var x0=Math.cos(a)*.1,z0=Math.sin(a)*.1,x1=Math.cos(b)*.1,z1=Math.sin(b)*.1;[[x0,0,z0],[x0,.35,z0],[x1,.35,z1],[x0,0,z0],[x1,.35,z1],[x1,0,z1]].forEach(function(v){Q.push(v[0],v[1],v[2]);N.push(Math.cos(a+.78),0,Math.sin(a+.78));C.push(.5,.36,.25);});}
  var q=new T.BufferGeometry();q.setAttribute('position',new T.Float32BufferAttribute(Q,3));q.setAttribute('normal',new T.Float32BufferAttribute(N,3));q.setAttribute('color',new T.Float32BufferAttribute(C,3));q.boundingSphere=new T.Sphere(new T.Vector3(),r);return q;}
 var mt=new T.MeshLambertMaterial({vertexColors:true});g.visible=false;mundo.add(g);
 [['U',.8],['V',2.4]].forEach(function(t){var l=t[1],B=b64(D.AD[t[0]]),w=new DataView(B.buffer,B.byteOffset,B.byteLength),n=B.byteLength/6,K={},i,M=[molde(0,l),molde(1,l)];
  for(i=0;i<n;i++){var u=w.getUint16(6*i,true)/65535,v=w.getUint16(6*i+2,true)/65535,x=X(u),z=Z(v),k=Math.floor(x/l)+'_'+Math.floor(z/l);(K[k]=K[k]||[]).push([u,v,x,z,w.getUint8(6*i+4)/5,w.getUint8(6*i+5)/25,i]);}
  Object.keys(K).forEach(function(k){var L=K[k],q=k.split('_'),cx=(+q[0]+.5)*l,cz=(+q[1]+.5)*l,cy=alt(L[0][0],L[0][1]),m=new T.InstancedMesh(M[0],mt,L.length);m.position.set(cx,cy,cz);
   /* orden al azar, para poder dibujar solo una parte desde lejos */L.sort(function(e,f){return azarE(e[6],9)-azarE(f[6],9);});
   L.forEach(function(e,j){var y=t[0]==='U'?nivel(e[0],e[1]):alt(e[0],e[1]),s=azarE(e[6],7);o.position.set(e[2]-cx,y-cy-.0002,e[3]-cz);o.rotation.set(0,s*6.283,0);o.scale.set(e[5]/1000,e[4]/1000,e[5]*(.88+.24*azarE(e[6],3))/1000);o.updateMatrix();m.setMatrixAt(j,o.matrix);m.setColorAt(j,c.copy(TO[Math.floor(azarE(e[6],4)*6)]).multiplyScalar(.9+.2*azarE(e[6],5)));});
   m.castShadow=m.receiveShadow=true;m.visible=false;m.userData={M:M,n:L.length,u:t[0]==='U',l:l};g.add(m);});});
 var a=new T.Vector3(),ult='';
 /* se ven según la distancia; se guardan cuando hay otra capa de datos, para no taparla */
 ARB=function(d){var mp=ON.map?MP[ON.map-1]:null,ver=!!(ON.arb&&!MODO&&!(ANA&&!FOTO)&&!(ON.acc||ON.prc||ON.pri||ON.rie||ON.cer||ON.inv||ON.pro)&&(!mp||mp.vd)&&d<(CAL?12:5)),s='';
  g.children.forEach(function(m){var e=Math.max(0,a.copy(m.position).applyMatrix4(mundo.matrixWorld).distanceTo(cam.position)-m.userData.l*.7),v=ver&&e<(CAL?CAL>1?6:4.5:2.5),k=v&&CAL&&e<(CAL>1?.35:.2)?1:0,q=e<.9?1:e<2?.65:e<3.5?.4:.25;m.visible=v;m.castShadow=e<1.6;m.count=Math.ceil(m.userData.n*q);if(m.geometry!==m.userData.M[k])m.geometry=m.userData.M[k];s+=v?1+k+(e<1.6?2:0):0;});
  g.visible=ver;if(s!==ult){ult=s;ren.shadowMap.needsUpdate=true;}};})();
