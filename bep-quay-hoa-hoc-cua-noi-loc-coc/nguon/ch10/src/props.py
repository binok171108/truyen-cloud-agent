import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch10/src/_raw/props')
W1, W2 = wood('#e8bc84', '#b8855a'), wood('#c8925c', '#94643f', axis=1)
BUT = lambda P_, n: mix(mix('#f0a82c', '#ffd24c', ss(n[:, 1]*.6+n[:, 2]*.35+nz3(P_, 26)*.12, -.7, .35)), '#fff0a0', ss(n[:, 1]*.7+n[:, 0]*-.3+n[:, 2]*.2, .5, 1.05)*.85)
WHIP = lambda P_, n: mix('#e6d4b8', '#fffdf4', ss(n[:, 1]*.6+n[:, 2]*.45+nz3(P_, 34)*.3, -.5, .6))
KEM, SUA, NSB = '#fff0c8', '#fbfdff', '#e4ecdc'      # kem tươi ngà vàng · sữa trắng · nước sữa bơ
VANG, XANH = '#f2b43c', '#3c80a6'
def child(p, c): bpy.context.view_layer.update(); c.parent = p; c.matrix_parent_inverse = p.matrix_world.inverted(); return c
def bi(c, r, col, us=9, vs=6, k=(1, 1, 1)):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*k[0]*np.sin(t)*np.cos(a), c[1]-r*k[1]*np.cos(t), c[2]+r*k[2]*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
def lat(name, segs, us=26, c=(0, 0, 0)):   # mặt tròn xoay sơn nét: mỗi đoạn [(điểm…), màu]
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out)
# ── hũ nhựa trong có nắp vặn: ruột là từng chặng riêng
R, H = .105, .27
def hu(c=(0, 0, 0), sfx='', nap=VANG, kinds=('kem1', 'kem2', 'bo')):
    x, y, z = c; o = []; C = lambda q: (q[0]+x, q[1]+y, q[2]+z)
    o.append(lat('glass_vo'+sfx, [([(0, .002), (R*.92, .002), (R, .018), (R, H-.03), (R*.9, H-.004), (R*.9, H)], '#d4f0fa')], 24, c))
    o.append(fuse('vien'+sfx, [lat('v', [([(R*.93, .001), (R*1.015, .008), (R*1.01, .020)], '#8fd0e4')], 24, c), lat('v', [([(R*1.012, .185), (R*1.02, .19), (R*1.02, .212), (R*1.012, .217)], nap)], 24, c)]))
    n = lat('nap'+sfx, [([(R*.97, H-.018), (R*1.05, H-.014), (R*1.05, H+.024), (R*.98, H+.034), (0, H+.036)], nap)], 24, c)
    g = fuse('nap'+sfx, [n]+[bi(C((R*1.05*math.cos(a), H+.005, R*1.05*math.sin(a))), .010, mix(nap, '#ffffff', np.array([.35]))[0], 6, 4, (1, 1.7, 1)) for a in np.linspace(0, 2*math.pi, 13)[:-1]]+[bi(C((R*.55, H+.037, R*.3)), .020, '#fffaf0', 8, 4, (1, .35, 1))], pivot=C((0, H, 0))); o.append(g)
    q = R*.93
    if 'kem1' in kinds: o.append(lat('kem1'+sfx, [([(0, .008), (q*.9, .008), (q, .022), (q, .168)], KEM), ([(q, .168), (0, .170)], '#fff8e2')], 24, c))
    if 'kem2' in kinds:   # kem bông: phồng cao, dính đầy thành hũ
        def f(u, v): a = u*2*math.pi; t = np.minimum(v/.6, 1); w = np.clip((v-.6)/.4, 0, 1); r = np.where(v < .6, q*(.97+.03*np.sin(a*5+t*9)), q*(1-w)); yy = np.where(v < .6, .008+t*.215+.012*np.sin(a*4)*t, .223+.03*np.sin(w*math.pi*.5)+.012*np.sin(a*4)*(1-w)+.012*np.sin(w*9+a)); return np.stack([x+r*np.cos(a), y+yy, z+r*np.sin(a)], 1)
        o.append(grid('kem2'+sfx, f, 26, 16, lambda P_, n: mix('#ecd9b4', '#fffdf2', ss(np.sin((P_[:, 1]-y)*88+np.arctan2(P_[:, 2]-z, P_[:, 0]-x)*2)*.6+n[:, 1]*.6+n[:, 2]*.3, -.5, .8)), flip=True)); set_pivot(o[-1], C((0, .008, 0)))
    if 'bo' in kinds:   # cục bơ vàng nằm trong nước sữa bơ
        nuoc = lat('n', [([(0, .008), (q*.9, .008), (q, .022), (q, .108)], NSB), ([(q, .108), (0, .109)], '#f6faf0')], 24, c)
        cuc = sculpt('c', [([ell(C((.0, .118, .032)), .074, .058, .062), ell(C((-.036, .135, .03)), .040, .040, .045), ell(C((.040, .108, .05)), .036, .036, .040), ell(C((.022, .152, .02)), .036, .030, .036)], BUT)], .0052, tris_max=620)
        o.append(fuse('bo'+sfx, [nuoc, cuc], pivot=C((0, .1, 0))))
    if 'sua' in kinds: o.append(lat('sua'+sfx, [([(0, .008), (q*.9, .008), (q, .022), (q, .168)], SUA), ([(q, .168), (0, .170)], '#ffffff')], 24, c))
    if 'bot' in kinds:
        r = random.Random(3); o.append(fuse('bot'+sfx, [bi(C((q*.86*math.cos(a), .178+.008*(k % 3), q*.86*math.sin(a))), .019+.006*(k % 2), '#ffffff' if k % 2 else '#9ad4f0', 8, 5) for k, a in enumerate(np.linspace(0, 2*math.pi, 17)[:-1])]+[bi(C((r.uniform(-.05, .05), .180, r.uniform(-.05, .05))), .024, '#ffffff', 8, 5) for _ in range(5)], pivot=C((0, .17, 0))))
    return o
@P('hukem')
def f(): return hu()
@P('bapbenh', elev=8, azim=-8)
def f():   # bập bênh lắc hai hũ cùng một lúc
    XJ, YP = .30, .20
    chan = sculpt('chan', [(box((0, .016, 0), .20, .016, .11, .012), W1), (extr([(-.09, .03), (.09, .03), (.022, YP), (-.022, YP)], .06, (0, 0, 0)), '#4a94b0'), ([cyl((0, YP, -.05), (0, YP, .05), .026)], '#f0c45c')], .0068, tris_max=700)
    don = sculpt('don', [(box((0, YP+.022, 0), .46, .014, .085, .010), W1), ([ring((s*XJ, YP+.052, 0), R*1.10, .014, n=22) for s in (-1, 1)], '#e8705c'), ([cap((s*.45, YP+.02, 0), (s*.52, YP+.055, 0), .018) for s in (-1, 1)], '#e8705c')], .0068, tris_max=1300, pivot=(0, YP, 0))
    y = YP+.036; k = hu((-XJ, y, 0), 'A')+hu((XJ, y, 0), 'B', XANH, ('sua', 'bot')); [child(don, c) for c in k]; return [chan, don]+k
@P('tosua', elev=18)
def f():   # tô thủy tinh: sữa ở dưới, lớp kem vàng ngà nổi lên trên; cái vợt hớt kem
    r = .19; v = lat('glass_to', [([(0, .004), (r*.8, .004), (r, .03), (r, .205)], '#d4f0fa')], 28); m = sculpt('mieng', [(ring((0, .205, 0), r, .008, n=26), '#8fd0e4')], .0048, tris_max=560)
    return [v, m, lat('sua', [([(0, .008), (r*.76, .008), (r*.95, .034), (r*.95, .115)], SUA)], 28), lat('kem', [([(r*.955, .115), (r*.955, .165)], '#ffdc84'), ([(r*.955, .165), (0, .167)], '#fff0bc')], 28),
            sculpt('vot', [(lathe([(0, -.012), (.05, -.006), (.064, .006), (.056, .008), (0, .000)], (.045, .172, .05)), STEEL), (cap((.09, .178, .03), (.25, .33, -.04), .008), W2)], .0044, tris_max=520)]
# ── c · thùng đánh bơ khổng lồ, mở nửa trước
RB, RT, HT = .96, .76, 1.96
rad = lambda y: RB+(RT-RB)*y/HT
MUC = 1.66     # mực nước
@P('thung', elev=8, azim=-6)
def f():
    A0 = math.radians(26); TA = lambda u: A0-(math.pi+2*A0)*u     # vách ôm quá nửa vòng, chừa cửa phía trước
    def back(o, y0=.10):
        def g(u, v): a = TA(u); y = y0+(HT-y0)*v; r = rad(y)+o; return np.stack([r*np.cos(a), y, r*np.sin(a)], 1)
        return g
    def van(P_, n): a = np.arctan2(P_[:, 2], P_[:, 0]); return mix('#b87c48', '#f4d09a', ss(np.abs(np.sin(a*9)), .06, .3)*(.85+.2*nz3(P_*np.array([1, .2, 1]), 9)))
    LQ = lambda P_, n: np.where((P_[:, 1] > MUC)[:, None], van(P_, n), mix('#6cc0e4', '#c4ecf8', ss(P_[:, 1], .1, MUC)))
    trong = grid('t', back(0), 30, edges(8, ((MUC-.10)/(HT-.10),)), LQ, wrap=False, flip=False, jitter=0); ngoai = grid('n', back(.07, .0), edges(37, [k/18 for k in range(1, 18)]), 4, van, wrap=False, flip=True)
    day = grid('d', lambda u, v: np.stack([rad(.1)*v*np.cos(u*2*math.pi), .10+0*u, rad(.1)*v*np.sin(u*2*math.pi)], 1), 26, 3, '#a8def2', flip=True, jitter=0)
    mat = grid('m', lambda u, v: np.stack([rad(MUC)*v*np.cos(TA(u)), MUC+0*u, rad(MUC)*v*np.sin(TA(u))], 1), 24, 2, '#e8fbff', wrap=False, flip=False, jitter=0)
    HB = .26; ct = grid('c', lambda u, v: np.stack([(rad(0)+np.interp(v, [0, .5, .75, 1], [.07, .05, .0, -.01]))*np.cos(u*2*math.pi), np.interp(v, [0, .5, .75, 1], [0, HB, HB, .10]), (rad(0)+np.interp(v, [0, .5, .75, 1], [.07, .05, 0, -.01]))*np.sin(u*2*math.pi)], 1), 54, [0, .5, .75, 1], van, flip=True)
    G = metal('#e8b04c', '#fff0b0', '#b07838'); e = [cap(((rad(.05)+.03)*math.cos(A0)*s, .05, (rad(.05)+.03)*math.sin(A0)), ((rad(HT)+.03)*math.cos(A0)*s, HT, (rad(HT)+.03)*math.sin(A0)), .055, .050) for s in (-1, 1)]
    dai = [t for y in (.62, 1.24) for t in ring((0, y, 0), rad(y)+.075, .030, n=24, a0=180-26, a1=360+26)]+ring((0, HT, 0), rad(HT)+.03, .058, n=30)+ring((0, HB-.03, 0), rad(0)+.055, .028, n=30)
    return [fuse('vo', [trong, ngoai, day, mat, ct]), sculpt('go', [(e, W2), (dai, G)], .021, tris_max=2300),
            sculpt('can', [([cap((0, 1.50, -.42), (0, 2.62, -.42), .038)], '#e8705c'), (ball((0, 2.64, -.42), .072), '#f0c45c'), ([box((0, 1.46, -.42), .46, .035, .10, .03), box((0, 1.46, -.42), .10, .035, .32, .03)], W1)], .016, tris_max=800, pivot=(0, 1.46, -.42))]
CO = ('#ff7f9c', '#a184ec', '#ff9a4c')
TAM = [(-.40, .66), (.40, .70), (0, 1.20)]     # tâm ba chùm
S0 = [(-.60, .46), (-.16, .42), (-.62, 1.02), (.60, .50), (.22, .60), (.60, 1.08), (-.22, 1.02), (.20, 1.20), (-.18, 1.45)]
def giot(name, c, r, ao=None, us=16):   # giọt béo có mặt cười; áo mỏng là mảnh con để cởi ra được
    x, y, z = c; F = lambda a, b, d=1.0: (x+a*r, y+b*r, z+math.sqrt(max(.02, 1-a*a-b*b))*r*d)
    o = fuse(name, [bi(c, r, BUT, us, 10)]+[bi(F(s*.30, .30), r*.115, '#4a3040', 7, 5, (1, 1.35, .6)) for s in (-1, 1)]+[bi(F(s*.27, .36, 1.05), r*.04, '#ffffff', 5, 4) for s in (-1, 1)]+[bi(F(s*.52, .10, .97), r*.12, '#ff9470', 6, 4, (1, .7, .4)) for s in (-1, 1)]+[bi(F(q*.16, .06+.05*q*q*1.2, 1.0), r*.045, '#4a3040', 5, 4) for q in (-1, -.5, 0, .5, 1)], pivot=c)
    if ao is None: return [o]
    def g(u, v): a = u*2*math.pi; top = .54+.045*np.sign(np.sin(a*7)); t = v*math.pi*top; q = r*1.085; return np.stack([x+q*np.sin(t)*np.cos(a), y-q*np.cos(t), z+q*np.sin(t)*np.sin(a)], 1)
    cc = mix(ao, '#ffffff', np.array([.45]))[0]; s = fuse('ao'+name[1:], [grid('a', g, 28, edges(7, (.82,)), lambda P_, n: np.where((P_[:, 1]-y > -.08*r)[:, None] , cc, mix(ao, '#ffffff', ss(n[:, 0]*-.4+n[:, 2]*.3, .2, 1.1)*.4)), flip=True, jitter=0)]+[bi(F(.0, b, 1.10), r*.075, '#fffaf0', 6, 4) for b in (-.32, -.60)], pivot=c); return [o, child(o, s)]
@P('kem', elev=2, azim=0)
def f():   # chín giọt béo mặc áo và ba bong bóng khí; gốc trùng gốc thùng
    out = []
    for i, (x, y) in enumerate(S0): out += giot(f'b{i+1}', (x, y, .04+.05*(i % 2)), .150, CO[i//3])
    for k, (x, y) in enumerate(TAM):
        out.append(fuse(f'khi{k+1}', [bi((x, y, -.02), .165, lambda P_, n: mix('#d4f2fc', '#ffffff', ss(n[:, 1]*.6-n[:, 0]*.5, .1, .9)), 16, 10), bi((x-.06, y+.075, .105), .026, '#ffffff', 6, 4)], pivot=(x, y, -.02)))
    return out
for k in range(3):
    @P(f'cum{k+1}', elev=2, azim=0)
    def f(k=k):   # chùm giọt béo đã rách áo, dính vào nhau
        a0 = (90, 90, 30)[k]; q = [giot('g', (.118*math.cos(math.radians(a0+120*i)), .118*math.sin(math.radians(a0+120*i)), .03*(i % 2)), .150, None, 14)[0] for i in range(3)]; return fuse('cum', q+[bi((0, 0, -.01), .13, BUT, 10, 7)], pivot=(0, 0, 0))
@P('cucbo', elev=4, azim=0)
def f():   # cục bơ to, vẫn còn kẹt vài giọt nước
    b = sculpt('c', [([ell((0, 0, -.02), .40, .31, .20), ell((-.20, .12, .0), .20, .19, .16), ell((.20, .10, .0), .21, .20, .16), ell((0, .20, .0), .20, .16, .15), ell((-.16, -.13, .02), .22, .17, .15), ell((.18, -.13, .02), .20, .17, .15)], BUT)], .015, tris_max=1100)
    z = .165; n = [bi((x, y, z+dz), r, lambda P_, n: mix('#4aace0', '#e4f8ff', ss(n[:, 1]*.7-n[:, 0]*.4, .1, .9)), 8, 6, (1, 1, .6)) for x, y, dz, r in ((-.27, -.10, -.03, .034), (.27, -.14, -.02, .040), (.05, -.23, -.01, .030), (-.26, .20, -.045, .028), (.29, .16, -.05, .030), (.03, .27, -.045, .032))]
    m = [bi((s*.105, .055, z+.035), .034, '#4a3040', 8, 6, (1, 1.35, .6)) for s in (-1, 1)]+[bi((s*.096, .072, z+.055), .011, '#ffffff', 5, 4) for s in (-1, 1)]+[bi((s*.175, -.008, z+.012), .036, '#ff9470', 8, 5, (1, .7, .4)) for s in (-1, 1)]+[bi((q*.058, -.028+.020*q*q, z+.036), .014, '#4a3040', 5, 4) for q in (-1, -.6, -.2, .2, .6, 1)]
    return fuse('cuc', [b]+n+m, pivot=(0, 0, 0))
@P('hatsua', elev=2, azim=0)
def f():   # sữa hộp: hạt béo tí xíu và thưa, áo đạm dày; quay quanh tâm
    r = random.Random(5); o = []
    for k in range(11): a = k*2.4; q = .07+.27*math.sqrt((k+.3)/11); c = (q*math.cos(a), q*math.sin(a), .0); o += [bi(c, .030, '#ffcf48', 8, 5), bi((c[0], c[1], -.012), .043, '#5a86c8', 9, 5, (1, 1, .55))]
    return fuse('hat', o, pivot=(0, 0, 0))
# ── cảnh 4 · bánh mì quết bơ
@P('banhmi', elev=34, azim=-8)
def f():   # lát bánh mì to trên thớt, lớp bơ lớn dần từ trái sang
    T = [(-.19, -.15), (.19, -.15), (.205, -.12), (.20, .05), (.235, .11), (.215, .17), (.15, .195), (0, .185), (-.15, .195), (-.215, .17), (-.235, .11), (-.20, .05), (-.205, -.12)]
    th = sculpt('thot', [(box((0, .014, .0), .36, .014, .24, .012), W1), (box((.41, .014, 0), .07, .013, .035, .012), W1)], .0075, tris_max=600)
    b = sculpt('banh', [(extr(T, .05, (0, .055, 0), (-90, 0, 0)), lambda P_, n: np.where((n[:, 1] > .75)[:, None], speck('#fff0cc', '#f4d8a0', 48)(P_, n), mix('#c47c3c', '#eeb068', ss(n[:, 2]+nz3(P_, 20)*.2, -.6, .9))))], .0062, tris_max=1100, ao=.1)
    def g(u, v): a = u*2*math.pi; q = v**.8; w = 1+.05*np.sin(a*5+1)+.03*np.sin(a*9); x = .172*q*w*np.sign(np.cos(a))*np.abs(np.cos(a))**.72; z = .010-.140*q*w*np.sign(np.sin(a))*np.abs(np.sin(a))**.72; y = .0825+.016*np.sqrt(np.clip(1-v**4, 0, 1))+.005*np.sin(x*52+np.sin(z*30)*1.5)*(1-v); return np.stack([x, y, z], 1)
    lop = grid('bo', g, 34, 9, lambda P_, n: mix('#f2ac2c', '#ffe066', ss(np.sin(P_[:, 0]*52+np.sin(P_[:, 2]*30)*1.5)*.5+n[:, 1]*.5, -.2, .9)), flip=True); set_pivot(lop, (-.17, .083, 0)); return [th, b, lop]
@P('daobo')
def f():   # dao gỗ quết bơ, gốc ở đầu lưỡi
    return [sculpt('dao', [(box((.07, .010, 0), .085, .008, .030, .008), W1), (cap((.15, .012, 0), (.33, .055, .02), .014, .018), '#e8705c')], .0048, tris_max=520), sculpt('cuc', [(ell((.03, .014, .0), .045, .020, .034), BUT)], .005, tris_max=180)]
@P('diabo', elev=22)
def f():   # khối bơ in hoa trên đĩa
    fl = [ell((.034*math.cos(a), .098, .034*math.sin(a)), .017, .007, .010, (0, -math.degrees(a), 0)) for a in np.linspace(0, 2*math.pi, 7)[:-1]]
    return [lat('dia', [([(.07, 0), (.075, .004), (.165, .022)], '#4a9cc0'), ([(.165, .022), (.17, .028), (.10, .016), (0, .015)], '#fffaf0')], 28), sculpt('bo', [(box((0, .055, 0), .092, .040, .062, .014), BUT), (fl+[ell((0, .099, 0), .013, .008, .013)], '#fff0a0')], .0044, tris_max=900)]
@P('binhsua')
def f():   # bình nước sữa bơ
    return [lat('binh', [([(0, .002), (.06, .002), (.08, .03), (.082, .08)], '#4a9cc0'), ([(.082, .08), (.076, .13), (.055, .175), (.058, .20)], '#fffaf0'), ([(.058, .20), (.050, .20), (.048, .172)], '#4a9cc0'), ([(.050, .176), (0, .176)], NSB)], 26), sculpt('quai', [(tube([(.075, .06, 0), (.125, .08, 0), (.125, .14, 0), (.062, .165, 0)], .010), '#4a9cc0')], .0044, tris_max=300)]
@P('banhcun')
def f():   # bát bánh xương của Cún Bơ
    def x(c, ry): d = (math.cos(math.radians(ry))*.045, 0, -math.sin(math.radians(ry))*.045); return [cap((c[0]-d[0], c[1], c[2]-d[2]), (c[0]+d[0], c[1], c[2]+d[2]), .014)]+[ball((c[0]+e*d[0]+q*d[2]*.35, c[1], c[2]+e*d[2]-q*d[0]*.35), .019) for e in (-1, 1) for q in (-1, 1)]
    return [lat('bat', [([(.115, 0), (.12, .004), (.108, .05)], '#e8705c'), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], '#fffaf0')], 24), sculpt('banh', [([x((-.02, .062, .02), 20), x((.02, .074, -.015), -35), x((.0, .088, .01), 80)], '#e8a85c')], .0040, tris_max=900)]
P.run()
