from pathlib import Path
src=Path('test.py').read_text().split(' for label,code')[0]
src=src.replace(' p.goto(',''' p.add_init_script("Object.defineProperty(navigator,'deviceMemory',{get:()=>2});Object.defineProperty(navigator,'hardwareConcurrency',{get:()=>8})")
 p.goto(''')
exec(src+"""
 assert run('return small277&&adaptiveLow&&cap===640')
 run("$('settings').click()")
 assert 'Ligera' in p.locator('#qualityHint').inner_text()
 p.select_option('#quality','3')
 print('lite',run("return [cap,cfg.quality,motes.visible]"))
 assert run('return cfg.quality===3&&cap===640&&!motes.visible')
 run("$('done').click();$('start').click();update(.016,performance.now());adjustQuality(12);adjustQuality(12);draw()")
 print(run('return [cap,R.domElement.width,R.domElement.height,R.getContext().getError()]'))
 assert run('return cap===480&&screenScene.children[0].material===lite269')
 assert run('for(let i=0;i<18;i++)adjustQuality(60);return cap===640')
 b.close()
""")
