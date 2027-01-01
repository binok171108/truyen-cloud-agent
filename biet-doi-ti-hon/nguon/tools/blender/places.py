"""Street-scale sets in kit coordinates. All clearings share one piece of terrain."""
from worldlib import *
from lite import *
import math,random
milk='#fff1d4'; mint='#62b5aa'; rose='#e6877f'; sky='#78b6cf'; sun='#ffc667'; teal='#347882'; ink='#416080'; plum='#9271ae'; wood='#b7785b'
def pipe(W,points,r,col):
 W.add(tube(points,r),col,res=.33)
def arc(W,x,y,z,r,col,th=.07,a=0,b=360):
 W.add(ring((x,y,z),r,th,'z',22,a,b),col,res=.29)
def label(W,name,x,y,z,col=teal):
 W.sign(name,(x,y,z),max(1.18,len(name)*.153+.28),.39,bg=col,edge='#805842')
def pennant(W,x,y,z,c):
 W.add(cyl((x,y,z),(x,y+1.03,z),.025),wood)
 W.ball((x,y+1.05,z),.065,sun)
 W.mesh([(x,y+.95,z),(x+.34,y+.88,z+.06),(x+.75,y+.8,z),(x+.32,y+.55,z+.04),(x,y+.62,z)],[(0,4,3,1),(1,3,2)],c,flip_to=(0,0,1))
def hedge(W,x,z,h,c):
 shr(W,x,z,h,c,n=5)
def house(W,x,z,w,wall,roof,door,high=2.4):
 W.house(x,z,w,2.75,high,high+1.22,wall=('clapboard',wall),roof=('tiles',roof),ridge=roof)
 W.door(x-.16*w,z+.03,.87,1.81,door,arch=True)
 W.window(x+.21*w,1.33,z+.03,.71,.83,shutters=door,flowers=True)
def wash(W):
 W.window(1.92,1.51,-3.98,1.25,1.24,shutters=mint,flowers=True)
 W.wallshelf(.36,1.28,-3.94,w=1.02)
 W.table(-1.48,-3.37,1.91,.84,.78,mint)
 W.add(lathe([(.22,0),(.38,.06),(.58,.26),(.56,.30),(.50,.26),(.31,.12),(.03,.12)],(-1.48,.78,-3.31),n=24,kz=.65),milk)
 pipe(W,[(-1.5,.9,-3.68),(-1.5,1.26,-3.68),(-1.5,1.33,-3.6),(-1.5,1.33,-3.39),(-1.5,1.21,-3.37)],.038,teal)
 for i in range(2):
  W.add(ell((-1.46,1.86,-3.94+.04*i),.65-.07*i,.59-.07*i,.045),[sun,'#b6e1ec'][i])
 for i in range(2):
  W.box((-1.67+i*.22,1.91,-3.84),(.046,.33-i*.09,.02),milk,rot=(0,0,-28))
 W.cyl((-2.19,.79,-3.27),.112,.21,rose)
 for i in (-1,1):
  x=-2.19+.09*i
  pipe(W,[(-2.19,.93,-3.27),(x,1.28,-3.27)],.027,[mint,sun][int(i>0)])
  W.box((x,1.24,-3.24),(.098,.135,.045),milk)
 for i in range(3):W.add(ell((.98,.09+i*.145,-2.61),.42,.1,.24),[sky,milk,rose][i])
 W.rug(-.3,-2.13,2.05,.82,mint,milk,sky)
def opening(W,n,c,d):
 W.zone('a')
 if n==30:
  # Mỹ Khê faces east. Leave the horizon open between the palms and fishing boats.
  W.sea(-40,5.46,('#efc991','#fff0c5','#f4d8a1'))
  W.water(-44,6.18,-55,-3.57,y=-.16,shore=.71)
  W.add(ell((-.42,2.37,-20.46),2.31,2.31,.41),'#ff9967',bake=False)
  for i in range(6):
   W.add(ell((-.41+.21*math.sin(i),.025,-18.18+i*1.8),1.71-.17*i,.015,.11),'#ffde9b',bake=False)
  for x,y in [(-3.46,4.14),(-4.8,3.55),(2.88,3.87)]:
   pipe(W,[(x-.47,y+.08,-13.7),(x-.21,y+.13,-13.7),(x,y,-13.7),(x+.21,y+.13,-13.7),(x+.47,y+.08,-13.7)],.037,ink)
  palm(W,-3.87,-2.77,1.21);palm(W,4.43,-3.12,.93)
  sailship(W,3.83,-10.73,s=.88)
  basketboat(W,-2.32,-3.95,-.1,.82)
  lifering(W,-2.29,.31,-3.13,.26)
  for x in [-2.73,2.78,3.52]:
   W.add(ell((x,.03,-1.54),.21,.12,.16),'#fdf4d5')
  return
 W.paving(-4.45,4.55,-4.1,-.75,'paving','#ffebda')
 house(W,-6.89,-5.94,3.56,'#ffddb1',d,c)
 if n in (2,3,5,13,16,17,18,19,20,21,22,23,24,25,26,27):
  W.room(0,-1.88,6.48,2.16,2.7,wall=('clapboard',['#fff2da','#f8e0c4','#c2e9e5','#e6e6ff'][n%4]),floor=('deck','#ffe6cd'),roof=('tiles',d),rtype='gable',rh=3.56,side=.36,beam=milk,wain=c)
  if n in (2,26):wash(W)
  else: furnish(W,n,c,d)
  hangpot(W,-2.8,2.57,-1.89,rose,teal)
  lampL(W,2.72,2.55,-1.93,sun,.31)
  pt(W,3.39,-1.65,.25,.41,c,rose)
  climb(W,line((3.22,.12,-1.74),(3.24,2.76,-1.74),10)+line((3.24,2.76,-1.74),(2.21,2.77,-1.74),5),.12,'#ffacaa',n=2)
 else: outdoors(W,n,c,d)
 W.tree(-4.8,-3.25,1.22)
 for i in range(3):hedge(W,-4.7+i*.58,-1.65,.38+i*.06,[milk,rose,sun][i])
 W.fence(3.85,-3.15,6.84,-3.15,col=milk)
 W.tree(5.47,-4.36,1.03)
 W.lamp(4.27,-1.84,2.38)
def enamel(W):
 # Towers flank the pass. Fluted white enamel rises from a pink gum bank.
 for x,h,z in [(-4.31,2.94,-4.96),(-2.81,2.28,-5.52),(-.89,1.93,-5.96),(1.06,2.37,-5.62),(3.41,3.14,-4.63),(5.25,1.85,-5.2)]:
  W.add(ell((x,.12,z),1.76,.76,1.26),'#eb9696')
  W.add(lathe([(.46,.22),(.58,.57),(.92,h*.68),(.94,h*.91),(.82,h),(.12,h+.06)],(x,0,z),n=18,kz=.81),'#fff5de')
  for i in (-1,1):W.add(ell((x+.39*i,h-.06,z),.50,.27,.67),'#fff5de')
  if h>2.8:
   pennant(W,x,h+.14,z,rose)
   W.window(x,1.8,z+.81,.49,.71,frame='#e8b260',arch=True,glow='#87c8d2')
 for x in [-4.34,3.5]:
  W.door(x,-3.69,1.04,1.39,teal,arch=True)
 W.bunting((-4.32,3.03,-3.67),(3.46,3.2,-3.67),15,.61,(rose,mint,sun,milk))
 W.add(ell((.1,.12,-4.57),4.48,.54,.94),'#ffabab')
 for x in [-3.18,2.57,4.96]:pt(W,x,-2.89,.23,.41,mint,milk)
 W.zone('c')
 W.room(.48,-2.68,4.26,1.8,2.54,wall=('clapboard','#acdcd8'),roof=('tiles',sky),side=.27,beam=milk)
 label(W,'Trạm tạo bọt',.46,2.38,-2.18)
 for i in range(3):
  x=-.86+i*1.3
  W.cyl((x,.09,-3.61),.42,1.09,[sky,mint,rose][i])
  for y in (.15,1.13):W.cyl((x,y,-3.61),.44,.068,milk)
  for k in range(5):W.ball((x+.21*math.sin(k*2),1.22+.13*k,-3.41),.23-.023*k,['#c2eff5',milk][k%2])
  pipe(W,[(x,1.25,-3.94),(x,2.03,-3.94),(x+.16,2.19,-3.94),(x+.68,2.19,-3.94)],.06,teal)
 W.water(-6.28,-2.44,-12,-2.46,y=-.17,shore=.8)
 reeds(W,-2.5,-3.08)
 W.tree(4.1,-4.4,1.2)
 house(W,6.68,-6.18,3.7,'#ffd7b7',rose,teal)
def make(ch):
 n=int(ch.name[2:])
 c,d=[(mint,sky),(mint,rose),(rose,sky),(rose,teal),(sun,mint),(mint,wood),(plum,rose),(rose,sky),(sky,rose),(mint,sky),(rose,teal),(sky,rose),(mint,teal),(rose,ink),(sky,mint),(plum,teal),(rose,plum),(sun,teal),(sky,ink),(mint,plum),(wood,teal),(rose,sky),(plum,ink),(mint,rose),(sky,mint),(rose,sky),(teal,sun),(rose,teal),(mint,sky)][n-2]
 path='cobble board paving tiles dirt brick board brick paving sand tiles paving dirt brick board tiles cobble dirt paving tiles board brick tiles cobble tiles board sand board dirt'.split()[n-2]

 W=World(str(ch),zones=dict(a=-12,b=0,c=12),theme='spring',seed=8100+n,path=path,theme_over=dict(ground=['#90c280','#bedb96','#7ab893'],leaf=['#4d9481','#70b88c','#96ca81','#cede87'],density=.41))
 small(W,.68)
 if n in (17,18,20,21,22,24):W.T.update(leaf=['#455388','#697bb1','#9e95ca','#d5b9e4'],ground=['#8195b5','#a9adc9','#91b0b2'])
 if n in (15,19,23,25,27):W.T.update(leaf=['#996c75','#c97c63','#e4a45e','#efc77a'],ground=['#a3b773','#dad78d','#c7b471'])
 opening(W,n,c,d)
 route(W,n,c,d)
 W.zone('all',0)
 for x in [-8.7,-6.36,-5.14,5.2,9.72,14.86,16.4]:
  if n!=30 or x>-6:hedge(W,x,-1.68,.37,rose)
 for x in [-16.1,-9.28,-5.36,3.94,8.58,15.64]:
  if n!=30 or x>-6:hedge(W,x,2.51,.33,sun)
 W.tree(-5.76,-6.54,1.27,'birch')
 W.tree(5.84,-5.67,1.46)
 W.tree(16.63,-4.67,1.31,'birch')
 W.tree(10.39,-9.46,1.28)
 W.clear(-25,25,-1.55,1.42)
 forest_dry(W,.83,('round','round','pine'),1.13,-16)
 W.mountains('soft')
 W.finish(LM=512,spp=3,bake=True)

def feast(W,x,z,food=True):
 W.table(x,z,2.62,.88,.69,'#eec395')
 for i,k in enumerate([rose,mint,sky]):
  W.add(lathe([(.1,0),(.22,.125),(.206,.15),(.168,.114),(.025,.043)],(x+i*.56-.58,.74,z+.09),n=16),k)
 if food:wbasket(W,x+.94,z-.14,.27,.2,fill=[rose,'#abc571',sun],y=.74,fr=.094)
 jug(W,x-.92,.74,z-.19,1.7,sky)
 stool(W,x-1.24,z+.82,mint);stool(W,x+1.34,z+.64,rose)
def furnish(W,n,c,d):
 W.window(-1.96,1.58,-3.99,1.13,1.1,shutters=d,flowers=n%2==1)
 clockL(W,.28,2.04,-3.91,.23,c)
 if n in (24,27):
  W.bench(-.78,-2.75,3.1,wood,False)
  W.add(ell((-.77,.47,-2.79),1.63,.21,.73),milk)
  W.add(ell((-.23,.59,-2.79),1.17,.21,.77),d)
  cushion(W,-1.85,.61,-2.77,milk,.49)
  W.table(1.9,-3.09,.9,.76,.68);jug(W,1.84,.73,-3,1.6,mint)
  W.picture(1.95,1.6,-3.91,1.11,.82)
  W.rug(1.58,-2.23,1.52,.65,d,milk,sky)
 elif n in (13,17,18,20,21,22):
  W.shelf(2.1,-3.54,1.25,2.21,rows=4,fill='mix' if n!=22 else 'books')
  W.table(-.81,-2.99,2.32,.81,.71)
  stool(W,-.58,-2.13,d);vaseL(W,-1.61,.76,-3.1,c)
  if n==18:
   W.box((-.51,1.1,-2.92),(1.13,.69,.43),teal,r=.06)
   for x in [-.81,-.22]:
    W.add(ell((x,1.08,-2.68),.22,.22,.052),ink);arc(W,x,1.08,-2.61,.205,sun,.023)
  else:
   for i in range(4):W.box((-.17,.8+i*.079,-2.89),(.58,.071,.41),[rose,milk,sky,sun][i],rot=(0,12*i,0))
  W.rug(1.69,-2.55,1.92,1.08,c,milk,d)
 else:
  W.wallshelf(1.81,1.38,-3.9,1.84)
  W.table(1.98,-3.26,1.43,.65,.86,d)
  jug(W,2.28,.92,-3.26,1.71,rose);vaseL(W,1.49,.92,-3.24,mint)
  feast(W,-.96,-2.87,n not in (5,23))
  if n==5:
   for i in range(3):
    W.cyl((-.82+.24*i,.74,-3.11),.088,.34,rose)
    W.cyl((-.82+.24*i,1.08,-3.11),.089,.018,milk)
def shade(W,x,z,c,r=1.55):
 W.cyl((x,0,z),.045,2.91,wood)
 for i in range(12):
  a=i*math.pi/6;b=a+math.pi/6
  v=[(x,2.93,z)]+[(x+r*k*math.cos(t),2.93-.72*k,z+r*k*math.sin(t)) for k in (.58,1) for t in (a,b)]
  W.mesh(v,[(0,1,2),(1,3,4,2)],[c,milk][i%2],flip_to=(0,1,0))
  W.mesh(v,[(0,1,2),(1,3,4,2)],[c,milk][i%2],flip_to=(0,-1,0))
 W.ball((x,2.96,z),.079,sun)
def outdoors(W,n,c,d):
 if n in (4,6,7,8,29):
  shade(W,-.92,-3.94,c,1.96);feast(W,-.84,-2.91)
  if n in (8,29):
   W.water(-4.38,5.46,-17,-4.45,shore=.66);fishboat(W,1.33,-7.15,L=2.85,hull=c);palm(W,3.43,-3.06,1.11)
  else:
   house(W,1.68,-6.5,3.19,'#f8d6b4',c,d)
   W.fence(-3.74,-4.93,-.07,-4.93,col=milk)
   wbasket(W,2.19,-2.39,.37,.42,fill=[rose,sun],fr=.14)
 elif n in (9,15,28):
  W.paving(-3.39,3.74,-4.88,-1.09,'brick','#ffe8ca',.022)
  W.fence(-4.08,-4.72,4.33,-4.72,col=milk)
  for s in (-1,1):
   W.cyl((s*3.07,0,-3.67),.063,2.94,teal);pennant(W,s*3.07,2.59,-3.67,c)
  W.bunting((-3.06,2.97,-3.68),(3.06,2.97,-3.68),14,.43)
  W.bench(-1.54,-3.35,1.86);bike(W,1.77,.04,-3.08,1.15,c)
  W.tree(-1,-7.1,1.24);W.tree(3.37,-7.84,1.64)
 else:
  house(W,-1.85,-5.27,3.82,'#fff1ce',d,c)
  W.tree(2.76,-4.63,1.54,'birch');W.bench(1.36,-3.02,2.28)
  if n==10:W.steps(-2.5,-4.44,1.56,4)
  if n in (11,12):bike(W,-1.24,.05,-2.35,1.21,c)
  if n==14:W.fence(-.31,-4.69,3.89,-4.69)
def wheel(W,x,y,z,r,c):
 arc(W,x,y,z,r,c,.085)
 for i in range(8):
  t=i*math.pi/4;u,v=math.cos(t),math.sin(t)
  pipe(W,[(x,y,z),(x+u*r,y+v*r,z)],.039,wood)
  W.box((x+u*r,y+v*r,z),(.18,.27,.49),c,rot=(0,0,45*i))
 W.add(cyl((x,y,z-.39),(x,y,z+.21),.16),sun)
def stall(W,x,z,c,title,stock=True):
 # Striped canvas with scalloped valance, counter and hanging basket.
 for s in [-1,1]:W.cyl((x+s*1.47,0,z),.06,2.23,wood)
 for i in range(9):
  xx=x+(i-4)*.39;k=[c,milk][i%2]
  W.box((xx,2.32,z-.22),(.391,.085,1.8),k,rot=(16,0,0))
  W.add(ell((xx,2.05,z+.63),.195,.15,.055),k)
 label(W,title,x,2.53,z+.21)
 W.table(x,z,2.87,.82,.74,c)
 if stock:
  for i in range(3):wbasket(W,x+.78*(i-1),z,.31,.22,fill=[rose,sun,'#a5c95c'][i],y=.74,fr=.105)
 else:
  for i in range(4):jug(W,x-.9+i*.53,.74,z,1.55,[rose,mint,sky,sun][i])
 hangpot(W,x-1.31,2.14,z+.43,rose)
 W.crate(x+1.59,z+.51,.5,yaw=17)
def mill(W,x,z,c,d,name):
 house(W,x,z,3.72,'#ffe1bd',c,d,2.58)
 wheel(W,x+1.86,1.17,z+.41,1.04,d)
 label(W,name,x-.21,2.48,z+.45)
 W.cyl((x-1.35,1.84,z-1.7),.32,2.45,d,.23)
 for i in range(3):W.cyl((x-1.35,3.82+i*.24,z-1.7),.28,.102,milk)
 W.barrel(x-2.34,z+.43)
def harbour(W,c,name):
 W.water(-6.23,6.6,-17,-3.44,y=-.16,shore=.85)
 W.paving(-4.99,4.73,-3.62,-.81,'deck','#f4d1a5')
 fishboat(W,-1.58,-5.22,L=3.72,hull=c)
 house(W,2.8,-11,4.87,'#f5ddd2',c,teal)
 for x in [-4.81,-3.76,.81,4.55]:
  W.cyl((x,-.22,-3.19),.102,1.23,wood)
  W.cyl((x,.79,-3.19),.111,.097,milk)
 lifering(W,-3.76,.68,-3.02,.31)
 W.sign(name,(2.52,1.87,-3.13),2.21,.43,bg=teal,post=True)
 brl(W,3.48,-2.45,.27,.68)
 reeds(W,5.01,-3.07)
def turret(W,x,z,c,d,h=2.65):
 W.cyl((x,0,z),.76,h,milk,.66,tex='stonewall')
 for y in [.19,h-.32,h-.08]:W.cyl((x,y,z),.78,.12,c)
 W.cyl((x,h,z),.98,1.26,d,.045)
 pennant(W,x,h+1.11,z,c)
 W.window(x,1.54,z+.69,.36,.72,frame=c,arch=True)
def fort(W,c,d):
 for x in [-3.45,3.45]:
  turret(W,x,-4.32,c,d)
  W.box((x*.66,1,-4.91),(2.8,2,.51),'#ffe1bb',tex='stonewall')
  for j in range(4):W.box((x*.66-1.06+j*.71,2.09,-4.9),(.39,.51,.54),'#ffdfb5')
 arc(W,0,1.26,-4.6,1.16,c,.24,0,180)
 for x in [-1.16,1.16]:W.cyl((x,0,-4.6),.24,1.27,c)
 W.paving(-1.15,1.15,-7,-1,'paving')
 W.bunting((-3.33,3.26,-3.52),(3.33,3.26,-3.52),12,.44,(c,sun,d,milk))
def grove(W,c,d,n):
 for i in range(8):
  x=-5.8+i*1.59;z=-5.4-1.02*math.sin(i*3.1+1);h=2.92+.86*math.sin(i*1.3)
  pipe(W,[(x,0,z),(x+.22,h*.58,z+.21),(x,h,z)],.175 if n!=14 else .29,c)
  if n==14:
   for u in [-.25,.25]:W.add(ell((x+u,h,z),.38,.51,.41),milk)
   W.add(ell((x,.09,z),.67,.41,.49),milk)
  else:
   for s in [-1,1]:
    pipe(W,[(x+.13,h*.61,z),(x+s*.55,h+.22,z)],.091,c)
    W.add(ell((x+s*.55,h+.26,z),.68,.57,.59),d if s>0 else milk)
  hedge(W,x,-3.4,.43,c)
 bulbline(W,(-4.75,2.75,-3.08),(4.72,2.78,-3.08),14,.68)
def picnic(W,c,d,name):
 shade(W,1.14,-4.24,c,2.16);feast(W,1.11,-3.23)
 W.tree(-3.87,-5.46,1.43,'birch')
 W.fence(-4.25,-4.96,3.85,-4.96,col=milk)
 if name:label(W,name,1.16,2.11,-2.24,teal)
 W.bench(-2.12,-3.05,1.72,d)
 wbasket(W,-1.34,-2.24,.3,.34,fill=[sun,rose],fr=.09)
def pump(W,c,d):
 # A double pump house with a common flywheel, feed pipes and two reservoirs.
 W.house(0,-5.22,5.45,2.72,2.56,3.76,axis='x',wall=('brick','#ffd9cd'),roof=('tiles',rose))
 for x in [-1.91,1.91]:
  for y in [.78,1.83]:W.window(x,y,-5.14,.81,.64,arch=True,frame=milk)
  s=1 if x>0 else -1
  W.cyl((x*2,0,-4.16),.67,2.22,c if x<0 else d)
  W.add(ell((x*2,2.19,-4.16),.69,.54,.69),c if x<0 else d)
  for y in [.24,1.84,2.12]:W.cyl((x*2,y,-4.16),.693,.065,milk)
  pipe(W,[(x*2,1.36,-4.1),(x*2,1.36,-3.35),(x*1.81,.81,-3.15),(s*.85,.81,-3.15),(s*.81,1.41,-3.15)],.15,c if x<0 else d)
  arc(W,x*2,1.44,-3.46,.29,sun,.05)
 wheel(W,0,1.35,-4.26,1.06,rose)
 label(W,'Trạm bơm',0,2.71,-3.84,ink)
 W.paving(-4.59,4.56,-5.28,-1.06,'brick','#ffceba')
def junction(W,c,d):
 for i in [-1,1]:
  x=i*2.36
  arc(W,x,1.08,-4.57,1.51,c if i<0 else d,.48,0,180)
  for u in [-1,1]:W.cyl((x+u*1.51,0,-4.57),.48,1.09,c if i<0 else d)
  W.paving(x-1.06,x+1.06,-9,-1.08,'paving')
  bulbline(W,(x-1.45,2.34,-3.91),(x+1.45,2.34,-3.91),7,.23)
 W.tree(.1,-6.91,1.46)
 W.lamp(-.04,-2.67)
def theatre(W,c,d,name):
 W.room(0,-3.16,6.25,1.92,2.74,wall=('clapboard','#c6e1ec'),roof=('tiles',d),side=.14)
 label(W,name,0,2.61,-2.6,ink)
 for s in [-1,1]:
  for i in range(4):W.add(ell((s*(2.12+i*.23),1.28,-3.41),.19,1.66,.33),c if i%2 else d)
  W.add(ell((s*2.52,1.18,-3.41),.61,.15,.38),sun)
 bulbline(W,(-2.62,2.51,-3.04),(2.62,2.51,-3.04),11,.32)
 W.rug(0,-2.23,4.5,1.45,c,milk,d)
def route(W,n,c,d):
 W.zone('b')
 if n==2:return enamel(W)
 if n==3:harbour(W,c,'Bến Năm Vị')
 elif n==4:
  from throat import fork_of_slides
  fork_of_slides(W)
 elif n==5:
  mill(W,-1.54,-4.75,rose,d,'Xưởng nhào trộn')
  for j in range(3):
   x=2.06+j*.91
   W.add(lathe([(.34,0),(.45,.45),(.46,1.28),(.21,1.63),(.2,2.15),(.24,2.23)],(x,0,-4.14),n=16),[sky,rose,mint][j])
   for i in range(4):W.ball((x+.19*math.sin(j+i),2.42+i*.26,-4.1),.142-.022*i,milk)
 elif n==6:grove(W,c,d,n)
 elif n==7:
  mill(W,-1.82,-4.24,d,c,'Ga Chất Xơ')
  for i in range(3):
   x=1.33+i*1.26
   W.box((x,.71,-3.52),(1.16,.75,.84),[rose,mint,sun][i],tex='planks')
   for s in [-1,1]:arc(W,x+s*.34,.28,-3.08,.204,ink,.078)
   wbasket(W,x,-3.52,.37,.28,fill=[rose,sun],y=1.08,fr=.107)
 elif n==8:fort(W,c,d)
 elif n==9:pump(W,c,d)
 elif n==10:
  junction(W,rose,c)
  W.bunting((-3.57,3.14,-4),(3.57,3.14,-4),16,.44,(milk,rose))
  for x in [-3.14,2.84]:pennant(W,x,0,-2.16,rose)
 elif n==11:
  grove(W,sky,milk,n)
  for i in range(4):W.add(ell((i-2,2.41+.5*math.sin(i),-3.51),.92,.64,.72),'#f5fbff')
 elif n in (12,13):
  fort(W,c,d)
  for x in ([-3.05,-2.25] if n==12 else [2.14,3.15]):W.crate(x,-2.86,.68,yaw=13)
  if n==13:W.bunting((-3.48,2.39,-3.52),(-.72,2.11,-3.52),6,.25,(milk,sky))
 elif n==14:grove(W,milk,d,n)
 else:return later_route(W,n,c,d)
 W.zone('c')
 if n in (3,5,10):
  stall(W,-1.26,-3.08,d,{3:'Quán Nhai Kỹ',5:'Bếp Êm Bụng',10:'Chợ Sắt'}[n])
  house(W,-1.73,-6.37,4.31,'#ffe0bc',c,d)
  if n==3:W.table(2.18,-2.85,1.98,.81,.68,mint);stool(W,1.58,-2.11,rose)
  else:feast(W,2.31,-2.86)
 elif n in (4,8,11):
  W.water(-5.22,2.32,-16,-3.24,shore=.82)
  basketboat(W,-2.39,-4.55,-.13,.92)
  if n==4:
   # After swallowing, the friends rejoin Minh in the lakeside picnic area.
   W.paving(-3.53,3.37,-3.29,-.86,'paving','#faf1da')
   shade(W,-1.39,-3.04,c,1.68)
   feast(W,-1.12,-2.11)
   W.bench(1.74,-2.19,1.83,d)
   W.fence(-4.54,-3.15,-2.18,-3.15,col=milk)
  elif n==8:
   W.add(lathe([(.23,.36),(.86,.91),(.92,1.73),(.42,2.4),(.29,2.87)],(.32,0,-4.46),n=26),mint)
   pipe(W,[(.32,2.84,-4.46),(.32,3.17,-4.46),(1.77,3.17,-4.46),(1.77,.12,-4.46)],.13,teal)
  else:fishboat(W,.79,-7.22,L=3.17,hull=d)
  reeds(W,1.91,-3.05);palm(W,3.42,-4.71,1.02)
 elif n in (6,7,14):picnic(W,c,d,{6:'Vườn lợi khuẩn',7:'Góc rau xanh',14:'Vườn nắng'}[n])
 elif n==9:
  W.room(-.22,-2.97,4.64,1.91,2.71,wall=('clapboard','#f3c8bc'),roof=('tiles',c))
  clockL(W,-.13,1.54,-4.68,.84,teal)
  for i in [-1,1]:
   pipe(W,[(1.66*i,0,-4.28),(1.66*i,1.4,-4.28),(1.47*i,1.59,-4.28),(1.18*i,1.59,-4.28)],.093,d)
   arc(W,1.46*i,1.1,-4.09,.32,rose,.065)
  W.bench(2.78,-2.78,1.65)
 elif n==12:
  mill(W,.4,-4.57,rose,c,'Xưởng vá da')
  W.crate(-2.24,-2.96,.61)
 else:theatre(W,rose,d,'Sân khấu tí hon')
def dome(W,x,z,c,d,name):
 W.cyl((x,0,z),1.87,2.24,'#fae0c2',tex='clapboard')
 W.add(ell((x,2.23,z),1.91,1.45,1.91),c)
 W.cyl((x,2.08,z),1.94,.21,d)
 W.door(x,z+1.86,1.16,1.74,d,arch=True)
 for s in [-1,1]:
  arc(W,x+s*1.3,1.25,z+1.58,.34,d,.08)
  W.add(ell((x+s*1.3,1.25,z+1.54),.34,.34,.148),sky)
 label(W,name,x,2.27,z+2.01,ink)
 W.add(cyl((x,3.5,z),(x+.91,4.19,z),.21,.34),teal)
 W.add(cyl((x+.91,4.19,z),(x+1.02,4.27,z),.37),sun)
def signal(W,c,d,n):
 for x in [-4.46,-.3,4.32]:
  W.cyl((x,0,-4.66),.13,3.04,wood)
  W.box((x,2.6,-4.66),(1.25,.15,.18),wood)
  for j in [-1,0,1]:
   W.cyl((x+.45*j,2.68,-4.66),.094,.23,milk)
  W.ball((x,3.1,-4.66),.19,sun,prof='glow')
 for x,end in [(-4.46,-.3),(-.3,4.32)]:
  for j,k in enumerate([c,d,rose]):
   pipe(W,[(x+(end-x)*t+.45*(j-1),2.89-(.26+j*.36)*math.sin(t*math.pi),-4.66) for t in np.linspace(0,1,11)],.049,k)
  bulbline(W,(x,2.51,-4.32),(end,2.51,-4.32),9,.87)
 house(W,-2.05,-7.04,3.67,'#fae4bf',c,d)
 W.fence(-.03,-4.29,4.62,-4.29,col=milk)
 W.bench(2.26,-2.99,2.25,d)
 bike(W,-2.43,.02,-3.63,1.25,rose)
 label(W,'Trạm chuyển tin' if n==20 else 'Tin khẩn',-.31,1.72,-4.45)
def shelves(W,c,d,reading):
 W.room(0,-2.68,7.34,1.96,2.81,wall=('clapboard','#ffe1c0'),roof=('tiles',d),rtype='gable',rh=4.12,side=.21)
 for x in [-2.59,2.59]:
  W.shelf(x,-4.16,1.61,2.22,rows=4,col=wood,fill='mix' if reading else 'books')
  lampL(W,x,2.68,-2.76,sun,.38)
 W.window(-.12,1.61,-4.52,1.89,1.24,shutters=d,arch=True)
 W.table(-.18,-3.46,2.64,.8,.76,c)
 for j in range(6):W.box((.48,.86+j*.077,-3.5),(.45,.07,.34),[sky,milk,rose][j%3],rot=(0,9*j,0))
 vaseL(W,-1.11,.81,-3.42,mint)
 label(W,'Góc ghép thẻ' if reading else 'Thư viện Ký Ức',0,2.72,-2.11,ink)
 W.rug(.34,-1.95,3.32,1.06,d,sun,milk)
def bubble(W,c,d):
 W.water(-5.2,5.1,-12,-3.11,shore=.8)
 for i in range(3):
  x=(i-1)*2.82
  h=[1.88,2.64,1.44][i]
  W.cyl((x,-.39,-4.85),.52,.87,c)
  pipe(W,[(x,.4,-4.85),(x,h-.38,-4.85),(x+.22,h,-4.85),(x+.52,h,-4.85),(x+.73,h-.23,-4.85)],.156,d)
  for k in range(7):
   W.add(ell((x+.72+.06*math.sin(k),.11+(h-.58)*k/7,-4.86),.083,.141,.088),'#8ee8ea')
  W.add(ring((x+.74,.015,-4.85),.56,.028),milk)
 reeds(W,-4.29,-3.68);reeds(W,3.81,-3.32)
 W.tree(-2.8,-12.91,1.85)
def later_route(W,n,c,d):
 if n==15:
  for i in (-1,1):
   W.cyl((3.21*i,0,-4.81),.17,3.15,teal)
   W.ball((3.21*i,3.18,-4.81),.22,sun)
  for j in range(5):
   pipe(W,[(3.18*t,.68+j*.416-.23*math.cos(t*1.57),-4.82) for t in np.linspace(-1,1,12)],.12,[rose,'#ffb391'][j%2])
  W.paving(-4,4,-4.93,-.97,'deck')
  W.bench(-2.6,-2.94,1.79,sky);wbasket(W,2.61,-3.32,.41,.51,fill=[sun,milk],fr=.15,n=6)
 elif n==16:
  W.water(-6.32,6.12,-16,-3.73,shore=.7)
  for s in [-1,1]:
   x=2.53*s
   W.clay([([ell((0,1.33,0),.83,1.3,.76),ell((-.49*s,2.09,0),.79,.69,.76),ell((-.42*s,.59,0),.72,.74,.7)],'#ce7b7e')],(x,0,-5.31),voxel=.099,tris=768)
   pipe(W,[(x,1.39,-5.24),(s*.87,1.39,-5.24),(s*.42,.07,-5.24)],.106,sun)
   reeds(W,3.84*s,-3.92)
  W.paving(-2.21,2.21,-4.08,-1.23,'deck')
 elif n in (17,18):
  theatre(W,c,d,'Rạp Ánh Sáng' if n==17 else 'Nhà hát Sóng Âm')
  if n==17:
   W.add(cyl((0,1.41,-4.79),(0,1.41,-4.64),1.05),ink)
   arc(W,0,1.41,-4.62,1.07,sun,.08)
   W.add(ell((-.4,1.83,-4.5),.21,.21,.052),milk)
  else:
   for i,x in enumerate([-1.39,0,1.39]):
    y=1.04+.51*(i%2)
    W.add(cyl((x,y,-4.36),(x,y,-3.64),.63),d)
    W.add(cyl((x,y,-3.64),(x,y,-3.59),.625),milk)
    arc(W,x,y,-3.56,.62,sun,.05)
    W.cyl((x,0,-4),.079,y,wood)
 elif n==19:
  for i in range(8):
   x=i*1.19-4.18
   pipe(W,[(x,0,-4.62),(x+.26,1.37,-4.51),(x+.6,1.72+.81*math.cos(i),-4.73)],.105,wood)
   hedge(W,x,-4.11,.61,sun)
  house(W,-.47,-7.22,4.41,'#ffdab4',rose,teal)
  label(W,'Lò bánh',-.46,2.34,-6.79)
 elif n in (20,23):signal(W,c,d,n)
 elif n==21:
  dome(W,.38,-5.91,plum,ink,'Đài chỉ huy')
  for s in [-1,1]:
   W.lamp(3.19*s,-3.63,2.55)
   bulbline(W,(s*3.19,2.36,-3.65),(s*1.44,2.84,-4.37),6,.45)
   W.cyl((s*2.62,0,-3.37),.33,.86,teal)
   W.ball((s*2.62,1,-3.37),.29,sun,prof='glow')
 elif n==22:shelves(W,c,d,False)
 elif n==24:
  mill(W,-1.68,-4.48,c,d,'Xưởng sao ngủ')
  for j in range(3):
   W.add(ell((1.61+j*.88,1.21+j*.19,-4.08),.91,.64,.74),'#dfdafa')
  arc(W,2.27,2.84,-4.41,.72,sun,.19,76,308)
 elif n==25:
  stall(W,-2.15,-3.42,rose,'Rau củ')
  stall(W,2.26,-3.86,sky,'Sữa tươi',False)
  house(W,-.38,-7.82,5.27,'#f9dfbb',mint,teal)
 elif n==26:
  for i in range(5):
   r=1.1+.63*i
   arc(W,0,.19,-5.15-.16*i,r,[mint,sky,milk][i%3],.174,0,180)
  W.paving(-4,4,-5.26,-.86,'floortile')
  for x in [-3.91,3.87]:pt(W,x,-2.91,.41,.67,teal,rose)
 elif n==27:
  fort(W,rose,sky)
  W.box((0,2.37,-4.24),(.94,.94,.12),milk)
  for w,h in [(.63,.22),(.22,.63)]:W.box((0,2.37,-4.14),(w,h,.09),rose)
 elif n==28:bubble(W,c,d)
 elif n==29:
  pump(W,c,d)
  W.bunting((-4,3.28,-3.33),(4,3.28,-3.33),17,.63)
 else:
  harbour(W,c,'Bến ngày mới')
  W.bunting((-4.36,3.28,-3.33),(4,3.28,-3.33),17,.63)
  for s in (-1,1):W.cyl((4.2*s,0,-3.34),.054,3.34,wood)
 W.zone('c')
 if n==15:
  W.bunting((-4,2.77,-4),(4,2.77,-4),12,.41);W.paving(-4,4,-4.46,-1.1,'deck')
  for s in (-1,1):W.cyl((4*s,0,-4),.054,2.85,teal);W.bench(2.71*s,-3.38,1.82)
 elif n in (16,19,26):
  W.room(-.19,-2.27,6.41,1.77,2.7,wall=('clapboard','#d7f3ed'),roof=('tiles',d),side=.22)
  wash(W)
 elif n in (17,28):
  W.water(-6.2,6.21,-18,-4.63,shore=.8)
  shade(W,1.74,-3.79,d)
  W.bench(1.68,-3.32,2.32);palm(W,-3.52,-3.74,1.19)
  sailship(W,-.88,-8.44,s=.77)
 elif n==18:
  house(W,1.4,-5.77,4.65,'#ffdfbf',d,teal);bike(W,-1.44,.01,-3.22,1.08,sky)
  W.tree(-3.35,-4.61,1.32);W.bench(2.61,-2.88,2.14)
 elif n==20:
  W.fence(-3.77,-4.37,3.81,-4.37);W.tree(2.69,-5.98,1.45)
  W.bench(-.47,-3.54,2.74)
  W.paving(-3.1,3.1,-4.32,-.74,'brick')
  W.lamp(-3.14,-2.68)
 elif n==21:shelves(W,c,d,True)
 elif n==22:
  # Reading garden. The paired cards are pinned to a board under the tree.
  W.tree(-3.23,-4.05,1.54)
  W.tree(3.68,-5.71,1.03,'birch')
  W.bench(-2.62,-2.81,2.13)
  W.paving(-3.86,3.44,-4.72,-1.41,'deck')
  for x in [-1.28,2.72]:
   W.cyl((x,0,-3.81),.083,2.81,wood)
   W.ball((x,2.82,-3.81),.139,sun)
  W.box((.72,1.62,-3.84),(4.11,1.92,.14),wood,tex='planks')
  W.box((.72,1.62,-3.72),(3.81,1.67,.09),teal)
  label(W,'Góc ghép thẻ',.72,2.64,-3.58,ink)
  for i in range(6):
   x=-.69+.56*i;y=1.57+.09*math.sin(i*2.4)
   W.box((x,y,-3.6),(.45,.69,.045),milk,rot=(0,0,7*math.cos(i)))
   W.ball((x,y+.27,-3.54),.046,rose)
   W.add(ell((x,y,-3.54),.145,.16,.04),[sky,sun,rose][i%3])
  bulbline(W,(-3.27,3.18,-3.33),(2.81,2.89,-3.7),12,.31)
  climb(W,line((2.78,.18,-3.47),(2.78,2.76,-3.47),17),.12,rose,n=2)
  pt(W,2.21,-2.44,.25,.41,teal,rose)
 elif n in (23,25,29):
  picnic(W,c,d,{23:'Góc trà ấm',25:'Bếp cầu vồng',29:'Tiệc mừng'}[n])
  if n==29:W.bunting((-3.46,3.16,-4.88),(1.14,2.87,-4.24),12,.33)
 elif n==24:
  dome(W,-.11,-5.61,ink,plum,'Đài ngắm sao')
  W.bench(-2.68,-3.13,1.84)
  for i in range(3):W.add(ell((1.62+i*.76,.37+.2*i,-3.16),.76,.4,.52),milk)
 elif n==27:theatre(W,sky,rose,'Đội áo trắng')
 else:
  theatre(W,rose,teal,'Biệt Đội Tí Hon')
  for s in [-1,1]:pennant(W,s*3.36,1.88,-3.27,rose);W.cyl((s*3.36,0,-3.27),.028,2.04,wood)
