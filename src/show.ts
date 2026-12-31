// Pure timing. Same inputs give everyone the same sky, including people who join late.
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
  const volley=(at:number)=>{w(start+at,'Happy',2,7,88,100);w(start+at,'2027',2,7,100,62)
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
  // a fan opens from the middle outward, mirrored
  for(let n=0;n<7;n++)both(3500+n*190,n%3===2?'willow':'peony',[0,1,2,3,4,5,6][n],n%2?7:2,8+n*13.5,16+n*8,50)
  // stillness, one light climbs, and the whole sky turns gold
  shell(7000,'willow',2,2,0,68,100);both(7450,'willow',2,2,46,56,90);both(7900,'willow',2,2,88,38,70)
  // answers across the water, a heart over the city, then the skyline races end to end and back
  for(let i=0;i<6;i++)shell(10600+i*330,i%2?'crackle':'ring',[4,6,5,3,0,4][i],7,(i%2?1:-1)*(74-i*9),30+i*5,45)
  shell(13300,'heart',0,6,0,52,95);both(13900,'peony',6,7,80,34,45)
  for(let i=0;i<9;i++)shell(15600+i*130,'palm',[0,1,2,3,4,5,6,2,7][i],2,-92+i*23,8+(i%2)*8,35)
  for(let i=0;i<9;i++)shell(17200+i*130,'peony',[7,6,5,4,3,2,1,0,2][i],7,92-i*23,34+Math.sin(i/8*Math.PI)*26,48)
  // waves that build, breathe, and build again
  for(let t=20500;t<SHOW_MS-30e3;){const wave=.5-.5*Math.cos(t/38e3*Math.PI*2)
    if(g()<.12){const k=KS[g()*KS.length|0],a=g()*8|0,b=g()*8|0;for(let j=0;j<5;j++)shell(t+j*140,k,a,b,-80+j*40,38+(j%2)*18,45)}
    else o.push({at:start+t,r:pickRecipe(g,wave*20)});t+=1900-1350*wave+g()*500}
  const gap=sets.length?Math.min(6000,(SHOW_MS-45e3)/sets.length):0
  ;[...sets].sort((a,b)=>a.u<b.u?-1:1).forEach((s,i)=>s.shots.forEach(c=>o.push({at:start+10e3+i*gap+c.d,r:c.r,n:s.n,u:s.u})))
  // FINALE. Slow gold, a rainbow that keeps gaining speed, bangs that run together, then everything at once.
  const F=SHOW_MS-26e3
  shell(F,'willow',2,2,0,60,85);both(F+1900,'willow',2,2,55,48,70);both(F+3600,'willow',2,7,86,34,60)
  for(let i=0,t=F+5600;i<26;i++){const q=i/25,x=i%3===2?g()*24:20+g()*70;shell(t,i%5===4?'crackle':i%7===3?'ring':'peony',i*3%7,i%2?7:2,(i%2?1:-1)*x,24+q*22+g()*18,45+q*20);t+=620-430*q}
  drum(F+18800,3600,420);volley(F+18800)
  // the last blast: colour low down, then a gold curtain across the whole sky that hangs until the end
  for(let i=0;i<8;i++)shell(F+22600+i*70,'peony',[0,1,2,3,4,5,6,7][i],7,-88+i*25,18+(i%2)*14,50)
  for(let i=0;i<7;i++)shell(F+23300+Math.abs(i-3)*150,'willow',2,2,-93+i*31,52-Math.abs(i-3)*5,95)
  both(F+24300,'crackle',7,2,40,58,100)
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
