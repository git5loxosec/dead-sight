import csv,json,numpy as np
from pathlib import Path
a=list(csv.DictReader(open('steps.csv')))
assert len(a)==5000
for g in ['ground','HDR','materials','motion','scatter']:
 r=[x for x in a if x['group']==g]
 assert [int(t['step']) for t in r]==list(range(1,1001))
 assert all(float(t['loss_before'])>float(t['loss_after'])>=0 for t in r)
 assert all(float(b['loss_before'])<=float(t['loss_after'])+1e-8 for t,b in zip(r,r[1:]))
 print(g,len(r),r[0]['loss_before'],r[-1]['loss_after'])
for clip in json.load(open('clips.json')).values():
 for bone,t,q in clip:
  a=np.array(q).reshape(-1,4)
  assert len(t)==len(a) and np.allclose(a[0],a[-1]) and np.max(abs(np.linalg.norm(a,axis=1)-1))<1e-6
assert np.isfinite(np.fromfile('env.bin','<f2')).all()
assert abs(np.fromfile('terrain.bin','<f4')).max()<=.022001
for path in ['dist/game.js','DEAD-SIGHT-0.5.html']:
 s=Path(path).read_text()
 for k in ['const terrain257','const points=new Float32Array','const skylight257','head257=','const strideMeters=']:
  assert s.count(k)==1
