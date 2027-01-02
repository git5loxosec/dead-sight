const fs=require('fs'),assert=require('assert/strict'),read=k=>fs.readFileSync(k,'utf8')
let src=read('dist/game.js'),lines=src.slice(src.indexOf('const curve259='),src.indexOf('function arms(dt,motion)'))
const run=Function('assert',`
const decode=x=>Uint8Array.from(Buffer.from(x,'base64')),smooth=x=>{let v=clamp(x,0,1);return v*v*(3-2*v)},clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),angle=a=>Math.atan2(Math.sin(a),Math.cos(a)),ease=(s,t,d,k)=>s+(t-s)*(1-Math.exp(-k*d))
let cfg={motion:100},yaw=0,breath=0,hits=[]
function step259(a,right){hits.push(right)}
${lines}
for(let fps of [30,60,90,120]){
 const p={travel:0,hp:100,duck:0,up:false,vx:0,vz:0}
 reset259(p);hits=[];let peak=0,turn=0,range=0
 for(let i=0;i<fps*12;i++){
  let t=i/fps;p.vz=t<4?-2.8:t<7?-5:0;p.vx=t>=7&&t<9?2.4:0
  p.travel+=Math.hypot(p.vz,p.vx)/fps
  yaw=.55*Math.sin(t*2);breath=t*2
  const m=drive259(p,1/fps,0)
  peak=Math.max(peak,Math.abs(m.y));turn=Math.max(turn,Math.abs(m.roll));range=Math.max(range,Math.abs(m.x))
  assert(peak<.052&&turn<.055&&range<.04)
 }
 assert(hits.every((v,i)=>!i||v!==hits[i-1]))
 console.log(fps,hits.length,peak.toFixed(4),range.toFixed(4),turn.toFixed(4))
 cfg.motion=0;p.travel+=.12;const still=drive259(p,1/fps,0)
 for(let k of ['x','y','pitch','roll','lag','step'])assert(still[k]===0)
 cfg.motion=100
}
`)
run(assert)
