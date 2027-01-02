from geometry import *
from scipy.ndimage import label
import csv
# Select furniture placements with open approaches to doorways, usable bedside space and safe spawn radii.
groups={52:(167,168),65:(193,194),70:(203,208),63:(187,188),56:(176,177),51:(166,167),71:(208,209)}
ranges=np.array([[-6.88,-5.6,5.32,5.60],[6.45,6.59,-4.84,-4.32],[3.17,3.38,-12.2,-12.03],[5.12,5.34,1.25,1.68],[-3.6,-2.75,5.75,6.02],[2.04,2.62,8.99,9.33],[6.2,7.45,-12.23,-11.92]])
anchors=np.array([[-6.4,5.54],[6.57,-4.59],[3.19,-12.16],[4.7,1.66],[-3.11,5.96],[2.49,9.14],[6.48,-12.14]])
idx=[v[0] for v in groups.values()]
rect=np.array(boxes)[idx][:,[0,2,3,5]]
mid=(rect[:,:2]+rect[:,2:])/2;half=(rect[:,2:]-rect[:,:2])/2
fixed=np.minimum.reduce([gap(b) for i,b in enumerate(boxes) if b[-1] and i not in [k for start,end in groups.values() for k in range(start,end)]])
def area(f):
 l,_=label(f);return l==l[245,140]
basewalk=area((arch>.285)&(fixed>.32))
points=np.array([[0,10.5],[-1.5,11],[1.5,11],[6,-11],[7.5,-11],[9,-11],[2.75,-10.55],[7,-6.63],[-8.25,6.13],[-2,5.45],[3.42,5.45],[4.55,-6.45],[5.6,2.55],[3.52,-10.6],[-7.58,5.92]])
def layout(p):
 mask=basewalk.copy()
 for (x,z),(w,h) in zip(p,half):
  a=np.s_[round(10*z)+123:round(10*z)+158,round(10*x)+126:round(10*x)+155]
  mask[a]&=np.maximum(abs(X[a]-x)-w,0)**2+np.maximum(abs(Z[a]-z)-h,0)**2>.32**2
 return area(mask)
def score(p):
 f=layout(p)
 d=np.linalg.norm(np.maximum(abs(points[:,None,:]-p)-half,0),axis=2).min(1)
 if min(d)<.42:return -1e6
 return f.sum()/100+np.minimum(d,1.16).sum()*3-1.6*np.linalg.norm(p-anchors,axis=1).sum()
if __name__=='__main__':
 rng=np.random.default_rng(265);best=-1e9
 with open('layouts.csv','w') as log:
  out=csv.writer(log);out.writerow(['trial','score','best']+[str(k)+axis for k in groups for axis in ['x','z']])
  for j in range(1000):
   p=rng.uniform(ranges[:,::2],ranges[:,1::2]) if j<250 else np.clip(winner+rng.normal(size=mid.shape)*(.12*(1000-j)/750+.003),ranges[:,::2],ranges[:,1::2])
   value=score(p)
   if value>best:best=value;winner=p
   out.writerow([j+1,value,best,*p.flatten()])
 print(score(mid),best,winner)
 np.save('winner',winner)
