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
# Sample near-floor occlusion and broad window visibility across the whole footprint.
# Horizontal probes at 25 cm intervals include shaded regions under furniture.
grid=np.frombuffer(atlas,'u1').reshape(560,560,4)
from mathutils.kdtree import KDTree
glass={tuple(round(c,2) for c in v[i]) for t,m in zip(faces,materials) if m==5 for i in t}
kd=KDTree(len(glass))
for j,w in enumerate(sorted(glass)):kd.insert(w,j)
kd.balance()
pts=[];rays=[]
for i in range(1000):
 u=(i*.754877666+.5)%1;r=math.sqrt(u);a=i*2.39996323
 rays.append(Vector((r*math.cos(a),math.sqrt(1-u),r*math.sin(a))))
for z in range(20,541,5):
 for x in range(40,521,5):
  if walk[max(0,z//2-8):z//2+9,max(0,x//2-8):x//2+9].any():pts.append((z,x))
sums=np.zeros((1000,2));result=[]
for k,(z,x) in enumerate(pts):
 p=Vector((x/20-14,.035,z/20-14));w,_,dist=kd.find(p);w.y=1.48
 target=w-p;d=target.length;direction=target.normalized()
 # 1000 progressive passes. Each pass updates a rotating subset of probes.
 total=lit=0
 for i in range(k%5,1000,5):
  r=rays[i]
  if i%2:
   hit,_,ix,t=tree.ray_cast(p,r,1.45)
   val=0 if t is None else (1-t/1.45)**2
   total+=val;sums[i,0]+=val
  else:
   vec=target+Vector((r.x*.54,(r.y-.64)*1.3,r.z*.54))
   hit,_,ix,t=tree.ray_cast(p,vec,vec.length+.65)
   val=(1 if t is None or materials[ix]==5 else 0)*max(.04,vec.normalized().y)/(1+.055*d*d)
   lit+=val;sums[i,1]+=val
 result.append((z,x,total/100,lit/100))
 if k%1000==0:print(k,len(pts),flush=True)
np.savetxt('convergence.csv',np.c_[np.arange(1,1001),sums],delimiter=',',header='pass,occlusion,window')
np.save('probes.npy',np.array(result))
