import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
from voigeo import *
# Voi châu Á (voi cái, không ngà): tai nhỏ, đầu hai bướu là chỗ cao nhất, lưng dốc về đuôi, một "ngón" ở đầu vòi. voi = thật, voicon = voi con, voito = khổng lồ có ô cửa nhìn vào vòi
A = Beasts('/home/user/book/ch34')
X0, X1, X2, HO, DAT = '#a4a8ba', '#7c8098', '#5c5e78', '#ecbcb4', '#d8a878'
def nhan(P, f=95, s=3): return nz3(P*np.array([1, .8, 1]), f, s)
def da(P, n, bui=.5):   # da xám nhăn, lưng dính bụi đất
    a = nhan(P); b = nhan(P, 210, 9); c = mix(X0, X1, ss(a, -.2, .9)*.30); c = over(c, X2, ss(-np.abs(b), -.05, -.005)*.30); c = over(c, DAT, ss(n[:, 1]+.35*nz3(P, 40, 5), .72, 1.1)*ss(P[:, 1], .17, .22)*bui); return shade(c, n, '#5a4e70', .30)
def khung(kind):
    kt = .66 if kind == 'con' else 1.0; C, s, L, Jv = duong(kt); H = (.102, .206, 0)
    J = dict(root=(None, (0, 0, 0)), than=('root', (-.02, .16, 0)), dau=('than', (.066, .205, 0)), ham=('dau', (.098, .180, 0)), taiA=('dau', (.083, .226, .040)), taiB=('dau', (.083, .226, -.040)), miA=('dau', (.1235, .2130, .0372)), miB=('dau', (.1235, .2130, -.0372)))
    for i in range(NJ): J[f'v{i+1}'] = ('dau' if i == 0 else f'v{i}', (*Jv[i], 0))
    J['ngon'] = (f'v{NJ}', (C[-1][0]+.0085*(kt**.5), C[-1][1]+.004, 0))
    if kind != 'to':
        J.update(duoi=('than', (-.121, .188, 0)), duoi2=('duoi', (-.132, .130, 0)))
        for t, x in (('S', -.080),):
            for n, z in (('A', .032), ('B', -.032)): J[f'chan{t}{n}'] = ('than', (x, .135, z)); J[f'goi{t}{n}'] = (f'chan{t}{n}', (x+.002, .072, z))
    for n, z in (('A', .034), ('B', -.034)): J[f'chanT{n}'] = ('than', (.046, .140, z)); J[f'goiT{n}'] = (f'chanT{n}', (.046, .070, z))
    if kind == 'to':
        E_ = np.vstack([Jv, C[-1]])
        for i in range(2, 9): J[f'n{i+1}'] = (f'v{i+1}', (*E_[i+1], 0))
    return J, C, s, L, Jv, kt
def lam(kind):
    J, C, S, L, Jv, kt = khung(kind); T = dict(lon=.80, con=.50, to=1.25)[kind]; TX = dict(lon=1.0, con=1.0, to=1.3)[kind]; con, to = kind == 'con', kind == 'to'; kr = .86 if con else 1.0; bu = .25 if to else .55
    d1 = lambda P, n: da(P, n, bu)
    def gan(P):   # gần đường vòi: s dọc vòi, u lệch về mặt trên (trước), khoảng cách trong mặt phẳng
        best = np.full(len(P), 9.); s = np.zeros(len(P)); u = np.zeros(len(P)); p = P[:, :2]
        for i in range(len(C)-1):
            a, b = C[i], C[i+1]; v = b-a; l = np.linalg.norm(v); v = v/l; w = p-a; t = w @ v; tc = np.clip(t, -9 if i == 0 else 0, 9*(i == len(C)-2)+l); q = w-np.outer(tc, v); d = np.linalg.norm(q, axis=1)+np.where((t < 0)*(i > 0)+(t > l)*(i < len(C)-2), 1e-7, 0); m = d < best; best = np.where(m, d, best); s = np.where(m, S[i]+tc, s); u = np.where(m, q @ np.array([-v[1], v[0]]), u)
        return s, u, best
    R = lambda s: ban(s, L, kr)
    @A({'lon': 'voi', 'con': 'voicon', 'to': 'voito'}[kind], J, tall=.31, reach=.21, tex=512 if con else 1024, azim=-28, elev=8, q=82)
    def f(F):
        body = [ell((-.030, .172, 0), .088, .058, .056), ell((.038, .172, 0), .048, .056, .051), ell((-.084, .166, 0), .040, .050, .049), ell((-.022, .150, 0), .072, .046, .052)]
        ch = [('T', .046, .046, .046, .0255, .0215)]+([] if to else [('S', -.080, -.078, -.084, .0290, .0220)])
        dui = [cap((x, .140, sg*(.030 if t == 'T' else .028)), (xk, .070, sg*(.034 if t == 'T' else .032)), r0, r1) for t, x, xk, xf, r0, r1 in ch for sg in (1, -1)]
        def wthan(P):
            W = {'than': np.ones(len(P))}; k = ss(-P[:, 1], -.142, -.098)
            for t, x, *_ in ch:
                for nm, sg in (('A', 1), ('B', -1)): w = k*((P[:, 0] > -.02) == (t == 'T'))*(P[:, 2]*sg > 0)*ss(np.abs(P[:, 2]), .004, .014); W[f'chan{t}{nm}'] = w; W['than'] = W['than']-w
            return W
        F.part('than', field(body+[(q, .020) for q in dui], k=.03, clip=(lambda P: -.052-P[:, 0]) if to else None), d1, None, tris=int(2500*T*(.62 if to else 1)), voxel=.0034, density=.85*TX, weights=wthan)
        F.part('co', field([cap((.034, .188, 0), (.094, .204, 0), .050, .040)], k=.01), d1, None, tris=int(340*T), voxel=.0034, density=.8*TX, weights=blend('than', 'dau', 0, .045, .085), cull=False)
        # đầu hai bướu
        skull = [ell((.099, .211, 0), .043, .044, .038), ell((.092, .250, .0185), .027, .026, .0205), ell((.092, .250, -.0185), .027, .026, .0205), cap((.112, .222, 0), (.137, .202, 0), .034, .0335), ell((.106, .188, .017), .028, .026, .020), ell((.106, .188, -.017), .028, .026, .020)]
        def cdau(P, n):
            c = d1(P, n); x, y, z = P[:, 0], P[:, 1], np.abs(P[:, 2]); c = over(c, HO, ss(x-.05*nz3(P, 60, 4), .118, .150)*.42*ss(-y, -.225, -.19)); c = over(c, X2, soft(np.abs(e2(x, y, .1235, .2130, .0125, .0108)), .0016)*.4*(z > .02)); c = over(c, '#4a3c50', soft(np.abs(e2(x, y, .078, .2205, .0045, .008))-.0006, .001)*0)
            return over(c, '#c8607a', ss(-n[:, 1], .55, .95)*ss(x, .112, .120)*ss(-y, -.186, -.176))   # vòm miệng hồng
        F.part('dau', field(skull, k=.017), cdau, 'dau', tris=int(1300*T), voxel=.0024, density=1.1*TX)
        F.part('ham', field([cap((.098, .176, 0), (.128, .154, 0), .0215, .0130), cap((.128, .154, 0), (.146, .150, 0), .0125, .0066)], k=.008), lambda P, n: over(over(d1(P, n), HO, ss(P[:, 0], .118, .138)*.6), '#d8708a', ss(n[:, 1], .45, .8)), 'ham', tris=int(330*T), voxel=.0021, density=1.1*TX, cull=False)
        for s_ in (1, -1):
            eye3(F, (.1235, .2130, s_*.0362), .0080 if not con else .0090, 'dau', '#8a5a28', s_, ring='#5a586e', look=(.35, .15), tris=int(240*max(T, .7)))
            F.part('long', field([cap((.1175+.0032*j, .2196-.0007*abs(j-1.6), s_*.0400), (.1165+.0044*j, .2228-.0008*abs(j-1.6), s_*.0455), .0008, .0004) for j in range(4)], k=.0008), '#3a3040', 'dau', tris=80, voxel=.0009, cull=False, occl=False)
            if not con: F.part('mimat', field([ell((.1235, .2130, s_*.0364), .0096, .0096, .0080)]), lambda P, n: mix(X0, X1, ss(P[:, 1], .211, .218)), 'miA' if s_ > 0 else 'miB', tris=120, voxel=.0012, cull=False, occl=False)
            # tai nhỏ, chóp dưới nhọn, mép trên hơi gập
            pl = lambda P, s_=s_: P[:, 2]*s_-(.0405+(.086-P[:, 0])*.30+.10*np.clip(P[:, 1]-.236, 0, 1)*3+.004*np.sin((P[:, 1]-.18)*70)*np.clip((.075-P[:, 0])/.03, 0, 1))
            q = 1.12 if con else 1.0; sh = [((.064, .225), .0325*q, .0285*q, 0), ((.060, .199), .0195*q, .0345*q, -14)]
            def tai(P, pl=pl, sh=sh):
                d = None
                for (cx, cy), a, b, ro in sh: e = e2(P[:, 0], P[:, 1], cx, cy, a, b, ro); d = e if d is None else smin(d, e, .012)
                return np.maximum(d, np.abs(pl(P))-.0021)
            def ctai(P, n, s_=s_): c = mix(d1(P, n), X2, .10); e = np.minimum(1, ss(-P[:, 0]+.5*(P[:, 1]-.2)*0+.012*nz3(P, 90, 6), -.064, -.040)); return over(c, HO, e*.55*(.6+.5*(n[:, 2]*s_ > 0)))
            F.part('tai', field([sdf(tai)]), ctai, 'taiA' if s_ > 0 else 'taiB', tris=int(420*T), voxel=.0017, density=1.1*TX, cull=False, occl=False, box=((.030, .160, min(s_*.030, s_*.072)), (.100, .262, max(s_*.030, s_*.072))))
        if con: F.part('toc', field([cap((.092+.010*math.cos(k*2.4), .2735-.002*(k % 3), .020*math.sin(k*2.4)), (.086+.018*math.cos(k*2.4), .291-.003*(k % 3), .028*math.sin(k*2.4)), .0017, .0006) for k in range(14)], k=.001), '#8a5c48', 'dau', tris=300, voxel=.0012, cull=False, occl=False)
        # vòi: mười khớp, da nhăn từng vòng
        Pt = [(*C[i], 0) for i in range(0, len(C), 2)]+([] if (len(C)-1) % 2 == 0 else [(*C[-1], 0)]); Sr = [S[i] for i in range(0, len(C), 2)]+([] if (len(C)-1) % 2 == 0 else [S[-1]])
        tube_ = field([cap(Pt[i], Pt[i+1], float(R(Sr[i])), float(R(Sr[i+1]))) for i in range(len(Pt)-1)]+[ell((C[-1][0]-.0050*kr, C[-1][1]+.001, 0), .0098*kr, .0080*kr, .0125*kr)], k=.004)
        sA, sB = .052, .178; tip = C[-1]
        def cua(P): s, u, d = gan(P); r = R(s); sm = np.clip(s, sA, sB); return np.hypot(np.hypot(u, P[:, 2]-.66*r), (s-sm)*1.0)-.60*r, s, u, d, r
        def voi_(P):
            d = tube_(P); s, u, dd = gan(P); rn = np.hypot(dd, P[:, 2]); d = d+.0007*ss(np.sin(s*2*math.pi/.0082), .55, .95)*(.5+.5*ss(u, -.01, .01)); d = np.maximum(d, tip[1]-.0065-P[:, 1])
            if to: d = np.maximum(d, -cua(P)[0])
            return d
        def cvoi(P, n):
            s, u, dd = gan(P); r = R(s); c = d1(P, n); ring_ = ss(np.sin(s*2*math.pi/.0082+.5*nz3(P, 60, 7)), .50, .92)*(.35+.65*ss(u/r, -.7, .4)); c = over(c, X2, ring_*.62); c = over(c, HO, ss(s+.02*nz3(P, 50, 8), L*.78, L*1.05)*.50); c = over(c, HO, ss(-s+.02*nz3(P, 70, 2), -.035, .01)*.3)
            en = (n[:, 1] < -.6)*(P[:, 1] < tip[1]+.002); c = over(c, '#f2b0ac', en*1.0); [None for _ in ()]; z_ = np.abs(P[:, 2]); c = over(c, '#5a3048', en*soft(np.hypot((P[:, 0]-tip[0])*1.0, z_-.0052*kr)-.0036*kr, .0008))
            if to:
                w, s, u, d, r = cua(P); rl = np.hypot(d, P[:, 2])/r; trong = ss(-w, -.0014, -.0004); q = mix('#ff9c98', '#d84c64', ss(np.sin(rl*70), -.1, .6)*.75); q = over(q, '#a83c5c', ss(-rl, -.70, -.52)*.90); q = over(q, '#e87c8c', ss(np.sin(s*640), .55, .95)*ss(-rl, -.70, -.52)*.55); q = over(q, '#ffe6c8', ss(rl, .90, .955)); c = over(c, q, trong); c = over(c, '#ffe6c8', soft(np.abs(w-.0004)-.0009, .0006)*(P[:, 2] > 0)*ss(rl, .90, .95))
            return c
        def wv(P):
            s, _, _ = gan(P); g = np.clip(s/L*NJ, -.5, NJ)-.5; W = {f'v{i+1}': np.zeros(len(P)) for i in range(NJ)}; W['dau'] = np.zeros(len(P)); nm = ['dau']+[f'v{i+1}' for i in range(NJ)]; k = np.floor(g).astype(int); t = ss(g-k, .08, .92)
            for i in range(-1, NJ):
                a, b = nm[max(0, i+1)], nm[min(NJ, i+2)]; W[a] = W[a]+np.where(k == i, 1-t, 0); W[b] = W[b]+np.where(k == i, t, 0)
            return W
        F.part('voi', voi_, cvoi, None, tris=int(2100*T*(1.1 if to else 1)), voxel=.0019, density=1.25*TX, weights=wv, cull=False, box=((.095, tip[1]-.012, -.040), (.222, .245, .040)), occl=False)
        o = np.array(J['ngon'][1][:2]); F.part('ngon', field([cap((o[0]-.001, o[1]+.007, 0), (o[0]+.0005, o[1]-.006, 0), .0064*kr, .0052*kr), cap((o[0]+.0005, o[1]-.006, 0), (o[0]-.002, o[1]-.0185, 0), .0050*kr, .0026*kr)], k=.004), lambda P, n: mix(mix(X0, HO, .55), '#f6c4bc', ss(-P[:, 1], -o[1]+.004, -o[1]+.016)), 'ngon', tris=int(190*max(1, T)), voxel=.0011, density=1.2*TX, cull=False, occl=False)
        if to:   # nước dâng từng khúc trong ô cửa
            E_ = np.vstack([Jv, C[-1]])
            for i in range(2, 9):
                s0, s1 = i*L/NJ, (i+1)*L/NJ; a, b = max(s0, sA-.002)-.0015, min(s1, sB+.002)+.0015
                def nuoc(P, a=a, b=b): s, u, d = gan(P); r = R(s); w = np.hypot(u, P[:, 2]-.60*r)-.545*r; return np.maximum(np.maximum(w, np.hypot(d, P[:, 2])-.90*r), np.maximum(a-s, s-b))
                m = (E_[i]+E_[i+1])/2; F.part(f'n{i+1}', field([sdf(nuoc)]), lambda P, n: (lambda g: over(mix('#2f8fd0', '#7cd0f4', ss(P[:, 2]/R(g[0]), .3, .95)), '#d8f6ff', ss(np.sin(g[0]*420+g[1]*160), .80, .97)*.8))(gan(P)), f'n{i+1}', tris=120, voxel=.0017, box=((m[0]-.030, m[1]-.024, 0), (m[0]+.030, m[1]+.024, .034)), cull=False, occl=False, density=.9)
        # chân cột, móng: trước năm, sau bốn
        for t, x, xk, xf, r0, r1 in ch:
            for nm, sg in (('A', 1), ('B', -1)):
                z = sg*(.034 if t == 'T' else .032)
                def cch(P, n): c = d1(P, n); c = over(c, X2, ss(np.sin(P[:, 1]*520+3*nz3(P, 40)), .80, .98)*ss(-np.abs(P[:, 1]-.062), -.020, -.006)*.28); return over(c, DAT, ss(-P[:, 1]+.01*nz3(P, 60), -.032, -.004)*.55)
                F.part('cang', field([cap((xk, .072, z), (xf, .020, z), r1*1.05, .0208), (cyl((xf+.001, .002, z), (xf+.001, .018, z), .0242, .0222), .006)], k=.006), cch, f'goi{t}{nm}', tris=int(330*T), voxel=.0024, density=.9*TX, cull=False, occl=False, ao=.25)
                N_ = 5 if t == 'T' else 4; F.part('mong', field([ell((xf+.001+.0228*math.cos(a), .0076, z+.0228*math.sin(a)), .0056, .0068, .0056) for a in np.linspace(-1.35, 1.35, N_)]), lambda P, n: mix('#f4e6d4', '#d8bca8', ss(-P[:, 1], -.007, -.002)), f'goi{t}{nm}', tris=int(150*max(T, .6)), voxel=.0014, cull=False, occl=False)
        if not to:
            F.part('duoi', field([cap((-.119, .192, 0), (-.131, .132, 0), .0074, .0046)], k=.004), d1, 'duoi', tris=110, voxel=.0017, cull=False)
            F.part('chum', field([cap((-.131, .134, 0), (-.134, .098, 0), .0044, .0036), cap((-.134, .104, 0), (-.136, .076, 0), .0072, .0018)], k=.006), lambda P, n: mix(X1, '#453a4c', ss(-P[:, 1], -.112, -.100)), 'duoi2', tris=140, voxel=.0016, cull=False)
[lam(k) for k in ('lon', 'con', 'to')]
# khoanh vòi cắt ngang (đường kính .3): hai lỗ mũi, cơ tỏa nan hoa, các bó cơ chạy dọc, da nhăn; ba lớp sáng để bé tìm
JK = dict(root=(None, (0, 0, 0)), dia=('root', (0, .20, 0)), mui=('dia', (0, .20, .042)), doc=('dia', (0, .20, .042)), hoa=('dia', (0, .20, .042)))
RK, CY = .135, .20
def pol(P): x, y = P[:, 0], P[:, 1]-CY; return x, y, np.hypot(x, y), np.arctan2(y, x)
def lo(x, y): return np.hypot((np.abs(x)-.030)*1.15, y)-.0225      # hai lỗ mũi hai bên vách ngăn
DB = [(r*math.cos(a), r*math.sin(a), rr) for r, m, rr, ph in ((.0935, 26, .0088, 0), (.1125, 32, .0080, .1)) for a in np.linspace(0, 2*math.pi, m+1)[:-1]+ph]
@A('khoanh', JK, tall=.36, reach=.17, tex=1024, azim=-14, elev=6, q=86)
def f(F):
    def dia(P): x, y, r, a = pol(P); R_ = RK+.0020*np.sin(a*46)+.0016*np.sin(a*23+1); return np.maximum(np.maximum(r-R_, np.abs(P[:, 2])-.040), -lo(x, y))
    def mau(P, n):
        x, y, r, a = pol(P); mat = n[:, 2] > .5; sp = ss(np.sin(a*30+.6*np.sin(r*90)), -.25, .45); c = mix('#e0566a', '#ffb0a4', sp)   # nan hoa: tỏa từ hai lỗ mũi ra ngoài
        dl = np.min(np.stack([np.hypot(x-p, y-q)-w for p, q, w in DB], 1), 1); c = over(c, '#ffd0b8', ss(r, .0815, .0835)); c = over(c, '#c23c58', soft(dl, .0009)); c = over(c, '#ee7480', soft(dl+.0030, .0016)); c = over(c, '#fff0dc', ss(r, .1225, .1238)); c = over(c, X0, ss(r, .1262, .1272)); c = over(c, '#fff0dc', soft(lo(x, y)-.0048, .0008)); c = over(c, '#f08a98', soft(lo(x, y)-.0026, .0008))
        return np.where(mat[:, None], c, np.where((lo(x, y) < .004)[:, None], mix('#c8506c', '#7c2c4c', ss(-P[:, 2], -.03, .03)), over(da(P, n, 0), X2, ss(np.sin(a*46), .5, .95)*.6)))
    F.part('dia', field([sdf(dia)]), mau, 'dia', tris=2300, voxel=.0034, box=((-.145, .055, -.044), (.145, .345, .044)), density=1.25, cull=False, occl=False)
    V = lambda P, n: mix('#ffb81c', '#fff0a0', ss(n[:, 1]+n[:, 2], -.2, 1.3))
    F.part('mui', field([sdf(lambda P: (lambda x, y: np.hypot(lo(x, y)-.0062, P[:, 2]-.041)-.0030)(*pol(P)[:2]))]), V, 'mui', tris=500, voxel=.0019, box=((-.066, .160, .034), (.066, .240, .048)), cull=False, occl=False)
    F.part('doc', field([ell((p, CY+q, .0405), w*.95, w*.95, .0052) for p, q, w in DB[:26]]), V, 'doc', tris=900, voxel=.0022, cull=False, occl=False, density=.5)
    F.part('hoa', field([cap((.066*math.cos(a), CY+.052*math.sin(a), .041), (.0800*math.cos(a), CY+.0800*math.sin(a), .041), .0022, .0036) for a in np.linspace(0, 2*math.pi, 25)[:-1]]), V, 'hoa', tris=700, voxel=.0019, cull=False, occl=False, density=.5)
    F.part('de', lambda P: np.maximum(np.maximum(np.abs(P[:, 0])-.118-.02*(P[:, 1] < .03), np.maximum(np.abs(P[:, 2])-.050, np.maximum(-P[:, 1], P[:, 1]-.105))), -(np.hypot(P[:, 0], P[:, 1]-CY)-RK-.0042)), lambda P, n: mix('#c88c54', '#e8b87c', ss(nz3(P*np.array([.4, 3, 3]), 40, 2), -.4, .6)), 'root', tris=420, voxel=.0030, box=((-.145, -.004, -.054), (.145, .110, .054)), cull=False, density=.7)
if __name__ == '__main__': A.run()
