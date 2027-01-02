// Gait is distance-based. The camera never writes input, aim or collision state.
const curve259=new Float32Array(decode('@curve').buffer)
function sample259(t,ch){
 const x=clamp(t,0,1)*2047,i=Math.floor(x),a=curve259[i*13+ch]
 return a+(curve259[Math.min(i+1,2047)*13+ch]-a)*(x-i)
}
const head259={phase:.83,travel:0,strength:0,side:0,forward:0,turn:0,heading:0,follow:0,velocity:0,shock:0,timer:0}
function reset259(a){
 Object.assign(head259,{phase:.83,travel:a.travel,strength:0,side:0,forward:0,turn:0,heading:yaw,follow:0,velocity:0,shock:0,timer:0})
}
function drive259(a,dt,ads){
 const m=head259,ds=clamp(a.travel-m.travel,0,.37)
 m.travel=a.travel
 const speed=ds/Math.max(.001,dt),run=smooth((speed-2.45)/2.4)
 const length=(1.07+.52*run)*(1-.29*a.duck)*(a.up?.79:1)
 const old=Math.floor(m.phase)
 m.phase+=ds/length
 if(Math.floor(m.phase)!==old&&a.hp>0){
  const right=Math.floor(m.phase)%2===1
  step259(a,right)
  m.shock=(.45+.55*run)*(1-.5*a.duck)
  m.timer=0
 }
 m.phase%=2
 m.timer+=dt
 const fwd=-a.vx*Math.sin(yaw)-a.vz*Math.cos(yaw)
 const lat=a.vx*Math.cos(yaw)-a.vz*Math.sin(yaw)
 const turn=clamp(angle(yaw-m.heading)/Math.max(dt,.001),-4,4)
 m.heading=yaw
 m.turn=ease(m.turn,turn,dt,12)
 m.side=ease(m.side,lat,dt,10)
 m.forward=ease(m.forward,fwd,dt,10)
 m.strength=ease(m.strength,clamp(speed/2.9,0,1)*(.83+.38*run)*(1-.54*a.duck),dt,ds>0?15:10)
 const weight=(a.hp>0?cfg.motion/100:0)*(1-.94*ads)
 const t=m.phase*.5,v=m.strength
 const landing=m.shock*Math.exp(-22*m.timer)*Math.sin(29*m.timer)
 const lean=clamp(m.side-lat,-2,2),brake=clamp(m.forward-fwd,-2,2)
 // Exact critically damped response to longitudinal acceleration.
 const omega=17,exp=Math.exp(-omega*dt),delta=m.follow-brake
 const impulse=(m.velocity+omega*delta)*dt
 m.follow=brake+(delta+impulse)*exp
 m.velocity=(m.velocity-omega*impulse)*exp
 m.shoulder=weight*v*sample259(t,10)
 m.lift=weight*v*sample259(t,11)
 m.y=weight*(v*.024*sample259(t,0)-.007*landing+.0026*Math.sin(breath))
 m.x=weight*(v*.018*sample259(t,1)+.004*lean)
 m.roll=weight*(v*.009*sample259(t,3)-.003*m.side+.003*m.turn)
 m.pitch=weight*(.004*v*sample259(t,2)-.003*m.follow-.003*landing+.00085*Math.cos(breath))
 m.lag=weight*(.011*m.follow-.004*landing)
 m.step=weight*v*sample259(t,2)
 m.speed=clamp(speed/3.5,0,1)
 return m
}
