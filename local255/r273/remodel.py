from parts import *
from scipy.ndimage import distance_transform_edt
def repair(src):
 data=bytearray(raw[base:])
 remove={9:[130],10:[159]}
 for j in remove:
  x,i=mesh(blocks[j]);keep=np.ones(len(i),bool)
  for ids,a,b in parts(j):
   if len(ids) in remove[j] and a[1]<0 or (j==10 and abs(a[0]+1.694)<.002 and a[1]>2.13):keep[ids]=False
  assert (~keep).sum()==(130 if j==9 else 161)
  b=blocks[j];o=b[3];data[o:o+b[4]]=i[keep].tobytes().ljust(b[4],b'\0');b[4]=int(keep.sum()*6)
 # Keep window panes, remove the unframed interior sheet and loose latch.
 for j in [40,41]:
  b=blocks[j];data[b[2]:b[3]+b[4]]=bytes(b[3]+b[4]-b[2])
 # Plaster infills and short end caps. Use the existing wall batch.
 boxes=[(-8.39,6.816,-7.96,6.925),(-2.06,6.815,-1.85,6.924),(-1.14,-6.846,2.78,-6.722),(-5.75,-.785,-5.29,-.61),(-6.15,8.17,-1.79,8.297),(-.55,-8.35,1.05,-8.14)]
 b=blocks[10];verts=[];faces=[]
 def box(lo,hi):
  for axis in range(3):
   u,v=(axis+1)%3,(axis+2)%3
   for sign in [-1,1]:
    if axis==1 and ((sign<0 and (lo[1]==0 or lo[1]==.8 or lo[1]==2.13)) or (sign>0 and hi[1] in [.81,2.455,2.143,2.135])):continue
    k=b[1]+len(verts)
    for r,t in [(0,0),(1,0),(1,1),(0,1)]:
     pos=list(lo);pos[axis]=(lo if sign<0 else hi)[axis];pos[u]=(lo,hi)[r][u];pos[v]=(lo,hi)[t][v]
     normal=[0]*3;normal[axis]=sign*32767
     verts.append([round(z*1024) for z in pos]+[round(r*(hi[u]-lo[u])*1024),round(t*(hi[v]-lo[v])*1024)]+normal)
    for tri in [[0,1,2],[0,2,3]]:faces.extend(k+w for w in tri[::sign])
 def flush():
  v=data[b[2]:b[2]+16*b[1]]+np.array(verts,'<i2').tobytes()
  ix=data[b[3]:b[3]+b[4]]+np.array(faces,'<u2').tobytes()
  b[1]+=len(verts);b[2]=len(data);data.extend(v);b[3]=len(data);b[4]=len(ix);data.extend(ix)
  verts.clear();faces.clear()
 for x,z,X,Z in boxes:box((x,.8,z),(X,2.455,Z))
 box((-7.37,2.13,-.77),(-5.28,2.455,-.607))
 box((1.04,2.13,-8.33),(2.36,2.455,-8.147))
 flush()
 b=blocks[6]
 for x,z,X,Z in boxes:
  b=blocks[2 if z<-6 else 6]
  box((x,0,z-.004),(X,.81,Z+.004))
  box((x,0,z-.016),(X,.096,Z+.016))
  box((x,.788,z-.018),(X,.827,Z+.018))
  box((x,2.358,z-.015),(X,2.455,Z+.015))
  flush()
 b=blocks[6]
 # Trim the two sides of the open passage where the old glass was located.
 for x in [-7.36,-5.78]:box((x,0,-.814),(x+.065,2.135,-.576))
 box((-7.36,2.084,-.814),(-5.715,2.155,-.576))
 flush()
 b=blocks[2]
 for x in [1.01,2.31]:box((x,0,-8.363),(x+.075,2.143,-8.112))
 box((1.01,2.088,-8.363),(2.385,2.16,-8.112))
 flush()
 new=[[-7.37,2.13,-.77,-5.28,2.455,-.607,0],[1.04,2.13,-8.33,2.36,2.455,-8.147,0]]+[c for k,c in enumerate(cells) if k not in [24,25,27,28,104,105,106,107,108]]
 new.extend([[x,0,z,X,2.46,Z,0] for x,z,X,Z in boxes])
 # Strip faces fully enclosed in rebuilt wall volumes.
 for b in blocks[:44]:
  if b[0]!=1 or b[4]==0:continue
  pts=np.frombuffer(data,'<i2',b[1]*8,b[2]).reshape(-1,8)[:,:3]/1024
  ids=np.frombuffer(data,'<u2',b[4]//2,b[3]).reshape(-1,3)
  t=pts[ids];buried=np.zeros(len(ids),bool)
  for a,c,A,C in boxes:
   buried|=((t[:,:,0]>a+.001)&(t[:,:,0]<A-.001)&(t[:,:,2]>c+.001)&(t[:,:,2]<C-.001)).all(1)
  if buried.any():
   data[b[3]:b[3]+b[4]]=ids[~buried].tobytes().ljust(b[4],b'\0')
   b[4]=int((~buried).sum()*6)
 def grid(n):
  z,x=np.indices((n,n))*28/n-14
  return x,z
 x,z=grid(280)
 zone=((x>-6.9)&(x<-1.36)&(z>6.79)&(z<8.29))|((x>-1.86)&(x<2.82)&(z>-8.23)&(z<-6.74))
 mask[zone]=1
 for a,_,c,A,h,C,k in new:
  if h==2.46:mask[(np.maximum(0,np.maximum(a-x,x-A))**2+np.maximum(0,np.maximum(c-z,z-C))**2<.29**2)&(zone|((x>=a-.31)&(x<=A+.31)&(z>=c-.31)&(z<=C+.31)&(a in [q[0] for q in boxes])))]=0
 src=src.replace(s,'solids.push(...'+json.dumps(new,separators=(',',':'))+s[s.index(']],[')+2:])
 src=src.replace(src.splitlines()[1].split("'")[1],base64.b64encode(np.packbits(mask)).decode())
 x,z=grid(560);occupied=np.zeros_like(x,bool)
 for a,y,c,A,h,C,k in new:
  if y<.15:occupied|=(x>=a)&(x<=A)&(z>=c)&(z<=C)
 atlas=np.frombuffer(data,np.uint8,light[1],light[0]).reshape(560,560,4)
 area=((x>-6.9)&(x<-1.56)&(z>6.7)&(z<8.4))|((x>-1.86)&(x<2.82)&(z>-8.31)&(z<-6.6))
 atlas[:,:,3][area]=(255-105*np.exp(-distance_transform_edt(~occupied)[area]/3.8)).astype('u1')
 # Repack only referenced payloads. Keep offsets aligned for typed arrays.
 compact=bytearray()
 def copy(o,n):
  compact.extend(bytes((-len(compact))%4))
  pos=len(compact);compact.extend(data[o:o+n])
  return pos
 for j,b in enumerate(blocks):
  if j in [40,41]:continue
  b[2]=copy(b[2],b[1]*16);b[3]=copy(b[3],b[4])
  if len(b)>5 and b[5]!=None:b[5]=copy(b[5],b[1]*3)
 for descriptor in images+[light]:descriptor[0]=copy(*descriptor)
 data=compact
 meta=json.dumps([spec,[b for j,b in enumerate(blocks) if j not in [40,41]],images,light],separators=(',',':')).encode()
 meta+=b' '*((-len(meta))%4)
 (dst/'residencia02.ds').write_bytes(b'DS02'+gzip.compress(struct.pack('<I',len(meta))+meta+data,mtime=0))
 return src
