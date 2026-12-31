# đồ vật chương 8: Tuộc (bạch tuộc con, thiết kế riêng), tua mềm để uốn bằng mã, tay dài của Dẻo, cục bọt, giàn ống ba tầng, máy phun, đống quần áo, găng, dây phơi, xe bọt, biển bọt, chậu
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch08/src/_raw/props')
WD = '#e2b886'
KEM, SAN, VANG, HONG, LAM, NGOC, GO, TIM = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a98ad6'
R0 = np.random.default_rng(88)
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.015):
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
bong = lambda a, b, q=0.: (lambda Q, n: mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5+q, .9+q)))
bot_ = lambda Q, n: mix('#b4d8ec', '#ffffff', ss(n[:,1]*.75+n[:,2]*.45, -.75, .35))
# ═════ Tuộc
@P('tuoc')
def f():      # gốc: giữa đáy thân, nơi tám tay mọc ra. Mặt nhìn về +z
    def mau(Q, n):
        c = mix('#8f72c8', '#c9aef0', ss(n[:,1]*.55+n[:,2]*.55, -.6, .8)); c = mix(c, '#e6d6fb', ss(Q[:,2]*1.2-Q[:,1]*.35, .02, .19)*.75)
        for s in (-1,1): c = mix(c, '#f58fb0', ss(-np.hypot((Q[:,0]-s*.128)*1.0, (Q[:,1]-.150)*1.25), -.046, -.020)*(Q[:,2] > .03))
        for x, y in ((-.14,.33),(-.175,.27),(.15,.335),(.185,.275),(.115,.375)): c = mix(c, '#8f72c8', ss(-np.hypot(Q[:,0]-x, Q[:,1]-y), -.024, -.013)*(Q[:,2] > -.05)*.8)
        return c
    B0 = [ell((0,.235,0), .205,.205,.190), ell((0,.10,0), .155,.10,.145)]+[ell((.115*math.cos(a), .045, .108*math.sin(a)), .062,.052,.062) for a in np.linspace(.39, 6.67, 9)[:-1]]
    than = sculpt('than', [(B0, mau)], voxel=.010, tris_max=2300, clay_amp=.0010, ao=.18)
    E = [];
    mat = lambda s: [(ell((s*.076,.222,.168), .050,.061,.030,(0,s*18,0)), '#fffdf8'), (ell((s*.072,.218,.187), .034,.044,.020,(0,s*16,0)), '#2f2836'), (ell((s*.072-.011,.236,.2025), .0125,.0155,.007), '#ffffff'), (ell((s*.072+.013,.203,.204), .0065,.008,.005), '#cbb4f2')]
    mo = nhe('mo', mat(-1)+mat(1), .62)
    nham = nhe('nham', [(tube([(s*.076+.045*math.cos(t), .210+.030*math.sin(t), .194-.020*abs(math.cos(t))*(1 if 1 else 0)) for t in np.linspace(.25, 2.89, 9)], .0075), '#4a3a5c') for s in (-1,1)], .5)
    cuoi = nhe('cuoi', [(tube([(.040*math.cos(t), .165+.026*math.sin(t), .186) for t in np.linspace(3.34, 6.08, 9)], .0068), '#6a4478')], .5)
    ha = nhe('ha', [(ell((0,.140,.170), .034,.036,.022), '#8a3c5c'), (ell((0,.122,.182), .022,.014,.012), '#f58fa4')], .6)
    # mũ tắm chấm bi, dây nơ nhỏ
    cham = lambda Q, n: mix(mix('#e8b03c','#ffdc70', ss(n[:,1]*.6+n[:,2]*.5, -.4, .8)), '#fffaf0', (np.sin(np.arctan2(Q[:,0], Q[:,2])*7)*np.sin(Q[:,1]*62) > .45)*1.0)
    mu = nhe('mu', [(lathe([(.196,.300),(.203,.330),(.196,.368),(.168,.415),(.115,.452),(.05,.468),(0,.470)], (0,.006,-.012), (-8,0,0), n=30), cham), ([ell((.200*math.cos(a),.303+.022*math.sin(a),-.012+.196*math.sin(a)), .030,.023,.030) for a in np.linspace(0, 6.283, 19)[:-1]], KEM)], .62)
    return [than, mo, nham, cuoi, ha, mu]
@P('tua')
def f():      # một cái tua duỗi thẳng theo trục y từ 0 tới 1, nốt hút ở mặt +z; mã uốn theo đường cong
    r = lambda V: .058*(1-V)**.62*.80+.0165
    def ham(U, V): a = U*2*np.pi; rr = r(V)*np.where(V > .985, .72, 1); return np.stack([rr*np.cos(a), V, rr*np.sin(a)], 1)
    ong = grid('ong', ham, 9, np.concatenate([np.linspace(0,.975,54), [.99, 1.0]]), lambda Q, n: mix(mix('#8f72c8','#c9aef0', ss(n[:,0]*.3+n[:,1]*.2+np.abs(n[:,0])*0-n[:,2]*.6, -.7, .8)), '#fbd3e2', ss(n[:,2], .35, .75)), jitter=.0, flip=True)
    nut = nhe('nut', [([ell((s*r(np.array([v]))[0]*.36, v, r(np.array([v]))[0]*.90), r(np.array([v]))[0]*.30, .0105, r(np.array([v]))[0]*.22) for i, v in enumerate(np.linspace(.10,.94,19)) for s in ((-1,1)[i%2],)], '#fff1f4')], .16)
    return fuse('tua', [ong, nut])
@P('taydeo')
def f():      # tay Dẻo kéo dài: ống đen y 0..1, găng trắng từ y=1 trở lên là mét thật
    o = grid('o', lambda U, V: np.stack([.030*np.cos(U*6.2832), V, .030*np.sin(U*6.2832)], 1), 9, 66, lambda Q, n: mix('#2c2832','#5c5868', ss(n[:,0]*-.4-n[:,2]*.2+n[:,1]*.5, .1, .9)), jitter=0, flip=True)
    g = nhe('g', [([ring((0,1.0,0), .034, .014, n=14)], KEM), ([ell((0,1.055,0), .050,.055,.030), cap((-.032,1.085,0),(-.044,1.135,0),.0165), cap((-.004,1.095,0),(-.004,1.152,0),.0170), cap((.026,1.085,0),(.036,1.138,0),.0165), cap((.042,1.045,0),(.078,1.075,0),.0155)], bong('#d8d4e0','#ffffff'))], .5)
    return fuse('taydeo', [o, g])
@P('bot')
def f():      # một cốc bọt = một cục: nhiều bong bóng nhỏ, bán kính khoảng .05
    L = [((0,0,0),.034)]+[((.027*math.cos(a)*math.cos(b), .027*math.sin(b), .027*math.sin(a)*math.cos(b)), .021+.004*(i%2)) for i, (a, b) in enumerate([(0,.2),(1.25,-.2),(2.5,.25),(3.77,-.15),(5.0,.2),(1.6,1.2),(4.6,1.1),(3,-1.2)])]
    return nhe('bot', [([ell(c, r) for c, r in L], bot_)], .11)
# ═════ giàn ống: gốc giữa đáy; tâm x 0; miệng vòi hướng ra trước
XN = [(j-3.5)*.34 for j in range(8)]; X3 = [-1.02,-.34,.34,1.02]; X2 = [-.68,.68]; Y1, Y2, Y3, YN = 2.02, 1.665, 1.27, .95
@P('gian')
def f():
    O = []; V1 = [(0,Y1-.11)]; V2 = [(x,Y2-.115) for x in X2]; V3 = [(x,Y3-.105) for x in X3]
    # khung: hai cột, thanh ngang, giá ba tầng để cốc
    k = [([cap((s*1.46,.02,-.14),(s*1.46,2.02,-.14),.030) for s in (-1,1)]+[cap((-1.46,y,-.14),(1.46,y,-.14),.018) for y in (1.02,1.50)], LAM), ([box((s*1.46,.02,-.14),.09,.02,.09,.012) for s in (-1,1)], NGOC)]
    k += [(box((0,1.44,-.185),1.47,.80,.016,.02), '#fff4dc'), (box((0,1.44,-.172),1.42,.75,.012,.02), lambda Q, n: mix('#3f86a0', '#5fa8bc', ss(Q[:,1]+Q[:,0]*.12, .7, 2.2))), (box((0,.37,-.172),1.42,.30,.012,.02), '#5fa8bc')]
    k += [([box((0,y,0),1.44,.014,.115,.006) for y in (.115,.335,.555)], GO), ([box((s*1.40,.33,0),.022,.32,.11,.008) for s in (-1,1)], '#c49464')]
    # khớp nối, van
    khop = [ring((x,y,0), .040, .017, axis='y', n=16) for x, y in V1+V2+V3]
    k += [(khop, VANG)]
    nh = lambda x0, y0, x1, y1: [ring((x0+(x1-x0)*t, y0+(y1-y0)*t, 0), .036, .010, axis='y', n=12) for t in (.97,)]
    k += [([q for x in X2 for q in nh(0,Y1-.2,x,Y2+.12)]+[q for i, x in enumerate(X3) for q in nh(X2[i//2],Y2-.2,x,Y3+.10)], VANG)]
    k += [([cyl((x,YN+.075,0),(x,YN+.045,.0),.036,.046,n=14) for x in XN]+[cyl((x,YN+.045,0),(x,YN,0),.046,.034,n=14) for x in XN], SAN)]
    # bình chứa trên cùng: đáy, nắp
    k += [([box((0,Y1-.03,0),.47,.018,.10,.012)], SAN), ([box((0,Y1+.305,0),.49,.022,.115,.014)], SAN), ([box((s*.46,Y1+.135,0),.018,.165,.085,.008) for s in (-1,1)], VANG)]
    O.append(nhe('khung', k, .36))
    # ống kính: bầu, nhánh rẽ
    g = [box((0,Y1+.135,0),.445,.155,.075,.02), cyl((0,Y1-.04,0),(0,Y1-.20,0),.034,n=12)]
    def nhanh(x0,y0,x1,y1): m = (y0+y1)/2; return tube([(x0,y0,0),(x0+(x1-x0)*.35,y0-.055,0),(x0+(x1-x0)*.75,y0-.085,0),(x1,m-.035,0),(x1,y1,0)], .050)
    for x in X2: g += [nhanh(0,Y1-.18,x,Y2+.10), ell((x,Y2,0),.275,.135,.08), cyl((x,Y2-.10,0),(x,Y2-.20,0),.034,n=12)]
    for i, x in enumerate(X3): g += [nhanh(X2[i//2],Y2-.18,x,Y3+.08), ell((x,Y3,0),.195,.118,.075), cyl((x,Y3-.09,0),(x,Y3-.19,0),.034,n=12)]
    for j, x in enumerate(XN): g += [nhanh(X3[j//2],Y3-.17,x,YN+.07)]
    O.append(nhe('glassy', [(g, lambda Q, n: mix('#a8d8ee','#f2fbff', ss(n[:,1]*.5+n[:,2]*.5, -.6, .9)))], .45))
    for i, (x, y) in enumerate(V1+V2+V3): O.append(nhe(f'v{i+1}', [([cyl((x,y,.030),(x,y,.075),.030,n=14)], VANG), ([cap((x-.085,y,.082),(x+.085,y,.082),.0165)]+[ell((x+s*.085,y,.082),.026) for s in (-1,1)], SAN), ([ell((x,y,.098),.017,.017,.010)], KEM)], .6, pivot=(x,y,0)))
    O.append(nhe('phinh', [(ell((X3[2],Y3+.0,0),.21,.155,.135), lambda Q, n: mix('#a8d8ee','#ffffff', ss(n[:,1]*.5+n[:,2]*.6, -.5, .9)))], .8, pivot=(X3[2],Y3,0)))
    # bảng số trên bình
    for t in ('8','16','24'): O.append(fuse(f's{t}', [nhe('b', [(box((.76,Y1+.13,.02),.170,.115,.016,.02), KEM), (box((.76,Y1+.13,.030),.152,.098,.010,.016), LAM)], .5), chu('c', t, .215, .006, (.76,Y1+.060,.040), '#fff4dc')]))
    cc = ('#f0826c','#ffc84a','#8cc45c','#5ab0c8','#f29eb6','#a98ad6','#f6a278','#458a88')
    for q, y in enumerate((.569,.349,.129)): O.append(nhe(f'coc{q+1}', [(lathe([(0,0),(.060,0),(.074,.110),(.074,.118),(.066,.118),(.058,.080),(0,.075)], (x,y,.0), n=16), cc[j]) for j, x in enumerate(XN)]+[(tube([(x+.070,y+.092,0),(x+.106,y+.085,0),(x+.104,y+.045,0),(x+.064,y+.036,0)],.009), KEM) for x in XN], .42))
    return O
@P('mayphun')
def f():      # máy phun bọt tự chế của Mít: nồi tròn đồng hồ, loa phun, nắp nảy; gốc giữa đáy. Ống mềm dẫn lên bình bên phải (+x)
    than = nhe('than', [(lathe(curve([(.20,.16),(.33,.26),(.37,.52),(.33,.80),(.24,.90)],4), (0,0,0), n=30), lambda Q, n: mix(mix('#3f8a94','#8cd0cc', ss(n[:,1]*.4+n[:,2]*.5-n[:,0]*.3, -.5, .8)), '#ffe08a', (np.abs(Q[:,1]-.52) < .025)*1.0)),
        ([ring((0,.90,0),.245,.028,n=26), ring((0,.27,0),.325,.018,n=26)], VANG), ([cap((math.cos(a)*.25,.20,math.sin(a)*.22),(math.cos(a)*.31,.0,math.sin(a)*.28),.034) for a in (.7,2.44,3.84,5.58)], '#c49464'),
        (cyl((0,.66,.335),(0,.66,.372),.105,n=22), KEM), (ring((0,.66,.372),.105,.014,axis='z',n=22), SAN), ([box((.078*math.cos(a),.66+.078*math.sin(a),.374),.012,.004,.002,.001,(0,0,math.degrees(a))) for a in np.linspace(0,3.14,7)], '#4c4658'),
        ([ell((x,.40,.352),.030,.030,.018) for x in (-.13,0,.13)], SAN), ([ell((-.13,.40,.366),.012)], '#ffffff'),
        (tube([(.33,.62,-.04),(.50,.66,-.06),(.56,.95,-.08),(.52,1.40,-.10),(.58,1.85,-.10),(.80,2.12,-.08),(1.20,2.17,-.05),(1.57,2.15,-.02)], .052), lambda Q, n: mix('#e87c94','#ffc2d0', (np.sin(Q[:,1]*70+Q[:,0]*70) > 0)*.8)),
        ([cap((-.34,.50,.02),(-.48,.60,.05),.026)], VANG), (cyl((-.46,.585,.045),(-.60,.72,.09),.030,.11,n=18), VANG), (ell((-.595,.715,.088),.10,.10,.03,(0,-20,42)), '#8a5c4c')], .45)
    kim = nhe('kim', [(cap((0,.66,.380),(-.070,.66,.380),.007), SAN), (ell((0,.66,.382),.015,.015,.008), '#4c4658')], .5, pivot=(0,.66,.38))
    nap = nhe('nap', [(lathe(curve([(.252,.915),(.24,.96),(.15,1.02),(0,1.045)],3), (0,0,0), n=28), bong('#d8604c','#f8a08c')), (ell((0,1.085,0),.048), VANG), (ring((0,.925,0),.245,.018,n=26), KEM)], .7, pivot=(0,.92,0))
    return [than, kim, nap]
# ═════ quần áo
VAI = [('#f29eb6','#fcd0dc'),('#7ab4ec','#c0dcf8'),('#ffc84a','#ffe6a0'),('#8cc45c','#cce8a4'),('#f6a278','#ffd4b8'),('#a98ad6','#d8c4f4'),('#5ab0c0','#b0e0e4'),('#fff2dc','#ffffff')]
def soc(a, b, f=80, ax=1): return lambda Q, n: mix(a, b, ss(np.sin(Q[:,ax]*f), -.1, .1))
@P('dongdo')
def f():      # đống quần áo cao .72: 'duoi' vòng dưới, 'tren' chụp trên (rơi ra được); gốc giữa đáy, rỗng giữa để Vua đứng
    def cuc(L, name, seed):
        g = np.random.default_rng(seed); parts = []
        for i, (c, r, q) in enumerate(L):
            a, b = VAI[q % 8]; parts.append((ell(c, *r, rot=(0, float(g.uniform(0,180)), float(g.uniform(-24,24)))), soc(a, b, 70+20*(q%3), 1) if i % 3 == 0 else (lambda a, b: lambda Q, n: mix(a, b, ss(n[:,1]*.7+n[:,2]*.4+nz3(Q,16)*.5, -.4, .7)))(a, b)))
        return sculpt(name, parts, voxel=.014, tris_max=2100, clay_amp=.006, ao=.25)
    L1 = [((.24*math.cos(a), .10, .20*math.sin(a)), (.17,.115,.14), i) for i, a in enumerate(np.linspace(0,6.283,9)[:-1])]+[((.15*math.cos(a+.3), .26, .13*math.sin(a+.3)), (.16,.11,.13), i+3) for i, a in enumerate(np.linspace(0,6.283,7)[:-1])]
    L2 = [((.11*math.cos(a+.5), .42, .10*math.sin(a+.5)), (.15,.11,.13), i+1) for i, a in enumerate(np.linspace(0,6.283,6)[:-1])]+[((0,.56,0),(.16,.12,.14),4),((.05,.655,.01),(.10,.075,.09),1)]
    Rh = lambda y: np.interp(y, [0,.10,.26,.42,.56,.66,.75], [.40,.415,.34,.27,.19,.125,.03])
    def manh(nm, a0, a1, y0, y1, c, kieu, off=.022, ph=0.):      # một món đồ vắt trên đống: mảnh vải cong theo dáng đống, gợn sóng, mép dưới lượn
        def ham(U, V): a = a0+(a1-a0)*U; y = y0+(y1-y0)*V+.022*np.sin(U*13+ph)*(1-V); r = Rh(y)+off+.013*np.sin(U*19+ph)*(1.2-V); return np.stack([r*np.sin(a), y, r*.86*np.cos(a)], 1)
        g = hexrgb(c); h = mix(c, '#ffffff', np.array([.45]))[0]; t = hexrgb('#fff6e6')
        def mau(Q, n):
            q = mix(g, h, ss(n[:,1]*.6+n[:,2]*.4, -.4, .9)); an = np.arctan2(Q[:,0], Q[:,2]/.86)
            if kieu == 'soc': q = np.where((np.sin(Q[:,1]*78) > .1)[:,None], q, t)
            if kieu == 'doc': q = np.where((np.sin(an*26) > .1)[:,None], q, t)
            if kieu == 'cham': q = np.where((np.sin(an*24)*np.sin(Q[:,1]*70) > .5)[:,None], t, q)
            return q
        return grid(nm, ham, 22, 13, mau, wrap=False, jitter=.01, flip=True)
    ong = lambda pts, r, c, k=None: (tube(pts, r, r*.95), soc(c, '#fff6e6', 85, 0) if k else (lambda Q, n: mix(c, '#ffffff', ss(n[:,1]*.6+n[:,2]*.4, -.4, 1.4)*.5)))
    pt = lambda a, y, o=.03: ((Rh(y)+o)*math.sin(a), y, (Rh(y)+o)*.86*math.cos(a))
    D = [manh('m1',-1.15,-.25,.02,.30,'#5ab0c8','soc',ph=1), manh('m2',-.15,.72,.03,.33,'#f29eb6','cham',ph=2,off=.028), manh('m3',.62,1.5,.02,.29,'#ffc84a','tron',ph=3), manh('m4',-2.0,-1.1,.02,.30,'#8cc45c','doc',ph=4), manh('m5',1.45,2.4,.02,.3,'#a98ad6','soc',ph=5), manh('m6',-.62,.05,.24,.45,'#f6a278','tron',ph=.5,off=.034)]
    D.append(nhe('d', [ong([pt(-.85,.30),pt(-.95,.16,.05),pt(-1.05,.05,.09),pt(-1.2,.03,.16)],.040,'#7ab4ec'), ong([pt(.95,.27),pt(1.0,.14,.05),pt(.93,.045,.10),pt(.80,.04,.19)],.042,'#e8604c',1), ([ell(pt(.28,.10+.06*k,.045),.013,.013,.010) for k in range(3)], KEM), (box(pt(-.66,.13,.045),.036,.040,.007,.006,(0,-38,0)), '#fff6e6')], .5))
    T = [manh('n1',-1.2,-.05,.40,.62,'#f0826c','soc',ph=1,off=.03), manh('n2',-.2,.95,.42,.66,'#8cc45c','cham',ph=2,off=.036), manh('n3',.85,2.2,.40,.62,'#fff2dc','doc',ph=3), manh('n4',-2.5,-1.1,.40,.62,'#7ab4ec','tron',ph=4), manh('n5',-1.1,.9,.58,.745,'#ffc84a','tron',ph=5,off=.030)]
    T.append(nhe('d', [ong([pt(.55,.50,.035),pt(.75,.40,.07),pt(.82,.29,.10),pt(.78,.22,.15)],.034,'#a98ad6',1), ong([pt(-.45,.52,.035),pt(-.75,.44,.07),pt(-.95,.36,.11)],.033,'#fff2dc'), ([ell(pt(-.55+.0*k,.45+.05*k,.05),.011,.011,.009) for k in range(3)], LAM)], .5))
    return [fuse('duoi', [cuc(L1, 'x', 3)]+D), fuse('tren', [cuc(L2, 'y', 4)]+T, (0,.42,0))]
def tat(s=1.0, c=('#f0826c','#fff4dc'), f=85, name='tat'):      # một chiếc tất đứng, mũi về +x; gốc giữa lòng bàn chân
    ong = tube([(-.035*s,.215*s,0),(-.036*s,.15*s,0),(-.034*s,.085*s,0),(-.018*s,.042*s,0),(.03*s,.030*s,0),(.075*s,.030*s,0)], .034*s, .031*s)
    return [(ong, soc(c[0], c[1], f/s)), (ell((.078*s,.030*s,0),.030*s,.030*s,.032*s), c[0]), (ell((-.036*s,.036*s,0),.030*s,.032*s,.033*s), c[0]), (ring((-.035*s,.216*s,0),.032*s,.011*s,n=14), c[0])]
@P('tathoi')
def f():      # chiếc tất hôi vắt ngang vương miện; gốc ở chỗ vắt
    p = tube([(-.13,-.085,.045),(-.10,-.02,.05),(-.04,.022,.04),(.03,.024,.04),(.09,-.015,.05),(.115,-.075,.055),(.150,-.105,.060)], .026); return nhe('tathoi', [(p, soc('#8cb454','#e4ecb0',95,0)), (ell((.160,-.108,.061),.032,.026,.028), '#7c9c4c'), (ring((-.13,-.088,.045),.024,.009,n=12), '#7c9c4c'), ([tube([(x,.07+.03*k,.05) for k in ()] or [(x+.012*math.sin(k*1.6),.055+.022*k,.055) for k in range(6)], .0052) for x in (-.05,.05)], '#a8c45c')], .55)
@P('tatthua')
def f():      # chiếc tất thừa: tự đi; hai chấm vá tròn trông như má
    return nhe('tatthua', tat(1.35, ('#5a9cc8','#fff6e2'), 85)+[(ell((-.047,.17,.044),.013,.013,.006), VANG)], .62)
def gang(cx, y, z, c, s=1.0, up=True):      # găng tay treo cổ găng lên trên, ngón thò xuống. (cx,y) = mép cổ găng
    d = -1 if up else 1; q = lambda a, b: (cx+a*s, y+d*b*s, z); hi = mix(c, '#ffffff', np.array([.42]))[0]
    return [([ell(q(0,.115),.074*s,.075*s,.026*s), cap(q(-.050,.15),q(-.066,.215),.0215*s), cap(q(-.016,.165),q(-.020,.240),.0220*s), cap(q(.020,.165),q(.026,.236),.0220*s), cap(q(.052,.15),q(.072,.205),.0205*s), cap(q(.055,.10),q(.118,.128),.0215*s)], lambda Q, n: mix(hexrgb(c), hi, ss(n[:,1]*.5+n[:,2]*.5, -.5, .8))), (box(q(0,.030),.064*s,.034*s,.022*s,.012), KEM), (box(q(0,.052),.066*s,.007*s,.024*s,.004), c)]
GC = ('#f0826c','#ffc84a','#8cc45c','#5ab0c8','#f29eb6','#a98ad6','#f6a278','#4a88a6')
@P('rogang')
def f():      # giỏ mây có đúng tám chiếc găng bẩn vắt quanh miệng giỏ; gốc giữa đáy
    p = [(lathe([(0,.0),(.17,.0),(.21,.10),(.225,.21),(.205,.21),(.185,.06),(0,.05)], n=26), lambda Q, n: mix('#b08458','#ecc894', ss(np.sin(np.arctan2(Q[:,2],Q[:,0])*22)*np.sin(Q[:,1]*130), -.3, .5))), (ring((0,.212,0),.218,.017,n=26), '#c49464'), (tube([(-.215,.21,0),(-.17,.36,0),(0,.43,0),(.17,.36,0),(.215,.21,0)],.014), '#c49464')]
    obs = [nhe('ro', p, .7)]
    for i, c in enumerate(GC):
        x = (i-3.5)*.115 if i < 8 else 0; row = i % 2; g = nhe(f'g{i}', gang(0,0,0,c,.60), .5); a = (-84+i*24)
        M = Matrix.Translation(Vector(B((0,.222+.02*row,0)))) @ Matrix.Rotation(math.radians(a), 4, 'Z') @ Matrix.Translation(Vector(B((0,0,.236-.006*row)))) @ Matrix.Rotation(math.radians(8), 4, 'X'); g.data.transform(M); g.data.update(); obs.append(g)
    return fuse('rogang', obs)
@P('gangtua')
def f(): return [nhe(f'g{i}', gang(0,0,0,c,.62,up=False), .42) for i, c in enumerate(GC)]      # tám găng đeo ở đầu tám tay; gốc ở cổ găng, ngón hướng +y
@P('dayphoi')
def f():      # dây phơi dài 3.7 m giữa hai cột: tám chiếc găng, mỗi chiếc bốn cái kẹp (32). ga, gb = găng lẻ, chẵn, đung đưa riêng; day = dây và kẹp; gốc giữa đáy
    Y = 1.30; X = [(i-3.5)*.375 for i in range(8)]; sg = 1.22; yy = lambda x: Y-.035*(1-min(1,abs(x+.32)/2.08)**2)
    day = nhe('day', [(tube([(x, yy(x)+.012, 0) for x in np.linspace(-2.36,1.72,15)], .010), '#fff4dc')]+[([box((x+dx, yy(x)+.012, .008),.0105,.034,.017,.005)], '#e8604c' if k % 2 else '#ffc84a') for x in X for k, dx in enumerate((-.066,-.022,.022,.066))], .5)
    A = [nhe(n, [q for i, x in enumerate(X) if i % 2 == e for q in gang(x, yy(x)+.004, 0, GC[i], sg)], .55, pivot=(0,Y-.02,0)) for e, n in ((0,'ga'),(1,'gb'))]
    cot = nhe('cot', [([cap((q,0,0),(q,1.52,0),.036) for q in (-2.40,1.76)], '#e2b886'), ([ell((q,1.55,0),.055) for q in (-2.40,1.76)], SAN), ([cap((q,1.30,0),(q+d,1.30,0),.016) for q, d in ((-2.40,.14),(1.76,-.14))], '#c49464')], .6)
    return [day]+A+[cot]
@P('daytat')
def f():      # dây tất: bốn đôi, đôi nào ra đôi nấy; gốc giữa đáy, dây cao 1.05
    Y = 1.06; cc = [('#f0826c','#fff4dc'),('#7ab4ec','#fff4dc'),('#8cc45c','#fffaf0'),('#a98ad6','#ffe6f0')]; p = [(tube([(x, Y+.01-.03*(1-(x/1.3)**2), 0) for x in np.linspace(-1.3,1.3,11)], .009), '#fff4dc')]
    for i, c in enumerate(cc):
        for s in (-1,1):
            x = (i-1.5)*.60+s*.085; y0 = Y-.03
            p += [(tube([(x-.012,y0,0),(x-.012,y0-.07,0),(x-.010,y0-.14,0),(x+.004,y0-.185,0),(x+.045,y0-.200,0),(x+.080,y0-.200,0)], .031, .029), soc(c[0], c[1], 95)), (ell((x+.082,y0-.200,0),.028,.028,.029), c[0]), (box((x-.012,y0+.008,.012),.011,.030,.015,.004), VANG)]
    p += [([cap((s*1.34,0,0),(s*1.34,1.20,0),.030) for s in (-1,1)], GO), ([ell((s*1.34,1.22,0),.045) for s in (-1,1)], NGOC)]
    return nhe('daytat', p, .55)
@P('xebot')
def f():      # xe bọt của Mít: tám vòi, mỗi vòi năm cốc xếp thành cột = 40 cốc; gốc giữa đáy
    X = [(j-3.5)*.158 for j in range(8)]; p = [([box((0,.155,0),.70,.020,.14,.01)]+[box((0,.155+.150*k,-.02),.68,.008,.085,.004) for k in range(1,5)]+[box((s*.69,.60,-.02),.016,.46,.10,.006) for s in (-1,1)], GO), (box((0,1.09,-.02),.71,.060,.105,.02), '#5ab0c0'), (box((0,1.09,.088),.60,.030,.004,.004), '#fff4dc'),
        ([cyl((x,1.03,.0),(x,.985,.0),.020,.026,n=10) for x in X], SAN), ([ring((s*.50,.105,.165),.092,.018,axis='z',n=20) for s in (-1,1)], '#4c4658'), ([cyl((s*.50,.105,.155),(s*.50,.105,.178),.075,n=16) for s in (-1,1)], VANG), (tube([(.69,.75,0),(.86,.80,0),(.90,.80,0)],.018), '#c49464'),
        (cyl((-.25,1.15,-.02),(-.25,1.24,-.02),.10,.07,n=18), VANG), (ell((-.25,1.27,-.02),.085,.05,.085), SAN), (tube([(.10,1.15,-.02),(.12,1.28,-.02),(.26,1.30,-.02),(.32,1.20,-.02)],.024), HONG)]
    cc = [GC[j] for j in range(8)]
    for k in range(5): y = (.175 if k == 0 else .163)+.150*k; p += [(cyl((x,y,.01),(x,y+.062,.01),.040,.047,n=10), cc[j]) for j, x in enumerate(X)]; p += [([ell((x,y+.072,.01),.044,.030,.044) for x in X]+[ell((x+.016,y+.094,.02),.022) for x in X], bot_)]
    return nhe('xebot', p, .34)
@P('bien')
def f():      # khối bọt trào khắp phòng: mặt trên gồ ghề, mặt trước phồng; rộng 6.3, cao tới 0, gốc ở mặt trên giữa
    g = np.random.default_rng(5); L = []
    for i in range(66):
        x = -3.05+6.1*((i*.618)%1); z = -1.35+2.55*((i*.381+.07)%1); L.append((ell((x, -.11+g.uniform(-.05,.05), z), g.uniform(.26,.40), g.uniform(.16,.24), g.uniform(.24,.34)), 0))
    F = []
    for i in range(118):
        x = -3.05+6.1*((i*.618034+.31)%1); y = -.16-1.24*((i*.7548777)%1); r = g.uniform(.17,.34); F.append(ell((x, y, 1.10+g.uniform(-.09,.05)), r, r*g.uniform(.82,.98), .17))
    S = [ell((s*3.08, y, z), .20,.24,.26) for s in (-1,1) for y in (-.3,-.7,-1.1) for z in (-1.0,-.5,0,.5,.9)]
    return nhe('bien', [([q[0] for q in L]+F+S, lambda Q, n: mix(mix('#b4defa','#ffffff', ss(n[:,1]*.75+n[:,2]*.45, -.55, .6)), '#fbc8e6', ss(nz3(Q, 1.6), .15, .7)*.50)), (box((0,-.76,0),3.02,.66,1.08,.05), '#e4f1fa')], .34)
@P('chau')
def f():      # cái chậu giặt gỗ to vừa một người ngồi; gốc giữa đáy
    return nhe('chau', [(lathe([(0,0),(.30,0),(.40,.30),(.415,.31),(.36,.31),(.28,.05),(0,.05)], n=32), lambda Q, n: mix(mix('#c08a5c','#f0cc98', ss(n[:,2]*.5+n[:,1]*.4, -.4, .8)), '#8e6656', (np.abs(np.sin(np.arctan2(Q[:,2],Q[:,0])*9)) < .12)*.7)), ([ring((0,.10,0),.342,.016,n=32), ring((0,.235,0),.388,.016,n=32)], LAM), ([ring((s*.43,.27,0),.055,.014,axis='z',n=16) for s in (-1,1)], VANG)], .42)
@P('zz')
def f(): return [chu(f'z{i}', 'Z', q, .02, (.10*i+.02*i*i, .13*i, 0), c) for i, (q, c) in enumerate(((.10,'#5a9cc8'),(.13,'#7ab4ec'),(.17,'#a98ad6')))]
@P('banh')
def f(): return nhe('banh', [(ell((0,0,0),.085,.050,.055), lambda Q, n: mix('#c87c44','#f8cc84', ss(n[:,1]*.7+n[:,2]*.4, -.4, .8))), ([cap((x-.012,.044,-.02),(x+.012,.044,.028),.007) for x in (-.04,0,.04)], '#fff0c8'), ([ell((.080,.012,.02),.022,.024,.022)], '#fff4dc')], .6)
@P('matong')
def f(): return nhe('matong', [([ell((0,0,.0),.020,.026,.016), ell((.012,-.026,.004),.009,.016,.009), ell((-.012,-.020,.004),.007,.012,.008)], lambda Q, n: mix('#e89a24','#ffd868', ss(n[:,1]*.5+n[:,2]*.6, -.3, .8)))], .45)
# ═════ trang t6 · gấp khăn: máy gấp hai hàm, Mít gấp vuông, chậu và ghế gấp vuông, rổ khăn vo, khăn choàng của Tuộc, chồng khăn, mũi tên
@P('maygap')
def f():      # Máy Gấp Khăn: như cái miệng to, hàm trên có hai mắt sập xuống bàn; rộng 1.72 sâu .94, mặt bàn cao .43; gốc giữa đáy
    than = nhe('than', [(box((0,.25,0),.80,.125,.42,.05), lambda Q, n: mix('#3f8a94','#8cd0cc', ss(n[:,1]*.5+n[:,2]*.5, -.5, .8))), (box((0,.250,.418),.62,.088,.012,.02), '#fff4dc'), (box((0,.398,0),.86,.028,.47,.022), VANG), (box((0,.424,0),.80,.010,.42,.008), '#fff4dc'),
        ([ring((s*.60,.105,z),.080,.026,axis='z',n=20) for s in (-1,1) for z in (-.36,.40)], '#4c4658'), ([cyl((s*.60,.105,z-.018),(s*.60,.105,z+.022),.062,n=16) for s in (-1,1) for z in (-.36,.40)], SAN),
        ([ell((x,.250,.435),.040,.040,.020) for x in (-.50,.50)], SAN), ([cyl((s*.80,.44,-.47),(s*.88,.44,-.47),.050,n=14) for s in (-1,1)], SAN), (tube([(.80,.25,-.1),(.93,.25,-.1),(.93,.46,-.1)],.020), '#c49464'), (ell((.93,.50,-.1),.040), SAN)], .42)
    rang = [box((x,.418,.478),.046,.036,.018,.014) for x in np.linspace(-.72,.72,11)]
    tren = nhe('tren', [(box((0,.475,0),.86,.030,.47,.026), lambda Q, n: mix('#3f8a94','#8cd0cc', ss(n[:,1]*.5-n[:,1]*0+n[:,2]*.3, -.5, .8))), (box((0,.446,0),.80,.010,.42,.008), '#f29eb6'), (rang, '#fffdf8'), ([ring((0,.51,0),.15,.030,axis='y',n=20)], VANG), ([cap((-.55,.515,0),(-.30,.515,0),.022), cap((.30,.515,0),(.55,.515,0),.022)], SAN),
        ([ell((s*.34,.434,.12),.165,.014,.180) for s in (-1,1)], '#fffdf8'), ([ell((s*.30,.422,.09),.078,.012,.092) for s in (-1,1)], '#2f2836'), ([ell((s*.30-.03,.412,.125),.026,.008,.030) for s in (-1,1)], '#ffffff'), ([box((s*.34,.428,.325),.13,.012,.020,.010,(0,s*14,0)) for s in (-1,1)], '#4a88a6')], .42, pivot=(0,.44,-.47))
    return [fuse('than', [than, chu('c','Máy Gấp Khăn',.135,.006,(0,.215,.432),'#d8604c')]), tren]
LONG = lambda Q, n: mix('#8e5c38','#d29a62', ss(n[:,1]*.55+n[:,2]*.5, -.5, .8))
@P('mitvuong')
def f():      # Mít bị gấp thành miếng vuông: rộng .54 cao .54 dày .24, mặt ở nửa trên, yếm nửa dưới; 'duoi' quay quanh gốc đuôi, với tới 'nut' ở mép phải sau lưng
    def mau(Q, n):
        c = LONG(Q, n); y = mix('#2f8f88','#74cfc4', ss(n[:,1]*.55+n[:,2]*.5, -.5, .8)); d = (Q[:,1] < .235)*1.0; c = mix(c, y, d); c = mix(c, y, ((np.abs(np.abs(Q[:,0])-.185) < .030)&(Q[:,1] < .33))*1.0)
        c = mix(c, '#5a4030', (np.abs(Q[:,0]) < .006)*(Q[:,1] < .22)*.55); return mix(c, '#5a4030', (np.abs(Q[:,1]-.235) < .006)*.5)
    than = nhe('than', [([box((0,.27,z),.270,.268,.052,.050) for z in (-.066,.0,.066)], mau)], 1.5)
    mat = nhe('mat', [([ell((s*.098,.385,.118),.058,.066,.020) for s in (-1,1)], '#fffdf8'), ([ell((s*.092,.380,.132),.038,.047,.014) for s in (-1,1)], '#3f9a84'), ([ell((s*.090,.378,.140),.022,.028,.010) for s in (-1,1)], '#2f2836'), ([ell((s*.090-.012,.398,.147),.010,.012,.006) for s in (-1,1)], '#ffffff'),
        ([ell((s*.185,.315,.116),.036,.026,.010) for s in (-1,1)], '#f29a86'), (ell((0,.325,.130),.034,.024,.020), '#4c3428'), ([ell((s*.034,.292,.118),.046,.034,.020) for s in (-1,1)], '#f0d0a4'), ([box((s*.014,.252,.128),.0125,.020,.006,.004) for s in (-1,1)], '#fffdf8'),
        ([ell((s*.235,.530,0),.052,.052,.030) for s in (-1,1)], '#a06a40'), ([ell((s*.235,.532,.022),.030,.030,.014) for s in (-1,1)], '#f0b49c'),
        ([box((0,.560,.0),.150,.030,.095,.010), box((0,.600,0),.085,.028,.060,.010)], '#fff6e2'), ([ell((s*.185,.195,.122),.014,.014,.008) for s in (-1,1)], VANG),
        ([ell((-.045,.150,.128),.060,.036,.024,(0,0,14)), ell((.050,.135,.134),.060,.036,.024,(0,0,-12))], LONG), ([ell((-.292,.500,.0),.040,.066,.050,(0,0,28))], LONG), ([ell((-.318,.545,.0),.034,.026,.040,(0,0,28))], '#e8b890')], .6)
    mieng = nhe('mieng', [(tube([(.036*math.cos(t),.268+.016*math.sin(t),.134) for t in np.linspace(3.34,6.08,8)],.0055), '#5a3a30')], .5)
    mo = nhe('mo', [(ell((0,.246,.124),.040,.036,.016), '#7c3444'), (ell((0,.228,.134),.026,.014,.010), '#f58fa4'), ([box((s*.013,.270,.138),.0125,.014,.005,.004) for s in (-1,1)], '#fffdf8')], .6)
    duoi = nhe('duoi', [(ell((.480,.10,-.02),.180,.105,.030), lambda Q, n: mix('#6a4430', '#9c6a48', ss(np.sin((Q[:,0]+Q[:,1])*75)*np.sin((Q[:,0]-Q[:,1])*75), -.2, .3))), (cap((.255,.10,-.03),(.33,.10,-.03),.040), '#8e5c38')], .8, pivot=(.26,.10,-.03))
    nut = nhe('nut', [(cyl((.262,.420,-.02),(.296,.420,-.02),.074,n=20), VANG), (cyl((.294,.420,-.02),(.338,.420,-.02),.052,n=18), '#e8503c')], .6)
    return [than, mat, mieng, mo, duoi, nut]
@P('nutlung')
def f(): return nhe('nutlung', [(cyl((0,0,0),(0,0,-.030),.058,n=18), VANG), (cyl((0,0,-.028),(0,0,-.056),.040,n=16), '#e8503c')], .6)
@P('dogap')
def f():      # chậu và ghế đã gấp vuông: mỗi miếng .46 x .46 dày .13, gốc giữa đáy từng miếng
    go = lambda Q, n: mix(mix('#c08a5c','#f0cc98', ss(n[:,1]*.6+n[:,2]*.4, -.4, .8)), '#8e6656', (np.abs(np.sin((Q[:,0]+Q[:,2]*0)*34)) < .14)*.7)
    vien = lambda y, r=.232: [box((s*r,y,0),.012,.020,r+.012,.006) for s in (-1,1)]+[box((0,y,s*r),r+.012,.020,.012,.006) for s in (-1,1)]
    c = nhe('chau', [([box((0,.034,0),.225,.030,.225,.020), box((0,.096,0),.225,.030,.225,.020)], go), (vien(.096)+vien(.034), LAM), ([ring((.262,.096,.10),.048,.013,axis='z',n=16)], VANG), (tube([(-.12,.129,-.12),(.0,.131,-.02),(.12,.129,-.12)],.006), '#8e6656')], .5, pivot=(0,0,0))
    g = nhe('ghe', [*[([box(((k-2)*.090,y,0),.0445,.030,.222,.010) for y in (.034,.096)], ('#f0826c','#fff6e6')[k%2]) for k in range(5)], ([cap((-.20,.136,-.16),(.20,.136,.10),.017), cap((-.20,.140,.10),(.20,.140,-.16),.017), cap((.15,.065,.20),(.15,.065,.30),.018), cap((-.15,.065,.20),(-.15,.065,.30),.018)], WD)], .5, pivot=(0,0,0))
    return [c, g]
@P('ghe')
def f():      # ghế gỗ đệm sọc, cao .62; gốc giữa đáy
    return nhe('ghe', [([cap((s*.17,0,z),(s*.17,.27,z),.019) for s in (-1,1) for z in (-.15,.15)]+[cap((s*.17,.27,-.15),(s*.17,.62,-.19),.019) for s in (-1,1)]+[cap((-.17,.60,-.19),(.17,.60,-.19),.019)], WD), *[([box(((k-2)*.082,.29,0),.0405,.030,.185,.010), box(((k-2)*.066,.47,-.178),.0325,.085,.016,.008)], ('#f0826c','#fff6e6')[k%2]) for k in range(5)]], .5)
@P('khanvo')
def f():      # rổ của Vua: 'ro' rổ mây; 'vo' khăn vo tròn phồng khỏi miệng rổ
    ro = nhe('ro', [(lathe([(0,.0),(.17,.0),(.215,.12),(.235,.24),(.215,.24),(.190,.06),(0,.05)], n=26), lambda Q, n: mix('#b08458','#ecc894', ss(np.sin(np.arctan2(Q[:,2],Q[:,0])*22)*np.sin(Q[:,1]*120), -.3, .5))), (ring((0,.242,0),.228,.018,n=26), '#c49464')], .7)
    g = np.random.default_rng(21); P0 = [ell((0,.36,0),.205,.150,.195)]+[ell((.150*math.cos(a), .385+.045*math.sin(a*2.3), .140*math.sin(a)), .105+.02*(i%2),.070,.050,(g.uniform(-30,30),math.degrees(-a)+30,g.uniform(-40,40))) for i, a in enumerate(np.linspace(0,6.283,9)[:-1])]+[ell((.03,.50,.02),.10,.05,.07,(0,40,20)), ell((-.06,.49,.05),.07,.05,.05,(10,-30,-20))]
    m = lambda Q, n: mix(mix('#d8708c','#fbc0cc', ss(n[:,1]*.6+n[:,2]*.4+nz3(Q,16)*.6, -.5, .8)), '#fff6e6', (np.sin(Q[:,0]*62+nz3(Q,6))*np.sin(Q[:,1]*62)*np.sin(Q[:,2]*62+1) > .30)*1.0)
    vo = sculpt('vo', [(P0, m)], voxel=.011, tris_max=2600, clay_amp=.008, ao=.3)
    tua = nhe('t', [([ell((.246*math.sin(q),.21-.02*k,.246*math.cos(q)),.075,.090,.022,(6,math.degrees(q),8)) for k, q in enumerate((.35,-.75))], m)], .7)
    return [ro, fuse('vo', [vo, tua], (0,.20,0))]
@P('khanchoang')
def f():      # khăn choàng hồng san hô chấm vàng quấn quanh cổ Tuộc; gốc = gốc của Tuộc (chưa phóng CO)
    m = lambda Q, n: mix(mix('#d8607c','#f8a4b0', ss(n[:,1]*.6+n[:,2]*.5, -.5, .8)), '#ffd24a', (np.sin(np.arctan2(Q[:,0],Q[:,2])*15)*np.sin(Q[:,1]*70) > .42)*1.0)
    q = [ell((.212*math.sin(a), .085+.012*math.sin(a*3), .195*math.cos(a)), .060,.048,.052, (0,math.degrees(a),0)) for a in np.linspace(0,6.283,17)[:-1]]
    ch = [ell((.13,.075,.215),.055,.050,.040), cap((.13,.06,.225),(.175,-.035,.275),.040), cap((.13,.06,.225),(.075,-.045,.280),.036)]
    return sculpt('khanchoang', [(q+ch, m)], voxel=.009, tris_max=2400, clay_amp=.002, ao=.2)
@P('chongkhan')
def f():      # chồng khăn đã gấp trên mặt ghế thấp: k48, k56, k64, k72 hiện dần
    O = [nhe('ke', [(box((0,.13,0),.25,.020,.23,.014), WD), ([cap((s*.19,0,z),(s*.17,.12,z*.9),.022) for s in (-1,1) for z in (-.17,.17)], '#c49464')], .5)]
    for i, (t, a, b, n) in enumerate((('k48','#fff2dc','#4a9cc8',6),('k56','#8cc8b4','#fff6e6',7),('k64','#b9a4e4','#fff0a8',8),('k72','#ffd878','#e8705c',9))):
        y = .152+.086*i; O.append(nhe(t, [([box((0,y+.021+.040*k,0),.195,.0205,.180,.018) for k in (0,1)], a), ([ell(((k%5-2)*.075, y+.021+.040*(k//5), .180),.018,.013,.004) for k in range(10)], b)], .5))
    return O
@P('muiten')
def f():      # mũi tên cong nằm trên khăn, chỉ sang trái (-x), dài .62; gốc giữa
    return nhe('muiten', [(tube([(.30*math.cos(a), .02+.20*math.sin(a), 0) for a in np.linspace(.12,2.62,12)], .030), SAN), (cyl((-.250,.135,0),(-.345,-.030,0),.080,.0,n=16), SAN)], .6)
@P('deovuong')
def f():      # Dẻo bị gấp làm tám: miếng vuông .64 dày .17 nằm ngửa (mặt hướng +y, đỉnh đầu về -z), tay chân gấp gọn, bốn sợi lạt xanh như bánh chưng; mặt là ảnh mặt thật của Dẻo do mã dán; gốc giữa đáy
    den = lambda Q, n: mix('#2c2832','#66627a', ss(n[:,1]*.55-n[:,2]*.3-n[:,0]*.2, .1, 1.0))
    than = nhe('than', [([box((0,.046,0),.318,.040,.318,.034), box((0,.126,0),.318,.040,.318,.034)], den)], 1.2)
    lat = [box((s*.215,.168,0),.013,.006,.322,.004) for s in (-1,1)]+[box((0,.170,s*.215),.322,.006,.013,.004) for s in (-1,1)]+[box((s*.215,.085,q*.320),.013,.086,.006,.004) for s in (-1,1) for q in (-1,1)]+[box((q*.320,.085,s*.215),.006,.086,.013,.004) for s in (-1,1) for q in (-1,1)]
    lo = [tube([(0,.13,-.31),(.02,.15,-.37),(.055,.16,-.40),(.03,.17,-.44),(-.03,.16,-.43),(-.01,.16,-.49),(.04,.17,-.50)], .014)]
    do_ = nhe('do', [(lat, '#7cba54'), (lo, '#2c2832'), ([box((0,.176,.236),.125,.010,.018,.008), ell((0,.180,.268),.046,.012,.034)], '#f59a3c'),
        ([ell((s*.125,.186,.270),.060,.026,.038,(0,s*24,0)) for s in (-1,1)]+[cap((s*.10,.194,.245),(s*.066,.194,.268),.016) for s in (-1,1)], lambda Q, n: mix('#d8d4e0','#ffffff', ss(n[:,1]*.6+n[:,2]*.5, -.5, .9))),
        ([ell((s*.250,.100,.350),.075,.052,.060,(0,s*20,0)) for s in (-1,1)], lambda Q, n: mix('#e87a28','#ffb05c', ss(n[:,1], -.4, .8)))], .55)
    return fuse('deovuong', [than, do_])
if __name__ == '__main__': P.run()
