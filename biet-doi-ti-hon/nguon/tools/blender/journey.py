from worldlib import *
from lite import *
def make(ch):
 n=int(ch.name[2:]);r=random.Random(n)
 orchard=n in [4,6,7,9,10,11,12,14,15,28,29,30]
 coast=n in [8,11,29,30]
 colors='efadb4 efa3a9 f2b0a3 f3aa8d f2c692 e4ad89 c77e72 ec8790 e78986 f3b0b2 eeb99a f2bf9a f7e2bf e8898c ce8687 7ebfc2 c69ab0 e7ae94 8a96c6 a494cb 8796ce 81b6d6 8586c7 f3c88d f1ba97 e09ca0 f6b48d d58e97 89cabc'.split()
 col='#'+colors[n-2]
 green='#86b99c';cream='#fff2ce';aqua='#94dcdc'
 W=World(str(ch),zones=dict(a=-12,b=0,c=12),theme='spring',seed=8100+n,path='board',theme_over=dict(ground=[green,'#badc99','#75b890'],grass=['#b5e0a4','#95cc93','#7abc99','#69a88c'],density=.48,leaf=['#549e88','#84bc78','#acd883','#c5de88']))
 small(W,.8)
 W.zone('a')
 if coast:W.sea(-5.8,15,('#7bd1db','#b5ebda','#6fc2de'))
 if not orchard or n==6:
  W.room(0,-1.9,w=6.5,d=2,h=2.52,wall=('clapboard',['#fbe6ce','#d8ece5','#d0e5f7','#f3dfdc'][n%4]),floor=('deck','#f5d7af'),roof=('tiles',['#c87c78','#78afbd','#91a1cd'][n%3]),rtype='gable',rh=3.44,side=.22,ridge='#637fa7',beam='#fff1d7')
  W.window(-1.7,1.53,-3.8,1.62,1.14,shutters=green,flowers=True)
  W.picture(.09,1.7,-3.8,1.1,.68)
  if n in [3,5,13,16,17,19,20,22,25]: W.shelf(2,-3.5,w=1.6,h=2.2)
  else:W.door(1.89,-3.79,w=1.1,h=2.1,col='#7abcb9',arch=True)
  if n in [2,26]:
   W.table(-1.73,-2.35,w=1.75,d=.72,h=.59,col=aqua)
   W.add(ell((-1.73,.69,-2.36),.73,.18,.41),cream,res=.52)
   W.add(cap((-1.72,.7,-2.63),(-1.72,1.22,-2.63),.066),'#7dabbc',res=.42)
   W.add(cap((-1.72,1.22,-2.63),(-1.72,1.22,-2.34),.066),'#7dabbc',res=.42)
  elif n in [24,27]:
   W.bench(-1,-2.7,w=2.8)
   W.add(ell((-1,.54,-2.58),1.5,.32,.64),'#9ac5e9',res=.6)
   W.add(ell((-2,.81,-2.57),.42,.24,.52),cream,res=.5)
  else: W.table(-1.38,-2.5,w=2.5,d=.8,h=.57,col='#f1bd95')
  for s in [-1,1]:pt(W,2.87*s,-1.96,.28,.52,aqua,'#ffb397')
 else:
  if not coast:W.fence(-6,-3.6,6,-3.6)
  if n in [8,29]:W.table(0,-2.6,w=3.2,d=.96,h=.57,col='#efbe92')
  elif n!=30:W.bench(-1.49,-2.6,w=1.88)
  for s in [-1,1]:
   if coast:palm(W,3.7*s,-3.9,1.22)
   elif n in [9,15]:W.add(cap((s*2.82,0,-2),(s*2.82,2.3,-2),.035),cream,res=.33);W.box((s*2.52,2.17,-2),(.62,.36,.05),col)
   else:W.tree(s*3.63,-4.3,1.43)
 for s in [-1,1]:
  for k in range(6):shr(W,s*(3.4+.69*k),-1.85,.52+.1*(k%3),[cream,'#ffc4b9'][k%2])
  for k in range(4):W.tree(s*(4.7+k),-6-r.random()*2,1.38)
 for i,zone in enumerate('bc'):
  W.zone(zone)
  if n==28 and i==1:
   W.room(0,-1.9,w=6.2,d=2,h=2.52,wall=('clapboard','#d9eee7'),floor=('deck','#f5d7af'),roof=('tiles','#669eb6'),rtype='gable',rh=3.44,side=.22,ridge='#637fa7',beam='#fff1d7')
   W.window(-1.6,1.56,-3.8,1.61,1.2,shutters=green,flowers=True)
   W.door(1.3,-3.78,w=1.04,h=2.1,col='#7abcb9',arch=True)
   W.bench(-.82,-2.61,w=2.15)
   for s in [-1,1]:W.tree(s*3.87,-3.9,1.45);shr(W,3.2*s,-2,.61,cream)
   continue
  if n==30:
   W.sea(-4.6,14,('#8bdbdf','#ccf1e9','#7ecce2'))
   for s in [-1,1]:palm(W,s*3.7,-3.8,1.13);shr(W,3.2*s,-2,.52,cream)
   continue
  # Flowing walls, ridges and cilia in an open cutaway.
  for j in range(3):
   v=[];f=[]
   for k in range(65):
    x=-6+k*.19;h=.86+j*.64+.25*math.cos(x*(1+n%4*.21)+j+i)
    for l in range(6):
     t=l/5; v.append((x,h*math.sin(t*2.12)-.15,-3.55-1.43*j+.22*math.cos(x*2)+.37*math.sin(t*math.pi)))
     if k*l:u=k*6+l;f.append((u-7,u-1,u,u-6))
   W.mesh(v,f,[col,['#ffdac3','#ffe3d5','#adcce3'][n%3],col][j],smooth_=True)
  for k in range(15):
   x=(k-7)*.74
   y=.81+.31*math.cos(x+i)
   if n==2:
    if k<10:
     for h in (.66,2.4):W.add(ell(((k-4.5)*.77,h,-3.63),.39,.61,.36),'#fff8e4',res=.46)
   elif n in [3,6,14,19,26]:
    for u in [-.16,.16]:W.add(cap((x+u,.1,-3.19),(x+u+.12,y*(1.54 if n==14 else 1),-3.19),.14),cream if n==14 else '#ffd1ac',res=.33)
   elif n in [4,7,9,10,15,18,20,23,29]:
    for j in range(3):W.add(cap((x,y+.3*j,-3.27),(x+.79,.81+.31*math.cos(x+.74+i)+.3*j,-3.27),.124),[col,cream if n in [20,23] else '#ffc4ac',col][j],res=.34)
   elif n in [17,21,22,24]:
    yy=1.72+.57*math.sin(4*x)
    W.ball((x,yy,-3.3),.136,cream,prof='glow',res=.38)
    W.add(cap((x,yy,-3.3),(x+.74,1.72+.57*math.sin(4*(x+.74)),-3.3),.031),aqua,res=.23)
   else:
    for j in range(2):W.add(ell((x+j*.22,y+.4*j,-3.65),.43,.44,.43),[col,'#ffd3bb'][j],res=.36)
   W.ball((x,r.uniform(1.4,2.85),-3.06),.036+.05*r.random(),[cream,aqua][k%2],prof='glow',res=.3)
  for s in (-1,1):
   for k in range(7):W.add(ell((s*(2.92+k*.67),.12,-1.94-.4*(k%2)),.58,.47,.5),[col,'#ffcfb7',cream][k%3],res=.34)
 W.zone('all',0);W.mountains('soft')
 W.finish(bake=False)
