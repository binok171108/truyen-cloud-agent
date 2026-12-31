# đồ vật chương 5: tán bàng từng cụm, lá, đống lá, máy bán hàng có mặt, tờ tiền tưởng tượng của truyện (số 5 và chữ nghìn), hàng hóa, cúc áo, ô to, xe giao hàng, tay Dẻo ôm cây, bàn tay bé xíu
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch05/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886'
R0 = np.random.default_rng(55)
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.015):      # khối nhẹ, cạnh sắc, không nặn lại
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
bong = lambda a, b: (lambda Q, n: mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)))
# ── lá bàng: to, đầu tròn, cuống nhỏ, có gân; các lá con là tấm mỏng hai mặt
LA = [('#3f9454','#7cc452'), ('#64b84a','#a8dc5c'), ('#7cc04c','#c2e46c'), ('#e8a03c','#ffd46c'), ('#e87458','#f8a884'), ('#64b84a','#b4e060')]
def laluoi(name, items, s0=1.0):      # items: (tâm, hướng pháp tuyến, xoay, cỡ, màu) → một lưới gồm nhiều lá, mỗi lá 10 tam giác hai mặt
    V_, F_, C_ = [], [], []; T = [(0,-.5,0), (.17,-.14,-.02), (.31,.18,-.05), (.21,.43,-.05), (0,.52,-.02), (-.21,.43,-.05), (-.31,.18,-.05), (-.17,-.14,-.02), (0,.12,.035)]
    for c, n, a, s, k in items:
        n = np.array(n, float); n /= np.linalg.norm(n); u = np.cross([0,1,0] if abs(n[1]) < .95 else [1,0,0], n); u /= np.linalg.norm(u); v = np.cross(n, u); ca, sa = math.cos(a), math.sin(a); uu, vv = u*ca+v*sa, v*ca-u*sa; i0 = len(V_)
        for x, y, z in T: V_.append(np.array(c)+(uu*x+vv*y+n*z)*s*s0); C_.append((k, y))
        for i in range(8): F_ += [(i0+8, i0+i, i0+(i+1) % 8), (i0+8, i0+(i+1) % 8, i0+i)]
    # hai mặt: chép đỉnh để bóng đúng
    n_ = len(V_); me = bpy.data.meshes.new(name); V2 = V_+V_; F2 = [f if j % 2 == 0 else tuple(q+n_ for q in f) for j, f in enumerate(F_)]
    me.from_pydata([B(tuple(p)) for p in V2], [], F2); me.update(); ob = link(bpy.data.objects.new(name, me)); cc = C_+C_
    def mau(P_, n):
        out = np.zeros((len(P_), 3)); L = np.array([[hexrgb(a), hexrgb(b)] for a, b in LA]); D = np.array([[*p] for p in V2])
        from mathutils import kdtree
        kd = kdtree.KDTree(len(D)); [kd.insert(p, i) for i, p in enumerate(D)]; kd.balance()
        for i, p in enumerate(P_): j = kd.find(tuple(p))[1]; k, y = cc[j]; t = min(1, max(0, .5+y*.8+(.25 if j % 9 == 8 else 0))); out[i] = L[k][0]*(1-t)+L[k][1]*t
        return out
    paint(ob, mau, ao=0, jitter=.03); shade_smooth(ob); vmat(ob, name); return ob
def rai(c, r, n, s=.17, cam=.12, tren=-.2, seed=1):      # rải lá trên mặt khối bầu dục
    g = np.random.default_rng(seed); O = []
    while len(O) < n:
        d = g.normal(size=3); d /= np.linalg.norm(d)
        if d[1] < tren or d[2] < -.55: continue
        O.append((tuple(np.array(c)+d*np.array(r)*1.01), d/np.array(r)+np.array([0,.3,.3]), g.uniform(0, 6.28), s*g.uniform(.8, 1.2), int(g.choice([3,4])) if g.random() < cam else int(g.choice([0,1,2,5]))))
    return O
def cumla(name, L, n, s=.30, cam=.10, pivot=None, res=.42, seed=1, col=('#3f8a54','#94cc54')):
    k = nhe(name+'_', [([ell(c, *r) for c, r in L], bong(*col))], res); k2 = laluoi(name+'l', [q for i, (c, r) in enumerate(L) for q in rai(c, r, n, s, cam, -.35, seed+i*7)])
    return fuse(name, [k, k2], pivot)

@P('tan')
def f():      # tán cây bàng, sáu cụm t1..t6 rụng riêng; gốc ở chân thân cây
    D = [(-1.12,2.12,.10,.74,.30,.56), (1.12,2.18,.12,.74,.30,.56), (-.66,2.74,.10,.70,.29,.55), (.70,2.80,.05,.68,.28,.54), (0,3.24,0,.66,.28,.52), (.02,2.38,.46,.62,.27,.40)]; O = []
    for i, (x, y, z, a, b, c) in enumerate(D): O.append(cumla(f't{i+1}', [((x,y,z),(a,b,c)), ((x-a*.45,y-.06,z+.12),(a*.55,b*.8,c*.7)), ((x+a*.5,y-.04,z+.05),(a*.5,b*.78,c*.7)), ((x+a*.05,y+.14,z-.05),(a*.62,b*.8,c*.7))], 14, .37, .13, (x,y+.05,z-.1), seed=10+i))
    return O
@P('la')
def f():      # một chiếc lá bàng to: 'tuoi' còn tươi, 'heo' héo quăn; gốc ở giữa lá, mặt lá quay ra trước, cuống ở dưới
    def ham(q, cuon): return lambda U, V: (lambda w, y: np.stack([(U-.5)*2*w, y, q*(np.abs(U-.5)*2*w)*.35-cuon*(V-.45)**2*.28+np.abs(np.sin(V*np.pi*5))*.0035], 1))(.066*np.sin(np.clip(V,0.001,1)**1.35*np.pi)**.75+.0035, -.105+V*.215)
    gan_ = lambda a, b, g: lambda Q, n: mix(mix(a, b, ss(Q[:,1], -.10, .11)), g, np.maximum(ss(-np.abs(Q[:,0]), -.007, -.002), ss(np.sin((Q[:,1]-np.abs(Q[:,0])*.8)*150), .86, .98)*.55))
    us, vs = np.linspace(0,1,13), np.linspace(0,1,19)
    A = [grid(k, ham(1, .2), us, vs, gan_('#e8604c','#ffb04c','#fff0b0'), wrap=False, jitter=.01, flip=j) for j, k in ((False,'a'),(True,'b'))]; A.append(nhe('c', [(tube([(0,-.10,0),(.004,-.125,.004),(.014,-.150,.010)], .0045), '#f2c45c')], .4))
    H = [grid(k, ham(3.4, 2.8), us, vs, gan_('#8a5c4c','#b48860','#6a4c48'), wrap=False, jitter=.03, flip=j) for j, k in ((False,'d'),(True,'e'))]; H.append(nhe('g', [(tube([(0,-.10,-.02),(.006,-.13,-.03),(.03,-.150,-.03)], .0045), '#8e6656')], .4))
    return [fuse('tuoi', A), fuse('heo', H)]
@P('lamat')
def f():      # lá dính kín mặt vua; gốc ở khớp đầu
    O = []; g = np.random.default_rng(4)
    for i, (x, y) in enumerate(((0,.10),(-.075,.135),(.075,.13),(-.07,.05),(.07,.055),(0,.17),(0,.02),(-.105,.09),(.105,.095))): O.append(((x,y,.128-.6*(x*x+(y-.09)**2)), (x*2.2,(y-.09)*1.6,1), g.uniform(0,6.28), .125, [1,3,0,2,4,5,1,3,2][i]))
    return laluoi('lamat', O)
@P('dong')
def f():      # đống lá ngập tới cằm cô chủ: năm mảng k1..k5 và tám lá lẻ l1..l8; gốc giữa đáy (chỗ cô chủ đứng)
    D = [((0,.08,.30),(.46,.30,.28)), ((-.52,.06,.04),(.36,.25,.34)), ((.54,.05,.02),(.36,.24,.34)), ((0,.10,-.28),(.50,.30,.24)), ((0,.17,.08),(.40,.285,.26))]; O = []
    for i, (c, r) in enumerate(D): O.append(cumla(f'k{i+1}', [(c, r)], 24, .20, .30, (c[0],.15,c[2]), .5, 40+i, ('#5a9c4c','#a8cc54')))
    g = np.random.default_rng(8)
    for i, (x, y, z) in enumerate(((-.30,.36,.22),(.33,.33,.20),(-.62,.29,.18),(.66,.27,.15),(-.16,.40,.27),(.18,.41,.24),(-.80,.12,.22),(.84,.10,.20))): O.append(laluoi(f'l{i+1}', [((x,y,z), (g.uniform(-.4,.4),.7,.8), g.uniform(0,6.28), .24, [3,1,4,2,5,3,1,4][i])])); set_pivot(O[-1], (x,y,z))
    return O
@P('dongc')
def f():      # lá vun quanh gốc cây; gốc ở chân thân
    L = [((.52*math.cos(a), .02, .40*math.sin(a)+.05), (.30,.20,.24)) for a in np.linspace(0, 6.28, 8)[:-1]]; return cumla('dongc', L, 20, .20, .38, (0,0,0), .42, 70, ('#7c9c4c','#c8c45c'))
@P('lanon')
def f():      # chiếc lá non xanh mơn mởn; gốc ở cuống
    def ham(s, a): return lambda U, V: (lambda w, l: np.stack([math.sin(a)*l+(U-.5)*2*w*math.cos(a), math.cos(a)*l-(U-.5)*2*w*math.sin(a), .010*np.sin(V*3)+np.abs(U-.5)*w*.8], 1))(s*.30*np.sin(np.clip(V,.001,1)*np.pi)**.8+.001, V*s)
    c = lambda Q, n: mix('#94d054', '#dcf49c', ss(Q[:,1], .0, .11)); O = [grid(f'g{i}{j}', ham(s, a), 7, 9, c, wrap=False, jitter=.01, flip=bool(j)) for i, (s, a) in enumerate(((.115,.0),(.075,.95),(.075,-.95))) for j in (0,1)]
    return fuse('lanon', O+[nhe('c', [(cap((0,-.045,0),(0,.01,0),.005), '#b4dc6c')], .4)])
# ── tiền tưởng tượng của truyện: tấm giấy bạc hà nhạt, viền hồng lượn, số 5 to và chữ nghìn, hình cái nơ. Không giống tiền nào có thật
def totien(name, k=1.0):
    W_, H_ = .118*k, .062*k
    p = nhe('p', [(box((0,0,0), W_,H_,.0028,.002), '#f6b4b4'), (box((0,0,.0012), W_*.92,H_*.86,.0028,.002), '#d6efdc'), ([ell((s*W_*.98, q*H_*.5, 0), .010*k,.013*k,.0027) for s in (-1,1) for q in (-1,0,1)], '#f6b4b4'), ([ell((.060*k+s*.018*k,.024*k,.0045), .017*k,.011*k,.002,(0,0,s*22)) for s in (-1,1)]+[ell((.060*k,.024*k,.0055), .007*k,.008*k,.002)], '#f0907c')], .4)
    return fuse(name, [p, chu('s', '5', .112*k, .0, (-.058*k,-.036*k,.0058), '#3c80a6'), chu('n', 'nghìn', .046*k, .0, (.048*k,-.026*k,.0058), '#3c80a6')])
@P('tien')
def f(): return totien('tien')
@P('xap')
def f():      # xấp tiền xòe như cái quạt; gốc ở chỗ cầm
    O = []
    for i, a in enumerate(np.linspace(38, -38, 5)):
        t = totien(f't{i}', .92); M = Matrix.Rotation(math.radians(-a), 4, 'Y'); t.data.transform(Matrix.Translation(Vector(B((-.02,.075,0))))); t.data.transform(Matrix.Rotation(math.radians(-90+0), 4, 'Y') if 0 else Matrix.Identity(4)); t.data.transform(Matrix.Rotation(math.radians(-a), 4, 'Y')); t.data.transform(Matrix.Translation(Vector(B((0,.0,.007*i))))); t.data.update(); O.append(t)
    return fuse('xap', O)
@P('tienda')
def f():      # tấm "tờ tiền" vuông vức Dẻo căng ra: đen bóng như người Dẻo, viền kem; gốc ở tâm
    return fuse('tienda', [nhe('p', [(box((0,0,0), .48,.265,.012,.010), KEM), (box((0,0,.004), .455,.242,.012,.010), '#38343f'), (box((0,0,.0085), .425,.214,.0085,.006), KEM), (box((0,0,.0095), .418,.207,.0085,.006), '#38343f')], .6), chu('a', '5', .19, .006, (-.330,-.105,.018), KEM), chu('b', '5', .19, .006, (.330,-.105,.018), KEM), chu('c', 'nghìn', .070, .006, (-.312,-.178,.018), '#ffd868'), chu('d', 'nghìn', .070, .006, (.312,-.178,.018), '#ffd868')])
# ── hàng hóa (dùng cho cả máy và đồ rời)
def keo_(x, y, z, s=1.0, c=(HONG,'#fff2dc')):      # kẹo mút: đĩa xoắn hai màu
    xoan = lambda Q, n: np.where((np.sin(np.arctan2(Q[:,1]-(y+.19*s), Q[:,0]-x)*3+np.hypot(Q[:,0]-x,Q[:,1]-(y+.19*s))/s*62) > 0)[:,None], hexrgb(c[0]), hexrgb(c[1])); return [(cap((x,y,z),(x,y+.14*s,z),.0075*s), KEM), (ell((x,y+.19*s,z), .070*s,.070*s,.024*s), xoan)]
def dia_(name, x, y, z, s, c):      # đĩa kẹo mịn để vân xoắn sắc nét
    def ham(U, V): r = np.sin(V*np.pi)*.070*s; return np.stack([x+r*np.cos(U*6.2832), y+r*np.sin(U*6.2832), z+np.cos(V*np.pi)*.026*s], 1)
    return grid(name, ham, 24, 9, lambda Q, n: np.where((np.sin(np.arctan2(Q[:,1]-y, Q[:,0]-x)*3+np.hypot(Q[:,0]-x,Q[:,1]-y)/s*75) > 0)[:,None], hexrgb(c), hexrgb('#fff6e6')), jitter=0, flip=True)
def nuoc_(x, y, z, s=1.0): return [(lathe([(0,0),(.040*s,0),(.046*s,.012*s),(.046*s,.13*s),(.038*s,.155*s),(.018*s,.18*s),(.018*s,.20*s),(0,.20*s)], (x,y,z), n=20), lambda Q, n: mix(mix('#5ab0dc','#c4ecf8', ss(n[:,0]*-.5+n[:,2]*.4+n[:,1]*.4, -.4, .9)), '#fffaf0', ss(-np.abs(Q[:,1]-(y+.075*s)), -.031*s, -.028*s))), (cyl((x,y+.195*s,z),(x,y+.225*s,z),.021*s,n=12), LAM), (ell((x,y+.075*s,z+.046*s), .014*s,.018*s,.004*s), '#5ab0dc')]
def kem_(x, y, z, s=1.0): return [(cyl((x,y,z),(x,y+.11*s,z),.005*s,.042*s,n=14), '#e8b46c'), ([ball((x,y+.135*s,z),.046*s)], '#f6a8b8'), (ball((x,y+.185*s,z),.036*s), '#fff2dc'), (ball((x,y+.226*s,z),.014*s), '#e8604c')]
def odong_(x, y, z, s=1.0): return [(cyl((x,y+.07*s,z),(x,y+.23*s,z),.034*s,.010*s,n=12), lambda Q, n: np.where((np.sin(np.arctan2(Q[:,0]-x,Q[:,2]-z)*5) > 0)[:,None], hexrgb(SAN), hexrgb(KEM))), (cap((x,y+.0,z),(x,y+.25*s,z),.005*s), GO), (tube([(x,y+.005*s,z),(x+.008*s,y-.012*s,z),(x+.026*s,y-.012*s,z),(x+.030*s,y+.004*s,z)],.006*s), GO)]
def bong_(x, y, z, s=1.0, c='#f2b84c'): return [(ell((x,y+.165*s,z), .062*s,.074*s,.055*s), bong(c, '#fff0b8')), (cyl((x,y+.082*s,z),(x,y+.096*s,z),.012*s,.004*s,n=8), c), (tube([(x,y+.085*s,z),(x+.012*s,y+.05*s,z),(x-.006*s,y,z)],.0028*s), KEM)]
@P('nuoc')
def f(): return nhe('nuoc', nuoc_(0,-.11,0,1.15), .8)
@P('mut')
def f(): return fuse('mut', [nhe('q', [(cap((0,-.10,0),(0,.05,0),.0075), KEM)], .5), dia_('d', 0, .095, 0, 1.0, '#f0708c')])
@P('goikeo')
def f():      # gói sáu cái kẹo mút, túi giấy sọc buộc nơ; gốc giữa đáy
    O = [nhe('tui', [(lathe([(0,0),(.075,0),(.082,.02),(.070,.12),(.045,.145),(.066,.175),(.062,.175),(0,.150)], n=22, kz=.7), lambda Q, n: np.where((np.sin(np.arctan2(Q[:,0],Q[:,2]/.7)*9) > 0)[:,None], hexrgb('#8cd0d4'), hexrgb(KEM))), ([ell((s*.030,.145,.040), .028,.017,.012,(0,0,s*20)) for s in (-1,1)]+[ball((0,.145,.046),.011)], SAN)], .5)]
    for i, (x, z, a, c) in enumerate(((-.075,.0,32,'#f0708c'),(-.03,-.02,12,'#f2a83c'),(.03,-.02,-12,'#5ab0b8'),(.075,.0,-32,'#f0708c'),(-.022,.03,8,'#8cc45c'),(.035,.03,-16,'#b08ad0'))): q = [nhe('g', [(cap((0,-.08,0),(0,.05,0),.006), KEM)], .4), dia_('e', 0, .08, 0, .72, c)]; q = fuse(f'z{i}', q); q.data.transform(Matrix.Translation(Vector(B((x,.205,z)))) @ Matrix.Rotation(math.radians(-a), 4, 'Y')); q.data.update(); O.append(q)
    return fuse('goikeo', O)
@P('cuc')
def f():      # cúc áo vàng to của vua; gốc ở tâm
    return nhe('cuc', [(cyl((0,0,-.008),(0,0,.006),.052,n=26), bong('#e8a030','#ffd868')), (ring((0,0,.007),.043,.008,axis='z',n=26), bong('#f0b040','#ffe89c')), ([cyl((sx*.014,sy*.014,.006),(sx*.014,sy*.014,.0085),.0068,n=8) for sx in (-1,1) for sy in (-1,1)], '#8e5c3c'), ([cap((-.014,-.014,.010),(.014,.014,.010),.0035), cap((-.014,.014,.010),(.014,-.014,.010),.0035)], '#e8604c')], .4)
@P('nohong')
def f(): return nhe('nohong', [([ell((s*.060,0,0), .058,.040,.026,(0,0,s*16)) for s in (-1,1)], bong('#e8708c','#f8bccc')), (ball((0,0,.008),.024), '#e8604c'), ([ell((s*.034,-.062,-.006), .016,.046,.010,(0,0,s*24)) for s in (-1,1)], '#f08ca4')], .4)
# ── máy bán hàng có mặt mũi
GIA = [15, 20, 25, 35, 45]; CX = [-.50, -.25, 0, .25, .50]
@P('may')
def f():      # gốc giữa đáy, mặt quay +z (mặt trước z .31). khe miệng ở (0,.965,.35), khay ở (0,.20,.33), nút món ở (CX,.365,.36)
    cop = lambda Q, n: mix(mix('#3f90a4', '#7cc8cc', ss(n[:,1]*.5+n[:,2]*.5-n[:,0]*.25, -.5, .8)), '#fff2dc', ss(-np.abs(Q[:,1]-.845), -.022, -.018))
    B_ = [(box((0,.80,0), .72,.70,.30,.09), cop), (box((0,1.175,.292), .635,.292,.022,.020), bong('#fff0dc','#fffaf0')), (box((0,.605,.300), .665,.205,.026,.018), '#f6c05c'), (box((0,.625,.312), .635,.170,.018,.004), '#a8d4d8'), (box((0,.462,.365), .645,.014,.050,.006), KEM)]
    B_ += [([box((x,.625,.345), .005,.165,.030,.002) for x in (-.375,-.125,.125,.375)], KEM), ([box((x,.446,.417), .072,.034,.006,.004) for x in CX], KEM), ([cyl((x,.345,.300),(x,.345,.335),.050,n=18) for x in CX], '#fff2dc'), ([cyl((x,.345,.300),(x,.345,.348),.037,n=16) for x in CX], '#c88c80')]
    B_ += [(box((0,.195,.300), .335,.092,.018,.012), '#f6c05c'), (box((0,.195,.306), .300,.070,.016,.004), '#5a4c64')]
    B_ += [([ell((s*.42,.075,.07), .17,.085,.22) for s in (-1,1)], bong('#e0784c','#f8b078')), ([tube([(s*.71,.86,.05),(s*.87,.78,.10),(s*.88,.62,.16),(s*.76,.56,.20)], .030) for s in (-1,1)], '#3f90a4'), ([ell((s*.745,.56,.215), .062,.054,.055) for s in (-1,1)], KEM)]
    # mái hiên nhỏ như vành mũ, nơ to trên đầu, bảng giá tiền bên miệng
    for k in range(11): x = -.70+.14*k; B_.append(([box((x,1.505,.36), .070,.012,.175,.006,(17,0,0)), ell((x,1.450,.525), .069,.040,.016)], (SAN, KEM)[k % 2]))
    B_ += [(box((0,1.53,-.04), .70,.045,.27,.03), SAN), ([ell((s*.17,1.67,.0), .17,.115,.080,(0,0,s*18)) for s in (-1,1)], bong('#f2a83c','#ffe08c')), (ell((0,1.65,.03), .062,.066,.066), '#ffd05c')]
    B_ += [([box((-.45,.968,.318), .135,.082,.014,.010)], '#3f7c94'), ([box((-.45,.968,.324), .118,.066,.013,.006)], '#dff4e4'), ([ell((s*.245,1.235,.312), .140,.158,.020) for s in (-1,1)], '#3f90a4'), ([ell((s*.245,1.235,.322), .122,.140,.026) for s in (-1,1)], '#fffdf8')]
    than = fuse('than', [nhe('than', B_, .42)]+[chu(f'g{i}', str(g), .070, .0, (CX[i],.424,.4250), '#d8503c') for i, g in enumerate(GIA)]); O = [than]
    t = totien('t', .92); t.data.transform(Matrix.Translation(Vector(B((.455,.968,.323))))); t.data.update(); O[0] = fuse('than', [than, t])
    O.append(nhe('con', [([ell((s*.232,1.225,.345), .058,.072,.012) for s in (-1,1)], '#2f2836'), ([ell((s*.232-.020,1.252,.3565), .021,.025,.004) for s in (-1,1)]+[ell((s*.232+.022,1.198,.3560), .010,.012,.004) for s in (-1,1)], '#ffffff')], .5, (0,1.225,.345)))
    O.append(nhe('nham', [([ell((s*.245,1.235,.326), .124,.142,.027) for s in (-1,1)], '#8cd0d0'), ([tube([(s*.245-.085,1.235,.357),(s*.245-.045,1.200,.360),(s*.245,1.190,.361),(s*.245+.045,1.200,.360),(s*.245+.085,1.235,.357)], .010) for s in (-1,1)], '#2f5c70')], .5, (0,1.235,.33)))
    O.append(nhe('mayvui', [([tube([(s*.36,1.395,.322),(s*.26,1.430,.326),(s*.15,1.415,.322)], .016) for s in (-1,1)], '#d8604c')], .34, (0,1.41,.32))); O.append(nhe('maycau', [([tube([(s*.38,1.445,.340),(s*.25,1.385,.350),(s*.10,1.325,.346)], .021) for s in (-1,1)], '#c84c3c')], .5, (0,1.39,.34)))
    O.append(nhe('ma', [([ell((s*.525,1.115,.316), .068,.046,.012) for s in (-1,1)], '#f6a4b0')], .6, (0,1.115,.316)))
    O.append(nhe('khe', [(box((0,.965,.322), .185,.052,.028,.030), bong('#e0604c','#f8a08c')), (box((0,.965,.3375), .150,.0135,.016,.004), '#4a2c3c')], .5, (0,.965,.322)))
    O.append(nhe('ha', [(ell((0,.955,.322), .190,.118,.034), bong('#e0604c','#f8a08c')), (ell((0,.955,.338), .155,.088,.026), '#6a3044'), (ell((0,.905,.352), .090,.040,.020), '#f28c9c'), (box((0,1.020,.352), .085,.016,.010,.005), KEM)], .5, (0,.955,.322)))
    O.append(nhe('cua', [(box((0,.195,.336), .290,.066,.009,.006), bong('#f0907c','#f8b4a0')), (cap((-.10,.165,.352),(.10,.165,.352),.010), KEM)], .6, (0,.262,.336)))
    for i, x in enumerate(CX): O.append(nhe(f'den{i+1}', [(box((x,.628,.327), .118,.160,.006,.004), '#ffe978'), (cyl((x,.345,.300),(x,.345,.356),.041,n=18), '#7ce07c'), ([cap((x+.060*math.sin(a),.345+.060*math.cos(a),.338),(x+.082*math.sin(a),.345+.082*math.cos(a),.338),.006) for a in np.linspace(0,6.283,9)[:-1]], '#ffe04c')], .34, (x,.345,.33)))
    O.append(fuse('h1', [nhe('h', [(p, c) for p, c in [(cap((-.50,.478,.375),(-.50,.62,.375),.0075), KEM), (cap((-.545,.478,.370),(-.555,.60,.368),.006), KEM), (cap((-.455,.478,.370),(-.445,.60,.368),.006), KEM)]], .5), dia_('d1', -.50, .69, .378, .92, '#f0708c'), dia_('d2', -.562, .625, .362, .66, '#f2a83c'), dia_('d3', -.438, .625, .362, .66, '#5ab0b8')]))
    O.append(nhe('h2', nuoc_(-.25,.478,.375,1.25), .5)); O.append(nhe('h3', kem_(0,.480,.375,1.18), .4)); O.append(nhe('h4', odong_(.25,.500,.375,1.12), .45)); O.append(nhe('h5', bong_(.50,.480,.378,1.18), .45))
    for s in ('0','5','10','15','20','25','30','35'): O.append(chu(f'so{s}', s, .125, .0, (-.45,.924,.3405), '#2f7c5c'))
    c = nhe('mui', [(cyl((0,0,-.010),(0,0,.008),.056,n=26), bong('#e8a030','#ffd868')), (ring((0,0,.009),.046,.009,axis='z',n=26), bong('#f0b040','#ffe89c')), ([cyl((sx*.015,sy*.015,.008),(sx*.015,sy*.015,.0105),.0075,n=8) for sx in (-1,1) for sy in (-1,1)], '#8e5c3c')], .4); c.data.transform(Matrix.Translation(Vector(B((0,1.105,.336))))); c.data.update(); set_pivot(c, (0,1.105,.336)); O.append(c)
    return O
@P('o')
def f():      # cái ô to đùng: 'dong' còn cụp, 'mo' bung ra; gốc ở tay cầm
    can = [(cap((0,.0,0),(0,1.12,0),.016), KEM), (tube([(0,.02,0),(0,-.10,0),(.03,-.15,0),(.08,-.15,0),(.10,-.10,0)], .021), '#e8a03c'), (cap((0,1.10,0),(0,1.24,0),.020,.006), '#e8a03c')]
    dg = nhe('dong', can+[(cyl((0,.40,0),(0,1.12,0),.115,.022,n=20), lambda Q, n: np.where((np.sin(np.arctan2(Q[:,0],Q[:,2])*4) > 0)[:,None], hexrgb(SAN), hexrgb('#fff2dc'))), (ring((0,.62,0),.090,.012,n=16), VANG)], .45)
    N_ = 8; R_ = .98
    def ham(dy): return lambda U, V: (lambda a, r, k: np.stack([r*np.sin(a), 1.12-.36*V**1.9-dy+k*V**2*.055, r*np.cos(a)], 1))(U*2*np.pi, V*R_*(1-.045*V*np.abs(np.sin(U*N_*np.pi))), np.abs(np.sin(U*N_*np.pi)))
    us = sorted({round((i+e)/N_, 5) % 1 for i in range(N_) for e in (-.004,.004,.25,.5,.75)}); vs = np.linspace(.0, 1, 8)
    mau = lambda a, b: lambda Q, n: np.where(((np.floor(np.arctan2(Q[:,0],Q[:,2])/(2*np.pi)*N_+N_*2) % 2) == 0)[:,None], hexrgb(a), hexrgb(b)); vien = lambda a, b: lambda Q, n: np.where((np.hypot(Q[:,0],Q[:,2]) > .90)[:,None], hexrgb('#ffc84a'), mau(a, b)(Q, n))
    mo = fuse('mo', [grid('tr', ham(0), us, vs, vien('#f0826c','#fff6e6'), jitter=.008), grid('du', ham(.012), us, vs, mau('#f6a898','#fff2dc'), jitter=.008, flip=True), nhe('c', can+[([tube([(0,.78,0),(R_*.55*math.sin(a),1.00,R_*.55*math.cos(a))], .006) for a in np.linspace(0,6.283,9)[:-1]], KEM)], .32)])
    set_pivot(mo, (0,.6,0)); return [dg, mo]
@P('xe')
def f():      # xe ba bánh giao hàng của Đậu, đầu xe quay −x; gốc giữa đáy, Đậu đứng ở (.27, .17, 0). 'xe' thân, 'b1' 'b2' bánh, 'la' đống lá, 'oxe' cái ô cụp
    than = nhe('t', [(box((-.36,.36,0), .30,.17,.25,.03), bong('#e8a83c','#ffd880')), (box((-.36,.545,0), .315,.018,.265,.012), KEM), (box((.31,.145,0), .35,.024,.17,.016), '#5aa4b8'), (cap((-.04,.15,0),(-.02,.70,0),.018), '#5c6d86'), (cap((-.02,.70,-.17),(-.02,.70,.17),.016), '#5c6d86'), ([cap((-.02,.70,s*.13),(-.02,.70,s*.19),.024) for s in (-1,1)], SAN), (ell((-.68,.33,0), .035,.05,.05), '#ffeaa0'), (ell((-.665,.33,0), .035,.062,.062), KEM), ([cap((.70,.15,0),(.68,.20,0),.045)], SAN), ([box((-.36,.17,0), .33,.03,.20,.01)], '#4a88a6')], .38)
    than = fuse('xe', [than, chu('c1', 'Đậu', .125, .008, (-.36,.375,.251), '#c84c3c'), chu('c2', 'Giao Hàng', .072, .006, (-.36,.275,.251), '#3c80a6', w_max=.50)])
    banh = lambda x, y, r, zs: [([ring((x,y,z), r*.84, r*.18, axis='z', n=18) for z in zs], '#4c4658'), ([cyl((x,y,z-.016),(x,y,z+.016),r*.72,n=16) for z in zs], '#fff2dc'), ([ell((x,y,z+.018), r*.22,r*.22,.012) for z in zs], SAN), ([box((x,y,z+.018), r*.68,.009,.004,.002,(0,0,a)) for z in zs for a in (0,60,120)], '#8cc8d0')]
    b1 = nhe('b1', banh(-.42,.13,.13,(-.28,.28)), .36, (-.42,.13,0)); b2 = nhe('b2', banh(.60,.13,.13,(-.0,)), .36, (.60,.13,0))
    la = cumla('la', [((-.36,.55,0),(.29,.20,.23)), ((-.46,.62,.03),(.17,.15,.16)), ((-.25,.60,-.02),(.15,.13,.15))], 16, .19, .28, (-.36,.54,0), .5, 90, ('#5a9c4c','#a8cc54'))
    ox = nhe('oxe', [(cyl((-.30,.50,0),(-.52,1.22,0),.105,.022,n=18), lambda Q, n: np.where((np.sin(np.arctan2(Q[:,0]+.30+(Q[:,1]-.5)*.305,Q[:,2])*4) > 0)[:,None], hexrgb(SAN), hexrgb('#fff2dc'))), (cap((-.52,1.22,0),(-.555,1.33,0),.016,.006), '#e8a03c'), (ring((-.362,.70,0),.092,.013,n=14), VANG)], .45, (-.32,.55,0))
    return [than, b1, b2, la, ox]
@P('hang')
def f():      # hàng trong tiệm của Bé Dẻo, tọa độ khu a: h1 lọ kẹo, h2 nơ, h3 bóng bay, h4 đồ chơi. Mặt quầy y .385, z -1.55; kệ sau y .97 và .60, z -2.72
    Y, Z = .385, -1.55; O = []
    lo = lambda x, y, z, c: [(lathe([(0,0),(.075,0),(.085,.02),(.085,.13),(.060,.155),(.060,.170),(0,.170)], (x,y,z), n=16), lambda Q, n: mix('#c4e4ec','#f4fcff', ss(n[:,0]*-.4+n[:,2]*.6, -.4, .8))), ([ball((x+.055*math.cos(a+j),y+.03+.040*j,z+.055*math.sin(a+j)+.022),.027) for j in range(3) for a in (.6,1.7,2.6)], c), (cyl((x,y+.168,z),(x,y+.200,z),.068,n=14), SAN)]
    p = []; [p.extend(lo(x, Y, Z, c)) for x, c in ((.62,'#f0708c'),(.84,'#f2b84c'))]; O.append(fuse('h1', [nhe('a', p, .32)]+[dia_(f'd{i}', 1.02+.075*i, Y+.20+.03*(i % 2), Z+.02, .75, c) for i, c in enumerate(('#f0708c','#5ab0b8','#f2a83c'))]+[nhe('b', [([cap((1.02+.075*i,Y,Z+.02),(1.02+.075*i,Y+.17,Z+.02),.006) for i in range(3)], KEM)], .4)]))
    no = lambda x, y, z, c, s=1: [([ell((x+q*.045*s,y,z), .044*s,.031*s,.020*s,(0,0,q*16)) for q in (-1,1)], c), (ball((x,y,z+.008),.017*s), KEM)]
    p = []; [p.extend(no(x, y, z, c, s)) for x, y, z, c, s in ((1.40,Y+.045,Z+.04,'#f29eb6',1.15),(1.58,Y+.045,Z+.02,'#6cb4c0',1.15),(1.49,Y+.105,Z+.0,'#f2b84c',1.05),(.80,1.03,-2.66,'#f29eb6',1.2),(1.02,1.03,-2.66,'#8cc45c',1.2),(1.24,1.03,-2.66,'#f0826c',1.2),(1.44,1.03,-2.66,'#6cb4c0',1.2))]; O.append(nhe('h2', p, .3))
    p = []
    for x, y, z, c in ((1.92,1.42,-1.62,'#f0826c'),(2.08,1.62,-1.70,'#ffc84a'),(1.80,1.66,-1.78,'#6cb4d8'),(1.96,1.84,-1.82,'#f29eb6')): p += [(ell((x,y,z),.115,.135,.11), bong(c, '#fff2dc')), (tube([(x,y-.135,z),(1.90,.85,-1.62),(1.88,.42,-1.60)],.0045), KEM)]
    O.append(nhe('h3', p, .38)); p = []
    for x, c in ((.74,'#6cb4c0'),(1.00,'#f2b84c'),(1.30,'#f0826c')): p += [(cyl((x,.60,-2.66),(x,.70,-2.66),.062,.070,n=14), c), ([ball((x,.745,-2.66),.045)], KEM)]
    p += [([box((1.52,.655,-2.66),.055,.055,.055,.008)], '#8cc45c'), ([ell((.62,.665,-2.66),.05,.065,.05), ball((.62,.76,-2.65),.045), ball((.585,.80,-2.65),.018), ball((.655,.80,-2.65),.018)], '#c8946c')]; O.append(nhe('h4', p, .32)); return O
@P('vongtay')
def f():      # hai tay Dẻo dài ngoằng quấn mấy vòng quanh thân cây rồi đan găng ở phía trước; gốc ở chân thân, vai Dẻo ở (.44,.46,-.20). Đặt xoay 180 độ
    O = []
    for s, y0, y1 in ((1,.47,.90), (-1,.44,.62)):
        T = (6 if s > 0 else 5)*math.pi; r_ = lambda y: .185+.045*max(0, (.75-y)); pts = [(.35,y0,-.20+s*.08), (.29,y0+.01,-.18+s*.12)]+[(lambda a, y, u: (r_(y)*(1+.25*max(0,.12-u)/.12)*math.cos(a), y, r_(y)*(1+.25*max(0,.12-u)/.12)*math.sin(a)))(-.35*s*0+s*(.35)+s*t*(T-math.pi/2-.35-.0)+(0), y0+(y1-y0)*t, t) for t in np.linspace(.0, 1, 34)]
        O.append(nhe('t', [(tube(pts, .021), bong('#2c2933','#5a5563'))], .26)); e = pts[-1]; O.append(nhe('g', [([ell((e[0],e[1],e[2]-.015),.056,.048,.036), ell((e[0]-.03*s,e[1]+.035,e[2]-.02),.018,.034,.018,(0,0,s*28)), ell((e[0]+.005,e[1]+.045,e[2]-.02),.017,.036,.018), ell((e[0]+.035*s,e[1]+.036,e[2]-.02),.017,.032,.018,(0,0,-s*24))], KEM)], .3))
    return fuse('vongtay', O)
@P('tandeo')
def f():      # bụi lá Dẻo đội khi làm cây, có tổ chim con ngồi chễm chệ; gốc ở khớp đầu
    k = cumla('k', [((0,.27,-.03),(.27,.15,.20)), ((-.20,.22,-.02),(.17,.12,.15)), ((.20,.22,-.02),(.17,.12,.15))], 18, .15, .10, None, .5, 120)
    t = nhe('t', [(ring((0,.415,.02),.085,.032,n=18), bong('#a8784c','#e8c088')), (ell((0,.405,.02),.08,.02,.08), '#c89a64'), ([ell((0,.475,.02),.062,.058,.058), ball((0,.535,.03),.042)], bong('#f2b84c','#ffe89c')), (cyl((0,.530,.070),(0,.526,.092),.012,.001,n=8), '#f0826c'), ([ball((s*.017,.545,.067),.0065) for s in (-1,1)], '#2f2836')], .36); return fuse('tandeo', [k, t])
@P('tay')
def f():      # bàn tay bé xíu màu tím nhạt có lông xù thò ra từ bên trái; gốc ở lòng bàn tay
    lon = lambda Q, n: mix('#a48cd8', '#e4d8fa', ss(n[:,1]*.6+n[:,2]*.4+nz3(Q,40)*.35, -.5, .8))
    return sculpt('tay', [([ell((-.01,0,0),.082,.074,.058)]+[cap((.045,y,.01),(.105,y*1.35,.022),.027,.024) for y in (-.042,.002,.046)]+[cap((-.02,.055,.02),(.015,.115,.035),.028,.024), cap((-.05,0,0),(-.24,-.012,-.02),.040,.050), cap((-.24,-.012,-.02),(-.52,-.05,-.12),.050,.062), cap((-.52,-.05,-.12),(-.90,-.12,-.46),.062,.070)]+[ball((-.17-.085*i,.022*math.sin(i*2.3)-.010*i,.026*math.cos(i*1.7)-.014*i),.050) for i in range(4)], lon)], .010, tris_max=2000, clay_amp=.001)
# ═════ trang t6: xóm sáu nhà, hộp quà, nhãn dán trán, bao đất, bình tưới, cây non, nơ to, túi rỗng, vải quấn, tay Dẻo sáu nhà
def quay_(o, p, yaw):      # đặt cả khối vào chỗ p, xoay yaw độ quanh trục đứng
    o.data.transform(Matrix.Translation(Vector(B(p))) @ Matrix.Rotation(math.radians(yaw), 4, 'Z')); o.data.update(); return o
NU = [2.80, 1.70, .57, -.57, -1.70, -2.80]; NHA6 = [(u, -2.60+.105*u*u, -math.degrees(math.atan(.21*u))) for u in NU]; CUA = (.13, .60)      # tâm bậu cửa sổ trong nhà (x, y)
def cho6(i, x, y, z):      # điểm trong nhà thứ i (0..5) ra tọa độ xóm
    u, zz, a = NHA6[i]; a = math.radians(a); return (u+x*math.cos(a)+z*math.sin(a), y, zz-x*math.sin(a)+z*math.cos(a))
def nha_(i, tuong, mai, cua, cao):
    H = cao; X, Y = CUA; w, h = .225, .43; T = lambda Q, n: mix(mix(tuong, '#ffffff', np.array([.10]))[0], mix(tuong, '#ffffff', np.array([.42]))[0], ss(n[:,1]*.4+n[:,2]*.6+Q[:,1]*.25, -.3, .9))
    P_ = [([box((0,Y/2,0), .50,Y/2,.030,.004), box((0,(Y+h+H)/2,0), .50,(H-Y-h)/2,.030,.004), box(((X-w-.50)/2,Y+h/2,0), (X-w+.50)/2,h/2,.030,.004), box(((X+w+.50)/2,Y+h/2,0), (.50-X-w)/2,h/2,.030,.004), box((-.485,H/2,-.28), .018,H/2,.27,.004), box((.485,H/2,-.28), .018,H/2,.27,.004)], T),
      (box((0,H/2,-.545), .48,H/2,.012,.004), lambda Q, n: mix('#f6c890','#fde8bc', ss(Q[:,1], .4, 1.1))), (box((X,Y-.05,-.28), .34,.012,.25,.004), '#c89a70'),
      (extr([(-.50,0),(.50,0),(0,.40)], .055, (0,H-.004,-.026)), T), (cyl((0,H+.15,.02),(0,H+.15,.045),.075,n=18), KEM), (cyl((0,H+.15,.03),(0,H+.15,.052),.054,n=16), '#6cb4c8'),
      ([box((s*.30,H+.215,-.27), .355,.030,.37,.010,(0,0,-s*38.7)) for s in (-1,1)], bong(mai, mix(mai, '#ffffff', np.array([.35]))[0] if 0 else '#f8c8a8')), ([ell((s*(.10+.115*k),H+.375-.092*k,.10), .062,.045,.022,(0,0,-s*38.7)) for s in (-1,1) for k in range(5)], KEM),
      ([box((X,Y-.012,.050), .275,.020,.060,.006), box((X,Y+h+.012,.030), .262,.022,.025,.006)]+[box((X+s*(w+.014),Y+h/2,.030), .020,h/2,.022,.005) for s in (-1,1)], KEM),
      ([box((X+s*(w+.075),Y+h/2,.045), .052,h/2,.012,.005,(0,s*-16,0)) for s in ((1,) if X > 0 else (-1,))], cua), (box((-.315,.29,.028), .125,.29,.022,.010), KEM), (box((-.315,.28,.040), .098,.262,.022,.010), cua), (ball((-.250,.28,.068),.015), VANG), (box((-.315,.018,.10), .16,.018,.075,.006), '#e8d8c0')]
    P_ += [([ell((X-.18+.12*k,.115,.09), .070,.055,.055) for k in range(4)], bong('#4a9a54','#a8dc6c')), (box((X,.05,.09), .245,.050,.060,.008), '#d8a070'), ([ball((X-.20+.10*k,.155+.02*(k%2),.125),.024) for k in range(5)], (HONG, VANG, KEM, SAN, '#b49cdc', '#8cc8e0')[i])]
    o = fuse(f'n{i}', [nhe(f'n{i}', P_, .28), chu(f'so{i}', str(i+1), .15, .006, (-.315,.36,.0640), KEM)]); return quay_(o, (NHA6[i][0], 0, NHA6[i][1]), NHA6[i][2])
def khach_(i, loai):      # khách thò nửa người qua cửa sổ, hai tay vịn bậu; gốc của nút ở giữa bậu cửa
    mat = lambda y, d=.05, z=.118: [([ell((s*d,y,z), .026,.032,.014) for s in (-1,1)], '#2f2836'), ([ball((s*d-.008,y+.011,z+.012),.0085) for s in (-1,1)], '#ffffff'), ([ell((s*(d+.040),y-.040,z-.006), .020,.013,.008) for s in (-1,1)], '#f6a4b0')]
    c, c2, ao = loai[1]; k = loai[0]; L = [(ell((0,-.03,-.06), .125,.15,.095), ao), (ell((0,.175,-.02), .138,.128,.125), bong(c, c2)), ([ell((s*.125,.018,.085), .040,.032,.042) for s in (-1,1)], bong(c, c2)), ([cap((s*.12,.01,.06),(s*.13,-.03,-.05),.034) for s in (-1,1)], ao)]
    if k == 'meo': L += [([extr([(-.052,0),(.052,0),(s*.012,.095)], .018, (s*.085,.265,-.02), (0,0,-s*14)) for s in (-1,1)], c), (ell((0,.140,.104), .055,.036,.026), '#fff6e8'), (ell((0,.158,.128), .014,.010,.008), '#f07a8c'), ([cap((s*.05,.145,.118),(s*.14,.150+.018*j,.10),.0032) for s in (-1,1) for j in (-1,1)], KEM)]+mat(.195)
    if k == 'tho': L += [([ell((s*.058,.375,-.03), .034,.125,.024,(0,0,-s*9)) for s in (-1,1)], c), ([ell((s*.058,.375,-.010), .018,.092,.010,(0,0,-s*9)) for s in (-1,1)], HONG), (ell((0,.158,.112), .014,.010,.010), '#f07a8c'), ([box((s*.0095,.118,.112), .009,.016,.005,.003) for s in (-1,1)], '#ffffff')]+mat(.195)
    if k == 'heo': L += [([ell((s*.095,.290,-.0), .040,.050,.018,(18,0,-s*28)) for s in (-1,1)], '#f290a8'), (cyl((0,.158,.085),(0,.158,.142),.046,n=16), '#f290a8'), ([ell((s*.016,.158,.143), .008,.013,.004) for s in (-1,1)], '#b85c78')]+mat(.215, .055)
    if k == 'vit': L += [(ell((0,.150,.135), .060,.020,.050), '#f09040'), ([cap((.0,.29,-.02),(.02*j,.345,-.03),.011,.007) for j in (-1,0,1)], c)]+mat(.205)
    if k == 'gau': L += [([ball((s*.100,.285,-.03),.044) for s in (-1,1)], c), ([ball((s*.100,.287,-.005),.026) for s in (-1,1)], '#f0c8a0'), (ell((0,.142,.102), .056,.042,.034), '#f8e0c4'), (ell((0,.162,.134), .019,.014,.010), '#4a3440')]+mat(.200)
    if k == 'voi': L += [([ell((s*.170,.185,-.04), .080,.098,.018,(0,s*18,0)) for s in (-1,1)], c), ([ell((s*.172,.180,-.022), .056,.072,.012,(0,s*18,0)) for s in (-1,1)], HONG), (tube([(0,.155,.10),(0,.110,.150),(.02,.065,.165),(.06,.055,.175)], .032, .022), bong(c, c2))]+mat(.205, .060)
    o = nhe(f'k{i+1}', L, .33); quay_(o, cho6(i, CUA[0]+.04, CUA[1], -.02), NHA6[i][2]); set_pivot(o, cho6(i, CUA[0]+.04, CUA[1], -.02)); return o
@P('xom')
def f():      # sáu ngôi nhà nhỏ đứng vòng cung, số 1 bên phải tới số 6 bên trái; vũng nước, cầu nhảy trên đường; khách k1..k6. Gốc: giữa xóm, mặt đất
    N_ = [nha_(0,'#fbd8d0','#e0785c','#458a88',1.22), nha_(1,'#d8f0e0','#5aa0b4','#e0895c',1.32), nha_(2,'#fff0c4','#e89058','#3c80a6',1.20), nha_(3,'#d4e8f8','#e07c80','#458a88',1.34), nha_(4,'#f4dcf0','#5fae9c','#e0895c',1.22), nha_(5,'#fde0c0','#6494c4','#c86478',1.30)]
    g = nhe('d', [(ell((2.70,.012,-.06), .30,.010,.17), lambda Q, n: mix('#6cbcdc','#c8ecf6', ss(nz3(Q, 9), -.3, .5))), (ell((2.44,.011,.03), .17,.009,.11), '#8cd0e8'), (extr([(-.28,0),(.28,0),(-.28,.14)], .20, (.36,.012,-.10)), '#e2b886'), ([box((.53-.13*k,.040+.0325*k,-.10), .012,.010,.200,.002,(0,0,-14)) for k in range(4)], '#fff2dc')], .5)
    def vit_(x, z, k, c, c2): return [(ell((x,.075*k+.012,z), .085*k,.062*k,.060*k), bong(c, c2)), (ball((x-.060*k,.155*k+.012,z+.01), .046*k), bong(c, c2)), (ell((x-.112*k,.148*k+.012,z+.01), .026*k,.010*k,.018*k), '#f09040'), (cap((x+.07*k,.09*k+.012,z),(x+.11*k,.125*k+.012,z),.020*k,.006*k), c), ([ball((x-.075*k,.170*k+.012,z+.01+s*.036*k),.0085*k) for s in (-1,1)], '#2f2836')]
    vit = nhe('vit', vit_(1.40,-.42,1.25,'#fff0d8','#fffdf6')+[q for j in range(3) for q in vit_(1.62+.13*j,-.40+.04*(j%2),.62,'#f8cc50','#fff0a0')], .3, (1.55,.012,-.4))
    K_ = [khach_(i, l) for i, l in enumerate((('meo',('#f0a050','#ffd8a0','#6cb4c0')), ('tho',('#e8e0e4','#fffaf6','#f0826c')), ('heo',('#f4a8b8','#fcd4dc','#8cc45c')), ('vit',('#f8cc50','#fff0a0','#4a88a6')), ('gau',('#b88058','#dcb088','#f2b84c')), ('voi',('#8cb0d0','#c4dcf0','#f29eb6'))))]
    return [fuse('nha', N_+[g]), vit]+K_
DEN = lambda Q, n: mix('#2c2933', '#5a5563', ss(n[:,1]*.6+n[:,2]*.5, -.5, .9))
def gang_(p, y=1, s=1.0): x, yy, z = p; return ([ell((x,yy,z), .056*s,.050*s,.044*s)]+[ell((x+.030*j*s,yy+y*.050*s,z+.006), .016*s,.036*s,.017*s,(0,0,-j*y*14)) for j in (-1,0,1)]+[ell((x+.056*s,yy+y*.004,z+.014), .028*s,.016*s,.017*s,(0,0,y*30))], KEM)
@P('tay6')
def f():      # hai tay Dẻo dài ngoằng thò qua cửa sổ sáu nhà. 'tay' phần đứng yên, 'thang'/'xoan' khúc cổ tay thẳng/xoắn quẩy, 'voi' vòi: bàn tay chúc xuống có tay vặn đỏ, 'chau' chậu hứng. Gốc như xóm; Dẻo ở (0,0,-1.0)
    X, Y = CUA[0], CUA[1]; q = lambda i, x, y, z: cho6(i, X+x, Y+y, z)
    phai = [(.09,.47,-1.0), (.22,.60,-1.15), (.30,.72,-1.75)]+[q(2,-.21,.10,.10), q(2,-.12,.035,-.03), q(2,.08,.030,.095), q(2,.20,.045,-.02), q(2,.30,.12,.12)]+[q(1,-.30,.13,.14), q(1,-.17,.035,-.03), q(1,.05,.030,.095), q(1,.20,.045,-.02), q(1,.30,.13,.12)]+[q(0,-.32,.15,.16), q(0,-.18,.13,.14), q(0,-.08,.055,.10)]
    trai = [(-.09,.47,-1.0), (-.20,.62,-1.15), (-.24,.74,-1.75)]+[q(3,.31,.12,.12), q(3,.19,.045,-.02), q(3,.05,.030,.095), q(3,-.13,.035,-.03), q(3,-.22,.10,.12)]+[q(4,.34,.14,.14), q(4,.19,.045,-.02), q(4,.05,.030,.095), q(4,-.13,.035,-.03), q(4,-.21,.12,.12), q(4,-.34,.24,.20)]
    def tron(P_, m=3):      # làm trơn đường gấp khúc
        P_ = [np.array(p, float) for p in P_]; O = []
        for a in range(len(P_)-1):
            p0, p1, p2, p3 = P_[max(0,a-1)], P_[a], P_[a+1], P_[min(len(P_)-1,a+2)]
            for t in np.linspace(0, 1, m, endpoint=False): O.append(tuple(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)))
        return O+[tuple(P_[-1])]
    a, b = np.array(trai[-1]), np.array(q(5, .13, .37, .26)); d = b-a; L = np.linalg.norm(d); d /= L; e1 = np.cross(d, [0,1,0]); e1 /= np.linalg.norm(e1); e2 = np.cross(e1, d); g0 = q(0, -.05, .045, .10)
    T = nhe('tay', [(tube(tron(phai), .021), DEN), (tube(tron(trai), .021), DEN), gang_(g0, 1, .9)], .20)
    th = nhe('thang', [(tube([tuple(a), tuple(b)], .021), DEN)], .4); hx = [tuple(a+d*L*t+(e1*math.cos(t*31.4)+e2*math.sin(t*31.4))*.040*min(1,t*8,(1-t)*8)) for t in np.linspace(0, 1, 40)]; xo = nhe('xoan', [(tube(hx, .023), lambda Q, n: mix('#2c2933', '#7a7488', ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)))], .20)
    c = q(5, .02, .36, .27); y1 = c[1]; ve = nhe('voi', [(tube([tuple(b-np.array(c)*0), (c[0]+.05,y1+.035,c[2]), (c[0]+.008,y1+.015,c[2]), (c[0],y1-.05,c[2])], .022), DEN), gang_((c[0],y1-.10,c[2]), -1, 1.05), (cyl((c[0],y1+.02,c[2]),(c[0],y1+.085,c[2]),.014,n=10), '#d8d0c8')], .36)
    nu = nhe('num', [([cap((c[0]-.075,y1+.095,c[2]),(c[0]+.075,y1+.095,c[2]),.017), cap((c[0],y1+.095,c[2]-.075),(c[0],y1+.095,c[2]+.075),.017)]+[ball((c[0]+x*.08,y1+.095,c[2]+z*.08),.026) for x, z in ((1,0),(-1,0),(0,1),(0,-1))]+[ball((c[0],y1+.10,c[2]),.028)], bong('#d84c3c','#f8907c'))], .4, (c[0],y1+.095,c[2]))
    ch = nhe('chau', [(lathe([(0,0),(.075,0),(.105,.085),(.114,.088),(.114,.100),(.098,.100),(.080,.02),(0,.02)], (c[0],Y+.010,c[2]-.10), n=20), bong('#4a88a6','#a4d8ec')), (cyl((c[0],Y+.075,c[2]-.10),(c[0],Y+.085,c[2]-.10),.095,n=18), '#c4ecf8')], .5); return [T, th, xo, ve, nu, ch]
def hopq(p, w, h, d, c, no): x, y, z = p; return [(box((x,y+h/2,z), w/2,h/2,d/2,.010), bong(c, '#fff0dc')), ([box((x,y+h/2,z), .016,h/2+.003,d/2+.003,.003), box((x,y+h/2,z), w/2+.003,h/2+.003,.016,.003)], no), ([ell((x+s*.036,y+h+.020,z), .036,.022,.018,(0,0,s*20)) for s in (-1,1)]+[ball((x,y+h+.018,z+.004),.015)], no)]
@P('qua')
def f():      # bốn kiểu hộp quà nhỏ c1..c4 chồng cùng một chỗ, dùng từng cái; gốc giữa đáy
    return [nhe(f'c{i+1}', hopq((0,0,0), w, h, .18, c, n), .5) for i, (w, h, c, n) in enumerate(((.20,.17,'#f0907c','#fff2dc'), (.22,.15,'#6cb8c0','#ffd460'), (.18,.18,'#f2c050','#f07a94'), (.21,.16,'#a890d8','#fff2dc')))]
@P('hop')
def f():      # hộp quà cuối cùng, to và nặng: 'than' rỗng ruột, 'nap' nắp có nơ, 'chop' ba chóp vương miện thò qua khe nắp; gốc giữa đáy
    w, h, t = .205, .33, .012; c = bong('#f29eb6', '#ffe0e8'); than = [([box((0,.010,0), w,.010,w,.004), box((0,h/2,w-t), w,h/2,t,.004), box((0,h/2,-w+t), w,h/2,t,.004), box((w-t,h/2,0), t,h/2,w-.003,.004), box((-w+t,h/2,0), t,h/2,w-.003,.004)], c), ([box((0,h/2,w+.001), .026,h/2,.004,.002), box((w+.001,h/2,0), .004,h/2,.026,.002), box((-w-.001,h/2,0), .004,h/2,.026,.002)], '#4a9cb0')]
    nap = [(box((0,h+.030,0), w+.018,.030,w+.018,.008), bong('#f0849c', '#ffd0dc')), ([box((0,h+.031,0), .028,.031,w+.021,.003), box((0,h+.031,0), w+.021,.031,.028,.003)], '#4a9cb0'), ([ell((s*.075,h+.100,0), .072,.048,.034,(0,0,s*22)) for s in (-1,1)]+[ball((0,h+.085,.006),.030)], bong('#4a9cb0', '#a4dce4'))]
    return [nhe('than', than, .5), nhe('nap', nap, .5, (-w,h,0)), nhe('chop', [([cap((x,h-.012,w+.020),(x*1.12,h+.098,w+.036),.026,.008) for x in (-.105,-.037,.037,.105)], bong('#f2a83c','#ffe07c')), ([ball((x*1.12,h+.108,w+.037),.018) for x in (-.105,-.037,.037,.105)], '#e8604c'), (box((0,h-.018,w+.012), .135,.016,.014,.006), '#ffd05c')], .5)]
@P('nhan')
def f():      # nhãn "Hàng dễ vỡ" dán trán vua: giấy kem viền đỏ cam, hình cái ly nứt; gốc ở giữa nhãn
    p = nhe('n', [(box((0,0,0), .150,.078,.0035,.002), '#f0826c'), (box((0,0,.0014), .140,.068,.0035,.002), '#fff8e8'), (extr([(-.022,.032),(.022,.032),(.012,-.004),(-.012,-.004)], .0016, (-.108,.010,.0060)), '#5ab0c8'), ([cap((-.108,.006,.0060),(-.108,-.022,.0060),.0035), cap((-.124,-.024,.0060),(-.092,-.024,.0060),.0035)], '#5ab0c8'), (tube([(-.112,.042,.0085),(-.104,.030,.0085),(-.112,.022,.0085),(-.106,.012,.0085)], .0022), '#fff8e8')], .5)
    return fuse('nhan', [p, chu('a', 'Hàng', .062, .0, (.028,.018,.0056), '#d8503c'), chu('b', 'dễ vỡ', .062, .0, (.028,-.044,.0056), '#d8503c')])
@P('baodat')
def f():      # bao đất màu mở miệng, đất nâu tơi, một mầm lá và con giun đội mũ lá thò lên; gốc giữa đáy
    p = nhe('b', [(lathe([(0,0),(.17,0),(.205,.05),(.200,.24),(.165,.33),(.185,.385),(.200,.40),(.178,.405),(.158,.36),(0,.36)], n=22, kz=.78), bong('#d8b080','#f8e4bc')), ([ell((.06*math.cos(a),.37,.045*math.sin(a)), .085,.045,.065) for a in (.4,2.2,4.1)], bong('#6e4a3c','#a87858')), (box((0,.185,.158), .125,.088,.006,.004,(-3,0,0)), '#fff6e2'), (cap((-.06,.39,.02),(-.06,.46,.02),.006), '#6cb84c'), ([ell((-.06+s*.030,.475,.02), .032,.014,.012,(0,0,s*24)) for s in (-1,1)], '#8cd05c'), (tube([(.06,.38,.04),(.065,.44,.05),(.060,.485,.065)], .020), bong('#f08c98','#fcc4c8')), ([ball((.060+s*.010,.490,.083),.0055) for s in (-1,1)], '#2f2836'), (cyl((.060,.502,.062),(.060,.512,.062),.024,n=10), '#64b84a')], .5)
    return fuse('baodat', [p, chu('a', 'Đất màu', .072, .004, (0,.205,.166), '#458a58', w_max=.22), chu('g', '25 nghìn', .062, .004, (0,.125,.166), '#d8503c', w_max=.22)])
@P('binh')
def f():      # bình tưới xanh, vòi hoa sen, thẻ giá 30 nghìn; gốc giữa đáy
    p = nhe('b', [(lathe([(0,0),(.105,0),(.115,.015),(.098,.21),(.080,.225),(.070,.20),(0,.20)], n=22), bong('#3f90a4','#9cdce0')), (tube([(.09,.05,0),(.17,.12,0),(.225,.235,0)], .024, .016), '#3f90a4'), (cyl((.215,.225,0),(.250,.275,0),.022,.050,n=16), VANG), (tube([(-.09,.05,0),(-.19,.08,0),(-.20,.19,0),(-.085,.205,0)], .014), VANG), (tube([(-.06,.22,0),(0,.32,0),(.06,.22,0)], .013), VANG), (box((-.0,.105,.113), .070,.036,.004,.003), '#fff6e2')], .5); return fuse('binh', [p, chu('g', '30 nghìn', .040, .003, (0,.092,.119), '#d8503c', w_max=.125)])
@P('caynon')
def f():      # cây non trong chậu: 'cay' thân mảnh, tán tròn bé có hai mắt lá non; 'chau' chậu, 'the' thẻ giá. Gốc giữa đáy chậu
    v = cumla('t', [((0,.74,0),(.165,.145,.15)), ((-.11,.67,.03),(.10,.085,.095)), ((.11,.68,.02),(.10,.085,.095))], 12, .13, .06, None, .42, 210, ('#5cb850','#c4ec74')); th = nhe('th', [(tube([(0,.17,0),(.012,.36,0),(-.006,.62,0)], .020, .013), bong('#8e6450','#c89c78')), (cap((.004,.44,0),(.085,.53,.03),.008,.005), '#9c7058'), (ell((0,.175,0), .105,.030,.105), '#7a5242')], .45)
    ch = nhe('chau', [(lathe([(0,0),(.090,0),(.130,.155),(.142,.158),(.142,.195),(.120,.195),(.112,.165),(0,.160)], n=22), bong('#e88860','#f8c4a0'))], .5); t = fuse('the', [nhe('p', [(box((0,.095,.128), .098,.040,.005,.004), '#fff6e2'), (box((0,.095,.126), .106,.048,.004,.004), '#4a9cb0')], .5), chu('g', '50 nghìn', .052, .003, (0,.079,.136), '#d8503c', w_max=.175)]); return [fuse('cay', [v, th], (0,.16,0)), ch, t]
@P('nolon')
def f():      # nơ hồng to buộc quanh thân cây bàng, bán kính thân .17; gốc ở tâm thân, mặt nơ quay +z
    return nhe('nolon', [(cyl((0,-.035,0),(0,.035,0),.182,.176,n=22), '#e8708c'), ([ell((s*.165,.03,.205), .155,.100,.055,(0,0,s*17)) for s in (-1,1)], bong('#e8708c','#fcc4d0')), ([ell((s*.150,.03,.250), .080,.045,.020,(0,0,s*17)) for s in (-1,1)], '#d85878'), (ball((0,.015,.225),.062), bong('#d8506c','#f8a4b4')), ([ell((s*.095,-.165,.195), .046,.135,.022,(0,0,s*24)) for s in (-1,1)], bong('#e8708c','#f8b4c4'))], .5)
@P('tuirong')
def f():      # hai cái túi lộn trái, vải lót chấm bi chìa ra hai bên hông vua; gốc ở giữa bụng
    return nhe('tuirong', [([ell((s*.105,-.045,.045), .040,.058,.016,(0,0,s*32)) for s in (-1,1)], '#fff6e8'), ([ell((s*.085,-.008,.050), .034,.010,.018,(0,0,s*20)) for s in (-1,1)], '#f0c878'), ([ball((s*(.105+dx),-.045+dy,.060),.0065) for s in (-1,1) for dx, dy in ((0,.012),(.016,-.020),(-.014,-.022))], SAN)], .5)
@P('buom')
def f():      # con bướm đêm ngái ngủ bay ra từ túi rỗng: 'than', hai cánh 'c1' 'c2'; gốc ở thân
    return [nhe('than', [(cap((0,-.022,0),(0,.020,0),.010), '#a08c9c'), (ball((0,.030,0),.013), '#c8b4c0'), ([ball((s*.006,.032,.011),.004) for s in (-1,1)], '#2f2836')], .5)]+[nhe(f'c{j+1}', [([ell((s*.038,.014,0), .034,.026,.004,(0,0,s*24)), ell((s*.028,-.018,0), .024,.020,.004,(0,0,-s*20))], bong('#e0c8d8','#fff0f4')), (ball((s*.042,.018,.004),.008), '#f0a884')], .5, (0,0,0)) for j, s in enumerate((-1,1))]
@P('quanvai')
def f():      # bốn vòng vải sặc sỡ quấn quanh bác Tanaka, b1 dưới tới b4 trên, và hai dải vải kéo 'd1' trái, 'd2' phải; gốc giữa chân bác
    O = []
    for i, (y, c, c2, r) in enumerate(((.34,'#6cb4c0','#c4ecec',.225), (.47,'#f2b84c','#ffeab0',.235), (.60,'#e8708c','#fcc8d4',.235), (.73,'#8cc45c','#dcf0b0',.215))): O.append(nhe(f'b{i+1}', [([lathe([(r*.86,-.075),(r,-.060),(r*1.03,0),(r,.060),(r*.86,.075)], (0,y,0), (6 if i % 2 else -5,0,7 if i % 2 else -8), n=22, kz=.88)], stripes(c, c2, 60, 1, .5, .1))], .5, (0,y,0)))
    for j, (s, y, c, c2) in enumerate(((-1,.47,'#f2b84c','#ffeab0'), (1,.60,'#e8708c','#fcc8d4'))):
        ham = lambda U, V, s=s, y=y: np.stack([s*(.19+V*1.02), y-.03+np.sin(V*9)*.035-V*.05+(U-.5)*.115, .10+np.sin(V*6+1)*.035], 1); O.append(fuse(f'd{j+1}', [grid(f'g{q}', ham, 4, 15, stripes(c, c2, 60, 1, .5, .1), wrap=False, jitter=0, flip=bool(q)) for q in (0,1)], (s*.19,y,.10)))
    return O
@P('dayphoi')
def f():      # hai tay Bé Dẻo giăng ngang làm dây phơi, tám cái kẹp gỗ; gốc ở giữa hai vai
    q = lambda s, t: (s*(.045+.985*t), .02+.17*t-.10*math.sin(math.pi*t), .0+.03*math.sin(math.pi*t)); L = [([tube([q(s, t) for t in np.linspace(0, 1, 11)], .017) for s in (-1,1)], DEN)]+[gang_(tuple(np.array(q(s, 1.0))+np.array([s*.03,.03,.01])), 1, .85) for s in (-1,1)]
    L.append(([box((s*(.265+.200*j), .02+.17*((.22+.200*j)/.985)-.10*math.sin(math.pi*(.22+.200*j)/.985)+.004, .038), .011,.030,.012,.003) for s in (-1,1) for j in range(4)], '#f0b060')); return nhe('dayphoi', L, .36)
@P('vet')
def f():      # một chấm sáng trên đường xe chạy: đĩa vàng dẹt có mũi tên sang trái
    return nhe('vet', [(cyl((0,0,0),(0,.012,0),.062,n=16), '#ffd85a'), (extr([(-.036,0),(.012,.034),(.012,-.034)], .006, (0,.014,0), (-90,0,0)), KEM)], .5)
P.run()
