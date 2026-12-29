from worldlib import *
from lite import *
def make(ch):
 n=int(ch.name[2:]);r=random.Random(n)
 orchard=n in [4,6,7,9,10,11,12,14,15,28,29,30]
 coast=n in [8,11,29,30]
 colors='efadb4 efa3a9 f2b0a3 f3aa8d f2c692 e4ad89 c77e72 ec8790 e78986 f3b0b2 eeb99a f2bf9a f7e2bf e8898c ce8687 7ebfc2 c69ab0 e7ae94 8a96c6 a494cb 8796ce 81b6d6 8586c7 f3c88d f1ba97 e09ca0 f6b48d d58e97 89cabc'.split()
 col='#'+colors[n-2]
 green='#86b99c';cream='#fff2ce';aqua='#94dcdc'
 W=World(str(ch),zones=dict(a=-12,b=0,c=12),theme='spring',seed=8100+n,path=None,theme_over=dict(ground=[green,'#badc99','#75b890'],grass=['#b5e0a4','#95cc93','#7abc99','#69a88c'],density=.48,leaf=['#549e88','#84bc78','#acd883','#c5de88']))
 small(W,.8)
 W.zone('a')

 room=not (orchard or coast)
 if room:
  W.T['density']=0
  W.clear(-20,7,-55,15)
  W.T['ground']=['#f1d1af','#ffedc9','#f3bb92']
 else:
  if not coast:W.fence(-6,-3.6,4.25,-3.6)
  if n in [8,29]:W.table(0,-2.6,w=3.2,d=.96,h=.57,col='#efbe92')
  elif n!=30:W.bench(-1.49,-2.6,w=1.88)
  for s in [-1,1]:
   if coast:palm(W,3.7*s,-3.9,1.22)
   elif n in [9,15]:W.add(cap((s*2.82,0,-2),(s*2.82,2.3,-2),.035),cream,res=.33);W.box((s*2.52,2.17,-2),(.62,.36,.05),col)
   else:W.tree(s*3.63,-4.3,1.43)

  for k in range(7):shr(W,-3.4-.69*k,-1.85,.52+.1*(k%3),[cream,'#ffc4b9'][k%2])
  W.mountains('soft')
 W.zone('all',0)
 soil='#'+"""e88a91 fc9097 b35b75 f49e80 68c3b6 e5ae72 b67462 e46879 bc4b59 86d7d3 e6a260 a05f86 c1d6af e97c6a 52babb 64989f a67798 83b88f 688ebc 9c84bf 82739c 985c80 777db4 f8bb71 7dd6ce d87373 e8b778 a27dad f6c889""".split()[n-2]
 W.T["shore_back"]=-4.42
 W.sea(-6.6,35,(soil,col,cream))
 # A single ribbon through all three clearings, with the same edge on either side of each join.
 verts=[];faces=[]
 for i in range(209):
  x=i*.25-26
  for side in [-1,1]:
   verts.append((x,.011,.58+side*(.78+.054*math.cos(x*1.4))+.06*math.sin(.77*x)))
  if i:faces.append((2*i-2,2*i-1,2*i+1,2*i))
 W.mesh(verts,faces,'#ffdfb5',flip_to=(0,1,0))
 for k in range(45):
  x=-17+k*.86
  for side in [-1,1]:
   W.add(ell((x,.018,.58+side*.89+.06*math.sin(.77*x)),.11,.027,.062),cream,res=.36)
 # Two banks flanking the journey, always present, behind the walking lanes.
 for zone,start,count in [('b',-6,6),('c',-6,14)]:
  W.zone(zone)
  for k in range(count):
   x=start+(k-count/2)*.49
   y=.24+.17*math.cos(k*.8)
   W.add(ell((x,.04,-1.86-.22*math.sin(k)),.62,y+.24,.5),[col,soil,cream][k%3],res=.45)
   W.ball((x,y+.6+.33*math.sin(k),-2.25),.064,cream,prof='glow',res=.4)
 W.zone('all',0)
 W.finish(bake=False)
