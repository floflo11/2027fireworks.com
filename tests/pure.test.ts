import {ANIMALS,MOODS,cuteName} from '../src/cute'
import {expect,test} from 'vitest'
import {parseRecipe,parseShots,cleanText} from '../src/recipe'
import {CITIES,midnight,guess} from '../src/cities'
import {AULD} from '../src/score'; import {cues,showStart,inShow,SHOW_MS} from '../src/show'
import {rude,chatProblem} from '../server/words'
const ok={k:'peony',a:1,b:2,x:0,h:50,z:50,s:1}
test('recipes are clamped and bad ones refused',()=>{
  expect(parseRecipe({...ok,x:9999,evil:1})).toEqual({...ok,x:100})
  for(const b of [null,{},{...ok,k:'x'},{...ok,a:NaN},{...ok,k:'word',w:' '},{...ok,k:'draw',p:[[1,2,3]]},{...ok,k:'draw',p:[Array(400).fill(0)]}])expect(parseRecipe(b)).toBeNull()
  expect(parseShots(Array(9).fill({d:0,r:ok}))).toBeNull(); expect(cleanText('新年快乐\u202e!',10)).toBe('新年快乐!')})
test('midnights match the real time zone data',()=>{for(const c of CITIES){const f=new Intl.DateTimeFormat('en-GB',{timeZone:c.tz,dateStyle:'short',timeStyle:'medium'}).format(midnight(c));expect(f).toBe('01/01/2027, 00:00:00')}})
test('guess picks a ready city',()=>expect(guess(-8).ready).toBe(true))
test('guess prefers the visitor\'s own zone, then the same part of the world',()=>{const g=(o:number,z:string)=>guess(o,z).id
  expect(g(8,'Asia/Singapore')).toBe('singapore');expect(g(5.5,'Asia/Calcutta')).toBe('mumbai');expect(g(2,'Africa/Johannesburg')).toBe('cairo');expect(g(1,'Europe/Berlin')).toBe('paris')
  expect(g(-5,'America/New_York')).toBe('newyork');expect(g(-6,'America/Mexico_City')).toBe('chicago');expect(g(-10,'Pacific/Honolulu')).toBe('sanfrancisco')})
test('cities are in midnight order',()=>{for(let i=1;i<CITIES.length;i++)expect(midnight(CITIES[i])).toBeGreaterThanOrEqual(midnight(CITIES[i-1]))})
test('every client gets the same cues however it slices time',()=>{const t0=midnight(CITIES[0]),sets=[{u:'b',n:'B',shots:[{d:100,r:ok as any}]},{u:'a',n:'A',shots:[{d:0,r:ok as any}]}]
  const one=cues('sydney',t0,sets,t0-30e3,t0+240e3);const many=[];for(let t=t0-30e3;t<t0+240e3;t+=16)many.push(...cues('sydney',t0,[...sets].reverse(),t,Math.min(t+16,t0+240e3)))
  const k=(c:any)=>c.at+c.r.k+c.r.s+c.r.x;expect(many.map(k).sort()).toEqual(one.map(k).sort());expect(one.filter(c=>c.r.w==='2027').length).toBe(1);for(const u of ['a','b']){const at=one.filter(c=>c.u===u).map(c=>c.at-t0);expect(at.some(t=>t<-10e3)).toBe(true);expect(at.some(t=>t>=-8e3&&t<-7e3)).toBe(true);expect(at.some(t=>t>0)).toBe(true)}
  // it only ever gets busier on the way to midnight, and ends in a barrage
  const per=[8,6,4,2,0].map(n=>one.filter(c=>c.at>=t0-(n+2)*1000&&c.at<t0-n*1000).length);expect([...per].sort((a,b)=>a-b)).toEqual(per);expect(per[4]).toBeGreaterThan(18)
  expect(one.filter(c=>c.at===t0&&c.r.k!=='word').length).toBeGreaterThan(5)})
test('your own set always makes the countdown, however big the crowd',()=>{const t0=midnight(CITIES[0]),sets=Array.from({length:120},(_,i)=>({u:'u'+String(i).padStart(3,'0'),n:'N',shots:Array.from({length:8},(_,d)=>({d:d*1000,r:ok as any}))}))
  const mine=cues('sydney',t0,sets,t0-8001,t0,'u099').filter(c=>c.u==='u099');expect(mine.length).toBe(8);expect(cues('sydney',t0,sets,t0-8001,t0).filter(c=>c.n).length).toBeLessThan(32)})
test('show replays every ten minutes after midnight',()=>{const t0=1e12;expect(showStart(t0-5,t0)).toBe(t0);expect(showStart(t0+SHOW_MS+1,t0)).toBe(t0+600e3);expect(inShow(t0+400e3,t0)).toBe(false);expect(inShow(t0+595e3,t0)).toBe(true)})
test('word filter',()=>{
  for(const w of ['fuck','F.U.C.K','sh1t','fuuuck','f u c k you','you b!tch','fuсk','n1gger','傻逼','kill yourself','f*ck'.replace('*','u'),'sh.it','B I T C H'])expect(rude(w),w).toBe(true)
  for(const w of ['Happy 2027','I love NY','spicy','新年快乐','Hancock','crisis','ashita','suspicious','as hit songs go','88','cocktails!','torpedo','I am so happy','a b c d','Document','Dickens','grape','10 9 8 7 6 5 4 3 2 1','С Новым годом','كل عام وأنتم بخير','あけましておめでとう','Scunthorpe','Kookaburra','kiss','kitten','Kangaroo','Kelly','happy','coffee','Hanna'])expect(rude(w),w).toBe(false)})
test('chat blocks links and contact details, not celebrations',()=>{
  for(const w of ['go to evil.com','https://x.y','evil .com/a','me@mail.com','call 415 555 0134','join my discord','+44 7700 900123'])expect(chatProblem(w),w).not.toBeNull()
  for(const w of ['10 9 8 7 6 5 4 3 2 1','2026... 2027!','Happy new year from Tokyo!!','so pretty.I love it','wow...amazing','新年快乐 88'])expect(chatProblem(w),w).toBeNull()})
test('every default name fits, passes the filter and stays put',()=>{
  for(const c of CITIES){expect(ANIMALS[c.id]?.length,c.id).toBe(8);for(const m of MOODS)for(const a of ANIMALS[c.id]){const n=m+' '+a;expect(n.length,n).toBeLessThanOrEqual(18);expect(rude(n),n).toBe(false)}}
  expect(cuteName('sydney','abc')).toBe(cuteName('sydney','abc'))
  const seen=new Set(Array.from({length:500},(_,i)=>cuteName('sydney','person-'+i)));expect(seen.size).toBeGreaterThan(50)})

import {SPOTS,nearest} from '../src/map'
test('the map knows every city and finds the closest one, across the date line too',()=>{for(const c of CITIES)expect(SPOTS[c.id],c.id).toBeTruthy()
  expect(nearest(52.5,13.4)).toBe('paris');expect(nearest(-13.8,-171.8)).toBe('auckland');expect(nearest(-34.6,-58.4)).toBe('rio');expect(nearest(28.6,77.2)).toBe('mumbai');expect(nearest(19.4,-99.1)).toBe('chicago')})
import {existsSync,statSync} from 'fs'
test('every open city has its model, small enough for a phone, and a proper credit',()=>{for(const c of CITIES.filter(c=>c.ready)){for(const e of ['glb','webp']){const f=`public/cities/${c.id}.${e}`;expect(existsSync(f),f).toBe(true);expect(statSync(f).size,f).toBeLessThan(2.1e6)}
  if(c.by)expect(c.by).toMatch(/^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$/)}})
test('there is a firework on every note of the tune, and never too many at once',()=>{const t0=midnight(CITIES[0]),all=cues('sydney',t0,[],t0-32e3,t0+299e3),at=new Set(all.map(c=>c.at-t0));for(const v of [0,64,252])AULD.forEach((bar,b)=>{let x=0;for(const [,len] of bar){expect(at.has((v+b*2+x*.5)*1000),`${v}/${b}/${x}`).toBe(true);x+=len}})
  const cost=(c:any)=>c.r.k==='peony'&&c.r.z<=12?105:({peony:440,willow:210,palm:80,ring:220,crackle:320,heart:300,word:900} as any)[c.r.k]??300;let worst=0,when=0;for(let t=-32e3;t<298e3;t+=250){const n=all.filter(c=>c.at-t0>=t&&c.at-t0<t+2600).reduce((s,c)=>s+cost(c),0);if(n>worst){worst=n;when=t}}console.log('busiest 2.6 s:',worst,'sparks at',when/1000);expect(worst).toBeLessThan(17000)})
