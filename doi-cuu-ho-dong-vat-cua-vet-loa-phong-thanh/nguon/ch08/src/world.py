import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch08', zones=dict(a=-12.5, b=0, c=12.5), theme='mangrove', seed=8, path='board', theme_over=dict(ground=['#9cb478', '#bcc88c', '#7c9c68'], far=['#6cac84', '#a0d09c'])); W_init(W)
CR, BL, TE, RE, YE, OR, TRE = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#f08a4c', '#e2c070'
tre = lambda P, n: mix(mix('#b88c48', '#f0d48c', ss(n[:, 1]*.7+n[:, 2]*.5, -.6, .9)), '#8a6a3c', ss(np.sin((P[:, 0]+P[:, 1]*1.7+P[:, 2])*11), .955, .99)*.7)
def dua(x, z, s=1.0, n=8):   # dừa nước: tàu lá lớn mọc từ gốc sát mặt nước
    y = _gy(x, z); V_, F_ = [], []; r = W.rs
    for k in range(n):
        a = math.radians(200+140*k/(n-1)+r.uniform(-8, 8)) if k % 2 else math.radians(20+140*k/(n-1)+r.uniform(-8, 8)); L = s*r.uniform(1.0, 1.35); P_ = [(x+math.cos(a)*L*.62*t**1.3, y+L*(1.32*t-.52*t*t), z+math.sin(a)*L*.30*t**1.3) for t in np.linspace(0, 1, 9)]
        W.add(rods([P_[0], P_[4], P_[8]], .018*s, m=4), '#a8b85c', res=.3, bake=False)
        for i in range(3, 9):
            for sg in (-1, 1): p = P_[i]; leaf(V_, F_, p, (0 if sg > 0 else math.pi)+math.sin(a)*.3, .34*s*(1.12-.07*i), .030*s, .10, .62, 2)
    W._two(V_, F_, lambda P, m: mix('#2f8068', '#a4dc78', ss(P[:, 1]-y+nz3(P, 5)*.2, .05*s, 1.25*s))); W.clear(x-.5*s, x+.5*s, z-.4*s, z+.4*s); W.block(x, z, .3*s)
def _gy(x, z): return W.h(W.x0+x, z)
def co(x, y, z, s=1.0, f=1):   # cò trắng đứng
    W.add([ell((x, y+.34*s, z), .15*s, .085*s, .07*s, (0, 0, f*18)), cap((x+f*.11*s, y+.38*s, z), (x+f*.13*s, y+.52*s, z), .035*s, .022*s), cap((x+f*.13*s, y+.52*s, z), (x+f*.07*s, y+.64*s, z), .022*s, .020*s), ell((x+f*.09*s, y+.68*s, z), .045*s, .035*s, .032*s)], '#ffffff', 'trim', res=.42)
    W.add([cap((x+f*.12*s, y+.68*s, z), (x+f*.27*s, y+.65*s, z), .014*s, .004*s)], YE, res=.4); W.add([rod((x+q, y, z), (x+q, y+.28*s, z), .009*s) for q in (-.02*s, .03*s)], '#4a5a6c', res=.3); W.add([ball((x+f*.11*s, y+.69*s, z+.028*s), .008*s)], '#2a2430', res=.3)
def mamduoc(x, y, z, s=1.0, c=OR):   # chậu ươm trụ mầm đước
    W.add([cyl((x, y, z), (x, y+.12*s, z), .06*s, .075*s, n=12)], c, 'trim', res=.5); W.add([cap((x, y+.10*s, z), (x+.012*s, y+.34*s, z), .016*s, .011*s)], '#7cac4c', res=.4); W.add([ell((x+q*.055*s, y+.38*s, z), .06*s, .012*s, .026*s, (0, 0, q*28)) for q in (-1, 1)], '#5cb45c', res=.4)
# ── a · nhà chồi trên phá, ô nước trong nhìn xuống
W.zone('a'); W.water(-40, 5.0, -46, -3.15, y=-.14, shore=.5); W.water(-40, -3.55, -3.3, -.45, y=-.14, shore=.30); W.water(-40, 5.6, 2.3, 30, y=-.20, shore=.7)
PX0, PX1, PZ0, PZ1 = -1.95, -.50, -1.62, -.34; DY = .06; XA = W.x0
W.gfn = lambda x, z, y: y-1.9*float(1-ss(max(PX0+XA-x, x-PX1-XA, PZ0-z, z-PZ1, 0), .12, .50)) if z < .1 and x > -2.0+XA else (y-.9*float(1-ss(max(-6.4+XA-x, x+2.02-XA, -3.4-z, z+.44, 0), .0, .25)) if z < .1 else y)
for a0, a1, b0, b1 in ((-2.05, 4.95, -3.0, PZ0), (-2.05, PX0, PZ0, PZ1), (PX1, 4.95, PZ0, PZ1), (-2.05, 4.95, PZ1, -.12)): W.pier(a0, a1, b0, b1, y=DY, posts=False)
W.clear(-2.2, 5.0, -3.1, .0)
for x in (-2.0, -.45, 1.5, 3.2, 4.9): W.cyl((x, -1.0, -3.0), .07, 1.2, '#8a7460', prof='wood', res=.4)
yb = -.50; nx, nz = 26, 20; W.mesh([(PX0-.3+(PX1-PX0+.6)*u/nx, yb+.10*v/nz, PZ1+.15-(PZ1-PZ0+.40)*v/nz) for v in range(nz+1) for u in range(nx+1)], [(v*(nx+1)+u, v*(nx+1)+u+1, (v+1)*(nx+1)+u+1, (v+1)*(nx+1)+u) for v in range(nz) for u in range(nx)], lambda P, n: mix(mix('#5cb8cc', '#94dce0', ss(nz3(P, 3), -.5, .6)), '#e4fffa', ss(-np.abs(nz3(P, 5.2, 4)), -.10, -.01)*.8), 'glow', flip_to=(0, 1, 0), bake=False, smooth_=True)
W.mesh([(PX0-.3, yb, PZ0-.05), (PX1+.3, yb, PZ0-.05), (PX1+.3, DY-.08, PZ0-.05), (PX0-.3, DY-.08, PZ0-.05)], [(0, 1, 2, 3)], lambda P, n: mix('#6cc0d0', '#3c88a4', ss(P[:, 1], -.5, -.05)), 'glow', flip_to=(0, 0, 1), bake=False)
for q, x in ((1, PX0-.04), (-1, PX1+.04)): W.mesh([(x, yb, PZ1), (x, yb, PZ0), (x, DY-.08, PZ0), (x, DY-.08, PZ1)], [(0, 1, 2, 3)], lambda P, n: mix('#6cc0d0', '#4a98b0', ss(P[:, 1], -.5, -.05)), 'glow', flip_to=(q, 0, 0), bake=False)
for (a, b) in (((PX0, PZ1), (PX1, PZ1)), ((PX0, PZ0), (PX1, PZ0)), ((PX0, PZ0), (PX0, PZ1)), ((PX1, PZ0), (PX1, PZ1))): W.add([cap((a[0], DY+.035, a[1]), (b[0], DY+.035, b[1]), .045)], BL, 'trim', res=.5)
W.block((PX0+PX1)/2, (PZ0+PZ1)/2, (PX1-PX0)/2+.05, (PZ1-PZ0)/2+.05); W.mark('onuoc', (PX0+PX1)/2, -.30, (PZ0+PZ1)/2)
cobien(W, PX0+.12, PZ0+.25, .28, 8, spread=.12) if 0 else blades(W, PX0+.16, PZ0+.22, 9, .32, .13, '#2f8a6c', '#a4dc6c', .012, .4, y=yb+.08); W.add([ell((PX1-.2, yb+.10, PZ0+.25), .13, .07, .10), ell((PX1-.36, yb+.08, PZ0+.2), .08, .05, .07)], '#5c8ca4', 'stone', res=.5)
xetin(W, -3.72, -1.35, 'be', y=-.30)
XR = 1.55; W.room(XR, -1.62, w=3.3, d=1.38, h=2.02, wall=('bamboo', '#f4e4b4'), floor=('deck', '#ffffff'), roof=('thatch', '#ffffff'), rtype='gable', back_window=[(0, 1.36, 1.2, .62)], side=.5, posts='#4a94a0', beam='#4a94a0', rh=3.05, oh=.40, ridge='#c89a5c', fy=.10); ZB = -3.0+.04
W.sign('Nhà Chồi Trên Phá', (XR, 2.16, -1.40), 2.0, .38, bg=TE, edge='#2f6664')
for q in (-1, 1): W.box((XR+q*.80, 1.36, ZB+.03), (.32, .66, .03), BL, 'trim'); [W.box((XR+q*.80, 1.36+k*.15, ZB+.05), (.24, .03, .02), '#6aa8c4', 'trim') for k in (-1, 0, 1)]
[W.add([cyl((x, y, ZB+.04), (x, y, ZB+.17), .19, .004, n=16)], lambda P, n: mix('#f4dca0', '#d8b070', ss(np.sin(np.hypot(P[:, 0]-W.x0-x, P[:, 1]-y)*120), .2, .5)*.5), res=.6) for x, y in ((XR-1.32, 1.48), (XR+1.32, 1.52))]
W.table(XR-.15, -2.52, 1.35, .5, .56, id='ban', col='#e0b078', leg=BL, y=.11); openbook(W, XR-.40, .68, -2.46, .85)
for k in range(2): mamduoc(XR+.08+k*.24, .68, -2.52, .75, (BL, OR, TE)[k])
jar(W, XR-1.28, .11, -2.55, .21, .50, '#3c80a6'); jar(W, XR+1.25, .11, -2.55, .24, .56, '#458a88'); W.hanglamp(XR-.7, 1.95, -2.2, '#ffc84a'); W.hanglamp(XR+.8, 1.95, -2.2, '#ffc84a')
# giàn ươm mầm đước trước hiên bên phải · lưới phơi · mái chèo
for k, c in enumerate((OR, BL, YE, TE)): mamduoc(XR-1.42+k*.24, DY, -1.42, 1.0, c) if k < 3 else None
G_ = [(4.05+(i/6-.5)*1.1, 1.62-.98*j/5-.12*math.sin(math.pi*i/6)*(1-j/5), -2.35) for j in range(6) for i in range(7)]; net(W, G_, 7, 6, '#4a94a8', .010); [W.cyl((x, DY, -2.38), .035, 1.75, TRE, prof='trim', res=.4) for x in (3.45, 4.65)]; W.add([cap((3.35, 1.72, -2.38), (4.75, 1.72, -2.38), .030)], tre, res=.4); [W.ball((3.55+k*.25, 1.66, -2.32), .055, (RE, CR)[k % 2], res=.4) for k in range(5)]
W.add([rod((4.82, .06, -1.9), (4.60, 1.55, -2.30), .025, m=6), ell((4.87, .22, -1.86), .075, .20, .022, (8, 0, 8))], '#d89a5c', 'wood', res=.4)
W.mark('gia', 3.72, DY+.012, -.62); W.clear(2.9, 4.5, -1.2, -.1)
# cầu tre lắt lẻo sang rặng đước
for x in np.arange(-7.6, -1.9, .95): W.add([rod((x-.20, -.6, -4.55), (x+.16, 1.15, -4.75), .030, m=5), rod((x+.20, -.6, -4.75), (x-.16, 1.15, -4.55), .030, m=5)], tre, res=.4)
W.add([cap((-8.2, .42, -4.65), (-1.7, .42, -4.65), .062), cap((-8.2, 1.08, -4.72), (-1.7, 1.06, -4.72), .030)], tre, res=.4)
# xuồng ba lá neo sau cầu
W.clay([([ell((0, .13, 0), 1.25, .20, .34)], lambda P, n: mix('#2f6f94', '#5aa4c4', ss(n[:, 1], -.4, .5)))], (-.6, -.28, -5.6), voxel=.05, tris=420, clay_amp=0, prof='trim'); W.add([ell((-.6, -.02, -5.6), 1.05, .05, .24)], '#8a5a40', 'wood', res=.6); W.box((-.9, .04, -5.6), (.16, .05, .5), '#e0b078', 'wood')
for x, z, s in ((-6.6, -2.9, 1.15), (-1.9, -8.6, 1.4), (3.9, -5.2, 1.25), (6.1, -3.1, 1.2), (.9, -9.4, 1.4)): duoc(W, x, z, s, y=(-.50 if z < -4 else None))
dua(5.75, -1.55, 1.05); dua(-6.3, -1.25, .95, 6)
co(-2.75, -.14+.0, -3.35, 1.0, 1); co(5.35, -.05, -3.9, .95, -1); co(-5.6, 1.08, -4.72, .62, 1); reeds(W, 5.25, -.75, 9, .6)
# ── b · dưới tán rễ đước
W.zone('b'); W.sea(-6.2, 44, sand=('#dccdb0', '#f2e8d0', '#b8b09c')); W.zone('b'); congbong(W, -5.0, col='#5cb49c')
RB = lambda P, n: mix(mix('#3c8478', '#9c6450', ss(P[:, 1]+nz3(P, 3)*.35, .15, 1.25)), mix_hex('#e0a480', '#c8e08c', .35), ss(n[:, 1]*.7+n[:, 2]*.4+nz3(P, 7, 3)*.25, .25, 1.05)*.55)
def reduoc(x, z, s=1.0, n=6, sp=1.15, H=3.7, seed=0, ha=True):   # gốc đước nhìn từ dưới nước: thân từ trên xuống, rễ chống cong như cà kheo
    r = random.Random(seed*7+3); T0 = (x, 1.75*s, z); pr = [cyl((x, 1.60*s, z), (x+.10, H, z), .20*s, .27*s, n=12)]
    for k in range(n):
        a = PI2*k/n+r.uniform(-.2, .2); R_ = sp*s*r.uniform(.75, 1.15); h0 = r.uniform(1.45, 2.05)*s; P_ = [(x+math.cos(a)*R_*t, h0*(1-t**2.6)-.05*t, z+math.sin(a)*R_*.62*t) for t in np.linspace(0, 1, 6)]; pr += [cap(p, q, .080*s*(1-.05*i), .076*s*(1-.05*i)) for i, (p, q) in enumerate(zip(P_[:-1], P_[1:]))]
        if ha and k % 2 == 0: [W.add([ell((P_[i][0]+r.uniform(-.04, .04), P_[i][1], P_[i][2]+.075*s), .045*s, .058*s, .028*s, (0, 0, r.uniform(-60, 60)))], ('#f0ece0', '#b8c8d4', '#e4d8c4')[(k+i) % 3], 'stone', res=.32) for i in (3, 4)]
        W.block(P_[-1][0], P_[-1][2], .10) if P_[-1][2] > -2.6 else None
    W.add(pr, RB, 'wood', res=.30)
reduoc(-2.75, -2.1, 1.05, 6, 1.15, seed=1); reduoc(2.95, -2.2, 1.12, 6, 1.10, seed=2); reduoc(.35, -4.1, 1.15, 5, 1.0, seed=3, ha=False)
def renen(x0, x1, z, n, h, c0, c1):   # rặng rễ xa mờ trong nước
    r = random.Random(int(z*10)); zs, W.zn = W.zn, 'all'
    for k in range(n):
        x = x0+(x1-x0)*(k+.2+.6*r.random())/n; s = h*r.uniform(.85, 1.15); pr = [cyl((x, .9*s, z), (x+r.uniform(-.2, .2), 4.4*s, z), .13*s, .20*s, n=7)]
        for a in np.linspace(-1.15, 1.15, 5): pr += rods([(x+a*s*t, 1.25*s*(1-t**2.4)-.1*t, z+.15*(a > 0)) for t in np.linspace(0, 1, 5)], .062*s, m=5)
        W.add(pr, lambda P, n_: mix(c0, c1, ss(n_[:, 1]+P[:, 1]*.25, -.4, 1.2)), 'stone', res=.3, bake=False)
    W.zn = zs
W.zone('all', 0); renen(-5.0, 25, -5.2, 9, 1.08, '#3f7c94', '#7cb8bc'); renen(-5.0, 27, -8.6, 8, 1.65, '#5c9cb0', '#98ccd0'); W.zone('b')
dun(W, .3, -2.95, 4.9, .80, 1.1, '#a8d4dc', '#68a4b8'); dun(W, -4.6, -3.0, 2.6, .5, 1.1, '#e4dcc0', '#8cacb0'); dun(W, 5.3, -3.0, 2.8, .55, 1.1, '#e4dcc0', '#8cacb0')
# khúc gỗ chìm để bày vỏ sò đếm · hàng cọc tre và dây
W.add([cap((-.75, .10, -.78), (1.30, .13, -.72), .115, .10)], lambda P, n: mix('#6c7c70', '#b8a888', ss(n[:, 1]+nz3(P, 9)*.3, -.5, .8)), 'wood', res=.6); W.block(.28, -.75, 1.10, .12); W.mark('khuc', .28, .225, -.75)
for x in (-3.0, -1.95, -1.05, 1.62, 2.55, 3.5): W.cyl((x, -.05, -.42), .045, .62, TRE, prof='trim', res=.45); W.ball((x, .60, -.42), .062, (RE, BL)[int(x*2) % 2], res=.45); W.block(x, -.42, .06)
for a, b in ((-3.0, -1.95), (-1.95, -1.05), (1.62, 2.55), (2.55, 3.5)): W.add(rods([(a+(b-a)*t, .47-.36*t*(1-t), -.42) for t in np.linspace(0, 1, 6)], .016, m=5), '#fff0c8', res=.4)
W.sign('Nói khẽ thôi nhé', (4.0, .80, -.95), 1.2, .32, bg=OR, edge='#b85c34', post=True)
def lo(x, z, s=1.0, yaw=0):   # cái nơm tre úp cá cũ, rêu bám
    W.add([cap((x+math.cos(a)*.13*s, .62*s, z+math.sin(a)*.13*s), (x+math.cos(a)*.34*s, .0, z+math.sin(a)*.34*s), .013*s) for a in np.linspace(0, PI2, 12)[:-1]]+[ring((x, y*s, z), R*s, .017*s, 'y', 16) for y, R in ((.62, .13), (.40, .205), (.16, .285))], tre, res=.26); W.block(x, z, .34*s)
lo(-3.95, -1.25, 1.0); jar(W, 4.85, -.03, -1.85, .27, .55, '#3c80a6'); cobien(W, -1.55, -2.0, .55, 16); cobien(W, 1.75, -2.35, .5, 14); cobien(W, 3.95, 1.2, .32, 14, ('#2f8a6c', '#b4e07c')); cobien(W, -4.0, 1.15, .32, 14, ('#2f8a6c', '#b4e07c')); cobien(W, 5.9, -1.0, .6, 16); cobien(W, -.3, -2.5, .42, 12)
for x, z, c in ((-2.4, 1.2, '#f0ece0'), (.6, 1.3, '#ffd8c0'), (2.6, 1.2, '#c8d4e0'), (-.5, 1.28, '#ffe0c0')): vooc(W, x, z, .10, c)
dacum(W, 1.55, -1.55, .30, '#a8bcb8', 3); W.mark('hangcua', -1.55, .0, -1.10); W.mark('tomcho', 1.55, .34, -1.40)
# ── c · chiếc nong tre xanh khổng lồ dựng giữa hai gốc đước, sân khấu là chiếc thúng úp
W.zone('c'); ZC = -1.75
def dan(P, n): x = P[:, 0]-W.x0; z = P[:, 2]-ZC; a = np.floor(x*7)+np.floor(z*7); c = np.where((a % 2 == 0)[:, None], hexrgb('#e8c888'), hexrgb('#c89c5c')); r = np.hypot(x/1.0, z*1.25); return mix(c, '#8a6040', ss(r, 1.72, 1.80)*.7)
W.mesh([(0, .24, ZC)]+[(R*math.cos(t), y, ZC+R*.72*math.sin(t)) for R, y in ((.6, .235), (1.2, .215), (1.6, .165), (1.85, .08), (1.92, -.03)) for t in np.linspace(0, PI2, 49)[:-1]], [(0, 1+(k+1) % 48, 1+k) for k in range(48)]+[(1+48*j+k, 1+48*j+(k+1) % 48, 1+48*(j+1)+(k+1) % 48, 1+48*(j+1)+k) for j in range(4) for k in range(48)], dan, 'wood', flip_to=(0, 1, 0), smooth_=True)
W.add([cap((1.93*math.cos(t), .05, ZC+1.39*math.sin(t)), (1.93*math.cos(t+.131), .05, ZC+1.39*math.sin(t+.131)), .055) for t in np.arange(0, PI2, .1309)], '#8a6040', 'wood', res=.25); W.block(0, ZC, 1.95, 1.38); W.mark('be', 0, .24, ZC)
CY, CZ, RN = 1.72, -3.45, 1.95
def nong(P, n): x = P[:, 0]-W.x0; y = P[:, 1]-CY; r = np.hypot(x, y)/RN; t = np.arctan2(y, x); c = mix('#8cc8d0', '#d0f0ec', .5+.5*np.cos(28*t)*np.cos(r*9*math.pi)); c = mix(c, '#5aa0b4', ss(-np.abs(r-6/9), -.05, -.01)*.7); return mix(c, '#5aa0b4', ss(-np.abs(r-3/9), -.05, -.01)*.7)
nr = 9; V_ = [(0, CY, CZ)]+[(RN*j/nr*math.cos(t), CY+RN*j/nr*math.sin(t), CZ+.10*(j/nr)**4) for j in range(1, nr+1) for t in np.linspace(0, PI2, 57)[:-1]]
W.mesh(V_, [(0, 1+k, 1+(k+1) % 56) for k in range(56)]+[(1+56*j+k, 1+56*(j+1)+k, 1+56*(j+1)+(k+1) % 56, 1+56*j+(k+1) % 56) for j in range(nr-1) for k in range(56)], nong, 'trim', flip_to=(0, 0, 1), bake=False)
W.add([cap((RN*math.cos(t), CY+RN*math.sin(t), CZ+.12), (RN*math.cos(t+.1571), CY+RN*math.sin(t+.1571), CZ+.12), .075) for t in np.arange(0, PI2-.01, .1571)], tre, res=.28); [W.add([cap((RN*1.02*math.cos(t), CY+RN*1.02*math.sin(t), CZ+.02), (RN*1.02*math.cos(t), CY+RN*1.02*math.sin(t), CZ+.22), .10)], RE, res=.4) for t in np.arange(.26, PI2, PI2/8)]
for s in (-1, 1): W.add([cap((s*2.25, -.1, CZ-.05), (s*1.55, 3.25, CZ-.05), .07)], tre, res=.45)
reduoc(-4.05, -2.35, 1.12, 6, 1.0, seed=5); reduoc(4.15, -2.35, 1.12, 6, 1.0, seed=6); jar(W, -3.1, -.02, -1.75, .24, .5, '#3c80a6'); jar(W, 5.25, -.02, -1.2, .26, .55, '#458a88')
dun(W, -2.6, -3.2, 2.6, .4, 1.0, '#e4dcc0', '#8cacb0'); dun(W, 2.8, -3.2, 2.6, .42, 1.0, '#e4dcc0', '#8cacb0'); dun(W, 7.2, -2.8, 3.4, .7, 1.2, '#e4dcc0', '#8cacb0')
W.sign('Nhìn lâu mới rõ', (4.15, .82, -.72), 1.25, .32, bg=TE, edge='#2f6664', post=True); W.mark('nhom', -2.75, .0, -.45)
for x, z, h in ((-3.7, 1.2, .32), (4.9, .95, .34), (-4.9, -.9, .55), (5.7, -.5, .5), (-2.35, -2.3, .5), (2.4, -2.5, .5)): cobien(W, x, z, h, 13, ('#2f8a6c', '#b4e07c'))
for x, z, c in ((-2.2, 1.2, '#ffd8c0'), (1.2, 1.3, '#f0ece0'), (3.4, 1.15, '#c8d4e0')): vooc(W, x, z, .11, c)
# ── chung
W.zone('all', 0); duoc(W, -20.6, -2.0, 1.2); forest_dry(W, .55); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
