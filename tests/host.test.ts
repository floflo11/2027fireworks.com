import {expect,test} from 'vitest'
import {hostLine,reply,hostName} from '../server/host'
import {CITIES,midnight} from '../src/cities'
import {chatProblem} from '../server/words'
const c=CITIES.find(c=>c.id==='tokyo')!,t=midnight(c),calm={people:3,lastTalk:0,lastBot:0,mark:0,last:''}
test('the host calls each countdown mark once',()=>{const said:string[]=[];let mark=0,last='',lastBot=0
  for(let now=t-12*6e4;now<t+4*6e4;now+=2e4){const l=hostLine(c,{...calm,now,mark,last,lastBot});if(l){last=l.x;lastBot=now;if(l.mark){mark=l.mark;said.push(l.x)}else expect(now<t-9e4).toBe(true)}}
  expect(said.map(s=>s.split(/[ !]/)[0])).toEqual(['Ten','Five','Two','One'])})
test('the host stays out of a live conversation and never nags',()=>{const now=t-5*36e5
  expect(hostLine(c,{...calm,now,lastTalk:now-1e4})).toBeNull();expect(hostLine(c,{...calm,now,lastBot:now-3e4})).toBeNull();expect(hostLine(c,{...calm,now})).not.toBeNull()})
test('every tip in every city is readable and clean',()=>{for(const c of CITIES)for(let now=t-20*36e5;now<t+20*36e5;now+=17*6e4){const l=hostLine(c,{...calm,now});if(l){expect(l.x).not.toMatch(/undefined|NaN|-\d/);expect(chatProblem(l.x),l.x).toBeNull()}}})
test('it answers hellos, admits to being a bot, ignores the rest',()=>{expect(reply(c,'Hello!',1)).toBeTruthy();expect(reply(c,'happy new year all',2)).toBeTruthy();expect(reply(c,'are you a bot?',1)).toMatch(/I'm a bot/);expect(reply(c,'that one was pretty',1)).toBeNull();expect(reply(c,'this is hiking',1)).toBeNull();expect(hostName('sydney')).toBe('Koala')})
