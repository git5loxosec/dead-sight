const fs=require('fs')
for(const dir of ['../r276/','']){
 const s=fs.readFileSync(dir+'dist/game.js','utf8')
 const decode=s=>Uint8Array.from(Buffer.from(s,'base64')),step259=()=>{},cfg={cinema:true,motion:90},secondMap=true
 const calibration270=JSON.parse(fs.readFileSync(dir+'best.json','utf8'))
 let yaw=0,breath=0
 eval(s.match(/const clamp=.*$/m)[0]+'\n'+s.match(/function stride267[^]*?\n}/)[0]+'\n'+s.slice(s.indexOf('function smooth(t){'),s.indexOf('\n}',s.indexOf('function drive259('))+2)+`
 for(let speed of [1.8,3.5,4.8]){
  let traces=[]
  for(const hz of [30,60,90,120]){
   let a={hp:2,travel:0,vx:0,vz:-speed,yaw:0,duck:0,up:false}
   reset259(a)
   let trace=[]
   for(let j=1;j<=hz*6;j++){
    a.travel=j*speed/hz
    const m=drive259(a,1/hz,0)
    if(j>hz&&j%(hz/30)===0)trace.push(m.y)
   }
   traces.push(trace)
  }
  const diff=traces.slice(0,3).map(t=>1000*Math.sqrt(t.reduce((sum,v,i)=>sum+(v-traces[3][i])**2,0)/t.length))
  console.log(dir||'273',speed,diff)
 }
 `)
}
