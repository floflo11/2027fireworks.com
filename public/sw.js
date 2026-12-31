// Shows the "5 minutes to midnight" notification. Pushes carry no text, so look up which city is next.
self.addEventListener('install',()=>self.skipWaiting())
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()))
self.addEventListener('push',e=>e.waitUntil((async()=>{
  let c={name:'your city',url:'/',id:'x'}
  try{const b=await caches.open('bells'),r=await b.match('/bells'),l=r?await r.json():[],n=Date.now(),m=l.sort((x,y)=>Math.abs(x.at-3e5-n)-Math.abs(y.at-3e5-n))[0]
    if(m){c=m;await b.put('/bells',Response.json(l.filter(x=>x!==m)))}}catch{}
  await self.registration.showNotification(`5 minutes to midnight in ${c.name}`,{body:'Everyone is gathering. Come and launch yours.',icon:'/icon-192.png',badge:'/icon-192.png',tag:'midnight-'+c.id,data:c.url,requireInteraction:true})})()))
self.addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil((async()=>{
  const to=new URL(e.notification.data||'/',location.origin),open=await self.clients.matchAll({type:'window',includeUncontrolled:true}),same=open.find(w=>new URL(w.url).pathname===to.pathname)
  return same?same.focus():self.clients.openWindow(to.href)})())})
