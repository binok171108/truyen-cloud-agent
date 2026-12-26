import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
P = Props('/home/user/book/ch32/src/_raw/props')
CR, CO, YE, BL, TE = '#fffaf0', '#f0846c', '#f2b84c', '#3c80a6', '#3f9c94'
HONG, HONG2, NGOC, NGOC2 = '#f78fa6', '#ffd0d8', '#7fd8c0', '#d4f6e6'   # thạch gelatin hồng, rau câu xanh ngọc
def raw(name, parts, pivot=None, res=.5, ang=38, jit=.012):   # khối cạnh nét, không remesh
    out = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new('r'); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new('r', me))
        paint(ob, colfn(col), ao=0, jitter=jit); shade_smooth(ob); me.set_sharp_from_angle(angle=math.radians(ang)); vmat(ob, 'r'); out.append(ob)
    return fuse(name, out, pivot)
def lat(name, segs, us=26, c=(0, 0, 0), pivot=None, rib=0, k=0):
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; r = r*(1+rib*np.cos(a*k)) if k else r; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out, pivot)
def sang(c0, c1, k=.0): return lambda P_, n: mix(c0, c1, ss(n[:, 1]*.55+n[:, 2]*.5-n[:, 0]*.25+k, -.4, .95))
VANG = lambda P_, n: mix('#f0a42c', '#ffe884', ss(n[:, 1]*.5+n[:, 2]*.4+nz3(P_, 60)*.25, -.5, .8))   # dứa tươi
NHAT = lambda P_, n: mix('#f2cc5c', '#fff4b4', ss(n[:, 1]*.5+n[:, 2]*.4, -.5, .8))                   # dứa hộp
def nem(c, r=.030, h=.013, yaw=0, w=38):   # miếng dứa hình quạt
    a0 = math.radians(yaw); pts = [(0, 0)]+[(r*1.7*math.cos(math.radians(t)), r*1.7*math.sin(math.radians(t))) for t in np.linspace(-w, w, 5)]; pts = [(x-r*.95, y) for x, y in pts]
    return extr([(x*math.cos(a0)-y*math.sin(a0), x*math.sin(a0)+y*math.cos(a0)) for x, y in pts], h*2, c, (90, 0, 0))
def khoanh(c, r=.030, h=.011): return lathe([(r*.38, 0), (r, 0), (r*1.06, h*.6), (r*1.06, h*1.4), (r, h*2), (r*.38, h*2)], (c[0], c[1]-h, c[2]), n=14)    # khoanh dứa hộp tròn có lỗ
# ── khu a: khuôn thạch úp trên đĩa, vũng nước dứa
DIA = [([(0, .006), (.12, .006), (.21, .022), (.235, .034)], CR), ([(.235, .034), (.232, .040), (.205, .030)], '#5aa8c8'), ([(.205, .030), (.12, .014), (0, .014)], CR), ([(.12, .006), (.11, 0), (0, 0)], '#e8e0d4')]
def gan(c0, c1): return lambda P_, n: mix(c0, c1, ss(np.cos(np.arctan2(P_[:, 2], P_[:, 0])*10)*.5+n[:, 1]*.5, -.4, .9))
@P('dia', elev=30)
def f(): return lat('d', DIA, 30)
@P('khuon', elev=20)
def f():   # khuôn úp: thân múi, đáy khuôn ở trên
    return fuse('k', [lat('t', [([(.150, .016), (.158, .016), (.158, .030), (.146, .034)], '#f0c45c'), ([(.146, .034), (.138, .12), (.118, .165), (.085, .185), (.05, .178), (0, .172)], gan('#3f8ca8', '#a8dcec'))], 40, rib=.035, k=10)])
@P('vung', elev=36, azim=0)
def f():   # vũng nước vàng loang ra đĩa, dứa bơi lềnh bềnh
    def g(u, v): a = u*2*math.pi; R = .185+.014*np.sin(a*3+1)+.010*np.sin(a*5); return np.stack([v*R*np.cos(a), .040-.012*v**4+.002*np.sin(v*18), v*R*np.sin(a)], 1)
    w = lambda P_, n: mix(mix('#ffd76a', '#fff2b8', ss(np.sin(np.hypot(P_[:, 0], P_[:, 2])*70), .3, 1.)), '#f7bc48', ss(np.hypot(P_[:, 0], P_[:, 2]), .13, .19))
    r = [((.07, .046, .06), 20), ((-.08, .046, .05), 140), ((.02, .046, -.07), 260), ((-.03, .047, .105), 80), ((.11, .044, -.03), 330), ((-.10, .045, -.05), 200)]
    return fuse('v', [grid('n', g, 32, 9, w, flip=False), raw('m', [([nem(c, .032, .012, y) for c, y in r], VANG)], res=.5)])
# ── khu b: chùm rong, rổ, khay đá, bốn ly, đồng hồ
def rong_mesh(name, n, L, w, c0='#8a3a58', c1='#f490a4', seed=1, y0=0, up=.8):
    q = np.random.default_rng(seed); out = []
    for k in range(n):
        a = 2*math.pi*k/n+q.uniform(-.2, .2); l = L*q.uniform(.75, 1.15); pts = [(math.cos(a+.5*math.sin(t*3))*l*t*.62, y0+l*up*math.sin(t*2.1), math.sin(a+.5*math.sin(t*3))*l*t*.62) for t in np.linspace(0, 1, 6)]
        out.append(tube(pts, w, w*.45))
    return raw(name, [(out, lambda P_, m: mix(c0, c1, ss(P_[:, 1]/L+nz3(P_, 14)*.3, .05, .85)))], res=.24)
@P('rong', elev=24)
def f(): return [rong_mesh('r', 15, .20, .017)]
@P('rongro', elev=30)
def f(): return [rong_mesh('r', 9, .15, .015, up=.42)]
@P('ro', elev=26)
def f():   # rổ tre miệng rộng
    w = lambda P_, n: mix('#e8bc7c', '#b8803c', ss(np.sin(P_[:, 1]*150)*np.sin(np.arctan2(P_[:, 2], P_[:, 0])*20), 0, .5)*.65)
    return [sculpt('ro', [(lathe([(0, 0), (.15, 0), (.215, .13), (.23, .135), (.205, .14), (.14, .03), (0, .03)]), w), (ring((0, .137, 0), .218, .015), '#4a94b0')], .0075, tris_max=1500)]
LY_R, LY_H = .076, .20; HN = .135; TT = LY_R*.93*math.tan(math.radians(20)); XS = [-.66, -.22, .22, .66]
def nuoc_col(c0, c1): return lambda P_, n: mix(mix(c0, c1, ss(P_[:, 1], .01, .15)), '#ffffff', ss(n[:, 1], .6, 1.)*.35)
for nm, c0, c1 in (('lyh', '#ec6c8c', '#ffb4c0'), ('lyx', '#3cb098', '#a8ecd4')):
    @P(nm, elev=14, azim=0)
    def f(c0=c0, c1=c1):   # ly: vỏ mờ, khoi = phần nước, nemnuoc = mặt nước nghiêng (dày thêm bên thấp)
        R = LY_R*.93; vo = lat('glass_vo', [([(0, .002), (LY_R*.9, .002), (LY_R, .012), (LY_R*1.04, LY_H)], '#d4f0fa')], 26); vien = lat('vien', [([(LY_R*1.0, LY_H-.004), (LY_R*1.05, LY_H), (LY_R*1.0, LY_H+.005)], '#ffffff'), ([(0, 0), (LY_R*.92, 0), (LY_R*.96, .008), (LY_R*.80, .008)], '#bfe6f0')], 26)
        khoi = lat('khoi', [([(R*.94, .012), (R, .022), (R, HN)], nuoc_col(c0, c1)), ([(R, HN), (0, HN)], nuoc_col(c0, c1))], 26)
        def m(u, v): a = u*2*math.pi; rr = np.clip(v*2, 0, 1)*R; x = rr*np.cos(a); top = v <= .5; return np.stack([x, np.where(top, TT*(1+x/R)+.0004, 0), rr*np.sin(a)], 1)
        nn = grid('nemnuoc', lambda u, v: m(u, np.where(v < .67, v/.67*.5, .75)), 26, 4, nuoc_col(c0, c1), jitter=0)
        pts = [((.030, HN+.005, .020), 30), ((-.032, HN+.005, .012), 160), ((.004, HN+.005, -.034), 270)]   # trái nhô trên mặt nước
        tuoi = raw('tuoi', [([nem(c, .026, .013, y) for c, y in pts], VANG)], res=.5, pivot=(0, HN, 0)); hop = fuse('hop', [khoanhg(c, .027, .011) for c, y in pts], pivot=(0, HN, 0))
        return [vo, vien, khoi, nn, tuoi, hop]
def khoanhg(c, r=.030, h=.011, m=16):   # khoanh dứa hộp: vành tròn có lỗ giữa
    q = np.array([(.42, 0), (.98, 0), (1.06, .5), (1.06, 1.5), (.98, 2), (.42, 2), (.42, 0)]); return grid('g', lambda u, v: np.stack([c[0]+np.interp(v*6, range(7), q[:, 0])*r*np.cos(u*2*math.pi), c[1]-h+np.interp(v*6, range(7), q[:, 1])*h, c[2]+np.interp(v*6, range(7), q[:, 0])*r*np.sin(u*2*math.pi)], 1), m, 7, NHAT, flip=True, jitter=0)
@P('khayda', elev=34, azim=0)
def f():   # khay đá viên, bốn ổ tròn cho bốn ly
    q = np.random.default_rng(4); L, D = .93, .20; khay = raw('khay', [([box((0, .008, 0), L, .008, D, .006)]+[box((0, .034, s*D), L+.012, .034, .010, .006) for s in (-1, 1)]+[box((s*L, .034, 0), .012, .034, D, .006) for s in (-1, 1)], '#4a94b0')], res=.5)
    c = []
    for x in np.arange(-.88, .89, .073):
        for z in np.arange(-.155, .16, .075):
            if min((x-a*1.0)**2+z*z for a in XS) > .118**2: c.append(box((x+q.uniform(-.008, .008), .046, z+q.uniform(-.008, .008)), .030, .028, .030, .006, (q.uniform(-14, 14), q.uniform(0, 80), q.uniform(-14, 14))))
    return [khay, raw('da', [(c, lambda P_, n: mix('#a8dcf4', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.4, -.1, .9)))], res=.3, pivot=(0, .016, 0))]
@P('diat', elev=30)
def f(): return lat('d', [([(r*.62, y*.75) for r, y in s], c) for s, c in DIA], 26)
@P('duatuoi', elev=16)
def f():   # nửa quả dứa tươi có chỏm lá, mặt cắt vàng
    vo = lambda P_, n: mix('#c87c30', '#ffcc58', ss(np.abs(np.sin(np.arctan2(P_[:, 1]-.10, P_[:, 2])*4+P_[:, 0]*48)*np.sin(np.arctan2(P_[:, 1]-.10, P_[:, 2])*4-P_[:, 0]*48)), .05, .5))
    la = [cap((-.15, .10+.012*j, .02*i), (-.24-.03*(2-abs(i))-.02*j, .11+.05*j+.02*(2-abs(i)), .055*i), .016, .004) for j in range(3) for i in (-2, -1, 0, 1, 2)]
    return [sculpt('q', [(ell((-.03, .10, 0), .135, .10, .10), vo), (cyl((.062, .10, 0), (.082, .10, 0), .082, .080), lambda P_, n: mix('#ffe884', '#f2b43c', ss(np.abs(np.sin(np.arctan2(P_[:, 1]-.10, P_[:, 2])*7)), .75, 1.)*.7)), (cyl((.078, .10, 0), (.086, .10, 0), .022), '#fff6c8'), (la, lambda P_, n: mix('#3c9464', '#8cd078', ss(P_[:, 1], .1, .26)))], .0062, tris_max=2200)]
@P('lon', elev=20)
def f():   # lon dứa hộp nắp mở, nhãn hình khoanh dứa (không chữ, không hãng)
    lab = lambda P_, n: np.where((np.abs(P_[:, 1]-.085) > .052)[:, None], hexrgb('#4a94b0'), hexrgb('#fff2c8'))
    return fuse('l', [lat('t', [([(0, .002), (.080, .002), (.082, .012), (.078, .02)], '#c8d8e4'), ([(.079, .02), (.079, .032), (.079, .034), (.079, .136), (.079, .138), (.079, .150)], lab), ([(.079, .150), (.083, .158), (.080, .165), (.074, .160), (.073, .13)], '#e4eef4'), ([(.073, .13), (0, .13)], '#f8e08c')], 30), raw('h', [([ring((0, .085, .080), .030, .012, axis='z', n=16)], '#f2b43c'), ([cyl((0, .222, -.096), (0, .225, -.088), .062)], '#dce8f0')], res=.6)])
@P('mieng_t', elev=34)
def f(): return raw('m', [([nem((.036, .012, .022), .031, .013, 20), nem((-.038, .012, .016), .031, .013, 150), nem((0, .012, -.036), .031, .013, 265), nem((.004, .034, .0), .029, .012, 80)], VANG)], res=.5)
@P('mieng_h', elev=34)
def f(): return fuse('m', [khoanhg((.036, .012, .020), .032), khoanhg((-.038, .012, .012), .032), khoanhg((.002, .035, -.004), .032)])
@P('dongho', elev=8, azim=0)
def f():   # đồng hồ để bàn
    than = raw('than', [([cyl((0, .16, -.035), (0, .16, .025), .135, .135)], '#4a94b0'), ([ring((0, .16, .025), .125, .012, axis='z', n=26)], '#f0c45c'), ([cyl((0, .16, .02), (0, .16, .030), .115)], CR), ([box((s*.075, .02, 0), .022, .02, .04, .008, (0, 0, s*-14)) for s in (-1, 1)], '#f0c45c'), ([box((.098*math.sin(a), .16+.098*math.cos(a), .031), .006, .011 if k % 3 == 0 else .006, .002, .001, (0, 0, -math.degrees(a))) for k, a in ((k, k*math.pi/6) for k in range(12))], '#54607c')], res=.7)
    return [than, raw('gio', [([box((0, .19, .038), .007, .036, .003, .003)], '#e8604c')], pivot=(0, .16, .038), res=.5), raw('phut', [([box((0, .205, .046), .0045, .050, .003, .002), cyl((0, .16, .042), (0, .16, .051), .012)], '#3c506c')], pivot=(0, .16, .046), res=.5)]
# ── khu c: hai khối thạch khổng lồ. Lưới bốn dọc bốn ngang, bóng nước nằm trong chín ô
GX, GY0, S = [-.54, -.18, .18, .54], .20, .36; GY = [GY0+S*i for i in range(4)]; RB = .143
def soi(name, a, b, col, r=.030, z=0, amp=.012, ph=0, n=30, xoan=2, pivot=None, k=0):   # sợi bện: ống có sọc xoắn, lượn nhẹ
    a, b = np.array(a, float), np.array(b, float); d = (b-a)/np.linalg.norm(b-a); L = np.linalg.norm(b-a); m = np.array([-d[1], d[0], 0])
    def f(u, v): q = 2*math.pi*u; w = amp*np.sin(v*L/S*math.pi*2+ph); rr = r*(1+.13*np.cos(xoan*(q)-v*L*26)); return a+np.outer(v*L, d)+np.outer(w+rr*np.cos(q), m)+np.outer(rr*np.sin(q)+z, (0, 0, 1))
    def c(P_, nn): v = (P_-a)@d; q = np.arctan2(P_[:, 2]-z, (P_-a)@m); return mix(col[0], col[1], ss(np.cos(xoan*q-v*26), -.3, .6))
    o = grid(name, f, 9, n, c, jitter=0, flip=False); pivot and set_pivot(o, pivot); return o
SH, SX = ('#e0486c', '#ffb0bc'), ('#1f8c80', '#8ce4c4')
def mat(x, y, z, s=1.0, ngu=False, mieng=True):   # mắt to, má hồng, miệng cười
    o = [([ell((x+k*.042*s, y, z), .016*s, .021*s, .008*s) for k in (-1, 1)], '#3c3450'), ([ell((x+k*.042*s-.005*s, y+.008*s, z+.007*s), .006*s, .007*s, .004*s) for k in (-1, 1)], '#ffffff')] if not ngu else [([tube([(x+k*.042*s+.019*s*q, y-.008*s*(1-q*q), z+.004) for q in np.linspace(-1, 1, 5)], .0045*s) for k in (-1, 1)], '#3c3450')]
    o += [([ell((x+k*.070*s, y-.024*s, z-.006*s), .015*s, .010*s, .006*s) for k in (-1, 1)], '#ff9cb0')]
    if mieng: o += [([tube([(x+.020*s*q, y-.030*s-.009*s*(1-q*q), z+.002) for q in np.linspace(-1, 1, 5)], .0045*s)] if not ngu else [ell((x, y-.034*s, z), .009*s, .011*s, .006*s)], '#7a3450')]
    return o
def bongnuoc(): return lambda P_, n: mix(mix('#3f9cd0', '#8cd4f4', ss(n[:, 1]*.6+n[:, 2]*.3-n[:, 0]*.2, -.7, .7)), '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.45-n[:, 0]*.62, .86, .96))
def bi(name, c): return fuse(name, [raw('q', [([ell(c, RB, RB, RB)], bongnuoc())], res=.42), raw('w', mat(c[0], c[1]+.008, c[2]+RB*.965, .92), res=.17)], pivot=c)
def mamthach(col): return lat('mam', [([(0, 0), (.80, 0), (.84, .03), (.86, .075)], sang('#e8dcc8', '#fffaf0')), ([(.86, .075), (.835, .085)], col), ([(.835, .085), (.78, .055), (0, .055)], '#fffaf0')], 40)
OC = [((GX[i]+GX[i+1])/2, (GY[j]+GY[j+1])/2) for j in range(3) for i in range(3)]
@P('gel', elev=8, azim=0)
def f():
    o = [mamthach('#e8849c')]
    for i, x in enumerate(GX): o.append(soi(f'd{i}', (x, .06, 0), (x, GY[3]+.13, 0), SH, z=-.029, ph=i*1.3, pivot=(x, .06, -.029)))
    for j, y in enumerate(GY): o.append(soi(f'n{j}', (-.68, y, 0), (.68, y, 0), SH, z=.029, ph=j*1.7, pivot=(0, y, .029)))
    o.append(raw('nut', [([ell((x, y, 0), .050, .050, .062) for x in GX for y in GY], '#ffd45c'), ([ell((x, y, .060), .016, .016, .006) for x in GX for y in GY], '#fff6d0')], res=.30, pivot=(0, .74, 0)))
    return o
@P('bic', elev=8, azim=0)
def f(): return [bi(f'b{k}', (x, y, 0)) for k, (x, y) in enumerate(OC)]
@P('manh', elev=8, azim=0)
def f():   # các mẩu sợi ngang bị cắt, bốn hàng rơi xuống
    out = []; q = np.random.default_rng(6)
    for j, y in enumerate(GY):
        a = [soi('x', (x-.075, y+s, 0), (x+.075, y-s, 0), SH, z=.035, amp=.005, ph=q.uniform(0, 6), n=8) for x, s in ((-.52+.35*i+(.0 if j % 2 else .02), q.uniform(-.025, .025)) for i in range(4))]; out.append(fuse(f'm{j}', a, pivot=(0, y, 0)))
    return out
@P('vungc', elev=40, azim=0)
def f():   # vũng nước loang trên mâm
    def g(u, v): a = u*2*math.pi; R = .74+.025*np.sin(a*4+1); return np.stack([v*R*np.cos(a), .078-.010*v**5, v*R*np.sin(a)], 1)
    return grid('v', g, 40, 7, lambda P_, n: mix('#a4dcf4', '#e4f8ff', ss(np.sin(np.hypot(P_[:, 0], P_[:, 2])*26), .2, 1.)), flip=False, jitter=0)
@P('agar', elev=8, azim=0)
def f():   # lưới rau câu: sợi xoắn đôi xanh ngọc, dấu lá rong ở các nút, bóng nước nằm yên trong ô
    L_ = [soi('x', (x, .06, 0), (x, GY[3]+.13, 0), SX, r=.034, z=-.033, ph=i, xoan=2) for i, x in enumerate(GX)]+[soi('x', (-.68, y, 0), (.68, y, 0), SX, r=.034, z=.033, ph=j+2, xoan=2) for j, y in enumerate(GY)]
    la = raw('la', [([ell((x+k*.026, y+.008, .072), .021, .044, .010, (0, 0, k*-38)) for x in GX for y in GY for k in (-1, 1)], '#c06080'), ([ell((x, y, .066), .030, .030, .012) for x in GX for y in GY], '#ffe08a')], res=.16)
    return [mamthach(TE), fuse('luoi', L_+[la]), fuse('bong', [bi('b', (x, y, 0)) for x, y in OC])]
@P('keo', elev=4, azim=0)
def f():   # kéo men dứa: mặt tròn vàng ở chốt, hai lưỡi quay quanh chốt, chỏm lá dứa. Gốc ở mũi kéo lúc khép
    C0 = (0, .36, 0); sw = lambda P_, n: mix('#f0a02c', '#ffe488', ss(n[:, 1]*.4+n[:, 2]*.5-n[:, 0]*.3, -.4, .9)); o = []
    for k, (nm, s) in enumerate((('l1', 1), ('l2', -1))):
        z = .016*s
        luoi = extr([(-s*.004, 0), (-s*.050, .10), (-s*.052, .36), (s*.022, .36), (s*.010, .10)], .022, (0, 0, z)); can = [cap((-s*.012, .36, z), (s*.095, .50, z), .022), ring((s*.150, .575, z), .072, .024, axis='z', n=22)]
        o.append(raw(nm, [([luoi], sang('#d8e4f0', '#ffffff')), (can, '#f2783c')], pivot=C0, res=.6))
    mt = raw('mat', [([ell((0, .36, .052), .100, .096, .034)], sw)]+mat(0, .366, .086, 1.05), res=.36)
    return o+[mt, raw('nham', [([ell((0, .36, .053), .100, .096, .034)], lambda P_, n: mix('#e8a860', '#ffe0b0', ss(n[:, 1]*.4+n[:, 2]*.5, -.4, .9)))]+mat(0, .366, .087, 1.05, ngu=True), res=.36), raw('chom', [([cap((q*.022, .445, .045), (q*.060, .55-abs(q)*.018, .050), .016, .004) for q in (-1.6, -.8, 0, .8, 1.6)], lambda P_, n: mix('#2f8c5c', '#8cd47c', ss(P_[:, 1], .44, .56)))], res=.5)]
# ── cảnh 4: hai khuôn, trái cây, hai khối thạch mừng sinh nhật
for nm, c0, c1, v in (('khuonh', '#f47c98', '#ffc4cc', '#e8849c'), ('khuonx', '#48bca4', '#b8f0dc', TE)):
    @P(nm, elev=34)
    def f(c0=c0, c1=c1, v=v): return lat('k', [([(0, 0), (.09, 0), (.12, .02), (.158, .085), (.172, .112)], gan(v, '#ffffff')), ([(.172, .112), (.166, .118), (.156, .110)], '#f0c45c'), ([(.156, .110), (.150, .096), (0, .096)], sang(c0, c1, .1))], 40, rib=.03, k=10)
@P('dau', elev=26)
def f(): return [sculpt('d', [([ell((0, .034, 0), .034, .036, .034), ell((0, .018, 0), .020, .020, .020)], speck('#ee4c50', '#ffd880', 150, .42)), ([ell((.018*math.cos(a), .068, .018*math.sin(a)), .017, .006, .010, (0, -math.degrees(a), 0)) for a in np.arange(5)*2*math.pi/5]+[cap((0, .066, 0), (.004, .086, 0), .004)], '#58b45c')], .0036, tris_max=700)]
@P('cam', elev=34)
def f():   # khoanh cam
    def c(P_, n): a = np.arctan2(P_[:, 2], P_[:, 0]); r = np.hypot(P_[:, 0], P_[:, 2]); return np.where((r > .040)[:, None], hexrgb('#f28a2c'), np.where((r > .035)[:, None], hexrgb('#fff0d0'), mix('#ffa838', '#fff0c8', ss(np.abs(np.cos(a*4)), .94, 1.))))
    return grid('c', lambda u, v: np.stack([np.interp(v, [0, .3, .7, 1], [0, .046, .046, 0])*np.cos(u*2*math.pi), np.interp(v, [0, .3, .7, 1], [.002, .002, .020, .020]), np.interp(v, [0, .3, .7, 1], [0, .046, .046, 0])*np.sin(u*2*math.pi)], 1), 40, edges(13, (.3, .7, .755, .79)), c, flip=True, jitter=0)
@P('kiwi', elev=34)
def f():
    def c(P_, n): a = np.arctan2(P_[:, 2], P_[:, 0]); r = np.hypot(P_[:, 0], P_[:, 2]); g = mix('#6cb43c', '#b4e068', ss(np.cos(a*12), -.2, .9)); g = np.where(((r > .014) & (r < .020) & (np.cos(a*12) > .3))[:, None], hexrgb('#3c3040'), g); g = np.where((r < .012)[:, None], hexrgb('#f4f8d0'), g); return np.where((r > .040)[:, None], hexrgb('#a87c4c'), g)
    return grid('c', lambda u, v: np.stack([np.interp(v, [0, .3, .7, 1], [0, .043, .043, 0])*np.cos(u*2*math.pi), np.interp(v, [0, .3, .7, 1], [.002, .002, .020, .020]), np.interp(v, [0, .3, .7, 1], [0, .043, .043, 0])*np.sin(u*2*math.pi)], 1), 48, edges(16, (.3, .7, .72, .86, .90)), c, flip=True, jitter=0)
def thach(nm, c0, c1, kind):
    @P(nm, elev=22)
    def f():   # khối thạch múi, trái nằm trên và quanh chân, nến
        th = lat('th', [([(.150, .018), (.152, .03), (.140, .11), (.122, .155), (.09, .178), (.05, .182), (0, .182)], lambda P_, n: mix(mix(c0, c1, ss(np.cos(np.arctan2(P_[:, 2], P_[:, 0])*10)*.4+n[:, 1]*.6+P_[:, 1]*2, -.2, 1.)), '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.5-n[:, 0]*.4, .80, .95)*.7))], 50, rib=.035, k=10)
        qua = []
        for k in range(7):
            a = 2*math.pi*k/7+.3; c = (.185*math.cos(a), .036, .185*math.sin(a))
            if kind == 'dau': qua += [([ell((c[0], c[1]+.012, c[2]), .026, .028, .026)], speck('#ee4c50', '#ffd880', 150, .42)), ([ell((c[0], c[1]+.040, c[2]), .016, .006, .016)], '#58b45c')] if k % 2 else [([cyl((c[0], c[1], c[2]), (c[0], c[1]+.014, c[2]), .032)], '#ffa838')]
            else: qua += [([nem((c[0], c[1]+.004, c[2]), .032, .014, k*51)], VANG)] if k % 2 else [([cyl((c[0], c[1], c[2]), (c[0], c[1]+.014, c[2]), .030)], '#8cc84c'), ([cyl((c[0], c[1]+.014, c[2]), (c[0], c[1]+.016, c[2]), .010)], '#f4f8d0')]
        tren = [([ell((0, .200, 0), .026, .026, .026)], '#ee4c50')] if kind == 'dau' else [([nem((.03*math.cos(a), .192, .03*math.sin(a)), .028, .012, math.degrees(a)) for a in (.3, 2.4, 4.5)], VANG)]
        nen = raw('nen', [([cyl((x, .176, z), (x, .252, z), .008) for x, z in ((-.07, .03), (.07, .03), (0, -.07))], '#5aa8c8'), ([ell((x, .268, z), .009, .017, .009) for x, z in ((-.07, .03), (.07, .03), (0, -.07))], '#ffc83c')], res=.5)
        o = fuse('th', [th, raw('q', qua+tren, res=.4)], pivot=(0, .018, 0)); return [lat('dia', DIA, 30), o, nen]
thach('thachdau', '#ec5c80', '#ffb8c4', 'dau'); thach('thachdua', '#34ac94', '#b0f0d8', 'dua')
@P('banhcun', elev=30)
def f(): return [sculpt('b', [(lathe([(0, 0), (.07, 0), (.115, .03), (.12, .04), (.09, .028), (0, .018)]), '#5aa8c8'), ([cap((-.045, .045, .0), (.045, .050, .0), .017)]+[ball((s*.055, .047+.003*s, q*.017), .021) for s in (-1, 1) for q in (-1, 1)], '#e0a060')], .0045, tris_max=900)]
P.run()
