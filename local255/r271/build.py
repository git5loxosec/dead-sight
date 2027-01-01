from read import *
s=(old/'game.js').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
baseParams=json.loads(P('../r270/best.json').read_text())
params=json.loads(P('best.json').read_text()) if P('best.json').exists() else baseParams+[4]
sub('const calibration270='+json.dumps(baseParams),'const calibration270=secondMap?'+json.dumps(params)+':'+json.dumps(baseParams))
sub('const mats=spec.map','''const finish271=calibration270[6]/9
 const mats=spec.map''')
sub('  m.onBeforeCompile=q=>{\n   q.uniforms.bake02','''  if(m.normalMap){
   const plaster=i===2||i===3||i===7
   m.normalScale.multiplyScalar(plaster?.94+.46*finish271:.89+.24*finish271)
   if(i===1||i===9||i===13||i===14)m.roughness-=.065*finish271
  }
  m.onBeforeCompile=q=>{
   q.uniforms.bake02''')
sub('float contact=(1.-field.a)*(1.-smoothstep(.06,.72,roomPos.y));','''float contact=(1.-field.a)*(1.-smoothstep(.025,.51,roomPos.y));
    // Preserve contact under furniture. Keep indirect light off deeply occluded surfaces.
    field.a*=.84+.16*field.a;
    bounce+=vec3(.092,.068,.044)*field.r*field.a;''')
sub('edge*(1.-.24*contact)','edge*(1.-.38*contact)')
sub('float clarity=grade270.y','float clarity=grade270.y${secondMap?"*(1.-.38*smoothstep(.16,.55,contrast))":""}')
sub('(.14*r+.45*bodyCam263*radial)','${secondMap?"(.12*r+.32*bodyCam263*radial*radial)":"(.14*r+.45*bodyCam263*radial)"}')
sub('float shadow=1.-smoothstep(.012,.32,lum);','float shadow=1.-smoothstep(.012,.32,lum);\n ${secondMap?"shadow*=.62+.38*smoothstep(.0003,.015,lum);":""}')
sub('const strike=decay269*Math.sin(34*m.timer)','''const strike=decay269*Math.sin(34*m.timer)
  // Torso catches up after a step, fading as the weapon is raised.
  const settle271=strike*(1.-ads)''')
sub('.003*side*strike','(secondMap?.0024*settle271:.003*strike)*side')
sub('.006*side*strike','(secondMap?.0043*settle271:.006*strike)*side')
sub('const sway=Math.sin(t*Math.PI*2)','const sway=Math.sin(t*Math.PI*2-(secondMap?.17*v:0))')
sub('m.pitch+=weight*(.009*strike','m.pitch+=weight*((secondMap?.007:.009)*strike')
(dst/'game.js').write_text(s)
for k in ['index.html','load.js']:(dst/k).write_text((old/k).read_text().replace('content="270"','content="271"').replace('?v=270','?v=271'))
sp.run(['node','pwa.cjs'],check=True)
