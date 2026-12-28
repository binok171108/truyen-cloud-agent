"""blender -b -t 2 --python-exit-code 1 -P tools/blender/vi_sinh.py -- outdir
Native editable metaballs. Bake skin weights and UV texture with the book's Fig exporter.
"""
import sys,os
from pathlib import Path
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from figlib import *

class MetaFig(Fig):
    def surface(self,key,strokes,paint,bone,tris,spacing,weights=None):
        mb=bpy.data.metaballs.new(key)
        mb.threshold=.35
        mb.resolution=mb.render_resolution=spacing
        ob=link(bpy.data.objects.new(key,mb))
        factor=1/math.sqrt(1-(mb.threshold/7)**(1/3))
        for pos,size in strokes:
            el=mb.elements.new(type='ELLIPSOID')
            el.co=B(pos)
            r=max(size)
            el.stiffness=7
            el.radius=r*factor
            el.size_x,el.size_y,el.size_z=size[0]/r,size[2]/r,size[1]/r
        self.part(key,None,paint,bone,tris=tris,weights=weights,occl=False,cull=False,
                  density=1 if weights else 2.3)
        self.parts[-1]['editable']=ob
    def _mesh(self,p):
        activate(p['editable'])
        bpy.ops.object.convert(target='MESH')
        ob=bpy.context.object
        smooth(ob,3,.44)
        return ob

def make(out,friend):
    reset()
    name='loikhuan' if friend else 'sauranh'
    yy=.171 if friend else .145
    j={'root':(None,(0,0,0)), 'spine':('root',(0,.092,0)), 'head':('spine',(0,.121,0)),
       'eyes':('head',(0,yy,.117)), 'mouth':('head',(0,yy-.04,.123))}
    for s,k in ((1,'A'),(-1,'B')):
        j['arm'+k]=('spine',(s*.129,.117,0))
        j['leg'+k]=('root',(s*.064,.052,0))
    f=MetaFig(name,j,tex=768)
    f.k=1
    def rig(P):
        x,y,z=P.T
        a=ss(abs(x),.119,.164)*ss(y,.06,.085)*(1-ss(y,.14,.183))
        l=(1-ss(y,.025,.070))*(1-a)
        h=ss(y,.057,.123)*(1-a-l)
        return dict(armA=a*(x>0),armB=a*(x<=0),legA=l*(x>0),legB=l*(x<=0),
                    head=h,spine=1-h-a-l)
    def skin(P,n):
        x,y,z=P.T
        u=abs(x)
        front=ss(z,.038,.090)
        c=mix('#f3a1a0' if friend else '#8765b7','#fbd8cc' if friend else '#a98ad6',ss(y,.02,.155))
        c=over(c,'#ffeede' if friend else '#d1aff5',.85*ss(y,.18,.305))
        c=over(c,'#fff3dc' if friend else '#d5bafa',soft(e2(x,y,0,.035,.089,.044),.003)*front)
        c=over(c,'#ff888d' if friend else '#f993bb',np.exp(-((u-.085)/.027)**2-((y-yy+.029)/.016)**2)*.92*front)
        for dx,dy,r in ((.071,-.026,.0038),(.084,-.022,.003),(.093,-.03,.0027)):
            c=over(c,'#fff5dd',soft(e2(u,y,dx,yy+dy,r,r),.001)*front)
        if friend:
            c=over(c,'#f59576',ss(y,.28,.34))
            c=over(c,'#ffbf5b',ss(y,.334,.362))
            c=over(c,'#ffedc4',ss(y,.369,.384))
            # A tiny sprout mark on the forehead.
            c=over(c,'#659880',soft(e2(u,y,.011,.244,.014,.006,39),.001)*front)
        else:
            c=over(c,'#8665ba',ss(y,.223,.27))
            for dx,dy,rx in ((.104,.191,.011),(.123,.171,.007),(.088,.211,.006)):
                c=over(c,'#d9bef5',soft(e2(u,y,dx,dy,rx,rx*.8),.001)*ss(z,0,.045))
        brow=yy+.045+(u-.049)*(-.19 if friend else .44)
        c=over(c,'#854955' if friend else '#583578',soft(e2(u,y-brow,.049,0,.015,.0037),.001)*front)
        return c
    body=[((0,.151 if friend else .128,0),(.144 if friend else .155,.14 if friend else .116,.124)),
          ((0,.102,.008),(.132,.083,.111))]
    for s in [-1,1]:
        body.extend([((s*.069,.033,.026),(.043,.033,.054)),
                     ((s*.144,.116,.006),(.038,.031,.037)),
                     ((s*.174,.097,.024),(.029,.035,.036))])
        if friend:
            for t in np.linspace(0,1,11):
                r=.013-.004*math.sin(t*math.pi)
                body.append(((s*(.042+.055*t*t),.27+.087*t,.013*t),(r,r,r)))
            body.append(((s*.101,.36,.014),(.022,.024,.021)))
        else:
            for a in (.22,.80,1.27):
                body.append(((s*.148*math.sin(a),.13+.108*math.cos(a),-.014),(.027,.037,.031)))
    f.surface('Corps',body,skin,'head',5950,.0032,rig)
    def iris(P,n):
        x,y,z=P.T
        u=x-np.sign(x)*.052
        v=y-yy
        c=mix('#8a5348' if friend else '#8756a4','#352939',ss(v,-.023,.009))
        c=over(c,'#302339',soft(e2(u,v,0,.004,.014,.021),.0007))
        for xx,vy,r in ((-.006,.011,.0062),(.007,-.006,.0029)):
            c=over(c,'#fffdfa',soft(e2(u,v,xx,vy,r,r),.0006))
        return c
    f.surface('Regard',[((s*.052,yy,.115),(.020,.027,.011)) for s in [-1,1]],iris,'eyes',1340,.00165)
    def smile(P,n):
        x,y,z=P.T
        v=y-yy+.040
        c=mix('#672b4b','#9d4060',ss(-v,-.003,.010))
        c=over(c,'#fe8992',soft(e2(x,v,0,-.011,.013,.007),.0007))
        if not friend:
            c=over(c,'#fffaed',soft(e2(abs(x),v,.008,.009,.006,.008),.00055))
        return c
    f.surface('Sourire',[((0,yy-.041,.123),(.020,.014,.008))]+
              [((s*.018,yy-.035,.122),(.007,.005,.006)) for s in (-1,1)],smile,'mouth',560,.0013)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/(name+'.blend')),copy=True,compress=True)
    arm=f.build(str(out/(name+'.glb')),webp_q=91)
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(out/(name+'-rig.blend')),copy=True,compress=True)
    (out/(name+'.png')).unlink()

if __name__=='__main__':
    out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
    out.mkdir(exist_ok=True,parents=True)
    for friend in (True,False): make(out,friend)
