// Downloads the night for making replay videos: node tools/replay.mjs [https://2027fireworks.com]
// Needs .replay-key, the same value as the REPLAY_KEY secret. Writes replays/, which stays out of git.
import fs from 'fs'
const H=process.argv[2]??'https://2027fireworks.com',K=fs.readFileSync('.replay-key','utf8').trim(),WIN=60e3
const get=async q=>{const r=await fetch(H+'/api/replay'+q,{headers:{Authorization:'Bearer '+K}});if(!r.ok)throw Error(`${r.status} for ${q||'the summary'}`);return r.json()}
fs.mkdirSync('replays',{recursive:true});const all=await get('');const best=[]
for(const sky of all.skies){let from=0,shots=[],chunks=[],d;do{d=await get(`?sky=${sky}&from=${from}`);chunks.push(...d.chunks);from=d.next}while(from)
  shots=chunks.flatMap(c=>c.g).sort((a,b)=>a.at-b.at);let i=0,top={at:0,launches:0};for(let j=0;j<shots.length;j++){while(shots[j].at-shots[i].at>WIN)i++;if(j-i+1>top.launches)top={at:shots[i].at,launches:j-i+1}}
  fs.writeFileSync(`replays/${sky.replace(':','-')}.json`,JSON.stringify({sky,peak:d.peak,busiest:top,sets:d.sets,shots,crowd:chunks.map(c=>({t:c.t,people:c.p,says:c.says}))}))
  best.push({sky,'most people':d.peak?.c??0,when:d.peak?new Date(d.peak.at).toISOString():'','launches in all':shots.length,'busiest minute':top.launches,from:top.at?new Date(top.at).toISOString():''})}
best.sort((a,b)=>b['busiest minute']-a['busiest minute']||b['most people']-a['most people']);fs.writeFileSync('replays/summary.json',JSON.stringify({...all,best},null,1));console.table(best);console.log('World peak',all.peaks.world)
