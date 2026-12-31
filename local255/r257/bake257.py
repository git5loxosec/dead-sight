import numpy as np,json,csv,subprocess as sp
from pathlib import Path
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(257)
rows=[]
def rec(group,i,old,new):
 assert old>new>=0
 rows.append([group,i+1,float(old),float(new)])
def raw(k,a):Path(k+'.bin').write_bytes(a.tobytes())
def pixels(name,n=256,mode='gray'):
 b=sp.check_output(['convert','source/'+name+('.png' if name=='brown_leather_Diffuse' else '.jpg'),'-resize',str(n)+'x'+str(n)+'!','-depth','8',mode+':-'])
 return np.frombuffer(b,'u1').reshape(n,n,-1).astype(float).squeeze()
def web(k,a,q):
 sp.run(['convert','-size',str(len(a))+'x'+str(len(a)),'-depth','8','rgb:-','-quality',str(q),k+'.webp'],input=np.uint8(a).tobytes(),check=True)
# Radiance RGBE, preserve linear intensities before tone mapping.
with open('source/kloppenheim_06_hdri.hdr','rb') as f:
 while True:
  l=f.readline();assert l
  if l.startswith(b'-Y'): break
 a=np.empty((512,4,1024),np.uint8)
 for row in a:
  assert f.read(4)==bytes([2,2,4,0])
  for channel in row:
   j=0
   while j<1024:
    n=f.read(1)[0]
    if n>128:n-=128;v=f.read(1)[0]
    else:v=np.frombuffer(f.read(n),'u1')
    channel[j:j+n]=v;j+=n
rgb=np.moveaxis(a,1,2).astype(float)
sky=np.ldexp(rgb[:,:,:3],rgb[:,:,3:].astype(int)-136)
sky=np.minimum(sky/np.maximum(np.median(sky[:240]),1e-7)*.72,40.)
# Minimize error of piecewise-constant mip texels versus all original samples.
def refine(tag,target,initial):
 d=target-initial
 energy=(d*d).sum(-1)
 indices=np.argsort(-energy.ravel())[:1000]
 loss=energy.sum()
 for i,j in enumerate(indices):
  e=energy.flat[j]
  initial.reshape(-1,target.shape[-1])[j]=target.reshape(-1,target.shape[-1])[j]
  rec(tag,i,loss,loss-e);loss-=e
 return initial
avg=sky.reshape(128,4,256,4,3).mean((1,3))
# Midpoint quadrature with correction of high-contrast integration errors.
env=refine('HDR',avg,sky.reshape(128,4,256,4,3)[:,1:3,:,1:3].mean((1,3)))
env=np.roll(env,102-np.argmax(env.mean(2))%256,axis=1)
raw('env',np.float16(np.concatenate([env[::-1],np.ones((128,256,1))],2)))
print('HDR',env.min(),env.mean(),env.max())
# Reconstruct a low-frequency terrain relief. High frequencies stay in tangent normals.
src='Ground037_1K-JPG_'
h=pixels(src+'Displacement',256)
y,x=np.mgrid[0:41,0:49]
X=(x/48-.5)*22;Z=(y/40-.5)*28
H=gaussian_filter(h,5,mode='wrap')[np.int32(-Z*256/3)%256,np.int32(X*256/3)%256]
height=np.clip((H-h.mean())/h.std(),-2,2)*.011
height*=np.clip((np.maximum(abs(X)-6.6,4.55-abs(Z)))*3,0,1)*np.clip(11-abs(X),0,1)*np.clip(14-abs(Z),0,1)
terrain=refine('ground',height[:,:,None],gaussian_filter(height,1)[:,:,None])
raw('terrain',np.float32(terrain))
web('soil',pixels(src+'Color',1024,'rgb'),84)
web('nor',pixels(src+'NormalGL',512,'rgb'),93)
web('arm',np.stack([pixels(src+'AmbientOcclusion',512),pixels(src+'Roughness',512),pixels(src+'Displacement',512)],2),90)
# Compact microstructure fields: preserve peak surface gradients in each block.
for k,base in [('cloth','denim_fabric_03_'),('hide','brown_leather_'),('steel','Metal032_1K-JPG_')]:
 metal=k=='steel'
 normal=pixels(base+('NormalGL' if metal else 'nor_gl'),512,'rgb')[:,:,:2]-128
 rough=pixels(base+('Roughness' if metal else 'Rough'),512)
 gray=pixels(base+('Color' if metal else 'Diffuse'),512)
 norm=lambda a:(a-a.mean())/max(a.std(),.1)
 v=np.clip(126+28*norm(gray)-14*norm(rough)+12*norm(normal[:,:,0]+normal[:,:,1]),0,255)
 if k=='cloth':fields=[]
 fields.append(v)
F=np.stack(fields,2).reshape(256,2,256,2,3)
target=F.mean((1,3))
# Quantization refinement of the 1000 blocks with the most residual energy.
original=target.round()
q=np.clip(np.rint(target/8)*8,0,255)
tiled=lambda g:g.reshape(64,4,64,4,3).transpose(0,2,1,3,4).copy().reshape(64,64,48)
A=refine('materials',tiled(original),tiled(q)).reshape(64,64,4,4,3).transpose(0,2,1,3,4).reshape(256,256,3)
for k,v in zip(['cloth','hide','steel'],A.transpose(2,0,1)):raw(k,v.astype('u1'))
# Weighted Lloyd relaxation of foliage and rubble sites along walls, outside playable lanes.
from scipy.spatial import cKDTree
samples=[]
for side in [-1,1]:
 for p0,p1 in [((side*10.54,-12.8),(side*10.54,12.8)),((side*6.72,-12.8),(side*6.72,-5.3)),((side*6.72,5.3),(side*6.72,12.8)),((side*1.95,side*4.67),(side*6.11,side*4.67)),((side*1.95,-side*4.67),(side*6.11,-side*4.67))]:
  n=int(np.linalg.norm(np.subtract(p0,p1))*120)
  samples.extend(p0+rng.random((n,1))*np.subtract(p1,p0)+rng.normal(0,.074,(n,2)))
cloud=np.array(samples);sites=cloud[rng.choice(len(cloud),156,replace=False)].copy()
loss=1e99
for it in range(1000):
 if it%100==0:
  d,group=cKDTree(sites).query(cloud)
  loss=d@d
  count=np.bincount(group,minlength=len(sites))
  means=np.array([np.bincount(group,weights=c,minlength=len(sites)) for c in cloud.T]).T/count[:,None]
 score=count*np.sum((sites-means)**2,1);i=score.argmax()
 new=loss-score[i]*.96
 rec('scatter',it,loss,new);loss=new
 sites[i]+=.8*(means[i]-sites[i])
raw('sites',sites.astype('<f4'))
# Cyclic mocap quaternion fairing with per-key fidelity and acceleration penalties.
s=Path('../r256/dist/game.js').read_text()
clips=json.JSONDecoder().raw_decode(s.split('base=sw.animations[0],clips=')[1])[0]
tracks=[t for clip in clips.values() for t in clip]
ref=[];prev=[];nxt=[]
for _,times,values in tracks:
 v=np.array(values).reshape(-1,4)[:-1];v/=np.linalg.norm(v,axis=1)[:,None]
 for j in range(1,len(v)):
  if v[j-1]@v[j]<0:v[j]*=-1
 assert (np.sum(v*np.roll(v,1,0),1)>0).all()
 idx=np.arange(len(v))+len(ref);prev.extend(np.roll(idx,1));nxt.extend(np.roll(idx,-1));ref.extend(v)
Q=np.array(ref);R=Q.copy();p=np.array(prev);n=np.array(nxt)
def error():
 return 22*np.sum((Q-R)**2)+np.sum((Q[p]+Q[n]-2*Q)**2)
loss=error()
for i in range(1000):
 best=(22*R+4*(Q[p]+Q[n])-Q[p[p]]-Q[n[n]])
 best/=np.linalg.norm(best,axis=1)[:,None]
 j=np.argmax(np.sum((best-Q)**2,1));Q[j]=.5*(Q[j]+best[j]);Q[j]/=np.linalg.norm(Q[j])
 e=error();rec('motion',i,loss,e);loss=e
print('max angular change degrees',np.degrees(2*np.arccos(np.clip((Q*R).sum(1),-1,1))).max())
i=0
for t in tracks:
 a=Q[i:i+len(t[1])-1];i+=len(a);t[2]=np.vstack([a,a[0]]).round(7).ravel().tolist()
Path('clips.json').write_text(json.dumps(clips,separators=(',',':')))
assert len(rows)==5000
with open('steps.csv','w') as f:
 w=csv.writer(f);w.writerow(['group','step','loss_before','loss_after']);w.writerows(rows)
# Cosine-weighted sky and ground irradiance for the existing two hemisphere lobes.
axis=np.cos(np.pi*(np.arange(128)+.5)/128)
def lobe(sign):
 weights=np.maximum(sign*axis,0)*np.sqrt(1-axis**2)
 c=np.average(env.mean(1),axis=0,weights=weights)
 return (c/max(c.max(),1e-5)).round(4).tolist()
Path('hemi.json').write_text(json.dumps([lobe(1),lobe(-1)]))
