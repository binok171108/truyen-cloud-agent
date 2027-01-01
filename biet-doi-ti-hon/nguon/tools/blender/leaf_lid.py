"""Ch04. One soft leaf, origin on its stalk at the brass pin. Run in nguon."""
import sys, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
sys.argv=['leaf_lid','--','napLa']
import anatomy
from anatomy import *

spec=json.loads(Path('ch04/src/junction.json').read_text())
rx,ry=spec['leaf']
offset=-spec['hingeOffset'][0]
begin('napLa')
# Sculpt an asymmetrical tapered blade from a metaball. The rim and the veins
# below use the same parameterisation so the blade can be resized at the stalk.
blob('86c660',(0,0,0, .48,.42,.076))
m=anatomy.parts[-1].data
xyz=K(V(anatomy.parts[-1]))
mid=(xyz.max(0)+xyz.min(0))*.5
axes=(xyz.max(0)-xyz.min(0))*.5
def surface(u,v,w):
    taper=1-.13*u-.21*u*u
    return (offset+rx*(u+.13*max(0,u)**6),
            ry*v*taper+.028*u+.048*u**4,
            .089*w+.018*u*u-.032*v*v)
for i,(u,v,w) in enumerate((xyz-mid)/axes):
    m.vertices[i].co=Bxyz(surface(u,v,w))
    col=mix('359b68','aadf68',ss(.36*u-.22*v+.8*w,-.49,1.04))
    col=mix(col,'ffe985',.24*ss(u,.3,.98))
    m.color_attributes['Col'].data[i].color_srgb=(*col,1)
m.update()
def vein(u,v,r):
    x,y,z=surface(u,v,math.sqrt(max(0,1-u*u-v*v)))
    return x,y,z+.001,r
for side in [-1,1]:
    for j,u in enumerate([-.69,-.35,-.01,.30]):
        up=[.56,.80,.74,.50][j]*side
        curve('cde988',.014,vein(u,0,.017),vein(u+.12,up*.21,.016),
              vein(u+.23,up*.67,.011),vein(u+.33,up,.006))
curve('f3ed9e',.022,(0,0,.016,.06),(.114,0,.032,.042),
      *[vein(u,0,.023-.014*u) for u in np.linspace(-.89,.97,14)])
# Rounded joint on the pivot, ornamental brass centre.
blob('4b9e72',(0,0,0,.121,.121,.06))
blob('f6ac47',(0,0,.058,.091,.091,.052))
blob('fff3be',(-.018,.019,.099,.035,.035,.016))
end(6100)
