import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib, bmesh
from mathutils import Vector
P = Props('/home/user/book/ch33/src/_raw/props')
KEM = '#fffaea'; W_ = wood('#e8bc80', '#c08c54'); T2 = 2*math.pi
def disc(name, R, y, col, nu=28, vs=(0, .5, .85, 1), h=0., pivot=None):   # mặt nước tròn
    ob = grid(name, lambda u, v: np.stack([v*R*np.cos(u*T2), y+h*(1-v**4), v*R*np.sin(u*T2)], 1), nu, list(vs), col, flip=True); huong(ob)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def huong(ob, c=None):   # quay mặt lưới ra ngoài (c = tâm) hoặc lên trên
    bm = bmesh.new(); bm.from_mesh(ob.data); d = sum(f.normal.dot(f.calc_center_median()-Vector(B(c))) if c is not None else f.normal.z for f in bm.faces)
    if d < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    bm.to_mesh(ob.data); bm.free(); ob.data.update(); return ob
def sph(name, c, r, col, nu=10, nv=6, sy=1., sz=1.): return huong(grid(name, lambda u, v: np.stack([c[0]+r*np.sin(v*math.pi)*np.cos(u*T2), c[1]-r*sy*np.cos(v*math.pi), c[2]+r*sz*np.sin(v*math.pi)*np.sin(u*T2)], 1), nu, nv, col), c)
def cone(name, p0, p1, r0, r1, col, nu=7, nv=2):
    d, a, b = claylib._frame(np.array(p1, float)-np.array(p0, float)); p0, p1 = np.array(p0, float), np.array(p1, float)
    return huong(grid(name, lambda u, v: p0+(p1-p0)*v[:, None]+(a*np.cos(u*T2)[:, None]+b*np.sin(u*T2)[:, None])*(r0+(r1-r0)*v)[:, None], nu, nv, col, flip=False), tuple((p0+p1)/2))
# ── cối đá: giá gỗ, thớt dưới có máng, thớt trên quay quanh trục
DA = lambda a='#a8b4c6', b='#d8e0ea': lambda P_, n: mix(mix(a, b, ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .9)), '#8794aa', ss(nz3(P_, 42, 5, 2), .15, .6)*.5)
@P('coi', elev=26)
def f():
    gia = [(cap((x*.21, .30, z*.21), (x*.25, 0, z*.25), .026), W_) for x in (-1, 1) for z in (-1, 1)]+[(box((0, .31, 0), .27, .022, .27, .01), W_)]+[(cap((-.24, .12, z), (.24, .12, z), .016), W_) for z in (-.24, .24)]
    duoi = sculpt('duoi', gia+[(lathe([(0, .33), (.30, .33), (.335, .36), (.335, .42), (.305, .42), (.295, .375), (0, .375)]), DA()), (cyl((0, .37, 0), (0, .49, 0), .235, .232), DA()), (box((0, .372, .37), .055, .022, .085, .012, (10, 0, 0)), DA())], .0095, tris_max=2600)
    vong = grid('v', lambda u, v: np.stack([(.24+.05*v)*np.cos(u*T2), .385+.0*v, (.24+.05*v)*np.sin(u*T2)], 1), 30, 2, lambda P_, n: np.tile(hexrgb(KEM), (len(P_), 1)), flip=True)
    huong(vong)
    tren = [grid('t', lambda u, v: np.stack([np.interp(v, [0, .5, .56, .74, .80, .86, 1], [.225, .230, .222, .10, .088, .078, .0])*np.cos(u*T2), np.interp(v, [0, .5, .56, .74, .80, .86, 1], [.495, .620, .632, .632, .625, .600, .598]), np.interp(v, [0, .5, .56, .74, .80, .86, 1], [.225, .230, .222, .10, .088, .078, .0])*np.sin(u*T2)], 1), 34, [0, .25, .5, .56, .66, .74, .80, .86, 1], DA('#9cacc4', '#e4eaf2'))]
    ran = [([box((.165*math.cos(a), .632, .165*math.sin(a)), .045, .006, .006, .004, (0, -math.degrees(a), 0)) for a in np.linspace(0, T2, 9)[:-1] if abs(a) > .2], '#7e8ca6')]
    r = random.Random(2); hat = [(ell((.055*math.sqrt(r.random())*math.cos(k*2.4), .612+.016*(k % 3)/2, .055*math.sqrt(r.random())*math.sin(k*2.4)), .020, .017, .018), ('#ffdc78', '#f8c850')[k % 2]) for k in range(16)]
    can = [(box((.20, .60, 0), .085, .020, .030, .01), '#d89858'), (cap((.255, .60, 0), (.255, .74, 0), .019), '#d89858'), (ball((.255, .765, 0), .036), '#e8604c')]
    return [fuse('duoi', [duoi, vong]), fuse('tren', [huong(tren[0], (0, .55, 0))]+[sculpt('r', ran+can, .006, tris_max=900), sculpt('h', hat, .0052, tris_max=480)], pivot=(0, .49, 0)), fuse('dong', [cone('d', (0, .365, .455), (0, .06, .475), .020, .026, KEM, 10, 5)], pivot=(0, .365, .455))]
@P('xo', elev=34)
def f():   # xô gỗ hứng nước đậu
    go = lambda P_, n: mix(W_(P_, n), '#a87444', ss(np.abs(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*7)), .0, .12)*-1.+1.) if False else mix('#d8a060', '#f0c890', ss(np.abs(np.sin(np.arctan2(P_[:, 2], P_[:, 0])*7)), .05, .25))
    than = sculpt('xo', [(lathe([(0, 0), (.128, 0), (.140, .20), (.122, .20), (.114, .02), (0, .02)]), go)]+[(ring((0, y, 0), .133+y*.04, .010), '#3c80a6') for y in (.045, .155)], .0062, tris_max=1500)
    return [than, disc('sua', .110, .03, lambda P_, n: np.tile(hexrgb(KEM), (len(P_), 1)), pivot=(0, .03, 0))]
# ── bát nước đậu: `vang` nước vàng trong ở dưới, `sua` lớp trắng đục co lại vào giữa, `oc` mảng óc đậu nổi lên
VANG = lambda P_, n: mix('#f6cf5c', '#ffe898', ss(np.sin(P_[:, 0]*50+P_[:, 2]*30), .4, 1)*.7)
def bat(col, dots=True):
    def f():
        out = lambda P_, n: np.where((P_[:, 1] > .098)[:, None], hexrgb(col), np.where(((np.abs(P_[:, 1]-.062) < .011))[:, None], hexrgb(col), hexrgb('#fffdf6')))
        g = grid('bat', lambda u, v: np.stack([np.interp(v, [0, .06, .10, .30, .50, .60, .66, 1], [.0, .062, .064, .125, .158, .166, .156, .10])*np.cos(u*T2), np.interp(v, [0, .06, .10, .30, .50, .60, .66, 1], [.0, .0, .018, .048, .090, .112, .110, .03]), np.interp(v, [0, .06, .10, .30, .50, .60, .66, 1], [.0, .062, .064, .125, .158, .166, .156, .10])*np.sin(u*T2)], 1), 34, [0, .06, .10, .2, .28, .30, .345, .39, .40, .5, .545, .60, .66, .8, 1], out, flip=True)
        r = random.Random(5); L = [(0, 0, .046)]+[(.058*math.cos(a), .054*math.sin(a), .036*r.uniform(.85, 1.15)) for a in np.linspace(.2, 6.0, 6)]+[(.096*math.cos(a), .092*math.sin(a), .019*r.uniform(.8, 1.2)) for a in np.linspace(.5, 6.4, 8)[:-1]]
        oc = sculpt('oc', [([ell((x, .094, z), q*1.05, q*.62, q) for x, z, q in L], lambda P_, n: mix('#e8dcc4', '#fffef8', ss(n[:, 1]+nz3(P_, 60)*.3, -.1, .8)))], .0052, tris_max=900, pivot=(0, .088, 0))
        return [g, disc('vang', .140, .088, VANG), disc('sua', .140, .0905, lambda P_, n: mix('#fbf2da', '#fffdf2', ss(-np.hypot(P_[:, 0], P_[:, 2]), -.13, -.05)), pivot=(0, .0905, 0)), oc]
    return f
P('bat0', elev=40)(bat('#5a86ba')); P('bat1', elev=40)(bat('#3c94c0')); P('bat2', elev=40)(bat('#f0a02c'))
@P('chanh', elev=30)
def f():   # nửa quả chanh cầm tay, mặt cắt úp xuống
    vo = grid('vo', lambda u, v: np.stack([.058*np.sin(v*math.pi/2)*np.cos(u*T2), .056*np.cos(v*math.pi/2), .058*np.sin(v*math.pi/2)*np.sin(u*T2)], 1), 24, 8, lambda P_, n: mix('#5cae3c', '#c4ec70', ss(n[:, 1]+nz3(P_, 60)*.3, -.4, .9)), flip=True)
    def m(P_, n): r = np.hypot(P_[:, 0], P_[:, 2])/.058; a = np.arctan2(P_[:, 2], P_[:, 0]); return np.where((r > .86)[:, None], hexrgb('#fbffe4'), mix('#fbffe4', '#c8ec6c', ss(np.abs(np.sin(a*4)), .12, .3)))
    return fuse('chanh', [vo, grid('mat', lambda u, v: np.stack([v*.058*np.cos(u*T2), 0*u, v*.058*np.sin(u*T2)], 1), 48, [0, .3, .6, .84, .88, 1], m)], (0, 0, 0))
def binh(col, c2):   # bình rót có vòi về bên +x
    def f(): return sculpt('binh', [(lathe(curve([(0, 0), (.058, .0), (.085, .05), (.080, .11), (.050, .155), (.052, .19)], 3)+[(.040, .19), (.036, .155), (0, .15)]), lambda P_, n: np.where((np.abs(P_[:, 1]-.075) < .016)[:, None], hexrgb(c2), mix(col, '#ffffff', ss(n[:, 0]*-.5+n[:, 2]*.6+n[:, 1]*.3, .72, .96)*.6))), (tube([(.070, .085, 0), (.110, .135, 0), (.128, .178, 0)], .016, .011), col), (tube([(-.050, .165, 0), (-.115, .15, 0), (-.120, .09, 0), (-.078, .055, 0)], .011), c2)], .0052, tris_max=1400)
    return f
P('binh1')(binh('#6ab4dc', '#fffaf0')); P('binh2')(binh('#f6c040', '#fff6d8'))
def tia(col):
    def f(): return fuse('tia', [cone('t', (0, 0, 0), (0, -.20, 0), .009, .013, col, 10, 5)], pivot=(0, 0, 0))
    return f
P('tia1')(tia('#8fd4f2')); P('tia2')(tia('#ffd848'))
@P('thia', elev=30)
def f():   # thìa gỗ to; gốc ở giữa lòng thìa, cán hướng +x lên
    go = lambda P_, n: mix('#d8944c', '#f8cc8c', ss(n[:, 1]+nz3(P_*np.array([1, 4, 4]), 26, 2)*.4, -.4, .9))
    th = sculpt('thia', [(lathe([(0, -.040), (.050, -.030), (.078, .004), (.080, .014), (.070, .014), (.044, -.014), (0, -.020)]), go), (tube([(.070, .006, 0), (.15, .05, 0), (.34, .19, 0)], .015, .018), go), (ball((.355, .20, 0), .024), '#e8604c')], .0052, tris_max=1200)
    cuc = sculpt('cuc', [([ell((0, .022, 0), .054, .040, .050), ell((-.028, .036, .012), .030, .024, .028), ell((.026, .040, -.010), .030, .026, .028)], lambda P_, n: mix('#e8dcc4', '#fffef8', ss(n[:, 1], -.2, .8)))], .0046, tris_max=500, pivot=(0, 0, 0))
    return [th, cuc, disc('nuoc', .068, .008, lambda P_, n: np.tile(hexrgb('#fffbec'), (len(P_), 1)), pivot=(0, .008, 0))]
# ── khuôn đậu thật ở cảnh 4: hộp gỗ có khe, lót vải; vải phủ, nắp gỗ, hòn đá là ba món rời, món sau nhỏ hơn lòng khuôn
HX, HZ, HY = .235, .165, .165
@P('khuon', elev=34)
def f():
    v = []
    for s in (-1, 1):
        for y in (.045, .100, .155): v += [(box((0, y, s*HZ), HX+.012, .022, .011, .006), W_), (box((s*HX, y, 0), .011, .022, HZ+.012, .006), W_)]
        for q in (-1, 1): v.append((box((s*(HX+.004), .09, q*(HZ+.004)), .020, .092, .020, .008), '#c08850'))
    v += [(box((0, .010, 0), HX+.02, .010, HZ+.02, .005), '#c08850')]
    hop = sculpt('hop', v, .0068, tris_max=2300)
    vai = sculpt('vai', [([box((0, .182, s*(HZ+.001)), HX+.02, .008, .022, .006) for s in (-1, 1)]+[box((s*(HX+.001), .182, 0), .022, .008, HZ+.02, .006) for s in (-1, 1)]+[box((s*HX*.35, .148, HZ+.020), .075, .038, .006, .005, (0, 0, 4*s)) for s in (-1, 1)], lambda P_, n: mix('#e8eef4', '#ffffff', ss(nz3(P_, 30), -.4, .4)))], .0062, tris_max=1100)
    r = random.Random(3); L = [ell((HX*.88*(i/3-1)*.86, .132+r.uniform(0, .012), HZ*.86*(j/1.5-1)*.80), .050, .030, .048) for i in range(7) for j in range(4)]
    oc = sculpt('oc', [([box((0, .075, 0), HX-.016, .062, HZ-.016, .012)]+L, lambda P_, n: mix('#ece2cc', '#fffef8', ss(n[:, 1]+nz3(P_, 40)*.3, -.2, .8)))], .0072, tris_max=1300, pivot=(0, .02, 0))
    return [hop, vai, oc]
@P('khay', elev=40)
def f():   # khay xanh hứng nước
    k = sculpt('khay', [(box((0, .008, 0), .345, .008, .265, .006), '#3f86a4')]+[(box((0, .026, s*.262), .350, .022, .010, .008), '#5fa4c0') for s in (-1, 1)]+[(box((s*.342, .026, 0), .010, .022, .265, .008), '#5fa4c0') for s in (-1, 1)]+[(box((s*.17, .026, 0), .022, .010, .20, .006), W_) for s in (-1, 1)], .0076, tris_max=1100)
    return [k, huong(grid('nuoc', lambda u, v: np.stack([(u-.5)*.66, .0+0*u, (v-.5)*.50], 1), 8, 6, lambda P_, n: mix('#f6d060', '#fff0a8', ss(np.sin(P_[:, 0]*40+P_[:, 2]*22), .5, 1)*.7), wrap=False, flip=True))]
@P('vaiphu', elev=40)
def f():   # tấm vải gấp gọn
    return fuse('vai', [sculpt('a', [(box((0, .010, 0), HX-.030, .009, HZ-.026, .008), '#f6f9fc')], .0052, tris_max=300)]+[sculpt('b', [(box((s*.13, .012, 0), .012, .009, HZ-.028, .004), '#5fa4c8')], .0040, tris_max=140) for s in (-1, 1)], pivot=(0, 0, 0))
@P('nap', elev=34)
def f(): return sculpt('nap', [(box((0, .014, 0), HX-.030, .014, HZ-.026, .008), W_), ([box((s*.10, .038, 0), .020, .012, HZ-.045, .006) for s in (-1, 1)], '#c08850')], .0060, tris_max=900)
@P('da', elev=30)
def f():   # hòn đá ép, có quai dây
    return sculpt('da', [(ell((0, .068, 0), .118, .070, .090), DA('#8ea0bc', '#dce6f0')), (ring((0, .130, 0), .036, .011, 'z', 14), '#e8604c')], .0058, tris_max=900)
@P('dauphu', elev=34)
def f():   # thớt đậu phụ trắng cắt miếng, hành ngò rải lên
    v = [(box((0, .012, 0), .27, .012, .175, .01), wood('#d89c5c', '#a87040'))]
    for i in range(4):
        for j in range(2): v.append((box(((i-1.5)*.118, .062, (j-.5)*.145), .052, .038, .064, .010), lambda P_, n: mix('#efe4cc', '#fffffa', ss(n[:, 1]*.7+n[:, 2]*.4, -.1, .8))))
    return sculpt('dau', v+[([ell((.118*(k % 4-1.5)+.02*math.cos(k*2), .102, .145*(k//4 % 2-.5)+.02*math.sin(k*2)), .014, .005, .006, (0, k*50, 0)) for k in range(8)], '#5cae4c')], .0062, tris_max=2300)
@P('banhmi', elev=30)
def f():   # lát bánh mì mọc râu xanh cho lời hẹn chương sau
    bm = lambda P_, n: np.where((np.abs(n[:, 1]) < .5)[:, None], hexrgb('#c8803c'), hexrgb('#f8dca4'))
    moc = [([ell((x, .040, z), .030, .012, .026) for x, z in ((-.03, -.03), (.035, .02), (-.02, .055))], '#58a88c')]+[(cap((x+.012*math.cos(k), .045, z+.012*math.sin(k)), (x+.03*math.cos(k), .085+.01*(k % 3), z+.03*math.sin(k)), .0042), '#8cd0b0') for x, z in ((-.03, -.03), (.035, .02), (-.02, .055)) for k in range(5)]
    return sculpt('bm', [(box((0, .020, .02), .095, .018, .075, .02), bm), (ell((-.045, .020, -.055), .056, .018, .045), bm), (ell((.045, .020, -.055), .056, .018, .045), bm)]+moc, .0042, tris_max=1700)
# ── mô hình khổng lồ: 10 hạt đạm. Vị trí nghỉ = tấm lưới đã nắm tay; script dời ra chỗ trôi lơ lửng lúc đầu
DX, DY, RB = .50, .33, .135; NET = [(x*DX, DY) for x in (-1, 0, 1)]+[(x*DX, 0) for x in (-1.5, -.5, .5, 1.5)]+[(x*DX, -DY) for x in (-1, 0, 1)]; CY = .73; AN = math.atan2(DY, DX/2); HL = math.hypot(DX/2, DY)/2
SOI = lambda c0='#f6e4bc', c1='#fff8e4', c2='#e0bc80': lambda P_, n: mix(mix(c0, c1, ss(n[:, 1]*.7+n[:, 2]*.5, -.3, .9)), c2, ss(np.sin((n[:, 0]*.8+n[:, 1]*.6)*15+np.sin(n[:, 1]*5)*1.6), .62, .92)*.75)
MAT = lambda q: (q[0], q[1], q[2])
def than(c, s=1.):   # cuộn len có mặt cười, nhìn về phía bé
    x, y, z = c; ob = [sph('b', c, RB*s, SOI(), 16, 10)]; s = s*RB/.115
    for k in (-1, 1): ob += [sph('m', (x+k*.040*s, y+.018*s, z+.103*s), .0165*s, '#4a3440', 7, 5, 1.25, .5), sph('g', (x+k*.036*s, y+.026*s, z+.111*s), .0055*s, '#ffffff', 4, 4, 1, .5), sph('h', (x+k*.068*s, y-.016*s, z+.090*s), .015*s, '#ffa890', 6, 4, .7, .5)]
    ob.append(sculpt('c', [(tube([(x-.018*s, y-.018*s, z+.112*s), (x, y-.029*s, z+.112*s), (x+.018*s, y-.018*s, z+.112*s)], .0055*s), '#b04c48')], .0042*s, tris_max=48)); return ob
GOC = [a for a in np.linspace(0, T2, 17)[:-1] if min(abs((a-b+math.pi) % T2-math.pi) for b in (AN, math.pi-AN, math.pi+AN, T2-AN)) > .30]
def gai(c, s=1.):   # áo gai: vành gai quanh thân, chừa bốn hướng cho tay; vài gai phía trên trán
    x, y, z = c; g = lambda P_, n: mix('#e8583c', '#ffb48c', ss(np.hypot(P_[:, 0]-x, P_[:, 1]-y), RB*s, RB*1.55*s)); ob = []
    for a in GOC: ob.append(cone('g', (x+math.cos(a)*RB*.86*s, y+math.sin(a)*RB*.86*s, z), (x+math.cos(a)*RB*1.62*s, y+math.sin(a)*RB*1.62*s, z), .030*s, .003, g, 5))
    for a in (.55, 1.57, 2.6): ob.append(cone('g', (x+math.cos(a)*RB*.62*s, y+math.sin(a)*RB*.62*s, z+RB*.62*s), (x+math.cos(a)*RB*.98*s, y+math.sin(a)*RB*.98*s, z+RB*1.05*s), .024*s, .003, g, 5))
    return ob
def tay(c, s=1.):   # bốn cánh tay len chìa chéo, tới nửa đường gặp tay bạn
    x, y, z = c; ob = []; L = HL-.028
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        d = np.array([sx*math.cos(AN), sy*math.sin(AN), 0]); q = np.array([-d[1], d[0], 0])*sx*sy; p = [np.array(c)+d*(RB*.80+(L-RB*.80)*t)*s+q*.012*math.sin(t*math.pi*2)*s for t in np.linspace(0, 1, 4)]
        ob += [cone('t', p[i], p[i+1], .026*s, .026*s, SOI('#f0d8a4', '#fff0cc'), 6) for i in range(3)]; ob.append(sph('b', tuple(p[-1]), .036*s, lambda P_, n: mix('#ffb890', '#ffe0c4', ss(n[:, 1]+n[:, 2], -.4, 1)), 7, 5))
    return ob
OK = [((-1, 0), 'n'), ((1, 0), 'n'), ((-.5, 1), 'n'), ((.5, -1), 'n'), ((0, 0), 'b'), ((.5, 1), 'b'), ((-.5, -1), 'b')]   # ô lưới: nước (n) và giọt béo (b)
def bong(c, r, kind):
    x, y, z = c; col = (lambda P_, n: mix(mix('#8cd8f6', '#eefbff', ss(n[:, 1]*.6+n[:, 2]*.6, -.2, .9)), '#ffffff', ss(n[:, 0]*-.5+n[:, 1]*.6+n[:, 2]*.6, .90, .97))) if kind == 'n' else (lambda P_, n: mix(mix('#f0a020', '#ffd860', ss(n[:, 1]*.6+n[:, 2]*.6, -.2, .9)), '#fffbe0', ss(n[:, 0]*-.5+n[:, 1]*.6+n[:, 2]*.6, .90, .97)))
    return sph('o', c, r, col, 13, 8)
@P('dam', elev=4, azim=0)
def f():
    out = []
    for i, (x, y) in enumerate(NET):
        c = (x, CY+y, 0); out += [fuse(f'c{i}', than(c), pivot=c), fuse(f't{i}', tay(c), pivot=c), fuse(f'g{i}', gai(c), pivot=c)]
    for i, ((x, y), k) in enumerate(OK): c = (x*DX, CY+y*DY, 0); out.append(fuse(f'o{i}', [bong(c, .104 if k == 'n' else .085, k)], pivot=c))
    for i in range(5):   # giọt chua có mặt cười, bay phía trước tấm lưới
        c = (0, CY, .26); g = lambda P_, n: mix('#f0c814', '#fff88c', ss(n[:, 1]*.5+n[:, 2]*.6, -.2, .9))
        dr = grid('d', lambda u, v: np.stack([c[0]+np.interp(v, [0, .12, .3, .5, .7, .86, 1], [0, .050, .076, .070, .042, .018, 0])*np.cos(u*T2), c[1]+np.interp(v, [0, .12, .3, .5, .7, .86, 1], [-.080, -.068, -.028, .018, .062, .098, .125]), c[2]+np.interp(v, [0, .12, .3, .5, .7, .86, 1], [0, .050, .076, .070, .042, .018, 0])*np.sin(u*T2)], 1), 14, [0, .06, .12, .2, .3, .4, .5, .6, .7, .86, 1], g); huong(dr, c)
        m = [sph('m', (c[0]+k*.026, c[1]-.012, c[2]+.070), .010, '#4a3440', 7, 5, 1.2, .5) for k in (-1, 1)]+[sph('m', (c[0], c[1]-.036, c[2]+.066), .010, '#c85c30', 7, 4, .5, .5)]
        out.append(fuse(f's{i}', [dr]+m, pivot=c))
    return out
@P('tamep', elev=10)
def f():   # tấm ép: gốc ở mặt dưới; ván lọt lòng khuôn, trên là tảng đá tròn
    return sculpt('tam', [(box((0, .05, 0), 1.16, .05, .235, .02), W_), ([box((s*.70, .125, 0), .10, .03, .20, .015) for s in (-1, 1)], '#c08850'), (ell((0, .255, 0), .50, .165, .21), DA('#8ea0bc', '#dce6f0')), (tube([(-.13, .39, 0), (-.10, .50, 0), (.10, .50, 0), (.13, .39, 0)], .030), '#e8604c')], .018, tris_max=1800)
@P('suoi', elev=10)
def f():   # dòng nước vàng trong chảy từ máng xuống xô, dài .30
    return fuse('suoi', [cone('d', (0, 0, 0), (0, -.10, .035), .030, .034, '#ffd84c', 10, 3), cone('e', (0, -.10, .035), (0, -.215, .045), .034, .040, '#ffe07c', 10, 4)], pivot=(0, 0, 0))
@P('xoto', elev=30)
def f():
    return [sculpt('xo', [(lathe([(0, 0), (.158, 0), (.170, .165), (.150, .165), (.142, .02), (0, .02)]), '#5fa4c8'), (ring((0, .165, 0), .162, .012), '#fffaf0')], .0076, tris_max=1100), disc('nuoc', .136, .03, VANG, pivot=(0, .03, 0))]
# ── hình nhỏ cho Kính Mờ Bếp
@P('g_cuon', elev=0, azim=0)
def f(): return [fuse('a', than((0, 0, 0))+gai((0, 0, 0)))]
@P('g_tay', elev=0, azim=0)
def f(): return [fuse('a', than((0, 0, 0))+gai((0, 0, 0))+tay((0, 0, 0)))]
@P('g_luoi', elev=0, azim=0)
def f():
    L = [(-DX/2, DY/2), (DX/2, DY/2), (0, -DY/2), (-DX, -DY/2), (DX, -DY/2)]
    return [fuse('a', [o for x, y in L for o in than((x, y, 0))+tay((x, y, 0))]+[bong((x, y, 0), .10, k) for x, y, k in ((0, DY/2, 'n'), (-DX/2, -DY/2, 'b'), (DX/2, -DY/2, 'n'))])]
P.run()
