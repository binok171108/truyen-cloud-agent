import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch09/src/_raw/props')
FL, FL2, SK, SK2 = '#fff8e0', '#fbeebc', '#d8323c', '#f4604c'
SKIN = lambda P_, n: mix(mix(SK, SK2, ss(nz3(P_*np.array([1, .3, 1]), 26, 2), -.2, .8)), '#ffb48c', ss(n[:, 1]*.6+n[:, 2]*.5, .75, 1.05)*.6)
NAU = lambda P_, n: mix(mix('#a8703c', '#c98f54', ss(nz3(P_, 34, 3), -.4, .5)), '#8a5630', ss(nz3(P_, 60, 7), .35, .7)*.8)
def rev(name, prof, n, col, c=(0, 0, 0), flip=True):
    pr = np.array(prof, float); m = len(pr)
    def f(u, v): k = np.clip(np.round(v*(m-1)).astype(int), 0, m-1); t = u*2*math.pi; return np.stack([c[0]+pr[k, 0]*np.cos(t), c[1]+pr[k, 1], c[2]+pr[k, 0]*np.sin(t)], 1)
    return grid(name, f, n, m, col, flip=flip)
def orb(name, c, r, col, nu=10, nv=7, sy=1.0):
    def f(u, v): t = u*2*math.pi; o = v*math.pi; return np.stack([c[0]+r*np.sin(o)*np.cos(t), c[1]-r*sy*np.cos(o), c[2]+r*np.sin(o)*np.sin(t)], 1)
    return grid(name, f, nu, nv, col, flip=True)
def disc(name, F, col, n=30, vs=9, a0=0., a1=1.): # đĩa phẳng: F(x,y chuẩn hoá trong vòng tròn đơn vị)->toạ độ
    w = a0 == 0 and a1 == 1
    def f(u, v): t = (a0+(a1-a0)*u)*2*math.pi; return F(v*np.cos(t), v*np.sin(t))
    return grid(name, f, n, vs, col, flip=True, wrap=w)
# ── táo trên cành, táo rơi
def tao(c=(0, 0, 0), s=1.0, leaf=True):
    r = .085*s; x, y, z = c
    o = [(lathe(curve([(0, y+.012*s), (.03*s, y), (.062*s, y+.022*s), (.086*s, y+.075*s), (.082*s, y+.118*s), (.05*s, y+.143*s), (.018*s, y+.134*s), (0, y+.122*s)], 4), (x, 0, z)), SKIN), (cap((x, y+.12*s, z), (x+.010*s, y+.178*s, z), .006*s, .008*s), '#8a5a3c')]
    if leaf: o.append((ell((x+.042*s, y+.168*s, z+.006*s), .040*s, .008*s, .020*s, (12, 18, 24)), lit('#4c9c4c', '#a4d868')))
    return o
@P('tao')
def f(): return sculpt('tao', tao(), .0046, tris_max=900)
# ── lát táo tròn, có hình ngôi sao ở giữa
def star_in(x, y, r=.30):   # >0 bên trong cánh sao
    a = np.arctan2(y, x)+math.pi/2; q = np.hypot(x, y); return r*(.42+.58*np.abs(np.cos(a*2.5)))-q
def face_col(brown=False, k=1.0):   # màu mặt cắt theo toạ độ chuẩn hoá
    def g(X, Y, P_, n):
        q = np.hypot(X, Y); c = mix(FL, FL2, ss(q, .35, .92)); c = np.where((np.abs(q-.52) < .022)[:, None], hexrgb('#f0e4a8'), c); s = star_in(X, Y); c = np.where((s > 0)[:, None], hexrgb('#ecd8a0'), c)
        if brown: c = NAU(P_, n); c = np.where((s > 0)[:, None], hexrgb('#80502e'), c)
        return c
    return g
R = .128
def lat(vo, hot=True):
    def f():
        F = lambda z, r=R: (lambda x, y: np.stack([x*r, y*r+R, np.full(len(x), z)], 1)); g, b = face_col(), face_col(True); inv = lambda c: (lambda P_, n: c(P_[:, 0]/R, (P_[:, 1]-R)/R, P_, n))
        vs = edges(13, (.30, .52)); side = grid('v', lambda u, v: np.stack([np.cos(u*6.2832)*R*(1+.03*np.sin(v*math.pi)), np.sin(u*6.2832)*R*(1+.03*np.sin(v*math.pi))+R, -.016+.032*v], 1), 40, 4, SKIN)
        rim = grid('m', lambda u, v: np.stack([np.cos(u*6.2832)*R*(1-.055*v), np.sin(u*6.2832)*R*(1-.055*v)+R, np.full(len(u), .0162)], 1), 40, 2, SKIN)
        hats = [orb('h', (.036*math.cos(a), R+.036*math.sin(a), .017), .0075, '#6a4030', 6, 4, 1.5) for a in np.arange(5)*1.2566+math.pi/2]
        back = grid('b', lambda u, v: np.stack([-np.cos(u*6.2832)*R*v, np.sin(u*6.2832)*R*v+R, np.full(len(u), -.016)], 1), 24, 2, FL2, flip=True)
        trang = fuse('trang', [side, rim, back, disc('t', F(.0158, R*.95), inv(g), 60, vs), *hats])
        nau = fuse('nau', [disc('n', F(.0178, R*.945), inv(b), 48, edges(11, (.30,))), *[orb('h', (.036*math.cos(a), R+.036*math.sin(a), .019), .0075, '#4c2c24', 6, 4, 1.5) for a in np.arange(5)*1.2566+math.pi/2]])
        return [trang, nau]
    return f
P('lat1', elev=6, azim=-14)(lat('a')); P('lat2', elev=6, azim=-14)(lat('b'))
def gia(col, chanh=False):
    def f():   # khay nhỏ có thanh tựa; nhãn: đĩa trơn hoặc hình quả chanh
        o = [(box((0, .012, 0), .135, .012, .062, .010), col), (box((0, .030, .036), .125, .010, .009, .006), '#fffaf0'), ([cap((s*.075, .02, -.045), (s*.06, .20, -.085), .009) for s in (-1, 1)]+[cap((-.068, .13, -.070), (.068, .13, -.070), .008)], wood('#e2b07a', '#b07c50')), (box((0, .026, .066), .062, .024, .007, .006), '#fffaf0')]
        o.append((ell((0, .026, .073), .030, .017, .006), '#ffd02c') if chanh else (extr(circle(.016), .008, (0, .026, .073)), '#f0866c')); return sculpt('gia', o, .0058, tris_max=1100)
    return f
P('gia1', elev=14)(gia('#4a94b4')); P('gia2', elev=14)(gia('#f2b030', True))
@P('chau', elev=30)
def f():   # tô nước chanh và nửa quả chanh bên cạnh
    to = rev('to', [(0, 0), (.075, 0), (.085, .008), (.150, .078), (.158, .092), (.150, .096), (.142, .088), (.10, .05), (0, .05)], 30, lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) > .149)[:, None], hexrgb('#fffaf0'), np.where((n[:, 1] > .2)[:, None], hexrgb('#fffaf0'), hexrgb('#4a94b4'))))
    nuoc = rev('nuoc', [(.133, .076), (.10, .0775), (0, .078)], 26, lambda P_, n: mix('#ffe45c', '#fff6b0', ss(nz3(P_, 22), .1, .7)))
    ch = sculpt('c', [(ell((.205, .026, .055), .042, .040, .042), '#ffd22c'), (cyl((.205, .032, .055), (.205, .050, .055), .040), '#fff4b0'), ([ell((.205+.021*math.cos(a), .051, .055+.021*math.sin(a)), .013, .004, .008, (0, -math.degrees(a), 0)) for a in np.arange(7)*.8976], '#ffdc4c')], .0042, tris_max=700)
    return fuse('chau', [to, nuoc, ch])
@P('chanh', elev=-8)
def f():   # nửa quả chanh úp xuống để vắt (gốc ở mặt cắt)
    return sculpt('chanh', [(ell((0, .012, 0), .062, .070, .062), speck('#ffd62c', '#f4bc18', 90, .35)), (cap((0, .075, 0), (0, .092, 0), .016, .009), '#ffd62c'), (cyl((0, -.060, 0), (0, .004, 0), .066), '#fff6c0'), ([ell((.030*math.cos(a), -.060, .030*math.sin(a)), .019, .006, .012, (0, -math.degrees(a), 0)) for a in np.arange(8)*.7854], '#ffdc4c')], .0052, tris_max=900) if False else fuse('chanh', [rev('v', [(.064, 0), (.066, .012), (.058, .048), (.036, .076), (.017, .088), (.013, .102), (0, .106)], 26, speck('#ffd62c', '#f4bc18', 90, .35)), grid('m', lambda u, v: np.stack([np.cos(u*6.2832)*.064*v, np.zeros(len(u)), np.sin(u*6.2832)*.064*v], 1), 32, edges(9, (.82,)), lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) > .0525)[:, None], hexrgb('#fff8d0'), mix('#ffd838', '#fff2a0', (np.abs(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*4)) < .3)*.9)), flip=False)])
@P('dongho', elev=6)
def f():   # đồng hồ to để bàn: mặt số, một kim phút
    C = .165; T = [k*math.pi/6 for k in range(12)]
    than = sculpt('t', [(ring((0, C, 0), .135, .022, axis='z'), '#e8604c'), (cyl((0, C, -.028), (0, C, .004), .135), '#e8604c'), (cyl((0, C, .0), (0, C, .010), .128), '#fffdf4'), ([cap((s*.075, .04, -.005), (s*.105, .0, .0), .015, .012) for s in (-1, 1)], '#3c80a6'), ([ell((s*.062, .315, -.01), .042, .030, .034, (0, 0, -s*28)) for s in (-1, 1)], '#f0c45c')], .0062, tris_max=1700)
    num = [grid('q', lambda u, v, a=a, q=q: np.stack([math.sin(a)*(.112-(.024 if q else .013)*v)+(u-.5)*(.011 if q else .006)*math.cos(a), C+math.cos(a)*(.112-(.024 if q else .013)*v)-(u-.5)*(.011 if q else .006)*math.sin(a), np.full(len(u), .0145)], 1), 2, 2, '#3c5470', wrap=False, flip=True) for k, a in enumerate(T) for q in (k % 3 == 0,)]
    kim = sculpt('kim', [(cap((0, C-.018, .021), (0, C+.092, .021), .0075, .0045), '#2f7ca4'), (ball((0, C, .022), .015), '#e8604c')], .0036, tris_max=420, pivot=(0, C, .02))
    gio = sculpt('gio', [(cap((0, C, .017), (.050, C+.030, .017), .0085, .006), '#3c5470')], .0036, tris_max=200, pivot=(0, C, .017))
    return [fuse('than', [than, *num]), gio, kim]
# ── bông hoa táo trên đĩa nghiêng
def hoa(brown):
    def f():
        M = rotm((50, 0, 0)); O = np.array([0, .178, 0]); T = lambda p: p@M.T+O
        def petal(a, z0, c, r=.092):   # nửa lát: cung vỏ quay ra ngoài
            ca, sa = math.cos(a), math.sin(a); d = np.array([ca, 0, sa]); s = np.array([-sa, 0, ca]); ce = d*.118
            def F(h, k=1.0): return lambda u, v: T(ce+(np.cos((u-.5)*math.pi)*v*r*k)[:, None]*d+(np.sin((u-.5)*math.pi)*v*r*k)[:, None]*s*.92+np.stack([np.zeros(len(u)), h+.020*np.cos((u-.5)*math.pi)*v, np.zeros(len(u))], 1))
            out = [grid('p', F(z0, .93), 15, 4, c, wrap=False, flip=False)]
            if c is not NAU:
                def E(u, v): q = np.stack([np.cos((u-.5)*math.pi), np.zeros(len(u)), np.sin((u-.5)*math.pi)], 1); rr = r*np.where(v < .5, .93+.14*v, 1.); h = np.where(v < .4, z0+.0005, np.where(v < .8, z0-.001, z0-.016)); w = np.cos((u-.5)*math.pi); return T(ce+(q[:, 0]*rr)[:, None]*d+(q[:, 2]*rr)[:, None]*s*.92+np.stack([np.zeros(len(u)), h+.020*w, np.zeros(len(u))], 1))
                out.append(grid('e', E, 15, 4, SKIN, wrap=False, flip=False))
            return out
        ang = [k*math.pi/4+.39 for k in range(8)]; FC = lambda P_, n: mix(FL, FL2, ss(nz3(P_, 20), .1, .8)*.6)
        def mid(c, h): return grid('g', lambda u, v: T(np.stack([np.cos(u*6.2832)*.084*v, np.full(len(u), h), np.sin(u*6.2832)*.084*v], 1)), 30, edges(8, (.30,)), c)
        IM = np.linalg.inv(M.T); loc = lambda P_: (P_-O)@IM
        g0, g1 = face_col(), face_col(True); mc = lambda g: (lambda P_, n: g(loc(P_)[:, 0]/.084, loc(P_)[:, 2]/.084, P_, n))
        pl = [(0, .0), (.10, 0), (.13, .006), (.215, .026), (.236, .038), (.230, .044), (.21, .036), (.12, .016), (0, .014)]; pr = np.array(pl)
        def D(u, v): k = np.clip(np.round(v*(len(pl)-1)).astype(int), 0, len(pl)-1); return T(np.stack([pr[k, 0]*np.cos(u*6.2832), pr[k, 1]-.010, pr[k, 0]*np.sin(u*6.2832)], 1))
        dia = grid('d', D, 36, len(pl), lambda P_, n: np.where((np.hypot(loc(P_)[:, 0], loc(P_)[:, 2]) > .212)[:, None], hexrgb('#3c8cb4'), hexrgb('#bfe2ee')), flip=True)
        de = sculpt('de', [(cap((-.12, .010, .10), (.12, .010, .10), .012), wood('#e2b07a', '#b07c50')), ([cap((s*.10, .010, .11), (s*.10, .012, -.12), .011) for s in (-1, 1)]+[cap((s*.10, .012, -.11), (s*.07, .26, -.13), .010) for s in (-1, 1)]+[cap((-.10, .035, .125), (.10, .035, .125), .010)], wood('#e2b07a', '#b07c50'))], .0068, tris_max=700)
        trang = fuse('trang', [dia, de]+sum([petal(a, .030+.007*(k % 2), FC) for k, a in enumerate(ang)], [])+[mid(mc(g0), .046), grid('gv', lambda u, v: T(np.stack([np.cos(u*6.2832)*(.084+.004*v), np.full(len(u), .046-.02*v), np.sin(u*6.2832)*(.084+.004*v)], 1)), 26, 2, SKIN)])
        nau = fuse('nau', sum([petal(a, .0325+.007*(k % 2), NAU) for k, a in enumerate(ang)], [])+[mid(mc(g1), .048)])
        return [trang, nau]
    return f
P('diahoa', elev=20, azim=-8)(hoa(True)); P('diamoi', elev=20, azim=-8)(hoa(False))
@P('latcun')
def f():   # lát của Cún Bơ: không lõi, không hạt
    pts = [(math.cos(a)*.085, math.sin(a)*.085) for a in np.linspace(0, math.pi, 14)]+[(-.03, 0), (0, .022), (.03, 0)]
    return sculpt('lat', [(extr([(x*.94, y*.94) for x, y in pts], .030), lambda P_, n: mix(FL, FL2, ss(nz3(P_, 20), .1, .8))), (tube([(math.cos(a)*.083, math.sin(a)*.083, 0) for a in np.linspace(.03, 3.11, 16)], .0125), SKIN)], .0044, tris_max=900)
@P('khantay')
def f(): return sculpt('khan', [(box((0, 0, 0), .070, .058, .010, .008), check('#5a9cc4', '#fffaf0', 46)), (box((.03, -.02, .012), .042, .040, .008, .006, (0, 0, 12)), check('#5a9cc4', '#fffaf0', 46))], .0048, tris_max=600)
# ── máy ép trục vít
@P('ep', elev=10, azim=-12)
def f():
    W1, W2 = wood('#cf9860', '#a06c44', 22), wood('#e6bc84', '#b88a58', 26)
    kh = [(box((0, .30, 0), .46, .045, .34, .015), W1), ([box((s*.36, .14, z), .045, .14, .045, .01) for s in (-1, 1) for z in (-.24, .24)], W1), ([box((s*.40, .90, 0), .052, .60, .060, .012) for s in (-1, 1)], W1), (box((0, 1.52, 0), .52, .085, .095, .02), '#3c80a6'), (cyl((0, 1.41, 0), (0, 1.63, 0), .095), '#f0c45c'), (lathe([(0, .345), (.33, .345), (.345, .40), (.325, .40), (.31, .362), (0, .362)]), '#5a9cb4'), (box((0, .352, .36), .045, .012, .07, .006), '#5a9cb4')]
    nan = [box((math.cos(a)*.262, .62, math.sin(a)*.262), .012, .235, .030, .006, (0, -math.degrees(a), 0)) for a in np.arange(16)*math.pi/8]
    khung = sculpt('khung', kh+[(nan, W2), ([ring((0, y, 0), .272, .017) for y in (.46, .78)], '#3c80a6'), (cyl((0, .37, 0), (0, .70, 0), .235), lambda P_, n: mix('#e8b45c', '#c84c3c', ss(nz3(P_, 26), .15, .4)*.8))], .0145, tris_max=4200)
    vit = fuse('vit', [grid('v', lambda u, v: np.stack([np.cos(u*6.2832)*(.046+.012*np.sin(v*30*math.pi+u*6.2832)), .90+1.02*v, np.sin(u*6.2832)*(.046+.012*np.sin(v*30*math.pi+u*6.2832))], 1), 9, 61, lambda P_, n: mix('#f0d29c', '#a8744c', ss(-n[:, 1]*1.5+.2, 0, 1)), flip=True), sculpt('t', [(cap((-.40, 1.90, 0), (.40, 1.90, 0), .026), W2), (ball((0, 1.92, 0), .072), '#f0c45c'), ([ball((s*.41, 1.90, 0), .046) for s in (-1, 1)], '#e8604c')], .012, tris_max=700)], pivot=(0, 1.4, 0))
    dia = sculpt('dia', [(cyl((0, .855, 0), (0, .905, 0), .225), W1), (cyl((0, .90, 0), (0, .95, 0), .10), '#3c80a6')], .013, tris_max=500, pivot=(0, .855, 0))
    ch = rev('chau', [(0, 0), (.13, 0), (.15, .02), (.185, .19), (.196, .20), (.186, .205), (.174, .19), (.14, .03), (0, .03)], 26, lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]-.45) > .178)[:, None], hexrgb('#fffaf0'), hexrgb('#4a94b4')), (0, 0, .45))
    nuoc = fuse('nuoc', [rev('n', [(.150, .165), (.08, .167), (0, .168)], 24, lambda P_, n: mix('#f0c054', '#ffe49a', ss(nz3(P_, 20), 0, .6)), (0, 0, .45))], (0, .167, .45))
    tia = fuse('tia', [rev('t', [(.016, .06), (.013, .20), (.018, .34), (.022, .352), (0, .356)], 9, '#f4cc68', (0, 0, .43))], (0, .35, .43))
    return [fuse('khung', [khung, ch]), vit, dia, nuoc, tia]
# ── nhân vật nhỏ bên trong miếng táo
def tho(name, x, y, z, s=1.0, thuc=True, tm=900, vx=.0098):   # "thợ sơn": men của táo
    p = lambda a, b, c: (x+a*s, y+b*s, z+c*s); BL = '#2f7cae'
    o = [(ell(p(0, .15, 0), .092*s, .118*s, .078*s), BL), ([ell(p(q*.045, .025, .015), .045*s, .028*s, .055*s) for q in (-1, 1)], '#e8604c'), (ball(p(0, .325, .008), .100*s), '#ffd9b4'), (ell(p(0, .385, -.006), .106*s, .062*s, .106*s), '#ffc93c'), (ell(p(.0, .368, .085), .072*s, .012*s, .040*s), '#f2ac24'), ([ell(p(q*.058, .300, .088), .018*s, .011*s, .010*s) for q in (-1, 1)], '#f79c94')]
    if thuc: o += [([cap(p(-.085, .20, .02), p(-.15, .27, .06), .024*s, .022*s)], BL), ([cap(p(.085, .20, .02), p(.165, .26, .07), .024*s, .022*s)], BL), (cap(p(.165, .16, .08), p(.185, .40, .06), .012*s), '#c89060'), (cap(p(.186, .41, .06), p(.193, .475, .055), .034*s, .026*s), '#a8683c')]
    else: o += [([cap(p(-.085, .19, .02), p(-.03, .12, .085), .024*s, .022*s), cap(p(.085, .19, .02), p(.03, .12, .085), .024*s, .022*s)], BL), (cap(p(.17, .01, .05), p(.155, .25, .0), .012*s), '#c89060'), (cap(p(.155, .25, .0), p(.150, .31, .0), .032*s, .026*s), '#a8683c')]
    b = sculpt(name+'b', o, vx*s, tris_max=tm)
    if thuc: e = [orb('e', p(q*.036, .328, .104), .0145*s, '#2a3050', 7, 5, 1.25) for q in (-1, 1)]+[orb('w', p(q*.036+.005, .336, .117), .005*s, '#ffffff', 4, 3) for q in (-1, 1)]+[orb('m', p(0, .290, .102), .016*s, '#a83c40', 7, 4, .8)]
    else: e = [sculpt('e', [([cap(p(q*.036-.018, .326, .107), p(q*.036, .318, .110), .0052*s) for q in (-1, 1)]+[cap(p(q*.036, .318, .110), p(q*.036+.018, .326, .107), .0052*s) for q in (-1, 1)], '#2a3050')], .0042*s, tris_max=160), orb('m', p(0, .286, .104), .010*s, '#c05c5c', 6, 4, .7)]
    return [b]+e
def hop(x, y, z, s=1.0, brown=False):   # hộp màu: hộp tím mở nắp, viên trong
    b = [grid('h', lambda u, v: np.stack([x+np.array([.13, .15, .16, .135, .125, 0])[np.round(v*5).astype(int)]*s*np.sign(np.cos(u*6.2832))*np.abs(np.cos(u*6.2832))**.45, y+np.array([0, .19, .21, .21, .13, .13])[np.round(v*5).astype(int)]*s, z+np.array([.095, .11, .12, .095, .085, 0])[np.round(v*5).astype(int)]*s*np.sign(np.sin(u*6.2832))*np.abs(np.sin(u*6.2832))**.45], 1), 16, 6, lambda P_, n: np.where((P_[:, 1] > y+.195*s)[:, None], hexrgb('#ffffff'), hexrgb('#9478d0')), flip=True)] if not brown else []
    C = ('#8c5632', '#b87c48') if brown else ('#a8ecdc', '#f4fff8'); k = 1.06 if brown else 1.0
    return b+[orb('v', (x+dx*s, y+dy*s, z+dz*s), .046*s*k, lambda P_, n: mix(C[0], C[1], ss(n[:, 1]*.7+n[:, 2]*.4-n[:, 0]*.3, -.4, .9)), 7, 5) for dx, dy, dz in ((-.08, .20, .03), (.0, .205, .045), (.08, .20, .03), (-.04, .235, -.03), (.045, .24, -.02), (.0, .275, .01))]
# ── miếng táo khổng lồ: mặt trước mở, bốn ngăn; vết cắt ở phía trên
AX, BY, CY, EX, YC, ZB, ZF = 1.24, .86, .87, 2.7, 1.49, -.30, .28
TAP = lambda y: .955+.075*(y-CY)/BY-.05*np.clip((CY-y)/BY, 0, 1)**2
def out_pt(t, k=1.0): c, s = np.cos(t), np.sin(t); y = CY+BY*k*np.sign(s)*np.abs(s)**(2/EX); x = AX*k*np.sign(c)*np.abs(c)**(2/EX)*TAP(y); return x, y+np.where(s < 0, .075*np.exp(-(x/.26)**2), 0)
def halfw(y, k=.96): return AX*k*TAP(y)*np.clip(1-np.abs((y-CY)/(BY*k))**EX, 0, 1)**(1/EX)
CELL = {1: (-.80, -.50, -.265), 2: (.31, .60, .835)}   # x thợ, x vách, x hộp màu (hàng trên: 1 trái, 2 phải)
Y1, Y0 = .875, .245
def vach(name, x, y, h):   # vách ngăn mỏng, xanh ngọc, có nẹp
    return sculpt(name, [(box((x, y+h/2, -.02), .022, h/2, .235, .010), '#6cc4b4'), ([box((x, y+h*q, .222), .028, .016, .016, .006) for q in (.12, .5, .88)], '#fffaf0')], .014, tris_max=300, pivot=(x, y, -.02))
def to_khong_lo(anh=False):
    ta = math.asin(min(1., ((YC-CY)/BY)**(EX/2))); us = np.linspace(math.pi-ta, 2*math.pi+ta, 54)
    def band(u, v):
        t = (math.pi-ta)+u*(math.pi+2*ta); k = np.where((v < .30) | (v > .97), 1., np.where(v < .5, 1., .945)); j = np.round(v*3).astype(int); kk = np.array([1., 1.0, .945, .945])[j]; zz = np.array([ZB, ZF, ZF, ZB])[j]; x, y = out_pt(t, kk); return np.stack([x, y, zz], 1)
    vo = grid('vo', band, 60, 4, lambda P_, n: np.where((np.abs(P_[:, 0]/AX/TAP(P_[:, 1]))**EX+np.abs((P_[:, 1]-CY)/BY)**EX > .92)[:, None], SKIN(P_*.4, n), hexrgb('#f6dfa0')), wrap=False)
    FC = lambda P_, n: mix(mix('#fff0c0', '#fffbe8', ss(nz3(P_, 5), -.3, .5)), '#f4dc98', ss(nz3(P_, 16, 4), .45, .8)*.5)
    def bk(u, v): y = CY-BY*.985+(YC-CY+BY*.985)*v; return np.stack([halfw(y, .985)*(2*u-1), y, np.full(len(u), ZB+.012)], 1)
    lung = grid('lung', bk, 22, 14, FC, wrap=False); sau = grid('sau', lambda u, v: bk(1-u, v)*np.array([1, 1, 0])+np.array([0, 0, ZB]), 16, 10, SKIN, wrap=False)
    san = sculpt('san', [(box((0, .820, -.01), 1.150, .046, .275, .014), '#ffe9a8'), (box((0, .205, -.01), .86, .040, .275, .014), '#ffe9a8'), (box((0, .80, -.01), .062, .655, .275, .014), '#ffe9a8'), (ell((0, .82, .275), .125, .165, .030), '#f2dc9c'), ([ell((s*.045, .83, .305), .026, .055, .014, (0, 0, s*16)) for s in (-1, 1)], '#7a4a34')], .021, tris_max=900)
    dem = [grid('r', lambda u, v, a=a, b=b, y=y: np.stack([a+(b-a)*u, np.full(len(u), y), ZF-.005-(ZF-ZB-.02)*v], 1), 2, 2, '#fff6d8', wrap=False) for a, b, y in ((-1.10, -.06, .868), (.06, 1.10, .868), (-.84, -.06, .247), (.06, .84, .247))]
    duoi = tho('td1', -.62, Y0, .02, 1.0, False, 420, .014)+hop(-.225, Y0, .0, .95)+tho('td2', .28, Y0, .02, 1.0, False, 420, .014)+hop(.66, Y0, .0, .95)+[vach('vd1', -.415, Y0, .50), vach('vd2', .475, Y0, .50)]
    than = fuse('than', [vo, lung, sau, san, *dem, *duoi])
    tt = np.linspace(ta, math.pi-ta, 24); ox, oy = out_pt(tt); poly = [(x, y-(.17*math.exp(-(x/.22)**2))+.05*math.exp(-((abs(x)-.55)/.3)**2)) for x, y in zip(ox, oy)]
    nap = sculpt('nap', [(extr(poly, .60, (0, 0, -.01)), lambda P_, n: np.where((P_[:, 1] < YC+.030)[:, None], hexrgb('#fff2c4'), SKIN(P_*.4, n))), (cap((0, 1.54, 0), (.06, 1.86, 0), .030, .042), '#8a5a3c'), (ell((.27, 1.80, .02), .21, .030, .11, (20, 0, 20)), lit('#4c9c4c', '#a4d868'))], .024, tris_max=1100, pivot=(0, YC, 0))
    out = [than, nap]
    for k in (1, 2):
        xt, xv, xh = CELL[k]; x0, x1 = (-1.085, -.066) if k == 1 else (.066, 1.085); out.append(vach(f'vach{k}', xv, Y1, .555)); out.append(fuse(f'hop{k}', hop(xh, Y1, .0, 1.10), (xh, Y1, 0)))
        out.append(fuse(f'ngu{k}', tho('n', xt, Y1, .02, 1.12, False, 760, .011), (xt, Y1, .02)))
        def pan(z, c, seed, y0=.868, w=1.0):   # lớp sơn trên lưng ngăn, mép dưới gợn
            def g(u, v): y = YC-(YC-y0)*v; hw = halfw(y, .955); a = max(-hw.max(), x0) if k == 1 else x0; b = x1 if k == 1 else min(hw.max(), x1); xx = a+(b-a)*u; xx = np.clip(xx, -hw, hw); return np.stack([xx, y, np.full(len(u), z)], 1)
            return grid('p', g, 16, 9, c, wrap=False, flip=True)
        BR = lambda P_, n: mix(mix('#a46a38', '#c98f54', ss(nz3(P_, 7, 3), -.4, .5)), '#7e4c2a', ss(nz3(P_, 13, 7), .3, .7)*.8)
        flo = lambda c, y=.872: grid('s', lambda u, v: np.stack([x0+(x1-x0)*u, np.full(len(u), y), ZF-.006-(ZF-ZB-.03)*v], 1), 8, 5, c, wrap=False)
        if k == 1:
            out.append(fuse('thuc1', tho('t', xt, Y1, .02, 1.12, True, 900, .011), (xt, Y1, .02)))
            out.append(fuse('nau1', [pan(ZB+.022, BR, 1), flo(BR), *hop(xh, Y1, .0, 1.10, True)], (-.55, YC, 0)))
        else:
            dots = [disc('d', (lambda x, y, c=c, r=r: np.stack([c[0]+x*r*1.25, c[1]+y*r, np.full(len(x), ZB+.034)], 1)), BR, 12, 3) for c, r in (((.22, 1.30), .035), ((.70, 1.36), .045), ((.96, 1.18), .030))]; out.append(fuse('nau2', dots, (.56, 1.3, ZB)))
            CH = lambda P_, n: mix('#ffdc28', '#fff48c', ss(nz3(P_, 6, 5), -.1, .6)); drip = sculpt('g', [([cap((x, YC-.012, .262), (x, YC-.012-L, .272), .022, .030) for x, L in ((.13, .10), (.98, .07), (.055, .06))]+[cap((.02, YC, .25), (.10, YC, .262), .026)], '#ffd828')], .013, tris_max=360)
            out.append(fuse('chanh2', [pan(ZB+.026, CH, 2), flo(CH, .8735)], (.56, 1.2, ZB)))
    if anh: bo = ('nap', 'vach1', 'vach2', 'ngu1'); xoa = [o for o in out if o.name.split('.')[0] in bo]; out = [o for o in out if o not in xoa]; [bpy.data.objects.remove(o) for o in xoa]; out = out+[vach(f'x{k}', CELL[k][1], Y1, .06) for k in (1, 2)]
    return out
P('to', elev=5, azim=0)(to_khong_lo)
def oxy():   # bóng ô-xy: đi thành đôi
    C = lambda P_, n: mix('#d82c4c', '#ff9ca4', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.3, .1, 1.)); o = []
    for s in (-1, 1): o += [orb('b', (s*.066, .085, 0), .085, C, 16, 11)]+[orb('e', (s*.066+q*.026, .098, .078), .0125, '#2a2440', 6, 5, 1.25) for q in (-1, 1)]+[orb('m', (s*.066, .070, .081), .012, '#fff0f0', 7, 4, .7)]
    return fuse('oxy', o, (0, .085, 0))
def vic():   # vitamin C: viên cam có tay
    b = sculpt('b', [(ball((0, .11, 0), .10), speck('#ff9a24', '#ffb850', 40, .2)), ([cap((s*.085, .12, .02), (s*.165, .175, .05), .020, .024) for s in (-1, 1)]+[cap((s*.035, .03, .01), (s*.04, .0, .02), .022, .026) for s in (-1, 1)], '#ff8a1c'), (ell((.035, .215, 0), .045, .012, .024, (0, 0, 24)), '#5cb04c'), (extr([(math.cos(a)*r, math.sin(a)*r) for r, A in ((.040, np.linspace(.8, 5.48, 14)), (.024, np.linspace(5.48, .8, 14))) for a in A], .016, (0, .085, .096)), '#fffaf0')], .0072, tris_max=1100)
    return fuse('vic', [b]+[orb('e', (s*.032, .150, .088), .0125, '#2a3050', 7, 5, 1.25) for s in (-1, 1)], (0, .11, 0))
P('oxy', elev=6)(oxy); P('vic', elev=6)(vic)
@P('anh', elev=5, azim=0)
def f():   # chỉ để chụp ảnh cho Kính Mờ Bếp: vách đã vỡ, ô-xy và vitamin C có mặt
    out = to_khong_lo(True)
    for g, x, y, z, k in ((oxy, -.50, .93, .22, 1), (oxy, -.42, 1.66, .16, 1), (vic, .60, .90, .22, 1), (vic, .42, 1.55, .18, 1), (oxy, .76, 1.60, .16, 1)): o = g(); o.location = o.location+Vector(B((x, y, z))); out.append(o)
    return out
if __name__ == '__main__': P.run()
