s=open('test.py').read().split(' for label,code')[0]
exec(s+"""
 print(run('''$('start').click();update(.016,performance.now());return [C.fov,live]'''))
 for k in ('on','off','eco','ads'):
  print(k,run('''let mode="'''+k+'''";if(mode==='off'||mode==='eco')switchLamp()
   if(mode==='eco'){cfg.quality=1;qualityMode()}
   zoom=mode==='ads';for(let i=0;i<22;i++)update(1/60,performance.now())
   draw();let r=$('lamp269').getBoundingClientRect();return [C.fov,lampOn,beam269.intensity,r.x,r.y,document.elementFromPoint(r.x+21,r.y+21).id]'''))
  p.screenshot(path='hud'+k+'.png')
 b.close()
""")
