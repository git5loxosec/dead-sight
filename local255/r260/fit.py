import csv,base64
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.interpolate import CubicSpline
prev=Path('../r258')
source=(prev/'dist/game.js').read_text()
def field(k,n):
 return np.frombuffer(base64.b64decode(source.split(k)[1].split("'")[0]),'u1').reshape(n)/255.
def save(k,a):
 Path(k+'.bin').write_bytes(np.uint8(np.clip(np.rint(a*255),0,255)).tobytes())
rng=np.random.default_rng(260)
class Fit:
 # Smooth while preserving the target. Update non-neighbouring samples in parallel.
 def __init__(self,name,target,start,weight,torus=False):
  self.name=name
  self.shape=target.shape
  shape=target.shape[:-1]
  self.f=target.reshape(-1,target.shape[-1])
  self.v=start.copy().reshape(self.f.shape)
  if len(shape)==1:self.v=.85*self.f+.15*self.v
  self.l=weight
  ix=np.arange(len(self.v)).reshape(shape)
  parity=np.indices(shape).sum(0).ravel()%2
  self.blocks=[np.array_split(rng.permutation(np.flatnonzero(parity==i)),250) for i in [0,1]]
  a=[]
  for ax in range(len(shape)):
   for sign in [1,-1]:
    j=np.roll(ix,sign,ax)
    if not torus:
     q=np.swapaxes(j,0,ax)
     q[0 if sign>0 else -1]=np.swapaxes(ix,0,ax)[0 if sign>0 else -1]
    a.append(j.ravel())
  self.adj=np.stack(a,1)
  self.diag=1+weight*(self.adj!=ix.ravel()[:,None]).sum(1)[:,None]
  self.loss=self.energy()
  self.start=self.loss
 def energy(self):
  return np.sum((self.v-self.f)**2)+self.l*sum(np.sum((self.v-self.v[j])**2) for j in self.adj.T[::2])
 def step(self,i):
  j=self.blocks[i//250%2][i%250];a=self.adj[j]
  v=self.v[j]
  dv=(self.f[j]-v+self.l*(self.v[a]-v[:,None]).sum(1))/self.diag[j]
  relax=.6 if len(self.shape)>2 else 1.0
  gain=relax*(2-relax)*np.sum(self.diag[j]*dv**2)
  assert self.loss>self.loss-gain>=0,(self.name,i,gain,self.loss)
  self.v[j]+=relax*dv
  self.loss-=gain
  return self.loss
 def finish(self):
  assert np.isclose(self.energy(),self.loss,rtol=1e-7)
  print(self.name,self.start,self.loss)
  return self.v.reshape(self.shape)
N=2048
t=np.arange(N)/N
def cyclic(a):return CubicSpline(np.linspace(0,1,len(a)),a,bc_type='periodic')(t)
# One full gait contains two heel contacts; the centre of mass dips just after contact.
up=cyclic([-.62,-.98,-.32,.34,.67,.86,.64,.08,-.62,-1,-.25,.29,.65,.92,.55,.09,-.62])
side=.72*np.sin(2*np.pi*(t-.03))+.28*cyclic([-.15,.64,1,.68,.15,-.64,-1,-.68,-.15])
# Neck stabilization filters heel impact separately from shoulder mass.
from scipy.ndimage import gaussian_filter1d
shoulder=np.roll(gaussian_filter1d(side,55,mode='wrap'),85)
body=Fit('animation',np.stack([shoulder,np.roll(up,164)-.42*up,cyclic([0,.32,.87,1,.91,.37,0,-.32,-.87,-1,-.91,-.37,0])],1),np.zeros((N,3)),6,True)
up=gaussian_filter1d(up,40,mode='wrap')
side=.82*side+.18*shoulder
gait=Fit('camera',np.stack([up,side,np.roll(up,115)-.33*up,np.roll(side,122)],1),np.zeros((N,4)),5,True)
x=np.linspace(0,1,N)
env=lambda a,b:(1-np.exp(-x*a))*np.exp(-x*b)
# heel, toe, gravel, flash, powder and a denser core
snd=Fit('sound',np.stack([env(136,12)+.16*env(45,5),env(70,16)+.39*np.exp(-((x-.43)/.1)**2),env(170,8)*(.75+.25*np.cos(62*x))],1),np.zeros((N,3)),3)
fx=Fit('effects',np.stack([np.exp(-7*x),env(59,4.1),env(22,3.1)],1),np.zeros((N,3)),4)
tone=Fit('film',np.stack([np.interp(x,[0,.055,.16,.38,.62,.83,1],v) for v in [[.011,.045,.141,.399,.662,.855,.979],[.016,.049,.15,.389,.642,.834,.976],[.018,.057,.158,.377,.599,.787,.956]]],1),np.tile(x[:,None],(1,3)),8)
# Joint reconstruction of surface detail, with edge-limited local contrast.
materials=np.stack([field(k+"microField('",(256,256)) for k in ['grain255.steel=','grain255.weave=','hide:']],-1)
detail=materials-gaussian_filter(materials,(2,2,0),mode='wrap')
# Band-pass relief with bounded enhancement at hard edges.
mid=gaussian_filter(materials,(.78,.78,0),mode='wrap')-gaussian_filter(materials,(4,4,0),mode='wrap')
detail=detail*.72+mid*np.array([.46,.32,.54])
tex=Fit('textures',materials+.105*np.tanh(6*detail),materials,.13,True)
yard=field("const aoTex=new T.DataTexture(decode('",(256,256,4))
z,u=np.mgrid[:256,:256]/8-16+.0625
contact=np.ones_like(u)
# Tight shadow feet around fixtures; fade with distance along the projected sun.
for sign in [-1,1]:
 for cx,cz,w,d,h in [(3.75*sign,1.9*sign,2.4,.60,2.1),(8.7*sign,4.7*sign,1.75,1.55,1.62),(0,0,2.3,1.12,1.68)]:
  if sign==-1 and cx==0:continue
  for f in np.linspace(0,.35,6):
   r=np.hypot(np.maximum(abs(u-cx-.769*f)-w/2,0),np.maximum(abs(z-cz-.5*f)-d/2,0))
   contact=np.minimum(contact,1-.56*np.exp(-r/(.068+.39*f)-f*3))
shade=Fit('shadows',np.stack([yard[...,0]*contact,1-(1-yard[...,1])**.94],2),yard[...,:2],.12)
room=field("const indirectMap=new T.Data3DTexture(decode('",(24,32,48,4))
y,z,u=np.mgrid[:24,:32,:48];y=(y+.5)*6.6/24;z=(z+.5)/3.2+4;u=(u+.5)*14/48-7
flux=room[...,:3]**2
floorReturn=np.exp(-1.9*(y%3.2))[...,None]*np.array([.19,.065,.017])
ceiling=np.exp(-((z-8)**2+(u-1)**2+(y-2.68)**2)*.65)[...,None]*[.09,.044,.012]
# Limit indirect spill at occlusion boundaries.
occ=room[...,3:]
blur=lambda a:gaussian_filter(a,(.55,.72,.72,0))
bounce=blur(flux*occ)/np.maximum(blur(occ),.001)
flux0=flux
flux=flux+.19*(bounce-flux)*occ
light=Fit('light',flux*(1+floorReturn)+ceiling*room[...,3:],flux0,.065)
cloud=field("grain255.smoke=microField('",(192,192))
y,x=np.mgrid[:192,:192]
w=gaussian_filter(rng.normal(size=x.shape),4)
eddy=map_coordinates(cloud,[y+8*np.sin(x*.087)+34*w+3*np.sin(y*.19+x*.08),x+5*np.cos(y*.12)-26*w],order=1,mode='constant')
dust=Fit('particles',(eddy*(1+1.35*w))[...,None],cloud[...,None],.17)
fields=[gait,snd,fx,tone,tex,shade,light,dust,body]
with open('passes.csv','w') as fp:
 out=csv.writer(fp);out.writerow(['iteration']+[a.name for a in fields])
 out.writerow([0]+[a.start for a in fields])
 for i in range(5000):out.writerow([i+1]+[a.step(i) for a in fields])
g,a,e,c,m,sh,b,d,anim=[a.finish() for a in fields]
np.hstack([g,a,e,anim]).astype('<f4').tofile('curves.bin')
save('tone',np.column_stack([c.reshape(256,8,3).mean(1),np.ones(256)]))
for k,v in zip(['steel','weave','hide'],m.transpose(2,0,1)):save(k,v)
yard[...,:2]=sh;save('yard',yard)
room[...,:3]=np.sqrt(b)*room[...,3:];save('room',room)
save('smoke',d)
