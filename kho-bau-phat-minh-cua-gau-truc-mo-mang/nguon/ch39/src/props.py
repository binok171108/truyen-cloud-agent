import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
P = Props('/home/user/book/ch39/src/_raw/props')
def lo(name, parts, res=.4, pivot=None):   # crisp trim made straight from the primitives
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); paint(o, col, ao=0, jitter=0); obs.append(o)
    ob = join(obs, name); vmat(ob, name)
    if pivot: q = B(pivot); ob.data.transform(Matrix.Translation(-Vector(q))); ob.location = q
    return ob
CR = '#fff6e4'
def glyphL(x, y, z, h, r): return [cap((x-h*.22,y+h*.5,z), (x-h*.22,y-h*.5,z), r), cap((x-h*.22,y-h*.5,z), (x+h*.28,y-h*.5,z), r)]
def glyphO(x, y, z, h, r): return tube([(x+h*.32*math.cos(a), y+h*.5*math.sin(a), z) for a in np.linspace(0, 2*math.pi, 15)], r)
# ── máy tính của bưu cục, dáng tự vẽ: màn hình tròn góc trên chân gỗ
@P('maytinh')
def f():
    Z = .038; Y = .315
    scr = lambda P, n: mix('#8fd8ea', '#dff6f4', ss(P[:,1], Y-.16, Y+.16))
    face = [([ell((0,Y+.01,Z+.004), .078,.075,.012)], '#f6cfa8'), ([ell((0,Y+.052,Z+.006), .088,.05,.014), ell((-.082,Y-.01,Z+.004), .024,.062,.012), ell((.082,Y-.01,Z+.004), .024,.062,.012)], '#4a3440'), ([ell((s*.030,Y+.0,Z+.018), .0105,.0135,.006) for s in (-1,1)], '#3a2a36'), ([ball((s*.030+.004,Y+.006,Z+.024), .0035) for s in (-1,1)], '#ffffff'), ([ell((s*.050,Y-.024,Z+.015), .013,.008,.005) for s in (-1,1)], '#f49a94'), (tube([(.022*math.sin(t), Y-.026-.012*math.cos(t), Z+.018) for t in np.linspace(-1.1,1.1,6)], .0032), '#b8504c'), ([ell((0,Y-.125,Z), .10,.052,.012)], '#f2a04c'), ([ell((.105,Y+.07,Z+.008), .022,.02,.007), ell((.128,Y+.055,Z+.008), .022,.02,.007)], '#f2648c')]
    return [sculpt('than', [(box((0,Y,-.005), .27,.195,.032,.03), '#4a94a8'), (box((0,.075,-.02), .035,.07,.025,.012), '#d8a468'), (box((0,.014,.0), .15,.014,.085,.012), '#d8a468'), (box((0,.014,.20), .20,.012,.062,.01), CR), ([box((-.15+.05*i,.028,.17+.032*j), .019,.006,.012,.004) for i in range(7) for j in range(3)], '#7fb4c4')], .0085, tris_max=2600),
        lo('manhinh', [(box((0,Y,.024), .238,.163,.008,.012), scr)], .4),
        lo('manThu', [(box((0,Y,Z), .105,.07,.006,.006), '#fffaf0'), ([cap((s*.1,Y+.064,Z+.009), (0,Y-.012,Z+.009), .005) for s in (-1,1)], '#e87a64'), (ell((.0,Y-.012,Z+.011), .018,.017,.006), '#e8604c'), ([box((-.165,Y+.03-.03*k,Z), .03-.006*k,.006,.004,.003) for k in range(3)], '#ffffff')], .45),
        lo('manNa', face, .5),
        lo('manLa', [(box((0,Y,Z-.004), .238,.163,.006,.008), '#54649a'), ([ell((-.09,Y+.03,Z+.004), .052,.056,.008), ell((-.09,Y-.10,Z+.002), .10,.062,.008)], '#2f3b66'), (box((.10,Y+.02,Z+.002), .105,.085,.006,.02), CR), (tube([(.10+.032*math.sin(a), Y+.055+.030*math.cos(a), Z+.014) for a in np.linspace(-1.5,2.6,8)]+[(.10,Y+.005,Z+.014), (.10,Y-.012,Z+.014)], .0095), '#e8604c'), (ball((.10,Y-.040,Z+.014), .012), '#e8604c')], .45)]
# ── bức tranh của Cốm: biển, thuyền, mặt trời, trái tim, cây dừa. Cùng một hàm màu cho tranh nguyên và bốn gói
BW, BH = .22, .17
def clip(poly, x0, x1, y0, y1):   # cut a shape to the piece's own rectangle
    for ax, v, sg in ((0,x0,1), (0,x1,-1), (1,y0,1), (1,y1,-1)):
        out = []
        for a, b in zip(poly, poly[1:]+poly[:1]):
            ia, ib = sg*(a[ax]-v) >= 0, sg*(b[ax]-v) >= 0
            if ia: out.append(a)
            if ia != ib: t = (v-a[ax])/(b[ax]-a[ax]); out.append((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t))
        poly = out
        if len(poly) < 3: return []
    return poly
def disc(x, y, r, n=22): return [(x+r*math.cos(k*2*math.pi/n), y+r*math.sin(k*2*math.pi/n)) for k in range(n)]
def leaf(x, y, a, L=.075, w=.017): c, s_ = math.cos(a), math.sin(a); q = [(0,0), (L*.35,w), (L*.75,w*.7), (L,0), (L*.75,-w*.5), (L*.35,-w*.6)]; return [(x+p*c-r_*s_, y+p*s_+r_*c-.02*(p/L)**2) for p, r_ in q]
def wavy(y0, a, f, p, lo_=-.17): return [(-.22+.44*k/40, y0+a*math.sin(f*k/40+p)) for k in range(41)]+[(.22,lo_), (-.22,lo_)]
heart = lambda x, y, r: [(x+r*.062*16*math.sin(t)**3, y+r*.062*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0, 2*math.pi, 22)[:-1]]
ART = [([(-.22,-.17), (.22,-.17), (.22,.17), (-.22,.17)], '#a4dcf4'), ([(-.22,-.17), (.22,-.17), (.22,.045), (-.22,.045)], '#c8ecf6'), (disc(-.135,.095,.062), '#ffe9a0'), (disc(-.135,.095,.043), '#ffb43c'),
    (disc(.045,.135,.020), '#ffffff'), (disc(.070,.140,.024), '#ffffff'), (disc(.096,.134,.018), '#ffffff'), (wavy(-.025,.008,20,0), '#58b0de'), (wavy(-.075,.008,22,2), '#3f8cc8'), (wavy(-.122,.007,20,1), '#2f70b0'),
    ([(.07,-.17), (.085,-.075), (.12,-.035), (.17,-.022), (.22,-.035), (.22,-.17)], '#f6d890'), ([(.147,-.03), (.162,-.03), (.170,.02), (.176,.075), (.164,.075), (.156,.02)], '#a06a48')]+[(leaf(.170,.075,a), c) for a, c in ((.15,'#4fae5c'), (1.0,'#3f9c54'), (1.9,'#4fae5c'), (2.9,'#3f9c54'), (3.6,'#5cbc64'), (-.55,'#5cbc64'))]+[
    ([(-.052,-.045), (-.044,-.045), (-.044,.130), (-.052,.130)], '#8a5a44'), ([(-.040,-.028), (.052,-.028), (-.040,.122)], '#fffaf0'), ([(-.056,-.028), (-.118,-.028), (-.056,.092)], '#ffd45c'), ([(-.135,-.040), (.065,-.040), (.040,-.088), (-.105,-.088)], '#e8604c'), ([(-.127,-.055), (.057,-.055), (.052,-.064), (-.122,-.064)], '#fffaf0'), (heart(.092,.070,.026), '#f0508c')]
def sheet(name, w, h, ox=0, oy=0):   # flat painted shapes laid on a stiff card, crisp edges
    parts = [(box((0,0,-.002), w/2+.002, h/2+.002, .007, .002), CR)]; k = 0
    for poly, c in ART:
        q = clip([(float(a), float(b)) for a, b in poly], ox-w/2, ox+w/2, oy-h/2, oy+h/2)
        if q: k += 1; parts.append((extr([(a-ox, b-oy) for a, b in q], .004, (0,0,.005+.0007*k)), c))
    return lo(name, parts, .4)
@P('tranh')
def f(): return sheet('tranh', .44, .34)
SO = {1: [[(-.008,.012), (.003,.020), (.003,-.020)]], 2: [[(-.012,.010), (-.006,.020), (.006,.020), (.012,.010), (.008,.0), (-.013,-.020), (.014,-.020)]], 3: [[(-.012,.018), (.010,.018), (-.001,.003), (.010,-.003), (.011,-.013), (.002,-.021), (-.012,-.016)]], 4: [[(.005,-.021), (.005,.020), (-.014,-.008), (.014,-.008)]]}
for k, (ox, oy) in {1: (-.11,.085), 2: (.11,.085), 3: (-.11,-.085), 4: (.11,-.085)}.items():
    def f(k=k, ox=ox, oy=oy):
        a = sheet('manh', BW, BH, ox, oy); q = [cap((p[0]*1.5,p[1]*1.5,.036), (r[0]*1.5,r[1]*1.5,.036), .0068) for l in SO[k] for p, r in zip(l[:-1], l[1:])]
        return [a, lo('so', [(cyl((0,0,.012), (0,0,.030), .047), '#fffaf0'), (cyl((0,0,.012), (0,0,.026), .054), ('#e8604c','#3f86c0','#4fa064','#8a62c4')[k-1]), (q, '#4a3a58')], .55)]
    P(f'goi{k}')(f)
# ── máy điện báo đánh chữ: bàn phím to, cuộn giấy, không có màn hình
def key(name, x, y, z, ch, col): return lo(name, [(box((x,y,z), .046,.014,.040,.010), col), (glyphL(0,0,0,.042,.0055) if 0 else [cap((x+a[0],y+.0165,z-a[1]), (x+b[0],y+.0165,z-b[1]), .0052) for a, b in ch], '#4a3a58')], .5, pivot=(x,y,z))
L_ = [((-.012,.020),(-.012,-.018)), ((-.012,-.018),(.014,-.018))]; O_ = [((.015*math.cos(a),.020*math.sin(a)), (.015*math.cos(b),.020*math.sin(b))) for a, b in zip(np.linspace(0,6.283,13)[:-1], np.linspace(0,6.283,13)[1:])]
@P('may')
def f():
    return [sculpt('than', [([box((0,.09,-.06), .30,.09,.14,.03), box((0,.035,.10), .30,.035,.11,.02)], '#6f9cb4'), (box((0,.215,-.10), .27,.045,.08,.025), '#e8dcc4'), (cyl((-.24,.29,-.10), (.24,.29,-.10), .052), '#fffaf0'), ([cyl((s*.27,.29,-.10), (s*.245,.29,-.10), .062) for s in (-1,1)], '#4a5a78'), ([box((-.15+.075*i,.074,.045+.0*i), .027,.012,.018,.006) for i in range(5)]+[box((s*.215,.074,.125), .05,.012,.04,.006) for s in (-1,1)], CR), (box((0,.066,.19), .13,.010,.014,.005), CR), ([ball((.22+.035*k,.135,.075), .012) for k in range(2)], '#ffb43c')], .0088, tris_max=2600),
        lo('giay', [(box((0,.36,-.055), .20,.085,.004,.003,(-14,0,0)), '#fffdf4'), ([box((-.05+.02*(k%2),.385-.03*k,-.047-.0075*k*-1-.0), .10,.004,.003,.002,(-14,0,0)) for k in range(3)], '#9ab0c4')], .4), key('phimL', -.062, .084, .122, L_, '#ffd45c'), key('phimO', .062, .084, .122, O_, '#ff9c7c')]
# ── máy của anh Bill: tủ nhỏ, đèn báo, giấy in chạy ra
@P('maybill')
def f():
    lamps = lambda c: [ball((-.20+.057*i,.118+.045*j,.106), .0145) for i in range(8) for j in range(2)]
    return [sculpt('than', [(box((0,.115,-.02), .29,.115,.12,.028), '#e8a45c'), (box((0,.255,-.05), .25,.04,.08,.022), '#f6ead2'), ([cyl((-.21,.33,-.05), (.21,.33,-.05), .05)], '#fffaf0'), ([cyl((s*.24,.33,-.05), (s*.215,.33,-.05), .06) for s in (-1,1)], '#4a5a78'), (box((0,.14,.100), .245,.055,.006,.006), '#4a5a78'), (box((0,.045,.103), .24,.024,.008,.006), '#f6ead2')], .0085, tris_max=2600),
        lo('giay', [(box((0,.455,-.012), .19,.13,.004,.003,(-8,0,0)), '#fffdf4')], .4), lo('den', [(lamps(0)[::2], '#8ff0b8'), (lamps(0)[1::2], '#ffd45c')], .34), lo('tat', [(lamps(0), '#76809c'), ([cap((-.05,.50,.02),(.05,.40,.03),.009), cap((.05,.50,.02),(-.05,.40,.03),.009)], '#e8604c')] if 0 else [(lamps(0), '#76809c')], .34),
        lo('inL', [(glyphL(-.075,.47,.004,.11,.0115), '#3a4a78')], .5), lo('inO', [(glyphO(.075,.47,.004,.11,.0115), '#c8503c')], .5)]
P('ongnghe')(lambda: sculpt('ong', [(tube([(-.075,.0,0), (-.04,.022,0), (.04,.022,0), (.075,.0,0)], .0135), '#e8604c'), ([ell((s*.078,-.010,0), .026,.022,.026) for s in (-1,1)], '#c84a3c')], .0042, tris_max=800))
def tile(ch, col): return lambda: lo('chu', [(box((0,0,0), .098,.098,.016,.022), col), (box((0,0,.012), .080,.080,.009,.016), '#fffaf0'), ((glyphL if ch == 'L' else glyphO)(0,0,.026,.088,.011), '#4a3a58')], .5)
P('chuL')(tile('L', '#ffc23c')); P('chuO')(tile('O', '#ff8a6c'))
@P('nhatky')
def f():
    g = [cap((-.10,.075-.028*k,.014), (-.035+.012*(k%2),.075-.028*k,.014), .0035) for k in range(5)]
    return [sculpt('so', [(box((0,0,-.004), .185,.125,.009,.008), '#4a7c94'), ([box((s*.09,0,.006), .084,.112,.006,.006,(0,s*-3,0)) for s in (-1,1)], '#fffaf0')], .0062, tris_max=1100), lo('chu', [(g, '#8aa0b8'), (glyphL(.062,.02,.018,.085,.0085), '#3a4a78'), (glyphO(.125,.02,.018,.085,.0085), '#c8503c'), (cap((.03,-.055,.016), (.15,-.055,.016), .004), '#f2a04c')], .45)]
# ── biển cắt đôi: hai đường cáp, tàu thả cáp, mỏ neo
CA = [(-1.56,.755,-.02), (-1.43,.72,.06), (-1.24,.40,.075), (-1.02,.075,.09), (-.6,.04,.10), (0,.035,.115), (.6,.04,.10), (1.02,.075,.09), (1.24,.40,.075), (1.43,.72,.06), (1.56,.755,-.02)]
CB = [(-1.60,.765,-.05), (-1.36,.66,.065), (-1.12,.24,.075), (-.82,.10,.075), (-.52,.12,.08), (-.36,.34,.08), (-.27,.62,.07), (-.14,.735,.03)]; CB = CB+[(-x,y,z) for x, y, z in CB[::-1]]
@P('capA')
def f(): return sculpt('day', [(tube(curve(CA, 4), .0185), stripes('#ff9444', '#ffd07c', 95, 0))], .0085, tris_max=2600, pivot=(-1.56,.755,-.02))
@P('capB')
def f(): return sculpt('day', [(tube(curve(CB, 3), .0165), '#a468e4'), ([ball((x,y,.095), .034) for x, y in ((-.72,.105), (.72,.105))], '#e4ccff')], .0088, tris_max=2600)
@P('tautha')
def f():
    H = lambda P, n: np.where((P[:,1] > .062)[:,None], hexrgb('#fffaf0'), np.where((P[:,1] < .012)[:,None], hexrgb('#c8503c'), hexrgb('#3f86b8')))
    return sculpt('tau', [([ell((0,.035,0), .21,.05,.062), box((.0,.052,0), .17,.022,.056,.012), box((.17,.066,0), .035,.03,.03,.012,(0,0,22))], H), (box((.075,.115,0), .055,.045,.040,.012), '#fff2dc'), (box((.075,.165,0), .062,.009,.046,.006), '#e8604c'), ([ball((.045+.03*k,.125,.040), .010) for k in range(3)], '#5fb0d0'), ([cyl((-.09,.13,-.035), (-.09,.13,.035), .046)], '#ffa050'), ([cyl((-.09,.13,s*.030), (-.09,.13,s*.042), .062) for s in (-1,1)], '#4a5a78'), (cap((.125,.16,0), (.125,.26,0), .006), '#8e6656'), (extr([(0,0), (.06,-.02), (0,-.04)], .008, (.128,.258,0)), '#ffd45c'), (tube([(-.13,.15,0), (-.19,.13,0), (-.225,.05,0)], .009), '#ffa050')], .0058, tris_max=2600)
@P('neo')
def f(): return sculpt('neo', [([cap((0,.04,0), (0,.26,0), .017), cap((-.055,.215,0), (.055,.215,0), .014)]+ring((0,.29,0), .028,.010, axis='z', n=12)+tube([(-.10,.13,0), (-.085,.065,0), (0,.03,0), (.085,.065,0), (.10,.13,0)], .017), '#5c6d90'), ([extr([(-.028,0), (.028,0), (0,.045)], .02, (s*.10,.125,0), (0,0,s*-14)) for s in (-1,1)], '#5c6d90'), (tube([(0,.31,0), (.02,.40,.0), (-.02,.50,0), (.02,.60,0), (0,.68,0)], .008), '#e8d8b0')], .0062, tris_max=1700)
@P('khung')
def f():
    w = wood('#d89a5c', '#8e5a40'); a = (-7,0,0); Y = .335
    return sculpt('khung', [([box((0,Y+s*.192,.0-s*.192*.12), .262,.020,.018,.008,a) for s in (-1,1)]+[box((s*.242,Y,.0), .020,.20,.018,.008,a) for s in (-1,1)], w), (box((0,Y,-.006), .232,.18,.007,.004,a), '#bfe4ee'), ([cap((s*.15,.14,-.0), (s*.20,.0,.07), .013) for s in (-1,1)]+[cap((0,.30,-.02), (0,.0,-.14), .013)], '#8e5a40'), (ball((0,Y+.215,-.02), .022), '#e8604c')], .0078, tris_max=2600)
P.run()
