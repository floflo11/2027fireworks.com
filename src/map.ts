// The world map: point anywhere, get the nearest city. The spot never leaves the browser.
import type {City} from './cities'
export const W=360,H=152
export const xy=(lat:number,lon:number)=>({x:lon+180,y:(76-lat)*1.2})
/** Latitude, longitude and which side of the dot the name sits on. */
export const SPOTS:Record<string,[number,number,'l'|'r'|'t'|'b']>={
  auckland:[-36.8,174.8,'l'],sydney:[-33.9,151.2,'l'],tokyo:[35.7,139.7,'r'],seoul:[37.6,127,'t'],shanghai:[31.2,121.5,'r'],beijing:[39.9,116.4,'l'],chongqing:[29.6,106.6,'l'],hongkong:[22.3,114.2,'b'],taipei:[25,121.6,'r'],singapore:[1.35,103.8,'r'],
  mumbai:[19.1,72.9,'l'],dubai:[25.2,55.3,'r'],istanbul:[41,29,'r'],cairo:[30,31.2,'b'],paris:[48.9,2.4,'r'],rome:[41.9,12.5,'l'],london:[51.5,-.1,'l'],rio:[-22.9,-43.2,'r'],
  newyork:[40.7,-74,'r'],toronto:[43.7,-79.4,'t'],chicago:[41.9,-87.6,'l'],sanfrancisco:[37.8,-122.4,'l']}
const R=Math.PI/180
const gap=(a:number,b:number,c:number,d:number)=>Math.sin((c-a)*R/2)**2+Math.cos(a*R)*Math.cos(c*R)*Math.sin((d-b)*R/2)**2
export const nearest=(lat:number,lon:number,ids=Object.keys(SPOTS))=>ids.reduce((m,i)=>gap(lat,lon,SPOTS[i][0],SPOTS[i][1])<gap(lat,lon,SPOTS[m][0],SPOTS[m][1])?i:m)

export function worldMap(dlg:HTMLDialogElement,cities:City[],here:City,info:(c:City)=>{n:number;when:string;open:boolean}){
  const $=<T extends Element>(s:string)=>dlg.querySelector(s) as T,box=$<HTMLElement>('#globe'),land=$<HTMLElement>('#land'),svg=$<SVGSVGElement>('#land svg'),go=$<HTMLButtonElement>('#go'),ids=cities.map(c=>c.id)
  let pick=here,mouse=false,timer=0
  for(const c of cities){const [a,o,s]=SPOTS[c.id],p=xy(a,o),b=document.createElement('button');b.className=s;b.dataset.c=c.id;b.style.left=p.x/W*100+'%';b.style.top=p.y/H*100+'%';land.append(b)}
  const jump=()=>{if(pick===here)dlg.close();else location.href='/'+pick.id}
  function draw(){for(const c of cities){const b=land.querySelector<HTMLElement>(`[data-c=${c.id}]`)!,i=info(c);b.innerHTML=`<span>${c.name}${i.n?` <i>${i.n.toLocaleString()}</i>`:''}</span>`;b.classList.toggle('on',c===pick);b.classList.toggle('new',i.open)}
    const i=info(pick);$('#near b').textContent=pick.name;$('#near span').textContent=[i.when,i.n?`${i.n.toLocaleString()} here now`:''].filter(Boolean).join(', ');go.textContent=pick===here?`Stay in ${pick.name}`:`Go to ${pick.name}`}
  /** Lines take the short way round, so they can leave one edge and come in at the other. */
  function aim(x:number,y:number){pick=cities.find(c=>c.id===nearest(76-y/1.2,x-180,ids))!;const [a,o]=SPOTS[pick.id],p=xy(a,o),turn=p.x-x>180?-W:p.x-x<-180?W:0
    svg.innerHTML=[0,turn].slice(0,turn?2:1).map(s=>`<line x1="${x-s}" y1="${y}" x2="${p.x+turn-s}" y2="${p.y}"/>`).join('')+`<circle cx="${x}" cy="${y}" r="1.3"/>`;draw()}
  const at=(e:MouseEvent)=>{const r=land.getBoundingClientRect();return[(e.clientX-r.left)/r.width*W,(e.clientY-r.top)/r.height*H] as const}
  const choose=(e:MouseEvent)=>{const b=(e.target as Element).closest<HTMLElement>('[data-c]');if(b){pick=cities.find(c=>c.id===b.dataset.c)!;svg.innerHTML='';draw()}else aim(...at(e))}
  land.onpointerdown=e=>{mouse=e.pointerType==='mouse'}
  land.onpointermove=e=>{if(e.pointerType==='mouse')choose(e)}
  land.onclick=e=>{choose(e);if(mouse||e.detail===0)jump()}
  land.addEventListener('focusin',e=>{if((e.target as Element).matches(':focus-visible'))choose(e as unknown as MouseEvent)})
  go.onclick=jump;dlg.addEventListener('close',()=>clearInterval(timer))
  return()=>{pick=here;svg.innerHTML='';draw();dlg.showModal();go.focus({preventScroll:true});box.scrollLeft=(SPOTS[here.id][1]+180)/W*land.offsetWidth-box.clientWidth/2;clearInterval(timer);timer=window.setInterval(draw,1000)}
}
