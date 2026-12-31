# đồ vật chương 6: mũ của Ba, chậu, tất, gà mái, ổ trứng, trứng, rổ sáu ô, hộp sáu ô, cầu trượt bụng Dẻo có rốn, vỏ trứng to của Vua, quả trứng lạ, máy đếm hộp có cần, thùng rơm, vỏ trứng vỡ, thóc, cây chuối, ủng tí hon, ủng to, vết chân, lá bay, gà gió, cánh quạt
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch06/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886'
D0, D1 = '#26242c', '#4a4652'
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.015):      # khối nhẹ, cạnh sắc, không nặn lại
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
ROM = lambda P, n: mix('#d09a3c', '#ffe9a0', ss(nz3(P*np.array([1,.35,1]), 46, 3)+n[:,1]*.5, -.6, .9))
MAY_ = lambda P, n: mix('#b88454', '#f0cc94', ss(np.sin((P[:,0]+P[:,2])*150)*np.sin(P[:,1]*170), -.5, .6))
def mautrung(c0='#f6dcc0', c1='#fffaf0', cham=None):
    def f(P, n):
        c = mix(c0, c1, ss(n[:,1]*.6+n[:,2]*.5, -.8, .7)); return mix(c, cham, ss(nz3(P, 34, 5), .42, .52)*.55) if cham else c
    return f
TRU = mautrung('#e4b488', '#fde8cc')
ER, EH = .066, .086      # quả trứng: bán kính ngang, nửa chiều cao; gốc ở giữa quả
def qua(c=(0,0,0), rot=(0,0,0), k=1.0): return ell(c, ER*k, EH*k, ER*k, rot)
def vo(name, R, H, s0, s1, zig, n, col, trong='#fffdf4', day=.93, us=36):      # vỏ trứng hở: mặt ngoài và mặt trong; s từ -1 (đáy) tới 1 (đỉnh); zig răng cưa ở mép hở; gốc ở giữa quả
    def ham(k):
        def f(U, V_):
            t = np.abs(((U*n) % 1)*2-1)*2-1; a, b = s0+(zig*t if s0 > -1 else 0), s1+(zig*t if s1 < 1 else 0); s = np.clip(a+(b-a)*V_, -1, 1); r = R*k*np.sqrt(np.maximum(0, 1-s*s))*(1-.10*s); return np.stack([r*np.sin(U*2*np.pi), H*k*s, r*np.cos(U*2*np.pi)], 1)
        return f
    vs = np.linspace(0, 1, 11); A = grid(name, ham(1), us, vs, col, jitter=.01, flip=True); B_ = grid(name+'t', ham(day), us, vs, trong, jitter=.01, flip=False); return fuse(name, [A, B_])
O6 = [(-.165,.085),(0,.085),(.165,.085),(-.165,-.085),(0,-.085),(.165,-.085)]      # sáu ô: x, z

@P('mu')
def f():      # mũ rơm của Ba; gốc giữa vành
    return nhe('mu', [([lathe([(0,.10),(.09,.095),(.115,.07),(.120,.0),(.235,-.018),(.245,-.012),(.240,-.004),(.128,.012),(.120,.075),(.092,.104),(0,.110)], n=30)], lambda P, n: mix('#d8a850', '#ffe9ac', ss(np.sin(np.hypot(P[:,0],P[:,2])*260+P[:,1]*200)*.5+n[:,1]*.5, -.6, .7))), (ring((0,.018,0), .121, .012, n=26), '#e8604c')], .8)
@P('chau')
def f(): return nhe('chau', [(lathe([(0,0),(.12,0),(.175,.10),(.195,.105),(.195,.118),(.168,.112),(.115,.014),(0,.014)], n=28), hai('#8cc8e0', '#3c80a6')), ([ell((s*.20,.095,0), .022,.014,.045) for s in (-1,1)], '#3c80a6')], .8)
@P('tat')
def f():      # chiếc tất sọc
    return nhe('tat', [([cap((0,.12,0), (0,.0,0), .042,.044), cap((0,-.02,.0), (.10,-.045,0), .045,.040)], lambda P, n: np.where((np.sin(P[:,1]*105) > 0)[:,None], hexrgb('#f0826c'), hexrgb('#fff4dc'))), (ring((0,.125,0), .040, .013, n=16), '#458a88'), (ell((.125,-.047,0), .025,.036,.038), '#458a88')], .6)
@P('gamai')
def f():      # gà mái trắng kem, đứng nhìn về +x; gốc giữa hai chân, cao .42
    LONG = lambda P, n: mix(mix('#e8c8a4', '#fffaf0', ss(n[:,1]*.6+n[:,2]*.3, -.7, .5)), '#f0d4b0', ss(np.sin(P[:,0]*70-P[:,1]*50)*np.sin(P[:,2]*80+P[:,1]*60), .3, .8)*.6)
    than = nhe('than', [([ell((0,.185,0), .125,.105,.100), ell((-.05,.19,0), .11,.09,.085), ell((.075,.235,0), .065,.085,.062)]+[cap((-.10,.21,z), (-.205,.305+.02*k,z*1.5), .040,.020) for k, z in enumerate((-.035,0,.035))], LONG), ([ell((-.205,.315,z*1.5), .026,.030,.016) for z in (-.035,0,.035)], '#e8a47c')], .5)
    dau = nhe('dau', [([ell((.095,.335,0), .056,.056,.052)], LONG), ([ell((.075+.030*k,.398+.012*(k == 1),0), .020,.026,.014) for k in range(3)]+[ell((.142,.292,z), .012,.022,.010) for z in (-.012,.012)], '#ec5048'), ([cap((.140,.332,0), (.180,.322,0), .020,.004)], '#f6a83c'), ([ell((.122,.352,s*.040), .0135,.0155,.010) for s in (-1,1)], '#332a34'), ([ell((.128,.358,s*.0475), .0045) for s in (-1,1)], '#ffffff'), ([ell((.110,.328,s*.047), .013,.009,.006) for s in (-1,1)], '#f6b0a8')], .5, pivot=(.075,.28,0))
    canh = [nhe('canhA' if s > 0 else 'canhB', [([ell((-.02,.20,s*.102), .080,.052,.020,(0,0,14)), ell((-.075,.19,s*.104), .050,.034,.016,(0,0,20))], lambda P, n: mix('#e0b48c', '#fff0dc', ss(n[:,1]+np.sin(P[:,0]*110)*.35, -.6, .8)))], .5, pivot=(.035,.235,s*.09)) for s in (1,-1)]
    chan = [nhe('chanA' if s > 0 else 'chanB', [([cap((0,.10,s*.042), (0,.012,s*.042), .0105,.009)]+[cap((0,.010,s*.042), (.052*math.cos(a),.008,s*.042+.052*math.sin(a)), .009,.006) for a in (-.55,0,.55,3.14)], '#f2a03c')], .5, pivot=(0,.10,s*.042)) for s in (1,-1)]
    return [than, dau]+canh+chan
@P('oga')
def f():      # ổ rơm trên mái: 'o' ổ, 'trung' các quả trứng lấp ló; gốc giữa đáy
    r = np.random.default_rng(8)
    o = nhe('o', [([ring((0,.055,0), .30, .072, n=22), ell((0,.03,0), .30,.045,.30)], ROM), ([cap((math.sin(a)*.30,.07+.03*math.sin(k),math.cos(a)*.30), (math.sin(a+.22)*r.uniform(.36,.44),r.uniform(.02,.16),math.cos(a+.22)*r.uniform(.36,.44)), .008,.004) for k, a in enumerate(np.linspace(0,6.28,19)[:-1])], '#ecc25c')], .45)
    t = nhe('trung', [([qua((.155*math.sin(a),.125,.155*math.cos(a)), (30*math.cos(a),0,-30*math.sin(a))) for a in np.linspace(0,6.283,7)[:-1]]+[qua((.02,.20,.02), (12,0,60))], TRU)], .5); return [o, t]
@P('trung')
def f(): return nhe('trung', [([qua()], TRU)], .62)
@P('ro')
def f():      # rổ mây chữ nhật sáu ô, lót rơm; gốc giữa đáy, miệng cao .155
    W_, D_ = .272, .192; v = lambda y, k=0: [([box((0,y,s*(D_+k)), W_+k,.026,.013,.010), ] + [box((s*(W_+k),y,0), .013,.026,D_+k,.010)]) for s in (-1,1)]
    return [nhe('ro', [(box((0,.012,0), W_,.012,D_,.006), '#c49464'), (v(.040), MAY_), (v(.088,.006), MAY_), (v(.136,.012), MAY_), ([box((0,.128,0), W_,.010,.007,.003)]+[box((s*.0825,.128,0), .007,.010,D_,.003) for s in (-1,1)], '#a87848'), ([ell((x,.038,z), .078,.022,.078) for x, z in O6], ROM), ([ring((s*.292,.150,0), .062, .013, axis='x', n=12, a0=0, a1=180) for s in (-1,1)], '#a87848'), ([ell((x,.170,D_+.012), .016) for x in (-.18,-.06,.06,.18)]*0+[cap((-W_-.012,.162,s*(D_+.012)), (W_+.012,.162,s*(D_+.012)), .013) for s in (-1,1)]+[cap((s*(W_+.012),.162,-D_-.012), (s*(W_+.012),.162,D_+.012), .013) for s in (-1,1)], '#d8a868')], .5), nhe('sau', [([qua((x,.128,z), (0,40*k,0)) for k, (x, z) in enumerate(O6)], TRU)], .5)]
@P('hop')
def f():      # hộp giấy sáu ô (hai ngang, ba dọc): 'hop'; gốc giữa đáy
    X, Z = .160, .250; O = [(sx*.077,(k-1)*.158) for k in range(3) for sx in (-1,1)]
    return nhe('hop', [(box((0,.030,0), X,.030,Z,.012), hai('#a8dcd8', '#5aa4a8')), ([lathe([(.040,.056),(.066,.062),(.070,.074),(.060,.074),(.045,.062),(0,.060)], (x,0,z), n=18) for x, z in O], hai('#d8f2ea', '#74b8b8')), ([cap((x,.062,z), (x,.090,z), .016,.010) for x in (0,) for z in (-.079,.079)], '#8cc8c4'), (box((0,.036,Z+.003), .075,.018,.003,.002), KEM), (box((0,.036,Z+.006), .012,.012,.002,.001), '#f0826c')], .7)
# ── cầu trượt: ngực và bụng Dẻo duỗi dài. Trục dài theo -y (cổ ở gốc), mặt trước +z, có máng trượt và cái rốn
def cz_(v): return .055+.060*np.exp(-((v-.62)/.17)**2)+.018*np.exp(-((v-.20)/.10)**2)      # đỉnh mặt trước, dùng y hệt trong chapter-script.js
@P('bungdeo')
def f():
    L = 1.15; VW = [0,.05,.14,.24,.38,.50,.62,.74,.86,.95,1.0]; WW = [.034,.060,.128,.150,.128,.158,.186,.166,.124,.086,.050]
    def ham(U, V_):
        a = U*2*np.pi; w = np.interp(V_, VW, WW); x = w*np.sin(a); c = np.cos(a); h = cz_(V_); bien = np.minimum(1, V_/.06)*np.minimum(1, (1-V_)/.05+.35)
        z = np.where(c > 0, h*np.abs(c)**.55, -.060*np.abs(c)**.7)*bien; mang = np.exp(-(x/.060)**2)*(c > 0); z = z-.026*mang*ss(V_, .08, .2)*ss(1-V_, .04, .2)
        d = np.hypot(x, (V_-.62)*L); z = z-np.where(c > 0, .075*np.exp(-(d/.070)**4)-.018*np.exp(-((d-.092)/.022)**2), 0); return np.stack([x, -L*V_, z], 1)
    us = np.concatenate([np.linspace(-.25,.25,31), np.linspace(.25,.75,12)[1:-1]]); us = np.sort(us % 1); vs = np.unique(np.concatenate([np.linspace(0,.5,15), np.linspace(.5,.74,24), np.linspace(.74,1,9)]))
    def mau(P, n):
        x, y, z = P.T; d = np.hypot(x, y+.62*L); c = mix(D0, D1, ss(n[:,2]*.7+n[:,1]*.4, -.1, 1)); c = mix(c, '#686270', np.exp(-(x/.055)**2)*(z > 0)*.65); return mix(c, '#4c4858', ss(-d, -.088, -.050)*(z > 0))      # lòng rốn xám than mềm, không đỏ
    than = grid('bungdeo', ham, us, vs, mau, jitter=.006, flip=False)
    def mat(x, y):      # độ cao mặt trước ở (x, y)
        v = -y/L; w = np.interp(v, VW, WW); c = max(0, 1-(x/w)**2)**.5; d = math.hypot(x, y+.62*L); return cz_(v)*c**.55-.026*math.exp(-(x/.060)**2)-.075*math.exp(-(d/.070)**4)+.018*math.exp(-((d-.092)/.022)**2)
    diem = lambda r, a, cao, dx=0: (dx+r*math.cos(a), -.62*L+r*math.sin(a), mat(dx+r*math.cos(a), -.62*L+r*math.sin(a))+cao)
    ron = nhe('ron', [(tube([diem(.090, k*2*math.pi/26, .001) for k in range(27)], .0115), '#8e889c'), (tube([diem(.005+.029*k/20, k/20*2*math.pi*1.5, .010, .046) for k in range(21)], .0066, .0052), '#8e889c')], .35)
    chan = nhe('ch', [([cap((q*.042,-1.05,.0), (q*.062,-1.66,-.005), .036,.028) for q in (-1,1)], hai(D1, D0)), ([ell((q*.070,-1.70,.045), .058,.062,.098,(-18,0,0)) for q in (-1,1)], hai('#ffa04c', '#f07a28')), ([ell((q*.070,-1.752,.040), .062,.016,.102,(-18,0,0)) for q in (-1,1)], '#fff0d8')], .6)
    return fuse('bungdeo', [than, ron, chan])
@P('votrung')
def f():      # vỏ trứng to Vua chui vào: 'duoi' nửa dưới, 'tren' nửa trên; gốc ở giữa quả, cao .50
    c = mautrung('#f0c8a0', '#fff2dc'); return [vo('duoi', .178, .250, -.86, -.02, .10, 9, c), vo('tren', .178, .250, -.02, 1, .10, 9, c)]
@P('trla')
def f():      # quả trứng lạ: 'vo', hai sợi tóc xoăn 'toc', hai chân tím 'chanA','chanB'; gốc ở đáy quả, cao .34
    c = mautrung('#e6dcf4', '#fffaff', '#c8b4ec'); T_ = '#7c4cb8'
    v = nhe('vo', [([ell((0,.165,0), .124,.165,.120), ell((0,.140,0), .130,.138,.126)], c)], .8)
    def soi(s): return [(0,0,0),(s*.012,.045,0),(s*.030,.080,0),(s*.060,.100,.004),(s*.084,.084,.008),(s*.080,.058,.010),(s*.058,.056,.012),(s*.054,.072,.012)]
    toc = nhe('toc', [([tube([(p[0]+s*.012,.318+p[1],p[2]) for p in curve(soi(s), 2)], .0115, .0085) for s in (-1,1)], hai('#a06cd8', T_))], .5, pivot=(0,.318,0))
    ch = [nhe('chanA' if s > 0 else 'chanB', [([cap((s*.052,.035,0), (s*.052,-.070,0), .025,.023), ell((s*.052,-.082,.018), .032,.024,.046)], hai('#cbb9ee', '#9478c8')), ([ell((s*.052+x,-.090,.056), .010,.010,.008) for x in (-.016,0,.016)], '#f4ecff')], .6, pivot=(s*.052,.040,0)) for s in (1,-1)]
    return [v, toc]+ch
@P('may')
def f():      # máy chọn số hộp: tủ gỗ nhỏ, mặt số 1..6 theo chiều kim đồng hồ, 'can' cần gạt chỉ vào số; gốc giữa đáy, tâm mặt số cao .66
    Y_ = .66; R_ = .215; g = [chu(f's{k}', str(k), .105, .006, (R_*math.sin(math.radians(60*k)), Y_+R_*math.cos(math.radians(60*k))-.034, .128), '#e8604c' if k % 2 else '#3c80a6') for k in range(1, 7)]
    th = nhe('khung', [(box((0,.16,0), .17,.16,.11,.02), hai('#e2b886', '#b8855a')), (box((0,.33,0), .20,.018,.135,.01), KEM), (cyl((0,Y_,-.09), (0,Y_,.09), .335, n=44), hai('#5aa4b8', '#3c80a6')), (cyl((0,Y_,.09), (0,Y_,.120), .300, n=44), KEM), (cyl((0,Y_,.120), (0,Y_,.124), .115, n=30), '#d2ecdf'), ([ell((s*.12,.165,.112), .020) for s in (-1,1)], VANG), (box((0,.165,.112), .075,.045,.006,.004), '#5a4a5c'), ([ell((s*.24,Y_+.33,0), .045) for s in (-1,1)], SAN)], .8)
    can = nhe('can', [(cyl((0,Y_,.122), (0,Y_,.170), .052, n=22), VANG), (cap((0,Y_,.158), (0,Y_+.175,.158), .020,.015), '#e8604c'), (extr([(-.040,0),(.040,0),(0,.055)], .020, (0,Y_+.170,.158)), '#e8604c'), (cap((0,Y_-.02,.158), (0,Y_-.11,.158), .020,.016), '#e8604c'), (ell((0,Y_-.125,.160), .036), KEM)], .8, pivot=(0,Y_,0))
    return [fuse('than', [th]+g), can]
@P('thung')
def f():      # thùng gỗ thấp đầy rơm; gốc giữa đáy
    return nhe('thung', [([box((0,.10,s*.27), .43,.085,.016,.006) for s in (-1,1)]+[box((s*.43,.10,0), .016,.085,.27,.006) for s in (-1,1)]+[box((0,.02,0), .42,.018,.26,.004)], hai('#ecc896', '#b8855a')), ([box((s*.40,.11,z*.29), .030,.115,.012,.004) for s in (-1,1) for z in (-1,1)], '#a87848'), ([ell((x,.105,z), .19,.055,.15) for x in (-.23,.02,.24) for z in (-.11,.11)], ROM), ([cap((-.36+.09*k,.15,.17-.04*(k % 3)), (-.42+.10*k,.20-.03*(k % 2),.25), .006,.003) for k in range(9)], '#f0cc6c')], .5)
@P('vovo')
def f():      # vỏ trứng vừa nở: 'chop' cái mũ vỏ trên đầu gà con, 'day' nửa vỏ còn trong hộp
    return [vo('chop', ER*1.12, EH*1.1, .10, 1, .16, 6, TRU, us=24), vo('day', ER*1.08, EH*1.08, -.92, .02, .16, 6, TRU, us=24)]
@P('vorong')
def f():      # vỏ trứng lạ rỗng ngoài hiên: nửa dưới đứng, nửa trên nằm nghiêng, một sợi tóc xoăn vắt ở mép
    c = mautrung('#e6dcf4', '#fffaff', '#c8b4ec'); a = vo('a', .130, .165, -.90, .02, .11, 8, c); b = vo('b', .130, .165, .02, 1, .11, 8, c); Q = V(b); R = rotm((0,0,-108)); K_ = K(Q) @ R.T+np.array([.255,-.045,.04]); setV(b, KB(K_)); b.data.update()
    s = [(0,0,0),(.012,.055,0),(.034,.095,0),(.070,.118,.004),(.100,.098,.008),(.094,.066,.010),(.066,.064,.012),(.062,.084,.012)]
    t = nhe('soi', [(tube([(p[0]-.03,-.005+p[1],p[2]+.05) for p in curve(s, 3)], .0125, .0085), hai('#a06cd8', '#7c4cb8'))], .5, pivot=(-.03,0,.05)); return [fuse('vo', [a, b]), t]
@P('thoc')
def f():      # năm hạt thóc nằm tụm mà vẫn đếm được; gốc giữa, sát đất
    return nhe('thoc', [([ell((x,.013,z), .026,.014,.015,(0,r,0)) for x, z, r in ((-.058,.006,20),(.0,.030,-30),(.058,.004,10),(-.028,-.034,-20),(.034,-.036,40))], hai('#ffd048', '#b8701c'))], .6)
@P('tuithoc')
def f():      # túi vải đựng thóc Ba ôm
    return nhe('tuithoc', [([ell((0,.10,0), .105,.10,.085), ell((0,.19,0), .070,.030,.060)], hai('#fbeccc', '#d8b888')), (ring((0,.178,0), .068, .010, n=18), '#e8604c'), ([ell((.06*math.sin(k*2.1)*(k > 0),.205+.012*(k % 2),.045*math.cos(k*2.1)*(k > 0)), .024,.014,.014,(0,k*50,0)) for k in range(7)], '#ffd46c')], .5)
# ── cây chuối: thân 'than', tán 'la' lắc được. Sáu tàu lá, đường gân dùng y hệt trong chapter-script.js để treo ủng
TL = [(-88, 1.18), (-52, 1.02), (-18, .92), (18, .92), (52, 1.02), (88, 1.18)]; CY_ = 1.36
def gan(i, t): a, L = TL[i]; a = math.radians(a); d = L*t; return np.array([math.sin(a)*d, CY_+.62*math.sin(t*2.05)-.46*t*t, math.cos(a)*d*.62])
@P('chuoi')
def f():
    than = nhe('than', [([cap((0,-.05,0), (0,CY_+.05,0), .125,.085)]+[cap((.05*math.sin(a),.0,.05*math.cos(a)), (.045*math.sin(a),CY_*.8,.045*math.cos(a)), .090,.055) for a in (0,2.1,4.2)], lambda P, n: mix(mix('#7c9c4c', '#c8d880', ss(n[:,2]*.6+n[:,0]*-.3, -.6, .8)), '#b88a5c', ss(np.sin(P[:,1]*21+P[:,0]*9), .7, .95)*.6))], .6)
    obs = []
    def la(name, g, w0, rach=True):
        ts = np.linspace(0, 1, 15); V_, F_, C_ = [], [], []
        for k, t in enumerate(ts):
            p = g(t); q = g(min(1, t+.02))-g(max(0, t-.02)); s = np.cross([0,1,0], q); s /= np.linalg.norm(s)+1e-9; w = w0*np.sin(np.pi*min(1, .07+t*.93))**.62; h = (.72 if rach and k % 4 == 3 else 1)*w; V_ += [p-s*h+[0,-.34*h,0], p-s*h*.5+[0,.02,0], p+[0,.012,0], p+s*h*.5+[0,.02,0], p+s*h+[0,-.34*h,0]]; C_ += [0,1,2,1,0]
        for k in range(14):
            for j in range(4): a = k*5+j; F_.append((a, a+1, a+6, a+5))
        n_ = len(V_); me = bpy.data.meshes.new(name); me.from_pydata([B(tuple(v)) for v in V_+V_], [], F_+[tuple(x+n_ for x in f[::-1]) for f in F_]); me.update(); ob = link(bpy.data.objects.new(name, me)); cc = np.array(C_+C_); x_ = np.repeat(np.arange(15), 5); x_ = np.concatenate([x_, x_])
        paint(ob, lambda P, n: mix(mix('#4a9c4c', '#a4dc58', np.clip(ss(cc, 0, 1.5)*.6+.35*(x_ % 2), 0, 1)), '#e4f4a0', (cc == 2)*.85), ao=0, jitter=.02); shade_smooth(ob); vmat(ob, name); return ob
    for i in range(6): obs.append(la(f'l{i}', lambda t, i=i: gan(i, t), .23))
    for i, (a, L) in enumerate(((150, .85), (-150, .85), (180, .7), (-20, .5), (28, .5))): obs.append(la(f'k{i}', lambda t, a=a, L=L, i=i: np.array([math.sin(math.radians(a))*L*t*(.8 if i < 3 else .55), CY_+(1.0 if i < 3 else 1.25)*math.sin(t*1.7)*.78-.2*t*t, math.cos(math.radians(a))*L*t*.5]), .19))
    q = nhe('buong', [([cap((.05,CY_+.10,.10), (.16,CY_-.16,.22), .020)], '#8cb050'), ([ell((.16+.065*math.sin(a),CY_-.14-.085*r,.22+.065*math.cos(a)), .024,.060,.024,(-28*math.cos(a),0,28*math.sin(a))) for r in range(3) for a in np.linspace(0,6.283,7)[:-1]], hai('#ffe27a', '#d8b03c')), (ell((.16,CY_-.44,.22), .040,.065,.040), '#a8507c'), (cap((.16,CY_-.16,.22), (.16,CY_-.40,.22), .016), '#8cb050')], .5)
    return [than, fuse('la', obs+[q], (0,CY_,0))]
MAUU = [('#f0826c','#c8503c'), ('#ffd052','#e09c2c'), ('#6cb4dc','#3c80a6'), ('#a4d468','#64a044')]
def chiec(x=0, y=0, z=0, k=1.0): return ([cap((x,y+.066*k,z-.010*k), (x,y+.028*k,z-.010*k), .0215*k,.0215*k), ell((x,y+.022*k,z+.012*k), .0245*k,.022*k,.040*k)], [cyl((x,y+.076*k,z-.010*k), (x,y+.088*k,z-.010*k), .0255*k, n=14), ell((x,y+.006*k,z+.010*k), .0265*k,.008*k,.044*k)])
for iu, (a, b) in enumerate(MAUU):
    @P(f'ung{iu+1}')
    def f(a=a, b=b): A_, B_ = chiec(k=1.85); return nhe('ung', [(A_, hai(a, b)), (B_, KEM)], .5)      # một chiếc ủng tí hon; gốc ở đế
    @P(f'bo{iu+1}')
    def f(a=a, b=b):      # ba chiếc bên trái 'uL', ba chiếc bên phải 'uR' cho kiến (đo theo mẫu kien.glb, gốc của kiến)
        O = []
        for s, n in ((1,'uL'), (-1,'uR')):
            q = [chiec(s*.077, -.003, z, .80) for z in (-.052,.003,.058)]; O.append(nhe(n, [([p[0] for p in q], hai(a, b)), ([p[1] for p in q], KEM)], .42, pivot=(s*.018,.06,0)))
        return O
@P('ungto')
def f():      # đôi ủng to của Ba, 'A' và 'B'; gốc giữa hai gót
    O = []
    for s, n in ((1,'A'), (-1,'B')): O.append(nhe(n, [([cap((s*.095,.30,-.02), (s*.095,.075,-.02), .076,.074), ell((s*.095,.055,.045), .078,.055,.125)], hai('#ffd052', '#e09c2c')), ([cyl((s*.095,.345,-.02), (s*.095,.375,-.02), .088, n=22), ell((s*.095,.014,.040), .085,.018,.135)], KEM), (cyl((s*.095,.374,-.02), (s*.095,.378,-.02), .070, n=20), '#5a4a5c')], .7, pivot=(s*.095,0,0)))
    return O
@P('vetchan')
def f():      # một vết chân bé xíu ba ngón in trên bùn; gốc giữa, mũi chân về +z
    return nhe('vetchan', [([ell((0,.004,0), .040,.006,.050)]+[ell((x,.004,.058-abs(x)*.25), .013,.006,.014) for x in (-.028,0,.028)], '#7c5c48')], .5)
@P('labay')
def f():      # chiếc lá vàng bay theo gió
    return nhe('labay', [(extr([(0,-.085),(.035,-.045),(.046,.0),(.030,.05),(0,.09),(-.030,.05),(-.046,.0),(-.035,-.045)], .008), lambda P, n: mix('#e88c4c', '#ffd46c', ss(P[:,1]+nz3(P,20)*.02, -.06, .07))), (cap((0,-.12,0), (0,.07,.004), .005,.003), '#b8683c')], .5)
@P('gagio')
def f():      # gà gió trên nóc chuồng: 'cot' đứng yên, 'xoay' con gà và mũi tên quay theo gió (mũi về +x)
    ga = [(-.17,.05),(-.21,.16),(-.13,.13),(-.04,.09),(.03,.12),(.05,.21),(.10,.23),(.13,.18),(.17,.165),(.13,.145),(.12,.06),(.05,-.01),(-.08,-.01)]
    return [nhe('cot', [(cap((0,0,0), (0,.34,0), .014), '#5c6d86'), (ell((0,.34,0), .026), VANG)], .5), nhe('xoay', [(extr([(x*1.15,y*1.15+.37) for x, y in ga], .024), hai('#4a88a6', '#2f6484')), (extr([(.06,.485),(.10,.545),(.135,.54),(.13,.50),(.17,.56),(.10,.62),(.055,.58)], .026, (0,.06,0)), '#e8604c'), (cap((-.26,.355,0), (.26,.355,0), .010), '#5c6d86'), (extr([(.24,.31),(.24,.40),(.33,.355)], .02), VANG)], .6, pivot=(0,.355,0))]
@P('canhquat')
def f():      # bốn cánh cối xay gió, quay quanh z; gốc ở trục
    q, v = [], []
    for k in range(4):
        a = k*math.pi/2+.3; c, s = math.cos(a), math.sin(a); r = lambda x, y: (x*c-y*s, x*s+y*c); q.append(cap((0,0,.02), (*r(0,1.02),.02), .026,.018)); v.append(extr([r(.03,.24),r(.25,.30),r(.25,.98),r(.03,1.0)], .014, (0,0,.01))); q += [cap((*r(.03,y),.03), (*r(.25,y+.01),.03), .009) for y in (.42,.60,.80)]
    return nhe('canhquat', [(v, KEM), (q, '#c49464'), (ell((0,0,.05), .085,.085,.06), '#e8604c')], .4)
@P('nhammat')
def f():      # mi mắt nhắm của gà con: hai miếng lông vàng và nét cong; gắn vào khớp đầu, gốc giữa hai mắt
    return nhe('nhammat', [([ell((s*.028,0,0), .0155,.0165,.006) for s in (-1,1)], '#ffd45c'), ([tube([(s*.028+x,-.002-.007*(1-(x/.011)**2),.0065) for x in (-.011,-.006,0,.006,.011)], .0022) for s in (-1,1)], '#4a3038')], .5)
# ═════ trang t6: nhà ong sáu cạnh. Cây cong, que sáp, bó que, phòng ong, phòng ong chúa, ong thợ, ong chúa, va li, chăn, Dẻo gập thành hình sáu cạnh
RC = .150      # tâm que tới tâm phòng, dùng y hệt trong chapter-script.js
LG = lambda i, R=RC, z=0: (R*math.cos(math.radians(90-60*i)), R*math.sin(math.radians(90-60*i)), z)      # đỉnh thứ i, từ đỉnh trên cùng, theo chiều kim đồng hồ
SAP = lambda P, n: mix(mix('#e8a83c', '#ffe08c', ss(n[:,2]*.7+n[:,1]*.4, -.4, .9)), '#fff0b8', ss(nz3(P, 60, 9), .3, .6)*.5)
def thanh(a, b, d=.062, t=.0112):      # một que sáp dẹt nối a với b, dày theo z
    a, b = np.array(a, float), np.array(b, float); m = (a+b)/2; v = b-a; L = np.linalg.norm(v); return box(tuple(m), L/2-.001, t, d, .007, (0, 0, math.degrees(math.atan2(v[1], v[0]))))
@P('que')
def f(): return nhe('que', [(thanh((0,0,0), (RC,0,0)), SAP)], .7, pivot=(0,0,0))      # que nằm dọc +x, gốc ở đầu que
@P('bo6')
def f():      # bó sáu que buộc dải xanh; gốc giữa bó, que nằm ngang theo x
    return nhe('bo6', [([box((0,y,z), RC*.62, .013, .013, .006) for y, z in ((-.026,-.028),(-.026,0),(-.026,.028),(0,-.014),(0,.014),(.026,0))], SAP), (ring((0,-.004,0), .046, .008, axis='x', n=10), '#4a88a6'), ([ell((.0,.050,s*.016), .008,.012,.016,(s*30,0,0)) for s in (-1,1)], '#4a88a6')], .36)
def phong_(ten, lung, them=()):
    o = nhe(ten, [([thanh(LG(i), LG(i+1)) for i in range(6)], SAP), (extr([LG(i, RC-.004)[:2] for i in range(6)][::-1], .012, (0,0,-.050)), lung)], .7); return fuse(ten, [o, nhe('h', list(them), .3)]) if them else o
@P('pong')
def f(): return phong_('pong', lambda P, n: mix('#ffb84a', '#fff0a8', ss(-np.hypot(P[:,0],P[:,1]), -.13, -.01)))
def bonho(x, y, z, c, r=.017): return [([ell((x+r*1.05*math.cos(a), y+r*1.05*math.sin(a), z), r*.72, r*.72, .007) for a in np.linspace(0,6.283,6)[:-1]], c), (ell((x,y,z+.006), r*.55, r*.55, .008), '#ffd45c')]
@P('pongchua')
def f():      # phòng ong chúa: hoa ở các góc, rèm hồng nhỏ, vương miện bé dưới đáy phòng
    h = []
    for i, c in ((1,'#f29eb6'),(2,'#fff6ea'),(3,'#f29eb6'),(4,'#fff6ea'),(5,'#f29eb6')): h += bonho(*LG(i, RC+.004)[:2], .068, c, .021)
    rem = [([ell((s*(.060+.022*k), .066-.020*k-.012*(k == 0), .030), .020, .046-.010*k, .010, (0,0,s*14)) for s in (-1,1) for k in range(2)], '#f6b4c6')]
    return phong_('pong', lambda P, n: mix('#ffb0a0', '#fff2b0', ss(-np.hypot(P[:,0],P[:,1]), -.13, -.01)), h+rem)
@P('khuon')
def f():      # nét chấm sáu cạnh cho ngón tay đi theo, mũi tên ở cạnh đầu
    D_ = [ell(tuple(np.array(LG(i))+(np.array(LG(i+1))-np.array(LG(i)))*t), .0085, .0085, .004) for i in range(6) for t in (.17,.5,.83)]; a, b = np.array(LG(0, RC+.030)), np.array(LG(1, RC+.030)); m, u = a+(b-a)*.44, (b-a)/np.linalg.norm(b-a); v = np.array([-u[1],u[0],0])
    return nhe('khuon', [(D_, '#fffdf0'), (extr([tuple((m+u*.034)[:2]), tuple((m+v*.022-u*.010)[:2]), tuple((m-v*.022-u*.010)[:2])][::-1], .008), '#f0826c'), (cap(tuple(m-u*.040), tuple(m-u*.008), .007), '#f0826c')], .3)
def ong_(chua=False):      # ong tròn, đứng, mặt về +z, gốc ở giữa thân; không có ngòi. Nút: than, canh, nham (mi nhắm phủ lên mắt)
    k = 1.22 if chua else 1.0; V0, V1, N0 = ('#f8b43c','#ffe486','#8a5a3c')
    def mau(P, n):
        y = P[:,1]/k; c = mix(V0, V1, ss(n[:,1]*.5+n[:,2]*.6, -.7, .8)); s = ((y < -.012) & (y > -.030)) | ((y < -.045) & (y > -.061)); return np.where(s[:,None], hexrgb(N0), c)
    than = [(lathe(curve([(0,-.074),(.034,-.069),(.058,-.045),(.066,-.012),(.062,.022),(.045,.052),(.020,.066),(0,.069)], 4), (0,0,0), n=20), mau), ([cap((s*.018,.060,.004), (s*.034,.098,.012), .0042,.0034) for s in (-1,1)]+[ell((s*.036,.102,.013), .0085) for s in (-1,1)], N0), ([ell((s*.038,.004,.049), .0105,.0070,.006,(0,s*32,0)) for s in (-1,1)], '#f6a4a0'), (tube([(x,.006-.006*(1-(x/.010)**2),.0665) for x in (-.010,-.005,0,.005,.010)], .0021), '#7a4438'), ([ell((s*.022,-.076,.012), .013,.008,.017) for s in (-1,1)], N0), ([ell((s*.062,-.014,.018), .009,.015,.010,(0,0,s*-28)) for s in (-1,1)], V1)]
    if chua: than += [(ring((0,.0,0), .0665, .010, n=20, a0=0), '#f29eb6'), ([ell((0,-.008,.074), .013,.011,.008)], '#e8607c'), (cyl((0,.060,0), (0,.074,0), .024,.026, n=16), VANG), ([cap((.023*math.sin(a),.072,.023*math.cos(a)), (.027*math.sin(a),.090,.027*math.cos(a)), .0065,.002) for a in np.linspace(0,6.283,6)[:-1]], VANG), (ell((0,.070,.026), .005), '#e8604c')]
    def sc(o):
        if k != 1.0: setV(o, V(o)*k)
        return o
    m = [([ell((s*.0225,.026,.0525), .0118,.0142,.0085,(0,s*22,0)) for s in (-1,1)], '#3a2c34'), ([ell((s*.0225+.0035,.0315,.0605), .0042,.0048,.003) for s in (-1,1)], '#ffffff')]
    if chua: m += [([cap((s*.032,.033,.052), (s*(.041+.003*j),.040-.007*j,.050), .0020,.0012) for s in (-1,1) for j in range(3)], '#3a2c34')]
    T_ = sc(fuse('than', [nhe('a', than[:1], .7), nhe('b', than[1:], .34), nhe('c', m, .42)])); C_ = sc(nhe('canh', [([ell((s*.074,.030,-.030), .044,.027,.006,(0,s*18,s*26)) for s in (-1,1)]+[ell((s*.064,-.002,-.032), .028,.018,.005,(0,s*18,s*-8)) for s in (-1,1)], lambda P, n: mix('#bfe4f0', '#ffffff', ss(P[:,1], -.02, .05)))], .4, pivot=(0,.01,-.03)))
    H_ = sc(nhe('nham', [([ell((s*.0225,.027,.0535), .0145,.0168,.0100,(0,s*22,0)) for s in (-1,1)], '#fbd468'), ([tube([(s*.0225+x,.024-.006*(1-(x/.011)**2),.0650-.0020*s*x/.011) for x in (-.011,-.0055,0,.0055,.011)], .0026) for s in (-1,1)], '#3a2c34')], .3)); return [T_, C_, H_]
@P('ong')
def f(): return ong_()
@P('ongchua')
def f(): return ong_(True)
@P('vali')
def f():      # va li tí hon của ong chúa; gốc giữa quai
    return nhe('vali', [(box((0,-.062,0), .050,.034,.020,.008), hai('#f0a084', '#c8644c')), ([box((s*.026,-.062,0), .006,.0355,.0215,.003) for s in (-1,1)], '#fff0d0'), (tube([(-.018,-.028,0),(-.016,-.010,0),(.016,-.010,0),(.018,-.028,0)], .0046), '#8a5a3c'), (ell((0,-.040,.021), .006), VANG)], .5)
@P('chan')
def f():      # chăn chắp vải của ong, phủ cong lên bụng tròn; gốc giữa chăn
    def ham(U, V_): x, y = (U-.5)*.215, (V_-.5)*.120; return np.stack([x, y+.006*np.sin(U*14), .030-2.1*x*x-2.0*y*y+.004*np.sin(U*19)], 1)
    C6 = ['#8cc8c4','#fff2dc','#f29eb6','#ffd46c','#9cc8e8']; col = lambda P, n: np.array([hexrgb(C6[(int((x+.12)/.043)+2*int((y+.07)/.040)) % 5]) for x, y in P[:,:2]]); us, vs = np.linspace(0,1,21), np.linspace(0,1,13)
    a = grid('a', ham, us, vs, col, jitter=.01, flip=False, wrap=False); b = grid('b', lambda U, V_: ham(U, V_)-np.array([0,0,.004]), us, vs, '#fff2dc', jitter=.01, flip=True, wrap=False); return fuse('chan', [a, b])
def deo6_(ten, bk, cong, chan2=0):      # sáu cạnh bằng tay chân Dẻo: tay trên, tay dưới, cẳng chân; bk nhân bán kính từng đỉnh, cong độ võng từng cạnh. Gốc giữa hình
    R6 = .270; Vt = [np.array(LG(i, R6*bk[i])) for i in range(6)]
    def canh6(i, t):
        a, b = Vt[i], Vt[(i+1) % 6]; u = b-a; return a+u*t+np.array([-u[1],u[0],0])/np.linalg.norm(u)*cong[i]*math.sin(math.pi*t)
    tay = [tube([tuple(canh6(i, t)) for t in np.linspace(0, 1, 6 if cong[i] else 2)], .040) for i in range(6)]
    vien = np.array([canh6(i, t) for i in range(6) for t in (0,.2,.4,.6,.8)]+[Vt[0]]); tam = vien[:-1].mean(0); kv = np.linspace(0, 1, len(vien))
    def ham(U, V_):      # bụng phồng nhẹ căng giữa sáu cạnh
        x, y = np.interp(U, kv, vien[:,0]), np.interp(U, kv, vien[:,1]); return np.stack([tam[0]+(x-tam[0])*V_, tam[1]+(y-tam[1])*V_, .024*(1-V_**2)-.016], 1)
    BUNG = lambda P, n: mix('#4a4656', '#8a8298', ss(-np.hypot(P[:,0]-tam[0], P[:,1]-tam[1]), -.21, -.03))
    bung_ = grid('bung', ham, kv, np.linspace(.001, 1, 8), BUNG, jitter=.01, flip=False, wrap=False); lung_ = grid('lung', lambda U, V_: ham(U, V_)*np.array([1,1,0])+np.array([0,0,-.03]), kv, np.linspace(.001, 1, 3), D1, jitter=.01, flip=True, wrap=False)
    soc = [(tam[0]+(.010+.034*k/18)*math.cos(k/18*9.6), tam[1]+(.010+.034*k/18)*math.sin(k/18*9.6), .011) for k in range(19)]
    g = Vt[3]; na = lambda s: 35 if chan2 and s > 0 else 0
    Q = [(tay, hai('#565262', D0)), (tube(soc, .0070,.0050), '#c4bcd2'), ([ell(tuple(Vt[i]), .050,.050,.047) for i in (1,5)], hai('#5e5a6a', D0)), ([ell((g[0]+s*.072, g[1]-.055+(chan2 if s > 0 else 0), .042), .064,.015,.084,(0,s*24,na(s))) for s in (-1,1)], '#fff0d8')]
    P_ = [([ell(tuple(Vt[i]+np.array([0,.006,.012])), .056,.050,.050) for i in (2,4)]+[ell(tuple(Vt[i]+np.array([-.030*(1 if i == 2 else -1),.030-.024*j,.048])), .024,.013,.014) for i in (2,4) for j in range(3)], '#fffaf4'), ([ell((g[0]+s*.070, g[1]-.020+(chan2 if s > 0 else 0), .040), .062,.046,.080,(0,s*24,na(s))) for s in (-1,1)], hai('#ffa04c', '#f07a28'))]
    return fuse(ten, [nhe('a', Q, .4), nhe('b', P_, .5), bung_, lung_])
@P('deo6')
def f(): return [deo6_('thang', (1,1,1,1,1,1), (0,)*6), deo6_('meo', (1,.78,1.26,.92,1.10,1.30), (.05,-.03,.07,.02,-.05,.06), .07)]
@P('caycong')
def f():      # cây già cong mình sau bão, chìa một cành ngang; mẩu tổ cũ rách còn dính; gốc ở chân cây
    r = np.random.default_rng(17); T1 = curve([(0,-.06,0),(-.05,.45,-.02),(.02,.95,-.03),(.02,1.38,-.02),(.22,1.70,.0),(.62,1.80,.04),(1.10,1.79,.05),(1.62,1.86,.04)], 4); n_ = len(T1)-1
    VO = lambda P, n: mix(mix('#a87850', '#e4bc8c', ss(n[:,2]*.6+n[:,1]*.4-n[:,0]*.2, -.6, .9)), '#8a5c44', ss(np.sin(P[:,1]*34+np.sin(P[:,0]*21)*2)*np.sin(P[:,0]*30+P[:,2]*40), .35, .9)*.5)
    LA = lambda P, n: mix('#4a9c5c', '#b8dc68', ss(n[:,1]*.7+n[:,2]*.4+nz3(P, 9, 4)*.3, -.6, .9)); than = [cap(tuple(T1[i]), tuple(T1[i+1]), .140-.098*(i/n_)**.75, .140-.098*((i+1)/n_)**.75) for i in range(n_)]+[cap((0,.10,0), (.17*math.cos(a),-.04,.14*math.sin(a)), .075,.045) for a in (.3,1.6,2.9,4.6)]+[cap((.02,1.36,-.02), (-.26,1.78,-.06), .060,.030), cap((.62,1.80,.04), (.74,2.02,.0), .032,.016), cap((1.40,1.83,.04), (1.50,2.00,.02), .024,.012)]
    la = [ell((x,y,z), a, a*.72, a*.74) for x, y, z, a in ((-.34,1.90,-.06,.24),(-.12,2.06,-.10,.22),(-.50,1.74,-.04,.16),(.78,2.10,-.02,.17),(.98,2.05,-.06,.12),(1.54,2.06,.0,.15),(1.72,1.95,.03,.12))]
    sap = [ell((x,1.735-.0*k,.045), .045,.030,.040) for k, x in enumerate((.47,.76,1.04,1.33))]+[cap((x,1.74,.045), (x+.01,1.715-.03*(k % 2),.045), .022,.010) for k, x in enumerate((.47,.76,1.04,1.33))]
    return nhe('caycong', [(than, VO), (la, LA), (sap, SAP), ([ell((.12*math.cos(a),.015,.13*math.sin(a)), .10,.035,.07) for a in (.6,2.2,3.9,5.4)], '#94c45c')], .5)
P.run()
