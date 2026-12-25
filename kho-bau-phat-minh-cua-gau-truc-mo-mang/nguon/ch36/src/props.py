import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import hoop, rod, rods, spokes
import claylib; from claylib import *
P = Props('/home/user/book/ch36/src/_raw/props')
def lo(name, parts, res=.5, pivot=None, ang=50):   # nét gọn: dựng thẳng từ khối, không nặn lại (bánh xe, khung ống)
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); paint(o, col if not isinstance(col, str) else lit(col), ao=0, jitter=0)
        for f in me.polygons: f.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(ang)); obs.append(o)
    ob = join(obs, name); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def lit(c): return lambda P, n: mix(mix(c, '#4a3a68', .22), mix(c, '#ffffff', .16), ss(n[:,1]*.6+n[:,2]*.45+n[:,0]*.15, -.75, .85))
def rr(pts, r, m=8): return [rod(p, q, r, m=m) for p, q in zip(pts[:-1], pts[1:])]+[ball(p, r*1.02) for p in pts]
def wheel(name, c, R, t=.02, ty='#4c4a68', sp='#dfe8f0', rim='#f0e4c8', n=14, hub='#f2c45c', w=.0045, wood_=False):
    z = c[2] if len(c) > 2 else 0; c = (c[0], c[1], z)
    parts = [(hoop(c, R-t, t, n=30, m=8), ty), (hoop(c, R-2*t-.002, t*.55, n=30, m=6), rim), ([rod((c[0]+math.cos(a)*.012,c[1]+math.sin(a)*.012,z+q*.018), (c[0]+(R-2*t)*math.cos(a+.0), c[1]+(R-2*t)*math.sin(a), z), w, m=5) for k, a in enumerate(np.linspace(0, 2*math.pi, n+1)[:-1]) for q in ((1,) if k % 2 else (-1,))], sp), (cyl((c[0],c[1],z-.036), (c[0],c[1],z+.036), .021 if not wood_ else .04), hub)]
    return lo(name, parts, .5, pivot=c)
# ── xe thăng bằng nhỏ của Cốm (không bàn đạp)
def balance():
    R = .125; A_, F_ = (-.22,R,0), (.22,R,0); H = (.145,.335,0); c = '#ef7a66'
    def star_(name, c0):
        return lo(name, [(hoop(c0, R-.022, .022, n=28, m=8), '#4c4a68'), ([rod(c0, (c0[0]+(R-.036)*math.cos(a), c0[1]+(R-.036)*math.sin(a), 0), .014, .011, m=6) for a in np.linspace(.3, .3+2*math.pi, 6)[:-1]], '#ffd76a'), (cyl((c0[0],c0[1],-.034), (c0[0],c0[1],.034), .026), '#4aa0c4')], pivot=c0)
    return [lo('than', [(rr([A_, (-.10,.20,0), (.05,.215,0), H], .017), c), (rr([(-.10,.20,0), (-.095,.262,0)], .013), '#dfe8f0'), ([ell((-.095,.280,0), .072,.022,.045)], '#4a7cae'), ([ell((.045,.245,0), .035,.026,.022)], '#ffd76a')]),
            star_('banhsau', A_), star_('banhtruoc', F_), lo('tay', [(rr([F_, H, (.128,.395,0)], .015), c), (rr([(.10,.40,-.12), (.128,.40,-.06), (.128,.40,.06), (.10,.40,.12)], .011), '#dfe8f0'), ([cap((.10,.40,s*.115), (.082,.398,s*.165), .016) for s in (-1,1)], '#4a7cae'), (ell((.132,.420,.045), .022,.018,.022), '#ffd76a')], pivot=H)]
P('xenho')(balance)
# ── máy chạy của ông Drais, năm 1817: toàn gỗ, không bàn đạp
@P('xechay')
def f():
    R = .235; A_, F_ = (-.39,R,0), (.39,R,0); w = '#c48e60'; w2 = '#8e5f4c'
    def ww(name, c0): return lo(name, [(hoop(c0, R-.018, .017, n=30, m=8), '#7c5a50'), (hoop(c0, R-.045, .015, n=30, m=6), '#d8a878'), ([rod(c0, (c0[0]+(R-.05)*math.cos(a), c0[1]+(R-.05)*math.sin(a), 0), .012, m=6) for a in np.linspace(.2, .2+2*math.pi, 9)[:-1]], '#e0b888'), (cyl((c0[0],c0[1],-.05), (c0[0],c0[1],.05), .038), w2)], pivot=c0)
    beam = [(-.47,.335,0), (-.25,.315,0), (0,.318,0), (.22,.345,0), (.36,.385,0)]
    return [sculpt('than', [([cap(a, b, .030, .030) for a, b in zip(beam[:-1], beam[1:])], wood(w, w2, axis=0)), ([cap((-.39+q*.0,R,s*.052), (-.36,.32,s*.035), .016) for s in (-1,1) for q in (0,)], w2), ([ell((-.08,.372,0), .125,.030,.060)], '#b8584c'), ([box((-.08,.345,0), .10,.014,.036,.006)], w2), ([box((-.40,.375,0), .085,.010,.06,.005)]+[cap((-.33,.38,s*.05), (-.47,.40,s*.05), .008) for s in (-1,1)], w2), ([cap((.12,.35,0), (.125,.455,0), .014)], w2), ([ell((.125,.468,0), .038,.022,.13)], '#d8a464')], .0085, tris_max=2600),
            ww('banhsau', A_), ww('banhtruoc', F_), lo('tay', [([rod((.39,R,s*.055), (.365,.41,s*.045), .015, m=7) for s in (-1,1)], w2), (box((.365,.415,0), .03,.016,.062,.006), w), (rr([(.36,.42,0), (.30,.505,0), (.262,.525,0)], .013), w2), (rr([(.258,.527,-.115), (.258,.527,.115)], .014), w)], pivot=(.365,.40,0))]
# ── xe "lắc xương": khung sắt, bàn đạp gắn thẳng bánh trước
@P('xelac')
def f():
    A_, F_ = (-.37,.21,0), (.33,.26,0); c = '#5c7ca8'
    ped = [rod((.33,.26,.05), (.38,.18,.055), .010, m=6), rod((.33,.26,-.05), (.28,.34,-.055), .010, m=6)]
    return [lo('than', [(rr([A_, (-.27,.36,0), (-.05,.385,0), (.18,.43,0), (.255,.52,0)], .017), c), (rr([(-.30,.445,0), (-.10,.45,0), (.12,.445,0)], .008), '#8a9cb8'), (rr([(-.27,.37,0), (-.28,.445,0)], .009), '#8a9cb8'), (ell((-.10,.475,0), .115,.026,.055), '#a8644c'), ([rod(F_[:2]+(s*.045,), (.25,.53,s*.03), .012, m=7) for s in (-1,1)], c), (rr([(.225,.60,-.14), (.245,.575,-.05), (.245,.575,.05), (.225,.60,.14)], .012), c), (rr([(.25,.52,0), (.245,.575,0)], .013), c), ([cap((.222,.602,s*.13), (.205,.605,s*.185), .015) for s in (-1,1)], '#8e5f4c')]),
            wheel('banhsau', A_, .21, .015, '#6a6484', '#c89468', '#d8a878', 10, w=.010, wood_=True), wheel('banhtruoc', F_, .26, .015, '#6a6484', '#c89468', '#d8a878', 12, w=.010, wood_=True), lo('bandap', [(ped, '#dfe8f0'), ([box((.385,.172,.092), .034,.011,.034,.005), box((.275,.348,-.092), .034,.011,.034,.005)], '#e8705c')], pivot=F_)]
# ── xe bánh cao: gốc ở chỗ bánh trước chạm đất, để xe chúi quanh điểm ấy
@P('xecao')
def f():
    R = .54; F_ = (0,R,0); r = .15; B_ = (-.62,r,0); c = '#b8483c'
    arc_ = [(math.cos(a)*(R+.055)-.0, R+math.sin(a)*(R+.055), 0) for a in np.linspace(math.radians(90), math.radians(196), 11)]
    return [lo('than', [(rr(arc_+[(-.57,.24,0)], .018), c), ([rod((-.56,.27,s*.03), B_[:2]+(s*.03,), .010, m=6) for s in (-1,1)], c), ([rod((0,R,s*.045), (0,2*R+.05,s*.032), .012, m=7) for s in (-1,1)], c), (rr([(.03,2*R+.02,-.21), (.04,2*R+.085,-.10), (.02,2*R+.095,0), (.04,2*R+.085,.10), (.03,2*R+.02,.21)], .012), '#4c5a78'), ([cap((.03,2*R+.025,s*.20), (-.03,2*R+.0,s*.215), .017) for s in (-1,1)], '#8e5f4c'), (ell((-.15,2*R+.095,0), .105,.026,.055), '#8e5f4c'), (rr([(-.13,2*R+.04,0), (-.14,2*R+.08,0)], .012), '#4c5a78')]),
            wheel('banhto', F_, R, .014, '#4c4a68', '#dfe8f0', '#8a9cb8', 26, w=.0045), wheel('banhnho', B_, r, .013, '#4c4a68', '#dfe8f0', '#8a9cb8', 10, w=.004), lo('bandap', [([rod((0,R,.05), (.07,R-.10,.055), .010, m=6), rod((0,R,-.05), (-.07,R+.10,-.055), .010, m=6)], '#dfe8f0'), ([box((.075,R-.11,.092), .034,.010,.034,.005), box((-.075,R+.11,-.092), .034,.010,.034,.005)], '#4c5a78')], pivot=F_)]
# ── xe an toàn: hai bánh gần bằng nhau, xích kéo bánh sau
RA, RF, BB = (-.37,.25,0), (.38,.265,0), (-.03,.235,0)
def pedals(c=BB, name='bandap'):
    x, y, _ = c; a = math.radians(-42); u = (math.cos(a)*.105, math.sin(a)*.105)
    return lo(name, [(hoop((x,y,.042), .072, .0095, n=24, m=6), '#f2b43c'), ([rod((x,y,.042), (x+.07*math.cos(q), y+.07*math.sin(q), .042), .0075, m=5) for q in np.linspace(0, 2*math.pi, 6)[:-1]], '#f2b43c'), (cyl((x,y,-.055), (x,y,.058), .019), '#dfe8f0'), ([rod((x,y,.062), (x+u[0],y+u[1],.066), .0115, m=7), rod((x,y,-.058), (x-u[0],y-u[1],-.062), .0115, m=7)], '#dfe8f0'), ([box((x+u[0],y+u[1],.105), .040,.013,.038,.006), box((x-u[0],y-u[1],-.105), .040,.013,.038,.006)], '#e8705c')], pivot=c)
def chain(o=(0,0), name='xich'):   # vòng xích: hai nhánh thẳng và hai vòng tròn, từng mắt nhỏ
    x0, y0, x1, y1 = BB[0]-o[0], BB[1]-o[1], RA[0]-o[0], RA[1]-o[1]; R, r = .080, .036; d = math.atan2(y1-y0, x1-x0); pts = []
    for a in np.linspace(d-math.pi/2, d-math.pi/2-math.pi, 12): pts.append((x0+R*math.cos(a), y0+R*math.sin(a), .042))
    for a in np.linspace(d+math.pi/2, d-math.pi/2, 8): pts.append((x1+r*math.cos(a), y1+r*math.sin(a), .042))
    pts.append(pts[0]); L = [0]
    for a, b in zip(pts[:-1], pts[1:]): L.append(L[-1]+math.dist(a, b))
    q = [tuple(np.interp(s, L, [p[i] for p in pts]) for i in range(3)) for s in np.linspace(0, L[-1], 46)[:-1]]
    return lo(name, [(rods(pts, .0062, 5), '#5a6484'), ([ell(p, .0125,.0125,.0085) for p in q], '#b8c4d8'), (hoop((x1,y1,.042), .026, .007, n=14, m=5), '#f2b43c')], .3)
@P('rover')
def f():
    c = '#3f8a94'; S, H = (-.17,.545,0), (.235,.575,0); hub = lambda q: (q[0], q[1], .0)
    fr = [rr([BB, S], .0175), rr([S, H], .0175), rr([BB, (.215,.50,0)], .0175), rr([(.215,.50,0), H], .019)]+[[rod((RA[0],RA[1],s*.034), (BB[0],BB[1],s*.020), .011, m=7), rod((RA[0],RA[1],s*.034), (S[0],S[1]-.01,s*.018), .011, m=7)] for s in (-1,1)]
    return [lo('than', [(fr, c), (rr([S, (-.18,.60,0)], .012), '#dfe8f0'), ([ell((-.185,.632,0), .105,.026,.062), ell((-.115,.636,0), .06,.018,.03)], '#8e5f4c'), ([hoop((-.225,.605,s*.022), .014, .004, 'y', 10, 4) for s in (-1,1)]+[hoop((-.225,.592,s*.022), .014, .004, 'y', 10, 4) for s in (-1,1)], '#dfe8f0'), ([hoop((RA[0],RA[1],0), .272, .006, n=4, m=4)] if 0 else [], c)]),
            wheel('banhsau', RA, .25, .021, '#4c4a68', '#dfe8f0', '#f4e6c4', 18), wheel('banhtruoc', RF, .265, .021, '#4c4a68', '#dfe8f0', '#f4e6c4', 18),
            lo('tay', [([rod((RF[0],RF[1],s*.036), (.262,.535,s*.026), .012, m=7) for s in (-1,1)], c), (rr([(.262,.535,0), (.212,.70,0)], .015), c), (rr([(.10,.690,-.175), (.19,.715,-.13), (.215,.705,0), (.19,.715,.13), (.10,.690,.175)], .012), '#dfe8f0'), ([cap((.112,.691,s*.17), (.045,.680,s*.188), .017) for s in (-1,1)], '#8e5f4c'), (ell((.21,.735,.05), .022,.018,.022), '#f2c45c')], pivot=(.245,.56,0)),
            pedals(), chain(), sculpt('giado', [([box((x,.012,0), .055,.014,.085,.006) for x in (-.37,.38)]+[box((x+q*.05,.035,0), .014,.028,.075,.005,(0,0,-q*24)) for x in (-.37,.38) for q in (-1,1)], '#c89468')], .008, tris_max=500)]
P('bandap')(lambda: pedals((0,0,0), 'dap'))
P('xich')(lambda: chain(((BB[0]+RA[0])/2, (BB[1]+RA[1])/2), 'vong'))
# ── trò thử của ông Dunlop: bơm, bánh lốp hơi, bánh lốp đặc
@P('bom')
def f(): return [sculpt('than', [([box((0,.014,0), .085,.014,.045,.008)], '#4a7cae'), ([cyl((0,.02,0), (0,.30,0), .034)], '#f2b43c'), ([cyl((0,.29,0), (0,.315,0), .040)], '#4a7cae'), (tube([(.03,.05,.01), (.09,.055,.04), (.13,.10,.05), (.15,.17,.03)], .010), '#4c4a68')], .0065, tris_max=1300), lo('tayquay', [(rod((0,.16,0), (0,.42,0), .011, m=8), '#dfe8f0'), (cap((-.075,.425,0), (.075,.425,0), .018), '#e8705c')], .6)]
def disc(R, c0, c1):   # đĩa gỗ ghép: vòng ngoài, hai nan, may-ơ
    return [(hoop((0,R,0), R*.86, R*.12, n=30, m=8), wood(c0, c1, axis=0, scale=30)), ([box((0,R,0), R*.80,R*.11,.013,.005), box((0,R,0), R*.11,R*.80,.013,.005)], c1), (cyl((0,R,-.035), (0,R,.035), .034), '#f2c45c')]
R0 = .215
P('banhhoi')(lambda: [lo('vanh', [(p, c) for p, c in disc(R0*.86, '#d8a878', '#b07a58') if 1], pivot=None) if 0 else lo('vanh', [(hoop((0,R0,0), R0*.72, .016, n=30, m=8), '#d8a878'), ([box((0,R0,0), R0*.68,.022,.012,.005), box((0,R0,0), .022,R0*.68,.012,.005)], '#b07a58'), (cyl((0,R0,-.035), (0,R0,.035), .034), '#f2c45c')], pivot=(0,R0,0)), lo('lop', [(hoop((0,R0,0), R0-.040, .040, n=34, m=10), lambda P, n: mix(lit('#f0e4cc')(P, n), '#d8a070', ss(np.sin(np.arctan2(P[:,1]-R0, P[:,0])*22), .80, .95)*.7))], pivot=(0,R0,0))])
P('banhcu')(lambda: [lo('vanh', [(hoop((0,R0,0), R0-.014, .014, n=34, m=8), '#5a5478'), (hoop((0,R0,0), R0*.84, .016, n=30, m=8), '#d8a878'), ([rod((0,R0,0), (R0*.8*math.cos(a), R0+R0*.8*math.sin(a), 0), .013, m=6) for a in np.linspace(0, 2*math.pi, 9)[:-1]], '#c89468'), (cyl((0,R0,-.035), (0,R0,.035), .034), '#8e5f4c')], pivot=(0,R0,0))])
# ── mũ của Cốm: hai vòm tròn che hai búi tóc, quai cài dưới cằm. Gốc ở giữa vành mũ
def helmet():
    y0 = -.62; c = lambda P, n: np.where((np.abs(np.sin(P[:,0]*16)) > .93)[:,None], lit('#fff4e0')(P, n), lit('#4aa6c4')(P, n))
    dome = lathe(curve([(.238,.0), (.254,.030), (.246,.085), (.206,.150), (.118,.196), (0,.212)], 4), (0,0,-.006), (-7,0,0), kz=.95)
    return [sculpt('vom', [(dome, c), ([ell((s*.176,.128,.045), .090,.084,.088) for s in (-1,1)], '#ffd76a'), (ring((0,.006,-.006), .240,.014, n=28), '#fff4e0')], .0095, tris_max=2600), lo('quai', [([rod(a, b, .009, m=6) for s in (-1,1) for a, b in zip([(s*.232,.01,.045), (s*.224,-.10,.085), (s*.155,-.205,.115), (0,-.242,.128)][:-1], [(s*.232,.01,.045), (s*.224,-.10,.085), (s*.155,-.205,.115), (0,-.242,.128)][1:])], '#e8705c'), (box((0,-.240,.136), .026,.016,.012,.005), '#fff4e0')], .5)]
P('mu')(helmet)
@P('xenhomu')
def f():   # xe nhỏ và mũ đi liền nhau, cho lúc Cốm vừa đội mũ vừa đi xe (người ngồi ở x = -0,095)
    bk = balance(); hs = helmet(); M = Matrix.Translation(Vector(B((-.095,.665,0)))) @ Matrix.Rotation(math.radians(90), 4, 'Z')
    for o in hs: o.data.transform(M); o.data.update()
    return bk+hs
P.run()
