# Chương 14 · Lời nói chẳng mất tiền mua.  a: Đảo Ngon Miệng, quầy hồng của Đậu và quầy xanh của Nếp xoay mặt vào nhau, cổng kẹo nhìn ra biển (x -12) · b: giữa quảng trường, tháp đồng hồ bánh tầng, bàn dù (x 0) · c: đài phun nước bánh vòng, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch14', zones=dict(a=-12, b=0, c=12), theme='tropic', seed=146, path='tiles', theme_over=dict(leaf=['#23806a', '#46a866', '#80cc60', '#c4e47c'], flowers=dict(pink=1.6, butter=1.2, blue=.7, daisy=.8), hill=.7))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, HO, XA, DO = '#fffaf0', '#2f7f9c', '#3f9490', '#ee7a5c', '#f6bc3c', '#f48aa8', '#58b89c', '#e8604c'
MAU = ('#ee6a54', '#4f9ac4', '#f6c44c', '#62b884', '#a88ad4', '#f49ab4', '#fff2d8', '#3f8a9c')
from claylib import _put
def _l(V_, F_): return dict(sdf=None, mesh=lambda bm: _put(bm, V_, F_))
def torus(c, R_, r, axis='y', n=14, m=6):      # vòng tròn liền, nhẹ
    V_ = []
    for i in range(n):
        a = 2*math.pi*i/n
        for j in range(m): b = 2*math.pi*j/m; q = R_+r*math.cos(b); u, v, h = q*math.cos(a), q*math.sin(a), r*math.sin(b); V_.append({'y': (c[0]+u,c[1]+h,c[2]+v), 'z': (c[0]+u,c[1]+v,c[2]+h), 'x': (c[0]+h,c[1]+u,c[2]+v)}[axis])
    return _l(V_, [(i*m+j, i*m+(j+1)%m, ((i+1)%n)*m+(j+1)%m, ((i+1)%n)*m+j) for i in range(n) for j in range(m)])
def el(c, sx, sy, sz, n=7, m=4):      # khối bầu nhẹ
    V_ = [(c[0]+sx*math.sin(math.pi*j/m)*math.cos(2*math.pi*(i+.5)/n), c[1]+sy*math.cos(math.pi*j/m), c[2]+sz*math.sin(math.pi*j/m)*math.sin(2*math.pi*(i+.5)/n)) for j in range(1,m) for i in range(n)]+[(c[0],c[1]+sy,c[2]), (c[0],c[1]-sy,c[2])]; t = len(V_)-2
    return _l(V_, [(j*n+i, j*n+(i+1)%n, (j+1)*n+(i+1)%n, (j+1)*n+i) for j in range(m-2) for i in range(n)]+[(t,(i+1)%n,i) for i in range(n)]+[(t+1,(m-2)*n+i,(m-2)*n+(i+1)%n) for i in range(n)])
def ong(pts, r, m=6):      # ống liền theo đường cong
    Q = [np.array(p, float) for p in pts]; V_ = []
    for i in range(len(Q)):
        t = Q[min(len(Q)-1, i+1)]-Q[max(0, i-1)]; t = t/np.linalg.norm(t); u = np.cross(t, (0,0,1)) if abs(t[2]) < .9 else np.cross(t, (0,1,0)); u /= np.linalg.norm(u); v = np.cross(t, u); V_ += [tuple(Q[i]+r*(math.cos(2*math.pi*k/m)*u+math.sin(2*math.pi*k/m)*v)) for k in range(m)]
    n = len(Q); return _l(V_, [(i*m+k, i*m+(k+1)%m, (i+1)*m+(k+1)%m, (i+1)*m+k) for i in range(n-1) for k in range(m)]+[tuple(range(m))[::-1], tuple((n-1)*m+k for k in range(m))])
khoanh = lambda p0, p1, r, m=6: ong([p0, p1], r, m)
bang = lambda c0, c1, k=1.0: lambda P, n: mix(c0, c1, ss(n[:,1]*k, -.1, .25))       # vỏ bánh dưới, kem trên
class Khung:      # hệ tọa độ riêng của một quầy: u sang phải, w ra phía khách
    def __init__(s, x, z, yaw): s.x, s.z, s.y = x, z, yaw; a = math.radians(yaw); s.c, s.s = math.cos(a), math.sin(a)
    def p(s, u, y, w): return (s.x+u*s.c+w*s.s, y, s.z-u*s.s+w*s.c)
    def add(s, pr, col, prof='prop', tex=None, res=.42, **k): W.add(pr, col, prof, tex, at=(s.x,0,s.z), yaw=s.y, res=res, **k)
    def box(s, c, d, col, prof='prop', tex=None, r=.012, rot=(0,0,0), **k): s.add([box(c, d[0]/2, d[1]/2, d[2]/2, min(r, min(d)*.4), rot)], col, prof, tex, **k)
    def mesh(s, V_, F_, col, prof='trim', to=(0,1,0), **k): W.mesh([s.p(*v) for v in V_], F_, col, prof, flip_to=(to[0]*s.c+to[2]*s.s, to[1], -to[0]*s.s+to[2]*s.c), bake=False, **k)
    def sign(s, t, c, w, h, **k): W.sign(t, s.p(*c), w, h, yaw=s.y, **k)
def keo(x, z, h=1.7, r=.055, c=DO, moc=.0, y=0, prof='trim'):      # cột kẹo gậy: khoanh trắng khoanh màu, đầu uốn cong
    n = int(h/.17); q = h/n
    for col, k0 in ((c, 0), (CR, 1)): W.add([khoanh((x,y+q*k,z), (x,y+q*(k+1),z), r) for k in range(k0, n, 2)], col, prof)
    if moc:
        A = [(x+moc*.5*(1-math.cos(a)), y+h+abs(moc)*.5*math.sin(a), z) for a in np.linspace(0, math.pi*1.05, 8)]
        for col, k0 in ((c, 0), (CR, 1)): W.add([khoanh(A[k], A[k+1], r, 6) for k in range(k0, 7, 2)], col, prof)
    W.add([cyl((x,y,z), (x,y+.07,z), r*2.1, n=12)], CR, 'stone', res=.35); W.block(x, z, r*2.2)
def kem(x0, x1, y, z, col=CR, s=.21, seed=1):      # riềm kem chảy dưới mép mái
    n = max(2, round((x1-x0)/s)); r = np.random.default_rng(seed); w = (x1-x0)/n; V_, F_ = [], []; K = 3
    for k in range(n):
        d = .10+.12*r.random()
        for i in range(K+1): t = i/K; h = .035+d*math.sin(math.pi*t)**.7; xx = x0+w*(k+t); q = .75+.25*math.sin(math.pi*t); V_ += [(xx,y+.06,z-.03), (xx,y+.03,z+.055*q), (xx,y-h*.6,z+.065*q), (xx,y-h,z+.035*q), (xx,y-h+.01,z-.02)]
        b = (K+1)*5*k; F_ += [(b+i*5+j, b+i*5+j+1, b+i*5+j+6, b+i*5+j+5) for i in range(K) for j in range(4)]
    W.add([_l(V_, F_)], col, 'trim', smooth_=60, two=False); 
def bonhoa(x, y, z, w=.72, c=0):      # bồn hoa cửa sổ nhẹ
    W.box((x,y,z), (w,.14,.18), '#c08a64', 'wood'); W.add([el((x+w*(k-1.5)*.26,y+.11,z+.02), .12,.09,.10, 6, 3) for k in range(4)], lambda P, n: mix('#3f9454', '#9cd862', ss(n[:,1], -.3, .8)), 'foliage'); [bloom(W, [(x+w*(k-3)*.14,y+.13+.05*((k+q)%2),z+.12) for k in range(q+1, 6, 2)], .056, ('#f49ab4', '#ffd85a', '#fff6ec', '#ee7a5c')[(c+q)%4]) for q in (0,1)]
def pt(W, x, z, r=.2, h=.3, col='#3f86a8', fl=None, plant='#6cc054', y=None, dark='#3f9454'):      # chậu hoa nhẹ
    y = W._floor(x, z) if y is None else y; W.add([cyl((x,y,z), (x,y+h*.88,z), r*.66, r*.98, n=10), cyl((x,y+h*.84,z), (x,y+h,z), r*1.12, n=10)], col, res=.3)
    W.add([el((x+math.cos(a)*r*.5, y+h+r*(.50+.3*(k%2)), z+math.sin(a)*r*.5), r*.70, r*.70, r*.70, 7, 4) for k, a in enumerate((.5,2.1,3.7,5.2))], lambda P, n: mix(dark, plant, ss(n[:,1], -.3, .8)), 'foliage', res=.14, bake=False)
    if fl: bloom(W, [(x+math.cos(a)*r*.85, y+h+r*(.85+.5*(k%3)/2), z+r*(.55+.35*math.sin(a))) for k, a in enumerate(np.linspace(.2, 3.0, 7))], max(.034, r*.24), fl)
    if h > .22: W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def shr(W, x, z, s=.4, fl=None, c=('#3f9454', '#a8dc62')):      # bụi cây nhẹ
    y = W.h(W.x0+x, z); W.add([el((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s, 9, 6) for k in range(3)], lambda P, n: mix(c[0], c[1], ss(n[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage')
    if fl: bloom(W, [(x+math.cos(a)*s*(.55+.3*(k%2)), y+(.52+.42*math.sin(a))*s, z+.46*s) for k, a in enumerate(np.linspace(.2, 2.9, 8))], .13*s, fl)
def cuaso(cx, cy, z, w, h, cua=None, sang=False):
    W.box((cx,cy,z+.03), (w+.16,h+.16,.06), CR, 'trim'); W.box((cx,cy,z+.064), (w,h,.01), grad('#ffd890', '#fff2c8', cy-h/2, cy+h/2) if sang else grad('#7cc0e4', '#dcf2fc', cy-h/2, cy+h/2), 'trim'); W.box((cx,cy,z+.075), (.04,h,.02), CR, 'trim'); W.box((cx,cy+.05,z+.075), (w,.04,.02), CR, 'trim')
    if sang: W.box((cx,cy,z+.071), (w,h,.004), '#ffe0a0', 'glow', bake=False)
    if cua: [W.box((cx+s*(w/2+.20),cy,z+.04), (.20,h+.1,.05), cua, 'trim') for s in (-1,1)]
def tiem(x, z, w, c, mai, cua, wh=2.1, rh=3.35, riem=CR, d=2.2, nut=True, seed=1, hien=None):      # tiệm bánh: mái ngói phủ kem, cửa sổ, kẹo tròn trên tường
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, axis='x', wall=('plaster', c), roof=('tiles', mai), ridge=riem)
    kem(x-w/2-.30, x+w/2+.30, wh-.02, z+.40, riem, seed=seed); W.door(x, z, .82, 1.72, cua)
    for s in (-1, 1): cuaso(x+s*w*.32, 1.18, z, .56, .72, None, s*seed % 2 == 0); bonhoa(x+s*w*.32, .70, z+.12, .70, seed)
def dua(x, z, s=1.0): palm(W, x, z, s)
def cupcay(x, z, s=1.0, c=HO, k=CR):      # bụi cây tỉa hình bánh kem trong chậu
    y = W._floor(x, z); W.add([cyl((x,y,z), (x,y+.34*s,z), .20*s, .28*s, n=14)], lambda P, n: mix(c, CR, (np.sin(np.arctan2(P[:,2]-z, P[:,0]-x)*7) > .2)*.55), res=.6)
    W.add([el((x,y+(.44+.16*i)*s,z), (.32-.08*i)*s,.13*s,(.32-.08*i)*s, 11, 5) for i in range(4)], lambda P, n: mix('#2f8a62', '#a8dc6c', ss(n[:,1], -.4, .8)), 'foliage', res=.29); W.add([ball((x,y+1.06*s,z), .075*s)], DO, res=.4); dots(W, [(x+.29*s*math.cos(a), y+(.46+.16*(i%3))*s, z+(.29-.07*(i%3))*s*math.sin(a)*.98+.02) for i, a in enumerate(np.linspace(.3, 2.8, 8))], .024*s, YE); W.block(x, z, .28*s); W.clear(x-.3*s, x+.3*s, z-.3*s, z+.3*s)
def chuonggio(x, y, z, s=1.0, c=TE):      # chuông gió: đĩa tròn, ống bạc, vỏ sò
    W.add([cyl((x,y,z), (x,y+.02*s,z), .085*s, n=12)], c, res=.4); W.add([cap((x,y+.02*s,z), (x,y+.16*s,z), .004)], CR, res=.15)
    W.add([khoanh((x+.06*s*math.cos(a),y-.03*s,z+.06*s*math.sin(a)), (x+.06*s*math.cos(a),y-(.17+.035*k)*s,z+.06*s*math.sin(a)), .0105*s, 5) for k, a in enumerate(np.linspace(0, 5.2, 5))], '#c8dce8', res=.25); W.add([ell((x,y-.33*s,z), .030*s,.036*s,.010*s)], YE, res=.3); W.add([cap((x,y,z), (x,y-.30*s,z), .003)], CR, res=.12)
# ═════ a · hai quầy bánh đối diện
W.zone('a')
LX, LZ, YAW = 2.62, -1.78, 38
def quay(X, yaw, c, c2, nen, ten, duoi):      # X tâm quầy; bệ, mặt quầy, khay bánh phía trước, kệ sau lưng, mái vải sọc riềm sò, vật to trên nóc
    F = Khung(X, LZ, yaw); H = .56
    F.box((0,.03,-.45), (2.5,.06,1.85), '#f2e2cc', 'stone', 'paving')
    F.box((0,.31,0), (2.12,.44,.46), c, 'wood'); F.box((0,.10,0), (2.18,.08,.52), c2, 'wood'); F.box((0,H-.022,0), (2.24,.045,.60), '#f8d8a4', 'wood'); F.box((0,H-.06,.262), (2.12,.03,.05), YE, 'trim')
    F.add([el((-.90+.30*k,.44,.240), .155,.075,.022, 8, 4) for k in range(7)], CR, 'trim')      # riềm kem trên mặt trước quầy
    F.add([cyl((-.75+.50*k,.255,.22), (-.75+.50*k,.255,.246), .085, n=14) for k in (0,3)], CR); F.add([extr(star(.052,.026,5) if X < 0 else circle(.046,12), .014, (-.75+.50*k,.255,.258)) for k in (0,3)], (YE if X < 0 else CO), res=.4)
    for s in (-1, 1):
        for w in (.26, -1.24):
            n = 11; q = 1.94/n
            if w < 0: F.box((s*1.15,1.0,w), (.08,1.88,.08), CR, 'trim'); W.block(F.p(s*1.15,0,w)[0], F.p(s*1.15,0,w)[2], .06); continue
            for col, k0 in ((c, 0), (CR, 1)): F.add([khoanh((s*1.15,.06+q*k,w), (s*1.15,.06+q*(k+1),w), .042) for k in range(k0, n, 2)], col, 'trim')
            W.block(F.p(s*1.15,0,w)[0], F.p(s*1.15,0,w)[2], .06)
    # vách sau và ba tầng kệ
    F.box((0,1.0,-1.27), (2.26,1.88,.05), nen, 'architecture', 'clapboard')
    for y in (.62, 1.02, 1.42): F.box((0,y,-1.10), (2.16,.035,.28), '#f0c48c', 'wood')
    F.box((0,.34,-1.12), (2.16,.52,.26), c2, 'wood'); F.add([ball((s*.45+q*.35,.36,-.985), .024) for s in (-1,1) for q in (-1,1)], YE, res=.35)
    r = np.random.default_rng(int(abs(yaw)+X*3)); y1, y2, y3 = .638, 1.038, 1.438
    if X < 0:      # kệ quầy Đậu: ổ mì, bánh vòng xếp chồng, hũ mứt
        F.add([el((-.90+.27*k,y1+.085,-1.06), .128,.092,.11, 8, 5) for k in range(4)], bang('#d8904c', '#f8cc84'), res=.38); F.add([ong([(.34+.13*k,y1+.0,-1.10), (.345+.13*k,y1+.03,-1.10), (.385+.13*k,y1+.26,-1.15), (.40+.13*k,y1+.30,-1.16)], .040) for k in range(5)], bang('#d8904c', '#f4bc74', .8), res=.32)
        for i, (u, n) in enumerate(((-.90,3), (-.56,2), (.20,3), (.88,2))): F.add([torus((u,y2+.044+.078*k,-1.06), .088, .047, n=10) for k in range(n)], bang('#e8a864', ('#f49ab4','#fff2d8','#8c5a48','#8cd0dc')[i]), res=.32)
    else:          # kệ quầy Nếp: bánh gói lá, bánh bao, xửng tre
        F.add([el((-.90+.26*k,y1+.09,-1.06), .120,.098,.11, 8, 5) for k in range(4)], lambda P, n: mix('#e8dcc8', '#fffdf6', ss(n[:,1], -.4, .5)), res=.38)
        for u in (.32, .82): F.add([cyl((u,y1+.11*k,-1.09), (u,y1+.10+.11*k,-1.09), .17, n=18) for k in range(2)], lambda P, n: mix('#d8a868', '#f6dca4', (np.sin(P[:,1]*150) > 0)*.6), res=.5)
        F.add([el((-.90+.25*k,y2+.085,-1.06), .112,.088,.10, 8, 5) for k in range(4)], bang('#3f9a5c', '#8cd07c'), res=.36); F.add([box((-.90+.25*k,y2+.087,-1.06), .018,.092,.104,.006) for k in range(4)], '#f6e0a4', res=.3); F.add([torus((.60,y2+.044+.078*k,-1.06), .088, .047, n=10) for k in range(3)], bang('#e8a864', '#a8dc9c'), res=.32)
    for i, (u, y) in enumerate(((.54,y2) if X < 0 else (.20,y2), (-.18,y2) if X < 0 else (.92,y2), (-.88,y3), (-.60,y3), (-.32,y3), (.36,y3), (.64,y3), (.92,y3))): cc = ('#ff7a58','#58c0ec','#ffd040','#7cdc90','#ff9cc0','#ffb860')[(i*(5 if X < 0 else 3)+(i > 2)) % 6]; F.add([cyl((u,y,-1.07), (u,y+.22,-1.07), .092, n=10)], cc); F.add([cyl((u,y+.22,-1.07), (u,y+.265,-1.07), .078, n=10)], CR)
    F.add([cyl((0,y3,-1.10), (0,y3+.02,-1.10), .17, n=16), cyl((0,y3,-1.10), (0,y3+.10,-1.10), .03, n=8)], CR, res=.4); F.add([ell((0,y3+.13,-1.10), .14,.08,.12)], bang('#e8a864', HO if X < 0 else '#8cd07c'), res=.5); F.add([ball((0,y3+.22,-1.10), .028)], DO, res=.4)
    # khay thấp trên mặt quầy: hai khay hai bên, phía trước
    for s in (-1, 1):
        F.box((s*.64,H+.012,.175), (.74,.022,.19), '#6cb8c8' if X < 0 else '#f6bc3c', 'prop', r=.008)
        if X < 0: F.add([torus((s*.64-.27+.18*k,H+.045,.175), .046, .026, n=9, m=5) for k in range(4)], bang('#e8a864', HO if s < 0 else '#fff2d8'), res=.30)
        else: F.add([el((s*.64-.27+.18*k,H+.055,.175), .062,.045,.062, 8, 5) for k in range(4)], bang('#3f9a5c', '#8cd07c') if s < 0 else (lambda P, n: mix('#f0dcc8', '#fffdf6', ss(n[:,1], -.4, .5))), res=.30); 
        if X > 0 and s < 0: F.add([box((s*.64-.27+.18*k,H+.057,.175), .010,.048,.066,.004) for k in range(4)], '#f6e0a4', res=.3)
    # mái vải sọc, riềm sò
    n = 10; u0, wd = -1.36, 2.72/n; Y0, Y1, W0, W1 = 2.12, 1.86, -1.34, .56; K = 4
    pr = lambda t: (Y0+(Y1-Y0)*t+.10*math.sin(math.pi*t), W0+(W1-W0)*t)
    for q in range(2):
        V_, F_, Vd = [], [], []
        for k in range(q, n, 2):
            for i in range(K):
                (ya, wa), (yb, wb) = pr(i/K), pr((i+1)/K); b = len(V_); V_ += [(u0+k*wd,ya,wa), (u0+(k+1)*wd,ya,wa), (u0+(k+1)*wd,yb,wb), (u0+k*wd,yb,wb)]; F_.append((b,b+1,b+2,b+3))
            b = len(V_); 
        F.mesh(V_, F_, (c, CR)[q], 'roofo', (0,1,.3)); F.mesh([(u,y-.02,w) for u, y, w in V_], F_, (c, '#fff0dc')[q], 'roofo', (0,-1,0))
        V2, F2 = [], []
        for k in range(q, n, 2):
            b = len(V2); m = u0+(k+.5)*wd; V2 += [(m,Y1,W1+.005)]+[(m+wd/2*math.cos(a),Y1-.02-.13*math.sin(a),W1+.005) for a in np.linspace(math.pi, 0, 7)]+[(u0+k*wd,Y1+.004,W1+.005), (u0+(k+1)*wd,Y1+.004,W1+.005)]; F2 += [(b,b+i,b+i+1) for i in range(1,7)]+[(b,b+8,b+1), (b,b+7,b+9), (b,b+9,b+8)]
        F.mesh(V2, F2, (c, CR)[q], 'roofo', (0,0,1)); F.mesh([(u,y,w-.012) for u, y, w in V2], F2, (c, CR)[q], 'roofo', (0,0,-1))
    F.sign(ten, (0,.262,.285), 1.02, .25, bg=c2, edge=YE)
    if duoi == 'dau':      # bánh đậu hình bông hoa thật to trên nóc
        F.add([el((.31*math.cos(a),2.50+.31*math.sin(a),-.30), .185,.185,.15, 9, 6) for a in np.linspace(0, 2*math.pi, 8, endpoint=False)], lambda P, n: mix('#f0b040', '#ffe494', ss(n[:,1]*.5+n[:,2]*.6, -.3, .9)), 'roofo'); F.add([ell((0,2.50,-.24), .28,.28,.17)], lambda P, n: mix(HO, '#ffc8d8', ss(n[:,1]*.6+n[:,2]*.5, -.2, .9)), 'roofo', res=.5); F.add([el((.13*math.cos(a),2.50+.13*math.sin(a),-.085), .036,.036,.03) for a in np.linspace(.3, 5.6, 5)], CR)
    else:                  # bánh nếp gói lá hình chóp thật to trên nóc
        F.add([extr([(.52*x,.52*y) for x, y in ((-.92,-.55),(-.70,-.72),(.70,-.72),(.92,-.55),(.18,.78),(0,.88),(-.18,.78))], .36, (0,2.46,-.30))], lambda P, n: mix('#2f9a62', '#98dc7c', ss(P[:,1]+n[:,2]*.2+n[:,1]*.25, 2.10, 2.95)), 'roofo', res=.6); F.add([box((0,2.31,-.30), .445,.028,.20,.01), box((0,2.60,-.30), .25,.024,.20,.01), box((0,2.48,-.30), .028,.42,.205,.01)], '#f6e0a4', 'roofo', res=.4); F.add([el((s*.11,2.97,-.30), .12,.055,.05) for s in (-1,1)], '#f6e0a4', 'roofo')
    [F.add([el((s*.96,1.60,.30), .085,.10,.085, 8, 5)], (c, YE)[s > 0]) for s in (-1,1)]; F.add([cyl((s*.96,1.69,.30), (s*.96,1.90,.30), .008, n=4) for s in (-1,1)], CR)
    return F
FL, FR = quay(-LX, YAW, HO, '#d85c80', '#ffd6a4', 'Quầy Đậu', 'dau'), quay(LX, -YAW, XA, BL, '#b8ecd8', 'Quầy Nếp', 'nep')
for F, y in ((FL, .24), (FR, .12)):      # bục cho người bán
    F.box((0,.06+(y-.06)/2,-.60), (.74,y-.06,.50), '#e0a878', 'wood'); q = F.p(0,0,-.60); W.deck(q[0]-.42, q[0]+.42, q[2]-.36, q[2]+.36, y); W.block(F.x, F.z, 1.12, .30, F.y); q = F.p(0,0,-1.14); W.block(q[0], q[2], 1.14, .16, F.y)
W.clear(-4.4, -1.1, -3.5, -.7); W.clear(1.1, 4.4, -3.5, -.7)
W.marks['theT'] = [0,0,0]; W.mark('theT', *FL.p(-.655,.584,-.02)); W.mark('theP', *FL.p(.655,.584,-.02)); W.mark('mayxu', *FL.p(0,.562,.17))
W.paving(-4.9, 4.9, -3.6, -.12, 'paving', '#fbe8d4')
for r0, r1, c in ((.92,.98,CO), (.66,.72,'#6cb8c8'), (.40,.46,YE)): V_ = [(r*math.cos(a), .020, -.62+r*.5*math.sin(a)) for r in (r0, r1) for a in np.linspace(0, 2*math.pi, 40, endpoint=False)]; W.mesh(V_, [(k, (k+1)%40, 40+(k+1)%40, 40+k) for k in range(40)], c, flip_to=(0,1,0), bake=False)
# bệ tròn ở giữa hai quầy, nơi hạt rơi xuống
W.cyl((0,.0,-.62), .19, .05, CR, prof='stone'); W.cyl((0,.05,-.62), .12, .22, '#4f9ac4', prof='stone', r2=.10); W.add([cyl((0,.27,-.62), (0,.31,-.62), .20, n=22)], CR, 'stone', res=.6); W.add([ell((.155*math.cos(a),.262,-.62+.155*math.sin(a)), .05,.035,.05) for a in np.linspace(0, 6.28, 10, endpoint=False)], HO, res=.3); W.block(0, -.62, .21); W.mark('be', 0, .312, -.62)
# cổng kẹo trông ra biển
GZ = -4.55
for s in (-1, 1): keo(s*1.42, GZ, 2.15, .085, DO if s < 0 else XA); W.add([ball((s*1.42,2.27,GZ), .15)], YE, 'trim', res=.5); pt(W, s*1.42, GZ+.55, .20, .30, '#3f86a8', fl='#ffd85a' if s < 0 else '#f49ab4')
W.add([ong([(1.42*math.cos(a), 2.15+.55*math.sin(a), GZ) for a in np.linspace(0, math.pi, 15)], .06, 8)], HO, 'trim'); climb(W, [(1.44*math.cos(a), 2.18+.57*math.sin(a), GZ+.05) for a in np.linspace(.2, math.pi-.2, 9)], .13, '#f0609c', n=1)
W.sign('Đảo Ngon Miệng', (0, 2.22, GZ+.06), 2.05, .36, bg=BL, edge=YE); [chuonggio(x, 1.84, GZ+.05, 1.15, c) for x, c in ((-.78,CO), (0,YE), (.78,TE))]
for x, z, w, c in ((0,-5.6,1.5,'#f8ead0'), (0,-6.9,1.9,'#fbeed8')): W.paving(x-w/2, x+w/2, z-1.0, z+1.0, 'paving', c)
# tiệm bánh sau lưng hai quầy
tiem(-3.9, -5.4, 3.3, '#ffe0a8', '#ee8a94', '#2f7f9c', 2.2, 3.4, seed=2); tiem(3.9, -5.4, 3.3, '#cfeae4', '#f0a050', '#3f7aa8', 2.25, 3.5, seed=3); W.tree(-6.9, -4.2, 1.15); W.tree(6.7, -4.6, 1.1)
def bunting(a, b, n, s=.25):      # dây cờ nhẹ: mỗi lá một tam giác hai mặt
    q = lambda t: tuple(a[i]+(b[i]-a[i])*t-(s*4*t*(1-t) if i == 1 else 0) for i in range(3)); W.add([ong([q(t) for t in np.linspace(0, 1, 9)], .008, 4)], CR); h = 1/(n+1)
    for k in range(5):
        V_ = [];
        for i in range(k, n, 5): t = (i+1)*h; p0, p1 = q(t-h*.38), q(t+h*.38); m = q(t); V_ += [p0, p1, (m[0],m[1]-.17,m[2])]
        if V_: F_ = [(3*i,3*i+1,3*i+2) for i in range(len(V_)//3)]; W.mesh(V_, F_, (HO, YE, '#6cb8e0', '#7cc88c', CO)[k], 'trim', flip_to=(0,0,1), bake=False); W.mesh(V_, F_, (HO, YE, '#6cb8e0', '#7cc88c', CO)[k], 'trim', flip_to=(0,0,-1), bake=False)
keo(-4.62, -.92, 1.75, .055, HO, .36); keo(4.62, -.92, 1.75, .055, XA, -.36); chuonggio(4.26, 1.60, -.92, 1.2, CO)
bunting((-3.05,2.02,-1.10), (-1.42,2.25,GZ+.02), 12, .3); bunting((3.05,2.02,-1.10), (1.42,2.25,GZ+.02), 12, .3)
cupcay(-1.62, -3.45, .95, HO); cupcay(1.62, -3.45, .95, '#6cb8c8'); cupcay(-5.35, -1.75, 1.05, YE); shr(W, 5.2, -1.6, .46, fl='#ffe28a')
dua(-5.7, -2.6, 1.15); dua(5.95, -2.7, 1.2); dua(-2.1, -7.3, 1.2); shr(W, -5.9, -.95, .42, fl='#ffe28a'); shr(W, 5.9, -.95, .42, fl='#f8c0d0')
[(W.box((x,h/2+y,z), (h*1.15,h,h), c, 'wood'), W.box((x,h*.5+y,z+h*.505), (h*.95,h*.22,.012), CR), W.block(x, z, h*.6)) for x, y, z, h, c in ((-4.5,0,-2.75,.40,'#d8a468'), (-4.45,.40,-2.75,.28,'#6cb8c8'), (4.5,0,-2.6,.40,'#d8a468'), (4.52,.40,-2.6,.28,HO))]
sailship(W, .7, -20, -.16, 1.5, '#8a5a44', '#fff6e2', -10)
# ═════ b · giữa quảng trường
W.zone('b')
W.paving(-4.4, 4.4, -4.0, -.12, 'paving', '#fdf0da')
def vong(cx, cz, rs, n=44, y=.018):      # hoa văn tròn lát trên sân
    for r0, r1, c in rs:
        V_ = [(cx+r*math.cos(a), y, cz+r*math.sin(a)) for r in (r0, r1) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]
        cs = c if isinstance(c, tuple) else (c,)
        for i, cc in enumerate(cs): W.mesh(V_, [(k, (k+1)%n, n+(k+1)%n, n+k) for k in range(i, n, len(cs))], cc, flip_to=(0,1,0), bake=False)
vong(0, -1.62, ((1.62,1.72,'#ee8a74'), (1.30,1.58,('#8cccd4','#fff6e6')), (.92,1.02,YE), (.02,.62,('#f8b4c4','#fff2dc','#f8b4c4','#ffe0a0'))))
# tháp đồng hồ hình bánh ba tầng
TX, TZ = -.05, -5.0
for y, r, h, c, k in ((0,1.12,1.05,'#ffd0d8',CR), (1.05,.82,.95,'#fff0cc',HO), (2.0,.56,.92,'#bfe6e0',CR)):
    W.cyl((TX,y,TZ), r, h, c, prof='architecture'); n = int(r*15); W.add([el((TX+r*math.cos(a),y+h-.07-.05*(i%2),TZ+r*math.sin(a)), .13,.11+.05*(i%3),.09, 6, 3) for i, a in enumerate(np.linspace(0, 2*math.pi, n, endpoint=False)) if math.sin(a) > -.35], k, 'trim', res=.26); W.add([cyl((TX,y+h-.05,TZ), (TX,y+h+.05,TZ), r+.05, n=28)], k, 'trim', res=.8)
    dots(W, [(TX+(r+.01)*math.cos(a), y+.10, TZ+(r+.01)*math.sin(a)) for a in np.arange(.1, 3.1, .22/r)], .035, (DO, '#6cb8c8', YE)[int(y > 1)+int(y > 1.9)-0])
W.add([ell((TX,3.10,TZ), .34,.20,.34), ell((TX,3.28,TZ), .20,.16,.20)], CR, 'trim', res=.5); W.add([ball((TX,3.50,TZ), .15)], DO, 'trim', res=.6)
W.add([cyl((TX,2.42,TZ+.50), (TX,2.42,TZ+.60), .36, n=26)], YE, 'trim', res=.8); W.add([cyl((TX,2.42,TZ+.60), (TX,2.42,TZ+.615), .30, n=26)], CR, 'trim', res=.8); W.add([cap((TX,2.42,TZ+.63), (TX+.10,2.56,TZ+.63), .018), cap((TX,2.42,TZ+.63), (TX-.02,2.65,TZ+.63), .014)], '#2f5f80', res=.35); dots(W, [(TX+.24*math.cos(a), 2.42+.24*math.sin(a), TZ+.62) for a in np.arange(0, 6.2, math.pi/6)], .017, '#2f5f80')
W.door(TX, TZ+1.10, .66, .86, '#2f7f9c', arch=True); [cuaso(TX+s*.36, 1.50, TZ+.72, .26, .40, None, True) for s in (-1,1)]; W.block(TX, TZ, 1.2); W.clear(TX-1.3, TX+1.3, TZ-1.3, TZ+1.3)
for k, a in enumerate(np.linspace(.35, 2.79, 6)):
    if abs(math.cos(a)) > .3: pt(W, TX+1.62*math.cos(a), TZ+1.35*math.sin(a), .19, .26, ('#3f86a8', CO)[k%2], fl=('#ffd85a', '#f49ab4')[k%2])
# bàn dù hai bên, ghế, ấm trà, đĩa bánh
def bandu(x, z, c, c2):
    W.table(x, z, .92, .92, .46, col='#f4c890', round_=True, leg='#c08a64'); n = 10
    W.add([cap((x,.46,z), (x,2.05,z), .026)], CR, 'trim', res=.4)
    for q in range(2): V_ = [(x,2.16,z)]+[(x+1.02*math.cos(a), 1.78, z+1.02*math.sin(a)) for a in np.linspace(0, 2*math.pi, n, endpoint=False)]; F_ = [(0,1+k,1+(k+1)%n) for k in range(q, n, 2)]; W.mesh(V_, F_, (c, CR)[q], 'trim', flip_to=(0,1,0), bake=False); W.mesh([(a_, b-.012, d) for a_, b, d in V_], F_, (c, '#fff0dc')[q], 'trim', flip_to=(0,-1,0), bake=False)
    W.add([el((x+1.0*math.cos(a), 1.75, z+1.0*math.sin(a)), .17,.07,.17, 6, 3) for a in np.linspace(math.pi/n, 2*math.pi+math.pi/n, n, endpoint=False)], c, 'trim'); W.add([ball((x,2.20,z), .06)], YE, res=.35)
    for a in (.45, 2.7): stool(W, x+.80*math.cos(a), z+.80*math.sin(a), c2, .28)
    W.add([cyl((x-.20,.46,z+.05), (x-.20,.62,z+.05), .075, .05, n=10), cyl((x-.20,.62,z+.05), (x-.20,.65,z+.05), .035, n=8)], c2); W.add([cyl((x+.20,.46,z+.10), (x+.20,.475,z+.10), .15, n=18)], CR, res=.5); W.add([torus((x+.20+.06*(k-1),.505+.045*(k==1),z+.10), .045,.024,n=10,m=5) for k in range(3)], bang('#e8a864', HO), res=.3); W.add([cyl((x-.02+.0*k,.46,z+.26), (x-.02,.52,z+.26), .034,.044,n=10) for k in range(1)], c, res=.35)
bandu(-3.15, -2.25, HO, '#3f86a8'); bandu(3.2, -2.35, '#6cb8c8', CO)
# bàn gỗ thấp nơi Nếp để hộp bánh
W.table(1.18, -1.62, .62, .44, .36, id='banb', col='#f4c890'); 
tiem(-4.6, -5.6, 3.0, '#ffd694', '#f0a050', '#3f7aa8', 2.1, 3.3, seed=6); tiem(4.7, -5.5, 3.0, '#ffc49c', '#5fb0b8', '#2f7f9c', 2.2, 3.4, seed=7); W.awning(-4.6, 1.72, -5.55, 1.3, .5, HO, CR, .22, 6) if 0 else None
keo(-1.95, -3.35, 1.9, .055, DO, -.36); keo(1.95, -3.35, 1.9, .055, XA, .36); W.lantern(-2.31, 1.72, -3.35, .12, YE); W.lantern(2.31, 1.72, -3.35, .12, HO)
bunting((-1.95,2.02,-3.35), (TX-.5,2.75,TZ+.4), 9, .2); bunting((1.95,2.02,-3.35), (TX+.5,2.75,TZ+.4), 9, .2)
cupcay(-5.0, -1.25, 1.05, '#6cb8c8'); shr(W, 5.0, -1.35, .44, fl='#f8c0d0'); W.tree(-6.3, -3.4, 1.1); dua(6.0, -3.3, 1.1); dua(2.0, -7.6, 1.2); shr(W, -4.2, -.85, .36, fl='#f8c0d0'); shr(W, 6.0, -1.0, .42, fl='#ffe28a'); shr(W, 4.15, -.95, .34, fl='#f49ab4')
pass
# ═════ c · đài phun nước bánh vòng
W.zone('c'); GX = 1.05
W.paving(-4.2, 4.4, -4.4, -.12, 'paving', '#fdecd8'); gia_sach(W, GX, -1.55, wood_=('#c08a60', '#8a5c4c'), kieu='go')
QX, QZ = -1.75, -3.05
W.add(lathe(curve([(0,.0), (1.16,0), (1.20,.10), (1.14,.30), (1.22,.38), (1.10,.42), (1.02,.36), (1.0,.24), (0,.24)], 3), (QX,0,QZ)), lambda P, n: mix('#f0d8c0', '#fff8ea', ss(n[:,1]*.6+n[:,2]*.4, -.3, .8)), 'stone', res=.55); W.add([cyl((QX,.24,QZ), (QX,.31,QZ), 1.02, n=32)], lambda P, n: mix('#4fb4d8', '#b4ecf4', ss(np.hypot(P[:,0]-QX, P[:,2]-QZ), .3, 1.0)), 'trim', res=.9, bake=False)
W.add([el((QX+1.17*math.cos(a),.22,QZ+1.17*math.sin(a)), .09,.075,.07) for a in np.linspace(.0, math.pi, 11)], [HO, YE][0], res=.35)
W.cyl((QX,.24,QZ), .30, .26, CR, prof='stone', r2=.22)
W.add([torus((QX,1.12,QZ), .44, .235, 'z', 28, 10)], lambda P, n: mix('#d8904c', '#f4c07c', ss(n[:,1]+n[:,2]*.4, -.6, .8)), 'trim', res=.95)
W.add([torus((QX,1.12,QZ+.065), .44, .215, 'z', 28, 10)], lambda P, n: mix('#ee6c94', '#ffb4cc', ss(n[:,1]*.6+n[:,2]*.5, -.4, .9)), 'trim', res=.95)      # lớp kem hồng
rr = np.random.default_rng(3); SP = [(rr.uniform(0, 6.28), rr.uniform(-.13, .13), rr.uniform(0, 3.1)) for _ in range(46)]
for i, c in enumerate((YE, '#5ab0d8', CR, '#7ccc84')): W.add([khoanh((QX+(.44+q)*math.cos(a)-.028*math.cos(b), 1.12+(.44+q)*math.sin(a)-.028*math.sin(b), QZ+.065+math.sqrt(max(.0, .215**2-q*q))+.004), (QX+(.44+q)*math.cos(a)+.028*math.cos(b), 1.12+(.44+q)*math.sin(a)+.028*math.sin(b), QZ+.065+math.sqrt(max(.0, .215**2-q*q))+.004), .014, 5) for a, q, b in SP[i::4]], c)
for s in (-1, 1):      # nước chảy thành vòng cung hai bên và hai vòi nhỏ
    W.add([ong([(QX+s*(.10+.80*t), 1.80+.34*math.sin(math.pi*min(1, t*1.05)*.9)*(1-t*.2)-1.50*t*t, QZ+.10) for t in np.linspace(0, 1, 11)], .030)], '#c8f0f8', 'trim', bake=False); W.add([ell((QX+s*.90,.33,QZ+.10), .13,.03,.10)], '#ffffff', res=.4, bake=False)
W.add([ell((QX,1.84,QZ), .09,.06,.09)], '#e4f8fc', res=.4, bake=False); W.block(QX, QZ, 1.22); W.clear(QX-1.3, QX+1.3, QZ-1.3, QZ+1.3)
vong(QX, QZ, ((1.44,1.52,'#ee8a74'), (1.58,1.80,('#8cccd4','#fff6e6'))), 40)
tiem(3.6, -5.5, 3.1, '#ffe6b0', '#6cb4c4', '#d8607c', 2.15, 3.35, seed=8); tiem(-5.6, -5.2, 2.8, '#f8ccd0', '#58a8b4', '#3f7aa8', 2.05, 3.25, seed=9)
# xe kem đẩy
KX, KZ = 4.35, -2.75; W.box((KX,.46,KZ), (.95,.42,.52), '#6cc0c8', 'wood'); W.box((KX,.69,KZ), (1.05,.05,.62), CR, 'trim'); [W.add([torus((KX+s*.26,.20,KZ+.30), .16,.028,'z',16,5)], '#2f5f80', res=.5) for s in (-1,1)]; [W.add([cap((KX+s*.44,.70,KZ-.2), (KX+s*.44,1.62,KZ-.2), .022)], CR, 'trim', res=.35) for s in (-1,1)]
W.awning(KX, 1.84, KZ-.35, 1.24, .82, HO, CR, .20, 6); W.add([cap((KX-.30+.30*k,.72,KZ+.05), (KX-.30+.30*k,.86,KZ+.05), .02, .055) for k in range(3)], '#e8a864', res=.35); [W.add([ball((KX-.30+.30*k,.93,KZ+.05), .075)], c, res=.4) for k, c in enumerate((HO, CR, '#8cd07c'))]; W.block(KX, KZ, .55, .34); W.clear(KX-.7, KX+.7, KZ-.5, KZ+.5)
W.add([ell((KX+.24*(k-1),.48,KZ+.262), .08,.08,.015) for k in range(3)], YE, res=.4)
keo(-3.75, -2.0, 1.85, .055, DO, .36); W.lantern(-3.39, 1.66, -2.0, .12, YE); keo(3.15, -3.35, 1.85, .055, XA, -.36); W.lantern(2.79, 1.66, -3.35, .12, HO); bulbline(W, (-3.75,2.0,-2.0), (.2,2.5,-4.2), 7, .3); bulbline(W, (.2,2.5,-4.2), (3.15,2.0,-3.35), 6, .25)
W.add([cap((.2,0,-4.2), (.2,2.52,-4.2), .035)], CR, 'trim', res=.4); W.block(.2, -4.2, .08); pt(W, .2, -4.0, .20, .3, '#3f86a8', fl='#ffd85a')
cupcay(-4.75, -1.35, 1.0, HO); shr(W, 5.6, -1.4, .46, fl='#f49ab4'); W.tree(-6.6, -3.0, 1.1); W.tree(6.4, -3.2, 1.15); dua(-2.4, -6.9, 1.1); shr(W, -5.8, -1.0, .42, fl='#ffe28a'); shr(W, 4.9, -.92, .34, fl='#f8c0d0'); pt(W, 3.55, -.62, .18, .28, CO, fl='#ffe28a') if 0 else None
W.zone('all', 0); W.water(-26, 26, -47, -9.6, y=-.16, shore=2.2); forest_dry(W, .7, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
