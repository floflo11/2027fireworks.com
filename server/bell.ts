// "Notify me 5 minutes before midnight": web push with no message body, so there is nothing to encrypt and
// nothing personal is kept. We hold one push address per request and delete it once it has rung.
import {DurableObject} from 'cloudflare:workers'
import {CITIES,midnight} from '../src/cities'
export interface BellEnv{BELL:DurableObjectNamespace<Bell>;VAPID_KEY?:string;BELL_TEST?:string}
export const EARLY=300e3, SHARDS=16
const BATCH=40,FULL=20000,SITE='https://2027fireworks.com' // 40 a time stays inside the free plan's 50 requests per run
// Only the browsers' own push services, so this can't be used to call other sites
const PUSH=/^(fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|([a-z0-9-]+\.)*push\.apple\.com|([a-z0-9-]+\.)*notify\.windows\.com)$/
export const pushHost=(s:unknown)=>{if(typeof s!=='string'||s.length>1000)return null;try{const u=new URL(s);return u.protocol==='https:'&&!u.port&&!u.username&&PUSH.test(u.hostname)?u.origin:null}catch{return null}}
const b64=(b:ArrayBuffer|Uint8Array)=>btoa(String.fromCharCode(...new Uint8Array(b as ArrayBuffer))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'')
const text=(o:object)=>b64(new TextEncoder().encode(JSON.stringify(o)))
const jwk=(e:BellEnv)=>JSON.parse(e.VAPID_KEY!) as {kty:string;crv:string;x:string;y:string;d:string}
export function publicKey(e:BellEnv){if(!e.VAPID_KEY)return null;const k=jwk(e),d=(s:string)=>Uint8Array.from(atob(s.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0));const o=new Uint8Array(65);o[0]=4;o.set(d(k.x),1);o.set(d(k.y),33);return b64(o)}
async function pass(e:BellEnv,aud:string){const {kty,crv,x,y,d}=jwk(e),key=await crypto.subtle.importKey('jwk',{kty,crv,x,y,d},{name:'ECDSA',namedCurve:'P-256'},false,['sign'])
  const s=text({typ:'JWT',alg:'ES256'})+'.'+text({aud,exp:Math.floor(Date.now()/1000)+3600,sub:SITE});return s+'.'+b64(await crypto.subtle.sign({name:'ECDSA',hash:'SHA-256'},key,new TextEncoder().encode(s)))}
const id=async(s:string)=>[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(s))).slice(0,12)].map(x=>x.toString(16).padStart(2,'0')).join('')
export class Bell extends DurableObject<BellEnv>{
  async add(at:number,end:string){const k='s:'+await id(end)
    if(!(await this.ctx.storage.get(k))){const n=await this.ctx.storage.get<number>('n')??0;if(n>=FULL)return false;await this.ctx.storage.put({[k]:{e:end,n:0},n:n+1})}
    await this.ctx.storage.put('at',at);const a=await this.ctx.storage.getAlarm();if(a===null)await this.ctx.storage.setAlarm(at);return true}
  async drop(end:string){return this.ctx.storage.delete('s:'+await id(end))}
  async alarm(){const at=await this.ctx.storage.get<number>('at')??0,late=Date.now()>at+EARLY,list=await this.ctx.storage.list<{e:string;n:number}>({prefix:'s:',limit:BATCH});if(!list.size)return
    // too late to be useful: clear up instead of ringing after midnight
    if(late){await this.ctx.storage.delete([...list.keys()]);return this.ctx.storage.setAlarm(Date.now()+20)}
    const passes=new Map<string,string>();for(const v of list.values()){const o=new URL(v.e).origin;if(!passes.has(o))passes.set(o,await pass(this.env,o))}
    let wait=20;await Promise.all([...list].map(async([k,v])=>{let ok=false
      try{const r=await fetch(v.e,{method:'POST',headers:{Authorization:`vapid t=${passes.get(new URL(v.e).origin)}, k=${publicKey(this.env)}`,TTL:'300',Urgency:'high','Content-Length':'0'}});ok=r.ok||(r.status<500&&r.status!==429);if(!r.ok)console.error('push',new URL(v.e).host,r.status)}catch(e){console.error('push',e)}
      if(ok||v.n>=2)await this.ctx.storage.delete(k);else{wait=4000;await this.ctx.storage.put(k,{e:v.e,n:v.n+1})}}))
    await this.ctx.storage.setAlarm(Date.now()+wait)}}
const say=(o:object,status=200)=>Response.json(o,{status,headers:{'Cache-Control':'no-store'}})
export async function bellApi(q:Request,env:BellEnv){
  const k=publicKey(env);if(q.method==='GET')return say({k})
  if(q.method!=='POST'&&q.method!=='DELETE')return say({why:'Not allowed'},405)
  const o=q.headers.get('Origin');if(!o||new URL(o).host!==new URL(q.url).host)return say({why:'Wrong origin'},403)
  if(!k)return say({why:'Notifications are not set up yet.'},503)
  const raw=await q.text();if(raw.length>1500)return say({why:'Too big'},413)
  let m:any;try{m=JSON.parse(raw)}catch{return say({why:'Bad request'},400)}
  const c=CITIES.find(c=>c.id===m?.city);if(!c||!pushHost(m.end))return say({why:'Bad request'},400)
  const at=env.BELL_TEST?Date.now()+4000:midnight(c)-EARLY;if(at<Date.now())return say({why:'Midnight is less than 5 minutes away. Stay here!'},409)
  const bell=env.BELL.get(env.BELL.idFromName(c.id+':'+parseInt((await id(m.end)).slice(0,6),16)%SHARDS))
  if(q.method==='DELETE'){await bell.drop(m.end);return say({ok:true})}
  return await bell.add(at,m.end)?say({ok:true}):say({why:'The list is full. Use a calendar reminder instead.'},503)}
/** /remind/<city>.ics?sky=0 */
export function calendar(q:Request){const u=new URL(q.url),c=CITIES.find(c=>`/remind/${c.id}.ics`===u.pathname);if(!c)return new Response('No such city',{status:404})
  const t=(ms:number)=>new Date(ms).toISOString().replace(/[-:]|\.\d+/g,''),m=midnight(c),sky=Math.min(9999,Math.abs(parseInt(u.searchParams.get('sky')??'')||0)),link=`${SITE}/${c.id}?sky=${sky}`
  const b=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//2027fireworks.com//EN','METHOD:PUBLISH','BEGIN:VEVENT',`UID:${c.id}-2027@2027fireworks.com`,`DTSTAMP:${t(Date.now())}`,`DTSTART:${t(m-EARLY)}`,`DTEND:${t(m+EARLY)}`,`SUMMARY:Midnight in ${c.name}: 2027fireworks.com`,`DESCRIPTION:The countdown starts now. ${link}`,`URL:${link}`,'BEGIN:VALARM','ACTION:DISPLAY',`DESCRIPTION:5 minutes to midnight in ${c.name}`,'TRIGGER:PT0M','END:VALARM','END:VEVENT','END:VCALENDAR','']
  return new Response(b.join('\r\n'),{headers:{'Content-Type':'text/calendar; charset=utf-8','Content-Disposition':`inline; filename="${c.id}-midnight.ics"`,'Cache-Control':'no-store'}})}
