# đồ vật chương 12: lá mang đỏ của cá, giọt ôxy, thức ăn, bong bóng nhớ vi khuẩn lam, lưới nắng, hình dán. Các bạn cá ở animals.py
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
P = Props('/home/user/book/ch12/src/_raw/props')
DEN = '#43324f'
def m3(a, b, c): return lambda P, n: mix(mix(a, b, ss(n[:,1]+n[:,2]*.2, -.7, .35)), c, ss(n[:,1]*.9+n[:,2]*.35, .55, 1.1))
def tam(name, V_, F_, col, pivot=None):      # lưới mỏng tự vẽ
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def khe(day, r, dai, c, c2, ten):      # năm khe mang mỗi bên, trong tọa độ của con cá camang: mỗi khe một cung, kèm hàng lá mang mỏng toả về sau
    L, LA = [], []
    for s in (-1, 1):
        for i in range(5):
            hh = .0195-.0014*i; p = [(.062-.0125*i-10*(y-.002)**2, y, s*(day+.0385*math.sqrt(max(0, 1-(y/.0455)**2)))) for y in np.linspace(.001-hh, .001+hh, 7)]; L += [cap(a, b, r*(.75+.25*math.sin(math.pi*k/6)), r*(.75+.25*math.sin(math.pi*(k+1)/6))) for k, (a, b) in enumerate(zip(p, p[1:]))]
            for k in range(1, 6): a = p[k]; LA.append(cap(a, (a[0]-dai, a[1]+.0008, a[2]+s*.0016), r*.42, r*.26))
    return sculpt(ten, [(L, c), (LA, c2)], .0011, tris_max=1300, clay_amp=0, pivot=(.037, .001, 0))
@P('mangca')
def f():      # lá mang: nhat (hồng nhạt, lúc đầu) và do (đỏ hồng, khi ôxy chảy qua)
    return [khe(.0004, .0020, .0030, '#f2a8ac', '#f8c4c0', 'nhat'), khe(.0016, .0028, .0054, m3('#d8405c', '#f0647c', '#ffa4a8'), m3('#e0506c', '#ff8094', '#ffc4c0'), 'do')]
@P('giot')
def f():      # giọt ôxy: vỏ nước trong, bên trong hai hạt dính nhau
    return [sculpt('glassyVo', [(ball((0,0,0), .100), '#c8f4ff')], .010, tris_max=420, clay_amp=0), sculpt('hat', [([ball((-.030,0,0), .044), ball((.030,0,0), .044)], m3('#4c9cdc', '#8cd0fa', '#f0fcff')), ([ell((-.040,.022,.032), .010,.008,.006), ell((.020,.022,.032), .010,.008,.006)], '#ffffff')], .0060, tris_max=620, clay_amp=0)]
@P('vetnuoc')
def f(): return sculpt('vet', [(ball((0,0,0), .026), m3('#8cd8f4', '#c8f2ff', '#ffffff'))], .0060, tris_max=90, clay_amp=0)
@P('moi')
def f():      # mẩu thức ăn nhỏ xíu: chùm hạt mềm vàng lục
    return sculpt('moi', [([ball((0,0,0), .050), ball((.047,.024,.015), .033), ball((-.045,.018,.018), .031), ball((.006,-.045,.021), .028)], m3('#a8a03c', '#dcd868', '#fffcc8'))], .0080, tris_max=300, clay_amp=.0004)
@P('vooc')
def f():      # vỏ ốc nhỏ trôi trong nước
    L = [];
    for k in range(15): a = k*.52; r = .066*(.90**k); d = .052*(.87**k); L.append(ell((d*1.25*math.cos(a), d*1.25*math.sin(a), .004*k), r*.62, r*.62, r*.70))
    return sculpt('vooc', [(L, lambda P, n: mix(mix('#d87c5c', '#f8b48c', ss(n[:,1]+n[:,2]*.3, -.5, .5)), '#fff0d8', ss(np.sin(np.arctan2(P[:,1],P[:,0])*7), .5, .9)*.7))], .0068, tris_max=700, clay_amp=.0004)
@P('tomnho')
def f():      # khúc mồi cong hồng như con tép: đốt tròn nhỏ dần, đuôi xoè
    Q = [(.070*math.cos(a), .070*math.sin(a), 0) for a in np.linspace(.2, 3.6, 9)]
    return sculpt('tomnho', [([ell(p, .034*(1-.075*i), .034*(1-.075*i), .030*(1-.07*i)) for i, p in enumerate(Q)], m3('#d8607c', '#ff9cac', '#ffe4e0')), ([ell((Q[-1][0]+dx, Q[-1][1]-.028, dz), .012,.024,.010) for dx, dz in ((-.012,.010), (.012,-.010), (0,.0))], '#ffc8a0')], .0062, tris_max=620, clay_amp=.0003)
@P('nholam')
def f():      # bong bóng nhớ: chuỗi vi khuẩn lam tươi cười nhả bọt ôxy. Gốc ở tâm. Nút glassyVo, chuoi, bot1..3
    Q = [(-.25+.10*i, .055*math.sin(i*1.25), .03*math.cos(i*1.1)) for i in range(6)]; L = [([ball(p, .066) for p in Q], m3('#2c8c84', '#58c4a4', '#d8ffdc'))]
    L += [([ball((Q[i][0]+s*.022, Q[i][1]+.012, Q[i][2]+.060), .0095) for i in range(6) for s in (-1,1)], DEN), ([c for i in range(6) for c in tube([(Q[i][0]+.018*math.cos(t), Q[i][1]-.010+.012*math.sin(t), Q[i][2]+.064) for t in np.radians(np.linspace(205, 335, 5))], .0030)], '#2c5c6c')]
    return [sculpt('glassyVo', [(ball((0,0,0), .42), '#d4fbff')], .034, tris_max=900, clay_amp=0), sculpt('chuoi', L, .0078, tris_max=2300, clay_amp=.0003)]+[sculpt(f'bot{k+1}', [(ball((x,y,.10), r), m3('#7cc8f4', '#bce8ff', '#ffffff'))], .008, tris_max=160, clay_amp=0, pivot=(x,y,.10)) for k, (x, y, r) in enumerate(((-.16,.20,.030), (.04,.25,.038), (.20,.16,.026)))]
@P('luoi')
def f():      # lưới nắng lung linh trên nền cát. Nút glassyGon
    r = np.random.default_rng(16); V_, F_ = [], []; sx, sz = .66, .50; J = {}
    def q(i, j):
        if (i,j) not in J: J[i,j] = (i*sx*.5+r.uniform(-.14,.14), j*sz+(.18 if (i+j) % 2 else -.18)*.9+r.uniform(-.10,.10))
        return J[i,j]
    def canh(a, b):
        (x0,z0), (x1,z1) = a, b; L = math.hypot(x1-x0, z1-z0); nx, nz = -(z1-z0)/L, (x1-x0)/L; c = r.uniform(-.07,.07); w = r.uniform(.009,.022); k0 = len(V_)
        for t in np.linspace(0,1,6): m = math.sin(math.pi*t); x, z = x0+(x1-x0)*t+nx*c*m, z0+(z1-z0)*t+nz*c*m; ww = w*(1.5-.95*m); V_.extend([(x+nx*ww,0,z+nz*ww), (x-nx*ww,0,z-nz*ww)])
        for i in range(5): F_.append((k0+2*i, k0+2*i+2, k0+2*i+3, k0+2*i+1))
    for j in range(-4, 5):
        for i in range(-13, 13):
            if (i/13)**2+(j/4.4)**2 > r.uniform(.7,1.05): continue
            canh(q(i,j), q(i+1,j))
            if (i+j) % 2: canh(q(i,j), q(i,j+1))
    for k, f_ in enumerate(F_):
        a, b, c = (np.array(V_[m]) for m in f_[:3])
        if np.cross(b-a, c-a)[1] < 0: F_[k] = f_[::-1]
    return tam('glassyGon', V_, F_, '#fbfff0')
@P('tem')
def f():      # hình dán câu kết: chú cá nhỏ trên nền nước
    V_ = [(.050, 0), (.030, .020), (0, .025), (-.022, .010), (-.044, .026), (-.040, 0), (-.044, -.026), (-.022, -.010), (0, -.025), (.030, -.020)]; q = [(p[0]-.002, p[1]) for p in curve([(*v, 0) for v in V_+V_[:1]], 4)][:-1]
    return sculpt('tem', [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.012), .051,.051, n=30), lambda P, n: mix('#4c94cc', '#90dce4', ss(P[:,1]*14+nz3(P,40)*.5, -.7, .8))), (extr([(x*.82, y*.95) for x, y in q], .007, (0,0,.014)), lambda P, n: mix('#f0885c', '#ffd078', ss(P[:,1]+.3*P[:,0], -.018, .018))), (ball((.022,.006,.021), .0048), DEN)], .0028, tris_max=1100, clay_amp=0)
P.run()
