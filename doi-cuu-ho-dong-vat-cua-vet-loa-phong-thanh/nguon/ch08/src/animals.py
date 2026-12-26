import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch08')
# Cá nóc xanh đốm (Dichotomyctere nigroviridis), đầu hướng +x. Bụng phồng = phóng to khớp 'bung' quanh điểm CB; da, gai đi theo cùng một bảng trọng số
CB = np.array([.004, .152, 0])
def WB(P): return ss(.190-P[:, 1], .0, .050)*ss(P[:, 0], -.086, -.034)*(1-ss(P[:, 0], .030, .074))
def WG(P): w = WB(P); t = ss(-P[:, 0], .056, .090); return dict(bung=w*(1-t), than=(1-w)*(1-t), duoi1=t)
J = dict(root=(None, (0, 0, 0)), than=('root', (0, .140, 0)), bung=('than', tuple(CB)), ham=('than', (.098, .1335, 0)), duoi1=('than', (-.066, .146, 0)), duoi2=('duoi1', (-.104, .148, 0)), lung=('than', (-.046, .176, 0)), hamon=('than', (-.066, .124, 0)))
for s, k in ((1, 'A'), (-1, 'B')): J['mat'+k] = ('than', (.077, .1660, s*.0270)); J['vay'+k] = ('than', (.034, .139, s*.0435)); J['mang'+k] = ('than', (.056, .142, s*.0400))
THAN = [ell((.010, .140, 0), .074, .045, .0440), ell((.060, .144, 0), .044, .036, .0365), (cap((.090, .141, 0), (.116, .139, 0), .0235, .0145), .018), (cap((-.045, .146, 0), (-.104, .148, 0), .0290, .0115), .03)]
THAN += [ell((.077, .1645, s*.0235), .0175, .0155, .0120) for s in (1, -1)]          # gờ mắt nhô
BODY = field(THAN, k=.022)
def hit(x, a):    # điểm trên da: cắt ngang tại x, góc a (0 = đỉnh lưng)
    d = np.array([0, math.cos(a), math.sin(a)]); o = np.array([x, .144, 0]); q = np.linspace(0, .07, 141); f = BODY(o+q[:, None]*d); i = np.argmax(f > 0); return o+d*q[i]
SPOT = []
for i, x in enumerate(np.linspace(-.092, .066, 11)):
    n = 5 if x > -.06 else 3
    for j in range(n): a = (j-(n-1)/2)*(.52 if n == 5 else .8)+(.26 if i % 2 else 0); SPOT.append((hit(x, a), (.0068 if n == 5 else .0050)*(1-.22*abs(a)/1.3)*(1+.18*math.sin(i*3+j*5))))
from scipy.spatial import cKDTree as KD
ST, SR = KD([p for p, r in SPOT]), np.array([r for p, r in SPOT])
XA, XB, TR, KE, DE = '#5fae3a', '#b4e04c', '#fffdf4', '#ffe9a0', '#26321f'
def da(P, n):   # lưng xanh lục vàng đốm đen tròn, bụng trắng
    y = P[:, 1]-.0095*ss(P[:, 0], .04, .12); c = mix(XB, XA, ss(y+.004*nz3(P, 60, 3), .140, .184)); c = mix(c, '#e6f27c', ss(n[:, 1], .55, 1)*.45); e = ss(-(y+.0035*nz3(P, 70, 5)), -.1385, -.1255); c = mix(c, KE, ss(-y, -.150, -.134)*.7); c = mix(c, TR, e)
    d, i = ST.query(P); r = SR[i]; c = over(c, DE, ss(-(d+.0007*nz3(P, 260, 2)), -r, -r+.0013)*(1-e)); return mix(c, '#c8d8e0', ss(-n[:, 1], .55, 1)*.35*e)
def ca(F, cat=False):
    carve = []; gm = None
    if cat:
        carve = [ell((-.002, .1335, .048), .0520, .0345, .0480), ell((-.004, .1590, .048), .0580, .0125, .0400), cap((.036, .1350, .044), (.090, .1375, .038), .0165, .0130)]; gm = lambda P: np.minimum(np.minimum(carve[0]['sdf'](P), carve[1]['sdf'](P)), carve[2]['sdf'](P))
    def dac(P, n):
        c = da(P, n)
        if cat:
            g = gm(P); f = BODY(P); ins = ss(-f, .0006, .0014)*ss(.004-np.abs(g), 0, .002); dp = -f; k = mix('#fff6ea', '#ff9c94', ss(dp, .0030, .0042)); k = mix(k, '#f47c84', ss(dp, .0080, .0100)); k = mix(k, '#ffb8a8', ss(dp, .013, .030)); k = mix(k, '#c85c74', ss(-n[:, 2]*0+dp, .034, .060)*.5); c = over(c, k, ins)
        return c
    F.part('than', field(THAN, k=.022, carve=carve, kc=.002), dac, tris=2500 if cat else 2300, voxel=.0020, density=1.25, tint=(.60, .66, .62), weights=WG)
    if cat:
        W0 = lambda P: dict(than=np.ones(len(P)))
        for i, x in enumerate(np.linspace(-.052, .044, 9)): zz = .0135+4.2*(x+.004)**2; F.part('song', field([ell((x, .1610, zz), .0054, .0054, .0062), cap((x, .162, zz), (x-.003, .1695, zz-.001), .0020, .0012)], k=.003), lambda P, n: mix('#f4e6c4', '#fffef4', ss(n[:, 1], -.4, .6)), 'than', tris=100, voxel=.0014, density=1.2, cull=False, occl=False)
        ru = [(-.052, .1400, .018), (-.045, .1490, .021), (-.034, .1435, .021), (-.022, .1490, .020), (-.010, .1450, .020), (.004, .1490, .019), (.018, .1460, .018)]
        F.part('ruot', field([cap(a, b, .0040, .0040) for a, b in zip(curve(ru, 4)[:-1], curve(ru, 4)[1:])]), lambda P, n: mix('#e8884c', '#ffd08a', ss(n[:, 1]+n[:, 2]*.4, -.4, 1)), 'than', tris=360, voxel=.0014, cull=False, occl=False)
        hg = [(.102, .1375, .020), (.080, .1385, .029), (.056, .1370, .031), (.030, .1330, .027)]
        F.part('hong', field([cap(a, b, .0060, .0060) for a, b in zip(curve(hg, 4)[:-1], curve(hg, 4)[1:])], k=.003), lambda P, n: mix('#e86a8c', '#ffc0cc', ss(n[:, 1]+n[:, 2]*.6, -.4, 1.1)), 'than', tris=360, voxel=.0015, density=1.4, cull=False, occl=False)
        # dạ dày: lúc xẹp thấy nếp gấp đàn xếp (đứng yên), quả cầu nước bên trong lớn dần rồi trùm lên nếp
        C0 = np.array([-.002, .1270, .0200]); R0 = np.array([.0360, .0150, .0165])
        nep = lambda P: np.abs(((P[:, 0]+.10)/.0090) % 1-.5)*2
        F.part('nep', field([ell(tuple(C0), *R0), (cap((.020, .1300, .0220), (.036, .1335, .0275), .0085, .0062), .006)], k=.008, disp=lambda P: -.0044*nep(P)*(P[:, 0] < .030)), lambda P, n: mix(mix('#ffb4a4', '#e2607a', ss(nep(P), .35, .95)), '#fff0e4', ss(-nep(P), -.30, .0)*.55), 'than', tris=1100, voxel=.0014, density=2.0, cull=False, occl=False)
        def dd(P, n): u = (P-np.array([-.002, .1265, .019]))/np.array([.040, .025, .025]); return over(over(mix('#2f8fd0', '#8fdcf6', ss(n[:, 1]+n[:, 2]*.35, -.7, .9)), '#e4fbff', ss(-np.hypot(u[:, 0]+.42, (u[:, 1]-.42)*1.5), -.26, -.14)*(P[:, 2] > .02)*.95), '#c8f4ff', ss(np.sin(u[:, 0]*9+np.sin(u[:, 1]*6)), .86, .97)*.35)
        F.part('daday', field([ell((-.002, .1265, .019), .0400, .0245, .0245)]), dd, 'daday', tris=700, voxel=.0020, density=1.5, cull=False, occl=False)
        for i in range(4): x = .0405+.0062*i; F.part('mang', field([cap((x, .1475, .0265), (x+.0035, .1600, .0235), .0024, .0020), cap((x+.0035, .1600, .0235), (x+.0070, .1660, .0190), .0020, .0014)], k=.002), lambda P, n: mix('#c8283c', '#ff7a70', ss(n[:, 2]+n[:, 1]*.3, -.2, .9)), 'mang', tris=110, voxel=.0011, cull=False, occl=False) if 0 else None
    # nếp da lúc xẹp: gắn vào thân, bụng nở ra thì trùm kín nên da thành căng
    def nh(P): u = ((P[:, 0]+.004*np.sin(P[:, 1]*160+P[:, 2]*70))/.0125) % 1; return np.maximum(np.maximum(np.abs(BODY(P)+.0002)-.0010, (np.abs(u-.5)-.10)*.0125), np.maximum(P[:, 1]-.122+.10*np.abs(P[:, 0]-.01), np.abs(P[:, 0]-.008)-.050))
    if cat: nh0 = nh; nh = lambda P: np.maximum(nh0(P), .003-gm(P))
    F.part('nhan', field([sdf(nh)]), lambda P, n: mix('#d4dcd8', '#f2f2e6', ss(n[:, 1], -1, 0)), 'than', tris=900, voxel=.0011, box=((-.05, .088, -.046), (.066, .128, .046)), density=.9, cull=False, occl=False)
    # gai nhỏ trên bụng: nằm sát lúc xẹp, dựng lên lúc phồng
    GP, GD = [], []
    for i, x in enumerate(np.linspace(-.044, .056, 10)):
        for a in np.arange(1.62+(.16 if i % 2 else 0), 2*math.pi-1.55, .33):
            p = hit(x, a); q = np.array([x*.35, .148, 0]); d = (p-q)/np.linalg.norm(p-q)
            if cat and gm(p[None])[0] < .005: continue
            GP.append(p); GD.append(d)
    GP, GD = np.array(GP), np.array(GD); GT = KD(GP)
    def gai(P): _, i = GT.query(P); q = P-GP[i]; h = (q*GD[i]).sum(1); r = np.linalg.norm(q-h[:, None]*GD[i], axis=1); return np.maximum(np.maximum(r-.0019*np.clip(1-(h+.001)/.0052, 0, 1), h-.0040), -h-.0016)*.8
    F.part('gai', field([sdf(gai)]), lambda P, n: '#e8d08a' if 0 else mix('#ffe9b0', '#fffdf0', ss(n[:, 1], -.9, .2)), tris=len(GP)*12, voxel=.00085, box=((-.055, .086, -.052), (.066, .150, .052)), density=.6, cull=False, occl=False, weights=WG)
    # miệng nhỏ, bốn răng cửa dính thành mỏ
    lip = lambda P, n: mix('#f2a494', '#ffd8c4', ss(n[:, 1], -.4, .8))
    F.part('moi', field([cap((.118, .1455, .0085), (.1255, .1450, 0), .0052, .0056), cap((.1255, .1450, 0), (.118, .1455, -.0085), .0056, .0052)], k=.003), lip, 'than', tris=200, voxel=.0013, cull=False)
    F.part('rang', field([box((.1235, .1408, 0), .0030, .0032, .0062, .0014)]), lambda P, n: over(mix('#fff8e4', '#ffffff', ss(n[:, 0], 0, 1)), '#b8a48c', ss(-np.abs(P[:, 2]), -.0007, -.0002)), 'than', tris=80, voxel=.0009, cull=False, occl=False)
    F.part('ham', field([cap((.106, .1325, 0), (.115, .1335, 0), .0085, .0080), cap((.114, .1335, .0080), (.1225, .1335, 0), .0046, .0050), cap((.1225, .1335, 0), (.114, .1335, -.0080), .0050, .0046)], k=.004), lambda P, n: mix(TR, '#f8b8a4', ss(P[:, 0], .110, .117)), 'ham', tris=260, voxel=.0014, cull=False)
    F.part('rang', field([box((.1205, .1378, 0), .0028, .0030, .0056, .0013)]), lambda P, n: over(mix('#fff4dc', '#ffffff', ss(n[:, 0], 0, 1)), '#b8a48c', ss(-np.abs(P[:, 2]), -.0007, -.0002)), 'ham', tris=80, voxel=.0009, cull=False, occl=False)
    F.part('mieng', field([ell((.1155, .1392, 0), .0035, .0050, .0078)]), '#5c2434', 'than', tris=60, voxel=.0014, cull=False, occl=False)
    for s, k in ((1, 'A'), (-1, 'B')):
        eye3(F, (.0785, .1665, s*.0300), .0126, 'mat'+k, '#f0c23c', s, ring='#8cc850', look=(.35, .10), white='#fff6d4', tris=300)
        def vay(P, n, s=s): a = np.arctan2(P[:, 1]-.139, -(P[:, 0]-.036)); r = np.hypot(P[:, 1]-.139, P[:, 0]-.036, ); c = mix('#e8f08c', '#a8d84c', ss(r, .004, .040)); c = over(c, '#5c9a3c', ss(np.sin(a*15), .55, .95)*ss(r, .010, .020)*.7); return over(c, '#fff8c8', ss(r, .040, .045)*.8)
        if not (cat and s > 0): F.part('vayben', field([ell((.013, .1390, s*.0560), .0250, .0245, .0022, (0, s*32, 0)), (cap((.034, .139, s*.0435), (.028, .139, s*.048), .0070, .0050), .006)], k=.004), vay, 'vay'+k, tris=360, voxel=.0014, density=1.3, cull=False, occl=False)
        if not (cat and s > 0):
            F.part('mang', field([ell((.047, .1420, s*.0395), .0062, .0150, .0034, (0, s*12, 8))], k=.002), lambda P, n: mix(mix('#4c7a34', '#a4d850', ss(P[:, 0], .040, .047)), TR, ss(-P[:, 1], -.139, -.130)), 'mang'+k, tris=160, voxel=.0012, density=1.6, cull=False, occl=False)
            F.part('khemang', field([ell((.0415, .1420, s*.0405), .0026, .0118, .0024, (0, s*12, 8))]), '#a83c4c', 'mang'+k+'0', tris=80, voxel=.0011, density=1.2, cull=False, occl=False)
    def tia(cx, cy, r0, r1, f=13):
        def g(P, n): a = np.arctan2(P[:, 1]-cy, P[:, 0]-cx); r = np.hypot(P[:, 1]-cy, P[:, 0]-cx); c = mix('#d8ec74', '#98cc48', ss(r, r0, r1)); return over(c, '#5c9a3c', ss(np.sin(a*f*2), .5, .95)*ss(r, r0, r0+.01)*.65)
        return g
    thin = lambda z0: (lambda P: np.abs(P[:, 2]-z0)-.0018)
    F.part('duoi', field([ell((-.130, .1485, 0), .0270, .0250, .0040), ell((-.112, .148, 0), .016, .0125, .0050)], k=.006), tia(-.100, .148, .008, .052, 12), 'duoi2', tris=420, voxel=.0015, density=1.4, cull=False, occl=False)
    F.part('vaylung', field([ell((-.058, .1880, 0), .0125, .0190, .0024, (0, 0, 34)), ell((-.050, .177, 0), .009, .008, .0040)], k=.005), tia(-.046, .170, .006, .036, 12), 'lung', tris=260, voxel=.0014, density=1.4, cull=False, occl=False)
    F.part('vayduoi', field([ell((-.075, .1130, 0), .0110, .0165, .0024, (0, 0, -34)), ell((-.068, .122, 0), .008, .007, .0036)], k=.005), tia(-.064, .128, .006, .034, 12), 'hamon', tris=240, voxel=.0014, density=1.4, cull=False, occl=False)
for s, k in ((1, 'A'), (-1, 'B')): J['mang'+k+'0'] = ('than', (.0415, .142, s*.040))
@A('canoc', J, tall=.23, reach=.165, azim=-28, elev=8)
def f(F): ca(F)
@A('canoccat', dict(J, daday=('than', (-.002, .1265, .019))), tall=.23, reach=.165, azim=-14, elev=8, q=74)
def f(F): ca(F, True)
def khoi(P0, r, cam):    # cua, tôm hàng xóm
    pass
JC = dict(root=(None, (0, 0, 0)), than=('root', (0, .05, 0)), cang=('than', (.045, .060, .030)), cangn=('than', (-.045, .060, .030)), chanA=('than', (.05, .045, 0)), chanB=('than', (-.05, .045, 0)))
@A('cua', JC, tall=.20, reach=.16, tex=512, azim=0, elev=14)
def f(F):    # còng gió: một càng to màu cam trắng, mai xanh lam
    F.part('mai', field([box((0, .062, 0), .046, .022, .032, .018)], k=.01), lambda P, n: mix(mix('#2f6f9c', '#5cb4d8', ss(n[:, 1], -.2, .9)), '#f8f0d8', ss(-P[:, 1], -.056, -.046)), 'than', tris=420, voxel=.0024)
    for s in (1, -1):
        F.part('cuong', field([cap((s*.018, .080, .020), (s*.022, .112, .024), .0042, .0036)]), '#5cb4d8', 'than', tris=80, voxel=.0016, cull=False); eye3(F, (s*.022, .118, .026), .0100, 'than', '#2a2430', 1, look=(.1, .2), tris=160)
        for i in range(3): z = .012-.022*i; F.part('chan', field([cap((s*.040, .055, z), (s*(.078-.004*i), .062, z), .0068, .0056), cap((s*(.078-.004*i), .062, z), (s*(.100-.006*i), .002, z+.004), .0054, .0024)], k=.003), lambda P, n: mix('#f4c89a', '#3c80a8', ss(P[:, 1], .02, .06)), 'chanA' if s > 0 else 'chanB', tris=120, voxel=.0022, cull=False, occl=False)
    F.part('cang', field([cap((.040, .058, .030), (.066, .060, .052), .0085, .0095), ell((.052, .088, .062), .020, .030, .012, (0, 0, 14)), cap((.040, .108, .062), (.022, .146, .062), .010, .004), cap((.062, .108, .062), (.050, .150, .062), .009, .0035)], k=.006), lambda P, n: mix('#f07038', '#fff0d8', ss(P[:, 1], .082, .128)), 'cang', tris=520, voxel=.0020, density=1.4, cull=False)
    F.part('cangn', field([cap((-.040, .058, .030), (-.058, .052, .050), .0070, .0065), cap((-.058, .052, .050), (-.044, .066, .060), .0064, .0030)], k=.004), '#f4a05c', 'cangn', tris=130, voxel=.002, cull=False)
JT = dict(root=(None, (0, 0, 0)), than=('root', (0, .045, 0)), bung1=('than', (-.02, .052, 0)), bung2=('bung1', (-.065, .046, 0)), duoi=('bung2', (-.105, .032, 0)), rauA=('than', (.075, .060, .006)), rauB=('than', (.075, .060, -.006)), chan=('than', (.02, .036, 0)))
@A('tom', JT, tall=.15, reach=.24, tex=512, azim=-15, elev=10)
def f(F):    # tôm nhỏ hồng cam vằn trắng
    wt = chain(['duoi', 'bung2', 'bung1', 'than'], 0, [-.115, -.080, -.030, -.005]); band = lambda P, n: over(mix('#f08060', '#ffc09a', ss(n[:, 1], -.4, .9)), '#fff4e4', ss(np.sin(P[:, 0]*190), .45, .8)*.85)
    F.part('than', field([ell((.040, .056, 0), .044, .019, .017), ell((.0, .056, 0), .030, .019, .0165), ell((-.036, .054, 0), .028, .017, .0145), ell((-.070, .044, 0), .024, .014, .012), ell((-.098, .034, 0), .020, .010, .009), cap((.078, .066, 0), (.112, .078, 0), .0050, .0014)], k=.012), band, tris=900, voxel=.0022, weights=wt)
    F.part('quat', field([ell((-.128, .028, z*.014), .020, .0026, .0085, (0, z*-26, -6)) for z in (-1, 0, 1)], k=.002), lambda P, n: mix('#f08060', '#4a9cc0', ss(-P[:, 0], .128, .142)), 'duoi', tris=240, voxel=.0017, cull=False, occl=False)
    F.part('chan', field([cap((x, .044, z*.010), (x-.008, .004, z*.018), .0034, .0016) for x in (.052, .036, .020, .004) for z in (1, -1)], k=.001), '#ffb088', 'chan', tris=420, voxel=.0018, cull=False, occl=False)
    for s, k in ((1, 'A'), (-1, 'B')): eye3(F, (.070, .066, s*.0155), .0070, 'than', '#2c2434', s, tris=120); F.part('rau', field([cap(a, b, .0015, .0011) for L in [[(.078, .060, s*.006), (.120, .100, s*.016), (.165, .118, s*.030), (.215, .116, s*.044)]] for a, b in zip(L[:-1], L[1:])], k=.001), '#e8604c', 'rau'+k, tris=110, voxel=.0010, cull=False, occl=False)
A.run()
