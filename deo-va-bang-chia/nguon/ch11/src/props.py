# đồ vật chương 11: chân Dẻo dài ngoằng, chăn trùm của Vua, gấu bông, gối, đèn pin, bốn đèn lồng quái vật giấy, hũ kẹo mười dấu ngón, vết chân mèo, ba con mèo, khung gương rỗng, vòng sáng, chiếc tất thừa, đồ thừa trong túi, mười lăm cái kẹo, chăn đôi, đuôi xù, má đỏ, ổ ngủ, viên bi
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
P = Props('/home/user/book/ch11/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, TIM, MUC = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a98ad6', '#3c3450'
def nhe(name, parts, res=.6, pivot=None, goc=40, jitter=.012):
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
def gop(name, obs, pivot=None):
    o = fuse(name, obs); o.name = name
    if pivot is not None: set_pivot(o, pivot)
    return o
Y = lambda a, b: (lambda Q, n: mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)))
def soc(a, b, f, ax=1, w=0): return lambda Q, n: mix(a, b, ss(np.sin(Q[:,ax]*f+w), -.15, .15))

@P('chandai')
def f():      # hai cái chân Dẻo dài từ cửa tới tận giường, bò ngoằn ngoèo trên sàn; gốc ở chỗ Dẻo ngồi, chân kéo về -x. nút: day giay do
    DEN = Y('#2f2b38', '#565068'); A_ = [(-.075,.07,.02),(-.45,.045,.10),(-.95,.045,.34),(-1.55,.045,.10),(-2.1,.045,.38),(-2.7,.045,.16),(-3.25,.045,.40),(-3.62,.05,.30)]; B_ = [(-.075,.07,-.10),(-.5,.045,-.16),(-1.05,.045,-.02),(-1.6,.045,-.24),(-2.2,.045,.06),(-2.75,.045,-.18),(-3.2,.045,-.02),(-3.5,.05,-.12)]
    cr = lambda P_: curve(P_, 4)
    day = nhe('day', [(tube(cr(A_), .040), DEN), (tube(cr(B_), .040), DEN)], .55)
    gi = lambda c, yaw, nm: nhe(nm, [([ell((c[0]-.02,.135,c[2]), .070,.125,.075,(0,0,8)), ell((c[0]+.01,.055,c[2]), .080,.055,.070)], Y('#e8782c','#ffa95c')), ([ell((c[0]-.085,.13,c[2]), .016,.11,.062,(0,0,8))], '#fff2dc')], .6)
    dau = nhe('do', [(tube([(-3.62+.10*math.cos(a), .30+.012*math.sin(a*3), .30+.10*math.sin(a)) for a in np.linspace(0, 6.283, 13)], .012), '#ff7a68'), ([ell((-3.62+.10*math.cos(a),.33,.30+.10*math.sin(a)), .022,.034,.022) for a in np.linspace(0, 6.283, 6)[:-1]], '#ffd05c')], .4)      # vòng sao đau trên ngón chân
    return [day, gi((-3.62,0,.30), 0, 'giayA'), gi((-3.50,0,-.12), 0, 'giayB'), dau]
SOCV = lambda ax, f, w=0: (lambda Q, n: mix(mix('#4c90ac', '#7cc0d0', ss(n[:,1]*.5+n[:,2]*.5+nz3(Q,9)*.3, -.5, .9)), '#fff2d0', ss(np.sin(Q[:,ax]*f+w), .45, .75)))
VAI = SOCV(1, 62)
def vo_chan(name, mo, k=1.0, col=VAI, lat=False):      # vỏ chăn trùm: mo(y) = nửa góc hở phía trước (độ)
    ys = [.482,.474,.450,.41,.36,.31,.27,.235,.19,.13,.07,.012]; rs = [.004,.055,.098,.132,.148,.146,.136,.136,.150,.168,.188,.205]
    def fn(U, V):
        y = np.interp(V, np.linspace(0,1,12), ys); r = np.interp(V, np.linspace(0,1,12), rs)*k; w = np.radians(np.interp(-y, [-a for a, _ in mo], [b for _, b in mo])); a = w+(2*np.pi-2*w)*U; r = r*(1+.055*np.sin(a*7+y*9)*np.clip((.34-y)*4, 0, 1)); return np.stack([r*np.sin(a), y+.010*np.cos(a*6)*(y < .05), r*.92*np.cos(a)-.006], 1)
    return grid(name, fn, 40, 26, col, jitter=.02, flip=lat, wrap=False)
MO = [(.482,0),(.462,12),(.44,40),(.38,56),(.30,54),(.245,34),(.20,10),(.18,3),(.0,3)]
@P('chan')
def f():      # chăn trùm kín người Vua. ao: chừa mặt · ma: khép kín thành con ma, hai mắt đen, miệng O, hai tay vải giơ lên. Gốc ở chân
    LOT = Y('#f6b49c', '#fff0dc'); ao = gop('ao', [vo_chan('a', MO), vo_chan('b', MO, .955, LOT, True)])
    def mep(s, y): w = math.radians(np.interp(-y, [-a for a, _ in MO], [b for _, b in MO])); r = np.interp(y, [.18,.25,.31,.36,.41,.45,.474], [.156,.138,.147,.150,.134,.100,.058]); return (s*r*math.sin(w), y, r*.94*math.cos(w)-.006)
    vien = nhe('vien', [(tube([mep(s, y) for y in (.19,.22,.25,.29,.33,.38,.42,.445,.462)], .010), '#fff2d0') for s in (-1,1)], .5); ao = gop('ao', [ao, vien])
    # con ma: tấm trước khép lại
    def fn(U, V): y = .470-.29*V; a = (U*2-1)*math.radians(66); r = np.interp(-y, [-.474,-.45,-.41,-.36,-.31,-.25,-.18], [.060,.100,.136,.153,.152,.143,.160])*1.02; return np.stack([r*np.sin(a), y, r*.94*np.cos(a)-.004], 1)
    mat = [([ell((s*.055,.372,.134), .030,.040,.012,(0,s*20,s*-10)) for s in (-1,1)], '#3c3450'), ([ell((0,.282,.142), .026,.034,.010)], '#3c3450'), ([ell((s*.055+.008,.386,.144), .008,.010,.004) for s in (-1,1)], '#fffaf0'), ([ell((s*.092,.318,.118), .017,.011,.008,(0,s*36,0)) for s in (-1,1)], HONG)]
    tay = [([cap((s*.125,.24,.03), (s*.215,.335,.07), .058,.046), ell((s*.232,.362,.078), .050,.056,.046)], VAI) for s in (-1,1)]
    return [ao, gop('ma', [grid('g', fn, 18, 10, VAI, jitter=.02, wrap=False), nhe('m', mat+tay, .6)])]
@P('gaubong')
def f():      # gấu bông ngồi, cao .34; gốc giữa mông. nút: than tayP (khớp vai phải nhìn từ trước là +x)
    N, S = Y('#c8926a','#f0c89c'), Y('#f0d4b0','#fff4e0')
    than = nhe('than', [([ell((0,.105,0), .092,.100,.080), ell((0,.245,.006), .088,.078,.076)]+[ell((s*.066,.312,0), .032,.032,.020) for s in (-1,1)]+[cap((s*.050,.04,.03), (s*.082,.036,.130), .036,.034) for s in (-1,1)]+[cap((-.080,.155,.02), (-.120,.09,.075), .030,.028)], N), ([ell((0,.100,.050), .058,.064,.040), ell((0,.224,.066), .042,.032,.028)]+[ell((s*.066,.312,.014), .018,.018,.012) for s in (-1,1)]+[ell((s*.084,.036,.158), .024,.024,.010) for s in (-1,1)], S), ([ell((s*.034,.262,.076), .0115,.013,.008) for s in (-1,1)]+[ell((0,.238,.093), .014,.010,.008)], '#4a3a40'), ([ell((s*.024,.166,.074), .030,.020,.012,(0,0,s*20)) for s in (-1,1)]+[ell((0,.166,.080), .012)], SAN)], .75)
    return [than, nhe('tayP', [([cap((.080,.155,.02), (.120,.09,.075), .030,.028)], N), ([ell((.124,.082,.092), .018,.018,.012)], S)], .7, pivot=(.080,.155,.02))]
@P('goivua')
def f():      # gối của Vua: phồng, góc có tua, thêu vương miện; gốc giữa đáy
    return nhe('goivua', [([box((0,.045,0), .17,.040,.11,.040), ell((0,.052,0), .160,.060,.098)], Y('#f8ece4','#fffaf0')), ([ell((s*.168,.045,t*.108), .020) for s in (-1,1) for t in (-1,1)], VANG), ([extr([(-.05,0),(-.05,.045),(-.025,.026),(0,.054),(.025,.026),(.05,.045),(.05,0)], .008, (0,.030,.110), (8,0,0))], VANG)], .7)
@P('den')
def f():      # đèn pin; gốc ở tay cầm, đầu đèn về +z
    return nhe('den', [([cyl((0,0,-.10), (0,0,.05), .026, n=14)], SAN), ([cyl((0,0,.05), (0,0,.105), .030,.052, n=16), cyl((0,0,-.115), (0,0,-.10), .028, n=14)], KEM), ([ell((0,0,.106), .046,.046,.018)], '#ffe99a'), ([box((0,.028,-.01), .009,.006,.020,.004)], VANG)], .8)

# ═════ bốn đèn lồng quái vật giấy. than (gốc ở tâm đèn) · m1 m2 m3 ba con mắt, nút riêng, tâm ở chính nó
MATQ = [(-.125,.055,.205), (.125,.055,.205), (0,.185,.170)]
def matq(name, iris, r=.066, mi='#2f6f62'):
    return nhe(name, [([ell((0,0,0), r,r*1.02,r*.62)], '#fffdf4'), ([ell((0,-.006,r*.36), r*.66,r*.68,r*.36)], iris), ([ell((0,-.006,r*.62), r*.36,r*.40,r*.20)], MUC), ([ell((r*.20,r*.24,r*.76), r*.15,r*.16,r*.08)], '#ffffff'), ([ell((0,r*.42,r*.02), r*1.10,r*.66,r*.80,(14,0,0))], mi)], .48)
def denlong(name, c0, c1, iris, mi, kieu):
    @P(name)
    def f():
        gan = lambda Q, n: mix(mix(c1, c0, ss(np.cos(Q[:,1]*64), -.55, .8)), '#fff4dc', ss(n[:,2]*.5+n[:,1]*.4, .55, 1.1)*.35)
        R = dict(tron=(.235,.215,.190), dai=(.205,.270,.180), bet=(.270,.195,.190), meo=(.240,.220,.190))[kieu]; T = [([ell((0,.035,0), *R)], gan), ([cyl((0,.035+R[1]*.90,0), (0,.035+R[1]*1.04,0), .080,.072, n=14), cyl((0,.035-R[1]*1.04,0), (0,.035-R[1]*.90,0), .072,.080, n=14)], '#8e5c6c')]
        T += [([cap((0,.035-R[1],0), (0,-.74,0), .014)], GO), ([ell((0,-.030-R[1]-.035*k,.0), .016-.002*k) for k in range(3)], VANG)]
        # miệng cười có răng sún, má
        T += [([ell((0,-.070,R[2]*.93), .100,.052,.024)], '#7c3450'), ([ell((0,-.092,R[2]*.93+.012), .052,.024,.018)], '#f48aa0'), ([box((s*.045,-.040,R[2]*.93+.018), .019,.020,.008,.006) for s in ((-1,1) if kieu != 'bet' else (0,))], '#fffdf4'), ([ell((s*.165,-.020,R[2]*.72), .030,.021,.018,(0,s*40,0)) for s in (-1,1)], '#ff9c9c')]
        if kieu == 'tron': T += [([cap((s*.12,.19,0), (s*.19,.32,.01), .036,.010) for s in (-1,1)], VANG)]
        if kieu == 'dai': T += [([cap((s*.05,.30,0), (s*.13,.41,.01), .012) for s in (-1,1)]+[ell((s*.135,.425,.01), .034) for s in (-1,1)], SAN)]
        if kieu == 'bet': T += [([ell((.25*math.cos(a),.05+.22*math.sin(a),-.02), .042,.055,.03,(0,0,math.degrees(a)-90)) for a in np.linspace(.35, 2.79, 7)], HONG)]
        if kieu == 'meo': T += [([extr([(-.07,0),(.07,0),(.012,.13)], .05, (.13,.18,0), (0,0,-18)), extr([(-.07,0),(.07,0),(-.012,.13)], .05, (-.13,.18,0), (0,0,18))], c1), ([cap((s*.15,-.05,.15), (s*.29,-.03+.03*k,.13), .006) for s in (-1,1) for k in (-1,1)], KEM)]
        for s in (-1,1): T += [([cap((s*R[0]*.9,-.02,0), (s*(R[0]+.09),.05,.05), .020), ell((s*(R[0]+.10),.070,.055), .032)], c1)]
        return [nhe('than', T, .52)]+[matq(f'm{i+1}', iris, mi=mi) for i in range(3)]
denlong('lq1', '#a8e4c0', '#58b894', '#4cb884', '#3f8f74', 'tron'); denlong('lq2', '#ffe08c', '#f0b040', '#f0a830', '#c8843c', 'dai'); denlong('lq3', '#f8c0d4', '#e88aac', '#5aa4d8', '#b8607c', 'bet'); denlong('lq4', '#a8d4f0', '#649cd0', '#f0a830', '#4a78ac', 'meo')

# ═════ hũ kẹo, mười dấu ngón tay
KEO_C = ['#f0826c', '#ffc84a', '#7cc8b4', '#b494e4', '#f29eb6']
def keo1(c, col, s=1.0, a=0):      # một viên kẹo gói xoắn hai đầu
    d = lambda u, v=0: (c[0]+(u*math.cos(a)-v*math.sin(a))*s, c[1]+(u*math.sin(a)+v*math.cos(a))*s, c[2]); return [([ell(c, .036*s,.030*s,.030*s,(0,0,math.degrees(a)))], lambda Q, n: mix(col, '#fffaf0', ss(np.sin(((Q[:,0]-c[0])*math.cos(a)+(Q[:,1]-c[1])*math.sin(a))*150/s), .25, .55)*.85)), ([cap(d(q*.032), d(q*.066,.0), .007*s,.024*s) for q in (-1,1)], col)]
@P('hukeo')
def f():      # hũ thủy tinh thấp bụng tròn; đúng 15 viên kẹo xếp ba tầng năm. nút: glass keo nap dau1 dau2 long1 long2
    kinh = nhe('glass', [(lathe([(0,.004),(.150,.006),(.185,.05),(.190,.20),(.170,.285),(.125,.325),(.125,.345),(.112,.345)], n=26), '#d8f0f4')], .9)
    keo = [q for t in range(3) for k in range(5) for q in keo1((.086*math.cos(k*1.2566+t*.6+.3), .062+.080*t, .086*math.sin(k*1.2566+t*.6+.3)), KEO_C[(k+t*2) % 5], 1.0, ((k*.55+t*.4) % 1.2)-.6)]
    nap = nhe('nap', [([cyl((0,.340,0), (0,.372,0), .138, n=22), ell((0,.398,0), .034)], SAN), ([cyl((0,.338,0), (0,.350,0), .146, n=22)], KEM)], .8)
    def ban(s, co):      # một bàn tay bé xíu in trên kính: năm đốm ngón; co = lòng bàn tay mờ
        q = lambda x, y, z=0: (lambda X: (X, y, math.sqrt(max(0, .1915**2-X*X))+z))(s*(.085+x))
        if co: x, y, z = q(-.002,.112); return [([ell((x,y,z-.002), .033,.030,.004,(0,s*24,0))]+[ell(q(a*.55,(b+.112)/2,-.002), .0085,.024,.004,(0,s*24,-s*r_)) for a, b, r_ in ((-.034,.172,-16),(-.011,.188,-4),(.013,.180,9),(.034,.160,24))], '#e4c0a8')]
        return [([ell(q(a,b), .0115,.0165,.0050,(0,s*24,-s*r_)) for a, b, r_ in ((-.058,.122,-70),(-.034,.176,-14),(-.011,.192,-3),(.013,.184,8),(.034,.164,20))], '#8a5464')]
    nhan = grid('nhan', lambda U, V: (lambda a, y: np.stack([.1925*np.sin(a), y, .1925*np.cos(a)], 1))((U*2-1)*math.radians(56), .088+.142*V), 26, 5, '#fff4dc', jitter=.01, wrap=False)
    vn = nhe('v', [(tube([(.194*math.sin(a), y, .194*math.cos(a)) for a in np.linspace(-.98, .98, 15)], .0055), SAN) for y in (.088,.230)], .5)
    return [kinh, gop('nhan', [nhan, vn]), nhe('keo', keo, .6), nap]+[nhe(f'dau{i+1}', ban(s, 0), .6) for i, s in enumerate((-1,1))]+[nhe(f'long{i+1}', ban(s, 1), .6) for i, s in enumerate((-1,1))]

# ═════ vết chân
def vet(name, n, col, s=1.0, du=False):
    @P(name)
    def f():
        O = []
        for k in range(n):
            if du: p = [ell((0,.005,.012), .030,.007,.042)]+[ell((-.024+.024*i,.005,-.040-.006*(i == 1)), .0125,.007,.015) for i in range(3)]
            else: p = [ell((0,.006,.022), .040,.009,.034)]+[ell((x,.006,z), .0155,.009,.020,(0,r,0)) for x, z, r in ((-.044,-.012,24),(-.016,-.036,8),(.016,-.036,-8),(.044,-.012,-24))]
            O.append(nhe(f'v{k+1}', [(p, col)], .32))
        return O
vet('vetcam', 4, '#ffb05c'); vet('vetlam', 4, '#9cc4f0'); vet('vetkem', 4, '#fff0c8'); vet('vetdu', 2, '#d0b4ff', du=True)

# ═════ ba con mèo ngồi, nhìn về +z; gốc giữa đáy, cao .42. nút: than dau duoi (mo nham là con của phần đầu, làm rời cùng khớp cổ)
def meo(name, c0, c1, kieu):
    @P(name)
    def f():
        def long(Q, n):
            c = mix(mix(c1, c0, ss(n[:,1]*.5+n[:,2]*.4, -.6, .5)), '#fffaf0', ss(n[:,1], .6, 1.1)*.25)
            if kieu == 'van': c = np.where(((np.sin(Q[:,1]*78+np.abs(Q[:,0])*30) > .55) & (Q[:,2] < .055))[:,None], hexrgb(c1), c)
            if kieu == 'dom': c = np.where((nz3(Q, 9, 5) > .22)[:,None], hexrgb('#e8a06c'), np.where((nz3(Q, 9, 8) > .30)[:,None], hexrgb('#7c6c80'), c))
            return c
        kem = Y('#f0e0d4','#fffaf0'); co = (0,.235,.015)
        than = nhe('than', [([ell((0,.115,-.015), .105,.118,.110), ell((0,.195,.010), .076,.080,.072)]+[ell((s*.070,.055,.030), .050,.056,.070) for s in (-1,1)], long), ([ell((0,.155,.050), .050,.075,.036)]+[cap((s*.034,.13,.060), (s*.034,.026,.090), .024,.022) for s in (-1,1)]+[ell((s*.034,.018,.100), .027,.018,.030) for s in (-1,1)], kem)]+([([ring((0,.222,.012), .062,.010, 'y', 18)], SAN), ([ell((0,.206,.078), .016)], VANG)] if kieu == 'xam' else []), .55)
        D = [([ell((0,.305,.022), .098,.080,.078)], long), ([extr([(-.036,0),(.036,0),(.012,.075)], .024, (.062,.352,.010), (0,0,-16)), extr([(-.036,0),(.036,0),(-.012,.075)], .024, (-.062,.352,.010), (0,0,16))], c0), ([extr([(-.020,0),(.020,0),(.007,.044)], .010, (.062,.360,.022), (0,0,-16)), extr([(-.020,0),(.020,0),(-.007,.044)], .010, (-.062,.360,.022), (0,0,16))], HONG), ([ell((s*.020,.277,.090), .024,.018,.016) for s in (-1,1)], kem), ([ell((0,.290,.103), .010,.007,.007)], '#f07a8c'), ([cap((s*.036,.281+.008*k,.090), (s*.120,.284+.022*k,.080), .0022) for s in (-1,1) for k in (-1,0,1)], '#fffaf0'), ([ell((s*.062,.280,.074), .015,.010,.007,(0,s*30,0)) for s in (-1,1)], '#ffa8a8')]
        dau = nhe('dau', D, .55, pivot=co)
        mo = nhe('mo', [([ell((s*.040,.316,.086), .021,.023,.013,(0,s*18,0)) for s in (-1,1)], '#d8f08c' if kieu != 'xam' else '#ffe07a'), ([ell((s*.041,.316,.097), .0085,.0185,.005,(0,s*18,0)) for s in (-1,1)], MUC), ([ell((s*.041+.006,.325,.101), .005,.006,.003) for s in (-1,1)], '#ffffff')], .55, pivot=co)
        nham = nhe('nham', [([tube([(s*.040-.022+.022*k, .312+(.007 if k != 1 else 0)*-1+(.0085 if k == 1 else 0), .093-.004*abs(k-1)) for k in range(3)], .0040) for s in (-1,1)], '#54405c')], .6, pivot=co)
        duoi = nhe('duoi', [(tube(curve([(0,.06,-.10),(.10,.045,-.13),(.19,.075,-.09),(.215,.16,-.06),(.180,.235,-.05),(.205,.285,-.045)], 3), .026,.020), long)], .55, pivot=(0,.06,-.10))
        return [than, dau, mo, nham, duoi]
meo('meocam', '#f6a860', '#d07838', 'van'); meo('meoxam', '#a0b4d4', '#6c84b0', 'xam'); meo('meokem', '#fbeedc', '#dcc4b0', 'dom')
@P('ca')
def f(): return nhe('ca', [([ell((0,0,0), .060,.030,.018)], Y('#5a9cc8','#c0e4f0')), ([extr([(0,0),(-.045,.034),(-.045,-.034)], .010, (-.050,0,0))], '#5a9cc8'), ([ell((.036,.008,.016), .007,.007,.004)], MUC)], .7)

# ═════ khung gương rỗng: Vua tưởng cái gương
@P('khung')
def f():      # khung bầu dục đứng, ruột rỗng, chân gỗ, nơ kẹo trên đỉnh; gốc giữa đáy, mặt nhìn +z
    e = [(.30*math.cos(a), .52+.42*math.sin(a), 0) for a in np.linspace(0, 2*math.pi, 33)]; v = [(.335*math.cos(a), .52+.455*math.sin(a), 0) for a in np.linspace(0, 2*math.pi, 25)[:-1]]
    return nhe('khung', [(tube(e, .034), Y('#d89a3c','#ffe08c')), ([ell(q, .022) for q in v], KEM), ([cap((s*.05,.07,0), (s*.23,.02,z), .024) for s in (-1,1) for z in (-.12,.12)], '#a8745c'), ([ell((s*.075,1.005,.01), .070,.045,.024,(0,0,s*20)) for s in (-1,1)]+[ell((0,1.0,.016), .030)], HONG)], .6)
@P('quang')
def f():      # vòng sáng đèn pin: ba đĩa mờ chồng lên nhau; gốc ở tâm, mặt nhìn +z
    O = []
    for i, (nm, r) in enumerate((('glass1',.66),('glass2',.54),('glass3',.40))):
        me = bpy.data.meshes.new(nm); n = 40; me.from_pydata([B((0,0,.004*i))]+[B((r*math.cos(a), r*math.sin(a), .004*i)) for a in np.linspace(0, 2*math.pi, n+1)[:-1]], [], [(0, k+1, (k+1) % n+1) for k in range(n)]); me.update(); o = link(bpy.data.objects.new(nm, me)); paint(o, '#ffe69c' if i < 2 else '#fff6cc', ao=0, jitter=0); vmat(o, nm); O.append(o)
    return O
@P('tat')
def f():      # chiếc tất thừa của chương 8: mũi +x, hai chấm vàng như má
    s = .80; c = ('#5a9cc8','#fff6e2'); ong = tube([(-.035*s,.215*s,0),(-.036*s,.15*s,0),(-.034*s,.085*s,0),(-.018*s,.042*s,0),(.03*s,.030*s,0),(.075*s,.030*s,0)], .038*s, .034*s)
    return nhe('tat', [(ong, soc(c[0], c[1], 85/s)), (ell((.078*s,.030*s,0),.033*s,.032*s,.034*s), c[0]), (ell((-.036*s,.036*s,0),.032*s,.034*s,.035*s), c[0]), (ring((-.035*s,.216*s,0),.035*s,.012*s,n=14), c[0]), (ell((-.035*s,.150*s,.038*s),.012*s,.012*s,.006*s), VANG)], .7)
@P('thua')
def f():      # đồ thừa ra trong túi Bé Dư: viên bi (ch.1), trái dừa (ch.3), kẹo (ch.5), vỏ trứng (ch.6), bánh quy (túi). Mỗi món một nút, gốc ở tâm đáy
    bi = nhe('bi', [([ell((0,.045,0), .045)], lambda Q, n: mix(mix('#3c98ac','#a4e2e2', ss(n[:,1],-.6,.9)), '#ffe08a', ss(-np.abs(Q[:,0]+.5*(Q[:,1]-.045)+.008*np.sin(Q[:,1]*90)), -.011, -.005))), ([ell((-.014,.066,.036), .009,.009,.005)], '#ffffff')], .9)
    dua = nhe('dua', [([ell((0,.062,0), .064,.060,.062)], Y('#d8902c','#ffd468')), ([ell((0,.114,0), .024,.012,.024)], '#a8783c'), ([ell((.016*math.cos(t),.124,.016*math.sin(t)), .020,.006,.010,(0,-math.degrees(t),18)) for t in (.3,2.4,4.5)], '#7cb85c'), ([ell((-.014+.014*k,.080-.014*(k % 2),.056), .006,.006,.004) for k in range(3)], '#8e5c34')], .8)
    trung = nhe('trung', [([ell((0,.050,0), .046,.050,.046)], lambda Q, n: np.where((nz3(Q, 40, 3) > .30)[:,None], hexrgb('#c8a8e8'), mix('#f4e2d0','#fffaf0', ss(n[:,1],-.5,.8)))), (tube([(.046*math.sin(a), .060+(.010 if k % 2 else -.008), .046*math.cos(a)) for k, a in enumerate(np.linspace(-1.5, 1.5, 9))], .0035), '#a88468')], .8)
    banh = nhe('banh', [([cyl((0,.050,-.010), (0,.050,.010), .050, n=20)], Y('#dca05c','#f7d79c')), ([ell((a,.050+b,.011), .008,.008,.004) for a, b in ((.012,.018),(-.020,.010),(.022,-.012),(-.006,-.022))], '#7a4a34')], .8)
    return [bi, dua, nhe('keo', keo1((0,.036,0), '#f0826c', 1.15), .8), trung, banh]
@P('keo15')
def f(): return [nhe(f'k{i+1}', keo1((0,0,0), KEO_C[(i+i//5) % 5], 1.25), .7) for i in range(15)]
@P('chandoi')
def f():      # tấm chăn quàng chung qua hai vai: ôm sát hai bạn, sau lưng cao, trước ngực thấp cho hở mặt, hai mép khép gần nhau. Gốc giữa hai bạn
    def fn(k):
        def g(U, V):
            w = math.radians(17); a = w+(2*np.pi-2*w)*U; c, s_ = np.cos(a), np.sin(a); y1 = .205-.080*c; y = y1+(.016-y1)*V; q = (1+.16*V+.045*np.sin(a*11)*V**1.5-.05*(1-V)**6)*k
            return np.stack([.292*q*np.sign(s_)*np.abs(s_)**.80, y+.010*np.sin(a*3)*(1-V), .176*q*np.sign(c)*np.abs(c)**.86-.010], 1)
        return g
    mep = [tuple(fn(1.0)(np.array([u]), np.array([0.0]))[0]) for u in np.linspace(0, 1, 40)]
    return gop('chandoi', [grid('a', fn(1.0), 60, 14, SOCV(1, 62, 1.2), jitter=.02, wrap=False), grid('b', fn(.955), 46, 6, Y('#f6b49c','#fff0dc'), jitter=.02, flip=True, wrap=False), nhe('m', [(tube(mep, .013), '#fff2d0')], .5)])
@P('duoixu')
def f():      # đuôi Ớt xù to như chổi rửa chai: gai lông tua tủa; gốc ở tâm cuộn đuôi
    D = [(math.cos(p)*math.sqrt(1-u*u), math.sin(p)*math.sqrt(1-u*u), u) for k in range(58) for u, p in [(1-2*(k+.5)/58, k*2.39996)]]
    return nhe('duoixu', [([ell((0,0,0), .20,.20,.13)], Y('#6cb45c','#b8e884'))]+[([cap((d[0]*.15,d[1]*.15,d[2]*.09), (d[0]*(.27+.045*(k % 3)),d[1]*(.27+.045*(k % 3)),d[2]*.20), .050,.026) for k, d in enumerate(D) if k % 3 == j], c) for j, c in enumerate(('#ffc04c','#ffe07a','#b4dc64'))], .45)
@P('mado')
def f():      # hai má đỏ bừng gắn lên khớp đầu Bé Dư
    return nhe('mado', [([ell((s*.0775,.031,.106), .034,.025,.012,(0,s*30,0)) for s in (-1,1)], lambda Q, n: mix('#ff5a80', '#ff9cb0', ss(np.hypot((np.abs(Q[:,0])-.0775)/.034, (Q[:,1]-.031)/.025), .5, 1.0)))], .8)
@P('ongu')
def f():      # ổ ngủ của Vua: nệm, chăn đắp ngang ngực; gối là món rời. Gốc giữa đáy nệm. Vua nằm nghiêng, đầu về -x. nút: nem dap
    nem = nhe('nem', [([box((0,.050,0), .52,.050,.27,.040)], soc('#fff6e6','#f8c8b4',30,0)), ([box((0,.012,0), .54,.012,.29,.010)], '#c49464')], .7)
    return [nem, nhe('dap', [([ell((.10,.150,.0), .360,.130,.235), box((.14,.105,0), .335,.040,.262,.035)], Y('#5a9cb4','#9cd0dc')), ([ell((.02+.17*k,.151,0), .034,.131-.004*abs(k-.6),.238-.03*abs(k-.6)) for k in range(3)], '#fff2d0'), ([cap((-.215,.115,-.23), (-.225,.225,-.05), .030), cap((-.225,.225,-.05), (-.225,.205,.10), .030), cap((-.225,.205,.10), (-.210,.110,.245), .030)], '#fff2d0')], .8)]
@P('bive')
def f():      # viên bi thứ mười, lau sáng bóng; gốc ở đáy
    return nhe('bive', [([ell((0,.048,0), .048)], lambda Q, n: mix(mix('#3c98ac','#a4e2e2', ss(n[:,1],-.6,.9)), '#ffe08a', ss(-np.abs(Q[:,0]+.5*(Q[:,1]-.048)+.008*np.sin(Q[:,1]*90)), -.012, -.005))), ([ell((-.016,.070,.037), .012,.011,.006), ell((.018,.034,.043), .005)], '#ffffff')], 1.0)
P.run()
