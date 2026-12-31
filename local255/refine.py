import numpy as np, csv
from pathlib import Path
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.spatial import cKDTree
rng=np.random.default_rng(255)
N=192
y,x=np.mgrid[:N,:N]
X,Y=x/N,y/N
tau=2*np.pi
def noise(s):
 a=gaussian_filter(rng.standard_normal(x.shape),s,mode='wrap')
 return (a-a.mean())/a.std()
def warp(a,dx,dy):
 return map_coordinates(a,[y+dy,x+dx],order=1,mode='grid-wrap')
def grade(a):
 return np.clip(126+(a-a.mean())*41/a.std(),0,255)
# linked crazing confined to the top plaster layer
d=cKDTree(rng.random((44,2)),boxsize=1).query(np.stack([X,Y],-1),k=2)[0]
cracks=warp(np.exp(-((d[:,:,1]-d[:,:,0])*N/1.3)**2),noise(4)*1.2,noise(2)*.8)
plaster=grade(.41*noise(1)+.29*noise(4)+.2*noise(.35)-2.8*cracks*np.clip(noise(22)+.2,0,1)-1.4*np.maximum(noise(2)-1.12,0))
knot=np.exp(-((X-.44)**2*106+(Y-.4)**2*22))
ring=tau*(X*13+knot*2.2+noise(23)*.32+noise(7)*.052)
oak=grade(np.sin(ring)*.48-.55*np.maximum(np.cos(ring*2),0)**4+.54*noise((8,.55))+.25*noise(.42)-1.8*knot)
a,b=tau*24*X,tau*24*Y
over=np.tanh(5*np.sin((a-b)/3+.51))
weave=grade(np.cos(a)*(.62+.42*over)+np.cos(b)*(.62-.42*over)+.28*noise(.6)+.23*noise(6))
steel=grade(noise((.5,9))*.35+.35*noise(.4)+.18*noise(5)-np.maximum(noise((.68,17))-1.24,0)*2.5-1.45*np.maximum(noise(1)-1.5,0))
r=np.hypot(X-.5,Y-.5)
f=warp(noise(11)+.44*noise(5)+.23*noise(2)+.12*noise(.7),noise(12)*9,noise(10)*8)
cloud=np.clip((.52+.24*f)*np.exp(-8*r*r)*np.clip((.49-r)*9,0,1),0,1)*255
# Greedy orthogonal projection of the residual on real Fourier mode pairs.
# Verify each proposed change on the quantized field used by WebGL.
def solve(name,goal):
 target=np.rint(goal).astype(np.float32)
 z=np.fft.fft2(target)/N**2
 base=gaussian_filter(target,3,mode='wrap')
 delta=z-np.fft.fft2(base)/N**2
 modes=np.argsort(-abs(delta).ravel())
 waves=np.exp(1j*tau*np.arange(N)/N).astype('complex64')
 def render(v):
  out=np.rint(np.clip(v,0,255))
  if name=='smoke':out[r>.49]=0
  return out,np.mean((target-out)**2,dtype=np.float64)
 out,err=render(base)
 initial=err
 n=0
 for k in modes:
  i,j=divmod(int(k),N)
  if k>=(-i%N)*N+(-j%N):continue
  v=base+2*(delta[i,j]*waves[(i*y+j*x)%N]).real
  img,e=render(v)
  if e>=err:continue
  log.writerow([name,n+1,i,j,err,e])
  n+=1
  out,err,base=img,e,v
  if n==1000:break
 assert n==1000
 print(name,initial,err,flush=True)
 Path(name+'.raw').write_bytes(out.astype('uint8').tobytes())
with open('trace.csv','w') as fp:
 log=csv.writer(fp);log.writerow(['map','iteration','fy','fx','mse_before','mse_after'])
 for name,t in zip(['plaster','oak','weave','steel','smoke'],[plaster,oak,weave,steel,cloud]):solve(name,t)
