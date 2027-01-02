from read import *
import csv,hashlib
files=json.loads((dst/'sw.js').read_text().split('const files=')[1].split(',prefix=')[0])
assert all(hashlib.sha256((dst/k).read_bytes()).hexdigest()==v for k,v in files.items())
a=list(csv.reader(open('convergence.csv')))[1:];assert len(a)==len(set(r[0] for r in a))==1000
data=gzip.decompress((dst/'residencia02.ds').read_bytes()[4:])
o=4+struct.unpack_from('<I',data)[0]
ms,bs,ims,l=json.loads(data[4:o])
assert all(-1<=i<len(ims) for m in ms for i in m[:3])
for m,n,k,i,size,*c in bs:
 assert max(struct.unpack_from('<'+'H'*(size//2),data,o+i))<n
 assert k%4==i%4==0 and k+16*n<=len(data)-o
for i,n in ims:assert data[o+i:o+i+4]==bytes([171,75,84,88]) or data[o+i:o+i+2]==b'\xff\xd8'
assert o+l[0]+l[1]==len(data)
print(len(files),len(bs),sum(b[4]//6 for b in bs),len(ims),len(a))
