from pathlib import Path as P
import json,ast,hashlib
d=P("dist")
files=json.loads((d/'sw.js').read_text().split('const files=')[1].split(',prefix=')[0])
assert all(hashlib.sha256((d/k).read_bytes()).hexdigest()==v for k,v in files.items())
assert 'content="278"' in (d/'index.html').read_text()
def read(f):return {s.split()[0]:ast.literal_eval(s.split(' ',1)[1]) for s in open(f) if "'triangles'" in s}
a,b=read('../r277/test.log'),read('test.log')
assert len(a)==len(b)==6
for k in a:
 assert b[k]['err']==0
 print(k,[b[k][q]-a[k][q] for q in ('calls','triangles','textures')])
assert '278 offline 16' in P('migration.log').read_text()

for name in ['cycle','baseline']:
 rows=[json.loads(x) for x in P(name+'.log').read_text().splitlines()]
 assert len(rows)==36 and len({(x['n'],x['hz'],x['difficulty']) for x in rows})==36
 peak=max(x['turn'] for x in rows)
 if name=='cycle':assert peak<5.401
 print(name,peak,sum(x['shots'] for x in rows))
assert P('audio.log').read_text().count("'running'")==3
