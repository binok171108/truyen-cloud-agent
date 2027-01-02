# Đồ của chương 7: giỏ bay và bếp lửa, khăn che có cái đuôi, hai khinh khí cầu phía sau, khóm rau có lá lật, ủng, bùn lấm, nước mắt, cánh cối xay, khăn mũi
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
P = Props('/home/user/book/ch07/src/_raw/props')
KEM, SAN, VANG, LAM, NGOC, HONG = '#fffaf0', '#f0826c', '#ffc84a', '#4a88a6', '#458a88', '#f29eb6'
BONG = lambda a, b: (lambda P_, n: mix(a, b, ss(n[:,1]*.8+n[:,2]*.25, -.2, .95)))
def nhe(name, parts, res=.42, pivot=None, ao=.0, jit=.02):      # khối nặn nhẹ: giữ lưới của từng khối, không gộp lại
    import claylib as C
    obs = []
    for prims, col in parts:
        C.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        C.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=ao, jitter=jit)
        for f in me.polygons: f.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(42)); vmat(ob, name); obs.append(ob)
    return fuse(name, obs, pivot)
def luoi(name, vs, fs, col, pivot=None, hai=True):      # tấm mỏng hai mặt
    if hai: n = len(vs); vs = vs+vs; fs = fs+[tuple(n+i for i in reversed(f)) for f in fs]
    me = bpy.data.meshes.new(name); me.from_pydata([B(v) for v in vs], [], fs); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0, light=.04); shade_smooth(ob); vmat(ob, name); return fuse(name, [ob], pivot)
def bongden(rx, rz, y=.010, name='glass_bong'):
    n = 32; vs = [(0,y,0)]+[(rx*math.cos(2*math.pi*k/n), y, rz*math.sin(2*math.pi*k/n)) for k in range(n)]; me = bpy.data.meshes.new(name); me.from_pydata([B(v) for v in vs], [], [(0,1+(k+1)%n,1+k) for k in range(n)]); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, '#2a2440', ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name); return ob
# ───────── giỏ mây: gốc ở giữa đáy, dài 1.84, sâu 1.24, thành cao .46. Nút: than, bep (khung, đầu đốt, tay vặn), lua, neo (dây và cọc)
HX, HZ, HH = .92, .62, .46
def vien(y, r, sx=0, n=40):      # đường chữ nhật bo góc quanh giỏ
    rc = .22; pts = []
    for cx, cz, a0 in ((HX-rc,HZ-rc,0),(-HX+rc,HZ-rc,90),(-HX+rc,-HZ+rc,180),(HX-rc,-HZ+rc,270)): pts += [(cx+(rc+sx)*math.cos(math.radians(a0+t)), y, cz+(rc+sx)*math.sin(math.radians(a0+t))) for t in (0,22,45,68,90)]
    return pts+[pts[0]]
def may(P_, n):      # mặt đan mây: ô đan so le
    u = np.where(np.abs(n[:,2]) > .6, P_[:,0], P_[:,2]); a = np.floor(u/.085); b = np.floor(P_[:,1]/.062); k = (a+b) % 2; s = np.abs(((u/.085) % 1)-.5)*2; return mix(mix('#c08f58', '#dcae74', k), '#f2d09c', (1-s)*.45)
def thanh(x):      # tường giỏ dày mỏng, loe nhẹ lên miệng, chia nhỏ để hoa văn đan rõ
    vs, fs = [], []; ny, seg = 8, []
    base = vien(0, 0)[:-1]; fine = []
    for i in range(len(base)):
        a, b = base[i], base[(i+1) % len(base)]; m = max(1, int(round(math.hypot(b[0]-a[0], b[2]-a[2])/.0425))); fine += [(a[0]+(b[0]-a[0])*t/m, a[2]+(b[2]-a[2])*t/m) for t in range(m)]
    N = len(fine)
    for side, off in ((1, 0), (-1, -.045)):
        o = len(vs)
        for j in range(ny+1):
            y = .03+(HH-.03)*j/ny; k = .955+.045*(j/ny)+off
            vs += [(fx*k, y, fz*(k if side > 0 else k-.02)) for fx, fz in fine]
        for j in range(ny):
            for i in range(N): q = (o+j*N+i, o+j*N+(i+1)%N, o+(j+1)*N+(i+1)%N, o+(j+1)*N+i); fs.append(tuple(reversed(q)) if side > 0 else q)
    return vs, fs
@P('gio', size=460)
def f():
    vs, fs = thanh(0); me = bpy.data.meshes.new('w'); me.from_pydata([B(v) for v in vs], [], fs); me.update(); w = link(bpy.data.objects.new('w', me)); paint(w, may, ao=0, jitter=0, light=.05); shade_smooth(w); vmat(w, 'than')
    than = nhe('than', [([box((0,.035,0), HX*.93,.018,HZ*.92,.02)], wood('#d8a878', '#b88458', 30, axis=0)), (tube(vien(HH+.005, 0, .005), .036), BONG('#a8603c', '#d88c5c')), (tube(vien(.245, 0, .006), .014), '#b87448'), (tube(vien(.045, 0, -.03), .026), BONG('#a8603c', '#cc7c50')),
        ([ell((x,.33,HZ+.045), .075,.085,.055) for x in (-.62,-.34)]+[ell((x,.45,HZ+.045), .028,.022,.022) for x in (-.62,-.34)], BONG('#d8c08c', '#f8ecc8')), ([ring((x,.47,HZ+.035), .030,.008,'x',n=12) for x in (-.62,-.34)], '#a8603c')], res=.5)
    than = fuse('than', [than, w])
    K = [(s*.80, t*.50) for s in (-1,1) for t in (-1,1)]
    bep = nhe('bep', [([cap((x,HH-.02,z),(x*.40,1.60,z*.52),.020) for x, z in K], wood('#e2b886', '#c49464', 20, axis=1)), (tube([(a*.40,1.60,b*.52) for a, b in ((-.80,-.50),(.80,-.50),(.80,.50),(-.80,.50),(-.80,-.50))], .022), '#8aa0b4'), ([cap((-.32,1.60,0),(.32,1.60,0),.018)], '#8aa0b4'),
        ([cyl((0,1.50,0),(0,1.66,0),.115,.135,n=24), cyl((0,1.66,0),(0,1.70,0),.155,.155,n=24)], metal('#b8c8d4', '#f4fafc', '#7c8ca0')), (ring((0,1.57,0), .124,.012,n=22), SAN), ([cap((0,1.52,0),(.20,1.40,.02),.014), cap((.20,1.40,.02),(.245,1.06,.03),.013)], '#8aa0b4'), ([ball((.248,1.03,.03), .036)], SAN)], res=.5)
    lua = nhe('lua', [([lathe(curve([(.02,0),(.095,.06),(.115,.16),(.070,.34),(.022,.50),(0,.56)], 4), (0,1.70,0), n=22)], lambda P_, n: mix('#ffb03c', '#ff8a3c', ss(P_[:,1], 1.72, 2.15))), ([lathe(curve([(.01,0),(.055,.04),(.066,.11),(.036,.24),(0,.34)], 4), (0,1.70,.075), n=18)], '#fff0a0')], res=.9, pivot=(0,1.70,0))
    C = [(-1.38,-.72),(1.38,-.72),(-1.38,.66),(1.38,.66)]; neo = nhe('neo', [([cap((x,-.03,z),(x+.06*(1 if x > 0 else -1),.20,z),.030,.036) for x, z in C], '#a8785c'), ([cap((x,.15,z),((.86 if x > 0 else -.86),.44,(.50 if z > 0 else -.50)),.011) for x, z in C], '#fff2dc')], res=.4)
    return [than, bep, lua, neo]
# ───────── khăn ca rô phủ góc phải giỏ (toạ độ của giỏ), và cái đuôi thò ra
CARO = lambda P_, n: mix(mix('#fff6ea', '#f29484', ss(np.sin(P_[:,0]*46), -.1, .1)*.55), '#e8705c', ss(np.sin(P_[:,0]*46), -.1, .1)*ss(np.sin((P_[:,2]-P_[:,1])*46), -.1, .1)*.9+ss(np.sin((P_[:,2]-P_[:,1])*46), -.1, .1)*.28)
@P('khan', size=320)
def f():      # khăn đi theo một đường: từ sau lưng, vồng qua người nấp bên dưới, vắt qua thành trước, rủ ra ngoài
    Lp = curve([(-.56,.16),(-.53,.46),(-.30,.76),(-.02,.84),(.28,.74),(.50,.56),(.64,.545),(.700,.47),(.705,.32),(.712,.14)], 5); NV, NU = len(Lp), 27; vs, fs = [], []
    for j, (z, y) in enumerate(Lp):
        for i in range(NU):
            u = 2*i/(NU-1)-1; t = j/(NV-1); ngoai = ss(np.array(z), .55, .66); be = .33+.02*math.sin(t*9); x = .535+be*u*(1-.10*float(ngoai)); rut = (abs(u)**3.2)*(.50*(1-float(ngoai)))*max(0, y-.10)/.7
            h = y-rut+.014*math.sin(u*9+t*7)*(1-abs(u))+.010*math.sin(u*17+t*3); zz = z+(.016*math.sin(u*13+1) if z > .66 else 0); vs.append((x, max(.09, h)-(.03*math.sin(u*5) if j == NV-1 else 0), zz))
    for j in range(NV-1):
        for i in range(NU-1): fs.append((j*NU+i, (j+1)*NU+i, (j+1)*NU+i+1, j*NU+i+1))
    lu = lambda P_: np.where(P_[:,2] > .62, .66-(P_[:,1]-.55), P_[:,2])
    def caro(P_, n): a = ss(np.sin(P_[:,0]*42), -.25, .25); c = ss(np.sin(lu(P_)*42), -.25, .25); return mix(mix('#fff6ea', '#f6b0a0', np.maximum(a, c)), '#e8705c', a*c)
    return [luoi('vai', vs, fs, caro, pivot=(.56,.50,.06))]
DUOI = lambda P_, n: mix(mix('#58a83c', '#b4e470', ss(n[:,1]+n[:,2]*.4, -.4, .9)), mix('#f0a03c', '#ffd070', ss(n[:,1]+n[:,2]*.4, -.4, .9)), ss(np.sin((P_[:,0]*1.0+P_[:,1]*1.2)*52), .25, .55))
@P('duoi')
def f():      # gốc ở thành giỏ: đuôi vắt qua thành, cong lên ở chót
    L = curve([(0,.03,-.08),(.0,.065,.02),(.01,.02,.11),(.03,-.12,.15),(.09,-.22,.17),(.18,-.215,.19),(.225,-.14,.19),(.20,-.085,.19)], 4); n = len(L); return [sculpt('duoi', [([cap(L[i], L[i+1], .052-.030*i/n, .052-.030*(i+1)/n) for i in range(n-1)], DUOI)], .010, tris_max=620, clay_amp=.0003, pivot=(0,.05,0))]
# ───────── khinh khí cầu phía sau: nút do (san hô kem), xanh (ngọc vàng). Gốc ở đáy giỏ
def bau(name, mui, dai=None):      # 14 múi, mỗi múi ba cột; dai(j) trả màu theo hàng thì thành sọc ngang
    m = 19; L = 3.0; vs, fs, cs = [], [], []
    def rr(t): return max(.30, 1.38*math.sin(math.pi/2*min(1, t/.6)**.92)**1.08) if t < .6 else 1.38*math.sqrt(max(0, 1-((t-.6)/.4)**2))
    def manh(t0, t1, g, c, k=3):
        o = len(vs)
        for t in (t0, t1):
            for i in range(k): u = i/(k-1); a = 2*math.pi*(g+u-.5)/14+math.pi/2; q = rr(t)*(.975+.04*math.sin(math.pi*u)); vs.append((q*math.cos(a), 1.35+L*t, q*math.sin(a))); cs.append(c)
        fs.extend([(o+i, o+i+1, o+k+i+1, o+k+i) for i in range(k-1)])
    T = [(j/(m-1))**.9 for j in range(m)]
    for j in range(m-1):
        for g in range(14): manh(T[j], T[j+1], g, dai[j] if dai else mui[g % len(mui)])
    me = bpy.data.meshes.new(name); me.from_pydata([B(v) for v in vs], [], [tuple(reversed(f)) for f in fs]); me.update(); ob = link(bpy.data.objects.new(name, me)); C_ = np.array([hexrgb(c) for c in cs]); paint(ob, lambda P_, n: C_, ao=0, jitter=0, light=.05); shade_smooth(ob); vmat(ob, name)
    d = [Vector(B((v[0]*.55, (v[1]-3.05)*.62, v[2]*.55))).normalized() for v in vs]; me.normals_split_custom_set_from_vertices(d); return ob
@P('kkc', size=420)
def f():
    K_ = '#fff4e0'; SAD = ['#4fa8a8']*3+[K_]*2+['#f4b04c']*2+[K_]*1+['#7cc4dc']*3+[K_]*1+['#f4b04c']*2+[K_]*2+['#4fa8a8']*2
    gio = lambda c: [([box((0,.24,0), .42,.22,.32,.05)], BONG('#c08f58','#eccb94')), ([box((0,.46,0), .44,.030,.34,.03)], c), ([cap((a*.38,.46,b*.28),(a*.27,1.37,b*.20),.012) for a in (-1,1) for b in (-1,1)], '#e2b886')]
    return [fuse('do', [nhe('dog', gio('#e8705c'), res=.5), bau('dob', ['#f0806c', K_, '#ffd45c', K_][:2]+['#f0806c','#ffd45c'])]), fuse('xanh', [nhe('xanhg', gio('#4a88a6'), res=.5), bau('xanhb', [K_], SAD)])]
# ───────── khóm rau bé chạm: nút trai, phai là hai nửa lá bản lề ở gốc; qua là thứ nấp bên trong
LX = lambda P_, n: mix(mix('#3f9058', '#a4dc74', ss(P_[:,1], .0, .36)), '#d4f0a0', ss(n[:,1], .2, .9)*.25)
LX2 = lambda P_, n: mix('#4a9c50', '#b8e478', ss(P_[:,1], .0, .34))
def nua(name, s_, c, L=.44, w=.135):      # bốn chiếc lá to cong cụp vào giữa, gân sáng, mép lượn
    vs, fs = [], []
    for a, k, yy in ((-74,.88,0),(-26,1.0,.01),(26,.95,.0),(74,.84,.01)):
        r = math.radians(a); d = np.array([s_*math.cos(r), 0, math.sin(r)]); q = np.array([-d[2], 0, d[0]]); o = len(vs); NL, NW = 9, 7
        for j in range(NL):
            t = j/(NL-1); ra = .05+.20*math.sin(t*2.35)*k-.10*t*t; y = .0+L*k*(t*1.02-.16*t**3)+yy; ww = w*k*math.sin(math.pi*min(1, .10+.88*t**.85))**.75*1.05
            for i in range(NW): u = 2*i/(NW-1)-1; p = d*(ra+.045*u*u-.010*(abs(u) < .2))+q*(u*ww); vs.append((float(p[0]), y+.010*math.sin(u*9+j*1.3)*abs(u), float(p[2])))
        fs += [(o+j*NW+i, o+j*NW+i+1, o+(j+1)*NW+i+1, o+(j+1)*NW+i) for j in range(NL-1) for i in range(NW-1)]
    gan = np.array([[1.0 if i % 7 == 3 else 0.0] for i in range(len(vs))]*2)[:,0]
    def mau(P_, n): base = c(P_, n); return base
    return luoi(name, vs, fs, mau, pivot=(s_*.10,.02,0))
@P('khomb')
def f():
    bc = nhe('qua', [([ell((0,.15,0), .160,.148,.160)], lambda P_, n: mix('#94cc68', '#e6f6b0', ss(n[:,1]+.35*np.sin(np.arctan2(P_[:,2], P_[:,0])*6), -.5, .9))), ([cap((0,.285,.03),(.02,.15,.155),.007,.004), cap((-.02,.285,.02),(-.11,.14,.110),.006,.004), cap((.02,.285,.02),(.12,.14,.100),.006,.004)], '#f2fbd0')], res=.8, pivot=(0,0,0))
    return [nua('trai', -1, LX2), nua('phai', 1, LX2), bc]
@P('khomc')
def f():
    q = [([lathe(curve([(0,0),(.026,.035),(.050,.12),(.064,.20),(.040,.235),(0,.24)], 3), (x,0,z), n=18)], lambda P_, n: mix('#f07c2c', '#ffb060', ss(n[:,0]*-.3+n[:,2]*.6+.3*np.sin(P_[:,1]*90), -.2, .9))) for x, z in ((-.095,.02),(.0,.06),(.095,.02))]+[([ell((x+d,.27+.02*(d == 0),z), .020,.055,.018,(0,0,-d*420)) for x, z in ((-.095,.02),(.0,.06),(.095,.02)) for d in (-.030,0,.030)], BONG('#58a84c', '#a8e068'))]
    return [nua('trai', -1, LX), nua('phai', 1, LX), nhe('qua', q, res=.42, pivot=(0,0,0))]
LN = lambda P_, n: mix(mix('#86bc4c', '#dcf090', ss(P_[:,1], .0, .30)), '#f4fac4', ss(n[:,1], .2, .9)*.25)
@P('khomn')
def f(): return [nua('trai', -1, LN, .40, .150), nua('phai', 1, LN, .40, .150)]
# ───────── ủng cao su: gốc ở cổ chân, mũi về +z; bốn màu là bốn nút
@P('ung')
def f():
    out = []
    for n, c, d in (('vang','#f4b43c','#ffdc80'),('hong','#ec7c9c','#ffb4c8'),('lam','#3f88b8','#84c4e8'),('do','#dc5c4c','#f8988a')): out.append(sculpt(n, [([cyl((0,-.06,0),(0,.090,-.002),.062,.068), ell((0,-.060,.045), .064,.046,.090), ell((0,-.070,.075), .060,.036,.062)], BONG(c, d)), ([ring((0,.090,-.002), .060,.014,'y')], KEM), ([cyl((0,.082,-.002),(0,.094,-.002),.052)], '#6a5060'), ([ell((0,-.098,.040), .068,.012,.098)], '#6a5668')], .0075, tris_max=620, clay_amp=.0002, pivot=(0,0,0)))
    return out
# ───────── vệt bùn lấm: bốn đốm dẹt úp lên mặt, bụng; gốc ở giữa, mặt về +z
@P('lem')
def f(): return [nhe(n, [([ell((0,0,0), a,b,.012), ell((a*.8,-b*.5,-.002), a*.45,b*.5,.010), ell((-a*.6,b*.75,-.002), a*.32,b*.36,.009)], BONG('#82583e', '#b08260'))], res=.6, pivot=(0,0,0)) for n, a, b in (('to',.050,.036),('nho',.028,.022))]
@P('lemat')
def f(): return [nhe(n, [([ell((x,0,0), .017,.020,.012), cap((x,.010,0), (x,.034,-.002), .0125, .002)], lambda P_, q: mix('#5ab4ec', '#e4f8ff', ss(q[:,1]*.6+q[:,2]*.5-q[:,0]*.3, -.1, .95)))], res=.8, pivot=(x,.034,0)) for n, x in (('t', -.075), ('p', .075))]
# ───────── cánh cối xay gió: quay quanh z
@P('canhcoi')
def f():
    ps = [([cyl((0,0,-.10),(0,0,.06),.11,n=16)], '#8e6656')]
    for k in range(4):
        a = math.radians(20+90*k); d = np.array([math.cos(a), math.sin(a)]); q = np.array([-d[1], d[0]]); p = lambda t, o, z=0: (float(d[0]*t+q[0]*o), float(d[1]*t+q[1]*o), z); g = math.degrees(a)
        ps += [([cap(p(.05,0), p(2.15,0), .045,.028)], '#b07c58'), ([box(p(1.30,.21,.0), .84,.19,.010,.004,(0,0,g))], KEM), ([box(p(.50+.40*i,.21,.014), .015,.20,.010,.003,(0,0,g)) for i in range(5)]+[box(p(1.30,o,.014), .85,.014,.010,.003,(0,0,g)) for o in (.03,.40)], '#f0826c')]
    return [nhe('canh', ps, res=.35, pivot=(0,0,0))]
@P('bongdat')
def f(): return [bongden(1.05, .72)]
# ───────── bảng gỗ nhỏ có chữ dinosaur, Na cầm trước ngực
@P('thechu')
def f():
    b = nhe('bang', [([box((0,0,0), .33,.125,.014,.03)], wood('#f4dcb0', '#dcb884', 30, axis=0)), ([box((0,0,-.006), .35,.145,.010,.035)], '#4f9a68'), ([ell((-.27,.085,.016), .030,.016,.006,(0,0,30)), ell((-.235,.095,.016), .024,.013,.006,(0,0,-25))], '#7cc46a')], res=.6)
    return [fuse('bang', [b, chu('chu', 'dinosaur', .165, .014, (0,-.045,.012), '#3c6f4c', w_max=.58)])]
P.run()
