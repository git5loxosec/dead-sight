from read import *
import numpy as np
def mesh(b):
 m,n,v,i,l,*_=b
 return np.frombuffer(raw,'<i2',n*8,base+v).reshape(-1,8)[:,:3]/1024,np.frombuffer(raw,'<u2',l//2,base+i).reshape(-1,3)
if __name__=='__main__':
 for j,b in enumerate(blocks):
  x,i=mesh(b);print(j,b[0],len(i),*np.round(np.r_[x.min(0),x.max(0)],2))
s=P('../r272/dist/game.js').read_text().splitlines()[26]
cells=json.loads(s[15:s.index(']],[')+2])
import base64
mask=np.unpackbits(np.frombuffer(base64.b64decode(P('../r272/dist/game.js').read_text().splitlines()[1].split("'")[1]),np.uint8)).reshape(280,280)
