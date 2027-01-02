# đồ vật chương 9: Thuyền Cầu Vồng, áo phao, cá chuồn, bảng lệnh, ba thẻ lệnh, nút chạy, thùng bánh răng, sao thưởng, ô bước, mũi tên trên sàn, bánh răng quay, cánh quạt gió, hải âu, phao, cua
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch09/src/_raw/props', only=sys.argv[1:] and [a for a in sys.argv[1:] if a.isalnum()] or None)
KEM, LAM, NGOC, SAN, VANG, HONG, MAT = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#2f2836'
BAY = ['#f08a7c', '#f7ae72', '#f9d672', '#9fd08a', '#7ccbd0', '#7ea6dc', '#b59ad8']      # bảy màu cầu vồng, dịu
GO, GOD = '#d8ab78', '#a67a5a'
def Y(c, d, a=-.6, b=.7): return lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, a, b))
def nhe(name, parts, res=.6, pivot=None, goc=40, jitter=.010):      # khối nhẹ, không lưới dày
    obs = []
    for prims, col, *rr in parts:
        claylib.RES = max(.15, (rr[0] if rr else res)*.52); bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
def tam(name, V_, F_, col, two=False, smooth_=True):
    if two: n = len(V_); V_ = V_+V_; F_ = F_+[tuple(reversed([i+n for i in f])) for f in F_]
    me = bpy.data.meshes.new(name); me.from_pydata([B(v) for v in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0); vmat(ob, name)
    if smooth_: shade_smooth(ob)
    return ob
def gop(name, obs, pivot=None): o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name; (pivot is not None) and set_pivot(o, pivot); return o
def ong(pts, r, m=6, rs=None):
    def mesh(bm):
        Q = [np.array(p, float) for p in pts]; V_ = []; F_ = []; u = None
        for k, p in enumerate(Q):
            d = Q[min(k+1, len(Q)-1)]-Q[max(k-1, 0)]; d = d/np.linalg.norm(d); R = rs[k] if rs is not None else r
            if u is None: _, u, w = claylib._frame(d)
            u = u-d*(u@d); u /= np.linalg.norm(u); w = np.cross(d, u); V_ += [tuple(p+(u*math.cos(2*math.pi*i/m)+w*math.sin(2*math.pi*i/m))*R) for i in range(m)]
            if k: a = (k-1)*m; F_ += [(a+i, a+(i+1)%m, a+m+(i+1)%m, a+m+i) for i in range(m)]
        F_ += [tuple(range(m)), tuple(range(len(V_)-m, len(V_)))]; claylib._put(bm, V_, F_)
    return dict(mesh=mesh)
# ── Thuyền Cầu Vồng: mũi về +z, gốc ở mặt nước giữa thuyền. Bảy ván mạn là bảy màu, cánh buồm bảy dải
ZT = np.linspace(-1.62, 1.86, 27)
def nua(z):      # nửa bề ngang ở mép trên
    u = (z+1.62)/3.48; return .70*min(1., .74+.60*u)*(1-max(0., (u-.42)/.58)**2.5)**.72+.012
def mep(z): u = (z+1.62)/3.48; return .36+.10*abs(u-.36)**2*3.0+.30*max(0., u-.62)**1.6      # mép trên cong lên ở mũi
@P('thuyen')
def f():
    obs = []; N = 7
    def rib(z, k):      # k 0 = mép trên … 1 = đáy
        b, y1 = nua(z), mep(z); y0 = -.20+.16*max(0., (z-.9)/.96)**2; a = k*math.pi/2; return b*math.cos(a)**.62, y1+(y0-y1)*(k**.80)
    for s in (-1, 1):
        for i in range(N):
            V_ = []; F_ = []
            for z in ZT:
                x0, y0 = rib(z, i/N*.93); x1, y1 = rib(z, (i+1)/N*.93); g = .016 if z < 1.8 else .004; V_ += [(s*(x0+g*.2), y0, z), (s*(x1+g), y1, z)]
            n = len(ZT); F_ = [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(n-1)]; F_ = [f if s > 0 else tuple(reversed(f)) for f in F_]
            obs.append(tam('v', V_, F_, (lambda c: (lambda P, n: mix(mix(c, '#5a5480', np.full(len(P), .16)), mix(c, '#fffaf0', np.full(len(P), .22)), ss(P[:,1], -.18, .40))))(BAY[i])))
        V_ = []; F_ = []      # lòng thuyền
        for z in ZT:
            for k in (0, .34, .62): x, y = rib(z, k); V_.append((s*max(.004, x-.035), max(y-.004, .0), z))
            V_.append((0, .0, z))
        F_ = [(4*j+k, 4*j+k+1, 4*j+k+5, 4*j+k+4) for j in range(len(ZT)-1) for k in range(3)]; F_ = [tuple(reversed(f)) if s < 0 else f for f in F_]
        obs.append(tam('v', V_, F_, lambda P, n: mix('#bfa288', '#f6ecd8', ss(P[:,1], -.04, .30)), True))
    z0 = ZT[0]; V_ = []; F_ = []      # đuôi thuyền phẳng
    for k in np.linspace(0, .93, 8): x, y = rib(z0, k); V_ += [(-x-.012, y, z0), (x+.012, y, z0)]
    F_ = [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(7)]; obs.append(tam('v', V_, F_, lambda P, n: mix('#b07e5c', '#e0b078', ss(P[:,1], -.1, .4)), True))
    vien = [(s*nua(z), mep(z)+.008, z) for s in (1,) for z in ZT]; L = [(-x, y, z) for x, y, z in vien]
    th = [([ong(vien, .030, 6), ong(L, .030, 6), cap((-nua(z0),mep(z0)+.01,z0),(nua(z0),mep(z0)+.01,z0), .032)], Y('#fff6e2', '#d8b48c'), .5),
        ([cap((0,-.05,1.84),(0,.66,1.90), .050,.046), ell((0,.70,1.89), .070,.070,.070)], Y(VANG, '#c88a3c'), .6),
        ([box((0,.155,-1.02), .55,.022,.17,.01), box((0,.14,1.06), .40,.020,.11,.01)], Y('#e8bc84', GOD), .5),
        ([box((0,.055,-1.02), .46,.06,.10,.01)], GOD, .4),
        ([box((x,.010,-.05), .065,.010,1.25,.004) for x in (-.32,-.16,0,.16,.32)], Y('#e6c08c', '#a67a5a'), .3),
        ([cap((0,.0,.86),(0,2.12,.86), .034,.024), cap((0,.985,.92),(0,1.01,-.66), .020,.018), cap((0,1.94,.90),(0,2.02,.10), .016,.014)], Y('#6cb0c4', '#3c7c9c'), .5),
        ([ell((0,2.15,.86), .040,.040,.040)], VANG, .5),
        # bánh lái và cần lái
        ([box((0,.10,-1.69), .018,.30,.085,.006)], Y('#8ccad0', LAM), .4), ([cap((0,.42,-1.70),(0,.44,-1.28), .020,.016)], Y('#c89a6c', '#8e6656'), .5),
        # dây thừng cuộn và đèn bão ở mũi
        ([ring((0,.030+.024*k,1.06+.0), .105-.01*k, .016, 'y') for k in range(3)], Y('#f2dcae', '#b8946a'), .45) if 0 else ([ring((.16,.185+.024*k,1.06), .085-.008*k, .014, 'y') for k in range(3)], Y('#f2dcae', '#b8946a'), .45)]
    obs.append(nhe('v', th))
    # mắt thuyền hiền
    for s in (-1, 1):
        z = 1.34; x, y = rib(z, .18); d = (rib(1.24,.18)[0]-rib(1.44,.18)[0])/.2; obs.append(nhe('v', [([ell((s*(x+.018), y, z), .022,.066,.078, (0, s*math.degrees(math.atan(d)),0))], KEM), ([ell((s*(x+.034), y-.004, z+.012), .014,.040,.044, (0, s*math.degrees(math.atan(d)),0))], MAT), ([ell((s*(x+.046), y+.014, z+.026), .008,.014,.014)], '#ffffff')], .6))
    # buồm bảy dải đứng, căng gió
    V_ = []; F_ = []; n = 29; m = 8; C = []
    for i in range(n):
        u = i/(n-1); z = .83-1.42*u; top = 1.90+.085*u-.10*u*u*2; 
        for j in range(m): v = j/(m-1); V_.append((-.05-.17*math.sin(math.pi*min(1, u*1.02))*math.sin(math.pi*(.12+.80*v)), 1.02-.01*u+(top-1.02)*v*(1-.52*u**1.5), z))
    F_ = [(i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(n-1) for j in range(m-1)]
    def cb(P, n_):
        k = np.clip(((.83-P[:,2])/1.42*7).astype(int), 0, 6); c = np.array([hexrgb(q) for q in BAY])[k]; return mix(c, '#fffaf0', .16+.18*ss(n_[:,1], -.2, .5)) if 0 else c*(1-.20)+hexrgb('#fffaf0')*.20
    sb = []
    for k in range(7):      # mỗi dải một tấm để màu sắc nét
        ff = [f for q, f in enumerate(F_) if (q//(m-1))//4 == k]; ix = sorted({i for f in ff for i in f}); mp = {a: b for b, a in enumerate(ix)}
        sb.append(tam('buom', [V_[i] for i in ix], [tuple(mp[i] for i in f) for f in ff], (lambda c: (lambda P, n: mix(mix(c, '#6a6490', np.full(len(P), .10)), mix(c, '#fffaf0', np.full(len(P), .24)), ss(P[:,1], 1.0, 1.8))))(BAY[k]), True))
    sb.append(nhe('buom', [([ong([V_[i*m+m-1] for i in range(n)], .014, 5), ong([V_[i] for i in range(m*(n-1), m*n)], .012, 5)], KEM, .4)]))
    co = tam('co', [(0,2.13,.86),(0,2.06,.44),(0,1.98,.86)], [(0,1,2)], SAN, True)
    return [gop('vo', obs), gop('buom', sb, (0,1.0,.86)), gop('co', [co], (0,2.05,.86))]
# ── áo phao của Cốm: gốc ở khớp thân (cao .484 m), mặt trước +z
def ao(R, y0, y1, mau, d=.032, tam_=(0, .018)):      # một tấm phồng: R(θ) -> (rx, rz); θ 0 là phía trước
    def g(t0, t1, ya, yb, nu=9, nv=9, mui=3):
        V_ = []
        for i in range(nu):
            u = i/(nu-1); t = math.radians(t0+(t1-t0)*u)
            for j in range(nv):
                v = j/(nv-1); a = ya(u) if callable(ya) else ya; b = yb(u) if callable(yb) else yb; y = a+(b-a)*v; e = (1-(2*u-1)**6)*(1-(2*v-1)**6); q = .78+.22*abs(math.sin(math.pi*mui*v)); rx, rz, cz = R(y); k = d*e*q; V_.append((math.sin(t)*(rx+k), y, cz+math.cos(t)*(rz+k)))
        return V_, [(i*nv+j, (i+1)*nv+j, (i+1)*nv+j+1, i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]
    return g
@P('aophao')
def f():
    O = .484; cam = lambda P, n: mix('#e88a52', '#ffc08a', ss(n[:,1]*.6+n[:,2]*.5+P[:,1]*2, -.5, .8))
    def R(y): y += O; return .128+.05*max(0., .50-y), (.118 if y < .60 else .118-.35*(y-.60))+.03*max(0., .50-y), .018
    g = ao(R, 0, 0, cam); obs = []
    for a, b, ya, yb in ((5, 62, .440, lambda u: .612+.020*math.sin(u*3)), (-62, -5, .440, lambda u: .612+.020*math.sin(u*3)), (118, 242, .440, .622), (62, 118, .440, .545), (-118, -62, .440, .545)):
        V_, F_ = g(a, b, ya-O, (lambda u, yb=yb: yb(u)-O) if callable(yb) else yb-O); obs.append(tam('ao', V_, F_, cam))
    th = []
    for s in (-1, 1): th.append(([ong([(s*.070,.108,.128),(s*.078,.150,.100),(s*.078,.178,.050),(s*.076,.180,.005),(s*.074,.158,-.050),(s*.070,.118,-.086)], .024, 7)], cam, .6))
    E = lambda y, k=.040, n=25: [(math.sin(t)*(R(y)[0]+k), y, .018+math.cos(t)*(R(y)[1]+k)) for t in np.linspace(0, 2*math.pi, n)]
    th += [([ong(E(.016, .034), .0125, 5)], LAM, .5), ([box((0,.016,.172+.006), .030,.020,.010,.005)], VANG, .5)]
    th += [([box((s*.072,.078,.150), .026,.007,.006,.003, (0,s*24,0))], KEM, .5) for s in (-1, 1)]
    th += [([cap((-.060,.060,.152),(-.060,.026,.160), .0035), ell((-.060,.018,.168), .010,.008,.014)], '#fff0b0', .5)]
    return gop('ao', obs+[nhe('ao', th)])
# ── phao cổ của Ông Rùa: gốc ở khớp thân (cao .157 m)
@P('aorua')
def f():
    O = .157; c = lambda P, n: mix('#e0a040', '#ffe08a', ss(n[:,1]*.6+n[:,2]*.5, -.5, .8))
    pts = curve([(-.072,.270,.212),(-.098,.345,.208),(-.122,.418,.168),(-.140,.462,.075),(-.112,.486,-.062),(0,.494,-.118),(.112,.486,-.062),(.140,.462,.075),(.122,.418,.168),(.098,.345,.208),(.072,.270,.212)], 3); pts = [(x, y-O, z) for x, y, z in pts]
    n = len(pts); rs = [.046-.012*math.sin(math.pi*i/(n-1)) for i in range(n)]
    return nhe('ao', [([ong(pts, 0, 9, rs)], c, 1), ([ong([(-.10,.300-O,.245),(0,.298-O,.258),(.10,.300-O,.245)], .012, 5)], LAM, .5), ([box((0,.298-O,.262), .026,.018,.010,.004)], KEM, .5), ([ell((s*.088,.318-O,.248), .026,.008,.010, (0,0,0)) for s in (-1,1)], KEM, .5)])
# ── cá chuồn: mũi +x, vây như cánh 'vT' 'vP', đuôi 'duoi'
@P('cachuon')
def f():
    c = lambda P, n: mix('#f4fbfa', '#5a9ccc', ss(P[:,1]+n[:,1]*.03, -.012, .034))
    b = sculpt('than', [([ell((0,0,0), .175,.046,.040), ell((.11,.003,0), .070,.042,.037)], c), ([ell((.128,.013,s*.034), .017,.018,.008) for s in (-1,1)], KEM), ([ell((.132,.013,s*.040), .011,.013,.006) for s in (-1,1)], MAT), ([ell((.108,-.012,s*.036), .012,.008,.005) for s in (-1,1)], '#f7a8a8'), ([ell((-.05,.046,0), .050,.016,.005,(0,0,-8))], '#8fd0e0')], .0062, tris_max=900, clay_amp=0)
    vay = lambda P, n: mix('#6cb4d8', '#eafaf8', ss(np.sin(np.arctan2(P[:,0]-.06, np.abs(P[:,2])-.02)*22), .1, .8)*.75)
    def canh(s, nm):
        V_ = []; F_ = []; n = 9
        for i in range(n):
            a = math.radians(-8+66*i/(n-1)); L = .26*(1-.25*abs(i/(n-1)-.35)); V_ += [(.062-.02*i/(n-1), .016, s*.030), (.060-math.sin(a)*L*.95, .030+.035*math.sin(i/(n-1)*3.1), s*(.030+math.cos(a)*L))]
        F_ = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)]; return gop(nm, [tam(nm, V_, F_, vay, True)], (.05,.016,s*.030))
    d = tam('duoi', [(-.16,.006,0),(-.262,.088,0),(-.220,.008,0),(-.290,-.098,0),(-.16,-.008,0)], [(0,1,2),(2,3,4),(0,2,4)], '#6cb4d8', True, False)
    return [b, canh(1, 'vP'), canh(-1, 'vT'), gop('duoi', [d], (-.155,0,0))]
# ── bảng lệnh: gốc giữa chân bảng; ba ô ở y 1.20, khay thẻ ở y .66
@P('banglenh')
def f():
    o = [nhe('bang', [([box((0,.93,0), .90,.545,.030,.05)], Y('#8ccac4', '#4f9a98'), .8), ([box((0,.93,.020), .845,.49,.022,.04)], '#fff6e2', .8),
        ([box((-.78,.42,-.05), .035,.42,.030,.01), box((.78,.42,-.05), .035,.42,.030,.01)], Y('#c89a6c', '#8e6656'), .5), ([box((s*.78,.020,.02), .07,.020,.17,.01) for s in (-1,1)], GOD, .5),
        ([box((0,.462,.085), .80,.016,.070,.006), box((0,.495,.150), .80,.030,.010,.005)], Y('#e0b078', GOD), .5),
        ([box((x,1.16,.044), .222,.222,.008,.03) for x in (-.54,0,.54)], '#d4ebe4', .7), ([box((x,1.16,.049), .190,.190,.008,.025) for x in (-.54,0,.54)], '#f2fbf6', .7),
        ([extr([(-.045,-.045),(.030,0),(-.045,.045)], .010, (x,1.16,.058)) for x in (-.27,.27)], SAN, .5),
        ([ell((s*.90,1.475,0), .040,.040,.040) for s in (-1,1)], VANG, .5)])]
    for i, x in enumerate((-.54, 0, .54)): o.append(nhe('bang', [([cyl((x,1.425,.030),(x,1.425,.060), .050)], [SAN, '#5a9cb4', '#e0a23c'][i], .5)])); o.append(chu('bang', str(i+1), .088, .008, (x,1.396,.060), KEM))
    return gop('bang', o)
# ── ba thẻ lệnh .36 m, gốc giữa thẻ, mặt +z
def the(nen, vien, ve): return gop('the', [nhe('the', [([box((0,0,0), .180,.180,.012,.030)], Y(vien, mix_('#5a5480', vien, .7)), .8), ([box((0,0,.0085), .160,.160,.010,.024)], nen, .8)])]+ve)
def mix_(a, b, t): v = np.asarray(mix(a, b, np.array([t]))).ravel()[:3]; return '#%02x%02x%02x' % tuple(int(round(float(q)*255)) for q in np.clip(v, 0, 1))
def chan_(x, y, s, col, z=.021): return [([ell((x,y,z), .018*s,.027*s,.004), *[ell((x+(k-1)*.014*s, y+.034*s-.004*abs(k-1)*s, z), .0062*s,.0075*s,.004) for k in range(3)]], col, .5)]
@P('thetien')
def f():      # tiến 2 bước: mũi tên thẳng lên, số 2
    return the('#fff4dc', SAN, [nhe('the', [([extr([(-.022,-.115),(.022,-.115),(.022,.020),(.060,.020),(0,.105),(-.060,.020),(-.022,.020)], .012, (-.060,0,.022))], SAN, .6)]), chu('the', '2', .190, .012, (.078,-.062,.020), '#e06a54')])
@P('there')
def f():      # rẽ phải: mũi tên cong sang phải
    a = [(-.070+.088*(1-math.cos(t)), -.020+.088*math.sin(t)) for t in np.linspace(0, math.pi/2, 9)]; w = .021
    out = [(-.070-w, -.115), (-.070+w, -.115)]+[(-.070+w+(.088-w)*(1-math.cos(t)), -.020+(.088-w)*math.sin(t)) for t in np.linspace(0, math.pi/2, 9)]+[(.040,.068-w),(.040,.068-.058),(.118,.068),(.040,.068+.058),(.040,.068+w)]+[(-.070-w+(.088+w)*(1-math.cos(t)), -.020+(.088+w)*math.sin(t)) for t in np.linspace(math.pi/2, 0, 9)]
    def khoi(bm):
        V_ = [(x,y,.016) for x,y in out]+[(x,y,.029) for x,y in out]; n = len(out); claylib._put(bm, V_, [tuple(range(n, 2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
    return the('#eafaf6', '#4a98a8', [nhe('the', [([dict(mesh=khoi)], '#3c8ca0', .6)])])
@P('thesao')
def f():      # nhặt sao: bàn tay robot nâng ngôi sao
    return the('#fff8dc', '#e8aa3c', [nhe('the', [([extr(star(.082,.042), .014, (0,.036,.022))], lambda P, n: mix('#f2a83a', '#ffdc6c', ss(P[:,1], -.04, .10)), .6), ([tube([(-.085,-.045,.022),(-.070,-.098,.022),(0,-.118,.022),(.070,-.098,.022),(.085,-.045,.022)], .0125)], '#5a80a8', .8), ([ell((-.085,-.042,.022), .018,.018,.010), ell((.085,-.042,.022), .018,.018,.010)], '#7ca4c8', .6)])])
# ── nút chạy
@P('nutchay')
def f():
    de = nhe('de', [([lathe([(0,0),(.15,0),(.15,.025),(.060,.05),(.050,.40),(.11,.44),(.135,.47),(.135,.50),(0,.50)], (0,0,0))], Y('#8ccac4', '#4f9a98'), .8), ([ring((0,.50,0), .118, .016, 'y')], KEM, .7)])
    def tg(bm): claylib._put(bm, [(-.026,.583,.036),(-.026,.583,-.036),(.044,.583,0),(-.026,.560,.036),(-.026,.560,-.036),(.044,.560,0)], [(0,1,2),(0,1,4,3),(1,2,5,4),(2,0,3,5)])
    return [de, nhe('nut', [([lathe(curve([(0,.49),(.098,.49),(.100,.53),(.080,.568),(0,.575)],3), (0,0,0))], Y('#f47c68', '#c8503c'), .9), ([dict(mesh=tg)], KEM, .6)], pivot=(0,.49,0))]
# ── thùng bánh răng: 'nap' bánh răng nhô lên
@P('thung')
def f():
    s = .27; t = [([box((0,.26,0), s-.02,.24,s-.02,.01)], Y('#e0b47c', '#b08458'), .5)]
    for a in (-1, 1): t += [([box((0,.05,a*s), s,.045,.018,.008), box((0,.46,a*s), s,.045,.018,.008), box((a*(s-.04),.255,a*0+s), .035,.17,.016,.006), box((a*(s-.04),.255,-s), .035,.17,.016,.006)], Y('#f0c890', GOD), .5), ([box((a*s,.05,0), .018,.045,s,.008), box((a*s,.46,0), .018,.045,s,.008)], Y('#f0c890', GOD), .5)]
    t += [([cap((-.19,.10,s+.004),(.19,.42,s+.004), .022)], GOD, .4)]
    gr = lambda c, R, x, y, z, rz: ([extr(gear(R, R*.78, 9), .05, (x,y,z), (rz,0,12))], Y(c, mix_('#5a5480', c, .7)), .6)
    r = [gr('#7ccbd0', .125, -.10, .53, .04, -50), gr('#f9c862', .105, .12, .54, -.05, -64), gr('#f0826c', .085, .06, .58, .12, -40)]
    return [nhe('hop', t), nhe('rang', r, pivot=(0,.48,0))]
# ── bánh răng lăn ra, sao choáng quanh đầu
@P('rangle')
def f(): return nhe('r', [([extr([p for p in gear(.085,.064,9)], .040, (0,0,0))], Y('#f9c862', '#c08a3c'), .6), ([cyl((0,0,-.024),(0,0,.024), .028)], KEM, .5)])
@P('choang')
def f(): return nhe('c', [([extr(star(.050,.022), .016, (.20*math.cos(a),.0+.02*math.sin(2*a),.20*math.sin(a)), (0,90-math.degrees(a),0))], c, .6) for a, c in zip(np.arange(5)*2*math.pi/5, [VANG, SAN, '#8cd0d8', VANG, HONG])])
# ── sao thưởng
@P('saothuong')
def f(): return sculpt('sao', [([extr(star(.135,.072), .050, (0,.125,0))], lambda P, n: mix('#f0a034', '#ffe07a', ss(P[:,1]+n[:,2]*.03, .03, .24))), ([ell((s*.030,.128,.031), .010,.014,.006) for s in (-1,1)], MAT), ([ell((s*.052,.106,.029), .012,.008,.005) for s in (-1,1)], '#f78c7c')], .0068, tris_max=900, clay_amp=0)
# ── ô bước phát sáng: số 1, số 2
def o_(so, c): return gop('o', [nhe('o', [([box((0,.008,0), .340,.008,.340,.03)], c, .5), ([box((0,.012,0), .295,.008,.295,.025)], '#fffbe8', .5)])]+[nam(chu('o', so, .40, .012, (0,-.135,0), c))])
def nam(ob):      # chữ nằm ngửa trên sàn, đầu chữ quay vào trong
    Q = K(V(ob)); setV(ob, KB(np.stack([Q[:,0], .024+Q[:,2]*1.0, -Q[:,1]], 1))); ob.data.update(); return ob
@P('o1')
def f(): return o_('1', '#f0826c')
@P('o2')
def f(): return o_('2', '#f0826c')
def muiten(name, poly, c): 
    def khoi(bm):
        n = len(poly); V_ = [(x,.006,z) for x,z in poly]+[(x,.024,z) for x,z in poly]; claylib._put(bm, V_, [tuple(range(n, 2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)])
    return nhe(name, [([dict(mesh=khoi)], c, .6)])
@P('muire')
def f():      # mũi tên rẽ phải nằm trên ô: từ dưới lên rồi sang phải (+x)
    w = .045; C = lambda R, A: [(-.14+.15*1.0-.15*0+(-(R)*math.cos(t)), .14-.0-(0)+(-(R)*math.sin(t))+.02) for t in A]; A = np.linspace(0, math.pi/2, 9)
    p = [(-.14-w, .28), (-.14+w, .28)]+[(.01-(.15-w)*math.cos(t), .11-(.15-w)*math.sin(t)) for t in A]+[(.10,-.04+w),(.10,-.04+.12),(.27,-.04),(.10,-.04-.12),(.10,-.04-w)]+[(.01-(.15+w)*math.cos(t), .11-(.15+w)*math.sin(t)) for t in A[::-1]]
    return [nhe('o', [([box((0,.004,0), .340,.005,.340,.03)], '#4a98a8', .5), ([box((0,.006,0), .300,.005,.300,.025)], '#eafaf6', .5)]), muiten('mt', p, '#3c8ca0')]
# ── bánh răng trên tường: tâm ở gốc, quay quanh z
def rang(R, n, c, lo): return nhe('r', [([extr(gear(R, R*.83, n), .07, (0,0,0))], Y(c, mix_('#5a5480', c, .72)), .7), ([ring((0,0,.036), R*.52, R*.055, 'z')], mix_(c, '#fffaf0', .6), .6), ([cyl((0,0,-.02),(0,0,.055), R*.16)], KEM, .6), ([ell((R*.34*math.cos(a), R*.34*math.sin(a), .034), R*.085,R*.085,.008) for a in np.arange(4)*math.pi/2+.4], lo, .5)])
@P('rang1')
def f(): return rang(.34, 14, '#7ccbd0', '#4a8ca0')
@P('rang2')
def f(): return rang(.245, 10, '#f9c862', '#b8823c')
@P('rang3')
def f(): return rang(.19, 8, '#f0937c', '#b0584c')
# ── cánh quạt gió bốn cánh vải, tâm ở gốc, quay quanh z
@P('canhgio')
def f():
    o = [nhe('q', [([cap((0,0,0),(.92*math.cos(a),.92*math.sin(a),0), .024,.016) for a in np.arange(4)*math.pi/2], Y('#fff6e2', '#c8a888'), .4), ([ell((0,0,.03), .075,.075,.06)], SAN, .6)])]
    for k in range(4):
        a = k*math.pi/2; d, e = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)]); q = lambda u, v, z: (*(d*u+e*v), z); o.append(tam('q', [q(.20,.01,.02), q(.90,.01,.02), q(.86,.30,-.05), q(.26,.24,-.05)], [(0,1,2,3)], ['#fff2dc','#8ccad0','#fff2dc','#f7c08c'][k], True, False))
    return gop('q', o)
@P('haiau')
def f():      # hải âu sải cánh, bay về +x
    t = sculpt('than', [([ell((0,0,0), .145, .062, .060), ell((.135,.042,0), .055, .050, .048), ell((-.150,.010,0), .062, .018, .050)], Y('#ffffff', '#c4d4e8')), ([cap((.180,.036,0),(.225,.026,0), .016,.005)], '#f6a83c'), ([ell((.155,.055,s*.042), .009, .010, .005) for s in (-1,1)], MAT)], .0085, tris_max=700, clay_amp=0)
    return [t]+[sculpt(n, [([ell((-.005,.025,s*.130), .070,.014,.110,(s*-10,0,0)), ell((-.045,.030,s*.285), .050,.011,.125,(s*6,s*18,0))], lambda P, n_: mix('#ffffff', '#7c8cac', ss(np.abs(P[:,2]), .30, .36)))], .0085, tris_max=380, clay_amp=0, pivot=(0,.018,s*.045)) for s, n in ((1,'cT'), (-1,'cP'))]
@P('haiaudau')
def f(): return sculpt('than', [([ell((0,.155,0), .120,.062,.058,(0,0,10)), ell((.105,.225,0), .048,.046,.042), cap((.07,.17,0),(.10,.215,0), .045,.036)], Y('#ffffff', '#c4d4e8')), ([ell((-.055,.175,s*.030), .105,.040,.030,(0,0,8)) for s in (-1,1)], Y('#a4b4d0', '#7c8cac')), ([ell((-.165,.150,0), .045,.014,.022)], '#5c6a88'), ([cap((.145,.220,0),(.190,.208,0), .013,.005)], '#f6a83c'), ([ell((.122,.236,s*.036), .008,.009,.005) for s in (-1,1)], MAT), ([cap((.01,.11,s*.022),(.01,.004,s*.024), .007) for s in (-1,1)]+[ell((.022,.006,s*.024), .022,.005,.014) for s in (-1,1)], '#f6a83c')], .0078, tris_max=800, clay_amp=0)
@P('phaonoi')
def f(): return nhe('p', [([lathe(curve([(0,-.16),(.20,-.12),(.25,.0),(.20,.09),(.07,.13),(.055,.42),(0,.44)],3), (0,0,0))], lambda P, n: mix('#f08a7c', KEM, ((P[:,1] > .17)&(P[:,1] < .30))*1.), .8), ([ell((0,.48,0), .050,.055,.050)], VANG, .6), ([ring((0,.02,0), .245, .022, 'y')], KEM, .7)])
# ── bàn đá nhỏ không cần; cọc treo áo ở bến đảo nằm trong world
@P('cua')
def f():
    C = '#f0805c'; b = [sculpt('than', [([ell((0,.085,0), .115,.066,.085)], Y('#f8906c', '#c84c40')), ([cap((s*.07,.06,z),(s*.17,.085,z*1.3), .013,.011) for s in (-1,1) for z in (-.045,0,.045)]+[cap((s*.17,.085,z*1.3),(s*.205,.006,z*1.5), .011,.006) for s in (-1,1) for z in (-.045,0,.045)], '#e0604c'), ([cap((s*.036,.13,.045),(s*.040,.175,.055), .008) for s in (-1,1)], C), ([ell((s*.040,.185,.058), .021,.022,.019) for s in (-1,1)], KEM), ([ell((s*.040,.186,.073), .010,.012,.007) for s in (-1,1)], MAT)], .0078, tris_max=1000, clay_amp=0)]
    for s, n in ((-1,'cT'), (1,'cP')): b.append(sculpt(n, [([cap((s*.09,.08,.05),(s*.155,.125,.085), .014,.013), ell((s*.175,.165,.090), .040,.046,.026,(0,0,s*-20)), ell((s*.150,.205,.090), .014,.026,.014,(0,0,s*22))], Y('#f8906c', '#c84c40'))], .0078, tris_max=340, clay_amp=0, pivot=(s*.09,.08,.05)))
    return b
P.run()
