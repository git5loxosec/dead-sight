const fs=require('fs')
for(const dir of ['../r275/','']){
 const s=fs.readFileSync(dir+'dist/game.js','utf8')
 const decode=s=>Uint8Array.from(Buffer.from(s,'base64')),step259=()=>{},cfg={cinema:true,motion:90},secondMap=true
 const calibration270=JSON.parse(fs.readFileSync(dir+'best.json','utf8'))
 let yaw=0,breath=0
 eval(s.match(/const clamp=.*$/m)[0]+'\n'+s.match(/function stride267[^]*?\n}/)[0]+'\n'+s.slice(s.indexOf('function smooth(t){'),s.indexOf('\n}',s.indexOf('function drive259('))+2)+`
 for(let speed of [1.8,3.5,4.8]){
  let traces=[]
  for(const hz of [30,60,90,120]){
   const a={hp:2,travel:0,vx:0,vz:0,yaw:0,duck:0,up:false}
   yaw=0;reset259(a)
   let prev=0,peak=0,variation=0,late=0
   for(let j=0;j<3*hz;j++){
    const t=(j+.5)/hz
    a.vz=-speed*clamp((1.25-t)/.25,0,1)
    a.travel-=a.vz/hz
    const m=drive259(a,1/hz,0)
    if(!Number.isFinite(m.pitch+m.roll+m.x+m.y))throw Error('camera')
    if(t>=1&&t<=1.8){
     peak=Math.max(peak,Math.abs(m.pitch))
     variation+=Math.abs(m.pitch-prev)
    }
    if(t>2.5)late=Math.max(late,Math.abs(m.pitch))
    prev=m.pitch
   }
   traces.push([peak,variation,late].map(x=>x*180/Math.PI))
  }
  console.log(dir||'276',speed,'average degrees',traces.reduce((v,row)=>v.map((x,k)=>x+row[k]/4),[0,0,0]))
 }
 `)
}
