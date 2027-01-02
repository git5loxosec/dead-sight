from pathlib import Path
from playwright.sync_api import sync_playwright
import json
src=Path('dist/game.js').read_text()
code=src[src.index('const curve259='):src.index('const head259=')]+src[src.index('let ac,noise,master'):src.index('const burst=new T.PointLight')]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 p=b.new_page()
 r=p.evaluate("""async code=>{
 const result=[]
 for(let j=0;j<500;j++){
 const ctx=new OfflineAudioContext(2,8000,16000)
 const seed=j*2311+1
 let f=new Function('ac269','seed','mode',`
 const AudioContext=function(){return ac269}, cfg={volume:100},secondMap=true,clamp=(a,b,c)=>Math.max(b,Math.min(a,c))
 const decode=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0))
 const Math=Object.create(globalThis.Math);Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
 `+code.replace('ac.resume().catch(()=>{})','')+`
 audio()
 if(mode===0){sound(3700,.19,.49,.12);sound(240,.4,1.12,.12);sound(1230,.54,.126,-.1)}
 if(mode===1)sound(2850,.058,.15,.16)
 if(mode===2||mode===3){let s=ac.createBufferSource(),v=ac.createGain(),pan=ac.createStereoPanner();s.buffer=bank259[seed%3>>>0]||bank259[1];v.gain.value=.21;pan.pan.value=mode===2?-.13:.13;s.connect(v).connect(pan).connect(master);pan.connect(echo259.tap);s.start()}
 if(mode===4)sound(2400,.18,.31,-.2)
 `)
 f(ctx,seed,j%5)
 const buf=await ctx.startRendering()
 let peak=0,sums=[0,0]
 for(let ch=0;ch<2;ch++)for(let v of buf.getChannelData(ch)){peak=Math.max(peak,Math.abs(v));sums[ch]+=v*v}
 if(!(peak>0&&peak<1))throw Error('peak '+peak)
 result.push([j,j%5,peak,...sums])
 }
 return result
}""",code)
 print(len(r),max(t[2] for t in r));json.dump(r,open('audio.json','w'))
 b.close()
