from read import *
s=(old/'game.js').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('const textures=[]\n let cursor=0','''const textures=[]
 const loader=new window.DSKTX().setTranscoderPath('./').setWorkerLimit(1).detectSupport(R)
 let cursor=0''')
sub('const t=await new T.TextureLoader().loadAsync(url);t.flipY=false;', '''const t=new Uint8Array(buf,base+off,1)[0]===171?
     await loader.loadAsync(url):
     await new T.TextureLoader().loadAsync(url);t.flipY=false;''')
sub('await Promise.all([read(),read(),read(),read()])','try{await Promise.all([read(),read(),read(),read()])}finally{loader.dispose()}')
sub('if(i===5){m.opacity=.15;', '''// Keep diffuse plaster, muted wood, worn metal and upholstery distinct.
  if(i===2||i===3||i===7)m.roughness=.98
  if(i===1){m.normalScale.set(.42,-.42);m.roughness=.84}
  if(i===8||i===12||i===15){m.metalness=0;m.roughness=1}
  if(i===9||i===13||i===14){m.roughness=.89;m.normalScale.set(.38,-.38)}
  if(i===5){m.opacity=.15;''')
sub('function plantBoot(b,a,side,sign,point){','''function stride267(a,run){
 const side=Math.abs(a.vx*Math.cos(a.yaw)-a.vz*Math.sin(a.yaw))
 const back=Math.max(0,a.vx*Math.sin(a.yaw)+a.vz*Math.cos(a.yaw))
 return (1.07+.52*run)*(1-.29*a.duck)*(a.up?.79:1)*(1-.16*clamp(side/3,0,1)-.09*clamp(back/3,0,1))
}
function plantBoot(b,a,side,sign,point){''')
sub(' const floor=shoeLevel(pivot.x,pivot.z,a)',''' // Turn the swing vector toward the actual travel direction in the pelvis frame.
 const support=point(sign*(.168+.072*a.duck),0,0)
 if(!b.isPortrait && speed>.16){
  const fx=-Math.sin(a.yaw),fz=-Math.cos(a.yaw)
  const along=((pivot.x-support.x)*fx+(pivot.z-support.z)*fz)*pace
  const reverse=fx*a.vx+fz*a.vz<-.12?-1:1
  pivot.x+=along*(reverse*a.vx/speed-fx)*.82
  pivot.z+=along*(reverse*a.vz/speed-fz)*.82
 }
 const floor=shoeLevel(pivot.x,pivot.z,a)''')
sub(' bend(rig[side+\'UpLeg\']',''' if(!b.isPortrait){
  const marker=side+'Lock267',lock=b[marker]
  const contact=lift<.037&&speed>.22&&a.hp>0
  if(!contact)b[marker]=null
  else if(!lock)b[marker]={x:pivot.x,z:pivot.z,time:0}
  else{
   lock.time+=b.poseDt||.016
   const dx=lock.x-pivot.x,dz=lock.z-pivot.z
   const w=(1-smooth(lock.time/.21))*(1-smooth((dx*dx+dz*dz)/.039))*(1-smooth(lift/.037))
   pivot.x+=dx*w;pivot.z+=dz*w
  }
 }
 bend(rig[side+'UpLeg']''')
sub('if(!b.o.visible){b.distance','if(!b.o.visible){b.LeftLock267=b.RightLock267=null;b.distance')
sub('const strideMeters=2.5833+.9167*sprintMix','''const strideMeters=2*stride267(a,sprintMix)
 const lateral=a.vx*Math.cos(a.yaw)-a.vz*Math.sin(a.yaw)
 const turnRate=clamp(angle(a.yaw-(b.lastYaw267??a.yaw))/Math.max(dt,.001),-4,4)
 b.lastYaw267=a.yaw
 b.twist267=ease(b.twist267||0,clamp(-.047*lateral-.029*turnRate,-.23,.23),dt,11)
 b.brake267=ease(b.brake267||0,clamp(((b.lastSpeed267??velocity)-velocity)/Math.max(dt,.001),-12,12)*.005,dt,10)
 b.lastSpeed267=velocity''')
sub('b.chest.rotateY(.041*transfer)','''b.rig.Spine.rotateY(b.twist267);b.chest.rotateY(.041*transfer-.79*b.twist267)
 b.rig.Neck.rotateY(-.21*b.twist267)
 b.rig.Spine.rotateX(-b.brake267);b.chest.rotateX(.72*b.brake267)''')
sub('const length=(1.07+.52*run)*(1-.29*a.duck)*(a.up?.79:1)','const length=stride267(a,run)')
sub('b.foot=a.travel+(a.y>0&&!a.up?.812:a.sprint?1.54:1.11)','b.foot=a.travel+stride267(a,smooth((Math.hypot(a.vx,a.vz)-2.3)/2.5))')
sub('Object.assign(head259,{phase:','Object.assign(head259,{strap:0,strapV:0,phase:')
sub('m.shock=(.45+.55*run)*(1-.5*a.duck)','''m.shock=(.45+.55*run)*(1-.5*a.duck)
  m.strapV=(m.strapV||0)+(right?1:-1)*.126*m.shock''')
sub('m.lag=weight*','''// Analytical damped oscillation of the chest strap after heel contact.
 const y0=m.strap||0,v0=m.strapV||0,falloff=Math.exp(-13*dt),sn=Math.sin(24*dt),cs=Math.cos(24*dt)
 m.strap=falloff*(y0*cs+(v0+13*y0)*sn/24)
 m.strapV=falloff*(v0*cs-(745*y0+13*v0)*sn/24)
 if(cfg.cinema){
  m.roll+=weight*m.strap
  m.x+=weight*(m.strap*.48-.0012*m.turn)
  m.pitch+=weight*.00125*Math.sin(breath*.5)*(.95-.4*run)
 }
 m.lag=weight*''')
time,r2=json.loads(P("fit.json").read_text())
s=s.replace("lock.time/.21","lock.time/"+str(time)).replace("(dx*dx+dz*dz)/.039","(dx*dx+dz*dz)/"+str(r2))
(dst/'game.js').write_text(s)
for k in ['index.html','load.js']:
 a=(old/k).read_text().replace('content="266"','content="267"').replace('?v=266','?v=267')
 if k=='index.html':a=a.replace('<script src="load.js','<script src="ktx.js"></script><script src="load.js')
 (dst/k).write_text(a)
sp.run(['node','pwa.cjs'],check=True)
