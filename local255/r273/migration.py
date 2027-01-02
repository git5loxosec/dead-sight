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
  return str((Path('dist') if self.server.new else Path('../r272/dist'))/name)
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
 assert page.evaluate(rev)=='272'
 page.evaluate('window.active=true;window.marker=true;window.changed=false;navigator.serviceWorker.addEventListener("controllerchange",()=>window.changed=true)')
 http.new=True
 page.wait_for_timeout(1500)
 page.evaluate("window.dispatchEvent(new Event('online'))")
 page.wait_for_function("window.changed",timeout=45000)
 assert page.evaluate('window.marker') and page.evaluate(rev)=='272'
 print('272 active, update downloaded',sorted(http.downloads))
 assert http.downloads=={'index.html','load.js','game.js','residencia02.ds'}
 page.evaluate("active=false;document.getElementById('exit').hidden=false;document.getElementById('exit').hidden=true")
 page.wait_for_function(rev+"==='273'",timeout=15000)
 ctx.set_offline(True);page.reload()
 page.locator("#maps button").last.click();page.wait_for_url("**/*map=2");assert page.locator("#mapLabel").inner_text()=="RESIDENCIA 02"
 page.locator("#maps button").first.click();page.wait_for_url("**/*map=1");assert page.locator("#mapLabel").inner_text()=="RESIDENCIA 01"
 assert page.evaluate(rev)=='273'
 assert page.locator('.credit').inner_text().startswith('Rev. 273')
 print('273 offline',page.evaluate("async()=> (await (await caches.open((await caches.keys()).find(k=>k.startsWith('dead-sight-')))).keys()).length"))
 b.close()
http.shutdown()
