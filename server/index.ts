import {DurableObject} from 'cloudflare:workers'
import {parseRecipe,parseShots,cleanText,RISE,type MidnightSet} from '../src/recipe'
import {CITIES} from '../src/cities'
import {rude,chatProblem} from './words'
import {bellApi,calendar,type BellEnv} from './bell'
import {Recorder,owner,type Peak} from './record'
import {hostName,hostLine,welcomeLine,reply} from './host'
import {DESIGNS} from '../src/community'
import {showStart,SHOW_MS} from '../src/show'
import {midnight} from '../src/cities'
import {cardApi,cardPage,type CardEnv} from './card'
export {Bell} from './bell'
export {Card} from './card'
interface Env extends BellEnv,CardEnv{REPLAY_KEY?:string;ROOM:DurableObjectNamespace<Room>;LOBBY:DurableObjectNamespace<Lobby>;ASSETS:Fetcher;CHAT:string}
interface Who{u:string;ip:string;n:string;tok:number;last:number;mute:boolean;setAt:number;ct:number;cl:number;said:string}
interface Line{id:string;u:string;n:string;x:string;at:number}
const CAP=80, SETS=120, PER_IP=40, RAW_IP=80, KEEP=20, WELCOME=1200 // PER_IP: a party, office or phone network can share one address; more than that go to the next sky
/** Adds up the rooms. Lives in memory only: every busy room reports again within 20 seconds. */
export class Lobby extends DurableObject<Env>{
  private rooms=new Map<string,{c:number;at:number}>()
  async report(key:string,c:number):Promise<Record<string,number>>{
    const now=Date.now();if(c)this.rooms.set(key,{c,at:now});else this.rooms.delete(key)
    const o:Record<string,number>={};for(const [k,v] of this.rooms){if(now-v.at>50e3){this.rooms.delete(k);continue}const id=k.split(':')[0];o[id]=(o[id]??0)+v.c}
    await this.keep(key,o,now);return o}
  private seen=new Set<string>();private top:Record<string,number>={};private minute=0;private peaks?:Record<string,Peak>
  /** For replays: which skies existed, everyone's head count minute by minute, and each city's peak. */
  private async keep(key:string,o:Record<string,number>,now:number){try{
    if(!this.seen.has(key)){this.seen.add(key);await this.ctx.storage.put('sky:'+key,now)}
    const m=Math.floor(now/6e4);if(m!==this.minute){if(this.minute&&Object.keys(this.top).length)await this.ctx.storage.put('min:'+this.minute,this.top);this.minute=m;this.top={}}
    for(const k in o)this.top[k]=Math.max(this.top[k]??0,o[k])
    this.peaks??=await this.ctx.storage.get<Record<string,Peak>>('peaks')??{};let beat=false;const all={...o,world:Object.values(o).reduce((a,b)=>a+b,0)} as Record<string,number>
    for(const k in all)if(all[k]>(this.peaks[k]?.c??0)){this.peaks[k]={at:now,c:all[k]};beat=true}
    if(beat)await this.ctx.storage.put('peaks',this.peaks)}catch(e){console.error('keep',e)}}
  async history(){const s=this.ctx.storage,min=await s.list<Record<string,number>>({prefix:'min:'});return{peaks:await s.get('peaks')??{},skies:[...(await s.list({prefix:'sky:'})).keys()].map(k=>k.slice(4)),minutes:[...min].map(([k,v])=>({t:+k.slice(4)*6e4,...v}))}}
  /** Someone was turned away from a full sky: seat them in the busiest one with space, or open the next. */
  async seat(from:string):Promise<number>{
    const now=Date.now(),city=from.split(':')[0]+':';this.rooms.set(from,{c:CAP,at:now})
    let best='',most=-1;for(const [k,v] of this.rooms)if(k.startsWith(city)&&v.c<CAP-4&&v.c>most&&now-v.at<50e3){best=k;most=v.c}
    if(!best){let n=1;while(this.rooms.has(city+n)&&n<9999)n++;best=city+n;most=0}
    this.rooms.set(best,{c:most+1,at:now});return +best.split(':')[1]}}
export class Room extends DurableObject<Env>{
  constructor(ctx:DurableObjectState,env:Env){super(ctx,env);ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('p','q'))}
  private rec=new Recorder(this.ctx.storage,()=>this.people().length)
  async replay(from:number,to:number){return{...await this.rec.read(from,to),sets:[...(await this.ctx.storage.list<MidnightSet>({prefix:'set:'})).values()]}}
  private city=''
  private lobby(){return this.env.LOBBY.get(this.env.LOBBY.idFromName('world'))}
  private people(){return this.ctx.getWebSockets().filter(w=>w.readyState===1&&w.deserializeAttachment())}
  private all(m:object,skip?:WebSocket){const s=JSON.stringify(m);for(const w of this.people())if(w!==skip)try{w.send(s)}catch{}}
  async fetch(q:Request){
    const ip=await this.anon(q.headers.get('CF-Connecting-IP')??''),key=q.headers.get('x-room')!
    if(ip&&this.ctx.getWebSockets(ip).filter(w=>w.readyState===1).length>=RAW_IP)return new Response('Too many connections',{status:429})
    if(await this.ctx.storage.get('key')!==key)await this.ctx.storage.put('key',key)
    const [a,b]=Object.values(new WebSocketPair());this.ctx.acceptWebSocket(b,ip?[ip]:['local']);return new Response(null,{status:101,webSocket:a})}
  /** A salted hash, so addresses are never stored. Empty on a local test server. */
  private async anon(ip:string){if(!ip||ip==='127.0.0.1'||ip==='::1')return ''
    let salt=await this.ctx.storage.get<string>('salt');if(!salt){salt=crypto.randomUUID();await this.ctx.storage.put('salt',salt)}
    const h=new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(salt+ip)));return [...h.slice(0,8)].map(x=>x.toString(16).padStart(2,'0')).join('')}
  private async soon(ms:number){const t=await this.ctx.storage.getAlarm();if(t===null||t>Date.now()+ms)await this.ctx.storage.setAlarm(Date.now()+ms)}
  /** Tell the lobby how many are here, and pass the totals for every city back to this room. */
  async alarm(){const c=this.people().length,key=await this.ctx.storage.get<string>('key');if(!key)return
    try{this.all({t:'world',c:await this.lobby().report(key,c)})}catch(e){console.error('lobby',e)}
    if(c){await this.rec.crowd(c).catch(e=>console.error('crowd',e));try{await this.host(c)}catch(e){console.error('host',e)}await this.soon(20e3)}}
  /** The host bot. Its lines carry bot:1 so the page can label them, and they are never stored. */
  private bot(x:string){this.all({t:'say',id:crypto.randomUUID().slice(0,8),u:'host',n:hostName(this.city),x,at:Date.now(),bot:1})}
  private here(){return CITIES.find(c=>c.id===this.city)}
  private async host(people:number){if(this.env.CHAT!=='on')return;await this.where();const c=this.here();if(!c)return
    const now=Date.now(),b=await this.ctx.storage.get<{at:number;mark:number;x:string}>('bot')??{at:0,mark:0,x:''},chat=await this.ctx.storage.get<Line[]>('chat')??[]
    const l=hostLine(c,{now,people,lastTalk:chat.at(-1)?.at??0,lastBot:b.at,mark:b.mark,last:b.x});if(!l)return
    await this.ctx.storage.put('bot',{at:now,mark:l.mark??b.mark,x:l.x});this.bot(l.x)}
  private async where(){if(!this.city)this.city=(await this.ctx.storage.get<string>('key')??'').split(':')[0]}
  private replied=0;private answered=0
  private showing(c:{id:string}&Parameters<typeof midnight>[0],now:number){const s=showStart(now,midnight(c));return now>s-60e3&&now<s+SHOW_MS}
  private design(n:string,u:string,wait:number,x:number){const d=DESIGNS[Math.random()*DESIGNS.length|0],i=(n:number)=>Math.round((Math.random()*2-1)*n)
    const o={t:'go',r:{k:'draw' as const,a:d.a,b:d.b,x:x+i(12),h:62+i(14),z:70,s:Math.random()*1e9|0,p:d.p},n,u,at:Date.now()+RISE+wait};this.all(o);this.rec.shot(o)}
  /** In a small crowd the host answers a launch with one of its own now and then, so nobody plays alone. */
  private async answer(x:number){await this.where();const c=this.here(),now=Date.now();if(!c||now-this.answered<15e3||this.people().length>12||this.showing(c,now))return
    this.answered=now;this.design(hostName(c.id)+' (bot)','host',2300,x>0?-40:40)}
  async webSocketMessage(ws:WebSocket,raw:string|ArrayBuffer){
    if(typeof raw!=='string'||raw.length>12000)return ws.close(1009,'too big')
    let m:any;try{m=JSON.parse(raw)}catch{return}
    if(!m||typeof m!=='object')return
    let w=ws.deserializeAttachment() as Who|null;const now=Date.now()
    if(m.t==='hi'){
      if(w)return;if(typeof m.id!=='string'||m.id.length<16||m.id.length>64)return ws.close(1008,'bad hello')
      await this.where();const h=new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(m.id))),u=[...h.slice(0,6)].map(x=>x.toString(16).padStart(2,'0')).join('')
      const ip=this.ctx.getTags(ws)[0]??'local';const fresh:Who={u,ip:ip==='local'?u:ip,n:this.name(m.n),tok:4,last:now,mute:!!(await this.ctx.storage.get('mute:'+u)||(ip!=='local'&&await this.ctx.storage.get('mute:'+ip))),setAt:0,ct:3,cl:now,said:''}
      // checked last, with no waiting before the seat is taken, so a rush can't overfill the room
      const here=this.people();if(here.length>=CAP||(ip!=='local'&&here.filter(x=>(x.deserializeAttachment() as Who).ip===ip).length>=PER_IP)){
        let r:number|undefined;try{r=await this.lobby().seat((await this.ctx.storage.get<string>('key'))!)}catch(e){console.error('seat',e)}
        ws.send(JSON.stringify({t:'full',r}));return ws.close(1000,'full')}
      w=fresh;ws.serializeAttachment(w)
      const sets=[...(await this.ctx.storage.list<MidnightSet>({prefix:'set:'})).values()],c=this.people().length
      ws.send(JSON.stringify({t:'in',u,c,sets,chat:this.env.CHAT==='on'?await this.ctx.storage.get<Line[]>('chat')??[]:null}));this.all({t:'n',c},ws);if(!m.again)await this.welcome(w);return this.soon(1500)}
    if(!w)return
    if(m.t==='ping')return ws.send(JSON.stringify({t:'pong',c:+m.c||0,now}))
    if(m.t==='go'){
      w.tok=Math.min(4,w.tok+(now-w.last)/900);w.last=now
      if(w.tok<1){ws.serializeAttachment(w);return ws.send('{"t":"no","why":"Reloading. Try again in a second."}')}
      w.tok--;if(m.n!==undefined)w.n=this.name(m.n);ws.serializeAttachment(w)
      const r=parseRecipe(m.r);if(!r)return
      if(r.w&&rude(r.w))return ws.send('{"t":"no","why":"That word can\'t go in the sky. Try another."}')
      const o={t:'go',r,n:w.n,u:w.u,at:now+RISE+350};if(w.mute)return ws.send(JSON.stringify(o));this.all(o);this.rec.shot(o);return this.answer(r.x)}
    if(m.t==='say'&&this.env.CHAT==='on'){await this.where();
      const x=cleanText(m.x,120);if(!x)return
      w.ct=Math.min(3,w.ct+(now-w.cl)/2500);w.cl=now
      const no=(why:string)=>{ws.serializeAttachment(w);ws.send(JSON.stringify({t:'no',why,x}))}
      if(w.ct<1)return no('Slow down a little.')
      w.ct--;const why=chatProblem(x);if(why)return no(why)
      if(x.toLowerCase()===w.said)return no('You just said that.')
      w.said=x.toLowerCase();if(m.n!==undefined)w.n=this.name(m.n);ws.serializeAttachment(w)
      const l:Line={id:crypto.randomUUID().slice(0,8),u:w.u,n:w.n,x,at:now};if(w.mute)return ws.send(JSON.stringify({t:'say',...l}))
      this.all({t:'say',...l});this.rec.said();const c=this.here(),a=c&&now-this.replied>6e3?reply(c,x,now/1000):null;if(a){this.replied=now;setTimeout(()=>this.bot(a),1400)}
      return this.ctx.storage.put('chat',[...(await this.ctx.storage.get<Line[]>('chat')??[]),l].slice(-KEEP))}
    if(m.t==='set'){
      const shots=parseShots(m.shots);if(!shots||now-w.setAt<3000)return
      if(shots.some(s=>s.r.w&&rude(s.r.w)))return ws.send('{"t":"no","why":"That word can\'t go in the sky. Try another."}')
      w.setAt=now;w.n=this.name(m.n);ws.serializeAttachment(w);const key='set:'+w.u
      if(!(await this.ctx.storage.get(key))&&(await this.ctx.storage.list({prefix:'set:'})).size>=SETS)return ws.send('{"t":"no","why":"Midnight is full in this sky. You can still launch live."}')
      const s={u:w.u,n:w.n,shots};if(w.mute)return ws.send(JSON.stringify({t:'set',...s}))
      await this.ctx.storage.put(key,s);return this.all({t:'set',...s})}
    if(m.t==='rep'&&typeof m.u==='string'&&/^[0-9a-f]{12}$/.test(m.u)&&m.u!==w.u){
      const k='rep:'+m.u,by=new Set(await this.ctx.storage.get<string[]>(k)??[]);by.add(w.ip);await this.ctx.storage.put(k,[...by].slice(0,5))
      if(by.size>=3){await this.ctx.storage.put('mute:'+m.u,true);await this.ctx.storage.delete('set:'+m.u)
        for(const x of this.people()){const a=x.deserializeAttachment() as Who;if(a.u===m.u){a.mute=true;x.serializeAttachment(a);if(a.ip!==a.u)await this.ctx.storage.put('mute:'+a.ip,true)}}
        await this.ctx.storage.put('chat',(await this.ctx.storage.get<Line[]>('chat')??[]).filter(l=>l.u!==m.u));this.all({t:'gone',u:m.u})}}}
  private greeted=0
  /** One firework from the community's designs for each person who arrives, except while a show is on. */
  private async welcome(w:Who){const now=Date.now(),city=this.here();if(!city||w.mute||now-this.greeted<WELCOME)return
    if(this.showing(city,now))return
    this.greeted=now;this.design(w.n?`Welcome, ${w.n}`:'Welcome',w.u,2600,Math.round(Math.random()*70-35));if(this.env.CHAT==='on')setTimeout(()=>this.bot(welcomeLine(w.n?', '+w.n:'',now/1000)),4200)}
  private name(v:unknown){const n=cleanText(v,18);return !n||rude(n)?'':n}
  async webSocketClose(ws:WebSocket){const had=ws.deserializeAttachment();ws.serializeAttachment(null);try{ws.close(1000,'bye')}catch{};if(had){this.all({t:'n',c:this.people().length},ws);await this.soon(1500)}}
  async webSocketError(ws:WebSocket){return this.webSocketClose(ws)}}
/** The owner's download for making replay videos: tools/replay.mjs */
async function replay(q:Request,env:Env){if(!await owner(q,env.REPLAY_KEY))return new Response('Not found',{status:404})
  const u=new URL(q.url),sky=u.searchParams.get('sky'),no={headers:{'Cache-Control':'no-store'}}
  if(!sky)return Response.json(await env.LOBBY.get(env.LOBBY.idFromName('world')).history(),no)
  if(!/^[a-z]+:\d{1,4}$/.test(sky)||!CITIES.some(c=>c.id===sky.split(':')[0]))return new Response('No such sky',{status:400})
  return Response.json(await env.ROOM.get(env.ROOM.idFromName(sky)).replay(+(u.searchParams.get('from')??0)||0,+(u.searchParams.get('to')??0)||4e13),no)}
export default{async fetch(q:Request,env:Env,ctx:ExecutionContext){
  const path=new URL(q.url).pathname;if(path==='/api/bell')return bellApi(q,env);if(path.startsWith('/remind/'))return calendar(q)
  if(path==='/api/replay')return replay(q,env)
  if(path==='/api/card')return cardApi(q,env);if(path.startsWith('/c/'))return cardPage(q,env,ctx)
  const m=path.match(/^\/live\/([a-z]+)\/(\d{1,4})$/)
  if(!m)return env.ASSETS.fetch(q)
  if(q.headers.get('Upgrade')!=='websocket')return new Response('Expected a websocket',{status:426})
  const o=q.headers.get('Origin');if(o&&new URL(o).host!==new URL(q.url).host)return new Response('Wrong origin',{status:403})
  if(!CITIES.some(c=>c.id===m[1]))return new Response('No such city',{status:404})
  const key=m[1]+':'+ +m[2],h=new Headers(q.headers);h.set('x-room',key);return env.ROOM.get(env.ROOM.idFromName(key)).fetch(new Request(q,{headers:h}))}} satisfies ExportedHandler<Env>
