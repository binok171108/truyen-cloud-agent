"""Đồ dùng chung của truyện Cốm và Tấm Bản Đồ Kỳ Thú:  bpy311 props_com.py -- [tên,tên]   -> /tmp/com/raw rồi nén vào shared/models/props"""
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/tmp/com/raw')
GOLD = metal('#eab23c', '#fff2b4', '#b8782c'); INK = '#4c6a94'
V3 = lambda pts, z: [(x, y, z) for x, y in pts]
# ───────── Tấm Bản Đồ Kỳ Thú: tờ giấy 0,66 x 0,46 m đứng thẳng, gốc ở giữa, mặt quay về +z. Nút: giay, d01…d10 (nơi của từng chương), d11 (cả nhóm ở ô giữa)
CELL = {1:(-.235,.140), 2:(-.080,.150), 3:(.080,.150), 4:(.235,.140), 5:(.255,.000), 6:(.235,-.140), 7:(.080,-.152), 8:(-.080,-.152), 9:(-.235,-.140), 10:(-.255,.000)}
Z = .008
def giay():
    W2, H2 = .33, .23
    def col(P_, n):
        d = np.minimum(W2 - np.abs(P_[:,0]), H2 - np.abs(P_[:,1])); c = mix('#e2c48e', '#fbeecb', ss(d, .0, .055)); return mix(c, '#fff8e2', ss(nz3(P_*np.array([1,1,0]), 9, 3), .2, .9)*.6)
    wav = [box((x, y, 0), .045, .042, .0055, .005) for x in () for y in ()]
    prims = [box((0,0,0), W2, H2, .0062, .006)] + [ell((sx*W2*.995, -H2+.05+.075*k, 0), .010+.004*((k*3)%2), .030, .0060) for sx in (-1,1) for k in range(6)] + [ell((-W2+.06+.09*k, sy*H2*.995, 0), .040, .008+.003*(k%2), .0060) for sy in (-1,1) for k in range(7)]
    cuon = [cyl((-W2-.004, sy*(H2+.010), 0), (W2+.004, sy*(H2+.010), 0), .0155) for sy in (-1,1)]
    num = [ball((sx*(W2+.012), sy*(H2+.010), 0), .017) for sx in (-1,1) for sy in (-1,1)]
    ob = sculpt('giay', [(prims, col), (cuon, lambda P_, n: mix('#d9b67c', '#f8e6bd', ss(n[:,1]*.5+n[:,2]*.7, -.5, .8))), (num, '#c98a52')], .0062, tris_max=2600, clay_amp=.0006, ao=.12, jitter=.01)
    # khung ô giữa, đường chấm nối các nơi, hoa la bàn nhỏ
    R = [CELL[k] for k in range(1, 11)]; dots = []
    for a, b in zip(R, R[1:]+R[:1]):
        for t in np.linspace(.40, .60, 3): dots.append(ell((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, .0068), .0042, .0042, .0022))
    fr = [cap((-.155, s*.078, .0066), (.155, s*.078, .0066), .0026) for s in (-1,1)] + [cap((s*.155, -.078, .0066), (s*.155, .078, .0066), .0026) for s in (-1,1)]
    net = sculpt('net', [(dots, '#c98a52'), (fr, '#d8a860')], .0028, tris_max=1100, clay_amp=0, ao=0, jitter=0)
    return [ob, net]
def tranh(k, parts, s=1.0, vox=.0030, tris_=520):
    cx, cy = CELL[k] if k in CELL else (0, 0)
    return sculpt(f'd{k:02d}', parts, vox, tris_max=tris_, clay_amp=0, ao=.10, jitter=0, pivot=(cx, cy, Z))
def E(k, x, y, rx, ry, rz=.0045, rot=0): cx, cy = CELL.get(k, (0,0)); return ell((cx+x, cy+y, Z), rx, ry, rz, (0,0,rot))
def BX(k, x, y, w, h, r=.002, rot=0, d=.0040): cx, cy = CELL.get(k, (0,0)); return box((cx+x, cy+y, Z), w, h, d, r, (0,0,rot))
def TU(k, pts, r=.0030): cx, cy = CELL.get(k, (0,0)); return tube([(cx+x, cy+y, Z+.001) for x, y in pts], r)
def PO(k, pts, d=.0036): cx, cy = CELL.get(k, (0,0)); return extr([(cx+x, cy+y) for x, y in pts], d, (0,0,Z))
@P('bando', size=640, elev=2, azim=0)
def f():
    o = giay()
    # 1 nhà Cốm · 2 nhà tai mèo · 3 vầng trăng và sao · 4 cờ ca rô · 5 chong chóng
    o.append(tranh(1, [([BX(1,0,-.016,.030,.022)], '#fff6e2'), ([PO(1, [(-.042,.004),(0,.040),(.042,.004)])], '#e47e68'), ([BX(1,0,-.022,.008,.014,d=.0058)], '#3c80a6'), ([BX(1,-.018,-.012,.006,.006,d=.0058), BX(1,.018,-.012,.006,.006,d=.0058)], '#8bcfec'), ([E(1,-.046,-.026,.013,.013), E(1,.047,-.024,.014,.016)], '#84b844')]))
    o.append(tranh(2, [([BX(2,0,-.014,.034,.024)], '#fde6ea'), ([PO(2, [(-.040,.008),(-.036,.042),(-.014,.022),(.014,.022),(.036,.042),(.040,.008)])], '#f29eb6'), ([E(2,0,-.020,.010,.014,.0062)], '#a98ad6'), ([E(2,-.021,-.006,.007,.007,.0062), E(2,.021,-.006,.007,.007,.0062)], '#ffeaa0'), ([E(2,-.048,-.030,.011,.010), E(2,.048,-.030,.011,.010)], '#84b844')]))
    moon = [(.036*math.cos(math.radians(a)), .036*math.sin(math.radians(a))) for a in range(60, 301, 12)] + [(.018+.030*math.cos(math.radians(a)), .030*math.sin(math.radians(a))) for a in range(262, 97, -12)]
    o.append(tranh(3, [([PO(3, [(x+.004, y) for x, y in moon])], '#f2b84c'), ([PO(3, [(x+.026, y+.004) for x, y in star(.017,.0075)])], '#ffd56a'), ([PO(3, [(x+.040, y-.026) for x, y in star(.010,.0045)]), PO(3, [(x+.036, y+.032) for x, y in star(.009,.004)])], '#7f9ad0')]))
    o.append(tranh(4, [([BX(4,.008,.016,.0285,.0215)], '#fffaf0'), ([BX(4,.008-.0214+.01425*i,.016-.0142+.0142*j,.0070,.0070,.0006,0,.0062) for i in range(4) for j in range(3) if (i+j)%2 == 0], '#4c4658'), ([TU(4, [(-.024,.040),(-.024,-.042)], .0032)], '#96725a'), ([E(4,0,-.042,.046,.008)], '#84b844')], vox=.0022, tris_=900))
    pet = lambda a: [(math.cos(math.radians(a+b))*r, math.sin(math.radians(a+b))*r+.012) for b, r in ((0,.0), (4,.034), (42,.030), (58,.014))]
    o.append(tranh(5, [([PO(5, pet(a)) for a in (0,180)], '#e8604c'), ([PO(5, pet(a)) for a in (90,270)], '#5a9cb4'), ([TU(5, [(0,.012),(0,-.044)], .0032)], '#96725a'), ([E(5,0,.012,.0065,.0065,.0070)], '#ffc84a')]))
    # 6 bát mì · 7 khinh khí cầu và chuồng · 8 cá dưới sóng · 9 đảo hải đăng · 10 đảo kim tự tháp
    bowl_ = [(-.038,.000),(.038,.000),(.028,-.026),(.014,-.034),(-.014,-.034),(-.028,-.026)]
    o.append(tranh(6, [([PO(6, bowl_)], '#e8604c'), ([E(6,0,.002,.038,.008,.0055)], '#ffe4a0'), ([E(6,.010,.005,.009,.007,.0066)], '#fffaf0'), ([TU(6, [(x-.004,.016),(x+.004,.024),(x-.003,.032),(x+.003,.041)], .0024) for x in (-.018,0,.018)], '#9cc4d8'), ([TU(6, [(.016,.006),(.046,.030)], .0022), TU(6, [(.022,.004),(.050,.026)], .0022)], '#96725a')]))
    st = stripes('#e8604c', '#ffd56a', 230, 0)
    o.append(tranh(7, [([E(7,-.018,.020,.024,.027)], st), ([TU(7, [(-.028,-.004),(-.023,-.018)], .0015), TU(7, [(-.008,-.004),(-.013,-.018)], .0015)], '#96725a'), ([BX(7,-.018,-.022,.0070,.0055)], '#c49464'), ([BX(7,.030,-.026,.017,.014)], '#d8674c'), ([PO(7, [(.009,-.012),(.020,.004),(.040,.004),(.051,-.012)])], '#94526c'), ([BX(7,.030,-.031,.006,.009,d=.0058)], '#fffaf0'), ([E(7,0,-.044,.052,.006)], '#84b844')]))
    o.append(tranh(8, [([TU(8, [(x, .030+.006*math.sin(x*130)) for x in np.linspace(-.050,.050,15)], .0034), TU(8, [(x, .016+.006*math.sin(x*130)) for x in np.linspace(-.044,.044,13)], .0026)], '#5a9cb4'), ([E(8,-.004,-.014,.026,.017), PO(8, [(.016,-.014),(.038,.004),(.038,-.032)])], '#f2894c'), ([E(8,-.016,-.009,.0042,.0042,.0068)], '#3c3038'), ([TU(8, [(-.004,-.002),(-.001,-.014),(-.004,-.026)], .0022)], '#fffaf0'), ([E(8,-.040,-.004,.004,.004), E(8,-.044,.008,.003,.003)], '#8bcfec')]))
    hw = lambda y: .0125-.0045*(y+.026)/.048
    band = lambda i: [(-hw(-.026+.0096*i),-.026+.0096*i),(-hw(-.0164+.0096*i),-.0164+.0096*i),(hw(-.0164+.0096*i),-.0164+.0096*i),(hw(-.026+.0096*i),-.026+.0096*i)]
    o.append(tranh(9, [([PO(9, band(i), .0040) for i in (0,2,4)], '#e8604c'), ([PO(9, band(i), .0040) for i in (1,3)], '#fffaf0'), ([BX(9,0,.029,.008,.007)], '#ffeaa0'), ([PO(9, [(-.012,.036),(0,.048),(.012,.036)])], '#3c80a6'), ([E(9,0,-.034,.042,.012)], '#c49464'), ([E(9,.022,-.026,.012,.010)], '#84b844'), ([TU(9, [(x, -.046+.003*math.sin(x*150)) for x in np.linspace(-.050,.050,13)], .0030)], '#5a9cb4')]))
    o.append(tranh(10, [([BX(10,0,-.022+.0135*i,.034-.0085*i,.0066) for i in range(4)], lambda P_, n: mix('#d8a860', '#f6d896', ss(P_[:,1]-CELL[10][1], -.03, .03))), ([E(10,0,-.034,.044,.010)], '#84b844'), ([PO(10, [(x+.030, y+.030) for x, y in star(.012,.005)])], '#ffc84a'), ([TU(10, [(x, -.046+.003*math.sin(x*150)) for x in np.linspace(-.048,.048,13)], .0030)], '#5a9cb4')]))
    # 11: ô giữa, cả nhóm bạn chen nhau (mặt tròn nhiều màu, cười), chữ ký ngôi sao bút chì ở góc
    C = [(-.125,'#5aa05c'),(-.093,'#6a7fc4'),(-.062,'#b98a5c'),(-.031,'#f8d6bc'),(0,'#a2703e'),(.031,'#74c26a'),(.062,'#f2efe6'),(.093,'#e0b884'),(.125,'#8fb4d8')]
    fc = []; mt = []; ml = []
    for i, (x, c) in enumerate(C):
        y = -.022 + (.030 if i % 2 else 0); r = .0205 if i != 4 else .024
        fc.append(([ell((x, y, Z), r, r, .0045)], c)); mt += [ell((x+s*r*.36, y+.003, Z+.0040), .0024, .0032, .0022) for s in (-1,1)]; ml.append(tube([(x+dx*r*.42, y-.008+abs(dx)*.0035, Z+.0040) for dx in (-1,-.5,0,.5,1)], .0014))
    toc = [([ell((-.031, .020, Z+.0008), .0225, .0135, .0045)], '#5a4048'), ([ell((0-.018*s, .004, Z), .009, .010, .0045) for s in (-1,1)], '#a2703e'), ([PO(0, [(x+.118, y+.052) for x, y in star(.014,.006)]), PO(0, [(x-.118, y+.052) for x, y in star(.009,.004)])], '#ffc84a'), ([ell((0,-.052,Z-.001), .142, .016, .0040)], '#b8dc84')]
    o.append(sculpt('d11', fc+toc+[(mt, '#2f2836'), (ml, '#8a4a4a')], .0026, tris_max=2300, clay_amp=0, ao=.10, jitter=0, pivot=(0,0,Z)))
    return o
@P('longchim')
def f():   # chiếc lông chim nâu xám của Bác Cú, dài 0,27 m theo trục x, mặt phẳng lông quay về +z (đặt nằm: rot [-90,0,0]), gốc ở giữa
    Y = lambda x: .018*math.sin((x+.13)*9)
    def col(P_, n): return mix('#8d7a6c', '#e2d6c8', ss(np.abs(P_[:,1]-.018*np.sin((P_[:,0]+.13)*9)), .004, .034))
    xs = np.linspace(-.045, .118, 9); w = [.020,.029,.034,.036,.036,.033,.028,.021,.012]
    la = [ell((x-.006, Y(x)+t*w[i]*.52, 0), .023, w[i]*.62, .0048, (0,0,t*-24)) for i, x in enumerate(xs) for t in (-1,1)]
    soc = [cap((x-.004, Y(x)+t*.010, .0040), (x-.018, Y(x)+t*(w[i]*.98), .0038), .0030, .0018) for i, x in enumerate(xs[1:-1:2], 1) for t in (-1,1)]
    return sculpt('longchim', [(la, col), (soc, '#75635a'), ([tube([(x, Y(x), .0030) for x in np.linspace(-.135,.125,11)], .0046, .0022)], '#f6ecdc')], .0038, tris_max=1100, clay_amp=.0003)
@P('laban')
def f():   # la bàn của Ba, đường kính 0,17 m, mặt ngửa lên (+y); nút kim quay quanh y. Đầu đỏ chỉ -z (Bắc)
    vo = sculpt('vo', [([lathe([(0,0),(.072,0),(.085,.010),(.085,.026),(.078,.034),(.072,.030),(.070,.024),(0,.024)])], GOLD), ([cyl((0,.023,0),(0,.0262,0),.070)], '#fffaf0'), ([ring((0,.026,-.098),.016,.005,'y')], GOLD)], .0042, tris_max=1500, clay_amp=0)
    vach = [box((.056*math.sin(a), .0275, -.056*math.cos(a)), .0022, .0016, .007, .001, (0, -math.degrees(a), 0)) for a in np.arange(8)*math.pi/4]
    mu = sculpt('mat', [(vach, '#4a7c9c'), ([extr([(-.008,.0),(0,.012),(.008,0)], .0018, (0,.0275,-.034), (-90,0,0))], '#e8604c')], .0022, tris_max=700, clay_amp=0, ao=0)
    kim = sculpt('kim', [([extr([(-.010,0),(0,.050),(.010,0)], .0034, (0,.034,0), (-90,0,0))], '#e8503c'), ([extr([(-.010,0),(0,-.050),(.010,0)], .0034, (0,.034,0), (-90,0,0))], '#5c6d86'), ([ell((0,.036,0),.009,.006,.009)], '#f2b84c')], .0026, tris_max=520, clay_amp=0, ao=0, pivot=(0,.034,0))
    return [vo, mu, kim]
@P('thiavang')
def f():   # chiếc thìa vàng của Nếp, dài 0,30 m dọc trục y, gốc ở giữa cán
    b = [ell((0,.118,0), .036, .047, .012), tube([(0,.075,0),(0,.02,.004),(0,-.06,.002),(0,-.125,0)], .0085, .0105), ell((0,-.140,0), .017, .019, .010)]
    return sculpt('thiavang', [(b, metal('#efb938', '#fff6c4', '#c08030')), ([ell((0,.120,.0085), .026, .036, .006)], '#ffe48c'), ([ell((0,-.140,.0095), .0075, .0085, .004)], '#f29eb6')], .0048, tris_max=1100, clay_amp=0)
@P('densao')
def f():   # đèn sao: ngôi sao giấy vàng gấp nếp trên đế gỗ, cao 0,27 m. Nút: de, sao (glow được)
    s = star(.105, .046); c = (0, .160)
    ridge_ = [cap((0,.160,.030), (x*.98, y*.98+.160, .006), .0060, .0035) for x, y in s[::2]]
    sao = sculpt('sao', [([extr([(x, y+.160) for x, y in s], .017, (0,0,0)), ell((0,.160,0), .050, .050, .030)], lambda P_, n: mix('#ffc648', '#fff0a4', ss(n[:,2]*.5+n[:,1]*.6, -.3, .9))), (ridge_, '#fff4b8')], .0060, tris_max=1200, clay_amp=.0004, pivot=(0,.160,0))
    de = sculpt('de', [([lathe([(0,0),(.066,0),(.070,.012),(.052,.026),(.020,.034),(.013,.060),(0,.060)])], wood('#c49464','#96725a',70,1)), ([ring((0,.026,0), .050, .0055)], '#4a88a6')], .0055, tris_max=900)
    return [de, sao]
@P('matcu')
def f():   # hai con mắt tròn ngoài cửa sổ, to 0,30 m. Nút: mo (mở), nham (nhắm), dùng với ['call','chop','matcu',1]
    e = [([ell((s*.075,0,0), .062, .062, .020) for s in (-1,1)], '#ffe48c'), ([ell((s*.075,0,.012), .040, .042, .014) for s in (-1,1)], '#6a4a3a'), ([ell((s*.075-.012,.016,.023), .012, .013, .006) for s in (-1,1)], '#fffdf4')]
    k = [ring((s*.075,0,.004), .068, .0065, 'z') for s in (-1,1)] + [cap((-.012,.006,.006), (.012,.006,.006), .006)]
    return [sculpt('mo', e+[(k, '#8a6a4e')], .0052, tris_max=1500, clay_amp=0, ao=0), sculpt('nham', [([tube([(s*.075+dx, -.010-.012*(1-(dx/.045)**2), .004) for dx in np.linspace(-.045,.045,7)], .0075) for s in (-1,1)], '#ffe48c'), (k, '#8a6a4e')], .0052, tris_max=900, clay_amp=0, ao=0)]
@P('chimcu')
def f():   # bóng Bác Cú bay xa, đeo kính, sải cánh 0,62 m, bay về +x. Nút: than, canhT, canhP (vỗ: turn quanh x)
    NAU = lambda P_, n: mix('#8a7264', '#bca898', ss(n[:,1], -.3, .9))
    than = sculpt('than', [([ell((0,0,0), .115, .070, .075), ell((.105,.040,0), .066, .062, .066), ell((-.125,.000,0), .055, .018, .055)], NAU), ([ell((.090,.100,s*.036), .012, .030, .012, (s*20,0,20)) for s in (-1,1)], '#6e584c'), ([ell((.150,.048,s*.030), .012, .024, .024) for s in (-1,1)], '#fff4dc'), ([ell((.160,.048,s*.030), .006, .010, .010) for s in (-1,1)], '#3c3038'), ([ring((.166,.048,s*.033), .030, .0070, 'x') for s in (-1,1)], '#e0a040'), ([cap((.165,.026,0),(.186,.014,0), .010, .003)], '#f2a24c')], .0060, tris_max=1900)
    out = [than]
    for s, n in ((1,'canhT'), (-1,'canhP')): out.append(sculpt(n, [([ell((-.010-.030*i, .020, s*(.115+.055*i)), .080-.012*i, .012, .062, (0, s*14*i, 0)) for i in range(4)], lambda P_, n_: mix('#7a6458', '#cbb8a6', ss(np.abs(P_[:,2]), .32, .06)))], .0075, tris_max=460, pivot=(0,.020,s*.060)))
    return out
@P('khunglong')
def f():   # khủng long đồ chơi xanh, đuôi dài, dài 0,34 m, nhìn về +x
    X = lambda P_, n: mix('#4fae74', '#a6e08c', ss(n[:,1]*.7+n[:,2]*.3, -.4, .9))
    body = [ell((0,.092,0), .078, .062, .052), cap((.045,.115,0), (.092,.190,0), .036, .028), ell((.112,.205,0), .046, .033, .034), tube([(-.055,.085,0),(-.11,.060,0),(-.16,.050,.012),(-.205,.066,.024)], .032, .006)]
    legs = [cap((x,.060,s*.034), (x+.004,.014,s*.036), .021, .020) for x in (-.040,.038) for s in (-1,1)]
    gai = [ell((x, y, 0), .012, .017, .008, (0,0,r)) for x, y, r in ((.080,.238,-30),(.050,.196,30),(.022,.160,20),(-.012,.156,0),(-.046,.146,-10),(-.086,.108,-30),(-.126,.078,-20))]
    return sculpt('khunglong', [(body+legs, X), (gai, '#f2b84c'), ([ell((.020,.074,0), .050, .036, .046)], '#e6f2b8'), ([ell((.128,.216,s*.028), .008, .010, .006) for s in (-1,1)], '#2f2836'), ([ell((.148,.196,s*.012), .004, .003, .003) for s in (-1,1)], '#3a7c58')], .0062, tris_max=1900)
@P('haidang')
def f():   # hải đăng tí hon, cao 0,30 m. Nút: thap, den (xoay quanh y, glow được)
    thap = sculpt('thap', [([cyl((0,.018+.0432*i,0),(0,.018+.0432*(i+1),0),.047-.0042*i,.047-.0042*(i+1)) for i in (0,2)], '#e8604c'), ([cyl((0,.018+.0432*i,0),(0,.018+.0432*(i+1),0),.0455-.0042*i,.0455-.0042*(i+1)) for i in (1,3)], '#fffaf0'), ([ell((0,.012,0), .078, .018, .070), ell((.040,.022,.020), .026, .018, .022)], '#a9b4c0'), ([cyl((0,.188,0),(0,.198,0),.042)], '#3c80a6'), ([cap((0,.246,0),(0,.268,0),.036,.004), ball((0,.276,0),.008)], '#3c80a6'), ([cap((.028*math.cos(a),.198,.028*math.sin(a)),(.028*math.cos(a),.244,.028*math.sin(a)),.0036) for a in np.arange(4)*math.pi/2+.78], '#fffaf0'), ([box((0,.046,.043),.011,.018,.006,.004)], '#6a7898')], .0056, tris_max=1700)
    den = sculpt('den', [([ell((0,.222,0), .019, .021, .019)], '#ffeaa0'), ([cap((s*.014,.222,0),(s*.052,.222,0),.009,.017) for s in (-1,1)], '#fff4c8')], .0046, tris_max=460, clay_amp=0, ao=0, pivot=(0,.222,0))
    return [thap, den]
@P('xedau', size=520)
def f():   # xe đua của Đậu: dài 1,28 m, rộng 0,68, đầu xe về +z. Ghế trước: lai, ghế sau: sau (bảng GHE ở shared/xe.js). Nút: than, volang, b1…b4 (bánh, lăn quanh x)
    KEM = '#fffaf0'; SH = lambda P_, n: mix('#e0604e', '#f69a86', ss(n[:,1]*.8+n[:,2]*.25, -.2, .95)); TEAL = '#458a88'
    # thân dạng thuyền rỗng lòng: hông, mũi, đuôi; lòng xe trống để chân bạn nằm trong
    hong = [cap((s*.255,.215,-.40), (s*.255,.215,.24), .085, .085) for s in (-1,1)]
    mui = [ell((0,.205,.42), .245, .125, .230), ell((0,.180,.56), .160, .080, .090)]; duoi = [ell((0,.235,-.60), .275, .130, .115), box((0,.235,-.115), .200, .085, .020, .015)]
    san = [box((0,.105,-.10), .270, .030, .50, .02)]
    than = sculpt('than', [(hong+mui+duoi, SH), (san, '#5a6a80'), ([ell((0,.318,.40), .072, .018, .150)], KEM), ([ell((s*.155,.245,.585), .042, .042, .028) for s in (-1,1)], '#ffeaa0'), ([ring((s*.155,.245,.595), .044, .010, 'z') for s in (-1,1)], '#f2b84c'),
        ([cap((s*.175,.330,-.62), (s*.185,.440,-.66), .018) for s in (-1,1)] + [box((0,.460,-.67), .270, .014, .070, .012, (8,0,0))], TEAL), ([box((0,.300,-.205), .170, .100, .028, .024, (-8,0,0)), box((0,.300,-.575), .170, .110, .026, .024, (-8,0,0))], '#f2c46c'),
        ([tube([(-.17,.330,.235),(-.12,.415,.205),(0,.440,.195),(.12,.415,.205),(.17,.330,.235)], .013)], KEM), ([tube([(-.100,.176,.632),(0,.158,.650),(.100,.176,.632)], .009)], '#94526c')], .0125, tris_max=3400, clay_amp=.0010)
    sao5 = sculpt('sao5', [([extr([(x+s*.0, y+.232) for x, y in star(.060,.026)], .006, (s*.338, 0, -.06), (0, s*90, 0))for s in (1,-1)], '#ffc84a')], .0055, tris_max=420, clay_amp=0, ao=0)
    out = [than, sao5, sculpt('volang', [([ring((0,0,0), .064, .0105, 'z')], '#4c4658'), ([ell((0,0,0), .020, .020, .012), cap((-.055,0,0),(.055,0,0),.007)], KEM)], .0055, tris_max=520, clay_amp=0)]
    out[-1].data.transform(Matrix.Rotation(math.radians(-24), 4, 'X')); out[-1].location = Vector(B((0, .372, .235)))
    for i, (x, z) in enumerate([(-.315,.36),(.315,.36),(-.315,-.42),(.315,-.42)]):
        s = 1 if x > 0 else -1
        out.append(sculpt(f'b{i+1}', [([cyl((x-.050,.115,z),(x+.050,.115,z),.112), ring((x-.030,.115,z),.098,.020,'x'), ring((x+.030,.115,z),.098,.020,'x')], '#5a5266'), ([cyl((x-s*.01,.115,z),(x+s*.058,.115,z),.058)], '#fffaf0'), ([cyl((x,.115,z),(x+s*.066,.115,z),.022)] + [box((x+s*.058,.115+.040*math.sin(a),z+.040*math.cos(a)),.008,.010,.010,.004) for a in np.arange(5)*2*math.pi/5], '#f2b84c')], .0090, tris_max=620, clay_amp=0, pivot=(x,.115,z)))
    return out
P.run()
