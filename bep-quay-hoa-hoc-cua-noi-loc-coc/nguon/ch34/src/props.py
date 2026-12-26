import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch34/src/_raw/props')
C1, C2, CRU, VO, VO2 = '#ffe9bc', '#fff8e2', '#e4b878', '#c8803c', '#e8ae62'
def tg(pts, r, m=5, col='#fbfdff', name='s'):   # ống mảnh theo đường gấp khúc
    pts = [np.array(p, float) for p in pts]; k = len(pts); rr = r if callable(r) else (lambda t: r)
    def f(u, v):
        t = v*(k-1); i = np.minimum(t.astype(int), k-2); w = (t-i)[:, None]; A = np.array(pts); c = A[i]*(1-w)+A[i+1]*w; d = A[np.minimum(i+1, k-1)]-A[np.maximum(i-0, 0)]; d /= np.linalg.norm(d, axis=1)[:, None]+1e-9
        a = np.cross(d, [0.31, .2, .93]); a /= np.linalg.norm(a, axis=1)[:, None]+1e-9; b = np.cross(d, a); q = u*2*math.pi; R = np.array([rr(x) for x in v]); return c+(a*np.cos(q)[:, None]+b*np.sin(q)[:, None])*R[:, None]
    return grid(name, f, m, k, col, flip=False)
def cau(c, r, col, ry=None, nu=12, nv=8, name='q'):   # quả cầu nhẹ
    ry = ry or r; c = np.array(c, float)
    return grid(name, lambda u, v: c+np.stack([r*np.sin(v*math.pi)*np.cos(u*2*math.pi), ry*np.cos(v*math.pi), r*np.sin(v*math.pi)*np.sin(u*2*math.pi)], 1), nu, nv, col, flip=True)
def poly_banh(w=.115, h=.115, k=1.0):   # dáng lát bánh mì gối: dưới vuông, trên phồng
    p = [(-w*.86, -h), (w*.86, -h), (w*.90, h*.30)]+[(w*.62+w*.40*math.cos(a), h*.62+h*.34*math.sin(a)) for a in np.linspace(-.6, 1.9, 7)]+[(-w*.62+w*.40*math.cos(a), h*.62+h*.34*math.sin(a)) for a in np.linspace(1.24, 3.74, 7)]+[(-w*.90, h*.30)]
    return [(x*k, y*k) for x, y in p]
RUOT = lambda a=C1, b=C2, s='#e6c084': (lambda P_, n: mix(mix(a, b, ss(nz3(P_, 26), -.4, .6)), s, ss(nz3(P_, 95, 4), .38, .5)*.8))
def lat(c, k=1.0, d=.030, ruot=None, vo=VO):
    return [(extr(poly_banh(k=k), d, c), lambda P_, n: mix(vo, VO2, ss(nz3(P_, 22), -.3, .8)*.6)), (extr(poly_banh(k=k*.90), d+.007, c), ruot or RUOT())]
def dom(name, c, r, seed=1, rau=0, tm=420, pivot=None):   # đốm mốc: viền trắng xù, giữa xanh lục
    q = np.random.RandomState(seed); c = np.array(c, float); L_ = [(.0, .0, 1.0)]+[(math.cos(a)*.62, math.sin(a)*.55, q.uniform(.5, .72)) for a in np.linspace(0, 5.3, 5)+q.uniform(0, 1)]
    cen = [(c[0]+x*r, c[1]+y*r) for x, y, s in L_]
    def col(P_, n):
        d = np.min([np.hypot(P_[:, 0]-x, P_[:, 1]-y)/(r*s*.80) for (x, y), (_, _, s) in zip(cen, L_)], 0); g = mix('#2f9478', '#7cc48c', ss(nz3(P_, 70, seed), -.4, .6)); return mix(g, '#fbfdf6', ss(d, .50, .72))
    o = [sculpt('m', [([ell((x, y, c[2]), r*s*.80, r*s*.76, .013) for (x, y), (_, _, s) in zip(cen, L_)], col)], .0046, tris_max=tm)]
    for k in range(12): a = k*.524+q.uniform(0, .2); o.append(tg([(c[0]+math.cos(a)*r*.8, c[1]+math.sin(a)*r*.75, c[2]+.006), (c[0]+math.cos(a)*r*1.45, c[1]+math.sin(a)*r*1.4, c[2]+.018)], .0032, 3))
    for k in range(rau):   # râu trắng dài
        x = c[0]+(k/(rau-1)-.5)*r*1.7; w = q.uniform(-.006, .006); o.append(tg([(x, c[1]-r*.35, c[2]+.010), (x+w, c[1]-r*1.1, c[2]+.020), (x-w*.6, c[1]-r*1.60-q.uniform(0, .018), c[2]+.016)], lambda t: .0052*(1-t*.6), 4))
    return fuse(name, o, pivot=tuple(c) if pivot is None else pivot)
# ── cảnh 1: cặp sách và hộp bánh bỏ quên
@P('cap', elev=14)
def f():
    R, D, Y = '#e8705c', '#b84c44', '#f6c454'; th = [box((0, .012, 0), .21, .012, .085, .02), box((0, .15, .080), .21, .145, .012, .012), box((0, .15, -.080), .21, .145, .012, .012), box((-.205, .15, 0), .012, .145, .085, .012), box((.205, .15, 0), .012, .145, .085, .012)]
    than = sculpt('than', [(th, lambda P_, n: mix(R, D, ss(nz3(P_, 14), .2, .9)*.35)), (box((0, .10, .098), .155, .075, .016, .014), '#4a94b0'), (box((0, .165, .104), .160, .016, .018, .008), '#8cc8dc'), ([box((s*.12, .030, .100), .018, .022, .008, .004) for s in (-1, 1)], Y), (tube([(-.09, .29, -.088), (-.08, .36, -.092), (.08, .36, -.092), (.09, .29, -.088)], .012), D)], .0076, tris_max=1900)
    nap = sculpt('nap', [(box((0, .304, .006), .216, .012, .100, .012), R), (box((0, .245, .106), .216, .070, .011, .012), R), ([box((s*.12, .215, .119), .020, .058, .006, .004) for s in (-1, 1)], '#fff0d0'), ([box((s*.12, .185, .124), .026, .022, .007, .005) for s in (-1, 1)], Y), (extr(star(.036, .016), .012, (0, .245, .119)), Y)], .0068, tris_max=1300, pivot=(0, .300, -.085))
    return [than, nap]
@P('hop', elev=8, azim=0)
def f():   # hộp cơm có nắp trong, đứng nghiêng: nắp quay ra trước
    B, B2 = '#4aa0c0', '#2f7894'
    return [sculpt('hop', [([box((0, .15, -.045), .168, .148, .010, .012), box((0, .012, 0), .168, .012, .050, .010), box((0, .288, 0), .168, .012, .050, .010), box((-.160, .15, 0), .012, .148, .050, .010), box((.160, .15, 0), .012, .148, .050, .010)], B), ([box((s*.176, .15, .020), .012, .044, .030, .008) for s in (-1, 1)], '#f6c454')], .0062, tris_max=1500),
            sculpt('vien', [([box((0, .010, .056), .176, .013, .010, .006), box((0, .290, .056), .176, .013, .010, .006), box((-.166, .15, .056), .013, .150, .010, .006), box((.166, .15, .056), .013, .150, .010, .006)], B2)], .0058, tris_max=700),
            fuse('banh', [sculpt('l', lat((0, .148, -.012), 1.02), .0052, tris_max=1100), *[dom('d', (-.040, .192, .010), .050, 2, rau=11), dom('d2', (.058, .200, .010), .030, 5, rau=6), dom('d3', (.045, .115, .010), .040, 7, rau=9)]]),
            grid('nap', lambda u, v: np.stack([(u-.5)*.310, .022+v*.256, .058+0*u], 1), 2, 2, '#eefaff', wrap=False, flip=False)]
# ── cảnh 2: lọ nhỏ nước, ba túi thử, vòng ngày, bọt xà phòng
def goi(name, k, col, y0=.0, y1=.30, m=14):   # túi phồng ở dưới, dẹt ở miệng
    def f(u, v): y = y0+(y1-y0)*v; q = y/.30; t = u*2*math.pi; w = .160*k*(1-.10*np.exp(-(q/.10)**2)); th = .066*k*np.sin(np.clip(q, 0, 1)**.55*math.pi)**.8*(1-.45*q)+.006*k; r = np.sign(np.cos(t))*np.abs(np.cos(t))**.8; return np.stack([w*r, y, th*np.sin(t)], 1)
    return grid(name, f, 32, m, col, flip=True)
DM = [(-.042, .165, .034, 11), (.046, .182, .028, 12), (.026, .098, .036, 13), (-.052, .086, .025, 14), (.064, .134, .021, 15)]
def tui(kind):
    def f():
        ro = dict(kho=RUOT('#f6d08c', '#fbe2ae', '#d8a050'), thuong=RUOT(), am=RUOT('#f0d6a4', '#f8e6c0', '#d2ac74'))[kind]; dl = dict(thuong=(-.004, .003), am=(.004, -.002), kho=(0, 0))[kind]
        o = [goi('vo', 1.0, lambda P_, n: mix('#bfe6f6', '#ffffff', ss(np.sin(P_[:, 0]*46+P_[:, 1]*20), .6, .95))), fuse('banh', [sculpt('l', lat((0, .128, -.004), 1.0, .026, ro, VO if kind != 'kho' else '#b8783c'), .005, tris_max=1100)]+([tg([(-.05, .19, .0135), (-.02, .165, .0135), (-.03, .135, .0135), (.0, .11, .0135)], .0022, 4, '#b8843c'), tg([(.03, .18, .0135), (.05, .155, .0135), (.04, .13, .0135)], .0022, 4, '#b8843c'), tg([(.02, .08, .0135), (.05, .09, .0135)], .0022, 4, '#b8843c')] if kind == 'kho' else [])),
             tg([(-.150, .292, 0), (-.158, .20, 0), (-.160, .08, 0), (-.150, .010, 0), (0, .004, 0), (.150, .010, 0), (.160, .08, 0), (.158, .20, 0), (.150, .292, 0)], .0040, 5, '#7cc4e4', 'vien'),
             sculpt('khoa', [(box((0, .300, 0), .162, .009, .010, .006), '#3c8cb4'), (box((.120, .301, .004), .024, .015, .014, .006), '#f08a3c')], .006, tris_max=420)]
        if kind != 'kho': o += [dom(f'm{i+1}', (x*(1 if kind == 'am' else -1)+dl[0], y+dl[1], .014), r, s+(20 if kind == 'am' else 0), rau=7 if i < 3 else 0, tm=260) for i, (x, y, r, s) in enumerate(DM)]
        if kind == 'am': o.append(fuse('giot', [cau((x, y, .014), r, lambda P_, n: mix('#3c9cd8', '#d8f2ff', ss(n[:, 1]+n[:, 2]*.5, .4, 1.2)), nu=10, nv=6) for x, y, r in ((-.07, .125, .011), (.0, .145, .013), (.08, .095, .010), (-.02, .055, .012), (.075, .155, .009), (-.075, .20, .009))], pivot=(0, .13, .014)))
        return o
    return f
@P('g_hop', elev=6, azim=0)
def f(): return [sculpt('l', lat((0, .148, -.012), 1.02), .0052, tris_max=700), *[dom('d', (-.040, .192, .010), .050, 2, rau=11), dom('d2', (.058, .200, .010), .030, 5, rau=6), dom('d3', (.045, .115, .010), .040, 7, rau=9)]]
P('tuikho', elev=8, azim=0)(tui('kho')); P('tuithuong', elev=8, azim=0)(tui('thuong')); P('tuiam', elev=8, azim=0)(tui('am'))
@P('lonho')
def f(): return sculpt('lo', [(lathe(curve([(0, 0), (.044, 0), (.050, .012), (.050, .085), (.030, .112), (.018, .118)], 4)), lambda P_, n: mix('#3c94d0', '#a8dcf6', ss(n[:, 2]*.6+n[:, 1]*.4+n[:, 0]*-.3, .3, 1.))), (cyl((0, .112, 0), (0, .130, 0), .024), '#fffaf0'), (cyl((0, .130, 0), (0, .172, 0), .013, .006), '#f0c454'), (ell((0, .050, .049), .020, .024, .005), '#ffffff')], .0046, tris_max=1000)
@P('lich', elev=6, azim=0)
def f():   # vòng mười hai ngày
    R = .185; Y = .235; us = edges(25, [k/12 for k in range(1, 12)], .0015)
    def col(P_, n):
        a = (np.arctan2(P_[:, 0], P_[:, 1]-Y)/(2*math.pi)) % 1; k = np.floor(a*12+1e-6).astype(int) % 12; c = np.where((k % 2 == 0)[:, None], hexrgb('#ffe08a'), hexrgb('#8cc8e4')); return c
    d = grid('mat', lambda u, v: np.stack([v*R*np.sin(u*2*math.pi), Y+v*R*np.cos(u*2*math.pi), .012+0*u], 1), us, [0, .3, 1], col, wrap=False, flip=True)
    dot = [cau((.150*math.sin((k+.5)/12*6.2832), Y+.150*math.cos((k+.5)/12*6.2832), .013), .013 if k < 11 else .020, '#fffdf6' if k < 11 else '#e8604c', nu=8, nv=4) for k in range(12)]
    khung = sculpt('khung', [(cyl((0, Y, -.016), (0, Y, .008), R+.004), '#fffaf0'), ([extr(circle(R+.018, 32), .0, (0, Y, 0))] if False else [ring((0, Y, .006), R+.010, .014, 'z', 32)], '#e08a5c'), (box((0, .030, -.01), .035, .03, .018, .008), '#c8925c'), (box((0, .012, 0), .11, .012, .055, .010), '#c8925c')], .0075, tris_max=1200)
    kim = sculpt('kim', [(extr([(-.013, 0), (.013, 0), (.004, .125), (0, .135), (-.004, .125)], .010, (0, Y, .032)), '#d8483c'), (cyl((0, Y, .018), (0, Y, .042), .022), '#d8483c')], .0042, tris_max=300, pivot=(0, Y, .03))
    return [fuse('khung', [khung, d]+dot), kim]
@P('bot')
def f():   # bọt xà phòng
    q = np.random.RandomState(3); L_ = [(0, .03, 0, .062)]+[(math.cos(k*2.4)*.022*math.sqrt(k+1)*1.35, .022+.02*(k % 3), math.sin(k*2.4)*.020*math.sqrt(k+1)*1.1, q.uniform(.026, .046)) for k in range(1, 17)]
    return fuse('bot', [cau((x, y, z), r, lambda P_, n: mix('#b8e2f4', '#ffffff', ss(n[:, 1]+n[:, 2]*.4, -.4, .5)), nu=10, nv=6) for x, y, z, r in L_]+[cau((.09, .075, .05), .022, '#f8c8dc', nu=8, nv=5), cau((-.08, .085, .04), .018, '#c8d8fa', nu=8, nv=5)])
@P('nuocchay')
def f(): return fuse('cot', [tg([(0, 0, 0), (0, -.10, 0), (0, -.205, 0)], lambda t: .012+.004*t, 8, '#8cd4f2')], pivot=(0, 0, 0))
# ── cảnh 3: lát bánh khổng lồ dưới kính hiển vi
W2, H, ZF, ZB = 1.10, .44, .47, -.55
def lom(ho, amp):   # lõm hang: trả về độ sâu và mức tối
    def g(a, b):
        dp = np.zeros(len(a)); dk = np.zeros(len(a)); ri = np.zeros(len(a))
        for x, y, r, e in ho: d = np.hypot((a-x)/e, b-y)/r; dp = np.maximum(dp, np.clip(1-d**2, 0, 1)**.6*r*amp); dk = np.maximum(dk, ss(-d, -1.0, -.72)); ri = np.maximum(ri, ss(d, .9, 1.02)*ss(-d, -1.35, -1.08))
        return dp, dk, ri
    return g
def rai(n, x0, x1, y0, y1, r0, r1, seed, gap=1.25):
    q = np.random.RandomState(seed); o = []
    for _ in range(4000):
        r = q.uniform(r0, r1); x, y = q.uniform(x0+r, x1-r), q.uniform(y0+r, y1-r); e = q.uniform(1.0, 1.35)
        if all(math.hypot(x-a, y-b) > (r*e+c*d)*gap*.92 for a, b, c, d in o): o.append((x, y, r, e))
        if len(o) >= n: break
    return o
HF = rai(22, -1.02, 1.02, .05, .40, .026, .072, 4); HT = rai(26, -1.02, 1.02, -.48, .42, .028, .062, 9)
MOC = [(-.02, .10), (.42, -.06)]; KHO = (.86, .06)
def cay(x, z, h, r, c, lean=(0, 0), y0=H-.01, m=5):   # một cây nấm mốc: sợi trắng, đầu tròn chứa hạt bụi
    t0, t1 = c; top = (x+lean[0], y0+h, z+lean[1])
    hd = lambda P_, n: mix(mix(t0, t1, ss(n[:, 1]*.7+n[:, 2]*.45, -.1, 1.05)), '#f2fff0', ss(nz3(P_, 34, 3), .34, .46)*.55)
    return [tg([(x, y0-.02, z), (x+lean[0]*.25, y0+h*.35, z+lean[1]*.25), (x+lean[0]*.7, y0+h*.75, z+lean[1]*.7), top], lambda t: .027-.011*t, m, lambda P_, n: mix('#cfe0ea', '#ffffff', ss(n[:, 2]*.6+n[:, 0]*-.4, -.3, .5))), cau((top[0], top[1]+r*.75, top[2]), r*1.22, hd, nu=13, nv=8)]
XL, XD, XO = ('#2ca088', '#b0f0cc'), ('#3f78a8', '#acd8f4'), ('#62b448', '#d8f4a4')
def goc(x, z, R, n, seed):   # sợi trắng bò quanh gốc
    q = np.random.RandomState(seed); o = []
    for k in range(n): a = k/n*6.283+q.uniform(0, .3); L = R*q.uniform(.7, 1.15); b = a+q.uniform(-.5, .5); o.append(tg([(x, H+.012, z), (x+math.cos(a)*L*.5, H+.022, z+math.sin(a)*L*.5), (x+math.cos(b)*L, H+.006, z+math.sin(b)*L)], lambda t: .011*(1-t*.55), 4))
    return o
def soi(x0, x1, seed, tops, n=7):   # sợi ngầm sau mặt cắt: rẽ nhánh trong khoảng x0..x1
    q = np.random.RandomState(seed); o = []; z = ZF+.016
    for k in range(n):
        x, y = [np.interp(k/(n-1)*(len(tops)-1), range(len(tops)), [t_[i] for t_ in tops]) for i in (0, 1)]; x += q.uniform(-.02, .02); tx = x0+(x1-x0)*(k+.5)/n; ty = q.uniform(.05, .20); pts = [(x, y, z)]
        for t in (.3, .6, 1.0): pts.append((x+(tx-x)*t+q.uniform(-.03, .03), y+(ty-y)*t+q.uniform(-.03, .03), z+.004*(k % 3)-.002))
        o.append(tg(pts, lambda t: .0150*(1-t*.45), 5))
        bx, by, _ = pts[2]; s = 1 if k % 2 else -1; o.append(tg([(bx, by, z), (bx+s*.06, by-.05, z), (min(x1, max(x0, bx+s*.13)), max(.035, by-.06-q.uniform(0, .05)), z)], lambda t: .0085*(1-t*.5), 4))
    return o
@P('rung', elev=20, azim=0)
def f():
    q = np.random.RandomState(2)
    vo = sculpt('vo', [([box((s*(W2-.02), H/2, -.04), .028, H/2, .505, .02) for s in (-1, 1)]+[box((0, H/2, ZB), W2, H/2, .028, .02)], lambda P_, n: mix('#d8924a', '#f0bc70', ss(P_[:, 1], .10, .44))), (box((0, .012, -.04), W2-.02, .012, .505, .006), VO)], .026, tris_max=900)
    gt, gf = lom(HT, .55), lom(HF, .60)
    am = lambda P_: np.maximum(ss(-np.hypot(P_[:, 0]-MOC[0][0], (P_[:, 2]-MOC[0][1])*1.0), -.27, -.14), ss(-np.hypot(P_[:, 0]-MOC[1][0], P_[:, 2]-MOC[1][1]), -.27, -.14))
    def ct(P_, n):
        dp, dk, ri = gt(P_[:, 0], P_[:, 2]); c = mix(mix(C1, C2, ss(nz3(P_, 5), -.4, .6)), CRU, dk*.85); c = mix(c, '#a8cfdc', am(P_)*.62); return mix(c, '#f8d48c', ss(P_[:, 0], .60, .72)*.55)
    tren = grid('tren', lambda u, v: np.stack([(u*2-1)*(W2-.03), H-gt((u*2-1)*(W2-.03), ZB+.02+v*(ZF-ZB-.02))[0]+.012*np.sin(u*9)*np.sin(v*5), ZB+.02+v*(ZF-ZB-.02)], 1), 42, 19, ct, wrap=False, flip=True)
    def cf(P_, n): dp, dk, ri = gf(P_[:, 0], P_[:, 1]); return mix(mix(mix('#eebc78', '#f4cc8c', ss(nz3(P_, 6), -.4, .6)), '#a86c3c', dk*.9), '#fff0c8', ri*.8)
    truoc = grid('truoc', lambda u, v: np.stack([(u*2-1)*(W2-.03), .012+v*(H-.012), ZF-gf((u*2-1)*(W2-.03), .012+v*(H-.012))[0]], 1), 60, 14, cf, wrap=False, flip=False)
    nap = sculpt('nap', [(box((0, H/2+.004, .528), W2, H/2-.004, .021, .012), lambda P_, n: np.where((P_[:, 2] > .512)[:, None], mix('#d8924a', '#f4c880', ss(P_[:, 1], .10, .42)), hexrgb(C1)))], .018, tris_max=900); nap = fuse('nap', [nap, sculpt('tay', [(box((0, .335, .562), .20, .020, .014, .012), '#3c80a6'), ([box((s*.17, .335, .556), .024, .034, .012, .008) for s in (-1, 1)], '#f0c454')], .0085, tris_max=260)], pivot=(0, .024, .530))
    rung0 = [w for x, z, h, r, c, l in ((-.88, -.25, .52, .085, XL, (-.05, 0)), (-.66, -.32, .66, .095, XD, (.02, 0)), (-.45, -.26, .48, .078, XO, (.05, 0)), (-.80, .02, .36, .075, XO, (-.05, .02)), (-.57, .00, .50, .088, XL, (.0, .02)), (-.36, .06, .34, .066, XD, (.05, .02)), (-.70, .24, .22, .060, XL, (-.03, .04)), (-.46, .27, .26, .064, XO, (.04, .04)), (-.94, .24, .18, .050, XD, (-.02, .03))) for w in cay(x, z, h, r, c, l)]+goc(-.65, .0, .34, 16, 1)+goc(-.62, .22, .22, 9, 6)
    m1 = [w for x, z, h, r, c, l in ((-.06, .06, .44, .080, XL, (-.03, 0)), (.05, .10, .30, .066, XO, (.04, .02)), (-.03, .19, .20, .055, XD, (-.02, .04))) for w in cay(x, z, h, r, c, l)]+goc(-.02, .10, .20, 11, 3)
    m2 = [w for x, z, h, r, c, l in ((.38, -.10, .50, .084, XD, (-.02, 0)), (.50, -.06, .36, .070, XL, (.05, .01)), (.41, .04, .24, .058, XO, (-.03, .04))) for w in cay(x, z, h, r, c, l)]+goc(.42, -.06, .20, 11, 4)
    gi = [cau((x, H+.004, z), r, lambda P_, n: mix('#3c9cd8', '#e4f7ff', ss(n[:, 1]+n[:, 2]*.4, .35, 1.2)), ry=r*.6, nu=14, nv=8) for x, z, r in ((-.02, .12, .085), (.14, .20, .045), (-.14, -.05, .05), (.42, -.04, .090), (.58, .08, .045), (.28, -.16, .042), (.30, .28, .05))]
    def co(name, x, z, c, kind):
        o = [tg([(x, H-.03, z), (x, H+.36, z)], .012, 6, '#c8925c'), sculpt('la', [(box((x+.115, H+.275, z), .105, .075, .009, .006), c), (([ell((x+.115, H+.262, z+.010), .030, .032, .006), extr([(-.022, 0), (.022, 0), (0, .052)], .010, (x+.115, H+.278, z+.010))], '#ffffff') if kind == 'giot' else ([ell((x+.115, H+.275, z+.010), .030, .030, .006)]+[ell((x+.115+math.cos(a)*.048, H+.275+math.sin(a)*.048, z+.010), .010, .006, .005, (0, 0, math.degrees(a))) for a in np.linspace(0, 5.5, 8)], '#ffffff'))], .0055, tris_max=500)]
        return fuse(name, o)
    kn = [tg([(KHO[0]+a, H+.006, KHO[1]+b), (KHO[0]+a+c, H+.008, KHO[1]+b+d), (KHO[0]+a+c*2.2, H+.006, KHO[1]+b+d*1.2)], .007, 4, '#b8843c') for a, b, c, d in ((-.12, .16, .05, -.05), (.02, .28, .05, -.04), (-.10, -.22, .06, .05), (.06, -.12, .04, .07))]
    return [fuse('banh', [vo, tren, truoc]+kn), nap, fuse('rung0', rung0), fuse('moc1', m1, pivot=(MOC[0][0], H, MOC[0][1])), fuse('moc2', m2, pivot=(MOC[1][0], H, MOC[1][1])), fuse('giot', gi, pivot=(.2, H, 0)), co('co1', .20, -.40, '#3c8cc4', 'giot'), co('co2', .80, -.40, '#f0a43c', 'nang'),
            fuse('soi1', soi(-1.0, -.30, 5, [(-.85, .41), (-.62, .41), (-.42, .41)], 8), pivot=(-.62, .42, ZF+.016)), fuse('soi2', soi(-.32, .42, 6, [(-.42, .33), (-.12, .41), (.05, .41)], 8), pivot=(-.36, .34, ZF+.016)), fuse('soi3', soi(.36, 1.0, 7, [(.30, .27), (.38, .41), (.42, .20)], 7), pivot=(.34, .27, ZF+.016))]
@P('baotu', elev=6, azim=0)
def f():   # hạt bụi nấm: có dù tượng trưng, lúc ngủ nhắm mắt, gặp nước thì mở mắt
    K_ = '#28384c'; r = .085; than = cau((0, r, 0), r, lambda P_, n: mix(mix('#2f9c84', '#a4ecc0', ss(n[:, 1]*.7+n[:, 2]*.4, -.2, 1.)), '#1f7a68', ss(nz3(P_, 40, 2), .36, .46)*.5), nu=18, nv=12)
    mat = [ell((s*.030, r+.012, .078), .012, .016, .008) for s in (-1, 1)]; cu = tube([(-.016, r-.018, .081), (0, r-.026, .083), (.016, r-.018, .081)], .0045)
    nh = [tube([(s*.030-.014, r+.012, .080), (s*.030, r+.003, .082), (s*.030+.014, r+.012, .080)], .0045) for s in (-1, 1)]
    du = grid('d', lambda u, v: np.stack([.17*np.sin(v*1.35)*np.cos(u*2*math.pi), .30+.13*np.cos(v*1.45)-.02*np.abs(np.sin(u*4*math.pi))*v, .17*np.sin(v*1.35)*np.sin(u*2*math.pi)], 1), 24, 6, lambda P_, n: np.where((np.sin(np.arctan2(P_[:, 2], P_[:, 0])*4+.3) > 0)[:, None], hexrgb('#fff4dc'), hexrgb('#f8b860')), flip=True)
    day = [tg([(math.cos(a)*.158, .315, math.sin(a)*.158), (math.cos(a)*.03, 2*r-.01, math.sin(a)*.03)], .004, 3, '#fffaf0') for a in np.linspace(.4, 6.7, 6)[:-1]]
    return [fuse('than', [than]), sculpt('thuc', [(mat+[cu], K_), ([ell((s*.030-.004, r+.018, .0855), .004, .005, .003) for s in (-1, 1)], '#ffffff')], .003, tris_max=500), sculpt('ngu', [(nh+[tube([(-.010, r-.022, .082), (.010, r-.022, .082)], .0045)], K_)], .003, tris_max=400), fuse('du', [du]+day, pivot=(0, .16, 0))]
# ── cảnh 4: túi giấy, thùng có nắp, giẻ lau, đĩa bánh mới
GIAY = lambda P_, n: mix('#e6bc84', '#f2d0a0', ss(P_[:, 1], .02, .30))
@P('tuirac', elev=14)
def f(): return sculpt('tui', [([box((0, .008, 0), .225, .008, .105, .006), box((0, .165, .098), .225, .16, .008, .005), box((0, .165, -.098), .225, .16, .008, .005), box((-.218, .165, 0), .008, .16, .105, .005), box((.218, .165, 0), .008, .16, .105, .005)], GIAY), (box((0, .30, .108), .20, .012, .004, .003), '#c08a50')], .0075, tris_max=1100)
@P('tuigap', elev=14)
def f(): return sculpt('tui', [([box((0, .14, 0), .218, .14, .098, .02), box((0, .30, 0), .205, .055, .040, .012)], GIAY), (box((0, .335, .012), .212, .030, .042, .008), '#c89058'), (box((0, .335, .056), .030, .040, .008, .005), '#e8604c'), (ell((0, .15, .100), .075, .075, .005), '#fff4dc'), (box((0, .15, .106), .045, .010, .003, .002, (0, 0, 45)), '#d8483c'), (box((0, .15, .106), .045, .010, .003, .002, (0, 0, -45)), '#d8483c')], .0075, tris_max=1300)
@P('thung', elev=14)
def f():
    T, T2 = '#3f94a4', '#2c6c7c'; hx, hz, h = .27, .185, .50
    than = sculpt('than', [([box((0, .015, 0), hx, .015, hz, .01), box((0, h/2, hz), hx, h/2, .014, .012), box((0, h/2, -hz), hx, h/2, .014, .012), box((-hx, h/2, 0), .014, h/2, hz, .012), box((hx, h/2, 0), .014, h/2, hz, .012)], T), ([box((0, .10, hz+.010), hx+.008, .016, .012, .006)], T2), (box((0, .03, hz+.055), .07, .012, .045, .006), '#f0c454')], .0095, tris_max=1700)
    than = fuse('than', [than, sculpt('nhan', [(box((0, .30, hz+.012), .11, .085, .010, .008), '#fffaf0'), (extr([(-.034, .045), (.034, .045), (.026, -.045), (-.026, -.045)], .012, (0, .288, hz+.022)), T2), ([box((0, .345, hz+.022), .046, .007, .006, .003), box((0, .357, hz+.022), .016, .007, .006, .003)], T2)], .0045, tris_max=500)])
    nap = sculpt('nap', [(box((0, h+.022, 0), hx+.022, .020, hz+.022, .016), T2), (box((0, h+.050, 0), hx*.72, .016, hz*.66, .012), T), (box((0, h+.074, .04), .055, .010, .016, .006), '#f0c454')], .0095, tris_max=800, pivot=(0, h+.012, -hz-.012))
    return [than, nap]
@P('gielau', elev=30)
def f(): return sculpt('gie', [(box((.24, .014, 0), .095, .014, .070, .012), stripes('#fffaf0', '#5a9cc4', 60, 0, .62)), (box((.235, .034, .004), .075, .010, .056, .010), stripes('#fffaf0', '#f2a04c', 60, 0, .62))], .006, tris_max=700)
@P('vet', elev=40)
def f():   # vết ẩm và vụn bánh chỗ cặp vừa nằm
    q = np.random.RandomState(5); return fuse('vet', [grid('v', lambda u, v: np.stack([v*(.26+.03*np.sin(u*12.566+1))*np.cos(u*6.2832), .004*(1-v**4), v*(.17+.02*np.sin(u*18.85))*np.sin(u*6.2832)], 1), 28, 5, lambda P_, n: mix('#a8d0d8', '#7ab4c4', ss(np.hypot(P_[:, 0], P_[:, 2]*1.5), .10, .24)), flip=True)]+[cau((q.uniform(-.2, .2), .008, q.uniform(-.13, .13)), q.uniform(.008, .015), ('#e8b468', '#c8843c')[k % 2], nu=7, nv=5) for k in range(16)])
@P('diabanh', elev=20)
def f():   # đĩa bánh mì mới
    pl = lathe([(0, 0), (.13, 0), (.235, .024), (.240, .034), (.13, .018), (0, .016)])
    lo = [(ell((-.03, .085, -.055), .165, .072, .070), lambda P_, n: mix('#c87a34', '#f4bc6c', ss(n[:, 1]+nz3(P_, 9)*.3, .0, 1.)))]+[(ell((-.12+.075*k, .150, -.050), .010, .008, .045, (0, 30, 0)), '#ffe2a8') for k in range(3)]
    o = [sculpt('d', [(pl, lambda P_, n: mix('#fffdf8', '#7cc0dc', ss(np.hypot(P_[:, 0], P_[:, 2]), .215, .225)))]+lo, .0062, tris_max=1500)]
    for k in range(3): s = sculpt('l', lat((0, 0, 0), .62, .026), .005, tris_max=420); pp = K(V(s)); a = math.radians(-62); y, z = pp[:, 1]*math.cos(a)-pp[:, 2]*math.sin(a), pp[:, 1]*math.sin(a)+pp[:, 2]*math.cos(a); setV(s, KB(np.stack([pp[:, 0]-.09+.085*k, y+.055+.004*k, z+.085-.004*k], 1))); o.append(s)
    return fuse('dia', o+[sculpt('t', [([ell((.165, .050, .03), .034, .030, .034), ell((.150, .050, -.035), .032, .028, .032)], '#e8503c'), ([ell((.165, .082, .03), .012, .005, .012), ell((.150, .080, -.035), .012, .005, .012)], '#5ca04c')], .005, tris_max=420)])
@P('banhcun', elev=30)
def f():
    b = lambda x, y, z, a: [cap((x-math.cos(a)*.04, y, z-math.sin(a)*.04), (x+math.cos(a)*.04, y, z+math.sin(a)*.04), .013)]+[ball((x+s*math.cos(a)*.046+t*math.sin(a)*.014, y, z+s*math.sin(a)*.046-t*math.cos(a)*.014), .017) for s in (-1, 1) for t in (-1, 1)]
    return sculpt('bat', [(lathe([(0, 0), (.115, 0), (.135, .055), (.125, .060), (.105, .022), (0, .020)]), '#4a9cc0'), (b(-.03, .045, .01, .3)+b(.04, .050, -.02, 1.5)+b(.01, .072, .015, -.5), '#d89a54')], .0062, tris_max=1500)
P.run()
