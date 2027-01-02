from pathlib import Path
import numpy as np, subprocess as sp, csv,json,re,base64
from scipy.ndimage import gaussian_filter,map_coordinates
old=Path('../r257')
s=(old/'dist/game.js').read_text()
rows=[]
def write(k,v):
 Path(k+'.bin').write_bytes(np.rint(np.clip(v,0,1)*255).astype('u1').tobytes())
def solve(name,f,mask,lam,initial,periodic=False):
 # Screened Poisson: sum of data residuals + weighted differences along visible edges.
 # A sweep ranks independent checkerboard blocks by energy reduction.
 shape=mask.shape; ix=np.arange(mask.size).reshape(shape)
 valid=mask.ravel()
 ids=np.flatnonzero(valid)
 coords=np.indices(shape)
 parity=coords.sum(0).ravel()%2
 adj=[]
 for axis in range(len(shape)):
  for offset in [-1,1]:
   j=np.roll(ix,offset,axis).ravel()
   ok=valid[j]&valid
   if not periodic:ok&=(coords[axis].ravel()!=(0 if offset==1 else shape[axis]-1))
   adj.append(np.where(ok,j,mask.size))
 adj=np.stack(adj,1)
 channels=f.shape[-1]
 u=np.vstack([initial.reshape(-1,channels)*valid[:,None],np.zeros((1,channels))])
 data=f.reshape(-1,channels)
 diag=1+lam*np.sum(adj!=mask.size,axis=1,keepdims=True)
 def energy():
  score=np.sum((u[ids]-data[ids])**2)
  for j in adj.T[::2]:
   a=ids[j[ids]!=mask.size];score+=lam*np.sum((u[a]-u[j[a]])**2)
  return score
 score=energy();start=score;it=0
 # 25 sweeps of 100 vector block minimizations. No adjacent cells within a block.
 for sweep in range(25):
  for side in (0,1):
   idx=ids[parity[ids]==side]
   dest=(data[idx]+lam*u[adj[idx]].sum(1))/diag[idx]
   step=dest-u[idx]
   gains=(diag[idx]*step**2).sum(1)
   order=np.argsort(-gains)
   for k in range(50):
    batch=order[k::50]
    oldScore=score;score-=gains[batch].sum()
    assert score<oldScore and np.isfinite(score)
    u[idx[batch]]=dest[batch]
    it+=1;rows.append([name,it,len(batch),oldScore,score])
 assert np.isclose(energy(),score,rtol=1e-8)
 print(name,start,score,it,flush=True)
 return u[:-1].reshape(f.shape)
# Volumetric transport in open space only. Bake chromaticity at half resolution.
v=np.frombuffer(base64.b64decode(s.split("const voxels=decode('")[1].split("'")[0]),'u1').reshape(48,64,96,4)/255
v=v.reshape(24,2,32,2,48,2,4).mean((1,3,5))
y,z,x=np.mgrid[:24,:32,:48]
x=(x+.5)*14/48-7;z=(z+.5)/3.2+4;y=(y+.5)*6.6/24
air=np.ones(x.shape,bool)
for a,b,c,d,e,f,_ in json.JSONDecoder().raw_decode(s.split('cellBoxes=')[1])[0]:
 air[(x>=a)&(x<=d)&(z>=c)&(z<=f)&(y>=b)&(y<=e)]=False
air[(y>3.08)&(y<3.37)&(abs(x)<6.2)&(z>5)&(z<13)]=False
lamp=v[...,3]/(1+(x-1)**2+(y-2.7)**2+(z-8)**2)+.58/(1+x*x+(y-5.5)**2+(z-8)**2)
day=v[...,1]*.91
rgb=day[...,None]*[.66,.82,1.]+lamp[...,None]*[1.,.58,.27]
rgb*=1-np.exp(-(y%3.2)[...,None]*2)*np.array([0,.12,.23])
radiance=solve('room',rgb,air,4.,rgb)
write('room',np.concatenate([np.sqrt(radiance),air[...,None]],-1))
# Sky visibility from the analytic horizon of the courtyard geometry.
z,x=np.mgrid[:256,:256];x=(x+.5)/8-16;z=(z+.5)/8-16
boxes=[(0,0,2.3,1.12,1.68)]
for sign in [-1,1]:
 boxes.extend([(11*sign,0,.4,28,3.2),(0,14*sign,22,.38,3.3),(3.75*sign,1.9*sign,2.4,.6,2.1),(8.7*sign,4.7*sign,1.75,1.55,1.62),(0,9*sign,13.5,8.7,6.15)])
sky=np.zeros_like(x)
for t in (np.arange(48)+.5)*np.pi/24:
 l=np.ones_like(x)
 for cx,cz,w,d,h in boxes:
  dx,dz=np.cos(t),np.sin(t)
  midx,midz=(cx-x)/dx,(cz-z)/dz
  near=np.maximum(0,np.maximum(midx-abs(w*.5/dx),midz-abs(d*.5/dz)))
  far=np.minimum(midx+abs(w*.5/dx),midz+abs(d*.5/dz))
  l=np.minimum(l,np.where(far>near,near**2/(near**2+h*h),1))
 sky+=l/48
mask=np.ones_like(x,bool)
ao=solve('sky',sky[...,None],mask,2.8,np.ones_like(sky[...,None]))[...,0]
def read(fn,n,mode):
 b=sp.check_output(['convert',str(fn),'-resize',f'{n}x{n}!','-depth','8',mode+':-'])
 return np.frombuffer(b,'u1').reshape(n,n,-1)/255
tile=read(old/'arm.webp',512,'rgb')[...,2]
elev=map_coordinates(tile,[(-z/3%1)*512,(x/3%1)*512],mode='grid-wrap',order=1)
base=np.fromfile(old/'terrain.bin','<f4').reshape(41,49)[::4,::4]
height=map_coordinates(base,[(z/28+.5)*10,(x/22+.5)*12],order=1,mode='nearest')
height+=.042*(elev-.52)
water=np.clip(.36-47*height-.22*ao,0,1)
wet=solve('capillary',water[...,None],mask,3.2,water[...,None])[...,0]
# Retain analytic close contacts alongside the long-range horizon field.
edge=np.ones_like(x)
for cx,cz,w,d,h in boxes:
 r=np.hypot(np.maximum(abs(x-cx)-w*.5,0),np.maximum(abs(z-cz)-d*.5,0))
 edge*=1-.48*np.exp(-r*5.6)-.12*np.exp(-r*1.4)
write('yard',np.stack([edge,ao,wet,np.ones_like(x)],-1))
# Reconstruct periodic height gradients from three photographed tangent normals.
grad=[]
for k in ['denim_fabric_03_nor_gl','brown_leather_nor_gl','Metal032_1K-JPG_NormalGL']:
 n=read(old/'source'/(k+'.jpg'),256,'rgb')*2-1
 grad.append(-n[:,:,:2]/np.clip(n[:,:,2:],.35,1))
g=np.stack(grad,2);gx=g[...,0];gy=-g[...,1]
div=np.roll(gx,1,axis=1)-gx+np.roll(gy,1,axis=0)-gy
keys=['cloth','hide','steel']
orig=np.stack([np.fromfile(old/(k+'.bin'),'u1').reshape(256,256)/255 for k in keys],-1)
detail=solve('surface',orig+3.5*div,mask,3.5,orig,True)
for i,k in enumerate(keys):
 v=detail[...,i];v=(v-v.mean())/max(v.std(),.001)
 write(k,.60*orig[...,i]+.40*(.49+.17*v))
assert len(rows)==10000
with open('iterations.csv','w') as fp:
 w=csv.writer(fp);w.writerow(['field','iteration','cells','before','after']);w.writerows(rows)
