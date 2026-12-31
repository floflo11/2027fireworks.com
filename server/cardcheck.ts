// What a card may contain. Kept apart from the storage so it can be tested on its own.
import {parseRecipe,cleanText,type Recipe} from '../src/recipe'
import {CITIES} from '../src/cities'
import {rude,chatProblem} from './words'
export interface CardData{city:string;sky:number;r:Recipe;to:string;from:string;x:string}
export const WIDE=1200,HIGH=630,HEAVIEST=250e3
/** Only a real JPEG of exactly the card's size gets in. */
export function cardPicture(b:Uint8Array){const n=b.length;if(n<200||n>HEAVIEST||b[0]!==0xff||b[1]!==0xd8||b[n-2]!==0xff||b[n-1]!==0xd9)return false
  for(let i=2;i+9<n;){if(b[i]!==0xff)return false;const m=b[i+1],len=b[i+2]<<8|b[i+3];if(m>=0xc0&&m<=0xc3)return(b[i+5]<<8|b[i+6])===HIGH&&(b[i+7]<<8|b[i+8])===WIDE;if(m===0xda||len<2)return false;i+=2+len}
  return false}
export function parseCard(v:any):CardData|string{
  const r=parseRecipe(v?.r);if(!r||!CITIES.some(c=>c.id===v.city&&c.ready))return'That card could not be read. Please try again.'
  const to=cleanText(v.to,18),from=cleanText(v.from,18),x=cleanText(v.x,140),sky=Number.isInteger(v.sky)&&v.sky>=0&&v.sky<=9999?v.sky:0
  if([to,from,r.w??''].some(s=>s&&(rude(s)||chatProblem(s))))return'Please choose a different name or word.'
  const p=x?chatProblem(x):null;if(p)return p
  return{city:v.city,sky,r,to,from,x}}
