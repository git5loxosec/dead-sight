from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
import threading,hashlib
class Handler(SimpleHTTPRequestHandler):
 def send_head(self):
  if "If-Modified-Since" in self.headers:del self.headers["If-Modified-Since"]
  return super().send_head()
 def translate_path(self,path):
  name=path.split('?')[0].removeprefix('/dead-sight/') or 'index.html'
  assert '/' not in name and name not in ('.','..')
  if self.server.new and '?ds=' in path:self.server.downloads.add(name)
  return str((Path('dist') if self.server.new else Path('../r273/dist'))/name)
 def log_message(self,*args):pass
http=ThreadingHTTPServer(('127.0.0.1',0),Handler)
http.new=False;http.downloads=set()
threading.Thread(target=http.serve_forever,daemon=True).start()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-gpu','--disable-webgl'])
 ctx=b.new_context(viewport={'width':800,'height':370},has_touch=True)
 page=ctx.new_page()
 page.goto('http://127.0.0.1:'+str(http.server_port)+'/dead-sight/')
 page.wait_for_function('!!navigator.serviceWorker.controller',timeout=45000)
 rev="document.querySelector('meta[name=game-revision]').content"
 assert page.evaluate(rev)=='273'
 page.evaluate('window.active=true;window.marker=true;window.changed=false;navigator.serviceWorker.addEventListener("controllerchange",()=>window.changed=true)')
 http.new=True
 page.wait_for_timeout(1500)
 page.evaluate("window.dispatchEvent(new Event('online'))")
 page.wait_for_function("window.changed",timeout=45000)
 assert page.evaluate('window.marker') and page.evaluate(rev)=='273'
 print('273 active, update downloaded',sorted(http.downloads))
 assert http.downloads=={'index.html','load.js','game.js','manifest.webmanifest'}
 page.evaluate("active=false;document.getElementById('exit').hidden=false;document.getElementById('exit').hidden=true")
 page.wait_for_function(rev+"==='274'",timeout=15000)
 ctx.set_offline(True);page.reload()
 for suffix in ('?map=1','?map=2',''):
  page.goto('http://127.0.0.1:'+str(http.server_port)+'/dead-sight/'+suffix)
  assert page.locator('#mapLabel').inner_text()=='RESIDENCIA 02' and page.locator('#maps').count()==0
  assert 'map=' not in page.url
 keys=page.evaluate("caches.keys()")
 assert len(keys)==1 and keys[0].startswith('dead-sight-game-')
 assert not page.evaluate("async()=>!!(await caches.match('./house.glb'))")
 assert page.evaluate("async()=>!!(await caches.match('./residencia02.ds'))")
 assert page.evaluate(rev)=='274'
 assert page.locator('.credit').inner_text().startswith('Rev. 274')
 print('274 offline',page.evaluate("async()=> (await (await caches.open((await caches.keys()).find(k=>k.startsWith('dead-sight-')))).keys()).length"))
 b.close()
http.shutdown()
