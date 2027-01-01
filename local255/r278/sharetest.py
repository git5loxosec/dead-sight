import sys
sys.argv.append('2')
exec(open('test.py').read().split('with sync_playwright')[0])
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 ctx=b.new_context(permissions=['clipboard-read','clipboard-write'],has_touch=True,service_workers='block')
 p=ctx.new_page()
 for n,width,height in [(1,390,844),(2,740,360),(0,360,640)]:
  p.set_viewport_size(dict(width=width,height=height))
  p.goto('http://127.0.0.1:'+str(http.server_port)+'/'+('?map='+str(n) if n else ''),timeout=120000)
  p.wait_for_function('document.querySelector("#mapLabel").textContent==="RESIDENCIA 02"',polling=250)
  assert 'map=' not in p.url and p.locator('#maps').count()==0
  url='https://git5loxosec.github.io/dead-sight/'
  btn=p.locator('#copyGame')
  print(width,btn.bounding_box())
  btn.tap(timeout=20000)
  p.wait_for_function('document.querySelector("#copyGame span").textContent==="Copiado"',timeout=15000)
  assert p.evaluate('navigator.clipboard.readText()')==url
  p.evaluate('()=>{navigator.clipboard.writeText=async()=>{throw Error()}}')
  btn.tap()
  assert p.locator('#manualLink').input_value()==url
  assert p.evaluate('manualLink.selectionEnd-manualLink.selectionStart')==len(url)
  print(url,'OK')
 b.close()
