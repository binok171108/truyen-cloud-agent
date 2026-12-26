import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
import bmesh
W = World('/home/user/book/ch08', zones=dict(a=-12.5, b=0, c=12.5), theme='autumn', seed=8, path='dirt', theme_over=dict(ground=['#a4b650', '#c4cc64', '#8caa4c'], far=['#a4b058', '#ccbc6c'], leaf=['#94588e', '#d87c64', '#f4b058', '#fbdc8c'])); W_init(W)
CR, BL, TE, CO, YE, PL, OR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#8a5aa8', '#ee8c4a'
def cab(x, z, s=1.0, y=None):   # bắp cải tím: lõi tròn, lá ngoài xòe, gân nhạt
    y = W.h(W.x0+x, z) if y is None else y; X0, r = W.x0+x, W.rs; a0 = r.uniform(0, 6)
    def heart(P, n): t = np.arctan2(P[:, 2]-z, P[:, 0]-x); return mix(mix('#6c3f94', '#b070c4', ss(n[:, 1]+n[:, 2]*.4, -.3, 1.1)), '#ecc8ec', ss(np.cos(t*5+a0+P[:, 1]*9), .90, .985)*.8)
    W.add([ell((x, y+.135*s, z), .125*s, .115*s, .125*s)], heart, 'foliage', res=.36)
    V_, F_, m = [], [], 15
    for j, (q, hh) in enumerate(((.085, .03), (.165, .085), (.235, .115))):
        for i in range(m): t = a0+i/m*6.2832; w = 1+.13*math.cos(t*5)*(j/2); V_.append((x+math.cos(t)*q*w*s, y+(hh+-.018*math.cos(t*10)*(j/2)+(.03 if j == 2 else 0)*math.cos(t*5))*s, z+math.sin(t)*q*w*s))
    for j in range(2):
        for i in range(m): F_.append((j*m+i, (j+1)*m+i, (j+1)*m+(i+1) % m, j*m+(i+1) % m))
    def leaf(P, n): d = np.hypot(P[:, 0]-X0, P[:, 2]-z)/s if abs(P[:, 0].mean()-X0) < 1 else np.hypot(P[:, 0]-x, P[:, 2]-z)/s; t = np.arctan2(P[:, 2]-z, P[:, 0]-(X0 if abs(P[:, 0].mean()-X0) < 1 else x)); return mix(mix('#7a5a9c', '#5f9c8c', ss(d, .10, .21)), '#d8d0ec', ss(np.cos((t-a0)*5), .93, .99)*.7)
    W.mesh(V_, F_, leaf, 'foliage', flip_to=(0, 1, 0), bake=False, smooth_=True)
def bedcab(x0, x1, z, n, s=1.0, d=.5):   # luống đất viền gỗ trồng bắp cải tím
    W.box(((x0+x1)/2, .08, z), (x1-x0, .16, d), '#c49464', 'wood'); W.box(((x0+x1)/2, .168, z), (x1-x0-.08, .02, d-.08), '#8a6660', 'stone'); W.clear(x0, x1, z-d/2, z+d/2); W.block((x0+x1)/2, z, (x1-x0)/2, d/2)
    for k in range(n): cab(x0+(x1-x0)*(k+.5)/n, z+.03*(-1)**k, s, .15)
def bi(x, z, r=.18, y=None, c=('#d8642c', '#ffb050')):   # bí ngô
    y = W._floor(x, z) if y is None else y; W.add([ell((x, y+r*.72, z), r, r*.76, r)], lambda P, n: mix(c[0], c[1], ss(np.abs(np.cos(np.arctan2(P[:, 2]-z, P[:, 0]-x)*4))*.8+n[:, 1]*.35, .15, 1.)), res=.6); W.add([cap((x, y+r*1.38, z), (x+r*.12, y+r*1.75, z), r*.12, r*.08)], '#7a9450', res=.3); y < .2 and r > .14 and W.block(x, z, r)
def tool(x, zw, y=1.3, kind='rake', L=.95):   # dụng cụ làm vườn treo tường
    W.add([cap((x, y-L, zw+.05), (x, y, zw+.05), .014)], '#c89060', res=.3)
    if kind == 'rake': W.box((x, y-L, zw+.05), (.24, .035, .03), BL); [W.box((x+q*.05, y-L-.045, zw+.05), (.014, .07, .014), BL) for q in range(-2, 3)]
    elif kind == 'shovel': W.add([ell((x, y-L-.06, zw+.055), .075, .11, .016)], STEEL, res=.45)
    else: W.box((x+.05, y-L, zw+.07), (.16, .07, .02), STEEL)
def scarecrow(x, z):   # bù nhìn cười, tự thiết kế
    y = W.h(W.x0+x, z); W.add([cap((x, y, z), (x, y+1.15, z), .03), cap((x-.42, y+.86, z), (x+.42, y+.86, z), .026)], '#a8704a', 'wood', res=.35); W.add([ell((x, y+.68, z+.02), .17, .26, .11), cap((x-.36, y+.85, z), (x+.36, y+.85, z), .075)], BL, res=.45); W.add([ell((x, y+1.12, z+.02), .14, .14, .13)], '#f8dcae', res=.55)
    W.add([ell((x, y+1.235, z), .23, .022, .21), ell((x, y+1.29, z), .12, .08, .12)], '#f0c464', res=.45); W.add([ring((x, y+1.255, z), .12, .016, n=14)], CO, res=.3); W.add([ell((x+q*.05, y+1.14, z+.143), .014, .018, .008) for q in (-1, 1)], '#4a3444', res=.3); W.add([tube([(x-.045, y+1.085, z+.143), (x, y+1.065, z+.150), (x+.045, y+1.085, z+.143)], .008)], '#b8504c', res=.3)
    [W.add([ell((x+q*.44, y+.84, z), .07, .045, .05)], '#ffe29a', res=.35) for q in (-1, 1)]; W.box((x, y+.72, z+.13), (.09, .09, .012), YE, rot=(0, 0, 10)); W.block(x, z, .15)
LA = ['#e8743c', '#f4a43c', '#fbd05c', '#c85a6c', '#a8589c', '#8cb458']
def climbO(pts, r=.14, n=9):   # dây leo lá thu: từng chiếc lá nhỏ xoay về phía máy quay
    q = W.rs; V_, F_, C_ = [], [], []; pts = [p for a, b in zip(pts[:-1], pts[1:]) for p in (a, tuple((a[i]+b[i])/2 for i in range(3)))]+[pts[-1]]
    for x, y, z in pts:
        for _ in range(n):
            cx, cy, cz, a, s = x+q.uniform(-1, 1)*r, y+q.uniform(-1, 1)*r*.9, z+q.uniform(.0, .10), q.uniform(0, 6.28), q.uniform(.05, .085); b = len(V_)
            for t, k in ((0, 1.25), (1.35, .72), (2.6, .62), (3.68, .62), (4.93, .72)): V_.append((cx+math.cos(a+t)*k*s, cy+math.sin(a+t)*k*s, cz+(.02 if t else -.015)))
            F_.append(tuple(range(b, b+5))); C_ += [hexrgb(LA[q.randrange(6)])*(.88+.12*(i == 0)) for i in range(5)]
    W.add(tube(pts, .018), '#8a6248', 'wood', res=.2, bake=False); k_ = len(C_); C_ = np.array(C_); W.mesh(V_, F_, lambda P, m: C_[:len(P)] if len(P) == k_ else np.tile(hexrgb(LA[1]), (len(P), 1)), 'foliage', flip_to=(0, 0, 1), bake=False)
# ── a · bếp vườn của bác Mận: nhà bếp lệch phải, luống bắp cải tím bên trái
W.zone('a')
W.room(.95, -.42, w=4.5, d=2.65, h=2.2, wall=('clapboard', '#f2e6fa'), floor=('deck', '#ffeed0'), roof=('shingle', '#6f9cc0'), rtype='gable', rh=3.45, side=.55, posts=CR, beam='#7a5a9c', ridge='#4f7c9c', back_window=[(-.75, 1.5, .95, .8)]); ZB = -3.07+.04
W.sign('Bếp vườn bác Mận', (.95, 2.44, .04), 2.1, .34, bg='#8a62a8', edge='#5e4084')
tilewall(W, .75, 1.0, ZB, 2.3, .36, '#ffffff', '#ffd9a0'); YC = counter(W, .42, -2.76, w=1.65, h=.74, col='#5a9ab0', top='#fff6e4', doors=4, d=.5)
stove(W, 1.86, -2.72, '#d8705c', w=.95, pipe=2.4); hood(W, 1.86, 1.62, ZB, .95, '#f4ead4', '#8a62a8'); W.add(lathe([(.13, 0), (.165, .02), (.165, .15), (0, .15)], (1.74, .85, -2.68), n=16), COP, res=.7); W.box((1.74, 1.012, -2.68), (.30, .02, .30), '#f0c45c')
W.curtain(.2, 1.5, ZB, 1.0, .82, '#f0a04c'); jars(W, .02, YC, -2.90, ('#8a5aa8', '#f2b84c', '#8cc26c', '#e87a5c')); board(W, .48, YC, -2.70, .42, .26, 6); cab(.46, -2.70, .72, YC+.02); bowl(W, .95, YC, -2.72, .12, CO, '#fff4dc'); vz(W, -.28, YC, -2.72, '#fff4dc', '#f0a04c', 1.0)
W.shelf(-.86, -2.86, .72, 1.05, .30, 3, fill='jars', col='#e2b480'); bi(-.86, -2.86, .13, 1.11); tool(-1.08, ZB, 2.02, 'rake', .55); cone_hat(W, -.72, 1.72, ZB, .19); W.clock(2.75, 1.86, ZB, .15, '#8a62a8'); W.wallshelf(2.72, 1.16, ZB, .62, 'jars'); garlic(W, 1.18, 2.12, ZB+.08, 5, L=.42); herbs(W, 1.02, 2.12, ZB+.08, '#8cb858', 1.1, '#c8a0e0')
W.table(.62, -1.22, 2.0, .70, .52, col='#f0cfa0', leg='#5a9cb0', id='ban'); rug2(W, .7, -.68, 2.9, .54, '#b890cc', '#fff4e0', '#4a94a8'); lampL(W, -.15, 1.72, -1.5, '#f0a04c', .42); lampL(W, 1.5, 1.72, -1.5, '#f0a04c', .42); stool(W, -.72, -1.7, '#5a86ba', .36)
bowl(W, 1.36, .52, -1.42, .11, '#5fa4c8', '#ffd84a'); [W.add([ell((1.36+a, .60, -1.42+b), .045, .036, .036, (0, 40*a*20, 0))], '#ffd84a', res=.36) for a, b in ((-.035, .02), (.04, .01), (0, -.03))]; jug(W, -.20, .52, -1.44, 1.0, '#7ab8c8'); W.add([cyl((1.12, .52, -1.42), (1.12, .56, -1.42), .09), cyl((1.12, .56, -1.42), (1.12, .60, -1.42), .085)], '#fffaf0', res=.5)
climbO(line((-1.36, 1.1, -.32), (-1.36, 2.2, -.32), 5)+line((-1.2, 2.42, -.26), (-.4, 2.46, -.26), 3)); hangpot(W, 2.5, 1.78, -.2, '#ffd85a', c='#8a62a8'); W.bunting((-1.2, 2.14, -.34), (3.1, 2.14, -.34), 12, .18, ('#b07cc8', '#f2a44c', '#5a9cc0', '#ffd85a', '#e87a64'))
W.paving(-3.2, -1.42, -1.7, -.02, 'paving', '#f4e2c8'); W.mark('gia', -2.35, .02, -.62); bi(-1.72, -1.35, .17); bi(-1.98, -1.55, .13, c=('#e0a040', '#ffe08a')); wbasket(W, 3.42, -.62, .2, .24, fill=['#8a5aa8', '#a878c0'], fr=.085, n=8); pt(W, 3.55, -1.15, .2, .32, '#4a88a6', fl='#f0a04c')
bedcab(-6.9, -3.5, -.95, 7); bedcab(-6.9, -2.55, -1.95, 9); bedcab(-6.9, -2.0, -2.95, 8, 1.05); scarecrow(-4.6, -1.42); W.fence(-7.2, -3.6, -1.9, -3.6, 'picket'); wbasket(W, -3.15, -1.35, .19, .2, fill=['#8a5aa8', '#a878c0'], fr=.08, n=8)
W.house(5.1, -2.5, w=2.5, d=2.8, wh=2.05, rh=3.5, wall=('plaster', '#ffe6c4'), roof=('shingle', '#e0805c'), chimney=(-.55, -.3)); W.door(5.55, -2.5, .8, 1.65, BL, arch=True); W.window(4.55, 1.2, -2.5, .62, .8, shutters=TE, flowers=True); bi(4.62, -2.15, .15); bi(6.15, -2.05, .2); W.bench(4.35, -1.25, 1.0, '#4a90b0')
W.tree(-3.6, -4.9, 1.2); W.tree(-6.4, -4.6, 1.1); W.tree(3.0, -4.7, 1.25); W.tree(7.2, -3.6, 1.05)
# ── b · nhà kính pha màu
W.zone('b')
def nhakinh(x, z, w, d, h, rh, fr='#4a94a8'):
    x0, x1, zb = x-w/2, x+w/2, z-d; G = lambda P, n: mix('#b4e2ee', '#f2fcf8', ss(P[:, 1]+(P[:, 0]*.35), .2, 3.0)); K = .56
    W.mesh([(x0-.1, .05, z+.08), (x1+.1, .05, z+.08), (x1+.1, .05, zb), (x0-.1, .05, zb)], [(0, 1, 2, 3)], '#fbeedd', 'stone', 'floortile', flip_to=(0, 1, 0)); W.box((x, .02, z+.1), (w+.24, .09, .08), '#e6dcc8', 'stone'); W.deck(x0-.1, x1+.1, zb, z+.08, .05); W.clear(x0-.2, x1+.2, zb-.2, z+.2)
    W.box((x, K/2, zb), (w, K, .14), '#fff0dc', 'stone', 'stonewall'); W.box((x, K+.02, zb+.02), (w+.06, .06, .2), CR, 'trim'); W.mesh([(x0, K, zb), (x1, K, zb), (x1, h, zb), (x, rh, zb), (x0, h, zb)], [(0, 1, 2, 3, 4)], G, 'trim', flip_to=(0, 0, 1)); W.mesh([(x0, 0, zb-.08), (x1, 0, zb-.08), (x1, h, zb-.08), (x, rh, zb-.08), (x0, h, zb-.08)], [(0, 1, 2, 3, 4)], G, 'trim', flip_to=(0, 0, -1))
    n = 6
    for k in range(n+1): X = x0+w*k/n; top = h+(rh-h)*(1-abs(k-n/2)/(n/2)); W.box((X, (K+top)/2, zb+.03), (.05, top-K, .05), fr, 'trim')
    for y in (1.3, h): W.box((x, y, zb+.035), (w, .05, .05), fr, 'trim')
    for s, X in ((1, x0), (-1, x1)):
        dd = d*.55; W.box((X, K/2, zb+dd/2), (.14, K, dd), '#fff0dc', 'stone', 'stonewall'); [W.mesh([(X+q*.02, K, zb), (X+q*.02, K, zb+dd), (X+q*.02, h, zb+dd), (X+q*.02, h, zb)], [(0, 1, 2, 3)], G, 'trim', flip_to=(q, 0, 0)) for q in (-1, 1)]; [W.box((X, (K+h)/2, zb+dd*t), (.05, h-K, .05), fr, 'trim') for t in (.34, .67, 1)]; W.box((X, 1.3, zb+dd/2), (.05, .05, dd), fr, 'trim'); W.block(X, zb+dd/2, .1, dd/2)
        W.box((X, h/2, z-.02), (.1, h, .1), fr, 'trim'); W.box((X, .1, z-.02), (.18, .2, .18), CR, 'trim'); W.block(X, z-.02, .1); W.box((X, h, (z+zb)/2), (.09, .09, d+.1), fr, 'trim')
        a, b = (X-s*.22, h-.11, 0), (x, rh+.02, 0)
        for q in (1, -1): W.mesh([(a[0], a[1]+.01*q, z+.24), (b[0], b[1]+.01*q, z+.24), (b[0], b[1]+.01*q, zb-.1), (a[0], a[1]+.01*q, zb-.1)], [(0, 1, 2, 3)], G, 'roofo', flip_to=(-s*.4*q, q, 0), bake=False)
        for k in range(6): zz = z+.22-(d+.26)*k/5; W.add(cyl((a[0], a[1]+.02, zz), (b[0], b[1]+.02, zz), .032), fr, 'trim', res=.18)
        W.add(cyl(((a[0]+b[0])/2, (a[1]+b[1])/2+.03, z+.24), ((a[0]+b[0])/2, (a[1]+b[1])/2+.03, zb-.1), .024), fr, 'trim', res=.18)
    W.box((x, rh+.03, (z+zb)/2+.06), (.12, .12, d+.36), fr, 'trim'); W.box((x, h, z), (w+.1, .1, .09), fr, 'trim'); W.box((x, (h+rh)/2, z), (.05, rh-h, .05), fr, 'trim'); [W.box((x+q*w/4, (h+(h+rh)/2)/2, z), (.045, (rh-h)/2, .045), fr, 'trim') for q in (-1, 1)]; W.block(x, zb, w/2, .1); W.ball((x, rh+.14, z+.2), .07, YE, res=.4); return zb
ZN = nhakinh(0, -.3, 4.9, 2.85, 2.0, 3.25)+.08
W.sign('Nhà kính pha màu', (0, 2.12, .02), 2.1, .32, bg='#e8845c', edge='#b45a44')
MAU = ['#e84a5c', '#f07aa8', '#9a5cc0', '#4a8cd8', '#3cb0a8', '#7cc05c']
def ongcoc(x, y, z, n=6, gap=.12, h=.17, c=MAU):   # giá gỗ cắm ống màu
    w = gap*(n+.4); W.box((x, y+.07, z), (w, .025, .1), '#d8a468'); W.box((x, y+.012, z), (w, .024, .1), '#d8a468'); [W.box((x+s*w/2, y+.05, z), (.02, .1, .1), '#d8a468') for s in (-1, 1)]
    for k in range(n): X = x+(k-(n-1)/2)*gap; W.add([cyl((X, y+.024, z), (X, y+.024+h*.72, z), .032)], c[k % len(c)], res=.42); W.add([cyl((X, y+.024+h*.72, z), (X, y+.024+h, z), .033)], '#e4f6fa', res=.42)
def binh(x, y, z, c, s=1.0): W.add(lathe([(0, 0), (.10*s, 0), (.115*s, .02*s), (.075*s, .115*s), (.070*s, .118*s)], (x, y, z), n=16), c, res=.6); W.add(lathe([(.074*s, .116*s), (.034*s, .19*s), (.034*s, .26*s), (.044*s, .27*s), (0, .265*s)], (x, y, z), n=16), '#e4f6fa', res=.6)
def ke(x, zc, w, ys, h, col='#fff6e4', d=.3):   # kệ sắt nhẹ
    [W.box((x, y, zc), (w, .04, d), col) for y in ys]; [W.box((x+s*w/2, h/2+.05, zc), (.04, h, d*.9), '#4a94a8') for s in (-1, 1)]; W.block(x, zc, w/2, d/2)
ke(-1.42, ZN+.2, 1.5, (.42, .86, 1.30), 1.34); ke(1.42, ZN+.2, 1.5, (.42, .86, 1.30), 1.34)
ongcoc(-1.72, .88, ZN+.2); binh(-1.08, .88, ZN+.2, '#9a5cc0', .95); binh(-.84, .88, ZN+.2, '#f07aa8', .8); binh(-1.95, 1.32, ZN+.2, '#4a8cd8', .9); binh(-1.68, 1.32, ZN+.2, '#e84a5c', .75); vz(W, -1.36, 1.32, ZN+.2, '#fff4dc', '#f0a04c', 1.0); ongcoc(-1.0, 1.32, ZN+.2, 4); [pt(W, -2.0+.36*k, ZN+.2, .10, .15, ('#e08a5c', '#8a62a8', '#4a88a6', '#f2b84c')[k], y=.44) for k in range(4)]
ongcoc(1.1, .88, ZN+.2, 5, c=MAU[::-1]); binh(1.62, .88, ZN+.2, '#3cb0a8', 1.0); binh(1.92, .88, ZN+.2, '#7cc05c', .85); W.books(.86, 1.32, ZN+.2, 5, .9); binh(1.42, 1.32, ZN+.2, '#f2b84c', .85); binh(1.72, 1.32, ZN+.2, '#9a5cc0', .95); W.box((1.98, 1.40, ZN+.2), (.2, .16, .16), BL); [pt(W, .92+.36*k, ZN+.2, .10, .15, ('#4a88a6', '#e08a5c', '#f2b84c', '#8a62a8')[k], y=.44) for k in range(4)]
# bảng đen vẽ bắp cải và ba giọt màu
W.box((0, 1.10, ZN+.06), (.98, .74, .04), '#c89060'); W.box((0, 1.10, ZN+.085), (.88, .64, .02), '#3f7484'); W.add([ell((-.0, 1.20, ZN+.10), .11, .10, .008)], '#b888d0', res=.5); W.add([ell((q*.10, 1.16, ZN+.098), .075, .05, .006, (0, 0, -q*30)) for q in (-1, 1)], '#8cc8b0', res=.4)
for k, c in enumerate(('#f284a8', '#b080d8', '#62b8e0')): X = -.26+.26*k; W.add([ell((X, .92, ZN+.10), .052, .052, .008), extr([(-.040, .03), (.040, .03), (0, .105)], .012, (X, .92, ZN+.10))], c, res=.45)
W.table(.05, -1.12, 2.35, .74, .54, col='#f0cfa0', leg='#8a62a8', id='banthu'); W.box((.05, .665, -1.35), (1.12, .15, .19), '#5a9cb4'); W.box((.05, .745, -1.35), (1.16, .02, .22), '#fffaf0', 'trim'); W.mark('gialo', .05, .755, -1.35); rug2(W, .0, -.55, 3.0, .42, '#f2b070', '#fff6e4', '#5a9cb0'); [lampL(W, x, 1.70, -1.5, '#8a62a8', .36) for x in (-1.0, 1.0)]; hangpot(W, -1.95, 1.62, -.75, '#f29eb6', c='#f0a04c'); hangpot(W, 1.95, 1.62, -.75, '#ffd85a', c='#5a9cb4')
climbO(line((2.5, .9, -.22), (2.5, 1.95, -.22), 4)+line((2.35, 2.15, -.1), (1.35, 2.62, -.08), 3), .13)
washstand(W, 3.62, -.95); W.sign('Rửa tay ở đây', (3.62, 1.18, -1.2), .82, .22, post=True, bg='#5a94a8', edge='#3d7084'); W.add([cyl((-3.05, .0, -.75), (-3.05, .30, -.75), .15, .17)], '#5a9cb4', res=.5); W.add([ell((-3.05, .32, -.75), .15, .03, .15)], '#a878c0', res=.5); W.block(-3.05, -.75, .18)
W.crate(-3.35, -1.35, .46); cab(-3.35, -1.35, .85, .42); W.crate(-3.85, -1.2, .4); bi(-3.85, -1.2, .16, .36); bi(-3.55, -.72, .19); bi(-3.92, -.68, .13, c=('#e0a040', '#ffe08a')); bedcab(-7.0, -4.4, -1.35, 5); bedcab(-7.0, -4.4, -2.35, 5); W.fence(-7.0, -3.0, -4.2, -3.0, 'picket')
pump(W, 4.65, -1.35); bedcab(5.4, 7.4, -1.35, 3); W.fence(4.3, -2.3, 7.4, -2.3, 'picket'); bale(W, 4.1, -2.0, s=.55, col='#ffe29a', strap='#c8963c'); bi(4.1, -2.0, .16, .5)
W.house(-6.2, -5.0, w=3.0, d=2.8, wh=2.1, rh=3.6, axis='x', wall=('clapboard', '#ffe2c0'), roof=('shingle', '#7aa0c0'), ridge='#5a7c98'); W.window(-6.8, 1.25, -5.0, .7, .8, shutters=TE); W.door(-5.6, -5.0, .8, 1.6, '#c86a50', arch=True); W.tree(-3.6, -4.2, 1.2); W.tree(3.8, -4.0, 1.2); W.tree(6.6, -4.4, 1.1)
# ── c · bậc thang màu và bể hoa khổng lồ
W.zone('c')
W.paving(-3.7, 4.05, -2.75, -.1, 'floortile', '#fbeed8'); SX, SW, SZ = .33, .54, -1.78
RIS = ['#e8505c', '#f284ac', '#a468c8', '#4a8cd8', '#38a8b4', '#62b86c', '#c4cc48']
for k in range(7):   # bậc thang: thấp ở phía chua, cao ở phía kiềm
    h = .14+.115*k; X = SX+SW*k; W.box((X, h/2, SZ), (SW-.01, h, .66), '#fff6e6', 'stone'); W.box((X, h+.012, SZ), (SW-.005, .035, .70), RIS[k], 'trim'); W.mark(f'bac{k+1}', X, h+.03, SZ+.02)
W.block(SX+SW*3, SZ, SW*3.5, .36); W.sign('Chất mạnh: chỉ người lớn', (SX+SW*5.42, .42, SZ+.365), 1.24, .20, bg='#c8604c', edge='#94443c')
W.sign('Chua', (-.02, .30, SZ+.80), .46, .20, post=True, bg='#e8708c', edge='#b04c6c'); W.sign('Kiềm', (4.16, .52, SZ+.40), .50, .22, post=True, bg='#3f8fb0', edge='#2f6c88')
flagpole(W, SX+SW*6.62, SZ-.25, 2.15, ('#b07cc8', '#f2a44c')); YP = plinth(W, -1.72, -1.32, .84, .2, c1='#4a94b0'); W.mark('chau', -1.72, YP, -1.32); YL = plinth(W, -2.98, -1.62, .42, .14, c1='#f2b84c'); W.mark('chanhto', -2.98, YL, -1.62); YS = plinth(W, -.62, -.92, .30, .10, c1='#4a94b0') if False else .012; W.mark('sodato', -.60, YS, -1.02)
def vom(x, z, rx, y0, ry, w=.052, col='#4a94a8'):   # vòm tròn liền chân
    c = [(-rx, 0)]+[(-rx*math.cos(a), y0+ry*math.sin(a)) for a in np.linspace(0, math.pi, 11)]+[(rx, 0)]; V_, F_ = [], []
    for i, (px, py) in enumerate(c):
        a, b = c[max(0, i-1)], c[min(len(c)-1, i+1)]; tx, ty = b[0]-a[0], b[1]-a[1]; L = math.hypot(tx, ty); nx, ny = -ty/L, tx/L
        for q, zz in ((1, 1), (-1, 1), (-1, -1), (1, -1)): V_.append((x+px+nx*w*q, py+ny*w*q, z+w*zz))
        if i:
            for k in range(3): o = 4*i-4; F_.append((o+(k-1) % 4, o+(k) % 4, o+4+k % 4, o+4+(k-1) % 4))
    ob = W.mesh(V_, F_, col, 'trim', bake=False); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
for x, z, r in ((-2.9, -2.95, 1.05), (-.9, -3.15, 1.15), (1.2, -3.2, 1.2), (3.3, -3.1, 1.1)):   # cổng vòm gỗ phủ lá thu
    vom(x, z, r*.86, 1.25, r*.75); W.block(x, z, r*.9, .1)
    climbO([(x+math.cos(a)*r*.86, 1.25+math.sin(a)*r*.75, z+.04) for a in np.linspace(.3, math.pi-.3, 5)], .17); W.lantern(x, 1.62, z+.05, .1, ('#b07cc8', '#f2a44c', '#5a9cc0', '#e87a64')[int(x*7) % 4])
W.fence(-3.75, -3.3, 4.2, -3.3, 'hedge'); W.fence(-7.2, -2.3, -4.2, -2.3, 'picket'); W.fence(4.8, -2.3, 7.2, -2.3, 'picket')
for s in (-1, 1): W.bench(s*5.4, -1.35, 1.2, '#4a90b0'); W.tree(s*5.0, -4.2, 1.0); W.tree(s*7.0, -3.1, .95)
bi(-4.1, -.75, .22); bi(-4.45, -.95, .16, c=('#e0a040', '#ffe08a')); bi(4.62, -.70, .2); pt(W, -3.85, -1.5, .2, .32, '#8a62a8', fl='#ffd85a'); pt(W, 5.0, -1.2, .2, .32, '#4a88a6', fl='#f0a04c'); cab(-4.75, -.6, 1.1); cab(5.2, -.62, 1.1)
gazebo(W, -5.8, -5.0, 1.1, 1.9, '#5f94b8'); W.house(5.9, -5.6, w=3.0, d=2.8, wh=2.2, rh=3.7, wall=('clapboard', '#f0e4fa'), roof=('shingle', '#e0805c')); W.window(5.3, 1.3, -5.6, .7, .8, shutters=TE); W.door(6.6, -5.6, .8, 1.6, BL)
W.zone('all', 0); W.orchard(n=4); forest_dry(W, .6, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
