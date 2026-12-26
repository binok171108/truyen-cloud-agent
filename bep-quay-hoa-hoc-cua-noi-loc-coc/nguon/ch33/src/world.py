import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch33', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=33, path='brick', theme_over=dict(leaf=['#3f8a78', '#62a874', '#9ccb74', '#d0e48c'], ground=['#90ba62', '#a6cf70', '#80ac5c'], grass=['#cce47c', '#a2cc66', '#7cb264', '#528e52'])); W_init(W)
CR, BL, TE, CO, YE = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c'
def met(x, y, z, R, c0='#e8c07c', c1='#c08c4c'):   # mẹt tre đan treo tường / dựng, mặt tròn quay ra
    n = 22; L_ = ((0, .012), (.45, .014), (.88, .018), (.89, .036), (1.0, .036)); V_ = [(x+R*q*math.cos(2*math.pi*i/n), y+R*q*math.sin(2*math.pi*i/n), z+h) for q, h in L_ for i in range(n)]
    cx = x
    def cf(P, nn): X = P[:, 0]-(P[:, 0].min()+P[:, 0].max())/2; d = np.hypot(X, P[:, 1]-y)/R; w = (np.floor(X*22)+np.floor(P[:, 1]*22)) % 2; return np.where((d > .885)[:, None], hexrgb(c1), mix(c0, '#fbe6b4', w*.7))
    W.mesh(V_, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(L_)-1) for i in range(n)], cf, 'prop', smooth_=True, flip_to=(0, 0, 1), bake=False)
def vaiphoi(x0, x1, y, z, items):   # dây phơi khăn lọc đậu: [(x, w, h, màu)]
    W.add(tube([(x0, y, z), ((x0+x1)/2, y-.07, z), (x1, y, z)], .012), '#8a90a8', res=.3)
    for x, w, h, c in items:
        m = 9; yy = y-.03; V_ = [(x-w/2+w*i/(m-1), yy-h*j/4, z+.03*math.sin(i*1.5+j*.5)*(j/4+.2)) for j in range(5) for i in range(m)]; F_ = [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(4) for i in range(m-1)]
        W.mesh(V_, F_, lambda P, n, c=c, yy=yy, h=h: np.where((np.abs(P[:, 1]-(yy-h*.84)) < h*.10)[:, None], hexrgb(c), mix('#dfe8f2', '#fffdf6', ss(np.sin(P[:, 0]*24), -.8, .6))), 'prop', bake=False, smooth_=True, flip_to=(0, 0, 1))
def khuongo(x, y, z, w=.42, h=.20, d=.32, full=True):   # khuôn gỗ xếp chồng
    W.box((x, y+h/2, z), (w, h, d), '#e8bc80', 'wood'); W.box((x, y+h-.01, z), (w*1.06, .035, d*1.08), '#c89058', 'trim')
    if full: W.box((x, y+h+.015, z), (w*.84, .05, d*.8), '#fffdf4', 'prop')
def dau(pts, h=.52, ripe=0.):   # cây đậu nành: thân mảnh, lá chụm ba, chùm quả
    r = W.rs; V_, F_, C_ = [], [], []
    def q(p, c, f): b = len(V_); V_.extend(p); C_.extend([c]*len(p)); F_.append(tuple(b+i for i in f))
    g0, g1, pc_, st = (('#569a5c', '#acd678', '#94c06c', '#6f9c58'), ('#c49a5c', '#f0d08c', '#d4a868', '#a87c54'))[ripe > .5]
    for x, z in pts:
        y = W.h(W.x0+x, z); H = h*r.uniform(.86, 1.14)
        for k in range(3): a = r.uniform(0, 6.28); s = .10+.05*k; X, Z = x+math.cos(a)*s, z+math.sin(a)*s*.6; q([(x-.012, y-.02, z), (x+.012, y-.02, z), (X, y+H*(.72+.1*k), Z)], st, (0, 1, 2))
        for k in range(9 if ripe < .5 else 6):   # lá chụm ba
            a = 2.4*k+r.uniform(-.3, .3); t = .34+.66*(k+.5)/9; R_ = (.17-.07*t)*1.15; X, Y, Z = x+math.cos(a)*R_, y+H*t, z+math.sin(a)*R_*.75; c = mx(g0, g1, min(1, max(0, t*.9+r.uniform(-.2, .25)))); l = .085*r.uniform(.9, 1.2)
            for da in (-1.15, 0, 1.15):
                b = a+da; dx, dz = math.cos(b), math.sin(b)*.6; w = l*.42; q([(X, Y, Z), (X+dx*l*.55-dz*w, Y+.022, Z+dz*l*.55+dx*w+.02), (X+dx*l*1.15, Y-.03, Z+dz*l*1.15), (X+dx*l*.55+dz*w, Y+.022-.03, Z+dz*l*.55-dx*w+.02)], c, (0, 1, 2, 3))
        for k in range(4 if ripe < .5 else 9):   # quả đậu
            a = 2.1*k+.5; t = .28+.055*k; X, Y, Z = x+math.cos(a)*.055, y+H*t, z+math.sin(a)*.03+.045; q([(X-.014, Y+.05, Z), (X+.020, Y+.045, Z+.012), (X+.028, Y-.015, Z+.014), (X, Y-.045, Z+.006), (X-.02, Y, Z)], pc_, (0, 1, 2, 3, 4))
    X0 = W.x0; T_ = {}
    for v, c in zip(V_, C_): T_[(round(v[0], 4), round(v[1], 4), round(v[2], 4))] = c
    A = np.array([hexrgb(c) for c in C_]); from_ = np.array(V_)
    def cf(P, n):
        from mathutils import kdtree
        kd = kdtree.KDTree(len(from_)); [kd.insert(p, i) for i, p in enumerate(from_)]; kd.balance(); off = X0 if abs(np.mean(P[:, 0])-np.mean(from_[:, 0])) > 6 else 0
        return np.array([A[kd.find((p[0]-off, p[1], p[2]))[1]] for p in P])
    W.mesh(V_, F_, cf, 'foliage', bake=False, smooth_=True, flip_to=(0, .55, .83))
def luong(x0, x1, z, step=.36): return [(x0+i*step+W.rs.uniform(-.04, .04), z+W.rs.uniform(-.04, .04)) for i in range(int((x1-x0)/step)+1)]
def bunhin(x, z):   # bù nhìn đội nón
    y = W.h(W.x0+x, z); W.add([cap((x, y, z), (x, y+1.2, z), .03), cap((x-.42, y+.88, z), (x+.42, y+.88, z), .025)], '#b8865a', res=.4)
    W.add([box((x, y+.74, z), .17, .20, .09, .06), cap((x-.12, y+.88, z), (x-.40, y+.86, z), .07, .075), cap((x+.12, y+.88, z), (x+.40, y+.86, z), .07, .075)], lambda P, n: mix('#3f86b0', '#bfe4f0', ((np.floor(P[:, 1]*16)) % 2)*.75), res=.6)
    W.add([ell((x+q*.45, y+.86, z), .06, .035, .035) for q in (-1, 1)]+[ell((x, y+.52, z), .13, .06, .08)], '#f0cc78', res=.4); W.ball((x, y+1.12, z), .125, '#fbe2b4', res=.6); dots(W, [(x-.045, y+1.13, z+.118), (x+.045, y+1.13, z+.118)], .015, '#4a3440'); W.add(tube([(x-.04, y+1.075, z+.116), (x, y+1.06, z+.122), (x+.04, y+1.075, z+.116)], .007), '#c85c50', res=.3); W.add(lathe([(0, .015), (.25, 0), (.03, .16), (0, .17)], (x, y+1.18, z), n=22), '#e0a84c', res=.8); W.add([box((x, y+.93, z+.075), .13, .035, .03, .015)], '#e8604c', res=.4); W.block(x, z, .15)
# ── a · xưởng đậu trong làng, trời mờ sương: nhà mở mái ngói xanh lam, bếp chảo lớn sau vạch vàng; sân gạch cối đá bên phải, kính bên trái
W.zone('a')
W.paving(-4.3, 5.6, -3.3, -.1, 'paving', '#f6eadc')
W.room(.2, -.95, w=4.5, d=2.15, h=2.1, wall=('plaster', '#fff0cc'), floor=('floortile', '#e4eef2'), roof=('curvedtile', '#6d9cb4'), rtype='gable', rh=3.3, curve_=.45, back_window=[(-.55, 1.42, .95, .8)], side=.6, posts='#4a90a4', beam='#d8a066', ridge='#4c7c98', oh=.34); ZB = -3.10+.04
W.sign('Xưởng đậu bà Hạt Mơ', (.2, 2.34, -.52), 2.05, .33, bg='#458a88', edge='#2f6664')
# bếp gạch và chảo nước đậu lớn
W.box((1.45, .27, -2.60), (1.15, .54, .78), '#f4c8a8', 'stone', 'brick'); W.box((1.45, .56, -2.60), (1.24, .07, .86), '#fff4e0', 'stone'); W.box((1.45, .22, -2.195), (.42, .28, .03), '#6a4a4c', 'trim'); W.add([ell((1.45, .16, -2.18), .15, .06, .03)], '#ff9c4c', 'glow', res=.4); W.block(1.45, -2.6, .62, .43)
W.add(lathe([(.30, 0), (.46, .10), (.50, .15), (.47, .16), (.40, .10), (0, .07)], (1.45, .58, -2.58), n=26), '#5a7c94', res=.9); W.add([cyl((1.45, .69, -2.58), (1.45, .715, -2.58), .455, n=26)], '#fffbee', res=.8); W.mark('chao', 1.45, .72, -2.58)
W.add([cap((1.72, .72, -2.45), (2.05, 1.18, -2.72), .016)], '#b88050', res=.4); hood(W, 1.45, 1.62, ZB, 1.15, '#dcecf0', '#5a9cb0')
W.box((1.63, .057, -1.40), (1.40, .012, .07), '#ffc83c', 'trim'); W.box((.94, .057, -1.76), (.07, .012, .74), '#ffc83c', 'trim')
# tường sau: mẹt tre, giá khuôn, giá gỗ
for x, y, R in ((.72, 1.72, .20), (.42, 1.28, .15), (-1.42, 1.78, .19)): met(x, y, ZB, R)
W.curtain(-.35, 1.42, ZB, .95, .8, '#7cc0cc'); W.shelf(-1.42, -2.86, 1.0, 1.24, .34, 2, fill='none', col='#d8a468')
khuongo(-1.64, .70, -2.84, .38, .17, .28); khuongo(-1.18, .70, -2.84, .38, .17, .28); [W.add([cyl((x, 1.27, -2.86), (x, 1.40, -2.86), .07, .09)], c, res=.5) for x, c in ((-1.72, '#3f86a4'), (-1.5, '#f2b84c'))]; bowl(W, -1.18, 1.27, -2.86, .11, '#3f86a4', '#ffe9a8')
[W.add([cyl((-1.7+.27*k, .13, -2.82), (-1.7+.27*k, .33, -2.82), .10, .12)], c, res=.5) for k, c in enumerate(('#e8bc80', '#3f86a4', '#e8bc80'))]
counterY = .60; W.box((-.35, .30, -2.80), (.95, .58, .46), '#5fa8bc', 'trim'); W.box((-.35, .61, -2.80), (1.02, .05, .52), '#fffaf0', 'trim'); [W.box((-.58+.46*k, .32, -2.56), (.38, .42, .02), '#7cc0d0', 'trim') for k in range(2)]; W.block(-.35, -2.8, .5, .27)
khuongo(-.56, .64, -2.80, .36, .17, .28); W.add([cap((-.15, .66, -2.8), (-.10, 1.0, -2.86), .014), cap((-.08, .66, -2.78), (-.02, .95, -2.84), .014)], '#b88050', res=.3); W.add([cyl((-.11, .635, -2.8), (-.11, .80, -2.8), .065, .075)], '#e87a64', res=.5)
W.clock(.10, 1.86, ZB, .13, CO); lampL(W, -.55, 1.72, -1.7, YE, .34); lampL(W, 1.0, 1.72, -1.7, YE, .34); garlic(W, 1.98, 1.98, -.98, 5); herbs(W, -1.6, 1.98, -.98, '#6fae62', 1.1)
W.table(-.15, -1.42, 1.75, .62, .54, col='#f0cfa0', leg='#5a9cb0', id='ban'); stool(W, -1.32, -1.75, CO, .34); W.lantern(-2.25, 1.70, -.66, .12, '#f0705c'); W.lantern(2.65, 1.70, -.66, .12, '#f0705c')
jar(W, 2.22, .05, -2.72, .17, .40, '#4a94a8', '#fff4dc')
# sân cối đá
W.mark('coi', 3.85, .015, -.92); W.block(3.85, -.92, .40); W.mark('xo', 3.85, .015, -.32); W.block(3.85, -.32, .15)
for x, z, r_, h, c in ((3.15, -2.45, .30, .66, '#b8805c'), (3.80, -2.62, .34, .76, '#4a94a8'), (4.50, -2.50, .30, .66, '#b8805c')): jar(W, x, 0, z, r_, h, c, '#ffe9c8', lid='#d8a468'); W.block(x, z, r_)
W.pot(5.05, -1.55, .2, .3, '#e08a5c', fl='#ffd85a'); wbasket(W, 5.25, -.62, .20, .20, '#d8a868', '#ffd870'); W.sack(4.95, -1.05, .40)
vaiphoi(2.95, 5.55, 1.72, -3.05, ((3.45, .46, .62, '#5fa4c8'), (4.10, .50, .74, '#f08a74'), (4.78, .46, .62, '#5fa4c8'))); [W.cyl((x, 0, -3.05), .035, 1.78, '#d8a066', res=.4) for x in (2.95, 5.55)]
W.fence(5.7, -2.3, 7.4, -2.3, 'bamboo'); bam(W, 6.2, -3.3, 1.1, 5)
# bên trái: kính, giậu, ao nhỏ, nhà hàng xóm
W.mark('gia', -3.35, .02, -.78); W.fence(-6.8, -2.0, -4.55, -2.0, 'bamboo'); pt(W, -4.75, -.80, .19, .30, '#3f86a4', fl='#f29eb6'); pt(W, -5.25, -1.15, .20, .30, '#e08a5c', fl='#ffd85a')
W.house(-5.3, -3.4, w=2.9, d=2.6, wh=2.0, rh=3.3, axis='x', wall=('plaster', '#d6ecec'), roof=('curvedtile', '#e8886c'), curve_=.4, ridge='#c0604c'); W.door(-5.8, -3.4, .8, 1.6, BL); W.window(-4.75, 1.2, -3.4, .62, .72, shutters=TE, glow=True)
banana = [W.tree(x, z, s, 'banana') for x, z, s in ((-2.9, -3.3, .95), (-7.3, -3.0, .9))]; hen(W, -5.4, -.85, 25, '#fff6ea', 1.1); shr(W, -3.5, -2.6, .42, fl='#f29eb6'); W.tree(2.9, -4.7, 1.05); W.tree(7.6, -4.2, 1.1); W.tree(-2.3, -5.2, 1.1)
# ── b · ruộng đậu nành: chòi lá bốn cột không vách, luống xanh bên trái, luống chín vàng bên phải và phía sau, bù nhìn, nong phơi
W.zone('b')
def choi(x0, x1, zf, zb, h, rh):
    W.mesh([(x0-.12, .07, zf+.10), (x1+.12, .07, zf+.10), (x1+.12, .07, zb-.10), (x0-.12, .07, zb-.10)], [(0, 1, 2, 3)], '#ffffff', 'wood', 'deck', flip_to=(0, 1, 0)); W.box(((x0+x1)/2, .03, zf+.11), (x1-x0+.26, .09, .06), '#a8704a', 'wood'); W.deck(x0-.12, x1+.12, zb-.1, zf+.1, .07); W.clear(x0-.2, x1+.2, zb-.2, zf+.2)
    for x in (x0, x1):
        for z in (zf, zb): W.cyl((x, 0, z), .06, h+.05, '#e0b070', prof='trim', res=.6); W.block(x, z, .1); [W.add([hoop((x, y, z), .066, .012, 'y', 10, 4)], '#a8743c') for y in (.5, 1.0, 1.5)]
    for z in (zf, zb): W.box(((x0+x1)/2, h+.03, z), (x1-x0+.4, .10, .10), '#c8925c', 'trim')
    W._rp = 'roofo'; W._roof(x0, x1, zf, zb, h+.06, rh, 'x', .42, 'thatch', '#f4e8cc', thick=.16, curve_=.2, ridge='#c8963c', trimcol='#c8925c'); W._rp = 'roof'
    for y in (.42, .78): W.add([cap((x0, y, zb), (x1, y, zb), .028)], '#d8a868', res=.4)
    for k in range(9): x = x0+(x1-x0)*(k+.5)/9; W.add([cap((x, .08, zb), (x, .80, zb), .02)], '#e8c07c', res=.35)
    W.block((x0+x1)/2, zb, (x1-x0)/2, .06)
choi(-1.45, 1.75, -.80, -2.55, 2.02, 3.05)
W.sign('Ruộng đậu nành', (.15, 2.12, -.26), 1.55, .30, bg='#458a88', edge='#2f6664')
W.table(.15, -1.18, 2.1, .72, .52, col='#f0cfa0', leg='#5a9cb0', id='banthu')
for k, (t, c, e) in enumerate((('Nước ấm', '#3c86b0', '#2c6484'), ('Nước chua', '#c88a1c', '#946414'))): W.sign(t, (.15+(k*2-1)*.52, .405, -.775), .72, .165, bg=c, edge=e)
met(-1.05, 1.55, -2.49, .20); met(1.35, 1.55, -2.49, .20); W.wallshelf(.15, 1.18, -2.56, 1.0, 'jars'); lampL(W, .15, 1.72, -1.7, YE, .3); bulbline(W, (-1.45, 1.98, -.72), (1.75, 1.98, -.72), 9, .16); herbs(W, 1.45, 1.96, -.84, '#e0a84c', 1.1); herbs(W, -1.18, 1.96, -.84, '#e0a84c', 1.1)
stove2 = (W.box((1.28, .26, -2.18), (.52, .40, .46), '#f4c8a8', 'stone', 'brick'), W.box((1.28, .48, -2.18), (.58, .05, .52), '#fff4e0', 'stone')); noi_ = W.add(lathe([(.10, 0), (.19, .06), (.20, .16), (.18, .17), (0, .15)], (1.28, .505, -2.18), n=18), '#5a7c94', res=.6); W.add([cyl((1.28, .655, -2.18), (1.28, .672, -2.18), .175, n=16)], '#fffbee', res=.5); W.mark('noinong', 1.28, .7, -2.18); W.block(1.28, -2.18, .3)
W.box((-1.12, .22, -2.18), (.42, .30, .36), '#5fa8bc', 'trim'); jug(W, -1.12, .37, -2.18, 1.1, '#fff4dc')
# luống đậu
G = [p for z in (-1.15, -1.62, -2.10, -2.60) for p in luong(-4.7, -1.95, z)]; G = [p for p in G if not (abs(p[0]+3.35) < .30 and abs(p[1]+1.62) < .3)]; dau(G, .50, 0); [W.block(-3.3, z, 1.4, .12) for z in (-1.15, -1.62, -2.10, -2.60)]
R1 = [p for z in (-1.75, -2.25, -2.75, -3.25) for p in luong(2.55, 6.9, z)]; dau(R1, .52, 1); W.block(4.7, -2.5, 2.3, .85)
R2 = [p for z in (-3.45, -4.05, -4.65) for p in luong(-6.2, 1.9, z, .50)]; dau(R2, .56, 1)
dau([p for z in (-1.3, -1.9, -2.5) for p in luong(-7.4, -5.3, z)], .50, 0)
for x0, x1, zs in ((-4.85, -1.85, (-1.15, -1.62, -2.10, -2.60)), (2.45, 7.0, (-1.75, -2.25, -2.75, -3.25))): [W.add([ell(((x0+x1)/2, .0, z), (x1-x0)/2, .07, .17)], '#b88460', 'stone', res=.8) for z in zs]; W.clear(x0, x1, min(zs)-.2, max(zs)+.2)
W.clear(-6.4, 2.0, -4.9, -3.2); W.clear(-7.5, -5.2, -2.7, -1.1)
bunhin(-3.35, -1.62)
# nong phơi hạt vàng, bó cây khô, xe kéo
W.add([cyl((3.35, .02, -.88), (3.35, .07, -.88), .58, .62, n=28)], '#d8a45c', res=.8); W.add([cyl((3.35, .055, -.88), (3.35, .085, -.88), .54, n=26)], lambda P, n: mix('#f0bc48', '#fff0a8', ss(nz3(P, 60, 2), -.25, .35)), res=.8); W.add([ell((3.35, .085, -.90), .26, .10, .20)], lambda P, n: mix('#f0bc48', '#fff0a8', ss(nz3(P, 60, 2), -.25, .35)), res=.7); W.block(3.35, -.88, .62)
wbasket(W, 4.35, -.98, .20, .22, '#d8a868', '#ffd870'); W.sack(4.85, -1.15, .42); pt(W, 2.12, -.62, .18, .28, '#3f86a4', fl='#ffd85a'); pt(W, -1.82, -.62, .18, .28, '#3f86a4', fl='#f29eb6')
W.house(5.9, -6.0, w=3.0, d=2.6, wh=2.0, rh=3.3, axis='x', wall=('plaster', '#fff0cc'), roof=('curvedtile', '#e8886c'), curve_=.4, ridge='#c0604c'); W.window(5.3, 1.2, -6.0, .65, .72, shutters=TE); W.door(6.5, -6.0, .8, 1.6, BL); W.tree(3.2, -5.6, 1.1); W.tree(-7.8, -4.0, 1.1); W.tree(8.3, -4.4, 1.1); W.tree(-3.6, -6.2, 1.05); bam(W, 7.5, -1.6, 1.0, 5)
# ── c · khuôn ép đậu khổng lồ trên bệ gạch: hai trụ dẫn, vách sau xanh nước, máng chảy ra xô
W.zone('c')
W.paving(-3.6, 3.6, -3.1, -.1, 'brick', '#ffd8bc')
W.box((0, .06, -1.45), (3.7, .12, 1.75), '#fff4e0', 'stone'); W.box((0, .125, -1.45), (3.5, .03, 1.55), '#4a94b0', 'trim'); W.block(0, -1.45, 1.85, .88)
FY, ZC = .50, -1.45   # đáy khuôn, giữa khuôn
W.box((0, .31, ZC), (2.62, .34, .70), '#e8bc80', 'wood', 'planks'); W.box((0, .49, ZC), (2.74, .03, .80), '#c89058', 'trim')
W.box((0, FY+.80, ZC-.33), (2.42, 1.62, .06), '#3c84a4', 'architecture'); W.add([cyl((0, FY+1.35, ZC-.36), (0, FY+1.35, ZC-.30), 1.0, n=40)], '#4f9cb4', 'architecture', res=1) if False else None
for s in (-1, 1): X = s*1.27; W.box((X, FY+.80, ZC-.02), (.12, 1.62, .66), '#e8bc80', 'wood'); W.box((X, FY+1.62, ZC-.02), (.20, .07, .76), '#c89058', 'trim')
[W.add([hoop((x, y, ZC-.295), r_, .012, 'z', 14, 4)], '#8cc8d8') for x, y, r_ in ((-.98, 1.86, .06), (-.82, 1.96, .035), (.95, 1.90, .06), (1.05, 1.76, .035), (.02, 1.98, .04))]
W.sign('Khuôn đậu phóng to', (-.30, .315, ZC+.385), 1.75, .235, bg='#458a88', edge='#2f6664')
W.box((1.02, .24, ZC+.50), (.20, .04, .42), '#3c80a6', 'trim', rot=(12, 0, 0)); [W.box((1.02+q*.10, .265, ZC+.50), (.025, .08, .42), '#3c80a6', 'trim', rot=(12, 0, 0)) for q in (-1, 1)]
W.mark('khuon', 0, FY+.005, ZC); W.mark('mang', 1.02, .24, ZC+.70); W.mark('xoto', 1.02, .015, -.40); W.block(1.02, -.40, .2)
# hai bên: dây phơi khăn, chồng khuôn, chum, hàng rào tre
for s in (-1, 1):
    xs = sorted((s*2.75, s*4.75)); vaiphoi(xs[0], xs[1], 1.78, -2.75, ((s*3.25, .50, .74, ('#f08a74', '#5fa4c8')[s > 0]), (s*3.80, .46, .60, ('#5fa4c8', '#f2b84c')[s > 0]), (s*4.32, .46, .72, ('#f2b84c', '#f08a74')[s > 0]))); [W.cyl((x, 0, -2.75), .038, 1.84, '#d8a066', res=.4) for x in xs]
    [khuongo(s*3.55+.03*k, .22*k, -2.05, .62-.05*k, .20, .46, k == 2) for k in range(3)]; W.block(s*3.55, -2.05, .34, .26); jar(W, s*4.45, 0, -1.75, .28, .62, ('#4a94a8', '#b8805c')[s > 0], '#ffe9c8', lid='#d8a468'); W.block(s*4.45, -1.75, .3)
    pt(W, s*3.2, -1.05, .19, .30, '#3f86a4', fl=('#ffd85a', '#f29eb6')[s > 0]); W.fence(*((5.2, -2.3, 7.0, -2.3) if s > 0 else (-7.0, -2.3, -5.2, -2.3)), 'bamboo'); W.tree(s*3.4, -4.4, 1.1); W.tree(s*7.3, -3.4, 1.05); shr(W, s*5.5, -1.35, .38, fl=('#f29eb6', '#ffd85a')[s > 0])
W.tree(0, -5.2, 1.2); W.tree(-1.8, -4.6, 1.0); W.tree(1.8, -4.6, 1.0); bam(W, -5.6, -3.2, 1.0, 5)
W.house(6.0, -5.4, w=3.0, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#d6ecec'), roof=('curvedtile', '#6d9cb4'), curve_=.4, ridge='#4c7c98'); W.window(5.4, 1.25, -5.4, .7, .8, shutters=CO); W.door(6.6, -5.4, .8, 1.6, BL)
W.house(-6.4, -5.6, w=3.0, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#fff0cc'), roof=('curvedtile', '#e8886c'), curve_=.4, ridge='#c0604c'); W.window(-5.8, 1.25, -5.6, .7, .8, shutters=BL)
W.zone('all', 0); W.orchard(n=6); forest_dry(W, .7, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
