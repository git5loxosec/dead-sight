s=open('test.py').read().split(' for label,code')[0]
exec(s+"""
 import json
 print(run('''let bb=new T.Box3().setFromObject(portrait.weapon,true);window.bbox269=bb
 const views=[]
 for(let i=0;i<500;i++){
  C.aspect=.45+(i*73%500)/260;lobby();C.updateMatrixWorld(true)
  let q=portrait.o.position.clone();q.y=1.25;let v=q.clone().project(C)
  let blocked=solids.some(s=>bb.intersectsBox(new T.Box3(new V(...s.slice(0,3)),new V(...s.slice(3,6)))))
  const delta=q.sub(C.position)
  if(blocked||trace(...C.position.toArray(),...delta.toArray(),1).k>=0||!Number.isFinite(v.x))throw Error('menu '+i)
  views.push(v.x)
 }
 resize();lobby();$('start').click();update(.016,performance.now());return [Math.min(...views),Math.max(...views),lampOn]'''))
 p.touchscreen.tap(*run("let r=$('lamp269').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]"))
 assert not run('return lampOn')
 p.keyboard.press('f')
 assert run('return lampOn')
 print(run('''R.setDrawingBufferSize(160,80,1);C.aspect=2;cfg.cinema=true;window.rows=[];window.phase269=0;return [live,ac.state]'''))
 for batch in range(25):
  result=run('''const actor=game.actors[1];let failures=[]
  for(let j=0;j<20;j++){
   let i=rows.length,dt=1/[30,60,90,120][i%4],t=i*.041
   cfg.quality=(i>>4)%3;adaptiveLow=i%13===1
   const old=lampOn;switchLamp()
   if(lampOn===old||$('lamp269').getAttribute('aria-pressed')!==String(lampOn))throw Error('lamp')
   cfg.motion=i%37===0?0:90
   p.vx=Math.sin(t)*2.5;p.vz=-Math.max(0,Math.cos(t*.85))*4.2;p.sprint=p.vz<-3.6
   p.duck=.5+.5*Math.cos(t);p.travel+=Math.hypot(p.vx,p.vz)*dt
   yaw=p.yaw=.37*Math.sin(t*.72);pitch=.05*Math.cos(t);zoom=i%80>59
   frameDelta=dt;clock+=dt
   const rig=drive259(p,dt,focus)
   if(!cfg.motion&&[rig.x,rig.y,rig.roll,rig.pitch,rig.mountYaw].some(x=>x!==0))throw Error('motion disabled')
   C.position.set(.4+rig.x,1.55+rig.y,10.6)
   C.rotation.set(pitch+rig.pitch,yaw+rig.mountYaw,rig.roll,'YXZ');C.fov=87-40*focus;C.updateProjectionMatrix()
   checkView();mobileShade.count=0
   actor.x=.4+Math.sin(t)*.47;actor.z=8.85;actor.vx=1.5*Math.cos(t);actor.vz=-.3;actor.yaw=t;actor.travel+=dt*Math.hypot(actor.vx,actor.vz)
   showActor(actor,dt);arms(dt,rig.speed)
   let b=bots[1],foot=b.rig.LeftFoot.getWorldPosition(new V())
   if(!Number.isFinite(foot.length()+rig.x+rig.pitch+rig.roll+rig.y+gun.position.length()))throw Error('pose')
   if(!ac||!bank259||ac.state!=='running')throw Error('audio '+ac?.state)
   step259(p,!!(i%2));ambience(dt)
   if(i%8===0)sound(3700,.19,.49,.1)
   R.info.reset();draw()
   const bytes=new Uint8Array(4);R.getContext().readPixels(80,40,1,1,6408,5121,bytes)
   if(R.getContext().getError()||!R.info.render.calls||!!beam269.intensity!==lampOn||filter.uniforms.bodyCam263.value<=0||bytes[3]===0)throw Error('render '+i)
   rows.push([i,dt,cfg.quality,lampOn,rig.roll,rig.pitch,rig.y,foot.y,ac.currentTime,R.info.render.calls,R.info.render.triangles,...bytes])
  }return rows.length''')
  print(result,flush=True)
  json.dump(run('return rows'),open('checks.json','w'))
 b.close()
""")
