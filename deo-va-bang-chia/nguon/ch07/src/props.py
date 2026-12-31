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
# ═════ trang t6: bưu tá ốc sên, năm thứ thư, cây đậu bảy khúc
KRAFT, KRAFT2, KEMT = '#e6bd8a', '#f2d4a6', '#fff6e4'
def tron(x, y, z, r, d=.0015, n=14): return cyl((x,y,z-d), (x,y,z+d), r, n=n)
def laday(c, d, up, L, w, fold=.16, day=.006):      # một lá đậu khép kín, nhẹ (16 tam giác): c gốc lá, d hướng lá, up mặt trên
    d = np.array(d, float); d /= np.linalg.norm(d); up = np.array(up, float); s = np.cross(d, up); s /= np.linalg.norm(s); up = np.cross(s, d); Q = [(0,0),(.10,.36),(.34,.50),(.68,.32),(1,0),(.68,-.32),(.34,-.50),(.10,-.36)]
    def m(bm):
        o = [bm.verts.new(B(tuple(np.array(c)+d*a*L+s*b*w+up*(fold*abs(b)*w-.30*a*a*L*.5)))) for a, b in Q]; g = np.array(c)+d*.42*L-up*.30*.42*.42*L*.5; t, u = bm.verts.new(B(tuple(g+up*day))), bm.verts.new(B(tuple(g-up*day)))
        for i in range(8): bm.faces.new((o[i], o[(i+1)%8], t)); bm.faces.new((o[(i+1)%8], o[i], u))
    return dict(mesh=m)
LADAU = lambda P_, n: mix('#6cc044', '#d4f486', ss(n[:,1]*.7+n[:,2]*.4+nz3(P_, 9)*.25, -.5, .9))
THAN = lambda P_, n: mix('#8ccc54', '#ecf8a8', ss(n[:,2]*.6+n[:,1]*.3-n[:,0]*.4, -.6, .9))
KD = .18      # một khúc cao 0,18 m
def cong(t, a=.045): return a*math.sin(2*math.pi*t)
@P('dau')
def f():      # gốc ở đất. k1..k7: mỗi khúc một tuần, bảy lá, thẻ số; tan: tán lá (thu nhỏ là bệ đỡ Ộp, nở ra là cái ô); moc: nút ẩn để đo vòng quay
    O = []
    for k in range(7):
        r0, r1 = .056-.003*k, .056-.003*(k+1); T = np.linspace(0, 1, 9); sg = 1 if k % 2 else -1; pts = [(sg*cong(t), KD*t, .012*math.cos(2*math.pi*t)-.012) for t in T]; L = []
        for j, (sd, g_, t) in enumerate(((1,30,.76),(-1,30,.84),(1,4,.54),(-1,4,.62),(1,-24,.32),(-1,-24,.40),(sg,-50,.30))):      # bảy lá xòe hai bên, mặt lá quay ra máy
            g_ = math.radians(g_+4*((k*3+j)%4-1.5)); q = np.array([sg*cong(t), KD*t, .008]); d = np.array([sd*math.cos(g_), math.sin(g_), .16+.05*(j%3)]); L.append(laday(q+d*.035, d, (0,.25,1), .170-.004*k, .112-.003*k, .20))
        q = [(tube([tuple(p) for p in pts], r0, r1), THAN), (ring((0,.004,0), r0*1.02, .010, n=14), '#dff0a0'), (L, LADAU), ([cap((0,KD*.5,.03),(0,KD*.5,.085), .007)], '#8cc860'), (tron(0, KD*.5, .092, .064, .005, 20), MUI[k]), (tron(0, KD*.5, .098, .053, .002, 20), '#fffdf4')]
        O.append(fuse(f'k{k+1}', [nhe('p', q, .42), chu('s', str(k+1), .100, .003, (0,KD*.5-.035,.101), '#3c6e4a')], (0,0,0)))
    la = []
    for i, (a, R, len_, ru) in enumerate(((90,1.00,.10,.30),(12,1.45,.34,.62),(168,1.45,.34,.62),(-48,1.30,.62,.42),(228,1.30,.62,.42),(-90,1.05,.80,.30))):      # sáu lá lớn: hai lá bên cong rủ xuống, ba lá sau vươn cao, một lá trước che đầu
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        def F(U, V_, ca=ca, sa=sa, R=R, i=i, len_=len_, ru=ru):
            b = (U-.5)*2; w = np.where(V_ < .30, .30+.70*np.sin(np.clip(V_/.30,0,1)*np.pi/2), np.sqrt(np.maximum(0, 1-((V_-.30)/.70)**2.3))); x = V_*R*(1-.05*b*b); y_ = b*w*.60*R*.92; h = .055+len_*np.sin(V_*np.pi*.62)-ru*V_**2.6-.12*(b*w)**2+.030*np.abs(b)*w+.006*(i%2)+.012*np.sin(V_*26)*np.abs(b)*w*.35; return np.stack([x*ca-y_*sa, h, x*sa+y_*ca], 1)
        def mau(P_, n, ca=ca, sa=sa, R=R):
            x = P_[:,0]*ca+P_[:,2]*sa; y_ = -P_[:,0]*sa+P_[:,2]*ca; g = np.minimum(np.abs(y_), .5*np.abs(((x-np.abs(y_)*.8)*6.2/R+.5)%1-.5)*R/3.4); return mix(mix('#f4fcc0', '#a4dc64', ss(g, .004, .020)), '#74c05c', ss(np.hypot(x, y_)/R, .55, 1.0)*.55)
        us, vs = np.linspace(0, 1, 13), np.linspace(0, 1, 15); la.append(grid('a', F, us, vs, mau, wrap=False, jitter=.008, flip=True)); la.append(grid('b', lambda U, V_, F=F: F(U, V_)-np.array([0,.010,0]), us, vs, lambda P_, n, m=mau: mix(m(P_, n), '#e8f4b0', np.full(len(P_), .30)), wrap=False, jitter=.008))
    la.append(nhe('q', [(ell((0,.045,0), .085,.050,.085), THAN), ([cap((0,-.06,0),(.52*math.cos(math.radians(a)),-.005,.52*math.sin(math.radians(a))), .030,.010) for a in (18,162,-54,234,90)], '#8cc860')], .5)); O.append(fuse('tan', la, (0,0,0)))
    O.append(nhe('moc', [(box((0,.02,0), .002,.002,.002,.0005), '#5cae5c')], .3, (0,0,0))); return O
@P('nhat')
def f():      # mặt trời và mặt trăng ở hai đầu một vòng tròn: quay một vòng là qua một ngày
    R = 1.12; return nhe('nhat', [(ell((0,R,0), .150,.150,.030), '#ffd04c'), ([cap((.185*math.cos(a),R+.185*math.sin(a),0),(.245*math.cos(a),R+.245*math.sin(a),0), .020,.010) for a in np.linspace(0, 2*math.pi, 11)[:-1]], '#ffb83c'), (extr([(.150*math.cos(a), -R+.150*math.sin(a)) for a in np.linspace(math.radians(50), math.radians(310), 17)]+[(-.055+.118*math.cos(a)+.075, -R+.118*math.sin(a)) for a in np.linspace(math.radians(292), math.radians(68), 13)], .022), '#fff0b8'), ([extr(star(.036,.016), .012, (x,-R+y,0)) for x, y in ((.13,.10),(.17,-.08))], '#fff6d0')], .6, (0,0,0))
@P('goidau')
def f():      # gói nằm: goi còn nguyên · mam mầm cựa quậy thò ra · rach miệng gói rách bung
    g_ = lambda P_, n: mix('#d8a870', KRAFT2, ss(n[:,1]*.6+n[:,2]*.5, -.4, .9)); goi = [([box((0,.075,0), .250,.070,.180,.045)], g_), ([box((0,.146,0), .032,.004,.182,.003), box((0,.075,.180), .032,.066,.004,.003)], '#8cc4c0'), ([box((s*.225,.075,.0), .006,.050,.186,.004) for s in (-1,1)], '#c4935c')]
    hat = [(ell((.140,.080,.186), .040,.030,.008,(0,0,28)), '#6cba5c'), (ell((.128,.090,.192), .012,.006,.004,(0,0,28)), '#d4f09c'), (tron(-.140,.075,.183,.038,.003,18), '#f0826c'), (tron(-.140,.075,.186,.030,.002,18), KEMT), ([box((-.140+.017*k,.075,.189), .0030,.013,.0015,.001) for k in (-1,0,1)], '#f0826c')]
    mam = [(tube([(0,.13,0),(.01,.20,.01),(-.012,.255,.015),(.022,.285,.02)], .015,.010), THAN), ([laday((.02,.283,.02),(.9,.5,.3),(0,1,.3),.095,.065), laday((.02,.283,.02),(-.9,.6,.3),(0,1,.3),.095,.065)], LADAU)]
    r = []
    for k in [q for q in range(9) if math.sin(2*math.pi*q/9) < .7]: a = 2*math.pi*k/9; d = np.array([math.cos(a),0,math.sin(a)]); s = np.array([-d[2],0,d[0]]); p = np.array([0,.148,0])+d*.085; r.append(laday(p, d*.7+np.array([0,.9,0]), -d, .115+.03*(k%3), .085, .05, .004))
    return [nhe('goi', goi+hat, .6, (0,0,0)), nhe('mam', mam, .5, (0,.13,0)), nhe('rach', [(r, KRAFT2), (cyl((0,.140,0),(0,.151,0), .085, n=18), '#7a5a48')], .5, (0,.146,0))]
# ── phong bì: khung chung
def phongbi(w, h, col0, col1, vien='#f0826c', z=0):
    o = [(box((0,0,z), w/2,h/2,.014,.012), lambda P_, n: mix(col0, col1, ss(n[:,2]*.6+n[:,1]*.4, -.3, .8)))]; N_ = int(w/.075)
    for k in range(N_): x = -w/2+.045+(w-.09)*k/(N_-1); c = vien if k % 2 else '#4a88a6'; o += [(box((x,s*(h/2-.013),z+.0135), .020,.008,.003,.002,(0,0,-18)), c) for s in (-1,1)]
    return o
@P('thu5')
def f():      # thư Mẹ gửi: năm dấu bưu điện nổ ra lần lượt, mỗi dấu là bông hoa bảy cánh (năm tuần, bảy ngày)
    w, h = .66, .44; O = [nhe('bi', phongbi(w, h, KEMT, '#ffffff')+[([rib([(-w/2+.03,h/2-.035,.0155),(0,.035,.0155),(w/2-.03,h/2-.035,.0155)], .005)], '#e6cfa8')], .6)]
    for k, (x, y, c) in enumerate(((-.215,.085,'#f0826c'),(.215,.085,'#4a98b8'),(0,.0,'#8a6cc8'),(-.215,-.105,'#4ca46c'),(.215,-.105,'#e0962c'))): O.append(nhe(f'm{k+1}', [([tron(x+.052*math.sin(2*math.pi*j/7), y+.052*math.cos(2*math.pi*j/7), .0190, .0215, .003, 12) for j in range(7)], c), (tron(x, y, .0195, .024, .003, 12), '#ffe9a0')], .5, (x,y,.017)))
    return O
def the(w, h, vien): return [(box((0,0,0), w/2,h/2,.008,.012), vien), (box((0,0,.004), w/2-.016,h/2-.016,.007,.008), '#fffdf4')]
@P('thume')
def f():      # thiệp của Mẹ: ổ bánh vẽ bốc khói
    g = lambda pts, r=.006: rib([(x,y,.0135) for x, y in pts], r); khoi = [g([(x+.012*math.sin(t*9), .035+.085*t) for t in np.linspace(0,1,12)], .0055) for x in (-.07,0,.07)]
    return fuse('thume', [nhe('p', the(.40,.46,'#f29eb6')+[(ell((0,-.035,.012), .125,.062,.006), '#e8a050'), (ell((0,-.018,.0165), .095,.030,.003), '#ffd48c'), (khoi, '#f0826c'), ([ell((s*.150,.185,.013), .020,.018,.004) for s in (-1,1)], '#f0826c')], .5), chu('a', 'ĂN NGAY', .072, .003, (0,.150,.0125), '#e0604c', w_max=.24), chu('b', 'CHO NÓNG!', .066, .003, (0,-.165,.0125), '#e0604c', w_max=.31)])
@P('banh')
def f():      # ổ bánh năm tuần tuổi: vỏ vàng, ba nhát rạch, vài vết nứt như đá
    v = lambda P_, n: mix(mix('#c47c3c', '#f4b860', ss(n[:,1]*.7+n[:,2]*.4+nz3(P_, 14)*.3, -.5, .8)), '#fff0d0', ss(nz3(P_, 60, 3), .45, .8)*.3)
    return nhe('banh', [(ell((0,.085,0), .185,.095,.125), v), ([cap((x-.03,.172-abs(x)*.12,-.05),(x+.03,.172-abs(x)*.12,.055), .014) for x in (-.09,0,.09)], '#ffe4ac'), ([rib([(.02,.10,.128),(.045,.075,.127),(.035,.055,.126),(.065,.035,.118)], .004), rib([(-.09,.09,.117),(-.075,.065,.118),(-.095,.045,.112)], .004)], '#8a5a3c')], .8)
@P('coc')
def f(): return nhe('coc', [([cyl((0,-.10,0),(0,.36,0), .030,.036, n=16)], wood('#c49464', '#8e6656', 30, 1)), (cyl((0,.345,0),(0,.375,0), .046, n=16), '#e2b886'), (ring((0,.27,0), .038,.010, n=14), '#fff2dc')], .6)
@P('thumo')
def f():      # thư mời gấp như đàn xếp: tám nếp, mỗi nếp bảy vầng trăng; gốc mỗi nếp ở mép trái
    O = []; C2 = ['#c8b8f0','#fff6e4']
    for k in range(8):
        W_ = .19; x0 = k*W_; q = [(box((x0+W_/2,0,0), W_/2,.135,.005,.003), C2[k%2])]; m = []
        for y, xs in ((.075,(.055,.135)),(0,(.035,.095,.155)),(-.075,(.055,.135))): m += [tron(x0+x, y, .0065, .0225, .0018, 12) for x in xs]
        cat = [tron(x0+x+.010, y+.006, .0090, .0170, .0012, 10) for y, xs in ((.075,(.055,.135)),(0,(.035,.095,.155)),(-.075,(.055,.135))) for x in xs]
        O.append(nhe(f'p{k+1}', q+[(m, '#e8a83c' if k%2 else '#ffe28c'), (cat, C2[k%2])], .45, (x0,0,0)))
    return O
@P('hop')
def f():      # hộp gửi Vua: hop, nap (bản lề mép sau), c1..c9: chín cụm bảy vạch bạn sâu tự gạch từ bên trong
    w, h, d = .27, .185, .17; v = lambda P_, n: mix('#6aa8c4', '#a4d4e4', ss(n[:,1]*.5+n[:,2]*.6, -.4, .9)); O = [nhe('hop', [([box((0,.012,0), w,.012,d,.006), box((0,h,d-.010), w,h,.010,.006), box((0,h,-d+.010), w,h,.010,.006), box((-w+.010,h,0), .010,h,d,.006), box((w-.010,h,0), .010,h,d,.006)], v), (box((0,h,d+.002), w-.030,h-.030,.004,.006), '#fff6e4'), ([box((0,.030,0), w-.03,.004,d-.03,.003)], '#ffe28c')], .6, (0,0,0))]
    O.append(nhe('nap', [(box((0,2*h+.016,0), w+.014,.018,d+.014,.010), bong('#4a88a6','#8cc4dc')), (box((0,2*h+.036,0), .034,.004,d+.014,.002), VANG), ([ell((s*.055,2*h+.062,0), .058,.030,.034,(0,0,s*22)) for s in (-1,1)], VANG), (ell((0,2*h+.055,0), .026,.024,.026), '#f0a030')], .6, (0,2*h,-d-.01)))
    g = np.random.default_rng(4)
    for k in range(9): x, y = (-.150+.150*(k%3)), h+.095-.095*(k//3); O.append(nhe(f'c{k+1}', [bang((x,y,d+.0065), .134,.080, TINT[k%6], .001), ([box((x-.051+.017*j,y,d+.0090), .0033,.026,.0015,.001,(0,0,float(g.uniform(-7,7)))) for j in range(7)], CHI)], .4, (x,y,d+.006)))
    return O
@P('buom')
def f():      # bướm vàng: than, canhA, canhB (gập quanh thân)
    def canh(s): return nhe('canh'+('A' if s < 0 else 'B'), [([ell((s*.070,.040,0), .068,.052,.005,(0,0,s*28)), ell((s*.052,-.034,0), .046,.040,.005,(0,0,-s*24))], bong('#f4b428', '#ffe678')), ([ell((s*.088,.052,.003), .022,.016,.004), ell((s*.058,-.040,.003), .015,.012,.004)], '#f58c50'), ([ell((s*.118,.075,.002), .013,.012,.004)], '#fffaf0')], .6, (0,0,0))
    return [nhe('than', [(cap((0,-.045,.004),(0,.040,.004), .011,.013), '#7a5a68'), (ell((0,.055,.006), .017,.016,.015), '#7a5a68'), ([ell((s*.007,.058,.020), .005,.006,.003) for s in (-1,1)], '#ffffff'), ([tube([(s*.005,.066,.006),(s*.018,.090,.006),(s*.030,.098,.006)], .0025) for s in (-1,1)], '#7a5a68')], .6, (0,0,0)), canh(-1), canh(1)]
@P('thu10')
def f():      # lá thư mười tem: bóc hết mới thấy tên người gửi
    w, h = .92, .58; ex, ey = -.27, -.015; mat_ = [(ell((ex,ey,.014), .125,.100,.010), '#7cc85c'), ([ell((ex+s*.070,ey+.095,.014), .046,.046,.010) for s in (-1,1)], '#7cc85c'), ([ell((ex+s*.070,ey+.098,.022), .032,.033,.005) for s in (-1,1)], '#ffffff'), ([ell((ex+s*.066,ey+.096,.0265), .015,.017,.003) for s in (-1,1)], '#3c3038'), ([rib([(ex+x,ey-.018-.035*(1-(x/.075)**2),.0255) for x in np.linspace(-.075,.075,11)], .006)], '#4a6a3c'), ([ell((ex+s*.090,ey-.020,.022), .020,.014,.004) for s in (-1,1)], '#f8a894')]
    return fuse('thu10', [nhe('p', phongbi(w, h, KRAFT, KRAFT2, '#f0826c')+mat_, .6), chu('a', 'Người gửi:', .100, .003, (.150,.070,.0155), '#8a5a3c', w_max=.44), chu('b', 'ỘP', .200, .004, (.150,-.130,.0155), '#3c8a4c', w_max=.40)])
def tem_(name, c0, c1):      # con tem răng cưa: vầng mặt trời nhỏ và bảy chấm ngày
    w, h = .072, .086; r = [tron(x, s*h, 0, .0085, .003, 8) for s in (-1,1) for x in np.linspace(-w, w, 7)]+[tron(s*w, y, 0, .0085, .003, 8) for s in (-1,1) for y in np.linspace(-h, h, 8)[1:-1]]
    return nhe(name, [([box((0,0,0), w,h,.003,.002)]+r, '#fffdf4'), (box((0,0,.0025), w-.011,h-.011,.002,.002), c0), (tron(0,.018,.0052,.030,.0012,14), '#fff0b0'), ([tron(.041*math.sin(2*math.pi*j/7), .018+.041*math.cos(2*math.pi*j/7), .0052, .0088, .0012, 8) for j in range(7)], c1), ([rib([(x,-.052+.006*math.sin(x*110),.0062) for x in np.linspace(-.045,.045,9)], .004)], '#ffffff')], .4)
@P('tema')
def f(): return tem_('tema', '#f0826c', '#ffc84a')
@P('temb')
def f(): return tem_('temb', '#4a98b8', '#ffd46c')
@P('theo')
def f():      # thư Ộp tự dặn mình: hình cái ô dưới mưa
    g = lambda pts, r=.006: rib([(x,y,.0135) for x, y in pts], r); o = extr([(.115*math.cos(a), .03+.095*math.sin(a)) for a in np.linspace(0, math.pi, 17)], .004, (0,0,.0125))
    return fuse('theo', [nhe('p', the(.40,.46,'#7cc85c')+[(o, '#f0826c'), ([extr([(.040*math.cos(a), .03+.095*math.sin(a)) for a in np.linspace(0, math.pi, 13)], .002, (0,0,.0155))], '#ffd46c'), ([g([(0,.03),(0,-.085),(.012,-.100),(.030,-.095),(.032,-.080)], .006)], '#8e6656'), ([ell((x,y,.0125), .008,.015,.003) for x, y in ((-.14,.10),(-.155,.02),(-.12,-.05),(.14,.09),(.155,.01),(.12,-.06))], '#4a98b8')], .5), chu('a', 'Ộp nhớ', .062, .003, (0,.160,.0125), '#3c8a4c', w_max=.26), chu('b', 'mang ô!', .066, .003, (0,-.180,.0125), '#3c8a4c', w_max=.30)])
@P('ocsen')
def f():      # bưu tá ốc sên, mặt quay về -x và hơi ngó ra máy. than, dau (cổ gập ở (-.20,.10)), rauA rauB (cọng mắt), vo (tâm xoay ở (.07,.12)), xe (xe kéo túi thư), banh1 banh2
    da_ = lambda P_, n: mix('#e8b48c', '#ffe6c4', ss(n[:,1]*.5+n[:,2]*.6, -.5, .9)); LAMM = bong('#3c78a0', '#7cb8d8')
    than = nhe('than', [([ell((.02,.060,0), .46,.066,.135), ell((-.28,.075,0), .16,.078,.120), cap((.30,.045,0),(.56,.016,0), .055,.012)], da_), ([ell((-.36+.12*k,.016,.115), .050,.014,.022) for k in range(6)], '#f4c49c')], .55, (0,0,0))
    dau = [([cap((-.26,.10,0),(-.36,.36,.02), .098,.092), ell((-.385,.435,.030), .130,.118,.118)], da_), (ell((-.425,.405,.110), .078,.052,.045), '#fff0dc'), (tube([(-.480,.405,.128),(-.455,.385,.146),(-.420,.379,.153),(-.385,.387,.148),(-.362,.405,.138)], .007), '#8a5a50'), ([ell((-.500,.432,.100), .024,.018,.020), ell((-.335,.432,.132), .026,.018,.014)], '#f8a894'),
        ([cap((-.33,.20,.095),(-.12,.33,.10), .014,.014)], '#a8785c')]
    mu = [(lathe([(0,.075),(.085,.072),(.118,.045),(.112,.0),(0,0)], c=(-.365,.530,.010), rot=(4,0,8), n=22), LAMM), (lathe([(.112,-.002),(.118,.002),(.118,.026),(.112,.030)], c=(-.365,.530,.010), rot=(4,0,8), n=22), VANG), (ell((-.425,.527,.100), .085,.012,.060,(24,0,8)), '#2f5f80'), (box((-.392,.572,.112), .034,.022,.006,.004,(-8,-14,8)), '#fffdf4'), (rib([(-.418,.588,.121),(-.392,.569,.124),(-.368,.590,.119)], .003), '#f0826c')]
    O = [than, nhe('dau', dau+mu, .55, (-.20,.10,0))]
    for n_, s, x, z in (('rauA', -1, -.470, .035), ('rauB', 1, -.262, .045)): tx = x+s*.050; O.append(nhe(n_, [(cap((x,.50,z),(tx,.660,z+.03), .020,.017), da_), (ell((tx,.700,z+.034), .058,.060,.054), '#ffffff'), (ell((tx-.008,.700,z+.078), .029,.032,.014), '#3c3038'), (ell((tx-.018,.713,z+.090), .010,.011,.005), '#ffffff')], .55, (x,.50,z)))
    c = np.array([.07,.335,0]); xo = [(c[0]+(.235*(1-t)**.85)*math.cos(t*13.5-.6), c[1]+(.235*(1-t)**.85)*math.sin(t*13.5-.6), .130+.085*math.sin(t*math.pi/2)) for t in np.linspace(0, .94, 34)]
    O.append(nhe('vo', [([ell(tuple(c), .285,.270,.165)], lambda P_, n: mix('#d87c64', '#f8b89c', ss(n[:,1]*.5+n[:,2]*.6, -.5, .9))), (tube(xo, .030,.012), bong('#f0a468', '#ffe0a4'))], .6, (.07,.10,0)))
    vai_ = lambda P_, n: mix('#4a88a6', '#8cc4d8', ss(n[:,1]*.5+n[:,2]*.6+nz3(P_, 6)*.25, -.5, .9)); thu = [(box((x,y,z), .085,.060,.006,.004,(-10,yw,r)), c_) for x, y, z, yw, r, c_ in ((.86,.70,.03,0,14,'#fffdf4'),(1.04,.72,.05,0,-12,'#ffe28c'),(1.19,.68,.02,0,-24,'#f8b8a8'),(.95,.76,-.05,0,2,'#c4e4f0'))]
    O.append(nhe('xe', [(box((1.02,.135,0), .30,.022,.18,.010), GO), ([cap((.74,.135,.0),(.50,.075,0), .014)], GODAM), ([ell((1.02,.375,0), .265,.225,.195), ell((1.02,.56,0), .175,.070,.135)], vai_), (ring((1.02,.600,0), .165,.026, n=22), '#fff0d0'), (box((1.00,.38,.190), .105,.072,.008,.006,(-4,0,0)), '#fffdf4'), (rib([(.905,.445,.202),(1.00,.372,.206),(1.095,.445,.202)], .006), '#f0826c')]+thu, .55, (.72,.135,0)))
    for k, x in ((1,.84),(2,1.20)): O.append(nhe(f'banh{k}', [([cyl((x,.075,z-.018),(x,.075,z+.018), .075, n=18) for z in (-.17,.19)], '#c47c5c'), ([cyl((x,.075,.206),(x,.075,.214), .050, n=16)], '#ffe0a4'), ([box((x,.075,.215), .046,.008,.003,.002), box((x,.075,.215), .008,.046,.003,.002)], '#c47c5c')], .6, (x,.075,0)))
    return O
P.run()
