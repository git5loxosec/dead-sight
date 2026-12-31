from playwright.sync_api import sync_playwright
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
import threading,os
os.chdir('dist')
class Handler(SimpleHTTPRequestHandler):
 def do_GET(self):
  if self.path=='/sw.js' and self.server.update:
   data=open('sw.js','rb').read().replace(b"version=prefix+",b"version=prefix+'test-'+")
   self.send_response(200);self.send_header('Content-Type','application/javascript');self.end_headers();self.wfile.write(data);return
  super().do_GET()
 def log_message(self,*args):pass
http=ThreadingHTTPServer(('127.0.0.1',0),Handler)
http.update=False
threading.Thread(target=http.serve_forever,daemon=True).start()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu','--disable-webgl'])
 ctx=b.new_context(viewport={'width':800,'height':370},has_touch=True)
 p=ctx.new_page()
 p.on('pageerror',lambda e:print('error',e))
 p.goto('http://127.0.0.1:'+str(http.server_port)+'/')
 p.wait_for_function('!!navigator.serviceWorker.controller',timeout=45000)
 print(p.evaluate("""async()=>[(await (await caches.open((await caches.keys())[0])).keys()).length,document.querySelector('#dsInstall').hidden,document.querySelector('link[rel=manifest]').href]"""))
 p.evaluate("window.active=true;window.marker=true")
 http.update=True
 p.evaluate("async()=>{await (await navigator.serviceWorker.ready).update()}")
 p.wait_for_function("async()=>(await caches.keys()).some(x=>x.includes('test-'))")
 p.wait_for_timeout(250)
 assert p.evaluate('window.marker===true')
 p.evaluate("active=false;document.getElementById('exit').hidden=false;document.getElementById('exit').hidden=true")
 p.wait_for_function("!window.marker",timeout=6000)
 print('update OK')
 ctx.set_offline(True);p.reload()
 print(p.evaluate("""async()=>[document.querySelector('meta[name=game-revision]').content,...await Promise.all(['game.js?v=260','house.glb','rifle.glb','operator.glb'].map(async k=>(await(await fetch(k)).blob()).size))]"""))
 b.close()
http.shutdown()
