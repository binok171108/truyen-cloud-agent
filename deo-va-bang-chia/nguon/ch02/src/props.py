# đồ vật chương 2: tóc giả bông, búa, mặt bàn, tổ chim, chim, trứng, giá sô-cô-la chín ô, sô-cô-la chảy, bập bênh, dưa, mặt bùn, toé bùn, bong bóng bùn, dâu, đĩa, rổ, sổ, lông mày, sao chóng mặt
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch02/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886'
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.015):      # khối nhẹ, cạnh sắc, không nặn lại (như W.add)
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
hai = lambda c, d, a=-.6, b=.8: (lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, a, b)))

@P('tocgia')
def f():      # tóc giả quan tòa bằng bông: gốc ở TÂM đầu (bán kính .115); chừa mặt phía +z
    r = np.random.default_rng(4); q = []
    for lat, m, s in ((86,1,.052), (58,7,.050), (30,9,.046), (4,8,.044), (-22,7,.042)):
        for k in range(m):
            a = 2*math.pi*(k+.5*(lat % 4 == 2))/m; x, z = math.sin(a), math.cos(a)
            if z > (.86 if lat > 40 else .12): continue
            R = .118; q.append(ell((R*math.cos(math.radians(lat))*x, R*math.sin(math.radians(lat)), R*math.cos(math.radians(lat))*z-.006), s*r.uniform(.92,1.12)))
    for sx in (-1, 1):      # hai lọn dài hai bên má
        for k in range(4): q.append(ell((sx*(.122+.006*(k % 2)), -.055-.052*k, .010), .037-.002*k, .033, .036))
    q += [ell((x, .092, .070), .036,.030,.030) for x in (-.050, 0, .050)]
    return nhe('tocgia', [(q, lambda P, n: mix('#cfd4e6', '#fffdf6', ss(n[:,1]*.6+n[:,2]*.5, -.7, .5)))], .30)

@P('bua')
def f():      # búa gỗ: gốc ở chỗ nắm, cán dọc +y, đầu búa ngang theo z
    g = hai('#d89a5c', '#a06a44')
    return nhe('bua', [(cap((0,-.05,0), (0,.20,0), .013), hai('#e8bc84', '#b88858')), (cyl((0,.225,-.085), (0,.225,.085), .050, n=20), g), ([cyl((0,.225,s*.060), (0,.225,s*.076), .055, n=20) for s in (-1,1)], VANG)], .6)

@P('matban')
def f():      # mặt bàn tòa án đặt trên lưng Dẻo: ván gỗ, khăn xanh rủ trước, cục gỗ kê gõ búa, tờ giấy; gốc giữa đáy
    tua = [extr([(-.045,0),(.045,0),(0,-.050)], .010, (-.225+.09*k,.004,.204)) for k in range(6)]
    return nhe('matban', [(box((0,.014,0), .315,.014,.20,.008), hai('#ecc896', '#c49464')), (box((0,.0295,0), .265,.0025,.204,.001), '#5aa4b8'), (box((0,.010,.2035), .275,.020,.004,.002), '#4a94aa'), (tua, VANG), (cyl((.045,.030,-.085), (.045,.058,-.085), .066, n=22), hai('#d89a5c', '#a06a44')), (box((-.15,.034,.05), .075,.002,.055,.001,(0,12,0)), KEM), ([box((-.15+.012*math.sin(k),.0370,.025+.022*k), .050-.008*(k % 2),.0008,.004,.0003,(0,12,0)) for k in range(3)], '#8a9cb4')], .6)

@P('to')
def f():      # tổ chim đội trên đầu: gốc giữa đáy
    r = np.random.default_rng(7); q = []
    for lop, (R, y) in enumerate(((.075,.014), (.098,.032), (.110,.052), (.102,.070))):
        for k in range(9): a = k*.698+lop*.35; b = a+.85; q.append(cap((R*math.sin(a), y+r.uniform(-.008,.008), R*math.cos(a)), (R*1.02*math.sin(b), y+r.uniform(-.006,.012), R*1.02*math.cos(b)), .0085))
    lo = [cap((.10*math.sin(a),.055,.10*math.cos(a)), (.165*math.sin(a+.25),.075+.02*math.sin(a*3),.165*math.cos(a+.25)), .005) for a in (.4,1.5,2.4,3.6,4.4,5.6)]
    return nhe('to', [(q, lambda P, n: mix('#a87850', '#ecc88c', ss(n[:,1]+nz3(P,40)*.6, -.6, .9))), (lo, '#d8a868'), (ell((0,.028,0), .088,.022,.088), '#b88a5e'), ([ell((.108*math.sin(a),.074,.108*math.cos(a)), .022,.007,.012,(0,a*57,20)) for a in (1.0,5.1)], '#84b84c')], .34)

@P('chim')
def f():      # chim vàng: 'than' thân có mắt mỏ, 'canhA' 'canhB' hai cánh, 'mo' nửa mỏ dưới; gốc ở chân, nhìn ra +z
    than = nhe('than', [([ell((0,.070,0), .062,.060,.066), ell((0,.140,.022), .052,.050,.050)], hai('#ffd458', '#f0a83c')), (ell((0,.062,.030), .046,.044,.044), '#fff2c8'), ([ell((s*.028,.150,.060), .0135,.0165,.008) for s in (-1,1)], '#2f2836'), ([ell((s*.028-.004,.156,.067), .0048) for s in (-1,1)], '#ffffff'), ([ell((s*.043,.132,.052), .010,.007,.006) for s in (-1,1)], '#f6a08c'), (cap((0,.137,.066), (0,.134,.100), .0135,.003), '#f08838'), ([cap((0,.185,.018), (dx,.222,-.004), .008,.004) for dx in (-.018,0,.018)], '#f08c5c'), ([ell((s*.012,.072,-.085), .016,.012,.050,(-24,s*10,0)) for s in (-1,1)], '#f0a03c'), ([cap((s*.024,.022,.008), (s*.026,.003,.012), .005) for s in (-1,1)]+[cap((s*.026,.004,.0), (s*.028,.004,.034), .0055) for s in (-1,1)], '#f08838')], .42)
    canh = [nhe('canh'+k, [([ell((s*.068,.076,-.012), .015,.032,.050,(-14,0,0)), ell((s*.071,.058,-.034), .011,.020,.036,(-14,0,0))], hai('#f6b040', '#d88830'))], .42, pivot=(s*.058,.100,.0)) for k, s in (('A',1), ('B',-1))]
    mo = nhe('mo', [(cap((0,.127,.064), (0,.120,.088), .010,.003), '#e07030')], .42, pivot=(0,.128,.062)); return [than, *canh, mo]
@P('trung')
def f(): return nhe('trung', [(ell((0,.045,0), .036,.045,.036), lambda P, n: np.where((nz3(P, 52) > .42)[:,None], hexrgb('#c49a80'), mix('#e8dcd0', '#fffdf4', ss(n[:,1]+n[:,2]*.5, -.6, .6))))], .55)

SO, RB = .112, .046      # bước ô, nửa ô
def ngoi_o(c, r): return ((c-1)*SO, (1-r)*SO)
def o_scl(name, x, y, z=.028):
    return nhe(name, [(box((x,y,z), .052,.052,.017,.008), hai('#8c5a40', '#64402f')), (box((x,y,z+.016), .036,.036,.004,.003), hai('#a06c4e', '#744c38')), (extr(star(.020,.010), .004, (x,y,z+.019)), '#c08c68')], .6, pivot=(x,y,z))
@P('sc')
def f():      # giá sô-cô-la đứng: tấm gỗ có hai chiếu (trái sáu ô có vương miện, phải hai ô có khăn cam), 'khuon' giấy bạc chín ô ở giữa, o1..o8, 'thieu' ô trống; mặt nhìn +z, gốc ở tâm
    cr = extr([(-.050,0),(-.060,.052),(-.026,.026),(0,.066),(.026,.026),(.060,.052),(.050,0)], .010, (-.255,.140,.016)); kh = extr([(-.046,.045),(.046,.045),(0,-.030)], .010, (.285,.160,.016))
    bang = nhe('bang', [(box((0,0,-.012), .475,.235,.013,.016), hai('#ecc896', '#c08c60')), (box((0,0,.003), .452,.212,.004,.006), '#fff4dc'), (box((-.255,-.030,.008), .182,.126,.003,.010), '#9ed4dc'), (box((.285,-.030,.008), .128,.126,.003,.010), '#ffd49c'), (cr, '#f6b83c'), ([ball((-.255+dx,.140+dy,.022), .009) for dx, dy in ((-.060,.054),(0,.068),(.060,.054))], SAN), (kh, '#f08a34')], .6)
    khu = nhe('khuon', [(box((0,0,.006), .190,.190,.006,.010), lambda P, n: mix('#b4c4d8', '#f4f8fc', ss(n[:,2]*.3+np.sin(P[:,0]*60+P[:,1]*45)*.6, -.5, 1.1))), ([box((ngoi_o(c, r)[0],ngoi_o(c, r)[1],.0125), .050,.050,.0015,.004) for c in range(3) for r in range(3)], '#8ea2bc'), ([box((s*.186,0,.016), .010,.196,.010,.003) for s in (-1,1)]+[box((0,s*.186,.016), .196,.010,.010,.003) for s in (-1,1)], '#e0586c')], .6, pivot=(0,0,0))
    ds = [(c, r) for r in range(3) for c in range(3)]; O = [o_scl(f'o{i+1}', *ngoi_o(*ds[i])) for i in range(8)]; x, y = ngoi_o(2, 2); L = .047
    net = [box((x+q*L*.62,y+s*L,.022), .012,.004,.004,.001) for s in (-1,1) for q in (-1,0,1)]+[box((x+s*L,y+q*L*.62,.022), .004,.012,.004,.001) for s in (-1,1) for q in (-1,0,1)]
    th = fuse('thieu', [nhe('t', [(net, '#e8483c')], .4), chu('h', '?', .082, .008, (x,y-.029,.024), '#e8483c')], pivot=(x,y,.02)); return [bang, khu, *O, th]
@P('chay')
def f():      # sô-cô-la chảy trên gốc cây: 'giay' giấy bạc, 'o' tám ô mềm oặt, 'vung' vũng chảy có giọt nhỏ khỏi mép trước; gốc giữa đáy
    G = nhe('giay', [(box((0,.004,-.02), .20,.004,.17,.008,(0,8,0)), lambda P, n: mix('#a8b8d0', '#f4f8fc', ss(np.sin(P[:,0]*70+P[:,2]*50), -.5, 1.0)))], .6)
    q = []
    for i in range(8): c, r = i % 3, i//3; q += [box(((c-1)*SO,.024,(r-1)*SO*.86-.02), .050,.016,.043,.013,(0,(i*37 % 13)-6,(i*23 % 9)-4)), ell(((c-1)*SO,.012,(r-1)*SO*.86-.02), .064,.012,.056)]
    o = nhe('o', [(q, hai('#9a6448', '#64402f'))], .5)
    v = sculpt('vung', [([ell((0,.008,.0), .31,.020,.22), ell((-.20,.006,.10), .15,.016,.12), ell((.21,.006,.07), .16,.016,.13), ell((.02,.004,.20), .20,.018,.13), ell((-.12,.004,-.13), .16,.014,.09)]+[cap((x,.0,.325), (x+.004,-h,.345), .021,.028) for x, h in ((-.13,.12),(-.02,.21),(.085,.10),(.17,.16))]+[ell((x,.0,.29), .030,.016,.05) for x in (-.13,-.02,.085,.17)], lambda P, n: mix(mix('#5e3a2c', '#8c5a40', ss(n[:,1]*.7+n[:,2]*.4, -.4, .9)), '#e8c4a4', ss(n@np.array([-.35,.80,.48]), .955, .99)*.7))], .0095, tris_max=1500, clay_amp=0); set_pivot(v, (0,0,0)); return [G, o, v]

@P('bapbenh')
def f():      # bập bênh: 'tru' chân gốc cây, 'don' đòn (gốc ở trục quay). Ghế ở x ±1.5 (mặt ghế y .075), khay dưa từ ±.22 tới ±.98
    tru = nhe('tru', [([cyl((0,-.46,0), (0,-.075,0), .20,.145, n=20)], lambda P, n: mix('#a8785c', '#dcae84', ss(np.sin(np.arctan2(P[:,2],P[:,0])*9)*.5+n[:,1]*.3, -.6, .8))), ([box((0,-.02,s*.165), .085,.105,.020,.012) for s in (-1,1)], LAM), (cyl((0,0,-.205), (0,0,.205), .030, n=16), '#8a9cb4'), ([cyl((0,0,s*.200), (0,0,s*.222), .052, n=18) for s in (-1,1)], VANG)], .6)
    D = [(box((0,0,0), 1.80,.024,.120,.016), hai('#ffd27c', '#e09c4c')), ([box((s*.60,.0,.1215), .36,.0245,.003,.001) for s in (-1,1)], '#fff2dc')]
    for s, c, c2 in ((-1, '#f0826c', '#f8b49c'), (1, '#4a94aa', '#8cc8d4')):
        D += [(ell((s*1.50,.048,0), .175,.030,.118), hai(c2, c)), (box((s*1.725,.130,0), .020,.120,.130,.018,(0,0,-s*8)), hai(c, c)), ([ell((s*1.728,.262,0), .024,.026,.060)], VANG), (cap((s*1.150,.02,0), (s*1.165,.215,0), .014), '#8a9cb4'), (cap((s*1.165,.222,-.085), (s*1.165,.222,.085), .017), c),
              (box((s*.60,.034,0), .385,.008,.105,.004), hai('#ecc896','#c49464')), ([box((s*.60,.050,q*.104), .385,.024,.009,.004) for q in (1,-1)], hai('#d8a874','#b0805c')), ([box((s*x,.075,0), .010,.050,.104,.004) for x in (.222,.978)], hai(c, c))]
    return [tru, nhe('don', D, .6, pivot=(0,0,0))]
@P('dua')
def f():      # quả dưa nhỏ sọc, gốc ở tâm, bán kính .083
    R = .083; o = grid('q', lambda U, W: np.stack([R*np.sin(W*np.pi)*np.sin(U*2*np.pi), -R*.96*np.cos(W*np.pi), R*np.sin(W*np.pi)*np.cos(U*2*np.pi)], 1), 20, 12, lambda P, n: mix(mix('#4a9a50', '#7cc45c', ss(n[:,1]*.5+n[:,2]*.5, -.5, .9)), '#2f7a50', ss(np.cos(np.arctan2(P[:,0],P[:,2])*7+nz3(P,30)*.9), .15, .55)), jitter=.0)
    return fuse('dua', [o, nhe('c', [(cap((0,.076,0), (.012,.104,.006), .0075,.006), '#b88a5e'), (ell((0,.081,0), .020,.005,.020), '#c4dc7c')], .4)])
@P('bun')
def f():      # mặt bùn sóng sánh, gốc ở giữa; mép luồn dưới bờ cát
    def ham(U, W): a = U*2*np.pi; return np.stack([1.10*W*np.sin(a), .010*np.sin(W*17+U*6.283)*(1-W*.6), .78*W*np.cos(a)], 1)
    return grid('bun', ham, 40, 11, lambda P, n: mix(mix('#80563f', '#a87a58', ss(np.sin(np.hypot(P[:,0]/1.1,P[:,2]/.78)*17+np.arctan2(P[:,0],P[:,2]))+nz3(P,3)*.8, -.9, 1.3)), '#e2c4a4', ss(nz3(P*np.array([1,1,2.6]), 5, 3), .44, .62)*.55), jitter=0)
@P('toe')
def f():      # vương miện bùn toé lên; gốc giữa đáy
    r = np.random.default_rng(3); q = []
    for k in range(13): a = 2*math.pi*k/13; h = r.uniform(.26,.50); R0, R1 = .26, .26+h*.62; p = lambda t: ((R0+(R1-R0)*t**1.3)*math.sin(a), h*math.sin(t*1.75), (R0+(R1-R0)*t**1.3)*.8*math.cos(a)); q += [cap(p(0), p(.35), .062, .046), cap(p(.35), p(.7), .046, .030), cap(p(.7), p(1), .030, .034), ell((p(1)[0]*1.13, p(1)[1]+.07*(k % 3), p(1)[2]*1.13), .026+.008*(k % 2))]
    q.append(ell((0,.0,0), .32,.09,.27)); return nhe('toe', [(q, lambda P, n: mix(mix('#7a503a', '#b08460', ss(n[:,1]*.6+n[:,2]*.5, -.6, .9)), '#f0d8bc', ss(n@np.array([-.4,.7,.6]), .93, .98)*.7))], .30, goc=80)
@P('bongbun')
def f(): return nhe('bongbun', [(ell((0,.0,0), .085,.080,.080), lambda P, n: mix(mix('#80563f', '#b48a66', ss(n[:,1]*.6+n[:,2]*.4, -.5, .9)), '#fff0dc', ss(n@np.array([-.42,.66,.62]), .90, .95)*.85))], .7)

@P('dauqua')
def f():      # quả dâu, gốc ở tâm
    d = grid('d', lambda U, W: (lambda r, y: np.stack([r*np.sin(U*2*np.pi), y, r*np.cos(U*2*np.pi)], 1))(.050*np.sin(np.pi*W**.80)**.80*(.62+.42*W), -.052+.100*W), 14, 9, lambda P, n: np.where(((np.sin(np.arctan2(P[:,0],P[:,2])*7+np.floor(P[:,1]/.018)*3.1) > .80) & (np.abs((P[:,1]/.018 % 1)-.5) < .32))[:,None], hexrgb('#ffe08a'), mix('#c83c40', '#f4645c', ss(n[:,1]*.5+n[:,2]*.5, -.6, .8))), jitter=0)
    return fuse('dauqua', [d, nhe('l', [([ell((.024*math.sin(a),.046,.024*math.cos(a)), .010,.005,.024,(12,a*57.3,0)) for a in np.linspace(0,6.283,7)[:-1]], '#64b04c'), (cap((0,.046,0), (.006,.072,0), .005), '#84b84c')], .36)])
@P('diadau')
def f():      # đĩa bầu dục đựng hai hàng dâu, gốc giữa đáy
    return nhe('diadau', [(lathe([(0,0),(.17,0),(.18,.008),(.236,.017),(.241,.018),(.264,.024),(.270,.030),(.262,.034),(.236,.0285),(.231,.0275),(.18,.016),(0,.014)], n=36, kz=.72), lambda P, n: np.where((np.hypot(P[:,0], P[:,2]/.72) > .2385)[:,None], hexrgb('#7cbccc'), hexrgb('#fffaf0')))], 1)
@P('ro')
def f():      # rổ mây đầy dâu, gốc giữa đáy
    r = np.random.default_rng(2); q = [ell((.115*math.sin(a)*(k > 3),.155+.020*(k < 4),.115*math.cos(a)*(k > 3)) if k > 3 else (.05*math.sin(k*1.57),.185,.05*math.cos(k*1.57)), .040,.044,.040) for k, a in enumerate(np.linspace(0, 6.28*1.36, 12))]
    return nhe('ro', [(lathe([(0,0),(.115,0),(.130,.05),(.160,.150),(.168,.158),(.152,.160),(.120,.09),(0,.09)], n=24), lambda P, n: mix('#b88454', '#f0cc94', ss(np.sin(np.arctan2(P[:,0],P[:,2])*22)*np.sin(P[:,1]*190), -.5, .6))), (tube([(-.155,.15,0),(-.140,.27,0),(-.07,.345,0),(.07,.345,0),(.140,.27,0),(.155,.15,0)], .011), '#c49464'), (q, hai('#f4645c', '#c83c40')), ([ell((p*.09,.215,.03), .022,.006,.014,(0,p*50,0)) for p in (-.6,.7)], '#64b04c')], .42)
@P('so2')
def f():      # sổ của thư kí tòa và cây bút lông; gốc giữa, mặt chữ quay ra +z
    return nhe('so2', [(box((0,0,0), .072,.092,.008,.005), '#e8604c'), (box((0,-.004,.008), .062,.080,.003,.001), KEM), (box((0,.088,.010), .030,.012,.008,.003), '#8a9cb4'), ([box((-.008*(k % 2),.045-.026*k,.0115), .044-.008*(k % 2),.0035,.0008,.0003) for k in range(4)], '#8a9cb4'), (extr(star(.018,.009), .003, (.032,-.060,.012)), '#f0826c'), (cap((.092,-.055,.012), (.106,.050,.012), .0065), VANG), (ell((.110,.085,.012), .012,.045,.006,(0,0,-8)), '#8cc8d4')], .5)
@P('longmay')
def f():      # hai nét lông mày hoạt hình vẽ nổi trên tóc mái của Cốm: 'may' bên nhướn (cong), 'thap' bên kia nằm yên; viền màu da để nổi trên tóc. Gốc mỗi nét ở giữa nét
    def net(ten, p):
        return nhe(ten, [(tube([(x,y,z-.004) for x, y, z in p], .0150, .0125), "#ffe8da"), (tube([(x,y,z+.0075) for x, y, z in p], .0098, .0070), "#33191a")], .5)
    return [net('may', [(x, .010-14*(x-.004)**2, .004-6*x*x) for x in np.linspace(-.034,.034,9)]), net('thap', [(-x, .003-5*(x-.004)**2, .004-6*x*x) for x in np.linspace(-.032,.032,8)])]
@P('aosc')
def f():      # Vua giống hệt thanh sô-cô-la: thanh sáu ô bọc thân, giấy bạc và vỏ đỏ ở nửa dưới; gốc giữa thân
    o_ = [box((dx*.046,.052-.044*r,.036), .021,.020,.010,.004) for dx in (-1,0,1) for r in range(3)]
    rang = [extr([(-.012,0),(.012,0),(0,.022)], .006, (-.066+.022*k,-.036,.040)) for k in range(7)]
    return nhe('aosc', [(box((0,.012,0), .072,.070,.036,.010), hai('#84523a', '#5a3627')), (o_, hai('#a06c4e', '#6c4431')), (box((0,-.052,0), .076,.022,.041,.006), lambda P, n: mix('#a8b8d0', '#f8fbff', ss(np.sin(P[:,0]*110+P[:,1]*60), -.5, 1.0))), (rang, '#f4f8fc'), (box((0,-.082,0), .079,.022,.044,.008), '#e0586c'), (extr(star(.017,.008), .004, (0,-.082,.046)), VANG)], .6)
@P('chongmat')
def f():      # vòng sao xoay quanh đầu khi chóng mặt; gốc giữa
    return nhe('chongmat', [([extr(star(.036,.017), .012, (.155*math.sin(a),.014*(k % 2),.155*math.cos(a)), (0,a*57.3,0)) for k, a in enumerate(np.linspace(0,6.283,6)[:-1])], VANG), (ring((0,.004,0), .155, .003, n=30), '#fff2b4')], .5)

# ═════ trang t6: hàng khách tới kiện. Con vật một khối, đầu to mắt to, nhìn ra +z, gốc giữa đáy
MD = '#2f2836'
def mat(x, y, z, r, k=.42):      # đôi mắt long lanh: lòng đen, đốm sáng to nhỏ
    return [([ell((s*x,y,z), r,r*1.22,r*.62) for s in (-1,1)], MD), ([ell((s*x-r*.28,y+r*.45,z+r*.52), r*k) for s in (-1,1)]+[ell((s*x+r*.34,y-r*.40,z+r*.54), r*.20) for s in (-1,1)], '#ffffff')]
def ma(x, y, z, r): return ([ell((s*x,y,z), r,r*.62,r*.40) for s in (-1,1)], '#f6a08c')
def soc(ten, dam, sang, bung, no):
    g = hai(sang, dam); T = [(-.0,.050,-.075,.040), (0,.090,-.128,.054), (0,.150,-.150,.064), (0,.212,-.132,.066), (0,.258,-.094,.056), (0,.262,-.058,.036)]
    return nhe(ten, [([ell((0,.085,0), .068,.082,.062)]+[ell((s*.045,.040,.012), .036,.044,.050) for s in (-1,1)], g), (ell((0,.200,.012), .083,.072,.070), g), ([ell((s*.050,.183,.045), .036,.030,.032) for s in (-1,1)]+[ell((0,.088,.034), .044,.060,.036)], bung),
        ([ell((x,y,z), r*.92,r,r) for x,y,z,r in T], lambda P, n: mix(mix(dam, sang, ss(n[:,1]*.5+n[:,2]*.4+nz3(P,16)*.35, -.6, .8)), bung, ss(P[:,1], .235, .300)*.75)), ([cap((s*.050,.252,.0), (s*.066,.300,-.006), .023,.009) for s in (-1,1)], g), ([cap((s*.050,.258,.013), (s*.062,.285,.008), .011,.005) for s in (-1,1)], '#f6b8a4'),
        *mat(.034, .206, .072, .0165), ma(.063, .182, .060, .015), (ell((0,.190,.084), .0085,.0065,.006), '#8a4a48'), ([box((s*.0055,.168,.0775), .0050,.0085,.0025,.001) for s in (-1,1)], '#fffdf6'), ([cap((s*.052,.118,.026), (s*.040,.108,.078), .0165,.0150) for s in (-1,1)], g), ([ell((s*.038,.012,.052), .024,.013,.036) for s in (-1,1)], sang),
        ([ell((0,.137,.058), .020,.013,.012), ell((-.026,.139,.052), .020,.016,.010,(0,0,20)), ell((.026,.139,.052), .020,.016,.010,(0,0,-20))], no)], .40, goc=60)
@P('soca')
def f(): return soc('soca', '#b86a3c', '#ec9c5c', '#fff0d8', '#4a88a6')
@P('socb')
def f(): return soc('socb', '#7c7690', '#b8b4cc', '#fff4ea', '#f0826c')
@P('hatde')
def f():      # hạt dẻ căng bóng, chóp nhọn, đáy nhạt; gốc ở tâm
    d = grid('d', lambda U, W: (lambda r, y: np.stack([r*np.sin(U*2*np.pi), y, r*.90*np.cos(U*2*np.pi)], 1))(.060*np.sin(np.pi*W**.86)**.62*(1-.42*np.clip(W-.62,0,1)**1.0*1.6), -.050+.108*W), 18, 11, lambda P, n: np.where((P[:,1] < -.026+.004*np.sin(np.arctan2(P[:,0],P[:,2])*6))[:,None], hexrgb('#e8c498'), mix(mix('#6e3a2c', '#a45c3c', ss(n[:,1]*.6+n[:,2]*.5, -.6, .8)), '#fff0d8', ss(n@np.array([-.46,.60,.65]), .945, .985)*.8)), jitter=0)
    return fuse('hatde', [d, nhe('c', [(cap((0,.052,0), (0,.068,0), .007,.003), '#f0d8b0')], .35)])
def vit(ten, khan, khan2):      # vịt mẹ trùm khăn, tay (cánh) khép
    W = hai('#fffdf6', '#dcd8e4')
    return nhe(ten, [([ell((0,.120,-.010), .096,.082,.128), ell((0,.150,-.105), .046,.040,.062,(38,0,0)), cap((0,.155,.055), (0,.250,.075), .050,.044)], W), (ell((0,.290,.078), .068,.064,.064), W), ([ell((s*.090,.135,-.022), .022,.056,.088,(-12,0,0)) for s in (-1,1)], hai('#f4f2fa', '#c4c4d8')),
        ([ell((0,.322,.052), .074,.056,.066)], lambda P, n: np.where((np.sin(P[:,0]*150)*np.sin(P[:,1]*150+P[:,2]*60) > .55)[:,None], hexrgb('#fff6e0'), mix(khan2, khan, ss(n[:,1]*.6+n[:,2]*.4, -.7, .7)))), (ell((0,.283,.106), .056,.050,.044), '#fffdf6'), ([ell((s*.030,.218,.110), .026,.015,.013,(0,0,-s*24)) for s in (-1,1)]+[ell((0,.224,.114), .012)], khan),
        *mat(.029, .294, .1425, .0150), ([cap((s*.041,.304,.141), (s*.051,.313,.137), .0022,.0012) for s in (-1,1)], MD), ma(.044, .272, .132, .012), (ell((0,.271,.160), .029,.011,.030), '#f6a03c'), (ell((0,.260,.153), .022,.007,.022), '#e07838'), ([ell((s*.040,.008,.030), .030,.008,.040) for s in (-1,1)]+[cap((s*.038,.012,.012), (s*.040,.060,.0), .010) for s in (-1,1)], '#f6a03c')], .42, goc=70)
@P('vita')
def f(): return vit('vita', '#5aa4b8', '#3c80a6')
@P('vitb')
def f(): return vit('vitb', '#f49ab0', '#dc7490')
@P('vitcon')
def f():      # vịt con bông vàng, đầu to, chỏm lông
    Y = hai('#ffe27a', '#f2ac3c')
    return nhe('vitcon', [([ell((0,.046,-.006), .040,.036,.048), ell((0,.056,-.050), .014,.012,.020,(36,0,0))], Y), (ell((0,.098,.014), .041,.039,.038), Y), ([ell((s*.038,.050,-.010), .011,.022,.030,(-14,0,0)) for s in (-1,1)], hai('#ffd050', '#e89c34')), ([cap((0,.132,.010), (dx,.152,-.004), .005,.002) for dx in (-.009,.008)], '#f6b83c'), *mat(.0175, .102, .0465, .0088), ma(.028, .089, .042, .0075), (ell((0,.091,.058), .0145,.0065,.014), '#f08838'), ([ell((s*.017,.005,.010), .014,.005,.020) for s in (-1,1)], '#f08838')], .36, goc=70)
def oc(ten, vo, vo2, no):      # chị ốc sên: mắt trên hai râu, má hồng, nơ, vỏ cuộn
    than = hai('#fbe0b0', '#dcae84'); q = [cap((0,.030,-.120), (0,.034,.060), .020,.034), cap((0,.034,.060), (0,.118,.112), .036,.038), ell((0,.012,-.030), .046,.012,.125)]; xoan = []
    for k in range(30): t = k/29; a = t*2*math.pi*2.05; r = .078*(1-t)**.85+.006; xoan.append((r*math.cos(a)*1.0, r*math.sin(a)))
    C = (0,.118,-.035); V_ = [ell(C, .052,.090,.090)]
    vach = [cap((s*(.044+.016*(1-math.hypot(*xoan[k])/.09)),C[1]+xoan[k][1],C[2]+xoan[k][0]), (s*(.044+.016*(1-math.hypot(*xoan[k+1])/.09)),C[1]+xoan[k+1][1],C[2]+xoan[k+1][0]), .0085) for s in (-1,1) for k in range(0, 29)]
    return nhe(ten, [(q, than), (ell((0,.128,.122), .048,.043,.040), than), (V_, hai(vo, vo2)), (vach[::1], KEM), ([cap((s*.018,.160,.118), (s*.034,.218,.124), .0085,.0070) for s in (-1,1)], than), ([ell((s*.035,.230,.126), .0230) for s in (-1,1)], '#fffdf6'), ([ell((s*.034,.229,.1420), .0125,.0150,.0085) for s in (-1,1)], MD), ([ell((s*.034-.004,.235,.1492), .0048) for s in (-1,1)], '#ffffff'), ([cap((s*(.042+.008*k),.246,.140), (s*(.048+.012*k),.258,.142), .0022,.0014) for s in (-1,1) for k in (0,1)], MD),
        ma(.031, .118, .150, .0115), (tube([(-.012,.111,.1600),(0,.106,.1625),(.012,.111,.1600)], .0030), '#b4584c'), ([ell((s*.019,.176,.108), .019,.014,.010,(0,0,s*22)) for s in (-1,1)]+[ell((0,.174,.112), .0085)], no)], .34, goc=60)
@P('oca')
def f(): return oc('oca', '#f8b4c4', '#e07c94', '#f0826c')
@P('ocb')
def f(): return oc('ocb', '#9cd4d8', '#4a94aa', '#ffc84a')
@P('rau')
def f():      # lá rau cải: 'tuoi' xanh giòn, 'heo' dưa muối vàng oặt; gốc giữa đáy
    def la(U, W): u = U*2-1; w = .066*np.sin(np.pi*np.clip(W*.92+.06,0,1))**.7; return np.stack([u*w*(1+.10*np.sin(W*22)*np.abs(u)), .008+.030*(u*u)+.012*np.sin(W*9+u*2)*np.abs(u)+.018*(2*W-1)**2, -.095+.19*W], 1)
    def ve(c0, c1, g): return lambda P, n: mix(mix(c0, c1, ss(np.abs(P[:,0]), .012, .060)), g, np.exp(-(P[:,0]/.0065)**2)*.9)
    a = grid('a', la, np.linspace(0,1,9), np.linspace(0,1,12), ve('#8ccc5c', '#4aa050', '#e8f6c0'), jitter=0, wrap=False); b = grid('b', lambda U, W: la(U, W)*np.array([1,1,1])-np.array([0,.0035,0]), np.linspace(0,1,9), np.linspace(0,1,12), ve('#78bc54', '#3f9454', '#d8ecac'), jitter=0, wrap=False, flip=True)
    def oat(U, W): p = la(U, W); return np.stack([p[:,0]*.86, .010+.022*np.cos(p[:,0]*30)-.010+.012*np.sin(W*13), p[:,2]*.92], 1)
    c = grid('c', oat, np.linspace(0,1,9), np.linspace(0,1,12), ve('#c8b84c', '#a09038', '#ecdf90'), jitter=0, wrap=False); d = grid('d', lambda U, W: oat(U, W)-np.array([0,.0035,0]), np.linspace(0,1,9), np.linspace(0,1,12), ve('#b4a444', '#908034', '#dccf84'), jitter=0, wrap=False, flip=True)
    cu = nhe('cu', [(cap((0,.026,-.090), (0,.020,-.122), .0095,.0075), '#e8f6c0')], .4); cu2 = nhe('cu2', [(cap((0,.018,-.084), (0,.010,-.114), .0085,.0065), '#ecdf90')], .4)
    return [fuse('tuoi', [a, b, cu], pivot=(0,0,0)), fuse('heo', [c, d, cu2], pivot=(0,0,0))]
@P('vung')
def f(): return nhe('vung', [(cap((0,.014,0), (0,.040,0), .0150,.0045), lambda P, n: mix('#e8c890', '#fffaf0', ss(n[:,1]*.5+n[:,2]*.6, -.6, .8)))], .6)
@P('hu')
def f():      # hũ dưa muối của Vua: hũ sành men lam, dưa vàng thò lên miệng, nhãn hình lá cải; gốc giữa đáy
    return nhe('hu', [(lathe(curve([(0,0),(.052,0),(.080,.045),(.082,.085),(.062,.122),(.058,.132),(.068,.142),(.066,.146),(.054,.140),(.050,.128),(0,.120)], 2), n=26), lambda P, n: mix(mix('#4a88a6', '#a8dce8', ss(n[:,1]*.5+n[:,2]*.6, -.6, .9)), '#fffaf0', (np.abs(P[:,1]-.108) < .005)*1.0)), ([ell((.030*math.sin(a),.146+.008*(k % 2),.030*math.cos(a)), .026,.013,.017,(0,a*57,18)) for k, a in enumerate((.3,1.6,2.9,4.1,5.3))]+[ell((0,.154,0), .024,.014,.020)], lambda P, n: mix('#a89838', '#e8d868', ss(n[:,1]+nz3(P,60)*.5, -.5, .8))), (box((0,.066,.078), .032,.024,.007,.004), KEM), (ell((0,.066,.085), .011,.017,.003), '#84b84c')], .55, goc=50)
@P('sao')
def f():      # một tiếng cốc: ngôi sao vàng phồng, gốc ở tâm
    return nhe('sao', [(extr(star(.056,.030), .016), hai('#ffd860', '#f2a83c')), (extr(star(.038,.020), .024), '#fff0a8')], .6)
P.run()
