// New year cards: a page of its own for each one, so WhatsApp, iMessage and others show that card's own picture.
import {DurableObject} from 'cloudflare:workers'
import {CITIES} from '../src/cities'
import {cardPicture,parseCard,WIDE,HIGH,HEAVIEST,type CardData} from './cardcheck'
import {owner} from './record'
export interface CardEnv{CARD:DurableObjectNamespace<Card>;ASSETS:Fetcher;REPLAY_KEY?:string}
const KEEP=30*864e5,PER_DAY=300 // a phone network can share one address
/** One object holds one card and deletes itself after 30 days. The same class counts cards per address per day. */
export class Card extends DurableObject<CardEnv>{
  async save(d:CardData,img:ArrayBuffer){await this.ctx.storage.put({d,img});await this.ctx.storage.setAlarm(Date.now()+KEEP)}
  async data(){return await this.ctx.storage.get<CardData>('d')??null}
  async image(){return await this.ctx.storage.get<ArrayBuffer>('img')??null}
  async drop(){await this.ctx.storage.deleteAll()}
  async count(){const n=(await this.ctx.storage.get<number>('n')??0)+1;if(n>PER_DAY)return false;await this.ctx.storage.put('n',n);if(n===1)await this.ctx.storage.setAlarm(Date.now()+864e5);return true}
  async alarm(){await this.ctx.storage.deleteAll()}
}
/** Links always go out as https, except on a developer's own machine. */
const home=(u:URL)=>/^(localhost|127\.)/.test(u.hostname)?u.origin:'https://'+u.host
const ID=/^\/c\/([\w-]{16})(\.jpg)?$/,no=(s:string,status=400)=>new Response(s,{status,headers:{'Cache-Control':'no-store'}})
export async function cardApi(q:Request,env:CardEnv):Promise<Response>{
  const u=new URL(q.url),at=(id:string)=>env.CARD.get(env.CARD.idFromName('card:'+id))
  if(q.method==='DELETE'){const id=u.searchParams.get('id')??'';if(!await owner(q,env.REPLAY_KEY))return no('Not found',404);await at(id).drop();return no('Deleted',200)}
  if(q.method!=='POST')return no('Use POST',405)
  const o=q.headers.get('Origin');if(!o||new URL(o).host!==u.host)return no('Wrong origin',403)
  if(+(q.headers.get('Content-Length')??1e9)>HEAVIEST+8e3)return no('That picture is too big.',413)
  const b=new Uint8Array(await q.arrayBuffer());if(b.length<8||b.length>HEAVIEST+8e3)return no('That card could not be read. Please try again.')
  const n=b[0]<<8|b[1];let v:any;try{v=JSON.parse(new TextDecoder().decode(b.subarray(2,2+n)))}catch{return no('That card could not be read. Please try again.')}
  const d=parseCard(v);if(typeof d==='string')return no(d)
  const img=b.slice(2+n);if(!cardPicture(img))return no('That picture could not be read. Please try again.')
  const day=Math.floor(Date.now()/864e5),ip=q.headers.get('CF-Connecting-IP')??'local'
  const h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(day+ip)))].slice(0,12).join('.')
  if(!await env.CARD.get(env.CARD.idFromName('day:'+h)).count())return no('That\'s a lot of cards for one day. Please try again tomorrow.',429)
  const id=btoa(String.fromCharCode(...crypto.getRandomValues(new Uint8Array(12)))).replace(/\+/g,'-').replace(/\//g,'_')
  await at(id).save(d,img.buffer as ArrayBuffer);return Response.json({url:`${home(u)}/c/${id}`},{headers:{'Cache-Control':'no-store'}})}
export async function cardPage(q:Request,env:CardEnv,ctx:ExecutionContext):Promise<Response>{
  const u=new URL(q.url),m=u.pathname.match(ID),away=()=>Response.redirect(home(u)+'/',302);if(!m)return away();const card=env.CARD.get(env.CARD.idFromName('card:'+m[1]))
  if(m[2]){const c=(caches as unknown as {default:Cache}).default,key=new Request(u.origin+u.pathname),hit=await c.match(key);if(hit)return hit
    const img=await card.image();if(!img)return no('No such card',404)
    const r=new Response(img,{headers:{'Content-Type':'image/jpeg','Cache-Control':'public, max-age=86400','X-Content-Type-Options':'nosniff','X-Robots-Tag':'noindex'}});ctx.waitUntil(c.put(key,r.clone()));return r}
  const d=await card.data();if(!d)return away()
  const name=CITIES.find(c=>c.id===d.city)!.name,title=`Happy New Year${d.to?`, ${d.to}`:''}! ${d.from||'A friend'} lit a firework for you`,line=d.x||`Open it over ${name}, then send one back.`
  const set=(attr:string,v:string)=>({element(e:Element){e.setAttribute(attr,v)}})
  const page=await env.ASSETS.fetch(new Request(u.origin+'/'))
  const out=new HTMLRewriter().on('title',{element(e){e.setInnerContent(title)}}).on('meta[property="og:title"]',set('content',title)).on('meta[property="og:description"]',set('content',line)).on('meta[name="description"]',set('content',line))
    .on('meta[property="og:url"]',set('content',home(u)+u.pathname)).on('link[rel="canonical"]',{element(e){e.remove()}}).on('meta[property="og:image"]',{element(e){e.setAttribute('content',`${home(u)}${u.pathname}.jpg`);e.after(`<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="${WIDE}"><meta property="og:image:height" content="${HIGH}"><meta name="robots" content="noindex">`,{html:true})}})
    .on('body',{element(e){e.prepend(`<script type="application/json" id="card">${JSON.stringify(d).replace(/</g,'\\u003c')}</script>`,{html:true})}}).transform(page)
  const h=new Headers(out.headers);h.set('Cache-Control','no-store');h.delete('ETag');h.set('X-Robots-Tag','noindex');return new Response(out.body,{status:200,headers:h})}
