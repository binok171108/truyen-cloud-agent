import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch11/src/_raw/props')
W1 = wood('#e2b07a', '#b07c50')
def bi(c, r, col, us=9, vs=6, sy=1.0):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*np.sin(t)*np.cos(a), c[1]-r*sy*np.cos(t), c[2]+r*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
def lat(name, segs, us=26, c=(0, 0, 0)):   # mặt tròn xoay sơn nét
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out)
# ── củ hành: đường viền nửa bên phải, đáy y 0, bán kính 1, cao 2
PROF = [(.0, .0), (.30, .02), (.66, .16), (.92, .46), (1.0, .82), (.90, 1.18), (.66, 1.46), (.36, 1.66), (.17, 1.84), (.12, 2.0)]
CP = np.array(curve(PROF, 6))
def prof(v): t = np.asarray(v)*(len(CP)-1); return np.interp(t, range(len(CP)), CP[:, 0]), np.interp(t, range(len(CP)), CP[:, 1])
def bulb(name, s, col, c=(0, 0, 0), us=26, vs=14, a0=0.0, a1=1.0, top=1.0, puff=0.0):   # thân tròn xoay, hoặc một múi (a0..a1)
    def f(u, v):
        r, y = prof(v*top); a = 2*math.pi*(a0+(a1-a0)*u); r = r+puff; return np.stack([c[0]+s*r*np.cos(a), c[1]+s*y, c[2]+s*r*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=True, wrap=(a1-a0) > .999, jitter=0)
FLESH = lambda P_, n: mix(mix('#d8c878', '#fffbe6', ss(n[:, 1]*.5+n[:, 2]*.4+n[:, 0]*-.2, -.5, .6)), '#b8d070', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*16), .55, 1.)*.6)
SKIN = lambda P_, n: mix(mix('#c87a34', '#f4bc6c', ss(n[:, 1]*.5+n[:, 2]*.5-n[:, 0]*.2, -.5, .8)), '#a8602c', ss(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*14+nz3(P_, 20)*2), .5, 1.)*.5)
def re(s, c=(0, 0, 0)): return sculpt('re', [([cap((c[0]+.10*s*math.cos(a), c[1]+.02*s, c[2]+.10*s*math.sin(a)), (c[0]+.24*s*math.cos(a), c[1]-.02*s, c[2]+.24*s*math.sin(a)), .035*s, .015*s) for a in np.linspace(0, 6.28, 7)[:-1]], '#c8a470')], .05*s, tris_max=160)
@P('hanhkho')
def f():   # củ hành tây còn bốn mảnh vỏ khô
    s = .098; out = [fuse('cu', [bulb('b', s, FLESH), re(s)])]
    for k in range(4):
        a = k/4; o = bulb('v', s, SKIN, us=9, vs=12, a0=a-.012, a1=a+.262, puff=.045); m = (a+.125)*2*math.pi
        i = bulb('v', s, '#f0cf98', us=9, vs=12, a0=a-.012, a1=a+.262, puff=.03); i.data.flip_normals(); out.append(fuse(f'vo{k+1}', [o, i], pivot=(s*math.cos(m)*.9, .02, s*math.sin(m)*.9)))
    return out
@P('hanhcu')
def f(): s = .098; return [fuse('cu', [bulb('b', s, FLESH), re(s)])]
def matcat(name, s, flat=.40, back=True):   # nửa củ úp mặt cắt ra trước: các vòng lớp sơn nét
    BAND = [.16, .30, .44, .58, .72, .86]
    def f(u, v):
        t = np.abs(u*2-1); r, y = prof(1-t); r = np.where(u < .5, -r, r); yc = .82; return np.stack([s*r*v, s*(yc+(y-yc)*v), 0*u+s*.012*np.cos(v*math.pi*7)], 1)
    def col(P_, n):
        x = P_[:, 0]/s; y = P_[:, 1]/s-.82; q = np.zeros(len(P_)); vs_ = np.linspace(0, 1, 60); cr, cy = CP[:, 0], CP[:, 1]-.82
        ang = np.arctan2(y, np.abs(x)); ca = np.arctan2(cy, cr); o = np.argsort(ca); R = np.interp(ang, ca[o], np.hypot(cr, cy)[o]); q = np.hypot(x, y)/np.maximum(R, 1e-6)
        c = np.tile(hexrgb('#fffdf0'), (len(P_), 1))
        for b in BAND: c = np.where((np.abs(q-b) < .021)[:, None], hexrgb('#ccd98e'), c)
        c = np.where((q > .93)[:, None], hexrgb('#e2b468'), c); return np.where((q < .10)[:, None], hexrgb('#dfe8a0'), c)
    vs = sorted(set([0]+[round(b+e, 3) for b in BAND for e in (-.026, -.010, .010, .026)]+[.09, .11, .92, .94, 1]))
    m = grid('m', f, 44, vs, col, wrap=False, jitter=0)
    def g(u, v): r, y = prof(v); a = math.pi*(1+u); return np.stack([s*r*np.cos(a), s*y, s*flat*2.2*r*np.sin(a)], 1)
    return fuse(name, [m]+([grid('l', g, 14, 14, FLESH, wrap=False, flip=True, jitter=0)] if back else []))
@P('hanhcat', elev=20)
def f():   # củ đã cắt: hai nửa dựng nghiêng khoe các vòng, vài lát tròn, con dao đặt phía sau
    s = .098; a, b = matcat('nua1', s), matcat('nua2', s)
    out = [a, b]; KY = lambda ob, rot, loc: (setV(ob, KB((K(V(ob)) @ rotm(rot).T)+np.array(loc))), ob)[1]
    KY(a, (-24, 16, 12), (-.088, .012, .0)); KY(b, (-24, -16, -12), (.088, .012, .0))
    def khoanh(x, z, R):   # khoanh hành tròn, vòng lớp sơn nét
        B_ = (.28, .52, .76); c = lambda P_, n: (lambda q: np.where(((np.abs(q-B_[0]) < .035) | (np.abs(q-B_[1]) < .035) | (np.abs(q-B_[2]) < .035))[:, None], hexrgb('#b4cc68'), np.where((q > .95)[:, None], hexrgb('#dcb060'), hexrgb('#fffdf0'))))(np.hypot(P_[:, 0]-x, P_[:, 2]-z)/R)
        vs = sorted({0, 1.0}|{round(b+e, 3) for b in B_ for e in (-.045, -.03, .03, .045)}); return [grid('k', lambda u, v: np.stack([x+R*v*np.cos(u*2*math.pi), 0*v+.017, z+R*v*np.sin(u*2*math.pi)], 1), 22, vs, c, flip=True, jitter=0), lat('r', [([(R*.98, .001), (R*1.0, .009), (R, .017)], '#dcb060')], 22, (x, 0, z))]
    return [fuse('cat', out), fuse('lat', khoanh(-.115, .135, .052)+khoanh(.015, .150, .060)+khoanh(.135, .130, .046))]
@P('dao', elev=40)
def f():   # dao bếp nằm ngang, cán gỗ xanh
    return sculpt('dao', [(box((-.07, .012, 0), .12, .007, .030, .006), lambda P_, n: mix('#a4bccc', '#f6fbff', ss(n[:, 1]*.6+P_[:, 2]*9, -.3, .8))), (cap((.06, .016, -.008), (.16, .016, -.008), .015, .017), '#3c80a6'), ([ball((x, .031, -.008), .005) for x in (.085, .135)], '#f0c45c')], .0052, tris_max=520)
@P('chum')
def f():   # chùm hành treo, gốc ở đầu dây để đung đưa
    G = lambda P_, n: mix('#d08a3c', '#ffd890', ss(n[:, 1]*.5+n[:, 2]*.5, -.3, .9)); T = lambda P_, n: mix('#94487e', '#f0a8cc', ss(n[:, 1]*.5+n[:, 2]*.5, -.2, 1.))
    b = [((.05*(1 if k % 2 else -1), -.24-.058*k, .02+.03*(k % 3 == 0)), .062) for k in range(8)]
    return sculpt('chum', [(cap((0, 0, 0), (0, -.24, 0), .010, .024), '#dcc884'), (cap((0, -.24, 0), (0, -.62, 0), .012), '#dcc884'), ([ell(c, r_, r_*.95, r_*.9) for c, r_ in b[::2]], G), ([ell(c, r_, r_*.95, r_*.9) for c, r_ in b[1::2]], T), (ring((0, -.20, 0), .030, .010), '#e8604c')], .0115, tris_max=1100, pivot=(0, 0, 0))
MAYC = lambda P_, n: mix('#a88ae0', '#f6eeff', ss(n[:, 1]*.6+n[:, 2]*.35-n[:, 0]*.2, -.35, .75))
def puff(c, s): return [ell((c[0]+x*s, c[1]+y*s, c[2]+z*s), r*s, r*s*.92, r*s*.8) for x, y, z, r in ((0, 0, 0, .62), (-.55, -.12, .02, .42), (.55, -.10, .02, .44), (-.26, .30, -.02, .42), (.28, .32, 0, .40))]
@P('maynho')
def f():   # ba đám khí cay nhỏ (màu tím cho dễ thấy)
    return [sculpt(f'm{k+1}', [(puff((0, 0, 0), s), MAYC)], .0095*s/.08, tris_max=420, pivot=(0, 0, 0)) for k, s in enumerate((.085, .068, .075))]
@P('quat')
def f():   # quạt quay tay nhỏ: thổi về phía +z của chính nó
    M = metal('#e0a848', '#fff0b4', '#a87440')
    than = sculpt('than', [(lathe([(.0, 0), (.085, 0), (.085, .016), (.03, .035), (.016, .06), (.016, .145), (0, .145)]), '#3c80a6'), (ell((0, .20, -.035), .036, .036, .045), '#3c80a6'), ([ring((0, .20, .02), r_, .0052, axis='z', n=26) for r_ in (.128, .085)]+[cap((0, .20, .05), (.128*math.cos(a), .20+.128*math.sin(a), .02), .0032) for a in np.linspace(0, 6.28, 9)[:-1]], '#fffaf0'), (cap((0, .20, -.07), (.0, .20, -.10), .009), M)], .0058, tris_max=1900)
    canh = sculpt('canh', [(ball((0, .20, .012), .020), '#f0c45c'), ([ell((.062*math.cos(a), .20+.062*math.sin(a), .010), .052, .028, .006, (0, 0, math.degrees(a)+20)) for a in (0, 2.094, 4.189)], '#f0826c')], .0052, tris_max=600, pivot=(0, .20, .01))
    tay = sculpt('tay', [([cap((0, .20, -.098), (.05, .20, -.098), .007), cap((.05, .20, -.098), (.05, .20, -.135), .010)], '#e8604c')], .0052, tris_max=220, pivot=(0, .20, -.098)); return [than, canh, tay]
@P('kinhboi')
def f():   # kính bơi, gốc ở giữa sống mũi
    fr = [ring((s*.092, 0, .0), .070, .016, axis='z', n=22) for s in (-1, 1)]+[cap((-.03, .012, .004), (.03, .012, .004), .011)]
    st = [cap((s*.155, 0, -.006), (s*.222, .004, -.12), .012) for s in (-1, 1)]
    return [sculpt('gong', [(fr, '#2f9cc8'), (st, '#f0826c')], .0072, tris_max=1100), fuse('glass_mat', [bi((s*.092, 0, .004), .064, '#c8f0fa', 14, 7) for s in (-1, 1)])]
@P('banhcun')
def f():
    def x(c, ry): d = (math.cos(math.radians(ry))*.045, 0, -math.sin(math.radians(ry))*.045); return [cap((c[0]-d[0], c[1], c[2]-d[2]), (c[0]+d[0], c[1], c[2]+d[2]), .014)]+[ball((c[0]+e*d[0]+q*d[2]*.35, c[1], c[2]+e*d[2]-q*d[0]*.35), .019) for e in (-1, 1) for q in (-1, 1)]
    return [lat('bat', [([(.115, 0), (.12, .004), (.108, .05)], '#f0826c'), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], '#fffaf0')], 24), sculpt('banh', [([x((-.02, .062, .02), 20), x((.02, .074, -.015), -35), x((.0, .088, .01), 80)], '#e8a85c')], .0040, tris_max=900)]
@P('tosup', elev=40)
def f():   # tô súp hành: bánh mì và lát hành vàng trên mặt
    R, C, B, K = .225, '#fffdf6', '#9a6cc0', '#f2b84c'
    def dia(name, r, y, col): return grid(name, lambda u, v: np.stack([v*r*np.cos(u*2*math.pi), y+0*v, v*r*np.sin(u*2*math.pi)], 1), 30, 3, col, flip=True, jitter=0)
    v = [lat('to', [([(.085, 0), (.095, .002), (.10, .02)], B), ([(.10, .02), (.19, .065), (.205, .092)], C), ([(.206, .092), (.216, .118)], K), ([(.217, .118), (R, .138), (R, .146), (R-.014, .148), (R-.022, .118)], C)], 34), dia('canh', R-.020, .122, lambda P_, n: mix('#d88a34', '#f8c060', ss(nz3(P_, 14), -.4, .6)))]
    t = [([ring((.12*math.cos(a), .124, .12*math.sin(a)), q, .008, n=16) for a in (0.4, 1.7, 3.0, 4.4, 5.5) for q in (.040, .020)], '#fff0b8'), ([ell((.03*x, .136, .03*z), .062, .020, .046, (0, 30*x, 0)) for x, z in ((-1, .5), (1.1, -.4))], lambda P_, n: mix('#c87c34', '#ffd890', ss(n[:, 1]+nz3(P_, 40)*.4, .2, 1.))), ([ell((.15*math.cos(a), .132, .15*math.sin(a)), .010, .006, .007) for a in np.linspace(0, 6, 9)], '#5cb050')]
    return v+[sculpt('hanh', t, .0048, tris_max=1900)]
# ── mô hình khổng lồ: tòa nhà củ hành (bán kính 1,1 m)
S = 1.10; XR, YR, ZF = (-.60, 0.0, .60), .66, .32   # tim phòng, sàn phòng, mặt trước
def mx_(a, b): return lambda P_, n: mix(b, a, ss(P_[:, 2], .0, .30))
YC_ = [('#ffe06a', '#f2b030'), ('#b8e88c', '#62b05c'), ('#dcc0f6', '#9a6cc0')]
def arch_(w, h, n=10): return [(-w, 0), (w, 0)]+[(w*math.cos(a), h-w+w*math.sin(a)) for a in np.linspace(0, math.pi, n)]
@P('tohanh', elev=8, azim=-8)
def f():
    out = [fuse('than', [matcat('mat', S, back=False), bulb('l', S*1.0, SKIN, us=16, vs=16, a0=.5, a1=1.0)]+[bi((S*r_*math.cos(a)*1.0, S*(.82+r_*math.sin(a)*(.88 if a < 0 else 1.0)), .012), .030, c, 7, 3) for r_, n_, c in ((.79, 15, '#f6b0c4'), (.93-.28, 11, '#a4d4ec')) for a in np.linspace(-2.7, math.pi-.45+0, n_) if abs(math.sin(a)) > .55])]
    w, h = .235, .54
    out.append(sculpt('phong', [([box((0, YR-.022, .32), .99, .024, .32, .012)], W1), ([cap((x, YR-.04, .46), (x*.93, YR-.34, .04), .024) for x in (-.8, 0, .8)], '#c8925c')]+[([cap((x-w, YR, ZF), (x-w, YR+h-w, ZF), .032), cap((x+w, YR, ZF), (x+w, YR+h-w, ZF), .032)]+[cap((x+w*math.cos(a), YR+h-w+w*math.sin(a), ZF), (x+w*math.cos(b), YR+h-w+w*math.sin(b), ZF), .032) for a, b in zip(np.linspace(0, math.pi, 10)[:-1], np.linspace(0, math.pi, 10)[1:])], c1) for x, (c0, c1) in zip(XR, YC_)], .0175, tris_max=2000))
    def pan(x, z, w_, h_, col): 
        p = arch_(w_, h_, 12); n = len(p); q = np.array(p)
        return grid('p', lambda u, v: np.stack([x+np.interp(u*n, range(n+1), np.append(q[:, 0], q[0, 0]))*v, YR+.2+(np.interp(u*n, range(n+1), np.append(q[:, 1], q[0, 1]))-.2)*v, 0*u+z], 1), n, 3, col, jitter=0)
    def ham(x, col):   # lòng phòng: vòm nối từ mặt cắt ra khung cửa, trong và ngoài
        o = []
        for w_, h_, fl in ((w-.005, h-.005, False), (w+.03, h+.03, True)):
            p = [(w_, 0)]+[(w_*math.cos(a), h_-w_+w_*math.sin(a)) for a in np.linspace(0, math.pi, 11)]+[(-w_, 0)]; q = np.array(p); n = len(p)-1
            o.append(grid('h', lambda u, v, q=q, n=n: np.stack([x+np.interp(u*n, range(n+1), q[:, 0]), YR+np.interp(u*n, range(n+1), q[:, 1]), .02+(ZF-.02)*v], 1), n+1, 2, col, wrap=False, flip=fl, jitter=0))
        return o
    out.append(fuse('nen', [g for x, (c0, c1) in zip(XR, YC_) for g in ham(x, mx_(c0, c1))]+[pan(x, .045, w, h, c0) for x, (c0, c1) in zip(XR, YC_)]))
    for k, (x, (c0, c1)) in enumerate(zip(XR, YC_)):   # ba cánh cửa, bản lề bên trái
        st = [ell((x+(-.13 if k == 2 else .13), YR+.24, ZF+.075), .024, .024, .024)]
        ic = [[ell((x-.02, YR+.33, ZF+.055), .085, .055, .014, (0, 0, 20))], [ring((x-.07, YR+.27, ZF+.055), .038, .013, axis='z'), ring((x+.03, YR+.27, ZF+.055), .038, .013, axis='z'), cap((x-.05, YR+.30, ZF+.055), (x+.03, YR+.44, ZF+.055), .013), cap((x+.01, YR+.30, ZF+.055), (x-.07, YR+.44, ZF+.055), .013)], [cap((x-.10, YR+.28, ZF+.055), (x+.02, YR+.32, ZF+.055), .014), ell((x+.07, YR+.35, ZF+.055), .055, .055, .014)]][k]
        out.append(sculpt(f'cua{k+1}', [(extr([(a+x, b+YR+.005) for a, b in arch_(w-.012, h-.012)], .035, (0, 0, ZF+.03)), lambda P_, n, c1=c1: mix(c1, '#ffffff', ss(np.sin(P_[:, 0]*58), .9, 1.)*.35)), (ic, '#fffdf4'), (st, '#f0c45c')], .0125, tris_max=620, pivot=(x+(w if k == 2 else -w), YR, ZF+.045)))
    EY = '#4a3040'; ZN = .19
    def mat_(x, y, z, d=.045, r_=.016, ngu=False): return [cap((x+s*d-.018, y, z), (x+s*d+.018, y-.004, z), .006) for s in (-1, 1)] if ngu else [ell((x+s*d, y, z), r_, r_*1.35, r_*.7) for s in (-1, 1)]
    YL = lambda P_, n: mix('#f0a828', '#fff0a0', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .9))
    def hat(x0, half=0):   # hạt vàng ngủ, có chấm; half = -1/1: một mảnh
        y = YR+.10; bd = ell((x0, y, ZN), .125, .098, .085) if not half else ell((x0, y-.015, ZN), .070, .082, .072)
        p = [(bd, YL), ([ell((x0+a, y+b, ZN+.070), .015, .015, .014) for a, b in (((-.07, .045), (.075, .035), (.0, .062)) if not half else ((.0, .045),))], '#e07818')]
        return p+([(mat_(x0, y-.005, ZN+.082, .042, ngu=True), EY), ([ell((x0+s*.078, y-.032, ZN+.066), .018, .012, .010) for s in (-1, 1)], '#f08a6c')] if not half else [([ell((x0, y-.01, ZN+.071), .011, .015, .008)], EY)])
    out.append(sculpt('hat', hat(XR[0]), .0098, tris_max=620, pivot=(XR[0], YR, ZN)))
    for k, x in ((1, -.30), (2, -.145)): out.append(sculpt(f'manh{k}', hat(x, -1 if k == 1 else 1), .0088, tris_max=360, pivot=(x, YR, ZN)))
    def tho(name, x, c0, c1, tay):   # người thợ (men) tròn trịa
        b = [(ell((x, YR+.135, ZN-.03), .105, .125, .085), lambda P_, n: mix(c0, c1, ss(n[:, 1]*.6+n[:, 2]*.35, -.4, .85))), (mat_(x, YR+.165, ZN+.048, .038), EY), ([cap((x-.022, YR+.122, ZN+.052), (x, YR+.112, ZN+.056), .006), cap((x, YR+.112, ZN+.056), (x+.022, YR+.122, ZN+.052), .006)], EY), ([ell((x+s*.072, YR+.130, ZN+.038), .018, .012, .010) for s in (-1, 1)], '#ff9a8c'), (lathe([(.0, .075), (.05, .06), (.085, .02), (.092, 0), (0, 0)], (x, YR+.225, ZN-.03)), '#f2b84c'), ([ell((x+s*.05, YR+.015, ZN-.01), .042, .02, .05) for s in (-1, 1)], '#4a7f9c')]
        return sculpt(name, b+tay, .0092, tris_max=1000, pivot=(x, YR, ZN))
    out.append(tho('tho1', XR[1], '#3f9c4c', '#c0f090', [(cap((-.09, YR+.13, ZN), (-.13, YR+.15, ZN+.05), .022), '#5cb85c')]))
    for k, (a, b) in enumerate((((-.135, .15), (-.215, .255)), ((-.135, .15), (-.24, .13)))):   # hai lưỡi kéo mở, bản lề ở tay
        out.append(sculpt(f'keo{k+1}', [(cap((a[0], YR+a[1], ZN+.07), (b[0], YR+b[1], ZN+.07), .016, .008), '#e4f2fa'), (ring((a[0]+.035, YR+a[1]+(.03 if k else -.03), ZN+.07), .024, .009, axis='z', n=12), '#e8604c')], .0072, tris_max=260, pivot=(a[0], YR+a[1], ZN+.07)))
    out.append(tho('tho2', XR[2], '#9a6ad4', '#f0dcff', [(cap((XR[2]-.055, YR+.115, ZN+.05), (XR[2]-.17, YR+.155, ZN+.075), .016, .020), '#f0c45c'), (lathe([(.02, 0), (.050, .05), (.040, .05), (0, .02)], (0, 0, 0)), '#f0c45c') if False else (ell((XR[2]-.185, YR+.160, ZN+.078), .034, .040, .034), '#f0826c')]))
    out.append(sculpt('la', [([tube([(.0, S*1.96, -.06), (dx*.5, S*1.96+h_*.6, -.06), (dx, S*1.96+h_, -.05)], .062, .012) for dx, h_ in ((-.30, .34), (.02, .46), (.32, .32))], lambda P_, n: mix('#3f9c58', '#b8e470', ss(P_[:, 1], S*1.95, S*2.35)))], .024, tris_max=460)); return out
@P('mayto', elev=8, azim=-4)
def f():   # đám mây khí cay có mặt tinh nghịch, gốc ở giữa
    s = .20; return sculpt('may', [(puff((0, 0, 0), s), MAYC), ([ell((x*.052, .012, .152), .015, .021, .010) for x in (-1, 1)]+[cap((x*.078, .058, .150), (x*.030, .044, .158), .0065) for x in (-1, 1)]+[cap((-.03, -.036, .155), (0, -.047, .158), .0065), cap((0, -.047, .158), (.03, -.036, .155), .0065)], '#4a3060'), ([ell((x*.092, -.022, .142), .020, .013, .010) for x in (-1, 1)], '#f08ac0')], .0088, tris_max=1100, pivot=(0, 0, 0))
@P('conmat', elev=6, azim=-4)
def f():   # con mắt to trên giá, có chuông báo và hai giọt nước mắt; tâm mắt y .92
    R, Y = .36, .92; LI_ = '#f6c8a4'
    def nh(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([R*np.sin(t)*np.cos(a), Y+R*np.sin(t)*np.sin(a), R*np.cos(t)], 1)
    def c(P_, n):
        q = np.degrees(np.arccos(np.clip(P_[:, 2]/R, -1, 1))); o = np.tile(hexrgb('#ffffff'), (len(P_), 1)); a = np.arctan2(P_[:, 1]-Y, P_[:, 0])
        o = np.where((q < 34)[:, None], mix('#3c80a6', '#7cd0e8', ss(np.sin(a*14), -.4, .8)), o); return np.where((q < 17)[:, None], hexrgb('#3a2838'), o)
    m = grid('m', nh, 28, sorted({0, .06, .090, .098, .185, .193, .28, .38, .5, .62, .75, .88, 1}), c, jitter=0, flip=False)
    out = [fuse('mat', [m, bi((-.075, Y+.095, R*.94), .042, '#ffffff', 10, 6), bi((.06, Y-.07, R*.955), .020, '#ffffff', 8, 5)])]
    out.append(sculpt('gia', [(lathe([(0, 0), (.22, 0), (.22, .04), (.08, .10), (.055, .30), (.07, .46), (.20, .57), (.17, .57), (0, .50)]), '#4a94b0'), (ring((0, .57, 0), .19, .022), '#f0c45c')], .0145, tris_max=900))
    def mi(name, lo):   # mí mắt: chỏm cầu ôm mắt
        def f_(u, v): a = u*2*math.pi; t = v*math.radians(62 if lo else 66); r_ = R*1.045; y = np.cos(t)*r_*(-1 if lo else 1); q = np.sin(t)*r_; return np.stack([q*np.cos(a), Y+y, q*np.sin(a)], 1)
        o = grid('l', f_, 26, 8, lambda P_, n: mix('#d8946c', '#ffdcc0', ss(np.abs(n[:, 1])*.5+n[:, 2]*.5, -.2, .9)), flip=not lo, jitter=0)
        t = math.radians(62 if lo else 66); e = [ring((0, Y+(-1 if lo else 1)*math.cos(t)*R*1.045, 0), math.sin(t)*R*1.05, .016, n=26)]; ls = [] if lo else [cap((R*1.0*math.sin(a), Y+R*.47, R*1.0*math.cos(a)), (R*1.22*math.sin(a), Y+R*.72, R*1.24*math.cos(a)), .015, .006) for a in np.radians((-52, -26, 0, 26, 52))]
        return fuse(name, [o, sculpt('x', [(e, '#e8a888'), (ls, '#5a3c48')] if ls else [(e, '#e8a888')], .0125, tris_max=620)], pivot=(0, Y, 0))
    out += [mi('mitren', False), mi('miduoi', True)]
    G = metal('#e0a848', '#fff0b4', '#a87440')
    out.append(sculpt('cot', [([cap((.44, .0, -.10), (.44, 1.52, -.10), .022), cap((.44, 1.52, -.10), (.14, 1.60, -.02), .022)], '#fffaf0')], .0125, tris_max=300))
    out.append(sculpt('chuong', [(lathe([(.03, 0), (.055, -.03), (.075, -.12), (.115, -.17), (.115, -.185), (0, -.17)], (.14, 1.585, -.02)), G), (ball((.14, 1.385, -.02), .028), '#e8604c')], .0088, tris_max=700, pivot=(.14, 1.595, -.02)))
    def giot(x, y, r_): return lathe(curve([(0, 1.9*r_), (.35*r_, 1.1*r_), (.9*r_, .2*r_), (.75*r_, -.65*r_), (0, -r_)], 4), (x, y, R*.98), n=18)
    for k, (x, r_) in enumerate(((-.11, .070), (.10, .082))): out.append(sculpt(f'le{k+1}', [(giot(x, Y-.17, r_), lambda P_, n: mix('#3c9cdc', '#d8f6ff', ss(n[:, 1]*.5+n[:, 2]*.4-n[:, 0]*.3, -.2, .95)))], .0085, tris_max=460, pivot=(x, Y-.17, R*.98)))
    return out
P.run()
