import json,numpy as np,csv
data=json.load(open('feet.json'))
v=[]
for j in range(1,21):
 for side in ('Left','Right'):
  rows=[r[2:] for r in data if r[:2]==[j,side]]
  lock=None
  for x,z,h,dt in rows:
   if h>=.037:lock=None
   elif lock is None:lock=(x,z);t=0
   else:t+=dt
   v.append((j,x,z,h,dt,0 if lock is None else lock[0]-x,0 if lock is None else lock[1]-z,0 if not lock else t))
j,x,z,h,dt,dx,dz,t=np.array(v).T
def smooth(x):
 u=np.clip(x,0,1);return u*u*(3-2*u)
def metric(time,r2):
 w=(1-smooth(t/time))*(1-smooth((dx*dx+dz*dz)/r2))*(1-smooth(h/.037))
 speed=np.hypot(np.diff(x+w*dx),np.diff(z+w*dz))/dt[1:]
 planted=(h[1:]<.015)&(h[:-1]<.015)&(t[1:]>0)&(t[1:]<.082)
 # Penalise abrupt releases and excessive reach.
 use=(j[1:]<=15)&planted
 cost=speed[use].mean()+.07*np.mean(np.abs(np.diff(speed))[use[1:]])+np.mean(w*np.hypot(dx,dz))
 return cost,speed[use].mean(),speed[(j[1:]>15)&planted].mean()
print('initial',metric(.21,.039))
trials=[(a,b,*metric(a,b)) for a in np.linspace(.145,.3,25) for b in np.linspace(.014,.052,40)]
with open('motion.csv','w') as f:
 w=csv.writer(f);w.writerow(['release','radius2','cost','train','validation']);w.writerows(trials)
best=min(trials,key=lambda r:r[2]);print('selected',best)
json.dump(best[:2],open('fit.json','w'))
