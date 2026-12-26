import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
XANH = dict(ground=['#8cbc4c', '#a8d25c', '#78ac48'], far=['#7cb86c', '#a8d078'], hill=.55, leaf=['#3f8468', '#62a45c', '#98c45c', '#cfe07c'], grass=['#d8ee7c', '#a4d458', '#74b44c', '#4c9048'], density=.95, flowers=dict(butter=1.2, daisy=1, lavender=.4), mount=['#8cacd4', '#b0c8e4', '#e4eefa'], edge='#d8c878')
W = World('/home/user/book/ch12', zones=dict(a=-12.5, b=0, c=12.5), theme='savanna', seed=12, path='sand', theme_over=XANH); W_init(W)
CR, BL, TE, RE, YE, GO = '#fff6e2', '#3c80a6', '#458a88', '#e0604c', '#ffc84a', '#9a6c50'
def tranh(x, y0, z, r, h, n=22):   # mái tranh hình nón hai lớp
    W.add(lathe([(0, .06), (r, 0), (r*1.02, .07), (r*.52, h*.54), (r*.56, h*.52), (r*.55, h*.60), (.09, h), (0, h*1.03)], (x, y0, z), n=n), lambda P, m: mix('#e8c078', '#a87c4c', ss(np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-x)*26)+nz3(P, 9)*.8, .1, 1.1)*.55), 'trim', res=1.0); W.add([cyl((x, y0+h*.98, z), (x, y0+h+.12, z), .10, .05, n=10)], '#a87c4c', 'trim', res=.6)
def hoarao(x, z, s=.3, c='#ffd85a'):   # khóm hoa dại đồng cỏ
    y = W.h(W.x0+x, z); blades(W, x, z, 9, s*.9, s*.4, '#4c9048', '#b8dc64', .016, .35); r = W.rs; bloom(W, [(x+r.uniform(-.6, .6)*s, y+r.uniform(.6, 1.0)*s, z+r.uniform(0, .3)*s) for _ in range(6)], .045, c)
def biencay(x, z, h=.55):   # cây keo con trong bầu đất
    y = W._floor(x, z); W.add([cyl((x, y, z), (x, y+.15, z), .065, .085, n=10)], W.rs.choice(('#5a4a5c', BL, '#c8745c')), 'trim', res=.5); W.add([rod((x, y+.13, z), (x+.02, y+h, z), .010, m=4)], GO, res=.3)
    W.add([ell((x+a*.10, y+h*b, z+c*.05), .11, .028, .075) for a, b, c in ((-1, .72, 0), (1, .82, .5), (0, 1.0, 0))], lambda P, n: mix('#3f8a5c', '#b4dc68', ss(n[:, 1], -.4, .9)), 'foliage', res=.24)
# ── a · hồ nước buổi sớm, trạm tròn mái tranh
W.zone('a')
W.water(-.95, 5.2, -7.4, -4.35, y=-.10, shore=.85); xetin(W, -2.75, -1.05)
X, Z = 1.72, -2.72
W.add([cyl((X, 0, Z), (X, 1.22, Z), .98, .94, n=30)], lambda P, n: mix('#f6e2c0', '#fff4dc', ss(n[:, 2], -.4, .8)), 'architecture', 'plaster', res=1.0); W.add([cyl((X, 0, Z), (X, .20, Z), 1.03, 1.00, n=30)], '#c8b8a4', 'stone', res=1.0); W.block(X, Z, 1.0, 1.0); W.clear(X-1.2, X+1.2, Z-1.1, Z+1.2)
for k, a in enumerate(np.linspace(.35, math.pi-.35, 15)):   # dải hoa văn tam giác xanh, đỏ quanh tường
    if abs(a-math.pi/2) > .36: W.add([ell((X+math.cos(a)*.955, .98+.05*(k % 2), Z+math.sin(a)*.955), .055, .055, .02, (0, 90-math.degrees(a), 45))], (BL, RE)[k % 2], 'trim', res=.3)
tranh(X, 1.16, Z, 1.42, 1.18)
W.box((X, .50, Z+.955), (.56, 1.0, .06), BL, 'trim', r=.06); W.box((X, .49, Z+.985), (.42, .86, .04), '#5a9cb4', 'trim', r=.05); W.ball((X+.14, .50, Z+1.01), .025, YE, res=.3)
for s in (-1, 1): W.box((X+s*.66, .62, Z+.70), (.30, .30, .05), CR, 'trim', rot=(0, s*43, 0)); W.box((X+s*.675, .62, Z+.715), (.22, .22, .05), '#8cc8dc', 'trim', rot=(0, s*43, 0))
W.sign('Trạm Cây Keo', (X, 1.36, Z+1.52), 1.25, .27, bg=TE, edge='#2f6664'); [W.add([rod((X+s*.56, 1.44, Z+1.48), (X+s*.56, 1.62, Z+1.00), .014, m=4)], GO, res=.3) for s in (-1, 1)]
W.bench(X-1.32, -1.75, .8, col='#c8925c', back=False); W.barrel(X+1.34, -2.25, .22, .55, BL); basket(W, X+1.18, -1.72, .15, .18, fill='#f0a84c'); jug(W, X-1.5, .37, -1.75, 1.0, '#e0845c'); W.pot(X-.62, -1.55, .13, .22, '#d98a5c', fl='#ffd85a')
W.mark('gia', 3.62, .012, -.62); W.clear(2.9, 4.4, -1.2, -.1)
acacia(W, -5.3, -3.0, 1.12); acacia(W, 5.7, -3.3, 1.05); acacia(W, 3.6, -9.3, 1.1)
reeds(W, -.3, -4.05, 8, .55); reeds(W, 3.4, -4.1, 10, .75); reeds(W, 4.6, -4.2, 8, .6); reeds(W, 1.2, -7.7, 10, .7)
dacum(W, 5.0, -1.9, .45, '#e4d4c0'); dacum(W, -.15, -7.9, .5, '#e4d4c0'); W.rock(-1.15, -3.9, .16, '#e4d4c0'); W.rock(-4.4, -1.2, .22, '#e4d4c0'); khuc(W, 4.85, -.95, .9, .11, 8, nam=False)
senta(W, 1.9, -.09, -4.9, .8, '#f29ec0', 3); senta(W, .1, -.09, -4.75, .55, '#fff0f8', 3)
for x, z, s, c in ((-4.55, -.7, .34, '#ffd85a'), (.35, -1.9, .26, '#f29eb6'), (2.95, -1.75, .28, '#ffd85a'), (-3.9, -2.4, .34, '#fff6ec'), (4.6, -2.9, .34, '#f0846c'), (-6.3, -1.1, .4, '#f0846c')): hoarao(x, z, s, c)
coto(W, -6.2, -2.1, .75, '#6cac4c', '#e8ec90', 14); coto(W, 6.4, -1.4, .65, '#6cac4c', '#e8ec90', 14); coto(W, -3.2, -3.4, .6, '#6cac4c', '#e8ec90', 10)
# ── b · tháp gỗ, cột vạch mét, bữa sáng trên ngọn keo
W.zone('b')
TX, TZ = -3.15, -2.55
for a in (-1, 1):
    for b in (-1, 1): W.cyl((TX+a*.80, 0, TZ+b*.66), .065, 2.62, GO, prof='wood', res=.4)
    W.add([rod((TX+a*.80, .08, TZ+.70), (TX-a*.80, 1.20, TZ+.70), .030, m=5)], '#b8845c', 'wood', res=.4)
W.box((TX, 1.28, TZ), (1.86, .09, 1.55), '#e0b078', 'wood', 'deck')
for z_ in (TZ-.70, TZ+.70): W.box((TX, 1.82, z_), (1.72, .06, .06), '#c8925c', 'wood'); [W.box((TX+q*.27, 1.56, z_), (.045, .48, .035), '#5a9cb4', 'trim') for q in range(-3, 4)]
W.add([extr([(-1.22, 0), (1.22, 0), (.16, .62), (-.16, .62)], 2.0)], lambda P, m: mix('#e0b468', '#a87c4c', ss(np.sin(P[:, 1]*30)*.5+nz3(P, 7)*.6, .1, .9)*.6), 'trim', at=(TX, 2.50, TZ), res=.6)
for s in (-1, 1): W.add([rod((TX+1.18+s*.17, .0, TZ+.35), (TX+.92+s*.17, 1.40, TZ-.05), .028, m=5)], GO, 'wood', res=.4)
[W.add([rod((TX+1.18-.26*t-.17, 1.40*t, TZ+.35-.40*t), (TX+1.18-.26*t+.17, 1.40*t, TZ+.35-.40*t), .020, m=5)], '#c8925c', 'wood', res=.4) for t in (.15, .33, .51, .69, .87)]
W.add([cap((TX+.2, 1.98, TZ+.60), (TX+.46, 2.06, TZ+.66), .045, .065)], BL, res=.5); W.add([rod((TX+.32, 1.84, TZ+.62), (TX+.32, 1.99, TZ+.62), .02, m=5)], GO, res=.4); W.block(TX, TZ, .92, .80); W.block(TX+1.15, TZ+.2, .3, .25); W.clear(TX-1, TX+1.4, TZ-.9, TZ+.9)
W.barrel(TX-.35, TZ+.05, .2, .45, TE); W.sack(TX+.35, TZ-.1, .3)
W.fence(-1.75, -.62, 4.4, -.62, 'rope'); W.sign('Đừng cho\nbạn ấy ăn nhé!', (2.98, 1.12, -.86), 1.0, .42, bg='#fff4dc', fg='#b8483a', edge='#e0a45c', post=True)
acacia(W, 3.55, -3.70, .98); acacia(W, -6.0, -4.2, 1.1); acacia(W, 6.4, -4.4, 1.05); acacia(W, -1.9, -10.5, 1.1)
W.water(-1.2, 3.8, -10.2, -8.4, y=-.02, shore=1.0)
W.clear(.35, .95, -3.8, -3.2); W.mark('cot', .60, W.h(.60, -3.62), -3.62); W.mark('keo', 1.02, 2.22, -3.18)
dacum(W, 4.75, -2.5, .62, '#e4d4c0', 5); dacum(W, -4.75, -1.35, .4, '#e4d4c0'); khuc(W, 1.55, -2.0, 1.0, .12, -6, nam=False); W.rock(-1.35, -3.9, .2, '#e4d4c0'); W.rock(.05, -4.6, .15, '#e4d4c0')
for x, z, s, c in ((-1.35, -1.6, .3, '#ffd85a'), (.45, -1.5, .26, '#fff6ec'), (2.55, -1.55, .32, '#f0846c'), (4.3, -1.6, .34, '#ffd85a'), (-5.3, -1.9, .36, '#f29eb6'), (3.5, -2.7, .3, '#fff6ec'), (-.6, -5.2, .36, '#ffd85a')): hoarao(x, z, s, c)
coto(W, -4.6, -3.7, .7, '#6cac4c', '#e8ec90', 14); coto(W, 5.4, -1.5, .6, '#6cac4c', '#e8ec90', 12); coto(W, 1.6, -5.4, .6, '#6cac4c', '#e8ec90', 12); coto(W, -1.75, -5.6, .7, '#6cac4c', '#e8ec90', 12)
# ── c · vườn ươm cây keo, sân cát tròn và tấm phông trời xanh
W.zone('c')
W.add([cyl((0, 0, -1.72), (0, .13, -1.72), 1.86, 1.80, n=44)], '#f0dcae', 'stone', 'sand', res=1.0); W.block(0, -1.72, 1.80, 1.45); W.clear(-1.95, 1.95, -3.6, .1); W.mark('be', 0, .13, -1.72)
for k, a in enumerate(np.linspace(0, PI2, 31)[:-1]): r_ = .085+.018*(k % 3); W.add([cyl((math.cos(a)*1.88, 0, -1.72+math.sin(a)*1.82), (math.cos(a)*1.88, .15+.05*(k % 2), -1.72+math.sin(a)*1.82), r_, n=9)], lambda P, n: mix('#a8744c', '#f0cc94', ss(n[:, 1], .4, .8)), 'wood', res=.5)
for s in (-1, 1): W.add([cyl((s*2.05, -.05, -3.72), (s*2.12, 1.5, -3.75), .095, .080, n=9), cyl((s*2.12, 1.48, -3.75), (s*1.98, 2.86, -3.72), .080, .065, n=9), cyl((s*2.10, 1.75, -3.75), (s*2.42, 2.30, -3.72), .045, .025, n=7)], '#a87a58', 'wood', res=.6); W.block(s*2.08, -3.74, .12)
W.add([cyl((-2.30, 2.78, -3.70), (2.30, 2.84, -3.70), .060, .055, n=9)], '#b8845c', 'wood', res=.6)
nx = 25; xs_ = np.linspace(-1.90, 1.90, nx); top = [2.70+.05*math.cos(x*8.27) for x in xs_]; V_ = [(x, t, -3.66+.03*math.sin(x*7)) for x, t in zip(xs_, top)]+[(x, 1.4, -3.64+.04*math.sin(x*7)) for x in xs_]+[(x, .16+.03*math.cos(x*5), -3.60+.05*math.sin(x*7)) for x in xs_]
W.mesh(V_, [(k+j*nx, k+1+j*nx, k+1+(j+1)*nx, k+(j+1)*nx) for j in (0, 1) for k in range(nx-1)], lambda P, n: mix('#cdeef6', '#7cc4e0', ss(P[:, 1], .3, 2.7)), 'trim', flip_to=(0, 0, 1), bake=False)
[W.add([cap((x, 2.66, -3.63), (x, 2.86, -3.63), .022)], CR, res=.3) for x in np.linspace(-1.75, 1.75, 8)]
# bàn xương mẫu bằng gỗ, phía sau cột cổ người
W.box((.90, .62, -2.45), (1.62, .06, .42), '#d8a46c', 'wood', 'planks'); [W.box((.90+q*.70, .37, -2.45), (.07, .50, .34), GO, 'wood') for q in (-1, 1)]; W.box((.90, .655, -2.45), (1.50, .016, .34), BL, 'trim', r=.006); W.deck(.1, 1.7, -2.66, -2.24, .665)
# nhà lưới ươm cây (trái)
HX, HZ = -4.15, -3.0
for a in (-1, 0, 1):
    for b in (-1, 1): W.cyl((HX+a*1.12, 0, HZ+b*.75), .045, 1.72-.12*(b < 0), GO, prof='wood', res=.4)
W.mesh([(HX-1.28, 1.66, HZ+.95), (HX+1.28, 1.66, HZ+.95), (HX+1.28, 2.02, HZ), (HX-1.28, 2.02, HZ), (HX+1.28, 1.62, HZ-.9), (HX-1.28, 1.62, HZ-.9)], [(0, 1, 2, 3), (3, 2, 4, 5)], lambda P, n: mix('#4f9aa0', '#8cd0c8', (np.sin(P[:, 0]*22) > 0)*.6), 'trim', 'fabric', flip_to=(0, 1, 0))
W.sign('Vườn Ươm Cây Keo', (HX, 1.56, HZ+.90), 1.75, .28, bg=RE, edge='#a03c34')
for z_, y_ in ((HZ+.30, .34), (HZ-.35, .62)):
    W.box((HX, y_, z_), (2.1, .06, .42), '#d8a46c', 'wood', 'planks'); [W.box((HX+a*.98, y_/2, z_), (.06, y_, .34), GO, 'wood') for a in (-1, 1)]; W.deck(HX-1.05, HX+1.05, z_-.21, z_+.21, y_+.03); [biencay(HX+q*.38, z_, .44+.05*(q % 2)) for q in (-2, -1, 0, 1, 2)]
W.block(HX, HZ, 1.2, .85); W.clear(HX-1.3, HX+1.3, HZ-1, HZ+1)
# bồn nước xanh trên giàn (phải) và hàng cây con
for a in (-1, 1):
    for b in (-1, 1): W.cyl((4.15+a*.42, 0, -3.05+b*.34), .05, .95, GO, prof='wood', res=.4)
W.box((4.15, .98, -3.05), (1.15, .08, .95), '#d8a46c', 'wood', 'planks'); W.add(lathe(curve([(.52, 0), (.55, .1), (.55, .72), (.44, .86), (.12, .92)], 3), (4.15, 1.02, -3.05), n=22), lambda P, n: mix('#4a98b8', '#7cc4d8', ss(np.sin(P[:, 1]*34), .5, .9)*.7), 'trim', res=.9); W.add([cyl((4.15, 1.93, -3.05), (4.15, 1.99, -3.05), .15, n=12)], BL, 'trim', res=.6)
W.add([rod((4.15, 1.10, -2.55), (4.15, .30, -2.45), .028, m=6), rod((4.15, .30, -2.45), (3.95, .22, -2.30), .024, m=6)], '#c8d4dc', 'trim', res=.5); W.block(4.15, -3.05, .6, .5); W.barrel(3.80, -2.12, .20, .36, TE)
[biencay(x, z, .50+.05*(k % 3)) for k, (x, z) in enumerate(((3.0, -2.55), (3.35, -2.95), (4.75, -1.75), (5.15, -2.05), (5.55, -1.7), (5.0, -1.35), (5.45, -1.2), (-2.65, -2.05), (-2.55, -2.55)))]
W.fence(5.9, -3.6, 6.2, -.8, 'log'); W.crate(-5.55, -1.55, .40, col='#d8ac74'); basket(W, -5.05, -1.35, .16, .2, fill='#8a6a50'); W.sack(3.05, -1.75, .30); W.mark('nhom', -2.62, .0, -.62)
acacia(W, 6.5, -4.6, 1.1); acacia(W, -6.6, -3.9, 1.0); acacia(W, 2.9, -9.0, 1.1); W.water(-5.2, -.8, -9.6, -7.9, y=-.02, shore=1.0)
for x, z, s, c in ((-3.2, -1.25, .3, '#ffd85a'), (2.55, -1.2, .28, '#f29eb6'), (4.1, -.95, .3, '#fff6ec'), (-4.6, -.75, .32, '#f0846c'), (2.7, -4.3, .4, '#ffd85a'), (-2.6, -4.5, .4, '#fff6ec')): hoarao(x, z, s, c)
coto(W, 5.3, -4.3, .7, '#6cac4c', '#e8ec90', 12); coto(W, -5.9, -2.3, .6, '#6cac4c', '#e8ec90', 12)
# ── chung: núi tuyết phẳng đỉnh mờ xa, keo dù rải trên đồng cỏ
W.zone('all', 0)
W.mesh([(x, y, -86) for x, y in ((-34, -2), (34, -2), (15, 8.6), (6.5, 13.0), (3, 13.7), (-3, 13.3), (-7, 13.2), (-15, 8.2))]+[(x, y, -85.8) for x, y in ((-10.6, 11.0), (-7, 13.25), (-3, 13.35), (3, 13.75), (6.5, 13.05), (10.4, 11.0), (7.4, 11.5), (5, 10.7), (2.6, 11.7), (0, 10.6), (-3.4, 11.6), (-6, 10.6), (-8, 11.5))], [(0, 1, 2, 3, 4, 5, 6, 7), tuple(range(8, 21))], lambda P, n: np.where((P[:, 2] > -85.9)[:, None], mix('#f4f8ff', '#ffffff', ss(P[:, 1], 11, 13)), mix('#a4c0e0', '#8ea8d4', ss(P[:, 1], 0, 12))), 'distant', flip_to=(0, 0, 1), bake=False)
for x, z, s in ((-20.5, -7.5, 1.1), (-7.4, -8.4, 1.05), (7.0, -8.0, 1.1), (20.4, -7.8, 1.1), (-15.5, -11.5, 1.15)): acacia(W, x, z, s)
for x in (-6.5, 6.3, -19.2, 19.4): coto(W, x, -1.6, .65, '#6cac4c', '#e8ec90', 12); hoarao(x+.5, -.6, .34, '#ffd85a')
r_ = W.rs
for x in (-18.2, -15.6, -9.2, -4.9, -2.7, 2.2, 5.0, 8.6, 15.2, 17.6): hoarao(x, 1.42, .24, r_.choice(('#ffd85a', '#fff6ec', '#f0846c')))
forest_dry(W, .55, s=.8); W.mountains('soft', amp=.7)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
