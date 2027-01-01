import numpy as np,struct,gzip,json,base64
from pathlib import Path
def parse(path):
 raw=gzip.decompress(Path(path,'residencia02.ds').read_bytes()[4:])
 base=4+struct.unpack_from('<I',raw)[0]
 spec,blocks,images,light=json.loads(raw[4:base])
 steps=0;glass=0;tri=0
 for m,n,v,i,l,*_ in blocks:
  pts=np.frombuffer(raw,'<i2',n*8,base+v).reshape(-1,8)[:,:3]/1024
  ix=np.frombuffer(raw,'<u2',l//2,base+i).reshape(-1,3)
  assert ix.max()<n
  t=pts[ix];x,y,z=t.mean(1).T;tri+=len(t)
  if m in (2,3):
   steps+=np.count_nonzero((np.ptp(t[:,:,1],axis=1)<.002)&(y>.15)&(y<2.25)&(abs(abs(z)-7.5)<.67)&(np.ptp(t[:,:,2],axis=1)>.4))
  if m==5:glass+=np.count_nonzero((abs(z+.655)<.03)&(abs(x+5.9)<.4))
 mask=np.unpackbits(np.frombuffer(base64.b64decode(Path(path,'game.js').read_text().splitlines()[1].split("'")[1]),np.uint8)).reshape(280,280)
 print(path,tri,len(blocks),steps,glass,mask[215,75:120].sum(),mask[65,125:164].sum())
 return steps,glass,mask
a,b,m=parse('../r275/dist')
x,y,n=parse('dist')
assert not (a or b or x or y) and np.array_equal(m,n)
assert n[215,75:120].all() and n[65,125:164].all()
