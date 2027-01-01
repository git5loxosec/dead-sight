$('start').click();update(.016,performance.now())
bank259=null
const width=160,height=80
R.setDrawingBufferSize(width,height,1);C.aspect=2;C.fov=87;C.updateProjectionMatrix()
cfg.cinema=true;cfg.motion=90;cfg.quality=0;adaptiveLow=false
const samples=[],sets=[
[.1,1.53,10.4,0,1.3,5,false],
[7.65,1.56,-4.8,10.1,1,-2,true],
[-3.53,1.38,9.13,-6.56,.84,10.97,true],
[-3.4,1.5,4,-5.5,.82,6.3,false]]
const initial=testMats.map(m=>[m.normalScale.clone(),m.roughness])
for(let f=0;f<10;f++){
 testMats.forEach((m,i)=>{
  if(!m.normalMap)return
  const factor=x=>[2,3,7].includes(i)?.94+.46*x/9:.89+.24*x/9
  m.normalScale.copy(initial[i][0]).multiplyScalar(factor(f)/factor(calibration270[6]))
  if([1,9,13,14].includes(i))m.roughness=initial[i][1]-.065*(f-calibration270[6])/9
 })
for(const [x,y,z,u,v,w,on] of sets){
 lampOn=on;beamRange270=0
 C.position.set(x,y,z);C.lookAt(u,v,w)
 R.toneMappingExposure=1
 draw()
 const pixels=hdr?new Uint16Array(width*height*4):new Uint8Array(width*height*4)
 R.readRenderTargetPixels(buffer,0,0,width,height,pixels)
 const tex=new T.DataTexture(pixels,width,height,T.RGBAFormat,buffer.texture.type)
 tex.minFilter=tex.magFilter=T.LinearFilter;tex.needsUpdate=true
 const span=Math.hypot(u-x,w-z)
 samples.push([tex,meter275(x,z,(u-x)/span,(w-z)/span,on?beamRange270:0)/calibration270[7]])
}
}
const bytes=new Uint8Array(width*height*4),gl=R.getContext()
const frames=samples.map(([tex,expo])=>{
 const d=tex.image.data,y=new Float32Array(width*height),decode=hdr?T.DataUtils.fromHalfFloat:x=>x/255
 for(let k=0;k<y.length;k++)y[k]=expo*(.213*decode(d[k*4])+.715*decode(d[k*4+1])+.072*decode(d[k*4+2]))
 return y
})
const probes=[]
for(let v=-34;v<35;v+=5)for(let u=-73;u<74;u+=6){
 let r=(u*u+v*v)/8000
 probes.push([u,v,r*(.76+.24*r)])
}
function sparse(q){
 let sum=0
 for(let room=0;room<4;room++){
  let a=frames[q[6]*4+room],total=0,black=0,clip=0,detail=0
  for(let [u,v,r] of probes){
   let g=q[0]+(1-q[0])*r,i=160*Math.floor(40+v*g)+Math.floor(80+u*g)
   let y=q[7]*a[i],diff=y-q[7]*.25*(a[i-1]+a[i+1]+a[i-160]+a[i+160])
   let x=y*(1+q[2]*(1-smooth((y-.012)/.308))*(.54+.46*smooth((y-.0003)/.0117)))/(1+q[3]*Math.max(y-.63,0))
   const l=Math.sqrt(x/(1+x))
   total+=l;black+=Math.max(0,.09-l);clip+=Math.max(0,l-.81)
   detail+=Math.min(.2,Math.abs(diff)/(.024+y))*(1+q[1]*(1-.46*r))
  }
  sum+=Math.abs(total/probes.length-[.18,.245,.29,.205][room])*2+(5*black+16*clip-.4*detail)/probes.length
 }
 return sum
}

let seed=276,best=Infinity,winner,records=[]
const rand=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296)
const low=[.674,.815,.44,.11,15,.010],high=[.722,1.035,.62,.246,22,.019]
const init=calibration270.slice()
function trial(i,exact){
 const q=exact||low.map((v,k)=>v+rand()*(high[k]-v))
 if(!exact)q.push(i%10,.964+.096*rand(),.008+.005*rand(),1.9+rand()*1.3,13+rand()*8)
 calibration270.splice(0,11,...q)
 let metrics=[],cost=0
 if(!exact)cost=sparse(q)
 else{
 filter.uniforms.grade270.value.set(...q.slice(0,4))
 filter.uniforms.second.value=0

 for(const [tex,exposure] of samples.slice(q[6]*4,q[6]*4+4)){
  filter.uniforms.frameColor.value=tex;R.toneMappingExposure=exposure*q[7]
  R.render(screenScene,screenCam)
  gl.readPixels(0,0,width,height,gl.RGBA,gl.UNSIGNED_BYTE,bytes)
  if(gl.getError())throw Error('readback')
  let dark=0,sat=0,mid=0,edges=0,count=0,total=0,prev=0
  for(let y=5;y<height-5;y++)for(let x=7;x<width-7;x++){
   const k=4*(y*width+x),l=(bytes[k]*.213+bytes[k+1]*.715+bytes[k+2]*.072)
   dark+=l<10;sat+=l>242;mid+=l>=32&&l<160
   if(x>7)edges+=Math.min(18,Math.max(0,Math.abs(l-prev)-2))
   prev=l;total+=l;count++
  }
  if(!total)throw Error('black')
  let m=[total/count,dark/count,sat/count,mid/count,edges/count]
  metrics.push(m)
  const target=[32,46,53,37][metrics.length-1]
  cost+=Math.abs(m[0]-target)*.031+3.8*m[1]+12*m[2]-.18*m[3]-.056*m[4]
 }
 }
 // Simulate identical walk, braking and turn sequences for every candidate.
 let pitchChange=0,energy=0,jerk=0,lag=0,roll=0
 for(const hz of [30,60,90,120]){
  const a={...p,travel:0,duck:0,hp:2,up:false};yaw=0;breath=0;reset259(a);head259.mountYaw=0
  let last=0,velocity=0,prevPitch=0
  for(let j=0;j<2*hz;j++){
   const t=j/hz
   a.vx=2.15*Math.sin(3*t);a.vz=-3.5*clamp(3.6-2.8*t,0,1)
   yaw=a.yaw=.86*Math.sin(3.2*t);a.travel+=Math.hypot(a.vx,a.vz)/hz
   const m=drive259(a,1/hz,t>1.72?1:0)
   if(t>.96&&t<1.7)pitchChange+=(m.pitch-prevPitch)**2*hz/4;prevPitch=m.pitch
   const v=(m.y-last)*hz
   roll+=m.roll*m.roll/(8*hz);jerk+=Math.abs(v-velocity)/4;velocity=v;last=m.y
   energy+=(m.y*m.y+.24*m.roll*m.roll)/(8*hz);lag+=m.mountYaw*m.mountYaw/(8*hz)
  }
 }
 cost+=Math.abs(Math.sqrt(energy)-.014)*24+Math.abs(Math.sqrt(lag)-.006)*39+.006*jerk
 let exposure=1,drift=0
 for(let n=0;n<120;n++){
  const target=q[7]*(n<35?1.06:n<68?.79:1.12)
  const next=adapt275(exposure,target,1/60)
  drift+=Math.abs(target-next)*.002+3*(next-exposure)**2
  exposure=next
 }
 cost+=drift+Math.abs(exposure-q[7]*1.12)*.45+2.5*pitchChange+.004*(q[10]-17)**2/16
 cost+=.042*((q[7]-1.012)/.05)**2+10*Math.abs(Math.sqrt(roll)-.0105)
 cost+=.15*((q[0]-.698)/.04)**2+.038*((q[1]-.91)/.22)**2+.03*((q[3]-.155)/.1)**2
 if(!Number.isFinite(cost))throw Error('invalid')
 if(cost<best){best=cost;winner=q}
 return [i+1,cost,best,...q,energy,lag,jerk,...metrics.flat()]
}

window.resume272=(n,b)=>{for(let i=0;i<10*n;i++)rand();best=b}
window.batch272=i=>Array.from({length:1000},(_,j)=>trial(i+j))
window.rank272=rows=>rows.map(row=>trial(row[0]-1,row.slice(3,14)))
return [frames.length,hdr]
