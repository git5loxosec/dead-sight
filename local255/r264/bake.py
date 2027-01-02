import sys,os
sys.path.insert(0,os.getcwd())
from read import *
import bpy,numpy as np,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
data=bytearray(raw)
verts=[];faces=[];parts=[];windows=[]
for mat,n,s,ix,l,*color in blocks:
 a=np.frombuffer(data,'<i2',8*n,base+s).reshape(-1,8)
 v=a[:,:3].astype(float)/1024
 if mat==5:
  windows.extend(v.tolist());continue
 if mat in (8,12,15):
  # Continuous deformation across split normals and UV seams.
  x,y,z=v.T;u,w=(x-x.mean(),z-z.mean())
  mask=np.exp(-((y-.45)/.16)**2)
  y-=mask*(.014*np.exp(-((u/.26)**2+(w/.32)**2))+.003*np.cos(23*w+3*u))
  x+=.003*np.sin(16*z+4*y)*np.sin(6*y)
  a[:,:3]=np.rint(v*1024);v=a[:,:3]/1024
 f=np.frombuffer(data,'<u2',l//2,base+ix).reshape(-1,3).astype(int)
 faces.extend((f+len(verts)).tolist());verts.extend(v.tolist())
 if color:parts.append((mat,v,a[:,5:]/32767,np.frombuffer(data,'u1',3*n,base+color[0]).reshape(-1,3)))
mesh=bpy.data.meshes.new('Residencia 02 mobile');mesh.from_pydata(verts,[],faces);mesh.update()
tree=BVHTree.FromPolygons(verts,faces,all_triangles=True)
print(len(mesh.polygons),len(windows),flush=True)
dirs=[Vector((math.cos(i*2.4)*math.sqrt(1-h*h),h,math.sin(i*2.4)*math.sqrt(1-h*h))) for i in range(48) for h in [(i+.5)/24-1]]
win=np.unique(np.round(windows,1),axis=0)
for m,v,n,c in parts:
 center=v.mean(0);target=Vector(win[np.argmin(((win-center)**2).sum(1))]);target.y=1.65
 for p,no,col in zip(v,n,c):
  N=Vector(no).normalized();o=Vector(p)+N*.006;d=target-o
  key=max(0,N.dot(d.normalized())) if tree.ray_cast(o,d,max(.01,d.length-.15))[0] is None else 0
  occ=0
  for r in dirs:
   t=N.dot(r)
   if t<=0:continue
   hit=tree.ray_cast(o,r,.32)[3]
   if hit!=None:occ+=t*(1-hit/.32)
  tint=[1,.87,.68] if m in (8,12,15) else [1,.97,.94]
  col[:]=np.clip(col*(np.array(tint)*(1.05-.48*occ/12)+key*np.array([.23,.245,.26])),0,255)
print('vertices',sum(len(v) for _,v,_,_ in parts),flush=True)
field=np.frombuffer(data,'u1',light[1],base+light[0]).reshape(560,560,4)
seen=set()
for _,v,_,_ in parts:
 x,z=np.rint(v[:,[0,2]]*20+280).astype(int).T
 for j in range(max(0,z.min()-7),min(560,z.max()+8)):
  for i in range(max(0,x.min()-7),min(560,x.max()+8)):
   if (i,j) in seen:continue
   seen.add((i,j));o=Vector(((i-280)/20,.012,(j-280)/20));occ=0
   for r in dirs[24:]:
    t=tree.ray_cast(o,r,.85)[3]
    if t!=None:occ+=r.y*(1-t/.85)
   field[j,i,3]=round(field[j,i,3]*(1-.68*occ/12))
   field[j,i,2]=round(field[j,i,2]*(1-.93*occ/12))
P('baked.bin').write_bytes(data)
print('floor',len(seen))
