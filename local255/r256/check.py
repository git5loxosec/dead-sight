from playwright.sync_api import sync_playwright
from pathlib import Path
import base64
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=b.new_page(viewport=dict(width=560,height=315),has_touch=True)
 p.on('pageerror',lambda e: print('ERROR',e))
 p.on('console',lambda m: print('error',m.text[:800]) if m.type=='error' else None)
 p.add_init_script('window.requestAnimationFrame=()=>0')
 p.goto(Path('DEAD-SIGHT-0.5.html').resolve().as_uri(),timeout=180000)
 p.wait_for_function('!document.querySelector("#start").disabled',polling=300,timeout=120000)
 print(p.evaluate('()=>S.children.filter(o=>o.material?.userData.scan).map(o=>[o.material.userData.scan,o.material.map.image?.width,o.material.normalMap.image?.width,o.material.roughnessMap.image?.width])'))
 for n,code in [('menu','cfg.quality=2;'),('game',"$('start').click();update(.016,performance.now());"),('reload','resetFX();cfg.quality=1;p.cycle=2.03;p.reload=1.18;arms(.016,0);')]:
  d=p.evaluate('()=>{'+code+'draw();return [R.getContext().getError(),R.domElement.toDataURL()]}')
  print(n,d[0]);assert d[0]==0
  Path(n+'256.png').write_bytes(base64.b64decode(d[1].split(',')[1]))
 print(p.evaluate("""()=>{let count=0;for(const cycle of [1.55,2.03])for(let fps of [30,60,120])for(let i=0;i<=Math.ceil(fps*cycle);i++){
 p.cycle=cycle;p.reload=Math.max(0,cycle-i/fps);arms(1/fps,0);let v=exchange(p)
 if(v.pull>0&&support.palm.position.clone().sub(new V(-.034,-.162,-.535)).addScaledVector(magDelta,-v.pull).addScaledVector(arcDS,-v.arc).length()>.0001)throw Error('grip');count++}return count}"""))
 b.close()
