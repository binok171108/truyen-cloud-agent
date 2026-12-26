import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch06/src/_raw/props')
W1, W2 = wood('#e2b07a', '#b07c50'), wood('#c8925c', '#94643f', axis=1)
DO = lambda P_, n: mix('#e4bc88', '#fff6e0', ss(n[:, 1]*.6+n[:, 2]*.35+nz3(P_, 22)*.18, -.45, .75))       # bột sống
CR = lambda P_, n: mix('#b86c34', '#ffd48c', ss(n[:, 1]*.8+nz3(P_, 26)*.35, -.35, .95))                     # vỏ bánh chín
def lat(name, segs, us=26, c=(0, 0, 0)):   # mặt tròn xoay sơn nét
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out)
def tru(name, r0, r1, y0, y1, col, us=24):
    def f(u, v): a = u*2*math.pi; r = r0+(r1-r0)*v; return np.stack([r*np.cos(a), y0+(y1-y0)*v, r*np.sin(a)], 1)
    return grid(name, f, us, 2, col, flip=True, jitter=0)
def bi(c, r, col, us=12, vs=8, k=(1, 1, 1)):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*k[0]*np.sin(t)*np.cos(a), c[1]-r*k[1]*np.cos(t), c[2]+r*k[2]*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
# ── a · cục bột nhào, chậu ủ, khăn ẩm, khay, bánh
@P('botnhao')
def f(): return sculpt('bot', [([ell((0, .085, 0), .20, .095, .165), ell((.07, .115, .03), .11, .06, .10), ell((-.08, .11, -.02), .10, .06, .10)], DO)], .0085, tris_max=900, pivot=(0, 0, 0))
RB, HB = .245, .185
@P('chau', elev=24)
def f():   # chậu gốm xanh, trong có bột nở
    B, C = '#3f8ca8', '#fffaf0'
    ch = lat('to', [([(.13, 0), (.14, .002), (.145, .02)], C), ([(.145, .02), (.20, .085), (.226, .128)], B), ([(.2265, .128), (.236, .150)], C), ([(.2365, .150), (RB, HB-.008), (RB, HB), (RB-.018, HB+.002), (RB-.03, HB-.03)], B), ([(RB-.03, HB-.03), (.15, .075), (0, .065)], C)], 34)
    r = random.Random(3); bl = [ball((math.cos(k*2.4)*(.04+.012*k), HB+.128-.0065*k-(.04+.012*k)**2*1.1, math.sin(k*2.4)*(.04+.012*k)), r.uniform(.016, .030)) for k in range(11)]
    b = sculpt('bot', [(ell((0, HB-.03, 0), RB-.030, .175, RB-.030), DO), (bl, lambda P_, n: mix('#f2d4a4', '#fffaea', ss(n[:, 1], 0, .9)))], .0088, tris_max=1500, pivot=(0, HB-.05, 0)); return [ch, b]
def vai(name, f, m=9):   # khăn ca-rô: mỗi ô vải là ô lưới riêng nên mép màu sắc nét
    q = sorted(set(np.round([k/m+e for k in range(m+1) for e in (-.003, 0 if k in (0, m) else .003, .5/m) if 0 <= k/m+e <= 1], 4)) | {0., 1.}); n = len(q); U, V_ = np.meshgrid(q, q); a, b = (np.floor(np.clip(U.ravel(), 0, .999)*m) % 2 > 0), (np.floor(np.clip(V_.ravel(), 0, .999)*m) % 2 > 0)
    C = np.where((a & b)[:, None], hexrgb('#3f9cb4'), np.where((a | b)[:, None], hexrgb('#9ad4de'), hexrgb('#fffaf0')))
    return fuse(name, [grid('k', lambda u, v: f((u-.5)*2, (v-.5)*2), q, q, lambda P_, n_: C if len(P_) == len(C) else np.tile(hexrgb('#9ad4de'), (len(P_), 1)), wrap=False, flip=True, jitter=0), grid('k2', lambda u, v: f((u-.5)*2, (v-.5)*2)-np.array([0, .004, 0]), 12, 12, '#dfe8ea', wrap=False, flip=False, jitter=0)])
@P('khanu', elev=24)
def f():   # khăn ẩm phủ chậu; gốc ở miệng chậu, kéo giãn theo chiều cao khi bột nở
    def g(x, z):
        k = np.maximum(np.abs(x), np.abs(z)); e = np.hypot(x, z)+1e-6; R = k*.34; X, Z = x/e*R, z/e*R*1.0; q = np.clip(R/.262, 0, 1); y = .155*np.sqrt(np.clip(1-q**2, 0, 1))+.012
        d = np.clip((R-.255)/.085, 0, 1); a = np.arctan2(z, x); y = y-d*.095; rr = np.minimum(R, .258+.022*d*(1+.6*np.sin(a*9))); return np.stack([x/e*rr, y, z/e*rr], 1)
    return vai('khan', g, 11)
@P('khanroi', elev=30)
def f():   # khăn rơi nhăn nhúm trên bàn
    def g(x, z): r = np.hypot(x, z); return np.stack([x*.17+.02*np.sin(z*4), .012+.030*np.abs(np.sin(x*3.1+z*1.7))*(1-.45*r)+.018*np.abs(np.cos(z*4-x)), z*.13+.02*np.sin(x*5)], 1)
    return vai('khan', g, 9)
def banhtron(c, s=1.0, col=DO): return [ell((c[0], c[1]+.055*s, c[2]), .085*s, .062*s, .078*s)]
@P('vien')
def f(): return sculpt('v', [(banhtron((0, 0, 0)), DO)], .0062, tris_max=420)
def khay(col):
    t = [(box((0, .012, 0), .36, .010, .15, .01), '#7f93ac'), ([box((0, .026, s*.148), .365, .018, .010, .006) for s in (-1, 1)]+[box((s*.358, .026, 0), .010, .018, .152, .006) for s in (-1, 1)], '#5a7490')]
    return t
@P('khay')
def f(): return [sculpt('khay', khay(0), .0075, tris_max=1000), sculpt('v', [([p for k in (-1, 0, 1) for p in banhtron((k*.215, .02, 0))], DO)], .0072, tris_max=1100)]
@P('khaychin')
def f():   # ba ổ bánh chín
    v = [p for k in (-1, 0, 1) for p in [ell((k*.215, .092, 0), .100, .082, .094)]]; g = [cap((k*.215-.045, .163, q*.026), (k*.215+.045, .163, q*.026), .007) for k in (-1, 0, 1) for q in (-1, 1)]
    return sculpt('khay', khay(0)+[(v, CR), (g, '#fff0c8')], .0075, tris_max=2300)
@P('banhcat', elev=16)
def f():   # nửa ổ bánh to, mặt cắt quay ra: ruột đầy lỗ khí
    A, B = .235, .165
    def face(u, v): a = u*2*math.pi; y = np.sin(a); return np.stack([A*v*np.cos(a), np.where(y > 0, B, B*.72)*v*y+.12, .10+0*v], 1)
    def lung(u, v): a = u*2*math.pi; t = v*math.pi/2; r = np.cos(t)**.75; y = np.sin(a); return np.stack([A*r*np.cos(a), .12+np.where(y > 0, B, B*.72)*r*y, .10-.24*np.sin(t)], 1)
    def crumb(P_, n): return mix('#fff2cc', '#ffe2a8', ss(nz3(P_, 40), -.2, .5))
    vo = fuse('vo', [grid('l', lung, 40, 9, CR, flip=True, jitter=0), sculpt('g', [([tube([(-.09+.09*q, .12+B*.93, .05-.06*k), (.09*q, .12+B*.97, .05-.06*k), (.09+.09*q, .12+B*.90, .05-.06*k)], .009) for k, q in ((0, 0),)], '#fff0c8')], .0062, tris_max=200)])
    mat = [grid('ruot', face, 44, edges(6, (.87,)), lambda P_, n: np.where((np.hypot(P_[:, 0]/A, (P_[:, 1]-.12)/np.where(P_[:, 1] > .12, B, B*.72)) > .872)[:, None], hexrgb('#b86a30'), crumb(P_, n)), flip=False, jitter=0)]
    r = random.Random(12); H = []
    for _ in range(900):
        a, q = r.uniform(0, 6.283), math.sqrt(r.random())*.84; R = r.choice([.026, .020, .016, .012, .012, .009]); x, y = A*q*math.cos(a), (B if math.sin(a) > 0 else B*.72)*q*math.sin(a)
        if len(H) < 34 and all(math.hypot(x-h[0], y-h[1]) > R+h[2]+.006 for h in H) and math.hypot(x/A, y/(B if y > 0 else B*.72)) < .84-R/B*.8: H.append((x, y, R))
    def hole(x, y, R):
        k = r.uniform(.72, 1.0)
        def g(u, v): a = u*2*math.pi; return np.stack([x+R*v*np.cos(a), .12+y+R*k*v*np.sin(a), .1035+0*v], 1)
        return grid('h', g, 10, edges(3, (.72,)), lambda P_, n: mix('#c08848', '#f0c88c', ss(-(P_[:, 1]-.12-y)/R, -.6, 1)), flip=False, jitter=0)
    return [vo, fuse('mat', mat+[hole(*h) for h in H])]
def dianh(): pass
@P('banhcun')
def f():
    def x(c, ry): d = (math.cos(math.radians(ry))*.045, 0, -math.sin(math.radians(ry))*.045); return [cap((c[0]-d[0], c[1], c[2]-d[2]), (c[0]+d[0], c[1], c[2]+d[2]), .014)]+[ball((c[0]+e*d[0]+q*d[2]*.35, c[1], c[2]+e*d[2]-q*d[0]*.35), .019) for e in (-1, 1) for q in (-1, 1)]
    return [lat('bat', [([(.115, 0), (.12, .004), (.108, .05)], '#3c80a6'), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], '#fffaf0')], 24), sculpt('banh', [([x((-.02, .062, .02), 20), x((.02, .074, -.015), -35), x((.0, .088, .01), 80)], '#e8a85c')], .0040, tris_max=900)]
@P('dongho')
def f():   # đồng hồ tròn; gốc ở tâm mặt
    m = sculpt('mat', [(cyl((0, 0, -.03), (0, 0, .012), .15), '#fffdf6'), (ring((0, 0, .006), .15, .020, axis='z'), '#f0846c'), ([box((math.sin(k*math.pi/6)*.118, math.cos(k*math.pi/6)*.118, .013), .005+.004*(k % 3 == 0), .012, .004, .002, (0, 0, -k*30)) for k in range(12)], '#3c6c8c')], .0062, tris_max=1500, clay_amp=0)
    a = sculpt('kimphut', [(box((0, .045, .026), .0075, .058, .005, .003), '#e8483c'), (cyl((0, 0, .016), (0, 0, .034), .014), '#e8483c')], .0040, tris_max=260, pivot=(0, 0, .026), clay_amp=0)
    b = sculpt('kimgio', [(box((0, .028, .019), .0095, .036, .004, .003), '#3c6c8c')], .0040, tris_max=160, pivot=(0, 0, .019), clay_amp=0); return [m, a, b]
@P('gacho')
def f(): return sculpt('chan', [(box((0, .012, 0), .13, .012, .06, .01), W1), ([box((s*.09, .05, 0), .012, .045, .035, .008) for s in (-1, 1)], W1)], .0062, tris_max=500)
# ── b · cánh quạt, thớt đá, hai chai thử
@P('canh')
def f():
    o = [(cyl((0, 0, -.05), (0, 0, .07), .13), '#a87454'), (ball((0, 0, .08), .07), '#e8745c')]; L = 1.50
    for k in range(4):
        a = math.radians(45+90*k); d, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a)); q = lambda t, s, z=0: (d[0]*L*t+n[0]*s, d[1]*L*t+n[1]*s, z)
        o += [(cap(q(0, 0), q(1, 0), .034, .022), '#a87454'), (extr([q(.24, .02)[:2], q(1, .02)[:2], q(1, .34)[:2], q(.24, .34)[:2]], .022, (0, 0, .012)), ('#ffffff', '#a8e0f0')[k % 2]), ([cap(q(t, .0, .026), q(t, .34, .026), .012) for t in (.26, .5, .75, .99)]+[cap(q(.24, .34, .02), q(1, .34, .02), .013)], '#a87454')]
    return sculpt('quay', o, .0165, tris_max=3000, pivot=(0, 0, 0), clay_amp=0)
@P('thot')
def f():   # thớt đá trên (quay), có trục gỗ và bánh răng
    o = [(cyl((0, .0, 0), (0, .16, 0), .48), lambda P_, n: np.where(((np.abs(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*4)) < .16) & (P_[:, 1] > .1))[:, None], hexrgb('#8494ac'), mix('#a4b0c4', '#eef2f8', ss(n[:, 1]+nz3(P_, 14)*.3, -.3, 1)))), (cyl((0, .1, 0), (0, .60, 0), .055), W2), (extr(gear(.21, .16, 10), .055, (0, .52, 0), (90, 0, 0)) if False else ([cyl((0, .46, 0), (0, .52, 0), .20)]+[box((math.cos(k*math.pi/5)*.215, .49, math.sin(k*math.pi/5)*.215), .035, .028, .024, .006, (0, -k*36, 0)) for k in range(10)]), W1)]
    return sculpt('quay', o, .014, tris_max=1900, pivot=(0, 0, 0))
RC, HC = .092, .30
def chai(col, duong):
    m = fuse('day', [lat('d', [([(0, .001), (RC, .002), (RC+.004, .010), (RC+.002, .026)], '#8fd0e4'), ([(RC+.001, .10), (RC+.006, .104), (RC+.006, .150), (RC+.001, .154)], col), ([(.030, HC-.004), (.041, HC-.002), (.041, HC+.018), (.030, HC+.020)], '#8fd0e4')], 24), lat('n', [([(RC*.94, .012), (RC*.95, .165)], lambda P_, n: mix('#d8a868', '#f8e0b0', ss(P_[:, 1], .01, .17))), ([(RC*.95, .165), (0, .166)], '#fff0cc')], 24)])
    v = lat('vo', [([(RC, .16), (RC, .19), (.078, .235), (.040, .268), (.034, HC)], '#dcf4fc')], 24)
    b = sculpt('bot', [([ell((math.cos(k*1.05)*.052, .166, math.sin(k*1.05)*.052), .032, .030, .032) for k in range(6)]+[ell((0, .172, 0), .045, .034, .045)], '#fffaf0')], .0055, tris_max=500, pivot=(0, .16, 0))
    c2 = {'#f08a3c': '#ff7a6c', '#2f9cc8': '#ff7a6c'}[col]; y = HC+.012; BA = lambda P_, n: mix(c2, '#ffd0c0', ss(n[:, 1]*.5+n[:, 2]*.4-n[:, 0]*.4, .35, 1.05))
    bg = sculpt('bong', [(ell((0, y+.155, 0), .125, .145, .125), BA), (cyl((0, y-.022, 0), (0, y+.03, 0), .043, .034), c2), (ring((0, y-.020, 0), .041, .008), c2)], .0078, tris_max=900, pivot=(0, y-.01, 0))
    xe = sculpt('xep', [(cyl((0, y-.022, 0), (0, y+.012, 0), .043, .036), c2), (ring((0, y-.020, 0), .041, .008), c2), ([cap((0, y+.01, 0), (.045, y+.045, .02), .034, .030), cap((.045, y+.045, .02), (.105, y-.045, .045), .030, .036), ell((.108, y-.06, .046), .038, .045, .026)], BA)], .0062, tris_max=800, pivot=(0, y, 0))
    return [m, v, b, bg, xe]
@P('chaicam')
def f(): return chai('#f08a3c', 1)
@P('chaixanh')
def f(): return chai('#2f9cc8', 0)
def vuong(s, e=0): return [box((0, s, 0), s, s, s, s*.28)]
SU = lambda P_, n: mix('#b8d0ea', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.35-n[:, 0]*.3+nz3(P_, 50)*.2, -.45, .4))
@P('duong')
def f(): return sculpt('d', [(vuong(.036), SU)], .0052, tris_max=300)
@P('diaduong')
def f(): return lat('dia', [([(.07, 0), (.08, .002), (.115, .018)], '#3c80a6'), ([(.115, .018), (.125, .026), (.112, .024), (.06, .012), (0, .012)], '#fffaf0')], 26)
# ── c · cục bột khổng lồ cắt đôi
RX, RY, CY = .98, .72, .72
MEN = [(-.60, .06), (.60, .02), (.0, -.40), (.02, .44)]                       # nấm men
KHI = [(-.33, .36), (.36, .35), (-.36, -.30), (.38, -.32), (-.68, -.24), (.71, -.23)]     # bọt khí có sẵn
def dia(x, y, z, r, col, us=22, k=1.0, vs=2):
    def g(u, v): a = u*2*math.pi; return np.stack([x+r*v*np.cos(a), CY+y+r*k*v*np.sin(a), z+0*v], 1)
    return grid('dia', g, us, vs, col, flip=False, jitter=0)
@P('bigbot', elev=8, azim=-6)
def f():
    def lung(u, v): a = u*2*math.pi; t = v*math.pi/2; r = np.cos(t)**.8; s = np.sin(a); return np.stack([RX*r*np.cos(a), CY+RY*r*np.where(s < 0, np.maximum(s, -.94), s), -.62*np.sin(t)], 1)
    def mat(u, v): a = u*2*math.pi; s = np.sin(a); return np.stack([RX*v*np.cos(a), CY+RY*v*np.where(s < 0, np.maximum(s, -.94), s), .045*np.sin(np.clip((1-v)/.12, 0, 1)*math.pi/2)], 1)
    e = lambda P_: np.hypot(P_[:, 0]/RX, (P_[:, 1]-CY)/RY)
    obs = [grid('lung', lung, 48, 9, lambda P_, n: mix('#d89c58', '#ffe6b8', ss(n[:, 1]+nz3(P_, 5)*.3, -.5, .9)), flip=True, jitter=0), grid('mat', mat, 48, edges(9, (.90,)), lambda P_, n: np.where((e(P_) > .905)[:, None], hexrgb('#f0b870'), mix('#fff0d0', '#fffcf2', ss(nz3(P_, 5), -.4, .5))), flip=False, jitter=0)]
    for x, y in KHI: obs += [dia(x, y, .052, .115, '#e8bc7c'), dia(x, y-.008, .056, .098, '#c89458')]
    r = random.Random(5); T = []
    for _ in range(700):   # lỗ nhỏ li ti
        a, q, R = r.uniform(0, 6.28), math.sqrt(r.random())*.84, r.uniform(.014, .032); x, y = RX*q*math.cos(a), RY*q*math.sin(a)
        if len(T) < 26 and all(math.hypot(x-c[0], y-c[1]) > .22 for c in MEN+KHI) and all(math.hypot(x-t[0], y-t[1]) > .07 for t in T) and not (abs(x) < .32 and abs(y) < .17) and y > -.66*RY/.72: T.append((x, y, R))
    obs += [dia(x, y, .052, R, '#eccb94', 9) for x, y, R in T]; out = [fuse('vo', obs, pivot=(0, 0, 0))]
    for i, (x, y) in enumerate(MEN):
        c = (x, CY+y, .13); s = 1 if i % 2 else -1; YB = lambda P_, n: mix('#e29c3a', '#ffe692', ss(n[:, 1]*.6+n[:, 2]*.5+nz3(P_, 14)*.15, -.3, 1.05))
        out.append(sculpt(f'm{i+1}', [([ell(c, .150, .165, .105, (0, 0, 8*s)), ell((x+s*.158, c[1]-.085, .13), .064, .070, .056)], YB), ([ell((x+q*.082, c[1]-.028, .222), .024, .016, .010) for q in (-1, 1)], '#ff9a84')], .0105, tris_max=900, pivot=(x, CY+y-.10, .08)))
        out.append(sculpt(f'ngu{i+1}', [([tube([(x+q*.054+dx, c[1]+.018-.012*(1-(dx/.026)**2), .236) for dx in (-.026, -.013, 0, .013, .026)], .0062) for q in (-1, 1)]+[cap((x-.016, c[1]-.045, .240), (x+.016, c[1]-.045, .240), .0058)], '#6a4438')], .0046, tris_max=300, clay_amp=0, ao=0))
        out.append(sculpt(f'thuc{i+1}', [([ell((x+q*.054, c[1]+.026, .234), .021, .027, .010) for q in (-1, 1)], '#4a3034'), ([ball((x+q*.054+.007, c[1]+.036, .243), .0075) for q in (-1, 1)], '#ffffff'), (ell((x, c[1]-.045, .238), .030, .022, .010), '#a83c3c'), (ell((x, c[1]-.056, .243), .018, .009, .008), '#ff9a90')], .0052, tris_max=420, clay_amp=0, ao=0))
    for i, (x, y) in enumerate(KHI): o = bi((x, CY+y, .06), .165, lambda P_, n: mix('#5cb8e4', '#f4fdff', ss(n[:, 1]*.55+n[:, 2]*.5-n[:, 0]*.45, .1, 1.05)), 16, 10, (1, 1, .55)); o = fuse(f'k{i+1}', [o, bi((x-.055, CY+y+.065, .143), .026, '#ffffff', 7, 5, (1.2, .8, .4))]); set_pivot(o, (x, CY+y, .06)); out.append(o)
    ch = [(-.27+.075*k, CY+.035+.045*math.sin(k*1.1), .085) for k in range(4)]+[(.06+.075*k, CY+.035+.045*math.sin(k*1.1+2), .085) for k in range(4)]
    out.append(fuse('chuoi', [bi(p, .037, lambda P_, n: mix('#f0a81c', '#fff0a0', ss(n[:, 1]*.6+n[:, 2]*.4, .1, 1)), 9, 6) for p in ch]))
    for nm, s in (('keo1', 1), ('keo2', -1)):   # chiếc kéo tí hon
        q = (.0, CY-.005, .17); out.append(sculpt(nm, [(cap(q, (s*.040, q[1]+.13, .17), .015, .007), STEEL), (cap(q, (-s*.030, q[1]-.05, .17), .013), '#e8605c'), (ring((-s*.048, q[1]-.085, .17), .032, .012, axis='z', n=14), '#e8605c')], .0068, tris_max=420, pivot=q))
    return out
@P('vienduong')
def f(): return sculpt('d', [(vuong(.072), SU)], .0098, tris_max=420)
@P('nhietke', elev=6)
def f():   # nhiệt kế ba vùng: lạnh, ấm vừa, nóng quá
    x0, y0, y1 = .17, .16, 1.62; a, b = .55, .72   # vạch xanh trùng với thanh giữ
    yy = lambda k: y0+.12+(y1-y0-.20)*k
    bang = [(box((0, (y0+y1)/2-.02, -.03), x0, (y1-y0)/2+.10, .03, .03), '#fffaf0')]
    mau = [(box((-.075, (yy(p)+yy(q))/2, .006), .062, (yy(q)-yy(p))/2-.006, .010, .006), c) for p, q, c in ((0, a, '#6ab4e4'), (a, b, '#5cc474'), (b, 1, '#f0705c'))]
    v = [(box((.055, y, .006), .028+.012*(k % 2 == 0), .006, .006, .003), '#5a7490') for k, y in enumerate([yy(j/10) for j in range(11)])]
    t = sculpt('bang', bang+[(cyl((0, 0, -.03), (0, .10, -.03), .07), '#3c80a6')]+mau+v, .0125, tris_max=1900, clay_amp=0)
    ong = sculpt('ong', [(cap((.0, yy(0), .035), (.0, yy(1)+.02, .035), .032), '#e4f4fa'), (ball((0, yy(0)-.05, .045), .075), '#e8483c')], .0105, tris_max=600, clay_amp=0)
    h = yy(1)-yy(0); co = lat('cot', [([(.021, 0), (.021, h), (0, h+.01)], '#e8483c')], 12, (0, yy(0), .058)); set_pivot(co, (0, yy(0), .058)); return [t, ong, co]
P.run()
