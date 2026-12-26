import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch27/src/_raw/props')
RE, CR, TE, YE, OR, BL = '#e8604c', '#fff6e4', '#2f8c98', '#ffc84a', '#f0884a', '#3c80a6'
def ong(name, C, r, col, m=9, taper=None, flip=True):   # ống trơn chạy theo một đường cong
    C = np.array(C, float); n = len(C); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; up = np.array([0, .25, 1.]); A_ = np.cross(T, up); A_ /= np.linalg.norm(A_, axis=1)[:, None]; B_ = np.cross(T, A_); R_ = r*(taper(np.linspace(0, 1, n)) if taper else np.ones(n))
    def g(U, V_): i = np.clip(np.round(U*(n-1)).astype(int), 0, n-1); q = V_*2*math.pi; return C[i]+(A_[i]*np.cos(q)[:, None]+B_[i]*np.sin(q)[:, None])*R_[i][:, None]
    return grid(name, g, n, m, col, flip=flip)
@P('gan', elev=60, azim=-60)   # tấm gân vai, cùng không gian với bạn hải âu
def f():
    c = lambda P_, n: mix('#f5781c', '#ffc83c', ss(np.sin(np.arctan2(P_[:, 0]-.006, .02)*9), -.5, .7)); out = []
    for s, nm in ((1, 'ga'), (-1, 'gb')): out.append(([cap((-.008, .1560, s*.006), (-.002, .1535, s*.040), .0098, .0082), cap((.014, .1575, s*.006), (.012, .1555, s*.040), .0098, .0082), cap((-.002, .1535, s*.040), (.006, .1560, s*.088), .0082, .0040), cap((.012, .1555, s*.040), (.012, .1575, s*.088), .0082, .0040)], c)); out.append((ell((.005, .1580, s*.034), .0170, .0085, .0140), '#ff8a2c'))
    return sculpt('gan', out, .0026, tris_max=2200)
for k, c in enumerate((RE, TE, OR)):
    @P(f'thanh{k+1}', elev=14, azim=-14)   # cây gậy đo dài một mét, năm khúc màu xen trắng
    def f(c=c, k=k):
        X = np.linspace(-.36, .36, 6); out = []
        for i in range(5): out.append(ong(f'k{i}', [(x, 0, 0) for x in np.linspace(X[i], X[i+1], 3)], .030, (lambda P_, n, q=(c if i % 2 == 0 else '#fffaf0'): mix(q, '#ffffff', ss(n[:, 1], .5, 1)*.35)), 13))
        for s in (-1, 1): out.append(sculpt('nut', [(ell((s*.36, 0, 0), .010, .031, .031), c)], .005, tris_max=160))
        return fuse('thanh', out, (0, 0, 0))
def chu(nm, L, r, c):
    @P(nm, elev=6, azim=0)
    def f(): return sculpt(nm, [([cap(a, b, r, r) for a, b in zip(L[:-1], L[1:])], lambda P_, n: mix(c, '#fff0b0', ss(n[:, 1]+n[:, 2]*.4, .1, 1.1)))], .009, tris_max=1100)
chu('so1', [(-.07, .27, 0), (.02, .34, 0), (.02, 0, 0)], .034, OR); chu('so2', [(-.09, .25, 0), (-.05, .32, 0), (.02, .34, 0), (.08, .30, 0), (.085, .24, 0), (.04, .16, 0), (-.09, .02, 0), (.10, .02, 0)], .034, OR)
@P('chong', elev=8, azim=-30)   # chong chóng cầm tay trên cây sào
def f():
    out = [sculpt('can', [(cap((0, -1.9, 0), (0, .0, 0), .024, .020), stripes(CR, TE, 7) if 0 else (lambda P_, n: np.where((np.sin(P_[:, 1]*16) > 0)[:, None], hexrgb(CR), hexrgb(TE)))), (cap((0, 0, -.02), (0, 0, .055), .014, .014), '#8c6a58')], .012, tris_max=900)]
    bl = []
    for k in range(6):
        a = k*math.pi/3; d = np.array([math.cos(a), math.sin(a), 0]); t = np.array([-math.sin(a), math.cos(a), 0]); p = d*.15+t*.035; bl.append(([ell((p[0], p[1], .062), .125, .050, .013, (24, 0, math.degrees(a)))], (RE, YE, '#4aa8dc', '#f07ab0', '#58b88c', OR)[k]))
    out.append(sculpt('canh', bl+[(ell((0, 0, .066), .034, .034, .026), CR)], .0085, tris_max=2600, pivot=(0, 0, .062))); return out
LOP = [(.42, .60, .017), (.95, .80, .025), (1.55, 1.0, .036), (2.15, 1.2, .047)]   # cao, dài, dày của mỗi luồng gió
@P('gio', elev=6, azim=0)   # dải gió: sát nước mảnh và chậm, trên cao dày và nhanh; thổi về phía -x
def f():
    out = []
    for i, (y, L, w) in enumerate(LOP):
        for j in range(3):
            x = np.linspace(.5, -.42, 26)*L; C = [(q, .05*L*math.sin(q/L*7.0), 0) for q in x]; a0 = np.linspace(0, 1.55*math.pi, 13)
            c = lambda P_, n, i=i: mix(('#a8dcec', '#6cc0e4', '#3c9cdc', '#2478c8')[i], '#f2fcff', ss(n[:, 1]+n[:, 2]*.3, .1, 1.2)*.75)
            e = C[-1]; h = w*3.0; b = ong(f'b{i}{j}', C, w, c, 8, lambda t: np.clip(t*5, .08, 1)*(.55+.45*t)); tip = grid(f't{i}{j}', lambda U, V_, e=e, h=h: np.stack([e[0]+.02-U*h*1.5, e[1]+h*.92*(1-U)*np.sin(V_*2*math.pi), h*.45*(1-U)*np.cos(V_*2*math.pi)], 1), 7, 13, c, flip=True); tip2 = grid(f'u{i}{j}', lambda U, V_, e=e, h=h: np.stack([np.full(len(U), e[0]+.02), e[1]+h*.92*U*np.sin(V_*2*math.pi), h*.45*U*np.cos(V_*2*math.pi)], 1), 3, 13, c, flip=True); out.append(fuse(f'g{i}{j}', [b, tip, tip2], (0, 0, 0)))
    return out
AX, AY, AZ, DE = 1.55, .66, .55, .95
def loop(f): return (AX*math.cos(f), AY*math.cos(f-DE), AZ*math.sin(f))
@P('vong', elev=10, azim=0)   # vệt đường lượn: leo (cam), ngoặt (vàng), lao (xanh), ngoặt (vàng)
def f():
    F0 = math.pi+DE; out = []
    for nm, a, b, c0, c1 in (('leo', 0, .30, '#ff7a3c', '#ffc890'), ('ngoat1', .30, .54, '#ffc02c', '#fff0a0'), ('lao', .54, .80, '#2f8ce0', '#bfe6ff'), ('ngoat2', .80, 1.0, '#ffc02c', '#fff0a0')):
        out.append(ong(nm, [loop(F0+2*math.pi*t) for t in np.linspace(a+.012, b-.012, 34)], .030, lambda P_, n, c0=c0, c1=c1: mix(c0, c1, ss(n[:, 1]+n[:, 2]*.3, .0, 1.1)), 9, lambda t: np.clip(np.minimum(t, 1-t)*14, .25, 1)))
    return out
@P('song', elev=16, azim=0)   # ba hàng sóng của sân gió
def f():
    out = []
    for i, (z, H, X, c) in enumerate(((-.62, .30, 2.15, '#2a78ac'), (0, .24, 2.36, '#3490b8'), (.60, .17, 2.12, '#4aa8c0'))):
        def g(U, V_, z=z, H=H, X=X, i=i):
            x = (U-.5)*2*X; k = np.sqrt(np.clip(1-(x/X)**2*.92, .06, 1)); h = H*k*(.60+.40*np.cos(x*4.6+i*2.1)); a = V_*math.pi; return np.stack([x-.10*np.sin(a)*h/H, -.03+h*np.sin(a)**1.25, z+.26*np.cos(a)*k], 1)
        def col(P_, n, H=H, c=c, i=i): t = P_[:, 1]/(H*1.0); k = mix(c, '#8cdce4', ss(t, .25, .85)); return over_(k, ss(P_[:, 1]-H*(.60+.40*np.cos((P_[:, 0]+.08)*4.6+i*2.1))*.86, -.012, .012)*ss(np.cos((P_[:, 0]+.08)*4.6+i*2.1), .1, .5))
        out.append(grid(f'r{i+1}', g, 72, 13, col, flip=False))
    return out
def over_(k, m): m = np.clip(m, 0, 1)[:, None]; return k*(1-m)+hexrgb('#fdffff')*m
@P('tuigio', elev=8, azim=0)   # túi gió bay về phía -x, gốc ở miệng túi
def f():
    sk = lambda P_, n: np.where((np.floor(P_[:, 0]/.13) % 2 == 0)[:, None], hexrgb('#ff7a3c'), hexrgb(CR)); a = [(0, 0), (-.26, -.02), (-.52, -.06)]; R_ = (.105, .085, .062); out = []
    for k in range(2):
        def g(U, V_, k=k): x = a[k][0]+(a[k+1][0]-a[k][0])*U; y = a[k][1]+(a[k+1][1]-a[k][1])*U; r = R_[k]+(R_[k+1]-R_[k])*U; q = V_*2*math.pi; return np.stack([x, y+r*np.sin(q), r*np.cos(q)], 1)
        out.append(grid(f'tui{k+1}', g, 7, 17, sk, flip=False)); 
    return [fuse('tui', out+[sculpt('vanh', [(ring((0, 0, 0), .105, .012, 'x'), TE)], .008, tris_max=500)], (0, 0, 0))]
@P('choc', elev=24, azim=-20)   # chén gió: ba chén nửa quả cầu quay quanh trục đứng
def f():
    s = [(cyl((0, -.06, 0), (0, .05, 0), .026, .022), '#5a6c8c')]
    for k in range(3): a = k*2*math.pi/3; c, z = math.cos(a), math.sin(a); s += [(cap((0, .02, 0), (c*.20, .02, z*.20), .010, .010), '#5a6c8c'), (ell((c*.235, .02, z*.235), .060, .060, .060), (RE, YE, '#4aa8dc')[k])]
    return sculpt('choc', s, .008, tris_max=1500)
@P('bong', elev=4, azim=-10)   # bóng thời tiết mang hộp máy đo
def f(): return sculpt('bong', [(ell((0, .62, 0), .30, .34, .30), lambda P_, n: mix(mix('#ff9a5c', '#fff2dc', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*4), -.15, .15)), '#ffffff', ss(n[:, 1]+n[:, 0]*.3, .7, 1.2)*.6)), (cap((0, .29, 0), (0, -.12, 0), .007), '#8c7a78'), (box((0, -.17, 0), .062, .055, .050, .012), CR), (box((0, -.17, .046), .034, .026, .010, .004), TE)], .012, tris_max=1700)
@P('phao', elev=10, azim=-14)
def f(): return sculpt('phao', [(ring((0, .17, 0), .125, .044, 'z'), lambda P_, n: np.where((np.abs(((np.arctan2(P_[:, 1]-.17, P_[:, 0])/(math.pi/2)+.5) % 1)-.5) < .17)[:, None], hexrgb(CR), hexrgb(RE)))], .008, tris_max=1200)
def khan(name, c0, c1):
    @P(name, elev=10, azim=0)
    def f():
        T = lambda P_, n: mix(c0, c1, ss(np.sin(np.arctan2(P_[:, 0], P_[:, 2])*9), .35, .6)); vat = lambda P_, n: mix(c0, c1, np.maximum(ss(np.sin(P_[:, 1]*95), .45, .7), ss(-P_[:, 1], .150, .156)))
        pr = [(ell((math.sin(a)*.094, .004+.006*math.sin(a*3), math.cos(a)*.088), .034, .036, .034), T) for a in np.linspace(0, 2*math.pi, 19)[:-1]]
        return sculpt(name, pr+[(ell((-.045, -.008, .112), .034, .034, .026), c0), (box((-.075, -.070, .118), .030, .075, .012, .010, (6, 0, -24)), vat), (box((-.030, -.074, .112), .026, .062, .011, .010, (8, 0, -14)), vat)], .0068, tris_max=1900)
khan('khan1', '#3c80a6', '#ffe0a0'); khan('khan2', '#3fa090', '#fff0c8')
@P('hoada', elev=8, azim=-20)   # cành san hô bé xíu, mối dẫn sang chương sau
def f():
    r = np.random.RandomState(5); s = []
    def nh(p, d, L, w, k): 
        e = p+d*L; s.append(cap(tuple(p), tuple(e), w, w*.8)); 
        if k == 0: s.append(ell(tuple(e), w*1.1, w*1.1, w*1.1)); return
        for q in (-1, 1): a = q*r.uniform(.35, .65); v = np.array([d[0]*math.cos(a)-d[1]*math.sin(a), d[0]*math.sin(a)+d[1]*math.cos(a), r.uniform(-.3, .3)]); nh(e, v/np.linalg.norm(v), L*.72, w*.8, k-1)
    nh(np.array([0, 0, 0.]), np.array([0, 1., 0]), .085, .018, 3); return sculpt('hoada', [(s, lambda P_, n: mix('#f0607c', '#ffc8c0', ss(P_[:, 1], .05, .28)))], .0062, tris_max=2600)
P.run()
