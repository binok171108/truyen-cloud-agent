# đồ vật chương 7
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sachlib import *
import sachlib, inspect; exec(inspect.getsource(sachlib.xep).replace('W_ = .565', 'W_ = .485'), sachlib.__dict__)      # chữ gọn trong khung trang
P = Props('/home/user/book/ch07/src/_raw/props')
def bong(c, r, q=.42, n=8, z=.012):      # bông hoa vàng quay mặt ra trước: cánh + nhụy
    x, y, zz = c; return ([ell((x+r*.62*math.cos(a), y+r*.62*math.sin(a), zz), r*q, r*.24, z, (0,0,math.degrees(a))) for a in np.linspace(0, 2*math.pi, n, endpoint=False)], lambda P, n_: mix('#ffb52e', '#ffe36a', ss(np.hypot(P[:,0]-x, P[:,1]-y)/r, .3, 1))), (ell((x,y,zz+z*.7), r*.30, r*.30, z*1.2), '#e07c3a')
def tranh():      # giếng đá trắng mái lá bên biển, giọt nước và bông hoa
    da = [ell((-.092+.046*i+(.023 if k % 2 else 0), -.128+.036*k, .026), .025, .019, .012) for k in range(3) for i in range(5 if k % 2 == 0 else 4)]
    return [(ell((0,.055,-.004), .235,.235,.010), grad('#fff0c8', '#8cd4ec', -.10, .22)), (ell((0,-.045,-.003), .236,.050,.010), '#58b8d0'), (ell((0,-.150,-.002), .238,.100,.010), '#f0d79c'),
        (ell((0,-.092,.010), .125,.062,.016), '#d4d8d8'), (da, '#fffdf4'), (ell((0,-.030,.020), .128,.017,.016), '#f2eee0'), (ell((0,-.026,.030), .098,.010,.010), '#4fb4dc'),
        ([cap((s*.098,-.030,.014), (s*.098,.112,.014), .0085) for s in (-1,1)]+[cap((-.10,.095,.014), (.10,.095,.014), .007)], '#a8744c'), (extr([(-.155,.105), (.155,.105), (.085,.180), (-.085,.180)], .016, (0,0,.018)), lambda P, n: mix('#f2cc74', '#d49c4c', (np.sin(P[:,0]*190) > .2)*.6)),
        ([cap((.0,.095,.018), (.0,.055,.018), .003)], '#8a6a50'), (cap((.0,.050,.020), (.0,.022,.020), .022, .017), '#4a8fb4'), *bong((.160,-.105,.016), .040, z=.007), (cap((.160,-.145,.010), (.163,-.185,.010), .005), '#5a9c4c'),
        ([ell((-.165,.045,.010), .016,.019,.007), cap((-.165,.052,.010), (-.165,.080,.010), .012, .002)], '#4a9cd8')]
trang5(P, 7, tranh)
@P('ly')
def f():      # ly nước mát
    n = sculpt('nuoc', [(cyl((0,.012,0), (0,.105,0), .036, .043), grad('#5cc0ea', '#b4ecfa', .01, .10)), (ell((.012,.108,.006), .020,.006,.016), '#ffffff')], .0050, tris_max=420, clay_amp=0)
    c = sculpt('coc', [(lathe([(0,0), (.042,0), (.053,.140), (.047,.140), (.0405,.010), (0,.010)]), '#e8f8ff')], .0050, tris_max=700, clay_amp=0)
    v = sculpt('vien', [(ring((0,.140,0), .050, .0042), '#ffffff'), (ring((0,.004,0), .040, .0050), '#d4f0fa'), (ring((0,.078,0), .0478, .0030), '#ff9c84')], .0042, tris_max=700, clay_amp=0)
    return [n, c, v]
@P('hoa')
def f():      # bông hoa vàng nằm trên bờ giếng, mặt hoa quay ra trước
    return sculpt('hoa', [*bong((0,.062,.0), .066, z=.012), (tube([(.0,.058,-.012), (.050,.036,-.020), (.115,.016,-.022), (.170,.010,-.018)], .0065), '#5aa848'), (ell((.105,.032,-.022), .036,.007,.015,(0,0,28)), '#84cc5c'), (ell((.128,.012,-.002), .032,.006,.015,(0,20,-6)), '#6cbc50')], .0050, tris_max=1500, clay_amp=.0003)
@P('khan')
def f():      # khăn lau gấp gọn ba lớp
    s = lambda P, n: mix('#fff6ea', '#f07c70', ((np.abs(P[:,0]) > .050) & (np.abs(P[:,0]) < .066))*1.0)
    return sculpt('khan', [(box((0,.011,0), .088,.0095,.060,.009), s), (box((.002,.030,.001), .084,.0095,.057,.009), s), (box((-.002,.049,-.001), .080,.0095,.054,.009), s), (ell((-.055,.060,.046), .014,.004,.010), '#5aa8c0')], .0052, tris_max=1100, clay_amp=.0006)
@P('khanlau')
def f():      # khăn đang lau: vo trong tay, bốn góc rủ
    s = lambda P, n: mix('#fff6ea', '#f07c70', (np.sin(P[:,0]*95) > .55)*1.0)
    return sculpt('khanlau', [([ell((0,.0,0), .066,.040,.030), ell((-.050,-.036,.004), .030,.042,.016,(0,0,-24)), ell((.046,-.040,.004), .030,.046,.016,(0,0,20)), ell((0,-.048,.010), .026,.036,.016)], s)], .0056, tris_max=900, clay_amp=.0010)
@P('gao')
def f():      # gáo dừa đầy nước
    return sculpt('gao', [(lathe([(0,-.040), (.045,-.034), (.072,-.004), (.078,.026), (.070,.026), (.062,.004), (0,-.006)]), lambda P, n: mix('#7c5240', '#b07c58', ss(np.sin(P[:,1]*160+np.arctan2(P[:,2],P[:,0])*7), -.4, .9))), (cyl((0,.006,0), (0,.015,0), .066), '#7cd0ee'), (cap((.070,.016,0), (.190,.052,0), .0105, .0085), '#d8a868')], .0055, tris_max=1100, clay_amp=.0003)
@P('binh')
def f():      # bình sành rót nước
    return sculpt('binh', [(lathe(curve([(0,-.075), (.050,-.075), (.078,-.020), (.066,.040), (.040,.074), (.050,.098), (.040,.098), (.030,.070), (0,.050)], 3)), lambda P, n: mix(mix('#3f8fb0', '#7cc4d4', ss(P[:,1], -.08, .08)), '#fff6e4', (np.abs(P[:,1]-.012) < .010)*1.0)), (cap((-.040,.088,0), (-.078,.104,0), .017, .011), '#7cc4d4'), (tube([(.044,.086,0), (.098,.070,0), (.104,.010,0), (.070,-.022,0)], .0095), '#f0a24c')], .0056, tris_max=1300, clay_amp=.0003)
@P('bui')
def f():      # vết bụi bám trên giếng: b1..b5, gốc ở tâm giếng
    r = np.random.default_rng(7); L = []
    for k, (a, y, s) in enumerate(((152,.33,1.0), (128,.15,1.05), (104,.31,.95), (76,.14,1.0), (47,.30,1.15))):
        t = math.radians(a); R = .735; c = (R*math.cos(t), y, R*math.sin(t)); ux, uz = -math.sin(t), math.cos(t); yaw = 90-a; Q = [ell(c, .078*s, .050*s, .014, (0,yaw,0))]
        for _ in range(6): d, h = r.uniform(-.080,.080)*s, r.uniform(-.052,.052)*s; q = r.uniform(.018,.034)*s; Q.append(ell((c[0]+ux*d, y+h, c[2]+uz*d), q, q*.8, .013, (0,yaw,0)))
        L.append(sculpt(f'b{k+1}', [(Q, lambda P, n: mix('#a8845c', '#c8a67c', ss(nz3(P, 22), -.5, .7)))], .0070, tris_max=420, pivot=c, clay_amp=.0008))
    return L
@P('bat')
def f():      # bát cơm trắng
    r = np.random.default_rng(3)
    return sculpt('bat', [(lathe([(0,-.040), (.034,-.040), (.036,-.030), (.066,-.004), (.080,.030), (.072,.030), (.056,.0), (0,-.010)]), lambda P, n: mix('#fffaf0', '#4a90b8', (np.abs(P[:,1]-.006) < .008)*1.0)), ([ell((0,.024,0), .070,.030,.070)]+[ell((.055*math.cos(a)*q, .046-.014*q, .055*math.sin(a)*q), .0125,.008,.008,(0,math.degrees(a*3),0)) for a, q in zip(r.uniform(0,6.28,26), r.uniform(.1,1,26))], '#ffffff')], .0050, tris_max=1300, clay_amp=.0003)
@P('mu')
def f():      # mũ bảo hiểm trẻ em
    return sculpt('mu', [(ell((0,.0,0), .125,.105,.140), lambda P, n: mix('#f4c23c', '#fff4d8', (np.abs(P[:,0]) < .022)*1.0)), (ell((0,-.030,.125), .098,.014,.052,(12,0,0)), '#3f8fb0'), (tube([(-.118,-.030,0), (-.092,-.110,.020), (0,-.142,.030), (.092,-.110,.020), (.118,-.030,0)], .0085), '#5a5470'), (extr(star(.030,.014), .012, (.085,.040,.092), (0,40,0)), '#e8604c')], .0080, tris_max=1400, clay_amp=.0004)
P.run()
