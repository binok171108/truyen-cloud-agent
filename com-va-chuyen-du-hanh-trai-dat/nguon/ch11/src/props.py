# đồ vật chương 11. Bọ ba thuỳ: đầu về +z. Ốc anh vũ vỏ thẳng: thân nằm dọc trục x, đầu về -x, mặt cắt quay về +z, gốc ở tâm miệng vỏ
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
import hinh as H
P = Props('/home/user/book/ch11/src/_raw/props')
DEN = '#43324f'; BLUE = lambda P, n: mix('#2f6ea8', '#8cc8ec', ss(n[:,1]+n[:,2]*.3, -.4, 1.0)); BRASS = lambda P, n: mix('#d08a34', '#ffe08c', ss(n[:,1]+n[:,2]*.3, -.4, .9))
def m3(a, b, c): return lambda P, n: mix(mix(a, b, ss(n[:,1]+n[:,2]*.2, -.7, .35)), c, ss(n[:,1]*.9+n[:,2]*.35, .55, 1.1))
def tam(name, V_, F_, col, pivot=None):      # lưới tự vẽ
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def kin(name, V_, F_, col, pivot=None):      # như tam nhưng chỉnh mặt quay ra ngoài (khối kín)
    ob = tam(name, V_, F_, col, None); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free(); paint(ob, col, ao=0, jitter=0, light=0)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def mat_(c, r, d=(0,.25,1)):
    d = np.array(d, float); d /= np.linalg.norm(d); c = np.array(c, float); u = np.array([-.34,.42,0])*r
    return [(ball(tuple(c), r), '#fffaf0'), (ball(tuple(c+d*r*.46), r*.74), DEN), (ball(tuple(c+d*r*.93+u*.85), r*.25), '#ffffff')]
# ───── ốc anh vũ vỏ thẳng, dài hơn ba mét
LV = 2.40; RV = lambda x: .345*(1-x/LV)+.030; XB = [.62,.86,1.09,1.31,1.52,1.72,1.91,2.09]      # tám vách ngăn
def VOC(P, n): x = P[:,0]; g = np.arctan2(P[:,1], P[:,2]); v = np.sin(x*15+1.5*np.sin(g*3)+nz3(P,3)*.7); c = mix('#fff4dc', '#e0704c', ss(v, .05, .45)); c = mix(c, '#a8405c', ss(v, .75, 1.0)*.6); return mix(c, '#8c6cb4', ss(-P[:,1]/np.maximum(.05, RV(x))+.1*v, .55, 1.0)*.35)
def ongnua(name, x0, x1, a0, a1, k, day, col, nx=14, na=14, pivot=(0,0,0)):      # nửa chiếc nón có bề dày
    V_ = []; xs = np.linspace(x0, x1, nx+1); gs = np.radians(np.linspace(a0, a1, na+1)); m = na+1
    for s in (1, 0):
        for x in xs:
            for g in gs: q = RV(x)*k-(0 if s else min(day, RV(x)*.5)); V_.append((x, q*math.sin(g), q*math.cos(g)))
    N_ = (nx+1)*m; I = lambda s, i, j: (0 if s else N_)+i*m+j; F_ = [(I(s,i,j), I(s,i+1,j), I(s,i+1,j+1), I(s,i,j+1)) for s in (1,0) for i in range(nx) for j in range(na)]
    F_ += [(I(1,i,j), I(1,i+1,j), I(0,i+1,j), I(0,i,j)) for i in range(nx) for j in (0, na)]+[(I(1,i,j), I(1,i,j+1), I(0,i,j+1), I(0,i,j)) for i in (0, nx) for j in range(na)]
    return kin(name, V_, F_, col, pivot)
@P('oc')
def f():      # nút: vo (nửa sau), nap (nửa trước, xoay quanh trục x là mở), b1..b8 lòng từng buồng, vach, dau, tua1..tua8
    out = [ongnua('vo', 0, LV, 90, 270, .965, .022, VOC, 24, 14), ongnua('nap', 0, LV, -91, 91, 1.0, .018, VOC, 24, 16)]
    MB = ['#ffb4a4','#ffd48c','#fff0a0','#bcecb0','#a0e6e0','#a8ccf8','#ccb8f8','#f8bce4']; xs = XB+[LV-.10]
    for k in range(8):      # lòng buồng: nửa nón mỏng màu xà cừ
        c = MB[k]; out.append(ongnua(f'b{k+1}', xs[k]+.012, xs[k+1]-.006, 92, 268, .875, .012, lambda P, n, c=c: mix(c, '#ffffff', ss(P[:,1]/np.maximum(.04,RV(P[:,0])), .1, .95)*.55), 3, 12, pivot=((xs[k]+xs[k+1])/2,0,0)))
    V_, F_ = [], []
    for x in XB:      # vách ngăn: nửa đĩa cong, mép trước màu kem nhìn rõ
        q = RV(x)*.90; o = len(V_); na, nr = 12, 4
        for s in (-1, 1):
            for j in range(nr+1):
                for i in range(na+1): g = math.radians(90+180*i/na); rr = q*j/nr; V_.append((x+s*.013+.055*(1-(j/nr)**2), rr*math.sin(g), rr*math.cos(g)))
        M = (na+1)*(nr+1); J = lambda s, j, i: o+s*M+j*(na+1)+i; F_ += [(J(s,j,i), J(s,j+1,i), J(s,j+1,i+1), J(s,j,i+1)) for s in (0,1) for j in range(nr) for i in range(na)]+[(J(0,nr,i), J(1,nr,i), J(1,nr,i+1), J(0,nr,i+1)) for i in range(na)]+[(J(0,j,i), J(1,j,i), J(1,j+1,i), J(0,j+1,i)) for j in range(nr) for i in (0, na)]
    out.append(kin('vach', V_, F_, lambda P, n: mix('#fff6e4', '#f0b890', ss(-P[:,2], .01, .16)))); out.append(sculpt('ongtho', [(tube([(x, -.25*RV(x), -.02) for x in np.linspace(.58, 2.16, 9)], .030,.012), '#f07c8c')], .0110, tris_max=320, clay_amp=0))
    TH = lambda P, n: mix(mix(mix('#c8486c', '#ff94a0', ss(n[:,1]+n[:,2]*.25, -.7, .35)), '#ffe2d8', ss(n[:,1]*.9+n[:,2]*.3, .6, 1.1)), '#d4587c', ss(nz3(P, 13), .22, .40)*.6*(P[:,1] > -.05))
    dau = [([ell((-.10,0,0), .30,.275,.285), cap((0,0,0), (.50,0,0), .285,.20), ell((-.30,-.04,0), .16,.17,.18)], TH), (ell((-.02,.13,0), .25,.19,.25), m3('#d8683c', '#ffae70', '#fff0cc')), (cap((-.10,-.22,.02), (-.34,-.30,.02), .070,.052), m3('#b83c64', '#f07c94', '#ffd0d0')), (ell((-.385,-.302,.02), .012,.040,.040), '#8c2c50')]
    for s in (-1, 1): dau += [(ell((-.20,.055,s*.225), .088,.092,.055), m3('#c8486c', '#ffa4ac', '#ffe2d8'))]+mat_((-.215,.060,s*.262), .066, (-.38,.16,s*1.)); dau += [(tube([(-.235+.055*math.cos(t), -.075+.030*math.sin(t), s*(.262-.020*abs(math.cos(t)))) for t in np.radians(np.linspace(205,335,7))], .0068), DEN), (ell((-.13,-.045,s*.262), .030,.018,.010), '#ff7c8c')]
    out.append(sculpt('dau', dau, .0125, tris_max=3000, clay_amp=.0006, pivot=(0,0,0)))
    for k in range(8):      # tám chiếc tua toả ra như cánh hoa, đầu cuộn nhẹ
        g = 2*math.pi*k/8+.39; u, w = math.sin(g), math.cos(g); b = (-.36, -.03+.105*u, .115*w); L_ = .66+.10*math.sin(k*2.1)
        pts = [(b[0]-L_*t, b[1]+(.20*u-.06)*t+.10*math.sin(t*3.4+k)*t, b[2]+.17*w*t+.05*math.cos(t*3+k)*t) for t in np.linspace(0, 1, 10)]
        out.append(sculpt(f'tua{k+1}', [(tube(pts, .046,.013), lambda P, n: mix(mix('#c8486c', '#ff9ca4', ss(n[:,1]+n[:,2]*.3, -.6, .5)), '#fff0dc', ss(-P[:,0], .78, 1.05)))], .0120, tris_max=300, clay_amp=0, pivot=b))
    return out
@P('ocnho')
def f():      # ốc anh vũ con: vỏ nón nhỏ, mắt to; gốc ở miệng vỏ
    S = lambda P, n: mix(mix('#fff4dc', '#f0a04c', ss(np.sin(P[:,0]*52+nz3(P,9)*.8), .0, .5)), '#c86c9c', ss(-n[:,1], .3, 1.)*.4)
    return [sculpt('than', [(cap((0,0,0), (.40,.01,0), .066,.010), S), (ell((-.040,0,0), .068,.062,.064), m3('#4878c0', '#8cc0f4', '#e8f6ff'))]+[x for s in (-1,1) for x in mat_((-.055,.018,s*.054), .024, (-.35,.2,s*1.))], .0068, tris_max=1100, clay_amp=.0003), sculpt('tua', [([c for g in np.arange(6)*math.pi/3 for c in tube([(-.085-.15*t, .030*math.sin(g)*(1+.9*t), .030*math.cos(g)*(1+.9*t)) for t in np.linspace(0,1,5)], .0125,.005)], m3('#4878c0', '#98c8f8', '#f0faff'))], .0062, tris_max=560, clay_amp=0, pivot=(-.085,0,0))]
@P('moi')
def f(): return sculpt('moi', [([ball((0,0,0), .034), ball((.034,.012,.008), .024), ball((-.030,.010,.010), .022)], m3('#4c9c6c', '#a4dc84', '#f0ffc8'))], .0055, tris_max=320, clay_amp=.0004)
# ───── bọ ba thuỳ kỷ Ô-đô-vích: lam tím, dải giữa vàng mật
NS = 8; ZS = [.095-.045*i for i in range(NS)]; WS = [.225-.0019*i*i for i in range(NS)]
GIUA = m3('#c8802c', '#ffcc60', '#fff6c8'); BEN = m3('#3c4ca4', '#7c9cec', '#dce8ff')
def ben(s): return [ell((s*.110,.050,.165), .118,.050,.112)]+[c for i, (z, w) in enumerate(zip(ZS, WS)) for c in (cap((s*.070,.078,z), (s*w*.68,.062,z-.008), .0265,.0245), cap((s*w*.68,.062,z-.008), (s*w,.020,z-.022), .0245,.013))]
@P('bo')
def f():      # nút: than, ca, cb, rau1, rau2
    truc = [ell((0,.090,.175), .078,.060,.098)]+[ell((0,.090,z), .068*(1-.045*i),.046*(1-.03*i),.0285) for i, z in enumerate(ZS)]
    than = sculpt('than', [(ell((0,.042,-.03), .17,.030,.24), '#4c3c8c'), (ben(-1)+ben(1)+[ell((0,.050,-.300), .125,.038,.085)], BEN), (truc+[ell((0,.072,-.285), .042,.026,.062)], GIUA)]+[x for s in (-1,1) for x in mat_((s*.122,.112,.190), .037, (s*.30,.60,1))]+[(tube([(.034*math.cos(t), .052+.014*math.sin(t), .283-.016*abs(math.cos(t))) for t in np.radians(np.linspace(205,335,7))], .0054), DEN)], .0076, tris_max=3600, clay_amp=.0004)
    chan_ = lambda ten, k: sculpt(ten, [([cap((s*.12,.034,z), (s*(w+.045),.005,z+.016), .012,.006) for s in (-1,1) for i, (z, w) in enumerate(zip(ZS, WS)) if (i+(s > 0)) % 2 == k], m3('#8c6cc0', '#c8b0f0', '#f0e8ff'))], .0068, tris_max=520, clay_amp=0, pivot=(0,.04,0))
    rau = lambda s, k: sculpt(f'rau{k}', [(tube([(s*(.050+.15*t**1.4), .042+.080*math.sin(t*2.2), .255+.21*t) for t in np.linspace(0,1,9)], .0105,.0042), '#c8b0f0')], .0060, tris_max=220, clay_amp=0, pivot=(s*.050,.042,.255))
    return [than, chan_('ca', 0), chan_('cb', 1), rau(-1,1), rau(1,2)]
# ───── rêu: từng mảng đệm xanh ôm theo mặt hòn đá; gốc đồ = tâm khu b
def khung_(e, p): n = H.phap(e, p); u = np.cross((0,1,.001), n); u /= np.linalg.norm(u); return n, u, np.cross(n, u)
def len_da(e, p, u, v, a, b):      # dời trên mặt phẳng tiếp xúc rồi ép về mặt đá
    q = (p+u*a+v*b-np.array(e[:3]))/np.array(e[3:]); return np.array(e[:3])+q/np.linalg.norm(q)*np.array(e[3:])
REU_ = lambda P, n: mix(mix(mix('#2c7c4c', '#6cb850', ss(n[:,1]*.6+n[:,2]*.35+nz3(P, 9)*.5, -.4, .6)), '#c0e878', ss(n[:,1]*.7+n[:,2]*.3+nz3(P, 16, 3)*.45, .55, 1.1)), '#3c9468', ss(nz3(P, 4, 7), .15, .45)*.4)
@P('reu')
def f():
    out = []
    for i, (k, a, c, R) in enumerate(H.REU):
        e = H.DAB[k]; p = H.mat_da(e, a, c); n, u, v = khung_(e, p); L = []; q = np.random.default_rng(i+5)
        for j in range(26):
            g = j*2.39996; d = R*math.sqrt((j+.4)/26)*(1+.16*math.sin(3*g+i)); m = len_da(e, p, u, v, d*math.cos(g), d*math.sin(g)*.9); nn = H.phap(e, m); s = R*(.25-.06*d/R)*q.uniform(.85,1.15); L.append(ball(tuple(m+nn*s*.12), s))
        out.append(sculpt(f'p{i+1}', [(L, REU_)], .0165, tris_max=900, clay_amp=.0035, pivot=tuple(p)))
    return out
@P('dep')
def f():      # cây dẹt như dải lá: dải mỏng chẻ đôi, nằm sát mặt đá
    out = []
    for i, (k, a, c, S) in enumerate(H.DEP):
        e = H.DAB[k]; p = H.mat_da(e, a, c); n, u, v = khung_(e, p); L = []; q = np.random.default_rng(i+2)
        def di(x, y, g, w, l, sau):
            x2, y2 = x+math.cos(g)*l, y+math.sin(g)*l
            for t in np.linspace(0, 1, 4): m = len_da(e, p, u, v, x+(x2-x)*t, y+(y2-y)*t); nn = H.phap(e, m); L.append(ball(tuple(m+nn*.002), w*(1+.10*math.sin(t*6))))
            if sau: di(x2, y2, g+.48, w*.90, l*.78, sau-1); di(x2, y2, g-.48, w*.90, l*.78, sau-1)
        for j in range(5): di(0, 0, j*1.257+q.uniform(-.2,.2), .034*S, .105*S, 2)
        ob = sculpt(f'd{i+1}', [(L, lambda P, nn: mix(mix('#1f7c74', '#58bc90', ss(nn[:,1]*.5+nn[:,2]*.5, -.2, .8)), '#b4ecb0', ss(nn[:,1]*.5+nn[:,2]*.5+nz3(P,12)*.3, .7, 1.2)))], .0150, tris_max=1300, clay_amp=.0006, pivot=tuple(p)); out.append(ob)
    return out
@P('songtap')
def f():      # con sóng cuộn mềm, mào bọt trắng; chạy về +z
    xs = np.arange(-1.9, 1.91, .19); H_ = lambda x: .62*math.cos(x/2.15*1.45)**.7+.02
    return sculpt('song', [([cap((x,.0,-.18), (x,H_(x)*.72,-.02), .24,.15) for x in xs], lambda P, n: mix(mix('#2c94c4', '#7cdce8', ss(P[:,1]+nz3(P,3)*.12, .05, .5)), '#d8faff', ss(n[:,1]+n[:,2]*.3, .5, 1.1)*.6)), ([ell((x,H_(x)*.84,.12+.02*math.sin(x*7)), .135,.095+.03*math.sin(x*9),.125) for x in xs]+[ball((x+.08,H_(x)*.70-.03,.235+.03*math.sin(x*11)), .055+.02*math.sin(x*13)) for x in xs], '#fafeff')], .0330, tris_max=2200, clay_amp=.004)
# ───── vũng nước: lớp mặt loá nắng che kín (che) và lớp nước trong (glassyMat)
@P('matvung')
def f():
    n = 26; am = lambda t: 1+.05*math.sin(3*t); V_ = [(a*am(t)*math.cos(t), y, a*.75*am(t)*math.sin(t)) for a, y in ((.46,0), (.32,.012), (.16,.016)) for t in np.arange(n)*2*math.pi/n]+[(0,.018,0)]; F_ = [(j*n+(i+1) % n, j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n) for j in range(2) for i in range(n)]+[(2*n+(i+1) % n, 2*n+i, 3*n) for i in range(n)]
    che = kin('che', V_+[(x,y-.02,z) for x, y, z in V_[:n]], F_+[(i, (i+1) % n, 3*n+1+(i+1) % n, 3*n+1+i) for i in range(n)], lambda P, k: mix(mix('#58b8e4', '#a8e4f8', ss(P[:,2]+.10*np.sin(P[:,0]*9), -.2, .2)), '#ffffff', ss(np.sin(P[:,2]*40+P[:,0]*9+2*np.sin(P[:,0]*14)), .55, .95)*.85)); set_pivot(che, (0,0,0))
    return [che, tam('glassyMat', [(x*.99,-.012,z*.99) for x, y, z in V_[:n]]+[(0,-.008,0)], [((i+1) % n, i, n) for i in range(n)], '#c8f8ff'), sculpt('bong', [([cap((x0,-.004,z0), (x1,-.004,z1), .008,.004) for x0, z0, x1, z1 in ((-.30,-.12,-.16,-.19), (-.10,-.21,-.02,-.22), (.18,.16,.30,.10))], '#ffffff')], .0050, tris_max=160, clay_amp=0)]
@P('ocbe')
def f():      # chú ốc nhỏ trong vũng nước
    return sculpt('ocbe', [([ell((.0,.060,0), .062,.058,.052), ell((.040,.085,0), .042,.040,.038), ell((.066,.104,0), .024,.023,.022)], lambda P, n: mix('#f0905c', '#fff0c8', ss(np.sin(P[:,0]*95+P[:,1]*60), -.2, .6))), ([ell((-.040,.020,0), .070,.022,.040)], m3('#9c6cb0', '#d0a8e4', '#f8ecff')), ([cap((-.085,.03,s*.016), (-.108,.066,s*.024), .007,.006) for s in (-1,1)], '#d0a8e4'), ([ball((-.109,.070,s*.024), .0105) for s in (-1,1)], DEN)], .0056, tris_max=900, clay_amp=.0003)
# ───── băng: bức tường dày lên, tuyết phủ dần đồi đá, tảng băng nổi
def tuong(ten, x, z, w, d, h, sd, y0=-1.1):      # khối băng có sọc cột, mặt trên phẳng phủ tuyết
    n = 44; V_, TT = [], []; h = h-y0
    for t, k, fl in ((0,1.03,1), (.3,1.,1), (.6,1.,1), (.84,1.01,.8), (.865,1.09,.25), (.94,1.11,.15), (.985,1.04,.1), (1.,.90,0), (1.005,.4,0)):
        for i in range(n): g = 2*math.pi*i/n; c, s = math.cos(g), math.sin(g); L = (abs(c)**4+abs(s)**4)**-.25; co = .10*abs(math.sin(i*math.pi/4+sd))*fl; V_.append((x+(w*L*c)*(k-co*.55), y0+h*t, z+(d*L*s)*(k-co))); TT.append((t, abs(math.sin(i*math.pi/4+sd))))
    V_.append((x, y0+h*1.006, z)); TT.append((1,0)); TT = np.array(TT); m = 9
    return kin(ten, V_, [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(m-1) for i in range(n)]+[((m-1)*n+i, len(V_)-1, (m-1)*n+(i+1) % n) for i in range(n)]+[tuple(range(n))], lambda P, nn: mix(mix(mix('#3c98d4', '#a4e0f6', ss(1-TT[:,1]+TT[:,0]*.3, .1, 1.1)), '#4c78c8', ss(np.sin(P[:,1]*7+nz3(P,.6)*1.5), .74, .98)*.3), '#fcfeff', ss(TT[:,0], .845, .87)), pivot=(x,y0,z))
@P('bang')
def f(): return [tuong('t1', -3.6, -7.2, 1.55, 1.0, 2.5, .3), tuong('t2', -.9, -7.9, 1.6, 1.0, 3.1, .8), tuong('t3', 1.55, -7.3, 1.05, .9, 2.2, .1)]
@P('phu')
def f():      # chỏm tuyết ôm đỉnh bốn ngọn đồi đá, mép rủ tròn; mỗi chỏm lớn lên từ đỉnh
    out = []
    for i, e in enumerate(H.NUI):
        n = 30; V_ = []; T = (.02,.25,.5,.75,.92,1.,1.0,.96)
        for j, t in enumerate(T):
            for k in range(n): g = 2*math.pi*k/n; c = math.radians(90-t*(62+9*math.sin(3*g+i*2)+6*math.sin(5*g+i))); o = (1.075,1.075,1.075,1.075,1.085,1.06,1.0,.95)[j]; V_.append(tuple(np.array(e[:3])+np.array(e[3:])*np.array([math.cos(c)*math.cos(g), math.sin(c), math.cos(c)*math.sin(g)])*o))
        out.append(kin(f'c{i+1}', V_+[(e[0], e[1]+e[4]*1.078, e[2])], [(j*n+k, (j+1)*n+k, (j+1)*n+(k+1) % n, j*n+(k+1) % n) for j in range(len(T)-1) for k in range(n)]+[(len(V_), k, (k+1) % n) for k in range(n)], lambda P, nn: mix(mix('#88bcec', '#e8f4ff', ss(nn[:,1]+nn[:,2]*.25, -.2, .6)), '#ffffff', ss(nn[:,1], .6, .95)), pivot=(e[0], e[1]+e[4], e[2])))
    return out
@P('tangtroi')
def f(): return sculpt('tang', [(box((0,.02,0), .52,.10,.34,.07), lambda P, n: mix(mix('#58a8dc', '#c0e8f8', ss(P[:,1], -.10, .08)), '#ffffff', ss(n[:,1], .5, .8))), (ell((.12,.12,-.05), .24,.06,.17), '#ffffff')], .0210, tris_max=900, clay_amp=.004)
# ───── bảng hai mươi bạn biển: mười bảy bạn mờ đi, ba bạn còn sáng
@P('bang20')
def f():
    Y = .80; O = [(-.60+.30*i, Y+.255-.17*j) for j in range(4) for i in range(5)]; CON = (6, 13, 17); NH = [[k for k in range(20) if k not in CON][a::4] for a in range(4)]
    def hinh_(k, x, y, z, s=1.0):
        t = k % 4
        if t == 0: return [cap((x-.045*s,y-.02*s,z), (x+.065*s,y+.03*s,z), .030*s,.006*s), ball((x-.060*s,y-.026*s,z), .024*s)]+[cap((x-.07*s,y-.03*s,z), (x-.098*s,y-.03*s+d*s,z), .008*s,.005*s) for d in (-.028,0,.024)]
        if t == 1: return [ell((x,y+.022*s,z), .050*s,.034*s,.022*s)]+[ell((x,y-.006*s-.019*i*s,z), (.046-.007*i)*s,.0125*s,.018*s) for i in range(3)]
        if t == 2: return [cap((x,y-.055*s,z), (x,y-.005*s,z), .015*s,.013*s)]+[cap((x,y-.01*s,z), (x+d*s,y+.045*s,z), .013*s,.011*s) for d in (-.045,0,.045)]
        return [ell((x,y-.01*s,z), .052*s,.040*s,.022*s)]+[cap((x+d*s,y-.045*s,z), (x+d*1.6*s,y+.022*s,z+.012*s), .007*s,.005*s) for d in (-.022,0,.022)]
    MA = ['#ff8c5c', '#6c8ce8', '#f478a4', '#f4b43c']
    khung = sculpt('khung', [(box((0,Y,0), .84,.44,.030,.03), BLUE), (box((0,Y,.018), .785,.385,.020,.018), '#fff8e6'), ([cap((s*.84,Y-.42,0), (s*.84,Y+.42,0), .034) for s in (-1,1)]+[cap((-.84,Y+t,0), (.84,Y+t,0), .034) for t in (-.42,.42)], BLUE), ([ell((s*.84,Y+t,.026), .046,.046,.026) for s in (-1,1) for t in (-.42,.42)], BRASS), ([cap((s*.55,Y-.40,0), (s*.58,.05,.02), .030,.028) for s in (-1,1)]+[ell((s*.58,.03,.02), .11,.035,.13) for s in (-1,1)], BRASS)], .0125, tris_max=2600, clay_amp=0)
    mo = sculpt('mo', [([q for k in range(20) for q in hinh_(k, *O[k], .036, .92)], '#d4ccc8')], .0075, tris_max=3400, clay_amp=0)
    nhom = lambda ten, L: sculpt(ten, [([q for k in L if k % 4 == t for q in hinh_(k, *O[k], .050, 1.06)], m3(mix_(MA[t], .82), MA[t], '#fff0e0')) for t in range(4) if any(k % 4 == t for k in L)], .0075, tris_max=1100, clay_amp=0, pivot=(0,Y,.02))
    return [khung, mo]+[nhom(f'g{i+1}', L) for i, L in enumerate(NH)]+[nhom('con', CON)]
def mix_(h, k): c = hexrgb(h); return '#%02x%02x%02x' % tuple(int(255*max(0, min(1, v*k))) for v in c)
@P('tem')
def f():      # hình dán câu kết: hòn đá phủ rêu bên mép nước
    L = [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.014), .049,.049, n=30), lambda P, n: mix('#3c9ccc', '#d0f0f8', ss(P[:,1], -.02, .035))), ([ell((0,-.016,.015), .032,.022,.007), ell((.022,-.024,.015), .018,.013,.007)], '#9088b4'), ([ell((-.012,.002,.018), .016,.008,.006), ell((.006,.005,.018), .015,.009,.006), ell((.022,-.006,.018), .011,.007,.006), ell((-.024,-.008,.018), .010,.007,.006)], '#6cbc54'), ([ball((x,y,.023), .0040) for x, y in ((-.012,.008), (.006,.012), (.021,-.001))], '#c4ec80')]
    return sculpt('tem', L, .0025, tris_max=1300, clay_amp=0)
P.run()
