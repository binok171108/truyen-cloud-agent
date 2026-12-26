import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch36', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=36, path='paving', theme_over=dict(hill=.5)); W_init(W)
CR, BL, TE, RE, YE, OR, WD, GO = '#fffaf0', '#3c80a6', '#458a88', '#e8503c', '#ffc84a', '#f08a4c', '#a8703c', '#f2c65a'
LUA = ('#f0483c', '#ffa62c', '#2f9cc8', '#e85aa0', '#3cb488', '#8c6cd0', '#ffd23c')
KDL = dict(tron=[(.30, -1), (.80, -.62), (1.0, 0), (.80, .62), (.30, 1)], toi=[(.26, -1.15), (.62, -.86), (1.02, -.25), (.80, .35), (.42, .72), (.24, 1.1)], bi=[(.35, -.78), (.95, -.52), (1.18, 0), (.95, .52), (.35, .78)])
def dl(x, y, z, r=.13, c=0, k='tron', day=.10):   # đèn giấy: khung tre thành múi, vành vàng, tua
    col = LUA[c % 7]; X0 = W.x0+x; p = [(r*a, r*b) for a, b in KDL[k]]; top, bot = p[-1][1], p[0][1]
    def mau(P, n): a = np.arctan2(P[:, 2]-z, P[:, 0]-X0); return mix(mix(mix(col, '#fff0b0', ss(-np.abs(P[:, 1]-y), -r*.9, r*.15)*.55), mix_hex(col, '#5a2c3c', .30), ss(np.cos(a*6), .3, .95)*.5), '#ffffff', ss(-np.hypot((P[:, 0]-X0)+r*.3, P[:, 1]-y-r*.35), -r*.6, 0)*.30)
    W.add([lathe(p, (x, y, z), n=12)], mau, 'glow', res=1.0, bake=False)
    W.add([cyl((x, y+top-.004, z), (x, y+top+r*.14, z), p[-1][0]*1.12, n=6), cyl((x, y+bot-r*.14, z), (x, y+bot+.004, z), p[0][0]*1.12, n=6), rod((x, y+bot-r*.1, z), (x, y+bot-r*1.2, z), r*.05, r*.17, m=4), rod((x, y+top, z), (x, y+top+day, z), .007, m=3)], GO, res=.4, bake=False)
def day(p, q, n, cs, r=.13, sag=.22, t0=0):   # dây đèn
    f = lambda t: (p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t-sag*4*t*(1-t), p[2]+(q[2]-p[2])*t); W.add(rods([f(t) for t in np.linspace(0, 1, 9)], .009, m=3), '#5a4450', res=.3, bake=False)
    for i in range(n): x, y, z = f((i+.6)/(n+.2)); k = ('tron', 'toi', 'bi')[(i+t0) % 3]; h = r*KDL[k][-1][1]; dl(x, y-h-.10, z, r, cs+i*(2 if n % 2 else 3), k, .10)
def cot(x, z, h, c='#5a86ba'): W.cyl((x, 0, z), .052, h, c, prof='wood', res=.45); W.box((x, .07, z), (.24, .14, .24), '#d8ccb8', 'stone'); W.ball((x, h+.03, z), .075, YE, res=.45); W.block(x, z, .14)
def doi(x, z, w, h, d, c=('#2f8a6c', '#a0d484')): W.add([ell((x, -.3, z), w, h, d), ell((x+w*.55, -.3, z+.4), w*.6, h*.68, d*.8), ell((x-w*.62, -.3, z+.2), w*.55, h*.55, d*.8)], lambda P, m: mix(mix(c[0], c[1], ss(m[:, 1]+nz3(P, 1.2)*.7, -.2, .95)), '#d4c8b8', ss(-P[:, 1], -.42, -.12)*.8), 'distant', res=.55, bake=False, smooth_=180)
def chau(x, z, s=1.0, c=BL, fl='#f07a9c'):   # chậu hoa lớn
    W.add(lathe([(.15*s, 0), (.25*s, .22*s), (.23*s, .42*s), (.19*s, .50*s), (.21*s, .54*s), (.15*s, .53*s), (0, .48*s)], (x, 0, z), n=14), lambda P, m: mix(c, mix_hex(c, '#fff4e0', .6), ss(-np.abs(P[:, 1]-.34*s), -.05, -.04)*.8), 'stone', res=.6); leafy(W, [(x-.16*s, .66*s, z), (x+.16*s, .68*s, z), (x, .84*s, z)], .19*s, ('#2f8a5c', '#8cd068')); q = W.rs; bloom(W, [(x+q.uniform(-.28, .28)*s, (.62+q.uniform(0, .34))*s, z+.17*s) for _ in range(9)], .05*s, fl); W.block(x, z, .27*s)
def cayhoa(x, z, s=1.0, c=('#ffd23c', '#fff0a0')):   # lim xẹt hoa vàng, thàn mát hoa tím: tán xanh phủ bông
    y = W.h(W.x0+x, z); W.add([cap((x, y-.05, z), (x+.06*s, y+1.5*s, z), .13*s, .09*s), cap((x+.05*s, y+1.2*s, z), (x-.42*s, y+1.9*s, z), .07*s, .05*s), cap((x+.05*s, y+1.3*s, z), (x+.5*s, y+2.0*s, z), .07*s, .05*s)], '#8a6450', 'wood', res=.4)
    P0 = [(x+a*s, y+b*s, z+q*s) for a, b, q in ((-.55, 1.95, 0), (.55, 2.05, 0), (0, 2.35, -.1), (0, 1.95, .2))]; W.add([ell(p, .55*s, .38*s, .45*s) for p in P0], lambda P, n: mix('#2f7c54', '#a4dc6c', ss(n[:, 1]+nz3(P, 4)*.6, -.4, .95)), 'foliage', res=.36, bake=False); q = W.rs
    W.add([ell((p[0]+math.cos(a)*.42*s, p[1]+.12*s+math.sin(a)*.26*s, p[2]+.34*s), .10*s, .075*s, .07*s) for p in P0 for a in np.linspace(-.3, 3.4, 6)+q.uniform(-.2, .2)], lambda P, n: mix(c[0], c[1], ss(n[:, 1], -.2, .9)), res=.22, bake=False); W.block(x, z, .2*s)
# ── a · quảng trường lát đá trên bờ biển: sân khấu, giá treo năm lời hứa, chỗ đặt loa khổng lồ
W.zone('a'); W.water(-46, 6.2, -60, -4.3, y=-.30, shore=.5); W.paving(-7.0, 6.4, -3.75, 2.5, col='#b4cce8')
W.box((-.3, .10, -3.85), (13.4, .26, .26), '#d8ccb8', 'stone'); W.box((-.3, .56, -3.85), (13.4, .08, .20), '#e8dcc8', 'stone')
for k in range(27): W.add(lathe([(.045, .22), (.075, .32), (.04, .44), (.05, .53)], (-6.8+k*.5, 0, -3.85), n=8), CR, 'stone', res=.6)
W.block(-.3, -3.85, 6.7, .16)
xetin(W, -4.65, -1.35)
SX, SW_, ZF, ZS, HS = .45, 4.6, -1.62, -3.35, .30
W.box((SX, HS/2, (ZF+ZS)/2), (SW_, HS, ZF-ZS), BL, 'trim'); W.box((SX, HS+.012, (ZF+ZS)/2), (SW_+.06, .03, ZF-ZS+.05), '#dce8f4', 'wood', 'deck'); W.deck(SX-SW_/2, SX+SW_/2, ZS, ZF, HS+.02)
for k in range(12): a = SX-SW_/2+.19+k*.384; W.mesh([(a-.19, .285, ZF+.012), (a+.19, .285, ZF+.012), (a+.10, .13, ZF+.014), (a, .09, ZF+.014), (a-.10, .13, ZF+.014)], [(0, 4, 3, 2, 1)], (YE, RE, CR, '#7cc8c0')[k % 4], 'trim', flip_to=(0, 0, 1), bake=False)
W.box((.72, .10, ZF+.16), (1.0, .18, .30), '#5a9cc0', 'wood')
# phông vẽ: núi Sơn Trà, biển, mặt trời; hai cột và xà treo năm lời hứa
XL, XR_ = SX-SW_/2+.10, SX+SW_/2-.10; ZP = -3.29
def lop(pts, z, col):   # một lớp tranh vẽ, mép sắc: pts = đường viền trên, đáy phẳng y = .34
    n = len(pts); W.mesh([(x, y, z) for x, y in pts]+[(x, .34, z) for x, y in pts], [(i, n+i, n+i+1, i+1) for i in range(n-1)], col, 'trim', flip_to=(0, 0, 1), bake=False)
W.mesh([(XL+(XR_-XL)*i, .34+1.86*j/8, ZP) for j in range(9) for i in (0, 1)], [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(8)], lambda P, n: mix('#ffeec4', '#4ca8d8', ss(P[:, 1], 1.0, 2.0)), 'trim', flip_to=(0, 0, 1), bake=False)
W.mesh([(.92, 1.66, ZP+.008)]+[(.92+.24*math.cos(t), 1.66+.24*math.sin(t), ZP+.008) for t in np.linspace(0, PI2, 33)], [(0, i, i+1) for i in range(1, 33)], '#ffd45a', 'trim', flip_to=(0, 0, 1), bake=False)
xs = np.linspace(XL, XR_, 40); r1 = lambda x: .98+.42*math.exp(-((x+.2)/.62)**2)+.46*math.exp(-((x-2.0)/.62)**2)+.04*math.sin(x*7); r2 = lambda x: .80+.58*math.exp(-((x+1.25)/.62)**2)+.20*math.exp(-((x-.75)/.6)**2)+.035*math.sin(x*11)
lop([(x, r1(x)) for x in xs], ZP+.014, lambda P, n: mix('#4a9ca8', '#9cd8c8', ss(P[:, 1], .6, 1.5))); lop([(x, r2(x)) for x in xs], ZP+.020, lambda P, n: mix('#2f8a5c', '#8cd47c', ss(P[:, 1], .5, 1.4))); lop([(x, .74+.02*math.sin(x*9)) for x in xs], ZP+.026, lambda P, n: mix('#2f7cb0', '#5cb8d8', ss(P[:, 1], .4, .75))); lop([(x, .58+.025*math.sin(x*9+2)) for x in xs], ZP+.032, lambda P, n: mix('#286ca0', '#8cdce8', ss(P[:, 1], .5, .60)))
for x in (XL-.04, XR_+.04): W.cyl((x, .30, -3.28), .055, 2.05, BL, prof='wood', res=.5); W.ball((x, 2.38, -3.28), .08, YE, res=.5); W.block(x, -3.28, .1)
W.box((SX, 2.24, -3.28), (SW_, .08, .08), BL, 'wood'); W.box((SX, 1.2, -3.32), (SW_-.2, 1.7, .02), BL, 'trim')
W.sign('Đại Hội Kiểm Lâm Nhí', (SX, 2.33, -3.14), 2.5, .38, bg='#c8402e', edge=GO, fg='#fff0b8')
GX0, GX1, GZ, GY = -1.66, .12, -2.62, 1.70   # giá treo lời hứa
for x in (GX0, GX1): W.cyl((x, HS, GZ), .034, GY-HS+.07, '#c89a5c', prof='wood', res=.5); W.block(x, GZ, .10)
W.add([cap((GX0-.10, GY, GZ), (GX1+.10, GY, GZ), .036)], '#d8b06c', 'wood', res=.5)
for k in range(5): x = GX0+.17+k*.36; W.mark(f'moc{k+1}', x, GY-.30, GZ+.075); W.add([rod((x, GY+.01, GZ+.03), (x, GY-.03, GZ+.075), .012, m=5)], RE, res=.4)
BX, BZ = (GX0+GX1)/2, GZ+.30; W.box((BX, .66, BZ), (1.70, .045, .30), '#e8c08c', 'wood'); [W.box((BX+s*.76, .48, BZ), (.06, .34, .22), BL, 'wood') for s in (-1, 1)]; W.box((BX, .59, BZ+.14), (1.70, .10, .02), '#7cc8c0', 'trim'); W.block(BX, BZ, .92, .22)
for k in range(5): W.mark(f'ban{k+1}', GX0+.17+k*.36, .87, BZ-.03)
W.mark('loa', 1.02, HS+.03, -2.55)
# cột cờ đuôi nheo, dây đèn giấy, chậu hoa
cot(-2.55, -1.55, 2.62); cot(3.42, -1.75, 2.62); cot(-6.6, -2.3, 2.75); cot(6.3, -1.9, 2.75)
day((-6.6, 2.72, -2.3), (-2.55, 2.58, -1.55), 5, 0, .15, .20); day((3.42, 2.58, -1.75), (6.3, 2.72, -1.9), 4, 1, .15, .14, 2)
W.bunting((-2.55, 2.62, -1.55), (3.42, 2.62, -1.75), 16, .10) if 0 else None
for x, z, c in ((-3.35, -3.45, 0), (4.35, -3.4, 2), (5.35, -3.45, 1)):   # cờ đuôi nheo nhiều màu dọc bờ kè
    W.cyl((x, .5, z), .022, 1.75, '#fff4dc', prof='trim', res=.4); W.add(extr([(0, 0), (.62, -.10), (.44, -.24), (.62, -.40), (0, -.50)], .02, (x+.02, 2.22, z)), LUA[c], 'trim', res=.6, bake=False); W.add(extr([(0, -.10), (.40, -.17), (.30, -.24), (.40, -.32), (0, -.38)], .026, (x+.02, 2.22, z)), '#fff0c0', 'trim', res=.6, bake=False)
W.mark('gia', 4.05, .012, -.62); W.clear(3.2, 4.8, -1.2, -.1)
chau(-2.42, -2.6, .95, BL); chau(5.05, -1.70, 1.0, BL, '#ffd45a'); chau(3.62, -2.75, .85, '#458a88', '#ff9ab8'); W.bench(5.7, -2.7, 1.1, col='#4a88a6')
fishboat(W, -3.6, -9.5, y=-.34, L=2.6, hull='#3f8ab8', band='#ffb03c', yaw=8); fishboat(W, 3.9, -8.0, y=-.34, L=2.3, hull='#3aa088', band='#e8604c', yaw=-10); basketboat(W, 1.0, -7.4, -.30, .5)
doi(5.0, -30, 7.5, 5.2, 3.4); doi(-10.5, -40, 8.0, 3.2, 3.0, ('#6cb0a8', '#b8dcc0')); palm(W, -7.4, -2.6, 1.15); palm(W, 6.9, -3.0, 1.15)
for k in range(9): W.box((-6.2+k*.62-16, .7+.35*((k*5) % 4), -52), (.46, 1.4+.7*((k*5) % 4), .4), ('#d4e4f0', '#c4d8ec', '#e4ecf0')[k % 3], 'distant', bake=False)   # thành phố bên kia vịnh
# ── b · bìa rừng: hai cây cổ thụ bắc cành qua khoảng trời, đàn voọc ngồi thật cao
W.zone('b'); W.water(-5.0, 5.2, -60, -7.2, y=-.20, shore=1.4)
bark = lambda P, n: mix(mix(mix('#6a4c48', '#b8967c', ss(n[:, 0]*.3+n[:, 1]*.7+nz3(P*[1, 5, 5], 3)*.7, -.7, .9)), '#54383c', ss(np.sin(P[:, 0]*23+np.sin(P[:, 1]*31)*1.5+nz3(P, 6)*2), .72, .98)*.45), '#74b05c', ss(nz3(P, 2.4)+n[:, 1]*.8, .62, 1.0)*.85)
CZ = -3.9; CANH = curve([(-3.5, 1.95, CZ-.1), (-2.4, 2.22, CZ), (-1.0, 2.36, CZ), (.4, 2.40, CZ), (1.8, 2.52, CZ), (3.2, 2.85, CZ-.1)], 8); CX = np.array(CANH)
W.add([rod(CANH[i], CANH[i+1], .15-.085*i/len(CANH), .15-.085*(i+1)/len(CANH), m=12) for i in range(len(CANH)-1)], bark, 'wood', res=.7)
def dinh(x): i = np.interp(x, CX[:, 0], np.arange(len(CX))); return float(np.interp(x, CX[:, 0], CX[:, 1])+.150-.085*i/len(CX)-.008)
for k, x in ((1, -.55), (2, .42), (3, .98), (4, 1.95)): W.mark(f'cho{k}', x, dinh(x), CZ+.01)
caygo(W, -3.75, -4.0, 1.12); caygo(W, 4.0, -4.6, 1.15);  caygo(W, 6.4, -3.3, 1.15)
def tan(L, s=1.0, c=('#2a7c50', '#a8e070')): W.add([ell(p, .46*s, .27*s, .36*s) for p in L], lambda P, n: mix(c[0], c[1], ss(n[:, 1]+nz3(P, 4)*.6, -.5, .95)), 'foliage', res=.34, bake=False)
tan([(-2.75, 2.72, CZ+.1), (-2.3, 2.95, CZ-.1), (-3.2, 3.0, CZ), (2.95, 3.2, CZ), (3.4, 3.0, CZ+.1), (2.55, 3.35, CZ-.2)])
for x, s in ((-1.45, -1), (2.5, 1)):   # nhánh con có lá non, không che các bạn voọc
    y = dinh(x); W.add([rod((x, y-.05, CZ), (x-.12*s, y+.34, CZ-.05), .035, .02, m=6)], bark, 'wood', res=.4); tan([(x-.12*s, y+.42, CZ-.05), (x-.12*s-.2, y+.34, CZ), (x-.12*s+.2, y+.36, CZ)], .45, ('#4c9c4c', '#cdf08c'))
dayleo(W, -3.4, -2.6, 2.7, CZ+.2, 4, .8, hoa='#ffd23c'); dayleo(W, 3.0, 3.7, 2.7, CZ+.2, 3, .9)
for x in (-1.15, 1.42, 2.75): duongxi(W, x, CZ+.02, .24, y=dinh(x)-.03, n=8)
W.add([ell((x, dinh(x)-.02, CZ+.03), .15, .035, .09) for x in (-1.8, -1.05, 1.5, 2.2, 2.9)], '#7cbc5c', res=.4)
W.fence(-4.0, -.98, 4.2, -.98, 'rope'); W.sign('Ngắm từ xa\nkhông cho ăn', (-3.15, .98, -1.16), 1.20, .56, bg='#fff4dc', fg='#c8483a', edge=TE, post=True)
W.paving(-6.0, 6.0, -.80, 2.5, col='#d8e0d4', y=.010); W.mark('nhom', .62, .0, -.42); W.block(.62, -.42, .22)
W.bench(3.35, -.50, 1.0, col='#c08458') if 0 else None
lato(W, -4.6, -1.9, .95); lato(W, 4.7, -2.2, 1.0); duongxi(W, -2.1, -2.2, .55); duongxi(W, 2.3, -1.9, .5); duongxi(W, .2, -2.7, .6); chuoihoa(W, -5.0, -3.0, 1.05); chuoihoa(W, 5.2, -2.6, 1.05); dacum(W, 1.2, -2.6, .42, '#c4ccd0'); dacum(W, -1.2, -3.1, .5, '#c4ccd0'); lato(W, 2.9, -3.2, .8); lato(W, -.6, -4.6, .7); lato(W, 1.5, -4.8, .7)
cayhoa(-6.0, -4.9, 1.0, ('#b07ad8', '#ecd0ff')); cot(-5.3, -1.15, 2.45, TE); cot(5.3, -1.15, 2.45, TE); dl(-5.3+.28, 2.08, -1.15, .13, 2, 'toi', .12); dl(5.3-.28, 2.08, -1.15, .13, 1, 'tron', .12); [W.add([cap((s*5.3, 2.36, -1.15), (s*5.0, 2.36, -1.15), .02)], WD, res=.4) for s in (-1, 1)]
doi(-13, -34, 7.0, 4.4, 3.2); doi(12.5, -34, 7.0, 4.6, 3.2)
# ── c · vòm thẻ giữa bãi cỏ cuối rừng
W.zone('c'); W.paving(-5.6, 5.6, -2.95, 2.5, col='#dcd6e4', y=.010); VZ, Y0 = -2.05, .36; DX, DY = .345, .44; cong = lambda x: .16*(1-(x/1.9)**2)
NEN = '#3c7c9c'; L_ = [(x, .0, .0) for x in np.linspace(-1.96, 1.96, 29)]
def bang(x0, x1, y0f, y1f, n):   # tấm ván sau thẻ, mép trên và dưới cong theo hàng thẻ
    xs = np.linspace(x0, x1, n); V_ = [(x, y, VZ-.04) for x in xs for y in (y0f(x), y1f(x))]; W.mesh(V_, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n-1)], lambda P, m: mix('#2f6c8c', '#5aa4b8', ss(P[:, 1], .3, 2.3)), 'trim', flip_to=(0, 0, 1)); W.mesh([(a, b, VZ-.075) for a, b, _ in V_], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(n-1)], '#2f6c8c', 'trim', flip_to=(0, 0, -1))
lo, hi = lambda x: Y0-.05+cong(x), lambda x: Y0+4*DY+.05+cong(x); mid = lambda x: Y0+3*DY-.01+cong(x)
bang(-1.95, -.535, lo, hi, 9); bang(.535, 1.95, lo, hi, 9); bang(-.56, .56, mid, hi, 7)
def vien(pts, r=.05, c=WD): W.add(rods(pts, r, m=7), lambda P, n: mix('#a8683c', '#e8b470', ss(n[:, 1]*.6+n[:, 2]*.6, -.3, .9)), 'wood', res=.6)
xs = np.linspace(-1.97, 1.97, 15); vien([(-1.98, 0, VZ-.03)]+[(-1.98, Y0+2*DY, VZ-.03)]+[(x, hi(x)+.05, VZ-.03) for x in xs]+[(1.98, Y0+2*DY, VZ-.03), (1.98, 0, VZ-.03)], .062)
vien([(-.545, 0, VZ-.03), (-.545, mid(-.545)-.02, VZ-.03), (0, mid(0)-.01, VZ-.03), (.545, mid(.545)-.02, VZ-.03), (.545, 0, VZ-.03)], .036); [vien([(s*x, lo(x)-.03, VZ-.03) for x in np.linspace(.545, 1.97, 6)], .036) for s in (-1, 1)]
for x in (-1.26, 1.26): W.block(x, VZ-.03, .80, .13)
W.block(0, VZ, .55, .18); W.box((0, .07, VZ), (1.02, .14, .34), '#c8b8a8', 'stone'); W.cyl((0, .14, VZ), .05, .26, '#8c9cb0', prof='trim', res=.6)
W.mark('vom', 0, Y0, VZ); W.mark('guong', 0, 1.02, VZ)
leafy(W, [(x, hi(x)+.10, VZ-.08) for x in np.linspace(-2.0, 2.0, 15)], .13, ('#2f8a5c', '#9ce070'), res=.3); q = W.rs; [W.ball((x, hi(x)+.13, VZ+.05), .055, ('#ffd23c', '#f07a9c', '#fff4e4')[k % 3], res=.3) for k, x in enumerate(np.linspace(-1.95, 1.95, 13))]
[W.ball((s*2.0, y, VZ+.05), .05, ('#ffd23c', '#f07a9c', '#fff4e4')[k % 3], res=.3) for s in (-1, 1) for k, y in enumerate((.6, 1.0, 1.4, 1.8))]; leafy(W, [(s*2.04, y, VZ-.05) for s in (-1, 1) for y in (.25, .55, .95, 1.35, 1.7)], .12, ('#2f8a5c', '#9ce070'), res=.3)
for s in (-1, 1): cot(s*3.35, -1.95, 2.42); cot(s*5.4, -1.5, 2.6)
day((-5.4, 2.56, -1.5), (-3.35, 2.40, -1.95), 3, 2, .145, .14); day((3.35, 2.40, -1.95), (5.4, 2.56, -1.5), 3, 4, .145, .14, 1); day((-3.35, 2.40, -1.95), (-2.05, 1.95, VZ-.1), 1, 3, .14, .04); day((2.05, 1.95, VZ-.1), (3.35, 2.40, -1.95), 1, 0, .14, .04)
W.sign('Ba mươi sáu\nThẻ Siêu Lạ', (-4.72, .90, -1.25), 1.10, .54, bg=TE, edge='#2f6664', post=True)
chau(2.75, -1.55, .9, '#c8604c', '#ffd45a'); caygo(W, -5.5, -3.4, 1.15); caygo(W, 5.6, -3.6, 1.15); lato(W, -4.4, -2.5, 1.0); lato(W, 4.3, -2.6, 1.0); duongxi(W, -2.6, -2.6, .55); duongxi(W, 2.65, -2.7, .55); chuoihoa(W, -3.7, -3.3, 1.1); chuoihoa(W, 3.75, -3.5, 1.1); cayhoa(1.9, -5.2, 1.0, ('#b07ad8', '#ecd0ff')); cayhoa(-2.0, -5.4, 1.05); duongxi(W, 6.0, -1.2, .5); lato(W, 6.8, -1.9, .9)
# ── chung
W.zone('all', 0)
cayhoa(-19.9, -4.9, 1.05) if 0 else None; cayhoa(6.6, -4.6, 1.1); cayhoa(18.9, -3.4, 1.1); cayhoa(-20.6, -2.4, 1.05)
lato(W, -5.9, -2.0, .9); duongxi(W, 6.6, -1.3, .5)
forest_dry(W, .75); W.trees = [t for t in W.trees if not (t[0] < 5.6 and t[2] < -5 and not (-7.0 < t[0] < -5.2))]; W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
