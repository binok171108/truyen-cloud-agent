import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch03')
# Bạch tuộc ngồi trên đá, mặt hướng +x: túi thân tròn phía sau và trên đôi mắt, tám tay xòe, mỗi tay hai hàng giác hút
GOC = [22, 66, 113, 157, -157, -113, -66, -22]   # hướng của tám tay
KIEU = [('d', 1), ('n', 1), ('d', -1), ('n', 1), ('n', -1), ('n', 1), ('d', 1), ('n', -1)]   # d: đầu tay cong lên khoe giác hút · n: cuộn ngang trên cát
DUNG = [(.030, 0, .070), (.075, 0, .046), (.120, .010, .018), (.162, .020, .012), (.200, .026, .020), (.226, .024, .050), (.222, .016, .082), (.200, .010, .092), (.190, .006, .076)]
NGANG = [(.030, 0, .070), (.075, 0, .046), (.120, 0, .018), (.162, .012, .010), (.200, .036, .008), (.218, .070, .008), (.200, .096, .008), (.174, .092, .008), (.172, .074, .009)]
class Tay:
    def __init__(s, k):
        g = math.radians(GOC[k]); kind, c = KIEU[k]; q = np.array(rcurve(DUNG if kind == 'd' else NGANG, 7), float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; m = 56; t = np.linspace(0, L[-1], m); q = np.stack([np.interp(t, L, q[:, i]) for i in range(3)], 1)
        s.r = .0235*(1-t/L[-1])**.95+.0036; q[:, 2] = np.maximum(q[:, 2], s.r*.96); s.C = np.stack([q[:, 0]*math.cos(g)-c*q[:, 1]*math.sin(g), q[:, 2], -(q[:, 0]*math.sin(g)+c*q[:, 1]*math.cos(g))], 1); s.t = t/L[-1]; s.L = L[-1]
        T = np.gradient(s.C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; dn = np.tile([0, -1., 0], (m, 1)); acc = np.gradient(T, axis=0); acc /= np.maximum(1e-6, np.linalg.norm(acc, axis=1))[:, None]
        if kind == 'n': w = ss(s.t, .45, .68)[:, None]; dn = dn*(1-w)+(acc+np.array([0, .55, 0]))*w        # cuộn vào phía giác hút
        dn = dn-(dn*T).sum(1)[:, None]*T; dn /= np.maximum(1e-6, np.linalg.norm(dn, axis=1))[:, None]
        for i in range(1, m):
            if dn[i] @ dn[i-1] < 0: dn[i] = -dn[i]
        s.T, s.D, s.Bn = T, dn, np.cross(T, dn); s.q = np.r_[0, np.cumsum(np.diff(t)/(1.02*(s.r[1:]+s.r[:-1])/2))]
    def near(s, P):
        out_i = np.empty(len(P), int)
        for a in range(0, len(P), 60000): p = P[a:a+60000]; out_i[a:a+60000] = ((p[:, None]-s.C[None])**2).sum(2).argmin(1)
        i = out_i; h = s.L/(len(s.t)-1); rel = P-s.C[i]; al = np.clip((rel*s.T[i]).sum(1)/h, -.5, .5); f = np.clip(i+al, 0, len(s.t)-1); g = lambda a: np.interp(f, np.arange(len(s.t)), a); C = np.stack([g(s.C[:, k]) for k in range(3)], 1); return i, P-C, g(s.r), g(s.t), g(s.q)
    def sdf(s, P): i, rel, r, t, q = s.near(P); return np.linalg.norm(rel, axis=1)-r
def da(P, n, lo=.0):   # da nâu đỏ lốm đốm, bụng nhạt dần
    a = nz3(P, 34, 5, 2); b = nz3(P, 105, 8); c = mix('#de7452', '#a8443c', ss(a, .02, .42)*.85); c = mix(c, '#f0a076', ss(-a, .10, .6)*.55); c = over(c, '#ffdcb4', ss(b, .50, .62)*.55); return mix(c, '#ffd9b4', ss(n[:, 1], .55, 1)*.20)
def mat(F, c, r, d, joint, seed=0):   # mắt lồi, mống vàng kem, con ngươi là một vạch ngang
    c, d = np.array(c, float), np.array(d, float); d /= np.linalg.norm(d); u = np.cross([0, 1., 0], d); u /= np.linalg.norm(u); v = np.cross(d, u)
    def col(P, n):
        q = (P-c)/r; x, y, f = q @ u, q @ v, (q @ d > 0); k = np.tile(hexrgb('#fff4dc'), (len(P), 1)); k = over(k, '#f2b440', ss(-np.hypot(x, y), -.80, -.70)*f); k = over(k, '#ffe08a', ss(-np.hypot(x, y+.30), -.52, -.30)*.8*f); k = over(k, '#7a3a24', ss(-np.abs(np.hypot(x, y)-.76), -.07, -.02)*f)
        k = over(k, '#241420', ss(-(np.maximum(np.abs(x)-.36, 0)**2+(y*1.0)**2)**.5, -.27, -.21)*f); k = over(k, '#ffffff', ss(-np.hypot(x-.24*(1 if d[2] >= 0 else 1), y-.36), -.21, -.14)*f); return over(k, '#ffffff', ss(-np.hypot(x+.34, y+.26), -.10, -.05)*f*.9)
    F.part('mat', field([ball(tuple(c), r)]), col, joint, tris=300, voxel=r/8, density=2.4, cull=False, occl=False)
def nan(F, big):
    TA = [Tay(k) for k in range(8)]; M, R = ((-.030, .240, 0), (.086, .100, .102)) if big else ((-.058, .196, 0), (.070, .080, .078)); ey = .138 if big else .150
    ngoai = [ell(M, *R)] if big else [ell(M, *R, (0, 0, 22)), ell((-.085, .238, 0), .046, .050, .046)]; trong = ell(M, R[0]-.010, R[1]-.010, R[2]-.010); W_ = (.056, .238, 0); cua = ell(W_, .060, .078, .085)
    gai = lambda P: .0022*np.clip(nz3(P, 62, 3)-.18, 0, 1)
    def tui(P, n):
        c = da(P, n); c = mix(c, '#c4584a', .15)
        if big: i = trong['sdf'](P); o = ell(M, *R)['sdf'](P); c = over(c, '#ffcfb0', ss(-o, .0016, .0030)*ss(i, .0004, .0014)); c = over(c, mix('#ffe9dc', '#f7c8bc', ss(nz3(P, 40, 2), -.2, .6)*.6), ss(-i, -.0012, -.0002))
        return c
    F.part('tui', field(ngoai, k=.03, carve=[trong, cua] if big else (), kc=.001, disp=gai), tui, 'tui', tris=2300 if big else 1300, voxel=.0024 if big else .0026, tint=(.72, .50, .52), density=1.0, ao=.55 if big else 1)
    if big:
        shell = field([ell(M, *R)], disp=gai); F.part('nap', lambda P: np.maximum(np.maximum(shell(P), cua['sdf'](P)+.0004), .0006-trong['sdf'](P)), da, 'nap', tris=620, voxel=.0022, cull=False, occl=False, ao=0)
    # đầu, hai ụ mắt và màng nối các tay
    dau = [ell((.004, .118, 0), .060, .050, .060), ell((-.022, .160 if big else .158, 0), .052, .040, .062 if big else .052), (ell((.0, .064, 0), .086, .046, .086), .05)] + [ell((.030, ey-.002, s*.042), .028, .029, .026) for s in (1, -1)] + [cap((.020, ey+.022, s*.052), (.010, ey+.044, s*.064), .0070, .0020) for s in (1, -1)]
    F.part('dau', field(dau, k=.024, disp=gai), lambda P, n: mix(da(P, n), '#ffdcc4', ss(-n[:, 1], .2, .8)*.8*(P[:, 1] < .07)), 'dau', tris=1650, voxel=.0024, tint=(.72, .50, .52), density=1.15)
    for s in (1, -1): mat(F, (.0435, ey+.002, s*.0550), .0222, (.72, .10, s*.70), 'dau')
    F.part('mi', field([ball((.0435, ey+.002, s*.0550), .0240) for s in (1, -1)]), da, 'mi', tris=420, voxel=.0022, cull=False, occl=False)
    F.part('ong', field([cap((-.006, .132, .050), (.020, .112, .076), .0150, .0110), cap((.020, .112, .076), (.040, .112, .086), .0110, .0098)], k=.006, carve=[cap((.034, .112, .083), (.06, .112, .096), .0062, .0075)]), lambda P, n: mix(da(P, n), '#ffe0c4', .45), 'dau', tris=320, voxel=.0017, cull=False)
    for k, T in enumerate(TA):
        def col(P, n, T=T):
            i, rel, r, t, q = T.near(P); u, v = (rel*T.Bn[i]).sum(1)/r, (rel*T.D[i]).sum(1)/r; c = da(P, n); b = ss(v, .12, .42); c = mix(c, '#ffe0c8', b)
            f = (q % 1)-.5; du = np.abs(u)-.44; d = np.hypot(f*1.02, du); m = ss(v, .30, .52)*ss(t, .10, .16); c = over(c, '#d9826c', ss(-d, -.44, -.38)*m); c = over(c, '#fff6ea', ss(-d, -.37, -.31)*m); return over(c, '#c4705f', ss(-d, -.17, -.11)*m)
        lo, hi = T.C.min(0)-.028, T.C.max(0)+.028
        F.part('tay', T.sdf, col, None, tris=440, voxel=.0024, density=1.25, box=(tuple(lo), tuple(hi)), occl=False, weights=lambda P, T=T, k=k: (lambda w: {f't{k+1}': 1-w, f'u{k+1}': w})(ss(T.near(P)[3], .40, .62)))
    if big:   # trong túi thân: hai mang lông vũ, hai tim nhỏ ở gốc mang, một tim lớn chính giữa, đường máu
        timc = lambda P, n: mix(mix('#c83a5c', '#f2688a', ss(n[:, 0]*.5+n[:, 1]*.6, -.5, .7)), '#ffc4cc', ss(n[:, 1]*.7+n[:, 0]*.6, .92, 1.15)*.8)
        def tim(c, r): c = np.array(c); return [ell(tuple(c+np.array([0, r*.28, z*r*.42])), r*.72, r*.70, r*.62) for z in (1, -1)]+[cap(tuple(c), tuple(c-np.array([0, r*.95, 0])), r*.70, r*.18)]
        F.part('timG', field(tim((.012, .236, 0), .0245), k=.008), timc, 'timG', tris=420, voxel=.0017, density=1.6, cull=False)
        PA, BL, B1 = '#e4f4ff', '#2f78dc', '#8cc8ff'
        for s, j in ((1, 'timT'), (-1, 'timP')):
            F.part('tim', field(tim((.014, .212, s*.0465), .0155), k=.005), timc, j, tris=260, voxel=.0014, density=1.6, cull=False)
            st = [(-.002, .222, s*.056), (-.004, .244, s*.063), (-.008, .270, s*.059), (-.012, .296, s*.043)]; cv = np.array(rcurve(st, 5)); g = [cap(tuple(a), tuple(b), .0042) for a, b in zip(cv[:-1], cv[1:])]
            for i in range(9):
                p = cv[min(len(cv)-1, int((i+.6)/9*(len(cv)-1)))]; tt = cv[min(len(cv)-1, int((i+.6)/9*(len(cv)-1))+1)]-p; tt = tt/max(1e-6, np.linalg.norm(tt)) if np.linalg.norm(tt) > 1e-6 else np.array([0, .8, -s*.6]); nn = np.array([0, -tt[2], tt[1]]); l = .0165*math.sin(math.pi*(i+1.3)/11.5)
                for e in (1, -1): a = p+nn*e*l+tt*.004; g.append(cap(tuple(p), tuple(a+np.array([.004, 0, 0])), .0026, .0021))
            F.part('mang', field(g, k=.0012), lambda P, n: mix(mix(PA, B1, ss(P[:, 1], .212, .235)), BL, ss(P[:, 1], .232, .275)), 'tui', tris=860, voxel=.0013, density=1.3, cull=False, occl=False)
            F.part('ven', field([cap((-.004, .150, s*.020), (.004, .170, s*.040), .0046), cap((.004, .170, s*.040), (.012, .198, s*.0465), .0046)], k=.003), PA, 'tui', tris=150, voxel=.0015, cull=False, occl=False)
            F.part('dan', field([cap((-.006, .268, s*.060), (.004, .272, s*.036), .0046), cap((.004, .272, s*.036), (.010, .254, s*.014), .0046, .0050)], k=.004), BL, 'tui', tris=170, voxel=.0015, cull=False, occl=False)
        F.part('chu', field([cap((.012, .214, 0), (.010, .184, 0), .0066, .0060), cap((.010, .184, 0), (-.006, .150, 0), .0060)], k=.003), lambda P, n: mix(BL, B1, ss(n[:, 1]+n[:, 0], .6, 1.2)*.5), 'tui', tris=170, voxel=.0017, cull=False, occl=False)
import beast
_snap = beast.snapshot
def chup(path, objs, **k):   # ảnh mẫu: mắt mở, cửa sổ mở
    arm = objs[0]
    for n in ('mi', 'nap'):
        if n in arm.pose.bones: arm.pose.bones[n].scale = (.05, .05, .05)
    _snap(path, objs, **k)
    if os.environ.get('XEM'):
        for i, (e, z) in enumerate(((14, 74), (12, -28))): _snap(f'/tmp/03_v_{os.path.basename(path)[:-4]}{i}.png', objs, size=560, elev=e, azim=z)
beast.snapshot = chup
def khop(big):
    J = dict(root=(None, (0, 0, 0)), than=('root', (0, .06, 0)), dau=('than', (0, .10, 0)), tui=('dau', (-.02, .15, 0)), mi=('dau', (.022, .145, 0)))
    if big: J.update(nap=('tui', (.050, .238, 0)), timG=('tui', (.012, .236, 0)), timT=('tui', (.014, .212, .0465)), timP=('tui', (.014, .212, -.0465)))
    for k in range(8): T = Tay(k); J[f't{k+1}'] = ('than', tuple(T.C[4])); J[f'u{k+1}'] = (f't{k+1}', tuple(T.C[28]))
    return J
A('bachtuoc', khop(0), tall=.36, reach=.275, elev=14, azim=-28)(lambda F: nan(F, 0))
A('btto', khop(1), tall=.37, reach=.275, elev=8, azim=76, q=50)(lambda F: nan(F, 1))
A.run()
