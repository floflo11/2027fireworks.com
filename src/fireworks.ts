// Recipe -> GPU ribbons. Every spark's path is solved in the vertex shader, so the CPU only writes it once.
import * as THREE from 'three'
import {COLORS,RISE,rand,type Recipe} from './recipe'
const SEG=7, STRIDE=20
const vert=`
attribute vec2 rib; attribute vec4 a0,a1,a2,a3,a4; uniform float uT; uniform vec2 uRes; uniform float uMin; varying vec4 vC; varying float vS;
vec3 path(float t){float k=a1.w,e=1.-exp(-k*t);return a0.xyz+a1.xyz*e/k-vec3(0,a4.x,0)*(t/k-e/(k*k));}
void main(){float t=uT-a0.w,life=a2.w;
 if(t<0.||t>life){gl_Position=vec4(2,2,2,1);return;}
 float tail=a4.y*min(1.,t*1.6),lag=rib.x*tail,tt=max(0.,t-lag);
 vec4 p=projectionMatrix*viewMatrix*vec4(path(tt),1.),q=projectionMatrix*viewMatrix*vec4(path(tt+.02),1.);
 vec2 d=(q.xy/q.w-p.xy/p.w)*uRes;float l=length(d);d=l>1e-4?d/l:vec2(0,1);
 float hot=1.-rib.x,w=max(uMin,a3.w*uRes.y*.5*projectionMatrix[1][1]/p.w)*(.25+.75*hot);
 vec2 n=vec2(-d.y,d.x);p.xy+=(n*rib.y*w+d*(rib.x<.01?w:0.))/uRes*2.*p.w;gl_Position=p;
 float u=t/life,f=smoothstep(1.,.45,u);
 float fl=a4.z>0.?mix(1.,step(.45,fract(sin(floor(uT*22.)*12.9+a4.w*78.2)*43758.5)),a4.z*smoothstep(.3,.6,u)):1.;
 vec3 c=mix(a2.xyz,a3.xyz,smoothstep(.35,.75,u));c=mix(vec3(1.,.9,.75)*1.3,c,smoothstep(0.,.1,t));
 vC=vec4(c*smoothstep(-.02,.22,t)*(.95+1.5*hot*exp(-t*3.)),f*fl*hot*hot);vS=rib.y;}`
const frag=`varying vec4 vC;varying float vS;void main(){float a=1.-abs(vS);gl_FragColor=vec4(vC.rgb*vC.a*(a*a*3.6),1.);}`
export interface Burst{pos:THREE.Vector3;color:THREE.Color;size:number;at:number;kind:string}
export class Fireworks{
  mesh:THREE.Mesh;mat:THREE.ShaderMaterial;onBurst:(b:Burst)=>void=()=>{}
  private buf:THREE.InstancedInterleavedBuffer;private arr:Float32Array;private i=0;private lo=1e9;private hi=-1;private pending:Burst[]=[]
  private room:number;private roomAt=0
  constructor(private cap:number){this.room=cap*.3
    const g=new THREE.InstancedBufferGeometry(),rib:number[]=[],ix:number[]=[]
    for(let s=0;s<=SEG;s++)rib.push(s/SEG,-1,s/SEG,0,s/SEG,1)
    for(let s=0;s<SEG;s++)for(const c of [0,1]){const a=s*3+c;ix.push(a,a+1,a+3,a+1,a+4,a+3)}
    g.setAttribute('rib',new THREE.Float32BufferAttribute(rib,2));g.setIndex(ix)
    this.arr=new Float32Array(cap*STRIDE).fill(0);for(let i=0;i<cap;i++)this.arr[i*STRIDE+3]=-1e6
    this.buf=new THREE.InstancedInterleavedBuffer(this.arr,STRIDE);this.buf.setUsage(THREE.DynamicDrawUsage)
    for(let a=0;a<5;a++)g.setAttribute('a'+a,new THREE.InterleavedBufferAttribute(this.buf,4,a*4))
    g.instanceCount=cap
    this.mat=new THREE.ShaderMaterial({vertexShader:vert,fragmentShader:frag,uniforms:{uT:{value:0},uRes:{value:new THREE.Vector2(1,1)},uMin:{value:.9}},blending:THREE.AdditiveBlending,depthWrite:false,transparent:true,side:THREE.DoubleSide})
    this.mesh=new THREE.Mesh(g,this.mat);this.mesh.frustumCulled=false}
  private put(o:THREE.Vector3,t:number,vx:number,vy:number,vz:number,k:number,c:THREE.Color,life:number,c2:THREE.Color,w:number,g:number,tail:number,fl:number,r:number){
    const i=this.i++%this.cap,j=i*STRIDE,A=this.arr
    A[j]=o.x;A[j+1]=o.y;A[j+2]=o.z;A[j+3]=t;A[j+4]=vx;A[j+5]=vy;A[j+6]=vz;A[j+7]=k;A[j+8]=c.r;A[j+9]=c.g;A[j+10]=c.b;A[j+11]=life
    A[j+12]=c2.r;A[j+13]=c2.g;A[j+14]=c2.b;A[j+15]=w;A[j+16]=g;A[j+17]=tail;A[j+18]=fl;A[j+19]=r;this.lo=Math.min(this.lo,i);this.hi=Math.max(this.hi,i)}
  static place(r:Recipe){const g=rand(r.s+7);return new THREE.Vector3(r.x*.036,1.7+r.h*.036,r.k==='word'||r.k==='draw'?.2:-1.6+g()*1.9)}
  /** Sparks are recycled, so a crowd must share them or fireworks vanish before they open.
   *  Yours and the show's always get a full burst; strangers' thin out, then sit out, as the sky fills. */
  private share(want:number,first:boolean,now:number){
    this.room=Math.min(this.cap*.3,this.room+Math.max(0,now-this.roomAt)*this.cap/8);this.roomAt=now
    const n=first?want:Math.min(want,this.room*.3);if(!first&&n<Math.min(want,this.cap>9000?110:60))return 0
    this.room=Math.max(-this.cap*.25,this.room-n-5);return n/want}
  /** at = seconds on the sky clock when the shell opens. Returns false if the sky was too full to show it. */
  fire(r:Recipe,at:number,now:number,first=true){
    const g=rand(r.s+1),p=Fireworks.place(r),A=new THREE.Color(COLORS[r.a].hex),B=new THREE.Color(COLORS[r.b].hex),R=.65+r.z*.0105,big=this.cap>9000?1:.5,want={peony:440,willow:210,palm:80,ring:220,crackle:320,heart:300,draw:300,word:Math.min(1100,190*[...(r.w??'')].length+60)}[r.k]*big,part=this.share(want,first||r.k==='word'&&this.room>want,now)
    if(!part)return false
    const q=big*part
    const rise=RISE/1000,gold=new THREE.Color('#ffb45a'),from=new THREE.Vector3(p.x*.82,.03,p.z+.5)
    if(at-now>.05){const k=1.5,e=(1-Math.exp(-k*rise))/k;for(let i=0;i<5;i++){const j=()=>(g()-.5)*.05
      this.put(from,at-rise+i*.02,(p.x-from.x)/e+j(),(p.y-from.y)/e*(1-i*.02),(p.z-from.z)/e+j(),k,gold,rise+.05,gold,i?.004:.011,0,.35,1,g())}}
    const dir=()=>{const z=g()*2-1,a=g()*6.2832,s=Math.sqrt(1-z*z);return [s*Math.cos(a),z,s*Math.sin(a)]}
    const ball=(n:number,rad:number,k:number,life:number,c:THREE.Color,c2:THREE.Color,w:number,gr:number,tail:number,fl:number,sp=.08)=>{for(let i=0;i<n*q;i++){const d=dir(),m=rad*k*(1-sp+g()*sp*2);this.put(p,at,d[0]*m,d[1]*m,d[2]*m,k,c,life*(.8+g()*.35),c2,w,gr,tail,fl,g())}}
    const flat=(pts:number[][],scale:number,life:number,n=2,w=.014)=>{const k=3.2,jit=n>1?.025:.006;for(const [x,y] of pts)for(let c=0;c<n;c++){const j=()=>(g()-.5)*jit;this.put(p,at,(x*scale+j())*k,(y*scale+j())*k,j()*k*2,k,A,life*(.85+g()*.3),B,w,.03,n>1?.2:.09,.5,g())}}
    if(r.k==='peony'){ball(330,R,2.1,2.7,A,B,.016,.22,.42,.25);ball(110,R*.5,2.1,2.2,B,A,.014,.2,.3,0)}
    else if(r.k==='willow')ball(210,R*1.05,1.5,4.6,A,gold,.012,.42,1.25,.7,.16)
    else if(r.k==='palm'){for(let i=0;i<16;i++){const a=i/16*6.2832+g()*.2,u=.35+g()*.75;for(let c=0;c<5*q;c++){const m=R*1.9*(1-c*.06);this.put(p,at,Math.cos(a)*m,u*m,Math.sin(a)*m,1.7,A,3.3,B,.017-c*.002,.5,.95,.3,g())}}}
    else if(r.k==='ring'){const t1=g()*1.2-.6,t2=g()*1.2-.6;for(let i=0;i<130*q;i++){const a=i/(130*q)*6.2832,v=new THREE.Vector3(Math.cos(a),Math.sin(a),0).applyEuler(new THREE.Euler(t1+.9,t2,0)).multiplyScalar(R*1.15*2.3);this.put(p,at,v.x,v.y,v.z,2.3,A,2.4,A,.013,.16,.3,.1,g())}ball(90,R*.5,2.3,2.2,B,B,.011,.18,.3,.2)}
    else if(r.k==='crackle'){ball(150,R*.9,2.4,2.2,A,B,.01,.2,.35,0);for(let i=0;i<170*q;i++){const d=dir(),m=R*(.35+g()*.6);const o=new THREE.Vector3(p.x+d[0]*m,p.y+d[1]*m-.1,p.z+d[2]*m),e=dir();this.put(o,at+.9+g()*1.1,e[0]*.5,e[1]*.5,e[2]*.5,4,new THREE.Color('#fff0c8'),.35,gold,.012,.2,.12,1,g())}}
    else if(r.k==='heart'){const pts=[];for(let i=0;i<150*q;i++){const a=i/(150*q)*6.2832;pts.push([Math.sin(a)**3,(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))/16])}flat(pts,R*.95,3)}
    else if(r.k==='draw')flat(resample(r.p!,150*q|0),R*1.15,3.3)
    else if(r.k==='word'){const w=wordPoints(r.w!,Math.min(1100,190*[...r.w!].length+60)*(big<1?.8:1)*part|0,r.s);flat(w,(.9+r.z*.008)*(.5+.16*Math.min(7,[...r.w!].length)),3.4,1,.0125)}
    this.pending.push({pos:p,color:A.clone().lerp(new THREE.Color('#fff'),.12),size:R,at,kind:r.k});return true}
  update(now:number){this.mat.uniforms.uT.value=now
    if(this.hi>=0){this.buf.clearUpdateRanges();this.buf.addUpdateRange(this.lo*STRIDE,(this.hi-this.lo+1)*STRIDE);this.buf.needsUpdate=true;this.lo=1e9;this.hi=-1}
    this.pending=this.pending.filter(b=>b.at>now||(now-b.at<.5&&this.onBurst(b),false))}}
export function resample(st:number[][],n:number){const segs:number[][]=[];let L=0
  for(const s of st)for(let i=0;i+3<s.length;i+=2){const l=Math.hypot(s[i+2]-s[i],s[i+3]-s[i+1]);if(l){segs.push([s[i],s[i+1],s[i+2],s[i+3],l]);L+=l}}
  const o:number[][]=[];let acc=0,j=0;for(let i=0;i<n&&segs.length;i++){const d=(i+.5)/n*L;while(j<segs.length-1&&acc+segs[j][4]<d)acc+=segs[j++][4];const s=segs[j],f=(d-acc)/s[4];o.push([(s[0]+(s[2]-s[0])*f)/100,(s[1]+(s[3]-s[1])*f)/100])}return o}
const words=new Map<string,number[][]>()
function wordPoints(w:string,n:number,seed:number){const key=w+n;let c=words.get(key);if(c)return c
  const cv=document.createElement('canvas');cv.width=640;cv.height=200;const x=cv.getContext('2d',{willReadFrequently:true})!
  x.textAlign='center';x.textBaseline='middle';let s=150;x.font=`${s}px Federo, system-ui, sans-serif`;const m=x.measureText(w).width;if(m>610){s*=610/m;x.font=`${s}px Federo, system-ui, sans-serif`}
  x.fillStyle='#fff';x.fillText(w,320,104)
  const wide=Math.min(610,x.measureText(w).width),d=x.getImageData(0,0,640,200).data,edge:number[]=[]
  for(let i=0;i<128000;i++)if(d[i*4+3]>120)edge.push(i)
  const g=rand(seed+3);c=[];for(let i=0;i<n&&edge.length;i++){const e=edge[(i+g())/n*edge.length|0];c.push([(e%640-320)/wide*2,(100-(e/640|0))/wide*2])}
  if(words.size>200)words.clear();words.set(key,c);return c}
