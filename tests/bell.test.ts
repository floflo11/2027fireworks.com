import {expect,test,vi} from 'vitest'
vi.mock('cloudflare:workers',()=>({DurableObject:class{}}))
import {pushHost,calendar,publicKey} from '../server/bell'
import {parseRecipe,MAX_POINTS} from '../src/recipe'
import {DESIGNS} from '../src/community'
import {rude} from '../server/words'
test('only real push services are called',()=>{
  for(const u of ['https://fcm.googleapis.com/fcm/send/x','https://updates.push.services.mozilla.com/wpush/v2/x','https://web.push.apple.com/x','https://wns2-by3p.notify.windows.com/w/?token=x'])expect(pushHost(u),u).toBeTruthy()
  for(const u of ['http://fcm.googleapis.com/x','https://evil.com/fcm.googleapis.com','https://fcm.googleapis.com.evil.com/','https://evilpush.apple.com/','https://a@fcm.googleapis.com/','https://fcm.googleapis.com:8443/','https://127.0.0.1/',null,'x'])expect(pushHost(u),String(u)).toBeNull()})
test('the calendar entry starts five minutes before local midnight',async()=>{
  const t=await calendar(new Request('https://x/remind/sydney.ics?sky=3%0d%0aX:1')).text();expect(t).toContain('DTSTART:20261231T125500Z');expect(t).toContain('/sydney?sky=3\r\n');expect(t).not.toContain('X:1')
  expect(calendar(new Request('https://x/remind/nope.ics')).status).toBe(404)})
test('no key means notifications are off, not broken',()=>expect(publicKey({} as any)).toBeNull())
test('every community design is valid and clean',()=>{expect(DESIGNS.length).toBeGreaterThan(0)
  for(const d of DESIGNS){expect(parseRecipe({k:'draw',a:d.a,b:d.b,x:0,h:60,z:70,s:1,p:d.p}),d.name).toMatchObject({p:d.p});expect(d.p.flat().length/2).toBeLessThanOrEqual(MAX_POINTS);expect(rude(d.name)||rude(d.by),d.name).toBe(false)}})
