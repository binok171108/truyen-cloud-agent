import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch24', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=24, path='brick', theme_over=dict(leaf=['#1f7c74', '#44a86c', '#80cc64', '#c4e87c'])); W_init(W)
CR, BL, TE, CO, YE = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c'
r = random.Random(24); TREC = lambda P, n: mix('#c8a04c', '#f4e098', ss(n[:, 0]*.4+n[:, 2]*.6, -.4, .9))
SANH = lambda P, n: mix(mix('#a45c34', '#d88c4c', ss(n[:, 2]*.7-n[:, 0]*.3+n[:, 1]*.2, -.5, .8)), '#ffd48c', ss(n[:, 1]*.55+n[:, 2]*.4-n[:, 0]*.5, .62, .98)*.8)
def vai(x, z, R=.28, h=.52, c=0, y=None, lid=True, res=.62):   # vại sành: 0 da lươn, 1 men lam, 2 men ngọc, 3 men kem
    y = W._floor(x, z) if y is None else y; a, b = (('#a45c34', '#d88c4c'), ('#2f6f9c', '#6cb0d4'), ('#3c8480', '#84ccb4'), ('#d8b07c', '#fbe6bc'))[c]; ba = ('#f4c06c', '#fff4dc', '#fff4dc', '#c87a4c')[c]; X = W.x0+x
    def col(P, n): g = mix(mix(a, b, ss(n[:, 2]*.7-n[:, 0]*.3+n[:, 1]*.2, -.5, .8)), '#fff0c8', ss(n[:, 1]*.55+n[:, 2]*.4-n[:, 0]*.5, .62, .98)*.55); t = (P[:, 1]-y)/h; return np.where(((t > .70) & (t < .84))[:, None], hexrgb(ba), g)
    W.add(lathe([(R*.62, 0), (R*.94, h*.30), (R, h*.52), (R*.95, h*.70), (R*.86, h*.84), (R*.76, h*.92), (R*.86, h*.96), (R*.86, h), (0, h)], (x, y, z), n=20), col, res=res)
    if lid: W.add([cyl((x, y+h, z), (x, y+h+.03, z), R*.92, n=16)], ('#d8a868', '#e8c898', '#c8925c', '#5a9cb4')[c], res=.5); W.add([ball((x, y+h+.05, z), R*.13)], '#8e6656', res=.35)
    if y < .3: W.block(x, z, R)
def nongT(x, y, z, R=.3, c='#ecc87c'):   # nong tre treo tường
    W.add([cyl((x, y, z), (x, y, z+.03), R, n=26)], lambda P, n: mix(c, '#fbe8b4', (((np.floor((P[:, 0]-W.x0*0)*16)+np.floor(P[:, 1]*16)) % 2) == 0)*.8), res=.7); W.add([ring((x, y, z+.03), R, .022, axis='z', n=24)], '#b87c3c', res=.45)
def cayrom(x, z, s=1.0):   # cây rơm: nấm rơm vàng quanh cọc tre
    f = lambda P, n: mix('#d8a040', '#ffe894', ss(nz3(P*np.array([1, .25, 1]), 22, 3)*.8+n[:, 1]*.3+n[:, 2]*.3, -.5, .9))
    W.add(lathe(curve([(.62*s, 0), (.78*s, .5*s), (.95*s, 1.05*s), (.80*s, 1.45*s), (.42*s, 1.85*s), (.07*s, 2.1*s)], 3), (x, 0, z), n=26), f, 'stone', 'thatch', res=.8); W.add([cap((x, 2.0*s, z), (x, 2.5*s, z), .035*s)], TREC, res=.4); W.block(x, z, .85*s); W.clear(x-.9*s, x+.9*s, z-.9*s, z+.9*s)
def chong(x, z, w, d, h, id, leg='#c49a50'):   # chõng tre
    V_ = [cap((x-w/2, h-.03, z+q*d/2), (x+w/2, h-.03, z+q*d/2), .032) for q in (-1, 1)]+[cap((x+q*w/2, h-.03, z-d/2), (x+q*w/2, h-.03, z+d/2), .032) for q in (-1, 1)]+[cap((x+a*(w/2-.1), 0, z+b*(d/2-.06)), (x+a*(w/2-.1), h-.03, z+b*(d/2-.06)), .036) for a in (-1, 1) for b in (-1, 1)]+[cap((x-w/2+.1, h*.4, z+q*(d/2-.06)), (x+w/2-.1, h*.4, z+q*(d/2-.06)), .02) for q in (-1, 1)]
    W.add(V_, TREC, 'trim', res=.42); n = 11; [W.box((x, h-.012, z-d/2+d*(k+.5)/n), (w-.02, .024, d/n*.86), ('#f0d48c', '#e4c070')[k % 2], 'trim') for k in range(n)]; W.block(x, z, w/2+.03, d/2+.03); W.mark(id, x, h, z); W.clear(x-w/2-.1, x+w/2+.1, z-d/2, z+d/2+.1)
# ── a · sân gạch nhà bà Tư Vại: nhà ngói ba gian mở hiên, hàng chum vại, cây rơm
W.zone('a')
W.paving(-5.2, 6.4, -3.6, -.1, 'floortile', '#ffd0b0')
W.room(.55, -1.0, w=4.7, d=2.1, h=2.1, wall=('plaster', '#fff0c8'), floor=('floortile', '#f2e4d0'), roof=('curvedtile', '#ec8a70'), rtype='gable', rh=3.35, curve_=.35, back_window=[(1.35, 1.38, .9, .8)], side=.7, posts='#4a90a4', beam='#c8925c', ridge='#c0645a', oh=.34); ZB = -3.1+.04
for x in (-.62, 1.72): W.box((x, 1.05, -1.02), (.13, 2.1, .13), '#4a90a4', 'trim'); W.box((x, .08, -1.02), (.22, .16, .22), '#e8dcc8', 'trim'); W.block(x, -1.02, .1)
W.door(-.05, ZB, .95, 1.75, '#4f9cb4'); W.curtain(1.9, 1.38, ZB, .9, .8, '#f28a78'); W.shelf(-1.35, -2.85, .85, 1.12, .32, 3, fill='jars', col='#d8a468'); W.picture(-1.35, 1.62, ZB, .5, .4, 'flower'); nongT(.86, 1.55, ZB, .25); cone_hat(W, 2.62, 1.52, ZB, .20)
garlic(W, -.42, 1.98, -1.0, 5) ; herbs(W, .1, 2.02, -1.0, '#6fae62', 1.2); [W.add([cap((x, 2.02, -1.0), (x, 1.86, -1.0), .012), ell((x, 1.76, -1.0), .03, .11, .03)], '#ffd23c', res=.35) for x in (.42, .52, .62)]; herbs(W, .95, 2.02, -1.0, '#e8604c', 1.1)
lampL(W, 1.2, 1.78, -1.7, CO, .3); W.bench(2.35, -2.6, 1.0, '#4a90b0', back=False); vai(-1.5, -2.35, .16, .28, 1); vai(-1.12, -2.3, .14, .24, 3); W.teaset(2.35, .43, -2.6, '#7ab8c8', 1.1) if hasattr(W, 'teaset') else None
chong(.55, -.62, 2.0, .74, .32, 'chong')
W.sign('Nhà bà Tư Vại', (.55, 2.34, -.60), 1.7, .32, bg='#458a88', edge='#2f6664')
W.mark('gia', -2.62, .02, -.70)
# hàng chum vại bên phải: cao thấp, nhiều màu men
for x, z, R, h, c in ((3.62, -.95, .30, .56, 0), (4.30, -.90, .26, .46, 2), (4.92, -1.0, .31, .60, 0), (3.40, -1.72, .34, .72, 1), (4.12, -1.70, .36, .84, 0), (4.90, -1.80, .34, .74, 3), (5.62, -1.45, .33, .66, 1), (3.72, -2.48, .40, 1.0, 0), (4.62, -2.55, .40, 1.05, 2), (5.50, -2.35, .40, .98, 0)): vai(x, z, R, h, c)
W.add([ell((4.92, .72, -1.0), .11, .07, .11)], '#8e6656', res=.45); W.add([cap((5.0, .75, -.97), (5.26, .90, -.92), .014)], '#c8925c', res=.4)   # gáo dừa
W.fence(3.3, -3.35, 6.5, -3.35, 'bamboo'); W.tree(5.0, -4.5, 1.05, 'banana'); W.tree(3.75, -4.6, .95, 'banana'); palm(W, 6.7, -3.9, 1.1); vegbasket(W, 2.72, -.38, 'chili', .17, .17) 
# bên trái: cây rơm, gà, bụi tre, giếng nước nhỏ
cayrom(-4.35, -2.35, .95); hen(W, -3.55, -1.15, 20, '#fff6ea', 1.15); hen(W, -4.6, -.85, 160, '#e8a868', 1.1); W.add(lathe([(.17, 0), (.20, .04), (.17, .07), (0, .04)], (-4.05, 0, -.62), n=16), CO, res=.6)
W.fence(-7.0, -2.3, -5.45, -2.3, 'bamboo'); bam(W, -6.2, -3.2, 1.05); palm(W, -3.1, -4.6, 1.15); W.house(-6.3, -5.4, w=3.0, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#d8eef0'), roof=('curvedtile', '#ec8a70'), curve_=.35); W.window(-5.7, 1.2, -5.4, .7, .75, shutters=BL)
pt(W, -1.98, -.62, .19, .28, '#3f86a4', fl='#ffd85a'); pt(W, 3.02, -1.2, .18, .28, '#3f86a4', fl='#f29eb6'); pt(W, -5.4, -.6, .2, .32, '#e08a5c', fl='#ffd85a')
# ── b · ruộng cải bẹ hoa vàng bác Chín, mương nước, cầu tre, giàn phơi
W.zone('b'); W.clear(-5.6, 7.0, -12.5, -2.55)
W.mesh([(-5.8, .006, -2.5), (7.2, .006, -2.5), (7.2, .006, -4.35), (-5.8, .006, -4.35)], [(0, 1, 2, 3)], '#f0cc98', 'stone', 'dirt', flip_to=(0, 1, 0)); W.mesh([(-5.8, .006, -6.4), (7.2, .006, -6.4), (7.2, .006, -13), (-5.8, .006, -13)], [(0, 1, 2, 3)], '#f0cc98', 'stone', 'dirt', flip_to=(0, 1, 0))
W.water(-7.5, 8.5, -6.0, -4.75, -.14, .5)
def ruong(L_, far=False):   # cây cải bẹ: tàu lá xòe, cuống trắng, ngồng hoa vàng
    V, F, G = [], [], []
    for x, z, s, hoa in L_:
        m = 4 if far else 6
        for k in range(m):
            a = 2*math.pi*k/m+x*3; dx, dz = math.cos(a), math.sin(a); b = len(V); LL = .24*s; w = .085*s
            for t, ww, h in ((.10, .35, .0), (.55, .9, .26), (.95, 1., .40), (1.25, .4, .37)): V += [(x+dx*LL*t-dz*w*ww, h*s+.02, z+dz*LL*t+dx*w*ww), (x+dx*LL*t+dz*w*ww, h*s+.02, z+dz*LL*t-dx*w*ww)]
            F += [(b+2*i, b+2*i+1, b+2*i+3, b+2*i+2) for i in range(3)]
        if hoa: G.append((x, z, s))
    W.mesh(V, F, lambda P, n: mix(mix('#f0f8c4', '#3c9c44', ss(P[:, 1], .04, .20)), '#a4e060', ss(P[:, 1]+nz3(P, 5)*.05, .26, .46)), 'foliage', bake=False, smooth_=True, flip_to=(0, 1, .4))
    for x, z, s in G:
        if not far: W.add([cyl((x, .2*s, z), (x, .62*s, z), .012, n=5)], '#74b848', 'foliage', res=.2, bake=False)
        dots(W, [(x+q*.05*s, (.60+.05*(k % 3))*s, z+.04*e) for k, (q, e) in enumerate(((0, 0), (-1, 1), (1, .5), (.5, -1), (-.6, -.8), (0, 1.4)))][:3 if far else 5], .036*s*(1.5 if far else 1), '#ffd42c')
A_, B_ = [], []
for j, z in enumerate((-2.95, -3.45, -3.95)):
    for i in range(24): x = -5.5+.53*i+.26*(j % 2); A_.append((x, z+r.uniform(-.04, .04), r.uniform(.92, 1.12), (i+j) % 3 == 0))
for j, z in enumerate((-6.9, -7.7, -8.7, -9.9)):
    for i in range(17): x = -5.5+.78*i+.39*(j % 2); B_.append((x, z+r.uniform(-.05, .05), r.uniform(1.15, 1.4), (i+j) % 2 == 0))
ruong(A_); ruong(B_, True)
# cầu tre qua mương
W.add([cap((3.9, .10, -4.45), (3.9, .42, -5.4), .055), cap((3.9, .42, -5.4), (3.9, .10, -6.35), .055), cap((4.12, .10, -4.45), (4.12, .42, -5.4), .055), cap((4.12, .42, -5.4), (4.12, .10, -6.35), .055)]+[cap((4.38, y0, z), (4.38, y0+.75, z), .03) for y0, z in ((.05, -4.5), (.38, -5.4), (.05, -6.3))]+[cap((4.38, .72, -4.5), (4.38, 1.08, -5.4), .028), cap((4.38, 1.08, -5.4), (4.38, .72, -6.3), .028)], TREC, 'trim', res=.4)
[W.add([ell((x, -.02, z), .13, .08, .08), ball((x+.12, .10, z), .05)], '#fffdf4', res=.42) or W.add([ell((x+.18, .10, z), .03, .014, .02)], '#f0a03c', res=.3) for x, z in ((-1.9, -5.3), (-1.45, -5.55), (.9, -5.35))]
# chòi lá có chõng bày ba hũ thử (bên trái), giàn phơi (bên phải)
W.paving(-3.3, 4.3, -2.35, -.1, 'dirt', '#ffe4b8')
def choi(x0, x1, zf, zk, h):
    for x in (x0, x1):
        for z in (zf, zk): W.cyl((x, 0, z), .05, h+(.42 if z == zk else 0), TREC, prof='trim', res=.45); W.block(x, z, .08)
    ya, yb = h+.55, h+.05; V_ = [(x0-.3, ya, zk-.25), (x1+.3, ya, zk-.25), (x1+.3, yb, zf+.35), (x0-.3, yb, zf+.35)]; V_ += [(a, b-.11, c) for a, b, c in V_]
    W.mesh(V_, [(0, 3, 2, 1), (4, 5, 6, 7), (3, 7, 6, 2), (0, 4, 7, 3), (1, 2, 6, 5), (0, 1, 5, 4)], '#ffe6a0', 'roofo', 'thatch', uvs=[(v[0]/1.4, 0 if i % 4 < 2 else 1.4) for i, v in enumerate(V_)]); W.add([cap((x0-.2, h, zf), (x1+.2, h, zf), .04)], TREC, 'trim', res=.4)
choi(-2.75, .64, -.72, -2.15, 1.95); chong(-1.05, -1.18, 2.1, .66, .54, 'banthu')
W.shelf(-1.75, -2.05, .8, 1.05, .26, 3, fill='pots', col='#e2bc7c'); vai(-.35, -2.0, .24, .5, 1); nongT(-.35, 1.35, -2.16, .28)
[W.add([cap((x, 1.93, -.74), (x, 1.72, -.74), .010)]+[ell((x+q*.05, 1.56, -.74), .035, .17, .03, (0, 0, q*9)) for q in (-1, 0, 1)], lambda P, n: mix('#f0f6c0', '#5aac50', ss(-P[:, 1], -1.72, -1.52)), res=.4) for x in (-2.45, 0.38)]
[W.sign(t, (-1.05+q*.66, .385, -.80), .60, .15, bg=c, edge=e) for t, q, c, e in (('Đủ muối, nén', -1, '#3c8c6c', '#2a644c'), ('Đủ muối, nổi', 0, '#3c94b8', '#2c6c88'), ('Nhạt, có nén', 1, '#d8944c', '#a86a34'))]
W.sign('Ruộng cải bác Chín', (-1.05, 2.26, -.30), 1.75, .32, bg='#458a88', edge='#2f6664')
# giá đỡ nong và giàn phơi
W.add([cap((1.72+a*.40, 0, -1.05+b*.26), (1.72-a*.28, .40, -1.05-b*.18), .026) for a, b in ((-1, 1), (1, 1), (-1, -1), (1, -1))]+[ring((1.72, .36, -1.05), .36, .024, n=18)], TREC, 'trim', res=.42); W.block(1.72, -1.05, .56); W.mark('nong', 1.72, .40, -1.05); W.clear(1.1, 2.4, -1.6, -.4)
for x in (2.75, 5.35): W.add([cap((x-.28, 0, -2.1), (x+.05, 1.72, -2.1), .036), cap((x+.28, 0, -2.1), (x-.05, 1.72, -2.1), .036)], TREC, 'trim', res=.42); W.block(x, -2.1, .3, .06)
for y in (1.55, .98): W.add([cap((2.55, y, -2.1), (5.55, y, -2.1), .026)], TREC, 'trim', res=.4)
V, F = [], []
for y, off in ((1.55, 0), (.98, .13)):
    for i in range(10):
        x = 2.92+.255*i+off; L_ = r.uniform(.40, .48)
        for e, q in enumerate((-1, 0, 1)):
            b = len(V); z = -2.055 if q else -2.03
            for t, w in ((0, .035), (.42, .045), (.68, .085), (.92, .07), (1.04, .015)): V += [(x+q*.05*t*1.3-w, y+.03-L_*t, z+.02*t), (x+q*.05*t*1.3+w, y+.03-L_*t, z+.02*t)]
            F += [(b+2*k, b+2*k+1, b+2*k+3, b+2*k+2) for k in range(4)]
YS = lambda P: np.where(P[:, 1] > 1.06, 1.58, 1.01)-P[:, 1]
W.mesh(V, F, lambda P, n: mix('#f2f8c8', mix('#4ca44c', '#a0d860', ss(nz3(P, 9), -.4, .5)), ss(YS(P), .13, .26)), 'foliage', bake=False, smooth_=True, flip_to=(0, 0, 1)); W.mesh([(a, b, c-.05) for a, b, c in V], F, '#5cae50', 'foliage', bake=False, flip_to=(0, 0, -1))
def quang(x, z, y=0):   # đôi quang gánh đầy cải
    wbasket(W, x, z, .27, .24, '#d8a058'); W.add([cap((x+a*.24, .24, z+b*.05), (x, .92, z), .010) for a, b in ((-1, 0), (1, 0), (0, 4))], '#b88a50', res=.35)
    W.add([ell((x+.12*math.cos(k*1.26), .34, z+.11*math.sin(k*1.26)), .09, .11, .08, (15*math.sin(k), 0, 15*math.cos(k))) for k in range(5)], lambda P, n: mix('#eef6c0', '#4cae4c', ss(P[:, 1]+nz3(P, 9)*.04, .26, .38)), 'foliage', res=.42)
quang(3.55, -.92); quang(4.95, -.92); W.add([tube([(3.45, .93, -.92), (3.9, .99, -.92), (4.25, 1.0, -.92), (4.6, .99, -.92), (5.05, .93, -.92)], .024)], TREC, 'trim', res=.5); W.block(4.25, -.92, 1.0, .25)
W.fence(-6.9, -2.0, -4.9, -2.0, 'bamboo'); W.house(-4.6, -11.5, w=3.2, d=2.6, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#ffe8cc'), roof=('curvedtile', '#ec8a70'), curve_=.35); W.door(-4.9, -11.5, .8, 1.6, BL); W.window(-3.8, 1.2, -11.5, .7, .75, shutters=TE); cayrom(-1.6, -11.6, .95)
palm(W, -6.6, -6.9, 1.1); palm(W, 6.9, -6.8, 1.15); W.tree(7.2, -3.3, 1.0, 'banana'); W.tree(-6.4, -3.5, .95, 'banana'); W.house(5.4, -13.2, w=3.0, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#d8eef0'), roof=('thatch', '#ffe6a0'), ridge='#d8a860'); W.window(5.0, 1.2, -13.2, .7, .75, shutters=CO)
# ── c · cổng vại: hai cột vại chồng, mái ngói cong; bệ tròn cho vại khổng lồ
W.zone('c')
W.add([cyl((0, 0, -1.55), (0, .05, -1.55), 3.15, 3.1, n=44)], '#ffe0c8', 'stone', 'floortile', res=.8); W.clear(-3.4, 3.3, -4.4, -.05)
W.add([cyl((0, .05, -1.45), (0, .18, -1.45), 1.38, 1.34, n=36)], '#fffaf0', 'stone', res=.8); W.add([cyl((0, .10, -1.45), (0, .15, -1.45), 1.41, n=36)], '#4a94b0', 'trim', res=.8); W.block(0, -1.45, 1.3); W.mark('vaida', 0, .18, -1.5)
for s in (-1, 1):
    X = s*2.42; W.box((X, .12, -2.75), (1.0, .24, 1.0), '#e8dcc8', 'stone'); W.block(X, -2.75, .5)
    for k, (R, h, c) in enumerate(((.44, .74, 0), (.40, .66, 1 if s < 0 else 2), (.35, .58, 0))): vai(X, -2.75, R, h, c, y=.24+sum((.74, .66)[:k]), lid=False)
W.box((0, 2.32, -2.75), (5.9, .16, .30), '#4a90a4', 'trim'); W._roof(-2.95, 2.95, -2.38, -3.12, 2.42, 2.86, 'x', .22, 'curvedtile', '#ec8a70', thick=.08, curve_=.35, ridge='#c0645a')
W.sign('Cổng Vại Dưa', (0, 2.10, -2.50), 1.7, .30, bg='#458a88', edge='#2f6664')
for x in (-1.55, 1.55): W.lantern(x, 2.02, -2.62, .13, '#f0705c')
for x, z, R, h, c in ((-3.45, -1.35, .33, .62, 1), (-4.15, -1.05, .28, .48, 0), (-4.25, -1.85, .40, .86, 3), (-5.05, -1.45, .34, .66, 2), (3.45, -1.35, .33, .62, 0), (4.15, -1.0, .28, .48, 1), (4.3, -1.85, .40, .86, 2), (5.1, -1.4, .34, .66, 0)): vai(x, z, R, h, c)
cayrom(-5.9, -3.7, .95); cayrom(5.9, -3.6, .9); nongT(-3.62, .52, -2.30, .46) if False else None
W.fence(-7.2, -2.5, -3.2, -2.75, 'bamboo'); W.fence(3.2, -2.75, 7.2, -2.5, 'bamboo'); bam(W, -4.3, -4.2, 1.05); bam(W, 4.1, -4.4, 1.0); palm(W, 7.3, -4.4, 1.1); palm(W, -2.6, -5.4, 1.15); W.tree(1.9, -5.6, 1.1); W.tree(-.6, -6.2, 1.1)
pt(W, -3.0, -.42, .2, .3, '#3f86a4', fl='#ffd85a'); pt(W, 3.0, -.42, .2, .3, '#3f86a4', fl='#f29eb6'); shr(W, -6.2, -1.1, .4, fl='#ffd85a'); shr(W, 6.3, -1.1, .4, fl='#f29eb6'); hen(W, 5.5, -.75, 200, '#fff6ea', 1.1)
W.zone('all', 0); W.orchard(n=6); forest_dry(W, .7, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
