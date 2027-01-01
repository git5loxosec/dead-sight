from read import *
import numpy as np
new=gzip.decompress((dst/'residencia02.ds').read_bytes()[4:])
assert len(new)==len(raw)
offset=base+light[0]
assert new[:offset]==raw[:offset] and new[offset+light[1]:]==raw[offset+light[1]:]
def unpack(data):return np.frombuffer(data,np.uint8,light[1],offset).reshape(560,560,4).astype(int)
a,b=map(unpack,(raw,new))
assert np.array_equal(a[:,:,:3],b[:,:,:3])
diff=a[:,:,3]-b[:,:,3]
assert diff.min()>=0 and diff.max()>0
print('AO texels',np.count_nonzero(diff),'peak',diff.max(),'mean affected',diff[diff>0].mean())
print('map bytes', (old/'residencia02.ds').stat().st_size,(dst/'residencia02.ds').stat().st_size)
