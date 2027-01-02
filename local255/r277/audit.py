from pathlib import Path as P
import csv,ast,json,hashlib
d=P('dist')
import math
seen=set()
with open('iterations.csv') as f:
 for i,row in enumerate(csv.DictReader(f),1):
  assert i==int(row['iteration']) and all(math.isfinite(float(v)) for v in row.values())
  seen.add(tuple(row[k] for k in ('lens','detail','shadow','highlight','damping','heel','finish','exposure','rollGain','recovery','brake')))
assert i==len(seen)==100000
r=json.loads(P('rank.json').read_text())
m=json.loads(P('mobile.json').read_text())
assert len(r)==201 and len(m)==13
assert len(set(x[0] for x in m))==13
assert all(x[3:14]==next(y[3:14] for y in r if y[0]==x[0]) for x in m)
assert m[0][3:14]==json.loads(P('best.json').read_text())
print(i,'winner',m[0][0],m[0][1], 'reference',next(x[1] for x in m if x[0]==0))
files=json.loads((d/'sw.js').read_text().split('const files=')[1].split(',prefix=')[0])
assert all(hashlib.sha256((d/k).read_bytes()).hexdigest()==v for k,v in files.items())
assert 'content="277"' in (d/'index.html').read_text()
def read(f):return {s.split()[0]:ast.literal_eval(s.split(' ',1)[1]) for s in open(f) if "'triangles'" in s}
a,b=read('../r276/test.log'),read('test.log')
assert len(a)==len(b)==6
for k in a:
 assert b[k]['err']==0
 print(k,[b[k][q]-a[k][q] for q in ('calls','triangles','textures')])
assert '277 offline 16' in P('migration.log').read_text()
