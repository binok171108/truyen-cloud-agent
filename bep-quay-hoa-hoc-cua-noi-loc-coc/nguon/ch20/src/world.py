import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch20', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=20, path='board'); W_init(W)
CR, BL, TE, CO, YE, LA = '#fffaf0', '#3c80a6', '#458a88', '#f0846c', '#f2b84c', '#a890d8'
W.zone('all', 0); W.water(-60, 60, -14.5, -4.4, y=-.2, shore=1.2)
KH = lambda P, n: mix(mix('#ffb070', '#ffd4a0', ss(nz3(P, 9), -.4, .6)), '#e8604c', ss(nz3(P, 24, 3), .40, .5)*.6)
def dua_nuoc(x, z, s=1.0, n=7, y=-.2):   # dừa nước: tàu lá dựng từ mặt nước
    r = W.rs; V_, F_ = [], []
    for k in range(n):
        a = math.pi*(k+.5)/n+r.uniform(-.12, .12); L = r.uniform(1.25, 1.75)*s; dx, dz = math.cos(a), r.uniform(-.4, .4); o = len(V_)
        for i in range(6): t = i/5; q = L*.62*t**1.5; yy = y+L*(t-.22*t*t*abs(dx)*2.0); w = .20*s*math.sin(math.pi*min(1, .1+t*.9))**.7; V_ += [(x+dx*q-w*.75*abs(math.sin(a))-w*.2, yy-.05*s-w*.4*dx, z+dz*q), (x+dx*q, yy+.05*s, z+dz*q+.04), (x+dx*q+w*.75*abs(math.sin(a))+w*.2, yy-.05*s+w*.0, z+dz*q)]
        for i in range(5): c = o+i*3; F_ += [(c, c+1, c+4, c+3), (c+1, c+2, c+5, c+4)]
    W._two(V_, F_, lambda P, m: mix('#2f8a5c', '#b0e070', ss((P[:, 1]-y)/(1.5*s)+nz3(P, 5)*.25, 0, 1)))
def xuong(x, z, y=-.16, L=2.2, yaw=0, col='#a8704c', load=None, mui=None):   # xuồng ba lá chở trái cây
    def f(P, n): return np.where((P[:, 1] > .20)[:, None], hexrgb('#e8c088'), mix(col, '#c89068', ss(nz3(P*np.array([2, 14, 2]), 1), -.3, .7)))
    W.add(extr([(-L*.5, .30), (-L*.42, .10), (-L*.32, 0), (L*.32, 0), (L*.42, .10), (L*.5, .30), (L*.40, .22), (-L*.40, .22)], L*.24), f, at=(x, y, z), yaw=yaw, res=.6, bake=False)
    if load:
        c0, r = load; pts = [(q*r*1.55+(j % 2)*r*.7, .24+j*r*1.25, .02*(q % 2)) for j in range(3) for q in range(-3+j, 4-j)]; W.add([ell((px, py, pz), r, r*.85, r) for px, py, pz in pts], c0, at=(x, y, z), yaw=yaw, res=.16, bake=False)
    if mui: W.add([cap((q*L*.13, .2, 0), (q*L*.13, .74, 0), .018) for q in (-1, 1)], '#b8874c', at=(x, y, z), yaw=yaw, res=.2, bake=False); W.add(lathe([(L*.27, .70), (0, .96), (0, .92), (L*.25, .68)], n=14), lambda P, n: mix(mui, '#fffaf0', (np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-W.x0-x)*5) > 0)*1.), at=(x, y, z), res=.7, bake=False)
def nha_san(x, z, w=2.2, wall='#bfe4e0', roof_='#f0a87c', sh=BL):   # nhà sàn bên kia sông
    W.add([cyl((x+q*w*.42, -.5, z+k), (x+q*w*.42, .5, z+k), .06) for q in (-1, 0, 1) for k in (.1, -1.0)], '#a07858', 'wood', res=.2, bake=False)
    W.box((x, .5, z-.45), (w+.5, .10, 1.7), '#d8a468', 'wood'); W.box((x, 1.15, z-.55), (w, 1.2, 1.1), wall, 'architecture', 'clapboard'); W.add(extr([(-w/2-.3, 1.7), (w/2+.3, 1.7), (w*.30, 2.5), (-w*.30, 2.5)], 1.5, (x, 0, z-.5)), roof_, 'roof', 'thatch', res=.4)
    W.box((x-w*.2, 1.02, z+.02), (.42, .86, .04), sh, 'trim'); W.box((x+w*.24, 1.2, z+.02), (.5, .46, .04), '#8cc8e8', 'trim'); [W.box((x+w*.24+q*.33, 1.2, z+.03), (.14, .52, .03), sh, 'trim') for q in (-1, 1)]
def lo_dat(x, z, h=.36, r=.33):   # lò đất nung, lửa ấm trong miệng lò
    W.add(lathe(curve([(r*.80, 0), (r, h*.35), (r*1.02, h*.8), (r*1.08, h), (r*.75, h), (0, h*.9)], 2), (x, 0, z), n=22), lambda P, n: mix('#c4684a', '#f4a884', ss(n[:, 1]*.6+n[:, 2]*.4+nz3(P, 7)*.25, -.4, .9)), res=.7); y = W._floor(x, z)
    W.add([ell((x, y+h*.36, z+r*.97), .12, .085, .04)], '#7a4440', res=.5); W.add([ell((x+q*.045, y+h*.30, z+r*1.02), .035, .05+.02*(q == 0), .02) for q in (-1, 0, 1)], '#ffc84c', 'glow', res=.35); W.block(x, z, r*1.1); return y+h
def vach(x0, x1, z, y):   # vạch vàng an toàn
    W.box(((x0+x1)/2, y+.012, z), (x1-x0, .012, .09), '#ffd23c', 'trim'); [W.box((q, y+.016, z), (.10, .012, .092), '#e8604c', 'trim', rot=(0, 0, 0)) for q in np.arange(x0+.15, x1, .42)]
def met(x, y, z, r=.2, up=True, tilt=0): W.add([cyl((x, y, z), (x, y, z+.025), r, n=20)], lambda P, n: mix('#f4d49a', '#d8a460', (np.sin(P[:, 0]*90)*np.sin(P[:, 1]*90) > .1)*.5), res=.6); W.add([ring((x, y, z+.02), r, .014, axis='z', n=16)], '#b8803c', res=.4)
# ── a · bếp chiên bánh của cô Út bên sông
W.zone('a')
W.room(-.85, -.4, w=4.9, d=2.85, h=2.15, wall=('clapboard', '#d8f0ec'), floor=('deck', '#ffffff'), roof=('thatch', '#ffe0a0'), rtype='gable', rh=3.35, back_window=[(-1.45, 1.42, .85, .74), (.10, 1.42, .85, .74)], side=.42, posts='#e8b878', beam='#4a94b0'); ZB = -3.25+.04
W.sign('Bếp cô Út Phồng', (-.85, 2.44, .04), 2.1, .34, bg='#3f8ca8', edge='#2f6c88')
YC = counter(W, -2.0, -2.93, w=2.1, h=.72, col='#5fa8bc', doors=4, d=.46); tilewall(W, -2.0, .92, ZB, 2.1, .26, '#ffffff', '#ffd4b0')
jars(W, -2.8, YC, -3.0); bowl(W, -1.95, YC, -2.9, .13, CO, '#fff0dc'); vz(W, -1.55, YC, -2.98, '#5a9cb4', '#ffd85a', 1.0); board(W, -2.35, YC, -2.82, .36, .22, 6)
W.curtain(-2.3, 1.42, ZB, .85, .74, '#f6c0b0'); W.curtain(-.75, 1.42, ZB, .85, .74, '#f6c0b0'); potrail(W, .0, 1.15, 1.95, ZB, 'plsh'); W.wallshelf(.62, 1.30, ZB, 1.0, 'jars'); met(-1.52, 1.80, ZB, .19); met(-1.52, 1.36, ZB, .15); cone_hat(W, -3.02, 1.86, ZB+.02, .17); W.clock(-3.0, 1.42, ZB, .13, CO)
W.shelf(1.22, -2.98, .55, 1.0, .3, 3, fill='pots', col='#e2b480'); garlic(W, -.05, 1.9, ZB+.05) if False else None
W.table(-1.75, -1.45, 1.75, .66, .52, col='#f0cfa0', leg='#4a94b0', id='ban'); rug2(W, -1.9, -.85, 2.3, .42, '#f2a08c', '#fff2dc', '#4a94a8'); stool(W, -.62, -1.72, CO, .34); stool(W, -2.92, -1.6, '#5a86ba', .34)
jug(W, -2.42, .52, -1.62, 1.0, '#7ab8c8'); YL = lo_dat(.55, -1.75); W.mark('bepdau', .55, YL-.06, -1.75); vach(-.55, 1.5, -.62, .05)
lampL(W, -1.75, 1.72, -1.5, CO, .36); lampL(W, .05, 1.72, -1.2, YE, .36); W.bunting((-3.2, 1.98, -.36), (1.5, 1.98, -.36), 13, .16); jar(W, -3.72, 0, -.85, .24, .5, '#c87850', '#e8a878'); jar(W, -4.12, 0, -.55, .17, .36, '#4a94a8'); W.block(-3.85, -.75, .32); W.add([ell((-3.72, .51, -.85), .22, .03, .22)], '#c8965a', res=.4)
W.pier(1.9, 3.3, -7.2, -2.2, y=.05); W.paving(1.75, 4.6, -2.2, -.05, 'tiles', '#f6e2c4'); W.mark('gia', 2.68, .015, -.72); W.clear(2.0, 3.3, -1.1, -.2)
xuong(4.6, -4.9, L=2.4, yaw=6, load=('#ffb03c', .13)); xuong(1.0, -6.4, L=2.3, yaw=-8, col='#4a8ca8', load=('#5cb058', .15)); xuong(-4.9, -6.0, L=2.3, yaw=12, load=('#f0644c', .10), mui='#4a9cc4'); xuong(6.6, -7.6, L=2.6, yaw=-6, col='#5a94b0', mui='#f27a6a', load=('#ffd84a', .12))
for x, z, s in ((-6.4, -4.7, 1.0), (-5.6, -4.9, .8), (5.9, -4.8, .95), (-3.2, -7.8, .9)): dua_nuoc(x, z, s)
W.lamp(3.62, -1.95, 1.75, BL); W.bench(4.6, -1.5, 1.05, '#4a90b0'); wbasket(W, 3.85, -.75, .20, .20, '#d8a868', '#ffb03c'); wbasket(W, 4.28, -.6, .16, .16, '#d8a868', '#6cc05c'); W.block(4.0, -.7, .35, .2)
palm(W, 5.6, -2.3, 1.1); palm(W, -5.4, -2.5, 1.1); W.tree(-6.6, -2.0, .8, 'banana'); W.tree(4.75, -2.9, .7, 'banana'); pt(W, 1.78, -.25, .18, .28, '#3f86a4', fl='#f27a90'); pt(W, -4.6, -1.35, .2, .3, '#e08a64', fl='#ffd85a')
for i, (x, c) in enumerate(((-6.3, LA), (-5.9, CR), (-5.5, '#5aa8c8'), (-5.1, CO))): W.box((x, 1.02, -1.55), (.32, .46, .02), c, 'trim')
W.add([cap((-6.6, 1.27, -1.55), (-4.8, 1.27, -1.55), .02)]+[cap((x, 0, -1.55), (x, 1.32, -1.55), .03) for x in (-6.6, -4.8)], '#c8a05c', res=.25); W.block(-5.7, -1.55, .95, .08)
nha_san(-8.0, -12.4, 2.6, '#ffe0b8', '#f0a87c', TE); nha_san(-1.6, -13.0, 2.4, '#f8c8b8', '#ffd890'); nha_san(4.2, -12.6, 2.6, '#c8e8f0', '#f0a87c', CO)
# ── b · sân phơi của chú Ba Nắng: dãy giàn tre nối nhau ra tận bờ sông
W.zone('b'); W.paving(-6.3, 6.3, -3.9, -.05, 'sand', '#fbe8c0', .008); W.clear(-6.5, 6.5, -4.0, 0)
def gian(x, z, w=1.7, d=.62, y0=.40, y1=.66, n=5):   # giàn phơi nghiêng, bánh tròn xếp hàng
    W.add([rod((x+s*w*.46, 0, z+d/2), (x+s*w*.46, y0+.05, z+d/2), .022) for s in (-1, 1)]+[rod((x+s*w*.46, 0, z-d/2), (x+s*w*.46, y1+.05, z-d/2), .022) for s in (-1, 1)]+[rod((x-w/2-.05, y, k), (x+w/2+.05, y, k), .02) for y, k in ((y0, z+d/2), (y1, z-d/2))], '#c8a05c', res=.3, bake=False)
    N_ = 10; W.mesh([(x-w/2, y0+.022, z+d/2), (x+w/2, y0+.022, z+d/2), (x+w/2, y1+.022, z-d/2), (x-w/2, y1+.022, z-d/2)], [(0, 1, 2, 3)], '#f6dca4', 'wood', 'bamboo', flip_to=(0, 1, 0)); V_, F_ = [], []
    for j in range(2):
        for i in range(n):
            t = (j+.5)/2; cx, cy, cz = x-w/2+w*(i+.5)/n, y0+(y1-y0)*t+.036, z+d/2-d*t; o = len(V_); V_ += [(cx+.125*math.cos(q*2*math.pi/N_), cy-.125*math.sin(q*2*math.pi/N_)*(y0-y1)/d*1., cz-.125*math.sin(q*2*math.pi/N_)*1.) for q in range(N_)]; F_.append(tuple(range(o, o+N_)))
    W.mesh([(a, b, c) for a, b, c in V_], F_, KH, 'prop', flip_to=(0, 1, 0), bake=False); W.block(x, z, w/2, d/2)
for z, xs in ((-2.75, (-4.9, -2.7, 4.75)), (-3.7, (-3.8, -1.5, .8, 5.9, 3.6))): [gian(x, z) for x in xs]
W.add([rod((-2.15+s*.60, 0, -1.0+.34), (-2.15+s*.60, .37, -1.0+.34), .026, m=6) for s in (-1, 1)]+[rod((-2.15+s*.60, 0, -1.0-.34), (-2.15+s*.60, .60, -1.0-.34), .026, m=6) for s in (-1, 1)], '#c8a05c', res=.4); W.mark('gianvi', -2.15, .50, -1.0); W.block(-2.15, -1.0, .72, .42)
# mái bạt sọc trên bốn cột tre
def bat(x0, x1, z0, z1, y0, y1, c0, c1, n=10):
    V_, F_ = [], []; m = 6
    for i in range(n):
        a, b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n; o = len(V_)
        for j in range(m+1): t = j/m; y = y0+(y1-y0)*t-.16*math.sin(math.pi*t); V_ += [(a, y, z0+(z1-z0)*t), (b, y, z0+(z1-z0)*t)]
        F_ += [((o+2*j, o+2*j+1, o+2*j+3, o+2*j+2), i % 2) for j in range(m)]
    for k, c in enumerate((c0, c1)): W.mesh(V_, [f for f, q in F_ if q == k], c, 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True); W.mesh([(a, b-.02, c_) for a, b, c_ in V_], [f for f, q in F_ if q == k], c, 'trim', flip_to=(0, -1, -.2), bake=False, smooth_=True)
bat(-.95, 3.1, -.35, -2.95, 2.0, 2.55, '#4a9cc4', CR); W.add([rod((x, 0, z), (x, y, z), .04, m=7) for x in (-.95, 3.1) for z, y in ((-.35, 2.04), (-2.95, 2.6))]+[rod((-1.1, y, z), (3.25, y, z), .03, m=6) for z, y in ((-.35, 2.0), (-2.95, 2.55))], '#c8a05c', res=.4); [W.block(x, z, .08) for x in (-.95, 3.1) for z in (-.35, -2.95)]
W.sign('Sân phơi chú Ba Nắng', (-3.95, 1.25, -1.95), 1.95, .34, post=True, bg='#f0846c', edge='#b85a4c')
W.table(.35, -1.2, 1.9, .70, .54, col='#f0cfa0', leg='#4a94b0', id='banthu')
for x, t, bg, ed in ((-.253, 'Còn ướt', '#4a9cc8', '#2f7ca0'), (.35, 'Vừa khô', '#5cac58', '#3f8444'), (.953, 'Khô kiệt', '#ee8458', '#b85a3c')): W.sign(t, (x, .415, -.825), .54, .18, bg=bg, edge=ed)
YL = lo_dat(2.2, -1.75); W.mark('bepsan', 2.2, YL-.06, -1.75); vach(1.42, 3.0, -.62, .010)
lampL(W, .35, 2.12, -1.75, YE, .3); W.bunting((-.95, 1.98, -.33), (3.1, 1.98, -.33), 12, .14); hangpot(W, -.95, 1.55, -.2, '#ffd85a'); W.sack(-.55, -2.45, .38, col='#fbf0d8'); W.sack(-.15, -2.6, .34, col='#fbf0d8'); wbasket(W, .25, -2.5, .2, .24, '#d8a868', '#f07860')
jar(W, 3.62, 0, -1.55, .24, .5, '#4a94a8'); jar(W, 4.02, 0, -1.25, .17, .34, '#c87850', '#e8a878'); W.block(3.8, -1.4, .35); W.bench(5.2, -1.3, 1.1, '#4a90b0'); hen(W, 4.7, -.6, 200, '#e8a868', 1.15); hen(W, -4.3, -.8, 20, '#e8a868', 1.15)
met(5.2, .55, -1.42, .24); cone_hat(W, 5.6, .9, -1.4, .17)
palm(W, -6.6, -2.2, 1.15); palm(W, 6.8, -2.6, 1.1); W.tree(-5.9, -3.3, .75, 'banana'); palm(W, -.4, -4.35, 1.05); shr(W, -5.6, -1.1, .4, fl='#f29eb6'); shr(W, 6.3, -1.0, .4, fl='#ffd85a')
xuong(-3.2, -6.3, L=2.4, yaw=-6, load=('#f0644c', .10)); xuong(2.2, -6.0, L=2.3, yaw=8, col='#4a8ca8', load=('#ffb03c', .13), mui='#f27a6a'); xuong(5.8, -7.8, L=2.4, yaw=4, load=('#5cb058', .15))
for x, z, s in ((-5.6, -5.0, .95), (.6, -5.0, .7), (4.4, -4.9, .85), (7.4, -5.2, .9)): dua_nuoc(x, z, s)
nha_san(-4.4, -12.6, 2.6, '#d4ecc8', '#ffd890', BL); nha_san(1.4, -13.2, 2.3, '#ffe0b8', '#f0a87c', TE); nha_san(6.6, -12.4, 2.4, '#f8c8b8', '#ffd890', BL)
# ── c · bè tre trên sông, chiếc vợt tre khổng lồ đứng sau mô hình
W.zone('c'); W.paving(-6.4, 6.4, -4.1, -.05, 'sand', '#fbe8c0', .008)
W.mesh([(-3.1, .06, -.35), (3.1, .06, -.35), (3.1, .06, -3.1), (-3.1, .06, -3.1)], [(0, 1, 2, 3)], '#ffffff', 'wood', 'deck', flip_to=(0, 1, 0)); W.add([cyl((-3.2, .045, z), (3.2, .045, z), .055, n=10) for z in (-.35, -3.1)]+[cyl((s*3.12, .045, -.35), (s*3.12, .045, -3.1), .055, n=10) for s in (-1, 1)], '#e0b86c', 'wood', res=.7); W.deck(-3.15, 3.15, -3.15, -.30, .06); W.clear(-3.3, 3.3, -3.2, -.2); W.mark('be', 0, .06, -1.35); W.block(0, -1.30, 1.3, .62)
R, YV = 1.45, 1.80   # vợt
W.add([ring((0, YV, -2.75), R, .075, axis='z', n=40)], '#d08c44', 'trim', res=.55); st = []
for q in np.linspace(-1.2, 1.2, 9): h = math.sqrt(R*R-q*q); st += [rod((q, YV-h, -2.76), (q, YV+h, -2.76), .024, m=5), rod((-h, YV+q, -2.74), (h, YV+q, -2.74), .024, m=5)]
W.add(st, '#f6dc9c', 'trim', bake=False); W.add([cap((0, 0, -2.75), (0, YV-R, -2.75), .10)], '#4a94b0', 'trim', res=.5); W.block(0, -2.75, .5, .2); W.add([ell((q*.16, YV+R+.08, -2.72), .15, .09, .05, (0, 0, q*24)) for q in (-1, 1)]+[ell((0, YV+R+.05, -2.68), .06, .06, .05)], '#f0644c', 'trim', res=.5)
for s in (-1, 1): bam(W, s*3.55, -3.0, .85); flagpole(W, s*3.35, -1.75, 2.1, (('#f27a6a', '#ffd85a') if s < 0 else ('#5a9cc0', '#a8dc8c'))); [W.lantern(s*x, 1.78-.05*k, -2.3, .12, c) for k, (x, c) in enumerate(((2.25, '#f27a6a'), (2.75, '#ffd05a')))]; W.add([rod((s*1.9, 1.98, -2.3), (s*3.35, 2.02, -2.3), .02), rod((s*1.9, 0, -2.3), (s*1.9, 2.0, -2.3), .03)], '#c8a05c', res=.3)
W.sign('Bên trong miếng bánh', (-4.25, .98, -1.15), 1.75, .32, post=True, bg='#3f8ca8', edge='#2f6c88')
gian(4.75, -1.9, 1.5); gian(-5.6, -2.6, 1.5); W.bench(5.6, -1.0, 1.1, '#4a90b0'); jar(W, 4.0, 0, -1.0, .2, .42, '#4a94a8'); jar(W, 4.35, 0, -.75, .14, .3, '#c87850', '#e8a878'); W.block(4.15, -.9, .32); pt(W, -3.45, -.6, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, 3.45, -.6, .19, .3, '#3f86a4', fl='#ffd85a')
xuong(-2.7, -5.2, L=2.5, yaw=6, load=('#ffb03c', .13), mui='#f27a6a'); xuong(2.9, -5.4, L=2.4, yaw=-8, col='#4a8ca8', load=('#5cb058', .15), mui='#ffd05a'); xuong(.4, -7.8, L=2.4, yaw=3, load=('#f0644c', .10)); xuong(6.0, -6.8, L=2.4, yaw=10, col='#4a8ca8', load=('#ffd84a', .12)); xuong(-6.2, -7.0, L=2.4, yaw=-4, load=('#f0644c', .12))
for x, z, s in ((-5.4, -4.9, .9), (5.0, -4.8, .9), (7.6, -5.2, .9)): dua_nuoc(x, z, s)
for x, z in ((-1.2, -4.9), (1.0, -5.0), (4.0, -4.9)): lotusf(W, x, -.16, z)
palm(W, 6.7, -2.6, 1.15); palm(W, -6.9, -1.9, 1.1); W.tree(5.9, -3.4, .75, 'banana')
nha_san(-6.0, -12.6, 2.4, '#c8e8f0', '#f0a87c', CO); nha_san(-.4, -13.2, 2.6, '#ffe0b8', '#ffd890', TE); nha_san(5.4, -12.6, 2.5, '#d4ecc8', '#f0a87c', BL)
W.zone('all', 0); W.orchard(kinds=('palm', 'round'), n=3, zr=(-19, -16.5)); forest_dry(W, .28, ('palm', 'round')); W.mountains('low', amp=.8)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
