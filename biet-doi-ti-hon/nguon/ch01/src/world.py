from pathlib import Path
import sys
ch=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ch.parent/'tools/blender'))
from worldlib import *
from lite import *
W=World(str(ch),zones=dict(a=-12,b=0,c=12),theme='spring',seed=8101,path='board',theme_over=dict(ground=['#91bf7b','#b1d989','#78ae71'], grass=['#d1e79e','#acd688','#7ab978','#599671'],density=.72,leaf=['#448b76','#68ac7c','#94c974','#c5de88']))
track(W);small(W,1.0)
W.zone('a')
W.room(0,-1.28,w=5.62,d=1.95,h=2.45,wall=('clapboard','#d8ece5'),floor=('deck','#f8d7a9'),roof=('tiles','#659bbe'),rtype='gable',rh=3.62,side=.24,ridge='#4a80a4',beam='#fff1d7')
W.window(-1.42,1.48,-3.13,1.22,1.14,shutters='#77b6bb',flowers=True)
W.door(.48,-3.14,w=1.12,h=2.03,col='#68aca8',arch=True)
W.picture(1.85,1.59,-3.11,.75,.52)
W.bench(.92,-2.19,w=1.85,col='#d99e70')
W.table(-1.66,-1.75,w=1.45,d=.65,h=.52,col='#eebf97',leg='#596b83')
for s in (-1,1):
    W.hanglamp(2.30*s,2.36,-1.60,'#ffbc73',.43)
    pt(W,2.76*s,-1.01,.245,.40,'#77bdb1','#fba4ab')
    hangpot(W,s*1.88,2.46,-1.55,fl='#ff96a7',drop=.4)
    W.fence(3*s,-2.3,8*s,-2.3)
    for j in range(8):
        shr(W,s*(3.5+j*.73),-1.7-.28*(j%2),.43+.1*(j%3),['#ffe8bc','#f895ac','#fdf8ec'][j%3])
    for x,z,h in ((3.65,-3.6,1),(5.9,-4.3,1.2),(7.5,-6.4,1.46),(8.3,-3.4,.78)):
        W.tree(s*x,z,h)
    for j in range(3):
        shr(W,s*(2.6+j*1.17),1.65,.37,'#fff0ba')
W.zone('b')
# A single leaf surface follows a waved centre line. Its midrib is raised.
def blade(x,z,h,bend,w,col):
    vs=[];faces=[]
    for i in range(10):
        t=i/9; radius=w*(.48+.65*math.sin(t*math.pi))*(1-t**4)+.003
        for j in [-1,0,1]:
            vs.append((x+bend*t**1.5+j*radius,h*(t+.09*math.sin(t*math.pi))-.05,z+.13*(1-j*j)-.28*t*t))
        if i:
            k=i*3
            for u in (0,1):faces.append((k-3+u,k-2+u,k+1+u,k+u))
    W.mesh(vs,faces,lambda P,n:mix('#5ca38b',col,ss(P[:,1],0,h)), 'foliage',bake=False,smooth_=True)
for k in range(49):
    x=-5.25+k*.226
    h=W.rs.uniform(1.05,3.35)*min(1,(k+8)/15)
    blade(x,-3.2-W.rs.uniform(0,2.8),h,W.rs.uniform(-1,1),.29,['#aad79a','#c4e4ac','#8acdbb'][k%3])
for k in range(20):
    x=-5+k*.55
    blade(x,-2.32,.72+.38*math.cos(k*2.5),W.rs.uniform(-.4,.4),.15,'#b8dda2')
for s in (-1,1):
    for j in range(4):
        blade(s*(2.7+j*.46),1.57,.45+j*.17,-s*.26,.14,'#a5cd85')
        shr(W,s*(2.97+j*.78),-1.7,.48,'#ffeaaa')
    for k in range(3):W.tree(s*(3.7+k),-8.45,1.65)
W.zone('c')
W.sea(-5.95,15,('#fbd6cc','#fde6db','#eeb5b7'))
# Continuous scalloped gum ridge and open lamplit ceiling above the tooth line.
for j in range(3):
    V0=[];F=[]
    for i in range(61):
        x=-6+i*.35
        top=1.05+.29*j+.22*math.cos(x*1.68+j)
        for k in range(6):
            t=k/5
            V0.append((x,top*math.sin(t*2.1)-.16,-3.8-j*1.8-.45*math.cos(x*.88)+.54*math.sin(t*math.pi)))
            if k*i>0:
                u=i*6+k;F.append((u-7,u-1,u,u-6))
    W.mesh(V0,F,['#efa3ad','#f5bdc7','#da9bb7'][j],smooth_=True)
for k in range(15):
    x=-5.3+k*.90
    W.add(ell((x,1.13+.18*math.cos(k),-5.34),.57,.86,.46),'#fff1df',res=.48)
for s in (-1,1):
    for k in range(9):
        W.add(ell((s*(3+k*.68),.12,-1.95-.43*(k%2)),.6,.42,.45),['#ffbaba','#ef9da9','#ffd4bd'][k%3],res=.35)
        W.ball((s*(3.15+k*.55),.42+.5*(k%3),-3.5),.075,'#ffc977',prof='glow',res=.22)
W.zone('all',0)
W.mountains('soft')
forest_dry(W,.42)
W.trees=[t for t in W.trees if (abs(t[0]+12)>5 or t[2]<-8) and t[0]<3.5]
W.finish(bake='nobake' not in sys.argv)
