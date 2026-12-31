// Text rules for names, sky words and chat. Matches whole words, so "crisis", "ashita" and "suspicious" are fine.
const STEMS='fuck|fuk|fck|motherfuck|shit|bullshit|cunt|nigger|nigga|niga|fag|faggot|fagot|kike|chink|gook|spic|wetback|paki|raghead|tranny|trany|retard|rape|raping|rapist|porn|penis|vagina|dick|dickhead|cock|cocksuck|pussy|pusy|whore|slut|bitch|nazi|hitler|heil|kkk|isis|kys|pedo|pedophile|blowjob|cum|dildo|jerkoff|wank|twat|asshole|puta|puto|mierda|pendejo|maricon|merde|putain|salope|connard|encule|fotze|hure|arschloch|scheisse|blyat|cyka|suka|pizda|хуй|пизд|блять|сука|ебать|كس|شرموط|قحبة'.split('|')
const WHOLE=new Set('kkk fag spic paki rape cum dick cock hure suka puta puto isis kys heil gook wank twat fck fuk pedo niga pusy trany كس'.split(' '))
const ANY=['fuck','nigger','nigga','faggot','hitler','1488','操你','傻逼','傻屄','肏','屄','鸡巴','雞巴','妈逼','媽逼','草泥马','去死','支那','死ね','殺す','くたばれ','씨발','병신']
const PHRASE=/\b(kill (yo)?ur ?self|kill (you|him|her|them) all|go die|gas the|send nudes|heil hitler|white power|(shoot|bomb) (up )?the)\b/
const LEET:Record<string,string>={'0':'o','1':'i','3':'e','4':'a','5':'s','7':'t','@':'a','$':'s','!':'i'}, LOOK:Record<string,string>={'а':'a','е':'e','о':'o','с':'c','р':'p','х':'x','у':'y','і':'i','к':'k','ѕ':'s'}
const one=(s:string)=>s.replace(/(.)\1+/gu,'$1'), STEM1=STEMS.map(one)
const bad=(t:string)=>{for(const f of [t,one(t)])for(let i=0;i<STEMS.length;i++){const s=f===t?STEMS[i]:STEM1[i];if(s.length<2)continue;if(WHOLE.has(STEMS[i])?(f===s||f===s+'s'):f.startsWith(s))return true}return false}
export function rude(raw:string){
  let s=raw.normalize('NFKD').replace(/\p{M}/gu,'').toLowerCase()
  s=s.replace(/[\p{L}]+/gu,w=>/[a-z]/.test(w)&&/[а-яіѕ]/.test(w)?w.replace(/./gu,c=>LOOK[c]??c):w)
  const leet=s.replace(/\S+/g,w=>/\p{L}/u.test(w)?w.replace(/!+$/,'').replace(/[013457@$!]/g,c=>LEET[c]??c):w)
  if(ANY.some(w=>s.includes(w)||leet.includes(w))||PHRASE.test(leet.replace(/[^\p{L}\s]/gu,'')))return true
  const words=leet.split(/[^\p{L}]+/u).filter(Boolean);if(words.some(bad))return true
  // f u c k, f.u.c.k, f*ck-style splitting
  let run='';for(const w of [...words,'--']){if([...w].length===1)run+=w;else{if(run.length>2&&STEMS.some(b=>b.length>2&&(run.includes(b)||one(run).includes(one(b)))))return true;run=''}}
  return leet.split(/\s+/).some(w=>/^\p{L}+[.*_\-|+]+\p{L}/u.test(w)&&bad(w.replace(/[^\p{L}]/gu,'')))}
const LINK=/https?:|www\.|\S+@\S+\.\S+|(^|\s|\()[\w-]+(\.[\w-]+)*\s?(\.|\(dot\)|\[dot\])\s?(com|net|org|io|co|ru|cn|xyz|gg|me|ly|tv|app|dev|info|biz|top|site|online|shop|link|club|live|vip|cc|tk|to|ai|us|uk|de|fr|in|jp)(\/|\b)|t\.me|discord|onlyfans|telegram|whats?app/i
export function chatProblem(s:string):string|null{
  if(LINK.test(s))return 'Links and contact details aren\'t allowed in chat.'
  const n=s.match(/\+?\d[\d ().\-]{7,}\d/g)?.some(m=>m.replace(/\D/g,'').length>=9&&m.split(/\D+/).some(g=>g.length>2))
  if(n)return 'Phone numbers aren\'t allowed in chat.'
  if(rude(s))return 'That message was blocked. Keep it friendly.'
  return null}
