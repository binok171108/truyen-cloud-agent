import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch29/src/_raw/props')
W1 = wood('#e2b07a', '#b07c50')
def bi(c, r, col, us=12, vs=9, name='b', s=(1, 1, 1)):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+s[0]*r*np.sin(t)*np.cos(a), c[1]-s[1]*r*np.cos(t), c[2]+s[2]*r*np.sin(t)*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=True, jitter=0)
def tru(name, r0, r1, y0, y1, col, us=30, vs=2, flip=True):
    def f(u, v): a = u*2*math.pi; r = r0+(r1-r0)*v; return np.stack([r*np.cos(a), y0+(y1-y0)*v, r*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=flip, jitter=0)
def tam(name, x0, x1, y0, y1, z, col, nx=2, ny=2, face=1):   # tấm đứng quay ra trước (face=1) hoặc ra sau
    f = lambda u, v: np.stack([x0+(x1-x0)*u, y0+(y1-y0)*v, z+0*u], 1); return grid(name, f, nx, ny, col, flip=face < 0, jitter=0, wrap=False)
# ── bánh quy chữ nhật viền răng tròn (thiết kế riêng, có ngôi sao): dài .28, rộng .19, dày .03
L, Dp, T = .28, .19, .030
def vien(x0, x1, xe0, xe1):   # đường viền trong khoảng x0..x1; mép ngoài có răng
    n = 7; r = L/n/2; top = []
    xs = np.linspace(x0, x1, max(6, int((x1-x0)/.006)))
    top = [(x, Dp/2-r+r*math.sqrt(max(0, 1-(((x+L/2) % (2*r)-r)/r)**2))*.95) for x in xs]; m = 5; q = Dp/m/2; ys = np.linspace(Dp/2-r, -Dp/2+r, 24)
    right = [(x1+(q*.85*math.sqrt(max(0, 1-(((y+Dp/2) % (2*q)-q)/q)**2)) if xe1 else 0)-(q*.85 if xe1 else 0), y) for y in ys]; left = [(x0-(q*.85*math.sqrt(max(0, 1-(((y+Dp/2) % (2*q)-q)/q)**2)) if xe0 else 0)+(q*.85 if xe0 else 0), y) for y in ys[::-1]]
    return top+right+[(x, -y) for x, y in top[::-1]]+left
MAT = lambda P_, n: mix('#f6c878', '#d8944a', ss(np.maximum(np.abs(P_[:, 0])/(L/2), np.abs(P_[:, 2])/(Dp/2)), .78, 1.)*.9+ss(-n[:, 1], .2, .8)*.4)
def manh(name, x0, x1, e0, e1, pivot, tm=700, cut=False, dy=0):
    poly = vien(x0, x1, e0, e1)
    if cut: poly = [((x+.009*math.sin(y*95) if abs(x-(x1 if e0 else x0)) < .012 else x), y) for x, y in poly]
    pr = [(extr(poly, T, (0, T/2+dy, 0), (-90, 0, 0)), MAT)]
    ho = [(x, z) for x in (-.105, -.063, -.021, .021, .063, .105) for z in (-.055, .055)]+[(s*.105, 0) for s in (-1, 1)]
    ho = [ell((x, T+dy, z), .0075, .005, .0075) for x, z in ho if x0+.006 < x < x1-.006]; ho and pr.append((ho, '#a8622c'))
    if x0 < -.02 < x1 or x0 < .02 < x1: pr.append((extr([p for p in star(.034, .016) if x0+.004 < p[0] < x1-.004] or star(.02, .01), .006, (0, T+.002+dy, 0), (-90, 0, 0)), '#fbe0a0'))
    if cut: pr.append((box(((x1-.004) if e0 else (x0+.004), T/2+dy, 0), .006, T*.36, Dp*.40, .003), '#ffe9b8'))
    return sculpt(name, pr, .0048, tris_max=tm, pivot=pivot)
@P('banh', elev=40)
def f(): return [manh('nua0', -L/2, 0, 1, 0, (0, T, 0), 620, True), manh('nua1', 0, L/2, 0, 1, (0, T, 0), 620, True)]
@P('mem', elev=40)
def f(): return [manh('trai', -L/2, -.040, 1, 0, (-.042, T, 0), 420), manh('giua', -.047, .047, 0, 0, (0, 0, 0), 420), manh('phai', .040, L/2, 0, 1, (.042, T, 0), 420)]
def dia_(R, c='#5a9cb4'): return [(lathe([(0, 0), (R*.55, 0), (R, .024), (R*1.03, .036), (R*.62, .016), (0, .014)]), lambda P_, n: mix('#fffdf8', c, ss(np.hypot(P_[:, 0], P_[:, 2]), R*.86, R*.92)))]
@P('dia')
def f(): return sculpt('dia', dia_(.205), .006, tris_max=900)
@P('dianoi')
def f(): return sculpt('dia', dia_(.205, '#ee8a70'), .006, tris_max=900)
@P('khay')
def f():   # khay hở: mặt gỗ, hai gối kê hẹp để hai đầu bánh chìa ra ngoài không khí
    return sculpt('khay', [(box((0, .012, 0), .325, .012, .135, .01), W1), ([box((s*.16, .042, 0), .026, .026, .085, .008) for s in (-1, 1)], '#e08a5c'), ([box((0, .022, s*.132), .33, .014, .009, .005) for s in (-1, 1)], '#c8744c')], .007, tris_max=1100)
@P('hu', elev=18)
def f():   # hũ thủy tinh: đáy, thành trong suốt, miệng ren
    K = '#c8eaf4'; vo = fuse('vo', [tru('a', .205, .205, .02, .27, K, 36), tru('a2', .200, .200, .02, .27, K, 36, flip=False), tru('b', .205, .172, .27, .315, K, 36, 3), tru('c', .172, .172, .315, .36, K, 36)])
    return [sculpt('day', [(cyl((0, 0, 0), (0, .02, 0), .20, .207), '#a8d8e8'), (ring((0, .02, 0), .203, .009), '#8cc8dc'), (ring((0, .357, 0), .172, .008), '#a8d8e8')], .007, tris_max=900), vo]
@P('naphu')
def f():
    v = lambda P_, n: mix('#f4bc4c', '#fff0b8', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*26), .1, .7)*(np.hypot(P_[:, 0], P_[:, 2]) > .180))
    return [fuse('nap', [tru('v', .188, .190, -.045, .004, v, 104), tru('v2', .180, .180, -.045, 0, '#c88a3c', 30, flip=False), tru('t', .190, .004, .004, .012, lambda P_, n: np.where((np.abs(np.hypot(P_[:, 0], P_[:, 2])-.115) < .012)[:, None], hexrgb('#ee7c68'), np.where(((np.abs(P_[:, 2]) < .022) & (P_[:, 0] > .125))[:, None], hexrgb('#3c80a6'), hexrgb('#f8cc6c'))), 40, 24)])]
def mat_do(P_, n):   # mặt đồng hồ hơi ẩm: vàng khô, xanh lam ẩm
    a = np.degrees(np.arctan2(P_[:, 0], P_[:, 1]-.105)); r = np.hypot(P_[:, 0], P_[:, 1]-.105); c = np.tile(hexrgb('#fffdf6'), (len(P_), 1)); k = (r > .052) & (r < .080)
    for lo, hi, h in ((-125, -62, '#f4c04c'), (-60, -2, '#b8dc8c'), (0, 58, '#7cc8e4'), (60, 125, '#2f7cc0')): c = np.where((k & (a > lo) & (a < hi))[:, None], hexrgb(h), c)
    return c
@P('dongho', elev=6, azim=0)
def f():
    def mat(u, v): a = u*2*math.pi; r = v*.086; return np.stack([r*np.cos(a), .105+r*np.sin(a), .0235+0*u], 1)
    nha = sculpt('nha', [(cyl((0, .105, -.012), (0, .105, .020), .092, n=30), '#4a90b0'), (ring((0, .105, .021), .090, .009, axis='z', n=30), '#3c7c9c'), ([box((s*.05, .012, 0), .022, .014, .035, .006, (0, 0, s*-18)) for s in (-1, 1)], '#3c7c9c')], .0055, tris_max=1000)
    kim = sculpt('kim', [(extr([(-.009, -.014), (.009, -.014), (.0035, .062), (-.0035, .062)], .006, (0, .105, .030)), '#e0483c'), (cyl((0, .105, .025), (0, .105, .037), .012), '#5c4650')], .0024, tris_max=260, pivot=(0, .105, 0))
    return [nha, grid('mat', mat, 72, 18, mat_do, flip=False, jitter=0), kim]
@P('banhmi', elev=20)
def f():   # lát bánh mì gối: ruột có lỗ, vỏ nâu
    pl = [(.105*math.sin(t), 0) for t in ()]; poly = [(-.085, 0), (.085, 0), (.092, .09), (.112, .125), (.106, .165), (.07, .185), (0, .192), (-.07, .185), (-.106, .165), (-.112, .125), (-.092, .09)]
    r = random.Random(4); lo = [ell((r.uniform(-.07, .07), r.uniform(.03, .16), .0235), .007+.005*r.random(), .005+.004*r.random(), .004) for _ in range(16)]
    return sculpt('lat', [(extr(poly, .040), '#c8803c'), (extr([(x*.88, .010+(y-.0)*.90) for x, y in poly], .047), '#fff0cc'), (lo, '#e8cc98')], .0052, tris_max=1300)
@P('thap', elev=8, azim=0)
def f():   # tháp Nghe Tiếng Rắc: loa nghe, cột vạch màu, con chạy, chuông vàng
    cot = [grid('c', lambda u, v: np.stack([-.075+.15*u, .36+1.0*v, .062+0*u], 1), 2, edges(41, [k/5 for k in range(1, 5)]), lambda P_, n: np.stack([hexrgb(('#8cc8e0', '#a8dc9c', '#ffe07c', '#ffb464', '#f07864')[min(4, max(0, int((y-.36)/.2)))]) for y in P_[:, 1]]), flip=False, jitter=0, wrap=False)]
    than = sculpt('than', [(box((0, .05, 0), .19, .05, .14, .02), '#3c80a6'), (box((0, .82, 0), .105, .60, .05, .02), '#fff6e4'), ([box((s*.105, .82, .02), .018, .60, .055, .008) for s in (-1, 1)], '#4a94b0'), (ball((0, 1.45, 0), .05), '#4a94b0'), ([box((0, .36+.2*k, .068), .082, .006, .006, .002) for k in range(6)], '#ffffff')], .013, tris_max=1500)
    loa = sculpt('loa', [(lathe([(.02, 0), (.045, .05), (.075, .10), (.15, .155), (.158, .165), (.14, .158), (.06, .10), (0, .06)], (0, 0, 0)), lambda P_, n: mix('#f0b03c', '#fff0b0', ss(n[:, 1]*.6+n[:, 2]*.3, .1, .9)))], .009, tris_max=900)
    M = rotm((62, -32, 0)); 
    setV(loa, KB((K(V(loa))) @ M.T+np.array([-.02, .17, .10])))
    chuong = sculpt('chuong', [(lathe([(0, .16), (.05, .152), (.085, .10), (.10, .02), (.115, 0), (0, .01)], (0, 1.52, .02)), metal('#f0b83c', '#fff4b8', '#b07c34')), (ball((0, 1.515, .02), .026), '#c87a3c'), (ball((0, 1.695, .02), .02), '#ee7c68')], .009, tris_max=700, pivot=(0, 1.69, .02))
    chay = sculpt('chay', [(extr(star(.062, .034), .03, (0, .40, .098)), '#e8483c')], .006, tris_max=400, pivot=(0, .40, .098))
    return [than, *cot, loa, chuong, chay]
# ── hộp thiếc sáng bóng, nắp, kẹp, giá để nguội
TH = lambda P_, n: mix(mix('#7ca4c0', '#cfe2ee', ss(n[:, 2]*.6+n[:, 0]*.5, -.4, .5)), '#ffffff', ss(np.cos(np.arctan2(P_[:, 2], P_[:, 0])*3-1.0), .75, .98)*.8)
@P('hop', elev=30)
def f():
    return HOP()
def HOP():
    def ng(P_, n): c = TH(P_, n); return np.where(((P_[:, 1] > .065) & (P_[:, 1] < .15))[:, None], hexrgb('#ee7c68'), np.where(((P_[:, 1] > .055) & (P_[:, 1] < .16))[:, None], hexrgb('#fff4dc'), c))
    th = [tru('n', .232, .232, 0, .215, ng, 48, edges(14, (.055/.215, .065/.215, .15/.215, .16/.215))), tru('t', .222, .222, .012, .215, '#e8f0f4', 40, flip=False), tru('d', .222, .003, .012, .012, '#d4e0e8', 36, 3)]
    sao = sculpt('sao', [(cyl((0, .108, .225), (0, .108, .238), .055, n=24), '#fff4dc'), (extr(star(.044, .021), .012, (0, .108, .238)), '#f4b83c')], .005, tris_max=500)
    return fuse('hop', th+[sao, sculpt('v', [(ring((0, .215, 0), .227, .0075), '#e4eef4')], .006, tris_max=700)])
@P('naphop', elev=30)
def f(): return sculpt('nap', [(lathe(curve([(.240, 0), (.242, .036), (.225, .048), (.12, .062), (0, .066)], 2)+[(0, .050), (.225, .034), (.232, 0)]), TH), (ring((0, .018, 0), .242, .007), '#ee7c68'), (ball((0, .084, 0), .024), '#f4bc4c')], .0068, tris_max=1600)
@P('giadenguoi')
def f(): return sculpt('gia', [([box((0, .034, z), .46, .006, .006, .003) for z in np.linspace(-.13, .13, 7)]+[box((x, .028, 0), .006, .006, .14, .003) for x in (-.45, -.15, .15, .45)]+[box((x, .014, z), .008, .014, .008, .003) for x in (-.45, .45) for z in (-.12, .12)], '#5a86a8')], .006, tris_max=1500)
@P('kep')
def f(): return sculpt('kep', [([box((s*.030, .016, .02), .009, .007, .15, .004, (0, s*7, 0)) for s in (-1, 1)]+[ell((s*.045, .016, -.13), .022, .007, .030) for s in (-1, 1)], '#a8bccc'), (cap((-.012, .016, .165), (.012, .016, .165), .020), '#ee7c68')], .0052, tris_max=800)
@P('goi')
def f(): return sculpt('goi', [(box((0, .008, 0), .050, .008, .034, .006), '#fbfdff'), ([box((s*.049, .008, 0), .006, .005, .034, .002) for s in (-1, 1)], '#8cc4dc'), ([ell((x, .017, 0), .009, .003, .012) for x in (-.016, .012)], '#4a94b8')], .0036, tris_max=420)
@P('banhcun')
def f(): 
    x = lambda s: [cap((-.05, .02+s, .0), (.05, .02+s, 0), .018)]+[ball((a*.055, .022+s, b*.018), .021) for a in (-1, 1) for b in (-1, 1)]
    return sculpt('b', [(lathe([(0, 0), (.11, 0), (.135, .055), (.125, .058), (.10, .02), (0, .018)]), '#4a94b0'), (x(.035), '#d89a54')], .0062, tris_max=900)
@P('duquay', elev=4, azim=0)
def f():   # vòng đu quay: bánh xe hai vành, tám chiếc lồng tròn
    CY = 2.05; R = 1.45; cs = ('#ee7c68', '#fff4dc', '#4aa4c4', '#f4bc4c', '#8cc878', '#fff4dc', '#8a78c0', '#f4a0b4')
    pr = [([ring((0, CY, 0), R, .036, axis='z', n=40), ring((0, CY, 0), R*.55, .024, axis='z', n=28)], '#fffaf0'), ([cap((0, CY, 0), (R*math.cos(a), CY+R*math.sin(a), 0), .022) for a in np.linspace(0, 2*math.pi, 9)[:-1]], '#7cc0d8'), (cyl((0, CY, -.16), (0, CY, .16), .13), '#f4bc4c')]
    qu = [sculpt('v', pr, .030, tris_max=1700)]
    for k in range(8):
        a = 2*math.pi*(k+.5)/8; c = (R*math.cos(a), CY+R*math.sin(a), .0); qu.append(bi(c, .20, lambda P_, n, h=cs[k], y=c[1]: np.where((np.abs(np.hypot(P_[:, 0]-c[0], P_[:, 1]-c[1])-.10) < .03)[:, None], hexrgb('#ffffff'), hexrgb(h)), 14, 9, s=(1, 1, .8)))
    return fuse('quay', qu, pivot=(0, CY, 0))
# ══ c · bánh quy khổng lồ cắt đôi trong chiếc hộp cũng cắt đôi: mặt cắt nhìn thẳng ra trước
HX, HY, HZ = 1.24, 1.20, .46; BT, BB, BH = .96, .38, .58   # hộp (nửa rộng, cao, nửa sâu); bánh (mặt trên, mặt dưới)
SEG = dict(giua=(-.34, .34), trai=(-.95, -.32), phai=(.32, .95))
HOC = [(-.80, .72, .080, .060), (-.62, .56, .095, .065), (-.45, .76, .075, .055), (-.44, .50, .055, .045), (-.80, .50, .055, .045), (-.20, .58, .100, .075), (-.02, .78, .070, .050), (.10, .52, .070, .055), (.23, .72, .080, .062), (-.20, .80, .045, .034), (.46, .54, .080, .060), (.60, .76, .090, .062), (.80, .56, .090, .066), (.80, .80, .050, .038), (.44, .80, .048, .036), (.62, .50, .045, .036)]
def lathop(x0, x1, z0, name, pivot):
    zf = .17+z0; r = random.Random(int(x0*100))
    def mc(u, v):   # mặt cắt: hốc lõm vào
        x, y = x0+(x1-x0)*u, BB+(BT-BB)*v; d = 0*x
        for a, b, p, q in HOC: k = ((x-a)/p)**2+((y-b)/q)**2; d = np.maximum(d, np.clip(1-k, 0, 1)**.85)
        return np.stack([x, y+.008*np.sin(x*14)*(v > .999), zf-.085*d], 1)
    def cc(P_, n):
        x, y = P_[:, 0], P_[:, 1]; c = mix('#ffd888', '#fcc064', ss(nz3(P_, 14), -.2, .8)); c = mix(c, '#d08a40', np.maximum(ss(y, BT-.075, BT-.02), ss(-y, -BB-.065, -BB-.015)));
        if x0 < -.9: c = mix(c, '#d08a40', ss(-x, .89, .94))
        if x1 > .9: c = mix(c, '#d08a40', ss(x, .89, .94))
        e = 9+0*x
        for a, b, p, q in HOC: e = np.minimum(e, ((x-a)/p)**2+((y-b)/q)**2)
        c = mix(c, '#fff2c8', ss(-e, -1.5, -1.02)*.8); return np.where((e < .98)[:, None], mix('#a8642c', '#d8964c', ss(e, .1, .95)), c)
    nx = max(20, int((x1-x0)/.0165)); face = grid('m', mc, nx, 40, cc, flip=False, jitter=0, wrap=False)
    zb = -.27+z0; TOP = lambda P_, n: mix('#d8984c', '#f8cc80', ss(n[:, 1]+nz3(P_, 7)*.3, .2, 1.1))
    def vong(u, v):   # vỏ trên, sau, dưới, cong mép
        t = v*3; y = np.where(t < 1, BT+.015*np.sin(t*math.pi), np.where(t < 2, BT-(t-1)*(BT-BB), BB)); z = np.where(t < 1, zf-(zf-zb)*t, np.where(t < 2, zb, zb+(zf-zb)*(t-2))); return np.stack([x0+(x1-x0)*u, y, z], 1)
    vo = grid('v', vong, 14, 19, TOP, flip=False, jitter=0, wrap=False); out = [face, vo]
    for s, X, ok in ((-1, x0, True), (1, x1, True)): out.append(grid('h', lambda u, v, X=X: np.stack([X+0*u, BB+(BT-BB)*v, zb+(zf-zb)*u], 1), 2, 2, '#d8984c' if abs(X) > .9 else '#ffd890', flip=s > 0, jitter=0, wrap=False))
    lt = [(ell((x, BT+.004, z), .024, .010, .024), '#9a5a28') for x in np.arange(-.8, .81, .2) if x0+.03 < x < x1-.03 for z in (-.16, .03)]
    dg = [(box((x, y, zf+.012), .030, .030, .026, .006, (20, 35, 15)), lambda P_, n: mix('#d8ecfa', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.5, 0, .8))) for x, y in ((-.70, .84), (-.52, .66), (-.33+.28, .66), (.12, .84), (.34+.18, .665), (.70, .66), (-.70, .44), (.32+.02, .60), (.70, .87)) if x0+.03 < x < x1-.03]
    out += [sculpt('lt', lt, .012, tris_max=260), sculpt('dg', dg, .012, tris_max=500)]; return fuse(name, out, pivot=pivot)
@P('hopto', elev=8, azim=0)
def f():
    tr = '#4a94b4'; vien_ = '#f4bc4c'
    khung = sculpt('khung', [(box((0, .05, 0), HX+.02, .05, HZ+.02, .02), tr), ([box((s*HX, HY/2+.02, -HZ), .035, HY/2, .035, .012) for s in (-1, 1)]+[box((s*HX, HY/2+.02, HZ), .030, HY/2, .030, .012) for s in (-1, 1)]+[box((0, HY, s*HZ), HX+.03, .026, .030, .012) for s in (-1, 1)]+[box((s*HX, HY, 0), .030, .026, HZ, .012) for s in (-1, 1)], vien_)], .021, tris_max=1900)
    lung = tam('lung', -HX, HX, .08, HY, -HZ+.01, lambda P_, n: mix('#a4dcd8', '#d8f2ec', ss(P_[:, 1], .1, 1.2)), 2, 2); lungs = tam('lungs', -HX, HX, .08, HY, -HZ-.01, tr, 2, 2, -1)
    gk = sculpt('goi', [(box((0, .24, -.05), .25, .135, .20, .03), '#ee8a70'), (box((0, .372, -.05), .27, .012, .22, .008), '#fff4dc')], .018, tris_max=300)
    k = '#d4f0f8'; kinh = fuse('kinh', [tam('t', -HX+.02, HX-.02, .10, HY-.02, HZ, k)]+[grid('b', lambda u, v, s=s: np.stack([s*HX+0*u, .1+(HY-.12)*v, -HZ+2*HZ*u], 1), 2, 2, k, flip=s > 0, jitter=0, wrap=False) for s in (-1, 1)])
    nap = sculpt('nap', [(box((0, HY+.065, .0), HX+.055, .036, HZ+.055, .025), tr), (box((0, HY+.105, 0), .20, .028, .08, .02), vien_)], .024, tris_max=900)
    nap = fuse('nap', [nap, grid('l', lambda u, v: np.stack([(HX-.07)*(2*u-1), HY+.008+0*u, (HZ-.07)*(2*v-1)], 1), 3, 3, '#ffeec4', flip=True, jitter=0, wrap=False)], pivot=(0, HY+.03, -HZ-.03))
    than = fuse('than', [khung, lung, lungs, gk])
    return [than, kinh, nap]
@P('banhto', elev=8, azim=0)
def f(): return [lathop(*SEG['giua'], 0, 'giua', (0, BT, 0)), lathop(*SEG['trai'], -.012, 'trai', (-.33, BT, 0)), lathop(*SEG['phai'], -.012, 'phai', (.33, BT, 0))]
BON = [(-.95, 1.44, .30), (-.48, 1.64, .30), (0, 1.46, .30), (.48, 1.64, .30), (.95, 1.44, .30)]
@P('bong', elev=6, azim=0)
def f():   # năm giọt hơi ẩm biết cười (hình vui: ngoài đời không nhìn thấy)
    return [BONG(k, c) for k, c in enumerate(BON)]
def BONG(k, c):
    if 1:
        r = .092; body = lambda P_, n: mix(mix('#4aa8e0', '#8cd4f4', ss(n[:, 1], -.6, .6)), '#ffffff', ss(n[:, 1]*.6-n[:, 0]*.6+n[:, 2]*.5, .82, .98)*.9)
        b = bi(c, r, body, 18, 13); mt = sculpt('m', [([ell((c[0]+s*.032, c[1]+.012, c[2]+.084), .011, .016, .008) for s in (-1, 1)], '#2f3a58'), (tube([(c[0]+.026*math.cos(t), c[1]-.018-.016*math.sin(t), c[2]+.089) for t in np.linspace(0, math.pi, 7)], .0052), '#2f3a58')], .0045, tris_max=300)
        return fuse(f'b{k}', [b, mt], pivot=c)
@P('hoiam', elev=6, azim=0)
def f():   # hơi ấm: bốn dải sóng cam hai bên bánh, mọc từ đáy hộp lên
    def dai(x, h): 
        pts = [(x+.028*math.sin(t*math.pi*3.2), .12+h*t, .12) for t in np.linspace(0, 1, 15)]; return tube(pts, .022, .012)
    g = grad('#f0602c', '#ffd068', .12, 1.0); return [sculpt('song', [([dai(x, h) for x, h in ((-1.12, .74), (-1.02, .56), (1.02, .56), (1.12, .74))], g)], .012, tris_max=900, pivot=(0, .11, 0))]
# hình riêng cho tấm kính
def xoay(ob, R, d=(0, 0, 0)): setV(ob, KB(K(V(ob)) @ rotm(R).T+np.array(d))); return ob
def tron(ms): return join(ms, 'g')
def mem_(a): L_ = [xoay(manh('t', -L/2, -.040, 1, 0, (0, 0, 0)), (0, 0, 0)), manh('g', -.047, .047, 0, 0, (0, 0, 0)), manh('p', .040, L/2, 0, 1, (0, 0, 0))]; return L_
@P('g_mem', elev=24, azim=0)
def f():
    a = 34; t, g, p = mem_(a)
    for o, s in ((t, 1), (p, -1)): pv = np.array([-s*.042, T, 0]); R = rotm((0, 0, s*a)); setV(o, KB((K(V(o))-pv) @ R.T+pv))
    return [t, g, p]
@P('g_hop', elev=24, azim=0)
def f():
    out = [HOP()]
    for z in (-.09, .0): b = manh('b', -L/2, L/2, 1, 1, (0, 0, 0), 900); out.append(xoay(b, (84, 0, 0), (0, .20, z)))
    return out
@P('g_bong', elev=6, azim=0)
def f(): return [BONG(0, (0, 1.4, .3))]
P.run()
