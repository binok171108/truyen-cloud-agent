import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
# Rừng khộp Tây Nguyên mùa khô: cây thấp, thưa tán, lá vàng đỏ, trời xanh khô, suối cạn giữa cát và đá, vài bụi tre
KH = dict(ground=['#c8c07c', '#dcd498', '#a8a870'], far=['#a8b888', '#ccd09c'], hill=.55, leaf=['#c87c64', '#ec9a5c', '#f8bc5c', '#fde08c'], grass=['#f6e6a0', '#d8cc7c', '#a4b06c', '#6c9470'], density=.55, flowers=dict(butter=.5), mount=['#7ca0cc', '#a8c0e0', '#e4ecf8'], bark=['#566084', '#7c7c98', '#a8a0b0'], edge='#e0b478', waterCol=['#4ca8cc', '#84d0e0', '#2f88b0', '#e8f8fa'], beach=0)
W = World('/home/user/book/ch34', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=34, path='dirt', theme_over=KH); W_init(W)
CR, BL, TE, RE, YE, GO, NG = '#fff6e2', '#3c80a6', '#458a88', '#d8503c', '#ffc84a', '#8a5f4c', '#b8785c'; r = W.rs
LA = (('#ee7440', '#ffb060'), ('#f0a838', '#ffe070'), ('#e8685c', '#ff9c70'), ('#a8bc50', '#ecec88'))
def khop(x, z, s=1.0, H=2.5, mau=None, xanh=False):   # cây dầu, cà chít: thân mảnh nứt sẫm, vài nhánh, tán thưa từng chùm lá to
    y = W.h(W.x0+x, z); le = r.uniform(-.16, .16)*s; q = lambda t: (x+le*t*t*2, y-.05+H*t*s, z); bark = lambda P, n: mix('#4c5474', '#a49cac', ss(n[:, 0]*.5+n[:, 2]*.5+nz3(P*np.array([5, 1.4, 5]), 3)*.8, -.5, .7))
    W.add([cyl(q(0), q(.4), .125*s, .092*s, n=9), cyl(q(.4), q(.75), .092*s, .066*s, n=8), cyl(q(.75), q(1.05), .066*s, .030*s, n=7)], bark, 'wood', res=.32, bake=False, smooth_=180); T_ = []
    for k, (t, a) in enumerate(((.52, 2.9), (.62, .3), (.72, 2.4), (.80, .8), (.9, 1.8))): b = q(t); L = r.uniform(.55, .85)*s; e = (b[0]+math.cos(a)*L, b[1]+math.sin(a)*L*.7+.12*s, b[2]+r.uniform(-.25, .3)*s); W.add([cyl(b, e, .044*s, .018*s, n=6)], bark, 'wood', res=.25, bake=False, smooth_=180); T_.append(e)
    T_.append((q(1.08)[0], q(1.08)[1]+.08*s, z)); V_, F_ = [], []; m = mau or r.choice(LA[:3])
    for i, (a, b, c) in enumerate(T_):
        c0, c1 = m if i % 3 else r.choice(LA); W.add([ell((a+p*.22*s, b+o*s, c+u*s), .27*s, .17*s, .23*s) for p, o, u in ((-1, .02, .02), (1, .06, -.04), (0, .17, .03))[:3 if z > -5.2 else 2]], lambda P, n, c0=c0, c1=c1: mix(c0, c1, ss(n[:, 1]+nz3(P, 7)*.8, -.5, .8)), 'foliage', res=.20 if z > -5.2 else .15, bake=False, smooth_=180)
        for _ in range(7 if z > -5 else 3):   # lá to rời rạc quanh chùm
            p = np.array([a+r.uniform(-.46, .46)*s, b+r.uniform(-.20, .36)*s, c+r.uniform(-.05, .34)*s]); w = r.uniform(.055, .085)*s; an = r.uniform(0, 3.1); d = np.array([math.cos(an), math.sin(an)*.8-.25, .3])*w*1.6; u = np.array([-math.sin(an), math.cos(an), .2])*w*.6; j = len(V_); V_ += [tuple(p-d), tuple(p+u), tuple(p+d), tuple(p-u)]; F_.append((j, j+1, j+2, j+3))
    W._two(V_, F_, lambda P, n: mix(m[0], '#ffe07c', ss(nz3(P, 9), -.5, .6))); W.clear(x-.2, x+.2, z-.2, z+.2); z > -3.2 and W.block(x, z, .17*s)
def larung(x0, x1, z0, z1, n):   # lá khô rụng đầy đất
    V_, F_ = [], []; C_ = []
    for _ in range(n):
        a, c = r.uniform(x0, x1), r.uniform(z0, z1); y = W.h(W.x0+a, c)+.012; w = r.uniform(.035, .062); t = r.uniform(0, 6.28); d, u = (math.cos(t)*w*1.5, math.sin(t)*w*1.5), (-math.sin(t)*w*.7, math.cos(t)*w*.7); j = len(V_); V_ += [(a-d[0], y, c-d[1]), (a+u[0], y+.012, c+u[1]), (a+d[0], y+.004, c+d[1]), (a-u[0], y+.012, c-u[1])]; F_.append((j, j+1, j+2, j+3))
    W.mesh(V_, F_, lambda P, n: mix('#c8482c', '#ffcc54', ss(nz3(P, 5), -.35, .45)), 'foliage', bake=False, flip_to=(0, 1, 0))
def gui(x, y, z, s=1.0):   # chiếc gùi đan của người Tây Nguyên
    W.add(lathe([(0, 0), (.10*s, 0), (.115*s, .08*s), (.155*s, .34*s), (.165*s, .36*s), (.145*s, .36*s), (.10*s, .10*s), (0, .06*s)], (x, y, z), n=16), lambda P, n: mix('#b87c48', '#f0c484', ss(np.sin((P[:, 1]-y)*110/s)*np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-W.x0-x)*12), -.4, .6)), 'wood', res=.7); W.add([cyl((x, y+.20*s, z), (x, y+.235*s, z), .137*s, .141*s, n=16)], RE, 'trim', res=.6)
def ca(x, z, s=.5, n=9): coto(W, x, z, s, '#a88c44', '#f8e4a0', n)
def dau(x, z, s=.17):   # dấu chân voi tròn, có vết móng
    y = W.h(W.x0+x, z)+.012; a = [PI2*k/16 for k in range(16)]; D = lambda q, h, c: W.mesh([(x, y+h, z)]+[(x+q*math.cos(t), y+h, z+q*math.sin(t)) for t in a], [(0, 1+(k+1) % 16, 1+k) for k in range(16)], c, 'stone', flip_to=(0, 1, 0)); D(s, 0, '#a87c50'); D(s*.8, .004, '#8c6444'); [W.mesh([(x+math.cos(t)*s*1.0+p*s*.2, y+.005, z+math.sin(t)*s*1.0+q*s*.15) for p, q in ((-1, 0), (0, 1), (1, 0), (0, -1))], [(0, 1, 2, 3)], '#8c6444', 'stone', flip_to=(0, 1, 0)) for t in (-.7, -.35, 0, .35, .7)]
def tre(x, z, s=1.0): W.tree(x, z, s, 'bamboo')
W.zone('all', 0); W.water(-70, -6.4, -8.8, -5.6, y=-.10, shore=1.0); W.water(-5.0, 5.2, -5.7, -2.75, y=-.12, shore=.85); W.water(6.6, 70, -9.6, -6.6, y=-.10, shore=1.0)
# ── a · trạm gỗ của anh Bản Đôn, suối ở phía sau
W.zone('a'); xetin(W, -2.75, -1.05)
X, ZF, D_ = 2.0, -1.62, 1.95; ZB = ZF-D_+.04
W.room(X, ZF, w=3.3, d=D_, h=1.98, wall=('planks', '#e0b488'), floor=('deck', '#f4e0c0'), roof=('shingle', '#5a94b4'), rtype='gable', back_window=[(X-.95-X, 1.25, .72, .66), (.95, 1.25, .72, .66)], side=.55, posts='#3f7f9c', beam='#3f7f9c', rh=3.05, oh=.34, ridge='#2f6484')
W.sign('Trạm Bạn Của Voi', (X, 2.02, ZF+.24), 1.85, .34, bg=RE, edge='#a03c34'); W.picture(X, 1.28, ZB, .62, .50, 'hill'); W.hanglamp(X+.95, 1.95, -2.35, YE); W.wallshelf(X, .88, ZB, .8, 'jars')
W.table(X-.55, -2.75, 1.05, .5, .52, id='ban', col='#e0b078', leg=BL); openbook(W, X-.68, .53, -2.70, .8); gui(X+.62, .06, -2.85, 1.05); gui(X+1.05, .06, -2.65, .85); gui(X-1.38, .05, -1.30, .8)
[W.add([cyl((X-1.30+k*.30, 1.80, ZF+.10), (X-1.30+k*.30, 1.80, ZF+.13), .085-.012*k, n=16), ball((X-1.30+k*.30, 1.80, ZF+.135), .026)], '#d8a03c', 'trim', res=.5) for k in range(3)]   # dàn chiêng nhỏ treo hiên
W.bench(X+.35, -1.22, .8, col='#c8925c', back=False)
W.mark('gia', 3.95, .012, -.62); W.clear(3.2, 4.7, -1.2, -.1)
# bồ nước gỗ ghép trên giàn, máng tre dẫn nước xuống máng đá cho voi
TX, TZ = 5.45, -2.2
for a in (-1, 1):
    for b in (-1, 1): W.cyl((TX+a*.42, 0, TZ+b*.34), .055, .85, GO, prof='wood', res=.4)
W.box((TX, .88, TZ), (1.12, .08, .92), '#d8a46c', 'wood', 'planks'); W.add([cyl((TX, .92, TZ), (TX, 1.62, TZ), .47, .44, n=22)], lambda P, n: mix('#a87448', '#e8b480', ss(np.sin(np.arctan2(P[:, 2]-TZ, P[:, 0]-W.x0-TX)*18), -.3, .3)), 'wood', res=1.0); [W.add([cyl((TX, y_, TZ), (TX, y_+.05, TZ), .482-.02*(y_-.9), n=22)], BL, 'trim', res=.8) for y_ in (1.0, 1.42)]; W.add([cyl((TX, 1.60, TZ), (TX, 1.63, TZ), .40, n=20)], '#7cd0ec', 'trim', res=.7); W.block(TX, TZ, .56, .48); W.clear(TX-.7, TX+.7, TZ-.6, TZ+.6)
W.add(rods([(TX-.40, 1.05, TZ+.30), (TX-.85, .80, TZ+.62), (TX-1.15, .62, TZ+.80)], .040, m=7), '#a8c460', 'foliage', res=.5)
khop(-5.0, -2.4, 1.05); khop(4.75, -3.6, 1.05, mau=LA[1]); khop(6.9, -1.5, 1.0, mau=LA[0]); khop(-6.6, -4.6, 1.1, mau=LA[1]); tre(-4.2, -4.9, .85); tre(5.9, -5.0, .85)
dacum(W, -4.55, -.85, .40, '#d8d0c8'); W.rock(-.5, -4.9, .24, '#d8d0c8'); W.rock(.35, -5.1, .17, '#d8d0c8'); khuc(W, -5.9, -.75, .9, .11, 8, nam=False)
for x, z, s in ((-1.05, -2.7, .42), (-4.4, -3.2, .5), (3.95, -2.1, .42), (6.4, -.85, .42), (-3.6, -4.6, .5), (.2, -1.75, .30)): ca(x, z, s)
dau(-.62, -1.45); dau(-1.05, -2.05); dau(-.55, -2.65)
larung(-6.5, 6.5, -3.4, 1.45, 110)
# ── b · vũng nước cuối mùa khô, bãi cát, hàng rào thấp là vạch đứng của người
W.zone('b')
W.fence(-4.0, -.62, 4.2, -.62, 'log', col='#7f95b4'); W.sign('Vạch đứng ngắm voi', (-3.62, 1.02, -.95), 1.45, .30, bg=TE, edge='#2f6664', post=True); W.sign('Nói khẽ, không cho ăn', (3.98, .98, -.95), 1.40, .28, bg='#fff4dc', fg='#b8483a', edge='#e0a45c', post=True)
dun(W, .02, -3.36, 1.35, .74, .60, '#fff0d0', '#e0c498'); dun(W, 1.0, -7.2, 6.6, .85, 1.0, '#fff0d0', '#e0c498'); dun(W, -4.6, -6.7, 2.6, .55, .8, '#fff0d0', '#e0c498'); dacum(W, 4.35, -5.7, .66, '#dcd4cc', 5); dacum(W, -4.55, -4.4, .55, '#dcd4cc', 4); [W.rock(x, z, s, '#dcd4cc') for x, z, s in ((3.2, -2.35, .22), (3.7, -2.55, .15), (-3.7, -2.35, .24), (-2.0, -2.2, .13), (1.1, -2.15, .12), (4.9, -3.3, .28))]
khop(-5.6, -2.3, 1.05, mau=LA[0]); khop(5.7, -2.2, 1.05, mau=LA[1]); khop(-3.2, -8.4, 1.15, mau=LA[2]); khop(3.6, -8.6, 1.15, mau=LA[0]); khop(.4, -9.2, 1.15, mau=LA[3]); khop(6.6, -6.4, 1.1, mau=LA[2]); khop(-6.7, -6.2, 1.1, mau=LA[1]); tre(-5.4, -4.9, .95); tre(5.7, -4.6, .95)
reeds(W, -4.35, -2.6, 9, .6); reeds(W, 4.45, -2.55, 9, .6); reeds(W, 2.7, -5.75, 9, .5); [ca(x, z, s) for x, z, s in ((-2.6, -1.35, .32), (.2, -1.25, .26), (2.35, -1.35, .30), (4.9, -1.25, .40), (-5.1, -1.2, .42), (-1.9, -6.3, .5), (3.0, -6.6, .5))]
W.tree(-4.4, -9.3, .9); larung(-6, 6, -2.0, 1.45, 95); larung(-4, 5, -7.4, -6.0, 40); khuc(W, -4.95, -.72, .7, .10, 5, nam=False)
# ── c · sàn gỗ là lát cắt một cây lớn, phông vải hình mái nhà dài
W.zone('c')
SX, SZ, RX, RZ = .15, -1.85, 2.45, 1.42; na, nr = 56, 9; V_ = [(SX, .14, SZ)]+[(SX+RX*k/nr*(1+.02*math.sin(a*5))*math.cos(a), .14, SZ+RZ*k/nr*(1+.02*math.sin(a*5))*math.sin(a)) for k in range(1, nr+1) for a in np.linspace(0, PI2, na+1)[:-1]]
F_ = [(0, 1+(i+1) % na, 1+i) for i in range(na)]+[(1+(k-1)*na+i, 1+(k-1)*na+(i+1) % na, 1+k*na+(i+1) % na, 1+k*na+i) for k in range(1, nr) for i in range(na)]
W.mesh(V_, F_, lambda P, n: mix('#f6dcac', '#d8a468', (np.round(np.hypot((P[:, 0]-W.x0-SX)/RX, (P[:, 2]-SZ)/RZ)*nr) % 2)*.75), 'wood', flip_to=(0, 1, 0))
A2 = np.linspace(0, PI2, na+1); VB = [(SX+RX*1.02*(1+.02*math.sin(a*5))*math.cos(a), y_, SZ+RZ*1.02*(1+.02*math.sin(a*5))*math.sin(a)) for y_ in (.145, -.05) for a in A2]; W.mesh(VB, [(i, i+1, na+2+i, na+1+i) for i in range(na)], lambda P, n: mix('#6e4c48', '#a87c60', ss(np.sin(np.arctan2(P[:, 2]-SZ, P[:, 0]-W.x0-SX)*40), -.4, .6)), 'wood', flip_to=(0, 0, 1)); W.block(SX, SZ, 2.42, 1.36); W.clear(SX-2.6, SX+2.6, -3.5, -.35); W.mark('be', SX, .14, SZ)
# khung nhà dài: hai cột, đòn nóc cong xòe ra hai đầu, vải kem viền thổ cẩm
ZP = -3.62; top = lambda x: 2.72+.22*(x/2.6)**2
for s in (-1, 1): W.add([cyl((s*1.98, -.05, ZP), (s*2.12, 2.80, ZP), .095, .075, n=10)], GO, 'wood', res=.6); W.block(s*2.02, ZP, .13); W.add([cyl((s*2.35, top(2.35)-.08, ZP), (s*2.95, 3.32, ZP), .060, .035, n=8), cyl((s*2.75, top(2.6)-.02, ZP), (s*2.30, 3.26, ZP), .050, .030, n=8)], '#a8744c', 'wood', res=.5)
W.add(rods([(x, top(x)+.05, ZP) for x in np.linspace(-2.75, 2.75, 9)], .075, m=8), '#a8744c', 'wood', res=.6); nx = 41; xs_ = np.linspace(-1, 1, nx); rows = (0, .11, .22, .33, .7, 1.0)
VV = [(x*(2.32-.46*t), (top(x*2.3)-.03)*(1-t)+.17*t, ZP+.07+.030*math.sin(x*17)*(.3+t)) for t in rows for x in xs_]
W.mesh(VV, [(k+j*nx, k+1+j*nx, k+1+(j+1)*nx, k+(j+1)*nx) for j in range(3, 5) for k in range(nx-1)], lambda P, n: mix('#fff6e4', '#d4ecf2', ss(P[:, 1], .3, 2.2)), 'trim', flip_to=(0, 0, 1), bake=False)
W.mesh(VV, [(k+j*nx, k+1+j*nx, k+1+(j+1)*nx, k+(j+1)*nx) for j in range(0, 3) for k in range(nx-1) if j == 0], '#2f5f94', 'trim', flip_to=(0, 0, 1), bake=False); W.mesh(VV, [(k+j*nx, k+1+j*nx, k+1+(j+1)*nx, k+(j+1)*nx) for j in (2,) for k in range(nx-1)], '#2f5f94', 'trim', flip_to=(0, 0, 1), bake=False)
W.mesh(VV, [(k+nx, k+1+nx, k+1+2*nx, k+2*nx) for k in range(nx-1)], '#d8503c', 'trim', flip_to=(0, 0, 1), bake=False)
for k in range(19): x = -2.05+k*.228; y_ = top(x)-.03; m_ = y_*(1-.165)+.17*.165; W.mesh([(x-.075, m_, ZP+.125), (x, m_-.105, ZP+.125), (x+.075, m_, ZP+.125), (x, m_+.105, ZP+.125)], [(0, 1, 2, 3)], ('#ffd45a', '#fff6e2')[k % 2], 'trim', flip_to=(0, 0, 1), bake=False)
# lùm tre và bụi lá che phía sau chú voi mẫu
for x, z, s in ((-2.0, -2.35, 1.0), (-2.5, -1.9, .92)): bam(W, x, z, s, 5)
def bulum(pts, R_, m, n=8):   # bụi lá khộp: nhiều chùm nhỏ và lá to rời, không tròn trịa
    V_, F_ = [], []
    for i, (a, b, c) in enumerate(pts):
        c0, c1 = m[i % len(m)]; W.add([ell((a+p*.55*R_, b+o*R_, c+u*R_), .86*R_, .46*R_, .62*R_, (0, 0, p*18)) for p, o, u in ((-1, .0, .1), (1, .15, 0), (0, .5, -.05))], lambda P, n_, c0=c0, c1=c1: mix(c0, c1, ss(n_[:, 1]+nz3(P, 8)*.8, -.5, .8)), 'foliage', res=.20, smooth_=180)
        for _ in range(n):
            t = r.uniform(0, 3.14); q = r.uniform(.8, 1.25)*R_; p = np.array([a+math.cos(t)*q, b+.15*R_+math.sin(t)*q*.75, c+.42*R_]); w = r.uniform(.05, .075); d = np.array([math.cos(t), math.sin(t)-.5, .3])*w*1.7; u = np.array([-math.sin(t), math.cos(t), .2])*w*.7; j = len(V_); V_ += [tuple(p-d), tuple(p+u), tuple(p+d), tuple(p-u)]; F_.append((j, j+1, j+2, j+3))
    W._two(V_, F_, lambda P, n_: mix('#ee7440', '#ffe07c', ss(nz3(P, 6), -.4, .4)))
bulum([(-1.60, .42, -1.42), (-2.10, .50, -1.35), (-1.78, .92, -1.50), (-1.48, 1.22, -1.66), (-1.95, 1.30, -1.62), (-1.62, 1.66, -1.78), (-1.50, .8, -2.6), (-1.55, 1.5, -2.6)], .34, (('#6ca060', '#c4dc78'), ('#94ac54', '#e0e48c'), LA[1])); bulum([(-2.45, .30, -1.12), (-1.95, .26, -1.02)], .26, (LA[0], LA[1]), 6); W.block(-2.0, -1.75, .85, .75)
W.sign('Bên trong chiếc vòi', (3.95, 1.32, -1.75), 1.45, .32, bg=RE, edge='#a03c34', post=True); W.mark('nhom', -3.35, .0, -.75)
khop(-5.3, -2.7, 1.05, mau=LA[1]); khop(5.2, -2.6, 1.08, mau=LA[0]); khop(3.5, -4.2, 1.0, mau=LA[2]); khop(-3.6, -4.4, 1.0, mau=LA[0]); khop(6.7, -4.2, 1.0, mau=LA[1]); khop(-6.5, -4.6, 1.0, mau=LA[2]); tre(4.6, -5.2, .9); tre(-4.9, -5.6, .9)
gui(4.75, W.h(W.x0+4.75, -1.35), -1.35, 1.15); gui(5.15, W.h(W.x0+5.15, -1.1), -1.1, .9); W.block(4.95, -1.22, .40, .28); dacum(W, -4.75, -1.3, .42, '#d8d0c8'); jar(W, 5.35, W.h(W.x0+5.35, -1.9), -1.9, .20, .46, BL, CR); W.block(5.35, -1.9, .22); [ca(x, z, s) for x, z, s in ((3.1, -2.7, .42), (-4.1, -1.9, .42), (5.7, -1.5, .4), (-5.7, -1.4, .42), (2.7, -4.0, .45))]
larung(-6, 6, -1.0, 1.45, 90); larung(-6, -3, -4, -1, 25); larung(3, 6.5, -4, -1, 25)
# ── chung
W.zone('all', 0)
for x, z in ((-6.4, -3.0), (6.4, -3.6), (-19.6, -3.6), (19.8, -3.4), (-17.2, -9.6), (-10.2, -9.8), (10.0, -10.6), (19.0, -10.2)): khop(x, z, r.uniform(1.0, 1.2))
forest_dry(W, .5, s=.82); W.mountains('soft', amp=.75)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
