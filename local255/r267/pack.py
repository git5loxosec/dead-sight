from read import *
import numpy as np
from scipy.ndimage import distance_transform_edt,gaussian_filter,map_coordinates
d=np.load('bounce.npz');q=np.zeros((70,70,2));q[tuple(d['pts'].T)]=d['samples']
idx=distance_transform_edt(q.sum(2)==0,return_distances=False,return_indices=True)
q=gaussian_filter(q[tuple(idx)],(.72,.72,0))
buf=bytearray(raw[base:base+images[0][0]])
end=max(i+n for i,n in images);end+=-end%4
for j,(a,n) in enumerate(images):
 b=P(str(j)+'.ktx2').read_bytes() if j in (1,4,7) else raw[base+a:base+a+n]
 images[j]=[len(buf),len(b)];buf.extend(b);buf.extend(bytes(-len(buf)%4))
shift=len(buf)-end
buf.extend(raw[base+end:])
for block in blocks:
 if len(block)>5:block[5]+=shift
light[0]+=shift
field=np.frombuffer(buf,'u1',light[1],light[0]).reshape(560,560,4)
for k in [0,1]:
 indirect=map_coordinates(q[:,:,k],np.mgrid[0:560,0:560]/8,mode='nearest',order=1)
 field[:,:,k]=np.clip(field[:,:,k]*.92+indirect*210,0,255).round()
h=json.dumps([spec,blocks,images,light],separators=(',',':')).encode();h+=b' '*(-len(h)%4)
(dst/'residencia02.ds').write_bytes(b'DS02'+gzip.compress(struct.pack('<I',len(h))+h+buf,mtime=0))
