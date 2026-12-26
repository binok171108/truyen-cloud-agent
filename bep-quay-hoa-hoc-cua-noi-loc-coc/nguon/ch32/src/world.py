import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch32', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=32, path='sand', theme_over=dict(beach=1)); W_init(W)
CR, BL, TE, CO, YE, PK, MI, LA = '#fffaf0', '#3c80a6', '#458a88', '#f0846c', '#f2b84c', '#f29eb6', '#cdeee4', '#a890d8'
W.zone('all', 0); W.water(-60, 60, -86, -6.6, y=-.2, shore=1.6); W.water(-8.4, -2.5, -86, -1.85, y=-.14, shore=.95)
r = random.Random(32)
RONG = lambda c0='#7a3450', c1='#e07c94': (lambda P, n: mix(c0, c1, ss(nz3(P*np.array([3, 1, 3]), 6)*.6+n[:, 1]*.3, -.5, .7)))
def soi(x, y, z, L, w=.05, k=5, c=RONG(), a=0):   # một sợi rong buông: dải mảnh lượn, hai mặt
    V_, F_ = [], []
    for i in range(k+1): t = i/k; q = .035*math.sin(t*7+a); ww = w*(1-.55*t); V_ += [(x+q-ww/2, y-L*t, z+.02*math.sin(a+t*5)), (x+q+ww/2, y-L*t, z+.02*math.cos(a+t*4))]
    for i in range(k): F_.append((2*i, 2*i+1, 2*i+3, 2*i+2))
    return V_, F_
def gianrong(x, z, w=1.7, h=1.25, n=17, c=RONG()):   # giàn tre phơi rong
    W.add([cap((x+s*w/2+q*.22, 0, z+q*.05), (x+s*w/2-q*.03, h+.1, z), .024) for s in (-1, 1) for q in (-1, 1)]+[cap((x-w/2-.12, h, z), (x+w/2+.12, h, z), .024)], '#c8a05c', 'wood', res=.28); V_, F_ = [], []
    for i in range(n):
        v, f = soi(x-w/2+.1+(w-.2)*i/(n-1), h-.01, z+(.03 if i % 2 else -.03), r.uniform(.5, .82), .085, 5, a=r.uniform(0, 6)); o = len(V_); V_ += v; F_ += [tuple(o+q for q in g) for g in f]
    W._two(V_, F_, c); W.block(x, z, w/2+.15, .16)
def bong(pts, cols, r0=.15): [W.add(ell((x, y, z), q, q*1.12, q), lambda P, n, c=c: mix(c, '#ffffff', ss(n[:, 0]*-.4+n[:, 1]*.6+n[:, 2]*.5, .72, .98)*.75), res=.36, bake=False) for (x, y, z), q, c in ((p, r0*r.uniform(.82, 1.2), cols[i % len(cols)]) for i, p in enumerate(pts))]
def thung(x, z, c, c2, s=.36): y = W._floor(x, z); W.box((x, y+s/2, z), (s, s, s), c, r=.02); W.box((x, y+s/2, z+s/2+.004), (.07, s, .01), c2, 'trim'); W.box((x, y+s+.004, z), (s+.02, .02, .07), c2, 'trim'); W.box((x, y+s+.004, z), (.07, .022, s+.02), c2, 'trim'); W.add([ell((x+q*.07, y+s+.05, z+.02), .07, .045, .035, (0, 0, q*25)) for q in (-1, 1)], c2, res=.4)
# ── a · vườn tiệc sinh nhật cạnh biển: bếp mái ngói lam bên trái, bàn tiệc dưới vòm bóng bay ngoài trời
W.zone('a'); W.paving(-5.1, 4.2, -3.15, -.1, 'tiles', '#fbeedd')
W.room(-3.25, -1.15, w=3.0, d=2.0, h=2.15, wall=('clapboard', '#fff2c8'), floor=('floortile', '#e8f4f0'), roof=('curvedtile', '#6fb0c8'), rtype='gable', rh=3.3, back_window=[(-.55, 1.42, .95, .78)], side=.6, posts=CR, beam='#f0a08c', ); ZB = -3.15+.04
YC = counter(W, -3.62, -2.84, w=1.75, h=.74, col='#5fb0a8', doors=4, d=.46); tilewall(W, -3.62, .94, ZB, 1.75, .28, '#ffffff', '#ffc8b8'); fridge(W, -2.28, -2.74, '#f6a898', h=1.6, w=.72, d=.56); W.curtain(-3.8, 1.42, ZB, .95, .78, '#7cc4d0')
jars(W, -4.15, YC, -2.98); bowl(W, -3.3, YC, -2.8, .13, BL, '#ffd84a'); vz(W, -2.95, YC, -2.95, '#5a9cb4', PK, 1.0); board(W, -3.75, YC, -2.72, .4, .24, -6); W.wallshelf(-2.82, 1.42, ZB, .5, 'jars'); W.clock(-2.85, 1.86, ZB, .13, CO); lampL(W, -3.4, 1.7, -1.7, YE, .36); W.picture(-4.5, 1.45, ZB, .32, .36, 'boat')
stool(W, -4.35, -1.75, CO, .34); hangpot(W, -4.2, 1.7, -1.05, PK); hangpot(W, -2.3, 1.7, -1.05, '#ffd85a'); rug2(W, -3.3, -1.55, 1.9, .5, '#7cc4d0', '#fff2dc', '#f0a08c')
W.sign('Bếp nhà Doozie', (-3.25, 2.36, -.93), 1.75, .3, bg='#3f8ca8', edge='#2f6c88')
# vách hoa + vòm bóng bay sau bàn tiệc
lattice(W, -1.2, 1.9, .12, 1.95, -2.55, '#fffaf0', .32); W.block(.35, -2.55, 1.6, .1); climb(W, [(-1.2, .3, -2.5), (-1.15, .8, -2.5), (-1.2, 1.35, -2.5), (-1.0, 1.85, -2.5), (-.5, 2.0, -2.5), (0, 1.98, -2.5)], .17, '#f07aa8'); climb(W, [(1.9, .3, -2.5), (1.85, .85, -2.5), (1.9, 1.4, -2.5), (1.7, 1.9, -2.5), (1.2, 2.02, -2.5), (.6, 1.98, -2.5)], .17, '#ffd85a')
bong([(.35+1.78*math.cos(t), .15+2.05*math.sin(t), -1.98+.06*math.sin(t*9)) for t in np.linspace(.02, math.pi-.02, 25)], (CO, YE, '#7cc4e0', PK, CR, '#6cbca8'), .155); W.block(-1.42, -1.98, .16, .15); W.block(2.12, -1.98, .16, .15)
W.sign('Mừng sinh nhật Cún Bơ', (.35, 1.34, -2.36), 1.95, .32, bg='#3a76a6', edge='#2a5a88')
[W.add([ell((x, 1.5-.32, -2.42), .001, .001, .001)], CR, res=.3) for x in ()]
W.table(.35, -1.0, 2.5, .74, .52, col='#fff4e0', leg='#4a94b0', id='ban')
for k in range(12): W.add(extr([(-.105, 0), (.105, 0), (.07, -.10), (0, -.15), (-.07, -.10)], .012, (-.80+.209*k, .50, -.615)), (CO, CR, '#5aa8c8')[k % 3], 'trim', res=.4)   # viền khăn bàn hình vỏ sò
for x, c in ((-.72, '#5aa8c8'), (1.42, CO)): stool(W, x, -1.72, c, .36)
bowl(W, 1.32, .52, -1.2, .13, BL, '#f0604c'); vz(W, -.72, .52, -1.2, '#5a9cb4', PK, 1.05); [W.add([cyl((x, .52, -1.22), (x, .62, -1.22), .035, .042)], c, res=.45) for x, c in ((-.45, CO), (-.35, '#5aa8c8'))]
W.mark('gia', 2.85, .012, -.78); W.clear(2.2, 3.5, -1.2, -.2)
W.table(4.35, -1.75, 1.15, .6, .46, col='#f0cfa0', leg='#4a94b0'); 
def thungb(x, y, z, c, c2, s): W.box((x, y+s/2, z), (s, s, s), c, r=.02); W.box((x, y+s/2, z+s/2+.004), (.07, s, .01), c2, 'trim'); W.box((x, y+s+.004, z), (s+.02, .02, .07), c2, 'trim'); W.add([ell((x+q*.06, y+s+.045, z+.02), .06, .04, .03, (0, 0, q*25)) for q in (-1, 1)], c2, res=.4)
thungb(4.05, .46, -1.75, '#7cc4e0', CR, .34); thungb(4.48, .46, -1.8, YE, CO, .4); thungb(4.8, .46, -1.65, PK, BL, .24); thung(3.72, -1.45, '#6cbca8', YE, .32); W.block(3.72, -1.45, .2)
for x, z, h, c in ((5.15, -1.4, 1.65, CO), (5.35, -1.55, 1.9, '#5aa8c8'), (4.98, -1.6, 1.85, YE)): bong([(x, h, z)], (c,), .19); W.add([cap((5.15, .05, -1.45), (x, h-.2, z), .006)], CR, res=.2)
W.box((5.15, .08, -1.45), (.2, .16, .2), BL, 'trim'); W.block(5.15, -1.45, .15)
W.bunting((-1.75, 2.12, -1.0), (-1.2, 2.2, -1.95), 3, .08) if False else None; W.bunting((2.25, 1.75, -1.95), (5.8, 2.2, -2.3), 10, .22); W.cyl((5.8, 0, -2.3), .035, 2.3, CR, prof='trim', res=.3)
pt(W, -5.05, -.8, .2, .32, BL, fl=PK); pt(W, -1.62, -.95, .18, .28, '#e08a64', fl='#ffd85a'); pt(W, 2.2, -1.75, .17, .28, '#4a88a6', fl=PK) if False else None
W.fence(-7.0, -2.2, -5.3, -2.2, 'picket'); W.fence(5.6, -2.6, 7.2, -2.6, 'picket'); palm(W, -6.2, -3.3, 1.1); palm(W, 2.75, -3.8, 1.15); palm(W, 6.6, -3.4, 1.0); shr(W, -5.8, -1.2, .4, fl=PK); shr(W, 6.25, -1.4, .42, fl='#ffd85a'); W.bench(-6.4, -1.2, 1.0, '#4a90b0')
W.house(-7.2, -5.2, w=2.6, d=2.2, wh=2.0, rh=3.3, wall=('clapboard', '#cfe8f0'), roof=('tiles', '#ec8a74')); W.window(-7.2, 1.25, -5.2, .7, .8, shutters=CO)
sailship(W, 1.2, -15, -.25, 1.1, '#8a5a50', '#fff6e2', 12); fishboat(W, 5.6, -10.5, -.22, 2.5, '#3f86b8', '#e8604c', -10); fishboat(W, -1.7, -10.0, -.22, 2.3, '#4aa08c', '#f2b43c', 10)
# ── b · bãi rong của cô Rong Rêu: chòi lợp bằng thuyền úp, giàn phơi, mép nước nông
W.zone('b'); W.paving(-1.9, 7.0, -3.6, -.08, 'sand', '#fdeccb', .008); W.paving(-7.4, -1.9, -.62, -.08, 'sand', '#fdeccb', .008); W.clear(-8.5, 7.2, -4.6, 0)
HX = 1.55
W.room(HX, -.42, w=4.5, d=2.5, h=2.08, wall=('clapboard', '#cfeee6'), floor=('deck', '#fff6e4'), rtype='none', back_window=[(-1.2, 1.35, .85, .7), (.45, 1.35, .85, .7)], side=.3, posts='#f4ddb0', beam='#4a94b0'); ZN = -2.92+.04
def thuyenup(x, z, y, L, D, H):   # thân thuyền úp làm mái: ván sọc, mép đỏ, mắt thuyền
    nu, nv = 30, 15; V_, F_ = [], []
    for j in range(nv):
        v = math.pi*j/(nv-1)
        for i in range(nu): u = -1+2*i/(nu-1); w = max(.0, 1-abs(u)**3.4)**.62; V_.append((x+u*L/2, y-.16*u*u*0+H*math.sin(v)**.75*(w**.55)*(1-.12*u*u)-.10*(1-w), z+D/2*math.cos(v)*w))
    for j in range(nv-1): F_ += [(j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i) for i in range(nu-1)]
    def col(P, n): t = (P[:, 1]-y)/H; b = np.where((np.floor(t*7) % 2 == 0)[:, None], hexrgb('#4f9cbc'), hexrgb('#66b0cc')); return np.where((t < .15)[:, None], hexrgb('#f0846c'), np.where((t < .29)[:, None], hexrgb('#fff6e4'), b))
    W.mesh(V_, F_, col, 'roofo', smooth_=True, flip_to=None); W.mesh([(a, b-.03, c) for a, b, c in V_], [tuple(reversed(f)) for f in F_], '#e8c898', 'roofo', smooth_=True)
    top = lambda u: y+H*((1-abs(u)**3.4)**.62)**.55*(1-.12*u*u)-.10*(1-(1-abs(u)**3.4)**.62); us = np.linspace(-.93, .93, 13)
    W.add([cap((x+L/2*a, top(a)+.01, z), (x+L/2*b, top(b)+.01, z), .045) for a, b in zip(us, us[1:])], '#fff6e4', 'trim', res=.3)
thuyenup(HX, -1.55, 2.12, 5.7, 3.1, .98)
for s in (-1, 1): W.add([ell((HX+s*2.05, 2.5, -.12), .19, .12, .05)], CR, 'trim', res=.6); W.add([ell((HX+s*2.05, 2.5, -.075), .085, .085, .04)], '#33404f', 'trim', res=.5)
W.sign('Bãi rong cô Rong Rêu', (HX, 2.30, .12), 2.2, .32, bg='#3f8ca8', edge='#2f6c88')
W.table(.75, -1.02, 2.6, .86, .54, col='#f0cfa0', leg='#4a94b0', id='banthu')
for k, (t, c, e) in enumerate((('Không trái', '#e8849c', '#b85a74'), ('Dứa tươi', '#e8849c', '#b85a74'), ('Dứa hộp', '#e8849c', '#b85a74'), ('Dứa tươi', '#3f9c94', '#2c746e'))): W.sign(t, (.62+(-.66+.44*k), .40, -.50), .40, .155, bg=c, edge=e)
W.sign('Nước gelatin', (.62-.22, .19, -.50), 1.28, .155, bg='#e8849c', edge='#b85a74'); W.sign('Rau câu', (.62+.66, .19, -.50), .40, .155, bg='#3f9c94', edge='#2c746e')
YB = counter(W, .2, -2.62, w=1.5, h=.72, col='#5fa8bc', doors=3, d=.44, sink=False); W.curtain(.35, 1.35, ZN, .85, .7, YE); W.curtain(2.0, 1.35, ZN, .85, .7, YE); potrail(W, .85, 1.5, 1.86, ZN, 'lsl'); jars(W, -.2, YB, -2.74, (CR, '#c86a84', '#8cc26c', '#ffd84a')); bowl(W, .55, YB, -2.6, .13, TE, '#c86a84')
W.shelf(3.32, -2.7, .72, 1.6, .28, 4, fill='mix', col='#e8c898'); W.picture(1.18, 1.32, ZN, .3, .34, 'sea'); cone_hat(W, 2.62, 1.72, ZN+.02, .17); cone_hat(W, 2.62, 1.30, ZN+.02, .15); lampL(W, .1, 1.62, -1.5, CO, .34); lampL(W, 1.5, 1.62, -1.5, YE, .34); W.clock(-.35, 1.78, ZN, .12, CO)
# bếp nấu rong: lò tròn, nồi to, dây chắn
LX, LZ = 2.92, -1.75
W.add(lathe(curve([(.34, 0), (.41, .13), (.42, .29), (.44, .36), (.3, .36), (0, .33)], 2), (LX, .05, LZ), n=22), lambda P, n: mix('#d87c5c', '#f8b894', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .9)), res=.7); W.add([ell((LX, .19, LZ+.40), .12, .085, .04)], '#7a4440', res=.5); W.add([ell((LX+q*.045, .17, LZ+.43), .035, .05+.02*(q == 0), .02) for q in (-1, 0, 1)], '#ffc84c', 'glow', res=.35, bake=False)
W.add(lathe(curve([(.27, 0), (.35, .10), (.35, .32), (.38, .36), (.33, .36), (.31, .28), (0, .27)], 2), (LX, .41, LZ), n=24), STEEL, res=.75); W.add([cyl((LX, .69, LZ), (LX, .70, LZ), .31, n=22)], lambda P, n: mix('#a8d0b8', '#d4ecd0', ss(nz3(P, 12), -.3, .5)), res=.8); W.add([cap((LX+.05, .72, LZ), (LX+.30, 1.12, LZ-.06), .018)], '#c8925c', res=.35); W.block(LX, LZ, .44); W.mark('noirong', LX, .72, LZ)
W.add([ring((LX+s*.39, .66, LZ), .06, .016, axis='z', n=12) for s in (-1, 1)], STEEL, res=.4)
for x in (2.32, 3.55): W.cyl((x, .05, -1.05), .03, .52, CR, prof='trim', res=.3); W.ball((x, .60, -1.05), .045, CO, res=.3)
W.add([cap((2.32+1.23*i/6, .50-.09*math.sin(math.pi*i/6), -1.05), (2.32+1.23*(i+1)/6, .50-.09*math.sin(math.pi*(i+1)/6), -1.05), .014) for i in range(6)], CO, res=.25); W.block(2.93, -1.05, .62, .05)
gianrong(4.95, -1.35, 1.7); gianrong(6.0, -2.5, 1.9, 1.3); gianrong(4.4, -3.2, 1.5, 1.3); gianrong(-1.25, -3.6, 1.0, 1.2, 10) if False else None
for x, z, w_, d_ in ((6.3, -.5, 1.1, .5), (6.6, -1.3, .9, .5)):   # chiếu tre phơi rong
    W.mesh([(x-w_/2, .03, z+d_/2), (x+w_/2, .03, z+d_/2), (x+w_/2, .03, z-d_/2), (x-w_/2, .03, z-d_/2)], [(0, 1, 2, 3)], '#f6dca4', 'wood', 'bamboo', flip_to=(0, 1, 0)); W.add([ell((x+w_*q*.27, .05, z+.04*q), w_*.13, .035, d_*.32, (0, 20*q, 0)) for q in (-1, 0, 1)], RONG(), res=.4, bake=False); W.block(x, z, w_/2, d_/2)
W.sign('Rong phơi khô', (5.0, .60, -.72), .98, .24, post=True, bg='#c86a84', edge='#944a60')
basketboat(W, -5.6, -3.2, -.14, .55); fishboat(W, -4.0, -5.0, -.18, 2.4, '#4aa08c', '#f2b43c', 10); fishboat(W, -7.0, -7.4, -.18, 2.5, '#e07a5c', '#3f86b8', 14); fishboat(W, 4.8, -9.8, -.2, 2.5, '#3f86b8', '#e8604c', -8); buoy(W, -3.2, -3.5, -.14, .75); buoy(W, -6.4, -2.55, -.14, .7, BL)
def bui(x, z, s=1.0, y=-.16, c=RONG('#8a3a58', '#f08ca0')):   # bụi rong mọc ở mép nước
    V_, F_ = [], []
    for k in range(8):
        a = k*math.pi/4+r.random(); v, f = soi(0, 0, 0, .30*s, .055*s, 4, a=k); o = len(V_); V_ += [(x+vx+math.cos(a)*(-vy)*.75, y-vy*.55, z+math.sin(a)*(-vy)*.6+vz_) for vx, vy, vz_ in v]; F_ += [tuple(o+q for q in g) for g in f]
    W._two(V_, F_, c)
for x, z, s in ((-5.0, -1.9, 1.1), (-5.7, -2.3, 1.0), (-4.6, -2.7, 1.1), (-3.4, -2.9, 1.0), (-6.6, -1.9, .9), (-2.6, -2.55, .9)): bui(x, z, s)
W.rock(-6.5, -1.35, .3, '#d8d4c8'); W.rock(-7.2, -1.7, .4, '#e4dccc'); W.rock(-2.0, -2.3, .24, '#d8d4c8'); basketboat(W, -6.3, -.35, 0, .48, 62, 16, .42); W.block(-6.3, -.35, .45, .22)
for x, z, c in ((-5.2, -.45, '#f6b0a0'), (-4.4, -.3, '#fff0dc'), (3.6, -.25, '#f8d0b8'), (-1.7, -.9, '#fff0dc')): W.add([ell((x, .02, z), .055, .028, .045)], c, res=.35)
palm(W, 7.3, -2.9, 1.05); palm(W, -7.6, -.95, 1.1) if False else None; palm(W, 4.2, -4.3, 1.1); pt(W, -1.05, -.35, .17, .26, '#4a88a6', fl='#ffd85a') if False else None; wbasket(W, 3.95, -1.75, .22, .24, '#d8a868', '#c86a84'); W.block(3.95, -1.75, .22)
# ── c · bãi cát có hai khối thạch khổng lồ, quả dứa khổng lồ, chồ rớ sau lưng
W.zone('c'); W.paving(-6.6, 6.6, -3.5, -.08, 'sand', '#fdeccb', .008); W.clear(-6.8, 6.8, -3.8, 0)
for x, c, m in ((-1.42, '#f0849c', 'gel'), (1.42, '#3f9c94', 'agar')): YP = plinth(W, x, -1.3, .90, c1=c); W.mark(m, x, YP, -1.3)
W.sign('Lưới gelatin', (-1.42, .30, -.24), 1.05, .24, post=True, bg='#e8849c', edge='#b85a74'); W.sign('Lưới rau câu', (1.42, .30, -.24), 1.05, .24, post=True, bg='#3f9c94', edge='#2c746e')
W.add([cyl((0, 0, -1.2), (0, .52, -1.2), .47, .45, n=24)], '#fff4e0', 'stone', res=.8); W.add([ring((0, .52, -1.2), .45, .03, n=24)], YE, 'trim', res=.4); W.block(0, -1.2, .44); W.mark('bekeo', 0, .53, -1.2); W.add([cyl((0, 1.0, -1.78), (0, 1.0, -1.72), .54, n=30)], '#dcf4f6', 'trim', res=.9); W.add([ring((0, 1.0, -1.72), .54, .042, axis='z', n=30)], '#f0846c', 'trim', res=.45)
def duato(x, z, y, R, H):   # quả dứa khổng lồ: mắt dứa gồ lên, chỏm lá xanh
    nu, nv, m, q = 48, 26, 9, 7; V_, F_ = [], []; E_ = []
    for j in range(nv):
        t = j/(nv-1); rr = R*math.sin(math.pi*(.10+.80*t))**.55
        for i in range(nu): a = 2*math.pi*i/nu; e = abs(math.sin(a*m/2+t*q*math.pi/2))*abs(math.sin(a*m/2-t*q*math.pi/2)); V_.append((x+rr*(1+.09*e)*math.cos(a), y+H*t, z+rr*(1+.09*e)*math.sin(a)))
        F_ += [(j*nu+i, j*nu+(i+1) % nu, (j+1)*nu+(i+1) % nu, (j+1)*nu+i) for i in range(nu)] if j < nv-1 else []
    X0 = W.x0+x
    def col(P, n): a = np.arctan2(P[:, 2]-z, P[:, 0]-X0); t = (P[:, 1]-y)/H; e = np.abs(np.sin(a*m/2+t*q*math.pi/2))*np.abs(np.sin(a*m/2-t*q*math.pi/2)); return mix(mix('#c87830', '#ffc04a', ss(e, .05, .45)), '#ffe68c', ss(e, .6, .95))
    W.mesh(V_, F_, col, 'prop', smooth_=True, bake=False, flip_to=None)
    for k, (n, L, tl) in enumerate(((9, .62, 58), (8, .74, 36), (6, .82, 16))):
        for i in range(n): a = 2*math.pi*(i+.5*(k % 2))/n; d = math.sin(math.radians(tl)); W.add([cap((x+.12*math.cos(a), y+H-.04, z+.12*math.sin(a)), (x+(.10+L*d*.62)*math.cos(a), y+H+L*.62*math.cos(math.radians(tl))+.08, z+(.10+L*d*.62)*math.sin(a)), .10, .055), cap((x+(.10+L*d*.62)*math.cos(a), y+H+L*.62*math.cos(math.radians(tl))+.08, z+(.10+L*d*.62)*math.sin(a)), (x+(.10+L*d)*math.cos(a), y+H+L*math.cos(math.radians(tl))*.9+.08, z+(.10+L*d)*math.sin(a)), .055, .01)], ('#3c9470', '#54ac74', '#7cc87c')[k], res=.26, bake=False)
    W.block(x, z, R)
W.box((0, .16, -2.62), (1.5, .32, 1.2), '#fff0d8', 'stone', r=.05); duato(0, -2.62, .28, .76, 1.62)
def rongto(x, z, h, c0, c1, a=0, n=5):   # rong biển khổng lồ dựng như cột
    for k in range(n):
        d = (k-(n-1)/2)*.17; hh = h*(1-.13*abs(k-(n-1)/2)); pts = [(x+d*(1+t*.9)+.09*math.sin(t*6+a+k), hh*t, z+.05*(k % 2)) for t in np.linspace(0, 1, 9)]; V_, F_ = [], []
        for i, (px, py, pz) in enumerate(pts): w = .10*math.sin(math.pi*min(1, .25+i/8*.72)); V_ += [(px-w, py, pz), (px, py, pz+.035), (px+w, py, pz)]
        for i in range(8): o = i*3; F_ += [(o, o+1, o+4, o+3), (o+1, o+2, o+5, o+4)]
        W._two(V_, F_, lambda P, m: mix(c0, c1, ss(P[:, 1]/h+nz3(P, 5)*.2, 0, 1)))
    W.block(x, z, .4, .15)
rongto(-3.3, -2.35, 1.9, '#8a3a5c', '#f08ca4', 0); rongto(3.3, -2.35, 1.95, '#2c7c78', '#8cd8b4', 2); rongto(-4.2, -2.9, 1.45, '#2c7c78', '#8cd8b4', 4, 4); rongto(4.2, -2.9, 1.5, '#8a3a5c', '#f08ca4', 1, 4)
# chồ rớ: lưới vuông treo trên bốn cần tre cong
AP = (0, 3.75, -8.4); CN = [(-3.0, 1.75, -7.2), (3.0, 1.75, -7.2), (3.0, 1.95, -9.8), (-3.0, 1.95, -9.8)]
for cx, cy, cz in CN:
    q = [tuple(AP[i]+(p-AP[i])*t for i, p in enumerate((cx, cy, cz))) for t in np.linspace(0, 1, 6)]; q = [(a, b+.42*math.sin(math.pi*t), c) for (a, b, c), t in zip(q, np.linspace(0, 1, 6))]; W.add([cap(a, b, .045) for a, b in zip(q, q[1:])], '#c8a05c', 'wood', res=.25, bake=False)
W.add([cap((-4.4, -.4, -8.0), AP, .06), cap((4.4, -.4, -8.0), AP, .06)], '#a87c54', 'wood', res=.3, bake=False)
NN = 9; net(W, [(-3.0+6.0*i/NN, 1.75+.2*j/6-1.15*math.sin(math.pi*i/NN)*math.sin(math.pi*(.12+.76*j/6)), -7.2-2.6*j/6) for j in range(7) for i in range(NN+1)], NN+1, 7, c='#fffaf0', w=.018)
def chonuoc(x, z, wall, roof_): W.add([cyl((x+q*.7, -.6, z+k), (x+q*.7, .8, z+k), .06) for q in (-1, 1) for k in (.1, -1.0)], '#a07858', 'wood', res=.2, bake=False); W.box((x, .8, z-.45), (2.1, .1, 1.7), '#d8a468', 'wood'); W.box((x, 1.35, z-.55), (1.5, 1.0, 1.1), wall, 'architecture', 'clapboard'); W.add(extr([(-1.05, 1.8), (1.05, 1.8), (.7, 2.45), (-.7, 2.45)], 1.5, (x, 0, z-.5)), roof_, 'roof', 'thatch', res=.4); W.box((x-.3, 1.28, z+.02), (.36, .74, .04), BL, 'trim'); W.box((x+.34, 1.38, z+.02), (.4, .36, .04), '#8cc8e8', 'trim')
chonuoc(6.4, -8.6, '#ffe0b8', '#f0b878'); fishboat(W, -5.6, -8.2, -.22, 2.5, '#3f86b8', '#e8604c', 8); basketboat(W, 3.6, -7.0, -.2, .5); basketboat(W, -2.4, -6.9, -.2, .5) if False else None
W.fence(-3.0, -3.3, -1.0, -3.3, 'rope') if False else None; W.bench(-5.2, -1.35, 1.2, '#4a90b0'); W.bench(5.2, -1.35, 1.2, '#4a90b0'); palm(W, -5.9, -3.6, 1.15); palm(W, 5.8, -3.9, 1.15); palm(W, -7.4, -2.2, 1.0); palm(W, 7.4, -2.3, 1.0); basketboat(W, 6.5, -.85, 0, .5, 64, -20, .44); W.block(6.5, -.85, .45, .22)
for x, z, c in ((-3.0, -.45, '#f6b0a0'), (3.05, -.5, '#fff0dc'), (-4.4, -.7, '#fff0dc'), (4.3, -.4, '#f8d0b8')): W.add([ell((x, .02, z), .055, .028, .045)], c, res=.35)
for x, c in ((-2.55, CO), (2.55, BL)): W.cyl((x, 0, -.62), .03, .5, CR, prof='trim', res=.3) if False else None
W.zone('all', 0); W.orchard(kinds=('palm',), n=3); forest_dry(W, .5, ('palm', 'round')); W.mountains('low', amp=1.5)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
