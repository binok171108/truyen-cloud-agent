# đồ vật chương 9: cửa lớn đã sập, tay nắm rời, tấm tròn số 9, cánh cửa tủ, cái chổi có mặt, bong bóng nhìn của Vua, cửa mười tám có ba ổ khóa, con mắt, chìa tí hon, đồng hồ quả lắc, bánh răng, cánh cổng, vệt nắng
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch09/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, DONG, CHI = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#e8b450', '#35507e'
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.012):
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
Y = lambda a, b: (lambda Q, n: mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)))
KL = lambda Q, n: mix(mix('#b07c38', '#f0c060', ss(n[:,1]*.6+n[:,2]*.5, -.6, .4)), '#fff0b8', ss(n[:,1]*.7+n[:,2]*.6, .82, 1.1))      # đồng sáng
def ve(name, obs, pivot=None):
    o = fuse(name, obs); o.name = name
    if pivot is not None: set_pivot(o, pivot)
    return o
# chữ số tự nặn, lật ngược vẫn đọc được: 1 là một thanh thẳng, 8 đối xứng, 6 đúng là 9 lộn ngược
def s1(x, y, h, z=0): r = h*.095; return [cap((x,y-h/2+r,z), (x,y+h/2-r,z), r)]
def s8(x, y, h, z=0): r = h*.090; R = h*.205; return [ring((x,y+q*R,z), R, r, 'z', 18) for q in (-1,1)]
def s9(x, y, h, z=0, lon=1):
    r = h*.095; R = h*.225; c = (0, h*.18); T = [(c[0]+R*math.cos(a), c[1]+R*math.sin(a)) for a in np.linspace(0, 2*math.pi, 17)]; D = [(R, c[1]), (R*.98, c[1]-h*.16), (R*.72, c[1]-h*.36), (R*.18, c[1]-h*.52), (-R*.42, c[1]-h*.575)]
    f = lambda q: (x+lon*q[0], y+lon*q[1], z); return [tube([f(q) for q in T], r), tube([f(q) for q in D], r)]
def dia(c, r, d): return cyl((c[0],c[1],c[2]-d/2), (c[0],c[1],c[2]+d/2), r, n=30)

@P('cuato')
def f():      # cánh cửa lớn chân tháp, đã sập kín; chỗ tay nắm chỉ còn cái lỗ và bốn lỗ đinh. Gốc giữa đáy, mặt trước z +.05
    W_ = 1.70; tam = [box((-W_/2+.106+.2125*k, .96, 0), .102,.96,.040,.010) for k in range(8)]
    dai = [box((0,y,.045), W_/2-.02,.055,.014,.008) for y in (.38,1.52)]; dinh = [ell((x,y,.062), .024,.024,.012) for y in (.38,1.52) for x in np.linspace(-.72,.72,7)]
    lo = [([ell((.28,.92,.044), .115,.150,.010)], '#e8c8a8'), ([ell((.28,.92,.052), .046,.046,.006)]+[ell((.28+a*.062,.92+b*.095,.052), .013,.013,.006) for a in (-1,1) for b in (-1,1)], '#3c3450')]
    return nhe('cuato', [(tam, lambda Q, n: mix(mix('#4f8c9c','#6cacb8', ss(n[:,2], -.2, .9)), '#3f7488', (np.abs((Q[:,0]+W_/2)/.2125 % 1-.5) > .465)*.8)), (dai, '#f0b860'), (dinh, '#fff0c0'), *lo, ([box((0,.96,-.02), .010,.96,.05,.004)], '#3f7488')], .5)
@P('taynam')
def f():      # tay nắm cửa rời: tấm đồng, quả đấm tròn, cái lò xo thòng xuống. Gốc giữa tấm
    lx = tube([(.030*math.cos(a), -.115-.010*a/1.2, -.005+.030*math.sin(a)) for a in np.linspace(0, 6.283*4, 33)], .0062)
    return nhe('taynam', [([ell((0,0,0), .080,.115,.016)], KL), ([cyl((0,.02,.01), (0,.02,.060), .024, n=14), ell((0,.02,.095), .062,.062,.052)], KL), ([ell((0,-.07,.016), .014,.022,.006)], '#4c4458'), ([lx], '#a8b4c8'), ([cyl((a*.052,b*.062,-.045), (a*.052,b*.062,-.010), .008, n=8) for a in (-1,1) for b in (-1,1)], '#a8b4c8')], .7)
@P('so9')
def f():      # tấm gỗ tròn treo lỏng mang số 9; sau lưng có cái móc ở đầu trên. Gốc ở tâm
    R = .205; return ve('so9', [nhe('a', [([dia((0,0,0), R, .036)], '#a8745c'), ([dia((0,0,.004), R*.90, .036)], '#fff6e2'), ([ring((0,0,.018), R*.80, .0055, 'z', 30)], '#f0a08c'), ([ell((s*.034,R+.022,.004), .036,.024,.012,(0,0,s*24)) for s in (-1,1)]+[ell((0,R+.018,.010), .015,.017,.012)], SAN)], .8), nhe('b', [(s9(0, -.002, .245, .030), CHI)], .40)])
@P('cuaso')
def f():      # cánh cửa tủ chổi 0,78 x 1,48, bản lề ở mép trái (gốc x 0, đáy); nút n12, n24, n30
    w, h = .78, 1.48; o = nhe('canh', [([box((w/2,h/2,0), w/2,h/2,.024,.010)], '#f0a08c'), ([box((w/2,y,z), w/2-.10,q,.006,.010) for y, q in ((.36,.26),(.86,.16)) for z in (.026,-.026)], '#f8c0ac'), ([ell((w-.085,.68,.060), .034), cyl((w-.085,.68,.02), (w-.085,.68,.05), .014, n=10)], KL), ([ell((w-.085,.68,-.050), .030)], KL), ([ell((w/2,1.235,.028), .205,.140,.016)], '#a8745c'), ([ell((w/2,1.235,.034), .185,.122,.016)], '#fff6e2')], .6)
    return [o]+[chu(f'n{t}', t, .235, .014, (w/2,1.235-.075,.046), CHI) for t in ('12','24','30')]
@P('choi')
def f():      # cái chổi có mặt mũi: chòm rơm là váy, cục rơm tròn là mặt, cán là cái mũ cao, khăn rằn lam. Gốc ở đáy. nút: mo nham noi cuoi may ta tp tach
    RO, RO2 = '#f2cc78', '#d89a4c'
    soi = lambda Q, n: mix(mix(RO2, RO, ss(np.sin(np.arctan2(Q[:,2],Q[:,0])*26+nz3(Q,7)*2.2), -.7, .5)), '#fff0bc', ss(n[:,2]*.6+n[:,1]*.4, .3, 1)*.55)
    vay = grid('v', lambda U, V: (lambda a, r: np.stack([r*np.cos(a)*(1+.045*np.cos(a*15)*V), .335-V*.325+.012*np.cos(a*15)*V, r*.62*np.sin(a)*(1+.05*np.cos(a*15)*V)], 1))(U*2*np.pi, .070+.135*V**.75), 60, [0,.12,.28,.48,.7,.88,1], soi, jitter=.02)
    vay2 = grid('v2', lambda U, V: (lambda a, r: np.stack([r*np.cos(a)*.97, .335-V*.322, r*.60*np.sin(a)], 1))(U*2*np.pi, .068+.128*V**.75), 24, [0,.5,1], '#a86c40', jitter=.02, flip=True)
    than = nhe('t', [([ell((0,.475,0), .155,.150,.118)], soi), ([ring((0,.345,0), .078, .020, 'y', 20)], SAN), ([ring((0,.318,0), .088, .014, 'y', 20)], '#fff2dc'), ([cyl((0,.60,0), (0,1.02,0), .024,.021, n=12), ell((0,1.03,0), .030,.022,.030)], Y('#a8745c','#e2b886')), ([ring((0,1.075,0), .030, .007, 'z', 14)], SAN),
        ([ell((0,.590,.004), .140,.045,.112)], lambda Q, n: np.where((np.sin(Q[:,0]*70)*np.sin(Q[:,2]*70+Q[:,1]*70) > .25)[:,None], hexrgb('#fff6e6'), hexrgb('#4a88a6'))), ([ell((.135,.585,.045), .040,.020,.022,(0,0,28)), ell((.150,.555,.050), .036,.017,.020,(0,0,-52)), ell((.112,.575,.055), .017)], '#4a88a6'),
        ([ell((s*.092,.438,.094), .026,.018,.010) for s in (-1,1)], '#f4a088'), ([ell((0,.468,.124), .019,.016,.018)], '#e8925c')], .7)
    mat = lambda dy=0: [([ell((s*.052,.512,.098), .041,.047,.022) for s in (-1,1)], '#fffdf6'), ([ell((s*.049,.508,.117), .023,.027,.009) for s in (-1,1)], '#6a4a38'), ([ell((s*.049,.508,.123), .014,.017,.006) for s in (-1,1)], '#2f2836'), ([ell((s*.049+.008,.519,.128), .0065,.0075,.003) for s in (-1,1)], '#ffffff')]
    mi = lambda y, g: ([ell((s*.052,y,.100), .046,.026,.027,(0,0,-s*g)) for s in (-1,1)], '#e0a85c')      # mi mắt trên sụp: vẻ mặt tỉnh queo
    mo = nhe('mo', mat()+[mi(.545, 6)], .7); nham = nhe('nham', [([tube([(s*.052-.036,.508,.119),(s*.052-.018,.497,.124),(s*.052,.493,.126),(s*.052+.018,.497,.124),(s*.052+.036,.508,.119)], .0062) for s in (-1,1)], '#6a4a38')], .6)
    noi = nhe('noi', [([ell((0,.418,.103), .036,.030,.018)], '#8c3c44'), ([ell((0,.405,.112), .023,.014,.012)], '#f08c8c')], .7); cuoi = nhe('cuoi', [([tube([(-.036,.428,.106),(-.018,.416,.112),(0,.412,.114),(.018,.416,.112),(.036,.428,.106)], .0062)], '#8c3c44')], .6)
    may = nhe('may', [([cap((s*.028,.582,.108), (s*.082,.592,.096), .0085) for s in (-1,1)], '#a8683c')], .6)
    T_ = [nhe(n, [([tube([(s*.13,.400,.02),(s*.185,.350,.05),(s*.215,.290,.075)], .0165)], Y(RO2, RO)), ([ell((s*.220,.275,.085), .031,.030,.028), ell((s*.200,.290,.108), .013)], '#fff2dc')], .6, pivot=(s*.13,.40,.02)) for n, s in (('ta',1),('tp',-1))]
    tach = nhe('tach', [([lathe(curve([(.0,0),(.030,.002),(.052,.030),(.058,.070),(.052,.070),(.046,.034),(0,.012)],3), (-.215,.300,.110), n=18)], '#8cc8d0'), ([cyl((-.215,.352,.110),(-.215,.358,.110), .050, n=16)], '#c88850'), ([ring((-.280,.336,.110), .021, .0065, 'z', 12)], '#8cc8d0'), ([ring((-.215,.366,.110), .055, .004, 'y', 18)], KEM)], .6)
    return [ve('than', [vay, vay2, than]), mo, nham, noi, cuoi, may, *T_, tach]
@P('onhin')
def f():      # ô nhìn của Vua: bong bóng tròn, viền tím, vương miện nhỏ trên đỉnh. nút: nen, b18 (cánh cửa xoay cả 180 độ), b9 (tấm số xoay), dt, dp (chấm nối sang trái, phải). Gốc ở tâm
    R = .43; nen = nhe('nen', [([dia((0,0,-.012), R, .024)], '#a98ad6'), ([dia((0,0,-.004), R*.945, .024)], '#fff8ea'), ([extr([(-.085,0),(.085,0),(.10,.105),(.045,.055),(0,.125),(-.045,.055),(-.10,.105)], .022, (0,R+.012,-.01))], VANG), ([ell((x,R+.03,.006), .013) for x in (-.05,0,.05)], SAN)], .7)
    cua = nhe('c', [([box((0,-.02,.014), .175,.265,.010,.006), dia((0,.245,.014), .175, .020)], '#4a88a6'), ([box((0,-.02,.020), .150,.262,.010,.006), dia((0,.245,.020), .150, .020)], '#7cb4c4'), ([box((0,-.300,.018), .285,.017,.016,.006)], '#c49464'), ([ell((.112,-.10,.036), .018)], KL), ([ell((0,.155,.030), .142,.098,.012)], '#fff6e2'), ([ring((x,y,.032), .040,.0095,'z',10) for x, y in ((-.058,-.07),(.040,-.07),(-.008,-.18))], '#f0c060'), ([box((s*.235,-.235,.018), .026,.050,.012,.006) for s in (-1,1)]+[ell((s*.235,-.155,.018), .052,.052,.012) for s in (-1,1)], '#7cc068')], .8)
    so = nhe('d', [(s1(-.040, .155, .155, .046)+s8(.042, .155, .155, .046), CHI)], .42); b18 = ve('b18', [cua, so], (0,0,0))
    b9 = ve('b9', [nhe('e', [([dia((0,0,.012), .285, .022)], '#a8745c'), ([dia((0,0,.018), .255, .022)], '#fff6e2'), ([ell((s*.044,-.303,.018), .046,.030,.012,(0,0,-s*24)) for s in (-1,1)]+[ell((0,-.298,.024), .019,.021,.012)], SAN)], .9), nhe('g', [(s9(0, 0, .36, .038, lon=-1), CHI)], .40)], (0,0,0))
    c = [nhe(n, [([ell((s*(R*.80),-R*.80,0), .052,.052,.014), ell((s*(R*.98),-R*1.02,0), .032,.032,.012)], '#a98ad6'), ([ell((s*(R*.80),-R*.80,.006), .043,.043,.012), ell((s*(R*.98),-R*1.02,.006), .025,.025,.010)], '#fff8ea')], .7) for n, s in (('dt',-1),('dp',1))]
    return [nen, b18, b9, *c]
@P('meo')
def f():      # mẹo số chín: hai ô vuông cộng lại bằng chín; nút o1, o2 (hai ô sáng lên), chin. Gốc ở tâm
    nen = nhe('nen', [([box((0,0,-.012), .46,.155,.010,.05)], '#4a88a6'), ([box((0,0,-.004), .44,.137,.010,.05)], '#fff8ea'), ([box((-.055,0,.014), .034,.010,.006,.003), box((-.055,0,.014), .010,.034,.006,.003), box((.185,.017,.014), .034,.009,.006,.003), box((.185,-.017,.014), .034,.009,.006,.003)], CHI)], .9)
    o = [nhe(n, [([box((x,0,.008), .080,.092,.008,.02)], '#f0826c'), ([box((x,0,.013), .066,.078,.008,.016)], '#ffe6b0')], .8, pivot=(x,0,0)) for n, x in (('o1',-.185),('o2',.070))]; return [nen, *o, nhe('chin', [(s9(.335, 0, .19, .026), '#e8604c')], .45, pivot=(.335,0,0))]
# ── cửa mười tám: gốc ở bản lề mép phải, đáy; cánh cửa trải về phía x âm 1,50
OK = [(-1.12,1.20), (-.38,1.20), (-.985,.70), (-.515,.70)]; RO_ = .195
@P('cuathat')
def f():      # nút: than, v1..v4 (vòng số xoay), sang1..sang3 (đèn báo), lothung (lỗ khóa)
    w, h = 1.48, 1.90; m = -w/2-.01
    than = nhe('a', [([box((m-w/2+.093+.185*k,h/2,0), .0885,h/2,.034,.010) for k in range(8)], lambda Q, n: mix('#5a94ac','#80b8c4', ss(n[:,2], -.2, .9))), ([box((m,h/2,-.01), w/2-.01,h/2-.01,.03,.004)], '#8cc0c8'), ([box((m,y,-.044), w/2-.02,.050,.010,.008) for y in (.40,1.50)], '#f0b860'), ([box((m,y,.036), w/2-.02,.040,.012,.008) for y in (.10,1.83)]+[box((m+s*(w/2-.035),h/2,.036), .035,h/2-.02,.012,.008) for s in (-1,1)], '#f0b860'), ([ell((m+s*(w/2-.035),y,.052), .020,.020,.010) for s in (-1,1) for y in (.32,.70,1.08,1.46)], '#fff0c0'),
        ([ell((-.75,1.645,.040), .235,.150,.020)], '#a8745c'), ([ell((-.75,1.645,.047), .212,.129,.020)], '#fff6e2'), (s1(-.75-.054, 1.645, .185, .068)+s8(-.75+.052, 1.645, .185, .068), CHI)], .42)
    # ba ổ khóa: ổ 1, 2 tròn; ổ 3 là tấm bầu dục có hai vòng số; lỗ khóa to bên dưới
    de = nhe('b', [([dia((x,y,.044), RO_+.030, .020) for x, y in OK]+[box((-.75,.70,.044), .235,RO_+.030,.010,.006)], KL), ([dia((x,y,.092), .098, .014) for x, y in OK], '#fff8ea'), ([ring((x,y,.099), .100, .010, 'z', 22) for x, y in OK], KL),
        ([extr([(-.030,.052),(.030,.052),(0,.004)], .016, (x,y+RO_+.012,.074)) for x, y in OK], '#e8604c'), ([ell((-.75,.315,.040), .112,.140,.014)], KL)], .6)
    so = [chu(f'c{t}', t, .165, .010, (x-.040,1.20-.056,.100), CHI) for t, x in (('2',-1.12),('3',-.38))]
    out = [ve('than', [than, de, *so])]
    for i, (x, y) in enumerate(OK):
        L = [nhe('r', [([dia((x,y,.066), RO_, .030)], '#6c84b4'), ([dia((x,y,.071), RO_-.008, .030)], '#f4e6cc')], 1)]
        for d in range(10):
            a = math.radians(90+36*d); t = chu(f'k{d}', str(d), .082, .006, (0,-.028,0), '#7c5a5c'); t.data.transform(Matrix.Rotation(-(a-math.pi/2), 4, 'Y')); t.data.transform(Matrix.Translation(Vector(B((x+.148*math.cos(a), y+.148*math.sin(a), .088))))); t.data.update(); L.append(t)
        L.append(nhe('g', [([box((x+(RO_-.018)*math.cos(math.radians(108+36*d)), y+(RO_-.018)*math.sin(math.radians(108+36*d)), .089), .0035,.014,.003,.001,(0,0,18+36*d)) for d in range(10)], '#c0a88c')], .4)); out.append(ve(f'v{i+1}', L, (x,y,.071)))
    lo = nhe('lothung', [([dia((-.75,.345,.050), .066, .012), extr([(-.030,.03),(.030,.03),(.050,-.115),(-.050,-.115)], .012, (-.75,.315,.050))], '#4a3c68')], .9); out.append(lo)
    for i, (x, y) in enumerate(((-1.12,.945),(-.38,.945),(-.75,.945))):
        out.append(nhe(f'sang{i+1}', [([ell((x,y,.066), .036,.036,.022)], '#ffe46c'), ([box((x+.062*math.cos(a),y+.062*math.sin(a),.060), .014,.0045,.004,.002,(0,0,math.degrees(a))) for a in np.linspace(0, 6.283, 9)[:-1]], '#ffc84a')], .7, pivot=(x,y,.06)))
    out[0] = ve('than', [out[0], nhe('t', [([ell((x,.945,.050), .044,.044,.014) for x in (-1.12,-.38,-.75)], KL), ([ell((x,.945,.060), .033,.033,.014) for x in (-1.12,-.38,-.75)], '#b8a8c4')], .6)]); return out
@P('chuso')
def f():      # số to hiện giữa vòng: nút s0..s9 và hoi (dấu hỏi). Gốc ở giữa số
    return [chu(f's{d}', str(d), .165, .010, (0,-.056,0), '#e05848') for d in range(10)]+[chu('hoi', '?', .165, .010, (0,-.056,0), '#b8a0b4')]
@P('conmat')
def f():      # một con mắt tròn xoe sau lỗ khóa: trang, con (con ngươi, liếc được), mi (nhắm). Gốc ở tâm
    return [nhe('trang', [([ell((0,0,0), .060,.060,.012)], '#fffdf6')], .8), nhe('con', [([ell((0,0,.012), .036,.036,.006)], '#8a68c4'), ([ell((0,0,.017), .022,.022,.004)], '#2f2836'), ([ell((.010,.013,.021), .0095,.0095,.003), ell((-.010,-.012,.021), .005,.005,.002)], '#ffffff')], .8), nhe('mi', [([ell((0,0,.012), .062,.062,.013)], '#9a7cc8'), ([tube([(-.050,.0,.024),(-.026,-.013,.028),(0,-.018,.029),(.026,-.013,.028),(.050,0,.024)], .005)], '#5a4480')], .8)]
@P('giay')
def f():      # mẩu giấy: Tôi : 9 = 5. Gốc ở tâm
    return ve('giay', [nhe('a', [([box((0,0,0), .165,.078,.0035,.003)], '#f0d8a8'), ([box((0,.001,.002), .158,.071,.0035,.003)], '#fff8e4'), ([ell((0,.066,.008), .013)], SAN)], .6), chu('b', 'Tôi : 9 = 5', .078, .0, (0,-.028,.0062), CHI, w_max=.29)])
@P('cuati')
def f():      # cánh cửa tí hon 0,38 x 0,42, bản lề mép phải; gốc ở bản lề, đáy
    w, h = .38, .42; return nhe('cuati', [([box((-w/2,h/2,0), w/2,h/2,.014,.008)], '#f0826c'), ([box((-w/2,y,.016), w/2-.045,.080,.004,.006) for y in (.115,.305)], '#f8b09c'), ([ell((-w+.045,.21,.030), .020)], KL), ([extr(star(.036,.017,5), .008, (-w/2,.315,.024))], VANG)], .7)
@P('chia')
def f():      # chìa khóa tí hon: đầu là vương miện nhỏ, thân tròn, hai răng. Gốc giữa chìa, đứng thẳng, răng ở dưới
    return nhe('chia', [([ring((0,.050,0), .034,.0095,'z',18), cap((0,.016,0),(0,-.085,0),.0095), box((.020,-.074,0), .017,.008,.006,.003), box((.016,-.050,0), .013,.007,.006,.003), ring((0,.010,0), .012,.005,'y',12)], KL), ([extr([(-.034,.0),(.034,.0),(.040,.036),(.018,.018),(0,.042),(-.018,.018),(-.040,.036)], .012, (0,.088,0))], VANG), ([ell((0,.050,0), .016,.016,.007)], SAN)], .8)
@P('densao')
def f():      # đèn lồng ngôi sao Bé Sao cầm. Gốc ở quai
    return nhe('densao', [([ring((0,-.006,0), .024,.005,'z',12), cyl((0,-.050,0),(0,-.034,0), .050,.016, n=12), cyl((0,-.165,0),(0,-.150,0), .044, n=12)], '#4a88a6'), ([ell((0,-.100,0), .046,.054,.046)], '#ffe08c'), ([extr(star(.034,.015,5), .008, (0,-.100,.044))], '#fff8dc'), ([cap((a*.046,-.045,b*.02),(a*.046,-.155,b*.02),.0045) for a in (-1,1) for b in (-1,1)], '#4a88a6')], .7)
@P('chin')
def f():      # chín cái chớp đèn: cung chín ngôi sao c1..c9. Gốc ở giữa đáy cung
    O = []
    for k in range(9): a = math.radians(156-16.5*k); x, y = .50*math.cos(a), .50*math.sin(a)-.14; O.append(nhe(f'c{k+1}', [([extr(star(.056,.027,5), .016, (x,y,0))], '#f0a040'), ([extr(star(.044,.021,5), .020, (x,y,0))], '#ffe070')], .7, pivot=(x,y,0)))
    return O
@P('dongho')
def f():      # đồng hồ quả lắc to: gốc giữa đáy, mặt trước z +.22. nút: than, lac, kimg, kimp, chuong, d1..d9, sangkhoa
    TH = Y('#c07c64','#f0b090'); y0 = 1.62
    than = nhe('than', [([box((0,.12,0), .47,.12,.23,.015)], '#8c5c6c'), ([box((0,.70,-.03), .38,.48,.17,.012)], TH), ([box((s*.345,.70,.15), .040,.48,.045,.010) for s in (-1,1)]+[box((0,.255,.15), .38,.045,.045,.010), box((0,1.165,.15), .38,.045,.045,.010)], '#d89078'), ([box((0,.71,.142), .305,.415,.004,.002)], '#5c5490'), ([box((0,1.235,0), .46,.040,.23,.012)], '#8c5c6c'), ([dia((0,y0,-.01), .455, .34)], TH), ([dia((0,y0,.155), .415, .030)], KL), ([dia((0,y0,.166), .360, .022)], '#fff8e6'),
        ([box((.300*math.sin(a),y0+.300*math.cos(a),.180), .010 if k % 3 else .015,.026 if k % 3 else .036,.004,.002,(0,0,-math.degrees(a))) for k, a in enumerate(np.linspace(0,6.283,13)[:-1]) if k != 9], CHI), ([ell((s*.42,1.20,.10), .055,.075,.055) for s in (-1,1)], KL), ([box((0,2.10,-.02), .15,.035,.12,.010)], '#8c5c6c'), ([ell((s*.385,.05,.18), .075,.055,.075) for s in (-1,1)], '#6c4c60'),
        ([ell((0,.905+.0,.0),.001)], KL), ([dia((.0,1.165,.200), .055, .012)], KL), ([dia((0,1.172,.207), .015, .006), extr([(-.006,0),(.006,0),(.012,-.030),(-.012,-.030)], .006, (0,1.170,.207))], '#3c3450')]+[([dia((.415*math.sin(a)*1.0,y0+.415*math.cos(a),.172), .046, .012) for a in np.radians(np.linspace(-100,100,9))], '#6c4c7c')], .62)
    so = [chu('g9', '9', .125, .006, (-.292,y0-.042,.180), '#e05848')]
    lac = nhe('lac', [([box((0,.86,.170), .009,.250,.006,.003)], KL), ([dia((0,.60,.172), .115, .026)], KL), ([ell((0,.60,.188), .070,.070,.010)], '#fff0b8')], .8, pivot=(0,1.11,.17)); kg = nhe('kimg', [([box((0,y0+.090,.192), .014,.095,.004,.003), extr([(-.036,0),(.036,0),(0,.062)], .008, (0,y0+.170,.192))], CHI)], .6, pivot=(0,y0,.19)); kp = nhe('kimp', [([box((0,y0+.115,.202), .010,.120,.004,.003), extr([(-.026,0),(.026,0),(0,.056)], .008, (0,y0+.225,.202))], '#e05848'), ([dia((0,y0,.207), .028, .014)], KL)], .6, pivot=(0,y0,.2))
    ch = nhe('chuong', [([lathe(curve([(.0,.16),(.045,.155),(.066,.12),(.082,.05),(.115,.012),(.120,0),(.108,.0),(.070,.055),(0,.13)],3), (0,2.155,-.02), n=20)], KL), ([ell((0,2.150,-.02), .028)], '#b07c38'), ([ring((0,2.325,-.02), .022,.007,'z',12)], KL)], .7, pivot=(0,2.33,-.02))
    d = [nhe(f'd{k+1}', [([ell((.415*math.sin(a),y0+.415*math.cos(a),.182), .048,.048,.020)], '#ffe88c')], .7, pivot=(.415*math.sin(a),y0+.415*math.cos(a),.17)) for k, a in enumerate(np.radians(np.linspace(-100,100,9)))]
    return [ve('than', [than, *so]), lac, kg, kp, ch, *d]
@P('rang')
def f():      # bánh răng đồng quay trên tường, bán kính .40. Gốc ở tâm
    R = .40; return nhe('rang', [([extr(gear(R, R*.86, 14), .05)], Y('#c08c40','#f4cc78')), ([dia((0,0,.012), R*.66, .040)], '#8c78b0'), ([box((0,0,.030), R*.68,.030,.014,.005,(0,0,a)) for a in (0,60,120)]+[dia((0,0,.034), .085, .036), ring((0,0,.032), R*.66,.014,'z',28)], KL), ([dia((0,0,.055), .035, .016)], '#e8604c')], .8)
@P('canhcong')
def f():      # một cánh cổng 1,02 x 2,00, hai mặt như nhau; gốc ở bản lề (mép trái), đáy
    w, h = 1.02, 2.0; return nhe('canhcong', [([box((.064+.1275*k,h/2,0), .061,h/2-(.0),.032,.010) for k in range(8)], lambda Q, n: mix('#4f9498','#7cc0bc', ss(np.abs(n[:,2]), .2, .9))), ([box((w/2,y,z), w/2-.01,.050,.010,.008) for y in (.35,1.60) for z in (-.036,.036)], '#f0b860'), ([ell((x,y,z), .021,.021,.010) for y in (.35,1.60) for z in (-.048,.048) for x in (.12,.38,.64,.90)], '#fff0c0'), ([ring((w-.12,.98,z), .062,.013,'z',18) for z in (-.055,.055)]+[ell((w-.12,1.05,z), .026,.030,.018) for z in (-.045,.045)], KL)], .5)
@P('nang')
def f():      # vệt nắng trải từ cổng vào sàn; gốc ở ngưỡng cổng, trải ra z dương
    me = bpy.data.meshes.new('glassynang'); V_ = [(-1.0,0,0),(1.0,0,0),(1.75,0,2.35),(-1.55,0,2.35),(-.35,0,2.35),(.55,0,2.35)]; me.from_pydata([B(v) for v in V_], [], [(0,3,4),(0,4,5,1),(1,5,2)]); me.update(); ob = link(bpy.data.objects.new('glassynang', me)); bm = bmesh.new(); bm.from_mesh(me)
    for q in bm.faces: q.normal_update(); (q.normal.z < 0) and q.normal_flip()
    bm.to_mesh(me); bm.free(); paint(ob, '#ffe07a', ao=0, jitter=0); vmat(ob, 'glassynang'); return ob
# ═════ trang t6: túi hạt kê treo vào quả lắc, chín cái tổ quanh đồng hồ
@P('tuike')
def f():      # túi vải hạt kê, gốc ở cổ túi (chỗ buộc), thân thòng xuống .27. nút: than, t54, t63, t72, t90 (số trên túi), cong (5 + 4 = 9)
    v = nhe('than', [([lathe(curve([(0,-.272),(.070,-.268),(.118,-.215),(.128,-.150),(.098,-.075),(.040,-.022),(.026,0),(.044,.026),(.066,.050),(.050,.046),(0,.020)],3), n=22)], lambda Q, n: mix(mix('#d8a868','#f4d8a0', ss(n[:,1]*.5+n[:,2]*.6, -.5, .8)), '#fff0c8', ss(np.sin(np.arctan2(Q[:,2],Q[:,0])*9), .75, 1)*.35)), ([ring((0,0,0), .032,.011,'y',16)], SAN), ([ell((s*.030,-.004,.034), .026,.014,.010,(0,0,s*24)) for s in (-1,1)], SAN), ([ell((0,-.150,.112), .078,.064,.022)], '#fffaf0')], .7)
    return [v]+[chu(f't{t}', t, .078, .008, (0,-.178,.134), CHI) for t in ('54','63','72','90')]+[ve('cong', [nhe('cb', [([box((.50,.300,.03), .285,.090,.012,.010)], '#f0a08c'), ([box((.50,.300,.040), .268,.074,.010,.008)], '#fffaf0')], .5), chu('ct', '5 + 4 = 9', .110, .010, (.50,.262,.052), CHI, w_max=.48)], pivot=(.50,.30,.03))]
TO9 = [(-.71,.50),(-.99,.86),(-.69,1.20),(-.98,1.56),(.69,.50),(1.01,.80),(.69,1.14),(1.03,1.46),(1.37,1.10)]      # tâm cửa tổ, tính từ giữa đồng hồ; khớp TO9 trong kịch bản
@P('to9')
def f():      # chín căn nhà chim cúc cu treo tường quanh đồng hồ, mỗi nhà một màu mái. Gốc: giữa đồng hồ, sàn, mặt trước nhà ở z 0
    M_ = ['#f0826c','#5aa4b8','#f2b84c','#a98ad6','#6cb890','#f29eb6','#4a88a6','#e8925c','#8c78b0']; T_ = ['#fff0d8','#ffe4d4','#e8f2e8']; ps = []
    for k, (x, y) in enumerate(TO9):
        ps += [([box((x,y-.01,-.095), .160,.165,.095,.012)], T_[k%3]), ([box((x+s*.098,y+.190,-.085), .122,.015,.125,.006,(0,0,-s*38)) for s in (-1,1)]+[ell((x,y+.262,-.02), .022,.020,.075)], M_[k]), ([extr([(-.150,0),(.150,0),(0,.115)], .020, (x,y+.145,-.012))], T_[k%3]),
               ([dia((x,y-.005,.004), .126, .010)], '#4c4470'), ([ring((x,y-.005,.008), .130,.014,'z',20)], M_[k]), ([box((x,y-.178,.030), .130,.012,.055,.005)], '#c88860'), ([extr(star(.024,.012,5), .010, (x,y+.186,.004))], VANG)]
    return nhe('to9', ps, .30)
P.run()
