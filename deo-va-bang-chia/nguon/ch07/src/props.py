# đồ vật chương 7: lều một cột (lều cao, lều thấp, vải sập, khối vải trùm từng người), cột gãy, nấm, tổ chim, bác gấu, bánh xe tuần, nhật ký treo dây có vạch, tờ lịch tuần, chữ KHÒ
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch07/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, GODAM, CHI = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a8785c', '#4c4658'
V0, V1, V2, LOT = '#fffdf6', '#ffe2a4', '#f58c76', '#fff4dc'      # vải kem, sọc vàng nhạt, viền san hô, mặt trong
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.012):
    obs = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; hole = any('rib' in p for p in flat([prims])); hole or bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
bong = lambda a, b: (lambda Q, n: mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)))
def bang(c, w, h, col, z=.0015): return (box((c[0],c[1],c[2]), w/2, h/2, z, .001), col)
def hai(name, f, us, vs, col, lot):      # tấm vải hai mặt
    return [grid(name+'n', f, us, vs, col, wrap=False, jitter=.008), grid(name+'t', lambda U, V: f(U, V)*np.array([.985,.992,.985]), us, vs, lot, wrap=False, jitter=.008, flip=True)]
def mauvai(goc_, ban, y1):      # sọc theo múi, viền san hô ở mép
    def f(P, n):
        a = np.arctan2(P[:,0]/ban[0], P[:,2]/ban[1]); s = ss(np.sin(a*goc_), -.10, .10); c = mix(V0, V1, s); c = mix(c, '#ecc89c', ss(-n[:,1]*.4-n[:,0]*.5, .0, .9)*.25); return mix(c, '#ffffff', ss(n[:,1]*.5-n[:,0]*.4+n[:,2]*.4, .4, 1)*.35)
    return f
# ── lều cao: gốc ở chân cột, đỉnh y 1.55; mặt trước vén mở
H, RX, RZ, MO = 1.55, 1.62, 1.18, 60
@P('leu')
def f():
    A0, A1 = math.radians(MO), math.radians(360-MO)
    def F(U, T):
        a = A0+(A1-A0)*U; fold = 1+.040*np.cos(a*18)*T; r = (.045+.955*T**1.12)*fold; y = H*(1-T**1.02)+.012; y = np.where(T > .97, .012+.02*np.cos(a*18), y); return np.stack([RX*r*np.sin(a), y, RZ*r*np.cos(a)], 1)
    us, vs = np.linspace(0, 1, 73), [0,.06,.15,.27,.40,.54,.68,.81,.90,.905,1]
    def mau(P, n): c = mauvai(9, (RX,RZ), 0)(P, n); return mix(c, V2, ss(-P[:,1], -.165, -.150))
    vai = hai('v', F, us, vs, mau, lambda P, n: mix(LOT, '#fbe4b8', ss(-P[:,1], -.9, .2)*.6))
    mep = []
    for s in (0, 1):      # hai mép vén cuộn lại, buộc nơ
        q = [F(np.array([float(s)]), np.array([t]))[0] for t in (.02,.12,.26,.42,.58,.74,.90,1.0)]; q = [np.array(p)+np.array([(1 if s else -1)*-.02,0,.035]) for p in q]; mep.append((tube([tuple(p) for p in q], .052), bong('#f0cf9c', V0)))
        m = q[4]; mep.append(([ell(tuple(m+np.array([0,0,.03])), .066,.05,.062), ell(tuple(m+np.array([-.06,-.05,.07])), .035,.07,.02,(0,0,-24)), ell(tuple(m+np.array([.06,-.05,.07])), .035,.07,.02,(0,0,24))], V2))
    dinh = [([ell((0,H+.015,0), .115,.055,.105), ell((0,H+.075,0), .045,.045,.045)], bong('#e06c58', '#f8a690')), (extr([(0,0),(.26,.085),(0,.17)], .012, (.02,H+.13,0)), VANG), (cyl((0,H+.05,0),(0,H+.32,0), .012), KEM)]
    day = []
    for a in (75, 125, 235, 285): r = math.radians(a); p = (RX*math.sin(r)*.86, .30, RZ*math.cos(r)*.86); g = (RX*math.sin(r)*1.22, .02, RZ*math.cos(r)*1.20); day.append((cap(p, g, .008), '#fff2dc')); day.append((cap((g[0],-.02,g[2]),(g[0]*1.02,.10,g[2]), .020), GODAM))
    va = [bang((0,0,0), .01, .01, V2)]
    return fuse('leu', vai+[nhe('p', mep+dinh+day, .5)])
@P('cot')
def f():      # cột lều gỗ, gãy làm đôi: duoi, tren (tâm xoay ở chỗ gãy)
    g = wood('#c49464', '#8e6656', 30, 1); rang = lambda y, s: [cap((x,y,z),(x*1.05,y+s*h,z*1.05), .014, .002) for x, z, h in ((-.02,.01,.10),(.015,.02,.07),(.02,-.015,.11),(-.01,-.02,.06))]
    return [nhe('duoi', [([cyl((0,0,0),(0,.72,0), .040,.038)]+rang(.72,1), g), (cyl((0,.60,0),(0,.66,0), .044), '#8cc4c0')], .6), nhe('tren', [([cyl((0,.80,0),(0,1.50,0), .038,.034)]+rang(.80,-1), g), (cyl((0,1.30,0),(0,1.36,0), .040), '#8cc4c0')], .6, (0,.78,0))]
# ── lều thấp trên đồi: đỉnh y .84, mép trước vén cao .47, bụng xòe rộng
@P('leuc')
def f():
    X, Z, Y = 1.95, .98, .84
    A0, A1 = math.radians(50), math.radians(310)      # mặt trước vén mở để thấy cây cột tí hon
    def F(U, T):
        a = A0+(A1-A0)*U; tr = ss(np.cos(a), .10, .62); hem = .02+.45*tr; fold = 1+.030*np.cos(a*18)*T; r = (.03+.97*T)*fold; y = hem+(Y-hem)*(1-T**.92)-.05*np.sin(np.pi*T)+.012*np.cos(a*18)*T; return np.stack([X*r*np.sin(a), y, Z*r*np.cos(a)*(1-.0*tr)], 1)
    us, vs = np.linspace(0, 1, 91), [0,.05,.13,.25,.40,.55,.70,.83,.90,.905,1]
    def mau(P, n): c = mauvai(9, (X,Z), 0)(P, n); return mix(c, V2, ss(np.hypot(P[:,0]/X, P[:,2]/Z), .905, .915))
    v = hai('v', F, us, vs, mau, lambda P, n: solid('#ffe9c0')(P, n)); d = [([ell((0,Y+.015,0), .10,.045,.09)], bong('#e06c58', '#f8a690')), (extr([(0,0),(.20,.065),(0,.13)], .010, (.012,Y+.10,0)), VANG), (cyl((0,Y+.03,0),(0,Y+.25,0), .010), KEM)]
    for s in (0, 1): q = [F(np.array([float(s)]), np.array([t]))[0]+np.array([0,.0,.02]) for t in (.03,.15,.30,.46,.62,.78,.92,1.0)]; d.append((tube([tuple(v_) for v_ in q], .038), bong('#f6d8a8', V0))); d.append((ell(tuple(q[5]+np.array([0,0,.03])), .055,.045,.05), V2))
    for s in (-1,1): d.append((cap((s*1.62,.30,.40),(s*2.15,.02,.75), .008), '#fff2dc')); d.append((cap((s*2.15,-.02,.75),(s*2.18,.09,.76), .018), GODAM))
    return fuse('leuc', v+[nhe('p', d, .5)])
# ── vải sập: tấm trải nhăn nhúm trên đất; và khối vải trùm từng người
@P('sap')
def f():
    def F(U, T): a = U*2*np.pi; r = T*(1+.05*np.cos(a*11)*T+.03*np.sin(a*5)*T); y = .045+.075*np.abs(np.sin(a*5.5+T*5))*np.sin(np.pi*np.clip(T,0,1))+.05*(1-T); y = np.where(T >= .99, .004, y); return np.stack([1.95*r*np.sin(a), y, .98*r*np.cos(a)], 1)
    def mau(P, n): c = mauvai(9, (1.95,.98), 0)(P, n); return mix(c, V2, ss(np.hypot(P[:,0]/1.95, P[:,2]/.98), .90, .91))
    return grid('sap', F, 88, [0,.12,.28,.44,.6,.76,.89,.90,1], mau, jitter=.01)
def trum(name, them=None, H_=.92, r0=.27, lech=0):
    def F(U, T):      # T 0 đỉnh → 1 mép dưới
        a = U*2*np.pi; ph = np.clip(T/.42, 0, 1)*np.pi/2; k = np.clip((T-.42)/.58, 0, 1); r = np.where(T < .42, r0*np.sin(ph), r0+.05*k+.20*k**2.2); y = np.where(T < .42, H_-r0*1.02+r0*1.02*np.cos(ph), (H_-r0*1.02)*(1-k)); fo = 1+(.02+.13*k)*np.cos(a*8+k*.8)*ss(T, .3, .6); x, z = r*fo*np.sin(a), r*fo*np.cos(a)
        if them: y = y+them(x, z)*ss(-T, -.42, -.30)
        return np.stack([x, np.maximum(y, .004), z], 1)
    def mau(P, n): a = np.arctan2(P[:,0], P[:,2]); c = mix(V0, V1, ss(np.sin(a*4+lech), -.10, .10)); c = mix(c, V2, ss(-P[:,1], -.085, -.07)); return mix(c, '#e8b88c', ss(-n[:,1]*.6-n[:,0]*.5, .0, .9)*.35)
    return grid(name, F, 64, [0,.05,.10,.16,.22,.28,.35,.42,.52,.63,.74,.83,.90,.91,1], mau, jitter=.008)
@P('trum')
def f(): return trum('trum')
@P('trumop')      # hai mắt ếch lồi lên dưới vải
def f(): return trum('trumop', lambda x, z: .15*sum(np.exp(-(((x-s*.135)/.085)**2+((z-.03)/.10)**2)) for s in (-1,1)), .86, .29, .6)
@P('trumvua')      # năm chóp vương miện đội vải
def f(): return trum('trumvua', lambda x, z: .11*sum(np.exp(-(((x-.115*math.sin(a))/.030)**2+((z-.115*math.cos(a))/.030)**2)) for a in np.linspace(0, 6.283, 6)[:-1]), .60, .21, 1.2)
# ── nấm, tổ chim, lá khô, cỏ mọc quanh giày
RN = [.5]
def nam(name, c0, c1, s, seed=1):
    g = np.random.default_rng(seed); cham_ = [ell((math.cos(a)*r*s, (.118+.055*math.sqrt(max(0,1-(r/.088)**2)))*s, math.sin(a)*r*s), .016*s,.010*s,.016*s) for a, r in zip(np.linspace(.6, 6.4, 8)[:-1], (.055,.066,.050,.068,.056,.064,.052))]+[ell((0,.174*s,0), .018*s,.009*s,.018*s)]
    return nhe(name, [(lathe([(0,0),(.030*s,0),(.024*s,.05*s),(.027*s,.12*s),(0,.12*s)], n=14), bong('#e8d4b4', '#fffaf0')), (lathe([(0,.108*s),(.060*s,.106*s),(.092*s,.112*s),(.086*s,.138*s),(.060*s,.162*s),(.028*s,.175*s),(0,.178*s)], n=22), bong(c0, c1)), (cham_, KEM)], RN[0])
@P('nam1')
def f(): return nam('nam1', '#dc5c4c', '#f8907c', 1.0)
@P('nam2')
def f(): return nam('nam2', '#e09a34', '#ffd070', .86, 2)
@P('namvua')      # nấm mọc kín người vua; gốc ở chân
def f():
    O = []; RN[0] = .32
    for i, (x, y, z, rz, rx, s, c) in enumerate(((-.10,.41,.06,40,20,.55,0),(.12,.38,.05,-48,20,.62,1),(0,.46,.06,4,24,.60,0),(-.13,.24,.02,62,10,.5,1),(.13,.20,.03,-60,14,.5,0),(-.05,.20,.08,18,60,.42,1),(.05,.29,.09,-14,64,.42,0),(-.12,.05,.07,34,20,.5,0),(.13,.04,.06,-32,20,.46,1),(.03,.05,.12,0,40,.42,0))):
        o = nam(f'n{i}', *(('#dc5c4c','#f8907c') if c == 0 else ('#e09a34','#ffd070')), s, i); R = rotm((rx,0,rz)); Q = K(V(o)) @ np.asarray(R).T + np.array([x,y,z]); setV(o, KB(Q)); O.append(o)
    RN[0] = .5; return fuse('namvua', O)
@P('tochim')
def f():      # to = tổ rơm có trứng, chim = chim con (tâm xoay ở chân)
    g = np.random.default_rng(5); T = [ring((0,.030+.022*i,0), .100+.014*i-.004*(i==2), .024, n=18) for i in range(3)]; Q = [cap((math.cos(a)*.115,.03+.02*(k%3),math.sin(a)*.115),(math.cos(a+.5)*(.155+.03*(k%2)),.05+.03*(k%4),math.sin(a+.5)*(.155+.03*(k%2))), .005,.003) for k, a in enumerate(np.linspace(0, 6.283, 17)[:-1])]
    rom = lambda P_, n: mix('#a8784c', '#ecc88c', ss(nz3(P_*np.array([1,2,1]), 38, 3)+n[:,1]*.7, -.5, .9))
    to = nhe('to', [(T, rom), (Q, '#d8a868'), (cyl((0,.01,0),(0,.035,0), .10), '#c49464'), ([ell((.045*s,.062,.045), .030,.036,.030) for s in (-1,1)], '#cfeaf0')], .5)
    ch = nhe('chim', [([ell((0,.115,-.01), .056,.052,.060), ell((0,.180,.012), .044,.042,.042)], lambda P_, n: mix('#4a98b8', '#a8dcec', ss(n[:,1]*.6+n[:,2]*.5, -.6, .8))), (ell((0,.105,.022), .040,.040,.038), '#fff0d0'), ([ell((s*.055,.118,-.015), .014,.034,.042,(0,0,s*12)) for s in (-1,1)], '#3c80a6'), (cap((0,.176,.050),(0,.172,.080), .014,.003), '#f2a03c'), ([ell((s*.020,.192,.046), .009,.011,.006) for s in (-1,1)], '#2f2836'), ([ell((s*.018,.196,.051), .003,.003,.002) for s in (-1,1)], '#ffffff'), (cap((0,.215,.005),(.012,.248,-.012), .009,.003), '#f0826c')], .5, (0,.07,0))
    return [to, ch]
def lakho(name, L):
    V_, F_, C_ = [], [], []; T = [(0,-.5,0),(.17,-.14,-.02),(.31,.18,-.05),(.21,.43,-.05),(0,.52,-.02),(-.21,.43,-.05),(-.31,.18,-.05),(-.17,-.14,-.02),(0,.12,.035)]
    for c, n, a, s, k in L:
        n = np.array(n, float); n /= np.linalg.norm(n); u = np.cross([0,1,0] if abs(n[1]) < .95 else [1,0,0], n); u /= np.linalg.norm(u); v = np.cross(n, u); ca, sa = math.cos(a), math.sin(a); uu, vv = u*ca+v*sa, v*ca-u*sa; i0 = len(V_)
        for x, y, z in T: V_.append(np.array(c)+(uu*x+vv*y+n*z)*s); C_.append((k, y))
        for i in range(8): F_ += [(i0+8,i0+i,i0+(i+1)%8), (i0+8,i0+(i+1)%8,i0+i)]
    n_ = len(V_); me = bpy.data.meshes.new(name); me.from_pydata([B(tuple(p)) for p in V_+V_], [], [f if j%2==0 else tuple(q+n_ for q in f) for j, f in enumerate(F_)]); me.update(); ob = link(bpy.data.objects.new(name, me)); cc = C_+C_; cs = [('#d88448','#ffc46c'),('#c8604c','#f8a07c'),('#a8a04c','#dcd880')]
    def mau(P_, n): D = np.array(V_+V_); out = []; [out.append(np.asarray(mix(*cs[cc[j][0]], np.array([min(1,max(0,.5+cc[j][1]*.8))]))).ravel()[:3]) for j in (np.argmin(((D-p)**2).sum(1)) for p in P_)]; return np.array(out)
    paint(ob, mau, ao=0, jitter=.03); shade_smooth(ob); vmat(ob, name); return ob
@P('la')
def f(): return lakho('la', [((0,0,0),(.1,.5,1),0,.17,0)])
@P('lakho')
def f():      # lá khô đậu trên vai, tay Dẻo; gốc ở khớp thân
    g = np.random.default_rng(3); return lakho('lakho', [((x,y,z), (x*3,.8,.6), g.uniform(0,6.28), .10, k%3) for k, (x,y,z) in enumerate(((-.085,.10,.03),(.09,.105,.02),(-.06,.02,.075),(.055,-.03,.075),(.0,.055,.085)))])
@P('co')
def f():      # cỏ hoa mọc quanh giày; gốc giữa hai chân
    g = np.random.default_rng(9); L = []; h = []
    for k in range(26): a = g.uniform(0, 6.283); r = g.uniform(.15,.21); x, z = r*math.cos(a), r*math.sin(a)*.9; L.append(cap((x,0,z),(x*1.25+g.uniform(-.02,.02),g.uniform(.07,.14),z*1.25), .011,.002))
    for a in (.5,1.5,2.6,4.0,5.4): x, z = .19*math.cos(a), .17*math.sin(a); h.append((x*1.1,.12,z*1.1))
    return nhe('co', [(L, grad('#4c9c5c','#b4e070', 0, .13)), ([cap((x*.9,0,z*.9),(x,y,z), .006) for x, y, z in h], '#64b84a'), ([ell((x+.022*math.cos(b),y,z+.022*math.sin(b)), .015,.009,.015) for x, y, z in h for b in np.linspace(0, 6.283, 6)[:-1]], KEM), ([ell((x,y+.006,z), .012,.010,.012) for x, y, z in h], VANG)], .4)
# ── bác gấu hàng xóm: gấu nâu mật, mũ ngủ, quầng mắt buồn ngủ, ôm gối. than, dau, tayA (tay gõ, phía -x), chanA, chanB
@P('gau')
def f():
    long_ = lambda P_, n: mix(mix('#b4805c', '#dcae84', ss(n[:,1]*.5+n[:,2]*.6, -.4, .9)), '#fff0dc', ss(nz3(P_*np.array([1,.4,1]), 26, 4), .35, .9)*.18); K_ = '#f6dcb8'
    than = nhe('than', [([ell((0,.50,0), .285,.330,.245), ell((0,.74,-.01), .215,.170,.180)], long_), (ell((0,.49,.075), .205,.245,.195), bong('#ecc89c', K_)),
        ([cap((.205,.74,.02),(.285,.55,.13), .078,.070), cap((.285,.55,.13),(.17,.46,.245), .070,.062), ell((.150,.455,.262), .062,.058,.055)], long_), (ell((.10,.50,.285), .185,.140,.075,(0,0,14)), bong('#a8c4e4','#f0f6ff')), ([ell((.10+.10*math.cos(a),.50+.075*math.sin(a),.350), .016,.016,.008) for a in np.linspace(0, 6.283, 6)[:-1]], '#ffd46c'),
        (ell((0,.42,-.245), .075,.070,.055), long_)], .8)
    mat_ = lambda s: [([ell((s*.092,1.045,.172), .050,.054,.036)], '#8e6478'), ([ell((s*.092,1.052,.182), .038,.040,.033)], '#fffaf0'), ([ell((s*.086,1.040,.206), .020,.021,.014)], '#3c3038'), ([ell((s*.080,1.050,.219), .006,.006,.004)], '#ffffff'), ([ell((s*.092,1.076,.183), .044,.030,.040,(0,0,s*-6))], '#cf9c74')]
    dau = nhe('dau', [([ell((0,1.035,0), .215,.195,.190)], long_), ([ell((s*.165,1.185,-.02), .066,.066,.040) for s in (-1,1)], long_), ([ell((s*.165,1.185,.012), .042,.042,.020) for s in (-1,1)], '#f4b8a8'), (ell((0,.975,.155), .100,.074,.085), bong('#ecc89c', K_)), (ell((0,1.015,.236), .038,.027,.024), '#4a3a40'), (ell((-.010,1.024,.255), .012,.006,.004), '#c8b0b8'),
        (tube([(-.045,.945,.222),(-.022,.930,.236),(0,.936,.241),(.022,.930,.236),(.045,.945,.222)], .0065), '#6a4c48'), ([ell((s*.145,.985,.130), .036,.026,.026) for s in (-1,1)], '#f4a894')]+mat_(-1)+mat_(1)+[
        (lathe([(.170,1.150),(.186,1.165),(.180,1.200),(.150,1.200)], n=24), bong('#e0e8f4', '#ffffff')), ([ell((0,1.225,-.02), .160,.075,.150), cap((.02,1.27,-.02),(.17,1.33,.0), .105,.060), cap((.17,1.33,.0),(.28,1.20,.05), .058,.030)], lambda P_, n: mix('#6494c0', '#b0d0f0', np.clip(ss(np.sin(P_[:,0]*52+P_[:,1]*30), -.1, .1)*.7+ss(n[:,1], -.2, 1)*.3, 0, 1))), (ell((.295,1.165,.055), .046,.046,.046), '#fff4dc')], .8, (0,.87,0))
    tay = nhe('tayA', [([cap((-.205,.74,.02),(-.30,.60,.06), .078,.068), cap((-.30,.60,.06),(-.315,.42,.10), .068,.062), ell((-.315,.385,.105), .070,.066,.064)], long_)], .8, (-.205,.75,.02))
    ch = [nhe('chan'+a, [([cap((s*.135,.27,0),(s*.150,.09,.02), .110,.092), ell((s*.155,.052,.060), .098,.052,.130)], long_), (ell((s*.155,.050,.172), .055,.034,.020), '#8e6656')], .8, (s*.135,.30,0)) for a, s in (('A',-1),('B',1))]
    return [than, dau, tay]+ch
# ── còi, biển khai mạc, sổ cầm tay, cá con, dép, dứa, nồi, bút chì
@P('coi')
def f(): return nhe('coi', [([cyl((-.018,0,0),(.018,0,0), .030), box((0,.016,.040), .017,.013,.040,.005)], bong('#e0a030','#ffe07a')), (ell((.019,0,0), .004,.012,.012), '#a8785c'), (ring((0,.030,-.026), .012,.004, axis='x', n=10), '#5c6d86')], .55)
@P('bienkm')
def f(): return fuse('bienkm', [nhe('p', [(box((0,.30,0), .30,.15,.012,.02), '#4a88a6'), (box((0,.30,.004), .275,.127,.012,.015), '#fff4dc'), (cap((0,-.10,-.004),(0,.18,-.004), .015), GO), ([ell((s*.30,.45,0), .030,.030,.018) for s in (-1,1)], SAN)], .5), chu('a', 'LỄ KHAI MẠC', .098, .004, (0,.245,.016), '#e0604c', w_max=.50), chu('b', 'LẠI', .095, .004, (0,.348,.016), '#4a88a6')])
def bia(cx, tit=True):
    pass
@P('so')
def f():      # sổ mở cầm tay: bìa quay ra máy (+z), trang quay về người cầm; gốc giữa sổ
    O = []
    for s in (-1, 1): O.append(nhe(f'b{s}', [(box((s*.108,0,.010+0*s), .108,.140,.006,.006,(0,s*-12,0)), bong('#e8705c','#f8a48e')), (box((s*.106,0,-.006), .100,.130,.010,.003,(0,s*-12,0)), bong('#ece0c8','#fffaf0'))], .6))
    O.append(nhe('g', [(cyl((0,-.142,.006),(0,.142,.006), .016), '#c85c50'), (box((.108,.018,.034), .080,.052,.003,.008,(0,-12,0)), '#fff4dc'), (extr(star(.030,.013), .006, (-.108,.0,.034)), VANG)], .5)); O.append(chu('t', 'Nhật ký', .046, .003, (.106,.004,.050), CHI, w_max=.125)); return fuse('so', O)
@P('ca')
def f(): return nhe('ca', [([ell((0,0,0), .075,.045,.032)], lambda P_, n: mix('#f0905c','#ffd48c', ss(n[:,1]*.4-P_[:,1]*12, -.5, .6))), ([extr([(-.06,0),(-.125,.045),(-.105,0),(-.125,-.045)], .012), extr([(-.02,.035),(.03,.035),(-.01,.075)], .010)], '#f0826c'), ([ell((.042,.010,s*.026), .013,.013,.008) for s in (-1,1)], KEM), ([ell((.046,.010,s*.032), .007,.007,.005) for s in (-1,1)], '#2f2836')], .6)
@P('dep')
def f():      # chiếc dép xỏ ngón cũ
    de = [((.055*math.sin(t)*(1.12 if math.cos(t) > 0 else .86)), .125*math.cos(t)) for t in np.linspace(0, 6.283, 25)[:-1]]
    return nhe('dep', [(extr(de, .020), bong('#4a88a6','#8cc4dc')), (extr([(x*.88,y*.92) for x, y in de], .022, (0,0,.002)), '#cfe6e4'), ([tube([(0,.075,.012),(-.022,.045,.040),(-.052,-.02,.020)], .009), tube([(0,.075,.012),(.022,.045,.040),(.052,-.02,.020)], .009)], '#e8604c')], .6)
@P('dua')
def f():
    la_ = [cap((0,.10,0),(math.cos(a)*r,.10+h,math.sin(a)*r), .020,.003) for k, (r, h) in enumerate(((.075,.09),(.045,.15),(.01,.18))) for a in np.linspace(k*.5, k*.5+6.283, 7)[:-1]]
    return nhe('dua', [(ell((0,0,0), .088,.118,.088), lambda P_, n: mix('#e0902c', '#ffd460', np.clip(ss(np.sin(P_[:,1]*70+np.arctan2(P_[:,0],P_[:,2])*6)*np.sin(P_[:,1]*70-np.arctan2(P_[:,0],P_[:,2])*6), -.15, .5), 0, 1))), (la_, grad('#3f9454','#a8dc62', .08, .27))], .9)
@P('noi')
def f(): return nhe('noi', [(lathe([(0,0),(.20,0),(.255,.05),(.265,.16),(.255,.245),(.275,.255),(.270,.275),(.240,.270),(.235,.06),(.19,.025),(0,.02)], n=28), bong('#4a88a6','#a4d0e0')), ([ring((s*.285,.19,0), .042,.012, axis='z', n=12) for s in (-1,1)], '#5c6d86'), (cyl((0,.150,0),(0,.160,0), .236, n=24), '#a8dcec')], .7)
@P('but')
def f(): return nhe('but', [(cyl((0,.09,0),(0,.44,0), .026, n=6), bong('#f0a83c','#ffd878')), (cyl((0,.02,0),(0,.09,0), .010,.026, n=6), '#f4d8ac'), (cyl((0,0,0),(0,.024,0), .001,.0105, n=6), CHI), (cyl((0,.44,0),(0,.47,0), .027), '#a8b4c4'), (ell((0,.485,0), .027,.026,.027), HONG)], .6)
# ── bánh xe tuần: bảy múi T2..CN, kim quay; gốc ở chân cọc
NGAY = ['T2','T3','T4','T5','T6','T7','CN']; MUI = ['#8cc4dc','#a8d8b8','#fbe08c','#f8c08c','#f4b0bc','#c8b8e8','#f0907c']
@P('vongtuan')
def f():
    cy = .62; O = [nhe('p', [(cap((0,0,-.03),(0,.40,-.03), .024), GODAM), (cyl((0,cy,-.022),(0,cy,.0), .262, n=36), '#fffaf0')]+[(extr([(0,0)]+[(.240*math.sin(t),.240*math.cos(t)) for t in np.linspace(2*math.pi*k/7+.025, 2*math.pi*(k+1)/7-.025, 7)], .012, (0,cy,.002)), MUI[k]) for k in range(7)], .6)]
    for k, t in enumerate(NGAY): a = 2*math.pi*(k+.5)/7; O.append(chu(f't{k}', t, .078, .002, (.165*math.sin(a),cy+.165*math.cos(a)-.024,.011), CHI))
    kim = nhe('kim', [(extr([(-.016,-.03),(.016,-.03),(.010,.13),(.030,.13),(0,.185),(-.030,.13),(-.010,.13)], .012, (0,cy,.026)), '#e0604c'), (ell((0,cy,.032), .030,.030,.014), VANG)], .6, (0,cy,.026)); return [fuse('p', O), kim]
# ── nhật ký treo trên dây: gốc ở gáy sổ, mép trên y 0 (dây). trai, phai = hai trang; v1..v6 cụm bảy vạch; số vạch nằm riêng
PW, PH, TOP = .66, .84, -.055
TINT = ['#ffe08c','#b4e0dc','#fcc4b8','#d0c4f4','#c4e8a4','#ffcc98']
def cumvach(i, x, y, name):      # một cụm bảy vạch bút chì trên nền màu nhạt
    g = np.random.default_rng(20+i); O = [bang((x,y,.0190), .570, .190, TINT[i], .0025), (extr([(-.265,.0),(.265,.0),(.265,.012),(-.265,.012)], .004, (x,y-.088,.0230)), '#b8a48c')]
    O.append(([box((x-.225+.075*k,y+.006,.0260), .0100,.064,.0035,.003,(0,0,float(g.uniform(-5,5)))) for k in range(7)], CHI)); return nhe(name, O, .5, (x,y,.0190))
ROW = [-.335,-.545,-.755]
def rib(pts, r):      # nét mực: dải phẳng nhìn từ trước, nhẹ hơn ống
    def m(bm):
        Q = np.array(pts, float); d = np.gradient(Q[:,:2], axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)+1e-9; n = np.stack([-d[:,1], d[:,0]], 1)*r; v = [[bm.verts.new(B((q[0]+s*a[0], q[1]+s*a[1], q[2]))) for q, a in zip(Q, n)] for s in (-1,1)]
        for i in range(len(Q)-1): f = bm.faces.new((v[0][i], v[0][i+1], v[1][i+1], v[1][i])); f.normal_update(); (f.normal.y > 0) and f.normal_flip()
    return dict(mesh=m, rib=1)
def ngoang(pts, r=.0075): return rib(pts, r)
def giun(x0, x1, y, seed, amp=.020): g = np.random.default_rng(seed); f0 = g.uniform(0,6); return [(x, y+amp*math.sin(x*62+f0)+amp*.5*math.sin(x*111+f0*2), .0145) for x in np.linspace(x0, x1, 30)]
@P('nk')
def f():
    giay = lambda P_, n: mix('#fdf3dc', '#fffef8', ss(nz3(P_*np.array([1,1,0]), 3.0, 4), -.5, .35)); O = []
    for s, nm in ((-1,'trai'),(1,'phai')):
        cx = s*(PW/2+.012); cy = TOP-PH/2; q = [(box((cx,cy,-.006), PW/2+.012,PH/2+.014,.006,.010), bong('#e8705c','#f39a84')), (box((cx,cy,.0055), PW/2-.004,PH/2-.006,.006,.004), giay), ([box((cx+a*.22,-.030,.014), .014,.045,.012,.004) for a in (-1,1)], '#f6c05c')]
        q += [(box((cx,TOP-.112,.0122), PW/2-.05,.0018,.0008,.0005), '#e8a89c')]
        O.append(nhe(nm, q, .5, (0,0,-.008) if s > 0 else None))
    O[0] = fuse('trai', [O[0], nhe('lx', [([ring((0,TOP-.09-.165*k,.002), .020,.0055, axis='y', n=12) for k in range(5)], '#a8b4c4')], .5)], (0,0,-.008))
    xl, xr = -PW/2-.012, PW/2+.012; ink = lambda P_, n: mix('#6a7cb0', '#a8b4dc', ss(nz3(P_, 14, 5), -.4, .5))
    loang = lambda cx, L_: ([ell((cx+a,b,.0118), r,r*.8,.0012) for a, b, r in L_], '#ccd6ee')
    O.append(nhe('nhoet', [loang(xl, ((-.15,-.36,.10),(.12,-.62,.13),(-.10,-.76,.08))), ([ngoang(giun(xl-.26, xl+.24*(1 if k%2 else .75), y, k)) for k, y in enumerate((-.30,-.40,-.80,-.70))], ink)], .5))
    O.append(nhe('nhoep', [loang(xr, ((.14,-.34,.11),(-.12,-.60,.11),(.13,-.78,.09))), ([ngoang(giun(xr-.24, xr+.26*(1 if k%2 else .7), y, 10+k)) for k, y in enumerate((-.29,-.39,-.81,-.71))], ink)], .5))
    # con giun mực có mắt, bò trên giấy
    O.append(nhe('giun', [(tube(giun(xl-.16, xl+.14, -.215, 31, .016)[::2], .012), '#7c8cc4'), (ell((xl+.155,-.205,.020), .026,.024,.016), '#7c8cc4'), ([ell((xl+.150+.018*s,-.190,.034), .010,.012,.006) for s in (-1,1)], '#ffffff'), ([ell((xl+.152+.018*s,-.190,.040), .005,.006,.003) for s in (-1,1)], '#2f2836')], .5, (xl,-.215,.0145)))
    net = lambda pts, r=.0085: rib([(x,y,.017) for x, y in pts], r); D = lambda x0, L_: [(x0+a, -.555+b) for a, b in L_]
    O.append(nhe('vdep', [(net(D(xl, [(.07*math.sin(t)*(1.1 if math.cos(t) > 0 else .85), .12*math.cos(t)) for t in np.linspace(0,6.283,25)])), CHI), ([net(D(xl, [(0,.07),(-.055,-.01)])), net(D(xl, [(0,.07),(.055,-.01)]))], '#e0604c')], .4, (xl,-.555,.0125)))
    O.append(nhe('vdua', [(net(D(xl, [(.075*math.sin(t), -.035+.095*math.cos(t)) for t in np.linspace(0,6.283,21)])), '#d88a28'), ([net(D(xl, [(-.06+.03*k,-.09),(.0+.03*k,.02)]), .004) for k in range(3)]+[net(D(xl, [(.06-.03*k,-.09),(.0-.03*k,.02)]), .004) for k in range(3)], '#d88a28'), ([net(D(xl, [(0,.06),(a,.15)])) for a in (-.07,-.03,.03,.07)], '#3f9454')], .4, (xl,-.555,.0125)))
    O.append(nhe('vnoi', [(net(D(xr, [(-.11,.04),(-.095,-.09),(.095,-.09),(.11,.04),(-.11,.04)])), CHI), ([net(D(xr, [(s*.045,.045),(s*.055,.13),(s*.015,.135)])) for s in (-1,1)], '#e0604c')], .4, (xr,-.555,.0125)))
    O.append(nhe('vsuoi', [([net(D(xr, [(x, y+.022*math.sin(x*42)) for x in np.linspace(-.15,.15,17)])) for y in (-.09,-.03)], '#3c80a6'), (net(D(xr, [(.02+.05*math.cos(t),.075+.05*math.sin(t)) for t in np.linspace(0,6.283,17)])), '#e0604c'), ([net(D(xr, [(-.10,.10),(-.04,.05)]))], CHI)], .4, (xr,-.555,.0125)))
    O.append(chu('tenmo', 'Mơ', .115, .002, (xl,TOP-.090,.0125), '#8a6cc0')); O.append(chu('tendeo', 'Dẻo', .115, .002, (xl,TOP-.090,.0125), '#e0702c')); O.append(chu('tendeop', 'Dẻo (tiếp)', .095, .002, (xr,TOP-.088,.0125), '#e0702c'))
    for i in range(6): O.append(cumvach(i, xl if i < 3 else xr, ROW[i%3], f'v{i+1}'))
    return O
@P('vach')
def f(): return nhe('vach', [(box((0,0,0), .0105,.064,.006,.004), CHI)], .5)
# ── tờ lịch tuần: gốc ở giữa mép trên; một tờ = bảy ô, mỗi ô một vạch
@P('to')
def f():
    w, h = .56, .66; O = [nhe('p', [(box((0,-h/2,0), w/2,h/2,.0022,.004), lambda P_, n: mix('#f0e4cc', '#fffdf6', ss(n[:,2], -.5, .5))), (box((0,-.068,.0012), w/2,.068,.0024,.004), '#f0826c')], .5)]
    O.append(chu('t', '1 TUẦN', .100, .0, (0,-.100,.0040), '#fffaf0'))
    for k in range(7):
        r = 0 if k < 4 else 1; x = -.198+.132*k if r == 0 else -.132+.132*(k-4); y = -.255-.245*r; O.append(nhe(f'o{k}', [bang((x,y,.0022), .118, .215, MUI[k] if k == 6 else ('#e6f0ee' if r == 0 else '#e6f0ee'), .0016), (box((x,y-.036,.0048), .0085,.052,.0014,.002,(0,0,(-1)**k*3)), CHI)], .5)); O.append(chu(f'c{k}', NGAY[k], .052, .0, (x,y+.050,.0042), CHI))
    return fuse('to', O)
@P('conlai')      # thẻ đếm số vạch còn lại
def f():
    O = [nhe('the', [(box((0,-.17,0), .150,.120,.010,.03), GO), (box((0,-.17,.004), .130,.100,.010,.02), '#fff4dc'), ([cap((s*.08,-.05,0),(s*.02,.0,0), .006) for s in (-1,1)], '#fff2dc'), ([box((-.036+.012*k,-.235,.015), .0025,.014,.002,.001) for k in range(7)], '#a898a8')], .5)]
    for n in range(0, 43, 7): O.append(chu(f's{n}', str(n), .165, .003, (0,-.208,.015), '#4a88a6' if n else '#5aa45c'))
    return O
# ── chữ tiếng ngáy bay tới
@P('kho')
def f(): return chu('kho', 'KHÒ', .36, .075, (0,-.12,-.037), '#e8705c', '#ffd8a8', lung=False)
@P('khi')
def f(): return chu('khi', 'khì', .12, .022, (0,-.04,-.011), '#f0a05c', '#ffe8b8')
# ── kẹo: bảy nhúm k1..k7, mỗi nhúm bốn cái trên một chiếc lá; gốc giữa dãy
@P('keo')
def f():
    O = []; C = ['#f0826c','#ffc84a','#8cc4c0','#f29eb6']
    for i in range(7):
        x = -.90+.30*i; q = [(ell((x,.008,0), .125,.010,.095), bong('#5cac5c','#b0e07c'))]
        for j, (a, b) in enumerate(((-.045,-.028),(.045,-.028),(-.045,.036),(.045,.036))): q += [(ell((x+a,.040,b), .030,.026,.026), bong(C[j], '#fff0dc' if j == 1 else C[j])), ([extr([(0,0),(s*.026,.018),(s*.026,-.018)], .012, (x+a+s*.026,.040,b)) for s in (-1,1)], C[j])]
        O.append(nhe(f'k{i+1}', q, .5, (x,0,0)))
    return O
# ── nhật ký mở nằm nghiêng trên đá: sach, dong = câu của Bé Dẻo, liti = dòng chữ li ti
@P('nkm')
def f():
    w, h = .40, .56; O = [nhe('sach', [([box((s*w/2,0,-.010), w/2+.01,h/2+.012,.008,.008) for s in (-1,1)], bong('#e8705c','#f39a84')), ([box((s*w/2,0,.004), w/2-.006,h/2-.004,.010,.006) for s in (-1,1)], lambda P_, n: mix('#f2e2c2', '#fffaf0', ss(np.abs(P_[:,0]), .0, .10))), ([ring((0,-.22+.11*k,.010), .016,.0045, axis='y', n=10) for k in range(5)], '#a8b4c4')], .5)]
    ln = lambda n, t, y, s, c, x=.20, m=.34: chu(n, t, s, .0008, (x,y,.0148), c, w_max=m)
    O.append(fuse('dong', [ln('a', 'Tối cuối cùng:', .205, .050, '#e0604c', m=.27), ln('b', 'Vua làm cột', .135, .058, CHI), ln('c', 'được 5 phút.', .070, .058, CHI), ln('d', 'Nhưng là 5 phút', -.005, .050, CHI), ln('e', 'rất cố gắng!', -.062, .050, CHI)]))
    O.append(fuse('liti', [ln('f', 'Vui quá.', -.150, .036, '#8a5cc8'), ln('g', 'Ước gì được chơi cùng.', -.195, .036, '#8a5cc8')]))
    # trang trái: hình vẽ cái lều bé xíu
    g = lambda pts, r=.005: rib([(-.20+x,y,.0155) for x, y in pts], r); O.append(nhe('ve', [([g([(-.12,-.06),(0,.08),(.12,-.06),(-.12,-.06)]), g([(0,.08),(0,-.06)], .004)], '#d88a28'), ([g([(.02*math.cos(t),.0+.02*math.sin(t)) for t in np.linspace(0,6.283,13)], .004), g([(-.02,.02),(-.03,.05)], .004), g([(.02,.02),(.03,.05)], .004)], CHI), ([g([(x-.13,-.12+.006*math.sin(x*90)) for x in np.linspace(0,.26,17)], .004)], '#5aa45c'), ([g([(-.10+.05*k,.17),(-.07+.05*k,.17),(-.10+.05*k,.14),(-.07+.05*k,.14)], .0035) for k in range(3)], '#6a7cb0')], .4)); return O
P.run()
