import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch26', zones=dict(a=-12.5, b=0, c=12.5), theme='savanna', seed=26, path='dirt', theme_over=dict(ground=['#d47a54', '#e69a70', '#bc6246'], far=['#b0ae74', '#d8cc90'], edge='#e8a078', hill=.42, density=.42, grass=['#fff0b4', '#f4d47c', '#d4ac58', '#a88448'], bark=['#645e88', '#8c7a96', '#bca0a4'], mount=['#7488bc', '#9cb0d8', '#d4dcec'])); W_init(W)
add0 = W.add; W.add = lambda prims, col, prof='prop', tex=None, **k: add0(prims, col, prof, tex, **({**k, 'smooth_': 180} if k.get('smooth_') is None and k.get('res', .42) < .4 else k))   # mảnh nhỏ: bỏ cạnh gãy cho nhẹ
CR, BL, TE, RE, YE, OC, BRK, DA = '#fff6e2', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#f2c890', '#c8643e', '#b0b0cc'
GAI = ('#4f7c5c', '#a4bc78')
def bui(x, z, s=.5, c=GAI, blk=True): y = W.h(W.x0+x, z); leafy(W, [(x-.5*s, y+.28*s, z), (x+.5*s, y+.30*s, z), (x, y+.60*s, z-.1*s), (x+.1*s, y+.26*s, z+.3*s)], .46*s, c, res=.32); W.clear(x-.8*s, x+.8*s, z-.4*s, z+.5*s); blk and W.block(x, z, .75*s, .4*s)
def gaikho(x, z, s=.6):   # bụi gai: cành mảnh tỏa tròn, vài chùm lá
    y = W.h(W.x0+x, z); r = W.rs; pr = []
    for k in range(9):
        a = PI2*k/9+r.uniform(-.2, .2); u = r.uniform(.5, .85); e = (x+math.cos(a)*u*s, y+r.uniform(.45, .95)*s, z+math.sin(a)*u*.6*s); pr += [cap((x, y, z), e, .020*s, .010*s)]; pr += [cap(tuple(np.array((x, y, z))*(1-t)+np.array(e)*t), tuple(np.array((x, y, z))*(1-t)+np.array(e)*t+np.array([.10*s*q, .10*s, .05*s])), .010*s, .004*s) for t, q in ((.55, 1), (.8, -1))]; W.add([ell(e, .15*s, .08*s, .12*s)], lambda P, n: mix('#6c8c5c', '#c8cc84', ss(n[:, 1], -.4, .8)), 'foliage', res=.2, bake=False)
    W.add(pr, '#a08478', 'wood', res=.2, bake=False); W.clear(x-.3*s, x+.3*s, z-.3*s, z+.3*s); W.block(x, z, .45*s, .3*s)
def loha(x, z, s=.5, hoa=2):   # lô hội: lá dày nhọn xanh lam, ngồng hoa đỏ cam
    y = W.h(W.x0+x, z)
    for k in range(13): a = PI2*k/13*2.4; t = .35+.6*(k/13); W.add([cyl((x+math.cos(a)*.05*s, y+.04*s, z+math.sin(a)*.05*s), (x+math.cos(a)*t*.62*s, y+(1.05-t)*.80*s+.10*s, z+math.sin(a)*t*.50*s), .075*s, .008*s, n=6)], lambda P, n: mix('#4a8c8c', '#a8d4b8', ss(n[:, 1], -.4, .9)), 'foliage', res=.3)
    for k in range(hoa): u = (k-(hoa-1)/2)*.22*s; W.add([rod((x+u*.3, y+.2*s, z), (x+u, y+1.05*s, z), .016*s, m=4)], '#8c7a5c', res=.3); W.add([ell((x+u, y+1.18*s, z), .055*s, .19*s, .055*s)], lambda P, n, y=y: mix('#f04c34', '#ffb44c', ss(P[:, 1]-y, 1.02*s, 1.34*s)), res=.3)
    W.clear(x-.5*s, x+.5*s, z-.4*s, z+.45*s); W.block(x, z, .42*s, .36*s)
def co(x0, x1, z, n, s=.6): [coto(W, x0+(x1-x0)*(k+.5)/n+W.rs.uniform(-.1, .1), z+W.rs.uniform(-.12, .12), s*W.rs.uniform(.8, 1.2), '#c89c50', '#fff0b8', 13) for k in range(n)]
def coc(p, y1, r=.035, col='#9a6c48'): W.add([cap(p, (p[0], y1, p[2]), r*1.1, r)], col, 'wood', res=.35)
def linhduong(x, z, s=.7, f=1, col='#e0a468'):
    y = W.h(W.x0+x, z); X = lambda q: x+q*f*s; Y = lambda q: y+q*s; W.add([ell((X(0), Y(.62), z), .34*s, .17*s, .13*s), cap((X(.28), Y(.68), z), (X(.42), Y(.95), z), .07*s, .05*s), ell((X(.50), Y(1.0), z), .12*s, .06*s, .05*s)]+[cap((X(a), Y(.55), z+b*.05*s), (X(a*1.05), Y(0), z+b*.06*s), .035*s, .022*s) for a in (-.24, .24) for b in (-1, 1)], lambda P, n: mix('#fff0d8', col, ss(n[:, 1], -.5, .0)), 'distant', res=.28, bake=False); W.add([cap((X(.44), Y(1.04), z+b*.03*s), (X(.32), Y(1.34), z+b*.07*s), .016*s, .008*s) for b in (-1, 1)], '#4a3a40', 'distant', res=.2, bake=False)
def nguavan(x, z, s=.8, f=1):
    y = W.h(W.x0+x, z); X = lambda q: x+q*f*s; Y = lambda q: y+q*s; st = lambda P, n: mix('#fffaf0', '#4a4454', ss(np.sin((P[:, 0]-x)*26/s+(P[:, 1]-y)*6/s), -.1, .3)); W.add([ell((X(0), Y(.66), z), .42*s, .22*s, .17*s), cap((X(.32), Y(.74), z), (X(.52), Y(1.02), z), .12*s, .09*s), ell((X(.64), Y(1.02), z), .17*s, .085*s, .075*s)]+[cap((X(a), Y(.55), z+b*.07*s), (X(a*1.05), Y(0), z+b*.08*s), .05*s, .035*s) for a in (-.28, .28) for b in (-1, 1)], st, 'distant', res=.34, bake=False)
def gach(x, z, nx, ny, y=0, c=BRK, d=.15, gap=1.0):   # chồng gạch đất phơi nắng
    for j in range(ny):
        for i in range(nx-(j % 2)): W.box((x+(i-(nx-1)/2+.5*(j % 2))*.27, y+.055+j*.112, z), (.245, .10, d), ('#d87c50', c, '#e89464')[(i*2+j) % 3], 'prop')
    W.block(x, z, nx*.135, d/2+.02); W.clear(x-nx*.14, x+nx*.14, z-.15, z+.15)
def chum(x, y, z, s, c0, c1): W.add([lathe(curve([(0, 0), (.13*s, 0), (.22*s, .16*s), (.17*s, .33*s), (.10*s, .40*s), (.13*s, .46*s), (.10*s, .46*s), (0, .40*s)], 4), (x, y, z), n=14)], lambda P, n: mix(c0, c1, ss(-np.abs(((P[:, 1]-y)/s*16) % 2-1), -.45, -.25)*((P[:, 1]-y)/s > .12)*((P[:, 1]-y)/s < .31)), res=.5); W.block(x, z, .22*s)
def nhavom(x, z, R, H, cua=True, col=OC):   # nhà vòm đất: thân tròn xoay, dải hoa văn tam giác, cửa vòm xanh
    pf = [(R*math.sqrt(max(0, 1-(y/H)**2.3)), y) for y in np.linspace(0, H, 16)]; r_ = lambda y: R*math.sqrt(max(0, 1-(y/H)**2.3)); q = lambda a, y, e=.012: (x+math.cos(a)*(r_(y)+e), y, z+math.sin(a)*(r_(y)+e))
    m = 44; V_ = [(x+math.cos(PI2*k/m)*r, y, z+math.sin(PI2*k/m)*r) for r, y in pf for k in range(m)]; W.mesh(V_, [(j*m+k, j*m+(k+1) % m, (j+1)*m+(k+1) % m, (j+1)*m+k) for j in range(15) for k in range(m)], lambda P, n: mix(col, '#fbe0b0', ss(P[:, 1]+nz3(P, 3)*.3, .2, H)), 'architecture', 'plaster', flip_to=None, smooth_=True) if 0 else W.add([lathe(pf+[(0, H)], (x, 0, z), n=m)], lambda P, n: mix(mix(col, '#d89c68', ss(-P[:, 1], -.35, -.0)*.7), '#ffe8bc', ss(P[:, 1]+nz3(P, 3)*.25, .3, H)*.8), 'architecture', 'plaster', res=1.0)
    def tg(y0, y1, n, c, up=True, e=.014):   # hàng tam giác
        V_, F_ = [], []
        for k in range(n):
            a = .12+(math.pi-.24)*k/n; b = .12+(math.pi-.24)*(k+1)/n; mm = (a+b)/2; i = len(V_); V_ += [q(a, y0 if up else y1, e), q(b, y0 if up else y1, e), q(mm, y1 if up else y0, e)]; F_.append((i, i+1, i+2))
        W.mesh(V_, F_, c, 'trim', flip_to=(0, .15, 1), bake=False)
    def vach_(y0, y1, c, e=.010, n=40): V_ = [q(.02+(math.pi-.04)*k/n, yy, e) for k in range(n+1) for yy in (y0, y1)]; W.mesh(V_, [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(n)], c, 'trim', flip_to=(0, .15, 1), bake=False)
    k = H/2.15; vach_(0, .12*k, BRK); vach_(1.18*k, 1.50*k, CR); tg(1.20*k, 1.34*k, 22, BL); tg(1.34*k, 1.48*k, 22, RE, False); vach_(1.52*k, 1.57*k, TE); vach_(.34*k, .60*k, CR); tg(.36*k, .58*k, 20, TE)
    vach_(1.86*k, 1.90*k, BL); W.add([cyl((x, H-.03, z), (x, H+.10, z), .12, .10, n=14)], BRK, res=.5); W.add([lathe([(0, 0), (.20, 0), (0, .16)], (x, H+.10, z), n=16)], BL, res=.5)
    W.block(x, z, R*.98, R*.94); W.clear(x-R, x+R, z-R, z+R)
    if cua:   # khung cửa nhô ra trước
        zf = z+r_(.4)+.02; ar = lambda w, h: [(-w, 0), (w, 0)]+[(w*math.cos(a), h-w+w*math.sin(a)) for a in np.linspace(0, math.pi, 13)]; W.add([extr(ar(.44, 1.12), .30)], CR, 'architecture', 'plaster', at=(x, 0, zf-.10), res=.7); W.add([extr(ar(.33, 1.0), .06)], BL, 'trim', at=(x, 0, zf+.05), res=.6); [W.box((x+a, .46, zf+.085), (.020, .88, .012), '#6cb0cc', 'trim') for a in (-.165, 0, .165)]; W.ball((x+.22, .50, zf+.105), .032, YE, res=.4); W.block(x, zf-.08, .45, .16)
        for s_ in (-1, 1): a = math.pi/2-s_*.62; o = q(a, .92*k, .02); d = np.array([math.cos(a), .25, math.sin(a)]); d /= np.linalg.norm(d); W.add([cyl(tuple(np.array(o)-d*.05), tuple(np.array(o)+d*.02), .17, n=22)], CR, 'trim', res=.6); W.add([cyl(tuple(np.array(o)), tuple(np.array(o)+d*.035), .125, n=20)], BL, 'trim', res=.6)
W.zone('all', 0); W.water(-4.2, 21, -8.8, -5.4, y=-.10, shore=1.0)
# ── a · xưởng gạch đất: hai nhà vòm, chong chóng, bạt xanh
W.zone('a')
xetin(W, -4.15, -1.1); nhavom(-.75, -3.0, 1.32, 2.12); nhavom(1.05, -3.75, .92, 1.52, False, '#f0b888')
W.sign('Xưởng Gạch Đất', (-.75, 1.42, -1.50), 1.62, .34, bg=BL, edge='#2c6080')
for s in (-1, 1): coc((-.75+s*.70, 0, -1.56), 1.52, .032, '#a8744c')
W.box((-.75, 1.60, -1.56), (1.60, .05, .05), '#a8744c', 'wood')
HX, HZ = 2.05, -2.25   # bạt che bàn dựng mô hình
[coc((HX+a*.80, 0, HZ+b*.50), 1.50 if b > 0 else 1.74, .034, CR) for a in (-1, 1) for b in (-1, 1)]; Vs = [(HX+u*.96, 1.52+.24*v-.10*math.cos(u*1.5), HZ+.62-1.24*v) for v in np.linspace(0, 1, 6) for u in np.linspace(-1, 1, 13)]; Fs = [(j*13+i, j*13+i+1, j*13+i+14, j*13+i+13) for j in range(5) for i in range(12)]
sc = lambda P, n: mix('#fff6e2', '#4a98b8', ss(np.sin((P[:, 0]-HX)*13), -.08, .08)); W.mesh(Vs, Fs, sc, 'trim', flip_to=(0, 1, 0), bake=False); W.mesh([(a, b-.02, c) for a, b, c in Vs], Fs, sc, 'trim', flip_to=(0, -1, 0), bake=False)
W.table(HX, HZ-.05, 1.25, .60, .56, id='ban', col='#e0b078', leg=BL)
for x, r, h in ((-.30, .17, .26), (.0, .12, .18)): W.add([lathe([(r*math.sqrt(max(0, 1-(y/h)**2.3)), y) for y in np.linspace(0, h, 9)], (HX+x, .56, HZ-.05), n=16)], OC, res=.4); W.add([ring((HX+x, .56+h*.55, HZ-.05), r*.86, .010)], BL, res=.4); W.add([ell((HX+x, .60, HZ-.05+r*.94), .035, .06, .012)], BL, res=.4)
W.box((HX+.36, .575, HZ+.02), (.34, .015, .26), '#f8f4e8', 'trim', rot=(0, 14, 0)); [W.add([rod((HX+.26+k*.06, .588, HZ-.04), (HX+.29+k*.06, .588, HZ+.08), .006, m=4)], BL, res=.25) for k in range(4)]
gach(-2.42, -2.0, 4, 5); gach(.70, -1.50, 3, 2)
W.add([cyl((1.62, .0, -1.12), (1.62, .07, -1.12), .34, .36, n=24)], '#e8a878', 'stone', res=.7); W.add([cyl((1.62, .055, -1.12), (1.62, .075, -1.12), .29, n=24)], '#a04c38', 'trim', res=.6); W.add([ell((1.60, .08, -1.14), .15, .05, .12)], '#b85c40', res=.5); W.add([cap((1.72, .12, -1.12), (1.92, .38, -1.02), .018, .014)], '#a8744c', 'wood', res=.4); W.block(1.62, -1.12, .38)   # hố trộn đất
chum(.35, 0, -2.05, .95, BL, CR); chum(-1.95, 0, -1.55, .80, TE, YE); W.barrel(2.95, -2.85, .24, .56, BL)
W.mark('gia', 3.55, .012, -.62); W.clear(2.8, 4.3, -1.2, -.1); W.mark('thapa', 4.9, W.h(-7.6, -3.7)-.02, -3.7); W.block(4.9, -3.7, .85, .75); W.clear(4.0, 5.8, -4.4, -2.8)
for k, (x, z, h) in enumerate(((2.95, -3.6, 2.35), (-2.05, -3.95, 2.45), (7.3, -2.5, 1.55), (-6.4, -2.6, 1.9))): y = W.h(W.x0+x, z); coc((x, y, z), y+h, .032, CR); W.mark(f'gio{k+1}', x, y+h-.03, z+.05); W.block(x, z, .08)
W.bunting((-.75, 2.10, -3.0+1.0), (2.95, 1.9, -3.6), 9, .20) if 0 else None
acacia(W, -5.6, -4.6, 1.2); acacia(W, 6.4, -5.0, 1.15); gaikho(5.9, -1.3, .60); loha(4.75, -1.75, .62); loha(-2.95, -1.15, .42, 1) if 0 else None; loha(-6.0, -1.2, .6, 2); bui(3.65, -4.2, .6); bui(-3.4, -3.9, .7); dacum(W, 6.7, -3.4, .5, DA)
co(-6.4, -2.9, -3.3, 6, .52); co(3.0, 4.2, -2.4, 3, .42); co(5.6, 6.7, -2.6, 3, .5); co(-2.9, 3.8, -5.0, 7, .55); co(-6.2, -5.2, -.7, 2, .36)
# ── b · đồng tháp: ngôi tháp lớn sau dây chăn, kính lúp trên giá
W.zone('b')
def dat(x, z, rx, rz, y=.018, c0='#c46844', c1='#dc8a60'):
    m = 40; q = [(x, y, z)]+[(x+rx*k*math.cos(a)*(1+.05*math.sin(5*a)), y if k < 1 else -.01, z+rz*k*math.sin(a)*(1+.06*math.sin(4*a+1))) for k in (.5, .86, 1.0) for a in np.linspace(0, PI2, m+1)[:-1]]
    f = [(0, 1+i, 1+(i+1) % m) for i in range(m)]+[(1+m*j+i, 1+m*j+(i+1) % m, 1+m*(j+1)+(i+1) % m, 1+m*(j+1)+i) for j in range(2) for i in range(m)]; W.mesh(q, f, lambda P, n: mix(c0, c1, ss(nz3(P, 2.2, 3), -.6, .7)), 'trim', flip_to=(0, 1, 0), smooth_=True); W.clear(x-rx, x+rx, z-rz*.86, z+rz*.86)
dat(1.0, -2.75, 2.05, 1.35); W.mark('thapb', 1.0, .015, -2.85); W.block(1.0, -2.85, 1.12, 1.0); W.clear(-.6, 2.6, -4.1, -1.2)
for k, x, z, s in ((2, -5.2, -4.3, 4.4), (3, 5.5, -4.5, 4.8)): W.mark(f'thapb{k}', x, W.h(x, z)-.03, z); W.block(x, z, .2*s, .19*s); W.clear(x-.22*s, x+.22*s, z-.2*s, z+.24*s)
KX, KY, KZ, KR = -2.05, 1.0, -1.55, .66   # kính lúp lớn trên giá gỗ
W.add([ring((KX, KY, KZ), KR, .062, 'z', n=40)], YE, 'trim', res=.42); W.add([ring((KX, KY, KZ+.045), KR-.035, .020, 'z', n=40)], '#fff0b4', 'trim', res=.3); W.add([cyl((KX, KY, KZ-.16), (KX, KY, KZ-.14), KR, n=44)], '#9a5038', 'trim', res=.9)
for s in (-1, 1): W.add([cap((KX+s*(KR+.05), KY, KZ), (KX+s*(KR+.16), .02, KZ+.14), .040, .045), cap((KX+s*(KR+.05), KY, KZ), (KX+s*(KR+.12), .02, KZ-.36), .036, .042)], '#a8744c', 'wood', res=.45); W.ball((KX+s*(KR+.06), KY, KZ), .075, BL, res=.5); W.block(KX+s*(KR+.12), KZ-.05, .12, .28)
W.box((KX, .22, KZ+.06), (1.52, .06, .06), '#a8744c', 'wood'); W.block(KX, KZ-.05, KR+.1, .14); W.mark('kinhlup', KX, KY, KZ-.03); W.clear(KX-1, KX+1, KZ-.5, KZ+.3)
W.sign('Kính Lúp Đồng Cỏ', (KX, .15, KZ+.115), 1.05, .20, bg=TE, edge='#2f6664')
PX = [-.55, .55, 1.65, 2.75, 3.85]; [coc((x, 0, -1.02), .56, .040, '#c8a47c') for x in PX]; [W.ball((x, .60, -1.02), .055, (BL, YE)[k % 2], res=.4) for k, x in enumerate(PX)]
for a, b in zip(PX[:-1], PX[1:]): W.add([tube([(a+(b-a)*t, .50-.11*math.sin(math.pi*t), -1.02) for t in np.linspace(0, 1, 9)], .016)], '#fff0cc', res=.3)
W.block(1.65, -1.02, 2.25, .06); W.clear(-.7, 4.0, -1.1, -.94); W.sign('Đứng ngắm thôi nhé', (4.35, .80, -1.12), 1.35, .32, bg=RE, edge='#a83c34', post=True)
W.box((1.0, .17, -1.50), (.80, .34, .34), '#d8ac74', 'wood'); W.box((1.0, .355, -1.50), (.88, .03, .40), BL, 'trim'); W.block(1.0, -1.50, .44, .2); W.mark('hop', 1.0, .37, -1.50)
acacia(W, -3.2, -4.9, 1.25); acacia(W, 3.6, -5.0, 1.2); gaikho(-4.1, -1.7, .7); gaikho(5.1, -2.2, .65); loha(-6.2, -1.3, .62); loha(6.3, -1.45, .62); bui(-1.2, -4.8, .6); bui(6.7, -3.0, .7); dacum(W, -6.6, -2.6, .5, DA); dacum(W, 4.3, -2.7, .36, DA)
co(-4.6, -2.9, -2.8, 4, .55); co(-1.3, -.4, -3.9, 2, .5); co(2.7, 4.4, -3.8, 3, .55); co(-6.3, -5.0, -.65, 2, .36); co(5.2, 6.6, -.7, 2, .34); [coto(W, x, -5.05+.08*(k % 2), .52, '#4c9468', '#b4dc7c', 14) for k, x in enumerate(np.linspace(-1.9, 2.6, 8))]
# ── c · sân khấu vòm đất: nền trời vẽ trong lòng vòm
W.zone('c'); ZM = -1.95
m = 48
for h0, h1, rx, rz, c0, c1 in ((0, .06, 2.05, 1.12, '#a8543c', '#e8a074'), (.06, .12, 1.80, .92, BRK, '#f2b484')):
    O = [(rx*math.cos(a), rz*math.sin(a)) for a in np.linspace(0, PI2, m+1)[:-1]]; V_ = [(x, h0, ZM+z) for x, z in O]+[(x, h1, ZM+z) for x, z in O]+[(0, h1, ZM)]; W.mesh(V_, [(i, (i+1) % m, m+(i+1) % m, m+i) for i in range(m)], c0, 'stone', flip_to=(0, 0, 1)); W.mesh(V_, [(m+i, m+(i+1) % m, 2*m) for i in range(m)], lambda P, n, c1=c1: mix(c1, '#ffd4a8', ss(nz3(P, 2.6), -.5, .7)*.5), 'stone', flip_to=(0, 1, 0))
for k, a in enumerate(np.linspace(0, PI2, 41)[:-1]): W.add([box((math.cos(a)*1.94, .072, ZM+math.sin(a)*1.03), .095, .022, .050, .012, (0, -math.degrees(math.atan2(math.sin(a)*1.94, math.cos(a)*1.03))+90, 0))], (BRK, '#f0a070', BL, '#f0a070')[k % 4], res=.35)
W.block(0, ZM, 1.98, 1.02); W.mark('be', 0, .12, ZM); W.mark('mo', 0, .12, -1.62); W.mark('nhom', -2.75, 0, -.62); W.clear(-2.1, 2.1, -3.6, -.8)
VR, VH, VZ, VD = 2.12, 2.82, -2.95, .85   # vòm: nửa quả trứng rỗng, miệng quay ra trước
def vo(u, v, e=0): a = math.pi*u; r = v; return ((VR+e)*math.cos(a)*r, (VH+e)*math.sin(a)*r, VZ-(VD+e)*math.sqrt(max(0, 1-r*r)))
nu, nv = 32, 8; vs = [math.sin(math.pi/2*k/nv) for k in range(nv+1)]; Vi = [vo(k/nu, v) for v in vs for k in range(nu+1)]; Fi = [(j*(nu+1)+i, j*(nu+1)+i+1, (j+1)*(nu+1)+i+1, (j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
W.mesh(Vi, Fi, lambda P, n: mix(mix('#f8eccc', '#a8dcee', ss(P[:, 1], .2, 1.5)), '#5cb0dc', ss(P[:, 1], 1.3, 2.8)), 'distant', flip_to=(0, 0, 1), smooth_=True, bake=False); W.mesh([vo(k/nu, v, .10) for v in vs for k in range(nu+1)], Fi, OC, 'architecture', 'plaster', flip_to=(0, .2, -1), smooth_=True)
for k in range(27):   # gạch vành miệng vòm
    a = math.pi*(k+.5)/27; x, y = (VR+.09)*math.cos(a), (VH+.09)*math.sin(a); W.box((x, y, VZ+.02), (.225, .27, .30), ('#d87c50', '#f0a878', BRK, '#f6c08c')[k % 4], 'prop', rot=(0, 0, math.degrees(math.atan2(math.sin(a)/VH, math.cos(a)/VR))-90)) if 0 else W.add([box((x, y, VZ+.02), .15, .118, .15, .02, (0, 0, math.degrees(math.atan2(math.sin(a)/VH, math.cos(a)/VR))))], ('#d87c50', '#f4b484', BL if k % 8 == 2 else BRK, '#f6c08c')[k % 4], 'prop', res=.4)
for k, (u, v) in enumerate(((.10, .62), (.17, .82), (.24, .55), (.31, .86), (.68, .83), (.75, .62), (.82, .85), (.90, .66), (.86, .50), (.13, .45))): p = vo(u, v); W.add([ell((p[0]*.985, p[1]*.985, p[2]+.03), .030+.012*(k % 3), .030+.012*(k % 3), .012)], '#fff6c8', 'glow', res=.22, bake=False)
W.block(-1.6, -3.3, .6, .35); W.block(1.6, -3.3, .6, .35); W.block(0, -3.7, 1.2, .3)
for s in (-1, 1):
    gach(s*2.95, -2.75, 3, 6); chum(s*2.95, .68, -2.75, .72, (BL, TE)[s > 0], CR); acacia(W, s*4.7, -4.6, 1.25); x = s*2.55; W.cyl((x, 0, -1.62), .05, .95, '#a8744c', prof='wood', res=.4); W.lantern(x, .95, -1.62, .12, '#ffd070') if 0 else W.add([ell((x, 1.06, -1.62), .11, .13, .11)], '#ffe49a', 'glow', res=.5, bake=False); W.add([cyl((x, .93, -1.62), (x, .97, -1.62), .11, n=14), lathe([(0, 0), (.15, 0), (0, .12)], (x, 1.17, -1.62), n=14)], BL, res=.45); W.block(x, -1.62, .12)
    W.add([ell((x, 1.06, -1.62), .088, .11, .088)], '#fff4d0', 'trim', res=.45, bake=False)
W.sign('Nhà này có ai không?', (3.85, .92, -1.05), 1.50, .34, bg=TE, edge='#2f6664', post=True); W.mark('thapc1', -4.75, W.h(7.75, -3.2)-.02, -3.2); W.block(-4.75, -3.2, .75, .65); W.clear(-5.6, -3.9, -4, -2.4)
gaikho(4.7, -2.3, .7); loha(-3.75, -1.5, .62); loha(5.6, -1.2, .6); bui(3.9, -3.5, .6); bui(-3.6, -3.7, .6); dacum(W, 5.9, -2.9, .5, DA); dacum(W, -5.9, -1.5, .42, DA)
co(-6.4, -5.5, -2.5, 2, .5); co(3.4, 5.6, -1.75, 3, .42); co(-3.7, -3.0, -2.2, 1, .45); co(6.0, 6.8, -1.5, 2, .45); co(-5.5, 5.5, -5.2, 9, .55)
# ── chung
W.zone('all', 0)
for x, z, f in ((-3.4, -9.8, 1), (2.6, -9.4, -1), (3.9, -10.3, 1), (-17.2, -9.8, 1), (17.8, -9.8, -1)): linhduong(x, z, .8, f)
for x, z, f in ((-1.2, -9.9, 1), (.0, -10.4, 1), (-9.2, -10.0, -1), (9.6, -10.0, 1)): nguavan(x, z, .85, f)
for x, z, s in ((-20.4, -5.6, 1.3), (-7.4, -8.8, 1.05), (7.2, -8.4, 1.1), (14.5, -9.4, 1.1), (20.4, -5.0, 1.3), (-13.2, -9.4, 1.0)): acacia(W, x, z, s)
for x, z, s in ((-15.5, -8.0, .9), (5.2, -8.8, 1.0), (-4.9, -8.4, .9), (10.4, -7.6, .9), (18.3, -6.2, 1.0)): gomoi(W, x, z, s*1.6, '#c8603c')
for x in (-6.5, 6.4): co(x-.7, x+.7, -1.5, 3, .5); bui(x, -3.4, .6)
W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
