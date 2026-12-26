import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch20/src/_raw/props')
BAM = wood('#e6c078', '#b98a4c'); CLAY = lambda P_, n: mix('#c8694c', '#f0a07c', ss(n[:, 1]*.6+nz3(P_, 9)*.5, -.5, .8))
def mesh_(name, V_, F_, col, ao=0):
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=ao, jitter=.02); shade_smooth(ob); vmat(ob, name); return ob
# ── bánh khô: miếng mỏng hơi trong, lấm tấm tôm hồng và hành xanh
def chip_col(a, b): return lambda P_, n: mix(a, b, ss(nz3(P_, 22)+n[:, 1]*.2, -.5, .7))
KHO, UOT, KIET = chip_col('#ffb070', '#ffd09a'), chip_col('#ee8248', '#f8a468'), chip_col('#ffe2b8', '#fff0d2')
def dom(yf, R, n, seed, r=.007, cols=('#e8553c', '#58a850', '#e8553c'), clip=0):   # đốm tôm hồng, hành xanh: lục giác nằm sát mặt bánh
    q = np.random.RandomState(seed); out = []
    for j, c in enumerate(cols):
        V_, F_ = [], []
        for k in range(n):
            a = q.uniform(0, 6.28); d = R*.86*math.sqrt(q.uniform(.02, 1)); x0, z0 = d*math.cos(a), d*math.sin(a); rr = r*q.uniform(.7, 1.3); e = q.uniform(.5, 1)
            if clip and x0*clip < .03: continue
            o = len(V_); x = np.array([x0+rr*math.cos(i*math.pi/3) for i in range(6)]); z = np.array([z0-rr*e*math.sin(i*math.pi/3) for i in range(6)]); y = yf(x, z)+.0016; V_ += list(zip(x, y, z)); F_.append(tuple(range(o, o+6)))
        if V_: out.append(mesh_('dom', [tuple(map(float, v)) for v in V_], F_, c))
    return out
def duoi(o):   # đốm cho mặt dưới: lật qua mặt phẳng ngang
    o.data.transform(Matrix.Scale(-1, 4, Vector((0, 0, 1)))); o.data.flip_normals(); return o
def dia_mong(name, R=.08, t=.006, col=KHO, warp=.006, pivot=None, c=(0, 0, 0), col2=None, nu=22, nd=5, seed=1):   # miếng mỏng nằm ngang, hai mặt
    def f(s):
        def g(u, v):
            a = u*2*math.pi; r = R*v*(1+.035*np.sin(a*3+1)+.02*np.sin(a*5)); x, z = r*np.cos(a), r*np.sin(a); return np.stack([c[0]+x, c[1]+t*s*np.sqrt(np.clip(1-v**6, 0, 1))+warp*np.sin(a*2)*v*v, c[2]+z], 1)
        return g
    yf = lambda x, z: t+warp*np.sin(np.arctan2(z, x)*2)*(np.hypot(x, z)/R)**2; ds = dom(yf, R, nd, seed, R*.075); ds += [duoi(o) for o in dom(yf, R, nd+2, seed+20, R*.075, ('#e8553c', '#58a850', '#5cb8ec'))] if col2 else []; [o.data.transform(Matrix.Translation(B(c))) for o in ds]
    return fuse(name, [grid('t', f(1), nu, 5, col), grid('d', f(-1), nu, 4, col2 or col, flip=True)]+ds, pivot)
# ── bánh nở: trắng hồng, cong, mặt rỗ
def no_col(P_, n): return mix('#f6b890', '#fff2dc', ss(n[:, 1]*.55+n[:, 2]*.25+nz3(P_, 34)*.75, -.35, .75))
def phong(name, R=.18, th=.030, cong=.05, go=.016, seed=1, sc=20, pivot=None, c=(0, 0, 0), clip=None, nu=34, nv=10, nd=6):
    edge = lambda a: 1+.05*np.sin(a*2+seed)+.05*np.sin(a*5+seed*2)+.03*np.sin(a*8)
    def yy(x, z, s, v):
        q = np.stack([x, 0*x, z], 1); e = np.sqrt(np.clip(1-v**5, 0, 1)); return s*(th*e+go*(np.abs(nz3(q, sc, seed))*2-.5)*e)+cong*((x/R)**2*.9-(z/R)**2*.30)
    def f(s):
        def g(u, v):
            a = u*2*math.pi; r = R*v*edge(a); x, z = r*np.cos(a), r*np.sin(a)
            if clip: x = np.maximum(x, .004+.012*np.sin(z*70)) if clip > 0 else np.minimum(x, -.004+.012*np.sin(z*70))
            return np.stack([c[0]+x, c[1]+yy(x, z, s, v), c[2]+z], 1)
        return g
    ds = dom(lambda x, z: yy(x, z, 1, np.hypot(x, z)/R/edge(np.arctan2(z, x)))+.002, R, nd, seed+3, R*.05, clip=clip or 0); [o.data.transform(Matrix.Translation(B(c))) for o in ds]
    return fuse(name, [grid('t', f(1), nu, nv, no_col), grid('d', f(-1), nu, nv-4, no_col, flip=True)]+ds, pivot)
def giot(name, c, r, rot=0, lite=True):   # giọt nước xanh có đốm sáng
    def f(u, v):
        a = u*2*math.pi; o = v*math.pi; k = np.sin(o)*(1-.45*ss(-np.cos(o), .1, 1)); y = -np.cos(o)*(1+.35*ss(-np.cos(o), .1, 1)); return np.stack([c[0]+r*k*np.cos(a), c[1]+r*y, c[2]+r*.8*k*np.sin(a)], 1)
    return grid(name, f, 14, 10, lambda P_, n: mix(mix('#2f8ed0', '#6cc4f0', ss(n[:, 1]+nz3(P_, 9)*.2, -.7, .8)), '#ffffff', ss(-n[:, 0]*.6+n[:, 1]*.55+n[:, 2]*.55, .90, .97)), flip=True)
@P('banhvua')
def f(): a = dia_mong('kho', .085); b = phong('no', .17, .026, .05, .02, 2); return [a, b]
@P('banhuot')
def f(): a = fuse('kho', [dia_mong('k', .085, .009, UOT), giot('g', (.03, .020, .02), .016), giot('g', (-.035, .018, -.005), .013), giot('g', (.0, .018, -.045), .012), giot('g', (-.01, .018, .05), .012)]); b = phong('no', .105, .016, .012, .012, 5, 34); return [a, b]
@P('banhkiet')
def f(): a = dia_mong('kho', .085, .005, KIET, .013); b = phong('no', .092, .008, .018, .004, 7, 40, nu=22, nv=7); return [a, b]
@P('banhto', elev=52, azim=-10)
def f(): return phong('no', .18, .03, .06, .024, 3)
@P('banhkho', elev=60, azim=-10)
def f(): return dia_mong('kho', .1)
@P('robanh')
def f():   # rổ tre bánh khô xếp chồng
    w = lambda P_, n: mix('#e0b070', '#a8743f', ss(np.sin(P_[:, 1]*170)*np.sin(np.arctan2(P_[:, 2], P_[:, 0])*20), 0, .5)*.65)
    ro = sculpt('ro', [(lathe([(0, 0), (.17, 0), (.225, .075), (.24, .09), (.21, .09), (.17, .03), (0, .02)]), w), (ring((0, .088, 0), .228, .011), '#c88a4c')], .0072, tris_max=1100); out = [ro]
    for k in range(12): a = k*2.4; r = (.0 if k > 9 else .105); o = dia_mong(f'b{k}', .075, .006, KHO, .008, nu=16, c=(0, 0, 0)); o.data.transform(Matrix.Rotation(math.radians(24), 4, Vector((math.sin(a), math.cos(a), .2)))); o.data.transform(Matrix.Translation(B((r*math.cos(a), .072+.010*k, r*math.sin(a))))); out.append(o)
    return fuse('ro', out)
@P('chao')
def f():   # chảo dầu gang có hai quai, mặt dầu vàng
    p = [(0, 0), (.14, .0), (.29, .07), (.37, .16), (.385, .165), (.35, .16), (.27, .085), (.13, .02), (0, .02)]
    v = grid('chao', lambda u, w: (lambda q: np.stack([q[:, 0]*np.cos(u*2*math.pi), q[:, 1], q[:, 0]*np.sin(u*2*math.pi)], 1))(np.stack([np.interp(w, np.linspace(0, 1, 9), [a[k] for a in p]) for k in (0, 1)], 1)), 32, 9, lambda P_, n: mix('#48566e', '#8296b4', ss(n[:, 1]*.6+n[:, 2]*.5, -.4, 1)), flip=False)
    q = sculpt('quai', [([ring((s*.385, .165, 0), .055, .014, axis='y', n=12) for s in (-1, 1)], '#5a6c88')], .007, tris_max=420)
    dau = grid('dau', lambda u, w: np.stack([w*.325*np.cos(u*2*math.pi), .118+.003*np.sin(u*12+w*9), w*.325*np.sin(u*2*math.pi)], 1), 28, 6, lambda P_, n: mix('#f2ac34', '#ffdc78', ss(nz3(P_, 9)+.3*np.sin(np.hypot(P_[:, 0], P_[:, 2])*60), -.3, .7)))
    return [fuse('chao', [v, q]), dau]
@P('vot')
def f():   # vợt tre cán dài, gốc toạ độ ở giữa lòng vợt; cán về phía sau (tay cô Út)
    R = .27; st = [cap((x, .0, -math.sqrt(R*R-x*x)), (x, .0, math.sqrt(R*R-x*x)), .0055) for x in np.linspace(-.21, .21, 7)]+[cap((-math.sqrt(R*R-z*z), .004, z), (math.sqrt(R*R-z*z), .004, z), .0055) for z in np.linspace(-.21, .21, 7)]
    return sculpt('vot', [([ring((0, .012, 0), R, .013, n=28)], '#c88a4c'), (st, '#f0d090'), ([cap((0, .012, -.26), (0, .13, -.37), .016), cap((0, .13, -.37), (0, .34, -.86), .017)], BAM), ([cap((0, .30, -.77), (0, .345, -.87), .022)], '#e8604c')], .0068, tris_max=2300)
@P('mamno')
def f():   # mẹt tre đầy bánh nở, tràn ra ngoài
    out = [sculpt('met', [(lathe([(0, 0), (.27, 0), (.31, .03), (.32, .042), (.27, .016), (0, .012)]), lambda P_, n: mix('#f0cc8c', '#c8965a', (np.sin(P_[:, 0]*150)*np.sin(P_[:, 2]*150) > .1)*.5)), (ring((0, .036, 0), .313, .012), '#c88a4c')], .009, tris_max=900)]
    for k, (x, y, z, rx, rz) in enumerate([(-.17, .07, .06, 20, 14), (.17, .07, .05, 18, -16), (0, .08, -.13, -10, 0), (.0, .10, .12, 32, 4), (-.10, .16, -.04, 12, 22), (.12, .17, -.03, 8, -20), (.0, .23, .02, 24, 0)]):
        o = phong(f'b{k}', .135, .022, .035, .016, k+2, 24, nu=18, nv=6); o.data.transform((Matrix.Rotation(math.radians(rx), 4, 'X') @ Matrix.Rotation(math.radians(rz), 4, 'Y'))); o.data.transform(Matrix.Translation(B((x, y, z)))); out.append(o)
    return fuse('met', out)
@P('be')
def f(): return [phong('trai', .155, .026, .04, .018, 4, clip=-1, nu=26, nv=7, pivot=(-.05, 0, 0)), phong('phai', .155, .026, .04, .018, 4, clip=1, nu=26, nv=7, pivot=(.05, 0, 0))]
@P('batcun')
def f():   # bát bánh riêng của Cún Bơ
    b = lambda x, z, a: [cap((x-.035*math.cos(a), .085, z-.035*math.sin(a)), (x+.035*math.cos(a), .085, z+.035*math.sin(a)), .012)]+[ball((x+s*.04*math.cos(a)+q*.012*math.sin(a), .085, z+s*.04*math.sin(a)-q*.012*math.cos(a)), .015) for s in (-1, 1) for q in (-1, 1)]
    return sculpt('bat', [(lathe([(0, 0), (.10, 0), (.115, .03), (.10, .075), (.085, .075), (.09, .04), (0, .04)]), stripes('#4a94b0', '#fffaf0', 14, 1)), (b(-.03, .02, .5)+b(.035, -.015, -.7), '#d8965a')], .0056, tris_max=1200)
# ── sân phơi
@P('vi')
def f():   # vỉ tre và sáu miếng bánh đang phơi: mặt trên đã khô, mặt dưới còn ướt
    W_, D_ = .66, .36; sl = [box((0, 0, z), W_, .006, .013, .004) for z in np.linspace(-D_+.03, D_-.03, 11)]
    v = sculpt('vi', [(sl, '#f0d49a'), ([box((x, -.012, 0), .013, .008, D_, .004) for x in (-.6, -.3, 0, .3, .6)], '#d8aa64'), ([cap((-W_, .006, s*D_), (W_, .006, s*D_), .020) for s in (-1, 1)]+[cap((s*W_, .006, -D_), (s*W_, .006, D_), .020) for s in (-1, 1)], BAM)], .0105, tris_max=2300)
    wet = chip_col('#ffa864', '#ffc890')
    return [v]+[dia_mong(f'c{k}', .118, .007, KHO, .007, (x, .030, z), (x, .030, z), wet, 20, 4, k) for k, (x, z) in enumerate((x, z) for z in (-.165, .165) for x in (-.42, 0, .42))]
@P('mau')
def f():   # miếng bánh to dựng trên giá, năm giọt nước bay dần
    s = sculpt('gia', [([cap((-.13, .02, .05), (.13, .02, .05), .014), cap((-.11, .015, .05), (-.11, .015, -.14), .012), cap((.11, .015, .05), (.11, .015, -.14), .012), cap((-.11, .015, -.14), (-.09, .27, -.075), .012), cap((.11, .015, -.14), (.09, .27, -.075), .012), cap((-.12, .055, .065), (-.12, .02, .065), .012), cap((.12, .055, .065), (.12, .02, .065), .012)], BAM)], .007, tris_max=700)
    R = Matrix.Rotation(math.radians(68), 4, 'X'); T = Matrix.Translation(B((0, .235, -.005)))
    def put(o): o.data.transform(R); o.data.transform(T); return o
    k = put(dia_mong('banh', .205, .010, KHO, .010, nu=30)); a = math.radians(68); gs = []
    for i, (x, y) in enumerate(((-.10, .075), (.095, .09), (.0, -.10), (-.06, -.02), (.085, -.035))): c = (x, .235+y*math.sin(a)+.0*y, -.005-y*math.cos(a)+.032); gs.append(giot(f'g{i}', (0, 0, 0), .026)); gs[-1].location = B(c)
    return [s, k]+gs
@P('thuoc')
def f():   # thanh tre có mặt trời trượt: còn ướt, vừa khô, khô kiệt
    r = sculpt('ray', [([cap((-.80, .10, 0), (.80, .10, 0), .012)]+[cap((s*.80, 0, 0), (s*.80, .115, 0), .018) for s in (-1, 1)], BAM), ([box((-.533, .10, 0), .262, .016, .010, .008)], '#4aa0cc'), ([box((0, .10, 0), .262, .016, .010, .008)], '#6cb85c'), ([box((.533, .10, 0), .262, .016, .010, .008)], '#f08a5c')], .0088, tris_max=900)
    t = [(ell((0, .10, .022), .052, .052, .020), '#ffd23c')]+[([cap((.066*math.cos(a), .10+.066*math.sin(a), .022), (.088*math.cos(a), .10+.088*math.sin(a), .022), .010, .006) for a in np.linspace(0, 2*math.pi, 9)[:-1]], '#ff9a3c'), ([ell((s*.018, .108, .042), .006, .008, .004) for s in (-1, 1)]+[ell((0, .088, .042), .012, .005, .004)], '#7a4a3c')]
    return [r, sculpt('kim', t, .0052, tris_max=900, pivot=(0, .10, .022))]
@P('dia')
def f(): return grid('dia', lambda u, w: (lambda r, y: np.stack([r*np.cos(u*2*math.pi), y, r*np.sin(u*2*math.pi)], 1))(np.interp(w, np.linspace(0, 1, 7), [0, .10, .15, .185, .19, .14, .06]), np.interp(w, np.linspace(0, 1, 7), [.012, .012, .018, .034, .028, .006, 0])), 32, 19, lambda P_, n: mix('#fffdf8', '#4a9cc4', ss(np.hypot(P_[:, 0], P_[:, 2]), .158, .166)))
@P('quat')
def f():   # quạt lá buông
    pl = [(.185*math.sin(a)*(1+.03*math.cos(a*16)), .20-.20*math.cos(a)) for a in np.linspace(-math.pi, math.pi, 41)[:-1]]
    return sculpt('quat', [(extr(pl, .012), lambda P_, n: mix('#a8d070', '#e8f0a8', ss(np.sin(np.arctan2(P_[:, 0], P_[:, 1]+.03)*26), -.3, .6))), ([cap((0, -.17, 0), (0, .06, 0), .013)], BAM), (ring((0, .0, 0), .02, .009, axis='y', n=10), '#e8604c')], .0062, tris_max=1300)
# ── MÔ HÌNH KHỔNG LỒ: miếng bánh cắt dọc, 3 cột x 2 hàng ô bột; ô nở thì kéo cao, buồng hơi tròn ra
CW, CH, HZ, RR = .68, .60, .40, .15; HX = CW*1.5
RUOT = lambda P_, n: mix('#f7bb86', '#ffe0bc', ss(nz3(P_, 7)+nz3(P_, 18, 4)*.5, -.7, .8))
def da(P_, n): c = mix('#ee8450', '#ffb884', ss(nz3(P_, 5)*.6+n[:, 1]*.6, -.3, 1.)); c = mix(c, '#e2503c', ss(nz3(P_, 11, 3), .42, .50)*.7); return mix(c, '#58a854', ss(nz3(P_, 13, 9), .48, .55)*.85)
def tron(p):   # bo góc cả tấm bánh
    lo, hi = np.array([-HX+RR, RR, -HZ+RR]), np.array([HX-RR, 2*CH-RR, 99.]); c = np.clip(p, lo, hi); d = p-c; m = np.abs(d).max(1); l = np.maximum(np.linalg.norm(d, axis=1), 1e-9); return c+d*(m/l)[:, None]
def o_bot(i, r):
    x0, x1, y0, y1 = -HX+i*CW, -HX+(i+1)*CW, r*CH, (r+1)*CH; V_, F_, K_ = [], [], []
    def patch(fn, nu, nv, kind, fl):
        o = len(V_)
        for b in range(nv+1):
            for a in range(nu+1): V_.append(fn(a/nu, b/nv)); K_.append(kind)
        for b in range(nv):
            for a in range(nu): q = (o+b*(nu+1)+a, o+b*(nu+1)+a+1, o+(b+1)*(nu+1)+a+1, o+(b+1)*(nu+1)+a); F_.append(q[::-1] if fl else q)
    L = lambda a, b, t: a+(b-a)*t
    patch(lambda a, b: (L(x0, x1, a), L(y0, y1, b), HZ), 8, 5, 0, False)
    if r: patch(lambda a, b: (L(x0, x1, a), y1, L(HZ, -HZ, b)), 9, 6, 1, False)
    patch(lambda a, b: (x0, L(y0, y1, b), L(-HZ, HZ, a)), 6, 5, 1 if i == 0 else 0, False); patch(lambda a, b: (x1, L(y0, y1, b), L(HZ, -HZ, a)), 6, 5, 1 if i == 2 else 0, False)
    p = np.array(V_, float); p = tron(p); K_ = np.array(K_)
    if r: u, w = np.clip((p[:, 0]-(x0+x1)/2)/(CW/2), -1, 1), np.clip(p[:, 2]/HZ, -1, 1); p[:, 1] += .11*(np.clip(1-u*u, 0, 1)**.6)*(1-.7*w*w)*np.clip((p[:, 1]-y0)/CH, 0, 1)
    if i != 1: g = 1 if i else -1; p[:, 0] += g*.06*np.clip((p[:, 0]*g-(HX-CW))/CW, 0, 1)*np.clip(1-((p[:, 1]-y0)/CH*2-1)**2, 0, 1)
    return mesh_(f'o{i}{r}', p.tolist(), F_, lambda P_, n: np.where((K_ == 0)[:, None], RUOT(P_, n), da(P_, n))), ((x0+x1)/2, y0)
def day(name, lines, r, col, z=HZ-.002, pivot=None):   # búi dây tinh bột: gờ tròn nổi trên mặt cắt
    V_, F_ = [], []
    for L_ in lines:
        L_ = np.array(L_, float); o = len(V_); t = np.gradient(L_, axis=0); t /= np.maximum(np.linalg.norm(t, axis=1), 1e-9)[:, None]; n = np.stack([-t[:, 1], t[:, 0]], 1); m = len(L_)
        for k in range(m):
            w = r*(1 if 0 < k < m-1 else .35)
            for s, h in ((1, 0), (0, 1.5*w), (-1, 0)): V_.append((L_[k, 0]+n[k, 0]*w*s, L_[k, 1]+n[k, 1]*w*s, z+h))
        for k in range(m-1):
            for j in range(2): F_.append((o+k*3+j, o+k*3+j+1, o+k*3+3+j+1, o+k*3+3+j)[::-1])
    ob = mesh_(name, V_, F_, col); set_pivot(ob, pivot) if pivot else None; return ob
K0 = .36
def buong(name, c, R, seed):   # buồng hơi: vành dày nổi, lòng lõm tô bóng; bốn bọt con quanh
    def cr(cx, cy, R, nu, dp, a0):
        pr = [(0, .010), (.45, .012), (.74, .028), (.90, .085), (.98, .105), (1.07, .075), (1.13, -.02)]; q = [a for a, _ in pr]; h = [b for _, b in pr]
        def g(u, w): a = -u*2*math.pi; t = np.linspace(0, 1, len(pr)); rr = np.interp(w, t, q)*R; hh = np.interp(w, t, h)*dp; el_ = 1+.045*np.sin(a*3+a0)+.045*np.sin(a*2+a0*2); return np.stack([cx+rr*np.cos(a)*el_, cy+rr*np.sin(a)*el_, HZ+hh], 1)
        def col(P_, n):
            d = np.hypot(P_[:, 0]-cx, P_[:, 1]-cy)/R; y = (P_[:, 1]-cy)/R; hole = mix('#c0785c', '#f4bc90', ss(-y+.25*(P_[:, 0]-cx)/R, -.8, .9)); rim = mix('#fff0e0', '#ffffff', ss(np.sin(np.arctan2(P_[:, 1]-cy, P_[:, 0]-cx)*22), -.2, .6)); return mix(hole, rim, ss(d, .72, .88))
        return grid('b', g, nu, 7, col, flip=False)
    r = np.random.RandomState(seed); out = [cr(c[0], c[1], R, 24, 1., seed)]
    X0, Y0 = c[2], c[3]
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        rr = min(.085, (math.hypot(X0+sx*.33-c[0], Y0+sy*.29-c[1])-R*1.13)*.46)*r.uniform(.85, 1.); out.append(cr(X0+sx*(.335-rr*1.15), Y0+sy*(.295-rr*1.15), rr, 11, .45, seed))
    ln = []   # sợi bột bị ép thành vách quanh buồng
    for k in range(7):
        a0 = k*2*math.pi/7+r.uniform(-.2, .2); t = np.linspace(a0, a0+.62, 6); q = R*1.17; x, y = c[0]+q*np.cos(t), c[1]+q*np.sin(t); ok = (np.abs(x-X0) < .33) & (np.abs(y-Y0) < .29)
        if ok.all(): ln.append(np.stack([x, y], 1))
    if ln: out.append(day('s', ln, .012, '#fffaf2'))
    return fuse(name, out, pivot=(c[0], c[1], HZ))
def tat_ca():
    out, coil = [], []
    for i in range(3):
        for r in range(2):
            (ob, (cx, y0)) = o_bot(i, r); set_pivot(ob, (cx, y0, 0)); out.append(ob); cy = y0+CH/2; s = i*2+r
            ln = []
            for j, yy in enumerate((.055, .135, .465, .545)): t = np.linspace(-.31, .31, 13); ln.append(np.stack([cx+t, y0+yy+.030*np.sin(t*21+j*2+s)], 1))
            for q in (-1, 1):
                for yy in (.24, .36): t = np.linspace(.13, .31, 5); ln.append(np.stack([cx+q*t, y0+yy+.034*np.sin(t*24+yy*30+s)], 1))
            out.append(day(f'm{i}{r}', ln, .023, lambda P_, n: mix('#fffaf2', '#ffffff', ss(n[:, 1], -.3, .6)), pivot=(cx, y0, HZ-.012)))
            yb = y0*K0; H_ = CH*K0   # búi cuộn chặt, dựng ở cỡ tấm bánh còn đặc
            for x, y in ((-.27, .058), (-.17, .155), (-.135, .055), (.135, .160), (.17, .060), (.27, .155), (-.285, .165), (.285, .052)): t = np.linspace(0, 1, 13); a = t*4.1*math.pi+s+x*9; rr = .010+.036*t; coil.append(np.stack([cx+x+rr*np.cos(a), yb+y+rr*np.sin(a)], 1))
            out.append(buong(f'b{i}{r}', (cx+(.03, -.05, -.02, .04, .0, .05)[s], cy+(-.01, .03, .01, -.03, .01, .0)[s], cx, cy), (.245, .195, .25, .205, .245, .215)[s], s+1)); g = giot(f'g{i}{r}', (0, 0, 0), .058); g.location = B((cx, cy-.01, HZ+.050)); out.append(g)
    out.append(day('cuon', coil, .010, '#fffdf8', pivot=(0, 0, HZ-.012))); return out
@P('bigbanh', elev=10, azim=0)
def f(): return tat_ca()
@P('bep')
def f():   # tấm bếp nóng khổng lồ, đồng hồ có kim
    b = sculpt('bep', [(box((0, .075, 0), 1.24, .055, .56, .05), '#4a90b0'), ([box((x, .02, z), .10, .03, .08, .02) for x in (-1.05, 1.05) for z in (-.42, .42)], '#f0c45c')], .026, tris_max=900)
    n = sculpt('nong', [(box((0, .15, 0), 1.14, .028, .48, .026), lambda P_, n: mix('#d87c60', '#f4a884', ss(np.sin(P_[:, 0]*26), -.2, .6)))], .02, tris_max=700)
    cx, cy, cz = 1.0, .30, .66
    def face(P_, n):
        a = np.degrees(np.arctan2(P_[:, 1]-cy, P_[:, 0]-cx)); d = np.hypot(P_[:, 0]-cx, P_[:, 1]-cy); c = np.tile(hexrgb('#fffaf0'), (len(P_), 1)); k = (d > .105) & (d < .165)
        c = np.where((k & (a > 115))[:, None], hexrgb('#5ab0e0'), c); c = np.where((k & (a <= 115) & (a > 65))[:, None], hexrgb('#ffd24c'), c); return np.where((k & (a <= 65) & (a > 0))[:, None], hexrgb('#f0603c'), c)
    d = grid('mat', lambda u, w: np.stack([cx+w*.185*np.cos(u*2*math.pi), cy+w*.185*np.sin(u*2*math.pi), cz+0*w], 1), 72, [0, .3, .565, .569, .888, .892, 1], face, flip=True)
    v = sculpt('vien', [([ring((cx, cy, cz), .19, .022, axis='z', n=22)], '#f0c45c'), ([cyl((cx, cy, cz-.05), (cx, cy, cz-.006), .185)], '#3c80a6'), ([cap((cx, .02, cz-.04), (cx, .12, cz-.04), .045)], '#3c80a6')], .0125, tris_max=1000)
    kim = sculpt('kim', [([cap((cx, cy, cz+.022), (cx, cy+.135, cz+.022), .013, .006), ell((cx, cy, cz+.022), .026, .026, .014)], '#5a3c4c')], .006, tris_max=300, pivot=(cx, cy, cz))
    return [fuse('bep', [b, v]), n, d, kim]
P.run()
