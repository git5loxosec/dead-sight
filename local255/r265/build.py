from layout import *
from scipy.ndimage import distance_transform_edt,gaussian_filter
p=np.load('winner.npy');walk=layout(p)
buf=bytearray(raw[base:])
field=np.frombuffer(buf,'u1',light[1],light[0]).reshape(560,560,4)
zz,xx=np.mgrid[-280:280,-280:280]/20
# Rebuild contact shading where furniture moves, leaving walls and other furniture intact.
mask=np.zeros(xx.shape,bool)
for (x,z),(w,h) in zip(mid,half):mask|=(abs(xx-x)<w+.38)&(abs(zz-z)<h+.38)
ix=distance_transform_edt(mask,return_distances=False,return_indices=True)
for channel in [2,3]:
 a=field[:,:,channel]
 v=gaussian_filter(a[tuple(ix)].astype(float),3)
 a[mask]=v[mask]
for (k,(lo,hi)),(dx,dz),(x,z),(w,h) in zip(groups.items(),p-mid,p,half):
 m,n,start,_,_,color=blocks[k]
 v=np.frombuffer(buf,'<i2',8*n,start).reshape(-1,8)
 v[:,[0,2]]+=np.rint(np.array([dx,dz])*1024).astype('i2')
 for b in boxes[lo:hi]:
  for j in [0,3]:b[j]=round(b[j]+dx,4);b[j+2]=round(b[j+2]+dz,4)
 d=np.hypot(np.maximum(0,abs(xx-x)-w),np.maximum(0,abs(zz-z)-h))
 for ch,g in [(2,.84),(3,.58)]:field[:,:,ch]=(field[:,:,ch]*(1-g*np.exp(-d*d/.029))).round()
del v,field,a
# Rounded fabric forms in the same indexed draw as the existing bed.
def append(data):
 i=len(buf);buf.extend(data);buf.extend(bytes(-len(buf)%4));return i
for k in [52,59,69]:
 m,n,start,off,l,co=blocks[k]
 verts=np.frombuffer(buf,'<i2',8*n,start).reshape(-1,8).tolist()
 faces=np.frombuffer(buf,'<u2',l//2,off).tolist()
 colors=np.frombuffer(buf,'u1',3*n,co).reshape(-1,3).tolist()
 v=np.array(verts)[:,:3]/1024;cx,_,cz=(v.max(0)+v.min(0))/2;sg=1 if k==52 else -1
 def cushion(z,y,w,h,d,col):
  first=len(verts)
  for j,(scale,t) in enumerate([(.82,-1),(1,-.53),(1,.4),(.92,.88),(.65,1)]):
   for i in range(12):
    angle=i*np.pi/6;u,r=np.cos(angle),np.sin(angle)
    a,b=np.sign(u)*abs(u)**.32,np.sign(r)*abs(r)**.32
    no=np.array([u**3,[-1,-.25,.2,1,6][j],r**3]);no/=np.linalg.norm(no)
    verts.append(np.rint([(cx+a*w*scale)*1024,(y+t*h+.005*np.sin(9*b+4*a))*1024,(cz+z+b*d*scale)*1024,(.051+.038*a)*2048,(.68+.11*b)*2048,*(no*32767)]).astype(int).tolist())
    colors.append((np.array(col)*[.46,.66,.8,.94,1][j]).astype(int).tolist())
    if j:
     q=first+j*12+i;f=first+j*12+(i+1)%12
     faces.extend([q-12,q,f,f,f-12,q-12])
  for i in range(1,11):faces.extend([first+48,first+49+i,first+48+i])
 cushion(-.24*sg,.545,.431,.067,.664,[86,101,96])
 cushion(.655*sg,.594,.34,.098,.199,[153,139,120])
 blocks[k]=[m,len(verts),append(np.array(verts,'<i2').tobytes()),append(np.array(faces,'<u2').tobytes()),len(faces)*2,append(np.array(colors,'u1').tobytes())]
h=json.dumps([spec,blocks,images,light],separators=(',',':')).encode();h+=bytes([32])*(-len(h)%4)
(dst/'residencia02.ds').write_bytes(b'DS02'+gzip.compress(struct.pack('<I',len(h))+h+buf,mtime=0))
plot(walk,boxes,'after')
s=s.replace(s.split("decode('")[1].split("'")[0],base64.b64encode(np.packbits(walk)).decode())
for i,sg in [(167,1),(183,-1),(202,-1)]:
 b=boxes[i];b[4]=.62
 for sign,height in [(sg,1.2),(-sg,.84)]:
  end=b[5] if sign>0 else b[2];z=end-.04*sign;boxes.append([b[0],.62,z-.04,b[3],height,z+.04,1])
s=s.replace(s.split('solids.push(...')[1].split(',[-14,-.22')[0],json.dumps(boxes,separators=(',',':')))
routes=[[[0,8],[0,5],[.5,1],[4,0],[4,-4],[5,-6.5],[9,-7],[9,-10],[7,-11]],[[0,8],[0,5],[-4,4],[-5.5,1],[-6,-2],[-5.5,-5],[0,-6],[1,-10],[5,-10]],[[0,8],[3.5,6],[4.5,3],[4,-1],[4,-5],[2,-5],[0,-6],[1,-10],[5,-10]]]
s=s.replace('const bases02=', 'const patrol02='+json.dumps(routes)+'\nconst bases02=')
a=s.index(' checkpoints=[[-.5,5]');b=s.index('\n }',a)
s=s[:a]+''' checkpoints=patrol02[lane%3]
 if(b.team)checkpoints=checkpoints.slice().reverse()
 if(a.idx==null)a.idx=0'''+s[b:]
s=s.replace('if(!a.mark)for(let f of foes){','if(!a.mark)for(let f of foes){').replace('let x=Math.round(f.x),z=Math.round(f.z)','let x=secondMap?Math.round(f.x*4)/4:Math.round(f.x),z=secondMap?Math.round(f.z*4)/4:Math.round(f.z)')
s=s.replace('secondMap?-46','secondMap?-48').replace('secondMap?46','secondMap?48')
s=s.replace('if(i===2||i===3||i===7){','if(i===2||i===3||i===7){\n   m.map=textures[spec[3][0]];m.normalMap=textures[spec[3][1]];m.roughnessMap=textures[spec[3][2]]').replace('m.color.setRGB(...(i===2?[.61,.68,.61]:i===3?[.75,.76,.72]:[.51,.55,.53]))','m.color.setRGB(.72,.755,.73)')
(dst/'game.js').write_text(s)
for k in ['index.html','load.js']:(dst/k).write_text((old/k).read_text().replace('content="264"','content="265"').replace('?v=264','?v=265'))
sp.run(['node','pwa.cjs'],check=True)
