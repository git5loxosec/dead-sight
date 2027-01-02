from pathlib import Path
import shutil,subprocess,base64
old=Path('../r257')
def b(k):return base64.b64encode(Path(k+'.bin').read_bytes()).decode()
shutil.copytree(old/'dist','dist',dirs_exist_ok=True)
for dst in ['dist/index.html','dist/load.js','dist/game.js','DEAD-SIGHT-0.5.html']:
 s=(old/dst).read_text().replace('game-revision" content="257','game-revision" content="258').replace('?v=257','?v=258')
 if dst in ['dist/index.html','dist/load.js']:
  Path(dst).write_text(s);continue
 def sub(a,c):
  global s
  assert s.count(a)==1,a[:55]
  s=s.replace(a,c)
 def between(a,c,new):
  global s
  i=s.index(a);j=s.index(c,i+len(a));s=s[:i]+new+s[j:]
 between('const aoData=new','function weather(m)',"""// Packed contact, horizon and capillary field. No per-load wall loop.
const aoTex=new T.DataTexture(decode('@yard'),256,256,T.RGBAFormat)
aoTex.magFilter=T.LinearFilter;aoTex.minFilter=T.LinearMipmapLinearFilter
aoTex.generateMipmaps=true;aoTex.needsUpdate=true
""".replace('@yard',b('yard')))
 sub('\nbake()\n','\n')
 sub(' float edge=texture2D(contact,wp.xz/32.+.5).r;',""" ${m===ground.material?'':'vec3 surface258=texture2D(contact,wp.xz/32.+.5).rgb;'}
 float edge=surface258.r;""")
 sub(" if(m===ground.material)Object.assign(q.uniforms,wetUniforms)",""" if(m===ground.material){
 Object.assign(q.uniforms,wetUniforms)
 q.fragmentShader=q.fragmentShader.replace('#include <roughnessmap_fragment>',`
 #include <roughnessmap_fragment>
 vec3 surface258=texture2D(contact,wp.xz/32.+.5).rgb;
 float damp=smoothstep(.04,.56,surface258.b);
 float head258=-(wp.y+.02)*.62+.017*(surface258.b-.36)-.029*(texture2D(roughnessMap,vMapUv).b-.51);
 float wet=smoothstep(.001,.0058,head258)*smoothstep(.4,.9,surface258.r);
 roughnessFactor=mix(roughnessFactor,.265,damp*.68);
 roughnessFactor=mix(roughnessFactor,.105,wet);
 diffuseColor.rgb*=mix(vec3(1.),vec3(.54,.59,.64),damp);
 `).replace('#include <normal_fragment_maps>',`
 #include <normal_fragment_maps>
 normal=normalize(mix(normal,viewMatrix[1].xyz,wet*.88));
 `)
 }""")
 between(' vec2 uvWater=wp.xz*.10;', ' vec3 rayIn=normalize(wp-cameraPosition);',""" // The horizon attenuates sky fill independently of sun shadows.
 outgoingLight*=mix(vec3(.63,.65,.66),vec3(1.1,1.13,1.16),surface258.g);
 outgoingLight=mix(outgoingLight,vec3(dot(outgoingLight,vec3(.2126,.7152,.0722))),.19);
""")
 sub('float fresnel=.04+.7*pow(max(0.,1.+rayIn.y),4.);',"""float graze=clamp(1.+rayIn.y,0.,1.);
 float fresnel=.0204+.9796*graze*graze*graze*graze*graze;""")
 sub('outgoingLight=mix(outgoingLight,outgoingLight*.58+skySample*fresnel,wet*.71);',"""outgoingLight=mix(outgoingLight,skySample,wet*fresnel);""")
 between("const indirectMap=new T.Data3DTexture(", "indirectMap.magFilter=", """const indirectMap=new T.Data3DTexture(decode('@room'),48,32,24)
indirectMap.format=T.RGBAFormat;indirectMap.minFilter=""".replace('@room',b('room')))
 between(' float indirect=texture(indirectMap',' vec2 serviceUV=',""" // Alpha records accessible volume; normalize trilinear weights across masonry.
 vec4 bounce258=texture(indirectMap,vec3(probe.x*sign(probe.z)/14.+.5,(abs(probe.z)-4.)*.1,probe.y/6.6));
 vec3 flux=bounce258.rgb/max(.42,bounce258.a);
 flux*=flux;
 float cavity=smoothstep(.03,.92,bounce258.a);
 outgoingLight*=mix(vec3(1.),vec3(.72+.24*cavity)+.28*flux,local);
 outgoingLight+=local*diffuseColor.rgb*flux*vec3(.72,.69,.66)*(.52+.48*cavity);
""")
 for start,k in [("grain255.weave=microField('",'cloth'),("grain255.steel=microField('",'steel'),("const grain255={hide:microField('",'hide')]:
  between(start,"',false,256)",start+b(k))
 sub(' normal=normalize(normal-tilt255*inversesqrt(1.+14.*dot(tilt255,tilt255)));',""" vec3 relief258=tilt255*inversesqrt(1.+14.*dot(tilt255,tilt255));
 normal=normalize(normal-relief258);""")
 sub('roughnessFactor=clamp(roughnessFactor-height255*${polish},.22,1.);',"""roughnessFactor=clamp(roughnessFactor-height255*${polish}+.27*dot(relief258,relief258),.22,1.);""")
 # Filter specular normals AFTER the height perturbation for the rifle.
 sub("q.fragmentShader=q.fragmentShader.replace('#include <normal_fragment_maps>',`\n     #include <normal_fragment_maps>\n     vec3 dxN", """q.fragmentShader=q.fragmentShader.replace('#include <lights_physical_fragment>',`
     vec3 dxN""")
 sub('roughnessFactor=sqrt(min(1.,roughnessFactor*roughnessFactor+variance));','roughnessFactor=sqrt(min(1.,roughnessFactor*roughnessFactor+variance));\n     #include <lights_physical_fragment>')
 sub('q.uniforms.finish={value:clothMap}','q.uniforms.finish={value:grain255.steel}')
 Path(dst).write_text(s)
subprocess.run(['node','pwa.cjs'],check=True)
