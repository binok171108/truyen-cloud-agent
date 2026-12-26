import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch02/src/_raw/props')
S3 = math.sqrt(3); ICE = lambda P_, n: mix('#8fcdea', '#f4fcff', ss(n[:, 1]*.7+n[:, 2]*.25+nz3(P_, 16)*.3, -.3, .85))
def bi(name, c, r, col, nu=12, nv=8, hi=.35):   # viên bi nhẵn
    def f(u, v): a, t = u*2*math.pi, v*math.pi; return np.stack([c[0]+r*np.sin(t)*np.cos(a), c[1]-r*np.cos(t), c[2]+r*np.sin(t)*np.sin(a)], 1)
    k = colfn(col); return grid(name, f, nu, nv, lambda P_, n: mix(k(P_, n), '#ffffff', ss(n[:, 1]*.75+n[:, 2]*.35-n[:, 0]*.25, .35, 1.05)*hi*2), flip=True)
def dia(name, c, r, col, n=8, ry=None):   # đĩa phẳng nhìn về máy quay
    def f(u, v): a = u*2*math.pi; return np.stack([c[0]+r*v*np.cos(a), c[1]+(ry or r)*v*np.sin(a), c[2]+0*u], 1)
    return grid(name, f, n, 2, col, jitter=0)
def mat(c, r, k=0):   # mắt và miệng cho bi nước
    z = c[2]+r*.93; e = [dia('m', (c[0]+s*r*.34, c[1]+r*.12, z), r*.13, '#2c4a68', 7, r*.18) for s in (-1, 1)]
    def f(u, v): a = math.pi*(1.2+.6*u); q = r*(.30+.10*v); return np.stack([c[0]+q*np.cos(a), c[1]+r*.05+q*np.sin(a)*.9, z+.004+0*u], 1)
    return e+[grid('mi', f, 6, 2, '#2c4a68', wrap=False, jitter=0, flip=True)]
def thanh(name, a, b, r, col):   # thanh nối hai bi
    a, b = np.array(a, float), np.array(b, float); d = (b-a)/np.linalg.norm(b-a); q = np.cross(d, (0, 0, 1.)); q = q/np.linalg.norm(q) if np.linalg.norm(q) > .1 else np.array([1., 0, 0]); w = np.cross(d, q)
    def f(u, v): t = u*2*math.pi; return a+(b-a)*v[:, None]+r*(np.cos(t)[:, None]*q+np.sin(t)[:, None]*w)
    return grid(name, f, 6, 2, col, flip=True)
def dia_nam(name, c, r, col, n=28, col2=None):
    def f(u, v): a = u*2*math.pi; return np.stack([c[0]+r*v*np.cos(a), c[1]+0*u, c[2]+r*v*np.sin(a)], 1)
    return grid(name, f, n, 5, col, flip=True)
def tron(name, prof, col, n=30, c=(0, 0, 0), flip=False):   # tiện tròn, mép sắc
    p = np.array(prof, float)
    def f(u, v): i = np.clip(np.round(v*(len(p)-1)).astype(int), 0, len(p)-1); a = u*2*math.pi; return np.stack([c[0]+p[i, 0]*np.cos(a), c[1]+p[i, 1], c[2]+p[i, 0]*np.sin(a)], 1)
    return grid(name, f, n, len(p), col, flip=flip)
# ── a
@P('quat')
def f():   # quạt quay tay to đùng của Nồi
    khung = sculpt('khung', [([box((0, .022, 0), .15, .022, .10, .015), cap((0, .03, -.03), (0, .20, -.05), .022)], '#3c80a6'), ([ring((0, .33, 0), .20, .013, axis='z', n=30), ring((0, .33, .05), .13, .007, axis='z', n=24)]+[cap((.13*math.cos(a), .33+.13*math.sin(a), .05), (.20*math.cos(a), .33+.20*math.sin(a), 0), .006) for a in np.linspace(0, 2*math.pi, 9)[:-1]], '#fffaf0'), (cyl((0, .33, -.10), (0, .33, -.02), .045), '#f6c04c')], .0065, tris_max=2000)
    canh = sculpt('canh', [([ell((.09*math.cos(a), .33+.09*math.sin(a), .008), .088, .042, .009, (0, 18, math.degrees(a))) for a in (0, 2*math.pi/3, 4*math.pi/3)], '#f0826c'), (ball((0, .33, .012), .03), '#f6c04c')], .0055, tris_max=700, pivot=(0, .33, 0))
    tay = sculpt('tay', [([cap((0, .33, -.12), (.10, .33, -.12), .010)], '#8fa8b8'), (cap((.10, .33, -.12), (.10, .33, -.20), .017), '#c86a50')], .005, tris_max=300, pivot=(0, .33, -.12)); return [khung, canh, tay]
@P('chausua')
def f():   # tô sữa của cô Sương
    prof = [(0, 0), (.08, 0), (.10, .012), (.165, .075), (.172, .097), (.1725, .0985), (.178, .118), (.1785, .1195), (.185, .14), (.176, .142), (.155, .078), (.10, .03), (0, .025)]
    chau = tron('chau', prof, lambda P_, n: np.where((np.abs(P_[:, 1]-.108) < .0105)[:, None], hexrgb('#4a94b0'), hexrgb('#fffaf0')), 34)
    sua = dia_nam('sua', (0, .108, 0), .166, lambda P_, n: mix('#fffdf2', '#ffe9ba', ss(np.sin(np.hypot(P_[:, 0], P_[:, 2])*70), .3, 1.)*.5)); return [chau, set_pivot(sua, (0, .108, 0))]
@P('suaban')
def f():   # sữa bắn ra quầy
    return sculpt('ban', [([ell((x, .006, z), r, .009, r*.8) for x, z, r in ((0, 0, .055), (.10, .03, .035), (-.09, .04, .03), (.17, -.02, .022), (-.02, .09, .028), (.06, -.07, .024), (-.16, -.01, .02))], '#fffdf2')], .0045, tris_max=700)
def tui(name, w, h, d, col, y0=0, c=(0, 0), top=.86, n=22, m=9, slump=.0):   # túi phồng
    def f(u, v):
        a = u*2*math.pi; q = np.sin(np.clip(v*1.04, 0, 1)*math.pi)**.5; x = w/2*(.86+.14*q)*np.sign(np.cos(a))*np.abs(np.cos(a))**.7*(1+slump*(1-v)); z = d/2*(q*(1-.35*v)+.02)*np.sign(np.sin(a))*np.abs(np.sin(a))**.9; return np.stack([c[0]+x, y0+h*v, c[1]+z], 1)
    return grid(name, f, n, m, col, flip=True)
def mieng(w, y, col, z=0, x=0, h=.02): return sculpt('mieng', [(box((x, y, z), w/2, h, .008, .006), col)], .0045, tris_max=200)
def suatui(col): return [fuse('tui', [tui('t', .17, .165, .085, '#fff3cf'), mieng(.175, .175, col, h=.016)])]
@P('tuic')
def f(): return suatui('#f08a3c')
@P('tuix')
def f(): return suatui('#2f9cc8')
@P('tuilac')
def f():   # túi đá muối to, trong có túi sữa nhỏ, hai bàn tay găng dày
    r = random.Random(4); da = [box((r.uniform(-.15, .15), .045+.05*(k//5)+r.uniform(-.01, .01), r.uniform(-.035, .03)), .033, .031, .03, .007, (r.uniform(0, 60), r.uniform(0, 60), r.uniform(0, 60))) for k in range(19)]
    vo = tui('vo', .44, .33, .21, '#d8f0fa', n=26, m=12); vien = fuse('vien', [mieng(.45, .335, '#f08a3c')]); nuoc = tui('nuoc', .40, .11, .16, '#9ad4ec', .008, n=20, m=6)
    ice = sculpt('da', [(da, ICE)], .0065, tris_max=1500)
    nl = fuse('sualong', [tui('t', .21, .20, .05, '#ffe9a8', .07, (0, .085)), mieng(.215, .28, '#2f9cc8', .085, h=.012)]); nd = fuse('suadac', [tui('t', .215, .20, .065, lambda P_, n: mix('#ffffff', '#c8e4f4', ss(np.sin(P_[:, 1]*95+P_[:, 0]*18), .1, 1.)*.7), .07, (0, .088)), mieng(.215, .28, '#2f9cc8', .088, h=.012)])
    def tay(s): return [ell((s*.245, .13, .02), .06, .10, .07, (0, 0, s*12)), ell((s*.205, .19, .075), .032, .055, .03, (0, 0, s*24)), cap((s*.265, .07, .0), (s*.31, .0, -.01), .052, .058)]
    gang = sculpt('gang', [(tay(-1)+tay(1), lambda P_, n: mix('#ee7c58', '#ffb48c', ss(n[:, 1]*.6+nz3(P_, 40)*.4, -.2, 1.))), ([ring((s*.285, .045, -.005), .058, .014, n=16) for s in (-1, 1)], '#fff2dc')], .0075, tris_max=1500)
    suong = sculpt('suong', [([ell((r.uniform(-.19, .19), r.uniform(.03, .31), .098+r.uniform(-.018, .0)), q, q*.8, .006) for q in [r.uniform(.012, .024) for k in range(22)]], '#ffffff')], .0045, tris_max=1100)
    return [da and ice, nuoc, nl, nd, gang, suong, vien, vo]
@P('lykem')
def f():   # khay ba ly kem
    out = [(box((0, .012, 0), .30, .012, .11, .01), wood('#e2b07a', '#b07c50')), ([box((s*.30, .03, 0), .012, .028, .11, .01) for s in (-1, 1)], '#5a9cb4')]
    for k, (c, top) in enumerate((('#fff2cf', '#f0584c'), ('#ffc4d2', '#fff6e0'), ('#fff2cf', '#8cc84c'))):
        x = (k-1)*.185; out += [(lathe([(0, .024), (.045, .024), (.018, .045), (.018, .062), (.062, .085), (.076, .135), (.068, .135), (.05, .092), (0, .08)], (x, 0, 0)), '#a8dcf0'), ([ball((x-.022, .150, .008), .050), ball((x+.026, .152, .0), .048), ball((x, .195, .0), .050)], lambda P_, n, c=c: mix(c, '#ffffff', ss(nz3(P_, 34)+n[:, 1]*.4, .1, 1.)*.6)), (ball((x, .25, 0), .017), top)]
    return sculpt('khay', out, .0052, tris_max=3000)
@P('diacun')
def f():   # đĩa bánh hình khúc xương của Cún Bơ
    out = [(lathe([(0, 0), (.09, 0), (.12, .05), (.108, .05), (.085, .018), (0, .018)]), '#5a9cb4')]
    for k, (x, z, a) in enumerate(((-.03, .0, 20), (.035, .02, -35), (.0, -.03, 80))): d = np.array([math.cos(math.radians(a)), 0, math.sin(math.radians(a))])*.035; c = np.array([x, .045+.012*k, z]); out += [([cap(tuple(c-d), tuple(c+d), .013)]+[ball(tuple(c+s*d+t*np.array([-d[2], 0, d[0]])*.35), .016) for s in (-1, 1) for t in (-1, 1)], '#e2a860')]
    return sculpt('dia', out, .0042, tris_max=1400)
# ── b
TX = .44; R0, H0 = .235, .21
def nhietke(x, z, y0, k=1.0, zero=.20):   # bảng nhiệt kế + vạch 0; cột đỏ là nút riêng
    w, h = .062*k, .235*k; cy = y0+h+.02*k; ym = y0+.05*k+zero*k
    tam = [(box((x, cy, z), w, h, .010*k, .012*k), '#fffaf0'), (box((x, cy, z-.006*k), w+.010*k, h+.010*k, .008*k, .016*k), '#3c80a6')]
    ob = sculpt('tam', tam, .0062*k, tris_max=500); zf = z+.012*k
    def hop(a, b, c, d, col, zz): return grid('v', lambda u, v: np.stack([a+(b-a)*u, c+(d-c)*v, zz+0*u], 1), 2, 2, col, wrap=False, jitter=0)
    o = [ob, hop(x-.014*k, x+.014*k, y0+.05*k, y0+.46*k, '#dbe7ee', zf)]+[hop(x+.020*k, x+(.036)*k, q-.0022*k, q+.0022*k, '#6a86a0', zf) for q in [ym+j*.045*k for j in (-3, -2, -1, 1, 2, 3, 4)]]
    o += [hop(x-.056*k, x+.056*k, ym-.0055*k, ym+.0055*k, '#1f8fd0', zf+.001)]
    def so0(u, v): a = u*2*math.pi; q = 1-.34*v; return np.stack([x-.037*k+.0135*k*q*np.cos(a), ym+.030*k+.019*k*q*np.sin(a), zf+.001+0*u], 1)
    o += [grid('o', so0, 14, 2, '#1f8fd0', jitter=0)]
    bau = bi('bau', (x, y0+.05*k, z+.018*k), .024*k, '#ee4438'); cot = grid('c', lambda u, v: np.stack([x+.0105*k*np.cos(u*2*math.pi), y0+.05*k+zero*k*v, z+.019*k+.007*k*np.sin(u*2*math.pi)], 1), 8, 2, '#ee4438', flip=True)
    return o+[bau], cot, (x, y0+.05*k, z+.019*k)
def cucda(x, n, seed, hmax=.20, r=.16):
    q = random.Random(seed); out = []
    for k in range(n): a = k*2.4; d = r*math.sqrt((k % 9+.4)/9); out.append(box((x+d*math.cos(a), .075+.052*(k//9)+q.uniform(-.008, .012), d*math.sin(a)), .040, .036, .040, .007, (q.uniform(0, 70), q.uniform(0, 90), q.uniform(0, 70))))
    return out
@P('bothu', elev=30)
def f():   # khay lắc chung: hai chậu đá như nhau, hai nhiệt kế
    khay = sculpt('kh', [(box((0, .030, 0), .73, .014, .29, .012), wood('#f0cd98', '#c8925c')), ([box((s*.73, .052, 0), .014, .036, .29, .012) for s in (-1, 1)]+[box((0, .044, s*.288), .73, .024, .012, .01) for s in (-1, 1)], '#5a9cb4'), ([ell((s*.45, .022, 0), .12, .022, .2) for s in (-1, 1)], '#a8704a')], .012, tris_max=1500)
    vienc, obs, nodes = [], [khay], []
    for s, nm, col in ((-1, 'c', '#f08a3c'), (1, 'x', '#2f9cc8')):
        x = s*TX; obs.append(tron('v', [(R0*.93, .045), (R0*.99, .045), (R0*1.03, .075), (R0*.95, .075)], col, 30, (x, 0, 0), True)); obs.append(tron('v2', [(R0, .045+H0-.012), (R0*1.06, .045+H0-.012), (R0*1.06, .045+H0+.012), (R0*.98, .045+H0+.012), (R0*.98, .045+H0-.012)], col, 32, (x, 0, 0), True))
        o, cot, pv = nhietke(x-.075, -.13, .235, .97); obs += o; cot.name = 'cot'+nm; nodes.append(set_pivot(cot, pv))
        nodes.append(sculpt('da'+nm, [(cucda(x, 24, 3), ICE)], .009, tris_max=1100, pivot=(x, .05, 0)))
        nodes.append(set_pivot(tron('nuoc'+nm, [(R0*.95, 0), (R0*.95, .10), (0, .10)], lambda P_, n: mix('#4fa8d4', '#a8e0f4', ss(n[:, 1], .2, .9)), 28, (x, .05, 0), True), (x, .05, 0)))
        nodes.append(fuse('tui'+nm, [tui('t', .17, .165, .085, '#fff3cf', .12, (x+.085, .07)), mieng(.175, .295, col, .07, x+.085, h=.016)]))
    r = random.Random(5)
    for k in range(3): nodes.append(sculpt(f'muoi{k+1}', [([box((-TX+r.uniform(-.15, .15), .252+r.uniform(-.005, .012), r.uniform(-.04, .15)), .010, .010, .010, .003, (r.uniform(0, 60), r.uniform(0, 60), 0)) for _ in range(12)], '#ffffff')], .0042, tris_max=420))
    vo = fuse('vo', [tron('g', [(R0*.97, .05), (R0, .06), (R0, .045+H0)], '#d8f0fa', 30, (s*TX, 0, 0), True) for s in (-1, 1)]); return [fuse('khay', obs)]+nodes+[vo]
@P('thia')
def f():   # thìa muối, mũi thìa ở gốc toạ độ
    return [sculpt('thia', [([ell((0, 0, 0), .055, .014, .038), cap((-.05, .005, 0), (-.24, .06, 0), .011, .014)], '#c49464')], .0055, tris_max=500), sculpt('dong', [([ell((0, .018, 0), .042, .022, .029)], speck('#ffffff', '#dcecf4', 120))], .0045, tris_max=260)]
@P('lomuoi')
def f(): return sculpt('lo', [(lathe([(0, 0), (.075, 0), (.085, .02), (.085, .15), (.07, .17), (.062, .17), (.074, .145), (.074, .13), (0, .13)]), '#cfe8f2'), (ell((0, .135, 0), .072, .022, .072), '#ffffff'), (ring((0, .172, 0), .07, .009), '#3c80a6'), (box((0, .085, .083), .05, .034, .006, .008), '#fffaf0')], .0058, tris_max=1300)
@P('nkmuoi')
def f(): o, cot, pv = nhietke(0, 0, 0, .85); cot.name = 'cot'; return [fuse('bang', o), set_pivot(cot, pv)]
@P('dongho')
def f():   # đồng hồ đếm phút
    def mat(P_, n): a = np.degrees(np.arctan2(P_[:, 0], P_[:, 1]-.17)) % 360; r = np.hypot(P_[:, 0], P_[:, 1]-.17); return np.where(((a < 180) & (r > .045) & (r < .115))[:, None], hexrgb('#a8e4b8'), hexrgb('#fffdf6'))
    than = sculpt('t', [(cyl((0, .17, -.03), (0, .17, 0), .145), '#f0826c'), ([ell((s*.07, .02, -.015), .03, .024, .03) for s in (-1, 1)]+[ball((0, .325, -.015), .022)], '#f6c04c')], .0065, tris_max=900)
    m = grid('m', lambda u, v: np.stack([.125*v*np.sin(u*2*math.pi), .17+.125*v*np.cos(u*2*math.pi), .003+0*u], 1), 40, [0, .355, .365, .915, .925, 1], mat, jitter=0, flip=True)
    vach = [thanh('v', (.104*math.sin(a), .17+.104*math.cos(a), .006), (.119*math.sin(a), .17+.119*math.cos(a), .006), .004, '#5a6c84') for a in np.linspace(0, 2*math.pi, 11)[:-1]]
    return [fuse('mat', [than, m]+vach), sculpt('kim', [([cap((0, .17, .012), (0, .262, .012), .009, .004), ball((0, .17, .012), .015)], '#d8483c')], .0035, tris_max=260, pivot=(0, .17, .012))]
def bat(col): return tron('b', [(0, 0), (.065, 0), (.08, .01), (.125, .06), (.131, .073), (.1315, .0745), (.1345, .092), (.135, .0935), (.138, .10), (.130, .102), (.116, .062), (.07, .02), (0, .018)], lambda P_, n: np.where((np.abs(P_[:, 1]-.083) < .0095)[:, None], hexrgb(col), hexrgb('#fffaf0')), 30)
@P('batcam')
def f():   # kem đặc: thìa đứng thẳng
    k = sculpt('kem', [([ell((0, .085, 0), .118, .045, .118), ell((-.02, .125, .01), .085, .05, .08), ell((.015, .165, 0), .05, .035, .048)], lambda P_, n: mix('#fff0c8', '#ffffff', ss(np.sin(P_[:, 1]*130+np.arctan2(P_[:, 2], P_[:, 0])*2), -.2, .9)*.75)), ([cap((.05, .11, .02), (.085, .35, .02), .013), ell((.09, .37, .02), .024, .034, .012)], '#4f7fa8')], .0055, tris_max=1500); return fuse('bat', [bat('#f08a3c'), k])
@P('batxanh')
def f():   # sữa vẫn lỏng: thìa nằm đổ
    s = dia_nam('s', (0, .078, 0), .124, lambda P_, n: mix('#fffdf2', '#ffe3a4', ss(np.sin(np.hypot(P_[:, 0]-.03, P_[:, 2])*105), .2, 1.)*.65)); t = sculpt('t', [([cap((-.02, .085, .02), (.20, .135, .05), .013), ell((.21, .137, .052), .028, .012, .022)], '#4f7fa8')], .0048, tris_max=260); return fuse('bat', [bat('#2f9cc8'), s, t])
# ── c · viên đá phóng to: bi nước nắm tay thành vòng sáu cạnh
A_, RB = .235, .080; CY = .66
def luoi():
    V_, E_ = {}, set()
    for cx, cy in [(0, 0)]+[(S3*A_*math.cos(math.radians(60*k)), S3*A_*math.sin(math.radians(60*k))) for k in range(6)]:
        ks = [(round(cx+A_*math.cos(math.radians(30+60*k)), 3), round(cy+A_*math.sin(math.radians(30+60*k)), 3)) for k in range(6)]
        q = [next((w for w in V_ if math.hypot(w[0]-p[0], w[1]-p[1]) < .02), p) for p in ks]
        for w in q: V_[w] = 1
        for i in range(6): E_.add(tuple(sorted((q[i], q[(i+1) % 6]))))
    return list(V_), list(E_)
VS, ES = luoi(); deg = {v: sum(v in e for e in ES) for v in VS}
MEP = sorted([v for v in VS if deg[v] == 2 and v[0] > -.45 and v[1] > -.15 and (v[0] > 0 or v[1] > .3)], key=lambda v: math.atan2(v[1], v[0]))[:7]
print('MEP', MEP)
WA = lambda P_, n: mix('#6fc0ec', '#c8ecfc', ss(n[:, 1]*.8+n[:, 2]*.3, -.5, .9)); LQ = lambda P_, n: mix('#2f86cc', '#6fc4f0', ss(n[:, 1]*.8+n[:, 2]*.3, -.5, .9)); TAY = '#f2fbff'
def nuoc(name, c, col=WA, r=RB, face=True, nu=11, nv=7): return [bi('b', c, r, col, nu, nv)]+(mat(c, r) if face else [])
@P('luoida', elev=8, azim=-12)
def f():
    p = lambda v, z=0: (v[0], v[1]+CY, z); loi = []
    for v in VS:
        if v not in MEP: loi += nuoc('b', p(v))
        loi += [bi('s', p(v, -.26), RB*.86, '#7ab8dc', 7, 5, .2)]
    loi += [thanh('t', p(a), p(b), .024, TAY) for a, b in ES if a not in MEP and b not in MEP]+[thanh('t', p(v), p(v, -.26), .018, '#cfe8f6') for v in VS if v not in MEP and deg[v] == 3]
    tays = [fuse(f'tay{k+1}', [thanh('t', p(a), p(b), .024, TAY) for a, b in ES if a in w or b in w]) for k, w in enumerate((MEP[4:6], MEP[2:4], MEP[0:2]))]
    ms = [fuse(f'm{i+1}', nuoc('b', p(v)), p(v)) for i, v in enumerate(MEP)]
    la = [(.02, 1.36), (.62, 1.19), (.80, .60)]; lb = [(-.52, 1.27), (.42, 1.34), (.78, .86)]   # lớp nước lỏng mỏng ngoài mặt đá
    return [fuse('loi', loi)]+tays+ms+[fuse(n, sum([nuoc('b', (x, y, .05), LQ, .062, True, 10, 7) for x, y in L_], []), (.3, 1.1, 0)) for n, L_ in (('la', la), ('lb', lb))]
HAT = [(-.30, 1.52), (.34, 1.52), (.88, 1.05)]
@P('muoito', elev=8, azim=-12)
def f():
    out = []
    for k, (x, y) in enumerate(HAT):
        out.append(sculpt(f'k{k+1}', [(box((x, y, .06), .078, .078, .078, .012, (18, 24, 0)), lambda P_, n: mix('#dcecf6', '#ffffff', ss(n[:, 1]+n[:, 2]*.4, -.4, .8)))], .011, tris_max=260, pivot=(x, y, .06)))
        out += [fuse(nm+str(k+1), [bi('b', (x+dx, y, .08), r, c, 10, 7)], (x+dx, y, .08)) for nm, dx, r, c in (('p', -.045, .040, '#f27aa0'), ('v', .045, .052, '#7ccf8c'))]
    return out
BW, BH, BD = .86, 1.10, .40
def sua(col, k=.90): return tui('s', BW*k, BH*.86, BD*k, col, .03, n=26, m=12)
LUA = [(-.26, .70), (-.05, .82), (.20, .72), (-.18, .46), (.08, .55), (.28, .44), (-.30, .24), (-.02, .26), (.22, .20)]
@P('tuito', elev=8, azim=-12)
def f():
    lg = sua(lambda P_, n: mix('#ffd77a', '#fff0b8', ss(n[:, 1]*.5+n[:, 2]*.4+nz3(P_, 4)*.3, -.3, .9))); lg.name = 'sualong'
    dk = tui('s', BW*.92, BH*.90, BD*.94, lambda P_, n: mix('#ffffff', '#b8dcf2', ss(np.sin(P_[:, 1]*22+np.sin(P_[:, 0]*7)*1.6), .1, 1.)*.75), .03, n=24, m=16); dk.name = 'suadac'
    vien = fuse('vien', [mieng(BW*1.02, BH+.01, '#4a94b0', h=.045)]); vo = tui('vo', BW, BH, BD*1.12, '#e4f4fa', n=24, m=10)
    def lua(k, x, y): z = .165*(1-.3*y)+.055; return sculpt(f'l{k+1}', [(ell((x, y, z), .042, .046, .03), '#ff9a30'), ([ell((x, y+.045, z), .022, .040, .018)], '#ffb63c'), (ell((x, y-.006, z+.018), .022, .024, .016), '#fff0a0')], .0085, tris_max=200, pivot=(x, y, z))
    return [lg, dk, vien, vo]+[lua(k, x, y) for k, (x, y) in enumerate(LUA)]
for nm, zr in (('nkda', .20), ('nksua', .20)):
    @P(nm, elev=5, azim=-8)
    def f(zr=zr): o, cot, pv = nhietke(0, 0, 0, 3.0, zr); cot.name = 'cot'; return [fuse('bang', o), set_pivot(cot, pv)]
P.run()
