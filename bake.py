import numpy as np,base64,re,json
from pathlib import Path
from scipy.ndimage import gaussian_filter,convolve
s=Path('DEAD-SIGHT-0.5.html').read_text()
raw=re.findall('[a-zA-Z0-9+/]{1000,}={0,2}',s)
def pack(name,x):
 Path(name+'.bin').write_bytes(x.tobytes())
logs=[]
def log(name,i,x):logs.append([name,i+1,float(x.mean()),float(x.std())])
# Pinned contacts for two reload timelines
u=np.linspace(0,1,241)
def track(scale):
 t=u/scale
 return np.array([np.interp(u,[0,.06,.19,.4,.56,.78,.95,1],[0,.11,1,.98,.81,.99,.14,0]),np.interp(t,[0,.04,.22,.76,.97,1],[0,0,1,1,0,0]),np.interp(t,[0,.25,.46,.53,.72,1],[0,0,1,1,0,0]),np.interp(t,[0,.36,.51,.63,1],[0,0,1,0,0]),np.interp(u,[0,.78,.86,.9,.99,1],[0,0,1,.94,0,0]) if scale<1 else u*0]).T
q=np.stack([track(1),track(.83)])
ref=q.copy();pin=np.zeros_like(q,bool)
pin[:, :,1]=(q[:,:,1]==1)
pin[:,:,2:]=q[:,:,2:]==0
pin[:,:3]=pin[:,-3:]=True
for i in range(200):
 a=np.diff(q,n=2,axis=1);g=.0006*(q-ref)
 g[:,:-2]+=a;g[:,1:-1]-=2*a;g[:,2:]+=a
 q=np.clip(q-.11*g,0,1);q[pin]=ref[pin];q[:,:3]=q[:,-3:]=0
 log('reload',i,q)
assert np.all(q[:,:,1][q[:,:,2]>0]==1)
pack('reload',q.astype('<f4'))
# Project two sleeves onto a tapered arm with longitudinal compression
t,a=np.meshgrid(np.linspace(0,1,65),np.arange(40)*np.pi/20,indexing='ij')
P=[]
for side in [-1,1]:
 r=.052+.022*t+.004*np.sin(42*t+side*2*np.cos(3*a+t*5))+.003*np.sin(67*t+a*2)+.003*np.cos(a*5+side*t*8)
 P.append(np.stack([r*np.sin(a)*.93,t*.40425,r*np.cos(a)*1.08],-1))
P=np.array(P);rest=P.copy()
for i in range(200):
 f=.015*(rest-P)
 for axis,L in [(1,.0071),(2,(.054+.023*t)*np.pi/20)]:
  d=np.roll(P,-1,axis)-P
  corr=d*(1-L/np.maximum(1e-6,np.linalg.norm(d,axis=-1)))[...,None]*.27
  if axis==1:corr[:,-1]=0
  f+=corr-np.roll(corr,1,axis)
 P[:,1:-1]+=f[:,1:-1]
 radius=np.hypot(P[:,:, :,0]/.93,P[:,:,:,2]/1.08)
 k=np.maximum(1,(.047+.021*t)/radius)
 P[:,:,:,0]*=k;P[:,:,:,2]*=k
 log('cloth',i,P)
P[:,:,:,1]=P[:,:,:,1]/.49-.4125
pack('cloth',np.concatenate([P[:,:,::-1][:,:,::-1],P[:,:,:1]],axis=2)[:,::-1].astype('<f4'))
# Irregular masonry relief. Erode exposed edges according to local slope.
rng=np.random.default_rng(712)
y,x=np.mgrid[-.5:.5:115j,-.68:.68:157j]
noise=gaussian_filter(rng.normal(size=x.shape),2)
mask=np.minimum(np.hypot((x-.15)/.29,(y-.56*x)/.30),np.hypot((x+.16)/.411,(y+.14)/.122))+noise*1.16
row=np.floor(y/.09);sx=(x+row*.14)/.28
brick=np.minimum((.5-abs(sx%1-.5))*.28,(.5-abs((y/.09)%1-.5))*.09)>.0049
z=(.004+.013*brick+.006*noise)*np.clip((1-mask)*8,0,1)-.003
base=z.copy()
for i in range(200):
 flow=gaussian_filter(z,.71)-z
 z+=.029*flow+.018*(base-z)-.000009*np.maximum(noise,0)
 log('masonry',i,z)
pack('brick',np.stack([z,brick*(1+noise)],axis=-1).astype('<f4'))
# Indirect irradiance propagated through free voxels, walls block transport.
src=np.frombuffer(base64.b64decode(raw[16]),dtype='u1').reshape(48,64,96,4).astype('f')/255
Y,Z,X=np.mgrid[:48,:64,:96];X=(X+.5)*14/96-7;Z=(Z+.5)/6.4+4;Y=(Y+.5)*6.6/48
free=np.ones(X.shape,bool)
for a,b,c,d,e,f,h in json.loads(re.search('const cellBoxes=(.*)',s)[1]):
 free[(X>=a)&(X<=d)&(Y>=b)&(Y<=e)&(Z>=c)&(Z<=f)]=False
energy=(src[:,:,:,1]*.9+src[:,:,:,3]/(1+(X-1)**2+(Y-2.7)**2+(Z-8)**2)+.55/(1+X*X+(Y-5.5)**2+(Z-8)**2))*free
field=energy.copy()
for i in range(200):
 q=np.zeros_like(field)
 for ax in range(3):
  a=np.swapaxes(field,0,ax);b=np.swapaxes(q,0,ax);b[1:]+=a[:-1];b[:-1]+=a[1:]
 field=free*(q*.973/6+.027*energy)
 log('bounce',i,field)
pack('bounce',np.uint8(np.sqrt(field.clip(0,1))*255))
# Vertex wear on actual steel parts, sharing pressure across welded UV seams.
from scipy.sparse import coo_matrix
b=base64.b64decode(raw[18]);n=int.from_bytes(b[12:16],'little');g=json.loads(b[20:20+n]);binary=b[n+28:]
def read(idx):
 a=g['accessors'][idx];v=g['bufferViews'][a['bufferView']]
 return np.frombuffer(binary,dtype={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']],count=a['count']*(3 if a['type']=='VEC3' else 1),offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(a['count'],-1)
arr=[];F=[];back=[];slots={};base=0
for idx,m in enumerate(g['meshes']):
 p=m['primitives'][0]
 if p['material'] not in (1,3,4):continue
 pos=read(p['attributes']['POSITION'])
 v,ids=np.unique(pos.round(5),axis=0,return_inverse=True)
 ids=ids.ravel();slots[idx]=len(pos);arr.append(v);F.append(ids[read(p['indices']).reshape(-1,3)]+base);back.extend(ids+base);base+=len(v)
V=np.vstack(arr);F=np.vstack(F)
def unit(x):return x/np.linalg.norm(x,axis=1).clip(1e-7)[:,None]
a,b,c=V[F].transpose(1,0,2);N=np.zeros_like(V)
for k in range(3):np.add.at(N,F[:,k],unit(np.cross(b-a,c-a)))
N=unit(N);pairs=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);a,b=np.unique(np.vstack([pairs,pairs[:,::-1]]),axis=0).T
w=1/np.bincount(a)[a];W=coo_matrix((w,(a,b)),shape=(len(V),len(V))).tocsr()
curv=np.einsum('ij,ij->i',unit(V[a]-V[b]),N[a])
seed=np.column_stack([np.bincount(a,w*np.maximum(0,curv*k-.04),minlength=len(V)) for k in (1,-1)])
wear=seed*0
for i in range(200):
 wear+=.052*(W@wear-wear)+.026*seed*(1-wear)
 log('wear',i,wear)
pack('wear',np.uint8(wear[back].clip(0,1)*255));Path('slots.json').write_text(json.dumps(slots))
assert len(set(tuple(j[2:]) for j in logs))==1000 and np.isfinite(wear).all()
Path('passes.csv').write_text('stage,iteration,mean,std\n'+'\n'.join(','.join(map(str,j)) for j in logs)+'\n')
