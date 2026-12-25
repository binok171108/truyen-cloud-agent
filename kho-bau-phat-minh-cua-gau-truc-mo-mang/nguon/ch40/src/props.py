import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
P = Props('/home/user/book/ch40/src/_raw/props')
def lo(name, parts, res=.4, pivot=None):   # crisp trim made straight from the primitives
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); paint(o, col, ao=0, jitter=0); obs.append(o)
    ob = join(obs, name); vmat(ob, name)
    if pivot: q = B(pivot); ob.data.transform(Matrix.Translation(-Vector(q))); ob.location = q
    return ob
CR = '#fff6e4'
def tor(R, r, n=40, m=6, c=(0,0,0)):   # one closed ring facing the camera
    def mesh(bm):
        V_ = [(c[0]+(R+r*math.cos(2*math.pi*j/m))*math.cos(2*math.pi*i/n), c[1]+(R+r*math.cos(2*math.pi*j/m))*math.sin(2*math.pi*i/n), c[2]+r*math.sin(2*math.pi*j/m)) for i in range(n) for j in range(m)]
        claylib._put(bm, V_, [(i*m+j, i*m+(j+1)%m, ((i+1)%n)*m+(j+1)%m, ((i+1)%n)*m+j) for i in range(n) for j in range(m)])
    return dict(mesh=mesh, sdf=None)
# ── chiếc máy cầm tay đầu tiên, dáng riêng của truyện: khối to, góc tròn, ăng ten cứng, phím to
def pinblock(z0, name): return lo(name, [(box((0,.21,z0), .072,.115,.030,.014), '#5a9c74'), (box((0,.21,z0-.031), .050,.060,.004,.006), '#fff2c8'), ([box((0,.225,z0-.036), .020,.0055,.003,.002), box((0,.225,z0-.036), .0055,.020,.003,.002), box((0,.175,z0-.036), .020,.0055,.003,.002)], '#e8604c'), ([cyl((s*.03,.325,z0), (s*.03,.338,z0), .011) for s in (-1,1)], '#f0c65a')], .42)
@P('maygach')
def f():
    keys = [box((-.040+.040*i,.075+.036*j,.0555), .0145,.0125,.006,.005) for i in range(3) for j in range(4)]; col = {(0,2): 1, (1,1): 2, (2,3): 3}
    nodes = [sculpt('than', [(box((0,.215,.0), .083,.205,.050,.022), '#f2e2c0'), (box((0,.385,.012), .076,.036,.052,.018), '#e8705c'), (box((0,.022,.004), .086,.022,.054,.014), '#e8705c'), (cap((.050,.40,-.012), (.050,.60,-.012), .0125, .010), '#4a5a78'), (ball((.050,.605,-.012), .015), '#4a5a78'), (box((0,.205,-.044), .066,.118,.012,.008), '#b8a888')], .0068, tris_max=2600),
        lo('phim', [([box((-.040+.040*i,.075+.036*j,.0545), .0145,.0125,.006,.005) for i in range(3) for j in range(4) if (i,j) not in col], '#fffaf0'), (box((0,.250,.051), .058,.022,.004,.004), '#4a5a78'), ([box((-.035+.035*k,.250,.056), .010,.0025,.002,.001) for k in range(3)], '#ffb45c'), ([ball((-.030+.020*i,.352+.016*j,.0635), .0045) for i in range(4) for j in range(3)], '#a84838'), ([ball((-.024+.024*i,.022,.0585), .005) for i in range(3)], '#a84838')], .34)]
    for (i, j), k in col.items(): q = (-.040+.040*i, .075+.036*j, .0555); nodes.append(lo(f'p{k}', [(box(q, .0165,.0148,.009,.006), ('#ffc23c','#5cc48c','#5aaee0')[k-1])], .42, pivot=q))
    return nodes+[pinblock(-.062, 'pingan')]
@P('pin')
def f():
    o = pinblock(0, 'pin'); o.data.transform(Matrix.Translation(-Vector(B((0,.21,0))))); return o
@P('ongnghe')
def f(): return sculpt('ong', [(tube([(-.075,.0,0), (-.04,.022,0), (.04,.022,0), (.075,.0,0)], .0135), '#4a5a78'), ([ell((s*.078,-.010,0), .026,.022,.026) for s in (-1,1)], '#3c4a68')], .0042, tris_max=800)
# ── bốn chiếc máy: trên xe hơi, cầm tay, màn hình chạm có bút, mỏng
@P('mayxe')
def f():
    return [sculpt('than', [(box((0,.115,-.01), .165,.115,.105,.024), '#6f8f9c'), (box((0,.238,-.01), .150,.012,.092,.010), '#c89464'), (tube([(-.07,.245,-.01), (-.06,.285,-.01), (.06,.285,-.01), (.07,.245,-.01)], .012), '#8e6656'), (box((0,.115,.098), .140,.085,.008,.012), '#e8dcc0')], .0085, tris_max=2200),
        lo('mat', [([cyl((-.075,.135,.104), (-.075,.135,.116), .042)], '#fffaf0'), ([cap((-.075,.135,.118), (-.060,.165,.118), .004)], '#e8604c'), ([cyl((.055,.075,.104), (.055,.075,.120), .017), cyl((.10,.075,.104), (.10,.075,.120), .017)], '#4a5a78'), ([box((.075,.150+.018*k,.108), .038,.005,.004,.003) for k in range(3)], '#6f8f9c'), (tube([(-.165,.10,.03), (-.205,.08,.05), (-.205,.02,.07), (-.12,.012,.115)], .009), '#4a4a60')], .4),
        sculpt('ong', [(tube([(-.055,.262,.055), (-.03,.282,.055), (.03,.282,.055), (.055,.262,.055)], .012), '#3c4a68'), ([ell((s*.058,.256,.055), .022,.018,.022) for s in (-1,1)], '#3c4a68')], .0045, tris_max=700)]
@P('mayman')
def f(): return [sculpt('than', [(box((0,.125,0), .060,.125,.026,.014), '#5a6488'), (cap((.066,.07,.004), (.066,.205,.004), .0065), '#f2c45c')], .005, tris_max=1400), lo('man', [(box((0,.135,.0265), .047,.088,.003,.005), '#cfe8c8'), ([box((-.022+.022*(k%3),.195-.030*(k//3),.0305), .0075,.0085,.002,.002) for k in range(9)], '#5a8c7c'), (box((0,.085,.0305), .034,.012,.002,.002), '#8ab8a0'), (ball((0,.018,.027), .006), '#a8b0c8')], .34)]
@P('maymong')
def f(): return [sculpt('than', [(box((0,.105,0), .053,.105,.0095,.014), '#e8705c'), (ell((0,.168,-.010), .017,.017,.005), '#fff2dc'), (ell((0,.168,-.0145), .009,.009,.003), '#4a5a78')], .0045, tris_max=1300), lo('man', [(box((0,.105,.0092), .047,.097,.0022,.010), grad('#5ac0cc','#c4f0e8', .01,.2)), ([ell((0,.125,.0125), .022,.022,.003)], '#ffe08a'), ([ball((s*.008,.129,.0155), .0028) for s in (-1,1)], '#5a4658'), (tube([(.009*math.sin(t), .121-.006*math.cos(t), .0155) for t in np.linspace(-1.1,1.1,5)], .0016), '#5a4658'), ([box((-.027+.018*k,.035,.012), .0068,.0068,.002,.002) for k in range(4)], '#fffaf0')], .4)]
# ── xe buýt có cô đang gọi điện
@P('xebuyt')
def f():
    W_ = lambda x, w=.085: box((x,.455,.172), w,.085,.008,.018)
    return [lo('than', [(box((0,.215,0), .565,.115,.176,.030), '#4a9cb8'), (box((0,.445,0), .555,.140,.171,.045), '#fff4dc'), (box((0,.322,0), .568,.014,.179,.006), '#fffaf0'), (box((0,.592,0), .525,.024,.150,.020), '#e8705c'), (box((-.15,.625,0), .16,.018,.09,.012), '#fff0d0')], .5),
        lo('kinh', [([W_(-.40), W_(-.185), W_(.03)], '#bfe6f2'), ([W_(.245, .10)], '#fff2c4'), ([box((.455,.36,.174), .055,.19,.008,.012)], '#bfe6f2'), ([box((.562,.47,0), .006,.085,.13,.01)], '#bfe6f2'), ([ell((.558,.22,s*.11), .014,.026,.026) for s in (-1,1)], '#ffe49a'), ([box((0,.20,.178), .50,.010,.006,.003)], '#e8705c')], .4),
        lo('co', [(ell((.235,.452,.176), .048,.050,.016), '#f6cfa8'), ([ell((.235,.484,.176), .056,.032,.018), ell((.184,.448,.174), .016,.050,.014), ell((.286,.448,.174), .016,.050,.014)], '#8a4c3c'), ([ell((.235+s*.018,.450,.191), .0062,.0085,.003) for s in (-1,1)], '#3a2a36'), (tube([(.235+.012*math.sin(t), .436-.006*math.cos(t), .191) for t in np.linspace(-1.1,1.1,5)], .002), '#b8504c'), (box((.235,.386,.176), .052,.020,.012,.010), '#f2b84c'), (box((.296,.452,.186), .010,.034,.008,.004,(0,0,-10)), '#4a5a78'), (ball((.291,.418,.188), .012), '#f6cfa8')], .42),
        *[lo(f'banh{k}', [(cyl((x,.115,s*.150), (x,.115,s*.185), .112), '#47506a') for s in (-1,1)]+[(cyl((x,.115,.184), (x,.115,.190), .062), '#e8eef2')]+[([box((x,.115,.192), .045,.007,.003,.002), box((x,.115,.192), .007,.045,.003,.002)], '#8fa4b8')], .5) for k, x in ((1,-.34),(2,.33))]]
# ── sóng: ba vòng tròn đồng tâm; viền ô sáng lên; tia sáng chạy trong cáp
@P('song1')
def f(): return lo('song', [(tor(.30,.030,30), '#fff08c'), (tor(.55,.025,38), '#a4f4d4'), (tor(.80,.020,44), '#9cdcff')])
@P('vien1')
def f():
    R = 1.62; q = [(R*math.sin(k*math.pi/3), .012, R*math.cos(k*math.pi/3)) for k in range(7)]; return lo('vien', [([cap(q[k], q[k+1], .045) for k in range(6)], '#ffe45c')], .34)
@P('tia')
def f(): return lo('tia', [(ball((0,0,0), .062), '#fff4a0'), (tor(.085,.014,18), '#ffb43c')], .4)
@P('ro')
def f():
    weave = lambda P, n: mix('#e0b070', '#a87444', ss(np.sin(P[:,1]*150)*np.sin(np.arctan2(P[:,2]/.8,P[:,0])*18), 0, .6)*.7)
    return [sculpt('ro', [(lathe([(.105,0), (.145,.075), (.150,.088), (.132,.088), (.10,.018), (0,.018)], kz=.82), weave), (tube([(.148*math.cos(a), .09+.0*a, .121*math.sin(a)) for a in np.linspace(0, 2*math.pi, 26)], .011), '#c48c54')], .0062, tris_max=2200), sculpt('vai', [(ell((0,.032,0), .110,.022,.088), lambda P, n: np.where(((np.floor(P[:,0]*42)+np.floor(P[:,2]*42)) % 2 > .5)[:,None], hexrgb('#f49a8c'), hexrgb('#fff8ec')))], .0062, tris_max=900)]
P.run()
