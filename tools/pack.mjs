// raw/<city>.glb -> public/cities/<city>.glb, merged vertices + meshopt
import {NodeIO} from '@gltf-transform/core'; import {ALL_EXTENSIONS} from '@gltf-transform/extensions';
import {weld,prune,dedup,meshopt} from '@gltf-transform/functions'; import {MeshoptEncoder,MeshoptDecoder} from 'meshoptimizer'; import fs from 'fs';
await MeshoptEncoder.ready;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder});
for(const f of fs.readdirSync('raw').filter(f=>f.endsWith('.glb')&&(!process.argv[2]||f.startsWith(process.argv[2])))){
  const d=await io.read('raw/'+f); await d.transform(dedup(),weld(),prune({keepAttributes:true}),meshopt({encoder:MeshoptEncoder,level:'high',quantizePosition:14,quantizeTexcoord:14}));
  await io.write('public/cities/'+f,d); console.log(f,(fs.statSync('raw/'+f).size/1024|0)+'K ->',(fs.statSync('public/cities/'+f).size/1024|0)+'K');}
