# đồ vật chương 3: chai có bản đồ, ống nhòm, thuyền ba ghế, phao vịt, dây, thủy thủ gỗ, dừa vàng, dừa uống, xe kéo, bánh lái chọn số chuyến, dấu X, hố cát, cánh tay Dẻo, tờ luật, vệt sóng
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
from chu3d import chu
import claylib
P = Props('/home/user/book/ch03/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, NGOC, GO, GODAM = '#fffaf0', '#f0826c', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#a8785c'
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
def van(c0, c1, f=26, ax=1): return lambda P, n: mix(c0, c1, ss(np.sin(P[:,ax]*f+nz3(P*np.array([3,1,3]), 2)*1.2)+n[:,1]*.6, -.8, .9))

@P('chai')
def f():      # chai thủy tinh xanh nằm ngang theo x, nút bấc ở đầu +x, trong có cuộn giấy; gốc ở giữa thân
    pr = [(0,-.15),(.055,-.15),(.066,-.135),(.068,.03),(.055,.075),(.026,.11),(.024,.165),(.031,.168),(.031,.185),(.0,.185)]
    ch = nhe('glassy', [(lathe(curve(pr, 2), (0,0,0), (0,0,-90), n=20), '#8cd8cc')], 1); gi = nhe('giay', [(cap((-.11,0,0), (.05,0,0), .036), '#fbe8bc'), (ring((-.03,0,0), .038, .007, axis='x', n=12), SAN)], .5); nut = nhe('nut', [(cap((.165,0,0), (.215,0,0), .024, .028), '#c49464')], .5)
    return [gi, nut, ch]
@P('bando')
def f():      # bản đồ mở: đường chấm tới dấu X, ba cây dừa; gốc giữa
    us, ws = list(np.linspace(0,1,17)), list(np.linspace(0,1,9)); ham = lambda U, W: np.stack([(U-.5)*.44, (W-.5)*.30+.010*np.sin(U*9), .030*np.cos((U-.5)*5.2)-.022+.012*np.maximum(0,np.abs(U-.5)*2-.8)*5], 1)
    g = lambda P, n: mix('#fbe6b4', '#f0cc88', ss(np.maximum(np.abs(P[:,0])/.22, np.abs(P[:,1])/.15), .72, 1.05)); O = [grid('a', ham, us, ws, g, wrap=False, jitter=.01), grid('b', ham, us, ws, '#e8c890', wrap=False, flip=True, jitter=0)]
    zf = lambda x: .030*math.cos(x/.44*5.2)-.022+.004
    pts = [(-.17+.032*k, -.085+.055*math.sin(k*.75)) for k in range(8)]; O.append(nhe('c', [([box((x,y,zf(x)), .010,.0045,.003,.001,(0,0,35*math.cos(k*.75))) for k, (x, y) in enumerate(pts)], '#8e6656'), ([box((.125,-.012,zf(.125)), .032,.0075,.004,.002,(0,0,q)) for q in (45,-45)], '#e0503c'), ([cap((.085+.03*k,.045,zf(.1)), (.092+.03*k,.085+.008*(k%2),zf(.1)), .0045) for k in range(3)], '#a8785c'), ([ell((.092+.03*k+.011*q,.092+.008*(k%2)-.003*abs(q),zf(.1)+.002), .013,.005,.004,(0,0,-q*32)) for k in range(3) for q in (-1,1)], '#4a9c64'), ([tube([(-.17+.05*t,.10-.03*j+.006*math.sin(t*9),zf(-.15)) for t in np.linspace(0,2,9)], .0035) for j in range(2)], '#6cb4d8')], .4)); return fuse('bando', O)
@P('ongnhom')
def f():      # ống nhòm: đầu nhỏ (mắt) ở gốc, đầu to ở +z
    return nhe('ongnhom', [(cyl((0,0,0), (0,0,.10), .030, .032, n=20), '#4a88a6'), (cyl((0,0,.08), (0,0,.19), .040, .042, n=20), '#5aa4c0'), (cyl((0,0,.17), (0,0,.29), .052, .060, n=22), '#4a88a6'), ([cyl((0,0,z), (0,0,z+.018), r, n=22) for z, r in ((-.004,.036),(.085,.046),(.172,.058),(.278,.068))], VANG), (cyl((0,0,.294), (0,0,.299), .054, n=20), '#c8f0f8'), (cyl((0,0,-.007), (0,0,-.004), .026, n=16), '#c8f0f8')], .8)

# ── thuyền: mũi ở +x, đáy ở y 0, sàn .18, mặt ghế .32, mạn .46. Ghế ở x -.68, 0, .68
XS = np.linspace(-1.36, 1.36, 25)
def beam(x): t = abs(x)/1.36; return .385*(1-t**3.2)**.62 if t < 1 else 0
def man(x): t = abs(x)/1.36; return .45+.20*t**2.6
def day_(x): t = abs(x)/1.36; return .015+.24*t**4
@P('thuyen')
def f():
    vs = list(np.linspace(0, 1, 23)); n = len(XS)
    def vo(lui, y0, len_=1.0):      # mặt cắt chữ U: v 0 mạn trái .. 1 mạn phải
        def ham(U, V):
            x = (U-.5)*2.72*len_; t = np.clip(np.abs(x)/1.36, 0, .999); b = np.maximum(.012, .385*(1-t**3.2)**.62-lui); top = .45+.20*t**2.6; bot = np.maximum(.015+.24*t**4, y0); a = (V-.5)*2; s = np.sign(a)*np.abs(a)**.72; h = np.abs(a)**2.6; return np.stack([x, bot+(top-bot)*h, b*np.clip(s, -1, 1)], 1)
        return ham
    ngoai = lambda P, m: np.where((P[:,1] > .45+.20*(np.abs(P[:,0])/1.36)**2.6-.085)[:,None], hexrgb('#fff4e0'), np.where((P[:,1] > .45+.20*(np.abs(P[:,0])/1.36)**2.6-.125)[:,None], hexrgb(VANG), np.where((P[:,1] < .15+.30*(np.abs(P[:,0])/1.36)**3)[:,None], mix('#33709a', '#4f9cc0', ss(m[:,1]*.5+m[:,2]*.6, -.5, .7)), mix('#d8604c', '#f4917a', ss(m[:,1]*.5+m[:,2]*.6, -.5, .7)))))
    us = list(np.linspace(0,1,29))
    huong = lambda ob: (lambda co, nn: float(np.sum(nn[:,2]*co[:,2]+nn[:,1]*(co[:,1]-.4))) > 0)(K(V(ob)), K(N(ob)))
    def mot(ten, ham, mau, ra):      # chỉ một mặt, quay đúng phía
        o = grid(ten, ham, us, vs, mau, wrap=False, jitter=.01); return o if huong(o) == ra else grid(ten, ham, us, vs, mau, wrap=False, jitter=.01, flip=True)
    A = mot('ng', vo(0, 0), ngoai, True); I = mot('tr', vo(.030, .10, .955), lambda P, m: mix('#c89464', '#eac694', ss(np.sin(P[:,1]*70)*.4+m[:,1], -.2, 1.0)), False)
    vien = [([tube([(x, man(x)+.008, s*max(.010, beam(x)-.012)) for x in XS], .024) for s in (-1,1)], '#e0ac74')]
    san = [(extr([(x, s*max(.01,beam(x)*.68)) for s, L in ((1, XS[3:-3]), (-1, XS[3:-3][::-1])) for x in L], .02, (0,.20,0), (90,0,0)), van('#d0a070', '#ecc898', 60, 2))]
    ghe = [(box((x,.302,0), .115,.018,beam(x)*.80,.008), van('#5aa4c0', '#8cccd8', 40, 2)) for x in (-.68,0,.68)]+[([box((x,.23,s*.16), .075,.055,.016,.004) for x in (-.68,0,.68) for s in (-1,1)], '#d0a070')]
    mui = [([cap((s*1.34,.40,0), (s*1.43,.76,0), .045, .034) for s in (-1,1)], '#e0ac74'), ([ball((s*1.435,.785,0), .050) for s in (-1,1)], VANG)]
    mat = [([ell((1.02,.44,s*.262), .062,.062,.018,(0,s*-34,0)) for s in (-1,1)], '#fffdf6'), ([ell((1.035,.438,s*.266), .030,.034,.018,(0,s*-34,0)) for s in (-1,1)], '#3a3048')]
    return fuse('thuyen', [A, I, nhe('v', vien+mui, .5), nhe('s', san+ghe, .8), nhe('m', mat, .5)])
@P('phao')
def f():      # phao vịt: đầu vịt ở +x, đuôi -x, tâm vòng ở gốc, lỗ rộng .19
    R = .30; vg = lambda P, n: mix(mix('#f2a838', '#ffd75c', ss(n[:,1]+n[:,2]*.4, -.7, .5)), '#fff2a8', ss(n[:,1]*.7+n[:,2]*.5, .72, .98)*.7)
    b = sculpt('phao', [([ring((0,0,0), R, .115, n=28), ell((-R-.11,.10,0), .10,.075,.075,(0,0,-38)), cap((R+.01,.06,0), (R+.05,.30,0), .080, .070), ell((R+.07,.40,0), .128,.120,.118)]+[ell((-.06,.07,s*(R+.075)), .15,.060,.045,(0,0,-10)) for s in (-1,1)], vg)], .0125, tris_max=2200, clay_amp=0, ao=.25)
    d = nhe('d', [(ell((R+.205,.375,0), .078,.030,.062), '#f0826c'), (ell((R+.195,.352,0), .064,.020,.050), '#d86450'), ([ell((R+.135,.435,s*.075), .030,.036,.024) for s in (-1,1)], '#fffdf6'), ([ell((R+.150,.436,s*.088), .016,.021,.016) for s in (-1,1)], '#3a3048'), ([ell((R+.04,.515,0), .045,.018,.018,(0,0,40)), ell((R+.02,.505,0), .040,.016,.016,(0,0,10))], '#ffc84a'), (cyl((-.19,.105,.205), (-.20,.150,.215), .018, n=10), KEM), (ell((R-.02,.02,0), .02), SAN)], .5); no = nhe('no', [([ell((R+.02,.235,.09+0*s), .02) for s in (1,)]+[ell((R+.030+s*.052,.232,.088), .048,.034,.022,(0,0,s*18)) for s in (-1,1)], '#4a88a6')], .5)
    return fuse('phao', [b, d, no])
@P('dayt')
def f():      # sợi dây dài 1 m theo +z, võng nhẹ
    return nhe('dayt', [(tube([(0,-.10*math.sin(math.pi*t),t) for t in np.linspace(0,1,13)], .014), '#f4e0b0')], .5)
@P('linh')
def f():      # thủy thủ gỗ: con ki tiện tròn, áo sọc, mũ thủy thủ, má hồng; gốc giữa đáy, cao .52
    than = lambda P, n: np.where((P[:,1] < .055)[:,None], hexrgb('#8e6656'), np.where((P[:,1] < .145)[:,None], hexrgb('#3f84a8'), np.where((((P[:,1]-.145)/.024 % 2) < 1)[:,None], hexrgb('#fffaf0'), hexrgb('#5a9cc0'))))
    b = nhe('b', [(lathe(curve([(0,0),(.098,0),(.110,.02),(.112,.08),(.104,.16),(.080,.24),(.055,.275)], 3), n=22), than), (ell((0,.352,0), .100,.098,.096), lambda P, n: mix('#e0ac78', '#f8d8b0', ss(n[:,1]*.5+n[:,2]*.6, -.5, .8))), ([ell((s*.112,.190,.010), .026,.062,.028,(0,0,s*14)) for s in (-1,1)], '#fffaf0'), ([ell((s*.130,.128,.014), .024) for s in (-1,1)], '#f0c898')], .75)
    m = nhe('m', [([ell((s*.036,.362,.089), .0115,.0150,.008) for s in (-1,1)], '#3a3048'), ([ell((s*.062,.330,.080), .016,.011,.008) for s in (-1,1)], '#f29eb6'), (tube([(-.026,.334,.095),(-.012,.323,.098),(.012,.323,.098),(.026,.334,.095)], .0050), '#a8503c'), (cyl((0,.425,0), (0,.462,0), .080, .092, n=20), KEM), (cyl((0,.418,0), (0,.434,0), .086, n=20), LAM), (ell((0,.462,0), .092,.018,.092), KEM), (ell((0,.485,0), .020), SAN), ([ell((s*.026,.258,.066), .030,.018,.013,(0,0,s*-24)) for s in (-1,1)], SAN)], .55)
    return fuse('linh', [b, m])
@P('dua')
def f():      # quả dừa vàng óng, gốc ở tâm, bán kính .16
    vang = lambda P, n: mix(mix('#d8902c', '#ffc648', ss(n[:,1]*.7+n[:,2]*.5, -.8, .5)), '#fff2b0', ss(n@np.array([-.35,.70,.62]), .86, .985))
    a = nhe('a', [([ell((0,0,0), .160,.150,.156)], vang), ([ell((.0,.118,.0), .060,.040,.060)], '#a8783c'), ([ell((.026*math.cos(t),.146,.026*math.sin(t)), .030,.012,.018,(0,-math.degrees(t),18)) for t in (.3,2.4,4.5)], '#7cb85c'), ([ell((-.030+.030*k,.062-.034*(k%2),.140+.004*(k%2)), .0135,.0135,.008) for k in range(3)], '#8e5c34')], .8); return a
@P('uong')
def f():      # quả dừa mở nắp có ống hút và dù giấy; gốc giữa đáy
    return nhe('uong', [(lathe(curve([(0,0),(.085,.006),(.132,.07),(.136,.13),(.112,.185),(.098,.19),(.090,.176),(0,.172)], 2), n=22), lambda P, n: np.where((P[:,1] > .171)[:,None], hexrgb('#fffaf0'), mix('#d8902c', '#ffcc54', ss(n[:,1]*.5+n[:,2]*.7, -.6, .7)))), (ell((0,.174,0), .086,.006,.086), '#e8f8f0'), ([cap((.03,.13,.02), (.055,.33,.035), .011), cap((.055,.33,.035), (.012,.362,.095), .011)], SAN), (cap((-.05,.13,0), (-.082,.33,0), .005), '#c49464'), (cyl((-.082,.31,0), (-.090,.355,0), .085, .006, n=10), lambda P, n: np.where((np.sin(np.arctan2(P[:,2],P[:,0]+.082)*5) > 0)[:,None], hexrgb('#f29eb6'), hexrgb('#fffaf0')))], .7)
@P('xekeo')
def f():      # xe kéo nhỏ: thùng rộng .60 x .46, đáy .20, càng kéo về -x; gốc giữa trên đất
    s = [(box((0,.200,0), .33,.018,.25,.006), van('#d8a474', '#f0cc9c', 40, 2)), ([box((0,.275,q*.245), .33,.060,.014,.006) for q in (-1,1)]+[box((q*.325,.275,0), .014,.060,.245,.006) for q in (-1,1)], '#5aa4c0'), ([box((0,.337,q*.245), .345,.012,.022,.005) for q in (-1,1)]+[box((q*.325,.337,0), .022,.012,.255,.005) for q in (-1,1)], KEM), ([tube([(-.30,.20,q*.18), (-.52,.24,q*.15), (-.72,.40,q*.13)], .016) for q in (-1,1)]+[cap((-.72,.40,-.15), (-.72,.40,.15), .018)], GO)]
    b = nhe('thung', s, .6); O = [b]
    w = nhe('banh', [([ring((0,0,q*.300), .125, .024, axis='z', n=18) for q in (-1,1)], '#f0826c'), ([box((0,0,q*.300), .110,.014,.012,.004,(0,0,a)) for q in (-1,1) for a in (0,60,120)], KEM), ([cyl((0,0,q*.282), (0,0,q*.325), .034, n=12) for q in (-1,1)]+[cap((0,0,-.30), (0,0,.30), .014)], VANG)], .6)
    w.data.transform(Matrix.Translation(Vector(B((.02,.149,0))))); w.data.update(); set_pivot(w, (.02,.149,0)); O.append(w); return O
@P('banhlai')
def f():      # cần chọn số chuyến: mặt số 1..6 trên cọc gỗ, 'banh' bánh lái có một cần dài đỏ chỉ số. tâm xoay (0,.80,.10)
    cy = .80; so = lambda k: (.355*math.sin(math.radians(60*(k-1))), cy+.355*math.cos(math.radians(60*(k-1))))
    nen = nhe('nen', [(cap((0,0,-.03), (0,.62,-.03), .050), '#c49464'), (box((0,.02,-.03), .22,.03,.13,.01), '#c49464'), (cyl((0,cy,-.02), (0,cy,.018), .478, n=36), '#4a88a6'), (cyl((0,cy,.014), (0,cy,.026), .445, n=36), '#fff6e2'), ([cyl((so(k)[0],so(k)[1],.022), (so(k)[0],so(k)[1],.034), .080, n=18) for k in range(1,7)], '#fbdca0')], 1)
    O = [fuse('nen', [nen]+[chu(f's{k}', str(k), .125, .012, (so(k)[0], so(k)[1]-.045, .036), '#c85440') for k in range(1,7)])]
    b = nhe('banh', [(ring((0,0,.04), .185, .024, axis='z', n=24), '#d0986c'), ([cap((0,0,.04), (.245*math.sin(a),.245*math.cos(a),.04), .015, .019) for a in np.radians([60,120,180,240,300])], '#d0986c'), ([cap((0,0,.045), (0,.225,.045), .024, .024)], SAN), (extr([(-.052,0),(.052,0),(0,.085)], .034, (0,.205,.045)), SAN), (cyl((0,0,.0), (0,0,.085), .052, n=18), VANG)], .7)
    b.data.transform(Matrix.Translation(Vector(B((0,cy,.02))))); b.data.update(); set_pivot(b, (0,cy,.02)); O.append(b); return O
@P('daux')
def f():      # dấu X to vẽ trên cát, nằm phẳng
    c = lambda P, n: mix('#d05a44', '#f0806a', ss(nz3(P, 9), -.5, .6)); return nhe('daux', [([box((0,.012,0), .46,.014,.075,.012,(0,q,0)) for q in (45,-45)], c), ([ell((x*.62,.004,z*.62), .10,.018,.06,(0,q,0)) for x, z, q in ((.62,.55,-45),(-.6,.6,45),(.6,-.62,45),(-.62,-.58,-45))], '#ecd09c')], .7)
@P('ho')
def f():      # hố cát: lòng tối, vành cát đắp cao; gốc trên mặt cát
    r = random.Random(3) if 'random' in globals() else __import__('random').Random(3)
    vanh = nhe('vanh', [([ell((.245*math.cos(a), .012+.018*r.random(), .205*math.sin(a)), .088+.02*r.random(), .055+.022*r.random(), .072, (0,-math.degrees(a),0)) for a in np.linspace(0,6.283,15)[:-1]], lambda P, n: mix('#dcb884', '#fbe8c0', ss(n[:,1]*.7+n[:,2]*.2+nz3(P,14)*.15, -.2, .9)))], .55); long_ = nhe('long', [(ell((0,.012,0), .235,.012,.195), lambda P, n: mix('#6e5448', '#a88464', ss(np.hypot(P[:,0]/.235,P[:,2]/.195), .55, 1.0)))], .9); return fuse('ho', [vanh, long_])
@P('taydeo')
def f():      # tay Dẻo chui từ hố: 'doc' đoạn thẳng cao 1 m (kéo giãn), 'ban' khuỷu cong và bàn tay ngả về +x, tâm ở khuỷu
    den = lambda P, n: mix(mix('#322f39', '#4a4652', ss(n[:,1]*.6+n[:,2]*.5, -.2, 1.0)), '#f2f0f4', ss(n@np.array([-.45,.45,.77]), .955, .99)*.4)
    d = nhe('doc', [(cap((0,-.1,0), (0,1.0,0), .034), den)], .7, pivot=(0,0,0))
    b = nhe('ban', [(tube([(0,-.01,0),(.012,.07,0),(.06,.125,0),(.13,.140,0),(.20,.125,0),(.245,.085,0)], .034), den), ([ell((.268,.045,0), .066,.056,.064), ring((.232,.092,0), .036, .012, axis='x', n=12)]+[cap((.285,.040,q*.034), (.316,-.036,q*.044), .022) for q in (-1,0,1)]+[cap((.240,.045,.045), (.222,-.018,.066), .021)], lambda P, n: mix('#e4dfe8', '#fffdf8', ss(n[:,1]*.6+n[:,2]*.5, -.6, .6)))], .8, pivot=(0,0,0)); return [d, b]
@P('toluat')
def f():      # tờ "Luật Biển" dài: 'giay' (tâm ở mép trên), 'net' nét kí lượn sóng (tâm ở đầu nét), cao .78
    H, WW = .78, .40; us, ws = list(np.linspace(0,1,9)), list(np.linspace(0,1,17)); ham = lambda U, V: np.stack([(U-.5)*WW, -V*H, .016*np.sin(V*7)], 1); g = lambda P, n: mix('#fff8e6', '#f6dfae', ss(np.maximum(np.abs(P[:,0])/(WW/2), np.abs(P[:,1]+H/2)/(H/2)), .80, 1.05))
    a = fuse('giay', [grid('a', ham, us, ws, g, wrap=False, flip=True, jitter=0), grid('b', ham, us, ws, '#f0dcb0', wrap=False, jitter=0), nhe('c', [(cap((-WW/2-.03,.008,0), (WW/2+.03,.008,0), .018), '#c49464'), ([ball((s*(WW/2+.04),.008,0), .026) for s in (-1,1)], VANG), ([cap((-WW/2,-H,.004), (WW/2,-H,.004), .014)], '#c49464')], .5), chu('t', 'Luật Biển', .060, .006, (0,-.085,.016), '#3f84a8')])
    set_pivot(a, (0,0,0)); y0 = .125; L = H-y0-.05
    net = nhe('net', [(tube([(.125*math.sin(t*math.pi*7)*(1-.25*t), -y0-L*t, .016*math.sin((y0+L*t)/H*7)+.014) for t in np.linspace(0,1,64)], .0115), '#d8503c')], .45, pivot=(0,-y0,0)); return [a, net]
@P('vetsong')
def f():      # vệt sóng dẫn đường: những vạch bọt theo vòng thuyền đi. Đường này chép từ VONG trong chapter-script.js; gốc giữa khu b
    V_ = VONG = [(-2.15,-.50),(-.75,-.36),(.75,-.36),(2.15,-.50),(2.92,-1.22),(2.10,-2.00),(.70,-2.10),(-.70,-2.10),(-2.10,-2.00),(-2.92,-1.22)]; n = len(V_); cr = lambda a, b, c, d, t: .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3); q = lambda u: [cr(V_[(int(u)-1)%n][j], V_[int(u)%n][j], V_[(int(u)+1)%n][j], V_[(int(u)+2)%n][j], u-int(u)) for j in (0,1)]
    pr = []; m = 44
    for k in range(m):
        a = [q((k+.62*t)/m*n % n) for t in np.linspace(0,1,4)]; pr.append(tube([(x,.004,z) for x, z in a], .030))
    o = nhe('vetsong', [(pr, '#ffffff')], .4); co = K(V(o)); co[:,1] *= .30; setV(o, KB(co)); return o
@P('muc')
def f():      # mũi tên bọt sóng: chỗ đặt ngón tay; hướng +z không quan trọng
    return nhe('muc', [(ring((0,0,0), .20, .026, n=22), '#fffdf6'), (ell((0,.0,0), .12,.02,.12), VANG), ([ell((.0,.02,.0), .05,.03,.05)], '#fffdf6')], .5)
P.run()
