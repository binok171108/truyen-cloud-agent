# đồ vật chương 2: cánh cửa mặt mèo, cổng rào, chuông, tủ bếp có ngăn kéo thật, bánh trên bàn xoay (kem phết dần), tám miếng bánh, đĩa, bát kem, đĩa dâu, dấu chân tắc kè, số đếm, kính lúp, rèm nhung, hũ kem, vệt kem ở mép, hai vòng kính ngoài cửa sổ, xẻng bánh, chóp đuôi
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch02/src/_raw/props')
CR, SAN, VANG, HONG, LAM, NGOC, GO, GOD = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#8e6656'
KEMH, KEMH2 = '#f490ac', '#ffd2de'      # kem dâu
GOLD = metal('#eab23c', '#fff2b4', '#b8782c')
def Y(c, d): return lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, -.6, .7))
KEM = lambda P, n: mix(KEMH, KEMH2, ss(n[:,1]*.7+n[:,2]*.5, -.3, .9))
VANI = lambda P, n: mix('#f4dcc4', '#fffaf0', ss(n[:,1]*.7+n[:,2]*.5, -.6, .7))
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.012):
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
TAI = lambda w, h: [(-w/2,0),(w/2,0),(w*.42,h*.30),(w*.30,h*.78),(w*.16,h),(w*.02,h*.90),(-w*.26,h*.55),(-w*.44,h*.22)]
def tai(x, y, w, h, s): q = TAI(w, h); return [(x+s*a, y+b) for a, b in (q if s > 0 else q[::-1])]
def dau(x, y, z, s=1.0, nga=0):      # một quả dâu: thân nhọn, hạt, cuống lá
    b = [cap((x,y+.030*s,z), (x+nga*.02*s,y+.066*s,z+abs(nga)*.0), .027*s, .012*s)] if not nga else [cap((x-.016*s,y+.026*s,z), (x+.022*s,y+.022*s,z+.012*s), .026*s, .012*s)]
    hat = [ell((x+.024*s*math.cos(a), y+(.030+.014*(k % 2))*s, z+.024*s*math.sin(a)), .0032*s,.0045*s,.0032*s) for k, a in enumerate(np.arange(4)*1.57+.6)]
    la = [ell((x+(.014*math.cos(a) if not nga else -.034)*s, y+(.010 if not nga else .028+.012*math.cos(a))*s, z+.014*math.sin(a)*s), .012*s,.005*s,.007*s,(0,-math.degrees(a),0)) for a in np.arange(5)*1.257]
    return [(b, lambda P, n: mix('#d83c44', '#ff7a6c', ss(n[:,1]*.6+n[:,2]*.6, -.3, .9)), .45), (hat, '#ffe2a0', .2), (la, '#64b84a', .25)]

@P('cua')
def f():      # cánh cửa mặt mèo màu ngọc, bản lề trái. Gốc: chân cửa ở giữa, mặt quay +z
    H = [(-.41,.02),(.41,.02),(.41,.76),(.33,.96),(.16,1.04),(-.16,1.04),(-.33,.96),(-.41,.76)]; q = [(x*.86, .055+(y-.02)*.90) for x, y in H]
    return [nhe('canh', [(extr(H, .05), Y('#5aa8a4', '#3d8488')), (extr(q, .012, (0,0,.028)), Y('#7cc0bc', '#5aa8a4')), ([extr(tai(s*.24, .945, .24, .24, s), .05) for s in (-1,1)], Y('#5aa8a4', '#3d8488')), ([extr(tai(s*.24, .965, .13, .15, s), .012, (0,0,.028)) for s in (-1,1)], '#ffd0c8'),
        ([ell((s*.135,.79,.036), .040,.052,.014) for s in (-1,1)], '#fff6dc'), ([ell((s*.135,.785,.046), .020,.034,.010) for s in (-1,1)], '#3c3038'), ([ell((s*.135-.008,.802,.054), .007) for s in (-1,1)], '#ffffff', .3), (ell((0,.700,.042), .034,.024,.022), HONG), ([tube([(s*.004,.676,.040),(s*.030,.655,.040),(s*.066,.668,.040)], .0065) for s in (-1,1)]+[cap((s*.16,.700+.030*k,.038),(s*.29,.705+.052*k,.038),.0055) for s in (-1,1) for k in (-1,0,1)], '#fff6dc', .4),
        ([box((0,.33,.036), .22,.17,.008,.02)], '#a8dcd4'), (ell((.30,.47,.055), .030), GOLD), ([ell((dx,.27+dy,.048), r) for dx, dy, r in ((0,0,.036),(-.045,.052,.017),(-.016,.070,.017),(.016,.070,.017),(.045,.052,.017))], '#fff6dc', .4)], pivot=(-.41,0,0))]
@P('cong')
def f():      # hai cánh cổng gỗ trắng thấp, mở vào trong. Gốc giữa cổng ở đất
    out = []
    for s, n in ((-1,'canhT'), (1,'canhP')):
        X = [s*(.075+.105*k) for k in range(5)]; h = [.50+.032*k for k in range(5)]
        out.append(nhe(n, [([box((x,.07+hh/2,0), .037,hh/2,.018,.006) for x, hh in zip(X, h)]+[cap((x,.07+hh,0),(x,.075+hh,0),.034) for x, hh in zip(X, h)]+[box((s*.285,y,-.026), .245,.030,.012,.004) for y in (.20,.46)], VANI, .5), ([ell((s*.285,.345,.026), .070,.058,.016)]+[extr(tai(s*.285+t*.042, .376, .056, .078, t), .020, (0,0,.022)) for t in (-1,1)], Y('#ffb09c', SAN)), ([ell((s*.285+t*.024,.350,.041), .008,.011,.005) for t in (-1,1)], '#3c3038', .3)], pivot=(s*.545,0,0)))
    return out
@P('chuong')
def f():      # chuông đồng treo dưới vòm cổng, dây bện có nơ. Gốc: chỗ treo
    return [nhe('chuong', [(lathe([(0,-.040),(.030,-.044),(.050,-.075),(.060,-.130),(.088,-.176),(.092,-.188),(.080,-.184),(0,-.150)], n=22), GOLD), (ring((0,-.024,0), .020,.0075, axis='z', n=12), GOLD), (ell((0,-.196,0), .024), '#a8683c'), (tube([(0,-.21,0),(.008,-.36,0),(-.006,-.545,0)], .009), SAN, .4), ([ell((s*.024,-.560,0), .026,.018,.012,(0,0,s*24)) for s in (-1,1)]+[ell((0,-.560,.004), .011)], VANG, .4)], pivot=(0,0,0))]
@P('tu')
def f():      # tủ bếp thấp 1,04 x 0,60 x 0,50. 'ngan' ngăn kéo thật, kéo ra +z 0,33: lót nhung có lõm hình chiếc thìa, trống trơn, còn vệt kem
    W2, D2, H = .52, .25, .60; B0 = Y('#f7b8a6', '#e8917e'); y0, y1 = .355, .535; a = .30
    than = nhe('than', [([box((s*(W2+a)/2,.30,0), (W2-a)/2,.255,D2-.01,.012) for s in (-1,1)]+[box((0,.20,0), a,.150,D2-.01,.006), box((0,.445,-D2+.02), a,.10,.012,.004), box((0,.548,0), a,.012,D2-.01,.004)], B0), (box((0,H-.018,0), W2+.035,.022,D2+.030,.014), Y('#fffaf0','#efdcc4')), ([box((s*W2*.79,.34,D2-.004), .078,.165,.010,.012) for s in (-1,1)]+[box((s*.150,.20,D2-.004), .135,.115,.010,.012) for s in (-1,1)], Y('#fff0e4','#f8d0c0')), ([ell((s*W2*.79,.34,D2+.020), .018) for s in (-1,1)]+[ell((s*.035,.20,D2+.020), .018) for s in (-1,1)], GOLD, .4), ([box((s*(W2-.05),.030,z), .035,.030,.035,.008) for s in (-1,1) for z in (-.19,.19)], GOD)], .7)
    t = .012; yb = y0+.012; w = a-.012
    thia = [ell((-.135,yb+.018,-.09), .062,.0035,.046), cap((-.075,yb+.018,-.09),(.165,yb+.018,-.09), .0135), ell((.175,yb+.018,-.09), .024,.0035,.024)]
    ngan = nhe('ngan', [([box((0,yb,0), w,.006,D2-.03,.002)], '#e8c8a0'), ([box((s*(w-t/2),yb+.066,0), t/2,.066,D2-.03,.002) for s in (-1,1)]+[box((0,yb+.066,-D2+.036), w,.066,t/2,.002)], Y('#f6ddb4','#d8b080')), ([box((0,yb+.011,0), w-.018,.004,D2-.050,.003)], '#5aa4a8'), (thia, '#2f7078', .6), ([box((0,(y0+y1)/2,D2-.004), a-.006,(y1-y0)/2-.004,.014,.012)], Y('#fff0e4','#f8d0c0')), ([ell((0,.455,D2+.024), .036,.028,.018)]+[extr(tai(s*.021, .474, .026, .024, s), .014, (0,0,D2+.022)) for s in (-1,1)], GOLD, .6),
        ([ell((.05,yb+.024,.045), .078,.012,.026,(0,14,0)), ell((.130,yb+.024,.018), .030,.012,.021), ell((-.05,yb+.023,.068), .030,.010,.016), ell((.190,yb+.022,-.002), .013,.008,.012), ell((-.115,yb+.022,.082), .012,.007,.011)], KEM, .6)], .6, pivot=(0,0,0))
    return [than, ngan]
RB, HB = .215, .165      # bán kính, cao của bánh: khớp chapter-script.js
COT = lambda P, n: np.where((np.abs(P[:,1]-.085) < .0125)[:,None], hexrgb('#f07a90'), mix('#eec078', '#ffe6b0', ss(n[:,1]*.5+nz3(P,40)*.3, -.4, .7)))
def suon(U, V, r0=RB):      # lớp kem phủ sườn, mép dưới chảy giọt
    a = U*2*np.pi; d = .055+.030*np.cos(a*9)+.018*np.cos(a*5+1); y = HB+.012-V*d*1.35; r = r0+.012-.004*np.cos(V*3.1)-.010*(V > .93); return np.stack([r*np.sin(a), y, r*np.cos(a)], 1)
@P('banh')
def f():      # bánh tròn hai tầng bông lan kẹp mứt, đứng trên đĩa xoay. 'kemtren' lan từ giữa ra, 'kemsuon' chảy xuống, 'dau' tám quả dâu, 'hoa' tám bông kem. Gốc ở đáy bánh
    cot = grid('cot', lambda U, V: (lambda r, y: np.stack([r*np.sin(U*2*np.pi), y, r*np.cos(U*2*np.pi)], 1))(np.interp(V, [0,.12,.30,.45,.55,.70,.88,1], [RB-.006,RB,RB,RB-.006,RB-.006,RB,RB-.004,0]), np.interp(V, [0,.12,.30,.45,.55,.70,.88,1], [0,.012,.070,.076,.094,.102,HB,HB])), 40, [0,.12,.30,.44,.46,.54,.56,.70,.88,1], COT, jitter=.008)
    dia = nhe('diax', [(lathe([(0,-.030),(.10,-.030),(.262,-.018),(.272,-.004),(.250,.000),(0,.000)], n=40), Y('#fffaf0','#d8c8c0')), (ring((0,-.006,0), .264,.010, n=36), LAM), ([ell((.266*math.sin(a),-.012,.266*math.cos(a)), .016) for a in np.arange(8)*math.pi/4], VANG, .4)], 1)
    us = 48; top = grid('kemtren', lambda U, V: np.stack([(1-V)*(RB+.004)*(1+.030*np.cos(U*2*np.pi*8)*(V < .4))*np.sin(U*2*np.pi), HB+.004+.016*np.sin(np.clip(V*2.2,0,1)*np.pi/2)+.0045*np.sin(V*22+U*2*np.pi), (1-V)*(RB+.004)*(1+.030*np.cos(U*2*np.pi*8)*(V < .4))*np.cos(U*2*np.pi)], 1), us, [0,.03,.08,.16,.26,.36,.46,.56,.66,.78,.9,1], lambda P, n: mix(KEMH, KEMH2, ss(n[:,1]*1.0+n[:,2]*.5-nz3(P,30)*.05, .75, 1.15)), jitter=.004); set_pivot(top, (0,HB,0))
    su = grid('kemsuon', suon, 96, [0,.10,.35,.6,.8,.93,1], lambda P, n: mix(KEMH, KEMH2, ss(n[:,1]*.6+n[:,2]*.6, -.2, 1.0)), jitter=.004, flip=False); set_pivot(su, (0,HB+.012,0))
    A = np.arange(8)*math.pi/4+math.pi/8
    hoa = nhe('hoa', [([ell((.150*math.sin(a),HB+.024,.150*math.cos(a)), .036,.018,.036) for a in A]+[ell((.150*math.sin(a),HB+.036,.150*math.cos(a)), .026,.014,.026) for a in A], VANI, .5)], pivot=(0,HB,0))
    db = nhe('dau', [q for a in A for q in dau(.150*math.sin(a), HB+.036, .150*math.cos(a), 1.0)], pivot=(0,HB,0))
    return [fuse('cot', [cot, dia]), top, su, hoa, db]
@P('mieng')
def f():      # một miếng bánh 45 độ, chóp về -z. Gốc: đáy, cách chóp 0,13
    a = math.pi/8*.985; O = .130; pts = [(0,0)]+[(RB*math.sin(t), RB*math.cos(t)) for t in np.linspace(-a, a, 7)]; k = lambda s, d=0: [(x*s, -(z*s-O+d)) for x, z in pts]
    than = [([extr(k(1), h, (0,y,0), (-90,0,0))], c) for h, y, c in ((.074,.037,lambda P, n: mix('#eec078', '#ffe6b0', ss(n[:,1]*.4+nz3(P,40)*.4+.3, -.4, .8))), (.022,.085,'#f07a90'), (.070,.130,lambda P, n: mix('#eec078', '#ffe6b0', ss(n[:,1]*.4+nz3(P,40)*.4+.3, -.4, .8))))]
    kem = [([extr([(x*1.02, y) for x, y in k(1.035)], .018, (0,HB+.008,0), (-90,0,0))]+[cap(((RB+.004)*math.sin(t),HB+.002,(RB+.004)*math.cos(t)-O),((RB+.006)*math.sin(t),HB-.030-.028*(j % 2),(RB+.006)*math.cos(t)-O),.019,.015) for j, t in enumerate(np.linspace(-a*.80, a*.80, 4))], KEM, .6)]
    return [nhe('mieng', than+kem+[([ell((0,HB+.028,.024), .036,.016,.036), ell((0,HB+.040,.024), .026,.013,.026)], VANI, .5)]+dau(0, HB+.040, .024, 1.0), .8)]
@P('dia')
def f():      # đĩa ăn bánh, đường kính 0,33, vành lam chấm vàng
    return [nhe('dia', [(lathe([(0,0),(.085,0),(.150,.012),(.166,.020),(.160,.025),(.105,.013),(0,.012)], n=34), Y('#fffdf6','#dcd0c8')), (ring((0,.0205,0), .157,.0070, n=30), '#5a9cb4', .7), ([ell((.128*math.sin(a),.0195,.128*math.cos(a)), .0065,.003,.0065) for a in np.arange(12)*math.pi/6], VANG, .3)], 1)]
@P('diabanh')
def f():      # đĩa lớn bày bánh giữa bàn tiệc
    return [nhe('dia', [(lathe([(0,0),(.12,0),(.15,.020),(.285,.034),(.300,.046),(.290,.050),(.15,.042),(0,.042)], n=40), Y('#fffdf6','#d8ccc4')), (ring((0,.046,0), .292,.009, n=36), SAN, .8)], 1)]
@P('batkem')
def f():      # bát kem dâu cho Nếp phết
    return [nhe('bat', [(lathe([(0,0),(.045,0),(.052,.010),(.098,.055),(.112,.092),(.104,.094),(.09,.06),(0,.03)], n=30), Y('#6fb0c4','#3f7f98')), (lathe([(0,.112),(.03,.108),(.07,.090),(.102,.080),(.102,.070),(0,.06)], n=26), KEM), ([ell((.02,.108,.01), .040,.020,.036), ell((.005,.128,.012), .022,.016,.020), cap((.0,.138,.012),(.014,.152,.012),.010,.004)], KEM), ([ell((.075*math.cos(t),.046,.075*math.sin(t)+.005), .010,.012,.006) for t in (.6,1.2,1.9,2.5)], '#fff4dc', .3)], .8)]
@P('diadau')
def f():      # đĩa dâu
    q = [p for i, (x, y, z) in enumerate(((-.06,.012,.02),(.0,.012,.045),(.062,.012,.018),(-.03,.012,-.035),(.035,.012,-.035),(.0,.052,.004))) for p in dau(x, y, z, 1.05, nga=(1 if i % 2 else 0))]
    return [nhe('dia', [(lathe([(0,0),(.07,0),(.128,.016),(.122,.022),(.07,.010),(0,.010)], n=28), Y('#fffaf0','#d8c8c0')), (ring((0,.018,0), .122,.006, n=26), '#82c086', .6)]+q, .8)]
CH = [(-1.45,-.62),(-.62,-.98),(.20,-.72),(.98,-1.16),(1.62,-1.82)]; HG = [115, 92, 96, 118, 150]      # khớp chapter-script.js; hướng đi tính từ +z sang +x
@P('dauchan', elev=70, azim=0)
def f():      # năm dấu chân tắc kè bằng kem dâu trên sàn sảnh, mỗi dấu dài 0,34 có bốn ngón, đệm tròn, móng nhọn và vệt đuôi uốn. Gốc: tâm khu, mặt sàn
    out = []
    for i, ((x, z), h) in enumerate(zip(CH, HG)):
        r = math.radians(h); sd = 1 if i % 2 else -1; R = lambda u, v: (x+v*math.sin(r)+u*math.cos(r), z+v*math.cos(r)-u*math.sin(r))      # u ngang, v tới trước
        def E(u, v, a, b, y=.004, t=.0065): X, Z = R(u, v); return ell((X, y, Z), a, t, b, (0, h, 0))
        ngon = [(-62,.115),(-22,.140),(16,.142),(54,.118)]; pr = [E(0,.0,.044,.050), E(0,-.030,.030,.034)]; mong = []
        for g, L in ngon:
            q = math.radians(g); tip = R(L*math.sin(q), L*math.cos(q)); c = R(.03*math.sin(q), .03*math.cos(q)); pr += [cap((c[0],.004,c[1]), (tip[0],.004,tip[1]), .0125, .0115), ell((tip[0],.004,tip[1]), .025,.0070,.025)]; m1 = R((L+.022)*math.sin(q), (L+.022)*math.cos(q)); m2 = R((L+.050)*math.sin(q), (L+.050)*math.cos(q)); mong.append(cap((m1[0],.005,m1[1]), (m2[0],.004,m2[1]), .0075, .0020))
        duoi = tube([(*[R(-sd*.075+.034*math.sin(t*6.0), -.05-.20*t)[0]], .003, R(-sd*.075+.034*math.sin(t*6.0), -.05-.20*t)[1]) for t in np.linspace(0,1,9)], .0125, .0045)
        out.append(nhe(f'c{i+1}', [(pr, lambda P, n: mix('#ee7698', '#ffb8cc', ss(n[:,1], .55, 1.0)), .5), (mong, '#c84a74', .4), (duoi, lambda P, n: mix('#f08cac', '#ffc4d4', ss(n[:,1], .4, 1.0)), .5)], pivot=(x,0,z)))
    return out
@P('so5')
def f():      # số 1 đến 5 đứng trên dấu chân lúc cả nhóm đếm
    return [(lambda o: (set_pivot(o, (x,.02,z-.10)), o)[1])(chu(f'n{i+1}', str(i+1), .30, .05, (x,.02,z-.10), ('#f0826c','#4a88a6','#eaa83c','#458a88','#e8749a')[i], ('#ffb4a0','#8cc4dc','#ffe08a','#8cd0c4','#ffc0d4')[i])) for i, (x, z) in enumerate(CH)]
@P('kinhlup')
def f():      # kính lúp: mặt kính quay +z, tay cầm xuống dưới. 'kinh' trong suốt. Gốc ở tâm mặt kính
    return [nhe('vong', [(ring((0,0,0), .100,.0135, axis='z', n=34), GOLD), (cyl((0,-.112,0),(0,-.150,0),.016,.018), GOLD), (cap((0,-.155,0),(0,-.270,0),.019,.024), Y('#5a9cb4','#35708c')), (ell((0,-.292,0), .024,.012,.024), GOLD)], .8), nhe('kinh', [(ell((0,0,0), .097,.097,.010), '#9fd8ee'), ], .9), nhe('sang', [([tube([(.070*math.cos(t),.070*math.sin(t),.011) for t in np.linspace(1.9,2.9,7)], .0065)]+[ell((-.018,.068,.011), .008,.007,.003)], '#ffffff')], .5)]
@P('rem')
def f():      # hai cánh rèm nhung san hô cao 2,08, rộng 0,96 mỗi cánh, nếp sâu, gấu vàng. Gốc: giữa, sàn
    out = []
    for s, n in ((-1,'remT'), (1,'remP')):
        def F(U, V): u = U; x = s*(.995*(1-u)-.035); g = np.sin(u*2*np.pi*6.5+.4); d = .050+.016*V; return np.stack([x, 2.17*(1-V)+.008*np.sin(u*41)*(V > .97), d*g+.012*np.sin(u*17+V*4)*V], 1)
        col = lambda P, n: np.where((P[:,1] < .075)[:,None], hexrgb('#ffd468'), np.where((np.abs(P[:,1]-.115) < .012)[:,None], hexrgb('#ffe9ac'), mix('#dd6f5e', '#ffb7a4', ss(P[:,2]*1.0+n[:,2]*.012, -.050, .062))))
        out.append((lambda o: (set_pivot(o, (s*.955,0,0)), o)[1])(grid(n, F, 66, [0,.12,.3,.5,.7,.86,.938,.942,.949,.951,.962,.966,1], col, wrap=False, flip=(s > 0), jitter=.006)))
    return out
@P('hukem')
def f():      # hũ kem dâu mở nắp, liếm gần sạch, kem chảy ra mép
    return [nhe('hu', [(lathe([(0,0),(.095,0),(.112,.02),(.116,.13),(.100,.165),(.104,.185),(.092,.186),(.088,.16),(.098,.03),(0,.02)], n=28), Y('#fff6ec','#e0ccc0')), (ring((0,.186,0), .097,.010, n=24), HONG, .6), ([ell((0,.085,.112), .058,.042,.012)], '#ffd9e2'), ([ell((.060*math.sin(q),.172-.012*k,.082+.014*math.cos(q)), .022,.034+.01*k,.016) for k, q in enumerate((-.5,.35))]+[ell((.0,.035,0), .085,.018,.085)], KEM, .6)]+[(a, b, .4) for a, b, _ in dau(0, .045, .122, 1.0)], .8)]
@P('kemmep')
def f():      # vệt kem dính quanh mép, gắn vào đầu Ớt
    return [nhe('kem', [([ell((-.050,.004,0), .024,.017,.013), ell((-.030,-.014,.004), .020,.014,.012), ell((.056,-.004,-.002), .018,.013,.012), ell((-.072,.020,-.006), .010,.009,.008)], KEM, .7)])]
@P('kinhcu')
def f():      # hai vòng kính tròn loé ngoài cửa sổ cao, rộng 0,36
    return [nhe('kinh', [([cyl((s*.090,0,-.004),(s*.090,0,.004),.070) for s in (-1,1)], lambda P, n: mix('#ffe48c', '#fffdf0', ss(P[:,1], -.05, .05))), ([ring((s*.090,0,.004), .072,.0115, axis='z', n=26) for s in (-1,1)]+[tube([(-.022,.012,.006),(0,.024,.008),(.022,.012,.006)], .0085)], '#c88a3c'), ([extr([(s*.090-.030+q,-.050),(s*.090-.014+q,-.050),(s*.090+.030+q,.050),(s*.090+.014+q,.050)], .004, (0,0,.008)) for s in (-1,1) for q in (0,)], '#ffffff')], .8)]
@P('xeng')
def f():      # xẻng xúc bánh bằng gỗ và bạc, đầu tù. Dài 0,30 theo trục y
    return [nhe('xeng', [(extr([(-.012,.02),(.012,.02),(.044,.07),(.040,.14),(0,.165),(-.040,.14),(-.044,.07)], .008), STEEL), (cap((0,.03,0),(0,-.10,0),.0125,.016), Y('#f6a48e', SAN)), (ell((0,-.110,0), .017), VANG)], .7)]
@P('vun')
def f(): return [nhe('vun', [([ell((0,.016,0), .026,.018,.022), ell((.020,.012,.010), .014)], '#f8d490'), ([ell((.0,.032,.002), .022,.010,.018)], KEM)], .5)]
P.run()
