"""props every chapter shares:  bpy311 props_chung.py -- [names]   -> /home/user/book/shared/_raw, then quantized to shared/models/props"""
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from sachlib import *
P = Props('/tmp/bo/raw')
PAGE = lambda P, n: mix('#fdf3d8', '#fffdf4', ss(n[:,2]+n[:,1]*.3, .1, .9))
TEAL = lambda P, n: mix('#2f7f92', '#5cb2bc', ss(n[:,1]+n[:,2]*.4+nz3(P,14)*.3, -.3, 1.1))
def seed_prims(c=(0,0,0), s=1.0, rot=0):   # hạt giống: hạt vàng có mầm cuộn
    x, y, z = c; a = math.radians(rot); q = lambda u, v, w=0: (x+(u*math.cos(a)-v*math.sin(a))*s, y+(u*math.sin(a)+v*math.cos(a))*s, z+w*s)
    return [([ell(q(0,0), .034*s, .044*s, .028*s, (0,0,rot)), cap(q(0,.02), q(.004,.052), .020*s, .006*s)], lambda P, n: mix('#f2a72e', '#fff3a6', ss(n[:,1]*.6+n[:,2]*.6, -.4, .9))), (tube([q(.002,.048), q(.010,.064,.002), q(.026,.070,.004), q(.034,.060,.006), q(.026,.052,.007)], .0052*s), '#7cc84c')]
@P('hat')
def f(): return sculpt('hat', seed_prims((0,0,0), 1.25), .0032, tris_max=900)
@P('sachbia')
def f():
    H, WD = .39, .645
    pr = [cap((s*(.05+.075*k), -H+.02, 0), (s*(.05+.075*k), H-.02, 0), .001) for s in (-1,1) for k in range(1)]
    cover = [box((0,0,-.014), WD+.028, H+.028, .014, .012)]
    pages = [box((s*(WD/2+.004), 0, .020), WD/2, H, .024, .014, (0, 0, 0)) for s in (-1, 1)]
    edge = lambda P, n: np.where((np.abs(n[:,2]) > .55)[:,None], mix('#fff6de', '#fffdf4', ss(np.abs(P[:,0]), 0, .3)), mix('#fff6dc', '#dcc594', ss(np.sin(P[:,2]*420), 0, 1)))
    cn = [box((s*(WD+.006), t*(H+.004), -.004), .045, .045, .020, .012) for s in (-1,1) for t in (-1,1)]
    bia = tilt(sculpt('bia', [(cover, TEAL), (pages, edge), (cn, GOLD), (cap((0,-H+.01,.028), (0,H-.01,.028), .006), '#d8bc88')], .0085, tris_max=2600, clay_amp=0, ao=0, jitter=0))
    # khung hoa văn mép trang và tranh nổi bên trái
    z = .049; fr = [box((s*.325, t*.335, z), .262, .0055, .004, .003) for s in (-1,1) for t in (-1,1)]+[box((s*.325+u*.262, 0, z), .0055, .335, .004, .003) for s in (-1,1) for u in (-1,1)]
    khung = tilt(sculpt('khung', [(fr, '#e0a850')], .0052, tris_max=1100, clay_amp=0))
    return [bia, khung]
@P('cay')
def f():
    T_, tips = canh(); pot = lathe(curve([(0,0), (.13,0), (.20,.10), (.215,.20), (.185,.29), (.205,.32), (.175,.325), (.16,.29), (0,.29)], 3))
    def potc(P, n): a = np.arctan2(P[:,0], P[:,2]); y = P[:,1]; w = np.sin(a*6+np.sin(y*40)*1.1); return np.where(((np.abs(y-.045) < .012) | (np.abs(y-.275) < .010) | ((w > .55) & (y > .08) & (y < .25)))[:,None], hexrgb('#3f74b8'), mix('#f4f8fc', '#ffffff', ss(n[:,1], -.4, .6)))
    chau = sculpt('chau', [(pot, potc), (ell((0,.292,0), .160,.022,.160), '#8a6a5c')], .0060, tris_max=3000)
    than = sculpt('than', [([cap(*b) for b in T_]+[cap((0,.28,0), (0,.34,0), .085, .050)], lambda P, n: mix('#8a6250', '#caa078', ss(n[:,0]*-.4+n[:,2]*.6+nz3(P*np.array([1,.3,1]), 22)*.6, -.5, .9)))], .0080, tris_max=2300)
    nu = join([sculpt('n', [([ell((x,y+.012,z), .0125,.018,.0125) for x, y, z in tips], lambda P, n: mix('#8fcf5c', '#e8f49c', ss(n[:,1], -.3, .9)))], .0052, tris_max=1500, clay_amp=.0004)], 'nu')
    return [chau, than, nu]
@P('trangbay')
def f():   # một trang sách bay đi, hai nửa vỗ như cánh
    out = []
    for s, nm in ((-1,'canhT'), (1,'canhP')): out.append(sculpt(nm, [(box((s*.115,0,0), .113,.150,.0065,.006), PAGE), ([box((s*.112,.085-.046*k,.0075), .078-.014*(k%2),.0052,.003,.002) for k in range(4)], '#7f93bc'), ([box((s*.118,t*.132,.0070), .092,.0040,.003,.002) for t in (-1,1)], '#e8b45c')], .0050, tris_max=620, pivot=(0,0,0), clay_amp=.0006))
    return out
P.run()
