// The two pictures of a card, both taken from the real scene: a wide one for link previews, a tall one with a QR code for apps that don't preview links.
import qrcode from 'qrcode-generator'
import type {World} from './world'; import type {Recipe} from './recipe'
export interface CardData{city:string;sky:number;r:Recipe;to:string;from:string;x:string}
const INK='#f8ecd6',GOLD='#ffd9a0',TITLE='Federo, "PingFang SC", "Hiragino Sans", "Noto Sans CJK SC", serif',TEXT='"Familjen Grotesk Variable", "PingFang SC", "Hiragino Sans", "Noto Sans CJK SC", sans-serif'
function board(w:number,h:number){const c=document.createElement('canvas');c.width=w;c.height=h;return[c,c.getContext('2d')!] as const}
/** Shrinks the type until the words fit. */
function fit(x:CanvasRenderingContext2D,s:string,size:number,face:string,max:number){for(;size>18;size-=2){x.font=`${size}px ${face}`;if(x.measureText(s).width<=max)break}return size}
const blob=(c:HTMLCanvasElement,q:number)=>new Promise<Blob>((ok,no)=>c.toBlob(b=>b?ok(b):no(new Error('The picture could not be made.')),'image/jpeg',q))
export async function wide(w:World,d:CardData,city:string){await document.fonts.load('60px Federo');const [c,x]=board(1200,630);x.drawImage(w.snap(d.r,1440,756),120,96,1200,630,0,0,1200,630) // closer in, so the drawing reads at chat size
  x.shadowColor='#060a1c';x.shadowBlur=16;x.fillStyle=INK;const a='Happy New Year',b=d.to;fit(x,a,58,TITLE,400);x.fillText(a,40,80);if(b){fit(x,b,58,TITLE,360);x.fillText(b,40,146)}
  x.fillStyle=GOLD;fit(x,`from ${d.from}`,28,TEXT,330);x.fillText(`from ${d.from}`,40,b?192:126)
  x.textAlign='right';x.fillStyle=INK;x.font=`30px ${TITLE}`;x.fillText('2027 Fireworks',1160,66);x.fillStyle=GOLD;x.font=`24px ${TEXT}`;x.fillText(city,1160,98)
  for(const q of [.85,.76,.66,.5,.35]){const b=await blob(c,q);if(b.size<17e4||q===.35)return b}throw new Error('The picture could not be made.')}
export async function tall(w:World,d:CardData,city:string,url:string){const [c,x]=board(1080,1440);x.fillStyle='#0a1030';x.fillRect(0,0,1080,1440);x.drawImage(w.snap(d.r,1080,1040),0,0)
  x.shadowColor='#060a1c';x.shadowBlur=16;x.fillStyle=INK;const t=`Happy New Year${d.to?`, ${d.to}`:''}`;fit(x,t,78,TITLE,980);x.fillText(t,50,108);x.fillStyle=GOLD;x.font=`32px ${TEXT}`;x.fillText(city,52,158);x.shadowBlur=0
  x.fillStyle='#d6a45c';x.fillRect(0,1040,1080,5)
  // words on the left, wrapped by measure so Chinese and Japanese break anywhere
  x.fillStyle=INK;x.font=`38px ${TEXT}`;let row='',y=1116;const rows:string[]=[];for(const word of (d.x||'I lit a firework for you.').match(/[\p{sc=Han}\p{sc=Hiragana}\p{sc=Katakana}]|[^\s\p{sc=Han}\p{sc=Hiragana}\p{sc=Katakana}]+\s*|\s+/gu)??[]){if(row&&x.measureText(row+word).width>650){rows.push(row);row=''}row+=word}rows.push(row)
  for(const s of rows.slice(0,5)){x.fillText(s,50,y,650);y+=50}
  x.fillStyle=GOLD;x.font=`32px ${TEXT}`;x.fillText(`from ${d.from}`,50,1392,650)
  const q=qrcode(0,'M');q.addData(url);q.make();const n=q.getModuleCount(),k=Math.floor(270/(n+4)),side=k*(n+4),X=1030-side,Y=1084;x.fillStyle='#fff';x.fillRect(X,Y,side,side);x.fillStyle='#060a1c';for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(q.isDark(i,j))x.fillRect(X+(j+2)*k,Y+(i+2)*k,k,k)
  x.textAlign='center';x.fillStyle=INK;x.font=`25px ${TEXT}`;x.fillText('Scan to set it off',X+side/2,Y+side+40);return blob(c,.9)}
export async function send(d:CardData,img:Blob):Promise<string>{const j=new TextEncoder().encode(JSON.stringify(d)),r=await fetch('/api/card',{method:'POST',body:new Blob([new Uint8Array([j.length>>8,j.length&255]),j,img])});if(!r.ok)throw new Error(r.status<500?await r.text():'The card could not be sent. Please try again.');return(await r.json() as {url:string}).url}
/** The card this page was opened with, if any. The server has already checked it. */
export function opened():CardData|null{const e=document.querySelector('#card');if(!e)return null;try{return JSON.parse(e.textContent!)}catch{return null}}
