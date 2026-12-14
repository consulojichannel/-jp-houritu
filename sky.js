// Lines represent extracted references from the Civil Code Enforcement Act to the Civil Code.
// The two larger rings are the respective laws. Thin spokes group articles by law.
const rows=[["12", "7", 0], ["13", "7", 0], ["16", "103", 0], ["17", "25", 0], ["17", "29", 0], ["18", "30", 0], ["18", "31", 0], ["18", "30", 0], ["39", "192", 0], ["42", "242", 0], ["44", "268", 0], ["46", "275", 0], ["46", "276", 0], ["49", "370", 0], ["50", "375", 0], ["56", "404", 0], ["56", "419", 0], ["59", "605", 0], ["64", "759", 0], ["64", "760", 0], ["66", "767", 0], ["74", "900", 0], ["75", "900", 0], ["76", "7", 0], ["76", "7", 0], ["77", "7", 0], ["77", "7", 0], ["77", "11", 0], ["77", "908", 0], ["78", "937", 0], ["78", "940", 0], ["78", "942", 0], ["78", "938", 0], ["80", "917", 0], ["80", "918", 0], ["80", "919", 0], ["81", "924", 0], ["81", "927", 0], ["82", "930", 0], ["84", "969", 0], ["85", "974", 0], ["85", "995", 0], ["89", "989", 0], ["90", "1007", 0], ["90", "1008", 0], ["93", "1057", 2], ["93", "1058", 2], ["95", "1132", 2], ["95", "1136", 2], ["95", "1138", 2], ["95", "1145", 2]]
const host=document.getElementById('heroSky'),box=document.getElementById('net'),toggle=document.getElementById('pauseNet')
const reduce=matchMedia('(prefers-reduced-motion:reduce)')
let stopped=reduce.matches,visible=false,angle=0,dx=0,dy=0,tx=0,ty=0,frame,prev=0,engine
const ns='http://www.w3.org/2000/svg'
const pos=[],kinds=[],map=new Map(),lines=[]
function point(x,y,z,k){kinds.push(k);return pos.push([x,y,z])-1}
for(let side=0;side<2;side++){
 const ids=Array.from(new Set(rows.map(v=>v[side]))),cx=side?85:-85
 const center=point(cx,0,0,3)
 ids.forEach((n,j)=>{
 const u=j*2.39996+side,h=1-2*(j+.5)/ids.length,r=Math.sqrt(1-h*h)
 const p=point(cx+94*Math.sin(u)*r,128*h,98*r*Math.cos(u),side?1:0)
 map.set(side+'-'+n,p);lines.push([center,p,0])
 })
}
for(const [a,b,st] of rows){
 const i=map.get('0-'+a),j=map.get('1-'+b)
 if(st===2)kinds[j]=2
 lines.push([i,j,st===2?2:1])
}
const colors=['#d9dbe4','#e8c771','#ff9069','#ffe095']
const svg=document.createElementNS(ns,'svg')
svg.setAttribute('viewBox','-225 -163 450 326');svg.setAttribute('aria-hidden','true')
const node=(tag,attr)=>{const el=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attr))el.setAttribute(k,v);svg.append(el);return el}
const paths=lines.map(([a,b,k])=>node('line',{stroke:['#7188a9','#c0a97b','#ff9560'][k],opacity:[.33,.5,.95][k],'stroke-width':k===2?1.35:.8}))
const dots=pos.map((p,i)=>node('circle',{r:[2.6,2.6,4,6][kinds[i]],fill:colors[kinds[i]],class:kinds[i]>=2?'glow':''}))
host.append(svg)
function draw(){
 const s=Math.sin(angle+dx),c=Math.cos(angle+dx)
 let arr=pos.map(([x,y,z],i)=>{
 let t=c*z-s*x,u=(x*c+s*z),v=y*Math.cos(dy)-t*Math.sin(dy),scale=540/(540-t)
 if(engine){const a=engine[i];a.set(x,y,z).applyAxisAngle(engine.axis,angle+dx).applyAxisAngle(engine.tilt,dy);scale=540/(540-a.z);u=a.x;v=a.y}
 const xy=[u*scale,v*scale]
 dots[i].setAttribute('cx',xy[0]);dots[i].setAttribute('cy',xy[1]);return xy
 })
 lines.forEach(([a,b],i)=>{let path=paths[i];path.setAttribute('x1',arr[a][0]);path.setAttribute('y1',arr[a][1]);path.setAttribute('x2',arr[b][0]);path.setAttribute('y2',arr[b][1])})
}
function tick(now){
 if(stopped||!visible||document.hidden)return
 let elapsed=now-prev
 if(elapsed>(innerWidth<700?64:40)){prev=now;angle+=Math.min(90,elapsed)*.000075;dx+=(tx-dx)*.1;dy+=(ty-dy)*.1;draw()}
 frame=requestAnimationFrame(tick)
}
function run(){
 cancelAnimationFrame(frame);toggle.textContent=stopped?'回転を再生':'一時停止'
 if(!stopped&&visible&&!document.hidden)frame=requestAnimationFrame(tick)
}
draw();toggle.hidden=false
toggle.onclick=()=>{stopped=!stopped;run()}
box.onpointermove=e=>{if(e.pointerType!=='mouse'||stopped)return;const r=box.getBoundingClientRect();tx=((e.clientX-r.left)/r.width-.5)*.28;ty=((e.clientY-r.top)/r.height-.5)*.25}
box.onpointerleave=()=>tx=ty=0
reduce.onchange=()=>{stopped=reduce.matches;run()}
document.addEventListener('visibilitychange',run)
new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;run()}).observe(box)
run()
import('./three.js').then(({Vector3})=>{
 engine=pos.map(()=>new Vector3());engine.axis=new Vector3(0,1,0);engine.tilt=new Vector3(1,0,0)
 host.dataset.engine='three';draw()
}).catch(()=>{host.dataset.engine='fallback'})

