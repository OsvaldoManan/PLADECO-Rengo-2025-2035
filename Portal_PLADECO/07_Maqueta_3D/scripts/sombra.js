/* ── sombra de contacto: oscurece rincones, bases de muros, aleros y el pie de los árboles cuando se mira la ciudad de cerca. armar.py lo inserta en plantilla.html ──
   Se lee la profundidad de la escena a menor tamaño y se multiplica sobre la imagen. Solo en la vista de paisaje: nunca sobre planes ni datos, para no cambiar sus colores.
   Es lo primero que se apaga si el equipo va lento, y no se usa en celulares */
var SOM=(function(){
var si=ren.capabilities.isWebGL2&&!movil,A=null,B=null,ult=0,ec=new T.Scene(),oc=new T.OrthographicCamera(-1,1,1,-1,0,1),q=new T.Mesh(new T.PlaneGeometry(2,2));q.frustumCulled=false;ec.add(q);
var U={tD:{value:null},tA:{value:null},P:{value:new T.Matrix4()},nf:{value:new T.Vector2()},px:{value:new T.Vector2()},R:{value:.005},F:{value:1}},VS='varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',
 CO='varying vec2 vU;uniform sampler2D tD;uniform sampler2D tA;uniform mat4 P;uniform vec2 nf;uniform vec2 px;uniform float R;uniform float F;float zz(vec2 u){float d=texture2D(tD,u).r;return nf.x*nf.y/(nf.y-d*(nf.y-nf.x));}\n';
var mA=new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:U,vertexShader:VS,fragmentShader:CO+[
 'vec3 po(vec2 u){float z=zz(u);return vec3((u.x*2.-1.+P[2][0])*z/P[0][0],(u.y*2.-1.+P[2][1])*z/P[1][1],-z);}',
 'void main(){vec3 p=po(vU);float z=-p.z,rp=R*P[1][1]*.5/z;if(z>nf.y*.9||rp<px.y*1.5){gl_FragColor=vec4(1.);return;}',
 'vec3 a=po(vU+vec2(px.x,0.))-p,b=p-po(vU-vec2(px.x,0.)),c=po(vU+vec2(0.,px.y))-p,d=p-po(vU-vec2(0.,px.y));vec3 n=normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(d.z)?c:d));',
 'float g=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2831853,s=0.,rr=min(rp,.12),R2=R*R;',
 'for(int i=0;i<14;i++){float k=(float(i)+.5)/14.,t=g+float(i)*2.3999632;vec3 v=po(vU+vec2(cos(t)*px.x/px.y,sin(t))*rr*sqrt(k))-p;float vv=dot(v,v);s+=max(0.,1.-vv/R2)*max(0.,dot(v,n)-z*.0009)/(sqrt(vv)+1e-6);}',
 'float o=clamp(1.-s/14.*2.3,0.,1.);gl_FragColor=vec4(mix(1.,o,smoothstep(1.5,5.,rp/px.y)));}'].join('\n')});
var mB=new T.ShaderMaterial({depthTest:false,depthWrite:false,transparent:true,blending:T.CustomBlending,blendSrc:T.ZeroFactor,blendDst:T.SrcColorFactor,uniforms:U,vertexShader:VS,fragmentShader:CO+[
 'void main(){float z=zz(vU),s=0.,w=0.;for(int y=-2;y<2;y++)for(int x=-2;x<2;x++){vec2 u=vU+(vec2(float(x),float(y))+.5)*px;float k=max(.001,1.-abs(zz(u)-z)/(R*1.4));s+=texture2D(tA,u).r*k;w+=k;}',
 'float o=(1.-s/w)*F;gl_FragColor=vec4(mix(vec3(1.),vec3(.16,.15,.22),o),1.);}'].join('\n')});
function talla_(w,h){if(A&&A.width===w&&A.height===h)return;if(A){A.depthTexture.dispose();A.dispose();B.dispose();}
 var o={minFilter:T.NearestFilter,magFilter:T.NearestFilter,generateMipmaps:false};A=new T.WebGLRenderTarget(w,h,o);A.depthTexture=new T.DepthTexture(w,h,T.UnsignedIntType);
 /* mismo tratamiento de color que la pantalla: así no hay que preparar todos los materiales por segunda vez */
 A.texture.encoding=T.sRGBEncoding;A.isXRRenderTarget=true;B=new T.WebGLRenderTarget(w,h,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,generateMipmaps:false,depthBuffer:false});U.tD.value=A.depthTexture;U.tA.value=B.texture;U.px.value.set(1/w,1/h);}
return {pinta:function(){ult=0;if(!si||CAL<2||FOTO||!ON.cas)return;var d=cam.position.distanceTo(ctl.target),f=AT.atE.x*(1-.6*AT.atE.y)*(1-Math.min(1,Math.max(0,(d-2.6)/2.4)));if(f<.03)return;
  var v=ren.getDrawingBufferSize(new T.Vector2()),k=ren.getPixelRatio()>=1.5?.5:.75;talla_(Math.max(2,Math.round(v.x*k)),Math.max(2,Math.round(v.y*k)));
  U.P.value.copy(cam.projectionMatrix);U.nf.value.set(cam.near,cam.far);U.R.value=Math.min(.016,Math.max(.0045,d*.009));U.F.value=f*.9;
  var ac=ren.autoClear;ren.setRenderTarget(A);ren.render(es,cam);q.material=mA;ren.setRenderTarget(B);ren.render(ec,oc);ren.setRenderTarget(null);ren.autoClear=false;q.material=mB;ren.render(ec,oc);ren.autoClear=ac;ult=f;},
 usa:function(){return ult;},apaga:function(){if(!si||!ult)return false;si=false;if(A){A.depthTexture.dispose();A.dispose();B.dispose();A=B=null;}pide();return true;},pon:function(x){si=!!x&&ren.capabilities.isWebGL2;pide();}};})();
