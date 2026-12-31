// Keeps what is needed to rebuild any moment later: every launch, the head count and how busy the chat was.
// A launch is a small recipe, so a whole night fits easily. Chat text is never recorded here.
import type {Recipe} from '../src/recipe'
export interface Shot{at:number;r:Recipe;n:string;u:string}
export interface Chunk{p:number;says:number;g:Shot[]}
export interface Peak{at:number;c:number}
const WAIT=15e3,MAX=600
const key=(t:number)=>'log:'+String(t).padStart(14,'0')
export class Recorder{private g:Shot[]=[];private says=0;private most=0;private timer=false;private best=-1
  constructor(private s:DurableObjectStorage,private people:()=>number){}
  // The timer keeps the room awake until the batch is saved; sleeping rooms lose their memory
  private soon(){this.most=Math.max(this.most,this.people());if(this.g.length>=MAX)return void this.save();if(!this.timer){this.timer=true;setTimeout(()=>void this.save(),WAIT)}}
  shot(m:Shot){this.g.push({at:m.at,r:m.r,n:m.n,u:m.u});this.soon()}
  said(){this.says++;this.soon()}
  async save(){this.timer=false;if(!this.g.length&&!this.says)return;const c:Chunk={p:this.most,says:this.says,g:this.g};this.g=[];this.says=0;this.most=0
    try{await this.s.put(key(Date.now()),c)}catch(e){console.error('record',e)}}
  /** The fullest this sky has been, saved only when it is beaten. */
  async crowd(c:number){if(this.best<0)this.best=(await this.s.get<Peak>('peak'))?.c??0;if(c>this.best){this.best=c;await this.s.put('peak',{at:Date.now(),c})}}
  async read(from:number,to:number,limit=200){await this.save();const l=await this.s.list<Chunk>({prefix:'log:',start:key(Math.max(0,from)),end:key(to),limit})
    const k=[...l.keys()];return{peak:await this.s.get<Peak>('peak')??null,chunks:[...l].map(([k,v])=>({t:+k.slice(4),...v})),next:k.length===limit?+k[k.length-1].slice(4)+1:null}}
}
/** True only for the owner's key. Compares hashes, so timing gives nothing away. */
export async function owner(q:Request,secret?:string){const a=q.headers.get('Authorization')??'';if(!secret||secret.length<32)return false
  const h=async(s:string)=>new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s))),[x,y]=await Promise.all([h(a),h('Bearer '+secret)]);let d=0;for(let i=0;i<32;i++)d|=x[i]^y[i];return d===0}
