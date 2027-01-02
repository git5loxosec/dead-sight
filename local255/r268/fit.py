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
def metric(hold,r2,sole):
 w=(1-smooth((t-hold)/(.30-hold)))*(1-smooth((dx*dx+dz*dz)/r2))**(1 if hold==0 else 2)*(1-smooth((h-sole)/(.037-sole)))
 speed=np.hypot(np.diff(x+w*dx),np.diff(z+w*dz))/dt[1:]
 planted=(h[1:]<.015)&(h[:-1]<.015)&(t[1:]>0)&(t[1:]<.082)
 use=(j[1:]<=15)&planted
 release=(t[:-1]>0)&(j[1:]==j[:-1])&(j[1:]<=15)
 peak=np.percentile(speed[release],95)
 cost=speed[use].mean()+.13*peak+.12*np.mean(np.abs(np.diff(speed))[use[1:]])+np.mean(w*np.hypot(dx,dz))
 return cost,speed[use].mean(),speed[(j[1:]>15)&planted].mean(),peak
base=metric(0,.052,0)
print('initial',base)
trials=[(a,b,c,*metric(a,b,c)) for a in np.linspace(.003,.066,10) for b in np.linspace(.065,.12,10) for c in np.linspace(.001,.013,10)]
with open('motion.csv','w') as f:
 w=csv.writer(f);w.writerow(['hold','radius2','sole','cost','train','validation','p95_release']);w.writerows(trials)
best=min((r for r in trials if r[-1]<=base[-1]),key=lambda r:r[3]);print('selected',best)
json.dump(best[:3],open('fit.json','w'))
