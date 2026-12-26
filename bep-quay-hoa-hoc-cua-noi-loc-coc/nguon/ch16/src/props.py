import sys; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, '/home/user/book/ch16/src')
from claylib import *
from la import *
P = Props('/home/user/book/ch16/src/_raw/props')
W1 = wood('#e2b07a', '#b07c50')
def lat(name, segs, us=26, c=(0, 0, 0), flip=True):   # mặt tròn xoay sơn nét
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=flip, jitter=0))
    return fuse(name, out)
NUOC = lambda P_, n: mix('#4cb4e0', '#d4f4ff', ss(np.sin(P_[:, 0]*46+np.cos(P_[:, 2]*38)*1.6), .72, 1.)*.7)
# ── lá xà lách: năm mức từ rũ bẹp (f0) tới căng đứng (f4)
FR = (1.0, .78, .52, .26, 0)
def khung(w, s=0): return fuse('x', la('l', .30, .105, w, 4, 24, 36, 166, nu=11, nv=12, at=(0, .03, 0), floor=-.027, seed=s))
@P('laheo', elev=12, azim=-20)
def f():
    out = []
    for k, w in enumerate(FR): o = khung(w); o.name = f'f{k}'; out.append(o)
    return out
@P('khayrau', elev=30)
def f():   # khay gỗ: cây xà lách (héo / tươi), cà chua, dưa chuột
    kh = sculpt('khay', [(box((0, .012, 0), .34, .012, .21, .01), W1), ([box((0, .03, s*.208), .35, .026, .012, .01) for s in (-1, 1)]+[box((s*.345, .03, 0), .012, .026, .218, .01) for s in (-1, 1)], '#4a9cb4')], .0075, tris_max=1100)
    qu = sculpt('qua', [([ell(c, .042, .038, .042) for c in ((-.275, .062, .13), (-.27, .062, .04), (.27, .062, .13))], lambda P_, n: mix('#e04a34', '#ff9a74', ss(n[:, 1]*.6+n[:, 2]*.4, .2, 1.))), ([ell((c[0], .099, c[2]), .018, .006, .018) for c in ((-.275, 0, .13), (-.27, 0, .04), (.27, 0, .13))], '#4c9a40')], .006, tris_max=700)
    return [kh, qu, bui('heo', 1.0, L=.27, W=.095, at=(0, .024, 0), floor=.004), bui('tuoi', 0.05, L=.27, W=.095, at=(0, .024, 0), floor=.004)]
# ── đồ thử nghiệm
@P('dia', elev=30)
def f(): return lat('dia', [([(0, .002), (.09, .002), (.150, .024), (.156, .031)], '#f2e6d8'), ([(.156, .031), (.153, .036), (.143, .031)], '#e0984c'), ([(.143, .031), (.135, .026), (.095, .012), (0, .011)], '#fffdf8')], 32)
def bat(R, H, seg=28):   # bát thủy tinh mỏng + mặt nước
    vo = lat('vo', [([(0, .004), (R*.62, .004), (R*.9, H*.45), (R, H)], '#c4ecf6'), ([(R, H), (R*1.03, H+.004), (R*.99, H+.007)], '#ffffff')], seg)
    vo2 = lat('v', [([(R*.985, H), (R*.88, H*.45), (R*.6, .010), (0, .010)], '#dff6fb')], seg); vo = fuse('vo', [vo, vo2])
    k = lambda y: np.interp(y, [.004, H*.45, H], [R*.62, R*.9, R])*.965
    nuoc = lat('nuoc', [([(0, .012), (k(.012), .012), (k(H*.45), H*.45), (k(H*.80), H*.80)], '#58b8e0'), ([(k(H*.80), H*.80), (R*.4, H*.80), (0, H*.80)], NUOC)], seg); return vo, nuoc
@P('bat', elev=34)
def f():
    R, H = .150, .085; vo, nuoc = bat(R, H); r = random.Random(4)
    mu = sculpt('muoi', [([box((R*.62*math.cos(k*2.4)*math.sqrt((k+.5)/20), H*.80+.004+.004*(k % 3), R*.62*math.sin(k*2.4)*math.sqrt((k+.5)/20)+.045), .009, .008, .009, .002, (20*k, 33*k, 11*k)) for k in range(20)], '#ffffff')], .0036, tris_max=700); return [vo, nuoc, mu]
@P('batda', elev=34)
def f():   # bát to nước uống được, đá do người lớn thả
    R, H = .255, .135; vo, nuoc = bat(R, H, 34)
    da = sculpt('da', [([box((x, H*.80+.006, z), .034, .030, .034, .010, (a, b, a*.6)) for x, z, a, b in ((-.05, .13, 12, 20), (.09, .11, -14, 50), (.165, .02, 10, 10), (-.155, .05, -10, 70), (.03, -.02, 16, 35), (-.09, -.10, -12, 15), (.08, -.13, 10, 60))], lambda P_, n: mix('#a8def2', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.3+nz3(P_, 30)*.3, -.1, .8)))], .0065, tris_max=1300); return [vo, nuoc, da]
@P('dongho', elev=8, azim=-8)
def f():   # đồng hồ bếp: vạch xanh là một khắc
    def mat(P_, n):
        x, y = P_[:, 0], P_[:, 1]-.155; q = np.hypot(x, y); a = np.degrees(np.arctan2(x, y)) % 360; c = np.tile(hexrgb('#fffdf4'), (len(P_), 1)); c = np.where(((a < 90) & (q < .098) & (q > .03))[:, None], hexrgb('#a4dc8c'), c)
        for m in range(12): d = np.abs((a-m*30+180) % 360-180); c = np.where(((d*q*.01745 < (.0052 if m % 3 == 0 else .003)) & (q > (.080 if m % 3 == 0 else .090)) & (q < .106))[:, None], hexrgb('#3c6c88'), c)
        return c
    than = sculpt('than', [(cyl((0, .155, -.032), (0, .155, .018), .130), '#f0826c'), (ring((0, .155, .020), .124, .011, axis='z', n=30), '#ffcf5a'), ([cap((s*.075, .06, -.01), (s*.10, .010, .0), .014) for s in (-1, 1)], '#4a94b0'), (cap((0, .28, -.008), (0, .302, -.008), .020), '#4a94b0')], .0062, tris_max=1300)
    face = grid('mat', lambda u, v: np.stack([.114*v*np.sin(u*2*math.pi), .155+.114*v*np.cos(u*2*math.pi), 0*u+.0215], 1), 96, [0, .25, .27, .68, .72, .78, .80, .85, .87, .92, .94, 1], mat, jitter=0, flip=False)
    kim = sculpt('kim', [(cap((0, .155, .034), (0, .243, .034), .0075, .0045), '#d84c3c'), (ball((0, .155, .034), .013), '#d84c3c')], .0034, tris_max=260, pivot=(0, .155, .034)); return [than, face, kim]
@P('gieng', elev=10, azim=-14)
def f():   # trục quay, dây và gàu; gốc là chân giếng
    truc = sculpt('truc', [(cyl((0, 1.36, -.42), (0, 1.36, .50), .062), wood('#e2b07a', '#a8744a', 40, 2)), ([ring((0, 1.36, z), .066, .012, axis='z') for z in (-.16, -.11, -.06, -.01, .04, .09, .14)], '#f4e4bc'), ([cap((0, 1.36, .54), (.23, 1.36, .54), .030), cap((0, 1.36, .50), (0, 1.36, .56), .036)], '#3c80a6'), (cap((.23, 1.36, .54), (.23, 1.36, .72), .040), '#f0826c')], .0125, tris_max=1300, pivot=(0, 1.36, 0))
    day = sculpt('day', [(cap((0, 1.30, 0), (0, .52, 0), .013), '#f0dcae')], .0062, tris_max=160, pivot=(0, 1.30, 0))
    go = lambda P_, n: mix(W1(P_, n), '#a8744a', (np.abs(np.mod(np.arctan2(P_[:, 2], P_[:, 0])*2.2, 1)-.5) > .44)*.7)
    gau = sculpt('gau', [(lathe([(0, .16), (.105, .16), (.135, .38), (.120, .38), (.098, .19), (0, .19)]), go), ([ring((0, .21, 0), .112, .010), ring((0, .33, 0), .130, .010)], '#3c80a6'), (tube([(.130*math.cos(a), .37+.155*math.sin(a), 0) for a in np.linspace(0, math.pi, 9)], .009), '#3c6c88'), (cyl((0, .33, 0), (0, .345, 0), .118), '#6cc8ec')], .0078, tris_max=1300, pivot=(0, .27, 0)); return [truc, day, gau]
# ── mô hình khổng lồ: bức tường tế bào. Hình được xoay sẵn TH độ; trong cảnh prop xoay ngược lại, nhờ vậy đổi cỡ + xoay prop làm cả tường ngả mềm mà các ô vẫn liền nhau
TH, CW, CH, TK = -38.55, .46, .36, .036
O = [(r_, x, w) for r_ in range(3) for x, w in ([(-CW, CW), (0, CW), (CW, CW)] if r_ != 1 else [(-CW*1.25, CW/2), (-CW/2, CW), (CW/2, CW), (CW*1.25, CW/2)])]
def quay(ob, piv=None): xoay(ob, (0, 0, TH)); return set_pivot(ob, tuple(rotm((0, 0, TH)) @ np.array(piv))) if piv is not None else ob
def tui(name, c, w, s=1.0, nhan=False, us=26, vs=9):   # túi nước: gối tròn góc; nhan = xẹp, nhăn
    a, b, d = (w-TK)/2-.004, (CH-TK)/2-.003, .125; sp = lambda t, e: np.sign(t)*np.abs(t)**e
    def f(u, v):
        o = v*math.pi*.60; t = u*2*math.pi; e = .50; q = np.sin(o); x, y, z = sp(np.cos(t), e)*sp(q, .8), sp(np.sin(t), e)*sp(q, .8), sp(np.cos(o), .75); k = 1.0
        if nhan: k = 1-.20*(.5+.5*np.sin(t*5+c[0]*9))*q-.10*np.sin(t*3+1); z = z*(.62+.22*np.sin(x*7+y*5+c[0]*5))
        return np.stack([c[0]+a*s*x*k, c[1]+b*s*y*k-(.028 if nhan else 0), c[2]+d*s*z], 1)
    def col(P_, n):
        x, y = (P_[:, 0]-c[0])/(a*s), (P_[:, 1]-c[1])/(b*s); C = mix('#2f8fd0', '#8cdcf8', ss(n[:, 1]*.6-n[:, 0]*.25+n[:, 2]*.15, -.5, .8))
        if nhan: return mix(mix(C, '#4a7fa8', .45), '#2c6490', ss(np.sin(x*9+np.sin(y*6)*2), .55, 1.)*.7)
        return mix(C, '#d8f4ff', ss(np.maximum(np.abs(x), np.abs(y)), .90, .99)*.7)
    g = grid(name, f, us, vs, col, jitter=0, flip=True)
    if nhan: return g
    dr = min(.040, a*.42); ring_ = grid('c', lambda u, v: np.stack([c[0]+(dr*(.62+.38*v))*np.cos(u*2*math.pi), c[1]-b*.34+(dr*(.62+.38*v))*np.sin(u*2*math.pi), 0*u+c[2]+d+.004], 1), 16, 2, '#ffffff', jitter=0, flip=True); sang = grid('h', lambda u, v: (lambda X, Y: np.stack([X, Y, c[2]+d*(1-.10*np.abs((X-c[0])/a)**3-.16*np.abs((Y-c[1])/b)**3)+.003], 1))(c[0]-a*.36+min(.052, a*.34)*v*np.cos(u*2*math.pi), c[1]+b*.44+.019*v*np.sin(u*2*math.pi)), 14, 2, '#eafaff', jitter=0, flip=True)
    return fuse(name, [g, ring_, sang])
def vach(name, cells, x0, x1, rows, vox=.0125, tm=3000):
    H = rows*CH; bars = [box(((x0+x1)/2, r_*CH, 0), (x1-x0)/2+TK/2, TK/2, .15, .012) for r_ in range(rows+1)]; pos = {(r_, round(x+e*w/2, 3)) for r_, x, w in cells for e in (-1, 1)}
    bars += [box((x, (r_+.5)*CH, 0), TK/2, CH/2, .15, .012) for r_, x in pos]
    hat = [ell((x+e*(w/2-TK/2-.030), (r_+.5)*CH+q*(CH/2-TK/2-.030), .132), .036, .026, .022, (0, 0, 35*e*q)) for r_, x, w in cells for e, q in (((-1, 1), (1, -1)) if w > .3 else ((1, 1),))]
    return sculpt(name, [(bars, lambda P_, n: mix(mix('#2c8a50', '#4cac54', ss(n[:, 1], -.4, .9)), '#96d85c', ss(n[:, 2], .3, .8))), (box(((x0+x1)/2, H/2, -.143), (x1-x0)/2, H/2, .012, .004), '#dcf4c4'), (hat, lambda P_, n: mix('#1f8a4c', '#7ce078', ss(n[:, 1]*.5+n[:, 2]*.5, .1, 1.)))], vox, tris_max=tm)
@P('tuong', elev=6, azim=-14)
def f():
    out = [quay(vach('vach', O, -1.5*CW, 1.5*CW, 3))]
    for r_ in range(3): out.append(quay(fuse(f'nhan{r_}', [tui('n', (x, (q+.5)*CH, 0), w, .72, True) for q, x, w in O if q == r_])))
    for k, (r_, x, w) in enumerate(O): c = (x, (r_+.5)*CH, 0); out.append(quay(tui(f't{k}', c, w), c))
    return out
@P('khaynuoc', elev=24)
def f():   # khay nước dưới chân tường
    a, b = .86, .40; kh = sculpt('khay', [([box((0, .07, s*b), a+.03, .07, .028, .02) for s in (-1, 1)]+[box((s*a, .07, 0), .028, .07, b+.02, .02) for s in (-1, 1)]+[box((0, .015, 0), a, .015, b, .01)], lambda P_, n: mix('#3f8fb0', '#b8ecf4', ss(n[:, 1], .2, .95)))], .0165, tris_max=900)
    pl = lambda y, c: grid('p', lambda u, v: np.stack([(u*2-1)*(a-.02), 0*u+y+.004*np.sin(u*30)*np.sin(v*9), (v*2-1)*(b-.02)], 1), 19, 9, c, wrap=False, jitter=0, flip=True)
    n1 = pl(.105, lambda P_, n: mix('#4cb4e4', '#c8f2ff', ss(np.sin(P_[:, 0]*16+np.sin(P_[:, 2]*13)*1.5), .7, 1.)*.7)); n1.name = 'nuoc'; n2 = pl(.108, lambda P_, n: mix('#8fa4e0', '#ece8ff', ss(np.sin(P_[:, 0]*16+np.sin(P_[:, 2]*13)*1.5), .6, 1.)*.8)); n2.name = 'man'
    r = random.Random(3); mu = sculpt('muoi', [([box((r.uniform(-.78, .78), .118, r.uniform(.22, .35)), .024, .020, .024, .004, (r.uniform(0, 90), r.uniform(0, 90), 0)) for _ in range(26)], '#ffffff')], .010, tris_max=900); return [kh, n1, n2, mu]
@P('giot')
def f():   # bốn giọt nước to
    out = []
    for k in range(4): out.append(sculpt(f'd{k}', [([ell((0, -.012, 0), .058, .058, .052), cap((0, .012, 0), (0, .088, 0), .040, .006)], lambda P_, n: mix('#38a4e0', '#e0f8ff', ss(n[:, 1]*.4+n[:, 2]*.5-n[:, 0]*.4, .15, 1.05)))], .0075, tris_max=330, pivot=(0, 0, 0)))
    return out
@P('lomuoi', elev=8)
def f():   # lọ muối khổng lồ, gốc ở đáy
    th = lambda P_, n: np.where(((P_[:, 1] > .12) & (P_[:, 1] < .33))[:, None], hexrgb('#8c7cc0'), mix('#dfe8f4', '#ffffff', ss(n[:, 0]*-.4+n[:, 1]*.3+n[:, 2]*.4, -.3, .8)))
    return sculpt('lo', [(lathe(curve([(0, 0), (.17, .0), (.19, .05), (.185, .24), (.150, .43), (.135, .47), (0, .47)], 4)), th), (lathe(curve([(0, .46), (.150, .46), (.155, .54), (.10, .62), (0, .64)], 4)), metal('#9cb4c8', '#ffffff', '#6c88a4')), ([ell((x, .625, z), .015, .02, .015) for x, z in ((0, .02), (.05, .03), (-.05, .03), (.0, -.05), (.0, .075))], '#3c5470'), (box((0, .225, .183), .042, .042, .010, .008, (0, 0, 45)), '#ffffff'), ([ball((-.085, .225, .165), .012), ball((.085, .225, .165), .012)], '#ffe07a')], .0095, tris_max=1900)
@P('salad', elev=30)
def f():   # bát rau trộn: xà lách giòn, cà chua, dưa chuột, không có hành
    b = sculpt('bat', [(lathe([(0, 0), (.10, 0), (.20, .09), (.215, .13), (.20, .13), (.18, .09), (0, .06)]), wood('#d89c5c', '#a8703c'))], .0075, tris_max=700); c = bui('rau', .12, L=.25, W=.095, n=(8, 5, 3), at=(0, .06, 0), floor=.05)
    q = [(.150*math.cos(a), .150, .150*math.sin(a)) for a in (.5, 1.6, 2.7)]; q2 = [(.155*math.cos(a), .148, .155*math.sin(a)) for a in (1.05, 2.15, 3.3, 0)]
    return [b, c, sculpt('qua', [([ell(p, .036, .034, .036) for p in q], lambda P_, n: mix('#e04a34', '#ff9a74', ss(n[:, 1]*.6+n[:, 2]*.4, .2, 1.))), ([cyl((p[0], p[1]-.004, p[2]-.004), (p[0], p[1]+.008, p[2]+.008), .036) for p in q2], lambda P_, n: mix('#3f9a48', '#e4f8c0', ss(n[:, 1]+n[:, 2], .7, 1.2)))], .0055, tris_max=1100)]
@P('khan', elev=30)
def f():   # khăn sạch kẻ ô
    m = [.06, .10, .30, .34, .66, .70, .90, .94]; e = edges(3, m, .002)
    def c(P_, n): x, z = P_[:, 0]/.72+.5, P_[:, 2]/.30+.5; k = sum((((q > a) & (q < b))*1. for q in (x, z) for a, b in zip(m[::2], m[1::2]))); return mix('#fffdf6', '#6cc0d0', np.clip(k, 0, 1.4)*.62)
    return grid('khan', lambda u, v: np.stack([(u-.5)*.72, .006+.004*np.sin(u*9)*np.sin(v*7)+0*u, (v-.5)*.30], 1), e, e, c, wrap=False, jitter=0, flip=True)
# ── hai hình chụp cho Kính Mờ Bếp (không dùng trong cảnh)
def o1(cang):
    c = (0, .5*CH, 0); return [vach('v', [(0, 0, CW)], -CW/2, CW/2, 1, .010, 900), tui('t', c, CW, 1.0 if cang else .72, not cang)]
@P('h_xep', elev=6, azim=-8)
def f(): return o1(False)
@P('h_cang', elev=6, azim=-8)
def f(): return o1(True)
@P('h_la0', elev=10, azim=-24)
def f(): return khung(1.0)
@P('h_la4', elev=10, azim=-24)
def f(): return khung(0)
P.run()
for q in ('h_xep', 'h_cang', 'h_la0', 'h_la4'):
    if os.path.exists(f := f'/home/user/book/ch16/src/_raw/props/{q}.glb'): os.remove(f)
