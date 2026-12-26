import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch28/src/_raw/props')
def bi(c, r, col, us=10, vs=7, name='b'):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*np.sin(t)*np.cos(a), c[1]-r*np.cos(t), c[2]+r*np.sin(t)*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=True, jitter=0)
def tru(name, r0, r1, y0, y1, col, us=30, vs=2, a0=0., a1=360., flip=True):   # thành tròn mỏng (có thể chỉ một cung)
    A0, A1 = math.radians(a0), math.radians(a1); w = abs(a1-a0) >= 359.9
    def f(u, v): a = A0+(A1-A0)*u; r = r0+(r1-r0)*v; return np.stack([r*np.cos(a), y0+(y1-y0)*v, r*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=flip, jitter=0, wrap=w)
def dia(name, r, y, col, us=30, c=(0, 0), vs=3):
    def f(u, v): a = u*2*math.pi; return np.stack([c[0]+v*r*np.cos(a), y+0*v, c[1]+v*r*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=True, jitter=0)
def lat(name, segs, us=28, c=(0, 0, 0)):   # mặt tròn xoay sơn nét: mỗi đoạn [(điểm…), màu]
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out)
def cung(name, pts, col, us=40, a=(163., 377.), fl=False):   # mặt tròn xoay chỉ một cung ở phía sau
    q = np.array(pts, float); n = len(q); a0, a1 = map(math.radians, a)
    def f(u, v): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); b = a0+(a1-a0)*u; return np.stack([r*np.cos(b), y, r*np.sin(b)], 1)
    return grid(name, f, us, n, col, flip=not fl, jitter=0, wrap=False)
def mat_(c, s, ngu=False):   # mắt, má và miệng: lưới riêng nên nét rõ, nhìn về máy quay
    x, y, z0 = c; E = '#3c2844'; o = []
    def el(c, rx, ry, rz, col, us=9, vs=6):
        def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+rx*np.sin(t)*np.cos(a), c[1]+ry*np.sin(t)*np.sin(a), c[2]+rz*np.cos(t)], 1)
        return grid('e', f, us, vs, col, flip=True, jitter=0)
    A = np.linspace(math.pi, 2*math.pi, 7) if not ngu else np.linspace(0, math.pi, 7); mx, my, cy = (.24, .20, y-s*.08) if not ngu else (.18, .12, y-s*.42)
    def mo(u, v): t = v*math.pi+(math.pi if not ngu else 0); q = u*2*math.pi; k = s*.05; return np.stack([x+(s*mx+k*np.cos(q))*np.cos(t), cy+(s*my+k*np.cos(q))*np.sin(t), z0+s*.02+k*np.sin(q)], 1)
    o.append(grid('m', mo, 4, 8, E, jitter=0)); o.append(grid('m', mo, 4, 8, E, flip=True, jitter=0))
    for q in (-1, 1):
        o.append(el((x+q*s*.44, y+s*.20, z0), s*.15, s*.20 if not ngu else s*.09, s*.08, E)); o.append(el((x+q*s*.44+s*.05, y+s*(.28 if not ngu else .23), z0+s*.07), s*.05, s*.055, s*.03, '#ffffff', 6, 4))
        if not ngu: o.append(el((x+q*s*.78, y-s*.10, z0-s*.05), s*.15, s*.09, s*.06, '#ff8c94', 8, 5))
    return o

W1 = wood('#e2b07a', '#b07c50')
DONG = lambda P_, n: mix(mix('#b85c34', '#f09a64', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.2+nz3(P_, 5)*.2, -.6, .8)), '#ffe0b8', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.5, .66, .98)*.8)
BONG = lambda a='#8cc0dc', b='#ffffff': (lambda P_, n: mix(a, b, ss(n[:, 1]*.55+n[:, 2]*.5-n[:, 0]*.3, -.35, .75)))
THEP = lambda P_, n: mix('#8ea6c0', '#f4f8fc', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.3, -.4, .9))
# ══ bếp dã ngoại và nồi thủy tinh (dùng ở trại và ở chòi)
@P('beplua', elev=24)
def f():
    than = sculpt('than', [(cyl((0, 0, 0), (0, .034, 0), .15, .145), '#4a94b0'), (cyl((0, .034, 0), (0, .046, 0), .085), '#5c6d86'), ([box((.105*math.cos(a), .058, .105*math.sin(a)), .045, .030, .008, .004, (0, -math.degrees(a), 0)) for a in (.5, 2.07, 3.64, 5.21)], '#5c6d86'), (cyl((0, .016, .14), (0, .016, .168), .020), '#e87a64')], .006, tris_max=1100)
    T = lambda P_, n: mix(mix('#5cb0f0', '#ffb03c', ss(P_[:, 1], .050, .068)), '#fff0a0', ss(P_[:, 1], .070, .086))
    lua = sculpt('lua', [([cap((.070*math.cos(a), .046, .070*math.sin(a)), (.074*math.cos(a), .080, .074*math.sin(a)), .013, .004) for a in np.linspace(0, 2*math.pi, 9, endpoint=False)], T)], .0045, tris_max=700, pivot=(0, .045, 0))
    return [than, lua]
R, H, NW = .165, .215, .155
def nuocn(name, y=NW): return fuse(name, [tru('s', R*.90, R*.945, .016, y, lambda P_, n: mix('#7cc8e4', '#c0ecf8', ss(P_[:, 1], .02, y)), 20, 4, 180, 360, flip=False), dia('m', R*.94, .0165, '#7cc8e4', 26), dia('t', R*.94, y, '#c4ecf8', 28)], pivot=(0, .016, 0))
def nhom(name, L, col, us=9, vs=6): return fuse(name, [bi((q*R*math.cos(a), y, q*R*math.sin(a)), s, col, us, vs) for q, a, y, s in L], pivot=(0, .02, 0))
def nkque(p0, p1, name='nk'):   # nhiệt kế que dài, đầu tròn
    p0, p1 = np.array(p0, float), np.array(p1, float); d = (p1-p0)/np.linalg.norm(p1-p0); q = lambda t: tuple(p0+(p1-p0)*t); f = lambda t: tuple(p0+(p1-p0)*t+np.array([0, 0, .009]))
    return sculpt(name, [(cap(q(0), q(.86), .010), '#e4f2f8'), (cap(f(.05), f(.60), .0055), '#e8483c'), (ball(q(.0), .015), '#e8483c'), (cap(q(.84), q(1), .015), '#3c80a6'), (ball(q(1.02), .019), '#ffc84c')], .0038, tris_max=800)
@P('noik', elev=12)
def f():
    kim = [lat('day', [([(0, 0), (R*.92, 0), (R*1.01, .010), (R*1.0, .016), (0, .0162)], THEP)], 34), sculpt('v', [(ring((0, H, 0), R, .009, n=32), '#8fb8d0'), ([tube([(s*R*.98, H*.78, -.035), (s*(R+.050), H*.80, -.03), (s*(R+.050), H*.80, .03), (s*R*.98, H*.78, .035)], .011) for s in (-1, 1)], '#e87a64')], .0056, tris_max=1100)]
    r = random.Random(4)
    khi = [(q, a, y, s) for q, y, n_, a0 in ((.86, .024, 9, .1), (.60, .023, 7, .4), (.30, .023, 4, .2), (.88, .050, 5, .5), (.88, .080, 3, .9)) for a, s in [(a0+math.pi*(i+.5)/n_*(.94), r.uniform(.0062, .0088)) for i in range(n_)]]
    lach = [(r.uniform(.2, .82), r.uniform(.2, 2.95), r.uniform(.030, .088), r.uniform(.011, .016)) for _ in range(13)]
    to = [(.80, .5, .05, .020), (.78, 1.2, .034, .024), (.80, 1.9, .045, .021), (.76, 2.6, .036, .024), (.70, .8, .095, .026), (.74, 1.55, .100, .029), (.70, 2.25, .092, .025), (.60, 1.1, .135, .024), (.62, 1.95, .137, .026), (.5, 2.8, .13, .022), (.55, .25, .13, .021)]
    nap = [lat('n', [([(.158, H+.004), (.172, H+.006), (.172, H+.016), (.150, H+.026), (.09, H+.040), (.03, H+.046)], THEP), ([(.03, H+.046), (0, H+.046)], THEP), ([(.158, H+.004), (0, H+.010)], '#a8bccc')], 34), sculpt('u', [(ball((0, H+.066, 0), .021), '#e8604c'), (cyl((0, H+.044, 0), (0, H+.058, 0), .010), '#e8604c'), (ring((.095, H+.040, .0), .017, .006, n=14), '#3c80a6')], .0048, tris_max=500)]
    egg = sculpt('trung', [([ell((-.05, .058, .045), .032, .040, .032, (0, 0, 62))], speck('#ffeeda', '#f0d0a8', 60))], .0045, tris_max=360)
    return [fuse('vien', kim), tru('vo', R*.975, R, .010, H, '#d8f4fc', 30), nuocn('nuoc'), nhom('khi', khi, BONG('#9cb8d4', '#ffffff'), 8, 5), nhom('lach', lach, BONG()), nhom('to', to, BONG('#8cc8e0', '#ffffff'), 10, 7), fuse('nap', nap, pivot=(0, H, 0)), nkque((.088, .040, 0), (.098, .37, 0)), egg]
@P('donghe', elev=8, azim=0)
def f():   # đồng hồ hẹn giờ hình quả núi
    nui = sculpt('nui', [(lathe(curve([(0, 0), (.155, 0), (.165, .02), (.13, .14), (.075, .25), (.022, .315), (0, .325)], 4)), lambda P_, n: mix(mix('#3c80a6', '#7cb8d4', ss(n[:, 1]*.6+n[:, 2]*.4, -.2, .9)), '#ffffff', ss(P_[:, 1]+.018*np.sin(np.arctan2(P_[:, 2], P_[:, 0])*7), .222, .232))), (cyl((0, .135, .06), (0, .135, .166), .108), '#f2b84c')], .0068, tris_max=1500)
    mat = fuse('mat', [grid('m', lambda u, v: np.stack([v*.094*np.cos(u*2*math.pi), .135+v*.094*np.sin(u*2*math.pi), .168+0*v], 1), 30, 3, '#fffaf0', jitter=0), *[bi((.074*math.sin(k*math.pi/6), .135+.074*math.cos(k*math.pi/6), .168), .0085 if k % 3 == 0 else .005, '#e87a64' if k % 3 == 0 else '#5c6d86', 7, 5) for k in range(12)]])
    kim = sculpt('kim', [(extr([(-.010, 0), (.010, 0), (0, .066)], .010, (0, .135, .176)), '#e8483c'), (cyl((0, .135, .168), (0, .135, .188), .017), '#e8483c')], .0036, tris_max=300, pivot=(0, .135, .176), clay_amp=0)
    return [nui, mat, kim]
# ══ b · đồ thử trên đỉnh
@P('ca', elev=20)
def f():   # ca nước có vạch xanh
    than = lat('than', [([(0, 0), (.060, 0), (.066, .006)], '#8fd0e4'), ([(.066, .006), (.070, .090)], lambda P_, n: mix('#6cc0e0', '#b8e8f6', ss(P_[:, 1], 0, .09))), ([(.0704, .090), (.0706, .097)], '#3c80a6'), ([(.0706, .097), (.076, .150)], '#e8f8fc'), ([(.076, .150), (.078, .156), (.071, .154), (.066, .090), (0, .089)], '#c8eef8')], 30)
    return [than, sculpt('quai', [(tube([(.070, .125, 0), (.115, .125, 0), (.118, .05, 0), (.068, .035, 0)], .010), '#3c80a6'), (ell((-.078, .148, 0), .018, .010, .016), '#e8f8fc')], .0046, tris_max=500)]
@P('trungb', elev=20)
def f(): return sculpt('trung', [([ell((0, .040, 0), .032, .040, .032), ell((0, .034, 0), .0335, .032, .0335)], speck('#ffeeda', '#f0d0a8', 60)), (ring((0, .006, 0), .026, .010), '#5a9cb4')], .0042, tris_max=600)
@P('nkb', elev=10)
def f(): return nkque((0, .017, 0), (.0, .35, 0))
for nm_, L_, c_ in (('cotnho', .45, '#e8483c'), ('cotto', 1.27, '#e8483c')):
    @P(nm_, elev=0, azim=0)
    def f(L_=L_, c_=c_): q = .020 if L_ < 1 else .044; return grid('cot', lambda u, v: np.stack([q*np.cos(u*2*math.pi)*(1-(v > .99)*.9), v*L_, q*np.sin(u*2*math.pi)*(1-(v > .99)*.9)], 1), 12, [0, .5, .985, 1], lambda P_, n: mix('#d8382c', '#ff8c74', ss(n[:, 0]*-.5+n[:, 2]*.5, .0, .7)), flip=True, jitter=0)
def dia_trung(song):
    v = [([(.07, 0), (.08, .002), (.128, .016)], '#3c80a6'), ([(.128, .016), (.134, .022), (.126, .024)], '#fffaf0'), ([(.126, .024), (.08, .010), (0, .009)], '#8cc8e0')]
    out = [lat('d', v, 34)]; TR = lambda P_, n: mix('#e8ecf0', '#ffffff', ss(n[:, 1]+nz3(P_, 20)*.2, -.2, .7))
    for s in (-1, 1): out.append(sculpt('t', [(ell((s*.050, .026, .006), .034, .020, .046, (0, s*-16, 0)), TR)], .0042, tris_max=420))
    if song: out.append(sculpt('l', [([ell((s*.050, .042, .008), .0235, .0085, .026) for s in (-1, 1)]+[ell((-.044, .022, .058), .034, .010, .022, (0, 20, 0)), ell((-.049, .034, .038), .013, .010, .018), ell((.058, .020, .064), .028, .008, .017), ell((.052, .032, .044), .011, .010, .016)], lambda P_, n: mix('#f58a18', '#ffcc50', ss(n[:, 1]*.6+n[:, 2]*.5-n[:, 0]*.4, .35, .98)))], .0038, tris_max=700))
    else: out.append(sculpt('l', [([ell((s*.050, .041, .007), .021, .011, .024) for s in (-1, 1)], lambda P_, n: mix('#f4c040', '#fff0a0', ss(nz3(P_, 60)*.6+n[:, 1]*.6, -.2, .9)))], .0036, tris_max=500))
    return fuse('dia', out)
@P('diachin', elev=40)
def f(): return dia_trung(False)
@P('diasong', elev=40)
def f(): return dia_trung(True)
for nm_, c_ in (('upcam', '#e8845c'), ('upxanh', '#4aa0c4')):
    @P(nm_, elev=16)
    def f(c_=c_): return [lat('up', [([(.126, .026), (.138, .024), (.138, .034)], '#fffaf0'), (curve([(.132, .034), (.126, .080), (.090, .125), (.045, .145), (0, .150)], 3), lambda P_, n: mix(c_, '#fff4e4', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.5, .55, .95)*.8)), ([(.126, .027), (.118, .075), (.08, .115), (0, .135)], '#fff4e4')], 34), sculpt('n', [(ball((0, .166, 0), .020), '#ffd060')], .005, tris_max=240)]
# ══ c · đáy nồi đồng khổng lồ, cắt mở mặt trước
RO = curve([(1.02, 0), (1.10, .06), (1.14, .30), (1.13, .70), (1.10, 1.0)], 3); LIP = curve([(1.10, 1.0), (1.17, 1.02), (1.18, 1.07), (1.13, 1.10), (1.06, 1.08)], 3); RI = [(1.06, 1.08), (1.01, 1.0), (1.045, .70), (1.045, .30), (1.0, .14)]
A_ = (161., 379.); MN, RN = .88, .985; XU = ((-.52, .42, 14), (.05, .62, -6), (.58, .40, -18))
def mepn(deg, fl):
    ys = np.linspace(0, 1, 26); o = np.array(RO+LIP[1:8]); i = np.array(RI[::-1]); b = math.radians(deg)
    def f(u, v): y = v*1.09; ro = np.interp(y, o[:, 1], o[:, 0]); ri = np.interp(y, i[:, 1], i[:, 0]); r = ri+(ro-ri)*u; return np.stack([r*np.cos(b), y, r*np.sin(b)], 1)
    return grid('mep', f, 4, 26, '#ffcf9c', flip=fl, jitter=0, wrap=False)
@P('noito', elev=12, azim=0)
def f():
    vo = [cung('n', RO, DONG, 44, A_), cung('m', LIP, DONG, 44, A_), cung('t', RI, lambda P_, n: mix('#e8a070', '#ffd4a8', ss(P_[:, 1], .1, 1.)), 44, A_), mepn(A_[0], False), mepn(A_[1]-360, True), lat('de', [([(0, 0), (1.02, 0), (1.08, .045), (1.09, .10)], DONG), ([(1.09, .10), (1.075, .128), (1.05, .13)], '#ffcf9c'), ([(1.05, .13), (.7, .128), (.35, .128), (0, .128)], lambda P_, n: mix('#d87c4c', '#f0a878', ss(nz3(P_, 3.4)+.3*np.sin(np.hypot(P_[:, 0], P_[:, 2])*40), -.5, .7)))], 56)]
    quai = sculpt('q', [([tube([(s*1.12, .74, -.26), (s*1.36, .80, -.22), (s*1.42, .80, 0), (s*1.36, .80, .22), (s*1.12, .74, .22)], .055) for s in (-1, 1)], '#4a94b0'), ([ball((s*1.12, .74, z), .085) for s in (-1, 1) for z in (-.26, .2)], '#ffd070')], .024, tris_max=900)
    xu = []
    for x, z, a in XU:   # vết xước dưới đáy: thung lũng nhỏ
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); g = lambda dx, dz, y=.128: (x+dx*c-dz*s, y, z+dx*s+dz*c)
        xu += [([ell(g(0, 0, .134), .18, .012, .040, (0, -a, 0))], '#5a2830'), ([cap(g(-.17, q*.055), g(.17, q*.055), .018) for q in (-1, 1)]+[cap(g(e*.19, -.05), g(e*.215, .05), .018) for e in (-1, 1)], '#ffd0a0')]
    xuoc = sculpt('x', xu, .013, tris_max=1500, clay_amp=0)
    nen = fuse('nen', [cung('n', [(RN+.02, .13), (RN+.02, MN)], lambda P_, n: mix('#48acd0', '#a4e4f4', ss(P_[:, 1], .1, MN)), 28, (166, 374))]); nong = fuse('nong', [cung('n', [(RN+.005, .13+(MN-.134)*k/5) for k in range(6)], lambda P_, n: mix('#ff8a3c', '#ffeab0', ss(P_[:, 1], .13, MN)), 28, (166, 374))], pivot=(0, .13, 0))
    return [fuse('vo', vo), quai, xuoc, nen, nong, fuse('mat', [dia('m', RN+.01, MN, '#a4e0f2', 40)]), tru('kinh', RN+.02, RN+.02, .14, MN, '#bfeaf8', 26, 2, 20, 160)]
BAC = ((-.78, .195, .30), (-.24, .19, .74), (.36, .19, .70), (.84, .195, .24), (-.90, .46, .02), (.90, .50, .02))
@P('bac', elev=6, azim=0)
def f(): return [fuse(f'k{k}', [bi((x, y, z), .064, (lambda P_, n: mix('#6c90c8', '#f0f8ff', ss(n[:, 1]*.6+n[:, 2]*.35-n[:, 0]*.35, -.3, 1.0))), 18, 12)]+mat_((x, y, z+.060), .058), pivot=(x, y, z)) for k, (x, y, z) in enumerate(BAC)]
CAM = lambda P_, n: mix('#e0609c', '#ffcfe4', ss(n[:, 1]*.6+n[:, 2]*.35-n[:, 0]*.35, -.3, 1.1))
@P('xep', elev=6, azim=0)
def f(): return [fuse(f'x{k}', [bi((x, .25, z), .120, CAM, 22, 14)]+mat_((x, .25, z+.112), .10), pivot=(x, .14, z)) for k, (x, z, a) in enumerate(XU)]
HOI = ((-.52, .26, .42, .125), (.05, .27, .62, .135), (.58, .26, .40, .125), (-.24, .60, .34, .150), (.30, .66, .20, .155), (-.70, .60, .14, .115), (.76, .56, .12, .105))
@P('hoi', elev=6, azim=0)
def f(): return [fuse(f'h{k}', [bi((x, y, z), s, CAM, 22, 14)]+mat_((x, y, z+s*.93), s*.82), pivot=(x, y, z)) for k, (x, y, z, s) in enumerate(HOI)]
@P('luato', elev=6, azim=0)
def f():
    T = lambda P_, n: mix(mix('#f0502c', '#ff9c34', ss(P_[:, 1], .02, .14)), '#fff09c', ss(P_[:, 1], .15, .29)); r = random.Random(2); L = []
    for k, x in enumerate(np.linspace(-.72, .72, 8)): z = .34-.45*x*x+(.0 if k % 2 else -.10); h = (.29, .22)[k % 2]; L += [ell((x, .07, z), .125, .08, .08), cap((x, .08, z), (x+.03*(-1)**k, h, z), .062, .008)]
    return sculpt('lua', [(L, T)], .014, tris_max=1300, pivot=(0, 0, 0))
@P('chan', elev=8, azim=0)
def f():   # tấm chăn không khí ba lớp, may ô, mặt ngái ngủ
    out = []; C_ = (('#8ca8e0', '#c4d4f8'), ('#a8c8f0', '#e4f0fe'), ('#b8a8e4', '#e4dafa'))
    def lop(k, y0, h, R0):
        def f(u, v): a = u*2*math.pi; y = -np.cos(np.clip((v-.08)/.84, 0, 1)*math.pi); rr = (R0-h*.5*(1-np.sqrt(np.clip(1-y*y, 0, 1))))*(1+.022*np.abs(np.sin(a*9))*np.sqrt(np.clip(1-y*y, 0, 1))); rr = np.where((v <= 0) | (v >= 1), 0, rr); return np.stack([rr*np.cos(a), y0+h/2+y*h/2, rr*np.sin(a)*.98], 1)
        return grid('l', f, 72, np.r_[0, np.linspace(.08, .92, 9), 1], lambda P_, n: mix(C_[k][0], C_[k][1], ss(n[:, 1]*.6+n[:, 2]*.4+.5*np.abs(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*9)), .0, 1.2)), flip=True, jitter=0)
    return fuse('chan', [lop(0, 0, .17, 1.16), lop(1, .15, .16, 1.12), lop(2, .29, .15, 1.08)]+mat_((0, .235, 1.135), .15), pivot=(0, 0, 0))
# ══ s4 · đèn vạch an toàn, bữa tối
@P('den', elev=8)
def f(): return [sculpt('khung', [(cyl((0, 0, 0), (0, .022, 0), .058), '#3c80a6'), (cyl((0, .128, 0), (0, .146, 0), .058, .040), '#3c80a6'), (tube([(-.040, .140, 0), (-.030, .195, 0), (.030, .195, 0), (.040, .140, 0)], .0065), '#5c6d86'), ([cap((.050*math.cos(a), .02, .050*math.sin(a)), (.050*math.cos(a), .13, .050*math.sin(a)), .006) for a in (.8, 2.36, 3.93, 5.5)], '#3c80a6')], .005, tris_max=900), sculpt('sang', [(ell((0, .075, 0), .042, .050, .042), lambda P_, n: mix('#ffb43c', '#fff6c0', ss(n[:, 2]*.6+n[:, 1]*.2, -.2, .8)))], .005, tris_max=360)]
@P('mamtoi', elev=26)
def f():   # thùng gỗ làm bàn thấp: ngô luộc, trứng chín kỹ
    thung = sculpt('thung', [([box((0, .245, z), .40, .014, .050, .006) for z in (-.16, -.053, .053, .16)], W1), ([box((s*.33, .115, z), .022, .115, .022, .006) for s in (-1, 1) for z in (-.14, .14)]+[box((0, .20, z), .33, .022, .012, .005) for z in (-.15, .15)], '#5a9cb4')], .010, tris_max=900)
    d = lat('dia', [([(.13, .260), (.15, .262), (.235, .284)], '#5fa4c8'), ([(.235, .284), (.242, .291), (.232, .293), (.15, .272), (0, .270)], '#fffaf0')], 36); ob = [thung, d]
    N_ = lambda P_, n: mix('#f0a820', '#ffe884', ss(np.sin(P_[:, 0]*230)*np.sin(np.arctan2(P_[:, 1]-.30, P_[:, 2])*10)+n[:, 1]*.6, -.5, 1.)); LA = '#7cb850'
    ngo = [([cap((-.13+.02*k, .300+.036*(k == 2), -.055+.062*k-.06*(k == 2)), (.095+.02*k, .300+.036*(k == 2), -.055+.062*k-.06*(k == 2)), .031, .024) for k in range(3)], N_), ([ell((-.165+.02*k, .300+.036*(k == 2), -.055+.062*k-.06*(k == 2)+q*.018), .055, .018, .016, (0, q*14, 0)) for k in range(3) for q in (-1, 1)], LA)]
    ob.append(sculpt('ngo', ngo, .0052, tris_max=1900)); ob.append(sculpt('tr', [([ell((.275+.0*k, .292, -.05+.085*k), .028, .034, .028) for k in range(2)], '#fff0dc'), (cyl((.275, .258, -.01), (.275, .268, -.01), .10), '#f29a78')], .005, tris_max=700)); return ob
@P('batcun', elev=30)
def f(): return [lat('b', [([(.115, 0), (.12, .004), (.108, .05)], '#e87a64'), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], '#fffaf0')], 26), sculpt('t', [([ell((.035*math.cos(a), .058, .035*math.sin(a)), .030, .020, .026) for a in (0, 2.1, 4.2)], '#fffefa'), ([ell((.035*math.cos(a), .074, .035*math.sin(a)), .014, .009, .013) for a in (0, 2.1, 4.2)], '#ffd050')], .0046, tris_max=700)]
# ── hình ghép cho trang kính: GLASS=1 bpy311 props.py
if os.environ.get('GLASS'):
    J = {n: f for n, f, k in P.jobs}; P.jobs = []; P.out = '/tmp/28_glass'; os.makedirs(P.out+'/_shots', exist_ok=True); nm = lambda o: o.name.split('.')[0]
    def ghep(ten, L, elev=9):
        def f():
            al = []
            for goc, bo, dy in L:
                ob = J[goc](); ob = ob if isinstance(ob, list) else [ob]; [bpy.data.objects.remove(o) for o in ob if nm(o) in bo]; bpy.context.view_layer.update()
                ob = [o for o in list(bpy.context.scene.objects) if o.type == 'MESH' and o not in al]
                for o in ob: V_ = K(V(o)); V_[:, 1] += dy; setV(o, KB(V_))
                al += ob
            return al
        P.jobs.append((ten, f, dict(elev=elev, azim=0)))
    ghep('g_noi', [('noito', ('mat', 'kinh', 'nong'), 0), ('bac', (), 0), ('hoi', ('h2', 'h5', 'h3'), 0), ('luato', (), -.34)]); ghep('g_bac', [('bac', ('k0', 'k2', 'k3', 'k4', 'k5'), 0)]); ghep('g_hoi', [('hoi', tuple(f'h{k}' for k in range(1, 7)), 0)])
P.run()
