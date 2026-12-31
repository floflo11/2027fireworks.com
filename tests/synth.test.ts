import {describe,it,expect} from 'vitest'
import {shell,tone,lift,whistle,whoosh,tick,bell,cheer,water,echo,type Clip} from '../src/synth'
import {KINDS} from '../src/recipe'
const peak=(c:Clip)=>c.ch.reduce((m,o)=>o.reduce((a,x)=>Math.max(a,Math.abs(x)),m),0)
const energy=(o:Float32Array,a=0,b=o.length)=>{let e=0;for(let i=a;i<b;i++)e+=o[i]*o[i];return e}
// share of energy in sample-to-sample change: a cheap measure of brightness
const bright=(o:Float32Array,a=0,b=o.length)=>{let d=0;for(let i=a+1;i<b;i++)d+=(o[i]-o[i-1])**2;return d/energy(o,a,b)}
describe('synth',()=>{
  const all:Record<string,Clip>={tone:tone('draw'),lift:lift(0),whistle:whistle(0),whoosh:whoosh(0),tick:tick(),bell:bell(),cheer:cheer(0),water:water(),echo:echo(48000,2.8)}
  for(const k of KINDS)all[k]=shell(k,0)
  it('is finite, never over full scale, and ends in silence',()=>{for(const [k,c] of Object.entries(all)){const p=peak(c);expect(Number.isFinite(p),k).toBe(true);expect(p,k).toBeLessThanOrEqual(.901);expect(p,k).toBeGreaterThan(.5);if(k!=='water')expect(Math.abs(c.ch[0].at(-1)!),k).toBeLessThan(.002)}})
  it('gives each kind its own character',()=>{const s=(k:string)=>all[k].ch[0],R=32000
    expect(bright(s('ring'),0,R*.2)).toBeGreaterThan(bright(s('peony'),0,R*.2)*1.5)
    expect(bright(s('palm'),0,R*.2)).toBeLessThan(bright(s('peony'),0,R*.2)*.6)
    expect(bright(s('willow'),R*2,R*3)).toBeGreaterThan(.2)
    for(const k of ['heart','draw','word'])expect(bright(s(k),0,R*.2),k).toBeLessThan(bright(s('peony'),0,R*.2))})
  it('makes takes that differ, and the same take every time',()=>{expect(shell('peony',1).ch[0]).not.toEqual(all.peony.ch[0]);expect(shell('peony',0).ch[0]).toEqual(all.peony.ch[0])})
  it('loops the water without a click',()=>{for(const o of all.water.ch){let step=0;for(let i=1;i<o.length;i++)step=Math.max(step,Math.abs(o[i]-o[i-1]));expect(Math.abs(o[0]-o.at(-1)!)).toBeLessThan(step)}})
})
