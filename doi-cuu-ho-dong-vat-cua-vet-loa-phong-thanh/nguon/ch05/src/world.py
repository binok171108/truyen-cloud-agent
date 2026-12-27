import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch05', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=5, path='board', theme_over=dict(ground=['#f0dcae', '#fbecc8', '#dcc494'], density=.15)); W_init(W)
CR, BL, TE, RE, YE, OR = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#f08a4c'
# ── a · cầu cảng lặn: nhà để bình khí, màn hình máy quay dưới nước
W.zone('a'); W.water(-40, 4.7, -46, -3.15, y=-.14, shore=.5)
W.pier(-5.6, 4.75, -3.0, -.12, y=.06); DY = .06; XR = 1.15
xetin(W, -3.55, -1.45, y=DY)
W.room(XR, -1.5, w=3.5, d=1.5, h=2.02, wall=('clapboard', '#fff0cc'), floor=('deck', '#ffffff'), roof=('shingle', '#4f9cc0'), rtype='gable', back_window=[(0, 1.42, 1.5, .62)], side=.5, posts='#fff6e4', beam='#fff6e4', rh=3.0, oh=.35, ridge='#e8604c', fy=.09); ZB = -3.0+.04
W.sign('Trạm Lặn Biển Ấm', (XR, 2.68, -1.42), 1.95, .38, bg=RE, edge='#a83c34'); [W.cyl((XR+q*.7, 2.15, -1.46), .03, .5, '#fff6e4', prof='trim', res=.3) for q in (-1, 1)]
def binhkhi(x, y, z, c, s=1.0):   # bình khí lặn
    W.add([cyl((x, y, z), (x, y+.50*s, z), .095*s, n=14), ell((x, y+.50*s, z), .095*s, .07*s, .095*s)], c, 'trim', res=.55); W.add([cyl((x, y+.20*s, z), (x, y+.24*s, z), .099*s, n=14)], '#fff6e4', 'trim', res=.5); W.add([cyl((x, y+.55*s, z), (x, y+.62*s, z), .028*s, n=8), cap((x-.05*s, y+.61*s, z), (x+.05*s, y+.61*s, z), .018*s)], '#5a6c84', res=.4)
for k, c in enumerate((YE, TE, RE, BL, YE)): binhkhi(XR-1.35+k*.27, .11, -2.62, c, 1.12)
W.box((XR-.81, .30, -2.48), (1.45, .05, .05), '#8a6a50', 'wood'); W.box((XR-.81, .62, -2.48), (1.45, .05, .05), '#8a6a50', 'wood')
W.table(XR+.95, -2.55, 1.2, .5, .55, id='ban', col='#e0b078', leg=BL, y=.1)
for k, c in enumerate((OR, BL)):   # kính lặn trên bàn
    x = XR+.68+k*.48; W.add([box((x, .77, -2.42), .13, .075, .035, .03)], c, 'trim', res=.5); W.add([box((x, .77, -2.385), .10, .048, .012, .02)], '#bce8f4', 'trim', res=.5); W.add([cap((x+.16, .70, -2.44), (x+.17, .98, -2.46), .015)], c, res=.35)
for x, c in ((XR-1.5, '#ffb03c'), (XR+1.42, '#4aa8c4')):   # đôi chân vịt treo tường
    for q in (-.075, .075): W.add([ell((x+q, 1.30, ZB+.06), .062, .20, .022), ell((x+q, 1.52, ZB+.06), .040, .07, .03)], c, 'trim', res=.4)
W.hanglamp(XR, 1.95, -2.2, '#ffc84a'); lifering(W, XR-1.72, 1.12, -1.40, .21); W.wallshelf(XR, .98, ZB, .9, 'jars') if 0 else None
# màn hình máy quay dưới nước: hộp dày nhìn sâu vào trong, dây cáp thả xuống biển
MX, MY, MZ = -1.42, 1.02, -1.22
W.box((MX, MY, MZ-.24), (1.06, .74, .05), '#3a6c94', 'trim'); [W.box((MX+q*.53, MY, MZ), (.07, .74, .50), OR, 'trim') for q in (-1, 1)]; [W.box((MX, MY+q*.37, MZ), (1.13, .07, .50), OR, 'trim') for q in (-1, 1)]
W.mesh([(MX-.5, MY-.335, MZ-.205), (MX+.5, MY-.335, MZ-.205), (MX+.5, MY+.335, MZ-.205), (MX-.5, MY+.335, MZ-.205)], [(0, 1, 2, 3)], '#a4e4ee', 'glow', flip_to=(0, 0, 1), bake=False); W.box((MX, MY-.325, MZ+.01), (1.0, .03, .44), '#ffeec4', 'trim')
W.add([ell((MX+a, MY-.30, MZ-.12), r, r*1.0, .06) for a, r in ((-.40, .10), (.42, .13), (.30, .07))], '#c8a0d0', res=.4)
[W.add([cyl((MX+.30+k*.11, MY-.37, MZ+.25), (MX+.30+k*.11, MY-.37, MZ+.275), .028, n=10)], c, 'trim', res=.5) for k, c in enumerate((YE, '#5ccc8c'))] ; W.add([rod((MX-.2, MY+.40, MZ), (MX-.42, MY+.72, MZ), .012), rod((MX-.1, MY+.40, MZ), (MX+.12, MY+.74, MZ), .012), ball((MX-.42, MY+.72, MZ), .03), ball((MX+.12, MY+.74, MZ), .03)], '#5a6c84', res=.4)
W.box((MX, .36, MZ), (.96, .60, .44), BL, 'trim'); W.box((MX, .36, MZ+.225), (.80, .44, .02), '#5aa0c0', 'trim'); W.add(rods([(MX-.52, .8, MZ-.1), (MX-.66, .35, MZ-.1), (MX-.62, .10, MZ-.6), (MX-.55, .10, MZ-1.6), (MX-.5, -.3, MZ-1.95)], .022, m=5), '#2f4f74', res=.4); W.block(MX, MZ, .58, .28); W.mark('man', MX, MY-.31, MZ)
W.mark('gia', 3.55, .072, -.62); W.clear(2.8, 4.3, -1.2, -.1)
buoy(W, 4.35, -2.1, y=.32, s=.62); buoy(W, -5.35, -5.6, y=.05, s=.8); buoy(W, 2.7, -7.2, y=.05, s=.8, c0=YE)
W.barrel(3.35, -2.55); W.crate(3.0, -2.0, .36, col='#d8ac74')
# cờ thợ lặn: đỏ có vạch trắng chéo
W.cyl((4.55, .06, -1.25), .03, 2.15, '#fff6e4', prof='trim', res=.4); W.mesh([(3.82, 1.62, -1.25), (4.53, 1.62, -1.25), (4.53, 2.14, -1.25), (3.82, 2.14, -1.25)]+[(3.98, 2.14, -1.24), (3.82, 2.14, -1.24), (3.82, 2.02, -1.24), (4.37, 1.62, -1.24), (4.53, 1.62, -1.24), (4.53, 1.74, -1.24)], [(0, 1, 2, 3)], RE, 'trim', flip_to=(0, 0, 1)); W.mesh([(3.98, 2.14, -1.24), (3.82, 2.14, -1.24), (3.82, 2.02, -1.24), (4.37, 1.62, -1.24), (4.53, 1.62, -1.24), (4.53, 1.74, -1.24)], [(0, 1, 2, 3, 4, 5)], '#fffaf0', 'trim', flip_to=(0, 0, 1)); W.block(4.55, -1.25, .08, .08)
fishboat(W, -1.9, -8.2, y=-.16, L=2.4, hull='#e8a04c', band='#3c80a6'); nuidavoi(W, 3.4, -20, 1.5); nuidavoi(W, -10.5, -24, 1.8, '#c0d0d4'); nuidavoi(W, -5.0, -30, 1.4, '#ccd8dc')
palm(W, 5.75, -1.9, 1.1); dacum(W, 5.3, -.95, .5, '#d8d0c4'); dacum(W, 6.0, -3.6, 1.1, '#c8c0c8'); palm(W, -6.6, -1.6, 1.05); dacum(W, -6.1, -.7, .5, '#d8d0c4')
[W.cyl((x, 0, .0-.16), .07, .62, '#a07c60', prof='wood', res=.45) for x in (-5.5, 4.68)]
# ── b · đáy cát có hang tôm tít
W.zone('b'); W.sea(-6.2, 44, sand=('#f8dcc0', '#fff2e2', '#e8c8ae')); W.zone('b'); congbong(W, -5.0)
hx, hz = .866, .5; M = (-.62, .21, -1.30)
def cat(P, n): return mix(mix('#d0a890', '#ffe6cc', ss(n[:, 1]+nz3(P, 9)*.5, -.2, .8)), '#e8b0a0', ss(nz3(P, 16, 4), .35, .7)*.6)
W.clay([([ell((0, .10, 0), .50, .40, .44), ell((-.62, .05, -.10), .50, .24, .38), ell((-.2, .06, -.30), .55, .30, .35)], cat)], (M[0]-hx*.47, 0, M[2]-hz*.47), voxel=.03, tris=900, clay_amp=.03, prof='stone')
def cuahang(c, R, d, el=0, n=11, cols=('#e8c4a0', '#f0a08c', '#c8b4d0', '#fff0d8')):   # vòng sỏi quanh miệng hang tối
    d = np.array(d, float); d /= np.linalg.norm(d); u = np.cross(d, [0, 1., 0]) if abs(d[1]) < .9 else np.array([1., 0, 0]); u /= np.linalg.norm(u); v = np.cross(u, d); c = np.array(c); p = lambda a, r, o=0: tuple(c+u*math.cos(a)*r+v*math.sin(a)*r+d*o)
    W.mesh([p(PI2*k/20, R, .05) for k in range(20)]+[tuple(c+d*.05)], [(k, (k+1) % 20, 20) for k in range(20)], lambda P, n: mix('#2c2030', '#6a4848', ss(np.linalg.norm(P-c-np.array([W.x0, 0, 0]), axis=1), R*.55, R)), 'stone', flip_to=tuple(d), bake=False)
    [W.ball(p(PI2*k/n, R*1.06, .05), R*(.26+.07*(k % 3)), cols[k % 4], sy=.85, prof='stone', res=.42) for k in range(n)]
cuahang(M, .225, (hx, 0, hz)); W.block(M[0]-hx*.55, M[2]-hz*.55, .75, .5)
W.add([ell((-2.45, .0, -1.55), .52, .16, .36)], cat, 'stone', res=.7); cuahang((-2.38, .11, -1.42), .15, (.15, .75, .65), n=10); W.mark('cuasau', -2.38, .22, -1.36); W.block(-2.45, -1.5, .5, .36)
r = W.rs   # vỏ ốc vỡ và san hô vụn quanh cửa hang
for k in range(9): a, b = 1.05+r.uniform(-.42, .42), -.78+r.uniform(-.13, .13); W.add([ell((a, .025, b), .062, .016, .042, (r.uniform(-30, 30), r.uniform(0, 180), r.uniform(-25, 25)))], ('#ffe0c4', '#f8a88c', '#fff6e8')[k % 3], 'stone', res=.42)
vooc(W, 1.02, -.80, .15, '#ffd8c0'); W.mark('vovo', 1.05, .07, -.78)
for k in range(26): a, b = r.uniform(-1.9, 2.3), r.uniform(-2.2, -.95); W.add([ell((a, .012, b), .035+.03*r.random(), .018, .03, (0, r.uniform(0, 180), 0))], ('#fff0dc', '#f0c0a8', '#c8c0d4', '#e8d0a0')[k % 4], 'stone', res=.28)
for x in np.arange(-2.6, 3.7, .42): k = int(round((x+2.6)/.42)); W.ball((x, .075, -.45+.05*math.sin(x*2.1)), .068, (RE, '#fffaf0')[k % 2], prof='trim', res=.4)   # dây phao thả sát cát
W.add(rods([(x, .075, -.45+.05*math.sin(x*2.1)) for x in np.arange(-2.6, 3.65, .30)], .014, m=4), '#ffd45a', res=.3)
W.sign('Đứng sau dây phao', (4.45, .74, -.95), 1.2, .32, bg=TE, edge='#2f6664', post=True)
dun(W, .6, -2.9, 4.6, .52, 1.3, '#fff4e4', '#e4c8b4'); daobien(W, -3.7, -2.0, 1.0, '#8c9cc8'); sung(W, 2.45, -2.0, .95, '#f0788c'); nao(W, 3.2, -1.75, .5, '#5ab8a0'); quat(W, -3.25, -1.2, .95, '#a878d8'); haiquy(W, 1.85, -2.3, .5, '#ffc07a', '#f0785c'); banso(W, -2.7, -2.9, 1.25, '#4aa8b4'); vomda(W, 4.6, -3.7, 2.6, 2.0, '#8c98cc'); haiquy(W, 5.0, -1.0, .42); sung(W, -4.4, -1.0, .6, '#ffa05c'); daobien(W, 5.6, -1.7, .8, '#8ca4c8'); sung(W, -1.6, -2.75, .6, '#f07ab0')
# mỏ neo cũ tựa vào đá
ax, az = 5.45, -2.6; W.add([cap((ax, .15, az), (ax-.35, 1.35, az-.05), .06), cap((ax-.60, 1.05, az), (ax-.02, 1.22, az), .045)]+[cap((ax+.02+.52*math.sin(t), .22-.0+.42*(1-math.cos(t))-.1, az+.02), (ax+.02+.52*math.sin(t+.3), .22+.42*(1-math.cos(t+.3))-.1, az+.02), .055) for t in np.arange(-1.2, 1.15, .3)], '#5a86ba', res=.4); W.add(ring((ax-.39, 1.47, az-.05), .11, .03, 'z', 12), '#5a86ba', res=.4)
for f, x, z in ((saobien, -3.4, .95), (vooc, -1.9, 1.2), (saobien, 2.9, 1.15), (caugai, 4.7, -.4), (vooc, .9, 1.28), (saobien, -.4, 1.3)): f(W, x, z)
cobien(W, 3.9, 1.2, .32, 14); cobien(W, -4.2, 1.15, .32, 14); cobien(W, -.9, -2.6, .55, 14); cobien(W, 6.4, -.9, .5, 16)
# ── c · sân khấu vỏ sò quạt khổng lồ
W.zone('c'); ZC = -1.75
def da(P, n): return mix(mix('#7c8cb8', '#e4d8e0', ss(n[:, 1]+nz3(P, 5)*.35, -.1, .8)), '#f0c4b4', ss(nz3(P, 7, 3), .3, .7)*.45)
W.clay([([box((0, .10, 0), 1.9, .13, .72, .10), ell((-1.55, .08, .12), .75, .16, .72), ell((1.62, .08, .05), .72, .16, .74), ell((-.4, .08, .55), .9, .15, .42), ell((.75, .08, .58), .8, .15, .40)], da)], (0, 0, ZC), voxel=.045, tris=1500, clay_amp=.012, prof='stone'); W.block(0, ZC+.05, 2.25, .95); W.mark('be', 0, .24, ZC)
W.clay([([ell((0, .02, 0), .52, .13, .36)], lambda P, n: mix('#e8a48c', '#ffe4cc', ss(n[:, 1], 0, .8)))], (1.42, .24, ZC+.16), voxel=.03, tris=260, clay_amp=.012, prof='stone')   # kê vỏ ốc
for x, z, c in ((-2.1, ZC+.72, '#ff8a5c'), (.15, ZC+1.02, '#ffd45a'), (2.1, ZC+.70, '#f07ab0')): saobien(W, x, z, .15, c, y=.13)
NR, V_, F_ = 13, [], []; TH = np.linspace(math.radians(4), math.radians(176), NR*6+1); RR = np.linspace(.10, 1, 8)
for q in RR:
    for t in TH: rb = abs(math.cos((t-TH[0])/(TH[-1]-TH[0])*NR*math.pi)); R_ = (2.42+.10*rb*q)*q*(1-.10*abs(math.cos(t))**3); V_.append((R_*math.cos(t)*1.03, .02+R_*math.sin(t)*.98, -3.45-.42*math.cos(q*1.5)-.0+.14*rb*q**.6))
nt = len(TH); [F_.append((j*nt+i, j*nt+i+1, (j+1)*nt+i+1, (j+1)*nt+i)) for j in range(len(RR)-1) for i in range(nt-1)]
def so(P, n): X = P-np.array([W.x0, 0, 0]); t = np.arctan2(X[:, 1], X[:, 0]); q = np.hypot(X[:, 0], X[:, 1])/2.45; rb = np.abs(np.cos((t-TH[0])/(TH[-1]-TH[0])*NR*math.pi)); c = mix('#f4c8bc', '#fff6e6', ss(rb, .1, .8)); return mix(c, '#f0a0a0', (ss(np.abs((q*4.2) % 1-.5), .34, .46)*.35+ss(q, .93, 1.0)*.5))
W.mesh(V_, F_, so, 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True); W.add([ell((0, .10, -3.5), .75, .26, .30)], '#f4b8a8', 'stone', res=.6)
for s in (-1, 1): banso(W, s*3.55, -3.0, 1.35, ('#4aa8b4', '#5a94c8')[s > 0]); quat(W, s*4.6, -2.0, 1.1, ('#f07ab0', '#a878d8')[s > 0], yaw=s*-15); sung(W, s*3.1, -2.1 if s < 0 else -2.4, .7, ('#ffb44c', '#f0785c')[s > 0])
sung(W, -5.0, -1.0, .75, '#ff9a5c'); nao(W, 3.3, -1.3, .42, '#5ab8a0'); daobien(W, 5.6, -1.9, 1.0, '#8c9cc8'); daobien(W, -5.9, -2.4, 1.1, '#8ca4c8'); haiquy(W, -3.9, -1.0, .45, '#ffc0a0', '#f0607c'); vomda(W, -6.0, -4.4, 2.6, 2.0, '#8c98cc') if 0 else None
W.sign('Nhìn tận mắt nhé!', (4.0, .80, -.75), 1.25, .32, bg=OR, edge='#b85c34', post=True); W.mark('nhom', -2.9, .0, -.45)
for f, x, z in ((saobien, -2.2, 1.2), (vooc, -.4, 1.25), (caugai, 2.4, 1.25), (vooc, 3.6, 1.1), (saobien, 1.2, 1.3)): f(W, x, z)
cobien(W, -3.6, 1.2, .32, 14); cobien(W, 4.8, .9, .36, 14); cobien(W, 5.2, -.6, .5, 16)
# ── chung
W.zone('all', 0); nenbien(W, -5.2, 24, z=-5.6, n=11)
palm(W, -20.4, -2.2, 1.1); palm(W, -21.6, .2, 1.0); W.orchard(n=4); forest_dry(W, .6); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
