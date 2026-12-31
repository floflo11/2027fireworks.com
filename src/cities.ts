export interface City{id:string;name:string;tz:string;off:number;ready:boolean;tray:number;hello:string;/** GitHub name of whoever built it */by?:string;/** Falling snow */snow?:boolean}
// In midnight order. tray = radius of the model's base in metres; every city is scaled to fit the same tray on screen.
// off = hours ahead of UTC on 1 January 2027.
export const CITIES:City[]=[
  {id:'auckland',name:'Auckland',tz:'Pacific/Auckland',off:13,tray:520,ready:true,hello:'Happy New Year'},
  {id:'sydney',name:'Sydney',tz:'Australia/Sydney',off:11,tray:520,ready:true,hello:'Happy New Year'},
  {id:'tokyo',name:'Tokyo',tz:'Asia/Tokyo',off:9,tray:780,ready:true,hello:'あけましておめでとう'},
  {id:'seoul',name:'Seoul',tz:'Asia/Seoul',off:9,tray:800,ready:true,hello:'새해 복 많이 받으세요'},
  {id:'shanghai',name:'Shanghai',tz:'Asia/Shanghai',off:8,tray:830,ready:true,hello:'新年快乐'},
  {id:'beijing',name:'Beijing',tz:'Asia/Shanghai',off:8,tray:150,ready:true,hello:'新年快乐',snow:true,by:'floflo11'},
  {id:'chongqing',name:'Chongqing',tz:'Asia/Shanghai',off:8,tray:680,ready:true,hello:'新年快乐'},
  {id:'hongkong',name:'Hong Kong',tz:'Asia/Hong_Kong',off:8,tray:800,ready:true,hello:'新年快樂'},
  {id:'taipei',name:'Taipei',tz:'Asia/Taipei',off:8,tray:690,ready:true,hello:'新年快樂'},
  {id:'singapore',name:'Singapore',tz:'Asia/Singapore',off:8,tray:470,ready:true,hello:'Happy New Year'},
  {id:'mumbai',name:'Mumbai',tz:'Asia/Kolkata',off:5.5,tray:360,ready:true,hello:'नया साल मुबारक'},
  {id:'dubai',name:'Dubai',tz:'Asia/Dubai',off:4,tray:1080,ready:true,hello:'سنة جديدة سعيدة'},
  {id:'istanbul',name:'Istanbul',tz:'Europe/Istanbul',off:3,tray:470,ready:true,hello:'Mutlu yıllar'},
  {id:'cairo',name:'Cairo',tz:'Africa/Cairo',off:2,tray:560,ready:true,hello:'سنة جديدة سعيدة'},
  {id:'paris',name:'Paris',tz:'Europe/Paris',off:1,tray:500,ready:true,hello:'Bonne année'},
  {id:'rome',name:'Rome',tz:'Europe/Rome',off:1,tray:400,ready:true,hello:'Buon anno'},
  {id:'london',name:'London',tz:'Europe/London',off:0,tray:440,ready:true,hello:'Happy New Year'},
  {id:'rio',name:'Rio de Janeiro',tz:'America/Sao_Paulo',off:-3,tray:640,ready:true,hello:'Feliz Ano Novo'},
  {id:'newyork',name:'New York',tz:'America/New_York',off:-5,tray:730,ready:true,hello:'Happy New Year'},
  {id:'toronto',name:'Toronto',tz:'America/Toronto',off:-5,tray:780,ready:true,hello:'Happy New Year'},
  {id:'chicago',name:'Chicago',tz:'America/Chicago',off:-6,tray:760,ready:true,hello:'Happy New Year'},
  {id:'sanfrancisco',name:'San Francisco',tz:'America/Los_Angeles',off:-8,tray:880,ready:true,hello:'Happy New Year'}]
export const midnight=(c:City)=>Date.UTC(2027,0,1)-c.off*3600e3
/** The visitor's own time zone if we have it, else the nearest offset, preferring the same part of the world. */
export function guess(offsetHours:number,zone='',list=CITIES.filter(c=>c.ready)){
  const part=zone.split('/')[0],far=(c:City)=>Math.abs(c.off-offsetHours)*2+(c.tz.split('/')[0]===part?0:1)
  return list.find(c=>c.tz===zone.replace('Calcutta','Kolkata'))??[...list].sort((a,b)=>far(a)-far(b))[0]}
