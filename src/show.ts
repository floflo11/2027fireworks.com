// Pure timing. Same inputs give everyone the same sky, including people who join late.
import {AULD,CHORDS,BEAT,BAR,AT,HITS,ENCORE} from './score'
import {rand,hash,type Recipe,type MidnightSet,type Kind} from './recipe'
export interface Cue{at:number;r:Recipe;n?:string;u?:string}
export const SHOW_MS=300e3, REPLAY_MS=600e3, LEAD=32e3
const KS:Kind[]=['peony','peony','willow','ring','palm','crackle','peony','heart']
const pickRecipe=(g:()=>number,big=0):Recipe=>({k:KS[g()*KS.length|0],a:g()*8|0,b:g()*8|0,x:Math.round(g()*170-85),h:Math.round(22+g()*52),z:Math.round(25+g()*45+big),s:g()*1e9|0})
/** Start time of the show that covers or follows t. Repeats every ten minutes once midnight has passed. */
export const showStart=(t:number,t0:number)=>t<t0+SHOW_MS?t0:t0+Math.ceil((t-t0-SHOW_MS+1)/REPLAY_MS)*REPLAY_MS
export const inShow=(t:number,t0:number)=>{const s=showStart(t,t0);return t>=s-LEAD&&t<s+SHOW_MS}
export function programme(start:number,seed:number,sets:MidnightSet[],me=''):Cue[]{
  const g=rand(seed),o:Cue[]=[],w=(at:number,w:string,a:number,b:number,z:number,h=62,x=0)=>o.push({at,r:{k:'word',a,b,x,h,z,s:1,w}})
  let id=0;const shell=(ms:number,k:Kind,a:number,b:number,x:number,h:number,z:number)=>o.push({at:start+Math.round(ms),r:{k,a,b,x:Math.round(x),h:Math.round(h),z,s:hash(`${seed}/${id++}`)%1e9}})
  const both=(ms:number,k:Kind,a:number,b:number,x:number,h:number,z:number)=>{shell(ms,k,a,b,-x,h,z);shell(ms,k,a,b,x,h,z)}
  // Quick bangs that come faster and faster until they run together at `end`. They keep clear of the middle, where the numerals are.
  const drum=(end:number,ms:number,slow:number)=>{let n=0;for(let d=ms;d>40;d-=48+slow*Math.pow(d/ms,1.5)){const m=n++%2?1:-1,q=1-d/ms;const x=36+g()*56,h=6+g()*(24+q*48),a=q>.6?n%7:n%3?2:7;shell(end-d,'peony',a,7,m*x,h,5+q*7);if(q>.7)shell(end-d+22,'peony',(a+3)%7,7,-m*(36+g()*56),6+g()*70,5+q*7)}}
  // Everything opens in the same instant, around the words
  const volley=(at:number,words=true)=>{if(words){w(start+at,'Happy',2,7,88,100);w(start+at,'2027',2,7,100,62)}
    both(at,'peony',0,2,86,76,72);both(at,'peony',4,7,88,24,60);both(at,'peony',6,2,54,2,50);both(at+90,'palm',2,7,24,0,40);both(at+260,'crackle',7,2,68,30,60);both(at+420,'willow',2,2,90,66,80);drum(at+1300,1250,40)}
  const crowd=[...sets].sort((a,b)=>a.u===me?-1:b.u===me?1:a.u<b.u?-1:1)
  // THE LAST THIRTY SECONDS. Planned fireworks one at a time under their owners' names, a little quicker each time.
  for(let t=-30000,n=0;t<-10400;n++){const s=crowd[n%(crowd.length||1)],c=s?.shots[(n/crowd.length|0)%s.shots.length];o.push(c?{at:start+t,r:c.r,n:s.n,u:s.u}:{at:start+t,r:pickRecipe(g)});t+=1550-900*(t+30000)/20000}
  // THE LAST TEN. One numeral a second, turning from gold to white hot. Everyone's eight seconds land on 8, 7, 6 and so on, with the bangs racing underneath.
  for(let n=10;n>0;n--)w(start-n*1000,String(n),n>3?2:7,n>3?7:1,n>3?55:75)
  for(let n=8;n>0;n--){const room=[0,5,5,4,4,3,3,2,2][n],on=crowd.flatMap(s=>s.shots.filter(c=>Math.min(7,Math.round(c.d/1000))===8-n).map(c=>({s,c}))),mine=on.filter(v=>v.s.u===me),rest=on.filter(v=>v.s.u!==me),turn=(8-n)*room
    const pick=[...mine,...rest.map((_,k)=>rest[(k+turn)%rest.length])].slice(0,room);pick.forEach(({s,c},k)=>{const m=(k+n)%2?1:-1;o.push({at:start-n*1000+Math.round(k*900/room),r:{...c.r,x:m*Math.round(44+g()*40),h:Math.round(12+g()*46)},n:s.n,u:s.u})})
    for(let k=pick.length;k<Math.ceil(room/2);k++)shell(-n*1000+k*900/room,KS[g()*KS.length|0],g()*8|0,g()*8|0,((k+n)%2?1:-1)*(46+g()*40),12+g()*44,34)}
  drum(0,10000,900)
  // MIDNIGHT.
  volley(0)
  // THE MUSIC. Every note of the tune opens a firework: the higher the note the higher it flies, and each line of the song sweeps across the sky.
  const HUE:Record<string,number>={D:2,A:6,G:4,B:5}
  const verse=(t0:number,big:number,quietMiddle:number)=>AULD.forEach((bar,b)=>{let x=0;const t=t0+b*BAR,dir=(b>>2)%2?-1:1;for(const [semi,len] of bar){const T=(t+x*BEAT)*1000,u=((b%4)*4+x)/16,c=HUE[CHORDS[b][x<2?0:1]],h=20+(semi+5)*3.6,px=dir*(u*150-75)
      if(t<quietMiddle){const m=46+u*46;len>=1?both(T,len>1?'peony':'ring',c,7,m,h,38+len*8):both(T,'peony',7,7,m,h,12)}
      else if(len>=3)both(T,'willow',c,2,34,h,86),big>1&&shell(T,'peony',7,c,0,h+8,90)
      else if(len===.5)shell(T,'peony',7,7,px,h,12)
      else big>1?both(T,len>1?'peony':'ring',c,b%2?7:2,Math.abs(px)+8,h,40+len*14):shell(T,len>1||x===0?'peony':b%2?'ring':'peony',c,7,px,h,44+len*14)
      x+=len}
    // the drums: gold fountains on the bar line, quick bangs on the off-beats
    both(t*1000,'palm',2,HUE[CHORDS[b][0]],62+b%3*13,4+b%2*8,24+big*8);for(const d of big>1?[.75,1,1.5,1.75]:[.75,1.5])both(t*1000+d*1000,'peony',b%2?2:7,7,50+g()*44,4+g()*26,11)
    if(b%4===3)for(let k=0;k<4;k++)both((t+1+k*.25)*1000,'peony',k*2,7,30+k*20,14+k*14,12)
    if(big>1&&b%4===0)both(t*1000,'crackle',7,2,80,52,60)})
  const climb=(t0:number)=>{for(let b=0;b<8;b++)both((t0+b*BAR)*1000,'palm',b%2?6:2,2,90-b*9,2+b*4,16+b*5);drum(t0*1000+16000,15800,1300)}
  // eight accents, a drum roll, then the last chord takes the whole sky
  const close=(t0:number,words:boolean)=>{HITS.forEach((h,i)=>{const T=(t0+h-AT.end)*1000;both(T,i%2?'peony':i%4?'crackle':'peony',[2,6,4,0,3,5,2,7][i],7,18+i*10,26+(i%3)*18,i%2?46:70)})
    drum((t0+8)*1000,1900,60);volley((t0+8)*1000,words);for(let i=0;i<7;i++)shell((t0+8.7)*1000+Math.abs(i-3)*150,'willow',2,2,-93+i*31,56-Math.abs(i-3)*5,95);both((t0+9.6)*1000,'crackle',7,2,40,58,100)}
  verse(AT.one,1,9.6)
  // a breath: one light at a time over the piano
  ;(['willow','ring','heart','willow','ring','palm','heart','willow'] as Kind[]).forEach((k,b)=>shell((AT.calm+b*BAR)*1000,k,[2,4,6,2,5,6,0,2][b],k==='heart'?6:2,[0,-46,38,-20,56,-62,12,0][b],[64,40,52,58,44,20,56,72][b],[96,50,72,84,50,40,84,100][b]))
  climb(AT.rise);volley(AT.two*1000,false);verse(AT.two,2,AT.two);close(AT.end,false)
  // waves that build, breathe, and build again
  for(let t=114000;t<234000;){const wave=.5-.5*Math.cos(t/38e3*Math.PI*2)
    if(g()<.12){const k=KS[g()*KS.length|0],a=g()*8|0,b=g()*8|0;for(let j=0;j<5;j++)shell(t+j*140,k,a,b,-80+j*40,38+(j%2)*18,45)}
    else o.push({at:start+t,r:pickRecipe(g,wave*20)});t+=1900-1350*wave+g()*500}
  const gap=sets.length?Math.min(6000,112e3/sets.length):0
  ;[...sets].sort((a,b)=>a.u<b.u?-1:1).forEach((s,i)=>s.shots.forEach(c=>o.push({at:start+114e3+i*gap+c.d,r:c.r,n:s.n,u:s.u})))
  // FINALE. The climb, the second verse and the last chord come round again.
  climb(AT.rise+ENCORE);volley((AT.two+ENCORE)*1000,false);verse(AT.two+ENCORE,2,0);close(AT.end+ENCORE,true)
  return o.sort((a,b)=>a.at-b.at)}
/** The last eight seconds and midnight with just one person's set, timed from zero. */
export const taste=(set:MidnightSet)=>programme(0,7,[set],set.u).filter(c=>c.at>=-8000&&c.at<1500)
let memo:{key:string;cues:Cue[]}={key:'',cues:[]}
/** Everything that bursts in (from, to]. */
export function cues(city:string,t0:number,sets:MidnightSet[],from:number,to:number,me=''):Cue[]{
  const o:Cue[]=[],start=showStart(to,t0)
  if(inShow(to,t0)||inShow(from,t0)){
    const key=start+'|'+me+'|'+sets.map(s=>s.u+s.shots.length+(s.shots[0]?.r.s??0)).join()
    if(memo.key!==key)memo={key,cues:programme(start,hash(city)+(start/1000|0),sets,me)}
    for(const c of memo.cues)if(c.at>from&&c.at<=to)o.push(c)}
  return o}
