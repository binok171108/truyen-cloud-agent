import sys; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, '/home/user/book/ch36/src')
from claylib import *
from icon import I, sao
P = Props('/home/user/book/ch36/src/_raw/props')
W1, W2 = wood('#e2b07a', '#b07c50'), wood('#d89c60', '#a8703f', axis=1)
def shade(a, b): return lambda P_, n: mix(a, b, ss(n[:, 1]*.7+n[:, 2]*.4-n[:, 0]*.2, -.5, .95))
def mesh_(name, V_, F_, col, ao=0, jitter=.02, sm=True):
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=ao, jitter=jitter, light=0); shade_smooth(ob) if sm else None; vmat(ob, name); return ob
def flats(name, L_):   # nhiều hình phẳng: [(điểm 3D…, màu)]
    V_, F_, C_ = [], [], []
    for pts, c in L_: o = len(V_); V_ += [tuple(map(float, p)) for p in pts]; F_.append(tuple(range(o, o+len(pts)))); C_ += [hexrgb(c)]*len(pts)
    return mesh_(name, V_, F_, np.array(C_), sm=False)
def bi(c, r, col, us=12, vs=8, k=(1, 1, 1), name='b'):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*k[0]*np.sin(t)*np.cos(a), c[1]-r*k[1]*np.cos(t), c[2]+r*k[2]*np.sin(t)*np.sin(a)], 1)
    return grid(name, f, us, vs, col, flip=True, jitter=0)
def rev(name, prof, col, us=26, c=(0, 0, 0), flip=True, kz=1.0):
    q = np.array(prof, float); n = len(q)
    def f(u, v): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*kz*np.sin(a)], 1)
    return grid(name, f, us, n, col, flip=flip, jitter=0)
# ═════ giàn đèn thẻ bí kíp: khung vòm bầu dục, 35 thẻ, năm đoạn bóng đèn
AX, AY, Y0 = 2.62, 1.36, .98
def el(a, d=0.0):   # điểm trên vòm ở góc a (độ), lệch d theo hướng ra ngoài
    t = math.radians(a); x, y = AX*math.cos(t), Y0+AY*math.sin(t); nx, ny = math.cos(t)/AX, math.sin(t)/AY; m = math.hypot(nx, ny); return x+nx/m*d, y+ny/m*d, math.degrees(math.atan2(ny, nx))-90
def the(k, cx, cy, s, rot, z):   # một tấm thẻ: viền kem, nền màu, hình
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot)); T = lambda p, h: (cx+s*(p[0]*ca-p[1]*sa), cy+s*(p[0]*sa+p[1]*ca), z+h)
    def rr(w, h, r): return [(sx*(w-r)+r*math.cos(math.radians(a+b)), sy*(h-r)+r*math.sin(math.radians(a+b))) for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for b in (0, 45, 90)]
    bg, L_ = I[k]; return [([T(p, 0) for p in rr(.84, 1.04, .2)], '#f0b84c'), ([T(p, .003) for p in rr(.76, .96, .16)], '#fffaf0'), ([T(p, .006) for p in rr(.68, .88, .12)], bg)]+[([T(p, .009+.003*j) for p in q], c) for j, (q, c) in enumerate(L_)]
BIG = [2, 6, 23, 20, 29]; SEC = [160, 125, 90, 55, 20]; NHO = [k for k in range(1, 36) if k not in BIG]
def khungvom():
    A_ = np.linspace(-8, 188, 61); V_, F_ = [], []; ds = (-.33, -.27, .27, .33)
    band = lambda P_, n: np.where((np.abs(nz3(P_, 1)) > 9)[:, None], hexrgb('#fff'), hexrgb('#2f6f9c'))
    pr = [(-.30, .0), (-.30, .06), (.30, .06), (.30, .0)]
    for a in A_: x0, y0, _ = el(a, -.30); x1, y1, _ = el(a, .30); V_ += [(x0, y0, 0), (x0, y0, .06), (x1, y1, .06), (x1, y1, 0)]
    n = len(A_); F_ = [f for i in range(n-1) for f in ((4*i+1, 4*i+2, 4*i+6, 4*i+5), (4*i, 4*i+1, 4*i+5, 4*i+4), (4*i+2, 4*i+3, 4*i+7, 4*i+6), (4*i+3, 4*i, 4*i+4, 4*i+7))]
    ob = mesh_('nen', V_, F_, '#3a7cae'); vi = [tube([(*el(a, d)[:2], .06) for a in A_], .030) for d in (-.31, .31)]
    e = [sculpt('vien', [(vi, '#f4c25a')], .022, tris_max=2400)]
    c = []
    for s in (-1, 1):
        x, y, _ = el(-8 if s > 0 else 188); c += [sculpt('cot', [(box((s*abs(x), .48, .02), .21, .50, .08, .03), '#3f86b4'), ([box((s*abs(x), .05, .02), .30, .06, .14, .02), box((s*abs(x), .96, .02), .27, .04, .11, .02)], '#f4c25a'), (ball((s*abs(x), .52, .10), .085), '#f0846c')], .02, tris_max=700)]
    return fuse('khung', [ob]+e+c)
def chup():   # chỗ các bóng đèn dọc hai mép vòm, chia năm đoạn
    out = [[] for _ in range(5)]
    for d in (-.31, .31):
        for a in np.linspace(-4, 184, 50 if d > 0 else 44): k = 0 if a > 142.5 else 1 if a > 107.5 else 2 if a > 72.5 else 3 if a > 37.5 else 4; x, y, _ = el(a, d); out[k].append((x, y, .10))
    return out
@P('vomthe', elev=2, azim=0)
def f():
    ob = [khungvom()]; j = 0
    for k, s in enumerate(SEC):
        x, y, r = el(s); L_ = the(BIG[k], x, y, .300, r*.55, .085)
        for da, d in ((-10.2, .145), (-10.2, -.145), (10.2, .145), (10.2, -.145), (-15.4, 0), (15.4, 0)):
            da *= 1.0 if k in (1, 2, 3) else 1.08; x, y, r = el(s+da, d); L_ += the(NHO[j], x, y, .118, r*.8, .070); j += 1
        ob.append(flats(f't{k}', L_))
    for k, q in enumerate(chup()): ob.append(fuse(f'd{k}', [bi(p, .037, '#fff0c0', 7, 5) for p in q]))
    return ob
@P('phao', elev=2, azim=0)
def f():   # ba chùm pháo hoa trên vịnh, mỗi chùm một nút (gốc ở tâm chùm)
    out = []
    for k, (c, R, cs) in enumerate((((-2.9, 0, 0), 1.15, ('#ffd85a', '#ff9a7a')), ((.25, .75, -.5), 1.4, ('#ff9cc0', '#fff0a8')), ((3.2, .1, 0), 1.2, ('#8ce0f4', '#ffe48a')))):
        L_ = []
        for ring_, (n, r0, r1, w) in enumerate(((18, .42, 1.0, .030), (12, .20, .62, .026), (8, .06, .30, .022))):
            for i in range(n):
                a = 2*math.pi*(i+.5*(ring_ % 2))/n; dx, dy = math.cos(a), math.sin(a); q = lambda r, s: (c[0]+R*(dx*r-dy*s), c[1]+R*(dy*r+dx*s)-.10*R*r*r, c[2])
                L_ += [([q(r0, 0), q((r0+r1*2)/3, -w), q(r1, -w*.6), q(r1+.03, 0), q(r1, w*.6), q((r0+r1*2)/3, w)], cs[ring_ % 2]), ([q(r1+.05+.045*math.cos(t), .045*math.sin(t)) for t in np.linspace(0, 2*math.pi, 7)[:-1]], '#fffbe0')]
        o = flats(f'p{k}', L_); out.append(set_pivot(o, c))
    return out
# ═════ năm món
CRU = lambda P_, n: mix('#b86c34', '#ffd48c', ss(n[:, 1]*.8+nz3(P_, 26)*.35, -.35, .95))
def ly(x, z, c, top):   # ly thủy tinh lam đựng hai viên kem
    return [(lathe([(0, .055), (.05, .055), (.020, .075), (.020, .095), (.070, .12), (.084, .175), (.075, .175), (.055, .128), (0, .115)], (x, 0, z)), '#b4e2f4'), ([ball((x-.024, .192, z+.008), .056), ball((x+.028, .194, z), .053), ball((x, .240, z), .056)], lambda P_, n, c=c: mix(c, '#ffffff', ss(nz3(P_, 34)+n[:, 1]*.4, .1, 1.)*.6)), (ball((x, .300, z), .020), top)]
ICE = lambda P_, n: mix('#9cd6f0', '#fafeff', ss(n[:, 1]*.7+n[:, 2]*.25+nz3(P_, 16)*.3, -.3, .85))
@P('kem', elev=16)
def f():   # ba ly kem đứng trong khay đá
    khay = sculpt('k', [([box((0, .012, 0), .285, .012, .155, .01)]+[box((0, .045, s*.150), .290, .045, .012, .01) for s in (-1, 1)]+[box((s*.282, .045, 0), .012, .045, .155, .01) for s in (-1, 1)], '#4a94c0'), ([ell((0, .046, .164), .045, .024, .004)], '#fffaf0')], .0085, tris_max=900)
    r = random.Random(5); da = [box((x+r.uniform(-.01, .01), .055+r.uniform(0, .014), z), .030, .026, .028, .008, (r.uniform(-20, 20), r.uniform(0, 90), r.uniform(-20, 20))) for x in np.linspace(-.235, .235, 8) for z in (-.105, -.035, .035, .105)]
    return fuse('kem', [khay, sculpt('da', [(da, ICE)], .009, tris_max=1100), sculpt('ly', ly(-.175, 0, '#fff2cf', '#f0584c')+ly(0, .01, '#ffb8cc', '#fff6e0')+ly(.175, 0, '#fff2cf', '#8cc84c'), .0058, tris_max=2600)])
@P('thungkem', elev=16)
def f():   # thùng ủ kem: xô gỗ xanh đậy nắp, bông tuyết
    t = sculpt('t', [(lathe([(0, 0), (.155, 0), (.185, .24), (.17, .24), (.14, .02), (0, .02)]), lambda P_, n: mix('#3f86b4', '#7cc0dc', (np.sin(np.arctan2(P_[:, 2], P_[:, 0])*14) > .75)*.6)), ([ring((0, .055, 0), .166, .010), ring((0, .195, 0), .183, .010)], '#f4c25a'), (lathe(curve([(.196, .235), (.198, .262), (.15, .292), (0, .304)], 3)+[(0, .24)]), '#fffaf0'), (ball((0, .32, 0), .026), '#f0846c')], .0075, tris_max=1900)
    z = lambda x, y: math.sqrt(.183**2-x*x)-.004
    s = sculpt('s', [([cap((-.050*math.cos(a), .125-.050*math.sin(a), .180-abs(.05*math.cos(a))*.12), (.050*math.cos(a), .125+.050*math.sin(a), .180-abs(.05*math.cos(a))*.12), .0065) for a in (0, math.pi/3, 2*math.pi/3)], '#ffffff')], .0045, tris_max=320); return fuse('thung', [t, s])
@P('banhmi', elev=20)
def f():   # khay ba ổ bánh, một lát cắt tựa phía trước để thấy ruột rỗ
    k = [(box((0, .010, 0), .30, .010, .165, .01), W1), ([box((s*.305, .022, 0), .014, .020, .165, .01) for s in (-1, 1)], '#5a9cb4')]
    v = [ell((x, .100, -.03), .100, .082, .10) for x in (-.19, 0, .19)]; g = [cap((x-.045, .172, -.03+q*.028), (x+.045, .172, -.03+q*.028), .0075) for x in (-.19, 0, .19) for q in (-1, 1)]
    lat_ = [(ell((x, .065, .115), .066, .050, .013, (-22, 0, 0)), '#c07a3c') for x in (-.12, .07)]+[(ell((x, .066, .124), .056, .041, .010, (-22, 0, 0)), '#fff0c4') for x in (-.12, .07)]+[([ell((x+dx, .066+dy, .133+dy*.40), r, r*.8, .003) for x in (-.12, .07) for dx, dy, r in ((-.02, .012, .009), (.015, .015, .007), (.0, -.012, .010), (.030, -.008, .006), (-.034, -.010, .006))], '#dcae6c')]
    return sculpt('khay', k+[(v, CRU), (g, '#fff0c8')]+lat_, .0072, tris_max=3000)
def hoa(c, s, tilt, yaw):   # hoa đậu biếc
    def g(u, v): t = u*2*math.pi; r = v*(.062+.010*np.sin(t+1.57)+.004*np.sin(t*9)); return np.stack([r*np.cos(t), .022*v*v+.004*np.sin(t*9)*v, r*1.15*np.sin(t)], 1)
    R_ = rotm((tilt, yaw, 0)); h = lambda u, v: (g(u, v)*s) @ R_.T+np.array(c); G0 = lambda P_: np.hypot(*(((P_-np.array(c)) @ R_)/s)[:, [0, 2]].T)
    return [grid('h', h, 20, edges(5, (.27,)), lambda P_, n: (lambda r: np.where((r < .017)[:, None], hexrgb('#fff0a0'), mix('#dce8ff', '#3458e8', ss(r, .017, .036))))(G0(P_)), flip=True), grid('h', lambda u, v: h(u, v)-np.array(R_ @ np.array([0, .003, 0])), 20, 3, '#3c5ce0', flip=False)]
@P('tra', elev=14)
def f():   # bình trà hoa đậu biếc xanh lam, một ly lam, một ly thêm chanh đã ngả tím hồng
    khay = sculpt('k', [(cyl((0, 0, 0), (0, .018, 0), .275, n=36), W1), (ring((0, .02, 0), .272, .011), '#5a9cb4')], .009, tris_max=700)
    tra_ = rev('t', [(0, .026), (.095, .026), (.108, .07), (.106, .15), (.088, .215), (0, .215)], lambda P_, n: mix('#2c50d8', '#6c94ff', ss(P_[:, 1]+n[:, 2]*.05, .02, .24)), 24, (-.075, 0, -.05))
    vo = rev('v', [(.118, .022), (.118, .024), (.092, .245), (.100, .285)], '#d4f0fc', 24, (-.075, 0, -.05)); qn = sculpt('q', [([tube([(-.075-.105, .235, -.05), (-.225, .22, -.05), (-.235, .15, -.05), (-.192, .10, -.05)], .012), ring((-.075, .285, -.05), .100, .008)], '#c8ecfa')], .007, tris_max=500)
    def coc(x, z, c0, c1): return [rev('c', [(0, .022), (.046, .022), (.056, .115), (0, .115)], lambda P_, n: mix(c0, c1, ss(P_[:, 1], .02, .11)), 18, (x, 0, z)), sculpt('cv', [(ring((x, .125, z), .060, .007), '#e4f8ff')], .006, tris_max=220)]
    ch = [grid('l', lambda u, v: np.stack([.215+.045*v*np.cos(u*2*math.pi), .150+.045*v*np.sin(u*2*math.pi), .075+0*v], 1), 24, edges(4, (.80,)), lambda P_, n: (lambda r, a: np.where((r > .036)[:, None], hexrgb('#ffd02c'), np.where((np.abs(np.sin(a*4)) < .22)[:, None], hexrgb('#fffbe0'), hexrgb('#ffe870'))))(np.hypot(P_[:, 0]-.215, P_[:, 1]-.150), np.arctan2(P_[:, 1]-.15, P_[:, 0]-.215)), jitter=0)]
    a = fuse('tra', [khay, tra_, qn]+coc(.055, .115, '#2c50d8', '#7ca0ff')+coc(.185, .06, '#a83cc8', '#ff8cd0')+ch+hoa((-.075, .222, -.05), .95, 24, 20)+hoa((-.12, .03, .150), .9, 34, -20)+hoa((.13, .03, -.13), .8, 30, 40)); vo.name = 'vo'; return [a, vo]
@P('quy', elev=20)
def f():   # đĩa bánh quy vừa lấy ra khỏi hộp kín; hộp thiếc mở nắp đứng sau
    TH = lambda P_, n: mix(mix('#7ca4c0', '#cfe2ee', ss(n[:, 2]*.6+n[:, 0]*.5, -.4, .5)), '#ffffff', ss(np.cos(np.arctan2(P_[:, 2]+.10, P_[:, 0]+.10)*3-1.0), .75, .98)*.8)
    ng = lambda P_, n: np.where(((P_[:, 1] > .05) & (P_[:, 1] < .13))[:, None], hexrgb('#ee7c68'), TH(P_, n)); H = [grid('n', lambda u, v: np.stack([-.10+.150*np.cos(u*2*math.pi), .19*v, -.10+.150*np.sin(u*2*math.pi)], 1), 32, edges(6, (.05/.19, .13/.19)), ng, flip=True, jitter=0), grid('t', lambda u, v: np.stack([-.10+.142*np.cos(u*2*math.pi), .02+.17*v, -.10+.142*np.sin(u*2*math.pi)], 1), 28, 2, '#e8f0f4', jitter=0), sculpt('m', [(ring((-.10, .19, -.10), .146, .006), '#eef6fa')], .006, tris_max=400)]
    nap = sculpt('nap', [(cyl((.13, .165, -.155), (.13, .165, -.130), .152, n=36), TH), (ring((.13, .165, -.142), .150, .012, axis='z'), '#ee7c68'), (extr(star(.055, .026), .008, (.13, .165, -.127)), '#f4bc4c')], .0072, tris_max=900)
    dia = sculpt('dia', [(lathe([(0, 0), (.11, 0), (.195, .022), (.20, .034), (.12, .016), (0, .014)], (.02, 0, .10)), lambda P_, n: mix('#fffdf8', '#5a9cb4', ss(np.hypot(P_[:, 0]-.02, P_[:, 2]-.10), .165, .178)))], .007, tris_max=800)
    def banh(c, rx, ry): 
        poly = [(.070*(1+.045*math.cos(12*t))*math.cos(t), .070*(1+.045*math.cos(12*t))*math.sin(t)) for t in np.linspace(0, 2*math.pi, 49)[:-1]]; o = sculpt('b', [(extr(poly, .018, (0, .009, 0), (-90, 0, 0)), lambda P_, n: mix('#f6c878', '#d8944a', ss(np.hypot(P_[:, 0], P_[:, 2]), .050, .072)*.9)), (extr(star(.032, .015), .006, (0, .0185, 0), (-90, 0, 0)), '#fff0c0'), ([ell((.050*math.cos(a), .018, .050*math.sin(a)), .006, .004, .006) for a in np.linspace(0, 2*math.pi, 7)[:-1]], '#a8622c')], .0045, tris_max=420); setV(o, KB(K(V(o)) @ rotm((rx, ry, 0)).T+np.array(c))); return o
    B_ = [banh((x, y, z), rx, ry) for x, y, z, rx, ry in ((-.08, .028, .09, 6, 0), (.055, .028, .05, 4, 30), (.02, .030, .165, 10, 12), (.115, .032, .125, 8, 50), (-.045, .052, .135, 14, 20), (.06, .054, .10, 16, 44), (.0, .076, .10, 26, 8))]
    return fuse('quy', H+[nap, dia]+B_)
@P('hopquy', elev=20)
def f():   # hộp bánh quy đậy kín
    TH = lambda P_, n: mix(mix('#7ca4c0', '#cfe2ee', ss(n[:, 2]*.6+n[:, 0]*.5, -.4, .5)), '#ffffff', ss(np.cos(np.arctan2(P_[:, 2], P_[:, 0])*3-1.0), .75, .98)*.8)
    ng = lambda P_, n: np.where(((P_[:, 1] > .05) & (P_[:, 1] < .13))[:, None], hexrgb('#ee7c68'), TH(P_, n))
    return fuse('hop', [grid('n', lambda u, v: np.stack([.17*np.cos(u*2*math.pi), .19*v, .17*np.sin(u*2*math.pi)], 1), 36, edges(6, (.05/.19, .13/.19)), ng, flip=True, jitter=0), sculpt('nap', [(lathe(curve([(.180, .18), (.182, .214), (.168, .226), (.09, .238), (0, .242)], 2)+[(0, .20)]), TH), (ring((0, .19, 0), .181, .006), '#ee7c68'), (ball((0, .255, 0), .020), '#f4bc4c'), (cyl((0, .09, .160), (0, .09, .176), .042, n=24), '#fff4dc'), (extr(star(.034, .016), .008, (0, .09, .178)), '#f4b83c')], .0062, tris_max=1500)])
@P('dunggap', elev=16, azim=0)
def f():   # mỗi món một đôi kẹp và một tấm nhãn dị ứng (hình): sữa · lúa mì · hoa lá · tôm · lúa mì và trứng
    kep, the_ = [], []
    for k, x in enumerate((-1.58, -.79, 0, .79, 1.58)):
        c = ('#5a9cd0', '#f0a04c', '#8c6cd0', '#ee7060', '#5cb070')[k]; X = x+.335
        kep += [([box((X+s*.017, .010, .20), .006, .006, .085, .003, (0, s*7, 0)) for s in (-1, 1)]+[ell((X+s*.027, .010, .115), .015, .006, .020) for s in (-1, 1)], '#c4d4e0'), (cap((X-.008, .011, .283), (X+.008, .011, .283), .014), c)]
        nx, ny, nz = x-.0, .075, .345; T = lambda px, py, h=0: (nx+px, .012+py*math.cos(.30)+0*h, nz-py*math.sin(.30)+h)
        q = [([T(-.095, 0), T(.095, 0), T(.095, .125), T(-.095, .125)], c), ([T(-.083, .012, .002), T(.083, .012, .002), T(.083, .113, .002), T(-.083, .113, .002)], '#fffdf4')]
        E = lambda x0, y0, r, c_, ry=None, h=.004: ([T(x0+r*math.cos(t), y0+(ry or r)*math.sin(t), h) for t in np.linspace(0, 2*math.pi, 13)[:-1]], c_); Z = lambda c_, h, *p: ([T(a, b, h) for a, b in p], c_)
        lua = lambda ox: [Z('#d8942c', .004, (ox-.003, .018), (ox+.003, .018), (ox+.003, .098), (ox-.003, .098))]+[E(ox+s*.011, .045+.016*j, .009, '#f0b444', .012, .006) for j in range(4) for s in (-1, 1)]
        q += {0: [Z('#4a9cd0', .004, (-.030, .020), (.030, .020), (.030, .070), (.014, .088), (-.014, .088), (-.030, .070)), Z('#ffffff', .006, (-.024, .026), (.024, .026), (.024, .058), (-.024, .058)), Z('#ee6c5c', .006, (-.014, .088), (.014, .088), (.014, .102), (-.014, .102))], 1: lua(-.018)+lua(.022), 2: [E(0, .064, .034, '#4a5ce4', .036), E(0, .056, .018, '#a8b8ff', .020, .006), E(0, .048, .009, '#ffe890', .011, .008)],
              3: [([T(.036*math.cos(t), .056+.034*math.sin(t), .004) for t in np.linspace(-.6, 3.6, 12)]+[T(.017*math.cos(t), .054+.015*math.sin(t), .004) for t in np.linspace(3.6, -.6, 9)], '#f07858'), Z('#e0583c', .006, (-.050, .030), (-.026, .044), (-.040, .052)), E(.026, .046, .005, '#4c3840', None, .008)], 4: lua(-.040)+[E(.028, .062, .026, '#ffffff', .034), E(.028, .062, .030, '#e8c89c', .038, .003), E(.028, .056, .013, '#ffb93c', None, .007)]}[k]
        the_ += q
    return fuse('kep', [sculpt('k', kep, .0062, tris_max=2300), flats('n', the_)])
@P('denban', elev=6, azim=0)
def f():   # năm chiếc đèn điện nhỏ sau năm món; mỗi bóng một nút
    XS = [x-.40 for x in (-1.58, -.79, 0, .79, 1.58)]; chan = sculpt('chan', [([cyl((x, 0, 0), (x, .018, 0), .050) for x in XS]+[cap((x, .01, 0), (x, .15, 0), .010) for x in XS], '#4a7ca4'), ([ring((x, .155, 0), .030, .009) for x in XS]+[ball((x, .325, 0), .015) for x in XS], '#f4c25a')], .0095, tris_max=1500)
    return [chan]+[fuse(f'b{k}', [bi((x, .240, 0), .075, c, 14, 10, (1, 1.08, 1))]) for k, (x, c) in enumerate(zip(XS, ('#a8dcf8', '#ffd890', '#c8c0ff', '#ffc0a8', '#fff0a0')))]
@P('khanban', elev=4, azim=0)
def f():   # mép khăn trải bàn: ba vạt, gốc treo ở mép bàn
    out = []
    for k, (x0, x1) in enumerate(((-2.04, -.69), (-.68, .68), (.69, 2.04))):
        us = np.linspace(0, 1, 41); n = 5
        def g(u, v, z=0): 
            x = x0+(x1-x0)*u; h = .30+.055*np.abs(np.sin(u*n*math.pi)); return np.stack([x, -h*v, .012*np.sin(u*n*2*math.pi)*v+z], 1)
        def c(P_, n_): 
            u = (P_[:, 0]-x0)/(x1-x0); h = .30+.055*np.abs(np.sin(u*n*math.pi)); v = -P_[:, 1]/h; b = np.where((np.floor(u*n) % 2 < 1)[:, None], hexrgb('#ff9a86'), hexrgb('#fff4de')); return np.where((v > .86)[:, None], hexrgb('#ffc84c'), np.where((v < .12)[:, None], hexrgb('#4a9cbc'), b))
        U = edges(31, [i/n for i in range(1, n)], .002); V__ = edges(6, (.12, .86)); out.append(fuse(f'v{k}', [grid('a', g, U, V__, c, wrap=False, jitter=0), grid('b', lambda u, v: g(u, v, -.006), U, V__, c, wrap=False, flip=True, jitter=0)], (0, 0, 0)))
    return out
@P('xe', elev=14)
def f():   # xe đẩy hai tầng
    return sculpt('xe', [([box((0, .375, 0), 1.42, .018, .22, .012), box((0, .15, 0), 1.36, .014, .20, .01)], '#fff0d4'), ([box((0, .405, s*.222), 1.43, .022, .010, .006) for s in (-1, 1)]+[box((s*1.40, .25, z), .016, .20, .016, .006) for s in (-1, 1) for z in (-.19, .19)], '#4a94b0'), ([cap((s*1.40, .40, -.19), (s*1.40, .40, .19), .016) for s in (-1, 1)], '#f4c25a'), ([cyl((s*1.28, .06, z-.018), (s*1.28, .06, z+.018), .06, n=18) for s in (-1, 1) for z in (-.17, .17)], '#5a6c94')], .016, tris_max=2200)
@P('hopkhan', elev=16)
def f():   # hộp khăn giấy
    return sculpt('hop', [(box((0, .055, 0), .125, .055, .075, .015), lambda P_, n: np.where((np.sin(P_[:, 0]*62) > 0)[:, None], hexrgb('#ff9a86'), hexrgb('#fff4de'))), (ell((0, .112, 0), .060, .006, .030), '#4a94b0'), ([ell((-.012, .150, 0), .040, .050, .014, (0, 0, 16)), ell((.022, .142, .004), .034, .040, .012, (0, 0, -26))], '#ffffff')], .0062, tris_max=1100)
@P('thung', elev=12)
def f():   # thùng rác nắp đạp
    t = sculpt('than', [(lathe([(0, 0), (.125, 0), (.150, .34), (.140, .34), (.115, .02), (0, .02)]), lambda P_, n: mix('#3f8c84', '#74c4b4', ss(n[:, 2]*.6-n[:, 0]*.5, -.3, .9))), (ring((0, .33, 0), .148, .010), '#f4c25a'), (box((0, .022, .165), .045, .010, .040, .008), '#f0846c')], .008, tris_max=1100)
    b = sculpt('bieu', [(cyl((0, .19, .128), (0, .19, .146), .052, n=22), '#fffaf0'), ([ell((0, .19, .148), .022, .027, .006)], '#7cc0e0')], .006, tris_max=300)
    return [fuse('than', [t, b]), sculpt('nap', [(lathe(curve([(.156, .345), (.150, .375), (.08, .405), (0, .412)], 3)+[(0, .350)]), '#5ab0a4'), (ball((0, .422, .0), .018), '#f4c25a')], .0075, tris_max=600, pivot=(0, .35, -.150))]
# ═════ khu b
MAU = ['#f0584c', '#ffc62e', '#3fa4e4', '#5cbc54', '#f28cc0']
@P('bang', elev=6, azim=0)
def f():   # bảng đen có bánh xe; nút cham = chấm màu kín bảng, it = hai chấm lạc, den = hạt đen lạ
    k = sculpt('khung', [([box((0, 1.235, 0), .56, .035, .030, .01), box((0, .485, 0), .56, .035, .030, .01)]+[box((s*.545, .86, 0), .030, .40, .030, .01) for s in (-1, 1)], W1), ([box((s*.545, .27, 0), .022, .24, .022, .006) for s in (-1, 1)]+[box((s*.545, .06, 0), .026, .024, .16, .01) for s in (-1, 1)]+[box((0, .20, 0), .53, .016, .016, .005)], '#4a94b0'), (box((0, .860, -.012), .53, .36, .010, .004), '#2f6a68'), (box((0, .522, .045), .30, .010, .028, .005), '#e2b07a'), (cap((-.18, .540, .045), (-.10, .540, .045), .010), '#fffaf0'), (cap((.05, .540, .045), (.11, .540, .045), .010), '#ffc84c')], .0125, tris_max=1700)
    r = random.Random(8); Z = .004; pts = []
    while len(pts) < 74:
        a, d = r.uniform(0, 6.283), abs(r.gauss(0, .55)); x, y = .50*d*math.cos(a), .33*d*math.sin(a); q = max(.010, r.uniform(.016, .038)*(1.15-d*.4))
        if abs(x)+q < .505 and abs(y)+q < .335 and all(math.hypot(x-u, y-v) > (q+w)*.86 for u, v, w, _ in pts) and math.hypot(x-.20, y+.15) > .055+q: pts.append((x, y, q, r.choice(MAU)))
    def ch(L_, name, z=Z): return set_pivot(flats(name, [([(x+q*(1+.12*math.sin(5*t+x*40))*math.cos(t), .86+y+q*(1+.12*math.sin(5*t+x*40))*math.sin(t), z) for t in np.linspace(0, 2*math.pi, 15)[:-1]], c) for x, y, q, c in L_]), (0, .86, z))
    den = fuse('den', [bi((.20, .71, .010), .021, '#241c24', 9, 6, (1, .8, .5))], (.20, .71, .010)); vong = set_pivot(flats('vong', [([(.20+R_*math.cos(t), .71+R_*math.sin(t), .006) for t in (a, a+.33)]+[(.20+(R_-.010)*math.cos(t), .71+(R_-.010)*math.sin(t), .006) for t in (a+.33, a)], '#fffaf0') for R_ in (.052,) for a in np.linspace(0, 2*math.pi, 20)[:-1]]), (.20, .71, .006))
    return [k, ch(pts, 'cham'), ch([(-.24, .12, .018, MAU[1]), (.28, -.10, .014, MAU[2])], 'it'), den, vong]
@P('chum', elev=6, azim=0)
def f():   # chùm bột màu bay ra (gốc ở giữa chùm)
    r = random.Random(4); return fuse('chum', [bi((r.gauss(0, .10), r.gauss(0, .10), r.gauss(0, .10)), r.uniform(.012, .024), r.choice(MAU), 6, 4) for _ in range(46)])
def lo(c):
    return sculpt('lo', [(lathe([(0, 0), (.060, 0), (.066, .02), (.066, .13), (.052, .152), (0, .152)]), lambda P_, n: np.where(((P_[:, 1] > .035) & (P_[:, 1] < .11))[:, None], hexrgb(c), hexrgb('#fffaf0'))), (lathe([(0, .150), (.056, .150), (.056, .178), (.030, .196), (0, .198)]), '#5a9cb4'), ([ell((.022*math.cos(a), .195, .022*math.sin(a)), .006, .004, .006) for a in np.linspace(0, 6.28, 6)[:-1]], '#2f5c78'), (extr(star(.024, .011), .006, (0, .072, .066)), '#fffaf0')], .0052, tris_max=1000)
@P('lodo')
def f(): return lo('#f0584c')
@P('lovang')
def f(): return lo('#ffc62e')
@P('loxanh')
def f(): return lo('#3fa4e4')
@P('khangiay', elev=8, azim=0)
def f():   # tờ khăn giấy dựng đứng, có nút mau = màu dính trên khăn (gốc ở giữa tờ)
    g = lambda s, z: (lambda u, v: np.stack([.18*(2*u-1)*(1+.05*np.sin(v*7)), .17*(2*v-1)*(1+.04*np.sin(u*9)), .020*np.sin(u*8.5)+.012*np.sin(v*6+1)+z], 1)); c = lambda P_, n: mix('#dfeaf4', '#ffffff', ss(np.sin(P_[:, 0]*47)+.4*np.sin(P_[:, 1]*35), -.9, .5))
    k = fuse('khan', [grid('a', g(1, .004), 17, 11, c, wrap=False, jitter=0), grid('b', g(1, -.004), 17, 11, c, wrap=False, flip=True, jitter=0)]); r = random.Random(3); L_ = []
    for i in range(34): x, y, q = r.gauss(0, .065), r.gauss(0, .060), r.uniform(.010, .024); x, y = max(-.14, min(.14, x)), max(-.13, min(.13, y)); u = (x/.18+1)/2; z = .020*math.sin(u*8.5)+.012*math.sin((y/.17+1)/2*6+1); L_.append(([(x+q*math.cos(t), y+q*math.sin(t), z+.009+.0004*i) for t in np.linspace(0, 2*math.pi, 10)[:-1]], r.choice(MAU)))
    return [k, flats('mau', L_)]
@P('khanvo')
def f(): return sculpt('v', [([ell((0, 0, 0), .060, .048, .055), ell((.03, .02, .01), .040, .034, .04, (0, 0, 30)), ell((-.03, -.01, .02), .042, .034, .034, (0, 0, -30))], lambda P_, n: mix('#dfeaf4', '#ffffff', ss(n[:, 1]+nz3(P_, 30), -.4, .7)))], .0065, tris_max=500)
# ═════ khu c: hạt tiêu nứt, sợi cù hồng, chuông hắt-xì, vệt bụi, thìa gỗ
def tieu(R=.30):
    RD = lambda D: 1-.085*np.abs(nz3(D, 3.1, 4))**.55*1.0+.05*nz3(D, 6.5, 9)
    def cr(D):   # khoảng cách tới đường nứt chạy dọc mặt trước
        a = np.arctan2(D[:, 0], D[:, 2]); w = .20*np.sin(D[:, 1]*4.6+.6)+.07*np.sin(D[:, 1]*13); k = np.where(D[:, 2] > -.1, 1., 0.); return np.abs(a-w)+3*(1-k)+2.2*np.maximum(np.abs(D[:, 1]-.06)-.70, 0)
    def f(u, v): t = v*math.pi; a = u*2*math.pi; D = np.stack([np.sin(t)*np.cos(a), -np.cos(t), np.sin(t)*np.sin(a)], 1); q = cr(D); return D*(R*(RD(D)-.17*(1-ss(q, .06, .17))+.028*np.exp(-((q-.20)/.05)**2)))[:, None]
    def c(P_, n): r = np.linalg.norm(P_, axis=1, keepdims=True); D = P_/r; g = r[:, 0]/R; q = cr(D); b = mix(mix('#5c4644', '#8c6c60', ss(g, .88, .97)), '#c8a894', ss(n[:, 1]*.6+n[:, 2]*.3-n[:, 0]*.2+(g-.93)*4, .3, 1.1)*.75); return np.where((q < .115)[:, None], mix('#fff0cc', '#e8c88c', ss(q, .02, .11)), b)
    return fuse('hat', [grid('h', f, 96, 60, c, flip=True, jitter=0), sculpt('cu', [(ell((.03, R*.97, -.01), .045, .022, .04), '#8c6c5c')], .008, tris_max=120)])
@P('hattieu', elev=10, azim=0)
def f(): return tieu()
@P('sotcu', elev=6, azim=0)
def f():   # ba khóm sợi cù mọc trên gờ, đầu tròn mềm; mỗi khóm một nút, gốc ở chân
    out = []
    for k, x in enumerate((-.95, -.50, -.05)):
        pr, tp = [], []
        for j, (dx, h, b) in enumerate(((-.14, .46, -.10), (-.05, .60, -.03), (.06, .54, .05), (.15, .42, .12))):
            q = [(x+dx+b*t*t, h*t, .03*math.sin(t*3+j)) for t in np.linspace(0, 1, 6)]; pr.append(tube(q, .026)); tp.append(ball(q[-1], .052))
        out.append(sculpt(f's{k}', [(pr, lambda P_, n: mix('#e8648c', '#ff9cbc', ss(P_[:, 1], 0, .4))), (tp, lambda P_, n: mix('#ff9cbc', '#ffe0ea', ss(n[:, 1]+n[:, 2]*.4, -.2, 1))), (ell((x, .0, 0), .20, .035, .07), '#e07898')], .0125, tris_max=1300, pivot=(x, 0, 0)))
    return out
@P('chuong', elev=4, azim=0)
def f():   # chuông hắt-xì: vẽ mũi nhỏ xinh; giá treo đứng yên, thân chuông lắc quanh gốc treo
    gia_ = sculpt('gia', [([cap((0, .0, 0), (0, .16, 0), .016), ring((0, -.012, 0), .032, .011, axis='z')], '#4a7ca4')], .008, tris_max=400)
    G = lambda P_, n: mix(mix('#c8842c', '#ffcc50', ss(n[:, 2]*.6+n[:, 1]*.4, -.6, .4)), '#fff4c4', ss(n[:, 1]*.6+n[:, 2]*.5-n[:, 0]*.3, .55, 1.0))
    ch = sculpt('chuong', [(lathe(curve([(0, -.05), (.075, -.07), (.125, -.17), (.150, -.30), (.205, -.38), (.205, -.40), (.18, -.40)], 2)+[(.12, -.30), (0, -.12)]), G), (ball((0, -.42, 0), .048), '#f0846c'), (ell((0, -.225, .140), .038, .046, .030), '#ffb8a8'), ([ell((s*.018, -.248, .160), .007, .006, .008) for s in (-1, 1)], '#c86c6c')], .0095, tris_max=1700, pivot=(0, -.01, 0)); return [gia_, ch]
@P('vetbui', elev=20, azim=0)
def f():   # ba đám bụi tiêu dẫn đường trên gờ đồng, mỗi đám một nút
    r = random.Random(6); out = []
    for k, (x, n, s) in enumerate(((-1.55, 9, .8), (-.70, 12, 1.0), (.12, 16, 1.25))): out.append(fuse(f'v{k}', [bi((x+r.uniform(-.20, .20), .010+.012*r.random(), r.uniform(-.050, .055)), r.uniform(.013, .026)*s, r.choice(('#6c5048', '#8c6c60', '#4c3a3c', '#e0c494')), 6, 4, (1.2, .6, 1)) for _ in range(n)], (x, 0, 0)))
    return out
@P('thiago', elev=26)
def f():   # thìa gỗ lớn; gốc ở lòng thìa, cán chếch lên về phía phải
    return sculpt('thia', [(lathe(curve([(0, -.075), (.16, -.060), (.255, .015), (.285, .050), (.262, .058)], 2)+[(.20, -.010), (0, -.040)], kz=.86), W1), ([cap((.255, .035, .0), (.62, .15, .05), .036, .040), cap((.62, .15, .05), (1.22, .36, .10), .040, .050)], wood('#d8a064', '#a87446')), (cap((1.05, .300, .085), (1.13, .328, .092), .0545), '#ee7060')], .0125, tris_max=1900)
@P('dehat', elev=20)
def f(): return sculpt('de', [(lathe([(0, 0), (.36, 0), (.36, .05), (.28, .09), (.28, .24), (.34, .28), (.34, .31), (0, .31)]), lambda P_, n: np.where((P_[:, 1] > .27)[:, None], hexrgb('#fffaf0'), hexrgb('#4a94b0'))), (ring((0, .30, 0), .335, .018), '#f4c25a')], .0135, tris_max=1100)
@P('g_khe', elev=8, azim=0)
def f():   # hình cho Kính Mờ Bếp: hạt tiêu nứt dưới vành nắp
    a = tieu(.20); setV(a, KB(K(V(a))+np.array((.22, .0, .06)))); d = shade('#c8683c', '#ffc48c')
    return [a, sculpt('vanh', [([ell((0, .235, 0), .62, .10, .16), ell((0, .33, -.03), .40, .09, .13)], d), (ball((0, .45, 0), .055), '#e8584c'), (ell((0, -.27, 0), .60, .085, .17), d)], .013, tris_max=1800)]
P.run()
