# Chương 4 · Đậu và con dốc lớn.  b: vạch xuất phát, khán đài (x -12) · a: cổng lốp xe, xưởng xe, bãi tập (x 0) · c: con dốc lớn uốn cong, vạch đích, bục hoa (x 13)
# Đường đua nhựa chạy suốt từ trái sang phải phía sau lối đi; công thức ở duong.py
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, '/home/user/book/ch04/src')
from worldlib import *
from lite import *
from duong import *
from deco import bale, mx, folk
KEM, SAN, VANG, LAM, NGOC, HONG = '#fffaf0', '#f0826c', '#f7c257', '#4a88a6', '#458a88', '#f29eb6'
def doi(x, z, y):      # đồi cỏ ôm lấy nửa dốc lên, dốc xuống thì đứng trên trụ
    h = cao(x)
    if h <= 0: return y
    d = z-tam(x); k = 1-muot(x, 9.7, 11.2)
    if k <= 0: return y
    truoc = max(.55, -.05-(tam(x)+.98)); f = 1-muot(d, .98, .98+truoc) if d > 0 else 1-muot(-d, 1.02, 3.6)
    return max(y, max(0, h-.17)*f*k)
W = World('/home/user/book/ch04', zones=dict(a=0, b=-12, c=13), theme='meadow', seed=41, path='paving', ground=doi, theme_over=dict(ground=['#8cbc58', '#a4cf68', '#7cae50'], flowers=dict(butter=1.3, pink=.9, daisy=1.3, blue=.6)))
track(W); small(W, 1.0)
W.x0 = 0; W.zn = 'all'
def ong(pts, r, m=6):      # ống liền theo đường gấp khúc (nhẹ hơn nối từng đoạn), hai đầu bịt kín
    from claylib import _frame, _put
    def mesh(bm):
        Q = [np.array(p, float) for p in pts]; V_ = []; F_ = []; u = None
        for k, p in enumerate(Q):
            d = Q[min(k+1, len(Q)-1)]-Q[max(k-1, 0)]; d = d/np.linalg.norm(d)
            if u is None: _, u, w = _frame(d)
            u = u-d*(u@d); u /= np.linalg.norm(u); w = np.cross(d, u); V_ += [tuple(p+(u*math.cos(2*math.pi*i/m)+w*math.sin(2*math.pi*i/m))*r) for i in range(m)]
            if k: a = (k-1)*m; F_ += [(a+i, a+(i+1)%m, a+m+(i+1)%m, a+m+i) for i in range(m)]
        F_ += [tuple(range(m)), tuple(range(len(V_)-m, len(V_)))]; _put(bm, V_, F_)
    return dict(mesh=mesh)
def lopn(x, y, z, r, h=.125): return lathe([(r*.42,.012), (r*.62,0), (r*.90,.006), (r,h*.3), (r,h*.7), (r*.90,h-.006), (r*.62,h), (r*.42,h-.012)], (x,y,z), n=44)      # lốp nằm
# ═════ mặt đường
XS = np.r_[np.arange(-25, 4.6, .5), np.arange(4.6, 16.6, .2), np.arange(16.6, 26.2, .5)]
def dai(o0, o1, col, xs=XS, dy=0, prof='stone', huong=(0,1,0)):
    V_ = []; F_ = []
    for k, x in enumerate(xs):
        y = cao(x)+MAT+dy
        for o in (o0, o1): V_.append((float(x), y, tam(x)+o))
        if k: b = 2*(k-1); F_.append((b, b+1, b+3, b+2))
    return W.mesh(V_, F_, col, prof, flip_to=huong, smooth_=True)
nhua = lambda P, n: mix('#a9b3c6', '#bcc5d4', ss(nz3(P*np.array([1,1,3.]), 2.2, 5), -.6, .7))
N_ = 4
for k in range(N_): dai(-RONG+2*RONG*k/N_, -RONG+2*RONG*(k+1)/N_, nhua)
for s in (-1, 1):      # viền đỏ trắng
    a, b = sorted((s*RONG, s*(RONG+.13)))
    for k, x in enumerate(np.arange(-25, 26, .42)): dai(a, b, ('#ee7a68', KEM)[k % 2], xs=[x, x+.21, x+.42], dy=.012, prof='trim')
for x in np.arange(-24.6, 26, 1.1):      # vạch giữa
    if min(abs(x+9.9), abs(x-17.1)) > .7: dai(-.03, .03, KEM, xs=[x, x+.3, x+.6], dy=.006, prof='trim')
def vach(x0, nx=3, nz=8, s=.20):      # vạch ca rô ngang đường
    for i in range(nx):
        for j in range(nz):
            z0 = tam(x0)-RONG+2*RONG*j/nz; z1 = z0+2*RONG/nz; x = x0-nx*s/2+i*s; W.mesh([(x,MAT+.009,z1),(x+s,MAT+.009,z1),(x+s,MAT+.009,z0),(x,MAT+.009,z0)], [(0,1,2,3)], ('#575068', KEM)[(i+j) % 2], 'trim', flip_to=(0,1,0))
vach(-9.9); vach(17.1)
for x in np.arange(-25, 26, .5): W.clear(x, x+.5, tam(x+.25)-1.12, tam(x+.25)+1.12)
W.deck(-25, 4.9, -2.42, -.38, MAT); W.deck(16.3, 26, -2.42, -.38, MAT)
# ═════ con dốc: hông cầu, lan can, trụ đỡ
XD = np.arange(4.9, 16.55, .2)
for o, d in ((RONG+.13, 1), (-RONG-.13, -1)):
    V_ = []; F_ = []; U_ = []
    for k, x in enumerate(XD):
        y = cao(x)+MAT; V_ += [(float(x), y+.012, tam(x)+o), (float(x), max(-.02, y-.17), tam(x)+o)]
        if k: b = 2*(k-1); F_.append((b, b+1, b+3, b+2))
    W.mesh(V_, F_, '#fff1d8', 'trim', flip_to=(0,0,d), smooth_=True)
V_ = []; F_ = []
for k, x in enumerate(XD):
    for o in (-RONG-.13, RONG+.13): V_.append((float(x), max(-.03, cao(x)+MAT-.17), tam(x)+o))
    if k: b = 2*(k-1); F_.append((b, b+1, b+3, b+2))
W.mesh(V_, F_, '#d8c8cc', 'trim', flip_to=(0,-1,0), smooth_=True)
def lancan(o, h, cot, thanh, r=.026, x0=5.6, x1=15.6, dx=.62):
    p = lambda x, dy: (x, cao(x)+MAT+dy, tam(x)+o)
    X = np.arange(x0, x1, dx); W.add([ong([p(x, -.05), p(x, h)], .020, 5) for x in X], cot, 'trim')
    for t in thanh: W.add(ong([p(x, h*t[0]) for x in np.arange(x0, x1, .31)], r, 5), t[1], 'trim')
    W.add([ball(p(x, h+.03), .036) for x in X[::2]], VANG, 'trim', res=.2)
lancan(-RONG-.07, .40, KEM, [(1.0, SAN), (.52, KEM)]); lancan(RONG+.07, .17, KEM, [(1.0, SAN)], r=.022)
for k, x in enumerate((10.9, 12.05, 13.2, 14.3)):      # trụ đôi, xà ngang, giằng chéo
    y = cao(x)-.13; q = tam(x)
    if y < .25: continue
    for s in (-1, 1): W.add([cyl((x,-.05,q+s*.60), (x,y,q+s*.60), .085,.075,n=16)], KEM, 'trim', res=.7); W.add([cyl((x,y*.42,q+s*.60), (x,y*.42+.16,q+s*.60), .090,n=16), cyl((x,0,q+s*.60), (x,.10,q+s*.60), .13,.11,n=16)], (LAM, SAN)[k % 2], 'trim', res=.7)
    W.box((x, y-.05, q), (.13, .11, 1.62), '#e2b886', 'trim')
pts = lambda x: (x, cao(x)-.17, tam(x)+.60)
for a, b in ((10.9, 12.05), (12.05, 13.2)): W.add([cap((a, .12, tam(a)+.60), (b, cao(b)-.25, tam(b)+.60), .022), cap((b, .12, tam(b)+.60), (a, cao(a)-.25, tam(a)+.60), .022)], '#e2b886', 'trim', res=.3)
W.block(12.4, -2.3, 2.1, .75, yaw=0) if 0 else None
# ═════ a · cổng lốp xe, xưởng xe mái lượn, bãi tập
W.zone('a')
GX, GZ = 2.95, -3.25      # cổng hơi: nửa vòng lốp lớn
def lop(P, n):
    a = np.arctan2(P[:,1]-.62, P[:,0]-GX); r = np.hypot(P[:,0]-GX, P[:,1]-.62); c = mix('#6a6480', '#8a86a4', ss(n[:,1], -.2, .9)); c = mix(c, '#565070', (np.sin(a*30) > .15)*ss(r, 1.36, 1.42)*.85); return mix(c, KEM, ss(-np.abs(r-1.13), -.060, -.045)*ss(n[:,2], .25, .5))
cung = ong([(GX+1.22*math.cos(a), .62+1.22*math.sin(a), GZ) for a in np.linspace(-.20, math.pi+.20, 46)], .265, 14); W.add(cung, lop, 'trim')
for s in (-1, 1):
    W.add([ell((GX+s*1.22,.17,GZ), .40,.20,.34)], (LAM, SAN)[s > 0], 'trim', res=.6); W.block(GX+s*1.22, GZ, .40, .34)
W.sign('Khu Tốc Độ', (GX, 2.36, GZ+.30), 1.86, .42, bg='#e8705c', edge='#fff1d8'); W.add([cap((GX+q*.7,2.10,GZ+.12), (GX+q*.7,2.36,GZ+.22), .035) for q in (-1,1)], '#8e6656', res=.4)
W.add([ell((GX,2.98,GZ+.02), .17,.17,.10)], VANG, 'trim', res=.5); W.add(extr(star(.13,.056), .05, (GX,2.98,GZ+.13)), KEM, 'trim')
W.paving(2.0, 3.9, -4.6, -2.55, 'paving', '#f6ead6')
# bãi tập
W.paving(-5.3, 1.1, -5.7, -2.62, 'tiles', '#f2ece2')
for x in np.arange(-2.35, .9, .5): W.mesh([(x-.022,.018,-3.18),(x+.022,.018,-3.18),(x+.022,.018,-4.78),(x-.022,.018,-4.78)], [(0,1,2,3)], '#7cb8d0', 'trim', flip_to=(0,1,0))
for z, c in ((-3.20,'#f0826c'), (-3.98,'#ffd98a'), (-4.76,'#f0826c')): W.mesh([(-2.4,.017,z+.025),(.92,.017,z+.025),(.92,.017,z-.025),(-2.4,.017,z-.025)], [(0,1,2,3)], c, 'trim', flip_to=(0,1,0))
W.clear(-5.5, 1.3, -5.8, -2.5)
# xưởng xe mở mặt trước, mái lượn sóng
XX, ZX, WX, DX, HX = -2.6, -6.05, 4.9, 2.4, 2.15
W.room(XX, ZX, WX, DX, HX, wall=('clapboard', '#dcefe8'), floor=('floortile', '#fff4e2'), rtype='none', posts=KEM, side=.55, back_window=[(XX+1.55,1.30,.75,.70)])
def mai(x): u = (x-(XX-WX/2-.4))/(WX+.8); return HX+.10+.34*abs(math.sin(u*math.pi*3))**.75
xs = np.linspace(XX-WX/2-.4, XX+WX/2+.4, 61); V_ = []; F_ = []
for k, x in enumerate(xs):
    for z in (ZX+.55, ZX-DX-.3):
        for dy in (.10, 0): V_.append((float(x), mai(x)+dy+(.16 if z > ZX else 0), z))
    if k: b = 4*(k-1); F_ += [(b, b+4, b+6, b+2), (b, b+1, b+5, b+4), (b+1, b+3, b+7, b+5)]
o_ = W.mesh(V_, F_, lambda P, n: mix('#e87a66', '#fff1d8', ((P[:,0]-W.x0)*3.05 % 2 < 1)*.9), 'roofo', bake=False); bm_ = bmesh.new(); bm_.from_mesh(o_.data); bmesh.ops.recalc_face_normals(bm_, faces=bm_.faces[:]); bm_.to_mesh(o_.data); bm_.free()
W.sign('Xưởng Xe', (XX+1.35, 1.98, ZX+.50), 1.5, .34, bg='#3c80a6', edge='#fff1d8')
def banh(x, y, z, r=.2, c='#6a6480', c2=KEM, nam=False):      # lốp xe: đứng dựa hay nằm chồng
    if nam: W.add(lopn(x, y-.06, z, r), c, res=.42); return
    W.add([ring((x,y,z), r*.68, r*.32, 'y' if nam else 'z', n=14)], c, res=.5)
    if not nam: W.add([cyl((x,y,z-.03), (x,y,z+.05), r*.42, n=14)], c2, res=.6)
W.table(XX-1.45, ZX-1.75, 1.35, .55, .60, col='#d8a878'); W.shelf(XX+.2, ZX-DX+.22, 1.0, 1.55, .3, 3, fill='boxes', col='#c99a68'); W.picture(XX-1.45, 1.42, ZX-DX+.05, .62, .44, 'star'); W.clock(XX-.62, 1.62, ZX-DX+.05, .15)
W.add([cap((XX-1.9+.2*k,1.03,ZX-DX+.09), (XX-1.9+.2*k,1.20,ZX-DX+.09), .014) for k in range(5)]+[ball((XX-1.9+.2*k,1.02,ZX-DX+.09), .026) for k in range(5)], '#7c90a8', res=.3)
W.box((XX-1.75,.69,ZX-1.75), (.34,.18,.24), SAN); W.add([cap((XX-1.88,.80,ZX-1.75), (XX-1.62,.80,ZX-1.75), .012)], '#fff2dc', res=.4); W.pot(XX-1.05, ZX-1.72, .07, .13, '#5a9cb4', fl='#ffd05a', y=.60)
for k in range(4): banh(XX+1.25, .08+.15*k, ZX-1.85, .25, ('#6a6480','#7a7694')[k % 2], nam=True)
banh(XX+1.80, .24, ZX-1.70, .24); banh(XX+1.55, .20, ZX-1.35, .20, '#7a7694', '#ffd98a')
lampL(W, XX-1.4, 1.95, ZX-1.3, '#f0a04c'); lampL(W, XX+1.3, 1.95, ZX-1.3, '#5a9cb4'); W.barrel(XX-2.0, ZX-.9, .20, .50, '#5a9cb4'); W.crate(XX+2.0, ZX-.75, .36); W.rug(XX, ZX-1.1, 1.7, .9, '#e88a7a', '#fff2dc', '#5a9cb4')
for x0, x1, y in ((XX+WX/2+.3, GX-1.2, 2.3), (GX+1.25, 5.4, 2.15)): W.bunting((x0, y, -5.4 if x0 < 1 else -3.3), (x1, 2.05, -3.3), n=9, sag=.30)
W.cyl((5.4,0,-3.3), .035, 2.2, KEM, prof='trim') if 0 else None
def chong(x, z, n=3, r=.19, y0=0):      # chồng lốp sơn màu
    for k in range(n): banh(x, y0+.07+.125*k, z, r, ('#f0826c','#fffaf0','#7cb8d0','#ffd070')[k % 4], nam=True)
    W.block(x, z, r+.03); W.clear(x-r, x+r, z-r, z+r)
for x, n in ((-5.75,3), (1.45,2), (4.35,3)): chong(x, -2.82, n)
chong(-6.2, -2.95, 2); chong(4.8, -2.95, 2)
def rom(x, z, y=0, yaw=0, n=1): bale(W, x, z, y=y, s=.52, col='#f6dc94', strap='#e07a5c', yaw=yaw)
rom(1.75, -5.2); rom(1.62, -4.65, yaw=14); rom(1.70, -4.95, y=.30, yaw=8); W.block(1.7, -4.95, .42, .60)
W.table(-5.05, -4.55, .72, .50, .50, id='banxe', col='#e2b886'); jug(W, -5.22, .50, -4.66, 1.0, '#5fa6b8')
W.tree(-6.6, -4.4, 1.2); W.tree(4.6, -5.7, 1.15); W.tree(-7.3, -6.6, 1.0); W.tree(1.6, -7.4, 1.1); shr(W, -6.0, -3.6, .44, fl='#fff0b0'); shr(W, 4.6, -4.2, .46, fl='#f8c0d0'); W.lamp(-5.6, -5.95, 1.9, '#5c86a4'); W.lamp(1.35, -5.9, 1.9, '#5c86a4')
pt(W, 1.5, -3.35, .18, .26, '#4a88a6', fl='#ffd85a'); pt(W, 4.42, -3.5, .18, .28, '#e8a878', fl='#f29eb6'); W.fence(-9.0, -3.1, -6.6, -3.1, 'rail', '#fff1d8'); W.fence(-6.8, -5.9, -5.7, -5.9, 'rail', '#fff1d8')
# ═════ b · khán đài, đèn xuất phát, chòi loa
W.zone('b')
SX, SZ, SW = -.3, -3.05, 6.1      # khán đài ba bậc: mép trước, bề ngang
def khandai(x, z, w, bac, mai_, c0, c1, ten=None, tw=1.7):
    y = .34; W.box((x, y/2, z-.36), (w, y, .72), '#f6ead6', 'stone'); W.deck(x-w/2, x+w/2, z-.72, z, y); W.box((x, y-.035, z+.01), (w, .07, .03), SAN, 'trim')
    for k in range(bac):
        z1 = z-.72-.62*k; h = .62+.36*k; W.box((x, h/2, z1-.31), (w, h, .62), ('#cfe6ea','#e4f0ee')[k % 2], 'stone'); W.box((x, h-.02, z1-.05), (w-.06, .05, .16), ('#f0826c','#5a9cb4','#f7c257')[k % 3], 'trim'); W.mark(f'{ten or "kd"}{k+1}'.replace(' ', ''), x, h+.01, z1-.34)
    zb = z-.72-.62*bac; W.box((x, .95, zb-.04), (w, 1.9, .08), '#fff4e2', 'architecture', 'clapboard')
    for s in (-1, 1):
        for zz in (z-.10, zb): W.cyl((x+s*(w/2-.07), 0, zz), .055, mai_, KEM, prof='trim')
        W.box((x+s*(w/2-.03), .30+.36*bac/2, (z-.72+zb)/2), (.06, .6+.36*bac, .62*bac), '#5a9cb4', 'trim')
    n = int(round(w/.42)); V0 = lambda t: x-w/2-.25+(w+.5)*t
    for k in range(n):      # mái vải sọc, viền sò
        a, b = V0(k/n), V0((k+1)/n); c = (c0, c1)[k % 2]; f, r = z+.55, zb-.25; ym = mai_+.12; yf = mai_-.10
        P_ = []; m = 6
        for j in range(m+1): t = j/m; zz = f+(r-f)*t; yy = yf+(ym-yf)*math.sin(t*math.pi/2)+.22*math.sin(t*math.pi); P_ += [(a, yy, zz), (b, yy, zz)]
        F = [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(m)]; W.mesh(P_, F, c, 'roofo', bake=False, flip_to=(0,1,0), smooth_=True); W.mesh([(px, py-.012, pz) for px, py, pz in P_], F, mx(c, '#fff4dc', .35), 'roofo', bake=False, flip_to=(0,-1,0), smooth_=True)
        so = [(a+(b-a)*(.5-.5*math.cos(q)), yf-.13-.07*math.sin(q), f) for q in np.linspace(0, math.pi, 7)]; W.mesh([(a, yf, f), (b, yf, f)]+so[::-1], [tuple(range(9))], c, 'trim', bake=False, flip_to=(0,0,1))
    W.block(x, (z-.72+zb)/2, w/2, (z-.72-zb)/2)
khandai(SX, SZ, SW, 3, 2.62, '#f0826c', KEM)
W.sign('Khán Đài', (SX, 2.50, SZ+.62), 1.75, .38, bg='#3c80a6', edge='#fff1d8')
W.sign('Xuất Phát', (4.62, 1.02, -2.86), .98, .27, bg='#458a88', edge='#fff1d8', post=True)
# chòi loa cạnh khán đài
TX, TZ = -4.55, -3.5
W.add([cap((TX+a*.42,0,TZ+b*.36), (TX+a*.34,1.35,TZ+b*.30), .038) for a in (-1,1) for b in (-1,1)]+[cap((TX-.38,.35+.26*k,TZ+.35), (TX+.38,.35+.26*k,TZ+.35), .018) for k in range(4)], '#e2b886', 'wood', res=.4); W.box((TX,1.38,TZ), (1.0,.08,.90), '#d8a878', 'wood'); W.box((TX,1.66,TZ+.42), (.98,.48,.05), '#cfe6e4', 'trim'); W.box((TX,1.92,TZ+.44), (1.06,.06,.10), SAN, 'trim')
for a in (-1, 1): W.cyl((TX+a*.44,1.4,TZ+.38), .028, 1.0, KEM, prof='trim'); W.cyl((TX+a*.44,1.4,TZ-.38), .028, 1.0, KEM, prof='trim')
W.add([cyl((TX,2.40,TZ), (TX,2.86,TZ), .80,.03,n=8)], lambda P, n: mix('#5a9cb4', KEM, (np.sin(np.arctan2(P[:,2]-TZ, P[:,0]-TX)*4) > 0)*.85), 'roofo', bake=False, res=1); W.add([ball((TX,2.90,TZ), .055)], VANG, res=.4)
for a, yw in ((-1, -34), (1, 34)): W.add([cyl((0,0,0), (0,0,.30), .035,.15,n=18), ball((0,0,-.02), .055)], VANG, 'trim', at=(TX+a*.42, 2.18, TZ+.52), yaw=yw, res=.7, two=True)
W.block(TX, TZ, .52, .46); folk(W, TX, 1.42, TZ+.05, '#f29eb6', hat='#4a88a6', s=1.0)
for x, c in ((3.95,'#f0826c'), (4.18,'#ffd070'), (4.04,'#7cc0e0'), (4.30,'#a4d488')): W.add([cap((4.12,.05,-3.75), (x,1.85+(x*7%1)*.35,-3.75), .006)], KEM, res=.2); W.add([ell((x,2.02+(x*7%1)*.35,-3.75), .145,.175,.145)], (lambda c: lambda P, n: mix(c, '#fff8ea', ss(n[:,1]*.6+n[:,2]*.5-n[:,0]*.3, .35, .95)*.7))(c), res=.5)
W.crate(4.12, -3.75, .34); W.block(4.12, -3.75, .2)
for x, n in ((-5.55,2), (5.62,3)): chong(x, -2.85, n)
rom(5.35, -3.65); rom(5.30, -4.2, yaw=10); W.block(5.33, -3.9, .32, .5)
W.tree(-6.0, -4.6, 1.2); W.tree(5.6, -5.4, 1.25); W.tree(-3.6, -7.4, 1.15); W.tree(1.4, -7.7, 1.2); W.tree(4.0, -7.0, 1.0); shr(W, 6.3, -3.6, .44, fl='#fff0b0'); shr(W, -6.4, -3.2, .46, fl='#f8c0d0'); W.lamp(3.5, -4.9, 1.9, '#5c86a4')
W.bunting((-5.4,2.35,-3.1), (-3.5,2.5,-2.5), n=6, sag=.22); W.fence(-9.8, -3.1, -6.9, -3.1, 'rail', '#fff1d8'); W.fence(5.8, -3.1, 6.6, -3.1, 'rail', '#fff1d8') if 0 else None
# ═════ c · chân dốc, vạch đích, bục hoa, khán đài nhỏ
W.zone('c')
# vòm đích hơi: hai chân hai bên đường, thân sọc ca rô, biển Đích quay về máy
AX = 4.1; za, zb = -2.72, -.30; R_ = 1.18
# thân vòm ca rô: từng ô một màu, cạnh sắc
TP = [np.array(p) for p in [(AX, .10+.15*k, za) for k in range(6)]+[(AX, .92+1.06*math.sin(q), (za+zb)/2-1.21*math.cos(q)) for q in np.linspace(0, math.pi, 23)][0:]+[(AX, .85-.15*k, zb) for k in range(6)]]; RI = []
for k, p in enumerate(TP):
    d = TP[min(k+1, len(TP)-1)]-TP[max(k-1, 0)]; d = d/np.linalg.norm(d); u = np.array([1., 0, 0]); w = np.cross(d, u); RI.append([p+(u*math.cos(2*math.pi*i/16)+w*math.sin(2*math.pi*i/16))*.17 for i in range(16)])
for mau, c in enumerate(('#625c78', KEM)):
    V_ = []; F_ = []
    for k in range(len(TP)-1):
        for i in range(16):
            if (k//2+i//2) % 2 != mau: continue
            b = len(V_); q = (i+1) % 16; V_ += [tuple(v) for v in (RI[k][i], RI[k][q], RI[k+1][q], RI[k+1][i])]; F_.append((b, b+1, b+2, b+3))
    o_ = W.mesh(V_, F_, c, 'trim', bake=False); me = o_.data
    for p in me.polygons:      # quay mặt ra ngoài
        c0 = K(np.array([p.center]))[0]; g = min(TP, key=lambda t: np.linalg.norm(t+np.array([W.x0,0,0])-c0))+np.array([W.x0,0,0]); n0 = K(np.array([p.normal]))[0]
        if n0 @ (c0-g) < 0: p.flip()
    me.update()
for z in (za, zb): W.add([ell((AX,.12,z), .30,.15,.24)], SAN, 'trim', res=.6)
W.block(AX, za, .30, .24); W.block(AX, zb, .30, .24)
khandai(3.9, -3.35, 5.7, 2, 2.35, '#5a9cb4', KEM, ten='kc')
W.sign('Về Đích', (5.05, 2.24, -3.35+.62), 1.5, .36, bg='#e8705c', edge='#fff1d8')
# bục hoa
BX, BZ = 7.6, -3.0
for dx, h, c in ((-.62,.26,'#7cb8d0'), (0,.42,'#f7c257'), (.62,.18,'#f0a08c')): W.box((BX+dx,h/2,BZ), (.60,h,.60), c, 'trim'); W.box((BX+dx,h,BZ), (.64,.04,.64), KEM, 'trim')
W.block(BX, BZ, .95, .34)
W.add(ong([(BX+1.05*math.cos(a),.15+1.55*math.sin(a),BZ-.40) for a in np.linspace(0, math.pi, 13)], .035), KEM, 'trim'); climb(W, [(BX+1.07*math.cos(a),.17+1.57*math.sin(a),BZ-.37) for a in np.linspace(.05, math.pi-.05, 13)], .135, '#f58ab8', n=2)
for dx, c in ((-1.15,'#ffd85a'), (1.15,'#f29eb6')): pt(W, BX+dx, BZ+.25, .18, .28, '#4a88a6', fl=c)
# vườn dưới gầm dốc và quanh chân dốc (x trong khu = x thế giới - 13)
for x, z, s, fl in ((-1.55,-1.55,.32,'#fff0b0'), (.55,-1.25,.30,'#f8c0d0'), (-.4,-3.3,.34,'#ffd98a'), (-2.4,-4.9,.44,'#f8c0d0'), (1.3,-3.9,.40,'#fff0b0'), (-4.7,-1.5,.34,'#ffd98a'), (-3.75,-1.05,.28,'#f8c0d0'), (-5.6,-.98,.26,'#fff0b0'), (-2.9,-1.35,.30,'#ffd98a')): shr(W, x, z, s, fl=fl)
bloom(W, [(-6.6+.42*k+.1*math.sin(k*5), .16+cao(6.4+.42*k)*.52+.05*math.sin(k*3), -1.12-.55*muot(6.4+.42*k, 5.2, 9.3)+.10*math.sin(k*2)) for k in range(11)], .06, '#fff6ec', 'foliage') if 0 else None
rom(1.75, -.28+.02, yaw=4) if 0 else None
chong(2.55, -2.85, 2)
W.sign('Dốc Lớn', (-8.35, .98, -2.95), .95, .28, bg='#f0a04c', edge='#fff1d8', post=True)
for x, z, s in ((-9.6,-4.6,1.1), (-4.6,-7.2,1.25), (-.6,-6.8,1.2), (-7.2,-7.6,1.1), (1.1,-7.4,1.0), (8.9,-4.6,1.15), (6.4,-7.0,1.1), (10.6,-3.4,1.05)): W.tree(x, z, s)
cyp(W, -1.9, -5.6, .9); cyp(W, .9, -5.4, .85); W.lamp(.15, -4.4, 1.9, '#5c86a4'); W.fence(9.4, -3.1, 12.2, -3.1, 'rail', '#fff1d8'); shr(W, 9.2, -3.7, .44, fl='#fff0b0')
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
