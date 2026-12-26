import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
def GR(x, z, y):   # đồi oải hương thoai thoải sau khu b
    k = float(ss(np.array([9.5-abs(x)]), 0, 3.5)[0]); h = float(ss(np.array([-z]), 3.6, 11)[0]); return y+1.7*h*k
W = World('/home/user/book/ch22', zones=dict(a=-12.5, b=0, c=12.5), theme='lavender', seed=22, path='paving', ground=GR); W_init(W)
CR, BL, TE, CO, YE, LI, PK = '#fffaf0', '#3c80a6', '#458a88', '#f0826c', '#f2b84c', '#b9a0e0', '#f6b0c4'
r = random.Random(22)
def may(x, y, z, s=1.0, prof='prop'):   # đám mây tròn nhỏ
    W.add([ell((x+q*s, y+u*s, z), a*s, a*.86*s, a*.7*s) for q, u, a in ((-.30, 0, .19), (-.06, .10, .27), (.24, .02, .21), (.0, -.05, .24))], lambda P, n: mix('#ccd4ee', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.5, -.5, .7)), prof, res=.42)
def xoan(x, y, z, R=.1, h=.16, c0='#e2e0f0', c1='#ffffff', n=12, m=4, prof='prop'):   # chóp kem xoắn
    V_, F_ = [], []; N = m*4
    for j in range(N+1):
        t = j/N; rr = R*(1-t)**.72*(1+.13*math.cos(t*m*2*math.pi))+.002
        for i in range(n): a = 2*math.pi*i/n; V_.append((x+rr*math.cos(a), y+t*h, z+rr*math.sin(a)))
    F_ = [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(N) for i in range(n)]
    W.mesh(V_, F_, lambda P, n_: mix(c0, c1, ss(n_[:, 1]*.6+n_[:, 2]*.5+.25*np.cos((P[:, 1]-y)/h*m*2*math.pi), -.5, .8)), prof, smooth_=True)
def banhkem(x, y, z, s=1.0, c='#f8c0d0', c2='#fffaf0', top='xoan'):   # bánh kem nhỏ
    W.add([cyl((x, y, z), (x, y+.10*s, z), .10*s, n=18)], c, res=.5); W.add([ell((x+.092*s*math.cos(a), y+.10*s, z+.092*s*math.sin(a)), .026*s, .034*s, .026*s) for a in np.arange(0, 6.28, .9)], c2, res=.24); W.add([cyl((x, y+.095*s, z), (x, y+.115*s, z), .10*s, .092*s, n=18)], c2, res=.5); W.add([ball((x, y+.135*s, z), .028*s)], '#e8483c', res=.4)
def giabanh(x, y, z, s=1.0):   # giá bánh ba tầng
    W.cyl((x, y, z), .012*s, .52*s, '#f0c45c', prof='trim', res=.3)
    for k, (h, R) in enumerate(((.03, .24), (.22, .18), (.39, .12))):
        W.add([cyl((x, y+h*s, z), (x, y+(h+.014)*s, z), R*s, n=22)], ('#5aa8c0', CR, '#5aa8c0')[k], res=.5)
        for i in range((7, 5, 3)[k]): a = i*2*math.pi/(7, 5, 3)[k]+.4*k; W.add([ell((x+(R-.05)*s*math.cos(a), y+(h+.035)*s, z+(R-.05)*s*math.sin(a)), .034*s, .032*s, .034*s)], ('#f8b4c8', '#ffe08a', '#c4e4b0', '#c8b4ec')[(i+k) % 4], res=.26)
def oai(x0, x1, z, h=.4, step=.13):   # luống oải hương xa: bụi xanh thấp và bông tím nhọn, lưới tam giác nhẹ
    V_, F_, G_, E_ = [], [], [], []; xs = np.arange(x0, x1, step)
    for x in xs:
        y = W.h(W.x0+x, z); b = len(G_); G_ += [(x-step, y-.05, z+.16), (x+step, y-.05, z+.16), (x+r.uniform(-.03, .03), y+h*r.uniform(.5, .66), z)]; E_.append((b, b+1, b+2))
        for q in (-.3, .25): xx = x+q*step; t = r.uniform(.8, 1.12)*h; k = r.uniform(-.05, .05); b = len(V_); V_ += [(xx-.030+k*.5, y+h*.36, z+.06), (xx+.030+k*.5, y+h*.36, z+.06), (xx+.036+k*.8, y+t*.72, z+.03), (xx+k, y+t*1.12, z), (xx-.036+k*.8, y+t*.72, z+.03)]; F_.append((b, b+1, b+2, b+3, b+4))
    W.mesh(G_, E_, lambda P, n: mix('#5c9a68', '#a8cc80', ss(nz3(P, 3), -.3, .6)), 'foliage', bake=False, flip_to=(0, .4, 1)); W.mesh(V_, F_, lambda P, n: mix('#8468cc', '#cdb4f4', ss(nz3(P, 4)+.2, -.4, .7)), 'foliage', bake=False, flip_to=(0, .4, 1))
# ── a · tiệm bánh kem của cô Bông Xốp: nhà mái bằng viền kem chảy, trên nóc có chóp kem khổng lồ
W.zone('a'); X0 = -.85
W.room(X0, -.36, w=5.1, d=2.75, h=2.2, wall=('plaster', '#ffe8cc'), floor=('floortile', '#f2ecf8'), roof=('plaster', '#fffaf2'), rtype='flat', back_window=[(.42, 1.45, .95, .8)], side=.5, posts=CR, beam='#f4a4b8'); ZB = -3.11+.04
W.add([ell((X0-2.82+.235*k, 2.30, .02), .135, (.17, .24, .13, .21)[k % 4], .08) for k in range(25)], lambda P, n: mix('#dcd8ee', '#ffffff', ss(n[:, 1]*.4+n[:, 2]*.6, -.3, .7)), 'roofo', res=.42)   # viền kem chảy
W.box((X0, 2.52, -.35), (5.75, .12, .5), '#fffdf8', 'roofo'); xoan(X0-1.75, 2.56, -.8, .42, .78, prof='roofo'); xoan(X0+1.75, 2.56, -.8, .36, .62, prof='roofo'); W.add([ball((X0-1.75, 3.36, -.8), .11), ball((X0+1.75, 3.20, -.8), .10)], '#e8483c', 'roofo', res=.5)
W.sign('Tiệm bánh Bông Xốp', (X0, 2.80, -.12), 2.25, .40, bg='#4a94a8', edge='#2c6c80')
tilewall(W, X0-.2, .96, ZB, 2.5, .3, '#ffffff', '#d8ccf0'); YC = counter(W, X0-.42, -2.80, w=1.7, h=.74, col='#4f9cb0', top='#fffaf0', doors=4, d=.5)
W.box((X0+1.05, .74, -2.80), (1.02, 1.48, .54), '#fff4e2', 'trim', r=.04); W.box((X0+1.05, 1.36, -2.52), (.92, .13, .02), '#4a86a6', 'trim'); [W.add([cyl((X0+.72+.22*k, 1.36, -2.51), (X0+.72+.22*k, 1.36, -2.475), .038)], (CO, YE, YE, CO)[k], res=.4) for k in range(4)]   # lò nướng cao
W.box((X0+1.05, .92, -2.52), (.82, .64, .02), '#3c6c8c', 'trim', r=.02); W.box((X0+1.05, .92, -2.507), (.68, .48, .01), '#7a94ac', 'trim'); W.box((X0+1.05, 1.265, -2.47), (.72, .035, .035), '#f0c45c', 'trim'); W.mark('lo', X0+1.05, .92, -2.497); W.box((X0+1.05, .33, -2.52), (.82, .34, .02), '#4f9cb0', 'trim', r=.02)
giabanh(X0-1.05, YC, -2.86, .95); mixbowl(W, X0-.38, YC, -2.78); jars(W, X0-.02, YC, -2.94, cols=('#f8b4c8', '#ffe08a', '#c8b4ec', '#a8dcd8'), r=.045, h=.13, gap=.11)
banhkem(X0+1.2, 1.48, -2.8, 1.25, '#c8b4ec'); W.pot(X0+.8, -2.8, .1, .16, '#f0826c', y=1.48); W.wallshelf(X0-1.55, 1.55, ZB, 1.0, 'jars'); W.curtain(X0+.42, 1.45, ZB, .95, .8, '#f4a4b8'); clockL(W, X0+1.98, 1.72, ZB, .16, TE); W.picture(X0+2.2, 1.22, ZB, .42, .34, 'flower'); potrail(W, X0-.9, X0-.1, 1.98, ZB, 'lls')
# tủ kính bày bánh bên trái
W.box((X0-2.02, .24, -1.55), (.62, .48, 1.0), '#4f9cb0', 'trim', r=.02); W.box((X0-2.02, .50, -1.55), (.66, .035, 1.04), CR, 'trim'); W.box((X0-2.02, .78, -1.55), (.60, .02, .98), '#d8f0f4', 'trim'); W.box((X0-2.02, 1.07, -1.55), (.66, .035, 1.04), '#f4a4b8', 'trim')
for x in (-2.32, -1.72):
    for z in (-2.04, -1.06): W.box((X0+x, .79, z), (.03, .56, .03), CR, 'trim')
for j, y in enumerate((.52, .79)):
    for i, z in enumerate((-1.24, -1.60)): banhkem(X0-2.02+(-.14 if i else .0)+(.14 if j else 0), y, z, .95, ('#f8c0d0', '#ffe49c', '#cfe8b8', '#c8b4ec')[j*2+i])
W.block(X0-2.02, -1.55, .36, .55)
W.table(X0+.25, -1.30, 2.3, .74, .52, col='#fff2dc', leg='#4a94a8', id='ban'); rug2(W, X0+.2, -.72, 2.7, .32, '#c8b0ea', '#fff6ea', '#4a94a8'); stool(W, X0+1.75, -1.75, CO, .36); lampL(W, X0-.45, 1.68, -1.35, PK, .4); lampL(W, X0+.95, 1.68, -1.35, PK, .4)
W.bunting((X0-2.4, 2.04, -.32), (X0+2.4, 2.04, -.32), 12, .15, cols=('#f4a4b8', '#ffe08a', '#9cd4dc', '#c8b0ea', '#fffaf0'))
# sân cà phê bên phải: kính mờ, bàn tròn có dù
W.paving(1.85, 5.2, -2.6, -.15, 'floortile', '#f6eee2'); W.mark('gia', 2.62, .02, -.66)
W.table(4.35, -1.55, .9, .9, .5, col=CR, leg='#4a94a8', round_=True); W.cyl((4.35, 0, -1.55), .03, 2.05, CR, prof='trim', res=.35)
for k in range(10):
    a, b = k*math.pi/5, (k+1)*math.pi/5; W.mesh([(4.35, 2.22, -1.55), (4.35+1.05*math.cos(a), 1.82, -1.55+1.05*math.sin(a)), (4.35+1.05*math.cos(b), 1.82, -1.55+1.05*math.sin(b))], [(0, 1, 2), (0, 2, 1)], ('#f4a4b8', CR)[k % 2], 'trim')
W.teaset(4.2, .5, -1.4, '#7ab8c8'); banhkem(4.55, .5, -1.65, .9, '#ffe49c'); W.chair(3.65, -1.75, 60, '#5aa0b8'); W.chair(5.05, -1.75, -60, '#5aa0b8')
pt(W, 2.0, -2.0, .19, .30, '#f0986c', fl='#ffd85a'); pt(W, X0-2.95, -.30, .22, .34, '#4a88a6', fl='#f29eb6'); hangpot(W, X0-2.2, 1.70, -.2, '#ffd85a')
W.add([cap((5.55, 0, -.75), (5.55, 1.15, -.75), .035)], CR, res=.3); banhkem(5.55, 1.13, -.75, 1.6, '#f8c0d0'); W.block(5.55, -.75, .1)
[oai(a, b, z, .38, .11) for a, b, z in ((5.9, 7.4, -1.25), (5.4, 7.4, -1.9), (-7.2, -4.4, -1.35), (-7.3, -4.5, -2.1))]; W.fence(5.4, -2.7, 7.4, -2.7); W.fence(-7.2, -2.9, -4.4, -2.9)
W.house(5.9, -5.0, w=3.2, d=2.8, wh=2.2, rh=3.7, wall=('plaster', '#fff0d2'), roof=('curvedtile', '#e89078'), chimney=(.7, -.3)); W.window(5.2, 1.3, -5.0, .7, .85, shutters='#8a78c4'); W.door(6.6, -5.0, .8, 1.6, BL, arch=True)
W.house(-6.1, -5.2, w=3.2, d=2.8, wh=2.2, rh=3.6, axis='x', wall=('stonewall', '#fff0dc'), roof=('curvedtile', '#e89078')); W.window(-6.7, 1.3, -5.2, .7, .85, shutters=TE); W.door(-5.4, -5.2, .8, 1.6, '#8a78c4', arch=True)
W.tree(3.2, -4.4, 1.05); W.tree(-3.9, -4.3, 1.05); cyp(W, 7.9, -3.6, 1.1); cyp(W, -8.0, -3.6, 1.1); W.tree(2.0, -5.0, .95, 'birch')
# ── b · đồi mây: cối xay của chú Gió quay hai chiếc phới
W.zone('b'); XT = .55
millbody(W, -2.45, -3.0, .86, '#fff4e4', '#4f8a9c', y=-.06); W.mark('truccanh', -2.45, 2.35, -2.10); W.block(-2.45, -3.0, .95); W.box((-2.45, .06, -1.95), (.7, .12, .4), '#e4dcd0', 'stone')
W.table(XT, -.86, 2.0, .74, .54, col='#f0cfa0', leg='#4a94a8', id='banthu')
for x in (XT-1.22, XT+1.22): W.box((x, .86, -.95), (.11, 1.72, .11), '#c89464', 'wood'); W.box((x, .06, -.95), (.26, .12, .34), '#8e6656', 'wood'); W.block(x, -.95, .1)   # khung gỗ treo phới
W.box((XT, 1.62, -.95), (2.75, .17, .17), '#c89464', 'wood'); W.box((XT, 1.72, -.95), (2.9, .05, .24), '#4a86a6', 'trim')
W.mark('phoia', XT-.46, 0, -.86); W.mark('phoib', XT+.46, 0, -.86)
[W.box((XT+s*.46, 1.60, -.87), (.15, .13, .13), '#3c80a6', 'trim') for s in (-1, 1)]; W.mark('coga', XT-.46, 1.62, -.78); W.mark('cogb', XT+.46, 1.62, -.78)
W.add([cap((XT-1.35, 1.70, -.95), (-2.15, 2.12, -2.35), .018), cap((XT-1.35, 1.54, -.95), (-2.15, 1.96, -2.35), .018)], '#8e6656', res=.3); W.add([cyl((XT-1.40, 1.62, -.95), (XT-1.33, 1.62, -.95), .13)], '#f2b84c', res=.5)
W.sign('Tô sạch', (XT-.46, .40, -.455), .62, .19, bg='#4a94b0', edge='#2f7090'); W.sign('Thêm lòng đỏ', (XT+.46, .40, -.455), .80, .19, bg='#e8784c', edge='#b8583c')
W.sign('Đồi Mây', (-4.35, 1.05, -1.05), 1.15, .34, post=True, bg='#8a78c4', edge='#64549c'); may(-4.35, 1.42, -1.05, .7)
W.house(4.35, -3.5, w=2.6, d=2.4, wh=1.95, rh=3.2, wall=('planks', '#ffe6b8'), roof=('shingle', '#a890d4'), ridge='#7c68b0', corner=CR); W.door(4.85, -3.5, .8, 1.5, BL, arch=True); W.window(3.75, 1.2, -3.5, .65, .65, shutters=CO, flowers=True)
for i, z in enumerate((-2.75, -3.9, -5.2, -6.6, -8.2, -10.0)):   # luống oải hương chạy lên đồi
    if z > -3: oai(-.9, 2.7, z, .38, .12); oai(-7.4, -4.2, z, .38, .12); oai(5.9, 7.6, z, .38, .12)
    else: oai(-8.2+.2*i, -3.9 if z > -5 else 8, z, .42+.02*i, .13+.012*i); z > -5 and oai(-1.1, 2.6, z, .42, .13)
for x, z, s, a in ((1.35, -3.35, 1.0, 10), (.1, -4.5, 1.05, 200), (2.3, -5.9, 1.1, 30), (-5.6, -3.4, 1.0, 170)): cuu(W, x, z, s, a)
for x, z, c in ((2.75, -1.75, (CO, CR)), (-.95, -2.35, ('#5aa8c4', CR))):   # ống gió sọc
    W.cyl((x, 0, z), .025, 2.3, CR, prof='trim', res=.3); [W.add([cyl((x+.02+.13*k, 2.22-.02*k, z), (x+.15+.13*k, 2.20-.02*k, z), .105-.012*k, .095-.012*k, n=14)], c[k % 2], 'trim', res=.4) for k in range(5)]
W.add([cap((x, 0, -1.5), (x, 1.5, -1.5), .03) for x in (4.3, 6.5)], '#c89464', res=.3); W.add([cap((4.3, 1.46, -1.5), (6.5, 1.46, -1.5), .008)], '#8e6656', res=.2)   # dây phơi khăn bay
for i, c in enumerate(('#f8c0d0', '#a8dcec', '#ffe49c', '#c8b0ea')):
    x = 4.42+.52*i; V_ = [(x+.44*u+.0*v, 1.44-.58*v, -1.5+.16*v*math.sin(u*5+i)+.22*v*v) for v in np.linspace(0, 1, 5) for u in np.linspace(0, 1, 7)]; F_ = [(j*7+k, j*7+k+1, (j+1)*7+k+1, (j+1)*7+k) for j in range(4) for k in range(6)]; W.mesh(V_, F_, c, 'trim', smooth_=True, flip_to=(0, 0, 1)); W.mesh(V_, [f[::-1] for f in F_], c, 'trim', smooth_=True, flip_to=(0, 0, -1))
W.block(5.4, -1.5, 1.2, .1); W.sack(3.35, -1.35, .4, col='#f8ecd0'); W.sack(3.75, -1.65, .36, col='#f8ecd0'); vegbasket(W, 3.0, -.72, 'egg', .2, .2); W.barrel(-1.35, -1.55, .2, .46, '#d8a468'); herbs(W, 3.1, 1.75, -3.44, '#a98ae0', 1.4); W.crate(-3.85, -1.75, .42, col='#5aa0bc')
washstand(W, 3.95, -.95); W.fence(-7.3, -1.5, -5.2, -1.5, 'rail'); W.tree(-7.6, -3.8, 1.0); W.tree(7.6, -4.1, 1.05); cyp(W, 6.4, -4.6, 1.0)
# ── c · vườn kem: tô lòng trắng khổng lồ cắt đôi, cổng là hai chiếc thìa gỗ
W.zone('c')
W.add([cyl((0, 0, -1.4), (0, .035, -1.4), 3.4, 3.35, n=30)], '#f4eafa', 'stone', 'floortile', res=.5); W.clear(-3.6, 3.6, -4.8, -.05)
W.add([cyl((0, 0, -1.35), (0, .15, -1.35), 1.62, 1.56, n=32)], '#fffaf0', 'stone', res=.5); W.add([ring((0, .15, -1.35), 1.56, .035, n=32)], '#4a94b0', 'trim', res=.4); W.mark('tolon', 0, .15, -1.25); W.block(0, -1.35, 1.6, .7)
W.box((-.3, .40, -2.42), (.9, .80, .62), '#4a94a8', 'trim', r=.03); W.box((-.3, .81, -2.42), (.98, .04, .68), '#fff2dc', 'trim'); W.box((.32, .20, -2.42), (.34, .40, .5), '#4a94a8', 'trim'); W.deck(-.75, .15, -2.75, -2.1, .83)   # bục cho cô Bông Xốp đứng nhìn vào tô
for s in (-1, 1):   # thìa gỗ khổng lồ
    W.add([cap((s*2.15, 0, -1.75), (s*2.15, 2.35, -1.75), .085, .07), ell((s*2.15, 2.74, -1.75), .30, .46, .10)], '#d8a468', 'wood', res=.6); W.add([ell((s*2.15, 2.76, -1.68), .21, .35, .06)], '#b88050', 'wood', res=.5); W.block(s*2.15, -1.75, .12)
    W.add([cyl((s*2.15, 0, -1.75), (s*2.15, .22, -1.75), .24, .20, n=20)], '#4a94b0', 'trim', res=.5)
W.box((0, 2.28, -1.45), (4.45, .13, .15), '#4a94a8', 'trim'); W.box((-.9, 2.24, -1.27), (.2, .22, .32), '#f2b84c', 'trim'); W.box((-2.15, 2.28, -1.6), (.13, .12, .4), '#4a94a8', 'trim'); W.box((2.15, 2.28, -1.6), (.13, .12, .4), '#4a94a8', 'trim')
W.sign('Bên trong tô mây', (.42, 2.56, -1.42), 1.95, .38, bg='#8a78c4', edge='#64549c')
for x, y, z, s in ((-3.7, .32, -2.5, 1.5), (3.75, .32, -2.5, 1.5), (-5.0, .26, -2.0, 1.15), (5.1, .26, -2.0, 1.15)): may(x, y, z, s); W.block(x, z, .5*s, .25*s)   # bụi mây
for x, z, s in ((-3.0, -3.3, 1.3), (3.05, -3.4, 1.5), (-4.5, -3.6, 1.7), (4.6, -3.7, 1.4)): xoan(x, 0, z, .42*s, .85*s, '#d4cce8' if x < 0 else '#f0ccd8', '#fffdf8' if x < 0 else '#ffeef0')
def kios(x, z):   # quán nhỏ hình bánh ba tầng
    for k, (y, R, h, c) in enumerate(((0, 1.25, 1.35, '#fff0d8'), (1.35, .95, .7, '#f8c4d0'), (2.05, .62, .5, '#c8b4ec'))):
        W.add([cyl((x, y, z), (x, y+h, z), R, n=26)], c, 'architecture', res=.8); W.add([ell((x+(R-.02)*math.cos(a), y+h-.03, z+(R-.02)*math.sin(a)), .14, .15, .10, (0, -math.degrees(a)+90, 0)) for a in np.arange(0, 3.2, 6.283/(16-4*k))], '#ffffff', 'trim', res=.32)
    W.add([ball((x, 2.70, z), .17)], '#e8483c', res=.6); W.door(x+.2, z+1.24, .62, 1.05, '#3c80a6', arch=True); W.block(x, z, 1.2)
kios(5.6, -4.6); gazebo(W, -5.7, -4.9, 1.15, 1.9, '#8a78c4', n=6)
for s in (-1, 1): oai(*sorted((s*3.6, s*6.8)), -1.45, .38, .11); W.bench(s*5.6, -.95, 1.2, '#4a90b0') if s < 0 else None; pt(W, s*2.95, -.55, .2, .32, ('#f0986c', '#4a88a6')[s > 0], fl=('#ffd85a', '#f29eb6')[s > 0]); W.fence(*((-7.4, -2.8, -5.0, -2.8) if s < 0 else (5.0, -2.8, 7.4, -2.8)), 'hedge')
flagpole(W, -2.85, -2.35, 2.5, ('#f4a4b8', '#ffd85a')); flagpole(W, 2.85, -2.35, 2.5, ('#5a9cc0', '#c8b0ea')); washstand(W, 5.3, -.95); vegbasket(W, 3.7, -1.0, 'egg', .22, .2)
W.tree(-2.2, -5.4, 1.05); W.tree(2.6, -5.6, 1.05); cyp(W, -7.8, -3.8, 1.1); cyp(W, 7.9, -4.0, 1.1); W.tree(-8.6, -5.0, 1.1)
W.zone('all', 0); W.orchard(n=3); forest_dry(W, .62, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
