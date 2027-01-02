const fs=require('fs'),assert=require('assert/strict')
global.window=global;require('./dist/vendor.js')
const T=THREE,V=T.Vector3,clips=require('./clips.json'),src=fs.readFileSync('dist/game.js','utf8')
const group=new T.Group(),mixer=new T.AnimationMixer(group),actions={}
for(let [key] of clips.Walk){let o=new T.Bone();o.name=key;group.add(o)}
for(let [name,tracks] of Object.entries(clips)){
 let clip=new T.AnimationClip(name,-1,tracks.map(([k,t,v])=>new T.QuaternionKeyframeTrack(k+'.quaternion',t,v)))
 assert(clip.validate());actions[name]=mixer.clipAction(clip).play().setEffectiveWeight(name==='Idle'?1:0)
}
const gait=src.slice(src.indexOf(' // Drive both locomotion'),src.indexOf(' b.ground=Math.abs'))
const animate=src.slice(src.indexOf('function animate(b,'),src.indexOf('function release(b)'))
const step=Function('b','a','dt','velocity','back','V',`const smooth=x=>x*x*(3-2*x),clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),p={x:0,z:0},yaw=0;
${animate}
${gait}
b.run257=sprintMix;animate(b,dt,velocity>.13,velocity>4)`)
assert(gait.length>200)
for(let fps of [30,60,90,120]){
 const b={mixer,actions,model:{},weapon:{},rig:group.children,phase:0,x:0,z:0,distance:0}
 let travel=0,peak=0
 const prev=group.children.map(o=>o.quaternion.clone())
 for(let i=0;i<fps*10;i++){
  let speed=[0,1.5,2.5,3.25,4.1,5,3.2,1.8,1.4,0][Math.floor(i/fps)]
  travel+=speed/fps;step(b,{travel},1/fps,speed,i>=fps*7,V)
  assert(Math.abs(actions.Run.time/.7-actions.Walk.time/1.033333)<1e-5)
  assert(Math.abs(actions.Idle.weight+actions.Run.weight+actions.Walk.weight-1)<1e-5)
  group.children.forEach((o,j)=>{assert(Math.abs(o.quaternion.length()-1)<.00001);if(i>0)peak=Math.max(peak,o.quaternion.angleTo(prev[j]));prev[j].copy(o.quaternion)})
 }
 console.log(fps,fps*10,b.gait257,peak)
 mixer.setTime(0)
}
// Exercise the exact additive pose code independently of lower-body clips.
const curves=src.slice(src.indexOf('const curve259='),src.indexOf('const head259='))
const transfer=src.slice(src.indexOf('const transfer=sample259'),src.indexOf('suit(b,a,b.poseDt)'))
const pose=Function('decode',`const clamp=(x,l,h)=>Math.min(h,Math.max(l,x));${curves}
return (a,b,velocity,sprintMix)=>{${transfer}}`)(x=>Uint8Array.from(Buffer.from(x,'base64')))
const rig={Neck:new T.Bone(),Spine:new T.Bone(),Spine1:new T.Bone()}
const state={rig,chest:rig.Spine1}
let max=0
for(let k=0;k<2048;k++){
 state.gait257=k/2048
 for(const ads of [false,true]){
 for(const o of Object.values(rig))o.quaternion.identity()
 pose({duck:0,ads,lean:0,pitch:0,kick:0},state,5,1)
 for(const o of Object.values(rig))assert(Math.abs(o.quaternion.length()-1)<1e-6)
 const amplitude=Math.abs(state.chest.rotation.y)
 if(ads)assert(amplitude<.018)
 max=Math.max(max,amplitude)
 }
}
assert(max>.03&&max<.05)
console.log('4096 upper poses',max)
