import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch24', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=24, path='board', theme_over=dict(hill=.7, density=.55, beach=0, waterCol=['#4a9ca8', '#7cc4bc', '#2f7c90', '#d4f4e6'], ground=['#7cbc58', '#a0d468', '#609c4c'], leaf=['#2a7c60', '#4ca464', '#84c85c', '#c4e484'], mount=['#7ca8c0', '#a4c8d4', '#d4e6e4'])); W_init(W)
CR, BL, TE, RE, YE, OR, PK, TI = '#fffaf0', '#3c80a6', '#2f8f9c', '#ec5a50', '#ffc83c', '#ff9a2c', '#f0588c', '#8a64b8'
WY = -.14
W.zone('all', 0); W.water(-60, -6.6, -15.5, -.95, y=WY, shore=.25); W.water(-60, 60, 1.75, 30, y=WY, shore=.32)
for z in (.01, 1.15): W.box((-10, -.035, z), (33, .09, .07), '#8a6248', 'wood')
def lieu(x, z, s=1.0, y=None, H=3.3, gh=None):   # liễu ahuejote: thân mảnh, tán thẳng đứng như cây nến
    y = W.h(W.x0+x, z) if y is None else y; r = W.rs; H = H*s; W.add([cyl((x, y-.1, z), (x+.03, y+H*.55, z), .085*s, .05*s, n=9)], lambda P, n: mix('#7a5c50', '#c8a488', ss(n[:, 0]*.5+n[:, 2]*.6, -.6, .8)), 'wood', res=.3)
    pr = [ell((x+r.uniform(-.13, .13)*s, y+H*t, z+r.uniform(-.1, .1)*s), (.29-.14*abs(t-.55))*s, .60*s, .26*s, (0, 0, r.uniform(-9, 9))) for t in (.30, .46, .62, .78, .92)]
    W.add(pr, lambda P, n: mix(mix('#2f7c5c', '#a4d468', ss(n[:, 0]*.45+n[:, 1]*.55+nz3(P*np.array([1, .35, 1]), 7)*.75, -.5, .95)), '#d8f090', ss(n[:, 1]+nz3(P, 9, 3)*.4, .75, 1.2)*.6), 'foliage', res=.25, bake=False)
    if z > -3 and y < .3: W.block(x, z, .22*s)
def cuc(x, y, z, s=1.0, n=6, col=OR, res=.18):   # khóm cúc vạn thọ
    r = W.rs; leafy(W, [(x-.09*s, y+.11*s, z), (x+.09*s, y+.12*s, z+.01)], .155*s, ('#2f7c50', '#8ccc5c'), res=.22)
    if y > 1.1 and z < -2.0: [dots(W, [(x+r.uniform(-.20, .20)*s, y+(.24+r.uniform(-.04, .08))*s, z+r.uniform(0, .14)*s) for _ in range(n//2+1)], .062*s, q) for q in (col, mx(col, '#ffe27a', .45))]; return
    W.add([ell((x+r.uniform(-.20, .20)*s, y+(.22+r.uniform(-.04, .08))*s, z+r.uniform(-.02, .13)*s), .058*s, .046*s, .058*s) for _ in range(n)], lambda P, m: mix(mix_hex(col, '#c8501c', .35), mix_hex(col, '#ffe27a', .45), ss(m[:, 1]+nz3(P, 60)*.5, -.4, .9)), res=res, bake=False)
def ngo(x, y, z, s=1.0):   # cây ngô
    V_, F_ = [], []; H = 1.25*s; W.add([rod((x, y, z), (x, y+H, z), .024*s, .012*s, m=5)], '#7cac50', res=.3)
    for k in range(5): leaf(V_, F_, (x, y+H*(.24+.15*k), z), (0 if k % 2 else math.pi)+.4*math.sin(k*2.1), .50*s*(1-.05*k), .055*s, .55, .75, 2)
    W._two(V_, F_, lambda P, m: mix('#3c8c4c', '#b0e070', ss(P[:, 1]-y, .1*s, 1.3*s))); W.add([ell((x+.055*s, y+H*.52, z+.04*s), .045*s, .115*s, .045*s, (0, 0, -16))], lambda P, m: mix('#f0a42c', '#ffe27a', ss(np.sin(P[:, 1]*150), -.4, .5)), res=.32); W.add([cap((x, y+H*.98, z), (x+d*.05*s, y+H*1.16, z), .008*s, .005*s) for d in (-1.4, 0, 1.4)], '#f0d890', res=.24)
def papel(p0, p1, n=9, sag=.25, w=.30, h=.26, cols=(PK, '#2fa8b4', YE, TI, OR, '#5cb85c')):   # dây cờ giấy cắt hoa văn
    pt_ = lambda t: (p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*4*t*(1-t), p0[2]+(p1[2]-p0[2])*t); W.add(rods([pt_(t) for t in np.linspace(0, 1, 13)], .007, m=3), CR, res=.25, bake=False)
    for k in range(n):
        q = pt_((k+.5)/n); c = cols[k % len(cols)]; pts = [(-w/2, 0), (-w/2, -h*.8)]+[(-w/2+w*(j+.5*d)/4, -h*(1.0 if d == 1 else .82)) for j in range(4) for d in (1, 2)]+[(w/2, 0)]; V_ = [(q[0]+a, q[1]+b, q[2]) for a, b in pts]; m = len(V_); V_ += [(q[0], q[1], q[2]-.002)]; W.mesh(V_[:m], [tuple(range(m))], c, 'trim', flip_to=(0, 0, 1), bake=False); W.mesh(V_[:m], [tuple(range(m))], c, 'trim', flip_to=(0, 0, -1), bake=False)
        W.add([extr([(a*.045+u, b*.045-h*.42+v) for a, b in ((0, 1), (.8, 0), (0, -1), (-.8, 0))], .006) for u, v in ((0, 0), (-.085, .045), (.085, .045), (-.085, -.05), (.085, -.05))], CR, 'trim', at=(q[0], q[1], q[2]+.004), res=.3, bake=False)
def vom_hoa(x, y, z, w, h, nen, hoa, tim):   # bảng vòm kết hoa trên nóc thuyền (không chữ)
    n = 13; top = [(w/2*math.cos(t), h*.30+h*.70*math.sin(t)) for t in np.linspace(0, math.pi, n)]; W.add([extr([(-w/2, 0), (w/2, 0)]+top, .05)], nen, 'trim', at=(x, y, z), res=.5)
    dots(W, [(x+a*.93, y+.02+b*.93, z+.045) for a, b in top]+[(x+q, y+.05, z+.045) for q in np.linspace(-w*.45, w*.45, 9)], .042, hoa); 
    for a in np.linspace(0, PI2, 9)[:-1]: W.add([ell((x+math.cos(a)*.105, y+h*.50+math.sin(a)*.105, z+.035), .062, .034, .016, (0, 0, math.degrees(a)))], tim, 'trim', res=.32)
    W.add([ell((x, y+h*.50, z+.045), .058, .058, .02)], YE, 'trim', res=.34); [W.add([ell((x+s*w*.30, y+h*.36, z+.035), .07, .035, .016, (0, 0, s*28)), ell((x+s*w*.22, y+h*.26, z+.035), .06, .03, .016, (0, 0, -s*22))], '#5cb85c', 'trim', res=.32) for s in (-1, 1)]
def thuyen(x, z, s=1.0, than_=RE, soc=YE, mai=('#fff4dc', '#f0588c'), nen='#2fa8b4', hoa=OR, tim=PK, y=WY, ban=True, ds=16):   # thuyền đáy bằng có mái cong
    L = 1.45*s; W.add([extr([(-L, .34*s), (-L*.82, -.10*s), (L*.82, -.10*s), (L, .34*s), (L*.93, .34*s), (L*.90, .20*s), (-L*.90, .20*s), (-L*.93, .34*s)], .92*s)], lambda P, n: mix(than_, soc, ss(-np.abs(P[:, 1]-.135*s), -.040*s, -.030*s)), 'trim', at=(x, y, z), res=.6); W.box((x, y+.205*s, z), (L*1.7, .03*s, .86*s), '#e0b078', 'wood'); zf = z+.44*s
    W.add([ell((x+q*L*.155, y+.135*s, zf+.02*s), .045*s, .045*s, .012*s) for q in np.arange(-4.5, 5, 1.5)], CR, 'trim', res=.3)
    for a in (-.92, -.31, .31, .92): [W.cyl((x+a*L*.80, y+.20*s, z+b*.40*s), .026*s, 1.02*s, soc, prof='trim', res=.35) for b in (-1, 1)]
    nu, nv = 14, 6; V_ = [(x+(-.86+1.72*u/nu)*L, y+(1.20+.24*math.sin(math.pi*v/nv))*s, z+(.52-1.04*v/nv)*s) for v in range(nv+1) for u in range(nu+1)]; F_ = [(v*(nu+1)+u, v*(nu+1)+u+1, (v+1)*(nu+1)+u+1, (v+1)*(nu+1)+u) for v in range(nv) for u in range(nu)]
    cm = lambda P, n: np.where((np.floor((P[:, 0]-W.x0-x)/(.246*s)) % 2 == 0)[:, None], hexrgb(mai[0]), hexrgb(mai[1])); W.mesh(V_, F_, cm, 'trim', flip_to=(0, 1, 0), smooth_=True); W.box((x, y+1.17*s, z+.52*s), (1.72*L, .08*s, .03*s), nen, 'trim'); dots(W, [(x+q*L, y+1.16*s, z+.545*s) for q in np.linspace(-.84, .84, 13)], .034*s, hoa)
    vom_hoa(x, y+1.20*s, z+.53*s, 1.25*s, .56*s, nen, hoa, tim)
    if ban: W.box((x, y+.52*s, z), (L*1.15, .04*s, .30*s), CR, 'trim'); [W.box((x+q*L*.42, y+.36*s, z), (.05*s, .32*s, .20*s), BL, 'trim') for q in (-1, 1)]; [W.box((x+q*L*.24, y+.46*s, z+.31*s), (.18*s, .34*s, .03*s), (YE, '#2fa8b4', PK, YE)[k % 4], 'trim') for k, q in enumerate((-2, -.7, .7, 2))]; cuc(x, y+.54*s, z, .8*s, 5)
# ── a · bến thuyền hoa
W.zone('a')
W.gfn = lambda x, z, y: y
xetin(W, -4.05, -1.35, 'be', y=-.30)
W.pier(-6.0, -2.25, -.50, .0, y=.035, posts=False); W.block(-4.0, -1.0, 1.9, .6) if 0 else None
W.paving(-2.35, 5.4, -3.6, .0, tex='paving', col='#f6e2c8', y=.035); W.deck(-2.35, 5.4, -3.6, .0, .035); W.box((-2.38, -.12, -1.8), (.14, .36, 3.7), '#c89a74', 'stone')
XR = 2.62; W.room(XR, -1.72, w=3.35, d=1.75, h=2.02, wall=('plaster', '#94e0d6'), floor=('floortile', '#ffffff'), roof=('curvedtile', '#e87a5c'), rtype='shed', back_window=[(-.85, 1.38, .72, .72)], side=.55, posts=BL, beam=BL, rh=2.75, oh=.40, ridge='#b85440', fy=.05); ZB = -3.47+.04
W.sign('Trại Nuôi Kỳ Giông', (XR-.32, 1.80, -1.34), 1.95, .34, bg='#e04c6c', edge='#a83450')
W.shelf(XR+.95, ZB+.18, .95, 1.05, .28, 2, col='#3c8ca4', fill='boxes', y=.06); W.table(XR-.05, -2.72, 1.05, .5, .56, id='ban', col='#e8bc84', leg=PK, y=.05); jar(W, XR-1.36, .05, -2.9, .20, .46, '#3c80a6'); W.hanglamp(XR+.35, 1.95, -2.5, '#ffc84a'); vz(W, XR+.22, .62, -2.72, '#5aa8c0', OR); openbook(W, XR-.22, .62, -2.66, .8); W.picture(XR+.22, 1.42, ZB, .42, .36, 'flower')
for q, c in ((-1.50, OR), (1.56, PK)): W.cyl((XR+q, .035, -1.42), .115, .22, (TE, YE)[q > 0], r2=.145, prof='trim', res=.5); cuc(XR+q, .24, -1.42, 1.05, 7, c)
# bệ đá sơn hoa đỡ bể kính của bạn axolotl hồng
XT, ZT = -.62, -1.02; W.box((XT, .24, ZT), (1.60, .42, .62), '#f8ead0', 'stone'); W.box((XT, .445, ZT), (1.68, .05, .68), TE, 'trim'); W.block(XT, ZT, .86, .36); W.mark('bean', XT, .472, ZT)
for k in range(5): xx = XT-.62+.31*k; W.add([extr([(math.cos(a)*(.085 if j % 2 == 0 else .04), math.sin(a)*(.085 if j % 2 == 0 else .04)) for j, a in enumerate(np.linspace(0, PI2, 17)[:-1])], .02)], (PK, OR, '#2fa8b4', YE, TI)[k], 'trim', at=(xx, .24, ZT+.315), res=.4)
W.mark('gia', 3.55, .047, -.62); W.clear(2.8, 4.3, -1.2, -.1)
thuyen(-.72, -4.55, 1.12, RE, YE, ('#fff4dc', PK), '#2fa8b4', OR, PK); thuyen(-4.7, -5.6, 1.05, '#3c80a6', '#ffe27a', ('#ffe27a', '#5cb85c'), PK, YE, OR, ban=False); 0
W.mesh([(-2.3, .030, -3.6), (.95, .030, -3.6), (.95, -.4, -3.6), (-2.3, -.4, -3.6)], [(0, 1, 2, 3)], '#c89a74', 'stone', flip_to=(0, 0, -1)) if 0 else None
for x in (-2.15, -1.05): W.cyl((x, .03, -3.35), .07, .55, YE, prof='trim', res=.4); W.ball((x, .62, -3.35), .085, PK, res=.4)
W.add(rods([(-2.15+1.1*t, .5-.5*t*(1-t), -3.35) for t in np.linspace(0, 1, 7)], .018, m=5), CR, res=.3)
papel((-2.35, 2.55, -1.9), (.90, 2.10, -1.48), 9, .16); W.cyl((-2.35, .03, -1.9), .045, 2.62, BL, prof='trim', res=.4); W.ball((-2.35, 2.70, -1.9), .085, YE, res=.4); W.block(-2.35, -1.9, .08)
for x, z, c in ((-1.85, -.62, OR), (4.75, -.95, YE), (5.05, -.55, OR)): cuc(x, .04, z, 1.25, 8, c)
W.barrel(4.85, -1.75, .22, .5, col='#5a9cb4', y=.035); W.lamp(5.35, -.95, 1.55, BL)
for x, z, s in ((-6.35, -3.0, 1.12), (-2.95, -8.6, 1.35), (.9, -9.2, 1.30), (5.95, -3.0, 1.15)): lieu(x, z, s)
# ── b · vườn đứng yên trên rễ cây, ô kính nhìn xuống lòng kênh
W.zone('b'); ZF, ZK, YW, YF, XL = -1.16, -2.62, 1.00, .17, 2.40; W.clear(-5.5, 5.5, -9.9, -.62)
W.box((0, .08, ZF+.02), (2*XL+.5, .17, .24), '#d8b890', 'stone'); W.box((0, YW+.03, ZF+.0), (2*XL+.4, .06, .14), TE, 'trim')
for s in (-1, 1): W.add([box((s*(XL+1.60), .52, ZF-.10), 1.55, .52, .18, .02)], '#e8d4b4', 'stone', 'stonewall', res=.6); W.box((s*(XL+1.60), 1.07, ZF-.10), (3.2, .08, .44), '#d89a70', 'stone'); W.box((s*(XL+.03), .56, ZF+.02), (.14, 1.04, .22), TE, 'trim'); W.block(s*(XL+1.6), ZF-.05, 1.6, .24)
W.block(0, ZF, XL, .20); ca = lambda P: nz3(P, 2.6, 3); nx, ny = 34, 8
gr = lambda nx_, ny_: [(v*(nx_+1)+u, v*(nx_+1)+u+1, (v+1)*(nx_+1)+u+1, (v+1)*(nx_+1)+u) for v in range(ny_) for u in range(nx_)]
W.mesh([(-XL+2*XL*u/nx, YF+(YW-YF)*v/ny, ZK) for v in range(ny+1) for u in range(nx+1)], gr(nx, ny), lambda P, n: mix(mix('#4aa4a8', '#a8e4d8', ss(P[:, 1]+ca(P)*.12, YF, YW)), '#e8fff0', ss(-np.abs(nz3(P, 4.2, 4)), -.09, -.01)*.42*ss(P[:, 1], YF+.1, YW)), 'glow', flip_to=(0, 0, 1), bake=False, smooth_=True)
W.mesh([(-XL+2*XL*u/nx, YF+.03*math.sin(u*.7+v), ZF+.02+(ZK-ZF)*v/8) for v in range(9) for u in range(nx+1)], gr(nx, 8), lambda P, n: mix(mix('#a88c60', '#d4bc88', ss(ca(P*1.6), -.4, .5)), '#f4ecc0', ss(-np.abs(nz3(P, 4.6, 6)), -.10, -.01)*.5), 'glow', flip_to=(0, 1, 0), bake=False, smooth_=True)
# mặt kênh cao ngang mép tường, chạy lùi về phía sau
W.mesh([(-5.5+11*u/40, YW+.010*math.sin(u*1.3+v*1.7), -1.42-(8.4)*(v/10)**1.5) for v in range(11) for u in range(41)], gr(40, 10), lambda P, n: mix(mix('#4aa0ac', '#8cd0c8', ss(ca(P*np.array([1, 1, 2.4])), -.5, .5)), '#f0fff4', ss(-np.abs(nz3(P*np.array([1, 1, 2.2]), 3.0, 8)), -.06, -.01)*.6), 'glow', flip_to=(0, 1, 0), bake=False, smooth_=True)
for x0, x1 in ((-5.5, -XL), (XL, 5.5)): W.mesh([(x0, YW-.02, -1.1), (x1, YW-.02, -1.1), (x1, YW-.02, -1.5), (x0, YW-.02, -1.5)], [(0, 1, 2, 3)], '#6cbcc0', 'glow', flip_to=(0, 1, 0), bake=False)
W.add(rods([(-XL+2*XL*u/36, YW+.010*math.sin(u*1.2), -1.42) for u in range(37)], .011, m=4), '#f4ffff', 'glow', res=.3, bake=False)
dat = lambda P, n: mix(mix(mix('#8a6248', '#c89464', ss(nz3(P*np.array([.6, 3.2, .6]), 3.4), -.5, .6)), '#6c4a3c', ss(np.sin(P[:, 1]*26+nz3(P, 3)*2), .6, 1)*.4), '#8cc45c', ss(n[:, 1], .5, .9)*.55)
def vuon(x0, x1, z0, z1, top=1.17): W.add([box(((x0+x1)/2, (YF+top)/2-.02, (z0+z1)/2), (x1-x0)/2, (top-YF)/2, (z0-z1)/2, .06)], dat, 'stone', res=1.0, bake=False); W.box(((x0+x1)/2, top, (z0+z1)/2), (x1-x0-.16, .03, z0-z1-.16), '#7c5440', 'stone')
vuon(.62, 5.3, -1.92, -3.55); vuon(-5.4, -2.75, -2.05, -3.5); vuon(-3.6, -.9, -5.0, -6.3); vuon(1.6, 5.2, -5.3, -6.6)
REC = lambda P, n: mix('#7a5444', '#e4b88c', ss(n[:, 0]*.4+n[:, 2]*.6+nz3(P, 9)*.3, -.5, .9))
def reb(x, z, s=1.0, n=7, sp=.55, seed=0, top=1.12):   # chùm rễ liễu từ mép vườn đâm xuống bùn
    r = random.Random(seed*11+5); pr = []
    for k in range(n):
        a = -1+2*k/(n-1); e = (x+a*sp*s+r.uniform(-.05, .05), YF-.02, z+.12+r.uniform(0, .20)); m = (x+a*sp*.75*s, .62+r.uniform(-.08, .08), z+.10+r.uniform(0, .12)); o = (x+a*.16*s, top, z+.03); R = .036*s*(1-.35*abs(a)); pr += [cap(o, m, R*1.25, R), cap(m, e, R, R*.55)]
        if k % 2: q = (m[0]+(.13 if a > 0 else -.13), .30, m[2]+.04); pr.append(cap(m, q, R*.6, R*.3))
    W.add(pr, REC, 'wood', res=.24, bake=False)
reb(1.02, -1.92, 1.0, 8, .48, 1); reb(2.02, -1.92, 1.05, 8, .50, 2); lieu(1.02, -2.12, .92, 1.15, 3.0); lieu(3.35, -2.25, 1.0, 1.15, 3.0); lieu(-4.55, -2.35, .98, 1.15, 3.0); lieu(-2.98, -2.55, .85, 1.15, 3.0)
for x in (1.62, 2.02, 2.42, 2.82): ngo(x, 1.16, -2.95+.12*math.sin(x*9), .92)
for k, x in enumerate((1.55, 1.98, 2.42, 2.86)): cuc(x, 1.15, -2.18, .95, 6, (OR, YE)[k % 2])
for x in (3.9, 4.4, 4.9): ngo(x, 1.16, -2.9, .95)
for k, x in enumerate((3.8, 4.2, 4.6, 5.0)): W.add([ell((x, 1.24, -2.25), .14, .11, .13)], lambda P, m: mix('#3f9a5c', '#d0f08c', ss(m[:, 1]+nz3(P, 20)*.4, -.3, .9)), 'foliage', res=.32)
for x in (-5.15, -4.0, -3.45): cuc(x, 1.15, -2.25, 1.05, 7, PK if x > -3.6 else OR)
for x in (-3.3, -2.6, -1.9, -1.3): cuc(x, 1.15, -5.25, 1.1, 5, (OR, YE)[int(x*3) % 2]); 
for x in (2.0, 2.6, 3.2, 3.8, 4.5): cuc(x, 1.15, -5.55, 1.1, 5, (PK, OR)[int(x*3) % 2])
for x, z, s in ((-3.5, -5.7, .95), (-1.0, -5.75, .85), (1.75, -6.0, .9), (4.9, -6.0, 1.0), (-6.0, -7.4, 1.05), (.35, -9.4, 1.1), (6.1, -7.6, 1.1)): lieu(x, z, s, .95, 3.0)
lieu(5.85, -2.75, 1.12, .2, 3.4); lieu(6.75, -3.1, 1.15, 0, 3.4)
W.box((0, .5, -9.95), (13, 1.1, .4), '#7cb45c', 'stone')
# luống cói lọc nước và tấm lưới gỗ chắn cá lạ (bên trái ô kính)
blades(W, -1.86, -1.92, 26, 1.42, .30, '#3f8a54', '#c0e078', .014, .10, y=YF); [W.add([ell((-1.86+a, 1.42+b, -1.92+c), .026, .095, .026)], '#a8683c', res=.32) for a, b, c in ((-.22, .06, .05), (-.05, .15, 0), (.13, .02, .06), (.25, .12, -.05))]
[W.box((-2.24, .60, -1.36-.16*k), (.035, .92, .035), '#c8925c', 'wood') for k in range(7)]; [W.box((-2.24, y, -1.84), (.03, .03, 1.04), '#e0b078', 'wood') for y in (.34, .55, .76, 1.03)]
dacum(W, -.75, -2.30, .16, '#a8a890', 3) if 0 else W.add([ell((x, YF+.03, z), a, a*.6, a*.8) for x, z, a in ((-.98, -2.30, .15), (-.78, -2.18, .09), (-.05, -2.42, .11), (2.18, -1.45, .09), (.42, -2.32, .10))], lambda P, n: mix('#7c8c80', '#d0d8bc', ss(n[:, 1]+nz3(P, 9)*.3, -.4, .9)), 'stone', res=.5)
def thuysinh(x, y, z, h, n=5, s=1.0, dn=7):   # cây thủy sinh nước ngọt: thân mềm, lá nhỏ mọc vòng
    r = W.rs; V_, F_ = [], []
    for k in range(n):
        bx, bz, ph, H = x+r.uniform(-.16, .16)*s, z+r.uniform(-.08, .08)*s, r.uniform(0, 6), h*r.uniform(.7, 1.1); p = lambda t: (bx+.10*s*math.sin(ph+t*4)*t, y+H*t, bz)
        for q in range(int(3+H*dn)):
            o = p((q+.6)/(3+H*dn)); [leaf(V_, F_, o, a+q*.7, .085*s, .020*s, .35, .25, 2) for a in (0, 2.1, 4.2)]
    W._two(V_, F_, lambda P, m: mix('#2f7c50', '#a8e068', ss(P[:, 1]-y+nz3(P, 6)*.2, 0, h)))
thuysinh(-1.15, YF, -2.38, .52, 4, 1.1, 5); thuysinh(.32, YF, -2.45, .60, 4, 1.1, 5); thuysinh(-.38, YF, -2.50, .40, 3, 1.1, 5)
for x, z in ((-.62, -1.85), (.10, -2.15), (-1.35, -3.0), (-.35, -3.4)): W.add([cyl((x+a, YW+.012, z+b), (x+a, YW+.022, z+b), .12, n=11) for a, b in ((0, 0), (.21, .08), (.10, -.17))], lambda P, n: mix('#4ca45c', '#b4e47c', ss(nz3(P, 7), -.4, .6)), 'foliage', res=.8, bake=False)
W.add([ell((-.62, YW+.07, -1.80), .045, .06, .045), ell((-.33, YW+.06, -3.35), .05, .065, .05)], '#fff0f6', res=.4)
# xuồng nhỏ chở hoa, bên bờ vườn xa
W.add([extr([(-.85, .20), (-.68, -.06), (.68, -.06), (.85, .20)], .40)], BL, 'trim', at=(-.10, YW+.04, -4.15), res=.6); W.box((-.10, YW+.25, -4.15), (1.55, .03, .44), YE, 'trim'); [cuc(-.10+q*.33, YW+.20, -4.12, 1.0, 7, (OR, PK, YE, OR)[k]) for k, q in enumerate((-1.5, -.5, .5, 1.5))]
co = lambda x, y, z, s, f: (W.add([ell((x, y+.34*s, z), .15*s, .085*s, .07*s, (0, 0, f*18)), cap((x+f*.11*s, y+.38*s, z), (x+f*.13*s, y+.52*s, z), .035*s, .022*s), cap((x+f*.13*s, y+.52*s, z), (x+f*.07*s, y+.64*s, z), .022*s, .020*s), ell((x+f*.09*s, y+.68*s, z), .045*s, .035*s, .032*s)], '#ffffff', 'trim', res=.42), W.add([cap((x+f*.12*s, y+.68*s, z), (x+f*.27*s, y+.65*s, z), .014*s, .004*s)], YE, res=.4), W.add([rod((x+q, y, z), (x+q, y+.28*s, z), .009*s) for q in (-.02*s, .03*s)], '#4a5a6c', res=.3))   # cò trắng đứng xa
co(-2.0, 1.17, -5.15, .85, 1)
W.sign('Chỉ ngắm qua kính', (-3.95, .66, -.80), 1.42, .32, bg=RE, edge='#a83c34', post=True); W.sign('Vườn đứng yên', (3.98, .66, -.80), 1.30, .32, bg=TE, edge='#1f5a6c', post=True)
cuc(-4.95, .02, -.55, 1.3, 8); cuc(5.05, .02, -.55, 1.3, 8, YE); wbasket(W, -3.0, -.62, .17, .2, fill=OR) if 0 else None
for s in (-1, 1): leafy(W, [(s*5.55+a, b, -1.35+c) for a, b, c in ((-.2, .35, .1), (.25, .4, 0), (0, .85, -.2), (.4, .9, -.6), (.1, 1.2, -1.0), (.5, .6, -1.4), (.3, 1.1, -2.2))], .48, ('#2a7c58', '#9cd464'), res=.36); W.block(s*5.6, -1.5, .55, .8)
# ── c · dưới lòng kênh: hai bờ vườn thả rèm rễ, gò đất mềm viền hoa
W.zone('c'); W.sea(-6.2, 44, sand=('#7cacb4', '#a8ccc8', '#5c94ac')); W.zone('c'); congbong(W, -5.0, col='#6cb468')
def bo_(x, z, w, h, d): W.add([box((x, h/2-.1, z), w/2, h/2+.1, d/2, .22), ell((x-w*.36, h*.42, z+d*.42), w*.22, h*.46, .30), ell((x+w*.20, h*.36, z+d*.42), w*.28, h*.44, .34)], lambda P, n: mix(mix('#5a4844', '#9c7858', ss(nz3(P*np.array([.7, 2.4, .7]), 2.2)+n[:, 1]*.3, -.5, .7)), '#7cb468', ss(nz3(P, 3, 7)+n[:, 1]*.5, .45, 1.0)*.7), 'stone', res=.42)
def rem(x, z, s=1.0, n=9, sp=1.1, H=3.3, seed=0):   # rèm rễ liễu to nhìn từ dưới nước
    r = random.Random(seed*5+1); pr = []
    for k in range(n):
        a = -1+2*k/(n-1); o = (x+a*.35*s, H, z); m = (x+a*sp*.8*s, H*.52+r.uniform(-.2, .2), z+.18+r.uniform(0, .2)); e = (x+a*sp*s+r.uniform(-.1, .1), -.05, z+.25+r.uniform(0, .45)); R = .092*s*(1-.35*abs(a)); pr += [cap(o, m, R*1.3, R), cap(m, e, R, R*.6)]
        if k % 2 == 0: pr.append(cap(m, (m[0]+r.choice((-1, 1))*.35*s, .55, m[2]+.12), R*.6, R*.28))
        W.block(e[0], e[2], .09) if e[2] > -2.6 else None
    W.add(pr, REC, 'wood', res=.25)
bo_(-4.7, -3.4, 2.6, 2.9, 1.5); bo_(4.9, -3.4, 2.6, 2.9, 1.5); rem(-4.25, -2.45, 1.0, 9, 1.05, 3.1, 1); rem(4.45, -2.45, 1.0, 9, 1.05, 3.1, 2)
ZC = -1.75; W.add([ell((0, -.02, ZC), 1.95, .27, 1.12)], lambda P, n: mix(mix('#8c9c8c', '#d8d4b0', ss(n[:, 1]+nz3(P, 4)*.3, .1, 1)), '#f4f4d8', ss(-np.abs(nz3(P, 4.4, 6)), -.09, -.01)*.45), 'stone', res=.9); W.block(0, ZC, 1.92, 1.08); W.mark('be', 0, .235, ZC)
for k, a in enumerate(np.linspace(0, PI2, 23)[:-1]): W.add([ell((math.cos(a)*1.95, .04, ZC+math.sin(a)*1.12),    .19, .11, .13, (0, -math.degrees(a), 0))], ('#6c98a4', '#c8d4c0', '#8cb4b0')[k % 3], 'stone', res=.3)
def nenc(z, h, c0, c1, n, x0=-6.0, x1=28):   # vườn xa mờ trong nước: khối đất treo rễ
    r = random.Random(int(z*7)); zs, W.zn, xs, W.x0 = W.zn, 'all', W.x0, 12.5
    for k in range(n):
        x = x0+(x1-x0)*(k+.2+.6*r.random())/n; w = r.uniform(1.1, 1.8)*h/1.4
        if -2.1 < x < 2.1 and z > -7: continue
        W.add([ell((x, h*1.75, z), w, h*.62, .8)]+[cap((x+a*w*.7, h*1.5, z+.2), (x+a*w*.95, -.1, z+.3+r.uniform(0, .3)), .085*h, .05*h) for a in np.linspace(-1, 1, 5)], lambda P, m: mix(c0, c1, ss(m[:, 1]+P[:, 1]*.2, -.6, 1.3)), 'stone', res=.16, bake=False)
    W.zn, W.x0 = zs, xs
nenc(-5.6, 1.35, '#3a7ca8', '#74bccc', 7); nenc(-9.2, 2.0, '#5aa0c0', '#94ccdc', 5)
dun(W, 0, -3.9, 5.2, .62, 1.2, '#a4d4d0', '#5c9cb0'); dun(W, 6.8, -2.7, 3.2, .6, 1.1, '#a8c8b4', '#6c9ca4'); dun(W, -6.0, -2.9, 2.4, .5, 1.0, '#a8c8b4', '#6c9ca4')
# đáy thuyền sơn màu và bè hoa trôi phía trên
W.add([extr([(-1.65, .40), (-1.35, 0), (1.35, 0), (1.65, .40)], 1.0)], lambda P, n: mix('#3c80b4', YE, ss(-np.abs(P[:, 1]-.23), -.06, -.045)), 'trim', at=(.35, 2.92, -4.5), res=.6); W.add([rod((-1.65, 3.6, -4.2), (-1.0, 1.9, -4.1), .035, m=6)], '#e0b078', 'wood', res=.4)
for x, z in ((-2.0, -3.6), (2.45, -4.3), (-1.5, -4.9), (3.0, -3.3)): W.add([cyl((x+a, 3.05+c, z+b), (x+a, 3.09+c, z+b), .30, n=13) for a, b, c in ((0, 0, 0), (.48, .15, .04), (.2, -.4, .02))], '#5cac60', 'foliage', res=.7, bake=False); W.add(rods([(x, 3.05, z), (x+.06, 2.75, z), (x+.02, 2.45, z)], .018, m=4)+rods([(x+.48, 3.05, z+.1), (x+.42, 2.70, z+.1)], .016, m=4), '#a8c878', res=.3, bake=False)
W.sign('Mang khẽ động', (3.75, .80, -.72), 1.25, .32, bg=OR, edge='#b8602c', post=True) if 0 else W.sign('Nhìn lâu mới hiểu', (3.95, .80, -.72), 1.35, .32, bg=TE, edge='#1f5a6c', post=True); W.mark('nhom', -2.85, .0, -.45)
for x, z, h in ((-3.35, -1.65, 1.0), (3.25, -1.75, 1.05), (-2.35, -2.95, .9), (2.55, -2.95, 1.0), (5.7, -1.1, .85), (-4.3, -1.0, .6), (.1, -3.3, .5)): thuysinh(x, -.02, z, h, 3, 2.7, 2.2)
for x, z in ((-3.8, 1.2), (4.7, .95), (-.6, 1.32), (2.5, 1.28)): cobien(W, x, z, .30, 12, ('#3c8c54', '#b8e478'))
dacum(W, 4.95, -1.35, .30, '#9cb4ac', 3); dacum(W, -4.0, .95, .20, '#9cb4ac', 3) if 0 else None
for x, z, c in ((-2.2, 1.2, '#c88a5c'), (1.4, 1.28, '#e0b888'), (3.5, 1.15, '#a8785c')): vooc(W, x, z, .10, c)
# cành rễ lớn dốc lên bờ (chỗ bạn họ hàng bò lên)
W.mesh([], [], '#fff') if 0 else None
# ── chung
W.zone('all', 0); W.clear(2.5, 9, -60, -9.8)
for x in (-7.2, 5.95): cuc(x, .0, 1.35, 1.2, 8)
forest_dry(W, .55); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
