import sys, copy; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
PI2 = 2*math.pi
CH = '/home/user/book/ch23'; A = Beasts(CH)
# Chuồn chuồn ớt (Crocothemis servilia), đầu hướng +x, chân chạm y = 0. Bốn cánh trong gắn thêm sau vào bốn khớp tA tB sA sB
# (t = cánh trước, s = cánh sau; A = phía người xem +z, B = phía xa): màng tên glassy… (nhìn xuyên), gân tên gan… (đục)
YB = .080; HT, HS = (.058, .1075, .020), (.024, .1070, .020)
J = dict(root=(None, (0, 0, 0)), than=('root', (.040, YB, 0)), dau=('than', (.080, .086, 0)), chan=('than', (.056, .060, 0)), b1=('than', (.010, .084, 0)), b2=('b1', (-.055, .081, 0)), b3=('b2', (-.120, .077, 0)),
         tA=('than', HT), tB=('than', (HT[0], HT[1], -HT[2])), sA=('than', HS), sB=('than', (HS[0], HS[1], -HS[2])))
KC = dict(do=('#e8392c', '#b81f28', '#ff7a4c', '#6e1626', '#c03028', '#a02032', '#ffb06a'), non=('#e8b44c', '#b87a34', '#ffe08c', '#7a4a34', '#c88c3c', '#6a4030', '#fff0c0'))   # thân, bóng, sáng, vạch, chân, mắt, sáng mắt
MAU = dict(tA='#ffc93c', tB='#3c9be8', sA='#48c06c', sB='#a868e0')
def than(kieu, cua):
    T0, T1, T2, VA, CH_, MA, MS = KC[kieu]
    def f(F):
        def nguc(P, n):
            c = mix(T0, T1, ss(-n[:, 1], -.2, .8)); c = mix(c, T2, ss(n[:, 1]+nz3(P, 160, 3)*.5, .5, 1.2)*.6); e = P[:, 0]-.045+(P[:, 1]-.08)*.6
            c = over(c, VA, np.maximum(ss(-np.abs(e-.012), -.0020, -.0008), ss(-np.abs(e+.012), -.0020, -.0008))*(P[:, 1] < .096)*(np.abs(P[:, 2]) > .012)*.55); c = mix(c, T2, ss(nz3(P*np.array([1, .4, 1]), 420, 5), .4, .9)*.25)
            if cua: q = np.hypot((P[:, 0]-.041)/.034, P[:, 2]/.0215); c = np.where((n[:, 1] > .1)[:, None], over(over(c, VA, ss(-q, -1.12, -1.04)), '#ffe9cc', ss(-q, -1.0, -.94)), c)
            return c
        F.part('than', field([ell((.045, .084, 0), .037, .031, .030), ell((.030, .074, 0), .032, .024, .026), ell((.066, .080, 0), .016, .021, .021)], k=.014, clip=(lambda P: P[:, 1]-.1115) if cua else None), nguc, 'than', tris=1700, voxel=.0021, tint=(.62, .46, .56), density=1.3)
        X0, X1 = .018, -.190
        def bung(P, n):
            t = (P[:, 0]-X0)/(X1-X0); u = (t*10) % 1; c = mix(T0, T1, ss(-n[:, 1], -.1, .9)); c = mix(c, T2, ss(n[:, 1], .55, 1)*.45); c = over(c, T1, ss(np.abs(u-.5), .43, .49)*.8); c = over(c, T2, ss(-np.abs(u-.12), -.06, -.02)*.35)
            return over(c, VA, ss(-np.abs(P[:, 2]), -.0019, -.0008)*(n[:, 1] > .2)*ss(t, .04, .12)*.9)
        F.part('bung', field([ell((-.004, .083, 0), .026, .0165, .0190), cap((-.010, .083, 0), (-.150, .077, 0), .0145, .0135), ell((-.110, .0785, 0), .062, .0130, .0165), cap((-.150, .077, 0), (-.182, .075, 0), .0130, .0085)], k=.010, disp=lambda P: -.0011*ss(np.abs((((P[:, 0]-X0)/(X1-X0)*10) % 1)-.5), .42, .5)), bung, tris=1900, voxel=.0020, density=1.25, weights=chain(['b1', 'b2', 'b3'], 0, [.010, -.055, -.120]))
        F.part('duoi', field([cap((-.182, .076, s*.0045), (-.197, .076, s*.0062), .0030, .0014) for s in (1, -1)], k=.002), VA, 'b3', tris=120, voxel=.0011, cull=False)
        F.part('co', field([cap((.070, .084, 0), (.092, .086, 0), .010, .009)]), T1, 'dau', tris=140, voxel=.002)
        def mat_(P, n): c = mix(T0, T2, ss(n[:, 0]+n[:, 1]*.5, -.2, 1.1)); return over(c, VA, ss(-np.abs(P[:, 1]-.0705-3.0*P[:, 2]**2*3), -.0010, -.0004)*(P[:, 0] > .112)*(np.abs(P[:, 2]) < .0105))
        F.part('mat', field([ell((.110, .079, 0), .0155, .0175, .0165), ell((.114, .069, 0), .0105, .0085, .0115)], k=.008), mat_, 'dau', tris=520, voxel=.0016, density=1.5)
        for s in (1, -1):
            c0 = np.array([.1025, .0930, s*.0165]); R = np.array([.0215, .0225, .0195])
            def mk(P, n, s=s):
                g = lambda d, r: ss(n @ (np.array(d)/np.linalg.norm(d)), 1-r, 1-r*.45); c = mix(MA, T0, ss(-n[:, 1], -.35, .75)*.85); hx = np.sin(P[:, 0]*1100+P[:, 2]*300)*np.sin(P[:, 1]*1100-P[:, 2]*500); c = mix(c, MS, ss(hx, .35, .95)*.22)
                c = over(c, '#2a0c1a', g((.42, .22, s*.92), .13)); c = over(c, MS, g((.1, -.6, s*.9), .10)*.45); c = over(c, '#ffffff', g((.50, .62, s*.70), .030)); c = over(c, '#ffffff', g((.20, .20, s*.98), .008)*.9); return over(c, '#ffe4d8', g((.25, .93, s*.30), .035)*.85)
            F.part('matkep', field([ell(tuple(c0), *R, (s*-14, 0, 0))]), mk, 'dau', tris=700, voxel=.0017, density=2.4, cull=False, occl=False)
            F.part('rau', field([cap((.121, .092, s*.0045), (.131, .102, s*.0090), .0014, .0006)]), VA, 'dau', tris=70, voxel=.0008, cull=False, occl=False)
            for k, (p0, p1, p2) in enumerate((((.066, .062, .012), (.082, .046, .026), (.074, .004, .017)), ((.054, .058, .015), (.062, .040, .034), (.060, .004, .023)), ((.040, .058, .015), (.032, .040, .036), (.046, .004, .026)))):
                q = [(x, y, s*z) for x, y, z in (p0, p1, p2)]; F.part('chan', field([cap(q[0], q[1], .0042, .0034), cap(q[1], q[2], .0032, .0020), cap(q[2], (q[2][0]+.008, .0022, q[2][2]), .0021, .0014)], k=.002), lambda P, n: mix(VA, CH_, ss(n[:, 1], -.3, .9)*.8), 'chan', tris=200, voxel=.0013, cull=False)
        F.part('maidon', field([ball((.1185, .0990, 0), .0024)]+[ball((.1165, .0975, s*.0055), .0018) for s in (1, -1)], k=.0), MS, 'dau', tris=140, voxel=.0009, cull=False, occl=False)
    return f
# ── cánh: màng trong + gân đục, dựng bằng tay (dải mỏng), rồi gắn thẳng vào GLB làm con của khớp cánh
lin = lambda c: np.where(c <= .04045, c/12.92, ((np.clip(c, 0, 1)+.055)/1.055)**2.4)
def canh(loai, side, cham=None):
    L = .205 if loai == 't' else .195; hx = HT[0] if loai == 't' else HS[0]; hy = HT[1]; hz = HT[2]
    def le(t): return hx+(.004+.020*np.sin(np.pi*.5*np.minimum(t*1.25, 1))*.7-.014*np.clip(t-.72, 0, 1)**2*8 if loai == 't' else .003-.012*t-.020*np.clip(t-.72, 0, 1)**2*6)
    def wd(t):
        w = (.012+.034*ss(t, .02, .55)) if loai == 't' else (.020+.044*ss(t, -.02, .24)-.018*ss(t, .3, .9)); return w*np.sqrt(np.clip(1-np.clip((t-.70)/.30, 0, 1)**2.6, 0, 1))+.0006
    def pt(t, v, dy=0): t = np.asarray(t, float); v = np.asarray(v, float); x = le(t)-wd(t)*v; return np.stack([x, np.full_like(x, hy)+dy+.004*np.sin(t*np.pi)*(1-v), side*(hz+t*L)], -1)
    G = dict(V=[], F=[], C=[])
    def dai(p, w, c):   # dải mỏng dọc theo đường p, nằm trong mặt cánh
        p = np.asarray(p); T = np.gradient(p, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; S = np.cross(T, [0, 1., 0]); S /= np.linalg.norm(S, axis=1)[:, None]+1e-9; w = np.broadcast_to(np.asarray(w, float), (len(p),))[:, None]; b = sum(len(a) for a in G['V']); n = len(p)
        G['V'].append(np.concatenate([p+S*w/2, p-S*w/2])); G['C'].append(np.tile(hexrgb(c), (2*n, 1))); G['F'] += [(b+i, b+i+1, b+n+i+1, b+n+i) for i in range(n-1)]
    def ong(p, r, c):   # viền cánh: ống ba cạnh, nhìn ngang vẫn thấy
        p = np.asarray(p); T = np.gradient(p, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; S = np.cross(T, [0, 1., 0]); S /= np.linalg.norm(S, axis=1)[:, None]+1e-9; U = np.cross(S, T); n = len(p); b = sum(len(a) for a in G['V']); r = np.broadcast_to(np.asarray(r, float), (n,))[:, None]
        for a in (90, 210, 330): G['V'].append(p+(S*math.cos(math.radians(a))+U*math.sin(math.radians(a)))*r); G['C'].append(np.tile(hexrgb(c), (n, 1)))
        G['F'] += [(b+k*n+i, b+k*n+i+1, b+((k+1) % 3)*n+i+1, b+((k+1) % 3)*n+i) for k in range(3) for i in range(n-1)]
    NAU = '#7a3a34'; t = np.concatenate([np.linspace(0, .86, 15), np.linspace(.90, 1, 7)]); ong(pt(t, 0*t), np.linspace(.0024, .0013, len(t)), '#8c2c2c'); ong(pt(t, 0*t+1), .0010, NAU)
    fs = (.13, .30, .48, .66, .83); td = np.linspace(0, .97, 12)
    for k, v in enumerate(fs): dai(pt(td, v*(1-.10*np.sin(td*np.pi)*(k % 2)), .0004), np.linspace(.0021, .0010, len(td)), NAU)
    W_ = (0,)+fs+(1,); r = np.random.RandomState(7 if loai == 't' else 9)
    for a in range(6):   # gân ngang lệch nhau thành lưới như viên gạch
        n = (17, 15, 13, 12, 11, 11)[a]
        for i in range(n):
            u = (i+.35+.5*(a % 2)+r.uniform(-.1, .1))/n*.96
            if u < .05 or u > .97 or wd(np.array(u)) < .008: continue
            f = lambda v, k: v*(1-.10*math.sin(u*math.pi)*(k % 2 == 1)) if 0 < v < 1 else v; dai(pt(np.array([u, u+r.uniform(-.006, .006)]), np.array([f(W_[a], a-1), f(W_[a+1], a)]), .0004), .0010, '#94605a')
    m = pt(np.array([.80, .845, .89]), np.array([.07, .075, .08]), .0008); dai(m, .0062, '#c8502c')   # mắt cánh (đốm gần đầu cánh)
    if cham:
        c = pt(np.array(.60), np.array(.46), .0016); n = 20; b = sum(len(a) for a in G['V']); G['V'].append(np.concatenate([[c], [c+np.array([math.cos(q)*.0125, 0, math.sin(q)*.0125]) for q in np.linspace(0, PI2, n+1)[:-1]], [c+np.array([math.cos(q)*.0155, -.0004, math.sin(q)*.0155]) for q in np.linspace(0, PI2, n+1)[:-1]]])); G['C'].append(np.concatenate([np.tile(hexrgb(cham), (n+1, 1)), np.tile(hexrgb('#fff8ea'), (n, 1))]))
        G['F'] += [(b, b+1+(i+1) % n, b+1+i) for i in range(n)]+[(b+1+i, b+1+(i+1) % n, b+1+n+(i+1) % n, b+1+n+i) for i in range(n)]
    g = (np.concatenate(G['V']), G['F'], np.concatenate(G['C']))
    tm, vm = np.concatenate([np.linspace(0, .88, 14), np.linspace(.91, 1, 6)]), np.linspace(0, 1, 5); TT, VV = np.meshgrid(tm, vm, indexing='ij'); P = pt(TT.ravel(), VV.ravel(), -.0003); nv = len(vm)
    c = mix('#cfeefa', '#f4fbff', ss(VV.ravel(), 0, 1)); c = mix(c, '#f6d8ee', ss(np.sin(TT.ravel()*7+VV.ravel()*3), .2, 1)*.5); c = mix(c, '#f0962c', ss(-TT.ravel(), -.26 if loai == 's' else -.14, -.04))
    return g, (P, [(i*nv+j, i*nv+j+1, (i+1)*nv+j+1, (i+1)*nv+j) for i in range(len(tm)-1) for j in range(nv-1)], c)
def boco(khop):   # bó cơ: con thoi có sọc, chạy từ giữa ngực ra gốc cánh của nó
    h = J[khop][1]; s = 1 if h[2] > 0 else -1; x = .058 if khop[0] == 't' else .024; P_, F_, C_ = [], [], []; nu, nv = 12, 9
    for j in range(nv):
        t = j/(nv-1); r = .0078*math.sin(math.pi*min(1, max(0, .10+.80*t)))**.8; c = (x, .1085-.0015*t, s*(.0020+.0185*t))
        for i in range(nu): a = PI2*i/nu; P_.append((c[0]+math.cos(a)*r*1.35, c[1]+math.sin(a)*r*.75, c[2])); C_.append(mix(MAU[khop], '#ffffff', np.array([.38 if i % 3 == 0 else 0.]))[0]*(1 if .1 < t < .9 else .82))
        if j: F_ += [((j-1)*nu+i, (j-1)*nu+(i+1) % nu, j*nu+(i+1) % nu, j*nu+i) for i in range(nu)]
    return np.array(P_), F_, np.array(C_)
def chuan(V_, F_):
    n = np.zeros_like(V_)
    for f in F_: a = np.cross(V_[f[1]]-V_[f[0]], V_[f[2]]-V_[f[0]]); n[list(f)] += a
    return n/np.maximum(1e-12, np.linalg.norm(n, axis=1))[:, None]
def gan_vao(glb, items):   # items = (tên nút, khớp cha, điểm, mặt, màu sRGB, pháp tuyến)
    b = open(glb, 'rb').read(); jl = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20+jl]); out = bytearray(b[28+jl:])
    def add(arr, ct, typ, tgt, norm=False, mm=False):
        while len(out) % 4: out.append(0)
        v = dict(buffer=0, byteOffset=len(out), byteLength=arr.nbytes, target=tgt); 
        if tgt == 34962: v['byteStride'] = arr.nbytes//len(arr)
        out.extend(arr.tobytes()); j['bufferViews'].append(v); a = dict(bufferView=len(j['bufferViews'])-1, componentType=ct, count=len(arr), type=typ)
        if norm: a['normalized'] = True
        if mm: a['min'] = [float(q) for q in arr.min(0)]; a['max'] = [float(q) for q in arr.max(0)]
        j['accessors'].append(a); return len(j['accessors'])-1
    idx = {n.get('name'): i for i, n in enumerate(j['nodes'])}
    for nm, khop, V_, F_, C_, N_ in items:
        T = [];  [T.extend([(f[0], f[i], f[i+1]) for i in range(1, len(f)-1)]) for f in F_]; V_ = np.asarray(V_)-np.array(J[khop][1])
        j['materials'].append(dict(doubleSided=True, name=nm, pbrMetallicRoughness=dict(metallicFactor=0, roughnessFactor=.8)))
        at = dict(POSITION=add(V_.astype('<f4'), 5126, 'VEC3', 34962, mm=True), NORMAL=add(np.c_[np.round(N_*127), np.zeros(len(N_))].astype('i1'), 5120, 'VEC4', 34962, True), COLOR_0=add(np.c_[np.round(lin(C_)*255), np.full(len(C_), 255)].astype('u1'), 5121, 'VEC4', 34962, True))
        j['meshes'].append(dict(name=nm, primitives=[dict(attributes=at, indices=add(np.array(T).ravel().astype('<u2')[:, None], 5123, 'SCALAR', 34963), material=len(j['materials'])-1)])); j['nodes'].append(dict(name=nm, mesh=len(j['meshes'])-1)); j['nodes'][idx[khop]].setdefault('children', []).append(len(j['nodes'])-1)
    while len(out) % 4: out.append(0)
    j['buffers'] = [dict(byteLength=len(out))]; js = json.dumps(j, separators=(',', ':')).encode(); js += b' '*(-len(js) % 4)
    open(glb, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28+len(js)+len(out))+struct.pack('<II', len(js), 0x4E4F534A)+js+struct.pack('<II', len(out), 0x004E4942)+bytes(out))
def lam(name, kieu, cua, elev, azim):
    reset(); F = Fig(name, J, 1024); F.bones = list(J); F.tall, F.reach = .16, .215; than(kieu, cua)(F); out = f'{CH}/models/props/{name}.glb'; arm = F.build(out, 86); items = []
    for k in ('tA', 'tB', 'sA', 'sB'):
        g, m = canh(k[0], 1 if k[1] == 'A' else -1, MAU[k] if cua else None); up = lambda q: np.tile([0, 1., 0], (len(q), 1)); items += [('gan'+k, k, *g, up(g[0])), ('glassy'+k, k, *m, up(m[0]))]
        if cua: b = boco(k); n = chuan(b[0], b[1]); n *= np.sign((n*(b[0]-b[0].mean(0))).sum()) or 1; items.append(('co'+k, 'than', *b, n))
    gan_vao(out, items); obs = [arm]
    for nm, khop, V_, F_, C_, N_ in items:
        me = bpy.data.meshes.new(nm); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(nm, me)); ca = me.color_attributes.new('Col', 'BYTE_COLOR', 'POINT'); ca.data.foreach_set('color_srgb', np.c_[C_, np.ones(len(C_))].ravel()); vmat(ob, nm); obs.append(ob)
    snapshot(f'{CH}/src/_raw/props/_shots/{name}.png', obs, size=620, elev=elev, azim=azim); os.path.exists(out[:-4]+'.png') and os.remove(out[:-4]+'.png'); print('BEAST', name, os.path.getsize(out)//1024, 'KB, tam giac canh', sum(len(i[3])*2 for i in items), flush=True)
VIEC = dict(chuon=('do', False, 38, -28), chuonnon=('non', False, 38, -28), chuonto=('do', True, 48, -14)); a_ = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
for n_ in (a_[0].split(',') if a_ else VIEC): lam(n_, *VIEC[n_])
