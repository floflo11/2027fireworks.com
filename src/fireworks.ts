// Recipe -> GPU ribbons. Every spark's path is solved in the vertex shader, so the CPU only writes it once.
import * as THREE from 'three'
import {COLORS,RISE,rand,hash,type Recipe} from './recipe'
const SEG=7, STRIDE=20
// a4.z holds the spark's manner: whole part 0 twinkles out, 1 sheds a glitter trail, 2 strobes, 3 is lettering that stays lit; the fraction is how strongly.
const vert=`
attribute vec2 rib; attribute vec4 a0,a1,a2,a3,a4; uniform float uT,uCalm,uGain; uniform vec2 uRes; uniform float uMin; varying vec4 vC; varying vec4 vS; varying vec2 vH;
float h1(float n){return fract(sin(n)*43758.5);}
vec3 path(float t){float k=a1.w,e=1.-exp(-k*t);return a0.xyz+a1.xyz*e/k-vec3(0,a4.x,0)*(t/k-e/(k*k));}
void main(){float t=uT-a0.w,life=a2.w;
 if(t<0.||t>life){gl_Position=vec4(2,2,2,1);return;}
 float mode=floor(a4.z),amt=fract(a4.z),r=a4.w,glit=mode==1.?amt:0.;
 float tail=a4.y*min(1.,t*1.6),lag=rib.x*tail,tt=max(0.,t-lag);
 vec3 o=path(tt);o.y-=glit*lag*lag*.05;
 vec4 p=projectionMatrix*viewMatrix*vec4(o,1.),q=projectionMatrix*viewMatrix*vec4(path(tt+.02),1.);
 vec2 d=(q.xy/q.w-p.xy/p.w)*uRes;float l=length(d);d=l>1e-4?d/l:vec2(0,1);
 float hot=1.-rib.x,w=max(uMin,a3.w*uRes.y*.5*projectionMatrix[1][1]/p.w)*(.3+.7*hot);
 vec2 n=vec2(-d.y,d.x);p.xy+=(n*rib.y*w+d*(rib.x<.01?w:0.))/uRes*2.*p.w;gl_Position=p;
 float u=t/life,f=1.-smoothstep(mode==3.?.72:.5,1.,u),fl=1.;
 if(mode==2.){float on=step(.62,h1(floor(uT*11.+r*9.)*3.7+r*78.2));fl=mix(1.,mix(on*2.6+.05,.8,uCalm),amt*smoothstep(.2,.4,u));}
 else fl=mix(1.,.12+1.5*step(.45,h1(floor(uT*mix(15.,4.,uCalm)+r*5.)*12.9+r*78.2)),amt*smoothstep(.45,.8,u));
 vec3 c=mix(a2.xyz,a3.xyz,smoothstep(.4,.58,u));c=mix(vec3(1.25,1.12,.95),c,smoothstep(-.06,.2,t));c*=mix(vec3(1.),vec3(1.,.62,.3),glit*smoothstep(.05,.6,rib.x));c*=mix(vec3(1.),vec3(.95,.5,.28),smoothstep(.72,1.,u)*.8);
 float burn=exp(-t*2.3);
 vC=vec4(c*uGain*smoothstep(-.02,.1,t)*(1.75+.5*hot*burn)*(.55+.45*smoothstep(0.,.4,t)),f*fl*hot*mix(hot,1.,glit*.5));
 vH=vec2(uGain*uGain*hot*hot*(.1+.45*burn),glit*smoothstep(0.,.12,rib.x));vS=vec4(rib.y,tt,r,uT);}`
const frag=`varying vec4 vC,vS;varying vec2 vH;float h1(float n){return fract(sin(n)*43758.5);}
void main(){float a=clamp(1.-abs(vS.x),0.,1.),g=1.;
 if(vH.y>.01){float c=floor(vS.y*30.),n=h1(c*1.7+vS.z*91.);g=mix(1.,n*n*2.9*step(.4,fract(n*7.+vS.w*(1.+n*2.5))),vH.y);}
 gl_FragColor=vec4(max(vC.rgb*(a*a*3.)+vec3(1.,.93,.82)*(vH.x*a*a*a*a*2.4),0.)*(max(vC.a,0.)*g),1.);}`
// Smoke and the flash at the heart of a burst: a few soft billboards. s0 = place, birth. s1 = size, turn, life, flash?
const puffVert=`attribute vec4 s0,s1;attribute vec3 s2;uniform float uT,uGain;uniform vec4 uL[4];uniform vec3 uC[4];varying vec2 vU;varying vec2 vW;varying vec3 vL;varying vec2 vA;
void main(){float t=uT-s0.w,life=s1.z,u=t/life;vU=position.xy;if(t<0.||u>1.){gl_Position=vec4(2,2,2,1);return;}
 float flash=s1.w,R=flash>.5?s1.x*(.55+.45*u):s1.x*(.45+.75*(1.-exp(-t*.7)));
 vec3 c=s0.xyz+(flash>.5?vec3(0.):vec3(.11,.035,0.)*t);vec4 p=viewMatrix*vec4(c,1.);p.xy+=position.xy*R;gl_Position=projectionMatrix*p;
 float cs=cos(s1.y+t*.05),sn=sin(s1.y+t*.05);vW=mat2(cs,sn,-sn,cs)*position.xy*.23+s1.y;
 if(flash>.5){vL=s2*uGain*exp(-t*9.)*smoothstep(0.,.03,t);vA=vec2(1.,0.);return;}
 vL=vec3(.035,.04,.062);for(int i=0;i<4;i++){vec3 d=uL[i].xyz-c;vL+=uC[i]*uL[i].w/(1.+1.6*dot(d,d));}
 vA=vec2(0.,smoothstep(0.,.5,t)*(1.-u)*(1.-u)*s2.x);}`
const puffFrag=`uniform sampler2D uN;uniform float uT;varying vec2 vU,vW,vA;varying vec3 vL;
void main(){float q=dot(vU,vU);if(q>.97)discard;float e=1.-q;
 if(vA.x>.5){gl_FragColor=vec4(vL*(e*e*e*.3+pow(e,30.)*2.),0.);return;}
 float n=texture2D(uN,vW+uT*.004).r*.65+texture2D(uN,vW*2.3-uT*.006).r*.35,d=e*sqrt(e)*smoothstep(.36,.66,n)*vA.y;
 gl_FragColor=vec4(vL*d,d*.35);}`
/** A small tile of cloud, the same everywhere. */
function cloud(){const N=128,g=rand(27),o=new Uint8Array(N*N*4),oct=[4,8,16,32].map(c=>({c,v:Float32Array.from({length:c*c},g)}))
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){let s=0,w=.5,W=0
    for(const {c,v} of oct){const X=x/N*c,Y=y/N*c,i=X|0,j=Y|0,k=(t:number)=>t*t*(3-2*t),a=k(X-i),b=k(Y-j),at=(p:number,q:number)=>v[(q%c)*c+p%c];s+=w*((at(i,j)*(1-a)+at(i+1,j)*a)*(1-b)+(at(i,j+1)*(1-a)+at(i+1,j+1)*a)*b);W+=w;w*=.55}
    const m=s/W*255;o.set([m,m,m,255],(y*N+x)*4)}
  const t=new THREE.DataTexture(o,N,N);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t}
/** Only on the main camera's layer, so the water never pays for it. */
export const HAZE=1
const FLASHES=14, CHUNK=250
export interface Burst{pos:THREE.Vector3;color:THREE.Color;size:number;at:number;kind:string}
export class Fireworks{
  mesh:THREE.Mesh;haze:THREE.Mesh;hazeMat:THREE.ShaderMaterial;mat:THREE.ShaderMaterial;onBurst:(b:Burst)=>void=()=>{}
  private buf:THREE.InstancedInterleavedBuffer;private arr:Float32Array;private i=0;private lo=1e9;private hi=-1;private pending:Burst[]=[]
  private ends:Float64Array;private room:number;private roomAt=0
  private puffs:Float32Array;private puffBuf:THREE.InstancedInterleavedBuffer;private pi=0;private fi=0;private nPuff:number
  private heat=0;private heatAt=0
  constructor(private cap:number,private calm=false){this.room=cap*.3;this.ends=new Float64Array(Math.ceil(cap/CHUNK)).fill(-1e6)
    const g=new THREE.InstancedBufferGeometry(),rib:number[]=[],ix:number[]=[]
    for(let s=0;s<=SEG;s++)rib.push(s/SEG,-1,s/SEG,0,s/SEG,1)
    for(let s=0;s<SEG;s++)for(const c of [0,1]){const a=s*3+c;ix.push(a,a+1,a+3,a+1,a+4,a+3)}
    g.setAttribute('rib',new THREE.Float32BufferAttribute(rib,2));g.setIndex(ix)
    this.arr=new Float32Array(cap*STRIDE).fill(0);for(let i=0;i<cap;i++)this.arr[i*STRIDE+3]=-1e6
    this.buf=new THREE.InstancedInterleavedBuffer(this.arr,STRIDE);this.buf.setUsage(THREE.DynamicDrawUsage)
    for(let a=0;a<5;a++)g.setAttribute('a'+a,new THREE.InterleavedBufferAttribute(this.buf,4,a*4))
    g.instanceCount=cap
    this.mat=new THREE.ShaderMaterial({vertexShader:vert,fragmentShader:frag,uniforms:{uT:{value:0},uRes:{value:new THREE.Vector2(1,1)},uMin:{value:.9},uCalm:{value:calm?1:0},uGain:{value:1}},blending:THREE.AdditiveBlending,depthWrite:false,transparent:true,side:THREE.DoubleSide})
    this.mesh=new THREE.Mesh(g,this.mat);this.mesh.frustumCulled=false;this.mesh.renderOrder=2
    this.nPuff=cap>9000?30:14;const P=this.nPuff+FLASHES,h=new THREE.InstancedBufferGeometry();this.puffs=new Float32Array(P*11);for(let i=0;i<P;i++)this.puffs[i*11+3]=-1e6
    h.setAttribute('position',new THREE.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));h.setIndex([0,1,2,0,2,3]);h.instanceCount=P
    this.puffBuf=new THREE.InstancedInterleavedBuffer(this.puffs,11);this.puffBuf.setUsage(THREE.DynamicDrawUsage);for(const [n,z,o] of [['s0',4,0],['s1',4,4],['s2',3,8]] as const)h.setAttribute(n,new THREE.InterleavedBufferAttribute(this.puffBuf,z,o))
    this.hazeMat=new THREE.ShaderMaterial({vertexShader:puffVert,fragmentShader:puffFrag,uniforms:{uT:{value:0},uGain:{value:1},uN:{value:cloud()},uL:{value:[0,1,2,3].map(()=>new THREE.Vector4())},uC:{value:[0,1,2,3].map(()=>new THREE.Color(0))}},transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor})
    this.haze=new THREE.Mesh(h,this.hazeMat);this.haze.frustumCulled=false;this.haze.renderOrder=1;this.haze.layers.set(HAZE)}
  /** Smoke waits for a free place, so an old cloud never pops out of the sky. */
  private puff(p:THREE.Vector3,t:number,size:number,turn:number,life:number,c:THREE.Color|number,now:number){
    const flash=typeof c!=='number',i=flash?this.nPuff+this.fi++%FLASHES:this.pi,A=this.puffs,j=i*11
    if(!flash){if(A[j+3]+A[j+6]>now)return;this.pi=(this.pi+1)%this.nPuff}
    A.set([p.x,p.y,p.z,t,size,turn,life,flash?1:0,...(flash?[c.r,c.g,c.b]:[c,0,0])],j);this.puffBuf.needsUpdate=true}
  private put(o:THREE.Vector3,t:number,vx:number,vy:number,vz:number,k:number,c:THREE.Color,life:number,c2:THREE.Color,w:number,g:number,tail:number,fl:number,r:number){
    const i=this.i++%this.cap,j=i*STRIDE,A=this.arr
    A[j]=o.x;A[j+1]=o.y;A[j+2]=o.z;A[j+3]=t;A[j+4]=vx;A[j+5]=vy;A[j+6]=vz;A[j+7]=k;A[j+8]=c.r;A[j+9]=c.g;A[j+10]=c.b;A[j+11]=life
    A[j+12]=c2.r;A[j+13]=c2.g;A[j+14]=c2.b;A[j+15]=w;A[j+16]=g;A[j+17]=tail;A[j+18]=fl;A[j+19]=r;const e=i/CHUNK|0;this.ends[e]=Math.max(this.ends[e],t+life);this.lo=Math.min(this.lo,i);this.hi=Math.max(this.hi,i)}
  static place(r:Recipe){const g=rand(r.s+7);return new THREE.Vector3(r.x*.036,1.7+r.h*.036,r.k==='word'||r.k==='draw'?.2:-1.6+g()*1.9)}
  /** Sparks are recycled, so a crowd must share them or fireworks vanish before they open.
   *  Yours and the show's always get a full burst; strangers' thin out, then sit out, as the sky fills. */
  private share(want:number,first:boolean,now:number){
    this.room=Math.min(this.cap*.3,this.room+Math.max(0,now-this.roomAt)*this.cap/8);this.roomAt=now
    const n=first?want:Math.min(want,this.room*.3);if(!first&&n<Math.min(want,this.cap>9000?110:60))return 0
    this.room=Math.max(-this.cap*.25,this.room-n-5);return n/want}
  /** at = seconds on the sky clock when the shell opens. Returns false if the sky was too full to show it. */
  fire(r:Recipe,at:number,now:number,first=true){
    const bang=r.k==='peony'&&r.z<=12 // a small, quick, loud one: cheap enough to fire twenty a second
    const g=rand(r.s+1),p=Fireworks.place(r),A=new THREE.Color(COLORS[r.a].hex),B=new THREE.Color(COLORS[r.b].hex),R=.65+r.z*.0105,big=this.cap>9000?1:.5,want={peony:440,willow:210,palm:80,ring:220,crackle:320,heart:300,draw:300,word:Math.min(1100,190*[...(r.w??'')].length+60)}[r.k]*(bang?.24:1)*big,part=this.share(want,first||r.k==='word'&&this.room>want,now)
    if(!part)return false
    const tick=r.k==='word'&&r.s===1&&/^\d{1,2}$/.test(r.w!),q=big*part,V=g(),V2=g(),S=R*(1.12+g()*.28)
    const rise=RISE/1000,gold=new THREE.Color('#ffa742'),amber=new THREE.Color('#ff7a1c'),white=new THREE.Color('#fff3dc'),from=new THREE.Vector3(p.x*.82,.03,p.z+.5)
    if(at-now>.05){const k=1.5,e=(1-Math.exp(-k*rise))/k,tint=gold.clone().lerp(A,.35);for(let i=0;i<5;i++){const j=()=>(g()-.5)*(i?.09:0)
      this.put(from,at-rise+i*.015,(p.x-from.x)/e+j(),(p.y-from.y)/e*(1-i*.025),(p.z-from.z)/e+j(),k,i?gold:white,rise+.04,i?amber:tint,i?.009:.026,0,i?.9:.6,1.9,g())}}
    const dir=()=>{const z=g()*2-1,a=g()*6.2832,s=Math.sqrt(1-z*z);return [s*Math.cos(a),z,s*Math.sin(a)]}
    // even spacing over the ball, nudged a little: a real shell packs its stars in a neat layer
    const ball=(n:number,rad:number,k:number,life:number,c:THREE.Color,c2:THREE.Color,w:number,gr:number,tail:number,fl:number,sp=.06,o=p,t=at)=>{const N=Math.max(1,Math.round(n*q)),a0=g()*6.2832;for(let i=0;i<N;i++){const y=1-(i+.5+(g()-.5)*.8)/N*2,a=a0+i*2.39996+(g()-.5)*.25,s=Math.sqrt(Math.max(0,1-y*y)),m=rad*k*(1-sp+g()*sp*2);this.put(o,t,s*Math.cos(a)*m,y*m,s*Math.sin(a)*m,k,c,life*(.82+g()*.3),c2,w,gr,tail,fl,g())}}
    const spot=(v:number[],k:number,gr:number,t:number)=>{const e=1-Math.exp(-k*t);return new THREE.Vector3(p.x+v[0]*e/k,p.y+v[1]*e/k-gr*(t/k-e/(k*k)),p.z+v[2]*e/k)}
    const flat=(pts:number[][],scale:number,life:number,n=2,w=.017)=>{const k=3.4,jit=n>1?.02:.004;for(const [x,y] of pts)for(let c=0;c<n;c++){const j=()=>(g()-.5)*jit;this.put(p,at,(x*scale+j())*k,(y*scale+j())*k,j()*k*2,k,A,life*(.85+g()*.3),B,c?w*.75:w,.035,n>1?.22:.05,n>1?3.6:3.25,g())}}
    if(bang){ball(90,.7+r.z*.045+g()*.4,4,.9,white,A,.027,.2,.3,.6,.12);this.pending.push({pos:p,color:A,size:.8,at,kind:'bang'});return true}
    if(r.k==='peony'){
      if(V<.34){ball(250,S,2.1,3.1,A,B,.021,.2,.4,.55);ball(110,S*.62,2.1,2.8,B,A,.018,.18,.3,.4);ball(80,S*.26,2.3,2.3,white,gold,.017,.14,.16,2.7)} // pistil that sparkles
      else if(V<.6){ball(300,S*1.04,1.9,3.5,A,B,.017,.26,.95,1.55);ball(140,S*.42,2.1,2.7,B,white,.019,.18,.25,.5)} // chrysanthemum: every star draws a line
      else if(V<.82){const mid=S*.55;ball(330,S,2.1,3.3,A,B,.022,.17,.24,2.8);ball(110,mid,2.1,3,white,A,.017,.17,.24,.6)} // turns colour, then strobes
      else{const k=2.2;ball(200,S*.8,k,2.6,A,A,.02,.2,.45,.4);for(let b=0;b<12;b++){const d=dir(),m=S*.86*k,v=[d[0]*m,d[1]*m,d[2]*m],t=.95+g()*.35;ball(20,S*.3,3.2,1.5,white,B,.016,.2,.2,2.6,.2,spot(v,k,.2,t),at+t)}}} // stars that burst again
    else if(r.k==='willow'){const tip=V<.5?A:A.clone().lerp(gold,.6);ball(150,S*1.12,1.45,5,tip,gold,.018,.4,2.3,1.94,.12);ball(60,S*.8,1.45,4.6,gold,amber,.015,.36,1.8,1.94,.25)}
    else if(r.k==='palm'){const N=V<.5?11:14,split=V2<.5,arm=big<1?3:5,rest=Math.max(0,Math.round(80*q)-N*arm)
      for(let i=0;i<N;i++){const a=i/N*6.2832+g()*.3,u=.3+g()*.95,m=S*(1.75+g()*.3);for(let c=0;c<arm*Math.min(1,part*1.3);c++){const f=1-c*.045,j=()=>(g()-.5)*.1;this.put(p,at,Math.cos(a)*m*f+j(),u*m*f+j(),Math.sin(a)*m*f+j(),1.55,c?gold:A,3.6-c*.12,c?amber:B,c?.014:.03,.62,1.15-c*.08,1.85,g())}
        if(split)for(let c=0;c<rest/N;c++){const d=dir(),o=spot([Math.cos(a)*m,u*m,Math.sin(a)*m],1.55,.62,1.5);this.put(o,at+1.5,d[0]*.9,d[1]*.9,d[2]*.9,3,white,1.4,B,.018,.25,.2,2.6,g())}}
      if(!split)ball(rest/Math.max(q,.01),S*.3,2.4,1.9,B,A,.018,.2,.2,2.6)}
    else if(r.k==='ring'){const hoop=(n:number,rad:number,x:number,y:number,c:THREE.Color,c2:THREE.Color)=>{n=n*q|0;for(let i=0;i<n;i++){const a=i/n*6.2832,v=new THREE.Vector3(Math.cos(a),Math.sin(a),0).applyEuler(new THREE.Euler(x,y,0)).multiplyScalar(rad*2.3*(1+(g()-.5)*.02));this.put(p,at,v.x,v.y,v.z,2.3,c,2.9+g()*.4,c2,.021,.15,.5,.5,g())}}
      const x=g()*1.2-.6,y=g()*1.2-.6;if(V<.5){hoop(130,S*1.16,x+.95,y,A,A);ball(90,S*.62,2.3,2.8,B,white,.019,.17,.28,.6)}
      else{hoop(85,S*1.16,x+.9,y,A,B);hoop(85,S*1.02,x-.75,y+.5,B,A);ball(50,S*.32,2.3,2.4,white,gold,.018,.15,.2,2.7)}}
    else if(r.k==='crackle'){ball(150,S*.95,2.4,2.5,A,B,.018,.2,.4,.4);for(let i=0;i<170*q;i++){const d=dir(),m=S*(.3+Math.sqrt(g())*.75),o=new THREE.Vector3(p.x+d[0]*m,p.y+d[1]*m-.12,p.z+d[2]*m),e=dir();this.put(o,at+.8+g()*g()*1.9,e[0]*.7,e[1]*.7,e[2]*.7,5,white,.16+g()*.3,gold,.026+g()*.014,.2,.07,2.9,g())}}
    else if(r.k==='heart'){const pts=[];for(let i=0;i<150*q;i++){const a=i/(150*q)*6.2832;pts.push([Math.sin(a)**3,(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))/16])}flat(pts,S*.95,3.8,2,.027)}
    else if(r.k==='draw')flat([...resample(r.p!,150*q|0),...dots(r.p!)],R*1.15,4,2,.022)
    // the show's own countdown digits leave before the next one arrives
    else if(r.k==='word'){const w=wordPoints(r.w!,Math.min(1100,190*[...r.w!].length+60)*(big<1?.8:1)*part|0);flat(w,(.9+r.z*.008)*(.5+.16*Math.min(7,[...r.w!].length)),tick?1.12:r.s===1?4.4:4,1,r.s===1?.02:.0175)}
    const lettering=r.k==='word'||r.k==='draw'||r.k==='heart',sg=rand(r.s+11)
    if(!this.calm)this.puff(p,at,S*(lettering?.7:1.25),0,.5,A.clone().lerp(white,.25).multiplyScalar(lettering?.5:1.3),now)
    for(let i=0;i<(tick?0:lettering?1:2);i++)this.puff(new THREE.Vector3(p.x+(sg()-.5)*S*.9,p.y+(sg()-.5)*S*.7,p.z-.3-sg()*.4),at+.15+i*.2,S*(1.05+sg()*.55),sg()*6.28,6+sg()*2.5,lettering?.35:.9,now)
    this.pending.push({pos:p,color:A.clone().lerp(new THREE.Color('#fff'),.12),size:R,at,kind:r.k});return true}
  /** Like a camera stopping down: many shells at once keep their colours instead of burning out to white. */
  private expose(now:number){const dt=Math.min(5,Math.max(0,now-this.heatAt));this.heatAt=now;this.heat*=Math.exp(-dt*.9);const u=this.mat.uniforms.uGain,to=Math.max(.42,1/(1+.3*Math.max(0,this.heat-1.2)));u.value+=(to-u.value)*(1-Math.exp(-dt*8));this.hazeMat.uniforms.uGain.value=u.value}
  update(now:number){this.expose(now)
    let n=this.ends.length;while(n&&this.ends[n-1]<now)n--;(this.mesh.geometry as THREE.InstancedBufferGeometry).instanceCount=Math.min(this.cap,n*CHUNK) // no work for sparks that are out
    this.mat.uniforms.uT.value=this.hazeMat.uniforms.uT.value=now
    if(this.hi>=0){this.buf.clearUpdateRanges();this.buf.addUpdateRange(this.lo*STRIDE,(this.hi-this.lo+1)*STRIDE);this.buf.needsUpdate=true;this.lo=1e9;this.hi=-1}
    this.pending=this.pending.filter(b=>b.at>now||(now-b.at<.5&&(this.heat+=b.kind==='willow'?1.3:b.kind==='bang'?.1:b.kind==='peony'?1:.5,this.onBurst(b)),false))}}
/** Taps and tiny marks, like the eyes on a face, are too short to win any stars by length, so each gets its own. */
export const dots=(st:number[][])=>st.flatMap(s=>{const x=s[s.length-2],y=s[s.length-1];return Math.hypot(x-s[0],y-s[1])<9&&s.length<9?[[s[0]/100,s[1]/100],[x/100+.012,y/100+.012],[s[0]/100-.012,s[1]/100+.012]]:[]})
export function resample(st:number[][],n:number){const segs:number[][]=[];let L=0
  for(const s of st)for(let i=0;i+3<s.length;i+=2){const l=Math.hypot(s[i+2]-s[i],s[i+3]-s[i+1]);if(l){segs.push([s[i],s[i+1],s[i+2],s[i+3],l]);L+=l}}
  const o:number[][]=[];let acc=0,j=0;for(let i=0;i<n&&segs.length;i++){const d=(i+.5)/n*L;while(j<segs.length-1&&acc+segs[j][4]<d)acc+=segs[j++][4];const s=segs[j],f=(d-acc)/s[4];o.push([(s[0]+(s[2]-s[0])*f)/100,(s[1]+(s[3]-s[1])*f)/100])}return o}
const words=new Map<string,number[][]>()
function wordPoints(w:string,n:number){const key=w+n;let c=words.get(key);if(c)return c
  const cv=document.createElement('canvas');cv.width=640;cv.height=200;const x=cv.getContext('2d',{willReadFrequently:true})!
  x.textAlign='center';x.textBaseline='middle';let s=150;x.font=`${s}px Federo, system-ui, sans-serif`;const m=x.measureText(w).width;if(m>610){s*=610/m;x.font=`${s}px Federo, system-ui, sans-serif`}
  x.fillStyle='#fff';x.fillText(w,320,104)
  const wide=Math.min(610,x.measureText(w).width),d=x.getImageData(0,0,640,200).data;let area=0;for(let i=0;i<128000;i++)if(d[i*4+3]>120)area++
  // a loose honeycomb of lights, so letters read evenly instead of clumping
  const g=rand(hash(key)),step=Math.max(1.5,Math.sqrt(area/n/.866));c=[];for(let y=step/2,odd=0;y<200;y+=step*.866,odd^=1)for(let X=odd?step/2:0;X<640;X+=step){const u=X+(g()-.5)*step*.35,v=y+(g()-.5)*step*.35;if(d[(Math.min(199,Math.max(0,v))|0)*2560+(Math.min(639,Math.max(0,u))|0)*4+3]>120)c.push([(u-320)/wide*2,(100-v)/wide*2])}
  if(words.size>200)words.clear();words.set(key,c);return c}
