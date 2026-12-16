/* 3D 場景：白紙 → 地形 → 越野路線。對外只有 window.World */
window.World=(()=>{
const T=window.THREE;T.ColorManagement.enabled=false;
const L=700,cl=(v,a,b)=>Math.min(b,Math.max(a,v)),ss=(a,b,v)=>{v=cl((v-a)/(b-a),0,1);return v*v*(3-2*v)},mix=(a,b,k)=>a+(b-a)*k;
// 主線用 q（0→1 往前），t 是簡報進度；t 在 [TA,TB] 時繞一整圈，回到同一點再往前
const TA=.225,TB=.585,DL=TB-TA,RL=46;
const X=q=>24*Math.sin(q*9)+12*Math.sin(q*21+1);
const qOf=t=>(t<TA?t:t>TB?t-DL:TA)/(1-DL);
const Y0=t=>58*Math.pow(cl(t,0,1),1.25)+6*Math.sin(t*15+.4)+2.6*Math.sin(t*33);
// 圈與交叉點前後是同一個平台：沒有高低差，繞完可以再回到路標 1
const QJ=TA/(1-DL),YJ=Y0(QJ),flat=q=>1-ss(.05,.11,Math.abs(q-QJ));
const Y=t=>{const q=qOf(t);let y=q<=1?Y0(Math.max(q,-.2)):Y0(1)-260*(q-1)*(q-1)-30*(q-1);return mix(y,YJ,flat(q))};
const QA=TA/(1-DL),JX=X(QA),JZ=-QA*L,_h=Math.hypot(X(QA+1e-4)-X(QA-1e-4),2e-4*L),HX=(X(QA+1e-4)-X(QA-1e-4))/_h,HZ=-2e-4*L/_h,LX=HZ,LZ=-HX,CX=JX+RL*LX,CZ=JZ+RL*LZ;
function P(t){if(t>TA&&t<TB){const a=(t-TA)/DL*6.2832,c=Math.cos(a),s=Math.sin(a);return[CX-RL*LX*c+RL*HX*s,CZ-RL*LZ*c+RL*HZ*s]}const q=qOf(t);return[X(q),-q*L]}
function lft(t){const e=.0006,a=P(t-e),b=P(t+e),l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return[(b[1]-a[1])/l,-(b[0]-a[0])/l]}
const hash=(x,y)=>{let h=Math.sin(x*127.1+y*311.7)*43758.5453;return h-Math.floor(h)};
const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return mix(mix(hash(i,j),hash(i+1,j),u),mix(hash(i,j+1),hash(i+1,j+1),u),v)};
const fbm=(x,y)=>vn(x,y)*.55+vn(x*2.1+7,y*2.1)*.27+vn(x*4.3,y*4.3+3)*.12+vn(x*9,y*9)*.06;
const FX0=-174,FZ0=98,FC=3,FNX=117,FNZ=314,FD=new Float32Array(FNX*FNZ),FY=new Float32Array(FNX*FNZ),FQ=new Float32Array(FNX*FNZ);
(()=>{const N=1700,sx=new Float32Array(N),sz=new Float32Array(N),sy=new Float32Array(N),sq=new Float32Array(N);for(let k=0;k<N;k++){const t=mix(-.22,1.32,k/(N-1)),p=P(t);sx[k]=p[0];sz[k]=p[1];sy[k]=Y(t);sq[k]=qOf(t)}
 for(let j=0;j<FNZ;j++)for(let i=0;i<FNX;i++){const x=FX0+i*FC,z=FZ0-j*FC;let b=1e12,bk=0;for(let k=0;k<N;k++){const dx=x-sx[k],dz=z-sz[k],d=dx*dx+dz*dz;if(d<b){b=d;bk=k}}const a=j*FNX+i;FD[a]=Math.sqrt(b);FY[a]=sy[bk];FQ[a]=sq[bk]}})();
function F(x,z){const u=cl((x-FX0)/FC,0,FNX-1.001),v=cl((FZ0-z)/FC,0,FNZ-1.001),i=Math.floor(u),j=Math.floor(v),fu=u-i,fv=v-j,a=j*FNX+i,b=a+FNX,g=A=>mix(mix(A[a],A[a+1],fu),mix(A[b],A[b+1],fu),fv);return[g(FD),g(FY),g(FQ)]}
function H(x,z){const f=F(x,z),d=f[0],top=ss(.84,1,f[2]),lp=1-.78*(1-ss(RL*.8,RL*1.4,Math.hypot(x-CX,z-CZ)));
 const hill=(fbm(x*.021+9,z*.021)*46-12)*ss(5,52,d)*(1-.7*top)*lp;
 const wall=ss(40,150,d)*34*(1-top)-ss(8,120,d)*62*top;
 return f[1]-.6*(1-ss(2.5,7,d))+hill+wall+(fbm(x*.16,z*.16)-.5)*1.6*ss(3,12,d)}
// 每組：天頂、地平線、地面、陰影、等高線
const PAL={paper:['#ffffff','#ffffff','#ffffff','#e9eef0','#c9d3d6'],
 morning:['#7db4dc','#e9f3f5','#f7f7f2','#8fb0ba','#1e4544'],
 noon:['#4f9bd3','#dcecef','#eef1e4','#7fa39b','#1e4544'],
 gold:['#4d86b8','#ffd9a6','#fbe6c9','#a98a80','#6a4436'],
 dusk:['#1d3360','#f08a5c','#b98a8c','#3a3a63','#f3c3a4'],
 night:['#050b1a','#16324d','#31506a','#0a1728','#6f97b3'],
 dawn:['#2f74b8','#ffd0b4','#fff1e6','#8a8fb4','#7c5a66']};
for(const k in PAL)PAL[k]=PAL[k].map(h=>new T.Color(h));
const v3=(n)=>({value:new T.Color(1,1,1)});
const U={uSky:v3(),uHor:v3(),uLand:v3(),uSh:v3(),uLn:v3(),uMorph:{value:0},uFog:{value:.004},uMist:{value:0},uNight:{value:0},uSun:{value:new T.Vector3(-.55,.5,-.5).normalize()},uCar:{value:new T.Vector3()},uDir:{value:new T.Vector3(0,0,-1)},uProg:{value:0},uCam:{value:new T.Vector3()}};
const CH=`uniform vec3 uSky,uHor,uLand,uSh,uLn,uSun,uCar,uDir,uCam;uniform float uMorph,uFog,uMist,uNight,uProg;
vec3 air(vec3 c,vec3 p){float d=distance(p,uCam);float f=1.-exp(-pow(d*uFog,1.6));f=mix(0.,f,uMorph);c=mix(c,uHor,f);
 float m=smoothstep(uMist,uMist-22.,p.y)*step(.5,uMist);return mix(c,mix(uHor,vec3(1.),.35),m*.96);}
float lampAt(vec3 p){vec3 q=p-uCar;float d=length(q);float a=dot(q/max(d,.01),uDir);return uNight*smoothstep(.86,.97,a)*exp(-d*.028)*1.5;}`;
let R,S,C,car,wheels=[],terr,trees,pins=[],stars,ok=false,W=1,Hh=1;
const mat=(o)=>new T.ShaderMaterial({...o,uniforms:{...U,...(o.uniforms||{})}});
const solidMat=col=>mat({uniforms:{uC:{value:new T.Color(col)},uGlow:{value:0}},vertexShader:`varying vec3 vP,vN;void main(){vec4 p=vec4(position,1.);vec3 n=normal;
#ifdef USE_INSTANCING
p=instanceMatrix*p;n=mat3(instanceMatrix)*n;
#endif
p=modelMatrix*p;vP=p.xyz;vN=normalize(mat3(modelMatrix)*n);gl_Position=projectionMatrix*viewMatrix*p;}`,
 fragmentShader:CH+`varying vec3 vP,vN;uniform vec3 uC;uniform float uGlow;void main(){vec3 n=normalize(vN);float l=clamp(dot(n,uSun)*.5+.55,0.,1.);vec3 c=uC*mix(mix(uSh,vec3(1.),.35),vec3(1.06),l);
 c=mix(c,uC*.28+uHor*.1,uNight*.75);c+=uC*lampAt(vP)*.6*step(.5,uMorph);c=mix(c,uC,uGlow);gl_FragColor=vec4(uGlow>.5?c:air(c,vP),1.);}`});
function terrain(){const nx=190,nz=520,w=330,z0=90,z1=-830,n=(nx+1)*(nz+1),p=new Float32Array(n*3),g=new Float32Array(n*2),idx=new Uint32Array(nx*nz*6);let k=0;
 const hs=new Float32Array(n);
 for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){const u=i/nx*2-1,x=Math.sign(u)*Math.pow(Math.abs(u),1.35)*w/2,z=mix(z0,z1,j/nz),a=j*(nx+1)+i;hs[a]=H(x,z);p[a*3]=x;p[a*3+1]=hs[a];p[a*3+2]=z}
 for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){const a=j*(nx+1)+i,l=a-(i>0),r=a+(i<nx),d=a-(j>0?nx+1:0),e=a+(j<nz?nx+1:0);g[a*2]=(hs[r]-hs[l])/(p[r*3]-p[l*3]);g[a*2+1]=(hs[e]-hs[d])/(p[e*3+2]-p[d*3+2])}
 for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+nx+1;idx.set([a,a+1,b,b,a+1,b+1],k);k+=6}
 const G=new T.BufferGeometry();G.setAttribute('position',new T.BufferAttribute(p,3));G.setAttribute('aG',new T.BufferAttribute(g,2));G.setIndex(new T.BufferAttribute(idx,1));
 const m=mat({vertexShader:`attribute vec2 aG;uniform float uMorph;varying vec3 vP;varying vec2 vG;varying float vH;void main(){vec3 p=position;vH=p.y;p.y*=uMorph;vP=p;vG=aG*uMorph;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
 fragmentShader:CH+`varying vec3 vP;varying vec2 vG;varying float vH;void main(){vec3 n=normalize(vec3(-vG.x,1.,-vG.y));float l=smoothstep(-.15,.95,dot(n,uSun));
 vec3 c=mix(uSh,uLand,l);c=mix(c,uSh,(1.-n.y)*.35);float s=vH/2.6,fw=max(fwidth(s),.0001),e=abs(fract(s-.5)-.5);float ln=1.-smoothstep(fw*.6,fw*1.5,e);
 float s5=vH/13.,fw5=max(fwidth(s5),.0001);float l5=1.-smoothstep(fw5*1.,fw5*2.2,abs(fract(s5-.5)-.5));
 float q=uMorph*smoothstep(620.,140.,distance(vP,uCam));c=mix(c,uLn,(ln*.2*(1.-smoothstep(.25,.6,fw))+l5*.32)*q);
 c+=vec3(1.,.9,.68)*lampAt(vP)*.62;gl_FragColor=vec4(air(c,vP),1.);}`,extensions:{derivatives:true}});
 const M=new T.Mesh(G,m);M.frustumCulled=false;return M}
function ribbon(){const n=1400,p=[],a=[],ix=[];for(let i=0;i<=n;i++){const t=mix(-.06,1.0,i/n),[x,z]=P(t),[lx,lz]=lft(t),y=Y(t)+(t>TA&&t<TB?.05:0),w=1.5;for(const s of[-1,1]){p.push(x-s*w*lx,y,z-s*w*lz);a.push(t,s)}if(i<n){const b=i*2;ix.push(b,b+1,b+2,b+2,b+1,b+3)}}
 const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(p,3));G.setAttribute('aT',new T.Float32BufferAttribute(a,2));G.setIndex(ix);
 const M=new T.Mesh(G,mat({side:T.DoubleSide,vertexShader:`attribute vec2 aT;uniform float uMorph;varying vec2 vT;varying vec3 vP;void main(){vec3 p=position;p.y=p.y*uMorph+.22;vP=p;vT=aT;gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
 fragmentShader:CH+`varying vec2 vT;varying vec3 vP;void main(){float done=step(vT.x,uProg);vec3 blue=vec3(.0,.443,.808);float e=smoothstep(.72,.8,abs(vT.y));vec3 ahead=mix(vec3(.93,.96,.97),blue,step(.5,fract(vT.x*230.))*step(abs(vT.y),.13));
 vec3 c=mix(ahead,blue,done);c=mix(c,mix(blue,vec3(1.),done),e);c=mix(blue,c,uMorph);c=mix(c,c*.55,uNight*.8);c+=vec3(1.,.9,.7)*lampAt(vP)*.35;if(uMorph<.02&&vT.x>uProg+.55)discard;gl_FragColor=vec4(air(c,vP),1.);}`}));M.frustumCulled=false;return M}
function tree(){const a=new T.ConeGeometry(1.15,2.6,7,1),b=new T.ConeGeometry(.82,2.2,7,1);a.translate(0,1.7,0);b.translate(0,3.1,0);const pos=[],nor=[];for(const g0 of[a,b]){const g=g0.toNonIndexed();g.computeVertexNormals();pos.push(...g.attributes.position.array);nor.push(...g.attributes.normal.array)}const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(pos,3));G.setAttribute('normal',new T.Float32BufferAttribute(nor,3));
 const N=1700,I=new T.InstancedMesh(G,solidMat('#2f6a5c'),N),m=new T.Matrix4();let c=0,i=0;while(c<N&&i<60000){i++;const t=hash(i,1)*1.08-.04,s=hash(i,2)<.5?-1:1,d=8+Math.pow(hash(i,3),1.5)*110,[px,pz]=P(t),[lx,lz]=lft(t),x=px+s*d*lx,z=pz+s*d*lz,f=F(x,z);if(f[0]<6.5||Math.hypot(x-CX,z-CZ)<RL*.82&&hash(i,11)<.8||vn(x*.03+40,z*.03)<.47||f[2]>.88&&hash(i,9)<.85||Math.abs(x)>158||z<-828)continue;const k=.75+hash(i,4)*1.25;m.makeRotationY(hash(i,5)*6).scale(new T.Vector3(k,k*(.9+hash(i,6)*.5),k)).setPosition(x,H(x,z)-.3,z);I.setMatrixAt(c++,m)}I.count=c;I.frustumCulled=false;return I}
function jeep(){const G=new T.Group(),b=(w,h,d,x,y,z,c,p=G)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),solidMat(c));m.position.set(x,y,z);p.add(m);return m};
 const g='#1f6b5e',k='#1b2226',w='#eef3f2';b(1.72,.52,3.5,0,.88,0,g);b(1.5,.3,1.15,0,1.2,-1.1,g);b(1.62,.62,1.95,0,1.45,.62,w);b(1.66,.1,2.05,0,1.8,.62,g);b(1.5,.44,.06,0,1.46,-.38,'#34505c');b(.04,.4,1.5,.83,1.47,.62,'#34505c');b(.04,.4,1.5,-.83,1.47,.62,'#34505c');
 b(1.9,.2,.22,0,.72,-1.84,k);b(1.9,.2,.22,0,.72,1.8,k);b(1.3,.09,1.3,0,1.94,.65,k);
 for(const s of[-1,1]){b(.3,.2,.5,s*.92,1.0,-1.1,k);b(.3,.2,.5,s*.92,1.0,1.1,k);const l=b(.28,.22,.06,s*.6,1.02,-1.77,'#fff4cf');l.material.uniforms.uGlow.value=1;const r=b(.18,.2,.06,s*.72,1,1.77,'#e5342b');r.material.uniforms.uGlow.value=1}
 const sp=new T.Mesh(new T.CylinderGeometry(.4,.4,.24,18),solidMat(k));sp.rotation.x=Math.PI/2;sp.position.set(0,1.2,1.92);G.add(sp);
 for(const s of[-1,1])for(const z of[-1.12,1.12]){const o=new T.Group();const y=new T.Mesh(new T.CylinderGeometry(.47,.47,.34,20),solidMat(k)),h=new T.Mesh(new T.CylinderGeometry(.2,.2,.36,6),solidMat('#c8d2d2'));o.add(y,h);y.rotation.z=h.rotation.z=Math.PI/2;o.position.set(s*.88,.47,z);G.add(o);wheels.push(o)}
 const sh=new T.Mesh(new T.CircleGeometry(1.9,24),new T.MeshBasicMaterial({color:0,transparent:true,opacity:.22,depthWrite:false}));sh.rotation.x=-Math.PI/2;sh.scale.set(.75,1.15,1);sh.position.y=.06;G.add(sh);G.scale.setScalar(1.25);return G}
function pin(txt,t){const c=document.createElement('canvas');c.width=256;c.height=330;const x=c.getContext('2d');x.fillStyle='#1e4544';x.beginPath();x.arc(128,118,108,Math.PI*.86,Math.PI*.14);x.quadraticCurveTo(190,210,128,322);x.quadraticCurveTo(66,210,24,165);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(128,118,82,0,7);x.fill();x.fillStyle='#1e4544';x.font='800 108px Archivo,Arial';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,128,124);
 const s=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(c),transparent:true,fog:false}));s.center.set(.5,0);s.scale.set(4.2,5.4,1);const[px,pz]=P(t),[lx,lz]=lft(t);const k=-4.2;s.userData={t,x:px+k*lx,z:pz+k*lz};return s}
const cur={ov:0,ox:0,oz:0,oh:200,ob:100,os:0,t:.0,f:0,side:0,up:150,back:1,look:0,ahead:0,shift:0,fov:38,fog:.0015,mist:0,morph:0,night:0,tree:0};let pal=PAL.paper.map(c=>c.clone()),tw=null,yaw=0,onf=()=>{};
const ez=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
function to(s,dur){const a={...cur},p0=pal.map(c=>c.clone()),b={...cur,ov:0,f:s.t,...s};const p1=PAL[s.pal];if(b.f===undefined)b.f=b.t;if(!dur){Object.assign(cur,b);p1.forEach((c,i)=>pal[i].copy(c));tw=null;return}tw={a,b,p0,p1,s:performance.now(),d:dur}}
function dirAt(t){const e=.006,a=P(t-e),b=P(t+e);return new T.Vector3(b[0]-a[0],(Y(t+e)-Y(t-e)),b[1]-a[1])}
let lastT=0,m4=new T.Matrix4(),v=new T.Vector3(),la=new T.Vector3();
function frame(now){requestAnimationFrame(frame);if(document.hidden)return;
 if(tw){const k=cl((now-tw.s)/tw.d,0,1),e=ez(k);for(const q in tw.b)if(typeof tw.b[q]==='number')cur[q]=mix(tw.a[q]??tw.b[q],tw.b[q],e);pal.forEach((c,i)=>c.lerpColors(tw.p0[i],tw.p1[i],e));if(k>=1)tw=null}
 [U.uSky,U.uHor,U.uLand,U.uSh,U.uLn].forEach((u,i)=>u.value.copy(pal[i]));
 U.uMorph.value=cur.morph;U.uFog.value=cur.fog;U.uMist.value=cur.mist;U.uNight.value=cur.night;U.uProg.value=cur.t;
 const M=cur.morph,t=cur.t,[x,z]=P(t),y=Y(t)*M,d=dirAt(t);d.y*=M;const pitch=Math.atan2(d.y,Math.hypot(d.x,d.z)),hd=Math.atan2(-d.x,-d.z),roll=Math.sin(t*140)*.05+Math.sin(t*61)*.05;
 car.position.set(x,y+.22,z);car.rotation.set(0,0,0);car.rotation.order='YXZ';car.rotation.y=hd;car.rotation.x=pitch;car.rotation.z=roll*M+(tw?Math.sin(now*.02)*.012:0);car.scale.setScalar(1.25*Math.max(.001,M));
 const dt=(t-lastT)*900;lastT=t;wheels.forEach(w=>w.rotation.x-=dt/.58);
 U.uCar.value.set(x,y+1.6,z);U.uDir.value.copy(d).normalize();U.uDir.value.y-=.05;U.uDir.value.normalize();
 const f=cur.f,fd=dirAt(f);fd.y=0;fd.normalize();const[fx,fz]=P(f),fy=Y(f)*M,sw=Math.sin(now*.00022)*.6*M;
 v.set(fx-fd.x*cur.back-fd.z*(cur.side+sw),0,fz-fd.z*cur.back+fd.x*(cur.side+sw));v.y=Math.max(fy+cur.up,M>.3?H(v.x,v.z)*M+2.2:0);
 la.set(fx+fd.x*cur.ahead,fy+cur.look,fz+fd.z*cur.ahead);if(cur.ov>.001){const o=cur.ov,tx=CX+cur.ox,tz=CZ+cur.oz,ty=Y(TA)*M;v.lerp(new T.Vector3(tx+cur.os,ty+cur.oh,tz+cur.ob),o);la.lerp(new T.Vector3(tx,ty,tz),o)}C.position.copy(v);U.uCam.value.copy(v);C.up.set(0,1,0);if(cur.up>100&&cur.back<4)C.up.set(0,0,-1);C.lookAt(la);
 C.fov=cur.fov*(W/Hh<1.4?Math.min(1.5,1.6/(W/Hh)):1);C.aspect=W/Hh;C.setViewOffset(W,Hh,-cur.shift*W,0,W,Hh);C.updateProjectionMatrix();
 pins.forEach(p=>{const u=p.userData;p.position.set(u.x,Y(u.t)*M+.2,u.z);const k=cl(M*1.4-.4,0,1)*(.45+.55*ss(40,90,C.position.distanceTo(p.position)))*(1+(cl(C.position.distanceTo(p.position)/42,1,6)-1)*cl((cur.up-12)/24,0,1));p.scale.set(4.2*k+.001,5.4*k+.001,1);p.material.opacity=cl(M*2-1,0,1);p.material.depthTest=cur.ov<.5;p.renderOrder=cur.ov<.5?0:9});
 trees.scale.y=Math.max(.001,M);trees.visible=M>.15;stars.material.opacity=cur.night;stars.position.copy(C.position);
 sky.position.copy(C.position);R.render(S,C);onf({t,pitch:pitch*57.3,roll:car.rotation.z*57.3,alt:Y(t)})}
let sky;
function init(cv,pinsDef,cb){onf=cb;try{R=new T.WebGLRenderer({canvas:cv,antialias:true,powerPreference:'high-performance'})}catch(e){return false}
 R.outputColorSpace=T.LinearSRGBColorSpace;R.setPixelRatio(Math.min(devicePixelRatio||1,1.75));S=new T.Scene();C=new T.PerspectiveCamera(38,1,.3,1600);
 sky=new T.Mesh(new T.SphereGeometry(1200,32,20),mat({side:T.BackSide,depthWrite:false,vertexShader:`varying vec3 vD;void main(){vD=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:CH+`varying vec3 vD;void main(){vec3 d=normalize(vD);float h=smoothstep(-.02,.55,d.y);vec3 c=mix(uHor,uSky,pow(h,.72));float s=dot(d,normalize(vec3(uSun.x,.16,uSun.z)));c+=(uHor*.55+.1)*pow(max(s,0.),22.)*.4*uMorph*(1.-uNight);c=mix(c,vec3(1.),smoothstep(.9986,.9991,s)*uMorph*(1.-uNight));gl_FragColor=vec4(c,1.);}`}));sky.renderOrder=-1;S.add(sky);
 terr=terrain();trees=tree();car=jeep();S.add(terr,ribbon(),trees,car);pins=pinsDef.map(([n,t])=>pin(n,t));pins.forEach(p=>S.add(p));
 const sp=[];for(let i=0;i<1500;i++){const a=hash(i,21)*6.283,e=Math.asin(hash(i,22)*.96+.03);sp.push(Math.cos(a)*Math.cos(e)*900,Math.sin(e)*900,Math.sin(a)*Math.cos(e)*900)}const sg=new T.BufferGeometry();sg.setAttribute('position',new T.Float32BufferAttribute(sp,3));stars=new T.Points(sg,new T.PointsMaterial({color:'#fff',size:2.1,sizeAttenuation:false,transparent:true,opacity:0,depthWrite:false,fog:false}));S.add(stars);
 const rs=()=>{W=cv.clientWidth||innerWidth;Hh=cv.clientHeight||innerHeight;R.setSize(W,Hh,false)};rs();addEventListener('resize',rs);ok=true;requestAnimationFrame(frame);return true}
return{init,to,Y,get ok(){return ok}}})();
