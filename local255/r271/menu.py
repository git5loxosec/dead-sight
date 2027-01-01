s=open('test.py').read().split(' for label,code')[0]
exec(s+"""
 for w,h in [(740,360),(393,852)]:
  p.set_viewport_size(dict(width=w,height=h))
  print(run('resize();lobby();draw();let bb=new T.Box3().setFromObject(portrait.weapon,true);return [C.position,bb.min,bb.max]'))
  p.screenshot(path='menu'+str(w)+'.png')
 b.close()
""")
