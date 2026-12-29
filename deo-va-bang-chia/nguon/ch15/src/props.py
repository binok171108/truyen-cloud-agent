# đồ vật chương 15: cây sồi, hạt dẻ, tai gấu, sóng gầm và chữ Gừ, chín cái bát, dâu, muôi, nồi, chuông, cánh cửa có vết chân gấu, bàn gỗ lát, bánh mật, đĩa cá, rổ dâu
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch15/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, GODAM = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a8785c'
GOLD = metal('#f0b83c', '#fff2b4', '#c08434')
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.015, ao=0):
    obs = []
    for prims, col, *rr in parts:
        claylib.RES = rr[0] if rr else res; bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=ao, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
Y = lambda c, d, a=-.6, b=.7: (lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, a, b)))
van = lambda c, d, ax=0, f=26: (lambda P, n: mix(c, d, ss(nz3(P*np.array([.25 if ax == 0 else 1, 1 if ax != 1 else .25, 1]), f, 5, 2), .0, 1.0)*.55))

# ═══ rừng sồi
@P('soi')
def f():      # cây sồi thu: 'than' đứng yên, 'tan' rung (gốc ở chạc cây)
    r = np.random.default_rng(15)
    than = nhe('than', [([cap((0,.05,0),(.04,1.1,0),.30,.21), cap((.04,1.1,0),(-.02,1.95,.0),.21,.17), cap((.02,1.45,0),(.62,2.15,.06),.12,.07), cap((.02,1.60,0),(-.60,2.25,.02),.12,.07)]+[cap((0,.16,0),(.46*math.cos(a),-.02,.40*math.sin(a)),.17,.05) for a in (.2,1.2,2.2,3.1,4.2,5.4)], lambda P, n: mix('#a08070', '#dcb490', ss(n[:,0]*-.3+n[:,2]*.6+nz3(P*np.array([1,.2,1]), 9, 3, 2)*.7, -.5, 1.0))), (ell((.05,.98,.245), .085,.11,.03), '#6e5048'), (ell((.05,.98,.262), .058,.080,.02), '#54404a')], .7)
    C = [(0,2.75,0,.95,.72,.8),(-.85,2.48,.05,.66,.50,.6),(.88,2.50,.05,.68,.52,.6),(-.42,3.18,.0,.66,.52,.6),(.50,3.22,-.02,.66,.52,.6),(0,2.32,.38,.62,.40,.42),(-.62,2.22,.30,.42,.30,.34),(.66,2.22,.30,.42,.30,.34)]
    la = lambda P, n: mix(mix('#dc8c54', '#f6b058', ss(n[:,1]+nz3(P, 5, 2, 2)*.55, -.7, .5)), '#ffe084', ss(n[:,1]*.8+n[:,2]*.25+nz3(P, 7, 8, 2)*.5, .35, 1.25))
    tan = sculpt('tan', [([ell(c[:3], *c[3:]) for c in C], la)], .060, tris_max=2600, clay_amp=.030, ao=.35)
    q = nhe('q', [([ell((x,y,z), .040,.052,.040) for x,y,z in ((-.55,2.02,.60),(-.12,1.98,.76),(.30,1.98,.74),(.72,2.04,.56),(-.86,2.14,.48))], '#c8804c'), ([ell((x,y+.035,z), .046,.026,.046) for x,y,z in ((-.55,2.02,.60),(-.12,1.98,.76),(.30,1.98,.74),(.72,2.04,.56),(-.86,2.14,.48))], '#8a6048')], .3)
    o = fuse('tan', [tan, q]); set_pivot(o, (0,1.9,0)); return [than, o]
@P('hatde')
def f(): return nhe('hatde', [([ell((0,0,0), .044,.054,.044), cap((0,-.045,0),(0,-.064,0),.012,.003)], lambda P, n: mix('#c07a44', '#f4c07c', ss(n[:,2]*.6+n[:,1]*.4-n[:,0]*.3, .1, 1))), ([ell((0,.030,0), .052,.030,.052), cap((0,.05,0),(.006,.078,0),.008,.006)], lambda P, n: mix('#8a5e44', '#b88860', ss(np.sin(P[:,0]*190)*np.sin(P[:,2]*190)+n[:,1]*.4, -.3, .8)))], .5)
@P('taigau')
def f():      # băng đô tai gấu; gốc ở tâm đầu, vòng băng bán kính .100
    R = .100; o = [([cap((R*math.sin(a), R*math.cos(a), 0), (R*math.sin(b), R*math.cos(b), 0), .0095) for a, b in zip(np.linspace(-1.75,1.75,13)[:-1], np.linspace(-1.75,1.75,13)[1:])], '#f0826c')]
    for s in (-1,1): c = (s*.082, .098, 0); o += [(ell(c, .046,.046,.022), Y('#c8946a','#a87450')), (ell((c[0],c[1]-.002,.013), .029,.029,.014), '#ffd0b8')]
    return nhe('taigau', o, .62)
for k, (t, sz, c, hi) in enumerate((('Gừ!', .30, '#ffe9a0', '#fffbe8'), ('gừ.', .11, '#3f8fa8', '#a8dce8'), ('GỪ Ừ Ừ!', .38, '#ffe08a', '#fffbe8'))):
    def f(t=t, sz=sz, c=c, hi=hi, k=k): return chu('chu', t, sz, sz*.20, (0,-sz*.35,0), lambda P, n: np.where((n[:,2] > .5)[:,None], mix(c, hi, ss(P[:,1], -sz*.2, sz*.7)), hexrgb(['#d85c40','#fff6e2','#d84c3c'][k])), lung=True)
    P(f'gu{k+1}')(f)
@P('song')
def f():      # sóng gầm: ba vành cung, toả về +x
    return [nhe('v%d' % (i+1), [(tube([(R*math.cos(a), R*math.sin(a), 0) for a in np.linspace(-.72,.72,11)], [.016,.022,.028][i]), c)], .5) for i, (R, c) in enumerate(((.16,'#ffe08a'),(.27,'#f8b458'),(.40,'#f0826c')))]

# ═══ bát, dâu, muôi
def bat(r, h, c, d, vien, hoa=None):
    pr = [(0,0),(r*.46,0),(r*.50,h*.10),(r*.86,h*.42),(r*1.0,h*.82),(r*.99,h),(r*.90,h),(r*.89,h*.80),(r*.70,h*.40),(0,h*.30)]
    o = [(lathe(curve(pr, 2), n=30), lambda P, n: np.where((P[:,1] > h*.93)[:,None], hexrgb(vien), np.where(((np.hypot(P[:,0],P[:,2]) < r*.905) & (P[:,1] > h*.32) & (n[:,1] > -.2) & ((P[:,0]*n[:,0]+P[:,2]*n[:,2]) < 0))[:,None], hexrgb('#fff4e0'), mix(d, c, ss(n[:,1]*.5+n[:,2]*.6+.2, -.6, .7)))))]
    if hoa == 'cham': o += [([ell((r*.955*math.sin(a), h*.62, r*.955*math.cos(a)), .018*r/.15,.018*r/.15,.010) if 0 else ball((r*.94*math.sin(a), h*.62, r*.94*math.cos(a)), .015*r/.15) for a in np.linspace(0,6.283,13)[:-1]], vien, .28)]
    if hoa == 'chan':      # vết chân gấu trước bụng bát
        z = lambda x, y: math.sqrt(max(0, (r*.965)**2-x*x)); q = r/.29
        o += [([ell((0,h*.50,z(0,0)-.012), .052*q,.040*q,.020)]+[ell((x*q,h*.50+y*q,z(x*q,0)-.010), .017*q,.021*q,.014) for x, y in ((-.060,.040),(-.022,.064),(.022,.064),(.060,.040))], vien, .45)]
    return o
chao = lambda r, y: (lathe([(r,y-.01),(r,y),(r*.72,y+.008),(0,y+.012)], n=28), lambda P, n: mix('#f8e2b4', '#fff6dc', ss(nz3(P, 30, 4, 2), -.4, .7)))
BATO = [('batto', .290, .255, '#f0907a', '#cc6a58', '#fff2dc', 'chan'), ('batvua', .178, .135, '#6cb0b4', '#468a90', '#fff2dc', 'cham'), ('batbe', .138, .100, '#f6c25c', '#d8983c', '#fffaf0', None),
        ('bat1', .155, .115, '#8cb8dc', '#5a88b4', '#fffaf0', None), ('bat2', .155, .115, '#f4a8b8', '#cc7c90', '#fffaf0', 'cham'), ('bat3', .155, .115, '#a4c878', '#7a9c54', '#fff2dc', None), ('bat4', .155, .115, '#d8a878', '#a87c54', '#fff2dc', 'cham'), ('bat5', .155, .115, '#b8a4dc', '#8c78b4', '#fffaf0', None), ('bat6', .150, .110, '#f4b088', '#cc8058', '#fffaf0', None)]
for ten, r, h, c, d, v, ho in BATO:
    def f(ten=ten, r=r, h=h, c=c, d=d, v=v, ho=ho):
        b = nhe('bat', bat(r, h, c, d, v, ho), .8, jitter=.008); k = nhe('chao', [chao(r*.915, h*.80)], .8)
        return [b, k] if ten == 'batto' else fuse('bat', [b, k])
    P(ten)(f)
def dau(c=(0,0,0), s=1.0, lech=0):
    x, y, z = c; r = .040*s
    return [(lathe([(0,-r),(r*.42,-r*.90),(r*.80,-r*.50),(r,r*.05),(r*.95,r*.50),(r*.62,r*.88),(0,r*1.0)], (x,y,z), n=22), lambda P, n: mix('#d8404c', '#ff8a84', ss(n[:,1]*.5+n[:,2]*.5-n[:,0]*.3+nz3(P, 110, 3)*.35, -.2, 1.05))), ([ell((x+r*1.0*math.sin(a+lech)*.96, y+r*.18*(1 if i%2 else -1), z+r*1.0*math.cos(a+lech)*.96), r*.10,r*.13,r*.10) for i, a in enumerate(np.linspace(0,6.283,8)[:-1])], '#ffe0a0', .16), ([ell((x+r*.42*math.sin(a+lech), y+r*.95, z+r*.42*math.cos(a+lech)), r*.36,r*.12,r*.36) for a in (0,1.26,2.51,3.77,5.03)]+[cap((x,y+r*.9,z),(x+r*.2,y+r*1.42,z),r*.13,r*.10)], '#64b84a', .22)]
@P('dau')
def f(): return nhe('dau', dau(), .42)
@P('nam')
def f(): return nhe('nam', sum((dau((.050*math.sin(a), 0, .050*math.cos(a)), 1, a) for a in (0,2.094,4.189)), []), .42)
@P('la')
def f():      # khay lá sồi to: chỗ đặt mười tám quả dâu
    o = extr([(-.42,0),(-.33,.10),(-.30,.17),(-.18,.15),(-.10,.21),(.04,.17),(.14,.21),(.24,.15),(.34,.12),(.42,.03),(.50,.01),(.50,-.01),(.42,-.03),(.34,-.12),(.24,-.15),(.14,-.21),(.04,-.17),(-.10,-.21),(-.18,-.15),(-.30,-.17),(-.33,-.10)], .016, (0,.010,0), (-90,0,0))
    return nhe('la', [(o, lambda P, n: mix('#dc8c3c', '#f8c464', ss(nz3(P, 9, 2, 2)+n[:,1]*.3, -.4, 1))), ([cap((-.36,.020,0),(.56,.020,0),.007,.010)]+[cap((x,.020,0),(x-.08,.019,s*.13),.005,.003) for x in (-.16,.02,.20) for s in (-1,1)], '#c47838')], .5)
@P('muoi')
def f():      # muôi gỗ: tâm lòng muôi ở gốc, cán chếch về sau bên phải
    return nhe('muoi', [(lathe([(0,-.050),(.055,-.046),(.092,-.012),(.098,.012),(.088,.012),(.080,-.008),(.045,-.032),(0,-.036)], n=22), van('#e4b880','#b88858')), (cap((.070,.004,-.040),(.30,.215,-.170),.016,.013), van('#d8a870','#b88858')), (ball((.31,.224,-.176), .022), SAN)], .7)

# ═══ nồi, chuông, cửa, bàn
@P('noi')
def f():      # nồi không hai quai: miệng ngửa lên, gốc ở đáy
    p = lathe([(0,0),(.135,0),(.158,.020),(.165,.10),(.165,.175),(.178,.180),(.178,.192),(.152,.192),(.150,.10),(.140,.022),(0,.018)], n=32)
    return nhe('noi', [(p, lambda P, n: np.where((P[:,1] > .177)[:,None], hexrgb('#fff2dc'), np.where(((np.hypot(P[:,0],P[:,2]) < .1525) & (P[:,1] > .012))[:,None], hexrgb('#e8e0d0'), mix('#3c80a6', '#7cbcd8', ss(n[:,0]*-.4+n[:,2]*.6+n[:,1]*.3, -.4, 1.0))))), ([tube([(s*.160,.135,-.050),(s*.205,.140,-.040),(s*.215,.140,0),(s*.205,.140,.040),(s*.160,.135,.050)], .013) for s in (-1,1)], '#fff2dc'), ([ball((.166*math.sin(a),.060,.166*math.cos(a)), .013) for a in np.linspace(0,6.283,13)[:-1]], '#fff2dc', .28)], .75)
@P('chuong')
def f():      # chuông cửa treo trên giá gỗ; 'qua' lắc (gốc ở móc)
    gia = nhe('gia', [([box((0,.06,-.02), .035,.12,.018,.008), box((.09,.13,0), .11,.018,.020,.008), cap((.01,.02,0),(.13,.12,0),.012)], van('#b88860','#8e6656'))], .5)
    qua = nhe('qua', [(lathe(curve([(0,-.045),(.030,-.050),(.056,-.085),(.066,-.150),(.092,-.185),(.080,-.188),(.054,-.150),(.040,-.090),(0,-.075)], 2), (.16,.125,0), n=22), GOLD), (ring((.16,.095,0), .016,.006,'z',12), GOLD), (ball((.16,-.068,0), .024), '#c08838'), ([cap((.16,-.08,0),(.16,-.26,0),.006), ell((.16,-.29,0), .020,.036,.020)], SAN)], .6, pivot=(.16,.110,0))
    return [gia, qua]
W_, H_, HV = 1.79, 1.06, .76      # cửa vòm: rộng, cao phần thẳng, cao phần vòm
vom = lambda x, w=W_/2: H_+HV*math.sqrt(max(0, 1-(x/w)**2))
@P('cua')
def f():      # cánh cửa: 'canh', bản lề ở mép phải (gốc), cánh nằm về -x
    c = -W_/2; q0 = np.linspace(-W_/2+.02, W_/2-.02, 15); O0 = (extr([(c-W_/2+.02,.035),(c+W_/2-.02,.035)]+[(c+x, vom(x)-.045) for x in q0[::-1]], .036), '#3f8490'); xs = np.linspace(-W_/2+.025, W_/2-.025, 8); O = []
    for i, (a, b) in enumerate(zip(xs[:-1], xs[1:])):
        q = np.linspace(a+.004, b-.004, 5); O.append((extr([(c+a+.004,.03),(c+b-.004,.03)]+[(c+x, vom(x)-.035) for x in q[::-1]], .060), Y(['#5fa8b0','#549ca6','#6ab2b8'][i%3], '#3f8490')))
    O += [([box((c,y,s*.040), W_/2-.05,.050,.014,.008) for y in (.24,.96) for s in (-1,1)], van('#e2b886','#b88a60')), ([ball((c+x,y,s*.054), .017) for x in (-.72,-.36,0,.36,.72) for y in (.24,.96) for s in (-1,1)], '#fff0d0', .25)]
    for s in (-1,1): O += [([ell((c,1.27,s*.034), .115,.088,.014)]+[ell((c+x,1.27+y,s*.034), .038,.048,.014) for x, y in ((-.135,.085),(-.050,.140),(.050,.140),(.135,.085))], '#fff0d0')]
    O += [([ring((-W_+.17,.80,s*.062), .052,.012,'z',16) for s in (-1,1)]+[ell((-W_+.17,.855,s*.040), .028,.028,.022) for s in (-1,1)], GOLD), ([box((-.12,y,.050), .10,.026,.010,.008) for y in (.42,.78)], '#5c6d86')]
    return nhe('canh', [O0]+O, .55, pivot=(0,0,0))
@P('ban')
def f():      # bàn dài xẻ từ một thân cây: mép còn vỏ, chân là ba khúc gỗ; mặt bàn y .380
    r = np.random.default_rng(4); n = 40; ed = [(2.10*math.copysign(abs(math.cos(a))**.35, math.cos(a))*(1+.004*r.normal()), .445*math.copysign(abs(math.sin(a))**.35, math.sin(a))*(1+.022*r.normal())) for a in np.linspace(0,2*math.pi,n+1)[:-1]]
    vanmat = lambda P, m: np.where((m[:,1] > .6)[:,None], mix(mix('#f8dcae', '#e4b47c', ss(np.sin(P[:,2]*52+nz3(P*np.array([.30,1,1]), 3.2, 6, 2)*3.2+np.cos(P[:,0]*1.6)*1.5), .1, 1)*.62), '#fff0d0', ss(-np.abs(P[:,2]), -.42, .1)*.25), mix('#8a6450', '#b88a68', ss(nz3(P, 22, 2), -.4, .7)))
    mat = nhe('mat', [(extr(ed, .070, (0,.345,0), (-90,0,0)), vanmat)], .6, goc=30)
    for_ = [(cyl((x,0,0),(x,.315,0),.165,.150,n=16), lambda P, m: mix('#8e6656', '#c09470', ss(m[:,0]*-.3+m[:,2]*.6+nz3(P*np.array([1,.2,1]), 20)*.5, -.4, .9))) for x in (-1.45,0,1.45)]
    return fuse('ban', [mat, nhe('chan', for_, .8)])

# ═══ tiệc bờ suối
@P('banhmat')
def f():      # bánh mật trên lá: ruột vàng, mật chảy, mấy ô tổ ong
    o = [(extr([(.088*math.cos(a)*(1+.12*math.cos(3*a)), .076*math.sin(a)*(1+.12*math.cos(3*a))) for a in np.linspace(0,6.283,19)[:-1]], .010, (0,.006,0), (-90,0,0)), '#8cc464'), (lathe(curve([(0,.010),(.060,.010),(.070,.030),(.066,.062),(.050,.070),(0,.070)],2), n=20), Y('#f8c878','#d8984c')), ([lathe(curve([(0,.060),(.062,.062),(.068,.070),(.050,.082),(0,.084)],2), n=20)]+[cap((.064*math.sin(a),.068,.064*math.cos(a)), (.071*math.sin(a),.068-l,.071*math.cos(a)), .012,.010) for a, l in ((0,.030),(1.0,.018),(2.1,.034),(3.2,.02),(4.2,.032),(5.3,.022))], lambda P, n: mix('#f0a028', '#ffdc70', ss(n[:,1]*.6+n[:,2]*.5, .0, 1.0)))]
    return nhe('banhmat', o+[(ell((0,.094,0), .017,.016,.017), '#e8505c')], .55)
@P('diaca')
def f():      # đĩa ba con cá nướng
    dia = lathe([(0,0),(.12,0),(.225,.022),(.225,.030),(.12,.012),(0,.012)], n=28); O = [(dia, lambda P, n: np.where((np.hypot(P[:,0],P[:,2]) > .195)[:,None], hexrgb('#6cb0c4'), hexrgb('#fffaf0')))]
    for k, z in enumerate((-.085, 0, .085)):
        d = .012*(-1)**k; O += [(ell((-.018+d,.036,z), .108,.026,.036), lambda P, n: np.where((np.abs(np.sin(P[:,0]*62)) > .93)[:,None] & (n[:,1] > .2)[:,None], hexrgb('#a8683c'), mix('#d8944c', '#f8cc84', ss(n[:,1], -.1, 1)))), (extr([(0,0),(.060,.036),(.048,0),(.060,-.036)], .014, (.082+d,.034,z), (-90,0,0)), '#d08c48'), (ball((-.092+d,.050,z+.012), .009), '#fffaf0'), (ball((-.092+d,.056,z+.014), .005), '#3c3038')]
    return nhe('diaca', O+[([ell((.0,.030,z), .030,.007,.016) for z in (-.042,.042)], '#7cc05c')], .5)
@P('rodau')
def f():      # rổ dâu vừa hái, còn dính lá
    r = np.random.default_rng(9); dan = lambda P, n: mix('#c08c58', '#ecc890', ss(np.sin(np.arctan2(P[:,0],P[:,2])*22+np.floor(P[:,1]*46)*3.14), -.3, .3))
    O = [(lathe([(0,0),(.150,0),(.205,.150),(.215,.155),(.200,.165),(.185,.150),(0,.11)], n=30), dan), (tube([(.205*math.cos(a),.150+.24*math.sin(a),0) for a in np.linspace(0,math.pi,13)], .013), '#d8a870'), (ring((0,.155,0), .205,.016,'y',26), '#d8a870')]
    pts = [(.115*math.cos(a), .175, .115*math.sin(a)) for a in np.linspace(0,6.283,8)[:-1]]+[(0,.205,0),(.060,.225,.03),(-.055,.222,.03),(.01,.226,-.06)]
    for i, p in enumerate(pts): O += dau(p, 1.15, i)
    O += [([ell((x,y,z), .058,.010,.034,(0,yw,rz)) for x,y,z,yw,rz in ((.17,.195,.09,30,24),(-.18,.190,.06,150,-20),(-.05,.215,.15,80,0),(.08,.250,-.02,20,30))], '#6cbc4c')]
    return nhe('rodau', O, .4)
@P('lum')
def f(): return nhe('lum', [([cap((.012*math.cos(a)*k,.012*math.sin(a)*k,0),(.004*math.cos(a),.004*math.sin(a),.13+.02*(i%3)),.013,.003) for i, a in enumerate(np.linspace(0,6.283,7)[:-1]) for k in (1,2)], lambda P, n: mix('#9a6e50', '#ffe2b0', ss(P[:,2], .02, .12)))], .4)
@P('mui')
def f(): return nhe('mui', [(ell((0,0,0), 1,.72,.62), lambda P, n: mix('#4a3640', '#a08894', ss(n[:,1], .2, 1.0))), (ell((-.30,.34,.42), .26,.15,.14), '#ffffff')], .6)
P.run()
