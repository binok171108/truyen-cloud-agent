import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
from claylib import _poly_sdf
A = Beasts('/home/user/book/ch18')
def tron(p, n=3):   # làm tròn đa giác (Chaikin)
    p = np.array(p, float)
    for _ in range(n): q = np.roll(p, -1, 0); p = np.stack([p*.75+q*.25, p*.25+q*.75], 1).reshape(-1, 2)
    return [tuple(v) for v in p]
# ── Cá hề Amphiprion ocellaris: cam tươi, đúng ba vạch trắng viền đen mảnh, đuôi tròn. Đầu hướng +x
LUNG = tron([(.064, .128), (.066, .152), (.050, .168), (.022, .1765), (-.008, .1735), (-.027, .1655), (-.044, .1775), (-.066, .180), (-.082, .164), (-.080, .126), (0, .120)])
HAU = tron([(-.018, .066), (-.032, .040), (-.052, .025), (-.074, .029), (-.086, .050), (-.080, .084), (-.03, .086)])
DUOI = tron([(-.088, .117), (-.112, .131), (-.140, .139), (-.162, .127), (-.170, .103), (-.162, .079), (-.140, .067), (-.112, .075), (-.088, .089)])
BUNG = tron([(.056, .066), (.046, .034), (.030, .014), (.016, .018), (.018, .044), (.036, .068)])
def vach(P):      # ba vạch: đầu · giữa thân (phình ra trước) · gốc đuôi -> (khoảng cách tới mép, âm là ở trong)
    x, y = P[:, 0], P[:, 1]; a = np.abs(x-(.0740-6.0*(y-.104)**2+.10*(y-.10)))-.0100; b = np.abs(x-(.0010+.0125*np.exp(-((y-.103)/.021)**2)))-.0110; c = np.abs(x-(-.0880))-.0068
    return np.minimum(np.minimum(a, b), c)
def cam(P, n):
    k = mix('#ff8a22', '#f0600c', ss(P[:, 1]+.006*nz3(P, 40), .108, .152)); k = mix(k, '#ffb648', ss(-P[:, 1], -.082, -.052)*.9); k = mix(k, '#ff9a34', ss(P[:, 0], .095, .13)*.5)
    q = plume(P, '#ffffff', '#c8c8c8', 92, dirv=(-1, 0, 0), amt=.5, hi=0); return k*(1-.16*(1-q[:, :1])*3*ss(-np.abs(P[:, 0]-.0), -.09, -.05)[:, None])
def soc(k, P, e=.0030): d = vach(P); k = over(k, '#241a24', ss(-d, -e, -e+.0011)); return over(k, '#fffdf6', ss(-d, -.0004, .0006))
W3 = chain(['duoi2', 'duoi1', 'than'], 0, [-.098, -.048, .0])
@A('cahe', dict(root=(None, (0, 0, 0)), than=('root', (0, .100, 0)), duoi1=('than', (-.040, .103, 0)), duoi2=('duoi1', (-.094, .103, 0)), vayA=('than', (.050, .088, .029)), vayB=('than', (.050, .088, -.029)), bungA=('than', (.050, .066, .010)), bungB=('than', (.050, .066, -.010))), tall=.20, reach=.19, azim=-16, elev=8)
def f(F):
    def than(P, n):
        k = soc(cam(P, n), P); m = np.abs(P[:, 1]-(.0945-.9*(P[:, 0]-.128)))                                       # khe miệng nhỏ
        return over(k, '#8a3420', ss(-m, -.0013, -.0005)*ss(P[:, 0], .1215, .1245)*.85)
    F.part('than', field([ell((.030, .101, 0), .088, .0535, .0315), ell((.080, .102, 0), .050, .0415, .0275), ell((.112, .099, 0), .0235, .0235, .0180), ell((-.040, .102, 0), .066, .0370, .0225), (ell((-.086, .103, 0), .026, .0195, .0105), .014), (ell((.130, .0985, 0), .0075, .0060, .0085), .006), (ell((.128, .0915, 0), .0075, .0045, .0080), .005)], k=.020), than, tris=2300, voxel=.0021, density=1.7, tint=(.72, .5, .48), weights=W3)
    def vien(poly, w=.0055, nan=None):
        def g(P, n):
            d = _poly_sdf(P[:, :2], poly); k = mix('#ff7a18', '#ffa03c', ss(nz3(P, 40), -.3, .6)*.5); a = nan(P); k = mix(k, '#d85410', ss(np.sin(a), .55, .95)*.45); k = np.where((vach(P) < .003)[:, None]*(P[:, 1:2] > .11), soc(k, P), k)
            return over(k, '#1c1620', ss(d, -w-.0007, -w+.0007))
        return g
    F.part('lung', field([extr(LUNG, .0056)]), vien(LUNG, .0044, lambda P: P[:, 0]*760+P[:, 1]*160), tris=620, voxel=.0017, density=1.6, cull=False, occl=False, weights=W3)
    F.part('hau', field([extr(HAU, .0056)]), vien(HAU, .0056, lambda P: P[:, 0]*760-P[:, 1]*200), tris=380, voxel=.0017, density=1.6, cull=False, occl=False, weights=W3)
    F.part('duoi', field([extr(DUOI, .0060)]), vien(DUOI, .0074, lambda P: np.arctan2(P[:, 1]-.103, -(P[:, 0]+.07))*34), 'duoi2', tris=520, voxel=.0017, density=1.7, cull=False, occl=False)
    for s, k in ((1, 'A'), (-1, 'B')):
        c = np.array([.0265, .084, s*.0425]); a = math.radians(29*s); u = np.array([-math.cos(a), 0, math.sin(a)])     # vây ngực tròn như chiếc quạt
        def quat(P, n, c=c, u=u): q = P-c; x, y = (q @ u)/.0290, q[:, 1]/.0235; r = np.hypot(x, y); t = np.arctan2(y, x+1.15); kk = mix('#ff7214', '#ffa840', ss(x, -.9, .8)); kk = mix(kk, '#d85410', ss(np.sin(t*30), .5, .95)*.5); return over(kk, '#1c1620', ss(r, .77, .82)*ss(x, -.45, -.25))
        F.part('vay', field([ell(tuple(c), .0290, .0235, .0036, (0, 29*s, 0)), (cap((.052, .088, s*.030), (.040, .086, s*.036), .0075, .006), .005)], k=.004), quat, 'vay'+k, tris=360, voxel=.0016, density=1.9, cull=False, occl=False)
        def bu(P, n): d = _poly_sdf(P[:, :2], BUNG); return over(mix('#ff7a18', '#ffa840', ss(np.sin(P[:, 0]*700), -.2, .9)*.6), '#1c1620', ss(d, -.0062, -.0048)*ss(-P[:, 1], -.05, -.04))
        F.part('bung', field([extr(BUNG, .0050, (0, 0, s*.010), (0, 0, 0))]), bu, 'bung'+k, tris=260, voxel=.0017, density=1.3, cull=False, occl=False)
        eye3(F, (.1010, .1105, s*.0238), .0112, 'than', iris='#d8741c', side=s, ring=lambda P, n: solid('#ffb24c')(P, n), look=(.30, .10), tris=300)
# ── Cá bướm vàng: thân tròn dẹt, mõm nhọn, dải đen qua mắt
BTH = tron([(.100, .098), (.074, .118), (.050, .146), (.010, .168), (-.040, .170), (-.066, .148), (-.072, .118), (-.080, .110), (-.080, .092), (-.072, .084), (-.066, .054), (-.040, .032), (.010, .034), (.050, .054), (.074, .082)], 2)
BDU = tron([(-.072, .112), (-.100, .128), (-.112, .124), (-.110, .101), (-.112, .078), (-.100, .074), (-.072, .090)], 2)
@A('cabuom', dict(root=(None, (0, 0, 0)), than=('root', (0, .10, 0)), duoi=('than', (-.074, .101, 0)), vayA=('than', (.030, .088, .018)), vayB=('than', (.030, .088, -.018))), tall=.19, reach=.13, tex=512, azim=-16, elev=8)
def f(F):
    def c(P, n):
        d = _poly_sdf(P[:, :2], BTH); k = mix('#ffffff', '#ffd61c', ss(P[:, 0]+.35*(.10-P[:, 1]), .062, .010)); q = (P[:, 0]*.75-P[:, 1]*.65); k = over(k, '#f0982c', ss(np.sin(q*430), .35, .85)*ss(-P[:, 0], -.035, .0)*.55)
        k = over(k, '#241c28', ss(-np.abs(P[:, 0]-.0585-.10*(P[:, 1]-.10)), -.0098, -.0078)); k = over(k, '#ff9a1c', ss(d, -.013, -.009)*ss(-P[:, 0], -.035, .0)); k = over(k, '#241c28', ss(d, -.0042, -.0026)*ss(-P[:, 0], -.03, .0)); return k
    F.part('than', field([ell((-.004, .101, 0), .074, .058, .0190), (ell((.056, .101, 0), .036, .022, .0130), .02), (cap((.070, .099, 0), (.098, .0965, 0), .0085, .0042), .010), (extr(BTH, .0055), .006)], k=.012), c, 'than', tris=1100, voxel=.0024, density=1.4)
    F.part('duoi', field([extr(BDU, .0050)]), lambda P, n: over(np.tile(hexrgb('#ffe24c'), (len(P), 1)), '#ffffff', ss(-P[:, 0], .098, .102)), 'duoi', tris=200, voxel=.0020, cull=False, occl=False)
    for s, k in ((1, 'A'), (-1, 'B')):
        F.part('vay', field([ell((.016, .085, s*.026), .018, .011, .0028, (0, 26*s, -12))]), '#ffe88a', 'vay'+k, tris=130, voxel=.0018, cull=False, occl=False); eye3(F, (.0600, .1075, s*.0125), .0078, 'than', iris='#8a6a3c', side=s, look=(.2, .1), tris=200)
# ── Hải quỳ: chân bám, thân cột, đĩa tròn miệng ở giữa, tua ngón tay đầu hơi phồng; 16 cụm tua, mỗi cụm hai khớp
RI = [(7, 3, .098, 30, .098), (5, 3, .072, 58, .094), (4, 2, .048, 76, .084)]          # (cụm, số tua mỗi cụm, bán kính gốc, góc ngẩng, chiều dài)
YD = .108
def tuas():
    out, r = [], random.Random(5)
    for j, (g, m, R, el_, L) in enumerate(RI):
        for i in range(g):
            T = []
            for q in range(m):
                a = PI2_*(i+(q+.5)/m)/g+j*.31; R_ = R+(-.007 if (i*m+q) % 2 else .006); e0 = math.radians(el_+r.uniform(-8, 8)); l = L*r.uniform(.9, 1.1); tw = r.uniform(-.35, .35); p = np.array([math.cos(a)*R_, YD+(.004 if j else .0)-max(0, R_-.095)*.5, math.sin(a)*R_]); pts = [p]
                for s in range(5): e = e0+(.26*s if j < 1 else .10*s-.1); b = a+tw*s*.35; p = p+np.array([math.cos(b)*math.cos(e), math.sin(e), math.sin(b)*math.cos(e)])*l/5; pts.append(p)
                T.append((pts, l))
            am = PI2_*(i+.5)/g+j*.31; b0 = np.mean([t[0][0] for t in T], 0); b1 = np.mean([t[0][3] for t in T], 0); out.append((f'{"nmt"[j]}{i+1}', T, tuple(b0), tuple(b1), am))
    return out
PI2_ = 2*math.pi; TU = tuas(); JH = dict(root=(None, (0, 0, 0)), dia=('root', (0, .09, 0)))
for n_, T, b0, b1, am in TU: JH[n_] = ('dia', b0); JH[n_+'x'] = (n_, b1)
def haiquy(F, c0, c1, tip, cot0, cot1, mieng, dens=1.0):
    def cot(P, n): r = np.hypot(P[:, 0], P[:, 2]); t = np.arctan2(P[:, 2], P[:, 0]); k = mix(cot0, cot1, ss(P[:, 1]+.012*nz3(P, 30), .01, .10)); k = mix(k, '#ffffff', ss(np.sin(t*22), .6, .95)*.16*ss(-P[:, 1], -.095, -.08)); k = over(k, c0, ss(P[:, 1]+n[:, 1]*.01, .1015, .107)); k = over(k, mix(c0, '#ffffff', np.array([.35]))[0], ss(np.sin(t*24), .2, .8)*ss(P[:, 1], .104, .107)*.6*ss(r, .024, .034)); k = over(k, mieng, ss(-r, -.0245, -.0215)*ss(P[:, 1], .1, .104)); return over(k, '#5a2450', ss(-np.hypot(P[:, 0]*.62, P[:, 2]*1.5), -.0095, -.0070)*ss(P[:, 1], .1, .104))
    F.part('cot', field([ell((0, .004, 0), .086, .012, .086), cap((0, .012, 0), (0, .075, 0), .066, .070), (ell((0, .092, 0), .112, .0165, .112), .022), (ell((0, .107, 0), .026, .0090, .026), .008)], k=.018, disp=lambda P: .0016*np.sin(np.arctan2(P[:, 2], P[:, 0])*22)*ss(-P[:, 1], -.09, -.07), clip=lambda P: -P[:, 1]), cot, 'dia', tris=1500, voxel=.0036, density=dens, tint=(.6, .5, .66))
    for n_, T, b0, b1, am in TU:
        prims = []; BA = np.array([t[0][0] for t in T]); L = np.mean([t[1] for t in T])
        for pts, l in T:
            for s in range(5): r0 = .0098-.0009*s; prims.append(cap(tuple(pts[s]), tuple(pts[s+1]), r0, .0089-.0009*s if s < 4 else .0072))
            prims.append(ell(tuple(pts[5]), .0098, .0098, .0098))
        D = lambda P, BA=BA: np.min(np.linalg.norm(P[:, None]-BA[None], axis=2), 1)
        def col(P, n, D=D, L=L): t = D(P)/L; k = mix(c0, c1, ss(t, .02, .75)); k = mix(k, '#ffffff', ss(n[:, 1], .2, 1)*.22); return over(k, tip, ss(t+.03*nz3(P, 60), .88, .97))
        def w(P, n_=n_, D=D, L=L): d = D(P); a = ss(d, .004, .022); t = ss(d, .32*L, .78*L); return {'dia': 1-a, n_: a*(1-t), n_+'x': a*t}
        F.part('tua', field(prims, k=.0045), col, tris=152*len(T), voxel=.0030, density=dens*.62, cull=False, occl=False, weights=w)
@A('haiquy', JH, tall=.22, reach=.20, azim=-10, elev=26)
def f(F): haiquy(F, '#6cc0a8', '#d4f4d4', '#f07ac4', '#6a3cb0', '#a86ae0', '#fff0b8', .9)
@A('haiquyv', JH, tall=.22, reach=.20, tex=512, azim=-10, elev=26)
def f(F): haiquy(F, '#f0903c', '#ffe89a', '#f0504c', '#2f74a8', '#5ab4cc', '#fff6d0', .9)
# ── Một tua phóng to: cửa sổ nhìn vào da, bốn chiếc hũ có sợi cuộn, nút bấm ngoài miệng hũ
HY = [.086, .123, .160, .197]; HZ = .016
JT = dict(root=(None, (0, 0, 0)), tua=('root', (0, .02, 0)), nut=('tua', (-.050, .14, HZ)))
for i, y in enumerate(HY): JT[f'soi{i+1}'] = ('tua', (-.0135, y, HZ)); JT[f'hu{i+1}'] = ('tua', (-.030, y, HZ))
@A('tualon', JT, tall=.32, reach=.11, azim=-12, elev=6)
def f(F):
    def t(P, n):
        y = P[:, 1]; k = mix('#6cc0a8', '#c8f0d0', ss(y, .02, .24)); k = mix(k, '#ffffff', ss(n[:, 1]+n[:, 2]*.3, .1, 1.1)*.30); k = over(k, '#f07ac4', ss(y+.006*nz3(P, 30), .262, .276))
        r = np.hypot(P[:, 0]/1.0, P[:, 2]); trong = ss(.045-r+.010*ss(y, .20, .27)-.004*ss(-y, -.12, -.03), .0020, .0036)*(y < .262)*(y > .04); q = mix('#ffe4ec', '#f8b8cc', ss(nz3(P, 50), -.3, .6)); q = over(q, '#fff8f0', ss(-np.abs(r-.034), -.0016, -.0006)); return over(k, q, trong)
    F.part('tua', field([cap((0, .0, 0), (0, .09, 0), .054, .046), cap((0, .09, 0), (0, .24, 0), .046, .046), ell((0, .262, 0), .054, .050, .054)], k=.02, carve=[box((-.030, .1415, .045), .060, .083, .040, .008)], kc=.004, clip=lambda P: -P[:, 1]), t, 'tua', tris=2300, voxel=.0024, density=1.5)
    for i, y in enumerate(HY):
        def hu(P, n, y=y): d = np.hypot(P[:, 1]-y, P[:, 2]-HZ); k = mix('#4a7cc8', '#8cc4f0', ss(n[:, 1], -.6, .9)); return over(k, '#dcf0ff', ss(-d, -.0128, -.0116))
        F.part('hu', field([cap((-.0350, y, HZ), (-.0170, y, HZ), .0150, .0150)], k=0, carve=[cap((-.0600, y, HZ), (-.0160, y, HZ), .0118, .0118), box((-.030, y, HZ+.020), .040, .03, .0145, .001)], kc=.0008), hu, f'hu{i+1}', tris=420, voxel=.0012, density=2.0, cull=False, occl=False)
        N_ = 44; hp = [(-.0150-.0250*k/N_, y+.0080*math.sin(k*.86), HZ+.0080*math.cos(k*.86)) for k in range(N_+1)]
        F.part('soi', field([cap(hp[k], hp[k+1], .0017, .0017) for k in range(N_)]), lambda P, n: mix('#f0703c', '#ffd05c', ss(n[:, 1], -.4, .9)), f'soi{i+1}', tris=760, voxel=.0009, density=1.0, cull=False, occl=False)
        F.part('nut', field([ell((-.0495, y-.0190, HZ+.004), .0052, .0046, .0052)]), lambda P, n: mix('#d83c5c', '#ff9ab0', ss(n[:, 1], -.2, .9)), 'nut', tris=110, voxel=.0013, density=1.4, cull=False, occl=False)
A.run()
