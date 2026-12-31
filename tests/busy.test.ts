// In a busy sky, do fireworks last long enough to be seen? Counts sparks overwritten before they finish.
import {test,expect} from 'vitest'
import {Fireworks} from '../src/fireworks'
import {KINDS,rand,type Recipe} from '../src/recipe'
const S=20
export function busy(cap:number,perSec:number,secs=20){
  const f=new Fireworks(cap) as any,g=rand(5),A=f.arr as Float32Array;let lost=0,all=0,myLost=0,myAll=0;const owner=new Int8Array(cap),born:any=f.put.bind(f);let clock=0,own=0
  f.put=(...a:any[])=>{const j=(f.i%cap),end=A[j*S+3]+A[j*S+11];all++;if(own)myAll++;if(end>clock&&A[j*S+3]>-1e5){lost++;if(owner[j])myLost++};owner[j]=own;born(...a)}
  const step=1/perSec;let n=0;for(clock=0;clock<secs;clock+=step){own=n++%Math.max(1,Math.round(perSec*2))===0?1:0;const r:Recipe={k:KINDS[g()*6|0],a:1,b:2,x:0,h:50,z:50,s:g()*1e9|0};f.fire(r,clock+1.65,clock,!!own)}
  return{lost:lost/all,mine:myLost/Math.max(1,myAll)}}
for(const [name,cap] of [['computer',16000],['phone',7000]] as const)for(const rate of [2,10,25,80])test(`${name}, ${rate} launches a second`,()=>{const b=busy(cap,rate);console.log(name,rate+'/s','sparks cut short',(b.lost*100).toFixed(0)+'%','of your own',(b.mine*100).toFixed(0)+'%');expect(b.lost).toBeLessThan(.1);expect(b.mine).toBeLessThan(.1)})
