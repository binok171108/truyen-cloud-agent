import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
HO = dict(ground=['#efe2dc', '#fbf4f0', '#d9c4c4'], far=['#b8b4dc', '#d4cce8'], hill=.30, leaf=['#4c8a78', '#74a868', '#a8c068', '#d4dc84'], grass=['#f4e4a8', '#d8c878', '#a8b070', '#789468'], density=.16, flowers=dict(butter=.1), mount=['#9aa4d4', '#b8b8e0', '#dcd4ec'], bark=['#5e6488', '#7c7a98', '#a89cac'], edge='#e6d0c4', waterCol=['#d4b0dc', '#ecd0e6', '#a89cd8', '#fff4fa'], beach=1)
W = World('/home/user/book/ch31', zones=dict(a=-12.5, b=0, c=12.5), theme='savanna', seed=31, path='sand', theme_over=HO); W_init(W)
CR, BL, TE, HG, HD, YE, GO, BZ = '#fffaf2', '#3c80a6', '#458a88', '#f2708c', '#c83c60', '#ffc84a', '#9a7460', '#7c8cac'
MUOI = lambda P, n: mix('#c8b4d8', '#ffffff', ss(n[:, 1]+nz3(P, 5)*.25, .1, .8))
W.zone('all', 0); W.water(-34, 34, -40, -4.6, y=-.06, shore=1.3); r = W.rs
def vo(x, z, n=9, s=.42):   # vỏ muối nứt thành ô đa giác
    ks = [(i, j) for i in range(-3, 4) for j in range(-2, 3)]; r.shuffle(ks)
    for i, j in ks[:n]:
        cx, cz = x+(i+.5*(j % 2))*s*1.02+r.uniform(-.03, .03), z+j*s*.62+r.uniform(-.02, .02); y = W.h(W.x0+cx, cz); m = 6; a0 = r.uniform(0, 1); R = [(cx+math.cos(a0+PI2*k/m)*s*.50*r.uniform(.88, 1.08), cz+math.sin(a0+PI2*k/m)*s*.36*r.uniform(.88, 1.08)) for k in range(m)]
        V_ = [(cx, y+.030, cz)]+[(a, y+.046, b) for a, b in R]+[(cx+(a-cx)*1.10, y-.02, cz+(b-cz)*1.10) for a, b in R]; F_ = [(0, 1+k, 1+(k+1) % m) for k in range(m)]+[(1+k, 1+m+k, 1+m+(k+1) % m, 1+(k+1) % m) for k in range(m)]; W.mesh(V_, F_, lambda P, n_, cx=cx: mix('#cdb6dc', '#fffdfd', ss(n_[:, 1], .35, .9)), 'stone', flip_to=(0, 1, 0), smooth_=True)
def vet(x, z, a, b, col, y=-.040):   # vệt màu tảo, vi sinh vật trên mặt hồ (đỏ hồng, xanh ngọc) và doi muối trắng
    m = 26; ph = r.uniform(0, 6); R = [(x+math.cos(t)*a*(1+.16*math.sin(3*t+ph)+.08*math.sin(7*t)), z+math.sin(t)*b*(1+.18*math.sin(2*t+ph))) for t in np.linspace(0, PI2, m+1)[:-1]]
    W.mesh([(x, y, z)]+[(p, y, q) for p, q in R], [(0, 1+k, 1+(k+1) % m) for k in range(m)], col, 'trim', flip_to=(0, 1, 0), bake=False, smooth_=True)
def doi(x, z, a, b, col=None, y=-.075, h=.085): W.add([ell((x, y, z), a, h, b), ell((x+a*.55, y, z+b*.3), a*.6, h*.8, b*.7), ell((x-a*.6, y, z-b*.25), a*.55, h*.85, b*.75)], col or MUOI, 'stone', res=.7)   # doi muối nổi trên mặt hồ
def to(x, z, s=1.0, y=.0):   # tổ: ụ bùn hình nón cụt như núi lửa tí hon, đỉnh lõm
    W.add(lathe([(0, 0), (.34*s, 0), (.30*s, .07*s), (.235*s, .24*s), (.215*s, .33*s), (.175*s, .345*s), (.12*s, .30*s), (0, .275*s)], (x, y, z), n=18), lambda P, n: mix(mix('#8a7078', '#c4a89c', ss(n[:, 1]+nz3(P, 9)*.5, -.3, .8)), '#fff6f2', ss(n[:, 1]+nz3(P, 14)*.4, .55, 1.1)*.7), 'stone', res=.7)
def codai(x, z, s=.4): coto(W, x, z, s, '#a8a064', '#f4e0a0', 11)
def ongnhom(x, z, y=0, d=-1, col=BL, s=1.0):   # ống nhòm lớn trên giá ba chân, chĩa ra hồ
    h = .98*s; [W.add([rod((x, y+h*.82, z), (x+a*s, y, z+b*s), .020*s, m=5)], GO, 'wood', res=.4) for a, b in ((-.26, .14), (.26, .14), (0, -.28))]; W.add([cyl((x, y+h*.80, z), (x, y+h*.94, z), .045*s, n=10)], '#5a5478', 'trim', res=.5)
    for q in (-1, 1): X = x+q*.082*s; W.add([cyl((X, y+h, z+.26*s), (X, y+h+.07*s, z-.20*s), .050*s, .064*s, n=12)], col, 'trim', res=.6); W.add([cyl((X, y+h+.066*s, z-.18*s), (X, y+h+.078*s, z-.26*s), .078*s, n=12)], YE, 'trim', res=.5); W.add([cyl((X, y+h-.008*s, z+.24*s), (X, y+h-.012*s, z+.30*s), .052*s, n=12)], '#3a4468', 'trim', res=.5)
    W.block(x, z, .30*s, .30*s)
# ── a · chòi đếm chim bên bờ hồ
W.zone('a')
xetin(W, 3.25, -1.15, flip=-1)
X, Z, FL = .05, -2.80, .50; WX, DZ = 1.50, .78
for a in (-1, 0, 1):
    for b in (-1, 1): W.cyl((X+a*WX, -.1, Z+b*DZ), .062, 2.02+(.36 if a == 0 else 0), '#7a94b4', prof='wood', res=.45)
W.box((X, FL, Z), (2*WX+.35, .09, 2*DZ+.30), '#f0d0a4', 'wood', 'deck'); W.box((X, FL-.09, Z+DZ+.12), (2*WX+.35, .12, .06), BL, 'trim')
W.box((X, FL+.30, Z-DZ), (2*WX, .52, .05), '#7cb4cc', 'wood', 'planks'); W.box((X, 1.62, Z-DZ), (2*WX, .34, .05), '#7cb4cc', 'wood', 'planks'); W.box((X, FL+.58, Z-DZ+.05), (2*WX, .05, .20), '#e0b078', 'wood')
arc = lambda q, d=0: (q*(WX+.42), 1.95+d+.58*(1-q*q)); qs = np.linspace(-1, 1, 15); W.add([extr([arc(q, .07) for q in qs]+[arc(q) for q in qs[::-1]], 2*DZ+.75)], lambda P, n: mix('#3f8c98', '#8cd4d0', ((P[:, 0]*2.4) % 1 > .5)*.75), 'trim', at=(X, 0, Z), res=.8)
W.add([extr([arc(q, .02) for q in qs]+[(.95*(WX+.42)*q, 1.93) for q in qs[::-1]], .05)], CR, 'trim', at=(X, 0, Z+DZ+.34), res=.6)
W.sign('Chòi Đếm Chim', (X, 2.17, Z+DZ+.42), 1.5, .31, bg=BL, edge='#2c5f7e')
for x0, x1 in ((-WX, .62),):   # lan can bà mới sơn hồng
    for y_ in (.22, .50): W.box((X+(x0+x1)/2, FL+y_, Z+DZ+.05), (x1-x0, .06, .05), HG, 'trim')
    [W.box((X+q, FL+.27, Z+DZ+.05), (.05, .52, .045), '#ff94a8', 'trim') for q in np.linspace(x0+.04, x1-.04, 8)]
for s in (-1, 1): [W.box((X+s*WX, FL+y_, Z), (.05, .06, 2*DZ), HG, 'trim') for y_ in (.22, .50)]
[W.box((X+1.05, FL*(k+.5)/3, Z+DZ+.62-.17*k), (.74, .06, .20), '#e8c090', 'wood') for k in range(3)]; [W.box((X+1.05+q*.36, FL*.45, Z+DZ+.40), (.05, .06, .72), GO, 'wood', rot=(40, 0, 0)) for q in (-1, 1)]
W.block(X, Z, WX+.12, DZ+.14); W.block(X+1.05, Z+DZ+.42, .42, .34); W.clear(X-2, X+2, -4.2, -1.3)
ongnhom(X-.55, Z-.10, FL+.05, col='#e8604c', s=.72); 
W.box((X-1.05, 1.02, Z-DZ+.16), (.55, .42, .03), '#2f5f6c', 'trim', rot=(-8, 0, 0)); [W.box((X-1.24+.035*k+.24*(j % 2), 1.10-.15*(j//2), Z-DZ+.185), (.010, .09, .008), ('#ffb0c0', CR)[j % 2], 'trim') for j in range(4) for k in range(4)]; [W.box((X-1.19+.24*(j % 2), 1.10-.15*(j//2), Z-DZ+.19), (.16, .010, .008), YE, 'trim', rot=(0, 0, 28)) for j in range(4)]
W.add([cyl((X+1.78, 0, Z-.55), (X+1.78, 3.0, Z-.55), .030, .022, n=8)], '#b8c4d8', 'trim', res=.4); W.add([cyl((X+1.80, 2.92, Z-.55), (X+2.45, 2.80, Z-.50), .13, .06, n=12)], lambda P, n: mix('#f0785c', '#fff6ea', ((P[:, 0]*5.2) % 1 > .5)*1.0), 'trim', res=.6)   # ống gió
W.mark('gia', -3.05, .012, -.62); W.clear(-3.8, -2.3, -1.2, -.1); W.mark('son', -1.28, .012, -.72); W.block(-1.28, -.72, .26)
W.barrel(-2.15, -2.25, .24, .56, BL); W.barrel(-2.55, -2.62, .22, .50, TE); W.crate(1.98, -3.15, .40, col='#d8b088'); dacum(W, -4.7, -1.75, .52, BZ); dacum(W, 5.35, -2.1, .55, BZ); dacum(W, -4.0, -3.25, .42, '#f6ecf6'); W.rock(1.95, -1.35, .15, '#f8f0f8'); W.rock(-5.7, -.75, .24, BZ)
acacia(W, -6.1, -3.6, 1.05); [codai(*q) for q in ((-5.1, -.75, .5), (5.2, -1.0, .5), (-3.6, -2.35, .42), (2.55, -2.6, .45), (-1.95, -1.25, .3), (6.3, -2.6, .6))]
for q in ((-3.3, -3.35, 13), (2.9, -3.35, 11), (-.4, -4.1, 12), (5.0, -3.5, 10)): vo(*q)
doi(-3.6, -8.6, 1.9, .55); doi(3.6, -10.5, 2.4, .7); doi(.8, -7.2, 1.3, .35)
# ── b · bờ muối nứt, bãi cạn, đảo bùn có tổ ở giữa hồ
W.zone('b')
W.fence(-3.35, -.95, 4.75, -.95, 'rope', col='#4f7ca4'); W.sign('Đứng xa\nnói khẽ nhé!', (3.75, .60, -.78), 1.05, .42, bg='#fff4dc', fg='#c23a5c', edge='#e8a0ac', post=True)
for k in range(17):   # tấm mành sậy che người, chừa khe nhìn
    x = -5.55+k*.125; W.add([rod((x, 0, -1.55), (x+.02, 1.42+.10*math.sin(k*2.1), -1.55), .056, m=6)], lambda P, n: mix('#4a7f9c', '#a4d0d8', ss(n[:, 0], -.6, .7)), 'wood', res=.3)
[W.box((-4.55, y_, -1.48), (2.15, .06, .05), '#f0dcb0', 'trim') for y_ in (.34, 1.16)]; W.add([box((-4.55, .80, -1.485), .62, .085, .02, .01)], '#5a7ca4', 'trim', res=.4); W.block(-4.55, -1.52, 1.15, .14)
ongnhom(-3.75, -.55-.62+.05, 0, col=TE, s=.86)
for q in ((-1.9, -2.5, 15), (1.1, -2.35, 16), (3.6, -2.6, 13), (-4.3, -2.7, 13), (-.4, -3.5, 13), (2.4, -3.55, 12), (5.6, -3.0, 10)): vo(*q)
dacum(W, 5.35, -2.0, .55, BZ); dacum(W, -5.9, -2.45, .5, BZ); W.rock(-2.6, -3.35, .17, BZ); W.rock(4.3, -3.6, .2, BZ); W.rock(.35, -1.55, .12, BZ); [codai(*q) for q in ((-6.3, -.9, .5), (5.4, -.8, .5), (-2.7, -1.75, .32), (2.35, -1.6, .34), (6.4, -2.9, .5))]
BUN = lambda P, n: mix('#9c8290', '#e4ccc8', ss(n[:, 1]+nz3(P, 4)*.4, .2, 1.0)); IX, IZ = 3.2, -7.6
W.add([ell((IX, -.08, IZ), 2.35, .15, 1.15), ell((IX+1.2, -.08, IZ-.35), 1.6, .14, 1.0), ell((IX-1.4, -.08, IZ+.2), 1.3, .13, .75)], BUN, 'stone', res=.9); [to(IX+a, IZ+b, s, .045) for a, b, s in ((-.95, .35, 1.0), (.22, .42, 1.06), (1.35, .30, 1.0), (-1.75, -.10, .92), (-.40, -.40, .92), (.85, -.45, .95), (2.05, -.35, .92))]
W.mark('to1', IX-.95, .045, IZ+.35); W.mark('to2', IX+.22, .045, IZ+.42); W.mark('to3', IX+1.35, .045, IZ+.30)
for q in ((-4.47, -9.6, .58, .36), (-2.9, -9.6, .58, .36), (-1.33, -9.6, .58, .36)): doi(*q)
doi(-.6, -5.95, 1.3, .30)
# ── c · gò bùn khổng lồ hình tổ chim, vầng mặt trời làm phông, suối nước nóng
W.zone('c')
CZ = -1.78
W.add(lathe([(0, 0), (1.95, 0), (1.86, .07), (1.66, .17), (1.58, .19), (1.50, .17), (0, .17)], (0, 0, CZ), n=48), lambda P, n: mix(mix('#a88a90', '#dcc0b4', ss(n[:, 1]+nz3(P, 3)*.4, 0, .9)), '#fbf2f0', ss(P[:, 1]+.03*nz3(P, 6), .145, .185)*.85), 'stone', res=1.0, smooth_=60); W.block(0, CZ, 1.72, 1.42); W.clear(-2.1, 2.1, -3.9, .1); W.mark('be', 0, .17, CZ)
W.add([cyl((0, .165, CZ), (0, .182, CZ), 1.30, n=40)], '#8cc8cc', 'trim', res=.9)
for k, a in enumerate(np.linspace(0, PI2, 23)[:-1]): W.add([ell((math.cos(a)*1.72, .16, CZ+math.sin(a)*1.66), .13+.03*(k % 3), .055, .10, (0, -math.degrees(a)+90, 0))], ('#fffdfd', '#f4e4ee', '#ffd4dc')[k % 3], 'stone', res=.4)
SY, SR, SZ = 1.52, 1.50, -3.62; YW = .80   # vầng mặt trời lớn: trên là trời, dưới là nước hồ có tảo
def matroi(P, n):
    return mix('#fff4d0', '#bfe4ec', ss(P[:, 1], YW, 2.7))
nr, na = 16, 56; V_ = [(0, SY, SZ)]+[(math.cos(PI2*k/na)*SR*j/nr, SY+math.sin(PI2*k/na)*SR*j/nr, SZ) for j in range(1, nr+1) for k in range(na)]; F_ = [(0, 1+k, 1+(k+1) % na) for k in range(na)]+[(1+(j-1)*na+k, 1+j*na+k, 1+j*na+(k+1) % na, 1+(j-1)*na+(k+1) % na) for j in range(1, nr) for k in range(na)]
W.mesh(V_, F_, matroi, 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True); ny = 9; V_, F_ = [], []
for j in range(ny):
    y = SY-SR+.012+(YW-SY+SR-.012)*j/(ny-1); hw = math.sqrt(max(0, SR**2-(y-SY)**2)); V_ += [(hw*(-1+2*k/24), y+(.022*math.sin(k*1.3) if j == ny-1 else 0), SZ+.008) for k in range(25)]
F_ = [(j*25+k, j*25+k+1, (j+1)*25+k+1, (j+1)*25+k) for j in range(ny-1) for k in range(24)]; W.mesh(V_, F_, lambda P, n: mix('#3f98a4', '#90d8d0', ss(P[:, 1], .1, YW)), 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True)
W.add(ring((0, SY, SZ), SR+.02, .055, 'z', 44), '#ffb45c', 'trim', res=.5, bake=False); W.block(0, SZ, 1.4, .1)
for k, a in enumerate(np.linspace(-.12, math.pi+.12, 15)): W.add([cap((math.cos(a)*(SR+.13), SY+math.sin(a)*(SR+.13), SZ), (math.cos(a)*(SR+.24+.07*(k % 2)), SY+math.sin(a)*(SR+.24+.07*(k % 2)), SZ), .045, .030)], ('#ff9a7c', '#ffd070')[k % 2], 'trim', res=.4, bake=False)
for s in (-1, 1): W.add([cyl((s*1.02, 0, SZ-.10), (s*.95, 1.0, SZ-.08), .06, .05, n=8)], GO, 'wood', res=.4)
for k in range(13): x = -1.15+.19*k; W.add([ell((x, .30+.30*((k*5) % 7)/7, SZ+.020), .030, .016, .006, (0, 0, k*47 % 180))], ('#d4f4dc', '#2f8a90')[k % 2], 'trim', res=.4, bake=False)
W.mark('nhom', -2.55, 0, -.62)
TX, TZ = -4.35, -2.65; W.table(TX, TZ, 1.7, .55, .58, col='#f0c890', leg=BL)   # bàn mẫu: lọ nước hồ, tảo xanh, lông hồng
for k, (c, h) in enumerate((('#58b49c', .26), ('#8cd4c0', .20), ('#f0a0b0', .24), ('#4a9cc0', .18))): x = TX-.58+.38*k; W.add([cyl((x, .59, TZ), (x, .59+h, TZ), .082, .078, n=14)], c, 'trim', res=.6); W.add([cyl((x, .59+h, TZ), (x, .635+h, TZ), .060, n=12)], CR, 'trim', res=.5)
for x in (TX-.82, TX+.82): W.add([cyl((x, 0, TZ-.36), (x, 1.75, TZ-.36), .045, n=8)], '#7a94b4', 'wood', res=.4)
W.sign('Góc Soi Mỏ', (TX, 1.55, TZ-.30), 1.45, .32, bg=HD, edge='#8c2444'); W.block(TX, TZ, .95, .42)
SX, SZ2 = 4.35, -3.0   # suối nước nóng: vũng xanh ngọc viền muối
W.add([cyl((SX, .0, SZ2), (SX, .10, SZ2), .92, .84, n=30)], MUOI, 'stone', res=.8); W.add([cyl((SX, .09, SZ2), (SX, .108, SZ2), .66, n=28)], lambda P, n: mix('#3fa4b4', '#a4e8e0', ss(np.hypot(P[:, 0]-SX, P[:, 2]-SZ2), .15, .66)), 'trim', res=.8); W.block(SX, SZ2, .9, .8); W.clear(SX-1, SX+1, SZ2-1, SZ2+1); W.mark('suoi', SX, .15, SZ2)
[W.add([ell((SX+math.cos(a)*.84, .09, SZ2+math.sin(a)*.78), .15, .11, .12, (0, a*40, 0))], MUOI, 'stone', res=.5) for a in np.linspace(.2, 6.2, 11)]; dacum(W, SX+.35, SZ2-1.15, .62, BZ, 5)
dacum(W, 5.6, -1.4, .48, BZ); dacum(W, -6.0, -1.6, .5, BZ); W.rock(2.75, -1.15, .15, '#f8f0f8'); W.barrel(-3.25, -2.95, .21, .5, TE); [codai(*q) for q in ((3.1, -2.2, .4), (-5.4, -.8, .45), (5.2, -.75, .42), (-2.9, -1.75, .36), (6.4, -3.2, .6))]
acacia(W, 6.7, -3.9, 1.0); [vo(*q) for q in ((-3.0, -3.7, 10), (2.9, -3.75, 10), (6.3, -2.4, 8), (-6.3, -3.0, 9))]; doi(-3.4, -8.0, 1.8, .5); doi(3.6, -9.0, 2.1, .6)
# ── chung: vệt hồ đỏ hồng và xanh ngọc, núi lửa xa
W.zone('all', 0)
for x, z, a, b, c in ((-16, -13, 6.5, .9, '#ee9cb4'), (-9, -16.5, 6, .9, '#7cc4cc'), (-2.5, -13.5, 6.5, .8, '#f0a4b8'), (4.5, -17, 7, 1.0, '#84ccd0'), (11.5, -13.5, 6.5, .9, '#ee9cb4'), (19, -17, 6.5, 1.0, '#7cc4cc'), (-22, -18, 6.5, 1.0, '#84ccd0'), (0, -23, 14, 1.4, '#ffffff'), (18, -25, 12, 1.4, '#f4b4c4'), (-19, -25, 12, 1.4, '#fdf4fa'), (-13.5, -6.0, 2.6, .28, '#7cc8cc'), (9.6, -6.1, 2.4, .26, '#7cc8cc'), (15.8, -6.2, 2.4, .26, '#f0a4b8')): vet(x, z, a, b, c)
def nui(x0, w, h, z, c0, c1, tuyet):
    n = 9; L = [(x0-w*(1-t)**1.0*(1+.25*(1-t)), -2+(h+2)*t**1.35) for t in np.linspace(0, 1, n)]; Rr = [(2*x0-a+w*.10, b) for a, b in L[::-1]]; pts = L+[(x0+w*.05, h-.5)]+Rr; V_ = [(a, b, z) for a, b in pts]; m = len(V_); mid = [(x0+w*.05, -2, z)]; W.mesh(V_+mid, [(k, k+1, m) for k in range(m-1)], lambda P, k: mix(c1, c0, ss(P[:, 1], 0, h*.8)), 'distant', flip_to=(0, 0, 1), bake=False)
    if tuyet: [W.mesh([(x0+a*w, h*b, z+.2), (x0+a*w*1.5+w*.03, h*(b-.30), z+.2), (x0+a*w*1.5-w*.03, h*(b-.30), z+.2)], [(0, 1, 2)], '#dcd4f0', 'distant', flip_to=(0, 0, 1), bake=False) for a, b in ((-.06, .90), (.04, .94), (.13, .88), (-.13, .74), (.20, .72))]
nui(-10, 21, 17, -84, '#4c5ea6', '#8c90cc', 1); nui(24, 26, 11, -86, '#6476b4', '#9ca0d4', 0); nui(3, 17, 8, -87, '#7484be', '#a4a4d4', 0)
W.mountains('low', amp=1.1)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
