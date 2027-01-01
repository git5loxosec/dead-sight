from pathlib import Path
import json
s=open('test.py').read().split(' for label,code')[0].replace(" p.goto(",''' p.route("**/game.js*",lambda r:r.fulfill(content_type='application/javascript',body=Path("dist/game.js").read_text().replace("const marker=side+'Lock267'","if(window.rec&&a.id===1)rec.push([sampleId,side,pivot.x,pivot.z,lift,b.poseDt]);const marker=side+'Lock267'")))
 p.goto(''')
exec(s+"""
 result=run('''$('start').click();update(.016,performance.now());let a=game.actors[1],b=bots[1];window.rec=[];window.sampleId=0
 for(let hz of [30,60,90,120])for(let [vx,vz] of [[0,-2],[1.6,-1.6],[-2,0],[0,1.6],[0,-4.8]]){
  sampleId++;a.yaw=0;a.vx=vx;a.vz=vz
  for(let i=0;i<hz*1.5;i++){
   let t=i/hz-.75;a.x=C.position.x+vx*t;a.z=C.position.z-4.3+vz*t;a.travel+=Math.hypot(vx,vz)/hz
   mobileShade.count=0;showActor(a,1/hz)
  }
 }
 return rec''')
 print(len(result));json.dump(result,open('feet.json','w'))
 b.close()
""")
