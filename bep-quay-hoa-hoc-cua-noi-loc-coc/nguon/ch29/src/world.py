import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch29', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=29, path='cobble', theme_over=dict(beach=1, leaf=['#2f8478', '#54aa78', '#90c874', '#cce894'])); W_init(W)
CR, BL, TE, CO, YE, PK = '#fffaf0', '#3c80a6', '#458a88', '#ee7c68', '#f4bc4c', '#f4a0b4'
W.zone('all', 0); W.water(-60, -6.4, -86, -6.2, y=-.16, shore=1.5); W.water(-7.2, 7.6, -86, -3.35, y=-.16, shore=.5); W.water(6.6, 60, -86, -7.6, y=-.16, shore=1.5)
def tin(x, y, z, r=.11, h=.13, c=BL, c2='#fff4dc'):   # hộp thiếc tròn có nắp
    W.add([cyl((x, y, z), (x, y+h, z), r, n=18)], lambda P, n: np.where((np.abs(P[:, 1]-y-h*.45) < h*.2)[:, None], hexrgb(c2), hexrgb(c)), res=.5); W.add([cyl((x, y+h, z), (x, y+h+.028, z), r*1.06, n=18)], c2, res=.45); W.ball((x, y+h+.04, z), .018, YE, res=.3)
def bq(x, y, z, w=.34, h=.24, rz=0, c='#eab45c'):   # bánh quy gỗ trang trí, quay mặt ra trước
    a = math.radians(rz); q = lambda u, v: (x+u*math.cos(a)-v*math.sin(a), y+u*math.sin(a)+v*math.cos(a)); W.add([box((x, y, z), w/2, h/2, .022, .02, (0, 0, rz))]+[cyl((*q(-w/2+w*(k+.5)/7, s*h/2), z-.02), (*q(-w/2+w*(k+.5)/7, s*h/2), z+.02), w/15, n=8) for k in range(7) for s in (-1, 1)], c, res=.42)
    dots(W, [(*q(-w*.3+w*.2*i, -h*.22+h*.22*j), z+.028) for i in range(4) for j in range(3)], .012, '#a8683c')
def bong(x, z, y, cols, n=5):   # chùm bóng bay
    for k in range(n): a = k*2.4; p = (x+.16*math.sqrt(k+.3)*math.cos(a), y+.12*(k % 3), z+.07*math.sin(a)); W.add([ell(p, .115, .14, .115)], lambda P, n_, c=cols[k % len(cols)], p=p: mix(c, '#ffffff', ss(n_[:, 1]*.6+n_[:, 2]*.4-n_[:, 0]*.5, .75, 1.)*.7), res=.42); W.add([rod((p[0], p[1]-.13, p[2]), (x, y-.75, z), .006, m=3)], CR, res=.2)
def leu(x, z, r=1.2, wh=1.5, h=1.3, c0=CO, c1=CR, n=14, flag=YE):   # lều tròn chóp nhọn sọc
    X = [(x+r*math.cos(2*math.pi*k/n), z+r*math.sin(2*math.pi*k/n)) for k in range(n+1)]
    for k in range(n):
        a, b = X[k], X[k+1]; m = 2*math.pi*(k+.5)/n
        if math.sin(m) < -.5: continue
        c = (c0, c1)[k % 2]; o = (math.cos(m), .3, math.sin(m)); W.mesh([(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], wh, b[1]), (a[0], wh, a[1])], [(0, 1, 2, 3)], c, 'architecture', flip_to=o)
        e = 1.12; p = lambda t, s: (x+(t[0]-x)*s, z+(t[1]-z)*s); A, B, A2, B2 = p(a, e), p(b, e), p(a, .42), p(b, .42); c = (c1, c0)[k % 2]
        W.mesh([(A[0], wh-.05, A[1]), (B[0], wh-.05, B[1]), (B2[0], wh+h*.5, B2[1]), (A2[0], wh+h*.5, A2[1]), (x, wh+h, z)], [(0, 1, 2, 3), (3, 2, 4)], c, 'roof', flip_to=o); W.mesh([(A[0], wh-.05, A[1]), (B[0], wh-.05, B[1]), (B[0], wh-.2, B[1]), (A[0], wh-.2, A[1])], [(0, 1, 2, 3)], c0 if c == c1 else c1, 'trim', flip_to=o)
    W.cyl((x, wh+h-.05, z), .025, .4, CR, prof='trim', res=.3); W.add(extr([(0, 0), (.36, .09), (0, .2)], .012, (x+.02, wh+h+.12, z)), flag, res=.4); W.block(x, z, r*.95); W.clear(x-r, x+r, z-r, z+r)
def bulbs(pts, r=.035): [W.add(ball(p, r), ('#fff0a8', '#ffd0a0', '#c8f0ff')[k % 3], 'glow', res=.3) for k, p in enumerate(pts)]
# ── a · hội chợ: gian bánh quy hình vòm sọc của cô Giòn Tan
W.zone('a')
W.paving(-6.4, 6.4, -3.9, -.05, 'paving', '#fff0d8')
X0, HW, HS, RI, ZF, ZK = .2, 2.05, 1.5, .98, -.95, -3.1
arc = [(X0+HW*math.cos(t), HS+RI*math.sin(t)) for t in np.linspace(0, math.pi, 16)]
for k in range(15):
    a, b = arc[k], arc[k+1]; m = math.pi*(k+.5)/15; o = (math.cos(m), math.sin(m), 0); c = (CO, CR)[k % 2]
    W.mesh([(a[0], a[1], ZF+.12), (b[0], b[1], ZF+.12), (b[0], b[1], ZK-.05), (a[0], a[1], ZK-.05)], [(0, 1, 2, 3)], c, 'roofo', flip_to=o)
    W.mesh([(a[0], a[1]-.03, ZF+.12), (b[0], b[1]-.03, ZF+.12), (b[0], b[1]-.03, ZK-.05), (a[0], a[1]-.03, ZK-.05)], [(0, 1, 2, 3)], mx(c, '#ffe0a0', .35), 'roofo', flip_to=(-o[0], -o[1], 0), bake=False)
W.mesh([(X0-HW, 0, ZK), (X0+HW, 0, ZK)]+[(p[0], p[1], ZK) for p in arc], [tuple(range(18))], '#ffeab0', 'architecture', 'clapboard', flip_to=(0, 0, 1)); W.mesh([(X0-HW, .04, ZF), (X0+HW, .04, ZF), (X0+HW, .04, ZK), (X0-HW, .04, ZK)], [(0, 1, 2, 3)], '#eef4ea', 'stone', 'floortile', flip_to=(0, 1, 0)); W.deck(X0-HW, X0+HW, ZK, ZF, .04)
for s in (-1, 1):
    x = X0+s*HW; W.mesh([(x, 0, ZF-.5), (x, 0, ZK), (x, HS, ZK), (x, HS, ZF-.5)], [(0, 1, 2, 3)], '#ffeab0', 'architecture', 'clapboard', flip_to=(-s, 0, 0)); W.mesh([(x+s*.05, 0, ZF-.5), (x+s*.05, 0, ZK), (x+s*.05, HS, ZK), (x+s*.05, HS, ZF-.5)], [(0, 1, 2, 3)], '#f6b8a0', 'architecture', 'clapboard', flip_to=(s, 0, 0)); W.block(x, (ZF+ZK)/2-.2, .07, (ZF-ZK)/2-.2)
    for z in (ZF, ZF-.5): W.box((x, HS/2, z), (.12, HS, .12), TE, 'trim')
    W.box((x, .07, ZF), (.24, .14, .24), CR, 'trim'); W.block(x, ZF, .1); W.box((x, .78, ZF-.25), (.07, .07, .5), TE, 'trim')
W.block(X0, ZK, HW, .08); W.add([tube([(p[0], p[1], ZF+.12) for p in arc], .07)], TE, 'trim', res=.5); bulbs([(X0+HW*math.cos(t), HS+RI*math.sin(t), ZF+.21) for t in np.linspace(.08, math.pi-.08, 19)], .036)
W.sign('Bánh quy cô Giòn Tan', (X0, 1.86, ZF+.04), 1.9, .28, bg='#4a90a8', edge='#2f6c80')
ZW = ZK+.04; W.table(.05, -1.35, 2.1, .66, .56, col='#f4d8a8', leg='#4a94a8', id='ban')
for k in range(12): W.box((-1.0+2.1*(k+.5)/12, .47, -1.012), (2.1/12, .15, .012), (CO, CR)[k % 2], 'trim'); W.add([cyl((-1.0+2.1*(k+.5)/12, .40, -1.018), (-1.0+2.1*(k+.5)/12, .40, -1.006), .085, n=12)], (CO, CR)[k % 2], 'trim', res=.4)
W.shelf(-1.2, -2.86, 1.05, 1.32, .32, 4, fill='none', col='#e2b480')
for j in range(3):
    for i in range(4): tin(-1.55+i*.235, .13+j*.325, -2.84, .092, .12, (BL, CO, TE, '#8a70b8', YE)[(i+j*2) % 5], (CR, '#fff0c0')[(i+j) % 2])
YC = counter(W, .55, -2.84, w=1.5, h=.76, col='#5fa8bc', doors=3, d=.46, sink=False); stove(W, 1.68, -2.8, '#4a8aa6', w=.72, pipe=1.45)
W.window(.55, 1.42, ZW, .85, .62, shutters=None); W.curtain(.55, 1.42, ZW, .95, .7, '#f28a78'); tin(-.02, YC, -2.86, .12, .16, CO); tin(.24, YC, -2.9, .09, .12, YE); jars(W, .75, YC, -2.95); bowl(W, .62, YC, -2.72, .12, '#5fa4c8', '#fff4dc'); mixbowl(W, 1.05, YC, -2.75)
bq(-.32, 1.36, ZW+.02, .36, .25, -8); bq(-1.2, 1.60, ZW+.02, .40, .26, 4); potrail(W, 1.25, 2.05, 1.52, ZW, 'psp'); lampL(W, -.55, 1.9, -1.9, YE, .3); lampL(W, .95, 1.9, -1.9, YE, .3); rug2(W, X0, -.78, 2.9, .2, '#5a9cb4', '#fff2dc', '#ee7c68') if False else None
W.mark('gia', -2.62, .02, -.70); W.mark('thap', 1.62, .04, -1.08); W.block(1.62, -1.08, .2, .16)
# quầy ném vòng, xe bóng bay, lều sọc, đèn dây
RX = 4.35; W.box((RX, .30, -1.5), (1.9, .6, .62), '#7cc0c8', 'trim'); [W.box((RX-.95+1.9*(k+.5)/9, .30, -1.186), (1.9/18, .6, .012), CR, 'trim') for k in range(9)]; W.box((RX, .62, -1.5), (2.02, .05, .72), '#f4d6a4', 'trim'); W.block(RX, -1.5, 1.02, .36)
for k in range(4): 
    x = RX-.6+k*.4; W.add([lathe(curve([(.055, 0), (.06, .1), (.025, .17), (.025, .24), (0, .24)], 2), (x, .645, -1.6), n=14)], ('#5aa4c8', '#f0a04c', '#6cb884', '#e87a8c')[k], res=.5)
    if k in (1, 3): W.add([ring((x, .70, -1.6), .085, .016, n=14)], YE, res=.4)
W.add([ring((RX+.55, .66, -1.32), .08, .015, n=12)], CO, res=.35)
for s in (-1, 1): W.cyl((RX+s*.95, 0, -1.8), .035, 1.92, CR, prof='trim', res=.35); W.cyl((RX+s*.95, 0, -1.2), .035, 1.72, CR, prof='trim', res=.35)
W.awning(RX, 1.95, -1.85, 2.1, .85, '#4a9cb8', CR, .24, 10); W.sign('Ném vòng', (RX, .33, -1.15), 1.1, .28, bg=CO, edge='#b8584a')
W.add([box((-4.6, .34, -1.3), .42, .16, .26, .03)], '#4a94b0', res=.5); W.add([ring((-4.6+s*.24, .17, -1.02), .15, .025, axis='z', n=16) for s in (-1, 1)], YE, res=.45); W.box((-4.6, .52, -1.3), (.9, .04, .56), CR, 'trim'); W.block(-4.6, -1.3, .45, .3); bong(-4.75, -1.3, 1.5, (CO, '#5ab0d0', YE, '#8cc878', PK), 7); W.cyl((-4.75, .5, -1.3), .025, .4, CR, res=.3)
W.lamp(-3.35, -.95, 1.9, BL); W.lamp(2.95, -1.75, 2.1, BL); pt(W, 2.62, -.95, .19, .30, '#4a88a6', fl='#ffd85a'); pt(W, -2.0, -.95, .17, .28, '#3f86a4', fl='#f29eb6'); pt(W, 5.75, -1.0, .2, .32, '#e8a878', fl='#ffd85a')
leu(-4.0, -4.3, 1.15, 1.5, 1.35, '#4a9cb8', CR); leu(3.6, -4.6, 1.3, 1.6, 1.4, YE, CR, flag=CO); leu(-7.0, -3.4, 1.0, 1.4, 1.2, '#3c80a6', CR, flag=CO)
bulbline(W, (-3.35, 1.95, -.95), (-1.85, 1.65, -.85), 7, .18); W.bunting((-6.9, 2.2, -2.6), (-3.35, 1.95, -.98), 10, .25)
palm(W, 6.2, -2.7, 1.1); sailship(W, .4, -13, -.2, 1.1, '#3f86a4', '#fff2dc', 10); shr(W, 6.5, -1.35, .42, fl='#f29eb6'); shr(W, -5.9, -1.2, .4, fl='#ffd85a')
# ── b · bến cảng sương mù: kho hàng, tàu của chú Lái Tàu Sương, hải đăng
W.zone('b')
W.paving(-6.2, 6.2, -3.0, -.05, 'paving', '#dfe6ee'); W.box((0, -.08, -3.1), (12.6, .34, .3), '#c4d0dc', 'stone'); W.block(0, -3.15, 6.3, .12)
def crate2(x, z, s, y=None, c='#e0b880', yaw=0): y = W._floor(x, z) if y is None else y; W.add(box((0, s/2, 0), s/2, s/2, s/2, .02), c, at=(x, y, z), yaw=yaw, res=.3); W.add([box((0, s*q, s/2+.004), s/2, s*.07, .008, .003) for q in (.12, .88)]+[box((s*q, s/2, s/2+.003), s*.06, s*.4, .007, .003) for q in (-.42, .42)], mx(c, '#5a4a5c', .35), at=(x, y, z), yaw=yaw, res=.2); y < .3 and W.block(x, z, s/2)
def coil(x, z, r=.17, y=None, c='#e8cc94'): y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.45, 0), (r, .0), (r*1.05, .03), (r*.96, .055), (r*1.0, .085), (r*.92, .11), (r*.94, .14), (r*.8, .155), (r*.45, .15), (r*.4, .03)], (x, y, z), n=16), c, res=.6)
def fog(x, y, z, w, h=.35, d=.8, c0='#c4d4e0', c1='#f6fafc'):   # dải sương: vài đụn dẹt chồng nhau
    q = random.Random(int(x*31+z*17)); W.add([ell((x+(k/3-.5)*w*1.4, y+q.uniform(-.1, .25)*h, z+q.uniform(-.2, .2)), w*q.uniform(.26, .38), h*q.uniform(.6, 1.), d*.6) for k in range(4)], lambda P, n: mix(c0, c1, ss(n[:, 1]*.8+n[:, 2]*.3, -.5, .8)), 'distant', res=.34, bake=False)
W.house(-4.25, -1.75, w=3.2, d=2.2, wh=2.0, rh=3.2, wall=('clapboard', '#cfe2ea'), roof=('shingle', '#ee8a74'), ridge='#b8584a')
W.box((-4.25, .82, -1.72), (1.7, 1.64, .06), '#fffaf0', 'trim'); [W.box((-4.25+s*.4, .80, -1.68), (.76, 1.52, .05), BL, 'trim') for s in (-1, 1)]; [W.box((-4.25+s*.4, .80, -1.645), (.07, 1.5, .02), '#7cb8d0', rot=(0, 0, s*26)) for s in (-1, 1)]; W.sign('Kho Bến Sương', (-4.25, 1.98, -1.62), 1.6, .3, bg='#458a88', edge='#2f6664'); W.add([cyl((-4.25, 2.62, -1.75), (-4.25, 2.62, -1.69), .22, n=18)], CR, res=.6); W.add([cyl((-4.25, 2.62, -1.75), (-4.25, 2.62, -1.68), .16, n=18)], '#8cc4dc', res=.6)
crate2(-3.05, -1.35, .42, c='#8cc0d0', yaw=8); crate2(-2.62, -1.95, .46, c='#e8bc84', yaw=-6); crate2(-2.55, -1.98, .36, y=.475, c='#f0a48c', yaw=12); crate2(-5.55, -1.3, .44, c='#e8bc84'); W.barrel(-2.45, -1.35, .2, .46, '#d8a468'); coil(-5.05, -1.25, .18)
W.table(0, -1.25, 2.4, .72, .56, col='#e8c898', leg='#4a94a8', id='banthu'); W.sign('Khay hở', (-.62, .43, -.875), .74, .20, bg='#e08a5c', edge='#b8603c'); W.sign('Hũ kín', (.55, .43, -.875), .66, .20, bg='#4a90b0', edge='#2f6c88')
def ship(x, z, y=-.25, L=5.2):   # tàu buôn đậu sát bến
    HU = lambda P, n: mix('#2f7c8c', '#5cb0b4', ss(n[:, 1]*.5+n[:, 2]*.4, -.3, .8)); W.add([ell((x, y+.35, z), L*.5, .55, .62)], '#2f7c8c', 'wood', res=.6); W.add([box((x, y+.66, z), L*.45, .24, .56, .06), box((x+L*.45, y+.92, z), .42, .22, .3, .08, (0, 0, 14)), box((x-L*.43, y+.96, z), .42, .28, .46, .06, (0, 0, -4))], HU, 'wood', res=.7); W.box((x, y+.93, z), (L*.88, .07, 1.2), '#f4d48c', 'trim'); W.box((x, y+.42, z+.565), (L*.9, .07, .03), '#f4d48c', 'trim')
    for k in range(5): W.add([cyl((x-1.5+k*.75, y+.68, z+.5), (x-1.5+k*.75, y+.68, z+.60), .10, n=12)], '#fff4dc', res=.45); W.add([cyl((x-1.5+k*.75, y+.68, z+.55), (x-1.5+k*.75, y+.68, z+.615), .065, n=12)], '#a8e0f0', res=.45)
    W.box((x-1.15, y+1.28, z-.05), (1.3, .72, .8), '#fff2dc', 'architecture'); W.box((x-1.15, y+1.68, z-.05), (1.52, .08, 1.0), CO, 'trim'); [W.box((x-1.55+k*.4, y+1.34, z+.36), (.26, .28, .02), '#8cc8e0', 'trim') for k in range(3)]
    W.cyl((x-1.15, y+1.7, z-.1), .17, .55, '#f4d48c', prof='trim', res=.5); W.cyl((x-1.15, y+2.05, z-.1), .175, .14, BL, prof='trim', res=.5)
    W.cyl((x+.75, y+.9, z), .055, 2.5, '#c49464', prof='wood', res=.4); W.add([cap((x+.75, y+3.1, z), (x+2.2, y+1.25, z), .012), cap((x+.75, y+3.1, z), (x-.5, y+1.75, z), .012)], CR, res=.25); W.add([cap((x+.75, y+1.35, z), (x+1.9, y+2.35, z), .035)], '#c49464', res=.35)
    W.add(extr([(0, 0), (.5, .08), (0, .24)], .014, (x+.79, y+3.12, z)), YE, res=.4); [crate2(x+1.0+k*.5, z+.05, .4, y=y+.9, c=('#f0a48c', '#e8bc84')[k]) for k in range(2)]
ship(.75, -4.35); [W.add([cyl((x, 0, -2.85), (x, .26, -2.85), .09, .075), ell((x, .29, -2.85), .11, .05, .11)], '#5a7088', res=.5) for x in (2.1,)]; [lifering(W, x, .16, -2.93, .15, c) for x, c in ((-.5, CO), (1.6, BL))]
# khung chuông sương và loa sương
bx, bz = 2.75, -2.1; W.add([cap((bx+s*.42, .0, bz), (bx+s*.30, 1.65, bz), .045) for s in (-1, 1)]+[cap((bx-.42, 1.62, bz), (bx+.42, 1.62, bz), .045), cap((bx-.37, .72, bz), (bx+.37, .72, bz), .03)], CR, 'wood', res=.4); W.add(lathe([(.0, .33), (.08, .31), (.13, .2), (.16, .06), (.20, 0), (.17, .0), (0, .04)], (bx, 1.16, bz)), metal('#e8b444', '#fff2b8', '#a8743c'), res=.6); W.ball((bx, 1.14, bz), .045, '#8a6248', res=.35); W._roof(bx-.5, bx+.5, bz+.28, bz-.28, 1.68, 2.0, 'x', .1, 'shingle', '#4a96b0', ridge=BL); W.block(bx, bz, .45, .12)
hx, hz = 3.75, -1.85; W.cyl((hx, 0, hz), .06, 1.0, '#5a86a8', prof='trim', res=.4); W.add([cyl((hx+.1, 1.05, hz-.1), (hx-.18, 1.1, hz+.28), .05, .22, n=20)], '#f4c04c', res=.6); W.add([cyl((hx-.165, 1.097, hz+.26), (hx-.182, 1.1, hz+.284), .19, n=20)], '#c86a4c', res=.6); W.add([box((hx+.08, 1.03, hz-.08), .12, .1, .12, .03)], BL, res=.45); W.block(hx, hz, .14)
crate2(4.55, -1.35, .48, c='#8cc0d0', yaw=-8); crate2(5.1, -1.5, .46, c='#e8bc84', yaw=5); crate2(4.75, -1.42, .38, y=.49, c='#f4c868', yaw=10); W.lamp(-1.9, -2.55, 2.1, '#3f7c98'); W.lamp(6.0, -2.3, 2.1, '#3f7c98'); buoy(W, 3.95, -2.6, None or 0, 1.0)
lx, lz = 5.0, -7.4; W.clay([([ell((0, .1, 0), 1.35, .55, .95), ell((-.9, .05, .3), .6, .4, .5), ell((.95, .0, .25), .55, .35, .5)], lambda P, n: mix('#7e90b4', '#e8e0d8', ss(n[:, 1]+nz3(P, 3)*.4, -.5, .8)))], (lx, -.2, lz), 0, voxel=.1, tris=420, prof='stone', clay_amp=.04)
def lhc(P, n): t = P[:, 1]; return np.where(((t > 1.05) & (t < 1.65) | (t > 2.25) & (t < 2.75))[:, None], hexrgb('#e8705c'), hexrgb('#fffaf2'))
W.add(lathe([(0, 0)]+[(.56, 0)]+[(.54-.018*k, .2+.2*k) for k in range(15)]+[(0, 3.05)], (lx, .25, lz), n=18), lhc, 'architecture', res=.7); W.cyl((lx, 3.05, lz), .40, .08, '#3f6c8c', res=.5); W.add(cyl((lx, 3.12, lz), (lx, 3.54, lz), .225), '#fff0b0', 'glow', res=.5); W.add(lathe([(.34, 0), (.30, .05), (0, .36)], (lx, 3.54, lz)), BL, 'trim', res=.5); W.box((lx, .75, lz+.54), (.3, .55, .06), BL, 'trim'); W.mark('haidang', lx, 3.3, lz+.3)
for p in ((-4.4, .15, -6.6, 2.2, .45), (-.6, .05, -7.4, 2.6, .5), (4.0, .0, -5.6, 2.0, .35), (2.2, .5, -10, 3.4, .7), (-7.2, .3, -9, 3.0, .7), (6.9, .2, -8.5, 2.6, .6), (-3.6, 1.5, -14, 4.2, .9), (4.4, 2.0, -17, 4.6, .9)): fog(*p)
fishboat(W, -3.7, -5.2, -.2, 2.2, '#3f86b8', '#e8604c', 10); buoy(W, 3.6, -4.9, -.16, 1.2)
W.tree(-6.9, -2.9, 1.0); shr(W, -6.4, -1.0, .4, fl='#f8c0d0'); palm(W, 6.9, -2.6, 1.05); pt(W, -3.35, -.62, .18, .28, '#4a88a6', fl='#ffd85a') if False else None; pt(W, 1.75, -2.55, .18, .28, '#e8a878', fl='#f29eb6')
# ── c · góc sân chơi: sân khấu bánh quy khổng lồ, đu quay ngựa gỗ, vòng đu
W.zone('c')
W.paving(-3.8, 3.8, -3.4, -.05, 'floortile', '#ffe6d4')
W.box((0, .06, -1.35), (3.38, .12, 1.46), '#4a94b0', 'trim', r=.03); W.box((0, .145, -1.35), (3.26, .05, 1.34), '#fff0d4', 'trim'); W.mark('sankhau', 0, .17, -1.35); W.block(0, -1.35, 1.70, .74); bulbs([(-1.6+k*.2, .06, -.615) for k in range(17)], .03)
for s in (-1, 1):
    P0 = [(s*2.3, .1+.21*k, -2.55) for k in range(12)]
    for k in range(11): W.add([cyl(P0[k], P0[k+1], .085, n=14)], (CO, CR)[k % 2], 'trim', res=.45)
    W.ball((s*2.3, 2.52, -2.55), .14, YE, res=.5); W.block(s*2.3, -2.55, .1); W.box((s*2.3, .05, -2.55), (.36, .1, .36), BL, 'trim')
ar = [(2.3*math.cos(t), 2.42+.46*math.sin(t), -2.55) for t in np.linspace(0, math.pi, 13)]; W.add([tube(ar, .05)], TE, 'trim', res=.45); bulbs([(p[0], p[1]+.02, p[2]+.07) for p in ar], .04); W.sign('Bánh Quy Khổng Lồ', (0, 2.80, -2.50), 2.1, .34, bg='#4a90a8', edge='#2f6c80')
def nguagan(x, z, r=1.25, wh=1.55, h=.75, n=12):   # đu quay ngựa gỗ
    W.cyl((x, 0, z), r*1.02, .14, '#fff0dc', prof='stone', res=.7); W.add([ring((x, .14, z), r*1.0, .04, n=26)], YE, res=.5); W.cyl((x, .14, z), .26, wh, '#8cc8d8', prof='trim', res=.6); W.block(x, z, r)
    for k in range(n):
        a, b = 2*math.pi*k/n, 2*math.pi*(k+1)/n; m = (a+b)/2; q = lambda t, R: (x+R*math.cos(t), z+R*math.sin(t)); A, B = q(a, r*1.12), q(b, r*1.12); c = (CO, CR)[k % 2]; o = (math.cos(m)*.6, 1, math.sin(m)*.6)
        W.mesh([(A[0], wh, A[1]), (B[0], wh, B[1]), (x, wh+h, z)], [(0, 1, 2)], c, 'roof', flip_to=o); W.mesh([(A[0], wh-.01, A[1]), (B[0], wh-.01, B[1]), (x, wh+h-.05, z)], [(0, 1, 2)], '#ffe8c8', 'trim', flip_to=(0, -1, 0)); W.mesh([(A[0], wh, A[1]), (B[0], wh, B[1]), (B[0], wh-.17, B[1]), (A[0], wh-.17, A[1])], [(0, 1, 2, 3)], (CR, '#4a9cb8')[k % 2], 'trim', flip_to=(math.cos(m), 0, math.sin(m)))
    W.ball((x, wh+h+.04, z), .1, YE, res=.4)
    for k, c in enumerate(('#f4c06c', '#8cb8e0', '#f4a0b0')):
        t = math.radians((35, 90, 145)[k]); p = (x+r*.72*math.cos(t), z+r*.72*math.sin(t)); horse(W, p[0], p[1], .28, 8, .62, c, CR); W.cyl((p[0], .14, p[1]), .018, wh-.1, YE, prof='trim', res=.3)
nguagan(-4.55, -2.9)
def keo(x, z, c, h=1.15, R=.25): W.cyl((x, 0, z), .03, h, CR, prof='trim', res=.35); y = h+R*.7; W.add([cyl((x, y, z-.045), (x, y, z+.04), R, n=22)], c, res=.5); [W.add([ring((x, y, z+.035), R*q, .024, axis='z', n=18)], CR, res=.35) for q in (.74, .36)]; W.block(x, z, .1)
keo(-3.3, -1.75, CO); keo(3.3, -1.75, '#4aa4c4', 1.0); keo(3.62, -2.4, YE, 1.4)
W.box((4.75, .32, -1.55), (1.1, .64, .55), CR, 'trim'); [W.box((4.75-.55+1.1*(k+.5)/7, .32, -1.27), (1.1/14, .64, .012), CO, 'trim') for k in range(7)]; W.box((4.75, .66, -1.55), (1.2, .05, .65), YE, 'trim'); W.block(4.75, -1.55, .6, .32); [W.cyl((4.75+s*.52, .66, -1.75), .025, 1.15, CR, prof='trim', res=.3) for s in (-1, 1)]; W.awning(4.75, 1.86, -1.85, 1.35, .65, '#4a9cb8', CR, .2, 8); [W.add([cyl((4.4+k*.23, .69, -1.5), (4.4+k*.23, .86, -1.5), .05, .07)], (CO, CR)[k % 2], res=.4) for k in range(4)]; W.add([ball((4.4+k*.23+dx, .88+dy, -1.5+dz), .035) for k in range(4) for dx, dy, dz in ((-.03, 0, 0), (.03, 0, .01), (0, .03, 0))], '#fff4c0', res=.35)
bong(5.35, -1.3, 1.55, (PK, '#5ab0d0', YE, CO), 6); W.cyl((5.35, 0, -1.3), .03, .85, CR, res=.3)
for s in (-1, 1): pt(W, s*3.45, -.62, .2, .32, ('#e8a878', '#4a88a6')[s > 0], fl=('#ffd85a', '#f29eb6')[s > 0])
W.bunting((-4.55, 2.28, -2.0), (-2.3, 2.5, -2.5), 8, .2); W.bunting((2.3, 2.5, -2.5), (4.75, 1.95, -1.8), 9, .2)
leu(6.9, -4.2, 1.2, 1.55, 1.35, '#8a78c0', CR); palm(W, -6.6, -3.4, 1.1); sailship(W, -4.6, -15, -.2, 1.1, '#7a5a58', '#fff6e2', 12); shr(W, 7.3, -2.0, .42, fl='#ffd85a'); shr(W, -7.2, -1.7, .42, fl='#f29eb6'); W.mark('duquay', 3.0, 0, -5.6)
W.add([cap((3.0+s*.75, 0, -5.6+q*.28), (3.0, 1.95, -5.6+q*.28), .06) for s in (-1, 1) for q in (-1, 1)], CR, 'trim', res=.5); W.block(3.0, -5.6, .8, .35); W.fence(1.6, -4.7, 4.6, -4.7, 'picket')
W.zone('all', 0); W.orchard(n=4); forest_dry(W, .6); W.mountains('soft', amp=.7)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
