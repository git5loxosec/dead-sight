import json,csv
from pathlib import Path
s=open('test.py').read().split(' for label,code')[0]
s=s.replace(" p.goto(",''' p.route("**/game.js*",lambda route:route.fulfill(content_type="application/javascript",body=Path("dist/game.js").read_text().replace("const mats=spec.map","const mats=window.testMats=spec.map")))
 p.goto(''')
exec(s+"""
 print(run(Path('optimize.js').read_text()))

 head="iteration cost best lens detail shadow highlight damping heel finish exposure rollGain recovery brake energy lag variation".split()
 pool=[]
 prior=list(csv.reader(open("iterations.csv")))[1:] if Path("iterations.csv").exists() else []
 start=len(prior)
 assert start%1000==0
 for i in range(0,start,1000):
  pool.extend(sorted([list(map(float,row)) for row in prior[i:i+1000]],key=lambda a:a[1])[:2])
 if start:run("return resume272("+str(start)+","+prior[-1][2]+")")
 with open("iterations.csv","a") as f:
  w=csv.writer(f)
  if not start:w.writerow(head)
  for i in range(start,100000,1000):
   rows=run("return batch272("+str(i)+")")
   w.writerows(rows);f.flush()
   pool.extend(sorted(rows,key=lambda r:r[1])[:2]);print(i+1000,rows[-1][2],flush=True)
 pool.append([0,0,0]+json.loads(Path("../r275/best.json").read_text())+[2.24,17])
 final=run("return rank272("+json.dumps(pool)+")")
 Path("rank.json").write_text(json.dumps(sorted(final,key=lambda r:r[1])))
 print("rank",min(final,key=lambda r:r[1])[:10]);b.close()
"""
)
