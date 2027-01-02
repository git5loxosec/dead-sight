from read import *
import numpy as np,base64
from PIL import Image,ImageDraw
s=(old/'game.js').read_text()
boxes=json.loads(s.split('solids.push(...')[1].split(',[-14,-.22')[0])
floor=np.unpackbits(np.frombuffer(base64.b64decode(s.split("decode('")[1].split("'")[0]),'u1')).reshape(280,280)
def plot(f,b,name):
 im=Image.fromarray((f*170+75).astype('uint8')).convert('RGB').resize((700,700),0);d=ImageDraw.Draw(im)
 for i,(x,y,z,X,Y,Z,k) in enumerate(b):
  if y>1.5:continue
  d.rectangle([(x+14)*25,(z+14)*25,(X+14)*25,(Z+14)*25],fill='brown' if k else 'black')
 for j in range(-12,14,2):
  d.text((350+j*25,6),str(j));d.text((5,350+j*25),str(j))
 for x,z in [[-.5,5],[.5,1],[4,0],[4,-4],[6,-6],[7,-10],[-5,-5],[-10,1],[0,10]]:
  d.ellipse((347+x*25,347+z*25,353+x*25,353+z*25),fill='blue')
 im.save(name+'.png')
if __name__=='__main__':print(len(boxes),floor.sum());plot(floor,boxes,'plan')
