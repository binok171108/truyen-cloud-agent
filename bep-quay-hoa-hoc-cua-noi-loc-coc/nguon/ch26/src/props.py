import sys, json; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch26/src/_raw/props')
CR, BL, TE, CO, YE = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c'
HAT = json.load(open('/home/user/book/ch26/src/hat.json')); R = .074; HB = .135   # HB: tâm hàng hạt dưới cùng cao hơn đáy chai
def bi(c, r, col, nu=12, nv=8, hi=.35, s=(1, 1, 1)):
    def f(u, v): a, t = u*2*math.pi, v*math.pi; return np.stack([c[0]+s[0]*r*np.sin(t)*np.cos(a), c[1]-s[1]*r*np.cos(t), c[2]+s[2]*r*np.sin(t)*np.sin(a)], 1)
    k = colfn(col); return grid('b', f, nu, nv, lambda P_, n: mix(k(P_, n), '#ffffff', ss(n[:, 1]*.75+n[:, 2]*.35-n[:, 0]*.25, .35, 1.05)*hi*2), flip=True, jitter=0)
def dia(c, r, col, n=8, ry=None, r0=0): return grid('d', lambda u, v: np.stack([c[0]+(r0+(r-r0)*v)*np.cos(u*2*math.pi), c[1]+(r0+(r-r0)*v)*(ry or r)/r*np.sin(u*2*math.pi), c[2]+0*u], 1), n, 2, col, jitter=0, flip=r0 > 0 and False)
def vuong(p, du, dv, col, n=None, nu=2, nv=2):   # một mặt phẳng, quay về hướng n
    p, du, dv = (np.array(q, float) for q in (p, du, dv)); fl = np.dot(np.cross(du, dv), n) < 0 if n is not None else False
    return grid('v', lambda u, v: p+du*u[:, None]+dv*v[:, None], nu, nv, col, wrap=False, jitter=0, flip=bool(fl))
def khoi(c, s, col, top=None, skip=''):   # khối hộp mép sắc: c = tâm đáy, s = (rộng, cao, sâu)
    x, y, z = c; w, h, d = s; X, Z = w/2, d/2; o = []
    for k, (p, a, b, n) in dict(f=((x-X, y, z+Z), (w, 0, 0), (0, h, 0), (0, 0, 1)), k=((x-X, y, z-Z), (w, 0, 0), (0, h, 0), (0, 0, -1)), l=((x-X, y, z-Z), (0, 0, d), (0, h, 0), (-1, 0, 0)), r=((x+X, y, z-Z), (0, 0, d), (0, h, 0), (1, 0, 0)), t=((x-X, y+h, z-Z), (w, 0, 0), (0, 0, d), (0, 1, 0)), b=((x-X, y, z-Z), (w, 0, 0), (0, 0, d), (0, -1, 0))).items():
        if k not in skip: o.append(vuong(p, a, b, top if k == 't' and top else col, n, *((4, 4) if k in 'ft' else (2, 2))))
    return o
def tien(name, prof, col, n=28, c=(0, 0, 0), s=(1, 1), pivot=None):   # tiện tròn (s: dẹt theo x, z)
    q = np.array(prof, float); m = len(q)
    def f(u, v): t = v*(m-1); r = np.interp(t, range(m), q[:, 0]); y = np.interp(t, range(m), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+s[0]*r*np.cos(a), c[1]+y, c[2]+s[1]*r*np.sin(a)], 1)
    o = grid(name, f, n, m, col, flip=True, jitter=0); return set_pivot(o, pivot) if pivot else o
def mat(c, r):   # mắt, miệng, má
    z = c[2]+r*.95; e = [dia((c[0]+s*r*.34, c[1]+r*.14, z), r*.13, '#24435f', 7, r*.19) for s in (-1, 1)]
    def f(u, v): a = math.pi*(1.2+.6*u); q = r*(.28+.11*v); return np.stack([c[0]+q*np.cos(a), c[1]+r*.06+q*np.sin(a)*.9, z+.003+0*u], 1)
    return e+[grid('mi', f, 6, 2, '#24435f', wrap=False, jitter=0, flip=True)]
WA = lambda P_, n: mix('#6cc4f4', '#c4f0ff', ss(n[:, 1]*.8+n[:, 2]*.3, -.5, .9))
def hat(c, r=R, nu=12, nv=8):   # một hạt nước: bi xanh, hai bàn tay trắng khép trước bụng
    return [bi(c, r, WA, nu, nv, .28)]+mat(c, r)+[bi((c[0]+s*r*.62, c[1]-r*.42, c[2]+r*.62), r*.24, '#ffffff', 6, 4, 0) for s in (-1, 1)]
def thanh(a, b, r, col):
    a, b = np.array(a, float), np.array(b, float); d = (b-a)/np.linalg.norm(b-a); q = np.cross(d, (0, 0, 1.)); q = q/np.linalg.norm(q); w = np.cross(d, q)
    return grid('t', lambda u, v: a+(b-a)*v[:, None]+r*(np.cos(u*2*math.pi)[:, None]*q+np.sin(u*2*math.pi)[:, None]*w), 7, 2, col, flip=True, jitter=0)
SUONG = lambda P_, n: mix('#cfe4f6', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.4+nz3(P_, 60)*.3, -.2, .8))
# ── khu a
def chai_prof(b=0): return [(0, .004), (.052, 0), (.074+b*.2, .012), (.080+b*.6, .05), (.080+b, .12), (.080+b, .19), (.078+b*.5, .25), (.066+b*.2, .30), (.036, .345), (.030, .355), (.030, .39)]
@P('chai')
def f():   # chai nhựa đông cứng, bụng phồng; k1..k5 = lớp sương để bé phủi
    b = .030; pr = chai_prof(b); inn = [(r*.93, y*.985+.004) for r, y in pr]
    da = tien('da', inn[:-1]+[(0, .38)], lambda P_, n: mix(mix('#a4d8f2', '#f2fbff', ss(nz3(P_, 22)+nz3(P_, 60)*.4, -.35, .6)), '#ffffff', ss(n[:, 1]+n[:, 2]*.3, .3, 1.)*.6), 30)
    nhan = tien('nhan', [(.080+b+.003, .125), (.080+b+.0045, .128), (.080+b+.0045, .19), (.080+b+.002, .193)], '#3c86b8', 30); hoa = sum([[thanh((-.030*math.cos(a), .159-.030*math.sin(a), .1165), (.030*math.cos(a), .159+.030*math.sin(a), .1165), .0032, '#ffffff')] for a in (0, math.pi/3, 2*math.pi/3)], [])
    nap = [tien('n', [(0, .36), (.036, .36), (.041, .364), (.041, .40), (.036, .406), (0, .406)], lambda P_, n: mix('#c8443c', '#f27a64', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*14), -.3, .3)), 28)]
    S = [((-.055, .085, .085), .046, .034), ((.055, .095, .088), .045, .038), ((-.045, .165, .102), .050, .036), ((.052, .175, .100), .048, .034), ((.0, .245, .088), .055, .034), ((.0, .125, .108), .040, .030)]
    out = [da, tien('vo', pr, '#e8f6fc', 26), fuse('nhan', [nhan]+hoa), fuse('nap', nap, (0, .36, 0))]
    for k, (c, r, h) in enumerate(S):
        a = math.atan2(c[0], c[2]); q = lambda t, y, d: (d*math.sin(a+t), c[1]+y, d*math.cos(a+t)); d = math.hypot(c[0], c[2]); g = lambda t: (0, math.degrees(a+t), 0)
        out.append(sculpt(f'k{k+1}', [([ell(q(0, 0, d), r*.75, h, .017, g(0)), ell(q(.32, h*.35, d-.002), r*.55, h*.7, .016, g(.32)), ell(q(-.34, -h*.25, d-.003), r*.55, h*.7, .016, g(-.34))], SUONG)], .0050, tris_max=300, pivot=q(0, 0, d-.03)))
    return out
@P('chaithuong')
def f():   # chai nước thường để so: thẳng thớm
    pr = chai_prof(0); q = [(r*.92, y*.98+.004) for r, y in pr]
    return [tien('nuoc', q[:7]+[(0, .252)], lambda P_, n: mix('#4aa8dc', '#a8e2f8', ss(n[:, 1]+P_[:, 1]*1.5, 0, 1.)), 26), tien('vo', pr, '#e8f6fc', 26), tien('nhan', [(.0835, .125), (.085, .128), (.085, .19), (.082, .193)], '#3c86b8', 26), tien('nap', [(0, .352), (.036, .352), (.041, .356), (.041, .392), (.036, .398), (0, .398)], '#e2584c', 24)]
@P('hatden')
def f(): return [bi((0, 0, 0), .026, lambda P_, n: mix('#2c2630', '#6a5c64', ss(n[:, 1], .2, 1.)), 10, 7, .1)]
@P('binh')
def f():   # bình nước có vòi, quai bên phải; gốc ở đáy
    pr = [(0, 0), (.070, 0), (.092, .02), (.098, .09), (.082, .17), (.066, .205), (.076, .235), (.070, .238), (.058, .205), (0, .19)]
    return [fuse('binh', [tien('t', pr, lambda P_, n: np.where((np.abs(P_[:, 1]-.10) < .024)[:, None], hexrgb('#fffaf0'), hexrgb('#5aa4c8')), 28)]+[sculpt('q', [(tube([(.072, .205, 0), (.135, .20, 0), (.150, .13, 0), (.095, .06, 0)], .012), '#3c80a6')], .006, tris_max=420), sculpt('v', [([ell((-.078, .232, 0), .030, .010, .022)], '#5aa4c8')], .005, tris_max=200)])]
W, H, DD = .32, .25, .22   # hộp nhựa
def vohop(vien): return [fuse('vo', khoi((0, .002, 0), (W, H, DD), '#dff2fa', skip='t')+khoi((0, .004, 0), (W-.016, .006, DD-.016), '#eef8fc')), sculpt('mep', [([box((0, H, s*DD/2), W/2+.008, .009, .009, .006) for s in (-1, 1)]+[box((s*W/2, H, 0), .009, .009, DD/2+.008, .006) for s in (-1, 1)], vien)], .0062, tris_max=700)]
def naphop(col): return sculpt('nap', [(box((0, H+.018, 0), W/2+.012, .010, DD/2+.012, .010), col), (box((0, H+.032, 0), W/2-.03, .006, DD/2-.03, .006), CR)], .0068, tris_max=700, pivot=(0, H+.018, 0))
NU = lambda P_, n: mix('#2f8fd0', '#5fbcea', ss(P_[:, 1], 0, .17)); HN = .150
def nuoc(h, name='nuoc', k=.026): return fuse(name, khoi((0, .010, 0), (W-k, h, DD-k), NU, top='#b8ecfc', skip='b'), (0, .010, 0))
def da_u():   # phần đá nhô lên trên vạch, giữa hơi vồng
    X, Z = (W-.020)/2, (DD-.020)/2
    def f(u, v): x, z = X*(2*u-1), Z*(2*v-1); e = np.clip(1-np.maximum(np.abs(2*u-1), np.abs(2*v-1)), 0, 1); return np.stack([x,   .010+HN+.026+.022*np.cos((2*u-1)*math.pi/2)*np.cos((2*v-1)*math.pi/2)-0*e, z], 1)
    top = grid('t', f, 11, 9, lambda P_, n: mix('#d4eefa', '#ffffff', ss(nz3(P_, 26), -.4, .5)), wrap=False, flip=True, jitter=0)
    return fuse('u', [top]+khoi((0, .010+HN, 0), (2*X, .026, 2*Z), '#e8f7fe', skip='tb'), (0, .010+HN, 0))
def da_than():   # nước đông từ mặt xuống: khối đá lớn dần từ vạch xuống đáy
    return fuse('da', khoi((0, .008, 0), (W-.020, HN+.002, DD-.020), lambda P_, n: mix('#c4e6f6', '#f8fdff', ss(nz3(P_*np.array([1, .6, 1]), 16)+nz3(P_, 44)*.4, -.4, .5)), skip='b'), (0, .010+HN, 0))
@P('hopam')
def f(): return vohop('#f08a4c')+[nuoc(HN), naphop('#f08a4c')]
@P('hoplanh')
def f(): return vohop('#3c86b8')+[nuoc(HN), da_than(), da_u(), naphop('#3c86b8')]
@P('hopto')
def f():   # hộp để rót: vạch xanh chừa chỗ
    y = .010+.128; v = [vuong((-W/2-.001, y-.006, DD/2+.002), (W+.002, 0, 0), (0, .012, 0), '#2fae6a', (0, 0, 1)), dia((W/2-.035, y+.022, DD/2+.002), .010, '#2fae6a', 3)]
    return vohop('#5fae7c')+[nuoc(.19), fuse('vach', v), naphop('#5fae7c')]
@P('muiten')
def f():   # nhãn dán: mũi tên đỏ và vạch; gốc ở vạch
    return [fuse('mt', [vuong((-.115, -.006, 0), (.15, 0, 0), (0, .012, 0), '#e8483c', (0, 0, 1)), grid('tg', lambda u, v: np.stack([.022+.075*u, (2*v-1)*.044*u, .001+0*u], 1), 2, 2, '#e8483c', wrap=False, jitter=0), vuong((.095, -.020, .001), (.030, 0, 0), (0, .040, 0), '#e8483c', (0, 0, 1))])]
@P('lo')
def f():   # lò sưởi nhỏ bằng sứ để giữ ấm
    return sculpt('lo', [(box((0, .035, 0), .20, .035, .14, .02), '#e07860'), (box((0, .075, 0), .205, .010, .145, .01), '#fff0d8'), ([ell((x, .036, .140), .034, .020, .008) for x in (-.11, 0, .11)], '#ffc04c')], .0066, tris_max=1200)
@P('tuyetkhay')
def f():   # khay đầy tuyết
    return sculpt('khay', [(box((0, .026, 0), .21, .026, .15, .014), '#4a94b8'), ([ell((x, .054, z), .085, .026, .07) for x in (-.13, 0, .13) for z in (-.07, .06)], SUONG), (box((0, .066, 0), .17, .010, .115, .01), '#f4faff')], .0070, tris_max=1200)
@P('dongho')
def f():   # đồng hồ đêm: nửa trời sao, nửa mặt trời
    z = .030; c = (0, .20, 0); nen = grid('n', lambda u, v: np.stack([.135*v*np.cos(u*2*math.pi), .20+.135*v*np.sin(u*2*math.pi), z+0*u], 1), 36, 3, lambda P_, n: np.where((P_[:, 1] > .20)[:, None], hexrgb('#345f94'), hexrgb('#ffe9ac')), jitter=0)
    khung = sculpt('kh', [([ring((0, .20, .01), .145, .020, axis='z')], '#e8a04c'), (cyl((0, .20, -.015), (0, .20, .022), .14), '#c87c44'), ([box((0, .022, 0), .10, .022, .055, .016), box((0, .05, 0), .03, .03, .03, .01)], '#c87c44')], .0068, tris_max=1100)
    vach = [vuong((.108*math.cos(a)-.004, .20+.108*math.sin(a)-.004, z+.002), (.008, 0, 0), (0, .008, 0), CR if math.sin(a) > .1 else '#8a5c4c', (0, 0, 1)) for a in np.linspace(0, 2*math.pi, 13)[:-1]]
    sao = [dia((x, y, z+.002), .006, '#ffe690', 4) for x, y in ((-.05, .26), (.055, .275), (-.015, .295), (.02, .245))]+[dia((-.0, .145, z+.002), .022, '#f8a83c', 12)]
    return [fuse('mat', [khung, nen]+vach+sao), fuse('kim', [vuong((-.008, .19, z+.006), (.016, 0, 0), (0, .078, 0), '#e8483c', (0, 0, 1))], c), fuse('kimp', [vuong((-.0045, .19, z+.010), (.009, 0, 0), (0, .108, 0), '#fff4dc', (0, 0, 1)), dia((0, .20, z+.013), .014, '#e8483c', 10)], c)]
def ca(c1, c2, ngu=.0):   # cá quay mặt sang phải, đuôi là nút riêng
    bod = lambda P_, n: mix(mix(c1, c2, ss(P_[:, 1], .02, -.05)), '#ffffff', ss(np.abs(np.sin(P_[:, 0]*46)), .93, .99)*.35*(P_[:, 0] < .06)[:, None][:, 0])
    than = [([ell((0, 0, 0), .155, .088, .052), ell((.07, -.004, 0), .10, .080, .055)], bod), ([ell((-.01, .085, 0), .062, .034, .011, (0, 0, 12)), ell((.0, -.082, 0), .035, .026, .010, (0, 0, -30))], c1), (ell((.03, -.02, .052), .034, .018, .010, (0, 0, -25)), c1), (ell((.112, -.030, .044), .016, .010, .008), '#ff9c94')]
    b = fuse('than', [sculpt('t', than, .0062, tris_max=900), *[bi((.098, .018, q*.044), .024, '#ffffff', 10, 6, 0, (1, 1, .5)) for q in (-1, 1)], *[bi((.103, .016, q*.0535), .0155, '#24324a', 8, 5, .2, (1, 1, .4)) for q in (-1, 1)]])
    d = sculpt('duoi', [([ell((-.185, .040, 0), .052, .026, .010, (0, 0, -38)), ell((-.185, -.040, 0), .052, .026, .010, (0, 0, 38)), ell((-.150, 0, 0), .030, .022, .014)], c1)], .0062, tris_max=300, pivot=(-.135, 0, 0)); return [b, d]
@P('ca1')
def f(): return ca('#f0704c', '#ffd0a4')
@P('ca2')
def f(): return ca('#f4b030', '#fff0b4')
@P('ca3')
def f(): return ca('#6c78cc', '#d4dcfa')
# ── khu c: vòng sáu bạn
D6, R6 = .30, .102; O6 = (0, .90, .125); G6 = [30, 90, 150, 210, 270, 330]; p6 = lambda g, r=D6: (O6[0]+r*math.cos(math.radians(g)), O6[1]+r*math.sin(math.radians(g)), O6[2])
@P('vongsau', elev=8, azim=-8)
def f():
    hx = lambda r: [(r*math.cos(math.radians(60*k)), r*math.sin(math.radians(60*k))) for k in range(6)]
    be = sculpt('be', [([box((0, .205, -.02), .44, .205, .16, .04), box((0, .14, .28), .42, .14, .15, .04)], lambda P_, n: mix('#8cc8e8', '#eefaff', ss(n[:, 1]*.7+n[:, 2]*.3+nz3(P_, 7)*.35, -.35, .85))), (extr(hx(.60), .05, (0, O6[1], -.015)), '#f4fbff')], .0135, tris_max=1300)
    ban = grid('ban', lambda u, v: np.stack([v*.555*np.interp(u*6, range(7), [q[0] for q in hx(1)+[hx(1)[0]]]), O6[1]+v*.555*np.interp(u*6, range(7), [q[1] for q in hx(1)+[hx(1)[0]]]), .016+0*u], 1), 6, 5, lambda P_, n: mix('#4a92bc', '#2f6f9c', ss(np.hypot(P_[:, 0], P_[:, 1]-O6[1]), .1, .55)), jitter=0)
    o = [be, ban]+[dia((*p6(g)[:2], .019), .112, '#8ccaf0', 18) for g in G6]+[dia((*p6(g)[:2], .021), .092, '#3a7eaa', 18) for g in G6]
    o += sum([hat(p6(g), R6, 14, 9) for g in (30, 150, 270)], [])
    return [fuse('khung', o), fuse('tay', [thanh(p6(G6[k]), p6(G6[(k+1) % 6]), .026, '#ffffff') for k in range(6)]), fuse('trong', [dia((O6[0]+.125*math.cos(a), O6[1]+.125*math.sin(a), .06), .017, '#ffe27a', 8) for a in np.linspace(0, 2*math.pi, 13)[:-1]], O6)]
@P('hatnuoc')
def f(): return [fuse('hat', hat((0, 0, 0), R6, 14, 9))]
# ── chai nước khổng lồ, gốc ở giữa đáy
HX0, YV, SZ = .585, 1.13, .46   # nửa rộng, vai, độ dẹt
TH = [(0, .02), (.40, .02), (.50, .035), (.555, .075), (.580, .14), (HX0, .30), (HX0, .60), (HX0, .90), (.575, 1.04), (.52, YV+.01), (.40, 1.20), (.25, 1.245), (.165, 1.262)]
def cong(pts, r, col, nu=6):   # ống mảnh theo đường cong kín hoặc hở trong mặt phẳng z = 0
    q = np.array(pts, float); m = len(q); t = np.gradient(q, axis=0); t = t/np.linalg.norm(t, axis=1)[:, None]; nn = np.stack([-t[:, 1], t[:, 0]], 1)
    def f(u, v): i = np.rint(v*(m-1)).astype(int); a = u*2*math.pi; return np.stack([q[i, 0]+nn[i, 0]*r*np.cos(a), q[i, 1]+nn[i, 1]*r*np.cos(a), r*np.sin(a)], 1)
    return grid('c', f, nu, m, col, flip=False, jitter=0)
def chaito(st=None):
    than = tien('than', TH, '#dff3fc', 34, s=(1, SZ)); viens = [cong([(s*x, y) for x, y in TH[1:]], .020, '#3f86b0') for s in (-1, 1)]; [None for o in viens]
    vien = fuse('vien', viens+[thanh((-.41, .02, 0), (.41, .02, 0), .020, '#3f86b0')])
    def lung(y1, col, z, name, k=.955):   # tấm nước phía sau hạt
        ys = np.array([y for _, y in TH[2:]]); xs = np.array([x for x, _ in TH[2:]])
        return grid(name, lambda u, v: np.stack([(2*u-1)*k*np.interp(.04+(y1-.04)*v, ys, xs), .04+(y1-.04)*v, z+0*u], 1), 5, 14, col, wrap=False, jitter=0)
    nuocl = lung(.965, lambda P_, n: mix('#2878ba', '#4aa4dc', ss(P_[:, 1], .05, .96)), -.135, 'nuoc')
    mat_ = lung(.965, '#d4f4ff', -.128, 'x'); setV(mat_, KB(np.stack([K(V(mat_))[:, 0]*.99, .945+(K(V(mat_))[:, 1]-.04)/.925*.03, K(V(mat_))[:, 2]], 1)))
    co = fuse('co', [tien('c', [(.165, 1.262), (.150, 1.275), (.146, 1.40), (.146, 1.41)], '#c4e6f4', 26, s=(1, .9)), tien('g', [(.150, 1.262), (.185, 1.268), (.185, 1.292), (.150, 1.298)], '#3f86b0', 26, s=(1, .9))], (0, 1.262, 0))
    nap = fuse('nap', [tien('n', [(0, 1.375), (.180, 1.375), (.195, 1.388), (.195, 1.505), (.178, 1.525), (0, 1.525)], lambda P_, n: mix('#cc483e', '#f47e66', ss(np.sin(np.arctan2(P_[:, 2]/.9, P_[:, 0])*16), -.25, .25)), 48, s=(1, .9)), dia((0, 1.45, .182), .04, CR, 10)], (0, 1.375, 0))
    khan = sculpt('khan', [([ring((0, 1.315, 0), .185, .040)], stripes('#f2b84c', '#fff4dc', 30, 0, .5)), ([box((.13, 1.18, .19), .045, .12, .016, .012, (0, 0, 10))], stripes('#f2b84c', '#fff4dc', 40, 1, .5))], .0125, tris_max=700, pivot=(0, 1.262, 0))
    hs = [fuse(f'h{k}', hat((x, y+HB, 0)), (x, y+HB, 0)) for k, (x, y) in enumerate(HAT['long'])]; bg = HAT['bang']
    tay = fuse('tay', [thanh((bg[i][0], bg[i][1]+HB, 0), (bg[j][0], bg[j][1]+HB, 0), .021, '#ffffff') for i, j in HAT['noi']])
    bangl = lung(1.13, lambda P_, n: mix('#5ab0e0', '#9cd8f4', ss(nz3(P_, 5)+nz3(P_, 14)*.4, -.4, .6)), -.135, 'bang')
    if st:   # ảnh cho tấm kính: không có vỏ trong suốt
        def bien(o, kx, ky, dy=0): v = K(V(o)); setV(o, KB(np.stack([v[:, 0]*kx, .02+(v[:, 1]-.02)*ky+dy, v[:, 2]], 1))); return o
        bpy.data.objects.remove(than)
        if st == 'long': [bpy.data.objects.remove(o) for o in (bangl, tay)]; return [nuocl, mat_, vien, co, nap, khan]+hs
        [bpy.data.objects.remove(o) for o in (nuocl, mat_, *hs)]; up = 1.242*.16
        for o in (co, nap, khan): o.location.z += up
        return [bien(bangl, 1.2, 1.16), bien(vien, 1.2, 1.16), co, nap, khan, tay]+[fuse(f'x{k}', hat((x, y+HB, 0))) for k, (x, y) in enumerate(bg)]
    return [fuse('nuoc', [nuocl, mat_], (0, .02, 0)), set_pivot(bangl, (0, .02, 0)), set_pivot(than, (0, .02, 0)), set_pivot(vien, (0, .02, 0)), co, nap, khan, tay]+hs
@P('chaito', elev=6, azim=0)
def f(): return chaito()
@P('long', elev=2, azim=0)
def f(): o = chaito('long'); bpy.context.view_layer.update(); return o
@P('dong', elev=2, azim=0)
def f(): o = chaito('dong'); bpy.context.view_layer.update(); return o
def nhietke(k=2.9, zero=.20):
    w, h = .062*k, .235*k; y0 = .02; cy = y0+h+.02*k; ym = y0+.05*k+zero*k; zf = .012*k
    hop = lambda a, b, c, d, col, zz: vuong((a, c, zz), (b-a, 0, 0), (0, d-c, 0), col, (0, 0, 1))
    o = [sculpt('tam', [(box((0, cy, 0), w, h, .010*k, .012*k), '#fffaf0'), (box((0, cy, -.006*k), w+.010*k, h+.010*k, .008*k, .016*k), '#3c80a6'), (ell((0, .03, .02), .30, .07, .20), SUONG)], .0062*k, tris_max=700), hop(-.014*k, .014*k, y0+.05*k, y0+.46*k, '#dbe7ee', zf)]
    o += [hop(.020*k, .036*k, q-.0022*k, q+.0022*k, '#6a86a0', zf) for q in [ym+j*.045*k for j in (-3, -2, -1, 1, 2, 3, 4)]]+[hop(-.056*k, .056*k, ym-.0055*k, ym+.0055*k, '#1f8fd0', zf+.001)]
    o += [grid('o', lambda u, v: np.stack([-.037*k+.0135*k*(1-.34*v)*np.cos(u*2*math.pi), ym+.030*k+.019*k*(1-.34*v)*np.sin(u*2*math.pi), zf+.001+0*u], 1), 14, 2, '#1f8fd0', jitter=0)]
    cot = grid('cot', lambda u, v: np.stack([.0105*k*np.cos(u*2*math.pi), y0+.05*k+zero*k*v, .019*k+.007*k*np.sin(u*2*math.pi)], 1), 8, 2, '#ee4438', flip=True)
    return [fuse('bang', o+[bi((0, y0+.05*k, .018*k), .024*k, '#ee4438')]), set_pivot(cot, (0, y0+.05*k, .019*k))]
@P('nkto', elev=5, azim=0)
def f(): return nhietke()
# ── cảnh 4
@P('khaytra')
def f():   # khay trà táo ấm
    o = [(box((0, .010, 0), .26, .010, .13, .01), wood('#e2b07a', '#b07c50')), ([box((0, .022, s*.128), .265, .016, .008, .006) for s in (-1, 1)], '#5a9cb4')]; out = [sculpt('khay', o, .0066, tris_max=600)]
    for x, c in ((-.17, '#f0826c'), (-.057, '#5a9cb4'), (.057, '#f2b84c'), (.17, '#7cb884')): out += [tien('ly', [(0, .02), (.038, .02), (.044, .035), (.046, .105), (.042, .107), (.040, .095), (0, .094)], lambda P_, n, c=c: np.where((P_[:, 1] < .0945)[:, None] & (np.hypot(P_[:, 0]-x, P_[:, 2]) < .0405)[:, None] & (P_[:, 1] > .09)[:, None], hexrgb('#d8893c'), hexrgb(c)), 16, c=(x, 0, 0))]
    return [fuse('khay', out)]
@P('banhbo')
def f():   # đĩa bánh bơ
    return sculpt('dia', [(lathe([(0, 0), (.08, 0), (.14, .016), (.142, .024), (.08, .012), (0, .010)]), CR), ([ell((.062*math.cos(a), .030, .062*math.sin(a)), .040, .014, .040) for a in np.linspace(0, 6.28, 6)[:-1]]+[ell((0, .046, 0), .040, .014, .040)], speck('#f2c878', '#d89c4c', 40))], .0052, tris_max=1200)
@P('batcun')
def f(): return sculpt('bat', [(lathe([(0, 0), (.10, 0), (.12, .02), (.105, .06), (.09, .06), (.095, .03), (0, .025)]), '#4a94b8'), (ell((0, .042, 0), .088, .010, .088), '#8fd6f4'), ([ell((-.02, .066, .01), .040, .014, .014, (0, 20, 0))], '#f2c878')], .0055, tris_max=900)
P.run()
