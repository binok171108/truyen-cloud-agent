# Các bạn cá chương 12: lưới liền có da mềm uốn theo khớp, tô bằng ảnh. Đầu hướng +x, gốc ở giữa thân (y = 0), dài chừng 0,32; kịch bản cho cỡ thật.
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
from claylib import _poly_sdf
import beast
_sn = beast.snapshot
def _nhin(p, o, **k): _sn(p, o, **k); [_sn(p.replace('.png', f'_{i}.png'), o, size=420, elev=e, azim=z) for i, (e, z) in enumerate(((6, 0), (12, 52)))]
beast.snapshot = _nhin
A = Beasts('/home/user/book/ch12')
# ───── hình: thân quét theo trục x, vây mỏng theo đa giác
def duong(pts): q = np.array(curve([(x, y, 0) for x, y in sorted(pts)], 8)); return lambda x: np.interp(x, q[:, 0], q[:, 1])
def than(h, w, c=((-.2, 0), (.2, 0)), p=2.0, them=0.):      # h, w, c: [(x, nửa cao)], [(x, nửa rộng)], [(x, tâm y)]
    H, W_, C = duong(h), duong(w), duong(c); x0, x1 = min(a for a, _ in h), max(a for a, _ in h)
    def f(P): x = P[:, 0]; hh, ww = np.maximum(H(x)+them, .0012), np.maximum(W_(x)+them, .0012); q = (np.abs((P[:, 1]-C(x))/hh)**p+np.abs(P[:, 2]/ww)**p)**(1/p); return np.maximum((q-1)*np.minimum(hh, ww), np.maximum(x-x1, x0-x)-them)
    return sdf(f)
def vay(poly, o=(0, 0, 0), rot=(0, 0, 0), day=.0030, n=4):      # vây: đa giác mềm trong mặt (x, y) riêng, dày ở gốc, mỏng ở mép
    L = [p[:2] for p in curve([(*q, 0) for q in poly]+[(*poly[0], 0)], n)][:-1]; R = rotm(rot); o = np.array(o, float)
    def f(P): Q = (P-o) @ R; d = _poly_sdf(Q[:, :2], L); return np.maximum(d, np.abs(Q[:, 2])-day*(.38+.62*ss(-d, .0, .014)))
    return sdf(f)
def hop(f, R=.23):      # khung bao của một mảng (quét thô cả quanh gốc)
    g = np.linspace(-R, R, 59); gy = np.linspace(-.13, .13, 41); X, Y, Z = np.meshgrid(g, gy, gy, indexing='ij'); Q = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1); q = Q[f(Q) < .008]; return q.min(0)-.009, q.max(0)+.009
def mang(F, ten, f, mau, khop, **k): F.part(ten, f, mau, khop if isinstance(khop, str) else None, weights=None if isinstance(khop, str) else khop, box=hop(f), **k)
def tia(o, a, b, c=None, so=26, xa=.07):      # màu vây: gốc đậm, mép sáng, tia vây toả ra
    o = np.array(o, float)
    def f(P, n): d = P-o; r = np.linalg.norm(d, axis=1); g = np.arctan2(d[:, 1], d[:, 0]+1e-9) if abs(rotz_(d)) < 1 else np.arctan2(d[:, 2], d[:, 0]+1e-9); k = mix(a, b, ss(r, .008, xa)); k = mix(k, a, ss(np.sin(g*so), .35, .95)*.45); return mix(k, c or b, ss(r, xa*.72, xa*1.05)*.8)
    return f
def rotz_(d): return 0 if np.ptp(d[:, 1]) > np.ptp(d[:, 2]) else 2
def vay_cau(P, a, b, s=70, hi=.20): return plume(P, a, b, s, dirv=(-1, 0, 0), amt=.42, hi=hi)
def bung(c, n, mau, a=.05, b=.75): return mix(c, mau, ss(-n[:, 1], a, b))
def cuoi(x, y, pts, w): return soft(np.min(np.stack([_doan(x, y, p, q) for p, q in zip(pts, pts[1:])], 1), 1)-w, w*.6)      # nét miệng cười
def _doan(x, y, p, q): vx, vy = q[0]-p[0], q[1]-p[1]; t = np.clip(((x-p[0])*vx+(y-p[1])*vy)/(vx*vx+vy*vy), 0, 1); return np.hypot(x-p[0]-t*vx, y-p[1]-t*vy)
KH = ['than', 'k1', 'k2', 'k3', 'duoi']
def khop(xs, **them):      # khớp thân xếp dọc trục x
    J = dict(root=(None, (0, 0, 0)), than=('root', (0, 0, 0))); 
    for a, b, x in zip(KH[1:], KH, xs): J[a] = (b, (x, 0, 0))
    J.update(them); return J
def uon(xs): return chain(KH, 0, [xs[0]+.035]+list(xs))
# ═════ 1. cá không hàm: đầu tròn bọc khiên, miệng vòng tròn, đuôi chẻ
XS = (-.022, -.055, -.088, -.118)
def tron(ten, K0, K1, K2, T0, T1, BU, V0, V1):
    @A(ten, khop(XS, mieng=('than', (.136, -.004, 0))), tall=.12, reach=.21, tex=1024, elev=8, azim=-28, q=84)
    def f(F):
        h = [(-.155, .006), (-.12, .0125), (-.085, .021), (-.045, .034), (0, .046), (.05, .054), (.09, .054), (.12, .0455), (.136, .034), (.1455, .018), (.1475, .004)]; w = [(x, y*(.98 if x > .02 else .80)) for x, y in h]
        B_ = field([than(h, w)], clip=lambda P: P[:, 0]-.060); kh_ = field([than(h, w, them=.0038)], carve=[cap((.158, -.004, 0), (.118, -.004, 0), .0185, .0150)], kc=.003, clip=lambda P: .012+.010*np.cos(np.arctan2(P[:, 2], P[:, 1]))-.30*np.maximum(0, -P[:, 1]-.03)-P[:, 0])
        def cthan(P, n): c = vay_cau(P, T0, T1, 62); return bung(c, n, BU, .0, .8)
        def ckhien(P, n):
            x, y, z = P.T; c = mix(K0, K1, ss(n[:, 1]+.35*nz3(P, 24, 3), -.5, .75)); c = mix(c, K2, ss(n[:, 1], .55, 1.0)*.65)
            for i in range(3): c = over(c, K2, soft(np.abs(np.hypot((x-.066)*1.0, (y-.004)*1.15)-.024-.016*i)-.0007, .0009)*.45*(np.abs(z) > .012)*(x < .094))      # vân khiên lượn quanh má
            c = over(c, '#fff6dc', ss(nz3(P, 330, 8), .46, .60)*ss(n[:, 1], -.2, .5)*.75); c = bung(c, n, BU, .35, .95); m = np.abs(x-.014-.010*np.cos(np.arctan2(z, y))); c = over(c, K2, ss(-m, -.0055, -.0025)*.9)
            for i in range(7): c = over(c, K0, soft(np.hypot(x-.090+.0095*i, y+.021-.0016*i)-.0021, .0008)*(np.abs(z) > .01))      # hàng lỗ mang tròn
            c = over(c, '#ff9c8c', soft(np.hypot((x-.108)*1.0, y+.008)-.0075, .006)*.60*(np.abs(z) > .02)); return over(c, '#7c3450', ss(.0205-np.hypot(y+.004, z), 0, .0025)*(x > .112))
        mang(F, 'than', B_, cthan, uon(XS), tris=1500, voxel=.0021); mang(F, 'khien', kh_, ckhien, 'than', tris=2100, voxel=.0018, density=1.35)
        mang(F, 'moi', field([ring((.1420, -.004, 0), .0188, .0062, axis='x', n=26)], k=.002), lambda P, n: mix('#f2788c', '#ffd0c8', ss(n[:, 0]+n[:, 1]*.4, .1, 1.1)), 'mieng', tris=620, voxel=.0012, cull=False, density=1.2)
        du = vay([(-.120, .005), (-.150, .022), (-.186, .040), (-.196, .036), (-.178, .006), (-.184, -.016), (-.206, -.050), (-.194, -.054), (-.150, -.030), (-.120, -.007)]); mang(F, 'duoi', field([du]), tia((-.118, 0, 0), V0, V1, '#fffbe0', 24, .08), 'duoi', tris=560, voxel=.0013, cull=False, density=1.2, occl=False)
        mang(F, 'gai', field([ell((x, h_, 0), .0095, .0062, .0042, (0, 0, 14)) for x, h_ in ((.012, .0505), (-.008, .0455), (-.028, .0395), (-.048, .0335), (-.068, .0270), (-.088, .0205))]), lambda P, n: mix(V0, V1, ss(n[:, 1], -.1, .8)), uon(XS), tris=420, voxel=.0013, cull=False, occl=False)
        for s in (1, -1): eye3(F, (.103, .0185, s*.0425), .0170, 'than', iris='#8c5a2c', side=s, ring=K2, look=(.30, .10), tris=420)
tron('catron', '#d8604c', '#f4906c', '#ffd2a4', '#f6b48c', '#e8886c', '#fff0d8', '#f0a03c', '#ffdf80')
tron('catron2', '#4c8cb4', '#78bcd4', '#d8f2ec', '#9cd4dc', '#5ca0c4', '#fbf6e4', '#8c78cc', '#d4c4f8')
# ═════ 2. cá giáp đầu: đầu và ngực bọc tấm giáp, hàm bằng xương, thân sau trơn mềm
G0, G1, G2, GV = '#b87438', '#f0b45c', '#ffe6a8', '#7c4c44'
HAT = np.array([(.150, .030, .020), (.128, .050, .012), (.096, .060, .014), (.066, .064, .020), (.108, .034, .046), (.140, .004, .044), (.082, .022, .056), (.104, -.004, .054), (.030, .062, .016), (.046, .030, .056), (.010, .034, .050), (.040, -.008, .060), (.008, -.012, .054), (.044, -.044, .040), (.012, -.046, .034), (.120, -.040, .030), (.152, -.030, .020), (.086, -.040, .042)])
def tam(P):      # mép giữa hai tấm giáp và số thứ tự tấm
    Q = np.stack([P[:, 0], P[:, 1], np.abs(P[:, 2])], 1); D = np.linalg.norm(Q[:, None]-HAT[None], axis=2); i = D.argmin(1); D.sort(1); return D[:, 1]-D[:, 0], i
@A('giapdau', khop((-.040, -.078, -.114, -.146), dau=('than', (.060, .030, 0)), ham=('dau', (.088, -.014, 0)), vayA=('than', (.030, -.036, .044)), vayB=('than', (.030, -.036, -.044))), tall=.12, reach=.24, tex=1024, elev=7, azim=-26, q=86)
def f(F):
    X2 = (-.040, -.078, -.114, -.146); h = [(-.186, .007), (-.150, .0135), (-.11, .0235), (-.06, .040), (-.01, .056), (.04, .0665), (.085, .0680), (.125, .0600), (.152, .0460), (.168, .0310), (.1765, .014), (.1785, .003)]; w = [(x, y*(.74+.18*float(ss(x, -.02, .05)))) for x, y in h]; c = [(-.19, .006), (-.05, .002), (.06, 0), (.18, -.004)]
    mieng = lambda x: -.014+.0085*ss(x, .088, .125)-.0045*ss(x, .125, .165)      # đường miệng cong cười
    dia = lambda P: .0017*ss(tam(P)[0], .0010, .0060)
    khoang = [ell((.128, -.014, 0), .047, .030, .036)]
    def giap(P, n):
        e, i = tam(P); c_ = mix(G0, G1, ss(n[:, 1]+.25*nz3(P, 40, 5), -.65, .60)); c_ = mix(c_, G2, ss(n[:, 1]*.8+np.abs(n[:, 2])*.25+.02*i % .2, .60, 1.05)*.85); c_ = mix(c_, ['#ffcf88', '#d8904c', '#f8c070'][0], (i % 3 == 0)*.30); c_ = mix(c_, '#cc8050', (i % 3 == 1)*.28)
        c_ = over(c_, '#fff2c8', ss(-np.abs(e-.0068), -.0022, -.0006)*.65); c_ = over(c_, '#fff6d8', ss(nz3(P, 300, 8), .50, .62)*ss(e, .007, .011)*.55); return over(c_, GV, ss(-e, -.0030, -.0008)*.85)
    def trong(P, n, c_): m = ss(-khoang[0]['sdf'](P), -.0016, .0004); return over(c_, mix('#b04868', '#e07c8c', ss(np.abs(P[:, 2]), .0, .03)), m)
    def cda(P, n): c_ = mix('#2f7690', '#5cb4bc', ss(n[:, 1]+.3*nz3(P, 30, 4), -.4, .6)); c_ = over(c_, '#245a7c', ss(nz3(P*np.array([1, .8, 1]), 46, 6), .22, .36)*ss(n[:, 1], -.3, .4)*.55); c_ = over(c_, '#c4f0e4', ss(nz3(P, 150, 9), .48, .60)*.55); return bung(c_, n, '#fff0cc', .10, .85)
    mang(F, 'than', field([than(h, w, c)], clip=lambda P: P[:, 0]-.072), lambda P, n: over(cda(P, n), GV, ss(P[:, 0], .040, .050)), uon(X2), tris=1500, voxel=.0024)
    mang(F, 'nguc', field([than(h, w, c, them=.0036)], disp=dia, clip=lambda P: np.maximum(P[:, 0]-.0585, -.004+.018*np.cos(3*np.arctan2(np.abs(P[:, 2]), P[:, 1]))*.5-P[:, 0])), giap, 'than', tris=2000, voxel=.0020, density=1.2)
    mang(F, 'dau', field([than(h, w, c, them=.0042)], carve=khoang, kc=.002, disp=dia, clip=lambda P: np.maximum(.0610-P[:, 0], np.where(P[:, 0] > .084, mieng(P[:, 0])-P[:, 1], -1))), lambda P, n: trong(P, n, giap(P, n)), 'dau', tris=2600, voxel=.0017, density=1.4)
    mang(F, 'hamduoi', field([than(h, w, c, them=.0036)], carve=khoang, kc=.002, disp=dia, clip=lambda P: np.maximum(.0860-P[:, 0], P[:, 1]-mieng(P[:, 0])+.0006)), lambda P, n: trong(P, n, giap(P, n)), 'ham', tris=1700, voxel=.0017, density=1.3)
    mang(F, 'hong', field([ell((.097, -.012, 0), .024, .034, .036)]), lambda P, n: mix('#8c3458', '#b84c6c', ss(P[:, 0], .09, .12)), 'dau', tris=300, voxel=.0028, cull=False, occl=False)
    mang(F, 'luoi', field([ell((.126, -.033, 0), .030, .0095, .0195), ell((.147, -.030, 0), .013, .0075, .0140)], k=.006), lambda P, n: mix('#f07c90', '#ffb4b4', ss(n[:, 1], .2, 1)), 'ham', tris=320, voxel=.0022, cull=False, occl=False)
    XU = lambda P, n: mix('#f0d4a8', '#fffbe8', ss(n[:, 1]*.3+n[:, 0]*.5+np.abs(n[:, 2])*.4, -.2, .8))      # tấm xương của hàm: lưỡi bo tròn
    mang(F, 'xuongtren', field([cap((x, -.006, s*z), (x+.001, -.006-d, s*z*.97), r, r*.52) for s in (-1, 1) for x, z, d, r in ((.1600, .0120, .0130, .0066), (.1530, .0215, .0085, .0056), (.1450, .0300, .0065, .0050), (.1320, .0375, .0055, .0046))], k=.004), XU, 'dau', tris=640, voxel=.0014, cull=False, occl=False)
    mang(F, 'xuongduoi', field([cap((x, -.016, s*z), (x, -.016+d, s*z*.96), r, r*.55) for s in (-1, 1) for x, z, d, r in ((.1610, .0055, .0105, .0058), (.1510, .0200, .0080, .0052), (.1385, .0300, .0068, .0046))], k=.004), XU, 'ham', tris=520, voxel=.0014, cull=False, occl=False)
    du = vay([(-.148, .012), (-.172, .030), (-.204, .060), (-.222, .070), (-.214, .038), (-.206, .010), (-.214, -.014), (-.206, -.036), (-.176, -.026), (-.148, -.010)]); mang(F, 'vayduoi', field([du]), tia((-.150, 0, 0), '#3c8ca0', '#84d0c8', '#fff0b8', 26, .09), 'duoi', tris=560, voxel=.0015, cull=False, density=1.1, occl=False)
    lung = vay([(-.010, .050), (-.030, .082), (-.056, .096), (-.068, .088), (-.072, .054), (-.070, .032), (-.040, .036)]); mang(F, 'vaylung', field([lung]), tia((-.030, .040, 0), '#3c8ca0', '#84d0c8', '#fff0b8', 24, .06), uon(X2), tris=360, voxel=.0015, cull=False, occl=False)
    for s, t in ((1, 'A'), (-1, 'B')):
        o = (.030, -.036, s*.046); mang(F, 'canh'+t, field([vay([(.014, .006), (.004, .034), (-.020, .064), (-.044, .078), (-.050, .060), (-.040, .030), (-.022, .000), (-.004, -.006)], o, (s*112, 0, 0), .0042)]), tia(o, '#3c8ca0', '#84d0c8', '#fff0b8', 22, .085), 'vay'+t, tris=480, voxel=.0016, cull=False, occl=False)
        eye3(F, (.1280, .0225, s*.0465), .0185, 'dau', iris='#3c6c9c', side=s, ring='#fff0c0', look=(.35, .0), tris=420)
# ═════ 3. cá có năm khe mang: thân thon, lưng lam tím, bụng trắng
def cuakhe(x, y): return [np.maximum(np.abs(x-(.062-.0125*i)+10.0*(y-.002)**2)-.0021, np.abs(y-.001)-.0205+.0014*i) for i in range(5)]
@A('camang', khop((-.030, -.068, -.104, -.138), vayA=('than', (.010, -.024, .030)), vayB=('than', (.010, -.024, -.030)), ham=('than', (.100, -.016, 0))), tall=.12, reach=.24, tex=1024, elev=6, azim=-26, q=86)
def f(F):
    X2 = (-.030, -.068, -.104, -.138); h = [(-.178, .0055), (-.145, .0105), (-.10, .0195), (-.05, .033), (0, .0425), (.045, .0450), (.085, .0420), (.118, .0340), (.140, .0235), (.1525, .0125), (.1560, .003)]; w = [(x, y*.86) for x, y in h]
    khe = lambda P: np.min(np.stack(cuakhe(P[:, 0], P[:, 1]), 1), 1)+1.*(np.abs(P[:, 2]) < .02)
    def da(P, n):
        x, y, z = P.T; c = mix('#4c62ac', '#7c96dc', ss(n[:, 1]+.25*nz3(P, 30, 4), -.3, .7)); c = over(c, '#3c4c94', ss(np.sin(x*92+2.2*nz3(P, 18, 7)), .45, .85)*ss(n[:, 1], .05, .5)*.45); c = over(c, '#d4e4ff', ss(nz3(P, 210, 8), .47, .58)*ss(n[:, 1], -.1, .4)*.7)
        c = mix(c, '#fff8ec', ss(-y-.35*x*0+.004*nz3(P, 60, 3), .002, .0125)); k = khe(P); c = over(c, '#f6c0c0', soft(k-.0022, .0016)*.9); c = over(c, '#c8707c', soft(k, .0010)); c = over(c, '#ffa498', soft(np.hypot(x-.108, y+.006)-.0070, .006)*.6*(np.abs(z) > .014))
        return over(c, '#4c3a6c', cuoi(x, y, [(.152, -.0125), (.140, -.0168), (.126, -.0172), (.114, -.0125), (.110, -.0085)], .0011)*(np.abs(z) > .002))
    mang(F, 'than', field([than(h, w)], disp=lambda P: -.0032*ss(-khe(P), -.0012, .0008)), da, uon(X2), tris=2700, voxel=.0017, density=1.5)
    V = ('#4c62ac', '#90a8e8', '#f4f0ff')
    mang(F, 'duoi', field([vay([(-.138, .010), (-.160, .030), (-.196, .070), (-.210, .072), (-.196, .030), (-.186, .004), (-.196, -.024), (-.208, -.056), (-.194, -.056), (-.160, -.026), (-.138, -.010)])]), tia((-.142, 0, 0), *V, 26, .085), 'duoi', tris=560, voxel=.0015, cull=False, occl=False)
    for o, p in (((.020, .034, 0), [(.036, .038), (.018, .064), (-.006, .078), (-.016, .072), (-.016, .034), (.010, .034)]), ((-.085, .018, 0), [(-.074, .022), (-.090, .040), (-.110, .048), (-.116, .040), (-.112, .014), (-.090, .016)])): mang(F, 'lung'+str(len(F.parts)), field([vay(p)]), tia(o, *V, 22, .05), uon(X2), tris=300, voxel=.0015, cull=False, occl=False)
    for s, t in ((1, 'A'), (-1, 'B')):
        o = (.010, -.024, s*.030); mang(F, 'vay'+t, field([vay([(.020, .000), (.012, .030), (-.010, .062), (-.030, .080), (-.040, .070), (-.034, .036), (-.022, .004), (0, -.006)], o, (s*114, 0, 0), .0040)]), tia(o, *V, 22, .085), 'vay'+t, tris=480, voxel=.0016, cull=False, occl=False)
        mang(F, 'hong'+t, field([vay([(-.062, -.018), (-.074, -.034), (-.092, -.044), (-.096, -.036), (-.090, -.014)], (0, 0, s*.006), (s*-16, 0, 0))]), tia((-.07, -.015, 0), *V, 20, .04), uon(X2), tris=220, voxel=.0015, cull=False, occl=False)
        eye3(F, (.1090, .0120, s*.0300), .0135, 'than', iris='#2f7c78', side=s, ring='#a8bcf0', look=(.32, .05), tris=420)
# ═════ 4. cá nhỏ vàng chanh, gai mềm trước mỗi vây
@A('canho', khop((-.028, -.062, -.096, -.126)), tall=.12, reach=.22, tex=512, elev=6, azim=-26, q=82)
def f(F):
    X2 = (-.028, -.062, -.096, -.126); h = [(-.160, .0055), (-.12, .013), (-.07, .029), (-.01, .042), (.05, .044), (.095, .036), (.122, .023), (.134, .010), (.137, .003)]; w = [(x, y*.72) for x, y in h]; V = ('#f08c3c', '#ffc864', '#fff8d8')
    def da(P, n): x, y, z = P.T; c = vay_cau(P, '#ffd45c', '#f0ac3c', 58, .30); c = over(c, '#4c8cac', soft(np.abs(y-.006-.02*x)-.0052, .003)*ss(-x, -.085, -.05)*.85); c = bung(c, n, '#fffbe8', -.05, .7); c = over(c, '#ffe9a0', ss(x, .066, .078)*.7); c = over(c, '#ff9c84', soft(np.hypot(x-.092, y+.012)-.006, .005)*.7); return over(c, '#8c5440', cuoi(x, y, [(.134, -.007), (.122, -.0115), (.110, -.0085)], .0011))
    mang(F, 'than', field([than(h, w)]), da, uon(X2), tris=760, voxel=.0026)
    mang(F, 'duoi', field([vay([(-.126, .009), (-.150, .030), (-.184, .056), (-.192, .050), (-.170, .004), (-.188, -.042), (-.180, -.048), (-.150, -.026), (-.126, -.009)], day=.0036)]), tia((-.13, 0, 0), *V, 20, .07), 'duoi', tris=190, voxel=.0022, cull=False, occl=False)
    for p in ([(.020, .038), (.004, .066), (-.020, .080), (-.026, .070), (-.026, .034)], [(-.050, -.026), (-.066, -.052), (-.086, -.060), (-.090, -.048), (-.086, -.016)], [(.040, -.036), (.022, -.062), (.000, -.072), (-.006, -.060), (.004, -.034)]): mang(F, 'v'+str(len(F.parts)), field([vay(p, day=.0036)]), tia((*p[0], 0), *V, 18, .05), uon(X2), tris=130, voxel=.0022, cull=False, occl=False)
    for s in (1, -1): eye3(F, (.090, .0115, s*.0235), .0155, 'than', iris='#5c4070', side=s, look=(.3, .05), tris=230)
# ═════ 5. cá vây thuỳ: mập, hồng sen đốm kem, vây có cuống
@A('cavay', khop((-.030, -.064, -.098, -.128), vayA=('than', (.036, -.026, .030)), vayB=('than', (.036, -.026, -.030))), tall=.12, reach=.22, tex=512, elev=6, azim=-26, q=84)
def f(F):
    X2 = (-.030, -.064, -.098, -.128); h = [(-.165, .010), (-.13, .019), (-.08, .036), (-.02, .049), (.04, .051), (.085, .044), (.118, .031), (.136, .017), (.1415, .004)]; w = [(x, y*.76) for x, y in h]; V = ('#b8487c', '#f08cac', '#ffe8d8')
    def da(P, n): x, y, z = P.T; c = vay_cau(P, '#e8709c', '#c04c80', 54, .22); c = over(c, '#fff0dc', ss(nz3(P, 62, 11), .30, .38)*.9*ss(-x, -.075, -.055)); c = bung(c, n, '#ffe4d4', .1, .85); c = over(c, '#f090ac', ss(x, .070, .084)*.8); return over(c, '#70284c', cuoi(x, y, [(.139, -.009), (.124, -.0160), (.106, -.0120)], .0012))
    mang(F, 'than', field([than(h, w)]), da, uon(X2), tris=950, voxel=.0026)
    mang(F, 'duoi', field([vay([(-.120, .018), (-.140, .044), (-.168, .048), (-.184, .026), (-.192, .008), (-.206, 0), (-.192, -.008), (-.184, -.026), (-.168, -.048), (-.140, -.044), (-.120, -.018)], day=.0040)]), tia((-.11, 0, 0), *V, 30, .09), 'duoi', tris=240, voxel=.0022, cull=False, occl=False)
    for g, e, r in (((-.005, .046, 0), (-.022, .066, 0), .028), ((-.070, .034, 0), (-.088, .052, 0), .026), ((-.066, -.034, 0), (-.084, -.054, 0), .026), ((-.004, -.046, 0), (-.018, -.064, 0), .022)):
        mang(F, 'c'+str(len(F.parts)), field([cap(g, e, .0095, .0070), sdf(lambda P, e=e, r=r: np.maximum(np.hypot((P[:, 0]-e[0]+.008)*.85, P[:, 1]-e[1])-r, np.abs(P[:, 2])-.0028))], k=.004), tia(g, *V, 20, .05), uon(X2), tris=170, voxel=.0022, cull=False, occl=False)
    for s, t in ((1, 'A'), (-1, 'B')): o = (.036, -.026, s*.030); mang(F, 'vay'+t, field([cap(o, (.020, -.038, s*.050), .0100, .0080), vay([(.010, .016), (.006, .040), (-.014, .060), (-.034, .056), (-.036, .034), (-.014, .012)], o, (s*118, 0, 0), .0036)], k=.004), tia(o, *V, 20, .06), 'vay'+t, tris=260, voxel=.0022, cull=False, occl=False); eye3(F, (.096, .0140, s*.0285), .0145, 'than', iris='#d89a34', side=s, look=(.3, .05), tris=230)
# ═════ 6. Tích-ta-a-lích: đầu dẹt, mắt trên đỉnh đầu, cổ xoay được, vây trước có cổ tay. Gót vây ở y = -.040
def jt():
    J = khop((-.050, -.092, -.134, -.172)); J['than'] = ('root', (-.030, -.004, 0)); J['co'] = ('than', (.062, .002, 0)); J['dau'] = ('co', (.080, .003, 0))
    for s, t in ((1, 'A'), (-1, 'B')): J['vai'+t] = ('than', (.040, -.010, s*.036)); J['ban'+t] = ('vai'+t, (.046, -.030, s*.064)); J['hong'+t] = ('than', (-.046, -.012, s*.024))
    return J
@A('tik', jt(), tall=.12, reach=.27, tex=1024, elev=14, azim=-32, q=86)
def f(F):
    X2 = (-.050, -.092, -.134, -.172); W = lambda P: chain(['than', 'k1', 'k2', 'k3', 'duoi'], 0, [-.015]+list(X2))(P)
    h = [(-.215, .0045), (-.17, .0095), (-.12, .0165), (-.07, .0245), (-.02, .0295), (.03, .0300), (.065, .0245), (.085, .0200)]; w = [(-.215, .004), (-.17, .0095), (-.12, .020), (-.07, .034), (-.02, .0435), (.03, .0430), (.065, .0340), (.085, .0290)]
    T0, T1, BU = '#3ca0a4', '#8ce4c4', '#fff0bc'; dom = lambda P, c, n: over(c, '#2c7c94', ss(nz3(P, 58, 6), .20, .30)*ss(n[:, 1], -.1, .4)*.55)
    def da(P, n): c = plume(P, T1, T0, 74, dirv=(-1, 0, 0), amt=.50, hi=.22); c = mix(c, T0, ss(n[:, 1], .5, 1)*.25); return bung(dom(P, c, n), n, BU, -.05, .65)
    def wthan(P):
        Q = W(P); k = ss(P[:, 0], .050, .074); Q['than'] = Q['than']*(1-k); Q['co'] = k; return Q
    mang(F, 'than', field([than(h, w, p=2.2)]), da, wthan, tris=1700, voxel=.0022)
    hd = [(.066, .0190), (.085, .0230), (.105, .0225), (.130, .0165), (.155, .0115), (.172, .0070), (.1765, .002)]; wd = [(.066, .030), (.085, .0410), (.105, .0385), (.130, .0305), (.155, .0225), (.172, .0120), (.1765, .003)]
    def cdau(P, n):
        x, y, z = P.T; c = mix(T0, T1, ss(n[:, 1]+.3*nz3(P, 40, 4), -.3, .7)); c = dom(P, c, n); c = over(c, '#c4f0d0', ss(nz3(P, 220, 8), .47, .58)*ss(n[:, 1], -.1, .4)*.7); c = mix(c, BU, ss(-y, .0005, .0065)); c = over(c, '#ff9c80', soft(np.hypot(x-.112, y+.0015)-.006, .005)*.55*(np.abs(z) > .02))
        c = over(c, '#1f4c60', soft(np.hypot(x-.166, (np.abs(z)-.0070))-.0016, .0006)*(y > 0)); c = over(c, '#1f5468', soft(np.hypot((x-.0900)*.8, np.abs(z)-.0175)-.0032, .0010)*(y > .004)); k = -.0035+.0032*ss(-x, -.125, -.098)-.0016*np.sin((x-.10)*50); return over(c, '#264c5c', soft(np.abs(y-k)-.0009, .0007)*(x > .098))
    mang(F, 'dau', field([than(hd, wd, [(.06, .003), (.10, .004), (.18, .000)], p=2.3), ell((.1130, .0235, .0140), .0150, .0100, .0110), ell((.1130, .0235, -.0140), .0150, .0100, .0110)], k=.008), cdau, 'dau', tris=2100, voxel=.0016, density=1.5)
    for s in (1, -1): eye3(F, (.1150, .0300, s*.0165), .0118, 'dau', iris='#e0982c', side=s, ring=T1, look=(.35, .15), tris=420)
    V = ('#3ca0a4', '#a0e8c4', '#fff4c4')
    mang(F, 'vayduoi', field([vay([(-.110, .012), (-.140, .027), (-.180, .035), (-.215, .030), (-.248, .010), (-.252, 0), (-.240, -.010), (-.205, -.022), (-.170, -.018), (-.140, -.008)])]), tia((-.10, 0, 0), *V, 60, .15), W, tris=520, voxel=.0016, cull=False, occl=False)
    for s, t in ((1, 'A'), (-1, 'B')):
        g, e, b = (.040, -.010, s*.034), (.046, -.030, s*.064), (.054, -.0365, s*.074)
        mang(F, 'vai'+t, field([cap(g, e, .0165, .0120)], k=.006), da, 'vai'+t, tris=340, voxel=.0020, cull=False)
        def ban_(P, e=e, s=s):      # bàn vây xoè: tám tia toả quanh cổ tay, nằm sát bùn
            d = P-np.array([e[0], -.0365, e[2]]); q = np.stack([d[:, 0], s*d[:, 2]], 1); r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 0]-.000, q[:, 1]); R_ = .044*(1-.20*(a/1.5)**2)+.0024*np.cos(a*13); return np.maximum(np.maximum(r-R_, np.abs(a)-1.60), np.abs(d[:, 1]-.0020*ss(r, .0, .04)+.0015)-.0036*(1-.55*ss(r, .01, .045)))*.8
        mang(F, 'banvay'+t, field([cap(e, (e[0]+.004, -.0345, e[2]+s*.008), .0115, .0085), sdf(ban_)], k=.006), lambda P, n, e=e, s=s: (lambda dx, dz: mix(mix(T0, V[1], ss(np.hypot(dx, dz), .008, .038)), V[2], np.maximum(ss(np.hypot(dx, dz), .032, .043)*.8, ss(np.cos(np.arctan2(dx, dz)*13), .5, .95)*.35)))(P[:, 0]-e[0], s*(P[:, 2]-e[2])), 'ban'+t, tris=620, voxel=.0015, cull=False, density=1.2)
        o = (-.046, -.012, s*.024); mang(F, 'hong'+t, field([cap(o, (-.056, -.028, s*.040), .0110, .0080), vay([(.004, .018), (.002, .040), (-.016, .052), (-.034, .046), (-.030, .022), (-.010, .010)], (-.046, -.020, s*.026), (s*106, 0, 0), .0034)], k=.005), tia(o, *V, 20, .05), 'hong'+t, tris=300, voxel=.0020, cull=False, occl=False)
A.run()
