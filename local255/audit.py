from pathlib import Path
from csv import DictReader
from collections import defaultdict
groups=defaultdict(list)
for r in DictReader(open('trace.csv')):
 groups[r['map']].append(r)
assert len(groups)==5
for k,rows in groups.items():
 assert len(rows)==len(set((r['fx'],r['fy']) for r in rows))==1000
 prev=float(rows[0]['mse_before'])
 for r in rows:
  assert prev==float(r['mse_before'])>float(r['mse_after'])
  prev=float(r['mse_after'])
 print(k,round(100*(1-prev/float(rows[0]['mse_before'])),2))
assert all(Path(k+'.raw').stat().st_size==192**2 for k in groups)
print('bytes added',Path('game.js').stat().st_size-Path('../release/dist/game.js').stat().st_size)
for key in ('relief255','grain255','slab255','puff255'):
 assert Path('game.js').read_text().count(key)==Path('DEAD-SIGHT-0.5.html').read_text().count(key)
