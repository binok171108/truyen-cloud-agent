import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch14/src/_raw/props'); R = random.Random(14)
def ong(name, pts, rad, col, m=6, ang=(0, 2*math.pi), flip=False, n=None):   # ống theo đường cong; rad = hàm(t) hoặc số; ang = phần vòng tròn được vẽ
    Q = np.array(curve(pts, n or 5), float); k = len(Q); T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; A_ = np.cross(T, [0, 0, 1.]); A_ /= np.linalg.norm(A_, axis=1)[:, None]; B_ = np.cross(A_, T); rf = rad if callable(rad) else (lambda t: rad+0*t); full = ang[1]-ang[0] > 6.28
    def g(U, V_): i = np.round(V_*(k-1)).astype(int); a = ang[0]+(ang[1]-ang[0])*U; r = rf(V_); return Q[i]+(A_[i]*np.cos(a)[:, None]+B_[i]*np.sin(a)[:, None])*r[:, None]
    return grid(name, g, m if full else np.linspace(0, 1, m), np.linspace(0, 1, k), col, flip=flip, wrap=full)
def soi_(x, z, L, r, lean=.12, n=3, y=0, tw=0):   # một sợi lông đứng, ngọn nhọn, hơi cong
    a = R.uniform(-.4, .4)+tw; dx, dz = L*(lean+R.uniform(-.05, .05))*math.cos(a), L*lean*math.sin(a); return [(x, y, z), (x+dx*.15, y+L*.35, z+dz*.15), (x+dx*.5, y+L*.7, z+dz*.5), (x+dx, y+L, z+dz)]
nhon = lambda r: (lambda t: r*(1-t**2.2)*.94+r*.06)
sang = lambda P_, n: mix(mix('#c9d9ea', '#fffdf6', ss(n[:, 0]*.5+n[:, 1]*.3+n[:, 2]*.7, -.5, .6)), '#fff1cf', ss(nz3(P_, 9, 2), .1, .8)*.45)
@P('lopngoai', elev=12, azim=-24)   # lông ngoài dài 15, gốc trên da
def f():
    L = 15*.0168; o = []; nx, nz = 14, 8
    for i in range(nx):
        for j in range(nz): x = -.222+.444*(i+R.uniform(.15, .85))/nx; z = -.112+.224*(j+R.uniform(.15, .85))/nz; o.append(ong('h', soi_(x, z, L*R.uniform(.84, 1), .0045, .16), nhon(.0064), sang, 4, n=2))
    return fuse('long', o, (0, 0, 0))
def sup(t): return .165*(1-t**1.8)+.012
@P('soi', elev=6, azim=0)   # sợi lông khổng lồ: vỏ trong mờ, ruột rỗng; nửa đầu mở cửa sổ nhìn vào
def f():
    pts = [(-1.10, .34, .10), (-.72, .50, .06), (-.28, .74, .0), (.18, .96, -.04), (.62, 1.12, -.08), (1.02, 1.22, -.10)]; Q = np.array(curve(pts, 6), float); k = len(Q); h = int(k*.56); a0, a1 = math.radians(-6), math.radians(130)   # cửa sổ hướng về máy quay
    vo = lambda P_, n: mix('#8cd0f0', '#f4fdff', ss(n[:, 1]+n[:, 2]*.4, -.3, 1)); s0 = lambda t: sup(t*(h-1)/(k-1)); s1 = lambda t: sup((h-1+t*(k-h))/(k-1)); qa, qb = [tuple(p) for p in Q[:h]], [tuple(p) for p in Q[h-1:]]
    def duong(pp, rf, col, m, ang, flip=False, name='g'):
        QQ = np.array(pp, float); kk = len(QQ); T = np.gradient(QQ, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; A_ = np.cross(T, [0, 0, 1.]); A_ /= np.linalg.norm(A_, axis=1)[:, None]; B_ = np.cross(A_, T); full = ang[1]-ang[0] > 6.28
        def g(U, V_): i = np.round(V_*(kk-1)).astype(int); a = ang[0]+(ang[1]-ang[0])*U; r = rf(V_); return QQ[i]+(A_[i]*np.cos(a)[:, None]+B_[i]*np.sin(a)[:, None])*r[:, None]
        return grid(name, g, m if full else np.linspace(0, 1, m), np.linspace(0, 1, kk), col, flip=flip, wrap=full), (lambda i, a, r: tuple(QQ[i]+(A_[i]*math.cos(a)+B_[i]*math.sin(a))*r))
    v1, pt = duong(qa, s0, vo, 16, (a1, a0+2*math.pi)); v2, _ = duong(qb, s1, vo, 20, (0, 2*math.pi)); v3, _ = duong(qa, s0, vo, 16, (a1, a0+2*math.pi), True)
    out = [fuse('glassyvo', [v1, v2])]
    lo = lambda t: s0(t)*.60; r1, pi_ = duong(qa, lo, lambda P_, n: mix('#1f5f94', '#4a9ccc', ss(P_[:, 1]*.6+nz3(P_, 14)*.4, .1, .8)), 16, (a1, a0+2*math.pi), True); out.append(fuse('ruot', [r1])); ed = []
    for a in (a0, a1):   # hai mép vỏ dày
        N_ = h; f_ = lambda U, V_, a=a: np.array([pt(int(round(v*(N_-1))), a, float(s0(np.array(v)))*(.60+.42*u)) for u, v in zip(U, V_)]); c = lambda P_, n: mix('#e4f6ff', '#ffffff', ss(nz3(P_, 30), -.3, .5)); ed += [grid('e', f_, [0, 1], np.linspace(0, 1, N_), c, wrap=False), grid('e', f_, [0, 1], np.linspace(0, 1, N_), c, wrap=False, flip=True)]
    f_ = lambda U, V_: np.array([pt(0, a1+(a0+2*math.pi-a1)*u, float(s0(np.array(0.)))*(.60+.42*v)) for u, v in zip(U, V_)]); ed += [grid('e', f_, np.linspace(0, 1, 18), [0, 1], '#ffffff', wrap=False), grid('e', f_, np.linspace(0, 1, 18), [0, 1], '#e4f6ff', wrap=False, flip=True)]
    f_ = lambda U, V_: np.array([pt(h-1, a0+(a1-a0)*u, float(s0(np.array(1.)))*(.60+.42*v)) for u, v in zip(U, V_)]); ed += [grid('e', f_, np.linspace(0, 1, 10), [0, 1], '#ffffff', wrap=False), grid('e', f_, np.linspace(0, 1, 10), [0, 1], '#e4f6ff', wrap=False, flip=True)]
    out.append(fuse('mep', ed)); ax = lambda i: Q[i]
    for j, (i, r) in enumerate(((3, .034), (7, .028), (10, .038), (13, .024))): out.append(sculpt(f'khi{j+1}', [(ball(tuple(ax(i)), r), lambda P_, n: mix('#bfe8fa', '#ffffff', ss(n[:, 1]+n[:, 2]*.5, -.2, .9)))], r/5, tris_max=160, pivot=tuple(ax(i))))
    L2 = [pt(i, math.radians(62), 0) for i in range(h, 1)] ; tip = tuple(Q[-1]); out.append(sculpt('ngon', [([cap(tuple(Q[-3]), tip, .030, .010)], '#ffffff')], .009, tris_max=160)); return out
@P('chum', elev=6, azim=0)   # gom sợi: c1..c6 là nhúm sợi trong mờ, trang là cả bó dày nhìn thành trắng
def f():
    out = [sculpt('de', [(cyl((0, -.06, 0), (0, .02, 0), .34, .30), lambda P_, n: mix('#5aa8d0', '#e8f8ff', ss(n[:, 1], .2, .9)))], .02, tris_max=500)]; tr = lambda P_, n: mix('#9cd4f0', '#ffffff', ss(n[:, 0]*.6+n[:, 2]*.6, -.3, .9))
    for k in range(6):
        a = math.pi*2*k/6+.4; cx, cz = math.cos(a)*.13, math.sin(a)*.11; o = []
        for i in range(7): b = i*.9; o.append(ong('h', soi_(cx+math.cos(b)*.07, cz+math.sin(b)*.06, R.uniform(.80, .98), .016, .14, tw=a), nhon(.0165), tr, 6, n=2))
        out.append(fuse(f'glassyc{k+1}', o, (cx, 0, cz)))
    o = []
    for i in range(104): r = .225*math.sqrt((i+.5)/104); b = i*2.39996; o.append(ong('h', soi_(math.cos(b)*r, math.sin(b)*r*.85, R.uniform(.78, .98)*(1.05-.5*r), .02, .06+r*1.5, tw=b), nhon(.0215), sang, 4, n=2))
    out.append(fuse('trang', o, (0, 0, 0))); return out
@P('nhietke', elev=6, azim=0)
def f():
    b = [(box((0, .42, -.03), .13, .42, .022, .05), lambda P_, n: mix('#3c80a6', '#5aa8c8', ss(P_[:, 1], .1, .8))), (cap((0, .16, 0), (0, .70, 0), .040), '#f4fbff'), (ball((0, .12, .01), .072), '#e8503c')]+[(box((.082, .24+.09*k, -.004), .022, .006, .006, .003), '#fff6e0') for k in range(6)]+[(star_ := (extr(star(.05, .026, 8), .02, (-.0, .80, .0)), '#ffc83c'))]
    b += [([cap((-.082+.03*math.cos(a), .25+.03*math.sin(a), 0), (-.082-.03*math.cos(a), .25-.03*math.sin(a), 0), .006) for a in (0, 1.05, 2.1)], '#d8f2ff')]
    return [sculpt('bang', b, .010, tris_max=2200), sculpt('cot', [(cap((0, .13, .03), (0, .66, .03), .022), '#e8503c')], .007, tris_max=260, pivot=(0, .13, .03))]
@P('am')   # hơi ấm: năm đốm cam trước mặt cắt
def f(): return [sculpt(f'b{k+1}', [([ell((-.19+.095*k, 0, 0), .019, .019, .019), cap((-.19+.095*k, .010, 0), (-.19+.095*k, .036, 0), .013, .003)], lambda P_, n: mix('#ff7a2c', '#ffd45a', ss(P_[:, 1], -.012, .03)))], .0042, tris_max=300, pivot=(-.19+.095*k, 0, 0)) for k in range(5)]
def khan(name, c0, c1):
    @P(name, elev=10, azim=0)
    def f():
        T = lambda P_, n: mix(c0, c1, ss(np.sin(np.arctan2(P_[:, 0], P_[:, 2])*9), .35, .6)); vat = lambda P_, n: mix(c0, c1, np.maximum(ss(np.sin(P_[:, 1]*95), .45, .7), ss(-P_[:, 1], .150, .156)))
        pr = [(ell((math.sin(a)*.094, .004+.006*math.sin(a*3), math.cos(a)*.088), .034, .036, .034), T) for a in np.linspace(0, 2*math.pi, 19)[:-1]]
        return sculpt(name, pr+[(ell((.045, -.008, .112), .034, .034, .026), c0), (box((.052, -.085, .118), .030, .080, .012, .010, (6, 0, 6)), vat), (box((.012, -.070, .112), .026, .062, .011, .010, (8, 0, -8)), vat)], .0068, tris_max=1900)
khan('khan1', '#2f8f9c', '#fff0c8'); khan('khan2', '#e8604c', '#ffd98a')
@P('vienda', elev=20, azim=-24)   # khối đá trong
def f():
    a = .15; e = [cap((s*a, t*a+a, u*a), (s2*a, t2*a+a, u2*a), .011) for s, t, u, s2, t2, u2 in [(-1, -1, 1, 1, -1, 1), (-1, 1, 1, 1, 1, 1), (-1, -1, -1, 1, -1, -1), (-1, 1, -1, 1, 1, -1), (-1, -1, 1, -1, 1, 1), (1, -1, 1, 1, 1, 1), (-1, -1, -1, -1, 1, -1), (1, -1, -1, 1, 1, -1), (-1, -1, -1, -1, -1, 1), (1, -1, -1, 1, -1, 1), (-1, 1, -1, -1, 1, 1), (1, 1, -1, 1, 1, 1)]]
    return [sculpt('glassykhoi', [(box((0, a, 0), a, a, a, .02), '#a8e0f8')], .02, tris_max=300), sculpt('canh', [(e, '#e8faff'), (cap((-.07, .10, .14), (.03, .22, .14), .005), '#ffffff')], .006, tris_max=1500)]
@P('dabao', elev=20, azim=-24)   # đụn đá bào trắng tinh
def f():
    s = [(ell((0, .02, 0), .19, .13, .15), '#ffffff')]+[(ball((R.uniform(-.15, .15), R.uniform(.02, .10), R.uniform(-.11, .13)), R.uniform(.018, .034)), '#ffffff') for _ in range(34)]; return sculpt('dabao', [(p, lambda P_, n: mix('#b4d0ea', '#ffffff', ss(n[:, 1]+n[:, 2]*.4, -.4, .6))) for p, _ in s], .009, tris_max=2200, clay_amp=.004)
@P('bao', elev=24, azim=-24)   # bàn bào gỗ tay cầm xanh
def f(): return sculpt('bao', [(box((0, .025, 0), .13, .024, .075, .014), wood('#e0b078', '#a8704a')), (cap((-.07, .06, 0), (.07, .06, 0), .026), '#3c80a6'), (box((.0, .003, 0), .02, .005, .07, .002), '#d8e4ee')], .008, tris_max=900)
@P('chuV', elev=0, azim=0)   # đàn chim xa xếp chữ V, hướng +x
def f():
    s = []
    for k in range(9):
        i = k-3; x, y = -abs(i)*.50, i*.24+abs(i)*.10; w = (.10, -.03, .07)[k % 3]; s.append(([cap((x-.12, y, 0), (x+.16, y+.02, 0), .030, .016), cap((x, y+.01, .02), (x-.08, y+.12+w, .12), .030, .008), cap((x, y+.01, -.02), (x-.08, y+.10+w, -.12), .028, .008)], '#22305c'))
    return sculpt('chuV', s, .024, tris_max=2200)
@P('cuaso', elev=0, azim=0)   # ô kính cửa sổ sáng đèn
def f(): return sculpt('cuaso', [(box((0, 0, 0), .30, .27, .008, .004), lambda P_, n: mix('#ffb84c', '#fff0b4', ss(-np.hypot(P_[:, 0], P_[:, 1]-.05), -.32, 0)))], .02, tris_max=300)
P.run()
