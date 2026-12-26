import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch25/src/_raw/props')
W1 = wood('#e8bc84', '#b8855a'); CAM, XANH, DO = '#f08a3c', '#2f86c0', '#e8604c'
BOT = lambda P_, n: mix('#dcb878', '#fff2d0', ss(n[:, 1]*.55+n[:, 2]*.4-n[:, 0]*.2+nz3(P_, 14)*.2, -.45, .8))     # bột nhào mịn
SAN = lambda P_, n: mix(BOT(P_, n), '#b98c50', ss(nz3(P_, 34, 3)*.8+nz3(P_, 70, 5)*.4, .18, .6)*.75)                  # bột sần
MI = lambda P_, n: mix('#dcae58', '#fff4cc', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.2, -.3, .85))
CHIN = lambda a='#d8963c', b='#ffdc8c': (lambda P_, n: mix(a, b, ss(n[:, 1]*.5+n[:, 2]*.3+nz3(P_, 26)*.5, -.4, .8)))
def child(p, c): bpy.context.view_layer.update(); c.parent = p; c.matrix_parent_inverse = p.matrix_world.inverted(); return c
def bi(c, r, col, us=9, vs=6, k=(1, 1, 1)):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*k[0]*np.sin(t)*np.cos(a), c[1]-r*k[1]*np.cos(t), c[2]+r*k[2]*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
def lat(name, segs, us=28, c=(0, 0, 0), pivot=None):
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out, pivot)
def ong(pts, r, col, n=6, name='o'):   # ống nhẹ theo đường cong; r số hoặc hàm(t)
    p = np.array(pts, float); m = len(p); T = np.gradient(p, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; up = np.array([0, 1., 0]) if abs(T[0][1]) < .9 else np.array([1., 0, 0]); a = np.cross(T[0], up); a /= np.linalg.norm(a); X = []
    for t in T: a = a-t*np.dot(a, t); a /= np.linalg.norm(a)+1e-9; X.append(a.copy())
    X = np.array(X); Y = np.cross(T, X); R = np.array([r(k/(m-1)) if callable(r) else r for k in range(m)])
    def f(u, v): i = np.round(v*(m-1)).astype(int); q = R[i][:, None]; return p[i]+q*(np.cos(u*2*math.pi)[:, None]*X[i]+np.sin(u*2*math.pi)[:, None]*Y[i])
    return grid(name, f, n, m, col, flip=False, jitter=0)
# ══ a · thau trộn bột: lòng thau cong; bột là khối tròn nhỏ hơn lòng thau nên thìa quay không vướng
def thau(c='#5ab0bc', band='#fffaf0'):
    return lat('to', [([(.0, 0), (.088, 0), (.094, .014)], c), ([(.094, .014), (.150, .050), (.180, .088)], c), ([(.180, .088), (.199, .124)], band), ([(.199, .124), (.209, .158)], c), ([(.209, .158), (.219, .163), (.216, .172), (.200, .167)], '#fffaf0'), ([(.200, .167), (.186, .110), (.140, .054), (.075, .020), (0, .018)], '#d8eef0')], 36)
def khoi(name, r, y0, h, col, n=30, lum=.0, sd=0):   # khối bột tròn trong thau
    def f(u, v):
        a = u*2*math.pi; t = v*math.pi; w = lum*np.sin(t)**1.5; rr = r*np.sin(t)**.7*(1+w*np.sin(a*5+sd)*np.sin(t*3+sd)); return np.stack([rr*np.cos(a), y0+h*(1-np.cos(t))/2*(1+w*1.3*np.sin(a*3+sd+t*2)), rr*np.sin(a)], 1)
    return grid(name, f, n, 14, col, flip=True)
def thia_():   # thìa gỗ: đầu nằm trong bột, cán chếch, quay quanh tâm thau
    t = sculpt('thia', [(ell((.045, .110, 0), .040, .058, .016, (0, 0, -20)), W1), (cap((.062, .150, 0), (.215, .40, 0), .0125, .015), W1), (cap((.200, .376, 0), (.215, .40, 0), .0165, .0165), DO)], .0062, tris_max=800); set_pivot(t, (0, .1, 0)); return t
@P('thau', elev=34)
def f():   # mẻ của Nồi: bột rời -> bột ướt -> cục dai như cao su (kéo sợi theo thìa)
    kho = fuse('kho', [khoi('k', .150, .040, .086, lambda P_, n: mix('#e8dcc8', '#ffffff', ss(n[:, 1]+nz3(P_, 20)*.4, -.2, .8)), lum=.05), sculpt('bo', [([box((.075*math.cos(a), .124, .075*math.sin(a)), .024, .014, .018, .006, (8, k*50, 10)) for k, a in enumerate((.8, 2.6, 4.6))], '#ffd45c')], .006, tris_max=300)])
    uot = khoi('uot', .152, .035, .100, SAN, lum=.05, sd=1); dai = [khoi('d', .140, .034, .150, lambda P_, n: mix('#c08c48', '#ffe0a0', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .8)), lum=.02, sd=2)]
    return [thau(), kho, uot, fuse('dai', dai), thia_()]
@P('keodai', elev=14)
def f():   # cục bột dai dính theo thìa khi nhấc lên
    return fuse('keo', [ong([(0, 0, 0), (.01, .06, 0), (.012, .14, 0), (.008, .22, 0), (0, .29, 0)], lambda t: .052*(1-t)**2+.018+.026*t**3, BOT, 10), bi((0, .31, 0), .056, BOT, 12, 9, (1, .8, .9)), ong([(-.06, 0, .02), (-.03, .10, .02), (-.02, .20, .01), (-.01, .29, 0)], lambda t: .022*(1-t)**2+.008, BOT, 7), ong([(.07, 0, -.01), (.045, .09, 0), (.03, .19, 0), (.012, .29, 0)], lambda t: .024*(1-t)**2+.008, BOT, 7), sculpt('t', [(cap((0, .30, 0), (.0, .56, .0), .013, .015), W1), (cap((0, .53, 0), (0, .56, 0), .0165), DO)], .006, tris_max=500)], pivot=(0, 0, 0))
@P('thaumoi', elev=34)
def f():   # mẻ mới: bột khô phủ trên, trộn thì vệt trắng nhỏ dần, còn khối bột mềm lổn nhổn vừa đủ
    mem = khoi('mem', .148, .034, .104, lambda P_, n: mix('#e8b860', '#fff0b8', ss(n[:, 1]*.5+n[:, 2]*.3+nz3(P_, 30)*.45, -.4, .8)), lum=.06, sd=3)
    bk = [fuse(f'kho{k}', [bi((.078*math.cos(a), .124, .078*math.sin(a)), .050, lambda P_, n: mix('#dcd8dc', '#ffffff', ss(n[:, 1]+nz3(P_, 26)*.3, -.1, .7)), 11, 7, (1, .55, .85))], pivot=(.078*math.cos(a), .118, .078*math.sin(a))) for k, a in enumerate((.9, 2.5, 4.0, 5.5))]
    bo = sculpt('bo', [([box((.050*math.cos(a), .136, .050*math.sin(a)), .026, .015, .020, .006, (8, k*50, 10)) for k, a in enumerate((1.7, 3.3, 4.8))], '#ffcf48')], .006, tris_max=300, pivot=(0, .11, 0))
    dai = khoi('dai', .140, .034, .150, lambda P_, n: mix('#c08c48', '#ffe0a0', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .8)), lum=.02, sd=2); return [thau('#f08a94'), mem]+bk+[bo, dai, thia_()]
def khay_(c='#8ca4b8'): return lat('khay', [([(0, 0), (.001, 0)], c)], 4) if 0 else sculpt('khay', [(box((0, .008, 0), .33, .008, .19, .02), c), ([box((0, .018, s*.186), .335, .013, .011, .008) for s in (-1, 1)]+[box((s*.326, .018, 0), .011, .013, .190, .008) for s in (-1, 1)], '#b8ccd8')], .0085, tris_max=900)
@P('khaydai', elev=34)
def f():   # mẻ bánh dai: phồng cứng, nâu sậm, nứt
    r = random.Random(4); o = []
    for k in range(6): x, z = -.21+.21*(k % 3), -.085+.17*(k//3); o += [ell((x, .040, z), .078, .026, .066, (0, r.uniform(0, 90), r.uniform(-5, 5)))]
    ck = [tube([(x-.05, .063, z+.01), (x-.01, .068, z-.012), (x+.04, .064, z+.014)], .0045) for x, z in ((-.21, -.085), (0, -.085), (.21, -.085), (-.21, .085), (0, .085), (.21, .085))]
    return [khay_(), sculpt('banh', [(o, CHIN('#a8642c', '#e0a458')), (ck, '#7a4424')], .0062, tris_max=2000)]
@P('banhdai', elev=60)
def f():   # một chiếc bánh cứng để cầm: gốc ở giữa
    return sculpt('banh', [(ell((0, 0, 0), .095, .085, .026), CHIN('#a8642c', '#e0a458')), ([tube([(-.055, .02, .022), (-.01, -.005, .027), (.05, .018, .022)], .005), tube([(-.01, -.005, .027), (.0, -.05, .021)], .0045)], '#7a4424')], .0056, tris_max=900)
def sao5(x, z, y0, h, s, a0=90): return extr(star(.076*s, .046*s, 5, a0), h, (x, y0, z), rot=(-90, 0, 0))
@P('khaysao', elev=34)
def f():   # khay sao: sống (nhạt) và chín (vàng)
    q = [(-.21+.21*(k % 3), -.085+.17*(k//3), 90+8*(k % 3)) for k in range(6)]
    return [khay_('#6c94b0')]+[sculpt(nm, [([sao5(x, z, .030, .028, 1.05, a) for x, z, a in q], c)], .0052, tris_max=1700) for nm, c in (('song', lambda P_, n: mix('#f0d8a0', '#fff8e0', ss(n[:, 1], .0, .9))), ('chin', CHIN('#d08434', '#ffd888')))]
@P('diasao', elev=34)
def f():   # đĩa bánh mới, một chiếc bẻ đôi rơi vụn
    CH = CHIN('#d08434', '#ffd888'); r = random.Random(5); d = lat('dia', [([(.09, 0), (.10, .002)], '#3c80a6'), ([(.10, .002), (.19, .028), (.20, .032)], '#fffdf6'), ([(.20, .032), (.212, .037)], '#e8705c'), ([(.212, .037), (.20, .038), (.10, .014), (0, .014)], '#fffdf6')], 34)
    s = sculpt('sao', [([sao5(x, z, y, .026, 1.0, a) for x, z, y, a in ((-.07, -.05, .034, 90), (.08, -.05, .034, 70), (.0, .07, .034, 110), (-.02, -.01, .062, 96), (.06, .02, .062, 60))], CH)], .0054, tris_max=1700)
    v = sculpt('vun', [([ell((r.uniform(-.13, .13), .030, .115+r.uniform(-.02, .03)), .011, .008, .010, (r.uniform(0, 90), 0, 30)) for _ in range(7)], CH)], .0045, tris_max=350); return [d, s, v]
@P('khucgam', elev=30)
def f():   # bánh dành cho cún trong đĩa riêng
    return [lat('bat', [([(.115, 0), (.12, .004), (.108, .05)], '#3c80a6'), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], '#fffaf0')], 24), sculpt('x', [([cap((-.045, .078, z), (.045, .080, z*.6), .017) for z in (-.02, .025)]+[ball((a*.05, .08+.004*b, z+b*.012), .017) for a in (-1, 1) for b in (-1, 1) for z in (-.018, .024)], CHIN('#c8843c', '#f8d088'))], .0052, tris_max=800)]
# ══ b · hai cục bột trên hai thớt, đồ kéo có tay cầm, sợi mì gập đôi, bảng số
def thot(c): return sculpt('thot', [(box((0, .014, 0), .27, .014, .175, .02), W1), (box((0, .014, .178), .272, .015, .010, .006), c), (box((0, .014, -.178), .272, .015, .010, .006), c)], .008, tris_max=700)
def cuc(name, col, r=.112, lum=.05, h=.150, sd=1): q = khoi(name, r, .028, h, col, 26, lum, sd); set_pivot(q, (0, .028, 0)); return q
def hat_(r_, n, sd):   # bột khô dính lấm tấm
    q = random.Random(sd); return fuse('x', [bi((r_*math.cos(a)*b, .034+h, r_*math.sin(a)*b), q.uniform(.008, .015), '#fffdf4', 6, 4) for a, b, h in [(q.uniform(0, 6.28), q.uniform(1.0, 1.5), 0) for _ in range(n)]])
@P('cuca', elev=30)
def f(): return [thot(CAM), cuc('san', SAN, lum=.075), hat_(.118, 9, 2)]
@P('cucb', elev=30)
def f(): return [thot(XANH), cuc('san', SAN, lum=.075), cuc('min', BOT, .118, .006, .146, 3), hat_(.118, 9, 2)]
def tay(s, c):   # tay cầm gỗ kẹp đầu bột
    return sculpt('t', [(cap((s*.075, .06, -.07), (s*.075, .06, .07), .021), W1), (cap((s*.075, .06, -.082), (s*.075, .06, -.055), .024), c), (cap((s*.075, .06, .055), (s*.075, .06, .082), .024), c)], .0074, tris_max=600)
def dau(s, col, rach):   # cục bột ở đầu, phía trong là mép rách (A) hay mép thon (B)
    o = [bi((s*.045, .058, 0), .055, col, 14, 9, (.95, .85, 1.25))]
    if rach: o += [ong([(s*.01, .055, z), (s*(-.03-.022*(k % 2)), .053, z*1.05)], lambda t: .019*(1-t)+.003, col, 6) for k, z in enumerate((-.042, -.015, .014, .040))]
    return fuse('d', o)
def mang(name, w0, w1, col, sag=.012, lo=0):   # màng bột giữa hai tay cầm: rộng 1 đơn vị theo x (co giãn bằng size)
    def f(u, v): x = u-.5; k = 1-(2*x)**2; hw = w0+(w1-w0)*k; z = (v*2-1)*hw; return np.stack([x, .056-sag*k+.003*np.sin(x*22)*np.cos(v*7), z], 1)
    a = grid('m', f, np.linspace(0, 1, 19), np.linspace(0, 1, 9), col, wrap=False, flip=True, jitter=0); b = grid('m', lambda u, v: f(u, v)-np.array([0, .012, 0]), np.linspace(0, 1, 19), np.linspace(0, 1, 9), col, wrap=False, flip=False, jitter=0); q = fuse(name, [a, b], pivot=(0, .05, 0)); return q
def keo(c, col, rach, w1): L = fuse('trai', [tay(-1, c), dau(-1, col, rach)]); R = fuse('phai', [tay(1, c), dau(1, col, rach)]); return [L, R, mang('mang', .052, w1, col if rach else (lambda P_, n: mix('#f0cc88', '#fffaf0', ss(1-np.abs(P_[:, 0])*2.1+np.sin(P_[:, 2]*150)*.12, .0, .8))))]
@P('keoa', elev=40, azim=0)
def f(): return keo(CAM, SAN, True, .040)
@P('keob', elev=40, azim=0)
def f(): return keo(XANH, BOT, False, .060)
SOI = (1, 2, 4, 8, 16, 32, 64)
def bosoi(n):   # n sợi nằm dọc x, dài .96; từ 32 sợi xếp hai lớp
    r = .062*n**-.52; lop = 1 if n < 32 else 2; m = n//lop; out = []; q = random.Random(n)
    for L in range(lop):
        for k in range(m):
            z = (k-(m-1)/2)*r*(2.06 if n < 8 else 2.45)+(r if L else 0); ph = q.uniform(0, 6); y = r+L*r*1.7; ns = 7 if n < 32 else 5
            out.append(ong([(-.48+.96*t, y*(1 if .08 < t < .92 else 1.0)+(.012*math.sin(math.pi*t)*(n > 4))*q.random(), z*(.55+.45*math.sin(math.pi*min(1, max(0, t))) ** .35 if m > 2 else 1)+.35*r*math.sin(t*7+ph)) for t in np.linspace(0, 1, ns)], r, MI if n < 8 or (k+L) % 2 else (lambda P_, m_: mix('#c08a34', '#f2cc7c', ss(m_[:, 1]*.6+m_[:, 2]*.4, -.3, .85))), 9 if n < 8 else 6 if n < 16 else 4 if n < 32 else 3))
    W_ = m*r*.58; out += [bi((s*.50, .036, 0), .050, BOT, 12, 8, (1.0, .72, max(1.0, W_/.050))) for s in (-1, 1)]
    return fuse(f'n{n}', out, pivot=(0, 0, 0))
@P('soimi', elev=40, azim=0)
def f(): return [bosoi(n) for n in SOI]
CHU = {'1': [[(.0, .8), (.22, 1), (.22, 0)]], '2': [[(0, .78), (.08, .95), (.25, 1), (.43, .92), (.48, .74), (.40, .52), (0, 0), (.5, 0)]], '3': [[(0, .90), (.22, 1), (.44, .88), (.42, .62), (.18, .53), (.44, .44), (.48, .18), (.24, 0), (0, .10)]], '4': [[(.36, 0), (.36, 1), (0, .32), (.54, .32)]], '6': [[(.42, .95), (.20, .84), (.04, .55), (.02, .25), (.16, .02), (.36, .02), (.48, .22), (.42, .44), (.24, .52), (.05, .36)]], '8': [[(.25, .54), (.06, .70), (.08, .92), (.25, 1), (.42, .92), (.44, .70), (.25, .54), (.03, .34), (.05, .08), (.25, 0), (.45, .08), (.47, .34), (.25, .54)]]}
@P('bangso', elev=6, azim=0)
def f():   # bảng đếm số sợi: số thay theo từng lần gập
    b = sculpt('bang', [(box((0, .20, 0), .185, .135, .014, .02), '#3c80a6'), (box((0, .20, .010), .165, .115, .010, .014), '#fff8e6'), ([box((s*.10, .035, -.01), .014, .035, .05, .005) for s in (-1, 1)], '#c8925c')], .0085, tris_max=900, clay_amp=0); out = [b]
    for n in SOI:
        t = str(n); w = {'1': .26}; X = 0; pr = []; H = .15; tot = sum(w.get(c, .52)+.16 for c in t)-.16
        for c in t:
            for ln in CHU[c]: q = [((X-tot/2+a)*H, .125+b*H, .026) for a, b in ln]; pr += [cap(q[i], q[i+1], .0125) for i in range(len(q)-1)]
            X += w.get(c, .52)+.16
        out.append(sculpt(f's{n}', [(pr, DO if n > 1 else '#8c98a8')], .0045, tris_max=620, clay_amp=0))
    return out
# ══ c · hai mặt trống bột khổng lồ. Mặt trống nằm ngang ở y 0 (gốc ở giữa); nghiêng về máy quay khi đặt vào cảnh
LX = lambda P_, n: mix('#d85c10', '#ffb050', ss(n[:, 1]*.7+n[:, 2]*.3-n[:, 0]*.2, -.4, .8))
VG = lambda P_, n: mix('#e8a400', '#fff08c', ss(n[:, 1]*.7+n[:, 2]*.4-n[:, 0]*.3, -.3, .9))
TB = lambda P_, n: mix('#b4c8dc', '#ffffff', ss(n[:, 1]*.7+n[:, 2]*.35-n[:, 0]*.25, -.5, .7))
def trong(R, c, nen='#2f7ca4', e=0.):   # vành, thành, đáy
    return lat('trong', [([(0, -.272-e), (R*.96, -.27-e), (R+.03, -.20-e), (R+.045, -.05), (R+.05, .0)], c), ([(R+.05, .0), (R+.045, .035), (R+.01, .045), (R-.03, .035), (R-.045, .0)], '#ffd468'), ([(R-.045, .0), (R-.05, -.12-e), (R-.09, -.21-e)], nen), ([(R-.09, -.21-e), (R*.5, -.225-e), (0, -.225-e)], nen)], 48)
def loxo(p0, p1, r=.030, vong=4, th=.0125, col=LX, k=9):   # lò xo thẳng từ p0 tới p1
    a, b = np.array(p0, float), np.array(p1, float); d = b-a; L = np.linalg.norm(d); d /= L; up = np.array([0, 1., 0]); e = np.cross(d, up); e /= np.linalg.norm(e); m = vong*k+1; q = []
    for i in range(m): t = i/(m-1); g = 2*math.pi*vong*t; rr = r*min(1, t*8, (1-t)*8); q.append(a+d*L*t+rr*(math.cos(g)*up+math.sin(g)*e))
    return ong(q, th, col, 4)
RM = .86; ZS = (-.54, -.27, 0, .27, .54); RT = RM-.045
def tia(i, doc):   # một sợi lưới: bi vàng ở chỗ giao, lò xo cam ở giữa; doc = chạy theo z, nằm lớp dưới
    z = ZS[i]; h = math.sqrt(RT**2-z**2); nut = [x for x in ZS if abs(x) < h-.10]; q = [-h]+nut+[h]; y = -.050 if doc else .010; pt_ = lambda t: (z, y, t) if doc else (t, y, z); out = []
    for a, b in zip(q[:-1], q[1:]): g = .035; out.append(loxo(pt_(a+(g if a > -h else 0)), pt_(b-(g if b < h else 0)), .026, max(2, int((b-a)/.115)), .0125, k=6))
    if not doc: out += [bi(pt_(t), .056, VG, 9, 6) for t in nut]
    return fuse(f'{"d" if doc else "n"}{i}', out, pivot=(0, y, 0) if 0 else pt_(0))
def rac(seed, n, R, rmin, rmax, y=-.225, sep=.9):   # rải bóng tinh bột không chồng nhau
    r = random.Random(seed); L = []
    for _ in range(4000):
        if len(L) >= n: break
        s = r.uniform(rmin, rmax); a = r.uniform(0, 6.283); q = (R-s)*math.sqrt(r.random()); x, z = q*math.cos(a), q*math.sin(a)
        if all(math.hypot(x-X, z-Z) > (s+S)*sep for X, Z, S in L): L.append((x, z, s))
    return [((x, y+s*.95, z), s) for x, z, s in L]
@P('luoi', elev=50, azim=0)
def f():
    tb = fuse('tinhbot', [bi(c, s, TB, 9, 6) for c, s in rac(3, 28, RM-.13, .050, .082, y=-.325)])
    le = []; r = random.Random(8); chiem = []
    for k in range(3):   # lúc khô: lò xo co ngắn và bi vàng nằm rời, theo ba vùng
        o = []; a0 = 90+120*k
        for j in range(30):
            if len(o) >= (3 if j < 15 else 7) and j < 15: continue
            if len(o) >= 7: break
            a = math.radians(a0+r.uniform(-52, 52)); q = r.uniform(.12, .66); x, z = q*math.cos(a), q*math.sin(a)
            if any(math.hypot(x-X, z-Z) < .15 for X, Z in chiem): continue
            chiem.append((x, z))
            if len(o) < 3: g = r.uniform(0, 3.14); o.append(loxo((x-.085*math.cos(g), -.045, z-.085*math.sin(g)), (x+.085*math.cos(g), -.045, z+.085*math.sin(g)), .036, 3, .0140, k=6))
            else: o.append(bi((x, -.045, z), .050, VG, 9, 6))
        le.append(fuse(f'le{k}', o, pivot=(.40*math.cos(math.radians(a0)), -.045, .40*math.sin(math.radians(a0)))))
    tam = bi((0, -.12, 0), .012, '#2f7ca4', 5, 4); tam.name = 'tam'; set_pivot(tam, (0, 0, 0))
    soi = [tia(i, d) for d in (False, True) for i in range(5)]; [child(tam, s) for s in soi]
    return [trong(RM, '#3c80a6', e=.10), tb]+le+[tam]+soi
RQ = .74
BOX = ((0, 0), (.42, .10), (.15, .42), (-.30, .34), (-.45, -.06), (-.18, -.42), (.28, -.38))
@P('luoiq', elev=50, azim=0)
def f():   # bột bánh quy: bơ bọc quanh hạt bột, lưới chỉ có vài đoạn ngắn; mỗi cụm là một nút để vụn ra
    tb = fuse('tinhbot', [bi(c, s, TB, 11, 7) for c, s in rac(5, 20, RQ-.12, .045, .070)]); out = [trong(RQ, '#d8604c', '#2f7ca4'), tb]; r = random.Random(2)
    BO = lambda P_, n: mix('#f0b01c', '#fff2a0', ss(n[:, 1]*.7+n[:, 2]*.35-n[:, 0]*.25, -.35, .85))
    for k, (x, z) in enumerate(BOX):
        g = r.uniform(0, 6.28); o = [bi((x, -.015, z), .085, TB, 12, 8)]   # hạt bột trắng ở giữa, áo bơ vàng ôm quanh hở một góc
        o.append(sculpt('bo', [([ell((x+.088*math.cos(a), -.030, z+.088*math.sin(a)), .058, .050, .058) for a in np.linspace(g, g+5.0, 7)], BO)], .013, tris_max=420))
        a = g+5.65; p0, p1 = (x+.075*math.cos(a), .0, z+.075*math.sin(a)), (x+.175*math.cos(a), .0, z+.175*math.sin(a)); o += [loxo(p0, p1, .024, 2, .0115, k=7), bi((p1[0]+.03*math.cos(a), 0, p1[2]+.03*math.sin(a)), .034, VG, 9, 6)]
        out.append(fuse(f'm{k}', o, pivot=(x, -.02, z)))
    return out
@P('bong', elev=16)
def f():   # quả bóng nhún: múi đỏ kem, gốc ở tâm
    def c(P_, n): a = np.arctan2(P_[:, 2], P_[:, 0]); k = np.sin(a*3) > 0; q = np.where(k[:, None], hexrgb('#f0503c'), hexrgb('#fff8ea')); q = np.where((np.abs(P_[:, 1]) > .125)[:, None], hexrgb('#3c9cc8'), q); return mix(q, '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.5, .7, .98)*.5)
    us = sorted(set(np.round(np.concatenate([np.arange(6)/6-.002, np.arange(6)/6+.002, np.linspace(0, 1, 25)[:-1]]) % 1, 4))); return grid('bong', lambda u, v: np.stack([.145*np.sin(v*math.pi)*np.cos(u*2*math.pi), -.145*np.cos(v*math.pi), .145*np.sin(v*math.pi)*np.sin(u*2*math.pi)], 1), us, edges(13, (.17, .83)), c, flip=True, jitter=0)
def mat_(c, s):
    x, y, z0 = c; E = '#2c3458'; o = []
    def el(c, rx, ry, rz, col, us=9, vs=6):
        def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+rx*np.sin(t)*np.cos(a), c[1]+ry*np.sin(t)*np.sin(a), c[2]+rz*np.cos(t)], 1)
        return grid('e', f, us, vs, col, flip=True, jitter=0)
    A = np.linspace(math.pi, 2*math.pi, 7); o.append(ong([(x+s*.24*math.cos(a), y-s*.10+s*.20*math.sin(a), z0+s*.03) for a in A], s*.05, E, 5))
    for q in (-1, 1): o += [el((x+q*s*.44, y+s*.20, z0), s*.15, s*.20, s*.08, E), el((x+q*s*.44+s*.05, y+s*.28, z0+s*.07), s*.05, s*.055, s*.03, '#ffffff', 6, 4), el((x+q*s*.76, y-s*.08, z0-s*.06), s*.13, s*.08, s*.05, '#ff9cb0', 8, 5)]
    return o
@P('giot', elev=8, azim=0)
def f():   # giọt nước mặt cười, gốc ở tâm
    return fuse('giot', [sculpt('g', [([ball((0, 0, 0), .098), cap((0, .03, 0), (0, .175, 0), .080, .008)], lambda P_, n: mix('#2f8cd0', '#c8f0ff', ss(n[:, 1]*.6+n[:, 2]*.35-n[:, 0]*.35, -.35, .95)))], .0098, tris_max=700, clay_amp=0)]+mat_((0, .0, .092), .085))
if os.environ.get('GLASS'):
    J = {n: f for n, f, k in P.jobs}; P.jobs = []; P.out = '/tmp/25_glass'; os.makedirs(P.out+'/_shots', exist_ok=True); nm = lambda o: o.name.split('.')[0]
    def giu(ten, goc, bo):
        def f():
            ob = J[goc](); [bpy.data.objects.remove(o) for o in ob if nm(o) in bo]; bpy.context.view_layer.update(); return [o for o in list(bpy.context.scene.objects) if o.type == 'MESH']
        P.jobs.append((ten, f, dict(elev=58, azim=0)))
    giu('g_mi', 'luoi', ('le0', 'le1', 'le2')); giu('g_quy', 'luoiq', ())
P.run()
