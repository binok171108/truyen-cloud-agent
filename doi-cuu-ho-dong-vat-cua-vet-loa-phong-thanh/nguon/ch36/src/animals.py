import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch36')
# Voọc chà vá chân nâu, ngồi trên cành: lưng xám bạc, đùi đen, cẳng chân nâu đỏ, cẳng tay trắng, bàn tay chân đen, mặt vàng cam, râu má trắng dài, đuôi trắng dài thõng xuống. O = mặt trên của cành.
O = .28
XA, XA2, DEN, DO, DO2, TR, MAT = '#a4a8b6', '#6f7486', '#2e2a38', '#b8402c', '#7c2420', '#fffaf0', '#f2a860'
un = lambda v: np.array(v, float)/np.linalg.norm(v)
EY, ER = np.array([.0735, .2475, .0230]), .0128
def mat(s): c = EY*[1, 1, s]; f = un((.94, .06, .30*s)); u = un(np.cross([0, 1, 0], f)); return c+[0, O, 0], f, u, np.cross(f, u)
p = lambda x, y, z=0: (x, y+O, z)
HIP, KNEE, ANK = (.004, .040, .040), (.082, .092, .060), (.066, .004, .052)
VAI, KHU, CT = (.006, .172, .046), (.030, .108, .074), (.086, .098, .064)
J = dict(root=(None, (0, 0, 0)), than=('root', p(0, .03)), dau=('than', p(.010, .205)), duoi1=('than', p(-.046, .022)), duoi2=('duoi1', p(-.066, -.075)), duoi3=('duoi2', p(-.060, -.165)))
for q, s in (('A', 1), ('B', -1)):
    z = lambda t: p(t[0], t[1], t[2]*s)
    J['mi'+q] = ('dau', tuple(mat(s)[0]+mat(s)[3]*ER*.9)); J['dui'+q] = ('than', z(HIP)); J['cang'+q] = ('dui'+q, z(KNEE)); J['tay'+q] = ('than', z(VAI)); J['khuyu'+q] = ('tay'+q, z(KHU))
J['la'] = ('khuyuA', p(CT[0]+.008, CT[1], CT[2]))
def doc(P, sc=(60, 15, 60), seed=2): return nz3(P*np.array(sc, float)*2.3, 1, seed, 2)
def xam(P, n, k=.0): h = doc(P); return shade(mix(mix(XA, '#d4d8e0', ss(h, -.1, .8)*.6), XA2, ss(-h, .1, .8)*.55+k), n, '#565a78', .22)
def chum(b, d, L, r): b, d = np.array(b, float), un(d); return [cap(tuple(b), tuple(b+d*L*.55), r, r*.72), cap(tuple(b+d*L*.55), tuple(b+d*L), r*.74, r*.28)]
@A('vooc', J, tall=.62, reach=.18, elev=4, azim=50, tex=1024, q=70)
def f(F):
    r = random.Random(36)
    def than(P, n):
        c = xam(P, n); y = P[:, 1]-O; c = over(c, '#d8dce4', ss(P[:, 0], .020, .045)*.75*ss(y, .03, .06))         # bụng xám nhạt
        c = over(c, DEN, ss(y+doc(P, seed=4)*.004, .176, .184)*ss(-y, -.200, -.194)*.0+ss(np.abs(P[:, 2]), .040, .054)*ss(y, .148, .168)*.85)   # vai đen
        c = over(c, '#a8542c', ss(P[:, 0], .012, .030)*soft(np.abs(y-.176)-.013, .005)); c = over(c, DEN, ss(P[:, 0], .012, .030)*soft(np.abs(y-.158)-.006, .003))   # vòng cổ nâu đỏ viền đen
        return over(c, TR, ss(-np.hypot((P[:, 0]+.052)/.026, (y-.034)/.030), -1.1, -.8)*ss(-P[:, 0], .02, .035))                 # mảng trắng ở gốc đuôi
    lung = [t for k in range(20) for a, y in ((r.uniform(1.9, 4.4), r.uniform(.05, .165)),) for t in chum(p(math.cos(a)*.042-.004, y, math.sin(a)*.046), (math.cos(a)*.45, -.95, math.sin(a)*.45), .026, .009)]
    F.part('than', field([ell(p(-.006, .100), .049, .074, .050), ell(p(-.010, .044), .050, .042, .056), ell(p(.002, .165), .038, .036, .050)]+[(lung, .008)], k=.026), than, 'than', tris=1300, voxel=.0026, density=.8)
    # ── đầu
    def dau(P, n):
        x, y, z = P[:, 0], P[:, 1]-O, P[:, 2]; az = np.abs(z); c = xam(P, n)
        c = over(c, '#a8542c', ss(-(az-.034), -.008, .002)*ss(y, .262, .272)*ss(x, .030, .045)*.0+soft(np.abs(np.hypot(z, (y-.243)*.92)-.043)-.006, .004)*ss(x, .020, .040)*.0)
        w = soft(e2(az, y, 0, .240, .036, .034), .005)*ss(x, .040, .052); c = over(c, DEN, soft(e2(az, y, 0, .246, .042, .040), .004)*ss(x, .030, .042)*ss(y, .236, .254)*.92)
        c = over(c, mix(MAT, '#ffd49c', ss(y, .225, .26)), w); c = over(c, TR, soft(e2(az, y, 0, .214, .022, .013), .004)*ss(x, .05, .06)); c = over(c, '#f28a70', ss(-np.hypot((az-.028)/.012, (y-.226)/.009), -1, -.2)*.5*(x > .05))
        c = over(c, '#5c3428', soft(seg2(az, y, [(0, .2135), (.006, .2128), (.013, .2165)], .0011, .0007), .0007)*(x > .07)); return over(c, '#5c3428', soft(e2(az, y, .0042, .2305, .0020, .0014, 25), .0007)*(x > .08))
    F.part('dau', field([ell(p(.028, .248), .050, .046, .048), ell(p(.054, .238), .034, .032, .036), ell(p(.074, .219), .018, .0135, .019), ell(p(.082, .2335), .0085, .009, .0085)]+[([t for zz in (-.02, 0, .02) for t in chum(p(.022, .284, zz), (-.35, .9, zz*12), .020, .009)], .008)], k=.012), dau, 'dau', tris=1500, voxel=.0019, density=1.7)
    rau = [t for s in (1, -1) for a, L in ((-.95, .040), (-.62, .050), (-.30, .054), (.02, .050)) for t in chum(p(.050, .222+(a+.95)*.022, s*(.026+(a+.95)*.013)), (-.05, math.sin(a)-.62, s*max(.35, math.cos(a)*.85)), L*.92, .0092)]+[t for zz in (-.010, 0, .010) for t in chum(p(.072, .209, zz), (.25, -.9, zz*18), .028, .0080)]
    F.part('rau', field(rau, k=.006), lambda P, n: mix(TR, '#d4d0e0', ss(-n[:, 1], .1, 1)*.5), 'dau', tris=900, voxel=.0020, density=.9, cull=False)
    for q, s in (('A', 1), ('B', -1)):
        z = lambda t: p(t[0], t[1], t[2]*s)
        F.part('tai', field([ell(p(.018, .252, s*.049), .009, .013, .006)]), lambda P, n: mix('#e8a070', '#8a4c40', ss(-n[:, 0], -.2, .8)), 'dau', tris=140, voxel=.0019, cull=False)
        c, fv, u, v = mat(s); L_ = lambda P, c=c, u=u, v=v: (((P-c) @ u)/ER, ((P-c) @ v)/ER)
        def con(P, n, L_=L_):
            a, b = L_(P); d = np.hypot(a, b); k = np.tile(hexrgb('#1c141c'), (len(P), 1)); k = over(k, '#6a3c24', ss(-d, -.90, -.80)); k = over(k, '#c08048', ss(-d, -.88, -.70)*ss(-b, -.10, .8)*.85); k = over(k, '#120c12', ss(-np.hypot(a, b)/.62, -1.06, -.94)); k = over(k, '#ffffff', ss(-np.hypot(a+.28, b-.36), -.30, -.22)); return over(k, '#ffffff', ss(-np.hypot(a-.32, b+.38), -.14, -.08)*.9)
        F.part('con', field([ell(tuple(c), ER)]), con, 'dau', tris=300, voxel=.0012, density=2.6, cull=False, occl=False)
        F.part('mi', field([ell(tuple(c), ER*1.09)]), '#c8dcee', 'mi'+q, tris=200, voxel=.0014, density=1.4, cull=False, occl=False)   # mí mắt xanh nhạt
        F.part('may', field([cap(tuple(c+fv*ER*.35+v*ER*(1.08-.07*s)-u*ER*.8), tuple(c+fv*ER*.35+v*ER*(1.08+.07*s)+u*ER*.8), .0022)]), '#7a4a34', 'dau', tris=90, voxel=.0012, cull=False, occl=False)
        # ── chân: đùi đen, từ gối xuống nâu đỏ như mang tất, bàn chân đen nắm cành
        F.part('dui', field([cap(z(HIP), z(KNEE), .034, .023), ell(z((.030, .056, .046)), .036, .030, .025, (0, 0, 33))], k=.012), lambda P, n: shade(mix(DEN, '#5a5468', ss(doc(P), .0, .9)*.55+ss(n[:, 1], .3, 1)*.25), n), 'dui'+q, tris=520, voxel=.0024, density=.8, cull=False)
        F.part('cang', field([cap(z(KNEE), z(ANK), .0235, .0165), ell(z((.080, .062, .058)), .0215, .032, .020)]+[([t for a in np.linspace(0, 6.28, 9)[:-1] for t in chum(z((ANK[0]+math.cos(a)*.012, ANK[1]+.030, ANK[2]+math.sin(a)*.012)), (math.cos(a)*.3, -1, math.sin(a)*.3), .026, .0065)], .006)], k=.012), lambda P, n: shade(mix(mix('#ba4430', '#e47a54', ss(doc(P), .05, .8)*.65), DO2, ss(-doc(P, seed=6), .15, .8)*.5), n, '#5c1c2c', .22), 'cang'+q, tris=640, voxel=.0022, density=1.1, cull=False)
        F.part('banchan', field([ell(z((.080, .004, .054)), .027, .0095, .0125)]+[cap(z((.096, .005, .054+a)), z((.112, -.008, .054+a*1.5)), .0052, .0042) for a in (-.0095, -.003, .0035, .010)]+[cap(z((.076, .004, .046)), z((.090, -.006, .034)), .0052, .004)], k=.004), lambda P, n: mix('#3a3444', '#706a80', ss(n[:, 1], .2, 1)*.6), 'cang'+q, tris=360, voxel=.0018, density=1.0, cull=False)
        # ── tay: cánh tay xám, cẳng tay trắng, bàn tay đen đặt trên gối
        F.part('canhtay', field([cap(z(VAI), z(KHU), .021, .016)]), lambda P, n: xam(P, n, .12), 'tay'+q, tris=300, voxel=.0024, density=.8, cull=False)
        F.part('camtay', field([cap(z(KHU), z(CT), .0170, .0125)]+[([t for a in (-.8, 0, .8) for t in chum(z((.045+.01*a, .100, .070)), (.4, -.9, a*.4), .020, .007)], .006)], k=.006), lambda P, n: shade(mix(TR, '#dcdce8', ss(doc(P), .1, .9)*.6), n), 'khuyu'+q, tris=360, voxel=.0022, density=.9, cull=False)
        F.part('bantay', field([ell(z((.096, .101, .063)), .0135, .0085, .0115)]+[cap(z((.104, .102, .063+a)), z((.118, .090, .063+a*1.3)), .0046, .0038) for a in (-.0085, -.0028, .0028, .0085)], k=.003), lambda P, n: mix('#3a3444', '#6c667c', ss(n[:, 1], .2, 1)*.6), 'khuyu'+q, tris=300, voxel=.0017, density=1.0, cull=False)
    # ── nhánh lá non cầm trong tay (khớp 'la' thu nhỏ để giấu)
    lx, ly, lz = CT[0]+.014, CT[1], CT[2]
    F.part('canh', field([cap(p(lx-.004, ly-.022, lz), p(lx+.010, ly+.060, lz+.004), .0030, .0020)]+[ell(p(lx+.006+a, ly+b, lz+c), .021, .0032, .0100, (0, 0, g)) for a, b, c, g in ((.018, .034, .003, 25), (-.012, .044, .002, 150), (.022, .060, .004, 48), (-.004, .072, .002, 105))]), lambda P, n: mix('#5cae4c', '#c4ec7c', ss(P[:, 1]-O-ly, .01, .07)), 'la', tris=360, voxel=.0018, density=1.0, cull=False, occl=False)
    # ── đuôi trắng dài
    T = [p(-.040, .030), p(-.062, .000), p(-.070, -.070), p(-.062, -.150), p(-.050, -.225), p(-.046, -.255)]; C = rcurve(T, 5)
    F.part('duoi', field([tube([tuple(c) for c in C], .0115), ell(p(-.047, -.240), .0165, .028, .0165)], k=.010), lambda P, n: shade(mix(TR, '#e0dce8', ss(doc(P, (40, 20, 40)), .1, .9)*.5), n, '#8c8cb4', .3), 'than', weights=chain(['than', 'duoi1', 'duoi2', 'duoi3'], 1, [p(0, .05)[1], p(0, .0)[1], p(0, -.075)[1], p(0, -.165)[1]]), tris=700, voxel=.0024, density=.9)
A.run()
