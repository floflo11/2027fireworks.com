import {expect,it} from 'vitest'; import {AULD} from '../src/music'
it('Auld Lang Syne has sixteen full bars and ends at home',()=>{expect(AULD.length).toBe(16);for(const b of AULD)expect(b.reduce((n,x)=>n+x[1],0)).toBe(4);expect(AULD[15]).toEqual([[0,4]]);expect(AULD[1]).toEqual(AULD[5])})
