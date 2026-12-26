import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
HO = dict(ground=['#a4b45a', '#c2cc70', '#889e4c'], far=['#a8b46c', '#ccc684'], hill=.35, leaf=['#5c6a8c', '#c08456', '#f0b058', '#fbdc84'], grass=['#f2e4a0', '#cfd06c', '#93ac54', '#64864a'], density=.8, flowers=dict(butter=.5, daisy=.6), mount=['#8cacd4', '#b4c8e4', '#e8eef8'], edge='#cfc88c', waterCol=['#5cacd4', '#92cce4', '#3f8cbc', '#e6f6fa'])
W = World('/home/user/book/ch15', zones=dict(a=-12.5, b=0, c=12.5), theme='autumn', seed=15, path='board', theme_over=HO); W_init(W)
CR, BL, TE, RE, YE, GO = '#fff6e2', '#3c80a6', '#3a8a94', '#e0604c', '#ffc84a', '#9a6c50'
WY = -.10
W.zone('all', 0); W.water(-70, 70, -34, -5.4, y=WY, shore=1.1)
def lau(x, z, s=1.0, n=9, y=None, sp=.42):   # khóm lau: lá xanh vàng, bông trắng ngà rủ một bên
    y = W.h(W.x0+x, z) if y is None else y; r = W.rs; blades(W, x, z, int(n*1.5), .95*s, sp*s, '#7c9c4c', '#e4d88c', .018*s, .40, y=y); V_, F_ = [], []; Q = []
    for k in range(n):
        a, b, H = x+r.uniform(-sp, sp)*s, z+r.uniform(-.18, .18)*s, r.uniform(1.15, 1.6)*s; l = r.uniform(.05, .22)*s; q = len(V_); V_ += [(a-.010, y, b), (a+.010, y, b), (a+l+.006, y+H, b), (a+l-.006, y+H, b)]; F_ += [(q, q+1, q+2, q+3)]; Q.append((a+l, y+H, b))
    W._two(V_, F_, '#c8b878')
    W.add([ell((p[0]+.06*s, p[1]+.11*s, p[2]), .058*s, .21*s, .045*s, (0, 0, -26)) for p in Q], lambda P, m: mix('#e0c8b0', '#fffaf0', ss(m[:, 1]+nz3(P, 14)*.7, -.7, .5)), 'foliage', res=.20, bake=False)
    if z > -3: W.clear(x-.3*s, x+.3*s, z-.15, z+.15)
def bai(x, z, w, d, h=.14, col='#b8b468'):   # bãi cỏ thấp nhô giữa hồ
    W.add([ell((x, WY-.02, z), w, h+.02, d)], lambda P, m: mix(mix('#a08c70', '#c0ac80', ss(P[:, 1], WY, WY+.05)), col, ss(P[:, 1]+nz3(P, 3)*.03, WY+.05, WY+.10)), 'stone', res=.5, bake=False)
def seu(x, z, s=1.0, f=1, y=None, an=False):   # sếu trắng đứng xa: mặt đỏ, chóp cánh đen
    y = WY-.03 if y is None else y; q = lambda a, b, c=0: (x+f*a*s, y+b*s, z+c*s)
    W.add([ell(q(0, .62), .20*s, .115*s, .10*s, (0, 0, f*-12))], '#ffffff', 'trim', res=.5, bake=False); W.add([ell(q(-.20, .58), .10*s, .06*s, .07*s, (0, 0, f*28))], '#4a4654', res=.4, bake=False)
    nk = [q(.15, .68), q(.26, .82), q(.22, .98), q(.27, 1.12)] if not an else [q(.15, .64), q(.32, .60), q(.42, .40), q(.46, .20)]
    W.add([cap(nk[i], nk[i+1], (.040-.006*i)*s, (.034-.005*i)*s) for i in range(3)] + [ell(nk[3], .05*s, .042*s, .038*s)], '#ffffff', 'trim', res=.4, bake=False); e = (nk[3][0]+f*(.17 if not an else .07)*s, nk[3][1]-(.02 if not an else .15)*s, z); m = tuple((np.array(nk[3])*.7+np.array(e)*.3)); W.add([ell(m, .028*s, .024*s, .034*s)], '#e0483c', res=.4, bake=False); W.add([rod(nk[3], e, .014*s, .005*s)], '#c89a6c', res=.3, bake=False)
    W.add([rod(q(a, .55), q(a+.03, .0), .011*s) for a in (-.02, .05)], '#e07a6c', res=.3, bake=False)
def thiennga(x, z, s=1.0, f=1):
    q = lambda a, b: (x+f*a*s, WY+b*s, z); N = [q(.20, .12), q(.30, .28), q(.24, .44), q(.29, .56)]
    W.add([ell(q(0, .10), .30*s, .14*s, .16*s), ell(q(-.22, .17), .16*s, .09*s, .10*s, (0, 0, f*-24))] + [cap(N[i], N[i+1], (.052-.006*i)*s, (.046-.006*i)*s) for i in range(3)] + [ell(N[3], .055*s, .045*s, .045*s)], '#ffffff', 'trim', res=.45, bake=False); W.add([cap(q(.33, .55), q(.42, .52), .022*s, .012*s)], '#ffb43c', res=.4, bake=False)
def vit(x, z, c='#4a8a7c', f=1): W.add([ell((x, WY+.05, z), .13, .065, .075)], '#b8a08c', res=.45, bake=False); W.add([ball((x+f*.12, WY+.14, z), .048)], c, res=.4, bake=False); W.add([cap((x+f*.155, WY+.135, z), (x+f*.20, WY+.13, z), .014, .012)], '#ffc84a', res=.35, bake=False)
def cot(x, z, h, col='#c8a468', r=.035, y=None): W.cyl((x, (W.h(W.x0+x, z) if y is None else y)-.03, z), r, h, col, prof='wood', res=.35)
def dai(x, y, z, L=1.1, c='#f0785c', c2='#ffd85a', w=.10, f=1, ph=0.0):   # dải lụa bay theo gió
    n = 14; P_ = [(x+f*L*t, y+.10*math.sin(t*7+ph)*t-.12*t*t, z+.06*math.sin(t*5+ph)) for t in np.linspace(0, 1, n)]; V_ = []
    for k, p in enumerate(P_): ww = w*(1-.45*k/(n-1)); V_ += [(p[0], p[1]+ww/2, p[2]), (p[0], p[1]-ww/2, p[2])]
    F_ = [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(n-1)]; W.mesh(V_, F_, lambda P, m: mix(c, c2, ss(f*(P[:, 0]-W.x0*0-(W.x0+x)), L*.2, L)), 'trim', bake=False, smooth_=True); W.mesh(V_, [tuple(reversed(q)) for q in F_], c, 'trim', bake=False, smooth_=True)
def chongchong(x, y, z, r=.2, cs=(RE, YE, BL, '#fffaf0')):   # chong chóng giấy bốn cánh
    for k in range(4): a = k*math.pi/2+.4; W.mesh([(x, y, z+.03), (x+r*math.cos(a), y+r*math.sin(a), z+.01), (x+r*.98*math.cos(a+.75), y+r*.98*math.sin(a+.75), z+.05)], [(0, 1, 2)], cs[k], 'trim', flip_to=(0, 0, 1), bake=False)
    W.ball((x, y, z+.05), .03, YE, res=.3)
# ── a · chòi đếm chim lúc sớm mai
W.zone('a')
xetin(W, -3.25, -1.20)
X, Z0_, ZB = 1.02, -1.62, -3.05; FW = 3.7
W.box((X, .10, (Z0_+ZB)/2), (FW+.2, .20, Z0_-ZB+.2), '#d8a874', 'wood', 'deck'); W.block(X, (Z0_+ZB)/2, FW/2+.12, .80); W.clear(X-2.1, X+2.1, ZB-.2, Z0_+.4)
W.box((X, .20+.62, ZB), (FW, 1.75, .07), '#4a7c94', 'architecture', 'planks')   # vách sau xanh đậm, nhìn qua khe
W.box((X, .46, Z0_), (FW, .56, .08), '#e8c888', 'architecture', 'bamboo'); W.box((X, 1.52, Z0_), (FW, .30, .08), '#e8c888', 'architecture', 'bamboo')
[W.box((X+q*(FW/3), 1.05, Z0_), (.16, .66, .10), BL, 'trim') for q in (-1.5, -.5, .5, 1.5)]
for y in (.76, 1.35): W.box((X, y, Z0_+.05), (FW+.1, .07, .09), BL, 'trim')
for q in (-1, 0, 1): W.box((X+q*FW/3, 1.53, Z0_+.24), (1.0, .05, .44), ('#4a94a8', BL, '#4a94a8')[q+1], 'trim', rot=(22, 0, 0))   # cánh cửa chống lên
for s in (-1, 1): W.box((X+s*FW/2, .92, (Z0_+ZB)/2), (.08, 1.5, Z0_-ZB), '#dcb878', 'architecture', 'bamboo')
W.add([extr([(-1.15, 0), (1.15, 0), (.10, .74), (-.10, .74)], FW+.7)], '#ffffff', 'roof', 'thatch', at=(X, 1.64, (Z0_+ZB)/2), yaw=90, res=.7)
W.cyl((X-FW/2-.36, 2.38, (Z0_+ZB)/2), .01, .01, YE, res=.3); W.add([cap((X-FW/2-.34, 2.38, (Z0_+ZB)/2), (X+FW/2+.34, 2.38, (Z0_+ZB)/2), .075)], '#c09458', 'wood', res=.5)
W.sign('Chòi Đếm Chim', (X+.98, 1.50, Z0_+.52), 1.45, .28, bg=TE, edge='#24606a')
# bàn tính lớn bên vách: bà đếm chim bằng hạt
AX_, AY = X+FW/2-.62, .46
W.box((X-.02, .47, Z0_+.075), (1.18, .44, .05), '#a8603c', 'trim', r=.03); W.box((X-.02, .47, Z0_+.09), (1.06, .33, .04), '#fff0cc', 'trim')
for i in range(8): xx = X-.02-.455+.13*i; W.add([rod((xx, .31, Z0_+.12), (xx, .63, Z0_+.12), .006)], GO, res=.3); W.add([ell((xx, yy, Z0_+.125), .048, .026, .03) for yy in ([.34, .39, .57] if i % 3 else [.34, .45, .51])], (RE, BL, YE)[i % 3], 'trim', res=.32)
W.bench(X-1.28, -1.25+.02, .82, col='#c8925c', back=False) ; W.add([cap((X-1.45, .47, -1.22), (X-1.12, .50, -1.18), .055, .075)], BL, res=.5); W.barrel(X+1.62, -1.28, .19, .46, BL)
for k, c in enumerate(('#e8604c', '#3c80a6')): [W.add([cap((X+1.02+k*.22+q*.045, .06, -1.22), (X+1.02+k*.22+q*.045, .27, -1.24), .038), ell((X+1.02+k*.22+q*.045, .035, -1.17), .040, .035, .075)], c, 'trim', res=.42) for q in (-1, 1)]   # ủng đi bùn
W.mark('gia', 3.70, .012, -.62); W.clear(2.95, 4.45, -1.2, -.1)
# cầu gỗ ra hồ, thuyền nan, lau
W.pier(-1.75, -1.05, -8.2, -3.3, y=.10); W.lamp(-2.0, -3.3, 1.35, BL)
fishboat(W, -3.4, -7.0, y=WY-.05, L=2.1, hull='#3c80a6', band='#ffc84a', yaw=-10)
for x, z, s, n in ((-5.3, -2.2, 1.05, 11), (-4.6, -3.7, 1.1, 11), (-.62, -4.4, 1.0, 9), (3.35, -2.95, 1.05, 11), (4.35, -2.3, 1.1, 12), (5.4, -1.65, 1.0, 11), (5.9, -3.4, 1.2, 12), (1.6, -5.2, 1.05, 10), (-6.6, -1.3, .95, 10)): lau(x, z, s, n)
W.tree(-5.9, -4.7, .95); W.tree(6.2, -4.7, .95)
dacum(W, 5.0, -.95, .40, '#d8d8d4'); wbasket(W, 2.72, -1.35, .16, .22); W.add([ell((2.72, .24, -1.35), .14, .06, .12)], '#5a9cb4', res=.4)
seu(-2.7, -9.6, 1.0); seu(-4.6, -11.0, 1.0, -1, an=True); seu(3.7, -9.0, 1.0, -1); seu(5.0, -10.4, 1.0, an=True); bai(4.4, -9.8, 2.2, .8); bai(-3.8, -10.6, 2.0, .7)
# ── b · đài gió nhìn ra bãi cỏ của ngỗng
W.zone('b')
W.water(-4.7, 4.9, -5.4, -3.15, y=WY, shore=.9)
W.fence(-2.75, -.62, 3.85, -.62, 'rope'); W.sign('Nói khẽ, đứng yên', (3.55, 1.05, -.86), 1.35, .30, bg=RE, edge='#a83c34', post=True)
# gò gió bên trái: bậc đá, cột tre treo chong chóng và dải lụa
W.add([ell((-4.15, -.12, -2.25), 1.5, .62, 1.05)], lambda P, m: mix('#889e4c', '#c2cc70', ss(m[:, 1]+nz3(P, 2)*.4, .1, 1)), 'stone', res=.9); W.block(-4.15, -2.25, 1.35, .95); W.clear(-5.7, -2.7, -3.3, -1.1)
for k in range(3): W.box((-3.62+.10*k*0-.12*k, .07+.13*k, -1.18-.24*k), (.85, .10, .30), '#e4dece', 'stone')
cot(-4.45, -2.2, 2.35, r=.045, y=.42); W.add([rod((-5.05, 2.30, -2.2), (-3.85, 2.30, -2.2), .028)], '#c8a468', 'wood', res=.35)
for x, y, r in ((-5.05, 2.30, .24), (-4.45, 2.72, .30), (-3.85, 2.30, .24)): chongchong(x, y, -2.15, r)
dai(-4.42, 1.95, -2.15, 1.15, '#f0785c', '#ffd85a', .13); dai(-4.42, 1.66, -2.15, .95, '#3c80a6', '#9cdcec', .12, ph=1.2)
dacum(W, -5.55, -1.45, .42, '#d8d8d4')
# bãi cỏ sát nước, nơi đàn ngỗng đứng
G = [('ng1', .45, -2.10), ('ng2', 2.15, -2.45), ('ng3', -1.05, -2.55), ('ng4', 3.25, -1.95), ('ng5', -2.05, -1.95)]
for nm, x, z in G: W.mark(nm, x, W.h(W.x0+x, z)+.005, z)
W.clear(-2.6, 3.9, -3.0, -1.4)
W.add([ell((x, W.h(x, z)-.005, z), a, .020, b) for x, z, a, b in ((.5, -2.2, 1.2, .55), (2.6, -2.2, 1.0, .5), (-1.4, -2.3, 1.0, .5))], lambda P, m: mix('#98b850', '#bcd468', ss(nz3(P, 5), -.4, .6)), 'stone', res=.6)
for k in range(26): x, z = W.rs.uniform(-2.5, 3.8), W.rs.uniform(-3.0, -1.35); (abs(x-.55) > .75) and blades(W, x, z, 7, .15, .12, '#6c9c48', '#c4dc74', .010, .5)
for x, z, s, n in ((-6.4, -3.1, 1.15, 12), (-2.75, -3.45, .85, 9), (4.75, -2.7, 1.1, 12), (5.6, -1.7, 1.05, 11), (6.3, -3.6, 1.2, 12), (4.2, -3.35, .8, 8)): lau(x, z, s, n)
W.tree(6.6, -4.9, 1.0); W.tree(-6.6, -4.7, .95)
bai(1.4, -6.9, 2.6, .7); bai(-3.2, -8.8, 2.4, .7); seu(1.0, -7.0, 1.0, y=.02); seu(2.3, -6.9, .95, -1, y=.02, an=True); seu(-3.5, -8.9, 1.0, -1, y=.02); thiennga(-1.0, -6.0, .9); thiennga(-1.9, -6.7, .8, -1); thiennga(3.7, -6.0, .85, -1); vit(.1, -4.4); vit(.6, -4.8, '#9a5a4c'); vit(-1.7, -4.3, '#4a8a7c', -1); vit(2.9, -4.6, '#9a5a4c', -1)
# đảo nhỏ có đình ngắm nước, khinh khí cầu buộc dưới đất thật xa
bai(6.4, -17.0, 3.4, 1.5, .3); gazebo(W, 6.4, -17.0, r=1.35, h=1.9, roof_='#3c80a6'); W.tree(8.4, -17.4, 1.1, y=.05)
bai(-7.2, -21.0, 3.8, 1.7, .3); W.tree(-9.6, -21.6, 1.2, y=.05)
W.add([ell((-7.0, 3.1, -21.0), 1.55, 1.62, 1.55), lathe([(0, 0), (.42, 0), (1.18, 1.15), (0, 1.2)], (-7.0, 1.05, -21.0), n=26)], lambda P, m: (lambda a: np.where((np.floor(a*8/math.pi) % 2 < .5)[:, None], hexrgb('#f0785c'), np.where((np.abs(P[:, 1]-3.1) < .32)[:, None], hexrgb('#ffd45a'), hexrgb('#fff4dc'))))(np.arctan2(P[:, 2]+21.0, P[:, 0]+7.0)+math.pi), 'trim', res=1.2, bake=False); W.add([box((-7.0, .42, -21.0), .28, .22, .28, .05)], '#a8744c', 'wood', res=.6, bake=False); W.add([rod((-7.0+a*.24, .6, -21.0+b*.24), (-7.0+a*.40, 1.08, -21.0+b*.36), .02) for a in (-1, 1) for b in (-1, 1)], '#8e6650', res=.3, bake=False)
# ── c · sân khấu gió: sàn hình quạt giấy, phông là cuộn tranh trời mở rộng
W.zone('c')
CX, CZ, R0, R1 = 0, .02, .55, 3.30; AN = np.linspace(math.radians(38), math.radians(142), 27); H = .13
pt = lambda a, r, y: (CX+math.cos(a)*r*1.12, y, CZ-math.sin(a)*r)
for i in range(26):
    a, b = AN[i], AN[i+1]; up = .018*(i % 2); W.mesh([pt(a, R0, H+up), pt(b, R0, H+.018-up), pt(b, R1, H+.018-up), pt(a, R1, H+up)], [(0, 1, 2, 3)], ('#fff4d8', '#a8dce4', '#fff4d8', '#5ab0c0')[i % 4], 'trim', flip_to=(0, 1, 0), bake=False)
for r, c, w in ((R1-.02, RE, .07), (R0+.02, BL, .06), (2.35, YE, .025)): W.add([cap(pt(AN[i], r, H+.01), pt(AN[i+1], r, H+.01), w) for i in range(26)], c, 'trim', res=.28)
for a in (AN[0], AN[-1]): W.add([cap(pt(a, .1, H*.7), pt(a, R1, H), .055)], '#a8603c', 'wood', res=.5)
W.mesh([pt(AN[0], R1, 0), pt(AN[-1], R1, 0), pt(AN[-1], R1, H), pt(AN[0], R1, H)], [(0, 1, 2, 3)], RE, 'trim', flip_to=(0, 0, 1), bake=False)
W.block(0, -2.1, 1.9, 1.15); W.block(0, -.75, .55, .35); W.clear(-3.0, 3.0, -4.4, -.1); W.mark('be', 0, H, -1.9)
# cuộn tranh
ZT, TW, TH = -4.05, 3.15, 3.05; nx, ny = 33, 13
f_ = lambda x: ZT+.10*math.sin(x*2.1)*.4-.22*(1-(x/TW)**2)
def tranh(P, m):
    x = P[:, 0]-12.5; y = P[:, 1]; return mix('#fff6e4', '#a4dcf0', ss(y, .45, 2.5))
V_ = [(x, .16+(TH-.16)*j/(ny-1), f_(x)) for j in range(ny) for x in np.linspace(-TW, TW, nx)]; W.mesh(V_, [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)], tranh, 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True)
def nen(fn, y0, col, dz, n=48):   # núi mực và mây vẽ trên tranh
    X_ = np.linspace(-TW+.05, TW-.05, n); V_ = [(float(x), y0, f_(x)+dz) for x in X_]+[(float(x), fn(float(x)), f_(x)+dz) for x in X_]; W.mesh(V_, [(i, i+1, n+i+1, n+i) for i in range(n-1)], col, 'trim', flip_to=(0, 0, 1), bake=False)
nen(lambda x: .62+.34*math.sin(x*1.3+.6)+.14*math.sin(x*3.1), .17, '#bcdcec', .012); nen(lambda x: .42+.20*math.sin(x*1.9+2.2)+.08*math.sin(x*4.3), .17, '#8cc0d8', .022)
for cx, cy, s in ((-2.3, 2.45, .55), (2.25, 2.62, .5), (.2, 2.78, .42)):   # mây cuộn nét trắng
    for k, (dx, dy, r) in enumerate(((-.5, 0, .20), (0, .10, .28), (.5, 0, .22))): W.mesh([(cx+dx*s, cy+dy*s, f_(cx+dx*s)+.030+.002*k)]+[(cx+dx*s+r*s*math.cos(t)*1.5, cy+dy*s+r*s*math.sin(t), f_(cx+dx*s+r*s*math.cos(t)*1.5)+.030+.002*k) for t in np.linspace(0, PI2, 17)], [(0, i, i+1) for i in range(1, 17)], '#ffffff', 'trim', flip_to=(0, 0, 1), bake=False)
for y, h in ((TH-.03, .10), (.20, .10)): W.mesh([(x, y+q*h/2, f_(x)+.035) for q in (-1, 1) for x in np.linspace(-TW, TW, nx)], [(i, i+1, nx+i+1, nx+i) for i in range(nx-1)], '#3a8a94', 'trim', flip_to=(0, 0, 1), bake=False)
for s in (-1, 1): W.add([cyl((s*(TW+.10), .02, f_(TW)), (s*(TW+.10), TH+.12, f_(TW)), .15, n=18)], '#fff0d0', 'trim', res=.7); [W.add([cyl((s*(TW+.10), y, f_(TW)), (s*(TW+.10), y+.16, f_(TW)), .10, n=14)], '#c8483c', 'trim', res=.6) for y in (-.03, TH+.10)]; W.ball((s*(TW+.10), TH+.32, f_(TW)), .10, YE, res=.4); W.block(s*(TW+.1), f_(TW), .2)
for s, c, c2 in ((-1, '#f0785c', '#ffd85a'), (1, '#3c80a6', '#9cdcec')):   # cột gió hai bên
    q_ = s*3.95; cot(q_, -2.35, 2.55, r=.045); W.block(q_, -2.35, .12); dai(q_, 2.40, -2.32, 1.0, c, c2, .13, f=1, ph=s); dai(q_, 2.12, -2.32, .8, c2, c, .10, f=1, ph=1+s); chongchong(q_, 2.62, -2.30, .24)
W.sign('Sân Khấu Gió', (4.80, .98, -1.90), 1.3, .32, bg=TE, edge='#24606a', post=True); W.mark('nhom', -2.62, 0, -.62)
for x, z, s, n in ((-5.2, -2.3, 1.1, 12), (-4.75, -3.9, 1.2, 12), (6.0, -2.7, 1.1, 12), (4.9, -4.0, 1.2, 12), (6.4, -1.7, 1.0, 11), (-6.3, -1.5, .95, 10), (-3.75, -1.15, .5, 7)): lau(x, z, s, n)
W.tree(-6.4, -4.6, 1.0); W.tree(6.8, -4.6, 1.0); dacum(W, 4.85, -.95, .40, '#d8d8d4'); jar(W, -4.6, 0, -1.1, .19, .40, '#3c80a6')
seu(-6.6, -9.5, 1.0, y=.02); bai(-6.6, -9.5, 1.8, .7); seu(6.9, -8.8, 1.0, -1, y=.02); bai(6.9, -8.8, 1.8, .7)
# ── chung
W.zone('all', 0)
for x, z, s in ((-23.5, -3.4, 1.05), (-24.8, -.9, 1.0), (24.2, -3.2, 1.05), (22.4, -4.6, 1.0)): W.tree(x, z, s)
for x, z in ((-20.4, -2.6), (-21.6, -1.2), (20.6, -2.4), (21.8, -1.0)): lau(x, z, 1.15, 12)
for x, z, w in ((-17, -24, 5), (14, -26, 6), (27, -20, 5), (-30, -18, 5)): bai(x, z, w, 1.6, .35); W.tree(x-1, z, 1.2, y=.1); W.tree(x+1.4, z-.4, 1.05, y=.1)
forest_dry(W, .8, zmin=-38); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
