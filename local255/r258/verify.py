import csv,json,hashlib
from pathlib import Path
rows=list(csv.DictReader(open('iterations.csv')))
assert len(rows)==10000
for field in ['room','sky','capillary','surface']:
 a=[r for r in rows if r['field']==field]
 assert [int(r['iteration']) for r in a]==list(range(1,2501))
 assert all(float(r['before'])>float(r['after'])>=0 and int(r['cells'])>0 for r in a)
 assert all(x['after']==y['before'] for x,y in zip(a,a[1:]))
 print(field,len(a),sum(int(x['cells']) for x in a))
d=Path('dist')
expected=json.loads((d/'sw.js').read_text().split('const files=')[1].split(',prefix=')[0])
assert all(hashlib.sha256((d/k).read_bytes()).hexdigest()==v for k,v in expected.items())
for f in ['dist/game.js','DEAD-SIGHT-0.5.html']:
 s=Path(f).read_text()
 assert 'viewMatrix[1].xyz' in s and 'vec4 bounce258=' in s
print('PWA',len(expected))
