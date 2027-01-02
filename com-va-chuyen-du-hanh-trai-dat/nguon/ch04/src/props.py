# đồ vật chương 4. Đồ trên trời (traidat, theia, vanh, trangnon, trangto) nặn bán kính 1, calls.vutru đặt đúng cỡ và chỗ. Nút tên "sang…" tự sáng theo màu đỉnh.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *
import claylib as CL
class SphericalVoronoi:      # ô Voronoi trên mặt cầu, suy từ bao lồi của các hạt
    def __init__(self, S, *_):
        bm = bmesh.new(); vs = [bm.verts.new(tuple(p)) for p in S]; bm.verts.index_update(); bmesh.ops.convex_hull(bm, input=vs); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.faces.index_update(); T = []
        for f in bm.faces:
            a, b, c = (S[v.index] for v in f.verts); n = np.cross(b-a, c-a); n /= np.linalg.norm(n); T.append(n if n@a > 0 else -n)
        self.vertices = np.array(T); self.regions = [[l.face.index for l in v.link_loops] for v in sorted(bm.verts, key=lambda v: v.index)]; self.S = S; bm.free()
    def sort_vertices_of_regions(self):
        for s, g in zip(self.S, self.regions): u = np.cross(s, (.3, .9, .2)); u /= np.linalg.norm(u); w = np.cross(s, u); g.sort(key=lambda i: math.atan2(self.vertices[i]@w, self.vertices[i]@u))
P = Props('/home/user/book/ch04/src/_raw/props')
TAU = 2*math.pi
def chuan(v): v = np.asarray(v, float); return v/np.linalg.norm(v, axis=-1, keepdims=True)
def luoi(name, V_, F_, col, smooth=True, jitter=.0, ao=0):      # lưới thẳng từ đỉnh, mặt
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], [tuple(f) for f in F_]); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=ao, jitter=jitter)
    if smooth: shade_smooth(ob)
    vmat(ob, name); return ob
def ico(n):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=n, radius=1); V_ = np.array([v.co[:] for v in bm.verts]); F_ = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); return V_, F_
def hat(n, seed, jit):      # điểm rải đều trên mặt cầu, xê dịch
    q = np.random.default_rng(seed); i = np.arange(n)+.5; ph = np.arccos(1-2*i/n); th = math.pi*(1+5**.5)*i; return chuan(np.stack([np.cos(th)*np.sin(ph), np.cos(ph), np.sin(th)*np.sin(ph)], 1)+q.normal(0, jit, (n,3)))
def lech(p, a=.045): return np.stack([nz3(p, 3.1, 40+k)+.5*nz3(p, 7, 50+k) for k in range(3)], 1)*a
SEED = hat(58, 4, .10); SV = SphericalVoronoi(SEED, 1, np.zeros(3)); SV.sort_vertices_of_regions()
def toikhe(p):      # khoảng cách (rad) tới khe nứt gần nhất
    q = chuan(p+lech(p)); d = q@SEED.T; o = np.argsort(-d, 1)[:, :3]; best = np.full(len(q), 9.)
    for k in (1, 2): a, b = SEED[o[:,0]], SEED[o[:,k]]; best = np.minimum(best, np.abs(((a-b)*q).sum(1))/np.linalg.norm(a-b, axis=1))
    return best, o[:,0]
def bang(duong, w, r0, col, name):      # dải sáng bám mặt cầu theo từng đường
    V_, F_ = [], []
    for L, ww in duong:
        L = np.asarray(L); m = len(L); b = len(V_)
        for i in range(m):
            t = L[min(i+1, m-1)]-L[max(i-1, 0)]; s = np.cross(L[i], t); s /= np.linalg.norm(s)+1e-9; u = i/(m-1); k = w*ww*(1+.45*nz3(L[i:i+1], 9, 7)[0])*(min(1, .35+4*min(u, 1-u))); V_ += [chuan(L[i]+s*k)*r0, chuan(L[i]-s*k)*r0]
        F_ += [(b+2*i, b+2*i+1, b+2*i+3, b+2*i+2) for i in range(m-1)]
    V_ = np.array(V_); FF = []
    for f in F_: n = np.cross(V_[f[1]]-V_[f[0]], V_[f[2]]-V_[f[0]]); FF.append(f if n@V_[f[0]] > 0 else f[::-1])
    return luoi(name, V_, FF, col)
def khe(seed=3, bo=.16):
    q = np.random.default_rng(seed); E = set(); D = []
    for r_ in SV.regions:
        for a, b in zip(r_, r_[1:]+r_[:1]): E.add((min(a,b), max(a,b)))
    for a, b in sorted(E):
        if q.random() < bo: continue
        p0, p1 = SV.vertices[a], SV.vertices[b]; n = max(3, int(np.linalg.norm(p0-p1)/.075)); L = chuan(np.array([p0+(p1-p0)*t for t in np.linspace(0,1,n+1)]))
        for _ in range(3): L2 = chuan(L-0*L); g = chuan(L2); L = chuan(chuan(np.array([p0+(p1-p0)*t for t in np.linspace(0,1,n+1)]))-lech(g))
        D.append((L, q.uniform(.6, 1.35)))
    return D
U0 = chuan((.62, .72, .32))
@P('traidat')
def f():      # Trái Đất mới sinh: cau (mảng đá đỏ gập ghềnh), sangKhe (khe nứt vàng), sangSeo (chỗ bị đâm), sangBung (vương miện lửa bung lên)
    V_, F_ = ico(6); d, o = toikhe(V_); g = nz3(V_, 2.2, 5); h = nz3(V_, 6, 9, 2); hh = (np.sin(o*12.9898)*43758.5)%1
    R = 1+.016*ss(d, .004, .045)+.006*h*ss(d, .02, .08)+.006*hh*ss(d, .01, .04)
    def col(P_, n):
        q = chuan(P_); dd, oo = toikhe(q); k = nz3(q, 2.6, 5); w = nz3(q, 8, 11, 2); a = (np.sin(oo*12.9898)*43758.5)%1
        c = mix(mix('#a84458', '#d8604c', ss(k+.5*(a-.5), -.4, .5)), '#f08a58', ss(w+.4*k, .1, .6)*.8); c = mix(c, '#8c4470', ss(-w-.3*k, .2, .6)*.55)
        return mix(c, '#ff8a3c', ss(.040-dd+.008*w, 0, .034)*.95)
    cau = luoi('cau', V_*R[:,None], F_, col); decimate(cau, 7200/max(1, CL.tris(cau))); shade_smooth(cau)
    D = khe(); k1 = bang(D, .0125, 1.0035, '#ff9a34', 'a'); k2 = bang(D, .0060, 1.0055, '#ffec94', 'b'); kh = fuse('sangKhe', [k1, k2], pivot=(0,0,0))
    # vết đâm: mảng loang hình sao trên mặt cầu
    t1 = chuan(np.cross(U0, [0,1,0])); t2 = np.cross(U0, t1); n = 48; VV, FF = [U0*1.02], []; RR = [.05,.11,.17,.24]
    for j, rr in enumerate(RR):
        for i in range(n): a = TAU*i/n; q = rr*(1+(.10+.22*(j/3))*math.sin(5*a+.7)+.12*(j/3)*math.sin(11*a)); VV.append(chuan(U0+q*(math.cos(a)*t1+math.sin(a)*t2))*(1.022-.002*j))
    FF = [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+j*n+i, 1+j*n+(i+1) % n, 1+(j+1)*n+(i+1) % n, 1+(j+1)*n+i) for j in range(3) for i in range(n)]; VV = np.array(VV)
    FF = [f if np.cross(VV[f[1]]-VV[f[0]], VV[f[2]]-VV[f[0]])@U0 > 0 else f[::-1] for f in FF]
    def sc(P_, nn): a = np.arccos(np.clip(chuan(P_)@U0, -1, 1)); return mix(mix('#fffbe0', '#ffd860', ss(a, .03, .11)), '#ff7a34', ss(a, .11, .22))
    seo = luoi('sangSeo', VV, FF, sc); CL.set_pivot(seo, tuple(U0))
    L = []; q = np.random.default_rng(2)
    for lop, (m, r0, ng, dai) in enumerate(((17, .17, .85, .26), (13, .11, .45, .40), (7, .05, .18, .50))):
        for i in range(m):
            a = TAU*i/m+q.uniform(-.12,.12); e = math.cos(a)*t1+math.sin(a)*t2; p0 = U0*.985+e*r0; hg = chuan(U0+e*ng); ln = dai*q.uniform(.65,1.15); p1 = p0+hg*ln*.55; p2 = p1+chuan(U0+e*ng*1.7)*ln*.45; L += [cap(tuple(p0), tuple(p1), .034, .019), cap(tuple(p1), tuple(p2), .019, .009), ball(tuple(p2), q.uniform(.014,.024)), ball(tuple(p2+hg*q.uniform(.05,.11)), q.uniform(.008,.015)), ell(tuple(p0+hg*.01), .045, .04, .045)]
    bung = sculpt('sangBung', [(L, lambda P_, nn: mix(mix(mix('#ffeea0', '#ffb040', ss(np.linalg.norm(P_, axis=1), 1.0, 1.16)), '#ff6c40', ss(np.linalg.norm(P_, axis=1), 1.14, 1.42)), '#d8485c', ss(-nn[:,1]-nn[:,2]*.4+nn[:,0]*.4, .05, 1.0)*.62))], .0115, tris_max=2300, clay_amp=0, pivot=tuple(U0))
    return [cau, kh, seo, bung]
def holom(V_, seed, n, w0, w1, sau):      # hố tròn trên quả cầu: trả độ cao và (độ sâu lòng, vành)
    q = np.random.default_rng(seed); C = chuan(q.normal(0, 1, (n,3))); C[:n//2, 2] = np.abs(C[:n//2, 2]); W_ = w0+(w1-w0)*q.random(n)**2.2; h = np.zeros(len(V_)); lg = np.zeros(len(V_)); vn = np.zeros(len(V_))
    for c, w in zip(C, W_): a = np.arccos(np.clip(V_@c, -1, 1))/w; k = ss(1-a, 0, .35); r_ = np.exp(-((a-1.06)/.16)**2); h += w*sau*(-.55*k+.30*r_); lg = np.maximum(lg, k); vn = np.maximum(vn, r_)
    return np.clip(h, -.055, .05), lg, vn
def quada(name, sub, tr, seed, n, w0, w1, mau, sau=.35, gho=.02):
    V_, F_ = ico(sub); h, lg, vn = holom(V_, seed, n, w0, w1, sau); R = 1+h+gho*nz3(V_, 2.0, seed)+gho*.35*nz3(V_, 6, seed+1)
    ob = luoi(name, V_*R[:,None], F_, lambda P_, nn: mau(chuan(P_), *holom(chuan(P_), seed, n, w0, w1, sau)[1:])); decimate(ob, min(1, tr/max(1, CL.tris(ob)))); shade_smooth(ob); return ob
@P('theia')
def f():      # quả cầu đá lạ: tím lam, lỗ chỗ hố
    return quada('da', 5, 6500, 12, 46, .09, .36, lambda q, lg, vn: mix(mix(mix('#5c90a8', '#98ccd0', ss(nz3(q,2.4,3), -.4, .4)), '#44688c', lg*.8), '#d4f0e4', vn*.8), .40, .035)
def honnong(c, s, q):      # một mảnh vỡ nóng: mặt dưới vàng rực, mặt trên đỏ sẫm
    k = [ell((0,0,0), s, s*.72, s*.84, (q.uniform(0,90), q.uniform(0,90), 0)), ell((s*.45,s*.2,0), s*.55, s*.5, s*.5)]
    ob = sculpt('x', [(k, lambda P_, n: mix(mix('#ffd868', '#ff8038', ss(n[:,1]+n[:,2]*-.2+nz3(P_, 2.2/s)*.5, -.8, -.05)), '#d8505a', ss(n[:,1]+nz3(P_, 2/s, 3)*.5, .0, .7)))], s*.27, tris_max=32, clay_amp=0); ob.location = Vector(B(c)); return ob
@P('vanh')
def f():      # vành mảnh vỡ: m1..m16 (mười sáu chùm đá nóng, gốc ở giữa chùm, calls đặt lên vòng bán kính 1), sangDai (màn lửa mỏng)
    q = np.random.default_rng(16); out = []
    for k in range(16):
        L = []
        for i in range(21):
            s = q.uniform(.008,.017) if i > 4 else q.uniform(.020,.034); L.append(honnong((q.normal(0,.060), q.normal(0,.016), q.uniform(-.21,.21)), s, q))
        out.append(fuse(f'sangM{k+1}', L, pivot=(0,0,0)))
    def bang_(r0, r1, c0, c1, k): return grid('b', lambda U, V_: np.stack([(r0+(r1-r0)*V_)*np.cos(U*TAU), .0015*k+0*U, (r0+(r1-r0)*V_)*np.sin(U*TAU)], 1), 120, 2, lambda P_, n: mix(c0, c1, ss(nz3(P_, 2.6, k)+.4*nz3(P_, 9, k), -.35, .4)), jitter=0, flip=True)
    out.append(fuse('sangDai', [bang_(*b, k) for k, b in enumerate(((.845,.868,'#f07048','#ff9c50'), (.892,.925,'#ff8444','#ffc060'), (.945,1.03,'#ff9840','#ffdc78'), (1.05,1.075,'#ff8444','#ffcc68'), (1.10,1.16,'#f87848','#ffb054'), (1.185,1.20,'#f07048','#ff9c50')))], pivot=(0,0,0))); return out
@P('trangnon')
def f():      # Mặt Trăng đang vón: von (đá dính thành cục lổn nhổn), tron (quả cầu hồng tròn vành vạnh)
    q = np.random.default_rng(6); D = chuan(hat(15, 9, .25)); L = [(ball((0,0,0), .62), '#e88a74')]
    HN = lambda P_, n: mix(mix('#ff9a4c', '#f08a7c', ss(n[:,1]+nz3(P_, 3)*.5, -.7, .3)), '#ffc8b4', ss(n[:,1]+n[:,2]*.2, .5, 1.1))
    HD = lambda P_, n: mix(mix('#c85a64', '#e88a88', ss(n[:,1]+nz3(P_, 3, 4)*.5, -.6, .5)), '#ffd0b8', ss(n[:,1], .6, 1.1)*.8)
    for i, d in enumerate(D): s = q.uniform(.26,.42); L.append((ell(tuple(d*.66), s, s*.86, s*.92, (0,q.uniform(0,90),0)), HN if i % 2 else HD))
    von = sculpt('von', L, .05, tris_max=2600, clay_amp=.008)
    tron = quada('tron', 5, 6500, 23, 26, .08, .26, lambda p, lg, vn: mix(mix(mix('#f08c8c', '#ffb4a4', ss(nz3(p,2.2,3), -.4, .4)), '#d8707c', lg*.55), '#ffe0cc', vn*.75), .22, .012)
    return [von, tron]
@P('trangto')
def f():      # Mặt Trăng to trên trời: biển đá sẫm, hố có vành sáng
    M = [((-.35,.38,.86), .34), ((.22,.46,.86), .24), ((.48,.12,.87), .20), ((-.52,-.06,.85), .30), ((-.10,-.36,.93), .20), ((.34,-.30,.89), .15), ((-.05,.12,.99), .16)]
    def bien(q): k = np.zeros(len(q)); w = nz3(q, 5, 3, 2)*.10; [np.maximum(k, ss(r_-np.arccos(np.clip(q@chuan(c), -1, 1))+w, -.03, .05), out=k) for c, r_ in M]; return k
    def mau(q, lg, vn): c = mix(mix('#f2d2b0', '#fff0d2', ss(nz3(q,2.6,3)+.3*nz3(q,8,5), -.4, .45)), '#c89c9c', bien(q)*.72); c = mix(c, '#d8b098', lg*.42); return mix(c, '#fffbea', vn*.7)
    return quada('tron', 6, 13000, 31, 64, .045, .20, mau, .24, .004)
@P('num')
def f(): return [sculpt(k, [(ball((0,0,0), .02), '#ffffff')], .006, tris_max=30, clay_amp=0) for k in ('a', 'b', 'c')]      # ba núm điều khiển ẩn
XANH = lambda P_, n: mix('#3c80a6', '#a4d4ee', ss(n[:,1]+n[:,2]*.2, -.3, 1.0))
def dat(P_, n): v = nz3(P_, 7.5, 11); return mix(mix('#9a4058', '#d86c50', ss(n[:,1]+nz3(P_,6)*.4, -.6, .8)), '#ffc24c', ss(.12-np.abs(v), 0, .07))
MH = (0, .86, 0); NG = math.radians(30)
@P('mohinh')
def f():      # mô hình của Lịch Nhỏ: Trái Đất trên giá, đường vòng sáng nghiêng về phía mình
    c, s = math.cos(NG), math.sin(NG); V = [(.46*math.cos(a), MH[1]-.46*math.sin(a)*s, .46*math.sin(a)*c) for a in np.linspace(0, TAU, 41)]
    return [sculpt('gia', [(lathe(curve([(0,0), (.24,0), (.24,.035), (.09,.08), (.045,.16), (.035,.42), (.055,.60), (0,.61)], 3), n=30), XANH), (ring((0,.04,0), .225, .014, n=34), '#ffc84a'), (ring((0,.42,0), .045, .014, n=20), '#ffc84a')], .0090, tris_max=1100, clay_amp=0),
            sculpt('td', [(ball(MH, .25), dat)], .0105, tris_max=1500, clay_amp=.002, pivot=MH), sculpt('sangRay', [([cap(a, b, .0085) for a, b in zip(V, V[1:])], '#bff2ff')], .0052, tris_max=1500, clay_amp=0)]
@P('trangbe')
def f(): return sculpt('tb', [(ball((0,0,0), .085), lambda P_, n: mix(mix('#f0d0b4', '#fff2da', ss(nz3(P_, 16), -.3, .4)), '#cfa49c', ss(nz3(P_, 11, 5), .15, .4)*.7))], .0055, tris_max=700, clay_amp=.0012)
SO = {0: [[(0,0),(1,0),(1,2),(0,2),(0,0)]], 1: [[(.1,1.6),(.5,2),(.5,0)]], 2: [[(0,1.6),(.3,2),(.8,2),(1,1.5),(0,0),(1,0)]], 3: [[(0,2),(1,2),(.45,1.15),(1,.8),(.9,.1),(.3,0),(0,.3)]], 4: [[(.75,0),(.75,2),(0,.6),(1.05,.6)]]}
def so(k, x, y, z, h=.034, r_=.0042): return [cap((x+(a[0]-.5)*h*.62, y+a[1]*h/2, z), (x+(b[0]-.5)*h*.62, y+b[1]*h/2, z), r_) for L in SO[k] for a, b in zip(L, L[1:])]
@P('bang')
def f():      # bảng của Lịch Nhỏ: trên là thước 0..4 với Mặt Trăng nhỏ trượt (trang), dưới là ngón tay có móng mọc dài (mong). Một xăng-ti-mét là .15
    X = [-.27+.15*k for k in range(5)]; Z = .035; DA_ = lambda P_, n: mix('#f4b890', '#ffdcc0', ss(n[:,1]+n[:,2]*.4, -.5, .9))
    khung = sculpt('khung', [(box((0,.80,0), .52,.37,.022,.03), XANH), (box((0,.80,.016), .475,.325,.016,.02), '#fff6e2'), ([cap((s*.36,.45,-.01), (s*.44,.02,.10), .022, .022) for s in (-1,1)]+[cap((0,.50,-.02), (0,.02,-.26), .020)], '#e8a04c'), ([ball((s*.44,.022,.10), .03) for s in (-1,1)]+[ball((0,.022,-.26), .03)], '#3c80a6'), ([ball((s*.48,y,.022), .018) for s in (-1,1) for y in (.47,1.13)], '#ffc84a')], .0085, tris_max=1700, clay_amp=0)
    thuoc = sculpt('thuoc', [(box((.03,.885,Z), .345,.036,.010,.008), '#ffd468'), ([cap((x,.872,Z+.011), (x,.915,Z+.011), .0042) for x in X]+[cap((x+.075,.893,Z+.011), (x+.075,.915,Z+.011), .0028) for x in X[:-1]], '#5a4a6c'), ([so(k, x, .80, Z, .046, .0056) for k, x in enumerate(X)], '#4c5ca8')], .0040, tris_max=3200, clay_amp=0)
    dd = sculpt('dd', [(ball((-.395,1.0,Z+.012), .062), dat)], .0060, tris_max=600, clay_amp=.001); tr = sculpt('trang', [(ball((X[0],1.0,Z+.02), .043), lambda P_, n: mix('#f0d0b4', '#fff2da', ss(nz3(P_, 22), -.3, .4)))], .0046, tris_max=420, clay_amp=.0006, pivot=(X[0],1.0,Z+.02))
    ngon = sculpt('ngon', [([ell((-.375,.590,Z+.020), .062,.072,.045), cap((-.36,.632,Z+.022), (X[0]-.030,.640,Z+.022), .036, .031)]+[ell((-.325+.004*k,.602-.034*k,Z+.036), .030,.019,.026) for k in range(3)]+[cap((-.385,.640,Z+.03), (-.345,.672,Z+.034), .024, .020)], DA_), (cap((-.452,.580,Z+.016), (-.428,.583,Z+.016), .066, .066), '#f4a4bc'), (cap((-.422,.584,Z+.016), (-.416,.584,Z+.016), .064, .064), '#fff4f8'), (ell((X[0]-.022,.652,Z+.050), .026,.022,.010), '#ff9cae')], .0048, tris_max=1300, clay_amp=.0003)
    mong = sculpt('mong', [(box((X[0]+.05,.646,Z+.030), .05,.022,.008,.007), lambda P_, n: mix('#ff9cae', '#ffd4dc', ss(n[:,1]+n[:,2]*.3, -.3, 1)))], .0048, tris_max=260, clay_amp=0, pivot=(X[0],.646,Z+.030))
    return [khung, thuoc, dd, tr, ngon, mong]
@P('dao')
def f():      # một hòn đá nóng lơ lửng gần ban công
    return [sculpt('da', [([ell((0,0,0), .30,.20,.24), ell((.16,.06,.05), .18,.14,.16), ell((-.15,.03,.06), .17,.13,.16)], lambda P_, n: mix(mix('#ff9c48', '#b04a5c', ss(n[:,1]+nz3(P_,6)*.5, -.55, .1)), '#e89878', ss(n[:,1], .6, 1.1)*.7))], .020, tris_max=520)]
@P('tem')
def f():      # hình dán câu kết: Mặt Trăng mới
    return sculpt('tem', [(cyl((0,0,-.006), (0,0,.006), .058,.058, n=30), '#fffaf0'), (cyl((0,0,.004), (0,0,.011), .050,.050, n=30), lambda P_, n: mix('#4c4a94', '#8a78c8', ss(P_[:,1]*14+nz3(P_,40)*.5, -.6, .8))), (ell((.004,.002,.011), .034,.034,.010), lambda P_, n: mix('#f4b4a0', '#fff0d4', ss(P_[:,1]*22-P_[:,0]*12+nz3(P_,70)*.5, -.7, .5))), ([ell((x,y,.0195), r_,r_,.003) for x, y, r_ in ((-.008,.012,.009), (.015,-.004,.007), (-.006,-.014,.006), (.012,.017,.004))], '#d8958c'), ([ball((x,y,.012), .0032) for x, y in ((-.038,.018), (-.030,-.030), (.040,.020))], '#ffe9a0')], .0028, tris_max=1100, clay_amp=0)
P.run()
