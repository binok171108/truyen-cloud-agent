"""Native Blender Metaballs. No primitive mesh joins or voxel remeshing.
Only scalar distance functions from claylib are used to label paint regions.
"""
from pathlib import Path
import claylib as kit
from claylib import *
from claylib import _weights

def field(mask,*brushes):
 return dict(sdf=mask['sdf'],brushes=brushes)

def ell(c,sx,sy=None,sz=None,rot=(0,0,0)):
 sy=sy or sx;sz=sz or sx
 return field(kit.ell(c,sx,sy,sz,rot),('oval',c,(sx,sy,sz),rot))
def ball(c,r):return ell(c,r)
def cap(a,b,r,r1=None):
 r1=r1 or r
 if abs(r1-r)<.001:return field(kit.cap(a,b,r),('stroke',a,b,r))
 a=np.array(a); b=np.array(b)
 steps=max(3,math.ceil(np.linalg.norm(b-a)/max(.01,(r+r1)*.38)))
 return field(kit.cap(a,b,r,r1),*(('oval',a+(b-a)*t,[(r+(r1-r)*t)*.91]*3,(0,0,0)) for t in np.linspace(0,1,steps)))
def tube(pts,r):
 return [cap(a,b,r) for a,b in zip(pts,pts[1:])]
def ring(c,R,r,axis='y'):
 pts=[]
 for a in np.linspace(0,2*math.pi,max(16,round(4*R/r))+1):
  u,v=R*math.cos(a),R*math.sin(a)
  pts.append(np.array(c)+((u,v,0) if axis=='z' else (u,0,v)))
 return tube(pts,r)
def box(c,hx,hy,hz,r):
 # A broad, soft clay stroke swept along the long axis.
 h=np.array([hx,hy,hz]);k=h.argmax()
 q=h.copy(); q[k]=min(h[k],max(np.delete(h,k))*.7)
 count=max(2,int(1+2*h[k]/q[k]))
 def drag(t):
  p=np.array(c,float);p[k]+=(h[k]-q[k])*t
  return ('oval',p,q*.94,(0,0,0))
 return field(kit.box(c,hx,hy,hz,r),*(drag(t) for t in np.linspace(-1,1,count)))
def cyl(a,b,r,r1=None):
 a=np.array(a);b=np.array(b);i=np.abs(b-a).argmax()
 ext=np.array([float(r)]*3);ext[i]=max(.014,np.linalg.norm(b-a)*.58)
 return field(kit.cyl(a,b,r,r1),('oval',(a+b)/2,ext,(0,0,0)))
def lathe(profile,c):
 return box((c[0],c[1]+.125,c[2]),.08,.125,.08,.035)
def extr(poly,depth,c,rot=(0,0,0)):
 tips=poly[::2];r=np.linalg.norm(tips[0]);h=max(depth/2,.19*r)
 v=[('oval',c,(r*.54,r*.54,h),rot)]
 for x,y in tips:
  for t in (.52,.77,.93):
   p=np.array(c)+rotm(rot)@np.array([x*t,y*t,0])
   w=r*(.43-.33*t)
   v.append(('oval',p,(w,w,min(h,w)),rot))
 return field(kit.extr(poly,depth,c,rot),*v)

def metaball(name,parts,spacing):
 mb=bpy.data.metaballs.new(name)
 mb.threshold=.35;mb.resolution=mb.render_resolution=spacing
 ob=link(bpy.data.objects.new(name,mb))
 axes=Matrix(((1,0,0),(0,0,-1),(0,1,0)))
 scale=1/math.sqrt(1-(mb.threshold/7)**(1/3))
 for mask,_ in parts:
  for region in flat(mask):
   for typ,a,b,r in region['brushes']:
    if typ=='oval':
     rad=max(b)
     el=mb.elements.new(type='BALL' if min(b)==rad else 'ELLIPSOID')
     el.co=B(a);el.radius=rad*scale
     el.size_x,el.size_y,el.size_z=b[0]/rad,b[2]/rad,b[1]/rad
     el.rotation=(axes@Matrix(rotm(r))@axes.transposed()).to_quaternion()
    else:
     vec=Vector(B(b))-Vector(B(a))
     el=mb.elements.new(type='CAPSULE');el.co=Vector(B(a))+vec/2
     el.rotation=vec.to_track_quat('X','Z');el.radius=r*scale;el.size_x=vec.length/2
    el.stiffness=7
 activate(ob)
 return ob

def sculpt(name,parts,voxel,tris_max,clay_amp):
 folder=Path('metaball').resolve();folder.mkdir(exist_ok=True)
 edit=os.getenv('META_EDIT')
 if edit:
  assert edit==name
  bpy.ops.wm.open_mainfile(filepath=str(folder/(name+'.blend')))
  source,=[ob for ob in bpy.context.scene.objects if ob.type=='META']
  activate(source)
 else:
  source=metaball(name,parts,voxel)
 # Save a directly editable field before sampling its isosurface for PlayCanvas.
 bpy.context.preferences.filepaths.save_version=0
 if not edit: bpy.ops.wm.save_as_mainfile(filepath=str(folder/(name+'.blend')),compress=True,copy=True)
 print('META',name,len(source.data.elements),flush=True)
 bpy.ops.object.convert(target='MESH')
 ob=bpy.context.object
 assert ob.type=='MESH' and len(ob.data.vertices)>0,name
 smooth(ob,2,.46)
 clay(ob,.1/voxel,clay_amp)
 P=K(V(ob));kn=K(N(ob))
 _,W=_weights(P,parts,voxel*.45)
 col=np.zeros((len(P),3))
 for j,(_,c) in enumerate(parts):
  m=W[:,j]>.001
  col[m]+=W[m,j:j+1]*colfn(c)(P[m],kn[m])
 paint(ob,col)
 decimate(ob,min(1,tris_max/tris(ob))); shade_smooth(ob); vmat(ob,name)
 return ob
