import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch10', zones=dict(a=-12.5, b=0, c=12.5), theme='alpine', seed=10, path='dirt'); W_init(W)
CR, BL, TE, CO, YE = '#fffaf0', '#3c80a6', '#458a88', '#e8705c', '#f2b43c'
W.zone('all', 0); W.water(6.6, 60, -34, -5.6, y=-.16, shore=1.5)      # hồ trên núi sau khu c
def cowL(x, z, yaw=0, s=1.1, c1='#6a5464', graze=False):   # bò ở xa: ít nét, nhẹ máy
    y = W.h(W.x0+x, z); H = (.62, .36) if graze else (.62, .86); K = dict(at=(x, y, z), yaw=yaw, scale=s)
    W.add([ell((0, .6, 0), .46, .27, .24), cap((.30, .7, 0), (H[0], H[1], 0), .15, .115)], lambda P, n: mix('#e8dcd8', '#fffdf8', ss(n[:, 1]+n[:, 2]*.3, -.8, .5)), res=.36, **K)
    W.add([ell((-.12, .68, .150), .15, .13, .09), ell((.2, .72, .13), .1, .085, .08), ell((-.3, .72, -.1), .14, .12, .12), ell((H[0], H[1]+.08, 0), .06, .06, .15)], c1, res=.22, **K)
    W.add([ell((H[0]+.1, H[1]-.05, 0), .075, .065, .09)], '#f8b8b4', res=.25, **K); W.add([box((a, .20, b), .045, .20, .045, .01) for a in (-.3, .3) for b in (-.12, .12)], '#fff4e8', res=.2, **K)
def torus(c, R, r, col, axis='y', n=26, prof='trim', m=5):
    V_ = []; F_ = [(i*m+j, i*m+(j+1) % m, ((i+1) % n)*m+(j+1) % m, ((i+1) % n)*m+j) for i in range(n) for j in range(m)]
    for i in range(n):
        for j in range(m): a, b = 2*math.pi*i/n, 2*math.pi*j/m; q, h = R+r*math.cos(b), r*math.sin(b); V_.append((c[0]+q*math.cos(a), c[1]+q*math.sin(a), c[2]+h) if axis == 'z' else (c[0]+q*math.cos(a), c[1]+h, c[2]+q*math.sin(a)))
    ob = W.mesh(V_, F_, col, prof, smooth_=True, bake=False); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
def can(x, z, s=1.0, y=None): y = W._floor(x, z) if y is None else y; W.add(lathe([(.13*s, 0), (.14*s, .03*s), (.14*s, .3*s), (.075*s, .38*s), (.075*s, .43*s), (.1*s, .44*s), (.1*s, .47*s), (0, .48*s)], (x, y, z)), STEEL, 'trim', res=.45); W.add([cyl((x, y+.225*s, z), (x, y+.255*s, z), .146*s, n=14)], BL, res=.8); W.block(x, z, .14*s)
def bottle(x, y, z, s=1.0, lid=CO): W.add(lathe([(.045*s, 0), (.048*s, .12*s), (.02*s, .17*s), (.02*s, .2*s), (0, .2*s)], (x, y, z)), '#fffdf8', 'trim', res=.32); W.cyl((x, y+.195*s, z), .025*s, .02*s, lid, res=.3)
def pail(x, z, s=1.0, c='#5a9cc0', y=None): y = W._floor(x, z) if y is None else y; W.add(lathe([(.11*s, 0), (.15*s, .22*s), (.135*s, .22*s), (.12*s, .17*s), (0, .17*s)], (x, y, z), n=16), lambda P, n: np.where((n[:, 1:2] > .8), hexrgb('#fffdf6'), hexrgb(c)), res=.6); W.add([ring((x, y+.22*s, z), .145*s, .008, axis='z', n=9, a0=0, a1=180)], '#5c6c84', res=.25)
def bell(x, y, z, s=1.0, c='#f0b84a', st=CO): W.box((x, y-.05*s, z), (.05*s, .14*s, .02), st, 'trim'); W.add(lathe([(.075*s, 0), (.07*s, .02*s), (.052*s, .10*s), (.02*s, .125*s), (0, .125*s)], (x, y-.235*s, z), n=12), lambda P, n: mix('#c8863c', '#ffe49a', ss(n[:, 1]*.5+n[:, 2]*.6-n[:, 0]*.3, -.2, .95)), res=.6); W.add(ball((x, y-.235*s, z), .02*s), '#8a5c44', res=.3)
def chalet(x, z, w=2.6, d=2.2, wh=1.7, rh=3.0, c='#fff2d8', r='#e08068', sh=BL):   # nhà gỗ trên núi: đế trắng, đầu hồi gỗ, ban công hoa
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, wall=('plaster', c), roof=('shingle', r), oh=.45, ridge='#b85c4c', corner='#c88c58'); W.door(x-w*.22, z, .6, 1.15, sh); W.window(x+w*.24, .85, z, .55, .6, shutters=sh); W.box((x, wh+.02, z+.10), (w*.96, .06, .24), '#c88c58', 'wood'); W.box((x, wh+.24, z+.21), (w*.96, .05, .04), '#c88c58', 'wood'); [W.box((x-w*.44+w*.88*k/7, wh+.13, z+.21), (.05, .2, .03), '#dca870', 'trim') for k in range(8)]; W.window(x, wh+.55, z, .5, .45, shutters=sh); bloom(W, [(x-w*.42+w*.84*k/9, wh+.29+.03*(k % 2), z+.25) for k in range(10)], .06, CO)
# ── a · nhà sữa của cô Mây, bên trái là đồng cỏ có bò
W.zone('a')
W.room(1.05, -.5, w=4.3, d=2.5, h=2.15, wall=('plaster', '#fff0bc'), floor=('floortile', '#f2ecdc'), roof=('shingle', '#e08068'), side=.55, posts='#d8a468', beam='#d8a468', back_window=[(-.15, 1.42, 1.15, .78)], ridge='#b85c4c'); ZB = -3.0+.04
W.box((1.05, .40, ZB), (4.26, .72, .03), '#8cc4d4', 'trim'); W.box((1.05, .78, ZB+.01), (4.28, .06, .05), CR, 'trim'); [W.box((-.95+.33*k, .40, ZB+.018), (.03, .7, .012), '#6aaec4', 'trim') for k in range(13)]
W.sign('Trại bò cô Mây', (1.05, 2.46, .04), 1.9, .34, bg=BL, edge='#2c6488')
YC = counter(W, .85, -2.68, w=1.75, h=.72, col='#4f98b4', doors=4, d=.46); W.curtain(.9, 1.42, ZB, 1.15, .78, CO, '#fff4e4')
for k, (x, r) in enumerate(((.25, .17), (.68, .15))): W.add(lathe([(r*.6, 0), (r, .07), (r*.95, .075), (r*.6, .02), (0, .02)], (x, YC, -2.7), n=18), STEEL, res=.7); W.add([cyl((x, YC+.04, -2.7), (x, YC+.052, -2.7), r*.86, n=16)], '#fff2cc', res=.7)
jug(W, 1.18, YC, -2.74, 1.1, '#f0846c'); vz(W, 1.5, YC, -2.76, '#7ab8c8', '#ffd85a', 1.0)
W.shelf(-.66, -2.84, .8, 1.62, .28, 4, fill='none', col='#f0d4a0')
for k in range(4):
    y0 = .1+.393*k
    if k % 2: [bottle(-.93+.18*q, y0, -2.8, 1.35, (CO, BL)[k//2]) for q in range(4)]
    else: [W.add([cyl((-.90+.25*q, y0, -2.8), (-.90+.25*q, y0+.17, -2.8), .092)], ('#ffdc84', '#fff0c0', '#ffc860')[q], res=.45) for q in range(3)]
fridge(W, 2.72, -2.62, '#a8dcd8', h=1.5, w=.66, d=.52); potrail(W, 1.72, 2.36, 1.86, ZB, 'lc'); W.picture(1.98, 1.12, ZB, .44, .34, 'hill', BL); W.clock(-.12, 1.88, ZB, .13, BL) if False else None; clockL(W, -.62, 1.88, ZB, .14, BL)
for k in range(6): bell(-.55+.64*k, 1.99-.02*(k % 2), -.36, .95+.25*(k % 3 == 1), st=(CO, BL, YE)[k % 3])
lampL(W, .4, 1.72, -1.5, BL, .36); lampL(W, 1.75, 1.72, -1.5, BL, .36)
W.table(.95, -1.28, 2.1, .7, .52, col='#f0cfa0', leg='#4f98b4', id='ban'); rug2(W, 1.0, -.72, 2.9, .42, '#f2a08c', '#fff2dc', '#4a94a8'); stool(W, 2.45, -1.7, CO, .34)
W.box((1.05, 2.32, .02), (4.3, .02, .01), CR, 'trim') if False else None; W.flowerbox(-.35, .62, .0, .6) if False else None
pt(W, 3.5, -.2, .2, .32, '#3f86a4', fl='#ffd85a')
W.mark('gia', -2.35, .0, -.72); W.clear(-3.0, -1.75, -1.15, -.3)
# bên trái: bò, bình sữa, ghế vắt sữa, hàng rào
cow(W, -4.55, -1.5, -32, 1.12); stool(W, -3.62, -1.95, YE, .26); pail(-3.75, -1.15, 1.1); can(-1.62, -1.55, 1.1) if False else None; can(-5.75, -.95, 1.15); can(-6.1, -1.25, 1.0)
W.fence(-7.0, -2.75, -1.35, -2.75, 'rail'); cowL(-2.75, -4.4, 200, 1.1, '#b87c5c', True); cowL(-5.6, -5.4, -15, 1.15); cowL(-.9, -6.6, 185, 1.1, '#b87c5c')
chalet(-6.2, -7.8, c='#fff6e4'); W.tree(-7.3, -3.6, 1.05, 'pine'); W.tree(-3.9, -6.6, 1.1, 'pine'); W.tree(-8.0, -2.2, .9, 'pine')
# bên phải: máng nước lạnh ngâm bình sữa, củi, xe đẩy
W.box((4.75, .22, -1.15), (1.3, .44, .6), '#c8b8a8', 'stone', 'stonewall'); W.box((4.75, .40, -1.15), (1.12, .06, .44), '#8ed0ec', 'trim'); W.box((4.75, .445, -.86), (1.34, .05, .08), CR, 'stone'); W.box((4.75, .445, -1.44), (1.34, .05, .08), CR, 'stone'); W.block(4.75, -1.15, .7, .34); can(4.48, -1.18, .95, .24); can(4.86, -1.1, .95, .24)
W.box((5.32, .55, -1.55), (.16, 1.1, .16), '#c88c58', 'wood'); W.add([cap((5.32, .86, -1.5), (5.2, .84, -1.22), .03)], '#e0b080', res=.4); W.add([cap((5.19, .83, -1.2), (5.17, .44, -1.18), .018)], '#d8f4fc', res=.35)
logs(W, 4.6, -2.35, .9, 2, .13, .42); W.tree(6.7, -2.5, 1.05, 'pine'); W.tree(4.5, -4.2, 1.1, 'pine'); shr(W, 5.95, -.95, .34, fl='#fffaf0'); chalet(6.3, -5.4, 2.8, 2.4, 1.8, 3.2, '#fff2d8', '#7a9cc0', CO)
# ── b · kho rơm nhảy múa: vách ván trắng ngà, gác rơm, sàn gỗ, đèn dây
W.zone('b')
W.room(0, -.3, w=6.5, d=2.8, h=2.3, wall=('clapboard', '#fddccc'), floor=('deck', '#fff0d8'), roof=('shingle', '#6a9cc0'), side=.6, posts='#e07a64', beam='#e07a64', back_window=[(.55, 1.3, 1.3, .95)], ridge='#4a7ca0'); ZN = -3.1+.04
W.sign('Kho rơm nhảy múa', (-.2, 2.62, .28), 2.2, .34, bg='#e07a64', edge='#b0584a')
def hay(x, z, y=.05, s=.6, yaw=0): bale(W, x, z, y=y, s=s, col='#ffe08c', strap='#c8863c', yaw=yaw)
W.box((-2.25, 1.38, -2.68), (1.9, .07, .82), '#d8a468', 'wood'); [W.cyl((x, .05, -2.32), .05, 1.33, '#d8a468', prof='wood', res=.35) for x in (-3.1, -1.38)]; W.box((-2.25, 1.47, -2.29), (1.9, .05, .03), BL, 'trim'); [hay(x, -2.68, 1.42, .52) for x in (-2.8, -2.12, -1.6)]; hay(-2.45, -2.75, 1.78, .5)
[W.box((x, .70, -2.12), (.05, 1.42, .05), '#a8704a', 'wood', rot=(-9, 0, 0)) for x in (-1.98, -1.62)]; [W.box((-1.8, .24+.24*k, -2.02-.038*k), (.34, .04, .05), '#a8704a', 'trim') for k in range(5)]
for x, z, y in ((2.25, -2.62, .05), (2.92, -2.55, .05), (2.6, -2.66, .48), (2.85, -1.75, .05)): hay(x, z, y, .58)
W.curtain(.55, 1.3, ZN, 1.3, .95, '#5aa4c4', '#fff4e4'); W.picture(-.62, 1.62, ZN, .46, .36, 'flower', BL); clockL(W, 1.62, 1.78, ZN, .15, CO); W.picture(2.2, 1.66, ZN, .5, .38, 'star', CO)
for x, c in ((2.72, 1), (3.0, -1)): W.add([cap((x, 1.15, ZN+.06), (x, 2.0, ZN+.06), .016)], '#c8925c', res=.3); W.add([cap((x+q*.055, 2.0, ZN+.06), (x+q*.06, 2.16, ZN+.06), .010) for q in (-1, 0, 1)]+[cap((x-.06, 2.0, ZN+.06), (x+.06, 2.0, ZN+.06), .012)], '#5a86ba', res=.3)
W.table(-.55, -1.42, 1.75, .66, .52, col='#f0cfa0', leg='#4a94b0', id='banlac')
# sàn nhảy: ô gỗ hai màu
for i in range(12):
    for j in range(2): W.box((-2.95+.535*i, .058, -.86+.36*j), (.52, .012, .345), ('#f8c47c', '#8cc8d8')[(i+j) % 2], 'trim')
# máy hát loa hoa đặt trên thùng, thùng đánh bơ cũ
W.crate(1.72, -1.62, .46, col='#e0b078'); W.box((1.72, .57, -1.62), (.36, .14, .32), BL, 'trim'); W.add([cyl((1.72, .64, -1.60), (1.72, .655, -1.60), .13, n=16)], '#4a3a50', res=.7); W.add([cyl((1.72, .655, -1.60), (1.72, .66, -1.60), .05)], CO, res=.5); W.add([cap((1.84, .66, -1.74), (1.80, .95, -1.76), .025)], '#e0a848', res=.4); W.add(lathe([(.02, 0), (.05, .12), (.12, .24), (.22, .30), (.21, .315), (.10, .26), (0, .14)], (1.80, .93, -1.74), (62, -18, 0), n=16), lambda P, n: mix('#d88c3c', '#ffe49a', ss(n[:, 2]*.6+n[:, 1]*.4, -.3, .9)), res=.8)
W.add(lathe([(.21, 0), (.165, .62), (.18, .66), (.18, .70), (0, .72)], (2.42, .05, -1.02), n=20), lambda P, n: mix('#b87c48', '#f0c890', ss(np.abs(np.sin(np.arctan2(P[:, 2]+1.02, P[:, 0]-2.42)*7)), .1, .4)), 'wood', res=.9); [torus((2.42, .05+y, -1.02), r, .018, '#e8b04c', n=20) for y, r in ((.12, .205), (.40, .188), (.60, .172))]; W.add([cap((2.42, .74, -1.02), (2.42, 1.22, -1.02), .02)], '#c8925c', res=.35); W.ball((2.42, 1.24, -1.02), .035, CO, res=.4); W.block(2.42, -1.02, .22)
bulbline(W, (-3.2, 2.2, -.12), (-.05, 2.2, -.12), 7, .24); bulbline(W, (.05, 2.2, -.12), (3.2, 2.2, -.12), 7, .24)
for x in (-2.55, -.95, 1.25, 2.6): W.lantern(x, 1.86, -1.25, .1, (CO, YE, '#7cc0dc', '#f29eb6')[int(x*2) % 4]); W.add([cap((x, 1.98, -1.25), (x, 2.3, -1.25), .008)], '#8e6656', res=.25)
straw(W, -2.9, -1.6, .34); straw(W, 2.75, -.72, .24); straw(W, -.1, -2.75, .3)
hen(W, -4.0, -.8, 25, '#fff6ea', 1.15); hen(W, 4.55, -.75, 200, '#fff6ea', 1.15)
def tron(x, z, r=.62):   # cuộn rơm tròn, mặt cuộn quay ra trước
    y = W._floor(x, z); W.add([cyl((x, y+r, z-.4), (x, y+r, z+.38), r, n=24)], lambda P, n: mix('#cc9038', '#ffe08c', ss(n[:, 1]+nz3(P, 18)*.4, -.7, .8)), 'foliage', res=1.0); W.block(x, z, r, .42)
    V_ = [(x+r*q*math.cos(a), y+r+r*q*math.sin(a), z+.385) for q in (.02, .16, .20, .36, .40, .56, .60, .76, .80, 1.0) for a in np.linspace(0, 2*math.pi, 19)[:-1]]; W.mesh(V_, [(k*18+i, k*18+(i+1) % 18, (k+1)*18+(i+1) % 18, (k+1)*18+i) for k in range(9) for i in range(18)], lambda P, n: mix('#c88a38', '#ffdf90', (np.sin((np.hypot(P[:, 0]-W.x0-x, P[:, 1]-y-r)/r-.18)*31.4) > -.2)*1.0), 'foliage', flip_to=(0, 0, 1), bake=False)
tron(-5.3, -2.1); tron(5.0, -2.0, .66); tron(6.4, -2.3, .58)
W.box((4.1, .30, -1.35), (.5, .26, .7), CO, 'trim') if False else None
W.add([cyl((-6.6, 0, -4.6), (-6.6, 3.1, -4.6), .78)], '#f2ece0', 'stone', 'planks', res=.7); W.add([ell((-6.6, 3.1, -4.6), .84, .62, .84)], '#6a9cc0', 'roof', res=.6); W.clear(-7.5, -5.7, -5.5, -3.7)
W.fence(-7.6, -3.1, -3.5, -3.1, 'rail'); W.fence(3.6, -3.1, 7.6, -3.1, 'rail'); cowL(5.0, -4.6, 195, 1.15, '#b87c5c'); W.tree(4.2, -6.2, 1.15, 'pine'); W.tree(7.2, -4.4, 1.1, 'pine'); W.tree(-7.9, -2.3, 1.0, 'pine'); pt(W, -3.62, -.35, .2, .32, '#3f86a4', fl=YE); pt(W, 3.62, -.35, .2, .32, '#3f86a4', fl='#f29eb6'); chalet(6.4, -8.2, 2.8, 2.4, 1.8, 3.2)
# ── c · thùng đánh bơ khổng lồ bên hồ trên núi
W.zone('c')
W.paving(-3.6, 3.6, -2.75, -.12, 'paving', '#f0e8dc'); YP = plinth(W, -.95, -1.38, 1.22, c0='#fff4e0', c1=BL); W.mark('thung', -.95, YP, -1.38)
YH = plinth(W, 1.72, -1.38, .78, c0='#fff4e0', c1=CO); HX, HY = 1.72, YH+.80      # hộp sữa khổng lồ có cửa tròn
W.box((HX, YH+.72, -1.42), (1.08, 1.44, .72), CR, 'trim'); W.box((HX, YH+.12, -1.42), (1.10, .24, .74), '#5a9cd0', 'trim'); W.box((HX, YH+1.40, -1.42), (1.10, .10, .74), '#5a9cd0', 'trim'); W.mesh([(HX-.54, YH+1.45, -1.06), (HX+.54, YH+1.45, -1.06), (HX+.54, YH+1.80, -1.42), (HX-.54, YH+1.80, -1.42)], [(0, 1, 2, 3)], '#7cb8e0', 'trim', flip_to=(0, .7, .7)); [W.mesh([(HX+s*.54, YH+1.45, -1.06), (HX+s*.54, YH+1.45, -1.78), (HX+s*.54, YH+1.80, -1.42)], [(0, 1, 2)], '#e8f2f8', 'trim', flip_to=(s, 0, 0)) for s in (-1, 1)]; W.box((HX, YH+1.88, -1.42), (1.08, .20, .06), CR, 'trim')
W.add([cyl((HX, HY, -1.055), (HX, HY, -1.045), .45, n=30)], lambda P, n: mix('#7cc8e8', '#c8eefa', ss(P[:, 1]-HY, -.45, .45)), 'trim', res=1.0); torus((HX, HY, -1.04), .465, .05, '#f0c45c', 'z', 30); W.mark('hop', HX, HY, -1.0)
W.sign('Kem tươi', (-.95, .28, -.06), .92, .24, bg='#e0a03c', edge='#a86a2c'); W.sign('Sữa hộp thường', (1.72, .28, -.42), 1.12, .22, bg='#5a9cb4', edge='#3c7c98')
for x, c in ((-3.55, (CO, '#ffd85a')), (3.55, ('#5a9cc0', '#a8dc8c'))): flagpole(W, x, -2.55, 2.5, c)
W.bunting((-3.55, 2.35, -2.55), (3.55, 2.35, -2.55), 14, .42); W.fence(-3.4, -2.85, 3.4, -2.85, 'rope')
def hay2(x, z, y=0, s=.62, yaw=0): bale(W, x, z, y=y, s=s, col='#ffe08c', strap='#c8863c', yaw=yaw)
for x, z, y in ((-4.7, -1.75, 0), (-5.45, -1.8, 0), (-5.08, -1.82, .46), (4.75, -1.75, 0), (5.5, -1.8, 0)): hay2(x, z, y)
pail(-4.0, -1.0, 1.15, CO); can(4.0, -1.05, 1.15); can(4.32, -.85, .95); W.lamp(-6.5, -1.2, 1.9, BL); W.bench(-6.0, -.95, 1.1, '#4a90b0') if False else None; W.bench(5.6, -.95, 1.15, '#4a90b0')
W.pier(-1.2, -.2, -8.6, -5.6, y=.02) if False else None; W.pier(3.6, 4.5, -9.2, -4.9, y=.06); basketboat(W, 1.4, -8.6, -.16, .5); fishboat(W, 6.0, -13.0, -.18, 2.4, BL, YE, -14)
chalet(-6.5, -3.6, 2.5, 2.1, 1.6, 2.9, '#fff2d8', CO); W.tree(-4.4, -4.1, 1.05, 'pine'); W.tree(6.9, -2.6, 1.05, 'pine'); W.tree(7.9, -3.6, 1.2, 'pine'); W.tree(-8.2, -2.7, 1.0, 'pine'); cow(W, 6.6, -1.7, 215, 1.05, c1='#b87c5c') if False else None; cowL(-6.3, -2.0, -28, 1.05); W.rock(-3.2, -4.9, .5)
pt(W, -3.05, -1.75, .2, .32, '#3f86a4', fl=CO); pt(W, 3.25, -1.95, .2, .32, '#3f86a4', fl='#ffd85a')
W.zone('all', 0); W.orchard(kinds=('round', 'pine'), n=4); forest_dry(W, .6, ('pine', 'round')); W.mountains('alps')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
