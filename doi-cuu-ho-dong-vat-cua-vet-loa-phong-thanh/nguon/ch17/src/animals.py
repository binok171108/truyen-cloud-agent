import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
import beast
_sn = beast.snapshot
def _views(p, o, **k): _sn(p, o, **k); [_sn(p.replace('_shots/', '_shots/v_').replace('.png', f'_{i}.png'), o, size=420, elev=e, azim=z) for i, (e, z) in enumerate(((8, 0), (8, 32), (8, 75), (55, 10)))]
if 'VIEWS' in __import__('os').environ: beast.snapshot = _views
A = Beasts('/home/user/book/ch17')
# Lười ba ngón họng nâu (Bradypus variegatus). Tư thế nghỉ = đang bơi: bụng xuống, mũi ngẩng, đầu hướng +x. Mỗi tay mỗi chân BA móng cong; tay dài hơn chân hẳn.
LO, LO2, TOI, REU, KEM, NAU = '#b89f7e', '#ead9b4', '#7d6550', '#9fb267', '#f6e3bc', '#6b4634'
MONG, MONG2 = '#f3e6c4', '#b09468'
VAI, KH, CT = (.060, .112), (.116, .064, .068), (.182, .050, .070); HO, GO, CC = (-.086, .092), (-.088, .054, .054), (-.118, .040, .057)
def joints(big):
    J = dict(root=(None, (0, 0, 0)), than=('root', (-.015, .100, 0)), co=('than', (.082, .118, 0)), dau=('co', (.122, .142, 0)), miA=('dau', (.176, .1605, .0265)), miB=('dau', (.176, .1605, -.0265)))
    for q, s in (('A', 1), ('B', -1)):
        J['vai'+q] = ('than', (*VAI, s*.040)); J['khuyu'+q] = ('vai'+q, (KH[0], KH[1], s*KH[2])); J['ban'+q] = ('khuyu'+q, (CT[0], CT[1], s*CT[2])); J['hong'+q] = ('than', (*HO, s*.034)); J['goi'+q] = ('hong'+q, (GO[0], GO[1], s*GO[2]))
    if big: J.update(nap=('than', (-.022, .1385, .040)), daday=('than', (-.022, .094, 0)), la1=('daday', (-.059, .080, .012)), la2=('daday', (-.022, .076, .014)), la3=('daday', (.015, .081, .012)), hoi1=('daday', (-.054, .101, .014)), hoi2=('daday', (-.020, .104, .016)), hoi3=('daday', (.013, .102, .014)))
    return J
def long_(green=1.0, flow=(.30, 1, 1), sd=2, m=1.0):   # lông xù: sợi dài sáng tối xen nhau, lưng ánh xanh vì có tảo
    q = np.array(flow)
    def c(P, n):
        a = nz3(P*q, 150, sd, 2); b = nz3(P*q, 420, sd+5); k = mix(LO, LO2, ss(a+.45*b, -.05, .75)*m); k = mix(k, TOI, ss(-a+.35*b, .10, .8)*.75); k = mix(k, REU, ss(n[:, 1]+.35*nz3(P, 28, sd+3), .25, .95)*.55*green); return shade(k, n, '#6a5048', .22)
    return c
def xu(amp=.0036, f=88, flow=(.38, 1, 1)): q = np.array(flow); return lambda P: amp*(ss(nz3(P*q, f, 3), -.5, .7)-.4)
def lon(s): return [ell((-.022, .099, 0), .090, .053, .055), ell((.052, .110, 0), .046, .043, .045), ell((-.088, .097, 0), .044, .044, .046)]
WX, WY, WR, WH = -.022, .0950, .057, .0365      # ô cửa bụng: nửa rộng, nửa cao
def cua(P, g=0.0): return np.maximum(np.hypot(np.maximum(np.abs(P[:, 0]-WX)-(WR-.022), 0), np.maximum(np.abs(P[:, 1]-WY)-(WH-.022), 0))-.022-g, .012-P[:, 2])
def con(F, big=False):
    T = .93 if big else 1.0; vx = .0022 if big else .0024; than0 = field(lon(1), k=.030, disp=xu()); fl = long_()
    if not big: F.part('than', than0, fl, 'than', tris=1500, voxel=vx, density=1.1)
    else:
        th = field(lon(1), k=.030); ruot = field([ell((-.024, .0955, 0), .084, .0460, .047)], k=.01)
        def vo(P): return np.maximum(np.maximum(than0(P), -np.maximum(ruot(P), -.030-P[:, 2])), -cua(P))
        def cvo(P, n): d = th(P); c = fl(P, n); c = over(c, '#f7b8a8', ss(-d, .0042, .0052)); return over(c, mix('#c8606c', '#8c3850', ss(-P[:, 2], -.03, .03)), ss(-ruot(P), -.0016, -.0004))
        F.part('than', vo, cvo, 'than', tris=1900, voxel=vx, box=((-.15, .03, -.066), (.12, .175, .066)), density=1.05, cull=False, occl=False)
        F.part('nap', lambda P: np.maximum(np.maximum(than0(P)-.0006, -(th(P)+.0050)), cua(P, -.0012)), lambda P, n: over(fl(P, n), '#f7b8a8', ss(-th(P), .0022, .0032)), 'nap', tris=460, voxel=.0019, box=((-.09, .05, .008), (.05, .145, .070)), cull=False, occl=False)
        ds = field([ell((-.022, .094, -.002), .0600, .0350, .0350), ell((.026, .100, -.002), .020, .018, .018)], k=.014); dt = field([ell((-.022, .094, .002), .0565, .0315, .0255), ell((.026, .100, .002), .016, .014, .011)], k=.014)
        F.part('daday', lambda P: np.maximum(np.maximum(ds(P), -dt(P)), P[:, 2]-.010), lambda P, n: over(mix('#ffd0b8', '#f0988c', ss(nz3(P, 60), 0, 1)*.6), mix('#ffe4c8', '#f8bfa4', ss(np.sin(P[:, 0]*260+3*nz3(P, 40)), .2, .9)), ss(-dt(P), -.0014, -.0004)), 'daday', tris=760, voxel=.0018, box=((-.09, .05, -.045), (.055, .14, .014)), density=.9, cull=False, occl=False)
        r = random.Random(5)
        for i, (cx, cy) in enumerate(((-.059, .0800), (-.022, .0745), (.015, .0815))):
            q = [ell((cx+r.uniform(-.011, .011), cy+r.uniform(-.007, .008), r.uniform(-.004, .016)), .0125, .0046, .0075, (r.uniform(-30, 30), r.uniform(-50, 50), r.uniform(-55, 55))) for _ in range(8)]
            F.part('la', field(q, k=.0015), lambda P, n: mix(mix('#3f9a48', '#a8dc58', ss(n[:, 1]+.6*nz3(P, 200), -.4, .9)), '#e4f0a0', ss(-np.abs(np.sin(P[:, 0]*600)), -.14, 0)*.5), f'la{i+1}', tris=330, voxel=.0013, density=.8, cull=False, occl=False)
            bx, by = J_BIG[f'hoi{i+1}'][1][:2]; b = [(0, .002, .000, .0088), (-.013, -.006, .004, .0056), (.012, -.004, .003, .0062), (.004, .013, -.004, .0050), (-.008, .010, -.002, .0040)]
            def cb(P, n): c = mix('#46aee8', '#b4ecff', ss(n[:, 1]+n[:, 0]*-.4, -.6, .8)); return over(c, '#ffffff', ss(n[:, 1]-n[:, 0]*.7+n[:, 2]*.4, 1.05, 1.18))
            F.part('hoi', field([ell((bx+a, by+e, .014+d), R, R, R) for a, e, d, R in b]), cb, f'hoi{i+1}', tris=250, voxel=.0012, density=.7, cull=False, occl=False)
    # riềm lông rủ bên hông và mông
    r = random.Random(3); tua = []
    for s in (1, -1):
        for k in range(9):
            x = .058-.0185*k+r.uniform(-.004, .004)
            
            if big and s > 0 and -.082 < x < .040: continue
            tua += lock([(x, .086, s*.044), (x-.012, .064, s*.050), (x-.024, .047+r.uniform(-.004, .003), s*.046)], .0095, .0020, 3)
    tua += lock([(-.112, .110, 0), (-.134, .098, 0), (-.148, .080, 0)], .017, .003, 3)+lock([(-.108, .098, .018), (-.130, .080, .022), (-.140, .062, .022)], .013, .002, 3)+lock([(-.108, .098, -.018), (-.130, .080, -.022), (-.140, .062, -.022)], .013, .002, 3)
    F.part('tua', field(tua, k=.004), long_(.5), 'than', tris=int(720*T), voxel=.0022, density=.8, cull=False)
    F.part('co', field([cap((.066, .114, 0), (.126, .140, 0), .036, .031)], k=.01, disp=xu(.003)), lambda P, n: mix(fl(P, n), NAU, ss(-P[:, 1]+.55*P[:, 0]+.01*nz3(P, 60), -.066, -.050)*.8), None, tris=int(480*T), voxel=.0023, weights=blend('than', 'co', 0, .070, .100))
    # đầu: mặt kem, sọc nâu qua mắt, mũi đen, họng nâu, miệng như cười
    C = np.array([.150, .152, 0]); hd = field([ell((.148, .154, 0), .0385, .0370, .0385), ell((.176, .147, 0), .0175, .0165, .0215)], k=.018)
    def md(P, n):
        d = P-C; az = np.degrees(np.arctan2(np.abs(d[:, 2]), d[:, 0]+.004)); el = np.degrees(np.arctan2(d[:, 1], np.hypot(d[:, 0]+.004, d[:, 2]))); c = long_(.35, (.5, 1, 1), 7)(P, n); j = 5*nz3(P, 130, 4)
        mat = ss(-e2(az, el, 0, 2, 74, 47), -.02, .16) if 0 else ss(1-np.hypot(az/(76+j), (el-1)/(45+j)), .0, .10); c = over(c, mix(KEM, '#fff6de', ss(nz3(P*np.array([1, .5, 1]), 260), 0, 1)), mat)
        c = over(c, NAU, ss(1-np.hypot((az-50)/200, 0), 0, 1)*0); st = seg2(az, el, [(30, 11), (52, 9), (78, -4), (98, -16)], 10.5); c = over(c, NAU, ss(-(st+j*.5), -1.5, 2.5)*.95)
        c = over(c, '#8a5a40', ss(-(el+30+j), -4, 6)*ss(-np.abs(d[:, 2])*0-d[:, 0], -.03, -.005)*.9)
        mi = seg2(az, el, [(0, -29), (14, -29), (30, -23), (42, -13)], 1.5); return over(c, '#5c3428', ss(-mi, -.6, .6))
    F.part('dau', lambda P: hd(P)-.0020*(ss(nz3(P*np.array([.6, 1, 1]), 110, 6), -.4, .7))*ss(.170-P[:, 0], -.004, .02), md, 'dau', tris=int(1250*T), voxel=.0018, density=2.0)
    F.part('mui', field([ell((.1925, .1515, 0), .0062, .0062, .0100), ell((.189, .1545, 0), .006, .005, .0080)], k=.004), lambda P, n: mix('#3c2830', '#8a6a70', ss(n[:, 1]+n[:, 0]*.3, .7, 1.1)), 'dau', tris=200, voxel=.0012, density=1.3, cull=False, occl=False)
    moc = []
    for k, a in enumerate(np.linspace(-68, 68, 7)): z = math.sin(math.radians(a))*.034; moc += lock([(.146, .152+math.cos(math.radians(a))*.036, z*.9), (.162, .154+math.cos(math.radians(a))*.041, z*1.05), (.174, .150+math.cos(math.radians(a))*.037, z*1.12)], .0085, .0018, 3)
    F.part('toc', field(moc, k=.004), lambda P, n: mix(long_(.6, (.4, 1, 1), 9)(P, n), '#8a6448', .30), 'dau', tris=int(420*T), voxel=.0019, density=.9, cull=False)
    for s in (1, -1):
        eye3(F, (.1752, .1590, s*.0262), .0080, 'dau', '#4a2c20', s, look=(.55, .15), tris=240)
        F.part('nham', field([ell((.1752, .1590, s*.0262), .0092, .0092, .0082)]), lambda P, n: mix('#e8c89c', '#7a5038', ss(-P[:, 1], -.1535, -.1515)), 'miA' if s > 0 else 'miB', tris=130, voxel=.0013, cull=False, occl=False)
        q = 'A' if s > 0 else 'B'; K1, W1, G1, C1 = (np.array([p[0], p[1], s*p[2]]) for p in (KH, CT, GO, CC)); S1 = np.array([VAI[0], VAI[1], s*.040]); H1 = np.array([HO[0], HO[1], s*.034]); fa = long_(.30, (.34, .5, .8), 11, .28)
        F.part('tay1', field([ell(tuple(S1), .027, .027, .021), cap(tuple(S1), tuple(K1), .0225, .0175)]+lock([tuple(S1*.5+K1*.5), tuple(S1*.3+K1*.7+np.array([-.010, -.020, 0])), tuple(K1+np.array([-.022, -.026, 0]))], .012, .002, 3)+lock([tuple(K1), tuple(K1+np.array([-.010, -.016, s*.003])), tuple(K1+np.array([-.018, -.027, s*.003]))], .011, .002, 3), k=.010, disp=xu(.0028, 100)), fa, 'vai'+q, tris=int(520*T), voxel=.0021, density=1.0)
        F.part('tay2', field([cap(tuple(K1), tuple(W1), .0180, .0140), ell(tuple(W1+np.array([.010, 0, 0])), .0165, .0112, .0150)]+lock([tuple(K1*.6+W1*.4), tuple(K1*.5+W1*.5+np.array([-.008, -.016, 0])), tuple(K1*.6+W1*.4+np.array([-.016, -.025, 0]))], .010, .002, 3)+lock([tuple(W1), tuple(W1+np.array([-.010, -.014, 0])), tuple(W1+np.array([-.020, -.020, 0]))], .009, .002, 3), k=.009, disp=xu(.0024, 105)), fa, 'khuyu'+q, tris=int(500*T), voxel=.0020, density=1.0)
        cm = lambda P, n, x0=W1[0]: mix(MONG, MONG2, ss(P[:, 0]-x0, .040, .066)*.8+ss(-n[:, 1], .2, .9)*.25)
        F.part('mongt', field([p for k in (-1, 0, 1) for p in lock([tuple(W1+np.array([.018, .001, k*.0095])), tuple(W1+np.array([.042, .006, k*.0118])), tuple(W1+np.array([.060, -.003, k*.0126])), tuple(W1+np.array([.068, -.018, k*.0128]))], .0050, .0016, 4)]), cm, 'ban'+q, tris=int(420*T), voxel=.0013, density=.9, cull=False, occl=False)
        F.part('chan1', field([ell(tuple(H1), .029, .029, .021), cap(tuple(H1), tuple(G1), .0225, .0170)], k=.010, disp=xu(.0028, 100)), fa, 'hong'+q, tris=int(320*T), voxel=.0022, density=.9)
        F.part('chan2', field([cap(tuple(G1), tuple(C1), .0165, .0125), ell(tuple(C1+np.array([-.008, 0, 0])), .0145, .0100, .0135)], k=.008, disp=xu(.0022, 105)), fa, 'goi'+q, tris=int(280*T), voxel=.0021, density=.9)
        F.part('mongc', field([p for k in (-1, 0, 1) for p in lock([tuple(C1+np.array([-.016, 0, k*.0085])), tuple(C1+np.array([-.032, .000, k*.0100])), tuple(C1+np.array([-.044, -.012, k*.0104]))], .0044, .0015, 4)]), MONG, 'goi'+q, tris=int(260*T), voxel=.0013, density=.8, cull=False, occl=False)
J_BIG = joints(True)
@A('luoi', joints(False), tall=.20, reach=.25, azim=15, elev=8, q=76)
def f(F): con(F)
@A('luoito', J_BIG, tall=.20, reach=.25, azim=8, elev=8, q=58)
def f(F): con(F, True)
A.run()
