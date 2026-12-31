// community/fireworks/*.json -> src/community.ts, so the page and the server share the same designs
import fs from 'fs'
const dir='community/fireworks/',o=fs.readdirSync(dir).filter(f=>f.endsWith('.json')).sort().map(f=>{const d=JSON.parse(fs.readFileSync(dir+f));return{name:d.name,by:d.by,a:d.colors[0],b:d.colors[1],p:d.strokes}})
fs.writeFileSync('src/community.ts',`// Made by tools/designs.mjs from community/fireworks. Don't edit by hand.\nexport interface Design{name:string;by:string;a:number;b:number;p:number[][]}\nexport const DESIGNS:Design[]=[\n${o.map(d=>'  '+JSON.stringify(d)).join(',\n')}]\n`)
console.log(o.length+' designs')
