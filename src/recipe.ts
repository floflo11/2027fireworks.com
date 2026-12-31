// The firework recipe: the only thing that travels between people.
export const KINDS=['peony','willow','ring','palm','crackle','heart','draw','word'] as const
export type Kind=typeof KINDS[number]
export interface Recipe{k:Kind;a:number;b:number;x:number;h:number;z:number;s:number;p?:number[][];w?:string}
export interface Shot{d:number;r:Recipe}
export interface MidnightSet{u:string;n:string;shots:Shot[]}
// Colours are the metal salts real fireworks use.
export const COLORS=[
  {name:'Strontium red',hex:'#ff3b30'},{name:'Calcium orange',hex:'#ff8a2a'},{name:'Sodium gold',hex:'#ffc445'},
  {name:'Barium green',hex:'#4dff88'},{name:'Copper blue',hex:'#3f8cff'},{name:'Violet',hex:'#b061ff'},
  {name:'Lithium pink',hex:'#ff5fa8'},{name:'Magnesium white',hex:'#fff4e0'}]
export const MAX_SHOTS=8, SET_MS=8000, MAX_POINTS=96, MAX_WORD=10, RISE=1300
const int=(v:unknown,lo:number,hi:number)=>typeof v==='number'&&Number.isFinite(v)?Math.min(hi,Math.max(lo,Math.round(v))):null
export const cleanText=(v:unknown,max:number)=>typeof v!=='string'?'':[...v.normalize('NFKC').replace(/[\p{C}\p{Zl}\p{Zp}]/gu,'').replace(/\p{M}{3,}/gu,'').replace(/\s+/g,' ').trim()].slice(0,max).join('')
export function parseRecipe(v:any):Recipe|null{
  if(!v||typeof v!=='object'||!KINDS.includes(v.k))return null
  const a=int(v.a,0,COLORS.length-1),b=int(v.b,0,COLORS.length-1),x=int(v.x,-100,100),h=int(v.h,0,100),z=int(v.z,0,100),s=int(v.s,0,1e9)
  if(a===null||b===null||x===null||h===null||z===null||s===null)return null
  const r:Recipe={k:v.k,a,b,x,h,z,s}
  if(v.k==='word'){const w=cleanText(v.w,MAX_WORD);if(!w)return null;r.w=w}
  if(v.k==='draw'){
    if(!Array.isArray(v.p)||v.p.length>12)return null
    let total=0;const out:number[][]=[]
    for(const st of v.p){
      if(!Array.isArray(st)||st.length<4||st.length%2)return null
      total+=st.length/2;if(total>MAX_POINTS)return null
      const q=st.map((n:unknown)=>int(n,-100,100));if(q.includes(null))return null
      out.push(q as number[])}
    if(!out.length)return null;r.p=out}
  return r}
export function parseShots(v:any):Shot[]|null{
  if(!Array.isArray(v)||!v.length||v.length>MAX_SHOTS)return null
  const o:Shot[]=[];for(const s of v){const d=int(s?.d,0,SET_MS),r=parseRecipe(s?.r);if(d===null||!r)return null;o.push({d,r})}return o}
export function rand(seed:number){let a=seed>>>0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
export const hash=(s:string)=>{let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619);return h>>>0}
