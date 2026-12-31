// Lists open pull requests that need a review, with facts about each. Reads through the GitHub API only: nothing from a pull request is checked out or run.
//   node tools/review.mjs          what is waiting: not reviewed yet, or approved but not added yet
//   node tools/review.mjs 12       one pull request, reviewed or not
import {execFileSync} from 'child_process'
import {parseRecipe} from '../src/recipe.ts'
import {rude,chatProblem} from '../server/words.ts'
const R='floflo11/2027fireworks.com',gh=(...a)=>execFileSync('gh',a,{encoding:'utf8',maxBuffer:64e6}),api=p=>JSON.parse(gh('api',p)),all=p=>JSON.parse(gh('api','--paginate','--slurp',p)).flat()
const CITY=/^(blender\/[a-z]+\.py|previews\/[a-z]+_(wide|close)\.jpg|previews\/gallery\/[a-z]+\.jpg|public\/cities\/[a-z]+\.(glb|webp)|src\/(cities|map|cute)\.ts)$/,DESIGN=/^community\/fireworks\/[a-z0-9-]+\.json$/
export function checkDesign(text,author){const bad=[];let d;try{d=JSON.parse(text)}catch{return['not valid JSON']}
  if(!d||typeof d!=='object')return['not a design'];const extra=Object.keys(d).filter(k=>!['name','by','colors','strokes'].includes(k));if(extra.length)bad.push('unexpected fields')
  if(typeof d.name!=='string'||!d.name.trim()||d.name.length>24||rude(d.name)||chatProblem(d.name))bad.push('name is missing, over 24 characters or not allowed')
  if(typeof d.by!=='string'||!/^@[A-Za-z0-9-]{1,39}$/.test(d.by))bad.push('"by" is not a GitHub name');else if(d.by.slice(1).toLowerCase()!==author.toLowerCase())bad.push('"by" is not the person who opened this pull request')
  if(!Array.isArray(d.colors)||d.colors.length!==2||!d.colors.every(c=>Number.isInteger(c)&&c>=0&&c<=7))bad.push('colors must be two whole numbers from 0 to 7')
  if(!Array.isArray(d.strokes)||!d.strokes.flat().every(n=>Number.isInteger(n)&&Math.abs(n)<=100)||!parseRecipe({k:'draw',a:0,b:0,x:0,h:50,z:50,s:1,p:d.strokes}))bad.push('strokes are out of range: at most 12 lines, 96 points, whole numbers from -100 to 100')
  return bad}
export function look(n){const p=api(`repos/${R}/pulls/${n}`),sha=p.head.sha,me=api('user').login
  const verdict=all(`repos/${R}/pulls/${n}/reviews`).filter(r=>r.user?.login===me&&r.commit_id===sha).at(-1)?.state,files=all(`repos/${R}/pulls/${n}/files?per_page=100`)
  const kind=files.every(f=>DESIGN.test(f.filename)&&f.status==='added'||f.filename==='src/community.ts')?'firework':files.every(f=>CITY.test(f.filename)||DESIGN.test(f.filename)||f.filename==='src/community.ts')?'city':'site code'
  const checks=api(`repos/${R}/commits/${sha}/check-runs`).check_runs.map(c=>`${c.name}: ${c.conclusion??c.status}`),notes=[]
  for(const f of files){if(f.status==='removed'||f.status==='renamed')notes.push(`${f.filename}: ${f.status}`)
    if(DESIGN.test(f.filename)&&f.status!=='removed')for(const b of checkDesign(Buffer.from(api(`repos/${p.head.repo.full_name}/git/blobs/${f.sha}`).content,'base64').toString(),p.user.login))notes.push(`${f.filename}: ${b}`)
    if(/\.glb$/.test(f.filename)&&f.status!=='removed'){const s=api(`repos/${p.head.repo.full_name}/git/blobs/${f.sha}`).size;if(s>2097152)notes.push(`${f.filename}: ${(s/1048576).toFixed(1)} MB, over the 2 MB limit`)}}
  if(files.some(f=>f.filename==='src/community.ts'))notes.push('src/community.ts is generated: read its diff and make sure it only adds the same design as the JSON file')
  return{number:n,url:p.html_url,author:p.user.login,own:p.user.login===me,draft:p.draft,open:p.state==='open',sha,reviewed:!!verdict,verdict,kind,mergeable:p.mergeable,checks:checks.length?checks:['none have run'],problems:notes,files:files.map(f=>`${f.status} ${f.filename} +${f.additions} -${f.deletions}`)}}
if(import.meta.url===`file://${process.argv[1]}`){const one=+process.argv[2],list=one?[look(one)]:all(`repos/${R}/pulls?state=open&per_page=100`).map(p=>look(p.number)).filter(p=>!p.draft&&!p.own&&(!p.reviewed||p.verdict==='APPROVED'&&p.kind!=='site code'))
  console.log(list.length?JSON.stringify(list,null,1):'Nothing to review.')}
