from read import *
s=(old/'game.js').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
base=json.loads(P('../r274/best.json').read_text())
params=json.loads(P('best.json').read_text())
if len(params)==7:params.extend([1.,.011])
sub('secondMap?'+json.dumps(base)+':','secondMap?'+json.dumps(params)+':')
# Camera exposure in stops. Use the existing flashlight ray to limit the look-ahead.
sub('function illumination02(x,z){','''function meter275(x,z,dx,dz,range){
 const ahead=range>0?Math.min(.85,.64*range):.38
 const light=.72*illumination02(x,z)+.28*illumination02(x+dx*ahead,z+dz*ahead)
 const close=range>0?1-smooth((range-.35)/3.15):0
 return calibration270[7]*(1.185-.39*light)/(1+.123*close)
}
function adapt275(current,target,dt){
 const stops=Math.log2(target/Math.max(.001,current))
 const rate=stops<0?6.15:2.24
 return current*2**(stops*(1-Math.exp(-rate*Math.min(.075,dt))))
}
function illumination02(x,z){''')
a=s.index(' let room=secondMap?1:smooth((Math.abs(p.z)-4.42)')
b=s.index(' wind.value=clock',a)
s=s[:a]+''' frameDelta=dt
 const target259=meter275(p.x,p.z,-Math.sin(yaw),-Math.cos(yaw),lampOn?beamRange270:0)
 R.toneMappingExposure=adapt275(R.toneMappingExposure,target259,dt)
'''+s[b:]
sub('m.strap+.011*v*sway','m.strap+calibration270[8]*v*sway*(1-.22*a.duck)')
sub('m.pitch+=weight*((secondMap?.007:.009)*strike','m.pitch+=weight*(.0068*strike-.0016*m.strapV')
sub('m.x+=weight*(.012*v*sway','m.x+=weight*(.011*v*sway')
sub('beam269.angle=.318+.093*(1-smooth((reach-.45)/2.6))','''const near275=1-smooth((reach-.45)/2.6)
 beam269.angle=.312+.107*near275
 beam269.penumbra=.74+.135*near275''')
sub('beam269.distance=clamp(hit*1.47+.94,1.6,14)','beam269.distance=clamp(Math.min(hit+.14,reach)*1.41+.92,1.55,14)')
sub('float contact=(1.-field.a)*(1.-smoothstep(.025,.51,roomPos.y));','''float contact=(1.-field.a)*(1.-smoothstep(.012,.43,roomPos.y));
    float indirect275=field.b*(.6+.4*field.g);''')
sub('vec3(.119,.092,.064)*field.r*field.a','vec3(.118,.096,.071)*field.r*field.a')
sub('edge*(1.-.47*contact)','edge*(1.-.52*contact)')
sub('field.b*field.a*(foot+.082*(1.-foot)*edge)','indirect275*field.a*(foot+.118*(1.-foot)*edge)')
sub('float detail=lum-dot(avg,Y);','''// Limit microcontrast relative to local radiance, preserving texture in shadows.
 float limit275=.003+.23*max(lum,0.);
 float detail=clamp(lum-dot(avg,Y),-limit275,limit275);''')
sub('(.068*r+.21*bodyCam263*radial*radial)','(.052*r+.245*bodyCam263*radial*radial)')
sub('.25*radial+.57*smoothstep(.72,1.,radial)', '.22*radial+.52*smoothstep(.67,1.,radial)')
sub('.25*r+.57*smoothstep(.72,1.,r)', '.22*r+.52*smoothstep(.67,1.,r)')
sub('.002+.009*max(0.,band)+bodyCam263*.004*(1.-luminance)', '.0017+.007*max(0.,band)+bodyCam263*.0035*(1.-luminance)')
s=s.replace('(.64+.36*radial)','(.72+.28*radial)').replace('(.64+.36*r)','(.72+.28*r)')
(dst/'game.js').write_text(s)
for f in ('index.html','load.js'):(dst/f).write_text((old/f).read_text().replace('content="274"','content="275"').replace('?v=274','?v=275'))
sp.run(['node','pwa.cjs'],check=True)
