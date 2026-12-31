// "Auld Lang Syne" (traditional, public domain), played as it goes: a music box while people wait,
// then the orchestra (public/show.m4a, made by tools/anthem.mjs) carries the countdown and the show. A few freely written bars between verses keep it from wearing thin.
import type {Sound} from './audio'; import {AULD,recordingAt} from './score'
declare const SHOW_FILE:string
const hz=(n:number)=>440*2**((n-69)/12)
// Four gentle bars at a time, in D: chord notes as MIDI numbers, bass first
const TURNS=[[[38,57,62,66,69],[33,57,61,64,69],[35,54,59,62,66],[31,55,59,62,66]],[[31,55,59,62,69],[33,57,61,64,69],[38,57,62,66,69],[35,54,59,62,69]],[[35,54,59,62,66],[31,55,59,62,66],[38,57,62,66,69],[33,57,61,64,71]],[[28,55,59,62,66],[31,55,59,62,69],[38,54,57,62,66],[33,57,62,64,69]]]
const TUNE=[74,76,78,81,83,86,88,90],BAR=2.5
// Two chords a bar, bass first: D, A7, G, B minor
const D=[38,57,62,66],A=[33,55,61,64],G=[31,55,59,62],Bm=[35,54,59,62],UNDER=[[D,D],[A,A],[D,D],[G,G],[D,D],[A,A],[Bm,G],[D,D]],REST=7
export class Music{private bus?:GainNode;private duckG?:GainNode;private at=0;private bar=0;private turn=TURNS[0];private step=3;private open=false;private song=0
  constructor(private s:Sound){}
  private setup(c:AudioContext){this.bus=c.createGain();this.bus.gain.value=0;const d=this.duckG=c.createGain(),e=c.createDelay(1),f=c.createGain(),w=c.createGain();e.delayTime.value=.6;f.gain.value=.38;w.gain.value=.35;d.connect(this.bus);d.connect(e);e.connect(f);f.connect(e);e.connect(w);w.connect(this.bus);this.bus.connect(this.s.out!)}
  private tone(t:number,f:number,type:OscillatorType,g:number,up:number,len:number,cut=0){const c=this.s.ctx!,o=c.createOscillator(),v=c.createGain();o.type=type;o.frequency.value=f;o.detune.value=Math.random()*8-4;v.gain.setValueAtTime(0,t);v.gain.linearRampToValueAtTime(g,t+up);v.gain.exponentialRampToValueAtTime(.0004,t+len)
    if(cut){const b=c.createBiquadFilter();b.type='lowpass';b.frequency.value=cut;o.connect(b);b.connect(v)}else o.connect(v);v.connect(this.duckG!);o.start(t);o.stop(t+len+.05)}
  private bell(t:number,n:number,g:number){this.tone(t,hz(n),'sine',g,.006,2.2);this.tone(t,hz(n)*2.76,'sine',g*.22,.004,.7)}
  /** One bar. The song is a pick-up bar, sixteen bars of tune, then a short rest. big: 0 waiting, 1 after midnight. */
  bar4(t:number,lift:number,big:boolean){const n=this.song++%(17+REST),verse=Math.floor((this.song-1)/(17+REST)),beat=BAR/4
    const sing=(at:number,semi:number,len:number)=>{const m=74+semi,w=at+Math.random()*.01;this.bell(w,big||verse%2===0?m:m+12,big?.13:.1);if(big){this.bell(w,m+12,.05);this.tone(w,hz(m),'sawtooth',.05,.05,len*beat*1.25,1900);this.tone(w,hz(m-12),'sawtooth',.045,.07,len*beat*1.25,1300)}else if(verse%2)this.tone(w,hz(m),'triangle',.05,.12,len*beat*1.3,1500)}
    if(n===0){for(const c of D)this.tone(t,hz(c),'triangle',.05,.4,BAR*1.3,900);sing(t+beat*3,-5,1);return}
    if(n>16)return this.write(t,lift)
    let b=0;for(const [semi,len] of AULD[n-1]){sing(t+b*beat,semi,len);b+=len}
    const [c1,c2]=UNDER[(n-1)%8];[c1,c2].forEach((c,h)=>{const at=t+h*2*beat;if(h&&c===c1&&!big&&lift<.05)return
      this.tone(at,hz(c[0]),'sine',big?.26:.2,.02,beat*2.6);for(const x of c.slice(1))this.tone(at,hz(x),'triangle',big?.07:.05,big?.04:.3,beat*(c1===c2&&!big?4.6:2.6),900+(big?1300:lift*900))
      if(big||lift>.05)for(let q=0;q<2;q++)for(const x of c.slice(2))this.tone(at+(q+.5)*beat,hz(x+12),'triangle',big?.045:.05*lift,.008,.3,2400)})
    // a light run of bells under the long notes
    if(big||verse%2)for(let q=0;q<8;q++)if(AULD[n-1].length<3||big&&q%2)this.bell(t+q*beat/2,c1[1+q%3]+24,big?.022:.018)}
  /** Free bars: steps through a scale rather than jumping about, which is what makes it sound like a tune. */
  private write(t:number,lift:number){if(this.bar%4===0)this.turn=TURNS[Math.random()*TURNS.length|0]
    const c=this.turn[this.bar%4],b=BAR/8;this.tone(t,hz(c[0]),'sine',.2,.08,BAR*1.05);for(const n of c.slice(1))this.tone(t,hz(n),'triangle',.05,.9,BAR*1.5,700+lift*900)
    const busy=.34+lift*.4;for(let i=0;i<8;i++)if(i%4===0?Math.random()<.85:Math.random()<busy){this.step=Math.max(0,Math.min(TUNE.length-1,this.step+(Math.random()*3|0)-1));let n=TUNE[this.step];if(i%4===0)n=c[2+(Math.random()*3|0)]+(this.step>3?24:12);this.bell(t+i*b+Math.random()*.012,n,.055+(i%4===0?.02:0))}
    if(lift>.05)for(let i=0;i<4;i++)this.tone(t+i*BAR/4,hz(c[0]+12),'triangle',.12*lift,.01,.45,500)
    this.bar++}
  duck(){const c=this.s.ctx;if(!c||!this.duckG)return;const g=this.duckG.gain,t=c.currentTime;g.cancelScheduledValues(t);g.setTargetAtTime(.45,t,.03);g.setTargetAtTime(1,t+.9,.7)}
  // ---- the orchestra ----
  private film?:AudioBuffer;private asked=0;private src?:AudioBufferSourceNode;private gain?:GainNode;private t0=0;private checked=0
  private fetchFilm(c:AudioContext){if(this.film||performance.now()<this.asked)return;this.asked=performance.now()+15e3;fetch('/show.m4a?v='+SHOW_FILE).then(r=>r.ok?r.arrayBuffer():Promise.reject()).then(b=>c.decodeAudioData(b)).then(b=>this.film=b).catch(()=>{})}
  private rest(c:AudioContext,fade=.25){if(!this.src)return;this.gain!.gain.cancelScheduledValues(c.currentTime);this.gain!.gain.setTargetAtTime(0,c.currentTime,fade/3);try{this.src.stop(c.currentTime+fade*2)}catch{};this.src=undefined}
  /** Keeps the recording on the show's clock. Late arrivals join in the right bar, and a drifting clock is pulled back. */
  private orchestra(c:AudioContext,since:number):boolean{const p=recordingAt(since);if(p===null||document.hidden||!this.film){this.rest(c,.6);this.s.under=1;return false}
    const t=c.currentTime,late=c.outputLatency||c.baseLatency||0;if(this.src&&t-this.checked<1)return true;this.checked=t
    if(this.src&&Math.abs(t-this.t0-(p+late))<.09)return true
    this.rest(c,.08);const src=this.src=c.createBufferSource(),v=this.gain=c.createGain();src.buffer=this.film;src.connect(v);v.connect(this.s.out!);v.gain.setValueAtTime(0,t);v.gain.linearRampToValueAtTime(1.15,t+.06)
    const from=Math.max(0,p+late);src.start(t,from);this.t0=t-from;this.s.under=.5;return true}
  /** Safe to call every frame. to = seconds until midnight, since = seconds since the nearest show began (negative before it). */
  tick(to:number,since:number){const c=this.s.ctx;if(!c||!this.s.out||c.state!=='running')return;if(!this.bus)this.setup(c);if(since>-150&&since<300)this.fetchFilm(c)
    const band=this.orchestra(c,since),between=since>112&&since<236,big=since>6&&since<300,on=!band&&(since<-12||since>6)&&!document.hidden,t=c.currentTime;if(on!==this.open){this.open=on;this.bus!.gain.cancelScheduledValues(t);this.bus!.gain.setTargetAtTime(on?(big&&!between?1.25:.8):0,t,!on?.8:big?.3:1.2);if(on){this.song=0;this.at=Math.max(this.at,t+.1)}}
    if(!on)return;if(this.at<t)this.at=t+.05;while(this.at<t+.5){if(between&&this.film)this.write(this.at,.15);else this.bar4(this.at,to>0&&to<120?1-to/120:0,big);this.at+=BAR}}}
