from read import *
s=(old/'game.js').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
from remodel import repair
s=repair(s)
sub('secondMap?'+P('../r272/best.json').read_text()+':','secondMap?'+P('best.json').read_text()+':')
sub('const settle271=strike*(1.-ads)*(1.-.24*a.duck)','const settle271=strike*(1.-ads)*(1.-.24*a.duck)*(.84+.16*v)')
sub('(.085*r+.27*bodyCam263*radial*radial)','(.078*r+.24*bodyCam263*radial*radial)')
sub('vec3(.104,.074,.047)*field.r*field.a','vec3(.106,.081,.056)*field.r*field.a')
(dst/'game.js').write_text(s)
for k in ['index.html','load.js']:(dst/k).write_text((old/k).read_text().replace('content="272"','content="273"').replace('?v=272','?v=273'))
page=dst/'index.html';page.write_text(page.read_text().replace('<h1 aria-label=',''+P('share.html').read_text()+'<h1 aria-label=',1))
sp.run(['node','pwa.cjs'],check=True)
