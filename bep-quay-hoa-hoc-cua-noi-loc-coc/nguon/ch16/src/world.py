import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch16', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=16, path='tiles', theme_over=dict(ground=['#8cc04c', '#a8d85c', '#74ac44'], leaf=['#3f8a72', '#62b07c', '#94d07c', '#cdec94'])); W_init(W)
CR, BL, TE, CO, YE, GO = '#fffaf0', '#3c80a6', '#458a88', '#f0826c', '#ffcf5a', '#e6a850'
r = random.Random(16)
def tam(V, F, col, prof='foliage', up=(0, .3, 1)): W.mesh(V, F, col, prof, bake=False, smooth_=True, flip_to=up)
def raum(L_, c=('#4cb050', '#dcf88c'), n=8, rows=2):   # nhiều cây xà lách nhẹ: [(x, y, z, bán kính)]
    V, F = [], []
    for x, y, z, q in L_:
        for j in range(rows):
            m = n-2*j; R, H = q*(1-.42*j), q*(.50+.42*j)
            for k in range(m):
                a = 2*math.pi*(k+.5*j)/m+.2; b = len(V); dx, dz = math.cos(a), math.sin(a); w = q*.40*(1-.2*j)
                for t, ww, h in ((.12, .35, .02), (.62, 1.0, .72), (1.0, .62, 1.0 if j else .80)):
                    V += [(x+dx*R*t-dz*w*ww, y+H*h, z+dz*R*t+dx*w*ww), (x+dx*R*t*1.0, y+H*h*.86, z+dz*R*t), (x+dx*R*t+dz*w*ww, y+H*h, z+dz*R*t-dx*w*ww)]
                F += [(b+3*i+e, b+3*i+e+1, b+3*i+e+4, b+3*i+e+3) for i in range(2) for e in range(2)]
    ys = {}; Y0 = min(p[1] for p in L_); qm = max(p[3] for p in L_)
    W.mesh(V, F, lambda P, m: mix(c[0], c[1], ss(P[:, 1]-Y0+nz3(P, 9)*.02, .0, qm*.85)), 'foliage', bake=False, smooth_=True, flip_to=(0, 1, .35))
# ── a · sân tiệc trong vườn: rạp vải sọc, tường thấp và giàn mắt cáo
W.zone('a')
W.paving(-4.1, 6.6, -3.35, -.1, 'floortile', '#d3ece8')
X0, X1, ZF, ZK = -1.55, 3.35, -.45, -3.0; XM, ZM = (X0+X1)/2, (ZF+ZK)/2
W.box((XM, .56, ZK-.06), (X1-X0+.1, 1.12, .14), '#ffe6c8', 'architecture', 'plaster'); W.box((XM, 1.14, ZK-.05), (X1-X0+.2, .07, .22), CR, 'trim'); W.block(XM, ZK-.05, 2.5, .12)
lattice(W, X0+.05, X1-.05, 1.2, 2.12, ZK-.02, '#ffffff', .26); ZB = ZK+.02
for x in (X0, X1):
    for z in (ZF, ZK): W.box((x, 1.08, z), (.12, 2.16, .12), CR, 'trim'); W.box((x, .08, z), (.2, .16, .2), '#5aa4b8', 'trim'); W.block(x, z, .1)
def rap(x0, x1, z1, z0, y0, y1, c0, c1, n=14):   # mái rạp vải: bốn dải sọc võng, diềm răng cưa
    cx, cz = (x0+x1)/2, (z0+z1)/2; P0 = [(.0, y0), (.30, y0+(y1-y0)*.16), (.62, y0+(y1-y0)*.45), (.93, y1)]
    def side(a, b, up, m, both=False):
        for k in range(m):
            p, q = [a[i]+(b[i]-a[i])*k/m for i in (0, 1)], [a[i]+(b[i]-a[i])*(k+1)/m for i in (0, 1)]; V = []
            for t, y in P0: V += [(p[0]+(cx-p[0])*t, y, p[1]+(cz-p[1])*t), (q[0]+(cx-q[0])*t, y, q[1]+(cz-q[1])*t)]
            F = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(3)]; W.mesh(V, F, (c0, c1)[k % 2], 'roofo', bake=False, flip_to=up); W.mesh([(v[0], v[1]-.02, v[2]) for v in V], F, (c0, c1)[k % 2], 'roofo', bake=False, flip_to=(0, -1, 0)) if both else None
    side((x0, z1), (x1, z1), (0, .8, .6), n); side((x1, z0), (x0, z0), (0, .8, -.6), n, True); side((x0, z0), (x0, z1), (-.6, .8, 0), 8); side((x1, z1), (x1, z0), (.6, .8, 0), 8)
    for k in range(n): a = x0+(x1-x0)*k/n; b = x0+(x1-x0)*(k+1)/n; m = (a+b)/2; W.mesh([(a, y0, z1+.01), (b, y0, z1+.01), (b, y0-.13, z1+.02), (m, y0-.21, z1+.02), (a, y0-.13, z1+.02)], [(0, 1, 2, 3, 4)], (c0, c1)[k % 2], 'trim', flip_to=(0, 0, 1), bake=False)
    W.cyl((cx, y1-.02, cz), .10, .10, CO, prof='trim', res=.4); W.cyl((cx, y1+.05, cz), .022, .5, CR, prof='trim', res=.3); W.add(extr([(0, 0), (.36, -.09), (0, -.2)], .012, (cx+.02, y1+.53, cz)), CO, res=.4)
rap(X0-.32, X1+.32, ZF+.30, ZK-.3, 2.24, 3.3, YE, '#fffdf4')
YC = counter(W, .25, -2.7, w=1.9, h=.74, col='#4f9fb6', doors=4, d=.48); W.shelf(1.75, -2.8, .8, 1.02, .3, 3, fill='pots', col='#f0d2a0'); W.shelf(2.7, -2.8, .8, 1.02, .3, 3, fill='jars', col='#f0d2a0')
jars(W, -.45, YC, -2.82, cols=('#ffcf5a', '#f0826c', '#8cc26c')); vz(W, .30, YC, -2.80, '#4a94b0', '#f28aa4', 1.1); W.add(lathe([(0, 0), (.10, 0), (.10, .03), (.13, .05), (.13, .34), (.0, .34)], (.78, YC, -2.72)), lambda P, n: mix('#ffe07a', '#fff8dc', ss(P[:, 1], YC+.22, YC+.25)), res=.6); W.add([cap((.78, YC+.09, -2.59), (.78, YC+.09, -2.54), .015), ball((.78, YC+.36, -2.72), .035)], CO, res=.4)   # bình nước chanh có vòi
W.clock(1.75, 1.66, ZB+.02, .17, CO); vz(W, 1.6, 1.02, -2.8, '#f0826c', '#ffd85a', .9); W.add([ell((2.72, 1.12, -2.8), .17, .11, .14)], '#f29eb6', res=.5); W.add([ell((2.72, 1.05, -2.8), .24, .02, .20)], CR, res=.5); W.ball((2.72, 1.25, -2.8), .035, '#e8483c', res=.4)
for p in (line((X0, 1.25, ZK+.05), (X0+.05, 2.15, ZK+.05), 5), line((X0, 2.17, ZK+.03), (-.4, 2.17, ZK+.03), 5), line((X1, 1.25, ZK+.05), (X1, 2.15, ZK+.05), 5), line((X1, 2.17, ZK+.03), (2.2, 2.17, ZK+.03), 5)): climb(W, p, .12, '#f07aa8', n=2)
# bàn tiệc phủ khăn, đồ ăn
TX, TZ, TW, TD, TH = .75, -1.22, 2.5, .74, .54; W.table(TX, TZ, TW, TD, TH, col='#fff6ea', leg='#4a94b0', id='ban')
W.mesh([(TX-TW/2-.02, TH+.004, TZ+TD/2+.02), (TX+TW/2+.02, TH+.004, TZ+TD/2+.02), (TX+TW/2+.02, TH-.16, TZ+TD/2+.03), (TX-TW/2-.02, TH-.16, TZ+TD/2+.03)], [(0, 1, 2, 3)], '#fffdf6', 'trim', flip_to=(0, 0, 1), bake=False); [W.box((TX-TW/2+TW*(k+.5)/15, TH-.115, TZ+TD/2+.034), (TW/30, .07, .006), ('#f0826c', '#4a94b0')[k % 2], 'trim') for k in range(15)]
W.box((TX, TH+.004, TZ), (TW+.04, .008, TD+.04), '#fffdf6', 'trim'); W.box((TX, TH+.010, TZ), (TW+.04, .006, .24), '#a8dce0', 'trim')
W.add([box((-.22, TH+.06, -1.36), .17, .045, .06, .03)], '#e8b064', res=.4); [W.add([ell((-.34+.08*k, TH+.105, -1.36), .012, .008, .05)], '#fff0c8', res=.3) for k in range(4)]; jug(W, 1.80, TH, -1.42, 1.1, '#7ad0dc'); [W.cyl((1.58+.0*k, TH, -1.45+.14*k), .035, .08, ('#f2a04c', '#4a94b0')[k], prof='prop', res=.35) for k in range(2)]
[W.add([cyl((-.30, TH+.004+.012*k, -1.08), (-.30, TH+.013+.012*k, -1.08), .10)], ('#ffffff', '#8cd0dc')[k % 2], res=.45) for k in range(4)]
stool(W, -.95, -1.62, CO, .36)
W.sign('Tiệc trong vườn', (XM, 2.62, ZF+.52), 1.7, .32, bg='#f0826c', edge='#b85a4c'); W.bunting((-4.0, 2.05, -1.6), (X0-.1, 2.15, -.6), 6, .18); W.bunting((X1+.1, 2.15, -.6), (6.2, 2.05, -1.8), 7, .2)
for x, y, z in ((-4.05, 2.12, -1.6), (6.25, 2.12, -1.8)): W.cyl((x, 0, z), .035, y, CR, prof='trim', res=.3); W.ball((x, y+.03, z), .055, YE, res=.3); W.block(x, z, .06)
W.mark('gia', -2.72, .02, -.72)
# bên trái: nhà Doozie, chậu chanh, luống hoa
W.house(-5.35, -4.3, w=2.9, d=3.0, wh=2.15, rh=3.7, wall=('clapboard', '#ffe9c4'), roof=('tiles', '#ec8a74'), chimney=(.6, -.3)); W.door(-4.75, -4.3, .85, 1.75, BL, arch=True); W.window(-6.0, 1.25, -4.3, .7, .8, shutters=TE)
lemon(W, -3.75, -1.35, 1.1, pot='#3f86a4'); pt(W, -4.45, -.50, .19, .3, '#4a88a6', fl='#ffd85a'); W.bench(-5.6, -1.75, 1.2, '#4a90b0'); herbbed(W, -5.55, -.95, 1.4, .5, 2)
# bên phải: chỗ rửa rau, dù che, bàn nhỏ, chanh
washstand(W, 4.25, -1.02, '#4f9fb6'); W.sign('Rửa rau', (4.25, 1.22, -1.24), .72, .22, bg='#458a88', edge='#2f6664'); [W.box((4.25+q*.3, .98, -1.29), (.05, .55, .05), CR, 'trim') for q in (-1, 1)]
vegbasket(W, 4.95, -.98, 'tomato', .2, .2); vegbasket(W, 3.60, -1.55, 'lemon', .18, .2)
def du(x, z, h=2.05, R=1.0, c0=CO, c1=CR, n=12):   # dù sọc
    W.cyl((x, 0, z), .035, h+.1, CR, prof='trim', res=.35); W.block(x, z, .1)
    for k in range(n):
        a, b = 2*math.pi*k/n, 2*math.pi*(k+1)/n; q = [(math.cos(a), math.sin(a)), (math.cos(b), math.sin(b))]; V = [(x, h+.12, z)]+[(x+c*R*.55, h-.04, z+s*R*.55) for c, s in q]+[(x+c*R, h-.30, z+s*R) for c, s in q]+[(x+c*R, h-.40, z+s*R) for c, s in q]
        W.mesh(V, [(0, 1, 2), (1, 3, 4, 2), (3, 5, 6, 4)], (c0, c1)[k % 2], 'trim', flip_to=((q[0][0]+q[1][0])*.4, .8, (q[0][1]+q[1][1])*.4), bake=False)
du(5.75, -2.1); W.table(5.75, -2.1, .9, .8, .5, col='#f0cfa0', leg='#4a94b0', round_=True); W.chair(5.05, -2.15, 60, '#4a94b0'); W.chair(6.45, -2.1, -60, '#4a94b0'); bowl(W, 5.6, .5, -1.95, .13, '#ffcf5a', '#e8483c')
lemon(W, 3.95, -2.75, 1.1, pot='#3f86a4'); shr(W, 6.9, -1.0, .42, fl='#f29eb6')
W.fence(-7.0, -2.6, -4.3, -2.9); W.fence(3.6, -3.5, 7.2, -3.5); W.tree(7.4, -5.0, 1.1)
W.tree(-3.3, -5.6, 1.1); W.tree(1.0, -5.4, 1.15); W.tree(4.2, -5.2, 1.05); W.tree(-7.3, -3.0, 1.05)
# ── b · vườn rau bà Mướt: giếng gạch, giàn mướp, luống xà lách phủ rơm
W.zone('b'); W.clear(-1.5, 8.6, -13.0, -2.75); W.clear(3.35, 8.4, -13, -.12)
W.mesh([(-1.6, .006, -2.72), (8.6, .006, -2.72), (8.6, .006, -13), (-1.6, .006, -13)], [(0, 1, 2, 3)], '#f0d4a0', 'stone', 'dirt', flip_to=(0, 1, 0)); W.mesh([(3.4, .007, -.14), (8.6, .007, -.14), (8.6, .007, -2.72), (3.4, .007, -2.72)], [(0, 1, 2, 3)], '#f0d4a0', 'stone', 'dirt', flip_to=(0, 1, 0))
G1, G2 = [], []
def luong(x, z1, z0, h=.13, hw=.40):   # luống đất phủ rơm vàng
    P_ = []; n = 8
    for j in range(n+1):
        t = j/n; z = z1+(z0-z1)*t**1.3; e = min(1, .4+t*6, .4+(1-t)*6)
        for i in range(6): a = math.pi*i/5; P_.append((x-hw*math.cos(a)*e, .01+h*math.sin(a)**.6*e, z+(.10*math.sin(a) if j == 0 else 0)))
    W.mesh(P_, [(j*6+i, j*6+i+1, j*6+i+7, j*6+i+6) for j in range(n) for i in range(5)], lambda P, m: mix('#dcae64', '#fff0b4', ss(nz3(P*np.array([1, 1, .35]), 26, 3)+m[:, 1]*.5, -.4, .9)), 'stone', flip_to=(0, 1, 0), smooth_=True)
for i, x in enumerate(np.arange(-1.1, 8.3, 1.12)):
    z1 = -3.05 if x < 3.4 else -.72
    if x > 6.6: z1 = -1.7
    luong(x, z1, -12.4); z = z1-.34; k = 0
    while z > -11.8: ((G2 if i % 3 == 1 else G1)).append((x+r.uniform(-.03, .03), .12, z, .345*r.uniform(.94, 1.06))); z -= .60 if z > -5 else .95; k += 1
nr = lambda L_: [p for p in L_ if p[2] > -4.6]; fa = lambda L_: [p for p in L_ if p[2] <= -4.6]
raum(nr(G1)); raum(fa(G1), n=6, rows=1); raum(nr(G2), ('#8a3f70', '#e08ab0'), 8); raum(fa(G2), ('#8a3f70', '#e08ab0'), 6, 1)
# giàn mướp: cọc tre, lá, quả mướp treo
GX0, GX1, GZ, GK, GH = -.95, 3.05, -.62, -2.35, 2.08; bamb = lambda P, n: mix('#c8a84c', '#f4e08c', ss(n[:, 0]*.4+n[:, 2]*.6, -.4, .9))
for x in (GX0, GX1):
    for z in (GZ, GK): W.cyl((x, 0, z), .05, GH, bamb, prof='trim', res=.45); [W.add(cyl((x, y, z), (x, y+.03, z), .058, n=7), '#a8883c', bake=False) for y in (.5, 1.0, 1.55)]; W.block(x, z, .1)
W.add([cap((GX0-.3, GH, z), (GX1+.3, GH, z), .042) for z in (GZ, GK)]+[cap((x, GH+.06, GZ+.25), (x, GH+.06, GK-.2), .032) for x in np.linspace(GX0, GX1, 6)], bamb, 'trim', res=.38)
for z, q in ((GZ+.05, .17), (GZ-.75, .20), (GK, .18)): climb(W, line((GX0-.25, GH+.15, z), (GX1+.25, GH+.15, z), 9), q*1.12, '#ffd23c' if z > -1 else None, c=('#4a9a48', '#b8e070'), n=2, jit=.07)
climb(W, line((GX0-.02, .3, GK+.03), (GX0, 2.0, GK+.03), 5), .15, None, c=('#4a9a48', '#b8e070')); climb(W, line((GX1, .3, GK+.03), (GX1, 2.0, GK+.03), 6), .13, None, c=('#4a9a48', '#b8e070'))
def muop(x, z, L): W.add([cap((x, GH-.02, z), (x, GH-.10, z), .010), ell((x, GH-.10-L/2, z), .062, L/2, .062)], lambda P, n: mix(mix('#5aa844', '#c4e87c', ss(n[:, 2]*.6+n[:, 1]*.4, -.3, 1.)), '#4a9440', ss(np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-W.x0-x)*7), .6, 1.)*.5), res=.5); W.add(ell((x, GH-.11-L, z), .035, .025, .035), '#ffd23c', res=.3)
for x, z, L in ((-.55, -1.05, .42), (-.05, -1.9, .50), (.45, -1.95, .38), (1.95, -1.95, .44), (2.35, -1.1, .36), (2.7, -1.9, .52)): muop(x, z, L)
W.table(1.05, -1.18, 2.5, .72, .54, col='#f4d8a4', leg='#4a94b0', id='banthu'); rug2(W, 1.05, -.62, 2.9, .4, '#8cc88c', '#fff2dc', '#4a94a8')
W.sign('Vườn rau bà Mướt', (1.05, 2.42, -.36), 1.95, .34, bg='#458a88', edge='#2f6664')
[W.sign(t, (x, .425, -.79), .62, .15, bg=c, edge=e) for t, x, c, e in (('Đĩa khô', .27, '#d8944c', '#a86a34'), ('Nước mát', 1.05, '#3c94b8', '#2c6c88'), ('Nước muối', 1.83, '#8c7cc0', '#64569a'))]
W.shelf(2.55, -2.2, .72, 1.0, .28, 3, fill='pots', col='#e8c898'); vegbasket(W, 2.72, -.62, 'potato', .19, .2); cone_hat(W, GX0+.0, 1.3, GZ+.06, .15) if False else None
# giếng: thành gạch cao, chân chữ A, mái nhỏ, nắp gỗ dựng bên
QX, QZ = -2.75, -1.55
W.cyl((QX, 0, QZ), .54, .60, '#ffc8b4', prof='stone', tex='brick', res=1.2); W.add([cyl((QX, .60, QZ), (QX, .606, QZ), .40, n=20)], '#5c7c94', 'trim', res=.5)
W.add([ring((QX, .62, QZ), .47, .075, n=20)], '#f4e8d8', 'stone', res=.42); W.add([cyl((QX, .607, QZ), (QX, .612, QZ), .36, n=20)], '#3f92bc', 'trim', res=.5)
for s in (-1, 1): W.add([cap((QX+e*.52, .0, QZ+s*.60), (QX+e*.05, 1.52, QZ+s*.44), .042, .036) for e in (-1, 1)], '#c8925c', 'wood', res=.42)
W._roof(QX-.62, QX+.62, QZ+.5, QZ-.5, 1.72, 2.2, 'z', .12, 'tiles', '#ec8a74', thick=.07, ridge='#c0645a'); [W.cyl((QX, 1.46, QZ+s*.44), .035, .62, '#c8925c', prof='wood', res=.35) for s in (-1, 1)]
W.add([cyl((0, -.03, 0), (0, .03, 0), .50, n=24)], lambda P, n: mix('#d8a468', '#a8744a', (np.abs(np.mod(P[:, 0]*7, 1)-.5) > .44)*1.), 'wood', at=(QX-.80, .46, QZ+.18), res=.8) if False else W.add([_rot_c(QX-.74, .44, QZ+.32)] if False else [cyl((QX-.62, .50, QZ+.62), (QX-.655, .515, QZ+.67), .46, n=24)], '#d8a468', 'wood', res=.8); W.add([cap((QX-.80, .72, QZ+.68), (QX-.58, .32, QZ+.70), .025), cap((QX-.95, .50, QZ+.72), (QX-.42, .54, QZ+.66), .025)], '#a8744a', 'wood', res=.35)
W.mark('gieng', QX, 0, QZ); W.block(QX, QZ, .62); W.block(QX-.7, QZ+.65, .4, .1); W.clear(QX-1.2, QX+.8, QZ-.7, QZ+.85)
W.paving(-4.2, -1.55, -2.6, -.1, 'paving', '#f4e6d4'); W.paving(GX0-.1, GX1+.1, -2.6, -.1, 'deck', '#ffffff')
W.sign('Giếng: chỉ người lớn', (-3.95, .98, -1.95), 1.25, .26, post=True, bg='#f0826c', edge='#b85a4c')
W.add([cap((-1.55, .30, -1.75), (3.0, .20, -2.66), .055)], bamb, 'trim', res=.4) if False else None
# nhà bà, hàng rào, bù nhìn, xe cút kít
W.house(-5.5, -4.7, w=3.2, d=2.8, wh=2.1, rh=3.7, wall=('plaster', '#fff2d8'), roof=('thatch', '#ffe6a8'), ridge='#d8a860'); W.door(-4.9, -4.7, .85, 1.65, '#458a88', arch=True); W.window(-6.2, 1.2, -4.7, .7, .75, shutters=CO, flowers=True)
W.fence(-7.0, -2.2, -4.9, -2.2, 'bamboo'); jar(W, -4.75, 0, -3.0, .28, .55, '#3f86a4', lid='#c8925c'); shr(W, -6.4, -1.5, .42, fl='#ffd85a'); cyp = None
W.add([cap((5.1, 0, -5.4), (5.1, 1.75, -5.4), .04), cap((4.55, 1.2, -5.4), (5.65, 1.2, -5.4), .035)], '#b88a60', res=.35); W.add([box((5.1, .98, -5.38), .26, .30, .10, .06)], '#5a9cc0', res=.5); W.add([box((4.72, 1.2, -5.38), .20, .085, .08, .04), box((5.48, 1.2, -5.38), .20, .085, .08, .04)], '#5a9cc0', res=.4); W.ball((5.1, 1.52, -5.38), .20, '#ffe0b0', res=.5); W.add(lathe([(0, .2), (.34, 0), (0, .02)], (5.1, 1.62, -5.38), n=18), '#f0c868', res=.6)
W.add([box((4.35, .33, -1.75), .22, .11, .30, .04)], '#4a94b0', res=.5) if False else None; vegbasket(W, 3.95, -.55, 'mix', .2, .2) if False else None
W.house(3.6, -15.2, w=3.0, d=2.8, wh=2.2, rh=3.7, axis='x', wall=('plaster', '#ffe6d0'), roof=('tiles', '#ec8a74')); W.window(3.0, 1.35, -15.2, .7, .8, shutters=BL)
W.tree(-3.3, -4.6, 1.05); W.tree(-7.6, -3.2, 1.1); W.tree(-2.0, -9.8, 1.2)
# ── c · bên trong lá rau: tường tế bào giữa những lá xà lách khổng lồ
W.zone('c')
W.add([cyl((-.1, 0, -1.5), (-.1, .05, -1.5), 3.15, 3.1, n=44)], '#f6f0dc', 'stone', 'floortile', res=.8); W.clear(-3.4, 3.2, -4.4, -.05)
def be_(x, z, R, c): W.add([cyl((x, .05, z), (x, .19, z), R, R*.97, n=28)], '#fffaf0', 'stone', res=.8); W.add([cyl((x, .13, z), (x, .17, z), R*1.03, n=28)], c, 'trim', res=.8); W.block(x, z, R*.92); return .19
Y1 = be_(-.35, -1.5, 1.22, '#4a94b0'); W.mark('motuong', -.35, Y1, -1.5); Y2 = be_(1.95, -1.55, .52, '#6fb85c'); W.mark('mola', 1.95, Y2, -1.55); Y3 = be_(-2.25, -1.30, .46, '#8c7cc0'); W.mark('momuoi', -2.25, Y3, -1.30)
W.sign('Bên trong lá rau', (-.35, 1.62, -2.35), 1.45, .24, bg='#458a88', edge='#2f6664'); [W.box((-.35+q*.62, .78, -2.42), (.08, 1.56, .07), '#c8925c', 'wood') for q in (-1, 1)]; W.sign('Muối', (-2.25, .20, -.72), .52, .2, bg='#8c7cc0', edge='#64569a')
sys.path.insert(0, '/home/user/book/ch16/src'); import la as LA
def lato(x, z, L, Wd, yaw, a0, a1, c=LA.XANH, seed=0):   # lá xà lách khổng lồ làm nền
    ob = LA.la('l', L, Wd, 0, a0, a1, c=c, nu=11, nv=13, yaw=yaw, seed=seed, ruff=.16, cup=.5, back=False); o = LA.fuse('l', ob); o.data.materials.clear(); W._place(o, (x, -.05, z)); W._keep(o, 'foliage', None, False); W.block(x, z, .25)
for x, z, L, Wd, yw, a, b, c, s in ((-.35, -3.55, 2.75, .92, 0, -7, 8, LA.XANH, 1), (-1.75, -3.35, 2.45, .82, -16, -5, 16, LA.XANH, 2), (1.1, -3.4, 2.5, .84, 14, -5, 14, LA.XANH, 3), (-2.95, -3.0, 1.95, .70, -34, 0, 34, LA.TIM, 4), (3.25, -3.15, 1.9, .70, 36, 0, 32, LA.TIM, 5)): lato(x, z, L, Wd, yw, a, b, c, s)
# bình tưới khổng lồ làm cảnh, vòi hoa, ghế, hàng rào
BX, BZ_ = 4.7, -2.3; W.add([cyl((BX, .0, BZ_), (BX, .95, BZ_), .52, .46, n=26)], lambda P, n: mix('#4a9cb8', '#c4ecf0', ss(n[:, 2]*.6-n[:, 0]*.3+n[:, 1]*.3, -.2, 1.)), 'trim', res=.6); W.add([ring((BX, y, BZ_), q, .035, n=16) for y, q in ((.05, .52), (.95, .46))], YE, 'trim', res=.5); W.add([cap((BX-.42, .30, BZ_), (BX-1.08, 1.12, BZ_), .11, .06), cyl((BX-1.06, 1.10, BZ_), (BX-1.18, 1.25, BZ_), .06, .20)], '#4a9cb8', 'trim', res=.4); W.add(tube([(BX+.46+.42*math.sin(a), .55+.42*math.cos(a), BZ_) for a in np.linspace(.1, 3.0, 7)], .05), YE, 'trim', res=.32); W.block(BX, BZ_, .6)
raum([(-5.6+.5*i, .02, -1.55, .28) for i in range(4)]+[(-5.35+.5*i, .02, -2.05, .27) for i in range(3)]+[(5.6+.5*i, .02, -1.1, .28) for i in range(3)]); raum([(-3.95, .02, -1.95, .28), (3.55, .02, -1.0, .24), (6.0, .02, -1.7, .27)], ('#8a3f70', '#e08ab0'))
W.fence(-7.0, -2.7, -3.9, -2.9, 'picket'); W.fence(5.6, -2.9, 7.4, -2.7, 'picket'); W.bench(-4.6, -.95, 1.15, '#4a90b0') if False else None
W.house(-5.9, -5.7, w=3.0, d=2.8, wh=2.2, rh=3.7, wall=('clapboard', '#d8eef2'), roof=('tiles', '#ec8a74')); W.window(-6.5, 1.3, -5.7, .7, .8, shutters=BL); W.door(-5.2, -5.7, .8, 1.6, '#f0a04c', arch=True)
W.tree(6.3, -5.6, 1.1); pt(W, -3.35, -.45, .2, .32, '#3f86a4', fl='#ffd85a'); pt(W, 3.1, -.50, .2, .32, '#3f86a4', fl='#f29eb6')
W.tree(-3.6, -6.4, 1.1); W.tree(3.9, -5.4, 1.1); W.tree(7.9, -3.6, 1.05); W.tree(-7.7, -3.3, 1.1); W.tree(.3, -7.2, 1.2)
W.zone('all', 0); W.orchard(n=6); forest_dry(W, .75, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
