import numpy as np,json
from scipy import ndimage as ndi
t=np.load('shell.npy');t[:,:,1]=9.6-t[:,:,1]
N=280
def slice_at(h):
 m=np.zeros((N,N),bool);a=t[(t[:,:,2].min(1)<h)&(t[:,:,2].max(1)>h)]
 b=np.roll(a,-1,axis=1);mask=(a[:,:,2]<h)!=(b[:,:,2]<h)
 p=a[mask];q=b[mask]
 v=(p[:,:2]+(q-p)[:,:2]*((h-p[:,2])/(q[:,2]-p[:,2]))[:,None]).reshape(-1,2,2)
 for x,y in v:
  i,j=np.rint(np.linspace(x,y,2+int(abs(x-y).max()*18))*10+140).astype(int).T
  m[j.clip(0,279),i.clip(0,279)]=1
 return m
wall=ndi.binary_closing(slice_at(.47)|slice_at(1.42),np.ones((3,3)))
def report(m):
 lab,n=ndi.label(ndi.distance_transform_edt(~m)>3.1)
 print([(i,int(v)) for i,v in enumerate(np.bincount(lab.ravel())) if v>120])
 return lab
furn=np.zeros_like(wall);items=[]
for k,(tag,x,y,h,X,Y,H) in json.load(open('bounds.json')).items():
 if tag=='portable_cassette_player':continue
 z,Z=9.6-Y,9.6-y
 if H>.1:items.append([x,h-.01,z,X,H-.01,Z,1])
 if h<1.65:furn[round(z*10)+140:round(Z*10)+141,round(x*10)+140:round(X*10)+141]=1
lab=report(wall|furn)
np.savez('grid',wall=wall,furn=furn,lab=lab,items=items)
from PIL import Image
im=np.full((280,280,3),245,'uint8');im[wall]=0;im[furn]=[132,74,32]
for i in range(40,260,50):im[i,::3]=im[::3,i]=[135,180,195]
Image.fromarray(im).resize((560,560),0).save('grid.png')
