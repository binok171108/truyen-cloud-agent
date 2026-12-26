import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
import beast
_sn = beast.snapshot
def _views(p, o, **k): _sn(p, o, **k); [_sn(p.replace('_shots/', '_shots/v_').replace('.png', f'_{i}.png'), o, size=420, elev=e, azim=z) for i, (e, z) in enumerate(((8, 0), (12, 40), (8, 80), (55, 10)))]
if 'VIEWS' in __import__('os').environ: beast.snapshot = _views
A = Beasts('/home/user/book/ch20')
# Thú mỏ vịt (Ornithorhynchus anatinus): thân dẹt, mỏ MỀM xám đen rộng bản, đuôi bẹt có lông, chân trước màng rộng, chân sau màng một phần, không có vành tai.
NAU, NAU2, TOI, KEM = '#7d4c32', '#b47a4e', '#4a2c24', '#f0d6ac'
MO, MO2, MOD = '#474a5a', '#6e7286', '#2e303e'
EY, ER, TA, MU = (.0845, .0712, .0212), .0066, (.0690, .0672, .0248), (.1470, .0530, .0072)
DZ = (.0040, .0088, .0136, .0184)
def joints(big):
    J = dict(root=(None, (0, 0, 0)), than=('root', (0, .050, 0)), nguc=('than', (.030, .050, 0)), mong=('than', (-.030, .050, 0)), dau=('nguc', (.066, .054, 0)), ham=('dau', (.094, .0455, 0)), duoi1=('mong', (-.078, .046, 0)), duoi2=('duoi1', (-.112, .044, 0)))
    for q, s in (('A', 1), ('B', -1)):
        J['vai'+q] = ('nguc', (.044, .040, s*.030)); J['ban'+q] = ('vai'+q, (.050, .027, s*.047)); J['hong'+q] = ('mong', (-.056, .038, s*.030)); J['mi'+q] = ('dau', (EY[0], EY[1], s*EY[2]))
        if big: J['tai'+q] = ('dau', (TA[0], TA[1]-.001, s*(TA[2]-.004))); J['mui'+q] = ('dau', (MU[0], MU[1]-.003, s*MU[2])); J['d'+q] = ('dau', (.126, .0470, s*.011))
    return J
def long_(sd=2, bung=1.0):
    q = np.array((.32, 1, 1))
    def c(P, n):
        a = nz3(P*q, 170, sd, 2); b = nz3(P*q, 460, sd+5); k = mix(NAU, NAU2, ss(a+.5*b, -.15, .85)*.85); k = mix(k, TOI, ss(-a+.4*b, .10, .85)*.55); k = mix(k, TOI, ss(n[:, 1], .55, 1.0)*.28)
        return over(k, mix(KEM, '#dcae7c', ss(a, -.2, .8)*.5), ss(-n[:, 1]+.22*nz3(P, 60, 4), .30, .72)*.92*bung)
    return c
def quat(p0, U, V, R, w, th=.0015, toes=5):   # bàn chân có màng: hình quạt mỏng, các ngón nổi gân
    p0 = np.array(p0, float); U = np.array(U, float); U /= np.linalg.norm(U); V = np.array(V, float); V -= U*(V@U); V /= np.linalg.norm(V); N_ = np.cross(U, V)
    def co(P): D = P-p0; a, b, c = D@U, D@V, D@N_; return np.hypot(a, b), np.arctan2(b, a+.004), c
    def f(P):
        r, t, c = co(P); rid = np.cos(t/w*(toes-1)/2*math.pi*2)*.5+.5; T_ = th*(1-.25*r/R)+.0014*rid*ss(-np.abs(t), -w*1.1, -w)
        return np.maximum.reduce([r-R*(.90+.10*rid), (np.abs(t)-w*1.06)*np.maximum(r, .004), np.abs(c)-T_])*.8
    tips = [p0+(U*math.cos(t)+V*math.sin(t))*R for t in np.linspace(-w, w, toes)]; return f, co, tips, U, V
def con(F, big=False):
    fl = long_(); vx = .0021; T = 1.15 if big else 1.0; xu = lambda P: .0016*(ss(nz3(P*np.array([.4, 1, 1]), 120, 3), -.4, .7)-.4)
    F.part('than', field([ell((.006, .0505, 0), .062, .0305, .0400), ell((-.044, .0490, 0), .046, .0285, .0375), ell((.050, .0530, 0), .036, .0255, .0305), ell((-.080, .0470, 0), .022, .0165, .0265)], k=.026, disp=xu), fl, None, tris=int(1700*T), voxel=vx, density=1.3, weights=chain(['dau', 'nguc', 'than', 'mong', 'duoi1'], 0, [.080, .034, .004, -.036, -.090]))
    C = np.array([.082, .058, 0])
    def md(P, n):
        c = fl(P, n); d = P-C; s = np.abs(P[:, 2]); c = over(c, KEM, ss(-np.hypot((P[:, 0]-EY[0]-.0065)/.0068, (P[:, 1]-EY[1]+.0085)/.0052), -1.05, -.65)*ss(s, .012, .016)*.85)   # đốm lông sáng cạnh mắt
        g = np.hypot((P[:, 0]-TA[0])/.0062, (P[:, 1]-TA[1])/.0030+(P[:, 0]-TA[0])*-55); c = over(c, '#2a1a1c', ss(-g, -1.0, -.72)*ss(s, .014, .018)); return c
    F.part('dau', field([ell((.080, .0585, 0), .0275, .0235, .0270), ell((.094, .0555, 0), .0150, .0155, .0215)], k=.012, disp=lambda P: .0011*(ss(nz3(P*np.array([.5, 1, 1]), 140, 6), -.4, .7)-.4)), md, 'dau', tris=int(1000*T), voxel=.0018, density=2.0)
    top = field([ell((.1290, .0480, 0), .0300, .0062, .0268), ell((.1080, .0505, 0), .0200, .0085, .0218), ell((.0970, .0590, 0), .0052, .0120, .0205, (0, 0, 18)), ell((.1290, .0466, 0), .0322, .0032, .0292)], k=.007)
    def cm(P, n):
        a = nz3(P, 90, 3); c = mix(MO, MO2, ss(n[:, 1]*.6+n[:, 0]*.3+.35*a, .0, 1.1)); c = mix(c, '#8d90a2', ss(np.abs(P[:, 2]), .0215, .0285)*.45*ss(P[:, 0], .108, .125)); r = np.abs(P[:, 2]); k = np.round((r-.0040)/.0048); dz = r-.0040-.0048*k; dx = (P[:, 0]-.103+.0011*(k % 2)) % .0044-.0022
        c = over(c, '#a4a8bc', ss(-np.hypot(dx, dz), -.00105, -.0006)*ss(n[:, 1], .3, .6)*(P[:, 0] > .103)*(P[:, 0] < .1535)*(k < 5)*.75); c = over(c, '#8a8ea4', ss(nz3(P, 720, 9), .52, .72)*.35); c = mix(c, '#b49a9c', ss(-n[:, 1], .3, .9)*.5)
        return over(c, '#14141c', ss(-np.hypot((P[:, 0]-MU[0])/.0030, (r-MU[2])/.0019), -1.05, -.75)*ss(n[:, 1], .0, .3))
    F.part('mo', top, cm, 'dau', tris=int(1000*T), voxel=.0015, density=2.4, cull=False)
    F.part('ham', field([ell((.1180, .0415, 0), .0290, .0040, .0205), ell((.098, .0435, 0), .012, .0055, .016)], k=.006), lambda P, n: mix(mix('#c49a9a', '#8a7c88', ss(np.abs(P[:, 2]), .010, .020)), '#5c5460', ss(nz3(P, 380, 5), .25, .6)*.5), 'ham', tris=360, voxel=.0015, density=1.0, cull=False)
    duo = field([ell((-.1180, .0440, 0), .0450, .0088, .0290), ell((-.0860, .0470, 0), .0220, .0150, .0245)], k=.014, disp=lambda P: .0011*(ss(nz3(P*np.array([.3, 1, 1.2]), 150, 8), -.4, .7)-.4))
    F.part('duoi', duo, lambda P, n: over(mix(mix(TOI, NAU, ss(nz3(P*np.array([.25, 1, 1]), 240, 4), -.5, .7)), NAU2, ss(nz3(P*np.array([.25, 1, 1]), 380, 6), .35, .9)*.45), '#caa078', ss(-n[:, 1], .4, .8)*.6), None, tris=int(620*T), voxel=.0019, density=1.2, weights=chain(['mong', 'duoi1', 'duoi2'], 0, [-.066, -.082, -.118]))
    for s in (1, -1):
        q = 'A' if s > 0 else 'B'; e = (EY[0], EY[1], s*EY[2]); eye3(F, e, ER, 'dau', '#4a2a20', s, look=(.5, .2), tris=250)
        F.part('nham', field([ell(e, ER*1.13, ER*1.13, ER*1.03)]), lambda P, n: over(mix(NAU, NAU2, ss(nz3(P, 260), -.3, .7)*.5), '#2a1a1c', ss(-np.abs(P[:, 1]-EY[1]+.0016-55*(P[:, 0]-EY[0])**2), -.00095, -.0005)), 'mi'+q, tris=170, voxel=.00115, cull=False, occl=False)
        S = np.array([.044, .040, s*.030]); H = np.array([-.056, .038, s*.030]); B1 = np.array([.050, .027, s*.047]); B2 = np.array([-.067, .021, s*.045])
        F.part('tay', field([ell(tuple(S), .019, .016, .012), cap(tuple(S), tuple(B1), .0125, .0088)], k=.008), long_(9, .3), 'vai'+q, tris=300, voxel=.0019, density=1.0)
        for nm, p0, U, V, R, w, jn, t in (('banT', B1, (.10, -.50, s*.86), (.93, -.28, 0), .0400, 1.06, 'ban'+q, 560), ('banS', B2, (-.62, -.38, s*.68), (-.5, .2, -s*.8), .0265, .72, 'hong'+q, 360)):
            f, co, tips, U_, V_ = quat(p0, U, V, R, w)
            def cw(P, n, co=co, w=w, R=R): r, a, c = co(P); rid = np.cos(a/w*2*math.pi*2)*.5+.5; k = mix('#4a3a42', '#8c7078', ss(rid, .55, .95)*.8); return mix(k, TOI, ss(-r, -R*.36, -R*.16))
            F.part(nm, f, cw, jn, tris=t, voxel=.00135, density=1.1, cull=False, box=(tuple(np.array(p0)-R*1.2), tuple(np.array(p0)+R*1.2)))
            F.part('mong_', field([cap(tuple(tp-U_*.004), tuple(tp+(tp-p0)/R*.0042), .0019, .0009) for tp in tips]), '#e8dcc4', jn, tris=130, voxel=.0010, density=.6, cull=False, occl=False)
        F.part('dui', field([ell(tuple(H), .021, .017, .012), cap(tuple(H), tuple(B2), .0125, .0085)], k=.008), long_(9, .3), 'hong'+q, tris=280, voxel=.0019, density=1.0)
        if big:
            F.part('tai', field([ell((TA[0], TA[1], s*(TA[2]-.0020)), .0088, .0060, .0032, (0, 0, 24))]), lambda P, n: over(long_(5, 0)(P, n), TOI, ss(-np.abs(P[:, 1]-TA[1]-.45*(P[:, 0]-TA[0])), -.0009, -.0004)*.9), 'tai'+q, tris=150, voxel=.0012, cull=False, occl=False)
            F.part('mui', field([ell((MU[0], MU[1]+.0002, s*MU[2]), .0042, .0016, .0031)]), lambda P, n: over(mix(MO, MO2, .55), MOD, ss(-np.abs(P[:, 2]-s*MU[2]), -.0006, -.0002)), 'mui'+q, tris=110, voxel=.0008, cull=False, occl=False)
            ys = np.linspace(.0460, .0640, 90); D_ = []
            for i, z in enumerate(DZ):
                for x in np.arange(.106+.0025*(i % 2), .1535-.0055*(i == 3)-.002*(i == 2), .0058):
                    v = top(np.stack([np.full(90, x), ys, np.full(90, s*z)], 1)); k = np.where(v < 0)[0]
                    if len(k) and not (abs(x-MU[0]) < .0045 and abs(z-MU[2]) < .003): D_.append(ell((x, ys[k[-1]]+.0004, s*z), .00165, .0013, .00165))
            F.part('cham', field(D_), lambda P, n: mix('#ffd43c', '#fffbd0', ss(n[:, 1], .1, .9)), 'd'+q, tris=780, voxel=.00068, density=.5, cull=False, occl=False)
@A('mv', joints(False), tall=.12, reach=.18, azim=-20, elev=14, q=76)
def f(F): con(F)
@A('mvto', joints(True), tall=.12, reach=.18, azim=24, elev=24, q=64)
def f(F): con(F, True)
A.run()
