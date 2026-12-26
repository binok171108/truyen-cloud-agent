import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch22', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=22, path=None, theme_over=dict(ground=['#d8ccb4', '#ece2cc', '#b8b4a8'], far=['#7cb49c', '#a4d0b4'], density=.10, waterCol=['#4c9cb4', '#78bcc8', '#3484a4', '#dcf2f2'], pine=['#2c6460', '#7cae68'], mount=['#8cb8cc', '#aecfdc', '#d8eaf0'], hill=.25)); W_init(W)
CR, BL, TE, RE, YE, OR, NA = '#fff6e4', '#3c80a6', '#2f7f8c', '#e8604c', '#ffc84a', '#f0884a', '#2f5f84'
r = W.rs; DY = .06; WY = -.20
W.zone('a'); W.water(-60, 16.7, -46, 14, y=WY, shore=.9)
GO = ('#d8b08c', '#c89c7c', '#e2be9c', '#bc9474')
def cau(x0, x1, z0, z1, col=GO, w=.36):   # ván gỗ tuyết tùng lát ngang
    n = int(round((x1-x0)/w)); w = (x1-x0)/n
    for k in range(n): W.box((x0+(k+.5)*w, DY-.04, (z0+z1)/2), (w-.016, .08, z1-z0+.04*(k*5 % 3)), col[(k*7) % len(col)], 'wood')
    for z in (z0+.06, z1-.04): W.box(((x0+x1)/2, DY-.13, z), (x1-x0, .12, .08), '#8c6a58', 'wood')
    W.clear(x0, x1, z0, z1); W.deck(x0, x1, z0, z1, DY)
def coc(x, z, h=.5, cap_=TE): W.cyl((x, DY-.6, z), .075, h+.6, '#a07c64', prof='wood', res=.45); W.add([cyl((x, DY+h, z), (x, DY+h+.05, z), .092, .07, n=10)], cap_, 'trim', res=.5)
def day(a, b, sag=.10, r_=.017, c='#f0d8a4', n=6): W.add(rods([(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t-sag*math.sin(math.pi*t), a[2]+(b[2]-a[2])*t) for t in np.linspace(0, 1, n)], r_, m=4), c, res=.3)
def thung(x, z, R_, h, c, y): W.add(lathe([(0, 0), (R_*.86, 0), (R_, h*.35), (R_, h*.65), (R_*.86, h), (0, h)], (x, y, z), n=14), lambda P, n: np.where((np.abs(np.abs(P[:, 1]-y-h*.5)-h*.27) < h*.05)[:, None], hexrgb('#e8d0a0'), hexrgb(c)), 'trim', res=.5); W.block(x, z, R_)
def phao(x, y, z, c0, c1, s=1.0, rz=0): W.add([ell((x, y, z), .058*s, .105*s, .058*s, (0, 0, rz)), cap((x, y+.09*s, z), (x, y+.17*s, z), .014*s)], lambda P, n: np.where((np.abs(P[:, 1]-y) < .034*s)[:, None], hexrgb(c1), hexrgb(c0)), 'trim', res=.36)
HO = []
def tan(x, z, rx, rz, n=40, L=.42, bong=True):   # ngọn tảo bẹ trải trên mặt nước: lá dài mép vàng, phao tròn, cuống
    V_, F_ = [], []; bb = []
    for k in range(n):
        a, q = r.uniform(0, PI2), math.sqrt(r.random()); X, Z = x+math.cos(a)*q*rx, z+math.sin(a)*q*rz
        if any(abs(X+.05-hx) < ex and abs(Z-hz) < ez for hx, hz, ex, ez in HO): continue
        d = r.uniform(-.5, .5)+(math.pi if r.random() < .3 else 0); leaf(V_, F_, (X, WY+.025+.02*r.random(), Z), d, L*r.uniform(.7, 1.25), .038*r.uniform(.8, 1.3), .10, .10, 3)
        if bong and k % 2 == 0: bb.append(ball((X-.02, WY+.045, Z), .030*r.uniform(.8, 1.25)))
    W._two(V_, F_, lambda P, m: mix('#7c7a30', '#dcb848', ss(nz3(P, 3.5)+.4*nz3(P, 11, 4), -.5, .7)))
    if bb: W.add(bb, lambda P, m: mix('#b8902c', '#ffe898', ss(m[:, 1], -.2, .9)), 'trim', res=.2, bake=False)
def mom_(x, z, s=1.0, pines=((-.5, .75), (.4, 1.0)), top='#7cac74'):   # mỏm đá ven biển có thông
    W.add([ell((x+a*s, WY-.1+b*s*.4, z+e*s), c*s, b*s, c*.6*s, (0, 0, t)) for a, b, c, e, t in ((0, .80, 1.35, 0, 4), (-1.2, .50, .9, .2, -6), (1.25, .56, .95, .1, 5), (.5, .55, .7, .6, 0))], lambda P, n: mix(mix(mix('#6c7c98', '#b4b8bc', ss(n[:, 0]*.3+n[:, 2]*.5+nz3(P*np.array([1, 2.5, 1]), 1.6)*.6, -.5, .7)), '#4a5c7c', ss(-P[:, 1], .02, .16)), mix(top, '#b4d08c', ss(nz3(P, 1.2), -.3, .6)), ss(n[:, 1]+nz3(P, 1.4)*.4, .50, .78)), 'distant', res=.55, bake=False)
    for a, q in pines: W.tree(x+a*s, z-.1, q, 'pine', y=WY+.80*s*(1.05-.25*abs(a)))
# ── a · cầu gỗ và nhà thuyền ốp ván
cau(-14, 5.4, -3.30, 1.34)
xetin(W, -3.95, -1.35, y=DY)
XR = 1.55; W.room(XR, -1.62, w=2.9, d=1.55, h=2.02, wall=('shingle', '#e0b888'), floor=('deck', '#e8c8a0'), roof=('shingle', '#4a94a0'), rtype='gable', back_window=[(-.62, 1.30, .82, .70)], side=.5, posts=CR, beam=TE, rh=3.2, oh=.36, ridge='#2f6c7c', fy=DY+.02); ZB = -3.17+.04
W.sign('Nhà Thuyền Vịnh Tảo', (XR, 2.62, -1.34), 2.05, .34, bg=NA, edge='#ffd884'); [W.box((XR+q*.8, 2.30, -1.42), (.07, .42, .06), '#8c6a58', 'wood') for q in (-1, 1)]
for x, c0, c1 in ((-1.18, RE, CR), (-.92, YE, TE), (.92, '#5ab0c4', CR), (1.18, OR, NA)): W.add([rod((XR+x, 1.98, -1.42), (XR+x, 1.72, -1.42), .008, m=3)], '#c8a878', res=.3); phao(XR+x, 1.60, -1.40, c0, c1, 1.0)
W.table(XR-.55, -2.65, 1.1, .46, .54, id='ban', col='#e8c08c', leg=BL, y=DY+.02); W.add([ring((XR-.72, DY+.60+.035*k, -2.62), .13-.012*k, .024, 'y', 10) for k in range(2)], '#f2d49a', res=.2); W.lantern(XR-.25, DY+.57, -2.65, .10, YE); W.picture(XR+.62, 1.42, ZB, .56, .44, 'hill'); lifering(W, XR+.62, .92, ZB+.06, .17, RE); thung(XR+.98, -2.72, .2, .5, '#4a94a8', DY+.02)
# mái chèo dựng bên cột
for x, c in ((XR+1.62, YE), (XR+1.76, RE)): W.add([cap((x, DY, -1.70), (x+.04, 1.45, -1.86), .018)], '#e0b888', res=.35); W.add([ell((x+.045, 1.58, -1.875), .065, .17, .014)], c, 'trim', res=.4)
W.mark('gia', 3.95, DY+.012, -.62); W.clear(3.2, 4.8, -1.2, -.1)
# giá thuyền xuồng nhiều màu
KX, KZ = 5.35, -2.45
for s in (-1, 1): W.add([cap((KX+s*.72, DY, KZ-.28), (KX+s*.72, 1.62, KZ-.28), .04), *[cap((KX+s*.72, .30+.46*k, KZ-.30), (KX+s*.72, .36+.46*k, KZ+.26), .028) for k in range(3)]], '#a07c64', 'wood', res=.4)
for k, (c0, c1) in enumerate(((YE, CR), ('#3fa0b4', CR), ('#f07a5c', YE))): W.add([ell((KX, .46+.46*k, KZ), 1.18, .125, .23)], lambda P, n, c0=c0, c1=c1, y=.46+.46*k: np.where((np.abs(P[:, 1]-y) < .022)[:, None], hexrgb(c1), hexrgb(c0)), 'trim', res=.8); W.add([ell((KX, .56+.46*k, KZ+.03), .30, .045, .13)], NA, 'trim', res=.5)
W.block(KX, KZ, 1.1, .30)
for x in (-6.6, -5.6): coc(x, -3.1, .42)
coc(-2.45, -3.12, .46); coc(-3.45, -3.12, .46); day((-3.45, DY+.42, -3.12), (-2.45, DY+.42, -3.12)); W.block(-2.95, -3.12, .7, .1); coc(-4.7, -3.12, .46); day((-4.7, DY+.42, -3.12), (-3.45, DY+.42, -3.12)); W.box((-1.25, DY+.05, -3.20), (2.3, .10, .12), CR, 'trim')
for x, z, c in ((-6.15, -2.35, '#5a9cc0'), (-5.75, -2.55, OR), (-6.5, -2.7, '#4a94a0')): thung(x, z, .19, .46, c, DY)
for k, x in enumerate((-3.25, -2.95, -2.65)): phao(x, DY+.22, -3.04, (RE, YE, '#5ab0c4')[k], CR, .85, (k-1)*8)
W.lamp(-.30, -1.55, 1.7, NA)
HO += [(-2.15, -5.75, .52, .52)]; tan(-2.15, -5.8, 1.5, .65, 48); tan(1.9, -5.2, 1.6, .7, 10, bong=False); tan(-5.5, -5.2, 2.0, .8, 16, bong=False)
for x, z, c in ((-3.3, -7.6, RE), (.3, -7.9, YE)): buoy(W, x, z-.8, y=WY-.1, s=.8, c0=c)
mom_(-3.4, -14.5, 1.9, ((-.7, 1.0), (.25, 1.35), (.95, .9))); mom_(6.0, -13.0, 1.6, ((-.6, 1.1), (.3, .85)))
# sư tử biển nằm phơi nắng trên đá xa
W.add([ell((-6.6, WY, -8.6), 1.0, .30, .5)], lambda P, n: mix('#6c7c98', '#c0c4cc', ss(n[:, 1], -.2, .8)), 'distant', res=.6, bake=False); W.add([p for x, s, d in ((-6.95, .8, 1), (-6.25, 1.0, -1)) for p in (ell((x, WY+.36, -8.6), .34*s, .13*s, .14*s, (0, 0, d*10)), cap((x+d*.22*s, WY+.40, -8.6), (x+d*.36*s, WY+.66*s, -8.55), .10*s, .07*s), ell((x+d*.42*s, WY+.70*s, -8.52), .09*s, .065*s, .07*s))], lambda P, n: mix('#6c4c44', '#b48c70', ss(n[:, 1], -.3, .9)), 'distant', res=.45, bake=False)
# ── b · chiếc thuyền gỗ thả neo giữa thảm tảo
W.zone('b')
cau(-7.1, -5.0, -.75, 1.34, w=.36)   # ván cầu bắc sang thuyền
XB0, XB1 = -5.05, 4.25; HB = lambda x: .30+.30*abs((x+.4)/4.65)**2.6
n_ = 18; w_ = .46
for k in range(5): z = 1.12-.62*k; W.box(((XB0+XB1)/2, DY-.04, z), (XB1-XB0, .08, .60), ('#e8d0a8', '#dcc094', '#f0dcb8')[k % 3], 'wood', 'planks')
W.clear(XB0, XB1, -1.75, 1.45); W.deck(XB0, XB1, -1.66, 1.42, DY); W.box(((XB0+XB1)/2, -.10, 1.44), (XB1-XB0, .26, .08), TE, 'trim'); W.box(((XB0+XB1)/2, DY, 1.46), (XB1-XB0, .07, .10), CR, 'trim')
XS = np.linspace(XB0, XB1, 25); GZ = lambda x: -1.72+.22*abs((x+.4)/4.65)**3
W.mesh([(x, DY-.02, GZ(x)) for x in XS]+[(x, DY+HB(x), GZ(x)-.05) for x in XS], [(k, k+1, k+26, k+25) for k in range(24)], lambda P, n: mix('#3a8c9c', '#5cb0b8', ss(P[:, 1], .1, .5)), 'trim', flip_to=(0, 0, 1), smooth_=True)
W.add(rods([(x, DY+HB(x)+.02, GZ(x)-.05) for x in XS], .052, m=6), CR, 'trim', res=.4); W.block(-.4, -1.76, 4.6, .12)
[W.box((x, DY+HB(x)*.48, GZ(x)+.02), (.07, HB(x)*.95, .06), CR, 'trim') for x in np.linspace(XB0+.5, XB1-.5, 9)]
# buồng lái nhỏ
CXB, CZB = -3.55, -1.12; W.box((CXB, .72, CZB), (1.25, 1.32, .92), CR, 'architecture', 'clapboard'); W.box((CXB, 1.43, CZB), (1.55, .11, 1.22), '#2f7f94', 'trim'); W.box((CXB, 1.52, CZB), (1.25, .09, .95), '#4a9cac', 'trim'); W.block(CXB, CZB, .68, .50)
W.add([cyl((CXB-.30, .92, CZB+.44), (CXB-.30, .92, CZB+.485), .19, n=20)], YE, 'trim', res=.7); W.add([cyl((CXB-.30, .92, CZB+.47), (CXB-.30, .92, CZB+.50), .145, n=20)], '#7cc4d8', 'trim', res=.7); W.box((CXB+.32, .62, CZB+.47), (.40, 1.02, .04), BL, 'trim'); W.box((CXB+.32, .86, CZB+.49), (.24, .30, .03), '#9cd8e4', 'trim'); W.ball((CXB+.18, .55, CZB+.51), .028, YE, res=.4)
W.cyl((CXB-.35, 1.55, CZB-.1), .10, .42, RE, prof='trim', res=.6); W.cyl((CXB-.35, 1.86, CZB-.1), .105, .08, CR, prof='trim', res=.6); W.sign('Thuyền Ngắm Xa', (CXB+.02, 1.72, CZB+.42), 1.22, .27, bg=NA, edge='#ffd884'); lifering(W, CXB-.42, .42, CZB+.50, .13, RE)
# cột buồm, dây phao, neo
MX = 3.75; W.cyl((MX, DY, -1.42), .055, 2.75, '#c8925c', prof='wood', res=.45); W.ball((MX, 2.86, -1.42), .08, YE, res=.4); W.block(MX, -1.42, .12); day((MX, 2.70, -1.42), (CXB+.5, 1.62, CZB), .12, .012, '#f0e0c0', 9); W.bunting((MX, 2.60, -1.44), (CXB+.55, 1.60, CZB+.1), 12, .20, ('#3c80a6', '#fff0cc', '#e8604c', '#ffc84a', '#4fa8a8')); day((MX, 2.55, -1.42), (4.1, .62, -1.55), .02, .012, '#f0e0c0')
W.add([cap((MX, .95, -1.40), (MX+.0, 1.22, -1.22), .02)], NA, res=.4); W.add([cyl((MX, .95, -1.33), (MX, 1.22, -1.33), .10, .07, n=10)], YE, 'glow', res=.5, bake=False)
W.crate(-2.45, -1.32, .36, y=DY, col='#5aa4b8'); W.add([ring((-2.45, DY+.40+.032*k, -1.32), .12-.012*k, .022, 'y', 10) for k in range(2)], '#f2d49a', res=.2)
W.sign('Dừng ở đây nhé!', (2.78, .72, -1.52), 1.15, .28, bg=RE, edge='#a83c34', post=True)
# dây phao giữ khoảng cách
PX = np.linspace(-4.6, 3.4, 9)
for k, x in enumerate(PX): W.add([ell((x, WY+.05, -2.85), .085, .075, .085)], (OR, CR)[k % 2], 'trim', res=.4)
for a, b in zip(PX[:-1], PX[1:]): day((a, WY+.05, -2.85), (b, WY+.05, -2.85), .03, .012, n=4)
# thảm tảo nổi của bè rái cá (chừa chỗ cho bụng các bạn)
HO += [(-.55, -4.70, .52, .52), (1.75, -5.0, .50, .24), (-2.65, -5.0, .42, .30), (.55, -6.45, .40, .32), (-1.72, -5.65, .28, .22)]
for x, z, rx, rz, n in ((-.55, -4.80, 1.35, .62, 60), (1.75, -5.0, 1.05, .5, 34), (-2.75, -5.1, 1.0, .5, 20), (.55, -6.5, 1.5, .5, 20), (-1.9, -6.0, 1.2, .5, 18), (-4.6, -5.8, 1.1, .7, 12), (3.2, -6.6, 1.0, .5, 10)): tan(x, z, rx, rz, n)
mom_(-6.0, -15.0, 1.9, ((-.8, .9), (.05, 1.35), (.75, 1.0))); mom_(2.6, -17.0, 1.5, (), '#8cb48c')
# bãi đá ven bờ
dacum(W, 5.45, -2.5, .5, '#b8bcc8'); dacum(W, 6.05, -1.5, .5, '#a8b0c0'); W.tree(4.85, -2.95, .95, 'pine'); duongxi(W, 5.55, -1.05, .38); saobien(W, 5.0, 1.05, .12, '#b06ac0'); vooc(W, 5.6, 1.1, .1); khuc(W, 5.2, -.85, .8, .09, 8, '#b8a494', False)
# ── c · rừng tảo bẹ dưới nước
W.zone('c'); W.sea(-5.9, 44, sand=('#dcd8c0', '#f0ecd8', '#a8bcb8')); W.zone('c'); congbong(W, -5.4, col='#c8a044')
ZC = -1.75
W.clay([([ell((0, .02, ZC), 2.05, .20, 1.02), ell((-1.2, .0, ZC+.25), 1.0, .19, .72), ell((1.25, .0, ZC+.2), 1.0, .19, .74)], lambda P, n: mix(mix('#54688c', '#a4b4c4', ss(n[:, 1]*.5+n[:, 2]*.4+nz3(P, 4)*.3, -.3, .6)), mix('#6cb4a8', '#b4e0c8', ss(nz3(P, 3), -.3, .5)), ss(n[:, 1], .72, .93)))], (0, 0, 0), 0, voxel=.05, tris=1500, clay_amp=.014, prof='stone'); W.block(0, ZC, 1.95, .95); W.mark('be', 0, .20, ZC)
# vòm nhọn bằng hai cây tảo uốn vào nhau, phía sau là khoảng nước sáng
G = lambda t, s, q=1.0: (s*2.30*q*(1-t**2.1), .05+2.72*q*t**.86, -3.45); TT = np.linspace(0, 1, 15)
W.mesh([G(t, -1, .97) for t in TT]+[G(t, 1, .97) for t in TT[::-1]]+[(0, .6, -3.5)], [(k, k+1, 30) for k in range(29)]+[(29, 0, 30)], lambda P, n: mix('#d4f0dc', '#f6fdf0', ss(P[:, 1], .1, 2.5)), 'trim', flip_to=(0, 0, 1), bake=False)
for s in (-1, 1):
    W.add([cap(G(TT[i], s), G(TT[i+1], s), .055-.0016*i, .055-.0016*(i+1)) for i in range(14)], '#8c7a34', 'trim', res=.32, bake=False); V_, F_ = [], []; bb = []
    for k, t in enumerate(np.linspace(.05, .97, 15)): p = G(t, s, 1.01); out = 1 if k % 3 else .3; leaf(V_, F_, (p[0]+s*.05, p[1], -3.38+.04*(k % 2)), (0 if s > 0 else math.pi)+(k % 2-.5)*.7*s, .52, .070, .45*out+.1, .55, 3); bb.append(ball((p[0]+s*.07, p[1]+.02, -3.36), .062))
    W._two(V_, F_, lambda P, m: mix('#6c7430', '#e0bc4c', ss(nz3(P, 3)+m[:, 1]*.3, -.5, .7))); W.add(bb, lambda P, m: mix('#c0942c', '#fff0a4', ss(m[:, 1]+m[:, 2]*.3, -.2, .9)), 'trim', res=.4, bake=False)
CT_ = ('#5c7030', '#d8b848')
for x, z, h, n in ((-3.35, -3.2, 3.4, 3), (-4.6, -2.4, 3.2, 3), (3.45, -3.3, 3.5, 3), (4.7, -2.5, 3.2, 3), (-5.9, -3.9, 3.6, 3), (6.0, -3.9, 3.6, 3), (-2.6, -5.0, 3.6, 2), (2.7, -5.1, 3.6, 2)): taobe(W, x, z, h, n, CT_)
taobe(W, -5.05, -.75, 2.8, 2, CT_); taobe(W, 5.35, -.8, 2.9, 2, CT_)
dacum(W, -3.95, -1.75, .62, '#7c90b4'); dacum(W, 4.05, -1.85, .60, '#8890b8'); dacum(W, 6.3, -1.7, .7, '#7c90b4'); vomda(W, 7.4, -4.6, 2.6, 2.0, '#7c98bc')
haiquy(W, -2.95, -2.35, .42, '#7cd0a0', '#2f9c8c', n=16); haiquy(W, 3.05, -2.4, .42, '#a8e0a8', '#3aa894', n=16); haiquy(W, 5.55, -1.55, .30, '#f0a8c0', '#c86a9c', n=12)
for x, z, s in ((-3.6, -1.0, .15), (-4.15, -.95, .13), (3.75, -1.15, .16), (2.55, -.85, .12), (4.6, -1.2, .14), (-2.5, 1.2, .12), (4.3, 1.15, .13)): caugai(W, x, z, s, ('#6a4a9c', '#8c4a8c')[int(x*10) % 2])
for x, z, c in ((-1.9, 1.2, OR), (.9, 1.25, '#a86ac8'), (3.2, 1.2, '#ff8a6c'), (-4.3, .95, '#a86ac8')): saobien(W, x, z, .13, c)
for x, y, z, c in ((-1.55, .22, -1.15, OR), (1.62, .21, -1.2, '#a86ac8')): saobien(W, x, z, .12, c, y=y)
vooc(W, .1, 1.3, .11); vooc(W, -3.4, 1.15, .1, '#d8c0f0'); cobien(W, -3.2, -.95, .34, 14, ('#2f7a6c', '#8cc46c')); cobien(W, 5.0, .9, .3, 12, ('#2f7a6c', '#8cc46c'))
W.mark('nhom', -2.75, .0, -.45); W.sign('Rừng Tảo Bẹ', (3.85, 1.12, -1.40), 1.22, .32, bg=NA, edge='#ffd884', post=True)
# ── chung
W.zone('all', 0); nenbien(W, 8.0, 27, z=-6.4, n=5, cols=('#5c88a8', '#5c9c9c', '#7088b0', '#64a0a4')); W.mountains('low', amp=.65)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
