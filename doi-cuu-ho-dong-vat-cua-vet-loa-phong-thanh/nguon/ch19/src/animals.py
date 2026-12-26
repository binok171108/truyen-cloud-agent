import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts(os.environ.get('RA', '/home/user/book/ch19'))   # RA=/tmp/… MO=1: ảnh chụp mắt mở cho Bảng Tin
# Kangaroo đỏ, đứng thẳng nhìn về +x. Mẹ xám xanh có túi và bé con; bố đỏ cam. Các điểm khớp dùng lại trong chapter-script.js (KG)
HIP, KNEE, ANK, BALL = (-.030, .150), (.045, .108), (-.048, .028), (.050, .011)
SH, EL, WR = (.046, .236), (.040, .194), (.074, .180)
D = [(-.066, .124), (-.108, .086), (-.150, .050), (-.195, .027), (-.242, .017), (-.290, .014), (-.332, .012)]
def JO(mum):
    J = dict(root=(None, (0, 0, 0)), hong=('root', (*HIP, 0)), than=('hong', (-.016, .176, 0)), nguc=('than', (.016, .214, 0)), co=('nguc', (.044, .258, 0)), dau=('co', (.066, .298, 0)), mi=('dau', (.092, .324, 0)), taiA=('dau', (.058, .346, .015)), taiB=('dau', (.058, .346, -.015)))
    for i, p in enumerate(D[:-1]): J[f'd{i+1}'] = ('hong' if i == 0 else f'd{i}', (*p, 0))
    for s, q in ((1, 'A'), (-1, 'B')):
        J['h'+q] = ('hong', (*HIP, s*.034)); J['g'+q] = ('h'+q, (*KNEE, s*.040)); J['c'+q] = ('g'+q, (*ANK, s*.034)); J['n'+q] = ('c'+q, (*BALL, s*.034))
        J['v'+q] = ('nguc', (*SH, s*.030)); J['k'+q] = ('v'+q, (*EL, s*.038)); J['t'+q] = ('k'+q, (*WR, s*.034))
    if mum: J['con'] = ('than', (.044, .188, 0))
    return J
HS = 1.27; HC = np.array([.066, .300, 0])
def hp(x, y, z=0): return tuple(HC+(np.array([x, y, z])-HC)*HS)   # đầu to hơn thật một chút cho dễ thương
def he(c, a, b, d, rot=(0, 0, 0)): return ell(hp(*c), a*HS, b*HS, d*HS, rot)
def leg(s):
    z = s*.034; zk = s*.040
    return [ell((.004, .128, s*.037), .058, .040, .025, (0, 0, -30)), cap((*HIP, s*.030), (*KNEE, zk), .036, .0235), ell((.043, .108, zk), .0235, .0215, .0185), cap((*KNEE, zk), ((KNEE[0]*.45+ANK[0]*.55), (KNEE[1]*.45+ANK[1]*.55), s*.037), .0205, .0125), cap((KNEE[0]*.45+ANK[0]*.55, KNEE[1]*.45+ANK[1]*.55, s*.037), (*ANK, z), .0125, .0090),
            ell((-.053, .024, z), .0115, .0135, .0095), cap((-.048, .019, z), (*BALL, z), .0112, .0122), cap((*BALL, z), (.082, .0100, z), .0112, .0088), cap((.044, .010, z+s*.0095), (.066, .0085, z+s*.0125), .0072, .0058), cap((.036, .011, z-s*.0085), (.050, .0085, z-s*.0105), .0058, .0044)]
def arm(s): return [cap((*SH, s*.026), (*EL, s*.038), .0165, .0112), cap((*EL, s*.038), (*WR, s*.034), .0112, .0078), ell((.080, .1765, s*.034), .0098, .0068, .0076, (0, 0, -20))]+[cap((.084, .1755, s*.034+q*.0042), (.0945, .1690, s*.034+q*.0066), .0034, .0024) for q in (-1, 0, 1)]
fL = {s: field(leg(s), k=.011) for s in (1, -1)}; fA = {s: field(arm(s), k=.006) for s in (1, -1)}
def torso(mum):
    T = [ell((-.028, .146, 0), .049, .056, .045, (0, 0, 20)), ell((.000, .180, 0), .046, .050, .041, (0, 0, 40)), ell((.032, .228, 0), .034, .042, .033, (0, 0, 40)), cap((.036, .246, 0), hp(.066, .296), .0275, .0215), cap((-.045, .135, 0), D[0]+(0,), .040, .034)]
    if mum: T += [ell((.032, .160, 0), .037, .036, .034, (0, 0, 35))]
    return field(T, k=.020, carve=[ell((.066, .200, 0), .030, .0075, .019, (0, 0, -28))] if mum else (), kc=.005)
def sm(a, b, k): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b*(1-h)+a*h-k*h*(1-h)
AX = np.array([.064, .090])/np.hypot(.064, .090)
def make(F, mum, C):
    fT = torso(mum); full = lambda P: sm(sm(fT(P), np.minimum(fL[1](P), fL[-1](P)), .014), np.minimum(fA[1](P), fA[-1](P)), .008)
    def wbody(P):
        s = (P[:, 0]-HIP[0])*AX[0]+(P[:, 1]-HIP[1])*AX[1]; a = ss(s, .004, .050); b = ss(s, .050, .090); c = ss(s, .112, .140); T = fT(P); z = P[:, 2]
        W = dict(hong=1-a, than=a*(1-b), nguc=b*(1-c), co=c); tl = ss(-P[:, 0], .050, .078)*(P[:, 1] < .165)*(np.abs(z) < .05)
        for k in list(W): W[k] = W[k]*(1-tl)
        W['d1'] = tl
        for s_, q in ((1, 'A'), (-1, 'B')):
            side = z*s_ > 0; m = ss(T-fL[s_](P), -.010, .016)*side; low = (P[:, 1] < .085) & side & (P[:, 0] > -.075) & (T > .004); m = np.maximum(m, low.astype(float))*(P[:, 1] < .19)
            for k in list(W): W[k] = W[k]*(1-m)
            # dọc theo đùi, ống chân, bàn chân
            tk = ss((P[:, 0]-KNEE[0])*-.76+(P[:, 1]-KNEE[1])*-.65+.35*(KNEE[1]-P[:, 1]), .000, .024)*(P[:, 1] < KNEE[1]+.004); foot = ss(-(P[:, 1]-(.036-.10*(P[:, 0]-ANK[0]))), -.007, .007)*(P[:, 1] < .05); toe = ss(P[:, 0], BALL[0]-.010, BALL[0]+.010)*foot
            W['h'+q] = m*(1-tk)*(1-foot); W['g'+q] = m*tk*(1-foot); W['c'+q] = m*foot*(1-toe); W['n'+q] = m*toe
            m = ss(T-fA[s_](P), -.006, .010)*side*(P[:, 1] > .155)*(P[:, 1] < .262)*(fA[s_](P) < fL[s_](P)); m = m*ss(np.abs(z), .018, .026)
            for k in list(W): W[k] = W[k]*(1-m)
            e = ss((P[:, 0]-EL[0])*.8-(P[:, 1]-EL[1])*.5, -.002, .014)*(P[:, 1] < .212); h = ss(P[:, 0], .068, .078)*e; W['v'+q] = m*(1-e); W['k'+q] = m*e*(1-h); W['t'+q] = m*h
        return W
    def coat(P, n):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; T = fT(P); lg = np.minimum(fL[1](P), fL[-1](P)); ar = np.minimum(fA[1](P), fA[-1](P)); tor = ss(np.minimum(lg, ar)-T, -.004, .006)
        c = mix(C['a'], C['b'], ss(-n[:, 0]*.6+n[:, 1]*.5+.25*nz3(P, 55, 3), .1, 1.1)*.8); c = mix(c, C['hi'], ss(nz3(P*np.array([1, .35, 1]), 330, 7), .10, 1.1)*.20)
        u = (x+.030)*.55-(y-.150)*.38; bel = ss(n[:, 0]*.95-n[:, 1]*.25, .28, .78)*tor*ss(x, -.02, .012); hong_ = ss(n[:, 0]*.9-n[:, 1]*.45, .15, .75)*ss(y, .232, .262); inn = ss(-n[:, 2]*np.sign(z), .15, .8)*(y < .20)*(1-tor)
        c = mix(c, C['be'], np.clip(np.maximum(np.maximum(bel, inn*.8), hong_), 0, 1)); d = np.maximum(ss(-y, -.050, -.018)*(1-tor), ss(x, .070, .088)*(ar < .002)*(y > .15)); c = mix(c, C['tay'], d*.80)
        cl = np.maximum(ss(x, .0775, .0795)*(y < .02), np.maximum(ss(x, .0625, .0640)*(np.abs(z) > .0435)*(y < .014), ss(-y, -.1722, -.1708)*(x > .088)*(y > .15))); c = over(c, '#2e2830', cl)
        c = over(c, C['b2'], ss(-np.abs(np.abs(np.abs(z)-.034)-.0065), -.0014, -.0004)*(y < .017)*(y > .006)*(x > .046)*(x < .074)*.8)
        if mum: r = np.hypot((x-.062)/1.0, (y-.196)/.35); mouth = field([ell((.066, .200, 0), .031, .0085, .020, (0, 0, -28))])(P); c = mix(c, '#fffaf0', ss(-mouth, -.0065, -.002)*tor); c = over(c, '#d88a94', ss(-mouth, -.0016, .0002)*tor); c = over(c, '#9a4a5c', ss(-mouth, .0022, .0050)*tor)
        return c
    F.part('than', full, coat, 'hong', tris=4700 if mum else 2600, voxel=.0024 if mum else .0030, tint=C['tint'], weights=wbody, box=((-.095, -.004, -.068), (.112, .305, .068)))
    fD = field([he((.080, .317, 0), .0300, .0275, .0245), he((.098, .307, 0), .0245, .0195, .0180), cap(hp(.100, .306), hp(.127, .300), .0165*HS, .0118*HS), he((.129, .3015, 0), .0098, .0100, .0098), he((.110, .293, 0), .021, .0085, .0110, (0, 0, -8)), cap(hp(.058, .290), hp(.076, .312), .0215*HS, .024*HS)], k=.010)
    def dau(P, n):
        q = HC+(P-HC)/HS; x, y, z = q[:, 0], q[:, 1], np.abs(q[:, 2]); c = mix(C['a'], C['b'], ss(n[:, 1]+(y-.32)*8, .2, 1.4)*.7); c = mix(c, C['hi'], ss(nz3(P, 320, 7), .15, 1)*.3)
        c = mix(c, C['be'], ss(-(y-.2965)-(x-.08)*.05, -.004, .005)*ss(x, .070, .094)); band = seg2(x, y, [(.128, .2985), (.112, .3045), (.090, .3090), (.070, .3190), (.060, .3330)], .0046, .0034); c = over(c, '#fffaf4', soft(band, .0014)*(z > .006)*.95)
        c = mix(c, C['mom'], ss(x, .108, .120)*ss(y, .3035, .3075)*.55); dk = seg2(x, y, [(.1255, .3035), (.118, .3080), (.110, .3110)], .0030, .0018); c = over(c, '#3a3440', soft(dk, .0010)*(z > .005)); dk2 = e2(x, y, .1235, .2962, .0052, .0026, 0); c = over(c, '#4a404c', soft(dk2, .0008)*(z > .004)*.85)
        c = mix(c, C['mi'], soft(e2(x, y, .0930, .3215, .0135, .0118), .004)*.35*(z > .010)); mouth = seg2(x, y, [(.1385, .2955), (.130, .2925), (.117, .2935), (.110, .2965)], .0009); c = over(c, '#6a3c44', soft(mouth, .0006)); return c
    F.part('dau', fD, dau, 'dau', tris=1300 if mum else 800, voxel=.0020, tint=C['tint'], density=1.7)
    F.part('mui', field([he((.1365, .3060, 0), .0062, .0052, .0080), he((.1360, .3015, 0), .0040, .0040, .0040)], k=.003), lambda P, n: mix('#2c2430', '#8a7a8c', ss(n[:, 1]+n[:, 0]*.4, .6, 1.25)*.65), 'dau', tris=170, voxel=.0013, cull=False)
    for s, q in ((1, 'A'), (-1, 'B')):
        c = np.array(hp(.0935, .3235, s*.0208)); r = .0132; ax = np.array([.52, .08, s*.85]); ax /= np.linalg.norm(ax); up = np.array([0, 1., 0])-ax*ax[1]; up /= np.linalg.norm(up); rt = np.cross(up, ax)
        def mat(P, n, c=c, ax=ax, up=up, rt=rt):
            u = (P-c)/r; x, y = u@rt, u@up; d = np.hypot(x, y)+9*(u@ax < 0); k = np.tile(hexrgb('#1e1420'), (len(P), 1)); k = over(k, '#7a4424', ss(-d, -.92, -.80)); k = over(k, '#c8803c', ss(-d, -.88, -.72)*ss(-y, .05, .7)*.9); k = over(k, '#120c14', ss(-d, -.64, -.55)); k = over(k, '#ffffff', ss(-np.hypot(x-.26, y-.36), -.27, -.20)); return over(k, '#ffffff', ss(-np.hypot(x+.30, y+.30), -.13, -.08)*.9)
        F.part('vien', field([ell(tuple(c-ax*r*.30), r*1.15, r*1.12, r*1.15)]), '#3a2c38', 'dau', tris=170, voxel=.0016, cull=False, occl=False)
        F.part('mat', field([ell(tuple(c), r, r*.97, r)]), mat, 'dau', tris=300, voxel=.0015, density=2.2, cull=False, occl=False)
        if not os.environ.get('MO'): F.part('mimat', field([ell(tuple(c), r*1.10, r*1.08, r*1.10)]), lambda P, n, c=c: over(np.tile(hexrgb(C['mi']), (len(P), 1)), '#2c2028', ss(-np.abs(P[:, 1]-c[1]+.0040), -.0012, -.0005)), 'mi', tris=150, voxel=.0016, cull=False, occl=False)
        ec = np.array(hp(.0535, .3720, s*.0245)); rot = (s*22, 0, 14)
        def tai(P, n, s=s, ec=ec):
            fr = ss(n[:, 0]*.8+n[:, 2]*s*.35, .05, .5); y = (P[:, 1]-ec[1])/(.036*HS); b = mix(C['a'], C['b2'], ss(y, .35, .95)); return mix(b, mix('#fff0ea', '#eaa6a4', ss(-np.hypot(y*.9, (P[:, 2]-ec[2]-s*y*.013)/.014), -1.0, -.45)), fr*ss(-np.abs(y), -.97, -.86))
        F.part('tai', field([ell(tuple(ec), .0098*HS, .0350*HS, .0145*HS, rot)], carve=[ell(tuple(ec+np.array([.0095, -.001, s*.002])), .0088*HS, .0275*HS, .0098*HS, rot)], kc=.003), tai, 'tai'+q, tris=300 if mum else 200, voxel=.0017, cull=False)
    TL = curve([(-.030, .148, 0)]+[(a, b, 0) for a, b in D], 5); n_ = len(TL); rr = np.interp(np.linspace(0, 1, n_), [0, .14, .32, .55, .80, 1], [.036, .0335, .0265, .0185, .0130, .0070])
    TL = [(p[0], max(p[1], rr[i]), 0) for i, p in enumerate(TL)]
    def duoi(P, n): c = mix(C['a'], C['b'], ss(n[:, 1], .0, 1)*.7); c = mix(c, C['hi'], ss(nz3(P*np.array([.4, 1, 1]), 280, 7), .15, 1)*.3); c = mix(c, C['be'], ss(-n[:, 1], .25, .85)*.8*ss(P[:, 0], -.26, -.20)); return mix(c, C['b2'], ss(-P[:, 0], .262, .30)*.8)
    F.part('duoi', field([cap(TL[i], TL[i+1], rr[i], rr[i+1]) for i in range(n_-1)], k=.004), duoi, 'd1', tris=1000 if mum else 600, voxel=.0024, weights=chain(['hong', 'd1', 'd2', 'd3', 'd4', 'd5', 'd6'], 0, [-.040]+[p[0] for p in D[:-1]]), tint=C['tint'], density=1.1, cull=False)
    if mum:   # bé con thò đầu khỏi miệng túi
        o = np.array([.060, .206, 0]); K_ = lambda x, y, z=0: tuple(o+np.array([x, y, z])); G, G1 = '#c0a08c', '#a07c6c'
        def bc(P, n):
            q = P-o; z = np.abs(q[:, 2]); c = mix(G, G1, ss(n[:, 1], .2, 1)*.7); c = mix(c, '#e0c4b0', ss(nz3(P, 340, 5), .1, 1)*.3); c = mix(c, '#fff2e6', ss(-(q[:, 1]-.0075), -.002, .003)*(q[:, 0] > .004)); return over(c, '#3a2c34', soft(e2(q[:, 0], q[:, 1], .0295, .0125, .0030, .0030), .0008))
        F.part('con', field([ell(K_(.004, .014), .0145, .0140, .0135), cap(K_(.010, .011), K_(.024, .009), .0095, .0062), cap(K_(-.006, -.010), K_(.0, .008), .0125, .0115)], k=.005), bc, 'con', tris=420, voxel=.0014, density=1.4, cull=False)
        for s in (1, -1):
            F.part('cmat', field([ell(K_(.0125, .0175, s*.0112), .0040, .0044, .0036)]), lambda P, n: over(np.tile(hexrgb('#1c141c'), (len(P), 1)), '#ffffff', ss(-np.hypot(P[:, 0]-o[0]-.0138, P[:, 1]-o[1]-.0192), -.0014, -.0008)), 'con', tris=90, voxel=.0009, density=2.4, cull=False, occl=False)
            F.part('ctai', field([ell(K_(-.004, .036, s*.0115), .0040, .0145, .0068, (s*20, 0, 12))]), lambda P, n: mix(G1, '#f4b8ae', ss(n[:, 0], .1, .6)), 'con', tris=110, voxel=.0014, cull=False)
            F.part('ctay', field([cap(K_(.006, -.006, s*.012), K_(.018, -.003, s*.0105), .0042, .0036)]), G1, 'con', tris=70, voxel=.0012, cull=False)
ME = dict(a='#adb8d0', b='#7f8cac', b2='#565f7a', hi='#ccd2de', be='#fff6ea', tay='#5e6480', mom='#5a6078', mi='#8c97b4', tint=(.62, .60, .72))
BO = dict(a='#e08a58', b='#c0623c', b2='#8a4634', hi='#f4b080', be='#fff0dc', tay='#7a4a44', mom='#8a5648', mi='#b0603e', tint=(.72, .52, .48))
@A('kang', JO(True), tall=.43, reach=.36, tex=1024, azim=-24, elev=8)
def f(F): make(F, True, ME)
@A('kangbo', JO(False), tall=.43, reach=.36, tex=512, azim=-24, elev=8)
def f(F): make(F, False, BO)
CT_ = np.array([.074, .163, .026]); AXW = np.array([.72, .06, .69]); AXW /= np.linalg.norm(AXW); UPW = np.array([0, 1., 0])-AXW*AXW[1]; UPW /= np.linalg.norm(UPW); RTW = np.cross(UPW, AXW)
def wp(a, b, c=0): return tuple(CT_+RTW*a+UPW*b+AXW*c)   # tọa độ trên mặt cửa sổ: phải, lên, ra ngoài
@A('cuatui', dict(root=(None, (0, 0, 0)), be=('root', wp(.004, -.004, .006)), chan=('be', wp(-.016, -.014, .006))), tall=.26, reach=.14, tex=1024, azim=46, elev=4)
def f(F):
    fr = lambda P: ((P-CT_)@RTW, (P-CT_)@UPW, (P-CT_)@AXW); RX, RY = .047, .040
    def dia(P): a, b, c = fr(P); return np.maximum(e2(a, b, 0, 0, RX, RY), np.abs(c+.002)-.0045)
    def long(P, n):
        a, b, c = fr(P); r = np.hypot(a/RX, b/RY); k = mix('#ffd0c4', '#e8848c', ss(r, .15, .95)); k = mix(k, '#fff0e6', ss(-np.hypot(a+.010, b-.012), -.030, -.004)*.55); f = ss(-np.abs(np.sin((b+.35*a*a/RX+.0012*np.sin(a*120))*230)), -.22, -.05)*ss(r, .35, .7); k = mix(k, '#d06c7c', f*.45); k = over(k, '#f0a0a0', soft(e2(a, b, .029, .010, .0105, .0095), .003)); return k
    F.part('long', dict(sdf=dia) if 0 else dia, long, 'root', tris=500, voxel=.0022, density=1.6, cull=False, occl=False, box=((-.01, .10, -.04), (.14, .22, .09)))
    def vien(P): a, b, c = fr(P); th = np.arctan2(b/RY, a/RX); d = np.hypot(np.hypot(a-RX*np.cos(th), b-RY*np.sin(th)), (c-.001)*1.0); return d-.0056
    F.part('vien', vien, lambda P, n: mix('#e8a83c', '#fff0b8', ss(n@UPW, -.3, .9)), 'root', tris=900, voxel=.0018, density=.8, cull=False, occl=False, box=((-.01, .10, -.04), (.14, .23, .09)))
    F.part('vu', field([cap(wp(.036, .012, .000), wp(.0235, .0065, .0075), .0062, .0030)], k=.002), lambda P, n: mix('#e88890', '#ffc0b8', ss(n[:, 1], -.3, .9)), 'root', tris=160, voxel=.0010, cull=False, occl=False)
    hg = lambda P, n: mix(mix('#f0928c', '#ffc8bc', ss(n[:, 1]*.6+n@AXW*.5, -.3, 1)), '#fff0e8', ss(nz3(P, 260, 3), .3, 1)*.2)
    def be(P, n): a, b, c = fr(P); k = hg(P, n); k = over(k, '#8a5464', soft(seg2(a, b, [(.0050, .0075), (.0080, .0062), (.0108, .0072)], .0008), .0005)); return over(k, '#c86a74', soft(seg2(a, b, [(.0170, .0010), (.0200, .0022)], .0007), .0005)*.9)
    F.part('be', field([ell(wp(.0070, .0055, .0085), .0118, .0112, .0095), cap(wp(.0120, .0050, .0088), wp(.0205, .0058, .0082), .0076, .0052), ell(wp(-.0075, -.0040, .0070), .0148, .0128, .0098), cap(wp(-.0010, .0010, .0075), wp(.0050, .0040, .0080), .0090, .0092)], k=.005), be, 'be', tris=1100, voxel=.0011, density=2.0, cull=False, occl=False)
    F.part('tay', field([cap(wp(.0040, -.0040, .0150), wp(.0130, -.0075, .0160), .0034, .0030), ell(wp(.0145, -.0070, .0160), .0036, .0032, .0030), ell(wp(-.0015, .0135, .0085), .0050, .0060, .0040)], k=.002), hg, 'be', tris=240, voxel=.0009, cull=False, occl=False)
    F.part('chan', field([cap(wp(-.0150, -.0120, .0110), wp(-.0060, -.0180, .0140), .0050, .0036), cap(wp(-.0060, -.0180, .0140), wp(.0030, -.0165, .0145), .0034, .0026), cap(wp(-.0190, -.0060, .0070), wp(-.0230, -.0170, .0085), .0050, .0034), cap(wp(-.0230, -.0170, .0085), wp(-.0150, -.0240, .0100), .0034, .0018)], k=.003), hg, 'chan', tris=380, voxel=.0010, cull=False, occl=False)
A.run()
