import bpy,bmesh,math,random,json,csv
from mathutils import Vector
rng=random.Random(266)
# x,z centre and footprint for each functional cluster
zones=[(9.1,-2.85,1.04,2.19,.44,.64),(10.918,-2.15,.65,3.5,.06,.52),(-9,-6.54,2.1,.56,1.34,.07),(-3.21,-10.3,1,1.55,.11,1.1),(-5.11,6.36,.57,.51,.11,.06),(-10,-3.26,.56,.5,.05,.07),(9.65,-12.38,.57,.5,.06,.06),(-2.95,12.36,1.51,.53,.52,.05),(-11.28,9.6,.55,1.54,.05,.55),(7,7.68,1.6,.59,.4,.09)]
anchors=[(9.14,-2.85),(11,-2.15),(-9.52,-6.55),(-3.29,-10.5),(-5.14,6.35),(-10,-3.22),(9.64,-12.35),(-2.9,12.36),(-11.34,9.68),(6.94,7.72)]
paths=[(7.1,-2),(8,-2.1),(9.45,-4.55),(10.17,-2.1),(10.14,-.7),(-7.1,-5.45),(-10.9,-5.5),(-1.65,-10.45),(-2.1,11),(-4.5,5.72),(-9.15,9.65),(9,-11),(5.6,6.7)]
def score(p):
 d=[]
 for x,z in paths:
  d.append(min(math.hypot(max(0,abs(x-a)-r[2]/2),max(0,abs(z-b)-r[3]/2)) for (a,b),r in zip(p,zones)))
 aisle=p[1][0]-.325-p[0][0]-.52
 if min(d)<.43 or aisle<.89 or p[0][1]<-3.35 or p[0][1]>-2.17:return -100
 return sum(min(1.15,t) for t in d)-sum((Vector(a)-Vector(b)).length for a,b in zip(p,anchors))*.55+min(aisle,1.03)
best=-101
seen=set()
with open('layouts.csv','w') as f:
 w=csv.writer(f);w.writerow(['trial','score','best']+[str(i)+a for i in range(10) for a in 'xz'])
 for j in range(1000):
  p=[[round(max(r[k]-r[k+4],min(r[k]+r[k+4],(r[k]+rng.uniform(-1,1)*r[k+4]) if j<320 else winner[i][k]+rng.gauss(0,.12*(1000-j)/680))),3) for k in range(2)] for i,r in enumerate(zones)]
  while tuple(sum(p,[])) in seen:p[0][0]=round(p[0][0]+(.005 if p[0][0]<9.5 else -.005),3)
  seen.add(tuple(sum(p,[])))
  q=score(p)
  if q>best:best=q;winner=p
  w.writerow([j,q,best,*sum(p,[])])
print('layout',best,winner)
wood=(115,95,81);dark=(48,43,41);cream=(188,224,239);metal=(126,161,196);sage=(72,151,164);red=(116,53,37)
out={};solid=[]
def obj(x,y,z,w,h,d,col=wood,bevel=0,side=8):
 bm=bmesh.new()
 if not side:bmesh.ops.create_cube(bm,size=1)
 else:bmesh.ops.create_cone(bm,cap_ends=True,cap_tris=False,segments=side,radius1=.5,radius2=.5,depth=1)
 for v in bm.verts:
  a,b,c=v.co;v.co=(a*w,c*h,-b*d)
 if bevel and side==0 and bevel>=.008:bmesh.ops.bevel(bm,geom=list(bm.edges),offset=bevel,segments=1,affect='EDGES')
 bmesh.ops.triangulate(bm,faces=list(bm.faces));bm.normal_update()
 for f in bm.faces:
  n=f.normal;axis=max(range(3),key=lambda i:abs(n[i]))
  for v in f.verts:
   a,b,c=v.co;u,t=[(c,b),(a,c),(a,b)][axis]
   uv=[.665+.122*math.sin(u*2.2),.73+.105*math.sin(t*2.3)]
   if col in (metal,cream,sage,red):uv=[.685+.043*math.sin(6*u),.691+.044*math.sin(7*t)]
   out.setdefault(group,[]).append([[a+x,b+y,c+z],list(n),uv,col])
 bm.free()
def box(*args):obj(*args,side=0)
def block(x,z,w,d,h):solid.append([x-w/2,0,z-d/2,x+w/2,h,z+d/2,1])
def legs(x,z,w,d,h):
 for a in [-1,1]:
  for b in [-1,1]:box(x+a*(w/2-.052),h/2,z+b*(d/2-.052),.055,h,.055,dark)
def table(x,z,w,d,h):
 legs(x,z,w,d,h-.05);box(x,h-.033,z,w,.066,d,wood,.009)
def books(x,y,z):
 for i,col in enumerate([sage,cream,red]):
  box(x+.008*i,y+.023+.046*i,z,.246,.044,.163,col)
  box(x+.008*i,y+.023+.046*i,z,.248,.029,.155,cream)
def vase(x,y,z):
 obj(x,y+.093,z,.142,.186,.142,sage,.022,10);obj(x,y+.21,z,.071,.07,.071,cream,0,10)
def unit(x,z,w,d,h,side=1):
 box(x,h/2,z,w-.04,h-.082,d-.034,dark)
 box(x,h-.024,z,w,.048,d,wood,.008)
 for j in range(3):
  y=.065+(j+.5)*(h-.13)/3
  box(x,y,z+side*(d/2-.007),w-.065,(h-.13)/3-.012,.028,wood)
  box(x,y,z+side*(d/2+.019),.109,.015,.035,metal)
 block(x,z,w,d,h)
group=64
x,z=winner[0];table(x,z,1.04,1.36,.77);block(x,z,1.04,1.36,.77);vase(x,.77,z)
for a in [-1,1]:
 q=z+a*.84;table(x,q,.47,.46,.46);block(x,q,.47,.47,.46)
 box(x,.69,q+.205*a,.445,.449,.044,dark,.008)
 solid.append([x-.22,.46,q+.205*a-.025,x+.22,.92,q+.205*a+.025,1])
 obj(x,.785,z+a*.44,.28,.021,.28,cream,0,16)
x,z=winner[1];block(x,z,.65,3.5,.91)
box(x,.433,z,.57,.844,3.44,dark);box(x,.882,z,.65,.056,3.5,cream,.009)
for i in range(6):
 q=z+(i-2.5)*.572
 box(x-.29,.464,q,.04,.764,.552,sage,.006)
 box(x-.325,.766,q,.045,.02,.155,metal)
box(x,.921,z-.91,.51,.024,.91,dark)
for a in [-1,1]:
 for b in [-1,1]:obj(x+a*.127,.942,z-.91+b*.218,.194,.018,.194,metal)
box(x,.916,z+.62,.48,.018,.72,metal)
box(x,.927,z+.62,.412,.009,.648,dark)
obj(x+.245,1.065,z+.62,.036,.31,.036,metal);box(x+.145,1.212,z+.62,.233,.035,.034,metal)
obj(x+.039,1.179,z+.62,.036,.078,.036,metal)
group=58
x,z=winner[2];unit(x,z,2.1,.56,.88);vase(x-.62,.88,z);books(x+.53,.88,z)
group=70
x,z=winner[3];table(x-.178,z,.644,1.55,.765);block(x-.178,z,.644,1.55,.765);books(x-.2,.765,z-.44)
table(x+.344,z,.42,.47,.46);block(x+.344,z,.42,.47,.46)
box(x+.538,.68,z,.039,.46,.43,dark);solid.append([x+.512,.46,z-.22,x+.56,.91,z+.22,1])
for j in [4,5,6]:
 group={4:49,5:58,6:70}[j];x,z=winner[j];unit(x,z,.56,.5,.604,-1 if j==4 else 1)
 obj(x,.63,z,.164,.052,.164,dark);obj(x,.78,z,.032,.28,.032,metal);obj(x,.98,z,.286,.21,.286,cream,0,14)
group=49
x,z=winner[7];unit(x,z,1.51,.53,.83,-1);books(x-.4,.83,z);vase(x+.47,.83,z)
x,z=winner[8];table(x,z,.55,1.54,.495);block(x,z,.55,1.54,.495)
group=64
x,z=winner[9];unit(x,z,1.6,.59,.81,-1);books(x+.34,.81,z)
for group,x,z in [(49,-6.18,10.41),(64,6.33,3.51)]:books(x,.522,z)
# Timber casings on existing openings. Keep the original clear widths.
for group,x,z,w in [(49,-.3,8.25,3.3),(58,.45,-.7,1.6),(70,9.2,-8.25,1.3)]:
 for a in [-1,1]:box(x+a*(w/2+.046),1.05,z,.091,2.1,.244,dark,.005)
 box(x,2.15,z,w+.188,.102,.244,dark,.005)
group=70
x,z=winner[3]
box(-3.806,1.575,z,.276,.048,1.48,wood)
for t in [-.55,.55]:box(-3.91,1.46,z+t,.056,.21,.054,dark)
for i in range(9):
 h=.18+.011*((i*7)%9)
 box(-3.785,1.60+h/2,z-.59+.05*i,.167,h,.046,[red,cream,sage,dark][i%4])
box(x-.18,.777,z+.1,.312,.018,.412,cream)
box(x-.07,.793,z+.1,.012,.012,.18,dark)
group=64
x,z=winner[1]
box(x+.343,1.186,z,.036,.55,3.42,sage)
box(x+.23,1.685,z-.26,.27,.052,2.77,wood)
for i in range(4):
 obj(x+.223,1.807,z+.25+i*.21,.14,.191,.14,[sage,cream][i%2],0,8)
 obj(x+.223,1.912,z+.25+i*.21,.141,.019,.141,dark,0,8)
obj(x+.119,1.014,z-1.125,.21,.13,.21,metal)
obj(x+.119,1.085,z-1.125,.214,.024,.214,dark)
box(x+.119,1.107,z-1.125,.056,.025,.037,wood)
json.dump([out,solid],open('detail.json','w'))
print('triangles',sum(map(len,out.values()))//3)
