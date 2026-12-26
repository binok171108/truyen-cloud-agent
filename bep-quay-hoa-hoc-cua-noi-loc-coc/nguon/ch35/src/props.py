import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch35/src/_raw/props')
DO, CAM, XANH, KEM = '#e8402c', '#f58a3c', '#3c80a6', '#fffaf0'
RED = lambda P_, n: mix('#c8281c', '#ff6e50', ss(n[:, 1]*.5+n[:, 2]*.4-n[:, 0]*.2, -.4, .9))
GOLD = metal('#f0b43c', '#fff0b0', '#c0803c')
def child(p, c): bpy.context.view_layer.update(); c.parent = p; c.matrix_parent_inverse = p.matrix_world.inverted(); return c
def mat_(c, r, col='#43283a', k=1.0):   # hai mắt, miệng cười, má: danh sách phần để ghép vào sculpt. c = tâm mặt trước
    x, y, z = c; return [([ell((x+s*r*.36, y+r*.08, z), r*.10*k, r*.14*k, r*.05) for s in (-1, 1)], col), ([ell((x+s*r*.33, y+r*.14, z+r*.045), r*.035*k, r*.045*k, r*.02) for s in (-1, 1)], '#ffffff'), (tube([(x-r*.15, y-r*.16, z), (x, y-r*.25, z+r*.02), (x+r*.15, y-r*.16, z)], r*.035), col)]
def bi(c, r, col, us=9, vs=6, k=(1, 1, 1)):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*k[0]*np.sin(t)*np.cos(a), c[1]-r*k[1]*np.cos(t), c[2]+r*k[2]*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
def matg(c, r, col='#43283a', k=1.0, ma=None):   # mặt sắc nét bằng mảnh riêng: mắt, đốm sáng, miệng cười, má
    x, y, z = c; o = [bi((x+s*r*.36, y+r*.08, z), r*.13*k, col, 10, 7, (1, 1.35, .55)) for s in (-1, 1)]+[bi((x+s*r*.36-r*.04, y+r*.15, z+r*.062), r*.045*k, '#ffffff', 6, 5, (1, 1.2, .6)) for s in (-1, 1)]
    q = [(x+r*.17*t, y-r*.14-r*.10*(1-t*t), z+r*.03) for t in (-1, -.6, -.2, .2, .6, 1)]
    for a, b in zip(q[:-1], q[1:]): o.append(bi(((a[0]+b[0])/2, (a[1]+b[1])/2, a[2]), r*.045, col, 6, 5, (1.35, .9, .7)))
    return o+([bi((x+s*r*.66, y-r*.12, z-r*.10), r*.13, ma, 8, 5, (1.2, .8, .4)) for s in (-1, 1)] if ma else [])
def ot(c, L, r, rot=0, a=0):   # quả ớt nằm / đứng: prims đỏ, prims cuống
    x, y, z = c; t = math.radians(rot); d = (math.cos(t), math.sin(t)); q = [(x+d[0]*L*k-d[1]*L*.10*k*k, y+d[1]*L*k+d[0]*L*.10*k*k, z) for k in (0, .33, .66, 1)]
    return [([cap(q[0], q[1], r, r*.92), cap(q[1], q[2], r*.92, r*.62), cap(q[2], q[3], r*.62, r*.15)], RED), ([ell((x-d[0]*r*.6, y-d[1]*r*.6, z), r*.8, r*.8, r*.8), cap((x-d[0]*r, y-d[1]*r, z), (x-d[0]*r*2.6, y-d[1]*r*2.2, z), r*.26)], '#5cac48')]
def lat(name, segs, us=28, c=(0, 0, 0), pivot=None):
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out, pivot)
LUA = [(0, -.085), (.045, -.078), (.076, -.040), (.078, .005), (.060, .045), (.034, .085), (.014, .125), (0, .150)]
def ngonlua(k, c=(0, 0, 0)):   # hình ngọn lửa dẹt cho ổ khoá và chìa khoá
    q = [(0, -.5), (.24, -.42), (.36, -.18), (.30, .06), (.20, .16), (.16, .02), (.10, .30), (-.02, .56), (-.06, .30), (-.20, .10), (-.32, -.08), (-.30, -.34), (-.18, -.46)]; return [(a*k, b*k) for a, b in q]
# ══ a · phố đèn lồng
@P('chuongxe', elev=6, azim=0)
def f():   # chuông đồng treo ở xe: gốc ở móc treo; cả chuông lắc quanh móc, quả lắc nằm gọn trong lòng chuông
    b = sculpt('bell', [(ring((0, -.018, 0), .016, .0055, axis='z'), GOLD), (lathe(curve([(0, -.030), (.026, -.034), (.046, -.062), (.054, -.105), (.066, -.140), (.080, -.158), (.074, -.163), (.058, -.146), (.040, -.10), (0, -.06)], 3)), GOLD), (ring((0, -.128, 0), .063, .0045), DO)], .0044, tris_max=1500, pivot=(0, 0, 0))
    q = sculpt('lac', [(cap((0, -.08, 0), (0, -.165, 0), .005), '#a8743c'), (ball((0, -.172, 0), .016), '#a8743c'), (cap((0, -.185, 0), (0, -.235, 0), .008, .013), DO)], .0044, tris_max=300, pivot=(0, -.08, 0)); return [child(b, q) and b, q]
@P('hu', elev=14)
def f():   # hũ sa tế có nắp và nhãn quả ớt
    t = [(lathe(curve([(0, 0), (.070, 0), (.092, .03), (.094, .10), (.074, .145), (.070, .160), (.060, .160), (.060, .13), (0, .13)], 3)), '#d84a34'), (cyl((0, .128, 0), (0, .142, 0), .060), '#a8281c'), (box((0, .078, .088), .052, .038, .008, .008), KEM)]
    return [sculpt('hu', t+ot((-.026, .070, .099), .058, .013, 18), .0052, tris_max=1900), sculpt('nap', [(cyl((0, .158, 0), (0, .180, 0), .080, .076), '#fff0d0'), (ball((0, .194, 0), .018), CAM)], .0062, tris_max=500, pivot=(0, .158, 0))]
@P('thia', elev=40)
def f():   # thìa có sa tế: gốc ở cán
    return [sculpt('thia', [(cap((0, 0, 0), (.15, 0, 0), .009), '#c8925c'), (ell((.185, -.004, 0), .042, .015, .030), '#c8925c')], .0045, tris_max=500), sculpt('sate', [(ell((.187, .010, 0), .032, .014, .022), DO), ([ball((.175, .022, .006), .005), ball((.195, .023, -.006), .005)], '#ffe08a')], .004, tris_max=350)]
SOIMI = lambda P_, n: mix('#e0a83c', '#fff0a8', ss(n[:, 1]*.5+n[:, 2]*.3+.2, -.4, .8))
@P('tomi', elev=34)
def f():   # tô mì không cay: sợi mì, trứng, rau, cà rốt hoa
    b = lat('to', [([(0, 0), (.06, 0), (.066, .016)], XANH), ([(.066, .016), (.125, .060), (.150, .108)], '#4aa0b8'), ([(.150, .108), (.158, .128)], KEM), ([(.158, .128), (.164, .134), (.156, .138), (.148, .130)], '#ffc84c'), ([(.148, .130), (.140, .108)], KEM), ([(.140, .108), (.07, .110), (0, .110)], '#ffd884')], 30)
    r = random.Random(3); m = sculpt('mi', [([ring((r.uniform(-.045, .045), .114+.006*k, r.uniform(-.04, .04)), r.uniform(.035, .072), .0065, n=14) for k in range(5)], SOIMI)], .0052, tris_max=1200)
    d = sculpt('topping', [([ell((-.060, .136, .030), .036, .014, .036)], KEM), (ell((-.060, .148, .030), .017, .009, .017), '#ffb02c'), ([ell((.060+.018*k, .138, .045-.02*k), .030, .008, .013, (0, 40*k, 8)) for k in (-1, 0, 1)], '#6cbc50'), ([ell((.02+.034*math.cos(a), .140, -.060+.016*math.sin(a)), .014, .008, .014) for a in (0, 2.1, 4.2)], '#ff8c3c')], .0048, tris_max=900); return [b, m, d]
@P('bancay', elev=6, azim=0)
def f():   # bảng chọn mức cay: nửa vòng tròn bốn nan màu, kim quay quanh chốt, ba quả ớt nhỏ dần
    R = .27; nen = sculpt('bang', [(extr([(R+.03)*np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, math.pi, 26)]+[(-R-.03, -.115), (R+.03, -.115)], .030, (0, .16, -.008)), '#fff4dc'), ([box((s*.20, .018, 0), .035, .018, .07, .006) for s in (-1, 1)], XANH), (tube([((R+.03)*math.cos(a), .16+(R+.03)*math.sin(a), -.004) for a in np.linspace(0, math.pi, 22)], .013), XANH), (cap((-R-.03, .045, -.004), (R+.03, .045, -.004), .013), XANH), ([cap((s*(R+.03), .045, -.004), (s*(R+.03), .16, -.004), .013) for s in (-1, 1)], XANH)], .0085, tris_max=1500, clay_amp=0)
    out = [nen]; C = ['#6cc45c', '#ffd23c', '#ff9838', '#ee4430']; CHU = [[(.25+.22*math.cos(a), .5+.5*math.sin(a)) for a in np.linspace(0, 2*math.pi, 14)], [(.06, .78), (.26, 1), (.26, 0)], [(0, .80), (.12, .97), (.30, 1), (.46, .85), (.42, .62), (0, 0), (.5, 0)], [(0, .92), (.24, 1), (.44, .86), (.40, .62), (.18, .53), (.44, .42), (.46, .16), (.24, 0), (0, .10)]]
    fan = []
    for k in range(4):
        a0, a1 = math.pi*(1-k/4)-.018, math.pi*(1-(k+1)/4)+.018; fan.append(grid('q', lambda u, v, a0=a0, a1=a1: np.stack([(.09+v*(R-.09))*np.cos(a0+(a1-a0)*u), .16+(.09+v*(R-.09))*np.sin(a0+(a1-a0)*u), 0*u+.0095], 1), np.linspace(0, 1, 9), 3, C[k], wrap=False, flip=True, jitter=0))
        am = (a0+a1)/2; h = .060; cx, cy = .215*math.cos(am), .16+.215*math.sin(am); q = [(cx+(a-.25)*h, cy+(b-.5)*h, .013) for a, b in CHU[k]]; out.append(sculpt(f's{k}', [([cap(q[i], q[i+1], .0062) for i in range(len(q)-1)], '#5a2c3c' if k < 3 else KEM)], .0034, tris_max=260, clay_amp=0))
    out.insert(1, fuse('nan', fan))
    out.append(sculpt('kim', [(cap((0, .16, .028), (0, .325, .028), .013, .005), '#4a3450'), (cyl((0, .16, .010), (0, .16, .044), .026), '#ffc83c')], .0048, tris_max=420, pivot=(0, .16, .028), clay_amp=0))
    for k in range(3): out.append(sculpt(f'o{k+1}', ot((-.145+.12*k, .092, .022), .070, .0165, 12), .0048, tris_max=420, pivot=(-.11+.12*k, .095, .022)))
    return out
# ══ b · nhiệt kế, bát, cốc, chuông đếm, chim
def nk(name_s, H, W_, cot0, tong, r):   # nhiệt kế: bảng, ống, bầu; cột đỏ co giãn theo y từ đáy ống
    b = [(box((0, .13*H+.45*H, -.010*W_), .5*W_, .46*H, .09*W_, .10*W_), KEM), (box((0, .13*H+.45*H, -.022*W_), .58*W_, .485*H, .07*W_, .10*W_), XANH)]
    v = [(cap((0, .17*H, .10*W_), (0, .97*H, .10*W_), r*1.55), '#d4e4ec')]; t = [([box((.30*W_, (.28+.10*k)*H, .09*W_), (.12 if k % 2 else .17)*W_, .006*H, .02*W_, .001) for k in range(7)], '#6a7c98')]
    return [sculpt('than', b+v+t+[(ball((0, .10*H, .08*W_), .30*W_), DO)], H/95, tris_max=1100, clay_amp=0), sculpt('cot', [(cap((0, .15*H, .10*W_+r*1.1), (0, .93*H, .10*W_+r*1.1), r), DO)], H/170, tris_max=260, pivot=(0, .15*H, .10*W_), clay_amp=0)]
@P('nhietke', elev=6, azim=0)
def f(): return nk('n', .30, .062, 0, 0, .0068)
def bat(c, long_, hat=None):
    out = [lat('bat', [([(0, 0), (.06, 0), (.066, .014)], c), ([(.066, .014), (.120, .050), (.142, .090)], c), ([(.142, .090), (.148, .104), (.144, .110), (.136, .104)], KEM), ([(.136, .104), (.130, .086)], KEM), ([(.130, .086), (.06, .088), (0, .088)], long_)], 28)]
    return out+([sculpt('hat', hat, .0045, tris_max=700)] if hat else [])
_r = random.Random(9); VUN = [(.105*math.sqrt(_r.random()), _r.uniform(0, 6.28), _r.uniform(0, 180)) for _ in range(22)]
@P('battuong', elev=34)
def f(): return bat('#f2c04c', '#d8331f', [([ell((q*math.cos(a), .090, q*math.sin(a)), .014, .005, .008, (0, b, 0)) for q, a, b in VUN[:12]], '#ff7a58'), ([ell((q*math.cos(a), .091, q*math.sin(a)), .006, .004, .005, (0, b, 0)) for q, a, b in VUN[12:]], '#ffe49a')])
@P('batnuoc', elev=34)
def f(): return bat('#5aa8c8', lambda P_, n: mix('#8cd0ee', '#c8ecfa', ss(nz3(P_, 14), -.3, .6)))
def coc(c, bot=False, vach='#ffffff'):   # cốc thuỷ tinh: vỏ mỏng trong suốt bọc cột nước
    vo = lat('vo', [([(0, .0), (.050, 0), (.066, .150), (.0665, .155), (.0625, .155)], '#eef8fc'), ([(.0625, .155), (.0615, .150)], '#ffffff')], 26); L = lat('nuoc', [([(0, .008), (.045, .008), (.0555, .118)], c), ([(.0555, .118), (0, .118)], vach)], 24, pivot=(0, .008, 0)); out = [vo, L]
    if bot: r = random.Random(2); out.append(sculpt('bot', [([ball((.050*math.cos(a), .02+.095*r.random(), .050*math.sin(a)), r.uniform(.0045, .008)) for a in [r.uniform(.2, 2.9) for _ in range(16)]]+[ball((r.uniform(-.035, .035), .119, r.uniform(-.035, .035)), .006) for _ in range(9)], '#ffffff')], .003, tris_max=900))
    return out
@P('cocnuoc', elev=20)
def f(): return coc('#7cc8ec', False, '#b4e4f8')
@P('cocga', elev=20)
def f(): return coc('#a8d4f0', True, '#d0ecfa')
@P('cocsua', elev=20)
def f(): return coc('#fffdf8', False, '#ffffff')
def chuongnho(x, c, z=0, k=1.0): return [(lathe([(0, .052*k), (.014*k, .050*k), (.024*k, .032*k), (.030*k, .010*k), (.040*k, .0), (0, .004)], (x, 0, z)), c), (ball((x, -.006*k, z), .010*k), c), (ball((x, .056*k, z), .009*k), c)]
@P('dem', elev=4, azim=0)
def f():   # hàng năm chuông trên thành bàn: nền là chuông xám, chuông đỏ đang reo tắt dần
    out = [sculpt('nen', [(box((0, .025, -.012), .335, .058, .008, .014), KEM)]+[p for k in range(5) for p in chuongnho(-.26+.13*k, '#c0ccd8', -.004, 1.0)], .0062, tris_max=1500, clay_amp=0)]
    return out+[sculpt(f'c{k+1}', chuongnho(-.26+.13*k, RED, .008, 1.12), .0048, tris_max=300, pivot=(-.26+.13*k, .025, .0), clay_amp=0) for k in range(5)]
@P('khantrai', elev=4, azim=0)
def f():   # tấm khăn treo trước bàn lúc đo nhiệt: bên trái hình quả ớt, bên phải hình giọt nước
    n = lambda P_, m: np.where((np.abs(P_[:, 1]-.20) > .165)[:, None], hexrgb('#4aa0b4'), np.where((P_[:, 0] < 0)[:, None], hexrgb('#ffe6d0'), hexrgb('#dff2fa')))
    k = grid('k', lambda u, v: np.stack([(u-.5)*2.5, .02+.38*v, .006*np.sin(u*60)*(1-v)], 1), sorted(set(np.round(np.linspace(0, 1, 60), 4)) | {.4995, .5005}), edges(9, (.0395, .908)), n, wrap=False, flip=True, jitter=0)
    d = [(-.60, .24), (-.60, .24)]; g = [(0, .30), (.052, .215), (.075, .15), (.062, .095), (0, .07), (-.062, .095), (-.075, .15), (-.052, .215)]
    return fuse('khan', [k, sculpt('h', ot((-.60, .24, .020), .18, .036, -28)+[(extr([(a, b) for a, b in g][::-1], .02, (.52, .02, .018)), '#3c9cd8')], .0085, tris_max=900, clay_amp=0)])
@P('chim', elev=8, azim=-20)
def f():   # chim xanh bụng vàng đậu ngang, đầu gật mổ quả ớt đang ngậm trước ngực
    X1 = lambda P_, n: mix('#2f86b8', '#7cd4ee', ss(n[:, 1]*.6+n[:, 2]*.4, -.5, .9)); f0 = '#ffd868'
    t = sculpt('than', [([ell((0, .105, 0), .085, .072, .066, (0, 0, 24)), cap((-.06, .085, 0), (-.165, .030, 0), .030, .018)], X1), (ell((.040, .095, .008), .058, .060, .062), f0), ([ell((-.015, .115, s*.058), .062, .036, .016, (0, 0, 30)) for s in (-1, 1)], '#2470a0'), ([cap((.0, .045, s*.024), (.004, .0, s*.026), .006) for s in (-1, 1)]+[cap((-.012, .003, s*.026), (.026, .003, s*.026), .006) for s in (-1, 1)], '#f08a3c')], .0058, tris_max=1500)
    h = sculpt('dau', [(ball((.068, .188, 0), .056), X1), (ell((.092, .176, .0), .036, .036, .044), '#fff4d0'), (cap((.112, .186, 0), (.160, .176, 0), .017, .004), '#f59a34'), ([ell((.088, .204, s*.045), .010, .013, .008) for s in (-1, 1)], '#33243a'), ([cap((.055, .238, 0), (.030+.018*k, .276-.006*k, 0), .009, .005) for k in (0, 1)], '#2470a0')], .0050, tris_max=1100, pivot=(.052, .150, 0)); return [t, h]
@P('chumot', elev=8, azim=0)
def f(): return sculpt('ot', [(cap((0, 0, 0), (0, -.030, 0), .006), '#5cac48')]+[p for a, x in ((-104, -.026), (-90, .0), (-74, .028)) for p in ot((x, -.036, .004*x), .125, .021, a)], .0052, tris_max=1200)
@P('batcun', elev=30)
def f():   # bát riêng của Cún Bơ: hai khúc bánh, không ớt không hành
    BC = lambda P_, n: mix('#c8843c', '#f8d088', ss(n[:, 1]*.6+n[:, 2]*.3, -.4, .9)); return [lat('bat', [([(.115, 0), (.12, .004), (.108, .05)], XANH), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], KEM)], 24), sculpt('x', [([cap((-.045, .078, z), (.045, .080, z*.6), .017) for z in (-.02, .025)]+[ball((a*.05, .08+.004*b, z+b*.012), .017) for a in (-1, 1) for b in (-1, 1) for z in (-.018, .024)], BC)], .0052, tris_max=800)]
# ══ c · lưỡi khổng lồ
TL, XW = 1.78, .98   # dài, nửa rộng
def yc(t): t = np.clip(t, 0, 1); return .13+1.14*(t*t*(3-2*t)*.45+t*.55)
def wx(t): t = np.clip(t, 0, 1); a = np.sqrt(np.clip(1-(1-np.minimum(t/.36, 1))**2, 0, 1)); return XW*a*(1-.13*ss(t, .62, 1))
def mat(x, t):   # độ cao mặt lưỡi tại (x, t)
    w = float(wx(np.array(t))); k = min(1, abs(x)/max(w, .01)); return float(yc(np.array(t)))+.13*(1-k**2.2)**.42-.045*math.exp(-(x/.055)**2)*min(1, t*4)
@P('luoi', elev=12, azim=0)
def f():   # tấm lưỡi hồng mềm, rãnh giữa, gai lưỡi li ti, nụ vị nhiều màu rải khắp
    def g(u, v):
        t = v**1.25; a = u*2*math.pi; c, s = np.cos(a), np.sin(a); w = wx(t); x = w*np.sign(c)*np.abs(c)**.72; h = np.where(s > 0, .13*np.clip(1-(np.abs(x)/np.maximum(w, .01))**2.2, 0, 1)**.42, -.11*np.abs(s)**.7)
        y = yc(t)+h-np.where(s > 0, .045*np.exp(-(x/.055)**2)*np.minimum(1, t*4), 0); return np.stack([x, y, -t*TL], 1)
    col = lambda P_, n: mix(mix('#e0607c', '#ffa4b0', ss(n[:, 1]*.6+n[:, 2]*.5+nz3(P_, 7)*.12, .1, 1.05)), '#d0506e', np.exp(-(P_[:, 0]/.05)**2)*.55*(n[:, 1] > .2))
    out = [grid('luoi', g, 60, 34, col, flip=True, jitter=0)]; r = random.Random(12); nu = []; ds = list(CH)
    M = ['#ffd23c', '#58a8f0', '#8cd04c', '#9a7ce8', '#ff9a3c']
    for _ in range(9000):
        if len(nu) >= 30: break
        t = r.uniform(.05, .97); w = float(wx(np.array(t))); x = r.uniform(-.86, .86)*w
        if abs(x) < .10 or any(math.hypot((x-a)*1.0, (t-b)*TL*1.0) < .25 for a, b in ds) or any(math.hypot(x-a, (t-b)*TL) < .21 for a, b in nu): continue
        nu.append((x, t))
    for m, (x, t) in enumerate(nu): y = mat(x, t); z = -t*TL; c = M[m % 5]; out += [bi((x, y+.012, z), .078, lambda P_, n, c=c: mix(c, '#fffbe8', ss(n[:, 1]*.6+n[:, 2]*.4-n[:, 0]*.2, .45, 1.1)*.6), 14, 10, (1, .80, 1))]
    return fuse('luoi', out)
CH = [(-.60, .22), (.52, .26), (0, .36) , (-.66, .56), (.62, .60), (-.02, .74), (-.52, .90), (.50, .93)]
CH = [(-.50, .20), (.50, .20), (-.02, .42), (-.68, .52), (.68, .52), (-.40, .82), (.42, .82)]
def chuong(c0, c1, khoa):   # chuông trên móc cong: cần ở phía sau, chuông treo phía trước nên lắc ngang không vướng
    COL = lambda P_, n: mix(c0, c1, ss(n[:, 1]*.45+n[:, 2]*.5-n[:, 0]*.2, -.4, .95))
    can = sculpt('can', [(ell((0, .008, -.105), .058, .022, .050), '#f0b43c'), (tube([(0, .0, -.125), (0, .16, -.130), (0, .29, -.122), (0, .345, -.085), (0, .350, -.035), (0, .338, 0)], .0125), '#f0b43c')], .0085, tris_max=420, clay_amp=0)
    b = [(ring((0, .318, 0), .017, .0065, axis='z'), '#f0b43c'), (lathe(curve([(0, .305), (.036, .298), (.066, .250), (.080, .175), (.096, .115), (.118, .085), (.110, .078), (.085, .10), (.06, .17), (0, .24)], 3)), COL), (ring((0, .108, 0), .100, .008), '#ffd45c'), (ball((0, .068, 0), .025), '#f0b43c'), (cap((0, .08, 0), (0, .20, 0), .009), '#f0b43c')]
    if khoa == 'lua': b += [(extr(ngonlua(.118), .020, (0, .186, .082), (-9, 0, 0)), '#ffd45c'), (extr(ngonlua(.086), .024, (0, .186, .086), (-9, 0, 0)), '#5a1c30')]
    else: b += [(box((0, .185, .080), .044, .044, .012, .008, (-9, 0, 0)), '#ffd45c'), (box((0, .185, .086), .030, .030, .012, .004, (-9, 0, 0)), '#1c3a5a')]
    bell = sculpt('bell', b, .0072, tris_max=1500, pivot=(0, .335, 0), clay_amp=0)
    song = sculpt('song', [([ring((0, .185, .02), R, .0095, axis='z', n=12, a0=a-26, a1=a+26) for R in (.165, .205) for a in (0, 180)], '#ffe04c')], .0075, tris_max=500, clay_amp=0); return [can, bell, song]
def hat(c, r=.058, key=True):   # hạt cay: viên tròn đỏ cam mặt tinh nghịch, tay cầm chìa khoá hình lửa
    x, y, z = c; p = [(ball(c, r), lambda P_, n: mix('#f2701c', '#ffd65a', ss(n[:, 1]*.6+n[:, 2]*.35, -.45, .75)))]
    if key: p += [([cap((x+r*.85, y+r*.1, z), (x+r*1.9, y+r*.35, z), r*.16)], '#ffd23c'), (extr(ngonlua(r*1.15), r*.34, (x+r*2.35, y+r*.62, z)), '#ffd23c')]
    return p
def hatg(c, r=.058, key=False, tris=500): return [sculpt('h', hat(c, r, key), r/10, tris_max=tris, clay_amp=0)]+matg((c[0], c[1], c[2]+r*.94), r)
@P('chuong', elev=8, azim=0)
def f():
    o = chuong('#c8241c', '#ff7a62', 'lua'); h = fuse('hat', hatg((0, .165, .158), .056, tris=420), pivot=(0, .335, 0)); child(o[1], h); return o+[h]
@P('chuongdon', elev=8, azim=0)
def f(): return chuong('#c8241c', '#ff7a62', 'lua')   # chỉ dùng để chụp hình cho Kính Mờ Bếp
@P('chuongchim', elev=8, azim=0)
def f(): return chuong('#2470b0', '#7cc8f4', 'vuong')
@P('hatcay', elev=8, azim=0)
def f(): return fuse('hat', hatg((0, .058, 0), .058, True, 900))
@P('lua', elev=8, azim=0)
def f():   # đốm lửa nhỏ có mặt cười, đứng trên đĩa nến
    lp = lambda k, z: lathe([(a*k, .115+b*k) for a, b in LUA], (0, 0, z), n=22); return fuse('lua', [sculpt('lua', [(lp(1.0, 0), lambda P_, n: mix('#ff6a1c', '#ffb43c', ss(P_[:, 1], .05, .24))), (ell((0, .092, .040), .050, .058, .046), '#ffe26a'), (lathe([(0, 0), (.075, 0), (.092, .022), (.084, .026), (.04, .016), (0, .018)]), '#4a94b4')], .0052, tris_max=1200, clay_amp=0)]+matg((0, .092, .085), .060, ma='#ff8c5c'))
@P('nhietketo', elev=4, azim=0)
def f(): return nk('n', 1.42, .36, 0, 0, .040)
def giot(c0, c1, tay):   # giọt nước / giọt sữa có mặt; tay đạm cong ôm hạt cay
    r = .125; pr = [(0, 0), (.055, .004), (.105, .045), (r, .105), (.112, .165), (.078, .225), (.040, .275), (.012, .315), (0, .325)]
    p = [(lathe(curve(pr, 3)), lambda P_, n: mix(c0, c1, ss(n[:, 1]*.6+n[:, 2]*.45-n[:, 0]*.15, -.35, .75)))]
    if tay: p += [([tube([(s*.105, .12+.05*q, .02), (s*.165, .13+.075*q, .05), (s*.200, .17+.075*q, .09), (s*.180, .20+.07*q, .125), (s*.150, .185+.07*q, .13)], .0145) for s in (-1, 1) for q in (-1, .6)], '#ffe9b8')]
    return fuse('giot', [sculpt('giot', p, .0066, tris_max=1900, clay_amp=0)]+matg((0, .125, .120), .088, '#3a3050', ma='#ffa4b4'))
OM = [(-.205, .135, .165), (.205, .135, .165), (0, .318, .09)]
@P('giotnuoc', elev=8, azim=0)
def f(): return [giot('#3c9cd8', '#b8e8fc', False), fuse('o1', hatg((.165, .07, .06), .050))]
@P('giotsua', elev=8, azim=0)
def f(): return [giot('#d4dcec', '#ffffff', True)]+[fuse(f'o{k+1}', hatg(c, .050, tris=360)) for k, c in enumerate(OM)]
@P('luoichim', elev=20, azim=0)
def f():   # lưỡi chim nhỏ, nhọn đầu, gốc ở giữa phía sau
    def g(u, v): a = u*2*math.pi; w = .20*np.sqrt(np.clip(1-(1-np.minimum(v/.75, 1))**1.7, 0, 1)); x = w*np.cos(a); y = .03+.035*np.sin(a)-.012*np.exp(-(x/.03)**2)*(np.sin(a) > 0); return np.stack([x, y, .26-.72*v], 1)
    return grid('luoi', g, 26, 16, lambda P_, n: mix('#e87c8c', '#ffc0b8', ss(n[:, 1]+nz3(P_, 9)*.1, -.2, 1.)), flip=True, jitter=0)
for x, t in CH: print('MARK', round(x, 3), round(mat(x, t)-.012, 3), round(-t*TL+.10, 3))
P.run()
