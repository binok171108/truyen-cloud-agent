# đồ vật chương 17: sào đèn lồng dán trang luật và sao, đầu lân, thân lân dẻo, đuôi lân, vương miện mười hai cánh, cánh vàng, tám đĩa bánh dẻo, mười bốn bánh nướng, kéo, sách luật rách, bút, sổ ghi, cái hàm rơi, hai lò xo tóc, chín hoa đăng, que mồi, đèn bay, ông trăng, bụi hoa, trống, cuốn vở ngủ
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
from mathutils import Matrix
P = Props('/home/user/book/ch17/src/_raw/props')
KEM, SAN, SANN, VANG, VANGN, HONG, LAM, NGOC, GO, GOD, TIM, MUC, NAU = '#fffaf0', '#e8604c', '#f0826c', '#ffc84a', '#ffe08c', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#8e6656', '#a98ad6', '#3c3450', '#72585c'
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
sin, cos, PI = math.sin, math.cos, math.pi
def sao5(c, r, d=.008, rot=(0,0,0)): return extr(star(r, r*.46, 5), d, c, rot)

# ═════ sào đèn: gốc ở chân sào, cao 1.24. nút: cay da db (hai lồng đèn, tâm ở giữa đèn) sa sb (ba ngôi sao mỗi đèn)
def saoden(name, ca, cb):
    @P(name)
    def f():
        cay = nhe('cay', [([cap((0,.0,0), (0,1.20,0), .017,.014)]+[ell((0,y,0), .020,.010,.020) for y in (.28,.56,.84,1.08)], Y('#a8b866','#d8dc98')), ([cap((-.235,1.17,0), (.235,1.17,0), .012)]+[cap((s*.215,1.17,0), (s*.215,1.10,0), .005) for s in (-1,1)], GO), ([ell((0,1.23,0), .028), ell((-.245,1.17,0), .018), ell((.245,1.17,0), .018)], SAN)], .3)
        o = [cay]
        for k, s, c in (('a',-1,ca), ('b',1,cb)):
            x, y = s*.215, .985
            def giay(Q, n, x=x, y=y):      # giấy trang luật: nền kem, hàng chữ viết tay
                a = np.arctan2(Q[:,0]-x, Q[:,2]); h = Q[:,1]-y; dong = (np.abs(np.sin(h*82)) > .90)*(np.abs(h) < .068)*(np.sin(a*9+np.floor(h*26)*2.2) > -.55); return mix('#fff4d6', '#8c86a4', dong*.75)
            th = grid('th', lambda U, V: np.stack([x+(.078+.024*np.sin(PI*np.clip(V,0,1)))*np.sin(2*PI*U), y-.092+.184*V, (.078+.024*np.sin(PI*np.clip(V,0,1)))*np.cos(2*PI*U)], 1), 20, 23, giay, jitter=.01)
            vien = nhe('v', [([cyl((x,y+.088,0), (x,y+.112,0), .080,.052, n=20), cyl((x,y-.112,0), (x,y-.088,0), .052,.080, n=20)], c), ([ell((x,y-.140,0), .016,.024,.016)]+[cap((x+a,y-.15,0), (x+a*1.6,y-.205,0), .006,.004) for a in (-.008,.0,.008)], VANG)], .55)
            o.append(gop('d'+k, [th, vien], pivot=(x,y,0)))
            o.append(nhe('s'+k, [([sao5((x+.106*sin(a), y+h, .106*cos(a)), .030, .007, (0, math.degrees(a), 0)) for a, h in ((-.62,.018),(0,-.034),(.62,.018))], '#ffb52e')], .5, pivot=(x,y,0)))
        def chep(obs, n):      # bản gộp cho các cảnh sau (nhẹ lệnh vẽ): cs = cây và sao, dd = hai đèn
            L = []
            for b in obs: c = b.copy(); c.data = b.data.copy(); c.data.transform(Matrix.Translation(b.location)); c.location = (0,0,0); L.append(link(c))      # dồn chỗ đứng vào lưới rồi mới gộp
            return gop(n, L, pivot=(0,0,0))
        return o + [chep([o[0], o[2], o[4]], 'cs'), chep([o[1], o[3]], 'dd')]
saoden('sden1', SANN, NGOC); saoden('sden2', LAM, HONG); saoden('sden3', TIM, SANN)

# ═════ đầu lân: đội trên khớp đầu của Dẻo (gốc = khớp đầu), mặt Dẻo thò ra trong miệng lân
@P('daulan')
def f():
    vay = lambda Q, n: mix(mix('#e8604c', '#f58a62', ss(n[:,1]*.6+n[:,2]*.5, -.4, .8)), '#ffcf5c', ((np.sin(Q[:,0]*52)*np.sin(Q[:,1]*52+Q[:,2]*30)) > .62)*.9)
    vom = [ell((0,.305,-.02), .235,.135,.205), ell((0,.18,-.13), .19,.19,.10)]
    long_ = [ell((.215*cos(a)*1.0, .200+.115*max(0, sin(a)), .125-.03*abs(cos(a))), .046,.044,.044) for a in np.linspace(-.25, PI+.25, 13)]
    ham = [ell((0,-.012,.115), .160,.030,.085)]
    rau = [ell((x,-.045-.02*(1-abs(x)*7),.165-abs(x)*.35), .032,.042,.028) for x in np.linspace(-.13, .13, 7)]
    ma = [ell((s*.200,.075,.045), .042,.095,.080) for s in (-1,1)]
    mat = [ell((s*.105,.385,.130), .066,.066,.050) for s in (-1,1)]; quang = [ell((s*.105,.380,.112), .086,.084,.046) for s in (-1,1)]
    ngai = [ell((s*.105+t*.032,.468-.014*abs(t),.118), .026,.020,.024) for s in (-1,1) for t in (-1.6,-.6,.6,1.6)]
    tai = [ell((s*.250,.400,-.03), .055,.080,.030,(0,s*25,s*-38)) for s in (-1,1)]; taiv = [ell((s*.250,.396,-.008), .034,.054,.018,(0,s*25,s*-38)) for s in (-1,1)]
    return [nhe('dau', [(vom+ham, vay), (long_+rau, '#fff8ea'), (ma, Y('#ffc24a','#ffe294')), (quang, NGOC), (mat, '#fffdf6'), ([ell((s*.098,.380,.170), .034,.038,.020) for s in (-1,1)], MUC), ([ell((s*.098+.012,.396,.186), .011,.012,.007) for s in (-1,1)], '#ffffff'), (ngai, '#fff8ea'), (tai, SAN), (taiv, VANGN),
        ([ell((0,.262,.188), .046,.034,.036)], '#ffd25e'), ([cap((0,.42,.03), (0,.52,.055), .040,.020)], Y('#ffb93a','#ffe08a')), ([ell((0,.352,.186), .030,.030,.014)], '#d4eef4'), ([ell((s*.17,.43,-.09), .035) for s in (-1,1)]+[ell((0,.455,-.11), .045)], HONG)], .42)]

@P('thanlan')
def f():      # thân lân: tám khúc vải, mỗi khúc gốc ở mặt đất, vải phủ như mái vòm, hở dưới. Đuôi có túm lông; hai tay Dẻo chống phía sau
    o = []
    for k in range(8):
        c0, c1 = ((SAN,'#f79a78'), ('#ffbe48','#ffe198'))[k % 2]; r = .185-.007*k; H = .455-.018*k; y0 = .15
        vay = lambda Q, n, c0=c0, c1=c1: mix(mix(c0, c1, ss(Q[:,1], .12, .46)), '#fff2c8', ((np.sin(Q[:,2]*70)*np.sin(np.arctan2(Q[:,0], Q[:,1]-.2)*9)) > .66)*.8)
        fn = lambda U, V, q=1., r=r, H=H: np.stack([q*r*np.sin((U*2-1)*1.95)*np.where(np.abs(U*2-1) > .8, 1.04, 1), y0+(H-y0)*q*(np.cos((U*2-1)*1.95)-cos(1.95))/(1-cos(1.95)), (V-.5)*.205+0*U], 1)
        ng = grid('n', fn, 17, 7, vay, wrap=False); tr = grid('t', lambda U, V, fn=fn: fn(U, V, .955), 11, 3, '#fff0d8', flip=True, wrap=False)
        L = [fn(np.array([u]), np.array([v]))[0] for v in (.5,) for u in (0., 1.)]
        lo = nhe('l', [([ell((L[i][0]*1.02, L[i][1]-.006, dz), .030,.036,.040) for i in (0,1) for dz in (-.07,0,.07)], '#fff8ea'), ([ell((0,H+.012,dz), .024,.024,.030) for dz in (-.055,.055)], NGOC)], .27)
        o.append(gop(f'k{k+1}', [ng, tr, lo], pivot=(0,0,0)))
    o.append(nhe('duoi', [([ell((0,.285,-.01), .135,.135,.105)], Y('#e8604c','#f79a78')), ([tube(curve([(0,.38,-.07),(0,.47,-.15),(0,.60,-.17),(0,.68,-.11)], 3), .030, .024)], Y('#ffbe48','#ffe198')), ([ell((0,.72,-.08), .070)]+[ell((.050*cos(a),.72+.050*sin(a),-.065), .040) for a in np.linspace(0, 2*PI, 7)[:-1]], '#fff8ea'), ([ell((x,.17,-.02), .034,.036,.075) for x in (-.115,0,.115)], '#fff8ea')], .4, pivot=(0,0,0)))
    for k, s in (('ta',1), ('tb',-1)):      # tay Dẻo dài ngoằng vòng ra sau làm hai chân đuôi: găng trắng chống đất
        o.append(nhe(k, [([cap((0,.30,0), (0,.085,0), .024)], Y('#2f2b38','#565068')), ([cap((0,.105,0), (0,.082,0), .036,.040), ell((0,.050,.018), .046,.036,.050)]+[cap((x,.040,.045), (x*1.35,.022,.092), .017,.015) for x in (-.030,0,.030)]+[cap((s*-.038,.052,.012), (s*-.066,.030,.040), .015,.013)], Y('#ece4ee','#ffffff'))], .6, pivot=(0,.30,0)))
    return o

# ═════ vương miện mười hai cánh. vm12: bản đội đầu · vongvm: cái vòng trên đôn · canh: một cánh vàng, gốc ở giữa cánh
VG = lambda Q, n: mix(mix('#f0a030', '#ffc94e', ss(n[:,1]*.5+n[:,2]*.7, -.5, .4)), '#fff0a8', ss(n[:,1]*.5+n[:,2]*.7, .5, 1.1))
LA0 = [(0,-.076),(.022,-.072),(.038,-.050),(.045,-.018),(.043,.010),(.032,.040),(.015,.066),(0,.084)]
LA_ = [q for i in range(7) for q in (LA0[i], ((LA0[i][0]+LA0[i+1][0])/2*1.03, (LA0[i][1]+LA0[i+1][1])/2))]+[LA0[7]]; LA = LA_+[(-x, y) for x, y in LA_[-2:0:-1]]
LAT = LA0+[(-x, y) for x, y in LA0[-2:0:-1]]
@P('vm12')
def f():
    k = .60; o = [([cyl((0,.0,0), (0,.028,0), .088,.092, n=24)], VG), ([ring((0,.004,0), .090,.007,'y',24), ring((0,.028,0), .093,.006,'y',24)], '#ffd86a')]
    c = [extr([(x*k, y*k+.070) for x, y in LAT], .010, (.093*sin(a), 0, .093*cos(a)), (8*0, math.degrees(a), 0)) for a in np.linspace(0, 2*PI, 13)[:-1]]
    o += [(c, VG), ([ell((.100*sin(a), .062, .100*cos(a)), .009) for a in np.linspace(0, 2*PI, 13)[:-1]], '#f0826c'), ([ell((.093*sin(a), .122, .093*cos(a)), .009) for a in np.linspace(0, 2*PI, 13)[:-1]], '#fff4c4')]
    return [nhe('vm12', o, .30)]
@P('vongvm')
def f():      # cái vòng to đặt trên đôn, còn mười hai vệt cắt
    k = [(.176*sin(a), .020, .176*cos(a)) for a in np.linspace(0, 2*PI, 13)[:-1]]
    r0 = grid('r', lambda U, V: np.stack([(.165+.006*np.sin(PI*2*V))*np.sin(2*PI*U), .046*np.where(V < .5, V*2, 2-V*2), (.165+.012*np.where(V < .5, 1, -1)*np.sin(2*PI*np.minimum(V, 1-V)*1.0))*np.cos(2*PI*U)], 1), 40, 9, '#ffc94e')
    return [gop('vongvm', [r0, nhe('v', [([ring((0,.005,0), .168,.010,'y',24), ring((0,.044,0), .166,.009,'y',24)], '#ffdc74'), ([ell(p, .011) for p in k], SANN)], .26)])]
@P('canh')
def f():
    return [nhe('canh', [([extr(LA, .016)], VG), ([extr([(x*.55, y*.55-.004) for x, y in LA], .020)], '#ffe48c'), ([ell((0,-.045,.012), .012)], SANN), ([ell((0,.078,0), .014)], '#fff4c4')], .8)]

def hoa(x, z, y0, y1, r, n=8, k=1.0):      # bánh hình bông hoa: khối múi khế, mép trên vát
    p = lambda q: [(q*r*(1+.13*cos(a*n))*cos(a), q*r*(1+.13*cos(a*n))*sin(a)) for a in np.linspace(0, 2*PI, n*3+1)[:-1]]
    return [extr(p(.96), (y1-y0)*.78, (x,(y0+y1)/2-(y1-y0)*.11,z), (90,0,0)), extr(p(.82), (y1-y0), (x,(y0+y1)/2,z), (90,0,0))]
def banhdeo(x, z, r=.056): return hoa(x, z, .014, .058, r)
@P('dia8')
def f():      # tám đĩa, mỗi đĩa ba cái: hai hàng bốn cột; gốc giữa mặt bàn
    o = []
    for i in range(8):
        x, z = -.60+.40*(i % 4), (-.19, .17)[i // 4]; tam = [(x-.066, z+.036), (x+.066, z+.036), (x, z-.070)]
        o.append(nhe(f'd{i+1}', [([lathe([(.09,0),(.150,.014),(.146,.022),(.10,.012),(0,.012)], (x,0,z), n=36)], ('#8cc8d0','#f6b49c')[(i+i//4) % 2]), ([banhdeo(a, b) for a, b in tam], Y('#f0dfd2','#fffaf2')), ([cyl((a,.056,b), (a,.064,b), .020,.015, n=16) for a, b in tam], HONG)], .5, pivot=(x,0,z)))
    return o
@P('banh14')
def f():      # mười bốn bánh nướng vàng óng; gốc mỗi cái ở đáy bánh, đang nằm trên khay: hai hàng bảy
    o = []
    for i in range(14):
        x, z = -.354+.118*(i % 7), (-.066, .066)[i // 7]; r = .053
        o.append(nhe(f'n{i+1}', [(hoa(x, z, 0, .050, r*1.06, 10), Y('#d08a44','#f2b868')), ([cyl((x,.048,z), (x,.055,z), r*.56,r*.50, n=20)], '#fbdc98'), ([cyl((x,.05,z), (x,.060,z), r*.24,r*.16, n=16)], '#e09a50')], .5, pivot=(x,0,z)))
    return o
@P('khay')
def f():
    return [nhe('khay', [([box((0,.008,0), .46,.008,.17,.008)], Y('#d8604c','#f0826c')), ([box((0,.020,s*.166), .46,.014,.010,.006) for s in (-1,1)]+[box((s*.456,.020,0), .010,.014,.17,.006) for s in (-1,1)], VANG), ([ring((s*.50,.024,0), .045,.010,'y',12) for s in (-1,1)], VANG)], .6)]
@P('keo')
def f():      # kéo của Mẹ, mũi hướng +z; gốc ở chốt. nút a b
    r = lambda s, n: nhe(n, [([extr([(-.012,0),(.012,0),(.004,.150),(-.002,.155)], .007, (0,s*.004,0), (90,0,0))], Y('#a4b8c8','#e8f2f8')), ([cap((0,s*.004,0), (s*.030,s*.004,-.070), .010)]+ring((s*.042,s*.004,-.105), .034,.011,'y',14), SAN)], .7, pivot=(0,0,0))
    return [r(1,'a'), r(-1,'b')]

# ═════ sách luật bị xé, bút, sổ ghi
@P('luat')
def f():      # bìa mở, chỉ còn mép giấy răng cưa; gốc giữa gáy, mặt mở về +z
    rng = [(s*(.012+.020*(.5+.5*sin(i*2.4+s))), .010+.017*i) for s in (1,) for i in range(12)]
    ref = lambda s: extr([(s*.004,.006)]+[(s*(.020+.022*(.5+.5*sin(i*2.7+s*1.3))), .012+.0165*i) for i in range(12)]+[(s*.004,.200)], .010, (0,0,.014))
    L_ = nhe('luat', [([box((s*.086,.105,0), .082,.105,.007,.008,(0,s*-12,0)) for s in (-1,1)], Y('#b8506c','#e07a8c')), ([box((s*.086,.105,.009), .074,.096,.003,.004,(0,s*-12,0)) for s in (-1,1)], '#fbe6d2'), ([ref(1), ref(-1)], '#fffaf0'), ([box((0,.105,-.006), .012,.107,.010,.006)], '#a04860')], .8); setV(L_, V(L_)*.72); return [L_]
@P('but')
def f(): return [nhe('but', [([cap((0,0,0), (0,.155,0), .012,.012)], LAM), ([cyl((0,-.034,0), (0,0,0), .003,.012, n=10)], '#f8d6a0'), ([ell((0,.165,0), .014,.014,.014)], HONG)], .7)]
@P('soghi')
def f():      # sổ của Bé Dẻo: trang mở có bốn khuôn mặt; gốc giữa đáy, mặt về +z
    X = [(-.105,.150),(.002,.150),(-.105,.050),(.002,.050)]; X = [(-.054,.158),(.054,.158),(-.054,.058),(.054,.058)]; DEN = '#3a3444'
    bia = nhe('bia', [([box((0,.108,0), .118,.116,.009,.012)], Y('#e8788c','#f8a8b8')), ([box((0,.108,.009), .106,.104,.004,.004)], '#fffaf0'), ([ring((x,.222,.004), .010,.004,'x',8) for x in (-.07,-.035,0,.035,.07)], LAM)], .7)
    bon = [([cyl((x,y,.012), (x,y,.021), .039,.034, n=60) for x, y in X[:3]], DEN), ([cyl((X[3][0],X[3][1],.012), (X[3][0],X[3][1],.021), .039,.034, n=60)], TIM)]
    for i, (x, y) in enumerate(X): bon += [([cyl((x+s*.013,y+.006,.020), (x+s*.013,y+.006,.024), .010, n=32) for s in (-1,1)], '#ffffff'), ([cyl((x+s*.012,y+.006,.023), (x+s*.012,y+.006,.026), .005, n=24) for s in (-1,1)], '#2c2436'), (tube([(x-.012,y-.014,.022),(x,y-.020,.0225),(x+.012,y-.014,.022)], .003), '#ffe0d4')]
    bon += [([extr([(-.024,0),(-.024,.022),(-.012,.013),(0,.027),(.012,.013),(.024,.022),(.024,0)], .006, (X[1][0],X[1][1]+.030,.018))], VANG), ([ell((X[2][0]+s*.014,X[2][1]+.040,.018), .014,.010,.005) for s in (-1,1)], '#f05c78'), ([ell((X[0][0],X[0][1]-.040,.018), .018,.008,.005)], '#f08a34'), (tube([(X[3][0]+.004+.010*sin(t*1.9),X[3][1]+.034+.004*t,.018) for t in range(5)], .004), TIM)]
    return [bia, nhe('bon', bon, .32, pivot=(0,.108,.016))]

@P('ham')
def f():      # cái hàm của Dẻo rơi dài tới rốn; gốc ở môi trên, thõng xuống -y. nút: ham (co giãn theo y)
    DEN = Y('#34303e','#565068'); h = .185; w = .062
    ov = lambda k, y0, y1: [(k*w*cos(a), (y0+y1)/2+(y1-y0)/2*sin(a)) for a in np.linspace(0, 2*PI, 25)[:-1]]
    return [nhe('ham', [([extr(ov(1.30, -h-.030, .020), .050, (0,0,-.012))], DEN), ([extr(ov(1.0, -h-.002, .004), .012, (0,0,.018))], '#a8405a'), ([ell((0,-h+.040,.028), .044,.046,.012)], '#f58aa0'), ([box((0,-.012,.028), .034,.012,.006,.005)], '#fffaf0'), (ring((0,0,0), .001, .001, 'y', 3), DEN)], .8, pivot=(0,0,0))]
@P('locxo')
def f():      # hai sợi tóc xoăn của Dư bung thành lò xo; gốc ở chân tóc. nút: a b
    def lx(s, n): return nhe(n, [(tube([(s*.026+.026*cos(t), .010+.0118*t, .026*sin(t)) for t in np.linspace(0, 6*PI, 34)], .0105, .0085), Y('#8a68c4','#c4a4f0')), ([ell((s*.026+.026,.245,0), .020)], '#ffd05c')], .42, pivot=(s*.026,0,0))
    return [lx(1,'a'), lx(-1,'b')]

# ═════ bến sông: chín hoa đăng, que mồi, bốn đèn bay
@P('hoasong')
def f():      # chín hoa đăng đã trôi trên sông, gộp một khối cho nhẹ lệnh vẽ; chỗ nằm y như SONG trong chapter-script. nút h l
    H, L = [], []
    for i, (X, Z) in enumerate([(-2.0,-2.55),(-1.05,-2.30),(-.05,-2.62),(.95,-2.32),(1.95,-2.66),(-1.55,-3.55),(-.45,-3.75),(.70,-3.60),(1.75,-3.90)]):
        c0, c1 = (('#ee7a9c','#ffd2de'), ('#f08a6c','#ffdcc0'), ('#a98ad6','#e6d8fa'))[i % 3]
        ngoai = [ell((X+.115*cos(a),.052,Z+.115*sin(a)), .070,.020,.046,(0,-math.degrees(a),38)) for a in np.linspace(0, 2*PI, 9)[:-1]]
        trong = [ell((X+.072*cos(a),.066,Z+.072*sin(a)), .050,.016,.034,(0,-math.degrees(a),58)) for a in np.linspace(.39, 2*PI+.39, 7)[:-1]]
        H += [([cyl((X,0,Z), (X,.016,Z), .150,.158, n=18)], '#5cac78'), (ngoai, lambda Q, n, c0=c0, c1=c1: mix(c0, c1, ss(Q[:,1], .03, .11))), (trong, c1), ([cyl((X+s*.036,.016,Z), (X+s*.036,.105,Z), .019, n=10) for s in (-1,1)], KEM)]
        L += [ell((X+s*.036,.140,Z), .023,.038,.023) for s in (-1,1)]+[cyl((X+s*.036,.155,Z), (X+s*.036,.202,Z), .014,.001, n=8) for s in (-1,1)]
    return [nhe('h', H, .27), nhe('l', [(L, lambda Q, n: mix('#ffb040', '#fff2b0', ss(-Q[:,1], -.160, -.115)))], .32)]
@P('hoadang')
def f():      # chín hoa đăng, mỗi bông hai ngọn nến; gốc mỗi bông ở đáy. nút h1..h9 (hoa, nến), l1..l9 (lửa)
    o = []
    for i in range(9):
        X = (i-4)*.5; c0, c1 = (('#ee7a9c','#ffd2de'), ('#f08a6c','#ffdcc0'), ('#a98ad6','#e6d8fa'))[i % 3]
        ngoai = [ell((X+.115*cos(a),.052,.115*sin(a)), .070,.020,.046,(0,-math.degrees(a),38)) for a in np.linspace(0, 2*PI, 9)[:-1]]
        trong = [ell((X+.072*cos(a),.066,.072*sin(a)), .050,.016,.034,(0,-math.degrees(a),58)) for a in np.linspace(.39, 2*PI+.39, 7)[:-1]]
        o.append(nhe(f'h{i+1}', [([cyl((X,0,0), (X,.016,0), .150,.158, n=18)], '#5cac78'), (ngoai, lambda Q, n, c0=c0, c1=c1: mix(c0, c1, ss(Q[:,1], .03, .11))), (trong, c1), ([cyl((X+s*.036,.016,0), (X+s*.036,.105,0), .019, n=10) for s in (-1,1)], KEM)], .27, pivot=(X,0,0)))
        o.append(nhe(f'l{i+1}', [([ell((X+s*.036,.140,0), .023,.038,.023) for s in (-1,1)]+[cyl((X+s*.036,.155,0), (X+s*.036,.202,0), .014,.001, n=8) for s in (-1,1)], lambda Q, n: mix('#ffb040', '#fff2b0', ss(-Q[:,1], -.160, -.115)))], .32, pivot=(X,.105,0)))
    return o
@P('moi')
def f(): return [nhe('que', [([cap((0,0,-.10), (0,0,.36), .010,.008)], GO), ([ell((0,0,-.10), .016)], SAN)], .6), nhe('lua', [([ell((0,.012,.375), .017,.030,.017), cyl((0,.025,.375), (0,.062,.375), .011,.001, n=8)], '#ffd070')], .6, pivot=(0,0,.36))]
def denbay(name, c0, c1, B):
    @P(name)
    def f():      # đèn bay: gốc ở đáy đèn. nút than bong (ba quả bóng, dây) day (hai sợi dây thõng xuống tay bạn)
        g = lambda Q, n: mix(mix(c0, c1, ss(Q[:,1], .0, .26)), '#fff6d4', ss(np.cos(np.arctan2(Q[:,0],Q[:,2])*8), .86, .95)*.7)
        th = grid('t', lambda U, V: np.stack([np.interp(V,[0,.12,.55,.9,1],[.075,.092,.128,.10,.03])*np.sin(2*PI*U), .27*V, np.interp(V,[0,.12,.55,.9,1],[.075,.092,.128,.10,.03])*np.cos(2*PI*U)], 1), 24, 13, g)
        ben = nhe('b', [(ring((0,.004,0), .076,.009,'y',18), VANG), ([ell((0,.05,0), .034)], '#fff2b8'), (sao5((0,.140,.128), .040, .008, (-4,0,0)), '#fff8dc')], .6)
        D = [(-.125,.500,.02), (.125,.505,.02), (0,.590,-.06)]
        bong = nhe('bong', sum([[([ell((x,y,z), .098,.112,.098)], Y(c, d)), ([ell((x-.036,y+.045,z+.078), .018,.024,.010,(0,0,30))], '#fffaf0'), ([cyl((x,y-.124,z), (x,y-.106,z), .016,.004, n=8)], c)] for (x, y, z), (c, d) in zip(D, B)], [])+[([cap((x,y-.12,z), (0,.268,0), .0035) for x, y, z in D], '#fff2dc')], .55)
        day = nhe('day', [([cap((s*.050,.0,0), (s*.115,-.52,.0), .0045) for s in (-1,1)], '#ffeec4'), ([ell((s*.115,-.525,0), .010) for s in (-1,1)], SANN)], .5)
        return [gop('than', [th, ben]), bong, day]
B1, B2, B3, B4 = ('#e8604c','#ff9c84'), ('#ffb93a','#ffe08a'), ('#5aa4c8','#a4daf0'), ('#a98ad6','#dcc8fa')
denbay('dbay1', '#f58a4c', '#ffd488', (B1,B2,B3)); denbay('dbay2', '#f0788c', '#ffd0c8', (B2,B4,B1)); denbay('dbay3', '#f4b040', '#ffeaa4', (B3,B1,B4)); denbay('dbay4', '#b088d8', '#ecd8ff', (B4,B2,B3))

@P('trangto')
def f():      # ông trăng: đĩa vàng ngà cười hiền, bóng cây đa mờ; bán kính 1. gốc ở tâm
    def c(Q, n):
        d = np.hypot(Q[:,0], Q[:,1]); v = np.exp(-((Q[:,0]+.36)**2+(Q[:,1]-.30)**2)*9)+np.exp(-((Q[:,0]-.42)**2+(Q[:,1]+.42)**2)*12)*.8+np.exp(-((Q[:,0]-.10)**2+(Q[:,1]-.62)**2)*20)*.7; return mix(mix('#fff6cc', '#ffe49a', ss(d, .55, 1.0)), '#f4d48c', np.clip(v, 0, 1)*.6)
    dia = grid('d', lambda U, V: np.stack([V*np.sin(2*PI*U), V*np.cos(2*PI*U), .14*np.sqrt(np.clip(1-V*V, 0, 1))], 1), 44, 12, c, flip=True, jitter=0)
    mat = nhe('m', [(tube([(s*.30+.12*cos(a), .02+.09*sin(a)*-1, .16) for a in np.linspace(.35, PI-.35, 7)], .024), '#c88a50') for s in (-1,1)]+[(tube([(.17*cos(a), -.22-.13*sin(a), .16) for a in np.linspace(.3, PI-.3, 9)], .024), '#c88a50'), ([ell((s*.46,-.20,.135), .10,.066,.02) for s in (-1,1)], '#ffb890')], .5)
    return [gop('trangto', [dia, mat]), grid('quang', lambda U, V: np.stack([(1.0+.55*V)*np.sin(2*PI*U), (1.0+.55*V)*np.cos(2*PI*U), -.05+0*V], 1), 44, 2, '#fff0c0', flip=True, jitter=0)]

@P('buihoa')
def f():      # bụi hoa Bé Dư nấp; gốc giữa đáy
    L = [((-.34,.24,0),.30),((.34,.24,0),.30),((0,.36,-.08),.33),((-.16,.17,.14),.24),((.18,.17,.14),.24),((-.50,.15,.02),.20),((.50,.15,.02),.20)]
    la = nhe('la', [([ell(p, r, r*.88, r*.82) for p, r in L], lambda Q, n: mix('#3f9458', '#a4d86c', ss(n[:,1]+nz3(Q,7)*.7, -.4, .9)))], .5)
    H = [(-.40,.42,.18,0),(-.18,.56,.16,1),(.10,.64,.14,2),(.36,.46,.18,0),(-.52,.26,.16,2),(.55,.28,.15,1),(.02,.34,.36,0),(-.28,.26,.32,1),(.30,.28,.33,2),(.22,.55,.13,1),(-.04,.50,.24,2)]
    hoa = []
    for x, y, z, k in H: hoa += [([ell((x+.036*cos(a),y+.036*sin(a),z), .025,.025,.012) for a in np.linspace(0, 2*PI, 6)[:-1]], ('#ff9ab0','#ffd05c','#fff4e6')[k]), ([ell((x,y,z+.010), .015)], ('#ffe08c','#f0826c','#ffc84a')[k])]
    return [gop('buihoa', [la, nhe('h', hoa, .26)])]
@P('trong')
def f():      # trống con trên giá, mặt trống ngửa nghiêng về máy; gốc giữa đáy. nút: than dui
    return [nhe('than', [(lathe(curve([(.17,.22),(.225,.36),(.17,.50)], 4), n=22), Y('#d8503c','#f0826c')), ([cyl((0,.485,0), (0,.505,0), .185, n=22), cyl((0,.215,0), (0,.232,0), .185, n=22)], KEM), (ring((0,.490,0), .184,.012,'y',20), VANG), ([ell((.232*cos(a),.36,.232*sin(a)), .016) for a in np.linspace(0, 2*PI, 11)[:-1]], VANG), ([cap((s*.20,.0,t*.13), (-s*.10,.24,t*.13), .016) for s in (-1,1) for t in (-1,1)], GO)], .45), nhe('dui', [([cap((.02,.53,.02), (.26,.66,.05), .010)], GO), ([ell((.02,.53,.02), .024)], SAN)], .6, pivot=(.26,.66,.05)), nhe('dui2', [([cap((-.02,.53,.02), (-.26,.66,.05), .010)], GO), ([ell((-.02,.53,.02), .024)], SAN)], .6, pivot=(-.26,.66,.05))]

@P('vongu')
def f():      # cuốn vở ô li của nhà Dẻo: gáy nằm phía sau (z = 0), nửa trước nằm yên, nửa sau là nắp gập ra trước quanh gáy. nút: day nap
    def oli(Q, n): return mix('#fffaf0', '#a8d0e0', ((np.abs(np.sin(Q[:,0]*62)) > .965) | (np.abs(np.sin(Q[:,2]*62)) > .965))*.8)
    def nua(s, y):      # trang giấy: lưới đủ dày cho ô li
        return grid('tr', lambda U, V: np.stack([(U*2-1)*.43, y+0*U, s*(.03+.47*V)], 1), 86, 48, '#fffaf0', wrap=False, flip=(s < 0), jitter=.0)
    K = lambda s, y: nhe('kk', [([box(((i-5)*.078,y,s*.265), .0016,.0008,.225,.0004) for i in range(11)]+[box((0,y,s*(.05+.072*j)), .42,.0008,.0016,.0004) for j in range(7)], '#9cc8dc')], .3)
    tim = lambda c0, c1: Y(c0, c1)
    day = nhe('day', [([box((0,.010,.265), .47,.010,.265,.010)], tim('#3f8a94','#6cb8bc')), ([box((0,.030,.262), .435,.014,.240,.006)], KEM)], .6); d2 = K(1, .0446)
    nap = nhe('nap', [([box((0,.010,-.265), .47,.010,.265,.010)], tim('#3f8a94','#6cb8bc')), ([box((0,.024,-.262), .435,.006,.240,.004)], KEM), ([box((0,-.0015,-.27), .20,.002,.085,.004)], '#fff4dc'), ([sao5((x,-.004,-.40), .034, .004, (90,0,0)) for x in (-.30,-.10,.10,.30)], VANG), ([box((0,-.001,-.04), .455,.0025,.022,.004)], SANN)], .6); n2 = K(-1, .0306)
    return [gop('day', [day, d2], pivot=(0,0,0)), gop('nap', [nap, n2], pivot=(0,.046,0))]
P.run()
