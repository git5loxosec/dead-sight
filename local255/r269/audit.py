from pathlib import Path
import ast,json,hashlib
d=Path('dist')
files=json.loads((d/'sw.js').read_text().split('const files=')[1].split(',prefix=')[0])
assert len(files)==17 and all(hashlib.sha256((d/k).read_bytes()).hexdigest()==v for k,v in files.items())
assert 'content="269"' in (d/'index.html').read_text()
assert 'https://git5loxosec.github.io/dead-sight/cover-268.jpg' in (d/'index.html').read_text()
a=json.loads(Path('audio.json').read_text());c=json.loads(Path('checks.json').read_text())
assert len(a)==len(c)==500
assert all(x[0]==y[0]==i and 0<x[2]<1 and y[3]==bool(i%2) and y[9]>0 and y[10]>0 for i,(x,y) in enumerate(zip(a,c)))
assert len(set(r[8] for r in c))>1
for name in ['test','hud','map1','menu','cycle','migration','sim','audio']:
 log=Path(name+'.log').read_text()
 assert not any(k in log for k in ['Traceback','ERROR','Shader Error','GL_INVALID']),name
assert '269 offline 17' in Path('migration.log').read_text()
def read(f):return {s.split()[0]:ast.literal_eval(s.split(' ',1)[1]) for s in open(f) if "'triangles'" in s}
a,b=read('../r268/test.log'),read('test.log')
assert len(a)==len(b)==6
for k in a:
 assert b[k]['err']==0
 print(k,'extra calls',b[k]['calls']-a[k]['calls'],'extra triangles',b[k]['triangles']-a[k]['triangles'])
print('500 tests completed')
