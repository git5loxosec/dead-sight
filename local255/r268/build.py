from read import *
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates,distance_transform_edt
sp.run(['python','cover.py'],check=True)
data=bytearray(raw)
field=np.frombuffer(data,'u1',light[1],base+light[0]).reshape(560,560,4)
a=np.load('probes.npy');samples=np.full((112,112,2),np.nan)
samples[tuple((a[:,:2]/5).astype(int).T)]=a[:,2:]
ind=distance_transform_edt(np.isnan(samples[:,:,0]),return_distances=False,return_indices=True)
values=samples[tuple(ind)]
occlusion,sky=[map_coordinates(gaussian_filter(values[:,:,i],sigma),np.mgrid[0:560,0:560]/5,order=1,mode='nearest') for i,sigma in enumerate([.58,1.22])]
def byte(x):return np.clip(np.rint(x),0,255)
# Preserve directional sunlight and fine contacts. Occlusion affects the floor most.
field[:,:,3]=byte(field[:,:,3]*(1-.24*occlusion))
for j,gain in enumerate([53,81]):field[:,:,j]=byte((field[:,:,j]*.947+gain*sky)*(1-.08*occlusion))
field[:,:,2]=byte(field[:,:,2]*(1-.38*occlusion)+sky*18)
(dst/'residencia02.ds').write_bytes(b'DS02'+gzip.compress(data,mtime=0))
s=(old/'game.js').read_text()
def sub(x,y):
 global s
 assert s.count(x)==1,x
 s=s.replace(x,y)
hold,radius,sole=json.loads(P('fit.json').read_text())
sub('const w=(1-smooth(lock.time/0.3))*(1-smooth((dx*dx+dz*dz)/0.052))*(1-smooth(lift/.037))',f'''const reach=1-smooth((dx*dx+dz*dz)/{radius})
   const w=(1-smooth((lock.time-{hold})/{.30-hold}))*reach*reach*(1-smooth((lift-{sole})/{.037-sole}))''')
sub('b.twist267=ease','''// Independent pelvic loading and shoulder counterbalance, evaluated only on visible rigs.
 const gaitLoad=sample259(b.gait257,1)*smooth(velocity/1.75)*(1-.48*a.duck)
 b.sway268=ease(b.sway268||0,.015*gaitLoad+.006*lateral,dt,14)
 b.twist267=ease''')
sub('b.rig.Spine.rotateZ(.023*transfer)','''b.rig.Spine.rotateZ(.023*transfer+b.sway268)
 b.rig.Spine1.rotateZ(-.64*b.sway268)
 b.rig.Neck.rotateZ(-.36*b.sway268)''')
sub('strap:0,strapV:0,phase:','strap:0,strapV:0,belt:0,beltSpeed:0,phase:')
sub('m.mountYaw=weight*.005*loadSide','''// Sternum follows lateral acceleration through a critically damped mount.
  const target=clamp(loadSide,-2.1,2.1),k=19,decay=Math.exp(-k*dt)
  const offset=(m.belt||0)-target,impulse=((m.beltSpeed||0)+k*offset)*dt
  m.belt=target+(offset+impulse)*decay
  m.beltSpeed=((m.beltSpeed||0)-k*impulse)*decay
  const response=.31*loadSide+.69*m.belt
  m.mountYaw=weight*(.0049*response-.00048*m.turn)
  m.x+=weight*.0028*m.belt''')
sub('.007*loadSide+.0036*v','.0068*response+.0036*v')
sub('m.pitch+=weight*(.004*v*sample259(t,11)-.004*m.follow-.004*landing)','m.pitch+=weight*(.004*v*sample259(t,11)-.004*m.follow-.004*landing-.0012*m.belt*m.side)')
sub('vec2 shift259=axis*r*.14*lens;', 'vec2 shift259=axis*r*(.14+.045*bodyCam263*radius263)*lens;')
sub('1.17-irradiated*.37','1.19-irradiated*.405')
(dst/'game.js').write_text(s)
sp.run(['node','pwa.cjs'],check=True)
