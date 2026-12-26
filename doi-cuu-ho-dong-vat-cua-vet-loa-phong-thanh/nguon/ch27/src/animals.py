import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch27')
# Hải âu lớn (Diomedea exulans): thân trắng, đầu cánh và mép sau cánh đen, mỏ hồng to chóp khoằm có hai ống mũi, chân ba ngón có màng
WH, W1, GR, BK, PK, FE = '#fffdf8', '#dfe4ec', '#aeb8c8', '#2c2a38', '#ffb4a0', '#f4b8b4'
YV = .134; Z0, Z1, ZK, ZC = .018, .402, .140, .262      # vai, đầu cánh, khuỷu, cổ cánh
def trang(P, n, scale=84, dirv=(-1, -.08, 0)): c = plume(P, WH, W1, scale, dirv=dirv, amt=.55, hi=.25); return mix(c, '#c4d0e4', ss(-n[:, 1], .1, 1)*.42)
def dau(F, H, bone, s, ham):   # đầu tròn, mỏ dài khoằm, hai ống mũi hai bên
    hx, hy = H
    def col(P, n): x, y = P[:, 0]-hx, P[:, 1]-hy; c = trang(P, n, 130, (-1, -.2, 0)); return over(c, '#9aa4b8', soft(np.hypot((x-.014*s)*1.0, (y-.0085*s)*1.9)-.0098*s, .003)*.55)
    F.part('dau', field([ell((hx, hy, 0), .0290*s, .0235*s, .0220*s), ell((hx+.014*s, hy-.003*s, 0), .0180*s, .0160*s, .0155*s)], k=.012*s), col, bone, tris=1100, voxel=.0017*s, density=1.4)
    cut = lambda P: hy-.0085*s-.05*(P[:, 0]-hx-.02*s)
    def mo(P, n): c = mix(PK, '#ffe0cc', ss(n[:, 1], .1, 1)*.7); c = over(c, '#ffe6a8', ss(P[:, 0], hx+.078*s, hx+.086*s)); return over(c, '#d97a78', ss(-np.abs((P[:, 1]-hy+.001*s)+.06*(P[:, 0]-hx)), -.0009*s, -.0002*s)*(P[:, 0] < hx+.072*s)*.6)
    F.part('mo', field([cap((hx+.024*s, hy-.0020*s, 0), (hx+.062*s, hy-.0050*s, 0), .0128*s, .0082*s), ell((hx+.078*s, hy-.0050*s, 0), .0145*s, .0098*s, .0078*s), cap((hx+.084*s, hy-.0060*s, 0), (hx+.0895*s, hy-.0180*s, 0), .0064*s, .0026*s)], k=.008*s, clip=lambda P: np.where(P[:, 0] < hx+.080*s, cut(P)-P[:, 1], -1)), mo, bone, tris=620, voxel=.0014*s, density=1.4)
    F.part('hamduoi', field([cap((hx+.022*s, hy-.0125*s, 0), (hx+.074*s, hy-.0140*s, 0), .0082*s, .0052*s)], k=.002, clip=lambda P: P[:, 1]-cut(P)), lambda P, n: mix('#f59a90', '#ffc4b4', ss(n[:, 2], -1, 1)*.4), ham, tris=220, voxel=.0014*s, cull=False)
    for q in (1, -1):
        F.part('ongmui', field([cap((hx+.036*s, hy+.0035*s, q*.0085*s), (hx+.049*s, hy+.0028*s, q*.0082*s), .0036*s, .0032*s)]), lambda P, n: over(mix(PK, '#ffe6d8', ss(n[:, 1], 0, 1)), '#a85860', ss(P[:, 0], hx+.0505*s, hx+.0515*s)), bone, tris=110, voxel=.0009*s, cull=False)
        eye3(F, (hx+.0125*s, hy+.0065*s, q*.0186*s), .0072*s, bone, '#4a3024', q, ring='#7c86a0', look=(.3, .2), tris=220)
def chan(F, s, a, b, x=-.012):
    L = s*.021
    F.part('chan', field([cap((x, .088, L), (x+.002, .046, L), .0105, .0056), cap((x+.002, .046, L), (x-.003, .010, L), .0056, .0050)], k=.004), lambda P, n: mix(FE, '#ffe2d8', ss(n[:, 2]*s, .1, 1)*.5), a, tris=240, voxel=.0018, cull=False)
    F.part('ban', field([cap((x-.003, .008, L), (x+.040-abs(k)*.004, .0045, L+k*.019), .0050, .0032) for k in (-1, 0, 1)] + [ell((x+.017, .0038, L), .021, .0028, .0155)], k=.004), lambda P, n: mix('#e8a0a4', '#ffd4cc', ss(n[:, 1], .1, 1)*.6), b, tris=300, voxel=.0017, cull=False)
def than(F, pts, bone, y0): F.part('than', field(pts, k=.03), lambda P, n: trang(P, n), bone, tris=1500, voxel=.0024)
LEAD = lambda q: .030+.014*np.sin(np.clip(q/.62, 0, 1)*math.pi*.62)-.082*np.clip((q-.60)/.40, 0, 1)**1.6      # mép trước: hơi đưa ra ở cổ cánh, rồi vuốt về sau
CH = lambda q: .066-.008*np.clip(q/.5, 0, 1)-.040*np.clip((q-.5)/.5, 0, 1)**1.5
YW = lambda q: YV+.016*np.sin(np.clip(q, 0, 1)*2.5)-.010*q**2
def canh(s):
    def g(P):
        z = s*P[:, 2]; q = np.clip((z-Z0)/(Z1-Z0), 0, 1); f = np.abs(((q*25) % 1)-.5)*2; ld = LEAD(q); w = CH(q)*np.sqrt(np.clip(1-np.clip((q-.88)/.12, 0, 1)**2*.95, .02, 1)); tr = ld-w+.0045*f**2.2
        th = .0032+.0062*np.clip(1-(ld-P[:, 0])/.030, 0, 1)*np.clip(1.15-q, 0, 1); return np.maximum(np.maximum(np.maximum(P[:, 0]-ld, tr-P[:, 0]), np.maximum(Z0-.006-z, z-Z1))*.75, np.abs(P[:, 1]-YW(q)+.05*(P[:, 0]-ld+.03))-th)
    return g
def maucanh(s):
    def c(P, n):
        z = s*P[:, 2]; q = np.clip((z-Z0)/(Z1-Z0), 0, 1); d = (LEAD(q)-P[:, 0])/CH(q); top = n[:, 1] > -.1; k = plume(P, WH, '#ccd4e0', 70, dirv=(-1, 0, .15*s), amt=.6, hi=.4)
        k = over(k, '#8c96aa', ss(nz3(P, 150, 5), .25, .7)*ss(q, .10, .5)*ss(d, .25, .5)*.45)      # vân xám li ti trên lưng cánh
        f = np.abs(((q*25) % 1)-.5)*2; den = mix(BK, '#55566c', f**2*.7); den = over(den, '#c8ccdc', ss(f, .93, .995)*.35)
        m = np.maximum(ss(d+.03*np.sin(q*157), .70, .76)*ss(q, .02, .10), ss(q+.22*d+.012*np.sin(d*40), .80, .84)); m = np.maximum(m, ss(q, .50, .62)*ss(d, .52, .60)*.9); up = k*(1-m[:, None])+den*m[:, None]
        mu = np.maximum(ss(d, .86, .90), ss(q+.10*d, .90, .93)); un = mix('#f4f6fa', '#c4cee0', ss(d, .3, .9)*.6); un = un*(1-mu[:, None])+hexrgb('#3c3a4c')*mu[:, None]; return np.where(top[:, None], up, un)
    return c
J = dict(root=(None, (0, 0, 0)), than=('root', (0, .120, 0)), co=('than', (.056, .130, 0)), dau=('co', (.098, .142, 0)), ham=('dau', (.128, .134, 0)), duoi=('than', (-.090, .124, 0)),
    vaiA=('than', (.006, YV, .024)), khA=('vaiA', (.010, YV+.006, ZK)), coA=('khA', (.016, YV+.008, ZC)), vaiB=('than', (.006, YV, -.024)), khB=('vaiB', (.010, YV+.006, -ZK)), coB=('khB', (.016, YV+.008, -ZC)),
    chanA=('than', (-.012, .086, .021)), banA=('chanA', (-.015, .010, .021)), chanB=('than', (-.012, .086, -.021)), banB=('chanB', (-.015, .010, -.021)))
@A('haiau', J, tall=.26, reach=.42, elev=48, azim=62)
def f(F):
    than(F, [ell((-.014, .118, 0), .092, .040, .040, (0, 0, 2)), ell((.040, .120, 0), .042, .036, .035), ell((-.084, .123, 0), .040, .017, .022)], 'than', .118)
    F.part('co', field([cap((.044, .124, 0), (.078, .134, 0), .0300, .0225), cap((.078, .134, 0), (.108, .1435, 0), .0225, .0200)], k=.02), lambda P, n: trang(P, n, 110, (-1, -.2, 0)), 'co', tris=700, voxel=.0020, weights=chain(['than', 'co', 'dau'], 0, [.034, .060, .100]))
    dau(F, (.118, .1455), 'dau', 1.0, 'ham')
    F.part('duoi', field([sdf(lambda P: np.maximum(np.maximum(np.abs(P[:, 1]-.125)-.0032, (np.abs(P[:, 2])-(.018+(-.100-P[:, 0])*.50))*.85), np.maximum((-.146-P[:, 0]+7.0*P[:, 2]**2), P[:, 0]+.090)))]), lambda P, n: over(mix(WH, '#c8d0de', ss(np.abs(((np.arctan2(P[:, 2], -.06-P[:, 0])*9) % 1)-.5), .3, .5)*.7), BK, ss(-P[:, 0]-7.0*P[:, 2]**2, .132, .137)*.8), 'duoi', tris=320, voxel=.0020, box=((-.155, .112, -.06), (-.085, .138, .06)), cull=False, occl=False)
    for s, v, k, t, a, b in ((1, 'vaiA', 'khA', 'coA', 'chanA', 'banA'), (-1, 'vaiB', 'khB', 'coB', 'chanB', 'banB')):
        def wt(P, v=v, k=k, t=t, s=s): z = s*P[:, 2]; p, q = ss(z, ZK-.020, ZK+.020), ss(z, ZC-.018, ZC+.018); return {v: 1-p, k: p*(1-q), t: p*q}
        F.part('canh', field([sdf(canh(s))]), maucanh(s), v, tris=1500, voxel=.0024, density=1.15, box=((-.085, .105, min(s*.010, s*.408)), (.062, .170, max(s*.010, s*.408))), cull=False, occl=False, weights=wt)
        chan(F, s, a, b)
JN = dict(root=(None, (0, 0, 0)), than=('root', (0, .040, 0)), co1=('than', (.056, .070, 0)), co2=('co1', (.078, .105, 0)), dau=('co2', (.086, .140, 0)), ham=('dau', (.114, .138, 0)), mi=('dau', (.110, .154, 0)))
@A('haiaungoi', JN, tall=.22, reach=.20, elev=10, azim=-28)
def f(F):   # đang ngồi ấp, cánh gập gọn sát mình
    than(F, [ell((-.010, .044, 0), .094, .046, .050, (0, 0, 4)), ell((.046, .054, 0), .042, .042, .040), ell((-.088, .052, 0), .036, .018, .024)], 'than', .05)
    for s in (1, -1):
        def cx(P, n, s=s):
            d = P[:, 0]; k = plume(P, WH, '#c4cedc', 66, dirv=(-1, .06, 0), amt=.65, hi=.4); low = (P[:, 1]-(.052+(-d-.02)*.10)); m = np.maximum(ss(-d+.006*np.sin(P[:, 1]*400), .070, .080), ss(-low, .004, .010)*ss(-d, -.006, .02)); f = np.abs(((P[:, 1]*170+d*50) % 1)-.5); return k*(1-m[:, None])+mix(BK, '#6a6c84', ss(f, .34, .5)*.6)*m[:, None]
        F.part('canh', field([ell((-.002, .062, s*.036), .066, .030, .018, (0, s*-5, 3)), ell((-.070, .066, s*.026), .050, .016, .011, (0, s*-9, 5)), ell((-.114, .071, s*.012), .036, .0080, .0070, (0, s*-6, 5))], k=.014), cx, 'than', tris=760, voxel=.0020, cull=False)
    F.part('co', field([cap((.048, .058, 0), (.074, .092, 0), .0350, .0250), cap((.074, .092, 0), (.090, .148, 0), .0250, .0205)], k=.02), lambda P, n: trang(P, n, 110, (-.3, -1, 0)), 'co1', tris=900, voxel=.0020, weights=chain(['than', 'co1', 'co2', 'dau'], 1, [.050, .074, .105, .142]))
    dau(F, (.098, .1535), 'dau', 1.0, 'ham')
    F.part('duoi', field([ell((-.108, .052, 0), .030, .0055, .020, (0, 0, -4))]), lambda P, n: over(trang(P, n), BK, ss(-P[:, 0], .122, .128)*.8), 'than', tris=160, voxel=.0020, cull=False)
JC = dict(root=(None, (0, 0, 0)), than=('root', (0, .030, 0)), dau=('than', (.030, .080, 0)), ham=('dau', (.058, .092, 0)))
@A('non', JC, tall=.15, reach=.12, tex=512, elev=8, azim=-28)
def f(F):   # chim non phủ lông tơ trắng xám
    F.part('than', field([ell((-.008, .042, 0), .058, .044, .050), ell((.018, .066, 0), .034, .034, .034)], k=.02, disp=lambda P: .0022*nz3(P, 85, 3)), fur('#f4f4f6', '#a8b0c0', 170, dirv=(1, .4, 1), amt=.7), 'than', tris=1000, voxel=.0022)
    F.part('dau', field([ell((.034, .096, 0), .030, .027, .027)], disp=lambda P: .0015*nz3(P, 95, 4)), fur('#fafafa', '#b4bccc', 190, dirv=(1, .4, 1), amt=.6), 'dau', tris=700, voxel=.0018)
    F.part('mo', field([cap((.058, .092, 0), (.092, .088, 0), .0098, .0066), cap((.092, .088, 0), (.096, .080, 0), .0052, .0026)], k=.005), lambda P, n: mix('#c8a0a4', '#f0d0cc', ss(n[:, 1], 0, 1)), 'dau', tris=300, voxel=.0014)
    for q in (1, -1): eye3(F, (.048, .101, q*.0222), .0072, 'dau', '#3a2a24', q, look=(.3, .2), tris=200)
A.run()
