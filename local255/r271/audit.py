from pathlib import Path as P
import csv,ast,json,hashlib
d=P('dist')
a=list(csv.DictReader(open('iterations.csv')))
assert len(a)==1000 and len({tuple(r[k] for k in ('lens','detail','shadow','highlight','damping','heel','finish')) for r in a})==1000
assert all(len(set(r[k] for r in a))>9 for k in ('lens','detail','shadow','highlight','damping','heel','finish'))
best=min(a,key=lambda r:float(r['cost']))
assert json.loads(P('best.json').read_text())==[float(best[k]) for k in ('lens','detail','shadow','highlight','damping','heel','finish')]
print('winner',best['iteration'],'score',best['cost'],'baseline',a[0]['cost'])
files=json.loads((d/'sw.js').read_text().split('const files=')[1].split(',prefix=')[0])
assert all(hashlib.sha256((d/k).read_bytes()).hexdigest()==v for k,v in files.items())
assert 'content="271"' in (d/'index.html').read_text()
def read(f):return {s.split()[0]:ast.literal_eval(s.split(' ',1)[1]) for s in open(f) if "'triangles'" in s}
a,b=read('../r270/test.log'),read('test.log')
assert len(a)==len(b)==6
for k in a:
 assert b[k]['err']==0
 print(k,[b[k][q]-a[k][q] for q in ('calls','triangles','textures')])
assert '271 offline 17' in P('migration.log').read_text()
