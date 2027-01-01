from plan import *
from scipy.ndimage import label
out,added=json.load(open('detail.json'))
buf=bytearray(raw[base:])
def append(b):
 pos=len(buf);buf.extend(b);buf.extend(bytes(-len(buf)%4));return pos
for k,items in out.items():
 i=int(k);m,n,start,ix,l,c=blocks[i];assert m==13
 tab={};indices=[];verts=[];colors=[]
 for p,no,uv,color in items:
  v=tuple(np.rint(np.array(p+uv+no)*[1024,1024,1024,2048,2048,32767,32767,32767]).astype(int))
  lightness=(.83+.23*no[1]+.055*no[0])*(.68+.32*min(p[1]*4,1))
  tint=tuple(np.clip(np.rint(np.array(color)*lightness),0,255).astype(int))
  key=v+tint
  if key not in tab:
   tab[key]=n+len(verts);verts.append(v);colors.append(tint)
  indices.append(tab[key])
 assert max(indices)<65535
 blocks[i]=[m,n+len(verts),append(buf[start:start+n*16]+np.array(verts,'<i2').tobytes()),append(buf[ix:ix+l]+np.array(indices,'<u2').tobytes()),l+2*len(indices),append(buf[c:c+3*n]+np.array(colors,'u1').tobytes())]
field=np.frombuffer(buf,'u1',light[1],light[0]).reshape(560,560,4)
z,x=np.mgrid[-280:280,-280:280]/20
walk=floor.copy()
for a in added:
 for r in boxes:assert not all(a[j]<r[j+3] and r[j]<a[j+3] for j in range(3)),(a,r)
 x1,y1,z1,x2,y2,z2,_=a
 d=np.hypot(np.maximum(0,np.maximum(x1-x,x-x2)),np.maximum(0,np.maximum(z1-z,z-z2)))
 walk[d[::2,::2]<.32]=0
 if y1==0:
  for ch,g in [(2,.8),(3,.52)]:field[:,:,ch]=np.rint(field[:,:,ch]*(1-g*np.exp(-d*d/.032)))
l,count=label(walk);walk=l==l[245,140]
boxes.extend(added);plot(walk,boxes,'plan266')
s=s.replace(s.split("decode('")[1].split("'")[0],base64.b64encode(np.packbits(walk)).decode())
s=s.replace(s.split('solids.push(...')[1].split(',[-14,-.22')[0],json.dumps(boxes,separators=(',',':')))
# Repack only live buffers and the six retired plaster maps' replacement.
for i in (2,7):spec[i][:3]=spec[3][:3]
active=sorted({j for m in spec for j in m[:3] if j>=0})
src=bytes(buf);buf=bytearray()
for b in blocks:
 for slot,length in [(2,b[1]*16),(3,b[4])]:
  j=b[slot];b[slot]=append(src[j:j+length])
imgs=[]
for i in active:
 a,n=images[i];imgs.append([append(src[a:a+n]),n])
for m in spec:m[:3]=[active.index(j) if j>=0 else j for j in m[:3]]
images=imgs
for b in blocks:
 if len(b)>5:b[5]=append(src[b[5]:b[5]+3*b[1]])
light[0]=append(src[light[0]:light[0]+light[1]])
h=json.dumps([spec,blocks,images,light],separators=(',',':')).encode();h+=bytes([32])*(-len(h)%4)
(dst/'residencia02.ds').write_bytes(b'DS02'+gzip.compress(struct.pack('<I',len(h))+h+buf,mtime=0))
(dst/'game.js').write_text(s)
for k in ['index.html','load.js']:(dst/k).write_text((old/k).read_text().replace('content="265"','content="266"').replace('?v=265','?v=266'))
sp.run(['node','pwa.cjs'],check=True)
print('triangles',sum(b[4]//6 for b in blocks),'walk',walk.sum(),floor.sum())
