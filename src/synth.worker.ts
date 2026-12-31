// Works out the sounds away from the page, so the picture never stutters while they are made.
import {make,echo,type Clip} from './synth'
onmessage=(e:MessageEvent<{echo:[number,number];jobs:(readonly [string,number])[]}>)=>{
  const send=(k:string,i:number,clip:Clip)=>postMessage({k,i,clip},{transfer:clip.ch.map(c=>c.buffer as ArrayBuffer)})
  send('echo',0,echo(...e.data.echo));for(const [k,i] of e.data.jobs)send(k,i,make(k,i));close()}
