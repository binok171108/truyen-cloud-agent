import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from claylib import nz3
P = Props('/home/user/book/ch29/src/_raw/props'); R = np.random.default_rng(29)
BA, BA2 = '#74bcec', '#f4fcff'
# ═════ tấm chăn tuyết: một mặt gợn mềm, dày mỏng khác nhau; hạ dần xuống là tuyết tan từ mép vào, để lại từng mảng
def chan(name, zone, ho, seed, x0=-6.7, x1=6.7, z0=-7.9, z1=2.9, T=.145, step=.135):
    def dist(X, Z):
        d = np.full(len(X), 9.)
        for o in ho:
            if len(o) == 4: a, b, c, e = o; q = np.hypot(np.maximum(np.maximum(a-X, X-b), 0), np.maximum(np.maximum(c-Z, Z-e), 0)); i = np.minimum(np.minimum(X-a, b-X), np.minimum(Z-c, e-Z)); d = np.minimum(d, np.where(i > 0, -i, q))
            else: cx, cz, rx, rz, _ = o; r = np.hypot((X-cx)/rx, (Z-cz)/rz); d = np.minimum(d, (r-1)*min(rx, rz))
        return np.minimum(d, np.minimum(X-x0, x1-X)*.8)
    def H(X, Z):
        Q = np.stack([X, X*0, Z], 1); d = dist(X, Z)-.10+.24*nz3(Q, .9, seed, 2)+.07*nz3(Q, 3.1, seed+3); t = T+.115*nz3(Q, .42, seed+7, 2)+.045*nz3(Q, 1.5, seed+11); t = np.clip(t, .045, .275)
        return np.where(d > 0, t*(1-np.exp(-d/.17)), np.maximum(d*.5, -.06))-.004
    @P(name, elev=40, azim=0)
    def f():
        us = np.linspace(0, 1, int((x1-x0)/step)+1); w = np.linspace(0, 1, 60)**.92; vs = 1-w[::-1]**1.0
        def g(U, V_): X = x0+(x1-x0)*U; Z = z1+(z0-z1)*V_**1.25; return np.stack([X, H(X, Z), Z], 1)
        def col(P_, n):
            k = mix('#a9c8ea', '#ffffff', ss(n[:, 1]+n[:, 2]*.10, .72, .985)); k = mix(k, '#8fbce2', ss(-P_[:, 1], -.050, .006)*.75); return mix(k, '#fff3e2', ss(nz3(P_*np.array([1, 0, 1]), .7, seed+5), .1, .6)*.45)
        ob = grid('tuyet', g, us, vs, col, wrap=False, jitter=0); import bmesh
        bm = bmesh.new(); bm.from_mesh(ob.data); dead = [f for f in bm.faces if all(v.co.z < -.045 for v in f.verts)]; bmesh.ops.delete(bm, geom=dead, context='FACES'); bm.to_mesh(ob.data); bm.free()
        if K(N(ob))[:, 1].mean() < 0: ob.data.flip_normals()
        for p in ob.data.polygons: p.use_smooth = True
        return ob
DUONG = (-9, 9, -.60, 1.28)          # lối đi không phủ tuyết
chan('tuyeta', 'a', [DUONG, (-.45, 2.95, -4.3, -1.35), (-4.55, -1.95, -1.75, -.5), (-1.55, -1.12, .80, .46, 0), (3.6, -.75, .55, .45, 0)], 3)
chan('tuyetb', 'b', [DUONG, (-.80, 3.10, -4.25, -.9), (-2.75, -1.2, .75, .5, 0), (-.95, -1.75, .52, .38, 0), (4.6, -2.0, 1.0, .5, 0), (-5.2, -3.0, .9, .6, 0), (.8, -6.3, 1.6, .5, 0)], 12, T=.10)
chan('tuyetc', 'c', [DUONG, (0, -1.75, 2.30, .92, 0), (-2.95, -.6, .45, .35, 0)], 23, T=.165)
@P('tuyetmai', elev=30, azim=0)   # lớp tuyết dày trên mái trạm, mép mềm rủ xuống (gốc: chân tường trước, giữa trạm)
def f():
    def g(U, V_):   # U ngang, V từ mép hiên lên nóc
        X = -2.0+4.0*U; s = V_*1.62; y = 1.725+s*.60; z = .32-s*.80; e = np.minimum(np.minimum(X+2.0, 2.0-X), 1.0); t = .20*(1-np.exp(-np.maximum(e, 0)/.09))*(1-np.exp(-(s+.02)/.07))+.03*nz3(np.stack([X, s, X*0], 1), 1.6, 4, 2)*np.minimum(1, e*4); lip = np.exp(-s/.10)*(.030+.022*np.sin(X*5.3)+.014*np.sin(X*11+1)); return np.stack([X, y+t*.80-lip*1.6, z+t*.60+lip*.35], 1)
    ob = grid('tuyet', g, 46, np.linspace(0, 1, 14)**1.6, lambda P_, n: mix('#9fc4e8', '#ffffff', ss(n[:, 1]+n[:, 2]*.25, .30, .95)), wrap=False, jitter=0, flip=False)
    if K(N(ob))[:, 1].mean() < 0: ob.data.flip_normals()
    return ob
@P('chuong', elev=6, azim=-14)   # dây chuông gió bằng băng: thanh gỗ bạch dương treo sáu thanh băng
def f():
    s = [sculpt('khung', [(cap((-.27, 0, 0), (.27, .012, 0), .024), lambda P_, n: mix('#fff8ec', '#6a5a5c', ss(nz3(P_*np.array([3, 1, 1]), 22, 3), .32, .46))), ([cap((-.18, .01, 0), (0, .16, 0), .006), cap((.18, .01, 0), (0, .16, 0), .006)], '#e8604c')], .009, tris_max=700)]
    for k, (x, L) in enumerate(((-.22, .20), (-.13, .27), (-.045, .33), (.045, .30), (.13, .24), (.22, .17))): s.append(sculpt(f'b{k+1}', [(cap((x, 0, 0), (x, -.09, 0), .0055), '#e8604c'), ([cap((x, -.09, 0), (x, -.09-L*.6, 0), .024, .021), cap((x, -.09-L*.6, 0), (x, -.09-L, 0), .021, .004)], lambda P_, n: mix('#5cb0e0', '#f4fcff', ss(n[:, 0]*-.5+n[:, 1]*.3+n[:, 2]*.4+nz3(P_, 30, 2)*.2, -.5, .7)))], .0085, tris_max=300, pivot=(x, 0, 0)))
    return s
def khan(name, c0, c1):   # khăn quàng cổ (mượn cách làm của chương 14)
    @P(name, elev=10, azim=0)
    def f():
        T = lambda P_, n: mix(c0, c1, ss(np.sin(np.arctan2(P_[:, 0], P_[:, 2])*9), .35, .6)); vat = lambda P_, n: mix(c0, c1, np.maximum(ss(np.sin(P_[:, 1]*95), .45, .7), ss(-P_[:, 1], .150, .156)))
        pr = [(ell((math.sin(a)*.094, .004+.006*math.sin(a*3), math.cos(a)*.088), .034, .036, .034), T) for a in np.linspace(0, 2*math.pi, 19)[:-1]]
        return sculpt(name, pr+[(ell((-.045, -.008, .112), .034, .034, .026), c0), (box((-.052, -.085, .118), .030, .080, .012, .010, (6, 0, -6)), vat), (box((-.012, -.070, .112), .026, .062, .011, .010, (8, 0, 8)), vat)], .0068, tris_max=1900)
khan('khan1', '#8a6cc8', '#ffe08a'); khan('khan2', '#2f9c8c', '#fff4dc')
# ═════ mô hình khổng lồ
@P('okinh', elev=16, azim=-28)   # ô kính lồi bên sườn ếch, cùng không gian với echmo
def f():
    q = lambda a, r=.93: (.003+.052*r*math.cos(a), .0785+.0315*r*math.sin(a), .058+.012*math.sqrt(max(0, 1-r*r))); return [sculpt('glasskinh', [(ell((.003, .0785, .040), .0505, .0300, .0290), '#d4f0ff')], .0036, tris_max=700), sculpt('sang', [(tube([q(a, .74) for a in np.linspace(2.0, 2.9, 7)], .0016), '#ffffff'), (tube([q(a, .74) for a in np.linspace(1.62, 1.80, 4)], .0016), '#ffffff')], .0011, tris_max=300)]
@P('duong', elev=14, azim=-20)   # hạt đường vàng óng
def f(): return sculpt('duong', [(box((0, 0, 0), .044, .044, .044, .014, (24, 32, 12)), lambda P_, n: mix('#f09a1c', '#fff0a0', ss(n[:, 1]+n[:, 2]*.5-n[:, 0]*.3, -.5, 1.0))), (ball((-.030, .036, .036), .008), '#ffffff')], .0048, tris_max=420, clay_amp=0)
@P('tebao', elev=4, azim=0)   # ô soi tế bào: khung tròn, túi tế bào ở giữa, băng chỉ mọc bên ngoài túi
def f():
    def tui(P_, n): r = np.hypot(P_[:, 0]/.245, P_[:, 1]/.215); return mix(mix('#ffc4b4', '#ffe6da', ss(-r, -.75, 0)), '#e0705c', ss(r, .90, 1.0))
    vien = lathe([(0, -.030), (.52, -.030), (.52, .0), (0, .0)], (0, 0, 0), n=44); vx = lambda pts: [(p[0], p[1], p[2]) for p in pts]
    kh = grid('nen', lambda U, V_: np.stack([.52*V_*np.cos(-U*2*math.pi), .52*V_*np.sin(-U*2*math.pi), 0*U-.012], 1), 44, 8, lambda P_, n: mix('#bfe2f4', '#e9f7fc', ss(-np.hypot(P_[:, 0], P_[:, 1]), -.5, -.1)), flip=False, jitter=0)
    if K(N(kh))[:, 2].mean() < 0: kh.data.flip_normals()
    ha = grid('sau', lambda U, V_: np.stack([.52*V_*np.cos(U*2*math.pi), .52*V_*np.sin(U*2*math.pi), 0*U-.030], 1), 30, 3, '#5a88a8', jitter=0)
    if K(N(ha))[:, 2].mean() > 0: ha.data.flip_normals()
    vo_ = sculpt('vong', [(ring((0, 0, 0), .53, .034, 'z', n=40), lambda P_, n: mix('#b87430', '#ffd884', ss(n[:, 1]+n[:, 2]*.4, -.6, 1)))], .013, tris_max=1100)
    hx = [([ell((math.cos(a)*.47, math.sin(a)*.47, .002), .115, .085, .030, (0, 0, math.degrees(a)+90))], lambda P_, n: mix('#f2ac9c', '#ffd6c8', ss(n[:, 2], .3, 1))) for a in (.35, 1.45, 2.6, 3.75, 4.9, 5.75)]
    out = [fuse('khung', [kh, ha, vo_]), sculpt('banhxom', hx, .010, tris_max=1100)]
    out.append(sculpt('tui', [([ell((0, 0, .02), .245, .215, .045), ell((.09, .07, .02), .15, .13, .044)], tui)], .010, tris_max=900, pivot=(0, 0, 0)))
    out.append(sculpt('nhan', [(ell((-.10, .07, .058), .066, .060, .022), lambda P_, n: mix('#9c6cc4', '#d8b4f0', ss(n[:, 1]+n[:, 2]*.4, -.2, 1.1)))], .006, tris_max=300))
    ice = [[] for _ in range(6)]; CI = [[] for _ in range(6)]
    for k in range(18):
        a = 2*math.pi*k/18+R.uniform(-.08, .08); r = R.uniform(.325, .375); c = np.array([r*1.06*math.cos(a), r*math.sin(a), .035]); L = R.uniform(.030, .052)
        for j in range(3): b = a+j*math.pi/3+R.uniform(-.2, .2); d = np.array([math.cos(b), math.sin(b), 0])*L; CI[k//3].append(c); ice[k//3].append(([cap(tuple(c-d), tuple(c), .0045, .0115), cap(tuple(c), tuple(c+d), .0115, .0045)], lambda P_, n: mix('#4f9ed8', '#f4fcff', ss(n[:, 1]*.7+n[:, 2]*.6, -.2, 1.1))))
    out += [sculpt(f'bang{i+1}', ice[i], .0072, tris_max=440, pivot=tuple(float(v) for v in np.mean(CI[i], 0))) for i in range(6)]
    return out
@P('noi', elev=4, azim=0)   # chấm nối ô kính với ô soi (vẽ thẳng, đơn vị mét)
def f(): return sculpt('noi', [(ball((t*.95, .10*math.sin(t*math.pi)+t*.06, 0), .016+.012*t), lambda P_, n: mix('#f0a83c', '#fff0b8', ss(n[:, 1], -.4, .9))) for t in np.linspace(.0, 1, 8)], .008, tris_max=700)
@P('mattroi', elev=0, azim=0)   # mặt trời mùa xuân
def f():
    c = lambda P_, n: mix('#ffb020', '#fff08c', ss(n[:, 1]+n[:, 2]*.7, -.6, 1.2)); tia = [([cap((math.cos(a)*.26, math.sin(a)*.26, 0), (math.cos(a)*(.40 if k % 2 else .36), math.sin(a)*(.40 if k % 2 else .36), 0), .034, .008)], lambda P_, n: mix('#ff9a2c', '#ffd85a', ss(n[:, 1]+n[:, 2], -.6, 1))) for k, a in enumerate(np.linspace(0, 2*math.pi, 15)[:-1])]
    return [sculpt('mat', [(ell((0, 0, 0), .21, .21, .13), c)], .014, tris_max=700), sculpt('tia', tia, .010, tris_max=1300, pivot=(0, 0, 0))]
# ═════ mầm xuân: mọc lên khi tuyết rút
def la_(o, d, L, w, up, c0, c1):   # một lá thon
    o = np.array(o); return ([cap(tuple(o), tuple(o+np.array([d[0]*L*.5, up*L*.75, d[1]*L*.5])), w*.7, w), cap(tuple(o+np.array([d[0]*L*.5, up*L*.75, d[1]*L*.5])), tuple(o+np.array([d[0]*L, up*L, d[1]*L])), w, w*.25)], lambda P_, n: mix(c0, c1, ss(n[:, 1]+(P_[:, 1]-o[1])*3, -.4, 1.1)))
def mam(name, x, z, s, kind):
    pr = []; r = R
    if kind == 'co':   # cỏ non
        for k in range(15): a = r.uniform(0, 6.28); q = r.uniform(0, .16)*s; pr.append(la_((x+math.cos(a)*q, 0, z+math.sin(a)*q*.6), (math.cos(a)*.35, math.sin(a)*.25), r.uniform(.16, .34)*s, .013*s, 1.0, '#4c9c44', '#c4ec6c'))
    if kind == 'duoingua':   # cỏ đuôi ngựa: thân thẳng, từng tầng kim xòe
        for j in range(6):
            a = r.uniform(0, 6.28); q = r.uniform(.03, .20)*s; X, Z = x+math.cos(a)*q, z+math.sin(a)*q*.6; H = r.uniform(.30, .50)*s; pr.append((cap((X, 0, Z), (X, H, Z), .012*s, .006*s), '#58a84c'))
            for t in np.linspace(.25, .92, 5): L = .085*s*(1.15-t*.75); pr.append(([cap((X, H*t, Z), (X+math.cos(b)*L, H*t+L*.62, Z+math.sin(b)*L*.8), .0065*s, .003*s) for b in np.linspace(0, 6.28, 7)[:-1]], lambda P_, n: mix('#3f9450', '#a8e070', ss(n[:, 1], -.4, .8))))
    if kind == 'hoa':   # hoa chuông tím đầu xuân, thân có lông
        for j in range(5):
            a = j*1.26+.3; q = (.05 if j == 0 else .14)*s; X, Z = x+math.cos(a)*q, z+math.sin(a)*q*.7; H = r.uniform(.17, .28)*s; pr.append((cap((X, 0, Z), (X, H, Z), .010*s, .009*s), '#7cb058')); c = r.choice(['#8a6cd0', '#a484e0'])
            pr += [([ell((X+math.cos(b)*.030*s, H+.036*s, Z+math.sin(b)*.030*s), .021*s, .046*s, .015*s, (math.sin(b)*24, 0, -math.cos(b)*24))], lambda P_, n, c=c, H=H: mix(c, '#e4d4ff', ss(P_[:, 1]-H, .02*s, .085*s))) for b in np.linspace(0, 6.28, 7)[:-1]]; pr.append((ball((X, H+.045*s, Z), .021*s), '#ffd23c'))
        for k in range(8): a = k*.79; pr.append(la_((x, 0, z), (math.cos(a), math.sin(a)*.7), .16*s, .012*s, .55, '#5a9c50', '#b8dc80'))
    if kind == 'lieu':   # liễu bụi: cành đỏ nâu, nụ bông bạc, lá non
        for j in range(7):
            a = -.75+j*.25; H = r.uniform(.55, .85)*s; p0 = np.array([x+a*.06, 0, z]); p1 = np.array([x+a*.34*s, H, z+r.uniform(-.08, .08)*s]); pr.append((cap(tuple(p0), tuple(p1), .011*s, .006*s), '#a85c48'))
            for t in np.linspace(.42, 1.0, 5): q = p0+(p1-p0)*t; e = 1 if int(t*20) % 2 else -1; pr.append((ell((q[0]+e*.022*s, q[1]+.016*s, q[2]+.01*s), .015*s, .030*s, .015*s, (0, 0, -e*24)), lambda P_, n: mix('#c8c4c8', '#fffdf4', ss(n[:, 1]+n[:, 2]*.4, -.4, .8)))); pr.append((ell((q[0]-e*.030*s, q[1]+.030*s, q[2]), .012*s, .038*s, .008*s, (0, 0, e*36)), '#a8d85c'))
    return sculpt(name, pr, .0105*s**.5 if kind != 'lieu' else .0098, tris_max=1500 if kind != 'co' else 900, pivot=(x, 0, z), clay_amp=0)
def thamco(ho, seed, n=230, x0=-5.6, x1=5.6):   # thảm cỏ non: hàng trăm khóm lá mảnh, một mảnh lưới duy nhất, vươn thẳng lên khi tuyết rút
    import bpy; r = np.random.default_rng(seed); V_, F_, C = [], [], []; k = 0
    while k < n:
        x = r.uniform(x0, x1); z = r.uniform(-4.6, -.78) if r.random() < .72 else r.uniform(1.26, 1.9)
        if any(abs(x-a) < c and abs(z-b) < d for a, b, c, d in ho): continue
        k += 1; H = r.uniform(.13, .27); hoa = r.random() < .20
        for j in range(5):
            a = r.uniform(0, 6.28); p = np.array([x+math.cos(a)*.05, 0, z+math.sin(a)*.04]); t = p+np.array([math.cos(a)*H*.38, H*r.uniform(.75, 1.1), math.sin(a)*H*.3]); w = np.array([.013, 0, .004]); i = len(V_); m = (p+t)/2+np.array([0, H*.10, 0]); V_ += [p-w, p+w, m+w*.8, t, m-w*.8]; F_ += [(i, i+1, i+2, i+3, i+4), (i+4, i+3, i+2, i+1, i)]; C += [0, 0, 1, 2, 1]
        if hoa:
            q = np.array([x, H*1.15, z+.02]); c = 3+int(r.integers(0, 3))
            for j in range(5): b = j*1.2566; i = len(V_); V_ += [q, q+np.array([math.cos(b-.45)*.034, math.sin(b-.45)*.034, .006]), q+np.array([math.cos(b+.45)*.034, math.sin(b+.45)*.034, .006])]; F_.append((i, i+1, i+2)); C += [6, c, c]
            i = len(V_); V_ += [np.array([x-.006, 0, z]), np.array([x+.006, 0, z]), q+np.array([.004, 0, -.004]), q+np.array([-.004, 0, -.004])]; F_.append((i, i+1, i+2, i+3)); C += [0, 0, 1, 1]
    g = grid('co', lambda U, V__: np.zeros((len(U), 3)), 2, 2, '#ffffff', wrap=False); me = g.data; me.clear_geometry() if hasattr(me, 'clear_geometry') else None; pal = np.array([hexrgb(h) for h in ('#4f9c44', '#8ccc58', '#d8f484', '#c8a8f0', '#fff4fa', '#ffb8d4', '#ffd84a')]); me.from_pydata([B(p) for p in V_], [], F_); me.update(); C = np.array(C)
    A_ = np.array(V_); paint(g, lambda P_, n: pal[C[np.array([hash(tuple(np.round(q, 5))) and 0 for q in P_])]] if 0 else pal[C[:len(P_)]] if len(P_) == len(C) else pal[C[np.argmin(((A_[None]-P_[:, None])**2).sum(-1), 1)]], ao=0, jitter=.02); return g
def bomam(name, L_, ho, seed):
    @P(name, elev=24, azim=0)
    def f(): return [mam(f'm{k+1}', *q) for k, q in enumerate(L_)]+[thamco(ho, seed)]
bomam('mama', [(-1.75, -1.35, 1.05, 'hoa'), (2.85, -1.05, .95, 'hoa'), (4.75, -1.25, 1.1, 'lieu'), (-.62, -1.32, 1.0, 'co'), (-4.75, -1.0, 1.2, 'duoingua'), (4.2, 1.42, 1.0, 'hoa'), (-2.6, 1.45, 1.0, 'duoingua')], [(1.25, -2.6, 1.9, 1.35), (-3.2, -1.1, 1.45, .7), (-1.6, -1.0, .62, .32), (3.6, -.7, .6, .35)], 5)
bomam('mamc', [(-2.65, -1.45, 1.35, 'hoa'), (2.62, -1.30, 1.3, 'duoingua'), (3.15, -2.35, 1.45, 'lieu'), (-3.35, -2.35, 1.45, 'lieu'), (1.35, -.72, 1.1, 'co'), (-1.45, -.70, 1.05, 'co'), (-1.6, 1.42, 1.0, 'hoa'), (2.3, 1.42, 1.0, 'hoa'), (2.05, -2.75, 1.4, 'hoa')], [(0, -1.75, 2.3, .98), (-2.95, -.6, .3, .2)], 8)
@P('mutuyet', elev=14, azim=0)   # mũ tuyết trên bốn cây vân sam gần sân: rơi bộp khi nắng lên
def f():
    import json; D = json.load(open('/home/user/book/ch29/src/_raw/mu.json')); out = []
    for k, (x, z, tiers) in enumerate(D):
        pr = [(lathe([(0, y-.10*r), (r*.80, y-.13*r), (r*.92, y+.02*r), (r*.62, y+.34*r), (0, y+.92*r)], (x, 0, z), n=20), lambda P_, n: mix('#a4c6ea', '#ffffff', ss(n[:, 1]+n[:, 2]*.2, .0, .75))) for y, r in tiers]; out.append(sculpt(f'c{k+1}', pr, .034, tris_max=620, pivot=(x, 0, z)))
    return out
# ═════ khay mô hình bên vũng nước: tuyết, lá mục, rêu, chú ếch nặn
@P('khay', elev=34, azim=-14)
def f():
    LA = ('#b4743c', '#d89a4c', '#8f5a3c', '#e0b45c', '#a8683c'); hop = sculpt('hop', [([box((0, .045, .245), .47, .055, .018, .008), box((0, .045, -.245), .47, .055, .018, .008), box((-.46, .045, 0), .018, .055, .25, .008), box((.46, .045, 0), .018, .055, .25, .008)], wood('#c88c54', '#96603c', 40)), (box((0, .022, 0), .45, .022, .24, .01), '#7c5440'), ([ell((R.uniform(-.40, .40), .040, R.uniform(-.19, .19)), .07, .022, .05) for _ in range(20)], lambda P_, n: mix('#5c8c48', '#a4c868', ss(n[:, 1]+nz3(P_, 40, 3)*.4, .2, 1)))], .011, tris_max=2200)
    def dong(name, sg):
        pr = []
        for k in range(30): x = sg*R.uniform(.0, .26); z = R.uniform(-.16, .17); y = .150-.95*x*x-1.5*z*z+R.uniform(-.004, .012); c = LA[k % 5]; pr.append((ell((x, max(.075, y), z), R.uniform(.042, .060), .0105, R.uniform(.028, .038), (R.uniform(-22, 22), R.uniform(0, 180), R.uniform(-18, 18))), lambda P_, n, c=c: mix(c, '#f4d49c', ss(n[:, 1], .5, 1.1)*.6)))
        return sculpt(name, pr, .0088, tris_max=1700, pivot=(0, 0, 0), clay_amp=0)
    tu = sculpt('tuyet', [([ell((0, .150, 0), .40, .088, .20), ell((-.20, .150, .03), .22, .080, .17), ell((.21, .148, -.02), .21, .078, .17), ell((0, .100, .0), .43, .07, .225)], lambda P_, n: mix('#a4c6ea', '#ffffff', ss(n[:, 1]+n[:, 2]*.2, .0, .75)))], .014, tris_max=1100, pivot=(0, .06, 0))
    return [hop, dong('la1', -1), dong('la2', 1), tu]
@P('trung', elev=40, azim=0)   # khối trứng: thạch trong, mỗi viên một chấm sẫm
def f():
    q = [(math.cos(k*2.4)*.026*math.sqrt(k), .018+.030*(1-k/26), math.sin(k*2.4)*.022*math.sqrt(k)) for k in range(26)]; return [sculpt('glassytrung', [([ball(p, .021) for p in q], '#dff4ee')], .006, tris_max=1100), sculpt('cham', [([ball(p, .0085) for p in q], '#3a3440')], .0040, tris_max=900)]
P.run()
