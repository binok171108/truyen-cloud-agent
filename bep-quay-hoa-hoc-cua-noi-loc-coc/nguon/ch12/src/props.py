import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch12/src/_raw/props')
KY = lambda ob, rot, loc: (setV(ob, KB((K(V(ob)) @ rotm(rot).T)+np.array(loc))), ob)[1]
W1 = wood('#e2b07a', '#b07c50')
# ── lát bánh mì: viền hai múi trên, gốc ở giữa cạnh đáy, cao 1 rộng 1
HP = [(0, -.5), (.30, -.5), (.40, -.47), (.43, -.38), (.425, -.05), (.43, .10), (.49, .20), (.50, .32), (.44, .43), (.30, .49), (.12, .485), (0, .47)]
HP = np.array(HP+[(-x, y) for x, y in HP[-2:0:-1]])
_a = np.arctan2(HP[:, 1], HP[:, 0]); _o = np.argsort(_a); _A, _R = _a[_o], np.hypot(HP[:, 0], HP[:, 1])[_o]
_A = np.concatenate([_A-2*math.pi, _A, _A+2*math.pi]); _R = np.concatenate([_R]*3); _g = np.linspace(-math.pi, math.pi, 121); _q = np.interp(_g, _A, _R)
for _ in range(2): _q[:-1] = (np.roll(_q[:-1], 1)+2*_q[:-1]+np.roll(_q[:-1], -1))/4; _q[-1] = _q[0]
def RO(a): return np.interp((a+math.pi) % (2*math.pi)-math.pi, _g, _q)
def face(s, z, col, us=44, vs=None, k=1.0, zz=.0, lay=False, c=(0, 0), name='m'):   # mặt lát bánh; lay = nằm ngửa trên mặt phẳng y = z
    def f(u, v):
        a = u*2*math.pi; r = RO(a)*v*k*s; h = z+zz*(1-v**4); x, y = r*np.cos(a)+c[0], r*np.sin(a)
        return np.stack([x, 0*u+h, -y+c[1]], 1) if lay else np.stack([x, y+.5*s, 0*u+h], 1)
    return grid(name, f, us, vs or [0, .12, .24, .36, .48, .60, .72, .82, .88, .92, .96, 1], col, jitter=0)
def rim(s, z0, z1, col, us=44, k=1.0, lay=False, c=(0, 0)):   # vỏ bánh quanh viền, hơi phồng
    def f(u, v):
        a = u*2*math.pi; r = RO(a)*k*s*(1+.035*np.sin(v*math.pi)); h = z0+(z1-z0)*v; x, y = r*np.cos(a)+c[0], r*np.sin(a)
        return np.stack([x, 0*u+h, -y+c[1]], 1) if lay else np.stack([x, y+.5*s, 0*u+h], 1)
    return grid('r', f, us, 4, col, flip=True, jitter=0)
def Q(P_, s, lay=False, c=(0, 0)):   # 0 ở tâm, 1 ở viền
    x = P_[:, 0]-c[0]; y = -(P_[:, 2]-c[1]) if lay else P_[:, 1]-.5*s; return np.hypot(x, y)/(RO(np.arctan2(y, x))*s+1e-9)
CR0 = lambda P_, n: mix('#c07838', '#f0b46c', ss(n[:, 1]*.6+n[:, 2]*.4, -.6, .7))
def crumb(c0, c1, edge, s, lay=False, pits=None, c=(0, 0), ed=(.86, .92), f=None):
    def g(P_, n):
        q = Q(P_, s, lay, c); b = mix(c0, c1, ss(nz3(P_, (f or 9/s)*.45), -.5, .8)); b = mix(b, pits, ss(nz3(P_+3, (f or 9/s)*.9), .30, .8)*.55) if pits else b; return mix(b, edge, ss(q, *ed))
    return g
TR = lambda s, **k: crumb('#fff6e2', '#fffdf4', '#e0a45c', s, pits='#f0dcb4', **k)
NA = lambda s, **k: crumb('#eea84c', '#f8c870', '#b8702c', s, pits='#d88c3c', ed=(.70, .95), **k)
DE = lambda s, **k: crumb('#3c3038', '#5a464a', '#2c2430', s, pits='#241e28', **k)
S1, T1 = .30, .052
def lat(den_=True, nau=True):   # một lát: trắng, lớp vàng nâu, lớp cháy đen (hai lớp sau hiện dần)
    o = [fuse('trang', [face(S1, T1/2, TR(S1), zz=.002), rim(S1, -T1/2, T1/2, CR0), KY(face(S1, 0, TR(S1), us=30, vs=4), (0, 180, 0), (0, 0, -T1/2))])]
    if nau: o.append(fuse('nau', [face(S1, T1/2+.0025, NA(S1), zz=.002, k=1.004), rim(S1, -T1/2+.004, T1/2+.0025, lambda P_, n: mix('#a05c24', '#d8904c', ss(n[:, 1]*.6+n[:, 2]*.4, -.6, .7)), k=1.012)]))
    if den_: o.append(fuse('den', [face(S1, T1/2+.005, DE(S1), zz=.002, k=1.008), rim(S1, -T1/2+.004, T1/2+.005, '#3a2c30', k=1.022)]))
    return o
@P('lat', elev=8, azim=-16)
def f(): return lat()
@P('latnau', elev=8, azim=-16)
def f(): return [fuse('nau', [face(S1, T1/2, NA(S1), zz=.002), rim(S1, -T1/2, T1/2, lambda P_, n: mix('#a05c24', '#d8904c', ss(n[:, 1]*.6+n[:, 2]*.4, -.6, .7))), KY(face(S1, 0, NA(S1), us=30, vs=4), (0, 180, 0), (0, 0, -T1/2))])]
@P('lathap', elev=8, azim=-16)
def f():   # lát hấp: vẫn trắng, mềm rũ, đọng giọt nước
    s = S1; o = [face(s, T1/2, TR(s), zz=.002), rim(s, -T1/2, T1/2, lambda P_, n: mix('#d8a064', '#f6d09c', ss(n[:, 1]*.6+n[:, 2]*.4, -.6, .7)))]
    for ob in o:
        q = K(V(ob)); t = np.clip((q[:, 1]-.17)/.13, 0, 1); q[:, 2] += t**2*.085; q[:, 1] -= t**2*.04; q[:, 0] *= 1+.05*(1-t); setV(ob, KB(q))
    dr = sculpt('giot', [([ell((x, y, z), .010, .014, .007) for x, y, z in ((-.09, .10, .030), (.06, .06, .030), (.10, .15, .031), (-.03, .17, .031), (-.10, .20, .046), (.02, .11, .030), (.05, .22, .058))], '#5cb8e8')], .0035, tris_max=420)
    return [fuse('banh', o), dr]
# ── ghế dài phơi nắng tí hon với lát bánh đeo kính râm
@P('ghe', elev=14, azim=-24)
def f():
    RT, C0 = (-52, 0, 0), (0, .075, .07)   # mặt võng ngả ra sau
    def TF(ob): return KY(ob, RT, C0)
    vai = grid('vai', lambda u, v: np.stack([(u-.5)*.30, -.02+v*.47, -.012*np.sin(v*math.pi)+0*u-.030], 1), edges(13, [k/6 for k in range(1, 6)]), 7, lambda P_, n: np.where((np.floor((P_[:, 0]+.15)/.05) % 2 == 0)[:, None], hexrgb('#4aa8c4'), hexrgb('#fff8ea')), wrap=False, jitter=0)
    vai2 = grid('vai', lambda u, v: np.stack([(.5-u)*.30, -.02+v*.47, -.012*np.sin(v*math.pi)+0*u-.034], 1), 9, 7, '#8cc8d8', wrap=False, jitter=0)
    khung = sculpt('khung', [([cap((s*.165, .06, .11), (s*.165, .345, -.33), .012) for s in (-1, 1)]+[cap((s*.165, .0, -.20), (s*.165, .20, .02), .012) for s in (-1, 1)]+[cap((s*.165, .075, .09), (s*.165, .0, .12), .012) for s in (-1, 1)]+[cap((-.165, y, z), (.165, y, z), .011) for y, z in ((.075, .10), (.335, -.315), (.012, -.19))], W1)], .0065, tris_max=1000)
    banh = [face(.27, .026, TR(.27), zz=.002), rim(.27, -.024, .026, CR0)]
    EY = '#4a3040'
    mat = sculpt('kinh', [([ell((s*.052, .165, .036), .042, .034, .012) for s in (-1, 1)]+[cap((-.02, .172, .038), (.02, .172, .038), .007)]+[cap((s*.085, .175, .034), (s*.118, .182, .018), .006) for s in (-1, 1)], lambda P_, n: mix('#2c2c48', '#8a9cd8', ss(P_[:, 1]*18-2.8+P_[:, 0]*5, .0, .8)))], .0042, tris_max=520)
    cuoi = sculpt('cuoi', [(tube([(.034*math.cos(a), .098+.024*math.sin(a), .032) for a in np.linspace(math.pi, 2*math.pi, 8)], .006), EY), ([ell((s*.075, .108, .030), .016, .011, .006) for s in (-1, 1)], '#f59a88')], .0040, tris_max=300)
    return [fuse('ghe', [TF(vai), TF(vai2), khung]), fuse('banh', [TF(o) for o in banh+[cuoi]]), fuse('kinh', [TF(mat)])]
@P('du', elev=6)
def f():   # cây dù sọc tí hon, gốc ở chân cán
    n = 8; H, R_ = .52, .25
    f_ = lambda u, v: np.stack([R_*v*(1+.04*np.cos(u*2*math.pi*n))*np.cos(u*2*math.pi), H+.02-.12*v**1.6, R_*v*(1+.04*np.cos(u*2*math.pi*n))*np.sin(u*2*math.pi)], 1)
    col = lambda P_, m: np.where((np.floor((np.arctan2(P_[:, 2], P_[:, 0])/(2*math.pi) % 1)*n+1e-6) % 2 == 0)[:, None], hexrgb('#f0604c'), hexrgb('#fff8ea'))
    us = sorted({round(k/n+e, 4) for k in range(n) for e in (.003, .0625, .122)})
    tan = [grid('t', f_, us, 7, col, flip=True, jitter=0), grid('t2', lambda u, v: f_(u, v)-np.array([0, .006, 0]), us, 5, '#f8d0b8', jitter=0)]
    return [fuse('tan', tan+[sculpt('can', [(cap((0, .0, 0), (0, H+.03, 0), .009), '#fff0d0'), (ball((0, H+.045, 0), .018), '#f0c45c')], .006, tris_max=240)])]
# ── dải mùi thơm: ruy băng uốn lượn
def ribbon(L, w, amp, wave, col, up=False, z=.05, n=26, name='dai', ph=0.0, x0=0.0):
    def f(u, v):
        t = u; x = (t-.5)*L if not up else t*L; e = w*np.sin(np.clip(t*1.0, 0, 1)*math.pi)**.55*(v-.5); y = amp*np.sin(t*2*math.pi*wave+ph)*(1 if not up else (.25+.75*t)); zz = z*np.sin(t*2*math.pi*wave*.7+1+ph)
        dy = amp*2*math.pi*wave*np.cos(t*2*math.pi*wave+ph)/L; m = np.sqrt(1+dy*dy); X, Y = x-e*dy/m, y+e/m
        return np.stack([X, Y, zz+0*v], 1) if not up else np.stack([-Y+x0, X, zz+.03*(v-.5)], 1)
    a = grid(name, f, n, 4, col, wrap=False, jitter=0); b = grid(name, lambda u, v: f(1-u, v)-np.array([0, 0, .004]), n, 4, col, wrap=False, jitter=0); return fuse(name, [a, b], pivot=(x0, 0, 0))
for k_, (a_, b_) in enumerate((('#ffd23c', '#fff0a0'), ('#ff9c3c', '#ffe09c'), ('#ff7a8c', '#ffd0c4'), ('#b46cd8', '#ecc8f8'))):
    @P(f'mui{k_+1}', elev=2, azim=0)
    def f(a_=a_, b_=b_, k_=k_): return ribbon(.95, .15, .085, 1.35, lambda P_, n: mix(a_, b_, ss(np.sin(P_[:, 0]*9+k_)*.5+.5, 0, 1)), ph=k_*.8)
@P('dainho', elev=2, azim=0)
def f():   # ba dải mùi nhỏ bay lên từ lát vàng nâu
    return [ribbon(.42, .055, .035, 1.2, c, up=True, z=.02, n=18, name=f'd{k+1}', ph=k*1.3, x0=(k-1)*.10) for k, c in enumerate(('#ffd23c', '#ff9c3c', '#ff7a8c'))]
@P('muito', elev=2, azim=0)
def f():   # ba dải mùi lớn trên sàn nhảy
    return [ribbon(.95, .15, .085, 1.15, (lambda a_, b_: lambda P_, n: mix(a_, b_, ss(np.sin(P_[:, 1]*8)*.5+.5, 0, 1)))(a, b), up=True, z=.05, n=24, name=f'r{k+1}', ph=k*1.2, x0=(k-1)*.8) for k, (a, b) in enumerate((('#ffc82c', '#fff0a0'), ('#ff8c34', '#ffdc94'), ('#ff6c84', '#ffd0c4')))]
# ── sàn nhảy là mặt lát bánh khổng lồ, nằm ngửa; mặt sàn y .17
SX, SZ, H = 2.95, 1.80, .17
def dan(ob):   # bánh vuông thành sàn rộng
    q = K(V(ob)); q[:, 0] *= SX; q[:, 2] *= SZ; setV(ob, KB(q)); return ob
def mat_san(y, colf, k=1.0): return dan(face(1.0, y, colf, us=56, vs=[0, .12, .24, .36, .48, .6, .72, .84, .88, .92, .96, 1], k=k, lay=True))
LK = dict(lay=True, f=7)
@P('san', elev=38, azim=0)
def f():
    vo = lambda P_, n: mix('#b8702c', '#f0b46c', ss(P_[:, 1], .0, .17))
    ma = lambda P_, n: mix('#a85c24', '#d88c40', ss(P_[:, 1], .0, .17))
    return [fuse('trang', [mat_san(H, TR(1.0, **LK)), dan(rim(1.0, 0, H, vo, us=56, lay=True))]), mat_and('nau', mat_san(H+.006, NA(1.0, **LK)), dan(rim(1.0, .005, H+.006, ma, us=56, lay=True, k=1.004))),
            mat_and('nong', mat_san(H+.012, lambda P_, n: mix('#ffb03c', '#ff6a3c', ss(np.hypot(P_[:, 0]/SX, P_[:, 2]/SZ)*2, .3, 1.)), k=.90))]
def mat_and(name, *o): return fuse(name, list(o))
@P('vung', elev=40, azim=0)
def f():   # ba vũng nước trên sàn, mỗi vũng tự co lại
    out = []
    for k, (x, z, r) in enumerate(((-.80, .10, .36), (.02, .20, .38), (.80, .08, .36))):
        g = lambda u, v, x=x, z=z, r=r, k=k: np.stack([x+r*v*(1+.13*np.sin(u*6.283*3+k*2))*np.cos(u*6.283), .012*(1-v**6)+0*u, z+r*.66*v*(1+.13*np.sin(u*6.283*3+k*2))*np.sin(u*6.283)], 1)
        c = lambda P_, n, x=x, z=z, r=r: np.where((np.hypot((P_[:, 0]-x+r*.35)/.34/r, (P_[:, 2]-z+r*.25)/.13/r) < 1)[:, None], hexrgb('#ffffff'), mix('#8cdcf6', '#48b0e4', ss(np.hypot(P_[:, 0]-x, (P_[:, 2]-z)/.66)/r, .3, 1.)))
        out.append(fuse(f'v{k+1}', [grid('v', g, 30, 12, c, flip=True, jitter=0)], pivot=(x, 0, z)))
    return out
EY = '#43304a'
def bi(c, r, col, us=9, vs=6, sy=1.0, sz=1.0):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*np.sin(t)*np.cos(a), c[1]-r*sy*np.cos(t), c[2]+r*sz*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
def ong(x, y, z, w, r=.0075, col=EY, k=.65, n=9):   # miệng cười: ống cong
    def f(u, v):
        a = math.pi*(1.08+.84*u); b = v*2*math.pi; cx, cy = x+w*np.cos(a), y+w*k*np.sin(a); e = r*np.sin(np.clip(u*1.0, .04, .96)*math.pi)**.35; return np.stack([cx+e*np.cos(b)*np.cos(a), cy+e*np.cos(b)*np.sin(a), z+e*np.sin(b)], 1)
    return grid('m', f, n, 7, col, wrap=False, flip=False, jitter=0)
def mat(x, y, z, d=.052, r=.020, col=EY, ma_='#ff8c9c', w=.038, zc=-.012, full=True):
    o = [bi((x+s*d, y+.035, z), r, col, 10, 7, 1.4, .6) for s in (-1, 1)]+[ong(x, y-.015, z+.004, w, col=col)]
    return o+([bi((x+s*d-.006, y+.047, z+.011), .0068, '#ffffff', 6, 4, 1, .6) for s in (-1, 1)]+[bi((x+s*(d+.044), y-.010, z+zc), .021, ma_, 9, 5, .65, .5) for s in (-1, 1)] if full else [])
def mat_(x, y, z, d=.052, r_=.019): return [ell((x+s*d, y, z), r_, r_*1.35, r_*.7) for s in (-1, 1)]
def hl(x, y, z, d=.052, r_=.019): return [ball((x+s*d-.006, y+.009, z+r_*.55), .0065) for s in (-1, 1)]
def cuoi(x, y, z, w=.038): return tube([(x+w*math.cos(a), y+w*.65*math.sin(a), z) for a in np.linspace(math.pi*1.08, math.pi*1.92, 6)], .007)
def ma(x, y, z, d=.098): return [ell((x+s*d, y, z), .022, .014, .011) for s in (-1, 1)]
HEX = [(math.sin(k*math.pi/3), math.cos(k*math.pi/3)) for k in range(6)]
def duong(x, c, shoe='#e8607c', arms=None, face_=True, m=None):   # bạn Đường: viên sáu cạnh trắng hồng
    c0, c1, c2 = c; r = .185; y = .30
    p = [(extr([(a*r, b*r) for a, b in HEX], .13, (x, y, 0)), lambda P_, n: mix(mix(c0, c1, ss(P_[:, 1], .12, .48)), c2, ss(np.maximum.reduce([(P_[:, 0]-x)*math.cos(t)+(P_[:, 1]-y)*math.sin(t) for t in np.arange(6)*math.pi/3]), .125, .15)*.85)),
         ([cap((x+s*.065, .13, 0), (x+s*.065, .045, 0), .021) for s in (-1, 1)], c2), ([ell((x+s*.068, .026, .018), .040, .028, .055) for s in (-1, 1)], shoe)]
    p += [([cap((x+s*.155, .29, 0), (x+s*a, b, .02), .021) for s, a, b in (arms or ((-1, .245, .40), (1, .245, .40)))], c2)]; return p
def dam(x, c, shoe='#f0b83c', arms=None):   # bạn Đạm: hạt tròn xanh, đeo nơ
    c0, c1 = c; y = .30; r = .165
    return [(ball((x, y, 0), r), lambda P_, n: mix(c0, c1, ss(n[:, 1]*.6+n[:, 2]*.35, -.5, .9))), ([cap((x+s*.06, .15, 0), (x+s*.06, .045, 0), .021) for s in (-1, 1)], c0), ([ell((x+s*.063, .026, .018), .040, .028, .055) for s in (-1, 1)], shoe),
            ([cap((x+s*.135, .29, 0), (x+s*a, b, .02), .021) for s, a, b in (arms or ((-1, .235, .40), (1, .235, .40)))], c0), ([ell((x+s*.036, y-.125, .118), .032, .024, .014, (0, 0, s*18)) for s in (-1, 1)], shoe)]
CH, CD = ('#ffc0d4', '#fffafc', '#ff8cb4'), ('#2f8ccc', '#a4dcf8')
@P('duong', elev=6, azim=-14)
def f(): return fuse('than', [sculpt('t', duong(0, CH), .0085, tris_max=900)]+mat(0, .30, .066))
@P('dam', elev=6, azim=-14)
def f(): return fuse('than', [sculpt('t', dam(0, CD), .0085, tris_max=900)]+mat(0, .30, .156))
@P('chuoi', elev=16, azim=-8)
def f():   # chuỗi Đạm: năm hạt nắm tay nhau
    xs = [-.76, -.38, 0, .38, .76]; ys = [.17, .23, .17, .23, .17]
    th = sculpt('t', [([cap((a, ya, 0), (b, yb, 0), .028) for a, b, ya, yb in zip(xs[:-1], xs[1:], ys[:-1], ys[1:])], '#fff4dc')]+[(ball((x, y, 0), .135), (lambda c0, c1: lambda P_, n: mix(c0, c1, ss(n[:, 1]*.6+n[:, 2]*.35, -.5, .9)))(*(CD if k % 2 == 0 else ('#2fa4a0', '#a4ecd8')))) for k, (x, y) in enumerate(zip(xs, ys))], .0125, tris_max=1300)
    return fuse('chuoi', [th]+[q for x, y in zip(xs, ys) for q in mat(x, y-.012, .126, .040, .016, w=.030, full=False)])
@P('cap', elev=6, azim=-14)
def f():   # đôi bạn nắm tay: màu gốc, rồi vàng, nâu, cháy đen
    AD, AH = ((-1, .20, .43), (1, .19, .33)), ((-1, .17, .33), (1, .23, .43)); o = []
    for name, cd, ch, sh, sh2 in (('goc', CD, CH, '#f0b83c', '#e8607c'), ('vang', ('#e8a024', '#fff0a4'), ('#ffd45c', '#fff6c8', '#e8a02c'), '#e07828', '#e07828'), ('nau', ('#a85c28', '#eab068'), ('#d89048', '#f4c888', '#a05824'), '#7c4424', '#7c4424'), ('den', ('#2c2430', '#6a5a64'), ('#40343c', '#76666e', '#2a222c'), '#241c26', '#241c26')):
        o.append(sculpt(name, dam(-.185, cd, sh, AD)+duong(.19, ch, sh2, AH), .0098, tris_max=1300)); e = '#fff0dc' if name == 'den' else EY; m = dict(goc='#ff8c9c', vang='#ff9c5c', nau='#e0683c', den='#6a5a64')[name]; o[-1] = fuse(name, [o[-1]]+mat(-.185, .30, .156, col=e, ma_=m)+mat(.19, .30, .066, col=e, ma_=m), pivot=(0, 0, 0))
    return o
@P('dongho', elev=4, azim=0)
def f():   # đồng hồ đo nóng: vùng xanh (còn ướt), vàng nâu, đen; núm vặn bên dưới
    Y, R = 1.12, .36; Z = [(-math.pi*.12, math.pi*.36, '#4a3c48'), (math.pi*.36, math.pi*.64, '#f0a83c'), (math.pi*.64, math.pi*1.12, '#6cc4e4')]
    def col(P_, n):
        a = np.arctan2(P_[:, 1]-Y, P_[:, 0]); a = np.where(a < -math.pi/2, a+2*math.pi, a); q = np.hypot(P_[:, 0], P_[:, 1]-Y)/R; c = np.tile(hexrgb('#fffdf4'), (len(P_), 1))
        for a0, a1, h in Z: c = np.where(((a >= a0) & (a < a1) & (q > .56) & (q < .93))[:, None], hexrgb(h), c)
        return c
    us = sorted(set(np.round(np.linspace(0, 1, 40, endpoint=False), 4)) | {round((a/(2*math.pi)+e) % 1, 4) for a0, a1, _ in Z for a in (a0, a1) for e in (-.003, .003)})
    mat = grid('m', lambda u, v: np.stack([R*v*np.cos(u*2*math.pi), Y+R*v*np.sin(u*2*math.pi), 0*u+.075], 1), us, [0, .3, .55, .57, .92, .94, 1], col, jitter=0)
    # hình nhỏ trên ba vùng: giọt nước, lát bánh vàng, đám khói
    def o_(a, r=.745): return R*r*math.cos(a), Y+R*r*math.sin(a)
    (x1, y1), (x2, y2), (x3, y3) = o_(math.pi*.86), o_(math.pi*.5), o_(math.pi*.14)
    ic = [([ell((x1, y1-.012, .082), .032, .034, .010), cap((x1, y1, .082), (x1, y1+.045, .082), .022, .004)], '#ffffff'), ([box((x2, y2-.008, .080), .034, .034, .008, .008), ell((x2-.016, y2+.026, .080), .026, .018, .009), ell((x2+.016, y2+.026, .080), .026, .018, .009)], '#fff6dc'), ([ell((x3+a, y3+b, .082), r, r, .010) for a, b, r in ((-.024, -.012, .022), (.022, -.010, .024), (0, .018, .026))], '#d0c4d0')]
    than = sculpt('than', [(cyl((0, 0, 0), (0, .06, 0), .26, .22), '#fff0d8'), (box((0, .42, -.01), .15, .38, .055, .05), '#4a9cac'), (cyl((0, Y, -.02), (0, Y, .07), R*1.12), '#4a9cac') if False else (extr(circle(R*1.13, 40), .12, (0, Y, .005)), '#4a9cac'), (ring((0, Y, .072), R*1.03, .026, axis='z', n=40), '#f0c45c')]+ic, .0125, tris_max=2000)
    kim = sculpt('kim', [(cap((0, Y, .105), (0, Y+R*.52, .105), .022, .009), '#e8483c'), (ell((0, Y, .105), .045, .045, .022), '#e8483c')], .0075, tris_max=300, pivot=(0, Y, .105))
    num = sculpt('num', [(extr(gear(.135, .118, 14), .05, (0, .52, .085)), '#f0c45c'), (ell((0, .52, .115), .095, .095, .03), '#fff4d4'), (cap((0, .55, .14), (0, .615, .125), .014), '#e8483c')], .0075, tris_max=700, pivot=(0, .52, .09)); return [fuse('than', [than, mat]), kim, num]
# ── bữa sáng: lát bánh nướng nằm ngửa trên đĩa, trái cây để xếp mặt cười
@P('diabanh', elev=50, azim=0)
def f():
    d = lathe([(0, 0), (.13, 0), (.245, .020), (.252, .032), (.15, .016), (0, .014)]); s = .36
    rm = lambda P_, n: mix('#a05c24', '#d8904c', ss(n[:, 1]*.6+n[:, 2]*.4, -.6, .7))
    mu = fuse('mut', [face(s*.78, .052, lambda P_, n: mix('#d83c54', '#f4788c', ss(nz3(P_, 26), -.4, .7)), zz=.004, lay=True, c=(0, 0))])
    return [sculpt('dia', [(d, lambda P_, n: mix('#fffdf8', '#5cb0c4', ss(np.hypot(P_[:, 0], P_[:, 2]), .215, .225)))], .0062, tris_max=900), fuse('banh', [face(s, .048, NA(s, lay=True), lay=True, zz=.002), rim(s, .014, .048, rm, lay=True)]), mu]
@P('chuoila', elev=50)
def f(): return sculpt('q', [(cyl((0, 0, 0), (0, .016, 0), .040), lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) > .036)[:, None], hexrgb('#f4d060'), hexrgb('#fffae0'))), ([ell((.011*math.cos(a), .0165, .011*math.sin(a)), .004, .002, .004) for a in (0, 2.1, 4.2)], '#7a5a4a'), (ell((0, .017, 0), .016, .0022, .016), '#f8ecb4')], .0030, tris_max=420)
@P('kiwi', elev=50)
def f():   # lát kiwi tròn, làm mũi
    c = lambda P_, n: (lambda q: np.where((q > .92)[:, None], hexrgb('#8a6a3c'), np.where((q < .26)[:, None], hexrgb('#fbfbdc'), mix('#b4e45c', '#6cb83c', ss(q, .3, .9)))))(np.hypot(P_[:, 0], P_[:, 2])/.040)
    d = lambda u, v: np.stack([.040*np.minimum(v/.8, 1)*np.cos(u*2*math.pi), np.where(v > .8, .016*(1-(v-.8)/.2), .016), .040*np.minimum(v/.8, 1)*np.sin(u*2*math.pi)], 1)
    return fuse('q', [grid('k', d, 22, [0, .19, .22, .45, .70, .73, .8, .801, 1], c, flip=True, jitter=0)]+[bi((.0155*math.cos(t), .0162, .0155*math.sin(t)), .0024, '#3c2c34', 5, 4, .5) for t in np.linspace(0, 2*math.pi, 11)[:-1]])
@P('mieng', elev=50)
def f():   # múi cam cong làm miệng cười
    p = lambda P_, n: mix('#ffb42c', '#ffe08c', ss(np.sin(np.arctan2(P_[:, 2]+.05, P_[:, 0])*14), .2, .9)*.8)
    A = np.linspace(math.pi*.12, math.pi*.88, 12); return sculpt('q', [([cap((.085*math.cos(a), .014, -.05+.085*math.sin(a)), (.085*math.cos(b), .014, -.05+.085*math.sin(b)), .018) for a, b in zip(A[:-1], A[1:])], p), (tube([(.103*math.cos(a), .012, -.05+.103*math.sin(a)) for a in A], .008), '#f07818')], .0042, tris_max=700)
@P('khayqua', elev=40)
def f():   # khay gỗ đựng trái cây
    return sculpt('k', [(box((0, .010, 0), .30, .010, .075, .012), W1), ([box((0, .022, s*.073), .30, .012, .007, .005) for s in (-1, 1)]+[box((s*.297, .022, 0), .007, .012, .075, .005) for s in (-1, 1)], '#4a94a0')], .0062, tris_max=700)
@P('banhcun')
def f():   # dĩa bánh nhạt của Cún Bơ
    return [sculpt('bat', [(lathe([(0, 0), (.115, 0), (.12, .004), (.105, .058), (.094, .058), (.088, .035), (0, .033)]), '#4aa0c0')], .0055, tris_max=700), sculpt('banh', [([box((x, y, z), .026, .020, .024, .008, (0, a, 0)) for x, y, z, a in ((-.045, .050, .01, 20), (.025, .052, -.02, -25), (.015, .050, .045, 50), (.0, .084, .01, 10))], lambda P_, n: mix('#e0a050', '#ffeec4', ss(nz3(P_, 30), -.2, .5)))], .0045, tris_max=600)]
@P('xeng', elev=20)
def f():   # xẻng gỗ cán dài: lưỡi ở gốc, cán về phía +z
    return sculpt('xeng', [(box((0, .010, 0), .17, .010, .14, .012), W1), (cap((0, .014, .13), (0, .014, 1.0), .016), wood('#d8a064', '#a8744a')), (cap((0, .014, .92), (0, .014, 1.02), .022), '#e8604c')], .0095, tris_max=700)
P.run()
