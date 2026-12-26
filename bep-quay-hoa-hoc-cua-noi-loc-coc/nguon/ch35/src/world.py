import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch35', zones=dict(a=-12.5, b=0, c=12.5), theme='city', seed=35, path='tiles'); W_init(W)
CR, BL, TE, CO, YE, PK = '#fffaf0', '#3c80a6', '#458a88', '#ee6a54', '#f2b84c', '#f6a4b4'
def gai(L_, col, prof='prop'):   # nhiều quả ớt nhỏ nhọn đầu: (gốc, hướng, dài, bán kính), mỗi quả 9 tam giác
    V_, F_ = [], []
    for p, d, L, r in L_:
        d = np.array(d, float); d /= np.linalg.norm(d); a = np.cross(d, (0, 0, 1.)); a = a if np.linalg.norm(a) > .1 else np.cross(d, (1., 0, 0)); a /= np.linalg.norm(a); b = np.cross(d, a); p = np.array(p, float); k = len(V_)
        V_ += [tuple(p+r*.75*(math.cos(q)*a+math.sin(q)*b)) for q in (0, 2.09, 4.19)]+[tuple(p+d*L*.42+r*(math.cos(q)*a+math.sin(q)*b)) for q in (0, 2.09, 4.19)]+[tuple(p+d*L+b*r*.6)]
        o = p+d*L*.45
        for f in [(k+i, k+(i+1) % 3, k+3+(i+1) % 3, k+3+i) for i in range(3)]+[(k+3+i, k+3+(i+1) % 3, k+6) for i in range(3)]: A = np.array([V_[q] for q in f]); m = np.cross(A[1]-A[0], A[2]-A[0]); F_.append(f if np.dot(m, A.mean(0)-o) > 0 else f[::-1])
    W.mesh(V_, F_, col, prof, bake=False, smooth_=True)
def denl(x, y, z, r=.13, c='#f2604c', L=.12, kieu=0):   # đèn lồng: 0 tròn, 1 dài, 2 trám
    k = (r, r*.86, r) if kieu == 0 else (r*.72, r*1.25, r*.72)
    if kieu < 2: W.add([ell((x, y, z), *k)], lambda P, n: mix(shade(c, .06), '#fff0b0', ss(np.cos(np.arctan2(P[:, 2]-z, P[:, 0]-x)*8)*.2+n[:, 2]*.5, .2, 1.05)*.72), res=.31); W.add([ell((x, y, z), k[0]*1.02, k[1]*1.02, k[2]*1.02)], c, 'glow', res=.26)
    else: k = (r, r*1.1, r); W.add([cyl((x, y, z), (x, y+r*1.1, z), r, r*.25, n=6), cyl((x, y-r*1.1, z), (x, y, z), r*.25, r, n=6)], c, res=.5); W.add([cyl((x, y, z), (x, y+r*1.12, z), r*1.02, r*.26, n=6), cyl((x, y-r*1.12, z), (x, y, z), r*.26, r*1.02, n=6)], c, 'glow', res=.5)
    h = k[1]; W.add([cyl((x, y+h*.86, z), (x, y+h*1.1, z), r*.42), cyl((x, y-h*1.1, z), (x, y-h*.86, z), r*.42)], '#f0c04c', res=.16); W.add([cap((x, y-h*1.1, z), (x, y-h*1.75, z), .015)], '#e8a03c', res=.16)
LAN = ['#f2604c', '#ffc040', '#3cb0c4', '#f28ab4', '#7cc460', '#9a7ce0']
def dayden(p0, p1, n, k0=0, r=.12, sag=.22):
    q = [tuple(p0[i]+(p1[i]-p0[i])*t-(sag*math.sin(math.pi*t) if i == 1 else 0) for i in range(3)) for t in np.linspace(0, 1, n+1)]; W.add(tube(q, .008), '#5c5a7c', res=.2); [denl(a[0], a[1]-r*1.35, a[2], r*(1, .92, 1.05)[k % 3], LAN[(k+k0) % 6], .05, (k+k0) % 3) for k, a in enumerate(q[1:-1])]
def cot(x, z, h, c=BL): W.cyl((x, 0, z), .04, h, c, prof='trim', res=.4); W.ball((x, h+.03, z), .06, YE, res=.35); W.cyl((x, 0, z), .09, .1, CR, prof='trim', res=.4); W.block(x, z, .1)
def cua(x, y, z, w, h, sh, on=True):   # cửa sổ sáng đèn, cánh chớp
    W.box((x, y, z+.02), (w+.10, h+.10, .05), CR, 'trim'); W.box((x, y, z+.035), (w, h, .05), '#ffe6a0' if on else '#9cd0ea', 'trim'); on and W.box((x, y, z+.045), (w*.98, h*.98, .04), '#ffd880', 'glow'); W.box((x, y, z+.066), (.03, h, .03), CR, 'trim'); W.box((x, y+h*.12, z+.066), (w, .03, .03), CR, 'trim'); [W.box((x+s*(w*.5+.13), y, z+.045), (.16, h+.06, .05), sh, 'trim') for s in (-1, 1)]
def nhaong(x, z, w, h, wall, vien, dr, aw=None, kieu=0, d=2.0, on=(1, 0), xa=False):   # nhà ống phố đêm: mái bằng hoặc đầu hồi cong, ban công, cửa chớp
    W.box((x, h/2, z-d/2), (w, h, d), wall, 'architecture', 'plaster'); W.box((x, h+.03, z-d/2+.03), (w+.12, .12, d+.12), vien, 'trim'); W.box((x, h*.52, z+.03), (w, .07, .10), CR, 'trim')
    if kieu == 0: W.add(extr([(-w*.36, 0), (w*.36, 0), (w*.36, .10), (w*.18, .20), (w*.14, .36), (0, .44), (-w*.14, .36), (-w*.18, .20), (-w*.36, .10)], .10, (x, h+.08, z-.02)), CR, 'trim', res=.6); W.add([cyl((x, h+.28, z+.02), (x, h+.28, z+.06), .075)], vien, res=.5)
    elif kieu == 1: [W.box((x+w*(-.42+.84*k/5), h+.20, z-.02), (.05, .22, .05), CR, 'trim') for k in range(6)]; W.box((x, h+.32, z-.02), (w*.95, .05, .08), CR, 'trim'); [leafy(W, [(x+s*w*.3, h+.42, z-.05), (x+s*w*.2, h+.36, z+.02)], .14) for s in (-1, 1)]
    else: W.add(extr([(-w*.58, 0), (w*.58, 0), (0, .62)], .30, (x, h+.06, z-.14)), vien, 'trim', res=.6)
    [cua(x+s*w*.24, h*.52+.52, z, .30, .58, dr, o) for s, o in zip((-1, 1), on)]
    W.box((x, h*.52+.10, z+.14), (w*.86, .04, .24), CR, 'trim'); W.box((x, h*.52+.32, z+.25), (w*.86, .035, .035), dr, 'trim'); [] if xa else W.add([rod((x+w*(-.41+.82*k/8), h*.52+.10, z+.25), (x+w*(-.41+.82*k/8), h*.52+.31, z+.25), .013, m=4) for k in range(9)], dr, 'trim')
    if aw: W.box((x, .72, z+.03), (w*.80, 1.05, .06), CR, 'trim'); W.box((x, .74, z+.05), (w*.72, .94, .05), '#ffe6a0', 'trim'); W.box((x, .74, z+.055), (w*.70, .92, .05), '#ffd880', 'glow'); W.box((x, .74, z+.08), (.04, .94, .03), CR, 'trim'); W.box((x, .62, z+.085), (w*.70, .03, .03), CR, 'trim'); [W.box((x+w*q, .62+.015+hh/2, z+.085), (.09, hh, .03), cc, 'trim') for q, hh, cc in ((-.27, .20, '#e8705c'), (-.15, .13, '#4a94b4'), (.13, .22, '#5aa87c'), (.26, .15, '#e88a3c'))]; W.awning(x, h*.52-.06, z, w*.92, .42, aw, CR, drop=.18, n=7)
    else: W.door(x, z, .62, 1.10, dr, arch=True)
# ══ a · phố đèn lồng ban đêm: xe mì của chú Sáu Chuông ở giữa phố, không có phòng
W.zone('a')
W.paving(-7.2, 7.2, -3.3, -.1, 'paving', '#e6e6f4'); rug2(W, 0, -.72, 3.0, .40, '#e87a64', '#fff2dc', '#4a94a8', y=.014)
def xemi(x, z):   # xe mì: thân xanh lam, viền vàng, bánh xe, mái sọc
    w, d, h = 2.4, .66, .68; W.box((x, .40, z), (w, .46, d), '#4a9cb4', 'trim'); W.box((x, h-.02, z), (w+.12, .06, d+.12), '#f4dcb0', 'trim'); W.box((x, .19, z+.01), (w+.04, .05, d+.04), YE, 'trim')
    for k in range(4): W.box((x-w/2+w*(k+.5)/4, .41, z+d/2+.005), (w/4-.10, .32, .02), ('#fff4dc', '#f28a70')[k % 2], 'trim')
    gai([((x-w/2+w*(k+.5)/4+q*.07, .50, z+d/2+.03), (q*.25, -1, 0), .17, .024) for k in (0, 2) for q in (-1, 1)], '#e8402c'); dots(W, [(x-w/2+w*(k+.5)/4+q*.09, .42, z+d/2+.02) for k in (1, 3) for q in (-1, 0, 1)], .035, '#fff4dc')
    for s in (-1, 1): W.add([ring((x+s*.86, .20, z+d/2+.06), .17, .030, axis='z', n=18)], '#e8604c', res=.45); W.add(spokes((x+s*.86, .20, z+d/2+.06), .17, 8, .010), CR, res=.3); W.add([cyl((x+s*.86, .20, z+d/2+.04), (x+s*.86, .20, z+d/2+.09), .035)], YE, res=.4)
    for s in (-1, 1): [W.cyl((x+s*(w/2-.02), h, z+q*(d/2-.02)), .028, 1.14+(.18 if q < 0 else 0), CR, prof='trim', res=.35) for q in (-1, 1)]
    W.awning(x, 2.02, z-d/2-.05, w+.34, d+.36, '#ee6a54', CR, drop=.24, n=12); W.block(x, z, w/2+.08, d/2+.1)
    return h+.01
YX = xemi(0, -1.42); W.mark('xe', 0, YX, -1.42); W.sign('Mì chú Sáu Chuông', (0, 2.20, -1.00), 1.75, .32, bg='#c8503c', edge='#8e3a30')
W.add([cyl((.80, YX, -1.46), (.80, YX+.25, -1.46), .20, .21, n=26)], STEEL, res=.8); W.add([ring((.80, YX+.25, -1.46), .21, .016, n=24)], '#eef4f8', res=.45); W.add([cyl((.80, YX+.20, -1.46), (.80, YX+.225, -1.46), .195, n=24)], '#ffdc8c', res=.5); W.mark('noinuoc', .80, YX+.25, -1.46)
W.add([cap((.84, YX+.18, -1.42), (.98, YX+.40, -1.34), .012), ], STEEL, res=.35)
for j in range(4): bowl(W, -.98, YX+.045*j, -1.60, .11, ('#3c80a6', '#fff4dc')[j % 2])
W.add([cyl((-.74, YX, -1.62), (-.74, YX+.13, -1.62), .045)], '#4a98a4', res=.5); W.add([cap((-.74+.012*k, YX+.06, -1.62), (-.74+.035*k, YX+.27, -1.62), .007) for k in (-1, 0, 1)], '#c8503c', res=.25)
W.add([cap((-1.18, 1.20, -1.09), (-1.18, 1.20, -.88), .022)], '#d8a040', res=.35); W.mark('mocchuong', -1.18, 1.185, -.90)   # móc treo chuông đồng ở góc xe
denl(-.55, 1.62, -1.02, .085, LAN[1], .10); denl(.62, 1.62, -1.02, .085, LAN[2], .10, 1)
# bàn thấp, ghế đẩu bên trái
W.table(-2.62, -1.28, 1.0, .62, .44, col='#f4d8a8', leg='#4a94a8', id='banthap'); jug(W, -2.88, .44, -1.36, .9, '#7ab8c8'); bowl(W, -2.42, .44, -1.32, .11, '#f28a70', '#ffe6b0'); stool(W, -3.28, -1.10, CO, .28); stool(W, -1.98, -1.62, BL, .28); stool(W, -2.62, -1.82, YE, .28)
W.mark('gia', 2.52, .012, -.80)
# quầy đèn lồng bên phải, quầy chè bên trái
def quayden(x, z):
    [W.cyl((x+s*.85, 0, z), .035, 2.0, '#3c80a6', prof='trim', res=.35) or W.block(x+s*.85, z, .09) for s in (-1, 1)]; [W.add([cap((x-.95, y, z), (x+.95, y, z), .022)], '#3c80a6', res=.35) for y in (1.98, 1.20)]
    [denl(x-.60+.40*k, 1.72, z, .125, LAN[(k*2+1) % 6], .08, k % 3) for k in range(4)]; [denl(x-.42+.42*k, .92, z, .13, LAN[(k*2) % 6], .10, (k+1) % 3) for k in range(3)]; W.box((x, .16, z), (1.62, .32, .42), '#5aa8b8', 'trim'); W.box((x, .33, z), (1.70, .04, .50), CR, 'trim'); W.block(x, z, .85, .25)
quayden(4.65, -1.45)
stall(W, -4.75, -1.05, w=1.5, d=.72, h=.60, c0='#5ab0bc', c1=CR, post=CR, id='che')
for k, c in enumerate(('#8a5aa8', '#ffd85a', '#7cc460', '#f28a9c')): W.cyl((-5.27+.33*k, .60, -1.40), .085, .15, '#dff2f6', prof='trim', res=.5); W.cyl((-5.27+.33*k, .60, -1.40), .088, .10, c, res=.5); W.cyl((-5.27+.33*k, .75, -1.40), .05, .02, YE, res=.4)
W.sign('Chè mát', (-4.75, 1.98, -.98), .95, .26, bg='#3c8a94', edge='#28646c')
# dãy nhà ống
nhaong(-1.05, -3.30, 1.75, 2.75, '#ffe2a4', '#4a94a8', '#3c80a6', None, 0); nhaong(.92, -3.45, 1.70, 2.45, '#bfe4dc', '#ee7a64', '#e8604c', '#f2b84c', 1, on=(0, 1)); nhaong(2.95, -3.20, 1.85, 2.95, '#f8c8c4', '#3c80a6', '#458a88', '#5ab0bc', 2)
nhaong(-3.05, -3.20, 1.75, 2.35, '#cfe2f6', '#ee7a64', '#c8604c', '#f28ab4', 1, on=(1, 1)); nhaong(-5.15, -3.30, 1.85, 2.85, '#f4d4e4', '#5a86ba', '#4a88a6', '#ee6a54', 2); nhaong(5.05, -3.40, 1.75, 2.45, '#ffe8bc', '#ee7a64', '#3c80a6', None, 0, on=(1, 1))
W.box((.05, .10, -2.22), (2.0, .20, .56), '#d8a468', 'wood'); W.deck(-.95, 1.05, -2.5, -1.92, .20)   # bục gỗ cho chú Sáu đứng
# dây đèn lồng giăng ngang phố
for x in (-3.75, 3.62): cot(x, -.62, 3.12)
dayden((-3.75, 3.08, -.62), (3.62, 3.08, -.62), 10, 0, .15, .20); dayden((-3.75, 3.0, -.62), (-7.0, 2.6, -1.6), 4, 2, .12); dayden((3.62, 3.0, -.62), (7.0, 2.6, -1.6), 4, 4, .12); dayden((-3.75, 3.05, -.62), (0, 3.25, -2.7), 5, 3, .11, .12); dayden((3.62, 3.05, -.62), (0, 3.25, -2.7), 5, 1, .11, .12)
pt(W, -3.75, -1.0, .17, .28, '#3f86a4', fl=PK) if False else None; pt(W, 3.45, -1.35, .19, .30, '#4a88a6', fl=PK); W.crate(-1.62, -2.35, .36); vegbasket(W, -1.60, -2.34, 'lime', .15, .12, .34); W.sack(-6.35, -1.5, .4); W.bench(6.45, -1.1, 1.05, '#4a90b0'); W.tree(-7.9, -2.2, 1.0); W.tree(7.9, -2.3, 1.0)
[W.tree(x, -6.2, 1.25) for x in (-6.2, -2.2, 1.8, 5.8)]
# ══ b · ruộng ớt buổi sáng: luống ớt, giàn phơi, chòi lá, dù che bàn thử
W.zone('b')
W.paving(-2.35, 2.35, -2.35, -.1, 'floortile', '#f8ecd0')
R_ = random.Random(35)
def cayot(x, z, s=1.0, chin=.65):   # cây ớt: tán lá tròn, quả xanh và đỏ chúc ngược
    y = .16; W.add([ell((x+a*.10*s, y+.30*s+b*.12*s, z+c*.06*s), .18*s, .16*s, .15*s) for a, b, c in ((-.8, 0, .1), (.8, .55, -.1))], lambda P, m: mix('#3f8f50', '#a4d868', ss(m[:, 1]+nz3(P, 9)*.6, -.5, .9)), 'foliage', res=.24, smooth_=False)
    q = {True: [], False: []}
    for k in range(9): a = R_.uniform(-1, 1); q[R_.random() < chin].append(((x+a*.20*s, y+(.30+.17*R_.random())*s, z+(.13+.05*(1-abs(a)))*s), (a*.25, -1, .35), .115*s, .019*s))
    q[True] and gai(q[True], '#ee3c28'); q[False] and gai(q[False], '#8cc83c')
def luong(x0, x1, z, n, s=1.0):
    W.box(((x0+x1)/2, .07, z), (x1-x0, .14, .40), '#a8745c', 'stone'); W.box(((x0+x1)/2, .145, z), (x1-x0-.06, .02, .34), '#8e6656', 'stone'); [cayot(x0+(x1-x0)*(k+.5)/n, z, s) for k in range(n)]; W.block((x0+x1)/2, z, (x1-x0)/2, .22); W.clear(x0-.1, x1+.1, z-.28, z+.28)
luong(-6.7, -3.15, -1.25, 7, 1.15); luong(-6.9, -3.25, -2.15, 6, 1.3); luong(-6.6, -3.6, -3.05, 4, 1.4); luong(3.15, 6.7, -1.25, 7, 1.15); luong(3.25, 6.9, -2.15, 6, 1.3)
# dù tròn lớn che bàn thử
W.cyl((0, 0, -2.22), .04, 2.3, CR, prof='trim', res=.4); W.block(0, -2.22, .08)
def du(x, y, z, R, h, c0, c1, n=12):
    for k in range(n):
        a0, a1 = 2*math.pi*k/n, 2*math.pi*(k+1)/n; P0, P1 = [(x+R*math.cos(a), y, z+R*math.sin(a)) for a in (a0, a1)]; M0, M1 = [(x+R*.55*math.cos(a), y+h*.62, z+R*.55*math.sin(a)) for a in (a0, a1)]; T = (x, y+h, z); D0, D1 = [(p[0], p[1]-.12, p[2]) for p in (P0, P1)]; c = (c0, c1)[k % 2]
        V_ = [P0, P1, M1, M0, T, D0, D1]; F_ = [(0, 1, 2, 3), (3, 2, 4), (5, 6, 1, 0)]; W.mesh(V_, F_, c, 'roofo', bake=False); W.mesh(V_, [f[::-1] for f in F_], shade(c, .12) if False else c, 'roofo', bake=False)
    W.ball((x, y+h+.03, z), .06, YE, res=.35)
du(0, 1.95, -1.75, 1.75, .62, '#4aa4b8', '#fff6e4')
W.table(0, -1.05, 2.42, .72, .56, col='#f4d8a8', leg='#4a94a8', id='banthu')
W.box((0, .33, -.70), (2.38, .40, .03), '#dff0f0', 'trim')
for k, (t, c, e) in enumerate((('Nước', '#3c94bc', '#286c8c'), ('Nước có ga', '#6a74c4', '#4a5498'), ('Sữa', '#e87a64', '#a84c3c'))): W.sign(t, (-.82+.82*k, .455, -.672), .70, .15, bg=c, edge=e)
W.sign('Ruộng ớt chú Sáu', (-3.95, 1.02, -.62), 1.45, .30, post=True, bg='#c8503c', edge='#8e3a30')
# giàn phơi xâu ớt
def gianphoi(x0, x1, z, h, n):
    for x in (x0, x1): W.cyl((x, 0, z), .035, h+.06, '#d8a468', prof='trim', res=.4); W.block(x, z, .08)
    W.add([cap((x0-.14, h, z), (x1+.14, h, z), .025)], '#c08a50', 'trim', res=.4); q = []
    for i in range(n):
        x = x0+(x1-x0)*(i+.5)/n; L = h*R_.uniform(.48, .60); W.add([cap((x, h, z+.02), (x, h-L, z+.02), .006)], '#e8d8b0', res=.2)
        for k in range(12): s = (-1, 0, 1)[k % 3]; q.append(((x, h-.07-L*.88*k/12, z+.03), (s*.75, -1, .25), .12, .021))
    gai(q, lambda P, m: mix('#c8281c', '#ff6a44', ss(np.sin(P[:, 1]*37)*.5+m[:, 2]*.4, -.3, .9))); W.block((x0+x1)/2, z, (x1-x0)/2, .1)
gianphoi(2.72, 4.35, -2.95, 1.75, 6); gianphoi(4.75, 6.3, -3.2, 1.75, 6); gianphoi(-2.95, -1.75, -2.62, 1.70, 4)
W.mark('dauchim', 2.02, 1.02, -1.62); W.cyl((2.02, 0, -1.62), .035, .95, '#d8a468', prof='trim', res=.4); W.add([cap((1.72, .985, -1.62), (2.42, .985, -1.62), .028)], '#c08a50', 'trim', res=.4); W.block(2.02, -1.62, .1); W.cyl((1.76, .97, -1.62), .022, .62, '#d8a468', prof='trim', res=.35); W.add([cap((1.76, 1.57, -1.62), (1.76, 1.57, -1.50), .015)], '#c08a50', res=.3); W.mark('mocot', 1.76, 1.56, -1.53)   # cọc cho chim đậu
def nong(x, y, z, r, tilt=0):   # nong tre phơi ớt
    W.add([ring((x, y+.03, z), r, .022, n=22)], '#c08a50', res=.4); W.add([cyl((x, y, z), (x, y+.02, z), r, n=22)], lambda P, n: mix('#e8c07c', '#f8e0a8', (np.sin(P[:, 0]*60)*np.sin(P[:, 2]*60) > 0)*.8), res=.6); gai([((x+q*math.cos(a), y+.035, z+q*math.sin(a)), (math.cos(b), 0, math.sin(b)), .13, .024) for q, a, b in [(r*.78*math.sqrt(R_.random()), R_.uniform(0, 6.3), R_.uniform(0, 6.3)) for _ in range(26)]], '#ee4028')
W.table(-2.62, -1.72, .95, .62, .36, col='#e2b480', leg='#8e6656', id='bannong'); nong(-2.62, .36, -1.72, .30)
wbasket(W, 1.72, -.62, .17, .20, fill=['#ee3c28', '#f0583c'], fr=.045, n=12) if False else None; vegbasket(W, -1.72, -1.95, 'chili', .19, .22); W.box((2.55, .16, -2.1), (.36, .32, .36), '#5a9cb4', 'trim'); [W.add([ell((2.47+.16*k, .36, -2.08), .05, .035, .09, (0, 20-40*k, 0))], '#4a94a8', res=.4) for k in (0, 1)]
# chòi lá trên cọc bên trái, nhà vườn, bù nhìn
W.house(-5.4, -4.35, w=2.6, d=2.2, wh=1.9, rh=3.2, wall=('planks', '#f4d8a4'), roof=('thatch', '#ffe6a8'), ridge='#d8a860'); W.window(-6.0, 1.2, -4.35, .6, .65, shutters=TE); W.door(-4.8, -4.35, .7, 1.45, BL)
W.house(5.6, -5.0, w=3.0, d=2.6, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#dcecf4'), roof=('tiles', '#ec8a74')); W.window(5.0, 1.2, -5.0, .7, .75, shutters='#e0895c'); W.door(6.2, -5.0, .75, 1.55, TE)
def bunhin(x, z):
    W.cyl((x, 0, z), .03, 1.35, '#c08a50', prof='trim', res=.35); W.add([cap((x-.42, .98, z), (x+.42, .98, z), .028)], '#c08a50', res=.35); W.add([cap((x-.34, .98, z), (x+.34, .98, z), .085), ell((x, .80, z), .19, .26, .12)], '#5a9cc0', res=.55); W.add([ball((x, 1.26, z), .15)], '#f8e0b0', res=.6); dots(W, [(x+s*.055, 1.28, z+.145) for s in (-1, 1)], .018, '#4a3038'); W.add([tube([(x-.05, 1.21, z+.142), (x, 1.19, z+.148), (x+.05, 1.21, z+.142)], .008)], '#e0604c', res=.3); W.add([cyl((x, 1.34, z), (x, 1.54, z), .27, .01, n=18)], '#f2d48c', res=.55); dots(W, [(x+s*.08, 1.23, z+.14) for s in (-1, 1)], .020, '#f4a0a0'); W.block(x, z, .1)
bunhin(4.95, -.66) if False else bunhin(-1.35, -3.35)
pass; [W.tree(x, z, s) for x, z, s in ((-7.6, -4.4, 1.1), (3.4, -5.8, 1.0), (7.8, -4.8, 1.1))]; washstand(W, 2.35, -2.95)
[W.add([cyl((x, 0, z), (x, .22, z), .13, .15)], c, res=.5) or gai([((x+a*.06, .25, z+b*.06), (a, -.2, b), .10, .02) for a, b in ((0, 1), (1, 0), (-1, .5), (.6, .8))], '#ee4028') for x, z, c in ((6.95, -1.0, '#5a9cb4'),)]
# ══ c · cổng miệng cười khổng lồ, bệ lưỡi, đầu chim há mỏ
W.zone('c')
W.paving(-3.7, 3.7, -3.0, -.1, 'floortile', '#dff0ee'); XL = -.75
W.box((XL, .05, -1.42), (2.75, .10, 2.05), '#fff4e4', 'stone'); W.box((XL, .055, -1.42), (2.85, .06, 2.15), '#3c80a6', 'trim'); W.mark('luoi', XL, .10, -.52); W.block(XL, -1.45, 1.42, 1.05); W.deck(XL-1.37, XL+1.37, -2.45, -.40, .10)
for z, h in ((-1.25, .40), (-1.62, .74), (-2.0, 1.02), (-2.3, 1.14)): W.box((XL, .10+h/2, z), (1.35, h, .40), ('#f8c8b8', '#fff0dc')[int(h*10) % 2], 'trim')
def moi(R0, R1, y0, z, c, sy=1.0, n=15, a0=0, a1=180): return [tube([(XL+R0*math.cos(math.radians(a)), y0+R0*sy*math.sin(math.radians(a)), z) for a in np.linspace(a0, a1, n)], R1)]
W.add(moi(1.42, .17, 1.05, -2.62, 0, .98), lambda P, n: mix('#d84a54', '#ff9c94', ss(n[:, 1]*.5+n[:, 2]*.5, -.3, .9)), 'trim', res=.5)
for s in (-1, 1): W.add([cap((XL+s*1.42, .10, -2.62), (XL+s*1.42, 1.06, -2.62), .17)], lambda P, n: mix('#d84a54', '#ff9c94', ss(n[:, 1]*.5+n[:, 2]*.5, -.3, .9)), 'trim', res=.75); W.block(XL+s*1.42, -2.62, .2); W.add([ell((XL+s*1.78, 1.50, -2.66), .20, .15, .05)], '#ffb4b4', 'trim', res=.5)
n_ = 24; W.mesh([(XL+1.40*math.cos(a), 1.05+1.37*math.sin(a), -2.74) for a in np.linspace(0, math.pi, n_)]+[(XL-1.40, .1, -2.74), (XL+1.40, .1, -2.74)], [tuple(range(n_+2))], '#f49aa4', 'trim', flip_to=(0, 0, 1))
for k in range(8):   # hàm răng trên tròn trịa
    a = math.radians(24+132*k/7); W.add([ell((XL+1.17*math.cos(a), 1.05+1.17*math.sin(a), -2.60), .135, .155, .08, (0, 0, math.degrees(a)-90))], '#fffdf6', 'trim', res=.42)
W.box((.95, .17, -.62), (1.20, .34, .36), '#5ab0bc', 'trim'); W.box((.95, .35, -.62), (1.28, .04, .42), '#fff4dc', 'trim'); W.block(.95, -.62, .64, .22); W.mark('ke', .95, .37, -.62)
# đầu chim xanh há mỏ, lưỡi chim nằm trên mỏ dưới
XB = 2.22; BIRD = lambda P, n: mix('#2f86b8', '#7cd0ec', ss(n[:, 1]*.6+n[:, 2]*.4+nz3(P, 6)*.15, -.5, .9))
plinth(W, XB, -1.55, .62, .10, '#fff4e4', '#3c80a6'); W.cyl((XB, .10, -1.75), .20, .40, '#f4e2c4', r2=.26, prof='trim', res=.6)
W.add([ell((XB, 1.02, -2.05), .56, .58, .50)], BIRD, 'trim', res=.7); W.add([ell((XB, .84, -1.72), .34, .30, .22)], '#fff0cc', 'trim', res=.7); W.add([cap((XB+q*.07, 1.52, -2.08), (XB+q*.20, 1.80-.05*abs(q), -2.16), .055, .03) for q in (-1, 0, 1)], '#2f86b8', 'trim', res=.5)
for s in (-1, 1): W.add([ell((XB+s*.27, 1.18, -1.64), .095, .115, .05)], '#fffdf8', 'trim', res=.55); W.add([ell((XB+s*.255, 1.17, -1.60), .055, .075, .035)], '#3a2a3c', 'trim', res=.5); W.add([ell((XB+s*.235, 1.205, -1.57), .018, .022, .012)], '#ffffff', 'trim', res=.4); W.add([ell((XB+s*.40, .98, -1.66), .075, .05, .03)], '#ffb0a8', 'trim', res=.4)
W.add([ell((XB, .53, -1.36), .30, .075, .46)], lambda P, n: mix('#e88a2c', '#ffcc5c', ss(n[:, 1], -.4, .9)), 'trim', res=.75); W.add([ell((XB, 1.16, -1.52), .13, .08, .13, (-30, 0, 0))], '#ffb840', 'trim', res=.6) if False else None; W.mark('luoichim', XB, .60, -1.10); W.block(XB, -1.6, .55, .6)
W.sign('Lưỡi người', (XL, .30, -.20), .95, .22, post=True, bg='#d8545c', edge='#a03840'); W.sign('Lưỡi chim', (XB+.14, .30, -.62), .78, .22, post=True, bg='#3c80a6', edge='#285c7c')
W.mark('nhietketo', -2.42, .02, -1.15); W.block(-2.42, -1.15, .2)
# hai bên: hộp sữa, cốc sữa và quả ớt khổng lồ
def chai(x, z, s): W.add(lathe([(0, 0), (.30, 0), (.32, .05), (.32, .75), (.16, 1.05), (.15, 1.30), (.18, 1.32), (.18, 1.38), (0, 1.38)], (x, 0, z), n=26), '#fdfdff', 'trim', scale=1, res=.9); W.add([cyl((x, 1.34, z), (x, 1.46, z), .19, .18)], '#3c94bc', 'trim', res=.6); W.add([ell((x, .48, z+.30), .19, .21, .04)], '#8cd0ec', 'trim', res=.6); W.block(x, z, .36)
chai(4.05, -1.75, 1); W.add(lathe([(0, 0), (.24, 0), (.32, .62), (.29, .62), (.27, .5), (0, .5)], (4.85, 0, -1.45), n=24), '#eef8ff', 'trim', res=.8); W.add([cyl((4.85, .06, -1.45), (4.85, .52, -1.45), .245, .30)], '#ffffff', 'trim', res=.6); W.add([cap((4.92, .3, -1.42), (5.12, 1.0, -1.5), .025)], '#e8604c', res=.4); W.block(4.85, -1.45, .34)
for x, z, s, a in ((-4.2, -1.75, 1.0, 14), (-4.95, -1.75, .80, -10)):   # ớt khổng lồ dựng đứng như cây thông
    q = [(x, .10*s, z), (x, .45*s, z), (x+.05*s, .85*s, z), (x+.16*s, 1.22*s, z), (x+.34*s, 1.50*s, z)]; W.add([cap(q[i], q[i+1], (.27, .27, .22, .14)[i]*s, (.27, .22, .14, .04)[i]*s) for i in range(4)], lambda P, n: mix('#d02c20', '#ff7c58', ss(n[:, 1]*.3+n[:, 2]*.4-n[:, 0]*.4, -.4, .9)), 'trim', res=.55); W.add([cyl((x, 0, z), (x, .10*s, z), .34*s, .30*s)], '#5cac54', 'trim', res=.6); W.block(x, z, .32*s)
for s in (-1, 1): cot(s*3.45, -2.75, 2.5, ('#3c80a6', '#458a88')[s > 0]); pt(W, s*3.35, -.42, .20, .30, ('#4a88a6', '#e88a68')[s > 0], fl=('#ffd85a', PK)[s > 0]); W.bench(s*5.9, -1.1, 1.05, '#4a90b0'); W.tree(s*4.4, -3.9, 1.1); W.tree(s*7.0, -3.2, 1.1)
dayden((-3.45, 2.5, -2.75), (-6.6, 2.35, -1.7), 4, 0, .12); dayden((3.45, 2.5, -2.75), (6.6, 2.35, -1.7), 4, 3, .12); [cot(s*6.6, -1.7, 2.35) for s in (-1, 1)]
nhaong(-6.3, -4.6, 1.8, 2.7, '#ffe2a4', '#4a94a8', '#3c80a6', None, 0, on=(0, 0), xa=True); nhaong(6.2, -4.6, 1.8, 2.7, '#f8c8c4', '#5a86ba', '#458a88', None, 2, on=(0, 0), xa=True); nhaong(1.1, -5.2, 1.8, 2.8, '#cfe2f6', '#ee7a64', '#e8604c', None, 1, on=(0, 0), xa=True); nhaong(3.2, -5.4, 1.8, 2.6, '#ffe8bc', '#4a94a8', '#3c80a6', None, 0, on=(0, 0), xa=True)
W.zone('all', 0); W.orchard(n=3); forest_dry(W, .20, ('round',)); skyline(W, -44, 22); W.mountains('soft')
slim(W, .5); os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
