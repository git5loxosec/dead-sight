import numpy as np
from pathlib import Path
import hashlib,json
rows=np.loadtxt('passes.csv',delimiter=',',skiprows=1)
assert rows.shape==(5001,10) and np.array_equal(rows[:,0],np.arange(5001))
assert np.isfinite(rows).all() and (rows>=0).all()
assert (np.diff(rows[:,1:],axis=0)<0).all()
d=Path('dist')
expected=json.loads((d/'sw.js').read_text().split('const files=')[1].split(',prefix=')[0])
assert all(hashlib.sha256((d/k).read_bytes()).hexdigest()==v for k,v in expected.items())
print('5000 x 9 OK, assets:',len(expected))
