from playwright.sync_api import sync_playwright
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
import threading,sys,os,base64
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def __init__(self,*a,**kw):super().__init__(*a,directory='dist',**kw)
http=ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=http.serve_forever,daemon=True).start()
n=sys.argv[1];errors=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=b.new_page(viewport=dict(width=740,height=360),has_touch=True,is_mobile=True,service_workers='block')
 p.on('pageerror',lambda e:print('ERROR',str(e)[:500],e.stack[:340]))
 p.on('console',lambda m:print(m.text[:600]) if m.type=='error' else None)
 p.add_init_script('window.requestAnimationFrame=()=>0;let seedTest=7;Math.random=()=>((seedTest=Math.imul(seedTest,1664525)+1013904223)>>>0)/4294967296')
 p.goto('http://127.0.0.1:'+str(http.server_port)+'/?map='+n,timeout=150000)
 p.wait_for_function('!document.querySelector("#start").disabled',polling=250,timeout=100000)
 print('READY',p.locator('#mapLabel').inner_text(),p.locator('#start').bounding_box())
 def run(code):return p.evaluate("()=>{"+code+"}")
 print(run('cfg.quality=0;qualityMode();R.info.autoReset=false;return nodes.length'))
 for label,code in [('start',"""$('start').click();update(.016,performance.now());"""),('kitchen','C.position.set(7.65,1.56,-4.8);C.lookAt(10.1,1,-2)'),('desk','C.position.set(-1,1.6,-9.5);C.lookAt(-3.2,1,-10.55)'),('bed','C.position.set(-3.4,1.5,4);C.lookAt(-5.5,.82,6.3)'),('living','C.position.set(-3.53,1.38,9.13);C.lookAt(-6.56,.84,10.97);'),('low','cfg.quality=1;qualityMode();')]:
  run(code)
  v=run("""R.info.reset();draw();const data=R.domElement.toDataURL();return [{...R.info.render,...R.info.memory,err:R.getContext().getError()},data]""")
  print(label,v[0]);assert v[0]['err']==0
  open(n+label+'.png','wb').write(base64.b64decode(v[1].split(',')[1]))
  if label=='start':print('warm',run("""const t=[];for(let i=0;i<3;i++){let a=performance.now();draw();R.getContext().readPixels(1,1,1,1,6408,5121,new Uint8Array(4));t.push(performance.now()-a)}return t"""))
 b.close()
