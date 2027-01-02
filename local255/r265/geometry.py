from plan import *
Z,X=np.mgrid[-140:140,-140:140]/10
def gap(b):
 x,y,z,u,v,w,k=b
 return np.hypot(np.maximum(0,np.maximum(x-X,X-u)),np.maximum(0,np.maximum(z-Z,Z-w)))
arch=np.minimum.reduce([gap(b) for b in boxes if b[1]<1.65 and not b[-1]])
fur=np.minimum.reduce([gap(b) for b in boxes if b[-1]])
if __name__=='__main__':
 for d in [.22,.26,.28,.29,.3,.31,.32,.34]:
  print(d,np.sum((arch<d)&(floor==1)),np.sum((fur<d)&(floor==1)),np.sum((arch>=d)&(fur>=d)&(floor==0)))
 for i,b in enumerate(boxes[:157]):
  if b[1]>0:print(i,b)
