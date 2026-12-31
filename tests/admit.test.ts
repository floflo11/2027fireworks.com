import {expect,it,beforeAll,afterAll} from 'vitest'; import {execFileSync} from 'child_process'; import fs from 'fs'; import os from 'os'; import path from 'path'
// @ts-expect-error plain script
import {inspect,quiet} from '../tools/admit.mjs'
let dir='',base='';const g=(...a:string[])=>execFileSync('git',['-C',dir,...a],{encoding:'utf8'}).trim(),put=(f:string,b:string|Buffer)=>{fs.mkdirSync(path.dirname(path.join(dir,f)),{recursive:true});fs.writeFileSync(path.join(dir,f),b)},read=(f:string)=>fs.readFileSync(path.join(dir,f),'utf8')
beforeAll(()=>{dir=fs.mkdtempSync(path.join(os.tmpdir(),'admit-test-'));g('init','-q');for(const f of ['src/cities.ts','src/map.ts','src/cute.ts','src/community.ts','src/main.ts'])put(f,fs.readFileSync(f));put('public/cities/tokyo.glb',fs.readFileSync('public/cities/tokyo.glb'));g('add','-A');g('-c','user.name=t','-c','user.email=t@t','commit','-qm','base');base=g('rev-parse','HEAD')},30000)
afterAll(()=>fs.rmSync(dir,{recursive:true,force:true}))
const row="{id:'lisbon',name:'Lisbon',tz:'Europe/Lisbon',off:0,tray:500,ready:true,hello:'Feliz Ano Novo',by:'ana'}"
function city(r=row){put('src/cities.ts',read('src/cities.ts').replace("  {id:'london'",`  ${r},\n  {id:'london'`));put('src/map.ts',read('src/map.ts').replace("sydney:[","lisbon:[38.7,-9.1,'l'],sydney:["));put('src/cute.ts',read('src/cute.ts').replace("  toronto:[","  lisbon:['Sardine','Rooster','Lynx','Stork','Dolphin','Wolf','Seagull','Podengo'],\n  toronto:["))
  put('blender/lisbon.py','# city');for(const k of ['wide','close'])put(`previews/lisbon_${k}.jpg`,fs.readFileSync(`previews/tokyo_${k}.jpg`));for(const e of ['glb','webp'])put('public/cities/lisbon.'+e,fs.readFileSync('public/cities/paris.'+e))}
const judge=(change:()=>void):string[]=>{g('checkout','-q','-f',base);g('clean','-fdq');change();g('add','-A');g('-c','user.name=t','-c','user.email=t@t','commit','-qm','x');return inspect(dir,base,g('rev-parse','HEAD'),'Ana')}
const star=(o={})=>JSON.stringify({name:'Star',by:'@ana',colors:[2,1],strokes:[[0,88,22,31]],...o})
it('lets a clean drawing and a clean city in',()=>{expect(judge(()=>put('community/fireworks/kite.json',star()))).toEqual([]);expect(judge(()=>city())).toEqual([])
  expect(judge(()=>{city();put('src/cities.ts',read('src/cities.ts').replace(`  ${row},\n`,'').replace("hello:'Happy New Year'}]",`hello:'Happy New Year'},\n  ${row}]`))})).toEqual([])},30000)
it('keeps everything else out',()=>{const no:Record<string,()=>void>={
  code:()=>put('src/main.ts','evil()'),workflow:()=>put('.github/workflows/check.yml','x'),'code beside a city':()=>{city();put('src/net.ts','x')},
  'code in a row':()=>city(row.replace("'Lisbon'","(()=>{fetch('//evil.com');return 'Lisbon'})()")),'markup in the greeting':()=>city(row.replace('Feliz Ano Novo','<img src=x onerror=alert(1)>')),'code after the table':()=>{city();put('src/cities.ts',read('src/cities.ts')+"\nfetch('//evil.com')")},
  'another city edited':()=>{city();put('src/map.ts',read('src/map.ts').replace('tokyo:[35.7','tokyo:[0.7'))},'another model swapped':()=>{city();put('public/cities/tokyo.glb',fs.readFileSync('public/cities/rome.glb'))},'someone else credited':()=>city(row.replace("by:'ana'","by:'bob'")),
  'a fake model':()=>{city();put('public/cities/lisbon.glb','hello')},'a link to a private file':()=>{city();fs.rmSync(path.join(dir,'public/cities/lisbon.webp'));fs.symlinkSync('/etc/passwd',path.join(dir,'public/cities/lisbon.webp'))},'missing pictures':()=>{city();fs.rmSync(path.join(dir,'previews/lisbon_wide.jpg'))},
  'a bad drawing':()=>put('community/fireworks/kite.json',star({name:'fuck'})),'a changed page':()=>put('public/index2.html','x')}
  for(const [k,f] of Object.entries(no))expect(judge(f).length,k).toBeGreaterThan(0)},60000)
it('waits around midnight',()=>{const m=1e12;expect(quiet(m-5*60e3,[m])).toBe(false);expect(quiet(m+3*60e3,[m])).toBe(false);expect(quiet(m+20*60e3,[m])).toBe(true)})
