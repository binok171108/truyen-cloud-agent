import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch34', zones=dict(a=-12.5, b=0, c=12.5), theme='spring', seed=34, path='paving', theme_over=dict(leaf=['#478a6a', '#74ae6c', '#a4cc6c', '#d4e68c'])); W_init(W)
CR, BL, TE, CO, YE, PU = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#8a72c0'
def tim(L_, c0='#7a5cc4', c1='#e4ccfa', leaf=True):   # chùm hoa tử đằng rủ: hình nón nhiều tầng, mỗi tầng xòe cánh; L_ = [(x, y trên, z, dài)]
    V_, F_, C_ = [], [], []; q = W.rs
    for x, y, z, L in L_:
        n, m = 7, 7; b = len(V_); a0 = q.uniform(0, 6)
        for j in range(m):
            t = j/(m-1); r = L*.30*(math.sin(math.pi*min(1, t*.72+.24))**.9)*(1-.35*t)
            for i in range(n):
                a = a0+(i+.5*(j % 2))/n*6.2832; rr = r*(1.25 if (i+j) % 2 else .78); V_.append((x+math.cos(a)*rr, y-L*t, z+math.sin(a)*rr)); C_.append(np.clip(hexrgb(c0)*(1-t*.55)*0+mix(c1, c0, np.array([min(1, t*.8+(0 if (i+j) % 2 else .28))])).ravel()[:3], 0, 1))
        V_.append((x, y-L*1.10, z)); C_.append(hexrgb(c0)); V_.append((x, y+.02, z)); C_.append(hexrgb(c1))
        for j in range(m-1):
            for i in range(n): F_.append((b+j*n+i, b+j*n+(i+1) % n, b+(j+1)*n+(i+1) % n, b+(j+1)*n+i))
        for i in range(n): F_ += [(b+(m-1)*n+i, b+(m-1)*n+(i+1) % n, b+m*n), (b+(i+1) % n, b+i, b+m*n+1)]
    C_ = np.array(C_); P0 = np.array([(W.x0+v[0], v[1], v[2]) for v in V_])
    def col(P, nn):
        if len(P) == len(C_): return C_
        return C_[np.argmin(((P[:, None]-P0[None])**2).sum(2), 1)]
    W.mesh(V_, F_, col, 'foliage', bake=False, smooth_=True)
def namW(x, z, s=1.0, c='#f0705c', y=None, stem='#fff6e6'):   # cây nấm tròn trang trí
    y = W._floor(x, z) if y is None else y
    W.add([cyl((x, y, z), (x, y+.62*s, z), .13*s, .10*s, n=12)], stem, res=.5); W.add([ell((x, y+.66*s, z), .36*s, .26*s, .36*s)], lambda P, n: np.where((n[:, 1] < -.15)[:, None], hexrgb('#ffe9cc'), mix(c, '#ffd9b4', ss(n[:, 1]*.7+n[:, 2]*.3, .3, 1.1)*.5)), res=.55)
    dots(W, [(x+math.cos(a)*r*s, y+(.66+h)*s, z+math.sin(a)*r*s) for a, r, h in ((1.5, .27, .175), (.5, .24, .20), (2.6, .25, .19), (1.1, .12, .25), (3.9, .12, .25), (2.0, .33, .10), (.0, .33, .10), (3.3, .32, .11))], .045*s, '#fffdf4')
    s > .5 and y < .2 and W.block(x, z, .2*s)
def cau(x, y, z, r=.13):   # quả địa cầu
    W.add([ell((x, y+r*1.55, z), r, r, r)], lambda P, n: np.where((nz3(P, 9, 5) > .08)[:, None], hexrgb('#8cc26c'), hexrgb('#4a9cc8')), res=.6); W.add([hoop((x, y+r*1.55, z), r*1.14, .010, 'z', 16, 4)], '#f0c45c'); W.add([cyl((x, y, z), (x, y+.02, z), r*.62, n=14), cyl((x, y+.02, z), (x, y+r*.5, z), .015, n=8)], '#c8925c', res=.4)
def but(x, y, z, c=CO): W.add([cyl((x, y, z), (x, y+.11, z), .045, n=12)], c, res=.45); W.add([cap((x+dx, y+.08, z), (x+dx*1.9, y+.21, z+dz), .009) for dx, dz in ((-.02, 0), (.02, .01), (.0, -.01))], '#f2b84c', res=.3)
# ── a · hiên học ngoài trời: tường nhà Doozie phía sau, giàn tử đằng phía trước
W.zone('a')
W.house(.5, -2.95, w=5.6, d=2.6, wh=2.25, rh=3.55, axis='x', wall=('clapboard', '#ffeec4'), roof=('tiles', '#6f9cc4'), ridge='#4f7ca4', chimney=(1.7, -.2)); ZB = -2.95+.04
W.paving(-3.6, 4.0, -2.95, -.04, 'floortile', '#f6ece0'); W.deck(-3.6, 4.0, -2.95, -.04, .012)
W.door(-1.55, -2.95, .85, 1.72, BL, arch=True); W.window(2.55, 1.35, -2.95, .85, .95, shutters=TE, flowers=True)
W.box((.42, 1.30, ZB), (1.36, .92, .05), '#c89060', 'trim'); W.box((.42, 1.30, ZB+.03), (1.24, .80, .02), '#3f7888', 'trim'); W.box((.42, .82, ZB+.07), (1.2, .04, .10), '#c89060', 'trim'); [W.box((.10+.16*k, .85, ZB+.08), (.09, .025, .025), c) for k, c in enumerate(('#ffffff', '#ffd85a', '#f8a8c0'))]
def phan(pts, c='#fdf8ea', r=.011): W.add([cap((p[0], p[1], ZB+.045), (q_[0], q_[1], ZB+.045), r) for p, q_ in zip(pts[:-1], pts[1:])], c, 'prop', res=.2, bake=False)
phan([(.42+.17*math.cos(a), 1.33+.17*math.sin(a)) for a in np.linspace(0, 6.283, 15)], '#ffd85a'); [phan([(.42+.21*math.cos(a), 1.33+.21*math.sin(a)), (.42+.28*math.cos(a), 1.33+.28*math.sin(a))], '#ffd85a') for a in np.linspace(0, 5.5, 8)]
phan([(-.08, 1.10), (-.08, 1.38)]); phan([(-.08, 1.20), (-.17, 1.30)], '#a8e08c'); phan([(-.08, 1.16), (.01, 1.27)], '#a8e08c'); phan([(-.08+.055*math.cos(a), 1.43+.055*math.sin(a)) for a in np.linspace(0, 6.283, 9)], '#f8a8c0'); phan([(.88+.10*t, 1.14+.16*abs(math.sin(t*4))) for t in np.linspace(-1, 1, 14)], '#8cd8f0'); phan([(.86, 1.42), (.94, 1.55), (1.0, 1.42)])
W.shelf(-.66, -2.76, .78, 1.22, .3, 3, fill='books', col='#e2b480'); cau(-.80, 1.24, -2.76, .12); W.books(-.48, 1.24, -2.76, 3, .9)
W.shelf(1.62, -2.76, .72, .80, .3, 2, fill='boxes', col='#5fa4b8'); vz(W, 1.45, .82, -2.76, '#fff4dc', '#f28aa4', 1.1); W.books(1.72, .82, -2.76, 4, .9); W.clock(1.62, 1.72, ZB, .15, CO); W.picture(-2.35, 1.38, ZB, .42, .36, 'flower') if False else None
# giàn gỗ trắng
X0, X1, ZF, ZR, HP = -1.55, 3.55, -.34, -2.6, 2.28
for x in (X0, 1.0, X1):
    if x != 1.0: W.box((x, HP/2, ZF), (.12, HP, .12), CR, 'trim'); W.box((x, .12, ZF), (.22, .24, .22), '#5a9cb4', 'trim'); W.block(x, ZF, .11); [W.add([cap((x, 1.80, ZF), (x+s_*.40, HP-.02, ZF), .035)], CR, 'trim', res=.3) for s_ in ((1,) if x < 1 else (-1,))]
W.box(((X0+X1)/2, HP, ZF), (X1-X0+.7, .13, .10), CR, 'trim'); W.box(((X0+X1)/2, HP, ZR), (X1-X0+.7, .12, .10), CR, 'trim')
for k in range(10): W.box((X0-.12+(X1-X0+.24)*k/9, HP+.10, (ZF+ZR)/2), (.07, .10, ZF-ZR+.75), '#fff6ea', 'roofo')
q = W.rs
W.add([ell((X0-.25+(X1-X0+.5)*k/15, HP+.20+q.uniform(-.03, .06), ZF-.02+q.uniform(-.08, .10)), q.uniform(.22, .30), q.uniform(.12, .17), .2) for k in range(16)]+[ell((X0+(X1-X0)*k/7, HP+.22+q.uniform(-.02, .06), -1.45+q.uniform(-.3, .3)), .34, .13, .30) for k in range(8)], lambda P, m: mix('#4c9a5c', '#b4dc74', ss(m[:, 1]+nz3(P, 7)*.8, -.5, .9)), 'foliage', res=.26, bake=False)
CH = [(x, HP+.12-.03*(k % 2), ZF+.12+.05*((k*5) % 3), .40+.05*((k*7) % 5)) for k, x in enumerate(list(np.linspace(X0-.35, -.10, 8))+list(np.linspace(2.10, X1+.35, 8)))]
tim(CH, '#7044cc', '#e6c8ff'); tim([(X0+.2+(X1-X0-.4)*k/9, HP+.05, -1.0-.45*((k*3) % 3), .24+.08*(k % 3)) for k in range(10)], '#8050d4', '#e8ccff')
W.add(tube([(X0+.03, 0, ZF+.09), (X0-.08, .7, ZF+.09), (X0+.09, 1.4, ZF+.09), (X0-.05, 2.2, ZF+.06)], .032), '#a87c5c', 'wood', res=.35); W.add(tube([(X1-.03, 0, ZF+.09), (X1+.08, .8, ZF+.09), (X1-.08, 1.5, ZF+.09), (X1+.05, 2.2, ZF+.06)], .032), '#a87c5c', 'wood', res=.35); tim([(X1+.12, 1.75, ZF+.12, .28), (X0-.13, 1.85, ZF+.12, .26)])
W.sign('Góc học của Doozie', (1.0, 2.10, ZF+.16), 1.86, .33, bg='#8a72c0', edge='#5e4a94')
W.table(1.0, -1.22, 2.25, .74, .52, col='#f0cfa0', leg='#5a9cb0', id='ban'); rug2(W, 1.0, -.62, 2.9, .5, '#a894dc', '#fff4e0', '#4a94a8')
but(1.95, .532, -1.42); W.books(1.72, .532, -1.45, 4, .8, lying=True) if False else None; openbook(W, 1.86, .535, -1.10, .8, -12, '#e87a64'); cau(.02, .532, -1.45, .105); stool(W, 3.0, -2.25, CO, .36); stool(W, -.78, -2.05, '#5a86ba', .36)
W.mark('gia', -2.75, .012, -.68); W.mark('thung', 2.62, .012, -.72); W.mark('phoi', 4.75, .44, -1.32); W.bench(4.75, -1.4, 1.15, '#4a90b0', back=False)
lampL(W, .1, 1.95, -1.7, CO, .3); lampL(W, 1.95, 1.95, -1.7, CO, .3); hangpot(W, -2.3, 1.75, -2.75, '#f29eb6') if False else None
pt(W, -2.45, -2.55, .2, .32, '#3f86a4', fl='#ffd85a'); pt(W, -3.25, -1.5, .22, .34, '#e08a5c', fl='#f29eb6'); pt(W, 3.55, -1.85, .2, .32, '#3f86a4', fl='#f0a0b4')
W.tree(-4.5, -3.3, 1.05); W.tree(-6.6, -3.0, 1.0); W.fence(-6.9, -1.9, -3.9, -1.9); shr(W, -4.6, -1.35, .42, fl='#c8a8f0'); shr(W, -5.7, -1.25, .36, fl='#ffd85a'); W.tree(5.3, -3.9, 1.1); W.fence(3.9, -2.4, 7.0, -2.4); shr(W, 6.2, -1.7, .45, fl='#f29eb6'); W.house(7.6, -5.6, w=2.8, d=2.6, wh=2.0, rh=3.4, wall=('plaster', '#dcecf4'), roof=('tiles', '#ec8a74')); W.window(7.2, 1.3, -5.6, .7, .8, shutters=TE)
[W.box((x, 1.18, -2.05), (.05, 1.3, .05), CR, 'trim') for x in ()]
# dây phơi khăn cạnh ghế
for x in (4.15, 5.95): W.cyl((x, 0, -2.05), .03, 1.5, CR, prof='trim', res=.4); W.block(x, -2.05, .07)
W.add([tube([(4.15, 1.45, -2.05), (5.05, 1.36, -2.05), (5.95, 1.45, -2.05)], .010)], '#c8b090', res=.3)
for x, c in ((4.55, '#8cc8dc'), (5.0, '#f8c0d0'), (5.45, '#ffe08a')): W.box((x, 1.18, -2.05), (.32, .38, .02), c, 'prop'); [W.box((x+s*.12, 1.38, -2.05), (.025, .07, .04), '#c8925c') for s in (-1, 1)]
# ── b · nhà kính mái vòm trồng nấm
W.zone('b')
def nhavom(x, z, w, d, H, K=.52, fr='#fffaf0', n=14):
    x0, x1, zb = x-w/2, x+w/2, z-d; G = lambda P, m: mix('#b8e4ee', '#f4fcf6', ss(P[:, 1]+P[:, 0]*.2, .4, 3.0)); pr = [(x-w/2*np.sign(math.cos(t))*abs(math.cos(t))**.78, K+(H-K)*abs(math.sin(t))**.9) for t in np.linspace(0, math.pi, n+1)]
    W.mesh([(x0-.1, .05, z+.08), (x1+.1, .05, z+.08), (x1+.1, .05, zb), (x0-.1, .05, zb)], [(0, 1, 2, 3)], '#fbf0de', 'stone', 'floortile', flip_to=(0, 1, 0)); W.box((x, .02, z+.1), (w+.24, .09, .08), '#e6dcc8', 'stone'); W.deck(x0-.1, x1+.1, zb, z+.08, .05); W.clear(x0-.2, x1+.2, zb-.2, z+.2)
    c = len(pr); W.mesh([(a, b, zb) for a, b in pr], [tuple(range(c))], G, 'trim', flip_to=(0, 0, 1)); W.mesh([(a, b, zb-.05) for a, b in pr], [tuple(range(c))], G, 'trim', flip_to=(0, 0, -1)); W.box((x, K/2, zb), (w, K, .14), '#5a9cb4', 'trim'); W.box((x, K+.02, zb+.03), (w+.06, .06, .2), fr, 'trim'); W.block(x, zb, w/2, .1)
    for i in range(c-1):
        (a, b), (a2, b2) = pr[i], pr[i+1]; nx, ny = b2-b, -(a2-a); g_ = .16 if 3 < i < c-5 else 0   # lớp kính
        for q in (1, -1): W.mesh([(a, b+.004*q, z), (a2, b2+.004*q, z), (a2, b2+.004*q, zb), (a, b+.004*q, zb)], [(0, 1, 2, 3)], G, 'roofo', flip_to=(-nx*q, -ny*q, 0), bake=False)
    for k in range(5): zz = z-(d)*k/4; r = .055 if k == 0 else .034; W.add([cap((*pr[i], zz), (*pr[i+1], zz), r) for i in range(c-1)], fr, 'trim', res=.22 if k else .3)
    for i in (3, 5, 7, 9, 11): W.add([cap((*pr[i], z), (*pr[i], zb), .026)], fr, 'trim', res=.2)
    for i in (3, 5, 7, 9, 11): W.add([cap((x, K, zb+.03), (*pr[i], zb+.03), .022)], fr, 'trim', res=.2)
    W.add([cap(((x0*.5+x*.5)+(w*.25)*0+math.cos(t)*0, K, zb+.03), (x, K, zb+.03), .01) for t in (0,)], fr, 'trim', res=.2); hp = [(x-w*.27*math.cos(t), K+(H-K)*.52*math.sin(t)) for t in np.linspace(0, math.pi, 11)]; W.add([cap((*hp[i], zb+.03), (*hp[i+1], zb+.03), .024) for i in range(10)], fr, 'trim', res=.2)
    for s, X in ((1, x0), (-1, x1)): W.box((X, K/2, (z+zb)/2), (.14, K, d), '#5a9cb4', 'trim'); W.box((X, K+.02, (z+zb)/2), (.22, .06, d+.1), fr, 'trim'); W.block(X, (z+zb)/2, .1, d/2)
    return zb
ZN = nhavom(0, -.42, 5.0, 2.95, 2.72)+.08
W.sign('Nhà kính cô Mai Kính', (0, 2.62, -.30), 1.95, .32, bg='#458a88', edge='#2f6664'); climb(W, [(-2.52, .5, -.34), (-2.5, 1.0, -.34), (-2.42, 1.5, -.34), (-2.1, 2.05, -.34)], .13, '#c8a0f0'); climb(W, [(2.52, .5, -.34), (2.5, 1.0, -.34), (2.42, 1.5, -.34)], .13, '#f8b0c8')
def bac(x, zc, w, h, d=.4, col='#e2b480'): W.box((x, h, zc), (w, .05, d), col, 'wood'); [W.box((x+s*(w/2-.05), h/2, zc), (.06, h, d*.85), '#5a9cb4', 'trim') for s in (-1, 1)]; W.block(x, zc, w/2, d/2)
bac(-1.62, ZN+.24, 1.35, .62); bac(1.62, ZN+.24, 1.35, .62); W.box((-1.62, 1.22, ZN+.12), (1.2, .04, .24), '#e2b480', 'wood'); W.box((1.62, 1.22, ZN+.12), (1.2, .04, .24), '#e2b480', 'wood')
def khaynam(x, y, z, n=4, c=CO):   # khay gỗ mọc nấm ăn
    W.box((x, y+.05, z), (.56, .10, .26), '#c89060', 'wood'); W.box((x, y+.103, z), (.50, .012, .20), '#7a5a50', 'stone'); [namW(x-.18+.36*k/(n-1), z+.03*(-1)**k, .20+.05*((k*3) % 3), c, y+.10) for k in range(n)]
khaynam(-1.95, .645, ZN+.24, 4, '#e89a6c'); khaynam(-1.30, .645, ZN+.24, 3, '#c89ae0'); khaynam(1.32, .645, ZN+.24, 3, '#f2b84c'); khaynam(1.95, .645, ZN+.24, 4, '#8cb8e8')
for k, (x, c, f) in enumerate(((-2.02, '#4a88a6', '#ffd85a'), (-1.62, '#e08a5c', None), (-1.2, '#8a72c0', '#f8b0c8'))): pt(W, x, ZN+.13, .11, .16, c, fl=f, y=1.24)
W.books(1.22, 1.24, ZN+.13, 5, .9); jars(W, 1.60, 1.24, ZN+.13, ('#f2b84c', '#8cc26c', '#8ab8e0')); pt(W, 2.05, ZN+.13, .11, .16, '#e08a5c', fl='#c8a0f0', y=1.24)
W.box((0, 1.25, ZN+.03), (.92, .72, .04), '#c89060', 'trim'); W.box((0, 1.25, ZN+.055), (.82, .62, .02), '#fff6e2', 'trim')   # tranh vẽ cây nấm trên vách sau
W.add([ell((-.16, 1.32, ZN+.07), .15, .10, .008)], '#f0705c', res=.5); W.box((-.16, 1.17, ZN+.068), (.08, .18, .008), '#ffe2c0'); W.add([ell((.20, 1.22, ZN+.07), .10, .07, .008)], '#5a9cc0', res=.5); W.box((.20, 1.11, ZN+.068), (.05, .13, .008), '#ffe2c0'); W.box((0, 1.03, ZN+.068), (.7, .012, .006), '#8a6a5c')
W.table(.05, -1.22, 2.5, .74, .54, col='#f0cfa0', leg='#5a9cb0', id='banthu'); rug2(W, .05, -.62, 2.8, .34, '#8cc4b4', '#fff4e0', '#4a94a8') if False else None
[W.sign(t, (.05+(k-1)*.62-.22, .425, -.80), .54, .175, bg=c, edge=e) for k, (t, c, e) in enumerate((('Khô', '#d8843c', '#a4602c'), ('Thường', '#458a88', '#2f6664'), ('Ẩm', '#3c80b0', '#2c5c84')))]
lampL(W, -.95, 2.0, -1.9, CO, .34); lampL(W, 1.05, 2.0, -1.9, CO, .34); W.sack(2.08, -1.35, .34); namW(-2.05, -1.15, .55, '#f2a45c'); W.add([ell((-2.05, .1, -1.15), .2, .06, .16)], '#8cc26c', 'foliage', res=.4)
washstand(W, -4.0, -.95); W.sign('Rửa tay', (-4.0, 1.24, -1.08), .74, .24, bg='#3c80b0', edge='#2c5c84'); [W.box((x, .62, -1.16), (.05, 1.24, .05), '#c8925c', 'wood') for x in (-4.31, -3.69)]; W.mark('chau', -4.05, .735, -.92)
W.paving(-4.4, 4.2, -.42, -.04, 'floortile', '#f6ece0') if False else None
# ngoài nhà kính: khúc gỗ mọc nấm, luống hoa, nhà ở
W.add([cap((3.35, .16, -1.0), (4.45, .16, -1.2), .16)], '#a87c5c', 'wood', res=.6); W.block(3.9, -1.1, .62, .22); [namW(x, z, s, c, .26) for x, z, s, c in ((3.55, -1.0, .36, '#f0705c'), (3.95, -1.08, .46, '#f2b84c'), (4.3, -1.15, .32, '#f0705c'))]
bed(W, 3.2, 5.6, -2.4, 'cai'); pt(W, 2.92, -.55, .19, .3, '#e08a5c', fl='#ffd85a'); W.bench(-5.75, -1.45, 1.15, '#4a90b0'); W.fence(-7.0, -2.3, -3.0, -2.3); W.fence(3.0, -2.95, 6.8, -2.95)
W.tree(-3.7, -3.9, 1.1); W.tree(3.9, -4.2, 1.15); W.tree(6.7, -3.6, 1.0); W.tree(-6.8, -3.4, 1.05); shr(W, 5.6, -1.3, .4, fl='#c8a8f0'); W.house(-5.4, -5.2, w=3.0, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#ffe6d0'), roof=('tiles', '#6f9cc4'), ridge='#4f7ca4'); W.window(-5.9, 1.3, -5.2, .7, .8, shutters=TE); W.door(-4.7, -5.2, .8, 1.6, CO, arch=True); straw(W, 4.9, -1.9, .3) if False else None
# ── c · kính hiển vi khổng lồ, bàn kính đặt lát bánh; quanh sân là đĩa nuôi nấm đủ màu
W.zone('c')
W.paving(-3.5, 3.5, -3.2, -.1, 'paving', '#f2ecf6'); W.clear(-3.5, 3.5, -3.6, -.05); ZL = -1.55
W.box((0, .09, -1.42), (3.0, .18, 2.02), '#fffaf0', 'stone'); W.box((0, .165, -1.42), (3.1, .05, 2.12), '#4a94b0', 'trim'); W.box((0, .195, -1.42), (2.86, .02, 1.88), '#e6f2f4', 'trim'); W.block(0, -1.42, 1.5, 1.0); W.mark('ban3', 0, .207, ZL)
MC, MD = '#4a8cb0', '#2f6484'   # thân kính hiển vi
W.box((1.18, .30, -2.62), (1.5, .24, .62), MD, 'trim'); W.box((1.18, .20, -2.62), (1.7, .16, .74), '#3f7c9c', 'trim'); W.block(1.18, -2.62, .8, .36)
W.add([tube(curve([(1.62, .36, -2.62), (1.98, .95, -2.62), (1.92, 1.6, -2.62), (1.40, 2.15, -2.62), (.62, 2.42, -2.62)], 6), .17)], lambda P, n: mix(MC, '#a4d4e8', ss(n[:, 1]*.6+n[:, 2]*.5, .35, 1.0)), 'trim', res=.55)
def ong(a, b, r0, r1, c, n=22): W.add([cyl(a, b, r0, r1, n=n)], c if callable(c) else (lambda P, m: mix(c, '#ffffff', ss(m[:, 2]*.6+m[:, 0]*-.4, .5, 1.0)*.45)), 'trim', res=.7)
ong((.10, 1.78, -2.52), (-.42, 2.92, -2.82), .20, .20, '#f4f0e6'); ong((-.42, 2.92, -2.82), (-.56, 3.22, -2.90), .15, .17, MD); ong((-.43, 2.945, -2.825), (-.40, 2.88, -2.81), .225, .225, '#f0c45c'); ong((.05, 1.89, -2.55), (.02, 1.96, -2.57), .225, .225, '#f0c45c')
W.box((.42, 2.30, -2.62), (.62, .34, .34), MC, 'trim', rot=(0, 0, 8)); W.ball((.20, 1.70, -2.44), .26, '#f0c45c', .5, res=.6)
ong((.24, 1.70, -2.34), (.30, 1.30, -2.22), .115, .085, '#dfe8ee'); ong((.30, 1.30, -2.22), (.31, 1.23, -2.20), .06, .055, MD); ong((-.02, 1.72, -2.42), (-.28, 1.44, -2.36), .10, .075, '#f8d8a0'); ong((-.28, 1.44, -2.36), (-.32, 1.39, -2.35), .055, .05, MD); ong((.44, 1.76, -2.52), (.72, 1.52, -2.52), .10, .075, '#f4b0a0')
for y in (1.02, 1.42): W.add([cyl((1.94, y, -2.46), (1.94, y, -2.26), .17, .16, n=20)], '#f0c45c', 'trim', res=.6); W.add([cyl((1.94, y, -2.27), (1.94, y, -2.24), .10, n=16)], '#fff4dc', 'trim', res=.5)
W.sign('Rừng râu bánh mì', (1.18, .31, -2.28), 1.32, .22, bg='#8a72c0', edge='#5e4a94') if False else W.sign('Kính hiển vi khổng lồ', (0, .10, -.365), 1.9, .185, bg='#458a88', edge='#2f6664')
def dia(x, z, r, base, cs, seed):   # đĩa kính tròn nuôi nấm nhiều màu, dựng trên giá
    y = .16+r; rs = np.random.RandomState(seed); W.add([cyl((x, y, z-.05), (x, y, z+.02), r, n=26)], '#d4eef4', 'trim', res=.8); W.add([hoop((x, y, z+.02), r, .045, 'z', 26, 5)], '#5aa0bc', 'trim'); W.add([cyl((x, y, z+.02), (x, y, z+.032), r*.92, n=26)], base, 'trim', res=.8)
    for k in range(9):
        a, d = k*2.4, r*.74*math.sqrt((k+.4)/9); s = r*rs.uniform(.12, .24); px, py = x+math.cos(a)*d, y+math.sin(a)*d; W.add([cyl((px, py, z+.030), (px, py, z+.046), s, n=12)], '#fffdf6', res=.5); W.add([cyl((px, py, z+.044), (px, py, z+.060), s*.66, n=10)], cs[k % len(cs)], res=.5)
    W.box((x, .10, z), (r*1.3, .20, .30), '#c8925c', 'wood'); [W.box((x+s*r*.62, .26, z), (.10, .30, .26), '#c8925c', 'wood') for s in (-1, 1)]; W.block(x, z, r*.8, .18)
dia(-2.55, -2.65, .62, '#ffe9b8', ('#5cb0a0', '#8ac078', '#e8a04c'), 3); dia(3.15, -2.45, .50, '#fbd8dc', ('#8a72c0', '#5a9cc0', '#5cb0a0'), 5); dia(-3.95, -2.2, .42, '#d8ecc8', ('#e87a64', '#f2b84c'), 8)
namW(-3.35, -.95, .85, '#f0705c'); namW(-3.85, -1.2, .55, '#f2b84c'); namW(3.45, -1.05, .8, '#5a9cc0'); namW(3.95, -1.35, .55, '#f0705c'); namW(-5.0, -1.7, 1.0, '#8a72c0'); namW(5.1, -1.8, 1.05, '#f2a45c')
for s, c in ((-1, ('#a08ae0', '#ffd85a')), (1, ('#f27a6a', '#8cd0e8'))): flagpole(W, s*4.4, -2.75, 2.3, c)
W.fence(-6.9, -2.5, -4.7, -2.5, 'hedge'); W.fence(4.7, -2.5, 6.9, -2.5, 'hedge'); W.bench(5.9, -1.25, 1.15, '#4a90b0'); W.bench(-6.0, -1.25, 1.15, '#4a90b0')
W.tree(-4.2, -4.3, 1.0); W.tree(4.5, -4.4, 1.0); W.tree(-6.4, -3.7, 1.05); W.tree(6.6, -3.5, 1.05); gazebo(W, -5.4, -5.4, 1.1, 1.9, '#8a72c0'); W.house(6.4, -6.0, w=3.0, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#fff0cc'), roof=('tiles', '#ec8a74')); W.window(5.8, 1.3, -6.0, .7, .8, shutters=TE); W.door(7.0, -6.0, .8, 1.6, BL, arch=True)
W.zone('all', 0); W.orchard(n=6); forest_dry(W, .75, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
