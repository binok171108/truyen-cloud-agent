import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch20', zones=dict(a=-12.5, b=0, c=12.5), theme='alpine', seed=20, path='stones', theme_over=dict(ground=['#74ac5c', '#94c870', '#5a9a58'], far=['#5c9c80', '#8cc090'], leaf=['#28685c', '#44906e', '#74b880', '#b8dea0'], grass=['#c8e07c', '#8cc464', '#58a45c', '#38805a'], waterCol=['#3f98a8', '#7cc8c0', '#2a7088', '#dcf6ec'], mount=['#7ca4c8', '#a4c8dc', '#dcecf2'], hill=1.3, flowers=dict(blue=.5, daisy=.5, lavender=.4))); W_init(W)
CR, BL, TE, RE, YE, GO = '#fffaf0', '#3c80a6', '#2f8478', '#e8705c', '#ffc84a', '#a8744c'
F0 = ('#1f6e58', '#a4e07c')
def over(c, col, m): m = np.clip(np.asarray(m, float), 0, 1)[:, None]; c = hexrgb(c) if isinstance(c, str) else c; k = hexrgb(col) if isinstance(col, str) else col; return c*(1-m)+k*m
# ── cây cối của suối rừng Úc
def frond(V_, F_, o, d, L, w, lift=.55, drop=.75, k=8):   # một tàu dương xỉ: sống lá cong, hai hàng lá chét
    dx, dz = math.cos(d), math.sin(d); P_ = [(o[0]+dx*L*t, o[1]+lift*L*math.sin(t*2.1)-drop*L*t*t, o[2]+dz*L*t) for t in np.linspace(0, 1, k+1)]; n0 = len(V_); V_ += P_
    for i in range(k):
        b = P_[i+1]; t = (i+.5)/k; q = w*math.sin(math.pi*min(1, .16+t*.86))**.8
        for s in (-1, 1): a = P_[i]; V_.append((b[0]-dz*q*s+(b[0]-a[0])*.4, b[1]+(b[1]-a[1])*.4-.03*q, b[2]+dx*q*s+(b[2]-a[2])*.4)); F_.append((n0+i, n0+i+1, len(V_)-1))
def fern(x, z, s=.6, y=None, n=8, c=F0, lift=.62):   # bụi dương xỉ
    y = W.h(W.x0+x, z) if y is None else y; V_, F_ = [], []; [frond(V_, F_, (x, y+.02, z), PI2*k/n+W.rs.uniform(-.2, .2), s*W.rs.uniform(.8, 1.12), .20*s, lift, .66, 7) for k in range(n)]
    W._two(V_, F_, lambda P, m: mix(c[0], c[1], ss(np.hypot(P[:, 0]-x-W.x0, P[:, 2]-z)/s+nz3(P, 6)*.25, .05, 1))); W.clear(x-.25*s, x+.25*s, z-.2*s, z+.2*s)
def dxcay(x, z, H=1.7, s=1.0, y=None, n=10, lean=.0, blk=True):   # dương xỉ thân gỗ
    y = W.h(W.x0+x, z) if y is None else y; t = (x+lean, y+H, z); W.add([cyl((x, y-.05, z), t, .125*s, .085*s, n=9)], lambda P, m: mix(mix('#5a3e3c', '#9a7058', ss(m[:, 0]*.6+m[:, 2]*.5, -.7, .7)), '#c89870', ss(np.sin(P[:, 1]*38+3*np.sin(P[:, 0]*30)), .55, .95)*.5), 'wood', res=.5, bake=False); V_, F_ = [], []
    for k in range(n): frond(V_, F_, t, PI2*k/n+W.rs.uniform(-.15, .15), s*W.rs.uniform(.85, 1.1), .19*s, .62, .80, 7)
    for k in range(4): frond(V_, F_, t, PI2*k/4+.4, .42*s, .10*s, 1.5, .1, 4)
    W._two(V_, F_, lambda P, m: mix(F0[0], F0[1], ss(np.hypot(P[:, 0]-t[0]-W.x0, P[:, 2]-z)/s+nz3(P, 5)*.25, .0, .95))); W.add([ell((t[0], t[1]+.02, z), .10*s, .09*s, .10*s)], '#7a5a3c', 'wood', res=.4, bake=False); blk and W.block(x, z, .16*s)
def vo(P, n, f=1): a = nz3(P*np.array([3.2, .9, 3.2]), 1, 3); b = nz3(P*np.array([4.4, 1.3, 4.4]), 1, 8); c = mix('#a89cac', '#f6ecdc', ss(n[:, 0]*.6+n[:, 2]*.55, -.7, .7)); c = mix(c, '#cf9874', ss(a, .20, .30)*.6); return mix(c, '#8ca4a4', ss(b, .26, .36)*.70)
def thancay(q, r, n=10, step=.3):
    C = np.array(curve([tuple(p) for p in q], 6)); t = np.linspace(0, len(q)-1, len(C)); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; m = max(3, int(L[-1]/step)); u = np.linspace(0, L[-1], m); C = np.stack([np.interp(u, L, C[:, i]) for i in range(3)], 1); R_ = np.interp(np.interp(u, L, t), range(len(r)), r); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; V_ = []; e = np.array([0, 0, 1.])
    for k in range(m): U_ = np.cross(T[k], e); U_ /= np.linalg.norm(U_); w_ = np.cross(U_, T[k]); V_ += [tuple(C[k]+(U_*math.cos(PI2*i/n)+w_*math.sin(PI2*i/n))*R_[k]) for i in range(n)]
    fix(W.mesh(V_, [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in range(m-1) for i in range(n)], vo, 'wood', smooth_=True, bake=False))
def fix(ob): bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
def cay(x, z, s=1.0, H=3.6, y=None):   # khuynh diệp thân sáng, vỏ bong, tán từng cụm
    y = W.h(W.x0+x, z) if y is None else y; k = W.rs.choice((-1, 1)); j = (x+k*.10*s, y+H*.56, z); T = [(x+k*.62*s, y+H*.82, z+.05), (x-k*.66*s, y+H*.88, z-.1), (x+k*.05*s, y+H*1.04, z)]
    thancay([(x, y-.05, z), (x+k*.03, y+H*.25, z), j, T[2]], [.19*s, .14*s, .115*s, .04*s]); [thancay([j, ((j[0]+t[0])/2, (j[1]+t[1])/2-.05, z), t], [.08*s, .06*s, .035*s], 7, .3) for t in T[:2]]
    W.add([ell((t[0]+a*s, t[1]+b*s, t[2]+c*s), q*s, q*s*.62, q*s*.8) for t in T for a, b, c, q in ((-.24, .02, .10, .36), (.28, .10, .02, .38))], lambda P, n: mix('#2f7468', '#a8d8a0', ss(n[:, 1]+nz3(P, 6)*.7, -.6, .95)), 'foliage', smooth_=180, res=.29, bake=False); W.clear(x-.25, x+.25, z-.2, z+.2); W.block(x, z, .24*s)
def cuoi(pts, c0='#8c9cac', c1='#e4e2d8', res=.5, prof='stone', bake=True): W.add([ell(p[:3], p[3], p[3]*.62, p[3]*.8, (0, (i*47) % 90, (i*13) % 18-9)) for i, p in enumerate(pts)], lambda P, n: mix(mix(c0, c1, ss(n[:, 1]*.7+n[:, 2]*.4, -.6, .7)), '#a88c80', ss(nz3(np.floor(P*5), 3.1, 4), .2, .5)*.35), prof, smooth_=180, res=res, bake=bake)
def vien(pts, r=(.07, .19), j=.07, res=.2, sd=5):   # dải cuội to nhỏ xen kẽ
    q = np.random.RandomState(sd); L = []
    for x, y, z in pts:
        a = q.uniform(*r)*(1.25 if q.random() < .3 else .85); L.append((x+q.uniform(-j, j), y, z+q.uniform(-j, j), a))
        if q.random() < .55: L.append((x+q.uniform(-.14, .14), y-.01, z+q.uniform(-.05, .16), a*.45))
    cuoi(L, res=res, bake=False)
def thac2(x, z, w, h, q, n):   # vách đá thấp với dải thác trắng ở giữa
    vach(W, x, z, w, h, .9, '#b4ccc0', '#7cc07c', n, block=False); y = W.h(W.x0+x, z)
    for k in range(7): a = x-q*.42+q*.84*k/6; W.mesh([(a-.07*q, y+h*.98, z+.30), (a+.07*q, y+h*.98, z+.30), (a+.08*q, y+.02, z+.72), (a-.08*q, y+.02, z+.72)], [(0, 1, 2, 3)], ('#ffffff', '#c4ecf6', '#94d4ec')[k % 3], 'trim', flip_to=(0, 0, 1), bake=False)
    W.add([ell((x+e*q*.25, y+.04, z+.8), .20, .09, .12) for e in (-1.6, -.6, .5, 1.5)], '#ffffff', res=.3, bake=False)
def sdc(x, y, pts):   # khoảng cách tới đường hầm
    d = np.full(len(x), 9.)
    for (ax, ay, ar), (bx, by, br) in zip(pts[:-1], pts[1:]): ux, uy = bx-ax, by-ay; t = np.clip(((x-ax)*ux+(y-ay)*uy)/(ux*ux+uy*uy), 0, 1); d = np.minimum(d, np.hypot(x-ax-t*ux, y-ay-t*uy)-(ar+(br-ar)*t))
    return d
def matcat(x0, x1, nx, y0, top, ny, zf, sd, D, z1=None, toi=('#8a5a44', '#dcae80')):   # mặt đất cắt đứng, có hang lõm vào
    xs = np.linspace(x0, x1, nx+1); X = np.repeat(xs[None], ny+1, 0).ravel(); T_ = np.array([top(q) for q in xs]); Y = (y0+(T_[None]-y0)*(np.linspace(0, 1, ny+1)[:, None])).ravel(); d = sd(X, Y); Z = zf-D*np.asarray(ss(-d, -.012, .035)); V_ = [tuple(map(float, p)) for p in zip(X, Y, Z)]; F_ = [(v*(nx+1)+u, v*(nx+1)+u+1, (v+1)*(nx+1)+u+1, (v+1)*(nx+1)+u) for v in range(ny) for u in range(nx)]
    def col(P, n):
        x, y = P[:, 0]-W.x0, P[:, 1]; w = .05*np.sin(x*5)+.05*nz3(P*np.array([1, 0, 0]), 3); tt = np.array([top(q) for q in x])-y; c = mix('#a87858', '#d8a878', ss(nz3(P*np.array([.5, 2.4, 0]), 3), -.4, .5)); c = mix(c, '#7c5648', ss(-tt-w, -.36, -.28)); c = mix(c, '#b8a89c', ss(-y+w, -.42, -.34)*(y0 < .3)); c = over(c, '#f0dcc0', ss(nz3(P*np.array([1, 1.4, 0]), 6.5, 7), .42, .50)*.75); c = over(c, '#74b45c', ss(-tt-w*.6, -.13, -.09))
        i = -sd(x, y); return over(over(c, '#b98a64', ss(i, -.09, -.05)), mix('#9c6a50', '#c89470', ss(n[:, 1]+.4*nz3(P, 7), -.3, .9)), ss(i, .02, .05))
    fd = [float(-sd(np.array([np.mean([V_[i][0] for i in f])]), np.array([np.mean([V_[i][1] for i in f])]))[0]) for f in F_]; W.mesh(V_, [f for f, q in zip(F_, fd) if q <= -.05], col, 'stone', flip_to=(0, 0, 1), smooth_=True)
    def trong(P, n): x, y = P[:, 0]-W.x0, P[:, 1]; i = -sd(x, y); c = mix(*toi, ss(.6*nz3(P*np.array([1, 2.2, 1]), 5, 3)+n[:, 1]*1.1+(P[:, 1]-y0)*.1, -.4, 1.0)); c = mix(c, '#4c3028', ss(i, -.004, .012)*ss(-i, -.10, -.03)*.75); return mix(c, '#b98a64', ss(-i, .0, .012))
    W.mesh(V_, [f for f, q in zip(F_, fd) if q > -.05], trong, 'glow', flip_to=(0, 0, 1), smooth_=True, bake=False)
    if z1 is not None:
        for u, s in ((0, -1), (nx, 1)): c_ = [V_[v*(nx+1)+u] for v in range(ny+1)]; q = len(c_); W.mesh(c_+[(p[0], p[1], z1) for p in c_], [(k, k+1, q+k+1, q+k) for k in range(q-1)], lambda P, n: mix('#8a604c', '#c08c68', ss(nz3(P*np.array([1, 2.4, 1]), 3), -.4, .5)), 'stone', flip_to=(s, 0, 0))
    return lambda q: top(q)
def nuoc(x0, x1, y0, y1, z, nx=30, ny=9, c=('#2f8aa8', '#94e0e4'), z_=None, wave=0, k=1.0):   # vách nước có ánh sáng loang
    Zf = z_ or (lambda x: z); tp = lambda x: y1+wave*(math.sin(x*2.3+.6)*.6+math.sin(x*4.7)*.4); V_ = [(x, y0+(tp(x)-y0)*v/ny, Zf(x)) for v in range(ny+1) for x in np.linspace(x0, x1, nx+1)]
    W.mesh(V_, [(v*(nx+1)+u, v*(nx+1)+u+1, (v+1)*(nx+1)+u+1, (v+1)*(nx+1)+u) for v in range(ny) for u in range(nx)], lambda P, n: mix(mix(c[0], c[1], ss(P[:, 1]+nz3(P, 2.6, 3)*.14, y0, y1)), '#e4fcff', ss(-np.abs(nz3(P, 3.8, 4)), -.10, -.01)*.45*k*ss(P[:, 1], y0+.1, y1)), 'glow', flip_to=(0, 0, 1), bake=False, smooth_=True); return tp
def soi(x0, x1, z0, z1, y, n=60, r=(.04, .085), sd=1):   # đáy sỏi
    q = np.random.RandomState(sd); W.mesh([(x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0)], [(0, 1, 2, 3)], '#a89c8c', 'stone', flip_to=(0, 1, 0)); cuoi([(q.uniform(x0, x1), y, q.uniform(z0, z1), q.uniform(*r)) for _ in range(n)], res=.12, bake=False)
# ── nước: vũng lặng trước nhà, rồi suối chạy dài phía sau
W.zone('all', 0); W.water(-60, 60, -7.4, -5.2, y=-.10, shore=.8)
W.zone('a'); W.water(.62, 1.72, -6, -1.25, y=-.10, shore=.55); W.water(-4.0, 6.0, -6, -3.9, y=-.10, shore=.6)
# ── a · Nhà Dương Xỉ: nhà lưới mái vòm, bàn xếp thẻ
HX, R_, ZF, ZB = -1.35, 1.36, -1.42, -3.05
vom = lambda r, z, y0=1.02, n=15: [(HX-r, .08, z)]+[(HX+r*math.cos(t), y0+r*.96*math.sin(t), z) for t in np.linspace(math.pi, 0, n)]+[(HX+r, .08, z)]
W.box((HX, .045, (ZF+ZB)/2), (2*R_+.3, .09, ZF-ZB+.3), '#ffffff', 'wood', 'deck'); W.deck(HX-R_-.1, HX+R_+.1, ZB, ZF+.12, .09)
for z in (ZF, -2.25, ZB): W.add(rods(vom(R_, z), .055 if z == ZF else .035, m=6), CR if z == ZF else TE, 'wood', res=.5)
for t in np.linspace(.06, math.pi-.06, 15): W.box((HX+(R_+.03)*math.cos(t), 1.02+(R_+.03)*.96*math.sin(t), (ZF+ZB)/2+.03), (.030, .205, ZF-ZB+.30), ('#fff4dc', '#8cccb8')[int(round(t*5)) % 2], 'wood', rot=(0, 0, -math.degrees(t)))   # nan mái che nắng
for s in (-1, 1): W.box((HX+s*R_, .38, (ZF+ZB)/2), (.05, .60, ZF-ZB), TE, 'wood')
V_ = vom(R_-.02, ZB+.02, n=21); W.mesh(V_+[(HX, .08, ZB+.02)], [(k, k+1, len(V_)) for k in range(len(V_)-1)], lambda P, n: mix('#8cc8cc', '#e0f6ee', ss(P[:, 1], .5, 2.2)), 'trim', flip_to=(0, 0, 1)); W.box((HX, .42, ZB+.06), (2*R_-.06, .68, .05), '#4a9c90', 'wood', 'clapboard'); [W.box((HX+q, 1.45, ZB+.06), (.035, 1.5 if abs(q) < .5 else 1.0, .03), CR, 'trim') for q in (-.82, -.28, .28, .82)]; W.box((HX, 1.32, ZB+.06), (2*R_-.1, .04, .03), CR, 'trim')
W.sign('Nhà Dương Xỉ', (HX, 2.40, ZF+.10), 1.55, .36, bg=TE, edge='#1f5c54')
for x, z, y in ((HX-.95, -1.9, 1.62), (HX+.95, -1.9, 1.62), (HX-.45, -2.6, 1.75), (HX+.45, -2.6, 1.75)): W.add([rod((x, y, z), (x, y+.42, z), .008, m=3)], '#7a6a5a', res=.3); W.add([ell((x, y, z), .12, .09, .12)], GO, 'trim', res=.4); fern(x, z, .34, y=y+.04, n=8, lift=.45)
for s in (-1, 1): W.shelf(HX+s*1.02, ZB+.22, .52, .95, .26, 3, col='#d8a468', fill='boxes', y=.09)
# bàn và bảng hai cột
BX, BZ = HX, -2.05; W.table(BX, -1.86, 1.62, .62, .56, id='ban', col='#e4b47c', leg=TE, y=.09); W.block(BX, -1.86, .86, .36)
for s, c, t in ((-1, '#3c80a6', 'CHIM'), (1, '#e07a58', 'THÚ')):
    W.box((BX+s*.37, 1.00, BZ), (.70, .68, .05), c, 'trim'); W.box((BX+s*.37, 1.00, BZ+.02), (.60, .58, .03), '#fff2d8', 'trim'); W.sign(t, (BX+s*.37, 1.44, BZ+.03), .56, .20, bg=c, edge=mix_hex(c, '#30304c', .35)); W.box((BX+s*.37, .795, BZ+.10), (.66, .03, .13), '#c89060', 'wood')
W.box((BX, .675, -1.70), (1.0, .03, .10), '#c89060', 'wood'); W.box((BX, .70, -1.655), (1.0, .05, .015), '#c89060', 'wood'); openbook(W, BX+.62, .66, -1.75, .62)
W.mark('gia', -3.62, .012, -.62); W.clear(-4.3, -2.9, -1.2, -.1)
xetin(W, 3.82, -1.25, flip=1)
vien([(.44, .0, z) for z in np.arange(-3.7, -1.2, .30)]+[(1.92, .0, z) for z in np.arange(-3.7, -1.2, .32)]+[(x, .0, -1.12) for x in np.arange(.50, 1.95, .24)], sd=2); W.block(1.2, -1.15, .75, .12)
thac2(1.45, -7.9, 9.5, 2.9, 1.5, 11)
dxcay(-4.45, -2.2, 1.75, 1.1, lean=.12); dxcay(.62, -4.0, 1.5, 1.0); dxcay(4.95, -2.5, 1.9, 1.15, lean=-.1); cay(-5.4, -3.1, 1.15, 3.9); cay(5.9, -3.4, 1.15, 3.9); fern(.32, -1.62, .46); fern(2.1, -2.35, .5); fern(-3.25, -1.75, .5); fern(4.75, -.75, .5); khuc(W, -5.1, -.95, 1.0, .13, -8)
W.lamp(.40, -.98, 1.45, BL); [W.add([ell((x, y, z), w, .10, .3)], '#f4faf8', 'clear', smooth_=180, res=.5, bake=False) for x, y, z, w in ((1.0, .30, -4.9, 1.5), (2.9, .22, -5.3, 1.6), (-2.9, .34, -5.0, 1.4))]; W.add([ell((1.30, -.06, -3.15), .26, .10, .18)], '#8c9cac', 'stone', res=.6); W.add([ell((1.30, .09, -3.15), .13, .065, .10), ell((1.44, .12, -3.13), .045, .035, .035)], lambda P, n: mix('#5c7848', '#a8bc6c', ss(n[:, 1]+nz3(P, 20)*.4, -.3, .9)), 'trim', res=.4)   # rùa nước ngọt phơi mình đằng xa
# ── b · suối cắt đứng: nước trong, đáy sỏi, bờ đất có hang
W.zone('b'); X0, X1, YB, YW, F_Z, B_Z, WZ = -2.75, .98, .34, 1.10, -1.20, -2.35, -1.72
nuoc(X0, X1, YB, YW, B_Z, 32, 9); soi(X0, X1, B_Z, F_Z+.02, YB, 44, sd=4); W.mesh([(X0+(X1-X0)*u/30, YB+.006, F_Z+(B_Z-F_Z)*v/6) for v in range(7) for u in range(31)], [(v*31+u, v*31+u+1, (v+1)*31+u+1, (v+1)*31+u) for v in range(6) for u in range(30)], lambda P, n: mix(mix('#dccda4', '#b8c4a4', ss(nz3(P, 2.6, 3), -.4, .5)), '#fffbe0', ss(-np.abs(nz3(P, 4.6, 6)), -.10, -.01)*.7), 'glow', flip_to=(0, 1, 0), bake=False, smooth_=True)
W.mesh([(X0+(X1-X0)*u/30, YW+.012*math.sin(u*1.3+v*1.7), WZ+(B_Z-WZ)*v/5) for v in range(6) for u in range(31)], [(v*31+u, v*31+u+1, (v+1)*31+u+1, (v+1)*31+u) for v in range(5) for u in range(30)], lambda P, n: mix(mix('#5cbccc', '#b0ece8', ss(nz3(P*np.array([1, 1, 2.4]), 2.6, 3), -.5, .5)), '#ffffff', ss(-np.abs(nz3(P*np.array([1, 1, 2.2]), 3.4, 8)), -.07, -.01)*.7), 'glow', flip_to=(0, 1, 0), bake=False, smooth_=True); W.add(rods([(X0+.10+(X1-X0-.14)*u/36, YW+.014*math.sin(u*1.2), WZ) for u in range(37)], .012, m=4), '#f4ffff', 'glow', res=.3, bake=False)
W.box(((X0+X1)/2, .13, F_Z-.02), (X1-X0+.1, .36, .10), '#9c8c84', 'stone'); vien([(x, y, F_Z+.03) for y, d in ((.06, 0), (.22, .13)) for x in np.arange(X0+d, X1, .25)], (.10, .19), .05, .2, 7)
W.clay([([ell((-3.10, .35, -1.65), .42, .62, .62), ell((-3.02, .95, -1.85), .40, .46, .52), ell((-3.45, .22, -1.35), .36, .36, .36)], lambda P, n: mix(mix('#7c8c9c', '#dcdcd4', ss(n[:, 1]+nz3(P, 4)*.4, -.5, .6)), '#7cb460', ss(n[:, 1]+nz3(P, 3, 5)*.5, .75, 1.05)))], (0, 0, 0), voxel=.055, tris=800, clay_amp=.02, prof='stone')
HAM = [(.80, 1.27, .135), (1.25, 1.31, .15), (1.70, 1.38, .16), (2.05, 1.38, .20)]; sdB = lambda x, y: np.maximum(np.minimum(sdc(x, y, HAM), (np.hypot((x-2.42)/.50, (y-1.40)/.25)-1)*.25), 1.135-y)
tb = lambda x: 1.86+.05*math.sin(x*3.1)+.03*math.sin(x*7)-.9*float(ss(x, 2.95, 3.45))**2; matcat(X1, 3.42, 46, .0, tb, 32, F_Z, sdB, .52, B_Z, ('#5c3a30', '#a87450'))
W.mesh([(X1+(3.42-X1)*u/12, tb(X1+(3.42-X1)*u/12), F_Z+(-3.3-F_Z)*v/2) for v in range(3) for u in range(13)], [(v*13+u, v*13+u+1, (v+1)*13+u+1, (v+1)*13+u) for v in range(2) for u in range(12)], '#7cb860', 'stone', flip_to=(0, 1, 0), smooth_=True)
W.add([ell((2.42+a*.36, 1.155+.02*abs(math.sin(k*2.1)), F_Z-.12-.30*((k*37) % 10)/10), .13, .022, .05, ((k*31) % 40-20, k*53, (k*17) % 30-15)) for k, a in enumerate(np.linspace(-1, 1, 11))], lambda P, n: mix('#6c8c3c', '#d0c06c', ss(nz3(P, 9), -.4, .5)), 'foliage', smooth_=180, res=.32, bake=False)
for x, L in ((1.25, .42), (1.62, .30), (2.9, .5), (3.12, .36)): W.add([rod((x, tb(x)-.06, F_Z+.02), (x+.05, tb(x)-L*.6, F_Z+.035), .022, .014, m=5), rod((x+.05, tb(x)-L*.6, F_Z+.035), (x-.03, tb(x)-L, F_Z+.03), .014, .005, m=5)], '#e0b488', 'wood', res=.4)
W.add([ell((x, tb(x)+.0, F_Z+.02), .13, .055, .06) for x in np.arange(X1+.1, 3.35, .21)], lambda P, n: mix('#4c9c54', '#b4e070', ss(n[:, 1], -.2, .9)), 'foliage', smooth_=180, res=.32)
W.block((X0+X1)/2, -1.75, (X1-X0)/2, .56); W.block(2.2, -2.2, 1.25, 1.0); W.block(-3.15, -1.65, .55, .55)
# bờ sau và ghềnh nước
W.box(((X0+X1)/2, .62, -3.10), (X1-X0+.4, 1.24, 1.0), '#8a7468', 'stone'); W.mesh([(X0-.2, 1.245, -2.37), (X1+.2, 1.245, -2.37), (X1+.2, 1.245, -3.53), (X0-.2, 1.245, -3.53)], [(0, 1, 2, 3)], '#84c068', 'stone', flip_to=(0, 1, 0)); W.box(((X0+X1)/2, 1.17, -2.50), (X1-X0+.3, .15, .24), '#8a7468', 'stone'); vien([(x, 1.17, -2.42) for x in np.arange(X0+.1, X1, .30)], (.08, .19), .05, .2, 11)
fern(-2.35, -2.75, .52, y=1.25); fern(.55, -2.72, .56, y=1.25); fern(1.5, -1.75, .46, y=1.88); fern(2.85, -1.72, .5, y=1.88); dxcay(2.3, -2.6, .75, .85, y=1.86, blk=False); dxcay(-1.55, -3.2, .85, .8, y=1.25, blk=False); fern(-3.1, -1.75, .42, y=1.36)
thac2(-.35, -5.2, 3.6, 2.7, 1.3, 6)
[(W.cyl((float(a), -.02, -.62), .034, .50, '#a8744c', prof='trim', res=.35), W.block(float(a), -.62, .05)) for a in np.linspace(-4.3, 4.3, 8)]; W.add(rods([(-4.3+8.6*t, .44-.09*abs(math.sin(t*7*math.pi)), -.62) for t in np.linspace(0, 1, 29)], .014, m=4), '#fff0c8', res=.3); W.sign('Ngồi im,\nnói khẽ', (-3.95, .98, -.80), .92, .50, bg='#fff4dc', fg='#2f6c64', edge='#58a898', post=True); cay(-5.3, -2.9, 1.2, 3.9); cay(5.1, -2.6, 1.2, 3.9); dxcay(-4.35, -2.7, 1.8, 1.1); dxcay(4.25, -3.2, 2.0, 1.1); fern(3.95, -1.15, .5); fern(-4.75, -1.2, .5); dacum(W, 4.75, -1.25, .42, '#c4d0cc'); W.crate(-5.2, -.35, .36)
# ── c · đáy suối khổng lồ và ổ lá trong hang
W.zone('c'); CX = -.95
W.add([ell((CX+math.cos(a)*1.72, .10, -1.78+math.sin(a)*.80), .26+.10*math.sin(a*7), .17+.06*math.sin(a*5+1), .24, (0, -math.degrees(a), 0)) for a in np.linspace(0, PI2, 23)[:-1]+.05*np.sin(np.arange(22)*2.3)], lambda P, n: mix(mix('#7c8ca4', '#e0e0d8', ss(n[:, 1]*.7+n[:, 2]*.4, -.6, .7)), '#a88c80', ss(nz3(np.floor(P*2.2), 3, 4), .2, .5)*.4), 'stone', smooth_=180, res=.32, bake=False)
W.add([cyl((CX, .02, -1.78), (CX, .20, -1.78), 1, n=32)], '#c8b89c', 'stone', res=.9) if 0 else W.mesh([(CX+math.cos(a)*1.66, .22, -1.78+math.sin(a)*.76) for a in np.linspace(0, PI2, 29)[:-1]], [tuple(range(28))], '#b8a894', 'stone', flip_to=(0, 1, 0))
rr = np.random.RandomState(9); cuoi([(CX+math.cos(a)*k*1.55, .225, -1.78+math.sin(a)*k*.68, rr.uniform(.05, .10)) for a, k in ((rr.uniform(0, PI2), rr.uniform(0, 1)**.5) for _ in range(46))], res=.12, bake=False); W.block(CX, -1.78, 1.86, .95); W.mark('be', CX, .24, -1.78)
zc = lambda x: -2.62-.30*(1-((x-CX)/2.0)**2)+.30; tp = nuoc(CX-1.95, CX+1.95, .10, 2.22, 0, 36, 12, ('#1f6c98', '#8ce0e0'), zc, .11, 1.0); W.add(rods([(x, tp(x), zc(x)) for x in np.linspace(CX-1.95, CX+1.95, 30)], .045, m=6), '#f0ffff', 'glow', res=.4, bake=False); [W.add([ball((CX+a, tp(CX+a)+.07, zc(CX+a)), .055)], '#ffffff', 'glow', res=.4, bake=False) for a in (-1.7, -1.1, -.35, .45, 1.2, 1.75)]
for s in (-1, 1): cobien(W, CX+s*1.62, -2.30, .75, 14, ('#1f7c68', '#8cd878'), .22)
NX, NY = 2.42, .98; tn = lambda x: .06+1.98*max(0, 1-((x-NX)/1.30)**2)**.5; sdN = lambda x, y: np.maximum((np.hypot((x-NX)/.96, (y-NY)/.62)-1)*.62, .56-y)
matcat(NX-1.29, NX+1.29, 36, .0, tn, 28, -1.32, sdN, .86); W.add([ell((NX, .05, -2.72), 1.30, 1.93, .50)], '#7cb860', 'stone', res=.6); W.block(NX, -1.85, 1.24, .60)
W.add([ell((x, tn(x), -1.42), .15, .075, .16) for x in NX+1.24*np.cos(np.linspace(.12, math.pi-.12, 17))], lambda P, n: mix('#4c9c54', '#b4e070', ss(n[:, 1], -.2, .9)), 'foliage', smooth_=180, res=.32); rr = np.random.RandomState(3)
W.add([ell((NX+rr.uniform(-.74, .74), .575+.03*rr.random(), -1.42-.62*rr.random()), .19, .026, .075, (rr.uniform(-16, 16), rr.uniform(0, 180), rr.uniform(-12, 12))) for _ in range(24)], lambda P, n: mix('#5c8c44', '#dcc874', ss(nz3(np.floor(P*7), 2, 4), -.4, .5)), 'foliage', smooth_=180, res=.22, bake=False)
vm = [(NX+.98*math.cos(t), NY+.64*math.sin(t)) for t in np.linspace(-.72, math.pi+.72, 27)]; vm = [(x, max(.545, y)) for x, y in vm]+[(x, .545) for x in np.linspace(NX-.72, NX+.72, 13)]
W.add([ell((x, y, -1.33), .075+.02*math.sin(k*2.3), .042+.012*math.sin(k*3.7), .06, (0, 0, (k*41) % 60-30)) for k, (x, y) in enumerate(vm)], lambda P, n: mix('#8a5c44', '#d0a078', ss(n[:, 1]+nz3(P, 9)*.4, -.5, .8)), 'stone', smooth_=180, res=.26, bake=False)   # mép hang
W.sign('Ổ lá trong hang', (NX, 1.80, -1.24), 1.16, .24, bg=TE, edge='#1f5c54'); W.mark('nhom', -3.55, .0, -.50); W.mark('o', NX, .62, -1.72)
fern(NX+.55, -2.0, .5, y=1.75); fern(NX-.45, -2.0, .46, y=1.85); dxcay(-3.55, -2.5, 1.75, 1.1); dxcay(4.35, -2.7, 1.9, 1.15); dxcay(.92, -3.6, 2.1, 1.0); cay(-5.2, -3.0, 1.2, 3.9); cay(5.7, -3.3, 1.2, 3.9); fern(-4.4, -1.1, .55); fern(4.15, -1.0, .52); dacum(W, -4.75, -1.9, .45, '#c4d0cc'); W.lamp(-2.98, -.92, 1.5, BL) if 0 else None
# ── chung: màn sương xa, rừng, núi
W.zone('all', 0)
for x in (-18.9, -6.4, 6.3, 18.6): dxcay(x, -3.4, 1.9, 1.15)
for x in (-6.3, 6.1): cuoi([(x+a, .06, z, r) for a, z, r in ((-.4, -1.1, .3), (.1, -1.35, .4), (.5, -.95, .22))], res=.5); W.block(x, -1.2, .75, .35); fern(x+.75, -1.6, .55)
for x, z, w in ((-15, -10.5, 4.2), (-9.5, -11.5, 3.6), (-2.5, -10.5, 4.4), (3.8, -11.5, 3.8), (9.8, -10.8, 4.2), (15.5, -11.2, 4)): W.add([ell((x, .75, z), w, .34, .8), ell((x+1.4, 1.05, z-.3), w*.6, .26, .7)], lambda P, n: mix('#b8d8d0', '#dcece2', ss(n[:, 1], -.4, .9)), 'distant', smooth_=180, res=.3, bake=False)
forest_dry(W, .5); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
