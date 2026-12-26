import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch27/src/_raw/props')
OIL, OIL2, DEN = '#eda31c', '#ffdc62', '#2a3050'
OC = lambda P_, n: mix('#ec9c14', '#ffe884', ss(n[:, 1]*.7+n[:, 2]*.35-n[:, 0]*.25, -.45, .95))
HC = lambda P_, n: mix('#1f5cc4', '#6cb0ff', ss(n[:, 1]*.7+n[:, 2]*.4-n[:, 0]*.2, -.5, .95))   # đầu thích nước
WC = lambda P_, n: mix('#58bce8', '#d4f4ff', ss(n[:, 1]*.7+n[:, 2]*.4-n[:, 0]*.2, -.5, .95))   # hạt nước
TC = lambda P_, n: mix('#f0a820', '#ffe884', ss(n[:, 1]*.6+n[:, 2]*.5, -.5, .9))               # đuôi thích dầu
def rev(name, prof, n, col, c=(0, 0, 0), flip=True):   # tròn xoay, mép sắc; prof từ đáy lên
    pr = np.array(prof, float); m = len(pr)
    def f(u, v): k = np.clip(np.round(v*(m-1)).astype(int), 0, m-1); t = u*2*math.pi; return np.stack([c[0]+pr[k, 0]*np.cos(t), c[1]+pr[k, 1], c[2]+pr[k, 0]*np.sin(t)], 1)
    return grid(name, f, n, m, col, flip=flip)
def orb(name, c, r, col, nu=10, nv=7, sy=1.0):
    def f(u, v): t = u*2*math.pi; o = v*math.pi; return np.stack([c[0]+r*np.sin(o)*np.cos(t), c[1]-r*sy*np.cos(o), c[2]+r*np.sin(o)*np.sin(t)], 1)
    return grid(name, f, nu, nv, col, flip=True)
def rod(name, pts, r, col, n=6):   # ống uốn nhẹ
    pts = np.array(pts, float); m = len(pts); T = np.gradient(pts, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; Z = np.array([0, 0, 1.]) if abs(T[:, 2]).max() < .9 else np.array([0, 1., 0]); S = np.cross(T, Z); S /= np.linalg.norm(S, axis=1)[:, None]+1e-9; Bn = np.cross(S, T); rr = np.full(m, r) if np.isscalar(r) else np.array(r)
    def f(u, v): k = np.clip(np.round(v*(m-1)).astype(int), 0, m-1); t = u*2*math.pi; return pts[k]+S[k]*(rr[k]*np.cos(t))[:, None]+Bn[k]*(rr[k]*np.sin(t))[:, None]
    return grid(name, f, n, m, col, flip=False)
# ── đĩa nhựa: vết dầu vàng, vết dầu còn lại, lớp bọt
VET = [(-.045, .030, .052, .038), (.050, -.020, .060, .042), (-.030, -.060, .036, .026), (.040, .070, .034, .024), (-.092, -.012, .020, .017), (.0, .012, .040, .030), (.098, .040, .016, .014), (-.075, .078, .015, .013)]
def dia(c):
    def f():
        d = rev('dia', [(0, 0), (.095, 0), (.105, .004), (.150, .020), (.176, .034), (.180, .039), (.176, .043), (.166, .040), (.148, .028), (.108, .013), (.094, .010), (0, .010)], 40, lambda P_, n: np.where(((np.hypot(P_[:, 0], P_[:, 2]) > .140))[:, None], hexrgb(c), hexrgb('#fffdf8')))
        bot = [(ell((x, .034+.016*(k % 3), z), .040, .030, .036), lambda P_, n: mix('#98d0ec', '#ffffff', ss(n[:, 1]*.7+n[:, 2]*.4, -.2, .75))) for k, (x, z) in enumerate([(-.09, .02), (-.05, -.06), (.02, -.08), (.09, -.04), (.10, .04), (.04, .09), (-.05, .085), (0, .01), (-.02, .04), (.05, -.01)])]+[(ball((x, y, z), q), '#ffffff') for x, y, z, q in ((-.06, .078, .02, .020), (.03, .085, -.03, .024), (.07, .070, .05, .017), (-.02, .072, -.06, .015))]
        return [d, sculpt('dau', [([ell((x, .013, z), a, .0085, b) for x, z, a, b in VET], lambda P_, n: mix('#e0940c', '#ffe06c', ss(n[:, 1]*.5+n[:, 2]*.5+n[:, 0]*-.3, .1, .85)))], .0042, tris_max=1100, pivot=(0, .012, 0)),
                sculpt('it', [([ell((x*1.12+.01, .012, z*1.12), a*.62, .0065, b*.62) for x, z, a, b in VET], lambda P_, n: mix('#e8a41c', '#ffe88c', ss(n[:, 1]*.5+n[:, 2]*.5, .1, .85)))], .0038, tris_max=900, pivot=(0, .012, 0)), sculpt('bot', bot, .0062, tris_max=1100, pivot=(0, .012, 0))]
    return f
P('diaa', elev=40)(dia('#4ab0a4')); P('diac', elev=40)(dia('#f08a4c')); P('diax', elev=40)(dia('#3c86c4'))
@P('chong', elev=16)
def f():   # chồng đĩa bẩn sau buổi dã ngoại
    o = []; C = ('#f2b84c', '#4a94b0', '#f27a6a', '#8cc26c')
    for k in range(4): o.append(rev('d', [(0, 0), (.095, 0), (.105, .004), (.176, .034), (.180, .039), (.176, .043), (.166, .040), (.108, .013), (0, .010)], 30, lambda P_, n, k=k: np.where(((np.hypot(P_[:, 0]-(.012, -.010, .008, -.004)[k], P_[:, 2]) > .140))[:, None], hexrgb(C[k]), hexrgb('#fffdf8')), ((.012, -.010, .008, -.004)[k], .038*k, 0)))
    o.append(sculpt('t', [([ell((x, .125, z), a, .008, b) for x, z, a, b in VET[:6]], lit('#e8a01c', '#ffe06c', .1, .9)), (cap((-.10, .150, .02), (.02, .150, .05), .012, .012), '#fff4e0'), ([ball((-.108, .154, .010), .016), ball((-.110, .148, .032), .016), ell((.045, .156, .055), .045, .026, .032, (0, -14, 0))], '#fff4e0'), (ell((.050, .160, .055), .038, .024, .028, (0, -14, 0)), '#d8905c')], .0058, tris_max=900)); return fuse('chong', o)
@P('chau', elev=36)
def f():   # chậu tráng thấp thành; đĩa nằm trên gờ giữa chậu
    vo = rev('vo', [(0, 0), (.21, 0), (.245, .012), (.268, .070), (.276, .076), (.268, .082), (.256, .076), (.232, .016), (.12, .012), (.11, .038), (0, .038)], 40, lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) > .254)[:, None], hexrgb('#58b0bc'), hexrgb('#e4f4f6')))
    disc = lambda nm, y, a, b, sc: fuse(nm, [grid(nm, lambda u, v: np.stack([(.112+.134*v)*np.cos(u*2*math.pi), np.full(len(u), y), (.112+.134*v)*np.sin(u*2*math.pi)], 1), 36, 5, lambda P_, n: mix(a, b, ss(nz3(P_, sc), -.2, .7)), flip=False)], (0, y, 0))
    return [vo, disc('nuoc', .046, '#48b0e4', '#9ce0fa', 14), disc('duc', .046, '#d6c890', '#fbf4d4', 13), sculpt('vang', [([ell((.205*math.cos(a), .049, .205*math.sin(a)), q, .008, q*.8, (0, -math.degrees(a)+90, 0)) for a, q in ((.4, .026), (1.1, .034), (1.75, .024), (2.6, .032), (3.5, .024), (4.4, .028), (5.4, .024))], lit('#e8a01c', '#ffe06c', .1, .9))], .005, tris_max=700)]
@P('mut', elev=26)
def f():   # miếng bọt biển
    V_ = speck('#ffd84c', '#f0b030', 70, .28); return sculpt('mut', [(box((0, .042, 0), .066, .026, .044, .016), V_), (box((0, .012, 0), .066, .010, .044, .008), '#4cae7c')], .0042, tris_max=900)
@P('mutq', elev=26)
def f(): return sculpt('mut', [(box((.075, .042, 0), .060, .026, .044, .016), speck('#ffd84c', '#f0b030', 70, .28)), (box((.075, .012, 0), .060, .010, .044, .008), '#4cae7c')], .0042, tris_max=900)   # bọt biển lệch tâm để xoay vòng quanh đĩa
@P('lo', elev=8)
def f():   # lọ nước rửa chén, nhãn hình giọt
    b = sculpt('lo', [(lathe(curve([(.046, 0), (.056, .012), (.056, .09), (.046, .125), (.050, .155), (.026, .178)], 3)+[(0, .178)]), lambda P_, n: mix('#2f9c94', '#9cecd8', ss(n[:, 1]*.4+n[:, 2]*.5-n[:, 0]*.4, -.4, .9))), (cyl((0, .176, 0), (0, .200, 0), .024), '#fffaf0'), (cap((0, .200, 0), (0, .222, 0), .012, .007), '#f27a6a'), (ell((0, .062, .050), .034, .036, .012), '#fffaf0'), ([ell((0, .056, .0605), .015, .015, .005), cap((0, .064, .0615), (0, .080, .0590), .010, .002)], '#3c96dc')], .0042, tris_max=1300); return b
@P('giot1', elev=8)
def f(): return sculpt('g', [([ell((0, 0, 0), .017, .017, .017), cap((0, .006, 0), (0, .032, 0), .012, .002)], lit('#2f9c94', '#a8f0dc'))], .0026, tris_max=300)
@P('ca', elev=10)
def f():   # ca nước ấm, miệng rót bên trái
    return [sculpt('ca', [(lathe([(0, 0), (.062, 0), (.074, .02), (.066, .12), (.078, .17), (.066, .17), (.054, .12), (.058, .03), (0, .02)]), lit('#3c8cb4', '#a8dcf0', -.2, .9)), (cap((-.060, .150, 0), (-.098, .178, 0), .018, .011), '#6cb4d0'), (tube([(.066, .15, 0), (.112, .14, 0), (.118, .09, 0), (.068, .05, 0)], .011), '#fffaf0'), (ring((0, .064, 0), .0705, .006), '#fffaf0')], .0056, tris_max=1100)]
@P('dong', elev=8)
def f(): return fuse('dong', [rod('d', [(0, 0, 0), (-.006, -.05, 0), (-.010, -.11, 0), (-.008, -.18, 0), (-.010, -.25, 0)], [.010, .011, .010, .012, .018], '#a8e2f8', 8)], pivot=(0, 0, 0))
@P('xo', elev=14)
def f():   # xô nước có rây lọc vụn đặt trên miệng
    x = rev('xo', [(0, 0), (.115, 0), (.150, .235), (.160, .240), (.150, .246), (.142, .235), (.136, .205), (0, .205)], 30, lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) < .1395)[:, None] & (P_[:, 1:2] > .15), hexrgb('#a4def4'), np.where(((P_[:, 1] > .10) & (P_[:, 1] < .20))[:, None], hexrgb('#4a94b0'), hexrgb('#4a94b0'))))
    return [x, sculpt('quai', [(tube([(.152*math.cos(a), .236+.150*math.sin(a), .0) for a in np.linspace(0, math.pi, 11)], .008), '#8a9cb0'), (cap((-.035, .386, 0), (.035, .386, 0), .015), '#f2c884')], .0062, tris_max=520), sculpt('ray', [(ring((0, .262, .0), .150, .012), '#f27a6a'), (lathe([(0, .222), (.10, .234), (.145, .262), (.138, .266), (.095, .244), (0, .232)]), check('#e4ecf0', '#b4c8d4', 70, 0, 2) if False else '#dfe9ee'), (cap((.150, .264, 0), (.285, .272, 0), .013), '#f2c884'), ([ell((.05*math.cos(a), .246, .05*math.sin(a)), .015, .009, .012, (0, a*50, 0)) for a in (.3, 1.9, 3.5, 5.0)], '#c88848')], .0066, tris_max=900)]
@P('gaidia', elev=14)
def f():   # giá gỗ với bốn chiếc đĩa sạch úp nghiêng
    w = wood('#e8bc84', '#b88050'); o = [sculpt('g', [([box((0, .020, s*.07), .24, .012, .012, .005) for s in (-1, 1)]+[box((s*.225, .012, 0), .013, .012, .10, .005) for s in (-1, 1)], w), ([cap((-.18+.09*k, .02, -.07), (-.18+.09*k, .125, -.085), .0075) for k in range(5)], w)], .0062, tris_max=800)]
    for k, c in enumerate(('#f2b84c', '#4a94b0', '#f27a6a', '#8cc26c')):
        x = -.135+.09*k; a = math.radians(64)
        def F(u, v, x=x): pr = np.array([(0, 0), (.095, 0), (.176, .034), (.180, .039), (.170, .042), (.105, .012), (0, .010)]); q = np.clip(np.round(v*6).astype(int), 0, 6); t = u*2*math.pi; X, Y, Z = pr[q, 0]*np.cos(t)*.92, pr[q, 1], pr[q, 0]*np.sin(t)*.92; X2 = X*math.cos(a)-Y*math.sin(a) if False else Y*1.0; return np.stack([x+Y*.9-X*.18, .205+X*.98, Z*.98-.01], 1)
        o.append(grid('p', F, 30, 7, lambda P_, n, x=x, c=c: np.where((np.hypot((P_[:, 1]-.205), P_[:, 2]+.01) > .128)[:, None], hexrgb(c), hexrgb('#fffdf8')), flip=True))
    return fuse('gaidia', o)
@P('banh', elev=22)
def f():   # bánh xà phòng dầu ô liu có đóng dấu lá
    C = lambda P_, n: mix('#94bc68', '#dcecaa', ss(n[:, 1]*.6+n[:, 2]*.5-n[:, 0]*.2, -.5, .95)); la = lambda c, rx, ry, rz, ang, ax: fuse('l', [grid('l', lambda u, v: (lambda q: np.stack([c[0]+q[:, 0]*math.cos(ang)-(q[:, 1] if ax else q[:, 2])*math.sin(ang), c[1]+(q[:, 0]*math.sin(ang)+q[:, 1]*math.cos(ang) if ax else q[:, 1]), c[2]+(q[:, 2] if ax else q[:, 0]*math.sin(ang)+q[:, 2]*math.cos(ang))], 1))(np.stack([rx*np.sin(v*math.pi)*np.cos(u*6.283), -ry*np.cos(v*math.pi), rz*np.sin(v*math.pi)*np.sin(u*6.283)], 1)), 8, 5, '#4f7a38', flip=True)])
    return fuse('banh', [sculpt('b', [(box((0, .05, 0), .10, .047, .05, .014), C)], .0055, tris_max=420)]+[la((s*.030, .096, 0), .032, .005, .013, s*.4, False) for s in (-1, 1)]+[la((s*.030, .052, .049), .030, .012, .004, s*.45, True) for s in (-1, 1)])
# ── mô hình khổng lồ (gốc ở giữa đáy đĩa; đĩa nghiêng sẵn 14 độ về phía máy quay)
TH = math.radians(14); CT, ST = math.cos(TH), math.sin(TH)
def nghieng(f):   # nghiêng quanh trục x
    def g(u, v): p = np.asarray(f(u, v)); y, z = p[:, 1]*CT-p[:, 2]*ST, p[:, 1]*ST+p[:, 2]*CT; return np.stack([p[:, 0], y, z], 1)
    return g
def revt(name, prof, n, col):
    pr = np.array(prof, float); m = len(pr); f = lambda u, v: (lambda k, t: np.stack([pr[k, 0]*np.cos(t), pr[k, 1], pr[k, 0]*np.sin(t)], 1))(np.clip(np.round(v*(m-1)).astype(int), 0, m-1), u*2*math.pi); return grid(name, nghieng(f), n, m, col, flip=True)
RAD = lambda P_: np.hypot(P_[:, 0], np.hypot(P_[:, 1], P_[:, 2]))
@P('bigdia', elev=24, azim=0)
def f():
    d = revt('dia', [(0, 0), (.55, 0), (.60, .02), (.80, .07), (.95, .125), (.975, .145), (.95, .165), (.90, .150), (.78, .105), (.60, .055), (.55, .045), (.30, .045), (0, .045)], 56, lambda P_, n: np.where((RAD(P_) > .885)[:, None], hexrgb('#3c86c4'), np.where((RAD(P_) > .79)[:, None], hexrgb('#a8d4f0'), hexrgb('#fffdf8'))))
    vet = fuse('vet', [grid('v', nghieng(lambda u, v: np.stack([v*(.47+.02*np.sin(u*6.283*5))*np.cos(u*6.283), .050+.010*(1-v**4), v*(.47+.02*np.sin(u*6.283*5))*np.sin(u*6.283)], 1)), 40, 5, lambda P_, n: mix('#ffd45c', '#ffeda4', ss(nz3(P_, 6), -.3, .6)), flip=False)], (0, .05, 0))
    nuoc = fuse('nuoc', [grid('w', nghieng(lambda u, v: np.stack([v*.80*np.cos(u*6.283), .095+.012*np.sin(v*22)*(1-v)+0*u, v*.80*np.sin(u*6.283)], 1)), 44, 12, lambda P_, n: mix('#7cd0f4', '#e4f8ff', ss(np.sin(RAD(P_)*30), .2, .9)), flip=False)], (0, .07, 0)); return [d, vet, nuoc]
C0 = np.array([0, .43, 0]); R0 = .38; HR, TL = .082, .30
def dirs():   # 16 hướng quanh giọt dầu; bốn hướng đầu dành cho hạt bé kéo
    G = [(-math.sin(b)*math.cos(a), math.cos(b)*math.cos(a), math.sin(a)) for b, a in KEO]; n = 30; O = []
    for k in range(n):
        y = 1-2*(k+.5)/n; t = k*2.39996; q = math.sqrt(1-y*y); d = np.array([q*math.cos(t), y, q*math.sin(t)])
        if y > -.50 and all(np.dot(d, g) < .86 for g in G): O.append(d)
    return G, O
KEO = [(math.radians(b), math.radians(a)) for b, a in ((72, 30), (25, 34), (-25, 34), (-72, 30))]
def hat(c, d, hr, tl, tr, nu, nv, wob=.02, seg=6, nt=5, mat=False, col=HC):   # một hạt: đầu tròn ở c, đuôi chạy theo hướng -d
    c, d = np.array(c, float), np.array(d, float); a = np.cross(d, [0, 0, 1.]) if abs(d[2]) < .9 else np.cross(d, [0, 1., 0]); a /= np.linalg.norm(a)
    p = [tuple(c-d*(hr*.6+tl*t)+a*wob*math.sin(t*9.4)) for t in np.linspace(0, 1, seg)]; o = [rod('t', p, [tr*(1-.45*t) for t in np.linspace(0, 1, seg)], TC, nt), orb('h', tuple(c), hr, col, nu, nv)]
    if mat: o += [orb('e', (c[0]+s*hr*.36, c[1]+hr*.16, c[2]+hr*.90), hr*.13, DEN, 6, 5) for s in (-1, 1)]+[rod('c', [(c[0]-hr*.17, c[1]-hr*.12, c[2]+hr*.97), (c[0], c[1]-hr*.24, c[2]+hr*.97), (c[0]+hr*.17, c[1]-hr*.12, c[2]+hr*.97)], hr*.05, DEN, 4)]
    return o
@P('hx', elev=6, azim=0)
def f(): return fuse('hx', hat((0, 0, 0), (0, 1, 0), HR, TL, .026, 14, 9, .026, 12, 7, True))   # gốc ở giữa đầu; đuôi hướng xuống
@P('giot', elev=6, azim=0)
def f():   # giọt dầu to, đáy bẹt vì dính vào đĩa
    def F(u, v):
        t = u*2*math.pi; o = v*math.pi; q = np.stack([C0[0]+R0*np.sin(o)*np.cos(t), C0[1]-R0*np.cos(o), C0[2]+R0*np.sin(o)*np.sin(t)], 1); s = .055-q[:, 2]*math.tan(TH); q[:, 1] = np.maximum(q[:, 1], s); return q
    mat = [orb('e', (s*.115, C0[1]+.05, R0*.945), .033, DEN, 8, 6, 1.25) for s in (-1, 1)]+[orb('m', (s*.20, C0[1]-.03, R0*.87), .034, '#f08a5c', 8, 5, .7) for s in (-1, 1)]+[rod('c', [(-.045, C0[1]-.035, R0*.995), (0, C0[1]-.062, R0*.995), (.045, C0[1]-.035, R0*.995)], .010, DEN, 5)]+[orb('s', (-.17, C0[1]+.24, R0*.68), .050, '#fffbe4', 8, 6, .7)]
    return [fuse('giot', [grid('g', F, 34, 22, OC, flip=True)], tuple(C0)), fuse('mat', mat, tuple(C0))]
@P('ao', elev=6, azim=0)
def f():   # các bạn xà phòng khác, chung quanh giọt dầu
    G, O = dirs(); D0 = R0+.11+HR; print('AO', len(O)); return fuse('ao', sum([hat(C0+d*D0, d, HR, TL, .024, 9, 6, .018, 5, 4, d[2] > .45) for d in O], []), tuple(C0))
def rong(k, R=.50): a = math.radians(18+72*k); x, z = R*math.cos(a), R*math.sin(a); return x, z
@P('nho', elev=24, azim=0)
def f():   # năm giọt nhỏ, mỗi giọt một áo xà phòng
    out = []; r_, hr, D0 = .125, .044, .196
    for k in range(5):
        x, z = rong(k); y = (.052-z*ST)/CT*1.0+.205; c = np.array([x, y, z]); o = [orb('g', tuple(c), r_, OC, 14, 9)]
        for i in range(15):
            yy = 1-2*(i+.5)/15; t = i*2.39996+k; q = math.sqrt(1-yy*yy); o += hat(c+np.array([q*math.cos(t), yy, q*math.sin(t)])*D0, (q*math.cos(t), yy, q*math.sin(t)), hr, .06, .013, 7, 5, 0, 2, 3)
        out.append(fuse(f'n{k}', o, tuple(c)))
    return out
@P('nuocn', elev=10, azim=0)
def f():   # hạt nước nắm tay nhau, mỗi bên ba bạn
    out = []
    for nm, s in (('trai', -1), ('phai', 1)):
        p = [(s*.80, .135-z*math.tan(TH), z) for z in (-.24, .04, .32)]; p[1] = (s*.84, *p[1][1:]); o = []
        for i, c in enumerate(p): o += [orb('w', c, .080, WC, 12, 8)]+[orb('e', (c[0]+e*.028, c[1]+.014, c[2]+.073), .0105, DEN, 5, 4) for e in (-1, 1)]
        for a, b in zip(p[:-1], p[1:]): o.append(rod('a', [(a[0]+s*.07, a[1], a[2]+.02), ((a[0]+b[0])/2+s*.12, (a[1]+b[1])/2, (a[2]+b[2])/2), (b[0]+s*.07, b[1], b[2]-.02)], .018, '#8cd8f8', 5))
        out.append(fuse(nm, o, p[1]))
    return out
@P('mutto', elev=10, azim=0)
def f():   # miếng bọt biển khổng lồ, gốc ở mặt dưới
    return sculpt('m', [(box((0, .045, 0), .36, .042, .20, .03), '#4cae7c'), (box((0, .175, 0), .36, .100, .20, .05), speck('#ffdc54', '#f2b63c', 16, .25))], .016, tris_max=1100)
@P('voi', elev=8, azim=0)
def f():   # dòng nước từ vòi xuống giữa đĩa
    return fuse('voi', [rod('v', [(.012*math.sin(k*1.4), -1.32*k/9, .010*math.cos(k*1.7)) for k in range(10)], [.10, .098, .092, .090, .092, .090, .094, .098, .11, .14], lambda P_, n: mix('#6cc8f0', '#eefaff', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*4+P_[:, 1]*3), -.2, .8)), 16)], pivot=(0, 0, 0))
@P('van', elev=8, azim=0)
def f():   # tay vặn vòi nước hình hoa bốn cánh
    return sculpt('van', [([cap((0, 0, .03), (.21*math.cos(a), .21*math.sin(a), .03), .042, .034) for a in (.785, 2.356, 3.927, 5.498)], '#f27a6a'), ([ball((.225*math.cos(a), .225*math.sin(a), .03), .058) for a in (.785, 2.356, 3.927, 5.498)], '#ff9a84'), (ell((0, 0, .05), .085, .085, .045), '#f0c45c'), (cyl((0, 0, -.04), (0, 0, .03), .045), '#f0c45c')], .012, tris_max=1000)
P.run()
