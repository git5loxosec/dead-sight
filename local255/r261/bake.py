import numpy as np
from scipy.ndimage import distance_transform_edt as dist,gaussian_filter as blur
g=np.load('plan.npz');w=g['w'];f=g['f'];Z,X=(np.mgrid[:280,:280]-140)/10
# Project a finite sun through glazing, attenuate spill through the actual floor plan.
sky=np.zeros_like(X);sun=sky.copy()
for x,z in [(x,12.57) for x in (-10.16,-5.75,.05)]+[(-11.55,z) for z in (10.33,6.12,.2)]+[(11.1,-10.9),(-2.18,-12.57),(.85,-12.57)]:
 dx=X-x;dz=Z-z
 u,v=(dx,-dz) if z>12 else (dx,dz) if z< -12 else (dz,dx if x<0 else -dx)
 sky+=np.exp(-((u/1.55)**2+(v/.88)**2))*(v>=0)
 if z>12 or x< -11:
  p=u-v*(.48 if z>12 else -.52)
  sun+=((abs(p)<1.07)&(v>.52)&(v<2.58)&(abs(p)>.045)&(abs(v-1.54)>.055))*1.
sun=blur(sun,.83)
source=np.stack([sky*1.24+.25*sun,sky*1.58+.21*sun,sky*1.97+.14*sun],-1)
ids=np.arange(w.size).reshape(w.shape);edges=np.stack([np.roll(ids,s,a) for s in [-1,1] for a in [0,1]],-1).reshape(-1,4)
openCell=(~w).ravel();weight=np.where(f.ravel(),.52,1.)*openCell
W=np.minimum(weight[:,None],weight[edges])
b=source.reshape(-1,3);x=np.zeros_like(b);diag=W.sum(1)[:,None]+.009
rng=np.random.default_rng(261)
parts=[np.array_split(rng.permutation(np.flatnonzero(openCell&((np.indices(w.shape).sum(0).ravel()%2)==k))),25) for k in range(2)]
def energy():return np.sum(.009*x*x-2*x*b)+.5*np.sum(W[:,:,None]*(x[edges]-x[:,None])**2)
e=energy()
with open('passes.csv','w') as file:
 print('step,energy,decrease',file=file)
 for i in range(5000):
  j=parts[(i//25)%2][i%25];r=b[j]+(W[j,:,None]*x[edges[j]]).sum(1)-diag[j]*x[j]
  delta=r/diag[j];gain=1.68*.32*(delta*r).sum();assert gain>0
  x[j]+=1.68*delta;e-=gain
  print(i+1,e,gain,sep=',',file=file)
assert np.isclose(e,energy(),rtol=1e-9)
print(e,gain)
light=blur(x.reshape(280,280,3),(1.6,1.6,0));light=1-np.exp(-light/18)
ao=(1-.6*np.exp(-dist(~f)/2.1))*(1-.44*np.exp(-dist(~w)/2.9))
a=np.dstack((light[:,:,0],light[:,:,2],sun,ao))
np.uint8(np.clip(a*255,0,255)).tofile('light.bin')
