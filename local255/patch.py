from pathlib import Path
from base64 import b64encode
for src,dst in [('../candidate.html','DEAD-SIGHT-0.5.html'),('../release/dist/game.js','game.js')]:
 s=Path(src).read_text().replace('game-revision" content="254','game-revision" content="255')
 def sub(a,b):
  global s
  assert s.count(a)==1,(a[:60],s.count(a))
  s=s.replace(a,b)
 pre="""// Single channel linear fields. One filtered sample drives relief, tint and gloss.
function microField(data,cloud=false){
 const bytes=decode(data)
 let storage=bytes
 if(cloud){
  storage=new Uint8Array(4*bytes.length).fill(255)
  for(let i=0;i<bytes.length;i++)storage[i*4+3]=bytes[i]
 }
 const t=new T.DataTexture(storage,192,192,cloud?T.RGBAFormat:T.RedFormat)
 if(!cloud)t.wrapS=t.wrapT=T.RepeatWrapping
 t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true
 return t
}
const grain255={}
"""
 for k in ['oak','plaster','steel','weave','smoke']:
  pre+="grain255."+k+"=microField('"+b64encode(Path(k+'.raw').read_bytes()).decode()+"',"+str(k=='smoke').lower()+")\n"
 pre+=r"""
function relief255(q,field,uv,depth,tint,polish){
 q.uniforms.micro255={value:field}
 q.fragmentShader='uniform sampler2D micro255;\n'+q.fragmentShader.replace('#include <normal_fragment_maps>',`
 #include <normal_fragment_maps>
 float height255=texture2D(micro255,${uv}).r-.495;
 vec3 px255=dFdx(-vViewPosition),py255=dFdy(-vViewPosition);
 vec3 u255=cross(py255,normal),v255=cross(normal,px255);
 float det255=dot(px255,u255);
 vec3 grad255=(u255*dFdx(height255)+v255*dFdy(height255))*sign(det255)/max(abs(det255),1.e-9);
 vec3 tilt255=grad255*${depth};
 normal=normalize(normal-tilt255*inversesqrt(1.+14.*dot(tilt255,tilt255)));
 diffuseColor.rgb*=1.+height255*${tint};
 roughnessFactor=clamp(roughnessFactor-height255*${polish},.22,1.);
 `)
}
"""
 sub('const voxels=decode(',pre+'const voxels=decode(')
 sub('function indoor(m,kind){',"""function indoor(m,kind){
 m.customProgramCacheKey=()=>'room255-'+kind""")
 sub('vec3(.46,.55,.35),grime);\n #include <opaque_fragment>`)','''vec3(.46,.55,.35),grime);
 #include <opaque_fragment>`)
 if(kind==='wood')relief255(q,grain255.oak,'vMapUv*vec2(3.4,1.32)',.0026,.84,.31)
 else relief255(q,grain255.plaster,'vMapUv*2.25',.0039,.82,.21)''')
 sub("    q.fragmentShader=q.fragmentShader.replace('#include <normal_fragment_maps>',`\n     #include <normal_fragment_maps>\n     vec3 dxN", """    relief255(q,grain255.steel,'vMapUv*5.7',.000125,.63,.37)
    q.fragmentShader=q.fragmentShader.replace('#include <normal_fragment_maps>',`
     #include <normal_fragment_maps>
     vec3 dxN""")
 sub('(.72+.58*fold);\n  `)','''(.72+.58*fold);
  `)
  relief255(q,grain255.weave,'vMapUv*4.6',.00054,.66,.15)''')
 sub('.058,.59,.99);\n  `)','''.058,.59,.99);
  `)
  relief255(q,grain255.weave,'stitchUV*1.25',.00035,.87,.16)''')
 sub('return sum*stride;', '''// Single scattering with directional phase and extinction along the beam.
  float mu=dot(dir,normalize(vec3(-20.,26.,-13.)));
  float phase=.84/pow(max(.36,1.16-.8*mu),1.5);
  return (1.-exp(-.115*sum))*(.45+.73*phase)/.115;''')
 sub('light+=glowSum*.0065;', '''// Compress the bright halo before the film curve, retaining highlight colour.
  light+=glowSum*vec3(.016,.013,.010)/(1.+.09*glowSum);
  float haze255=1.-exp(-.009*max(0.,min(-pos.z,34.)-4.));
  light=mix(light,vec3(.31,.364,.418),haze255*.53);''')
 sub('let smokeIndex=0', '''for(const m of smoke){
 m.material.map=grain255.smoke;m.material.blending=T.NormalBlending;m.visible=false
 }
const dust255=Array.from({length:8},()=>{
 const d=new T.Sprite(new T.SpriteMaterial({map:grain255.smoke,transparent:true,depthWrite:false}))
 d.visible=false;d.vel=new V();S.add(d);return d
})
let plume255=0
function puff255(at,n,wood){
 const d=dust255[plume255++%dust255.length]
 d.position.copy(at).addScaledVector(n,.048)
 d.visible=true;d.age=0;d.vel.copy(n).multiplyScalar(.87)
 d.vel.y+=.17;d.material.color.setHex(wood?0xb49775:0xc5bbab)
 d.material.rotation=plume255*2.4;d.scale.setScalar(.09);d.material.opacity=.62
}
let smokeIndex=0''')
 sub('chips(at,normal,e.k);','chips(at,normal,e.k);puff255(at,normal,e.k);')
 sub('for(let m of smoke){','''for(const d of dust255){
  if(!d.visible)continue
  d.age+=dt
  if(d.age>=.63){d.visible=false;continue}
  d.position.addScaledVector(d.vel,dt*Math.exp(-5*d.age));d.position.y+=dt*.048
  d.material.opacity=.62*(1-d.age/.63)**2;d.material.rotation+=dt*.43
  d.scale.setScalar(.09+.54*(1-Math.exp(-4*d.age)))
 }
 for(let m of smoke){''')
 sub('m.scale.setScalar(.068+(1-m.life)*.44);m.material.opacity=Math.max(0,m.life*.122)', '''m.material.rotation+=dt*(.33+2*m.drift)
 m.scale.setScalar(.095+(1-m.life)*.53);m.material.opacity=Math.max(0,m.life*.38)
 m.material.color.setRGB(.29+.68*m.life**9,.32+.33*m.life**9,.35+.13*m.life**9)''')
 sub('[...cases,...smoke]', '[...cases,...smoke,...dust255]')
 a=s.index(' // Project a sample towards the scene sun')
 b=s.index('  // Single scattering',a)
 s=s[:a]+Path('beams.txt').read_text()+s[b:]
 Path(dst).write_text(s)
