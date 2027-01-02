import ast
from pathlib import Path
def read(p):
 rows={}
 for line in Path(p).read_text().splitlines():
  assert not line.startswith('ERROR')
  if line.startswith(('start {','living {','low {')):
   k,v=line.split(' ',1);rows[k]=ast.literal_eval(v)
 assert len(rows)==3
 return rows
a=read('../r263/final2.log');b=read('test.log')
for key,row in b.items():
 print(key)
 for tag in ['calls','triangles','points','textures','err']:
  print(tag,a[key][tag],row[tag])
  assert row[tag]<=a[key][tag]
