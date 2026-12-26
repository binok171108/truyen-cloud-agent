import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch09', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=9, path='stones', theme_over=dict(ground=['#e8dccc', '#f8efe0', '#d4c8c0'], far=['#8cc4a4', '#b4dcb4'], edge='#cfc4c4', density=.10, flowers=dict(pink=.8), hill=.25)); W_init(W)
CR, BL, TE, RE, YE = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a'
W.zone('all', 0); W.water(-70, 70, -46, -3.75, y=-.12, shore=.8)
def bz(moss=.55, c0='#3a4668', c1='#8494b8'):   # đá núi lửa đen ánh xanh, rêu non phủ mặt trên
    return lambda P, n: mix(mix(c0, c1, ss(n[:, 1]*.6+n[:, 2]*.4+nz3(P, 3.2)*.5, -.6, .9)), mix('#6fb04c', '#b4e468', ss(nz3(P, 5, 3), -.4, .5)), ss(n[:, 1]*.8+nz3(P, 2.6, 7)*.55, .62, .92)*moss*1.5*(moss > 0))
def dabz(x, z, s=.6, n=5, moss=.55, y=None, block=True, vox=None, tris=400):   # tảng đá núi lửa lởm chởm
    r = W.rs; y = W._floor(x, z) if y is None else y; q = []
    for k in range(n): a, h = r.uniform(-.75, .75)*s, r.uniform(.30, .62)*s*(1.25 if k == 0 else 1); q.append(box((a if k else 0, h*.75, r.uniform(-.22, .22)*s), r.uniform(.24, .40)*s, h, r.uniform(.24, .38)*s, .09*s, (r.uniform(-14, 14), r.uniform(0, 90), r.uniform(-16, 16))))
    W.clay([(q, bz(moss))], (x, y-.05, z), 0, voxel=vox or .062*s, tris=tris, clay_amp=.035*s, prof='stone'); W.clear(x-s, x+s, z-.45*s, z+.45*s); block and W.block(x, z, .92*s, .42*s)
def cot(x, z, h, r=.21, moss=.6, y=None):   # cột đá sáu cạnh
    y = min(0, W._floor(x, z))-.06 if y is None else y; a0 = .52; V_ = [(x+math.cos(a0+PI2*k/6)*r*q, yy, z+math.sin(a0+PI2*k/6)*r*q) for q, yy in ((1.0, y), (1.0, y+h-.03), (.88, y+h)) for k in range(6)]+[(x, y+h, z)]; t = W.rs.uniform(-.06, .06)
    F_ = [(j*6+k, j*6+(k+1) % 6, (j+1)*6+(k+1) % 6, (j+1)*6+k) for j in range(2) for k in range(6)]+[(12+k, 12+(k+1) % 6, 18) for k in range(6)]
    V2, F2 = [], []
    for f in F_: b = len(V2); V2 += [V_[i] for i in f]; F2.append(tuple(range(b, b+len(f))))
    ob = W.mesh(V2, F2, lambda P, n: mix(mix(mix('#4a587c', '#7486ac', .5+t*6), '#33405f', ss(-P[:, 1], -.5, .1)*.6), mix('#a4b4cc', '#a8dc64', ss(nz3(P, 2.2, 5), -.1, .3)*moss), ss(np.abs(n[:, 1]), .5, .8)), 'stone'); bm = bmesh.new(); bm.from_mesh(ob.data); c = Vector(B((W.x0+x, y+h/2, z)))
    for f in bm.faces:
        if f.normal.dot(f.calc_center_median()-c) < 0: f.normal_flip()
    bm.to_mesh(ob.data); bm.free()
def dua(x, z, s=.6): blades(W, x, z, 20, s, s*.34, '#3f8a5c', '#a8d868', .030*(.6+s*.6), .55)   # dứa dại
def muong(x, z, s=.4):   # muống biển: dây bò, hoa hồng tím
    r = W.rs; y = W._floor(x, z)
    for k in range(9): a, q = r.uniform(0, PI2), s*math.sqrt(r.random()); W.add([ell((x+math.cos(a)*q*1.5, y+.035+.03*r.random(), z+math.sin(a)*q*.6), .085, .018, .07, (r.uniform(-20, 20), r.uniform(0, 180), 0))], ('#5cb45c', '#8cd468', '#3f9a5c')[k % 3], res=.3)
    for k in range(3): a, q = r.uniform(0, PI2), s*.8*math.sqrt(r.random()); W.ball((x+math.cos(a)*q*1.4, y+.10, z+math.sin(a)*q*.5), .050, '#f08ad0', sy=.7, res=.32); W.ball((x+math.cos(a)*q*1.4, y+.13, z+math.sin(a)*q*.5+.01), .022, '#fff0f8', res=.25)
def vung(cx, cz, rx, rz, y0, top, n, r, gap=None, vox=.05, tris=1500):   # vũng nước trên đá: vành đá quanh, lòng cát trắng
    q = []
    for k in range(n):
        t = PI2*k/n; 
        if gap and abs((t-gap+math.pi) % PI2-math.pi) < .25: continue
        f = .82 if math.sin(t) < -.2 else 1.18; rr = r*W.rs.uniform(.85, 1.2); q.append(ell((cx+(rx+r*.72)*math.cos(t), top*.44*f, cz-(rz+r*.72)*math.sin(t)), rr*1.15, top*.56*f, rr, (0, W.rs.uniform(0, 90), 0)))
    W.clay([(q, bz(.62))], (0, 0, 0), 0, voxel=vox, tris=tris, clay_amp=.022, prof='stone')
    m, V_, F_ = 36, [(cx, y0, cz)], []
    for j, (a, h) in enumerate(((.35, y0-.002), (.62, y0+.003), (.84, y0+.018), (1.0, y0+.07), (1.10, top*.8))): V_ += [(cx+rx*a*math.cos(PI2*k/m), h, cz-rz*a*math.sin(PI2*k/m)) for k in range(m)]
    F_ += [(0, 1+k, 1+(k+1) % m) for k in range(m)]+[(1+j*m+k, 1+j*m+(k+1) % m, 1+(j+1)*m+(k+1) % m, 1+(j+1)*m+k) for j in range(4) for k in range(m)]
    W.clear(cx-rx-r*1.9, cx+rx+r*1.9, cz-rz-r*1.9, cz+rz+r*1.9); X0 = W.x0; W.mesh(V_, F_, lambda P, nn: (lambda e: mix(mix(mix('#fff6e6', '#f2e2cc', ss(nz3(P, 7, 3), -.2, .5)), '#a8c4d8', ss(e, .62, .92)*.8), '#5a6c94', ss(e, .88, 1.02)))(np.hypot((P[:, 0]-X0-cx)/rx, (P[:, 2]-cz)/rz)), 'stone', flip_to=(0, 1, 0), smooth_=True, bake=False)
# ── a · chân hải đăng
W.zone('a')
xetin(W, -4.15, -1.35)
LX, LZ = -1.35, -6.1   # hải đăng trắng sọc đỏ trên mỏm đá đen
W.clay([([box((0, .10, 0), 1.35, .62, .85, .2, (4, 10, -3)), box((-1.15, -.05, .2), .8, .5, .6, .16, (0, 30, 8)), box((1.2, .0, .25), .85, .42, .6, .16, (0, -24, -6)), ell((.3, .0, .8), 1.0, .4, .5)], bz(.5))], (LX, -.15, LZ), 0, voxel=.075, tris=1100, clay_amp=.05, prof='stone')
def than(P, n): h = P[:, 1]; return np.where((((h > 1.35) & (h < 1.95)) | ((h > 2.55) & (h < 3.05)))[:, None], hexrgb('#ee6450'), hexrgb('#fffdf6'))
W.add(lathe([(0, .45), (.66, .45), (.66, .62), (.58, .66), (.55, 1.349), (.55, 1.351), (.50, 1.949), (.50, 1.951), (.455, 2.549), (.455, 2.551), (.42, 3.049), (.42, 3.051), (.40, 3.22), (.56, 3.30), (.56, 3.38), (0, 3.38)], (LX, 0, LZ), n=26), than, 'architecture', res=1.0, smooth_=True)
W.add([cyl((LX, 3.38, LZ), (LX, 3.80, LZ), .26, n=14)], '#ffe48a', 'glow', res=.7, bake=False); W.add([cyl((LX+math.cos(a)*.27, 3.38, LZ+math.sin(a)*.27), (LX+math.cos(a)*.27, 3.82, LZ+math.sin(a)*.27), .018) for a in np.linspace(0, PI2, 9)[:-1]], BL, 'trim', res=.35); W.add(lathe([(0, 3.80), (.36, 3.80), (.30, 3.92), (.14, 4.06), (.04, 4.12), (0, 4.24)], (LX, 0, LZ), n=18), BL, 'roof', res=.7)
W.add(ring((LX, 3.60, LZ), .53, .014, 'y', 18), BL, 'trim', res=.22); W.add([cyl((LX+math.cos(a)*.53, 3.36, LZ+math.sin(a)*.53), (LX+math.cos(a)*.53, 3.60, LZ+math.sin(a)*.53), .012) for a in np.linspace(0, PI2, 13)[:-1]], BL, 'trim', res=.3)
W.box((LX, .98, LZ+.56), (.34, .66, .06), BL, 'trim'); W.ball((LX, 1.31, LZ+.55), .17, BL, res=.4); [W.box((LX+q, h, LZ+d), (.15, .24, .05), '#3f7a9c', 'trim') for q, h, d in ((0, 2.22, .475), (0, 2.80, .44))]
for k in range(4): W.box((LX+.0, .50-.13*k, LZ+.85+.22*k), (.62, .16, .26), '#c8ccd8', 'stone')
XR = 1.55; W.room(XR, -1.55, w=3.3, d=1.9, h=2.05, wall=('stonewall', '#dde4f0'), floor=('deck', '#ffffff'), roof=('curvedtile', '#f08a60'), rtype='gable', back_window=[(-.62, 1.34, .85, .72)], side=.5, posts=TE, beam=TE, rh=3.05, oh=.36, ridge='#d8683f'); ZB = -3.45+.04
W.sign('Trạm Hải Đăng', (XR, 2.10, -1.30), 1.6, .36, bg=BL, edge='#28587a'); W.wallshelf(XR+.62, 1.55, ZB, .9, 'jars'); W.picture(XR+.62, 1.08, ZB, .52, .40, 'hill'); lifering(W, XR+1.30, 1.35, ZB+.06, .17, RE)
W.table(XR-.35, -2.7, 1.35, .5, .54, id='ban', col='#e0b078', leg=BL); openbook(W, XR-.6, .55, -2.65, .9); W.lantern(XR-.05, .55, -2.75, .10, YE); W.crate(XR+1.15, -2.6, .42, col='#5a9cc0'); W.barrel(XR-1.35, -2.8)
for k, x in enumerate((XR-1.30, XR-.98, XR+1.0, XR+1.30)):   # chùm tỏi treo hiên
    W.add([rod((x, 2.0, -1.34), (x, 1.44, -1.34), .010, m=4)], '#c8b088', res=.3); [W.ball((x+(-.045 if j % 2 else .045), 1.86-.075*j, -1.31), .047, ('#fff8ee', '#f0dcec')[j % 2], sy=.9, res=.24) for j in range(5)]
W.mark('gia', 3.80, .012, -.62); W.clear(3.0, 4.5, -1.2, -.1)
vung(-1.75, -1.18, .56, .30, .13, .33, 13, .18, vox=.034, tris=900); W.block(-1.75, -1.18, .85, .56); W.mark('vunga', -1.75, .26, -1.18); W.mark('saoa', -1.78, .135, -1.16)
dabz(-2.75, -2.05, .62); dabz(-.85, -2.25, .50, 4); dabz(5.1, -1.35, .62); dabz(-5.9, -2.1, .95); dabz(6.0, -2.9, 1.1); dabz(3.72, -2.55, .55, 4); dabz(-5.6, -.75, .34, 4)
basketboat(W, -2.95, -3.0, 0, .62, 66, 12, .42) if 0 else None
fishboat(W, 5.0, -9.5, -.12, 3.0, '#3f86b8', '#ffc84a', 165); buoy(W, 2.9, -5.6, -.2, .9)
dua(4.6, -2.0, .85); dua(-6.6, -1.3, .8); muong(4.75, -.55, .4); muong(-2.95, -.62, .36); W.lamp(-.55, -1.02, 1.6, BL); vooc(W, -.95, -.72, .09, '#ffd0a8'); ria(W, vooc, -5, 5, 1.27, 6, s=.09)
# ── b · vũng triều lớn
W.zone('b')
CX, CZ, RX, RZ, GA = .10, -1.55, 1.72, .80, .92
vung(CX, CZ, RX, RZ, .06, .36, 26, .27, gap=GA, vox=.050, tris=2300)
W.block(CX, CZ, 2.25, 1.12); W.mark('vung', CX, .25, CZ)
gx, gz = CX+(RX+.15)*math.cos(GA), CZ-(RZ+.15)*math.sin(GA); W.mark('khe', gx, .24, gz)
W.mesh([(gx-.30, .10, gz+.35), (gx+.26, .10, gz+.42), (gx+.42, .06, gz-.55), (gx+.62, -.34, gz-1.7), (gx-.20, -.34, gz-1.7), (gx-.22, .06, gz-.55)], [(0, 1, 2, 5), (5, 2, 3, 4)], '#e8dccc', 'stone', flip_to=(0, 1, 0), bake=False)   # lòng khe dẫn ra biển
dabz(gx-.56, gz-.42, .42, 4, .7); dabz(gx+.78, gz-.42, .46, 4, .7)
for x, z, c in ((-1.05, -1.95, '#6aa84c'), (.35, -2.08, '#8ab44c'), (1.42, -1.30, '#6aa84c'), (-1.38, -1.35, '#b88a4c')): blades(W, x, z, 11, .17, .10, '#3f7a4c', c, .016, .5, y=.07)   # rong
for k in range(18):   # sỏi, vụn san hô trong lòng vũng
    a, q = W.rs.uniform(0, PI2), W.rs.uniform(.45, .93); W.add([ell((CX+RX*q*math.cos(a), .075+.03*(q > .82), CZ+RZ*q*math.sin(a)), .045+.03*W.rs.random(), .022, .04, (0, W.rs.uniform(0, 180), 0))], ('#6c7c9c', '#fff4e4', '#f0b8a0', '#a8b8cc', '#ffe0a8')[k % 5], 'stone', res=.22)
haiquy(W, -1.22, -1.98, .20, '#f8a0c0', '#c86ad8', y=.07, n=12)
[W.add([ell((CX+(RX+q)*math.cos(a), .27+.03*(k % 2), CZ-(RZ+q)*math.sin(a)), .10, .035, .07)], c, 'stone', res=.26) for k, (a, q, c) in enumerate(((.35, .02, '#f07aa8'), (1.6, .02, '#ff9a5c'), (2.2, .04, '#c888e8'), (2.75, .02, '#f07aa8'), (-.2, .03, '#ffb84a')))]
[W.add([ell((x, .10, z), .17, .085, .12, (0, a, 0))], bz(.5), 'stone', res=.55) for x, z, a in ((-.62, -1.92, 20), (1.52, -1.60, -30), (.44, -1.0, 10))]
W.ball((-1.42, .14, -1.82), .065, '#4a3a78', res=.4); W.add([rod((-1.42, .14, -1.82), (-1.42+math.cos(a)*math.cos(e)*.16, .14+math.sin(e)*.16, -1.82+math.sin(a)*math.cos(e)*.16), .010, .002, m=3) for a, e in ((k*2.4, .1+(k % 6)*.23) for k in range(18))], '#6a58a8', res=.2)   # cầu gai trong kẽ
vooc(W, .62, -1.98, .06, '#ffd0b0', .09); vooc(W, 1.55, -1.66, .055, '#fff0d8', .09)
for x in np.arange(-3.3, 3.6, .42): W.add([ell((x, .02, -.20+.04*math.sin(x*2.3)), .085, .035, .06, (0, x*50 % 60, 0))], '#fffdf4', 'stone', res=.28)   # vạch sỏi trắng
W.sign('Nhìn bằng mắt thôi!', (-3.80, .86, -1.05), 1.35, .32, bg=TE, edge='#2f6664', post=True)
W.clay([([box((-1.15, .75, 0), .42, 1.05, .40, .12, (0, 12, -7)), box((1.05, .70, 0), .48, 1.0, .42, .12, (0, -14, 8)), box((-.55, 1.72, 0), .62, .34, .36, .12, (0, 8, 16)), box((.42, 1.80, 0), .66, .32, .38, .12, (0, -8, -12)), box((1.5, .2, .1), .5, .5, .4, .1, (0, 20, 14))], bz(.7))], (-4.1, -.35, -5.6), 0, voxel=.085, tris=760, clay_amp=.05, prof='stone'); dabz(3.05, -2.45, .62); dabz(-2.95, -2.15, .72); dabz(4.6, -2.6, 1.05); dabz(-5.0, -2.2, .85); dabz(2.6, -5.6, .9, block=False); dabz(5.6, -6.6, 1.3, block=False); dabz(-.6, -6.2, .7, 4, block=False)
[cot(3.1+k*.36, -4.5-.31*(k % 2)-.62*j, .55+.22*((k*3+j*2) % 5), .21) for k in range(5) for j in range(2)]
basketboat(W, 4.35, -1.55, 0, .60, 64, -14, .40); W.block(4.35, -1.55, .62, .35); dua(5.2, -1.15, .7); dua(-4.6, -1.15, .75); muong(4.4, -.55, .42); muong(-4.7, -.45, .4); fishboat(W, .2, -14, -.12, 3.0, '#e8604c', '#ffc84a', 10); buoy(W, -1.9, -4.9, -.2, .9, YE)
[vooc(W, x, z, .09, c) for x, z, c in ((2.3, 1.24, '#f8c8d0'), (-2.6, 1.28, '#ffd0a8'), (.4, 1.3, '#fff0d8'))]
# ── c · mâm đá sáu cạnh và lịch mọc cánh
W.zone('c'); ZS, ZL, YL = -1.75, -2.95, 1.50
for i in range(-5, 6):   # sân cột đá sáu cạnh ghép như tổ ong
    for j in range(-3, 4):
        x, z = i*.375+(.1875 if j % 2 else 0), ZS+j*.325
        if (x/1.75)**2+((z-ZS)/1.05)**2 < 1.0: cot(x, z, .20+.03*((i*5+j*3) % 3), .212, .45, y=0)
W.block(0, ZS, 1.72, 1.06); W.clear(-4.2, 4.2, -3.4, -.62); W.mark('be', 0, .24, ZS)
for s in (-1, 1):   # hai dãy cột cao dần ra phía sau, như phím đàn
    for k in range(6):
        for j in range(3): x, z = s*(1.98+k*.37+(.185 if j % 2 else 0)), -2.35-.325*j; cot(x, z, .38+.21*k*(1-.08*k)+.30*j+.10*((k*7+j) % 3), .212, .7)
    W.block(s*2.95, -2.68, 1.25, .52)
W.add([cyl((0, YL, ZL-.16), (0, YL, ZL), 1.40, n=48)], '#3f7a98', 'trim', res=1.0, bake=False); W.add([cyl((0, YL, ZL-.02), (0, YL, ZL+.04), 1.31, n=48)], lambda P, n: mix('#ffe9bc', '#fff8e2', ss(np.hypot(P[:, 0]-12.5, P[:, 1]-YL), 1.1, .2)), 'trim', res=1.0, bake=False)   # mặt lịch
W.add(ring((0, YL, ZL+.045), .985, .014, 'z', 32), '#e8b85c', 'trim', res=.22, bake=False)
for k in range(12):
    a = math.pi/2-PI2*k/12
    if k % 3: W.add([cyl((math.cos(a)*1.145, YL+math.sin(a)*1.145, ZL+.03), (math.cos(a)*1.145, YL+math.sin(a)*1.145, ZL+.07), .050, n=14)], '#58a4c4', 'trim', res=.6, bake=False)
[W.sign(t, (x, YL+y, ZL+.085), w, .22, bg=c, edge='#fff8e2') for t, x, y, w, c in (('12 tháng', 0, 1.13, .62, RE), ('3', 1.13, 0, .24, BL), ('6', 0, -1.13, .24, BL), ('9', -1.13, 0, .24, BL))]
W.add([box((s*.62, .28, ZL-.12), .11, .34, .10, .03) for s in (-1, 1)], '#8a6a50', 'wood', res=.5)
W.add([cap((0, 1.08, ZS+.14), (0, 1.31, ZS+.10), .036, .034)]+[cap((q*.44, .20, ZS+.30), (0, 1.08, ZS+.14), .042, .034) for q in (-1, 1)]+[ell((q*.44, .235, ZS+.30), .10, .045, .09) for q in (-1, 1)], '#c89a5c', 'wood', res=.6); W.ball((0, 1.08, ZS+.14), .062, YE, res=.45)   # trục giá xoay
W.sign('Nhìn lâu rồi hãy kể', (4.35, 1.05, -1.25), 1.45, .32, bg=TE, edge='#2f6664', post=True); W.mark('nhom', -2.75, .0, -.60)
dabz(-4.35, -1.35, .62); dabz(5.6, -1.9, .85); dabz(-5.6, -2.6, 1.05); dabz(2.4, -6.3, 1.0, block=False); dabz(-2.6, -7.4, 1.2, block=False); dua(-3.75, -1.15, .6); dua(5.1, -.95, .6); muong(3.4, -1.15, .4); muong(-4.7, -.5, .42)
fishboat(W, -5.6, -11, -.12, 3.0, '#3f86b8', '#ffc84a', 170); buoy(W, 3.4, -5.4, -.2, .9); ria(W, vooc, -4.5, 5, 1.27, 6, s=.09)
# ── chung
W.zone('all', 0)
for x, z, s, c in ((-22, -40, .60, '#b4ccd8'), (4, -42, .5, '#b8d0d8'), (25, -38, .62, '#b4ccd8')): W.add([ell((x, -.5, z), 8*s, 5.0*s, 4*s), ell((x+6*s, -.5, z-1), 6*s, 3.2*s, 3*s)], lambda P, n: mix('#7ca8b8', '#a4d0a8', ss(n[:, 1]+nz3(P, .8)*.4, 0, .9)), 'distant', res=.34, bake=False)   # đảo núi lửa xa
for x, z in ((-6.9, -2.3), (6.7, -2.0)): dabz(x, z, .9); dua(x+.7, z+.75, .7)
W.tree(-19.6, -1.9, 1.0, 'palm'); W.tree(19.4, -2.2, 1.0, 'palm'); W.mountains('low')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
