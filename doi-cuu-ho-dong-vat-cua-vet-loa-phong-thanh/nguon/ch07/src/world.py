import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch07', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=7, path='sand', theme_over=dict(ground=['#f2e4c6', '#fbf2de', '#dccfb4'], edge='#ece0c6', density=.05, flowers={}, waterCol=['#3f9cd0', '#6cbce0', '#2c7fba', '#dcf6fc'])); W_init(W)
CR, BL, TE, RE, YE, OR = '#fffaf0', '#2f74ac', '#3a8a94', '#e8604c', '#ffc84a', '#f08a4c'
WY = -.24                                            # mặt nước
W.zone('all', 0); W.water(-60, -5.6, -60, -3.3, y=WY, shore=1.3); W.water(-5.6, 70, -60, 12, y=WY, shore=1.3)
def cot(x, z, h, col='#c89a5e', r=.035): W.cyl((x, W.h(W.x0+x, z)-.02, z), r, h, col, prof='wood', res=.35)
# ── a · bãi thuyền thúng lúc rạng đông
W.zone('a')
xetin(W, -3.55, -1.35)
def thung(x, z, R, tilt, yaw, c, c2, lift=.12):   # thúng đan tre dựng nghiêng: thấy nan đan bên trong, vành sơn màu, vòng cạp, thanh ngang
    a = math.radians(tilt); pr = [(R*q, R*.52*q**3.2) for q in np.linspace(.0, 1, 12)]; nr, nt = len(pr), 44; V_, F_ = [], []; ya = math.radians(yaw); y0 = W.h(W.x0+x, z)+lift
    def tf(X, Y, Z): Y, Z = Y*math.cos(a)-Z*math.sin(a), Y*math.sin(a)+Z*math.cos(a); return (x+X*math.cos(ya)+Z*math.sin(ya), y0+Y, z-X*math.sin(ya)+Z*math.cos(ya))
    for rr, hh in pr: V_ += [tf(rr*math.cos(PI2*k/nt), hh, rr*math.sin(PI2*k/nt)) for k in range(nt)]
    for j in range(nr-1): F_ += [(j*nt+k, j*nt+(k+1) % nt, (j+1)*nt+(k+1) % nt, (j+1)*nt+k) for k in range(nt)]
    lo = tuple(np.array(tf(0, 1, 0))-np.array(tf(0, 0, 0)))
    for bit, cc in ((0, '#f4d294'), (1, '#c98f50')): W.mesh(V_, [F_[j*nt+k] for j in range(nr-3) for k in range(nt) if (j+k//2) % 2 == bit], cc, 'trim', flip_to=lo, bake=False)
    W.mesh(V_, F_[(nr-3)*nt:], c, 'trim', flip_to=lo, bake=False); W.mesh([(p[0], p[1], p[2]-.012) for p in V_], F_, c, 'trim', flip_to=(0, 0, -1), bake=False)
    W.add([cap(tf(R*math.cos(PI2*k/22), R*.54, R*math.sin(PI2*k/22)), tf(R*math.cos(PI2*(k+1)/22), R*.54, R*math.sin(PI2*(k+1)/22)), R*.055) for k in range(22)], c2, 'trim', res=.32); W.add([cap(tf(-R*.93, R*.38, 0), tf(R*.93, R*.38, 0), R*.06)], '#8e6650', 'wood', res=.4)
def raumuong(x, z, s=.5, n=9):   # rau muống biển bò trên cát: lá tròn xanh, hoa tím hồng
    q = [(x+W.rs.uniform(-1, 1)*s, .03+W.rs.uniform(0, .05), z+W.rs.uniform(-.35, .35)*s) for _ in range(n)]; W.add([ell(p, .085, .022, .06, (W.rs.uniform(-25, 35), W.rs.uniform(0, 180), 0)) for p in q], lambda P, n_: mix('#2f8a68', '#86cc78', ss(n_[:, 1]+nz3(P, 9)*.4, -.2, .9)), 'foliage', res=.32); bloom(W, [(p[0], p[1]+.06, p[2]+.03) for p in q[::3]], .05, '#c884e0')
# ba chiếc thúng: một dựng nghiêng khoe lòng nan, một úp, một nằm có mái chèo
thung(-1.35, -2.15, .82, 64, 10, '#2f74ac', '#3c80a6'); cot(-1.35, -2.75, 1.0); W.block(-1.35, -2.25, .82, .45)
basketboat(W, 2.75, -3.25, y=-.04, r=.66, yaw=20); W.block(2.75, -3.2, .7, .5)
W.add([ell((.75, .20, -2.72), 1.02, .30, .36), box((1.62, .42, -2.72), .16, .10, .05, .03, (0, 0, 28)), box((-.12, .40, -2.72), .12, .09, .10, .03, (0, 0, -16))], lambda P, n: np.where((P[:, 1] > .40)[:, None], hexrgb('#ffc84a'), np.where((P[:, 1] > .33)[:, None], hexrgb('#fffaf0'), mix('#215c8c', '#3a88bc', ss(n[:, 1]+n[:, 2]*.4, -.3, 1)))), 'trim', res=.7); W.add([ell((.75, .47, -2.70), .78, .05, .24)], '#2a5f84', 'trim', res=.6); W.block(.75, -2.72, 1.05, .42)   # xuồng gỗ xanh kéo lên bãi
W.add([cyl((1.42, .27, -2.44), (1.42, .27, -2.40), .07, n=12)], '#fffaf0', res=.4); W.add([cyl((1.44, .27, -2.41), (1.44, .27, -2.375), .034, n=10)], '#2c3450', res=.4)
W.add(lathe([(0, .52), (.40, .50), (.60, .36), (.68, .12), (.70, 0), (.66, 0), (0, .02)], (5.75, .0, -.55)), lambda P, n: np.where((np.abs((P[:, 1]*13) % 1-.5) < .22)[:, None], hexrgb('#e8be80'), hexrgb('#cf9c60')), res=.6); W.block(5.75, -.55, .75, .7)
thung(-5.7, -2.35, .68, 62, -14, '#3a8a94', '#ffc84a'); W.block(-5.6, -2.4, .7, .4)
# giàn phơi lưới: cọc tre, lưới xanh võng, phao cam
def gianluoi(x0, x1, z, h, c, n=9):
    [cot(x, z, h+.12) for x in (x0, x1)]; W.add([rod((x0-.12, h, z), (x1+.12, h, z), .024)], '#c89a5e', 'wood', res=.35)
    Q = [(x0+(x1-x0)*i/n, h-.03-(h-.42)*j/6*(1-.10*math.sin(i*1.9))-.05*math.sin(i/n*math.pi)*j/6, z+.05+.05*math.sin(i*2.2+j)) for j in range(7) for i in range(n+1)]; net(W, Q, n+1, 7, c, .009)
    [W.ball((x0+(x1-x0)*i/n, h-.02, z+.06), .05, (OR, YE)[i % 2], res=.3) for i in range(0, n+1, 1)]; W.block((x0+x1)/2, z, (x1-x0)/2+.08, .1)
gianluoi(1.95, 3.35, -2.35, 1.42, '#2f8a9c', 7); gianluoi(-7.6, -6.0, -1.5, 1.35, '#3c80a6')
# chòi nghỉ lợp lá ở mép phải, bảng tên
choi(W, 5.0, -2.75, w=2.2, d=1.5, h=1.45, col='#5aa0b8', floor=.34); W.sign('Bến Thuyền Thúng', (4.72, 1.66, -1.72), 1.42, .30, bg=TE, edge='#24606a')
for k, x in enumerate((4.75, 5.95)): lampL(W, x, 1.60, -1.80, ('#ffb84c', '#f0785c')[k], .22) if 0 else None
wbasket(W, 5.5, -2.35, .17, .2, y=.42); W.add([ell((4.55, .47, -2.5), .26, .10, .18)], '#2f74ac', res=.5)
W.mark('gia', 3.55, .012, -.62); W.clear(2.8, 4.3, -1.2, -.1)
wbasket(W, 2.45, -1.72, .2, .24); W.add([ell((2.45, .24, -1.72), .16, .07, .15)], '#2f8a9c', res=.5); [W.ball((2.45+a, .27, -1.66+b), .05, OR, res=.3) for a, b in ((-.08, .02), (.07, .0))]
[W.add([rods([(x+r*math.cos(t), .02+.03*k, -1.35+r*.7*math.sin(t)) for t in np.linspace(0, 5.9, 9)], .022, m=4) for k, r in enumerate((.2, .17))][k], '#e8c890', res=.3) for x in (-2.35+4.05,) for k in (0, 1)]
fishboat(W, -2.35, -7.2, y=WY-.05, L=2.8, hull='#2f7cb8', band='#f0604c', yaw=-8); fishboat(W, 3.9, -9.6, y=WY-.05, L=2.5, hull='#4aa09c', band='#ffc84a', yaw=12); fishboat(W, -5.2, -8.6, y=WY-.05, L=2.4, hull='#e8a04c', band='#2f7cb8', yaw=5)
basketboat(W, 3.9, -5.0, y=WY-.05, r=.55); basketboat(W, -3.4, -5.1, y=WY-.05, r=.5)
palm(W, -4.9, -2.9, 1.0); palm(W, 7.5, -2.9, 1.0)
for f, x, z in ((saobien, -2.4, 1.18), (vooc, .8, 1.25), (saobien, 2.6, 1.22), (vooc, -4.6, 1.2), (saobien, 4.9, 1.15)): f(W, x, z)
for x, z, s in ((-4.4, 1.0, .55), (-2.95, -.35, .4), (-.6, 1.22, .5), (1.9, 1.24, .45), (4.95, -1.15, .5), (3.6, 1.2, .5), (-5.0, -.55, .5)): raumuong(x, z, s, 10)
for k, (x, z, c) in enumerate(((-2.25, -2.35, '#3c80a6'), (2.95, -1.95, '#2f74ac'))): brl(W, x, z, .19, .44, c)   # thùng nhựa xanh của bến
W.add([ell((.35, .10, -1.72), .34, .12, .22), ell((.12, .16, -1.72), .18, .11, .16)], lambda P, n: mix('#246890', '#58b4d0', ss(np.sin(P[:, 0]*50+P[:, 2]*34)*np.sin(P[:, 1]*60), -.4, .8)), res=.55); [W.ball((a, .19-.06*abs(a-.3), -1.56), .045, OR, res=.3) for a in (.05, .28, .52)]   # đống lưới xanh
for x, z, s in ((-5.2, 1.3, .3), (4.4, 1.35, .28), (-1.0, 1.42, .22), (6.2, .95+.4, .3)): coto(W, x, z, s, '#5cae6a', '#cbe88a', 12)
dacum(W, -7.3, -3.0, .55, '#c4c0cc'); W.bunting(-6.0, 0, 0, 0) if 0 else None
# ── b · boong tàu gỗ giữa biển
W.zone('b'); DY = .14; X0, X1 = -4.9, 4.55
W.pier(-6.9, X0+.02, .0, .92, y=.10, posts=False); [W.cyl((x, -.9, z), .06, 1.35, '#a07c60', prof='wood', res=.4) for x in (-6.75, -5.35) for z in (.0, .95)]   # cầu ván từ bãi lên tàu
W.mesh([(X0, DY, 1.12), (X1, DY, 1.12), (X1+.65, DY, .55), (X1+.65, DY, -.75), (X1, DY, -1.22), (X0, DY, -1.22)], [(0, 1, 2, 3, 4, 5)], '#ffffff', 'wood', 'deck', flip_to=(0, 1, 0)); W.deck(X0, X1+.65, -1.25, 1.15, DY); W.clear(X0, X1+.7, -1.3, 1.2)
# vỏ tàu: thân xanh, viền đỏ, mạn sau cao, mạn trước thấp để nhìn vào boong, mũi cong
hull = lambda P, n: mix(np.where((P[:, 1] < -.06)[:, None], hexrgb('#b8483c'), hexrgb(BL)), '#4f9ccc', ss(n[:, 1]+n[:, 2]*.4, .2, 1)*.35)
def man(pts, y0, y1, th, prof='trim'):
    for (ax, az), (bx, bz) in zip(pts[:-1], pts[1:]): L = math.hypot(bx-ax, bz-az); W.box(((ax+bx)/2, (y0+y1)/2, (az+bz)/2), (L+.04, y1-y0, th), BL, prof, rot=(0, -math.degrees(math.atan2(bz-az, bx-ax)), 0))
BK = [(X0, -1.28), (X1, -1.28), (X1+.80, -.80)]; FR = [(X0, 1.18), (X1, 1.18), (X1+.80, .62)]
man(BK, -.5, .50, .10); man(FR, -.5, .16, .10)
def vien(pts, y, th, c, r=.10): [W.box(((a[0]+b[0])/2, y, (a[1]+b[1])/2), (math.hypot(b[0]-a[0], b[1]-a[1])+.08, th, r), c, 'trim', rot=(0, -math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])), 0)) for a, b in zip(pts[:-1], pts[1:])]
vien(BK, .53, .07, RE, .17); vien(BK, .30, .05, YE, .13); vien(FR, .18, .05, RE, .15)
W.block(-.17, -1.28, 4.75, .10); W.block(X1+.42, -1.1, .4, .12)
W.add([cap((X1+.70, -.3, -.62), (X1+1.02, .62, -.95), .10, .08), cap((X1+1.02, .62, -.95), (X1+1.25, 1.12, -1.02), .08, .055)], RE, 'trim', res=.6); W.ball((X1+1.27, 1.18, -1.03), .085, YE, res=.4)   # mũi tàu cong lên phía sau lối đi
# buồng lái nhỏ
KX = -3.72
W.box((KX, .86, -.98+.10), (1.35, 1.44, .52), '#fff2d8', 'architecture', 'clapboard'); W.box((KX, 1.64, -.84), (1.70, .10, .95), RE, 'roof'); W.box((KX, 1.71, -.84), (1.55, .05, .80), '#f49a80', 'roof'); W.block(KX, -.86, .74, .36)
W.box((KX-.28, 1.08, -.615), (.56, .44, .03), BL, 'trim'); W.box((KX-.28, 1.08, -.605), (.46, .34, .03), '#bfeaf6', 'trim'); W.box((KX+.36, .72, -.615), (.42, 1.10, .03), TE, 'trim'); W.add([cyl((KX+.36, 1.0, -.605), (KX+.36, 1.0, -.585), .10, n=16)], '#bfeaf6', 'trim', res=.5); W.ball((KX+.22, .66, -.58), .025, YE, res=.3)
lifering(W, KX-.28, .58, -.59, .17); W.cyl((KX+.55, 1.70, -.95), .028, 1.15, '#fff6e4', prof='trim', res=.35); W.add(extr([(0, 0), (.50, .13), (0, .28)], .014, (KX+.58, 2.50, -.95)), RE, 'trim', res=.4); W.add([rods([(KX+.55, 2.8, -.95), (-1.0, 1.8, -1.22), (X1+1.2, 1.15, -1.03)], .008, m=3)][0], '#5a6c84', res=.3)
for k, x in enumerate(np.linspace(-2.6, 4.9, 11)): t = (x+3.17)/(X1+1.2+3.17); yy = 2.8+(1.15-2.8)*t-.55*math.sin(t*math.pi)*.55; W.add(extr([(-.10, 0), (.10, 0), (0, -.20)], .01, (float(x), yy, -1.10)), (RE, YE, '#4ab0c8', '#fffaf0')[k % 4], res=.35)
W.add([rods([(KX+.55+(X1+1.2-KX-.55)*t, 2.8-1.65*t-.30*math.sin(t*math.pi), -1.10) for t in np.linspace(0, 1, 12)], .009, m=3)][0], '#fff6e4', res=.3)
basketboat(W, KX, -.86, y=1.74, r=.52) ; wbasket(W, -2.72, -.98, .17, .2, y=DY); W.crate(-2.32, -.98, .30, y=DY, col='#d8ac74') if 0 else W.box((-2.28, DY+.13, -1.0), (.34, .26, .28), '#d8ac74', 'wood')
W.add(rods([(3.75+.19*math.cos(t), DY+.03+.004*t, -.98+.15*math.sin(t)) for t in np.linspace(0, 15, 22)], .022, m=4), '#f0d8a0', res=.3); buoy(W, 4.55, -.88, y=DY, s=.55); W.block(4.55, -.88, .14); W.block(3.75, -1.0, .2)
W.sign('Ngồi trong mạn nhé!', (1.30, .40-.06, -1.215), 1.25, .22, bg='#fff4dc', fg='#c8483a', edge='#ffc84a')
lifering(W, 2.75, .34, -1.20, .15); lifering(W, -.75, .34, -1.20, .15, OR)
# ba phao cờ trên mặt biển để đếm, thuyền xa, bán đảo Sơn Trà xa
PH = (-1.40, .35, 2.10)
for x, c in zip(PH, (YE, OR, RE)): W.add(lathe(curve([(0, 0), (.13, .02), (.17, .12), (.13, .24), (.05, .30), (0, .31)], 3), (x, WY-.05, -4.35)), c, 'trim', res=.4); W.cyl((x, WY+.22, -4.35), .014, .52, '#fffaf0', prof='trim', res=.3); W.add(extr([(0, 0), (.24, .07), (0, .15)], .012, (x+.01, WY+.58, -4.35)), c, 'trim', res=.4)
fishboat(W, -4.6, -10.5, y=WY-.05, L=2.7, hull='#4aa09c', band='#ffc84a', yaw=10); fishboat(W, 5.4, -13.5, y=WY-.05, L=2.8, hull='#e8a04c', band='#2f7cb8', yaw=-10)
def sontra(x, z, s, c0='#5fae94', c1='#a4d8a4', hz='#9cc8d8'):   # núi xanh nhô ra biển
    zs, W.zn = W.zn, 'all'; X_ = W.x0+x; x0, W.x0 = W.x0, 0; W.add([ell((X_+a*s, WY-.3, z+q*s), rx*s, ry*s, 1.6*s) for a, rx, ry, q in ((0, 3.4, 1.55, 0), (2.7, 2.6, 1.05, .3), (-2.9, 2.6, .85, .4), (5.0, 1.9, .5, .5))], lambda P, n: mix(mix(c0, c1, ss(n[:, 1]+nz3(P, .7)*.6, -.2, .9)), hz, .42), 'distant', res=.7, bake=False); W.x0 = x0; W.zn = zs
sontra(6.0, -34, 1.7); sontra(-17.5, -30, 1.9)
def song(xs, zs_, y=WY+.02):   # gợn sóng trắng nhỏ trên mặt biển
    V_, F_ = [], []
    for x, z, L in zip(xs, zs_, [W.rs.uniform(.35, .9) for _ in xs]):
        b = len(V_); T_ = np.linspace(-1, 1, 7); V_ += [(x+t*L/2, y, z+.05*t*t+.03*(1-t*t)) for t in T_]+[(x+t*L/2, y, z+.05*t*t-.03*(1-t*t)) for t in T_]; F_ += [(b+i, b+i+1, b+8+i, b+7+i) for i in range(6)]
    W.mesh(V_, F_, '#f4fdff', 'distant', flip_to=(0, 1, 0), bake=False)
r = W.rs; xs = [r.uniform(-6.5, 19) for _ in range(46)]; song(xs, [r.uniform(-9.5, -2.0) if x < 7 else r.uniform(-9.5, -4.6) for x in xs])
# ── c · đường băng trên cầu nổi
W.zone('c'); CX0, CX1 = -7.3, 14.0
W.mesh([(CX0, DY, 1.12), (CX1, DY, 1.12), (CX1, DY, -.92), (CX0, DY, -.92)], [(0, 1, 2, 3)], '#ffffff', 'wood', 'deck', flip_to=(0, 1, 0)); W.deck(CX0, CX1, -.95, 1.15, DY); W.box(((CX0+CX1)/2, DY-.07, -.94), (CX1-CX0, .13, .09), '#fff0d0', 'trim'); W.box(((CX0+CX1)/2, DY-.07, 1.14), (CX1-CX0, .13, .09), '#fff0d0', 'trim')
W.add([cyl((float(x), WY-.02, -.92), (float(x), WY-.02, -1.02), .19, n=14) for x in np.arange(-6.6, 8, 1.1)], '#2f74ac', 'trim', res=.5); W.add([cyl((float(x), WY-.02, 1.05), (float(x), WY-.02, 1.22), .19, n=14) for x in np.arange(-6.6, 8, 1.1)], '#2f74ac', 'trim', res=.5)
W.block(3.3, -.98, 10.6, .06)
ZF = -2.45; W.mark('be', 0, WY, ZF)
# cánh buồm lớn làm phông, treo giữa hai cột trên bè
ZS = -5.0
def buom(P, n): X = P[:, 0]-W.x0*1; y = P[:, 1]; c = mix('#fffdf4', '#cfeef4', ss(-y, -2.6, .2)); k = np.abs((X*1.55) % 1-.5); c = mix(c, '#a4d8e4', ss(k, .455, .485)*.75); return mix(c, '#f4806a', np.maximum(ss(-(3.02+.30*np.sin(X*.5+.9)-.02-y), -.16, -.13), ss(-y, -.20, -.17)))
nx, ny = 25, 9; V_ = [(-2.95+5.9*i/(nx-1), .02+(3.02+.30*math.sin((-2.95+5.9*i/(nx-1)+W.x0*0)*.5+.9)-.02)*j/(ny-1), ZS-.42*math.sin(math.pi*i/(nx-1))*math.sin(math.pi*(.15+.8*j/(ny-1)))) for j in range(ny) for i in range(nx)]
def buom(P, n):
    X = P[:, 0]-12.5; y = P[:, 1]; top = 3.02+.30*np.sin(X*.5+.9); c = mix('#dcf4fa', '#fffdf6', ss(y, .1, 2.3)); return c
W.mesh(V_, [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)], buom, 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True)
bz = lambda X, y: ZS-.42*math.sin(math.pi*(X+2.95)/5.9)*math.sin(math.pi*(.15+.8*np.clip((y-.02)/(3.0+.30*math.sin(X*.5+.9)), 0, 1)))+.025
def dai(f0, f1, col, n=24): X_ = np.linspace(-2.95, 2.95, n+1); V_ = [(float(x), f(x), bz(x, f(x))) for f in (f0, f1) for x in X_]; W.mesh(V_, [(i, i+1, n+2+i, n+1+i) for i in range(n)], col, 'trim', flip_to=(0, 0, 1), bake=False)
tp = lambda x: 3.02+.30*math.sin(x*.5+.9)
dai(lambda x: .02, lambda x: .17, '#f0705c'); dai(lambda x: tp(x)-.20, lambda x: tp(x)-.02, '#f0705c'); dai(lambda x: tp(x)-.30, lambda x: tp(x)-.25, '#ffc84a')
for X in (-1.95, -.98, 0, .98, 1.95): yy = np.linspace(.18, tp(X)-.3, 9); W.mesh([(X+q*.016, float(y), bz(X, y)+.004) for y in yy for q in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(8)], '#9ccfe0', 'trim', flip_to=(0, 0, 1), bake=False)
# sơn trên cầu nổi: vạch trắng, mũi tên, đèn đường băng
for x in np.arange(-6.6, 7.6, 1.0): W.box((float(x), DY+.006, .12), (.52, .012, .07), '#fffaf0', 'trim')
for x in np.arange(-6.5, 8, .65): W.add([cyl((float(x), DY, -.80), (float(x), DY+.05, -.80), .045, n=8)], '#3c5a78', res=.4); W.ball((float(x), DY+.075, -.80), .042, (YE, '#5ad0e8')[int(round((x+6.5)/.65)) % 2], res=.32)
for s in (-1, 1): W.cyl((s*3.05, WY-.2, ZS-.02), .06, 3.75 if s > 0 else 3.0, '#a8744c', prof='wood', res=.45); W.ball((s*3.05, 3.56 if s > 0 else 2.80, ZS-.02), .09, YE, res=.4)
W.box((0, -.08, ZS-.05), (6.7, .16, .7), '#c8925c', 'wood', 'planks') ; [W.add([cyl((x, WY, ZS+.32), (x, WY, ZS+.38), .15, n=12)], TE, 'trim', res=.5) for x in np.arange(-3.0, 3.2, 1.2)]
# vạch đo quãng: cột cờ dọc mép sau, ống gió, chòi đài quan sát
for k, x in enumerate((-4.4, 4.2)): buoy(W, x, -3.9, y=WY-.05, s=1.05, c0=(YE, RE)[k])
wx, wz = -4.15, -.78; W.cyl((wx, DY, wz), .035, 2.05, '#fffaf0', prof='trim', res=.4); W.block(wx, wz, .12); W.add([cap((wx+.04+.20*k, 2.10-.035*k, wz), (wx+.04+.20*(k+1), 2.10-.035*(k+1), wz), .15-.017*k, .15-.017*(k+1)) for k in range(5)], lambda P, n: np.where((((P[:, 0]-W.x0*0-(12.5+wx))/.2 % 2) < 1)[:, None], hexrgb(RE), hexrgb('#fffaf0')), 'trim', res=.5)
TX, TZ = 5.35, -2.1   # đài chỉ huy bé xíu trên phao
W.add([cyl((TX, WY-.05, TZ), (TX, .16, TZ), .95, n=22)], TE, 'trim', res=.7); W.add([cyl((TX, .16, TZ), (TX, 1.30, TZ), .42, .34, n=18)], lambda P, n: np.where((((P[:, 1]+.1)*2.4 % 2) < 1)[:, None], hexrgb('#fffaf0'), hexrgb(RE)), 'trim', res=.6); W.add([cyl((TX, 1.30, TZ), (TX, 1.38, TZ), .62, n=18)], BL, 'trim', res=.6); W.add([cyl((TX, 1.38, TZ), (TX, 1.78, TZ), .44, .50, n=16)], '#bfeaf6', 'trim', res=.6); W.add([cyl((TX, 1.78, TZ), (TX, 2.05, TZ), .66, .06, n=18)], OR, 'trim', res=.6); W.ball((TX, 2.12, TZ), .07, YE, res=.4); [W.cyl((TX+.47*math.cos(a), 1.36, TZ+.47*math.sin(a)), .02, .44, '#fffaf0', prof='trim', res=.3) for a in np.linspace(0, PI2, 7)[:-1]]
W.sign('Đường Băng Cá Chuồn', (3.95, 1.08, -.72), 1.6, .34, bg=TE, edge='#24606a', post=True); W.mark('nhom', -2.85, DY, -.42)
for x, c in ((-5.6, YE), (6.3, OR)): W.add([cyl((x, DY, -.72), (x, DY+.42, -.72), .17, n=14)], c, 'trim', res=.5); W.add([cyl((x, DY+.15, -.72), (x, DY+.26, -.72), .175, n=14)], '#fffaf0', 'trim', res=.5); W.block(x, -.72, .2)
fishboat(W, -6.4, -11.0, y=WY-.05, L=2.7, hull='#2f7cb8', band='#f0604c', yaw=-6); fishboat(W, 7.2, -10.0, y=WY-.05, L=2.5, hull='#4aa09c', band='#ffc84a', yaw=10); basketboat(W, -4.9, -5.6, y=WY-.05, r=.6); basketboat(W, 7.4, -4.4, y=WY-.05, r=.62)
sontra(-7.5, -36, 1.6); sontra(13, -33, 1.8)
# ── chung
W.zone('all', 0); palm(W, -20.8, -1.9, 1.05); palm(W, -22.4, -.4, 1.0); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
