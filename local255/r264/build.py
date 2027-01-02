from read import *
raw=P('baked.bin').read_bytes()
buf=bytearray(raw[base:base+images[0][0]])
def add(b):
 pos=len(buf);buf.extend(b);buf.extend(bytes(-len(buf)%4));return [pos,len(b)]
end=max(a+n for a,n in images);end+=-end%4
for j,(a,n) in enumerate(images):
 b=raw[base+a:base+a+n]
 # Remap packed roughness only, preserve the metallic and AO channels.
 if j in (24,34,43,27):
  b=sp.check_output(['convert','jpg:-','-channel','G','-evaluate','Multiply','.74','-evaluate','Add','26%' if j!=27 else '9%','+channel','-sampling-factor','4:4:4','-quality','88','jpg:-'],input=b)
 images[j]=add(b)
shift=len(buf)-end;buf.extend(raw[base+end:])
for b in blocks:
 if len(b)==6:b[5]+=shift
light[0]+=shift
h=json.dumps([spec,blocks,images,light],separators=(',',':')).encode();h+=b' '*(-len(h)%4)
(dst/'residencia02.ds').write_bytes(b'DS02'+gzip.compress(struct.pack('<I',len(h))+h+buf,compresslevel=6,mtime=0))
s=(old/'game.js').read_text().replace('if(i===8||i===12)m.color.multiplyScalar(.83)','''if(i===8||i===12||i===15){
   m.normalScale.set(.36,-.36)
   if(i!==15)m.color.multiplyScalar(.83)
  }''')
(dst/'game.js').write_text(s)
for k in ['load.js','index.html']:(dst/k).write_text((old/k).read_text().replace('content="263"','content="264"').replace('?v=263','?v=264'))
sp.run(['node','pwa.cjs'],check=True)
