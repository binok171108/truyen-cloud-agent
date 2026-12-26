import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch28'); T2 = 2*math.pi
# ── Pô-líp khổng lồ: cốc đá vôi có vách tỏa tròn, thân ống mềm màu mật, đốm tảo vàng nâu trong thịt, đĩa miệng, 12 tua (bội của sáu)
YD, RD, LT, ZC = .172, .046, .126, .010
def goc(i): return T2*(i+.5)/12
JP = dict(root=(None, (0, 0, 0)), than=('root', (0, .024, 0)))
for i in range(12): a = goc(i); JP[f't{i+1}'] = ('than', (math.cos(a)*RD, YD, math.sin(a)*RD)); JP[f't{i+1}x'] = (f't{i+1}', (math.cos(a)*(RD+.036), YD+.036+.008*(i % 2), math.sin(a)*(RD+.036)))
def tao(P, k, amt=1.0): return over(k, '#a8641c', ss(nz3(P, 330, 7), .40, .56)*amt)                      # đốm tảo tí hon
def than_c(P, n):
    y = P[:, 1]; k = mix('#ff9068', '#ffb884', ss(y, .03, .15)); k = mix(k, '#ffe6c4', ss(np.sin(np.arctan2(P[:, 2], P[:, 0])*12), .35, .95)*.45); k = tao(P, k, .60); k = mix(k, '#ffe9cc', ss(n[:, 1], .5, 1)*.6*ss(y, .15, .17))
    r = np.hypot(P[:, 0], P[:, 2]); k = over(k, '#ffcf6a', ss(np.sin(np.arctan2(P[:, 2], P[:, 0])*12+math.pi), .3, .8)*ss(y, YD, YD+.006)*ss(r, .018, .024)*.8); k = over(k, '#fff4dc', ss(-r, -.0200, -.0180)*ss(y, YD, YD+.004)); return over(k, '#9c2c4c', ss(-np.hypot(P[:, 0]*.62, P[:, 2]*1.25), -.0088, -.0070)*ss(y, YD+.002, YD+.006))
def polip(F, cat=False, dens=1.0, q=1.0):
    ca = lambda P: (P[:, 2]-ZC) if cat else np.full(len(P), -1.)
    a_ = [T2*i/24 for i in range(24)]
    def coc_c(P, n):
        r = np.hypot(P[:, 0], P[:, 2]); k = mix('#cfae9c', '#fffaf0', ss(P[:, 1]+n[:, 1]*.02, -.01, .06)); k = mix(k, '#b89a94', ss(-r, -.080, -.060)*ss(-P[:, 1], -.064, -.03)*.55); k = mix(k, '#e8cfc0', ss(nz3(P, 60, 3), .2, .7)*.5)
        return over(k, '#fff3e2', ss(-np.abs(P[:, 2]-ZC), -.0012, -.0004)*.9) if cat else k
    F.part('coc', field([lathe([(.108, 0), (.104, .030), (.098, .058), (.092, .066), (.084, .063), (.080, .052), (.080, .014), (0, .014), (0, 0)], n=40)]+[box((math.cos(a)*.0745, .034, math.sin(a)*.0745), .0115, .0245 if i % 2 else .020, .0026, .001, (0, -math.degrees(a), 0)) for i, a in enumerate(a_)], k=.003, disp=lambda P: .0014*np.sin(np.arctan2(P[:, 2], P[:, 0])*24)*ss(np.hypot(P[:, 0], P[:, 2]), .088, .098), clip=ca), coc_c, 'root', tris=int(2100*q), voxel=.0026, density=dens*.8, tint=(.66, .56, .62))
    def tc(P, n):
        k = than_c(P, n)
        if not cat: return k
        m = ss(-np.abs(P[:, 2]-ZC), -.0010, -.0004)*ss(n[:, 2], .55, .8); x, y = np.abs(P[:, 0]), P[:, 1]; hang = ell((0, .098, 0), .036, .060, .036)['sdf'](P); hang = np.minimum(hang, cap((0, .14, 0), (0, .19, 0), .010, .009)['sdf'](P))
        w = tao(P*np.array([1, 1, 0])+np.array([0, 0, .3]), mix('#ffc890', '#ffe4bc', ss(nz3(P, 40), -.3, .5)), 1.0); w = over(w, '#ffffff', ss(-np.abs(hang-.0025), -.0022, -.0010)); k = np.where((m > .5)[:, None], w, k)
        trong = ss(-hang, -.0008, .0010); u = mix('#e8587c', '#ffa0a8', ss(y, .05, .15)); u = mix(u, '#ffd0c8', ss(np.sin(np.arctan2(P[:, 2]-.0, P[:, 0])*14), .45, .9)*.6); return np.where(((m <= .5)*(hang < .0022))[:, None], u, k)
    F.part('than', field([cap((0, .034, 0), (0, .15, 0), .050, .045), (ell((0, YD-.004, 0), .057, .0115, .057), .016), (ell((0, YD+.006, 0), .019, .0085, .019), .006)], k=.012, carve=([ell((0, .098, 0), .036, .060, .036), cap((0, .14, 0), (0, .20, 0), .010, .009)] if cat else []), kc=.003, clip=lambda P: np.maximum(.020-P[:, 1], ca(P))), tc, 'than', tris=int(1900*q), voxel=.0024, density=dens*1.25, tint=(.76, .48, .50))
    for i in range(12):
        a = goc(i)
        if cat and math.sin(a)*RD > .004: continue
        c, s = math.cos(a), math.sin(a); u = np.array([c, 0, s]); p = np.array([c*RD, YD-.002, s*RD]); e0 = 56 if i % 2 else 38; pts = [p]
        for k_ in range(6): e = math.radians(e0+(-9, -4, 3, 10, 16, 20)[k_]); p = p+(u*math.cos(e)+np.array([0, math.sin(e), 0]))*LT/6; pts.append(p)
        prims = [cap(tuple(pts[j]), tuple(pts[j+1]), .0136-.0011*j, .0125-.0011*j) for j in range(6)]+[ell(tuple(pts[6]), .0112, .0112, .0112)]
        S = np.array(pts)
        def tt(P, S=S): d = np.linalg.norm(P[:, None]-S[None], axis=2); w = 1/np.maximum(d, 1e-4)**3; return (w*np.arange(7)).sum(1)/w.sum(1)/6
        def col(P, n, tt=tt):
            t = tt(P); k = mix('#ff9a68', '#ffd084', ss(t, .05, .65)); k = tao(P, k, .55*ss(-t, -.75, -.4)); k = over(k, '#fff6dc', ss(nz3(P, 300, 5), .30, .46)*ss(t, .15, .3)*.85); return over(k, '#fffdf2', ss(t, .86, .95))
        def w(P, tt=tt, i=i): t = tt(P); b = ss(t, .0, .10); q_ = ss(t, .28, .52); return {'than': 1-b, f't{i+1}': b*(1-q_), f't{i+1}x': b*q_}
        F.part('tua', field(prims, k=.004), col, tris=int(330*q), voxel=.0026, density=dens*.9, cull=False, occl=False, weights=w)
@A('polip', JP, tall=.31, reach=.17, azim=-10, elev=22)
def f(F): polip(F)
@A('polipcat', JP, tall=.31, reach=.17, azim=-10, elev=14)
def f(F): polip(F, True)
@A('polipnho', JP, tall=.31, reach=.17, tex=512, azim=-10, elev=22)
def f(F): polip(F, q=.42)
# ── Cành san hô thật: nhánh san hô, đầu nhánh sáng; mỗi đầu nhánh một cụm pô-líp sáu cánh nở hoặc thụt vào
def canh():
    r = random.Random(9); br, tips = [], []
    def go(p, d, L, R, k):
        d = d/np.linalg.norm(d); q = p+d*L; br.append((p, q, R, R*.86))
        if k == 0: tips.append((q, d)); return
        s = np.cross(d, [0, 0, 1.]); s /= max(1e-6, np.linalg.norm(s))
        for g in ((-1, 1) if k < 2 else (-1, .15, 1)): go(q, d+s*g*(r.uniform(.50, .62) if k == 1 else .95)+np.array([0, .12, r.uniform(-.5, .5)*(.9 if k == 1 else .5)]), L*(r.uniform(.62, .72) if k == 1 else .86), R*.82, k-1)
    go(np.array([0, -.004, 0]), np.array([0, 1., 0]), .076, .021, 2); go(np.array([.004, .040, .004]), np.array([.95, .80, .2]), .074, .0155, 1); go(np.array([-.004, .030, 0]), np.array([-1, .78, .1]), .078, .0155, 1); return br, tips
BR, TIP = canh(); JC = dict(root=(None, (0, 0, 0)))
for i, (q, d) in enumerate(TIP): JC[f'h{i+1}'] = ('root', tuple(q))
@A('canhsan', JC, tall=.26, reach=.20, azim=-6, elev=8)
def f(F):
    TP = np.array([q for q, d in TIP])
    def c(P, n): t = np.min(np.linalg.norm(P[:, None]-TP[None], axis=2), 1); k = mix('#c85a9c', '#f08cc0', ss(P[:, 1]+n[:, 1]*.03, .0, .16)); k = mix(k, '#ffe4f0', ss(-t, -.034, -.008)*.85); return over(k, '#8c3a7c', ss(nz3(P, 190, 4), .46, .62)*.55)
    F.part('canh', field([cap(tuple(a), tuple(b), r0, r1) for a, b, r0, r1 in BR]+[ell((0, .002, 0), .042, .014, .036)], k=.0045, disp=lambda P: .0010*nz3(P, 150, 4)), c, 'root', tris=2600, voxel=.0024, density=1.2, tint=(.6, .42, .62))
    r = random.Random(3)
    for i, (q, d) in enumerate(TIP):
        s = np.cross(d, [.3, .1, 1.]); s /= np.linalg.norm(s); t = np.cross(d, s); pr, cs = [], []
        for m in range(6):
            a = T2*m/5+i; e = d if m == 5 else d*.42+(s*math.cos(a)+t*math.sin(a)); e = e/np.linalg.norm(e); c0 = q-d*(0 if m == 5 else .010); o = c0+e*.0225; cs.append((o, e)); pr.append(cap(tuple(c0+e*.008), tuple(o), .0044, .0040)); u = np.cross(e, [.2, 1, .1]); u /= np.linalg.norm(u); v = np.cross(e, u)
            for b in range(6): g = T2*b/6; w = u*math.cos(g)+v*math.sin(g); pr.append(cap(tuple(o), tuple(o+w*.0125+e*.0044), .0036, .0028))
        CO = np.array([o for o, e in cs])
        def pc(P, n, CO=CO): dd = np.min(np.linalg.norm(P[:, None]-CO[None], axis=2), 1); return over(mix('#ffe27a', '#fffbe8', ss(dd, .004, .0095)), '#f0a030', ss(-dd, -.0036, -.0020))
        F.part('hoa', field(pr, k=.0010), pc, f'h{i+1}', tris=430, voxel=.0016, density=.9, cull=False, occl=False)
# ── Hải sâm đen: xúc xích phủ cát, chừa hàng đốm tròn; miệng một đầu cúi xuống cát, vòng 20 tua ngắn; chân ống tí hon; không có mắt
HS = [(-.132, .032, .024), (-.112, .035, .032), (-.07, .037, .036), (-.01, .039, .038), (.05, .038, .037), (.105, .034, .032), (.142, .026, .024)]
JH = dict(root=(None, (0, 0, 0)), k1=('root', (-.05, .036, 0)), k0=('k1', (-.105, .030, 0)), k2=('root', (.02, .037, 0)), k3=('k2', (.085, .034, 0)), mieng=('k3', (.146, .024, 0)))
WH = lambda P: (lambda x: {'k0': 1-ss(x, -.115, -.075), 'k1': ss(x, -.115, -.075)*(1-ss(x, -.05, .0)), 'root': ss(x, -.05, .0)*(1-ss(x, .0, .045)), 'k2': ss(x, .0, .045)*(1-ss(x, .07, .115)), 'k3': ss(x, .07, .115)})(P[:, 0])
@A('haisam', JH, tall=.09, reach=.19, azim=-18, elev=18)
def f(F):
    def c(P, n):
        a = np.arctan2(P[:, 2], P[:, 1]-.036); k = mix('#2c2230', '#5a4450', ss(n[:, 1], -.2, 1)); k = mix(k, '#8a6a68', ss(nz3(P, 90, 3), .3, .8)*.3)
        s = P[:, 0]*44; row = np.minimum(np.abs(np.abs(a)-.62), 9); dx = (np.abs(s % 1-.5)); dot = np.hypot((dx-.0)/44, (np.abs(a)-.62)*.036); cat = ss(np.cos(a)+.22*nz3(P, 60, 6), .18, .55)*ss(-np.abs(P[:, 0]), -.142, -.112); cat = cat*ss(dot, .0062, .0078); k = over(k, '#e8d2ac', cat*.92*ss(nz3(P, 260, 2)+.75, .2, .5)); return over(k, '#1c1622', ss(-P[:, 1], -.012, -.004)*.5)
    F.part('than', field([ell((x, y, 0), .042, r*.92, r) for x, y, r in HS]+[cap((-.12, .031, 0), (.11, .034, 0), .029, .032)], k=.022, disp=lambda P: .0012*nz3(P, 120, 3)-.0011*np.maximum(0, np.sin(P[:, 0]*210))), c, 'root', tris=2300, voxel=.0024, density=1.5, weights=WH)
    ch = [(x_, z_) for x_ in np.linspace(-.118, .118, 19) for z_ in (.012, .022, .031)]
    F.part('chan', field([cap((x_, .012, z_*.9), (x_+.002, .0028, z_*1.02), .0022, .0030) for x_, z_ in ch]), lambda P, n: mix('#f0b088', '#8a5a58', ss(P[:, 1], .003, .012)), 'root', tris=900, voxel=.0017, density=.8, cull=False, occl=False, weights=WH)
    pr = []
    for i in range(20):
        a = T2*i/20; R = .013 if i % 2 else .019; o = np.array([.155, .020, 0])+np.array([.25*math.cos(a)*R, math.cos(a)*R*.7, math.sin(a)*R]); e = np.array([.55, -.75+.25*math.cos(a), math.sin(a)*.55]); e /= np.linalg.norm(e); L = max(.006, (o[1]-.003)/abs(e[1])*.80); L = min(L, .026); m = o+e*L; pr += [cap(tuple(o), tuple(m), .0026, .0022), ell(tuple(m), .0050, .0034, .0050)]
    F.part('mieng', field(pr+[ell((.150, .023, 0), .012, .016, .019)], k=.0014), lambda P, n: mix('#ffb27c', '#fff0c8', ss(-P[:, 1], -.018, -.004)), 'mieng', tris=1500, voxel=.0016, density=1.2, cull=False, occl=False)
# ── Cá thia xanh nhỏ: bạn qua đường
@A('cathia', dict(root=(None, (0, 0, 0)), than=('root', (0, .10, 0)), duoi=('than', (-.075, .10, 0)), vayA=('than', (.03, .088, .024)), vayB=('than', (.03, .088, -.024))), tall=.19, reach=.16, tex=512, azim=-16, elev=8)
def f(F):
    def c(P, n): k = mix('#1c5cd8', '#46b4ff', ss(P[:, 1]+n[:, 1]*.03, .06, .15)); k = plume(P, '#ffffff', '#cfe4ff', 80, amt=.6, hi=0)*k; return over(k, '#ffd83c', ss(-P[:, 0], .052, .064))
    F.part('than', field([ell((.02, .10, 0), .085, .047, .026), ell((-.04, .10, 0), .055, .031, .016), ell((.0, .139, 0), .05, .016, .006), ell((-.01, .060, 0), .036, .014, .006)], k=.014), c, 'than', tris=900, voxel=.0026, density=1.2)
    F.part('duoi', field([ell((-.105, .117, 0), .034, .011, .006, (0, 0, -32)), ell((-.105, .083, 0), .034, .011, .006, (0, 0, 32)), ell((-.082, .10, 0), .016, .014, .008)], k=.006), '#ffd83c', 'duoi', tris=240, voxel=.0022, cull=False, occl=False)
    for s, k in ((1, 'A'), (-1, 'B')): F.part('vay', field([ell((.014, .084, s*.032), .018, .010, .003, (0, 26*s, -14))]), '#ffe06a', 'vay'+k, tris=130, voxel=.002, cull=False, occl=False); eye3(F, (.071, .108, s*.0165), .0098, 'than', iris='#2a4aa0', side=s, tris=200)
A.run()
