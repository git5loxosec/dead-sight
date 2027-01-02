from pathlib import Path as P
import json,numpy as np,base64,subprocess
g=np.load('plan.npz')
def src(k):return (P('../r260/dist')/k).read_text()
def save(k,s): (P('dist')/k).write_text(s)
s=src('game.js')
def sub(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
def before(a,b):sub(a,b+a)
s="""const secondMap=new URLSearchParams(location.search).get('map')==='2'
const floor02=secondMap?decode('"""+base64.b64encode(np.packbits(g['walk']).tobytes()).decode()+"""'):null
const bases02=[[[0,10.5],[-1.5,11],[1.5,11]],[[6,-11],[7.5,-11],[9,-11]]]
"""+s
before('cover(0,-.12,0,22','if(!secondMap){\n')
before('function terrain(x,z,up=false){',""" }else{
solids.push(..."""+json.dumps(g['boxes'].tolist(),separators=(',',':'))+""",[-14,-.22,-14,14,0,14,0],[-14,2.45,-14,14,2.6,14,0])
}
""")
before(' const v=Math.abs(z),u=x*Math.sign(z)',''' if(secondMap){
 const k=(Math.round(z*10)+140)*280+Math.round(x*10)+140
 return !up&&Math.abs(x)<14&&Math.abs(z)<14&&(floor02[k>>3]&(128>>(k&7)))?0:null
 }
''')
sub('i=-20;i<=20','i=secondMap?-23:-20;i<=(secondMap?23:20)')
sub('x:[0,-3,3][j]*(team?-1:1),y:0,z:(team?-1:1)*11.5','x:secondMap?bases02[team][j][0]:[0,-3,3][j]*(team?-1:1),y:0,z:secondMap?bases02[team][j][1]:(team?-1:1)*11.5')
before('for(let up of [false,true])for(let i=', 'const gridScale=secondMap?4:2\n')
sub('i=secondMap?-23:-20;i<=(secondMap?23:20)','i=secondMap?-46:-20;i<=(secondMap?46:20)')
sub('j=-26;j<=26;j++','j=secondMap?-52:-26;j<=(secondMap?52:26);j++')
sub('let x=i/2,z=j/2,y=terrain','let x=i/gridScale,z=j/gridScale,y=terrain')
sub('key(q.x*2+dx,q.z*2+dz','key(q.x*gridScale+dx,q.z*gridScale+dz')
sub('key(Math.round(a.x*2)+dx,Math.round(a.z*2)+dz','key(Math.round(a.x*gridScale)+dx,Math.round(a.z*gridScale)+dz')
before(' a.idx=a.idx||0',''' if(secondMap){
 const lane=b.id>>1
 checkpoints=[[-.5,5],[.5,1],[4,0],[4,-4],[6,-6],[7,-10],[-5,-5],[-10,1],[0,10]]
 if(b.team)checkpoints.reverse()
 if(a.idx==null)a.idx=lane
 if(!a.target&&foes.length&&g.time>6&&!a.mark){const enemy=foes[0];a.mark=nearest(enemy);a.until=g.time+2}
 }
''')
sub('let via=a.detour','let via=!secondMap&&a.detour')
before('let wall=tex(', 'let skipYard=secondMap\n')
sub('function tex(url){','function tex(url){if(skipYard)return new T.Texture();')
before('terrainPBR(ground,tex(', 'if(!secondMap){\n')
before('const landscape=tex(', '''}else{S.remove(ground);targets.length=0}
skipYard=false
''')
sub('stencil();furnish();restoration();lobby();','stencil();if(!secondMap){furnish();restoration()}lobby();')
sub(' waterPass()',' if(!secondMap)waterPass()') if s.count(' waterPass()')==1 else sub('\n waterPass()','\n if(!secondMap)waterPass()')
sub('let resolved=film&&','let resolved=!secondMap&&film&&')
sub('let inside=Math.abs(p.z)>','let inside=secondMap||Math.abs(p.z)>')
sub('lit=inside?voxels','lit=secondMap?illumination02(p.x,p.z):inside?voxels')
sub('bulb=inside?voxels','bulb=!secondMap&&inside?voxels')
sub('let irradiated=voxels','let irradiated=secondMap?illumination02(p.x,p.z):voxels')
sub('let room=smooth((Math.abs(p.z)','let room=secondMap?1:smooth((Math.abs(p.z)')
sub('let inside=smooth((Math.abs(p.z)','let inside=secondMap?1:smooth((Math.abs(p.z)')
sub('room=Math.abs(b.x)<6.3','room=secondMap||Math.abs(b.x)<6.3')
sub('const wood=a.up||','const wood=secondMap||a.up||')
sub("Promise.all(['operator.glb','rifle.glb','house.glb'].map(readGLB))",P('scene.js').read_text()+"\nPromise.all([readGLB('operator.glb'),readGLB('rifle.glb'),secondMap?load02():readGLB('house.glb')])")
sub('buildHouse(home.scene)','if(secondMap)mount02(home.scene);else buildHouse(home.scene)')
sub(" $('modes').hidden="," $('maps').hidden=!!socket||active; $('modes').hidden=")
sub('let wood=Math.abs(a.z)>4.8','let wood=secondMap||Math.abs(a.z)>4.8')
sub(' q.fragmentShader=\'varying float dustLight;',""" if(secondMap){
  q.uniforms.daylight02={value:atlas02}
  q.vertexShader='uniform sampler2D daylight02;\\n'+q.vertexShader.replace('float inside=step(4.8,abs(position.z))*step(abs(position.x),6.2);','float inside=1.;').replace('vec4 volume=texture(probes,vec3(position.x*sign(position.z)/14.+.5,(abs(position.z)-4.)*.1,position.y/6.6));','vec4 volume=texture2D(daylight02,position.xz/28.+.5); volume.a=volume.b;')
 }
 q.fragmentShader='varying float dustLight;""")
sub('let field02','let field02,atlas02')
sub('atlas.minFilter=atlas.magFilter','atlas02=atlas;atlas.minFilter=atlas.magFilter')
sub('const target259=.96+(light-.96)*room','const target259=secondMap?1.49-irradiated*.45:.96+(light-.96)*room')
sub('if(!secondMap)waterPass()','if(!secondMap)waterPass();else cull02()')
save('game.js',s)
h=src('index.html').replace('content="260"','content="261"').replace('?v=260','?v=261')
h=h.replace(' RESIDENCIA 01 <em>', ' <span id="mapLabel">RESIDENCIA 01</span> <em>').replace('<p id=modes','''<div id="maps" role="group" aria-label="Mapa"><button data-map="1">Residencia 01</button><button data-map="2">Residencia 02</button></div><p id=modes''')
h=h.replace('</title>','''</title><style>#menu #maps{display:flex;width:clamp(270px,30vw,365px);gap:6px;margin:1.5vh 0 0}#menu #maps[hidden]{display:none}#maps button{flex:1;font-size:12px;padding:9px 0;background:#15191bb0;border:1px solid #efffff45;color:#eee}#maps button[aria-pressed=true]{border-color:#ff784e;background:#522817bb;box-shadow:inset 0 -2px #ff7547}#menu #modes{margin-top:6px}#mapLabel{margin:0 .65em}@media(max-height:400px){#maps button{padding:6px 0}}</style>''')
h=h.replace('</title>', '</title><meta name="credits" content="Residencia 02 · Dream784 / CGTrader 5934905, Royalty Free No AI · Poly Haven CC0">')
save('index.html',h)
save('manifest.webmanifest',src('manifest.webmanifest').replace('DEAD SIGHT · Residencia 01','DEAD SIGHT').replace('en Residencia 01.','en Residencia 01 o Residencia 02.'))
save('load.js',"""const mapURL=new URL(location.href),selection=mapURL.searchParams.get('map')==='2'?'2':'1'
document.title='DEAD SIGHT • Residencia 0'+selection
document.getElementById('mapLabel').textContent='RESIDENCIA 0'+selection
for(const button of document.querySelectorAll('#maps button')){
 const id=button.dataset.map
 button.setAttribute('aria-pressed',String(id===selection))
 button.onclick=()=>{if(id!==selection){mapURL.searchParams.set('map',id);location.replace(mapURL.href)}}
}
"""+src('load.js').replace('?v=260','?v=261'))
subprocess.run(['node','pwa.cjs'],check=True)
