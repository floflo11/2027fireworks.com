// Pure timing. Same inputs give everyone the same sky, including people who join late.
import {rand,hash,type Recipe,type MidnightSet,type Kind} from './recipe'
export interface Cue{at:number;r:Recipe;n?:string;u?:string}
export const SHOW_MS=300e3, REPLAY_MS=600e3, LEAD=12e3
const KS:Kind[]=['peony','peony','willow','ring','palm','crackle','peony','heart']
const pickRecipe=(g:()=>number,big=0):Recipe=>({k:KS[g()*KS.length|0],a:g()*8|0,b:g()*8|0,x:Math.round(g()*170-85),h:Math.round(25+g()*70),z:Math.round(25+g()*45+big),s:g()*1e9|0})
/** Start time of the show that covers or follows t. Repeats every ten minutes once midnight has passed. */
export const showStart=(t:number,t0:number)=>t<t0+SHOW_MS?t0:t0+Math.ceil((t-t0-SHOW_MS+1)/REPLAY_MS)*REPLAY_MS
export const inShow=(t:number,t0:number)=>{const s=showStart(t,t0);return t>=s-LEAD&&t<s+SHOW_MS}
export function programme(start:number,seed:number,sets:MidnightSet[]):Cue[]{
  const g=rand(seed),o:Cue[]=[],w=(at:number,w:string,a:number,b:number,z:number,h=62,x=0)=>o.push({at,r:{k:'word',a,b,x,h,z,s:1,w}})
  for(let n=10;n>0;n--)w(start-n*1000,String(n),2,7,55)
  w(start,'2027',2,1,100,66)
  // the numerals get the sky to themselves, then a fan opens from the middle outward
  for(let i=0;i<14;i++){const side=i%2?1:-1,n=i>>1;o.push({at:start+2600+n*170,r:{k:n%3===2?'willow':'peony',a:[0,2,4,6,3,5,1][n],b:7,x:side*(8+n*14),h:12+n*9,z:42,s:i}})}
  // waves that build, breathe, and build again
  for(let t=6500;t<SHOW_MS-25e3;){const wave=.5-.5*Math.cos(t/38e3*Math.PI*2)
    if(g()<.12){const k=KS[g()*KS.length|0],a=g()*8|0,b=g()*8|0;for(let j=0;j<5;j++)o.push({at:start+t+j*140,r:{k,a,b,x:-80+j*40,h:45+(j%2)*20,z:45,s:j+(t|0)}})}
    else o.push({at:start+t,r:pickRecipe(g,wave*20)});t+=1900-1350*wave+g()*500}
  const gap=sets.length?Math.min(6000,(SHOW_MS-45e3)/sets.length):0
  ;[...sets].sort((a,b)=>a.u<b.u?-1:1).forEach((s,i)=>s.shots.forEach(c=>o.push({at:start+10e3+i*gap+c.d,r:c.r,n:s.n,u:s.u})))
  for(let i=0;i<60;i++){const q=i/60;o.push({at:start+SHOW_MS-22e3+q*q*3000+q*13e3,r:{...pickRecipe(g,25),k:i%3?'willow':'peony',a:i%2?2:7}})}
  w(start+SHOW_MS-5000,'2027',7,2,100,70)
  return o.sort((a,b)=>a.at-b.at)}
let memo:{key:string;cues:Cue[]}={key:'',cues:[]}
/** Everything that bursts in (from, to]. */
export function cues(city:string,t0:number,sets:MidnightSet[],from:number,to:number):Cue[]{
  const o:Cue[]=[],start=showStart(to,t0)
  if(inShow(to,t0)||inShow(from,t0)){
    const key=start+'|'+sets.map(s=>s.u+s.shots.length+(s.shots[0]?.r.s??0)).join()
    if(memo.key!==key)memo={key,cues:programme(start,hash(city)+(start/1000|0),sets)}
    for(const c of memo.cues)if(c.at>from&&c.at<=to)o.push(c)}
  return o}
