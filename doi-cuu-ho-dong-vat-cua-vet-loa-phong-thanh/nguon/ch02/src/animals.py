import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch02')
# Tắc kè hoa báo đực (Furcifer pardalis) đậu trên cành ngang: trục cành nằm đúng y = 0, bán kính cành .011. Ba bộ da trùng khít nhau: lúc yên, lúc hăng (…V), lúc sẫm (…S) để chồng lên rồi hiện dần
J = dict(root=(None, (0, 0, 0)), than=('root', (0, .070, 0)), dau=('than', (.086, .098, 0)), matA=('dau', (.128, .116, .016)), matB=('dau', (.128, .116, -.016)), duoi=('than', (-.098, .064, 0)))
DA = dict(tacke=dict(a='#4cc05e', b='#239070', bar='#1c7c9e', so='#e2fae6', ac='#e8604c', be='#b4e884', li='#f8f4b8', ma='#7cd06a', cr='#d8f4c8', vo='#2c8c74', ve='#2c8aa8'),
          tackeV=dict(a='#ffd63a', b='#ff9a28', bar='#e4452c', so='#fffdf0', ac='#e4452c', be='#fff0a0', li='#ffffff', ma='#ffb52e', cr='#fff6d0', vo='#f07a28', ve='#e4452c'),
          tackeS=dict(a='#626655', b='#454a4a', bar='#2d2c38', so='#98a084', ac='#5c4040', be='#83856f', li='#a0a48c', ma='#6c7060', cr='#7c806c', vo='#3c4040', ve='#34333e'))
def con(name, C):
    @A(name, J, tall=.17, reach=.225, azim=-22, elev=8)
    def f(F):
        nut = lambda P, c, k=.20: mix(c, '#ffffff', ss(np.sin(P[:, 0]*1500+np.sin(P[:, 1]*700)*1.2)*np.sin(P[:, 1]*1500)*np.where(np.abs(P[:, 2]) > .004, 1, .4), .25, .8)*k)     # vảy hạt li ti
        body = [ell((0, .080, 0), .080, .043, .027), ell((-.008, .094, 0), .064, .034, .019), ell((.058, .086, 0), .036, .036, .023), ell((-.074, .068, 0), .036, .028, .018)]; fb = field(body, k=.022)
        def mau(P, n):
            x, y = P[:, 0], P[:, 1]; c = mix(C['a'], C['b'], ss(nz3(P, 34, 3, 2)+(y-.085)*9, -.35, .55)*.75); c = mix(c, C['be'], ss(-(y-.052-.004*np.sin(x*90)), -.006, .010)*.8); w = .0065+.0035*ss(y, .05, .11)
            for k, bx in enumerate((.052, .019, -.014, -.047, -.080)): d = np.abs(x-bx+(y-.08)*.28+.0035*nz3(P, 60, 7+k))-w; c = over(c, C['bar'], soft(d, .0022)*ss(y, .046, .062)*.92); c = over(c, C['ac'], soft(np.abs(d+w*.35)-.0012, .001)*ss(y, .058, .07)*ss(nz3(P, 160, 4), -.1, .3)*.8)
            s = np.abs(y-.088+(x-.0)*(-.09)+.0016*np.sin(x*190))-.0036*(1-ss(np.abs(x), .070, .094)); c = over(c, C['so'], soft(s, .0012)*(np.abs(P[:, 2]) > .008)); return nut(P, c)
        F.part('than', fb, mau, 'than', tris=2000, voxel=.0021, density=1.15, tint=(.6, .62, .68))
        def top(x):
            ys = np.linspace(.16, .06, 201); d = fb(np.stack([np.full(201, x), ys, np.zeros(201)], 1)); i = np.argmax(d < 0); return ys[i]
        gai = [cap((x, top(x)-.002, 0), (x-.0035, top(x)+.0062-.003*abs(x)/.09, 0), .0030, .0010) for x in np.linspace(.082, -.092, 21)]
        F.part('gai', field(gai, k=.001), C['cr'], 'than', tris=620, voxel=.0013, cull=False, occl=False)
        # đầu: mào thấp phía sau, mõm ngắn có hai gờ nhỏ
        H = [ell((.122, .108, 0), .033, .024, .020), ell((.150, .102, 0), .024, .014, .0135), ell((.136, .090, 0), .032, .0095, .0135), ell((.100, .124, 0), .027, .017, .0095, (0, 0, -28)), (ell((.090, .096, 0), .030, .030, .020), .02)] + [(ell((.168, .110, s*.0065), .0095, .0045, .0035, (0, 0, 14)), .006) for s in (1, -1)]
        def dau(P, n):
            x, y = P[:, 0], P[:, 1]; c = mix(C['a'], C['vo'], ss(nz3(P, 40, 5, 2)+(y-.112)*22, -.2, .7)*.7); c = mix(c, C['be'], ss(-(y-.087), -.004, .006)*.7); r = np.hypot(x-.128, y-.116); th = np.arctan2(y-.116, x-.128)
            c = over(c, C['ve'], soft(np.abs(((th/(2*math.pi)*9+.25) % 1)-.5)*r*.55-.0013, .0008)*ss(-r, -.040, -.030)*.85); m = np.abs(y-(.0905+.0030*np.sin((x-.115)*60)))-.0008; c = over(c, C['li'], soft(np.abs(y-.0945-.0030*np.sin((x-.115)*60))-.0028, .0008)*ss(x, .108, .116)*.9); c = over(c, '#4a2c34', soft(m, .0005)*ss(x, .108, .114)); c = over(c, '#3c2a34', soft(np.hypot(x-.170, y-.103)-.0016, .0006)); return nut(P, c, .14)
        F.part('dau', field(H, k=.012), dau, 'dau', tris=1500, voxel=.0017, density=1.5, tint=(.6, .62, .68))
        F.part('mao', field([cap((.082+.004*k, .134+.0016*k-.0004*k*k, 0), (.078+.004*k, .1385+.0016*k-.0004*k*k, 0), .0026, .0009) for k in range(6)], k=.001), C['cr'], 'dau', tris=170, voxel=.0012, cull=False, occl=False)
        F.part('cam', field([cap((.148-.011*k, .0835-.0006*k, 0), (.146-.011*k, .0765+.0005*k, 0), .0026, .0009) for k in range(6)], k=.001), C['cr'], 'dau', tris=170, voxel=.0012, cull=False, occl=False)
        for s, b in ((1, 'matA'), (-1, 'matB')):   # mắt hình nón phủ da, chỉ hở con ngươi
            c0 = np.array([.128, .116, s*.016]); 
            def mat(P, n, s=s, c0=c0):
                q = P-c0; r = np.hypot(q[:, 0]-.0015, q[:, 1]); out = ss(q[:, 2]*s, .002, .006); c = mix(C['ma'], C['vo'], ss(np.sin(r*1500), .1, .9)*.40); c = over(c, C['so'], soft(np.abs(r-.0086)-.0008, .0006)*out); c = over(c, '#1a1420', soft(r-.0070, .0005)*out); c = over(c, '#ffffff', soft(np.hypot(q[:, 0]-.0040, q[:, 1]-.0026)-.0021, .0004)*out); return over(c, '#ffffff', soft(np.hypot(q[:, 0]+.0016, q[:, 1]+.0030)-.0010, .0004)*out*.9)
            F.part('mat', field([ell(tuple(c0), .0150, .0148, .0125), ell(tuple(c0+np.array([0, 0, s*.008])), .0100, .0098, .0095)], k=.008), mat, b, tris=560, voxel=.0012, density=2.3, cull=False, occl=False)
        def chi(c1, pts):   # khoanh màu dọc chân
            def g(P, n):
                k = np.sin((P[:, 1]*1.0+np.abs(P[:, 2])*.5)*330); c = mix(C['a'], C['b'], ss(nz3(P, 60, 9), -.1, .6)*.6); return nut(P, over(c, c1, ss(k, .35, .75)*.75), .14)
            return g
        for s in (1, -1):   # chân: đùi, cẳng, bàn chân chia hai bên như cái kẹp (trước: ngoài 2 trong 3 · sau: ngoài 3 trong 2)
            for hip, kn, fx, out in (((.056, .070, s*.018), (.040 if s > 0 else .018, .044, s*.034), .074 if s > 0 else .030, 2), ((-.066, .062, s*.014), (-.040 if s > 0 else -.022, .044, s*.034), -.072 if s > 0 else -.040, 3)):
                wr = (fx, .018, s*.012); F.part('chan', field([cap(hip, kn, .0115, .0082), cap(kn, wr, .0080, .0062)], k=.006), chi(C['bar'], None), 'root', tris=300, voxel=.0016, cull=False, tint=(.6, .62, .68))
                ng = []; 
                for sd, nt in ((s, out), (-s, 5-out)):
                    for t in range(nt): dx = (t-(nt-1)/2)*.0074; ng += [cap((fx+dx*.5, .0165, sd*.006), (fx+dx, .0050, sd*.0158), .0042, .0036), cap((fx+dx, .0050, sd*.0158), (fx+dx*1.1, -.0090, sd*.0125), .0037, .0024)]
                F.part('ban', field(ng, k=.0018), lambda P, n: nut(P, mix(mix(C['a'], C['be'], .45), C['so'], ss(-P[:, 1], .0035, .0085)), .1), 'root', tris=520, voxel=.0012, cull=False, tint=(.6, .62, .68))
        cx, cy = -.163, .058; T = [(-.080, .066, 0), (-.104, .068, 0), (-.122, .078, 0)] + [(cx+r*math.cos(a), cy+r*math.sin(a), .002*k/14) for k, (a, r) in enumerate(zip(np.radians(np.linspace(68, 640, 16)), np.linspace(.0375, .0075, 16)))]
        T = curve(T, 3); m = len(T); L = np.array(T); R_ = [(.0150-.0118*(i/(m-1))**.62) for i in range(m)]
        def duoi(P, n):
            i = np.argmin(((P[:, None, :2]-L[None, :, :2])**2).sum(2), 1); t = i/(m-1); c = mix(C['a'], C['b'], ss(nz3(P, 50, 6), -.1, .6)*.6); ds = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]); q = ds[i]; j = np.minimum(i+1, m-1); d = L[j]-L[np.maximum(i-1, 0)]; d /= np.linalg.norm(d, axis=1)[:, None]+1e-9; q = q+((P-L[i])*d).sum(1); return nut(P, over(c, C['bar'], ss(np.sin(q*250), .25, .6)*.9), .14)
        F.part('duoi', field([cap(T[i], T[i+1], R_[i], R_[i+1]) for i in range(m-1)], k=.0012), duoi, 'duoi', tris=1500, voxel=.0017, density=1.2, cull=False, occl=False)
for nm, C in DA.items(): con(nm, C)
# Mảnh da cắt ngang phóng to: lớp da, hạt đen, bốn hàng tinh thể nhỏ (xích gần, giãn xa), lớp tinh thể to nằm yên. Hai bản trùng khít: xanh và vàng cam
NC, NR = 7, 4; X0, Y0 = .0277, .0246
KJ = dict(root=(None, (0, 0, 0)), den=('root', (0, .2262, .004))); KJ.update({f'k{r}{c}': ('root', ((c-3)*X0, .1500+(r-1.5)*Y0, .010)) for r in range(NR) for c in range(NC)})
DM = dict(manhda=dict(da='#4cc05e', d2='#239070', k='#2fb6dc', k2='#1a7cb4', h='#d4f4ff'), manhdaV=dict(da='#ffc42e', d2='#ff8a28', k='#ffcf3c', k2='#f2922a', h='#fff8d0'))
def manh(name, C):
    @A(name, KJ, tall=.30, reach=.20, azim=-12, elev=6)
    def f(F):
        def nen(P, n): y = P[:, 1]; c = mix('#f2a898', '#e6d6f2', ss(y, .016, .020)); c = mix(c, '#fff4e0', ss(y, .0865, .0885)); c = mix(c, '#ffe2d2', ss(y, .2155, .2175)); return mix(c, '#ffffff', ss(nz3(P, 60, 2), .1, .8)*.25)
        F.part('nen', field([box((0, .124, -.017), .134, .122, .013, .010)]), nen, 'root', tris=260, voxel=.0045, cull=False, occl=False)
        F.part('da', field([box((0, .2500, -.006), .138, .0115, .024, .009)] + [ell((x, .262, z), .0100, .0052, .0092) for x in np.linspace(-.124, .124, 13) for z in (-.018, -.002, .012)], k=.004), lambda P, n: mix(mix(C['da'], C['d2'], ss(nz3(P, 30, 4, 2), -.1, .6)*.6), '#ffffff', ss(n[:, 1]+P[:, 1]*20-5.1, .7, 1.4)*.35), 'root', tris=900, voxel=.0024, cull=False, occl=False)
        F.part('den', field([ell((x, .2262+.0012*(k % 2), .004), .0100, .0066, .0062) for k, x in enumerate(np.linspace(-.118, .118, 11))]), lambda P, n: mix('#2c2433', '#6a5a78', ss(n[:, 1]+n[:, 2]*.5, .4, 1.2)), 'den', tris=420, voxel=.0018, cull=False, occl=False)
        g = np.random.default_rng(4)
        for i, (x, y) in enumerate([(-.112, .040), (-.076, .062), (-.040, .036), (-.004, .064), (.034, .038), (.070, .064), (.108, .042), (-.114, .073), (.112, .074)]):
            F.part('to', field([box((x, y, .008), .0150 if i < 7 else .010, .0105 if i < 7 else .007, .009, .0045, (0, 0, float(g.uniform(-38, 38))))]), lambda P, n: mix('#a894cc', '#f0e6ff', ss(n[:, 1]*.6+n[:, 0]*.3+n[:, 2]*.4, -.2, .9)), 'root', tris=120, voxel=.0020, cull=False, occl=False)
        for r in range(NR):
            for c in range(NC):
                x, y, z = KJ[f'k{r}{c}'][1]
                F.part('k', field([box((x, y, z), .0104, .0092, .0085, .0040)]), lambda P, n, x=x, y=y: over(mix(C['k2'], C['k'], ss(n[:, 1]*.6+n[:, 2]*.5+n[:, 0]*-.2, -.2, .55)), C['h'], np.maximum(soft(seg2(P[:, 0]-x, P[:, 1]-y, [(-.0062, .0048), (.0010, .0048)], .0011), .0006), soft(np.hypot(P[:, 0]-x+.0062, P[:, 1]-y-.0008)-.0010, .0005))*ss(n[:, 2], .3, .6)), f'k{r}{c}', tris=110, voxel=.0018, cull=False, occl=False, density=1.4)
        # khung kính lúp bằng đồng, tay cầm chỉ về phía bạn tắc kè hoa
        q = [(-.150, .010), (-.150, .262), (-.134, .278), (.134, .278), (.150, .262), (.150, .010), (.134, -.006), (-.134, -.006)]; Q = [(a, b, -.012) for a, b in q]
        F.part('khung', field([cap(Q[i], Q[(i+1) % 8], .0085) for i in range(8)], k=.003), lambda P, n: mix('#b8782c', '#ffe08a', ss(n[:, 1]*.6+n[:, 2]*.6, -.2, .9)), 'root', tris=560, voxel=.0026, box=((-.17, -.02, -.026), (.17, .295, .002)), cull=False, occl=False)
        F.part('tay', field([cap((-.140, .000, -.012), (-.172, -.034, -.012), .0085, .0085), cap((-.160, -.021, -.012), (-.186, -.049, -.012), .0125, .0140)], k=.004), lambda P, n: mix('#3c80a6', '#8ed0e8', ss(n[:, 1]*.6+n[:, 2]*.5, 0, .9)), 'root', tris=160, voxel=.0024, box=((-.21, -.07, -.03), (-.13, .015, .01)), cull=False, occl=False)
for nm, C in DM.items(): manh(nm, C)
# Ba tấm hình tâm trạng: bình tĩnh, hăng hái, chịu thua
TJ = dict(root=(None, (0, 0, 0)), t1=('root', (-.115, .052, 0)), t2=('root', (0, .052, 0)), t3=('root', (.115, .052, 0)))
@A('the3', TJ, tall=.11, reach=.18, azim=0, elev=4)
def f(F):
    for nm, x0, a, b, bg, v in (('t1', -.115, '#3fb45c', '#1c7c9e', '#e4f6fb', '#3c80a6'), ('t2', 0, '#ffc62e', '#e4452c', '#fff3d8', '#e8604c'), ('t3', .115, '#5c6054', '#2d2c38', '#f0eaf4', '#6c6484')):
        def ve(P, n, x0=x0, a=a, b=b, bg=bg, v=v, nm=nm):
            x, y = (P[:, 0]-x0)/.05, (P[:, 1]-.052)/.05; r = np.hypot(x, y); c = np.tile(hexrgb(bg), (len(P), 1)); s = .035; f_ = ss(n[:, 2], .3, .6); dy = -.10 if nm == 't3' else .0
            c = over(c, '#a8744c', soft(np.abs(y+.42)-.045, s)*(r < .84)); body = np.minimum(e2(x, y, -.05, -.05+dy*.5, .42, .25 if nm != 't2' else .31), e2(x, y, .44, .06+dy, .23, .17)); body = np.minimum(body, e2(x, y, .30, .20+dy, .16, .12, 20))
            for q in ((-.28, -.22), (.18, -.22)): body = np.minimum(body, seg2(x, y, [(q[0], q[1]+.05), (q[0]+.05, -.44)], .055))
            t = np.linspace(.5, 10.0, 26); body = np.minimum(body, seg2(x, y, [(-.44, .02)] + [(-.55+(.20-.016*k)*math.cos(k+.0), -.02+(.20-.016*k)*math.sin(k)) for k in t], .042)); c = over(c, a, soft(body, s)*(r < .86))
            for q in (-.30, -.08, .14): c = over(c, b, soft(np.abs(x-q+y*.2)-.045, s)*soft(e2(x, y, -.05, -.05+dy*.5, .40, .23), s)*.9)
            c = over(c, '#ffffff', soft(np.hypot(x-.42, y-.10-dy)-.095, s)); c = over(c, '#241820', soft(np.hypot(x-.44, y-.10-dy)-.055, s)); c = over(c, '#4a2c34', soft(seg2(x, y, [(.36, -.03+dy), (.50, -.045+dy), (.62, -.01+dy)], .014), .02))
            return over(over(c, v, ss(r, .84, .88)), v, 1-f_)
        F.part(nm, field([cyl((x0, .052, -.004), (x0, .052, .004), .049)]), ve, nm, tris=260, voxel=.0022, density=1.3, cull=False, occl=False)
A.run()
