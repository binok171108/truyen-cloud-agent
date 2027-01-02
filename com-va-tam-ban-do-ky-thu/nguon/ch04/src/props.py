# Đồ của chương 4: ba xe đua khác, dốc gỗ, xe đồ chơi, đèn xuất phát, khán giả, cờ, vòng hoa, mũ, bóng tiếp đất
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch04/src/_raw/props')
KEM, CAM, VANG, LAM, NGOC, HONG, MUC = '#fffaf0', '#f0826c', '#ffc84a', '#4a88a6', '#458a88', '#f29eb6', '#4c4658'
BONG = lambda a, b: (lambda P_, n: mix(a, b, ss(n[:,1]*.8+n[:,2]*.25, -.2, .95)))
E = lambda q, f=1: [(q*x, y, z) for x, y, z in f]
def nhe(name, parts, res=.42, pivot=None, ao=.0, jit=.02):      # khối nặn nhẹ: giữ nguyên lưới của từng khối, không gộp lại (đám đông, đồ nhỏ)
    import claylib as C
    obs = []
    for prims, col in parts:
        C.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        C.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=ao, jitter=jit)
        for f in me.polygons: f.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(40)); vmat(ob, name); obs.append(ob)
    return fuse(name, obs, pivot)
def bongden(rx, rz, y=.010, name='glass_bong'):      # bóng tiếp đất: đĩa mềm, tên glass nên trong suốt
    vs = [(0, y, 0)]; fs = []; n = 28
    for r in (.72, 1.0):
        for k in range(n): a = 2*math.pi*k/n; vs.append((rx*r*math.cos(a), y-(.004 if r == 1 else 0), rz*r*math.sin(a)))
    fs = [(0, 1+(k+1)%n, 1+k) for k in range(n)]
    me = bpy.data.meshes.new(name); me.from_pydata([B(v) for v in vs[:1+n]], [], fs); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, '#2a2440', ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name); return ob
# ───────── ba bạn đua: thỏ xe lam, gấu xe vàng, vịt xe bạc hà
def tai_xe(kieu, ao_, mu):
    y, z = .30, -.06; dau = {'tho': '#fff4ea', 'gau': '#c89468', 'vit': '#ffe08a'}[kieu]; c = (0, y+.36, z+.02)
    parts = [([ell((0,y+.10,z), .125,.15,.10)], ao_), ([ell(c, .150,.135,.135)], BONG(dau, '#fff8ea'))]
    parts += [([cap((s*.11,y+.16,z+.02), (s*.12,y+.06,z+.19), .038, .034)], ao_) for s in (-1,1)] + [([ball((s*.12,y+.06,z+.21), .042)], dau) for s in (-1,1)]
    parts += [([ell((0,y+.415,z-.005), .166,.112,.150)], BONG(mu, '#fff4dc')), ([ring((0,y+.40,z), .160,.012,'y')], KEM)]
    if kieu == 'tho': parts += [([ell((s*.075,y+.60,z-.01), .034,.115,.022,(0,0,-s*10))], '#fff4ea') for s in (-1,1)] + [([ell((s*.077,y+.60,z+.010), .017,.080,.012,(0,0,-s*10))], HONG) for s in (-1,1)]
    if kieu == 'gau': parts += [([ell((s*.125,y+.50,z), .046,.046,.026)], '#b07e58') for s in (-1,1)] + [([ell((0,y+.315,z+.135), .060,.045,.040)], '#f4dcb8')]
    if kieu == 'vit': parts += [([ell((0,y+.325,z+.150), .060,.022,.055)], '#f29a4c')]
    return parts
def mat_xe(kieu):
    y, z = .30, -.06; d = .158 if kieu != 'gau' else .170
    m = [([ell((s*.055,y+.352,z+.142), .017,.023,.010) for s in (-1,1)], '#2f2836'), ([ell((s*.050,y+.361,z+.152), .006,.007,.004) for s in (-1,1)], '#ffffff'), ([ell((s*.095,y+.318,z+.122), .022,.014,.008) for s in (-1,1)], '#f29ab4')]
    if kieu != 'vit': m += [([ell((0,y+.327,z+d), .015,.010,.009)], '#8a4a58'), ([cap((s*.004,y+.300,z+d-.006), (s*.026,y+.306,z+d-.012), .005) for s in (-1,1)], '#8a4a58')]
    return m
def xe(than, than2, kieu, ao_, mu, so):
    lung = [cap((s*.235,.21,-.42), (s*.235,.21,.18), .080, .080) for s in (-1,1)]; mui = [ell((0,.20,.38), .215,.115,.26), ell((0,.175,.56), .120,.070,.09)]; duoi = [ell((0,.24,-.50), .245,.140,.150), box((0,.23,-.12), .19,.085,.02,.015)]
    b = sculpt('than', [(lung+mui+duoi, BONG(than, than2)), ([box((0,.11,-.08), .25,.030,.46,.02)], '#5a6a80'), ([ell((0,.312,.38), .060,.020,.17)], KEM), ([ell((s*.135,.235,.545), .038,.038,.026) for s in (-1,1)], '#ffeaa0'),
        ([cap((s*.16,.33,-.54), (s*.17,.47,-.58), .016) for s in (-1,1)]+[box((0,.49,-.59), .26,.014,.075,.012,(9,0,0))], KEM), ([ell((0,.40,-.50), .085,.10,.10)], ao_), ([ell((s*.335,.225,-.02), .010,.082,.082) for s in (-1,1)], KEM)], .0135, tris_max=2300, clay_amp=.0008)
    lai = sculpt('lai', tai_xe(kieu, ao_, mu), .0125, tris_max=1900, clay_amp=.0004, ao=.25); mat = nhe('lai2', mat_xe(kieu), res=.34)
    lai = fuse('lai', [lai, mat], pivot=(0,.30,-.06)); out = [b, lai]
    num = nhe('so', [([extr([(x*1.0, y+.225) for x, y in star(.055,.025, so)], .008, (s*.347, 0, -.02), (0, s*90, 0)) for s in (-1,1)], than)], res=.4); out[0] = fuse('than', [b, num])
    for i, (x, z) in enumerate([(-.30,.34),(.30,.34),(-.30,-.40),(.30,-.40)]):
        s = 1 if x > 0 else -1
        out.append(nhe(f'b{i+1}', [([cyl((x-.050,.115,z),(x+.050,.115,z),.113,n=40)], '#5a5266'), ([cyl((x+s*.046,.115,z),(x+s*.056,.115,z),.064,n=28)], KEM), ([box((x+s*.058,.115,z),.006,.012,.056,.003), box((x+s*.058,.115,z),.006,.056,.012,.003)], than)], res=.5, pivot=(x,.115,z)))
    return out + [bongden(.44, .74)]
@P('xe1', size=420)
def f(): return xe('#4a88b8', '#8cc4e4', 'tho', '#f29eb6', '#4a88b8', 5)
@P('xe2', size=420)
def f(): return xe('#f0b040', '#ffdc84', 'gau', '#5aa088', '#f0b040', 4)
@P('xe3', size=420)
def f(): return xe('#4a9c86', '#94d8be', 'vit', '#8a7ac8', '#4a9c86', 6)
@P('bong')
def f(): return [bongden(.42, .76)]
# ───────── dốc gỗ: gốc ở chân dốc, dốc lên về phía -x; nút van (tấm gỗ, bản lề ở chân), ke (khối kê), chot (thanh chắn), nền chạm đất
def doc(H, L, mau):
    van = [([box((-L/2,.018,0), L/2,.018,.19,.010)], wood('#e8bc88', '#c49464', 40, axis=0)), ([box((-L/2,.050,s*.178), L/2,.020,.014,.008) for s in (-1,1)], mau), ([box((-L*.06-.17*k,.0372,0), .010,.0025,.10,.002) for k in range(int(L/.17))], '#fff2d8')]
    v = nhe('van', van, res=.6, pivot=(0,0,0)); a = math.asin(H/L); xk = -(L-.10)*math.cos(a); hk = (L-.10)*math.sin(a)-.012
    n = max(1, round(hk/.16)); ke = nhe('ke', [([box((xk+.02*(k%2),hk*(k+.5)/n,0), .11-.008*k,hk/n/2*.96,.16,.012)], (mau, '#fff2dc')[k % 2]) for k in range(n)], res=.6, pivot=(xk,0,0))
    c = nhe('chot', [([cap((0,.0,-.16),(0,.0,.16),.016)], '#8e6656'), ([box((0,.060,0), .012,.055,.15,.008)], '#fff2dc'), ([box((.013,.060,0), .003,.020,.15,.002)], mau)], res=.6, pivot=(0,0,0))
    return [v, ke, c]
@P('doccao')
def f(): return doc(.62, 1.25, '#e8705c')
@P('docthap')
def f(): return doc(.28, 1.25, '#5a94c4')
def choi(c0, c1):      # xe đồ chơi gỗ dài .32 m, đầu về +z
    than = sculpt('than', [([box((0,.075,0), .072,.030,.150,.026)], BONG(c0, c1)), ([ell((0,.110,-.020), .058,.052,.080)], BONG(c0, c1)), ([ell((0,.118,.030), .048,.030,.045)], '#d2ecf4'), ([ell((s*.042,.080,.146), .015,.015,.010) for s in (-1,1)], '#ffeaa0'), ([cyl((0,.150,-.03),(0,.162,-.03), .016)], KEM)], .0062, tris_max=1100, clay_amp=.0003)
    o = [than]
    for i, (x, z) in enumerate([(-.080,.090),(.080,.090),(-.080,-.090),(.080,-.090)]):
        s = 1 if x > 0 else -1; o.append(nhe(f'b{i+1}', [([cyl((x-.016,.040,z),(x+.016,.040,z),.040,n=36)], '#8e6656'), ([box((x+s*.017,.040,z),.003,.006,.026,.002), box((x+s*.017,.040,z),.003,.026,.006,.002)], KEM)], res=.5, pivot=(x,.040,z)))
    return o + [bongden(.115, .20, .006)]
@P('xedo')
def f(): return choi('#e2503e', '#ff9a86')
@P('xexanh')
def f(): return choi('#3f7fbe', '#8cc4f0')
@P('coxe')
def f():      # hai cờ cắm mốc: nút do, xanh; gốc ở chân
    return [nhe(n, [([cyl((x,0,0),(x,.020,0),.055,n=16)], '#e2b886'), ([cap((x,.01,0),(x,.34,0),.009)], '#c49464'), ([extr([(x+.004,.215),(x+.175,.275),(x+.004,.335)], .010)], c)], res=.6, pivot=(x,0,0)) for n, x, c in (('do', -.2, '#e8604c'), ('xanh', .2, '#4a88c4'))]
# ───────── đèn xuất phát: cột, bảng ba đèn quay về +z; nút do, vang, xanh
@P('denxp', size=420)
def f():
    cot = nhe('cot', [([cyl((0,0,0),(0,.07,0),.20,.17), cap((0,.05,0),(0,1.55,0),.042)], '#5c7d9c'), ([cyl((0,.35+.36*k,0),(0,.53+.36*k,0),.046,n=16) for k in range(3)], KEM), ([box((0,1.80,0), .66,.225,.070,.060)], '#40627c'), ([box((0,1.80,.004), .61,.180,.072,.045)], '#5c86a4'), ([box((0,2.045,.03), .70,.022,.13,.018)], CAM)] + [([ring((x,1.80,.078), .150,.020,'z',n=22)], KEM) for x in (-.40,0,.40)], res=.42)
    def den(n, x, c0, c1): return nhe(n, [([ell((x,1.80,.066), .132,.132,.045)], lambda P_, q: mix(c0, c1, ss(-np.hypot(P_[:,0]-x+.03, P_[:,1]-1.84), -.15, -.01)*.7))], res=.8, pivot=(x,1.80,.066))
    return [cot, den('do', -.40, '#c4584c', '#f09484'), den('vang', 0, '#d0a23c', '#f4d488'), den('xanh', .40, '#4c9468', '#90d0a0')]
# ───────── khán giả: một hàng tám bạn thú, hai nút le, chan để nhún so le. Gốc ở giữa hàng, ngang mặt ghế
def ban(x, k, s=1.0):
    CC = [('#f4ddc0','meo','#5a94c4'), ('#fff4ea','tho','#f0826c'), ('#c08c64','gau','#ffc84a'), ('#ffe08a','ga','#8a7ac8'), ('#c8ccd8','chuot','#f29eb6'), ('#a4d488','ech','#f2a05c'), ('#f0a878','cao','#458a88'), ('#e8d8f0','meo','#4a9c86')]; c, t, a = CC[k % 8]; o = lambda y: (x, y, 0)
    p = [([lathe([(0,-.03),(.112,-.03),(.126,.03),(.112,.14),(.070,.25),(.040,.30),(0,.31)], (x,0,0), n=40, kz=.82)], a), ([ell((x,.375,.01), .128*s,.118,.112)], BONG(c, '#fffaf0')), ([ell((x+q*.045,.385,.115), .013,.018,.008) for q in (-1,1)], '#2f2836'), ([ell((x+q*.075,.350,.098), .018,.011,.008) for q in (-1,1)], '#f29ab4')]
    p += [([cap((x+q*.052,-.150,.01),(x+q*.050,.05,0),.036,.044) for q in (-1,1)]+[ell((x+q*.055,-.155,.035),.040,.022,.058) for q in (-1,1)], c)]      # chân: ngồi thì nằm khuất trong bậc, đứng dậy mới thấy
    if t in ('meo','cao'): p += [([cyl((x+q*.080,.455,0),(x+q*.098,.545,0),.044,.004,n=10) for q in (-1,1)], c)]
    if t == 'tho': p += [([ell((x+q*.052,.560,0), .027,.095,.020,(0,0,-q*8)) for q in (-1,1)], c)]
    if t in ('gau','chuot'): p += [([ell((x+q*.100,.475,0), .046 if t == 'gau' else .058,.046 if t == 'gau' else .058,.022) for q in (-1,1)], c)]
    if t == 'ech': p += [([ball((x+q*.070,.480,.03), .040) for q in (-1,1)], c)]
    p += [([ell((x,.340,.120), .024,.012,.018 if t != 'ga' else .040)], '#f29a4c' if t == 'ga' else '#8a4a58')]
    p += [([cap((x+q*.105,.22,.02),(x+q*.070,.275,.125),.030,.034) for q in (-1,1)], c)]
    if k % 3 == 1: p += [([cap((x+.10,.24,.12),(x+.13,.56,.12),.007)], '#e2b886'), ([extr([(x+.13,.44),(x+.30,.50),(x+.13,.56)], .008, (0,0,.12))], ('#ffc84a','#f0826c','#7ab4ec')[k//3 % 3])]
    return p
def hang(ofs):
    X = [-2.38+.68*k for k in range(8)]; R = [-.05, .06, .02, -.06, .05, -.02, .06, -.04]
    return [nhe(n, [q for k in range(j, 8, 2) for q in ban(X[k]+R[k], k*3+ofs)], res=.34, pivot=(0,0,0)) for j, n in enumerate(('le', 'chan'))]
@P('hang1', size=420)
def f(): return hang(0)
@P('hang2', size=420)
def f(): return hang(5)
# ───────── cờ
def la(name, x, y, w, h, colf, z=0):      # lá cờ uốn sóng, bản lề ở cán
    def f(u, v): X = u*w; return np.stack([x+X, y+(v-.5)*h-.05*u, z+.055*np.sin(u*6.0)*u**.6], 1)
    a = grid(name, f, 15, 9, colf(x, y, w, h), wrap=False); b = grid(name, lambda u, v: f(u, v)-np.array([0,0,.004]), 15, 9, colf(x, y, w, h), wrap=False, flip=True); return fuse(name, [a, b], pivot=(x,y,z))
tron = lambda c0, c1: (lambda x, y, w, h: (lambda P_, n: mix(c0, c1, (np.abs(P_[:,1]-y+.05*(P_[:,0]-x)/w) < h*.17)*1.0)))
def caro(name, x, y, w, h, nx=6, ny=4, z=0):
    o = []
    for i in range(nx):
        for j in range(ny):
            g = lambda u, v, i=i, j=j: np.stack([x+(i+u)/nx*w, y+((j+v)/ny-.5)*h-.05*(i+u)/nx, z+.055*np.sin((i+u)/nx*6.0)*((i+u)/nx)**.6], 1)
            for fl, d in ((False, 0), (True, -.004)): o.append(grid(name, (lambda u, v, g=g, d=d: g(u, v)+np.array([0,0,d])), 3, 2, '#4c4658' if (i+j)%2 else KEM, wrap=False, flip=fl))
    return fuse(name, o, pivot=(x,y,z))
@P('cohang', size=420)
def f():      # ba lá cờ màu trên mái khán đài, cách nhau 2,3 m
    X = (-2.3, 0, 2.3); return [nhe('cot', [([cap((x,0,0),(x,1.05,0),.020)], KEM) for x in X]+[([ball((x,1.08,0),.042)], VANG) for x in X], res=.5)] + [la(f'v{i+1}', x+.015, .84, .72, .36, tron(*c)) for i, (x, c) in enumerate(zip(X, (('#f0826c',KEM), ('#ffc84a','#f0826c'), ('#5a9cd0',KEM))))]
@P('cocaro', size=420)
def f(): return [nhe('cot', [([cyl((0,0,0),(0,.05,0),.17,.14)], '#5c7d9c'), ([cap((0,.03,0),(0,1.62,0),.024)], KEM), ([ball((0,1.66,0),.045)], CAM)], res=.6), caro('vai', .018, 1.34, .82, .50)]
# ───────── quyển sổ vẽ thò lên sau hàng ghế: nút so, but
@P('sove')
def f():
    so = nhe('so', [([box((0,.17,0), .17,.125,.010,.006,(-8,0,0))], '#8a6a5c'), ([box((0,.175,.011), .155,.112,.003,.002,(-8,0,0))], '#fff6e2')] + [([ring((-.12+.048*k,.295,-.012), .013,.004,'x',n=8)], '#c8ccd8') for k in range(6)], res=.25)
    l = nhe('long', [([ell((x,.36+.02*k,-.06), .030,.060,.014,(0,0,-x*160))], '#a89484') for k, x in enumerate((-.05,.0,.05))], res=.5)
    but = nhe('but', [([cap((0,0,0),(.050,.150,.020),.010)], '#e8604c'), ([cap((-.010,-.030,-.004),(0,0,0),.002,.009)], '#e2b886')], res=.5, pivot=(0,0,0)); but.location = Vector(B((.03,.20,.030)))
    return [fuse('so', [so, l]), but]
@P('vonghoa')
def f():      # vòng hoa đeo cổ: rộng .34 m, gốc ở giữa vòng, nằm nghiêng ra trước
    n = 13; o = [([ring((0,0,0), .150,.017,'y',n=18)], '#5fae5c')]
    for k in range(n):
        a = 2*math.pi*k/n; c = ('#f0826c','#fff6ec','#ffd05a','#f29eb6')[k % 4]; p = np.array([.152*math.sin(a), .010, .152*math.cos(a)]); o += [([ell(p+np.array([.024*math.cos(b),.012+.004*math.sin(b*2),.024*math.sin(b)]), .019,.012,.019) for b in np.arange(5)*2*math.pi/5], c), ([ball(p+np.array([0,.022,0]), .013)], '#f2a83c' if c != '#ffd05a' else '#f0826c')]
    return [nhe('hoa', o, res=.2)]
@P('mubh')
def f():      # mũ bảo hiểm ngọc của Đậu, gốc ở vành mũ, tim vòng trán; bán kính trong ~ .108 m (cỡ đầu của mẫu)
    C_ = np.array([0,0,0])
    def g(r0, dy): return lambda u, v: np.stack([r0[0]*np.sin(v*math.pi/2)*np.cos(u*2*math.pi), dy+r0[1]*np.cos(v*math.pi/2), r0[2]*np.sin(v*math.pi/2)*np.sin(u*2*math.pi)], 1)
    ngoai = grid('mu', g((.128,.112,.122), 0), 30, 10, lambda P_, n: mix(mix('#e8604c', '#ff9c88', ss(n[:,1], -.1, .95)), KEM, ss(-np.abs(np.abs(P_[:,0])-.022), -.012, -.008)), flip=False)
    vien = nhe('mu', [([ring((0,0,0), .125,.0095,'y',n=26)], KEM), ([ell((0,.004,.118), .070,.010,.040,(10,0,0))], '#e8604c'), ([extr([(x, y+.055) for x, y in star(.030,.013)], .006, (0,.012,.112), (-24,0,0))], VANG)], res=.6)
    return [fuse('mu', [ngoai, vien])]
P.run()
