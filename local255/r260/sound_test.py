from playwright.sync_api import sync_playwright
from pathlib import Path
s=Path('dist/game.js').read_text()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 p=b.new_page()
 code="""async wood=>{
 const ac=new OfflineAudioContext(2,24000,24000),master=ac.createGain(),noise=ac.createBuffer(1,72000,24000)
 master.connect(ac.destination)
 const decode=x=>Uint8Array.from(atob(x),c=>c.charCodeAt(0)),clamp=(x,l,h)=>Math.min(h,Math.max(l,x))
 """+s[s.index('const curve259='):s.index('const head259=')]+s[s.index('let bank259='):s.index('function audio()')]+"""
 contacts259()
 ac.onstatechange=()=>{}
 const suspended=ac.suspend(.1)
 const final=ac.startRendering()
 await suspended
 const resume=ac.resume()
 await resume
 step259({x:0,z:wood?6:0,up:false,sprint:false,slow:false,duck:0},true)
 const rendered=await final
 return [0,1].map(k=>{let peak=0,sq=0;for(let a of rendered.getChannelData(k)){peak=Math.max(peak,Math.abs(a));sq+=a*a}return [peak,sq]})
}"""
 for wood in (True,False):
  levels=p.evaluate(code,wood)
  print('wood' if wood else 'gravel',levels)
  assert 0<levels[0][0]<levels[1][0]<1
 b.close()
