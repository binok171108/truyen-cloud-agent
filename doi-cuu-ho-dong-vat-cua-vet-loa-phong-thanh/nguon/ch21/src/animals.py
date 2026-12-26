import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch21')
# Cá ngựa đen Hippocampus kuda: mõm ống khá dày, mào nhỏ tròn ngả sau, 11 vòng xương ở thân, đuôi nhiều vòng, không vây đuôi. Trục cọng cỏ nằm ở x = 0, z = 0; đuôi quấn quanh cọng. Đầu hướng +x
X = -.115; R = .0122
TRUC = [(.014, .252, 0, .0125), (.002, .234, 0, .0125), (-.004, .214, 0, .0150), (.000, .192, 0, .0210), (.004, .170, 0, .0255), (.003, .148, 0, .0245), (-.003, .126, 0, .0185), (-.007, .104, 0, .0140), (-.005, .084, 0, .0120), (.006, .063, 0, .0104), (.027, .047, .001, .0092), (.054, .039, .005, .0082), (.084, .0375, .0100, .0072)]
H = [(.115+R*math.sin(t), .0372-.0243*t/(3.3*math.pi), R*math.cos(t), .0068-.0036*t/(3.3*math.pi)) for t in np.linspace(0, 3.3*math.pi, 26)]
C_ = np.array([(p[0]+X, *p[1:]) for p in [tuple(q) for q in rcurve([np.array(t) for t in TRUC+H[:1]], 4)]+H[1:]])
def arc(P):   # (chiều dài dọc trục, khoảng cách tới trục, bán kính tại đó, điểm gần nhất)
    a, b = C_[:-1, :3], C_[1:, :3]; L = np.linalg.norm(b-a, axis=1); S = np.concatenate([[0], np.cumsum(L)]); best = np.full(len(P), 9.); s = np.zeros(len(P)); r = np.zeros(len(P)); q = np.zeros((len(P), 3))
    for i in range(len(a)):
        t = np.clip(((P-a[i]) @ (b[i]-a[i]))/L[i]**2, 0, 1); c = a[i]+t[:, None]*(b[i]-a[i]); d = np.linalg.norm(P-c, axis=1)-(C_[i, 3]*(1-t)+C_[i+1, 3]*t)*.6; m = d < best; best = np.where(m, d, best); s = np.where(m, S[i]+t*L[i], s); r = np.where(m, C_[i, 3]*(1-t)+C_[i+1, 3]*t, r); q[m] = c[m]
    return s, r, q
_c = {}
def vong(P):   # gờ các vòng xương: khoảng cách vòng nhỏ dần về chót đuôi
    s, r, q = arc(P); u = np.where(s < .150, s/.0112, .150/.0112+(1-np.exp(-(s-.150)/.36))*.36/.0098); return np.exp(-(((u % 1)-.5)/.17)**2), s, r, q
def noi(P):
    g, s, r, q = vong(P); d = P-q; a = np.arctan2(d[:, 2], d[:, 0]); k = .55+.75*np.maximum(np.cos(2*a+math.pi/2)**2, np.cos(2*a-math.pi/2)**2)**3*np.where(r > .009, 1, .3)
    return (g-.35)*k*np.clip(r*.082, .0003, .0019)*ss(s, .012, .030)
def gan(f0, disp, e=.0045):   # chỉ tính gờ xương ở sát mặt da cho nhanh
    def f(P): d = f0(P); m = np.abs(d) < e; d = d.copy(); d[m] = d[m]-disp(P[m]) if m.any() else d[m]; return d
    f.prims = getattr(f0, 'prims', None); return f
def con(ten, be, bel, bk, dk, bo):
    J = dict(root=(None, (0, 0, 0)), than=('root', (X-.006, .098, 0)), dau=('than', (X+.004, .238, 0)), lung=('than', (X-.016, .146, 0)), vayA=('dau', (X+.004, .2500, .0150)), vayB=('dau', (X+.004, .2500, -.0150)))
    if bo: J.update(tui=('root', (X+.0265, .104, 0)), nap=('tui', (X+.0265, .104, 0)), mieng=('tui', (X+.034, .1395, 0)))
    @A(ten, J, tall=.32, reach=.185, azim=-14, elev=6, q=80)
    def f(F):
        def nen(P, n, e=0):
            k = mix(be, bk, ss(-P[:, 0]+X+.35*(P[:, 1]-.17)*0+.004*nz3(P, 60, 3)+e, -.004, .022)); k = mix(k, bel, ss(P[:, 0]-X+.003*nz3(P, 70, 5)-e, .006, .024)*.9); return over(k, bk, ss(nz3(P, 46, 7, 2), .28, .62)*.42)
        def than(P, n):
            g, s, r, q = vong(P); k = nen(P, n)*1.0; t = ss(s, .185, .225)[:, None]; tk = mix(be, bk, ss(np.sin(s*62), .05, .75)*.75); k = k*(1-t)+tk*t; k = over(k, '#fff2c4', ss(g, .72, .98)*.42); k = over(k, dk, ss(-g, -.10, -.0)*.42)
            return over(k, '#fffbe8', ss(nz3(P, 210, 9), .55, .72)*.55*ss(P[:, 1], .05, .12))
        W3 = lambda P: (lambda a, b: {'root': 1-a, 'than': a*(1-b), 'dau': b})(ss(P[:, 1], .090, .122)*(P[:, 0] < X+.05), ss(P[:, 1], .222, .242))
        F.part('than', gan(field([cap(tuple(C_[i, :3]), tuple(C_[i+1, :3]), C_[i, 3], C_[i+1, 3]) for i in range(len(C_)-1)]+[(ell((X+.012, .166, 0), .020, .034, .0205), .010)], k=.0025, carve=[ell((X+.0265, .104, 0), .0262, .0357, .0232)] if bo else (), kc=.002), noi), than, tris=5600, voxel=.0016, density=1.25, tint=(.66, .52, .46), weights=W3)
        hx = X
        def dau(P, n):
            k = nen(P, n, .004); x = P[:, 0]-hx; k = over(k, bk, ss(np.sin((x-.05)*430), .35, .9)*ss(x, .052, .060)*.55); k = over(k, bel, ss(-n[:, 1], .1, .8)*.6); d = np.hypot(x-.0365, P[:, 1]-.2680); th = np.arctan2(P[:, 1]-.268, x-.0365)
            k = over(k, dk, ss(np.sin(th*9), .45, .9)*ss(d, .0105, .0125)*ss(-d, -.0215, -.016)*.55); return over(k, '#5a2c24', ss(-np.abs(P[:, 1]-.2452+(x-.1)*.1), -.0013, -.0004)*ss(x, .0995, .1015)*.9)
        F.part('dau', field([ell((hx+.030, .2640, 0), .0255, .0195, .0160, (0, 0, -8)), ell((hx+.014, .2555, 0), .0190, .0180, .0165), (cap((hx+.046, .2595, 0), (hx+.092, .2490, 0), .0104, .0080), .012), (ell((hx+.098, .2475, 0), .0072, .0098, .0088, (0, 0, -12)), .005), (ell((hx+.040, .2790, 0), .0085, .0055, .0120), .006), (ell((hx+.020, .2790, 0), .0110, .0080, .0070), .010)], k=.012, disp=lambda P: .0006*nz3(P, 120, 4)), dau, 'dau', tris=2300, voxel=.0016, density=1.5, tint=(.66, .52, .46))
        F.part('mao', field([cap((hx+.012, .276, 0), (hx+.005, .2868, 0), .0085, .0070)]+[ell((hx+.003+.0068*math.cos(a), .2905+.0024*math.cos(a), .0062*math.sin(a)), .0040, .0044, .0040) for a in np.linspace(0, 2*math.pi, 6)[:-1]], k=.004), lambda P, n: mix(be, '#fff0c0', ss(P[:, 1], .284, .295)*.8), 'dau', tris=520, voxel=.0012, density=1.4)
        for s, k in ((1, 'A'), (-1, 'B')):
            eye3(F, (hx+.0365, .2685, s*.0132), .0098, 'dau', '#c8762c', s, ring=lambda P, n: mix(bel, be, ss(nz3(P, 200), 0, .5)), look=(.32, .22), tris=320)
            c = np.array([hx-.003, .2510, s*.0190]); a0 = math.radians(28*s)
            def quat(P, n, c=c): y = (P[:, 1]-c[1])/.0125; x = -(P[:, 0]-c[0]-.007)/.018; return over(mix('#fff0c0', be, ss(-x, -.8, .0)), dk, ss(np.sin(np.arctan2(y, x+.25)*22), .4, .9)*.45)
            F.part('vay', field([ell(tuple(c), .0095, .0128, .0017, (0, 34*s, 0)), (cap((hx+.006, .2515, s*.0140), tuple(c), .0036, .0024), .003)], k=.002), quat, 'vay'+k, tris=220, voxel=.0011, density=1.4, cull=False, occl=False)
        LG = [(-.014, .168), (-.030, .173), (-.043, .167), (-.049, .153), (-.047, .138), (-.038, .127), (-.024, .124), (-.012, .128)]
        def lg(P, n): x = P[:, 0]-hx; q = np.hypot(x+.008, P[:, 1]-.147); th = np.arctan2(P[:, 1]-.147, -(x+.008)); k = mix('#fff3cc', be, ss(-q, -.034, -.012)); k = over(k, dk, ss(np.sin(th*30), .3, .9)*.40); return over(k, dk, ss(-np.abs(q-.0335), -.0034, -.0016)*.75)
        F.part('lung', field([extr([(x+hx, y) for x, y in LG], .0030)]), lg, 'lung', tris=380, voxel=.0013, density=1.5, cull=False, occl=False)
        if not bo: F.part('hau', field([ell((hx+.0165, .1190, 0), .0060, .0075, .0014, (0, 0, -30))]), '#fff0c4', 'than', tris=110, voxel=.0012, cull=False, occl=False); return
        pc = np.array([hx+.0265, .104, 0]); ngoai = ell(tuple(pc), .0275, .0370, .0245); trong = ell(tuple(pc), .0232, .0326, .0205); O_ = [pc+np.array([a, b, 0]) for a, b in O]
        def vo(P, n):
            k = mix(mix(be, '#ffd884', .35), '#fff0b8', ss(P[:, 0]-pc[0]-.25*(P[:, 1]-pc[1]), -.014, .024)*.85); k = over(k, bk, ss(np.sin((P[:, 1]-.25*P[:, 0])*560), .55, .95)*.20); return over(k, '#fffbe0', ss(nz3(P, 190, 9), .55, .72)*.5)
        def lot(P, n):   # lòng túi: vách hồng, mỗi trứng một ô nhỏ, mạch máu mảnh quanh ô
            di = trong['sdf'](P); k = vo(P, n); face = P[:, 2] > -.0016; w = mix('#f8b4ac', '#ffd6cc', ss(nz3(P, 60), -.4, .6)); D = np.stack([np.hypot(P[:, 0]-o[0], P[:, 1]-o[1]) for o in O_], 1); d = D.min(1); D2 = np.sort(D, 1)
            w = over(w, '#e8848c', ss(-d, -.0066, -.0052)*.75); w = over(w, '#d8404c', ss(-np.abs(d-.0078), -.0010, -.0004)*.85); w = over(w, '#d8404c', ss(-(D2[:, 1]-D2[:, 0]), -.0014, -.0005)*ss(d, .0074, .0080)*.8)
            k = np.where((di < .0012)[:, None], w, k); return np.where((face & (di > .0006))[:, None], mix('#ffe9c0', '#f2a89c', ss(-di, -.0022, -.0008)), k)
        F.part('tui', field([ngoai], carve=[trong], kc=.0008, clip=lambda P: P[:, 2]), lot, 'tui', tris=1900, voxel=.0013, density=1.9, cull=False, occl=False, ao=.0)
        F.part('nap', field([ngoai], carve=[trong], kc=.0008, clip=lambda P: -P[:, 2]), vo, 'nap', tris=1100, voxel=.0014, density=1.2, cull=False, occl=False, ao=.0)
        m = (hx+.034, .1395, 0); F.part('mieng', field([ring(m, .0056, .0024, 'y'), ell((m[0], m[1]-.0004, 0), .0055, .0012, .0055)], k=.001), lambda P, n: mix('#7a3434', '#f8b49c', ss(np.hypot(P[:, 0]-m[0], P[:, 2]), .0028, .0044)), 'mieng', tris=420, voxel=.0008, density=1.5, cull=False, occl=False, ao=0)
O = [(-.0070, .0205), (.0075, .0200), (-.0135, .0065), (.0008, .0062), (.0145, .0055), (-.0080, -.0085), (.0070, -.0092), (-.0002, -.0225)]   # tám ô trong túi (props.py dùng chung)
con('cbo', '#f4b234', '#ffe69c', '#c8762a', '#7a4420', True)
con('cme', '#b06a50', '#f4cca4', '#74403e', '#40242c', False)
if __name__ == '__main__' and 'animals' in sys.argv[0]: A.run()
