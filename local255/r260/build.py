from pathlib import Path as P
import shutil,subprocess,base64
def data(k):return base64.b64encode(P(k+'.bin').read_bytes()).decode()
old=P('../r258')
shutil.copytree(old/'dist','dist',dirs_exist_ok=True)
for dst in ['dist/index.html','dist/load.js','dist/game.js','DEAD-SIGHT-0.5.html']:
 s=(old/dst).read_text().replace('game-revision" content="258','game-revision" content="260').replace('?v=258','?v=260')
 if dst in ['dist/index.html','dist/load.js']:
  P(dst).write_text(s);continue
 def sub(a,b):
  global s
  assert s.count(a)==1,(a,s.count(a))
  s=s.replace(a,b)
 def between(a,b,v):
  global s
  i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+v+s[j:]
 for k,start in [('hide','hide:'),('steel','grain255.steel='),('weave','grain255.weave='),('smoke','grain255.smoke=')]:
  key=start+"microField('"
  between(key,"'",key+data(k))
 for k,key in [('room',"const indirectMap=new T.Data3DTexture(decode('"),('yard',"const aoTex=new T.DataTexture(decode('")]:between(key,"'",key+data(k))
 sub('function arms(dt,motion){',P('camera.js').read_text().replace('@curve',data('curves'))+'\nfunction arms(dt,motion){')
 sub('stepAt=p.travel+.26;focus=0','reset259(p);focus=0')
 sub('stepAt=0,','')
 sub('let prevTravel=0','')
 sub('prevTravel=p.travel;','')
 sub('wind.value=clock;walk=p.travel*3.1','wind.value=clock')
 between(' let speed=Math.min(1,Math.abs(p.travel-', ' C.fov=ease(C.fov',""" const rig259=drive259(p,dt,focus),speed=rig259.speed
 walk=rig259.phase*Math.PI
 let viewPoint=eyePoint(p)
 C.position.set(viewPoint.x+rig259.x*Math.cos(yaw),baseY+(p.hp>0?1.58-.5*p.duck+rig259.y:.36),viewPoint.z-rig259.x*Math.sin(yaw))
 C.rotation.set(pitch+p.rise+rig259.pitch,yaw+p.climb,-p.lean*.34+rig259.roll,'YXZ')
""")
 sub(' gun.position.y+=heave*sway',''' gun.position.y+=heave*sway-.005*head259.lift*(1-pose)
 gun.position.x+=.004*head259.shoulder*(1-pose)
 gun.rotation.y-=.005*head259.shoulder*(1-pose)
 gun.position.z+=head259.lag*(1-pose)
 gun.rotation.z-=head259.roll*(1-pose)*.65''')
 sub(' steps(a,b);groundShadow',' if(a.id!==p.id)steps(a,b);groundShadow')
 sub('function sound(freq',P('audio.js').read_text()+'\nfunction sound(freq')
 sub('a.start();if(time)',"if(time&&level>.4&&echo259)s.connect(echo259.tap);a.start(0,Math.random()*2.5);if(time)")
 sub('air=sound(310,0,.085)','air=sound(310,0,.085);contacts259()')
 sub(' let gain=.081-', ''' const gust=.5+.5*Math.sin(.56*clock+.71*Math.sin(.17*clock))
 air259.v.gain.setTargetAtTime(.002+.023*(1-inside)*gust,ac.currentTime,.36)
 air259.s.pan.setTargetAtTime(.54*Math.sin(.31*clock-yaw),ac.currentTime,.25)
 echo259.send.gain.setTargetAtTime(.027+.125*inside,ac.currentTime,.15)
 let gain=.081-''')
 sub('litShot=true;flash.intensity','decay259=0;litShot=true;flash.intensity')
 sub('flash.intensity*=fade;flare.material.opacity*=fade;burst.intensity*=fade;litShot=false','''if(!litShot)decay259=Math.min(1,decay259+dt/.108)
 flash.intensity=3.2*sample259(decay259,7);flare.material.opacity=.48*sample259(decay259,7)
 if(decay259>=1)flash.intensity=flare.material.opacity=0
 burst.intensity*=fade;litShot=false''')
 sub('decay259=0\nfunction contacts259','decay259=1\nfunction contacts259')
 sub('damage=0;litShot=false','damage=0;litShot=false;decay259=1')
 sub('d.material.opacity=.62*(1-d.age/.63)**2;','d.material.opacity=.76*sample259(d.age/.63,8);')
 sub('m.material.opacity=Math.max(0,m.life*.38)','m.material.opacity=.56*sample259(1-m.life,9)')
 sub('m.position.x+=(.08+m.drift)*dt','m.position.x+=(.08+m.drift+.07*Math.sin(clock*2.3+m.life*5))*dt')
 sub('transformed.y+=.095*sin(phase+flutter*.82);','''float fleck=fract(sin(phase*7.3)*1793.41);
 transformed.y+=.11*sin(phase+flutter*(.44+fleck))+.042*sin(1.7*flutter+phase*.4);
 transformed.z+=.13*cos(phase*.81+flutter*(.29+.36*fleck));''')
 sub('dustLight=mix(.36,.14+.94*volume.g+.32*volume.a,inside);','''vec3 sight=normalize(cameraPosition-transformed);
 float scatter=pow(max(dot(sight,normalize(vec3(20.,-26.,13.))),0.),4.);
 dustLight=mix(.23,.095+1.26*volume.g+.41*volume.a,inside)*(.52+fleck)*(.94+scatter*1.6);
 dustLight*=smoothstep(.18,.82,length(cameraPosition-transformed));''')
 sub('motes.position.x=.16*Math.sin(clock*.36);','')
 import numpy as np
 x=np.linspace(0,1,256)
 y=np.fromfile('tone.bin','u1').reshape(256,4)[:,:3]/255
 coeff=np.polynomial.polynomial.polyfit(x,y,5)
 print('grade max error',abs(np.polynomial.polynomial.polyval(x,coeff).T-y).max())
 def vec(rgb):return 'vec3('+','.join(f'{v:.8f}' for v in rgb)+')'
 expr=vec(coeff[-1])
 for rgb in coeff[-2::-1]:expr='('+expr+'*clamp(luminance,0.,1.)+'+vec(rgb)+')'
 between(' vec2 offset=axis*r*pixel*.59*lens;', ' vec3 N=texture2D(frameColor', '')
 sub(' vec3 avg=(N+S+E+W)*.25;', ''' vec2 shift259=axis*r*.14*lens;
 rgb.r+=dot(shift259,vec2(E.r-W.r,N.r-S.r));
 rgb.b-=dot(shift259,vec2(E.b-W.b,N.b-S.b));
 vec3 avg=(N+S+E+W)*.25;''')
 s=s.replace('Math.sin(walk*.5)','Math.sin(walk)')
 between(' float grain=fract(52.982', ' }\u0060\n})\nscreenScene.add',""" vec2 cell259=gl_FragCoord.xy+vec2(71.,193.)*mod(floor(second*24.),53.);
 float grain=fract(52.982*fract(dot(cell259,vec2(.06711056,.00583715))))-.5;
 vec3 response="""+expr+""";
 float saturation=.92-.16*smoothstep(.73,1.,luminance);
 vec3 graded=response+(gl_FragColor.rgb-luminance)*saturation;
 float band=4.*luminance*(1.-luminance);
 graded=graded*(1.-.105*r)+grain*(.003+.012*max(0.,band));
 gl_FragColor.rgb=mix(gl_FragColor.rgb,clamp(graded,0.,1.),lens);
""")
 sub('R.toneMappingExposure=ease(R.toneMappingExposure,.96+(light-.96)*room,dt,room>.5?2.15:5.2)','''const target259=.96+(light-.96)*room
 R.toneMappingExposure=ease(R.toneMappingExposure,target259,dt,target259>R.toneMappingExposure?2.35:5.4)''')
 sub('b.chest.rotateX(clamp(-a.pitch,-.54,.54)+a.kick);', '''const transfer=sample259(b.gait257,12)*clamp(velocity/2.6,0,1)*(1-.52*a.duck)*(a.ads?.36:1)
 b.chest.rotateY(.041*transfer)
 b.rig.Neck.rotateY(-.033*transfer)
 b.rig.Spine.rotateZ(.023*transfer)
 b.chest.rotateX(clamp(-a.pitch,-.54,.54)+a.kick+.016*sprintMix*sample259(b.gait257,11));''')
 P(dst).write_text(s)
subprocess.run(['node','pwa.cjs'],check=True)
