import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch14/src/_raw/props')
W1 = wood('#e2b07a', '#b07c50'); TAU = 2*math.pi
KEM = lambda P_, n: mix('#ecd9a4', '#fffdf0', ss(n[:, 1]*.6+n[:, 2]*.35, -.5, .8))
def lat(name, segs, us=26, c=(0, 0, 0)):   # mặt tròn xoay sơn nét
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*TAU; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out)
def bi(c, r, col, us=12, vs=8, k=(1, 1, 1)):
    def f(u, v): t = v*math.pi; a = u*TAU; return np.stack([c[0]+r*k[0]*np.sin(t)*np.cos(a), c[1]-r*k[1]*np.cos(t), c[2]+r*k[2]*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
def ongs(name, L, col=KEM, pivot=None, us=7):   # nhiều sợi dạng ống trơn: [(điểm…), bán kính hai đầu, bán kính giữa]
    out = []
    for pts, r0, r1 in L:
        q = np.array(pts, float); n = len(q); T = np.gradient(q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; up = np.array([0, 1., 0]) if abs(T[:, 1]).max() < .9 else np.array([0, 0, 1.]); A = np.cross(T, up); A /= np.linalg.norm(A, axis=1)[:, None]; B_ = np.cross(A, T)
        def f(u, v, q=q, A=A, B_=B_, n=n):
            i = np.round(v*(n-1)).astype(int); a = u*TAU; r = (r1+(r0-r1)*np.abs(v*2-1)**1.6)[:, None]; return q[i]+A[i]*np.cos(a)[:, None]*r+B_[i]*np.sin(a)[:, None]*r
        out.append(grid('o', f, us, n, col, jitter=0))
    return fuse(name, out, pivot=pivot)
def vong(p, d, sag, n=9): return [tuple(p[i]+d[i]*t-(sag*4*t*(1-t) if i == 1 else 0) for i in range(3)) for t in np.linspace(0, 1, n)]
# ── bánh pizza: mỗi quạt sơn nét (vỏ, xốt, phô mai), có mặt cắt hai bên
R = .27
def quat(name, a0, a1, us, toppings, raw=False, cheese=True, off=(0, 0, 0)):
    V1 = [(0, .010), (.93, .010), (.99, .020), (1.0, .036), (.96, .050), (.90, .047), (.855, .032), (.80, .030), (.55, .032), (.28, .032), (0, .032)]; q = np.array(V1)
    ang = lambda P_: np.arctan2(P_[:, 2], P_[:, 0])
    def f(u, v): t = v*(len(q)-1); r = np.interp(t, range(len(q)), q[:, 0])*R; y = np.interp(t, range(len(q)), q[:, 1]); a = a0+(a1-a0)*u; return np.stack([r*np.cos(a), y, r*np.sin(a)], 1)
    def col(P_, n):
        r = np.hypot(P_[:, 0], P_[:, 2])/R; w = .795+.028*np.sin(ang(P_)*9); br = mix('#f6e4bc', '#fff6de', ss(nz3(P_, 18), -.2, .6)) if raw else mix('#e0964c', '#f8cc84', ss(nz3(P_, 26)+n[:, 1]*.3, -.2, .7))
        ch = mix('#f4dc9c', '#fffcec', ss(nz3(P_, 22), -.35, .35)) if not raw else np.tile(hexrgb('#e0523a'), (len(P_), 1)); 
        if not raw: ch = mix(ch, '#e8a04c', ss(nz3(P_, 34, 5), .42, .62)*.8)
        else: ch = mix(ch, '#f07850', ss(nz3(P_, 30), .1, .5)*.7)
        c = np.where((r > .875)[:, None], br, np.tile(hexrgb('#d8462e'), (len(P_), 1))); return np.where((r < w)[:, None], ch, c)
    full = a1-a0 > 6.2; vs = sorted(set(np.round(np.concatenate([np.linspace(0, 1, 11), [.62, .655, .675, .69, .75, .85, .95]]), 3)))
    out = [grid('m', f, us, vs, col, flip=True, wrap=False, jitter=0)]
    if not full:
        for a, fl in ((a0, True), (a1, False)):   # mặt cắt: bột vàng, xốt đỏ, phô mai trắng
            def g(u, v, a=a): r = u*R*.985; top = np.interp(u, [0, .80, .855, .90, .96, 1], [.0325, .031, .033, .047, .049, .036]); y = .010+(top-.010)*v; return np.stack([r*math.cos(a), y, r*math.sin(a)], 1)
            out.append(grid('c', g, 14, [0, .5, .52, .68, .70, 1], lambda P_, n: np.where((P_[:, 1] > .0265)[:, None] & (np.hypot(P_[:, 0], P_[:, 2]) < R*.84)[:, None], hexrgb('#fff4d0'), np.where((P_[:, 1] > .021)[:, None] & (np.hypot(P_[:, 0], P_[:, 2]) < R*.86)[:, None], hexrgb('#d8462e'), hexrgb('#f4d8a0'))), flip=fl, wrap=False, jitter=0))
    if toppings: out.append(sculpt('t', toppings, .0046, tris_max=900))
    return out
def la(x, z, a, s=1.0, y=.038): c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); return [ell((x, y, z), .040*s, .007, .021*s, (0, a, 6)), ell((x-c*.038*s, y+.001, z+s_*.038*s), .016*s, .005, .010*s, (0, a, 0))]
def vongol(x, z, r=.017, y=.036): return [ring((x, y, z), r, .0065, n=14)]
XANH, OLI = lambda P_, n: mix('#2f8a40', '#7cc85a', ss(n[:, 1]+nz3(P_, 60)*.3, .3, 1.1)), '#5a4464'
pc = lambda r, d: (r*R*math.cos(math.radians(d)), r*R*math.sin(math.radians(d)))
G0, G1 = math.radians(2), math.radians(62); GM = (G0+G1)/2; DI = (math.cos(GM)*.36, .13, math.sin(GM)*.36)   # miếng cắt 60 độ, kéo ra phía trước bên phải
def pizza(nodes=True):
    tp = [(la(*pc(.45, 110), 40)+la(*pc(.50, 205), -30)+la(*pc(.48, 300), 80), XANH), ([q for r, d in ((.62, 150), (.30, 250), (.66, 250), (.62, 335), (.20, 130), (.66, 90)) for q in vongol(*pc(r, d))], OLI)]
    big = fuse('banh', quat('q', G1, G0+TAU, 46, tp))
    h = (math.cos(GM), math.sin(GM)); xe = lambda r, y: (h[0]*r, y, h[1]*r)
    m = quat('q', G0, G1, 12, [(la(*pc(.50, 32), -30, .95), XANH), (vongol(*pc(.68, 20))+vongol(*pc(.70, 46)), OLI)])+[sculpt('x', [(cap(xe(.12, .004), xe(R*1.02, .004), .020, .055), W1)] if False else [(extr([(-.02, .06), (.02, .06), (.075, R*1.0), (.02, R*1.06), (.016, R*1.75), (-.016, R*1.75), (-.02, R*1.06), (-.075, R*1.0)], .009, (0, .0045, 0), (90, 0, 0)), '#5a9cb4')], .0045, tris_max=300)]
    x = m[-1]; setV(x, KB(K(V(x)) @ rotm((0, 90-math.degrees(GM), 0)).T))
    return [big, fuse('mieng', m)]
def soikeo():
    out = []; P0 = [(.10, G0), (.42, G0), (.72, G0), (.26, G1), (.56, G1), (.02, GM)]
    for k, (r, a) in enumerate(P0): p = (r*R*math.cos(a), .030, r*R*math.sin(a)); out.append(ongs(f'soi{k+1}', [(vong(p, DI, .018+.006*(k % 3)), .015, .0072)], pivot=p))
    return out
@P('pizza', elev=40)
def f(): return pizza()+soikeo()
@P('thot')
def f(): return sculpt('thot', [(cyl((0, 0, 0), (0, .018, 0), .305), W1), (ring((0, .010, 0), .303, .010), '#b07c50')], .0085, tris_max=700)
@P('banhsong', elev=46)
def f(): return fuse('banh', quat('q', 0, TAU, 40, None, raw=True))
LAT = lambda P_, n: mix('#d8c8a4', '#fff8e4', ss(n[:, 1]*.8+n[:, 2]*.3, -.2, 1.0))
@P('latpm', elev=46)
def f(): return sculpt('lat', [(ell((0, .012, 0), .054, .012, .050), LAT), (ell((.004, .019, .002), .036, .007, .032), '#fffefa')], .0042, tris_max=420)
@P('lahung', elev=46)
def f(): return sculpt('la', [(la(-.022, .010, 30, 1.15, .010)+la(.024, .006, 150, 1.05, .012)+la(.0, -.024, 90, .9, .015), XANH)], .0040, tris_max=560)
@P('oliu', elev=46)
def f(): return sculpt('oliu', [(vongol(-.020, .012, .021, .009)+vongol(.026, .008, .020, .010)+vongol(.0, -.026, .020, .009), OLI)], .0044, tris_max=560)
@P('banhxeng', elev=46)
def f():   # bánh đã xếp nhân nằm trên xẻng gỗ cán dài; gốc ở chỗ tay cầm, bánh cách tay .62 m về phía trước (+z)
    b = quat('q', 0, TAU, 40, [([q for d in (20, 140, 260) for q in [ell((*[pc(.48, d)[0], .036, pc(.48, d)[1]],), .054, .010, .050)]], LAT), (la(*pc(.5, 80), 30)+la(*pc(.5, 200), 100), XANH), ([q for r, d in ((.66, 50), (.62, 170), (.64, 230), (.66, 320), (.1, 0)) for q in vongol(*pc(r, d), .019)], OLI)], raw=True)
    o = fuse('banh', b+[sculpt('x', [([cyl((0, -.006, 0), (0, .008, 0), .285), box((0, .001, -.50), .022, .008, .26, .006)], W1)], .0085, tris_max=600)])
    setV(o, V(o)+np.array([0, -.62, 0])); return o
@P('nemcun')
def f():   # đĩa bánh riêng của cún: khúc xương nhỏ
    def x(c, ry): d = (math.cos(math.radians(ry))*.045, 0, -math.sin(math.radians(ry))*.045); return [cap((c[0]-d[0], c[1], c[2]-d[2]), (c[0]+d[0], c[1], c[2]+d[2]), .014)]+[ball((c[0]+e*d[0]+q*d[2]*.35, c[1], c[2]+e*d[2]-q*d[0]*.35), .019) for e in (-1, 1) for q in (-1, 1)]
    return [lat('bat', [([(.115, 0), (.12, .004), (.108, .05)], '#5a9cb4'), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], '#fffaf0')], 24), sculpt('banh', [([x((-.02, .062, .02), 20), x((.02, .074, -.015), -35), x((.0, .088, .01), 80)], '#e8a85c')], .0040, tris_max=900)]
@P('daynoi')
def f():   # sợi phô mai từ miếng bánh vắt sang quai Nồi; gốc = mặt bàn 'ban', đầu kia ở (.98, .02, .98)
    a, b = (.47, .18, .30), (1.0, -.07, .98); mid = (.78, .03, .64)
    def cv(j): t = np.linspace(0, 1, 15); c = np.array([(1-s)**2*np.array(a)+2*s*(1-s)*(np.array(mid)*2-(np.array(a)+np.array(b))/2)+s*s*np.array(b) for s in t]); c[:, 1] -= j*.035*np.sin(t*math.pi); c[:, 0] += j*.014*np.sin(t*math.pi); return [tuple(q) for q in c]
    q = [(cv(j), .014, .0075) for j in (0, 1, 2, -1)]+[([(b[0]+.055*math.cos(t), b[1]+.05*math.sin(t), b[2]+.012*t/3) for t in np.linspace(0, 11, 26)], .012, .012), ([(b[0]-.03+.01*math.sin(9*t), b[1]-.04-.17*t, b[2]+.03) for t in np.linspace(0, 1, 7)], .012, .008), ([(b[0]+.045-.01*math.sin(9*t), b[1]-.04-.11*t, b[2]+.03) for t in np.linspace(0, 1, 7)], .011, .007)]
    return ongs('day', q)
# ── thử nghiệm: ba đĩa, mỗi đĩa một khối phô mai, hai chiếc nĩa cắm hai đầu
def nia(s):   # nĩa cán gỗ xanh cắm vào đầu khối, cán chếch lên ra ngoài
    a = (s*.055, .062, 0); b = (s*.115, .125, .02); c = (s*.175, .205, .045)
    return [(cap(a, b, .0075), STEEL), ([cap((s*.040, .050, z), (s*.066, .072, z*1.0), .0048) for z in (-.018, .018)]+[cap((s*.064, .070, -.018), (s*.064, .070, .018), .006)], STEEL), (cap(b, c, .012, .015), '#3c80a6')]
def bieu(kind):   # thẻ nhỏ trước đĩa: bông tuyết, ngọn lửa, đồng hồ cát
    cx, cz = 0, .185; c = {'lanh': '#4a9cd0', 'nong': '#f0823c', 'nguoi': '#8a86b8'}[kind]; z = cz+.012; y = .055
    ic = {'lanh': [cap((-.034*math.cos(a), y-.034*math.sin(a), z), (.034*math.cos(a), y+.034*math.sin(a), z), .0058) for a in (math.pi/2, math.pi/6, -math.pi/6)], 'nong': [ell((0, y-.008, z), .023, .026, .007), cap((0, y, z), (.004, y+.036, z), .016, .004)], 'nguoi': [extr([(-.024, .034), (.024, .034), (.003, 0), (.024, -.034), (-.024, -.034), (-.003, 0)], .012, (0, y, z))]}[kind]
    return [(box((0, .055, cz), .054, .055, .006, .008), c), (ic, '#fffdf6')]
def mau(kind):
    col = {'lanh': '#4a9cd0', 'nong': '#f0823c', 'nguoi': '#a8a2d0'}[kind]; hot = kind == 'nong'
    ch = (lambda P_, n: mix('#f0d898', '#fffdf0', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .7))) if hot else (lambda P_, n: mix('#dcdcd4', '#fffffa', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .7)))
    out = [fuse('dia', [lat('d', [([(.10, 0), (.11, .004), (.165, .020)], col), ([(.165, .020), (.172, .024), (.168, .029)], col), ([(.168, .029), (.150, .023)], col), ([(.150, .023), (.10, .013), (0, .012)], {'lanh': '#a8d4f0', 'nong': '#ffcc98', 'nguoi': '#ccc6ec'}[kind])], 30), sculpt('the', bieu(kind), .0042, tris_max=700)])]
    for nm, s in (('trai', -1), ('phai', 1)):
        body = [box((s*.0365, .037, 0), .035, .024, .044, .006 if not hot else .016)]+([ell((s*.030, .022, .02), .040, .010, .046)] if hot else [])
        out.append(sculpt(nm, [(body, ch)]+nia(s), .0046, tris_max=1100, pivot=(0, 0, 0)))
    if kind != 'lanh':
        q = [(vong((-.10, .036+dy, z), (.20, 0, 0), .010+.004*k), .012, .0048 if hot else .003) for k, (dy, z) in enumerate(((.010, -.026), (.014, .0), (.006, .026), (-.008, -.014), (-.010, .016)))][:5 if hot else 3]
        out.append(ongs('soi', q, pivot=(0, .036, 0)))
    return out
@P('maulanh', elev=30)
def f(): return mau('lanh')
@P('maunong', elev=30)
def f(): return mau('nong')
@P('maunguoi', elev=30)
def f(): return mau('nguoi')
def bat(col, ri):   # bát phô mai nóng, nĩa cắm thẳng đứng nhấc lên được
    b = lat('bat', [([(.075, 0), (.085, .004), (.09, .016)], '#fffaf0'), ([(.09, .016), (.140, .05), (.158, .098)], col), ([(.158, .098), (.164, .106), (.156, .110)], '#fffaf0'), ([(.156, .110), (.146, .078)], '#fff6e4')], 32)
    def g(u, v): r = v*.148; a = u*TAU; q = np.stack([r*np.cos(a), .084-.012*v**2+0*r, r*np.sin(a)], 1); q[:, 1] += (.020*(nz3(q, 24)) if ri else .006*nz3(q, 10))*(1-v**4); return q
    s = grid('mat', g, 30, 10, (lambda P_, n: mix('#f0e6d8', '#ffffff', ss(nz3(P_, 40)+n[:, 1]*.3, -.3, .6))) if ri else (lambda P_, n: mix('#f4e0a4', '#fffdee', ss(nz3(P_, 14)+n[:, 1]*.2, -.3, .6))), jitter=0)
    vien = [ell((.016*x, .097+.010*y, .014*z), .020, .014, .018) for x, y, z in ((0, 0, 0), (-1.3, .1, .6), (1.3, 0, .3), (.2, .5, 1.0), (-.2, .3, -1.2))]
    nia_ = sculpt('nia', [(vien, '#ffffff' if ri else KEM), ([cap((x, .10, 0), (x, .165, 0), .0050) for x in (-.024, 0, .024)]+[cap((-.024, .165, 0), (.024, .165, 0), .0062), cap((0, .165, 0), (0, .21, 0), .0075)], STEEL), (cap((0, .21, 0), (0, .33, 0), .012, .015), '#3c80a6')], .0052, tris_max=900)
    out = [fuse('to', [b, s]), nia_]
    if ri: out.append(sculpt('cuc', [([ell(c, .012, .010, .011) for c in ((-.03, .118, .02), (.034, .121, .008), (.004, .114, .034))], '#ffffff')], .0036, tris_max=300))
    else: out.append(ongs('soi', [([(x*.030*(1.0+.9*(1-t)**2)+.004*math.sin(t*6+k), .078+.20*t, z*.028*(1.0+.9*(1-t)**2)) for t in np.linspace(0, 1, 9)], .0135, .0055) for k, (x, z) in enumerate(((-1, .3), (-.5, 1), (.1, -.8), (.5, .9), (1, .1), (0, .2), (-.8, -.7)))], pivot=(0, .078, 0)))
    return out
@P('batkeo', elev=26)
def f(): return bat('#4a9cc8', False)
@P('batroi', elev=26)
def f(): return bat('#f08ca4', True)
@P('gaykeo')
def f():   # cô Sợi nhấc phô mai bằng gậy: dải bóng vắt qua gậy, chân dải chìm trong nước (y 0 = mặt nước)
    def dai(z0, z1, th):   # một tấm mềm: từ mặt nước lên gậy
        def f(u, v): a = u*TAU; w = .155+.05*(1-v)**2; x = np.cos(a); x = np.sign(x)*np.abs(x)**.6*w; z = z0+(z1-z0)*v+np.sin(a)*th; return np.stack([x+.012*np.sin(v*7), -.03+.43*v, z+.010*np.sin(x*40)], 1)
        return grid('d', f, 22, 9, lambda P_, n: mix(mix('#e8cc88', '#fffdf0', ss(np.sin(P_[:, 0]*95)+n[:, 2]*.4, -.7, .7)), '#ffffff', ss(P_[:, 1], .3, .42)*.5), jitter=0)
    def nep(u, v): a = u*TAU; q = -.17+.34*v; return np.stack([q, .40+(.044)*np.sin(a), .0+.062*np.cos(a)], 1)
    d = fuse('dai', [dai(.075, .045, .016), dai(-.075, -.045, .016), grid('n', nep, 12, 8, KEM, flip=True, jitter=0)], pivot=(0, -.03, 0))
    return [d, sculpt('gay', [(cap((-.62, .405, 0), (.62, .405, 0), .020), W1), ([ball((s*.62, .405, 0), .032) for s in (-1, 1)], '#3c80a6')], .0095, tris_max=360)]
# ── mô hình khổng lồ: dây đạm nằm song song trên hai xe trượt (gốc = mặt bục)
RY = [.36+.23*k for k in range(5)]; RR = .068
def sobe(x0, x1, y):   # dây bện ba tao, mặt trơn không vượt quá bán kính .076
    def f(u, v): a = u*TAU; x = x0+(x1-x0)*v; r = RR+.008*np.cos(3*(a-x*9)); return np.stack([x, y+r*np.cos(a), r*np.sin(a)], 1)
    return grid('r', f, 12, int(abs(x1-x0)/.048), lambda P_, n: mix(mix('#e6c884', '#fffaea', ss(np.cos(3*(np.arctan2(P_[:, 2], P_[:, 1]-y)-P_[:, 0]*9)), -.95, .1)), '#fffef8', ss(n[:, 1]+n[:, 2]*.5, .4, 1.3)*.6), jitter=0, flip=False)
def dau(x, y):   # đầu dây có mặt cười
    return [(ball((x, y, 0), .084), KEM)], [([ell((x+s*.027, y+.016, .078), .0100, .0135, .006) for s in (-1, 1)], '#4a3040'), ([cap((x-.017, y-.016, .081), (x, y-.025, .082), .0048), cap((x, y-.025, .082), (x+.017, y-.016, .081), .0048)], '#4a3040'), ([ell((x+s*.050, y-.010, .064), .013, .009, .008) for s in (-1, 1)], '#f8a48c')]
def xe(s, ys, c):   # xe trượt: s=-1 trái, +1 phải
    X = s*.98; o = [sobe(X-s*.02, s*-.60, y) if s < 0 else sobe(-.60, X-.02, y) for y in ys]
    b = [(box((X+s*.02, .14, 0), .19, .055, .25, .03), c), (box((X, .80, 0), .050, .63, .13, .03), W1), ([cyl((X+s*.02+q*.115, .055, z*.25-.02), (X+s*.02+q*.115, .055, z*.25+.02), .055) for q in (-1, 1) for z in (-1, 1)], '#3f5f86'), ([ring((X+s*.10, .80, 0), .10, .022, axis='z', n=22)], '#f0823c'), ([ell((X-s*.045, y, 0), .03, .10, .10) for y in ys], '#f0c45c')]
    o.append(sculpt('xe', b, .0135, tris_max=900))
    for y in ys: a, m = dau(-s*.60, y); o.append(sculpt('d', a+m, .0068, tris_max=330))
    return fuse('trai' if s < 0 else 'phai', o)
KEOX = ((-.44, 'k'), (-.31, 'm'), (-.19, 'n'), (-.07, 'k'), (.06, 'm'), (.18, 'k'), (.31, 'n'), (.43, 'm'))
@P('daydam', elev=6)
def f():
    out = [xe(-1, RY[::2], '#e07a5c'), xe(1, RY[1::2], '#5a9cb4')]
    BL = lambda P_, n: mix('#1f74c8', '#8cd4ff', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, 1.)); YL = lambda P_, n: mix('#f0a020', '#ffe88c', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, 1.)); NU = lambda P_, n: mix('#9cd8ee', '#f4feff', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .9))
    for g in range(4):
        yc = RY[g]+.115; o = []
        for x, k in KEOX: x = x*(1 if g % 2 == 0 else -1)+(.03 if g > 1 else 0); o.append(bi((x, yc, .022), {'k': .046, 'm': .043, 'n': .034}[k], {'k': BL, 'm': YL, 'n': NU}[k], 9, 6, {'k': (1.0, 1, 1.15), 'm': (1.2, 1, 1.15), 'n': (1, 1.1, 1.1)}[k]))
        out.append(fuse(f'keo{g+1}', o, pivot=(0, yc, 0)))
    gi = []   # mỡ chảy khi nóng quá
    for g, y in enumerate(RY):
        for k in range(3): x = -.38+.36*k+.05*(g % 2); L = .05+.03*((k*3+g) % 3); gi.append(lat('g', [([(.0, -.075-L-.030), (.018, -.075-L-.022), (.024, -.075-L), (.016, -.075-L*.6), (.010, -.066), (.0, -.060)], YL)], 6, (x, y, .040)))
    out.append(fuse('chay', gi, pivot=(0, RY[2], 0))); return out
@P('dongho', elev=6)
def f():   # mặt đồng hồ nóng: xanh lạnh, lục vừa đẹp, đỏ nóng quá; gốc ở tim kim
    r0, r1 = .150, .268; mk = [.0, .5, .78, 1.0]
    def f_(u, v): a = math.radians(205)-math.radians(230)*u; r = r0+(r1-r0)*v; return np.stack([r*np.cos(a), r*np.sin(a), 0*u+.030], 1)
    def col(P_, n): a = (math.radians(205)-np.unwrap(np.where(np.arctan2(P_[:, 1], P_[:, 0]) < -1.6, np.arctan2(P_[:, 1], P_[:, 0])+TAU, np.arctan2(P_[:, 1], P_[:, 0])), period=1e9))/math.radians(230); return np.where((a < .5)[:, None], hexrgb('#58b4f0'), np.where((a < .78)[:, None], hexrgb('#58c868'), hexrgb('#f06048')))
    m = [grid('v', f_, edges(40, (.5, .78), .002), 2, col, wrap=False, jitter=0)]
    disk = grid('dk', lambda u, v: np.stack([.292*v*np.cos(u*TAU), .292*v*np.sin(u*TAU), 0*u+.022], 1), 40, 2, '#fffaf0', jitter=0); rim = [ring((0, 0, 0), .300, .032, axis='z', n=36), cyl((0, 0, -.03), (0, 0, .012), .295)]
    ic = [([cap((-.205*math.cos(.25)-.030*math.cos(a), .205*math.sin(.25)-.030*math.sin(a), .036), (-.205*math.cos(.25)+.030*math.cos(a), .205*math.sin(.25)+.030*math.sin(a), .036), .0052) for a in (math.pi/2, math.pi/6, -math.pi/6)], '#ffffff'), ([ell((.206, .030, .036), .022, .026, .006), cap((.206, .035, .036), (.210, .068, .036), .015, .004)], '#ffffff'), ([cap((.030, .205, .036), (.052, .180, .036), .0062), cap((.052, .180, .036), (.098, .222, .036), .0062)], '#ffffff')]
    return [fuse('mat', m+[disk, sculpt('r', [(rim, '#5a7ea8')], .013, tris_max=900), sculpt('ic', ic, .0045, tris_max=700)]), sculpt('kim', [(cap((0, -.02, .056), (0, .215, .056), .019, .007), '#3a3050'), (ball((0, 0, .056), .036), '#f0823c')], .0055, tris_max=360, pivot=(0, 0, .056))]
@P('bepnong')
def f():   # tấm hơi nóng nằm giữa đường ray
    return [sculpt('khung', [(box((0, .030, 0), .66, .030, .165, .02), '#5a7ea8')], .013, tris_max=300), sculpt('day', [([tube([(-.56+.16*k, .062, -.11), (-.56+.16*k, .062, .11)], .020) for k in range(8)], '#ffb070')], .0105, tris_max=900)]
P.run()
