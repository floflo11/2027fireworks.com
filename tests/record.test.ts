import {expect,test,vi} from 'vitest'
import {Recorder,owner} from '../server/record'
const store=()=>{const m=new Map<string,any>();return{m,get:async(k:string)=>m.get(k),put:async(k:string,v:any)=>void m.set(k,structuredClone(v)),list:async(o:any)=>new Map([...m].filter(([k])=>k.startsWith(o.prefix)&&k>=(o.start??'')&&k<(o.end??'~')).sort().slice(0,o.limit))}}
const r={k:'peony',a:1,b:2,x:0,h:50,z:50,s:1} as any
test('launches are saved in batches, and the busiest crowd is kept',async()=>{vi.useFakeTimers();vi.setSystemTime(1798700000000);const s=store();let n=7;const rec=new Recorder(s as any,()=>n)
  rec.shot({at:Date.now(),r,n:'Ana',u:'a'});rec.said();n=9;rec.shot({at:Date.now(),r,n:'Bo',u:'b'});expect(s.m.size).toBe(0);await vi.advanceTimersByTimeAsync(15001)
  await rec.crowd(9);await rec.crowd(4);const d=await rec.read(0,4e13);expect(d.chunks).toHaveLength(1);expect(d.chunks[0]).toMatchObject({p:9,says:1});expect(d.chunks[0].g.map(g=>g.n)).toEqual(['Ana','Bo']);expect(d.peak?.c).toBe(9);expect(d.next).toBeNull();vi.useRealTimers()})
test('long nights come back in pages, with nothing lost or repeated',async()=>{const s=store(),rec=new Recorder(s as any,()=>1);for(let i=0;i<25;i++)await s.put('log:'+String(1e12+i*15e3).padStart(14,'0'),{p:1,says:0,g:[{at:i,r,n:'',u:''}]})
  let from:number|null=0;const got:number[]=[];while(from!==null){const d:any=await rec.read(from,4e13,10);got.push(...d.chunks.flatMap((c:any)=>c.g.map((g:any)=>g.at)));from=d.next}expect(got).toEqual(Array.from({length:25},(_,i)=>i))})
test('only the owner can download',async()=>{const q=(a?:string)=>new Request('https://x',a?{headers:{Authorization:a}}:{}),k='k'.repeat(40)
  expect(await owner(q('Bearer '+k),k)).toBe(true);for(const a of [undefined,'Bearer ','Bearer x','Bearer undefined',k])expect(await owner(q(a),k)).toBe(false);expect(await owner(q('Bearer undefined'),undefined)).toBe(false)})
