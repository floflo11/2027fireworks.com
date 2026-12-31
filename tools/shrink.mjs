// Re-encode a baked light map until it is under the phone budget: node tools/shrink.mjs tokyo [KB]
import sharp from 'sharp'; import fs from 'fs';
const [,,c,kb='620']=process.argv,f=`public/cities/${c}.webp`,src=fs.readFileSync(f);
if(src.length>kb*1024)for(let q=80;q>=56;q-=4){const o=await sharp(src).webp({quality:q,effort:6}).toBuffer();if(o.length<=kb*1024||q===56){fs.writeFileSync(f,o);console.log(c,'webp',src.length/1024|0,'->',o.length/1024|0,'q',q);break}}
