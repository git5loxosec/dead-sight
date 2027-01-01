from read import *
s=(old/'game.js').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
# Menu staging in the open space between the entrance and the south windows.
sub('x:1.23,z:7.5,yaw:Math.PI-.48','x:secondMap?.38:1.23,z:secondMap?9.92:7.5,yaw:Math.PI-.48')
sub('C.position.set(.79,1.472,7.5+portraitRange)','C.position.set(secondMap?-.06:.79,1.472,(secondMap?9.92:7.5)+portraitRange)')
sub('C.updateProjectionMatrix();R.toneMappingExposure=1.21;', '''if(secondMap){
  C.rotation.y+=narrow?.10:.046
  portrait.softbox.intensity=1.53
  portrait.rim.intensity=4
 }
 C.updateProjectionMatrix();R.toneMappingExposure=1.21;''')
sub('let film=(cfg.cinema||cfg.quality===2)&&cfg.quality!==1&&hdr&&(!adaptiveLow||cfg.quality===2)','''const optic=active&&cfg.cinema
 let film=optic||((cfg.cinema||cfg.quality===2)&&cfg.quality!==1&&hdr&&(!adaptiveLow||cfg.quality===2))
 const cheap=optic&&(cfg.quality===1||adaptiveLow||!hdr)
 screenScene.children[0].material=cheap?lite269:filter''')
sub('let resolved=!secondMap&&film&&','let resolved=!secondMap&&film&&!cheap&&')
sub('secondMap&&active&&cfg.cinema?1-.86*focus:0','optic?1-.77*focus:0')
sub('secondMap&&cfg.cinema?81:74','cfg.cinema?87:74')
sub('let weaponFov=60-13*focus','let weaponFov=(cfg.cinema?65:60)*(1-focus)+47*focus')
sub('vec2 pt=.5+axis*mix(1.,mix(.984+.033*min(.48,r),.916+.16*radius263,bodyCam263),lens);','''vec2 sensor=axis*pixel.yx;
 float radial=clamp(4.*dot(sensor,sensor)/dot(pixel,pixel),0.,1.);
 float glass=.715+radial*(.193+.092*radial);
 vec2 pt=.5+axis*mix(1.,mix(.984+.033*min(.48,r),glass,bodyCam263),lens);''')
sub('graded*=1.-.105*r-.29*bodyCam263*smoothstep(.12,.53,r);','graded*=1.-.105*r-bodyCam263*(.25*radial+.57*smoothstep(.72,1.,radial));')
sub('vec2 shift259=axis*r*(.14+.045*bodyCam263*radius263)*lens;', 'vec2 shift259=axis*(.14*r+.45*bodyCam263*radial)*lens;')
sub('screenScene.add(new T.Mesh','''// Preserve the projection at the adaptive floor with one lookup.
const lite269=new T.ShaderMaterial({depthWrite:false,depthTest:false,uniforms:filter.uniforms,vertexShader:filter.vertexShader,fragmentShader:`
 varying vec2 vUv;
 uniform sampler2D frameColor;
 uniform float bodyCam263;
 uniform vec2 pixel;
 void main(){
  vec2 a=vUv-.5,s=a*pixel.yx;
  float r=clamp(4.*dot(s,s)/dot(pixel,pixel),0.,1.);
  vec2 uv=.5+a*mix(1.,.715+r*(.193+.092*r),bodyCam263);
  gl_FragColor=vec4(texture2D(frameColor,uv).rgb,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  gl_FragColor.rgb*=1.-bodyCam263*(.25*r+.57*smoothstep(.72,1.,r));
 }`})
screenScene.add(new T.Mesh''')
# Weapon light is attached to the rifle trim. Keep light in scene to avoid program churn.
sub("const m=fittings('rifle-trim',(box,line,stud,shape)=>{","""const m=fittings('rifle-trim',(box,line,stud,shape)=>{
  box(0x242629,22,-47,-718,27,16,38)
  for(const [z,r,len,color] of [[-716,13,96,0x282b2c],[-769,18,26,0x171a1a],[-783,15,3,0xb8c4bb],[-663,14,10,0x393a39]])
   shape(new T.CylinderGeometry(r,r,len,16),color,37,-45,z,Math.PI/2)
  for(let j=0;j<4;j++)shape(new T.CylinderGeometry(14,14,3,14),0x131515,37,-45,-683-6*j,Math.PI/2)""")
sub('let flash=new T.PointLight','''let lampOn=true
const beam269=new T.SpotLight(0xfff3da,0,13,.35,.78,1.65)
S.add(beam269,beam269.target)
const beamDirection=new V()
function switchLamp(){
 if(!live)return
 lampOn=!lampOn
 $('lamp269').setAttribute('aria-pressed',String(lampOn))
 sound(lampOn?2850:1660,.058,.15,.16)
}
$('lamp269').onclick=switchLamp
function directLight(){
 if(!active||!gun.visible||!lampOn){beam269.intensity=0;return}
 const v=beamDirection.set(.026*(1-focus)-.21*gun.rotation.y,-.035*(1-focus)+.68*gun.rotation.x+.077*focus,-1).normalize().applyQuaternion(C.quaternion)
 beam269.position.set(.095,-.09,-.17).applyQuaternion(C.quaternion).add(C.position)
 const {x,y,z}=beam269.position
 const hit=trace(x,y,z,v.x,v.y,v.z,13).d
 beam269.target.position.copy(beam269.position).addScaledVector(v,6)
 beam269.distance=clamp(hit*1.55+1,2,14)
 beam269.intensity=Math.min(32,3.6+hit*hit*1.68)*(1-.46*compression)
}
let flash=new T.PointLight''')
sub('dome.position.copy(C.position);R.clear();R.render(S,C)','directLight();dome.position.copy(C.position);R.clear();R.render(S,C)')
sub("if(e.code==='KeyB')","if(e.code==='KeyF')switchLamp();if(e.code==='KeyB')")
sub("if(id==='pause'||","if(id==='lamp269'||id==='pause'||")
sub('let lower=compression*(1-focus)','let lower=compression*(1-.69*focus)')
# Single damped torso signal for view, rifle and footsteps.
sub('beltSpeed:0,phase:', 'beltSpeed:0,stepSide:1,breathTime:0,phase:')
sub('step259(a,right)','step259(a,right)') if False else None
sub('  step259(a,right)','  m.stepSide=right?1:-1;step259(a,right)')
sub('if(secondMap&&cfg.cinema){\n  const loadSide','if(cfg.cinema){\n  const loadSide')
sub('m.roll+=weight*m.strap','''const decay269=Math.exp(-16*m.timer)*m.shock
  const strike=decay269*Math.sin(34*m.timer)
  const side=m.stepSide||1
  const sway=Math.sin(t*Math.PI*2)
  m.breathTime=(m.breathTime||0)+dt*(2.05+run*1.28)
  m.y+=weight*(.009*v*Math.cos(4*Math.PI*t+.63)-.018*strike+.0015*Math.sin(m.breathTime))
  m.x+=weight*(.012*v*sway+.006*m.belt+.003*side*strike)
  m.roll+=weight*(m.strap+.012*v*sway+.006*side*strike-.004*m.belt)
  m.pitch+=weight*(.011*strike-.006*m.follow-.005*v*Math.sin(4*Math.PI*t+.49))
  m.mountYaw+=weight*(.006*v*Math.sin(2*Math.PI*t+.78)-.002*m.turn)''')
sub('gun.rotation.z-=head259.roll*(1-pose)*.65','''gun.rotation.z-=head259.roll*(1-pose)*.84
 gun.rotation.x-=head259.pitch*.58*(1-pose)
 gun.rotation.y-=head259.mountYaw*.64*(1-pose)
 gun.position.y-=head259.y*.23*(1-pose)''')
sub('b.rig.Spine.rotateZ(.023*transfer+b.sway268)','''const weightShift=sample259(b.gait257,3)*smooth(velocity/1.7)*(1-.56*a.duck)
 b.rig.Spine.rotateZ(.023*transfer+b.sway268+.017*weightShift)
 b.rig.Spine1.rotateX(.018*weightShift+.23*b.brake267)
 b.rig.Neck.rotateX(-.016*weightShift-.18*b.brake267)''')
# Taper sound attacks, give the room a second quieter reflection, replace remote noise with contact samples.
sub('tap.delayTime.value=.063;', '''const early=ac.createDelay(.2),bounce=ac.createGain(),diffuse=ac.createBiquadFilter()
 early.delayTime.value=.031;diffuse.frequency.value=1280;bounce.gain.value=.056
 tap.connect(early).connect(diffuse).connect(bounce).connect(master)
 tap.delayTime.value=secondMap?.043:.063;''')
sub('v.gain.value=level;a.connect(f)','''const now=ac.currentTime;v.gain.value=level
 if(time){v.gain.setValueAtTime(.0001,now);v.gain.linearRampToValueAtTime(Math.max(.0001,level),now+.002)}
 a.connect(f)''')
sub('limiter.ratio.value=8;', 'limiter.ratio.value=8;limiter.attack.value=.003;limiter.release.value=.14;limiter.knee.value=9;')
sub('sound(240,room?.49:.345,1.34/(1+d*.22),pan)','sound(occluded?175:240,room?.40:.315,(occluded?.49:1.12)/(1+d*.22),pan)')
sub('room?.66:.44,.156/(1+.2*d)','room?.54:.39,(occluded?.046:.126)/(1+.2*d)')
sub('sound((wood?380:810)*(muffled?.61:1),.21,level,pan)\n sound(wood?170:3400,.088,level*(wood?.78:.31),pan)','''if(!ac||!bank259||ac.state!=='running')return
 const source=ac.createBufferSource(),gain=ac.createGain(),stereo=ac.createStereoPanner()
 source.buffer=bank259[(wood?0:3)+Math.floor(Math.random()*3)]
 source.playbackRate.value=.94+Math.random()*.1+(a.sprint?.08:0)
 gain.gain.value=level*.82;stereo.pan.value=pan
 if(muffled){const low=ac.createBiquadFilter();low.frequency.value=710;source.connect(low).connect(gain)}
 else source.connect(gain)
 gain.connect(stereo).connect(master);if(wood)stereo.connect(echo259.tap)
 source.start()''')
(dst/'game.js').write_text(s)
h=(old/'index.html').read_text().replace('content="268"','content="269"').replace('?v=268','?v=269')
h=h.replace('<button aria-label="Pausa"', '''<button id="lamp269" aria-label="Linterna" title="Linterna (F)" aria-pressed="true"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8h12v3l-3 3v8H9v-8l-3-3zM6 11h12M12 2v3M5 3l2 2M19 3l-2 2"/></svg></button><button aria-label="Pausa"''')
h=h.replace('#pause{right:', '''#lamp269{top:4%;right:calc(4% + 61px);width:43px;height:43px;padding:0;border:1px solid #ffffff60;background:#090c1090;border-radius:50%;color:#eee;display:grid;place-items:center}#lamp269[aria-pressed=true]{color:#ffe6b6;background:#6b451ba6;border-color:#ffda9c}#lamp269 *{pointer-events:none}#pause{right:''')
assert 'id="lamp269"' in h
(dst/'index.html').write_text(h)
(dst/'load.js').write_text((old/'load.js').read_text().replace('?v=268','?v=269'))
sp.run(['node','pwa.cjs'],check=True)
