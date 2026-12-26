import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch04', zones=dict(a=-12.5, b=0, c=12.5), theme='lavender', seed=4, path='dirt',
          theme_over=dict(ground=['#9cc25c', '#b8d874', '#84b050'], far=['#8cc078', '#b8d890'], hill=1.15, leaf=['#3c7f70', '#68a878', '#98c87c', '#d0e49c'], grass=['#dcec88', '#a8d068', '#78b058', '#4c9054'], density=.8, flowers=dict(daisy=2.4, pink=2.0, butter=1.4), mount=['#9cb4dc', '#bccdea', '#eef4fb'], bark=['#68607c', '#94786c', '#bc9c84'], edge='#d8a878')); W_init(W)
small(W)
CR, BL, TE, RE, YE, HO = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#f08cb0'
def thung(x, z, col, s=1.0, tang=2, y=None, nap='#fff4dc', yaw=0):   # thùng ong gỗ sơn màu trên chân thấp, mái che nắng mưa, khe cửa tổ
    y = W.h(W.x0+x, z) if y is None else y; sh = lambda P, n: mix(mix(col, '#2c4468', np.array([.20]))[0], col, ss(n[:, 2]*.6+n[:, 1]*.6, -.3, .6)); h = .24*s
    W.add([box((a*.20*s, .13*s, b*.14*s), .025*s, .13*s, .025*s, .004) for a in (-1, 1) for b in (-1, 1)], '#8e6e64', at=(x, y, z), yaw=yaw, res=.3)
    for k in range(tang): W.add([box((0, .26*s+h*(k+.5), 0), .27*s, h*.48, .21*s, .012)], sh, 'trim', at=(x, y, z), yaw=yaw, res=.5); W.add([box((0, .26*s+h*(k+.62), .215*s), .075*s, .016*s, .008*s, .004)], '#fff4dc', 'trim', at=(x, y, z), yaw=yaw, res=.3)
    W.add([box((0, .285*s, .215*s), .13*s, .016*s, .006*s, .002)], '#4a3040', 'trim', at=(x, y, z), yaw=yaw, res=.3); W.add([box((0, .258*s, .26*s), .20*s, .010*s, .06*s, .004)], '#e0b078', at=(x, y, z), yaw=yaw, res=.3)
    W.add([box((0, .26*s+h*tang+.030*s, 0), .33*s, .026*s, .27*s, .01, (6, 0, 0))], nap, 'trim', at=(x, y, z), yaw=yaw, res=.5); W.clear(x-.35*s, x+.35*s, z-.3*s, z+.35*s); W.block(x, z, .34*s, .28*s)
def bohoa(x, z, s=1.0, col='#f5a0c0', n=16, c=('#3f8f64', '#a0d470'), nen=5):   # bụi hoa tròn, bông năm cánh quay về phía bé
    y = W.h(W.x0+x, z); r = W.rs; Q = [(x+r.uniform(-.55, .55)*s, y+r.uniform(.14, .34)*s, z+r.uniform(-.18, .18)*s) for _ in range(nen)]; leafy(W, Q, .27*s, c, res=.34)
    (bloom if s < .9 or z > -1.8 else lambda W, P, R, C: hoaxa(P, R*1.15, C))(W, [(a+r.uniform(-.22, .22)*s, b+r.uniform(-.05, .24)*s, d+r.uniform(.12, .24)*s) for k in range(n) for a, b, d in (Q[k % len(Q)],)], .062*s**.5, col); W.clear(x-.7*s, x+.7*s, z-.35*s, z+.4*s)
def luong(x0, x1, z, col, r=.055, step=.24):   # một luống hoa chạy ngang sườn đồi
    q = W.rs; P_ = []; n = max(2, int((x1-x0)/.80)); L = [(x0+(k+.5)*(x1-x0)/n, W.h(W.x0+x0+(k+.5)*(x1-x0)/n, z)+.08, z) for k in range(n)]; W.add([ell(p, .50, .18, .22) for p in L], lambda P, m: mix('#4c9464', '#a8d478', ss(m[:, 1], -.3, .9)), 'foliage', res=.22, bake=False)
    for k in range(int((x1-x0)/step)*2): x = x0+(k+.5)*step/2+q.uniform(-.04, .04); P_.append((x, W.h(W.x0+x, z)+q.uniform(.18, .30), z+q.uniform(.06, .22)))
    hoaxa(P_, r, col)
def hoaxa(P_, r, col):   # bông hoa ở xa: năm cánh dẹt, chỉ 3 tam giác
    V_, F_ = [], []
    for k, (x, y, z) in enumerate(P_): b = len(V_); V_ += [(x+math.cos(a+k)*r, y+math.sin(a+k)*r, z) for a in np.linspace(0, PI2, 6)[:-1]]; F_ += [(b, b+1, b+2, b+3, b+4)]
    W.mesh(V_, F_, col, 'prop', bake=False, flip_to=(0, 0, 1))
def keo(x, z, s=1.0): W.tree(x, z, s, 'round')
def rao(x0, x1, z): W.fence(x0, z, x1, z, 'rope')
def khungong(x, y, z, s=1.0, sap='#f6cf7c'): W.add([box((x, y+.13*s, z), .20*s, .012*s, .012*s, .003), box((x, y-.13*s, z), .15*s, .010*s, .012*s, .003)]+[box((x+a*.15*s, y, z), .010*s, .13*s, .012*s, .003) for a in (-1, 1)], '#c08a50', res=.3); W.box((x, y, z), (.29*s, .25*s, .014*s), sap, 'trim')
# ── a · sườn đồi thùng ong: Xe Tin bên trái, thùng kính ở giữa, Bảng Tin, trại ong mái rơm bên phải
W.zone('a')
xetin(W, -3.30, -1.15)
# thùng ong có ô kính (cánh cửa gỗ mở được là prop "cua")
HX, HZ = -.55, -1.60; W.add([box((HX+a*.62, .20, HZ+b*.16), .045, .20, .045, .008) for a in (-1, 1) for b in (-1, 1)], '#8e6e64', res=.4); W.add([box((HX, .43, HZ), .76, .035, .28, .01)], '#e0b078', 'wood', res=.5)
for c, s_ in (((HX, .97, HZ-.10), (.68, .50, .09)), ((HX-.505, .97, HZ+.11), (.175, .50, .12)), ((HX+.505, .97, HZ+.11), (.175, .50, .12)), ((HX, .59, HZ+.11), (.34, .12, .12)), ((HX, 1.36, HZ+.11), (.34, .11, .12))): W.add([box(c, *s_, .008)], lambda P, n: mix('#2f6c94', '#4a94b8', ss(n[:, 2]*.6+n[:, 1]*.5, -.3, .8)), 'trim', res=.6)
W.add([box((HX+a*.31, .975, HZ+.235), .022, .275, .014, .004) for a in (-1, 1)]+[box((HX, .975+b*.262, HZ+.235), .33, .022, .014, .004) for b in (-1, 1)], '#fff4dc', 'trim', res=.4)
W.box((HX, .975, HZ+.045), (.64, .53, .02), '#f6d48c', 'trim'); hexlines(W, [(HX+(i+.5*(j % 2))*.104, .975+j*.09) for j in range(-2, 3) for i in range(-2, 3) if abs((i+.5*(j % 2))*.104) < .26], .058, .010, '#e8b460', HZ+.058); W.mesh([(HX+a, .975+b, HZ+.215) for a, b in ((-.27, .06), (-.10, .23), (-.02, .23), (-.27, -.04), (.10, -.23), (.27, -.04), (.27, -.09), (.15, -.23))], [(0, 1, 2, 3), (4, 7, 6, 5)], '#ffffff', 'clear', bake=False, flip_to=(0, 0, 1))
W.mark('okinh', HX, .975, HZ+.070); W.mark('cua', HX-.30, .975, HZ+.255)
W.add([box((HX, 1.555, HZ+.02), .86, .035, .42, .012, (7, 0, 0))], '#fff4dc', 'trim', res=.7); W.add([box((HX, 1.605, HZ+.02), .62, .030, .30, .012, (7, 0, 0))], RE, 'trim', res=.6); W.block(HX, HZ, .84, .40); W.clear(HX-.9, HX+.9, HZ-.5, HZ+.6)
for q, c in ((-.60, HO), (.60, YE)): bloom(W, [(HX+q, .72+k*.22, HZ+.245) for k in range(3)], .05, c)
for x, z, c, s_, t in ((.75, -2.55, '#f29ab4', 1.0, 2), (-1.75, -2.75, '#ffd05c', 1.0, 2), (-.35, -3.55, '#8ccfc0', 1.0, 1), (.95, -4.25, '#fff4dc', 1.05, 2), (-1.45, -4.55, '#6cb0d4', 1.05, 2), (-2.75, -3.75, '#f0846c', 1.0, 1), (-.15, -5.9, '#f29ab4', 1.1, 2), (-2.3, -6.2, '#ffd05c', 1.1, 1), (-3.9, -5.4, '#8ccfc0', 1.1, 2)): thung(x, z, c, s_, t)
# trại ong
XR, ZF = 3.55, -1.65; W.room(XR, ZF, w=2.9, d=2.0, h=2.0, wall=('clapboard', '#cfe6ec'), floor=('deck', '#ffffff'), roof=('thatch', '#fff2cc'), rtype='gable', back_window=[(-.7, 1.35, .75, .7)], side=.5, posts='#4a94a0', beam='#4a94a0', rh=3.05, oh=.4, ridge='#c89a5c'); ZB = ZF-2.0+.04
W.sign('Trại Ong Phấn Hoa', (XR-.1, 1.98, ZF+.24), 1.95, .33, bg=TE, edge='#2f6664')
W.table(XR-.35, ZF-1.0, 1.5, .5, .55, id='ban', col='#e0b078', leg=BL); W.shelf(XR+.95, ZB+.22, .75, 1.35, .3, 3, col='#c89a62', fill='jars'); [khungong(XR-.2+k*.42, 1.42, ZB+.05, .9, c) for k, c in enumerate(('#ffdc8c', '#f6cf7c'))]
for k, (x, c) in enumerate(((-.85, '#ffb52e'), (-.62, '#ffc95c'), (-.40, '#f0982c'))): W.add([cyl((XR+x, .55, ZF-.95), (XR+x, .74, ZF-.95), .075, n=12)], c, 'trim', res=.5); W.add([cyl((XR+x, .74, ZF-.95), (XR+x, .785, ZF-.95), .08, n=12)], (BL, RE, TE)[k], 'trim', res=.5)
W.add([cyl((XR+.10, .55, ZF-.95), (XR+.10, .74, ZF-.95), .07, .065, n=12), cap((XR+.10, .74, ZF-.95), (XR+.16, .84, ZF-.95), .055, .022)], '#a8b8c8', 'trim', res=.5); W.box((XR-.03, .66, ZF-.95), (.06, .15, .12), '#b86848', 'trim')   # bình xịt khói
W.barrel(XR+1.72, ZF+.25, .20, .46, col='#4a78a8'); W.crate(XR-1.05, ZF-1.65, .40); W.lantern(XR-1.25, 1.62, ZF+.05, .09, YE)
W.mark('gia', 1.70, .012, -.72); W.clear(1.05, 2.3, -1.3, -.2)
bohoa(-1.85, -1.55, .85, '#fff6e8', 14); bohoa(.72, -1.55, .55, HO, 9); bohoa(5.45, -1.35, 1.0, HO, 16); bohoa(-5.35, -1.5, 1.1, YE, 16); bohoa(2.25, -1.60, .5, '#ffd85a', 7); bohoa(-4.55, -2.55, .95, HO, 12)
for z, c, a, b in ((-3.1, '#fff6ec', -6.4, -3.2), (-4.0, HO, -6.6, -4.4), (-5.1, '#fff6ec', 2.1, 6.2), (-7.6, HO, -5.2, 3.4), (-9.6, '#ffd85a', -5.6, 4.4)): luong(a, b, z, c)
bachdan(W, 6.0, -3.6, 1.0); bachdan(W, -6.1, -4.6, 1.05); keo(-4.4, -7.8, 1.0); keo(4.7, -6.6, 1.05); bachdan(W, 1.5, -8.2, .95)
W.bunting((2.05, 1.95, ZF+.2), (-.0, 1.72, HZ-.6), 9, .22) if 0 else None
# ── b · nhà kính quan sát: tấm sáp dựng đứng sau kính, đồng hồ mặt trời ngoài sân
W.zone('b')
GX, GF, GB, GW = .25, -1.45, -3.55, 2.55; W.paving(GX-GW, GX+GW, GB, GF+.15, 'floortile', '#e8f2ee')
def thanh(a, b, r=.04): W.add([cyl(a, b, r, n=6)], '#4a98a4', 'trim', res=.30)
yv, yr = 2.05, 2.95; ZM = (GF+GB)/2
for s in (-1, 1):
    X = GX+s*GW; [thanh((X, 0, z), (X, yv, z), .05) for z in (GF, ZM, GB)]; thanh((X, yv, GF), (X, yv, GB)); W.box((X, .28, ZM), (.10, .56, GF-GB), '#f0e4d0', 'stone'); W.mesh([(X, .56, GF), (X, .56, GB), (X, yv, GB), (X, yv, GF)], [(0, 1, 2, 3), (3, 2, 1, 0)], '#c4e6f2', 'clear', bake=False); W.block(X, ZM, .10, 1.05)
for z in (GF, GB): thanh((GX-GW, yv, z), (GX+GW, yv, z), .05); [thanh((GX+s*GW, yv, z), (GX, yr, z), .05) for s in (-1, 1)]
thanh((GX, yr, GF), (GX, yr, GB), .05); thanh((GX, yv, GB), (GX, yr, GB)); W.box((GX, .28, GB), (GW*2, .56, .10), '#f0e4d0', 'stone'); W.block(GX, GB, GW, .10)
for k in range(1, 6): thanh((GX-GW+k*GW/3, .56, GB), (GX-GW+k*GW/3, yv, GB), .026)
for s in (-1, 1): [thanh((GX+s*GW*k/3, yv+(yr-yv)*(1-k/3), GF), (GX+s*GW*k/3, yv+(yr-yv)*(1-k/3), GB), .024) for k in (1, 2)]
thanh((GX-GW, 1.34, GB), (GX+GW, 1.34, GB), .024); W.mesh([(GX-GW, .56, GB), (GX+GW, .56, GB), (GX+GW, yv, GB), (GX, yr, GB), (GX-GW, yv, GB)], [(0, 1, 2, 3, 4)], '#d4eef6', 'clear', bake=False, flip_to=(0, 0, 1))
for s in (-1, 1): W.mesh([(GX+s*GW, yv, GF), (GX+s*GW, yv, GB), (GX, yr, GB), (GX, yr, GF)], [(0, 1, 2, 3), (3, 2, 1, 0)], '#d4eef6', 'clear', bake=False)
W.sign('Nhà Kính Xem Ong', (GX, 2.28, GF+.06), 1.75, .32, bg=BL, edge='#2c5c7c')
# cầu ong trong khung gỗ, đặt trên bàn
SX, SY, SZ = .30, 1.23, -2.10; W.mark('sap', SX, SY, SZ); W.box((SX, .50, SZ), (2.05, .07, .62), '#e0b078', 'wood'); [W.box((SX+a*.90, .23, SZ+b*.22), (.08, .46, .08), BL, 'trim') for a in (-1, 1) for b in (-1, 1)]; W.block(SX, SZ, 1.05, .34)
def go(P, n): return mix('#b8803c', '#f0c480', ss(n[:, 2]*.6+n[:, 1]*.5, -.3, .8))
W.add([box((SX, SY+.655, SZ), .92, .055, .07, .01), box((SX, SY-.65, SZ), .88, .050, .10, .01)]+[box((SX+a*.865, SY, SZ), .055, .62, .07, .01) for a in (-1, 1)], go, 'wood', res=.6); W.box((SX, SY, SZ-.055), (1.66, 1.24, .02), '#d8a050', 'trim')
W.add([cyl((SX-.92, SY-.42, SZ), (SX-1.55, SY-.42, SZ), .045, n=8), cyl((SX-1.55, SY-.42, SZ), (GX-GW-.05, SY+.05, SZ), .045, n=8)], '#b8dcec', 'trim', res=.42)   # ống trong cho ong ra vào ngoài trời
W.add([ell((SX, SY+.80, SZ+.02), .11, .11, .035)]+[cap((SX+math.cos(a)*.13, SY+.80+math.sin(a)*.13, SZ+.02), (SX+math.cos(a)*.18, SY+.80+math.sin(a)*.18, SZ+.02), .018, .010) for a in np.linspace(0, PI2, 11)[:-1]], '#ffc23c', 'trim', res=.4, bake=False)
for x, c in ((-1.85, '#f0705c'), (2.05, '#ffd85a'), (2.45, HO)): W.pot(x, GB+.35, .16, .28, col=(BL, TE, '#4a78a8')[int(abs(x)) % 3], plant='#5cb45c', fl=c)
W.table(2.0, -2.55, .95, .5, .52, id='banb', col='#e0b078', leg=TE); openbook(W, 1.95, .53, -2.50, .9); vz(W, 2.30, .53, -2.62, '#5aa8c0', '#f0705c')
W.mesh([(SX+a, SY+b, SZ+.15) for a, b in ((-.76, .20), (-.40, .57), (-.24, .57), (-.76, .02), (.30, -.57), (.76, -.10), (.76, -.18), (.40, -.57))], [(0, 1, 2, 3), (4, 7, 6, 5)], '#ffffff', 'clear', bake=False, flip_to=(0, 0, 1))
W.add([cyl((1.75, 0, -1.72), (1.75, 1.78, -1.72), .028, n=8), cap((1.75, 1.72, -1.72), (1.52, 1.77, -1.70), .018)], '#4a98a4', 'trim', res=.4); W.mark('mocroi', 1.52, 1.74, -1.66); W.block(1.75, -1.72, .08)
# đồng hồ mặt trời ngoài sân trái, dây ngăn trước cầu ong
DX, DZ = -3.45, -1.15; W.add([lathe(curve([(.24, 0), (.24, .06), (.12, .12), (.10, .50), (.17, .60)], 3), (DX, W.h(DX, DZ), DZ), n=18)], '#f0e8d8', 'stone', res=.6); W.add([cyl((DX, .60, DZ), (DX, .645, DZ), .33, n=28)], '#e8f0f0', 'stone', res=.8); W.add([cyl((DX, .645, DZ), (DX, .652, DZ), .27, n=28)], '#8cc4cc', 'trim', res=.8); W.mesh([(DX-.16, .652, DZ+.02), (DX+.10, .652, DZ-.02), (DX+.10, .86, DZ-.02)], [(0, 1, 2), (2, 1, 0)], '#e8a03c', 'trim', bake=False)
W.mesh([(DX-.02, .654, DZ), (DX+.24, .654, DZ+.10), (DX+.22, .654, DZ+.13), (DX-.05, .654, DZ+.03)], [(0, 1, 2, 3)], '#4a7890', 'trim', flip_to=(0, 1, 0), bake=False); dots(W, [(DX+math.cos(a)*.235, .656, DZ+math.sin(a)*.235) for a in np.linspace(0, PI2, 13)[:-1]], .014, '#fffaf0'); W.block(DX, DZ, .32); W.clear(DX-.5, DX+.5, DZ-.5, DZ+.5); W.mark('dhmt', DX, .7, DZ)
W.fence(-1.05, -1.18, 1.70, -1.18, 'rope')
bohoa(-2.75, -.95, .6, HO, 10); bohoa(3.55, -1.35, 1.05, '#fff6e8', 16); bohoa(4.7, -1.75, 1.0, HO, 14); bohoa(-4.65, -1.75, 1.05, YE, 14); bohoa(-3.6, -2.9, 1.0, '#fff6e8', 12); bohoa(5.6, -.9, .7, YE, 9)
for z, c, a, b in ((-4.6, HO, -6.2, 6.2), (-6.0, '#fff6ec', -6.2, 6.2), (-7.8, '#ffd85a', -6.2, 6.2), (-10.0, HO, -6.2, 6.2)): luong(a, b, z, c, .062 if z < -7 else .055)
for x, z, c in ((-4.6, -3.6, '#6cb0d4'), (4.6, -3.4, '#8ccfc0'), (5.7, -3.9, '#ffd05c')): thung(x, z, c, .95, 2)
bachdan(W, -5.8, -5.0, 1.05); keo(5.6, -6.6, 1.0); keo(-3.4, -8.2, .9); bachdan(W, 3.9, -8.0, .95)
# ── c · thùng ong khổng lồ mở nắp: cầu ong dựng lên như sân khấu, bản đồ đồi hoa bên phải
W.zone('c')
PX, PZ, PY = -.72, -1.85, 1.44; W.mark('panlon', PX, PY, PZ); W.mark('bando', 1.72, 1.40, -1.55); W.mark('be', PX, .5, PZ)
xanh = lambda P, n: mix('#2f6c94', '#58a4c4', ss(n[:, 2]*.6+n[:, 1]*.5, -.3, .8))
W.add([box((PX, .20, PZ+.36), 1.66, .20, .045, .012), box((PX, .20, PZ-.40), 1.66, .20, .045, .012)]+[box((PX+a*1.63, .20, PZ-.02), .045, .20, .40, .012) for a in (-1, 1)], xanh, 'trim', res=.8); W.add([box((PX, .385, PZ+.40), 1.72, .030, .05, .01)], '#fff4dc', 'trim', res=.6); W.add([box((PX, .21, PZ+.412), .30, .035, .012, .01)], '#1f4c6c', 'trim', res=.4); W.block(PX, PZ, 1.72, .50)
bloom(W, [(PX+q, .20+.05*math.sin(q*5), PZ+.415) for q in (-1.35, -1.05, -.75, .75, 1.05, 1.35)], .075, '#fff0c8')
W.add([box((PX, PY+1.055, PZ-.02), 1.60, .075, .085, .014), box((PX, PY-1.045, PZ-.02), 1.36, .055, .085, .012)]+[box((PX+a*1.345, PY, PZ-.02), .070, 1.00, .085, .012) for a in (-1, 1)], go, 'wood', res=.9); W.box((PX, PY, PZ-.10), (2.62, 2.02, .02), '#d8a050', 'trim')
[W.box((PX, PY+q, PZ+.014), (.022, .075, .008), '#3c80a6', 'trim', bake=False) for q in np.arange(-.86, .66, .15)]
W.add([ell((PX, PY+.86, PZ+.018), .105, .105, .016)]+[cap((PX+math.cos(a)*.120, PY+.86+math.sin(a)*.120, PZ+.02), (PX+math.cos(a)*.160, PY+.86+math.sin(a)*.160, PZ+.02), .017, .009) for a in np.linspace(0, PI2, 13)[:-1]], lambda P, n: mix('#ffb02c', '#ffe066', ss(n[:, 1]*.5+n[:, 2]*.6, -.2, 1)), 'trim', res=.5, bake=False)
# giá bản đồ
W.add([cap((1.72+a*.50, 0, -1.72), (1.72+a*.20, 2.30, -1.72), .040, .034) for a in (-1, 1)]+[cap((1.72, .02, -2.15), (1.72, 2.1, -1.80), .032)], '#b8804c', 'wood', res=.4); W.box((1.72, .50, -1.62), (1.15, .06, .16), '#c8925c', 'wood'); W.block(1.72, -1.80, .62, .36)
W.mark('nhom', -3.05, .0, -.62); W.sign('Soi kỹ rồi hãy kể', (4.50, .92, -1.15), 1.35, .34, bg=TE, edge='#2f6664', post=True)
bohoa(-3.55, -1.75, 1.05, HO, 16); bohoa(3.15, -2.15, 1.0, '#fff6e8', 14); bohoa(4.9, -1.9, 1.05, YE, 14); bohoa(-4.9, -1.35, .95, '#fff6e8', 13); bohoa(5.7, -1.1, .75, HO, 9); bohoa(-5.9, -2.2, .9, YE, 10)
for z, c, a, b in ((-3.6, '#fff6ec', -6.2, 6.2), (-5.0, HO, -6.2, 6.2), (-6.8, '#ffd85a', -6.2, 6.2), (-9.2, HO, -6.2, 6.2)): luong(a, b, z, c, .062 if z < -7 else .055)
for x, z, c in ((-4.1, -3.0, '#ffd05c'), (4.0, -3.1, '#f29ab4'), (5.6, -4.1, '#6cb0d4')): thung(x, z, c, .95, 2)
bachdan(W, 5.9, -5.4, 1.05); keo(-5.2, -6.6, 1.05); bachdan(W, -3.9, -5.6, 1.0); keo(3.7, -8.4, .9); dacum(W, -4.3, -.75, .30, '#e4d8c8'); dacum(W, 5.0, -.75, .34, '#e4d8c8')
# ── chung
W.zone('all', 0)
for x, c in ((-19.6, HO), (-6.6, '#fff6e8'), (6.4, YE), (19.4, HO)): bohoa(x, -1.6, 1.1, c, 14); bachdan(W, x+.3, -3.9, 1.05)
W.orchard(n=5); forest_dry(W, .55); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
