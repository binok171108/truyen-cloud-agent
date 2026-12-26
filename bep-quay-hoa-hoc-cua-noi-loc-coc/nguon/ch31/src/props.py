import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch31/src/_raw/props')
# Vỏ chuối luôn tô VÀNG; lúc còn xanh thì chapter-script.js phủ sắc lục lên vật liệu (calls.mau) rồi bỏ dần: vàng hiện ra từ từ
VANG = lambda P_, n: mix('#eeb01c', '#ffe45a', ss(n[:, 1]*.5+n[:, 2]*.6+nz3(P_, 14, 2)*.15, -.5, .95))
def bez(p, t): return (1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]
def trai(p0, p1, p2, r, nu=9, nv=9, dom=0, name='q', seed=1):   # một trái chuối cong, đầu cuống và núm sẫm
    p = [np.array(q, float) for q in (p0, p1, p2)]; S = np.cross(p[1]-p[0], p[2]-p[0]); S = S/np.linalg.norm(S) if np.linalg.norm(S) > 1e-9 else np.array([1., 0, 0]); L = np.linalg.norm(p[2]-p[0])
    def f(u, v):
        t = v[:, None]; T = 2*(1-t)*(p[1]-p[0])+2*t*(p[2]-p[1]); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; N_ = np.cross(np.tile(S, (len(t), 1)), T); a = u*2*math.pi
        w = np.interp(v, [0, .10, .22, .5, .82, .93, .97, 1], [.36, .40, .84, 1.0, .88, .46, .30, .04])*r*(1+.05*np.cos(5*a)); return (1-t)**2*p[0]+2*t*(1-t)*p[1]+t*t*p[2]+N_*(np.cos(a)*w)[:, None]+S[None]*(np.sin(a)*w)[:, None]
    def c(P_, n):
        k = VANG(P_, n); d0, d2 = np.linalg.norm(P_-p[0], axis=1)/L, np.linalg.norm(P_-p[2], axis=1)/L; k = k*(1-.8*ss(-d0, -.16, -.04)[:, None])+hexrgb('#c0a43c')*.8*ss(-d0, -.16, -.04)[:, None]
        if dom: q = ss(nz3(P_, dom, seed, 2), .24, .36)*(d0 > .12); k = mix(k, '#8a5228', q*.85) if False else k*(1-q[:, None]*.85)+hexrgb('#8a5228')*q[:, None]*.85
        g = ss(-d2, -.055, -.02)[:, None]; return k*(1-g)+hexrgb('#5c4030')*g
    return grid(name, f, nu, nv, c, flip=False)
def nai_(s=1.0, n=(6, 4), r=.030, sp=62, nu=9, nv=9, dom=0, at=(0, 0, 0)):   # một nải: cuống ở trên, trái xoè ra phía trước
    out = []; A_ = np.array(at, float)
    for row, k in enumerate(n):
        for a in np.radians(np.linspace(-sp, sp, k)*(1 if row == 0 else .72)): u, w = math.sin(a), math.cos(a); q = lambda x, y, z: A_+np.array([x, y, z])*s; out.append(trai(q(u*.045, .185-.012*row, -.025+.03*row), q(u*.175, .205-.03*row, .11*w+.02*row), q(u*.195, .022+.012*row, .13*w+.05*row), r*s, nu, nv, dom, seed=row*7+k))
    out.append(sculpt('c', [(cap(A_+np.array([-.045, .185, -.03])*s, A_+np.array([.045, .185, -.03])*s, .024*s), '#d8b848'), (cap(A_+np.array([0, .19, -.03])*s, A_+np.array([0, .255, -.045])*s, .022*s, .026*s), '#b89a4c')], .008*s, tris_max=220)); return out
@P('nai', elev=20, azim=-8)
def f(): return [fuse('qua', nai_())]
@P('g_xanh', elev=20, azim=-8)
def f():
    q = fuse('qua', nai_()); c = q.data.color_attributes[0]; a = np.zeros(len(c.data)*4); c.data.foreach_get('color_srgb', a); a = a.reshape(-1, 4); a[:, :3] *= np.array([.44, .86, 1.2]); c.data.foreach_set('color_srgb', np.clip(a, 0, 1).ravel()); return [q]
@P('phan', elev=20, azim=-8)
def f(): return [fuse('qua', nai_(1.0, (3,), .031, 30, 10, 10))]
@P('chin', elev=20, azim=-8)
def f(): return [fuse('qua', [trai((-.105, .115, 0), (0, -.045, .02), (.115, .10, 0), .031, 18, 42, 85)])]
@P('chen')
def f():   # chén nước nghệ
    b = sculpt('chen', [(lathe(curve([(0, 0), (.04, 0), (.078, .045), (.085, .075), (.078, .076)], 3)+[(.066, .045), (0, .03)]), lambda P_, n: mix('#fffaf0', '#4a9cc4', (np.abs(P_[:, 1]-.05) < .008)*1.))], .005, tris_max=900)
    return [b, grid('nuoc', lambda u, v: np.stack([v*.074*np.cos(u*6.2832), .061+0*u, v*.074*np.sin(u*6.2832)], 1), 24, 3, lambda P_, n: mix('#f09a10', '#ffc83c', ss(nz3(P_, 30), -.3, .5)), flip=True)]
@P('co')
def f():   # chổi quét, đầu chổi ở gốc, cán chỉa lên phía trước
    d = np.array([.28, .80, .55]); d = d/np.linalg.norm(d); q = lambda t: tuple(d*t)
    return sculpt('co', [(cap(q(.0), q(.05), .024, .020), '#ffb020'), (cap(q(.05), q(.075), .021, .017), '#c8d4e0'), (cap(q(.075), q(.24), .011, .015), '#3c80a6'), (ball(q(.25), .016), '#f0785c')], .0045, tris_max=700)
# ── túi giấy: tấm giấy nhàu, trong sẫm hơn ngoài
def giay(c0='#cf9a5c', c1='#f2cb8e', f=9): return lambda P_, n: mix(c0, c1, ss(nz3(P_, f, 5, 2)+n[:, 1]*.3+n[:, 2]*.25, -.55, .75))
def tam(name, a, b, c, d, nu, nv, col, amp=.0, f=5, zig=0, flip=False, off=0):   # tấm bốn góc a→b (dưới) d→c (trên), nhàu nhẹ, mép trên răng cưa
    a, b, c, d = (np.array(q, float) for q in (a, b, c, d)); nn = np.cross(b-a, d-a); nn /= np.linalg.norm(nn); up = (d-a)/np.linalg.norm(d-a)
    def g(u, v):
        p = (1-v)[:, None]*((1-u)[:, None]*a+u[:, None]*b)+v[:, None]*((1-u)[:, None]*d+u[:, None]*c); w = np.sin(np.pi*u)*np.sin(np.pi*np.clip(v, 0, 1)) if not zig else np.sin(np.pi*u)*v
        p = p+nn*(nz3(p, f, 3, 2)*amp*w)[:, None]
        if zig: p = p+up*(zig*(np.abs(((u*13) % 1)-.5)*2-.5)*(v > .99))[:, None]
        return p-nn*off
    return grid(name, g, nu, nv, col, flip=flip, wrap=False)
def hai(name, *a, **k): c2 = k.pop('trong'); o_ = k.pop('off', .0022); col = k.pop('col'); return [tam(name, *a, col=col, **k), tam(name+'i', *a, col=c2, flip=True, off=o_, **k)]
TR = giay('#8e5a34', '#b98048')
@P('tuigiay', elev=22, azim=-12)
def f():   # túi nhỏ: thân, miệng (mở), gấp (đã gấp mép)
    w, d, h, m = .155, .085, .27, .10; G = giay(f=22); K = dict(nu=9, nv=6, amp=.006, f=16); X = [(-w, d), (w, d), (w, -d), (-w, -d)]; than, mieng = [], []
    for i in range(4):
        (x0, z0), (x1, z1) = X[i], X[(i+1) % 4]; than += hai(f't{i}', (x0, 0, z0), (x1, 0, z1), (x1, h, z1), (x0, h, z0), col=G, trong=TR, **K)
        mieng += hai(f'm{i}', (x0, h, z0), (x1, h, z1), (x1*1.05, h+m, z1*1.12), (x0*1.05, h+m, z0*1.12), col=G, trong=TR, nu=27, nv=3, amp=.004, f=16, zig=.012 if i % 2 == 0 else 0)
    than.append(tam('day', (-w, .006, d), (w, .006, d), (w, .006, -d), (-w, .006, -d), 2, 2, TR)); tem = grid('tem', lambda u, v: np.stack([.056*v*np.cos(u*6.2832), .14+.056*v*np.sin(u*6.2832), d+.009+0*u], 1), 26, [0, .8, .86, 1], lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 1]-.14) > .047)[:, None], hexrgb('#4a9cb4'), hexrgb('#fffaf0')))
    qua = trai((-.026, .165, d+.013), (-.012, .112, d+.013), (.032, .125, d+.013), .010, 6, 8); than += [tem, qua]
    gap = sculpt('gap', [(box((0, h+.016, 0), w*1.01, .022, d*.98, .02), G), (box((0, h+.012, d*.92), w*1.03, .030, .012, .008, (6, 0, 0)), '#f6d49c')], .0085, tris_max=700)
    return [fuse('than', than), fuse('mieng', mieng, pivot=(0, h, 0)), gap]
@P('dongho', elev=8, azim=0)
def f():   # bánh xe ngày và đêm: nửa trời xanh có mặt trời, nửa trời đêm có trăng; hộp gỗ che nửa dưới
    R, y = .150, .165
    def mau(P_, n):
        x, q = P_[:, 0], P_[:, 1]-y; day = q > 0; c = np.where(day[:, None], hexrgb('#8fd8f6'), hexrgb('#3a4a94')); c = np.where((np.hypot(x, q) > R*.92)[:, None], hexrgb('#f0c45c'), c); return c
    dia = grid('d', lambda u, v: np.stack([v*R*np.cos(u*6.2832), y+v*R*np.sin(u*6.2832), 0*u], 1), sorted(set(np.round(np.linspace(0, 1, 40, endpoint=False), 4)) | {.0005, .9995, .4995, .5005}-{0, .5}), [0, .5, .9, .94, 1], mau)
    tia = [cap((.066*math.cos(a), y+.075+.066*math.sin(a)*.98, .006), (.050*math.cos(a), y+.075+.050*math.sin(a), .006), .005) for a in np.linspace(0, 6.28, 9)[:-1]]
    vat = sculpt('v', [(ell((0, y+.075, .004), .040, .040, .010), '#ffc820'), (tia, '#ffa820'), (ell((.01, y-.075, .004), .036, .036, .009), '#fff4cc'), (ell((.026, y-.066, .010), .028, .030, .008), '#3a4a94'), ([ell((qx, y-qy, .004), .007, .007, .004) for qx, qy in ((-.07, .05), (.075, .055), (-.045, .10), (.07, .10))], '#fff0a0')], .0036, tris_max=900)
    hop_ = sculpt('hop', [(box((0, .072, .034), .185, .072, .014, .012), wood('#d8a468', '#a87848')), (box((0, .072, -.034), .185, .072, .010, .012), '#a87848'), (box((0, .010, 0), .20, .010, .06, .008), '#3c80a6'), (box((0, .148, .036), .19, .010, .018, .006), '#4a94b0')], .0068, tris_max=800)
    return [fuse('dia', [dia, vat], pivot=(0, y, 0)), hop_]
# ── túi giấy khổng lồ mở hông như cái lều
TW, TD, TH = 1.15, .475, 1.42
@P('tuito', elev=10, azim=-6)
def f():
    Go, Gi = giay('#d09a5a', '#f6d298', 3.2), giay('#8a5a3c', '#b07c50', 3.0); w, d, h = TW, TD, TH; K = dict(amp=.05, f=2.6)
    than = [tam('lung', (-w, 0, -d), (w, 0, -d), (w, h, -d), (-w, h, -d), 14, 9, Gi, **K)]
    for s in (-1, 1): than += [tam('hi', (s*w, 0, d*s), (s*w, 0, -d*s), (s*w, h, -d*s), (s*w, h, d*s), 7, 9, Go, **K), tam('ho', (s*w, 0, d*s), (s*w, 0, -d*s), (s*w, h, -d*s), (s*w, h, d*s), 7, 9, Gi, flip=True, off=.012, **K)]
    than.append(tam('san', (-w, .012, d), (w, .012, d), (w, .012, -d), (-w, .012, -d), 8, 5, giay('#a8744a', '#cf9a62', 3)))
    # mặt trước: khung giấy quanh một ô mở tròn góc
    us = [k/56 for k in range(56)]; cx, cy, ox, oy = 0, .70, .98, .56
    def khung(z, k0=1.0):
        def g(u, v):
            a = u*2*math.pi; c, s = np.cos(a), np.sin(a); e = .42; ix, iy = cx+ox*k0*np.sign(c)*np.abs(c)**e, cy+oy*k0*np.sign(s)*np.abs(s)**e
            m = np.maximum(np.abs(c)/w, np.abs(s)/np.where(s > 0, h-cy, cy)); X, Y_ = c/m, cy+s/m; X, Y_ = np.where(np.abs(X) > w*.985, np.sign(X)*w, X), Y_
            x, y = ix+(X-ix)*v, iy+(Y_-iy)*v; q = np.stack([x, y, 0*x], 1); return np.stack([x, y, z+nz3(q, 2.6, 3, 2)*.045*np.sin(np.pi*v)], 1)
        return g
    ov = [((cx+ox*np.sign(math.cos(a))*abs(math.cos(a))**.42), cy+oy*np.sign(math.sin(a))*abs(math.sin(a))**.42, d+.004) for a in np.linspace(0, 2*math.pi, 57)[:-1]]
    vien = grid('vien', lambda u, v: np.array([(ov[int(round(q*56)) % 56][0]+.022*math.cos(b*6.2832)*np.sign(ov[int(round(q*56)) % 56][0]), ov[int(round(q*56)) % 56][1]+.022*math.cos(b*6.2832)*(1 if ov[int(round(q*56)) % 56][1] > cy else -1), d+.022*math.sin(b*6.2832)) for q, b in zip(u, v)]), 56, 6, '#ffe8bc')
    than += [grid('kh', khung(d), us, 5, Go), grid('khi_', khung(d-.012), us, 5, Gi, flip=True), vien]
    f1, f2 = (-w, h, d), (w, h, d); b1, b2 = (-w, h, -d), (w, h, -d); m = .60; Z = dict(nu=53, nv=4, amp=.03, f=2.6, zig=.045, off=.012)
    return [fuse('than', than), fuse('mepT', hai('mt', f1, f2, (w, h+m, d), (-w, h+m, d), col=Go, trong=Gi, **Z), pivot=(0, h, d)), fuse('mepS', hai('ms', b2, b1, (-w, h+m, -d), (w, h+m, -d), col=Go, trong=Gi, **Z), pivot=(0, h, -d))]
def mat(c, s=1.0, moi='#7a3c30'):   # mắt cười, má hồng, vẽ trước mặt trái chuối
    x, y, z = c; return [(ell((x+q*.040*s, y, z), .013*s, .018*s, .010*s), '#3c2830') for q in (-1, 1)]+[(ell((x+q*.040*s+.004*s, y+.006*s, z+.009*s), .004*s, .005*s, .003*s), '#ffffff') for q in (-1, 1)]+[(tube([(x-.020*s, y-.026*s, z), (x-.010*s, y-.035*s, z+.002), (x+.010*s, y-.035*s, z+.002), (x+.020*s, y-.026*s, z)], .005*s), moi)]+[(ell((x+q*.066*s, y-.024*s, z-.004*s), .013*s, .009*s, .006*s), '#ff9c84') for q in (-1, 1)]
@P('naito', elev=12, azim=0)
def f():   # nải chuối khổng lồ trong túi, năm trái, ba trái có mặt
    s = 3.55; q = []; m = []
    for k, a in enumerate(np.radians([-58, -29, 0, 29, 58])):
        u, w = math.sin(a), math.cos(a); p = [np.array(v)*s for v in ((u*.045, .185, -.03), (u*.185, .215, .09*w), (u*.185, .018, .095*w))]; q.append(trai(*p, .036*s, 12, 14, name=f'q{k}'))
        if k in (0, 2, 4): c = bez(p, .58); m += mat((c[0], c[1], c[2]+.036*s*1.0), 1.25)
    q.append(sculpt('c', [(cap(np.array([-.05, .185, -.03])*s, np.array([.05, .185, -.03])*s, .026*s), '#d8b848'), (cap(np.array([0, .19, -.03])*s, np.array([0, .245, -.04])*s, .022*s, .026*s), '#b89a4c')], .026, tris_max=300))
    return [fuse('qua', q), sculpt('mat', m, .0055, tris_max=900)]
@P('chinto', elev=12, azim=0)
def f():   # trái chín đốm nâu
    p = [np.array(v, float) for v in ((-.10, .90, -.02), (.24, .56, .02), (-.02, .05, .02))]; c = bez(p, .52)
    return [fuse('qua', [trai(*p, .135, 24, 46, 14, seed=5)]), sculpt('mat', mat((c[0], c[1]+.02, c[2]+.132), 1.3), .0055, tris_max=420)]
@P('khi', elev=8, azim=0)
def f():   # 14 đốm khí báo chín, có đôi cánh nhỏ (hình tượng trưng)
    out = []
    for k in range(14):
        r = .058; than = grid('b', lambda u, v: np.stack([r*np.sin(v*math.pi)*np.cos(u*6.2832), r*np.cos(v*math.pi), r*np.sin(v*math.pi)*np.sin(u*6.2832)], 1), 14, 9, lambda P_, n: mix('#ffc820', '#fff29a', ss(P_[:, 1]*9+P_[:, 2]*9, -.4, .9)), flip=False)
        canh = sculpt('c', [([ell((q*.078, .024, -.010), .044, .026, .012, (0, 0, q*28)) for q in (-1, 1)], '#ffffff')], .006, tris_max=120)
        mat_ = sculpt('m', [([ell((q*.020, .010, .0545), .0075, .0105, .005) for q in (-1, 1)], '#4c3430'), (tube([(-.013, -.013, .0565), (0, -.020, .0565), (.013, -.013, .0565)], .0036), '#c8503c')], .0021, tris_max=170, ao=0)
        out.append(fuse(f'k{k}', [than, canh, mat_], (0, 0, 0)))
    return out
# ── trái chuối cắt dọc, nằm võng xuống; mặt cắt quay ra trước
CP = [np.array(q, float) for q in ((-.86, .34, 0), (0, -.62, 0), (.86, .34, 0))]; RB = .29
def khung_(t): p = (1-t)[:, None]**2*CP[0]+2*(t*(1-t))[:, None]*CP[1]+(t*t)[:, None]*CP[2]; T = 2*(1-t)[:, None]*(CP[1]-CP[0])+2*t[:, None]*(CP[2]-CP[1]); T /= np.linalg.norm(T, axis=1)[:, None]; return p, np.stack([-T[:, 1], T[:, 0], 0*t], 1), np.interp(t, [0, .05, .13, .5, .88, .95, 1], [.12, .20, .80, 1, .82, .34, .10])*RB
@P('catdoc', elev=6, azim=0)
def f():
    def lung(u, v): p, N_, r = khung_(v); a = math.pi+u*math.pi; return p+N_*(r*np.cos(a))[:, None]+np.array([0, 0, 1.])*(r*.62*np.sin(a))[:, None]
    def mat_(k0, z):
        def g(u, v): p, N_, r = khung_(v if k0 == 1 else .055+v*.89); return p+N_*(r*k0*(2*u-1))[:, None]+np.array([0, 0, z])
        return g
    vo = lambda P_, n: VANG(P_, np.stack([n[:, 0], .4+0*n[:, 0], .7+0*n[:, 0]], 1))
    vo_ = [grid('l', lung, 12, 26, vo, wrap=False, flip=True), grid('m', mat_(1, 0), 14, 26, vo, wrap=False)]
    def ruot(P_, n): return mix('#fff8dc', '#f8e2a4', ss(nz3(P_, 7, 4, 2), -.2, .7))
    out = [fuse('vo', vo_), grid('ruot', mat_(.84, .008), 16, 30, ruot, wrap=False)]
    HT = [(-.20, .055), (-.12, -.062), (-.04, .058), (.04, -.058), (.12, .062), (.20, -.055)]
    for i, t in enumerate((.225, .5, .775)):
        p, N_, r = khung_(np.array([t])); p, N_ = p[0], N_[0]; T = np.array([N_[1], -N_[0], 0]); q = lambda a, b, z=.045: tuple(p+T*a+N_*b*(1 if i == 1 else .86)+np.array([0, 0, z]))
        out.append(sculpt(f'b{i}', [([cap(q(*a, .040), q(*b, .040), .020) for a, b in zip(HT[:-1], HT[1:])], '#7c9cd0'), ([ell(q(*a), .056, .056, .040) for a in HT], lambda P_, n: mix('#b8c8ea', '#ffffff', ss(n[:, 1]*.5+n[:, 2]*.6, .1, .9)))], .0085, tris_max=900, pivot=q(0, 0)))
        r_ = random.Random(i+3); ng = [((a[0]*1.12+r_.uniform(-.012, .012)), a[1]*1.42) for a in HT]
        out.append(sculpt(f'n{i}', [([box(q(*a, .05), .036, .036, .026, .015, (0, 0, r_.uniform(-30, 30))) for a in ng], lambda P_, n: mix('#f08c1c', '#ffd468', ss(n[:, 1]*.6+n[:, 2]*.5, 0, .9))), ([ell((q(*a, .078)[0]-.012, q(*a, .078)[1]+.012, .078), .008, .008, .004) for a in ng], '#ffffff')], .0062, tris_max=1000, pivot=q(0, 0)))
    out.append(sculpt('dau', [(ell(tuple(CP[2]+np.array([-.012, -.010, 0])), .040, .034, .030, (0, 0, 40)), '#5c4030'), (cap(tuple(CP[0]), tuple(CP[0]+np.array([-.045, .10, 0])), .040, .046), '#a88a3c')], .010, tris_max=260)); return out
# ── rổ có nhãn chữ, trái cây
def chu(s, size, col, c, tilt=0):   # chữ nổi nhẹ, mặt trước nhìn +z
    bpy.ops.object.select_all(action='DESELECT'); bpy.ops.object.text_add(); o = bpy.context.object; o.data.body = s; o.data.font = bpy.data.fonts.load('/home/user/book/tools/blender/fonts/Baloo2-Bold.ttf', check_existing=True); o.data.size = size; o.data.align_x = 'CENTER'; o.data.align_y = 'CENTER'; o.data.resolution_u = 2
    bpy.ops.object.convert(target='MESH'); o = bpy.context.object; v = V(o); a = math.radians(tilt); y, z = v[:, 1]*math.cos(a), v[:, 1]*math.sin(a); setV(o, KB(np.stack([c[0]+v[:, 0], c[1]+y, c[2]+z], 1))); o.data.materials.clear(); paint(o, solid(col), ao=0, jitter=0); vmat(o, 'chu'); return o
def weave(P_, n): return mix('#b87c40', '#f0c484', ss(np.sin(P_[:, 1]*150)*np.sin(np.arctan2(P_[:, 2], P_[:, 0])*20), -.2, .5))
def ro(s, c, e):   # rổ, sau lưng có bảng chữ đứng trên hai que
    r, h = .185, .115; b = sculpt('ro', [(lathe([(0, 0), (r*.78, 0), (r, h*.85), (r*1.07, h), (r*.93, h), (r*.82, h*.4), (0, h*.30)]), weave), (ring((0, h, 0), r*1.02, .011), e)], .0066, tris_max=1500)
    t = sculpt('bang', [(box((0, .275, -.175), .185, .056, .009, .012), c), ([cap((q*.12, .02, -.186), (q*.12, .24, -.186), .008) for q in (-1, 1)], e)], .006, tris_max=420); return [fuse('ro', [b, t, chu(s, .088, '#fffaf0', (0, .272, -.164))])]
@P('ro1', elev=16, azim=0)
def f(): return ro('Chín tiếp', '#3f9a5c', '#2f7c48')
@P('ro2', elev=16, azim=0)
def f(): return ro('Chín sẵn', '#e07a34', '#b85a24')
LA = '#4f9c48'
@P('buc')
def f(): return sculpt('buc', [(box((0, .100, 0), .74, .100, .17, .014), '#4a94b0'), (box((0, .190, 0), .76, .012, .185, .008), wood('#f0cfa0', '#d0a068'))], .016, tris_max=500)
@P('cachua')
def f(): return sculpt('q', [(ell((0, .050, 0), .058, .050, .058), lambda P_, n: mix('#d83c30', '#ff8c6c', ss(n[:, 1]*.5+n[:, 2]*.4, 0, 1))), ([ell((.026*math.cos(a), .099, .026*math.sin(a)), .022, .005, .009, (0, -math.degrees(a), 0)) for a in np.linspace(0, 5.03, 5)], LA), (cap((0, .098, 0), (0, .116, 0), .006), '#7c9a48')], .0045, tris_max=700)
@P('bo')
def f(): return sculpt('q', [([ell((0, .050, 0), .054, .050, .052), ell((0, .098, 0), .032, .044, .032)], lambda P_, n: mix(mix('#2f6c3c', '#7cb84c', ss(n[:, 1]*.4+n[:, 2]*.6, -.1, .9)), '#a8d068', ss(nz3(P_, 90, 2), .35, .5)*.5)), (cap((0, .138, 0), (.006, .156, 0), .007), '#8a6a44')], .0045, tris_max=700)
@P('xoai')
def f(): return sculpt('q', [([ell((-.006, .050, 0), .070, .050, .048), ell((.044, .056, 0), .034, .036, .034)], lambda P_, n: mix(mix('#6fae44', '#ffcf40', ss(P_[:, 0]+nz3(P_, 14)*.02, -.055, .035)), '#fff0a0', ss(n[:, 1]*.6+n[:, 2]*.4, .6, 1.05)*.6)), (cap((.072, .070, 0), (.086, .080, 0), .006), '#8a6a44')], .0045, tris_max=700)
@P('cam')
def f(): return sculpt('q', [(ball((0, .056, 0), .056), lambda P_, n: mix('#ec7414', '#ffb850', ss(n[:, 1]*.5+n[:, 2]*.5+nz3(P_, 90)*.12, -.2, 1))), (ell((.026, .112, .004), .032, .005, .015, (0, 20, 14)), LA), (cap((0, .108, 0), (0, .120, 0), .005), '#7c9a48')], .0045, tris_max=650)
@P('nho')
def f():
    g = [(x*.030+(j % 2)*.012, .104-j*.028, z*.026) for j, w in enumerate((2, 2, 1, 0)) for x in range(-w+(w > 1)*0, w+1) for z in (-1, 0, 1) if abs(x)+abs(z) <= w+.5]; return sculpt('q', [([ell((x, y, z), .021, .021, .021) for x, y, z in g], lambda P_, n: mix('#6c3c98', '#c89af0', ss(n[:, 1]*.5+n[:, 2]*.5, 0, 1))), (cap((0, .118, 0), (.004, .150, 0), .006), '#8a7a44'), (ell((.030, .134, .010), .036, .005, .026, (0, 0, 12)), LA)], .0046, tris_max=1300)
@P('dau')
def f(): return sculpt('q', [([ell((0, .070, 0), .046, .034, .044), ell((0, .042, 0), .030, .042, .029)], lambda P_, n: mix(mix('#d82c40', '#ff7c78', ss(n[:, 1]*.4+n[:, 2]*.5, 0, 1)), '#ffe48c', ss(nz3(P_, 105, 3), .42, .5))), ([ell((.030*math.cos(a), .102, .030*math.sin(a)), .024, .006, .011, (0, -math.degrees(a), -8)) for a in np.linspace(0, 5.03, 5)], LA), (cap((0, .102, 0), (0, .122, 0), .006), '#7c9a48')], .0042, tris_max=750)
@P('dia', elev=30)
def f():   # đĩa chuối chín cắt lát
    b = [(lathe([(0, 0), (.10, 0), (.19, .020), (.195, .030), (.10, .015), (0, .013)]), lambda P_, n: mix('#fffdf8', '#5fa4c8', ss(np.hypot(P_[:, 0], P_[:, 2]), .172, .180)))]; r = random.Random(2)
    for k in range(11): a = k*2.399; q = .038*math.sqrt(k)*1.05; c = (q*math.cos(a), .026+.012*(k % 2), q*math.sin(a)*.9); t = (r.uniform(-16, 16), 0, r.uniform(-16, 16)); b += [(ell(c, .034, .012, .034, t), '#fff2c0'), (ell((c[0], c[1]+.009, c[2]), .012, .004, .012, t), '#e8c878')]
    return sculpt('dia', b, .0046, tris_max=2400)
P.run()
