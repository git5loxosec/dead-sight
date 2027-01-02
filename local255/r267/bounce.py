import sys,os
sys.path.insert(0,os.getcwd())
from read import *
from mathutils.bvhtree import BVHTree
from mathutils import Vector
import math,numpy as np,base64
v=[];faces=[];materials=[]
for m,n,a,i,l,*_ in blocks:
 t=np.frombuffer(raw,'<u2',l//2,base+i).reshape(-1,3).astype(int)
 faces.extend((t+len(v)).tolist());materials.extend([m]*len(t))
 v.extend((np.frombuffer(raw,'<i2',n*8,base+a).reshape(-1,8)[:,:3]/1024).tolist())
tree=BVHTree.FromPolygons(v,faces,all_triangles=True)
walk=np.unpackbits(np.frombuffer(base64.b64decode((old/'game.js').read_text().split("decode('")[1].split("'")[0]),'u1')).reshape(280,280)
atlas=raw[base+light[0]:base+light[0]+light[1]]
rays=[]
for j in range(1000):
 h=2*((j*.754877666+.5)%1)-1;r=math.sqrt(1-h*h)
 rays.append(Vector((r*math.sin(j*2.399963),h,r*math.cos(j*2.399963))))
pts=np.argwhere(walk[::4,::4]);values=np.zeros((len(pts),1000,2),np.float32)
for k,(z,x) in enumerate(pts):
 p=Vector((x*.4-14,1.15,z*.4-14))
 for j,d in enumerate(rays):
  hit,normal,ix,t=tree.ray_cast(p,d,17)
  if hit is None:continue
  m=materials[ix]
  if m==5:values[k,j]=[.62,.91];continue
  u=int(hit.x*20+280);w=int(hit.z*20+280)
  if 0<=u<560 and 0<=w<560:
   idx=(w*560+u)*4;rr,gg,sun,ao=atlas[idx:idx+4]
   # Approximate diffuse reflection using direct irradiance at the hit.
   albedo=.57 if m in (2,3,7) else .32 if m==1 else .22
   strength=albedo*(.3+.7*min(1,t/.75))/255
   values[k,j]=[(rr+sun*.68)*strength,(gg+sun*.29)*strength*(.72 if m==1 else .94)]
 if k%400==0:print(k,len(pts),flush=True)
mean=values.cumsum(axis=1)/np.arange(1,1001)[None,:,None]
np.savetxt('convergence.csv',np.c_[np.arange(1,1001),mean.mean((0,2)),np.abs(mean[:,:]-mean[:,-1:]).mean((0,2))],delimiter=',',header='samples,energy,mean_distance_to_final')
np.savez('bounce.npz',samples=mean[:,-1],pts=pts)
