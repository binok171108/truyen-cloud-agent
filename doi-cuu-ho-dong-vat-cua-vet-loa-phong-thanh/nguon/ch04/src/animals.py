import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
PI2 = 2*math.pi
A = Beasts('/home/user/book/ch04')
# Ong nội (ong mật): thân ba phần, sáu chân ở ngực, bốn cánh, bụng sọc rõ, giỏ phấn vàng ở chân sau. Bò trên mặt y = 0, đầu hướng +x.
# Khớp múa: huong (hướng điệu lắc) > x1 x3 x5 y2 (đường chạy số tám) > h1 h3 h7 (xoay thân theo đường chạy) > than … b1–b5 (bụng lắc, chỉ lắc ở đoạn thẳng)
O = (0, 0, 0); NG = (.012, .085, 0); EO = (-.024, .084, 0)
J = dict(root=(None, O), huong=('root', O), x1=('huong', O), x3=('x1', O), x5=('x3', O), y2=('x5', O), h1=('y2', O), h3=('h1', O), h7=('h3', O), than=('h7', NG), dau=('than', (.054, .088, 0)),
         rauA=('dau', (.116, .102, .014)), rauB=('dau', (.116, .102, -.014)), b1=('than', EO), b2=('b1', EO), b3=('b2', EO), b4=('b3', EO), b5=('b4', EO), canhA=('than', (.026, .122, .026)), canhB=('than', (.026, .122, -.026)))
for s, k in ((1, 'A'), (-1, 'B')):
    for i, x in enumerate((.040, .014, -.008)): J[f'c{i+1}{k}'] = ('than', (x, .062, s*.024))
NAU, VANG, KEM, DEN = '#8a5428', '#f0a83c', '#ffe6a8', '#3a2420'
@A('ong', J, tall=.24, reach=.24, elev=34, azim=-28)
def f(F):
    lon = fur('#a8642c', '#e8b060', 210)
    def nguc(P, n): c = lon(P, n); c = mix(c, '#5a3420', ss(-np.hypot((P[:, 0]-.012)*1.1, P[:, 2]), -.022, -.010)*(n[:, 1] > .3)*.75); return mix(c, KEM, ss(nz3(P, 260, 5), .35, .8)*.45)
    F.part('than', field([ell(NG, .046, .042, .044)], disp=lambda P: .0032*nz3(P, 190, 3)), nguc, 'than', tris=1100, voxel=.0024, tint=(.70, .55, .50))
    F.part('eo', field([cap((-.012, .084, 0), (-.046, .082, 0), .020, .026)]), '#5a3420', 'b5', tris=160, voxel=.003)
    X0, X1 = -.034, -.170
    def bung(P, n):
        t = (P[:, 0]-X0)/(X1-X0); u = (t*5.3+.10*np.abs(P[:, 2])/.04) % 1; k = np.floor(t*5.3+.10*np.abs(P[:, 2])/.04)
        c = mix(VANG, '#d8842c', ss(-n[:, 1], -.4, .7)); c = over(c, DEN, ss(u, .50, .56)); c = over(c, KEM, ss(-np.abs(u-.06), -.075, -.03)*.8); c = over(c, DEN, ss(t, .90, .95)); return mix(c, '#fff0c8', ss(n[:, 1], .75, 1)*.18)
    F.part('bung', field([ell((-.086, .079, 0), .058, .041, .046), ell((-.122, .072, 0), .050, .030, .033, (0, 0, 12))], k=.03, disp=lambda P: -.0016*ss(-np.abs(((P[:, 0]-X0)/(X1-X0)*5.3) % 1-.98), -.10, -.02)), bung, 'b5', tris=1500, voxel=.0024, tint=(.66, .52, .56), density=1.25)
    def dau(P, n): c = lon(P, n); c = mix(c, '#5a3420', ss(P[:, 0], .096, .116)*.7); return over(c, KEM, ss(-np.abs(P[:, 0]-.112), -.010, -.004)*(P[:, 1] < .072)*.8)
    F.part('dau', field([ell((.086, .086, 0), .034, .035, .042), ell((.102, .070, 0), .022, .024, .026)], k=.02, disp=lambda P: .0018*nz3(P, 230, 4)), dau, 'dau', tris=900, voxel=.0023, tint=(.70, .55, .50), density=1.2)
    F.part('ham', field([cap((.114, .058, s*.008), (.126, .046, s*.002), .006, .004) for s in (1, -1)], k=.004), '#6a3c24', 'dau', tris=120, voxel=.0016, cull=False)
    for s, k in ((1, 'A'), (-1, 'B')):
        c = np.array([.092, .096, s*.032]); R = np.array([.021, .025, .017])
        def mat(P, n, c=c, R=R, s=s):
            q = ((P-c) @ rotm((s*-18, 0, 0)))/R; b = mix('#2a1a22', '#6a4038', ss(-n[:, 1], -.5, .6)*.8); g = lambda d, r: ss(q @ (np.array(d)/np.linalg.norm(d)), 1-r, 1-r*.45)
            b = over(b, '#a87860', g((-.4, -.5, s*.8), .10)*.6); b = over(b, '#ffffff', g((.45, .85, s*.55), .11)); return over(b, '#ffffff', g((-.35, .75, s*.75), .035)*.9)
        F.part('mat', field([ell(tuple(c), *R, (s*-18, 0, 0))]), mat, 'dau', tris=420, voxel=.0021, density=2.0, cull=False, occl=False)
        a, b, e = (.116, .102, s*.014), (.138, .122, s*.040), (.182, .112, s*.058)
        F.part('rau', field([ball(a, .0062), cap(a, b, .0040, .0044), cap(b, e, .0052, .0062)], k=.002), lambda P, n: mix('#4a2c22', '#8a5a38', ss(np.sin(P[:, 0]*900), .2, .9)*.5), 'rau'+k, tris=240, voxel=.0015, cull=False)
        # chân: đùi, ống, bàn; chân sau có giỏ phấn vàng
        for i, (p0, p1, p2, p3) in enumerate((((.040, .060, .022), (.070, .066, .056), (.092, .030, .078), (.112, .004, .088)), ((.014, .058, .024), (.018, .068, .070), (.010, .030, .100), (.014, .004, .122)), ((-.008, .058, .022), (-.040, .066, .062), (-.078, .034, .086), (-.106, .004, .094)))):
            q = [(x, y, s*z) for x, y, z in (p0, p1, p2, p3)]; w = 1.0 if i < 2 else 1.35
            F.part('chan', field([cap(q[0], q[1], .0082, .0072), cap(q[1], q[2], .0062, .0070*w), cap(q[2], q[3], .0050, .0036)], k=.003), lambda P, n: mix('#4a2c22', '#9a6034', ss(n[:, 1], -.2, .9)*.7), f'c{i+1}{k}', tris=260, voxel=.0019, cull=False)
            if i == 2: m = tuple(np.array(q[1])*.35+np.array(q[2])*.65+np.array([0, .003, s*.008])); F.part('phan', field([ell(m, .019, .015, .012, (0, s*28, 40))], disp=lambda P: .0014*nz3(P, 320, 6)), lambda P, n: mix('#f7a928', '#ffe46c', ss(n[:, 1]+nz3(P, 260, 2)*.5, -.4, .9)), f'c{i+1}{k}', tris=200, voxel=.0018, cull=False)
        # cánh: trước lớn, sau nhỏ, xòe chữ V về phía đuôi, thấy rõ bụng ở giữa
        for nm, o, ang, L, Wd, y in (('truoc', (.026, s*.026), 40, .178, .058, .126), ('sau', (.004, s*.028), 24, .120, .044, .121)):
            r = math.radians(ang); d = np.array([-math.cos(r), s*math.sin(r)]); e = np.array([math.sin(r), s*math.cos(r)])   # d = dọc cánh, e = ra mép trước
            def uv(P, o=o, d=d, e=e): Q = P[:, [0, 2]]-np.array(o); return Q @ d, Q @ e
            def shape(P, L=L, Wd=Wd, y=y, uv=uv): u, v = uv(P); t = np.clip(u/L, 0, 1); mui = np.sqrt(np.clip((1-t)*3.4, 0, 1)); hi = .010+.010*np.sin(t*math.pi); lo = -Wd*np.sqrt(np.clip(1-((t-.62)/.62)**2, 0, 1))*ss(t, -.05, .35)*mui; return np.maximum(np.maximum(np.maximum(v-hi*np.sqrt(np.clip((1-t)*8, 0, 1)), lo-v), np.maximum(-u, u-L))*.8, np.abs(P[:, 1]-y-.05*u*.5)-.0016)
            def mau(P, n, L=L, Wd=Wd, uv=uv):
                u, v = uv(P); t = u/L; c = mix('#d4ecf6', '#f6fcff', ss(-v/Wd, .0, .8)); vein = np.maximum.reduce([ss(-np.abs(v+Wd*a*ss(t, .05, .6)+Wd*b*np.sin(t*5)), -.0018, -.0006) for a, b in ((.10, .0), (.34, .05), (.62, .08))]+[ss(-np.abs(t-a-.10*v/Wd), -.010, -.003)*(v < 0) for a in (.42, .66)]); c = over(c, '#8a9cb0', vein*.75); return over(c, '#7a5a44', np.maximum(ss(v, .004, .012), ss(-u, -.016, -.004)))
            q0 = np.array([[o[0]+d[0]*u+e[0]*v, o[1]+d[1]*u+e[1]*v] for u in (0, L) for v in (.022, -Wd-.004)]); lo_, hi_ = q0.min(0)-.004, q0.max(0)+.004
            F.part('canh', field([sdf(shape)]), mau, 'canh'+k, tris=420 if nm == 'truoc' else 260, voxel=.0019, box=((lo_[0], y-.004, lo_[1]), (hi_[0], y+.012, hi_[1])), cull=False, occl=False, density=1.3)
# Bản đồ đồi hoa nhìn từ trên: tổ ong ở giữa, Mặt Trời ở rìa (phía trên), ba vườn hoa ba hướng, ba quãng xa. Mặt đĩa quay về +z
C0 = (0, .17, 0); R0 = .150
def vt(goc, r): a = math.radians(goc); return (math.sin(a)*r, .17+math.cos(a)*r, 0)
VUON = dict(trang=(0, .078, '#fffaf0', '#ffd45a'), hong=(60, .112, '#f278a8', '#ffe08a'), vang=(-75, .062, '#ffc42e', '#d8742c'))
JM = dict(root=(None, O), nang=('root', C0), **{'v'+k: ('root', vt(g, r)) for k, (g, r, a, b) in VUON.items()})
@A('bando', JM, tall=.36, reach=.19, elev=6, azim=-14)
def f(F):
    F.part('dia', field([cyl((0, .17, -.012), (0, .17, .0), R0+.012)]), lambda P, n: mix('#c08a4c', '#e8bc78', ss(n[:, 2], 0, 1)), 'root', tris=300, voxel=.0034, cull=False)
    def doi(P, n):
        x, y = P[:, 0], P[:, 1]-.17; h = nz3(np.stack([x*1.0, y, x*0], 1), 15, 5, 2); c = mix('#6cb85c', '#a4d868', ss(h, -.5, .6)); c = over(c, '#4c9c5c', ss(-np.abs(((h*3.2) % 1)-.5), -.05, -.01)*.5)
        s = -np.abs(y+.045+.022*np.sin(x*46)); c = over(c, '#5cb4d8', ss(s, -.0075, -.0055)); c = over(c, '#bfe6f4', ss(s, -.0022, -.0010)*.8); r = np.hypot(x, y); return over(c, '#f4e2b4', ss(-np.abs(r-.020), -.004, -.002))
    F.part('doi', field([cyl((0, .17, -.002), (0, .17, .005), R0)], disp=lambda P: .0022*nz3(P*np.array([1, 1, 0]), 30, 5)*(P[:, 2] > .002)), doi, 'root', tris=900, voxel=.0030, cull=False, density=1.7)
    rs = np.random.RandomState(4)      # cây trên đồi
    for k in range(17):
        a, r = rs.uniform(0, 360), rs.uniform(.05, .140); p = np.array(vt(a, r))
        if any(np.hypot(*(p[:2]-np.array(vt(g, q))[:2])) < .034 for g, q, _, _ in VUON.values()) or abs(p[0]) < .016 and p[1] > .17 or abs(p[1]-.17+.045+.022*math.sin(p[0]*46)) < .014 or abs(math.degrees(math.atan2(p[0], p[1]-.17))-60) < 11 and r < .12: continue
        F.part('cay', field([ball((p[0], p[1], .012), .0085), ball((p[0]+.005, p[1]+.005, .010), .0065)], k=.004), lambda P, n: mix('#2f7c5c', '#74c068', ss(n[:, 1]+n[:, 2]*.4, -.4, 1)), 'root', tris=130, voxel=.0022, cull=False, occl=False)
    F.part('to', field([box((0, .166, .011), .0105, .0075, .008, .001)]), '#3c80a6', 'root', tris=60, voxel=.0016, cull=False); F.part('to', field([box((0, .1755, .012), .0125, .0028, .0095, .001)]), '#fff4dc', 'root', tris=60, voxel=.0014, cull=False); F.part('to', field([box((0, .1625, .0195), .005, .0012, .001, .0004)]), '#4a2c22', 'root', tris=40, voxel=.0009, cull=False)
    for k, (g, r, a, b) in VUON.items():
        p = np.array(vt(g, r)); F.part('nen', field([ell((p[0], p[1], .005), .024, .021, .004)]), '#58a850', 'v'+k, tris=160, voxel=.0022, cull=False)
        for i in range(7):
            q = p+np.array([math.cos(i*1.047)*.0135, math.sin(i*1.047)*.0125, .010]) if i else p+np.array([0, 0, .012]); L = [ell(tuple(q+np.array([math.cos(t)*.0036, math.sin(t)*.0036, 0])), .0031, .0031, .0022) for t in np.linspace(0, PI2, 6)[:-1]]
            F.part('hoa', field(L, k=.001), (lambda P, n, a=a, b=b, q=q: over(np.tile(hexrgb(a), (len(P), 1)), b, ss(-np.hypot(P[:, 0]-q[0], P[:, 1]-q[1]), -.0030, -.0018))), 'v'+k, tris=130, voxel=.0012, cull=False, occl=False, density=1.4)
    m = (0, .17+R0+.004, .010); F.part('mt', field([ell(m, .019, .019, .010)]), lambda P, n: mix('#ffb52e', '#ffe66a', ss(n[:, 1]*.6+n[:, 2]*.6, -.2, 1)), 'nang', tris=260, voxel=.0022, cull=False)
    F.part('tia', field([cap((m[0]+math.cos(a)*.022, m[1]+math.sin(a)*.022, .008), (m[0]+math.cos(a)*.031, m[1]+math.sin(a)*.031, .008), .0042, .0022) for a in np.linspace(0, PI2, 11)[:-1]]), '#ff9a2c', 'nang', tris=500, voxel=.0018, cull=False)
A.jobs.append(('onglung', *A.jobs[0][1:5], 88, -90, 86, A.jobs[0][8]))   # chỉ để chụp cho Bảng Tin
A.run()
