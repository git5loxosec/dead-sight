import numpy as np,json
from scipy import ndimage as nd
g=np.load('grid.npz');w=g['wall'].copy();f=g['furn']
Z,X=(np.mgrid[:280,:280]-140)/10
# x,z, half sizes in metres
cuts=[(1.2,2.3,.81,.43),(.42,-.7,.8,.44),(-8.4,6.2,.43,.77),(-1.9,5.6,.43,.77),(-5.6,2.3,.8,.38),(-8.4,.4,.4,.76),(-6.6,-.7,.8,.4),(-2.95,-2.2,.42,.75),(-4,-5.7,.42,.74),(2.8,-2.1,.43,.78),(7.1,-2.35,.42,.8),(2.8,-10.6,.45,.8),(-1.3,-8.3,.75,.42),(1.7,-8.3,.65,.42),(3.45,6.0,.44,.74),(-8.4,9.85,.4,.68)]
for x,z,a,b in cuts:w[(abs(X-x)<a)&(abs(Z-z)<b)]=False
# Exclude areas beyond the exterior footprint.
outside=(X< -11.8)|(X>11.4)|(Z< -12.9)|(Z>12.8)|((X< -4)&(Z< -6.9))|((X>8.5)&(Z>1.2))|((X>3.6)&(Z>8.2))
w|=outside
m=w|f
walk=nd.distance_transform_edt(~m)>3.2
lab,n=nd.label(walk);reg=np.bincount(lab.ravel());print(sorted(reg,reverse=True)[:12])
walk=lab==reg[1:].argmax()+1
def rects(m):
 a=m.copy();out=[]
 for j,i in zip(*np.where(a)):
  if not a[j,i]:continue
  k=i
  while k<280 and a[j,k]:k+=1
  l=j
  while l<280 and a[l,i:k].all():l+=1
  out.append([(i-140.5)/10,0,(j-140.5)/10,(k-140.5)/10,2.46,(l-140.5)/10,0]);a[j:l,i:k]=0
 return out
boxes=rects(w&~nd.binary_erosion(outside,iterations=1))+g['items'].round(3).tolist()
print('boxes',len(boxes))
np.savez('plan',walk=walk,w=w,f=f,boxes=boxes,cuts=cuts)
from PIL import Image
im=np.zeros((280,280,3),dtype='uint8');im[~m]=[205,153,130];im[walk]=245;im[f]=[125,82,33]
for i in range(40,260,50):im[i,::3]=im[::3,i]=[135,180,195]
Image.fromarray(im).resize((560,560),0).save('plan.png')
