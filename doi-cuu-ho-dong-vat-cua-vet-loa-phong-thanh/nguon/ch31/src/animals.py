import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch31')
# ───────── màu: chim lớn hồng, chim choai xám
LON = dict(a='#fa90a6', b='#ec5f86', hi='#ffd0d6', canh='#ee4f74', canh2='#c22c56', dau='#f7859c', mo='#a02440', mo2='#3a1622', da='#8c1e3c', iris='#ffb020', ring='#c8284c', chan='#f0607e', chan2='#c23a5c')
XAM = dict(a='#b8b0bc', b='#8c8498', hi='#d4ced4', canh='#a098a8', canh2='#746c80', dau='#a8a0ae', mo='#8c8494', mo2='#4a4454', da='#9a909e', iris='#5a4038', ring='#7a7080', chan='#8c8494', chan2='#6a6274')
def ngoi(P, a, b, L=.0165, Wd=.0135, ang=12, hi=.4):   # lông cánh xếp ngói: hàng tròn đầu, dài về phía đuôi
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang)); u = -(P[:, 0]*c+P[:, 1]*s)/L; v = (-P[:, 0]*s+P[:, 1]*c)/Wd; row = np.floor(u); w = v+.5*(row % 2)
    dv = (w+.5) % 1-.5; e = u % 1; e2_ = e-.95+1.9*dv*dv; k = mix(a, b, ss(e2_, -.10, .06)*.95); k = mix(k, b, ss(-np.abs(dv), -.05, 0)*.35); return mix(k, '#ffe4e8', ss(-np.abs(e2_+.14), -.12, 0)*hi)
# ───────── đầu và mỏ: tọa độ riêng, đứng thẳng nhìn về +x, sọ ở (0,0), bán kính sọ .020
G_ = np.array(curve([(.008, -.003, 0), (.026, -.0050, 0), (.0365, -.0120, 0), (.0450, -.0270, 0), (.0545, -.0470, 0)], 8))[:, :2]; SG = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(G_, axis=0), axis=1))]); SG /= SG[-1]
def duong(x, y):   # -> khoảng cách có dấu tới đường mép mỏ (+ = phía nửa mỏ trên), vị trí dọc mỏ 0..1
    best = np.full(len(x), 1e9); sd = np.zeros(len(x)); s = np.zeros(len(x))
    for i in range(len(G_)-1):
        a, d = G_[i], G_[i+1]-G_[i]; L2 = d @ d; t0 = ((x-a[0])*d[0]+(y-a[1])*d[1])/L2; t = np.clip(t0, 0, 1); dx, dy = x-a[0]-t*d[0], y-a[1]-t*d[1]; r = np.hypot(dx, dy); m = r < best-1e-9; best[m] = r[m]; sd[m] = (r*np.sign(d[0]*dy-d[1]*dx))[m]; s[m] = (SG[i]+t*(SG[i+1]-SG[i]))[m]
    return sd, s
def tai(s): i = min(len(G_)-2, max(0, int(np.searchsorted(SG, s)-1))); t = (s-SG[i])/(SG[i+1]-SG[i]); d = G_[i+1]-G_[i]; d = d/np.linalg.norm(d); return G_[i]+(G_[i+1]-G_[i])*t, d, np.array([-d[1], d[0]])
SS = np.linspace(0, 1, 11)
RU = lambda s: np.interp(s, [0, .25, .5, .75, 1], [.0088, .0066, .0056, .0048, .0020]); OU = lambda s: np.interp(s, [0, .25, .5, .75, 1], [.0020, .0030, .0032, .0026, .0004])
RL = lambda s: np.interp(s, [0, .25, .5, .75, 1], [.0072, .0086, .0104, .0088, .0024]); OL = lambda s: np.interp(s, [0, .25, .5, .75, 1], [.0040, .0062, .0070, .0052, .0008])
def dauhac(F, o, k, th, C, j=('dau', 'ham', 'mi'), T=1.0, tex=1.0, cua=False):
    c_, s_ = math.cos(math.radians(th)), math.sin(math.radians(th)); q = lambda x, y, z=0: (o[0]+(x*c_-y*s_)*k, o[1]+(x*s_+y*c_)*k, o[2]+z*k)
    def loc(P): X, Y = (P[:, 0]-o[0])/k, (P[:, 1]-o[1])/k; return X*c_+Y*s_, -X*s_+Y*c_, (P[:, 2]-o[2])/k
    pt = lambda s, u, z=0: (lambda g, d, n: q(*(g+n*u), z))(*tai(s))
    def cdau(P, n):
        x, y, z = loc(P); c = plume(P, C['a'], C['b'], 170/k, dirv=(-c_-.4*0, -s_, 0), amt=.34, hi=.18); m = ss(x+.35*np.abs(y+.004)-.002*nz3(P, 300/k), .0085, .0130); return over(c, C['da'], m)
    F.part('dau', field([ell(q(0, 0), .0212*k, .0180*k, .0160*k, (0, 0, th)), ell(q(.007, -.0025), .0150*k, .0135*k, .0125*k, (0, 0, th)), cap(q(-.004, -.006), q(-.011, -.016), .0135*k, .0100*k)], k=.010*k), cdau, j[0], tris=int(1000*T), voxel=.0013*k, density=1.3*tex)
    hoc = [cap(pt(a, u, z), pt(b, u, z), r*k, r2*k) for a, b, u, r, r2 in ((.30, .48, -.0040, .0068, .0080), (.48, .66, -.0040, .0080, .0070), (.66, .80, -.0028, .0070, .0046)) for z in (.0020, .0060, .0100, .0140, .0180)] if cua else []
    def mau(P, n, tren):
        x, y, z = loc(P); sd, s = duong(x, y); c = mix(C['mo'], '#e0586c' if C is LON else '#b8b0bc', ss(np.abs(sd), .004, .012)*.35); c = over(c, C['mo2'], ss(s+.10*(sd > 0), .66, .80)); c = over(c, C['mo2'], ss(-np.abs(sd), -.0009, -.0003)*.8); c = mix(c, '#ffffff', ss(n[:, 1], .6, 1)*.14)
        if cua:
            trong = field(hoc)(P); m = ss(-trong, -.0016*k, -.0004*k)*(z > -.012); vien = ss(-trong, -.0050*k, -.0038*k)*(z > .004)*(n[:, 2] > .15); c = over(c, '#f7b8a8', vien); c = over(c, mix('#5c2a4a', '#3a1a36', ss(-z, -.004, .008)), m)
        return c
    up = [cap(pt(a, OU(a)), pt(b, OU(b)), RU(a)*k, RU(b)*k) for a, b in zip(SS[:-1], SS[1:])]; lo = [cap(pt(a, -OL(a)), pt(b, -OL(b)), RL(a)*k, RL(b)*k) for a, b in zip(SS[:-1], SS[1:])]
    F.part('motren', field(up, k=.004*k, carve=hoc, kc=.0006*k, clip=lambda P: (lambda x, y, z: (.0002-duong(x, y)[0])*k)(*loc(P))), lambda P, n: mau(P, n, 1), j[0], tris=int((1500 if cua else 460)*T), voxel=(.0008 if cua else .0010)*k, density=1.6*tex)
    F.part('moduoi', field(lo, k=.004*k, carve=hoc, kc=.0006*k, clip=lambda P: (lambda x, y, z: (duong(x, y)[0]+.0002)*k)(*loc(P))), lambda P, n: mau(P, n, 0), j[1], tris=int((1900 if cua else 560)*T), voxel=(.0008 if cua else .0010)*k, density=1.6*tex)
    for s in (1, -1): eye3(F, q(.0050, .0045, s*.0142), .0050*k, j[0], C['iris'], s, ring=C['ring'], look=(.25, .1), tris=int(230*T))
    F.part('mi', field([ell(q(.0050, .0045, .0144), .0060*k, .0060*k, .0054*k)]), C['da'], j[2], tris=int(130*T), voxel=.0009*k, cull=False, occl=False)
    return q, pt, loc
# ───────── cả con: cao .42, nhìn về +x
N_ = [(.044, .226), (.078, .236), (.096, .268), (.092, .308), (.080, .344), (.090, .380)]; DA = N_[-1]
HONG, COCHAN, BAN = (-.004, .176), (-.013, .096), (.000, .010)
def khop(extra={}):
    J = dict(root=(None, (0, 0, 0)), than=('root', (0, .205, 0)), co1=('than', (*N_[0], 0)), co2=('co1', (*N_[1], 0)), co3=('co2', (*N_[2], 0)), co4=('co3', (*N_[3], 0)), co5=('co4', (*N_[4], 0)), dau=('co5', (*DA, 0)), ham=('dau', (DA[0]+.0116, DA[1]-.007, 0)), mi=('dau', (DA[0]+.0058, DA[1]+.0052, .0167)), canhA=('than', (.030, .222, .028)), canhB=('than', (.030, .222, -.028)), duoi=('than', (-.060, .200, 0)))
    for n, s in (('A', 1), ('B', -1)): J['dui'+n] = ('than', (*HONG, s*.0155)); J['cang'+n] = ('dui'+n, (*COCHAN, s*.0165)); J['ban'+n] = ('cang'+n, (*BAN, s*.0165))
    J.update(extra); return J
RN = (.0205, .0150, .0118, .0102, .0098, .0108)
def than(P0=None): return [ell((.000, .212, 0), .056, .036, .033, (0, 0, 6)), ell((.030, .217, 0), .030, .032, .028), ell((-.044, .205, 0), .030, .022, .023, (0, 0, 10)), ell((-.004, .184, .013), .017, .020, .013), ell((-.004, .184, -.013), .017, .020, .013)]
def hac(F, C, T=1.0, tex=1.0):
    pl = lambda P, n, a=C['a'], b=C['b'], sc=88, dv=(-1, -.25, 0): mix(plume(P, a, b, sc, dirv=dv, amt=.62, hi=.30), C['hi'], ss(-n[:, 1], .2, .9)*.45)
    F.part('than', field(than(), k=.022), pl, 'than', tris=int(1300*T), voxel=.0021, density=1.0*tex)
    w = chain(['than', 'co1', 'co2', 'co3', 'co4', 'co5', 'dau'], 0, [0]*7) if 0 else None
    pts = np.array([(.034, .222)]+N_); seg = np.linalg.norm(np.diff(pts, axis=0), axis=1); cum = np.concatenate([[0], np.cumsum(seg)])
    def wt(P):   # trọng số da cổ theo chiều dài đường cong
        best = np.full(len(P), 1e9); s = np.zeros(len(P))
        for i in range(len(pts)-1): d = pts[i+1]-pts[i]; t = np.clip(((P[:, 0]-pts[i][0])*d[0]+(P[:, 1]-pts[i][1])*d[1])/(d @ d), 0, 1); r = np.hypot(P[:, 0]-pts[i][0]-t*d[0], P[:, 1]-pts[i][1]-t*d[1]); m = r < best; best[m] = r[m]; s[m] = (cum[i]+t*seg[i])[m]
        nm = ['than', 'co1', 'co2', 'co3', 'co4', 'co5', 'dau']; W = {q: np.zeros(len(P)) for q in nm}; xs = cum   # khớp i nằm ở cum[i] (than = 0)
        W['than'] = np.ones(len(P))
        for i in range(1, 7):
            h = .012 if i > 1 else .009; t = ss(s, xs[i]-h, xs[i]+h) if i < 6 else ss(s, xs[i]-.012, xs[i]+.001)
            for q in nm[:i]: W[q] = W[q]*(1-t)
            W[nm[i]] = t
        return W
    cp = [cap((*pts[0], 0), (*pts[1], 0), .0265, RN[0])]; cc = curve([(*p, 0) for p in N_], 4); rr = np.interp(np.linspace(0, 5, len(cc)), range(6), RN); cp += [cap(cc[i], cc[i+1], rr[i], rr[i+1]) for i in range(len(cc)-1)]
    F.part('co', field(cp, k=.004), lambda P, n: mix(plume(P, C['a'], C['b'], 135, dirv=(-.2, -1, 0), amt=.42, hi=.22), C['hi'], ss(n[:, 0], .3, 1)*.3), None, tris=int(1300*T), voxel=.0017, density=1.1*tex, weights=wt)
    dauhac(F, (*DA, 0), 1.16, 0, C, T=T, tex=1.3*tex)
    for s, nm in ((1, 'canhA'), (-1, 'canhB')):   # cánh khép: lông phủ xếp ngói, lông dài rủ về đuôi
        def cw(P, n, s=s): t = ss(P[:, 0], -.05, .03); c = ngoi(P, mix_hex(C['canh'], C['a'], .15), C['canh2']); return mix(c, C['a'], (ss(P[:, 1], .222, .240)*.55))
        F.part('canh', field([ell((-.008, .216, s*.0285), .047, .0245, .0095, (s*-10, s*4, 9)), ell((-.044, .204, s*.0225), .034, .0145, .0075, (s*-8, s*10, 13)), ell((.020, .222, s*.0275), .020, .0200, .0090, (s*-8, 0, 0))], k=.012), cw, nm, tris=int(620*T), voxel=.0017, density=1.2*tex)
    for a, L in ((-16, .040), (0, .048), (15, .040)): z = math.sin(math.radians(a))*.03; F.part('duoi', field([cap((-.056, .200, z*.3), (-.062-L*.55, .194-L*.16, z*.8), .0095, .0088), cap((-.062-L*.55, .194-L*.16, z*.8), (-.062-L, .188-L*.30, z), .0088, .0040)], k=.004), lambda P, n: plume(P, C['a'], C['canh'], 80, dirv=(-1, -.3, 0), amt=.8, hi=.35), 'duoi', tris=int(200*T), voxel=.0017, density=.9*tex, cull=False)
    for nm, s in (('A', 1), ('B', -1)):
        z = s*.0165; H, K_, B = (*HONG, s*.0155), (*COCHAN, z), (*BAN, z)
        cc_ = lambda P, n: mix(mix(C['chan'], C['chan2'], ss(np.sin(P[:, 1]*900), .2, 1)*.35), C['chan2'], ss(-np.abs(P[:, 1]-COCHAN[1]), -.010, -.004)*.7)
        F.part('dui', field([cap((H[0], H[1]+.004, H[2]), (H[0]-.003, .150, z), .0120, .0056), cap((H[0]-.003, .150, z), K_, .0054, .0046)], k=.006), lambda P, n: (lambda t: pl(P, n)*(1-t)[:, None]+cc_(P, n)*t[:, None])(ss(-P[:, 1], -.160, -.150)), 'dui'+nm, tris=int(260*T), voxel=.0015, cull=False)
        F.part('cang', field([ell(K_, .0072, .0082, .0066), cap(K_, B, .0046, .0040), ell((B[0], B[1]+.001, z), .0056, .0052, .0054)], k=.005), cc_, 'cang'+nm, tris=int(230*T), voxel=.0014, cull=False)
        F.part('ban', field([cap((B[0], .0052, z), (B[0]+.030*math.cos(a), .0034, z+.030*math.sin(a)), .0040, .0030) for a in (-.48, 0, .48)]+[cap((B[0], .0052, z), (B[0]-.009, .0036, z), .0034, .0022)]+[ell((B[0]+.013, .0032, z), .0125, .0019, .0095)], k=.003), lambda P, n: mix(C['chan2'], C['chan'], ss(n[:, 1], .2, 1)*.8), 'ban'+nm, tris=int(230*T), voxel=.0012, cull=False)
def mix_hex(a, b, t): v = np.asarray(mix(a, b, np.array([t]))).ravel()[:3]; return '#%02x%02x%02x' % tuple(int(round(float(q)*255)) for q in np.clip(v, 0, 1))
@A('honghac', khop(), tall=.44, reach=.165, azim=-24, q=84)
def f(F): hac(F, LON)
# ───────── chim choai lông xám, lông hồng mới mọc từng chiếc (khớp l0.., vòng cổ v0..)
LONG = []   # (x, y, góc nghiêng quanh trục dọc) trên thân bên +z, xếp hàng ngói từ sau ra trước
for r_, (y, n) in enumerate(((.196, 5), (.212, 6), (.228, 6), (.240, 4))):
    for i in range(n): LONG.append((-.066+.019*i+.009*(r_ % 2)+(.012 if r_ == 3 else 0), y+.0018*i, r_))
def matz(x, y): t = np.linspace(.09, -.005, 200); P = np.stack([np.full(200, x), np.full(200, y), t], 1); f_ = np.minimum(field(than(), k=.022)(P), field([ell((-.008, .216, .0285), .047, .0245, .0095, (-10, 4, 9)), ell((-.044, .204, .0225), .034, .0145, .0075, (-8, 10, 13)), ell((.020, .222, .0275), .020, .0200, .0090, (-8, 0, 0))], k=.012)(P)); i = np.argmax(f_ < 0); return float(t[i]) if f_[i] < 0 else None
LZ = [(x, y, matz(x, y), r) for x, y, r in LONG]; LZ = [(x, y, z, r) for x, y, z, r in LZ if z is not None]; NL = len(LZ)
EX = {f'l{i}': ('than', (x+.012, y+.002, z)) for i, (x, y, z, r) in enumerate(LZ)}; EX.update({f'v{i}': (f'co{min(i+1, 5)}', tuple(((np.array(N_[i])+np.array(N_[i+1]))/2).tolist()+[0.])) for i in range(5)})
@A('hacxam', khop(EX), tall=.44, reach=.165, azim=-24, q=80)
def f(F):
    hac(F, XAM, T=.62, tex=.8)
    for i, (x, y, z, r) in enumerate(LZ):
        t = ((i*7) % NL)/NL; c0 = mix_hex('#ffc2cc', '#f0567e', t); tilt = -math.degrees(math.atan2((y-.212)*1.1, .034))
        F.part('l', field([ell((x-.004, y, z+.0022), .0205, .0122, .0024, (tilt, 0, 12))]), lambda P, n, x=x, y=y, c0=c0: over(mix(c0, '#ffffff', ss(-np.abs(P[:, 0]-x+.018), -.010, -.002)*.35), mix_hex(c0, '#a01c48', .45), ss(-np.abs(P[:, 1]-y-(P[:, 0]-x)*.16), -.0010, -.0003)*.8), f'l{i}', tris=90, voxel=.0013, density=.8, cull=False, occl=False)
    for i in range(5): a, b = np.array(N_[i]), np.array(N_[i+1]); F.part('v', field([cap((*(a+(b-a)*.04), 0), (*(a+(b-a)*.96), 0), RN[i]+.0018, RN[i+1]+.0018)]), lambda P, n: plume(P, LON['a'], LON['b'], 135, dirv=(-.2, -1, 0), amt=.42, hi=.22), f'v{i}', tris=120, voxel=.0018, density=.7, cull=False, occl=False)
# ───────── chim con lông tơ xám, mỏ còn gần thẳng, chân mập
JC = dict(root=(None, (0, 0, 0)), than=('root', (0, .09, 0)), co=('than', (.034, .118, 0)), dau=('co', (.058, .178, 0)), canhA=('than', (.012, .112, .036)), canhB=('than', (.012, .112, -.036)), chanA=('than', (-.002, .075, .017)), chanB=('than', (-.002, .075, -.017)))
@A('chimcon', JC, tall=.24, reach=.14, tex=512, azim=-28)
def f(F):
    G0, G1, G2 = '#b4acb8', '#857c90', '#d8d2d8'; to = lambda P, n: mix(mix(G0, G1, ss(nz3(P*np.array([1, .6, 1]), 150, 3, 2), -.1, .8)*.8), G2, ss(n[:, 1]+nz3(P, 60)*.3, .3, 1.1)*.6)
    bong = lambda P: .0016*nz3(P, 170, 5)
    F.part('than', field([ell((-.004, .100, 0), .050, .040, .040, (0, 0, 8)), ell((-.044, .108, 0), .020, .016, .018), ell((.026, .106, 0), .026, .028, .028)], k=.02, disp=bong), to, 'than', tris=1000, voxel=.0024)
    F.part('co', field([cap((.030, .112, 0), (.056, .144, 0), .020, .0150), cap((.056, .144, 0), (.058, .180, 0), .0150, .0140)], k=.012, disp=bong), to, None, tris=520, voxel=.0022, weights=lambda P: (lambda a, b: {'than': 1-a, 'co': a*(1-b), 'dau': b})(ss(P[:, 1], .112, .134), ss(P[:, 1], .160, .184)))
    F.part('dau', field([ell((.060, .190, 0), .0255, .0235, .0225), ell((.072, .184, 0), .016, .015, .016)], k=.01, disp=bong), to, 'dau', tris=700, voxel=.0019, density=1.4)
    F.part('mo', field([cap((.080, .184, 0), (.100, .180, 0), .0095, .0074), cap((.100, .180, 0), (.112, .173, 0), .0072, .0036)], k=.004), lambda P, n: mix(mix('#c8b8c4', '#8c7c90', ss(P[:, 0], .086, .100)), '#3c3444', ss(P[:, 0], .101, .106)), 'dau', tris=300, voxel=.0013, density=1.3)
    for s in (1, -1):
        eye3(F, (.0700, .1935, s*.0190), .0070, 'dau', '#2a2028', s, tris=230); F.part('canh', field([ell((-.006, .108, s*.0385), .024, .0145, .0075, (s*-8, s*6, 14))], disp=bong), lambda P, n: mix(to(P, n), G1, .25*np.ones(len(P))), 'canhA' if s > 0 else 'canhB', tris=220, voxel=.0019, cull=False)
        F.part('chan', field([cap((-.002, .076, s*.017), (-.006, .042, s*.0175), .0115, .0072), ell((-.006, .042, s*.0175), .0088, .0092, .0082), cap((-.006, .042, s*.0175), (0, .010, s*.0175), .0070, .0064)]+[cap((0, .0068, s*.0175), (.024*math.cos(a), .0042, s*.0175+.024*math.sin(a)), .0054, .0036) for a in (-.5, 0, .5)]+[ell((.010, .0040, s*.0175), .011, .0024, .009)], k=.004), lambda P, n: mix('#8a7c90', '#5e5468', ss(np.sin(P[:, 1]*500), 0, 1)*.5), 'chanA' if s > 0 else 'chanB', tris=420, voxel=.0016, cull=False)
# ───────── đầu khổng lồ đang ăn: lộn ngược, mỏ chĩa về phía chân (-x), có cửa sổ nhìn vào trong
TH, KD, OD = -119, 4.2, (.105, .205, 0)
def Q(x, y, z=0): c, s = math.cos(math.radians(TH)), math.sin(math.radians(TH)); return (OD[0]+(x*c-y*s)*KD, OD[1]+(x*s+y*c)*KD, z*KD)
JD = dict(root=(None, (0, 0, 0)), co=('root', (.03, .60, 0)), dau=('co', (OD[0], OD[1], 0)), ham=('dau', Q(.010, -.006)), luoi=('ham', Q(.030, -.012)), mi=('dau', Q(.0050, .0045, .0144)))
for i in range(4): JD[f'hat{i+1}'] = ('dau', Q(*(tai(.40+.115*i)[0]), .004))
@A('daumo', JD, tall=.66, reach=.26, azim=-12, elev=6, q=84)
def f(F):
    q, pt, loc = dauhac(F, OD, KD, TH, LON, cua=True, T=1.0)
    cc = curve([Q(-.009, -.013), (.066, .310, 0), (.030, .385, 0), (.004, .465, 0), (.022, .545, 0), (.060, .625, 0)], 6); rr = np.linspace(.0405, .046, len(cc))
    F.part('co', field([cap(cc[i], cc[i+1], rr[i], rr[i+1]) for i in range(len(cc)-1)], k=.010), lambda P, n: mix(plume(P, LON['a'], LON['b'], 44, dirv=(-.1, 1, 0), amt=.42, hi=.26), LON['hi'], ss(-n[:, 0], .3, 1)*.3), None, tris=1200, voxel=.0045, density=.8, weights=lambda P: (lambda t: {'co': t, 'dau': 1-t})(ss(P[:, 1], .255, .330)))
    # lưỡi dày có gai, nằm trong rãnh nửa mỏ dưới
    L_ = [pt(.27, -.0072, .001), pt(.40, -.0074, .001), pt(.55, -.0072, .001), pt(.68, -.0058, .001), pt(.75, -.0044, .001)]; rl = [.0040*KD, .0048*KD, .0050*KD, .0040*KD, .0024*KD]
    F.part('luoi', field([cap(L_[i], L_[i+1], rl[i], rl[i+1]) for i in range(4)]+[cap(pt(s, -.0046, z), pt(s-.030, -.0022, z*1.05), .0011*KD, .0005*KD) for s in np.linspace(.36, .70, 8) for z in (.0044, .0022)], k=.0012*KD), lambda P, n: (lambda sd: mix(mix('#ff9aa6', '#f46a86', ss(-n[:, 1], -.2, .9)), '#fff0dc', ss(sd, -.0040, -.0030)*.9))(duong(*loc(P)[:2])[0]), 'luoi', tris=1100, voxel=.0030, density=1.3, cull=False, occl=False)
    for ten, dau_, u0, u1, jn in (('luoctren', 1, .0032, -.0002, 'dau'), ('luocduoi', -1, -.0030, -.0003, 'ham')):   # hai hàng tấm lọc mảnh như răng lược
        pl_ = [cap(pt(s, u0, z), pt(s+.006, u1, z+.0006), .00040*KD, .00030*KD) for s in np.linspace(.315, .775, 27) for z in ((.0058, .0024) if dau_ > 0 else (.0066,))]
        nen = [cap(pt(a, u0, .0045), pt(b, u0, .0045), .00095*KD, .00095*KD) for a, b in zip(np.linspace(.31, .74, 8), np.linspace(.37, .80, 8))]
        F.part(ten, field(pl_+nen, k=.0004*KD), lambda P, n: mix('#e89a2c', '#ffd878', ss(n[:, 2]+n[:, 0]*.3, 0, .9)), jn, tris=1500 if dau_ > 0 else 900, voxel=.0012, density=1.0, cull=False, occl=False)
    r = np.random.RandomState(4)
    for i in range(4): F.part('hat', field([ell(pt(.355+.115*i+r.uniform(-.045, .045), r.uniform(-.0008, .0016), .0072+r.uniform(-.001, .001)), .0014*KD, .0010*KD, .0011*KD, (0, 0, r.uniform(0, 180))) for _ in range(6)], k=.0002*KD), lambda P, n: mix('#1f9c84', '#8cf0c0', ss(n[:, 1]+n[:, 2]*.5, -.2, 1)), f'hat{i+1}', tris=260, voxel=.0019, density=.7, cull=False, occl=False)
if __name__ == '__main__': print('NL', NL); A.run()
