import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch12')
KEM, KEM2, NAU, NAU2 = '#fde8bc', '#f3cf92', '#9a5230', '#74381f'
def hs(a, s): v = np.sin(a @ np.array([127.1, 311.7, 74.7])+s*17.3)*43758.5453; return v-np.floor(v)
def dom(P, f, seed=1):   # mảng da hươu Ma-xai: ô đa giác viền răng cưa như lá sồi -> (độ phủ, độ sâu trong mảng)
    Q = P*f; I = np.floor(Q); b1 = np.full(len(P), 9.); b2 = b1.copy(); D = np.zeros((len(P), 3)); H = np.zeros(len(P))
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            for k in (-1, 0, 1):
                C = I+[i, j, k]; J_ = C+.5+.36*(np.stack([hs(C, seed), hs(C, seed+1), hs(C, seed+2)], 1)*2-1); d = Q-J_; r = np.linalg.norm(d, axis=1); n = r < b1; b2 = np.where(n, b1, np.minimum(b2, r)); D[n] = d[n]; H = np.where(n, hs(C, seed+3), H); b1 = np.where(n, r, b1)
    th = np.arctan2(D[:, 1], D[:, 0]+.6*D[:, 2]); m = (b2-b1)-.135-.062*np.sin(th*5+H*6.28)-.055*np.sin(th*11+H*20); return ss(m, -.03, .05), m
def da(f=30, seed=1, foot=None):   # màu bộ lông: nền kem, mảng nâu
    def c(P, n):
        a, m = dom(P, f, seed); base = mix(KEM, KEM2, ss(nz3(P, 60), .1, 1)*.5); c = over(base, mix(NAU, NAU2, ss(m, .25, .7)*.75), a*(1-ss(-n[:, 1], .55, .9)*.85)); return shade(c, n, '#6a5068', .22)
    return c
def dau(F, o, k, jd, jh, jl, ja, jb, tex=1.0, T=1.0, mi=None):   # đầu hươu: o = khớp sọ, k = cỡ
    q = lambda x, y, z=0: (o[0]+x*k, o[1]+y*k, o[2]+z*k); fd = da(46/k, 5)
    def c(P, n):
        x, y, z = (P[:, 0]-o[0])/k, (P[:, 1]-o[1])/k, (P[:, 2]-o[2])/k; c = fd(P, n); lo = ss(x-.6*y, .018, .034); c = c*(1-lo[:, None])+mix(KEM, '#f0c896', ss(y, -.02, .01))*lo[:, None]; c = over(c, '#c88a5c', ss(y+.35*x, .016, .022)*.75); c = over(c, '#8a6258', ss(x, .048, .062)*.55); c = over(c, '#4a2c2c', soft(e2(x, y, .0565, -.0085, .0036, .0020, -30), .0008)*(np.abs(z) > .003)); return c
    F.part('dau', field([ell(q(.010, .006), .0215*k, .0190*k, .0165*k), cap(q(.016, .002), q(.054, -.0135), .0150*k, .0098*k), ell(q(.056, -.0125), .0100*k, .0088*k, .0098*k)], k=.012*k), c, jd, tris=int(1100*T), voxel=.0014*k, density=1.5*tex)
    F.part('ham', field([cap(q(.010, -.010), q(.050, -.0235), .0088*k, .0058*k), ell(q(.052, -.0230), .0080*k, .0052*k, .0074*k)], k=.006*k), lambda P, n: mix(mix(KEM, '#e8b898', ss((P[:, 0]-o[0])/k, .03, .06)), '#8a5a52', ss(n[:, 1], .5, .9)*.7), jh, tris=int(380*T), voxel=.0013*k, density=1.2*tex)
    F.part('luoi', field([cap(q(.036, -.0165), q(.057, -.0195), .0036*k, .0034*k), cap(q(.057, -.0195), q(.0615, -.0175), .0034*k, .0026*k)], k=.003*k), '#5c4a78', jl, tris=int(170*T), voxel=.0009*k, cull=False, occl=False)
    for s in (1, -1):
        F.part('sung', field([cap(q(.003, .018, s*.0065), q(-.002, .040, s*.0095), .0047*k, .0042*k), ell(q(-.002, .041, s*.0096), .0058*k, .0052*k, .0058*k)], k=.004*k), lambda P, n: mix(KEM2, '#5a3428', ss((P[:, 1]-o[1])/k, .030, .036)), jd, tris=int(200*T), voxel=.0011*k, density=1.2*tex, cull=False)
        F.part('tai', field([ell(q(-.012, .0135, s*.026), .0058*k, .0082*k, .0165*k, (s*-14, s*24, 0))], clip=lambda P, s=s: -((P[:, 0]-o[0])/k+.0135-(np.abs(P[:, 2]-o[2])/k-.012)*.10)*.8*k-.0022*k), lambda P, n: mix(mix(KEM2, '#b87850', ss(-n[:, 0], 0, .8)), '#f7c9b4', ss(n[:, 0], .3, .8)*.9), ja if s > 0 else jb, tris=int(200*T), voxel=.0011*k, density=1.1*tex, cull=False, occl=False)
        eye3(F, q(.0165, .0095, s*.0150), .0066*k, jd, '#5a3420', s, ring='#6e4632', look=(.3, .15), tris=int(240*T))
        F.part('mi', field([cap(q(.0105, .0162, s*.0186), q(.0225, .0155, s*.0190), .0013*k, .0011*k)]+[cap(q(.0125+.0033*j, .0163, s*.0188), q(.0118+.0042*j, .0192, s*.0232), .0008*k, .0004*k) for j in range(4)], k=.001*k), '#2c1c24', jd, tris=int(110*T), voxel=.0007*k, cull=False, occl=False)
        if mi: F.part('nham', field([ell(q(.0165, .0095, s*.0153), .0076*k, .0076*k, .0066*k)]), lambda P, n: mix('#d8a878', '#a06a48', ss((P[:, 1]-o[1])/k, .0125, .0150)), mi[0 if s > 0 else 1], tris=int(140*T), voxel=.0009*k, cull=False, occl=False)
# ───────── bạn hươu cỡ thật (cảnh 1, 2)
N_ = [(.056, .232), (.080, .275), (.100, .316), (.115, .352), (.126, .386)]
J = dict(root=(None, (0, 0, 0)), than=('root', (0, .19, 0)), co1=('than', (*N_[0], 0)), co2=('co1', (*N_[1], 0)), co3=('co2', (*N_[2], 0)), co4=('co3', (*N_[3], 0)), dau=('co4', (*N_[4], 0)), ham=('dau', (.136, .377, 0)), luoi=('dau', (.160, .3695, 0)), taiA=('dau', (.114, .3995, .012)), taiB=('dau', (.114, .3995, -.012)), duoi=('than', (-.088, .214, 0)), duoi2=('duoi', (-.103, .160, 0)))
for nm, x, y, kx, s in (('chanTA', .050, .188, .053, 1), ('chanTB', .050, .188, .053, -1), ('chanSA', -.064, .180, -.070, 1), ('chanSB', -.064, .180, -.070, -1)): J[nm] = ('than', (x, y, s*.024)); J[nm.replace('chan', 'goi')] = (nm, (kx, .098, s*.024))
@A('huou', J, tall=.46, reach=.21, azim=-30, q=74)
def f(F):
    fd = da(27, 1)
    F.part('than', field([ell((.026, .206, 0), .060, .046, .036, (0, 0, 14)), ell((-.040, .196, 0), .056, .038, .034, (0, 0, 16)), ell((.054, .222, 0), .034, .038, .030), ell((.040, .186, 0), .034, .034, .031), ell((-.062, .194, 0), .030, .033, .031)], k=.030), fd, 'than', tris=1500, voxel=.0022, density=1.0)
    w = chain(['than', 'co1', 'co2', 'co3', 'co4', 'dau'], 1, [.205, .238, .277, .316, .352, .386]); R_ = (.0330, .0245, .0200, .0172, .0155)
    F.part('co', field([cap((.044, .208, 0), (*N_[0], 0), .036, R_[0])]+[cap((*N_[i], 0), (*N_[i+1], 0), R_[i], R_[i+1]) for i in range(4)], k=.016), da(36, 3), None, tris=1500, voxel=.0019, density=1.1, weights=w)
    M_ = [(x-.90*r, y+.44*r) for (x, y), r in zip(N_, R_)]
    F.part('bom', field([cap((*M_[i], 0), (*M_[i+1], 0), .0052, .0050) for i in range(4)], k=.004, clip=lambda P: np.abs(P[:, 2])-.0026), lambda P, n: mix('#a8582c', '#6e3420', ss(nz3(P, 300), 0, 1)*.7), None, tris=260, voxel=.0014, weights=w, cull=False, occl=False)
    dau(F, (*N_[4], 0), 1.18, 'dau', 'ham', 'luoi', 'taiA', 'taiB')
    for nm, x, y, s in (('TA', .050, .188, 1), ('TB', .050, .188, -1), ('SA', -.064, .180, 1), ('SB', -.064, .180, -1)):
        fr = nm[0] == 'T'; z = s*.024; k = J['goi'+nm][1]; an = (k[0]+(.001 if fr else .006), .022, z); fl = da(52, 7+s)
        def cl(P, n, fl=fl): return over(mix(fl(P, n), KEM, ss(-P[:, 1], -.075, -.030)[:]*.55), '#4a3440', ss(-P[:, 1], -.0150, -.0125))
        F.part('dui', field([cap((x, y, z*.92), (k[0], k[1], z), .0225 if fr else .0265, .0098)]+([] if fr else [ell((-.060, .160, z), .024, .034, .015, (0, 0, -8))]), k=.012), cl, 'chan'+nm, tris=520, voxel=.0018, density=1.1)
        F.part('cang', field([ell(k, .0108, .0125, .0104), cap(k, an, .0085, .0064), ell(an, .0080, .0090, .0078), cap(an, (an[0]+.004, .013, z), .0074, .0098), box((an[0]+.007, .0068, z), .0130, .0070, .0112, .005)], k=.007, clip=lambda P, z=z: np.where(P[:, 1] < .016, .0010-np.abs(P[:, 2]-z)-np.minimum(P[:, 0]-an[0]-.006, 0)*-1, -1)), cl, 'goi'+nm, tris=560, voxel=.0017, density=1.0)
    F.part('duoi', field([cap((-.088, .214, 0), (-.103, .160, 0), .0058, .0038)], k=.004), KEM2, 'duoi', tris=120, voxel=.0013, cull=False)
    F.part('ngu', field([cap((-.103, .163, 0), (-.110, .130, 0), .0040, .0088), cap((-.110, .130, 0), (-.112, .108, 0), .0088, .0020)], k=.006), '#3a2430', 'duoi2', tris=160, voxel=.0014, cull=False)
    for x, y, fl in ((-.018, .2415, 1), (.006, .2475, 1)):   # hai chú chim bắt ve đậu trên lưng
        F.part('ve', field([ell((x, y+.0085, 0), .0098, .0072, .0062, (0, 0, 24)), ell((x+.0085, y+.0165, 0), .0056, .0054, .0052), cap((x-.006, y+.006, 0), (x-.018, y+.001, 0), .0034, .0020)], k=.005), lambda P, n, y=y: mix('#7a6a5a', '#ecca8c', ss(-P[:, 1]+y, -.009, -.004)), 'than', tris=300, voxel=.0011, density=1.3, cull=False, occl=False)
        F.part('mo', field([cap((x+.0125, y+.0165, 0), (x+.0185, y+.0150, 0), .0021, .0012)]), lambda P, n, x=x: mix('#ffcf3c', '#f0483c', ss(P[:, 0]-x, .014, .017)), 'than', tris=60, voxel=.0007, density=1.4, cull=False, occl=False)
        for s in (1, -1): F.part('m', field([ell((x+.0100, y+.0180, s*.0042), .0017, .0017, .0014)]), '#2a1a1e', 'than', tris=50, voxel=.0006, cull=False, occl=False)
# ───────── ngựa vằn
JZ = dict(root=(None, (0, 0, 0)), than=('root', (0, .13, 0)), co=('than', (.062, .160, 0)), dau=('co', (.108, .218, 0)), taiA=('dau', (.100, .234, .008)), taiB=('dau', (.100, .234, -.008)), duoi=('than', (-.088, .165, 0)), chanTA=('than', (.052, .120, .022)), chanTB=('than', (.052, .120, -.022)), chanSA=('than', (-.062, .120, .022)), chanSB=('than', (-.062, .120, -.022)))
@A('nguavan', JZ, tall=.27, reach=.17, tex=512, azim=-30)
def f(F):
    TR, DE = '#fffaf0', '#3a3444'
    def van(gx, gy, fr, mz=None):
        def c(P, n): v = np.sin((P[:, 0]*gx+P[:, 1]*gy+.006*nz3(P, 40))*fr); c = over(np.tile(hexrgb(TR), (len(P), 1)), DE, ss(v, -.05, .22)); return c if mz is None else over(c, DE, ss(P[:, 0], mz, mz+.008))
        return c
    F.part('than', field([ell((.020, .140, 0), .072, .041, .036), ell((-.048, .143, 0), .048, .042, .037), ell((.050, .146, 0), .036, .042, .032)], k=.03), van(1, .18, 330), 'than', tris=1000, voxel=.0024)
    F.part('co', field([cap((.052, .152, 0), (.106, .214, 0), .032, .019)], k=.01), van(.55, 1, 330), None, tris=600, voxel=.0022, weights=blend('than', 'co', 1, .150, .185))
    F.part('bom', field([cap((.036, .186, 0), (.090, .236, 0), .012, .010), cap((.090, .236, 0), (.108, .240, 0), .010, .006)], k=.006, clip=lambda P: np.abs(P[:, 2])-.0045), van(.55, 1, 330), None, tris=200, voxel=.0018, weights=blend('than', 'co', 1, .160, .185), cull=False)
    F.part('dau', field([ell((.114, .222, 0), .022, .020, .0165), cap((.120, .216, 0), (.156, .188, 0), .0155, .0112)], k=.014), van(.8, -.6, 420, .150), 'dau', tris=600, voxel=.0017, density=1.4)
    for s in (1, -1):
        eye3(F, (.126, .224, s*.0142), .0060, 'dau', '#4a3024', s, tris=170); F.part('tai', field([ell((.099, .247, s*.012), .0050, .0135, .0065, (s*20, 0, 12))]), lambda P, n: mix(TR, DE, ss(P[:, 1], .250, .254)), 'taiA' if s > 0 else 'taiB', tris=110, voxel=.0013, cull=False)
        for x, j in ((.052, 'T'), (-.062, 'S')): F.part('chan', field([cap((x, .118, s*.021), (x+(.002 if x > 0 else -.008), .066, s*.022), .0225, .0095), cap((x+(.002 if x > 0 else -.008), .066, s*.022), (x, .014, s*.022), .0092, .0072), box((x+.003, .0065, s*.022), .0110, .0065, .0092, .004)], k=.010), lambda P, n: over(van(0, 1, 480)(P, n), DE, ss(-P[:, 1], -.016, -.013)), f'chan{j}{"A" if s > 0 else "B"}', tris=430, voxel=.0019)
    F.part('duoi', field([cap((-.088, .165, 0), (-.104, .115, 0), .0052, .0040), cap((-.104, .115, 0), (-.108, .082, 0), .0078, .0022)], k=.005), van(0, 1, 420), 'duoi', tris=150, voxel=.0016, cull=False)
# ───────── mô hình khổng lồ: đầu và cổ có cửa sổ nhìn vào trong, đúng bảy đốt (17·33·35·34·34·31·24 cm)
B_, T_ = np.array([-.030, .100, 0]), np.array([.040, .392, 0]); L = float(np.linalg.norm(T_-B_)); D = (T_-B_)/L; U = np.array([D[1], -D[0], 0])   # D dọc cổ, U ra phía họng
CM = np.array([24, 31, 34, 34, 35, 33, 17.]); LK = CM/CM.sum()*L; S0 = np.concatenate([[0], np.cumsum(LK)])   # đốt 7 (chân cổ) -> đốt 1 (đỡ sọ)
TEN = [7, 6, 5, 4, 3, 2, 1]; at = lambda s: tuple(B_+D*s); rad = lambda s: .056-.022*ss(s, -.01, L*.95)
def xuong(o, i, g=0.0):   # một đốt cổ, gốc o ở đầu dưới; g > 0: lớp vàng bọc ngoài
    l, f = LK[i], 1.28-.30*i/6; o = np.array(o, float); p = lambda t, u, z=0: tuple(o+D*(t*l)+U*(u*f)+np.array([0, 0, z*f])); e = .10 if l > .03 else .17; c = lambda a, b, r0, r1=None: cap(a, b, r0*f+g, (r0 if r1 is None else r1)*f+g)
    if i == 6: return field([c(p(.32, .002, -.010), p(.32, .002, .010), .0072), c(p(.62, .001, -.012), p(.62, .001, .012), .0060), c(p(.45, 0, -.021), p(.45, 0, .021), .0050, .0050), c(p(.5, -.010), p(.5, .010), .0060)], k=.006)   # đốt đội: ngắn, rộng, có hai cánh
    cy = lambda a, b, r0, r1: cyl(a, b, r0*f+g, r1*f+g); m = .0016/l
    a = [cy(p(m, .003), p(.5, .003), .0132, .0074), cy(p(.5, .003), p(1-m, .003), .0074, .0122), c(p(.30, -.0105), p(.70, -.0100), .0042, .0040), c(p(.5, -.004), p(.5, -.009), .0040, .0040)]
    a += [c(p(.26, -.0095), p(.20, -.0095, s*.0120), .0040, .0036) for s in (1, -1)] + [c(p(.74, -.0095), p(.82, -.0100, s*.0115), .0040, .0036) for s in (1, -1)] + [c(p(.34, .003), p(.27, .005, s*.0165), .0042, .0032) for s in (1, -1)]
    if i == 0: a.append(c(p(.5, -.010), p(.42, -.0220), .0046, .0036))
    return field(a, k=.0045)
def mauxuong(P, n): return mix(mix('#fff6dc', '#f0d8a4', ss(nz3(P, 90), 0, 1)*.6), '#c8986c', ss(-n[:, 2], -.1, .9)*.5)
JB = dict(root=(None, (0, 0, 0)), than=('root', (-.030, .06, 0)))
for i, k in enumerate(TEN):
    JB[f'co{k}'] = ('than' if i == 0 else f'co{k+1}', at(S0[i])); JB[f'dot{k}'] = (f'co{k}', at(S0[i])); JB[f'vang{k}'] = (f'co{k}', at(S0[i]))
O = tuple(T_+np.array([.004, .014, 0])); KH = 1.72; hq = lambda x, y, z=0: (O[0]+x*KH, O[1]+y*KH, z*KH)
JB.update(dau=('co1', at(L)), ham=('dau', hq(.010, -.007)), luoi=('dau', hq(.036, -.0165)), taiA=('dau', hq(-.010, .0135, .012)), taiB=('dau', hq(-.010, .0135, -.012)), miA=('dau', hq(.0165, .0095, .0150)), miB=('dau', hq(.0165, .0095, -.0150)))
def seo(P):   # trọng số theo dọc cổ, chia đều giữa hai khớp để cổ co giãn mượt
    s = (P-B_) @ D; X = S0; nm = [f'co{k}' for k in TEN]+['dau']; W = {q: np.zeros(len(P)) for q in nm+['than']}; i = np.clip(np.searchsorted(X, s)-1, 0, 6); t = np.clip((s-X[i])/(X[i+1]-X[i]), 0, 1)
    for a in range(8): W[nm[a]] = np.where(i == a, 1-t, 0)+np.where(i+1 == a, t, 0)
    lo = ss(-s, .0, .03); W = {q: w*(1-lo) for q, w in W.items()}; W['than'] = lo; return W
@A('cocao', JB, tall=.52, reach=.26, azim=-14, elev=6, q=76)
def f(F):
    f1 = da(21, 11); sb = L-.022; nguc = [ell((-.052, .062, 0), .074, .060, .058), ell((-.020, .070, 0), .052, .056, .050)]
    def tr(P): s = (P-B_) @ D; u = (P-B_) @ U; return s, u, np.hypot(u, P[:, 2])
    def vo(P):
        s, u, r = tr(P); R = rad(s); d = np.maximum((r-R)*.95, np.maximum(-s-.030, s-L-.004)); hoc = np.maximum(r-(R-.0065), np.maximum(-s+.001, s-(L-.004))); sm = np.clip(s, .020, sb-.014); w = R*.76-.014; cua = np.maximum(np.hypot(np.maximum(np.abs(u)-w, 0), s-sm)-.014-0*s, .002-P[:, 2]); return np.maximum(np.maximum(d, -hoc), -cua)
    def cvo(P, n):
        s, u, r = tr(P); R = rad(s); c = f1(P, n); tro = ss(-(r-R), .0010, .0022); c = over(c, '#f4b49c', tro); return over(c, mix('#2f7894', '#174c68', ss(np.abs(u)/R, .1, .8)), ss(-(r-R), .0052, .0062)*1.0)
    F.part('co', vo, cvo, None, tris=2700, voxel=.0024, weights=seo, box=((-.11, .05, -.066), (.10, .42, .066)), density=1.0, cull=False, occl=False)
    F.part('nguc', field(nguc, k=.03, clip=lambda P: np.maximum(.016-P[:, 1], np.minimum(((P-B_) @ D)+.006, .9))), da(18, 12), 'than', tris=900, voxel=.0030, density=.8, cull=False, occl=False)
    ms = np.linspace(.0, L, 9); F.part('bom', field([cap(tuple(B_+D*a-U*(rad(a)+.002)), tuple(B_+D*b-U*(rad(b)+.002)), .0085, .0085) for a, b in zip(ms[:-1], ms[1:])], k=.004, clip=lambda P: np.abs(P[:, 2])-.0046), lambda P, n: mix('#b0602e', '#6e3420', ss(nz3(P, 210), 0, 1)*.7), None, tris=420, voxel=.0020, weights=seo, cull=False, occl=False)
    dau(F, O, KH, 'dau', 'ham', 'luoi', 'taiA', 'taiB', T=1.15, mi=('miA', 'miB'))
    for i, k in enumerate(TEN):
        F.part('x', xuong(at(S0[i]), i), mauxuong, f'dot{k}', tris=430 if i < 6 else 300, voxel=.0014, density=1.1, cull=False, occl=False)
        F.part('v', xuong(at(S0[i]), i, .0012), lambda P, n: mix('#ffbe2c', '#fff0a4', ss(n[:, 1]+n[:, 2], -.3, 1.3)), f'vang{k}', tris=230, voxel=.0016, density=.45, cull=False, occl=False)
        if i: F.part('dem', field([ell(at(S0[i]), .0095*(1.28-.05*i), .0030, .0095, (0, 0, -13.5))]), '#7fd0ec', f'co{k}', tris=90, voxel=.0012, density=.6, cull=False, occl=False)
for i in range(4):   # bốn đốt rời để bé xếp
    def mk(i=i):
        @A(f'dot{TEN[i]}', dict(root=(None, (0, 0, 0))), tall=.06, reach=.04, tex=256)
        def f(F): F.part('x', xuong((0, 0, 0), i), mauxuong, 'root', tris=520, voxel=.0013, cull=False)
    mk()
# ───────── cột cổ người: hình gỗ sơn nhìn nghiêng, quay mặt về phía hươu (-x), bảy đốt nhỏ
HB, HT = np.array([.012, .070, 0]), np.array([-.002, .180, 0]); HL = float(np.linalg.norm(HT-HB)); HD = (HT-HB)/HL; HU = np.array([HD[1], -HD[0], 0])
JN = dict(root=(None, (0, 0, 0)), dau=('root', tuple(HT)))
for k in range(1, 8): JN[f'dot{k}'] = ('root', tuple(HB+HD*HL*(7.5-k)/7)); JN[f'vang{k}'] = ('root', tuple(HB+HD*HL*(7.5-k)/7))
@A('nguoi', JN, tall=.34, reach=.13, tex=1024, azim=0, elev=6, q=80)
def f(F):
    def tam(g=0.0):
        a = [ell((-.004, .240, 0), .066, .070, .9), ell((-.066, .226, 0), .013, .011, .9), ell((-.040, .196, 0), .032, .026, .9), cap(tuple(HT), (.012, .06, 0), .037, .043), ell((.010, .018, 0), .092, .050, .9)]
        g2 = field(a, k=.020); return lambda P: np.maximum(np.maximum(g2(P*np.array([1, 1, 0]))+g, np.abs(P[:, 2]+.006)-.0085), -P[:, 1])
    def cam(P, n):
        x, y = P[:, 0], P[:, 1]; c = np.tile(hexrgb('#ffd9b0'), (len(P), 1)); c = over(c, '#f5b98c', ss(-(np.abs(y-.21)), -.01, 0)*0); ao = ss(-y, -.062, -.056); c = over(c, '#3f9aa6', ao); c = over(c, '#fff4de', soft(np.abs(y-.060)-.004, .001))
        toc = np.minimum(e2(x, y, .014, .262, .064, .056), e2(x, y, .034, .236, .036, .050)); c = over(c, '#4a3444', soft(toc, .0015)*(1-soft(e2(x, y, -.030, .232, .034, .034), .002)))
        c = over(c, '#3a2430', soft(e2(x, y, -.040, .234, .0062, .0088), .001)); c = over(c, '#ffffff', soft(np.hypot(x+.0425, y-.2375)-.0022, .0006)); c = over(c, '#f59a8c', soft(e2(x, y, -.030, .213, .010, .007), .004)*.8); c = over(c, '#b8503c', soft(np.minimum(seg2(x, y, [(-.060, .203), (-.052, .198), (-.042, .201)], .0016), 9), .0006)); c = over(c, '#f0a888', soft(e2(x, y, .014, .226, .0095, .013), .001)); c = over(c, '#d8886c', soft(e2(x, y, .014, .226, .005, .008), .001))
        s, u = (P-HB) @ HD, (P-HB) @ HU; w = np.maximum(np.abs(u+.004)-.023, np.abs(s-HL/2)-HL/2-.004); return over(over(c, '#fff4de', soft(w-.004, .001)*(n[:, 2] > .3)), '#2b6f8c', soft(w, .001)*(n[:, 2] > .3))
    from PIL import Image, ImageDraw, ImageFont; import glob
    im = Image.new('L', (900, 200), 0); fo = ImageFont.truetype('/home/user/book/tools/blender/fonts/Baloo2-Bold.ttf', 165); ImageDraw.Draw(im).text((450, 100), 'to gấp 7', fill=255, font=fo, anchor='mm'); M_ = np.asarray(im)/255.
    def cam2(P, n):
        i = np.round((P[:, 0]+.070)/.150*899).astype(int); j = np.round((.0400-P[:, 1])/.0333*199).astype(int); ok = (i >= 0) & (i < 900) & (j >= 0) & (j < 200) & (n[:, 2] > .3); return over(cam(P, n), '#fff4de', M_[np.clip(j, 0, 199), np.clip(i, 0, 899)]*ok)
    F.part('tam', tam(), cam2, 'root', tris=900, voxel=.0022, box=((-.105, -.004, -.018), (.115, .32, .006)), density=1.3, cull=False, occl=False)
    F.part('toc', field([ell((.052, .300, -.004), .026, .026, .014)]), lambda P, n: mix('#4a3444', '#6e5468', ss(n[:, 1], .2, 1)), 'root', tris=200, voxel=.0022, cull=False)
    for k in range(1, 8):
        o = HB+HD*HL*(7.5-k)/7; h = HL/7; p = lambda t, u, z=0: tuple(o+HD*t*h+HU*u+np.array([0, 0, z+.004])); q = 1+.05*(k-4)
        def xg(g, o=o, h=h, p=p, q=q): return field([cap(p(0, -.010*q), p(0, .001*q), .0052+g), cap(p(0, .003*q), p(-.18, .015*q), .0036+g, .0030+g)] if k > 1 else [cap(p(0, -.011), p(0, .011), .0050+g)], k=.003)
        F.part('x', xg(0), mauxuong, f'dot{k}', tris=170, voxel=.0012, density=1.0, cull=False, occl=False); F.part('v', xg(.0011), lambda P, n: mix('#ffbe2c', '#fff0a4', ss(n[:, 1]+n[:, 2], -.3, 1.3)), f'vang{k}', tris=130, voxel=.0013, density=.5, cull=False, occl=False)
if __name__ == '__main__': A.run(); print('LK', LK.round(4).tolist(), 'D', D.round(4).tolist(), [tuple(np.round(at(s), 4)) for s in S0])
