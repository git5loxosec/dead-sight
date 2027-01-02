import base64,re,json,os
from pathlib import Path
p=Path('DEAD-SIGHT-0.5.html')
s=p.read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('game-revision" content="253','game-revision" content="254')
sub('function indoor(m,kind)',"""const indirectMap=new T.Data3DTexture(decode('@bounce@'),96,64,48)
indirectMap.format=T.RedFormat;indirectMap.minFilter=indirectMap.magFilter=T.LinearFilter;indirectMap.needsUpdate=true
function restoration(){
 const grid=new Float32Array(decode('@brick@').buffer)
 const g=new T.PlaneGeometry(1.36,1,156,114),pos=g.attributes.position,colors=[]
 for(let i=0;i<pos.count;i++){
  let j=2*((114-Math.floor(i/157))*157+i%157),b=grid[j+1]
  pos.setZ(i,grid[j]);colors.push(.22+.058*b,.212-.078*b,.185-.09*b)
 }
 g.setAttribute('color',new T.Float32BufferAttribute(colors,3));g.computeVertexNormals()
 const mat=new T.MeshStandardMaterial({vertexColors:true,map:wall,normalMap:normal,roughness:.94})
 const kit=fittings('service',(pad,line,stud,shape)=>{
  const red=0x932c21
  for(let x of [3.39,3.51]){
   line(0x64553e,x<3.5?.034:.017,[[x,0,5.17],[x,1.32,5.17],[x,3,5.17]])
   for(let y of [.28,1.91,2.68])pad(0x34302b,x,y,5.16,.13,.034,.126)
  }
  stud(0xad9063,3.39,1.27,5.24,.036,.163)
  shape(new T.TorusGeometry(.102,.012,8,32),red,3.39,1.27,5.32)
  for(let a of [0,Math.PI/3,-Math.PI/3])pad(red,3.39,1.27,5.32,.202,.012,.013,0,0,0,a)
  pad(0x353733,2.39,1.65,5.16,.373,.531,.12,.012)
  pad(0x696854,2.39,1.65,5.22,.354,.51,.024,.006)
  for(let i=0;i<5;i++)pad(0x15171a,2.39,1.79-i*.026,5.234,.198,.01,.006)
  pad(0xc79143,2.39,1.53,5.234,.121,.066,.005)
  for(let i=0;i<3;i++)pad(0x191b1a,2.39,1.542-.014*i,5.238,.089,.006,.005)
  for(let a of [-1,1]){
   line(0x574a3c,.012,[[2.39+.067*a,1.89,5.16],[2.39+.067*a,2.67,5.16],[2.39+.21*a,2.8,5.16],[2.39+.94*a,2.8,5.16]])
   for(let b of [-1,1])stud(0xc9b493,2.39+.146*a,1.65+.22*b,5.233,.008,.007)
  }
  for(let i=-3;i<=3;i++)pad(0x858074,1+.132*i,2.875,8,.009,.009,.35)
 },new T.MeshStandardMaterial({vertexColors:true,roughness:.57,metalness:.32}))
 for(let side of [-1,1]){
  const o=kit.clone();o.rotation.y=side<0?Math.PI:0;o.castShadow=true;S.add(o)
  const patch=new T.Mesh(g,mat);patch.position.set(2.94*side,.766,5.1*side);patch.rotation.y=o.rotation.y;patch.receiveShadow=true;S.add(patch)
 }
}
function indoor(m,kind)""")
sub('stencil();furnish();lobby();','stencil();furnish();restoration();lobby();')
sub('q.uniforms.cellLight={value:irradiance}', 'q.uniforms.cellLight={value:irradiance};q.uniforms.indirectMap={value:indirectMap}')
sub('uniform highp sampler3D cellLight;', 'uniform highp sampler3D cellLight,indirectMap;')
sub('float grime=(1.-local)', '''float indirect=texture(indirectMap,vec3(probe.x*sign(probe.z)/14.+.5,(abs(probe.z)-4.)*.1,probe.y/6.6)).r;
 outgoingLight*=mix(1.,.75+.56*indirect,local);
 outgoingLight+=local*diffuseColor.rgb*indirect*indirect*vec3(.66,.48,.29);
 vec2 serviceUV=vec2(probe.x*sign(probe.z),probe.y);
 float occlusion=exp(-17.*length(max(abs(serviceUV-vec2(2.41,1.62))-vec2(.17,.26),vec2(0.))));
 outgoingLight*=1.-.43*occlusion*(1.-smoothstep(.16,.35,abs(abs(probe.z)-5.1)));
 float grime=(1.-local)''')
sub('let rifle=wep.scene;',"""const weights=decode('@wear@'),slots=@slots@,offsets={}
let cursorWear=0
for(let i in slots){offsets[i]=cursorWear;cursorWear+=2*slots[i]}
wep.scene.traverse(o=>{
 const i=wep.parser.associations.get(o)?.meshes
 if(o.isMesh&&slots[i]){
  if(slots[i]!==o.geometry.attributes.position.count)throw Error('Mesh mismatch')
  o.geometry.setAttribute('wearField',new T.BufferAttribute(weights.slice(offsets[i],offsets[i]+slots[i]*2),2,true))
 }
})
let rifle=wep.scene;""".replace('@slots@',Path('slots.json').read_text()))
sub("!['uv','position','normal'].includes(k)","!['uv','position','normal','wearField'].includes(k)")
sub('q.uniforms.finish={value:clothMap}',r"""q.uniforms.finish={value:clothMap}
    q.vertexShader='attribute vec2 wearField;varying vec2 wornEdge;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nwornEdge=wearField;')""")
sub('uniform sampler2D finish;', 'uniform sampler2D finish;varying vec2 wornEdge;')
sub('float oxide=texture2D(finish,vMapUv*1.17).r;', '''float oxide=texture2D(finish,vMapUv*1.17).r;
     float polished=smoothstep(.15,.83,wornEdge.x)*oxide;
     diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.24,.235,.213),polished*.42);
     diffuseColor.rgb*=1.-wornEdge.y*vec3(.1,.24,.34);''')
sub('-.15*worn,.29,.92);','-.15*worn-.18*polished+.2*wornEdge.y,.26,.94);')
sub('function createHand(left){',"""const sleeves=new Float32Array(decode('@cloth@').buffer)
function createHand(left){""")
s=s[:s.index(' const sleeve=new T.CylinderGeometry')]+''' const sleeve=new T.CylinderGeometry(1,1,1,40,64,true)
 const pts=sleeve.attributes.position
 const start=left?0:pts.array.length
 pts.array.set(sleeves.subarray(start,start+pts.array.length))
 for(const shift of [0,1]){
  const path=[]
  for(let j=2;j<60;j++){
   let v=new V().fromBufferAttribute(pts,j*41+(left?14:25)+shift)
   v.y+=.5875;v.x*=1.01;v.z*=1.01;path.push(v)
  }
  arm.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(path),64,shift?.0008:.0016,5),shift?thread:glove))
 }
''' +s[s.index(' sleeve.computeVertexNormals()'):]
sub('let v=128+Math.random()*80+24*Math.sin((i%128+Math.floor(i/128))*Math.PI*.5)', '''const x=i%128,y=i>>7,warp=(((x>>2)+(y>>2))&3)<2
let v=116+61*Math.sin(((warp?x:y)%4+.5)*Math.PI/4)+Math.random()*29+11*Math.cos((x+y)*Math.PI*.5)''')
s=s[:s.index('function exchange(a){')]+'''const tracksDS=new Float32Array(decode('@reload@').buffer),arcDS=new V(-.058,-.033,.048)
let arcLocal
function exchange(a){
 const t=a.reload>0&&a.cycle?clamp(1-a.reload/a.cycle,0,1)*240:0
 const n=Math.min(239,Math.floor(t)),k=(n+(a.cycle>1.8?241:0))*5
 const val=j=>tracksDS[k+j]+(t-n)*(tracksDS[k+j+5]-tracksDS[k+j])
 return {pose:val(0),reach:val(1),pull:val(2),arc:val(3),bolt:val(4)}
}
''' +s[s.index('function linkMagazine(){'):]
sub('magJoint=magDelta.clone()', 'arcLocal=arcDS.clone().applyMatrix4(inv).sub(new V().applyMatrix4(inv))\n magJoint=magDelta.clone()')
sub('pull=0,bolt=0){','pull=0,bolt=0,arc=0){')
sub('hand.position.addScaledVector(magDelta,pull)','hand.position.addScaledVector(magDelta,pull).addScaledVector(arcDS,arc)')
sub('multiplyScalar(cycle.pull)','multiplyScalar(cycle.pull).addScaledVector(arcDS,cycle.arc)')
sub('cycle.pull,cycle.bolt)','cycle.pull,cycle.bolt,cycle.arc)')
sub('let {pose,reach,pull,bolt}=exchange(p)','let {pose,reach,pull,bolt,arc}=exchange(p)')
sub('gripPose(support.palm,true,reach,pull,bolt)','gripPose(support.palm,true,reach,pull,bolt,arc)')
sub('addScaledVector(magJoint,pull)','addScaledVector(magJoint,pull).addScaledVector(arcLocal,arc)')
for name in ['brick','wear','bounce','cloth','reload']:sub('@'+name+'@',base64.b64encode(Path(name+'.bin').read_bytes()).decode())
Path('candidate.html').write_text(s)
Path('js').write_text(s.split('</script><script>')[-1].split('</script>')[0])
