import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch31', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=31, path='board'); W_init(W)
CR, BL, TE, CO, YE = '#fffaf0', '#3c80a6', '#458a88', '#f0785c', '#f2b84c'
XA, VA, TR = ('#3f9448', '#a4dc58'), ('#e8a820', '#ffe45c'), '#d0a860'
W.zone('all', 0); W.water(-60, -6.4, -14.5, -7.2, y=-.2, shore=1.2); W.water(-6.4, 6.4, -14.5, -3.0, y=-.2, shore=1.2); W.water(6.4, 60, -14.5, -7.2, y=-.2, shore=1.2)
# ── chuối: mỗi trái là một ống cong 5 cạnh, nhẹ
def fing(V_, F_, a, b, c, r):
    a, b, c = (np.array(q, float) for q in (a, b, c)); S = np.cross(b-a, c-a); S = S/(np.linalg.norm(S)+1e-9) if np.linalg.norm(S) > 1e-6 else np.array([1., 0, 0]); o = len(V_)
    for t, q in ((0, .42), (.28, .92), (.68, 1.0), (.94, .45)):
        p = (1-t)**2*a+2*t*(1-t)*b+t*t*c; T = 2*(1-t)*(b-a)+2*t*(c-b); T /= np.linalg.norm(T); N_ = np.cross(S, T); V_ += [tuple(p+(N_*math.cos(k*1.2566)+S*math.sin(k*1.2566))*r*q) for k in range(5)]
    V_.append(tuple(c)); F_ += [(o+5*j+k, o+5*j+(k+1) % 5, o+5*j+5+(k+1) % 5, o+5*j+5+k) for j in range(3) for k in range(5)]+[(o+15+k, o+15+(k+1) % 5, o+20) for k in range(5)]
def ve_chuoi(V_, F_, c, prof='prop'): W.mesh(V_, F_, lambda P, n: mix(c[0], c[1], ss(n[:, 1]*.6+n[:, 2]*.5+nz3(P, 9)*.2, -.6, .9)), prof, bake=False, smooth_=True)
def buong(x, y, z, s=1.0, tiers=4, n=7, c=XA, hoa=True, up=1):   # buồng chuối treo: up=1 trái chỉa lên (còn trên cây), -1 chúc xuống (đã treo ngược)
    V_, F_ = [], []; W.add([rod((x, y+.12*s, z), (x, y-(.24*tiers+(.22 if hoa else .02))*s, z), .03*s, m=5)], '#8aa44c', bake=False)
    for j in range(tiers):
        yy = y-(.10+.23*j)*s; R = (.25-.028*j)*s
        for k in range(n): a = math.radians(-118+236*(k+.5*(j % 2)*.9)/(n-1)); d = np.array([math.sin(a), 0, math.cos(a)]); p = np.array([x, yy, z]); fing(V_, F_, p+d*.03*s, p+d*R*1.05+np.array([0, -.05*s*up, 0]), p+d*R*1.02+np.array([0, .17*s*up, 0]), .043*s)
    ve_chuoi(V_, F_, c)
    if hoa: W.add([ell((x, y-(.24*tiers+.34)*s, z), .085*s, .16*s, .085*s)], lambda P, n: mix('#8c3c78', '#e07aa8', ss(n[:, 1]*.6+n[:, 2]*.6, -.4, .9)), res=.42, bake=False)
def nai(x, y, z, s=1.0, c=XA, n=6, yaw=0):   # nải nằm, cuống ở trên
    V_, F_ = [], []; ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); q = lambda u, v, w: (x+(u*ca+w*sa)*s, y+v*s, z+(-u*sa+w*ca)*s)
    for a in np.linspace(-1.05, 1.05, n): u, w = math.sin(a), math.cos(a); fing(V_, F_, q(u*.03, .19, -.02), q(u*.17, .19, .10*w), q(u*.20, .02, .12*w), .033*s)
    ve_chuoi(V_, F_, c); W.add([rod(q(0, .17, -.03), q(0, .25, -.05), .03*s, m=5)], '#8c8a48', bake=False)
def chuoi(x, z, s=1.0, b=True, side=1, c=XA):   # cây chuối có buồng
    W.tree(x, z, s, 'banana'); y0 = W.h(W.x0+x, z)
    if b: X = x+side*.42*s; Z = z+.30*s; Y = y0+1.12*s; W.add(rods([(x, y0+1.02*s, z), (x+side*.24*s, y0+1.36*s, z+.2*s), (X, Y+.10*s, Z)], .035*s, 5), '#8aa44c', bake=False); buong(X, Y, Z, .62*s, 3, 6, c)
def trai(pts, r, c, sy=.88, res=.18): W.add([ell(p, r, r*sy, r) for p in pts], lambda P, n: mix(c[0], c[1], ss(n[:, 1]+n[:, 2]*.4, -.4, 1)), res=res, bake=False)
def dong(x, y, z, r, c, n=4, rows=3, **k): trai([(x+(i-(n-1-j)/2)*r*1.75, y+r*.8+j*r*1.35, z+(i % 2)*r*.4) for j in range(rows) for i in range(n-j)], r, c, **k)
def khom(x, y, z, s=1.0):   # trái dứa
    W.add([ell((x, y+.14*s, z), .09*s, .14*s, .09*s)], lambda P, n: mix('#c87828', '#ffc848', ss(np.sin(P[:, 1]*95/s+np.arctan2(P[:, 2]-z, P[:, 0]-W.x0-x)*5), -.2, .6)), res=.42, bake=False); W.add([rod((x, y+.25*s, z), (x+math.cos(a)*.075*s, y+(.42-.04*(k % 2))*s, z+math.sin(a)*.05*s), .02*s, .003, m=3) for k, a in enumerate(np.linspace(0, 5.4, 7))], '#4f9a50', bake=False)
# ── ghe: thân cong, viền sơn, mắt ghe; mui vòm đan
def ghe(x, z, L=3.0, H=.42, B_=.42, col='#a8704c', band='#e8604c', y=-.2, mui=None, mat=1, yaw=0, N_=10):
    V_, F_ = [], []; ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); g = lambda u, v, w: (x+u*ca+w*sa, y+v, z-u*sa+w*ca)
    for s in (1, -1):
        o = len(V_)
        for i in range(N_+1):
            t = i/N_; e = abs(2*t-1)**3; X = (t-.5)*L; b = B_*max(.05, math.sin(math.pi*(.06+.88*t)))**.6; yk, yg = e*H*.8-.12, H*(1+.75*e); V_ += [g(X*.93, yk, 0), g(X*.95, yk+(yg-yk)*.32, s*b*.78), g(X*.985, yk+(yg-yk)*.72, s*b*.96), g(X, yg, s*b), g(X, yg, s*b*.82), g(X, yg-.09, s*b*.80), g(X, yg-.09, 0)]
        for i in range(N_):
            for k in range(6): q = (o+i*7+k, o+i*7+7+k, o+i*7+8+k, o+i*7+1+k); F_.append(q if s > 0 else q[::-1])
    tt = lambda P: (P[:, 1]-y)/(H*(1+.75*np.abs(((P[:, 0]-W.x0-x)*ca-(P[:, 2]-z)*sa)/(L/2))**3))
    W.mesh(V_, F_, lambda P, n: np.where((n[:, 1] > .6)[:, None], hexrgb('#ecc890'), np.where((tt(P) > .60)[:, None], hexrgb(band), mix(col, '#d8a070', ss(nz3(P*np.array([2, 12, 2]), 1)+n[:, 2]*.3, -.4, .9)))), 'prop', bake=False, smooth_=N_ < 12)
    if mat:
        for s in (-1,): p = g(-L*.40, H*1.02, B_*.62); W.add([ell(p, .11, .075, .035)], CR, bake=False, res=.5); W.add([ell((p[0]+.02, p[1], p[2]+.03), .05, .05, .02)], '#3c3048', bake=False, res=.5)
    if mui:
        x0, x1, c0, c1 = mui; n = 10; V2 = []; F2 = []
        for i in range(5):
            for k in range(n+1): a = math.pi*k/n; V2.append(g(x0+(x1-x0)*i/4, H-.06+math.sin(a)*B_*1.25, math.cos(a)*B_*.92))
        F2 = [(i*(n+1)+k, (i+1)*(n+1)+k, (i+1)*(n+1)+k+1, i*(n+1)+k+1) for i in range(4) for k in range(n)]
        cf = lambda P, m: mix(c0, c1, (np.sin((P[:, 0])*9) > .2)*1.); W.mesh(V2, F2, cf, 'prop', 'bamboo', bake=False, smooth_=True); W.mesh(V2, [f[::-1] for f in F2], c0, 'prop', bake=False, smooth_=True)
    return g
def ro(x, z, r=.24, h=.24, y=None):   # rổ đan nhẹ
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.72, 0), (r*1.02, h), (r*.88, h), (r*.75, h*.6), (0, h*.6)], (x, y, z), n=16), lambda P, n: mix('#b8803c', '#f0c880', ss(np.sin(P[:, 1]*70)*np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-W.x0-x)*12), -.3, .6)), res=.9, bake=False); W.block(x, z, r)
def beo(p, h=1.9, lean=.25, items=()):   # cây bẹo: sào tre treo món hàng
    x, y, z = p; q = (x+lean, y+h, z); W.add([rod(p, q, .032, .02, m=6), rod((q[0]-.36, q[1]-.12, z), (q[0]+.36, q[1]-.04, z), .018, m=5)], '#d8b060', bake=False)
    for k, it in enumerate(items):
        X = q[0]-.32+.64*k/max(1, len(items)-1); Y = q[1]-.36-.10*(k % 2); W.add([rod((X, q[1]-.08, z), (X, Y+.1, z), .008, m=3)], CR, bake=False)
        if it == 'chuoi': nai(X, Y-.2, z, 1.0, XA, 5)
        elif it == 'chin': nai(X, Y-.2, z, 1.0, VA, 5)
        elif it == 'khom': khom(X, Y-.32, z, .9)
        else: trai([(X, Y, z)], .11, it, .9, .4)
def nha_san(x, z, w=2.2, wall='#bfe4e0', roof_='#f0a87c', sh=BL):
    W.add([cyl((x+q*w*.42, -.5, z+k), (x+q*w*.42, .5, z+k), .06) for q in (-1, 0, 1) for k in (.1, -1.0)], '#a07858', 'wood', res=.2, bake=False)
    W.box((x, .5, z-.45), (w+.5, .10, 1.7), '#d8a468', 'wood'); W.box((x, 1.15, z-.55), (w, 1.2, 1.1), wall, 'architecture', 'clapboard'); W.add(extr([(-w/2-.3, 1.7), (w/2+.3, 1.7), (w*.30, 2.5), (-w*.30, 2.5)], 1.5, (x, 0, z-.5)), roof_, 'roof', 'thatch', res=.4)
    W.box((x-w*.2, 1.02, z+.02), (.42, .86, .04), sh, 'trim'); W.box((x+w*.24, 1.2, z+.02), (.5, .46, .04), '#8cc8e8', 'trim'); [W.box((x+w*.24+q*.33, 1.2, z+.03), (.14, .52, .03), sh, 'trim') for q in (-1, 1)]
def du(x, z, h=2.1, r=1.0, c=(BL, CR), n=10):   # dù chợ sọc
    W.cyl((x, 0, z), .035, h, '#e8c088', prof='trim', res=.4)
    for k in range(n): a, b = 2*math.pi*k/n, 2*math.pi*(k+1)/n; P_ = [(x, h+.18, z), (x+r*.6*math.cos(a), h, z+r*.6*math.sin(a)), (x+r*.6*math.cos(b), h, z+r*.6*math.sin(b)), (x+r*math.cos(a), h-.26, z+r*math.sin(a)), (x+r*math.cos(b), h-.26, z+r*math.sin(b))]; F_ = [(0, 2, 1), (1, 2, 4, 3)]; W.mesh(P_, F_, c[k % 2], 'trim', bake=False, flip_to=(0, 1, 0)); W.mesh([(a_, b_-.02, c_) for a_, b_, c_ in P_], F_, c[k % 2], 'trim', bake=False, flip_to=(0, -1, 0))
    W.block(x, z, .08)
# ═══ a · vườn chuối: chòi lá tròn có võng, giá treo buồng, nhà vàng phía sau
W.zone('a'); XC, ZC = -2.35, -1.95
W.paving(-3.9, 4.5, -3.2, -.08, 'tiles', '#fbe4c0', .010)
W.add(lathe([(0, 3.02), (.12, 2.98), (1.05, 2.36), (1.86, 1.84), (1.82, 1.76), (1.0, 2.24), (0, 2.8)], (XC, 0, ZC), n=26), lambda P, n: mix('#d89a48', '#ffe2a0', ss(np.sin(np.arctan2(P[:, 2]-ZC, P[:, 0]-W.x0-XC)*34)*.5+nz3(P, 5)*.5+n[:, 1]*.3, -.6, .8)), 'roof', 'thatch', res=.9)
W.add([hoop((XC, 2.30, ZC), 1.13, .05, 'y', 26, 5), hoop((XC, 1.86, ZC), 1.80, .045, 'y', 28, 5)], '#4a94b0'); W.ball((XC, 3.05, ZC), .11, CO)
PO = [(-1.32, .42), (1.32, .42), (-.95, -1.1), (.95, -1.1)]
for dx, dz in PO: W.add([cyl((XC+dx, 0, ZC+dz), (XC+dx, 2.12, ZC+dz), .06)], '#4a94b0', 'trim', res=.6); W.block(XC+dx, ZC+dz, .1)
W.add([cyl((XC, 0, ZC), (XC, .05, ZC), 1.62, n=32)], '#ffe8c8', 'stone', 'floortile', res=.8)
def vong(x0, x1, z, y0, sag, c0, c1):   # võng sọc
    n, m = 18, 5; V_ = []
    for i in range(n+1):
        t = i/n; w = .30*math.sin(math.pi*min(1, max(0, .04+.92*t)))**.6; y = y0-sag*math.sin(math.pi*t)
        for k in range(m+1): q = 2*k/m-1; V_.append((x0+(x1-x0)*t, y+.16*q*q*math.sin(math.pi*t), z+q*w))
    F_ = [(i*(m+1)+k, i*(m+1)+k+1, (i+1)*(m+1)+k+1, (i+1)*(m+1)+k) for i in range(n) for k in range(m)]; cf = lambda P, m_: mix(c0, c1, (np.sin((P[:, 0]-W.x0-x0)*21) > 0)*1.)
    W.mesh(V_, F_, cf, 'prop', bake=False, smooth_=True, flip_to=(0, 1, 0)); W.mesh([(a, b-.015, c) for a, b, c in V_], F_, cf, 'prop', bake=False, smooth_=True, flip_to=(0, -1, 0))
vong(XC-1.28, XC+1.28, ZC+.42, 1.16, .56, CO, CR); W.block(XC, ZC+.42, 1.3, .3)
W.table(XC, ZC-.72, 1.0, .42, .5, col='#f0cfa0', leg='#4a94b0'); jug(W, XC-.28, .5, ZC-.72, 1.1, '#5aa8c4'); nai(XC+.18, .5, ZC-.72, 1.1, VA); lampL(W, XC, 1.9, ZC-.2, CO, .3)
jar(W, XC-1.95, 0, -1.0, .24, .52, '#4a94a8'); W.block(XC-1.95, -1.0, .28); W.barrel(XC+1.75, -2.75, .22, .5, '#5a94b0')
# giá treo buồng: hai trụ tre chữ X, xà ngang, ba buồng treo ngược cho ráo nhựa
W.add([rod((x+s*.30, 0, -2.62), (x-s*.10, 2.02, -2.62), .045, m=7) for x in (-.15, 2.55) for s in (-1, 1)]+[rod((-.45, 1.84, -2.62), (2.85, 1.84, -2.62), .05, m=7)], '#d8b060', 'wood', res=.5); [W.block(x, -2.62, .32, .12) for x in (-.15, 2.55)]; W.block(1.2, -2.62, 1.1, .22)
for x, t in ((.42, 4), (1.2, 4), (1.98, 4)): buong(x, 1.72, -2.60, .92, t, 7, XA, False, -1)
W.box((1.2, .05, -2.6), (2.0, .10, .6), '#4a94b0', 'trim'); W.sign('Vườn chuối bác Bảy Bẹo', (1.2, 2.10, -2.52), 2.3, .32, bg='#3f8ca8', edge='#2f6c88')
W.table(.85, -1.2, 2.2, .72, .52, col='#f0cfa0', leg='#4a94b0', id='ban'); rug2(W, .85, -.62, 2.4, .40, '#f2a08c', '#fff2dc', '#4a94a8'); stool(W, 2.2, -1.72, CO, .34); W.mark('gia', 3.32, .015, -.74)
W.house(4.35, -3.9, w=3.0, d=2.6, wh=2.0, rh=3.3, axis='x', wall=('plaster', '#ffe49a'), roof=('thatch', '#ffd890'), corner='#4a94b0'); W.door(5.05, -3.9, .82, 1.62, BL); W.window(3.85, 1.25, -3.9, .72, .78, shutters=TE); W.lantern(4.5, 1.6, -3.7, .11, '#f0705c')
chuoi(-4.75, -2.2, 1.15, True, 1); chuoi(-6.1, -3.0, 1.2, True, 1); chuoi(5.55, -2.35, 1.1, True, -1); chuoi(6.6, -3.2, 1.2, True, -1); chuoi(-3.3, -4.6, 1.25, False); chuoi(-.7, -4.3, 1.2, True, 1); chuoi(1.6, -4.7, 1.25, False); chuoi(-5.2, -5.4, 1.2, False)
ro(2.95, -1.75, .27); nai(2.95, .20, -1.75, 1.15, XA); ro(3.95, -2.2, .25); nai(3.95, .18, -2.2, 1.1, XA); W.block(2.95, -1.75, .3); pt(W, 4.4, -1.1, .2, .3, '#3f86a4', fl='#f0705c'); pt(W, -4.35, -.62, .2, .3, '#e08a64', fl='#ffd85a'); hen(W, 5.0, -.85, 200, '#e8a868', 1.15); hen(W, -5.2, -.95, 30, '#fff6ea', 1.1); W.fence(-7.0, -1.5, -5.6, -1.5, 'bamboo'); W.fence(5.0, -1.65, 6.9, -1.65, 'bamboo') if False else None
shr(W, -5.0, -1.45, .34, fl='#f29eb6'); shr(W, 6.0, -1.3, .36, fl='#ffd85a'); ghe(-3.6, -8.6, 2.6, .36, .38, '#4a8ca8', CR, yaw=5); ghe(1.6, -8.9, 2.6, .36, .38, '#a8704c', '#e8604c', yaw=-5, mui=(-.6, .7, '#e8c078', '#fff0cc')); nha_san(-7.6, -13.2, 2.4, '#ffe0b8', '#f0a87c', TE); nha_san(-1.4, -13.6, 2.4, '#f8c8b8', '#ffd890')
# ═══ b · bến ván giữa chợ nổi: ghe chuối của bác Bảy cặp bến, ghe xuồng san sát phía sau
W.zone('b'); W.pier(-4.6, 4.6, -2.28, -.06, y=.05)
g = ghe(.2, -3.05, 6.2, .60, .62, '#a8704c', '#e8604c', mui=(-2.0, -.35, '#e0b468', '#fff0cc'), N_=16)
for i, x in enumerate(np.linspace(.05, 2.3, 6)): nai(.2+x-.1, .33, -2.86, 1.25, XA); nai(.2+x-.1, .52, -3.05, 1.2, XA)
beo((2.05, .3, -2.9), 2.05, .30, ('chuoi', 'chin', 'chuoi')); folk(W, 1.0, .3, -3.35, '#e87a64', 'cone') if False else None
W.add([rod((x, 0, -2.2), (x, 2.24, -2.2), .05, m=7) for x in (-2.95, 3.35)]+[rod((-3.15, 2.18, -2.2), (3.55, 2.18, -2.2), .04, m=6)], '#d8b060', 'wood', res=.5); [W.block(x, -2.2, .1) for x in (-2.95, 3.35)]; W.sign('Chợ nổi trái cây', (.2, 2.18, -2.13), 1.9, .34, bg='#3f8ca8', edge='#2f6c88')
for x, c in ((-2.4, '#f27a6a'), (-1.7, '#ffd05a'), (2.1, '#ffd05a'), (2.8, '#f27a6a')): W.add([rod((x, 2.16, -2.2), (x, 2.0, -2.2), .008, m=3)], CR); W.lantern(x, 1.85, -2.2, .12, c)
W.table(-.05, -1.12, 2.4, .74, .54, col='#f0cfa0', leg='#4a94b0', id='banthu')
for x, t, bg, ed in ((-.80, 'Để ngoài', '#4a9cc8', '#2f7ca0'), (-.05, 'Túi giấy', '#c08448', '#8c5a34'), (.70, 'Túi, trái chín', '#e08a2c', '#a85c24')): W.sign(t, (x, .415, -.725), .66, .18, bg=bg, edge=ed)
lifering(W, 3.35, 1.25, -2.12, .24); lifering(W, -2.95, 1.25, -2.12, .24)
W.crate(2.2, -1.85, .46, col='#5a9cb4'); dong(2.2, .44, -1.85, .075, ('#e8702c', '#ffc060'), 3, 2); W.crate(2.75, -1.75, .46, col='#d8ac74'); dong(2.75, .44, -1.75, .075, ('#e84c3c', '#ff9c74'), 3, 2); W.crate(-2.1, -1.85, .46, col='#5a9cb4'); [khom(-2.1+q*.13, .42, -1.85, .85) for q in (-1, 0, 1)]
ro(-2.6, -1.35); dong(-2.6, .17, -1.35, .075, ('#f0a030', '#ffe070'), 3, 2); ro(3.35, -1.2); dong(3.35, .17, -1.2, .075, ('#4fa04c', '#a8e070'), 3, 2); W.barrel(-3.55, -1.8, .22, .5, '#5a94b0'); W.lamp(-4.25, -1.9, 1.75, BL); W.lamp(4.35, -2.0, 1.75, BL)
def hang(g, H, x0, x1, r, c, rows=2): n = max(2, int((x1-x0)/(r*1.75))); trai([g(x0+(i+.5*(j % 2)+.5)*(x1-x0)/n, H-.05+r*.6+j*r*1.3, .04*(i % 2)) for j in range(rows) for i in range(n-j)], r, c)
q = ghe(-4.6, -4.7, 3.2, .42, .44, '#4a8ca8', CR, yaw=4, mui=(.2, 1.1, '#f27a6a', CR)); hang(q, .42, -1.0, .1, .12, ('#e8702c', '#ffc060')); beo(q(-1.15, .35, 0), 1.6, -.1, (('#e8702c', '#ffc060'), ('#e8702c', '#ffc060')))
q = ghe(4.9, -4.5, 3.2, .42, .44, '#a8704c', '#4a9cc4', yaw=-5, mui=(-1.1, -.1, '#e8c078', CR)); hang(q, .42, .0, 1.1, .14, ('#3c9450', '#8cd070')); beo(q(1.2, .35, 0), 1.6, .1, (('#3c9450', '#8cd070'), ('#3c9450', '#8cd070')))
q = ghe(-1.9, -6.6, 3.0, .40, .42, '#a8704c', '#ffc84c', yaw=-3); [khom(*q(-.6+.3*k, .34, .05), 1.15) for k in range(5)]; beo(q(-1.05, .32, 0), 1.7, -.1, ('khom', 'khom'))
q = ghe(2.3, -7.2, 3.0, .40, .42, '#4a8ca8', '#f27a6a', yaw=5, mui=(-.9, .1, '#4a9cc4', CR)); hang(q, .40, .1, 1.0, .11, ('#e04c44', '#ff9c84'), 3); beo(q(1.1, .32, 0), 1.7, .1, (('#e04c44', '#ff9c84'), 'khom'))
q = ghe(-6.8, -8.0, 3.0, .4, .42, '#a8704c', '#e8604c', yaw=3, mui=(-.6, .6, '#e8c078', CR))
for x, y, z, c in ((-3.25, .18, -4.75, '#e87a64'), (3.55, .18, -4.45, '#5a86ba'), (-.7, .15, -6.6, '#4f9a88'), (3.35, .15, -7.3, '#a888d8')): folk(W, x, y, z, c, '#f2d48c')
for x, z in ((-5.4, -3.6), (5.6, -3.4)): lotusf(W, x, -.17, z)
nha_san(-4.6, -13.2, 2.6, '#d4ecc8', '#ffd890', BL); nha_san(1.2, -13.6, 2.3, '#ffe0b8', '#f0a87c', TE); nha_san(6.4, -13.0, 2.4, '#f8c8b8', '#ffd890', BL)
palm(W, -6.3, -1.9, 1.1); palm(W, 6.3, -1.9, 1.1); pt(W, -4.95, -.62, .2, .3, '#3f86a4', fl='#f27a90'); pt(W, 4.95, -.62, .2, .3, '#e08a64', fl='#ffd85a')
# ═══ c · chiếc nia đan khổng lồ làm sàn, hai bục: túi giấy và ruột chuối; hàng cây bẹo phía sau
W.zone('c'); RX, RZ, ZN = 3.55, 1.50, -1.62; n = 52
def nia():
    V_ = [(0, .10, ZN)]+[(RX*q*math.cos(2*math.pi*i/n), .10, ZN+RZ*q*math.sin(2*math.pi*i/n)) for q in (.5, 1.0) for i in range(n)]; F_ = [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+i, 1+n+i, 1+n+(i+1) % n, 1+(i+1) % n) for i in range(n)]
    W.mesh(V_, F_, '#ffe8b4', 'wood', 'bamboo', flip_to=(0, 1, 0)); m = 6; V2 = []
    for i in range(n): a = 2*math.pi*i/n; V2 += [((RX+.07*math.cos(b))*math.cos(a), .08+.09*math.sin(b), ZN+(RZ+.07*math.cos(b))*math.sin(a)) for b in np.linspace(0, 2*math.pi, m+1)[:-1]]
    W.mesh(V2, [(i*m+k, i*m+(k+1) % m, ((i+1) % n)*m+(k+1) % m, ((i+1) % n)*m+k) for i in range(n) for k in range(m)], lambda P, n_: mix('#c8843c', '#f0b868', (np.sin(np.arctan2((P[:, 2]-ZN)/RZ, (P[:, 0]-W.x0)/RX)*46) > 0)*1.), 'trim', smooth_=True)
nia(); W.clear(-3.8, 3.8, -3.3, .0); W.deck(-3.0, 3.0, -2.7, -.55, .10)
XT, XR = -.95, 1.62
W.box((XT, .23, -1.35), (2.62, .26, 1.28), '#4a94b0', 'trim'); W.box((XT, .37, -1.35), (2.74, .05, 1.38), '#fff2d8', 'trim'); W.block(XT, -1.35, 1.36, .70); W.mark('santui', XT, .395, -1.35)
W.box((XR, .28, -1.45), (1.80, .36, .62), '#e0a04c', 'trim'); W.box((XR, .48, -1.45), (1.92, .05, .72), '#fff2d8', 'trim'); W.block(XR, -1.45, .96, .38); [W.add([cap((XR+s*.42, .50, -1.52), (XR+s*.42, .82, -1.52), .07, .05)], '#4a94b0', 'trim', res=.6) for s in (-1, 1)]; W.mark('sancat', XR, 1.13, -1.35)
W.sign('Trong túi giấy', (XT, .245, -.685), 1.15, .20, bg='#c08448', edge='#8c5a34'); W.sign('Trong ruột chuối', (XR, .29, -1.115), 1.25, .20, bg='#3f8ca8', edge='#2f6c88')
for s in (-1, 1): du(s*4.55, -2.0, 2.15, 1.05, ((BL, CR) if s > 0 else (CO, CR))); W.crate(s*4.35, -1.55, .46, col=('#5a9cb4', '#d8ac74')[s > 0]); W.crate(s*4.85, -1.65, .46, col=('#d8ac74', '#5a9cb4')[s > 0])
dong(-4.35, .42, -1.55, .075, ('#e8702c', '#ffc060'), 3, 2); nai(-4.85, .40, -1.65, 1.1, VA); nai(4.35, .40, -1.55, 1.1, XA); [khom(4.85+q*.13, .40, -1.65, .85) for q in (-1, 0, 1)]
for x, l, it in ((-3.0, -.25, ('chuoi', 'khom')), (-1.0, -.12, ('chin', ('#e84c3c', '#ff9c74'), 'chuoi')), (1.35, .12, ('chuoi', ('#e8702c', '#ffc060'), 'khom')), (3.2, .25, ('khom', 'chin'))): beo((x, 0, -3.35), 2.55, l, it); W.block(x, -3.35, .08)
W.bunting((-3.2, 2.42, -3.3), (3.4, 2.42, -3.3), 15, .22); chuoi(-5.9, -3.2, 1.15, True, 1); chuoi(6.1, -3.2, 1.15, True, -1); palm(W, -4.5, -5.0, 1.15); palm(W, 4.6, -5.0, 1.1); chuoi(-2.2, -5.4, 1.2, False); chuoi(2.3, -5.6, 1.2, False)
W.bench(5.9, -1.1, 1.1, '#4a90b0'); pt(W, -3.75, -.45, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, 3.8, -.45, .19, .3, '#3f86a4', fl='#ffd85a'); shr(W, -5.9, -1.2, .38, fl='#f29eb6')
ghe(-3.0, -8.6, 2.8, .4, .42, '#a8704c', '#e8604c', yaw=4, mui=(-.6, .6, '#e8c078', CR)); ghe(3.4, -8.9, 2.8, .4, .42, '#4a8ca8', CR, yaw=-4, mui=(-.6, .6, '#f27a6a', CR)); nha_san(-5.4, -13.4, 2.4, '#c8e8f0', '#f0a87c', CO); nha_san(.6, -13.6, 2.6, '#ffe0b8', '#ffd890', TE); nha_san(6.4, -13.2, 2.5, '#d4ecc8', '#f0a87c', BL)
W.zone('all', 0); W.orchard(kinds=('palm', 'round'), n=3, zr=(-19, -16.5)); forest_dry(W, .2, ('palm', 'round')); W.mountains('low', amp=.8)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
