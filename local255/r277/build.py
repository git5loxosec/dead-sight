from read import *
s=(old/'game.js').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
baseParams=json.loads(P('../r276/best.json').read_text())
params=json.loads(P('best.json').read_text())
if len(params)==9:params.extend([2.24,17])
sub('secondMap?'+json.dumps(baseParams)+':','secondMap?'+json.dumps(params)+':')
# Project actual low furniture triangles onto the existing 5 cm grid.
import numpy as np
from scipy.ndimage import gaussian_filter
support=np.zeros((560,560),np.float32)
for mat,n,vo,io,size,*_ in blocks:
 if mat<8:continue
 xyz=np.frombuffer(raw,'<i2',8*n,base+vo).reshape(-1,8)[:,:3]/1024
 tri=xyz[np.frombuffer(raw,'<u2',size//2,base+io).reshape(-1,3)]
 for t in tri[tri[:,:,1].max(1)<.48]:
  a,b,c=t[:,[0,2]]*20+280
  count=max(2,int(np.ceil(np.ptp(t[:,[0,2]],axis=0).max()*30)))
  i,j=np.tril_indices(count+1)
  p=np.rint(a+(b-a)*((i-j)/count)[:,None]+(c-a)*(j/count)[:,None]).astype(int)
  np.maximum.at(support,(p[:,1],p[:,0]),np.exp(-5*t[:,1].mean()))
data=bytearray(raw)
atlas=np.frombuffer(data,np.uint8,light[1],base+light[0]).reshape(560,560,4)
# Tight core, broader faint penumbra around furniture
shade=.24*gaussian_filter(support,.8)+.10*gaussian_filter(support,2.15)+.054*gaussian_filter(support,4.6)
prev=atlas[:,:,3].copy()
atlas[:,:,3]=np.rint(prev*(1-shade))
print('AO texels',np.count_nonzero(prev!=atlas[:,:,3]))
(dst/'residencia02.ds').write_bytes(b'DS02'+gzip.compress(data,mtime=0))
sub('field.a*=.75+.25*field.a;', '''// Keep warm bounce out of crevices and soften the blue ambient floor.
    field.a*=.72+.28*field.a;
    bounce.b-=.038*contact;''')
sub('field.b*(.66+.34*field.g)','field.b*(.62+.38*field.g)*(1.-.32*contact)')
sub('(.79+.34*smooth(Math.abs(stops)/.21))','(.73+.43*smooth(Math.abs(stops)/.19))')
sub('(.045*r+.205*bodyCam263*radial*radial)','(.031*r+.244*bodyCam263*radial*radial)')
sub('.22*max(lum,0.)/(1.+contrast)', '.235*max(lum,0.)*(1.-.29*radial)/(1.+contrast)')
sub('-.00012*m.velocity+.0025*m.follow','-.00009*m.velocity+.0028*m.follow')
sub('-.005*v*Math.sin(4*Math.PI*t+.49)','-.0046*v*Math.sin(4*Math.PI*t+.49)')
exec(P("adaptive.py").read_text())
(dst/'game.js').write_text(s)
for f in ('index.html','load.js'):(dst/f).write_text((old/f).read_text().replace('content="276"','content="277"').replace('?v=276','?v=277'))
html=dst/"index.html"
html.write_text(html.read_text().replace("<option value=2>Alta</option></select></label>","<option value=3>Ligera</option><option value=2>Alta</option></select></label><small id=qualityHint style='display:block;font-size:13px;line-height:1.3;max-width:34em'></small>"))
sp.run(['node','pwa.cjs'],check=True)
