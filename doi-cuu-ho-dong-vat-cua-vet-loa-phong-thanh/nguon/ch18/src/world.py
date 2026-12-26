import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch18', zones=dict(a=-12.5, b=0, c=12.5), theme='reef', seed=18, path=None, theme_over=dict(ground=['#f3dcd2', '#fff5ee', '#dcc6cc'], density=0, flowers={}, hill=.25)); W_init(W)
CR, BL, TE, RE, YE, OR, PK = '#fffaf0', '#3c80a6', '#3f9a98', '#e8604c', '#ffc84a', '#f08a4c', '#f07ab0'
W.zone('a'); W.sea(-44, 60, sand=('#f3dcd2', '#fff5ee', '#dcc6cc'))
MAU = [('#ff9ab8', '#fff0d8'), ('#ffb04c', '#fff4c0'), ('#f4688c', '#ffd8a8'), ('#c88af0', '#ffe4f4'), ('#5cc4b4', '#f0ffd8'), ('#ff8458', '#ffe49c')]
def hq(x, z, s=.4, m=0, y=None, n=26, block=True, col=None):   # hải quỳ tĩnh: cột thấp, tua ngón tay cong mềm đầu phồng
    y = W._floor(x, z) if y is None else y; c, t = MAU[m % 6]; col = col or mix_hex(c, '#7a2c6c', .45); r = W.rs
    W.add([cyl((x, y-.03, z), (x, y+.30*s, z), .40*s, .50*s, n=12)], lambda P, k: mix(col, mix_hex(col, '#ffffff', .4), ss(P[:, 1]-y, 0, .3*s)), 'stone', res=.5); V_, F_ = [], []
    for k in range(n):
        a = k*2.39996; q = math.sqrt((k+.6)/n); o = np.array([x+math.cos(a)*q*.44*s, y+.29*s, z+math.sin(a)*q*.44*s]); e = 1.45-.95*q+r.uniform(-.12, .12); L = r.uniform(.50, .62)*s; b = len(V_); p = o
        for j, w in enumerate((.052, .046, .038, .048)):
            u = np.array([-math.sin(a), 0, math.cos(a)]); d = np.array([math.cos(a)*math.cos(e), math.sin(e), math.sin(a)*math.cos(e)]); v = np.cross(u, d); V_ += [tuple(p+(u*math.cos(i*PI2/4)+v*math.sin(i*PI2/4))*w*s) for i in range(4)]
            if j < 3: p = p+d*L/3; e += .23*q
        V_.append(tuple(p+d*.05*s))
        for j in range(3): F_ += [(b+j*4+i, b+j*4+(i+1) % 4, b+j*4+4+(i+1) % 4, b+j*4+4+i) for i in range(4)]
        F_ += [(b+12+i, b+12+(i+1) % 4, b+16) for i in range(4)]
    ob = W.mesh(V_, F_, lambda P, k: mix(c, t, ss(P[:, 1]-y, .34*s, .80*s)), 'foliage', smooth_=True, bake=False)
    if block: W.block(x, z, .46*s)
def san(c0='#e89a8c', c1='#ffe8d0', c2='#f4c08c'): return lambda P, n: mix(mix(c0, c1, ss(n[:, 1]+nz3(P, 4)*.4, -.4, .8)), c2, ss(nz3(P, 6, 3), .25, .65)*.6)
def go(x, z, w, h, d, y=0, c=('#d8848c', '#ffe4cc', '#f4b48c'), vox=.045, tris=900, block=True, sd=0):   # gò san hô ấm, mặt trên phẳng
    r = random.Random(sd+int(x*10)); P_ = [ell((0, h*.45, 0), w*.42, h*.55, d*.46), box((0, h*.5, 0), w*.36, h*.48, d*.36, .10)]+[ell((r.uniform(-.40, .40)*w, h*r.uniform(.25, .6), r.uniform(-.2, .35)*d), w*r.uniform(.14, .22), h*r.uniform(.3, .42), d*r.uniform(.2, .3)) for k in range(6)]
    W.clay([(P_, san(*c))], (x, y-.02, z), 0, voxel=vox, tris=tris, clay_amp=.02, prof='stone'); block and W.block(x, z, w*.48, d*.46)
def cotsan(x, z, h, col, r=.085, y=0):   # cột nhà bằng san hô phân nhánh
    b = [cap((x, y, z), (x+.02, y+h, z), r*1.25, r)]; [b.append(cap((x, y+h*t, z), (x+q*.26*s_, y+h*t+.30*s_, z+.05), .055, .035)) for t, q, s_ in ((.28, 1, .7), (.45, -1, .8), (.66, 1, .9), (.72, -1, .9))]
    W.add(b, lambda P, n: mix(mix_hex(col, '#2f3c7c', .25), mix_hex(col, '#fff4e4', .55), ss(P[:, 1]/h+n[:, 1]*.3, 0, 1.2)), 'architecture', res=.4); W.block(x, z, .16)
def giandom(x, z, h=1.9, cols=('#ff9a6c', '#f07ab0', '#ffd45a')):   # cây ươm san hô: cột nhựa trắng, cành ngang, mẩu san hô treo
    W.cyl((x, 0, z), .030, h, CR, prof='trim', res=.5); W.ball((x, h+.08, z), .12, YE, res=.45); W.cyl((x, -.02, z), .16, .06, '#b8a4b4', prof='stone', res=.5); W.block(x, z, .2)
    for k in range(4):
        y = .55+k*.34; w = .52-.05*k; W.add([rod((x-w, y, z+.02), (x+w, y, z+.02), .016)], CR, 'trim', res=.4)
        for j, q in enumerate((-1, -.5, .5, 1)): c = cols[(k+j) % 3]; X = x+q*w*.94; W.add([rod((X, y, z+.02), (X, y-.09, z+.02), .005, m=3)], '#5a6c84', res=.3); W.add([cap((X, y-.09, z+.02), (X+.01, y-.21, z+.02), .020, .016), cap((X, y-.13, z+.02), (X+.05, y-.19, z+.03), .015, .011), cap((X, y-.12, z+.02), (X-.05, y-.18, z+.02), .015, .011)], lambda P, n, c=c: mix(c, '#fff4e4', ss(-n[:, 1], .1, .9)*.6), res=.26)
def sao(kind, L): [kind(W, x, z) for x, z in L]
# ── a · quảng trường san hô: sân lát đá tròn, nhà ươm mái san hô bàn khổng lồ
W.zone('a')
r = W.rs
for j, (R, n, c) in enumerate(((.0, 1, '#ffd890'), (.62, 7, '#4fa6b8'), (1.22, 13, '#f2a4a4'), (1.84, 19, '#5cb4bc'), (2.46, 25, '#e8e4f0'), (3.1, 30, '#4a96b4'))):
    for k in range(n):
        a = PI2*(k+.5*(j % 2))/n; x, z = .1+math.cos(a)*R*1.28, .02+math.sin(a)*R*.78
        if z < -1.05 or z > 1.75: continue
        W.add([cyl((x, -.02, z), (x, .026, z), .285 if R else .40, .265 if R else .38, n=9)], mix_hex(c, '#ffffff', r.uniform(0, .22)), 'stone', res=.6)
xetin(W, -4.35, -1.45, 'lan')
XR, ZR = 1.02, -2.15
W.add([cyl((XR, -.02, ZR), (XR, .10, ZR), 1.62, 1.54, n=36)], '#f4b8a4', 'stone', res=.9); W.add([cyl((XR, .10, ZR), (XR, .125, ZR), 1.36, 1.34, n=36)], '#fff0da', 'stone', res=.9)
for q, w_, c in ((-1.22, -1.0, '#2c6ca4'), (1.22, -1.0, '#2c6ca4'), (-1.08, .95, '#7a94d8'), (1.08, .95, '#7a94d8')): cotsan(XR+q, ZR-w_*.62 if w_ < 0 else ZR-.95, 1.98, c)
def mai(y, R, c0, c1, n=17, dz=0):   # mái là phiến san hô bàn, mép lượn sóng
    m = 68; V_ = [(XR, y+.13, ZR+dz)]; 
    for t, h in ((.45, .115), (.82, .06), (1.0, .0), (1.0, -.07), (.80, -.075)):
        for k in range(m): a = PI2*k/m; q = R*t*(1+(.045*math.cos(a*n) if t > .8 else 0)); V_.append((XR+math.cos(a)*q, y+h+(.018*math.cos(a*n) if t == 1 else 0), ZR+dz+math.sin(a)*q*.74))
    F_ = [(0, 1+(k+1) % m, 1+k) for k in range(m)]+[(1+j*m+k, 1+j*m+(k+1) % m, 1+(j+1)*m+(k+1) % m, 1+(j+1)*m+k) for j in range(4) for k in range(m)]
    X0 = W.x0
    def cc(P, nn): rr_ = np.hypot(P[:, 0]-X0-XR, (P[:, 2]-ZR-dz)/.74)/R; a = np.arctan2(P[:, 2]-ZR-dz, P[:, 0]-X0-XR); k = mix(c0, c1, ss(rr_, .25, .95)); k = mix(k, '#ffffff', ss(np.cos(a*n*2), .2, .9)*.12); return mix(k, '#fff6e0', ss(rr_, .93, .99)*.85)
    W.mesh(V_, F_, cc, 'roof', smooth_=True)
mai(2.03, 1.98, '#2f8a96', '#4ab4b0'); mai(2.22, 1.36, '#3c9aa4', '#62c4b8', 13); mai(2.40, .78, '#ff9a6c', '#ffc08c', 9); W.ball((XR, 2.60, ZR), .12, YE, res=.5)
W.sign('Trạm Vườn Rạn', (XR, 1.80, ZR+1.40), 1.55, .33, bg='#2f6f9c', edge='#1f4f74'); [W.cyl((XR+q*.62, 1.96, ZR+1.36), .022, .12, CR, prof='trim', res=.3) for q in (-1, 1)]
# quầy ươm: khay san hô con, kính lặn, bảng ghi chép
W.box((XR+.05, .40, ZR-.35), (1.75, .52, .46), '#2c6496', 'trim'); W.box((XR+.05, .69, ZR-.32), (1.95, .07, .62), CR, 'trim'); [W.box((XR+.05+q*.58, .40, ZR-.11), (.46, .36, .02), '#4a86ba', 'trim') for q in (-1, 0, 1)]
for k in range(6):
    x = XR-.72+k*.23; c = ('#ff8a6c', '#f07ab0', '#ffd45a', '#a878e0', '#ff9a4c', '#5ac8b4')[k]; W.cyl((x, .725, ZR-.28), .075, .03, '#d8ccd8', prof='stone', res=.45); W.add([cap((x, .75, ZR-.28), (x+q*.06, .92-.03*abs(q), ZR-.28+.02*q), .022, .015) for q in (-1, 0, 1)], lambda P, n, c=c: mix(c, '#fff4e4', ss(P[:, 1], .80, .93)*.6), res=.28)
W.box((XR+.86, .88, ZR-.36), (.26, .34, .03), '#5a86ba', 'trim', rot=(-12, 0, 0)); W.box((XR+.86, .88, ZR-.34), (.21, .27, .02), '#ffffff', 'trim', rot=(-12, 0, 0)); W.shelf and W.wallshelf(XR, 1.42, ZR-.95, .95, 'jars')
W.add(rods([(XR-1.05, 1.28, ZR-.95), (XR-.4, 1.33, ZR-1.0), (XR+.4, 1.33, ZR-1.0), (XR+1.05, 1.28, ZR-.95)], .02, m=4), CR, res=.3)
W.block(XR, ZR-.3, 1.5, .75)
giandom(-1.02, -2.75, 1.9); giandom(4.85, -1.75, 1.75, ('#f07ab0', '#a878e0', '#ff9a6c'))
W.mark('gia', 3.55, .012, -.62); W.clear(2.8, 4.3, -1.2, -.1)
go(-1.85, -1.45, 1.05, .34, .72, tris=700); W.mark('hqa', -1.85, .30, -1.42)
hq(-2.55, -1.75, .50, 1); hq(-1.25, -1.72, .38, 2) if 0 else None; hq(2.92, -2.05, .55, 0); hq(-6.0, -1.0, .62, 3); hq(5.35, -.85, .52, 5); hq(-2.95, -.85, .30, 0, n=18)
go(-6.6, -2.6, 2.4, 1.2, 1.2, c=('#7a8cc0', '#e4d4e8', '#f4b4a8'), vox=.07, tris=700); go(6.1, -2.9, 2.6, 1.3, 1.3, c=('#5a9cb0', '#d8ece0', '#f4c4a4'), vox=.07, tris=700); hq(5.9, -2.45, .62, 2, y=1.22, block=False); hq(-6.4, -2.4, .6, 5, y=1.12, block=False)
ongbien(W, 3.1, -2.75, .8, '#ffb44c'); quat(W, -5.7, -2.0, 1.1, '#3f7ac0'); W.crate(-2.85, -2.15, .46, col='#3c80a6'); W.crate(-2.95, -2.2, .30, y=.46, col='#5a86ba'); W.barrel(2.45, -1.75, col='#3c80a6') if 0 else W.crate(2.62, -1.42, .40, col='#3c80a6'); banso(W, 7.0, -1.6, 1.0, '#4aa4b4'); quat(W, 2.55, -3.1, 1.15, '#a878d8'); banso(W, -2.8, -3.2, 1.2, '#3f9aa8'); sung(W, .35, -3.95, .9, '#ff9a5c')
sao(saobien, ((-3.4, .9), (4.2, 1.15), (-.9, 1.55))); sao(vooc, ((-2.2, 1.35), (2.7, 1.3), (5.0, .5)))
# ── b · vườn hải quỳ: thềm san hô bậc thang nở đầy tua, hòn đá chính ở giữa
W.zone('b')
go(0, -1.62, 1.55, .42, .95, c=('#c8788c', '#ffe4d0', '#f4a488'), vox=.036, tris=1300, sd=3); W.mark('hqb', 0, .385, -1.58)
go(-2.35, -2.25, 1.9, .55, 1.1, c=('#d88474', '#ffe8c8', '#f8c07c'), tris=900, sd=5); go(2.45, -2.35, 2.0, .62, 1.1, c=('#d88474', '#ffe8c8', '#f8a8a0'), tris=900, sd=8)
go(-4.6, -3.0, 2.2, 1.15, 1.3, c=('#c87894', '#ffdcd0', '#f8b088'), vox=.06, tris=900, sd=2); go(4.8, -3.0, 2.3, 1.25, 1.3, c=('#c87894', '#ffdcd0', '#f8b088'), vox=.06, tris=900, sd=4)
W.mark('hqb2', -2.35, .50, -2.05); W.mark('hqb3', 2.5, .56, -2.12)
for x, z, s, m, y in ((-3.05, -1.75, .42, 2, None), (-1.62, -1.85, .36, 0, None), (3.25, -1.70, .44, 3, None), (1.72, -1.80, .34, 5, None), (-4.9, -2.75, .72, 1, 1.08), (-4.0, -2.55, .50, 0, .92), (-4.35, -1.45, .55, 5, None), (4.4, -2.65, .62, 0, 1.12), (5.3, -2.75, .70, 5, 1.12), (4.45, -1.35, .50, 1, None), (-5.6, -1.2, .5, 3, None), (5.75, -1.1, .55, 2, None)): hq(x, z, s, m, y, n=24 if s > .4 else 18, block=y is None)
quat(W, -3.3, -2.9, 1.25, '#f4708c'); quat(W, 3.55, -3.0, 1.35, '#ffb04c'); banso(W, 6.6, -2.0, 1.1, '#3f9aa8'); banso(W, -6.5, -2.2, 1.1, '#4a94b4')
for x, z, s, m in ((-1.05, -2.75, .62, 4), (1.15, -2.85, .66, 2), (-1.9, -3.6, .95, 0), (1.9, -3.7, .95, 1), (0, -4.3, 1.15, 3), (-3.6, -4.4, 1.1, 1), (3.7, -4.4, 1.1, 0), (-1.0, -.98, .24, 3), (1.12, -1.02, .24, 0), (-3.55, -.92, .34, 4), (3.05, -1.05, .30, 4)): hq(x, z, s, m, n=17 if z < -3.2 or s < .3 else 20, block=z > -3.2)
for x in (-2.45, -1.25, 0, 1.25, 2.45): W.cyl((x, 0, -.52), .035, .30, TE, prof='trim', res=.4); W.ball((x, .34, -.52), .065, YE, res=.42)   # cọc phao thấp: đứng sau vạch này
for a in range(4): x0 = -2.45+a*1.225; W.add(rods([(x0+1.225*t, .30-.11*math.sin(math.pi*t), -.52) for t in np.linspace(0, 1, 7)], .014, m=4), '#fff4dc', res=.3)
W.sign('Chỉ ngắm, không chạm', (3.72, .86, -.72), 1.45, .32, bg=TE, edge='#2a6a6c', post=True)
sao(saobien, ((-2.6, 1.0), (1.7, 1.25), (4.2, .7))); sao(vooc, ((-.6, 1.3), (3.1, 1.2), (-4.4, .8))); caugai(W, -5.1, -.3)
# ── c · nhà hát san hô: bậc thềm vòng cung chở hải quỳ nhỏ, sàn tròn ở giữa
W.zone('c'); ZC = -1.75
W.add([cyl((0, -.02, ZC), (0, .11, ZC), 1.62, 1.52, n=40)], '#4a9ca8', 'stone', res=.9); W.add([cyl((0, .11, ZC), (0, .15, ZC), 1.42, 1.36, n=40)], '#ffecd0', 'stone', res=.9); W.block(0, ZC, 1.55, 1.40); W.mark('be', 0, .15, ZC)
def bac(R0, R1, y0, y1, c0, c1, a0=16, a1=164, n=40):   # một bậc thềm cung tròn, mép lượn
    V_, T_ = [], np.radians(np.linspace(a0, a1, n)); w = lambda a: 1+.010*math.cos(a*15)
    for R, y in ((R0*1.0, y0), (R0, y1-.05), (R0+.05, y1), (R1, y1)): V_ += [(math.cos(a)*R*w(a)*1.12, y, ZC+.35-math.sin(a)*R*w(a)*.82) for a in T_]
    def dai(j0, j1, huong, c):   # một dải mặt, mỗi ô quay đúng hướng nhìn
        F_ = []
        for j in range(j0, j1):
            for k in range(n-1):
                q = [j*n+k, j*n+k+1, (j+1)*n+k+1, (j+1)*n+k]; P4 = [np.array(V_[i]) for i in q]; nn = np.cross(P4[2]-P4[0], P4[3]-P4[1]); F_.append(tuple(q if nn @ np.array(huong(T_[k])) > 0 else q[::-1]))
        W.mesh(V_, F_, c, 'stone', smooth_=True)
    dai(0, 2, lambda a: (-math.cos(a), .2, math.sin(a)), c0); dai(2, 3, lambda a: (0, 1, 0), c1)
    for a, g in ((T_[0], 1), (T_[-1], -1)): q = lambda R, y: (math.cos(a)*R*w(a)*1.12, y, ZC+.35-math.sin(a)*R*w(a)*.82); W.mesh([q(R0, y0), q(R0, y1-.05), q(R0+.05, y1), q(R1, y1), q(R1, y0)], [(0, 1, 2, 3, 4)], c0, 'stone', flip_to=(g, 0, .6))
bac(2.05, 2.75, -.02, .38, '#e88c8c', '#ffe6c8'); bac(2.72, 3.45, .36, .80, '#5aa8b4', '#e4f4e0'); bac(3.42, 4.3, .78, 1.22, '#f0a070', '#ffeccc')
for a in range(18, 165, 12): x, z = math.cos(math.radians(a)), -math.sin(math.radians(a)); W.block(x*2.7, ZC+.35+z*1.95, .34)
K = 0
for R, y, n_, s in ((2.44, .37, 5, .38), (3.12, .79, 6, .44), (3.85, 1.21, 7, .50)):
    for k in range(n_):
        a = math.radians(22+136*(k+.5)/n_); K += 1; m = (K*5+n_) % 6; x, z = math.cos(a)*R*1.12, ZC+.35-math.sin(a)*R*.82
        if abs(x) < .75 and R < 3.5: continue
        hq(x, z, s, m, y, n=16, block=False)
for s_ in (-1, 1):   # hai bục đĩa vỏ sò có biển tên
    W.add([cyl((s_*1.62, 0, -.62), (s_*1.62, .20, -.62), .40, .34, n=20)], ('#f08a5c', '#a878e0')[s_ > 0], 'stone', res=.6); W.add([cyl((s_*1.62, .20, -.62), (s_*1.62, .235, -.62), .42, .42, n=20)], '#fff4e0', 'trim', res=.6); W.block(s_*1.62, -.62, .40)
    W.sign(('Cá hề giúp', 'Hải quỳ giúp')[s_ > 0], (s_*1.62, .150, -.19), .80, .22, bg=('#d8582c', '#7a48b8')[s_ > 0], edge='#fff0d8')
W.mark('nhom', -2.95, .0, -.55); hq(4.2, -1.55, .5, 2)
go(-5.6, -2.3, 2.0, 1.0, 1.2, c=('#7a8cc0', '#e4d4e8', '#f4b4a8'), vox=.07, tris=700); go(6.2, -2.4, 2.2, 1.2, 1.2, c=('#5a9cb0', '#d8ece0', '#f4c4a4'), vox=.07, tris=700); hq(-5.4, -2.0, .65, 5, y=.93, block=False); hq(6.0, -2.1, .65, 0, y=1.12, block=False)
hq(-4.35, -1.05, .5, 1); hq(5.5, -.8, .5, 3); quat(W, -4.9, -1.6, 1.0, '#f4708c'); banso(W, 5.3, -1.9, .9, '#3f9aa8')
sao(saobien, ((-2.3, 1.1), (2.6, 1.2), (.4, 1.35))); sao(vooc, ((-.8, 1.25), (3.8, .9)))
# ── chung
W.zone('all', 0); nenbien(W, -28, 28, z=-5.8, n=16, cols=('#6cb8c4', '#e49aa4', '#5aa4bc', '#78c0b4'))
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
