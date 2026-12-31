// Small check against the published site: node tests/prod.mjs <host>. Uses an out-of-the-way room.
const H=process.argv[2],room=9000+Math.floor(Math.random()*900),wait=ms=>new Promise(r=>setTimeout(r,ms)),ok=(n,v)=>{console.log(v?'pass':'FAIL',n);if(!v)process.exitCode=1}
const join=n=>new Promise(res=>{const ws=new WebSocket(`wss://${H}/live/sydney/${room}`),c={ws,log:[],send:m=>ws.send(JSON.stringify(m)),of:t=>c.log.filter(m=>m.t===t)};ws.onopen=()=>c.send({t:'hi',id:crypto.randomUUID(),n});ws.onmessage=e=>{const m=JSON.parse(e.data);c.log.push(m);if(m.t==='in')res(c);if(m.t==='full')res(null)};ws.onerror=()=>res(null)})
const a=await join('Ana'),b=await join('Bo');ok('two people join',a&&b)
const t=Date.now();a.send({t:'ping',c:t});await wait(600);console.log('round trip',a.of('pong')[0]&&'ok','clock gap ms',a.of('pong')[0].now-t)
a.send({t:'go',r:{k:'heart',a:1,b:2,x:0,h:50,z:50,s:7},n:'Ana'});a.send({t:'say',x:'Testing before midnight'});a.send({t:'say',x:'visit evil.com'});await wait(900)
ok('launch arrives',b.of('go').filter(m=>m.r.k==='heart').length===1);ok('chat arrives, link blocked',b.of('say').filter(m=>!m.bot).length===1&&a.of('no').length===1)
await wait(1500);ok('city totals arrive',a.of('world').at(-1)?.c.sydney>=2)
const more=await Promise.all(Array.from({length:42},(_,i)=>join('x'+i)));ok('one address fills at most 40 seats, the rest are sent on',more.filter(Boolean).length===38&&more.length-38===4)
process.exit()
