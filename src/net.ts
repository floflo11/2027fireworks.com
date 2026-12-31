import type {Recipe,MidnightSet,Shot} from './recipe'
export type Msg={t:'go';r:Recipe;n:string;u:string;at:number}
export interface Line{id:string;u:string;n:string;x:string;at:number;bot?:number}
/** The server says which sky has space. If it can't, look further afield after each miss. */
export const nextRoom=(probe:number)=>1+Math.floor(Math.random()*Math.min(9999,2**probe))
let anon=''
/** A random id kept in this browser. */
export const myId=()=>{if(anon)return anon;try{anon=localStorage.getItem('sky-id')??''}catch{};if(!anon){anon=crypto.randomUUID();try{localStorage.setItem('sky-id',anon)}catch{}}return anon}
export class Net{
  ws?:WebSocket;offset=0;best=1e9;me='';sets=new Map<string,MidnightSet>();count=0;world:Record<string,number>={};live=false;room=-1;private probe=0;private tries=0;private gone=false;private met=false;private timer=0
  onGo:(m:Msg)=>void=()=>{};onState:()=>void=()=>{};onNote:(s:string,back?:string)=>void=()=>{};onSay:(l:Line)=>void=()=>{};onChat:(l:Line[]|null)=>void=()=>{};onGone:(u:string)=>void=()=>{}
  constructor(private city:string,private name:()=>string,want?:number){this.room=want??0;this.open()}
  now(){return Date.now()+this.offset}
  private open(){if(this.gone)return
    const ws=this.ws=new WebSocket(`${location.protocol==='https:'?'wss':'ws'}://${location.host}/live/${this.city}/${this.room}`)
    ws.onopen=()=>ws.send(JSON.stringify({t:'hi',id:myId(),n:this.name(),again:this.met}))
    ws.onmessage=e=>{if(e.data==='q')return;const m=JSON.parse(e.data)
      if(m.t==='full'){this.probe++;this.room=this.probe<6&&Number.isInteger(m.r)?m.r:nextRoom(this.probe);ws.onclose=null;ws.close();this.open()}
      else if(m.t==='in'){this.me=m.u;this.count=m.c;this.live=true;this.met=true;this.tries=0;this.sets=new Map(m.sets.map((s:MidnightSet)=>[s.u,s]));this.onChat(m.chat);this.best=1e9;for(let i=0;i<4;i++)setTimeout(()=>this.send({t:'ping',c:Date.now()}),i*350);clearInterval(this.timer);this.timer=window.setInterval(()=>this.ws?.readyState===1&&this.ws.send('p'),25e3);this.onState()}
      else if(m.t==='pong'){const n=Date.now(),rtt=n-m.c;if(rtt<this.best){this.best=rtt;this.offset=m.now+rtt/2-n}}
      else if(m.t==='go')this.onGo(m)
      else if(m.t==='set'){this.sets.set(m.u,m);this.onState()}
      else if(m.t==='say')this.onSay(m)
      else if(m.t==='world'){this.world=m.c;this.onState()}
      else if(m.t==='gone'){this.sets.delete(m.u);this.onGone(m.u);this.onState()}
      else if(m.t==='n'){this.count=m.c;this.onState()}
      else if(m.t==='no')this.onNote(m.why,m.x)}
    ws.onclose=()=>{this.live=false;this.onState();if(!this.gone)setTimeout(()=>this.open(),Math.min(15e3,700*2**this.tries++)*(.6+Math.random()*.8))}}
  send(m:object){if(this.ws?.readyState===1&&(this.live||(m as any).t==='hi')){this.ws.send(JSON.stringify(m));return true}return false}
  go(r:Recipe){return this.send({t:'go',r,n:this.name()})}
  say(x:string){return this.send({t:'say',x,n:this.name()})}
  set(shots:Shot[]){return this.send({t:'set',shots,n:this.name()})}
  close(){this.gone=true;clearInterval(this.timer);this.ws?.close()}}
