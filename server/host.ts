// The host: one friendly animal per city, run by us and always labelled "bot". It is never counted as a person.
import {CITIES,midnight,type City} from '../src/cities'
import {ANIMALS} from '../src/cute'
export const hostName=(city:string)=>ANIMALS[city]?.[0]??'Host'
const pick=<T>(l:T[],n:number)=>l[Math.abs(Math.floor(n))%l.length]
const span=(ms:number)=>{const m=Math.round(ms/6e4);return m<60?`${m} minute${m===1?'':'s'}`:m%60<8||m>=600?`${Math.round(m/60)} hour${Math.round(m/60)===1?'':'s'}`:`${Math.floor(m/60)}h ${m%60}m`}
export const welcomeLine=(name:string,n:number)=>pick([`Welcome${name}! Pick a shape and tap Launch.`,`Hello${name}! That firework was for you.`,`Glad you made it${name}. Tap the sky to light one.`],n)
/** Moments worth calling out, most urgent first. Each is said once. */
const MARKS=[[1,'One minute! Get your finger on Launch.'],[2,'Two minutes to go. Everyone here?'],[5,'Five minutes to midnight. Call your friends over!'],[10,'Ten minutes to midnight.'],[30,'Half an hour to midnight. Plan your fireworks for the show!'],[60,'One hour to midnight.']] as const
export interface Mood{now:number;people:number;lastTalk:number;lastBot:number;mark:number;last:string}
/** What the host says next, if anything. Called about every 20 seconds while people are here. */
export function hostLine(c:City,m:Mood):{x:string;mark?:number}|null{
  const left=midnight(c)-m.now
  if(left>0)for(const [min,x] of MARKS)if(left<=min*6e4&&left>min*6e4-45e3&&m.mark!==min)return{x,mark:min}
  if(left<9e4&&left>-3e5)return null // the countdown and the show speak for themselves
  const other=CITIES.find(o=>o.id!==c.id&&m.now>=midnight(o)&&m.now<midnight(o)+6e4);if(other){const x=`It's midnight in ${other.name}! ${other.hello}!`;if(x!==m.last)return{x}}
  if(m.now-m.lastBot<9e4||m.now-m.lastTalk<4e4)return null
  const n=CITIES.find(o=>o.id!==c.id&&midnight(o)>m.now),tips=['Tap anywhere in the sky to choose where your firework opens.','Pick Draw and sketch anything. The sky will copy it.','Pick Word to write a name in fireworks.','Two colours? Tap one, then the other.','Hold your finger on the sky for a bigger burst.',`In ${c.name} we say: ${c.hello}!`]
  if(left>6e5)tips.push('Tap Remind me and I\'ll ring you 5 minutes before midnight.','Plan for midnight adds your fireworks to the big show.',`Midnight here is in ${span(left)}.`)
  if(n)tips.push(`Next midnight elsewhere: ${n.name}, in ${span(midnight(n)-m.now)}.`);if(m.people>2)tips.push(`${m.people} of you under this sky right now. Say hello!`)
  const x=pick(tips,m.now/9e4);return x===m.last?null:{x}}
/** Simple, fixed replies. Nothing a person types is ever repeated back. */
export function reply(c:City,x:string,n:number):string|null{const t=x.toLowerCase()
  if(/happy new year|new year|新年|明けまして|あけまして|새해|bonne ann|feliz a|frohes|buon anno|yeni y/.test(t)||t.includes(c.hello.toLowerCase()))return pick([`${c.hello}!`,'Happy new year to you too!','May 2027 be kind to you!'],n)
  if(/\b(bot|robot|real person|human)\b/.test(t))return `I'm a bot, the host here. Everyone without the bot label is a real person.`
  if(/^(hi+|hello+|hey+|hola|bonjour|ciao|namaste|你好|こんにちは|안녕.*)\b|^(你好|こんにちは|안녕)/.test(t))return pick(['Hello! Welcome to the party.','Hey there! Light one up.','Hi! So happy you\'re here.'],n)
  if(/\bhow\b.*\?|\bwhat do\b|\bhelp\b/.test(t))return 'Pick a shape and two colours, then tap Launch or tap the sky.'
  return null}
