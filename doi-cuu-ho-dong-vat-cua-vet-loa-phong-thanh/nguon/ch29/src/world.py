import sys, os, json; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
RUNG = dict(snow=False, ground=['#a07c54', '#c0986a', '#84643f'], far=['#dfeaf5', '#f8fbff'], hill=.9, grass=['#d8e88c', '#a8cc68', '#78a850', '#4f8848'], density=0, flowers={}, mount=['#8cacd8', '#b8cfea', '#f8fbff'], bark=['#5c4c58', '#7c6460', '#a08878'], edge='#c8b48c', beach=0, waterCol=['#4c9cc4', '#8ccfe4', '#3a7ca8', '#d8f2f8'])
W = World('/home/user/book/ch29', zones=dict(a=-12.5, b=0, c=12.5), theme='arctic', seed=29, path='board', theme_over=RUNG); W_init(W)
CR, BL, TE, RE, YE, GO = '#fffaf0', '#3c80a6', '#3a8a94', '#e0604c', '#ffc84a', '#9a6c50'
rr = W.rs; SNOW = lambda P, n: mix('#a8c6ea', '#ffffff', ss(n[:, 1]+nz3(P, 3)*.12, -.05, .75)); import deco; deco.SNOW = SNOW
_m = W.mesh
def mesh(V_, F_, col, prof='prop', *a, **k):   # nền rừng: đất lá mục nâu ấm, thảm rêu xanh non; xa dần là sườn đồi còn loang tuyết
    if prof == 'terrain':
        def col(P, n):
            X = P*np.array([1, 0, 1]); a_ = nz3(X, .75, 3, 2); b = nz3(X, 2.6, 8); c = mix('#94704a', '#c49a68', ss(a_+b*.4, -.4, .5)); c = mix(c, '#e0b478', ss(nz3(X, 6.5, 5), .22, .4)*.5); c = mix(c, mix('#6ca44c', '#b0d868', ss(b, -.3, .3)), ss(nz3(X, .62, 21, 2)+.25*b, -.20, .10)*.94)
            z = P[:, 2]; s = ss(-z+2.6*nz3(X, .30, 9, 2), 7.2, 9.6); c = mix(c, mix('#dbe8f6', '#ffffff', ss(nz3(X, .5, 4), -.3, .4)), s); return mix(c, '#b0a47c', s*ss(nz3(X, .33, 31, 2), .20, .30)*ss(-z, -30, -9)*.55)
    return _m(V_, F_, col, prof, *a, **k)
W.mesh = mesh
def vansam(x, z, s=1.0, y=None, far=False, mu=False, c=('#205a58', '#69ac8c')):   # vân sam đen: thân mảnh, ngọn nhọn như cây nến
    wx = W.x0+x; y0 = W.h(wx, z) if y is None else y; zs, W.zn = W.zn, 'all'; W.add(cyl((x, y0-.05, z), (x, y0+.6*s, z), .075*s, .06*s), '#6a5460', 'wood', res=.22, bake=False); rot = rr.uniform(0, 6); nt = 4 if far else 7; n = 8 if far else 12; T_ = []
    for k in range(nt):
        t = k/(nt-1); R_ = (.60-.44*t)*s*(1.12 if far else 1); yb = y0+(.36+2.35*t)*s; H = (.92-.30*t)*s*(1.35 if far else 1); V_ = [(x, yb+H, z)]; T_.append((yb, R_))
        for i in range(n): a = rot+k*.7+PI2*i/n; q = R_*(1 if i % 2 == 0 else .72); V_.append((x+math.cos(a)*q, yb-(.11*s if i % 2 == 0 else -.02*s), z+math.sin(a)*q))
        F_ = [(0, 1+i, 1+(i+1) % n) for i in range(n)]; _m(V_, F_, lambda P, m, yb=yb: mix(c[0], c[1], ss(P[:, 1]-yb+nz3(P, 3)*.12*s, -.12*s, .5*s)), 'foliage', bake=False, smooth_=True, flip_to=(0, 1, 0))
        if far and rr.random() < .6: _m([(x, yb+H+.03*s, z)]+[(x+(p[0]-x)*.66, p[1]+(yb+H-p[1])*.34+.05*s, z+(p[2]-z)*.66) for p in V_[1:]], F_, '#f4f9ff', 'foliage', bake=False, smooth_=True, flip_to=(0, 1, 0))
    W.zn = zs; W.foot.append((wx-.3*s, wx+.3*s, z-.3*s, z+.3*s)); -3.4 < z < 3.2 and W.block(x, z, .26*s); return [x, z, T_]
t0 = W.tree; W.tree = lambda x, z, s=1.0, kind='round', y=None: vansam(x, z, s*1.15, y, far=True, c=('#3a7480', '#8cbcb4') if z < -24 else ('#2a6468', '#74ac98')) if kind == 'pine' else t0(x, z, s, kind, y)
def bach(x, z, s=1.0, H=3.5, lean=.0, la=26, y=None):   # bạch dương trắng đầu xuân: vỏ trắng sẹo đen, cành mảnh, lá non lấm tấm
    y0 = W.h(W.x0+x, z) if y is None else y; n = 10; m = 26; V_ = []; f = lambda t: (x+lean*t*t+.05*math.sin(t*5+x), y0-.05+H*s*t, z)
    for k in range(m): t = k/(m-1); c = f(t); r = (.125-.085*t)*s*(1.35 if k == 0 else 1.1 if k == 1 else 1); V_ += [(c[0]+math.cos(PI2*i/n)*r, c[1], c[2]+math.sin(PI2*i/n)*r) for i in range(n)]
    vo = lambda P, q: mix(mix('#c4c0d4', '#fffaf0', ss(q[:, 0]*-.5+q[:, 2]*.7, -.8, .5)), '#4c4450', ss(nz3(P*np.array([1.6, 7.5, 1.6]), 1.5, 7), .24, .36)*.88)
    _m(V_, [(k*n+(i+1) % n, k*n+i, (k+1)*n+i, (k+1)*n+(i+1) % n) for k in range(m-1) for i in range(n)], vo, 'wood', smooth_=True, flip_to=None); ob = W.B[[k for k in W.B][-1]][-1] if 0 else None
    D_ = []
    for j in range(9):
        t = .42+.55*j/8; c = f(t); a = j*2.4+x; L = (.85-.55*(t-.42)/.58)*s; e = (c[0]+math.cos(a)*L, c[1]+L*.75, c[2]+math.sin(a)*L*.6); W.add([rod(c, e, .022*s*(1.3-t), .006*s, m=4)], '#8c7c84', 'wood', res=.3, bake=False)
        for _ in range(max(1, la//9)): u = rr.uniform(.45, 1.05); D_.append(tuple(c[i]+(e[i]-c[i])*u+rr.uniform(-.10, .10)*s for i in range(3)))
    dots(W, D_, .042*s, '#c4dc6c', 'foliage'); W.clear(x-.2, x+.2, z-.2, z+.2); -3.4 < z < 3.2 and W.block(x, z, .17*s)
def lamuc(x0, x1, z0, z1, n, y=None, s=1.0):   # lá khô rụng nằm rải trên nền
    L_ = {}
    for k in range(n):
        x, z = rr.uniform(x0, x1), rr.uniform(z0, z1); a = rr.uniform(0, 6.28); q = rr.uniform(.045, .085)*s; yy = (W.h(W.x0+x, z) if y is None else y)+.012; c, d = math.cos(a)*q, math.sin(a)*q; V_, F_ = L_.setdefault(int(rr.integers(0, 4)) if hasattr(rr, 'integers') else rr.randrange(4), ([], [])); i = len(V_); V_ += [(x+c, yy+rr.uniform(0, .02), z+d), (x+d*.55, yy+.012, z-c*.55), (x-c, yy+rr.uniform(0, .02), z-d), (x-d*.55, yy+.004, z+c*.55)]; F_.append((i, i+1, i+2, i+3))
    for k, (V_, F_) in L_.items(): _m(V_, F_, ('#c8843c', '#e0aa58', '#9c6440', '#d8944c')[k], 'prop', flip_to=(0, 1, 0), bake=False)
def reu(x, z, s=.4, y=None):   # gối rêu tròn
    y = W.h(W.x0+x, z) if y is None else y; W.add([ell((x+a*s, y-.01, z+b*s), .55*s*r, .20*s*r, .42*s*r) for a, b, r in ((0, 0, 1), (.42, .10, .7), (-.40, .14, .75))], lambda P, n: mix('#5c9448', '#bcdc6c', ss(n[:, 1]+nz3(P, 14)*.5, -.1, 1)), 'foliage', res=.36)
def mamnon(x, z, n=8, h=.13, sp=.13): blades(W, x, z, n, h, sp, '#5ca44c', '#cdee78', .012, .4)
def vquat(x, z, s=.4):   # bụi việt quất: cành đỏ tía, lá non, vài chùm hoa chuông hồng nhạt
    y = W.h(W.x0+x, z); T_ = [(x+math.cos(a)*q*s, y+(.55+.5*math.sin(a*3)*.3+.25*(1-q))*s, z+math.sin(a)*q*s*.6) for a, q in [(k*2.4, .25+.75*math.sqrt(k/14)) for k in range(14)]]; W.add([rod((x, y, z), p, .012, .006, m=3) for p in T_], '#a05a58', 'wood', res=.3); W.add([ell(p, .085*s*1.6, .06*s*1.6, .075*s*1.6) for p in T_], lambda P, n: mix('#6c9c50', '#d0e480', ss(n[:, 1], -.4, .8)), 'foliage', res=.26); dots(W, [(p[0]+.02, p[1]-.05*s, p[2]+.10*s) for p in T_[::2]], .026, '#f8d4dc')
def da(x, z, r, y=None, col='#b8a898'): y = W.h(W.x0+x, z) if y is None else y; W.add([ell((x, y+r*.42, z), r, r*.62, r*.82)], lambda P, n: mix(mix('#6c6470', col, ss(n[:, 1]+n[:, 2]*.4+nz3(P, 2.4/r)*.4, -.6, .8)), '#8cb45c', ss(n[:, 1]+nz3(P, 5/r)*.5, .85, 1.2)*.7), 'stone', res=.5)
def vung(x, z, w, d):   # vũng nước tuyết tan nông trên mặt đất
    q = [(x+math.cos(PI2*k/20)*w*(1+.13*math.sin(k*1.9)), z+math.sin(PI2*k/20)*d*(1+.13*math.sin(k*2.3+1))) for k in range(20)]; _m([(a+(a-x)*.12, .010, b+(b-z)*.12) for a, b in q], [tuple(range(20))], '#7c6450', 'stone', flip_to=(0, 1, 0), bake=False); _m([(a, .016, b) for a, b in q]+[(x, .016, z)], [(k, (k+1) % 20, 20) for k in range(20)], lambda P, n: mix('#a8dcf0', '#4c9cc8', ss(-np.hypot((P[:, 0]-x)/w, (P[:, 2]-z)/d), -.95, -.1)), 'trim', flip_to=(0, 1, 0), bake=False)
    [_m([(x+a*w-.10*w, .019, z+b*d), (x+a*w+.12*w, .019, z+b*d+.015), (x+a*w+.10*w, .019, z+b*d+.03), (x+a*w-.12*w, .019, z+b*d+.018)], [(0, 1, 2, 3)], '#f0fbff', 'trim', flip_to=(0, 1, 0), bake=False) for a, b in ((-.3, -.3), (.35, .1), (-.1, .45))]
MU = {}
# ── a · trạm gỗ tròn mái tuyết
W.zone('a')
xetin(W, -3.25, -1.10)
HX, ZF = 1.2, -1.75; W.house(HX, ZF, w=3.3, d=2.4, wh=1.95, rh=2.80, axis='x', wall=('clapboard', '#e8b070'), roof=('shingle', '#3c8c9c'), ridge='#2c6c80', oh=.30, corner=None, base='#a09c98', trimcol='#8a5a44', chimney=(.95, -.35, '#c8a090'), front=True)
for k in range(8): y = .30+.21*k; seg = [(-1.74, 1.74)] if y > 1.52 else ([(-1.74, -1.32), (-.44, .20), (1.28, 1.74)] if y > .55 else [(-1.74, -1.32), (-.44, 1.74)]); [W.add([cap((HX+a, y, ZF+.02), (HX+b, y, ZF+.02), .105)], lambda P, n: mix(mix('#a86a3c', '#eebc78', ss(n[:, 1]+n[:, 2]*.4, -.5, 1.0)), '#8c5434', ss(nz3(P*np.array([.6, 6, 6]), 3, 4), .2, .5)*.35), 'wood', res=.42) for a, b in seg]
W.door(HX-.88, ZF+.09, .74, 1.32, TE); W.window(HX+.74, 1.04, ZF+.09, .92, .74, shutters='#e0604c', frame=CR); W.mark('khoi', HX+.95, 3.72, ZF-1.55)
W.sign('Trạm Canh Mùa Xuân', (HX+.10, 1.585, ZF+.50), 1.95, .30, bg=TE, edge='#24606a')
W.box((HX-.88, .06, ZF+.42), (1.05, .12, .55), '#c8925c', 'wood', 'deck'); W.mark('chuong', -.62, 1.58, -1.22)
[W.add([cyl((-.62+q*.38, 0, -1.22), (-.62+q*.38, 1.80, -1.22), .035, .028)], '#f4ece0', 'wood', res=.4) for q in (-1, 1)]; W.add([cap((-1.08, 1.78, -1.22), (-.16, 1.80, -1.22), .032)], '#f4ece0', 'wood', res=.4); W.block(-1.00, -1.22, .06); W.block(-.24, -1.22, .06)
logs(W, 2.42, -1.52, .62, 4, .07, .34); W.bench(HX+.62, -1.28, .74, col='#c8925c', back=False)
# giày đi tuyết hình giọt nước treo trên vách
for q in (-1, 1): X = HX-.13+q*.10; W.add([tube([(X, .82, ZF+.15), (X-.075, 1.05, ZF+.15), (X-.08, 1.22, ZF+.15), (X, 1.36, ZF+.15), (X+.08, 1.22, ZF+.15), (X+.075, 1.05, ZF+.15), (X, .82, ZF+.15)], .014)], RE, 'trim', res=.35); W.add([rod((X-.07, y, ZF+.15), (X+.07, y, ZF+.15), .006, m=3) for y in (1.0, 1.1, 1.2, 1.28)], CR, res=.3)
# cọc đo tuyết và bảng ngày nắng
SX = 4.75; W.box((SX, .75, -1.85), (.13, 1.5, .05), CR, 'trim'); [W.box((SX, .10+.2*k, -1.82), (.135, .10, .02), RE if k % 2 else BL, 'trim') for k in range(7)]; W.block(SX, -1.85, .1)
W.barrel(3.05, -2.05, .24, .56, BL); W.crate(3.0, -3.0, .45, col='#d8ac74'); W.lamp(-1.75, -2.1, 1.75, TE)
W.mark('gia', 3.60, .012, -.62); W.clear(2.9, 4.3, -1.2, -.1)
vung(-1.62, -1.02, .50, .24); [da(x, z, r) for x, z, r in ((-2.02, -.86, .13), (-1.18, -1.12, .13), (-1.86, -1.26, .12), (-1.38, -.78, .085), (-1.95, -.70, .07))]; W.block(-1.60, -1.0, .56, .26)
for x, z, s, l, n in ((-5.4, -2.2, 1.05, .2, 24), (-4.75, -3.4, .95, -.15, 22), (5.65, -2.4, 1.05, -.2, 24), (6.35, -3.6, 1.0, .1, 20), (-.55, -5.0, .95, .1, 18)): bach(x, z, s, 3.5, l, n)
for x, z, s in ((-6.3, -3.6, 1.15), (-2.9, -4.9, 1.0), (3.9, -4.9, 1.05), (5.2, -5.4, 1.25), (-4.2, -6.0, 1.2), (.9, -6.2, 1.1)): vansam(x, z, s)
for x, z, s in ((-5.2, -1.1, .5), (5.5, -1.1, .45), (1.55, -1.22, .3) if 0 else (4.2, -2.7, .5)): vquat(x, z, s)
[reu(x, z, s) for x, z, s in ((-4.3, -2.3, .45), (4.2, -1.5, .30), (-5.9, -.9, .4), (2.2, 1.55, .35), (-2.0, 1.6, .3), (5.4, 1.5, .35), (-1.8, -2.9, .5))]
lamuc(-6.2, 6.2, -5.5, -.8, 120); lamuc(-6.2, 6.2, 1.25, 2.6, 60); [mamnon(x, z) for x, z in ((-2.2, -2.3), (-3.9, -1.9), (4.6, -1.0), (5.0, -2.9), (-5.0, -2.9), (-.2, 1.5), (1.2, 1.6), (-3.8, 1.55), (3.2, 1.5), (-1.9, -1.75), (3.7, -1.9), (3.4, -2.6))]
# ── b · vũng nước xuân giữa rừng bạch dương
W.zone('b'); PX, WY = 1.15, -.09
W.water(PX-1.55, PX+1.75, -4.0, -2.05, y=WY, shore=.75)
for x, L in ((-.95, 1.15), (.35, 1.25), (1.72, 1.30), (3.10, 1.25)):   # hàng gỗ bạch dương thấp: đứng sau mà ngắm, không che vũng nước
    W.add([cyl((x-L/2, .075, -.86), (x+L/2, .080, -.84), .072, .066, n=12)], lambda P, n: mix(mix('#b8b0c4', '#fffaf0', ss(n[:, 1]+n[:, 2]*.4, -.6, .6)), '#4c4450', ss(nz3(P*np.array([7, 1.6, 1.6]), 1.5, 7), .24, .36)*.85), 'wood', res=.7); W.add([cyl((x+q*(L/2), .077, -.85), (x+q*(L/2+.008), .077, -.85), .056, n=12) for q in (-1, 1)], '#ecc890', 'wood', res=.5); W.block(x, -.85, L/2, .07)
W.sign('Khẽ thôi nhé!', (4.55, .74, -1.05), 1.05, .30, bg=RE, edge='#a83c34', post=True)
W.table(-2.75, -1.15, 1.30, .66, .52, id='ban', col='#e0b078', leg=BL)
W.crate(-4.0, -1.35, .44, col='#d8ac74'); W.add([box((-4.0, .53, -1.35), .17, .09, .11, .03)], TE, 'trim', res=.5); W.add([cyl((-3.93, .53, -1.24), (-3.93, .53, -1.22), .045, n=12)], YE, 'trim', res=.4); W.add([cap((-4.08, .6, -1.35), (-4.08, 1.16, -1.35), .012)]+[cap((-4.08-.2+.03*k, .84+.10*k, -1.35), (-4.08+.2-.03*k, .84+.10*k, -1.35), .009) for k in range(4)], '#5a6c84', 'trim', res=.3)   # máy dò sóng có ăng-ten
# chỗ ngủ đông: gò lá mục và rêu, cắm cờ cam nhỏ
lamuc(-1.40, -.50, -2.02, -1.52, 34, .05); W.add([ell((-.95, .0, -1.78), .46, .13, .26)], lambda P, n: mix('#7c5438', '#c08c54', ss(n[:, 1]+nz3(P, 9)*.6, -.2, 1)), 'stone', res=.5); lamuc(-1.25, -.65, -1.96, -1.60, 26, .115); W.add([ell((-.80, .025, -1.555), .115, .062, .05)], '#4c342c', 'stone', res=.4); W.cyl((-1.22, 0, -1.70), .012, .50, '#8a5c48', prof='trim', res=.3); W.add([extr([(0, 0), (.20, -.062), (0, -.124)], .012, (-1.21, .49, -1.70))], '#ff8c3c', 'trim', res=.4); W.block(-.95, -1.78, .46, .26); W.mark('hoc', -.95, .12, -1.70)
# bậu đá rêu bên mép nước, lau khô, gỗ mục, gốc cây
da(.95, -1.86, .25, -.075, '#c4b4a0'); reu(.62, -1.78, .28, 0); da(2.42, -2.12, .17, -.06); da(-.62, -3.85, .24, -.05); da(3.10, -3.95, .28, -.05); da(-.52, -3.35, .15, -.05); reu(3.25, -3.55, .4, 0); reu(-.75, -3.45, .35, 0); da(-.30, -2.35, .17, -.05); da(2.95, -2.0, .20, -.05); W.mark('bau', .95, .150, -1.86); khuc(W, 2.75, -4.15, 1.7, .13, 8, nam=False)
[blades(W, x, z, 9, h, .16, '#a88c50', '#ecd898', .013, .35, y=-.10) for x, z, h in ((-.42, -3.2, .62), (-.25, -3.6, .7), (2.95, -2.7, .55), (3.1, -3.3, .68), (.35, -4.05, .6), (1.6, -4.1, .55))]; [mamnon(x, z, 9, h) for x, z, h in ((.25, -1.80, .16), (1.30, -1.72, .13), (2.35, -1.80, .17), (-.45, -2.0, .15), (3.35, -1.75, .16), (-1.75, -1.75, .14), (3.9, -1.5, .13), (-3.3, -2.1, .14), (-.3, 1.5, .13), (2.2, 1.55, .13), (-2.4, 1.6, .13), (4.2, 1.5, .13))]
W.cyl((-5.2, 0, -3.0), .34, .42, '#a87c5c', r2=.30, prof='wood', res=.6); W.add([cyl((-5.2, .42, -3.0), (-5.2, .435, -3.0), .28, n=18)], '#ecc890', 'wood', res=.6); W.block(-5.2, -3.0, .34)
for x, z, s, l, n in ((-4.7, -2.35, 1.1, -.2, 26), (-3.35, -3.3, 1.0, .12, 22), (-2.0, -4.6, .95, -.1, 20), (4.35, -2.9, 1.1, .16, 26), (3.85, -4.7, .95, -.12, 20), (5.6, -2.0, 1.1, .2, 26), (-6.0, -4.1, 1.0, .1, 20), (.55, -5.3, .9, .08, 18)): bach(x, z, s, 3.6, l, n)
for x, z, s in ((-3.9, -5.4, 1.2), (-1.0, -6.0, 1.05), (2.4, -6.1, 1.15), (5.0, -5.6, 1.25), (6.6, -3.6, 1.1), (-6.4, -2.4, 1.0)): vansam(x, z, s)
for x, z, s in ((-3.7, -2.3, .5), (3.7, -2.35, .45), (5.0, -1.7, .4), (-2.2, -2.5, .45)): vquat(x, z, s)
[reu(x, z, s) for x, z, s in ((-1.9, -2.2, .45), (3.6, -1.35, .3), (1.95, -1.75, .25), (-4.6, -1.0, .35), (-.9, 1.6, .35), (3.2, 1.6, .3), (-3.6, 1.55, .3))]; lamuc(-6.2, 6.2, -1.62, -.85, 70); lamuc(-6.2, -.6, -5.4, -1.8, 60); lamuc(3.2, 6.2, -5.4, -1.8, 40); lamuc(-6.2, 6.2, 1.25, 2.6, 60)
# ── c · khay vỏ bạch dương khổng lồ, hàng vân sam xanh lam
W.zone('c')
K_ = 40; el = lambda a, r, y, f=1: (math.cos(a)*2.12*r, y, -1.75+math.sin(a)*.86*r*f)
W.mesh([el(PI2*k/K_, .97, .135) for k in range(K_)], [tuple(range(K_))], '#8c6444', 'stone', flip_to=(0, 1, 0))
V_ = []; RH = [.24+.045*math.sin(5*PI2*k/K_+1)+.02*math.sin(11*PI2*k/K_) for k in range(K_)]
for r_, q in ((1.0, 0), (1.045, .5), (1.03, 1), (.985, 1), (.965, .45)): V_ += [el(PI2*k/K_, r_, RH[k]*q-.02*(q == 0)) for k in range(K_)]
vien = _m(V_, [(j*K_+k, j*K_+(k+1) % K_, (j+1)*K_+(k+1) % K_, (j+1)*K_+k) for j in range(4) for k in range(K_)], lambda P, n: mix(mix('#c8bcc8', '#fffaf0', ss(n[:, 1]+n[:, 2]*.6, -.6, .7)), mix('#5a4c54', '#d89c64', ss(P[:, 1], .16, .24)), np.maximum(ss(nz3(P*np.array([1.2, 9, 1.2]), 1.6, 7), .20, .32), ss(P[:, 1]-.24-.045*0, .0, .03)*.8)), 'wood', smooth_=True); bm = bmesh.new(); bm.from_mesh(vien.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(vien.data); bm.free()
lamuc(-1.75, 1.75, -2.30, -1.20, 150, .14, 1.9); [W.add([ell((x, .13, z), .24*s, .09*s, .17*s)], lambda P, n: mix('#5c9448', '#bcdc6c', ss(n[:, 1]+nz3(P, 14)*.5, -.1, 1)), 'foliage', res=.4) for x, z, s in ((-1.72, -1.55, 1), (1.76, -1.9, 1.1), (1.45, -1.25, .8), (-1.2, -2.35, 1), (.7, -2.42, 1))]
W.block(0, -1.75, 2.18, .90); W.mark('be', 0, .15, -1.75); W.mark('nhom', -2.95, 0, -.62)
W.sign('Ếch mô hình', (3.95, .84, -1.15), 1.15, .32, bg=TE, edge='#24606a', post=True)
MU['c'] = [vansam(x, z, s) for x, z, s in ((-4.15, -2.75, .92), (4.75, -2.85, .95), (-2.75, -3.75, .85), (3.05, -3.85, .88))]
for x, z, s in ((-1.75, -5.2, 1.0), (-.7, -5.5, 1.1), (.45, -5.3, 1.02), (1.55, -5.5, 1.12), (-5.3, -4.6, 1.2), (5.9, -4.4, 1.2), (-3.7, -5.4, 1.15), (4.3, -5.5, 1.15), (2.7, -5.8, 1.1), (-2.8, -5.9, 1.1)): vansam(x, z, s, c=('#2c6a80', '#7cbcb8'))
for x, z, s, l, n in ((-5.0, -1.75, 1.1, -.2, 26), (5.75, -2.0, 1.1, .2, 26), (-6.3, -3.0, 1.0, .1, 20), (6.6, -3.2, 1.0, -.1, 20)): bach(x, z, s, 3.6, l, n)
for x, z, s in ((-4.1, -1.35, .5), (5.0, -1.2, .45)): vquat(x, z, s)
[reu(x, z, s) for x, z, s in ((-3.5, -3.1, .55), (3.6, -1.75, .4), (-3.3, -1.5, .35), (2.75, -3.1, .5), (0, -3.2, .5), (-1.4, -3.4, .5), (1.5, -3.5, .55), (-5.4, -.9, .4), (.5, 1.6, .4), (-3.0, 1.6, .35), (3.9, 1.55, .35))]; lamuc(-6.2, 6.2, -4.8, -2.75, 100); lamuc(-6.2, 6.2, 1.25, 2.6, 60)
[mamnon(x, z, 10, .15, .16) for x, z in ((-3.9, -2.2), (-2.2, -2.95), (-.8, -3.0), (.8, -3.05), (2.2, -3.0), (4.1, -2.1), (-4.6, -1.05), (4.6, -1.5), (-2.4, 1.6), (-.6, 1.5), (1.5, 1.6), (3.0, 1.5), (5.2, -.95), (-3.3, -.95), (-.1, -3.8), (3.4, -3.0))]
json.dump([[x+0, z, T_[1::2]] for x, z, T_ in MU['c']], open('/home/user/book/ch29/src/_raw/mu.json', 'w'))
# ── chung
W.zone('all', 0)
for x in (-6.3, 6.3): vansam(x, -4.6, 1.2); vquat(x+.4, -1.35, .5)
forest_dry(W, 1.35, kinds=('pine',), s=1.05, zmin=-12.5); W.mountains('alps', col=['#7ca0d4', '#b0cae8', '#fbfdff'], amp=.42)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
