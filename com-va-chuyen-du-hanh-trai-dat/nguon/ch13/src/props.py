# đồ vật chương 13
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
from than import *
P = Props('/home/user/book/ch13/src/_raw/props')
def mau3(a, b, c): return lambda P, n: mix(mix(a, b, ss(n[:,1]+n[:,2]*.35, -.7, .35)), c, ss(n[:,1]*.8+n[:,2]*.5, .55, 1.1))
GOO = lambda P, n: mix(mix('#9a6644', '#dca878', ss(n[:,1]+n[:,2]*.3, -.4, .9)), '#8a5a40', ss(np.sin(P[:,1]*60+nz3(P*np.array([1,6,1]), 9)*2), .5, 1)*.3)
RED, BRASS, DEN = mau3('#c03c38', '#f0685a', '#ffb09c'), mau3('#c88430', '#ffcc60', '#fff2b8'), '#33304a'
def tam(name, V_, F_, col, pivot=None):
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def gio(name, M, pivot=None, hai=0, lat=False):      # giỏ lưới thành một nút; hai > 0: thêm mặt sau lùi chừng ấy
    V_, F_, C_ = list(M.V), [f[::-1] if lat else f for f in M.F], list(M.C)
    if hai: b = len(V_); V_ += [(x, y, z-hai) for x, y, z in V_]; F_ += [tuple(i+b for i in f[::-1]) for f in F_]; C_ += C_
    return tam(name, V_, F_, lambda P, n: np.array(C_), pivot)
def huong(M):      # lật mặt cho quay về phía máy quay (trên, trước)
    for i, f in enumerate(M.F):
        a, b, c = (np.array(M.V[k]) for k in f[:3])
        if np.cross(b-a, c-a) @ np.array([0, .3, 1]) < 0: M.F[i] = f[::-1]
    return M
# ── vảy hình thoi và lá cũ trên thân cây lớn ở khu a (thân R .50, đứng trong world.py)
R, HV, N = .50, .165, 12; HANG = [(j, .50+.27*(j-1)) for j in range(1, 8)]
@P('vay', azim=0, elev=4)
def f():      # nút v1..v7: từng hàng vảy thoi nổi; l1..l7: từng hàng lá cũ rủ
    out = []; q = np.random.default_rng(5)
    for j, y0 in HANG:
        V_, F_, C_ = [], [], []
        for row in (0, 1):
            y = y0+row*.135
            for k in range(N):
                a = 2*math.pi*(k+.5*(row ^ (j % 2)))/N
                if math.sin(a) < -.45: continue
                r0 = loe(y, R)+.012; p = lambda da, dy, dr: (math.cos(a+da)*(r0+dr), y+dy, math.sin(a+da)*(r0+dr)); w, h = math.pi/N*.92, .128; b = len(V_); s = .5+.5*(math.cos(a)*-.35+math.sin(a)*.8)
                V_ += [p(w, 0, -.01), p(0, h, -.01), p(-w, 0, -.01), p(0, -h, -.01), p(w*.62, 0, .028), p(0, h*.62, .028), p(-w*.62, 0, .028), p(0, -h*.62, .028), p(0, .018, .042)]; C_ += [tr('#6a5470', '#8c7474', s)]*4+[tr('#c89468', '#f4cc94', s)]*4+[tr('#f0c890', '#fff0c8', s)]
                F_ += [(b+i, b+4+i, b+4+(i+1) % 4, b+(i+1) % 4) for i in range(4)]+[(b+4+i, b+8, b+4+(i+1) % 4) for i in range(4)]
        out.append(tam(f'v{j}', V_, F_, lambda P, n, C_=C_: np.array(C_), pivot=(0, y0, 0)))
        L = Gio()
        for k in range(15):
            a = math.pi*(-.18+1.36*(k+q.uniform(.2, .8))/15); o = np.array([math.cos(a)*(R+.02), y0+.17+q.uniform(-.03, .03), math.sin(a)*(R+.02)]); d = np.array([math.cos(a)*.85, .35, math.sin(a)*.85]); la_kim(L, o, d, q.uniform(.34, .44), .030, 1.25, tr('#7c8a48', '#a8a050', q.random()), tr('#d8c070', '#e8a860', q.random()), 2)
        out.append(gio(f'l{j}', huong(L), pivot=(0, y0+.17, 0)))
    return out
# ── chuồn chuồn Mê-ga-neu-ra: đầu hướng +x, sải cánh .70 theo z. Nút: than, dau, b1, b2, b3, gan1..4, glassyC1..4 (1 trước +z, 2 trước -z, 3 sau +z, 4 sau -z)
TEAL = mau3('#1f6c80', '#3fb0a8', '#b4f0d0')
def bung_(P, n): k = mix(mix('#c8703c', '#f4b058', ss(n[:,1]+n[:,2]*.3, -.6, .6)), '#ffe4a0', ss(n[:,1], .6, 1)*.6); return mix(k, mix('#2c5c74', '#4a94a0', ss(n[:,1], -.3, .9)), ss(np.cos((P[:,0]+.048)*2*math.pi/.0475), .45, .75))
def canh(L, C, back, k, sau):      # một cánh: gốc ở (0,0), vươn theo +u; mép trước thẳng, mép sau cong, đầu tròn
    lead = lambda t: .012+.016*math.sin(math.pi*min(1, t*1.1))*(1 if not sau else .7); trail = lambda t: -C*((.28+.9*math.sin(math.pi*min(1, .12+.80*t))**.8) if not sau else (.55+.75*math.sin(math.pi*min(1, .22+.72*t))**.9))*(1-max(0, (t-.86)/.14)**2.2*.92)
    return lead, trail
def canhhai(k, goc, L, C, back, sau):
    sz = 1 if k % 2 else -1; lead, trail = canh(L, C, back, k, sau); q = lambda t, s, dy=0.: (goc[0]-back*t*L+(lead(t)+(trail(t)-lead(t))*s)*(1 if t > .02 else .5), goc[1]+dy+.018*math.sin(t*2.6), goc[2]+sz*t*L)
    V_, F_, C_ = [], [], []; nt, ns = 13, 4
    for side in (0, 1):
        b = len(V_)
        for i in range(nt+1):
            for s in range(ns+1): t = i/nt; V_.append(q(t, s/ns, -.0016*side)); C_.append(tr(tr('#ffe2a0', '#d8f8f4', min(1, t*2.2)), '#ffffff', .25) if t < .9 else tr('#d8f8f4', '#f8c890', (t-.9)*8))
        for i in range(nt):
            for s in range(ns): f = (b+i*(ns+1)+s, b+(i+1)*(ns+1)+s, b+(i+1)*(ns+1)+s+1, b+i*(ns+1)+s+1); F_.append(f if (side == 0) == (sz < 0) else f[::-1])
    mang = tam(f'glassyC{k}', V_, F_, lambda P, n: np.array(C_), pivot=goc)
    G = Gio(); cl = lambda v, t: tr('#7c4c34', '#d89450', .5+.5*v[1]); T = np.linspace(0, 1, 12)
    ong(G, [q(t, 0) for t in T], [.0062*(1-.5*t)+.0006 for t in T], cl, 5); ong(G, [q(t, 1) for t in T], [.0022]*12, cl, 3)
    for s, e in ((.22, .97), (.45, .95), (.70, .90)): ong(G, [q(t*e, s*(.55+.45*min(1, t*3))) for t in np.linspace(0, 1, 9)], [.0030*(1-.6*t)+.0006 for t in np.linspace(0, 1, 9)], cl, 3)
    for i in range(1, 15): t = i/15.2; u = .012*(1 if i % 2 else -1); ong(G, [q(t, .02), q(t+u*.5, .45), q(t+u, .98)], [.0016, .0015, .0011], cl, 3)
    ong(G, [q(.84, .05), q(.90, .07)], [.0075, .0060], '#a8503c', 5)      # đốm cánh
    return [mang, gio(f'gan{k}', G, pivot=goc, lat=True)]
@P('chuon', azim=35, elev=42)
def f():
    than = sculpt('than', [([ell((.008,.004,0), .050,.046,.040), ell((-.030,.010,0), .040,.038,.034), ell((.040,-.004,0), .024,.028,.028)], lambda P, n: mix(TEAL(P, n), '#ffe08c', ss(-np.abs(np.abs(P[:,2])-.022-.25*(P[:,0]-.0)), -.0065, -.0025)*ss(n[:,1], -.5, .2)*.9)),
        ([cap(a, b, .0052, .0040) for s in (-1, 1) for x in (.030, .004, -.024) for a, b in (((x,-.026,s*.022), (x+.022,-.046,s*.058)), ((x+.022,-.046,s*.058), (x+.010,-.086,s*.050)))], '#3c4c64')], .0052, tris_max=1300, clay_amp=.0004)
    dau = sculpt('dau', [(ell((.082,.002,0), .024,.026,.030), mau3('#3c9c94', '#7cd0b0', '#e0ffe0')), ([ell((.090,.014,s*.0225), .0235,.0250,.0205) for s in (-1,1)], mau3('#a83c48', '#e8705c', '#ffb48c')), ([ball((.1045,.024,s*.032), .0062) for s in (-1,1)], '#ffffff'), ([ell((.1085,.012,s*.0255), .0070,.0105,.0080) for s in (-1,1)], DEN), (tube([(.1045-.0016*abs(t)*1.5, -.0115+.0042*t*t, .0095*t) for t in np.linspace(-1,1,7)], .0022), '#7c3c3c')], .0038, tris_max=1200, clay_amp=.0002, pivot=(.056,.002,0))
    R_ = lambda x: .0185-.006*ss(-x, .05, .30)+.0045*math.sin(max(0, -x-.05)*12); X = (-.052, -.145, -.240, -.335); bs = []
    for i in range(3): a, b = X[i], X[i+1]; xs = np.linspace(a, b, 5); bs.append(sculpt(f'b{i+1}', [([cap((xs[j],.006,0), (xs[j+1],.006,0), float(R_(xs[j])), float(R_(xs[j+1]))) for j in range(4)]+([cap((b,.006,s*.006), (b-.034,.010,s*.014), .0060, .0025) for s in (-1,1)] if i == 2 else []), bung_)], .0050, tris_max=420, clay_amp=.0002, pivot=(a,.006,0)))
    w = [o for k, goc, L, C, back, sau in ((1,(.022,.036,.018),.332,.060,-.06,False), (2,(.022,.036,-.018),.332,.060,-.06,False), (3,(-.028,.034,.018),.300,.074,.16,True), (4,(-.028,.034,-.018),.300,.074,.16,True)) for o in canhhai(k, goc, L, C, back, sau)]
    return [than, dau]+bs+w
@P('ruoi', azim=30)
def f():      # côn trùng nhỏ. Nút than, canhA, canhB
    return [sculpt('than', [(ell((0,0,0), .030,.022,.022), mau3('#7c5c3c', '#c89850', '#ffe0a0')), (ball((.030,.004,0), .017), '#4c4860'), ([ball((.040,.010,s*.010), .0060) for s in (-1,1)], '#ffffff')], .0048, tris_max=420, clay_amp=0)]+[sculpt(k, [(ell((-.012,.030,s*.030), .020,.004,.034,(s*-28,0,0)), '#e4f8f8')], .0040, tris_max=200, clay_amp=0, pivot=(0,.016,s*.006)) for k, s in (('canhA',1), ('canhB',-1))]
@P('thuoc', azim=0, elev=6)
def f():      # thước gỗ 70 xăng-ti-mét của Lịch Nhỏ: nút de (nẹp), d1..d7 mỗi nấc 10 xăng-ti-mét
    return [sculpt('de', [(box((0,-.032,-.004), .362,.010,.012,.006), GOO), ([ball((s*.366,-.032,0), .017) for s in (-1,1)], RED)], .0060, tris_max=420, clay_amp=0)]+[sculpt(f'd{i+1}', [(box((-.30+.10*i,0,0), .0475,.030,.0095,.008), mau3('#f0b040', '#ffd868', '#fff4b8') if i % 2 == 0 else mau3('#e4dccc', '#fff8e8', '#ffffff')), ([box((-.35+.10*i+.010*k,.019-.005*(k != 5),.0100), .0014,.009+.005*(k == 5),.0022,.0010) for k in range(1,10)], '#5c4a58')], .0042, tris_max=620, clay_amp=0, pivot=(-.30+.10*i,0,0)) for i in range(7)]
@P('trung', azim=10, elev=30)
def f():      # ổ trứng lưỡng cư như hạt thạch. Nút glassyThach, hat
    r = np.random.default_rng(4); Q = [(.060*math.sqrt(i)*math.cos(i*2.4), .035+.030*r.random()+.03*max(0, 1-i/7), .046*math.sqrt(i)*math.sin(i*2.4)) for i in range(19)]
    return [sculpt('hat', [([ball(p, .0165) for p in Q], mau3('#3c4c5c', '#6c8c80', '#f0ffd8')), ([ball((p[0]-.008, p[1]+.012, p[2]+.011), .0045) for p in Q], '#ffffff')], .0062, tris_max=1100, clay_amp=0), sculpt('glassyThach', [([ball(p, .039) for p in Q], mau3('#a8ecdc', '#dcfff0', '#ffffff'))], .0100, tris_max=1100, clay_amp=0)]
@P('tranhca', azim=0, elev=4)
def f():      # tờ lịch của Lịch Nhỏ: hình chú cá vây khoẻ (Tích-ta-a-lích) ở chuyến trước. Nút khung, ca
    CA = lambda P, n: mix(mix('#4c8c84', '#8cc498', ss(n[:,1]*.7+n[:,2]*.4, -.4, .8)), '#f4e4b0', ss(-P[:,1]+.60+nz3(P,14)*.02, .0, .06)*.7)
    return [sculpt('khung', [(box((0,.60,0), .40,.27,.018,.016), mau3('#e8dcc8', '#fff8e8', '#ffffff')), (box((0,.86,.004), .415,.045,.026,.018), RED), ([ring((x,.90,.0), .028, .006, axis='x', n=14) for x in (-.24,0,.24)], BRASS), ([cap((s*.27,.36,-.02), (s*.33,.0,-.05), .020,.016) for s in (-1,1)]+[cap((0,.40,-.03), (0,.0,-.24), .018,.015)], GOO), ([tube([(x0+.030*i, y+.006*math.sin(i*2.1), .020) for i in range(6)], .005) for x0, y in ((-.34,.40), (.14,.42), (-.06,.385))], '#8cd0dc')], .0120, tris_max=1900, clay_amp=.0006),
        sculpt('ca', [([cap((.02,.605,.030), (-.24,.600,.030), .070,.022), ell((.10,.600,.030), .105,.068,.036), ell((.19,.590,.030), .060,.040,.028)], CA), ([ell((-.27,.612,.030), .050,.062,.014,(0,0,20)), cap((.05,.560,.045), (.085,.480,.055), .030,.016), ell((.10,.468,.056), .036,.014,.014), cap((-.13,.570,.042), (-.13,.505,.050), .020,.012), ell((-.118,.497,.050), .026,.011,.012)], mau3('#3c7c80', '#6cb49c', '#d8f0c0')), (ball((.150,.640,.052), .017), '#fff8d8'), (ball((.154,.641,.064), .0105), DEN), (ball((.151,.646,.073), .0042), '#ffffff'), (tube([(.150+.022*i, .580+.004*i*i*.5, .056) for i in range(4)], .0042), '#34505c')], .0076, tris_max=1900, clay_amp=.0004)]
# ── khu c: cây ngã, mô hình lát cắt đất
@P('caynga', azim=0, elev=6)
def f():      # cây già 3,3 m đứng trên gốc, tự nghiêng rồi ngã; gốc ở (0,0,0)
    G, M = Gio(), Gio(); q = np.random.default_rng(6); than_vay(G, (2.5, thang(0, 0, 0)), .20, 9, .115, sd=2)
    for i in range(6): a = i*1.05; ong(G, [(math.cos(a)*.12,.16,math.sin(a)*.12), (math.cos(a)*.34,.07,math.sin(a)*.30), (math.cos(a)*.54,-.03,math.sin(a)*.46)], [.085,.060,.020], lambda v, t: tr('#5a5470', '#b8a08c', .5+.5*v[1]), 6)
    for d in ((-.75,1,.15), (.72,1.05,-.2), (.05,1.1,.7)): nhanh(G, M, (0,2.46,0), d, .46, .13, 1, q, la=.50, nl=17, w=.036)
    return [gio('than', G, lat=True), gio('la', huong(M), hai=.006)]
RONG = .86; SAU = .20
def phien(name, y0, h, col, seed, voxel=.020, tr_=520, them=None):      # một lớp đất mép gợn, gốc ở đáy lớp
    r = np.random.default_rng(seed); L = [box((0,y0+h*.48,0), RONG,h*.46,SAU,.030)]+[ell((-RONG+.10+i*.19, y0+h*.90+r.uniform(-.008,.010), r.uniform(-.05,.05)), .13,.030,SAU*.9) for i in range(10)]; return sculpt(name, [(L, col)]+(them or []), voxel, tris_max=tr_, clay_amp=.0025, pivot=(0,y0,0))
def datmau(a, b, c, f=40, sd=1): return lambda P, n: mix(mix(a, b, ss(np.sin(P[:,1]*f+nz3(P, 3, sd)*2.2)+n[:,1]*.4, -.8, .9)), c, ss(nz3(P, 9, sd+3), .22, .5)*.8)
def cacthan(ten, la, K0, K1, K2, tr_=1900):      # chồng thân cây nằm ngang (gốc ở y .32, cao .42), màu theo giai đoạn
    def vo(P, n): a = np.arctan2(P[:,1]*6, P[:,2]*6); d = np.abs(((P[:,0]*9+nz3(P, 2)*.1) % 1)-.5)+np.abs(((P[:,1]*12+P[:,2]*9) % 1)-.5); return mix(mix(K0, K1, ss(n[:,1]+n[:,2]*.6, -.5, .9)), K2, ss(d, .55, .75)*.65)
    Lg = [cap((x0,y,z), (x1,y+dy,z+dz), q, q*.88) for x0, x1, y, dy, z, dz, q in ((-.80,.28,.405,.01,.10,.02,.082), (.80,-.10,.40,.02,-.06,.02,.080), (.42,.82,.41,0,.11,0,.074), (-.82,-.15,.545,.02,-.02,.05,.075), (.0,.80,.555,-.02,.09,-.03,.078), (-.55,.35,.665,-.01,.06,.0,.064), (.45,.78,.665,0,.05,0,.056))]
    return sculpt(ten, [(Lg, vo)]+la, .0165, tris_max=tr_, clay_amp=.0012, pivot=(0,.32,0))
@P('latcat', azim=0, elev=8)
def f():      # hộp kính lát cắt đất của Lịch Nhỏ. Nút khung, glassyKinh, day, cay, bunn, than, lop1..lop3
    khung = sculpt('khung', [([box((0,.07,0), 1.0,.07,.30,.030), box((0,1.50,0), .98,.040,.27,.024)]+[box((s*.93,.78,z), .042,.72,.040,.018) for s in (-1,1) for z in (-.22,.22)], GOO), (box((0,1.560,0), 1.01,.045,.30,.028), RED), ([ring((x,1.61,0), .045, .009, axis='x', n=14) for x in (-.6,-.2,.2,.6)]+[ball((s*.93,.14,.262), .022) for s in (-1,1)], BRASS), ([ell((s*.80,.0,z), .09,.05,.08) for s in (-1,1) for z in (-.18,.18)], RED)], .0200, tris_max=2400, clay_amp=.0008)
    LA = Gio(); q = np.random.default_rng(3)      # lá còn xanh vắt trên thân cây
    for i in range(9): tau(LA, (-.72+.18*i, .60+.05*(i % 3), .11), .9+.45*(i % 4), .30, .085, .55, .95, 7)
    cay = [cacthan('cay', [([ell((-.5+.25*i,.735,.03*(-1)**i), .12,.020,.09) for i in range(5)], mau3('#3c8c60', '#74c070', '#c8ec90'))], '#5c7c5c', '#9cc078', '#3c6450'), gio('la', huong(LA), pivot=(0,.32,0))]
    bunn = cacthan('bunn', [(box((0,.50,-.02), RONG*.97,.17,SAU*.72,.05), datmau('#5c4844', '#84685c', '#a08470', 30))], '#5c4440', '#94705c', '#4a3a40', 1300)
    r = np.random.default_rng(9); khoi_ = [box((-RONG+.095+.19*i, .43+.20*j+r.uniform(-.012,.012), r.uniform(-.012,.02)), .090,.098,SAU*.96,.030,(0,r.uniform(-5,5),r.uniform(-4,4))) for i in range(10) for j in range(2)]
    than = sculpt('than', [(khoi_, lambda P, n: mix(mix('#242636', '#3e4360', ss(n[:,1]*.6+n[:,2]*.2+nz3(P, 6)*.55, -.3, .7)), '#9ca8d0', ss(nz3(P*np.array([1,2.2,1]), 10, 3)+n[:,1]*.2, .46, .66)*.6))], .0170, tris_max=1700, clay_amp=.0015, pivot=(0,.32,0))
    return [khung, tam('glassyKinh', [(-.80,.95,.235), (-.62,.95,.235), (-.34,1.44,.235), (-.52,1.44,.235), (-.54,.95,.235), (-.49,.95,.235), (-.21,1.44,.235), (-.26,1.44,.235)], [(0,1,2,3), (4,5,6,7)], lambda P, n: mix('#f0fcff', '#ffffff', ss(P[:,1], .9, 1.4))), phien('day', .14, .18, datmau('#7088a4', '#a4b8cc', '#dce4ec', 46, 2), 1)]+cay+[bunn, than,
        phien('lop1', .74, .20, datmau('#8c6a58', '#b48c6c', '#d8b48c', 50, 4), 4), phien('lop2', .94, .20, datmau('#c89c64', '#e8c48c', '#fff0c8', 44, 6), 6), phien('lop3', 1.14, .22, datmau('#9c6448', '#c88c60', '#e8bc88', 52, 8), 8, them=[([ell((-.75+.17*i,1.345,.02*(-1)**i), .10,.026,.17) for i in range(10)], mau3('#4c8c58', '#84c070', '#d0ec98'))])]
@P('cucthan', azim=20)
def f(): return sculpt('cucthan', [([box((0,.10,0), .115,.085,.095,.030,(8,20,6)), box((.10,.075,.03), .065,.055,.060,.022,(-12,50,8)), box((-.095,.07,.04), .060,.055,.055,.020,(10,-30,-10))], lambda P, n: mix(mix('#282a3c', '#4c5274', ss(n[:,1]*.7+n[:,2]*.3+nz3(P, 9)*.4, -.3, .8)), '#d0dcf8', ss(n[:,1]*.6-n[:,0]*.5+n[:,2]*.4, .70, .98)*.8))], .0095, tris_max=900, clay_amp=.0008)
@P('bongden', azim=0, elev=6)
def f():      # bóng đèn trên đế gỗ, có dây. Nút de, glassyBong, loi
    return [sculpt('de', [(lathe(curve([(0,0), (.13,0), (.13,.035), (.07,.06), (.055,.13), (0,.13)], 3), n=28), GOO), (cyl((0,.125,0), (0,.185,0), .052,.050, n=24), BRASS)], .0085, tris_max=800, clay_amp=0), sculpt('loi', [(tube([(-.030,.18,0), (-.034,.27,0), (-.016,.30,0), (0,.262,0), (.016,.30,0), (.034,.27,0), (.030,.18,0)], .0070), '#ffcc60'), (ball((0,.285,0), .034), '#fff0a8')], .0060, tris_max=520, clay_amp=0), sculpt('glassyBong', [([ball((0,.29,0), .105), cap((0,.23,0), (0,.185,0), .070,.050)], mau3('#ffe8a8', '#fff8dc', '#ffffff'))], .0100, tris_max=520, clay_amp=0)]
@P('quatgio', azim=0, elev=4)
def f():      # tua-bin gió nhỏ. Nút tru, canh (quay quanh trục z)
    c = (0,.74,.055); return [sculpt('tru', [(lathe(curve([(0,0), (.12,0), (.12,.03), (.05,.05), (.030,.10), (.020,.72), (0,.74)], 3), n=24), mau3('#c8d8e4', '#f4fafc', '#ffffff')), (cap((0,.74,-.05), (0,.74,.03), .034,.030), mau3('#5a9cc0', '#8cc8e0', '#e0f8ff'))], .0085, tris_max=900, clay_amp=0), sculpt('canh', [(ball(c, .034), RED), ([cap((c[0]+math.cos(a)*.04, c[1]+math.sin(a)*.04, c[2]), (c[0]+math.cos(a)*.17, c[1]+math.sin(a)*.17, c[2]), .016,.026) for a in (math.pi/2, math.pi*7/6, math.pi*11/6)]+[cap((c[0]+math.cos(a)*.17, c[1]+math.sin(a)*.17, c[2]), (c[0]+math.cos(a)*.34, c[1]+math.sin(a)*.34, c[2]), .026,.007) for a in (math.pi/2, math.pi*7/6, math.pi*11/6)], mau3('#d8e4ec', '#ffffff', '#ffffff'))], .0085, tris_max=900, clay_amp=0, pivot=c)]
@P('tampin', azim=0, elev=10)
def f():      # tấm pin mặt trời nghiêng trên chân gỗ. Nút chan, tam
    M_ = rotm((38,0,0)); q = lambda x, y, z: tuple(np.array([0,.25,0])+M_ @ np.array([x,y,z])); return [sculpt('chan', [([cap((s*.16,0,.10), (s*.13,.24,-.02), .015,.013) for s in (-1,1)]+[cap((s*.16,0,-.13), (s*.13,.26,-.04), .015,.013) for s in (-1,1)], GOO)], .0075, tris_max=420, clay_amp=0), sculpt('tam', [(box(q(0,0,0), .27,.014,.18,.012,(38,0,0)), mau3('#dce4ec', '#ffffff', '#ffffff')), ([box(q(-.17+.17*i,.013,-.082+.164*j), .074,.008,.070,.007,(38,0,0)) for i in range(3) for j in range(2)], mau3('#2c5c9c', '#4c8cd0', '#a8dcff'))], .0075, tris_max=900, clay_amp=0)]
@P('tem')
def f():      # hình dán câu kết: cây thân vảy trên lớp than
    L = [cap((0,-.016,.016), (0,.014,.016), .0075,.0060), cap((0,.012,.016), (-.014,.026,.016), .0042,.0030), cap((0,.012,.016), (.014,.026,.016), .0042,.0030)]
    return sculpt('tem', [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.014), .049,.049, n=30), lambda P, n: np.where((P[:,1] < -.018)[:,None], hexrgb('#3c405c'), np.where((P[:,1] < -.008)[:,None], hexrgb('#b88c64'), mix('#a8dcc8', '#dcf4d8', ss(P[:,1], -.01, .04))))), (L, '#9a7460'), ([ell((x,y,.017), .012,.0075,.005,(0,0,a)) for x, y, a in ((-.020,.033,30), (-.008,.036,-20), (.008,.036,20), (.020,.033,-30), (-.026,.024,60), (.026,.024,-60), (0,.030,0))], '#4ca066')], .0030, tris_max=1100, clay_amp=0)
P.run()
