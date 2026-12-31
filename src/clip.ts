import type {World} from './world'; import type {Sound} from './audio'
/** Records an 8 s, 720x1280 clip with the caption burned in. */
export async function record(w:World,s:Sound,city:string,line:string,stop:Promise<void>,show:(c:HTMLCanvasElement)=>void,ms=8000):Promise<File>{
  const type=['video/mp4;codecs=avc1.42E01E,mp4a.40.2','video/mp4','video/webm;codecs=vp9,opus','video/webm'].find(t=>window.MediaRecorder?.isTypeSupported(t));if(!type)throw new Error('This browser can\'t record clips. Try Chrome or Safari.')
  const cv=document.createElement('canvas');cv.width=720;cv.height=1280;const x=cv.getContext('2d')!;w.rec=true;w.size();document.body.classList.add('rec');show(cv)
  try{const st=cv.captureStream(30);if(s.tap)st.addTrack(s.tap.stream.getAudioTracks()[0]);const rec=new MediaRecorder(st,{mimeType:type,videoBitsPerSecond:9e6}),parts:Blob[]=[];rec.ondataavailable=e=>e.data.size&&parts.push(e.data)
    const end=performance.now()+ms;w.after=()=>{x.drawImage(w.canvas,0,0,720,1280);x.textAlign='left';x.fillStyle='#f8ecd6';x.shadowColor='#060a1c';x.shadowBlur=18;x.font='92px Federo';x.fillText(city,48,140);x.font='38px Federo';x.fillStyle='#ffd9a0';x.fillText(line,52,196);x.font='28px "Familjen Grotesk Variable"';x.fillStyle='#f8ecd6';x.fillText(location.host,52,1236);x.shadowBlur=0}
    const stopped=new Promise<void>(r=>rec.onstop=()=>r());rec.start(500);await Promise.race([stop,new Promise(r=>setTimeout(r,Math.max(0,end-performance.now())))]);rec.stop();await stopped
    st.getVideoTracks().forEach(t=>t.stop());return new File(parts,`2027fireworks-${city.toLowerCase().replace(/ /g,'-')}.${type.includes('mp4')?'mp4':'webm'}`,{type:type.split(';')[0]})
  }finally{w.after=undefined;w.rec=false;document.body.classList.remove('rec');w.size()}}
