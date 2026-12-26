import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch36', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=36, path='paving'); W_init(W)
CR, BL, TE, CO, YE, LA, PI = '#fffaf0', '#3c80a6', '#458a88', '#f0846c', '#f2b84c', '#a890d8', '#f29eb6'
BRI = lambda P, n: mix('#c8603c', mix('#f29a54', '#ffeabc', ss(n[:, 1]*.55+n[:, 2]*.45, .35, 1.0)), ss(n[:, 1]+n[:, 2]*.8, -.7, .4))   # đồng sáng
W.zone('all', 0); W.water(-60, 60, -46, -5.2, y=-.2, shore=1.1)
def thuyen(x, z, L=1.7, col='#4a8ca8', sail=None, s=1.0):   # thuyền nhỏ treo đèn trên vịnh
    W.add(extr([(-L*.5, .32), (-L*.40, .06), (L*.40, .06), (L*.5, .32), (L*.38, .24), (-L*.38, .24)], L*.24), lambda P, n: np.where((P[:, 1] > .12)[:, None], hexrgb('#fff4dc'), hexrgb(col)), at=(x, -.22, z), res=.5, bake=False)
    W.add([rod((x, 0, z), (x, 1.25*s, z), .022, m=5)], '#b8874c', res=.3, bake=False)
    if sail: W.mesh([(x+.04, .30, z), (x+.62*s, .34, z), (x+.04, 1.2*s, z), (x-.04, .34, z), (x-.42*s, .38, z), (x-.04, 1.1*s, z)], [(0, 1, 2), (3, 5, 4)], sail, 'trim', flip_to=(0, 0, 1), bake=False)
    for q, c in ((-.32, '#ffcf6a'), (.32, '#ff9a7a')): W.add([ell((x+q*L, .30, z+.12), .07, .085, .07)], c, res=.3, bake=False); W.add([ell((x+q*L, .30, z+.12), .078, .095, .078)], '#ffd88a', 'glow', res=.3); W.mesh([(x+q*L-.05, -.185, z+.3), (x+q*L+.05, -.185, z+.3), (x+q*L+.03, -.185, z+1.0), (x+q*L-.03, -.185, z+1.0)], [(0, 1, 2, 3)], '#ffdc9a', 'glow', flip_to=(0, 1, 0), bake=False)
def dao(x, z, r, h, hs=()):   # đảo xa có nhà sáng đèn
    W.add([ell((x, -.35, z), r, h, r*.4)], lambda P, n: mix('#4fa074', '#a8dc88', ss(n[:, 1]+nz3(P, 2)*.3, -.2, .9)), 'foliage', res=.7, bake=False)
    for (dx, c) in hs: Y = h*.55*(1-(dx/r)**2)**.5-.1; W.box((x+dx, Y+.3, z+r*.34), (.5, .6, .4), CR, 'trim'); W.add(extr([(-.34, 0), (.34, 0), (0, .34)], .5, (x+dx, Y+.6, z+r*.34)), c, res=.3, bake=False); W.box((x+dx, Y+.3, z+r*.34+.21), (.18, .22, .02), '#8cc4e0', 'trim'); W.box((x+dx, Y+.3, z+r*.34+.225), (.2, .24, .02), '#ffd070', 'glow')
def nha(x, z, w=2.5, wall='#ffe2c0', roof_='#f0846c', sh=BL, door=TE, ax='x', rh=3.35, wh=2.05):   # nhà phố đảo, cửa sổ sáng đèn ban đêm
    W.house(x, z, w=w, d=2.6, wh=wh, rh=rh, axis=ax, wall=('plaster', wall), roof=('curvedtile', roof_), ridge='#b8584c'); W.door(x-w*.22, z, .8, 1.6, door, arch=True); W.window(x+w*.22, 1.22, z, .62, .72, shutters=sh); W.box((x+w*.22, 1.22, z+.035), (.56, .66, .012), '#ffd27a', 'glow')
def cotden(x, z, h=2.35, col=BL, items=((.0, CO),)):   # cột treo đèn lồng
    W.cyl((x, 0, z), .045, h, col, prof='trim', res=.4); W.cyl((x, 0, z), .12, .12, CR, prof='trim', res=.5); W.ball((x, h+.05, z), .07, '#f0c45c', res=.4); W.block(x, z, .13)
def daylong(p0, p1, n=4, sag=.3, r=.105, cols=('#f27a6a', '#ffd05a', '#7ab8dc', '#f29eb6')):   # dây đèn lồng
    P_ = [tuple(p0[i]+(p1[i]-p0[i])*t-(sag*math.sin(math.pi*t) if i == 1 else 0) for i in range(3)) for t in np.linspace(0, 1, 2*n+1)]; W.add(rods(P_, .010), '#5a6c94', res=.3, bake=False)
    for k in range(n): x, y, z = P_[2*k+1]; W.lantern(x, y-r*1.4, z, r, cols[k % len(cols)])
# ── a · quảng trường biển: sân khấu thấp trải gỗ, bàn tiệc dài, góc rửa tay, giàn đèn
W.zone('a')
W.paving(-6.4, 6.4, -4.6, -.08, 'tiles', '#fff0d8')
W.box((0, .07, -2.45), (5.9, .14, 1.75), '#e8c48c', 'wood', 'deck'); W.mesh([(-2.95, .145, -1.58), (2.95, .145, -1.58), (2.95, .145, -3.32), (-2.95, .145, -3.32)], [(0, 1, 2, 3)], '#ffffff', 'wood', 'deck', flip_to=(0, 1, 0)); W.box((0, .07, -1.56), (6.0, .13, .05), '#4a94b0', 'trim'); W.deck(-2.95, 2.95, -3.32, -1.58, .145)
W.table(0, -1.0, 4.1, .82, .52, col='#fff4e0', leg='#5a9cb0', id='tiec')
W.box((0, .528, -1.0), (4.0, .012, .30), '#f29a88', 'trim'); [W.box((0, .53, -1.0+s*.17), (4.0, .012, .03), '#ffe08a', 'trim') for s in (-1, 1)]
# rào hoa sau sân khấu, nhìn thẳng ra vịnh
W.fence(-6.4, -4.3, 6.4, -4.3, 'rope'); 
for x, c in ((-1.7, '#f27a9c'), (1.7, '#ffd85a')): shr(W, x, -3.75, .34, fl=c)
# góc rửa tay bên trái: mái nhỏ, bồn thấp vừa tầm Nồi, vòi, xà phòng, khăn
XR, ZR = -3.55, -1.25
W.box((XR, .20, ZR), (1.15, .40, .52), '#4a94b0', 'trim'); [W.box((XR-.36+.36*k, .20, ZR+.265), (.30, .28, .02), '#d4ecf0', 'trim') for k in range(3)]; W.box((XR, .42, ZR), (1.25, .05, .60), CR, 'trim')
W.add([cyl((XR, .44, ZR+.03), (XR, .452, ZR+.03), .23, n=22)], '#8cd4ec', res=.8); W.add(ring((XR, .45, ZR+.03), .24, .026, n=24), '#ffffff', res=.6); W.add([cap((XR, .44, ZR-.24), (XR, .80, ZR-.24), .026), cap((XR, .80, ZR-.24), (XR, .77, ZR-.04), .022)], '#8aa8c0', res=.4); W.mark('voi', XR, .46, ZR+.03)
W.add([box((XR+.42, .465, ZR+.04), .075, .024, .05, .015)], '#f8a8c0', res=.5); W.add([cyl((XR-.42, .445, ZR), (XR-.42, .60, ZR), .055)], '#ffd05a', res=.5); W.add([cap((XR-.42, .60, ZR), (XR-.42, .67, ZR), .014), cap((XR-.42, .67, ZR), (XR-.42, .66, ZR+.07), .012)], CR, res=.4)
for s in (-1, 1): W.cyl((XR+s*.66, 0, ZR-.28), .035, 1.62, CR, prof='trim', res=.4)
W.awning(XR, 1.98, ZR-.34, 1.7, .85, '#5ab0c8', CR, drop=.30); W.sign('Rửa tay', (XR, 2.14, ZR-.02), .98, .27, bg='#458a88', edge='#2f6664'); W.box((XR+.02, 1.05, ZR-.27), (1.24, .03, .03), '#f0c45c', 'trim'); [W.box((XR-.30+.58*k, .92, ZR-.25), (.22, .26, .02), (CR, '#ffd0b0')[k], 'trim') for k in range(2)]; W.block(XR, ZR, .62, .32)
W.mark('thung', -2.55, .012, -1.45)
# bên phải: kính mờ, quầy trái cây
W.mark('gia', 3.35, .012, -.85); W.clear(2.6, 4.1, -1.4, -.3)
stall(W, 5.35, -1.35, w=1.8, d=.75, c0='#f2b84c'); [W.add([ell((4.72+.30*i+(j % 2)*.1, .70+.10*j, -1.72+.13*j*0), .085)], c, res=.35) for j in range(2) for i, c in enumerate(('#f0705c', '#ffc84a', '#8cc85c', '#f0986c', '#f0705c')[:5-j])]; wbasket(W, 6.55, -.95, .2, .2, '#d8a868', '#ffb03c')
nha(-5.35, -2.55, 2.5, '#ffd9b8', '#f0846c', TE, BL)
nha(6.2, -3.4, 2.5, '#cfeae4', '#f0a05c', BL, CO); nha(-8.2, -3.2, 2.6, '#d8e4f6', '#e8785c', CO, TE); nha(9.0, -3.0, 2.4, '#fff0c8', '#e8785c', TE, BL)
for x, z in ((-4.75, -.85), (4.35, -2.35)): cotden(x, z, 2.5)
for s in (-1, 1): cotden(s*2.98, -3.45, 2.75, TE)
daylong((-4.75, 2.45, -.85), (-2.98, 2.7, -3.45), 3, .22); daylong((2.98, 2.7, -3.45), (4.35, 2.45, -2.35), 2, .15)
W.lamp(-6.6, -1.3, 1.9, BL)
palm(W, -4.3, -3.7, 1.15); palm(W, 4.6, -3.9, 1.15); palm(W, 7.6, -2.0, 1.0); W.tree(-6.9, -2.3, .75, 'banana')
pt(W, -4.62, -1.55, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, 4.25, -1.35, .18, .28, '#3f86a4', fl='#ffd85a'); shr(W, -6.9, -1.0, .36, fl='#ffd85a')
thuyen(-1.0, -7.2, 1.7, '#4a8ca8', '#fff6e2'); thuyen(1.25, -9.4, 1.9, '#e07a5c', '#ffd0b0'); thuyen(-4.2, -9.0, 1.8, '#4a8ca8', '#c8e8f4'); thuyen(4.4, -7.8, 1.6, '#d8705c', '#fff0c8')
dao(-7.6, -14.5, 3.6, 1.15, ((-1.2, CO), (.4, YE), (1.7, CO))); dao(7.4, -14.8, 3.8, 1.3, ((-1.6, YE), (0, CO), (1.5, YE)))
r_ = random.Random(3)
for k in range(26): z = -5.6-9*(k/26)**1.1; w = r_.uniform(.10, .34)*(1+k*.05); x = -.15+r_.uniform(-.45, .45)*(1+k*.04); W.mesh([(x-w, -.188, z), (x+w, -.188, z), (x+w*.7, -.188, z-.07-k*.004), (x-w*.7, -.188, z-.07-k*.004)], [(0, 1, 2, 3)], '#fff4c8', 'glow', flip_to=(0, 1, 0), bake=False)   # vệt trăng trên mặt vịnh
for k, (x, z) in enumerate(((-1.9, -6.0), (-.85, -5.9), (.7, -6.2), (1.75, -5.9), (-2.7, -6.8), (2.6, -6.9), (.1, -6.9), (-3.6, -6.1), (3.6, -6.2))): c = ('#ffb0c4', '#ffd890', '#ffc0a0')[k % 3]; W.add([ell((x+.10*math.cos(a), -.10, z+.10*math.sin(a)), .06, .09, .06) for a in np.linspace(0, 6.28, 7)[:-1]], c, res=.3, bake=False); W.add([ell((x, -.02, z), .075, .10, .075)], '#ffe49a', 'glow', res=.4); W.mesh([(x-.09, -.186, z+.16), (x+.09, -.186, z+.16), (x+.04, -.186, z+.75), (x-.04, -.186, z+.75)], [(0, 1, 2, 3)], '#ffe0a0', 'glow', flip_to=(0, 1, 0), bake=False)   # hoa đăng thả trên vịnh
# ── b · bếp chung: mái vòm hình nắp nồi đồng, mặt trước mở
W.zone('b')
W.paving(-6.0, 6.0, -3.6, -.08, 'floortile', '#f2f6ea')
W.room(0, -.45, w=5.6, d=2.75, h=2.15, wall=('plaster', '#d8f0ea'), floor=('floortile', '#fff2dc'), roof=('tiles', '#f4e8d4'), rtype='flat', back_window=[(-1.95, 1.42, .8, .75), (1.95, 1.42, .8, .75)], side=.5, posts='#4a94b0', beam='#4a94b0', oh=.22); ZB = -3.2+.04
def vom(x, z, R, H, y):   # mái vòm = chiếc nắp nồi khổng lồ
    n = 30; pr = [(R*1.07, 0), (R*1.10, .05), (R*1.07, .13), (R*1.0, .15)]+[(R*math.cos(t), .15+H*math.sin(t)) for t in np.linspace(.12, 1.45, 8)]+[(0, .15+H)]
    V_ = [(x+r*math.cos(2*math.pi*i/n), y+h, z+r*.62*math.sin(2*math.pi*i/n)) for r, h in pr for i in range(n)]; m = len(pr)
    def cf(P, nn): h = P[:, 1]-y; c = BRI(P, np.stack([nn[:, 0], np.clip(h/H, 0, 1)*1.1, .6*(P[:, 2]-z)/R], 1)); return np.where((h < .16)[:, None], hexrgb('#f0c45c'), np.where(((h > .40*H) & (h < .55*H))[:, None], c*.88, c))
    W.mesh(V_, [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(m-1) for i in range(n)], cf, 'roofo', smooth_=True, bake=False); W.cyl((x, y+H+.12, z), .16, .10, '#f0c45c', prof='trim', res=.6); W.ball((x, y+H+.34, z), .19, '#e8584c', res=.7)
vom(0, -1.85, 1.95, 1.05, 2.40)
W.sign('Bếp Chung Mái Vòm', (0, 2.34, -.20), 2.1, .34, bg='#458a88', edge='#2f6664')
tilewall(W, 0, .98, ZB, 2.6, .34, '#ffffff', '#ffd9b4'); YC = counter(W, .0, -2.88, w=2.5, h=.74, col='#5fa8bc', doors=5, d=.5); stove(W, -1.85, -2.86, '#4a8aa6', w=.9, pipe=2.05); fridge(W, 2.35, -2.8, '#f6b8a0')
W.wallshelf(-.55, 1.42, ZB, 1.1, 'jars'); potrail(W, .12, 1.45, 1.98, ZB, 'plph'); W.clock(-1.28, 1.92, ZB, .14, CO); W.curtain(-1.95, 1.42, ZB, .8, .75, '#f6c4a4'); W.curtain(1.95, 1.42, ZB, .8, .75, '#f6c4a4')
jars(W, .75, YC, -2.98); bowl(W, -.62, YC, -2.80, .13, CO, '#fff0dc'); vz(W, -.98, YC, -2.94, '#5a9cb4', '#ffd85a', 1.0); board(W, .28, YC, -2.80, .38, .24, 6)
W.table(0, -1.55, 2.2, .5, .62, col='#f0cfa0', leg='#5a9cb0', id='banbot'); rug2(W, 0, -.72, 2.2, .40, '#f2a08c', '#fff2dc', '#4a94a8')
lampL(W, -1.0, 1.66, -1.5, CO, .42); lampL(W, 1.0, 1.66, -1.5, CO, .42); hangpot(W, -2.2, 1.72, -.32, PI); hangpot(W, 2.2, 1.72, -.32, '#ffd85a')
W.mark('bang1', -1.72, .05, -.62); W.mark('bang2', 1.72, .05, -.62); W.mark('thungb', .90, .05, -.72)
W.sign('Không che', (-1.72, .22, -.06), .92, .25, post=False, bg='#e0705c', edge='#a84c40'); W.sign('Có che', (1.72, .22, -.06), .92, .25, post=False, bg='#4a9c74', edge='#2f6c50'); [W.box((s*1.72, .05, -.10), (.86, .10, .08), '#8e6656', 'trim') for s in (-1, 1)]
washstand(W, -3.75, -1.0)
bed(W, 3.4, 5.4, -1.35, 'cai'); bed(W, 3.4, 5.4, -2.25, 'cachua'); W.fence(3.3, -3.0, 6.6, -3.0, 'bamboo'); W.fence(-6.6, -2.2, -4.6, -2.2, 'bamboo')
pt(W, -3.12, -.45, .18, .28, '#3f86a4', fl='#f27a90'); pt(W, 3.12, -.45, .18, .28, '#3f86a4', fl='#ffd85a'); vegbasket(W, -3.05, -1.55, 'tomato', .18, .18); vegbasket(W, 5.95, -.85, 'lemon', .2, .18)
nha(-5.6, -3.4, 2.5, '#ffe0a8', '#f0846c', TE, BL); nha(6.3, -4.4, 2.6, '#f8d0c0', '#f0a05c', BL, TE); palm(W, -3.75, -3.8, 1.15); palm(W, 4.2, -3.9, 1.1); palm(W, -7.4, -2.0, 1.0); W.tree(7.2, -2.4, .8, 'banana'); shr(W, -5.4, -1.2, .4, fl='#ffd85a')
thuyen(-1.6, -8.4, 1.8, '#4a8ca8', '#fff6e2'); thuyen(3.2, -9.0, 1.8, '#e07a5c', '#ffd0b0')
# ── c · Hẻm Vành Nắp: chiếc nồi đồng khổng lồ nhìn từ mép: thân nồi quấn khăn ca-rô, gờ miệng nồi, khe hở, rồi vành nắp chìa ra phía trên
W.zone('c')
W.paving(-6.0, 6.0, -4.4, -.06, 'floortile', '#dcecf6')
RN, KN, ZN_ = 3.2, .60, -2.95          # bán kính nồi, độ dẹt theo chiều sâu, tâm
def tien(pr, col, a0=-8, a1=188, n=81, **k):   # tiện nửa trước chiếc nồi bầu dục
    A_ = [math.radians(a0+(a1-a0)*i/(n-1)) for i in range(n)]; m = len(pr); V_ = [(r*math.cos(a), y, ZN_+KN*r*math.sin(a)) for a in A_ for r, y in pr]; W.mesh(V_, [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(n-1) for j in range(m-1)][::1], col, smooth_=True, bake=False, **k)
def dong(P, n):   # đồng sáng, vân búa rất nhẹ
    r = np.hypot(P[:, 0]-W.x0, (P[:, 2]-ZN_)/KN); nn = np.stack([(P[:, 0]-W.x0)/RN, n[:, 1], np.clip((P[:, 2]-ZN_)/KN/RN, 0, 1)], 1); g = nn[:, 1]*.75+nn[:, 2]*.55-nn[:, 0]*.25+nz3(P, 3.2)*.10
    c = mix(mix('#c86a44', '#f0985c', ss(g, -.7, .35)), '#ffe4b4', ss(g, .45, 1.15)); an = np.degrees(np.arctan2((P[:, 2]-ZN_)/KN, P[:, 0]-W.x0)); y = P[:, 1]
    for a0, w, k in ((122, 5.5, .85), (110, 2.2, .7), (58, 3.0, .35)): c = mix(c, np.array(hexrgb('#fff6e0')), np.exp(-((an-a0)/w)**4)*ss(y, 1.70, 1.80)*(1-ss(y, 2.25, 2.36))*k)   # vệt bóng trên nắp
    return c
def caro(P, n):   # khăn ca-rô xanh trắng quấn quanh thân nồi, như khăn của Nồi Lốc Cốc
    a = np.arctan2((P[:, 2]-ZN_)/KN, P[:, 0]-W.x0); u = np.floor(a*RN/.17); v = np.floor((P[:, 1]-.04)/.125); return np.where(((u+v) % 2 < 1)[:, None], hexrgb('#4a9cc8'), hexrgb('#f8fcff'))
def khan(y0, y1, n=62, m=2):
    V_, F_, C0, C1 = [], [], [], []
    for i in range(n):
        for j in range(m):
            q = [(math.radians(8+164*(i+e)/n), y0+(y1-y0)*(j+f)/m) for e, f in ((0, 0), (1, 0), (1, 1), (0, 1))]; o = len(V_); V_ += [(3.10*math.cos(a), y, ZN_+KN*3.10*math.sin(a)) for a, y in q]; (C0 if (i+j) % 2 else C1).append((o, o+1, o+2, o+3))
    for F, c in ((C0, '#4a9cc8'), (C1, '#f4faff')): W.mesh(V_, [f[::-1] for f in F], c, 'trim', bake=False)
khan(.05, .33)
tien([(2.9, .0), (3.06, .03), (3.08, .35), (3.17, .37), (3.215, .42), (3.18, .465), (3.05, .475), (2.60, .44), (2.30, .42)][::-1], dong)
tien([(2.30, .42), (2.22, .7), (2.22, 1.42)][::-1], lambda P, n: mix('#3c5c8c', '#7ca4d0', ss(P[:, 1], .45, 1.35)))   # lòng khe: bóng xanh mát
tien([(2.22, 1.40), (3.02, 1.36), (3.20, 1.38), (3.275, 1.46), (3.24, 1.55), (3.10, 1.60), (2.95, 1.64), (2.72, 1.86), (2.35, 2.10), (1.75, 2.34), (1.05, 2.49), (.40, 2.55), (.0, 2.56)][::-1], dong, a0=-20, a1=200)
tien([(2.36, 2.115), (2.32, 2.135), (2.26, 2.16), (2.22, 2.165)][::-1], '#ffdc8c')
W.cyl((0, 2.52, ZN_), .34, .12, '#f0c45c', prof='trim', res=.8); W.ball((0, 2.90, ZN_), .36, '#f0604c', res=.9)
dots(W, [(3.27*math.cos(a), 1.46, ZN_+KN*3.27*math.sin(a)) for a in np.linspace(math.radians(12), math.radians(168), 19)], .040, '#ffe8b0')
for s in (-1, 1): W.add([hoop((s*3.62, .95, ZN_+.30), .42, .10, 'z', 22, 8)], '#f0b64c'); W.block(s*3.5, ZN_+.3, .4, .25)
[W.block(x, ZN_+KN*math.sqrt(3.2**2-x*x)-.32, .42, .34) for x in np.linspace(-2.6, 2.6, 7)]; W.block(0, -2.9, 3.0, .9)
W.mark('go', 0, .475, -1.09)
W.sign('Hẻm Vành Nắp', (-3.72, 1.02, -.75), 1.45, .32, post=True, bg='#458a88', edge='#2f6664')
for s in (-1, 1):
    cotden(s*3.95, -1.35, 2.35, TE); daylong((s*3.95, 2.35, -1.35), (s*5.7, 2.2, -1.9), 2, .16, .10); W.lamp(s*5.75, -1.05, 1.7, BL); W.bench(s*5.0, -2.0, 1.1, '#4a90b0')
palm(W, -6.6, -2.3, 1.1); palm(W, 6.6, -2.4, 1.1); pt(W, -5.75, -.35, .2, .3, '#3f86a4', fl='#f27a90'); pt(W, 5.75, -.35, .2, .3, '#3f86a4', fl='#ffd85a'); shr(W, -7.2, -1.0, .4, fl='#ffd85a'); shr(W, 7.2, -1.0, .4, fl=PI)
nha(-7.8, -4.0, 2.4, '#cfeae4', '#f0846c', BL, CO); nha(8.0, -4.2, 2.4, '#ffe2c0', '#f0a05c', TE, BL); palm(W, -5.2, -4.2, 1.15); palm(W, 5.0, -4.2, 1.2); thuyen(-4.6, -8.2, 1.8, '#4a8ca8', '#fff6e2'); thuyen(4.4, -8.8, 1.8, '#e07a5c', '#ffd0b0')
W.zone('all', 0); W.mountains('low', amp=.32)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
