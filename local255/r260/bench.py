from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,base64,json
version=sys.argv[1]
errors=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=b.new_page(viewport=dict(width=512,height=288),has_touch=True,is_mobile=True)
 p.on('pageerror',lambda e:errors.append(str(e)[:700]))
 p.on('console',lambda m:errors.append(m.text[:1000]) if m.type=='error' else None)
 p.add_init_script('window.requestAnimationFrame=()=>0;let seedTest=7;Math.random=()=>((seedTest=Math.imul(seedTest,1664525)+1013904223)>>>0)/4294967296')
 p.goto((Path('../r'+version)/'DEAD-SIGHT-0.5.html').resolve().as_uri(),timeout=150000)
 try:p.wait_for_function('!document.querySelector("#start").disabled',polling=250,timeout=120000)
 except:print(errors);raise
 def run(code):
  v=p.evaluate("()=>{"+code+"}")
  if errors:print(errors[:2]);raise RuntimeError()
  return v
 print(run("cfg.quality=0;qualityMode();R.info.autoReset=false;return [touch,R.domElement.width,R.domElement.height,view.environment?.type]"))
 for label,code in [('indoor',"""$('start').click();update(.016,performance.now());"""),('yard','C.position.set(5.4,1.54,2.6);C.rotation.set(-.23,-.54,0,"YXZ");'),('low','cfg.quality=1;qualityMode();'),('portrait','cfg.quality=2;qualityMode();p.cycle=2.03;p.reload=1.18;arms(.016,0);muzzlePulse();fx(.016);')]:
  if version=='256' and label=='portrait':continue
  run(code)
  v=run("""R.info.reset();draw();const data=R.domElement.toDataURL();return [{...R.info.render,...R.info.memory,err:R.getContext().getError()},data]""")
  print(label,v[0]);assert v[0]['err']==0
  Path(version+label+'.png').write_bytes(base64.b64decode(v[1].split(',')[1]))
  if label=='yard':
   print('warm',run("""const t=[];for(let i=0;i<3;i++){let a=performance.now();draw();R.getContext().readPixels(1,1,1,1,6408,5121,new Uint8Array(4));t.push(performance.now()-a)}return t"""))
 print(run("""let count=0;for(const cycle of [1.55,2.03])for(let fps of [30,60,120])for(let i=0;i<=Math.ceil(fps*cycle);i++){
 p.cycle=cycle;p.reload=Math.max(0,cycle-i/fps);arms(1/fps,0);let v=exchange(p)
 if(v.pull>0&&support.palm.position.clone().sub(new V(-.034,-.162,-.535)).addScaledVector(magDelta,-v.pull).addScaledVector(arcDS,-v.arc).length()>.0001)throw Error('grip');count++}return count"""))
 b.close()
