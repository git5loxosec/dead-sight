from pathlib import Path
src=Path('test.py').read_text().split(' print(run(\'cfg.quality')[0]
src=src.replace("'--no-sandbox'","'--autoplay-policy=user-gesture-required','--no-sandbox'")
exec(src+"""
 p.locator('#start').tap()
 p.wait_for_function("ac && ac.state==='running'",polling=100,timeout=5000)
 run("window.meter=ac.createAnalyser();limiter.connect(meter)")
 def audible():
  p.wait_for_function("ac.state==='running'",polling=50,timeout=4000)
  t=run("return ac.currentTime")
  p.wait_for_function("t=>ac.currentTime>t+.1",arg=t,polling=50,timeout=4000)
  p.wait_for_function("()=>{const d=new Float32Array(2048);meter.getFloatTimeDomainData(d);return d.some(x=>Math.abs(x)>.000001)}",polling=80,timeout=5000)
  print(run("return [game.round,live,ac.state,ac.currentTime,master.gain.value]"))
 audible()
 run("return ac.suspend()")
 p.touchscreen.tap(350,180)
 audible()
 run("pauseGame()")
 p.wait_for_function("ac.state==='suspended'",polling=100)
 p.locator('#start').tap()
 audible()
 b.close()
""")
