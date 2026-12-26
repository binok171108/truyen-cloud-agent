import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch23/src/_raw/props')
OIL, OIL2 = '#f2b428', '#ffe06c'
TIM, LAM, GAC, NGHE, DUA = ('#7c3cb4', '#c08cf0'), ('#2c58dc', '#8cb4ff'), ('#e8441c', '#ff9454'), ('#f0a010', '#ffe05c'), ('#2f9c4c', '#a4e46c')
def rev(name, prof, n, col, c=(0, 0, 0), flip=True):
    pr = np.array(prof, float); m = len(pr)
    def f(u, v): k = np.clip(np.round(v*(m-1)).astype(int), 0, m-1); t = u*2*math.pi; return np.stack([c[0]+pr[k, 0]*np.cos(t), c[1]+pr[k, 1], c[2]+pr[k, 0]*np.sin(t)], 1)
    return grid(name, f, n, m, col, flip=flip)
def orb(name, c, r, col, nu=10, nv=7, sy=1.0, sx=1.0, rz=0):
    q = math.radians(rz)
    def f(u, v): t = u*2*math.pi; o = v*math.pi; x, y = r*sx*np.sin(o)*np.cos(t), -r*sy*np.cos(o); return np.stack([c[0]+x*math.cos(q)-y*math.sin(q), c[1]+x*math.sin(q)+y*math.cos(q), c[2]+r*np.sin(o)*np.sin(t)], 1)
    return grid(name, f, nu, nv, col, flip=True)
def rod(name, pts, r, col, n=6):
    pts = np.array(pts, float); m = len(pts); T = np.gradient(pts, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; Z = np.array([.13, .1, 1.]); S = np.cross(T, Z); S /= np.linalg.norm(S, axis=1)[:, None]+1e-9; Bn = np.cross(S, T); rr = np.full(m, r) if np.isscalar(r) else np.array(r)
    def f(u, v): k = np.clip(np.round(v*(m-1)).astype(int), 0, m-1); t = u*2*math.pi; return pts[k]+S[k]*(rr[k]*np.cos(t))[:, None]+Bn[k]*(rr[k]*np.sin(t))[:, None]
    return grid(name, f, n, m, col, flip=False)
def liq(name, prof, top, side=None, n=28, piv=None, wav=None):   # khối nước/dầu: mặt trên phẳng, thành theo vật chứa
    y1 = prof[-1][1]
    def col(P_, k):
        c = np.tile(hexrgb(top), (len(P_), 1)) if isinstance(top, str) else top(P_, k)
        return c if side is None else np.where((P_[:, 1] > y1-.0015)[:, None], c, side(P_, k) if callable(side) else hexrgb(side))
    return fuse(name, [rev(name, prof, n, col)], pivot=piv)
def lum(L_, r, cols, seed=1, nu=5, nv=4):   # nhiều mẩu vụn nhỏ
    rs = np.random.RandomState(seed); return [orb('l', c, r*rs.uniform(.7, 1.3), cols[k % len(cols)], nu, nv, rs.uniform(.6, 1), rs.uniform(.8, 1.3), rs.uniform(0, 90)) for k, c in enumerate(L_)]
def shade(a, b): return lambda P_, n: mix(a, b, ss(n[:, 1]*.7+n[:, 2]*.4-n[:, 0]*.2, -.5, .95))
# ── cảnh 1: cối giã, bát nước, khăn lọc, quả gấc
@P('coi', elev=24)
def f():
    da = lambda P_, n: mix('#8c9cb4', '#dfe6ee', ss(n[:, 1]*.6+n[:, 2]*.4+nz3(P_, 26)*.25, -.5, .9))
    coi = rev('coi', [(0, 0), (.12, 0), (.135, .02), (.10, .05), (.135, .10), (.165, .185), (.172, .20), (.160, .205), (.140, .19), (.118, .10), (.07, .06), (0, .055)], 30, da)
    la = sculpt('la', [([ell((.066*math.cos(a), .150+.012*(k % 3), .066*math.sin(a)), .062, .013, .036, (20*math.sin(a), -math.degrees(a), 16)) for k, a in enumerate(np.arange(8)*.785)]+[ell((.0, .172, .0), .06, .014, .036, (0, 30, 8))], lambda P_, n: mix('#4f9c50', '#8c48ac', ss(nz3(P_, 24), -.1, .5))), ([cap((.02*math.cos(a), .172+.0*k, .02*math.sin(a)), (.11*math.cos(a), .172, .11*math.sin(a)), .0045) for k, a in enumerate(np.arange(8)*.785)], '#c070d4')], .0052, tris_max=1100, pivot=(0, .075, 0))
    nat = fuse('nat', [rev('n', [(0, .070), (.085, .080), (.127, .150), (.120, .163), (.06, .172), (0, .166)], 22, lambda P_, n: mix('#6c2ca4', '#c47ce8', ss(nz3(P_, 40)+n[:, 1]*.3, -.2, .8)))], pivot=(0, .062, 0))
    chay = sculpt('chay', [([cap((0, .205, 0), (0, .24, 0), .040, .040), cap((0, .25, 0), (0, .52, 0), .024, .020), cap((0, .53, 0), (0, .58, 0), .030, .034)], wood('#e8b878', '#b07c48', 50, 1)), (ring((0, .50, 0), .022, .007), '#3c80a6')], .0062, tris_max=800, pivot=(0, .205, 0))
    return [coi, la, nat, chay]
BP = [(0, 0), (.085, 0), (.09, .012), (.105, .02), (.155, .075), (.172, .118), (.176, .124), (.168, .126), (.150, .08), (.10, .032), (0, .026)]
def bat(rim, them):
    def f():
        b = rev('bat', BP, 34, lambda P_, n: np.where(((P_[:, 1] > .098) & (n[:, 0]*P_[:, 0]+n[:, 2]*P_[:, 2] > 0))[:, None], hexrgb(rim), hexrgb('#fffaf0')))
        w = lambda y, r: [(0, y-.05), (r-.052, y-.045), (r, y), (r-.004, y+.0004), (r*.5, y+.0006), (0, y+.0006)]
        nuoc = liq('nuoc', w(.094, .1535), lambda P_, n: mix('#8cd4f0', '#e0f8ff', ss(np.sin(np.hypot(P_[:, 0]-.03, P_[:, 2]+.02)*95), .5, 1.)*.7), piv=(0, .094, 0))
        return [b, nuoc]+them()
    return f
def _b1():
    def c(P_, n): a = np.arctan2(P_[:, 2], P_[:, 0]); r = np.hypot(P_[:, 0], P_[:, 2]); return mix('#6424a8', '#a45ce0', ss(np.sin(a*2+r*42), -.2, 1.))
    return [liq('tim', [(0, .05), (.105, .055), (.1545, .0985), (.150, .0992), (.115, .0992), (.08, .0992), (.04, .0992), (0, .0992)], c, piv=(0, .0985, 0)),
            fuse('dong', [rod('d', [(0, .0, 0), (.002, -.05, 0), (-.001, -.10, 0), (0, -.15, 0)], [.011, .009, .009, .012], '#8c48d4', 8)], pivot=(0, 0, 0))]
def _b2():
    rs = np.random.RandomState(4); L = [(.075*math.cos(a)*q, .098+.008*(k % 2), .075*math.sin(a)*q+.01) for k, (a, q) in enumerate([(.3, 1), (1.5, 1.2), (2.6, .8), (3.7, 1.15), (4.9, .9), (5.7, 1.3), (0, .1)])]
    return [sculpt('cuc', [([ell(p, .024*rs.uniform(.8, 1.25), .018, .021*rs.uniform(.8, 1.2), (0, k*50, 0)) for k, p in enumerate(L)], lambda P_, n: mix('#d8301c', '#ff7440', ss(n[:, 1]+nz3(P_, 60)*.4, .1, 1.)))], .0048, tris_max=900, pivot=(0, .098, 0))]
P('bat1', elev=26)(bat('#8c5cc4', _b1)); P('bat2', elev=26)(bat('#e8683c', _b2))
@P('vatkhan', elev=18)
def f():   # rây tre gác trên miệng bát, túi vải bọc lá giã
    ray = sculpt('ray', [(ring((0, .010, 0), .172, .011), '#d8a45c'), ([cap((-.165, .008, z), (.165, .008, z), .0052) for z in (-.09, -.045, 0, .045, .09)]+[cap((x, .008, -.165), (x, .008, .165), .0052) for x in (-.09, -.045, 0, .045, .09)], '#f0cc84')], .0058, tris_max=1300)
    def g(u, v):
        t = u*2*math.pi; k = np.clip(np.round(v*(len(TP)-1)).astype(int), 0, len(TP)-1); R, Y = TP[k, 0], TP[k, 1]; q = 1+.10*np.sin(t*7+Y*26)*ss(Y, .05, .13); return np.stack([R*q*np.cos(t), Y, R*q*np.sin(t)], 1)
    TP = np.array(curve([(0, .014), (.055, .016), (.098, .045), (.098, .085), (.062, .125), (.024, .150), (.020, .165), (.045, .195), (.070, .222), (.0, .205)], 3))
    tui = fuse('tui', [grid('t', g, 28, len(TP), lambda P_, n: mix(mix('#fff8ea', '#8c48c8', ss(P_[:, 1], .135, .05)*.9), '#ffffff', ss(n[:, 1], .2, 1)*.15), flip=True), sculpt('day', [(ring((0, .157, 0), .026, .008), '#e8604c')], .004, tris_max=220)], pivot=(0, .014, 0))
    return [ray, tui]
@P('gac', elev=26, azim=-12)
def f():   # quả gấc và nửa quả bổ sẵn trên đĩa
    GAI = lambda c, r: (lambda P_, n: mix('#ee6c1c', '#ffb850', ss(np.sin((P_[:, 1]-c[1])*165)*np.sin(np.arctan2(P_[:, 2]-c[2], P_[:, 0]-c[0])*13), .1, .8)))
    dia = rev('dia', [(0, 0), (.12, 0), (.205, .026), (.21, .033), (.20, .034), (.12, .013), (0, .012)], 34, lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) > .183)[:, None], hexrgb('#3f8a94'), hexrgb('#fffaf0')))
    c1 = (-.095, .100, -.03); q1 = sculpt('q1', [(ell(c1, .078, .096, .078, (0, 0, 16)), GAI(c1, .08)), (cap((-.122, .188, -.03), (-.128, .222, -.025), .010), '#5f9c48')], .0062, tris_max=900)
    c2 = (.085, .088, .03); a = .083
    def half(u, v): t = u*2*math.pi; o = v*math.pi/2; return np.stack([c2[0]+a*np.cos(o)*0+a*np.sin(math.pi/2-o)*np.cos(t), c2[1]+a*1.1*np.sin(math.pi/2-o)*np.sin(t), c2[2]-a*np.sin(o)], 1)
    vo = grid('v', half, 28, 9, GAI(c2, a), flip=False)
    def mat(u, v): t = u*2*math.pi; return np.stack([c2[0]+a*v*np.cos(t), c2[1]+a*1.1*v*np.sin(t), c2[2]+.001+.012*(1-v)], 1)
    m = grid('m', mat, 28, edges(6, (.70, .90)), lambda P_, n: (lambda r: np.where((r > .90)[:, None], hexrgb('#f08030'), np.where((r > .70)[:, None], hexrgb('#ffd078'), hexrgb('#d8301c'))))(np.hypot((P_[:, 0]-c2[0])/a, (P_[:, 1]-c2[1])/a/1.1)), flip=False)
    hat = lum([(c2[0]+.036*math.cos(t), c2[1]+.040*math.sin(t), c2[2]+.012) for t in np.arange(6)*1.047]+[(c2[0], c2[1], c2[2]+.018)], .021, ['#f04a24', '#e03418'], 3, 9, 6)
    return [dia, q1, fuse('nua', [vo, m]+hat)]
@P('thit')
def f():   # nắm thịt gấc đỏ
    return sculpt('thit', [([ell((.026*math.cos(a), .004*math.sin(a*3), .026*math.sin(a)), .030, .024, .026, (0, a*57, 0)) for a in np.arange(5)*1.257]+[ball((0, .016, 0), .028)], lambda P_, n: mix('#d8301c', '#ff7440', ss(n[:, 1]+nz3(P_, 60)*.4, .1, 1.)))], .0048, tris_max=700)
# ── cảnh 2: giỏ, năm thứ hái được, hai lọ thử
@P('gio', elev=24)
def f():
    w = lambda P_, n: mix('#f0c880', '#b8844c', ss(np.sin(P_[:, 1]*150)*np.sin(np.arctan2(P_[:, 2], P_[:, 0])*20), 0, .5)*.6)
    return fuse('gio', [rev('g', [(0, 0), (.17, 0), (.20, .05), (.225, .13), (.235, .145), (.225, .15), (.205, .13), (.18, .06), (0, .05)], 40, w), sculpt('q', [(tube([(.225*math.cos(t), .14+.20*math.sin(t), 0) for t in np.linspace(0, math.pi, 13)], .012), '#c08c50'), (ring((0, .143, 0), .23, .012), '#4a94a8')], .0085, tris_max=900)])
def leafg(c, L, w, yaw, tilt, col, vein, n=6):   # một chiếc lá có gân giữa
    ca, sa, cy, sy = math.cos(math.radians(tilt)), math.sin(math.radians(tilt)), math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    def f(u, v):
        s = u*2-1; wd = w*np.sin(np.clip(v, .02, .99)*math.pi)**.75; x = s*wd; z = v*L; y = .012*np.sin(v*math.pi)+np.abs(s)*wd*.22; y, z = y*ca+z*sa, z*ca-y*sa; return np.stack([c[0]+x*cy+z*sy, c[1]+y, c[2]-x*sy+z*cy], 1)
    def cl(P_, k):
        d = P_-np.array(c); x = d[:, 0]*cy-d[:, 2]*sy; return np.where((np.abs(x) < w*.10)[:, None], hexrgb(vein), mix(col[0], col[1], ss(np.abs(x), w*.2, w)))
    us = [0, .25, .44, .46, .54, .56, .75, 1]; a = grid('l', f, us, n+3, cl, wrap=False, flip=True); b = grid('l', lambda u, v: f(u, v)-np.array([0, .002, 0]), us, n+3, cl, wrap=False, flip=False); return [a, b]
@P('hcam', elev=40)
def f(): return fuse('hcam', sum([leafg((0, .01+.008*k, 0), .15, .046, a, 24, ('#5a9c54', '#8c4cac'), '#e08cec') for k, a in enumerate((10, 82, 154, 226, 298))], []))
@P('hbiec', elev=50)
def f():   # hoa đậu biếc: cánh cờ lam to, họng trắng vàng
    def g(u, v): t = u*2*math.pi; r = v*(.062+.010*np.sin(t*1+1.57)+.004*np.sin(t*9)); return np.stack([r*np.cos(t), .022+.022*v*v+.004*np.sin(t*9)*v, r*1.15*np.sin(t)+.0], 1)
    col = lambda P_, n: (lambda r: np.where((r < .017)[:, None], hexrgb('#fff0a0'), mix('#e8f0ff', '#2c50e0', ss(r, .017, .036))))(np.hypot(P_[:, 0], P_[:, 2]))
    o = [grid('h', g, 30, edges(7, (.27,)), col, flip=True), grid('h', lambda u, v: g(u, v)-np.array([0, .003, 0]), 30, 4, '#3c5ce0', flip=False), orb('n', (0, .034, .020), .018, '#4a70f4', 9, 6, .7, 1.0)]
    return fuse('hbiec', o+[sculpt('c', [(cap((0, .02, -.03), (0, .0, -.09), .007), '#5fa048'), (ell((.03, .008, -.075), .03, .006, .018, (0, 30, 0)), '#6cb84c')], .004, tris_max=260)])
@P('hgac', elev=12)
def f(): return sculpt('hgac', [(ell((0, .085, 0), .070, .086, .070), lambda P_, n: mix('#ee6c1c', '#ffb850', ss(np.sin(P_[:, 1]*165)*np.sin(np.arctan2(P_[:, 2], P_[:, 0])*13), .1, .8))), (cap((0, .165, 0), (.01, .205, 0), .009), '#5f9c48'), (ell((.045, .185, .01), .045, .008, .026, (0, 0, 14)), '#6cb84c')], .0056, tris_max=900)
def cunghe(s=1.0, c=(0, 0, 0)):   # củ nghệ: thân ngang, nhiều nhánh ngón
    q = lambda *p: tuple(np.array(p)*s+np.array(c)); vo = lambda P_, n: mix('#d88a2c', '#ffc45c', ss(n[:, 1]*.6+n[:, 2]*.3+np.sin((P_[:, 0]-c[0])*150/s)*.25, -.3, .9))
    return [([cap(q(-.075, .032, 0), q(.06, .036, 0), .030*s, .028*s), cap(q(-.03, .04, 0), q(-.055, .092, .01), .021*s, .014*s), cap(q(.025, .04, 0), q(.050, .100, .0), .021*s, .015*s), cap(q(.05, .035, .01), q(.108, .050, .025), .021*s, .013*s), cap(q(-.01, .03, .015), q(-.02, .03, .065), .019*s, .013*s)], vo), ([ell(q(.058, .110, .0), .0125*s, .006*s, .0125*s, (0, 0, -14)), ell(q(-.092, .030, .012), .010*s, .020*s, .018*s)], '#ff9414')]
@P('hnghe', elev=14)
def f(): return sculpt('hnghe', cunghe(), .0052, tris_max=900)
@P('hdua', elev=20)
def f(): return fuse('hdua', sum([leafg((.0, .012, -.03), L, .019, a, t, ('#3c9c54', '#90d85c'), '#c4f08c') for a, t, L in ((-52, 34, .17), (-24, 46, .20), (0, 28, .20), (24, 46, .20), (52, 34, .17))], [])+[sculpt('b', [(ring((0, .018, -.022), .017, .006), '#f0cc84'), (cap((0, .014, -.05), (0, .018, -.01), .013), '#d8f0a8')], .004, tris_max=300)])
def lo(nap, tron, nuoc, dau, them):   # lọ thử: nửa nước nửa dầu
    def f():
        R, B0, H = .058, .012, .205; YM = B0+H*.5
        d = lambda name, y0, y1, side, top, piv: liq(name, [(0, y0), (R-.005, y0), (R, y0+.005), (R, (y0+y1)/2), (R, y1-.005), (R-.005, y1), (0, y1)], top, side, 22, (0, piv, 0))
        vo = rev('vo', [(0, 0), (.054, 0), (.064, .010), (.064, .185), (.064, .205), (.060, .228), (.040, .248), (.032, .256), (.032, .278), (.027, .278)], 24, lambda P_, k: mix('#e6f8ff', '#ffffff', ss(k[:, 0]*-.6+k[:, 2]*.4, .2, .9)))
        return [vo, d('nuoc', B0, YM, nuoc[0], nuoc[1], B0), d('dau', YM, B0+H, dau[0], dau[1], B0+H), d('tron', B0+.0005, B0+H-.0005, tron[0], tron[1], B0)]+them(R, B0, H, YM)+[
                sculpt('nap', [(cyl((0, .262, 0), (0, .298, 0), .040, .037), nap), ([cyl((.040*math.cos(a), .266, .040*math.sin(a)), (.037*math.cos(a), .294, .037*math.sin(a)), .0036) for a in np.linspace(0, 6.28, 13)[:-1]], '#fffaf0'), (ring((0, .258, 0), .034, .0055), '#8fd0e6')], .0050, tris_max=640)]
    return f
hatt = lambda bg, dot, sc, th=.05: (lambda P_, n: mix(bg, dot, ss(nz3(P_, sc, 3), th, th+.15)))
P('lo1', elev=10)(lo('#8c5cc4', (hatt('#c89cc8', '#f4cc74', 85), '#dcb4d8'), (grad('#6828b0', '#9c5cdc', .02, .11), '#9c5cdc'), (grad(OIL, OIL2, .11, .21), OIL2), lambda R, B0, H, YM: []))
def _l2(R, B0, H, YM):
    d = lambda name, y0, y1, side, top, piv, k=1.004: liq(name, [(0, y0), (R*k-.005, y0), (R*k, y0+.004), (R*k, (y0+y1)/2), (R*k, y1-.004), (R*k-.005, y1), (0, y1)], top, side, 22, (0, piv, 0)); rs = np.random.RandomState(2)
    cuc = fuse('cuc', lum([(R*.80*math.cos(a), YM-.006+.004*(k % 2), R*.80*math.sin(a)) for k, a in enumerate(np.arange(9)*.698)], .017, ['#e8401c', '#f86030', '#d8301c'], 5, 8, 6), pivot=(0, YM, 0))
    vun = fuse('vun', lum([(R*1.0*math.cos(a), B0+rs.uniform(.006, .030), R*1.0*math.sin(a)) for a in np.arange(16)*.393], .0062, ['#f07038', '#e85028'], 6), pivot=(0, B0, 0))
    return [d('daudo', YM, B0+H, grad('#ee5420', '#ff8c40', .11, .21), '#ff9850', B0+H), cuc, vun]
P('lo2', elev=10)(lo('#f0743c', (hatt('#f0a87c', '#f8743c', 85), '#f4b48c'), (grad('#8cd0ec', '#c8f0fc', .02, .11), '#d8f6ff'), (grad(OIL, OIL2, .11, .21), OIL2), _l2))
# ── cảnh 3: hai bể khổng lồ mổ một nửa, thấy bên trong
RB, HB = .64, 1.04   # bán kính, cao
def arcwall(name, R, y0, y1, a0, a1, col, nu=26, nv=10, wave=0, seed=0):   # mảng cong áp thành bể, mép gợn sóng
    def f(u, v):
        a = np.radians(a0+(a1-a0)*u+(wave*np.sin(v*7+seed)*(1 if True else 0))*(np.where(u < .5, (1-u*2) if abs(a0) < 80 else 0, (u*2-1) if abs(a1) < 80 else 0))); return np.stack([R*np.sin(a), y0+(y1-y0)*v, -R*np.cos(a)], 1)
    return grid(name, f, nu, nv, col, wrap=False, flip=False)
def arctop(name, R, y, a0, a1, col, nu=18):   # mặt chất lỏng hình quạt
    def f(u, v): a = np.radians(a0+(a1-a0)*u); return np.stack([R*v*np.sin(a), np.full(len(u), y), -R*v*np.cos(a)], 1)
    return grid(name, f, nu, 3, col, wrap=False, flip=True)
def khung(c, c2, day):   # vành, đáy và hai cột đứng của bể
    hr = lambda y, r: [cap((RB*1.02*math.sin(a), y, -RB*1.02*math.cos(a)), (RB*1.02*math.sin(b), y, -RB*1.02*math.cos(b)), r) for a, b in zip(np.linspace(-1.57, 1.57, 15)[:-1], np.linspace(-1.57, 1.57, 15)[1:])]
    return [sculpt('kh', [(hr(HB, .030)+[cap((s*RB*1.02, 0, 0), (s*RB*1.02, HB, 0), .034) for s in (-1, 1)], c), ([ball((s*RB*1.02, HB+.02, 0), .052) for s in (-1, 1)], c2), ([box((0, .035, .0), RB*1.05, .040, .030, .012)]+hr(.03, .036), c)], .017, tris_max=1200),
            grid('dayb', lambda u, v: np.stack([RB*v*np.sin(np.radians(-90+180*u)), np.full(len(u), .055), -RB*v*np.cos(np.radians(-90+180*u))], 1), 18, 3, day, wrap=False, flip=True), arcwall('ngoai', RB*1.03, .0, HB, -90, 90, lambda P_, n: np.tile(hexrgb(c), (len(P_), 1)), 16, 3)]
def face(c, r, s=1.0, z=None):   # mắt, má, miệng cười trên mặt trước
    x, y, zz = c[0], c[1], c[2]+r*.90; o = [orb('e', (x+q*r*.34, y+r*.14, zz), r*.105, '#2a3050', 6, 5, 1.25) for q in (-1, 1)]+[orb('m', (x+q*r*.60, y-r*.10, zz-r*.12), r*.11, '#ffc4d4', 6, 4, .7) for q in (-1, 1)]
    return o+[rod('c', [(x-r*.17, y-r*.12, zz+r*.03), (x, y-r*.24, zz+r*.05), (x+r*.17, y-r*.12, zz+r*.03)], r*.035, '#5c2c50', 4)]
GW = [(-.40, .28, -.30), (-.12, .20, -.42), (.22, .27, -.44), (.44, .40, -.28), (-.44, .66, -.22), (.05, .74, -.50), (.42, .76, -.24)]
def cham_(L_, r, cols, seed): return lum(L_, r, cols, seed, 6, 5)
def mau(name, a0, a1, c, R, seed, tail=0):   # một màu lan ra: mảng cong + mặt trên + hạt li ti
    rs = np.random.RandomState(seed); w = arcwall('w', R, .065, .955, a0, a1, lambda P_, n: mix(c[0], c[1], ss(P_[:, 1]+.18*np.sin(P_[:, 0]*9+P_[:, 1]*7), .1, 1.05)), 16, 12, 9, seed)
    t = arctop('t', R*.985, .962+.0015*(seed % 4), a0, a1, c[1]); am = math.radians((a0+a1)/2)
    L = [(q*math.sin(b), rs.uniform(.12, .90), -q*math.cos(b)) for b, q in [(math.radians(rs.uniform(a0+8, a1-8)), rs.uniform(.38, .56)) for _ in range(16)]]
    return fuse(name, [w, t]+cham_(L, .020, [c[1], c[0], '#ffffff'], seed), pivot=(R*.8*math.sin(am), .5, -R*.8*math.cos(am)))
@P('benuoc', elev=12, azim=-4)
def f():
    nen = [arcwall('n', RB*.985, .06, .955, -90, 90, lambda P_, n: mix(mix('#4aa8e4', '#b0e6fa', ss(P_[:, 1], 0, 1.)), '#dcf6ff', ss(nz3(P_, 4), .15, .8)*.4), 24, 8), arctop('t', RB*.98, .960, -90, 90, '#c8f0ff')]+khung('#3c80a6', '#f0c45c', '#4aa0d8')
    g = []
    for k, p in enumerate(GW):   # giọt nước có hai tay
        g += [orb('g', p, .074, shade('#2478c4', '#94dcff'), 11, 8, 1.1)]+face(p, .074)+[rod('t', [(p[0]+s*.064, p[1]-.004, p[2]+.01), (p[0]+s*.094, p[1]+.014, p[2]+.02), (p[0]+s*.108, p[1]+.046, p[2]+.02)], .011, '#5ab4ee', 5) for s in (-1, 1)]
    rs = np.random.RandomState(8); V = [(q*math.sin(b), rs.uniform(.12, .90), -q*math.cos(b)) for b, q in [(math.radians(rs.uniform(-78, 78)), rs.uniform(.24, .56)) for _ in range(52)]]
    duc = fuse('duc', [arcwall('d', RB*.955, .065, .955, -88, 88, lambda P_, n: mix('#f4c848', '#fff0a4', ss(P_[:, 1]+nz3(P_, 5)*.3, .0, 1.)), 22, 8), arctop('t', RB*.95, .966, -90, 90, '#ffeeA0'.lower())], pivot=(0, .066, -.3))
    gao = fuse('gao', [orb('g', (0, .48, -.20), .135, lambda P_, n: mix('#e4e4f0', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .8)), 18, 13, 2.1, 1.0, -24)], pivot=(0, .48, -.20))
    q = math.radians(-24); bm = [(.135*1.02*math.sin(o)*math.cos(t), -.135*2.1*1.02*math.cos(o), .135*1.02*math.sin(o)*math.sin(t)) for o in (.6, 1.0, 1.4, 1.8, 2.2, 2.6) for t in (.5, 1.1, 1.7, 2.5)]
    bam = fuse('bam', lum([(x*math.cos(q)-y*math.sin(q), .48+x*math.sin(q)+y*math.cos(q), -.20+z) for x, y, z in bm], .024, ['#f0a010', '#ffc42c', '#e88c10'], 9, 6, 5), pivot=(0, .48, -.20))
    return [fuse('nen', nen), fuse('giot', g), mau('mcam', -88, 10, TIM, RB*.955, 1), mau('mbiec', -12, 88, LAM, RB*.94, 2), duc, fuse('vun', lum(V, .021, ['#f0a010', '#ffc42c', '#e88c10'], 7, 6, 5), pivot=(0, .97, -.25)), gao, bam]
@P('bedau', elev=12, azim=4)
def f():
    nen = [arcwall('n', RB*.985, .06, .955, -90, 90, lambda P_, n: mix(mix('#f0b02c', '#ffe88c', ss(P_[:, 1], 0, 1.)), '#fff4b8', ss(nz3(P_, 3), .15, .8)*.4), 24, 8), arctop('t', RB*.98, .960, -90, 90, '#fff2a8')]+khung('#e08a3c', '#fff0c0', '#f0b838')
    g = []
    for k, p in enumerate(GW): g += [orb('g', p, .064, shade('#e09410', '#fff0a0'), 11, 8, 1.55, 1.0, (-24, 18, -10, 26, 12, -18, 30)[k])]+face(p, .064)   # giọt dầu trơn, không có tay
    return [fuse('nen', nen), fuse('giot', g), mau('mgac', -88, -26, GAC, RB*.955, 3), mau('mnghe', -36, 36, NGHE, RB*.94, 4), mau('mdua', 26, 88, DUA, RB*.955, 5)]
def tay(c, col, r=.085):   # hạt màu nhiều tay nhỏ
    def f():
        o = [orb('b', (0, .15, 0), r, shade(*col), 20, 14)]+face((0, .15, 0), r)
        for a in (20, 68, 112, 160, 212, 328): q = math.radians(a); d = np.array([math.cos(q), math.sin(q), 0]); p = np.array([-d[1], d[0], 0]); b = np.array([0, .15, 0]); o += [rod('t', [tuple(b+d*r*.85), tuple(b+d*r*1.2+p*.012), tuple(b+d*r*1.55)], .0125, col[1], 6), orb('x', tuple(b+d*r*1.62), .021, '#4ab0f0', 8, 6)]
        return fuse('b', o+[orb('s', (-.032, .20, .058), .013, '#ffffff', 6, 5, .7)])
    return f
P('hacam', elev=6)(tay(0, TIM)); P('habiec', elev=6)(tay(0, LAM))
@P('hagac', elev=6)
def f():   # dài, áo trơn đỏ cam
    return fuse('b', [orb('b', (0, .15, 0), .070, shade(*GAC), 20, 16, 1.95, 1.0)]+face((0, .165, 0), .070)+[orb('s', (-.030, .235, .042), .012, '#ffe8d8', 6, 5, 1.6)])
@P('hanghe', elev=6)
def f(): return fuse('b', [orb('b', (0, .125, 0), .094, shade(*NGHE), 20, 14, 1.0, 1.05)]+face((0, .125, 0), .094)+[orb('n', (0, .222, 0), .022, NGHE[0], 9, 6, 1.2), orb('s', (-.036, .175, .058), .014, '#ffffff', 6, 5, .7)])
@P('hadua', elev=6)
def f():   # đầu tròn, đuôi dài uốn
    DU = curve([(.0, .125, 0), (.045, .085, 0), (.03, .045, 0), (-.03, .040, .02), (-.06, .025, .04), (-.02, .014, .06), (.05, .016, .06), (.10, .035, .05)], 3)
    return fuse('b', [orb('b', (-.01, .18, 0), .078, shade(*DUA), 20, 14), rod('d', DU, list(np.linspace(.036, .012, len(DU))), shade(*DUA), 9)]+face((-.01, .18, 0), .078)+[orb('s', (-.042, .222, .046), .012, '#ffffff', 6, 5, .7)])
@P('coito', elev=22)
def f():   # cối khổng lồ giã nghệ
    da = lambda P_, n: mix('#8c9cb4', '#e4eaf2', ss(n[:, 1]*.6+n[:, 2]*.4+nz3(P_, 9)*.25, -.5, .9))
    coi = rev('coi', [(0, 0), (.27, 0), (.29, .03), (.22, .08), (.29, .17), (.345, .36), (.355, .385), (.335, .395), (.30, .37), (.25, .20), (.16, .15), (0, .145)], 32, da)
    bot = fuse('bot', [rev('b', [(0, .155), (.18, .175), (.292, .325), (.27, .345), (.13, .358), (0, .350)], 24, lambda P_, n: mix('#e88c10', '#ffd048', ss(nz3(P_, 22)+n[:, 1]*.3, -.2, .8)))], pivot=(0, .15, 0))
    cuc = sculpt('cuc', cunghe(2.1, (-.01, .255, .0)), .0125, tris_max=1300, pivot=(0, .255, 0))
    chay = sculpt('chay', [([cap((0, .59, 0), (0, .64, 0), .075, .075), cap((0, .64, 0), (0, 1.13, 0), .045, .038), cap((0, 1.15, 0), (0, 1.24, 0), .056, .064)], wood('#e8b878', '#b07c48', 24, 1)), (ring((0, 1.09, 0), .042, .013), '#3c80a6'), (ring((0, .70, 0), .046, .012), '#f0826c')], .0135, tris_max=1100, pivot=(0, .515, 0))
    return [coi, bot, cuc, chay]
# ── cảnh 4: mâm lá chuối và năm phần xôi
@P('mam', elev=34)
def f():
    m = rev('m', [(0, 0), (.25, 0), (.285, .012), (.30, .040), (.306, .044), (.296, .046), (.275, .020), (0, .016)], 40, lambda P_, n: mix('#f0c880', '#b8844c', ss(np.sin(np.hypot(P_[:, 0], P_[:, 2])*120)*np.sin(np.arctan2(P_[:, 2], P_[:, 0])*24), 0, .5)*.55))
    def g(u, v): t = u*2*math.pi; r = v*(.255+.012*np.sin(t*8)); return np.stack([r*np.cos(t), .0225+.006*np.sin(t*8)*v*v, r*np.sin(t)], 1)
    la = grid('l', g, 48, 7, lambda P_, n: mix('#3f9c50', '#8cd468', ss(np.sin(P_[:, 0]*150)+np.abs(P_[:, 2])*3, -.6, 1.1)), flip=True)
    h = sculpt('h', [([ell((.022*math.cos(a), .040, .022*math.sin(a)), .020, .007, .012, (0, -math.degrees(a), 20)) for a in np.arange(6)*1.047], '#fffaf0'), (ball((0, .046, 0), .012), '#ffd048')], .0038, tris_max=420)
    return fuse('mam', [m, la, h])
def xoi(c0, c1, seed):   # nắm xôi: từng hạt nếp dài óng
    def f():
        rs = np.random.RandomState(seed); o = [orb('n', (0, .030, 0), .064, c0, 14, 8, .60, 1.05)]
        for k in range(120):
            t = k*2.39996; v = (k+.5)/120; ph = math.acos(1-v*1.12); d = np.array([math.sin(ph)*math.cos(t), math.cos(ph), math.sin(ph)*math.sin(t)]); p = (.071*d[0], max(.009, .032+.041*d[1]), .066*d[2]); a = rs.uniform(-70, 70); cc = mix(c0, c1, np.array([rs.uniform(.25, 1)]))[0]
            o.append(orb('h', p, .0088, (lambda P_, n, cc=cc: np.clip(cc*(1+.16*np.clip(n[:, 1:2], -1, 1)), 0, 1)), 5, 4, .85, 1.95, a))
        return fuse('x', o)
    return f
for k, (nm, c0, c1) in enumerate((('xdo', '#e8421c', '#ff9458'), ('xvang', '#f0a81c', '#ffe880'), ('xluc', '#4fa83c', '#b4ec78'), ('xtim', '#7a38b8', '#c898f4'), ('xlam', '#3c64dc', '#9cc0ff'))): P(nm, elev=26)(xoi(c0, c1, k))
@P('dia', elev=30)
def f():   # đĩa lá nhỏ đựng từng phần xôi
    return rev('d', [(0, 0), (.07, 0), (.105, .014), (.11, .020), (.104, .021), (.07, .008), (0, .007)], 26, lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) > .094)[:, None], hexrgb('#4a94b0'), hexrgb('#fffaf0')))
if __name__ == '__main__': P.run()
