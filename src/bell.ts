// Bringing people back: a notification 5 minutes before midnight, or a calendar entry where that isn't possible.
import {midnight,type City} from './cities'
export const EARLY=300e3,BOOK='bells'
/** Which city a ring is for. Pushes arrive empty, so the browser keeps its own short list. */
const note=async(c:City,sky:number)=>{const b=await caches.open(BOOK),r=await b.match('/bells'),l=(r?await r.json():[]) as {id:string}[];await b.put('/bells',Response.json([...l.filter(x=>x.id!==c.id),{id:c.id,name:c.name,at:midnight(c),url:`/${c.id}?sky=${sky}`}]))}
const bytes=(s:string)=>Uint8Array.from(atob(s.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0))
const post=async(body:object,method='POST')=>{const r=await fetch('/api/bell',{method,body:JSON.stringify(body)});const j=await r.json().catch(()=>({})) as {why?:string};if(!r.ok)throw Error(j.why??'That didn\'t work. Try a calendar reminder.')}
export function bell(c:City,t0:number,room:()=>number){
  const $=<T extends HTMLElement>(s:string)=>document.querySelector(s) as T,dlg=$<HTMLDialogElement>('#bell'),ring=$<HTMLButtonElement>('#ring'),out=$('#rung')
  const apple=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),can='serviceWorker' in navigator&&'PushManager' in window&&'Notification' in window&&'caches' in window
  ring.onclick=async()=>{ring.disabled=true;out.textContent='Asking your browser…'
    try{if(await Notification.requestPermission()!=='granted')throw Error('Notifications are blocked for this site. Use a calendar reminder instead.')
      const {k}=await (await fetch('/api/bell')).json() as {k:string|null};if(!k)throw Error('Notifications aren\'t ready yet. Use a calendar reminder instead.')
      await navigator.serviceWorker.register('/sw.js');const reg=await navigator.serviceWorker.ready
      const sub=await reg.pushManager.getSubscription()??await reg.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:bytes(k)})
      await post({city:c.id,end:sub.endpoint});await note(c,Math.max(0,room()));out.textContent=`Done. We'll ring you 5 minutes before midnight in ${c.name}.`;ring.textContent='Notification set'
    }catch(e:any){ring.disabled=false;out.textContent=e.name==='AbortError'||e.name==='NotSupportedError'?'This browser can\'t get notifications. Use a calendar reminder instead.':e.message}}
  return(lead:string)=>{const m=new Date(t0),sky=Math.max(0,room()),gone=Date.now()>t0-EARLY,z=(ms:number)=>new Date(ms).toISOString().replace(/[-:]|\.\d+/g,'')
    $('#when').textContent=`${lead}Midnight in ${c.name} is ${m.toLocaleString(undefined,{weekday:'long',day:'numeric',month:'long',hour:'numeric',minute:'2-digit'})}, your time.`
    ring.hidden=!can||gone;if(!can)out.textContent=apple?'For notifications on iPhone, tap Share, then Add to Home Screen, and open it from there. Or add it to your calendar:':'Add it to your calendar and we\'ll see you there:'
    $<HTMLAnchorElement>('#ical').href=`/remind/${c.id}.ics?sky=${sky}`
    $<HTMLAnchorElement>('#gcal').href='https://calendar.google.com/calendar/render?'+new URLSearchParams({action:'TEMPLATE',text:`Midnight in ${c.name}: 2027fireworks.com`,dates:`${z(t0-EARLY)}/${z(t0+EARLY)}`,details:`The countdown starts now. ${location.origin}/${c.id}?sky=${sky}`})
    dlg.showModal()}}
