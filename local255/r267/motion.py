s=open('test.py').read().split(' for label,code')[0].replace(" p.goto(",''' p.add_init_script("""window.Worker=class extends Worker{constructor(...a){super(...a);this.onerror=e=>console.error('worker '+e.message+' '+e.lineno)}};window.bytes267=[]""")
 p.on('response',lambda r:print(r.status,r.url[:90]) if 'basis' in r.url else None)
 p.goto(''').replace(" p.wait_for_function",''' p.wait_for_timeout(4000)
 print(p.locator('#start').inner_text())
 p.wait_for_function''')
exec(s+"""
 print(run('''$('start').click();update(.016,performance.now());let a=game.actors[1],b=bots[1],checks=0;const formats=new Set();S.traverse(o=>{if(o.material?.map?.isCompressedTexture)formats.add(o.material.map)});const bytes=[...formats].map(t=>[t.format,t.mipmaps.reduce((s,l)=>s+l.data.byteLength,0)])
 for(let hz of [30,60,90,120]){
  reset259(p);let actor={...p}
  for(let i=0;i<250;i++){
   const t=i/250,v=3*Math.sin(6.28*t)
   a.x=C.position.x+.51*Math.sin(t*6.28);a.z=C.position.z-2.2;a.yaw=t*6.28;a.vx=v;a.vz=-2;a.travel+=Math.hypot(v,2)/hz
   mobileShade.count=0;showActor(a,1/hz);actor.travel+=Math.abs(v)/hz;actor.vx=v
   let m=drive259(actor,1/hz,i>175?1:0)
   if(!Number.isFinite(m.x+m.pitch+m.roll+m.y))throw Error('invalid bodycam')
   if(b.o.visible){for(let side of ['Left','Right'])if(!Number.isFinite(b.rig[side+'Foot'].getWorldPosition(new V()).length()))throw Error('invalid boot');checks++}
  }
 }
 return [checks,bytes]'''))
 b.close()
""")
