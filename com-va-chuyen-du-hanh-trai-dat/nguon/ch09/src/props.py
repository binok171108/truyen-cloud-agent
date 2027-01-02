# đồ vật chương 9
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
import hinh as H
P = Props('/home/user/book/ch09/src/_raw/props')
def mau3(a, b, c): return lambda P, n: mix(mix(a, b, ss(n[:,1]+n[:,2]*.35, -.7, .35)), c, ss(n[:,1]*.8+n[:,2]*.5, .55, 1.1))
WOOD = lambda P, n: mix(mix('#9a6644', '#dca878', ss(n[:,1]+n[:,2]*.3, -.4, .9)), '#8a5a40', ss(np.sin(P[:,1]*40+nz3(P*np.array([1,6,1]), 9)*2), .5, 1)*.3)
BRASS, DEN, LONG = mau3('#c88430', '#ffcc60', '#fff2b8'), '#33304a', mau3('#d4d8ec', '#fbf7f4', '#ffffff')
def tam(name, V_, F_, col, pivot=None, up=None):
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me))
    if up is not None:
        d = Vector(B(up)); [f.flip() for f in me.polygons if f.normal.dot(d) < 0]; me.update()
    paint(ob, col, ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def mat_(x, y, z, r=.030, dx=.055, cuoi=True):
    L = [([ell((x+s*dx, y, z), r*.82, r, r*.55) for s in (-1,1)], DEN), ([ell((x+s*dx-.28*r, y+.36*r, z+r*.42), r*.34, r*.34, r*.26) for s in (-1,1)], '#ffffff'), ([ell((x+s*dx*1.62, y-1.0*r, z-r*.25), r*.62, r*.42, r*.34) for s in (-1,1)], '#ff9c9c')]
    if cuoi: L.append((tube([(x+dx*.48*math.cos(t), y-.85*r+.55*r*math.sin(t), z+r*.18) for t in np.radians(np.linspace(200,340,7))], r*.17), DEN))
    return L
# ── áo ấm: gốc ở khớp spine (áo) hay head (mũ), đo bằng mét trên người
def ovan(y, rx, rz, r, n=22, cz=0): return [cap((rx*math.cos(a), y, cz+rz*math.sin(a)), (rx*math.cos(b), y, cz+rz*math.sin(b)), r) for a, b in zip(np.arange(n)*2*math.pi/n, (np.arange(n)+1)*2*math.pi/n)]
def mulen(c, rx, ry, rz, mau, vien=LONG, ng=-14, kx=1.0, qua='#fff4e4'):      # mũ len: chỏm, vành lông, quả bông
    x, y, z = c; a = math.radians(ng); gan = lambda P, n: mix(mau3(*mau)(P, n), mau[2], ss(np.sin(np.arctan2(P[:,2]-z, P[:,0]-x)*14), .3, .95)*.35); V = [(x+rx*1.03*math.cos(t), y+rz*1.03*math.sin(t)*math.sin(a), z+rz*1.03*math.sin(t)*math.cos(a)) for t in np.arange(24)*2*math.pi/24]
    return [(ell((x, y+.015, z), rx, ry, rz), gan), ([cap(p, V[(i+1) % 24], .027) for i, p in enumerate(V)], vien), (ball((x, y+ry+.030, z-.015), .042), qua)]
@P('aocom')
def f():      # áo choàng len đỏ cam của Cốm, cổ và gấu viền lông
    f0 = lambda U, W: np.stack([(.082+.118*W**.8)*np.cos(-U*2*math.pi), .150-.165*W-.016*np.cos(W*3), .006+(.078+.082*W**.8)*np.sin(-U*2*math.pi)], 1)
    return sculpt('aocom', [([cap(tuple(f0(np.array([u]), np.array([w0]))[0]), tuple(f0(np.array([u]), np.array([w0+.25]))[0]), .024) for w0 in (0,.25,.5,.75) for u in np.arange(26)/26], mau3('#c8443c', '#f2765c', '#ffc09c')), (ovan(-.018, .202, .164, .027, 26, .006), LONG), (ovan(.158, .086, .080, .026, 18, .006), LONG), ([ball((0, y, z), .016) for y, z in ((.10,.137), (.045,.166))], '#ffd45c')], .0095, tris_max=2400, clay_amp=.0012)
@P('mucom')
def f(): return sculpt('mucom', mulen((0,.215,-.004), .142, .125, .150, ('#c8443c', '#f2765c', '#ffc09c'), ng=-20), .0085, tris_max=1500, clay_amp=.0014)
@P('aoti')
def f():      # áo phao xanh của Tí: ba múi phồng
    return sculpt('aoti', [([ovan(y, rx, rz, .034, 22, .010) for y, rx, rz in ((.040,.128,.112), (.098,.126,.110), (.154,.112,.096))], mau3('#2a78b0', '#5cb4e4', '#c4ecff')), (ovan(.205, .088, .080, .030, 18, .012), LONG), ([ball((0, y, z), .016) for y, z in ((.040,.157), (.098,.155), (.152,.141))], '#ffd45c')], .0100, tris_max=2200, clay_amp=.0010)
@P('muti')
def f(): return sculpt('muti', mulen((0,.352,.010), .132, .105, .125, ('#2a78b0', '#5cb4e4', '#c4ecff'), ng=-8, qua='#ffd45c'), .0085, tris_max=1400, clay_amp=.0014)
@P('khanlich')
def f():      # khăn len vàng quấn dưới cằm Lịch Nhỏ, hai đầu khăn rủ bên phải
    V = [(.205*math.copysign(abs(math.cos(t))**.35, math.cos(t)), .078+.010*math.sin(2*t), .010+.088*math.copysign(abs(math.sin(t))**.45, math.sin(t))) for t in np.arange(40)*2*math.pi/40]; soc = lambda P, n: mix(mau3('#d88a2c', '#ffc44c', '#fff0b0')(P, n), '#e8604c', ss(np.sin(P[:,0]*62+P[:,1]*20), .35, .6)*.85)
    return sculpt('khanlich', [([cap(p, V[(i+1) % 40], .032) for i, p in enumerate(V)], soc), ([cap((.125,.075,.112), (.140,-.035,.122), .030,.034), cap((.165,.075,.108), (.185,-.010,.112), .028,.032), ball((.145,.082,.118), .040)], soc)], .0095, tris_max=1900, clay_amp=.0012)
@P('mulich')
def f(): return sculpt('mulich', mulen((0,.560,.008), .165, .095, .088, ('#d88a2c', '#ffc44c', '#fff0b0'), ng=0, qua='#e8604c'), .0090, tris_max=1400, clay_amp=.0014)
@P('musao')
def f(): return sculpt('musao', mulen((0,.135,0), .088, .088, .090, ('#8c5cc0', '#bc94ec', '#f0dcff'), ng=0), .0070, tris_max=1200, clay_amp=.0010)
# ── trang 1: bản đồ hình bầu dục có đất nổi
RX, RY, CY = 1.06, .66, 1.16
@P('rodinia')
def f():
    r = np.random.default_rng(9); n = 56; V_ = [(0,CY,0)]+[(RX*q*math.cos(a), CY+RY*q*math.sin(a), 0) for q in (.25,.5,.72,.88,1) for a in np.arange(n)*2*math.pi/n]
    bien = tam('bien', V_, [(0,1+k,1+(k+1) % n) for k in range(n)]+[(1+n*j+k, 1+n*(j+1)+k, 1+n*(j+1)+(k+1) % n, 1+n*j+(k+1) % n) for j in range(4) for k in range(n)], lambda P, nn: mix(mix('#3c9cd8', '#7cd0ee', ss(nz3(P, 2.6)+.3*np.hypot(P[:,0],P[:,1]-CY), -.4, .6)), '#c4f0fa', ss(-np.abs(nz3(P*np.array([1,2.2,1]), 3.2, 3)), -.07, -.01)*.6), up=(0,0,1))
    V = [((RX+.03)*math.cos(a), CY+(RY+.03)*math.sin(a), 0) for a in np.arange(60)*2*math.pi/60]; W_ = [((RX-.035)*math.cos(a), CY+(RY-.035)*math.sin(a), .045) for a in np.arange(60)*2*math.pi/60]
    khung = sculpt('khung', [([cap(p, V[(i+1) % 60], .062) for i, p in enumerate(V)], WOOD), ([cap(p, W_[(i+1) % 60], .017) for i, p in enumerate(W_)], BRASS), ([cap((s*.52,CY-.56,-.02), (s*.74,.05,.10), .050,.044) for s in (-1,1)]+[cap((0,CY-.62,-.04), (0,.05,-.50), .046,.04)], WOOD), ([ell((s*.75,.045,.11), .10,.05,.09) for s in (-1,1)]+[ell((0,.045,-.52), .09,.05,.09)], mau3('#c03c38', '#f0685a', '#ffb09c')), ([ball((s*(RX+.03),CY,.03), .085) for s in (-1,1)]+[ball((0,CY+RY+.04,.03), .075)], BRASS)], .0200, tris_max=3000, clay_amp=0)
    T = np.radians([20, 92, 160, 232, 300]); tr = [(.20*math.cos(t)*1.2, .155*math.sin(t)) for t in T]; R = lambda t: .47*(1+.10*math.sin(3*t+.6)+.07*math.sin(5*t+1.1)); ng = [(R(t)*1.25*math.cos(t), R(t)*.94*math.sin(t)) for t in T]; gi = [((a[0]+b[0])/2+.03*math.sin(i*2.1), (a[1]+b[1])/2+.035*math.cos(i*1.7)) for i, (a, b) in enumerate(zip(tr, ng))]
    PL = {'m1': tr}
    for i in range(5):
        j = (i+1) % 5; t1 = T[j]+(2*math.pi if j == 0 else 0); bo = [(R(t)*1.25*math.cos(t)*(1+.03*math.sin(t*13)), R(t)*.94*math.sin(t)*(1+.04*math.cos(t*11))) for t in np.linspace(T[i], t1, 8)[1:-1]]; PL[f'm{i+2}'] = [tr[i], gi[i], ng[i]]+bo+[ng[j], gi[j], tr[j]]
    out = [bien, khung]; C_ = [('#a8643c', '#e0a468', '#ffe0a8'), ('#b0704c', '#e8b070', '#ffe8b8'), ('#98604c', '#d49470', '#ffd8b0'), ('#b47c44', '#ecc078', '#fff0c0'), ('#a06058', '#dc9c80', '#ffdcc0'), ('#a87048', '#e0ac74', '#ffe4b4')]
    for i, (k, pl) in enumerate(PL.items()):
        c = np.mean(pl, 0); q = [(c[0]+(x-c[0])*.985, c[1]+(y-c[1])*.985) for x, y in pl]; nui = [ell((c[0]+r.uniform(-.09,.09), CY+c[1]+r.uniform(-.06,.06), .060), r.uniform(.030,.050), r.uniform(.028,.045), .040) for _ in range(5)]
        out.append(sculpt(k, [(extr([(x, y+CY) for x, y in q], .058, (0,0,.034)), lambda P, n, c=C_[i]: mix(mix(c[0], c[1], ss(n[:,2]+nz3(P,7)*.35, .0, .9)), c[2], ss(nz3(P,11,4)+n[:,1]*.3, .15, .6)*.6)), (nui, mau3('#8c6c80', '#c8a0a0', '#fff4e8'))], .0095, tris_max=900, clay_amp=.0022, pivot=(float(c[0]), float(CY+c[1]), 0)))
    return out
@P('khi')
def f():      # cụm khí giữ ấm: bông mềm màu đào
    return sculpt('khi', [([ell((0,0,0), .13,.11,.11), ell((.10,.01,.02), .085,.078,.08), ell((-.10,-.005,.02), .09,.08,.08), ell((.02,.07,.01), .09,.075,.08)], mau3('#f09c6c', '#ffc890', '#fff2d0'))]+mat_(0, -.005, .116, .027, .050), .0078, tris_max=1100, clay_amp=.0008)
# ── trang 1, 2: tuyết phủ bờ đá
@P('tuyet')
def f():
    xs, zs = np.arange(-7.4, 6.3, .42), np.r_[np.arange(2.1, -4.6, -.36)]; nx = len(xs); V_ = [(float(x), H.dat(H.A+float(x), float(z), 0)+.022+.055*max(0, float(nz3(np.array([[x*.9,0,z*1.3]]), 1, 3)[0]))*float(H.ss(-z, .9, 1.8))-.20*float(H.ss(-z, 3.95, 4.55))*float(H.ss(-z, 3.95, 4.55)), float(z)+.10*math.sin(x*2.1)) for z in zs for x in xs]
    nen = tam('nen', V_, [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(len(zs)-1) for i in range(nx-1)], lambda P, n: mix(mix('#b8d0f0', '#f2f7ff', ss(nz3(P, .8)+n[:,2]*.6+.25, -.3, .4)), '#ffffff', ss(nz3(P, 1.9, 4), .1, .5)*.7), up=(0,1,0))
    L = []
    for v in H.VAY[:12]:      # mũ tuyết trên sống vây đá
        pts = H.goc_vay(v, [(px, py, 0) for px, py in H.vien_vay(v[2], v[3], v[7])[1:-1]], -.1); L += [cap(tuple(np.array(a)+np.array([0,-.01,0])), tuple(np.array(b)+np.array([0,-.01,0])), v[4]*.50*(1 if 0 < i < 7 else .6)) for i, (a, b) in enumerate(zip(pts, pts[1:])) if abs(a[1]-b[1]) < 1.1]
    for x, z, a, h in ((-1.4,-3.9,.62,.30), (.6,-4.1,.8,.34), (-4.1,-4.3,.5,.34), (6.3,-2.2,.5,.42), (-6.4,-2.3,.6,.5), (-5.6,-1.5,.32,.24), (5.3,-1.6,.36,.26)): L.append(ell((x, h*.82, z), a*.86, h*.34, a*.62))
    mu = sculpt('mu', [(L, mau3('#a4c4f0', '#eaf3ff', '#ffffff'))], .070, tris_max=3600, clay_amp=.006)
    r = np.random.default_rng(5); V2, F2 = [], []      # mặt biển đóng băng: tảng nhiều cạnh
    for j in range(7):
        for i in range(13):
            w = 1.35+.35*j; cx, cz = (i-6)*w*1.04+(w*.5 if j % 2 else 0)-1.0, -5.3-.9*j*(1+.12*j); m = 7; k0 = len(V2); rr = [r.uniform(.84,1.04) for _ in range(m)]
            if cx < -14 or cx > 11: continue
            for s, y in ((1,H.BIEN_A+.015), (.93,H.BIEN_A+.075)):
                for t in range(m): a = 2*math.pi*t/m+j; V2.append((cx+w*.55*rr[t]*s*math.cos(a), y, cz+w*.42*rr[t]*s*math.sin(a)*(1+.1*j)))
            F2 += [tuple(k0+m+t for t in range(m))]+[(k0+t, k0+(t+1) % m, k0+m+(t+1) % m, k0+m+t) for t in range(m)]
    return [nen, mu, tam('bang', V2, F2, lambda P, n: mix('#94c8f0', '#f6fbff', ss(P[:,1], H.BIEN_A+.02, H.BIEN_A+.07)), up=(0,1,0))]
# ── trang 2, 4: quả địa cầu lớn. Nút gia, qua, b1 (hai cực) … b6 (xích đạo): mảnh băng nhiều cạnh; cỡ .93 thì lặn vào quả cầu
GR, GY = 1.06, 1.42; TAMG = np.array([0, GY, 0])
@P('diacau')
def f():
    nu, nv = 62, 30; V_ = [tuple(TAMG+GR*np.array([math.cos(v)*math.cos(u), math.sin(v), math.cos(v)*math.sin(u)])) for v in np.linspace(-math.pi/2, math.pi/2, nv) for u in np.arange(nu)*2*math.pi/nu]
    def mq(P, n): d = (P-TAMG)/GR; l = nz3(d, 1.5, 33)+.35*nz3(d, 3.6, 5)-.10*np.abs(d[:,1]); return mix(mix(mix('#2c7cc8', '#62bcec', ss(nz3(d, 2.4, 9)+d[:,1]*.3, -.5, .6)), mix('#b4744c', '#ecc084', ss(nz3(d, 5, 2)+d[:,1]*.3, -.4, .6)), ss(l, .10, .15)), '#fff0c8', ss(-np.abs(l-.10), -.035, -.008)*.7)
    out = [tam('qua', V_, [(j*nu+i, (j+1)*nu+i, (j+1)*nu+(i+1) % nu, j*nu+(i+1) % nu) for j in range(nv-1) for i in range(nu)], mq, pivot=tuple(TAMG))]
    BD = [(66,90), (50,66), (36,50), (23,36), (10,23), (-10,10)]; r = np.random.default_rng(31)
    for k, (a0, a1) in enumerate(BD):
        V2, F2 = [], []
        for s in ((1,-1) if k < 5 else (1,)):
            n = (4, 8, 11, 13, 14, 15)[k]; w = 2*math.pi/n; of = r.uniform(0, w); J = [r.uniform(-.16,.16)*w for _ in range(n)]; K_ = [r.uniform(-.16,.16)*w for _ in range(n)]
            for i in range(n):
                e0, e1 = of+i*w+J[i], of+(i+1)*w+J[(i+1) % n]; g0, g1 = of+i*w+K_[i], of+(i+1)*w+K_[(i+1) % n]; h = .030+.020*r.random()+(.03 if k == 0 else 0); k0 = len(V2); mu, mv = (4, 3) if k < 1 else (4, 2); gap = .020
                for lop, (ins, rr) in enumerate(((0, GR*.985), (0, GR+h*.6), (.16, GR+h))):
                    for jv in range(mv+1):
                        for iu in range(mu+1):
                            tu, tv = iu/mu, jv/mv; tu = .5+(tu-.5)*(1-ins*.55); tv = .5+(tv-.5)*(1-ins); la = math.radians(a0+(a1-a0)*tv); lo = (e0+(e1-e0)*tu)*(1-tv)+(g0+(g1-g0)*tu)*tv; wv = lambda q: (0 if q == 90 else (.055*math.sin(4*lo+abs(q)*.9)+.025*math.sin(9*lo+abs(q)))*(1 if q > 0 else -1)); la += wv(a0)*(1-tv)+wv(a1)*tv+(gap if jv == 0 else -gap if jv == mv and a1 < 90 else 0); c = max(.05, math.cos(la)); lo += (gap/c*.8 if iu == 0 else -gap/c*.8 if iu == mu else 0)*(1 if la < 1.4 else 0); V2.append(tuple(TAMG+rr*np.array([math.cos(la)*math.cos(lo), s*math.sin(la), math.cos(la)*math.sin(lo)])))
                q = lambda L, j, i: k0+L*(mu+1)*(mv+1)+j*(mu+1)+i; vien = [(0,i) for i in range(mu+1)]+[(j,mu) for j in range(1,mv+1)]+[(mv,i) for i in range(mu-1,-1,-1)]+[(j,0) for j in range(mv-1,0,-1)]
                F2 += [(q(2,j,i), q(2,j,i+1), q(2,j+1,i+1), q(2,j+1,i)) for j in range(mv) for i in range(mu)]+[(q(L,*vien[t]), q(L,*vien[(t+1) % len(vien)]), q(L+1,*vien[(t+1) % len(vien)]), q(L+1,*vien[t])) for L in (0,1) for t in range(len(vien))]
        me = bpy.data.meshes.new('t'); me.from_pydata([B(p) for p in V2], [], F2); me.update(); c = Vector(B(tuple(TAMG))); [fc.flip() for fc in me.polygons if fc.normal.dot(fc.center-c) < 0]; me.update(); ob = link(bpy.data.objects.new(f'b{k+1}', me)); paint(ob, lambda P, n: (lambda d: mix(mix('#8cc8f0', '#eef7ff', ss(d, GR+.004, GR+.026)), '#ffffff', ss(d, GR+.03, GR+.05)))(np.linalg.norm(P-TAMG, axis=1)), ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, f'b{k+1}'); set_pivot(ob, tuple(TAMG)); out.append(ob)
    DA = lambda P, n: mix(mix('#4a5476', '#8290b4', ss(n[:,1]*.8+n[:,2]*.3+nz3(P, 4)*.4, -.5, .7)), '#c4d0e4', ss(n[:,1], .6, 1.0)*.7)
    out.append(sculpt('gia', [(ring((0,.30,0), .80, .10, axis='y', n=30), DA), ([cap((.84*math.cos(a), .0, .84*math.sin(a)), (.74*math.cos(a+.1), .52, .74*math.sin(a+.1)), .19,.10) for a in np.arange(7)*2*math.pi/7+.35], DA), (ell((0,.03,0), .98,.12,.90), DA), (ring((0,.435,0), .70, .030, axis='y', n=34), BRASS)], .0270, tris_max=1400, clay_amp=.004)); return out
@P('tianang')
def f():      # nắng chiếu xuống (x1…x3) rồi bị băng hắt ngược lên trời (l1…l3); gốc ở tâm quả cầu
    out = []; c0 = mau3('#ffb43c', '#ffd860', '#fff6b8'); c1 = mau3('#ffd078', '#fff0b0', '#ffffff')
    for i, d in enumerate(((-.62,.66,.42), (-.16,.86,.48), (.34,.80,.50))):
        d = np.array(d)/np.linalg.norm(d); q = d*(GR+.13)
        for ten, u, c in (('x', np.array([-.30,.95,.10]), c0), ('l', np.array([.52,.84,.14]) if i else np.array([-.80,.58,.12]), c1)):
            u = u/np.linalg.norm(u); L = 1.02 if ten == 'x' else 1.06; a, b = (q+u*L, q+u*.10) if ten == 'x' else (q+u*.10, q+u*L); w = (b-a)/np.linalg.norm(b-a); s = np.cross(w, [0,0,1]); s = s/np.linalg.norm(s); mui = b-w*.02
            out.append(sculpt(f'{ten}{i+1}', [([cap(tuple(a), tuple(b-w*.10), .030), cap(tuple(mui), tuple(mui-w*.17+s*.13), .032,.028), cap(tuple(mui), tuple(mui-w*.17-s*.13), .032,.028)], c)], .0140, tris_max=420, clay_amp=0, pivot=tuple(a)))
    return out
# ── trang 3: ô cửa sổ băng nhìn vào biển dưới lớp băng. Mặt cắt: trời, băng (giữa mỏng), nước sáng, nước sâu, đáy
CX, CYW, HW, HH = 0, 1.62, 1.66, 1.50
def se(a, q=1.0, e=.46): c, s = math.cos(a), math.sin(a); return (CX+HW*q*math.copysign(abs(c)**e, c), CYW+HH*q*math.copysign(abs(s)**e, s))
YB = lambda x: 2.60+.02*np.sin(np.asarray(x)*3)      # mặt trên lớp băng
DY = lambda x: .10+.52*np.clip(np.abs(np.asarray(x)+.25)/1.45, 0, 1)**1.7      # dày mỏng
@P('cuaso')
def f():
    n = 60; Q = (.18,.36,.54,.70,.84,.94,1.0); V_ = [(CX,CYW,0)]+[(*se(a, q), 0) for q in Q for a in np.arange(n)*2*math.pi/n]
    nen = tam('nen', V_, [(0,1+k,1+(k+1) % n) for k in range(n)]+[(1+n*j+k, 1+n*(j+1)+k, 1+n*(j+1)+(k+1) % n, 1+n*j+(k+1) % n) for j in range(len(Q)-1) for k in range(n)], lambda P, nn: mix(mix(mix('#2a4f9c', '#3c8ccc', ss(P[:,1]+nz3(P,1.3)*.15, .35, 1.35)), '#7cdcec', ss(P[:,1]-.25*np.abs(P[:,0]+.25)+nz3(P,1.5)*.12, 1.3, 2.35)), '#d4f2ff', ss(P[:,1], 2.55, 2.72)), up=(0,0,1))
    V = [(*se(a, 1.03), .03) for a in np.arange(72)*2*math.pi/72]
    khung = sculpt('khung', [([cap(p, V[(i+1) % 72], .125+.035*math.sin(i*.7)+.02*math.sin(i*1.9)) for i, p in enumerate(V)], lambda P, nn: mix(mix('#4fb4dc', '#c0f0fa', ss(nn[:,1]*.5+nn[:,2]*.5+nz3(P,2.4)*.4, -.5, .5)), '#ffffff', ss(nn[:,1]+nz3(P,3)*.2, .45, .95)))], .036, tris_max=2000, clay_amp=.006)
    xs = np.linspace(-1.60, 1.60, 41); m = len(xs); yt, yd = YB(xs), YB(xs)-DY(xs)
    bang = tam('bang', [(float(x), float(y), z) for ys, z in ((yt+.03, .02), (yt, .13), (yd+.03, .15), (yd-.02, .02)) for x, y in zip(xs, ys)], [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(3) for i in range(m-1)], lambda P, nn: mix(mix('#8cd0f0', '#f4fdff', ss(nn[:,1]+nn[:,2]*.4+nz3(P,4)*.3, -.2, .8)), '#ffffff', ss(P[:,1], 2.52, 2.6)), up=(0,.4,1))
    V2, F2 = [], []
    for i, (x, w0, w1, g) in enumerate(((-.58,.07,.15,-.24), (-.25,.10,.20,.0), (.08,.07,.15,.24))):
        b = len(V2); V2 += [(x-w0,2.44,.07+.01*i), (x+w0,2.44,.07+.01*i), (x+g-w1*.8,1.7,.07+.01*i), (x+g+w1*.8,1.7,.07+.01*i), (x+2*g-w1*1.3,.95,.07+.01*i), (x+2*g+w1*1.3,.95,.07+.01*i)]; F2 += [(b,b+2,b+3,b+1), (b+2,b+4,b+5,b+3)]
    tia = tam('glassyTia', V2, F2, '#fff8c8', up=(0,0,1)); r = np.random.default_rng(7); out = [nen, khung, bang, tia]
    for k, x in enumerate((-.78,-.25,.28)):      # tảo bám dưới băng mỏng
        y = float(YB(x)-DY(x)); L = [tube([(x+dx+.03*math.sin(t*6+j), y+.02-l*t, .17+.02*math.cos(t*5+j)) for t in np.linspace(0,1,8)], .036,.020) for j, (dx, l) in enumerate(((-.17,.24), (-.09,.40), (0,.50), (.09,.36), (.17,.26)))]; hat = [ball((x+r.uniform(-.17,.17), y-r.uniform(.03,.36), .20), r.uniform(.034,.055)) for _ in range(13)]
        out.append(sculpt(f'tao{k+1}', [(L, mau3('#2c9468', '#6cd488', '#d8fcb0')), (hat, mau3('#5cb454', '#b0e864', '#f4ffc0')), (ball((x,y-.13,.20), .096), mau3('#3cac70', '#8ce490', '#e0ffc4'))]+mat_(x, y-.125, .276, .026, .040), .0095, tris_max=950, clay_amp=.0006, pivot=(x,y,.15)))
    da = [ell((x, y, .10), a, b, .14) for x, y, a, b in ((-1.15,.25,.42,.20), (-.55,.19,.40,.15), (.05,.18,.42,.13), (.75,.24,.46,.20), (1.25,.30,.30,.24))]; out.append(sculpt('day', [(da, lambda P, nn: mix(mix('#3c4c8c', '#7c84bc', ss(nn[:,1]+nz3(P,4)*.4, -.4, .7)), '#c0b8dc', ss(nn[:,1], .6, 1)*.7))], .024, tris_max=1300, clay_amp=.004))
    X = .74; M = lambda P, nn: mix(mix(mix('#6a5488', '#c08c90', ss(nn[:,1]*.5+nn[:,2]*.4+nz3(P,7)*.5, -.5, .6)), '#ffd09c', ss(nn[:,1]+nz3(P,9)*.3, .5, 1)), '#ff9a4c', ss(P[:,1]+nz3(P,8)*.05, .98, 1.10))
    out.append(sculpt('mieng', [([cap((X,.30,.17), (X+.02,.72,.17), .20,.125), cap((X+.02,.70,.17), (X-.01,1.08,.17), .13,.105), cap((X-.24,.28,.20), (X-.27,.62,.20), .10,.065), cap((X+.25,.28,.20), (X+.29,.74,.20), .10,.06), ring((X-.01,1.09,.17), .088, .035, axis='y', n=18)], M)], .0140, tris_max=1700, clay_amp=.004, pivot=(X,.28,.17)))
    for k, (x, y, c) in enumerate(((.24,.50,('#e0607c','#ffa0a0','#ffe4d4')), (1.20,.66,('#e88c34','#ffc864','#fff4c0')), (-.28,.44,('#9468d4','#c8a4f8','#f4e8ff')))):      # ba đám vi khuẩn bên miệng phun
        L = [ball((x+.125*math.cos(t)*q, y+.085*math.sin(t)*q, .25+.02*math.sin(t*3)), .050+.010*math.sin(t*5)) for t, q in [(i*1.05, 1) for i in range(6)]]; que = [cap((x+.16*math.cos(t), y+.11*math.sin(t), .25), (x+.22*math.cos(t+.2), y+.16*math.sin(t+.2), .25), .012,.007) for t in np.arange(9)*.7]
        out.append(sculpt(f'vk{k+1}', [(L+[ell((x,y,.28), .098,.086,.070)], mau3(*c)), (que, c[2])]+mat_(x, y+.008, .342, .028, .044), .0078, tris_max=1000, clay_amp=.0005, pivot=(x,y,.25)))
    return out
@P('hoi')
def f():      # nước nóng phun lên: cụm mềm
    return sculpt('hoi', [([ell((0,0,0), .13,.11,.09), ell((.09,.04,.01), .09,.08,.07), ell((-.08,.05,.01), .09,.08,.07)], mau3('#e8a48c', '#ffe0cc', '#ffffff'))], .0130, tris_max=320, clay_amp=.001)
@P('vung')
def f():      # vũng nước tan trên mặt băng, tảo và vi khuẩn chen chúc. Nút vung, bo, dan1, dan2
    n = 30; vien = lambda a, q: (.66*q*(1+.11*math.sin(3*a+.6)+.06*math.sin(5*a))*math.cos(a), .40*q*(1+.10*math.sin(2*a+1))*math.sin(a)); V_ = [(vien(a, q)[0], .045, vien(a, q)[1]) for q in (1.0,.72,.38) for a in np.arange(n)*2*math.pi/n]+[(0,.045,0)]
    nuoc = tam('nuoc', V_, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in (0,1) for i in range(n)]+[(2*n+i, 2*n+(i+1) % n, 3*n) for i in range(n)], lambda P, nn: mix(mix('#2c9cd4', '#74d4ee', ss(np.hypot(P[:,0],P[:,2]/.6)+nz3(P, 3)*.25, .1, .65)), '#ffffff', ss(-np.abs(nz3(P*np.array([1,1,2]), 3.4, 3)), -.06, -.01)*.45), up=(0,1,0))
    V = [(vien(a, 1.06)[0], .035, vien(a, 1.06)[1]) for a in np.arange(36)*2*math.pi/36]; out = [nuoc, sculpt('bo', [([cap(p, V[(i+1) % 36], .085+.02*math.sin(i*1.3)) for i, p in enumerate(V)], lambda P, nn: mix(mix('#6cc0e6', '#d8f4fd', ss(nn[:,1]+nn[:,2]*.3+nz3(P,4)*.3, -.2, .6)), '#ffffff', ss(nn[:,1], .6, .95)))], .021, tris_max=1300, clay_amp=.003)]
    r = np.random.default_rng(3)
    for k in (1, 2):
        G = {0: [], 1: [], 2: []}; mt = []
        for i in range(15):
            a, q = i*2.4+k*1.1, math.sqrt((i+.6)/15)*.80; x, z = vien(a, q); s = r.uniform(.030,.046); G[i % 3].append(ell((x,.066,z), s*(1.5 if i % 3 == 1 else 1), s, s)); 
            if i % 4 == k: mt += [(x, .066+s*.55, z+s*.72, s)]
        L = [(G[0], mau3('#3cac70', '#84e08c', '#e0ffc4')), (G[1], mau3('#e88c34', '#ffc864', '#fff4c0')), (G[2], mau3('#e0607c', '#ffa4a4', '#ffe8dc'))]+[([ell((x+d*s*.36, y, z), s*.20, s*.24, s*.18) for x, y, z, s in mt for d in (-1,1)], DEN)]
        out.append(sculpt(f'dan{k}', L, .0092, tris_max=1500, clay_amp=.0004))
    return out
# ── trang 4: khói đen, băng trên vịnh, bột đá, tảo nở
@P('khoiden')
def f(): return sculpt('khoiden', [([ell((0,0,0), .50,.42,.42), ell((.38,.10,.08), .34,.30,.30), ell((-.36,.06,.10), .36,.31,.32), ell((.08,.30,.02), .34,.28,.30), ell((-.10,-.12,.26), .28,.24,.22)], lambda P, n: mix(mix('#3a3852', '#6c6a88', ss(n[:,1]+n[:,2]*.25, -.5, .8)), '#a8a0b8', ss(n[:,1], .6, 1.0)*.6))], .038, tris_max=460, clay_amp=.004)
@P('vinh')
def f():      # mười lăm tấm băng lát kín mặt vịnh; mỗi tấm co về tâm khi tan
    out = []; y0 = H.VINH_Y
    for k, (cx, cz, V) in enumerate(H.manh_bang()):
        m = len(V); V_ = [(cx+(x-cx)*s, y, cz+(z-cz)*s) for s, y in ((1,y0-.02), (1,y0+.085), (.95,y0+.125), (.55,y0+.14)) for x, z in V]+[(cx, y0+.145, cz)]
        out.append(tam(f'p{k+1}', V_, [(j*m+i, j*m+(i+1) % m, (j+1)*m+(i+1) % m, (j+1)*m+i) for j in range(3) for i in range(m)]+[(3*m+i, 3*m+(i+1) % m, 4*m) for i in range(m)], lambda P, n: mix(mix('#6cb8ec', '#eaf5ff', ss(P[:,1]+nz3(P,1.4)*.02, y0+.03, y0+.12)), '#ffffff', ss(nz3(P,1.6,3), .0, .5)*.6), pivot=(cx, y0, cz)))
        for p in out[-1].data.polygons: pass
        me = out[-1].data; c = Vector((0,0,-.3)); [fc.flip() for fc in me.polygons if fc.normal.dot(fc.center-c) < 0]; me.update()
    return out
def dai(ten, pts, w0, w1, y, col, pivot=True):
    V_ = []; m = len(pts)
    for i, (x, yy, z) in enumerate(pts):
        x0, _, z0 = pts[max(0,i-1)]; x1, _, z1 = pts[min(m-1,i+1)]; L = math.hypot(x1-x0, z1-z0) or 1; w = (w0+(w1-w0)*i/(m-1))*(1+.15*math.sin(i*1.9)); V_ += [(x-(z1-z0)/L*w*k, yy+y, z+(x1-x0)/L*w*k) for k in (-1,0,1)]
    return tam(ten, V_, [(3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j) for i in range(m-1) for j in (0,1)], col, pivot=pts[0], up=(0,1,0))
@P('botda')
def f():      # suối đục bột đá: d1, d2 chảy trên lưỡi băng; k1…k3 loang ra vịnh
    bang = lambda t: (-4.9+1.5*t+.5*math.sin(t*4), 2.0*(1-t)**1.4+.25+.20, -11.5+5.2*t+.55*t); DUC = lambda P, n: mix(mix('#b8c4d8', '#f0ece4', ss(nz3(P*np.array([1,1,.6]), 2.2), -.3, .4)), '#ffffff', ss(-np.abs(nz3(P, 3, 4)), -.06, -.01)*.7)
    T = [bang(t) for t in np.linspace(.15, 1.0, 14)]; out = [dai('d1', T[:8], .10, .17, .035, DUC), dai('d2', T[7:]+[(T[-1][0]+.06, H.VINH_Y+.05, T[-1][2]+.30)], .17, .26, .035, DUC)]; x0, z0 = T[-1][0]+.1, -5.75
    for k, (L, w0, w1) in enumerate((([(x0, z0), (-2.8,-5.2), (-2.2,-4.7), (-1.5,-4.35)], .30, .60), ([(-1.7,-4.45), (-.8,-4.15), (.2,-4.05), (1.1,-4.1)], .58, .74), ([(.9,-4.1), (1.8,-4.2), (2.8,-4.1), (3.7,-3.9)], .70, .42))):
        xs = np.linspace(0, 3, 10); P_ = [(float(np.interp(t, range(4), [p[0] for p in L])), H.VINH_Y, float(np.interp(t, range(4), [p[1] for p in L]))+.10*math.sin(t*4+k)) for t in xs]; out.append(dai(f'k{k+1}', P_, w0, w1, .040+.006*k, lambda P, n: mix(mix('#8cc8dc', '#dfe8e6', ss(nz3(P*np.array([.7,1,1.6]), 1.5), -.3, .35)), '#ffffff', ss(-np.abs(nz3(P, 2.2, 4)), -.06, -.01)*.6)))
    return out
@P('taono')
def f():      # tảo nở xanh mặt vịnh, t1…t6
    out = []; r = np.random.default_rng(8)
    for k, (x, z, a) in enumerate(((-2.9,-3.5,.80), (-1.2,-3.2,.72), (.5,-3.35,.85), (2.3,-3.2,.80), (-.4,-5.1,.85), (2.9,-4.9,.90))):
        L = [ell((x+a*q*math.cos(t), H.VINH_Y+.05, z+a*.52*q*math.sin(t)), .15*a*(1.25-q*.5), .045, .11*a*(1.25-q*.5)) for i in range(24) for t, q in [(i*2.4, math.sqrt((i+.5)/24))]]; out.append(sculpt(f't{k+1}', [(L, lambda P, n: mix(mix('#2f9c74', '#74d48c', ss(n[:,1]+nz3(P,5)*.5, .2, 1.1)), '#dcf8a8', ss(nz3(P,9,3)+n[:,1]*.3, .35, .7)))], .026, tris_max=900, clay_amp=.003, pivot=(x, H.VINH_Y, z)))
    return out
@P('chankhi')
def f():      # chăn khí ấm quanh quả địa cầu, ba lớp mỏng; gốc ở tâm
    out = []
    for k, (R, c0, c1) in enumerate(((1.24,'#ffb478','#ffe4b0'), (1.38,'#ff9c70','#ffd098'), (1.53,'#ff8c74','#ffc090'))):
        nu, nv = 30, 16; out.append(tam(f'glassyK{k+1}', [(R*math.cos(v)*math.cos(u), R*math.sin(v), R*math.cos(v)*math.sin(u)) for v in np.linspace(-math.pi/2, math.pi/2, nv) for u in np.arange(nu)*2*math.pi/nu], [(j*nu+i, (j+1)*nu+i, (j+1)*nu+(i+1) % nu, j*nu+(i+1) % nu) for j in range(nv-1) for i in range(nu)], lambda P, n, a=c0, b=c1: mix(a, b, ss(n[:,1]+nz3(P,1.5)*.5, -.5, .8)), pivot=(0,0,0)))
    return out
# ── trang 5: biển sâu và thềm nông
def la(ten, c, sd, N_=13):      # lá Charnia: đế tròn bám cát, cuống, hai hàng túi phồng so le, mỗi túi lại có khía
    r = np.random.default_rng(sd); ax = lambda t: (.05*math.sin(t*2.6+sd), .20+1.0*t, .02*math.sin(t*3)); L, KH = [], []; tr = [cap(ax(a), ax(b), .030*(1-.6*a), .030*(1-.6*b)) for a, b in zip(np.linspace(0,.97,8), np.linspace(.14,1,8))]
    for i in range(N_):
        for s in (-1, 1):
            t = (i+(.5 if s > 0 else 0))/N_; w = .30*math.sin(math.pi*min(1, t*.84+.17))**.8+.012; p = np.array(ax(t)); q = p+np.array([s*w*.90, w*.58, .035]); g = (p+q)/2+np.array([0, .035*w/.3, .045]); ra = .052*(1-.42*t); L += [cap(tuple(p), tuple(g), ra*.8, ra), cap(tuple(g), tuple(q), ra, ra*.45)]
    def mau(P, n): d = np.abs(P[:,0]-.05*np.sin((P[:,1]-.2)*2.6+sd)); k = np.sin((d*.9+P[:,1]*.35)*105); return mix(mix(mix(c[0], c[1], ss(d/.24+n[:,2]*.35+nz3(P,5)*.2, .1, 1.0)), c[2], ss(n[:,1]*.5+n[:,2]*.5, .5, .95)*.75), c[0], ss(k, .55, 1)*.28)
    return [sculpt('la', [(L, mau), (tr, mau3(c[0], c[1], c[2])), ([cap((ax(0)[0]*.6,.03,0), ax(.02), .034,.028)], mau3(c[0], c[1], c[2]))], .0125, tris_max=3200, clay_amp=.0014), sculpt('de', [(ell((.02,.025,0), .13,.050,.12), mau3(c[0], c[1], c[2]))], .0120, tris_max=260, clay_amp=.001)]
@P('charnia1')
def f(): return la('c1', ('#a04c8c', '#f09cb0', '#ffe8d4'), 1)
@P('charnia2')
def f(): return la('c2', ('#6058bc', '#ac9cf0', '#f4ecff'), 3)
def tamDK(ten, a, b, h, c, dat=lambda x, y, z: (x, y, z), up=(0,1,0), am=False, R_=11, n6=7):      # c = màu rãnh, màu nếp, màu viền, màu sống lưng
    us = np.linspace(-1, 1, 2*R_*n6+1); ss_ = np.r_[-1, -.96, -.86, -.70, -.50, -.30, -.14, -.05, 0, .05, .14, .30, .50, .70, .86, .96, 1]; m = len(us); V_, Cu, Cs = [], [], []
    for s in ss_:
        q = abs(s); gay = 1-math.exp(-q*22)
        for u in us: f = math.radians(90*u); x = (1-q)*.90*a*u+q*a*math.sin(f); y = s*b*math.cos(f); k = math.cos(2*math.pi*R_*u+(math.pi if s < 0 else 0)*0); e = (1-q**6)*(1-abs(u)**9); V_.append(dat(x, (h*e+.17*h*k*gay*e-.30*h*math.exp(-q*18)*e+.004)*(-1 if am else 1), y)); Cu.append(k*gay); Cs.append(max(q, abs(u)**3))
    Cu, Cs = np.array(Cu), np.array(Cs); q0 = np.abs(np.repeat(ss_, m)); W_ = np.array(V_)
    def mau(P, n): i = np.argmin(((P[:,None,:]-W_[None])**2).sum(2), 1) if len(P) != len(W_) else np.arange(len(P)); k, q, o = Cu[i], Cs[i], q0[i]; return mix(mix(mix(c[0], c[1], ss(k, -.8, .4)), c[2], ss(q, .78, .98)), c[3], np.exp(-o*16)*.75)
    return tam(ten, V_, [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(len(ss_)-1) for i in range(m-1)], mau, up=up)
@P('dickin')
def f(): return tamDK('than', .70, .45, .080, ('#c8586c', '#f8a890', '#ffe8c0', '#a8405c'))      # dẹt như tấm thảm, nhiều khía từ sống lưng toả ra
@P('kimber')
def f():      # Kimberella: vỏ mềm hình bầu dục, diềm quanh chân, vòi dài có hai móng cào. Đầu bên +x
    VO = lambda P, n: mix(mix('#3c8cac', '#84d4d8', ss(n[:,1]+n[:,2]*.25, -.4, .6)), '#f0fff0', ss(nz3(P, 26, 3)+n[:,1]*.35, .35, .6)*.8)
    vo = [ell((0,.088,0), .150,.085,.098)]+[ball((.125*math.cos(t)*q, .090+.083*math.sqrt(max(0,1-q*q*.8)), .080*math.sin(t)*q), .013) for i in range(16) for t, q in [(i*2.4, math.sqrt((i+.5)/16)*.9)]]; diem = [ell((.168*math.cos(t), .028, .115*math.sin(t)), .030,.020,.026) for t in np.arange(20)*2*math.pi/20]
    return [sculpt('vo', [(vo, VO)]+mat_(.0, .0, 0, .001, .001, False)[:0], .0075, tris_max=1500, clay_amp=.0008), sculpt('diem', [(diem+[ell((0,.022,0), .160,.018,.108)], mau3('#e08468', '#ffc4a0', '#fff0dc'))], .0078, tris_max=1100, clay_amp=.0006), sculpt('voi', [([cap((.135,.055,0), (.215,.085,.0), .036,.028), cap((.21,.085,0), (.275,.045,0), .026,.020)], mau3('#e08468', '#ffc4a0', '#fff0dc')), ([cap((.270,.045,s*.008), (.300,.008,s*.030), .010,.006) for s in (-1,1)], '#8c5a78'), ([ell((.205,.104,s*.026), .012,.014,.010) for s in (-1,1)], DEN), ([ball((.209,.109,s*.031), .0045) for s in (-1,1)], '#ffffff')], .0058, tris_max=900, clay_amp=.0004, pivot=(.13,.055,0))]
@P('thamvk')
def f():      # thảm vi khuẩn dưới đáy và vết cào hình nan quạt v1…v4
    n = 34; bo = lambda a, q: (.95*q*(1+.10*math.sin(3*a)+.05*math.sin(7*a))*math.cos(a), .58*q*(1+.08*math.sin(2*a+1))*math.sin(a)); V_ = [(*[bo(a,q)[0]], y, bo(a,q)[1]) for q, y in ((1.04,-.05), (1,.020), (.93,.036), (.6,.040), (.3,.040)) for a in np.arange(n)*2*math.pi/n]+[(0,.040,0)]
    out = [tam('tham', V_, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(4) for i in range(n)]+[(4*n+i, 4*n+(i+1) % n, 5*n) for i in range(n)], lambda P, nn: mix(mix('#c8a878', '#e6d8a4', ss(nz3(P, 3.2), -.4, .4)), '#f4ecc0', ss(-np.abs(nz3(P*np.array([1,1,1.5]), 5, 4)), -.10, -.01)*.7), up=(0,1,0))]
    for k in range(4):
        L = [cap((.30+.10*k+(.05)*math.cos(a), .041, .0+.05*math.sin(a)), (.30+.10*k+(.20)*math.cos(a), .041, .22*math.sin(a)), .010,.007) for a in np.linspace(-.85,.85,6)]; out.append(sculpt(f'v{k+1}', [(L, '#e8bc98')], .0075, tris_max=420, clay_amp=0, pivot=(.30+.10*k,.04,0)))
    return out
@P('vococ')
def f():      # vỏ cứng như những chiếc cốc chồng lên nhau; lỗ khoan nhỏ ở cốc thứ tư
    p, out, L = np.array([0,.0,0.]), [], []; C0 = mau3('#c8745c', '#f8c894', '#fffaea'); d = np.array([.10,1,0.])
    for i in range(7):
        u = d/np.linalg.norm(d); e = p+u*.155; a = .078+.012*i; L += [cyl(tuple(p), tuple(e), a*.60, a*1.10, n=24)]; L += [ring((float(e[0]), float(e[1]), 0), a*1.10, .019, axis='y', n=22)]; cuoi = (e, a)
        if i == 3: lo = (p+e)/2+np.array([-.02,.012,0]); ra = a*.93
        p = p+u*.128; d = d+np.array([(-.05,-.06,-.03,.03,.05,.05,.04)[i],0,0])
    out.append(sculpt('vo', [(L, lambda P, n: mix(C0(P, n), '#b4604c', ss(-n[:,1], .35, .9)*.5)), (ell((float(cuoi[0][0]), float(cuoi[0][1])+.004, 0), cuoi[1]*.98,.016,cuoi[1]*.98), '#9c5a5c'), (ell((0,.0,0), .16,.045,.14), mau3('#c89080', '#f0cca8', '#fff0d8'))], .0100, tris_max=2600, clay_amp=.0010))
    z = ra*.98; out.append(sculpt('lo', [(ell((float(lo[0]), float(lo[1]), z), .021,.021,.012), '#5c3448'), (ring((float(lo[0]), float(lo[1]), z), .026, .006, axis='z', n=18), '#fff4dc')], .0036, tris_max=420, clay_amp=0, pivot=(float(lo[0]), float(lo[1]), z))); return out
@P('phienda')
def f():      # phiến đá đỏ ở Úc ngày nay, in dấu Dickinsonia, dựng trên giá gỗ
    r = np.random.default_rng(6); vien = [(.62*(1+.07*math.sin(3*t)+r.uniform(-.04,.04))*math.copysign(abs(math.cos(t))**.6, math.cos(t)), .66+.44*(1+r.uniform(-.05,.05))*math.copysign(abs(math.sin(t))**.6, math.sin(t))) for t in np.arange(20)*2*math.pi/20]
    o = sculpt('da', [(extr(vien, .11), lambda P, n: mix(mix('#b4583c', '#e89868', ss(nz3(P,3)+n[:,2]*.4, -.4, .8)), '#ffd0a0', ss(nz3(P,8,2)+n[:,1]*.5, .25, .8)*.6))], .0150, tris_max=1500, clay_amp=.0030); ca, sa = math.cos(.35), math.sin(.35)
    dau = tamDK('dau', .44, .28, .030, ('#8c4438', '#eca07c', '#b4604c', '#7c3a38'), dat=lambda x, y, z: (x*ca+z*sa, .68+x*sa-z*ca, .060+y), up=(0,0,1), R_=10, n6=5)
    return [o, dau, sculpt('gia', [([cap((s*.36,.0,.16), (s*.30,.34,-.03), .034,.030) for s in (-1,1)]+[cap((0,.0,-.34), (0,.70,-.09), .032,.028), cap((-.44,.20,.07), (.44,.20,.07), .034)], WOOD), ([ball((s*.45,.20,.07), .045) for s in (-1,1)], BRASS)], .0140, tris_max=900, clay_amp=0)]
@P('luoi')
def f():      # lưới nắng lung linh trên cát. Nút glassyGon
    r = np.random.default_rng(16); V_, F_ = [], []; sx, sz = .66, .56; J = {}
    def q(i, j):
        if (i,j) not in J: J[i,j] = (i*sx*.5+r.uniform(-.13,.13), j*sz+(.18 if (i+j) % 2 else -.18)*.9+r.uniform(-.10,.10))
        return J[i,j]
    def canh(a, b):
        (x0,z0), (x1,z1) = a, b; L = math.hypot(x1-x0, z1-z0); nx, nz = -(z1-z0)/L, (x1-x0)/L; c = r.uniform(-.06,.06); w = r.uniform(.010,.024); k0 = len(V_)
        for t in np.linspace(0,1,6): m = math.sin(math.pi*t); x, z = x0+(x1-x0)*t+nx*c*m, z0+(z1-z0)*t+nz*c*m; ww = w*(1.5-.95*m); V_.extend([(x+nx*ww,0,z+nz*ww), (x-nx*ww,0,z-nz*ww)])
        for i in range(5): F_.append((k0+2*i, k0+2*i+2, k0+2*i+3, k0+2*i+1))
    for j in range(-3, 4):
        for i in range(-10, 10):
            if (i/10)**2+(j/3.4)**2 > r.uniform(.7,1.05): continue
            canh(q(i,j), q(i+1,j)); (i+j) % 2 and canh(q(i,j), q(i,j+1))
    return tam('glassyGon', V_, F_, '#fffce4', up=(0,1,0))
@P('tem')
def f():      # hình dán câu kết: quả cầu tuyết
    return sculpt('tem', [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.014), .049,.049, n=30), lambda P, n: mix('#3c7cc8', '#9cd4f4', ss(P[:,1], -.04, .04))), (ell((0,0,.014), .034,.034,.010), lambda P, n: mix(mix('#a8d4f4', '#ffffff', ss(n[:,1]+n[:,0]*-.3+.3, -.3, .5)), '#5ca8dc', ss(-np.abs(nz3(P, 60, 3)), -.05, -.01)*.7)), ([ball((x,y,.016), .0036) for x, y in ((-.040,.014), (.038,.020), (.030,-.032), (-.030,-.034), (.0,.042))], '#ffffff')], .0030, tris_max=1100, clay_amp=0)
P.run()
