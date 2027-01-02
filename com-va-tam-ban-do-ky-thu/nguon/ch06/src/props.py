# đồ vật chương 6: gói quà có giấy nhắn, kính của Tí, bát nhựa hai màu, đôi đũa, ống đũa, mười vị khách, xe đẩy, số đếm, bồn rửa tay, đám bọt, nồi đồng, muôi, gương nhà tắm trong ý nghĩ, bát mì nhỏ, khay, tranh vẽ quán, khăn lau kính
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch06/src/_raw/props')
KEM, GO, GOD, LAM, CHAM, NGOC, SAN, VANG, HONG, MUC = '#fffaf0', '#e2b886', '#a8785c', '#4a88a6', '#3f78a8', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#4a3a40'
def Y(c, d): return lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, -.6, .7))
GOLD = metal('#eab23c', '#fff2b4', '#b8782c'); DONG = metal('#d8824c', '#ffd8b0', '#a05a38')
def nhe(name, parts, res=.6, pivot=None, goc=40, jitter=.010):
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
ghe = lambda k: (-2.42+.44*k) if k < 5 else (.66+.44*(k-5))      # chỗ ngồi của khách 0..9, khớp chapter-script.js

@P('goiqua')
def f():      # hộp quà 0,30 x 0,15 x 0,20 mở nắp được. Gốc: giữa đáy
    hop = nhe('hop', [([box((0,.006,0),.145,.006,.095,.004)]+[box((s*.141,.065,0),.006,.065,.100,.004) for s in (-1,1)]+[box((0,.065,s*.096),.145,.065,.006,.004) for s in (-1,1)], Y('#8cccc8','#5aa4a4')), ([box((0,.065,s*.1005),.018,.065,.003,.002) for s in (-1,1)]+[box((s*.1465,.065,0),.003,.065,.018,.002) for s in (-1,1)], SAN), ([ell((-.10+.05*k,.060+.012*(k%2),-.04+.04*(k%3)),.042,.022,.040) for k in range(5)], '#fff0d0', .4)])
    nap = nhe('nap', [(box((0,.146,0),.157,.016,.110,.006), Y('#a4dcd6','#6cb4b2')), ([box((0,.1625,0),.018,.0025,.111,.001), box((0,.1625,0),.158,.0025,.018,.001), box((0,.146,.111),.018,.016,.002,.001)], SAN)], pivot=(0,.13,0))
    no = nhe('no', [([ell((s*.045,.186,0),.045,.022,.026,(0,0,s*18)) for s in (-1,1)], Y('#ff9c84','#e0644c')), ([ell((s*.047,.187,.008),.024,.011,.022,(0,0,s*18)) for s in (-1,1)], '#c8503c', .4), (ball((0,.180,.004),.019), SAN, .5), ([tube([(s*.01,.172,.012),(s*.045,.168,.060),(s*.062,.167,.096)],.010,.008) for s in (-1,1)], SAN, .4)], pivot=(0,.16,0))
    a = [(-.105,-.055),(.105,-.055),(.105,.055),(-.105,.055)]; G = (-.02,.060,.128)
    giay = nhe('giay', [(extr(a, .006, G), '#fff6dc'), (extr([(x*.92,y*.86) for x,y in a], .002, (G[0],G[1],G[2]+.004)), '#fffdf4'), (ell((G[0]-.080,G[1]+.040,G[2]+.007),.010,.010,.003), '#f0604c', .4)])
    t = [chu('t1', 'Tặng Bác Tanaka', .026, .003, (G[0]+.004,G[1]+.008,G[2]+.005), '#4a5a80', res=1), chu('t2', 'Nếp', .030, .003, (G[0]+.048,G[1]-.036,G[2]+.005), '#e06a50', res=1)]
    return [hop, nap, no, fuse('giay', [giay]+t, pivot=(G[0],G[1]-.05,G[2]))]
EX, EY, EZ, ER = .0890, .2135, .212, .0765      # tâm mắt kính, tính từ khớp đầu của Tí (mét), khớp chapter-script.js
@P('kinhti')
def f():      # kính tròn của Tí, gốc ở khớp đầu. 'kinh' trong, 'giot' giọt nước đọng
    NG = 13
    def xoay(s, p): a = math.radians(s*NG); x, y, z = p; return (s*EX+x*math.cos(a)+z*math.sin(a), EY+y, EZ-.004-x*math.sin(a)+z*math.cos(a))
    vong = [cap(xoay(s,(ER*math.cos(t),ER*math.sin(t),0)), xoay(s,(ER*math.cos(t+.2618),ER*math.sin(t+.2618),0)), .0088) for s in (-1,1) for t in np.arange(24)*.2618]
    gong = nhe('gong', [(vong, Y('#4a90b4','#2f6888'), .42), (tube([(-.018,EY+.018,EZ+.014),(0,EY+.026,EZ+.018),(.018,EY+.018,EZ+.014)],.0085), Y('#4a90b4','#2f6888'), .5), ([tube([(*xoay(s,(s*ER,.014,0))[:3],),(s*.196,EY+.016,.130),(s*.214,EY+.018,.02)],.0075) for s in (-1,1)], '#3a7a9c', .4), ([ell(xoay(s,(s*(ER+.002),.014,.006)),.011,.011,.006) for s in (-1,1)], VANG, .4)])
    kinh = nhe('kinh', [([ell(xoay(s,(0,0,0)), ER-.004, ER-.004, .005, (0,s*NG,0)) for s in (-1,1)], '#d4eef8')], .7)
    r = random.Random(5); G = [xoay(s,(rr*math.cos(t),rr*math.sin(t),.007)) for s in (-1,1) for rr, t in ((.018,.4),(.040,1.3),(.052,2.4),(.034,3.4),(.055,4.3),(.030,5.2),(.058,.2),(.048,5.9))]
    giot = nhe('giot', [([ell(g, .0062+.0035*r.random(), .0080+.0045*r.random(), .0055) for g in G], lambda P, n: mix('#8cc8e8', '#ffffff', ss(n[:,1]*.5+n[:,0]*-.4+n[:,2]*.3, .1, .8)), .4)])
    return [gong, kinh, giot]
def bat(c0, c1, vien):
    than = nhe('bat', [(lathe(curve([(0,0),(.052,0),(.056,.010),(.060,.014),(.100,.040),(.124,.080),(.127,.088),(.120,.088),(.096,.046),(.058,.022),(0,.020)], 1), n=26), lambda P, n: np.where((P[:,0]*n[:,0]+P[:,2]*n[:,2] < -.002)[:,None] | ((n[:,1] > .75) & (P[:,1] > .012) & (P[:,1] < .05))[:,None], mix('#f4e4cc', '#fffaf0', ss(n[:,1], -.2, .8)), mix(c1, c0, ss(n[:,1]*.5+n[:,2]*.6, -.7, .6))), 1), (ring((0,.0875,0),.1235,.0052,n=22), vien, .3), ([ell((.1075*math.cos(a),.052,.1075*math.sin(a)),.011,.013,.011) for a in np.arange(10)*math.pi/5], '#fff2dc', .3)], 1)
    return [than]
@P('bat')
def f(): return bat('#f58c74', '#d8604c', '#fff2dc')      # bát nhựa san hô, miệng rộng 0,25
@P('batx')
def f(): return bat('#6cb0cc', '#3a7c9c', '#fff2dc')      # bát nhựa lam
def doidua(x=0, y=0, c='#c86a4c'): return [([cap((x+e*.0135,y+.021,-.118),(x+e*.019,y+.019,.128),.0068,.0090) for e in (-1,1)], lambda P, n: mix(c, '#ffe0b0', ss(P[:,2], .050, .058)*ss(-P[:,2], -.072, -.064)), .5)]
@P('dua')
def f():      # một đôi đũa gác trên gối sứ. Gốc: giữa, mặt quầy
    return [nhe('dua', doidua()+[(box((0,.007,-.085),.038,.007,.015,.006), Y('#8cc8dc','#4a8cac')), ([cap((e*.030,.010,-.085),(e*.041,.013,-.085),.010) for e in (-1,1)], '#fff6e2', .5)], .7)]
@P('ongdua')
def f():      # ống tre cắm đầy đũa, cao 0,26
    r = random.Random(3); D = [cap((.022*math.cos(a)*q,.03,.022*math.sin(a)*q),(.060*math.cos(a)*q,.235+r.uniform(-.015,.02),.060*math.sin(a)*q),.0062,.0085) for a, q in [(k*.57, .35+.65*((k*3)%4)/3) for k in range(16)]]
    return [nhe('ong', [(lathe([(0,0),(.056,0),(.060,.010),(.058,.060),(.062,.066),(.058,.072),(.058,.128),(.051,.128),(.050,.02),(0,.02)], n=22), lambda P, n: mix('#a8c46c', '#e0e8a0', ss(n[:,1]*.5+n[:,2]*.6, -.5, .8)), 1), (D, lambda P, n: mix('#ffe0b0', '#c86a4c', ss(P[:,1], .150, .158)), .42)])]
# ── mười vị khách ngồi sau quầy, chỉ thấy từ ngực trở lên
def khach(k, kieu, long_, mom, ao, phu):
    L = lambda P, n: mix(mix(long_, '#5a4a70', np.full(len(P), .22)), long_, ss(n[:,1]*.7+n[:,2]*.55, -.7, .5)); hy, R = .815, .158; x0 = ghe(k); S = 1+.05*math.sin(k*2.3)
    def V(p): return (x0+p[0]*S, p[1]*S, -2.34+p[2]*S)
    def E(c, r, rot=(0,0,0)): return ell(V(c), *(q*S for q in r), rot)
    def C(a, b, r, r1=None): return cap(V(a), V(b), r*S, None if r1 is None else r1*S)
    Q = [([C((0,.38,-.01),(0,.56,0),.135,.108)], Y(ao, mix(ao, '#4a4a78', np.array([.35]))[0] if 0 else ao), .7), ([E((0,hy,0),(R*1.04,R*.94,R*.90))], L, 1.0),
        ([C((s*.105,.60,.01),(s*.135,.52,.16),.042,.036) for s in (-1,1)], ao, .5), ([C((s*.130,.535,.19),(s*.100,.560,.26),.036,.038) for s in (-1,1)], long_, .5)]
    Q += [([E((s*.062,hy+.008,.128),(.036,.044,.018),(0,s*20,0)) for s in (-1,1)], '#fffdf8', .6), ([E((s*.061,hy+.006,.137),(.028,.036,.016),(0,s*20,0)) for s in (-1,1)], '#4a3040', .6), ([E((s*.061+.009,hy+.021,.152),(.0100,.0115,.005)) for s in (-1,1)]+[E((s*.061-.010,hy-.010,.1525),(.0050,.0055,.003)) for s in (-1,1)], '#ffffff', .35), ([E((s*.108,hy-.048,.104),(.026,.016,.012),(0,s*38,0)) for s in (-1,1)], '#f7a0a8', .4)]
    mui = lambda c, r=(.017,.012,.012), y=-.030, z=.158: ([E((0,hy+y,z),r)], c, .5); cuoi = lambda y=-.058, z=.152, c='#9a4a52': ([tube([V((-.026,hy+y+.008,z-.006)),V((-.012,hy+y-.003,z)),V((0,hy+y+.004,z+.002)),V((.012,hy+y-.003,z)),V((.026,hy+y+.008,z-.006))], .0042*S)], c, .4); mm = ([E((0,hy-.050,.118),(.062,.044,.046))], mom, .6)
    tai = lambda c, r, rot, col, c2=None, col2=None, r2=None: [([E((s*c[0],hy+c[1],c[2]), r, (0,0,-s*rot)) for s in (-1,1)], col, .6)]+([([E((s*c2[0],hy+c2[1],c2[2]), r2, (0,0,-s*rot)) for s in (-1,1)], col2, .5)] if c2 else [])
    if kieu == 'tho': Q += tai((.062,.215,-.01),(.034,.115,.022),8,L,(.063,.215,.010),HONG,(.018,.085,.012))+[mm, mui('#e8788c'), cuoi()]
    if kieu == 'trucgau': Q += tai((.118,.120,-.01),(.050,.050,.030),0,'#4c4658')+[([E((s*.066,hy+.000,.118),(.052,.060,.020),(0,s*22,s*24)) for s in (-1,1)], '#5c5670', .6), mm, mui('#4c4658'), cuoi()]
    if kieu == 'meo': Q += [([C((s*.085,hy+.100,-.005),(s*.118,hy+.195,-.005),.050,.010) for s in (-1,1)], L, .6), ([C((s*.088,hy+.112,.022),(s*.114,hy+.172,.018),.026,.006) for s in (-1,1)], HONG, .5), ([C((q*.030,hy+.118,.090),(q*.022,hy+.150,.050),.010,.006) for q in (-1,0,1)], '#c8783c', .4), mm, mui('#e8788c'), cuoi(), ([C((s*.075,hy-.040+.016*q,.140),(s*.150,hy-.034+.030*q,.105),.0030) for s in (-1,1) for q in (-1,1)], '#8a5a48', .3)]
    if kieu == 'lon': Q += [([C((s*.090,hy+.105,0),(s*.128,hy+.150,.045),.042,.014) for s in (-1,1)], L, .6), ([E((0,hy-.036,.150),(.046,.034,.028))], '#f490a4', .7), ([E((s*.016,hy-.036,.178),(.007,.011,.004)) for s in (-1,1)], '#b85a70', .4), cuoi(-.086,.138)]
    if kieu == 'cao': Q += [([C((s*.092,hy+.095,-.005),(s*.128,hy+.205,-.005),.052,.010) for s in (-1,1)], L, .6), ([C((s*.094,hy+.110,.022),(s*.123,hy+.178,.018),.027,.006) for s in (-1,1)], '#fff0dc', .5), ([E((s*.085,hy-.058,.088),(.066,.052,.052)) for s in (-1,1)], mom, .6), ([C((0,hy-.040,.125),(0,hy-.036,.166),.036,.014)], mom, .5), mui('#4a3040',y=-.032,z=.178), cuoi(-.070,.150)]
    if kieu == 'cuu': r = random.Random(7); Q += [([E((.135*math.cos(a),hy+.055+.095*math.sin(a),-.01),(.056,.054,.060)) for a in np.linspace(-.3,3.44,9)]+[E((.070*math.cos(a),hy+.145,.050+.02*math.sin(a*3)),(.050,.042,.045)) for a in np.linspace(0,3.14,4)], lambda P, n: mix('#e0d4dc', '#fffaf0', ss(n[:,1]*.6+n[:,2]*.5, -.5, .6)), .5)]+[([E((s*.172,hy+.012,.0),(.048,.024,.022),(0,0,-s*18)) for s in (-1,1)], long_, .5), mui('#c87a84'), cuoi()]
    if kieu == 'koala': Q += tai((.158,.085,-.01),(.072,.070,.034),0,L,(.158,.082,.018),'#f4dce4',(.046,.045,.014))+[([E((0,hy-.024,.150),(.024,.036,.022))], '#4c4658', .6), cuoi(-.074,.140)]
    if kieu == 'ga': Q += [([E((q*.030,hy+.160-abs(q)*.012,.0),(.020,.040,.016),(0,0,-q*24)) for q in (-1,0,1)], '#f0705c', .5), ([C((0,hy-.034,.130),(0,hy-.040,.190),.030,.008)], '#f59a3c', .6), ([E((0,hy-.064,.145),(.020,.010,.018))], '#d87a30', .4)]
    if kieu == 'voi': Q += tai((.190,.020,-.02),(.086,.104,.022),0,L,(.190,.018,.002),'#f8c8d4',(.058,.074,.012))+[([tube([V((0,hy-.030,.140)),V((.006,hy-.075,.182)),V((.020,hy-.120,.190)),V((.046,hy-.138,.196))], .032*S, .020*S)], L, .6), ([tube([V((-.058,hy-.070,.128)),V((-.044,hy-.084,.136)),V((-.030,hy-.082,.140))], .0042*S)], '#7a5a78', .4)]
    if kieu == 'cho': Q += [([C((s*.120,hy+.105,-.005),(s*.176,hy-.045,.010),.040,.046) for s in (-1,1)], phu, .6), ([E((.060,hy+.020,.108),(.058,.066,.030),(0,22,0))], phu, .6)]+[mm, mui('#4a3040',(.021,.015,.014)), cuoi()]; Q += [([E((s*.062,hy+.008,.134),(.036,.044,.018),(0,s*20,0)) for s in (-1,1)], '#fffdf8', .6)]
    if kieu in ('tho','lon','cuu'): Q += [([ring(V((0,.655,.0)),.098*S,.024*S,'y',n=14)], phu, .6), ([C((.05,.645,.09),(.07,.54,.115),.026,.022)], phu, .5)]
    elif kieu in ('koala','meo','voi'): Q += [([E((s*.034,.628,.108),(.032,.022,.014),(0,0,s*16)) for s in (-1,1)]+[E((0,.628,.116),(.013,.013,.011))], phu, .5)]
    elif kieu in ('ga','trucgau'): Q += [([E((0,.600-.055*q,.108+.018*q),(.010,.010,.006)) for q in range(2)], phu, .4), ([C((s*.07,.655,.055),(0,.610,.112),.016) for s in (-1,1)], phu, .5)]
    return nhe(f'k{k+1}', Q, .8, pivot=(x0,0,-2.34))
@P('khach', azim=0, elev=8)
def f(): return [khach(*q) for q in ((0,'tho','#fff4ec','#ffffff','#7cb8d8','#f2b84c'), (1,'trucgau','#fffaf2','#fffdf8','#f2b84c','#4a9478'), (2,'meo','#f4b06c','#fff4e2','#6cb0a0','#e8604c'), (3,'lon','#fbc4c8','#fbd0d0','#8c9cd8','#fff2dc'), (4,'cao','#ee8c50','#fff2e2','#4a88a6','#ffd85a'), (5,'cuu','#f6d8c0','#fbe6d4','#e88a7a','#5aa4b8'), (6,'koala','#a8b8d0','#dce4f0','#f6c65c','#e8604c'), (7,'ga','#ffdc6c','#ffe89c','#f29eb6','#fffaf0'), (8,'voi','#9cc4dc','#c8e0ec','#f0a06c','#3f78a8'), (9,'cho','#fbe8cc','#fffaf0','#6cb07c','#b87a54'))]
@P('xeday')
def f():      # xe đẩy bát thấp hai tầng, mặt trên cao 0,42, rộng 0,86 x 0,40
    return [nhe('xe', [([box((0,.405,0),.43,.015,.20,.010), box((0,.170,0),.40,.012,.18,.008)], wood('#eccb98','#d8a870',30,0)), ([cap((a*.39,.06,b*.165),(a*.39,.40,b*.165),.016) for a in (-1,1) for b in (-1,1)], '#c8875c', .5), ([box((0,.435,b*.192),.43,.018,.008,.006) for b in (-1,1)]+[box((a*.422,.435,0),.008,.018,.19,.006) for a in (-1,1)], '#c8875c'), ([cyl((a*.39,.040,b*.165-.014),(a*.39,.040,b*.165+.014),.040,n=14) for a in (-1,1) for b in (-1,1)], '#4a88a6', .8), ([tube([(.40,.41,b*.15),(.50,.52,b*.15)],.013) for b in (-1,1)]+[cap((.50,.52,-.17),(.50,.52,.17),.017)], '#4a88a6', .5), ([box((-.20+.20*k,.215,0),.075,.032,.10,.01) for k in range(3)], lambda P, n: np.where((np.abs(P[:,0]) < .1)[:,None], hexrgb('#f7b4b0'), hexrgb('#a4d0e0')))])]
@P('so10')
def f():      # số 1 tới 10 đứng sau bát lúc đếm. Gốc: giữa quầy
    C = ('#f0826c','#4a88a6','#eaa83c','#458a88','#e8749a'); out = []
    for i in range(10): x = ghe(i); o = chu(f'c{i+1}', str(i+1), .215, .020, (x,-.070,.012), C[i % 5]); out.append(fuse(f'n{i+1}', [nhe('dia', [(cyl((x,0,0),(x,0,.009),.138,n=24), C[i % 5], 1), (cyl((x,0,.004),(x,0,.013),.120,n=24), '#fffaf0', 1)]), o], pivot=(x,0,0)))
    return out
@P('bon')
def f():      # bồn rửa tay thấp: chậu men lam trên giá gỗ, vòi, bánh xà phòng. 'nuoc' dòng nước, 'mat' mặt nước. Gốc: giữa, mặt đất; miệng chậu cao 0,45
    CH = lambda P, n: mix('#3f86a8', '#8cc8dc', ss(n[:,1]*.5+n[:,2]*.6, -.6, .8)); w, d = .40, .185
    chau_ = nhe('chau', [([box((0,.285,0),w-.02,.012,d-.02,.01)]+[box((s*w,.365,0),.022,.090,d,.016) for s in (-1,1)]+[box((0,.365,s*d),w,.090,.022,.016) for s in (-1,1)], CH), ([cap((-w,.452,s*d),(w,.452,s*d),.024) for s in (-1,1)]+[cap((s*w,.452,-d),(s*w,.452,d),.024) for s in (-1,1)], KEM, .6), ([ell((-.28+.14*k,.365,d+.022),.030,.030,.006) for k in range(5)], '#fff2dc', .5), ([box((a*.34,.135,b*.13),.026,.135,.026,.006) for a in (-1,1) for b in (-1,1)]+[box((0,.262,0),.40,.016,.19,.006), box((0,.10,0),.34,.012,.13,.006)], '#d8a478'), ([cap((0,.44,-d-.045),(0,.66,-d-.045),.022), tube([(0,.66,-d-.045),(0,.690,-d-.02),(0,.690,-.085),(0,.665,-.060)],.019)], '#b4c8d4'), ([cap((-.045,.70,-d-.045),(.045,.70,-d-.045),.012), ball((-.050,.70,-d-.045),.017), ball((.050,.70,-d-.045),.017)], SAN, .5), (box((.335,.480,-.10),.060,.010,.045,.008), '#fff6e2'), (ell((.335,.503,-.10),.045,.020,.032), '#f7a8bc'), ([cyl((-.335,.470,-.11),(-.335,.560,-.11),.032,n=14), cap((-.335,.56,-.11),(-.335,.60,-.11),.010), cap((-.335,.60,-.11),(-.305,.60,-.085),.008)], '#8cd0c4', .7)])
    mat = nhe('mat', [(box((0,.395,0),w-.022,.004,d-.022,.002), '#a8e0f0')]); nuoc = nhe('nuoc', [(tube([(0,.668,-.058),(0,.56,-.052),(0,.40,-.050)],.011,.014), '#bfeaf8'), (ell((0,.402,-.05),.040,.008,.036), '#ffffff', .5)], pivot=(0,.668,-.058))
    return [chau_, mat, nuoc]
@P('bot')
def f():      # đám bọt xà phòng quanh hai bàn tay, rộng 0,22. Gốc: giữa đám bọt
    r = random.Random(11); B_ = [(r.uniform(-.085,.085), r.uniform(-.030,.040), r.uniform(-.045,.050), r.uniform(.020,.044)) for _ in range(26)]
    return [nhe('bot', [([ell((x,y,z),q,q*.95,q) for x,y,z,q in B_], lambda P, n: mix('#b8dcf0', '#ffffff', ss(n[:,1]*.7+n[:,2]*.5, -.5, .6)), .5), ([ell((x-q*.35,y+q*.45,z+q*.72),q*.16,q*.20,q*.10) for x,y,z,q in B_[::2]], '#ffffff', .3), ([ell((x+q*.3,y-q*.2,z+q*.90),q*.20,q*.10,q*.06) for x,y,z,q in B_[1::4]], '#f8d0e4', .3)])]
RN, HN = .47, .50
@P('noi')
def f():      # nồi đồng to, miệng rộng 0,94, cao 0,50. 'nuoc' mặt nước dùng, b1..b5 bong bóng sôi. Gốc: giữa đáy
    than = nhe('than', [(lathe(curve([(0,0),(.36,0),(.42,.05),(.455,.20),(RN-.01,.42),(RN,HN),(RN+.016,HN+.010),(RN+.004,HN+.020),(RN-.03,HN+.004),(RN-.045,.30),(0,.28)], 2), n=36), lambda P, n: mix(DONG(P, n), '#ffe0b8', ss(np.abs(np.sin(np.arctan2(P[:,2],P[:,0])*9+P[:,1]*20)), .97, 1)*.35), 1), ([ring((0,HN-.075,0),RN-.006,.012,n=30), ring((0,.065,0),.430,.012,n=28)], GOLD, .3), ([tube([(s*(RN-.004),HN-.11,-.10),(s*(RN+.075),HN-.10,-.075),(s*(RN+.085),HN-.10,.075),(s*(RN-.004),HN-.11,.10)],.019) for s in (-1,1)], GOLD, .6), ([ball((s*(RN+.002),HN-.11,q*.10),.030) for s in (-1,1) for q in (-1,1)], GOLD, .5)])
    def sup(P, n): a = nz3(P*np.array([1,0,1]), 9, 3); return mix(mix('#d8923c', '#f6c878', ss(a+n[:,2]*.2, -.4, .5)), '#fff0c0', ss(-np.hypot(P[:,0],P[:,2]), -.16, .0)*.35)
    nuoc = grid('nuoc', lambda U, V: np.stack([(1-V)*(RN-.02)*np.sin(U*2*np.pi), HN-.060+.010*np.sin(V*9)*np.cos(U*2*np.pi*3), (1-V)*(RN-.02)*np.cos(U*2*np.pi)], 1), 28, 6, sup); set_pivot(nuoc, (0,HN-.06,0))
    do_ = nhe('rau', [([ell((.20*math.cos(a)+.05,HN-.050,.17*math.sin(a)),.030,.010,.030) for a in (.5,2.2,3.9,5.3)], '#f08a3c', .5), ([ring((.24*math.cos(a),HN-.048,.24*math.sin(a)),.022,.008,n=8) for a in (1.3,3.0,4.6,6.0)], '#7cc05c', .2)], pivot=(0,HN-.05,0))
    out = [than, nuoc, do_]
    for k, (x, z, r) in enumerate(((-.16,.20,.060),(.10,.26,.048),(.24,.08,.055),(-.24,-.02,.046),(.02,.06,.066))): out.append(nhe(f'b{k+1}', [(ell((x,HN-.055,z),r,r*.72,r), lambda P, n: mix('#f0b460', '#fff6d8', ss(n[:,1]*.7+n[:,2]*.4, .1, .95))), (ell((x-r*.32,HN-.055+r*.52,z+r*.35),r*.22,r*.13,r*.16), '#ffffff', .5)], .7, pivot=(x,HN-.062,z)))
    return out
@P('muoi')
def f():      # muôi múc nước dùng cán dài. Gốc: chỗ tay cầm
    return [nhe('muoi', [(cap((0,.14,0),(0,-.30,0),.011,.010), GO), (cap((0,.11,0),(0,.15,0),.015), SAN), (lathe(curve([(0,0),(.045,.010),(.066,.045),(.060,.045),(.040,.016),(0,.010)], 2), (0,-.345,.045), n=20), metal('#c8d0dc','#ffffff','#8a98b0')), (cap((0,-.30,0),(0,-.305,.0),.014), '#9aa8bc', .5)])]
@P('guongtam', azim=0, elev=4)
def f():      # đám mây ý nghĩ: gương nhà tắm mờ hơi nước, vòi sen, vịt vàng. Gốc: đáy mây. Mặt quay +z
    may = [ell((x,y,0),r,r*.92,.045) for x,y,r in ((0,.34,.29),(-.27,.30,.19),(.27,.30,.19),(-.16,.50,.18),(.16,.51,.19),(-.14,.15,.17),(.15,.15,.17),(.36,.42,.12),(-.36,.42,.11))]
    nen = nhe('may', [(may, lambda P, n: mix('#dcecf8', '#ffffff', ss(n[:,1]*.6+n[:,2]*.6, -.3, .7)), .9), ([ell((-.26,-.02,0),.055,.045,.025), ell((-.34,-.10,0),.034,.028,.018)], '#ffffff', .6), ([box((x,y,.040),.062,.062,.004,.004) for x in (-.07,.07) for y in (.12,.56)], '#c4e4f0')])
    oval = lambda a, b: [(a*math.cos(t), b*math.sin(t)) for t in np.linspace(0,2*math.pi,29)[:-1]]
    guong = nhe('guong', [(extr(oval(.190,.225), .030, (0,.345,.050)), Y('#f6c65c','#d8983c')), (extr(oval(.162,.197), .008, (0,.345,.066)), lambda P, n: mix('#7cb8d8', '#c8e8f4', ss(P[:,1]+P[:,0]*.5, .2, .5))), (box((0,.100,.066),.20,.012,.035,.006), '#e2b886'), ([cyl((-.13,.112,.070),(-.13,.168,.070),.026,n=12), cap((-.135,.16,.070),(-.155,.235,.070),.007), cap((-.122,.16,.070),(-.108,.225,.070),.007)], '#8cd0c4', .6), ([ell((.120,.140,.078),.036,.026,.026), ball((.140,.178,.080),.021)], '#ffd84a', .7), (ell((.163,.175,.084),.010,.005,.008), '#f08a3c', .5), (ball((.147,.184,.098),.0035), MUC, .4)])
    mo = nhe('mo', [(extr(oval(.160,.195), .004, (0,.345,.073)), lambda P, n: mix('#eef6fa', '#ffffff', ss(nz3(P,16), -.2, .4))), ([tube([(-.055,.355,.077),(-.052,.380,.077)],.009), tube([(.055,.355,.077),(.052,.380,.077)],.009), tube([(.070*math.cos(t),.320+.050*math.sin(t),.077) for t in np.linspace(math.pi*1.12,math.pi*1.88,8)],.009)], '#7cb4d0', .5), ([cap((x,.24+y,.077),(x,.24+y-.035,.077),.006,.009) for x, y in ((-.09,.03),(.075,-.01),(.11,.09),(-.12,.12))], '#a4d4ea', .5)], pivot=(0,.345,.073))
    return [nen, guong, mo]
@P('matmi')
def f():      # bát mì nhỏ cho bé: nước dùng vàng, sợi mì, nửa quả trứng, chả cá xoáy hồng, hành, rong biển. Gốc: đáy bát, miệng rộng 0,23
    B_ = [(lathe(curve([(0,0),(.050,0),(.054,.012),(.094,.045),(.116,.090),(.110,.092),(0,.070)], 1), n=26), lambda P, n: np.where((np.abs(P[:,1]-.066) < .008)[:,None], hexrgb('#fff2dc'), mix('#3a7c9c', '#7cbcd4', ss(n[:,1]*.4+n[:,2]*.7, -.6, .7))), 1), (ring((0,.092,0),.112,.0055,n=22), KEM, .25), (cyl((0,.070,0),(0,.080,0),.107,n=28), '#f4bc6c', 1)]
    r = random.Random(4); B_ += [([ring((r.uniform(-.035,.035),.083+.004*(k%3),r.uniform(-.03,.04)),.030+.010*(k%4),.0072,n=11) for k in range(7)], '#ffe8a0', .15), (ell((-.056,.094,.030),.036,.022,.028,(0,20,8)), '#fffdf4'), (ell((-.056,.106,.033),.019,.012,.015,(0,20,8)), '#ffae3c'), (cyl((.046,.084,.046),(.050,.096,.052),.030,n=14), '#fffdf4', .9), (tube([(.050+.018*(1-t*.8)*math.cos(t*9),.0985,.053+.016*(1-t*.8)*math.sin(t*9)) for t in np.linspace(0,1,12)],.0036), '#f0709a', .4), ([ring((x,.094,z),(.009),.0040,n=6) for x,z in ((0,.066),(.014,.050),(-.012,.046),(.074,.012),(.060,-.006))], '#6cb84c', .15), (box((.022,.118,-.066),.032,.040,.004,.004,(12,0,-8)), '#3f6e5c')]
    return [nhe('bat', B_)]
@P('khay')
def f():      # khay gỗ 0,60 x 0,30
    return [nhe('khay', [(box((0,.008,0),.30,.008,.15,.006), wood('#e8b884','#d09a68',30,0)), ([cap((-.30,.020,s*.15),(.30,.020,s*.15),.013) for s in (-1,1)]+[cap((s*.30,.020,-.15),(s*.30,.020,.15),.013) for s in (-1,1)], '#c8875c', .5)])]
@P('tranh', azim=0, elev=4)
def f():      # bức tranh vẽ quán ramen, khung gỗ sáng, góc dưới phải có ngôi sao bút chì. Mặt quay +z, gốc: giữa tranh, rộng 0,56
    w, h, z = .25, .19, .012; X = lambda pts, c, k=0, d=.003: (extr(pts, d, (0,0,z+.0022*k)), c, .5); R = lambda a, b, c, d: [(a,c),(b,c),(b,d),(a,d)]
    L = [([box((0,s*(h+.022),0),w+.044,.022,.016,.006) for s in (-1,1)]+[box((s*(w+.022),0,0),.022,h,.016,.006) for s in (-1,1)], Y('#f0c890','#c8955c')), X(R(-w,w,-h,h),'#fff8e6',-4,.006), X(R(-w+.012,w-.012,-.02,h-.012),lambda P, n: mix('#fff2dc','#b4dcee',ss(P[:,1]+nz3(P,14)*.02,.0,.16)),-1), X(R(-w+.012,w-.012,-h+.012,-.115),'#e8dcb8',-1), ([ell((-.20,.02,z),.050,.062,.003), ell((-.175,-.03,z),.040,.05,.003)], '#f4a860'), ([ell((.21,.03,z),.036,.060,.003)], '#e88a5c'),
        X([(-.175,.040),(.175,.040),(.135,.090),(-.135,.090)],'#6ca4be',1), X(R(-.150,.150,-.115,.042),'#ffe6bc',0), X(R(-.155,-.143,-.118,.042),'#b87a54',2), X(R(.143,.155,-.118,.042),'#b87a54',2), *[X(R(-.140+.056*k,-.089+.056*k,-.005,.040),('#3f78a8','#5a98c0')[k%2],2) for k in range(5)], X(R(-.140,.140,-.085,-.050),'#5aa4a0',2), X(R(-.146,.146,-.052,-.042),'#e8c090',3),
        X([(.050*math.cos(a),.125+.045*math.sin(a)) for a in np.linspace(math.pi,2*math.pi,11)],'#ee705c',2), (tube([(-.030+.060*t,.131+.007*math.sin(t*16),z+.006) for t in np.linspace(0,1,12)],.0042), '#ffdc8a', .3), ([cap((.0+e*.008,.135,z+.007),(.052+e*.008,.165,z+.007),.0022) for e in (-1,1)], '#a8503c', .3), *[(tube([(q*.022+.006*math.sin(t*6),.142+.030*t,z+.004) for t in np.linspace(0,1,6)],.0030), '#ffffff', .3) for q in (-1,0)],
        ([ell((s*.168,.020,z+.005),.013,.017,.004) for s in (-1,1)], '#f0705c', .5), ([ell((-.10+.05*k,-.030,z+.006),.013,.014,.004) for k in range(5) if k != 2], lambda P, n: mix('#f4b06c','#fff4ec',ss(np.sin(P[:,0]*70),-.2,.2)), .5), ([ell((.0,-.018,z+.007),.014,.016,.004)], '#f8d6bc', .5), ([cap((0,-.040,z+.004),(0,-.046,z+.004),.016)], '#3f6eb0', .4),
        ([cap(a, b, .0016) for a, b in [((-.175,.040,z+.006),(-.135,.090,z+.006)),((-.135,.090,z+.006),(.135,.090,z+.006)),((.135,.090,z+.006),(.175,.040,z+.006)),((.175,.040,z+.006),(-.175,.040,z+.006)),((-.15,-.117,z+.006),(.15,-.117,z+.006))]], '#6a6478', .3)]
    sx, sy, sr = .205, -.148, .026; S_ = [(sx+(sr if k%2==0 else sr*.45)*math.sin(k*math.pi/5), sy+(sr if k%2==0 else sr*.45)*math.cos(k*math.pi/5), z+.006) for k in range(10)]
    L += [([cap(S_[k], S_[(k+1)%10], .0028) for k in range(10)], '#5c5670', .3), ([cap((sx-.012+.006*k,sy-.008,z+.004),(sx-.004+.006*k,sy+.010,z+.004),.0010) for k in range(3)], '#8a84a0', .3)]
    return [nhe('tranh', L, .6)]
@P('khan')
def f():      # khăn lau kính vàng mềm, rộng 0,13. Gốc: giữa
    o = grid('khan', lambda U, V: np.stack([(U-.5)*.135, (V-.5)*.115+.006*np.sin(U*9), .010*np.sin(U*8+V*5)+.006*np.sin(V*11)], 1), 11, 9, lambda P, n: np.where((np.minimum(.0675-np.abs(P[:,0]), .0575-np.abs(P[:,1]))<.009)[:,None], hexrgb('#fffaf0'), hexrgb('#ffd468')), wrap=False)
    sol = o.modifiers.new('s','SOLIDIFY'); sol.thickness = .010; activate(o); bpy.ops.object.modifier_apply(modifier='s'); return [o]
P.run()
