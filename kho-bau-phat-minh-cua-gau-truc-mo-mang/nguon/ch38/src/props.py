import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import hoop, rod, rods, spokes
import claylib; from claylib import *
P = Props('/home/user/book/ch38/src/_raw/props')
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

tubep = lambda pts, r, m=7: rr(pts, r, m)
def _cr(p, n=6):   # đường cong mềm qua các điểm
    p = [np.array(q, float) for q in p]; out = []
    for i in range(len(p)-1):
        a = p[max(0,i-1)]; b = p[i]; c = p[i+1]; d = p[min(len(p)-1,i+2)]
        for k in range(n): t = k/n; out.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return out+[tuple(p[-1])]

SEG = {'2': [(0,1),(1,1),(1,.5),(0,.5),(0,0),(1,0)], '3': [(0,1),(1,1),(.35,.55),(1,.45),(1,0),(0,0)], '5': [(1,1),(0,1),(0,.5),(1,.5),(1,0),(0,0)]}
def glyph(t, x, y, z, s, r=.006):   # chữ số nét que
    out = []; k = s*.55
    for ch in t:
        if ch == '+': out += [rod((x,y+s*.5,z), (x+k,y+s*.5,z), r), rod((x+k/2,y+s*.24,z), (x+k/2,y+s*.76,z), r)]
        elif ch == '=': out += [rod((x,y+s*q,z), (x+k,y+s*q,z), r) for q in (.34,.66)]
        else: out += rods([(x+a*k,y+b*s,z) for a, b in SEG[ch]], r)
        x += k+s*.34
    return out
# ── máy tính để bàn kiểu cũ, dáng và màu riêng của truyện
@P('maytinh')
def f():
    body = '#f4e4c0'; e = '#e8c894'
    keys = [box((-.155+.031*i, .040+.006*j, .215-.034*j), .0125,.008,.0125,.003) for i in range(11) for j in range(3)]
    return [sculpt('than', [([box((0,.045,-.02), .23,.045,.15,.018)], body), ([box((0,.27,-.03), .20,.165,.13,.035), ell((0,.27,-.15), .14,.12,.09)], body), ([cyl((0,.085,-.03), (0,.115,-.03), .09)], e), ([box((0,.275,.098), .165,.125,.010,.012)], '#4a9aa8'), ([box((0,.025,.195), .20,.020,.075,.010)], body), ([box((.12,.045,.132), .07,.010,.006,.003)], '#4a9aa8'), ([ball((-.17,.045,.132), .012)], '#7cd08a')], .0082, tris_max=2600),
            lo('man', [([box((0,.278,.108), .140,.100,.004,.008)], '#2f5f74')], .6), lo('phim', [(keys, '#fffaf0'), ([box((0,.036,.248), .075,.008,.010,.003)], '#e8705c')], .4),
            lo('de', [(glyph('2+3=', -.128,.255,.1145,.050,.0052), '#c8f4d8')], .5), lo('dap', [(glyph('5', .068,.246,.1145,.068,.0080), '#ffe07a')], .5)]
# ── bảng cắm dây lập trình: sơ đồ hai màu, năm đèn báo
@P('bangcam')
def f():
    st = '#5a80a4'; z = .05; H = lambda i, j: (-.36+.24*i, .30+.20*j)
    out = [sculpt('than', [([box((0,.46,0), .50,.42,.045,.02)], st), ([box((q*.38,.03,0), .06,.03,.14,.01) for q in (-1,1)], '#3f5c80'), ([box((0,.40,.040), .45,.27,.012,.006)], '#eef0e6'), ([box((0,.775,.040), .45,.075,.012,.006)], '#3a5474')], .0105, tris_max=1700)]
    ho = [([cyl(H(i,j)+(z-.004,), H(i,j)+(z+.008,), .032) for i in range(4) for j in range(3)], '#8a9cb8'), ([cyl(H(i,j)+(z-.004,), H(i,j)+(z+.010,), .018) for i in range(4) for j in range(3)], '#33405c')]
    mark = [([hoop(H(i,j)+(z+.004,), .043, .008, 'z', 20, 5) for i, j in ((0,2),(2,1))], '#e8604c'), ([hoop(H(i,j)+(z+.004,), .043, .008, 'z', 20, 5) for i, j in ((1,0),(3,2))], '#3f9ad0')]
    out.append(lo('lo', ho+mark, .7))
    out.append(lo('dentat', [([ell((-.32+.16*k,.775,z+.006), .034,.034,.018) for k in range(5)], '#7a8aa4')], .6)); 
    for k in range(5): out.append(lo(f'den{k+1}', [(ell((-.32+.16*k,.775,z+.010), .038,.038,.022), '#ffdf80')], .7))
    for n, (a, b), c in ((1, (H(0,2), H(2,1)), '#e8604c'), (2, (H(1,0), H(3,2)), '#3f9ad0')):
        m = ((a[0]+b[0])/2, min(a[1],b[1])-.10)
        out.append(lo(f'noi{n}', [([cyl(p+(z+.004,), p+(z+.075,), .021) for p in (a, b)], c), (rods(_cr([a+(z+.075,), (a[0]+.02,a[1]-.03,z+.115), m+(z+.13,), (b[0]-.02,b[1]-.03,z+.115), b+(z+.075,)]), .012, 7), c)], .6))
    return out
def cord(c):   # một sợi dây hai đầu phích, để kéo vào bảng
    return lo('day', [([cyl((s*.10,-.03,.0), (s*.10,.045,.0), .021) for s in (-1,1)], c), ([cyl((s*.10,.045,0), (s*.10,.078,0), .010) for s in (-1,1)], '#f2c45c'), (rods(_cr([(-.10,-.03,0), (-.095,-.075,.01), (-.04,-.105,.02), (.04,-.105,.02), (.095,-.075,.01), (.10,-.03,0)]), .012, 7), c)], .6)
P('day1')(lambda: cord('#e8604c')); P('day2')(lambda: cord('#3f9ad0'))
# ── khay bóng đèn điện tử: mười một bóng sáng, một bóng tắt
def tube_(x, y, z, on, s=1.0):
    g = '#ffd888' if on else '#8e9ab0'
    return [(cyl((x,y,z), (x,y+.028*s,z), .032*s), '#8a5a48'), (lathe(curve([(.026,.028),(.030,.05),(.030,.10),(.018,.125),(.007,.135),(0,.136)], 3), (x,y,z)) if s == 1 else lathe([(p[0]*s,p[1]*s) for p in curve([(.026,.028),(.030,.05),(.030,.10),(.018,.125),(.007,.135),(0,.136)], 3)], (x,y,z)), g if on else grad('#9aa6bc', '#5c6884', y, y+.13*s)), ([rod((x+q*.012*s,y+.03*s,z+.026*s), (x+q*.012*s,y+.09*s,z+.029*s), .003*s, m=4) for q in (-1,1)], '#c8602c' if on else '#4a4460')]
SL = [(-.36+.24*i, .10+.235*j) for j in range(3) for i in range(4)]; BAD = 6
@P('khaybong')
def f():
    fr = sculpt('than', [([box((0,.42,-.055), .50,.42,.022,.012)], '#5a80a4'), ([box((q*.49,.42,.0), .022,.42,.075,.010) for q in (-1,1)] + [box((0,.075+.235*j,0), .48,.016,.07,.006) for j in range(3)] + [box((0,.825,0), .51,.020,.08,.008)], '#3f5c80'), ([box((q*.40,.02,0), .06,.02,.12,.008) for q in (-1,1)], '#3f5c80')], .0105, tris_max=1300)
    on = []; [on.extend(tube_(x, y-.008, .01, True, 1.3)) for k, (x, y) in enumerate(SL) if k != BAD]; x, y = SL[BAD]
    return [fr, lo('sang', on, .42), lo('tat', tube_(x, y-.008, .01, False, 1.3), .5), lo('moi', tube_(x, y-.008, .01, True, 1.3), .5)]
P('bongmoi')(lambda: lo('bong', tube_(0, -.07, 0, True, 1.3), .55))
P('hopbong')(lambda: sculpt('hop', [([box((0,.012,0), .11,.012,.07,.004), box((-.106,.04,0), .006,.04,.07,.003), box((.106,.04,0), .006,.04,.07,.003), box((0,.04,-.066), .11,.04,.006,.003), box((0,.04,.066), .11,.04,.006,.003)], '#e8c48c'), ([box((0,.042,.073), .05,.022,.002,.001)], '#e8705c')], .0058, tris_max=700))
# ── trang sổ có con bướm đêm dán băng keo
@P('sobuom')
def f():
    W_, H_ = .19, .145; w = '#b48a68'
    wing = lambda s: [([ell((s*.030,.004+.018,.013), .030,.021,.005,(0,0,s*24)), ell((s*.024,-.012,.013), .021,.017,.005,(0,0,-s*28))], lambda P, n: mix('#a87c5c', '#e8cfa8', ss(np.sin(np.hypot(P[:,0], P[:,1])*210), -.2, .7)))]
    return [sculpt('trang', [([box((0,0,0), W_+.012,H_+.012,.006,.004)], '#7a5a8a'), ([box((0,0,.006), W_,H_,.004,.002)], '#fff6e0')], .0062, tris_max=500), lo('ke', [([rod((-W_+.02,-H_+.03+.032*k,.0115), (W_-.02,-H_+.03+.032*k,.0115), .0013, m=3) for k in range(9)], '#a8c4dc'), ([rods([(-.15+.011*i, .098+.006*math.sin(i*2.3), .0125) for i in range(20)], .0022, 3), rods([(-.15+.011*i, -.085+.006*math.sin(i*1.9), .0125) for i in range(27)], .0022, 3), rods([(-.15+.011*i, -.117+.006*math.sin(i*2.7), .0125) for i in range(18)], .0022, 3)], '#4a5a94'), ([box((.0,.012,.0155), .075,.013,.0012,.0006)], '#fff0b0')], .4),
            sculpt('buom', wing(1)+wing(-1)+[(cap((0,.026,.016), (0,-.028,.016), .0075,.005), '#6a4a44'), ([cap((s*.002,.030,.017), (s*.014,.050,.017), .0022) for s in (-1,1)], '#6a4a44')], .0024, tris_max=1100)]
# ── ba thứ nhỏ dần: bóng đèn, bóng bán dẫn, con chip (phóng to cho bé dễ nhìn)
def stand(c): return [(cyl((0,0,0), (0,.022,0), .085), c), (cyl((0,.022,0), (0,.030,0), .072), '#fff6e4')]
P('mau1')(lambda: [sculpt('de', stand('#e8705c'), .0055, tris_max=500), lo('vat', tube_(0,.03,0,True,1.9), .7)])
P('mau2')(lambda: [sculpt('de', stand('#f2b84c'), .0055, tris_max=500), lo('vat', [([rod((q*.022,.03,0), (q*.013,.085,0), .0045, m=6) for q in (-1,0,1)], '#c4d0dc'), (cyl((0,.085,0), (0,.092,0), .040), '#c4d0dc'), (lathe(curve([(.034,.092),(.034,.125),(.028,.138),(0,.140)], 3)), '#5a6484')], .7)])
P('mau3')(lambda: [sculpt('de', stand('#4aa6b4'), .0055, tris_max=500), lo('vat', [([rod((-.036+.012*k,.03,s*.030), (-.036+.012*k,.055,s*.034), .0032, m=5) for k in range(7) for s in (-1,1)], '#e8c45c'), (box((0,.062,0), .046,.012,.030,.003), '#4a4c6c'), (box((0,.0755,0), .018,.002,.013,.001), '#f2c45c')], .6)])
# ── tấm tủ to đùng để thu nhỏ dần trên thanh kéo
@P('tuto')
def f():
    H, w = 1.55, .74; fr = sculpt('than', [([box((0,H/2,0), w/2,H/2,.20,.025)], '#5a80a4'), ([box((0,H*.80,.195), w*.42,H*.15,.014,.006)], '#86aac8'), ([box((0,H*.47,.195), w*.42,H*.135,.014,.006)], '#eceee6'), ([box((0,H+.01,0), w/2+.02,.03,.22,.012)], '#3f5c80'), ([box((0,H*(.08+.055*j),.198), w*.36,.012,.012,.004) for j in range(5)], '#3f5c80')], .022, tris_max=1500)
    return [fr, lo('den', [([ball((-.25+.1*i, H*(.70+.065*j), .214), .020) for i in range(6) for j in range(4) if (i*3+j)%4], '#ffd45c'), ([ball((-.25+.1*i, H*(.70+.065*j), .214), .020) for i in range(6) for j in range(4) if not (i*3+j)%4], '#f07a58')], .3), lo('num', [([hoop((-.21+.21*i,H*(.41+.12*j),.214), .048, .013, 'z', 14, 5) for i in range(3) for j in range(2)], '#3f5c80'), (rods(_cr([(-.21,H*.41,.225), (-.12,H*.30,.27), (.05,H*.30,.27), (.0,H*.41,.225)]), .014, 6), '#e8705c'), (rods(_cr([(.21,H*.53,.225), (.26,H*.36,.28), (-.05,H*.34,.28), (-.21,H*.53,.225)]), .014, 6), '#f2b84c')], .5)]
P.run()
