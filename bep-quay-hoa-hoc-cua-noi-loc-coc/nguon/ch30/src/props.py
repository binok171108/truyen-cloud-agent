import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch30/src/_raw/props')
SANG = lambda P_, n: mix('#cc6238', mix('#f49c56', '#ffecc0', ss(n[:, 1]*.6+n[:, 2]*.4, .55, 1.05)*.8), ss(n[:, 1]+n[:, 2]*.6, -.6, .4))
XIN = lambda P_, n: mix(mix('#7a5044', '#a06c54', ss(nz3(P_, 30, 3, 2), -.4, .7)), '#c89a7c', ss(n[:, 1]*.6+n[:, 2]*.4, .6, 1.1)*.5)
def blob(k, seed): return 1+.07*math.sin(3*k+seed)+.05*math.sin(5*k+seed*2.3)
# ── miếng đồng xỉn hình đĩa, có đốm sáng `sang` lớn dần khi được lau
def dia(name, R, y, col, h=.0, rim=True, wob=0, seed=1, nu=36):
    vs = [0, .3, .6, .86, .93, 1] if rim else [0, .5, .9, 1]
    def f(u, v):
        t = u*2*math.pi; q = 1+wob*(np.sin(3*t+seed)*.6+np.sin(5*t+seed*2)*.4); r = v*R*q; hh = np.where(v > .9, h, 0) if rim else np.where(v > .95, -.004, 0); return np.stack([r*np.cos(t), y+hh, r*np.sin(t)], 1)
    return grid(name, f, nu, vs, col, flip=True)
@P('mieng', elev=50)
def f():
    duoi = grid('duoi', lambda u, v: np.stack([np.where(v < .5, .15, .175)*np.cos(u*6.2832), np.where(v < .5, 0, .022), np.where(v < .5, .15, .175)*np.sin(u*6.2832)], 1), 36, [0, 1], lambda P_, n: np.tile(hexrgb('#4c3236'), (len(P_), 1)), flip=False)
    return [fuse('dia', [dia('d', .175, .012, XIN, h=.010), duoi]), dia('sang', .150, .0165, lambda P_, n: mix(mix('#ff9c50', '#ffc484', ss(-np.hypot(P_[:, 0], P_[:, 2]), -.13, -.02)), '#fff4d8', ss(np.sin(P_[:, 0]*30+P_[:, 2]*22), .82, .98)*.8), rim=False, wob=.05)]
@P('mxanh', elev=50)
def f():   # miếng quên tráng: đồng sáng đã lấm tấm xanh
    def xanh(P_, n): c = SANG(P_, n); q = ss(nz3(P_, 34, 9, 2), .12, .26); return mix(c, mix('#3fae9c', '#8fdcc4', ss(nz3(P_, 80, 4), -.3, .6)), q)
    duoi = grid('duoi', lambda u, v: np.stack([np.where(v < .5, .15, .175)*np.cos(u*6.2832), np.where(v < .5, 0, .022), np.where(v < .5, .15, .175)*np.sin(u*6.2832)], 1), 36, [0, 1], lambda P_, n: np.tile(hexrgb('#b8603c'), (len(P_), 1)))
    r = random.Random(4); d = [(ell((.13*math.sqrt(r.random())*math.cos(a), .014, .13*math.sqrt(r.random())*math.sin(a)), .016*r.uniform(.6, 1.2), .006, .014*r.uniform(.6, 1.2)), '#58c0a8') for a in np.linspace(0, 6.1, 12)]
    vs = np.linspace(0, 1, 14); f_ = lambda u, v: np.stack([v*.175*np.cos(u*6.2832), .012+np.where(v > .9, .010, 0), v*.175*np.sin(u*6.2832)], 1)
    return [fuse('dia', [grid('d', f_, 44, vs, xanh, flip=True), duoi]), sculpt('dom', d, .004, tris_max=500)]
def lo(col, nap, hat=None):   # lọ nhỏ giọt có màu nước rõ
    v = [(lathe(curve([(0, 0), (.044, .002), (.052, .03), (.050, .085), (.024, .118), (.020, .135)], 3)+[(0, .135)]), lambda P_, n: mix(mix(col, '#ffffff', ss(n[:, 0]*-.6+n[:, 2]*.6+n[:, 1]*.2, .72, .95)*.8), '#fff8ea', ss(P_[:, 1], .100, .106))), (cyl((0, .135, 0), (0, .155, 0), .024, .022), nap), (cap((0, .155, 0), (0, .185, 0), .014, .008), nap)]
    if hat: v.append(([box((.020*math.cos(a), .030+.012*(k % 3), .046), .008, .008, .008, .002, (20*k, 30, 10)) for k, a in enumerate(np.linspace(.2, 2.9, 5))], '#ffffff'))
    return sculpt('lo', v, .0036, tris_max=900)
@P('lo1')
def f(): return lo('#6cc0e8', '#3c80a6')
@P('lo2')
def f(): return lo('#c8cdf0', '#6a6cb0', True)
@P('lo3')
def f(): return lo('#ffd840', '#3c9c6c')
@P('lo4')
def f(): return lo('#ffb83c', '#d8643c', True)
@P('gie', elev=40)
def f():   # miếng giẻ tròn, xoay quanh tâm đĩa
    return sculpt('gie', [(ell((.062, .026, 0), .070, .020, .060), lambda P_, n: mix('#fffaf0', '#7cc0dc', ((np.floor(P_[:, 0]*36)+np.floor(P_[:, 2]*36)) % 2)*.7))], .005, tris_max=420, pivot=(0, 0, 0))
@P('khanlau')
def f():   # khăn bông gấp, tâm ở giữa, mặt lưng z- áp vào nồi
    return sculpt('khan', [(box((0, 0, 0), .085, .062, .020, .018), lambda P_, n: mix('#ffa08c', '#fffaf0', (np.abs(np.abs(P_[:, 1])-.030) < .012)*1.)), (box((0, 0, .020), .082, .010, .006, .005), '#3f86a4')], .0052, tris_max=700)
@P('chanh')
def f():   # nửa quả chanh, mặt cắt hướng z- có hạt muối
    vo = grid('vo', lambda u, v: np.stack([.058*np.sin(v*math.pi/2)*np.cos(u*6.2832), .058*np.sin(v*math.pi/2)*np.sin(u*6.2832), .056*np.cos(v*math.pi/2)], 1), 26, 8, lambda P_, n: mix('#f0b820', '#fff078', ss(n[:, 1]+nz3(P_, 60)*.3, -.6, .9)), flip=False)
    def m(P_, n): r = np.hypot(P_[:, 0], P_[:, 1])/.058; a = np.arctan2(P_[:, 1], P_[:, 0]); s = np.abs(np.sin(a*4)); return np.where((r > .86)[:, None], hexrgb('#fffbe0'), mix('#fffbe0', '#ffe04c', ss(s, .12, .3)))
    mat = grid('mat', lambda u, v: np.stack([v*.058*np.cos(u*6.2832), v*.058*np.sin(u*6.2832), 0*u], 1), 48, [0, .3, .6, .84, .88, 1], m, flip=False)
    r = random.Random(3); muoi = sculpt('muoi', [([box((.045*math.cos(k*2.4)*math.sqrt((k+1)/10), .045*math.sin(k*2.4)*math.sqrt((k+1)/10), -.004), .006, .006, .005, .001, (0, 0, k*31)) for k in range(9)], '#ffffff')], .0026, tris_max=260)
    return fuse('chanh', [vo, mat, muoi], (0, 0, 0))
@P('gao')
def f():   # gáo dừa đựng nước, gốc ở giữa gáo
    g = lathe([(0, -.055), (.045, -.050), (.078, -.020), (.086, .022), (.078, .024), (.068, -.014), (0, -.036)])
    return [sculpt('gao', [(g, lambda P_, n: mix('#7a4c3c', '#b87c54', ss(n[:, 1]*.6+n[:, 2]*.5+nz3(P_, 40)*.3, -.6, .9))), (cap((.080, .005, 0), (.27, .05, 0), .013, .011), '#e8b878')], .0052, tris_max=1100), grid('nuoc', lambda u, v: np.stack([v*.076*np.cos(u*6.2832), .012+0*u, v*.076*np.sin(u*6.2832)], 1), 22, 3, lambda P_, n: mix('#8cd4f0', '#e8fbff', ss(np.sin(P_[:, 0]*70+P_[:, 2]*40), .6, .95)), flip=True)]
@P('diachanh')
def f():   # đĩa chanh cắt sẵn và chén muối
    out = [(lathe([(0, 0), (.09, 0), (.165, .018), (.17, .027), (.09, .013), (0, .012)]), lambda P_, n: mix('#fffdf8', '#5fa4c8', ss(np.hypot(P_[:, 0], P_[:, 2]), .148, .156))), (lathe([(0, .012), (.035, .012), (.056, .050), (.050, .052), (.036, .034), (0, .034)], (.07, 0, .02)), '#e87a64'), (ell((.07, .042, .02), .043, .016, .043), '#ffffff')]
    for x, z, a in ((-.075, .045, 20), (-.09, -.04, -30), (.0, -.075, 60)): out += [(ell((x, .034, z), .036, .022, .030, (0, a, 0)), lambda P_, n: mix('#f4c42c', '#fff07c', ss(n[:, 1], -.4, .8))), (ell((x, .052, z), .030, .006, .024, (0, a, 0)), '#fffbd8')]
    return sculpt('dia', out, .0045, tris_max=2000)
@P('chauhung')
def f():   # chậu men hứng nước tráng
    ch = sculpt('chau', [(lathe([(0, 0), (.15, 0), (.235, .13), (.25, .135), (.24, .15), (.215, .135), (.14, .016), (0, .014)]), lambda P_, n: mix(mix('#4a9cb8', '#a4dcec', ss(n[:, 1]*.5+n[:, 2]*.6, 0, 1)), '#fffaf0', ss(P_[:, 1], .128, .134)))], .0085, tris_max=1300)
    return [ch, grid('nuoc', lambda u, v: np.stack([v*.205*np.cos(u*6.2832), .105+0*u, v*.205*np.sin(u*6.2832)], 1), 28, 4, lambda P_, n: mix('#d8c078', '#f6ecc0', ss(nz3(P_, 18, 2, 2), -.3, .6)), flip=True)]
@P('mambay', elev=20)
def f():   # mâm mới gò năm nay mà đã xỉn, dựng trên giá
    m = [grid('m', lambda u, v: np.stack([v*.215*np.cos(u*6.2832), v*.215*np.sin(u*6.2832), .014*np.where(v > .85, 1.6, np.where(abs(v-.5) < .06, 1.2, .6))], 1), 36, [0, .25, .43, .46, .54, .57, .84, .87, 1], XIN), grid('s', lambda u, v: np.stack([v*.215*np.cos(u*6.2832), v*.215*np.sin(u*6.2832), -.004+0*u], 1), 36, 2, XIN, flip=True), sculpt('v', [(ring((0, 0, .012), .215, .013, 'z', 30), '#5a3c3c')], .006, tris_max=500)]
    t = fuse('mam', m); setV(t, V(t) @ np.array([[1, 0, 0], [0, .966, .259], [0, -.259, .966]]).T + np.array([0, 0, .23]) if False else V(t)); return [t]
@P('chaubay', elev=24)
def f():   # chậu đồng của ông nội, sáng choang
    return sculpt('chau', [(lathe(curve([(0, 0), (.09, 0), (.15, .045), (.165, .10), (.150, .135), (.172, .150)], 3)+[(.155, .152), (.135, .13), (.145, .09), (.08, .02), (0, .016)]), SANG), ([ring((s*.176, .105, 0), .030, .008, 'z', 14) for s in (-1, 1)], '#ffd070')], .0065, tris_max=1500)
# ── mặt đồng khổng lồ: 61 hạt đồng xếp khít, 7 mảnh áo nâu, 7 bạn ô-xy, 7 cặp chanh muối, tấm nước
SP = .262; HEX = [(SP*(q+r/2), SP*r*.866) for q in range(-3, 4) for r in range(-3, 4) if abs(q+r) <= 3]; TAM = [(0, 0)]+[(.60*math.cos(math.radians(a)), .60*math.sin(math.radians(a))) for a in (30, 90, 150, 210, 270, 330)]
DS = lambda P_, n: mix('#d8683c', mix('#f69a54', '#fff0c8', ss(n[:, 1]*.8+n[:, 2]*-.5, .75, 1.05)), ss(n[:, 1], -.1, .6))
def mat2(c, s=1.0, tilt=0): return [(ell((c[0]+q*.026*s, c[1], c[2]), .011*s, .011*s, .013*s), '#43282c') for q in (-1, 1)]
@P('matto', elev=48, azim=-6)
def f():
    out = []; bs = []
    def hat_(x, z):
        def c(P_, n):
            d = np.hypot(P_[:, 0]-x, P_[:, 2]-z)/.133; h = np.hypot(P_[:, 0]-x+.045, P_[:, 2]-z+.050)/.046; return mix(mix('#ffdca0', '#ff9c54', ss(d, .15, .80)), '#cc5c34', ss(d, .80, 1.0))*(1-ss(-h, -1, -.55)[:, None]*.8)+hexrgb('#fff2d8')*ss(-h, -1, -.55)[:, None]*.8
        return grid('b', lambda u, v: np.stack([x+.133*np.cos(v*math.pi/2)*np.cos(u*6.2832), .03+.100*np.sin(v*math.pi/2), z+.133*np.cos(v*math.pi/2)*np.sin(u*6.2832)], 1), 16, [0, .22, .42, .6, .8, 1], c)
    bs = [hat_(x, z) for x, z in HEX]
    eyes = sculpt('eyes', [p for i, (x, z) in enumerate(HEX) if i % 2 == 0 for p in [(ell((x+q*.034, .120, z+.012), .014, .012, .019), '#43282c') for q in (-1, 1)]+[(ell((x, .118, z+.052), .019, .010, .007), '#8c3030')]], .006, tris_max=1100)
    khay = sculpt('khay', [(cyl((0, -.03, 0), (0, .05, 0), .985, n=48), '#d8683c'), (ring((0, .055, 0), .985, .045, n=48), '#ffc864')], .024, tris_max=1100)
    out.append(fuse('dong', bs+[khay, eyes]))
    for i, (x, z) in enumerate(TAM):   # mảnh áo nâu sáu cạnh bo tròn, thấy hạt đồng nâu và hạt ô-xy đỏ nắm tay nhau
        def f_(u, v, x=x, z=z, i=i):
            t = u*2*math.pi; k = np.cos(math.pi/6)/np.cos((t+math.pi/6*0) % (math.pi/3)-math.pi/6); R = .338*(k*.85+.15*.93); q = np.clip(v/.8, 0, 1); y = np.where(v <= .8, .160+.022*(1-q**4), .160-.030*(v-.8)/.2); return np.stack([x+R*q*np.cos(t), y, z+R*q*np.sin(t)], 1)
        nen = grid('n', f_, 36, [0, .25, .5, .7, .8, 1], lambda P_, n: mix('#6e4840', '#9c6a54', ss(nz3(P_, 9, 4, 2), -.4, .7)))
        dots_ = [(x+.115*math.cos(a), z+.115*math.sin(a), '#e8503c') for a in np.linspace(0, 2*math.pi, 4)[:-1]]+[(x+.215*math.cos(a+.5), z+.215*math.sin(a+.5), ('#e8503c', '#94604c')[k % 2]) for k, a in enumerate(np.linspace(0, 2*math.pi, 9)[:-1])]+[(x, z, '#94604c')]
        hat = [grid(f'h{k}', lambda u, v, a=a, b=b: np.stack([a+.046*np.cos(v*math.pi/2)*np.cos(u*6.2832), .172+.034*np.sin(v*math.pi/2), b+.046*np.cos(v*math.pi/2)*np.sin(u*6.2832)], 1), 8, 4, lambda P_, n, c=c: mix(c, '#ffe0d0', ss(n[:, 1]*.7-n[:, 2]*.5, .8, 1.1)*.6)) for k, (a, b, c) in enumerate(dots_)]
        out.append(fuse(f'ao{i+1}', [nen]+hat, pivot=(x, .130, z)))
    for i, (x, z) in enumerate(TAM):   # bạn ô-xy: hai quả bóng đỏ dính nhau, có mặt cười
        y = .62; red = lambda P_, n: mix('#d83c34', '#ff9484', ss(n[:, 1]*.7+n[:, 2]*-.4, .1, 1)); e = []
        for q in (-1, 1): X = x+q*.066; e += [(ball((X, y, z), .080), red)]+[(ell((X+k*.024, y+.074, z-.006), .0105, .008, .015), '#4c1c24') for k in (-1, 1)]+[(ell((X, y+.075, z+.030), .015, .006, .006), '#fff0e0')]
        out.append(sculpt(f'o{i+1}', e, .0085, tris_max=460, pivot=(x, y, z)))
    for i, (x, z) in enumerate(TAM):   # hạt chua vàng nắm tay hạt muối trắng; đáy ở y .21
        yb = .215; ch = lambda P_, n: mix('#f0b01c', '#fff27c', ss(n[:, 1]*.8+n[:, 2]*-.3, -.1, 1)); mu = lambda P_, n: mix('#c4d4ec', '#ffffff', ss(n[:, 1]*.9, -.1, .7)); e = [(ell((x-.075, yb+.072, z), .078, .070, .078), ch), (cap((x-.075, yb+.075, z-.06), (x-.075, yb+.080, z-.125), .040, .010), ch), (box((x+.082, yb+.066, z), .062, .064, .062, .018), mu), (cap((x-.02, yb+.05, z+.045), (x+.04, yb+.05, z+.045), .017), '#ffd84c')]
        for c, w in ((x-.075, 0), (x+.082, 0)): e += [(ell((c+k*.024, yb+(.142 if c < x else .131), z-.008), .0105, .008, .015), '#4a3440') for k in (-1, 1)]+[(ell((c, yb+(.140 if c < x else .131), z+.026), .015, .006, .006), '#e8604c')]
        out.append(sculpt(f'd{i+1}', e, .0085, tris_max=560, pivot=(x, yb, z)))
    out.append(fuse('nuoc', [grid('nc', lambda u, v: np.stack([np.sin((u-.5)*1.9)*(.80+.10*v), .40+.020*np.sin(v*17+u*6), -.93+1.80*v], 1), 16, 22, lambda P_, n: mix('#7cd0f4', '#f4feff', ss(np.sin(P_[:, 2]*15+np.sin(P_[:, 0]*8)*2), .5, .95)), wrap=False, flip=False)], pivot=(0, .40, -.93)))
    return out
@P('voi', elev=14, azim=-20)
def f():   # vòi nước to treo dưới xà: ống uốn ra trước, tay vặn đỏ quay mặt về phía bé; gốc ở đáy xà
    tb = lambda P_, n: mix('#2f6f8c', mix('#4a9cb8', '#d8f4fa', ss(n[:, 0]*-.5+n[:, 2]*.6, .5, 1)), ss(n[:, 1]+n[:, 2], -.8, .4))
    than = sculpt('than', [(tube([(0, .03, 0), (0, -.10, 0), (0, -.17, .05), (0, -.21, .12), (0, -.28, .15)], .050), tb), (cyl((0, -.34, .15), (0, -.28, .15), .060, .056), '#f0c45c'), (cyl((0, 0, 0), (0, .03, 0), .085), '#f0c45c'), (cap((0, -.09, .02), (0, -.09, .22), .028), '#f0c45c')], .010, tris_max=1000)
    Z = .25; tay = sculpt('tay', [([cap((-.14*math.cos(a), -.09-.14*math.sin(a), Z), (.14*math.cos(a), -.09+.14*math.sin(a), Z), .024) for a in (0, math.pi/2)]+[ball((.14*math.cos(a), -.09+.14*math.sin(a), Z), .038) for a in np.linspace(0, 2*math.pi, 5)[:-1]], '#e8503c'), (ell((0, -.09, Z+.02), .048, .048, .03), '#ffd85a')], .009, tris_max=800, pivot=(0, -.09, Z))
    cot = grid('cot', lambda u, v: np.stack([(.044+.014*v)*np.cos(u*6.2832), -.33-.22*v, .15+(.044+.014*v)*np.sin(u*6.2832)], 1), 14, 8, lambda P_, n: mix('#7cd0f4', '#f0fcff', ss(np.sin(P_[:, 0]*90+P_[:, 1]*20), .3, .9)), flip=False); set_pivot(cot, (0, -.33, .15))
    return [than, tay, cot]
# ── hình nhỏ cho Kính Mờ Bếp
def hang(x, r=.10): return (ell((x, .10, 0), r, r, r), DS)
@P('g_ao', elev=12, azim=0)
def f(): return sculpt('g', [hang(x) for x in (-.2, 0, .2)]+[(box((0, .235, 0), .31, .045, .10, .04), lambda P_, n: mix('#6a443c', '#a87458', ss(n[:, 1]+n[:, 2]*.3, -.2, 1)))]+[(ball((x, .29, .04), .045), '#e8503c') for x in (-.2, 0, .2)], .010, tris_max=2400)
@P('g_sang', elev=12, azim=0)
def f(): return sculpt('g', [hang(x) for x in (-.2, 0, .2)], .010, tris_max=1800)
@P('naichuoi')
def f():
    g = lambda P_, n: mix('#4a9840', '#b4e060', ss(n[:, 1]+n[:, 2]*.3, -.4, 1)); v = []
    for k, a in enumerate(np.linspace(-1.0, 1.0, 6)): v.append((tube([(a*.03, .13, 0), (a*.09, .10, .06), (a*.125, .05, .10), (a*.13, .022, .15)], .026), g))
    return sculpt('nai', v+[(cap((0, .12, -.01), (0, .19, -.03), .022), '#7a8c4a')], .0055, tris_max=1100)
P.run()
