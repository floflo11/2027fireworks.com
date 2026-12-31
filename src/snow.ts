// Slow falling snow for winter cities. All motion is in the shader, so it costs almost nothing.
import * as THREE from 'three'
export function snow(n=900){const p=new Float32Array(n*3);for(let i=0;i<n;i++){const a=Math.random()*6.283,r=5.2*Math.sqrt(Math.random());p.set([Math.cos(a)*r,Math.random()*6,Math.sin(a)*r],i*3)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3))
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:{value:0}},vertexShader:`uniform float t;varying float a;void main(){vec3 p=position;float k=fract(p.x*7.3+p.z*3.1);p.y=mod(p.y-t*(.16+.14*k),6.);p.x+=sin(t*.5+k*20.)*.14;p.z+=cos(t*.4+k*31.)*.14;a=smoothstep(6.,4.6,p.y)*smoothstep(0.,.3,p.y)*(.35+.45*k);vec4 v=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*v;gl_PointSize=clamp((26.+22.*k)/-v.z,1.5,7.);}`,
    fragmentShader:`varying float a;void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(vec3(.8,.87,1.),a*smoothstep(.5,.1,d));}`})
  const o=new THREE.Points(g,m);o.frustumCulled=false;return{o,tick:(t:number)=>{m.uniforms.t.value=t%6000}}}
