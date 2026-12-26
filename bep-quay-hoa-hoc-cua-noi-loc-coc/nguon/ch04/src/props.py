import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch04/src/_raw/props')
OIL, OIL2, GI, GI2 = '#f2ac1e', '#ffd95c', '#ec86a0', '#f8b4c4'
def rev(name, prof, n, col, c=(0, 0, 0), flip=True):   # tròn xoay, mép sắc; prof từ đáy lên
    pr = np.array(prof, float); m = len(pr)
    def f(u, v): k = np.clip(np.round(v*(m-1)).astype(int), 0, m-1); t = u*2*math.pi; return np.stack([c[0]+pr[k, 0]*np.cos(t), c[1]+pr[k, 1], c[2]+pr[k, 0]*np.sin(t)], 1)
    return grid(name, f, n, m, col, flip=flip)
def orb(name, c, r, col, nu=10, nv=7, sy=1.0):
    def f(u, v): t = u*2*math.pi; o = v*math.pi; return np.stack([c[0]+r*np.sin(o)*np.cos(t), c[1]-r*sy*np.cos(o), c[2]+r*np.sin(o)*np.sin(t)], 1)
    return grid(name, f, nu, nv, col, flip=True)
def rod(name, pts, r, col, n=6):   # ống uốn nhẹ
    pts = np.array(pts, float); m = len(pts); T = np.gradient(pts, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; Z = np.array([0, 0, 1.]); S = np.cross(T, Z); S /= np.linalg.norm(S, axis=1)[:, None]+1e-9; Bn = np.cross(S, T); rr = np.full(m, r) if np.isscalar(r) else np.array(r)
    def f(u, v): k = np.clip(np.round(v*(m-1)).astype(int), 0, m-1); t = u*2*math.pi; return pts[k]+S[k]*(rr[k]*np.cos(t))[:, None]+Bn[k]*(rr[k]*np.sin(t))[:, None]
    return grid(name, f, n, m, col, flip=False)
def disc_liq(name, r, y0, y1, side, top, n=26, piv=None):   # khối chất lỏng: thành + mặt trên phẳng
    col = lambda P_, k: np.where((k[:, 1] > .6)[:, None], hexrgb(top), side(P_, k) if callable(side) else hexrgb(side)); e = min(.006, (y1-y0)*.1)
    o = fuse(name, [rev(name, [(.0, y0), (r-e, y0), (r, y0+e), (r, (y0+y1)/2), (r, y1-e), (r-e, y1), (0, y1)], n, col)], pivot=piv); return o
def hat_tron(bg, dots, sc, th=.18):   # nước sốt đục có hạt
    return lambda P_, n: mix(mix(bg, '#fff6dc', ss(nz3(P_, 14), .1, 1.)*.35), dots, ss(nz3(P_, sc, 3), th, th+.12))
def vo_kinh(name, prof, n=28, col='#e6f8ff'): return rev(name, prof, n, lambda P_, k: mix(col, '#ffffff', ss(k[:, 0]*-.6+k[:, 2]*.4, .2, .9)))
# ── cảnh 1: tô thủy tinh thẳng thành, phới, đĩa rau
@P('bat', elev=14)
def f():
    R = .150; H = .165
    vo = vo_kinh('vo', [(0, 0), (.13, 0), (.16, .014), (.166, .05), (.170, .235), (.178, .245), (.170, .250), (.160, .240), (.156, .05), (.145, .022), (0, .018)])
    return [vo, sculpt('vien', [(ring((0, .243, 0), .172, .0075), '#8fd0e6'), (ring((0, .010, 0), .135, .010), '#8fd0e6')], .0055, tris_max=700),
            disc_liq('tron', R*.985, .021, .021+H, hat_tron('#f6c884', '#f2a020', 60, .10), '#f8d69c', piv=(0, .021, 0)),
            disc_liq('giam', R, .020, .020+H*.46, grad(GI, GI2, .02, .10), GI2, piv=(0, .020, 0)), disc_liq('dau', R, .020+H*.46, .022+H, grad(OIL, OIL2, .10, .19), OIL2, piv=(0, .022+H, 0))]
@P('phoi')
def f():   # phới dẹt nghiêng trong tô, quay quanh trục tô
    a = (.075, .05, .0); b = (.20, .40, .0); d = np.array(b)-np.array(a); L = np.linalg.norm(d); d = d/L; s = np.array([d[1], -d[0], 0]); w = np.array([0, 0, 1.]); w_ = []
    for k in range(3):
        q = k*math.pi/3; pr = s*math.cos(q)+w*math.sin(q); w_.append(tube([tuple(np.array(a)+d*(.15*(1-math.cos(t))/2*1.0)*1.0+pr*.045*math.sin(t)*sg) for sg in (1,) for t in np.linspace(0, math.pi, 9)]+[tuple(np.array(a)+d*(.15*(1-math.cos(t))/2)-pr*.045*math.sin(t)) for t in np.linspace(math.pi, 0, 9)], .0045))
    return sculpt('phoi', [(w_, metal('#a8bccc', '#ffffff', '#7488a0')), (cap(tuple(np.array(a)+d*.15), b, .012, .017), '#3c80a6'), (ball(b, .02), '#f0c45c')], .0052, tris_max=2200)
def leafp(c, r, yaw, tilt, cols):   # lá xà lách gợn sóng
    def f(u, v):
        t = u*2*math.pi; R = r*v*(1+.10*np.sin(t*5)*v); x = R*np.cos(t)*.8; z = R*np.sin(t); y = .30*r*v*v+.10*r*np.sin(t*5)*v*v; ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt)); y, z = y*ca-z*sa, y*sa+z*ca; cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); return np.stack([c[0]+x*cy+z*sy, c[1]+y, c[2]-x*sy+z*cy], 1)
    return grid('la', f, 20, 5, lambda P_, n: mix(cols[0], cols[1], ss(np.linalg.norm(P_-np.array(c), axis=1), r*.25, r*.95)), flip=True)
@P('rau', elev=38)
def f():   # đĩa rau trộn thật to
    rs = np.random.RandomState(3); G = [('#f2f8c8', '#74b83c'), ('#e8f4b4', '#8ccc48'), ('#d8eca0', '#5aa444'), ('#f8dce4', '#a8507c')]
    dia = rev('dia', [(0, 0), (.13, 0), (.15, .012), (.23, .055), (.262, .10), (.268, .106), (.262, .110), (.250, .102), (.20, .058), (0, .04)], 34, lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) > .245)[:, None], hexrgb('#3c8cb4'), hexrgb('#fffaf0')))
    ob = [dia]
    for k in range(17): a = k*2.399; q = .185*math.sqrt((k+.3)/17); ob.append(leafp((q*math.cos(a), .088+.055*(1-q/.19), q*math.sin(a)), rs.uniform(.075, .10), rs.uniform(0, 360), rs.uniform(-28, 28), G[(0, 1, 2, 0, 1, 3)[k % 6]]))
    tom = sculpt('t', [([ball((.13*math.cos(a), .158, .13*math.sin(a)), .033) for a in (.5, 1.9, 3.4, 5.0)], '#ee4c3c'), ([ell((.075*math.cos(a), .172, .075*math.sin(a)), .032, .008, .032, (14, 0, 18)) for a in (.0, 1.25, 2.6, 4.2, 5.6)], '#dcf0a4'), ([ell((.075*math.cos(a), .171, .075*math.sin(a)), .035, .006, .035, (14, 0, 18)) for a in (.0, 1.25, 2.6, 4.2, 5.6)], '#4c9c44'), ([ell((.155*math.cos(a), .150, .155*math.sin(a)), .019, .024, .019, (60, a*57, 0)) for a in (1.2, 2.7, 4.2, 5.8, .05)], '#5c5474'), ([box((.03*math.cos(a), .176, .03*math.sin(a)), .017, .015, .017, .006, (12, a*40, 20)) for a in (.8, 2.9, 5.1)], '#fffaf0')], .0062, tris_max=1900)
    sot = sculpt('sot', [([tube([(.15*math.cos(t+p)*(.35+.65*abs(math.sin(t*1.5))), .196-.030*abs(math.sin(t*1.5)), .15*math.sin(t+p)*(.35+.65*abs(math.sin(t*1.5)))) for t in np.linspace(0, 6.28, 40)], .0115) for p in (0,)]+[ell((.10*math.cos(a), .186, .10*math.sin(a)), .030, .012, .026) for a in (.9, 2.2, 3.7, 5.3)]+[ell((0, .197, 0), .045, .013, .04)], lit('#f6cf70', '#fff0b4'))], .0062, tris_max=1100, pivot=(0, .19, 0))
    return [fuse('rau', ob+[tom]), sot]
# ── chai nhựa có nắp vặn. Lớp: giấm hồng dưới, dầu vàng trên; "tron" là lúc đã lắc
def chai(nap, tron, mu=False):
    def f():
        R, B0, H = .058, .012, .205
        vo = vo_kinh('vo', [(0, 0), (.054, 0), (.064, .010), (.064, .045), (.061, .055), (.064, .065), (.064, .185), (.061, .195), (.064, .205), (.060, .228), (.040, .248), (.032, .256), (.032, .278), (.027, .278)], 24)
        out = [vo, disc_liq('tron', R*.985, B0+.001, B0+H-.001, tron, '#fbe6b0', 22, (0, B0, 0)), disc_liq('giam', R, B0, B0+H*.42, grad(GI, GI2, .02, .10), GI2, 22, (0, B0, 0)), disc_liq('dau', R, B0+H*.42, B0+H, grad(OIL, OIL2, .10, .21), OIL2, 22, (0, B0+H, 0)),
               sculpt('vien', [([ring((0, .258, 0), .034, .0055), ring((0, .006, 0), .058, .006)], '#8fd0e6')], .005, tris_max=520),
               sculpt('nap', [(cyl((0, .262, 0), (0, .298, 0), .040, .037), nap), (ring((0, .264, 0), .039, .005), mix(nap, '#ffffff', np.array([.35]))[0] if False else nap), ([cyl((.040*math.cos(a), .266, .040*math.sin(a)), (.037*math.cos(a), .294, .037*math.sin(a)), .0036) for a in np.linspace(0, 6.28, 15)[:-1]], '#fffaf0')], .0046, tris_max=700, pivot=(0, .262, 0))]
        if mu: out.append(sculpt('mu', [(ell((0, .2215, 0), .032, .013, .030), lit('#d89414', '#f6c43c')), (ball((.012, .230, .006), .014), '#f6c43c')], .004, tris_max=260, pivot=(0, .222, 0)))
        return out
    return f
P('chai1', elev=10)(chai('#3c8cc0', hat_tron('#f4bc7c', '#f0982a', 95, .02)))
P('chai2', elev=10)(chai('#f08a3c', hat_tron('#fbdc8c', '#f6cc68', 120, .25), True))
P('chaisot', elev=10)(chai('#f08a3c', hat_tron('#fbdc8c', '#f6cc68', 120, .25)))
@P('thia')
def f():   # thìa gỗ múc mù tạt (đầu thìa ở gốc)
    return [sculpt('thia', [(ell((0, .006, 0), .044, .016, .034), wood('#e2b07a', '#b07c50')), (cap((.035, .014, 0), (.20, .050, 0), .0085, .011), wood('#e2b07a', '#b07c50'))], .0046, tris_max=700), sculpt('mu', [(ell((0, .020, 0), .034, .017, .026), lit('#d89414', '#f8cc44')), (ell((-.006, .034, .002), .014, .010, .012), '#f8cc44')], .0042, tris_max=320, pivot=(0, .02, 0))]
@P('dongho', elev=8)
def f():   # đồng hồ cát
    fr = [cyl((0, 0, 0), (0, .016, 0), .072), cyl((0, .244, 0), (0, .260, 0), .072)]
    kh = sculpt('khung', [(fr, '#3c80a6'), ([cap((.058*math.cos(a), .012, .058*math.sin(a)), (.058*math.cos(a), .248, .058*math.sin(a)), .0062) for a in (.52, 2.62, 4.71)], '#f0c45c')], .005, tris_max=1100)
    vo = vo_kinh('vo', [(.044, .016), (.050, .04), (.048, .08), (.028, .112), (.0085, .130), (.028, .148), (.048, .180), (.050, .22), (.044, .244)], 20); S = lambda P_, n: mix('#ee7a54', '#ffb488', ss(n[:, 1], -.2, .9))
    return [kh, vo, fuse('tren', [rev('tren', [(0, .131), (.008, .134), (.026, .150), (.044, .182), (.046, .206), (0, .210)], 18, S)], (0, .131, 0)), fuse('duoi', [rev('duoi', [(0, .017), (.045, .017), (.046, .034), (.030, .066), (.010, .086), (0, .089)], 18, S)], (0, .017, 0))]
@P('dong')
def f():   # dòng nước sốt rót xuống
    return fuse('dong', [rod('dong', [(0, 0, 0), (.004, -.05, 0), (-.003, -.10, 0), (.003, -.15, 0), (0, -.20, 0)], [.009, .008, .008, .009, .013], '#fbdc8c', 8)], pivot=(0, 0, 0))
@P('caro')
def f():   # cà rốt của Cún Bơ
    return sculpt('caro', [(cap((-.075, .02, 0), (.05, .022, 0), .008, .021), lambda P_, n: mix('#f28a34', '#ffb460', ss(np.sin(P_[:, 0]*180), .6, .95)*.5)), ([ell((.075+.012*k, .03+.010*k, .012*(k-1)), .026, .008, .010, (0, (k-1)*24, 28)) for k in range(3)], '#6cb84c')], .0042, tris_max=520)
# ── mô hình khổng lồ: bể dầu và nước
WX, HY, ZD = .98, 1.16, .26   # nửa rộng, cao, nửa sâu
G = {1: (-.52, .52, .15), 2: (.10, .66, .145), 3: (.56, .40, .15), 4: (-.80, .82, .07), 5: (-.17, .33, .075), 6: (.38, .88, .065), 7: (.80, .74, .07), 8: (-.24, .90, .06)}
def bn(name, c, ang, s, face=True, lo=True):   # bạn nối tay: tay vàng ở đầu trong, tay xanh ở đầu ngoài
    a = math.radians(ang); d = np.array([math.cos(a), math.sin(a), 0]); q = np.array([-d[1], d[0], 0]); c = np.array(c, float); L = .30*s
    pts = [tuple(c+d*L*t+q*.035*s*math.sin(t*6.28)) for t in np.linspace(.12, .88, 4 if lo else 9)]
    o = [rod('b', pts, .026*s if lo else [.022*s, .028*s, .036*s, .040*s, .042*s, .040*s, .036*s, .028*s, .022*s], lambda P_, n: mix('#e8608c', '#ffa8c0', ss(n[:, 1]+n[:, 2]*.5, -.3, 1.)), 4 if lo else 10), orb('v', tuple(c+d*L*.06), .040*s, OIL2, 5 if lo else 10, 4 if lo else 7), orb('x', tuple(c+d*L*.96), .044*s, '#2f8cd0', 5 if lo else 10, 4 if lo else 7)]
    return o
@P('be', elev=6, azim=-6)
def f():
    nen = [grid('n', lambda u, v: np.stack([-WX+.02+(2*WX-.04)*u, .02+(HY-.09)*v, np.full(len(u), -ZD+.02)], 1), 9, 8, lambda P_, n: mix(mix('#4fb0e0', '#a8e2f8', ss(P_[:, 1], 0, 1.0)), '#d8f6ff', ss(nz3(P_, 3.2), .15, .8)*.35), wrap=False, flip=False)]
    fr = sculpt('f', [([cap((a*WX, .0, b*ZD), (a*WX, HY, b*ZD), .026) for a in (-1, 1) for b in (-1, 1)]+[cap((-WX, y, b*ZD), (WX, y, b*ZD), .026) for y in (.01, HY) for b in (-1, 1)]+[cap((a*WX, y, -ZD), (a*WX, y, ZD), .026) for y in (.01, HY) for a in (-1, 1)], metal('#d8804c', '#ffdcae', '#a8543c')), ([ball((a*WX, HY+.03, b*ZD), .045) for a in (-1, 1) for b in (-1, 1)], '#f0c45c'), (box((0, .0, 0), WX, .018, ZD, .008), '#e8dccc')], .017, tris_max=900)
    bong = fuse('bong', [grid('s', lambda u, v, x=x, w=w: np.stack([x+w*u+.16*v, .30+.62*v, np.full(len(u), ZD+.012)], 1), 2, 2, '#ffffff', wrap=False) for x, w in ((-.86, .055), (-.76, .022))])
    hats = []
    WC = lambda P_, n: mix('#2478c4', '#8ad4ff', ss(n[:, 1]*.7+n[:, 2]*.4-n[:, 0]*.2, -.5, .95))
    for j in range(3):   # ba hàng hạt nước nắm tay nhau
        o = []; m = 8-(j % 2); X = [(-.79 if j % 2 == 0 else -.68)+.226*i for i in range(m)]; Y = [.15+.245*j+.020*math.sin(i*1.9+j) for i in range(m)]; z = -.08
        for i in range(m):
            o.append(orb('h', (X[i], Y[i], z), .070, WC, 8, 6)); o += [orb('e', (X[i]+s*.024, Y[i]+.012, z+.066), 0.012, '#2a3050', 4, 3) for s in (-1, 1)]
            if i: o.append(rod('a', [(X[i-1]+.055, Y[i-1]-.012, z), ((X[i]+X[i-1])/2, (Y[i]+Y[i-1])/2-.040, z+.012), (X[i]-.055, Y[i]-.012, z)], .0165, '#5ab4ee', 4))
        hats.append(fuse(f'hat{j+1}', o, (0, .15+.245*j, z)))
    lop = fuse('lop', [grid('l', lambda u, v: np.stack([-WX+.025+(2*WX-.05)*u, np.where(v < .5, 1.07-.27*(1-v*2)+.014*np.sin(u*16)*(1-v*2), 1.07), np.where(v < .5, ZD-.03, ZD-.03-(2*ZD-.06)*(v*2-1))], 1), 25, 5, lambda P_, n: np.where((P_[:, 1] > 1.066)[:, None], hexrgb('#fff0a4'), mix(OIL, '#ffdc60', ss(P_[:, 1], .80, 1.05))), wrap=False, flip=False)], (0, 1.07, 0))
    OC = lambda P_, n: mix('#e08c10', '#ffe478', ss(n[:, 1]*.7+n[:, 2]*.35-n[:, 0]*.25, -.45, .95))
    out = [fuse('nen', nen+[fr]), *hats, lop]
    for k, (x, y, r) in G.items():
        o = [orb('g', (x, y, .10), r, OC, 14 if k < 4 else 9, 9 if k < 4 else 6), orb('s', (x-r*.42, y+r*.45, .10+r*.76), r*.13, '#fffbe4', 5, 3, .7)]; out.append(fuse(f'g{k}', o, (x, y, .10)))
    for k in (1, 2, 3):
        x, y, r = G[k]; o = sum([bn('c', (x+math.cos(a)*r*.93, y+math.sin(a)*r*.93, .115), math.degrees(a), .52) for a in np.arange(6)*math.pi/3+.25], []); out.append(fuse(f'v{k}', o, (x, y, .10)))
    return out+[bong]
@P('bn', elev=6)
def f():   # bạn nối tay để kéo, đứng thẳng, có mặt cười
    o = bn('b', (0, 0.012, 0), 90, 1.0, lo=False); o += [orb('e', (s*.015+.012, .168, .043), .0075, '#2a3050', 6, 5) for s in (-1, 1)]+[orb('m', (s*.030+.012, .150, .036), .008, '#ffd0dc', 6, 4) for s in (-1, 1)]+[rod('c', [(.012-.009, .148, .043), (.012, .143, .045), (.012+.009, .148, .043)], .0028, '#8c2c50', 4)]
    return fuse('bn', o)
@P('hu', elev=14)
def f():   # hũ mù tạt khổng lồ
    HU = lambda P_, n: np.where(((P_[:, 1] > .10) & (P_[:, 1] < .29))[:, None], hexrgb('#fffaf0'), hexrgb('#4a94b0'))
    return fuse('hu', [rev('h', [(0, 0), (.15, 0), (.19, .03), (.20, .097), (.20, .103), (.20, .285), (.20, .291), (.19, .36), (.165, .40), (.175, .41), (.175, .435), (.155, .435), (.15, .40), (0, .40)], 28, lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) < .152)[:, None] & (P_[:, 1:2] > .38), hexrgb('#f0b428'), HU(P_, n)))]+[sculpt('t', [(ell((0, .425, 0), .135, .05, .13), lit('#e09a18', '#fbd050')), ([ell((.0, .195, .197), .07, .055, .010)], '#f2b428'), ([ball((.028*math.cos(a), .195+.028*math.sin(a), .205), .012) for a in np.arange(5)*1.257], '#a86c14'), (cap((.06, .44, 0), (.17, .66, -.03), .014, .020), wood('#e2b07a', '#b07c50'))], .0095, tris_max=1100)])
# ── cân thăng bằng và hai cốc đong bằng nhau
AR = .44
@P('can', elev=8)
def f():
    tru = sculpt('tru', [(lathe([(0, 0), (.19, 0), (.19, .03), (.07, .06), (.032, .14), (.028, .80), (.04, .84), (0, .86)]), metal('#d8a040', '#ffeaa8', '#9a6a3c')), (ball((0, .90, 0), .045), '#e87a64')], .0105, tris_max=900)
    don = sculpt('don', [([cap((-AR, .80, .035), (0, .835, .035), .014, .022), cap((0, .835, .035), (AR, .80, .035), .022, .014)], '#3c80a6'), (ell((0, .835, .055), .045, .045, .016), '#f0c45c'), ([ball((s*AR, .80, .035), .022) for s in (-1, 1)], '#f0c45c')], .008, tris_max=560, pivot=(0, .835, .035))
    out = [tru, don]
    for k, s in ((1, -1), (2, 1)):
        x = s*AR; out.append(sculpt(f'dia{k}', [(lathe([(0, .335), (.10, .335), (.155, .360), (.160, .368), (.150, .368), (.10, .347), (0, .347)], (x, 0, .035)), ('#f0c45c', '#5a9cc0')[k-1]), ([cap((x+.15*math.cos(a), .365, .035+.15*math.sin(a)), (x, .80, .035), .0042) for a in (.6, 2.55, 4.71)], '#a8743c')], .0068, tris_max=760, pivot=(x, .347, .035)))
    return out
def coc(side, top, dot):
    def f(): return [vo_kinh('vo', [(0, 0), (.058, 0), (.066, .008), (.082, .200), (.086, .206), (.080, .208), (.074, .200), (.060, .016), (0, .014)], 24), fuse('nuoc', [rev('n', [(0, .015), (.057, .015), (.060, .022), (.0675, .100), (.0735, .172), (.0725, .175), (0, .175)], 24, lambda P_, n: np.where((n[:, 1] > .7)[:, None], hexrgb(top), side(P_, n)))]), sculpt('vach', [(ring((0, .175, 0), .0805, .0042), '#e8483c')], .0040, tris_max=420)]
    return f
P('cocdau', elev=14)(coc(grad(OIL, OIL2, .02, .17), '#ffeaa0', None))
P('cocnuoc', elev=14)(coc(grad('#2f8cd0', '#8ad4f8', .02, .17), '#c8f0ff', None))
if __name__ == '__main__': P.run()
