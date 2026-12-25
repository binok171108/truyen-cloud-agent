import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
P = Props('/home/user/book/ch26/src/_raw/props')
def lo(name, parts, res=.4, pivot=None, ao=.25):
    """light node made straight from the primitives (cables, rails: too thin and long to remesh)"""
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); paint(o, col, ao=0); shade_smooth(o); obs.append(o)
    ob = join(obs, name); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
WHT = lambda P, n: mix('#c8d8e4', '#ffffff', ss(n[:,1]*.5+n[:,2]*.5+n[:,0]*.2, -.6, .7))
# ── cầu Sông Hàn: nhịp dây văng quay được. Gốc = mặt trên mâm xoay
@P('cauquay')
def f():
    L = 3.62; top = 3.5; cab = []; knob = []
    for s in (-1, 1):
        for z in (-.5, .5):
            for k in range(6): a = L*(.24+.145*k); cab.append(cyl((s*a, .24, z), (s*.04, top-.18-.17*(5-k), z*.12), .014)); knob.append(ell((s*a, .27, z), .05, .035, .05))
    tower = [cap((0,.0,s*.66), (0,1.7,s*.44), .125,.10) for s in (-1,1)] + [cap((0,1.7,s*.44), (0,top,s*.05), .10,.075) for s in (-1,1)] + [box((0,1.7,0), .075,.07,.44,.03), box((0,2.75,0), .06,.05,.18,.02), ell((0,.02,0), .42,.10,.78)]
    return [sculpt('mat', [(box((0,.12,0), L,.075,.54,.03), '#a8b8c8'), ([box((0,.15,s*.55), L,.10,.035,.02) for s in (-1,1)], WHT), (box((0,.02,0), L*.5,.07,.3,.05), '#8fa4b8')], .042, tris_max=1500), sculpt('thap', [(tower, WHT), (ell((0,top+.08,0), .11,.11,.11), '#ffd45c')], .032, tris_max=2600),
        lo('day', [(cab, '#f4fbff'), (knob, '#ffe08a')], .3), lo('vach', [([box((-L*.9+.52*k,.202,0), .15,.006,.02,.004) for k in range(13)], '#fff8e0'), ([cyl((-L,.40,s*.55), (L,.40,s*.55), .014) for s in (-1,1)] + [cyl((-L+.6*k,.2,s*.55), (-L+.6*k,.40,s*.55), .012) for s in (-1,1) for k in range(13)], '#3f8ca8')], .3)]
@P('truxoay')
def f(): return [sculpt('tru', [([cyl((0,-1.2,0), (0,.74,0), .62,.56), cyl((0,-.5,0), (0,.06,0), .95,.90)], lambda P, n: mix('#b0bcc8', '#f0ece2', ss(n[:,1]+n[:,2]*.6, -.3, .9))), (cyl((0,.74,0), (0,.86,0), .72,.72), '#3f8ca8'), ([ball((math.cos(t)*.66,.90,math.sin(t)*.66), .055) for t in np.linspace(0, 6.283, 14, endpoint=False)], '#f2c458')], .034, tris_max=2400), lo('vien', [(ring((0,.80,0), .735,.028, n=32), '#ffe9a8')], .8)]
@P('tau')
def f():   # river boat coming towards the camera; origin = waterline
    hull = [ell((0,.06,0), .36,.27,.98), box((0,.24,-.12), .31,.06,.78,.04), box((0,.30,.62), .16,.07,.2,.05,(-14,0,0))]
    return [sculpt('than', [(hull, lambda P, n: np.where((np.abs(P[:,1]-.21) < .035)[:,None], hexrgb('#ffffff'), np.where((P[:,1] < .06)[:,None], hexrgb('#d8584c'), hexrgb('#3f7fb4')))), ([box((0,.50,-.2), .25,.17,.46,.04), box((0,.78,-.12), .19,.12,.24,.04)], '#fffaf0'), ([box((0,.68,-.2), .30,.022,.52,.015), box((0,.92,-.12), .24,.022,.30,.015)], '#f2a05c'), (cap((0,.92,-.2), (0,1.22,-.2), .018), '#c8d4dc'), (ring((0,.42,.285), .075,.026, axis='z', n=14), '#e8604c'), ([ell((s*.2,.17,.80), .05,.06,.03) for s in (-1,1)], '#fffdf6'), ([ell((s*.205,.17,.825), .024,.03,.016) for s in (-1,1)], '#3a3048')], .017, tris_max=3000),
        lo('den', [([box((s*.12,.53,.268), .075,.075,.008,.01) for s in (-1,1)] + [box((s*.09,.79,.128), .06,.06,.008,.01) for s in (-1,1)] + [box((s*.256,.53,-.45+.26*k), .008,.075,.09,.01) for s in (-1,1) for k in range(3)], '#ffe9a8'), ([ball((0,1.24,-.2), .04)] + [ball((s*.28,.70,-.62+.21*k), .025) for s in (-1,1) for k in range(5)], '#ffd870')], .5)]
def car(c, x, z, kind):
    if kind == 'bus': return [([box((x,.17,z), .30,.13,.12,.035)], c), ([box((x,.205,z+.118), .25,.045,.01,.01)], '#a8dcf0'), ([cyl((x+s*.18,.05,z+.09), (x+s*.18,.05,z+.13), .05) for s in (-1,1)], '#4a4a5c'), ([box((x+.29,.12,z), .012,.022,.09,.005)], '#fff0b0')]
    if kind == 'xe': return [([box((x,.10,z), .21,.055,.105,.03), ell((x-.015,.17,z), .13,.075,.09)], c), ([ell((x-.015,.175,z+.03), .10,.05,.068)], '#a8dcf0'), ([cyl((x+s*.12,.05,z+.08), (x+s*.12,.05,z+.12), .05) for s in (-1,1)], '#4a4a5c'), ([ball((x+.205,.11,z+s*.06), .02) for s in (-1,1)], '#fff0b0')]
    return [([ring((x+s*.10,.055,z), .045,.014, axis='z', n=14) for s in (-1,1)], '#4a4a5c'), ([cap((x-.09,.09,z), (x+.08,.10,z), .026), cap((x+.08,.10,z), (x+.10,.19,z), .012)], c), ([cap((x-.03,.12,z), (x-.02,.22,z), .036)], '#7ab4d8'), ([ball((x-.01,.29,z), .042)], '#f2c458')]
@P('xe')
def f():   # little traffic on the bridge deck; each one is its own node
    return [sculpt('x1', car('#e8604c', -1.0, .2, 'xe'), .0105, tris_max=900, pivot=(-1.0,0,.2)), sculpt('x2', car('#f2b84c', 1.2, -.18, 'bus'), .0105, tris_max=900, pivot=(1.2,0,-.18)), sculpt('x3', car('#5aa88c', .15, .22, 'moto'), .008, tris_max=900, pivot=(.15,0,.22)), sculpt('x4', car('#4a90c0', -2.3, -.15, 'xe'), .0105, tris_max=900, pivot=(-2.3,0,-.15))]
@P('raochan')
def f():
    def arm(s): return sculpt('canT' if s < 0 else 'canP', [(cap((s*3.95,.34,.0), (s*3.95,.34,-1.0), .03), stripes('#e8483c', '#ffffff', 5, 2)), (ball((s*3.95,.34,.02), .05), '#f2c458')], .012, tris_max=500, pivot=(s*3.95,.34,0))
    return [arm(-1), arm(1), sculpt('cot', [([box((s*3.95,.17,.03), .055,.17,.05,.015) for s in (-1,1)], '#fffaf0'), ([ball((s*3.95,.42,.05), .045) for s in (-1,1)], '#e8483c')], .016, tris_max=700)]
@P('thunggop')
def f():
    c = '#f2a04c'; coin = lambda k, x: sculpt(f'xu{k}', [(cyl((x,.655,.20), (x,.677,.20), .058), metal('#e8b048','#fff4b8','#b07c3c')), (extr(star(.034,.016,5), .012, (x,.679,.20), (-90,0,0)), '#fff0b0')], .005, tris_max=420, pivot=(x,.666,.20))
    return [sculpt('thung', [([box((s*.17,.13,z), .025,.14,.025,.008) for s in (-1,1) for z in (-.09,.09)], '#4a86a6'), (box((0,.46,-.02), .24,.20,.15,.03), lambda P, n: mix('#4a9cc0', '#8fd0e8', ss(n[:,1]+P[:,1], .3, 1.3))), (box((0,.665,-.02), .26,.022,.17,.015), '#3f7c98'), (box((0,.69,-.04), .09,.006,.016,.004), '#2c4458'), ([ell((-.035,.51,.135), .045,.042,.018), ell((.035,.51,.135), .045,.042,.018), extr([(-.075,.505), (.075,.505), (0,.41)], .03, (0,0,.133))], '#f27a7a'), (box((0,.625,.20), .22,.014,.075,.01), c), ([box((0,.655,.268), .22,.022,.008,.006)], c), ([cap((-.12,.365,.133), (.12,.365,.133), .009), cap((0,.365,.133), (0,.40,.133), .008)], '#fff6e0')], .0085, tris_max=2600), coin(1,-.13), coin(2,0), coin(3,.13)]
# ── cầu gỗ xếp của Cốm, thuyền giấy
@P('caugo')
def f():
    B_ = lambda x, y, w, h, d, c, r=0: (box((x,y,0), w,h,d,.008,(0,0,r)), c)
    return [sculpt('de', [(box((0,.012,0), .50,.012,.27,.008), lambda P, n: np.where((np.abs(P[:,0]) < .235)[:,None], hexrgb('#6cc0e4'), hexrgb('#a8d878'))), B_(-.37,.085,.09,.06,.075,'#e8785c'), B_(.37,.085,.09,.06,.075,'#f2b84c'), (box((-.38,.165,0), .115,.018,.09,.006), '#fff0d0'), (box((.38,.165,0), .115,.018,.09,.006), '#fff0d0'), (cyl((0,.02,0), (0,.135,0), .05), '#5aa0c4'), ([ell((x,.05,z), .035,.045,.035) for x, z in ((-.43,.2), (.44,-.2), (-.42,-.2), (.42,.2))], '#5cb070'), ([box((-.38+.76*q,.215,s*.075), .1,.006,.006,.003) for q in (0,1) for s in (-1,1)], '#e8785c')], .0078, tris_max=2300),
        sculpt('nhip', [(box((0,.165,0), .255,.018,.085,.006), '#ffd98a'), ([box((0,.27,s*.06), .022,.09,.018,.006) for s in (-1,1)], '#e8785c'), (extr([(-.05,.355), (.05,.355), (0,.44)], .15), '#5aa0c4'), ([cap((s*.22,.185,z), (0,.36,z), .006) for s in (-1,1) for z in (-.06,.06)], '#fffaf0')], .0062, tris_max=1700, pivot=(0,.165,0))]
@P('thuyengiay')
def f(): return sculpt('thuyen', [(extr([(-.085,.055), (-.05,0), (.05,0), (.085,.055)], .06, (0,0,0), (0,90,0)), grad('#e8eef4','#ffffff', 0,.05)), (extr([(-.045,.03), (.045,.03), (0,.135)], .022, (0,0,0), (0,90,0)), '#fff6dc'), (box((0,.05,0), .034,.006,.05,.003), '#f2a0a8'), (extr([(0,.125), (.045,.14), (0,.16)], .008, (0,0,0), (0,90,0)), '#e8604c')], .0046, tris_max=900)
# ── cầu Rồng
def body():
    pts = curve([(-5.0,1.25,0), (-4.75,.75,0), (-4.2,.2,0), (-3.4,-.05,0), (-2.35,1.05,0), (-1.3,.0,0), (-.1,1.55,0), (1.1,.02,0), (1.85,.15,0), (2.5,.72,0), (3.0,1.2,0), (3.4,1.42,0)], 6); return [tuple(p) for p in pts]
GOLD = lambda P, n: mix(mix('#e09a34', '#ffd45c', ss(n[:,1]*.7+n[:,2]*.4, -.5, .7)), '#fff0a8', ss(np.sin((P[:,0]+np.abs(P[:,2])*.8)*17), .55, .9)*.55)
@P('rong')
def f():
    b = body(); m = len(b); r = lambda k: .15+.22*math.sin(math.pi*min(1, .08+.95*k/(m-1)))**.8 if k < m*.62 else .36-.08*(k/(m-1)); seg = [cap(b[k], b[k+1], r(k), r(k+1)) for k in range(m-1)]; fin = []
    for k in range(4, m-3, 2):
        a, c = b[k-1], b[k+1]; tx, ty = c[0]-a[0], c[1]-a[1]; q = math.hypot(tx, ty); nx, ny = -ty/q, tx/q; x, y = b[k][0], b[k][1]; R = r(k)
        fin.append(extr([(x-tx/q*.12+nx*R*.8, y-ty/q*.12+ny*R*.8), (x+tx/q*.14+nx*R*.8, y+ty/q*.14+ny*R*.8), (x-tx/q*.10+nx*(R+.24), y-ty/q*.10+ny*(R+.24))], .10))
    tail = [ell((-5.12,1.55,0), .13,.32,.07,(0,0,16)), ell((-4.9,1.5,0), .1,.26,.07,(0,0,-22)), ell((-5.3,1.38,0), .1,.24,.06,(0,0,50))]
    feet = [cap((x,y,.2), (x+.12,y-.28,.42), .11,.08) for x, y in ((-2.0,.55), (.35,1.1), (2.2,.35))]
    return [sculpt('than', [(seg, GOLD), (fin, '#f2805c'), (tail, '#f2805c'), (feet, '#f0b040')], .036, tris_max=7800)]
@P('daurong')
def f():   # head looks along +x; origin = back of the skull where the neck ends
    S = 1.12; q = lambda x, y, z: (x*S, y*S, z*S); E = lambda x, y, z, a, b, c, rot=(0,0,0): ell(q(x,y,z), a*S, b*S, c*S, rot)
    mane = [cap(q(-.02+.05*math.cos(t), .10+.30*math.sin(t), .30*math.cos(t)), q(-.42-.1*abs(math.sin(t)), .10+.62*math.sin(t), .52*math.cos(t)), .13*S, .02*S) for t in np.linspace(-1.2, 4.34, 11)]
    skin = lambda P, n: mix('#eaa438', '#ffdc6c', ss(n[:,1]*.7+n[:,2]*.4, -.5, .7))
    return sculpt('dau', [([E(.18,.12,0,.42,.36,.36), E(.68,.17,0,.40,.17,.27), E(1.0,.24,.12,.09,.09,.09), E(1.0,.24,-.12,.09,.09,.09), E(.56,-.24,0,.40,.095,.22,(0,0,-16)), E(.1,-.1,0,.3,.2,.27)], skin), (mane, lambda P, n: mix('#e8604c', '#ffb45c', ss(P[:,0], -.55, -.05))), (E(.52,-.03,0,.36,.12,.20,(0,0,-6)), '#c8443c'), (E(.74,-.15,0,.22,.035,.11,(0,0,-16)), '#ff9a90'),
        ([E(.36,.40,s*.23,.155,.165,.13) for s in (-1,1)], '#fffdf6'), ([E(.44,.41,s*.31,.075,.09,.055) for s in (-1,1)], '#3a2e4a'), ([E(.485,.455,s*.352,.026,.03,.02) for s in (-1,1)], '#ffffff'), ([cap(q(.18,.56,s*.18), q(.52,.62,s*.26), .05*S,.03*S) for s in (-1,1)], '#e8604c'),
        ([cap(q(.02,.40,s*.18), q(-.22,.78,s*.30), .075*S,.05*S) for s in (-1,1)] + [cap(q(-.22,.78,s*.30), q(-.52,.92,s*.34), .05*S,.018*S) for s in (-1,1)] + [cap(q(-.16,.70,s*.27), q(-.06,.98,s*.32), .04*S,.015*S) for s in (-1,1)], '#fff0c8'), ([lathe([(0,-.13*S), (.045*S,0), (0,.01)], q(x,.06,s*z)) for x, z in ((.92,.15), (.62,.22)) for s in (-1,1)], '#ffffff'),
        ([tube([q(.98,.20,s*.18), q(1.12,.30,s*.36), q(1.02,.46,s*.52), q(1.16,.60,s*.56)], .026*S) for s in (-1,1)], '#fff0c8'), ([cap(q(.42+.12*k,-.32-.02*k,0), q(.36+.12*k,-.56+.03*k,0), .06*S,.012*S) for k in range(3)], '#e8604c')], .026, tris_max=6200)
@P('lua')
def f():   # fire along +x from the mouth
    C = lambda P, n: (lambda d: np.where((d < .30)[:,None], hexrgb('#fff8c0'), mix(mix('#ffd84a', '#ff9a3a', ss(d, .35, .75)), '#f0603c', ss(d, .85, 1.15))))(np.hypot(P[:,1], P[:,2])/(.10+.22*np.clip(P[:,0]/1.0, 0, 1)+1e-6)*(.6+.35*P[:,0]))
    def tong(sd, L, n):
        r = random.Random(sd); out = [ell((L*.42,0,0), L*.46,.17,.17), ell((L*.66,.03,0), L*.30,.26,.22)]
        for k in range(n): a = r.uniform(0, 6.28); x = L*r.uniform(.45,.85); R_ = .20*r.uniform(.7,1.1); y, z = math.sin(a)*R_, math.cos(a)*R_; out.append(cap((x,y,z), (x+L*r.uniform(.2,.42), y*1.9+.12, z*1.8), .12, .015))
        return out
    return [sculpt(n, [(tong(s, L, k), C)], .026, tris_max=1500, pivot=(0,0,0), clay_amp=.004) for n, s, L, k in (('l1', 3, 1.5, 7), ('l2', 8, 2.1, 9))]
@P('phun')
def f():   # water arcs along +x
    out = []
    for k in range(9):
        a = (k-4)*.085; L = 2.3-.05*abs(k-4)-(k%2)*.35; h = .30+.10*(k%3); out.append(tube([(L*t*math.cos(a), h*4*t*(1-t)*.9-1.5*t*t, L*t*math.sin(a)*2.2) for t in np.linspace(0, 1, 9)], .030, .062))
    mist = [ell((2.25+.12*math.cos(k*2.4), -1.42+.10*math.sin(k*1.7), .45*math.sin(k*1.9)), .20,.15,.18) for k in range(8)]
    return [sculpt('tia', [(out, lambda P, n: mix('#8cd4f4', '#ffffff', ss(n[:,1]*.6+n[:,2]*.4, -.2, .7)))], .026, tris_max=2600, pivot=(0,0,0), clay_amp=.003), sculpt('glassy_suong', [(mist, '#f0fbff')], .04, tris_max=700, pivot=(0,0,0))]
# ── bàn hiệu lệnh, ô trong suốt
@P('bangnut')
def f():
    a = (-28,0,0); T = lambda x, y, z=0: (x, .62+y*math.cos(.489)+z*math.sin(.489), .02-y*math.sin(.489)+z*math.cos(.489))
    drop = lambda x: [ell(T(x,-.012,.052), .024,.026,.010,a), cap(T(x,.004,.052), T(x,.036,.052), .013,.003)]
    btn = lambda n, x, c, ic, cc: sculpt(n, [(ell(T(x,0,.03), .082,.082,.034,a), lambda P, n_: mix(c, '#ffffff', ss(n_[:,1]*.6+n_[:,2]*.5, .75, 1.1)*.5)), (ic, cc)], .0062, tris_max=800, pivot=T(x,0,0))
    return [sculpt('ban', [(box((0,.27,0), .19,.27,.10,.03), '#f4f8f8'), (box(T(0,0,-.02), .27,.15,.035,.02,a), '#3f8ca8'), ([ring(T(s*.125,0,.018), .092,.013, axis='z', n=20) for s in (0,)], '#3f8ca8'), (box((0,.02,.0), .24,.022,.15,.01), '#3f7c98'), ([ell((0,.34,.10), .05,.05,.012)], '#ffd45c')], .0088, tris_max=1500),
        btn('nutlua', -.125, '#e8583c', [ell(T(-.125,-.012,.06), .026,.024,.010,a), cap(T(-.128,.0,.06), T(-.118,.042,.056), .015,.003), cap(T(-.108,-.01,.06), T(-.098,.02,.054), .011,.003)], '#ffe28a'), btn('nutnuoc', .125, '#3f9cd4', drop(.125), '#e4f8ff')]
@P('otrong')
def f():
    R, h, y0 = .46, .20, .40; pr = [(0,y0+h), (R*.45,y0+h*.86), (R*.8,y0+h*.42), (R,y0), (R*.985,y0-.004), (R*.78,y0+h*.40), (R*.43,y0+h*.83), (0,y0+h-.014)]
    return [sculpt('glassy_tan', [(lathe(pr, n=40), '#c8f0fa')], .0105, tris_max=1400, clay_amp=0), sculpt('can', [(ring((0,y0,0), R,.011, n=36), '#f27a90'), ([tube([(0,y0+h-.012,0), (math.cos(t)*R*.5,y0+h*.80,math.sin(t)*R*.5), (math.cos(t)*R,y0,math.sin(t)*R)], .006) for t in np.linspace(0,6.283,8,endpoint=False)], '#fff4f6'), (cap((0,-.12,0), (0,y0+h+.03,0), .012), '#fff4f6'), (ball((0,y0+h+.035,0), .022), '#f27a90'), (tube([(0,-.12,0), (.0,-.16,0), (.03,-.185,0), (.06,-.165,0)], .014), '#f27a90')], .0072, tris_max=1600)]
P.run()
