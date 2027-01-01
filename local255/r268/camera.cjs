const fs=require('fs'),assert=require('assert')
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),angle=x=>Math.atan2(Math.sin(x),Math.cos(x)),ease=(s,t,d,k)=>s+(t-s)*(1-Math.exp(-k*d))
const decode=s=>new Uint8Array(Buffer.from(s,'base64')),secondMap=true,cfg={cinema:true,motion:100}
let yaw=0,breath=0
function step259(){}
function simulate(path){
const src=fs.readFileSync(path,'utf8')
let jump=0,n=0,peak=0
eval(src.slice(src.indexOf('function stride267'),src.indexOf('function plantBoot'))+src.slice(src.indexOf('function smooth(t)'),src.indexOf('\n}',src.indexOf(' return m\n}',src.indexOf('function drive259')))+2)+`
for(let trial=0;trial<1000;trial++){
 const hz=[30,60,90,120][trial%4],dt=1/hz
 const a={x:0,z:0,hp:2,yaw:0,travel:0,vx:0,vz:0,duck:0,up:false}
 yaw=breath=0;reset259(a);cfg.motion=trial%17?100:0
 let prev=0
 for(let i=0;i<2*hz;i++){
  const t=i*dt
  a.vx=(trial%2?1:-1)*(t>.38&&t<1.17?1+trial%31*.083:0)
  a.vz=t<1.4?-2.5:0
  a.travel+=Math.hypot(a.vx,a.vz)*dt
  yaw=a.yaw=Math.min(.98,Math.max(0,t-.27))*(1+trial%70/26)
  breath+=dt*2
  const m=drive259(a,dt,trial%9===0?1:0)
  for(const k of ['x','y','roll','pitch','mountYaw']){
   assert(Number.isFinite(m[k]));if(!cfg.motion)assert(m[k]===0)
  }
  jump+=Math.pow((m.mountYaw-prev)*hz,2);n++;peak=Math.max(peak,Math.abs(m.mountYaw));prev=m.mountYaw
 }
}
`)
return {peak,rms:Math.sqrt(jump/n),n}
}
for(const path of ['../r267/dist/game.js','dist/game.js'])console.log(path,simulate(path))
