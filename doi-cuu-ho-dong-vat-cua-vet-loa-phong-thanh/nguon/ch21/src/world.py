import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
SAND = ['#f3e2b8', '#fdf2d2', '#dccb9c']
W = World('/home/user/book/ch21', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=21, path='sand', theme_over=dict(ground=SAND, density=.2)); W_init(W); r = W.rs
over = lambda c, col, m: mix(c, col, np.clip(m, 0, 1))
CR, BL, TE, CO, YE, MI, DK = '#fffaf0', '#3c80a6', '#2f8f96', '#f0687c', '#ffc84a', '#bfe8d8', '#2f5f80'
def dai(L_, c0, c1, zone=None, y0=None):   # nhiều lá cỏ biển dẹt trong một tấm lưới: [(x, z, cao, nửa bề rộng, ngả, mặt đất)]
    V_, F_, T_ = [], [], []
    for x, z, h, w, l, y in L_:
        b = len(V_); t = r.uniform(-.5, .5); cx = math.cos(t); sz = math.sin(t)
        for q, k in ((0, 1), (.36, 1.05), (.72, .85)): o = l*q*q; V_ += [(x+o-w*k*cx, y-.03+h*q, z-w*k*sz), (x+o+w*k*cx, y-.03+h*q, z+w*k*sz)]; T_ += [q, q]
        V_.append((x+l*1.05, y-.03+h, z)); T_.append(1); F_ += [(b, b+1, b+3, b+2), (b+2, b+3, b+5, b+4), (b+4, b+5, b+6)]
    T_ = np.array(T_); W.mesh(V_, F_, lambda P, n: mix(c0, c1, T_[:len(P)] if len(P) == len(T_) else ss(P[:, 1], 0, .5)), 'foliage', bake=False, smooth_=True, flip_to=(0, 0, 1))
def tham(x0, x1, z0, z1, n, h, c0, c1, w=.020, bo=(), g=lambda x, z: 0., nghi=.32):   # thảm cỏ biển, lá ngả cùng một chiều nước
    L_ = []
    while len(L_) < n:
        x, z = r.uniform(x0, x1), r.uniform(z0, z1)
        if any(math.hypot((x-a)/c, (z-b)/d) < 1 for a, b, c, d in bo): continue
        hh = h*r.uniform(.6, 1.12); L_.append((x, z, hh, w*r.uniform(.8, 1.2), hh*(nghi+.16*math.sin(x*1.3+z)+r.uniform(-.14, .14)), g(x, z)))
    dai(L_, c0, c1)
def muong(x, z, s=1.0):   # rau muống biển: dây lá bò trên cát, hoa loa kèn tím hồng
    y = W.h(W.x0+x, z); L_ = []
    for k in range(11): a = k*2.4; q = .10+.42*math.sqrt(k/11.); L_.append(ell((x+math.cos(a)*q*s, y+.045+.02*(k % 3), z+math.sin(a)*q*s*.55), .085*s, .018*s, .075*s, (r.uniform(-15, 25), r.uniform(0, 90), r.uniform(-15, 15))))
    W.add(L_, lambda P, n: mix('#3a8c50', '#9cd868', ss(n[:, 1], -.1, .9)), 'foliage', res=.32)
    for a, b in ((-.24, .10), (.10, .16), (.30, -.02)): W.add([cyl((x+a*s, y+.05, z+b*s), (x+a*s+.01, y+.15*s, z+b*s+.03), .012*s, .062*s, n=9)], lambda P, n: mix('#a050b8', '#f4a8e4', ss(P[:, 1]-y, .07, .14)), 'prop', res=.5)
# ═════════ a · bãi cát vịnh lặng: trạm cỏ biển lợp bằng chiếc thuyền úp ngược
W.zone('a'); W.water(-40, 4.6, -46, -3.5, y=-.10, shore=.8)
xetin(W, -3.75, -1.35)
XR = 1.30; W.room(XR, -1.55, w=3.3, d=1.45, h=1.96, wall=('clapboard', MI), floor=('deck', '#ffffff'), rtype='none', roof=('shingle', '#ffffff'), back_window=[(-.05, 1.40, 1.35, .60)], side=.45, posts=CR, beam=CR, fy=.09); ZB = -3.0+.04
def thuyenup(cx, cz, y0, L, H, D):   # mái nhà là vỏ thuyền gỗ úp
    nu, nv = 41, 17; V_ = []
    for i in range(nu):
        u = -1+2*i/(nu-1); d = D*max(0, 1-abs(u)**2.7)**.62+.03; h = H*(1-.20*u*u)*max(0, 1-abs(u)**7)**.5+.04; yg = y0-.10*u*u+.02
        for j in range(nv): t = math.pi*j/(nv-1); V_.append((cx+u*L, yg+h*math.sin(t)**.80, cz+d*math.cos(t)))
    F_ = [(i*nv+j, (i+1)*nv+j, (i+1)*nv+j+1, i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]; X0 = W.x0
    def c(P, n):
        q = np.clip((P[:, 1]-y0)/H, 0, 1); a = np.arccos(np.clip(1-q, 0, 1))/1.57; k = mix('#2a86a0', '#5cc0c8', ss(np.sin(a*36), -.6, .9)*.55+ss(n[:, 1], .2, 1)*.35); k = mix(k, CR, ss(-np.abs(q-.235), -.050, -.042)); k = mix(k, '#f0687c', ss(-q, -.170, -.160)); return k
    ob = W.mesh(V_, F_, c, 'roofo', smooth_=True, flip_to=(0, .7, .7))
    W.add([cap((cx-L*.93+k*L*1.86/14, y0+H*(1-.20*(1.86*k/14-.93)**2)+.03, cz), (cx-L*.93+(k+1)*L*1.86/14, y0+H*(1-.20*(1.86*(k+1)/14-.93)**2)+.03, cz), .05) for k in range(14)], CO, 'trim', res=.35)
    for s in (-1, 1): W.add([cap((cx+s*L*.93, y0+H*.84, cz), (cx+s*L*1.05, y0-.12, cz), .055)], CO, 'trim', res=.4)
    ex = cx-L*.66; W.add([ell((ex, y0+H*.50, cz+D*.80), .17, .115, .05, (-28, -9, 6))], CR, 'trim', res=.6); W.add([ell((ex+.02, y0+H*.50, cz+D*.80+.045), .075, .075, .03, (-28, -9, 0))], '#2c3448', 'trim', res=.5)   # mắt thuyền
    W.box((cx, y0-.03, cz+D*.93), (L*1.62, .09, .10), CR, 'trim')
thuyenup(XR, -2.18, 2.05, 2.28, .80, 1.02)
W.sign('Trạm Cỏ Biển', (XR+.10, 1.90, -1.02), 1.62, .34, bg=DK, edge='#244a66'); [W.cyl((XR+.10+q*.6, 2.02, -1.10), .022, .14, CR, prof='trim', res=.3) for q in (-1, 1)]
# khay ươm cỏ biển trong nhà và ngoài sân
def khay(x, z, w, y=.0, h=.46, d=.46, col=BL, n=26, cao=.30, block=True):
    W.box((x, y+h*.5, z), (w, h, d), col, 'trim'); W.box((x, y+h*.52, z+d*.5+.004), (w*.88, h*.52, .012), mix_hex(col, '#ffffff', .25), 'trim'); [W.box((x, y+h+.02, z+q*d*.5), (w+.06, .07, .06), CR, 'trim') for q in (-1, 1)]; [W.box((x+q*w*.5, y+h+.02, z), (.06, .07, d), CR, 'trim') for q in (-1, 1)]
    W.box((x, y+h-.01, z), (w-.04, .03, d-.04), '#8edce0', 'trim'); dai([(x+r.uniform(-.45, .45)*w, z+r.uniform(-.34, .34)*d, cao*r.uniform(.7, 1.1), .017, r.uniform(-.06, .08), y+h) for k in range(n)], '#2c8a54', '#b4ec74'); block and W.block(x, z, w*.52, d*.55)
khay(XR-.62, -2.62, 1.55, .10, .40, .46, TE, 34); W.table(XR+.98, -2.58, .95, .48, .55, id='ban', col='#e0b078', leg=BL, y=.1)
W.add([cyl((XR+.72, .665, -2.55), (XR+.72, .88, -2.55), .085, .095, n=14)], '#a8e4e8', 'trim', res=.55); dai([(XR+.72+a, -2.50, .24, .014, a*.6, .86) for a in (-.05, -.015, .02, .05)], '#2c8a54', '#b4ec74')
W.add([ell((XR+1.14, .70, -2.50), .10, .035, .07), ell((XR+1.26, .70, -2.46), .07, .03, .05)], '#ffd8b8', 'prop', res=.45); W.box((XR+1.12, 1.28, ZB+.04), (.52, .40, .03), CR, 'trim'); dai([(XR+.94+k*.07, ZB+.075, .30, .014, .03, 1.13) for k in range(6)], '#2c8a54', '#6cc46c')
W.hanglamp(XR-.1, 1.86, -2.1, '#ffc84a'); cone_hat(W, XR-1.30, 1.30, ZB+.05, .17)
# bể nghỉ: khung gỗ, vách sau xanh nước, đáy cát, một cọng cỏ ở giữa
BX, BZ, BY = -1.42, -1.42, .52; BWD, BHT, BDP = 1.16, .86, .54
W.box((BX, .27, BZ), (1.24, .46, .60), '#e0b078', 'wood', 'deck'); W.box((BX, .50, BZ), (1.32, .07, .68), '#b8845a', 'wood'); W.box((BX, .27, BZ+.305), (.86, .26, .02), BL, 'trim')
W.mesh([(BX-BWD/2, BY, BZ-BDP/2), (BX+BWD/2, BY, BZ-BDP/2), (BX+BWD/2, BY+BHT*.90, BZ-BDP/2), (BX-BWD/2, BY+BHT*.90, BZ-BDP/2)], [(0, 1, 2, 3)], lambda P, n: mix('#58b4cc', '#b8f0ec', ss(P[:, 1], BY, BY+BHT)), 'glow', flip_to=(0, 0, 1), bake=False)
for s in (-1, 1): W.mesh([(BX+s*BWD/2, BY, BZ-BDP/2), (BX+s*BWD/2, BY, BZ+BDP/2), (BX+s*BWD/2, BY+BHT*.90, BZ+BDP/2), (BX+s*BWD/2, BY+BHT*.90, BZ-BDP/2)], [(0, 1, 2, 3)], lambda P, n: mix('#4ea8c4', '#a4e6e8', ss(P[:, 1], BY, BY+BHT)), 'glow', flip_to=(-s, 0, 0), bake=False)
[W.box((BX+a*BWD/2, BY+BHT/2, BZ+b*BDP/2), (.055, BHT, .055), DK, 'trim') for a in (-1, 1) for b in (-1, 1)]; [W.box((BX, BY+BHT, BZ+b*BDP/2), (BWD+.06, .055, .055), DK, 'trim') for b in (-1, 1)]; [W.box((BX+a*BWD/2, BY+BHT, BZ), (.055, .055, BDP), DK, 'trim') for a in (-1, 1)]
W.box((BX, BY+BHT*.90, BZ), (BWD-.03, .02, BDP-.03), '#d8fbf6', 'trim'); W.add([ell((BX, BY+.01, BZ), BWD*.48, .07, BDP*.46)], '#fff0cc', 'stone', res=.6)
W.add([cap((BX+.12, BY, BZ+.05), (BX+.125, BY+.40, BZ+.05), .0105), cap((BX+.125, BY+.40, BZ+.05), (BX+.17, BY+.70, BZ+.05), .0105, .006)], '#3f9c5c', 'prop', res=.4); dai([(BX+a, BZ-.12+b, h, .020, .05, BY+.05) for a, b, h in ((-.44, 0, .5), (-.38, .04, .62), (-.33, -.03, .44), (.36, 0, .60), (.42, .03, .5), (.47, -.02, .64), (.31, -.04, .4))], '#2c8a54', '#a4e070'); vooc(W, BX+.40, BZ+.13, .06, '#ffc8a8', y=BY+.07)
W.block(BX, BZ, .68, .38); W.mark('be', BX, BY, BZ); W.mark('cong', BX+.12, BY+.05, BZ+.05)
W.cyl((BX-.72, .0, BZ-.12), .10, .56, CO, prof='trim', res=.5); W.ball((BX-.72, .62, BZ-.12), .10, YE, res=.4); W.add(rods([(BX-.72, .66, BZ-.12), (BX-.70, 1.48, BZ-.12), (BX-.48, 1.52, BZ-.10), (BX-.46, 1.36, BZ-.10)], .018, m=5), '#5a6c84', res=.4)   # bơm sục khí
W.mark('gia', 3.62, .0, -.60); W.clear(2.9, 4.4, -1.2, -.1)
# giàn phơi lưới có phao thủy tinh
for x in (4.55, 6.05): W.cyl((x, 0, -2.1), .045, 1.9, '#b88a5c', prof='wood', res=.4); W.block(x, -2.1, .1)
W.cyl((4.45, 1.82, -2.1), .0, .0, '#b88a5c') if 0 else W.add([cap((4.4, 1.80, -2.1), (6.2, 1.84, -2.1), .035)], '#b88a5c', 'wood', res=.4)
net(W, [[(4.55+1.5*i/9, 1.80-1.35*j/6-.10*math.sin(math.pi*i/9)*(1 if j == 0 else 1.4)*(j/6+.3), -2.08+.05*math.sin(i+j)) for i in range(10)] for j in range(7)], 1, 1, '#3f8f94') if 0 else None
V_, F_ = [], []
def soi_(a, b, w=.010): d = np.array(b)-np.array(a); u = np.array([-d[1], d[0], 0]); u = u/np.linalg.norm(u)*w; k = len(V_); V_.extend([tuple(np.array(a)-u), tuple(np.array(a)+u), tuple(np.array(b)+u), tuple(np.array(b)-u)]); F_.append((k, k+1, k+2, k+3))
G = lambda i, j: (4.58+1.44*i/9, 1.80-1.42*j/7-.16*math.sin(math.pi*i/9)*(j/7), -2.06)
for j in range(7):
    for i in range(9): (soi_(G(i, j), G(i+1, j+1)), soi_(G(i+1, j), G(i, j+1)))
W.mesh(V_, F_, '#3f8f94', 'trim', flip_to=(0, 0, 1))
for i, c in ((0, '#6cc8c0'), (2, YE), (4, CO), (6, '#6cc8c0'), (8, YE)): p = G(i+.5, 7); W.ball((p[0], p[1]-.05, p[2]), .085, c, prof='trim', res=.42)
khay(5.15, -1.15, 1.05, 0, .36, .46, TE, 24, .34); khay(-5.95, -1.35, 1.05, 0, .36, .46, BL, 24, .34)
# ngoài vịnh: khung nổi ươm cỏ, thuyền, cỏ biển lấp ló khi nước cạn
for x, z, w in ((-1.0, -5.4, 1.5), (-6.6, -5.8, 1.7), (3.2, -6.6, 1.6)):
    [W.add([cap((x-w/2, -.04, z+q), (x+w/2, -.04, z+q), .055)], YE, 'trim', res=.35) for q in (-.35, .35)]; [W.add([cap((x+q*w/2, -.04, z-.35), (x+q*w/2, -.04, z+.35), .055)], CR, 'trim', res=.35) for q in (-1, 1)]; dai([(x+r.uniform(-.44, .44)*w, z+r.uniform(-.28, .28), r.uniform(.2, .36), .022, .05, -.10) for k in range(26)], '#2a8456', '#a8e070')
for x, z, w in ((-3.6, -5.2, 1.6), (1.0, -7.6, 2.4), (-5.0, -8.6, 2.8), (-9.5, -6.8, 2.4), (5.8, -8.8, 1.8)): W.add([ell((x, -.115, z), w, .03, w*.26)], lambda P, n: mix('#2f8f78', '#5cc090', ss(nz3(P, 3), -.3, .6)), 'stone', res=.55, bake=False); dai([(x+r.uniform(-.85, .85)*w, z+r.uniform(-.16, .16)*w, r.uniform(.14, .26), .022, .07, -.10) for k in range(int(20*w))], '#2a8456', '#98d868')
fishboat(W, -7.6, -10.5, y=-.12, L=2.6, hull='#f0687c', band='#fff4dc'); fishboat(W, -.3, -9.0, y=-.12, L=2.2, hull='#3f86b8', band='#ffc84a')
for x, z, s in ((-7.3, -2.2, 1.05), (-9.0, -4.0, 1.2)): W.tree(x, z, s, 'pine')
palm(W, -6.6, -3.0, .9)
for x, z, s in ((-5.0, 1.25, 1.0), (-2.6, 1.36, .85), (.6, 1.36, .9), (3.0, 1.30, 1.0), (4.9, .35, 1.0), (-5.5, -.35, .9), (5.9, 1.0, .9)): muong(x, z, s)
for f, x, z in ((vooc, -.9, 1.18), (saobien, 1.9, 1.22), (vooc, 4.0, 1.1), (saobien, -3.7, 1.2)): f(W, x, z)
W.bunting((XR+1.75, 1.95, -1.5), (4.55, 1.86, -2.05), 8, .22, (CO, YE, '#6cc8c0', CR)) if 0 else None
# ═════════ b · thảm cỏ biển dưới nước
W.zone('b'); W.sea(-6.2, 44, sand=('#efe2bc', '#fff8e0', '#d4cc9c')); W.zone('b'); congbong(W, -5.0, col='#ffb45c')
def goco(x, z, w, h, d, c=('#2c8468', '#84cc78')): W.add([ell((x, W.h(W.x0+x, z)-.05, z), w/2, h, d/2)], lambda P, n: mix(c[0], c[1], ss(n[:, 1]+nz3(P, 3)*.35, -.1, .95)), 'stone', res=.55, bake=False)
def doi(x0, x1):   # đồi cỏ xa nhạt dần trong nước
    for zz, h, n, c in ((-5.6, .62, 9, ('#2f8a74', '#7cc88c')), (-8.6, 1.15, 8, ('#3c9488', '#88ccac')), (-13, 1.9, 8, ('#5aa8b0', '#94d0c4'))):
        for k in range(n): goco(x0+(x1-x0)*(k+r.uniform(.1, .9))/n, zz+r.uniform(-.5, .5), h*r.uniform(5, 7.5), h*r.uniform(.8, 1.15), 2.0, c)
doi(-6, 29); goco(-7.2, -5.6, 5.0, 1.25, 1.9); goco(-9.6, -7.4, 5.0, 1.1, 2.0, ('#3c9488', '#88ccac')); tham(-6, 24, -6.4, -5.0, 440, .55, '#2f8a70', '#8cd48c', .03, g=lambda x, z: .28); tham(-6, 25, -9.0, -7.8, 270, .75, '#3c9480', '#98d8a4', .045, g=lambda x, z: .55)
NX, NZ, NY = -.10, -1.50, .17   # chỗ đôi cá ngựa: gò cát giữa khoảng trống
dun(W, NX, NZ, 1.7, NY+.05, .95, '#fff6dc', '#e0d0a0'); W.block(NX, NZ, .60, .45); W.mark('co', NX, NY, NZ)
def bui(x, z, s, y=0, R=.0055): W.add([cap((x, y-.03, z), (x, y+.075*s/1.7, z), R*s), cap((x, y+.075*s/1.7, z), (x+.004*s, y+.26*s, z), R*s), cap((x+.004*s, y+.26*s, z), (x+.03*s, y+.42*s, z-.01), R*s, R*s*.55)], lambda P, n: mix('#2f8a50', '#9cdc6c', ss(P[:, 1]-y, 0, .42*s)), 'prop', res=.5)
bui(NX, NZ, 1.7, NY); dai([(NX+a, NZ-.16+b, h, .018, .05, NY-.03) for a, b, h in ((.03, 0, .34), (-.04, -.05, .28), (.09, -.08, .30))], '#2f8a50', '#9cdc6c')
BO = [(NX, NZ, 1.02, .85), (4.5, -1.0, .75, .4), (-3.6, -1.9, .8, .55), (3.0, -2.3, .85, .6)]
for c0, c1, n, h in (('#1f7a4c', '#7cd058', 520, .46), ('#2a8c58', '#a8e468', 420, .40), ('#1c7058', '#64c47c', 300, .55)): tham(-6.0, 6.4, -4.6, -.95, n, h, c0, c1, .021, BO)
for x, z, w in ((-2.6, -3.4, 3.2), (2.8, -3.8, 3.6), (.3, -4.4, 3.0), (5.6, -3.0, 2.8), (-5.2, -3.2, 2.4)): goco(x, z, w, .26, 1.5, ('#2f8a5c', '#74c070'))
for x in np.arange(-3.1, 3.9, .46): k = int(round((x+3.1)/.46)); W.ball((x, .085, -.62+.05*math.sin(x*1.9)), .075, (YE, BL, CR)[k % 3], prof='trim', res=.42)
W.add(rods([(x, .085, -.62+.05*math.sin(x*1.9)) for x in np.arange(-3.1, 3.85, .31)], .014, m=4), '#ff9a5c', res=.3)
W.sign('Đừng giẫm lên cỏ', (4.5, .74, -.95), 1.22, .32, bg=CO, edge='#b04458', post=True)
# khung ô vuông đếm cỏ của trạm, chum gốm cũ, xuồng chìm phủ cỏ
qx, qz = 3.0, -2.25; [W.add([cap((qx-.55, .10, qz+q*.36), (qx+.55, .10, qz+q*.36), .035)], CR, 'trim', res=.4) for q in (-1, 1)]; [W.add([cap((qx+q*.55, .10, qz-.36), (qx+q*.55, .10, qz+.36), .035)], CR, 'trim', res=.4) for q in (-1, 1)]; W.add([cap((qx, .10, qz-.36), (qx, .10, qz+.36), .010), cap((qx-.55, .10, qz), (qx+.55, .10, qz), .010)], CO, res=.4)
dai([(qx+a*.25+r.uniform(-.09, .09), qz+b*.17+r.uniform(-.05, .05), r.uniform(.22, .34), .018, .06, .02) for a in (-1, 1) for b in (-1, 1) for k in range(7)], '#2f8a50', '#b4ec74'); W.block(qx, qz, .6, .42)
W.add([ell((-3.55, .30, -1.95), .40, .33, .34, (0, 0, 18)), cap((-3.22, .42, -1.86), (-3.05, .48, -1.82), .20, .17)], lambda P, n: mix(mix('#b8583c', '#f0a070', ss(n[:, 1], -.4, .8)), '#7cc48c', ss(nz3(P, 6, 3), .25, .55)*ss(n[:, 1], .1, .7)), 'stone', res=.7); W.add(ring((-3.02, .49, -1.81), .165, .035, 'x', 14), '#f8c098', 'stone', res=.5); W.add([ell((-3.01, .49, -1.81), .02, .14, .14)], '#4a2c34', 'stone', res=.5); W.block(-3.5, -1.95, .55, .36)
def xuong(x, z, L, yaw=0):   # xuồng gỗ chìm, cỏ mọc bên trong
    m = 25; V1, F1 = [], []
    for k in range(m):
        u = -1+2*k/(m-1); w = .40*max(0, 1-abs(u)**2.6)**.6+.01; y = .42+.16*u*u; V1 += [(x+u*L, y, z+w), (x+u*L*.93, .06, z+w*.55), (x+u*L*.93, .06, z-w*.55), (x+u*L, y, z-w)]
    for k in range(m-1): b = 4*k; F1 += [(b, b+1, b+5, b+4), (b+2, b+3, b+7, b+6)]
    pal_ = lambda P, n: mix(mix('#3c6c94', '#7cb0c4', ss(P[:, 1], .1, .5)), '#6cb080', ss(nz3(P, 5, 3), .2, .5)*.6); W.mesh(V1, F1, pal_, 'wood', flip_to=(0, 0, 1)); W.mesh(V1, [tuple(reversed(f)) for f in F1], pal_, 'wood')
    W.add([cap(V1[4*k], V1[4*k+4], .035) for k in range(0, m-1)]+[cap(V1[4*k+3], V1[4*k+7], .035) for k in range(0, m-1)], CO, 'wood', res=.3); dai([(x+r.uniform(-.7, .7)*L, z+r.uniform(-.2, .2), r.uniform(.4, .75), .022, .1, .05) for k in range(46)], '#2a8050', '#a0dc68'); W.block(x, z, L*.95, .42)
xuong(3.9, -3.5, 1.5)
for f, x, z in ((saobien, -2.7, 1.05), (vooc, -1.4, 1.22), (saobien, 2.2, 1.18), (vooc, 3.4, .98), (vooc, .9, -1.02), (saobien, -.85, -1.08)): f(W, x, z)
for x, z in ((-4.2, 1.2), (-.2, 1.42), (1.4, 1.40), (4.6, 1.1), (6.2, .6), (-3.2, 1.40)): tham(x-.42, x+.42, z-.10, z+.10, 13, .20, '#2f8a50', '#b0e870', .018)
# ═════════ c · sân khấu đồng tiền cát, rèm lá cỏ khổng lồ
W.zone('c'); ZC = -1.75
def dongtien(x, z, R, y):   # vỏ đồng tiền cát: đĩa tròn, hoa năm cánh khắc giữa
    m, k_ = 72, 26; V_ = [(x, y+.05, z)]; F_ = []
    for j in range(1, k_+1):
        q = j/k_; h = .05*(1-q**2.2) if q < .95 else .05*(1-.95**2.2)-(q-.95)*1.1
        for i in range(m): a = PI2*i/m; V_.append((x+math.cos(a)*R*q*1.32, max(.0, y+h) if j < k_ else 0, z+math.sin(a)*R*q*.80))
    F_ = [(0, 1+(i+1) % m, 1+i) for i in range(m)]+[(1+(j-1)*m+i, 1+(j-1)*m+(i+1) % m, 1+j*m+(i+1) % m, 1+j*m+i) for j in range(1, k_) for i in range(m)]; X0 = W.x0
    def c(P, n):
        a_ = np.arctan2((P[:, 2]-z)/.8, (P[:, 0]-X0-x)/1.32); q = np.hypot((P[:, 2]-z)/.8, (P[:, 0]-X0-x)/1.32)/R; w = np.abs(np.sin(2.5*(a_+math.pi/2))); hoa = .68*(1-w**1.3); k = mix('#e8c4b0', '#fff6e6', ss(n[:, 1], .2, .95)); k = over(k, '#e06c80', ss(-np.abs(q-hoa), -.065, -.03)*ss(q, .10, .16)*.95); k = over(k, '#fff0d0', ss(hoa-q, .03, .08)*.5); return over(k, '#7cc4c4', ss(q, .84, .87)*ss(-q, -.93, -.90)*.85)
    W.mesh(V_, F_, c, 'stone', smooth_=True, flip_to=(0, 1, 0)); W.block(x, z, R*1.30, R*.80)
dongtien(0, ZC, 1.42, .13); ZS = -1.72; W.mark('stage', 0, .175, ZS); S = 5.2
W.add([cap((0, .10, ZS), (0, 1.35, ZS), .0055*S), cap((0, 1.35, ZS), (.05, 2.0, ZS-.03), .0055*S, .024), cap((.05, 2.0, ZS-.03), (.26, 2.62, ZS-.08), .024, .008)], lambda P, n: mix(mix('#2f8a50', '#9cdc6c', ss(P[:, 1], .2, 2.2)), '#d8f4a0', ss(n[:, 0], .3, .9)*.4), 'prop', res=.7)
def lakho(x, z, h, w, l, c0='#1f7a50', c1='#8cd860'):   # lá cỏ biển khổng lồ có gân
    n = 13; V_ = []
    for k in range(n): q = k/(n-1); o = l*q**1.8; ww = w*(1-.15*q)*(1 if q < .86 else math.sqrt(max(.02, 1-((q-.86)/.14)**2))); V_ += [(x+o-ww, h*q-.03, z), (x+o-ww*.33, h*q-.03, z+.035), (x+o+ww*.33, h*q-.03, z+.035), (x+o+ww, h*q-.03, z)]
    W.mesh(V_, [(4*k+j, 4*k+j+1, 4*k+j+5, 4*k+j+4) for k in range(n-1) for j in range(3)], lambda P, n_: mix(c0, c1, np.clip(P[:, 1]/h*.75+.18*np.sin(np.arange(len(P)) % 4 * 2.1), 0, 1)), 'trim', smooth_=True, flip_to=(0, 0, 1), bake=False)
for s in (-1, 1):
    for x, z, h, w, l, c in ((2.35, -2.75, 2.3, .15, .55, 0), (2.75, -2.95, 2.9, .17, .30, 1), (3.15, -2.7, 2.5, .16, .75, 2), (3.6, -3.0, 3.1, .18, .35, 0), (4.05, -2.8, 2.4, .15, .8, 1), (4.5, -3.1, 2.9, .17, .5, 2), (2.0, -3.1, 1.7, .13, .35, 1)): lakho(s*x, z, h, w, s*l*(1 if s > 0 else .6)+.12, *(('#1f7a50', '#8cd860'), ('#23847c', '#7cd4a4'), ('#2a8c4c', '#b8e868'))[c])
    W.block(s*3.3, -2.85, 1.4, .28)
BC = [(0, ZC, 2.05, 1.25), (4.15, -.85, .7, .4), (-2.9, -.55, .5, .4)]
for c0, c1, n, h in (('#1f7a4c', '#7cd058', 430, .40), ('#2a8c58', '#a8e468', 360, .34), ('#1c7058', '#64c47c', 260, .46)): tham(-6.0, 9.5, -4.6, -.95, int(n*1.08), h, c0, c1, .021, BC)
for x, z, w in ((-3.2, -3.9, 3.2), (3.0, -4.0, 3.4), (0, -4.3, 3.4), (6.0, -3.2, 2.8), (9.0, -3.6, 3.6)): goco(x, z, w, .24, 1.5, ('#2f8a5c', '#74c070'))
W.sign('Soi kỹ hãy kể', (4.15, .80, -.80), 1.15, .32, bg=BL, edge='#2c5f80', post=True); W.mark('nhom', -2.9, .0, -.45)
for f, x, z in ((saobien, -2.0, 1.2), (vooc, -.6, 1.25), (vooc, 2.5, 1.2), (saobien, 1.1, 1.3), (vooc, 3.9, 1.0)): f(W, x, z)
for x, z in ((-3.8, 1.2), (.3, 1.42), (3.2, 1.40), (5.2, .9), (-1.4, 1.42)): tham(x-.42, x+.42, z-.10, z+.10, 13, .20, '#2f8a50', '#b0e870', .018)
# ═════════ chung
W.zone('all', 0); W.orchard(n=3); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
