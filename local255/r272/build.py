from read import *
s=(old/'game.js').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
# Keep the low-power path on a single lookup with the same near-black response.
sub('col*=(1.+grade270.z*(1.-smoothstep(.012,.32,dot(col,vec3(.2126,.7152,.0722)))))','''float y272=dot(col,vec3(.2126,.7152,.0722));
 float toe272=1.-smoothstep(.012,.32,y272);
 ${secondMap?"toe272*=.54+.46*smoothstep(.0003,.012,y272);":""}
 col*=(1.+grade270.z*toe272)''')
sub('secondMap?'+P('../r271/best.json').read_text()+':','secondMap?'+P('best.json').read_text()+':')
# Integrate footfall at its fractional time within the simulation tick.
sub('m.timer=0\n }\n m.phase%=2','m.timer=secondMap?-dt*(1-(m.phase-Math.floor(m.phase))*length/Math.max(ds,.00001)):0\n }\n m.phase%=2')
sub('field.a*=.84+.16*field.a;', 'field.a*=.78+.22*field.a;')
sub('vec3(.092,.068,.044)*field.r*field.a','vec3(.104,.074,.047)*field.r*field.a')
sub('1.-.38*contact','1.-.42*contact')
sub('shadow*=.62+.38*smoothstep(.0003,.015,lum);','shadow*=.54+.46*smoothstep(.0003,.012,lum);')
sub('(.12*r+.32*bodyCam263*radial*radial)','(.085*r+.27*bodyCam263*radial*radial)')
sub('const settle271=strike*(1.-ads)','const settle271=strike*(1.-ads)*(1.-.24*a.duck)')
(dst/'game.js').write_text(s)
for k in ['index.html','load.js']:(dst/k).write_text((old/k).read_text().replace('content="271"','content="272"').replace('?v=271','?v=272'))
sp.run(['node','pwa.cjs'],check=True)
