import json,re,shutil,base64
from pathlib import Path
P=Path
P('dist').mkdir(exist_ok=True)
for f in P('../r256/dist').iterdir():
 if f.name not in ['game.js','index.html']:shutil.copyfile(f,'dist/'+f.name)
def enc(name):return base64.b64encode(P(name).read_bytes()).decode()
for dst in ['dist/game.js','DEAD-SIGHT-0.5.html','dist/index.html']:
 s=P('../r256/'+dst).read_text().replace('game-revision" content="256','game-revision" content="257')
 if dst=='dist/index.html':P(dst).write_text(s);continue
 def rep(a,b):
  global s
  assert s.count(a)==1,(a[:50],s.count(a))
  s=s.replace(a,b)
 start=s.index('terrainPBR(ground,');end=s.index('\n',start)
 maps=','.join("tex('data:image/webp;base64,"+enc(k+'.webp')+"')" for k in ['soil','nor','arm'])
 s=s[:start]+'terrainPBR(ground,'+maps+',.76)'+s[end:]
 rep('let ground=block(0,-.12,0,22,.2,28,stone,0xb0b2a4,false)',"""let ground=block(0,-.12,0,22,.2,28,stone,0xb5b4af,false)
// Use only the top surface. Preserve the gameplay plane and the existing wall boundary.
const terrain257=new Float32Array(decode('@terrain').buffer)
function reliefMesh257(step){
 const g=new T.PlaneGeometry(1,1,48/step,40/step)
 g.rotateX(-Math.PI/2)
 const pos=g.attributes.position,uv=g.attributes.uv
 for(let i=0;i<pos.count;i++){
  const x=pos.getX(i),z=pos.getZ(i)
  pos.setY(i,.5+terrain257[Math.round((z+.5)*40)*49+Math.round((x+.5)*48)]/.2)
  uv.setXY(i,x*22/3,-z*28/3)
 }
 g.computeVertexNormals()
 return g
}
const terrainHigh257=reliefMesh257(touch?4:1),terrainLow257=reliefMesh257(8)
ground.geometry=terrainHigh257""".replace('@terrain',enc('terrain.bin')))
 rep('function draw(){\n waterPass()',"""function draw(){
 ground.geometry=(adaptiveLow||cfg.quality===1)?terrainLow257:terrainHigh257
 waterPass()""")
 sky,earth=json.loads(P('hemi.json').read_text())
 rep('S.add(new T.HemisphereLight(0xe4f2ff,0xbca381,1.38))',"""const skylight257=new T.HemisphereLight(0xe4f2ff,0xbca381,1.38)
skylight257.color.lerp(new T.Color().setRGB(...@sky),.74)
skylight257.groundColor.lerp(new T.Color().setRGB(...@earth),.31)
S.add(skylight257)""".replace('@sky',str(sky)).replace('@earth',str(earth)))
 i=s.index(" let c=document.createElement('canvas');c.width=256;c.height=128;");j=s.index('view.environment=env',i)
 s=s[:i]+""" let env
 if(hdr){
  const halves=new Uint16Array(decode('@env').buffer)
  env=new T.DataTexture(halves,256,128,T.RGBAFormat,T.HalfFloatType)
  env.colorSpace=T.LinearSRGBColorSpace
  env.magFilter=env.minFilter=T.LinearFilter;env.needsUpdate=true
 }else{
  const c=document.createElement('canvas');c.width=256;c.height=128;c.getContext('2d').drawImage(landscape.image,0,0,256,128)
  env=new T.CanvasTexture(c);env.colorSpace=T.SRGBColorSpace
 }
 env.mapping=T.EquirectangularReflectionMapping;
 """.replace('@env',enc('env.bin'))+s[j:]
 rep('function microField(data,cloud=false)','function microField(data,cloud=false,size=192)')
 rep('storage,192,192,cloud','storage,size,size,cloud')
 for k,src in [('weave','cloth'),('steel','steel')]:
  start=s.index('grain255.'+k+'=microField(');end=s.index('\n',start)
  s=s[:start]+"grain255."+k+"=microField('"+enc(src+'.bin')+"',false,256)"+s[end:]
 rep('const grain255={}',"const grain255={hide:microField('"+enc('hide.bin')+"',false,256)}")
 rep("m.customProgramCacheKey=()=>'DS-knit'","const leather257=color===0x373a35||color===0x23292a;m.customProgramCacheKey=()=>leather257?'DS-hide':'DS-knit'")
 rep("relief255(q,grain255.weave,'stitchUV*1.25',.00035,.87,.16)","relief255(q,leather257?grain255.hide:grain255.weave,'stitchUV*1.25',leather257?.00048:.00035,.87,leather257?.36:.16)")
 rep("q.uniforms.strapYarn={value:clothMap}","q.uniforms.strapYarn={value:grain255.hide}")
 # Integrate physical fragments into existing vertex-colour buffer, with zero wind weight on stone.
 rep('touch?1580:2520','touch?720:2450')
 rep(" let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(grass,3))",""" const edge257=grass.length,colors257=[]
 const points=new Float32Array(decode('@sites').buffer)
 function add257(a,b,c,color,flex){
  grass.push(...a,...b,...c);uv.push(0,0,1,0,.5,flex)
  const tint=new T.Color(color)
  for(const light of [.57,.77,1.06])colors257.push(light*tint.r,light*tint.g,light*tint.b)
 }
 for(let i=0;i<points.length;i+=touch?4:2){
  const x=points[i],z=points[i+1],a=i*2.39996
  const size=.046+.065*(.5+.5*Math.sin(i*81.2))
  if(i%12===0){
   const ring=[]
   for(let k=0;k<4;k++){
    const r=a+1.5708*k
    ring.push([x+size*Math.cos(r),-.044,z+size*.76*Math.sin(r)])
   }
   const peak=[x+size*.2,size*.73,z-size*.17]
   for(let k=0;k<4;k++)add257(ring[k],ring[(k+1)%4],peak,i%24?0x927359:0x888172,0)
  }else{
   for(let k=0;k<3;k++){
    const r=a+k*2.1,dx=Math.cos(r),dz=Math.sin(r),l=size*(1.2+k*.52)
    const base=[x,-.039,z],tip=[x+l*dx,l*.76,z+l*dz]
    const mid=[x+l*.39*dx,l*.73,z+l*.39*dz]
    for(let t of [-.022,.022])add257(base,[mid[0]+t*dz,mid[1],mid[2]-t*dx],tip,k===1?0x969048:0x66703a,.42)
   }
  }
 }
 let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(grass,3))""".replace('@sites',enc('sites.bin')))
 rep('for(let i=0;i<grass.length;i+=9)','for(let i=0;i<edge257;i+=9)')
 rep("new T.Float32BufferAttribute(hues,3)","new T.Float32BufferAttribute(hues.concat(colors257),3)")
 i=s.index('base=sw.animations[0],clips=')+len('base=sw.animations[0],clips=')
 j=s.index('\nasset.animations=',i);s=s[:i]+P('clips.json').read_text()+s[j:]
 i=s.index(' b.distance=a.travel;b.actions.Walk');j=s.index(' b.ground=Math.abs',i)
 s=s[:i]+""" // Drive both locomotion clips from one odometer, including reverse strides.
 const meters=Math.max(0,Math.min(.42,a.travel-b.distance))
 b.distance=a.travel
 const sprintMix=smooth(clamp((velocity-2.3)/2.5,0,1))
 const strideMeters=2.5833+.9167*sprintMix
 b.gait257=((b.gait257||0)+(back?-1:1)*meters/strideMeters+1)%1
 for(const action of [b.actions.Walk,b.actions.Run]){
  action.timeScale=0
  action.time=b.gait257*action.getClip().duration
 }
 """+s[j:]
 rep("let goal=name==(!moving?'Idle':run?'Run':'Walk')?1:0;","let goal=name==='Idle'?Number(!moving):!moving?0:name==='Run'?b.run257:1-b.run257;")
 rep(' animate(b,dt,moving,a.sprint)',' b.run257=sprintMix;animate(b,dt,moving,a.sprint)')
 i=s.index(' float patchy=texture2D(roughnessMap')
 j=s.index(' vec3 rayIn=normalize(wp-cameraPosition)',i)
 s=s[:i]+P('wet.txt').read_text()+s[j:]
 rep('size=.046+.065','size=.057+.082')
 P(dst).write_text(s)
