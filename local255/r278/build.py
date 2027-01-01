from pathlib import Path as P
import gzip,json,io,struct,subprocess
from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter
old=P('../r277/dist'); dst=P('dist')
s=(old/'game.js').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('const prior=a.target','const prior=a.target\n if(prior?.hp>0&&foes.includes(prior)&&dist(b,prior)<1.32*dist(b,foes[0]))foes.unshift(foes.splice(foes.indexOf(prior),1)[0])')
sub('if(a.target&&prior!==a.target)a.ready','if(prior&&!a.target){a.plan=-1;a.goal=null}\n if(a.target&&prior!==a.target)a.ready')
sub('a.idx=((a.idx||0)+1)%9','a.idx=((a.idx||0)+1)%patrol02[(b.id>>1)%3].length')
sub('yaw=b.yaw+angle(aim-b.yaw)*(1-Math.exp(-13*dt))','yaw=b.yaw+clamp(angle(aim-b.yaw)*(1-Math.exp(-(t?12:8)*dt)),-5.4*dt,5.4*dt)')
sub('let pitch=t?Math.atan2(eyeY(t)-eyeY(b)-.27,d):0','let pitch=ease(b.pitch,t?Math.atan2(eyeY(t)-eyeY(b)-.27,d):0,dt,14)')
sub('if(shoot){a.burst','if(shoot&&b.ammo&&!b.reload){a.burst')
sub('yaw+=(Math.random()-.5)*error;pitch+=(Math.random()-.5)*error*.68','a.spreadYaw=(Math.random()-.5)*error;a.spreadPitch=(Math.random()-.5)*error*.68')
sub('fire:shoot,reload:', 'fire:shoot&&!b.reload,spreadYaw:a.spreadYaw,spreadPitch:a.spreadPitch,reload:')
start=s.index(' let f=t?(d>8');end=s.index(' return {duck:',start)
s=s[:start]+''' // Choose a clear lateral step and commit to it instead of oscillating.
 let f=t?(b.reload||d<1.55?-.43:d>8?.44:0):Math.min(a.mark?.84:.74,d/(dt*4))*(.36+.64*Math.max(0,Math.cos(yaw-aim)))
 let side=0
 if(t){
  if(!(a.stepUntil>g.time)){
   const sign=Math.random()<.5?-1:1
   a.side=0
   for(const dir of [sign,-sign]){
    const q={...b,x:b.x+.83*dir*Math.cos(yaw),z:b.z-.83*dir*Math.sin(yaw)}
    if(segment(b,q)&&!g.actors.some(p=>p!==b&&p.hp&&dist(p,q)<.68)){a.side=dir;break}
   }
   a.stepUntil=g.time+.76+Math.random()*.62
   a.stop=a.stepUntil-.28-Math.random()*.22
  }
  if(g.time<a.stop)side=a.side*(b.reload?.65:.41)
 }else a.stepUntil=0
 // Yield space to nearby teammates, keeping the forward route through doors.
 for(const c of g.actors)if(c!==b&&c.hp&&c.team===b.team){
  const r=dist(c,b)
  if(r<1.05){
   const across=(b.x-c.x)*Math.cos(yaw)-(b.z-c.z)*Math.sin(yaw)
   side+=Math.sign(across||(b.id-c.id))*(1.05-r)*.68
   if(b.id>c.id&&r<.72)f*=.58
  }
 }
''' +s[end:]
sub('let rate=b.human?(d<.02?30:16):32','let rate=b.human?(d<.02?30:16):(d<.02?19:12)')
sub('b.fade=0;b.phase=0','b.fade=0;b.phase=0;b.gait257=0')
sub('back=a.vx*Math.sin(a.yaw)+a.vz*Math.cos(a.yaw)>.12','reverse=a.vx*Math.sin(a.yaw)+a.vz*Math.cos(a.yaw)\n if(Math.abs(reverse)>.21||!moving)b.reverse278=moving&&reverse>0\n const back=b.reverse278')
sub('const strideMeters=2*stride267(a,sprintMix)','const strideMeters=2*stride267(a,sprintMix)*(back?.87:1)')
sub('const gaitLoad=sample259(b.gait257,1)','const gaitLoad=sample259(b.gait257||0,1)')
sub('b.twist267=ease','b.bank278=ease(b.bank278||0,clamp(turnRate*velocity*.004,-.052,.052)*(1-.6*a.duck),dt,9)\n b.twist267=ease')
sub('.023*transfer+b.sway268','.023*transfer+b.sway268+b.bank278')
sub('fire.push(b)','b.error278=b.human?null:i;fire.push(b)')
sub('pitch=b.pitch+b.rise','pitch=b.pitch+(b.error278?.spreadPitch||0)+b.rise')
sub('yaw=b.yaw+b.climb','yaw=b.yaw+(b.error278?.spreadYaw||0)+b.climb')
sub('function audio(){if(!window.AudioContext)return','''function unlock278(){
 if(!ac||ac.state==='closed'||ac.state==='running')return
 ac.resume().catch(()=>{})
}
function audio(){if(!window.AudioContext)return
 if(ac?.state==='closed'){ac=null;echo259=null;bank259=null}
''')
sub('ac=new AudioContext();master=', '''ac=new AudioContext()
 // Request playback inside the trusted gesture before preparing samples or requesting fullscreen.
 unlock278()
 ac.onstatechange=()=>{if(live&&ac.state==='interrupted')unlock278()}
 const prime=ac.createBufferSource()
 prime.buffer=ac.createBuffer(1,1,ac.sampleRate)
 prime.connect(ac.destination);prime.start()
 master=''')
sub('ac.resume().catch(()=>{})}', '''unlock278()}
function retry278(){
 if(!live||document.hidden)return
 if(!ac||ac.state==='closed')audio()
 else unlock278()
}
for(const evt of ['pointerdown','pointerup','touchend','keydown','focus','pageshow'])
 window.addEventListener(evt,retry278,{capture:true,passive:true})
document.addEventListener('fullscreenchange',retry278)
''')
sub("if(!asset)return\n if(!active){game=newMatch(n)","if(!asset)return\n audio()\n if(!active){game=newMatch(n)")
sub('last=performance.now();audio();','last=performance.now();unlock278();')
sub('m.normalScale.set(.19,-.19)','m.normalScale.set(.218,-.218)')
sub('m.normalScale.set(.38,-.38)','m.normalScale.set(.417,-.417)')
# Enhance luminance detail in existing diffuse textures without new texture reads.
raw=gzip.decompress((old/'residencia02.ds').read_bytes()[4:])
base=4+int.from_bytes(raw[:4],'little')
spec,blocks,images,light=json.loads(raw[4:base])
payload=bytearray(raw[base:]);shift=0
for i in sorted(set(x[0] for x in spec if x[0]>=0),key=lambda i:images[i][0],reverse=True):
 off,n=images[i];pic=payload[off:off+n]
 if pic[:2]!=b'\xff\xd8':continue
 im=Image.open(io.BytesIO(pic)).convert('YCbCr')
 arr=np.array(im);y=arr[:,:,0].astype(float)
 band=y-gaussian_filter(y,1.18,mode='wrap')
 arr[:,:,0]=np.clip(np.rint(y+np.clip(.32*band,-5,5)),0,255)
 out=io.BytesIO();Image.fromarray(arr,'YCbCr').convert('RGB').save(out,'JPEG',quality=91,optimize=True)
 data=out.getvalue()
 if len(data)>n*1.7:continue
 delta=len(data)-n
 payload[off:off+n]=data
 images[i][1]=len(data)
 for entry in images+[light]:
  if entry[0]>off:entry[0]+=delta
 print('diffuse',i,n,len(data))
header=json.dumps([spec,blocks,images,light],separators=(',',':')).encode()
header+=b' '*(-len(header)%4)
(dst/'residencia02.ds').write_bytes(b'DS02'+gzip.compress(struct.pack('<I',len(header))+header+payload,mtime=0))
(dst/'game.js').write_text(s)
for f in ('index.html','load.js'):(dst/f).write_text((old/f).read_text().replace('content="277"','content="278"').replace('?v=277','?v=278'))
subprocess.run(['node','pwa.cjs'],check=True)
