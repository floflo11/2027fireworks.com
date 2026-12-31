// Every sound is worked out here as plain numbers, once, from a seed. No recordings, no audio nodes.
// audio.ts plays the results, so a burst costs one buffer instead of dozens of live oscillators.
import {rand,type Kind} from './recipe'
export interface Clip{rate:number;ch:Float32Array[]}
const TAU=Math.PI*2, SR=32000, LOW=24000
const {sin,exp,pow,min,max,abs,tanh,PI}=Math

/** State variable filter. Call set() to move the cutoff, then run() per sample and read lo, bp or hi. */
class Filter{lo=0;bp=0;hi=0;private a=0;private b=0;private g=0;private d=0
  constructor(private rate:number,f:number,private k=1.2){this.set(f)}
  set(f:number){const g=this.g=Math.tan(PI*min(.46,f/this.rate));this.d=1/(1+g*(g+this.k))}
  run(x:number){const v=(this.a+this.g*(x-this.b))*this.d,w=this.b+this.g*v;this.a=2*v-this.a;this.b=2*w-this.b;this.lo=w;this.bp=v*this.k;this.hi=x-this.k*v-w}}
const blank=(sec:number,rate=SR)=>new Float32Array(sec*rate|0)
/** Adds f(seconds since at) to the buffer. */
function add(o:Float32Array,rate:number,at:number,len:number,f:(t:number,i:number)=>number){const s=max(0,at*rate|0),n=min(o.length-s,len*rate|0);for(let i=0;i<n;i++)o[s+i]+=f(i/rate,i)}
function finish(ch:Float32Array[],rate:number,peak=.9,fade=.08):Clip{
  let m=1e-9;for(const o of ch){let x=0,y=0;for(let i=0;i<o.length;i++){y=o[i]-x+.9965*y;x=o[i];o[i]=y;m=max(m,abs(y))}} // drops any DC offset
  const n=fade*rate|0;for(const o of ch)for(let i=0;i<o.length;i++)o[i]*=peak/m*min(1,(o.length-1-i)/n);return{rate,ch}}

// ---- shells ----
interface Shell{len:number;crack:number;hz:number;ct:number;f0:number;f1:number;tau:number;gap:number;two:number;body:number;bhz:number;bt:number;rumble:number;drive:number}
const SHELL:Record<Kind,Shell>={ // crack = the sharp edge, f0>f1 = the falling thump, gap/two = the second thump, body = the mid roar small speakers can play
  peony:  {len:2.4,crack:.8, hz:2300,ct:.016,f0:135,f1:50,tau:.17,gap:.085,two:.75,body:.75,bhz:900, bt:.17,rumble:.3, drive:1.6},
  willow: {len:4.7,crack:.4, hz:1700,ct:.014,f0:110,f1:42,tau:.16,gap:.1,  two:.6, body:.5, bhz:650, bt:.17,rumble:.22,drive:1.3},
  palm:   {len:3,  crack:.28,hz:900, ct:.022,f0:92, f1:36,tau:.34,gap:.125,two:.95,body:.8, bhz:420, bt:.32,rumble:.55,drive:2.6},
  ring:   {len:1.5,crack:1.7,hz:4200,ct:.012,f0:210,f1:80,tau:.07,gap:.034,two:.6, body:.5, bhz:2000,bt:.06,rumble:.1, drive:1.2},
  crackle:{len:2.9,crack:.6, hz:2600,ct:.012,f0:140,f1:50,tau:.12,gap:.075,two:.6, body:.55,bhz:1000,bt:.12,rumble:.2, drive:1.4},
  heart:  {len:2.2,crack:.14,hz:1200,ct:.02, f0:104,f1:52,tau:.17,gap:.21, two:.8, body:.42,bhz:480, bt:.18,rumble:.2, drive:1.2},
  draw:   {len:2,  crack:.26,hz:1700,ct:.016,f0:125,f1:58,tau:.15,gap:.09, two:.55,body:.5, bhz:680, bt:.16,rumble:.2, drive:1.2},
  word:   {len:2.2,crack:.18,hz:1100,ct:.02, f0:112,f1:48,tau:.22,gap:.11, two:.7, body:.5, bhz:540, bt:.22,rumble:.26,drive:1.3}}
export function shell(kind:Kind,seed:number):Clip{
  const g=rand(seed*7919+kind.length*31+kind.charCodeAt(0)),s=SHELL[kind],o=blank(s.len),n=()=>g()*2-1,v=(x:number,by=.12)=>x*(1+n()*by)
  const thump=(at:number,lv:number,drop:number)=>{let p=0;const f0=v(s.f0)*drop,f1=v(s.f1)*drop,tau=v(s.tau)*(drop<1?1.35:1);add(o,SR,at,tau*7,t=>{p+=TAU*(f1+(f0-f1)*exp(-t/.055))/SR;return tanh(sin(p)*s.drive*1.4)*lv*min(1,t/.0025)*exp(-t/tau)})}
  const roar=(at:number,lv:number,hz:number,tau:number)=>{const f=new Filter(SR,hz,1.3);add(o,SR,at,tau*7,(t,i)=>{if(!(i&31))f.set(240+hz*1.5*exp(-t/tau));f.run(n());return f.lo*lv*1.7*min(1,t/.003)*exp(-t/tau)})}
  const snap=(at:number,lv:number)=>{const f=new Filter(SR,v(s.hz),.9),tau=v(s.ct);add(o,SR,at,.16,t=>{f.run(n());return(f.bp*1.5+f.hi*.55)*lv*min(1,t/.0004)*(exp(-t/tau)+.12*exp(-t/.05))})}
  const gap=v(s.gap,.18)
  snap(0,s.crack*1.35);thump(.002,.36,1);roar(.003,s.body*1.5,v(s.bhz),v(s.bt))
  snap(gap,s.crack*.45);thump(gap,.36*s.two,.78);roar(gap,s.body*s.two,v(s.bhz)*.7,v(s.bt)*1.3)
  {const f=new Filter(SR,170,1.3),a=g()*9,w=v(1.9,.3);add(o,SR,.05,s.len-.05,(t,i)=>{if(!(i&63))f.set(170+260*exp(-t/.5));f.run(n());return f.lo*s.rumble*3.2*min(1,t/.12)*exp(-t/(.24*min(3,s.len)))*(.65+.35*sin(a+t*TAU*w))})}
  if(kind==='willow'){const f=new Filter(SR,5200,.9),h=new Filter(SR,2600,1.2);let e=0 // long falling embers: airy hiss with grains in it
    add(o,SR,.22,4.4,(t,i)=>{if(!(i&63))f.set(6400-3000*t/4.4);if(g()<.008)e+=g()*.7;e*=.9975;const x=n();f.run(x);h.run(x);return(f.bp*(.16+.5*e)+h.bp*.045)*min(1,t/.35)*pow(1-t/4.4,1.5)*.42})}
  if(kind==='crackle')for(let i=0;i<120;i++){const u=g(),at=.8+(u+g())*.62,f=new Filter(SR,1900+g()*4600,.45),lv=.1+.6*pow(g(),2.4),tau=.0012+g()*.0035;add(o,SR,at,.035,t=>{f.run(n());return f.bp*2.3*lv*exp(-t/tau)})}
  return finish([o],SR)}

/** The warm part of hearts, drawings and words: a few soft partials, tuned so any two can overlap. */
export function tone(kind:string):Clip{
  const o=blank(kind==='draw'?1.9:2.4,LOW),R=LOW
  const note=(at:number,f:number,lv:number,rise:number,tau:number)=>add(o,R,at,3,t=>lv*(1-exp(-t/rise))*exp(-t/tau)*(sin(TAU*f*t)+.5*sin(TAU*f*1.0035*t+1)+.18*sin(TAU*f*2*t)*exp(-t/.25)))
  if(kind==='heart'){note(0,293.66,1,.03,.55);note(.02,440,.7,.04,.6);note(.21,587.33,.6,.05,.6);note(.21,739.99,.35,.05,.5)}
  else if(kind==='draw')[587.33,880,1174.66,1318.5,1760].forEach((f,i)=>note(i*.085,f,.8-i*.11,.008,.38-i*.03))
  else{note(0,146.83,1,.02,.6);note(0,220,.8,.03,.65);note(.03,293.66,.8,.04,.7);note(.06,440,.4,.05,.6)}
  return finish([o],R)}

// ---- lift-off ----
export function lift(seed:number):Clip{const g=rand(seed+50),o=blank(.6),f=new Filter(SR,700,1.1),h=100+g()*30;let p=0
  add(o,SR,0,.6,(t,i)=>{p+=TAU*(46+h*exp(-t/.035))/SR;if(!(i&31))f.set(160+900*exp(-t/.05));f.run(g()*2-1);return tanh(sin(p)*1.8)*.7*min(1,t/.002)*exp(-t/.085)+f.lo*1.2*min(1,t/.002)*exp(-t/.07)});return finish([o],SR)}
/** Fits the 1.3 s climb, and fades before the shell opens. */
export function whistle(seed:number):Clip{const g=rand(seed+90),o=blank(1.28),a=620+g()*220,b=a*(2.3+g()*.7),vib=6+g()*4,f=new Filter(SR,a,.25);let p=0
  add(o,SR,0,1.28,(t,i)=>{const u=t/1.28,hz=a+(b-a)*pow(u,.7),w=hz*(1+.012*sin(TAU*vib*t));p+=TAU*w/SR;if(!(i&31))f.set(hz);f.run(g()*2-1);return(sin(p)*.5+.07*sin(p*2)+f.bp*1.1)*pow(sin(PI*pow(u,.6)),1.4)});return finish([o],SR,.9,.03)}
export function whoosh(seed:number):Clip{const g=rand(seed+130),o=blank(1.28),f=new Filter(SR,500,.7),a=350+g()*150,b=1500+g()*700
  add(o,SR,0,1.28,(t,i)=>{const u=t/1.28;if(!(i&31))f.set(a+(b-a)*u);f.run(g()*2-1);return f.bp*pow(sin(PI*pow(u,.55)),1.3)*(.85+.15*sin(t*55))});return finish([o],SR,.9,.03)}

// ---- the countdown and midnight ----
/** A soft struck bar for each of the last ten seconds. */
export function tick():Clip{const o=blank(.9,LOW);let c=0;const g=rand(4)
  add(o,LOW,0,.9,t=>{c+=((g()*2-1)-c)*.5;return min(1,t/.0015)*(sin(TAU*587.33*t)*exp(-t/.2)+.32*sin(TAU*1174.66*t)*exp(-t/.11)+.13*sin(TAU*2343*t)*exp(-t/.04)+c*.35*exp(-t/.004))});return finish([o],LOW)}
/** A tower bell with its strike note on D. The partials are those of a tuned church bell. */
export function bell():Clip{const L=blank(5.5,LOW),R=blank(5.5,LOW),f=293.66,g=rand(11)
  for(const [r,lv,tau] of [[.5,.55,2.6],[1,.8,1.9],[1.2,.36,1.3],[1.5,.28,1.1],[2,.7,1.05],[2.52,.18,.6],[3,.2,.5],[4.04,.16,.32],[5.3,.08,.2]])for(const o of [L,R]){const p=g()*TAU,w=TAU*f*r*(1+(g()-.5)*.0016)/LOW,k=exp(-1/(tau*LOW)),c=k*Math.cos(w),q=k*sin(w);let a=lv*Math.cos(p),b=lv*sin(p) // a decaying phasor, far cheaper than sin() per sample
    add(o,LOW,0,5.5,t=>{const y=b*min(1,t/.003),n=a*c-b*q;b=a*q+b*c;a=n;return y})}
  return finish([L,R],LOW,.9,.6)}
/** A crowd: each person is a buzzing voice through moving vowel filters, plus clapping and breath. */
export function cheer(seed:number):Clip{
  const len=6.5,R=LOW,L=blank(len,R),Q=blank(len,R),g=rand(seed+777)
  const say=(at:number,dur:number,hz:number,kind:number,lv:number,pan:number)=>{const [a1,a2,b1,b2]=kind===0?[330,800,420,950]:kind===1?[420,1950,800,1300]:[760,1250,850,1400]
    const f1=new Filter(R,a1,.22),f2=new Filter(R,a2,.16),f3=new Filter(R,2800,.12),vib=4.5+g()*2,ph=g()*6;let p=g(),j=0,x=0,step=0,vol=0;const s=at*R|0,n=min(L.length-s,dur*R|0)
    for(let i=0;i<n;i++){if(!(i&63)){const u=i/n,t=i/R,m=min(1,u*3.5); // moves slowly, so 375 updates a second is plenty
        f1.set(a1+(b1-a1)*m);f2.set(a2+(b2-a2)*m);j+=((g()-.5)*.05-j)*.2;step=hz*(1+.32*sin(PI*pow(u,.6))+.014*sin(TAU*vib*t+ph)+j)/R;vol=min(1,t/.07)*pow(1-u,.6)}
      p+=step;if(p>=1)p-=1;x+=((p<.5?p*4-1:1-(p-.5)*4)+(1-2*p)*.6+(g()-.5)*.3-x)*.75
      f1.run(x);f2.run(x);f3.run(x);const y=(f1.bp+f2.bp*.75+f3.bp*.35)*lv*vol;L[s+i]+=y*(1-pan);Q[s+i]+=y*pan}}
  for(let i=0;i<46;i++){const woman=g()<.55,k=g()*3|0,at=.05+pow(g(),1.25)*4.2;say(at,.8+g()*1.7,(woman?300:165)*(1+g()*.55)*(k===0?1.25:1),k,.25+g()*.4,.12+g()*.76)}
  for(const o of [L,Q]){const f=new Filter(R,900,.9),h=new Filter(R,2200,.9);let sw=0
    add(o,R,0,len,(t,i)=>{if(!(i&255))sw+=((g()-.5)*.7-sw)*.12;const x=g()*2-1;f.run(x);h.run(x);return(f.bp*.7+h.bp*.32)*(1+sw)*min(1,t/1.1)*pow(1-t/len,1.3)})
    for(let i=0;i<230;i++){const f=new Filter(R,900+g()*1700,.5),lv=.1+g()*.3,at=.5+g()*(len-1);add(o,R,at,.03,t=>{f.run(g()*2-1);return f.bp*2*lv*exp(-t/.006)*(1-at/len)})}}
  for(const o of [L,Q]){const a=new Filter(R,420,1.2),b=new Filter(R,300,1.2);for(let i=0;i<o.length;i++){a.run(o[i]);b.run(a.hi);o[i]=b.hi}}
  return finish([L,Q],R,.9,.8)}

// ---- the night ----
/** Water lapping at a quay with a little night air. Loops without a seam. */
export function water():Clip{const R=22050,len=11,over=1.5,out:Float32Array[]=[]
  for(let c=0;c<2;c++){const g=rand(300+c),o=blank(len+over,R),deep=new Filter(R,230,1.3),lap=new Filter(R,620,.9),air=new Filter(R,1500,1.5);let sw=0,aim=0
    add(o,R,0,len+over,(t,i)=>{if(!(i%5500))aim=pow(g(),2);if(!(i&63)){sw+=(aim-sw)*.012;lap.set(420+620*sw)}const x=g()*2-1;deep.run(x);lap.run(x);air.run(x);return deep.lo*1.1+lap.bp*(.1+1.1*sw)+air.lo*.05})
    for(let i=0;i<26;i++){const f=480+g()*700,lv=.03+g()*.07;let p=0;add(o,R,g()*len,.09,t=>{p+=TAU*f*(1+t*7)/R;return sin(p)*lv*sin(PI*min(1,t/.09))})} // small bubbles
    const n=len*R|0,k=over*R|0,l=o.slice(0,n);for(let i=0;i<k;i++){const u=i/k;l[i]=o[i]*Math.sqrt(u)+o[n+i]*Math.sqrt(1-u)}out.push(l)}
  let m=0;for(const o of out)for(const x of o)m=max(m,abs(x));for(const o of out)for(let i=0;i<o.length;i++)o[i]*=.9/m
  return{rate:R,ch:out}}

/** The city answering back: a few distinct slaps off buildings, then a tail that darkens as it fades. */
export function echo(rate:number,len:number):Clip{const ch:Float32Array[]=[]
  for(let c=0;c<2;c++){const g=rand(900+c),o=blank(len,rate),f=new Filter(rate,4000,1.3)
    add(o,rate,0,len,(t,i)=>{if(!(i&63))f.set(450+3600*exp(-t/.45));f.run(g()*2-1);return f.lo*min(1,t/.09)*exp(-t/(len*.2))*.16})
    for(const [at,lv,hz] of [[.13,1,3400],[.24,.8,2800],[.39,.95,2100],[.6,.7,1500],[.88,.5,1100]]){const s=new Filter(rate,hz,1.2);add(o,rate,at*(1+(g()-.5)*.24),.09,t=>{s.run(g()*2-1);return s.lo*lv*2.2*min(1,t/.003)*exp(-t/.014)})}
    ch.push(o)}
  return finish(ch,rate,.9,.2)}

const MAKE:Record<string,(i:number)=>Clip>={lift,whistle,whoosh,tick,bell,cheer,water,'~heart':()=>tone('heart'),'~draw':()=>tone('draw'),'~word':()=>tone('word')}
/** Take i of any sound by name. A name that isn't here is a kind of shell. */
export const make=(k:string,i:number)=>MAKE[k]?MAKE[k](i):shell(k as Kind,i)
