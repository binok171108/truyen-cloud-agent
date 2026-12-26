import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
from scipy.spatial import cKDTree
A = Beasts('/home/user/book/ch10')
# Báo gê-pa đứng, nhìn về +x. Thân dài .32, đuôi .19 (hơn nửa thân), vai cao .19
J = dict(root=(None, (0, 0, 0)), than=('root', (-.045, .176, 0)), nguc=('than', (-.005, .182, 0)), co=('nguc', (.088, .196, 0)), dau=('co', (.128, .228, 0)), mi=('dau', (.166, .258, 0)),
         d1=('than', (-.120, .182, 0)), d2=('d1', (-.150, .172, 0)), d3=('d2', (-.182, .160, 0)), d4=('d3', (-.215, .151, 0)), d5=('d4', (-.248, .147, 0)), d6=('d5', (-.280, .150, 0)))
FX = [(.072, .162), (.060, .108), (.068, .050), (.074, .012)]   # vai, khuỷu, cổ chân trước, bàn chân
HX = [(-.088, .165), (-.070, .108), (-.102, .056), (-.090, .012)]   # hông, gối, khoeo, bàn chân sau
for s, q in ((1, 'A'), (-1, 'B')):
    z = s*.029
    J['v'+q] = ('nguc', (*FX[0], z)); J['k'+q] = ('v'+q, (*FX[1], z)); J['t'+q] = ('k'+q, (*FX[2], z))
    J['h'+q] = ('than', (*HX[0], z)); J['g'+q] = ('h'+q, (*HX[1], z)); J['c'+q] = ('g'+q, (*HX[2], z))
GO, GO1, WH, BK = '#f2b85c', '#d08a3c', '#fff6e6', '#2c2024'
TAIL = curve([(-.112, .184, 0), (-.150, .172, 0), (-.182, .160, 0), (-.215, .151, 0), (-.248, .147, 0), (-.280, .150, 0), (-.304, .157, 0)], 5)
def leg(X, z, r): p = [(a, b, z) for a, b in X]; return [cap(p[0], p[1], r[0], r[1]), cap(p[1], p[2], r[1], r[2]), cap(p[2], p[3], r[2], r[3])]
def paw(x, z): return [ell((x+.007, .010, z), .0175, .0105, .0135)] + [ell((x+.018, .0085, z+q*.0072), .0075, .0078, .0052) for q in (-1.05, -.35, .35, 1.05)]
fF = {s: field(leg(FX, s*.029, (.024, .0145, .0100, .0098))+paw(.074, s*.029), k=.008) for s in (1, -1)}
fH = {s: field([ell((-.086, .148, s*.026), .032, .040, .020, (0, 0, 14))]+leg(HX, s*.029, (.026, .0165, .0092, .0098))+paw(-.090, s*.029), k=.010) for s in (1, -1)}
TOR = [ell((.050, .162, 0), .066, .048, .037, (0, 0, 6)), ell((-.020, .172, 0), .066, .034, .029), ell((-.088, .170, 0), .042, .038, .034), cap((.086, .186, 0), (.126, .224, 0), .031, .027)]
fT = field(TOR, k=.022)
def body(P): return np.minimum(np.minimum(np.minimum(fT(P), fF[1](P)), np.minimum(fF[-1](P), fH[1](P))), fH[-1](P))
def smin(a, b, k): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b*(1-h)+a*h-k*h*(1-h)
def full(P): return smin(smin(fT(P), np.minimum(fF[1](P), fF[-1](P)), .014), np.minimum(fH[1](P), fH[-1](P)), .014)
def centres(f, lo, hi, gap, seed, n=60000):   # tâm đốm rải đều trên mặt lông
    r = np.random.default_rng(seed); Q = r.uniform(lo, hi, (n, 3)); d = f(Q); Q = Q[np.abs(d) < .012]; e = 1e-4
    for _ in range(4):
        d = f(Q); g = np.stack([f(Q+np.eye(3)[i]*e)-f(Q-np.eye(3)[i]*e) for i in range(3)], 1)/(2*e); Q = Q-g*d[:, None]/np.maximum((g*g).sum(1), .2)[:, None]
    keep = []
    for q in Q[np.abs(f(Q)) < .002]:
        k = gap*(.78 if q[1] < .11 else 1)
        if all((q-p)@(q-p) > k*k for p in keep): keep.append(q)
    return np.array(keep)
CB = centres(full, (-.125, .03, -.06), (.135, .245, .06), .0142, 3)
def spots(P, C, r0, r1, seed=1):
    r = np.random.default_rng(seed).uniform(r0, r1, len(C)); d, i = cKDTree(C).query(P); return ss(-(d-r[i]*(1+.14*nz3(P, 260, 5))), -.0007, .0007)
def coat(P, n):
    c = mix(GO, GO1, ss(n[:, 1]*.7+(P[:, 1]-.17)*7+.15*nz3(P, 60, 3), .2, 1.2)*.75); c = mix(c, '#ffd890', ss(nz3(P*np.array([1, .3, 1]), 330, 7), .2, 1)*.28)
    low = ss(-n[:, 1], .15, .75)*(P[:, 1] > .10); inn = ss(-n[:, 2]*np.sign(P[:, 2]), .1, .8)*(P[:, 1] < .15); ngu = ss(P[:, 0]-.085-(P[:, 1]-.15)*.55, .0, .022)*ss(-(P[:, 1]-.205), -.02, .02)*ss(P[:, 1], .118, .140); w = np.clip(np.maximum(np.maximum(low, inn*.85), ngu), 0, 1); w = np.maximum(w, ss(-P[:, 1], -.020, -.006)*.35)
    c = mix(c, WH, w); s = spots(P, CB, .0029, .0044)*(1-ss(w, .35, .8))*ss(P[:, 1], .014, .026); c = over(c, BK, s)
    for x0 in (.074, -.090):   # kẽ ngón chân
        t = ss(-np.abs(np.abs(np.abs(P[:, 2])-.029)-.0052), -.0011, -.0003)+ss(-np.abs(np.abs(P[:, 2])-.029), -.0010, -.0003); c = over(c, '#8a5a3c', np.clip(t, 0, 1)*(P[:, 1] < .014)*(P[:, 0] > x0+.017)*(P[:, 0] < x0+.04)*.8)
    return c
def wbody(P):
    W = {}; t = ss(P[:, 0], -.055, .040); nk = ss((P[:, 0]-.088)*.72+(P[:, 1]-.196)*.70, -.012, .020); W['than'] = 1-t; W['nguc'] = t*(1-nk); W['co'] = t*nk; T = fT(P)
    for fs, X, ns in ((fF, FX, 'vkt'), (fH, HX, 'hgc')):
        for s, q in ((1, 'A'), (-1, 'B')):
            m = ss(T-fs[s](P), -.004, .016)*(P[:, 1] < X[0][1]+.02)*(P[:, 2]*s > 0); m = np.maximum(m, ((P[:, 1] < .100) & (P[:, 2]*s > 0) & ((P[:, 0] > -.01) == (X is FX))).astype(float))
            for k in list(W): W[k] = W[k]*(1-m)
            a = ss(-(P[:, 1]-X[1][1]), -.013, .013); b = ss(-(P[:, 1]-X[2][1]), -.010, .010); W[ns[0]+q] = m*(1-a); W[ns[1]+q] = m*a*(1-b); W[ns[2]+q] = m*a*b
    return W
@A('baogepa', J, tall=.32, reach=.32, tex=1024, azim=-28, elev=14)
def f(F):
    F.part('than', full, coat, 'than', tris=4300, voxel=.0023, tint=(.72, .56, .50), weights=wbody, box=((-.135, -.004, -.065), (.150, .262, .065)))
    # đầu nhỏ tròn, mõm ngắn, vệt nước mắt
    fD = field([ell((.142, .251, 0), .039, .037, .0375), ell((.168, .240, 0), .023, .021, .024), ell((.186, .234, .0075), .0125, .0115, .0115), ell((.186, .234, -.0075), .0125, .0115, .0115), ell((.178, .223, 0), .014, .009, .013), cap((.112, .216, 0), (.136, .240, 0), .026, .028)], k=.010)
    CH = centres(fD, (.10, .22, -.045), (.18, .29, .045), .0092, 8, 30000)
    def dau(P, n):
        x, y, z = P[:, 0], P[:, 1], np.abs(P[:, 2]); c = mix(GO, GO1, ss(n[:, 1]+(y-.255)*10, .3, 1.4)*.7); c = mix(c, '#ffd890', ss(nz3(P, 330, 7), .2, 1)*.25)
        w = np.maximum(ss(-(y-.234)+(x-.17)*.25, -.004, .006), ss(x, .176, .184)*ss(-(y-.246), -.004, .003)); c = mix(c, WH, w); c = over(c, WH, soft(e2(x, y, .160, .2465, .009, .004), .002)*(z > .014)*.8)
        c = over(c, BK, spots(P, CH, .0013, .0022)*(1-w)*ss(-(x-.158), -.004, .004)); c = over(c, BK, spots(P, CH, .0010, .0016, 4)*ss(y, .270, .275))
        tear = seg2(x, y, [(.1735, .2540), (.1795, .2460), (.1820, .2375), (.1785, .2275)], .0024, .0026); c = over(c, '#1e1418', soft(tear, .0007)*(z > .0055))
        mouth = seg2(x, y, [(.1975, .2290), (.1900, .2262), (.1790, .2272)], .0010); c = over(c, '#5a3430', soft(mouth, .0006)); c = over(c, '#5a3430', ss(-z, -.0011, -.0004)*(x > .188)*(y > .227)*(y < .234)); r = np.hypot((x-.188), (y-.233)); dots = ss(-np.abs(((y-.2285)/.0036) % 1-.5), -.22, -.10)*ss(-np.abs(((x-.180)/.0042) % 1-.5), -.22, -.10)*(x > .180)*(x < .192)*(y > .2292)*(y < .2365)*(z > .009); return over(c, '#6a4a3c', dots*.8)
    F.part('dau', fD, dau, 'dau', tris=1250, voxel=.0018, tint=(.72, .56, .50), density=1.7)
    F.part('mui', field([ell((.1965, .2412, 0), .0052, .0042, .0074), ell((.1945, .2385, 0), .0045, .0040, .0040)], k=.003), lambda P, n: mix('#3a2428', '#8a5a5c', ss(n[:, 1]+n[:, 0]*.4, .5, 1.2)*.6), 'dau', tris=150, voxel=.0012, cull=False)
    for s in (1, -1):
        c = np.array([.1668, .2562, s*.0236]); r = .0114; ax = np.array([.74, .10, s*.665]); ax /= np.linalg.norm(ax); up = np.array([0, 1., 0])-ax*ax[1]; up /= np.linalg.norm(up); rt = np.cross(up, ax)
        def mat(P, n, c=c, ax=ax, up=up, rt=rt):   # mắt nhìn chếch ra trước: tròng hổ phách, con ngươi tròn
            u = (P-c)/r; x, y = u@rt, u@up; d = np.hypot(x, y)+9*(u@ax < 0); k = np.tile(hexrgb('#2a181c'), (len(P), 1)); k = over(k, '#e0922e', ss(-d, -.90, -.80)); k = over(k, '#ffd27a', ss(-d, -.86, -.70)*ss(-y, .0, .6)*.8); k = over(k, '#140e16', ss(-d, -.56, -.48)); k = over(k, '#ffffff', ss(-np.hypot(x-.26*1, y-.36), -.25, -.18)); return over(k, '#ffffff', ss(-np.hypot(x+.28, y+.30), -.12, -.07)*.9)
        F.part('vien', field([ell(tuple(c-ax*r*.30), r*1.16, r*1.12, r*1.16)]), '#3a2226', 'dau', tris=180, voxel=.0015, cull=False, occl=False)
        F.part('mat', field([ell(tuple(c), r, r*.95, r)]), mat, 'dau', tris=300, voxel=.0014, density=2.2, cull=False, occl=False)
        F.part('mimat', field([ell(tuple(c), .0128, .0122, .0128)]), lambda P, n: over(np.tile(hexrgb('#e0a24c'), (len(P), 1)), '#2c1a1e', ss(-np.abs(P[:, 1]-.2535+(P[:, 0]-.1655)**2*40*-1), -.0014, -.0006)), 'mi', tris=150, voxel=.0015, cull=False, occl=False)
        def tai(P, n, s=s): fr = ss(n[:, 0], .0, .5); b = mix(BK, GO, ss(np.hypot(P[:, 1]-.285, (P[:, 2]-s*.026)), .010, .013)); return mix(b, mix('#fff0da', '#e8a890', ss(-np.hypot((P[:, 1]-.283), (P[:, 2]-s*.0265)), -.0085, -.004)), fr)
        F.part('tai', field([ell((.127, .283, s*.0265), .0080, .0165, .0152, (s*22, 0, 0))], carve=[ell((.1370, .285, s*.0275), .0072, .0112, .0102, (s*22, 0, 0))], kc=.002), tai, 'dau', tris=260, voxel=.0013, cull=False)
    CT = centres(field([tube([tuple(p) for p in TAIL], .0098)], k=.002), (-.25, .13, -.02), (-.11, .20, .02), .0098, 5, 40000)
    def duoi(P, n):
        x = -P[:, 0]+.0008*nz3(P, 200, 4); c = mix(GO, GO1, ss(n[:, 1], .1, 1)*.6); c = mix(c, WH, ss(-n[:, 1], .3, .9)*.7); c = mix(c, WH, ss(x, .225, .250)); c = over(c, BK, spots(P, CT, .0026, .0038)*ss(-x, -.226, -.222))
        for a, b in ((.232, .240), (.250, .260), (.270, .284)): c = over(c, BK, ss(x, a-.001, a+.001)*ss(-x, -b-.001, -b+.001))
        return c
    F.part('duoi', field([cap(tuple(TAIL[i]), tuple(TAIL[i+1]), a, b) for i, (a, b) in enumerate(zip(*(lambda r: (r[:-1], r[1:]))(np.interp(np.linspace(0, 1, len(TAIL)), [0, .15, .55, .85, 1], [.0135, .0092, .0092, .0122, .0085]))))], k=.004), duoi, 'd1', tris=900, voxel=.0018, weights=chain(['than', 'd1', 'd2', 'd3', 'd4', 'd5', 'd6'], 0, [-.105, -.120, -.150, -.182, -.215, -.248, -.280]), tint=(.72, .56, .50), density=1.2, cull=False)
A.run()
