// Drop triangles that hang past the tray rim from raw/<city>.glb without a new bake: node tools/clip.mjs tokyo 780
import {NodeIO} from '@gltf-transform/core'; import {ALL_EXTENSIONS} from '@gltf-transform/extensions';
const [,,c,r]=process.argv,R=+r,U=R/520,lim=R-4*U,io=new NodeIO().registerExtensions(ALL_EXTENSIONS),d=await io.read(`raw/${c}.glb`);
for(const m of d.getRoot().listMeshes())if(m.getName().startsWith('lit'))for(const p of m.listPrimitives()){
  const P=p.getAttribute('POSITION'),I=p.getIndices(),n=I?I.getCount():P.getCount(),C=p.getAttribute('COLOR_0'),out=[],a=[],t=[];let cut=0;
  const at=i=>I?I.getScalar(i):i;C.getElement(at(0),t);        // the tray is the first thing in the mesh, so this is its colour
  for(let i=0;i<n;i+=3){const q=[at(i),at(i+1),at(i+2)];let x=0,z=0;for(const j of q){P.getElement(j,a);x+=a[0]/3;z+=a[2]/3}
    const k=C.getElement(q[0],[]),tray=k.slice(0,3).every((v,h)=>Math.abs(v-t[h])<.004);if(tray||Math.hypot(x,z)<lim)out.push(...q);else cut++}
  p.setIndices(d.createAccessor().setType('SCALAR').setArray(new Uint32Array(out)).setBuffer(d.getRoot().listBuffers()[0]));console.log(c,'cut',cut,'of',n/3)}
await io.write(`raw/${c}.glb`,d);
