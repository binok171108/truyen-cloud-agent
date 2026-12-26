import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
def GR(x, z, y): k = float(ss(9.0-abs(x), 0, 1.4)); return y*(1-k)
W = World('/home/user/book/ch18', zones=dict(a=-12.5, b=0, c=12.5), theme='autumn', seed=18, path='dirt', ground=GR, theme_over=dict(leaf=['#3c7c78', '#7fa862', '#dcb052', '#fbdc80'], ground=['#a4bc50', '#c8d068', '#8cac48'], grass=['#e8e47c', '#bccc5c', '#8cb050', '#5f9048'])); W_init(W)
CR, BL, TE, CO, YE, GO = '#fffaf0', '#3c80a6', '#458a88', '#f0826c', '#f2b84c', '#ffd04a'
r = random.Random(18)
W.zone('all', 0); W.water(-30, -5.5, -86, -10.5, y=-.16, shore=1.6)
# ── cây bắp: thân, lá cong, cờ, trái có râu nâu (lưới tam giác nhẹ)
def bap_ruong(L_):   # [(x, z, cao, có trái)]
    V, F, S, G, E1, E2 = [], [], [], [], [], []
    for x, z, h, ear in L_:
        y = W._floor(x, z) if abs(x) < 8 else 0; S.append(cap((x, y, z), (x+.02, y+h*.9, z), .026, .014)) if z > -3.2 else None
        if z <= -3.2: b = len(V); V += [(x-.022, y, z), (x+.022, y, z), (x+.012, y+h*.9, z), (x-.012, y+h*.9, z)]; F += [(b, b+1, b+2, b+3)]
        n = 7 if z > -3.5 else 5 if z > -5 else 4
        for k in range(n):
            t = .16+.70*k/n; s = 1 if k % 2 else -1; L = r.uniform(.34, .50)*(1.12-t*.35); a = r.uniform(-.75, .75); dx, dz = s*math.cos(a), math.sin(a)*.8; w = .042; y0 = y+h*t; b = len(V)
            for q, up, ww in ((0, 0, .5), (.38, .17, 1.0), (.75, .16, .8)): V += [(x+dx*L*q, y0+up*L*2-ww*w*.55, z+dz*L*q), (x+dx*L*q, y0+up*L*2+ww*w, z+dz*L*q)]
            V.append((x+dx*L*1.08, y0-.02*L, z+dz*L*1.08)); F += [(b, b+2, b+3, b+1), (b+2, b+4, b+5, b+3), (b+4, b+6, b+5)]
        for q in (-.10, -.03, .05, .11): b = len(G); G += [(x+q*.25-.010, y+h*.86, z), (x+q*.25+.010, y+h*.86, z), (x+q*1.1, y+h*(1.02-abs(q)*.5), z+.01)]
        if ear: E1.append(ell((x+.065*ear, y+h*.50, z+.05), .050, .135, .050, (0, 0, -20*ear))); E2.append(ell((x+.118*ear, y+h*.50+.145, z+.06), .032, .050, .032, (0, 0, -20*ear)))
    W.mesh(V, F, lambda P, n: mix('#3f9450', '#b8dc62', ss(P[:, 1]+nz3(P, 5)*.25, .15, 1.75)), 'foliage', bake=False, smooth_=True, flip_to=(0, .3, 1))
    W.mesh(G, [(i, i+1, i+2) for i in range(0, len(G), 3)], '#f2cc72', 'foliage', bake=False, flip_to=(0, .1, 1))
    S and W.add(S, '#7cb452', 'foliage', res=.16, bake=False); E1 and W.add(E1, lambda P, n: mix('#7cb04a', '#dcec94', ss(n[:, 1]*.5+n[:, 2]*.6, -.2, 1)), 'foliage', res=.3, bake=False); E2 and W.add(E2, '#a8683c', 'foliage', res=.22, bake=False)
def trai(pts, s=1.0, vo=True):   # trái bắp vàng: [(x, y, z, góc nghiêng)]
    W.add([ell((x, y, z), .042*s, .105*s, .042*s, (0, 0, a)) for x, y, z, a in pts], lambda P, n: mix('#f0a42c', '#ffe06c', ss(np.sin(P[:, 1]*150/s)*np.sin(P[:, 0]*150/s)*.5+n[:, 1]*.3+n[:, 2]*.5, -.3, .9)), res=.36, bake=False)
    vo and W.add([ell((x-math.sin(math.radians(a))*-.085*s, y+.10*s*math.cos(math.radians(a)), z), .034*s, .05*s, .034*s, (0, 0, a)) for x, y, z, a in pts], '#e8dc98', res=.24, bake=False)
def chum(x, y, z, n=5, s=1.0): W.add([cap((x, y, z), (x, y-.10-.085*n*s, z), .012)], '#d8c07c', res=.2); trai([(x+(.045 if k % 2 else -.045)*s, y-.17-.095*k*s, z+.02, 160 if k % 2 else 200) for k in range(n)], s)
def dieu(x, y, z, c0, c1, s=1.0, a=0):   # con diều giấy hình thoi có đuôi
    q = math.radians(a); R = lambda u, v: (x+(u*math.cos(q)-v*math.sin(q))*s, y+(u*math.sin(q)+v*math.cos(q))*s, z)
    P_ = [R(0, .26), R(.18, .04), R(0, -.28), R(-.18, .04), R(0, .04)]; W.mesh(P_, [(4, 1, 0), (4, 3, 2)], c0, 'trim', flip_to=(0, 0, 1)); W.mesh(P_, [(4, 0, 3), (4, 2, 1)], c1, 'trim', flip_to=(0, 0, 1))
    for k in range(3): u, v = R(.03*(-1)**k, -.36-.09*k)[:2]; W.mesh([(u-.05*s, v+.03*s, z), (u+.05*s, v-.03*s, z), (u+.05*s, v+.03*s, z), (u-.05*s, v-.03*s, z)], [(0, 3, 2, 1)], (c0, c1)[k % 2], 'trim', flip_to=(0, 0, 1))
def chong(x, z, h, c0, c1, R=.2):   # chong chóng giấy trên que
    W.cyl((x, 0, z), .02, h, CR, prof='trim', res=.3)
    for k in range(6): a = k*math.pi/3; b = a+.75; W.mesh([(x, h, z+.03), (x+R*math.cos(a), h+R*math.sin(a), z+.03), (x+R*.62*math.cos(b), h+R*.62*math.sin(b), z+.05)], [(0, 1, 2)], (c0, c1)[k % 2], 'trim', flip_to=(0, 0, 1))
    W.ball((x, h, z+.05), .03, GO, res=.3)
def denl(x, y, z, c, s=1.0): W.add([ell((x, y, z), .13*s, .15*s, .13*s)], lambda P, n: mix(c, '#fff6dc', ss(np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-W.x0-x)*9), .4, 1)*.5), res=.5); W.add([cyl((x, y+.14*s, z), (x, y+.17*s, z), .05*s), cyl((x, y-.17*s, z), (x, y-.14*s, z), .05*s), cap((x, y+.17*s, z), (x, y+.36*s, z), .006)], '#f0c45c', res=.3)
# ── a · xưởng Đảo Thủ Công của cô Hồ
W.zone('a')
W.room(.75, -.42, w=5.0, d=2.75, h=2.28, wall=('plaster', '#d4ecf4'), floor=('deck', '#fff6e6'), roof=('shingle', '#f4a08c'), rtype='gable', rh=3.6, back_window=[(-1.55, 1.42, .8, .8), (1.5, 1.42, .8, .8)], side=.5, posts=CR, beam='#4a94a8', ridge='#c86c5c'); ZB = -3.17+.04
W.sign('Xưởng cô Hồ', (.75, 2.62, .02), 1.9, .36, bg='#3f94a8', edge='#2c6c80')
YC = counter(W, -.85, -2.84, w=1.5, h=.72, col='#f2b04c', top='#fff6e4', doors=3, d=.5, sink=True)
W.shelf(.72, -2.95, 1.25, 1.75, .32, 4, fill='boxes', col='#e8c492'); W.shelf(2.42, -2.92, 1.1, .85, .34, 2, fill='jars', col='#e8c492')
rolls(W, -.35, YC, -2.95, 5, .03, .4); jars(W, -1.42, YC, -2.95, cols=('#f0826c', '#ffd04a', '#5a9cc0', '#7cc48c', '#b08ad0'), r=.042, h=.11, gap=.105); W.curtain(-.8, 1.42, ZB, .8, .8, YE); W.curtain(2.25, 1.42, ZB, .8, .8, YE)
for x, y, c0, c1, a in ((-1.55, 1.95, '#f0826c', '#ffe6a0', 18), (.05, 1.62, '#5a9cc0', '#fff2dc', -14)): dieu(x, y, ZB+.03, c0, c1, .8, a)
fan(W, 2.98, 1.62, ZB+.02, .2, '#f27a6a'); W.clock(1.55-.02, 2.02, ZB, .13, CO); rolls(W, 2.72, .87, -2.9, 5, .028, .34, ('#8cd0e0', '#ffc0a8', '#ffe08a', '#c8e8a8', '#f8c4d8'))
for x, c in ((-.75, CO), (.35, '#ffcf5c'), (1.45, '#58a8bc'), (2.4, '#8cc47c')): denl(x, 1.86, -1.0, c, .82)
W.table(.75, -1.18, 2.25, .78, .52, col='#f4dcb0', leg='#4a94a8', id='ban'); W.box((.75, .574, -1.18), (1.5, .012, .74), '#5aa4bc', 'trim'); W.box((.75, .579, -1.18), (1.38, .012, .62), '#7cc4d4', 'trim')   # bạt trải bàn
rug2(W, .75, -.70, 2.7, .3, '#f2a08c', '#fff2dc', '#4a94a8'); stool(W, 2.35, -1.7, CO, .36); stool(W, -.85, -1.75, '#5a86ba', .36)
W.add([cyl((1.70, .58, -1.36), (1.70, .70, -1.36), .055, .06)], CO, res=.5); W.add([cap((1.70+q*.02, .65, -1.36), (1.70+q*.06, .87, -1.36+.02*q), .008) for q in (-1, 0, 1)], '#d8a468', res=.25); W.add([ell((1.70+q*.062, .89, -1.36+.02*q), .013, .03, .013) for q in (-1, 0, 1)], '#4a86a8', res=.3)
W.bunting((-1.7, 2.06, -.30), (3.2, 2.06, -.30), 13, .14)
pt(W, 3.55, -.3, .21, .32, '#3f86a4', fl='#ffd85a')
# trái: kính mờ, giàn diều, xe giấy; phải: chỗ rửa tay, xô nước, sân phơi giấy màu
W.mark('gia', -2.72, .02, -.62)
for x in (-5.7, -3.75): W.cyl((x, 0, -1.75), .045, 1.95, CR, prof='trim', res=.35); W.block(x, -1.75, .08)
for y in (1.9, 1.02): W.add([cap((-5.85, y, -1.75), (-3.6, y, -1.75), .03)], '#4a94a8', 'trim', res=.35)
for i, (c0, c1) in enumerate((('#f0826c', '#ffe6a0'), ('#5a9cc0', '#e6f6fa'), ('#8cc47c', '#fff6cc'), ('#b08ad0', '#ffdcec'))): dieu(-5.4+.45*i, 1.52, -1.70, c0, c1, 1.0, (-8, 6)[i % 2])
[sheet(W, -5.35+.42*i, 1.0, -1.70, .32, .42, c) for i, c in enumerate(('#ffe08a', '#a8dcec', '#ffc4b0', '#c8e8a8'))] if False else [W.box((-5.35+.42*i, .76, -1.70), (.32, .46, .012), c, 'trim') for i, c in enumerate(('#ffe08a', '#a8dcec', '#ffc4b0', '#c8e8a8'))]
W.table(-4.75, -.85, 1.1, .5, .42, col='#f0cfa0', leg='#e0795c'); [bowl(W, -5.08+.32*i, .42, -.85, .11, CR, c) for i, c in enumerate(('#f0826c', '#ffd04a', '#5ab0cc'))]
chong(-6.35, -1.2, 1.25, '#f0826c', CR); chong(-6.8, -1.6, 1.6, '#4a94b8', '#ffe08a', .24); chong(-3.55, -2.5, 1.7, '#ffcf5c', '#f0826c', .22)
washstand(W, 4.35, -1.05); W.add(lathe([(0, 0), (.13, 0), (.17, .24), (.155, .24), (.13, .10), (0, .10)], (3.72, 0, -.95)), '#5a9cc0', res=.5); W.cyl((3.72, .16, -.95), .15, .012, '#a8e0f0', res=.4); W.block(3.72, -.95, .18)
W.fence(5.0, -1.8, 7.0, -1.8, 'picket'); bed(W, 5.1, 6.9, -1.25, 'cai'); chong(5.2, -2.2, 1.3, '#f29eb6', CR); chong(6.7, -2.3, 1.55, '#58a8bc', '#ffe08a')
W.house(-5.3, -5.6, w=3.0, d=2.8, wh=2.1, rh=3.5, wall=('clapboard', '#fff0d0'), roof=('tiles', '#58a4b4'), ridge='#3c7c94'); W.window(-5.9, 1.25, -5.6, .7, .8, shutters=CO); W.door(-4.7, -5.6, .8, 1.6, BL, arch=True)
W.house(5.9, -5.4, w=3.2, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#ffe4d0'), roof=('tiles', '#7a9cb8'), ridge='#5a7c98'); W.window(5.2, 1.25, -5.4, .7, .8, shutters=TE); W.door(6.5, -5.4, .8, 1.6, '#c86a50')
W.tree(-7.3, -3.3, 1.05); W.tree(4.4, -4.4, 1.05); W.tree(-2.9, -4.6, 1.0); W.tree(8.0, -3.4, 1.1); sailship(W, -4.0, -22, -.2, 1.2, '#7a5a58', '#fff6e2', 10); sailship(W, 1.2, -30, -.2, 1.3, '#4a86a8', '#ffe6c0', -10)
# ── b · ruộng bắp và kho bắp của bác Râu Bắp
W.zone('b'); W.clear(-8.2, 8.2, -12.5, -.1)
W.mesh([(-8.2, .006, -.12), (8.2, .006, -.12), (8.2, .006, -12.5), (-8.2, .006, -12.5)], [(0, 1, 2, 3)], '#ecd09c', 'stone', 'dirt', flip_to=(0, 1, 0))
C_ = []
for i, z in enumerate((-2.3, -3.0, -3.9, -5.0, -6.4, -8.2, -10.4)):
    x = -7.6+.2*(i % 2)
    while x < 7.9:
        if x < -2.55 or x > 4.0 or z < -5.6: C_.append((x+r.uniform(-.06, .06), z+r.uniform(-.1, .1), r.uniform(1.5, 1.8)+(.12*i if i < 4 else .4), r.choice((1, -1)) if z > -3.5 else 0))
        x += .50 if z > -3.5 else .58 if z > -5 else .95
for x, z in ((-7.3, -1.55), (-6.75, -1.6), (-6.2, -1.6), (6.0, -1.6), (6.55, -1.55), (7.1, -1.6)): C_.append((x, z, 1.55, 1))
bap_ruong(C_); W.block(-5.2, -2.6, 2.6, .5); W.block(6.0, -2.6, 2.0, .5)
W.house(.95, -2.55, w=3.5, d=2.6, wh=2.15, rh=3.75, wall=('planks', '#ffe2a4'), roof=('shingle', '#4f9cae'), ridge='#38788c', corner=CR); ZK = -2.55+.03
W.door(1.9, -2.55, .85, 1.62, '#3f86a4'); W.window(-.05, 1.28, -2.55, .85, .72, shutters='#f0826c'); W.add([cyl((.95, 2.82, -2.55), (.95, 2.82, -2.49), .26)], CR, res=.6); W.add([cyl((.95, 2.82, -2.55), (.95, 2.82, -2.475), .20)], '#8cc0e0', res=.6); trai([(.95, 2.80, -2.44, 20)], 1.35)
W.awning(.95, 2.18, -2.5, 3.7, 1.5, '#ffcf5c', CR, drop=.32, n=13); [W.cyl((x, 0, -1.04), .045, 1.84, CR, prof='trim', res=.4) for x in (-.84, 2.74)]; [W.block(x, -1.04, .07) for x in (-.84, 2.74)]
for x in (-.62, .72, 1.18, 2.52): chum(x, 1.92, -2.44, 5, 1.0)
W.sign('Kho bắp bác Râu', (.95, 2.40, -2.40), 1.7, .30, bg='#e8785c', edge='#b85a48')
W.table(1.15, -1.12, 1.95, .70, .52, col='#f4dcb0', leg='#4a94a8', id='banthu')
W.add([cyl((-1.55+.0, 0, -.95), (-1.55, .34, -.95), .33, .31, n=24)], '#d8c8b4', 'stone', res=.7); W.mark('gocxay', -1.55, .34, -.95); W.block(-1.55, -.95, .36)   # bệ đá đặt cối
jar(W, -2.75, 0, -1.25, .27, .52, '#4a94a8', '#ffe6a4'); jar(W, -3.35, 0, -1.55, .24, .48, '#e08a64', '#fff4dc'); trai([(-2.75+.09*math.cos(k*1.3), .50, -1.25+.08*math.sin(k*1.3), 70+k*40) for k in range(4)], .8, False); W.block(-2.75, -1.25, .28); W.block(-3.35, -1.55, .25)
# khung vải lọc, nong phơi bột trắng
for x in (-4.85, -3.95): W.add([cap((x, 0, -1.2), (x, .95, -1.2), .03)], '#c89464', res=.3)
W.add([cap((-4.95, .93, -1.2), (-3.85, .93, -1.2), .028)], '#c89464', res=.3); W.add([ell((-4.4, .72, -1.2), .30, .24, .20)], lambda P, n: mix('#e0e4ec', '#fffdf6', ss(n[:, 1]*.4+n[:, 2]*.6, -.4, .8)), res=.6); W.add(lathe([(0, 0), (.2, 0), (.26, .2), (.24, .2), (.2, .08), (0, .08)], (-4.4, 0, -1.2)), '#5a9cc0', res=.5); W.cyl((-4.4, .15, -1.2), .22, .012, '#fffdf6', res=.4); W.block(-4.4, -1.2, .5, .25)
for x, z in ((3.55, -.95), (4.25, -1.15), (4.95, -.95)):
    W.add([cyl((x, .22, z), (x, .26, z), .33, .35, n=26)], '#d8a868', res=.6); W.add([ell((x, .262, z), .29, .035, .29)], '#fffef8', res=.6); W.add([cap((x+.2*a, 0, z+.18*b), (x+.16*a, .22, z+.14*b), .02) for a in (-1, 1) for b in (-1, 1)], '#a8744c', res=.3); W.block(x, z, .34)
for x, z, s in ((-5.75, -.95, 1.0), (5.85, -.85, .9)):   # rổ bắp đầy
    wbasket(W, x, z, .25*s, .24, fill=None); trai([(x+.13*math.cos(k*1.05)*s, .27+.03*(k % 2), z+.12*math.sin(k*1.05)*s, 60+k*35) for k in range(6)]+[(x, .34, z, 80)], 1.05*s); W.block(x, z, .28*s)
W.sack(2.98, -1.62, .4, col='#f4e4bc'); W.sack(-.62, -2.12, .38, col='#f4e4bc'); W.crate(3.0, -2.22, .42, col='#5aa0bc')
for x, z, c in ((-6.2, -4.4, '#5a9cc0'), (5.2, -4.4, CO)): folk(W, x, .5, z, c, '#f4dca0', 1.9)   # người hái bắp
def bunhin(x, z):   # bù nhìn vui
    W.add([cap((x, 0, z), (x, 1.75, z), .03), cap((x-.5, 1.35, z), (x+.5, 1.35, z), .025)], '#a8744c', res=.3); W.add([ell((x, 1.12, z), .20, .32, .13), cap((x-.42, 1.35, z), (x+.42, 1.35, z), .075)], '#5a9cc0', res=.5); W.add([ball((x, 1.72, z), .16)], '#ffe6b4', res=.5); W.add([cyl((x, 1.80, z), (x, 1.83, z), .27, n=20), cyl((x, 1.82, z), (x, 1.99, z), .15, .10, n=18)], '#f0c45c', res=.5); W.add([ball((x+q*.055, 1.73, z+.15), .017) for q in (-1, 1)], '#4a3a48', res=.3); W.add([box((x, 1.32, z+.09), .1, .03, .02, .01)], CO, res=.3)
bunhin(-3.55, -2.05); W.tree(-8.6, -3.4, 1.15); W.tree(8.7, -3.6, 1.1)
windmill(W, 5.2, -13.6, 1.05, '#fff6e6', '#4f8094')
# ── c · hồ bột khổng lồ giữa sân rơm bên biển
W.zone('c'); CX, CZ, HS = 0, -1.25, .76
W.add([cyl((0, 0, -1.4), (0, .04, -1.4), 3.35, 3.3, n=44)], '#fbecd4', 'stone', 'floortile', res=.8); W.clear(-3.5, 3.5, -4.6, -.05)
W.box((0, .06, CZ), (3.5, .08, 1.24), '#4a94a8', 'trim'); W.mark('homau', 0, .10, CZ)
for s in (-1, 1):   # bậc lên hai đầu hồ
    for k, (x0, x1, h) in enumerate(((2.33, 2.62, .25), (2.04, 2.33, .51), (1.75, 2.04, .76))): W.box((s*(x0+x1)/2, h/2, CZ), (x1-x0-.004, h, 1.0), ('#ffd97c', '#ffc65c', '#f2b04c')[k], 'trim'); W.deck(min(s*x0, s*x1), max(s*x0, s*x1), CZ-.5, CZ+.5, h)
    for x in (2.60, 1.78): W.cyl((s*x, (.0 if x > 2 else .76), CZ-.46), .03, .85 if x > 2 else .62, CR, prof='trim', res=.35)
    W.add([cap((s*2.60, .85, CZ-.46), (s*1.78, 1.38, CZ-.46), .028)], CO, res=.35)
W.deck(-1.75, 1.75, CZ-.5, CZ+.5, HS)
W.sign('Hồ bột kỳ lạ', (0, 2.55, -2.42), 1.9, .40, bg='#3f94a8', edge='#2c6c80')
def bapto(x, z, h=2.9):   # trái bắp khổng lồ làm cột cổng
    nu, nv = 26, 25; V, F = [], []   # hạt bắp là lưới gồ ghề: đỉnh lẻ phồng ra, tô màu theo ô hạt
    for j in range(nv+1):
        t = j/nv; R = .37*math.sqrt(max(.02, 1-(max(t-.15, 0)/.88)**2.4))
        for i in range(nu): a = i*2*math.pi/nu; q = R*(1.0 if i % 2 == 0 and (j+i//2) % 2 == 0 else .93 if i % 2 == 0 else .895); V.append((x+q*math.cos(a), .30+t*(h-.32), z+q*math.sin(a)))
    F = [(j*nu+i, j*nu+(i+1) % nu, (j+1)*nu+(i+1) % nu, (j+1)*nu+i) for j in range(nv) for i in range(nu) if math.sin((i+.5)*2*math.pi/nu) > -.6 or j > nv-3]
    P2 = np.array(V); F = [f if np.dot(np.cross(P2[f[1]]-P2[f[0]], P2[f[2]]-P2[f[0]]), P2[list(f)].mean(0)-np.array([x, P2[list(f)].mean(0)[1]-.02, z])) > 0 else f[::-1] for f in F]
    def cob(P, n_, X=x+W.x0):   # ô hạt: tâm hạt sáng, khe hạt cam đậm
        h_ = np.hypot(P[:, 0]-X, P[:, 2]-z); t = np.clip((P[:, 1]-.30)/(h-.32), 0, 1); R = .37*np.sqrt(np.maximum(.02, 1-(np.maximum(t-.15, 0)/.88)**2.4)); return mix('#e08c24', '#ffe884', ss(h_/R, .885, .965))
    W.mesh(V, F, cob, 'prop', bake=False, smooth_=True)
    for a, L in ((-62, 1.15), (62, 1.15), (-25, 1.0), (25, .95)): q = math.radians(a); W.add([ell((x+math.sin(q)*.34, .10+L*.46, z+.10+math.cos(q)*.20), .17, L*.52, .06, (8, a*.5, -a*.34))], lambda P, n_: mix('#5fa048', '#d4ec84', ss(P[:, 1], .1, 1.2)), 'foliage', res=.5)
    W.block(x, z, .5)
bapto(-2.05, -2.55); bapto(2.05, -2.55); W.add([cap((-2.05, 2.55, -2.55), (2.05, 2.55, -2.55), .05)], '#c89464', 'trim', res=.4)
W.bunting((-1.8, 2.25, -2.5), (1.8, 2.25, -2.5), 11, .18)
# khán đài rơm có người xem
ST = dict(col='#ffe08c', strap='#c8963c')
for x, z, y, s in ((-4.55, -2.1, 0, .66), (-5.35, -2.0, 0, .66), (-4.95, -2.9, 0, .66), (4.55, -2.1, 0, .66), (5.35, -2.0, 0, .66), (4.95, -2.9, 0, .66)): bale(W, x, z, y or None, s, **ST)
for x, y, z, c, h in ((-4.6, .50, -2.1, '#5a9cc0', '#f4dca0'), (-5.3, .50, -2.0, CO, None), (4.6, .50, -2.1, '#8cc47c', '#f4dca0'), (5.35, .50, -2.0, '#b08ad0', None)): folk(W, x, y, z, c, h, 1.5)
for s in (-1, 1): W.block(s*4.95, -2.4, .85, .7)
for x, z, c0, c1 in ((-3.35, -2.1, '#f0826c', CR), (3.35, -2.1, '#4a94b8', '#ffe08a'), (-6.2, -1.2, '#ffcf5c', '#f0826c'), (6.2, -1.2, '#58a8bc', CR)): chong(x, z, 1.75 if abs(x) < 4 else 1.3, c0, c1, .26)
flagpole(W, -3.75, -3.2, 2.7, ('#f27a6a', '#ffd85a')); flagpole(W, 3.75, -3.2, 2.7, ('#5a9cc0', '#a8dc8c'))
pt(W, -5.75, -.95, .22, .32, '#3f86a4', fl='#ffd85a'); pt(W, 5.75, -.95, .22, .32, '#3f86a4', fl='#f0826c')
washstand(W, 4.55, -.95); W.bench(-4.7, -1.05, 1.2, '#4a90b0'); 
bap_ruong([(x+r.uniform(-.1, .1), z, r.uniform(1.7, 2.1), 0) for z in (-4.2, -4.9) for x in np.arange(-7.4, 7.6, .72) if abs(x) > 2.9])
W.house(-6.2, -7.2, w=3.2, d=2.8, wh=2.2, rh=3.7, wall=('clapboard', '#ffe4d0'), roof=('tiles', '#58a4b4'), ridge='#3c7c94'); W.house(5.9, -7.4, w=3.2, d=2.8, wh=2.2, rh=3.7, axis='x', wall=('plaster', '#d8ecf4'), roof=('tiles', '#ec8a74'))
W.tree(2.9, -6.4, 1.15); W.tree(7.9, -3.6, 1.1); W.tree(-8.0, -3.6, 1.05)
W.zone('all', 0); W.orchard(kinds=('round',), n=3); forest_dry(W, .75, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
