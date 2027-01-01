from read import *
import re
lines=(old/'game.js').read_text().splitlines(True)
omit=[(7,7),(14,26),(28,28),(30,30),(33,44),(407,420),(471,622),(661,1087)]
overwrite={1:'const secondMap=true',47:' let up=false',48:'',2305:' let lit=illumination02(p.x,p.z),bulb=0',3291:' let irradiated=illumination02(p.x,p.z)',3295:' const target259=1.19-irradiated*.405-.083*nearLight'}
s=''.join(overwrite[i]+'\n' if i in overwrite else l for i,l in enumerate(lines,1) if not any(a<=i<=b for a,b in omit))
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('skipYard=false\nconst landscape','skipYard=false;S.remove(ground);targets.length=0\nconst landscape')
sub("secondMap?load02():readGLB('house.glb')","load02()")
sub('if(secondMap)mount02(home.scene);else buildHouse(home.scene)','mount02(home.scene)')
sub('if(!secondMap){furnish();restoration()}','')
sub("secondMap?"+P('../r273/best.json').read_text()+':','secondMap?'+P('best.json').read_text()+':')
# Weight indirect occlusion by vertical proximity, and soften the response near walls.
sub('1.-.42*contact','1.-.47*contact')
sub('field.a*=.78+.22*field.a;', 'field.a*=.75+.25*field.a;')
sub('vec3(.106,.081,.056)*field.r*field.a','vec3(.119,.092,.064)*field.r*field.a')
sub('foot+.065*(1.-foot)*edge','foot+.082*(1.-foot)*edge')
sub('(.078*r+.24*bodyCam263*radial*radial)','(.068*r+.21*bodyCam263*radial*radial)')
sub('1.-.38*smoothstep(.16,.55,contrast)','1.-.46*smoothstep(.135,.52,contrast)')
sub('(.84+.16*v)','(.80+.20*v)')
sub('const sway=Math.sin(t*Math.PI*2-(secondMap?.17*v:0))','const sway=Math.sin(t*Math.PI*2-.185*v-.026*m.side)')
sub('target259>R.toneMappingExposure?2.35:5.4','target259>R.toneMappingExposure?2.05:5.85')
sub('m.strap+.012*v*sway','m.strap+.011*v*sway')
sub('q.uniforms.flutter=wind;q.uniforms.probes={value:irradiance}','q.uniforms.flutter=wind')
sub('uniform highp sampler3D probes;','')
# Sample the light field continuously across cell boundaries.
start=s.index('function illumination02(')
s=s[:start]+'''function illumination02(x,z){
 const u=clamp(x*20+280,0,558.999),v=clamp(z*20+280,0,558.999)
 const i=u|0,j=v|0,a=u-i,b=v-j,k=(j*560+i)*4
 const t=k+2240
 const sky=(field02[k+1]*(1-a)+field02[k+5]*a)*(1-b)+(field02[t+1]*(1-a)+field02[t+5]*a)*b
 const warm=(field02[k+2]*(1-a)+field02[k+6]*a)*(1-b)+(field02[t+2]*(1-a)+field02[t+6]*a)*b
 return .21+(.59*sky+.2*warm)/255
}
'''+s[s.index('async function load02()',start):]
sub('beam269.angle=.315+.087','beam269.angle=.318+.093')
sub('beam269.intensity=Math.min(39,.58+reach*reach*1.98)','beam269.intensity=Math.min(39,.49+reach*reach*1.92)')
sub("$('maps').hidden=!!socket||active; ","")
def cut(start,end):
 global s
 i=s.index(start);j=s.index(end,i)
 s=s[:i]+s[j:]
cut('let skipYard=secondMap','const cube=new T.BoxGeometry()')
sub('if(skipYard)return new T.Texture();','')
cut('const wn=tex(', 'function halo(){')
cut('function block(x,y,z,w,h,d,map=wall','const landscape=tex(')
cut('// A single low-resolution reflected view','let frameDelta=1/60')
cut(' ground.geometry=(adaptiveLow',' const optic=active')
sub('function draw(){','function draw(){\n cull02()')
sub('const walls=[],solids=[],fixtures=[]','const solids=[],fixtures=[]')
cut('function cover(x,y,z,w,h,d','solids.push(...[[')
cut(' let checkpoints=[[lane,',' a.idx=a.idx||0')
sub(' a.idx=a.idx||0',' let checkpoints=patrol02[(b.id>>1)%3];if(b.team)checkpoints=checkpoints.slice().reverse()\n a.idx=a.idx||0')
(dst/'game.js').write_text(s)
html=(old/'index.html').read_text().replace('content="273"','content="274"').replace('?v=273','?v=274').replace('Entra en dos residencias','Entra en Residencia 02')
html=re.sub('<div id="maps".*?</div>','',html)
html=re.sub(r"const url='https://git5loxosec.github.io/dead-sight/.*","const url='https://git5loxosec.github.io/dead-sight/'",html)
html=re.sub('residencia 01','Residencia 02',html,flags=re.I).replace('id="mapLabel">Residencia 02','id="mapLabel">RESIDENCIA 02')
html=re.sub(r"#menu #maps.*?#menu #modes\{margin-top:6px\}","#menu #modes{margin-top:2vh}",html).replace("@media(max-height:400px){#maps button{padding:6px 0}}","")
(dst/'index.html').write_text(html)
loader=(old/'load.js').read_text()
(dst/'load.js').write_text("""const mapURL=new URL(location.href)
if(mapURL.searchParams.has('map')){
 mapURL.searchParams.delete('map')
 history.replaceState(history.state,'',mapURL)
}
"""+loader[loader.index('const canvasDS'):].replace('?v=273','?v=274'))
(dst/'manifest.webmanifest').write_text((old/'manifest.webmanifest').read_text().replace('Residencia 01 o ',''))
sp.run(['node','pwa.cjs'],check=True)
