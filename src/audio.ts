// Plays what synth.ts makes: distance, echo, crowding, and a ceiling nothing can break through.
import {RISE,type Kind} from './recipe'
import {make,echo,type Clip} from './synth'
interface Play{at?:number;gain?:number;rate?:number;pan?:number;cut?:number;send?:number;long?:boolean;keep?:boolean}
interface Voice{src:AudioBufferSourceNode;level:GainNode;born:number;long:boolean;keep:boolean}
const clamp=(x:number,a:number,b:number)=>Math.max(a,Math.min(b,x)), vary=(by:number)=>1+(Math.random()*2-1)*by, pick=<T,>(a:T[])=>a[Math.random()*a.length|0]
// How loud each kind sits once its peak is level with the others
const LEVEL:Record<Kind,number>={peony:.86,willow:.66,palm:.6,ring:.84,crackle:.76,heart:.44,draw:.68,word:.42}
const TAKES:Partial<Record<string,number>>={peony:3,draw:3,word:2,willow:2,palm:2,ring:2,crackle:2,heart:2,lift:2,whistle:3,whoosh:2,cheer:2}
const ORDER=['lift','peony','whistle','draw','~draw','word','~word','water','whoosh','tick','bell','cheer','ring','willow','palm','crackle','heart','~heart']

export class Sound{
  ctx?:AudioContext;out?:GainNode;tap?:MediaStreamAudioDestinationNode;on=true
  readonly voices=new Set<Voice>()
  /** Turned down while the orchestra plays, so the booms sit under it. */
  under=1;private loud=.62;private small=typeof matchMedia==='function'&&matchMedia('(pointer: coarse)').matches;private cap=this.small?14:26
  private bank=new Map<string,AudioBuffer>();private wet?:ConvolverNode;private night:AudioBufferSourceNode[]=[]
  private heard:number[]=[];private lifts:number[]=[];private sec=99;private woke=-1e9

  /** Browsers only allow sound after a tap or key press, so call this from one. */
  wake(){this.woke=performance.now();if(this.ctx){if(!document.hidden)this.ctx.resume().catch(()=>{});return}
    const c=new AudioContext();this.build(c,false);c.resume().catch(()=>{})
    document.addEventListener('visibilitychange',()=>{if(document.hidden){for(const v of this.voices)this.cut(v);c.suspend().catch(()=>{})}else c.resume().catch(()=>{})})
    // The worker makes everything in the order it is likely to be needed. Anything wanted sooner is made on the spot.
    const jobs=ORDER.flatMap(k=>Array.from({length:TAKES[k]??1},(_,i)=>[k,i] as const)),room=[c.sampleRate,this.small?1.7:2.8] as [number,number],alone=()=>{this.wet!.buffer??=this.load(echo(...room));this.ambience()}
    try{const w=new Worker(new URL('./synth.worker.ts',import.meta.url),{type:'module'});w.onerror=alone
      w.onmessage=({data:{k,i,clip}})=>{if(k==='echo')this.wet!.buffer=this.load(clip);else if(!this.bank.has(k+i))this.bank.set(k+i,this.load(clip));if(k==='water')this.ambience()};w.postMessage({echo:room,jobs})}catch{alone()}}
  /** Wires the shared chain. Kept apart from wake() so an OfflineAudioContext can render the same sound for tests. */
  build(c:BaseAudioContext,room=true){this.ctx=c as AudioContext
    const out=this.out=c.createGain(),wet=this.wet=c.createConvolver(),ret=c.createBiquadFilter(),lim=c.createDynamicsCompressor(),trim=c.createGain(),top=c.createWaveShaper()
    out.gain.value=this.on?this.loud:0;if(room)wet.buffer=this.load(echo(c.sampleRate,this.small?1.7:2.8));ret.type='highpass';ret.frequency.value=150;ret.Q.value=.5 // echo without the mud
    lim.threshold.value=-9;lim.knee.value=8;lim.ratio.value=12;lim.attack.value=.004;lim.release.value=.22
    // straight up to .6, then bends and never passes .95
    const n=4097,curve=new Float32Array(n);for(let i=0;i<n;i++){const y=(i/(n-1)*2-1)*2,a=Math.abs(y);curve[i]=Math.sign(y)*(a<.6?a:.6+.35*Math.tanh((a-.6)/.35))}
    trim.gain.value=.5*1.4;top.curve=curve
    wet.connect(ret);ret.connect(out);out.connect(lim);lim.connect(trim);trim.connect(top);top.connect(c.destination)
    if('createMediaStreamDestination' in c){this.tap=(c as AudioContext).createMediaStreamDestination();top.connect(this.tap)}}
  set(v:boolean){this.on=v;if(this.out)this.out.gain.value=v?this.loud:0}

  private load(k:Clip){const b=this.ctx!.createBuffer(k.ch.length,k.ch[0].length,k.rate);k.ch.forEach((d,i)=>b.getChannelData(i).set(d));return b}
  private get(k:string,i=Math.random()*(TAKES[k]??1)|0){const id=k+i;let b=this.bank.get(id);if(!b)this.bank.set(id,b=this.load(make(k,i)));return b}
  private get live(){return !!this.ctx&&this.on&&(this.ctx.state==='running'||!this.tap||performance.now()-this.woke<800)} // just woken counts, so the first launch is heard; an offline test render has no tap
  private cut(v:Voice){const t=this.ctx!.currentTime;this.voices.delete(v);v.level.gain.cancelScheduledValues(t);v.level.gain.setTargetAtTime(0,t,.025);v.src.stop(t+.15)}
  private play(k:string,{at=0,gain=1,rate=1,pan=0,cut=18000,send=.3,long=false,keep=false}:Play={}){
    const c=this.ctx!,t=c.currentTime+at
    // full: the oldest gives way, but never the midnight bell or crowd
    let old:Voice|undefined,n=0;for(const v of this.voices)if(!v.keep){n++;if(!old||v.born<old.born)old=v}if(n>=this.cap&&!keep)this.cut(old!)
    const src=c.createBufferSource(),f=c.createBiquadFilter(),level=c.createGain(),p=c.createStereoPanner(),s=c.createGain(),v={src,level,born:t,long,keep}
    src.buffer=this.get(k);src.playbackRate.value=rate;f.type='lowpass';f.frequency.value=Math.min(cut,c.sampleRate*.45);f.Q.value=.3;level.gain.value=gain;p.pan.value=clamp(pan,-.85,.85);s.gain.value=send
    src.connect(f);f.connect(level);level.connect(p);p.connect(this.out!);p.connect(s);s.connect(this.wet!)
    this.voices.add(v);src.onended=()=>{this.voices.delete(v);for(const n of [src,f,level,p,s])n.disconnect()};src.start(t)}

  /** Two copies of one loop at different speeds, so the water never seems to repeat. */
  private ambience(){const c=this.ctx!;if(this.night.length)return
    const g=c.createGain();g.gain.setValueAtTime(0,c.currentTime);g.gain.linearRampToValueAtTime(.05,c.currentTime+4);g.connect(this.out!)
    this.night=[1,.81].map((r,i)=>{const s=c.createBufferSource();s.buffer=this.get('water',0);s.loop=true;s.playbackRate.value=r;s.connect(g);s.start(c.currentTime,i*4.7);return s})}

  /** A shell leaving the ground. wait = seconds until it opens. */
  launch(x:number,wait=RISE/1000){if(!this.live||wait<.35)return
    const c=this.ctx!,t=c.currentTime,at=Math.max(0,wait-RISE/1000);this.lifts=this.lifts.filter(l=>t-l<1);const busy=this.lifts.length
    if(busy>=5||t-(this.lifts.at(-1)??-1)<.07+busy*.04)return;this.lifts.push(t)
    const hush=this.sec<=12&&this.sec>0?.35:1,pan=x*.82/4,g=hush/(1+busy*.35)
    this.play('lift',{at,gain:.3*g*vary(.15),rate:vary(.12),pan,cut:2600,send:.3})
    if(busy<3&&hush===1){const sing=Math.random()<.6;this.play(sing?'whistle':'whoosh',{at:at+.04,gain:(sing?.06:.12)*g*vary(.25),rate:clamp(1.24/Math.max(.6,wait-at),1,1.6)*vary(.04),pan:x/4,cut:5200,send:.35})}}

  /** A shell opening at x, y, z in the scene. Far and small ones arrive later, softer and duller. */
  boom(x:number,size:number,kind:string,y=3.5,z=-.7){if(!this.live)return
    const c=this.ctx!,t=c.currentTime;this.heard=this.heard.filter(h=>t-h<1);const busy=this.heard.length,bang=kind==='bang'
    if(busy>=(bang?17:10)||t-(this.heard.at(-1)??-1)<(bang?.05:.045+busy*.0095))return; // the gap widens with the crowd, so a full sky rolls instead of pulsing
    this.heard.push(t)
    let k=(bang?'peony':kind) as Kind,longs=0;for(const v of this.voices)if(v.long)longs++
    if(longs>=3&&(k==='willow'||k==='crackle'))k='peony' // more than three sizzles at once is just noise
    const near=clamp((15.2-Math.hypot(x,y-2.25,12.6-z))/3,0,1),big=clamp((size-.65)/1.05,0,1),close=clamp(near*.6+big*.55,0,1)
    const pan=x/4,at=.06+.34*(1-close),gain=this.under*LEVEL[k]*(.28+.72*close)*vary(.1)/(1+busy*.13),cut=1000*Math.pow(15,close),send=.6-.3*close,rate=(1.1-.2*big+(bang?.25:0))*vary(bang?.12:.05)
    this.play(k,{at,gain,rate,pan,cut,send,long:k==='willow'||k==='crackle'})
    if((k==='heart'||k==='draw'||k==='word')&&busy<5)this.play('~'+k,{at:at+.03,gain:gain*(k==='draw'?.2:.3),rate:this.sec<=11&&this.sec>0?1:pick(k==='heart'?[.75,1,1,1.5]:[.75,1,1,1.125,1.25]),pan,cut:5000,send:.45})}

  /** Call every frame with the milliseconds left until the show (negative once it has begun). */
  count(ms:number){const n=Math.ceil(ms/1000),was=this.sec;if(n===was)return;this.sec=n;if(!this.live||was-n>2)return
    if(n>0&&n<=10&&was>n)this.play('tick',{gain:n<4?.34:.2+.01*(10-n),rate:n<4?1.5:1,cut:9000,send:.3})
    else if(n<=0&&was>0)this.midnight()}
  /** The bell, a rising peal, and everyone in the city at once. */
  midnight(){if(!this.live)return
    for(const [at,rate,gain,pan] of [[0,.5,.36,0],[0,1,.34,0],[.36,1.25,.2,-.4],[.72,1.5,.2,.4],[1.08,2,.2,-.15],[2.6,.5,.26,0],[2.6,1,.2,.3],[2.96,1.5,.14,-.3]])this.play('bell',{at,rate,gain,pan,send:.35,keep:true})
    for(const [at,rate,gain,pan] of [[.35,1,.3,-.4],[.6,.93,.3,.4],[3.4,1.06,.24,.2],[4.8,.9,.2,-.25]])this.play('cheer',{at,rate,gain,pan,cut:6500,send:.4,keep:true})}
}
