import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch06', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=6, path=None, theme_over=dict(ground=['#f6e2b8', '#fff0d0', '#e4cc9c'], density=.12, waterCol=['#4cc0d0', '#86dcdc', '#2f9cc0', '#e8fcfa'])); W_init(W)
WH, BL, TE, RE, YE, OR, NA = '#fbf8f0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#f08a4c', '#2f5f8c'
rr = W.rs; DY = .06
# ── biển mở quanh cả hai khu: cầu gỗ trắng chạy ngang giữa vịnh
W.zone('a'); W.water(-60, 15.4, -46, 14, y=-.18, shore=.9)
def cau(x0, x1, z0, z1, posts=True):   # sàn cầu ván trắng, ván lát ngang
    n = int(round((x1-x0)/.40)); w = (x1-x0)/n
    for k in range(n): W.box((x0+(k+.5)*w, DY-.04, (z0+z1)/2), (w-.014, .08, z1-z0+.03*(k % 3)), ('#eff4f8', '#e0eaf1', '#f2f2ee', '#d6e4ee')[(k*7) % 4], 'wood')
    W.box(((x0+x1)/2, DY-.13, z0+.06), (x1-x0, .12, .08), '#a8bcc8', 'wood'); W.box(((x0+x1)/2, DY-.13, z1-.04), (x1-x0, .12, .08), '#a8bcc8', 'wood'); W.box(((x0+x1)/2, DY-.10, (z0+z1)/2), (x1-x0, .02, z1-z0-.1), '#6c94a8', 'wood'); W.clear(x0, x1, z0, z1); W.deck(x0, x1, z0, z1, DY)
def lancan(x0, x1, z, h=.44, step=1.0):   # cọc trắng đầu xanh, dây thừng võng
    n = max(1, int(round((x1-x0)/step))); X = [x0+(x1-x0)*k/n for k in range(n+1)]
    for x in X: W.cyl((x, DY-.5, z), .045, h+.5, WH, prof='trim', res=.4); W.ball((x, DY+h+.02, z), .062, BL, prof='trim', res=.4)
    for a, b in zip(X[:-1], X[1:]): W.add(rods([(a+(b-a)*t, DY+h-.07-.075*math.sin(math.pi*t), z) for t in np.linspace(0, 1, 6)], .017, m=4), '#f2d49a', res=.3)
def thuyen(x, z, yaw=0, s=1.0, y=-.20, buom=('#fffaf0', '#3f9cb8'), than='#fdfbf4'):   # thuyền buồm nghe biển, sơn trắng sọc xanh
    c, sn = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); T_ = lambda X, Y, Z: (x+s*(X*c+Z*sn), y+s*Y, z+s*(-X*sn+Z*c)); NU, NV = 17, 9; V_ = []
    for i in range(NU):
        u = i/(NU-1)*2-1; hw = .36*max(.02, 1-max(0, u)**2.2-.28*max(0, -u)**3); top = .44+.16*max(0, u)**2+.05*max(0, -u)
        for j in range(NV): t = (j/(NV-1)*2-1); V_.append(T_(u*1.45+.14*max(0, u)*(1-abs(t)**.0 if 0 else abs(t))*.6, (top+.12)*abs(t)**2.2-.12, hw*math.copysign(abs(t)**.55, t)))
    F_ = [(i*NV+j, (i+1)*NV+j, (i+1)*NV+j+1, i*NV+j+1) for i in range(NU-1) for j in range(NV-1)]
    W.mesh(V_, F_, lambda P, n: (lambda h: np.where((h < .10)[:, None], hexrgb('#e8604c'), np.where((np.abs(h-.30) < .055)[:, None], hexrgb('#3c80a6'), hexrgb(than))))((P[:, 1]-y)/s), 'trim', flip_to=(-sn*0+0, 0, 1), smooth_=True)
    A = dict(at=(x, y, z), yaw=yaw, scale=s)
    W.add([box((-.05, .40, 0), 1.22, .035, .27, .03)], '#e8c490', 'wood', res=.4, **A); W.add([box((-.10, .56, 0), .48, .15, .19, .06)], WH, 'trim', res=.4, **A); W.add([box((-.10, .73, 0), .54, .03, .23, .02)], BL, 'trim', res=.4, **A); W.add([ell((-.40+k*.27, .58, .19), .065, .065, .015) for k in range(3)], '#7cc8dc', 'trim', res=.4, **A)
    W.add([cap((.18, .4, 0), (.18, 2.75, 0), .035, .024), cap((.18, .86, 0), (-1.12, .86, 0), .024)], '#b88a5c', res=.4, **A); W.add([ball((.18, 2.80, 0), .05)], YE, res=.4, **A)
    def tam(p, col):   # cánh buồm phồng
        a, b, d = (np.array(q, float) for q in p); n = 7; Q, F2 = [], []
        for i in range(n+1):
            for j in range(i+1): u = i/n; v = j/i if i else 0; q = a+(b-a)*u+(d-b)*u*v; q[2] += .20*math.sin(math.pi*u)*math.sin(math.pi*(v*.8+.1)); Q.append(T_(*q))
        ix = lambda i, j: i*(i+1)//2+j
        for i in range(n):
            for j in range(i+1):
                F2.append((ix(i, j), ix(i+1, j), ix(i+1, j+1)))
                if j < i: F2.append((ix(i, j), ix(i+1, j+1), ix(i, j+1)))
        W.mesh(Q, F2, col, 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True)
    band = lambda P, n: (lambda h: np.where((((h > 1.25) & (h < 1.50)) | ((h > 1.62) & (h < 1.70)))[:, None], hexrgb(buom[1]), hexrgb(buom[0])))((P[:, 1]-y)/s)
    tam(((.14, 2.66, 0), (.14, .92, 0), (-1.08, .92, 0)), band); tam(((.22, 2.40, 0), (1.42, .62, 0), (.24, .72, 0)), buom[0])
def dao(x, z, s=1.0, n=3):   # đảo nhỏ phủ cây xa xa
    W.add([ell((x, -.25, z), 2.6*s, .55*s, 1.2*s)], '#f8e4bc', 'distant', res=.6, bake=False); W.add([ell((x+a*s, .10+b*s*.4, z-.2), c*s, b*s, .8*s) for a, b, c in ((-1.0, .75, 1.0), (.2, 1.15, 1.2), (1.2, .65, .9))], lambda P, m: mix('#5aa88c', '#a4dca0', ss(m[:, 1]+nz3(P, .8)*.3, -.2, .9)), 'distant', res=.7, bake=False)
    for k in range(n):
        X, H = x+(k-(n-1)/2)*1.1*s, (1.75+.35*((k*2) % 3))*s; W.add([cap((X, .2, z+.5), (X+.18*s, H, z+.5), .06*s, .04*s)], '#a88868', 'distant', res=.4, bake=False); W.add([ell((X+.18*s+math.cos(a)*.34*s, H+.02*s-.10*s*abs(math.cos(a)), z+.5+math.sin(a)*.2*s), .40*s, .05*s, .10*s, (0, -math.degrees(a), -22*math.copysign(1, math.cos(a)))) for a in np.linspace(0, PI2, 7)[:-1]], '#58b078', 'distant', res=.4, bake=False)
# ── a · cầu trắng và tháp quan sát
cau(-13.5, 5.3, -2.95, 1.34); cau(5.3, 16.0, -1.62, 1.34)
xetin(W, -3.15, -1.65, y=DY)
XR, ZR = 1.2, -2.05; H1 = 1.52
for a in (-.82, .82):
    for b in (-.62, .62): W.add([cap((XR+a*1.12, DY, ZR+b*1.12), (XR+a*.96, H1, ZR+b*.96), .055)], WH, 'trim', res=.45); W.block(XR+a*1.1, ZR+b*1.1, .08, .08); W.cyl((XR+a, H1, ZR+b), .042, 1.06, WH, prof='trim', res=.4); W.add([cyl((XR+a*1.12, DY, ZR+b*1.12), (XR+a*1.12, DY+.10, ZR+b*1.12), .10, n=10)], BL, 'trim', res=.5)
W.add([cap((XR-.88, .42, ZR-.68), (XR+.82, H1-.1, ZR-.62), .026), cap((XR+.88, .42, ZR-.68), (XR-.82, H1-.1, ZR-.62), .026)], '#9cc0cc', res=.4)
W.box((XR, H1+.03, ZR), (2.02, .10, 1.62), '#f2dcb4', 'wood'); W.box((XR, H1+.03, ZR+.82), (2.08, .13, .05), BL, 'trim')
for z in (ZR+.66, ZR-.66): W.box((XR, H1+.46, z), (1.76, .05, .05), WH, 'trim')
for s in (-1, 1): W.box((XR+s*.84, H1+.46, ZR), (.05, .05, 1.3), WH, 'trim')
[W.box((XR+q*.29, H1+.25, ZR+.66), (.22, .36, .025), (BL, WH)[k % 2], 'trim') for k, q in enumerate((-2.5, -1.5, -.5, .5, 1.5, 2.5))]
W.add([lathe([(0, 0), (1.22, 0), (1.26, .05), (.62, .42), (.12, .78), (0, .80)], (0, 0, 0), n=8)], lambda P, m: np.where((np.floor((np.arctan2(P[:, 2], P[:, 0])/PI2*8+.5)) % 2 < .5)[:, None], hexrgb('#f8f6ee'), hexrgb('#3f93b4')), 'trim', at=(XR, H1+1.04, ZR), res=.8, smooth_=20); W.ball((XR, H1+1.90, ZR), .09, YE, prof='trim', res=.4)
W.add([cap((XR+.10, H1+.08, ZR+.05), (XR+.10, H1+.62, ZR+.05), .03), cap((XR-.12, H1+.66, ZR+.05), (XR+.32, H1+.74, ZR+.10), .06, .09)], '#f0a84c', res=.45)   # ống nhòm trên tháp
W.sign('Trạm Nghe Biển', (XR, H1-.22, ZR+.86), 1.72, .34, bg=NA, edge='#ffd884'); W.block(XR, ZR-.3, .62, .30)
# thang trắng bên hông
for q in (-.16, .16): W.add([cap((XR+1.42+q, DY, ZR+.72), (XR+1.08+q*.9, H1+.05, ZR+.50), .03)], WH, 'trim', res=.4)
for k in range(6): t = (k+.6)/6.3; W.add([cap((XR+1.42-.34*t-.16, DY+t*1.5, ZR+.72-.22*t), (XR+1.42-.34*t+.16, DY+t*1.5, ZR+.72-.22*t), .022)], '#e0b078', res=.35)
W.block(XR+1.36, ZR+.66, .22, .14)
# bàn dưới tháp: loa nghe biển và máy ghi
W.table(XR-.12, ZR-.25, 1.22, .52, .50, id='ban', col='#e8c08c', leg=BL, y=DY); LX, LY, LZ = XR-.38, DY+.50+.24, ZR-.20
W.box((XR, .82, ZR-.70), (1.66, 1.16, .05), '#1f5080', 'trim'); [W.box((XR+q*.41, .82, ZR-.67), (.035, 1.10, .03), '#2f6c9c', 'trim') for q in (-1.5, -.5, .5, 1.5)]; W.box((LX, LY, LZ), (.54, .48, .30), '#54b4c8', 'trim'); W.add([cyl((LX, LY, LZ+.14), (LX, LY, LZ+.175), .19, n=22)], '#fff4dc', 'trim', res=.8); W.add([cyl((LX, LY, LZ+.17), (LX, LY, LZ+.185), .145, n=20)], '#2f5570', 'trim', res=.7); W.add([ell((LX, LY, LZ+.18), .06, .06, .04)], YE, 'trim', res=.5); W.mark("loanghe", LX, LY, LZ+.25)
W.box((XR+.24, DY+.58, ZR-.18), (.38, .16, .28), '#f6ecd8', 'trim'); [W.add([cyl((XR+.14+k*.10, DY+.58, ZR-.05), (XR+.14+k*.10, DY+.58, ZR-.02), .030, n=10)], c, 'trim', res=.5) for k, c in enumerate((RE, YE, '#5ccc8c'))]
W.add(rods([(LX-.2, LY-.2, LZ-.1), (XR-.9, .12, ZR-.3), (XR-1.15, .11, ZR-.75), (XR-1.2, -.3, ZR-1.05)], .020, m=5), '#ffd45a', res=.4)
for x, z, w, h, c in ((-4.15, -.92, .50, .42, '#1f5080'), (-3.62, -.90, .42, .34, '#2f6c9c')):   # thùng đồ nghề xanh biển bên xe
    W.box((x, DY+h/2, z), (w, h, .40), c, 'trim'); W.box((x, DY+h, z), (w+.05, .05, .44), '#4a88b4', 'trim'); W.box((x, DY+h*.55, z+.205), (.12, .06, .02), YE, 'trim'); W.block(x, z, w/2, .22)
W.add([ring((-4.15, DY+.46+.035*k, -.92), .13-.012*k, .022, 'y', 12) for k in range(2)], '#f2d49a', res=.26)
W.hanglamp(XR+.42, H1-.02, ZR+.25, '#ffc84a')
W.mark('gia', 3.45, DY+.012, -.62); W.clear(2.8, 4.3, -1.2, -.1)
lifering(W, 4.62, .72, -2.72, .20); W.cyl((4.62, DY, -2.80), .04, .95, WH, prof='trim', res=.4); W.barrel(4.25, -2.45, col='#2f6c98'); W.crate(3.0, -2.45, .38, col='#6cb4c8'); lancan(-12.5, -4.9, -2.82); lancan(2.9, 5.2, -2.84, step=1.15); lancan(-1.55, -.3, -2.84, step=1.2)
for x in (-1.45, 5.15): W.cyl((x, DY, 1.05 if x < 0 and 0 else -2.6), .06, .30, NA, prof='trim', res=.4)
# dãy cờ hiệu từ tháp xuống cọc
W.cyl((4.95, DY, -1.55), .035, 2.3, WH, prof='trim', res=.4); W.block(4.95, -1.55, .08, .08); W.ball((4.95, 2.42, -1.55), .06, YE, res=.4); W.bunting((XR+1.1, H1+1.02, ZR+.5), (4.95, 2.3, -1.55), 10, .30); W.bunting((XR-1.1, H1+1.02, ZR+.5), (-1.55, 1.7, -2.7), 7, .22); W.cyl((-1.55, DY, -2.7), .03, 1.7, WH, prof='trim', res=.4)
thuyen(5.6, -8.4, 172, 1.4); buoy(W, -4.6, -6.0, y=-.28, s=.8); 0; dao(-8.5, -25, 1.5)
# ── b · cuối cầu: cần thả ống nghe
W.zone('b')
lancan(-7.0, -3.35, -1.50, .40); lancan(-.35, 3.45, -1.50, .34, .95)
DX, AX_ = -.88, -.20   # cần trục thả ống nghe
W.cyl((DX, DY, -1.42), .065, .92, WH, prof='trim', res=.5); W.add([cyl((DX, DY, -1.42), (DX, DY+.08, -1.42), .16, n=14)], BL, 'trim', res=.5); W.add(rods([(DX, .92, -1.42), (DX+.04, 1.16, -1.48), (DX+.20, 1.28, -1.64), (DX+.44, 1.27, -1.88), (AX_-.04, 1.20, -2.06)], .042, m=7), WH, 'trim', res=.5); W.add(ring((AX_, 1.20, -2.10), .075, .026, 'z', 14), YE, 'trim', res=.45); W.block(DX, -1.42, .18); W.mark('rong', AX_, 1.15, -2.10); W.add([cyl((DX+.05, .52, -1.42), (DX+.17, .52, -1.42), .10, n=14)], OR, 'trim', res=.5); W.add([cap((DX+.17, .52, -1.42), (DX+.24, .52, -1.42), .015), cap((DX+.24, .52, -1.42), (DX+.24, .64, -1.42), .018)], NA, res=.4)
W.sign('Đứng yên, lắng nghe', (3.05, .82, -1.36), 1.5, .32, bg=TE, edge='#ffe4a8', post=True); W.crate(3.75, -1.15, .36, y=DY, col='#e8c08c') if 0 else None
W.mark('may', -2.15, DY, -1.02); [W.mark(f'm{k+1}', -2.15+(k-1)*.66, DY+.90, -.93) for k in range(3)]; W.block(-2.15, -1.02, 1.05, .26)
buoy(W, 3.0, -5.2, y=-.28, s=.85); buoy(W, -3.4, -5.6, y=-.28, s=.85, c0=YE); thuyen(-6.2, -10.5, 6, 1.35, buom=('#fffaf0', '#f08a5c'))
W.lamp(-4.4, -1.15, 1.6, BL)
# bãi cát nhỏ nối xuống biển
palm(W, 4.75, -1.7, 1.15); palm(W, 5.6, -2.8, 1.05); dacum(W, 5.3, -1.0, .42, '#e0d8d0'); saobien(W, 4.4, 1.0, .12); vooc(W, 5.1, .95, .11); W.shrub(4.35, -2.5, .34, fl='#ff9a6c')
# ── c · nhà hát sóng âm dưới biển: vòm nhiều vòng như sóng tỏa ra
W.zone('c'); W.sea(-5.9, 44, sand=('#f4dcc4', '#fff0dc', '#dcc0b4')); W.zone('c'); congbong(W, -5.4, col='#5ab0c4')
ZC = -1.8
W.add([ell((0, -.02, ZC), 2.75, .20, 1.12)], lambda P, n: mix('#5a94b4', '#d4ecec', ss(n[:, 1], .3, .95)), 'stone', res=1.0); W.add([ell((0, .06, ZC), 2.45, .15, .95)], lambda P, n: mix('#f0b49c', '#fff0dc', ss(n[:, 1], .2, .95)), 'stone', res=1.0); W.block(0, ZC, 2.55, 1.0); W.mark('be', 0, .20, ZC)
RX = 1.30; RG = [(1.52, -3.95), (1.86, -3.72), (2.20, -3.48), (2.54, -3.24)]; COL = ['#f6b49c', '#8cd0d8', '#fff0d4', '#4a9cb8']
P_ = lambda R, z, t: (R*RX*math.cos(t), .05+R*.98*math.sin(t), z); TH = np.linspace(-.02, math.pi+.02, 33)
W.mesh([P_(1.50, -4.0, t) for t in TH]+[(0, .05, -4.02)], [(k, k+1, 33) for k in range(32)], lambda P, n: mix('#ffe4c8', '#fff8e6', ss(P[:, 1], .1, 1.5)), 'trim', flip_to=(0, 0, 1), bake=False)
for k, (R, z) in enumerate(RG):
    if k < 3: R2, z2 = RG[k+1]; W.mesh([P_(R, z, t) for t in TH]+[P_(R2, z2, t) for t in TH], [(i, i+1, i+34, i+33) for i in range(32)], ('#fff2dc', '#ffe0cc', '#e4f4f0')[k], 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True)
    W.add([cap(P_(R, z+.03, TH[i]), P_(R, z+.03, TH[i+1]), .068+.012*k) for i in range(32)], COL[k], 'trim', res=.26, bake=False)
def denSua(x, y, z, s, c):   # đèn sứa treo hai bên sân khấu
    W.add([ell((x, y, z), .20*s, .15*s, .20*s)], lambda P, n: mix(c, '#ffffff', ss(n[:, 1], .2, 1)*.6), 'trim', res=.55); W.add(ring((x, y-.05*s, z), .19*s, .03*s, 'y', 14), '#fff6e4', res=.35); [W.add(rods([(x+a*s, y-.05*s, z), (x+a*s+.05*s, y-.25*s, z+.02), (x+a*s-.03*s, y-.45*s, z), (x+a*s+.02*s, y-.62*s, z)], .016*s, m=4), c, res=.3) for a in (-.11, 0, .11)]
for x, y, z, s, c in ((-3.55, 2.05, -2.6, 1.25, '#f8a0b8'), (-4.25, 1.45, -2.2, .9, '#ffc88c'), (3.6, 2.1, -2.6, 1.2, '#a8a0e8'), (4.35, 1.5, -2.1, .95, '#8cdcd8')): denSua(x, y, z, s, c)
# hàng ghế vỏ sò cho khán giả tôm cua, rong, san hô
for x, z, c in ((-3.55, -1.35, '#f8b0a0'), (-4.35, -1.05, '#8cc8d8'), (3.6, -1.35, '#ffd08c'), (4.45, -1.0, '#c4b0e8')):
    W.add([ell((x, .10, z), .26, .10, .20)], c, 'stone', res=.5); W.add([ell((x+q*.10, .30-.05*abs(q), z-.14), .065, .22-.03*abs(q), .05, (0, 0, -q*13)) for q in (-2, -1, 0, 1, 2)], lambda P, n, c=c: mix(c, '#fff8ec', ss(n[:, 2], 0, 1)*.6), 'stone', res=.42); W.block(x, z, .26)
for s in (-1, 1): quat(W, s*4.9, -2.7, 1.3, ('#e87aa8', '#8a78d0')[s > 0], yaw=s*-12); daobien(W, s*5.6, -2.0, .95, '#8c9cc8'); taobe(W, s*3.75, -3.7, 2.4, 3); cobien(W, s*5.1, -.55, .55, 20)
haiquy(W, -2.95, -2.75, .5, '#ffc07a', '#f0785c', n=14); haiquy(W, 2.95, -2.75, .5, '#9cdcd0', '#4a94b8', n=14); nao(W, -5.3, -1.1, .4, '#5ab8a0'); sung(W, 5.4, -1.2, .7, '#f0788c'); vomda(W, 6.6, -4.4, 2.6, 2.0, '#8c98cc'); vomda(W, -6.9, -4.6, 2.4, 1.9, '#7ca0c8')
W.sign('Lắng tai nghe nhé!', (4.15, 1.0, -1.9), 1.35, .32, bg=OR, edge='#b85c34', post=True) if 0 else None
W.mark('nhom', -2.95, .0, -.40)
for f, x, z in ((saobien, -2.0, 1.2), (vooc, -.3, 1.25), (caugai, 2.6, 1.25), (vooc, 3.7, 1.1), (saobien, 1.2, 1.3)): f(W, x, z)
cobien(W, -3.7, 1.2, .30, 14); cobien(W, 4.9, .95, .34, 14)
# ── chung
W.zone('all', 0); nenbien(W, 7.8, 27, z=-6.2, n=8, cols=('#7c90c4', '#6ca0c4', '#8c98cc', '#78a8c8')); W.mountains('low', amp=.55)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
