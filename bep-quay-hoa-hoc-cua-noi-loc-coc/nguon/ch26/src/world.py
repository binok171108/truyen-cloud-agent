import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
CR, BL, TE, CO, YE, MI = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#bfe4dc'
YH = 1.0   # khu b: mặt hồ cao ngang ngực, nhìn vào lòng hồ qua bờ kính
def GR(x, z, y):
    kx = float(ss(x, -2.6, -1.3))*(1-float(ss(x, 6.0, 8.2))); k = kx*float(ss(-z, 2.05, 2.7)); return y*(1-k)+max(y, YH-.06)*k
W = World('/home/user/book/ch26', zones=dict(a=-12.5, b=0, c=12.5), theme='winter', seed=26, path='board', ground=GR); W_init(W); winterize(W)
import deco; deco.SNOW = lambda P, n: mix("#c4d8f2", "#ffffff", ss(n[:, 1], -.1, .8))
SN = lambda P, n: mix('#c4d8f2', '#ffffff', ss(n[:, 1], -.1, .8)); ICE = lambda P, n: mix('#8cc8e8', '#eefaff', ss(n[:, 1]*.7+n[:, 2]*.3+nz3(P, 3)*.35, -.35, .85))
def lake(x0, x1, z0, z1, y, seed=1):   # mặt hồ đóng băng: xanh nhạt, vệt tuyết, vài đường nứt mảnh
    q = random.Random(seed); xs = np.linspace(x0, x1, 15); zs = np.linspace(z0, z1, 11); V_ = [(float(x), y, float(z)) for z in zs for x in xs]; n = 15
    def col(P, nn): a = nz3(P*np.array([1, 0, 1.6]), .7, seed); return mix(mix('#7cc0e2', '#b4e2f4', ss(a, -.5, .4)), '#f6fbff', ss(a, .28, .5))
    W.mesh(V_, [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(10) for i in range(14)], col, 'prop', flip_to=(0, 1, 0), smooth_=True); W.clear(x0, x1, z0, z1)
def mitten(x, y, z, c): W.add([ell((x, y-.07, z), .045, .065, .028), ell((x+.045, y-.055, z), .018, .03, .02), cyl((x, y-.02, z), (x, y+.02, z), .038)], lambda P, n: mix(c, '#fffaf0', ss(P[:, 1], y-.022, y-.018)), res=.4)
def scarf(x, y, z, c, c2, h=.42): W.add([box((x, y-h/2, z), .055, h/2, .014, .01), box((x+.05, y-h*.36, z+.012), .05, h*.36, .014, .01)], stripes(c, c2, 26, 1, .4), res=.5)
def knit(x, y, z, c, c2): W.add([ell((x, y, z), .10, .10, .06), ball((x, y+.11, z), .035)], lambda P, n: mix(c, c2, ss(np.abs(P[:, 1]-y+.06), .035, .03)), res=.45)
# ── a · Quán Ấm Bên Hồ: nhà gỗ mái chữ A phủ tuyết
W.zone('a'); X0, X1, CX, ZF, ZW, RH, WH = -3.2, 2.0, -.6, -.45, -3.1, 3.72, .55; T_ = (RH-WH)/2.6; ZB = ZW+.04
W._rp = 'roofo'; W._roof(X0, X1, ZF, ZW, WH, RH, 'z', .26, 'shingle', '#5f9cc0', ridge='#4a86a8', trimcol='#fffaf0'); W._rp = 'roof'
P5 = [(X0, 0), (X1, 0), (X1, WH), (CX, RH), (X0, WH)]
for z, d in ((ZW, 1), (ZW-.1, -1)): W.mesh([(x, y, z) for x, y in P5], [(0, 1, 2, 3, 4)], '#fff0d2', 'architecture', 'planks', flip_to=(0, 0, d))
for s, x in ((1, X0+.02), (-1, X1-.02)): W.mesh([(x, 0, ZW), (x, 0, ZF), (x, WH+.1, ZF), (x, WH+.1, ZW)], [(0, 1, 2, 3)], '#d8ece4', 'architecture', 'planks', flip_to=(s, 0, 0))
W.mesh([(X0, .05, ZF+.1), (X1, .05, ZF+.1), (X1, .05, ZW), (X0, .05, ZW)], [(0, 1, 2, 3)], '#ffffff', 'wood', 'deck', flip_to=(0, 1, 0)); W.box((CX, .02, ZF+.12), (5.3, .09, .08), '#c89868', 'trim'); W.deck(X0, X1, ZW, ZF+.1, .05); W.clear(X0-.2, X1+.2, ZW-.2, ZF+.3); W.block(CX, ZW-.05, 2.6, .1); [W.block(x, (ZF+ZW)/2, .12, 1.36) for x in (X0-.02, X1+.02)]
yb = 2.28; hw = (RH-yb)/T_; W.mesh([(CX-hw, yb, ZF+.02), (CX+hw, yb, ZF+.02), (CX, RH-.02, ZF+.02)], [(0, 1, 2)], '#bfe4dc', 'architecture', 'clapboard', flip_to=(0, 0, 1)); W.box((CX, yb, ZF+.03), (2*hw+.3, .15, .14), '#fffaf0', 'trim')
W.add([cyl((CX, 2.93, ZF+.03), (CX, 2.93, ZF+.08), .23)], CR, 'trim', res=.6); W.add([cyl((CX, 2.93, ZF+.05), (CX, 2.93, ZF+.10), .17)], '#ffd88c', 'glow', res=.6); [W.box((CX, 2.93, ZF+.11), s, CR, 'trim') for s in ((.34, .025, .02), (.025, .34, .02))]
W.sign('Quán Ấm Bên Hồ', (CX, 2.26, ZF+.16), 2.0, .36, bg='#3f7ca4', edge='#2c5f82'); bulbline(W, (-2.2, 1.75, ZF+.12), (-1.55, 2.2, ZF+.12), 4, .1); bulbline(W, (.35, 2.2, ZF+.12), (1.0, 1.75, ZF+.12), 4, .1)
fridge(W, -2.02, -2.8, '#8ccbe0', h=1.16, w=.62, d=.52); W.add([box((-2.02, .82, -2.52), .10, .012, .008, .004, (0, 0, a)) for a in (0, 60, 120)], '#ffffff', res=.4)
YC = counter(W, -.62, -2.84, w=1.75, h=.74, col='#5fa8bc', doors=4, d=.5, sink=False); W.window(-.62, 1.52, ZW, .95, .8); W.curtain(-.62, 1.52, ZB, .95, .8, '#ee8a74', '#fff4e4')
W.wallshelf(-.62, 2.06, ZB, 1.0, 'jars'); W.clock(.22, 1.62, ZB, .15, CO); W.picture(-1.42, 1.62, ZB, .34, .32, 'hill')
stove(W, .74, -2.78, '#4a8aa6', w=.72, pipe=2.75); jug(W, .62, .87, -2.72, 1.35, '#f0826c'); W.add([cyl((.92, .84, -2.72), (.92, .97, -2.72), .09)], COP, res=.5)
W.teaset(-1.1, YC, -2.8, '#7ab8c8', 1.2); bowl(W, -.62, YC, -2.76, .13, CO, '#fff4dc'); jars(W, -.32, YC, -2.96, cols=('#f2b84c', '#e87a5c', '#8cc26c', '#b08ad0')); [W.add([cyl((x, YC, -2.72), (x, YC+.09, -2.72), .042)], c, res=.4) for x, c in ((-.2, '#f0826c'), (-.08, '#5a9cb4'), (.04, YE))]
W.box((1.14, 1.18, ZB+.02), (.62, .05, .05), '#b8845c'); scarf(.94, 1.17, ZB+.07, '#e8604c', '#fff4e4'); mitten(1.13, 1.14, ZB+.07, '#4a90b0'); mitten(1.27, 1.14, ZB+.07, '#4a90b0'); knit(1.36, 1.24, ZB+.09, '#8cc26c', '#fff4e4') if 0 else None
W.table(-.3, -1.15, 2.0, .68, .52, col='#f0cfa0', leg='#c8645c', id='ban'); rug2(W, -.45, -.66, 3.0, .5, '#5a9cb4', '#fff2dc', '#e88a7a'); lampL(W, -1.15, 1.72, -1.35, CO, .5); lampL(W, .15, 1.72, -1.35, CO, .5); stool(W, .98, -1.55, TE, .36); stool(W, -1.62, -1.45, CO, .36); stool(W, 1.3, -.95, YE, .34); W.shelf(-2.65, -1.75, .42, .9, .3, 2, fill='pots', col='#e2b480') if 0 else None
W.crate(-2.72, -1.35, .4, col='#d8ac74'); W.add([ell((-2.72+dx, .52+dy, -1.35+dz), .13, .10, .12) for dx, dy, dz in ((-.08, 0, .05), (.1, .0, -.04), (0, .1, 0))], lambda P, n: mix('#f27a6a', '#ffd88c', ss(np.sin(P[:, 0]*60+P[:, 1]*40), -.2, .4)), res=.45)
W.mark('gia', 2.95, .012, -.62); W.lamp(3.95, -1.75, 1.95, '#4a7c9c'); logs(W, 4.95, -1.45, 1.1, 3, .075, .42); snowtop(W, 4.95, .50, -1.45, 1.15, .42, .07); W.bench(6.3, -1.5, 1.2, '#4a90b0'); snowtop(W, 6.3, .47, -1.5, 1.1, .32, .05)
lake(3.0, 9.4, -10.5, -3.9, .045, 3); W.fence(2.6, -3.3, 6.9, -3.3, 'rail', col='#a87c5c'); W.sign('Hồ Băng', (5.35, 1.12, -3.12), 1.0, .3, post=True, bg='#4a90b0', edge='#356f8c')
W.house(-5.2, -3.6, w=2.6, d=2.6, wh=2.0, rh=3.4, wall=('clapboard', '#ffe2c0'), roof=('tiles', '#e4806c'), chimney=(.6, -.3)); W.window(-5.75, 1.2, -3.6, .6, .7, glow=True, shutters=TE); W.door(-4.75, -3.6, .75, 1.5, BL, arch=True); W.fence(-7.0, -2.2, -4.2, -2.2)
for x, z, s in ((-3.7, -4.7, 1.25), (-6.9, -3.4, 1.0), (2.45, -5.2, 1.3), (6.9, -4.6, 1.0), (-3.75, -1.7, .62)): W.tree(x, z, s, 'pine')
for x, z, w in ((-3.6, -.75, .42), (2.4, -.62, .28), (4.9, -.95, .5), (-5.0, -1.2, .6), (6.4, -2.3, .7)): drift(W, x, z, w)
# ── b · bờ kính nhìn vào lòng hồ, trạm giữ hồ
W.zone('b')
W.room(-2.25, -.55, w=3.1, d=1.75, h=2.05, wall=('clapboard', '#ffe6bc'), floor=('deck', '#ffffff'), roof=('slate', '#7fb4cc'), rtype='gable', rh=3.05, side=.5, posts='#fffaf0', beam=BL, back_window=[(.0, 1.38, .8, .7)], ridge='#4a86a8'); ZR = -2.30+.04
W.sign('Trạm giữ hồ', (-2.15, 2.24, -.30), 1.6, .32, bg='#e07860', edge='#b8584a'); W.table(-2.2, -1.18, 1.6, .66, .54, col='#f0cfa0', leg='#5a9cb0', id='banthu'); hangpot(W, -3.35, 1.72, -.45, '#ffffff', '#4a90b0') if 0 else None
lifering(W, -3.05, 1.52, ZR+.05, .23); W.add(tube([(-3.05+.12*math.cos(t), .98+.12*math.sin(t), ZR+.06) for t in np.linspace(0, 6.28*1.9, 22)], .018), YE, res=.32); W.add([cap((-3.05, 1.18, ZR+.03), (-3.05, 1.18, ZR+.09), .015)], '#8a5c4c', res=.3)
W.box((-1.12, 1.18, ZR+.03), (.11, 1.15, .03), CR, 'trim'); [W.box((-1.13+.02*(k % 2), .70+.09*k, ZR+.05), (.05+.03*(k % 2), .018, .01), CO if k % 2 else BL, 'trim') for k in range(11)]; W.picture(-1.42, 1.55, ZR, .3, .3, 'boat'); mitten(-2.72, 1.12, ZR+.03, CO); mitten(-2.60, 1.12, ZR+.03, CO); lampL(W, -2.15, 1.55, -1.2, TE, .42)
W.shelf(-3.15, -1.95, .55, .82, .28, 2, fill='boxes', col='#d8a468')
# bờ kính: x .15 → 3.75
KX0, KX1, ZK, ZD = .1, 3.8, -1.62, -2.75
W.mesh([(KX0, .08, ZD), (KX1, .08, ZD), (KX1, .45, ZD), (KX0, .45, ZD), (KX1, YH, ZD), (KX0, YH, ZD)], [(0, 1, 2, 3), (3, 2, 4, 5)], lambda P, n: mix('#1c7fc0', '#62d2f2', ss(P[:, 1], .0, .85)), 'glow', flip_to=(0, 0, 1), smooth_=True, bake=False)
for s, x in ((1, KX0), (-1, KX1)): W.mesh([(x, .08, ZK), (x, .08, ZD), (x, YH, ZD), (x, YH, ZK)], [(0, 1, 2, 3)], lambda P, n: mix('#1c7fc0', '#62d2f2', ss(P[:, 1], .0, .85)), 'glow', flip_to=(s, 0, 0), smooth_=True, bake=False)
xs = np.linspace(KX0, KX1, 19); V_ = [(float(x), .09+.07*float(nz3(np.array([[x, 0, z]]), 2.2, 5)[0])+.10*(ZK-z)/(ZK-ZD), float(z)) for z in np.linspace(ZK, ZD, 5) for x in xs]; W.mesh(V_, [(j*19+i, j*19+i+1, (j+1)*19+i+1, (j+1)*19+i) for j in range(4) for i in range(18)], lambda P, n: mix('#e0b468', '#ffe49c', ss(nz3(P, 5), -.4, .5)), 'glow', flip_to=(0, 1, 0), smooth_=True, bake=False)
for x, z, r, c in ((.55, -2.2, .15, '#7c94ac'), (1.42, -2.45, .20, '#8fa6ba'), (2.72, -2.35, .17, '#7c94ac'), (3.4, -2.1, .13, '#a4b8c6'), (2.1, -1.95, .08, '#a4b8c6')): W.add(ell((x, .14, z), r*1.25, r*.8, r), lambda P, n, c=c: mix(c, '#dfeaf0', ss(n[:, 1], .2, 1.)), 'glow', res=.4, bake=False)
for x, z, h in ((.32, -2.3, .5), (.82, -2.5, .62), (1.86, -2.5, .5), (2.42, -2.55, .66), (3.06, -2.4, .48), (3.62, -2.35, .6)):
    for k in range(4): a = k*1.7; W.add(tube([(x+.05*math.cos(a), .1, z+.03*math.sin(a)), (x+.05*math.cos(a)+.04, .1+h*.5*(1-.12*k), z), (x+.07*math.cos(a)-.02, .1+h*(1-.12*k), z)], .017), ('#2f8f7c', '#54b08c')[k % 2], 'glow', res=.25, bake=False)
ZI = .19; W.box(((KX0+KX1)/2, YH-ZI/2+.02, (ZK+ZD)/2-.03), (KX1-KX0, ZI, abs(ZK-ZD)), '#f4fcff', 'glow', bake=False); [W.add([ell((x, YH-ZI+.01, ZK-.06), r, .05, .05)], '#d4f0fc', 'glow', res=.4, bake=False) for x, r in ((.5, .3), (1.2, .42), (2.05, .38), (2.85, .45), (3.5, .26))]
lake(KX0-.4, 7.6, -7.6, ZK-.02, YH+.03, 5); [drift(W, x, z, w, h, d) for x, z, w, h, d in ((-.1, -2.9, .55, .16, .5), (5.1, -2.7, .7, .2, .5))]
for k, x in enumerate(np.arange(KX0+.35, KX1, .62)): W.add(ell((x, YH+.05, ZK-.12), .36, .06+.02*(k % 2), .17), SN, res=.42)
W.box(((KX0+KX1)/2, .05, ZK+.05), (KX1-KX0+.36, .14, .2), '#5a9cb4', 'trim'); [W.box((x, .58, ZK+.05), (.17, 1.12, .2), '#5a9cb4', 'trim') for x in (KX0-.09, KX1+.09)]; W.block((KX0+KX1)/2, -2.2, (KX1-KX0)/2+.2, .62)
W.add([cap((x, .34+a, ZK+.02), (x+.16, .60+a, ZK+.02), .009) for x, a in ((.35, .12), (.45, .06), (3.38, .02), (3.48, -.04))], '#eafaff', 'glow', res=.25, bake=False)
for x0, x1 in ((-.72, KX0-.17), (KX1+.17, 6.2)): W._walls(x0, x1, ZK+.08, ZK-.5, 1.04, 1.04, 'n', 'stonewall', '#dfe9f2'); W.block((x0+x1)/2, ZK-.22, (x1-x0)/2, .34); [W.add(ell((x, 1.05, ZK-.18), .34, .08, .32), SN, res=.42) for x in np.arange(x0+.25, x1, .5)]
W.sign('Lạnh nhất', (KX1+.75, .88, ZK+.14), .92, .24, bg='#4a94b8', edge='#356f8c'); W.sign('Bớt lạnh', (KX1+.75, .28, ZK+.14), .92, .24, bg='#e08a5c', edge='#b8684a'); W.add([cap((KX1+.75, .42, ZK+.14), (KX1+.75, .72, ZK+.14), .014), cyl((KX1+.75, .46, ZK+.14), (KX1+.75, .40, ZK+.14), .05, .003)], CO, res=.4)
def cau(x0, x1, z, y, rise=.36, w=.7):   # cầu gỗ có lan can bắc qua hồ
    n = 14; t = np.linspace(0, 1, n+1); X = x0+(x1-x0)*t; Y = y+rise*np.sin(math.pi*t)
    for k in range(n): W.box(((X[k]+X[k+1])/2, (Y[k]+Y[k+1])/2, z), ((x1-x0)/n*.92, .06, w), ('#d8a474', '#c89060')[k % 2], 'wood', rot=(0, 0, math.degrees(math.atan2(Y[k+1]-Y[k], X[k+1]-X[k]))))
    for s in (-1, 1): W.add(tube([(X[k], Y[k]+.46, z+s*w/2) for k in range(n+1)], .034), '#e8604c', res=.4); W.add([cap((X[k], Y[k]-.02, z+s*w/2), (X[k], Y[k]+.46, z+s*w/2), .024) for k in range(0, n+1, 2)], '#f07860', res=.3)
cau(.2, 4.9, -4.6, YH+.06); W.sign('Không tự bước lên băng', (4.6, 1.66, -2.55), 1.75, .32, bg='#d8604c', edge='#a8443c') ; [W.box((x, 1.3, -2.6), (.07, .7, .07), '#b88a60') for x in (4.0, 5.2)]
for x, z, s in ((-.6, -4.0, 1.0), (7.0, -4.2, 1.15), (.4, -8.4, 1.4), (2.6, -9.0, 1.6), (4.7, -8.6, 1.35), (6.9, -3.0, .9), (-4.4, -2.9, 1.2), (-5.6, -4.0, 1.4)): W.tree(x, z, s, 'pine')
W.fence(-6.6, -1.75, -4.1, -1.75, 'rail', col='#a87c5c'); W.barrel(-4.05, -.95, .22, .46, '#5a9cb4'); snowtop(W, -4.05, .48, -.95, .46, .46, .07); W.house(-6.0, -5.2, w=2.8, d=2.6, wh=2.0, rh=3.3, axis='x', wall=('plaster', '#dcecf4'), roof=('tiles', '#7a9cb8'), ridge='#5a7c98'); W.window(-6.5, 1.2, -5.2, .6, .7, glow=True, shutters='#e0895c')
for x, z, w in ((-4.8, -.8, .5), (5.6, -1.0, .55), (-.62, -1.35, .26), (6.7, -1.2, .6)): drift(W, x, z, w)
# ── c · lâu đài băng, đêm; chai nước khổng lồ trên bục tuyết
W.zone('c')
def tron(x, z, prof, col, n=16, prof_='prop'):   # tiện tròn nhẹ: [(bán kính, cao)…]
    V_ = [(x+r*math.cos(2*math.pi*k/n), y, z+r*math.sin(2*math.pi*k/n)) for r, y in prof for k in range(n)]; m = len(prof)
    F_ = [(j*n+k, (j+1)*n+k, (j+1)*n+(k+1) % n, j*n+(k+1) % n) for j in range(m-1) for k in range(n)]; W.mesh(V_, F_, col, prof_, smooth_=True)
def thap(x, z, r, h, cap_):   # tháp băng tròn, mái chóp phủ tuyết, cửa sổ sáng đèn
    tron(x, z, [(r, 0), (r*.98, h*.5), (r*.95, h), (r*1.09, h+.02), (r*1.09, h+.12), (r*.9, h+.13)], lambda P, n: np.where((P[:, 1] > h+.01)[:, None], hexrgb('#ffffff'), mix('#e8c8dc', '#fff6f2', ss(nz3(P, 2.4)+P[:, 1]*.35, -.4, .9))))
    for a in np.linspace(0, 2*math.pi, 11)[:-1]: W.box((x+math.cos(a)*r*1.0, h+.20, z+math.sin(a)*r*1.0), (.17, .16, .13), '#eefaff', 'trim', rot=(0, -math.degrees(a)+90, 0))
    tron(x, z, [(r*.88, h+.10), (r*.60, h+.38), (r*.32, h+.72), (.015, h+1.08)], lambda P, n: mix(cap_, '#ffffff', ss(P[:, 1], h+.45, h+.75)*.85), 14); W.add(extr(star(.13, .055), .04, (x, h+1.14, z)), '#ffd85a', 'glow', res=.3)
    for yy in ([.75, 1.45] if h > 1.6 else [.8]): W.add([ell((x, yy, z+r*.93), .13, .19, .05)], '#ffffff', res=.35); W.add([ell((x, yy, z+r*.93), .095, .15, .075)], '#ffd88c', 'glow', res=.35)
    W.block(x, z, r+.05); W.clear(x-r-.1, x+r+.1, z-r-.1, z+r+.1)
thap(-3.0, -3.0, .62, 1.75, '#e88a9c'); thap(3.3, -3.15, .62, 1.75, '#e88a9c'); thap(-1.35, -3.55, .46, 2.05, '#8a7cc8'); thap(1.65, -3.6, .46, 2.05, '#8a7cc8')
W.box((.15, .62, -3.3), (6.0, 1.24, .34), '#fbeef0', 'prop'); [W.box((-2.3+.41*k, 1.32, -3.3), (.24, .2, .34), '#ffffff', 'prop') for k in range(12)]; [W.add([box((-2.4+.62*k+.31*(j % 2), .22+.36*j, -3.12), .27, .15, .02, .02)], ('#fffaf6', '#f0d4e0')[(j+k) % 2], res=.4) for k in range(9) for j in range(3)]; W.block(.15, -3.3, 3.0, .24); W.clear(-3, 3.2, -3.6, -3)
W.add([cyl((.15, 0, -3.10), (.15, .62, -3.10), .01, .01)], CR, res=.2) if 0 else None
W.add([cyl((0, .0, -1.45), (0, .02, -1.45), 3.3, n=30)], '#dfeefa', res=1.0) if 0 else None
YP = plinth(W, .35, -1.35, 1.0, c0='#f4fbff', c1='#4a94b8'); W.mark('chaida', .35, YP, -1.35); W.sign('24 hạt nước', (.35, .13, -.27), 1.05, .24, bg='#3c80a6', edge='#2a5f80')
W.mark('vongda', -1.9, .012, -1.0); W.block(-1.9, -1.05, .5, .3); W.mark('nkto', 1.72, .012, -1.15); W.block(1.72, -1.15, .24)
# kệ so sánh: mười một cốc nước, mười hai cốc đá
XK, ZQ = 3.25, -1.55
W.box((XK, .33, ZQ), (1.98, .06, .30), '#e8c090', 'wood'); W.box((XK, .92, ZQ-.12), (1.98, .06, .30), '#e8c090', 'wood'); [W.box((XK+s*.98, .5, ZQ-.08), (.07, 1.0, .36), '#5a9cb4', 'trim') for s in (-1, 1)]; W.box((XK, .62, ZQ-.28), (1.98, 1.1, .04), '#ffffff', 'trim'); W.block(XK, ZQ-.05, 1.03, .22)
for k in range(11): x = XK-.80+.16*k; W.add([cyl((x, .95, ZQ-.08), (x, 1.07, ZQ-.08), .046, .058, n=8)], '#4aa8dc', res=.4)
for k in range(12): x = XK-.88+.16*k; W.add([cyl((x, .36, ZQ+.04), (x, .48, ZQ+.04), .046, .058, n=8)], '#e4f6ff', res=.4); W.add([box((x, .50, ZQ+.04), .032, .028, .032, .008, (0, 24*k, 0))], '#a8dcf4', res=.3)
W.sign('11 cốc nước', (XK, 1.28, ZQ-.12), 1.2, .24, bg='#3c80a6', edge='#2a5f80'); W.sign('12 cốc đá', (XK, .70, ZQ+.03), 1.1, .22, bg='#5fa8cc', edge='#3f86ac')
def dentuyet(x, z, s=1.0):   # đèn quả cầu tuyết
    y = W._floor(x, z); W.add([ball((x+.15*s*math.cos(a), y+.07*s, z+.15*s*math.sin(a)), .085*s) for a in np.linspace(0, 6.28, 8)[:-1]]+[ball((x+.11*s*math.cos(a+.4), y+.20*s, z+.11*s*math.sin(a+.4)), .078*s) for a in np.linspace(0, 6.28, 6)[:-1]]+[ball((x, y+.38*s, z), .08*s)], SN, res=.34); W.add([ell((x, y+.2*s, z), .1*s, .17*s, .1*s)], '#ffc45c', 'glow', res=.4, bake=False); W.block(x, z, .22*s)
for x, z in ((-3.9, -.45), (5.9, -.7), (-4.9, -1.0)): dentuyet(x, z, 1.05)
bulbline(W, (-3.0, 2.3, -2.35), (-1.35, 2.6, -3.05), 5, .22); bulbline(W, (1.65, 2.6, -3.1), (3.3, 2.3, -2.5), 5, .22); bulbline(W, (-1.35, 2.1, -3.05), (1.65, 2.1, -3.1), 7, .12)
W.bench(-5.6, -1.3, 1.2, '#4a90b0'); snowtop(W, -5.6, .47, -1.3, 1.1, .32, .05); W.lamp(5.3, -1.6, 2.0, '#4a7c9c'); W.lamp(-4.1, -1.9, 2.0, '#4a7c9c')
W.house(6.2, -5.0, w=2.8, d=2.6, wh=2.0, rh=3.4, wall=('clapboard', '#fff0d0'), roof=('tiles', '#e4806c')); W.window(5.65, 1.25, -5.0, .6, .7, glow=True, shutters=TE); W.door(6.75, -5.0, .75, 1.5, BL)
for x, z, s in ((-4.7, -3.6, 1.2), (4.9, -3.2, 1.0), (-6.4, -3.0, 1.0), (0.2, -6.2, 1.5), (-2.4, -6.0, 1.4), (2.9, -6.0, 1.5), (7.4, -2.6, 1.0)): W.tree(x, z, s, 'pine')
for x, z, w in ((-3.9, -.95, .42), (4.4, -1.9, .5), (-6.6, -1.6, .6), (6.3, -1.3, .6)): drift(W, x, z, w)
W.zone('all', 0); W.orchard(kinds=('pine', 'round'), n=6, zr=(-14, -9.5)); W.forest(.6, kinds=('pine', 'round')); W.mountains('alps')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
