import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import hoop, rod, rods, spokes
import claylib; from claylib import *
P = Props('/home/user/book/ch37/src/_raw/props')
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
# ── hai chiếc lon và sợi dây: hai lon nằm trên hai trụ, dây chùng rồi căng
def tin(s, c):   # lon nằm ngang, miệng hướng ra ngoài
    x = s*1.3; return [(cyl((x-s*.06,.60,0), (x+s*.07,.60,0), .055), c), ([hoop((x+s*q,.60,0), .056, .0055, 'x', 22, 5) for q in (-.058,0,.07)], '#dfe8f0'), (cyl((x+s*.069,.60,0), (x+s*.0715,.60,0), .049), '#5a4a60')]
@P('daylon')
def f():
    N = 24; X = np.linspace(-1.24, 1.24, N); sag = [(x, .60-.24*math.cos(x/1.24*math.pi/2)**1.2, 0) for x in X]
    return [lo('lonA', tin(-1, '#e8705c'), .8), lo('lonB', tin(1, '#4a9cc0'), .8), lo('chung', [(rods(sag, .0085, 5), '#fff2d0')]), lo('cang', [(rods([(x,.60,0) for x in np.linspace(-1.24,1.24,8)], .0085, 5), '#fff2d0')])]
# ── máy nói dùng cốc nước (1876) và máy nghe có lá thép
@P('maynuoc')
def f():
    w = wood('#c89468', '#8e5f4c', axis=0); br = '#e8b44c'
    return [sculpt('than', [([box((0,.018,0), .15,.018,.11,.008)], w), ([cyl((-.10,.03,-.05), (-.10,.30,-.05), .011), cyl((-.10,.285,-.05), (0,.285,0), .010)], br), ([cyl((0,.268,0), (0,.300,0), .062)], w), ([cyl((.08,.03,.06), (.08,.075,.06), .013), cyl((-.08,.03,.07), (-.08,.075,.07), .013), ball((.08,.082,.06), .017), ball((-.08,.082,.07), .017)], br), (lathe([(.040,0), (.052,.012), (.060,.07), (.082,.115), (.074,.118), (.052,.07), (.034,.014), (0,.012)], (0,.30,0)), '#5a6a94')], .0062, tris_max=2600),
            lo('kim', [(cyl((0,.262,0), (0,.268,0), .052), '#f4e4c4'), (rod((0,.262,0), (0,.105,0), .0055, .003, m=6), '#8a9cb8'), (ball((0,.258,0), .012), '#e8705c')], .7), sculpt('coc', [(cyl((0,.036,0), (0,.052,0), .046), br)], .005, tris_max=300),
            sculpt('glass_nuoc', [(lathe([(.034,0), (.050,.075), (.050,.078), (0,.078)], (0,.052,0)), grad('#2c94d4', '#7cd0f0', .05, .13))], .006, tris_max=500, clay_amp=0, ao=0, jitter=0)]
@P('maynghe')
def f():
    w = wood('#c89468', '#8e5f4c', axis=0); br = '#e8b44c'
    return [sculpt('than', [([box((0,.018,0), .15,.018,.10,.008), box((.10,.11,0), .018,.09,.055,.006)], w), ([cyl((-.03,.036,0), (-.03,.11,0), .040)], lambda P, n: mix('#d87a48', '#f2b07c', ss(np.sin(P[:,1]*900), -.3, .5))), ([cyl((-.03,.108,0), (-.03,.122,0), .022)], '#8a9cb8'), ([cyl((.03,.03,.07), (.03,.07,.07), .012), cyl((-.09,.03,.07), (-.09,.07,.07), .012), ball((.03,.078,.07), .016), ball((-.09,.078,.07), .016)], br)], .0062, tris_max=2000),
            lo('la', [(box((.02,.182,0), .115,.004,.045,.002), '#b8c8dc'), (cyl((-.03,.186,0), (-.03,.192,0), .035), '#f2c45c')], .7, pivot=(.10,.182,0)), sculpt('loe', [(lathe([(.030,0), (.034,.03), (.058,.075), (.050,.076), (.026,.03), (0,.03)], (-.03,.19,0)), '#5a6a94')], .005, tris_max=700)]
def spool(c):   # cuộn dây có đầu kẹp, để kéo
    P_ = [((.045+.0016*k)*math.cos(k*.55), .012+.0007*k, (.045+.0016*k)*math.sin(k*.55)) for k in range(36)]
    return lo('cuon', [(rods(P_, .0075, 5), c), (rr([P_[-1], (.10,.05,.06), (.14,.09,.05)], .0075, 6), c), (box((.155,.105,.05), .022,.012,.012,.004,(0,0,40)), '#f2c45c')], .6)
P('dau1')(lambda: spool('#e8604c')); P('dau2')(lambda: spool('#3f8ab8'))
@P('dayden')
def f():   # toạ độ tính từ giữa khu b
    a = [(-.62,.63,-1.58), (-.52,.70,-1.62), (-.36,.62,-1.72), (-.12,.60,-1.9), (.06,.80,-2.12), (.20,1.0,-2.16), (.33,1.02,-2.16)]; b = [(.47,1.02,-2.16), (.60,1.0,-2.16), (.78,.82,-2.1), (.92,.60,-1.9), (1.10,.60,-1.72), (1.28,.70,-1.60), (1.36,.63,-1.58)]
    sm = lambda p: [q for q in curve(p, 5)]
    return [lo('trai', [(rods(_cr(a), .0095, 6), '#e8604c'), (hoop((.33,1.02,-2.16), .022, .007, 'x', 12, 5), '#f2c45c')]), lo('phai', [(rods(_cr(b), .0095, 6), '#3f8ab8'), (hoop((.47,1.02,-2.16), .022, .007, 'x', 12, 5), '#f2c45c')])]
def _cr(p, n=6):   # đường cong mềm qua các điểm
    p = [np.array(q, float) for q in p]; out = []
    for i in range(len(p)-1):
        a = p[max(0,i-1)]; b = p[i]; c = p[i+1]; d = p[min(len(p)-1,i+2)]
        for k in range(n): t = k/n; out.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return out+[tuple(p[-1])]
@P('song')
def f(): return lo('song', [(rods([(x, .20*math.sin(x*26)*(.55+.45*math.sin(x*5.2+1.2)), 0) for x in np.linspace(-.54,.54,90)], .012, 6), '#fff6dc')])
# ── bảng cắm dây tổng đài: tám ô có hình, hai đèn báo, hai dây có phích
HO = [(-.54,.86), (-.18,.86), (.18,.86), (.54,.86), (-.54,.52), (-.18,.52), (.18,.52), (.54,.52)]
@P('bangdien')
def f():
    w = wood('#c08a60', '#8a5a48', axis=0); Z = .085; z = Z+.012
    base = sculpt('than', [([box((0,.56,0), .80,.56,.07,.02)], w), ([box((0,1.13,.01), .84,.035,.10,.012), box((0,.02,.03), .84,.03,.12,.01)], '#8a5a48'), ([box((0,.67,.07), .74,.38,.012,.006), box((0,.17,.07), .74,.085,.012,.006)], '#f6e6c4')], .014, tris_max=1500)
    ic = []; I = lambda *a: ic.append(a)
    for x, y in HO: I([box((x,y+.075,z-.006), .125,.082,.006,.004)], '#fffaf0'); I([cyl((x,y-.075,z-.012), (x,y-.075,z+.004), .033)], '#e8b44c'); I([cyl((x,y-.075,z-.012), (x,y-.075,z+.006), .018)], '#4a3a50')
    p = lambda k: (HO[k][0], HO[k][1]+.075)
    x, y = p(0); I([box((x,y,z+.004), .062,.040,.006,.006)], '#8cc4e0'); I([rod((x-.06,y+.036,z+.012), (x,y-.006,z+.012), .005), rod((x+.06,y+.036,z+.012), (x,y-.006,z+.012), .005)], '#3f6c94')           # thư
    x, y = p(1); I([ell((x,y-.004,z+.006), .072,.040,.014)], '#e0a060'); I([rod((x-.03+.03*k,y+.018,z+.018), (x-.018+.03*k,y-.018,z+.018), .005) for k in range(3)], '#fff0d0')                                            # ổ bánh
    x, y = p(2); I([ell((x+.026*math.cos(a),y+.012+.026*math.sin(a),z+.006), .019,.019,.008) for a in np.linspace(0,6.283,6)[:-1]], '#f27a9a'); I([ball((x,y+.012,z+.012), .013)], '#ffd76a'); I([rod((x,y-.012,z+.006), (x,y-.06,z+.006), .006)], '#5aa860')   # hoa
    x, y = p(3); I([ell((x-.01,y,z+.006), .050,.030,.012), extr([(x+.032,y), (x+.07,y+.030), (x+.07,y-.030)], .012, (0,0,z+.006))], '#4a9cb4'); I([ball((x-.036,y+.006,z+.018), .006)], '#33242e')                         # cá
    x, y = p(4); I([box((x,y,z+.006), .045,.052,.008,.004)], '#e8705c'); I([box((x+.004,y,z+.013), .030,.038,.004,.002)], '#fff6e4')                                                                                       # sách
    x, y = p(5); I([rod((x-.02,y-.055,z+.006), (x-.02,y+.035,z+.006), .02, m=8), rod((x-.02,y+.035,z+.006), (x-.02,y+.058,z+.006), .011, m=8)], '#e4f2f8'); I([rod((x+.035,y-.055,z+.006), (x+.035,y-.005,z+.006), .018, m=8)], '#8cc4e0')     # sữa
    x, y = p(6); I([box((x,y-.010,z+.006), .060,.038,.012,.010)], '#a8644c'); I(rods([(x-.022,y+.026,z+.006), (x-.018,y+.048,z+.006), (x+.018,y+.048,z+.006), (x+.022,y+.026,z+.006)], .006), '#a8644c'); I([box((x,y-.010,z+.019), .018,.018,.003,.002)], '#f2c45c')      # túi bác sĩ
    x, y = p(7); I(extr([(x-.06,y+.01), (x,y+.055), (x+.06,y+.01)], .012, (0,0,z+.006)), '#e0745c'); I([box((x,y-.018,z+.004), .044,.032,.008,.003)], '#f6d8a4')                                                          # nhà
    for q in (-.36, .36): I([cyl((q,.17,z-.012), (q,.17,z+.002), .050)], '#8a5a48')
    out = [base, lo('hinh', ic, .5)]
    for k, q in enumerate((-.36, .36)):
        c = ('#e8604c', '#3f8ab8')[k]; hx, hy = HO[(1, 6)[k]]; hy -= .075
        out.append(lo(f'den{k+1}', [(ell((q,.17,z+.006), .038,.038,.020), '#ffe08a')], .8))
        out.append(lo(f'phich{k+1}', [(cyl((q+.17,.055,.17), (q+.17,.165,.17), .021), c), (cyl((q+.17,.165,.17), (q+.17,.215,.17), .011), '#e8b44c')], .6))
        out.append(lo(f'noi{k+1}', [(cyl((hx,hy,z), (hx,hy,z+.10), .021), c), (rods(_cr([(hx,hy,z+.10), (hx+.02,hy-.02,z+.16), (hx+(q+.17-hx)*.45,hy*.45+.02,z+.19), (q+.16,.10,z+.13), (q+.17,.055,.17)]), .012, 7), c)], .6))
    return out
# ── điện thoại bàn đồ chơi, kiểu riêng của truyện
@P('dtban')
def f():
    return [sculpt('than', [(extr([(-.12,-.055), (.12,-.055), (.085,.045), (-.085,.045)], .13, (0,.055,0)), '#4aa6b4'), (cyl((0,.052,.055), (0,.062,.085), .045), '#fff4dc'), ([box((q*.055,.108,0), .012,.018,.035,.006) for q in (-1,1)], '#3f8a98')], .0056, tris_max=1500),
            lo('so', [([ball((.030*math.cos(a), .062+.030*math.sin(a)*.98, .083+.030*math.sin(a)*-.12), .0075) for a in np.linspace(.4,6.0,9)], '#e8705c')], .4), sculpt('ong', [(tube([(-.105,.140,0), (-.05,.158,0), (.05,.158,0), (.105,.140,0)], .017), '#ffd76a'), ([ell((s*.108,.130,0), .034,.026,.036) for s in (-1,1)], '#ffd76a')], .0052, tris_max=900, pivot=(0,.14,0))]
P.run()
