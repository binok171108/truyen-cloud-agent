# đồ vật chương 14: năm khách vải, khúc gỗ mặt lạnh 2, 4, 8 gang, kéo, nơ, dây lưng, khăn, cuộn vải, rèm, đèn chùm, áo thử, mũ Nếp, chữ kêu
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch14/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, GODAM, CHI = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a8785c', '#4c4658'
G = .12      # một gang
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.012):
    obs = []
    for prims, col, *rr in parts:
        claylib.RES = rr[0] if rr else res; bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
bong = lambda a, b: (lambda Q, n: mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)))
VAI = bong('#e8a840', '#ffdc84')      # vải vàng của Vua
# ── năm vị khách bằng vải: gốc dưới đất giữa ghế, mặt +z. than; dau, ngu (tâm ở cổ y .515); tay1 (mở), tay2 (khép)
def khach(da, da2, ao, ao2, toc, kieu):
    NY = .515; hy = .625
    than = nhe('than', [
        (lathe([(0,.262),(.105,.268),(.118,.32),(.100,.42),(.070,.50),(.045,.525),(0,.53)], n=20, kz=.86), bong(ao, ao2), .8),
        ([cap((s*.055,.300,.03),(s*.062,.292,.205), .040,.036) for s in (-1,1)], bong(ao, ao2), .45), ([cap((s*.062,.285,.21),(s*.064,.125,.225), .028,.026) for s in (-1,1)], bong(da, da2), .4), ([ell((s*.064,.100,.250), .036,.030,.055) for s in (-1,1)], bong('#8e6656', '#c49464'), .4),
        ([ell((0,y,z), .013,.013,.008) for y, z in ((.46,.076),(.40,.094),(.34,.103))], KEM, .3), (ring((0,.505,0), .056,.016,n=14), KEM, .35)], .6)
    f = .108
    mat_ = [([ell((s*.044,hy+.010,f-.004), .0165,.020,.009) for s in (-1,1)], '#3c3038', .42), ([ell((s*.044-.005,hy+.017,f+.004), .005,.006,.003) for s in (-1,1)], '#ffffff', .25), ([ell((s*.074,hy-.030,f-.026), .020,.013,.010) for s in (-1,1)], '#f29ab4', .3), (tube([(-.030,hy-.034,f-.003),(-.014,hy-.046,f+.001),(0,hy-.050,f+.002),(.014,hy-.046,f+.001),(.030,hy-.034,f-.003)], .0055), '#8a5058', .25), ([cap((s*.030,hy-.027,f-.004),(s*.030,hy-.041,f-.004), .0035) for s in (-1,1)], '#8a5058', .2)]
    H = [(ell((0,hy,0), .120,.112,.108), bong(da, da2), .85), (cap((0,.50,0),(0,.56,0), .036), da, .4)]+mat_
    if kieu == 0:      # mũ chóp cao, kính một mắt, ria
        H += [(lathe([(0,.690),(.150,.690),(.156,.702),(.088,.712),(.092,.880),(.080,.892),(0,.892)], n=24), bong('#4c5878', '#8094b8'), .8), (ring((0,.730,0), .091,.014,n=20), SAN, .4), (ring((.044,hy+.010,f+.004), .027,.0045,axis='z',n=16), VANG, .3), ([cap((s*.004,hy-.018,f+.004),(s*.042,hy-.010,f-.002), .010,.004) for s in (-1,1)], '#8a5a44', .35)]
    if kieu == 1:      # bà búi tóc, vòng ngọc
        H += [(ell((0,hy+.030,-.022), .128,.106,.104), bong('#c8bcd0', '#f4eef4'), .8), (ell((0,hy+.145,-.030), .062,.055,.060), bong('#c8bcd0', '#f4eef4'), .6), (cap((-.075,hy+.135,.0),(.075,hy+.165,-.02), .007), VANG, .3), ([ring((s*.044,hy+.010,f+.004), .025,.004,axis='z',n=14) for s in (-1,1)]+[cap((-.020,hy+.012,f+.008),(.020,hy+.012,f+.008), .0035)], LAM, .3)]
    if kieu == 2:      # bé tóc xoăn cầm kẹo
        g = np.random.default_rng(5); H += [([ell((.105*math.sin(a)*math.cos(b),hy+.030+.088*math.sin(b),-.020+.088*math.cos(a)*math.cos(b)), .046) for a, b in [(k*.72+.36*(j%2), (-.1,.55,1.15)[j]) for j in range(3) for k in range(9 if j < 2 else 4)] if not (math.cos(a) > .45 and b < .5)], bong('#c86848', '#f0a070'), .36)]
    if kieu == 3:      # hai bím tóc, nơ
        H += [(ell((0,hy+.034,-.024), .129,.104,.104), bong('#e0a848', '#ffdc88'), .8)]+[([ell((s*(.128+.012*k),hy-.010-.045*k,-.004), .030-.002*k,.029,.030-.002*k) for k in range(4) for s in (-1,1)], bong('#e0a848', '#ffdc88'), .4), ([ell((s*.172,hy-.182,-.004), .020,.012,.014) for s in (-1,1)]+[ell((s*(.128+q),hy+.018,.018), .024,.018,.012) for s in (-1,1) for q in (-.022,.022)], SAN, .3)]
    if kieu == 4:      # mũ nồi, khuyên tai
        H += [(ell((0,hy+.022,-.026), .127,.100,.100), bong('#5c4854', '#947888'), .8), (ell((.022,hy+.098,-.006), .132,.046,.116, (0,0,-10)), bong('#3f8088', '#7cc4c0'), .7), (cap((.030,hy+.140,-.006),(.036,hy+.165,-.006), .007), '#3f8088', .3), ([ell((s*.118,hy-.040,.010), .014) for s in (-1,1)], VANG, .35)]
    dau = nhe('dau', H, .6, (0,NY,0)); ngu = nhe('ngu', [([ell((s*.044,hy+.011,f-.001), .021,.024,.0105) for s in (-1,1)], bong(da, da2), .42), ([tube([(s*.044-.016,hy+.007,f+.010),(s*.044,hy+.001,f+.012),(s*.044+.016,hy+.007,f+.010)], .0036) for s in (-1,1)], '#3c3038', .25), (ell((0,hy-.044,f), .016,.014,.007), '#8a5058', .3)], .5, (0,NY,0))
    def tay(ten, w, y, z): return nhe(ten, [([tube([(s*.085,.470,.01),(s*(.115+w*.4),.425,.075),(s*(.030+w),y,z)], .024) for s in (-1,1)], bong(ao, ao2), .42), ([ell((s*(.026+w),y+.012,z+.012), .024,.034,.030) for s in (-1,1)], bong(da, da2), .42)])
    return [than, dau, ngu, tay('tay1', .11, .46, .150), tay('tay2', .0, .45, .165)]
@P('khach1')
def f(): return khach('#f0c8a4', '#fde4cc', '#4a7c9c', '#8cbcd8', None, 0)
@P('khach2')
def f(): return khach('#f4d0b4', '#ffeadc', '#a07ac0', '#d8bcec', None, 1)
@P('khach3')
def f(): return khach('#d8a078', '#f0c49c', '#4a9478', '#94d0ac', None, 2)
@P('khach4')
def f(): return khach('#f4d0b4', '#ffeadc', '#e07890', '#f8b8c4', None, 3)
@P('khach5')
def f(): return khach('#c98a60', '#e8b48c', '#e0705c', '#f8a890', None, 4)
# khăn quàng quanh cổ khách: gốc như khách
@P('khan')
def f(): return nhe('khan', [([ring((0,y,.002), r,.030,n=22) for y, r in ((.515,.078),(.548,.070))], VAI, .55), (box((.050,.418,.104), .034,.090,.010,.008,(8,0,-6)), VAI, .6), (box((-.012,.442,.112), .032,.064,.010,.008,(10,0,8)), VAI, .6), ([cap((.018+.014*k,.336,.092),(.015+.014*k,.300,.090), .006) for k in range(5)], SAN, .25), (ell((.024,.518,.090), .036,.032,.024), bong('#e8a840','#ffe49c'), .5)])
# ── khúc gỗ: tâm ở giữa khúc, dài theo x; mỗi gang một sắc gỗ, mặt lạnh tanh (mắt nửa khép, miệng ngang)
def khucgo(n):
    L, h, d = n*G, .046, .040
    def mau(Q, nn): k = np.floor((Q[:,0]+L/2)/G+1e-4).astype(int) % 2; c = np.where(k[:,None] == 0, mix('#d8a468', '#f4d098', ss(nn[:,1]*.6+nn[:,2]*.5, -.5, .9)), mix('#b87c4c', '#dca874', ss(nn[:,1]*.6+nn[:,2]*.5, -.5, .9))); return c
    parts = []
    for k in range(n): parts.append((box((-L/2+G*(k+.5),0,0), G/2-.0015,h,d,.007), (lambda a, b: bong(a, b))(*(('#d8a468','#f8d8a4') if k % 2 == 0 else ('#b47848','#dcaa78'))), .6))
    e, w = .030 if n == 2 else .040, 1.0 if n == 2 else 1.25; z = d+.001
    parts += [([ell((s*e*w,.010,z), .0175*w,.0175*w,.006) for s in (-1,1)], '#fffdf8', .5), ([ell((s*e*w,.004,z+.005), .0085*w,.0095*w,.004) for s in (-1,1)], '#3c3038', .4), ([box((s*e*w,.0195*w+.001,z+.003), .0195*w,.0095*w,.006,.003) for s in (-1,1)], '#c89058' if n == 2 else '#c49058', .4), ([cap((-.020*w,-.024*w,z+.002),(.020*w,-.024*w,z+.002), .0038*w)], '#6a4450', .35)]
    return nhe('go', parts, .6, None, 34)
@P('go2')
def f(): return khucgo(2)
@P('go4')
def f(): return khucgo(4)
@P('go8')
def f(): return khucgo(8)
@P('so')
def f(): return [chu(f's{k}', str(k), .34, .045, (0,-.08,0), '#e8604c', hi='#ffb49c') for k in range(1, 9)]
# ── kéo: tâm ở ốc; lưỡi theo +x, tay cầm theo -x. baA, baB xoay quanh ốc
@P('keo')
def f():
    L = []
    for s, n, c, d in ((1,'baA','#e8604c','#ffa08c'),(-1,'baB','#e8604c','#ffa08c')):
        L.append(nhe(n, [(extr([(-.02,-.012*s),(.03,-.016*s),(.175,-.001*s),(.178,.004*s),(.05,.018*s),(-.02,.012*s)][::s], .009, (0,0,.005*s)), bong('#a8bccc','#f4fafc')), (cap((-.01,0,.005*s),(-.065,.030*s,.005*s), .011,.013), bong(c,d), .45), (ring((-.108,.050*s,.005*s), .040,.013,axis='z',n=18), bong(c,d), .5)], .7, (0,0,0)))
    L[0] = fuse('baA', [L[0], nhe('oc', [(cyl((0,0,-.010),(0,0,.016), .012, n=12), VANG)], .8)], (0,0,0)); L[0].name = 'baA'; return L
@P('no')
def f():      # nơ hồng: tâm ở nút thắt, rộng .19
    q = lambda Q, n: mix(mix('#e06c94', '#ffc0d4', ss(n[:,1]*.5+n[:,2]*.7, -.3, .95)), '#fff4f4', (np.abs(np.abs(Q[:,1])/(np.abs(Q[:,0])*.62+.012)-.80) < .09)*.75)
    return nhe('no', [([ell((s*.052,.004,0), .050,.040,.021,(0,0,s*10)) for s in (-1,1)], q, .85), ([extr([(s*.006,-.010),(s*.030,-.010),(s*.066,-.080),(s*.046,-.074),(s*.034,-.088)][::s], .012, (0,0,-.006)) for s in (-1,1)], bong('#d8608a','#f8a8c0')), (ell((0,0,.008), .021,.023,.020), bong('#e8608c','#ffd0dc'), .6)], .7)
@P('daylung')
def f():      # dây lưng xanh 4 gang nằm theo x, khoá vàng ở giữa
    return nhe('day', [(box((0,0,0), .235,.052,.007,.006), bong('#3f84a8','#94d0e8')), ([box((0,y,.0075), .228,.004,.002,.001) for y in (-.040,.040)], KEM, .4), ([box((x,0,.013), .009,.060,.010,.006) for x in (-.050,.050)]+[box((0,y,.013), .058,.010,.010,.006) for y in (-.052,.052)], bong('#e0a030','#ffe49a')), (cap((0,-.048,.022),(0,.020,.022), .0065), VANG, .4), ([ell((x,0,.007), .010,.010,.004) for x in (.10,.135,.17)], CHI, .3)])
@P('cuonrb')
def f():      # trục ruy băng: tâm ở trục, xoay quanh x
    return nhe('cuon', [(cyl((-.10,0,0),(.10,0,0), .075, n=26), lambda Q, n: mix('#3f84a8','#8cc8e4', ss(np.sin(np.hypot(Q[:,1],Q[:,2])*260), -.4, .7)*.6+.2), .9), ([cyl((s*.10,0,0),(s*.118,0,0), .098, n=26) for s in (-1,1)], bong('#c49464','#f2d09c'), .9), ([cap((s*.120,0,0),(s*.120,.080*math.sin(a),.080*math.cos(a)), .008) for a in (0,2.09,4.19) for s in (-1,1)], KEM, .3), (cap((-.18,0,0),(.30,0,0), .012), GODAM, .4)])
# ── cuộn vải của Vua: dựng đứng, mép vải xoè, sao kem
@P('cuonvai')
def f():
    H = .86
    def F(U, V): a = U*6.2832*2.2; r = .125+.016*U; k = np.clip((U-.93)/.07, 0, 1); return np.stack([r*np.cos(a)+k*.10, .02+V*H, r*np.sin(a)+k*.03], 1)
    o = grid('v', F, np.linspace(0,1,76), np.linspace(0,1,7), lambda Q, n: mix(mix('#e8a840','#ffdc84', ss(n[:,2]*.6+n[:,0]*-.4, -.6, .9)), '#fff2c8', ((np.abs(Q[:,1]-.04) < .018) | (np.abs(Q[:,1]-.86) < .018))*1.0), wrap=False, jitter=.004)
    sao = [(extr([(x*1.0, y) for x, y in star(.026,.011)], .006, (.143*math.sin(a),y,.143*math.cos(a)), (0,math.degrees(a),0)), '#fff8e0', .6) for a, y in ((-.7,.22),(.05,.36),(.75,.24),(-.45,.55),(.42,.60),(1.1,.50),(-1.1,.42),(-.05,.74),(.95,.76),(-.9,.76))]
    return fuse('cuonvai', [o, nhe('loi', [(cyl((0,0,0),(0,H+.09,0), .036, n=16), bong('#c49464','#f2d09c')), (cyl((0,.0,0),(0,.022,0), .150, n=24), '#e8b04c', .8), (cyl((0,H+.012,0),(0,H+.022,0), .130, n=26), lambda Q, n: mix('#e0a040','#ffe098', (np.sin(np.hypot(Q[:,0],Q[:,2])*320) > 0)*1.0), .9)]+sao, .7)])
# miếng vải tay áo: dài 1 theo +x (gốc ở đầu trái), rộng .15 theo y, dập nhẹ
@P('vaitay')
def f():
    return grid('vaitay', lambda U, V: np.stack([U, (V-.5)*.15, .010+.007*np.sin(U*34+V*2)+.004*np.sin(V*9)], 1), np.linspace(0,1,41), np.linspace(0,1,9), lambda Q, n: mix(mix('#eab04c','#ffe090', ss(np.sin(Q[:,0]*34), -1, 1)), SAN, (np.abs(Q[:,1]) > .062)*.9), wrap=False, jitter=.004, flip=True)
@P('banvai')
def f():      # bàn may lưu động trên sân khấu: mặt nghiêng 35 độ, tâm mặt bàn ở y .36, z 0, dài 1.24
    return nhe('ban', [(box((0,.338,0), .62,.020,.21,.008,(35,0,0)), bong('#ecd4b0','#fff4e0')), (box((0,.312,0), .64,.013,.23,.008,(35,0,0)), bong('#c49464','#e8c090')), (box((0,.212,.196), .64,.018,.018,.008,(35,0,0)), SAN), ([cap((s*.50,.31,.02),(s*.50,.02,.15), .020,.017) for s in (-1,1)]+[cap((s*.50,.32,-.03),(s*.50,.02,-.17), .020,.017) for s in (-1,1)], bong('#3c7894','#74b0cc'), .45), ([ell((s*.50,.022,z), .028,.022,.028) for s in (-1,1) for z in (.15,-.17)], CHI, .35)], .6)
# ── rèm: hai cánh (tâm ở góc trên ngoài); gốc giữa sân, dưới đất. mép dưới vàng
@P('rem')
def f():
    Y0, Y1, WW = .372, 2.16, 2.13
    def vai(name, s):
        F = lambda U, V: np.stack([s*(.002+U*WW), Y1-V*(Y1-Y0), np.sin(U*62)*(.018+.026*V)+.012*np.sin(U*17)], 1)
        mau = lambda Q, n: mix(mix('#a44e7c', '#f8a298', ss(np.sin(np.abs(Q[:,0]-s*.002)/WW*62), -1, 1)), '#ffd070', ss(-Q[:,1], -.455, -.445))
        o = grid(name, F, np.linspace(0,1,73), [0,.05,.35,.7,.93,.953,.954,1], mau, wrap=False, jitter=.004, flip=(s > 0)); set_pivot(o, (s*WW,Y1,0)); return o
    return [vai('remA', -1), vai('remB', 1)]
@P('denchum')
def f():      # đèn chùm: tâm ở móc treo
    A_ = np.linspace(0,6.283,9)[:-1]
    return nhe('den', [(cap((0,0,0),(0,-.20,0), .009), VANG, .4), (lathe([(0,-.17),(.03,-.19),(.045,-.24),(.025,-.30),(.05,-.36),(.02,-.42),(0,-.43)], n=14), bong('#e0a030','#ffe49a'), .8), (ring((0,-.32,0), .24,.013,n=26), bong('#e0a030','#ffe49a'), .5), ([tube([(.03*math.cos(a),-.25,.03*math.sin(a)),(.13*math.cos(a),-.24,.13*math.sin(a)),(.24*math.cos(a),-.32,.24*math.sin(a))], .008) for a in A_], VANG, .3), ([cyl((.24*math.cos(a),-.31,.24*math.sin(a)),(.24*math.cos(a),-.255,.24*math.sin(a)), .017, n=10) for a in A_], KEM, .5), ([ell((.24*math.cos(a),-.225,.24*math.sin(a)), .021,.032,.021) for a in A_], '#fff4b8', .4), ([ell((.24*math.cos(a),-.365,.24*math.sin(a)), .013,.022,.013) for a in A_]+[ell((0,-.455,0), .022,.032,.022)], '#bfe6f2', .35)])
@P('micro')
def f(): return nhe('micro', [(cap((0,-.09,0),(0,.05,0), .013,.017), bong('#4c5878','#8094b8'), .5), (ell((0,.082,0), .036,.038,.036), bong('#b8c4d4','#f4f8fc'), .6), (ring((0,.058,0), .025,.007,n=14), VANG, .4)])
@P('munep')
def f():      # mũ thợ may: chóp thấp nghiêng, dây thước vàng, kim cài, lông vũ
    return nhe('mu', [(lathe([(0,.0),(.105,.0),(.112,.010),(.062,.018),(.056,.100),(.045,.112),(0,.114)], n=22), bong('#3f7f98','#84c4d4'), .8), (ring((0,.030,0), .062,.013,n=18), VANG, .45), ([box((.062*math.sin(a),.030,.062*math.cos(a)+.013), .0025,.008,.002,.001) for a in (-.6,-.3,0,.3,.6)], CHI, .3), (ell((.054,.085,.030), .016,.050,.012,(0,0,-24)), SAN, .5), (ell((-.045,.040,.050), .018), HONG, .4)])
# ── áo thử của Vua: thân áo hở cổ (gắn vào khớp spine, y 0 = khớp hông), cúc lệch
@P('aothu')
def f():
    return nhe('ao', [(lathe([(.052,.098),(.060,.092),(.070,.055),(.080,.010),(.100,-.045),(.094,-.047),(.072,.008),(.060,.055),(.050,.090)], n=24, kz=.92), VAI, .9), (ring((0,-.046,0), .097,.0085,n=24), SAN, .35), ([ell((.004+.006*(k%2),.062-.034*k,.069+.0095*k), .0085,.0085,.005) for k in range(3)], KEM, .35), (ring((0,.095,0), .055,.0095,n=20), SAN, .4)])
@P('coao')
def f():      # cổ áo choàng: vành lông kem, khoá vàng (gắn khớp spine, y .092 là vai)
    return nhe('co', [([ell((.066*math.sin(a),.094+.004*math.cos(a*3),.060*math.cos(a)), .0215,.020,.0215) for a in np.linspace(0,6.283,15)[:-1]], bong('#ecdccc','#fffdf6'), .36), (ell((0,.082,.078), .017,.017,.010), bong('#e0a030','#ffe49a'), .5)])
@P('aoguong')
def f():      # áo choàng của Vua trong gương: gốc dưới chân, xoè sau lưng
    F = lambda U, V: np.stack([(.060+.10*V+.055*V*V)*np.sin((U-.5)*4.3)*1.0, .222-V*.212, -(.052+.075*V)*np.cos((U-.5)*4.3)+.008*np.sin(U*40)*V], 1)
    return fuse('ag', [grid('a', F, np.linspace(0,1,29), np.linspace(0,1,7), lambda Q, n: mix(mix('#e8a840','#ffd87c', ss(np.sin(Q[:,0]*70), -1, 1)), SAN, ss(-Q[:,1], -.034, -.028)), wrap=False, jitter=.004), grid('b', lambda U, V: F(U,V)*np.array([.97,1,.96]), np.linspace(0,1,29), np.linspace(0,1,7), '#f29a80', wrap=False, jitter=.004, flip=True), nhe('c', [([ell((.066*math.sin(a),.226,.058*math.cos(a)), .020) for a in np.linspace(0,6.283,13)[:-1]], '#fffaf0', .3)])])
def tieng(name, t, c, hi, s=.24): o = chu(name, t, s, .045, (0,-s*.35,0), c, hi=hi); return o
@P('hatxi')
def f(): return tieng('hatxi', 'HẮT XÌ!', '#3c80a6', '#a4dcf0', .22)
@P('xi')
def f(): return tieng('xi', 'XÌÌÌ…', '#458a88', '#b4e8d4', .18)
@P('bich')
def f(): return tieng('bich', 'BỊCH!', '#d8604c', '#ffb09c', .18)
@P('zz')
def f(): return tieng('zz', 'z', '#5a80b0', '#c4d8f4', .11)
P.run()
