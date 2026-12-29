# đồ vật chương 16: hai chuông (đỏ sao, xanh lá), thẻ bay hai màu viền, bảng điểm, hành tinh vành khuyên, sao chổi, máy quay, súng pháo giấy, cúp hai quai, cánh tay Bé Dư
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
P = Props('/home/user/book/ch16/src/_raw/props')
KEM, DO, VANG, HONG, LAM, NGOC, TIM, MUC, XANH = '#fffaf0', '#e8604c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#a98ad6', '#3c3450', '#3f9c70'
def nhe(name, parts, res=.6, pivot=None, goc=40, jitter=.012):
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
Y = lambda a, b: (lambda Q, n: mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)))
def bongl(a, b): return lambda Q, n: mix(mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.4, .9)), '#ffffff', ss(n@np.array([-.45,.72,.53]), .93, .985)*.85)
def vg(y, R, r, n=40): return lathe([(R+r*math.cos(a), y+r*math.sin(a)) for a in np.linspace(0, 2*math.pi, 8)], n=n)
LA = [(0,-.5),(.20,-.30),(.29,-.02),(.22,.26),(0,.52),(-.22,.26),(-.29,-.02),(-.20,-.30)]

# ═════ chuông: đế cao .20, mặt đế có dấu đội; nap là vòm kèm núm, gốc ở đáy vòm (.23); loxo là lò xo dưới vòm, co lại lúc thường
def chuong(name, c0, c1, dau, k):
    @P(name)
    def f():
        de = nhe('de', [([lathe([(0,0),(.38,0),(.38,.05),(.33,.07),(.31,.19),(.35,.205),(.35,.23),(0,.23)], n=40)], Y('#dfd4ee', '#fffaf0')), ([vg(.055,.375,.018), vg(.225,.35,.016)], VANG), ([dau(.075, (0,.125,.330))], c1), ([dau(.055, (.26*q,.125,.205), q*52) for q in (-1,1)], c1)], .9)
        nap = nhe('nap', [([lathe(curve([(.300,0),(.300,.035),(.275,.10),(.20,.155),(.10,.180),(0,.185)],4), n=40)], bongl(c0, c1)), ([vg(.018,.305,.020)], KEM), ([cyl((0,.18,0), (0,.205,0), .030), ell((0,.215,0), .062,.030,.062)], bongl('#f0b03c','#ffe08a')), ([dau(.095, (0,.098,.268), 0, -38)], KEM)], .95, jitter=.006)
        nap.location = Vector(B((0,.232,0)))
        def lxf(U, V): a = V*2*np.pi*4.5; b = U*2*np.pi; r = .20+.016*np.cos(b); return np.stack([r*np.cos(a), .014+.2*V+.016*np.sin(b), r*np.sin(a)], 1)
        lx = grid('loxo', lxf, 7, 82, bongl('#8c9cbc','#f4f8ff')); lx.location = Vector(B((0,.225,0)))
        return [de, nap, lx]
def sao_(s, c, yaw=0, pit=0): return extr(star(s, s*.48), .018, c, (pit,yaw,0))
def la_(s, c, yaw=0, pit=0): return extr([(x*s*2.1, y*s*2.1) for x, y in LA], .018, c, (pit,yaw,-24))
chuong('chuongdo', '#e8604c', '#ff9a84', sao_, 1); chuong('chuongxanh', '#3f9c70', '#8ce0a8', la_, 1)

# ═════ thẻ phép chia: rộng .92, cao .54, hai cánh nhỏ; chữ vẽ lúc chạy ở mặt trước z .030. thea viền vàng cam, theb viền lam
def the(name, c0, c1, wing):
    @P(name)
    def f():
        th = nhe('than', [([box((0,0,0), .46,.27,.020,.05)], Y(c0, c1)), ([box((0,0,.010), .415,.225,.016,.03)], KEM), ([ell((q*.41,.225,.018), .034) for q in (-1,1)]+[ell((q*.41,-.225,.018), .034) for q in (-1,1)], VANG)], .8)
        ca = [nhe(n, [([ell((q*.075,.055,0), .095,.040,.012,(0,0,q*34)), ell((q*.085,.0,0), .085,.034,.012,(0,0,q*4)), ell((q*.062,-.048,0), .062,.028,.012,(0,0,-q*24))], Y(wing, '#fffdf6'))], .5) for n, q in (('canhA',1),('canhB',-1))]
        ca[0].location = Vector(B((.455,.03,-.004))); ca[1].location = Vector(B((-.455,.03,-.004))); return [th]+ca
the('thea', '#f0a04c', '#ffd070', '#ffe8b8'); the('theb', '#3c80a6', '#7cc4e0', '#cdeaf4')

@P('bang')
def f():      # bảng điểm bay: rộng 2.56, cao 1.36, gốc ở giữa; màn vẽ lúc chạy ở z .062; hai quạt nhỏ hai bên cho nó lơ lửng
    kh = nhe('khung', [([box((0,0,0), 1.28,.68,.045,.08)], Y('#3c5a94','#6f8ccc')), ([box((0,0,.032), 1.20,.60,.022,.03)], '#2f3a6c'), ([ell((q*1.28,y,.02), .05) for q in (-1,1) for y in (-.5,0,.5)], VANG)]+[([cap((q*1.26,.30,0), (q*1.50,.52,0), .028), cyl((q*1.50,.50,0), (q*1.50,.56,0), .05, n=14)], '#8c9cbc') for q in (-1,1)], .7)
    q_ = [nhe(n, [([ell((s*.13,0,0), .13,.012,.035) for s in (-1,1)], Y('#f0826c','#ffb49c')), ([ell((0,.012,0), .04,.03,.04)], VANG)], .5) for n in ('quatA','quatB')]
    for o, s in zip(q_, (-1,1)): o.location = Vector(B((s*1.50,.585,0)))
    return [kh]+q_

@P('hanhtinh')
def f():      # hành tinh vành khuyên, bán kính 1.12, gốc ở tâm. cau (dải kem đào), vanh (ba vòng)
    def dai(Q, n): y = Q[:,1]/1.12+.05*np.sin(Q[:,0]*3.4+Q[:,2]*2)+.05*nz3(Q, 2.2); t = np.sin(y*10.5)*.5+.5; c = mix('#f29a84', '#ffd8a8', ss(t, .2, .8)); c = mix(c, '#fff0d8', ss(np.sin(y*21+1), .55, .9)*.7); c = mix(c, '#e27c86', ss(-y, .55, .95)*.5); return mix(c, '#fff8ec', ss(n@np.array([-.5,.68,.53]), .5, 1.0)*.45)
    cau = nhe('cau', [([ell((0,0,0), 1.12)], dai)], 1.5, jitter=.006)
    def v(name, r0, r1, c0, c1):
        m = (r0+r1)/2; w = (r1-r0)/2; R_ = [r0, m-w*.34, m+w*.34, r1]; prof = [(r, .012) for r in R_]+[(r, -.012) for r in R_[::-1]]+[(r0, .012)]
        def fn(U, V): k = np.round(V*(len(prof)-1)).astype(int); r = np.array([p[0] for p in prof])[k]; y = np.array([p[1] for p in prof])[k]; a = U*2*np.pi; return np.stack([r*np.cos(a), y, r*np.sin(a)], 1)
        return grid(name, fn, 64, len(prof), lambda Q, n: mix(c0, c1, ss(-np.abs(np.hypot(Q[:,0],Q[:,2])-m), -w*.9, -w*.3)), flip=True)
    va = v('v1', 1.34, 1.56, '#8ccad8', '#d8f0f0'); vb = v('v2', 1.60, 1.76, '#ffd88c', '#fff4d0'); vc = v('v3', 1.80, 1.88, '#c4a4ec', '#ecdcfa'); o = fuse('vanh', [va, vb, vc]); o.name = 'vanh'; return [cau, o]

@P('saochoi')
def f():      # sao chổi bay về +x: đầu sao tròn có mặt cười, đuôi ba dải kéo về -x, chỗ nắm ở (-1.05,0,0)
    d = nhe('dau', [([extr([(x*(1), y) for x, y in star(.25,.155)], .16, (0,0,0)), ell((0,0,0), .18,.18,.13)], bongl('#ffc040','#ffe890')), ([ell((q*.062,.030,.118), .026,.034,.014) for q in (-1,1)], MUC), ([ell((q*.056,.042,.130), .009) for q in (-1,1)], '#ffffff'), ([ell((q*.105,-.020,.112), .026,.017,.010) for q in (-1,1)], '#ff9a84'), ([ell((0,-.040,.128), .030,.026,.010)], '#a8486c')], .8)
    def dai(name, y0, z, r0, c0, c1, L):
        def fn(U, V): x = -.12-(L-.12)*V; r = r0*(1-V)**.8+.010; b = U*2*np.pi; cy = y0*(1+.6*x/-L)+.035*np.sin(x*7+y0*20); return np.stack([x, cy+r*np.cos(b), z+r*np.sin(b)], 1)
        return grid(name, fn, 10, 18, lambda Q, n: mix(c0, c1, ss(-Q[:,0], .1, L)))
    t = fuse('duoi', [dai('t1', 0, 0, .105, '#fff0a8', '#ffd070', 1.18), dai('t2', .085, -.03, .06, '#ffb48c', '#f8a4b8', .98), dai('t3', -.085, -.03, .06, '#8cdce0', '#a8c4f4', 1.02), nhe('t4', [([ell((-1.10,0,0), .05)], '#fff6c8')], .6)]); t.name = 'duoi'; return [d, t]

@P('mayquay')
def f():      # máy quay phim ba bánh; dau xoay được, gốc ở (0,.72,0), ống kính về +z
    de = nhe('de', [([cyl((0,.10,0), (0,.66,0), .032, n=16)], '#8c9cbc'), ([cap((0,.14,0), (.17*math.sin(a),.055,.17*math.cos(a)), .022) for a in (0,2.09,4.19)], '#5c6d9c'), ([ell((.18*math.sin(a),.045,.18*math.cos(a)), .032,.045,.045) for a in (0,2.09,4.19)], '#4c4658')], .6)
    d = nhe('dau', [([box((0,.10,-.04), .105,.095,.16,.03)], Y('#4a88a6','#8ccad8')), ([cyl((0,.10,.11), (0,.10,.20), .070, .085, n=22)], '#4c4658'), ([ell((0,.10,.197), .068,.068,.022)], bongl('#6cb4d4','#d8f4fc')), ([cyl((-.0,.245,-.13), (.0,.245,-.09), .075, n=22)]+[cyl((0,.235,.00), (0,.235,.04), .062, n=20)], Y('#f0826c','#ffb49c')), ([ell((.075,.155,.115), .018)], '#ff5c48'), ([box((0,.0,-.04), .05,.02,.06,.01)], '#8c9cbc')], .7); d.location = Vector(B((0,.68,0))); return [de, d]

@P('phao')
def f():      # súng pháo giấy; nong xoay được, gốc (0,.26,0), miệng về +x hơi ngẩng
    de = nhe('de', [([box((0,.05,0), .16,.04,.13,.03)], Y('#8c80cc','#b4a8e8')), ([cap((0,.08,z), (0,.25,z), .035) for z in (-.11,.11)], VANG), ([cyl((x,.05,z-.015), (x,.05,z+.015), .055, n=18) for x in (-.12,.12) for z in (-.145,.145)], '#5c6d9c')], .6)
    n_ = nhe('nong', [([cyl((-.14,-.07,0), (.24,.14,0), .080,.115, n=26)], lambda Q, n: mix('#f0826c', KEM, ss(np.sin((Q[:,0]*.87+Q[:,1]*.5)*46), -.2, .2))), ([ell((-.15,-.075,0), .085)], VANG), ([cyl((.235,.137,0), (.255,.148,0), .130, n=26)], VANG), ([cyl((.252,.146,0), (.258,.150,0), .100, n=22)], '#6a4c7c')], .8); n_.location = Vector(B((0,.27,0))); return [de, n_]

@P('cup')
def f():      # cúp vàng hai quai, cao .52; quai trái có ngôi sao đỏ, quai phải có chiếc lá xanh
    V_ = bongl('#f0b03c', '#ffe48c'); q = lambda s: tube([(s*.17,.42,0),(s*.29,.44,0),(s*.335,.36,0),(s*.27,.27,0),(s*.12,.23,0)], .021)
    return nhe('cup', [([lathe(curve([(0,.0),(.13,.0),(.125,.045),(.05,.075),(.035,.14),(.09,.19),(.175,.28),(.195,.40),(.205,.50),(.185,.50),(.17,.40),(.13,.29),(0,.26)],3), n=36), q(-1), q(1)], V_), ([sao_(.085, (0,.375,.193), 0, -6)], KEM), ([sao_(.055, (-.335,.36,.022))], DO), ([la_(.048, (.335,.36,.022))], XANH)], .85, jitter=.006)

@P('taydu')
def f():      # một cánh tay bé xíu thò lên từ hố, dài .42, bàn tay tròn; gốc ở khuỷu dưới hố
    return nhe('tay', [([tube([(0,0,0),(.012,.14,.0),(-.008,.28,.0),(0,.37,0)], .042,.036)], Y('#9c80cc','#c8b0ec')), ([ell((0,.415,0), .062,.060,.045), ell((-.052,.40,.012), .024,.036,.022,(0,0,40)), ell((.040,.460,.008), .019,.032,.018,(0,0,-14)), ell((-.004,.470,.006), .019,.032,.018)], Y('#a98ad6','#dcc8f8'))], .8)
P.run()
