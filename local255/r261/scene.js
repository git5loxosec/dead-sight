let field02
function illumination02(x,z){
 const k=4*(280*clamp(Math.round(z*10)+140,0,279)+clamp(Math.round(x*10)+140,0,279))
 return .21+.59*field02[k+1]/255+.2*field02[k+2]/255
}
async function load02(){
 const r=await fetch('residencia02.ds')
 if(!r.ok)throw Error('Residencia 02')
 const data=await r.blob()
 if(await data.slice(0,4).text()!=='DS02')throw Error('Formato de nivel')
 const buf=await new Response(data.slice(4).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 const size=new DataView(buf).getUint32(0,true),base=size+4
 const [spec,blocks,images,light]=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,4,size)))
 const textures=[]
 let cursor=0
 async function read(){
  while(cursor<images.length){
   const i=cursor++,[off,len]=images[i],url=URL.createObjectURL(new Blob([new Uint8Array(buf,base+off,len)],{type:'image/jpeg'}))
   try{
    const t=await new T.TextureLoader().loadAsync(url);t.flipY=false;t.wrapT=t.wrapS=T.RepeatWrapping
    textures[i]=t
   }finally{URL.revokeObjectURL(url)}
  }
 }
 await Promise.all([read(),read(),read(),read()])
 field02=new Uint8Array(buf,base+light[0],light[1]).slice()
 const atlas=new T.DataTexture(field02,280,280,T.RGBAFormat)
 atlas.minFilter=atlas.magFilter=T.LinearFilter;atlas.needsUpdate=true
 const mats=spec.map(([a,b,c,glass,metalness,roughness],i)=>{
  const map=textures[a]||null
  if(map){map.colorSpace=T.SRGBColorSpace;map.anisotropy=i<8?4:2}
  const m=new T.MeshStandardMaterial({map,normalMap:textures[b]||null,roughnessMap:textures[c]||null,metalnessMap:metalness===1?textures[c]:null,metalness,roughness,side:T.DoubleSide,transparent:glass,opacity:glass?.24:1,depthWrite:!glass})
  m.normalScale.set(.61,-.61);m.forceSinglePass=true
  m.onBeforeCompile=q=>{
   q.uniforms.bake02={value:atlas}
   q.vertexShader='varying vec3 roomPos;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nroomPos=position;')
   q.fragmentShader='uniform sampler2D bake02;varying vec3 roomPos;\n'+q.fragmentShader.replace('#include <opaque_fragment>',`
    vec4 field=texture2D(bake02,(roomPos.xz*10.+140.5)/280.);
    float foot=1.-smoothstep(.02,.56,roomPos.y);
    vec3 bounce=vec3(.51,.52,.56)+vec3(field.r,.5*(field.r+field.g),field.g)*1.22;
    outgoingLight*=bounce*mix(.96,field.a,foot);
    outgoingLight+=diffuseColor.rgb*vec3(1.45,1.15,.79)*field.b*foot*field.a;
    #include <opaque_fragment>`)
  }
  return m
 })
 const root=new T.Group()
 for(const [mat,count,start,ix,len] of blocks){
  const raw=new Int16Array(buf,base+start,count*8),v=new Float32Array(raw.length)
  for(let i=0;i<v.length;i++)v[i]=raw[i]/(i%8<3?1024:i%8<5?2048:32767)
  const geo=new T.BufferGeometry(),array=new T.InterleavedBuffer(v,8)
  for(const [name,k,off] of [['position',3,0],['uv',2,3],['normal',3,5]])geo.setAttribute(name,new T.InterleavedBufferAttribute(array,k,off))
  geo.setIndex(new T.BufferAttribute(new Uint16Array(buf,base+ix,len/2).slice(),1))
  geo.computeBoundingSphere()
  const part=new T.Mesh(geo,mats[mat]);root.add(part);if(geo.boundingSphere.radius<5)cullList02.push(part)
 }
 $('start').textContent='PREPARANDO '+(++loadedModels)+' / 3'
 return {scene:root}
}
function mount02(root){
 S.add(root);sun.castShadow=false;sun.intensity=1.06;skylight257.intensity=1.55
 S.fog=new T.FogExp2(0x776f66,.023)
}
const cullList02=[]
let lastX02=Infinity,lastZ02=Infinity
function cull02(){
 if(Math.abs(C.position.x-lastX02)+Math.abs(C.position.z-lastZ02)<.32)return
 lastX02=C.position.x;lastZ02=C.position.z
 for(const mesh of cullList02){
  const {center,radius}=mesh.geometry.boundingSphere
  const dx=center.x-lastX02,dz=center.z-lastZ02,range=Math.hypot(dx,dz)
  mesh.visible=true
  if(range<radius+3)continue
  // Reject a sphere only if a solid partition spans its complete projected width.
  for(const w of panels02){
   const along=w[3]-w[0]>w[5]-w[2],k=along?0:2,h=2-k
   const numerator=(w[h]+w[h+3])*.5-(along?lastZ02:lastX02)
   const forward=along?dz:dx,lateral=along?dx:dz
   if(numerator*forward<=0||Math.abs(forward)<Math.abs(numerator)+radius+.4)continue
   const t=numerator/forward,projected=(along?lastX02:lastZ02)+t*lateral
   const safe=.28+radius*t*(Math.abs(lateral)+Math.abs(forward))/(Math.abs(forward)-radius)
   if(projected-safe>w[k]&&projected+safe<w[k+3]){mesh.visible=false;break}
  }
 }
}
const panels02=secondMap?solids.filter(w=>w[4]===2.46&&Math.max(w[3]-w[0],w[5]-w[2])>1.3):[]
