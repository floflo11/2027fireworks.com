// Natural Earth land (public domain) -> public/map.svg. Same projection as src/map.ts: x = lon+180, y = (76-lat)*1.2
import fs from 'fs'; import {feature} from 'topojson-client'
const t=JSON.parse(fs.readFileSync('node_modules/world-atlas/land-110m.json')),g=feature(t,t.objects.land),polys=(g.features??[g]).flatMap(f=>f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates)
// Follow each coast without jumping at the date line, then draw it again on the other side if it runs off the map
const whole=r=>{let p=null;return r.map(([x,y])=>{if(p!==null){while(x-p>180)x-=360;while(x-p<-180)x+=360}p=x;return[x,y]})}
const draw=r=>'M'+r.map(([x,y])=>`${+(x+180).toFixed(1)} ${+((76-y)*1.2).toFixed(1)}`).join('L')+'Z'
const d=polys.flat().filter(r=>Math.max(...r.map(p=>p[1]))>-55).map(whole).flatMap(r=>{const lo=Math.min(...r.map(p=>p[0])),hi=Math.max(...r.map(p=>p[0]));return[r,...(lo<-180.01?[r.map(([x,y])=>[x+360,y])]:[]),...(hi>180.01?[r.map(([x,y])=>[x-360,y])]:[])]}).map(draw).join('')
fs.writeFileSync('public/map.svg',`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 152"><path d="${d}" fill="#1c2857" stroke="#8a6a3c" stroke-width=".35" stroke-linejoin="round"/></svg>`)
console.log(d.length)
