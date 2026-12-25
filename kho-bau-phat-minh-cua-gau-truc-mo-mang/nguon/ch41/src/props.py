import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
P = Props('/home/user/book/ch41/src/_raw/props')
def lo(name, parts, res=.4, pivot=None):   # khối gọn, cạnh sắc nét
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new(name, me)); paint(o, col, ao=0, jitter=0); obs.append(o)
    ob = join(obs, name); vmat(ob, name)
    if pivot: q = B(pivot); ob.data.transform(Matrix.Translation(-Vector(q))); ob.location = q
    return ob
CR, YE, CO, BL, WO = '#fffaf0', '#f2b84c', '#e8705c', '#4a94b0', '#d8ac74'
D = math.radians
# ── kéo khánh thành đầu tròn: hai lưỡi quay quanh chiếc đinh vàng
def luoi(name, s):
    return sculpt(name, [(extr([(-.022*s,-.03),(.020*s,-.03),(.030*s,.10),(.024*s,.26),(.008*s,.315),(-.008*s,.30),(-.016*s,.12)], .009, (0,0,.007*s)), lambda Q, n: mix('#c4d4e4', '#f8fcff', ss(n[:,2]*.6+n[:,1]*.5+Q[:,0]*8*s, -.2, .7))), (cap((0,-.02,.007*s), (-.050*s,-.12,.007*s), .017, .015), YE), (tube([(-.068*s+.050*math.cos(t),-.185+.064*math.sin(t),.007*s) for t in np.linspace(0, 2*math.pi, 17)], .0155), lambda Q, n: mix('#d8892c', '#ffd878', ss(n[:,1]+n[:,2]*.5, -.4, .9)))], .0058, tris_max=1300, pivot=(0,0,0))
@P('keo')
def f(): return [luoi('lA', 1), luoi('lB', -1), lo('dinh', [(cyl((0,0,-.024), (0,0,.026), .017), '#ffe08a')], .6)]
# ── dải băng đỏ hai nửa, có nơ
def bang(s, name):
    V_ = np.linspace(0, .95, 13); sat = lambda Q, n: mix('#cf3a30', '#ff7462', ss(np.sin(Q[:,0]*22)*.5+n[:,2]*.2, -.5, .7))
    def m(bm):
        L = []
        for t in V_: y = -.045*math.sin(math.pi*(t/1.9)); z = .012*math.sin(t*16); L += [(s*(.95-t), y+.055, z+.006), (s*(.95-t), y-.055, z+.006), (s*(.95-t), y-.055, z-.006), (s*(.95-t), y+.055, z-.006)]
        claylib._put(bm, L, [(4*i+a, 4*i+(a+1)%4, 4*i+4+(a+1)%4, 4*i+4+a) for i in range(len(V_)-1) for a in range(4)]+[(0,1,2,3), tuple(range(len(L)-4, len(L)))])
    return lo(name, [(dict(mesh=m, sdf=None), sat), (ring((s*.95,0,0), .03, .012, axis='x', n=12), YE)], .5, pivot=(s*.95,0,0))
@P('bang')
def f():
    no = sculpt('no', [([ell((s*.085-.17,.012,.03), .082,.055,.030,(0,0,s*16)) for s in (-1,1)], '#f0503f'), (ell((-.17,.0,.045), .030,.034,.028), '#ffd06a'), ([cap((-.17,-.02,.03), (-.17+s*.055,-.15,.028), .020, .030) for s in (-1,1)], '#e0443a')], .0085, tris_max=1100, pivot=(-.95,0,0), strokes=lambda o: [crease(o, [(-.17+s*.03,.01,.06), (-.17+s*.13,.03,.055)], .014, .008) for s in (-1,1)])
    t, p = bang(-1, 'trai'), bang(1, 'phai'); [o.data.set_sharp_from_angle(angle=math.radians(40)) for o in (t, p)]; return [t, no, p]
# ── máy leng keng: bảng, máng trên, chỗ thả bi; ống giấy, hộp sữa, chuông là các mảnh bé lắp vào
def mang(p, L, a, col, hz=.050, th=.011):   # máng hở phía trên; p = đầu thấp bên trái, L dài, a góc dốc lên về bên phải
    c, s = math.cos(D(a)), math.sin(D(a)); T = lambda u, v: (p[0]+u*c-v*s, p[1]+u*s+v*c, 0); m = T(L/2, 0); b = T(L/2, .030); f = T(L/2, .012)
    return [(box((m[0],m[1]-th,0), L/2, th, hz, .006, (0,0,a)), col), (box((b[0],b[1],-hz+.006), L/2, .036, .006, .004, (0,0,a)), col), (box((f[0],f[1],hz-.006), L/2, .014, .006, .004, (0,0,a)), col)]
giay = lambda Q, n: mix('#c89c6c', '#f2d8ae', ss(np.sin((Q[:,0]+Q[:,1]*.9)*70), -.75, -.45)*.8+.2*ss(n[:,1], -.2, .9))
def chuong(c=(0,0,0)): x, y, z = c; return [(lathe(curve([(.0,.078),(.022,.076),(.040,.058),(.050,.0),(.072,-.050),(.078,-.062),(.066,-.062),(.0,-.040)], 3), (x,y,z), n=26), lambda Q, n: mix('#d08a28', '#ffe48c', ss(n[:,1]*.5+n[:,2]*.5-n[:,0]*.35, -.2, .8))), (ring((x,y+.092,z), .018, .006, axis='z', n=14), '#d8953a'), (ball((x,y-.068,z), .019), '#c8683c'), (box((x,y+.13,z), .012,.030,.004,.003), CO)]
def hop(c=(0,0,0), h=.285): x, y, z = c; return [(box((x,y+h*.40,z), .062,h*.40,.045,.006), lambda Q, n: np.where((Q[:,1]-y < h*.30)[:,None], hexrgb('#8ccc94'), np.where((Q[:,1]-y < h*.36)[:,None], hexrgb('#f29a8a'), hexrgb('#fffdf4')))), (extr([(-.062,0),(.062,0),(.062,.012),(.010,h*.15),(-.010,h*.15),(-.062,.012)], .044, (x,y+h*.79,z)), '#a8d8ec'), (box((x,y+h*.965,z), .012,h*.035,.044,.003), '#7cb8d4'), (ell((x,y+h*.56,z+.046), .030,.026,.004), '#f8b0bc'), ([ell((x+s*.012,y+h*.575,z+.050), .0045,.006,.002) for s in (-1,1)], '#5a4658')]
@P('maybi')
def f():
    board = lo('bang', [(box((0,.44,-.075), .80,.42,.014,.02), lambda Q, n: mix('#8ec8e4', '#c4e6f4', ss(Q[:,1], .05, .85))), ([box((s*.80,.44,-.068), .022,.44,.028,.01) for s in (-1,1)]+[box((0,.87,-.068), .82,.022,.028,.01)], WO), (box((0,.017,0), .84,.017,.125,.01), '#c08a58'), (extr([(px*.060+.60,py*.060+.74) for px, py in star(1,.45)], .008, (0,0,-.055)), '#ffd45c'), ([ell((-.10+q*.06,.44+.012*(q%2),-.060), .036,.026,.006) for q in range(3)], CR), ([ell((.32+q*.055,.12+.01*(q%2),-.060), .032,.022,.006) for q in range(3)], CR), (cyl((-.415,.238,-.06), (-.415,.238,.058), .020), YE), (box((-.52,.045,0), .085,.012,.062,.006), CO), ([box((-.52+s*.085,.07,0), .008,.034,.062,.004) for s in (-1,1)]+[box((-.52,.066,.060), .085,.028,.007,.004)], CO)]+mang((-.66,.752), 1.03, -9.0, '#f28a76'), .4)
    day = lo('day', [(tube([(-.70,.80,.03), (-.73,.70,.04), (-.735,.50,.04), (-.73,.36,.04)], .0055), '#fff2d0'), (ball((-.73,.345,.04), .024), CO), (cap((-.73,.33,.04), (-.73,.27,.04), .010, .024), YE)], .34)
    chan = lo('chan', [(box((-.545,.835,0), .008,.050,.045,.003), YE)], .4, pivot=(-.545,.88,0))
    return [board, day, chan, lo('ongB', mang((-.40,.25), 1.0, 0, giay), .4, pivot=(-.40,.25,0)), lo('hop', hop((.46,.034,0), .285), .5), lo('chuong', chuong((-.60,.225,0)), .6, pivot=(-.60,.375,0))]
@P('ongroi')
def f(): return lo('ong', mang((-.5,0), 1.0, 0, giay), .4)
@P('hopke')
def f(): return lo('hop', hop(), .5)
@P('chuongroi')
def f(): return lo('chuong', chuong(), .6)
@P('bi')
def f(): return sculpt('bi', [(ball((0,0,0), .034), lambda Q, n: np.where((np.abs(Q[:,1]+Q[:,0]*.6) < .010)[:,None], hexrgb('#fff6d8'), mix('#d8442c', '#ff8a6c', ss(n[:,1], -.3, .9))))], .0032, tris_max=500)
# ── bí kíp ba bước: ba hình tròn, vòng mũi tên, mũi tên quay lại
def cung(R, a0, a1, r, c, hd=.045, z=.012):   # mũi tên cong từ a0 tới a1 (độ)
    n = 14; q = [(R*math.cos(D(a0+(a1-a0)*t)), R*math.sin(D(a0+(a1-a0)*t)), z) for t in np.linspace(0, 1, n)]; e = np.array(q[-1]); d = e-np.array(q[-2]); d = d/np.linalg.norm(d); p = np.array([-d[1],d[0],0]); T = [e+d*hd*1.25, e+p*hd-d*hd*.3, e-p*hd-d*hd*.3]; return [(tube(q, r), c), (extr([(v[0],v[1]) for v in T], .012, (0,0,z)), c)]
@P('bikip')
def f():
    C_ = [(.45*math.cos(D(a)), .45*math.sin(D(a))) for a in (90, -30, 210)]; (x1,y1), (x2,y2), (x3,y3) = C_; dia = lambda x, y, c: (cyl((x,y,0), (x,y,.018), .150), c)
    m1 = lo('b1', [dia(x1,y1,'#8cc8e4'), (ell((x1,y1,.022), .105,.060,.008), '#fffdf6'), (ell((x1,y1,.030), .046,.046,.008), '#3f86b0'), (ell((x1,y1,.038), .022,.022,.006), '#3a3048'), (ball((x1+.014,y1+.016,.044), .008), '#ffffff')], .55, pivot=(x1,y1,0))
    ban = [(px, py) for px, py in gear(.075, .056, 9)]
    m2 = lo('b2', [dia(x2,y2,'#ffcf8c'), (extr([(x2-.018+a*.98,y2+.012+b*.98) for a, b in ban], .010, (0,0,.026)), '#7a8cb0'), (cyl((x2-.018,y2+.012,.036), (x2-.018,y2+.012,.040), .026), '#ffcf8c'), (cap((x2+.0,y2-.085,.040), (x2+.085,y2+.03,.040), .012), '#a8643c'), (box((x2+.085,y2+.040,.040), .040,.020,.014,.005,(0,0,-37)), '#e8604c')], .5, pivot=(x2,y2,0))
    m3 = lo('b3', [dia(x3,y3,'#f8c4d0'), ([ell((x3+s*.034,y3+.020,.026), .044,.044,.012) for s in (-1,1)], '#e8505c'), (extr([(x3-.074,y3+.006),(x3,y3-.082),(x3+.074,y3+.006),(x3,y3+.02)], .011, (0,0,.026)), '#e8505c')], .55, pivot=(x3,y3,0))
    vong = lo('vong', cung(.655, 58, 4, .017, '#5aa88c')+cung(.655, -56, -122, .017, '#5aa88c')+cung(.655, 184, 124, .017, '#5aa88c'), .35)
    lai = lo('lai', [(tube([(.27,-.13,.014), (.17,-.03,.014), (.10,.03,.014), (.045,.075,.014)], .021), '#e8604c'), (extr([(-.022,.142),(.092,.098),(.012,.018)], .012, (0,0,.014)), '#e8604c')], .4)
    return [m1, m2, m3, vong, lai]
# ── sổ đã khép, đống giấy vo, pháo hoa, bóng bay thả lên trời
@P('sogap')
def f(): return [sculpt('so', [(box((0,.030,0), .155,.026,.115,.008), '#fff2d8'), (box((0,.060,0), .165,.007,.122,.005), '#a8583c'), (box((0,.006,0), .165,.006,.122,.005), '#a8583c'), (box((-.162,.033,0), .012,.032,.122,.010), '#8c4632'), (box((.075,.034,0), .016,.036,.126,.004), '#d8504c')], .0062, tris_max=1200), lo('sao', [(extr([(px*.058-.03,py*.058) for px, py in star(1,.48)], .006, (0,.070,0), (-90,0,0)), '#ffd45c')], .5)]
@P('dongvo')
def f():
    r = random.Random(5); parts = []; P_ = [(-.11,.040,.02), (-.02,.043,.05), (.09,.038,.03), (.03,.040,-.04), (-.05,.105,.01), (.045,.100,.015)]
    for k, (x, y, z) in enumerate(P_): parts.append((ell((x,y,z), .046,.041,.044,(r.uniform(0,90),r.uniform(0,90),0)), ('#fffdf6','#f2ead8','#fff6dc')[k%3]))
    return sculpt('vo', parts, .0085, tris_max=1100, clay_amp=.012, strokes=lambda o: [crease(o, [(x+r.uniform(-.03,.03),y+r.uniform(-.02,.03),z+.04), (x+r.uniform(-.03,.03),y+r.uniform(-.02,.03),z+.035)], .012, .008) for x, y, z in P_ for _ in range(3)])
def phao(name, c0, c1, n):
    @P(name)
    def f():
        a = []; b = []
        for k in range(n):
            t = 2*math.pi*k/n; u = (math.cos(t), math.sin(t)); q = 1.0 if k % 2 else .74; a += [cap((u[0]*.22,u[1]*.22,0), (u[0]*q*.88,u[1]*q*.88,0), .007, .022)]; b.append(ball((u[0]*q,u[1]*q,0), .042 if k % 2 else .034))
        for k in range(8): t = 2*math.pi*k/8+.2; b.append(ball((math.cos(t)*.36,math.sin(t)*.36,.02), .026))
        return [lo('tia', [(a, c0)], .24), lo('hat', [(b, c1)], .3)]
phao('phao1', '#ff7a8c', '#ffe08a', 18); phao('phao2', '#6cc8ff', '#fff2c0', 16); phao('phao3', '#ffc84c', '#ff9c7a', 20)
@P('bong')
def f():
    L = [(-.13,.12,0,'#f27a7a'), (.13,.10,.02,'#7cc4ec'), (0,.30,-.03,'#ffd05c'), (.02,-.04,.05,'#94d49c')]
    return [sculpt('qua', [(ell((x,y,z), .115,.135,.115), (lambda c: lambda Q, n: mix(c, '#ffffff', ss(n[:,1]*.6+n[:,2]*.5-n[:,0]*.4, .75, 1.05)*.75))(c)) for x, y, z, c in L], .012, tris_max=1500), lo('day', [([cap((x,y-.13,z), (0,-.55,0), .003) for x, y, z, c in L], '#fffaf0')], .2)]
P.run()
