from read import *
s=(old/'game.js').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
baseParams=json.loads(P('../r275/best.json').read_text())
params=json.loads(P('best.json').read_text())
if len(params)==9:params.extend([2.24,17])
sub('secondMap?'+json.dumps(baseParams)+':','secondMap?'+json.dumps(params)+':')
# Project actual low furniture triangles onto the existing 5 cm grid.
import numpy as np
from scipy.ndimage import gaussian_filter
support=np.zeros((560,560),np.float32)
for mat,n,vo,io,size,*_ in blocks:
 if mat<8:continue
 xyz=np.frombuffer(raw,'<i2',8*n,base+vo).reshape(-1,8)[:,:3]/1024
 tri=xyz[np.frombuffer(raw,'<u2',size//2,base+io).reshape(-1,3)]
 for t in tri[tri[:,:,1].max(1)<.48]:
  a,b,c=t[:,[0,2]]*20+280
  count=max(2,int(np.ceil(np.ptp(t[:,[0,2]],axis=0).max()*30)))
  i,j=np.tril_indices(count+1)
  p=np.rint(a+(b-a)*((i-j)/count)[:,None]+(c-a)*(j/count)[:,None]).astype(int)
  np.maximum.at(support,(p[:,1],p[:,0]),np.exp(-5*t[:,1].mean()))
data=bytearray(raw)
atlas=np.frombuffer(data,np.uint8,light[1],base+light[0]).reshape(560,560,4)
shade=.22*gaussian_filter(support,.95)+.14*gaussian_filter(support,3.1)
prev=atlas[:,:,3].copy()
atlas[:,:,3]=np.rint(prev*(1-shade))
print('AO texels',np.count_nonzero(prev!=atlas[:,:,3]))
(dst/'residencia02.ds').write_bytes(b'DS02'+gzip.compress(data,mtime=0))
sub('const rate=stops<0?6.15:2.24','''// Let small changes settle slowly while reacting faster to abrupt highlights.
 const rate=(stops<0?6.45:calibration270[9])*(.79+.34*smooth(Math.abs(stops)/.21))''')
sub('const omega=17,','const omega=calibration270[10],')
sub('-.006*m.follow-.005*v','-.0057*m.follow-.00027*m.velocity-.005*v')
sub('const ahead=range>0?Math.min(.85,.64*range):.38','const ahead=range>0?Math.min(.94,.69*range):.46')
sub('const light=.72*illumination02(x,z)+.28*illumination02','const light=.67*illumination02(x,z)+.33*illumination02')
sub('beam269.penumbra=.74+.135*near275','beam269.penumbra=.77+.13*near275')
sub('float limit275=.003+.23*max(lum,0.);','float limit275=.002+.22*max(lum,0.)/(1.+contrast);')
sub('vec3(.118,.096,.071)*field.r*field.a','vec3(.123,.102,.077)*field.r*field.a')
sub('float indirect275=field.b*(.6+.4*field.g);','float indirect275=field.b*(.66+.34*field.g);')
sub('(.052*r+.245*bodyCam263*radial*radial)','(.045*r+.205*bodyCam263*radial*radial)')
s=s.replace('(.72+.28*radial)','(.76+.24*radial)').replace('(.72+.28*r)','(.76+.24*r)')
import sys
if "--search" not in sys.argv:
 sub("-.00027*m.velocity","-.00012*m.velocity+.0025*m.follow*smooth((Math.abs(m.follow)-.45)/.55)")
(dst/'game.js').write_text(s)
for f in ('index.html','load.js'):(dst/f).write_text((old/f).read_text().replace('content="275"','content="276"').replace('?v=275','?v=276'))
sp.run(['node','pwa.cjs'],check=True)
