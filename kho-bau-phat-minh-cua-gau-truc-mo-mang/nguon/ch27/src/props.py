import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch27/src/_raw/props')
import claylib
def lo(name, parts, res=.4):   # crisp trim made straight from the primitives (windows, stripes)
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); paint(o, col, ao=0, jitter=0); obs.append(o)
    ob = join(obs, name); vmat(ob, name); return ob
rx = lambda pts, r0: [cap(pts[k][:3], pts[k+1][:3], pts[k][3], pts[k+1][3]) for k in range(len(pts)-1)]
def carriage(x0, x1, yc, r, body, roof, belt, belt2):   # one round train car, along x
    m = (x0+x1)/2; h = (x1-x0)/2
    def c(P, n):
        q = np.where((P[:,1] > yc+r*.66)[:,None], hexrgb(roof), hexrgb(body)); return mix(q, '#ffffff', ss(n[:,1], .75, 1)*.25)
    return ([cyl((x0,yc,0), (x1,yc,0), r, r), box((m,yc-r*.62,0), h,r*.36,r*.80,r*.2)], c)
def wins(x0, x1, yc, r, w=.16, gap=.27): n = max(1, int((x1-x0-.2)/gap)); return [box((x0+.16+k*gap, yc+r*.30, s*r*.945), w/2+.012, r*.20, .016, .02, (0,0,0)) for k in range(n) for s in (-1,1)]
def bogies(x0, x1, r): return [cyl((x, .10*r/.46, s*r*.62), (x, .10*r/.46, s*r*.80), .13*r/.46) for x in (x0+.35*r/.46, x0+.75*r/.46, x1-.35*r/.46, x1-.75*r/.46) for s in (-1,1)]
def train(kind, r=.46, yc=.60):   # nose tip at x = 0, the cars trail to -x; origin on the rail
    new = kind == 'new'; body, roof, belt, belt2 = ('#fbf1dc','#2f9c98','#ef7f66','#f2c45c') if new else ('#f8ecd0','#e8b45c','#5c9c78','#5c9c78'); N = 1.75 if new else .62; L = 6.0; nodes = []
    cuts = [(-N-1.45, -N), (-N-3.0, -N-1.55), (-L, -N-3.1)]
    parts = [carriage(a, b, yc, r, body, roof, belt, belt2) for a, b in cuts] + [([box((-N-1.5,yc,0), .06,r*.8,r*.8,.05), box((-N-3.05,yc,0), .06,r*.8,r*.8,.05)], '#5a6a84')]
    trim = lo('vien', [([box(((a+b)/2, yc-r*.12, z*r*.992), (b-a)/2, r*.10, .012, .004) for a, b in cuts for z in (-1,1)], belt), ([box(((a+b)/2, yc-r*.34, z*r*.955), (b-a)/2, r*.028, .012, .004) for a, b in cuts for z in (-1,1)], belt2), ([w for a, b in cuts for w in wins(a, b, yc, r)], '#46689c'), ([box((x, yc+r*.05, z*r*.985), .075, r*.42, .012, .01) for a, b in cuts for x in (a+.12, b-.12) for z in (-1,1)], '#c4d4e4')], .5); parts.append(([w for a, b in cuts for w in bogies(a, b, r)], '#5a6478'))
    if new:   # long thin beak: gently curved above and below
        pts = [(-N, yc, 0, r), (-1.35, yc-.035, 0, r*.93), (-1.0, yc-.10, 0, r*.80), (-.65, yc-.185, 0, r*.60), (-.32, yc-.255, 0, r*.36), (-.09, yc-.29, 0, r*.17)]
        parts.append((rx(pts, 0), lambda P, n: np.where(((P[:,1] > yc+.02) & (P[:,0] < -.62))[:,None], hexrgb(roof), np.where((np.abs(P[:,1]-(yc-.05+.13*P[:,0]*0-.10*ss(P[:,0], -1.7, -.4))) < .055)[:,None], hexrgb(belt), hexrgb(body)))))
        parts.append(([ell((-1.13,yc+.265,0), .22,.10,.25,(0,0,-17))], '#33507c')); parts.append(([ell((-.78,yc-.13,s*.31), .11,.045,.05,(0,s*-22,-10)) for s in (-1,1)], '#fff6c8'))
    else:
        parts.append(([ell((-N,yc,0), N*.98,r,r*.98), ell((-N,yc-r*.5,0), N*.86,r*.42,r*.8)], lambda P, n: np.where((np.abs(P[:,1]-(yc-r*.10)) < r*.13)[:,None], hexrgb(belt), hexrgb(body))))
        parts.append(([ell((-.30,yc+.20,0), .14,.12,.30,(0,0,34))], '#3f5c88')); parts.append((ell((-.02,yc-.03,0), .10,.12,.12), '#e8604c')); parts.append(([ell((-.16,yc-.16,s*.27), .06,.055,.06) for s in (-1,1)], '#fff6c8'))
    return [sculpt('than', parts, .027, tris_max=5600), trim, sculpt('can', [([cap((-3.6,yc+r,-.16), (-3.45,yc+r+.22,0), .016), cap((-3.6,yc+r,.16), (-3.45,yc+r+.22,0), .016), cap((-3.45,yc+r+.22,0), (-3.62,yc+r+.40,0), .015), cap((-3.62,yc+r+.40,-.22), (-3.62,yc+r+.40,.22), .017)], '#5a6a84'), (box((-3.6,yc+r+.0,0), .22,.04,.2,.02), '#a8b8c8')], .0115, tris_max=700, pivot=(-3.6,yc+r,0))]
P('tau500')(lambda: train('new'))
P('taucu')(lambda: train('old'))
@P('vongkhi')
def f(): return sculpt('glassy_vong', [(ring((0,0,0), .8,.12, axis='x', n=30), '#f4faff'), (ring((-.25,0,0), .55,.09, axis='x', n=26), '#ffffff')], .035, tris_max=1500, clay_amp=.02)
# ── bể thử ba mẫu mũi
def nose(kind, x, c0, y=.93):   # hangs nose down
    r = .062; b = [cyl((x,y+.09,0), (x,y,0), r, r)]
    if kind == 1: n = [cyl((x,y,0), (x,y-.045,0), r, r*.97)]
    elif kind == 2: n = [cap((x,y,0), (x,y-.05,0), r, r*.72), cap((x,y-.05,0), (x,y-.085,0), r*.72, r*.38)]
    else: n = rx([(x,y,0,r), (x,y-.06,0,r*.84), (x,y-.12,0,r*.58), (x,y-.18,0,r*.30), (x,y-.225,0,r*.10)], 0)
    return sculpt(f'mui{kind}', [(b, '#e8eef4'), (n, c0), (ring((x,y+.03,0), r,.007), '#3f6cb0'), (cap((x,y+.09,0), (x,y+.13,0), .009), '#5a6a84')], .0058, tris_max=900, pivot=(x,y,0))
@P('bethu')
def f():
    X, H, Z = .60, .42, .20; e = '#4a7c94'; w = wood('#c89468','#94644c', axis=1)
    return [sculpt('khung', [([box((0,.015,0), X+.03,.018,Z+.03,.008)] + [box((s*X,H/2,z), .014,H/2+.01,.014,.005) for s in (-1,1) for z in (-Z,Z)] + [box((0,H,z), X+.014,.013,.013,.005) for z in (-Z,Z)] + [box((s*X,H,0), .013,.013,Z,.005) for s in (-1,1)], e), ([box((s*(X+.055),.60,-.0), .022,.60,.03,.01) for s in (-1,1)] + [box((0,1.19,0), X+.09,.026,.035,.01)], w), ([cyl((x,1.19,0), (x,1.05,0), .008) for x in (-.38,0,.38)] + [ell((x,1.08,0), .022,.022,.022) for x in (-.38,0,.38)], '#5a6a84'), ([box((s*(X+.055),.02,0), .035,.02,.12,.01) for s in (-1,1)], w)], .0082, tris_max=2600),
        sculpt('glass_nuoc', [(box((0,.19,0), X-.015,.16,Z-.015,.006), grad('#1c8ed0','#62c8f0', .03,.35))], .022, tris_max=220, clay_amp=0, ao=0, jitter=0), nose(1, -.38, '#e8785c'), nose(2, 0, '#f2b84c'), nose(3, .38, '#4aa8d0')]
# ── chim bói cá, cú mèo, lông cú
BLUE = lambda P, n: mix(mix('#1f7cb8', '#4cc0e0', ss(n[:,1], -.3, .9)), '#a8ecf4', ss(nz3(P, 90), .42, .6)*.7)
@P('chim')
def f():   # kingfisher, looks along +x; feet at y 0
    return [sculpt('than', [([ell((0,.115,0), .085,.072,.058,(0,0,24)), cap((-.06,.085,0), (-.135,.045,0), .026,.014)], lambda P, n: np.where(((P[:,0]*.8-(P[:,1]-.11) > .012))[:,None], mix('#e8803c', '#ffb468', ss(n[:,1]+n[:,2]*.5, -.6, .8)), BLUE(P, n))), (ell((.075,.198,0), .062,.057,.052), BLUE), (rx([(.12,.200,0,.021), (.17,.192,0,.014), (.232,.182,0,.0045)], 0), '#4a4458'), (ell((.118,.180,0), .02,.013,.024), '#e8803c'), ([ell((.052,.182,s*.044), .026,.017,.013,(0,0,-14)) for s in (-1,1)], '#fff8ec'), ([ell((.09,.176,s*.043), .018,.013,.012) for s in (-1,1)], '#f08c48'), ([ell((.094,.214,s*.042), .0135,.0145,.0095) for s in (-1,1)], '#2c2438'), ([ball((.099,.219,s*.0505), .0045) for s in (-1,1)], '#ffffff'), ([cap((.0,.05,s*.022), (.006,.0,s*.022), .007) for s in (-1,1)], '#e8604c')], .0044, tris_max=2600),
        *[sculpt('canhA' if s > 0 else 'canhB', [([ell((-.035,.125,s*.066), .075,.038,.013,(0,s*8,22)), ell((-.075,.095,s*.062), .055,.022,.010,(0,s*8,30))], BLUE)], .0042, tris_max=700, pivot=(.015,.145,s*.055)) for s in (-1,1)],
        sculpt('caben', [(ell((.235,.170,0), .016,.022,.055), lambda P, n: mix('#8fb0c8', '#ffffff', ss(n[:,1], -.3, .8))), (extr([(-.022,0), (.022,0), (0,.026)], .008, (.235,.170,-.052), (90,0,90)), '#8fb0c8')], .0042, tris_max=400)]
@P('cumeo')
def f():
    br = lambda P, n: mix(mix('#a87850', '#d8ac7c', ss(n[:,1]*.5+n[:,2]*.5, -.5, .8)), '#7a5648', ss(np.sin(P[:,1]*120)*np.sin(P[:,0]*90), .4, .8)*.55)
    return [sculpt('than', [(ell((0,.15,0), .095,.13,.08), br), (ell((0,.13,.035), .066,.098,.055), lambda P, n: mix('#fff0d4', '#c89468', ss(np.sin(P[:,1]*110+np.cos(P[:,0]*80)), .45, .85)*.7)), (ell((0,.295,.0), .098,.082,.078), br), ([ell((s*.042,.295,.058), .046,.05,.026) for s in (-1,1)], '#fff4e0'), ([ell((s*.042,.297,.079), .027,.030,.014) for s in (-1,1)], '#f2b43c'), ([ell((s*.042,.297,.090), .016,.019,.009) for s in (-1,1)], '#2c2438'), ([ball((s*.042+.006,.305,.0985), .005) for s in (-1,1)], '#ffffff'), (cap((0,.275,.085), (0,.255,.092), .012,.004), '#f2a04c'), ([cap((s*.06,.355,.0), (s*.09,.415,-.01), .026,.006) for s in (-1,1)], br), ([ell((s*.034,.018,.04), .024,.016,.03) for s in (-1,1)], '#f2a04c')], .0062, tris_max=2600),
        *[sculpt('canhA' if s > 0 else 'canhB', [(ell((s*.098,.155,-.005), .024,.105,.062,(0,0,s*8)), br)], .006, tris_max=600, pivot=(s*.085,.235,0)) for s in (-1,1)]]
@P('longcu')
def f():   # one big owl feather with its fine comb along the edge
    T = np.linspace(0, 1, 14); wr = lambda t: .085*math.sin(math.pi*min(1, .06+.94*t))**.7; wl = lambda t: .062*math.sin(math.pi*min(1, .08+.92*t))**.7
    out = [(wr(t), -.02+.52*t, 0) for t in T]+[(-wl(t), -.02+.52*t, 0) for t in T[::-1]]; teeth = [cap((wr(t)-.012,-.02+.52*t,0), (wr(t)+.022,.004+.52*t,0), .0068, .003) for t in np.linspace(.16, .82, 13)]
    return sculpt('long', [(extr([p[:2] for p in out], .016), lambda P, n: mix(mix('#c89a6c', '#fbe8c8', ss(P[:,1], .1, .5)), '#8a6050', ss(np.sin(P[:,1]*62+P[:,0]*30), .55, .85)*.75)), (cap((0,-.12,0), (0,.46,0), .008,.004), '#fff4dc'), (teeth, '#f2a05c')], .0052, tris_max=1700)
@P('ongnhom')
def f(): return sculpt('ong', [([cyl((s*.038,0,-.045), (s*.038,0,.05), .026,.034) for s in (-1,1)], '#4a6a94'), ([cyl((s*.038,0,.048), (s*.038,0,.056), .029) for s in (-1,1)], '#a8e0f4'), ([cyl((s*.038,0,-.058), (s*.038,0,-.045), .026) for s in (-1,1)], '#2f4468'), (box((0,.004,0), .03,.012,.026,.006), '#f2c45c')], .0044, tris_max=1200)
@P('chentra')
def f(): return [sculpt('chen', [(lathe([(0,.004), (.034,.004), (.048,.03), (.05,.072), (.044,.072), (.04,.03), (0,.018)]), lambda P, n: np.where((np.abs(P[:,1]-.045) < .008)[:,None], hexrgb('#5a9cc0'), hexrgb('#f8f4ea'))), (ell((0,.058,0), .040,.005,.040), '#8cb85c')], .004, tris_max=900), sculpt('dia', [(lathe([(0,0), (.05,0), (.075,.01), (.074,.014), (0,.007)]), '#c8584c')], .004, tris_max=500)]
# ── tàu đồ chơi của Cốm
@P('duongray')
def f():
    hillc = lambda P, n: mix(mix('#4f9c60', '#b4dc78', ss(n[:,1]+nz3(P, 14)*.4, -.3, .9)), '#ffffff', ss(P[:,1]+nz3(P, 16)*.03, .285, .315))
    t = [cap((-1.0+.077*k,.014,-.055), (-1.0+.077*k,.014,.055), .009) for k in range(27)]
    return [sculpt('ray', [(box((0,.006,0), 1.04,.006,.09,.004), '#f4e4c0'), (t, '#a87858'), ([box((0,.028,s*.036), 1.03,.008,.007,.003) for s in (-1,1)], '#7a94b0')], .0072, tris_max=2600),
        sculpt('nui', [(lathe(curve([(.34,0), (.31,.09), (.22,.23), (.12,.33), (0,.36)], 4), kz=.62), hillc), (ell((-.12,.12,.05), .2,.16,.15), hillc), ([box((s*.30,.10,0), .035,.10,.115,.012) for s in (-1,1)] + [cyl((s*.30-.035,.12,0), (s*.30+.035,.12,0), .115) for s in (-1,1)], '#e8e0d0'), ([cyl((s*.332,.115,0), (s*.342,.115,0), .083) for s in (-1,1)] + [box((s*.337,.065,0), .005,.05,.083,.002) for s in (-1,1)], '#3f4a70'), ([cap((x,y,z), (x,y+.085,z), .034,.004) for x, y, z in ((-.2,.21,.11), (.17,.22,.10), (.24,.13,.13), (-.27,.12,.12), (.02,.17,.19), (-.1,.13,.20))], '#e8784c')], .0095, tris_max=2600)]
def toy(kind):
    c = '#e8705c'; b = [(box((-.115,.085,0), .115,.042,.045,.018), c), (box((-.115,.118,0), .10,.022,.036,.014), '#fff0d4'), ([box((-.19+.05*k,.10,s*.0455), .016,.014,.003,.003) for k in range(4) for s in (-1,1)], '#8fd0ea'), ([cyl((-.19+.075*k,.040,s*.03), (-.19+.075*k,.040,s*.046), .019) for k in range(3) for s in (-1,1)], '#4a5a7c')]
    return b
MT = lambda: [(box((.012,.085,0), .014,.044,.046,.012), '#f2b84c'), ([ell((.026,.075,s*.026), .008,.010,.010) for s in (-1,1)], '#fff6c8')]
MC = lambda x=0, y=0: [(rx([(.0+x,.083+y,0,.043), (.05+x,.076+y,0,.036), (.10+x,.066+y,0,.024), (.15+x,.057+y,0,.012), (.178+x,.053+y,0,.005)], 0), '#f6c244'), ([ell((.045+x,.102+y,0), .024,.012,.026)], '#33507c')]
@P('taudochoi')
def f(): return [sculpt('than', toy(0), .0055, tris_max=1900), sculpt('muitu', MT(), .005, tris_max=500), sculpt('muichim', MC(), .005, tris_max=700)]
P('muidep')(lambda: sculpt('mui', MC(-.075, -.07), .005, tris_max=700))
P.run()
