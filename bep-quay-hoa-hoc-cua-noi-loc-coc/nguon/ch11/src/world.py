import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
def GR(x, z, y): k = float(ss(8.2-abs(x), 0, 1.4)); return y*(1-k)
W = World('/home/user/book/ch11', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=11, path='stones', ground=GR); W_init(W)
CR, BL, TE, CO, YE, LI, PU, GO = '#fffaf0', '#3c80a6', '#458a88', '#f0826c', '#f2b84c', '#e6def6', '#b0629c', '#e6a850'
r = random.Random(11)
W.zone('all', 0); W.water(-10.5, 10.5, -86, -13.6, y=-.16, shore=1.6)
def cu_(pts, c, n=6):   # nhiều củ hành nhỏ nhẹ: mỗi củ 30 mặt, [(x, y, z, r)]
    V, F = [], []; RG = ((.62, -.70), (1.0, -.05), (.66, .62))
    for x, y, z, q in pts:
        b = len(V); V += [(x+q*a*math.cos(2*math.pi*(k+.5*j)/n), y+q*.94*h, z+q*.9*a*math.sin(2*math.pi*(k+.5*j)/n)) for j, (a, h) in enumerate(RG) for k in range(n)]+[(x, y-q*.92, z), (x, y+q*1.12, z)]
        F += [(b+j*n+k, b+j*n+(k+1) % n, b+(j+1)*n+(k+1) % n, b+(j+1)*n+k) for j in range(2) for k in range(n)]+[(b+3*n, b+(k+1) % n, b+k) for k in range(n)]+[(b+3*n+1, b+2*n+k, b+2*n+(k+1) % n) for k in range(n)]
    V2, F2 = np.array(V), []
    for f in F:   # quay mặt ra ngoài
        p = V2[list(f)]; g = np.cross(p[1]-p[0], p[2]-p[0]); k = min(range(len(pts)), key=lambda t: sum((p.mean(0)-np.array(pts[t][:3]))**2)); F2.append(f if g @ (p.mean(0)-np.array(pts[k][:3])) > 0 else f[::-1])
    c1 = '#ffe0ee' if c in (PU,)+tuple(SHA) else '#fff0c4'; W.mesh(V, F2, lambda P, m: mix(c, c1, ss(m[:, 1]*.6+m[:, 2]*.3, .1, 1.1)*.6), 'prop', bake=False, smooth_=True)
def bo(x, y, z, L=.5, n=6, c=PU, s=1.0):   # chùm hành cột lá khô, treo
    W.add([cap((x, y, z), (x, y-L*.5, z), .012*s, .020*s)], '#d8c07c', res=.2); cu_([(x+(.045*s if k % 2 else -.045*s), y-L*.42-(L*.58)*k/(n-1), z+.02+(.02 if k % 3 == 0 else 0), .058*s) for k in range(n)], c)
def ro(x, z, c, r_=.24, h=.2, y=None, n=9, fr=.06):
    wbasket(W, x, z, r_, h, fill=None, y=y); Y = W._floor(x, z) if y is None else y; q = [(x+math.cos(k*2.4)*r_*.72*math.sqrt((k+.3)/n), Y+h*.86+.02*(k % 2)+fr*.7*(1-k/n), z+math.sin(k*2.4)*r_*.72*math.sqrt((k+.3)/n), fr*1.25) for k in range(n)]; [cu_(q[e::2], c[e]) for e in (0, 1)]
ONI, SHA = ['#e6a850', '#f0c070'], ['#b0629c', '#c884b4']
# ── a · chợ hành thím Sáu
W.zone('a')
W.paving(-7.0, 6.9, -3.6, -.12, 'paving', '#f6eadc')
W.room(-.75, -.5, w=4.7, d=2.5, h=2.2, wall=('clapboard', LI), floor=('floortile', '#eef4f0'), roof=('tiles', '#58a4b4'), rtype='gable', rh=3.35, back_window=[(-1.45, 1.5, .8, .72), (1.05, 1.5, .8, .72)], side=.5, beam='#4a94b0', ridge='#3c7c94'); ZB = -3.0+.04
W.sign('Chợ hành thím Sáu', (-.75, 2.52, .0), 2.35, .36, bg='#9a6cc0', edge='#70489a')
YC = counter(W, -.05, -2.7, w=1.7, h=.74, col='#5fa8bc', doors=4, d=.48); tilewall(W, -.25, .96, ZB, 2.9, .32, '#ffffff', '#d8c4ee'); stove(W, -1.55, -2.66, '#4a8aa6', w=.9, pipe=2.0)
W.add(lathe([(.17, 0), (.20, .03), (.20, .24), (.215, .25), (.215, .27), (0, .27)], (-1.62, .84, -2.6)), '#f0826c', res=.6); W.add([ell((-1.62, 1.12, -2.6), .19, .035, .19), ball((-1.62, 1.17, -2.6), .03)], '#fff0d0', res=.5)   # nồi súp có nắp
W.curtain(-2.2, 1.5, ZB, .8, .72, YE); W.curtain(.3, 1.5, ZB, .8, .72, YE); potrail(W, -1.72, -.2, 1.92, ZB, 'plhp'); W.clock(-.38, 1.32, ZB, .13, CO)
jars(W, -.5, YC, -2.82, cols=('#f2b84c', '#8cc26c', '#b08ad0')); vz(W, .62, YC, -2.78, '#5a9cb4', '#ffd85a', 1.0); bowl(W, .22, YC, -2.66, .13, '#4a94b0', '#e6a850'); W.shelf(1.15, -2.82, .62, 1.2, .3, 3, fill='jars', col='#e8c898'); W.shelf(-2.72, -2.82, .6, 1.2, .28, 3, fill='boxes', col='#e8c898')
W.table(-.55, -1.32, 2.0, .7, .53, col='#f0cfa0', leg='#4a94b0', id='ban'); rug2(W, -.75, -.76, 2.9, .4, '#b493de', '#fff2dc', '#4a94a8'); lampL(W, -1.5, 1.78, -1.5, CO, .3); lampL(W, .3, 1.78, -1.5, CO, .3); stool(W, -2.1, -1.85, CO, .34)
board(W, -.55, .53, -1.22, .58, .36); ro(-2.62, -.98, ONI, .2, .22); ro(1.28, -2.38, SHA, .18, .2, fr=.045)
W.bunting((-3.05, 2.02, -.42), (1.55, 2.02, -.42), 12, .16)
for x in (-2.72, 1.22): bo(x, 2.05, -.62, .62, 6, PU)
# bên phải: Kính Mờ và giàn hành phơi
W.mark('gia', 2.55, .02, -.72)
for x in (3.65, 6.05): W.cyl((x, 0, -1.7), .05, 1.75, '#fffaf0', prof='trim', res=.35); W.block(x, -1.7, .08)
for y in (1.72, .98): W.add([cap((3.5, y, -1.7), (6.2, y, -1.7), .035)], '#4a94b0', 'trim', res=.35)
for i in range(6): bo(3.92+.38*i, 1.72, -1.66, .58, 6, (PU, GO)[i % 2], 1.15); bo(3.92+.38*i, .98, -1.66, .5, 5, (GO, PU)[i % 2], 1.1)
W.block(4.85, -1.7, 1.2, .12); W.awning(4.85, 2.2, -1.98, 2.9, .62, '#f0826c', CR, drop=.24, n=11)
for x, z, c, k in ((4.0, -.98, ONI, .24), (4.62, -.86, SHA, .24), (5.24, -.98, ONI, .24)): ro(x, z, c, k, .2, fr=.05 if c is SHA else .065)
W.crate(5.9, -.95, .42, col='#5aa0bc'); ro(5.9, -.95, ['#e8483c', '#f0704c'], .17, .12, y=.40, fr=.035); W.sack(6.5, -1.3, .4, col='#f2dcf0') if False else None
# bên trái: sạp sọc, xe đạp thồ hành
stall(W, -4.75, -1.35, 1.9, .8, .6, '#4a9cc0', CR)
for i, c in enumerate((ONI, SHA, ['#8cc84c', '#a8d868'])): ro(-5.32+.57*i, -1.72, c, .21, .14, y=.60, fr=.055)
bo(-5.45, 1.95, -1.7, .5, 5, GO); bo(-4.05, 1.95, -1.7, .5, 5, PU); W.sign('Hành tây · Hành tím', (-4.75, .34, -1.27), 1.5, .26, bg='#f0826c', edge='#b85a4c')
W.crate(-3.55, -1.0, .36, col='#f2b84c'); ro(-3.55, -1.0, SHA, .14, .1, y=.34, fr=.04)
W.crate(-6.3, -1.0, .42, col='#5aa0bc'); pt(W, 3.2, -1.25, .2, .32, '#3f86a4', fl='#f27a90'); pt(W, -3.42, -.35, .2, .32, '#3f86a4', fl='#ffd85a')
# phía sau: dãy sạp khác, nhà, dừa
for x, c in ((-3.6, '#f2b84c'), (4.3, '#58a4b4')): stall(W, x, -5.0, 1.9, .8, .6, c, CR); [W.add(ell((x-.5+.5*i, .66, -5.35), .2, .13, .2), q, res=.4) for i, q in enumerate((GO, PU, '#ee5a44'))]
folk(W, -3.6, 0, -5.9, '#5a9cc0', '#f4dca0', 1.7); folk(W, 4.4, 0, -5.9, CO, '#f4dca0', 1.7)
W.house(-6.6, -6.6, w=3.0, d=2.8, wh=2.1, rh=3.5, wall=('plaster', '#fff0d0'), roof=('tiles', '#ec8a74')); W.door(-6.0, -6.6, .8, 1.6, BL); W.window(-7.2, 1.25, -6.6, .7, .8, shutters=TE)
W.house(1.9, -7.4, w=2.8, d=2.6, wh=2.2, rh=3.7, axis='x', wall=('plaster', '#d8ecf2'), roof=('tiles', '#ec8a74')); W.window(1.4, 1.4, -7.4, .7, .8, shutters='#e0895c'); W.door(2.5, -7.4, .75, 1.6, '#c86a50')
palm(W, 3.1, -3.5, 1.1); palm(W, -7.4, -2.8, 1.1); W.tree(7.4, -3.4, 1.0); W.tree(-4.9, -7.8, 1.15)
# ── b · ruộng hành ven biển
def la(V, F, c): W.mesh(V, F, c, 'foliage', bake=False, smooth_=True, flip_to=(0, .25, 1))   # lá chỉ cần mặt nhìn về phía bé
W.zone('b'); W.clear(-8.0, 8.0, -13.0, -.05)
SOIL = lambda P, n: mix('#b8845c', '#ecc896', ss(n[:, 1]+nz3(P, 5)*.5, -.2, 1.0))
W.mesh([(-8, .006, -.1), (8, .006, -.1), (8, .006, -13), (-8, .006, -13)], [(0, 1, 2, 3)], '#ecd2a4', 'stone', 'sand', flip_to=(0, 1, 0))
V_, F_, BU = [], [], []
def cay(x, z, s, nb=6):   # một bụi hành: lá ống xanh, củ tím ló khỏi đất
    for k in range(nb):
        a = k*6.28/nb+r.uniform(-.3, .3); L = r.uniform(.26, .38)*s; w = .017*s; o = .10*s; dx, dz = math.cos(a), math.sin(a)*.7; b = len(V_)
        V_.extend([(x-w, .10, z), (x+w, .10, z), (x+dx*o*.7+w, .10+L*.62, z+dz*o*.7), (x+dx*o*.7-w, .10+L*.62, z+dz*o*.7), (x+dx*o*1.7, .10+L, z+dz*o*1.7)]); F_.extend([(b, b+1, b+2, b+3), (b+3, b+2, b+4)])
def luong(x, z1, z0, n=9, m=6):   # luống đất dài, lưng tròn
    P_, Q = [], []
    for j in range(n+1):
        t = j/n; z = z1+(z0-z1)*t**1.4; e = min(1, .35+t*6, .35+(1-t)*6)
        for i in range(m+1): a = math.pi*i/m; P_.append((x-.38*math.cos(a)*e, .01+.12*math.sin(a)*e, z+(.10*math.sin(a) if j == 0 else 0)))
    for j in range(n):
        for i in range(m): b = j*(m+1)+i; Q.append((b, b+1, b+m+2, b+m+1))
    W.mesh(P_, Q, SOIL, 'stone', flip_to=(0, 1, 0), smooth_=True)
for i, x in enumerate(np.arange(-7.3, 7.6, 1.04)):
    z1 = -3.6 if x < 1.2 else -.62
    if x > 6.6: z1 = -1.9
    luong(x, z1, -12.6); z = z1-.28
    while z > -12.2: s = r.uniform(.95, 1.15)*1.25; cay(x-.13, z, s, 5 if z > -5 else 3); cay(x+.13, z-.14, s*.95, 5 if z > -5 else 3); (z > -6) and BU.append((x+.02, .125, z+.05)); z -= .44 if z > -5 else .8
la(V_, F_, lambda P, n: mix('#2f9458', '#b4e468', ss(P[:, 1], .10, .50)))
dots(W, BU, .045, PU)
W.room(-1.8, -.62, w=4.9, d=1.95, h=2.05, wall=('clapboard', '#d4eee4'), floor=('deck', '#ffffff'), roof=('shingle', '#f09a86'), back_window=[(-1.6, 1.32, .8, .66)], side=False, posts=CR, beam='#4a94b0'); ZN = -2.57+.04
W.table(-1.55, -1.05, 2.05, .66, .54, col='#f0cfa0', leg='#4a94b0', id='banthu'); [board(W, x, .54, -.98, .40, .30, 0, c) for x, c in ((-2.2, '#5aa4c0'), (-.92, '#f09a80'))]
W.add([cap((-4.1, 1.86, -2.2), (.5, 1.86, -2.2), .025)], '#d8a468', 'wood', res=.35); [bo(-2.45+.40*i, 1.86, -2.18, .56, 6, (PU, GO)[i % 3 == 1], 1.1) for i in range(7)]
W.shelf(.2, -2.36, .62, 1.05, .28, 3, fill='boxes', col='#e8c898'); W.shelf(-3.98, -2.36, .5, 1.3, .28, 3, fill='boxes', col='#e8c898'); W.curtain(-3.4, 1.32, ZN, .8, .66, CO); W.picture(-1.0, .92, ZN, .4, .3, 'sea') if False else None; lampL(W, -1.55, 1.66, -1.4, YE, .26)
ro(-3.95, -1.95, SHA, .2, .2, fr=.05); cone_hat(W, -.25, 1.4, ZN+.1, .16); cone_hat(W, -.62, 1.22, ZN+.1, .14)
W.sign('Ruộng hành thím Sáu', (-1.8, 2.36, .06), 2.3, .34, bg='#458a88', edge='#2f6664')
W.sign('Hành tím', (3.7, .50, -.42), .8, .24, post=True, bg='#9a6cc0', edge='#70489a')
for x, z in ((-6.6, -1.3), (-5.6, -1.5), (-6.2, -2.1), (-5.3, -2.3), (-7.2, -1.9)):   # chiếu phơi hành tím đã nhổ
    W.box((x, .03, z), (.82, .025, .46), '#f6e0a4', 'trim'); [W.add([ell((x-.28+.14*i, .085, z+.10*(1 if i % 2 else -1)), .055, .05, .05)], PU, res=.28) for i in range(0)]; cu_([(x-.28+.14*i, .085, z+.10*(1 if i % 2 else -1), .058) for i in range(5)], PU); W.box((x+.02, .055, z), (.6, .03, .12), '#a8cc6c', 'trim')
W.block(-6.3, -1.8, 1.1, .7)
W.add([box((0, .30, 0), .26, .10, .34, .03)], '#4a94b0', at=(-5.35, 0, -.75), yaw=70, res=.5); cu_([(-5.35+.13*p, .44, -.75+.10*q, .095) for q in (-1, 1) for p in (-1.6, 0, 1.6)]+[(-5.35+.1*p, .53, -.75, .10) for p in (-1, 0, 1)], PU); W.add([ring((0, .14, -.42), .13, .035, axis='x', n=12)], '#5a4a5c', at=(-5.35, 0, -.75), yaw=70, res=.4); W.add([cap((s*.2, .26, .25), (s*.24, .40, .72), .02) for s in (-1, 1)]+[cap((s*.2, .22, .3), (s*.2, 0, .34), .02) for s in (-1, 1)], '#c8925c', at=(-5.35, 0, -.75), yaw=70, res=.35); W.block(-5.35, -.75, .5, .3)
for x, z, c, s in ((2.15, -4.6, '#5a9cc0', 1.5), (4.2, -6.4, CO, 1.5), (-1.0, -6.0, '#9a7ccc', 1.5), (-5.8, -5.2, YE, 1.5)): folk(W, x, .06, z, c, None, s); W.add([cyl((x, .06+.52*s, z), (x, .06+.62*s, z), .19*s*.8, .006)], '#f4dca0', res=.4)
def wellp(x, z): W.add([cyl((x, 0, z), (x, .5, z), .42, .40, n=18)], '#e8dcd0', 'stone', 'stonewall' if False else None, res=.7); W.add([ring((x, .5, z), .40, .05, n=18)], '#4a94b0', 'trim', res=.4); W.add([cyl((x, .44, z), (x, .46, z), .36, n=18)], '#7cc8e4', 'trim', res=.5); [W.cyl((x+s*.42, .3, z), .035, 1.15, '#fffaf0', prof='trim', res=.3) for s in (-1, 1)]; W.add([cap((x-.5, 1.45, z), (x+.5, 1.45, z), .04)], '#c8925c', 'wood', res=.35); W.cyl((x, .95, z), .09, .16, CO, res=.4); W.add([cap((x, 1.1, z), (x, 1.45, z), .01)], '#c8a468', res=.2); W.block(x, z, .45)
wellp(6.95, -1.05); [W.add([ell((x, .1, z), .1, .1, .09)], '#ec4a3c', res=.3) for x, z in ()]
fishboat(W, -4.5, -15.6, -.18, 3.0, '#3f86b8', '#e8604c', -8); sailship(W, -.8, -24, -.2, 1.3, '#7a5a58', '#fff6e2', 10)
palm(W, -7.6, -3.4, 1.1); palm(W, 7.9, -3.2, 1.05); 
# ── c · vườn hoa hành khổng lồ: tòa nhà củ hành và con mắt to
W.zone('c')
W.add([cyl((0, 0, -1.45), (0, .05, -1.45), 3.1, 3.05, n=44)], '#f8ecdc', 'stone', 'floortile', res=.8)
def be_(x, z, R, c): W.add([cyl((x, .05, z), (x, .21, z), R, R*.97, n=28)], '#fff4e0', 'stone', res=.8); W.add([cyl((x, .15, z), (x, .19, z), R*1.03, n=28)], c, 'trim', res=.8); W.block(x, z, R*.92); return .21; W.clear(-3.2, 3.2, -4.0, -.05)
YP = be_(-.55, -1.5, 1.22, '#9a6cc0'); W.mark('mohanh', -.55, YP, -1.5)
YE_ = be_(2.05, -1.35, .5, '#4a94b0'); W.mark('momat', 2.05, YE_, -1.35)
W.sign('Bên trong củ hành', (-.55, .22, -.17), 1.5, .25, bg='#9a6cc0', edge='#70489a'); W.sign('Con mắt', (2.05, .20, -.80), .78, .22, bg='#3f8ca8', edge='#2f6c88')
def hoa(x, z, h, R, c):   # bông hoa hành: quả cầu nhiều chấm hoa trên cọng dài
    W.cyl((x, 0, z), .05, h, '#6fb85c', r2=.038, prof='foliage', res=.45); W.add(ell((x, h+R*.8, z), R, R, R), lambda P, n: mix(c, '#fff0fa', ss(n[:, 1]*.5+n[:, 2]*.4+nz3(P, 11)*.5, .0, 1.1)*.75), 'foliage', res=.7); pts = []
    for k in range(16): t = math.acos(1-2*(k+.5)/16); a = k*2.4; pts.append((x+R*1.02*math.sin(t)*math.cos(a), h+R*.8+R*1.02*math.cos(t), z+R*1.02*math.sin(t)*math.sin(a)))
    bloom(W, [p for p in pts if p[2] > z+.02], R*.28, '#fffaff'); W.block(x, z, .1)
for x, z, h, R, c in ((-3.3, -2.5, 1.75, .42, '#b07cd8'), (-2.55, -3.5, 2.2, .46, '#d88cc8'), (3.35, -2.4, 1.6, .40, '#d88cc8'), (1.35, -3.6, 2.25, .46, '#b07cd8'), (2.7, -3.7, 1.85, .38, '#8c9ce0'), (-4.5, -2.2, 1.35, .36, '#8c9ce0'), (4.6, -2.0, 1.3, .34, '#b07cd8')): hoa(x, z, h, R, c)
V2, F2 = [], []
for x, z in ((-3.3, -2.5), (-2.55, -3.5), (3.35, -2.4), (1.35, -3.6), (2.7, -3.7), (-4.5, -2.2), (4.6, -2.0)):   # lá hành dài dưới gốc
    for k in range(7):
        a = k*.9+.3; b = len(V2); L = r.uniform(.6, .95); dx, dz = math.cos(a), math.sin(a)*.6; w = .045
        V2 += [(x-w, 0, z), (x+w, 0, z), (x+dx*.16+w, L*.7, z+dz*.16), (x+dx*.16-w, L*.7, z+dz*.16), (x+dx*.42, L, z+dz*.42)]; F2 += [(b, b+1, b+2, b+3), (b+3, b+2, b+4)]
la(V2, F2, lambda P, n: mix('#2f9458', '#b4e468', ss(P[:, 1], .0, .9)))
W.bunting((-3.3, 2.0, -2.3), (-1.9, 2.5, -3.3), 6, .16) if False else None
W.fence(5.3, -1.7, 6.9, -1.7, 'picket'); W.bench(-4.2, -1.15, 1.2, '#4a90b0'); W.bench(4.55, -1.1, 1.2, '#4a90b0')
W.house(5.9, -5.9, w=3.0, d=2.8, wh=2.1, rh=3.5, wall=('clapboard', '#ffe9c4'), roof=('tiles', '#58a4b4'), ridge='#3c7c94'); W.window(5.3, 1.25, -5.9, .7, .8, shutters=CO); W.door(6.6, -5.9, .8, 1.6, '#9a6cc0')
for x, c in ((-3.55, '#f29eb6'),): pt(W, x, -.55, .2, .32, '#3f86a4', fl=c)
for x, z, c in ((-6.3, -.9, ONI), (6.2, -.9, SHA)): ro(x, z, c, .26, .22, fr=.06); W.block(x, z, .25)
palm(W, -7.6, -3.4, 1.05); W.tree(7.8, -3.2, 1.1); W.tree(3.9, -7.4, 1.1); W.tree(-2.6, -8.0, 1.15); W.tree(-7.4, -5.2, 1.05)
W.zone('all', 0); W.orchard(kinds=('round',), n=5); forest_dry(W, .75, ('round',)); W.mountains('low', amp=1.5)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
