import csv,json,hashlib
from pathlib import Path
rows=list(csv.reader(open('passes.csv')))[1:]
assert len(rows)==5000
e=0
for i,(step,value,gain) in enumerate(rows):
 assert int(step)==i+1 and float(gain)>0 and float(value)<e and abs(e-float(value)-float(gain))<1e-6
 e=float(value)
d=Path('dist')
expected=json.loads((d/'sw.js').read_text().split('const files=')[1].split(',prefix=')[0])
assert all(hashlib.sha256((d/k).read_bytes()).hexdigest()==v for k,v in expected.items())
assert len(expected)==13 and set(expected)=={p.name for p in d.iterdir() if p.name!='sw.js'}
print('5000 steps, 13 resources OK')
