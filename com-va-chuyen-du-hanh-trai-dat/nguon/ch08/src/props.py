# đồ vật chương 8
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
from dat import *
P = Props('/home/user/book/ch08/src/_raw/props')
DEN = '#4a3050'; VANG = lambda P, n: mix('#d08a4c', '#ffe4a8', ss(n[:,1]+n[:,2]*.3, -.4, .9)); TIMM = lambda P, n: mix('#5c3ca0', '#b894ec', ss(n[:,1]+n[:,2]*.35, -.5, 1.0)); HG = lambda P, n: mix('#d4608c', '#ffb8cc', ss(n[:,1]+n[:,2]*.35, -.5, .9))
def tam(name, V_, F_, col, pivot=None):      # lưới mỏng tự vẽ
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def mau3(a, b, c): return lambda P, n: mix(mix(a, b, ss(n[:,1]+n[:,2]*.35, -.7, .35)), c, ss(n[:,1]*.8+n[:,2]*.5, .55, 1.1))
def mat_(x, y, z, r=.030, dx=.055, cuoi=True):      # mắt có đốm sáng, má hồng, miệng cười; nhìn về +z
    L = [([ell((x+s*dx, y, z), r*.82, r, r*.55) for s in (-1,1)], DEN), ([ell((x+s*dx-.28*r, y+.36*r, z+r*.42), r*.36, r*.36, r*.26) for s in (-1,1)], '#ffffff'), ([ell((x+s*dx*1.62, y-1.0*r, z-r*.25), r*.62, r*.42, r*.34) for s in (-1,1)], '#ff8ca0')]
    if cuoi: L.append((tube([(x+dx*.48*math.cos(t), y-.85*r+.55*r*math.sin(t), z+r*.18) for t in np.radians(np.linspace(200,340,7))], r*.17), DEN))
    return L
DATDO = lambda P, n: mix(mix('#7c3c50', '#c8644c', ss(n[:,1]+nz3(P,5)*.5, -.6, .6)), '#f4b890', ss(n[:,1], .55, 1.1)*.7)
# ── trang 1
@P('dinh')
def f():      # đinh sắt khổng lồ cắm xiên: thân thép; g1..g6 là các khúc gỉ mọc dần từ mũ xuống
    TH = lambda P, n: mix(mix('#4c648c', '#a8c0d8', ss(n[:,0]*-.5+n[:,2]*.6+n[:,1]*.4, -.6, .6)), '#f4faff', ss(n[:,0]*-.5+n[:,2]*.7+n[:,1]*.5, .72, 1.0)); H = 2.55
    GI = lambda P, n: mix(mix('#7c3030', '#d0643c', ss(nz3(P, 5, 3, 2)+n[:,2]*.25, -.35, .35)), '#f4a45c', ss(nz3(P, 9, 8), .18, .5)*.8); out = [sculpt('thep', [(cap((0,-.12,0), (0,.42,0), .035,.105), TH), (cap((0,.42,0), (0,H-.10,0), .105,.115), TH), ([ring((0,H-.30-.09*i,0), .112, .020, axis='y', n=24) for i in range(4)], TH), (lathe(curve([(0,H-.10),(.15,H-.09),(.33,H-.03),(.345,H+.03),(.26,H+.075),(0,H+.10)],3), n=36), TH)], .0230, tris_max=1900, clay_amp=0)]
    r = np.random.default_rng(3); C = [(H+.12,H-.14), (H-.06,H-.62), (H-.56,H-1.10), (H-1.02,H-1.58), (H-1.50,H-2.02), (H-1.94,H-2.58)]
    for k, (a, b) in enumerate(C):
        if k == 0: L = [lathe(curve([(0,H-.115),(.16,H-.112),(.345,H-.045),(.365,H+.03),(.275,H+.095),(0,H+.118)],3), n=36)]
        else:
            q = lambda y: .035+.07*min(1, max(0, (y+.12)/.54)) if y < .42 else .105+.01*(y-.42)/2.0
            L = [cap((0,b,0), (0,a,0), q(b)+.013, q(a)+.013)]+([ring((0,H-.30-.09*i,0), .116, .026, axis='y', n=24) for i in range(4)] if k == 1 else [])+[ell((math.cos(t)*(q(y)+.006), y, math.sin(t)*(q(y)+.006)), .045,.06,.045) for t, y in ((r.uniform(0,6.28), r.uniform(b,a)) for _ in range(7))]
        out.append(sculpt(f'g{k+1}', [(L, GI)], .0210, tris_max=620, clay_amp=.007, pivot=(0, a, 0)))
    return out
@P('bodat')
def chan_dinh(): return sculpt('bo', [([ell((math.cos(a)*.24,.02,math.sin(a)*.20), .15+.03*(i%3),.10,.13) for i, a in enumerate(np.arange(7)*.9)], DATDO)], .0200, tris_max=520, clay_amp=.003)
@P('vklam')
def f():      # chuỗi vi khuẩn lam trong vòng nhớ của Lịch Nhỏ
    L = [(ring((0,0,0), .335, .018, axis='z', n=40), '#fff6e0'), (cyl((0,0,-.018), (0,0,-.006), .33,.33, n=40), lambda P, n: mix('#dff6ff', '#8cccec', ss(np.hypot(P[:,0],P[:,1]), .08, .32))), ([ball((.20,-.33,0), .035), ball((.25,-.42,0), .022)], '#fff6e0')]
    X = [(-.215+.072*i, .030*math.sin(i*1.3)-.03) for i in range(7)]; L += [([ell((x,y,.03), .043,.048,.040) for x, y in X[:6]], mau3('#1c8c80', '#44d0a8', '#d4ffd8')), (ell((X[6][0]+.012,X[6][1],.035), .062,.060,.052), mau3('#1c8c80', '#44d0a8', '#d4ffd8'))]+mat_(X[6][0]+.016, X[6][1]+.008, .086, .015, .026)
    L += [([ball((x,y,.03), s) for x, y, s in ((-.16,.10,.024), (-.07,.17,.030), (.03,.11,.020), (.10,.21,.026), (-.01,.25,.018))], '#ffffff')]; return sculpt('vklam', L, .0062, tris_max=2600, clay_amp=0)
# ── trang 2
@P('tb')
def f():      # tảng đá vũ trụ: gốc ở tâm đá, đuôi lửa hướng lên (0,1,0)
    r = np.random.default_rng(2); DA = lambda P, n: mix(mix('#5c3c60', '#a8707c', ss(n[:,1]*-.3+n[:,2]*.6+nz3(P,3)*.6, -.5, .6)), '#ffb45c', np.maximum(ss(-n[:,1]+nz3(P,4)*.5, .35, 1.0), ss(-np.abs(nz3(P, 2.6, 5)), -.05, -.01)*.9))
    L = [ell((0,0,0), .50,.44,.46), ell((.24,-.10,.10), .30,.28,.30), ell((-.26,.08,.08), .28,.28,.28)]
    return [sculpt('da', [(L, DA)], .0300, tris_max=900, clay_amp=.008),
            sculpt('duoi', [([cap((0,.12,0), (0,1.9,0), .47,.24), cap((.0,1.8,0), (.0,3.9,0), .24,.02)], lambda P, n: mix('#fff2a8', '#ff8c44', ss(P[:,1], .3, 3.0))), ([cap((s*.30,.10,a), (s*.50,1.5+.4*abs(a),a), .20,.03) for s in (-1,1) for a in (-.12,.2)], lambda P, n: mix('#ffc85c', '#ff6c4c', ss(P[:,1], .2, 1.7))), ([ball((s*.16,3.0+.5*s,.1), .10) for s in (-1,1)], '#ffd48c')], .0500, tris_max=1100, clay_amp=.004)]
def luoihe(name, rr, col, n=72, seed=1, amp=.07, pivot=None, kd=.0):
    V_, F_ = [], []
    for j, (q, y) in enumerate(rr):
        for i in range(n): a = 2*math.pi*i/n; w = 1+.035*math.sin(3*a+1)+.022*math.sin(7*a+q); bo = amp*min(1, q/2)*nz3(np.array([[math.cos(a)*q*.9, 0, math.sin(a)*q*.9]]), 1.0, seed)[0]; V_.append((q*w*math.cos(a), y+bo+(.10*max(0, y-.3)*math.sin(9*a+q*2)), q*w*math.sin(a)))
    m = len(rr); F_ = [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(m-1) for i in range(n)]; ob = tam(name, V_, F_, col, pivot); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if sum(f.normal.z*f.calc_area() for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    bm.to_mesh(ob.data); bm.free(); return ob
@P('hoto')
def f():      # hố va chạm nhiều vành. Gốc ở tâm đáy; nghiêng theo sườn đất khi đặt. Nút: ho, lua (đá nóng chảy giữa các vành)
    pr = []; 
    for (a, ya), (b, yb) in zip(PH, PH[1:]): pr += [(a+(b-a)*t, ya+(yb-ya)*(t*t*(3-2*t))) for t in (0,.5)]
    pr[0] = (.02, pr[0][1]); pr.append(PH[-1])
    def col(P, n): q = np.hypot(P[:,0], P[:,2]); hh = nz3(P*np.array([1,2,1]), 1.1); c = mix(mix('#8c3c48', '#d8704c', ss(n[:,1]*.5+n[:,2]*.45+hh*.3, -.2, .75)), '#fcd0a4', ss(P[:,1]+hh*.10, .36, .95)*.95); c = mix(c, '#5c4484', ss(-n[:,2]-n[:,0]*.2+hh*.2, -.05, .6)*.62); c = mix(c, '#6c3c5c', ss(-P[:,1], -.14, -.05)*ss(-q, -3.9, -3.4)*.7); return mix(c, '#dc7c58', ss(q, 6.2, 6.8))
    def lc(P, n): return mix('#ff7a34', '#ffe27c', ss(nz3(P, 2.4, 4)+.3*np.sin(np.arctan2(P[:,2],P[:,0])*9), -.3, .5))
    return [luoihe('ho', pr, col), luoihe('lua', [(1.22,.085), (1.4,.155), (1.75,.165), (2.0,.155), (2.14,.10)], lc, amp=.02)]
@P('khoi')
def f():      # cụm bụi tròn mềm đỏ hồng
    return sculpt('khoi', [([ell((0,0,0), .50,.42,.42), ell((.38,.10,.08), .34,.30,.30), ell((-.36,.06,.10), .36,.31,.32), ell((.08,.30,.02), .34,.28,.30), ell((-.10,-.12,.26), .28,.24,.22)], lambda P, n: mix(mix('#b0688c', '#f4b494', ss(n[:,1]+n[:,2]*.2, -.5, .6)), '#fff0d8', ss(n[:,1]+n[:,2]*.2, .5, 1.1)))], .038, tris_max=460, clay_amp=.004)
@P('vong')
def f(): return sculpt('glassyVong', [(ring((0,0,0), 1.0, .05, axis='y', n=48), '#fff4cc')], .03, tris_max=700, clay_amp=0)
@P('xe')
def f():      # ô tô đồ chơi nhỏ: gốc dưới bánh, đầu xe hướng +x
    X = [(cap((-.34,.20,0), (.34,.20,0), .13,.13), mau3('#2c7cb4', '#5cb8e4', '#e0f8ff')), (box((0,.20,0), .40,.085,.20,.05), mau3('#2c7cb4', '#5cb8e4', '#e0f8ff')), (box((-.05,.37,0), .22,.11,.17,.07), '#fff4dc'), ([box((-.05,.385,s*.168), .15,.055,.012,.01) for s in (-1,1)], '#5c7ca8'), ([ell((.41,.22,s*.12), .03,.04,.04) for s in (-1,1)], '#ffe070'), ([cyl((x,.10,s*.15), (x,.10,s*.23), .10,.10, n=20) for x in (-.24,.24) for s in (-1,1)], '#4a3c5c'), ([cyl((x,.10,s*.225), (x,.10,s*.24), .045,.045, n=14) for x in (-.24,.24) for s in (-1,1)], '#fff0c8')]
    return sculpt('xe', X, .0125, tris_max=1500, clay_amp=0)
CAU = lambda t: (-5.35+10.7*t, 1.05+1.25*math.sin(math.pi*t), 2.3*math.sin(math.pi*t))
@P('cau')
def f():      # đường chấm sáng bắc qua hố, từ vành này sang vành kia
    return sculpt('cau', [([ell(CAU(t), .13,.045,.09) for t in np.linspace(0,1,25)], '#fff2b0'), ([cap(tuple(np.array(CAU(e))+[0,-.5,0]), tuple(np.array(CAU(e))+[0,.75,0]), .05) for e in (0,1)], '#fff6e6'), ([box(tuple(np.array(CAU(e))+[.24,.58,0]), .22,.14,.02,.01) for e in (0,1)], '#ef5c5c')], .03, tris_max=1500, clay_amp=0)
# ── trang 3
RB = 1.10
@P('ban')
def f():      # bàn nước tròn của Lịch Nhỏ: chân loe, chậu rộng, vành đồng có vạch, mặt nước xanh. Mặt nước ở y .60
    LAMM = lambda P, n: mix(mix('#245c98', '#5cacdc', ss(n[:,1]*.5+n[:,2]*.5, -.4, .7)), '#d4f0fc', ss(n[:,1], .8, 1.0)*.5)
    de = sculpt('de', [(lathe(curve([(0,0),(.62,0),(.66,.05),(.44,.12),(.34,.22),(.40,.32),(.80,.40),(1.10,.50),(1.20,.62),(1.17,.69),(1.10,.68),(1.08,.58),(0,.55)], 3), n=64), LAMM), (ring((0,.69,0), 1.145, .040, n=64), VANG), (ring((0,.13,0), .46, .030, n=48), VANG), ([ell((math.cos(a)*1.185,.60,math.sin(a)*1.185), .045,.045,.045) for a in np.arange(12)*2*math.pi/12+.26], '#ffd468'), ([cap((math.cos(a)*1.115,.728,math.sin(a)*1.115), (math.cos(a)*1.165,.728,math.sin(a)*1.165), .009) for a in np.arange(36)*2*math.pi/36], '#9c5c3c')], .0210, tris_max=3600, clay_amp=0)
    n = 48; V_ = [(0,.60,0)]+[(RB*q*math.cos(a), .60+.006*math.sin(a*6+q*20), RB*q*math.sin(a)) for q in (.2,.4,.6,.8,.92,1.0) for a in np.arange(n)*2*math.pi/n]; F_ = [(0,1+(k+1)%n,1+k) for k in range(n)]+[(1+n*j+k, 1+n*j+(k+1)%n, 1+n*(j+1)+(k+1)%n, 1+n*(j+1)+k) for j in range(5) for k in range(n)]
    nuoc = tam('nuoc', V_, F_, lambda P, nn: mix(mix('#2c94c4', '#5cc4dc', ss(nz3(P, 3.0)+.2, -.3, .5)), '#a8ecec', ss(np.hypot(P[:,0],P[:,2]), .82, 1.08)*.8))
    L = []
    for k in range(5):
        R_, a0 = .26+.16*k, k*1.9
        for h in range(3): L.append(tube([((R_+.02*math.sin(t*7+h))*math.cos(t), .607, (R_+.02*math.sin(t*7+h))*math.sin(t)) for t in np.linspace(a0+h*2.1, a0+h*2.1+1.1-.1*k, 10)], .0065))
    return [de, nuoc, sculpt('song', [(L, '#d8f8fc')], .0060, tris_max=1100, clay_amp=0)]
MD = [('#a84c44', '#dc7c54', '#f8c89c'), ('#b46c34', '#eca850', '#ffe4a4'), ('#8c4064', '#cc6c80', '#f8bcb8'), ('#9c5844', '#d09468', '#f8dcb0'), ('#7c4c7c', '#b47ca8', '#ecc8dc')]
def manhdat(k):
    c = tam_(k); q = [((x-c[0])*.985, (z-c[1])*.985) for x, z in manh(k)]; r = np.random.default_rng(40+k); a, b, d = MD[k]
    from_ = [(x, -z) for x, z in q]; y = lambda P: P[:,1]; L = [(extr(from_, .075, (0,.0,0), (-90,0,0)), lambda P, n: mix(mix(a, b, ss(n[:,1]+nz3(P,9)*.4, -.2, .8)), d, ss(nz3(P, 7, k), .12, .42)*ss(n[:,1], .4, .9)*.8))]
    pts = np.array(q); ok = []
    for _ in range(300):
        p = r.uniform(pts.min(0), pts.max(0)); ins = sum(((z1 > p[1]) != (z2 > p[1])) and p[0] < (x2-x1)*(p[1]-z1)/(z2-z1)+x1 for (x1,z1), (x2,z2) in zip(q, q[1:]+q[:1])) % 2
        if ins and np.min(np.hypot(*(pts-p).T)) > .055 and all(math.hypot(*(p-o)) > .075 for o in ok): ok.append(p)
    L.append(([ell((p[0],.038,p[1]), .034,.022+.014*(i%3),.030) for i, p in enumerate(ok[:9])], lambda P, n: mix(b, d, ss(n[:,1]+P[:,1]*6, .2, 1.1)))); return sculpt('m', L, .0085, tris_max=900, clay_amp=.0016)
for k_ in range(5): P(f'm{k_}')(lambda k_=k_: manhdat(k_))
@P('nuim')
def f():      # dãy núi dồn lên ở chỗ các mảnh dính nhau: n1..n4 theo bốn đường nối, n5 quanh mảnh giữa. Gốc: tâm bàn, mặt mảnh đất
    out = []; C = lambda P, n: mix(mix('#7c3c58', '#d07858', ss(n[:,1]+P[:,1]*5, -.3, .9)), '#fff0d8', ss(P[:,1]+nz3(P,14)*.02, .085, .13))
    for k in range(4):
        L = []
        for i, t in enumerate(np.linspace(.12,.88,6)): x, z = nan_(k, t); h = (.10,.14,.12,.15,.11,.08)[(i+k) % 6]; L.append(cap((x,.02,z), (x,h,z), .050,.010))
        out.append(sculpt(f'n{k+1}', [(L, C)], .0090, tris_max=560, clay_amp=.002, pivot=(*[nan_(k,.5)[0], .02, nan_(k,.5)[1]],)))
    L = [cap((trong(a)*math.cos(a),.02,trong(a)*math.sin(a)), (trong(a)*math.cos(a),.09+.03*(i%3),trong(a)*math.sin(a)), .044,.010) for i, a in enumerate(np.arange(11)*2*math.pi/11)]; out.append(sculpt('n5', [(L, C)], .0090, tris_max=900, clay_amp=.002, pivot=(0,.02,0))); return out
@P('banhquy')
def f():      # bánh quy tròn to của Tí, bẻ được làm ba: b1 b2 b3. Mặt bánh nhìn +z
    R_ = .165; CAT = [(90, 205), (205, 325), (325, 450)]; out = []
    for k, (a0, a1) in enumerate(CAT):
        def nd(a, t): w = .020*math.sin(t*12+a); A = math.radians(a); return (R_*t*math.cos(A)-w*math.sin(A), R_*t*math.sin(A)+w*math.cos(A))
        q = [nd(a0%360, t) for t in np.linspace(0,1,7)]+[(R_*(1+.03*math.sin(math.radians(a)*12))*math.cos(math.radians(a)), R_*(1+.03*math.sin(math.radians(a)*12))*math.sin(math.radians(a))) for a in np.linspace(a0, a1, 12)[1:-1]]+[nd(a1%360, t) for t in np.linspace(1,0,7)][:-1]
        ch = [(R_*u*math.cos(math.radians(a0+(a1-a0)*v)), R_*u*math.sin(math.radians(a0+(a1-a0)*v))) for u, v in ((.45,.5),(.74,.24),(.72,.74))]
        out.append(sculpt(f'b{k+1}', [(extr(q, .034), lambda P, n: mix(mix('#b06c34', '#eab468', ss(n[:,2]+nz3(P,24)*.3, -.3, .8)), '#ffe2a4', ss(nz3(P,30,4), .2, .5)*.6)), ([ell((x,y,.018), .022,.020,.014) for x, y in ch], '#6c3c38')], .0052, tris_max=700, clay_amp=.0008))
    return out
@P('ngay')
def f():      # giá địa cầu đo ngày: vành 24 hạt như mặt đồng hồ, h1..h6 mỗi nút ba hạt vàng (18 giờ), h7 một mẩu nhỏ. Tâm địa cầu y 1.15
    Y, R_ = 1.15, .56; A = lambda i: math.radians(90-15*i-7.5); p = lambda i, r_=R_: (r_*math.cos(A(i)), Y+r_*math.sin(A(i)), 0)
    out = [sculpt('gia', [(lathe(curve([(0,0),(.30,0),(.31,.04),(.12,.09),(.055,.16),(.05,.50),(0,.52)],3), n=36), mau3('#245c98', '#5cacdc', '#d4f0fc')), (ring((0,Y,0), R_, .030, axis='z', n=56), VANG), (ring((0,.045,0), .285, .018, n=40), VANG), ([ell((*p(i)[:2],.02), .046,.046,.034) for i in range(24)], '#4c6494'), (cap((0,Y+R_+.02,0), (0,Y+R_+.10,0), .035,.020), '#ef6a5c')], .0120, tris_max=3400, clay_amp=0)]
    for k in range(6): out.append(sculpt(f'h{k+1}', [([ell((*p(3*k+j)[:2],.036), .054,.054,.040) for j in range(3)], mau3('#f0a030', '#ffd850', '#fffbd0'))], .0090, tris_max=420, clay_amp=0, pivot=p(3*k+1)))
    q = p(18); out.append(sculpt('h7', [(ell((q[0],q[1]-.010,.040), .022,.040,.034), mau3('#f0a030', '#ffd850', '#fffbd0'))], .0070, tris_max=160, clay_amp=0, pivot=q))
    DT = lambda P, n: (lambda v, s: mix(mix('#2c7cc0', '#58b4e0', ss(s, -.4, .5)), mix('#b85c48', '#eca870', ss(s, -.3, .5)), ss(v, .07, .13)))(nz3(P-np.array([0,Y,0]), 3.4, 21), nz3(P, 9))
    out.append(sculpt('qua', [(ball((0,Y,0), .36), DT), ([ell((.36*math.cos(a)*math.cos(b),Y+.365*math.sin(b),.36*math.sin(a)*math.cos(b)), .085,.032,.085) for a, b in ((.5,.3),(2.2,-.35),(3.9,.5),(5.3,-.1))], '#ffffff')], .0110, tris_max=1800, clay_amp=0, pivot=(0,Y,0))); return out
# ── trang 4, 5: kính lúp vỏ sò khổng lồ
R, CYM = 1.20, 1.66
@P('man')
def f():      # màn phóng to hình kính lúp viền vỏ sò, cán cắm xuống bệ đá tím. Gốc ở mặt cát
    k = 44; V_ = [(0,CYM,0)]+[(R*q*math.cos(a), CYM+R*q*math.sin(a), 0) for q in (.35,.7,.9,1.0) for a in np.arange(k)*2*math.pi/k]; F_ = [(0,1+i,1+(i+1)%k) for i in range(k)]+[(1+k*j+i, 1+k*(j+1)+i, 1+k*(j+1)+(i+1)%k, 1+k*j+(i+1)%k) for j in range(3) for i in range(k)]
    nen = tam('nen', V_, F_, lambda P, n: mix(mix('#fff6fc', '#e4d0fc', ss(np.hypot(P[:,0],P[:,1]-CYM), .1, .85)), '#ac8ce4', ss(np.hypot(P[:,0],P[:,1]-CYM), .80, 1.2)))
    A = np.arange(18)*2*math.pi/18; u = np.array([math.cos(math.radians(-48)), math.sin(math.radians(-48))]); p0 = np.array([0,CYM])+u*(R+.14); p1 = np.array([p0[0]+.55*(p0[1]-.10)/1.0, .06])
    khung = sculpt('khung', [([ell((math.cos(a)*(R+.11), CYM+math.sin(a)*(R+.11), -.01), .205,.205,.085) for a in A[::2]], TIMM), ([ell((math.cos(a)*(R+.11), CYM+math.sin(a)*(R+.11), -.01), .205,.205,.085) for a in A[1::2]], HG), (ring((0,CYM,.045), R+.025, .062, axis='z', n=56), lambda P, n: mix('#e0988c', '#fff0d0', ss(n[:,1]*.6+n[:,2]*.6, -.3, .9))), ([ball((math.cos(a)*(R+.215), CYM+math.sin(a)*(R+.215), .055), .040) for a in A], '#fffaf4'),
        (cap((p0[0],p0[1],-.02), (p1[0],p1[1],.02), .115,.135), TIMM), ([ring((p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t, 0), .125, .030, axis='y', n=24) for t in (.12,.30)], VANG), (cap((-.80,CYM-1.02,-.04), (-1.02,.05,-.12), .070,.085), TIMM),
        ([ell((p1[0],.03,.0), .42,.16,.32), ell((p1[0]+.20,.02,.14), .24,.13,.2), ell((-1.02,.02,-.10), .28,.12,.24)], lambda P, n: mix(mix('#5c489c', '#a884d4', ss(n[:,1], -.4, .7)), '#f4d4f0', ss(n[:,1], .7, 1.0))), (ell((0,CYM+R+.30,.02), .13,.12,.09), lambda P, n: mix('#e0603c', '#ffc46c', ss(n[:,1]+n[:,2]*.4, -.5, .8)))], .0200, tris_max=4200, clay_amp=0)
    mo = tam('glassyMo', [(0,CYM,.20)]+[((R-.03)*q*math.cos(a), CYM+(R-.03)*q*math.sin(a), .20-.10*q*q) for q in (.5,1.0) for a in np.arange(k)*2*math.pi/k], [(0,1+i,1+(i+1)%k) for i in range(k)]+[(1+i, 1+k+i, 1+k+(i+1)%k, 1+(i+1)%k) for i in range(k)], lambda P, n: mix('#ecd8fc', '#bca0e8', ss(nz3(P, 2.2), -.4, .5)))
    return [nen, khung, mo]
@P('tebao')
def f():      # tế bào có nhân. Gốc ở tâm. Nút: nen (bụng hồng), vien (màng), hat, nhan (nhân tím), mat, tay (hai tay ôm vi khuẩn, bên trái), sach (sách vàng bật ra từ nhân)
    n = 64; rr = lambda a: .84*(1+.035*math.sin(3*a+.5)+.025*math.sin(5*a+2)); V_ = [(0,0,.10)]+[(rr(a)*q*math.cos(a), rr(a)*q*math.sin(a), .10-.10*q*q) for q in (.3,.6,.85,1.0) for a in np.arange(n)*2*math.pi/n]; F_ = [(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+n*j+i, 1+n*(j+1)+i, 1+n*(j+1)+(i+1)%n, 1+n*j+(i+1)%n) for j in range(3) for i in range(n)]
    nen = tam('nen', V_, F_, lambda P, nn: mix(mix('#ffd8e4', '#ff9cbc', ss(np.hypot(P[:,0],P[:,1])+nz3(P,3)*.08, .15, .75)), '#f4749c', ss(np.hypot(P[:,0],P[:,1]), .72, .86)))
    vien = sculpt('vien', [(tube([(rr(a)*math.cos(a), rr(a)*math.sin(a), .01) for a in np.linspace(0, 2*math.pi, 80)], .048), mau3('#d04880', '#ff94b4', '#fff0f4'))], .0160, tris_max=1900, clay_amp=0)
    r = np.random.default_rng(6); H = []
    while len(H) < 34:
        a, q = r.uniform(0,6.28), r.uniform(.2,.72); p = (q*math.cos(a), q*math.sin(a))
        if math.hypot(p[0], p[1]+.06) > .38 and not (abs(p[0]) < .32 and p[1] > .26) and math.hypot(p[0]+.42,p[1]+.30) > .24 and all(math.hypot(p[0]-h[0],p[1]-h[1]) > .10 for h in H): H.append(p)
    z = lambda p: .10-.10*(math.hypot(*p)/.84)**2+.012
    hat = sculpt('hat', [([ball((*p,z(p)), .022+.010*(i%3)) for i, p in enumerate(H[::3])], '#ffe9a8'), ([ball((*p,z(p)), .020+.008*(i%3)) for i, p in enumerate(H[1::3])], '#c49cf0'), ([ell((*p,z(p)), .045,.026,.02) for i, p in enumerate(H[2::3])], '#ff7ca0')], .0110, tris_max=1500, clay_amp=0)
    N0 = (0,-.06,.13); nhan = sculpt('nhan', [(ell(N0, .275,.262,.125), mau3('#5c34a8', '#9c6ce4', '#e0c8ff')), (ring((0,-.06,.205), .175, .014, axis='z', n=36), '#c8a4f8'), ([ell((.13*math.cos(a),-.06+.12*math.sin(a),.235), .020,.020,.010) for a in np.arange(6)*2*math.pi/6+.3], '#d8bcff'), (ell((-.10,.05,.232), .055,.035,.012), '#f4e8ff')], .0120, tris_max=1500, clay_amp=0, pivot=N0)
    mat = sculpt('mat', mat_(0, .42, .105, .056, .125), .0100, tris_max=900, clay_amp=0)
    tay = sculpt('tay', [(tube([(-.78,.20,.02), (-.96,.22,.05), (-1.08,.13,.07)], .085,.060), mau3('#d04880', '#ff94b4', '#fff0f4')), (tube([(-.76,-.26,.02), (-.95,-.30,.05), (-1.08,-.22,.07)], .085,.060), mau3('#d04880', '#ff94b4', '#fff0f4'))], .0140, tris_max=700, clay_amp=0, pivot=(-.78,-.03,.02))
    S0 = (0,-.05,.30); trang = lambda s: extr([(0,-.155), (s*.24,-.125), (s*.24,.165), (0,.135)], .040, S0, (0,-s*16,0)); bia = lambda s: extr([(0,-.18), (s*.27,-.15), (s*.27,.19), (0,.16)], .018, (S0[0],S0[1],S0[2]-.035), (0,-s*16,0))
    sach = sculpt('sach', [([bia(-1), bia(1)], '#e8862c'), ([trang(-1), trang(1)], '#fffaea'), ([cap((s*.05,S0[1]+.085-.055*i,S0[2]+.042+.012), (s*(.20-.03*(i%2)),S0[1]+.095-.055*i,S0[2]+.082), .0085) for s in (-1,1) for i in range(4)], '#9c6ce4')], .0085, tris_max=1100, clay_amp=0, pivot=S0)
    return [nen, vien, hat, nhan, mat, tay, sach]
@P('vk')
def f():      # bạn vi khuẩn cam. Nút: than, duoi, mat, lua (nếp vàng bật sáng khi thành nhà máy năng lượng)
    T = [(-.10+.020*i, .034*(1 if i % 2 else -1), .078) for i in range(8)]
    return [sculpt('than', [(cap((-.085,0,0), (.085,0,0), .090,.095), mau3('#d8582c', '#ff9c4c', '#ffe8b4'))], .0068, tris_max=600, clay_amp=0), sculpt('mat', mat_(.085, .020, .088, .024, .040), .0050, tris_max=560, clay_amp=0),
            sculpt('duoi', [(tube([(-.16-.26*t, .030*math.sin(t*11)*(.3+t), 0) for t in np.linspace(0,1,14)], .011,.006), '#ffd0a0')], .0062, tris_max=240, clay_amp=0, pivot=(-.16,0,0)), sculpt('lua', [(tube([(x-.03,y,z) for x, y, z in T[:6]], .014), '#fff6a0')], .0058, tris_max=360, clay_amp=0, pivot=(-.02,0,.07))]
@P('te')
def f():      # tế bào hồng nhỏ, nhân tím
    return sculpt('te', [(ell((0,0,0), .215,.205,.085), lambda P, n: mix(mix('#f0709c', '#ffb0c8', ss(-np.hypot(P[:,0],P[:,1]), -.20, -.08)), '#fff0f4', ss(n[:,1]*.8+n[:,2]*.4, .75, 1.1))), (ell((0,-.02,.065), .080,.076,.045), mau3('#5c34a8', '#9c6ce4', '#e0c8ff'))]+mat_(0, .115, .080, .018, .042), .0056, tris_max=1100, clay_amp=0)
@P('to')
def f():      # ba hình tròn: cây, con thỏ, em bé. Nút e1 e2 e3, mỗi nút gốc ở tâm
    def nen_(x, c): return [(cyl((x,0,-.03), (x,0,0), .25,.25, n=36), c), (ring((x,0,-.005), .25, .026, axis='z', n=36), '#fffaf0')]
    L1 = nen_(-.62, '#c8ecf8')+[(cap((-.62,-.19,.02), (-.62,-.02,.02), .032,.022), '#a0643c'), ([ell((-.62+x,y,.03), s,s*.92,.05) for x, y, s in ((0,.08,.105), (-.09,.02,.075), (.09,.02,.075))], mau3('#3c9458', '#84cc64', '#e4f8a8'))]
    L2 = nen_(0, '#ffeec0')+[(ell((.02,-.10,.03), .085,.085,.05), '#f4f0f4'), (ell((0,.02,.045), .080,.072,.05), '#fffcfc'), ([cap((s*.030,.07,.035), (s*.055,.185,.035), .024,.020) for s in (-1,1)], '#fffcfc'), ([cap((s*.032,.09,.056), (s*.052,.165,.054), .010) for s in (-1,1)], '#ffb0c0'), ([ell((s*.030,.025,.092), .011,.014,.008) for s in (-1,1)], DEN), (ell((0,-.002,.096), .010,.007,.008), '#f08098'), (ball((.105,-.12,.03), .030), '#fffcfc')]
    L3 = nen_(.62, '#ffd0dc')+[(ell((.62,-.17,.03), .105,.095,.05), mau3('#e07c3c', '#ffb454', '#ffe8b4')), (ell((.62,.01,.045), .090,.092,.055), '#ffd8bc'), (ell((.62,.055,.030), .102,.085,.055), '#5c3c44'), (ell((.62,.000,.060), .078,.066,.045), '#ffdcc0')]+mat_(.62, .005, .104, .013, .031)
    return [sculpt('e1', L1, .0092, tris_max=1100, clay_amp=0, pivot=(-.62,0,0)), sculpt('e2', L2, .0082, tris_max=1300, clay_amp=0, pivot=(0,0,0)), sculpt('e3', L3, .0080, tris_max=1400, clay_amp=0, pivot=(.62,0,0))]
TDO = mau3('#a82448', '#f05070', '#ffc4b8'); TXA = mau3('#1c8c68', '#54cc8c', '#dcfcc0')
def bui(c, n, seed, h=.62):      # búi tảo mềm: mỗi soi_ là chuỗi đốt tròn
    r = np.random.default_rng(seed); L = []
    for i in range(n):
        a = i*2.4; d = .035*math.sqrt(i); hh = h*r.uniform(.65,1.05); ex, ez = math.cos(a)*.34*h*r.uniform(.3,1), math.sin(a)*.24*h*r.uniform(.3,1); m = 13; L += [ell((d*math.cos(a)+ex*t*t+.03*math.sin(t*6+i), hh*t, d*math.sin(a)+ez*t*t), .030*(1.15-.5*t),.046*(h/.62),.030*(1.15-.5*t)) for t in np.linspace(0,1,m)]
    return sculpt('bui', [(L, c), ([ell((0,.0,0), .12,.05,.10)], c)], .0105, tris_max=1900, clay_amp=0)
@P('taodo')
def f(): return bui(TDO, 9, 5)
@P('taoxa')
def f(): return bui(TXA, 9, 8, .56)
@P('luoi')
def f():      # lưới nắng lung linh trên nền cát
    r = np.random.default_rng(6); V_, F_ = [], []; sx, sz = .62, .54; J = {}
    def q(i, j):
        if (i,j) not in J: J[i,j] = (i*sx*.5+r.uniform(-.13,.13), j*sz+(.18 if (i+j) % 2 else -.18)*.9+r.uniform(-.10,.10))
        return J[i,j]
    def canh(a, b):
        (x0,z0), (x1,z1) = a, b; L = math.hypot(x1-x0, z1-z0); nx, nz = -(z1-z0)/L, (x1-x0)/L; c = r.uniform(-.06,.06); w = r.uniform(.010,.026); k0 = len(V_)
        for t in np.linspace(0,1,5): m = math.sin(math.pi*t); x, z = x0+(x1-x0)*t+nx*c*m, z0+(z1-z0)*t+nz*c*m; ww = w*(1.5-.95*m); V_.extend([(x+nx*ww,0,z+nz*ww), (x-nx*ww,0,z-nz*ww)])
        for i in range(4): F_.append((k0+2*i, k0+2*i+2, k0+2*i+3, k0+2*i+1))
    for j in range(-4, 5):
        for i in range(-11, 11):
            if (i/11)**2+(j/4.4)**2 > r.uniform(.7,1.05): continue
            canh(q(i,j), q(i+1,j))
            if (i+j) % 2: canh(q(i,j), q(i,j+1))
    for k, f_ in enumerate(F_):
        a, b, c = (np.array(V_[m]) for m in f_[:3])
        if np.cross(b-a, c-a)[1] < 0: F_[k] = f_[::-1]
    return tam('glassyGon', V_, F_, '#fff4f0')
@P('tc')
def f():      # một tế bào tảo đỏ: đĩa dày bo tròn, lòng đậm
    return sculpt('tc', [([ell((x,0,0), .105,.080,.078) for x in (-.085,-.03,.03,.085)], lambda P, n: mix(mix('#c42c54', '#ff6c84', ss(np.abs(P[:,0])+np.abs(P[:,1])*.8, .06, .20)), '#ffd4d0', ss(n[:,1]*.8+n[:,2]*.35, .7, 1.05))), (ell((0,0,.060), .060,.034,.028), mau3('#7c1440', '#b02c5c', '#f088a0')), ([ell((s*.115,.0,.066), .022,.020,.014) for s in (-1,1)], '#ffb0b0')], .0062, tris_max=800, clay_amp=0)
@P('goc')
def f(): return sculpt('goc', [([ell((0,-.02,0), .30,.10,.10), ell((.14,-.05,.03), .18,.08,.08), ell((-.15,-.05,.03), .18,.08,.08)], mau3('#6c5c9c', '#b49cd4', '#f8e4f4')), ([cap((s*.05,.02,.06), (s*.16,-.04,.08), .035,.022) for s in (-1,0,1)], mau3('#a82448', '#f05070', '#ffc4b8'))], .0100, tris_max=600, clay_amp=0)
@P('nha')
def f():      # bố, mẹ và bốn con, mỗi con một khác. Nút bo me c1 c2 c3 c4, gốc ở chân từng bạn
    def soi_(x, y0, n, w, h, c, uon=.06, no=None, k=1.0):
        L = [(ell((x+uon*math.sin(i*.8), y0+h*(i+.5), 0), w*(1-.03*i),h*.60,w*.55), c) for i in range(n)]; X = x+uon*math.sin((n-1)*.8); L.append((ell((X,y0+h*n,0), w*1.18,w*1.05,w*.75), c)); L += mat_(X, y0+h*n+w*.12, w*.70, w*.25, w*.45)
        if no == 'no': L += [(ell((X+w*1.0,y0+h*n+w*.85,w*.2), w*.42,w*.30,w*.25), '#ffe070'), (ell((X+w*.35,y0+h*n+w*.98,w*.2), w*.42,w*.30,w*.25), '#ffe070'), (ball((X+w*.68,y0+h*n+w*.90,w*.32), w*.20), '#fff6d0')]
        if no == 'mu': L += [(cap((X,y0+h*n+w*.9,0), (X,y0+h*n+w*1.5,0), w*.14,w*.05), '#ffd060'), (ball((X,y0+h*n+w*1.6,0), w*.20), '#ffe890')]
        return L
    BO, ME = mau3('#8c1c4c', '#d03c64', '#ff9c9c'), mau3('#c84c7c', '#ff8ca8', '#ffe0d8'); CC = [BO, ME, mau3('#a02c6c', '#e8609c', '#ffc4dc'), mau3('#b43c3c', '#f87860', '#ffd8b8')]
    out = [sculpt('bo', soi_(-.60, -.30, 6, .115, .135, BO), .0105, tris_max=1500, clay_amp=0, pivot=(-.60,-.30,0)), sculpt('me', soi_(.60, -.30, 5, .100, .150, ME, -.06, 'no'), .0100, tris_max=1500, clay_amp=0, pivot=(.60,-.30,0))]
    for i, (x, n, w, h, no) in enumerate(((-.30,3,.088,.085,None), (-.09,2,.072,.100,'no'), (.12,4,.070,.085,'mu'), (.33,2,.094,.080,None))): out.append(sculpt(f'c{i+1}', soi_(x, -.72, n, w, h, CC[i], (.03,-.02,.04,-.03)[i], no), .0082, tris_max=900, clay_amp=0, pivot=(x,-.72,0)))
    return out
@P('nay')
def f():      # bờ biển ngày nay: trời, sóng, tảng đá phủ tảo đỏ, khung tròn
    def nen(P, n): y = P[:,1]+.03*np.sin(P[:,0]*9); return mix(mix(mix('#fff4dc', '#7cccf4', ss(P[:,1], .08, .55)), '#48b0dc', ss(-y, -.10, -.02)), '#a4ecec', ss(-y+nz3(P,5)*.05, .18, .50))
    k = 48; V_ = [(0,0,0)]+[(.86*q*math.cos(a), .86*q*math.sin(a), 0) for q in np.linspace(.08,1,12) for a in np.arange(k)*2*math.pi/k]; F_ = [(0,1+i,1+(i+1)%k) for i in range(k)]+[(1+k*j+i, 1+k*(j+1)+i, 1+k*(j+1)+(i+1)%k, 1+k*j+(i+1)%k) for j in range(11) for i in range(k)]
    L = [(ring((0,0,.01), .86, .040, axis='z', n=60), '#fffaf0'), (ell((-.42,.44,.0), .12,.12,.03), '#ffe48c'), ([ell((.30+x,.46+y,.01), s,s*.6,.03) for x, y, s in ((0,0,.14), (.12,-.02,.10), (-.13,-.02,.10))], '#ffffff'),
         ([ell((.10,-.34,.04), .46,.28,.12), ell((.42,-.44,.05), .26,.20,.12), ell((-.28,-.46,.06), .26,.18,.12)], lambda P, n: mix(mix('#7c74a8', '#c0b4d4', ss(n[:,1]+nz3(P,6)*.3, -.4, .7)), '#f4ece4', ss(n[:,1], .7, 1.1)*.6)),
         ([tube([(x,y,.13), (x+.02*s,y+.09,.16), (x+.06*s,y+.17+.02*(i%3),.17)], .022,.012) for i, (x, y) in enumerate(((-.20,-.16), (-.12,-.13), (-.03,-.11), (.06,-.10), (.15,-.10), (.24,-.12), (.33,-.16), (-.35,-.34), (-.27,-.31), (.46,-.28), (.54,-.31))) for s in (-1,1)], mau3('#9c1c44', '#e8405c', '#ffac98')),
         ([ell((-.62+.20*i,-.52-.10*math.sin(i*.52),.14), .12,.045,.03) for i in range(7)], '#ffffff')]
    return [tam('troi', V_, F_, nen), sculpt('nay', L, .0150, tris_max=4200, clay_amp=0)]
@P('tem')
def f():      # hình dán câu kết: búi tảo đỏ
    L = [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.014), .049,.049, n=30), lambda P, n: mix('#8ccce8', '#d4f0f4', ss(P[:,1]*14, -.6, .6))), (ell((0,-.036,.014), .030,.010,.006), '#8c74b8')]
    for dx, h, b in ((-.026,.046,-1), (-.012,.062,-1), (.002,.074,1), (.015,.060,1), (.028,.042,1)): L.append(([ell((dx*(.35+1.1*t*t),-.032+h*t,.018), .0042,.0056,.0042) for t in np.linspace(0,1,11)]+[ell((dx*(.35+1.1*.3)+b*.011*t,-.032+h*(.5+.25*t),.018), .0034,.0046,.0036) for t in np.linspace(0,1,5)], mau3('#a82448', '#f0486c', '#ffb0a8')))
    return sculpt('tem', L, .0021, tris_max=1400, clay_amp=0)
P.run()
