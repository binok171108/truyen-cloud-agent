import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
P = Props('/home/user/book/ch29/src/_raw/props')
def lo(name, parts, res=.4, pivot=None):   # crisp thin pieces straight from the primitives
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); paint(o, col, ao=0, jitter=0); obs.append(o)
    ob = join(obs, name); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def tilt(c, t):
    a = math.radians(t); return lambda u, v, d: (c[0]+u, c[1]+v*math.cos(a)+d*math.sin(a), c[2]-v*math.sin(a)+d*math.cos(a))
CELL = lambda P, n: mix('#2a4a96', '#6a9ae0', ss(P[:,1]*1.1+P[:,0]*.5+nz3(P, 4)*.25-.55, -.5, .7))
def solar(c, w, h, t, nx, ny):
    T = tilt(c, t); cw, ch = (w-.06)/nx, (h-.06)/ny; fr = [box(T(0,s*(h/2-.012),.012), w/2, .018, .024, .006, (-t,0,0)) for s in (-1,1)] + [box(T(s*(w/2-.012),0,.012), .018, h/2, .024, .006, (-t,0,0)) for s in (-1,1)]
    return ([box(T(0,0,0), w/2-.01, h/2-.01, .016, .006, (-t,0,0))], '#c8d4e0'), (fr, '#f0f4f8'), [box(T(-w/2+.03+cw*(i+.5), -h/2+.03+ch*(j+.5), .018), cw/2-.007, ch/2-.007, .006, .002, (-t,0,0)) for i in range(nx) for j in range(ny)], T
# ── a
@P('tampin')
def f():
    bk, fr, cells, T = solar((0,.62,0), 1.2, .82, 42, 6, 4); L = [cap((s*.42,.0,.16), T(s*.42,-.36,-.03), .026) for s in (-1,1)] + [cap((s*.42,.0,-.34), T(s*.42,.30,-.03), .026) for s in (-1,1)] + [cap((s*.42,.05,.15), (s*.42,.05,-.33), .018) for s in (-1,1)]
    return [sculpt('than', [bk, fr, (L, '#4a86a6'), (tube([(-.5,.42,-.05), (-.62,.2,-.1), (-.70,.03,-.12), (-.95,.015,-.2)], .012), '#e8705c')], .0125, tris_max=2300), lo('o', [(cells, CELL)], .3)]
def cloth(nm, poly, col, extra=(), vox=.0068):
    wave = lambda ob: setV(ob, V(ob)+N(ob)*0+np.stack([np.zeros(len(V(ob))), -.010*np.sin(V(ob)[:,0]*38+V(ob)[:,2]*9), np.zeros(len(V(ob)))], 1))
    return sculpt(nm, [(extr(poly, .018), col)] + list(extra) + [([box((s*max(abs(p[0]) for p in poly[:2])*.7, .008, .0), .009,.026,.014,.004) for s in (-1,1)], '#f2b84c')], vox, tris_max=1300, strokes=wave)
P('ao1')(lambda: cloth('ao', [(-.09,0), (.09,0), (.20,-.05), (.17,-.15), (.105,-.12), (.105,-.42), (-.105,-.42), (-.105,-.12), (-.17,-.15), (-.20,-.05)], lambda P, n: mix('#e0604c', '#ff9c84', ss(P[:,1], -.42, -.05)), [(tube([(-.05,-.004,.010), (0,-.035,.012), (.05,-.004,.010)], .012), '#fff4dc'), (extr(star(.05,.024,5), .012, (0,-.20,.010)), '#ffe08a')]))
P('ao2')(lambda: cloth('khan', [(-.14,0), (.14,0), (.145,-.44), (-.145,-.44)], lambda P, n: mix('#f2b040', '#ffe09a', ss(P[:,1], -.42, -.02)), [(box((0,-.36,.009), .135,.012,.006,.004), '#fff8e8'), (box((0,-.325,.009), .135,.006,.006,.003), '#fff8e8')]))
P('ao3')(lambda: cloth('quan', [(-.12,0), (.12,0), (.15,-.38), (.03,-.38), (0,-.14), (-.03,-.38), (-.15,-.38)], '#5aa0cc', [(([cyl((-.05,-.09,.006), (-.05,-.09,.014), .022)]), '#ffe08a')]))
@P('chauao')
def f():
    b = lambda P, n: mix('#c89058', '#f0c888', ss(np.sin(P[:,1]*120)*np.sin(np.arctan2(P[:,2],P[:,0])*18), -.3, .6))
    return [sculpt('gio', [(lathe([(0,0), (.13,0), (.18,.16), (.19,.17), (.18,.18), (.165,.17), (.12,.02), (0,.02)]), b), ([ring((s*.185,.17,0), .035,.010, axis='x', n=14) for s in (-1,1)], '#a87048')], .0072, tris_max=1500), sculpt('do', [(ell((-.06,.17,.02), .085,.06,.08), '#e8705c'), (ell((.06,.18,-.02), .085,.065,.08), '#ffd98a'), (ell((.01,.20,.06), .07,.045,.055), '#5aa0cc')], .0072, tris_max=700)]
@P('quatnho')
def f():
    bl = [ell((math.cos(a)*.075, .30+math.sin(a)*.075, .055), .062,.036,.010,(0,18,math.degrees(a))) for a in np.linspace(0, 6.283, 4, endpoint=False)]
    return [sculpt('than', [(lathe(curve([(0,0), (.09,0), (.085,.02), (.03,.045), (0,.045)], 3)), '#4f9a78'), (cap((0,.04,0), (0,.24,-.01), .016), '#4f9a78'), (ell((0,.30,.0), .045,.045,.05), '#6cb890'), (ring((0,.30,.055), .155,.009, axis='z', n=30), '#fffaf0'), ([cap((0,.30,.078), (math.cos(a)*.155,.30+math.sin(a)*.155,.058), .0045) for a in np.linspace(0,6.283,8,endpoint=False)], '#fffaf0')], .0062, tris_max=2300), sculpt('canh', [(bl, '#f2b84c'), (ell((0,.30,.058), .022,.022,.016), '#e8705c')], .0052, tris_max=900, pivot=(0,.30,.055))]
@P('denban')
def f(): return [sculpt('than', [(lathe(curve([(0,0), (.075,0), (.07,.018), (.02,.035), (0,.035)], 3)), '#e8806a'), (cap((0,.03,0), (0,.24,0), .012), '#fff0d4'), (lathe([(.12,.22), (.055,.36), (.045,.36), (.108,.22)]), '#ffd98a')], .0062, tris_max=1500), sculpt('bong', [(ell((0,.245,0), .045,.05,.045), '#fff4c8')], .006, tris_max=300)]
# ── b
@P('dongho')
def f():   # big needle meter
    arc = [cap((math.sin(a)*.145,.235+math.cos(a)*.145,.075), (math.sin(a)*.17,.235+math.cos(a)*.17,.075), .005) for a in np.linspace(-1.05,1.05,9)]
    return [sculpt('than', [(box((0,.23,0), .22,.21,.07,.035), '#e8806a'), (cyl((0,.27,.055), (0,.27,.074), .178), '#fff8e8'), (ring((0,.27,.072), .18,.014, axis='z', n=30), '#c8d4dc'), (arc, '#4a4a60'), (box((.135,.36,.078), .028,.012,.003,.002,(0,0,-38)), '#5cb878'), ([box((s*.15,.015,0), .035,.018,.06,.008) for s in (-1,1)], '#5a4a5c'), ([ball((s*.1,.06,.075), .018) for s in (-1,1)], '#f2c45c')], .0062, tris_max=2300), sculpt('kim', [(cap((0,.235,.088), (0,.385,.088), .0065,.0025), '#d8403c'), (ball((0,.235,.086), .015), '#4a4a60')], .0040, tris_max=350, pivot=(0,.235,.088))]
@P('khay')
def f():   # test stand: base, two clips and wires
    return [sculpt('de', [(box((0,.02,0), .17,.02,.11,.012), wood('#d8b080','#a87c58')), (box((0,.05,0), .085,.012,.07,.006), '#e8f0f2'), ([cap((s*.12,.04,0), (s*.075,.085,0), .011,.007) for s in (-1,1)], '#c8a04c'), (tube([(-.15,.03,.02), (-.24,.03,.05), (-.34,.02,.0), (-.46,.05,-.02)], .008), '#e8504c'), (tube([(.15,.03,.06), (.05,.02,.14), (-.2,.012,.13), (-.42,.03,.04)], .008), '#3f6cb0')], .0062, tris_max=1500), sculpt('selen', [(cyl((0,.063,0), (0,.075,0), .06), lambda P, n: mix('#6a5a5c', '#a88c84', ss(n[:,1]+nz3(P, 60)*.4, .2, 1.2)))], .0045, tris_max=400)]
@P('silicon')
def f(): return sculpt('silicon', [(box((0,.008,0), .066,.0065,.066,.004), lambda P, n: mix('#6a82a8', '#dfeaf6', ss(np.sin((P[:,0]+P[:,2])*48)*.5+n[:,1]*.4, -.2, .9))), ([box((-.04+.04*k,.0155,0), .003,.002,.058,.001) for k in range(3)], '#f6fafc')], .0040, tris_max=500, clay_amp=.0004)
@P('denroi')
def f():   # desk lamp whose head leans to the left (-x); beam is its own see-through node
    hd = (-.40,.50,0)
    return [sculpt('than', [(lathe(curve([(0,0), (.10,0), (.095,.025), (.03,.045), (0,.045)], 3)), '#3f8ca8'), ([cap((0,.04,0), (.05,.32,0), .013), cap((.05,.32,0), (-.28,.58,0), .013), ball((.05,.32,0), .022), ball((-.28,.58,0), .02)], '#c8d4dc'), (lathe([(.03,.10), (.115,-.02), (.105,-.02), (.02,.085)], hd), '#3f8ca8'), (cap((-.28,.58,0), (-.38,.585,0), .02), '#3f8ca8')], .0068, tris_max=1900), sculpt('bong', [(ell((-.40,.495,0), .055,.045,.055), '#fff2c0')], .007, tris_max=300), sculpt('glass_tia', [(lathe([(0,.0), (.10,.48), (.0,.49)] if 0 else [(.095,.46), (.17,.03), (0,.03), (0,.46)], (-.40,0,0)), '#ffe48a')], .016, tris_max=400, clay_amp=0, ao=0, jitter=0)]
@P('duquay')
def f():   # little toy ferris wheel
    C = (0,.46,0); cols = ('#e8604c','#f2b84c','#5fb0c8','#7cc07a','#b08ad0','#f29eb6'); R = .30
    A = np.linspace(0, 6.283, 6, endpoint=False); rim = [ring((0,.46,z), R,.011, axis='z', n=36) for z in (-.05,.05)]; sp = [cap((0,.46,z), (math.cos(a)*R,.46+math.sin(a)*R,z), .007) for a in A for z in (-.05,.05)]
    cab = [([ell((math.cos(a)*R,.46+math.sin(a)*R,0), .052,.052,.045)], cols[k]) for k, a in enumerate(A)]
    return [sculpt('de', [(box((0,.015,0), .27,.016,.14,.01), '#4a86a6'), ([cap((s*.17,.03,z), (0,.46,z), .014) for s in (-1,1) for z in (-.085,.085)], '#fff0d4'), (box((.0,.055,.05), .07,.035,.04,.012), '#e8806a'), (extr(star(.035,.016,5), .012, (0,.055,.093)), '#ffe28a')], .0070, tris_max=1700), sculpt('banh', [(rim+sp, '#f4f8fa'), (cyl((0,.46,-.07), (0,.46,.07), .028), '#f2b84c')] + cab, .0066, tris_max=3600, pivot=C)]
@P('pinnho')
def f():
    bk, fr, cells, T = solar((0,.15,0), .34, .26, 62, 4, 3); return [sculpt('than', [bk, fr, ([cap((s*.12,0,-.08), T(s*.12,.05,-.02), .012) for s in (-1,1)] + [cap((s*.12,0,.06), T(s*.12,-.08,-.02), .012) for s in (-1,1)] + [cap((-.12,.008,-.08), (.12,.008,-.08), .009)], '#c8a04c'), (tube([(.14,.10,.0), (.22,.05,.03), (.30,.015,.05), (.44,.03,.05)], .008), '#e8504c')], .0066, tris_max=1500), lo('o', [(cells, CELL)], .3)]
P('biache')(lambda: sculpt('bia', [(box((0,0,0), .22,.008,.17,.006), speck('#d8a870','#b8865a',30)), (box((0,.010,.0), .06,.004,.05,.002), '#fff4dc'), (cap((.22,0,0), (.34,.0,.02), .012), '#8e6656')], .0062, tris_max=700))
@P('vetinh')
def f():   # small round satellite with six rods and tiny blue squares
    rods = [cap((0,0,0), (.34*x,.34*y,.34*z), .009,.006) for x, y, z in ((1,.25,.2),(-1,.25,.2),(.2,1,.0),(.1,-1,.1),(.4,.1,-1),(-.3,.1,1))]
    sq = [(math.cos(a)*math.cos(e), math.sin(e), math.sin(a)*math.cos(e), a, e) for a, e in ((1.2,.5),(2.2,.2),(.5,-.1),(1.7,-.45),(2.9,.6),(-.6,.3),(-1.6,.0))]
    return [sculpt('than', [(ell((0,0,0), .13,.13,.13), metal('#c8d4e0','#ffffff','#8494b0')), (rods, '#e8c060'), (ring((0,0,0), .131,.008, axis='y', n=30), '#e8806a')], .0072, tris_max=2000), lo('o', [([ell((x*.128,y*.128,z*.128), .030,.030,.030) for x, y, z, a, e in sq], '#3a5cb0')], .35)]
# ── c
@P('pinxoay')
def f():   # turning panel on a post
    bk, fr, cells, T = solar((0,.86,.03), .98, .66, 38, 5, 3); return [sculpt('chan', [(lathe(curve([(0,0), (.16,0), (.14,.04), (.05,.07), (0,.07)], 3)), '#e4e0d4'), (cap((0,.05,0), (0,.72,0), .036,.03), '#c8d4dc'), (cyl((0,.70,0), (0,.78,0), .055), '#4a86a6')], .0105, tris_max=900),
        sculpt('mat', [bk, fr, ([cap((0,.76,0), T(0,-.05,-.03), .03)], '#4a86a6')], .0115, tris_max=1500, pivot=(0,.76,0)), lo('o', [(cells, CELL)], .3, pivot=(0,.76,0))]
@P('mattroi')
def f(): return sculpt('nang', [(ell((0,0,0), .74,.74,.30), lambda P, n: mix('#ffb63c', '#ffe680', ss(n[:,2]*.7+n[:,1]*.4, -.1, .9))), ([cap((math.cos(a)*.84,math.sin(a)*.84,0), (math.cos(a)*1.12,math.sin(a)*1.12,0), .085,.03) for a in np.linspace(0,6.283,12,endpoint=False)], '#ffc24c'), ([ell((s*.24,.08,.29), .055,.075,.03) for s in (-1,1)], '#8a5434'), ([ell((s*.42,-.10,.25), .09,.055,.03) for s in (-1,1)], '#ff9a7a'), (tube([(-.16,-.14,.30), (-.08,-.20,.315), (0,-.22,.32), (.08,-.20,.315), (.16,-.14,.30)], .022), '#8a5434')], .026, tris_max=2600)
@P('tudien')
def f():   # battery cabinet with a socket on its right side
    return [sculpt('than', [(box((0,.36,0), .24,.32,.17,.03), '#f0f4ee'), (box((0,.70,0), .27,.028,.20,.015), '#f2a84c'), ([box((s*.17,.025,0), .04,.028,.14,.01) for s in (-1,1)], '#5a6a84'), ([box((-.10+.10*k,.50,.172), .032,.055,.008,.008) for k in range(3)], '#a8e0b8'), (extr([(.035,.40), (-.045,.27), (-.005,.27), (-.035,.16), (.05,.30), (.01,.30)], .02, (0,-.0,.172)), '#f2b84c'), (cyl((.24,.38,.02), (.262,.38,.02), .055), '#4a86a6'), ([cyl((.258,.38+s*.02,.02), (.266,.38+s*.02,.02), .009) for s in (-1,1)], '#2f3c58')], .0088, tris_max=2100), sculpt('denbao', [(ell((.16,.62,.172), .022,.022,.014), '#e8f8d0')], .006, tris_max=250)]
@P('phich')
def f():   # plug on its cord; origin = the plug's face, pointing to -x
    return sculpt('phich', [(cyl((.0,0,0), (.085,0,0), .042,.030), '#e8705c'), ([cap((.0,s*.02,0), (-.035,s*.02,0), .007) for s in (-1,1)], '#e8d088'), (tube([(.08,0,0), (.16,-.03,.0), (.26,-.17,-.02), (.40,-.27,-.06), (.58,-.29,-.12)], .014), '#4a5a80')], .0062, tris_max=1100)
@P('dendh')
def f():   # lighthouse lamp with two beams
    beam = lambda s: lathe([(.05,0), (.62,2.6), (0,2.6), (0,0)], (0,.22,0), (0,0,-90*s))
    return [sculpt('den', [(lathe(curve([(0,.0), (.14,.02), (.18,.2), (.13,.38), (0,.41)], 4)), '#fff2b8')], .014, tris_max=700), sculpt('glass_chum', [([beam(1), beam(-1)], '#fff0a0')], .05, tris_max=700, clay_amp=0, ao=0, jitter=0, pivot=(0,.22,0))]
P.run()
