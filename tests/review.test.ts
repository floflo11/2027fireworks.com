import {expect,it} from 'vitest'; import fs from 'fs'
// @ts-expect-error plain script
import {checkDesign} from '../tools/review.mjs'
const ok={name:'Star',by:'@ana',colors:[2,1],strokes:[[0,88,22,31]]},c=(o:object)=>checkDesign(JSON.stringify({...ok,...o}),'Ana')
it('accepts a good design and names what is wrong with others',()=>{expect(c({})).toEqual([]);for(const o of [{by:'@someone'},{name:'visit evil.com'},{name:'x'.repeat(30)},{colors:[9,1]},{strokes:[[0,900,1,1]]},{strokes:'x'},{run:'code'}])expect(c(o).length).toBe(1);expect(checkDesign('{','a')).toEqual(['not valid JSON'])})
it('accepts every design already in the sky',()=>{for(const f of fs.readdirSync('community/fireworks')){const t=fs.readFileSync('community/fireworks/'+f,'utf8');expect(checkDesign(JSON.stringify({...JSON.parse(t),by:'@ana'}),'ana'),f).toEqual([])}})
