import json,csv
from pathlib import Path
s=open('test.py').read().split(' for label,code')[0]
s=s.replace(" p.goto(",''' p.route("**/game.js*",lambda route:route.fulfill(content_type="application/javascript",body=Path("dist/game.js").read_text().replace("const mats=spec.map","const mats=window.testMats=spec.map")))
 p.goto(''')
exec(s+"""
 print(run(Path('optimize.js').read_text()))
 with open('iterations.csv','w') as f:
  w=csv.writer(f);w.writerow(['iteration','cost','best','lens','detail','shadow','highlight','damping','heel','finish','energy','lag','variation']+[room+'_'+stat for room in ['hall','kitchen','living','bed'] for stat in ['mean','dark','bright','mid','edge']])
  for i in range(0,1000,25):
   best,rows=run('return test270('+str(i)+')')
   w.writerows(rows);f.flush();print(i+25,rows[-1][2],flush=True)
 Path('best.json').write_text(json.dumps(best));print(best);b.close()
""")
