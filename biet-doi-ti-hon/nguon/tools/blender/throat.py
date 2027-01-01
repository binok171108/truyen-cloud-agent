"""The two branches share a single fork. Coordinates are local to zone B (x=0)."""
from pathlib import Path
import math, json
import numpy as np
from worldlib import hexrgb, cyl, ell, lathe, mix, ss
from lite import shr, bulbline

def fork_of_slides(W):
    layout=json.loads((Path(W.out)/'src/junction.json').read_text())
    a,b=layout['hole']
    # From the throat of each tube to the outside of the rolled lip.
    # Only the blue, nearer opening has a hinged cover.
    for name,outer,inner,shadow,accent in (
        ('air','#6dc4ce','#4284ad','#284466','#d5f9ee'),
        ('food','#ff997e','#ca666a','#7c3c56','#ffe1a0')):
        x,y,z=layout[name]
        profile=[(.001,-2.13,shadow),(.58,-1.98,shadow),(.78,-1.31,shadow),
                 (.84,-1.02,inner),(.92,-.63,inner),(.94,-.54,shadow),
                 (.97,-.45,inner),(1,-.15,inner),(1,0,inner),
                 (1.045,.039,accent),(1.11,.057,accent),(1.19,.05,outer),
                 (1.31,-.003,outer),(1.42,-.114,outer),(1.45,-.32,outer),
                 (1.4,-.41,accent),(1.39,-.5,accent),(1.35,-.57,outer),
                 (1.25,-1.85,outer),(1.17,-2.13,inner)]
        vertices=[];faces=[];colors=[]
        slices=56
        for row,(r,d,c) in enumerate(profile):
            for k in range(slices):
                ang=2*math.pi*k/slices
                # Keep the inner bend clear of the terrain, even at the far end.
                vertices.append((x+a*r*math.cos(ang),y+b*r*math.sin(ang)-.125*max(0,-d-.3)**2,z+d))
                colors.append(hexrgb(c)*(.93+.07*math.sin(ang)))
                if row:
                    i=(row-1)*slices+k
                    j=(row-1)*slices+(k+1)%slices
                    faces.append((i,i+slices,j+slices,j))
        W.mesh(vertices,faces,lambda p,n:np.array(colors),smooth_=True)
        W.clear(x-.92,x+.92,z-2.25,z+.24)
        W.block(x,z-.72,.86,.73)
        W.add(ell((x,.04,z-.45),.97,.286,.84),lambda p,n:mix(inner,outer,ss(n[:,1],0,.83)),res=1.05)
        # A shallow, fluted slide leads into each tube. Its floor stays under the leaf.
        fx,fy,fz=layout['fork']
        vertices=[];faces=[];colors=[]
        for i,t in enumerate(np.linspace(0,1,19)):
            s=t*t*(3-2*t)
            cx=fx+(x-fx)*s
            cz=fz+(z-fz-.18)*t
            cy=fy+(.365-fy)*t
            for j,(u,h,c) in enumerate([(-1,-.19,inner),(-1,.059,outer),(-.89,.098,accent),(-.76,.043,outer),(-.47,.01,outer),(0,0,outer),(.47,.01,outer),(.76,.043,outer),(.89,.098,accent),(1,.059,outer),(1,-.19,inner)]):
                vertices.append((cx+u*(.275+.135*t),cy+h-.013*(name=='air'),cz))
                colors.append(hexrgb(c))
                if j and i:
                    k=i*11+j
                    faces.append((k-12,k-11,k,k-1))
        W.mesh(vertices,faces,lambda p,n:np.array(colors),smooth_=True)
        for side in (-1,1):
            shr(W,x+side*.96,z-.73,.35,'#fff3c4',n=4)
    # Stalk bearing. Its axis coincides with the napLa.glb origin.
    hx,hy,hz=np.add(layout['air'],layout['hingeOffset'])
    W.add(cyl((hx,hy,hz-.36),(hx,hy,hz-.018),.136),'#f4b154')
    fx,fy,fz=layout['fork']
    # The fork rests on a turned wooden post. The bread starts on its top.
    profile=[(.27,-.035),(.27,.035),(.257,.063),(.213,.084),(.172,.136),
             (.152,.29),(.17,.455),(.216,.5),(.213,.546),(.17,.567)]
    W.add(lathe(profile,(fx,0,fz-.095)),'#db9572',prof='wood',tex='planks',res=.9)
    top=[(.185,-.207),(.265,-.166),(.323,-.159),(.354,-.12),(.361,-.056),
         (.351,-.017),(.331,.003),(.001,.003)]
    W.add(lathe(top,(fx,fy,fz-.025)),
          lambda p,n:mix('#efa75b','#ffe49c',ss(p[:,1],fy-.1,fy-.01)),res=1.1)
    for px,pz,size in [(-1.36,-1.87,.23),(-1.07,-1.73,.17),(1.86,-2.38,.17),(2.15,-2.53,.25)]:
        shr(W,px,pz,size,'#ffe4a2',n=3)
    W.clear(-2.4,2.68,-6,-.5)
    # A green cutting with the two inset tunnels. Keep the opening silhouettes clear.
    for i,(px,pz,height) in enumerate([(-3.7,-5.7,1.3),(-1.74,-5.72,1.93),(.24,-5.74,1.41),(2.58,-6.31,1.96),(4.31,-5.14,1.34)]):
        W.add(ell((px,-.2,pz-.86),2.32,height+.2,1.34),['#98c184','#84b69a'][i%2],res=.79)
        shr(W,px,pz+.37,.55,'#ffdfac')
    for px,pz in ((-3.72,-3.75),(3.74,-4.02)):
        W.tree(px,pz,1.18,'birch')
        shr(W,px,pz+.84,.59,'#ffd19d')
    bulbline(W,(-3.68,3.13,-3.81),(3.79,3.02,-4.01),14,.44)
