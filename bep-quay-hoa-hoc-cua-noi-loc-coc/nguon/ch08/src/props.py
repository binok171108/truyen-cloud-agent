import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch08/src/_raw/props')
TIM, TIM2 = '#6430a0', '#9c62d0'; HONG, HONG2 = '#e42870', '#ff74a4'; XANH, XANH2 = '#1470bc', '#38b8c8'; VANG, VANG2 = '#f6c42c', '#ffec90'
def rev(name, prof, n, col, c=(0, 0, 0), flip=True):   # tròn xoay, mép sắc; prof từ đáy lên
    pr = np.array(prof, float); m = len(pr)
    def f(u, v): k = np.clip(np.round(v*(m-1)).astype(int), 0, m-1); t = u*2*math.pi; return np.stack([c[0]+pr[k, 0]*np.cos(t), c[1]+pr[k, 1], c[2]+pr[k, 0]*np.sin(t)], 1)
    return grid(name, f, n, m, col, flip=flip)
def orb(name, c, r, col, nu=10, nv=7, sy=1.0, sz=1.0):
    def f(u, v): t = u*2*math.pi; o = v*math.pi; return np.stack([c[0]+r*np.sin(o)*np.cos(t), c[1]-r*sy*np.cos(o), c[2]+r*sz*np.sin(o)*np.sin(t)], 1)
    return grid(name, f, nu, nv, col, flip=True)
def rod(name, pts, r, col, n=6):
    pts = np.array(pts, float); m = len(pts); T = np.gradient(pts, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; S = np.cross(T, np.array([0, 0, 1.])); S /= np.linalg.norm(S, axis=1)[:, None]+1e-9; Bn = np.cross(S, T); rr = np.full(m, r) if np.isscalar(r) else np.array(r)
    def f(u, v): k = np.clip(np.round(v*(m-1)).astype(int), 0, m-1); t = u*2*math.pi; return pts[k]+S[k]*(rr[k]*np.cos(t))[:, None]+Bn[k]*(rr[k]*np.sin(t))[:, None]
    return grid(name, f, n, m, col, flip=False)
def liq(name, r0, r1, y0, y1, c0, c1, d=0, n=26):   # khối nước trong cốc hơi loe; d = dày thêm để phủ lên lớp dưới
    e = .005; prof = [(0, y0-d*.5), (r0+d-e, y0-d*.5), (r0+d, y0+e), ((r0+r1)/2+d, (y0+y1)/2), (r1+d, y1-e+d*.6), (r1+d-e*.6, y1+d*.6), (0, y1+d*.6)]
    return fuse(name, [rev(name, prof, n, lambda P_, k: np.where((P_[:, 1] > y1+d*.6-.0012)[:, None], hexrgb(c1), mix(c0, c1, ss(P_[:, 1], y0, y1*1.25))))])
def vo_kinh(name, prof, n=28, col='#e6f8ff'): return rev(name, prof, n, lambda P_, k: mix(col, '#ffffff', ss(k[:, 0]*-.6+k[:, 2]*.4, .2, .9)))
# ── cảnh 1: bát canh bắp cải tím; vắt chanh thì thành hồng
def soi(name, y, c0, c1, h0, h1, d=0):   # mặt canh và sợi bắp cải
    o = [rev('m', [(0, y-.012), (.176+d, y-.012), (.183+d, y+d), (0, y+d)], 36, lambda P_, k: np.where((np.hypot(P_[:, 0], P_[:, 2]) > .166)[:, None], hexrgb(c0), mix(c0, c1, ss(nz3(P_, 16), -.2, .9)*.7)))]; rs = np.random.RandomState(4)
    for k in range(13):
        a = k*2.399; q = .145*math.sqrt((k+.4)/13); cx, cz, t0 = q*math.cos(a), q*math.sin(a), rs.uniform(0, 6); R = rs.uniform(.026, .045); o.append(rod('s', [(cx+R*math.cos(t0+t), y+.005+d+.004*math.sin(t*2), cz+R*math.sin(t0+t)) for t in np.linspace(0, 3.4, 7)], .0062, (h0, h1)[k % 2], 5))
    return fuse(name, o)
@P('canh', elev=34)
def f():
    bat = rev('bat', [(0, 0), (.10, 0), (.105, .014), (.12, .022), (.185, .085), (.208, .140), (.213, .147), (.207, .151), (.196, .143), (.172, .090), (.10, .034), (0, .03)], 40, lambda P_, n: np.where(((P_[:, 1] > .085) & (P_[:, 1] < .118) & (n[:, 1] < .3))[:, None] | (np.hypot(P_[:, 0], P_[:, 2]) > .2095)[:, None], hexrgb('#3c8cb4'), hexrgb('#fffaf0')))
    return [bat, soi('tim', .118, TIM, '#9458c4', '#c08ae0', '#5c3090'), soi('hong', .118, HONG, '#ff6c98', '#ffb4c8', '#c02c68', .0035)]
def mui(r, seg=9):   # mặt cắt quả chanh
    def col(P_, n):
        q = np.hypot(P_[:, 0], P_[:, 2])/r; t = np.arctan2(P_[:, 2], P_[:, 0]); w = np.abs(np.sin(t*seg/2)); c = np.where(((q > .14) & (q < .80) & (w*q > .10))[:, None], mix('#ffe46c', '#f8d23c', ss(nz3(P_/r, 7), 0, 1)), hexrgb('#fffbe0')); return np.where((q > .90)[:, None], hexrgb(VANG), c)
    return col
def nuachanh(name, r, us=54):   # nửa quả chanh, mặt cắt ngửa lên (y = 0 là mặt cắt)
    def vo(u, v): t = u*2*math.pi; o = v*math.pi/2; return np.stack([r*np.sin(o)*np.cos(t), -r*1.12*np.cos(o)-r*.10*np.exp(-(o/.22)**2), r*np.sin(o)*np.sin(t)], 1)
    def mat(u, v): t = u*2*math.pi; return np.stack([r*v*np.cos(t), np.zeros(len(u)), r*v*np.sin(t)], 1)
    return [grid('v', vo, us//2, 9, lambda P_, n: mix(VANG, '#ffe25c', ss(nz3(P_/r, 8), -.2, .9)), flip=True), grid('m', mat, us, sorted({0, .12, .16, .3, .45, .6, .78, .82, .885, .915, 1}), mui(r), flip=False)]
@P('chanh', elev=40)
def f(): return fuse('chanh', nuachanh('c', .072))
@P('diachanh', elev=30)
def f(): return rev('dia', [(0, 0), (.06, 0), (.10, .014), (.106, .020), (.098, .021), (.06, .008), (0, .008)], 28, lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) > .092)[:, None], hexrgb('#8a62a8'), hexrgb('#fffaf0')))
# ── cảnh 2: túi khóa kín, ba cốc, ba lọ có ống nhỏ giọt
def goi(name, k, col, y0=.0, y1=.30, m=14):   # túi phồng ở dưới, dẹt ở miệng
    def f(u, v): y = y0+(y1-y0)*v; q = y/.30; t = u*2*math.pi; w = .175*k*(1-.10*np.exp(-(q/.10)**2)); th = .070*k*np.sin(np.clip(q, 0, 1)**.55*math.pi)**.8*(1-.45*q)+.006*k; r = np.sign(np.cos(t))*np.abs(np.cos(t))**.8; return np.stack([w*r, y*(.97 if k < 1 else 1)+(1-k)*.12, th*np.sin(t)], 1)
    return grid(name, f, 32, m, col, flip=True)
@P('tui', elev=10)
def f():
    vo = goi('vo', 1.0, lambda P_, n: mix('#e6f8ff', '#ffffff', ss(np.sin(P_[:, 0]*46+P_[:, 1]*20), .6, .95))); W0 = lambda a, b: (lambda P_, n: mix(a, b, ss(P_[:, 1], .02, .20)))
    def dong(name, k, a, b, top):   # nước đầy hai phần ba túi, mặt trên phẳng
        o = goi(name, k, W0(a, b), .004, .205, 12); y1 = V(o)[:, 2].max(); pts = K(V(o)); rim = pts[pts[:, 1] > y1-.001]; w, t = np.abs(rim[:, 0]).max(), np.abs(rim[:, 2]).max(); return fuse(name, [o, grid('t', lambda u, v: np.stack([w*v*np.sign(np.cos(u*2*math.pi))*np.abs(np.cos(u*2*math.pi))**.8, np.full(len(u), y1), t*v*np.sin(u*2*math.pi)], 1), 32, 3, top, flip=False)])
    rs = np.random.RandomState(6); o = []
    for k in range(13):
        x = -.115+.23*((k*5) % 13)/12; y = .040+.135*((k*7) % 13)/12; a = rs.uniform(0, 6)
        def lf(u, v, x=x, y=y, a=a, s=rs.uniform(.022, .034)):
            t = u*2*math.pi; X0 = s*v*np.cos(t)*1.25; Y0 = s*v*np.sin(t)*.75*(1+.2*np.sin(t*3)); X = x+X0*math.cos(a)-Y0*math.sin(a); Y = y+X0*math.sin(a)+Y0*math.cos(a); q = np.clip((Y-.0042)/.97, .001, .3)/.30; W_ = .175*.965*(1-.10*np.exp(-(q/.10)**2)); T_ = .070*.965*np.sin(q**.55*math.pi)**.8*(1-.45*q)+.006
            return np.stack([X, Y, T_*np.sqrt(np.maximum(.02, 1-np.clip(np.abs(X)/W_, 0, 1)**2.5))+.0035+.002*(1-v)], 1)
        o.append(grid('l', lf, 10, 3, (lambda P_, n: mix('#f0d4f4', '#7c44a8', ss(np.hypot(P_[:, 0]-P_[:, 0].mean(), P_[:, 1]-P_[:, 1].mean()), .002, .012))) if k % 3 else '#9a62c0', flip=True))
    kh = sculpt('khoa', [(box((0, .300, 0), .178, .009, .010, .006), '#3c8cb4'), (box((.120, .301, .004), .024, .015, .014, .006), '#f08a3c')], .006, tris_max=420)
    return [vo, dong('nuoc', .955, '#b8e2f2', '#d8f2fa', '#eefaff'), dong('mau', .965, '#5a3ca0', '#8c62cc', '#a884dc'), fuse('la', o), kh]
def coc(*lop):   # cốc thủy tinh; lớp màu dưới cùng là tím, các lớp sau phủ lên
    def f():
        vo = vo_kinh('vo', [(0, 0), (.062, 0), (.070, .006), (.090, .172), (.094, .178), (.088, .180), (.082, .172), (.066, .014), (0, .012)], 30); C = dict(tim=(TIM, TIM2), hong=(HONG, HONG2), xanh=(XANH, XANH2), tim2=(TIM, TIM2), hong2=(HONG, HONG2))
        return [vo, sculpt('vien', [(ring((0, .176, 0), .091, .0042), '#8fd0e6')], .0042, tris_max=420)]+[liq(k, .0615, .0715, .016, .118, *C[k], d=.0011*i) for i, k in enumerate(('tim',)+lop)]
    return f
P('coc1', elev=14)(coc()); P('coc2', elev=14)(coc('hong')); P('coc3', elev=14)(coc('xanh', 'tim2', 'hong2'))
@P('khay', elev=30)
def f(): return sculpt('khay', [(box((0, .008, 0), .60, .008, .135, .008), '#fffdf8'), ([box((0, .020, s*.133), .604, .012, .008, .006) for s in (-1, 1)]+[box((s*.602, .020, 0), .008, .012, .138, .006) for s in (-1, 1)], '#5a9cb4')], .0085, tris_max=900)
def hinh(k, c, s, z):   # hình trên nhãn: giọt nước, quả chanh, thìa bột trắng
    x, y = c; o = []
    if k == 'nuoc': o = [grid('g', lambda u, v: np.stack([x+s*v*np.cos(u*2*math.pi)*(1-.62*np.clip(np.sin(u*2*math.pi), 0, 1)), y-.2*s+s*v*np.sin(u*2*math.pi)*(1+.55*np.clip(np.sin(u*2*math.pi), 0, 1)**2), np.full(len(u), z)], 1), 24, 3, lambda P_, n: mix('#3c9cd8', '#8cd4f4', ss(P_[:, 0]-x, -s, s*.4)), flip=True)]
    elif k == 'chanh': o = [grid('g', lambda u, v: np.stack([x+s*1.18*v*np.cos(u*2*math.pi)*(1+.14*np.abs(np.cos(u*2*math.pi))**8), y+s*.86*v*np.sin(u*2*math.pi), np.full(len(u), z)], 1), 28, 3, lambda P_, n: mix('#f4b81c', '#ffe050', ss(P_[:, 1]-y, -s*.6, s*.4)), flip=True), grid('l', lambda u, v: np.stack([x+s*.75+s*.42*v*np.cos(u*2*math.pi), y+s*.92+s*.20*v*np.sin(u*2*math.pi)+s*.12*v*np.cos(u*2*math.pi), np.full(len(u), z+.001)], 1), 12, 2, '#5cb04c', flip=True)]
    else: o = [grid('g', lambda u, v: np.stack([x-s*.15+s*1.05*v*np.cos(u*2*math.pi), y+s*(.62*v*np.sin(u*2*math.pi) if False else np.where(np.sin(u*2*math.pi) > 0, 1.0, .35)*v*np.sin(u*2*math.pi)), np.full(len(u), z)], 1), 24, 3, lambda P_, n: mix('#dfeefc', '#ffffff', ss(P_[:, 1]-y, -.2*s, .6*s)), flip=True), grid('t', lambda u, v: np.stack([x-s*1.35+s*2.7*u, y-s*.42-s*.26*v*(1-.0*u), np.full(len(u), z+.001)], 1), 6, 2, '#e08a4c', wrap=False, flip=True)]
    return o
NEN = dict(nuoc='#eaf8ff', chanh='#f2fbe0', soda='#2f7cac'); VIEN = dict(nuoc='#5a9cc8', chanh='#e8a82c', soda='#1f5c88')
def nhanhinh(k, w=.052, h=.052, z=.0): return [grid('v', lambda u, v: np.stack([-w-.006+(2*w+.012)*u, -h-.006+(2*h+.012)*v, np.full(len(u), z)], 1), 2, 2, VIEN[k], wrap=False, flip=False), grid('n', lambda u, v: np.stack([-w+2*w*u, -h+2*h*v, np.full(len(u), z+.0015)], 1), 2, 2, NEN[k], wrap=False, flip=False)]+hinh(k, (0, -.004), .034, z+.003)
def lo(k, nuoc, co=True):   # lọ vuông vai tròn, có nhãn hình
    def f():
        b = rev('b', [(0, 0), (.068, 0), (.074, .008), (.074, .128), (.060, .148), (.040, .156), (.040, .178), (.046, .180), (.046, .190), (.030, .190), (.030, .170), (0, .165)], 26, lambda P_, n: np.where((P_[:, 1] > .176)[:, None], hexrgb('#3c8cb4'), np.where((P_[:, 1] > .125)[:, None], hexrgb('#eaf8fc'), mix(nuoc, '#ffffff', ss(n[:, 0]*-.7+n[:, 2]*.3, .55, .8)*.7))))
        o = [b]
        if co: q = nhanhinh(k); [setattr(x, 'location', x.location) for x in q]; o += [dich(x, (0, .072, .0755)) for x in q]
        return fuse('lo', o)
    return f
def dich(ob, d): co = V(ob); setV(ob, co+np.array([d[0], -d[2], d[1]])); return ob
P('lonuoc', elev=10)(lo('nuoc', '#b8e4f4')); P('lochanh', elev=10)(lo('chanh', '#ffe880')); P('losoda', elev=10)(lo('soda', '#dcecf6')); P('lotrong', elev=10)(lo('nuoc', '#cfecf6', False))
def ong(c, bop):   # ống nhỏ giọt, đầu ống ở gốc
    def f(): return [fuse('ong', [rev('o', [(0, 0), (.0045, 0), (.006, .03), (.0125, .05), (.0125, .13), (.017, .132), (.017, .142), (0, .142)], 14, lambda P_, n: np.where((P_[:, 1] < .10)[:, None], hexrgb(c), hexrgb('#e8f8fc'))), rev('b', [(.014, .140), (.020, .150), (.024, .172), (.020, .196), (.010, .206), (0, .208)], 14, bop)]), fuse('giot', [rev('g', [(0, -.030), (.008, -.027), (.0115, -.018), (.0085, -.008), (.003, .002), (0, .006)], 12, c)], pivot=(0, 0, 0))]
    return f
P('ong1', elev=8)(ong('#6cc0ec', '#5a9cc8')); P('ong2', elev=8)(ong(VANG, '#f0a03c')); P('ong3', elev=8)(ong('#f2f8ff', '#2f7cac')); P('ongtim', elev=8)(ong('#8450b8', '#8a62a8'))
@P('lychanh', elev=20)
def f():   # ca nhỏ đựng nước chanh, miệng rót bên trái
    S = lambda P_, n: mix('#fff8d8', '#ffffff', ss(n[:, 0]*-.6+n[:, 2]*.4, .1, .9))
    def wall(u, v):
        t = u*2*math.pi; pr = np.array([(0, 0), (.060, 0), (.066, .008), (.070, .150), (.074, .156), (.066, .156), (.062, .148), (.060, .125), (0, .125)]); k = np.clip(np.round(v*8).astype(int), 0, 8); r, y = pr[k, 0], pr[k, 1]; sp = np.exp(-((t-math.pi)/.32)**2)*np.clip((y-.09)/.06, 0, 1)*(k >= 3)*(k <= 6)*.030; return np.stack([(r+sp)*np.cos(t), y+sp*.2, r*np.sin(t)], 1)
    b = grid('b', wall, 32, 9, lambda P_, n: np.where(((np.hypot(P_[:, 0], P_[:, 2]) < .0615) & (P_[:, 1] > .11))[:, None], hexrgb('#ffe050'), np.where((P_[:, 1] < .118)[:, None], mix('#f8cc34', '#ffe87c', ss(P_[:, 1], 0, .12)), S(P_, n))), flip=True)
    return fuse('ly', [b, rod('q', [(.064, .125, 0), (.105, .125, 0), (.118, .085, 0), (.104, .045, 0), (.066, .040, 0)], .0085, '#f0a03c', 7)])
@P('dong')
def f(): return fuse('dong', [rod('dong', [(0, 0, 0), (.003, -.05, 0), (-.002, -.10, 0), (.002, -.15, 0), (0, -.20, 0)], [.007, .0065, .0065, .007, .010], '#ffdc4c', 8)], pivot=(0, 0, 0))
@P('kinhbh', elev=8)
def f():   # kính bảo hộ, đo theo đầu nhân vật
    fr = [(.080*math.copysign(abs(math.cos(t))**.55, math.cos(t)), .077+.036*math.copysign(abs(math.sin(t))**.6, math.sin(t))) for t in np.linspace(0, 2*math.pi, 41)[:-1]]; fr = [(x, y+.012) for x, y in fr]; zz = lambda x: .112-2.6*x*x
    k = [cap((*a, zz(a[0])), (*b, zz(b[0])), .0058) for a, b in zip(fr, fr[1:]+fr[:1])]
    st = [cap((s*.084, .089, .092), (s*.104, .088, .045), .0062) for s in (-1, 1)]
    return sculpt('k', [(k, '#38a0c8'), (st, '#f08a3c')], .0042, tris_max=900)
# ── mô hình khổng lồ: bông hoa màu trong bể
def canh(name, a, c0, c1, j=0, L=.40, wd=.155):   # cánh hoa: khung riêng xoay theo vị trí, gập ra trước bằng trục x của chính nó
    def f(u, v):
        e = .0045*j; y = (L+e)*v; w = wd*np.sin(np.clip(v*.845+.14, 0, 1)*math.pi)**.62*(1-.12*v)+e; d = .030
        side = np.where(u <= .5, 1., -1.); t = np.where(u <= .5, 1-4*u, 4*u-3); return np.stack([w*t, y, side*(d*np.sqrt(np.maximum(0, 1-t*t))*np.sin(np.clip(v*.90+.08, 0, 1)*math.pi)**.5+e*1.6)+.055*(y/L)**2+.045*(w*t/wd)**2*(y/L)], 1)
    o = grid(name, f, 14, 9, lambda P_, n: mix(mix(c0, c1, ss(P_[:, 1]/L, .12, .95)), '#ffffff', ss(-np.abs(P_[:, 0]), -.016, -.004)*.28*(P_[:, 1] < L*.72)), flip=True)
    o.name = name; r = .155; o.location = B((-math.sin(a)*r, HY+math.cos(a)*r, 0)); o.rotation_euler = (0, -a, 0); return o
HY = .84
@P('hoa', elev=4, azim=0)
def f():
    out = []
    for k in range(7):
        a = 2*math.pi*k/7
        for nm, c0, c1, q in (('tim', '#6a38a4', '#b48ae0', 0), ('hong', '#d82c6c', '#ff94b4', 1), ('xanh', '#1c74bc', '#5cd0cc', 2)): out.append(canh(f'{nm}{k+1}', a, c0, c1, q))
    G = lambda P_, n: mix('#f2a82c', '#ffe27c', ss(n[:, 1]*.6+n[:, 2]*.4+nz3(P_, 26)*.25, -.2, .9))
    nhuy = fuse('nhuy', [orb('n', (0, HY, .035), .185, G, 28, 16, 1.0, .62)]+[orb('e', (s*.062, HY+.028, .142), .021, '#4a2c44', 10, 8, 1.25, .5) for s in (-1, 1)]+[orb('h', (s*.062+.007, HY+.040, .152), .0068, '#ffffff', 6, 5) for s in (-1, 1)]+[orb('m', (s*.108, HY-.022, .122), .023, '#ff9c8c', 8, 6, .7, .4) for s in (-1, 1)]+[rod('c', [(.040*math.cos(t), HY-.016+.034*math.sin(t), .150) for t in np.linspace(math.pi*1.08, math.pi*1.92, 9)], .0065, '#a8483c', 6)])
    la = lambda s: grid('l', lambda u, v: np.stack([s*(.02+.34*v), .36+.20*v-.10*v*v+0*u, (u-.5)*.22*np.sin(np.clip(v*.95+.05, 0, 1)*math.pi)+.05], 1), 5, 8, lambda P_, n: mix('#3f9454', '#a8dc6c', ss(np.abs(P_[:, 2]-.05), .005, .05)), wrap=False, flip=s < 0)
    la2 = lambda s: grid('l', lambda u, v: np.stack([s*(.02+.34*v), .355+.20*v-.10*v*v+0*u, (u-.5)*.22*np.sin(np.clip(v*.95+.05, 0, 1)*math.pi)+.05], 1), 5, 8, '#3f9454', wrap=False, flip=s > 0)
    than = fuse('than', [rod('t', [(0, .12, -.02), (.012, .35, -.03), (0, .60, -.03), (0, HY-.06, -.02)], .036, lambda P_, n: mix('#4a9a50', '#9cd468', ss(n[:, 0]*-.5+n[:, 1]*.5+n[:, 2]*.4, -.2, .8)), 10), la(1), la(-1), la2(1), la2(-1)])
    bis = [fuse(f'b{k+1}', [vienbi(p)], pivot=p) for k, p in enumerate(BIP)]
    return out+[nhuy, than]+bis
BIP = [(-.20, HY+.20, .20), (.0, HY+.285, .20), (.20, HY+.20, .20)]
def vienbi(c, r=.066): return orb('b', c, r, lambda P_, n: mix('#b8c8e4', '#ffffff', ss(n[:, 1]*.7+n[:, 2]*.3-n[:, 0]*.3, -.5, .5)), 18, 12)
@P('bi', elev=10)
def f(): return fuse('bi', [vienbi((0, .066, 0))])
@P('chau', elev=20)
def f():
    v = rev('chau', [(0, 0), (.42, 0), (.46, .02), (.60, .20), (.64, .27), (.655, .285), (.635, .295), (.605, .285), (.56, .20), (.40, .06), (0, .05)], 44, lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) > .618)[:, None], hexrgb('#4a94b0'), np.where((np.abs(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*7)) < .0)[:, None], hexrgb('#ffffff'), hexrgb('#fffaf0'))))
    def mat(nm, c0, c1, d): return fuse(nm, [rev(nm, [(0, .19+d), (.2, .19+d), (.40, .205+d), (.555+d, .215+d), (.590+d, .232+d), (.590, .235+d), (.4, .236+d), (.25, .236+d), (0, .236+d)], 40, lambda P_, n: mix(c0, c1, ss(np.sin(np.hypot(P_[:, 0], P_[:, 2])*34), .3, .95)*.7))])
    return [v, mat('ntim', '#7a48b0', '#b48ae0', 0), mat('nhong', '#e8487c', '#ffa0bc', .004), mat('nxanh', '#2c8cc8', '#6cd4d4', .008)]
@P('chanhto', elev=8, azim=0)
def f():   # nửa quả chanh khổng lồ đứng nghiêng, quanh nó đầy bi trắng
    R = .36; o = nuachanh('c', R, 72)
    for q in o: co = K(V(q)); a = math.radians(78); y, z = co[:, 1]*math.cos(a)-co[:, 2]*math.sin(a), co[:, 1]*math.sin(a)+co[:, 2]*math.cos(a); setV(q, KB(np.stack([co[:, 0], y+R+.0, z], 1)))
    mat = lambda x, y: (x, y, .012+(R-y)*-.21+.03)
    return fuse('chanhto', o+[orb('e', (*mat(s*.095, R+.05)[:2], .055-.21*.05), .026, '#4a2c44', 10, 8, 1.25, .5) for s in (-1, 1)]+[rod('c', [(.055*math.cos(t), R-.03+.045*math.sin(t), .058) for t in np.linspace(math.pi*1.1, math.pi*1.9, 8)], .009, '#b8643c', 6)]+[vienbi((R*1.0*math.cos(t), R+R*1.0*math.sin(t), .07), .044) for t in (.3, .95, 1.6, 2.25, 2.9)])
@P('sodato', elev=14, azim=0)
def f():   # hộp muối nở khổng lồ, tay xin bi
    w, h, d = .20, .40, .14; q = [dich(x, (0, .235, d+.003)) for x in nhanhinh('soda', .10, .072)]
    hop = sculpt('hop', [(box((0, h/2, 0), w, h/2, d, .02), '#2f7cac'), (box((0, h-.012, 0), w+.008, .018, d+.008, .008), '#fffaf0'), (box((0, .05, d-.004), w*.98, .02, .010, .004), '#f2b84c')], .011, tris_max=700)
    bot = sculpt('bot', [(ell((0, h, 0), w*.88, .062, d*.85), lit('#d8e8f6', '#ffffff')), ([cap((s*w, .22, .06), (s*(w+.09), .32, .13), .024, .022) for s in (-1, 1)]+[ball((s*(w+.10), .345, .14), .036) for s in (-1, 1)], '#5ab0dc')], .012, tris_max=700)
    mat = [orb('e', (s*.060, .125, d+.012), .017, '#1c2c4c', 10, 8, 1.25, .5) for s in (-1, 1)]+[rod('c', [(.030*math.cos(t), .108+.026*math.sin(t), d+.012) for t in np.linspace(math.pi*1.08, math.pi*1.92, 7)], .0055, '#ffffff', 6)]
    return fuse('sodato', [hop, bot]+q+mat)
def hu(c0, c1, xoe):   # hũ màu: hoa nhỏ trên hũ cụp hay xòe tùy chua hay kiềm
    def f():
        R, H = .165, .335
        def col(P_, n):
            t = np.arctan2(P_[:, 0], P_[:, 2]); c = mix(c0, c1, ss(P_[:, 1], .02, H)); c = np.where(((t > -1.0) & (t < -.80) & (P_[:, 1] > .06) & (P_[:, 1] < .27))[:, None], mix(c1, '#ffffff', .6), c); c = np.where((P_[:, 1] > H-.045)[:, None], hexrgb('#e8f8fc'), c); return c
        o = [rev('h', [(0, 0), (R*.86, 0), (R, .024), (R, .06), (R, .16), (R, .27), (R, H-.046), (R, H-.044), (R*.90, H), (R*.72, H+.022), (R*.72, H+.034), (0, H+.034)], 34, col), rev('n', [(R*.80, H+.024), (R*.84, H+.032), (R*.84, H+.070), (R*.78, H+.078), (0, H+.078)], 26, '#d8a468')]
        for k in range(6): a = k*math.pi/3; r = .052 if xoe > .5 else .036; o.append(orb('p', (math.sin(a)*r, .15+math.cos(a)*r, R+.002), .030*(.8+.35*xoe), '#fffaf4', 9, 6, 1.0, .35))
        return fuse('hu', o+[orb('g', (0, .15, R+.008), .024, '#f6bc3c', 10, 7, 1.0, .5)])
    return f
for i, (a, b) in enumerate((('#d42c3c', '#f06a6c'), ('#e8508c', '#ff9cc0'), ('#8a4cb8', '#bc90e0'), ('#2c74cc', '#6cb4f0'), ('#1c9cac', '#64d4cc'), ('#48a44c', '#94dc74'), ('#b4bc2c', '#e8e870'))): P(f'hu{i+1}', elev=8)(hu(a, b, i/6))
# ── cảnh 4: nhãn rời
def nhan(k):
    def f(): return fuse('nhan', nhanhinh(k, .058, .056)+[dich(grid('s', lambda u, v: np.stack([(.064*(1-2*u)), -.062+.124*v, np.full(len(u), -.002)], 1), 2, 2, '#fffaf0', wrap=False, flip=False), (0, 0, 0))])
    return f
P('nhanchanh', elev=4, azim=0)(nhan('chanh')); P('nhansoda', elev=4, azim=0)(nhan('soda'))
@P('batcun')
def f():   # bát cà rốt luộc của Cún Bơ
    return sculpt('bat', [(lathe([(0, 0), (.075, 0), (.10, .05), (.092, .054), (.07, .03), (0, .03)]), '#5a9cc0'), ([ell((.040*math.cos(a), .052, .040*math.sin(a)), .024, .013, .024, (12, a*50, 8)) for a in np.arange(5)*1.257]+[ell((0, .062, 0), .024, .012, .024)], '#f28a34')], .005, tris_max=900)
if __name__ == '__main__': P.run()
