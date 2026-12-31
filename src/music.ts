// Music for people who are waiting. Written as it plays, so it never loops, and it steps aside for the countdown.
import type {Sound} from './audio'
const hz=(n:number)=>440*2**((n-69)/12)
// Four gentle bars at a time, in D: chord notes as MIDI numbers, bass first
const TURNS=[[[38,57,62,66,69],[33,57,61,64,69],[35,54,59,62,66],[31,55,59,62,66]],[[31,55,59,62,69],[33,57,61,64,69],[38,57,62,66,69],[35,54,59,62,69]],[[35,54,59,62,66],[31,55,59,62,66],[38,57,62,66,69],[33,57,61,64,71]],[[28,55,59,62,66],[31,55,59,62,69],[38,54,57,62,66],[33,57,62,64,69]]]
const TUNE=[74,76,78,81,83,86,88,90],BAR=3.2
export class Music{private bus?:GainNode;private duckG?:GainNode;private at=0;private bar=0;private turn=TURNS[0];private step=3;private open=false
  constructor(private s:Sound){}
  private setup(c:AudioContext){this.bus=c.createGain();this.bus.gain.value=0;const d=this.duckG=c.createGain(),e=c.createDelay(1),f=c.createGain(),w=c.createGain();e.delayTime.value=.6;f.gain.value=.38;w.gain.value=.35;d.connect(this.bus);d.connect(e);e.connect(f);f.connect(e);e.connect(w);w.connect(this.bus);this.bus.connect(this.s.out!)}
  private tone(t:number,f:number,type:OscillatorType,g:number,up:number,len:number,cut=0){const c=this.s.ctx!,o=c.createOscillator(),v=c.createGain();o.type=type;o.frequency.value=f;o.detune.value=Math.random()*8-4;v.gain.setValueAtTime(0,t);v.gain.linearRampToValueAtTime(g,t+up);v.gain.exponentialRampToValueAtTime(.0004,t+len)
    if(cut){const b=c.createBiquadFilter();b.type='lowpass';b.frequency.value=cut;o.connect(b);b.connect(v)}else o.connect(v);v.connect(this.duckG!);o.start(t);o.stop(t+len+.05)}
  private bell(t:number,n:number,g:number){this.tone(t,hz(n),'sine',g,.006,2.2);this.tone(t,hz(n)*2.76,'sine',g*.22,.004,.7)}
  /** Steps through a scale rather than jumping about, which is what makes it sound like a tune. */
  private write(t:number,lift:number){if(this.bar%4===0)this.turn=TURNS[Math.random()*TURNS.length|0]
    const c=this.turn[this.bar%4],b=BAR/8;this.tone(t,hz(c[0]),'sine',.2,.08,BAR*1.05);for(const n of c.slice(1))this.tone(t,hz(n),'triangle',.05,.9,BAR*1.5,700+lift*900)
    const busy=.34+lift*.4;for(let i=0;i<8;i++)if(i%4===0?Math.random()<.85:Math.random()<busy){this.step=Math.max(0,Math.min(TUNE.length-1,this.step+(Math.random()*3|0)-1));let n=TUNE[this.step];if(i%4===0)n=c[2+(Math.random()*3|0)]+(this.step>3?24:12);this.bell(t+i*b+Math.random()*.012,n,.055+(i%4===0?.02:0))}
    if(lift>.05)for(let i=0;i<4;i++)this.tone(t+i*BAR/4,hz(c[0]+12),'triangle',.12*lift,.01,.45,500)
    this.bar++}
  duck(){const c=this.s.ctx;if(!c||!this.duckG)return;const g=this.duckG.gain,t=c.currentTime;g.cancelScheduledValues(t);g.setTargetAtTime(.45,t,.03);g.setTargetAtTime(1,t+.9,.7)}
  /** Safe to call every frame. to = seconds until midnight. */
  tick(to:number,show:boolean){const c=this.s.ctx;if(!c||!this.s.out||c.state!=='running')return;if(!this.bus)this.setup(c)
    const on=!show&&!document.hidden,t=c.currentTime;if(on!==this.open){this.open=on;this.bus!.gain.cancelScheduledValues(t);this.bus!.gain.setTargetAtTime(on?.75:0,t,on?1.6:1.1);if(on)this.at=Math.max(this.at,t+.1)}
    if(!on)return;if(this.at<t)this.at=t+.05;while(this.at<t+.5){this.write(this.at,to>0&&to<120?1-to/120:0);this.at+=BAR}}}
