from html.parser import HTMLParser
from pathlib import Path
from PIL import Image
import ast
meta={}
class Parser(HTMLParser):
 def handle_starttag(self,t,attrs):
  if t=='meta':
   a=dict(attrs);meta[a.get('property',a.get('name'))]=a.get('content')
Parser().feed(Path('dist/index.html').read_text())
assert meta['og:image']==meta['twitter:image']=='https://git5loxosec.github.io/dead-sight/cover-268.jpg'
assert meta['twitter:card']=='summary_large_image'
assert Image.open('dist/cover-268.jpg').size==(1200,630)
def read(f):return {s.split()[0]:ast.literal_eval(s.split(' ',1)[1]) for s in open(f) if "'triangles'" in s}
a,b=read('../r267/final.log'),read('test.log')
assert len(a)==len(b)==6
for k in a:
 assert all(a[k][q]==b[k][q] for q in ('calls','triangles','textures','err')) and b[k]['err']==0
 print(k,b[k]['calls'],b[k]['triangles'])
print('og and twitter OK')
