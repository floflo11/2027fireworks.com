import {World} from './world'; import {Fireworks} from './fireworks'; import {Net,myId,type Line} from './net'; import {cuteName} from './cute'; import {Sound} from './audio'; import {record} from './clip'; import {opened,wide,tall,send,type CardData} from './card'
import {CITIES,midnight,guess} from './cities'; import {worldMap} from './map'; import {Music} from './music'; import {bell} from './bell'; import {cues,showStart,inShow,taste,SHOW_MS} from './show'; import {glyph,label,path} from './glyph'; import {snow} from './snow'
import {COLORS,KINDS,RISE,MAX_POINTS,cleanText,type Kind,type Recipe,type Shot} from './recipe'
const $=<T extends HTMLElement>(s:string)=>document.querySelector(s) as T, params=new URLSearchParams(location.search)
const store={get:(k:string)=>{try{return localStorage.getItem(k)}catch{return null}},set:(k:string,v:string)=>{try{localStorage.setItem(k,v)}catch{}}}
const card=opened() // set when the page was opened from a friend's card
let hush=card?Infinity:0 // until then nobody else's fireworks go up here, so a card's drawing has the sky to itself, even in the middle of a show
const city=CITIES.find(c=>c.ready&&c.id===(card?.city??location.pathname.slice(1)))??guess(-new Date().getTimezoneOffset()/60,Intl.DateTimeFormat().resolvedOptions().timeZone)
const roomArg=card?card.sky:params.has('sky')?Math.min(9999,Math.max(0,parseInt(params.get('sky')!)||0)):+(store.get('sky-room-'+city.id)??NaN)>=0?+store.get('sky-room-'+city.id)!:undefined
if(!card)history.replaceState(null,'',`/${city.id}${location.search}`);document.title=`${city.name}, 2027fireworks.com`
const nameBox=$<HTMLInputElement>('#name');nameBox.value=store.get('sky-name')??'';nameBox.oninput=()=>store.set('sky-name',nameBox.value)
// Named after the first city they visit, then the same everywhere
const cute=store.get('sky-cute')||cuteName(city.id,myId());store.set('sky-cute',cute);nameBox.placeholder=cute
const myName=()=>cleanText(nameBox.value,18)||cute
const world=new World($<HTMLCanvasElement>('#sky')),sound=new Sound(),music=new Music(sound),net=new Net(city.id,myName,roomArg)
const base=Date.now();let skew=0;const now=()=>Date.now()+skew,sec=(ms:number)=>(ms-base)/1000
// ?midnight=20 rehearses midnight 20 seconds from now, on this screen only
const rehearse=params.get('midnight'),t0=rehearse!==null?base+Math.max(1,+rehearse||20)*1000:midnight(city)
let noteT=0;const note=(s:string)=>{$('#note').textContent=s;if($<HTMLDialogElement>('#plan').open)$('#tip').textContent=s;document.querySelectorAll('#mail[open] .tip').forEach(e=>e.textContent=s);$('#note').classList.add('on');clearTimeout(noteT);noteT=window.setTimeout(()=>$('#note').classList.remove('on'),3600)}
net.onNote=(s,back)=>{note(s);const b=$<HTMLInputElement>('#msg');if(back&&!b.value)b.value=back}

// ---- the firework on the pad ----
let kind:Kind='peony',A=2,B=6,strokes:number[][]=[],word=''
const drawCv=$<HTMLCanvasElement>('#draw'),dx=drawCv.getContext('2d')!,wordBox=$<HTMLInputElement>('#word')
function design(x:number,h:number,z=50):Recipe|null{
  const r:Recipe={k:kind,a:A,b:B,x,h,z,s:Math.random()*1e9|0}
  if(kind==='draw'){if(!strokes.length){note('Draw something on the round pad first.');return null}r.p=strokes.map(s=>[...s])}
  if(kind==='word'){r.w=cleanText(word||'2027',10)}
  return r}
function paint(){dx.clearRect(0,0,320,320);const g=dx.createLinearGradient(0,40,0,280);g.addColorStop(0,COLORS[A].hex);g.addColorStop(1,COLORS[B].hex);dx.strokeStyle=g;dx.lineCap=dx.lineJoin='round';dx.shadowColor=COLORS[A].hex;dx.shadowBlur=16
  if(kind==='draw'){dx.lineWidth=7;for(const s of strokes){dx.beginPath();for(let i=0;i<s.length;i+=2)dx.lineTo(160+s[i]*1.5,160-s[i+1]*1.5);dx.stroke()}
    if(!strokes.length){dx.shadowBlur=0;dx.fillStyle='#a9b0cf';dx.font='500 27px "Familjen Grotesk Variable"';dx.textAlign='center';dx.fillText('Draw here',160,168)}}
  else if(kind!=='word'){dx.save();dx.translate(160,160);dx.scale(7,7);dx.translate(-16,-16);dx.lineWidth=.9;dx.stroke(new Path2D(path(kind)));dx.restore()}}
function choose(k:Kind){kind=k;document.querySelectorAll('#kinds button').forEach(b=>{const on=(b as HTMLElement).dataset.k===k;b.setAttribute('aria-checked',String(on));(b as HTMLElement).tabIndex=on?0:-1});wordBox.hidden=k!=='word';paint();if(k==='word')wordBox.focus()}
$('#kinds').innerHTML=KINDS.map(k=>`<button role="radio" data-k="${k}">${glyph(k)}${label(k)}</button>`).join('')
$('#kinds').onclick=e=>{const b=(e.target as HTMLElement).closest('button');if(!b)return;const k=b.dataset.k as Kind;if(k==='draw')strokes=[];choose(k)}
$('#kinds').onkeydown=e=>{const d=({ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1} as any)[e.key];if(d){e.preventDefault();choose(KINDS[(KINDS.indexOf(kind)+d+8)%8]);if(kind!=='word')($(`#kinds [data-k=${kind}]`)).focus()}}
$('#colors').innerHTML=COLORS.map((c,i)=>`<button data-i="${i}" aria-label="${c.name}" title="${c.name}" style="--c:${c.hex}"><i></i></button>`).join('')
const swatch=()=>document.querySelectorAll<HTMLElement>('#colors button').forEach((b,i)=>{b.className=i===A?'a':i===B?'b':'';b.setAttribute('aria-pressed',String(i===A||i===B))})
$('#colors').onclick=e=>{const b=(e.target as HTMLElement).closest('button');if(!b)return;const i=+b.dataset.i!;if(i!==A){B=A;A=i}else B=A;swatch();paint()}
wordBox.oninput=()=>word=wordBox.value
let pen:number[]|null=null
const at=(e:PointerEvent)=>{const r=drawCv.getBoundingClientRect();let x=((e.clientX-r.left)/r.width*2-1)*107,y=(1-(e.clientY-r.top)/r.height*2)*107;const m=Math.hypot(x,y);if(m>98){x*=98/m;y*=98/m}return[Math.round(x),Math.round(y)]}
drawCv.onpointerdown=e=>{if(kind==='word')return;if(kind!=='draw'){strokes=[];choose('draw')}if(strokes.length>=12||strokes.flat().length/2>=MAX_POINTS-2)return note('That\'s all the powder this shell holds. Pick Draw to start over.');drawCv.setPointerCapture(e.pointerId);const p=at(e);pen=[...p,p[0]+1,p[1]];strokes.push(pen);paint()}
drawCv.onpointermove=e=>{if(!pen||strokes.flat().length/2>=MAX_POINTS)return;const p=at(e),n=pen.length;if(Math.hypot(p[0]-pen[n-2],p[1]-pen[n-1])>8){pen.push(...p);paint()}}
drawCv.onpointerup=drawCv.onpointercancel=()=>pen=null

// ---- launching ----
let mine=0
function launch(x:number,h:number,z=50){sound.wake();const r=design(x,h,z);if(!r)return;mine++;document.body.classList.add('lit')
  if(!net.go(r)){world.fw.fire(r,sec(now()+RISE),sec(now()));tag.set(r.s,{n:myName()||'You',u:''})}}
$('#launch').onclick=()=>launch(Math.round(Math.random()*110-55),Math.round(40+Math.random()*45),55)
const sky=$<HTMLCanvasElement>('#sky');let hold:{x:number;y:number;t:number;last:number;drag:boolean}|null=null
sky.onpointerdown=e=>{hold={x:e.clientX,y:e.clientY,t:performance.now(),last:e.clientX,drag:false};sky.setPointerCapture(e.pointerId);(document.activeElement as HTMLElement)?.blur()}
sky.onpointermove=e=>{if(!hold)return;if(Math.hypot(e.clientX-hold.x,e.clientY-hold.y)>12)hold.drag=true;if(hold.drag){world.turn((hold.last-e.clientX)/innerWidth*1.4);hold.last=e.clientX}}
sky.onpointerup=()=>{if(hold&&!hold.drag){const p=world.aim(hold.x,hold.y);launch(p.x,p.h,Math.min(100,45+(performance.now()-hold.t-150)/14|0))}hold=null};sky.onpointercancel=()=>hold=null
addEventListener('keydown',e=>{if(e.code==='Space'&&e.target===document.body){e.preventDefault();$('#launch').click()}})
const hidden=new Set<string>((store.get('sky-hidden')??'').split(',').filter(Boolean)),tag=new Map<number,{n:string;u:string}>()
net.onGo=m=>{if(hidden.has(m.u)||now()<hush&&(m.u!==net.me||m.n?.startsWith('Welcome')))return;const t=now(),when=Math.max(m.at,t+RISE*.6);const shown=world.fw.fire(m.r,sec(when),sec(t),m.u===net.me);if(!shown)return;const n=m.n||(m.u===net.me?'You':'');if(n){tag.set(m.r.s,{n,u:m.u});pinName(m.r,n,m.u,when-t)}}
function hide(u:string,n:string){if(u==='host'){if(confirm('Hide the host bot?')){hidden.add(u);store.set('sky-hidden',[...hidden].slice(-200).join());drop(u);note('The host bot is hidden.')}return}
  if(!confirm(`Hide and report ${n}? You won't see their messages or fireworks again.`))return
  hidden.add(u);store.set('sky-hidden',[...hidden].slice(-200).join());net.send({t:'rep',u});drop(u);note(`${n} is hidden.`)}
function pinName(r:Recipe,n:string,u:string,wait:number){setTimeout(()=>{const box=$('#names');if(document.hidden||box.childElementCount>7)return;const p=world.project(Fireworks.place(r)),b=document.createElement('button');b.tabIndex=-1;b.textContent=n;b.style.left=Math.max(40,Math.min(innerWidth-40,p.x))+'px';b.style.top=p.y+14+'px'
  if(u&&u!==net.me){b.title='Hide this person';b.onclick=()=>hide(u,n)}
  b.onanimationend=()=>b.remove();box.append(b)},wait)}
world.onBurst=b=>{sound.boom(b.pos.x,b.size,b.kind,b.pos.y,b.pos.z);music.duck()}
{const fire=world.fw.fire.bind(world.fw);world.fw.fire=(r,at,t,first)=>{const ok=fire(r,at,t,first);if(ok)sound.launch(Fireworks.place(r).x,at-t);return ok}} // every path to the sky gets a lift-off
for(const e of ['pointerup','keydown'])addEventListener(e,()=>sound.wake(),{once:true,capture:true}) // browsers allow sound only after a first touch

// ---- chat: messages pass through one strip below the scene, so they never cover a city. Always written as text, never as markup ----
const log=$('#lines'),flow=$('#flow'),still=matchMedia('(prefers-reduced-motion: reduce)').matches
const drop=(u:string)=>{queue=queue.filter(l=>l.u!==u);document.querySelectorAll<HTMLElement>(`[data-u="${CSS.escape(u)}"]`).forEach(e=>e.remove())}
let queue:Line[]=[],free:number[]=[]
/** The scene, the chat strip and notes all sit above the controls. Not measured while the pad is away in the plan panel. */
const dock=()=>{if($<HTMLDialogElement>('#plan').open)return;world.dock=innerHeight-$('#bench').getBoundingClientRect().top;document.body.style.setProperty('--dock',world.dock+'px')}
addEventListener('resize',dock);new ResizeObserver(dock).observe($('#bench'));dock()
/** The strip sits just above the controls, wherever those are on this screen. */
const floor=()=>$('#bench').getBoundingClientRect().top
function fly(){if(document.hidden)return;const t=performance.now(),lanes=1;let i=0
  while(queue.length&&(i=Array.from({length:lanes},(_,k)=>k).find(k=>(free[k]??0)<=t)??-1)>=0){
    const l=queue.shift()!,b=document.createElement('button'),name=document.createElement('b'),mine=l.u===net.me,n=l.n||'Someone';b.type='button';b.tabIndex=-1;b.dataset.u=l.u;name.textContent=n;if(l.bot){const i=document.createElement('i');i.textContent='bot';name.append(i)}b.append(name,l.x)
    if(mine)b.className='me';else{b.title=l.bot?'Hide the host bot':`Hide and report ${n}`;b.onclick=()=>hide(l.u,n)}
    b.style.top=floor()-42-i*38+'px';flow.append(b);const w=b.offsetWidth,W=innerWidth,v=(W<700?82:135)*(queue.length>8?2:queue.length>2?1.5:1)
    const a=still?b.animate([{opacity:0,transform:`translateX(${Math.max(8,(W-w)/2)}px)`},{opacity:1,transform:`translateX(${Math.max(8,(W-w)/2)}px)`,offset:.1},{opacity:1,transform:`translateX(${Math.max(8,(W-w)/2)}px)`,offset:.9},{opacity:0,transform:`translateX(${Math.max(8,(W-w)/2)}px)`}],{duration:6000,fill:'both'})
      :b.animate([{transform:`translateX(${W}px)`},{transform:`translateX(${-w}px)`}],{duration:(W+w)/v*1000,fill:'both'})
    a.onfinish=()=>b.remove();b.onpointerenter=e=>{if(e.pointerType==='mouse')a.pause()};b.onpointerleave=()=>a.play();free[i]=t+(still?6200:(w+36)/v*1000)}}
setInterval(fly,150)
function line(l:Line){if(hidden.has(l.u))return;const li=document.createElement('li');li.dataset.u=l.u;li.textContent=`${l.n||'Someone'}${l.bot?' (bot)':''}: ${l.x}`;log.append(li);while(log.childElementCount>40)log.firstElementChild!.remove()
  if(l.u===net.me)queue.unshift(l);else queue.push(l);if(queue.length>30)queue.splice(0,queue.length-30)}
let greeted=false
net.onChat=l=>{$('#say').classList.toggle('shy',l===null);if(!greeted&&l)l.filter(x=>net.now()-x.at<15*6e4).slice(-6).forEach(line);greeted=true}
net.onSay=line
net.onGone=drop
$('#say').onsubmit=e=>{e.preventDefault();const b=$<HTMLInputElement>('#msg'),x=cleanText(b.value,120);if(!x)return;if(net.say(x)){b.value=''}else note('You\'re offline. Try again in a moment.')}

// ---- your set for midnight ----
let beats:(Recipe|null)[]=Array(8).fill(null);try{const s=JSON.parse(store.get('sky-set-'+city.id)??'null');if(Array.isArray(s)&&s.length===8)beats=s}catch{}
const plan=$<HTMLDialogElement>('#plan'),drawBeats=()=>{$('#beats').innerHTML=beats.map((r,i)=>`<button data-i="${i}" class="${r?'on':''}" style="${r?`--c:${COLORS[r.a].hex}`:''}" aria-label="${8-i} seconds to midnight, ${r?label(r.k):'empty'}">${r?glyph(r.k)+`<small>${8-i}</small>`:8-i}</button>`).join('');$<HTMLButtonElement>('#commit').disabled=$<HTMLButtonElement>('#try').disabled=!beats.some(Boolean)}
const shots=():Shot[]=>beats.flatMap((r,i)=>r?[{d:i*1000,r}]:[])
// The pad and pickers move into the panel while it's open, so each second can get its own firework
$('#save').onclick=()=>{drawBeats();$('#tip').textContent='';$('#mix').append($('#pad'),$('#tools'));plan.showModal()}
plan.addEventListener('close',()=>$('#bench').prepend($('#pad'),$('#tools')))
const same=(a:Recipe,b:Recipe)=>a.k===b.k&&a.a===b.a&&a.b===b.b&&a.w===b.w&&JSON.stringify(a.p)===JSON.stringify(b.p)
$('#beats').onclick=e=>{const b=(e.target as HTMLElement).closest('button');if(!b)return;const i=+b.dataset.i!,old=beats[i],r=design(Math.round((i%2?1:-1)*(15+(i*23)%50)),45+(i*17)%45,60);if(!r&&!old)return;$('#tip').textContent='';beats[i]=r&&!(old&&same(old,r))?r:null;store.set('sky-set-'+city.id,JSON.stringify(beats));drawBeats()}
$('#try').onclick=()=>{sound.wake();plan.close();const t=now()+8000+RISE+300;for(const c of taste({u:'me',n:myName(),shots:shots()}))setTimeout(()=>world.fw.fire(c.r,sec(t+c.at),sec(now())),c.at+8000)}
$('#commit').onclick=()=>{plan.close();if(net.set(shots())){store.set('sky-room-'+city.id,String(net.room));remind(`You're in ${city.name}'s midnight show. `)}else note('You\'re offline. Your set is saved here, so try again once you\'re connected.')}
const remind=bell(city,t0,()=>net.room)
$('#remind').onclick=()=>remind('')

// ---- cities, sharing, sound ----
const list=$<HTMLDialogElement>('#cities');document.querySelectorAll<HTMLElement>('.shut').forEach(b=>b.onclick=()=>b.closest('dialog')!.close())
const left=(ms:number)=>{const s=Math.max(0,Math.ceil(ms/1000));return[s/3600|0,(s/60|0)%60,s%60].map(n=>String(n).padStart(2,'0')).join(':')}
$('#city').textContent=city.name
$('#city').onclick=$('#map').onclick=worldMap(list,CITIES.filter(c=>c.ready),city,c=>{const d=midnight(c)-now();return{n:net.live?net.world[c.id]??0:0,when:d>0?`Midnight in ${left(d)}`:'It\'s 2027',open:d<=0}})
const link=()=>`${location.origin}/${city.id}?sky=${Math.max(0,net.room)}`
$('#share').onclick=async()=>{const d={title:'2027fireworks.com',text:`Launch a firework with me over ${city.name}.`,url:link()};try{if(navigator.share&&world.small)await navigator.share(d);else{await navigator.clipboard.writeText(d.url);note('Link copied. It opens this same sky.')}}catch(e:any){if(e.name!=='AbortError')note(d.url)}}
// The panel opens on the click: it shows the recording live, then plays the finished clip
const clipBox=$<HTMLDialogElement>('#reel');let clipStop:(()=>void)|null=null,clipUrl=''
clipBox.addEventListener('close',()=>{clipStop?.();clipStop=null;$('#film').replaceChildren();if(clipUrl)URL.revokeObjectURL(clipUrl);clipUrl=''})
$('#clip').onclick=async()=>{if(world.rec)return;
  const r=design(5,72,85);if(!r)return;sound.wake();const n=myName();const spots:[number,number,number,Recipe|null][]=[[0,5,72,r],[1500,-38,48,{...r,k:'willow',a:2}],[2300,42,55,{...r,k:'peony',a:B,b:A}],[3400,4,80,{...r,z:100}],[4300,-34,66,{...r,k:'palm'}],[4600,40,70,{...r,k:'ring'}]]
  for(const [d,x,h,q] of spots)setTimeout(()=>world.fw.fire({...q!,x,h,s:Math.random()*1e9|0},sec(now()+RISE),sec(now())),d)
  let gone=false;const stop=new Promise<void>(r=>clipStop=()=>{gone=true;r()}),keep=$<HTMLButtonElement>('#keep'),head=$('#reel h2');head.textContent='Recording your clip';keep.disabled=true;keep.textContent='8 seconds';clipBox.showModal()
  const t1=performance.now(),tick=setInterval(()=>{const n=Math.ceil(8-(performance.now()-t1)/1000);keep.textContent=n>0?`${n} second${n>1?'s':''}`:'Almost done'},200)
  try{const f=await record(world,sound,city.name,now()>=t0?`${city.hello}${n?`, from ${n}`:''}`:n?`${n}'s firework for 2027`:'Counting down to 2027',stop,c=>$('#film').replaceChildren(c));if(gone)return
    clipUrl=URL.createObjectURL(f);const v=document.createElement('video');v.src=clipUrl;v.loop=v.playsInline=v.controls=true;v.setAttribute('aria-label','Your clip');$('#film').replaceChildren(v);v.play().catch(()=>{v.muted=true;v.play().catch(()=>{})})
    const share=world.small&&!!navigator.canShare?.({files:[f]});head.textContent='Your clip is ready';keep.disabled=false;keep.textContent=share?'Save or share':'Save clip'
    keep.onclick=async()=>{if(share){try{await navigator.share({files:[f],text:`${city.name}, 2027. ${link()}`});return}catch(e:any){if(e.name==='AbortError')return}}const a=document.createElement('a');a.href=clipUrl;a.download=f.name;a.click();keep.textContent='Saved'}
  }catch(e:any){if(!gone){clipBox.close();note(e.message)}}finally{clearInterval(tick)}}
net.onState=()=>{const here=Math.max(net.count,net.world[city.id]??0),all=Math.max(here,Object.values(net.world).reduce((a,b)=>a+b,0)),m=net.sets.size
  $('#state').className=net.live?'live':'';$('#state').innerHTML=net.live?`<b>${here.toLocaleString()}</b> watching now${all>here?`, <b>${all.toLocaleString()}</b> worldwide`:''}${m?`<br>${m} ${m>1?'sets':'set'} ready for midnight`:''}`:'Reconnecting. You can still launch.'}
$('#state').textContent='Joining the sky'

// ---- cards: a firework for one friend ----
const mail=$<HTMLDialogElement>('#mail'),write=$<HTMLFormElement>('#write'),ready=$('#ready'),to=$<HTMLInputElement>('#to'),from=$<HTMLInputElement>('#from'),make=$<HTMLButtonElement>('#make');let faceUrl=''
const compose=(name='')=>{write.hidden=false;ready.hidden=true;document.querySelectorAll('#mail .tip').forEach(e=>e.textContent='');$('#mail .mix').append($('#pad'),$('#tools'));if(kind==='peony')choose('draw');if(name)to.value=name;from.value=myName();mail.showModal()}
$('#post').onclick=()=>compose();$('#again').onclick=()=>{write.hidden=false;ready.hidden=true}
mail.addEventListener('close',()=>{$('#bench').prepend($('#pad'),$('#tools'))})
const save=(b:Blob,name:string)=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),6e4)}
write.onsubmit=async e=>{e.preventDefault();$('#write .tip').textContent='';if(world.rec||make.disabled)return;const r=design(0,58,92);if(!r)return
  const d:CardData={city:city.id,sky:Math.max(0,net.room),r,to:cleanText(to.value,18),from:cleanText(from.value,18)||cute,x:cleanText($<HTMLTextAreaElement>('#wish').value,140)}
  make.disabled=true;make.textContent='Making it';await new Promise(r=>setTimeout(r,60))
  try{const face=await wide(world,d,city.name),url=await send(d,face),poster=await tall(world,d,city.name,url)
    if(faceUrl)URL.revokeObjectURL(faceUrl);$<HTMLImageElement>('#face').src=faceUrl=URL.createObjectURL(face);write.hidden=true;ready.hidden=false
    const share=world.small&&!!navigator.share,file=new File([poster],'happy-new-year-2027.jpg',{type:'image/jpeg'}),files=share&&!!navigator.canShare?.({files:[file]})
    $('#mailit').textContent=share?'Send the card':'Copy the link';$('#pic').textContent=files?'Send the picture':'Save the picture'
    $('#mailit').onclick=async()=>{try{if(share)await navigator.share({url});else{await navigator.clipboard.writeText(url);note('Link copied. Paste it to your friend.')}}catch(e:any){if(e.name!=='AbortError')note(url)}}
    $('#pic').onclick=async()=>{if(files)try{await navigator.share({files:[file]});return}catch(e:any){if(e.name==='AbortError')return}save(poster,file.name);note('Picture saved.')}
  }catch(e:any){note(e instanceof TypeError?'You\'re offline. Try again in a moment.':e.message)}finally{make.disabled=false;make.textContent='Make the card'}}
/** Opening a card: the tap also wakes the sound. The friend's firework goes off under their name, then once more for everyone in this sky. */
function gift(c:CardData){const g=$<HTMLDialogElement>('#gift'),name=c.from||'A friend';$('#gift h2').textContent=`Happy New Year${c.to?`, ${c.to}`:''}!`;$('#words').textContent=c.x;$('#who').textContent=`${name} made you a firework over ${city.name}.`;g.showModal()
  let lit=false;$('#light').onclick=()=>g.close();g.addEventListener('close',()=>{if(lit)return;lit=true;sound.wake();const fire=(r:Recipe,theirs=false)=>{r={...r,h:46,s:Math.random()*1e9|0};if(theirs)pinName({...r,h:4},name,'',RISE);if(theirs||!net.go(r))world.fw.fire(r,sec(now()+RISE),sec(now()))}
    hush=now()+5200
    // the drawing opens twice, two layers thick, before anything else joins in
    const again=()=>world.fw.fire({...c.r,h:46,s:Math.random()*1e9|0},sec(now()+RISE),sec(now()+RISE));fire(c.r,true);again();setTimeout(()=>{again();again()},2000)
    const side:[number,number,number,Kind][]=[[4300,-52,38,'willow'],[4900,52,44,'peony'],[5700,-20,80,'palm'],[6400,30,82,'peony']];for(const [d,x,h,k] of side)setTimeout(()=>world.fw.fire({k,a:d%2000>999?c.r.a:c.r.b,b:c.r.b,x,h,z:55,s:Math.random()*1e9|0},sec(now()+RISE),sec(now())),d);setTimeout(()=>fire(c.r),8200)
    setTimeout(()=>{const b=$('#reply');b.textContent=c.from?`Send ${c.from} one back`:'Send one back';b.hidden=false;b.onclick=()=>{b.hidden=true;compose(c.from)}},7500)})}

// ---- the next midnight somewhere else ----
const next=$('#next');let nextId='',nextText=''
function around(t:number){const c=rehearse===null?CITIES.find(c=>c.ready&&c.id!==city.id&&t<midnight(c)+SHOW_MS):undefined,d=c?midnight(c)-t:0;next.hidden=!c||t<hush;if(next.hidden||!c)return
  const s=d>0?`${c.name}'s midnight in ${left(d)}`:`It's midnight in ${c.name}. Watch now`;if(s!==nextText){next.textContent=nextText=s;nextId=c.id;next.classList.toggle('hot',d<600e3)}}
next.onclick=()=>location.href='/'+nextId

// ---- credit, and ?design for people sending in a firework ----
if(city.by){const p=$('#by'),a=document.createElement('a');a.textContent='@'+city.by;a.href='https://github.com/'+encodeURIComponent(city.by);a.target='_blank';a.rel='noopener';p.append('City by ',a);p.hidden=false}
if(params.has('design')){setTimeout(()=>choose('draw'));const b=document.createElement('button');b.textContent='Copy design';b.id='copy';$('nav').prepend(b)
  b.onclick=async()=>{if(!strokes.length)return note('Draw something on the round pad first.');const d=JSON.stringify({name:'My firework',by:'@your-github-name',colors:[A,B],strokes});try{await navigator.clipboard.writeText(d);note('Copied. Paste it into the form on GitHub.')}catch{prompt('Copy this:',d)}}}

// ---- the loop ----
let seen=now()+RISE-2500,clock=''
const flakes=city.snow?snow():null;if(flakes)world.scene.add(flakes.o)
/** The name someone typed, or the one their friend wrote on their card. */
const myself=()=>cleanText(nameBox.value,18)||card?.to||''
const greet=()=>{const n=myself(),e=document.createElement('i');e.textContent=n;return city.hello+(n?', '+e.innerHTML:'')}
function frame(){requestAnimationFrame(frame);skew+=(net.offset-skew)*(Math.abs(net.offset-skew)>1500?1:.02)
  const t=now(),to=t+RISE+80;seen=Math.max(seen,t-1500);if(to>seen){for(const c of cues(city.id,t0,[...net.sets.values()].filter(s=>!hidden.has(s.u)),seen,to,net.me)){if(t<hush)continue;world.fw.fire(c.r,sec(c.at),sec(t));if(c.n&&c.at>t)pinName(c.r,c.n,c.u!,c.at-t)}
    // then, on this screen only, the sky says your name
    const p=showStart(to,t0)+5600,n=myself();if(n&&p>seen&&p<=to)world.fw.fire({k:'word',w:n,a:6,b:2,x:0,h:64,z:80,s:1},sec(p),sec(t));seen=to}
  {const s=showStart(t,t0),d=s-t;sound.count(d);let h=t<t0?(d<=11e3?`<b>${Math.max(1,Math.ceil(d/1000))}</b>`:'Midnight in '+left(d).replace(/\d/g,'<b>$&</b>')):t<s+SHOW_MS&&t>=s?greet():'Next show in '+left(d).replace(/\d/g,'<b>$&</b>');if(h!==clock)$('#clock').innerHTML=clock=h
    document.body.classList.toggle('quiet',t>s-11e3&&t<s+9e3);document.body.classList.toggle('soon',d>0&&d<600e3&&t<t0);music.tick((t0-t)/1000,-d/1000);around(t)}
  flakes?.tick(sec(t));world.render(sec(t))}
choose('peony');swatch();document.fonts.load('40px Federo').then(()=>paint())
world.load(city).then(()=>{requestAnimationFrame(frame);if(card)gift(card)}).catch(e=>{console.error(e);note('The city didn\'t load. Check your connection and refresh.')})
if(params.has('dev'))(window as any).sky={world,net,launch,choose,sound}
