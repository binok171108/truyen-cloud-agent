import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch33')
# Thạch sùng: thân hơi dẹt, da mịn, đuôi gốc có vòng gai nhỏ, con ngươi dọc, không mí; bụng trắng. Đầu nhìn về +x, bàn chân ở y = 0
S_ = {'A': 1, 'B': -1, 'C': 1, 'D': -1}
J = dict(root=(None, (0, 0, 0)), than=('root', (0, .020, 0)), dau=('than', (.064, .021, 0)), ham=('dau', (.080, .016, 0)), duoi1=('than', (-.058, .019, 0)), duoi2=('duoi1', (-.092, .015, 0)), duoi3=('duoi2', (-.126, .011, 0)), cA=('than', (.048, .017, .016)), cB=('than', (.048, .017, -.016)), cC=('than', (-.044, .017, .015)), cD=('than', (-.044, .017, -.015)))
NEN, DAM, SANG, BUNG = '#c9a894', '#8a6a70', '#ecd4bc', '#fff4e6'
def da(P, n, vach=True):   # da lốm đốm nâu xám, bụng trắng
    c = mix(NEN, DAM, ss(nz3(P, 58, 3, 2), .05, .55)*.75); c = mix(c, SANG, ss(nz3(P, 95, 8), .30, .62)*.65)
    if vach: x = P[:, 0]; c = over(c, DAM, ss(np.sin(x*170+np.sin(P[:, 2]*120)*.8), .62, .92)*ss(n[:, 1], .1, .5)*.62)
    c = over(c, '#ffffff', ss(np.sin(P[:, 0]*1900)*np.sin(P[:, 2]*1900+P[:, 1]*900), .3, .9)*.12); return mix(c, BUNG, ss(-n[:, 1], .05, .45)*.95)
@A('thachsung', J, tall=.06, reach=.205, elev=48, azim=-28)
def f(F):
    T = dict(tint=(.66, .56, .62))
    F.part('than', field([ell((.004, .0205, 0), .062, .0150, .0250), ell((.052, .0205, 0), .026, .0125, .0190), ell((-.048, .0190, 0), .026, .0120, .0180), ell((-.006, .0170, 0), .044, .0120, .0275)], k=.012), da, 'than', tris=1100, voxel=.0018, **T)
    def dau(P, n):
        c = da(P, n, False); x, y, z = P[:, 0], P[:, 1], np.abs(P[:, 2]); c = over(c, DAM, soft(np.abs(y-.0225-(x-.09)*.05)-.0018, .0012)*ss(z, .011, .014)*.8*(x < .092)); c = over(c, '#5c3c48', soft(np.abs(y-.0140-.0016*np.sin((x-.08)*70))-.0007, .0005)*(x > .082)); return over(c, '#4a303c', soft(np.hypot(np.hypot(x-.1275, y-.0195), z-.0055)-.0014, .0006))
    F.part('dau', field([ell((.086, .0205, 0), .0270, .0130, .0225), ell((.112, .0185, 0), .0215, .0098, .0148), (ell((.093, .0260, .0125), .0125, .0085, .0095), .006), (ell((.093, .0260, -.0125), .0125, .0085, .0095), .006)], k=.012, clip=lambda P: .0118-P[:, 1]), dau, 'dau', tris=1300, voxel=.0015, density=1.7, **T)
    F.part('ham', field([ell((.090, .0125, 0), .0255, .0055, .0180), ell((.112, .0125, 0), .0190, .0046, .0130)], k=.008), lambda P, n: mix('#f28a90', BUNG, ss(-n[:, 1], -.35, .1)), 'ham', tris=420, voxel=.0015, cull=False, **T)
    for s in (1, -1):   # mắt to, con ngươi dọc, viền vàng, nhìn được từ trên lưng
        c0 = np.array([.0950, .0290, s*.0148]); d = np.array([.30, .72, s*.62]); d /= np.linalg.norm(d); e1 = np.cross([0, 0, 1.], d); e1 = np.cross(d, np.cross([1., 0, 0], d)); e1 /= np.linalg.norm(e1); e2_ = np.cross(d, e1)
        def mat(P, n, c0=c0, d=d, e1=e1, e2_=e2_):
            q = (P-c0)/.0088; a, b, h = q@e1, q@e2_, q@d; k = np.tile(hexrgb('#3a2830'), (len(P), 1)); r = np.hypot(a, b); k = over(k, '#f2c65c', ss(-r, -.90, -.80)*(h > 0)); k = over(k, '#b8743c', ss(-r, -.90, -.80)*ss(r, .5, .85)*(h > 0)*.6); k = over(k, '#1c1218', soft(np.hypot(a/.36, b/.80)-1, .12)*(h > 0)); k = over(k, '#ffffff', soft(np.hypot(a-.34, b-.30*np.sign(d[2]))-.22, .06)*(h > 0)); return over(k, '#ffffff', soft(np.hypot(a+.36, b+.32*np.sign(d[2]))-.11, .05)*(h > 0)*.9)
        F.part('mat', field([ell(tuple(c0), .0088, .0086, .0086)]), mat, 'dau', tris=300, voxel=.0011, density=2.4, cull=False, occl=False)
    dt = curve([(-.050, .0190, 0), (-.075, .0175, 0), (-.100, .0145, 0), (-.130, .0110, 0), (-.160, .0075, 0), (-.190, .0045, 0)], 4); m = len(dt); rr = [.0125*(1-i/(m-1))**.8+.0016 for i in range(m)]
    def duoi(P, n): c = da(P, n, False); x = P[:, 0]; return mix(over(c, DAM, ss(np.sin(x*260), .25, .7)*.65), BUNG, ss(-n[:, 1], .15, .6)*.9)
    F.part('duoi', field([cap(dt[i], dt[i+1], rr[i], rr[i+1]) for i in range(m-1)], k=.002), duoi, tris=800, voxel=.0016, cull=False, weights=chain(['than', 'duoi1', 'duoi2', 'duoi3'], 0, [-.040, -.058, -.092, -.126]), **T)
    for b, xs in (('duoi1', (-.070, -.082)), ('duoi2', (-.095, -.108, -.120))):   # vòng gai nhỏ gốc đuôi
        F.part('gai', field([cap((x, .0165+(x+.075)*.12+math.cos(a)*.0095*(1+(x+.07)*4), math.sin(a)*.0100*(1+(x+.07)*4)), (x-.0035, .0165+(x+.075)*.12+math.cos(a)*.0135*(1+(x+.07)*4), math.sin(a)*.0142*(1+(x+.07)*4)), .0016, .0006) for x in xs for a in (-1.3, -.65, 0, .65, 1.3)], k=.001), SANG, b, tris=240, voxel=.0011, cull=False, occl=False)
    for b, hip, kn, an, g0 in (('cA', (.048, .017, .014), (.050, .0180, .040), (.076, .0050, .056), 28), ('cC', (-.044, .017, .012), (-.026, .0180, .042), (-.054, .0050, .060), 118)):
        for bb, s in ((b, 1), ('cB' if b == 'cA' else 'cD', -1)):
            z = lambda p: (p[0], p[1], p[2]*s); F.part('chan', field([cap(z(hip), z(kn), .0088, .0066), cap(z(kn), z(an), .0064, .0046)], k=.005), lambda P, n: da(P, n, False), bb, tris=300, voxel=.0014, cull=False, **T)
            ng = [ell((an[0], .0040, an[2]*s), .0062, .0030, .0062)]
            for k in range(5):   # năm ngón xòe như quạt, ngón giữa dài nhất
                a = math.radians(g0+(k-2)*38); L = (.0150, .0180, .0195, .0180, .0145)[k]; e = (an[0]+math.cos(a)*L, .0028, (an[2]+math.sin(a)*L)*s); ng += [cap((an[0], .0036, an[2]*s), e, .0021, .0023), ell((an[0]+math.cos(a)*L*.86, .0026, (an[2]+math.sin(a)*L*.86)*s), .0046, .0021, .0046), cap(e, (an[0]+math.cos(a)*(L+.005), .0040, (an[2]+math.sin(a)*(L+.005))*s), .0011, .0004)]
            F.part('ban', field(ng, k=.0018), lambda P, n: mix(mix(SANG, NEN, .5*np.ones(len(P))), BUNG, ss(-n[:, 1], .0, .5)), bb, tris=620, voxel=.0010, cull=False, occl=False)
# ── bàn chân khổng lồ: ngón nằm dọc +x, mặt dưới ngón nhìn về +z (phía tấm kính). Bốn khớp để cuộn từ đầu ngón; l2..l4 = vệt chạm sáng
HO, HO2, RANH = '#ffb893', '#ffe2c4', '#c4605c'
XR = [.104+.0092*k for k in range(13)]
def nep(P, x0=.104, st=.0092, half=True):   # hàng nếp ngang xếp lớp, chia đôi ở giữa, trên mặt nếp là thảm lông mịn
    u = (P[:, 0]+np.abs(P[:, 1])*.38-x0)/st; f = u-np.floor(u); c = mix(HO2, HO, ss(f, .15, .85)); c = over(c, RANH, ss(np.abs(f-.5), .36, .48)*.75); c = over(c, '#e8a498', ss(np.sin(P[:, 1]*4200+np.floor(u)*2), .3, .9)*.30*(np.abs(f-.5) < .36)); return over(c, RANH, soft(np.abs(P[:, 1])-.0010, .0007)*.8)
JN = dict(root=(None, (0, 0, 0)), g1=('root', (.040, 0, -.012)), g2=('g1', (.100, 0, -.010)), g3=('g2', (.146, 0, -.010)), g4=('g3', (.186, 0, -.010)), l2=('g2', (.122, 0, -.006)), l3=('g3', (.165, 0, -.006)), l4=('g4', (.205, 0, -.006)))
def luong(P, n): return mix(mix(NEN, DAM, ss(nz3(P, 40, 5, 2), .0, .6)*.6), SANG, ss(np.sin(P[:, 0]*700)*np.sin(P[:, 1]*700), .1, .8)*.35)
@A('ngon', JN, tall=.06, reach=.27, tex=1024, azim=0, elev=0)
def f(F):
    G = chain(['g1', 'g2', 'g3', 'g4'], 0, [.040, .100, .146, .186])
    def gn(P): W = G(P); r = np.clip((.050-P[:, 0])/.03, 0, 1); W = {k: v*(1-r) for k, v in W.items()}; W['root'] = r; return W
    def relief(P): u = (P[:, 0]+np.abs(P[:, 1])*.38-.104)/.0092; f = u-np.floor(u); return .0011*np.sin(np.pi*np.clip(f, 0, 1))*(P[:, 2] > -.004)*ss(P[:, 0], .096, .104)
    pad = [ell((.150, 0, -.009), .052, .0300, .0125), ell((.196, 0, -.009), .034, .0345, .0125), ell((.120, 0, -.009), .040, .0225, .0120)]
    def mau(P, n): so = ss(n[:, 2], -.15, .25); c = mix(luong(P, n), HO, so); return over(c, nep(P), so*ss(P[:, 0], .094, .102))
    F.part('ngon', field([cap((.012, 0, -.014), (.120, 0, -.011), .0200, .0165)]+pad, k=.016, disp=relief, clip=lambda P: P[:, 2]-.0004), mau, tris=2300, voxel=.0019, density=1.4, cull=False, weights=gn, tint=(.80, .62, .62))
    F.part('vuot', field([cap((.196, 0, -.019), (.236, 0, -.017), .0085, .0062)], k=.002), luong, 'g4', tris=220, voxel=.0018, cull=False)
    F.part('mong', field([cap((.236, 0, -.017), (.250, 0, -.013), .0050, .0034), cap((.250, 0, -.013), (.262, 0, -.004), .0034, .0008)], k=.002), lambda P, n: mix('#7c5a60', '#e8c8b8', ss(n[:, 2], -.2, .8)), 'g4', tris=200, voxel=.0012, cull=False)
    for b, xs in (('l2', XR[0:4]), ('l3', XR[4:8]), ('l4', XR[8:13])):
        def w(x): return .0215+.010*float(ss(np.array([x]), .10, .19)[0])-.016*float(ss(np.array([x]), .200, .226)[0])
        F.part('sang', field([box((x-w(x)*.5*.38, s*(w(x)*.5+.0012), .0006), .0030, w(x)*.5, .0012, .0010, (0, 0, -s*(-20.8))) for x in [q+.0046 for q in xs] for s in (1, -1)]), lambda P, n: mix('#ffd000', '#fff27a', ss(np.sin(P[:, 1]*4200), .2, .9)*.7), b, tris=460, voxel=.0011, cull=False, occl=False, ao=0)
@A('gan', dict(root=(None, (0, 0, 0))), tall=.10, reach=.40, tex=1024, azim=0, elev=0)
def f(F):   # lòng bàn chân và cẳng chân khuất dần xuống sau khung gỗ
    def mau(P, n):
        so = ss(n[:, 2], -.1, .3)*ss(-np.hypot(P[:, 0], P[:, 1]), -.085, -.058); c = luong(P, n); q = mix(HO, HO2, ss(nz3(P, 90, 4, 2), -.1, .5)); q = over(q, '#e8a498', ss(np.sin(P[:, 0]*620+np.sin(P[:, 1]*300))*np.sin(P[:, 1]*620), .35, .8)*.55); return mix(c, q, so)
    F.part('gan', field([ell((0, 0, -.016), .060, .056, .015), ell((0, -.030, -.020), .046, .050, .016), cap((0, -.030, -.022), (.004, -.150, -.050), .036, .038), cap((.004, -.150, -.050), (.010, -.420, -.056), .038, .050)], k=.022, clip=lambda P: P[:, 2]-.0004), mau, 'root', tris=1500, voxel=.0036, density=1.2, box=((-.10, -.47, -.13), (.10, .09, .01)))
# ── bốn nấc phóng to trong vòng đèn: đầu ngón · nếp xếp hàng · sợi lông · đầu chẻ hình xẻng (tâm vòng ở y = .15)
def LONG(P, n): return mix(mix('#d88c70', '#ffd8b0', ss(n[:, 0]*-.4+n[:, 1]*.5+n[:, 2]*.6, -.3, .8)), '#fff6e4', ss(P[:, 1], .20, .26)*.6)
@A('nac', dict(root=(None, (0, 0, 0)), k1=('root', (0, .15, 0)), k2=('root', (0, .15, 0)), k3=('root', (0, .15, 0)), k4=('root', (0, .15, 0))), tall=.30, reach=.16, tex=1024, azim=0, elev=0)
def f(F):
    O = dict(cull=False, occl=False); g = np.random.default_rng(7)
    def m1(P, n): Q = np.stack([(P[:, 1]-.06)*.55+.104, P[:, 0]*.55, P[:, 2]], 1); so = ss(n[:, 2], -.1, .3); return mix(luong(P, n), over(mix(HO, HO2, .3*np.ones(len(P))), nep(Q), ss(P[:, 1], .050, .062)), so)
    def r1(P): u = ((P[:, 1]-.06)*.55+np.abs(P[:, 0])*.55*.38)/.0092; f = u-np.floor(u); return .0022*np.sin(np.pi*f)*ss(P[:, 1], .054, .066)
    F.part('k1', field([ell((0, .185, 0), .066, .070, .020), ell((0, .125, 0), .056, .080, .020), cap((0, .02, -.004), (0, .10, -.002), .034, .040)], k=.03, disp=r1, clip=lambda P: P[:, 2]-.016), m1, 'k1', tris=2000, voxel=.0030, density=1.3, **O)
    F.part('k1m', field([cap((0, .240, -.010), (0, .268, -.006), .012, .008), cap((0, .268, -.006), (0, .285, .004), .007, .0012)], k=.003), lambda P, n: mix('#7c5a60', '#e8c8b8', ss(n[:, 2], -.2, .8)), 'k1', tris=200, voxel=.0020, **O)
    for r, y in enumerate((.050, .104, .158, .212)):   # bốn nếp: gờ mềm có thảm lông mép trên
        hw = math.sqrt(max(.0, .128**2-(y+.018-.15)**2))-.012
        F.part('k2', field([ell((0, y, 0), hw, .017, .020), ell((0, y-.010, -.006), hw*.98, .014, .016)], k=.012), lambda P, n: mix('#f0a490', '#ffe0cc', ss(n[:, 1]*.6+n[:, 2]*.5, -.2, .9)), 'k2', tris=360, voxel=.0036, **O)
        xs = np.linspace(-hw*.93, hw*.93, int(hw*2/.0098)); F.part('k2l', field([cap((x, y+.006, .012+.004*(k % 2)), (x+.004+g.uniform(-.002, .002), y+.034+g.uniform(-.004, .004), .020+.004*(k % 2)), .0030, .0016) for k, x in enumerate(xs)], k=.0006), lambda P, n: mix('#e89878', '#fff2dc', ss(np.sin(P[:, 0]*640), -.4, .7)), 'k2', tris=1000, voxel=.0017, **O)
    F.part('k3n', field([box((0, .052, 0), .078, .014, .016, .010)]), lambda P, n: mix('#f0a490', '#ffe0cc', ss(n[:, 1]*.6+n[:, 2]*.5, -.2, .9)), 'k3', tris=200, voxel=.004, **O)
    pr, dt = [], []
    for k, x in enumerate(np.linspace(-.066, .050, 6)):   # sợi lông cong nghiêng, đầu tòe như chổi
        z = .004*(k % 2); c = curve([(x, .058, z), (x-.002, .110, z), (x+.010, .160, z), (x+.028, .196, z)], 3); pr += [cap(c[i], c[i+1], .0068-.0032*i/len(c), .0068-.0032*(i+1)/len(c)) for i in range(len(c)-1)]
        dt += [cap(c[-1], (x+.030+math.sin(a)*.030, .196+math.cos(a)*(.028+.004*(j % 2)), z+.003*(j-2)), .0030, .0021) for j, a in enumerate(np.radians((-22, 2, 26, 50, 74)))]
    F.part('k3', field(pr, k=.002), LONG, 'k3', tris=1200, voxel=.0024, **O); F.part('k3d', field(dt, k=.001), lambda P, n: mix('#ffd0a0', '#fff8e8', ss(n[:, 2]+n[:, 1]*.4, -.2, .8)), 'k3', tris=1500, voxel=.0017, **O)
    F.part('k4', field([cap((-.050, .020, 0), (-.030, .080, 0), .0230, .0200), cap((-.030, .080, 0), (-.012, .120, 0), .0200, .0150)], k=.008), LONG, 'k4', tris=300, voxel=.0036, **O)
    br, xe = [], []
    for k, a in enumerate(np.radians(np.linspace(-52, 62, 8))):   # nhánh rồi tới đầu dẹt như cái xẻng
        p0 = (-.014, .116, .004*(k % 3-1)); p1 = (-.014+math.sin(a)*.058, .118+math.cos(a)*.050, .010*(k % 3-1)); p2 = (-.012+math.sin(a)*.108, .118+math.cos(a)*(.098+.008*(k % 2)), .014*(k % 3-1)); br += [cap(p0, p1, .0098, .0062), cap(p1, p2, .0062, .0040)]; t = math.degrees(-a)
        xe += [ell((p2[0]+math.sin(a)*.006, p2[1]+math.cos(a)*.006, p2[2]+.001), .0135, .0095, .0032, (0, 0, t))]
    F.part('k4b', field(br, k=.004), LONG, 'k4', tris=1300, voxel=.0024, **O); F.part('k4x', field(xe, k=.0005), lambda P, n: mix('#fff27a', '#fff8b0', ss(n[:, 2], .3, 1)*.4), 'k4', tris=900, voxel=.0016, **O)
A.run()
