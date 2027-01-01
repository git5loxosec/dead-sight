from PIL import Image
import numpy as np
from pathlib import Path
for name in ['2start','2desk','2bed','2living','2kitchen','2low','hudon','hudoff','hudeco','hudads']:
 out=[]
 for root in ('../r276','.'):
  im=np.asarray(Image.open(Path(root,name+'.png')).convert('L'),float)
  y,x=im.shape
  im=im[y//10:-y//10,x//10:-x//10]
  out.append([round(v,3) for v in (im.mean(),100*(im<10).mean(),100*(im>242).mean(),np.mean(np.minimum(18,abs(np.diff(im)))))])
 print(name,out)
