// Merges and publishes one approved pull request, if it adds nothing but a firework drawing or a city. Refuses everything else.
//   node tools/admit.mjs <number> <sha that was reviewed>        add --dry to stop before merging
// Only data ever runs: a city's Blender script is stored but not executed, and its three table rows must match an exact shape.
import {execFileSync} from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path'
import {look,checkDesign} from './review.mjs'
const REPO='floflo11/2027fireworks.com',SITE='2027fireworks.com',TEXT="[^'\"<>&\\\\`$\\n\\r]"
const TABLES={'src/cities.ts':(id,by)=>new RegExp(`\\{id:'${id}',name:'${TEXT}{1,24}',tz:'[A-Za-z_+/-]{3,40}',off:-?\\d{1,2}(\\.\\d{1,2})?,tray:\\d{2,4},ready:true,hello:'${TEXT}{1,40}'(,snow:true)?,by:'${by}'(,snow:true)?\\}`,'gi'),
  'src/map.ts':id=>new RegExp(`(?<![a-z])${id}:\\[-?\\d{1,2}(\\.\\d+)?,-?\\d{1,3}(\\.\\d+)?,'[lrtb]'\\]`,'g'),
  'src/cute.ts':id=>new RegExp(`(?<![a-z])${id}:\\[('[A-Za-z ]{2,10}',){7}'[A-Za-z ]{2,10}'\\]`,'g')}
const plain=s=>s.replace(/\s+/g,'').replace(/,+/g,',').replace(/([[{]),/g,'$1').replace(/,([\]}])/g,'$1')
const git=(dir,...a)=>execFileSync('git',['-C',dir,...a],{maxBuffer:64e6}),line=(dir,...a)=>git(dir,...a).toString().trim()
/** Everything wrong with the change from base to head. Empty means it is safe to merge without a person looking. */
export function inspect(dir,base,head,author){const bad=[],by=author.replace(/[^A-Za-z0-9-]/g,''),show=(r,f)=>git(dir,'show',`${r}:${f}`)
  const files=line(dir,'diff','--raw','--no-renames','--abbrev=40',base,head).split('\n').filter(Boolean).map(l=>{const [m,f]=l.split('\t'),[,mode,,,st]=m.split(' ');return{f,mode,st}})
  if(!files.length)return['nothing is changed']
  const ids=new Set();for(const {f,mode,st} of files){if(mode!=='100644'){bad.push(`${f}: must be an ordinary file`);continue}
    const m=f.match(/^(?:blender\/([a-z]{3,20})\.py|previews\/([a-z]{3,20})_(?:wide|close)\.jpg|previews\/gallery\/([a-z]{3,20})\.jpg|public\/cities\/([a-z]{3,20})\.(?:glb|webp))$/),id=m?.slice(1).find(Boolean)
    if(id){ids.add(id);if(st!=='A')bad.push(`${f}: changes a file that is already there`);const b=show(head,f),t=b.subarray(0,4).toString('latin1'),e=f.split('.').pop()
      if(b.length>{glb:2097152,webp:2e6,jpg:2e6,py:2e5}[e])bad.push(`${f}: too big`)
      if(e==='glb'){let j='';try{j=JSON.stringify(JSON.parse(b.subarray(20,20+b.readUInt32LE(12)).toString()))}catch{}if(t!=='glTF'||!j||/"uri"/.test(j))bad.push(`${f}: not a self-contained model`)}
      if(e==='webp'&&(t!=='RIFF'||b.subarray(8,12).toString()!=='WEBP')||e==='jpg'&&(b[0]!==255||b[1]!==216))bad.push(`${f}: not a real picture`)}
    else if(/^community\/fireworks\/[a-z0-9-]+\.json$/.test(f)){if(st!=='A')bad.push(`${f}: changes a drawing that is already there`);else for(const p of checkDesign(show(head,f).toString(),author))bad.push(`${f}: ${p}`)}
    else if(f==='src/community.ts'||TABLES[f]){if(st!=='M')bad.push(`${f}: must stay`)}
    else bad.push(`${f}: not part of a drawing or a city`)}
  if(ids.size>1)bad.push('more than one city: '+[...ids].join(', '));const tables=files.filter(x=>TABLES[x.f]),[id]=ids
  if(tables.length&&!id)bad.push('city tables changed without a city')
  if(id&&!bad.length){const have=files.map(x=>x.f);for(const f of [`blender/${id}.py`,`previews/${id}_wide.jpg`,`previews/${id}_close.jpg`,`public/cities/${id}.glb`,`public/cities/${id}.webp`,...Object.keys(TABLES)])if(!have.includes(f))bad.push(`${f}: missing`)
    for(const {f} of tables){const now=show(head,f).toString(),rows=now.match(TABLES[f](id,by))??[];if(rows.length!==1)bad.push(`${f}: needs exactly one row for ${id}, in the same shape as the others, credited to ${by}`);else if(plain(now.replace(rows[0],''))!==plain(show(base,f).toString()))bad.push(`${f}: something besides the ${id} row was changed`)}}
  return bad}
/** Publishing briefly reconnects everyone, so never close to a midnight. */
export const quiet=(t,midnights)=>!midnights.some(m=>t>m-12*60e3&&t<m+7*60e3)
const stop=(s,code=1)=>{console.log(s);process.exit(code)}
if(import.meta.url===`file://${process.argv[1]}`){const [n,sha]=[+process.argv[2],process.argv[3]],dry=process.argv.includes('--dry'),home=path.resolve(import.meta.dirname,'..')
  const run=(c,a,o={})=>execFileSync(c,a,{encoding:'utf8',maxBuffer:64e6,stdio:['ignore','pipe','pipe'],...o})
  if(!n||!/^[0-9a-f]{40}$/.test(sha??''))stop('Usage: node tools/admit.mjs <number> <full sha>')
  const p=look(n);if(!p.open||p.draft)stop('REFUSED: not an open pull request');if(p.sha!==sha)stop('REFUSED: it changed after the review')
  if(!dry&&p.verdict!=='APPROVED')stop('REFUSED: this version has not been approved');if(p.kind==='site code')stop('REFUSED: site code waits for the owner')
  if(p.checks.some(c=>/failure|timed_out|action_required/.test(c)&&c.startsWith('check')))stop('REFUSED: its checks failed')
  const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'admit-')),dir=path.join(tmp,'site');process.on('exit',()=>fs.rmSync(tmp,{recursive:true,force:true}))
  run('git',['clone','-q','-c','core.symlinks=false','-c','core.hooksPath=/dev/null',`https://github.com/${REPO}.git`,dir]);git(dir,'fetch','-q','origin',`pull/${n}/merge`)
  const base=line(dir,'rev-parse','origin/main'),merged=line(dir,'rev-parse','FETCH_HEAD'),parents=line(dir,'rev-parse','FETCH_HEAD^1','FETCH_HEAD^2').split('\n')
  if(parents[0]!==base||parents[1]!==sha)stop('WAIT: GitHub has not worked out the merge yet, or it conflicts with main')
  const bad=inspect(dir,base,merged,p.author);if(bad.length)stop('REFUSED:\n- '+bad.join('\n- '))
  git(dir,'checkout','-q','--detach',merged);const mine=git(dir,'show',`${merged}:src/community.ts`).toString(),touched=line(dir,'diff','--name-only',base,merged).split('\n').includes('src/community.ts')
  run('node',['tools/designs.mjs'],{cwd:dir});if(touched&&fs.readFileSync(path.join(dir,'src/community.ts'),'utf8')!==mine)stop('REFUSED: src/community.ts does not match the drawings')
  fs.symlinkSync(path.join(home,'node_modules'),path.join(dir,'node_modules'))
  const test=()=>{for(const a of [['npm','run','build'],['npx','tsc','-p','.'],['npx','tsc','-p','server'],['npx','vitest','run']])try{run(a[0],a.slice(1),{cwd:dir})}catch(e){return`${a.join(' ')} failed:\n${String(e.stdout??'').slice(-1500)}`}}
  const failed=test();if(failed)stop('REFUSED: '+failed)
  const {CITIES,midnight}=await import(path.join(dir,'src/cities.ts'));if(!quiet(Date.now(),CITIES.map(midnight)))stop('WAIT: too close to a midnight. Try again next time')
  if(dry)stop('READY: it would be merged and published',0)
  run('gh',['pr','merge',String(n),'-R',REPO,'--squash','--match-head-commit',sha]);console.log('Merged.')
  git(dir,'fetch','-q','origin','main');if(line(dir,'rev-parse','origin/main^{tree}')!==line(dir,'rev-parse',`${merged}^{tree}`)){git(dir,'checkout','-q','-f','--detach','origin/main');const f=test();if(f)stop('MERGED BUT NOT PUBLISHED: '+f)}
  const before=JSON.parse(run('npx',['wrangler','deployments','list','--json'],{cwd:dir})).at(-1).versions[0].version_id
  try{run('npx',['wrangler','deploy'],{cwd:dir})}catch(e){stop('MERGED BUT NOT PUBLISHED: '+String(e.stderr??e).slice(-800))}
  await new Promise(r=>setTimeout(r,15e3));let ok=true;try{run('node',['tests/prod.mjs',SITE],{cwd:dir});const html=await(await fetch(`https://${SITE}/`)).text(),js=html.match(/\/assets\/index[^"]*\.js/)[0];ok=await(await fetch(`https://${SITE}${js}`)).text()===fs.readFileSync(path.join(dir,'dist',js),'utf8')}catch{ok=false}
  if(!ok){run('npx',['wrangler','rollback',before,'-y','-m',`Checks failed after pull request ${n}`],{cwd:dir});stop('MERGED, BUT THE LIVE CHECK FAILED: the site was put back to the version before')}
  let local='';try{if(line(home,'status','--porcelain')||line(home,'branch','--show-current')!=='main')local=' The copy on this Mac has unfinished work, so it was not updated: pull before publishing from it.';else git(home,'pull','-q','--ff-only')}catch{local=' The copy on this Mac could not be updated: pull before publishing from it.'}
  console.log(`PUBLISHED on https://${SITE}.${local}`)}
