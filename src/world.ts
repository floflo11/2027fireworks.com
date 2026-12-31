import * as THREE from 'three'
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js'
import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js'
import {Reflector} from 'three/examples/jsm/objects/Reflector.js'
import {EffectComposer} from 'three/examples/jsm/postprocessing/EffectComposer.js'
import {RenderPass} from 'three/examples/jsm/postprocessing/RenderPass.js'
import {UnrealBloomPass} from 'three/examples/jsm/postprocessing/UnrealBloomPass.js'
import {OutputPass} from 'three/examples/jsm/postprocessing/OutputPass.js'
import {Fireworks,HAZE,type Burst} from './fireworks'; import type {Kind,Recipe} from './recipe'
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches
/** Changes whenever a city file does, so a model is never paired with an older picture from the browser's cache. */
declare const CITY_FILES:string;const V=typeof CITY_FILES==='string'?'?v='+CITY_FILES:''
export class World{
  scene=new THREE.Scene();cam=new THREE.PerspectiveCamera(40,1,.1,200);r:THREE.WebGLRenderer;fw:Fireworks;orbit=0;after?:()=>void;lift=1;private q=1;private ema=12;private lastT=0;private settle=0;private want=0
  private comp:EffectComposer;private bloom:UnrealBloomPass;private water:any;private sky:THREE.ShaderMaterial;private city?:THREE.Group
  private lights:{l:THREE.PointLight;at:number;p:number}[]=[];private lastFlash=-9;private li=0;private glow=new THREE.Color(0);small:boolean;/** Height of the controls: the scene sits above them. */dock=170;rec=false
  constructor(public canvas:HTMLCanvasElement){
    this.small=matchMedia('(pointer: coarse)').matches
    const r=this.r=new THREE.WebGLRenderer({canvas,antialias:false,powerPreference:'high-performance'});r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=1.0
    this.fw=new Fireworks(this.small?7000:16000,calm);this.scene.add(this.fw.mesh,this.fw.haze);this.cam.layers.enable(HAZE);this.fw.onBurst=b=>this.burst(b)
    this.scene.add(new THREE.HemisphereLight('#4d66b8','#140d08',.35))
    for(let i=0;i<4;i++){const l=new THREE.PointLight('#fff',0,0,1.6);this.scene.add(l);this.lights.push({l,at:-9,p:0})}
    this.sky=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{g:{value:this.glow}},vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
      fragmentShader:`varying vec3 d;uniform vec3 g;float h(vec3 p){return fract(sin(dot(p,vec3(12.98,78.23,37.72)))*43758.5);}
      void main(){vec3 n=normalize(d);float y=n.y;vec3 c=mix(vec3(.012,.020,.062),vec3(.002,.003,.013),smoothstep(-.02,.55,y));c=mix(c,vec3(.002,.0025,.007),smoothstep(0.,-.35,y));
      vec3 q=n*170.,i=floor(q);float s=step(.9975,h(i))*smoothstep(.5,.05,length(fract(q)-.5))*smoothstep(.02,.3,y);c+=s*vec3(.5,.55,.7)*h(i+3.);
      c+=g*exp(-abs(y-.18)*3.2)*.5;c+=(fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))-.5)*.0016;gl_FragColor=vec4(c,1.);}`})
    this.scene.add(new THREE.Mesh(new THREE.SphereGeometry(90,32,16),this.sky))
    const res=this.small?512:1024
    this.water=new Reflector(new THREE.CircleGeometry(5.15,96),{textureWidth:res,textureHeight:res,clipBias:.002,multisample:0,shader:{name:'water',uniforms:{color:{value:null},tDiffuse:{value:null},textureMatrix:{value:null},t:{value:0},g:{value:this.glow},uL:{value:[0,1,2,3].map(()=>new THREE.Vector4())},uC:{value:[0,1,2,3].map(()=>new THREE.Color(0))}},
      vertexShader:`uniform mat4 textureMatrix;varying vec4 vU;varying vec3 vP;void main(){vU=textureMatrix*vec4(position,1.);vP=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
      fragmentShader:`uniform sampler2D tDiffuse;uniform float t;uniform vec3 g;uniform vec4 uL[4];uniform vec3 uC[4];varying vec4 vU;varying vec3 vP;
      float w(vec2 p){return sin(p.x*9.+t*.9+sin(p.y*7.-t*.6)*1.3)+sin(p.y*21.-t*1.3+sin(p.x*11.)*1.1)*.6+sin((p.x+p.y)*33.+t*1.7)*.35;}
      void main(){vec2 u=vU.xy/vU.w;float a=w(vP.xz),b=w(vP.zx+4.);vec3 c=vec3(0.);float s=0.;
      for(int i=0;i<7;i++){float f=float(i)/6.;float k=1.-f*.75;c+=texture2D(tDiffuse,u+vec2(a*.0016,b*.0035)+vec2(b*.0012,(f-.35)*.028)*(.6+.4*a)).rgb*k;s+=k;}
      c/=s;vec3 k4=vec3(0.);vec2 w0=vP.xz-cameraPosition.xz; // each burst lays a broken path of light on the water
      for(int i=0;i<4;i++){vec2 l=normalize(uL[i].xz-cameraPosition.xz);float x=w0.x*l.y-w0.y*l.x+a*.05;k4+=uC[i]*uL[i].w*exp(-x*x*5.)*(.05+.5*smoothstep(.35,1.6,sin(vP.z*41.+a*2.1-t*1.4)+b*.45));}
      float fr=.42+.58*pow(1.-clamp(normalize(cameraPosition-vP).y,0.,1.),3.);gl_FragColor=vec4(min(c,vec3(6.))*fr*.95+vec3(.001,.002,.006)+g*(.6+3.*smoothstep(.9,1.9,a))+k4,1.);}`}} as any)
    {const mirror=this.water.onBeforeRender;let odd=false;this.water.onBeforeRender=(...a:unknown[])=>{if((odd=!odd)||this.rec)mirror.apply(this.water,a)}} // ripples hide a mirror that refreshes every other frame
    this.water.rotation.x=-Math.PI/2;this.scene.add(this.water)
    this.comp=new EffectComposer(r,new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:this.small?2:4}))
    this.comp.addPass(new RenderPass(this.scene,this.cam));this.comp.addPass(this.bloom=new UnrealBloomPass(new THREE.Vector2(4,4),.34,.5,1));this.comp.addPass(new OutputPass())
    addEventListener('resize',()=>this.size());this.size()}
  private frame=[720,1280];private shots=0;size(){if(this.rec)return this.setSize(this.frame[0],this.frame[1],1);this.setSize(innerWidth,innerHeight,Math.min(devicePixelRatio,this.small?1.6:2,Math.sqrt(3.4e6/(innerWidth*innerHeight)))*this.q)}
  /** Slow device: trade resolution for smoothness. Ignores throttled background tabs. */
  private pace(){const t=performance.now(),d=t-this.lastT;this.lastT=t;if(d>150||this.rec){this.settle=0;return}this.ema+=(d-this.ema)*.05;if(++this.settle>90&&this.ema>25&&this.q>.5){this.q*=.82;this.settle=0;this.ema=16;this.size()}}
  private setSize(w:number,h:number,d:number){this.r.setPixelRatio(d);this.r.setSize(w,h,false);this.comp.setPixelRatio(d);this.comp.setSize(w,h);this.bloom.setSize(w*d*.5,h*d*.5);this.fw.mat.uniforms.uRes.value.set(w*d,h*d);this.fw.mat.uniforms.uMin.value=1.0*d
    this.cam.aspect=w/h;this.cam.fov=w<h?57:40;this.cam.updateProjectionMatrix()}
  async load({id,tray}:{id:string;tray:number}){
    const gl=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
    const [g,lm]=await Promise.all([gl.loadAsync(`/cities/${id}.glb${V}`),new THREE.TextureLoader().loadAsync(`/cities/${id}.webp${V}`)])
    lm.flipY=false;lm.colorSpace=THREE.SRGBColorSpace;lm.channel=0
    const mats:Record<string,THREE.Material>={lit:new THREE.MeshStandardMaterial({vertexColors:true,lightMap:lm,lightMapIntensity:4*Math.PI*.5,roughness:.6}),
      windows:new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.DoubleSide,color:new THREE.Color(1.15,1.15,1.15)}),bulbs:new THREE.MeshBasicMaterial({vertexColors:true,color:new THREE.Color(2.2,2.2,2.2)})}
    g.scene.traverse((o:any)=>{if(o.isMesh)o.material=mats[Object.keys(mats).find(k=>o.name.startsWith(k)||o.parent?.name.startsWith(k))??'lit']})
    if(this.city)this.scene.remove(this.city);this.city=new THREE.Group();this.city.add(g.scene);this.city.scale.setScalar(5.2/tray);this.scene.add(this.city)}
    /** The barrage never lights the scene itself: many flashes a second across a whole screen can cause seizures. */
  private burst(b:Burst){if(b.kind==='bang')return this.onBurst(b);const s=this.lights[this.li++%4];s.l.position.copy(b.pos);s.l.color.copy(b.color);s.at=b.at;const gap=b.at-this.lastFlash;s.p=b.size*(b.kind==='willow'?24:30)*(gap<.36?.4:1);if(gap>=.36)this.lastFlash=b.at;this.onBurst(b)}
  onBurst:(b:Burst)=>void=()=>{}
  turn(d:number){this.want=Math.max(-.6,Math.min(.6,this.want+d))}
  project(p:THREE.Vector3){const v=p.clone().project(this.cam);return{x:(v.x+1)/2*innerWidth,y:(1-v.y)/2*innerHeight}}
  /** Screen point -> place in the sky */
  aim(x:number,y:number){const v=new THREE.Vector3(x/innerWidth*2-1,1-y/innerHeight*2,.5).unproject(this.cam).sub(this.cam.position),t=-this.cam.position.z/v.z,p=this.cam.position.clone().addScaledVector(v,t)
    return{x:Math.round(Math.max(-100,Math.min(100,p.x/.036))),h:Math.round(Math.max(0,Math.min(100,(p.y-1.7)/.036)))}}
  /** A still of this city with one firework at full bloom. Uses a moment long before the page opened, when the sky was empty. */
  snap(r:Recipe,w:number,h:number){const T=-1000-60*this.shots++,was=[this.orbit,this.want,this.lift],heard=this.onBurst,after=this.after,flash=this.lastFlash,[c,x]=(()=>{const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')!] as const})()
    this.rec=true;this.frame=[w,h];this.lastFlash=-1e9;this.onBurst=()=>{};this.after=undefined
    try{this.size();this.orbit=this.want=calm?0:-Math.sin(T*.07)*.11;this.render(T-5);const side=(k:Kind,a:number,x:number,h:number,s:number):Recipe=>({k,a,b:7,x,h,z:55,s})
      for(const [q,d] of [...(['draw','word','heart'].includes(r.k)?[0,1,2]:[0]).map(i=>[{...r,z:r.k==='draw'?122:r.z,s:r.s+i*97},0] as [Recipe,number]),[side('peony',r.b,-78,26,11),-.1],[side('willow',r.a,80,30,12),-.2]] as [Recipe,number][])this.fw.fire(q,T+d,T+d-1.6,true)
      const bloom=r.k==='draw'||r.k==='word'||r.k==='heart'?.95:.8;for(let k=0;k<=26;k++)this.render(T-.1+(bloom+.1)*k/26);x.drawImage(this.r.domElement,0,0,w,h)}
    finally{this.rec=false;this.frame=[720,1280];this.onBurst=heard;this.after=after;this.lastFlash=flash;[this.orbit,this.want,this.lift]=was;this.size()}return c}
  render(now:number){this.pace();this.orbit+=(this.want-this.orbit)*.06
    const tall=this.cam.aspect<1,a=this.orbit+(calm?0:Math.sin(now*.07)*.11),d=tall?13.5:13.2;this.cam.position.set(Math.sin(a)*d,tall?2.5:2.25,Math.cos(a)*d);this.cam.lookAt(tall?.15:0,tall?2.45:2.5,0)
    this.glow.setRGB(0,0,0);for(const s of this.lights){const t=now-s.at,f=t<0?0:(.8*Math.exp(-t*1.5)+.5*Math.exp(-t*8))*(1-Math.exp(-t*30))*Math.min(1,s.p/20);s.l.intensity=s.p*f*(calm?.5:1);this.glow.r+=s.l.color.r*f*.016;this.glow.g+=s.l.color.g*f*.016;this.glow.b+=s.l.color.b*f*.016}
    const top=Math.max(this.glow.r,this.glow.g,this.glow.b),keep=top>.018?.018/top:1;this.glow.multiplyScalar(keep);if(keep<1)for(const s of this.lights)s.l.intensity*=.35+.65*keep
    for(const [m,k] of [[this.fw.hazeMat,.07],[this.water.material,.05]] as [THREE.ShaderMaterial,number][])this.lights.forEach(({l},i)=>{m.uniforms.uL.value[i].set(l.position.x,l.position.y,l.position.z,l.intensity*k);m.uniforms.uC.value[i].copy(l.color)})
    const wantLift=this.rec||document.body.classList.contains('quiet')?0:1;this.lift+=((this.rec?0:wantLift)-this.lift)*(this.rec?1:.03)
    const W=this.rec?this.frame[0]:innerWidth,H=this.rec?this.frame[1]:innerHeight,px=this.lift*Math.max(0,Math.min(H*.3,tall?this.dock+84-H*.2:this.dock+48-H*.04));this.cam.setViewOffset(W,H,0,px,W,H)
    this.water.material.uniforms.t.value=now%1000;this.fw.update(now);this.comp.render();this.after?.()}}
