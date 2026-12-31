// Crowd simulator for a LOCAL server only: node tests/crowd.mjs <scenario> [people]
// Uses the same find-a-room and retry rules as src/net.ts. Scenarios: arrive, hammer, storm, party, sets
import {monitorEventLoopDelay} from 'node:perf_hooks'
import {WebSocket} from 'undici'
const PORT=process.env.PORT??8799,H=`ws://localhost:${PORT}`,[,,mode='arrive',N0]=process.argv,N=+(N0??400)
const city=process.env.CITY??['sydney','tokyo','shanghai','dubai','paris','london','newyork','sanfrancisco'][Math.random()*8|0]
const wait=ms=>new Promise(r=>setTimeout(r,ms)),pct=(a,p)=>{if(!a.length)return NaN;a=[...a].sort((x,y)=>x-y);return a[Math.min(a.length-1,a.length*p|0)]}
const loop=monitorEventLoopDelay();loop.enable()
const S={sockets:0,full:0,refused:0,in:0,msgs:0,bytes:0,sent:0},lat=[],lead=[],everyone=[]
const kinds=['peony','willow','ring','palm','crackle','heart'],rnd=n=>Math.random()*n|0
const recipe=()=>({k:kinds[rnd(6)],a:rnd(8),b:rnd(8),x:rnd(160)-80,h:rnd(100),z:50,s:rnd(1e9)})
class Person{constructor(i,ip){this.id=crypto.randomUUID();this.i=i;this.ip=ip;this.room=0;this.probe=0;this.tries=0;this.hops=0;this.t0=Date.now();this.seen=new Set();everyone.push(this);this.open()}
  open(){if(this.gone)return;S.sockets++;this.hops++;const ws=this.ws=new WebSocket(`${H}/live/${city}/${this.room}`,{headers:this.ip?{'CF-Connecting-IP':this.ip}:{}})
    ws.onopen=()=>ws.send(JSON.stringify({t:'hi',id:this.id,n:'P'+this.i}));ws.onerror=()=>{S.refused++}
    ws.onmessage=e=>{S.msgs++;S.bytes+=e.data.length;const m=JSON.parse(e.data)
      if(m.t==='full'){S.full++;this.probe++;this.room=this.probe<6&&Number.isInteger(m.r)?m.r:1+rnd(2**this.probe);ws.onclose=null;ws.close();this.open()}
      else if(m.t==='in'){this.live=true;this.tries=0;S.in++;this.joined??=Date.now()-this.t0;this.back=Date.now();this.sets=m.sets.length;this.hello=e.data.length}
      else if(m.t==='go'){lat.push(Date.now()-(+m.n.slice(1)));lead.push(m.at-Date.now());this.seen.add(m.r.s)}}
    ws.onclose=()=>{this.live=false;if(!this.gone)setTimeout(()=>this.open(),Math.min(15e3,700*2**this.tries++)*(.6+Math.random()*.8))}}
  go(){if(!this.live)return;const r=recipe();S.sent++;this.ws.send(JSON.stringify({t:'go',r,n:'T'+Date.now()}));return r.s}
  say(x){this.live&&this.ws.send(JSON.stringify({t:'say',x}))}
  bye(){this.gone=true;this.ws.close()}}
const ipOf=i=>`10.${i>>16&255}.${i>>8&255}.${i&255}`
const rooms=()=>{const o={};for(const p of everyone)if(p.live)o[p.room]=(o[p.room]??0)+1;return o}
const crowd=async(n,over,ip=ipOf)=>{for(let i=0;i<n;i++){new Person(i,ip(i));if(over)await wait(over/n)}}
const settle=async(max=20e3)=>{const t=Date.now();while(Date.now()-t<max&&everyone.some(p=>!p.live))await wait(100)}
const report=()=>{const r=Object.values(rooms()),j=everyone.filter(p=>p.joined!=null).map(p=>p.joined),h=everyone.map(p=>p.hops)
  console.log(`  in: ${everyone.filter(p=>p.live).length}/${everyone.length}  rooms: ${r.length}, biggest ${Math.max(0,...r)}, median ${pct(r,.5)}  join ms p50 ${pct(j,.5)} p95 ${pct(j,.95)} max ${Math.max(...j)}  doors tried avg ${(h.reduce((a,b)=>a+b,0)/h.length).toFixed(1)} max ${Math.max(...h)}  refused ${S.refused}`)}
const talk=(label,secs)=>console.log(`  ${label}: sent ${S.sent}, delivered ${lat.length}, delay ms p50 ${pct(lat,.5)} p95 ${pct(lat,.95)} p99 ${pct(lat,.99)}, warning time left ms p1 ${pct(lead,.01)}, out ${(S.msgs/secs|0)}/s ${(S.bytes/secs/1024|0)} KB/s, simulator lag p99 ${(loop.percentile(99)/1e6).toFixed(0)}ms`)
console.log(`${mode} ${N} in ${city}`)
if(mode==='arrive'){await crowd(N,+(process.env.OVER??3000));await settle();report();S.msgs=S.bytes=0;loop.reset()
  const t=Date.now();while(Date.now()-t<10e3){for(const p of everyone)if(Math.random()<.03)p.go();await wait(100)}await wait(500);talk('everyone launching every 3 s or so',10.5)}
if(mode==='burst'){await crowd(N,0);await settle();report()}
if(mode==='hammer'){await crowd(N,500);await settle();report();S.msgs=S.bytes=0;loop.reset();const t=Date.now();while(Date.now()-t<10e3){for(const p of everyone){p.go();if(Math.random()<.02)p.say('Happy new year '+rnd(1e6))}await wait(200)}await wait(800);talk('everyone mashing Launch',10.8);const r=rooms();console.log('  launches seen per person in 10 s',pct(everyone.map(p=>p.seen.size),.5),'rooms',Object.keys(r).length)}
if(mode==='storm'){await crowd(N,1500);await settle();report();for(const p of everyone){p.live=false;p.joined=undefined;p.t0=Date.now();p.ws.close()}await wait(100);await settle(40e3);console.log('  after everyone drops at once:');report()}
if(mode==='party'){await crowd(N,1000,()=>'10.9.9.9');await settle(12e3);report()}
if(mode==='sets'){await crowd(N,500);await settle();for(const p of everyone){const pts=Array.from({length:4},()=>Array.from({length:48},()=>rnd(200)-100));p.ws.send(JSON.stringify({t:'set',n:'P',shots:Array.from({length:8},(_,i)=>({d:i*1000,r:{...recipe(),k:'draw',p:pts}}))}));await wait(10)}await wait(800);const l=new Person(9999,'10.8.8.8');await wait(1500);console.log(`  a late joiner receives ${l.sets} sets, hello message ${(l.hello/1024|0)} KB, joined in ${l.joined} ms`)}
everyone.forEach(p=>p.bye());await wait(400);process.exit()
