// Plays src/score.ts with an orchestra made of plain arithmetic and writes public/show.m4a. No samples, no recordings.
//   node tools/anthem.mjs [out.wav]      (making the .m4a uses afconvert, which comes with macOS)
import fs from 'fs'; import {execFileSync} from 'child_process'
import {AULD,CHORDS,BEAT,BAR,AT,HITS} from '../src/score.ts'
const R=44100,LEN=AT.done-AT.start,N=LEN*R,TAU=Math.PI*2,{sin,exp,min,max,abs,tanh,PI}=Math
const bus=()=>[new Float32Array(N),new Float32Array(N)],dry=bus(),wet=bus() // wet goes to the hall
let seed=7;const rnd=()=>{seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296},n1=()=>rnd()*2-1
const hz=n=>440*2**((n-69)/12),at=s=>Math.round((s-AT.start)*R)
class LP{a=0;b=0;constructor(f,q=.8){this.k=1/q;this.set(f)}set(f){this.g=Math.tan(PI*min(.45,f/R));this.d=1/(1+this.g*(this.g+this.k))}run(x){const v=(this.a+this.g*(x-this.b))*this.d,w=this.b+this.g*v;this.a=2*v-this.a;this.b=2*w-this.b;this.bp=v;return w}}
const blep=(p,d)=>p<d?(p/=d,p+p-p*p-1):p>1-d?(p=(p-1)/d,p*p+p+p+1):0
function mix(i,l,r,send,dl=1){if(i<0||i>=N)return;dry[0][i]+=l*dl;dry[1][i]+=r*dl;wet[0][i]+=l*send;wet[1][i]+=r*send}
/** A section of players: detuned saws, each a little late, with their own vibrato. env(t) shapes loudness, cut(t) brightness. */
function section(t,len,note,{players=7,spread=.09,vib=.0035,gain=.05,attack=.08,release=.35,cut=()=>2200,pan=0,width=.8,send=.5,drive=0}){
  const s=at(t),n=((len+release)*R)|0,f=hz(note),v=Array.from({length:players},(_,i)=>({p:rnd(),d:2**(n1()*spread/12),w:4.8+rnd()*1.2,o:rnd()*6,pan:max(-1,min(1,pan+(players>1?i/(players-1)*2-1:0)*width))})),L=new LP(1000),Q=new LP(1000)
  for(const x of v){x.l=Math.cos((x.pan+1)*PI/4);x.r=sin((x.pan+1)*PI/4)}
  for(let i=0;i<n;i++){const T=i/R;if(!(i&31)){const c=cut(T/len,T);L.set(c);Q.set(c);for(const x of v)x.inc=f*x.d*(1+vib*min(1,T/.35)*sin(TAU*x.w*T+x.o))/R}
    let l=0,r=0;for(const x of v){x.p+=x.inc;if(x.p>=1)x.p-=1;const y=2*x.p-1-blep(x.p,x.inc);l+=y*x.l;r+=y*x.r}
    const e=gain*min(1,T/attack)*(T>len?max(0,1-(T-len)/release)**1.6:1);l=L.run(l);r=Q.run(r);if(drive){l=tanh(l*drive)/drive;r=tanh(r*drive)/drive}mix(s+i,l*e,r*e,send)}}
const strings=(t,len,n,g,bright=2400,o={})=>section(t,len,n,{gain:.034*g,cut:u=>bright*(.75+.35*sin(min(1,u)*PI)),...o})
const brass=(t,len,n,g,o={})=>section(t,len,n,{players:4,spread:.05,gain:.055*g,attack:.045,release:.28,width:.45,drive:.5,send:.6,cut:(u,T)=>500+2700*min(1,g)*(1-exp(-T/.07))*(.62+.38*exp(-T/.5)),...o})
/** Voices on "ah": the same section sung through vowel formants */
function choir(t,len,n,g){const s=at(t),c=((len+.7)*R)|0,f=hz(n),v=Array.from({length:8},(_,i)=>({p:rnd(),d:2**(n1()*.14/12),w:4.6+rnd()*1.6,o:rnd()*6,pan:i/7})),F=[0,1].map(()=>[[650,5,1],[1080,7,.55],[2650,9,.24],[3400,9,.1]].map(([f,q,a])=>({l:new LP(f*(1+n1()*.03),q),a,q})))
  for(let i=0;i<c;i++){const T=i/R;if(!(i&31))for(const x of v)x.inc=f*x.d*(1+.006*min(1,T/.5)*sin(TAU*x.w*T+x.o))/R;let l=0,r=0;for(const x of v){x.p+=x.inc;if(x.p>=1)x.p-=1;const y=2*x.p-1-blep(x.p,x.inc)+n1()*.05;l+=y*(1-x.pan);r+=y*x.pan}
    const e=.05*g*min(1,T/.16)*(T>len?max(0,1-(T-len)/.7)**1.5:1);let a=0,b=0;for(const z of F[0]){z.l.run(l);a+=z.l.bp/z.q*z.a*2.4}for(const z of F[1]){z.l.run(r);b+=z.l.bp/z.q*z.a*2.4}mix(s+i,a*e*3,b*e*3,.8,.7)}}
function piano(t,n,g,pan=0){const s=at(t),f=hz(n),P=[];for(let k=1;k<11&&f*k<9000;k++)P.push({w:TAU*f*k*Math.sqrt(1+.0004*k*k)/R,a:k**-1.25*(k===7?.4:1),t:3.2/(1+k*.45)*(60/n),p:rnd()*6});const l=.8-pan*.4,r=.8+pan*.4
  for(let i=0;i<R*3.5;i++){const T=i/R;let y=0;for(const p of P)y+=p.a*exp(-T/p.t)*sin(p.w*i+p.p);y+=n1()*.12*exp(-T/.006);y*=.12*g*min(1,T/.002)*min(1,(3.5-T)/.4);mix(s+i,y*l,y*r,.4)}}
function chime(t,n,g,pan=0){const s=at(t),f=hz(n);for(let i=0;i<R*2.6;i++){const T=i/R,y=.05*g*(sin(TAU*f*T)*exp(-T/.9)+.4*sin(TAU*f*2.76*T)*exp(-T/.28)+.2*sin(TAU*f*5.4*T)*exp(-T/.09));mix(s+i,y*(1-pan),y*(1+pan),.5)}}
/** A very big drum */
function taiko(t,g,low=1){const s=at(t),f=new LP(900,.7),p0=n1()*.35;let p=0;for(let i=0;i<R*1.5;i++){const T=i/R;p+=TAU*(47*low+95*low*exp(-T/.03))/R;const y=(tanh(sin(p)*2.4)*exp(-T/.3)*.62+f.run(n1())*1.5*exp(-T/.05)+n1()*.22*exp(-T/.004))*.42*g*min(1,T/.0012);mix(s+i,y*(1-p0*.5),y*(1+p0*.5),.34)}}
function noise(t,len,shape,lo,g,send=.4){const s=at(t);for(const c of [0,1]){const h=new LP(lo,.7);for(let i=0;i<len*R;i++){const T=i/R,x=n1();const y=(x-h.run(x))*shape(T/len,T)*g,j=s+i;if(j>=0&&j<N){dry[c][j]+=y;wet[c][j]+=y*send}}}}
const crash=(t,g)=>noise(t,3.4,(u,T)=>(exp(-T/.75)+.6*exp(-T/.08))*(1-u),4200,.13*g),swell=(t,len,g)=>noise(t-len,len,u=>u**3.2,3000,.15*g),snare=(t,g)=>noise(t,.16,(u,T)=>exp(-T/.045),1500,.17*g,.5)
function riser(t,len,g){const s=at(t-len);let p=0,q=0;const f=new LP(400,3);for(let i=0;i<len*R;i++){const u=i/(len*R);p+=TAU*110*2**(u*2)/R;q+=TAU*110.9*2**(u*2)/R;if(!(i&31))f.set(300+6500*u**2.4);const y=(sin(p)+sin(q)+f.run(n1())*2.2)*.05*g*u**2.2;mix(s+i,y,y,.4)}}
function sub(t,len,n,g){const s=at(t),f=hz(n);for(let i=0;i<(len+.12)*R;i++){const T=i/R,y=tanh((sin(TAU*f*T)+.45*sin(TAU*f*2*T)+.2*sin(TAU*f*3*T))*1.3)*.115*g*min(1,T/.012)*(T>len?max(0,1-(T-len)/.12):1);mix(s+i,y,y,.06)}}

const TONES={D:[38,62,66,69],A:[33,61,64,69],G:[31,59,62,67],B:[35,59,62,66]}
/** One verse with everybody playing. up = semitones above D, big = 1 or 2 */
function verse(t0,up,big){
  AULD.forEach((bar,b)=>{let x=0;const t=t0+b*BAR;for(const [semi,beats] of bar){const n=62+up+semi,T=t+x*BEAT,L=beats*BEAT*.98
      brass(T,L,n,1.5);brass(T,L,n+12,.7);strings(T,L,n+12,2.3,4200);strings(T,L,n,1.2,2600);if(big>1){strings(T,L,n+24,1.3,5200);brass(T,L,n+(semi===9?-5:semi===0?-5:-3),.75,{pan:.4});chime(T,n+24,.8,n1()*.5)}
      if(b>7||big>1)choir(T,L,n+12,1.5);x+=beats}
    CHORDS[b].forEach((c,h)=>{const [root,...up3]=TONES[c].map(n=>n+up),T=t+h*1
      if(!h||c!==CHORDS[b][0]){const L=CHORDS[b][0]===CHORDS[b][1]?1.96:.98;for(const n of up3){choir(T,L,n,.5);strings(T,L,n-12,.7,1300,{attack:.03})}brass(T,L*.9,root+12,1,{pan:-.3});brass(T,L*.9,root+19,.6,{pan:-.4})}
      for(let e=0;e<4;e++)sub(T+e*.25,e?.2:.23,root+(root<33?12:0)-0,e?.75:1.1)
      // the racing line underneath
      const run=[up3[0],up3[1],up3[2],up3[1],up3[0]+12,up3[2],up3[1],up3[2]];run.forEach((n,k)=>strings(T+k*.125,.085,n,(k%4?1:1.5)*(big>1?1:.8),4200,{players:4,attack:.006,release:.07,send:.25}))})
    taiko(t,1.25);taiko(t+.75,.75,1.25);taiko(t+1,1);taiko(t+1.5,.7,1.25);if(big>1||b%2)taiko(t+1.75,.75,1.4);if(b%4===3)for(let k=0;k<4;k++)taiko(t+1+k*.25,.7+k*.12,1.2)
    for(const h of [.5,1.5])snare(t+h,big>1?1.1:.8);if(b%4===0)crash(t,1.1);else if(big>1&&b%2===0)crash(t,.6);if(b%4===3)swell(t+BAR,1,.7)})}
// -32: one piano, far away, and a heartbeat
const PIANO=[[0,2,4,2],[0,2,4,2],[0,1,3,2],[0,2,3,2],[0,2,4,2],[0,1,3,2],[0,2,3,1],[0,2,4,3]]
for(let b=0;b<8;b++){const t=AT.start+b*BAR,c='DAGDBGAA'[b],[root,...u]=TONES[c],s=[u[0],u[1],u[2],u[0]+12,u[1]+12];PIANO[b].forEach((k,i)=>{piano(t+i*.5,s[k],.8+b*.05,n1()*.4);if(b>3)piano(t+i*.5+.25,s[(k+1)%5],.5,n1()*.4)});piano(t,root+12,.8,-.4);for(const n of u)strings(t,1.95,n,.35+b*.09,900+b*120,{attack:.5,release:.7});sub(t,1.9,root<33?root+12:root,.25+b*.05);taiko(t,.22+b*.03);taiko(t+.4,.14+b*.02)}
// -16: the climb on an open fifth, twice as fast, then twice as fast again
for(let b=0;b<8;b++){const t=AT.build+b*BAR,q=b/7,c='BGDABGAA'[b],[root,...u]=TONES[c],fast=b>3?.125:.25;for(let k=0;k*fast<BAR-.01;k++){if(b===7&&k*fast>1.8)break;strings(t+k*fast,fast*.7,[u[0],u[1],u[2],u[1]][k%4]+(b>5?12:0),(.7+q)*(k%4?.8:1.2),1500+3000*q,{players:5,attack:.008,release:.08,send:.3})}
  for(const n of u){strings(t,1.95,n+(b>3?12:0),.5+q,1200+2600*q,{attack:.12});if(b>1)choir(t,1.95,n,.35+q*.9)}brass(t,1.9,root+12,.35+q*.75,{attack:.15});if(b>3)brass(t,1.9,root+24,.3+q*.7,{attack:.2});sub(t,b===7?1.8:1.95,33,.5+q*.5)
  const step=b<2?1:b<4?.5:b<6?.25:.125;for(let x=0;x<(b===7?1.8:2);x+=step)taiko(t+x,(.45+q*.45)*(x%1===0?1.2:.8),1+q*.35);if(b>4)for(let x=0;x<(b===7?1.8:2);x+=.0625*(b<7?2:1))snare(t+x,(.15+.55*(b-5+x/2)/3))}
riser(0-.12,7.8,1.2);swell(-.1,4,1.3);AULD[0].length&&brass(-.5,.36,57,1.2)
// 0: midnight
for(const t of [AT.one,AT.two]){taiko(t,2,.75);taiko(t+.012,1.5,1);crash(t,2)}
verse(AT.one,0,1)
// 32: a breath. Piano and voices, the city below
for(let b=0;b<8;b++){const t=AT.calm+b*BAR,c='GDBAGDGA'[b],[root,...u]=TONES[c];[u[0],u[1],u[2],u[1]+12,u[2],u[1],u[2],u[0]+12].forEach((n,k)=>piano(t+k*.25,n,k?.55:.85,n1()*.5));piano(t,root+12,1,-.3);for(const n of u){choir(t,1.95,n,.5+b*.04);strings(t,1.95,n+12,.35+b*.05,1500,{attack:.4,release:.6})}sub(t,1.9,root<33?root+12:root,.4);chime(t+1.5,u[2]+24,.7,n1()*.6)
  strings(t,1.9,[71,74,73,76,74,78,76,81][b],.9+b*.05,2600,{attack:.18})}
// 48: up a tone and climbing
for(let b=0;b<8;b++){const t=AT.rise+b*BAR,q=b/7,c='GDBAGABB'[b],lift=b>5?2:0,[root,...u]=TONES[b>5?'A':c].map(n=>n+lift),fast=b>3?.125:.25;for(let k=0;k*fast<BAR-.01;k++){if(b===7&&k*fast>1.8)break;strings(t+k*fast,fast*.7,[u[0],u[1],u[2],u[1]][k%4]+(b>3?12:0),(.8+q)*(k%4?.8:1.25),1800+3400*q,{players:5,attack:.008,release:.08,send:.3})}
  for(const n of u){strings(t,1.95,n+12,.6+q,1500+2800*q,{attack:.1});choir(t,1.95,n+(b>5?12:0),.5+q)}brass(t,1.9,root+12,.5+q*.7,{attack:.12});brass(t,1.9,u[2],.4+q*.7,{attack:.2});sub(t,b===7?1.8:1.95,root<33?root+12:root,.6+q*.4)
  const step=b<2?1:b<4?.5:b<6?.25:.125;for(let x=0;x<(b===7?1.8:2);x+=step)taiko(t+x,(.5+q*.45)*(x%1===0?1.2:.8),1+q*.35);if(b>3)for(let x=0;x<(b===7?1.8:2);x+=.0625*(b<7?2:1))snare(t+x,.15+.55*(b-4+x/2)/4)}
riser(AT.two-.12,8,1.3);swell(AT.two-.1,4,1.4);brass(AT.two-.5,.36,59,1.3)
// 64: the second verse, a tone higher, with everything
verse(AT.two,2,2)
// 96: accents, a roll, and the last chord
HITS.forEach((t,i)=>{const [root,...u]=TONES['DGDAGDBA'[i]].map(n=>n+2),L=i%2?.4:.95;for(const n of u){brass(t,L,n,1.1);strings(t,L,n+12,1.5,4200,{attack:.01});choir(t,L,n+12,1.1)}brass(t,L,root+12,1.3);sub(t,L,root<33?root+12:root,1.2);taiko(t,1.5);taiko(t+.01,1,1.3);crash(t,i%2?.6:1)})
{const u=[59,64,68,71,76];for(let x=0;x<1.45;x+=.0625){taiko(102.5+x,.4+x*.6,1.3);snare(102.5+x,.2+x*.5)}for(const n of u)brass(102.5,1.4,n,.8,{attack:.5});riser(103.9,3,1);swell(103.95,2.5,1.4)}
for(const n of [40,52,59,64,68,71,76,80,88]){strings(AT.last,5,n,1.5,4800,{attack:.01,release:2.4});if(n>50&&n<80){brass(AT.last,3.6,n,1.15,{release:1.6});choir(AT.last,5,n,1.3)}}sub(AT.last,4.5,40,1.3);for(const [x,g] of [[0,2],[.015,1.6],[.5,.8],[.75,.8],[1,1.2]])taiko(AT.last+x,g,.8);crash(AT.last,2);crash(AT.last+.02,1.4);[88,92,95,100,104].forEach((n,i)=>chime(AT.last+i*.12,n,1.2,i/5-.4))

// ---- the hall: eight crossed delays that lose their top as they ring ----
{const D=[1531,1787,2039,2311,2593,2879,3203,3557],z=D.map(d=>new Float32Array(d)),k=D.map(()=>0),lp=D.map(()=>0),g=D.map(d=>10**(-3*d/R/2.9)),pre=Math.round(.022*R)
  for(let i=0;i<N;i++){const l=i>=pre?wet[0][i-pre]:0,r=i>=pre?wet[1][i-pre]:0,o=[];let sum=0;for(let j=0;j<8;j++){lp[j]+=(z[j][k[j]]-lp[j])*.42;o[j]=lp[j]*g[j];sum+=o[j]}sum*=.25;for(let j=0;j<8;j++){z[j][k[j]]=o[j]-sum+(j%2?r:l)*.5;k[j]=(k[j]+1)%D[j]}dry[0][i]+=(o[0]-o[2]+o[4]-o[6])*.62;dry[1][i]+=(o[1]-o[3]+o[5]-o[7])*.62}}
// ---- the desk: no mud, one gentle compressor for both sides, and a ceiling ----
{let e=0,h=[0,0],p=[0,0],loud=0;for(let i=0;i<N;i++){const x=[0,0];for(const c of [0,1]){h[c]=dry[c][i]-p[c]+.9955*h[c];p[c]=dry[c][i];x[c]=h[c]*1.25}const m=max(abs(x[0]),abs(x[1]));e+=(m-e)*(m>e?.004:.00012);const g=e>.32?(.32/e)**.5:1;for(const c of [0,1]){const y=x[c]*g*1.12;dry[c][i]=abs(y)<.6?y:Math.sign(y)*(.6+.34*tanh((abs(y)-.6)/.34))}}}
// ---- the shape of the whole night: a whisper, a climb, a held breath, then everything ----
{const S=[[-32,.2],[-17,.42],[-15,.42],[-.2,.95],[-.11,.95],[-.09,.12],[-.012,.12],[-.008,1],[31.5,1],[33,.5],[47,.6],[49,.55],[63.8,.95],[63.89,.95],[63.91,.12],[63.988,.12],[63.992,1.06],[112,1.06]];let j=0;for(let i=0;i<N;i++){const t=AT.start+i/R;while(j<S.length-2&&t>S[j+1][0])j++;const [a,x]=S[j],[c,y]=S[j+1],v=x+(y-x)*min(1,max(0,(t-a)/(c-a))),end=min(1,(LEN-i/R)/2.5);dry[0][i]*=v*end;dry[1][i]*=v*end}}
const out=process.argv[2]??'/tmp/show.wav',b=Buffer.alloc(44+N*4);b.write('RIFF');b.writeUInt32LE(36+N*4,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(2,22);b.writeUInt32LE(R,24);b.writeUInt32LE(R*4,28);b.writeUInt16LE(4,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(N*4,40)
for(let i=0;i<N;i++){b.writeInt16LE(Math.round(dry[0][i]*32000),44+i*4);b.writeInt16LE(Math.round(dry[1][i]*32000),46+i*4)}fs.writeFileSync(out,b)
if(process.platform==='darwin')execFileSync('afconvert',['-f','m4af','-d','aac','-b','128000',out,new URL('../public/show.m4a',import.meta.url).pathname])
// what a listener would notice: level and balance, four bars at a time
const row=[];for(let s=0;s<LEN;s+=8){let e=0,pk=0,lo=0,hi=0;const L=new LP(180),H=new LP(3000);for(let i=s*R;i<(s+8)*R;i++){const x=(dry[0][i]+dry[1][i])/2;e+=x*x;pk=max(pk,abs(x));const a=L.run(x),d=x-H.run(x);lo+=a*a;hi+=d*d}row.push(`${s+AT.start}s ${(10*Math.log10(e/8/R)).toFixed(1)}dB peak ${pk.toFixed(2)} low ${(100*lo/e).toFixed(0)}% high ${(100*hi/e).toFixed(0)}%`)}console.log(row.join('\n'))
