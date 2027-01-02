# đồ vật chương 10: các bạn biển Cam-bri. Mọi con vật: đầu quay về +z, gốc ở giữa bụng hoặc mặt đất
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
P = Props('/home/user/book/ch10/src/_raw/props')
DEN = '#43324f'; BLUE = lambda P, n: mix('#2f6ea8', '#8cc8ec', ss(n[:,1]+n[:,2]*.3, -.4, 1.0)); BRASS = lambda P, n: mix('#d08a34', '#ffe08c', ss(n[:,1]+n[:,2]*.3, -.4, .9))
def m3(a, b, c): return lambda P, n: mix(mix(a, b, ss(n[:,1]+n[:,2]*.2, -.7, .35)), c, ss(n[:,1]*.9+n[:,2]*.35, .55, 1.1))
def tam(name, V_, F_, col, pivot=None):      # lưới mỏng tự vẽ
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def mat_(c, r, d=(0,.25,1)):      # một con mắt tròn có đốm sáng, nhìn về d
    d = np.array(d, float); d /= np.linalg.norm(d); c = np.array(c, float); q = c+d*r*.30; u = np.array([-.34,.42,0])*r
    return [(ball(tuple(c), r), '#fffaf0'), (ball(tuple(c+d*r*.46), r*.74), DEN), (ball(tuple(c+d*r*.93+u*.85), r*.25), '#ffffff')]
# ───── bọ ba thuỳ: dải giữa vàng cam, hai dải bên san hô
NS = 9; ZS = [.100-.041*i for i in range(NS)]; WS = [.232-.0014*i*i for i in range(NS)]
GIUA = m3('#d9793a', '#ffbf58', '#fff0b8'); BEN = m3('#b8485c', '#f48a78', '#ffd4bc')
def truc():      # dải giữa: chóp đầu, chín đốt, chóp đuôi
    return [ell((0,.088,.190), .074,.056,.092)]+[ell((0,.090,.150-.0*k), .080,.040,.022) for k in (0,)]+[ell((0,.088,z), .070*(1-.045*i),.046*(1-.03*i),.0265) for i, z in enumerate(ZS)]+[ell((0,.072,-.268-.030*k), .042-.008*k,.030-.004*k,.022) for k in range(3)]
def ben(s):      # dải bên: má đầu, chín sườn, mép đuôi
    L = [ell((s*.120,.048,.172), .112,.046,.104), cap((s*.208,.034,.150), (s*.246,.022,-.050), .024,.007)]
    for i, (z, w) in enumerate(zip(ZS, WS)): L += [cap((s*.074,.078,z), (s*w*.66,.064,z-.006), .0250,.0235), cap((s*w*.66,.064,z-.006), (s*w,.018,z-.034), .0235,.010)]
    return L+[ell((s*.066,.048,-.290), .052,.020,.046), cap((s*.045,.060,-.270), (s*.125,.026,-.300), .026,.012), cap((s*.040,.056,-.300), (s*.088,.024,-.342), .024,.012), cap((s*.020,.050,-.320), (s*.036,.022,-.370), .022,.012)]
def gomat(): return [([ell((s*.128,.092,.178), .042,.030,.046) for s in (-1,1)], BEN)]
def matbo(ss_=(-1,1)): return [x for s in ss_ for x in mat_((s*.134,.120,.188), .034, (s*.30,.62,1))]
@P('bo')
def f():      # nút: than, ca, cb (hai nhóm chân đi so le), rau1, rau2. Dài 0,66 m
    than = sculpt('than', [(ell((0,.040,.185), .215,.034,.112), BEN), (ell((0,.045,-.03), .17,.030,.24), '#8a4468'), (ell((0,.040,-.30), .10,.022,.07), '#b8485c'), (truc(), GIUA), (ben(-1)+ben(1), BEN)]+gomat()+[(tube([(.034*math.cos(t), .050+.014*math.sin(t), .300-.016*abs(math.cos(t))) for t in np.radians(np.linspace(205,335,7))], .0052), DEN)], .0074, tris_max=3600, clay_amp=.0004)
    def chan_(ten, lech):
        L = [cap((s*.10,.040,z), (s*(w+.030),.034,z+.012), .013,.011) for s in (-1,1) for i, (z, w) in enumerate(zip(ZS, WS)) if (i+(s > 0)) % 2 == lech and i < 8]+[cap((s*(w+.030),.034,z+.012), (s*(w+.062),.004,z+.022), .011,.006) for s in (-1,1) for i, (z, w) in enumerate(zip(ZS, WS)) if (i+(s > 0)) % 2 == lech and i < 8]
        return sculpt(ten, [(L, m3('#9c4a78', '#e08aa8', '#ffd0d8'))], .0068, tris_max=620, clay_amp=0, pivot=(0,.04,0))
    rau = lambda s, k: sculpt(f'rau{k}', [(tube([(s*(.052+.16*t**1.4), .040+.085*math.sin(t*2.2), .262+.22*t) for t in np.linspace(0,1,9)], .0105,.0040), '#ffc48c')], .0060, tris_max=220, clay_amp=0, pivot=(s*.052,.040,.262))
    return [than, sculpt('mat', matbo(), .0042, tris_max=800, clay_amp=0), chan_('ca', 0), chan_('cb', 1), rau(-1,1), rau(1,2)]
K = 1.52      # cỡ của bộ ghép so với con bọ
def dung(ob):      # dựng đứng: lưng quay ra máy quay, đầu lên trên
    ob.data.transform(Matrix(((-K,0,0,0), (0,0,-K,0), (0,-K,0,0), (0,0,0,1)))); ob.data.update(); return ob
@P('daig')
def f(): return dung(sculpt('dai', [(truc(), GIUA)], .0070, tris_max=1100, clay_amp=.0004))
def dai(s): return [dung(sculpt('dai', [(ben(s)+[gomat()[0][0][0 if s < 0 else 1]], BEN)], .0072, tris_max=1500, clay_amp=.0004)), dung(sculpt('mat', matbo((s,)), .0042, tris_max=420, clay_amp=0))]
@P('dait')
def f(): return dai(1)      # dựng đứng thì bên phải con bọ thành bên trái hình
@P('daip')
def f(): return dai(-1)
@P('khuon')
def f():      # bảng ghép của Lịch Nhỏ: khung lam, mặt kem, hình bóng bọ ba thuỳ chừa ba dải nhạt màu; gốc ở mặt đất, tâm hình ở cao .74
    Y = .74; q = lambda u, v: (-K*u, Y+K*v)
    hang = [(.288,.045), (.272,.115), (.240,.172), (.200,.206), (.150,.226), (.090,.236), (.020,.244), (-.050,.250)]+[(ZS[i]-.030, WS[i]+.014) for i in range(4, NS)]+[(-.300,.150), (-.345,.105), (-.385,.045)]; V_ = []
    for v, w in hang:
        g = .080 if v > -.24 else .055; V_ += [(K*u, Y+K*v, .046) for u in (-w, -max(min(g, w*.55), 0)-.004, -min(g, w*.55), 0, min(g, w*.55), min(g, w*.55)+.004, w)]
    mat = tam('mat', V_, [(7*j+i+1, 7*j+i, 7*j+7+i, 7*j+8+i) for j in range(len(hang)-1) for i in range(6)], lambda P, n: mix('#f6c4b4', '#ffdc8c', np.array([1. if k % 7 in (2,3,4) else 0. for k in range(len(P))]) if len(P) == len(V_) else ss(.118-np.abs(P[:,0]), -.006, .006)))
    return [sculpt('khung', [(box((0,Y+.01,0), .53,.69,.030,.03), BLUE), (box((0,Y+.01,.018), .475,.635,.020,.018), '#fff8e6'), ([cap((s*.53,Y-.66,0), (s*.53,Y+.68,0), .034) for s in (-1,1)]+[cap((-.53,Y+t,0), (.53,Y+t,0), .034) for t in (-.66,.68)], BLUE), ([ell((s*.53,Y+t,.026), .046,.046,.026) for s in (-1,1) for t in (-.66,.68)], BRASS), ([cap((s*.36,.16,-.02), (s*.44,.02,-.30), .030,.026) for s in (-1,1)], BRASS), ([ell((s*.40,.03,.04), .12,.035,.12) for s in (-1,1)], BRASS)], .0125, tris_max=2600, clay_amp=0), mat]
# ───── Ô-pa-bi-ni-a: thân mười hai đốt thành sáu khúc, vây hai bên, đuôi xoè, năm mắt có cuống, vòi năm khúc và kẹp
TH = m3('#c83c78', '#ff86b0', '#ffe0e8'); VA = lambda P, n: mix(mix('#ee8a48', '#ffc46c', ss(np.abs(n[:,1])+nz3(P, 9)*.3, .1, .9)), '#fff2c4', ss(np.abs(P[:,0]), .20, .32))
ZK = [.30-.155*k for k in range(6)]; RK = [.140,.148,.140,.124,.104,.080]
@P('opa')
def f():
    L = []
    for k, (z, r) in enumerate(zip(ZK, RK)):
        r2 = (RK+[.056])[k+1]; rm = (r+r2)/2
        L.append(sculpt(f'k{k+1}', [([ell((0,0,z-.035), r,r*.74,.058), ell((0,0,z-.112), rm,rm*.74,.058)], TH), ([ell((0,-.030,z-.075), r*.72,r*.56,.085)], '#ffd0dc')], .0105, tris_max=340, clay_amp=.0006, pivot=(0,0,z-.075)))
        for s, t in ((-1,'t'), (1,'p')):
            w = .175-.014*k; L.append(sculpt(f'v{t}{k+1}', [([ell((s*(r*.72+w*.62),-.022,z-.040), w*.70,.0165,.068, (0,s*16,s*-10)), ell((s*(rm*.72+w*.62),-.026,z-.116), w*.68,.0165,.066, (0,s*18,s*-10))], VA)], .0080, tris_max=270, clay_amp=0, pivot=(s*r*.70,-.010,z-.075)))
    L.append(sculpt('duoi', [(cap((0,0,-.62), (0,.012,-.74), .056,.030), TH)]+[([ell((s*(.045+.045*j),.060+.040*(2-j),-.735-.018*j), .020,.088,.040, (-38,0,-s*(18+22*j))) for s in (-1,1) for j in range(3)], VA)], .0085, tris_max=620, clay_amp=0, pivot=(0,0,-.63)))
    CU = [(-.088,.150,.430), (-.150,.205,.345), (0,.262,.350), (.150,.205,.345), (.088,.150,.430)]      # năm mắt, đếm từ trái sang phải theo hình nhìn từ trước
    L.append(sculpt('dau', [([ell((0,.005,.375), .150,.118,.125), ell((0,-.030,.43), .105,.075,.075)], TH), ([cap((x*.55,.070,z-.03), (x,y-.018,z), .026,.020) for x, y, z in CU], '#ff9cc0'), ([ell((s*.098,-.012,.468), .028,.020,.014) for s in (-1,1)], '#ff8a94'), (tube([(.040*math.cos(t), -.012+.022*math.sin(t), .505-.012*abs(math.cos(t))) for t in np.radians(np.linspace(205,335,7))], .0058), DEN)], .0086, tris_max=1500, clay_amp=.0004))
    for i, (x, y, z) in enumerate(CU):
        L.append(sculpt(f'mat{i+1}', mat_((x,y+.022,z+.006), .0455, (x*1.4,.18,1)), .0052, tris_max=300, clay_amp=0, pivot=(x,y+.022,z+.006)))
        c = (x,y+.022,z+.010); L.append(sculpt(f'mi{i+1}', [(ball(c, .0550), m3('#c84c84', '#ff96bc', '#ffe0e8')), (tube([(c[0]+.036*math.cos(t), c[1]-.004+.018*math.sin(t), c[2]+.0455-.012*abs(math.cos(t))) for t in np.radians(np.linspace(200,340,7))], .0052), DEN)], .0060, tris_max=240, clay_amp=0, pivot=c))
    for k in range(5):      # vòi: năm khúc có vân vòng, mỗi khúc dài .115, nghỉ thì thẳng ra trước
        z = .49+.115*k; r = .038-.0036*k; L.append(sculpt(f'voi{k+1}', [(cap((0,-.055,z), (0,-.055,z+.115), r,r-.003), m3('#d04c80', '#ff9cbc', '#ffe6ec')), ([ring((0,-.055,z+.02+.034*j), r*.98, .0072, axis='z', n=14) for j in range(3)], '#ffcfe2')], .0070, tris_max=270, clay_amp=0, pivot=(0,-.055,z)))
    z = .49+.115*5
    for j, s in ((1,1), (2,-1)): L.append(sculpt(f'kep{j}', [([cap((0,-.055,z-.01), (0,-.055+s*.034,z+.040), .024,.020), cap((0,-.055+s*.034,z+.040), (0,-.055+s*.010,z+.092), .020,.006)], m3('#ee8a48', '#ffc46c', '#fff2c4')), ([cap((0,-.055+s*.022,z+.045+.016*i), (0,-.055+s*.006,z+.050+.016*i), .0055,.002) for i in range(3)], '#fff4e0')], .0058, tris_max=240, clay_amp=0, pivot=(0,-.055,z)))
    return L
@P('moi')
def f():      # mẩu thức ăn mềm nhỏ xíu trên cát
    return sculpt('moi', [([ball((0,.030,0), .032), ball((.030,.024,.012), .022), ball((-.026,.022,.016), .020)], m3('#4c9c6c', '#a4dc84', '#f0ffc8'))], .0052, tris_max=320, clay_amp=.0004)
# ───── sứa: dù trong veo, lòng hồng, rua và tua
@P('sua')
def f():      # gốc ở tâm mép dù. Nút glassyDu, long, rua, tua1..3
    n = 30; PR = [(.0,.300), (.10,.290), (.19,.255), (.26,.195), (.305,.115), (.322,.035), (.300,-.030)]; V_ = [(0,.300,0)]+[(r*(1+.018*math.cos(8*a)*(j/6)**2)*math.cos(a), y, r*(1+.018*math.cos(8*a)*(j/6)**2)*math.sin(a)) for j, (r, y) in enumerate(PR) if j for a in np.arange(n)*2*math.pi/n]
    F_ = [(0, 1+(i+1) % n, 1+i) for i in range(n)]+[(1+j*n+i, 1+j*n+(i+1) % n, 1+(j+1)*n+(i+1) % n, 1+(j+1)*n+i) for j in range(len(PR)-2) for i in range(n)]
    du = tam('glassyDu', V_, F_, lambda P, k: mix(mix('#f2589c', '#ff9cc8', ss(P[:,1], -.02, .22)), '#ffffff', ss(np.cos(8*np.arctan2(P[:,2],P[:,0])), .80, 1.0)*ss(-P[:,1], -.26, -.05)*.9))
    long_ = sculpt('long', [([ring((math.cos(a)*.088,.135,math.sin(a)*.088), .052, .019, axis='y', n=14, a0=math.degrees(-a)-130, a1=math.degrees(-a)+130) if 0 else ell((math.cos(a)*.085,.140,math.sin(a)*.085), .060,.032,.060) for a in np.arange(4)*math.pi/2+.4], m3('#e0568c', '#ff94b8', '#ffdce8')), (ell((0,.10,0), .055,.070,.055), '#ffb8d0')], .0090, tris_max=700, clay_amp=0)
    rua = sculpt('rua', [(ring((0,-.028,0), .300, .0125, axis='y', n=36), '#fff0f8'), ([ball((math.cos(a)*.300,-.038,math.sin(a)*.300), .022) for a in np.arange(16)*2*math.pi/16], m3('#e878a8', '#ffb4d0', '#fff0f6'))], .0080, tris_max=1300, clay_amp=0)
    out = [du, long_, rua]
    for g in range(3): out.append(sculpt(f'tua{g+1}', [([c for a in (np.arange(5)+g/3)*2*math.pi/5 for c in tube([((.285-.05*t)*math.cos(a)+.030*math.sin(t*7+a*3)*t, -.04-.52*t*(1-.12*math.cos(a*2)), (.285-.05*t)*math.sin(a)+.030*math.cos(t*6+a*2)*t) for t in np.linspace(0,1,9)], .0095,.0042)], '#ff9cc4')]+([([c for a in np.arange(4)*math.pi/2+.4 for c in tube([(.045*math.cos(a)*(1+t), .07-.42*t, .045*math.sin(a)*(1+t)+.022*math.sin(t*9+a)) for t in np.linspace(0,1,8)], .026,.010)], m3('#f07cac', '#ffb8d4', '#fff0f8'))] if g == 0 else []), .0078, tris_max=1100 if g == 0 else 620, clay_amp=0, pivot=(0,-.03,0)))
    return out
# ───── các bạn nhỏ khác
@P('pika')
def f():      # Pi-kai-a: thân lá dẹt uốn lượn, hai râu ngắn; thân dẹt đứng. Nút than, duoi
    C = lambda P, n: mix(mix('#2f98a0', '#7ce0cc', ss(np.sin(P[:,2]*75+np.abs(P[:,1])*26), -.3, .5)), '#e8fff0', ss(np.abs(P[:,1]), .040, .068)*.8)
    return [sculpt('than', [([ell((0,0,-.02), .026,.066,.15), ell((0,.004,.12), .024,.040,.060)], C), ([cap((s*.012,.016,.165), (s*.034,.036,.205), .0075,.004) for s in (-1,1)], '#fff0c0'), ([ball((s*.022,.014,.142), .0115) for s in (-1,1)], DEN)], .0062, tris_max=900, clay_amp=.0003), sculpt('duoi', [([ell((0,0,-.20), .019,.056,.10), ell((0,0,-.29), .012,.034,.06)], C)], .0062, tris_max=500, clay_amp=0, pivot=(0,0,-.13))]
@P('wiwa')
def f():      # Ui-oa-xi-a: mai tròn phủ vảy lá xếp lớp, hai hàng gai cong
    L = [(ell((0,.07,0), .155,.100,.215), m3('#2c7c94', '#58b4b8', '#c8f4dc'))]; V1 = []; V2 = []
    for j, (ph, m) in enumerate(((12,14), (34,12), (56,8))):
        for i in range(m): a = 2*math.pi*(i+.5*(j % 2))/m; p = math.radians(ph); c = (.158*math.cos(p)*math.cos(a), .062+.108*math.sin(p), .218*math.cos(p)*math.sin(a)); (V1 if (i+j) % 2 else V2).append(ell(c, .042,.018,.050, (math.degrees(-math.sin(a))*(1-ph/90)*-.9 if 0 else 0, math.degrees(-a)+90, 0)))
    L += [(V1, m3('#3c8cb0', '#7ccce0', '#e8ffff')), (V2, m3('#d89a44', '#ffd480', '#fffbe0')), ([c for s in (-1,1) for z, h in ((.12,.15), (.05,.20), (-.03,.22), (-.11,.17)) for c in tube([(s*(.075+.10*t**1.2), .135+h*t, z-.05*t*t) for t in np.linspace(0,1,5)], .0125,.0045)], m3('#c86c8c', '#ffb0b0', '#fff0e0')), ([ball((s*.045,.055,.212), .016) for s in (-1,1)], DEN), ([ball((s*.045-.005,.062,.225), .0055) for s in (-1,1)], '#ffffff')]
    return sculpt('wiwa', L, .0088, tris_max=2400, clay_amp=.0004)
@P('hal')
def f():      # Ha-lu-xi-ghê-ni-a: thân ống mảnh, bảy đôi gai trên lưng, bảy đôi chân mềm. Nút than, ca, cb
    Y = lambda t: .215+.014*math.sin(t*6); Z = lambda t: .30-.60*t; TS = np.linspace(.20,.90,7); C = m3('#c07c3c', '#ffc878', '#fff6d0')
    than = sculpt('than', [(tube([(0, Y(t)+(.05*(1-t/.18) if t < .18 else 0), Z(t)) for t in np.linspace(0,1,18)], .036,.026), C), (ell((0,.272,.315), .046,.042,.058), C), ([c for t in TS for s in (-1,1) for c in tube([(s*(.016+.085*q), Y(t)+.02+.175*q, Z(t)-.03*q*q) for q in np.linspace(0,1,4)], .0135,.0035)], m3('#7c5cb8', '#b49cf0', '#f4ecff')), ([ball((s*.034,.286,.345), .013) for s in (-1,1)], DEN), ([ball((s*.036-.003,.291,.356), .0048) for s in (-1,1)], '#ffffff')], .0075, tris_max=2200, clay_amp=.0003)
    ch = lambda ten, k: sculpt(ten, [([c for i, t in enumerate(TS) for s in (-1,1) if (i+(s > 0)) % 2 == k for c in tube([(s*(.014+.05*math.sin(q*2.4)), Y(t)-.01-(Y(t)-.016)*q, Z(t)+.018*math.sin(q*3)) for q in np.linspace(0,1,5)], .0125,.0085)], C)], .0070, tris_max=760, clay_amp=0, pivot=(0,.21,0))
    return [than, ch('ca', 0), ch('cb', 1)]
# ───── hải miên của trò kéo nước, mẩu thức ăn li ti
@P('mien')
def f():      # cụm ba ống hải miên to; nút o1..o3 (gốc ở chân từng ống), thành ống có nhiều lỗ nhỏ
    out = []
    for k, (x, z, r, h, c) in enumerate(((0,0,.175,1.02,('#d8803c','#ffc458','#fff0b0')), (.36,.06,.135,.72,('#b8488c','#f48cc0','#ffdcf0')), (-.33,.08,.14,.80,('#2c8ca0','#6cd0cc','#dcfff0')))):
        lo = [(ell((x+math.cos(a)*rr*.99, y, z+math.sin(a)*rr*.99), .017,.017,.017), c[0]) for i in range(34) for a, y in ((i*2.4, .10*h+h*.80*i/34),) for rr in (np.interp(y/h, (0,.35,.8,1), (r*.66,r*.86,r,r*1.10)),)]
        out.append(sculpt(f'o{k+1}', [(lathe(curve([(0,0), (r*.72,0), (r*.70,h*.10), (r*.86,h*.40), (r,h*.80), (r*1.12,h*.97), (r*1.08,h), (r*.86,h*.985), (r*.74,h*.80), (r*.60,h*.55), (0,h*.50)], 3), c=(x,0,z), n=32), (lambda c, h, x, z, r: lambda P, n: mix(mix(mix(c[0], c[1], ss(P[:,1], -.1, h*.55)), c[2], ss(P[:,1], h*.75, h*1.0)), c[0], ss(r*.80-np.hypot(P[:,0]-x,P[:,2]-z), 0, .03)*ss(P[:,1], h*.5, h*.7)*.85))(c, h, x, z, r)), ([q[0] for q in lo], c[0])], .0140, tris_max=1900, clay_amp=.0008, pivot=(x,0,z)))
    return out
@P('hat')
def f(): return sculpt('hat', [([ball((0,0,0), .026), ball((.020,.012,.006), .016)], m3('#58a860', '#c0e878', '#fffcd0'))], .0045, tris_max=220, clay_amp=0)
@P('phien')
def f():      # phiến đá có dấu hoá thạch Ô-pa-bi-ni-a nhìn từ trên: thân đốt, vây, vòi, năm chấm mắt. Gốc ở chân phiến
    DA_ = lambda P, n: mix(mix('#b08c78', '#ecd2ac', ss(n[:,1]*.6+n[:,2]*.4+nz3(P, 5)*.4, -.5, .6)), '#fff0d0', ss(nz3(P, 3.2, 4)+n[:,2]*.3, .3, .8)*.8); IN = m3('#4a2836', '#6c3434', '#8c4c38'); y = .36; z = .070; xs = [.22-.062*i for i in range(10)]
    H = [(ell((.02,y,.02), .50,.345,.060), DA_), ([ell((-.30,.16,.0), .18,.15,.055), ell((.34,.17,.0), .17,.16,.055)], DA_), ([ell((.02,.03,0), .40,.05,.15)], DA_)]
    DAU = [([ell((x,y,z), .029,.074-.0042*i,.022) for i, x in enumerate(xs)]+[ell((.268,y,z), .052,.072,.024)], IN), ([ell((x-.020,y+s*(.118-.005*i),z-.004), .020,.052-.002*i,.016, (0,0,s*18)) for i, x in enumerate(xs) for s in (-1,1)], m3('#6c3c40', '#985848', '#b87850')), ([ell((-.385,y+s*.045,z-.010), .046,.022,.014, (0,0,-s*32)) for s in (-1,1)], IN), (tube([(.31+.13*t, y-.10*math.sin(t*2.6), z+.006) for t in np.linspace(0,1,9)], .0155,.0105), IN)]
    return [sculpt('da', H, .0120, tris_max=1100, clay_amp=.0014), sculpt('dau', DAU+[([ell((.268+a,y+b,z+.024), .0165,.0165,.010) for a, b in ((.030,-.040), (.000,-.058), (.004,0), (.000,.058), (.030,.040))], '#ffe060')], .0066, tris_max=2400, clay_amp=.0005)]
@P('luoi')
def f():      # lưới nắng lung linh trên nền cát. Nút glassyGon
    r = np.random.default_rng(16); V_, F_ = [], []; sx, sz = .66, .50; J = {}
    def q(i, j):
        if (i,j) not in J: J[i,j] = (i*sx*.5+r.uniform(-.14,.14), j*sz+(.18 if (i+j) % 2 else -.18)*.9+r.uniform(-.10,.10))
        return J[i,j]
    def canh(a, b):
        (x0,z0), (x1,z1) = a, b; L = math.hypot(x1-x0, z1-z0); nx, nz = -(z1-z0)/L, (x1-x0)/L; c = r.uniform(-.07,.07); w = r.uniform(.009,.022); k0 = len(V_)
        for t in np.linspace(0,1,6): m = math.sin(math.pi*t); x, z = x0+(x1-x0)*t+nx*c*m, z0+(z1-z0)*t+nz*c*m; ww = w*(1.5-.95*m); V_.extend([(x+nx*ww,0,z+nz*ww), (x-nx*ww,0,z-nz*ww)])
        for i in range(5): F_.append((k0+2*i, k0+2*i+2, k0+2*i+3, k0+2*i+1))
    for j in range(-4, 5):
        for i in range(-13, 13):
            if (i/13)**2+(j/4.4)**2 > r.uniform(.7,1.05): continue
            canh(q(i,j), q(i+1,j))
            if (i+j) % 2: canh(q(i,j), q(i,j+1))
    for k, f_ in enumerate(F_):
        a, b, c = (np.array(V_[m]) for m in f_[:3])
        if np.cross(b-a, c-a)[1] < 0: F_[k] = f_[::-1]
    return tam('glassyGon', V_, F_, '#fbfff0')
@P('mepsong')
def f():      # viền bọt sóng vỗ bờ: dải cong mềm, hai lớp
    L = [cap((x, .0, .16*math.sin(x*1.25)+.07*math.sin(x*3.1)), (x+.16, .0, .16*math.sin((x+.16)*1.25)+.07*math.sin((x+.16)*3.1)), .030+.014*math.sin(x*2.3)) for x in np.arange(-3.4, 3.4, .16)]+[ball((x, .0, .16*math.sin(x*1.25)+.07*math.sin(x*3.1)-.10-.05*math.sin(x*5)), .026+.012*math.sin(x*9)) for x in np.arange(-3.2, 3.3, .29)]
    ob = sculpt('mep', [(L, '#f8ffff')], .0200, tris_max=1500, clay_amp=0); ob.data.transform(Matrix.Diagonal((1,1,.45,1))); return ob
@P('tem')
def f():      # hình dán câu kết: bọ ba thuỳ trên nền biển
    a = lambda z: z*.108; L = [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.014), .049,.049, n=30), lambda P, n: mix('#2f9cc4', '#a8ecec', ss(P[:,1], -.04, .04)))]
    L += [([ell((s*.012,.016,.015), .0135,.0115,.006) for s in (-1,1)], '#f48a78'), ([ell((s*.0125,.003-.0062*i,.015), .0125-.0008*i,.0033,.005) for i in range(5) for s in (-1,1)], '#f48a78'), (ell((0,-.002,.017), .0070,.0270,.006), '#ffc458'), ([ball((s*.0135,.018,.021), .0032) for s in (-1,1)], DEN), ([ball((x,y,.015), .0032) for x, y in ((-.034,.022), (.036,.010), (-.032,-.022), (.030,-.026))], '#ffffff')]
    return sculpt('tem', L, .0025, tris_max=1300, clay_amp=0)
P.run()
