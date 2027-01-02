# đồ vật chương 6
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
import vach
P = Props('/home/user/book/ch06/src/_raw/props')
BLUE = lambda P, n: mix('#2f6ea8', '#8cc8ec', ss(n[:,1]+n[:,2]*.3, -.4, 1.0)); BRASS = lambda P, n: mix('#d08a34', '#ffe08c', ss(n[:,1]+n[:,2]*.3, -.4, .9)); DEN = '#4a3a5c'
def tam(name, V_, F_, col, pivot=None):      # lưới mỏng tự vẽ
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def mau3(a, b, c): return lambda P, n: mix(mix(a, b, ss(n[:,1]+n[:,2]*.35, -.7, .35)), c, ss(n[:,1]*.8+n[:,2]*.5, .55, 1.1))
def mat_(x, y, z, r=.030, dx=.055, cuoi=True):      # hai mắt có đốm sáng, má hồng, miệng cười; nhìn về +z
    L = [([ell((x+s*dx, y, z), r*.82, r, r*.55) for s in (-1,1)], DEN), ([ell((x+s*dx-.28*r, y+.36*r, z+r*.42), r*.34, r*.34, r*.26) for s in (-1,1)], '#ffffff'), ([ell((x+s*dx*1.62, y-1.0*r, z-r*.25), r*.62, r*.42, r*.34) for s in (-1,1)], '#ff9c9c')]
    if cuoi: L.append((tube([(x+dx*.48*math.cos(t), y-.85*r+.55*r*math.sin(t), z+r*.18) for t in np.radians(np.linspace(200,340,7))], r*.17), DEN))
    return L
def roi(x0, d=-1, L=.30, a=.035, r=.012, c='#fff0c8', n=14, y=0, song=1.6):      # roi bơi lượn sóng
    return sculpt('duoi', [(tube([(x0+d*L*t, y+a*math.sin(t*song*2*math.pi)*(.3+t), .01*math.cos(t*9)) for t in np.linspace(0,1,n)], r, r*.55), c)], .0062, tris_max=260, clay_amp=0, pivot=(x0,y,0))
@P('vka')
def f():      # vi khuẩn hình que, san hô
    return [sculpt('than', [(cap((-.10,0,0), (.10,0,0), .098,.104), mau3('#d8586c', '#ff9a8c', '#ffdcc4'))]+mat_(.066, .018, .094, .030, .048), .0066, tris_max=900, clay_amp=.0006), roi(-.19, c='#ffc4b0')]
@P('vkb')
def f():      # vi khuẩn tròn, xanh ngọc
    return [sculpt('than', [(ell((0,0,0), .135,.130,.120), mau3('#2a92ac', '#6cd4d4', '#e0fff0')), ([ell((math.cos(a)*.128,math.sin(a)*.124,-.01), .020,.020,.020) for a in np.arange(9)*2*math.pi/9+.2], '#a8f0e4')]+mat_(0, .012, .112), .0068, tris_max=900, clay_amp=.0006), roi(-.13, c='#a8ece0', L=.22)]
@P('vkc')
def f():      # vi khuẩn hình xoắn, vàng
    T = np.linspace(-1, 1, 30); pts = [(.24*t, .050*math.sin(t*2.35*math.pi+1.2), .030*math.cos(t*2.35*math.pi+1.2)) for t in T]
    return [sculpt('than', [(tube(pts, .052,.060), mau3('#e08a30', '#ffcc54', '#fff6b8')), (ell((pts[-1][0]+.01,pts[-1][1],pts[-1][2]), .088,.082,.078), mau3('#e8983c', '#ffd468', '#fff6c0'))]+mat_(pts[-1][0]+.015, pts[-1][1]+.014, pts[-1][2]+.070, .023, .042), .0066, tris_max=1000, clay_amp=.0005), roi(-.235, c='#fff0b0', L=.20, y=pts[0][1])]
@P('vkd')
def f():      # vi khuẩn cong như dấu phẩy, tím
    pts = [(.15*math.sin(t), .15*math.cos(t)-.10, 0) for t in np.linspace(-1.25, 1.1, 16)]
    return [sculpt('than', [(tube(pts, .062,.092), mau3('#7a58c0', '#b898f0', '#f4e4ff')), (ball(pts[-1], .094), mau3('#7a58c0', '#b898f0', '#f4e4ff'))]+mat_(pts[-1][0]-.005, pts[-1][1]+.016, .082, .025, .044), .0066, tris_max=900, clay_amp=.0006), roi(pts[0][0]-.01, c='#dcc8fc', L=.22, y=pts[0][1]-.02)]
@P('cd')
def f():      # bạn vi khuẩn hay chia đôi: thân que cam đào. Nút than (kéo dài theo x), mat, duoi
    return [sculpt('than', [(cap((-.11,0,0), (.11,0,0), .118,.118), mau3('#e8683c', '#ffb06c', '#fff0c4')), ([ell((x,y,.098), .016,.016,.010) for x, y in ((-.16,.03), (-.11,-.045), (-.06,.055))], '#fff2d0')], .0074, tris_max=800, clay_amp=.0005), sculpt('mat', mat_(.080, .016, .112, .031, .052), .0062, tris_max=620, clay_amp=0), roi(-.215, c='#ffd8a4', L=.28)]
@P('chat')
def f():      # chất bổ: hạt tròn sáng vàng xanh
    return sculpt('chat', [([ball((0,0,0), .052), ball((.038,.022,.02), .030), ball((-.034,-.012,.024), .026), ball((.004,-.030,.03), .022)], mau3('#e0962c', '#ffe060', '#fffcd0'))], .0052, tris_max=420, clay_amp=.0004)
@P('tebao')
def f():      # một tế bào phóng thật to: vỏ trong, bên trong có sợi vàng cuộn và nhiều hạt nhỏ
    r = np.random.default_rng(4); t = np.linspace(0, 1, 60); sp = [(-.10+.20*math.sin(7.1*u*math.pi)*(.5+.5*math.sin(3*u))-.05+.12*u, .085*math.sin(11*u*math.pi+.5)+.02, .03+.03*math.cos(9*u)) for u in t]
    hat = [(x, y, r.uniform(-.02,.08)) for x, y in ((r.uniform(-.40,.40), r.uniform(-.17,.17)) for _ in range(60)) if math.hypot(max(0,abs(x)-.24), y) < .17][:30]
    vo = sculpt('glassVo', [(cap((-.26,0,0), (.26,0,0), .255,.255), '#a8f0dc')], .0190, tris_max=900, clay_amp=0)
    vien = sculpt('vien', [(tube([(.26*(1 if math.cos(a) > 0 else -1)*min(1,abs(math.cos(a))*9)+.25*math.cos(a), .25*math.sin(a), 0) for a in np.linspace(0, 2*math.pi, 64)], .020), mau3('#2a9c98', '#6cdcc4', '#e4fff0'))], .0105, tris_max=1300, clay_amp=0)
    nen = sculpt('nen', [(box((0,0,-.06), .26,.225,.02,.018), '#c8f4e4'), ([ell((s*.26,0,-.06), .225,.225,.020) for s in (-1,1)], '#c8f4e4')], .0170, tris_max=420, clay_amp=0)
    trong = sculpt('trong', [(tube(sp, .017), mau3('#e89a2c', '#ffd050', '#fff4b0')), ([ball(h, .016) for h in hat[::2]], '#f08cb0'), ([ball(h, .014) for h in hat[1::2]], '#6c9cf0')], .0085, tris_max=2000, clay_amp=0)
    return [vo, nen, vien, trong, sculpt('mat', mat_(.30, .03, .215, .046, .082), .0085, tris_max=700, clay_amp=0), roi(-.50, c='#a8ece0', L=.42, a=.055, r=.020)]
R, CYM = 1.28, 1.62      # màn tròn: bán kính, tâm cao
@P('man')
def f():      # màn tròn phóng to của Lịch Nhỏ. Gốc ở mặt cát. Nút: khung, nen, glassyMo (lớp mờ), num (núm vặn), ngoc (viên ngọc bắt tia sáng)
    nen = tam('nen', [(0,CYM,0)]+[(R*q*math.cos(a), CYM+R*q*math.sin(a), .0) for q in (.35,.7,.9,1.0) for a in np.arange(40)*2*math.pi/40], [(0,1+k,1+(k+1)%40) for k in range(40)]+[(1+40*j+k, 1+40*(j+1)+k, 1+40*(j+1)+(k+1)%40, 1+40*j+(k+1)%40) for j in range(3) for k in range(40)], lambda P, n: mix(mix('#f4fff4', '#bcf0f0', ss(np.hypot(P[:,0],P[:,1]-CYM), .1, .85)), '#74c4e0', ss(np.hypot(P[:,0],P[:,1]-CYM), .85, 1.28)))
    khung = sculpt('khung', [(ring((0,CYM,0), R+.045, .085, axis='z', n=56), BLUE), (ring((0,CYM,.060), R-.015, .030, axis='z', n=56), BRASS), (ring((0,CYM,.045), R+.125, .022, axis='z', n=56), BRASS),
        ([ell((math.cos(a)*(R+.05), CYM+math.sin(a)*(R+.05), .082), .034,.034,.022) for a in np.arange(12)*2*math.pi/12+.26], '#ffd86a'),
        ([cap((s*.62,.42,-.03), (s*.86,.05,.05), .060,.052) for s in (-1,1)]+[cap((s*.5,.45,-.05), (s*.62,.05,-.42), .050,.044) for s in (-1,1)], BRASS), ([ell((s*.87,.035,.06), .16,.045,.13) for s in (-1,1)]+[ell((s*.63,.035,-.44), .12,.04,.11) for s in (-1,1)], BLUE),
        ([ball((0,CYM+R+.16,0), .085)], '#ef6a5c'), ([cap((-.05,CYM+R+.10,0), (.05,CYM+R+.10,0), .05)], BRASS), (cyl((1.02,.62,.05), (1.02,.62,.12), .175,.165), BRASS)], .0200, tris_max=4200, clay_amp=0)
    num = sculpt('num', [(cyl((1.02,.62,.11), (1.02,.62,.20), .125,.110, n=30), '#ef6a5c'), ([cap((1.02+math.cos(a)*.118,.62+math.sin(a)*.118,.13), (1.02+math.cos(a)*.108,.62+math.sin(a)*.108,.19), .020) for a in np.arange(10)*2*math.pi/10], '#f58c78'), (cap((1.02,.64,.205), (1.02,.70,.205), .018,.014), '#fff6e0')], .0095, tris_max=900, clay_amp=0, pivot=(1.02,.62,.11))
    ngoc = sculpt('ngoc', [(ring((-1.02,.62,.07), .105, .030, axis='z', n=26), BRASS), (ell((-1.02,.62,.09), .090,.090,.050), mau3('#4cb8e0', '#a8f0ff', '#ffffff'))], .0095, tris_max=620, clay_amp=0)
    mo = tam('glassyMo', [(0,CYM,.26)]+[((R-.03)*q*math.cos(a), CYM+(R-.03)*q*math.sin(a), .26-.14*q*q) for q in (.5,1.0) for a in np.arange(40)*2*math.pi/40], [(0,1+k,1+(k+1)%40) for k in range(40)]+[(1+k, 41+k, 41+(k+1)%40, 1+(k+1)%40) for k in range(40)], lambda P, n: mix('#d4f0f4', '#a4d8e8', ss(nz3(P, 2.2), -.4, .5)))
    return [nen, khung, num, ngoc, mo]
@P('kinh')
def f():      # kính hiển vi bỏ túi. Gốc ở đáy đế; thị kính hướng lên, lệch về -x
    return [sculpt('than', [(cyl((0,0,0), (0,.035,0), .105,.100, n=30), BLUE), (tube(curve([(.07,.03,0), (.115,.12,0), (.10,.21,0), (.045,.255,0)], 5), .020), BRASS), (cap((.055,.105,0), (-.060,.300,0), .034,.036), BLUE), (cap((-.060,.300,0), (-.092,.355,0), .029,.034), BRASS), (cap((.055,.105,0), (.070,.080,0), .024,.018), BRASS), (ring((.005,.190,0), .038, .010, axis='y', n=20), BRASS), (box((.05,.062,0), .060,.007,.050,.004), '#f4ecd8'), (ball((.118,.13,.030), .024), '#ef6a5c'), (ball((.118,.13,-.030), .024), '#ef6a5c')], .0060, tris_max=1900, clay_amp=0)]
@P('gia')
def f():      # giá ba chân gập của kính
    return sculpt('gia', [(cyl((0,.290,0), (0,.320,0), .125,.130, n=30), BRASS), (cyl((0,.318,0), (0,.326,0), .115,.115, n=30), '#fff2d8'), (cap((0,.20,0), (0,.29,0), .026,.034), BLUE), ([cap((math.cos(a)*.02,.235,math.sin(a)*.02), (math.cos(a)*.155,.02,math.sin(a)*.155), .018,.014) for a in np.radians((90,210,330))], BRASS), ([ell((math.cos(a)*.157,.014,math.sin(a)*.157), .034,.014,.034) for a in np.radians((90,210,330))], BLUE)], .0068, tris_max=1100, clay_amp=0)
TIA = (1.23, .05, -1.80)      # từ kính tới viên ngọc trên khung: (dx, dy, dz)
@P('tia')
def f():      # tia sáng mềm từ kính tới viên ngọc
    d = np.array(TIA); L = np.linalg.norm(d); u = d/L; a = np.cross(u, (0,1,0)); a /= np.linalg.norm(a); b = np.cross(a, u); V_ = [tuple(d*t+(a*math.cos(q)+b*math.sin(q))*(.018+.065*t)) for t in (0,.5,1) for q in np.arange(12)*2*math.pi/12]
    return tam('glassyTia', V_, [(j*12+i, j*12+(i+1)%12, (j+1)*12+(i+1)%12, (j+1)*12+i) for j in range(2) for i in range(12)], '#fff4b4', pivot=(0,0,0))
@P('luoi')
def f():      # lưới nắng lung linh trên nền cát: mạng ô cong mảnh. Nút glassyGon
    r = np.random.default_rng(6); V_, F_ = [], []; sx, sz = .62, .54; J = {}
    def q(i, j):
        if (i,j) not in J: J[i,j] = (i*sx*.5+r.uniform(-.13,.13), j*sz+(.18 if (i+j) % 2 else -.18)*.9+r.uniform(-.10,.10))
        return J[i,j]
    def canh(a, b):
        (x0,z0), (x1,z1) = a, b; L = math.hypot(x1-x0, z1-z0); nx, nz = -(z1-z0)/L, (x1-x0)/L; c = r.uniform(-.06,.06); w = r.uniform(.010,.026); k0 = len(V_)
        for t in np.linspace(0,1,6): m = math.sin(math.pi*t); x, z = x0+(x1-x0)*t+nx*c*m, z0+(z1-z0)*t+nz*c*m; ww = w*(1.5-.95*m); V_.extend([(x+nx*ww,0,z+nz*ww), (x-nx*ww,0,z-nz*ww)])
        for i in range(5): F_.append((k0+2*i, k0+2*i+2, k0+2*i+3, k0+2*i+1))
    for j in range(-4, 5):
        for i in range(-11, 11):
            if (i/11)**2+(j/4.4)**2 > r.uniform(.7,1.05): continue
            canh(q(i,j), q(i+1,j))
            if (i+j) % 2: canh(q(i,j), q(i,j+1))
    for k, f_ in enumerate(F_):      # mặt ngửa lên
        a, b, c = (np.array(V_[m]) for m in f_[:3])
        if np.cross(b-a, c-a)[1] < 0: F_[k] = f_[::-1]
    return tam('glassyGon', V_, F_, '#fffce4')
def ap(x, y, ra=.0): return vach.mat(x, y)+ra      # áp lên mặt vách
VET = {'vet1': (.95, 1.40), 'vet2': (2.45, .60), 'vet3': (3.95, 1.40)}
def o_(k): x, y = VET[k]; y += vach.song(x); return x, y, vach.mat(x, y)
@P('vet1')
def f():      # dấu vết 1: những lớp mỏng cong như vòm, xếp chồng
    X, Y, Z = o_('vet1'); L = []
    for k in range(6):
        R_ = .48-.068*k; pt = lambda t: (R_*math.cos(t)*(1+.05*math.sin(5*t+k)), -.19+R_*.80*math.sin(t)**.72*(1+.07*math.sin(7*t+k*1.3)))
        L.append((tube([(*pt(t), ap(X+pt(t)[0], Y+pt(t)[1])-Z+.010) for t in np.linspace(.06, math.pi-.06, 26)], .026 if k % 2 == 0 else .016), ('#a85a4c', '#ffe9b8', '#c87c58', '#fff0cc', '#a85a4c', '#ffdf9c')[k]))
    return sculpt('vet1', L, .0095, tris_max=1900, clay_amp=.0010)
@P('vet2')
def f():      # dấu vết 2: chuỗi hạt tròn nối nhau, hoá đá
    X, Y, Z = o_('vet2'); q = [(-.50+.110*i, .03+.060*math.sin(i*.95)) for i in range(10)]; q2 = [(-.20+.092*i, -.145+.030*math.sin(i*1.2+1)) for i in range(6)]
    return sculpt('vet2', [([ell((x,y,ap(X+x,Y+y)-Z+.010), .057,.050,.036) for x, y in q], mau3('#9c4c3c', '#e0885c', '#ffe0a0')), ([ell((x,y,ap(X+x,Y+y)-Z+.008), .047,.038,.030) for x, y in q2], mau3('#8a4a5c', '#d07c78', '#ffd4b0'))], .0085, tris_max=1700, clay_amp=.0010)
@P('vet3')
def f():      # dấu vết 3: nhiều vết que nhỏ in vào đá
    X, Y, Z = o_('vet3'); q = [(-.26,.08,20), (-.10,.13,-35), (.08,.09,15), (.25,.11,70), (-.20,-.07,-20), (-.02,-.04,60), (.16,-.06,-10), (.31,-.05,30), (-.08,-.15,5), (.12,-.16,-40)]
    return sculpt('vet3', [([cap((x-.055*math.cos(math.radians(a)),y-.055*math.sin(math.radians(a)),ap(X+x,Y+y)-Z+.008), (x+.055*math.cos(math.radians(a)),y+.055*math.sin(math.radians(a)),ap(X+x,Y+y)-Z+.008), .034) for x, y, a in [(1.25*x_,1.25*y_,a_) for x_, y_, a_ in q]], mau3('#7c4470', '#c070a0', '#ffc8d8'))], .0080, tris_max=1700, clay_amp=.0010)
@P('tem')
def f():      # hình dán câu kết: bạn vi khuẩn đầu tiên
    return sculpt('tem', [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.014), .049,.049, n=30), lambda P, n: mix('#3c9cc8', '#b4f0ec', ss(P[:,1], -.04, .04))), (cap((-.012,-.002,.016), (.014,.004,.016), .0145), mau3('#e8683c', '#ffb06c', '#fff0c4')), ([ell((.010+s*.006,.008,.0305), .0026,.0034,.002) for s in (-1,1)], DEN), (tube([(-.026-.016*t,-.004+.004*math.sin(t*7),.016) for t in np.linspace(0,1,7)], .0028), '#ffd8a4'), ([ball((-.024,.026,.016), .0046), ball((.030,-.024,.016), .0040), ball((.028,.030,.016), .0032)], '#ffffff')], .0026, tris_max=1100, clay_amp=0)
P.run()
