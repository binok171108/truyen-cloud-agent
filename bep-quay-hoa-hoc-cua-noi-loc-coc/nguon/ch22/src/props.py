import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch22/src/_raw/props')
KEM = lambda P_, n: mix('#cfd4ea', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.45+nz3(P_, 14)*.2, -.55, .6))
CAM, XANH = '#f28a34', '#2f7fd0'
def tub(pts, rr, n=6, col='#ffffff', name='t', flip=False, closed=False):   # ống nhẹ theo đường cong
    p = np.array(pts, float); N_ = len(p); T = np.gradient(p, axis=0)
    if closed: T[0] = T[-1] = p[1]-p[-2]
    T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; up = np.array([0, 1., 0]) if abs(T[0][1]) < .9 else np.array([1., 0, 0]); X = []; a = np.cross(T[0], up); a /= np.linalg.norm(a)
    for t in T: a = a-t*np.dot(a, t); a /= np.linalg.norm(a)+1e-9; X.append(a.copy())
    X = np.array(X); Y = np.cross(T, X); R_ = rr if callable(rr) else (lambda t: rr)
    def f(u, v): i = np.round(v*(N_-1)).astype(int); q = np.array([R_(k/(N_-1)) for k in range(N_)])[i][:, None]; return p[i]+q*(np.cos(u*2*math.pi)[:, None]*X[i]+np.sin(u*2*math.pi)[:, None]*Y[i])
    return grid(name, f, n, N_, col, flip=flip)
def bi(c, r, col, n=10, m=7, k=(1, 1, 1)):   # viên bi nhẹ
    return grid('bi', lambda u, v: np.stack([c[0]+r*k[0]*np.sin(v*math.pi)*np.cos(u*2*math.pi), c[1]-r*k[1]*np.cos(v*math.pi), c[2]+r*k[2]*np.sin(v*math.pi)*np.sin(u*2*math.pi)], 1), n, m, col, flip=True)
def chop(R, h, m=4, c=(0, 0, 0), col=None, n=18, uon=0., name='chop'):   # chóp kem xoắn, ngọn hơi cong
    def f(u, v): t = v; rr = R*(1-t)**.72*(1+.14*np.cos((t*m+u*0)*2*math.pi)*(1-t))+.0015; a = u*2*math.pi; return np.stack([c[0]+rr*np.cos(a)+uon*t**4, c[1]+t*h, c[2]+rr*np.sin(a)], 1)
    return grid(name, f, n, m*6+1, col or KEM, flip=True)
# ── tô đánh trứng (cao .15, miệng .18), lòng trong là hình cong lồi nên bọt lớn dần từ đáy luôn nằm gọn trong tô
HB, RB = .150, .172
def rin(h): t = np.clip((h-.016)/(HB-.016), 0, 1); return RB*(.42+.58*t**.55)*np.sqrt(np.clip(t*30, 0, 1))
def to(band='#fffaf0', c='#5ab0bc', ins='#d6eef0'):
    pr = [(0, 0), (.075, 0), (.080, .012), (.128, .045), (.165, .100), (.180, .148), (.190, .152), (.188, .160), (.172, .156), (.158, .100), (.120, .048), (.070, .018), (0, .016)]
    def col(P_, n): q = np.hypot(P_[:, 0], P_[:, 2]); y = P_[:, 1]; ngoai = q > np.interp(y, [0, .02, .046, .10, .15], [.03, .080, .124, .161, .176]); k = np.where(ngoai[:, None], hexrgb(c), hexrgb(ins)); k = np.where(((y > .078) & (y < .112) & ngoai)[:, None], hexrgb(band), k); return np.where((y > .1505)[:, None], hexrgb('#fffaf0'), k)
    ys = edges(30, ()); f = lambda u, v: (lambda i: np.stack([np.interp(i, S, [a for a, b in pr])*np.cos(u*2*math.pi), np.interp(i, S, [b for a, b in pr]), np.interp(i, S, [a for a, b in pr])*np.sin(u*2*math.pi)], 1))(v)
    L = np.cumsum([0]+[math.hypot(a[0]-b[0], a[1]-b[1]) for a, b in zip(pr[:-1], pr[1:])]); S = L/L[-1]; vs = sorted(set(np.round(np.concatenate([S, np.linspace(0, 1, 44)]), 4)))
    return grid('to', f, 36, vs, col, flip=True)
def bot(mound=.095, name='bot', col=None, piv=.016):   # khối bọt trắng: đáy theo lòng tô, mặt trên vồng lên có vân xoáy
    prof = [(0, .017), (.068, .019), (.116, .049), (.153, .100), (.166, .150)]
    def f(u, v):
        a = u*2*math.pi; lo = v < .4; t = np.clip(v/.4, 0, 1); q = np.clip((v-.4)/.6, 0, 1); i = t*4; rr = np.where(lo, np.interp(i, range(5), [p[0]*.97 for p in prof]), .166*.97*(1-q)); y = np.where(lo, np.interp(i, range(5), [p[1] for p in prof]), .150+mound*(1-(1-q)**2.2)**.9+.010*np.sin(a*3+q*8)*np.sin(q*math.pi))
        return np.stack([rr*np.cos(a), y, rr*np.sin(a)], 1)
    def c(P_, n): a = np.arctan2(P_[:, 2], P_[:, 0]); q = 1-np.hypot(P_[:, 0], P_[:, 2])/.16; return mix('#d3d8ee', '#ffffff', ss(np.sin(a*3+q*8)*.5+n[:, 2]*.3, -.6, .35))
    return fuse(name, [grid('b', f, 36, edges(26, (.4,)), col or c, flip=True)], pivot=(0, piv, 0))
def long(y=.048, r_=.112, yolk=False, name='long', raw=False):   # vũng lòng trắng lỏng: trong, vàng rất nhạt
    def c(P_, n): a = np.arctan2(P_[:, 2], P_[:, 0]); q = np.hypot(P_[:, 0], P_[:, 2])/r_; w = np.sin(a*2+q*7); k = mix('#f2ebb8', '#fffdf0', ss(w+nz3(P_, 20)*.5, -.2, .9)); return np.where(((np.abs(np.sin(a*1.0+q*5.5)) < .20) & (q > .15) & (q < .85))[:, None], hexrgb('#f6a02c'), k) if yolk else k
    f = lambda u, v: np.stack([v*r_*np.cos(u*2*math.pi), y+.006*(1-v**4)+.0015*np.sin(u*6*math.pi+v*9)*(1-v**4), v*r_*np.sin(u*2*math.pi)], 1); g = grid('l', f, 48 if yolk else 32, 22 if yolk else 10, c, flip=False); return g if raw else fuse(name, [g], pivot=(0, y, 0))
def phoi(L=.36, R=.042, H=.13, loops=4, col='#f2907c', th=.0028, name='phoi', base=(0, 0, 0), rod=0., wire='#c4d0dc', raw=False):   # phới lồng, đáy ở base
    o = []; b = np.array(base, float)
    for k in range(loops):
        a = k*math.pi/loops; s_ = np.linspace(-1, 1, 17); w = np.sin((1-np.abs(s_))*math.pi*.5)**.0; t = np.abs(s_)   # t 0 = đáy, 1 = cổ
        rr = R*np.sin(np.clip(t, 0, 1)**.62*math.pi)**.75*np.sign(s_); rr = np.where(t > .97, .006*np.sign(s_), rr); o.append(tub([b+(q*math.cos(a), h*H, q*math.sin(a)) for q, h in zip(rr, t**1.15)], th, 5, wire))
    o += [tub([b+(0, H-.004, 0), b+(0, H+.03, 0)], .0105*max(1, th/.0035), 10, '#e8c25c'), tub([b+(0, H+.02, 0), b+(0, H+.05, 0), b+(0, L-.02, 0), b+(0, L, 0)], lambda t: (.010, .0135, .0125, .004)[int(round(t*3))]*max(1, th/.0035), 10, col)]
    if rod: o += [tub([b+(0, L-.01, 0), b+(0, rod, 0)], .0085, 8, '#a8b8c8'), bi(b+(0, rod+.012, 0), .026, '#e8604c')]
    return fuse(name, o, pivot=None if raw else tuple(b))
@P('tocon', elev=34)
def f(): # tô của cô Bông Xốp; phới nghiêng quay quanh trục giữa
    ph = phoi(.36, .036, .12, base=(0, 0, 0)); co = V(ph); 
    ph.rotation_euler = (0, 0, 0); a = math.radians(-17); q = K(co); x, y = q[:, 0]*math.cos(a)-q[:, 1]*math.sin(a), q[:, 0]*math.sin(a)+q[:, 1]*math.cos(a); setV(ph, KB(np.stack([x+.028, y+.034, q[:, 2]], 1))); set_pivot(ph, (0, .03, 0)); return [to(), long(), bot(), ph]
@P('tonoi', elev=34)
def f():
    ph = phoi(.34, .034, .11, col='#e8a048'); q = K(V(ph)); a = math.radians(-20); x, y = q[:, 0]*math.cos(a)-q[:, 1]*math.sin(a), q[:, 0]*math.sin(a)+q[:, 1]*math.cos(a); setV(ph, KB(np.stack([x+.03, y+.04, q[:, 2]], 1))); set_pivot(ph, (0, .03, 0)); return [to('#f08a4c'), long(.085, .144, True), ph]
@P('toa', elev=34)
def f(): c = chop(.075, .115, 3, (0, .212, 0), uon=.004); set_pivot(c, (0, .212, 0)); return [to('#4a7fd0'), long(), bot(.075), c]
@P('tob', elev=34)
def f():
    b = [bi((.09*math.cos(k*2.2)*(1-.2*(k % 3)), .090, .09*math.sin(k*2.2)*(1-.2*(k % 3))), .013+.004*(k % 3), lambda P_, n: mix('#f6e4b0', '#fffef4', ss(n[:, 1], .0, .9)), 9, 6) for k in range(9)]
    l2 = long(.049, .114, True, 'longcam'); return [to('#f08a4c'), long(), l2, fuse('bot', [long(.082, .142, True, raw=True)]+b, pivot=(0, .016, 0))]
@P('phoia')
def f(): return phoi(.30, .046, .15, 4, '#f2907c', .0034, 'phoi', (0, .60, 0), rod=1.22)
@P('phoib')
def f(): return phoi(.30, .046, .15, 4, '#f2907c', .0034, 'phoi', (0, .60, 0), rod=1.22)
def banhrang(c, c2, n=12, R=.125, r_=.10): return [sculpt('rang', [(extr(gear(R, r_, n), .035, (0, 0, 0)), c), (cyl((0, 0, .012), (0, 0, .026), .072, .070), c2), ([box((.036*math.cos(a), .036*math.sin(a), .024), .034, .009, .006, .004, (0, 0, math.degrees(a))) for a in (0, math.pi/2, math.pi, -math.pi/2)], c), (ball((0, 0, .028), .018), '#fffaf0')], .0055, tris_max=1100)]
@P('coga')
def f(): return banhrang('#f2b84c', '#fff2d0')
@P('cogb')
def f(): return banhrang('#f0826c', '#ffe6da')
@P('canh')
def f():   # bốn cánh cối xay
    o = [(ball((0, 0, .03), .11), '#e8785c')]; g = []
    for k in range(4):
        a = math.radians(20+90*k); d = np.array([math.cos(a), math.sin(a), 0]); p = np.array([-d[1], d[0], 0]); g.append(tub([d*.05, d*.6, d*1.2], .030, 6, '#a8744c')); L0, L1, w = .24, 1.18, .36
        g.append(grid('v', lambda u, v, d=d, p=p: (d[None]*(L0+(L1-L0)*v)[:, None]+p[None]*(.03+w*u)[:, None]+np.array([0, 0, 1.])*(.02+.03*np.sin(u*math.pi))[:, None]), 5, edges(12, (.33, .66)), lambda P_, n, d=d: np.where((((P_@d-L0)/(L1-L0)*3).astype(int) % 2 == 0)[:, None], hexrgb('#fffaf0'), hexrgb('#f8b4c4')), wrap=False, flip=True))
        g.append(grid('v2', lambda u, v, d=d, p=p: (d[None]*(L0+(L1-L0)*v)[:, None]+p[None]*(.03+w*u)[:, None]+np.array([0, 0, 1.])*(.016+.03*np.sin(u*math.pi))[:, None]), 5, 6, '#e8dcd8', wrap=False, flip=False))
        for t in (.24, .55, .86, 1.18): g.append(tub([d*t+p*.0+np.array([0, 0, .03]), d*t+p*.20+np.array([0, 0, .062]), d*t+p*.40+np.array([0, 0, .035])], .011, 5, '#a8744c'))
        g.append(tub([d*.24+p*.39+np.array([0, 0, .03]), d*1.18+p*.39+np.array([0, 0, .03])], .011, 5, '#a8744c'))
    return fuse('canh', [sculpt('hub', o, .012, tris_max=300)]+g, pivot=(0, 0, 0))
def giotdo(r_, name='giot', c=(0, 0, 0), n1=16, n2=12): return grid(name, lambda u, v: np.stack([c[0]+r_*np.sin(v*math.pi)*np.cos(u*2*math.pi)*(1-.35*v), c[1]-r_*np.cos(v*math.pi)*(1+.35*v), c[2]+r_*np.sin(v*math.pi)*np.sin(u*2*math.pi)*(1-.35*v)], 1), n1, n2, lambda P_, n: mix(mix('#ee8a1c', '#ffb83c', ss(n[:, 1], -.6, .5)), '#fff2c0', ss(n[:, 1]*.6+n[:, 0]*-.4+n[:, 2]*.5, .80, .93)), flip=True)
@P('thia')
def f():   # thìa có một giọt lòng đỏ
    t = sculpt('thia', [(ell((0, 0, 0), .040, .013, .030), '#c8d4e0'), (ell((0, .009, 0), .031, .008, .022), '#eef4f8'), (cap((.036, .002, 0), (.17, .03, 0), .0065, .0085), '#4a94b0')], .0034, tris_max=700, pivot=(0, 0, 0)); g = giotdo(.019, 'giot', (0, .022, 0)); set_pivot(g, (0, .022, 0)); return [t, g]
@P('giot2')
def f(): return giotdo(.020)
@P('khay')
def f(): return sculpt('khay', [(box((0, .010, 0), .20, .010, .16, .01), '#f8c8d0'), ([box((0, .022, s*.155), .205, .018, .010, .008) for s in (-1, 1)]+[box((s*.197, .022, 0), .010, .018, .16, .008) for s in (-1, 1)], '#e8829c')], .006, tris_max=900)
@P('khaytrung')
def f():   # khay trứng, có vỏ đã tách
    q = [((-.05+.05*i, .036, -.028+.056*j)) for i in range(3) for j in range(2)]; v = [q[4], q[5]]
    return sculpt('k', [(box((0, .014, 0), .085, .014, .062, .01), '#a8c8b8'), ([ell(p, .021, .026, .021) for p in q[:3]], '#f8dcb8'), ([ell((p[0], .028, p[2]), .021, .016, .021) for p in q[3:]], '#fff0dc'), ([ell((p[0], .042, p[2]), .016, .005, .016) for p in q[3:]], '#e8c8a4')], .0044, tris_max=1200)
# ── bánh chanh nhỏ đội mũ kem
def vom(c): return lambda P_, n: mix(c, '#ffe6b0', ss(n[:, 1], .2, 1)*.6)
@P('banhnho', elev=28)
def f():
    def de(u, v):
        a = u*2*math.pi; pr = [(0, 0), (.058, 0), (.082, .036), (.080, .042), (.070, .038), (0, .036)]; S = np.linspace(0, 1, 6); rr = np.interp(v, S, [p[0] for p in pr]); return np.stack([rr*(1+.045*np.cos(a*14)*(v < .75)*(v > .15))*np.cos(a), np.interp(v, S, [p[1] for p in pr]), rr*(1+.045*np.cos(a*14)*(v < .75)*(v > .15))*np.sin(a)], 1)
    de_ = fuse('de', [grid('d', de, 56, edges(16, (.8,)), lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) < .0712)[:, None] & (P_[:, 1] > .02)[:, None], hexrgb('#ffd83c'), mix('#c8843c', '#f0c078', ss(n[:, 1]*.4+P_[:, 1]*18, 0, .9))), flip=True)])
    NAU = lambda P_, n: mix(mix('#fff0d0', '#f8d49c', ss(P_[:, 1], .04, .10)), '#c87c34', ss(P_[:, 1]*7+.35*np.cos((P_[:, 1]-.038)/.105*4*2*math.pi)+n[:, 1]*.3, .55, 1.15)*.95)
    a, b = chop(.066, .105, 4, (0, .036, 0), uon=.012, name='kem'), chop(.068, .112, 4, (0, .036, 0), NAU, uon=.012, name='nau'); set_pivot(a, (0, .036, 0)); set_pivot(b, (0, .036, 0)); return [de_, a, b]
@P('tuikem')
def f(): return sculpt('tui', [(lathe(curve([(.004, -.075), (.012, -.05), (.040, .01), (.050, .05), (.034, .085), (.014, .10)], 4)), lambda P_, n: stripes('#fffaf4', '#f8b4c8', 90, 1)(P_, n)), (cyl((0, -.10, 0), (0, -.055, 0), .006, .014), '#c8d4e0'), (ell((0, .11, 0), .022, .016, .016), '#f8b4c8')], .005, tris_max=900)
@P('xuong')
def f(): return sculpt('dia', [(lathe([(0, 0), (.07, 0), (.105, .035), (.095, .038), (.06, .012), (0, .012)]), '#5aa8c8'), ([cap((-.045, .034, .01), (.045, .034, -.005), .014)]+[ball((s*.05, .034, .01+q*.016), .017) for s in (-1, 1) for q in (-1, 1)], '#e8b46c')], .0042, tris_max=700)
@P('cualo')
def f(): return [sculpt('kinh', [(box((0, 0, 0), .33, .23, .004, .003), lambda P_, n: mix('#ffd070', '#f08a34', ss(np.hypot(P_[:, 0]/.33, P_[:, 1]/.23), .2, 1.2)))], .012, tris_max=300)]+[fuse('b', [chop(.05, .09, 3, (x, -.10, .012), '#fff2d8', 12) for x in (-.18, 0, .18)]+[tub([(x-.0, -.145, .02), (x, -.10, .02)], .055, 14, '#b8702c') for x in (-.18, 0, .18)]+[tub([(-.32, -.15, .02), (.32, -.15, .02)], .008, 6, '#5c5464')])]
# ══ khu c: nửa chiếc tô khổng lồ, mặt cắt quay ra ngoài
BW, BH, BD, WL = 1.50, 1.08, .56, .92
def px(h, B=BW, H=BH): return B*np.clip(1-(1-np.clip(h/H, 0, 1))**2.6, 0, 1)**(1/2.6)
def nuato(off=0., H=BH):   # u: nửa vòng sau, v: đáy -> miệng
    def f(u, v): h = H*(v**1.6); w = px(h, BW, BH)+off; a = math.pi*(1+u); return np.stack([w*np.cos(a), h-off*(1-v)**2, (w*BD/BW)*np.sin(a)], 1)
    return f
@P('bigto', elev=10, azim=0)
def f():
    def tr(P_, n): y = P_[:, 1]; k = mix('#eccb7c', '#fff3c6', ss(y+nz3(P_, 3)*.10, .0, .9)); return np.where((y > WL)[:, None], hexrgb('#e4f4f4'), k)
    vv = sorted(set(np.round(np.linspace(0, 1, 20), 4)) | {round((q/BH)**(1/1.6), 4) for q in (WL-.004, WL+.004)}); vo = [grid('trong', nuato(), 40, vv, tr, wrap=False, flip=False), grid('ngoai', nuato(.075), 40, 16, '#4a9cb4', wrap=False, flip=True)]
    hs = np.linspace(0, 1, 60)**1.6*BH; q = [(-px(h), h) for h in hs[::-1]]+[(px(h), h) for h in hs[1:]]; o = [(-px(h)-.075, h-.075*(1-(h/BH)**(1/1.6))**2) for h in hs[::-1]]+[(px(h)+.075, h-.075*(1-(h/BH)**(1/1.6))**2) for h in hs[1:]]; q, o = np.array(q), np.array(o); M = len(q)
    def mep(u, v): i = np.round(v*(M-1)).astype(int); a = q[i]+(o[i]-q[i])*u[:, None]; return np.stack([a[:, 0], a[:, 1], np.full(len(i), .004)], 1)
    vo.append(grid('mep', mep, 2, M, '#fffaf0', wrap=False, flip=False)); vo.append(tub([((BW+.04)*math.cos(a), BH, (BW+.04)*BD/BW*math.sin(a)) for a in np.linspace(math.pi, 2*math.pi, 40)], .05, 8, '#f08aa4')); vo += [bi((s*(BW+.04), BH, 0), .052, '#f08aa4') for s in (-1, 1)]
    vo.append(grid('mat', lambda u, v: np.stack([px(WL)*.985*v*np.cos(math.pi*(1+u)), WL+0*u, px(WL)*.985*v*BD/BW*np.sin(math.pi*(1+u))], 1), 40, 5, lambda P_, n: mix('#fff6cc', '#ffffff', ss(np.sin(P_[:, 0]*9+P_[:, 2]*14), .2, 1)), wrap=False, flip=True))
    vo.append(tub([(x, WL, .006) for x in np.linspace(-px(WL), px(WL), 12)], .012, 6, '#ffffff'))
    for x, y, r_ in ((-1.22, .74, .07), (-.62, .14, .065), (.12, .12, .065), (1.02, .26, .07), (-1.16, .34, .06), (1.28, .80, .065), (-.12, .82, .06)):   # cuộn len nhỏ ở xa
        z = -BD*math.sqrt(max(0, 1-(x/max(.1, float(px(y))))**2))+r_*1.4; vo += [bi((x, y, z), r_*.92, '#e6dcec', 10, 7), tub([(x+r_*1.06*math.sin(t*math.pi)*math.cos(t*26), y-r_*1.06*math.cos(t*math.pi), z+r_*1.06*math.sin(t*math.pi)*math.sin(t*26)) for t in np.linspace(.03, .97, 52)], r_*.17, 4, '#ffffff'), bi((x+r_*.9, y+r_*.7, z+r_*.6), r_*.32, XANH, 6, 5), bi((x-r_*.9, y-r_*.4, z+r_*.7), r_*.32, CAM, 6, 5)]
    vo.append(sculpt('chan', [(lathe([(0, -.0), (.62, -.0), (.52, .10), (.44, .13), (0, .13)], (0, -.13, -.02), n=36), '#f08aa4')], .02, tris_max=500))
    return fuse('to', vo)
@P('bigphoi', elev=10)
def f():
    g = phoi(1.28, .25, .74, 5, '#f2907c', .013, 'phoi', (0, .24, 0), wire='#b4c4d8', raw=True); 
    return fuse('phoi', [g, tub([(0, 1.45, 0), (0, 1.98, 0)], .035, 10, '#a8b8c8')], pivot=(0, .24, 0))
def mat(c, s=1.0): return [bi((c[0]+q*.026*s, c[1], c[2]), .0105*s, '#4a3448', 7, 5) for q in (-1, 1)]+[tub([(c[0]+.012*s*math.cos(a), c[1]-.010*s+.012*s*math.sin(a), c[2]+.003*s) for a in np.linspace(math.pi*1.1, math.pi*1.9, 6)], .0032*s, 4, '#4a3448')]
@P('len', elev=6, azim=0)
def f():   # sợi đạm cuộn tròn như cuộn len: hạt xanh ở ngoài, hạt cam nép vào trong
    R = .078; o = [bi((0, 0, 0), R*.93, lambda P_, n: mix('#d4d0e6', '#ffffff', ss(n[:, 1]*.5+n[:, 2]*.6, -.4, .7)), 16, 10)]
    for q, ax in ((0, 0), (1, 1)):
        pts = [np.array([R*math.sin(t*math.pi)*math.cos(t*34), -R*math.cos(t*math.pi), R*math.sin(t*math.pi)*math.sin(t*34)]) for t in np.linspace(.04, .96, 84)]; pts = [p if ax == 0 else np.array([p[1], p[0], p[2]])*.985 for p in pts]; o.append(tub(pts, .0115, 5, ('#ffffff', '#dcd4f2')[q]))
    o += [bi((.092*math.cos(a), .092*math.sin(a), .028), .023, XANH, 10, 7) for a in (.6, 2.2, 3.7, 5.4)]+[bi((.066*math.cos(a), .066*math.sin(a), .058), .015, CAM, 9, 6) for a in (1.45, 3.05, 6.2)]+mat((0, .002, .098), 1.15); return fuse('len', o, pivot=(0, 0, 0))
def ao(a0, a1, R, name, s=1.0, nb=5):   # một sợi đạm đã duỗi ra, ôm nửa cung quanh bọt: hạt cam quay vào khí, hạt xanh quay ra nước, hai đầu là hai bàn tay
    A_ = np.linspace(a0, a1, 40); rr = R+.052*s+.012*s*np.sin((A_-a0)/(a1-a0)*nb*2*math.pi); o = [tub([(r_*math.cos(a), r_*math.sin(a), .05*s) for a, r_ in zip(A_, rr)], .019*s, 6, lambda P_, n: mix('#d8d4ea', '#ffffff', ss(n[:, 1]*.4+n[:, 2]*.7, -.2, .7)))]
    for k in range(nb): a = a0+(a1-a0)*(k+.5)/nb; c, d = math.cos(a), math.sin(a); o += [bi(((R-.012*s)*c, (R-.012*s)*d, .06*s), .021*s, CAM, 9, 6), bi(((R+.112*s)*c, (R+.112*s)*d, .05*s), .026*s, XANH, 9, 6), tub([((R+.0*s)*c, (R+.0*s)*d, .055*s), ((R+.10*s)*c, (R+.10*s)*d, .05*s)], .008*s, 4, '#ffffff')]
    o += [bi(((R+.052*s)*math.cos(a), (R+.052*s)*math.sin(a), .058*s), .031*s, '#ffc4ac', 10, 7) for a in (a0, a1)]; m = (a0+a1)/2; c = ((R+.052*s)*math.cos(m), (R+.052*s)*math.sin(m)+.004*s, .074*s); o += mat(c, 1.25*s); return fuse(name, o, pivot=((R+.05*s)*math.cos(m), (R+.05*s)*math.sin(m), .05*s))
def bongkhi(R, name='bong', c=(0, 0, 0)): return bi(c, R, lambda P_, n: mix('#a8dcf4', '#eefaff', ss(n[:, 1]*.5+n[:, 2]*.2-n[:, 0]*.3, -.5, .9)), 28, 18)
def loe(R): return [grid('loe', lambda u, v: np.stack([-R*.52+R*.13*v*np.cos(u*2*math.pi)-.0*v, R*.52+R*.20*v*np.sin(u*2*math.pi), np.full(len(u), R*.70)-.04*R*v*v], 1), 14, 4, '#ffffff', flip=True)]
D90 = math.pi/2
@P('bongto', elev=4, azim=0)
def f():
    R = .30; b = fuse('bong', [bongkhi(R)], pivot=(0, 0, 0)); s = fuse('loe', loe(R), pivot=(0, 0, 0)); e = .07; aos = [ao(D90*k+math.pi/4*0+e, D90*(k+1)-e, R, f'ao{k+1}') for k in range(4)]; lu = []
    for t in (-.55, 0, .55):   # áo lưới trước mặt bọt
        lu.append(tub([(R*1.05*math.sin(t)*math.cos(q), R*1.05*math.sin(q), R*1.05*math.cos(t)*math.cos(q)) for q in np.linspace(-1.42, 1.42, 18)], .0085, 5, '#ffffff')); lu.append(tub([(R*1.05*math.cos(t)*math.sin(q), R*1.05*math.sin(t), R*1.05*math.cos(t)*math.cos(q)) for q in np.linspace(-1.42, 1.42, 18)], .0085, 5, '#ffffff'))
    return [b, s]+aos+[fuse('luoi', lu, pivot=(0, 0, 0))]
@P('bongnho', elev=4, azim=0)
def f():
    R, s = .165, .62; b = fuse('bong', [bongkhi(R)], pivot=(0, 0, 0)); l = fuse('loe', loe(R), pivot=(0, 0, 0)); e = .10
    return [b, l, ao(math.pi+e, math.pi*1.5-e, R, 'd1', s, 3), ao(math.pi*1.5+e, 2*math.pi-e, R, 'd2', s, 3), ao(e, D90-e, R, 't1', s, 3), ao(D90+e, math.pi-e, R, 't2', s, 3)]
BT = [(-.42, .53, .075), (-.12, .34, .09), (.22, .66, .10), (.62, .50, .085), (.98, .72, .07), (1.12, .38, .08)]
@P('botnho')
def f(): return [fuse(f'b{k+1}', [bi((x, y, .02), r_, lambda P_, n: mix('#a8dcf4', '#f4fcff', ss(n[:, 1]*.6+n[:, 2]*.4, -.3, .9)), 14, 9), grid('l', lambda u, v, x=x, y=y, r_=r_: np.stack([x-r_*.4+r_*.18*v*np.cos(u*2*math.pi), y+r_*.45+r_*.2*v*np.sin(u*2*math.pi), np.full(len(u), .02+r_*.86)], 1), 8, 3, '#ffffff', flip=True)], pivot=(x, y, .02)) for k, (x, y, r_) in enumerate(BT)]
@P('longdo')
def f(): return giotdo(.085, n1=26, n2=18)
@P('doimay', elev=8, azim=0)
def f():   # đồi mây: vô số bọt có áo chen nhau
    R_ = np.random.RandomState(5); pr = []; 
    for lv, (y, w, n, rr) in enumerate(((.06, .98, 12, .20), (.24, .80, 10, .20), (.42, .58, 8, .185), (.58, .36, 5, .165), (.72, .16, 3, .14))):
        for k in range(n): t = (k+.5)/n*2-1; pr.append(ell((t*w+R_.uniform(-.03, .03), y+R_.uniform(-.03, .03), -.10+(.10 if k % 2 else -.02)), rr*R_.uniform(.88, 1.1)))
    b = sculpt('doi', [(pr, lambda P_, n: mix('#c4cbe8', '#ffffff', ss(n[:, 1]*.5+n[:, 2]*.55+nz3(P_, 9)*.12, -.35, .55)))], .026, tris_max=3400); t = chop(.15, .30, 3, (0, .78, -.06), uon=.05); return fuse('doi', [b, t], pivot=(0, 0, 0))
P.run()
