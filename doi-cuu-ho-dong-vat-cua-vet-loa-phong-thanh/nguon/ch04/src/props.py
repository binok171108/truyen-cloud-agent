import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch04/src/_raw/props')
def mesh(name, V_, F_, col, flat_=False):   # lưới tự xếp, tô màu theo đỉnh
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=.015); shade_smooth(ob); vmat(ob, name); return ob
def sap(name, W, H, r, seed, vien='#fff3cc'):   # tấm sáp dựng đứng (mặt +z, gốc ở tâm): ô sáp nông màu kem, vài ô đậy nắp
    rs = np.random.RandomState(seed); V_, F_, C = [], [], []; dx, dy = r*math.sqrt(3), r*1.5; ny = int(H/dy)+4; nx = int(W/dx)+3
    def add(p, c): V_.append(p); C.append(c); return len(V_)-1
    for j in range(-ny//2, ny//2+1):
        for i in range(-nx//2, nx//2+1):
            cx, cy = (i+.5*(j % 2))*dx, j*dy; q = [(cx+r*math.sin(a), cy+r*math.cos(a)) for a in np.linspace(0, 2*math.pi, 7)[:-1]]
            if max(abs(x) for x, y in q) > W/2+r*.9 or max(abs(y) for x, y in q) > H/2+r*.9: continue
            cl = lambda x, y: (max(-W/2, min(W/2, x)), max(-H/2, min(H/2, y))); t = rs.rand(); nap = t < .34
            hi, lo = ('#fff0c0', '#f3d48c') if nap else ('#f4d898', '#ebc07c') if t > .55 else ('#f6d890', '#f0cc8c')
            a = [add((*cl(x, y), 0), vien) for x, y in q]; k = .80; b = [add((*cl(cx+(x-cx)*k, cy+(y-cy)*k), .002 if nap else -.012*r/.07), hi if nap else '#f3d394') for x, y in q]; m = add((*cl(cx, cy), .010*r/.07 if nap else -.050*r/.07), hi if nap else lo)
            for e in range(6): f = (e+1) % 6; F_ += [(a[e], b[e], b[f], a[f]), (b[e], m, b[f])]
    cc = np.array([hexrgb(c) for c in C]); return mesh(name, V_, F_, lambda P_, n: cc[:len(P_)])
@P('saplon', elev=4)
def f(): return sap('saplon', 2.56, 1.98, .098, 3)
@P('sapnho', elev=4)
def f(): return sap('sapnho', 1.62, 1.20, .066, 5)
def ongdon(x, y, yaw, s=1.0, canh=.55):   # chú ong đơn giản nhìn từ lưng (trên mặt z = 0), đầu quay theo yaw (0 = lên)
    R = np.array([[math.cos(yaw), math.sin(yaw), 0], [-math.sin(yaw), math.cos(yaw), 0], [0, 0, 1.]]); at = lambda a, b, c: tuple(np.array([x, y, 0])+R @ np.array([a, b, c])*s); d = -math.degrees(yaw); o = np.array([x, y, 0.])
    def bung(P_, n): v = ((P_-o) @ R)[:, 1]/s; return mix('#f0a83c', '#3a2420', ss(np.sin((v+.15)*190), -.1, .3))
    return [([ell(at(0, -.075, .038), .033*s, .058*s, .026*s, (0, 0, d))], bung), ([ell(at(0, .012, .042), .030*s, .030*s, .028*s), ell(at(0, .060, .040), .030*s, .022*s, .024*s, (0, 0, d))], '#9a6030'), ([ell(at(q*.024, .066, .046), .011*s, .014*s, .011*s) for q in (-1, 1)], '#2a1a22'),
            ([ell(at(q*.052, -.052, .068), .021*s, .066*s, .006*s, (0, 0, d-q*math.degrees(canh))) for q in (-1, 1)], '#e6f4fa'), ([cap(at(q*.02, v, .03), at(q*.075, v+w, .006), .0055*s, .004*s) for q in (-1, 1) for v, w in ((.03, .03), (.01, .0), (-.01, -.035))], '#5a3420')]
@P('dam', elev=4)   # đám ong đứng quanh sàn báo tin, chừa khoảng trống ở giữa
def f():
    rs = np.random.RandomState(8); out = []; L = []
    for k in range(400):
        x, y = rs.uniform(-.74, .74), rs.uniform(-.53, .53)
        if np.hypot(x, y*1.12) < .50 or any(math.hypot(x-a, y-b) < .20 for a, b in L) or any(math.hypot(x-a, y-b) < .27 for a, b in ((-.56, -.24), (.56, -.22), (.55, .26))): continue
        L.append((x, y))
        if len(L) >= 12: break
    for k, (x, y) in enumerate(L): out.append(sculpt(f'q{k}', ongdon(x, y, math.atan2(-x, -y)+rs.uniform(-.7, .7) if k % 3 else rs.uniform(0, 6), .95), .0075, tris_max=330))
    return fuse('dam', out)
@P('ongbay', elev=30)   # ong bay ở xa: một khối, mũi hướng +x
def f():
    return sculpt('ongbay', [([ell((-.055, 0, 0), .055, .030, .032, (0, 0, 14))], lambda P_, n: mix('#f0a83c', '#3a2420', ss(np.sin(P_[:, 0]*175+.6), -.1, .3))), ([ball((.018, .006, 0), .030), ball((.056, .002, 0), .022)], '#9a6030'), ([ball((.066, .006, s*.014), .010) for s in (1, -1)], '#2a1a22'), ([ell((-.006, .046, s*.062), .024, .006, .056, (s*-16, s*14, 0)) for s in (1, -1)], '#e6f4fa'), ([cap((.01, -.018, s*.012), (-.012, -.050, s*.016), .005, .004) for s in (1, -1)], '#5a3420')], .0062, tris_max=420)
X, Y = .21, .17
def dai(name, L, col, w=.0085):   # dải ruy băng tròn bám trên mặt sáp
    L = np.array(L, float); n = len(L); T = np.gradient(L, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N_ = np.stack([-T[:, 1], T[:, 0], T[:, 2]*0], 1)
    def g(U, V_): i = np.clip(np.round(U*(n-1)).astype(int), 0, n-1); a = V_*2*math.pi; return L[i]+N_[i]*np.cos(a)[:, None]*w+np.array([0, 0, 1.])*np.sin(a)[:, None]*w*.55
    return grid(name, g, n, 8, col, flip=False, wrap=False)
@P('vet8', elev=4)   # vệt đường chạy: đoạn lắc ở giữa (gợn sóng, đỏ), vòng phải và vòng trái (xanh). Cùng tỉ lệ với mẫu ong
def f():
    y = np.linspace(-Y*.86, Y*.86, 90); lac = [(.013*math.sin((v+Y)*150), v, .006) for v in y]
    def vong(s): t = np.linspace(math.radians(37), math.radians(143), 44); return [(s*(X*math.sin(a)**5), Y*math.sin(2*a), .004) for a in t]
    c = lambda P_, n: mix('#2f7cb4', '#6cc0e4', ss(n[:, 2], 0, 1)); d = lambda P_, n: mix('#d8402c', '#ff8a5c', ss(n[:, 2], 0, 1))
    return [dai('lac', lac, d, .0095), dai('phai', vong(1), c), dai('trai', vong(-1), c)]
@P('vetlac', elev=4)   # vệt lắc thẳng, dài 1 đơn vị, kéo giãn được, gốc ở chân
def f(): return fuse('vetlac', [dai('v', [(.034*math.sin(v*62), v, .012) for v in np.linspace(0, 1, 100)], lambda P_, n: mix('#d8402c', '#ff8a5c', ss(n[:, 2], 0, 1)), .017)], (0, 0, 0))
@P('mui', elev=4)   # mũi tên trên bản đồ: thân dài 1 (kéo giãn), đầu rời
def f():
    c = lambda P_, n: mix('#d8402c', '#ff8a6c', ss(n[:, 2]+n[:, 1]*.3, -.2, 1)); return [sculpt('than', [([box((0, .5, 0), .021, .5, .012, .008)], c)], .009, tris_max=300, pivot=(0, 0, 0)), sculpt('dau', [([extr([(-.066, -.01), (0, .105), (.066, -.01)], .030, (0, 0, 0))], c)], .006, tris_max=300, pivot=(0, 0, 0))]
@P('dayroi', elev=6)   # dây rọi: móc, dây thẳng đứng, quả nặng đồng. Gốc ở móc trên
def f(): return sculpt('dayroi', [([ring((0, .0, 0), .022, .006, 'z')], '#3c80a6'), ([cap((0, -.02, 0), (0, -.98, 0), .0065)], '#e8503c'), ([lathe([(0, 0), (.034, .055), (.036, .085), (.012, .10), (0, .10)], (0, -1.08, 0))], metal())], .0066, tris_max=900)
@P('cua', elev=8)   # cánh cửa gỗ nhỏ che ô kính, bản lề ở mép trái
def f(): return sculpt('cua', [([box((.30, 0, .012), .295, .235, .014, .012)], wood('#ffd06a', '#e8a03c', 40, 0)), ([box((.30, q*.15, .030), .27, .024, .008, .006) for q in (-1, 1)], '#fff4dc'), ([ball((.53, 0, .040), .024)], '#3c80a6')], .0085, tris_max=900, pivot=(0, 0, 0))
P.run()
