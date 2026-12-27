# đồ vật chương 26
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
P = Props('/home/user/book/ch26/src/_raw/props')
def tranh():      # chú ngựa nhỏ thong thả trên con đường mòn quen thuộc
    N, N1 = '#b8744c', '#fff0d8'; z = .020
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#dcecfa', '#a8d0f0', -.16, .28)), (ell((0,-.150,-.002), .238,.100,.010), '#92c860'), ([ell((-.135,.20,.004), .046,.018,.008), ell((-.10,.214,.004), .032,.018,.008)], '#ffffff'),
        ([ell((.13,-.070,.004), .085,.050,.008), ell((-.15,-.068,.004), .070,.042,.008)], '#74b464'), ([ell((-.010,-.205,.008), .085,.024,.008), ell((.020,-.165,.008), .066,.020,.008), ell((-.005,-.130,.008), .050,.016,.008)], '#f2d8a4'),
        ([ell((-.015,.010,z), .092,.056,.026), cap((.050,.030,z), (.092,.112,z+.004), .034, .025), ell((.118,.122,z+.010), .044,.027,.024,(0,0,-24)), cap((.078,.146,z), (.076,.172,z), .010, .004), cap((.096,.150,z), (.098,.176,z), .010, .004)], N),
        ([cap((x,-.015,z+dz), (x+dx,-.112,z+dz), .017, .013) for x, dx, dz in ((-.075,-.016,.0), (-.050,.016,.008), (.030,-.012,.0), (.050,.026,.008))], N), ([cap((x,-.112,z+dz), (x,-.128,z+dz), .0145, .0155) for x, dz in ((-.091,.0), (-.034,.008), (.018,.0), (.076,.008))], '#6a4a48'),
        ([ell((.052+.012*k,.085+.020*k,z-.002+.004*(k%2)), .022,.020,.022) for k in range(-1,4)]+[cap((-.100,.022,z), (-.142,-.010,z), .017, .015), cap((-.142,-.010,z), (-.146,-.058,z), .015, .005)], '#6e4650'), (ell((.142,.106,z+.016), .022,.018,.018), N1), (ball((.116,.134,z+.031), .0062), '#33222c'),
        (box((-.020,.052,z+.004), .040,.014,.028,.010), '#4f9ac4')]
trang5(P, 26, tranh)
HO, HO1, KEM, SAO = '#ff94b4', '#e86c98', '#fff6e6', '#ffcf4c'
def chiec(x=0, s=1.0, c=HO, c1=HO1, lot=KEM, yaw=0, at=(0,0,0), sao=True):
    """một chiếc dép bông, gót ở z-, mũi ở z+; at = chỗ đặt"""
    R = lambda p: (at[0]+(p[0]*math.cos(yaw)+p[2]*math.sin(yaw)+x)*s, at[1]+p[1]*s, at[2]+(p[2]*math.cos(yaw)-p[0]*math.sin(yaw))*s); d = math.degrees(yaw)
    r = [([ell(R((0,.020,-.050)), .052*s,.020*s,.062*s,(0,d,0)), ell(R((0,.022,.045)), .058*s,.022*s,.072*s,(0,d,0))], c1), (ell(R((0,.040,-.045)), .040*s,.014*s,.052*s,(0,d,0)), lot),
         (ell(R((0,.050,.052)), .057*s,.042*s,.064*s,(0,d,0)), lambda P, n, c=c, c1=c1: mix(c1, c, ss(n[:,1], -.3, .7))), ([ball(R((.050*math.cos(a),.050+.046*math.sin(a),.006)), .0155*s) for a in np.linspace(.05, math.pi-.05, 7)], lot)]
    if sao: r.append((ell(R((0,.092,.058)), .020*s,.017*s,.020*s), SAO))
    return r
def soi(pts, r, col): return (tube(pts, r), col)
@P('dep')
def f():      # đôi dép bông của Doozie: 'doi' = hai chiếc, 'xo' = sợi len bung ở góc
    doi = sculpt('doi', chiec(-.062)+chiec(.062), .0062, tris_max=2300); r = np.random.default_rng(3); L = []
    for sx, x0, z0 in ((-1,-.108,.085), (1,.108,.085), (-1,-.085,.118), (1,.085,.118), (1,.110,.050)):
        p = np.array([x0,.040,z0]); q = [tuple(p)]
        for i in range(5): p = p+np.array([sx*.010+r.uniform(-.009,.009), r.uniform(-.008,.012), .009+r.uniform(-.008,.010)]); q.append(tuple(p))
        L.append(tube(q, .0036))
    return [doi, sculpt('xo', [(sum(L, []) if isinstance(L[0], list) else L, HO1)], .0040, tris_max=700, clay_amp=0)]
@P('xuong')
def f():      # khúc gặm cao su hình xương, xanh ngọc, giữa có đai kem (gốc ở giữa khúc)
    pr = [cap((-.105,0,0), (.105,0,0), .030, .030)]+[ball((s*.128, t*.033, 0), .043) for s in (-1,1) for t in (-1,1)]
    return sculpt('x', [(pr, lambda P, n: mix('#2f93b4', '#74d4e0', ss(n[:,1]*.7+n[:,2]*.4, -.6, .9))), ([cap((-.026,0,0), (.026,0,0), .0345, .0345)], '#fff4d8'), ([ell((0,-.004,.034), .012,.010,.006)]+[ell((.0125*k,.012-.004*abs(k),.034), .005,.006,.005) for k in (-1,0,1)], '#f0885c')], .0062, tris_max=1200)
def gio(col, col1, R=.215, H=.20):
    def c(P, n): a = np.arctan2(P[:,2], P[:,0]); return mix(col, col1, (np.sin(a*15+np.floor(P[:,1]/.034)*math.pi) > 0)*.55+.15*ss(-P[:,1], -.05, 0))
    vo = [(lathe([(0,0), (R*.86,0), (R,H), (R*.90,H), (R*.78,.03), (0,.03)], (0,0,0)), c), ([ring((0,H,0), R*.96, .017, n=26), ring((0,.012,0), R*.86, .013, n=24)], col1)]
    return vo
@P('gio')
def f():      # giỏ dép thấp: dép cũ đã xơ hết
    s = gio('#f2c67e', '#c88850'); d = []; S = []; r = np.random.default_rng(9)
    for k, (x, z, yaw, c, c1) in enumerate(((-.105,-.03,.5,'#8cc8e8','#4f94c0'), (.055,-.085,-.3,'#ffd468','#e8a03c'), (-.030,.090,1.2,'#a8dca0','#5fae7c'))): d += chiec(0, .98, c, c1, KEM, yaw, (x,.165+.012*k,z), False)
    for x, z, c in ((-.17,.05,'#4f94c0'), (-.10,.13,'#5fae7c'), (.02,.17,'#5fae7c'), (.10,.10,'#e8a03c'), (.13,-.01,'#e8a03c'), (-.19,-.03,'#4f94c0')):
        p = np.array([x,.215,z]); q = [tuple(p)]
        for i in range(5): p = p+np.array([x*.10+r.uniform(-.012,.012), r.uniform(-.016,.018), z*.10+r.uniform(-.008,.012)]); q.append(tuple(p))
        S.append((tube(q, .0042), c))
    return [sculpt('vo', s, .0085, tris_max=1500, clay_amp=.0003), sculpt('cu', d+S, .0070, tris_max=2300)]
@P('giocao')
def f():      # giỏ trên kệ cao: dép lành xếp gọn
    d = chiec(-.050, .95, '#8cc8e8', '#4f94c0', KEM, 0, (-.055,.13,-.075), False)+chiec(.050, .95, '#8cc8e8', '#4f94c0', KEM, 0, (-.055,.13,-.075), False)
    return [sculpt('vo', gio('#fff0cc', '#f0987c', .225, .17)+[([cap((s*.215,.15,0), (s*.225,.23,0), .012) for s in (-1,1)], '#f0987c')], .0085, tris_max=1600, clay_amp=.0003), sculpt('d', d, .0070, tris_max=1500)]
@P('bong')
def f(): return sculpt('q', [(ball((0,.070,0), .070), lambda P, n: mix(mix('#ff7a5c', '#ff9a78', ss(n[:,1], -.4, .9)), '#fff6e0', (np.abs(P[:,1]-.070+.35*P[:,0]) < .0165)*1.0)), (ell((.004,.100,.060), .016,.014,.006), '#ffd45c')], .0060, tris_max=800)
@P('duoi')
def f():      # đuôi bông của Pixie khi vẫy (phủ ngoài đuôi thật, trục ở gốc đuôi)
    return sculpt('v', [([cap((0,.010,-.048), (.004,.040,-.078), .026, .044), cap((.004,.040,-.078), (.018,.125,-.096), .046, .044), cap((.018,.125,-.096), (.034,.175,-.072), .044, .022)], lambda P, n: mix('#f0b478', '#fff6e4', ss(P[:,1]+.010*nz3(P, 90, 2), .105, .125)))], .0062, tris_max=900)
P.run()
