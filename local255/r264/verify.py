from read import *
import hashlib
files=json.loads((dst/'sw.js').read_text().split('const files=')[1].split(',prefix=')[0])
assert all(hashlib.sha256((dst/k).read_bytes()).hexdigest()==v for k,v in files.items())
new=gzip.decompress((dst/'residencia02.ds').read_bytes()[4:])
offset=4+struct.unpack_from('<I',new)[0]
sp2,b2,im2,l2=json.loads(new[4:offset])
assert spec==sp2 and len(images)==len(im2) and len(blocks)==len(b2)
for a,b in zip(blocks,b2):
 assert a[:5]==b[:5]
 i,n,s,k,l=a[:5]
 assert raw[base+k:base+k+l]==new[offset+k:offset+k+l]
assert l2[0]+l2[1]==len(new)-offset
print(len(files),len(blocks),sum(a[4]//6 for a in blocks),len(im2))
