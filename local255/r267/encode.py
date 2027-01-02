from read import *
for i in (1,4,7):
 a,n=images[i];p=P(str(i)+'.jpg');p.write_bytes(raw[base+a:base+a+n])
 sp.run(['node_modules/basisu/bin/linux/x64_sse/basisu','-ktx2','-q','212','-comp_level','1','-max_threads','3','-mipmap','-file',str(p)],check=True)
