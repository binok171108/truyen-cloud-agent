import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
from PIL import ImageFont
P = Props('/home/user/book/ch31/src/_raw/props')
def lo(name, parts, res=.4, pivot=None):   # crisp trim made straight from the primitives
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); paint(o, col, ao=0, jitter=0); obs.append(o)
    ob = join(obs, name); vmat(ob, name); pivot and set_pivot(ob, pivot); return ob
FNT = '/home/user/book/tools/blender/fonts/Baloo2-Bold.ttf'
def letters(name, items, col, depth=.012, pivot=None):   # real letters: items = [(text, x left, y baseline, z, height of the font)]
    obs = []; f = bpy.data.fonts.load(FNT, check_existing=True)
    for t, x, y, z, s in items:
        cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.font = f; cu.size = s; cu.extrude = depth/2; cu.resolution_u = 3; o = link(bpy.data.objects.new('t', cu)); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
        co = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', co); co = co.reshape(-1,3); me.vertices.foreach_set('co', np.stack([co[:,0]+x, -(co[:,2]+z), co[:,1]+y], 1).ravel()); me.update(); q = link(bpy.data.objects.new('t', me)); paint(q, col, ao=0, jitter=0); obs.append(q)
    ob = join(obs, name); vmat(ob, name); pivot and set_pivot(ob, pivot); return ob
def bw(t, s):   # width of a line as Blender sets it
    f = bpy.data.fonts.load(FNT, check_existing=True); cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.font = f; cu.size = s; o = link(bpy.data.objects.new('t', cu)); bpy.context.view_layer.update(); w = o.dimensions.x; bpy.data.objects.remove(o); return w
def adv(t, s, ref='nho mang ba la thu'): f = ImageFont.truetype(FNT, 200); return f.getlength(t)/f.getlength(ref)*bw(ref, s)
CLAY = lambda P, n: mix('#c07c5c', '#f2c09a', ss(n[:,1]*.6+n[:,2]*.45+nz3(P, 16)*.3, -.6, .9))
WET = lambda P, n: mix('#a8684c', '#e0a27c', ss(n[:,1]*.5+n[:,2]*.6+nz3(P, 14)*.25, -.5, .95))
INKC = '#7c4a40'
@P('vien')
def f(): return sculpt('non', [(lathe([(0,0), (.052,0), (.055,.008), (.036,.055), (.012,.10), (0,.104)]), CLAY)], .0055, tris_max=700)
@P('trung')
def f(): return sculpt('trung', [(ell((0,.052,0), .062,.050,.046), lambda P, n: mix('#4a7ea0', '#a8dcec', ss(n[:,1]+n[:,2]*.4, -.6, .9))), (ring((0,.052,0), .047,.006, axis='x', n=18), '#fff2d8')], .0055, tris_max=900)
@P('caudat')
def f():   # hollow clay ball: open half first, then its lid, then the marks pressed outside
    R = .17
    ball_ = lathe([(0,.012), (.07,.016), (.125,.05), (.162,.11), (.170,.165), (.150,.168), (.138,.115), (.10,.066), (.05,.045), (0,.042)], n=34)
    lid = lathe([(.171,.165), (.160,.235), (.118,.300), (.055,.333), (0,.338), (0,.30), (.10,.27), (.145,.20), (.15,.165)], n=34)
    m = [sculpt('dau1', [(cap((-.082,.165,.139), (-.074,.115,.152), .017,.005), INKC)], .0045, tris_max=300), sculpt('dau2', [(cap((-.008,.172,.160), (0,.120,.170), .017,.005), INKC)], .0045, tris_max=300), sculpt('dau3', [(ell((.076,.146,.146), .021,.026,.012,(0,24,0)), '#3f7ca0')], .0045, tris_max=300)]
    return [sculpt('nua', [(ball_, CLAY)], .0085, tris_max=1700), sculpt('nap', [(lid, CLAY)], .0085, tris_max=1500, pivot=(0,.165,0)), *m]
LEAN = 20
def tilt(p, y0=.03, z0=.02): a = math.radians(LEAN); x, y, z = p; return (x, y0+y*math.cos(a)+z*math.sin(a), z0-y*math.sin(a)+z*math.cos(a))   # tablet plane -> prop space, leaning back
def plate(W=.33, H=.24): return box(tilt((0,H,0)), W, H, .038, .036, (-LEAN,0,0))
def stand(): return [([box((0,.012,.0), .30,.014,.17,.006), box((0,.035,.085), .32,.026,.02,.008), *[cap((s*.24,.02,-.13), (s*.20,.40,-.16), .015) for s in (-1,1)], cap((-.22,.36,-.155), (.22,.36,-.155), .013)], wood('#c89468','#8c6050',40))]
def wedge(x, y, a, k=1.0):   # one press of the reed: a deep triangular head and a thin tail (in tablet plane)
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); q = lambda u, v: tilt((x+u*c-v*s, y+u*s+v*c, .040)); return [cap(q(-.019*k,.034*k), q(.019*k,.034*k), .0095*k), cap(q(-.012*k,.026*k), q(0,.0*k), .0085*k,.007*k), cap(q(.012*k,.026*k), q(0,.0), .0085*k,.007*k), cap(q(0,.02*k), q(0,-.062*k), .0085*k,.0028*k)]
@P('tamdat')
def f():   # wet clay tablet: a drawn ear of barley on the left, six quick wedges on the right
    ear = [cap(tilt((-.16,.07,.040)), tilt((-.16,.34,.040)), .0062)]+[cap(tilt((-.16,.19+.045*k,.040)), tilt((-.16+s*.052,.225+.045*k,.040)), .0058,.0045) for k in range(4) for s in (-1,1)]+[cap(tilt((-.16+s*.052,.225+.045*k,.040)), tilt((-.16+s*.012,.25+.045*k,.040)), .0045) for k in range(4) for s in (-1,1)]
    W6 = [(.16,.385,0,1.05), (.10,.30,24,1.0), (.22,.30,-24,1.0), (.10,.21,24,1.0), (.22,.21,-24,1.0), (.16,.135,0,1.05)]
    return [sculpt('gia', stand(), .0085, tris_max=900), sculpt('tam', [(plate(), WET)], .0095, tris_max=900), sculpt('luave', [(ear, INKC)], .0042, tris_max=1100)]+[sculpt(f'net{k+1}', [(wedge(*w), INKC)], .0042, tris_max=300, pivot=tilt((w[0],w[1],.04))) for k, w in enumerate(W6)]
@P('tam33')
def f():   # the real puzzle: 3 rings + 3 wedges + a jar = 33 jars of oil
    rg = [cap(tilt((-.20+.10*k+math.cos(a)*.030,.36+math.sin(a)*.030,.041)), tilt((-.20+.10*k+math.cos(a+.45)*.030,.36+math.sin(a+.45)*.030,.041)), .0088) for k in range(3) for a in np.arange(0,6.28,.449)]
    jar = [cap(tilt(a), tilt(b), .0085) for a, b in (((.16,.36,.04),(.24,.36,.04)), ((.17,.36,.04),(.175,.31,.04)), ((.23,.36,.04),(.225,.31,.04)), ((.175,.31,.04),(.13,.24,.04)), ((.225,.31,.04),(.27,.24,.04)), ((.13,.24,.04),(.17,.12,.04)), ((.27,.24,.04),(.23,.12,.04)), ((.17,.12,.04),(.23,.12,.04)), ((.135,.235,.04),(.265,.235,.04)))]
    return [sculpt('gia', stand(), .0085, tris_max=900), sculpt('tam', [(plate(), WET)], .0095, tris_max=900), sculpt('vong', [(rg, INKC)], .0046, tris_max=1200, pivot=tilt((-.10,.36,.04))), sculpt('net', [([wedge(-.20+.10*k, .19, 0, 1.15) for k in range(3)], INKC)], .0044, tris_max=700, pivot=tilt((-.10,.19,.04))), sculpt('hu', [(jar, '#2f6c90')], .0046, tris_max=900, pivot=tilt((.20,.24,.04)))]
@P('quesay')
def f(): return sculpt('que', [(cap((0,0,0), (.05,.30,.10), .0105,.013), stripes('#d8b45c','#f4e09c', 60, 1, .8)), (box((0,.0,.0), .012,.012,.009,.002,(0,0,45)), '#b88c48')], .0048, tris_max=700)
SAND = lambda P, n: mix('#cc8c64', '#ffdcac', ss(n[:,1]*.5+n[:,2]*.7+nz3(P, 9)*.3, -.5, .9))
def slab(w, h): return [box((0,h/2,0), w/2,h/2,.055,.04), ell((0,h*.98,0), w*.42,.05,.05)]
@P('dabo')
def f():   # standing slab; the carved ox head turns upside down and becomes the letter A
    c = (0,.52); s = 1.0; Z = .060; T = '#2f8f9c'
    V3 = lambda x, y, z=Z: (c[0]+x, c[1]+y, z)
    head = [cap(V3(0,-.20), V3(-.155,.17), .024), cap(V3(0,-.20), V3(.155,.17), .024), cap(V3(-.105,.045), V3(.105,.045), .022)]
    face = [ell(V3(-.045,-.02,Z), .013,.017,.010), ell(V3(.045,-.02,Z), .013,.017,.010), ell(V3(-.012,-.135,Z+.012), .006,.008,.008), ell(V3(.012,-.135,Z+.012), .006,.008,.008), cap(V3(-.16,.045), V3(-.20,.085), .012,.007), cap(V3(.16,.045), V3(.20,.085), .012,.007)]
    return [sculpt('da', [(slab(.66, .98), SAND), ([box((0,.03,0), .37,.04,.10,.02)], '#e0a478'), (ring((0,.52,.052), .27,.008, axis='z', n=36), '#a8644c')], .0135, tris_max=1700, clay_amp=.005), sculpt('dau', [(head, T)], .0062, tris_max=900, pivot=(c[0],c[1],Z)), sculpt('mat', [(face, INKC)], .0042, tris_max=700, pivot=(c[0],c[1],Z))]
@P('danha')
def f():   # a house plan and the letter B that grew out of it
    T = '#d8604c'; Z = .060; sq = [(-.10,.62), (-.10,.80), (.10,.80), (.10,.62), (.02,.62)]
    return [sculpt('da', [(slab(.62, .98), SAND), ([box((0,.03,0), .35,.04,.10,.02)], '#e0a478')], .0135, tris_max=1500, clay_amp=.005), sculpt('nha', [([cap((a[0],a[1],Z),(b[0],b[1],Z), .018) for a, b in zip(sq[:-1], sq[1:])], T)], .0055, tris_max=700, pivot=(0,.71,Z)), sculpt('mui', [([cap((0,.545,Z),(0,.46,Z), .012), cap((0,.45,Z),(-.035,.49,Z), .012), cap((0,.45,Z),(.035,.49,Z), .012)], INKC)], .0048, tris_max=400), letters('chuB', [('B', -adv('B',.34)/2, .16, Z, .34)], T, .03, pivot=(0,.27,Z))]
@P('bangtin')
def f():   # note board on an easel: 'nho mang ba la thu' waiting for its marks
    W_, H = .60, .36; cy = .74; Z = .032
    L = [('nho mang', .66), ('ba la thu', .60)]; S = .30; it = []; pos = {}
    for k, (t, _) in enumerate(L):
        w = adv(t, S); x0 = -w/2; y = cy+.055-.27*k
        it.append((t, x0, y, Z-.004, S))
        for i, ch in enumerate(t): pos[(k,i)] = (x0+adv(t[:i], S)+adv(ch, S)/2, y)
    xh = bw('ooo', S)/3*.98; print('XH', xh, bw('o',S)); C = '#e0584c'
    hook = lambda x, y: [cap((x,y,Z),(x+.018,y+.012,Z), .0085), cap((x+.018,y+.012,Z),(x+.020,y+.034,Z), .0085,.007)]
    sac = lambda x, y: [cap((x-.012,y,Z),(x+.020,y+.034,Z), .0085,.011)]
    (ox_, oy), (ax, ay), (ux, uy) = pos[(0,2)], pos[(1,4)], pos[(1,8)]; m = [('d1', hook(ox_+.036, oy+xh*.78), (ox_+.045,oy+xh*.9,Z)), ('d2', sac(ox_-.002, oy+xh*1.14), (ox_,oy+xh*1.25,Z)), ('d3', sac(ax, ay+xh*1.14), (ax,ay+xh*1.25,Z)), ('d4', hook(ux+.042, uy+xh*.80), (ux+.05,uy+xh*.9,Z))]
    return [sculpt('khung', [(box((0,cy,-.0), W_,H,.018,.014), '#fffaf0'), ([box((0,cy+s*H,.004), W_+.03,.022,.028,.01) for s in (-1,1)]+[box((s*W_,cy,.004), .022,H+.03,.028,.01) for s in (-1,1)], '#4a96b8'), ([cap((s*.46,.0,-.01), (s*.34,cy+H+.10,-.055), .020) for s in (-1,1)]+[cap((0,.0,-.34), (0,cy+H,-.06), .018), cap((-.46,.35,-.0), (.46,.35,-.0), .017)], wood('#d8a878','#94685a',30,1)), (ell((0,cy+H+.045,.02), .035,.035,.02), '#f2c45c')], .0125, tris_max=2300), letters('chu', it, '#3f5a80', .016)]+[sculpt(n, [(p, C)], .0036, tris_max=300, pivot=pv) for n, p, pv in m]
@P('butmau')
def f(): return sculpt('but', [(cap((0,.03,0), (.05,.22,.06), .014), '#e0584c'), (cap((0,.0,-.008), (.005,.03,0), .003,.012), '#5c3440'), (cap((.05,.22,.06), (.055,.24,.067), .015), '#fff4e0')], .0045, tris_max=500)
@P('ga')   # only for the notebook page
def f(): return sculpt('ga', [([ell((0,.17,0), .15,.115,.10), ball((.115,.30,0), .066), ell((-.15,.25,0), .06,.09,.035,(0,0,24))], lit('#e8d8c4','#ffffff',-.5,.7)), ([ell((.115,.375,0), .04,.032,.014), ell((.15,.255,0), .015,.028,.014)], '#e8483c'), ([cap((.17,.30,0), (.215,.288,0), .017,.005)], '#f2a43c'), ([ball((.145,.315,s*.055), .011) for s in (-1,1)], '#3a2a30'), ([cap((q*.05,.08,q*.03),(q*.05,.0,q*.03), .011) for q in (-1,1)]+[cap((q*.05,.006,q*.03),(q*.05+.05,.004,q*.03+d), .009,.005) for q in (-1,1) for d in (-.03,0,.03)], '#f2a43c')], .007, tris_max=1500)
P.run()
