import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
from scipy.spatial import cKDTree
A = Beasts('/home/user/book/ch35')
# Tê tê Gia-va (Manis javanica), mặt hướng +x. Sống lưng là một chuỗi khớp: gập cả chuỗi xuống thì thành quả bóng, đầu ở trong, đuôi quấn ngoài.
CX = np.array([-.172, -.140, -.115, -.090, -.066, -.044, -.022, .002, .026, .050, .073, .094, .112, .135])
CY = np.array([.0125, .0175, .022, .028, .036, .044, .051, .057, .0595, .058, .053, .0475, .044, .040])
RY = np.array([.0052, .0092, .0125, .0155, .020, .025, .0305, .0345, .0355, .034, .0285, .0225, .0195, .010])
RZ = np.array([.0110, .0190, .0240, .0275, .031, .0340, .0370, .0400, .0410, .0385, .0330, .0250, .0190, .010])
SP = [('d5', -.140), ('d4', -.115), ('d3', -.090), ('d2', -.066), ('d1', -.044), ('h2', -.022), ('h1', .002), ('than', .026), ('b1', .050), ('b2', .073), ('co', .094), ('dau', .112)]
NM = [a for a, _ in SP]; XJ = np.array([b for _, b in SP]); cy = lambda x: np.interp(x, CX, CY); ry = lambda x: np.interp(x, CX, RY); rz = lambda x: np.interp(x, CX, RZ)
def cong(x):   # trọng số mềm dọc sống lưng: nửa trước theo khớp phía sau nó, nửa sau theo khớp phía trước nó
    W = {n: np.zeros(len(x)) for n in NM}; c = NM.index('than')
    for k, v in enumerate(x):
        if v >= XJ[c]: i = min(int(np.searchsorted(XJ, v, 'right'))-1, 11); j = min(i+1, 11); t = 0 if i == j else (v-XJ[i])/(XJ[j]-XJ[i])
        else: i = max(0, int(np.searchsorted(XJ, v, 'left'))); j = max(i-1, 0); t = 0 if i == j else (XJ[i]-v)/(XJ[i]-XJ[j])
        s = min(1, max(0, (t-.5)/.5)); s = s*s*(3-2*s); W[NM[i]][k] += 1-s; W[NM[j]][k] += s
    return W
J = dict(root=(None, (0, 0, 0)), than=('root', (.026, float(cy(.026)), 0)))
for a, b in (('b1', 'than'), ('b2', 'b1'), ('co', 'b2'), ('dau', 'co'), ('h1', 'than'), ('h2', 'h1'), ('d1', 'h2'), ('d2', 'd1'), ('d3', 'd2'), ('d4', 'd3'), ('d5', 'd4')): x = dict(SP)[a]; J[a] = (b, (x, float(cy(x)), 0))
MAT = (.1255, .0475, .0142); J.update(luoi=('dau', (.158, .0315, 0)), miA=('dau', MAT), miB=('dau', (MAT[0], MAT[1], -MAT[2])))
for s, q in ((1, 'A'), (-1, 'B')): J['truoc'+q] = ('b2', (.074, .044, s*.026)); J['sau'+q] = ('h2', (-.020, .040, s*.028))
V0, V1, V2, HO, HD = '#8a5230', '#d0935a', '#ffdca0', '#e8b8a4', '#c08a80'
def be_mat(x, ph, h=0.0):   # điểm trên mặt da: x dọc thân, ph góc từ sống lưng ra hông
    x = np.clip(x, -.1719, .1349); a, b = ry(x), rz(x); n = np.stack([0*x, np.cos(ph)/a, np.sin(ph)/b], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return np.stack([x, cy(x)+a*np.cos(ph), b*np.sin(ph)], -1)+n*np.asarray(h)[..., None]
def bo_vay():   # từng chiếc vảy: gốc khuất dưới hàng trước, mũi chĩa về đuôi, so le như mái ngói
    V_, F_, G, BX, r = [], [], [], [], np.random.RandomState(5); x, i = .131, 0
    while x > -.166:
        pit = np.interp(x, [-.17, -.09, .0, .06, .10, .131], [.0098, .0118, .0132, .0128, .0098, .0070]); w = np.interp(x, [-.17, -.09, 0, .06, .10, .131], [.0100, .0135, .0172, .0168, .0118, .0072]); pm = math.radians(np.interp(x, [-.075, -.05, .05, .085, .10, .131], [180, 124, 120, 106, 84, 60])); a, b = float(ry(x)), float(rz(x)); per = pm*2*(a*.45+b*.55); n = max(3, int(round(per/w))); full = pm > 3
        dp = 2*pm/n; ph0 = [-pm+dp*(k+.5+(.5 if i % 2 else 0)) for k in range(n if full or i % 2 == 0 else n-1)]
        for ph in ph0:
            L = float(np.interp(x, [.055, .085, .11], [2.25, 1.75, 1.7]))*pit*r.uniform(.96, 1.05); W_ = .64*w; o = len(V_); q = []
            for u, v, h in ((-.12, -.60, .0002), (-.12, .60, .0002), (.48, -1.0, .0018), (.48, 1.0, .0018), (.84, -.74, .0034), (.84, .74, .0034), (1.0, 0, .0052), (-.12, 0, .0016), (.45, 0, .0052)):
                xx = x-u*L; R_ = (a*abs(math.sin(ph))+b*abs(math.cos(ph))) if 0 else (float(ry(max(xx, -.171)))+float(rz(max(xx, -.171))))/2; p = be_mat(np.array([xx]), np.array([ph+v*W_/max(R_, .0085)]), np.array([h]))[0]
                if xx < -.1719: p[0] = xx
                V_.append(p); q.append((u, v))
            F_ += [(o+a_, o+b_, o+c_) for a_, b_, c_ in ((0, 2, 4), (0, 4, 6), (0, 6, 5), (0, 5, 3), (0, 3, 1), (0, 7, 8), (0, 8, 2), (2, 8, 4), (4, 8, 6), (7, 1, 8), (1, 3, 8), (3, 5, 8), (5, 6, 8))]; G += q; BX += [x-.25*L]*9
        x -= pit; i += 1
    print('VAY rows', i, 'scales', len(V_)//9); return np.array(V_), F_, np.array(G), np.array(BX)
_mesh = Fig._mesh
def mesh_(self, p):   # cho phép một phần thân là lưới vẽ sẵn
    if 'luoi_ve' not in p: return _mesh(self, p)
    V_, F_ = p['luoi_ve']; me = bpy.data.meshes.new(p['name']); me.from_pydata([B(q) for q in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(p['name'], me)); activate(ob); Q = K(V(ob)); a, b, c = (np.array([f[k] for f in F_]) for k in range(3)); n = np.cross(Q[b]-Q[a], Q[c]-Q[a]); k = np.arange(len(F_)) % 13 > 4; out = Q[a]-np.stack([Q[a][:, 0], cy(Q[a][:, 0]), 0*a], 1)
    bad = [i for i in range(len(F_)) if ((n[i] @ out[i]) < 0) == k[i]]; bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.reverse_faces(bm, faces=[bm.faces[i] for i in bad]); bm.to_mesh(me); bm.free(); return ob
Fig._mesh = mesh_; _dens = Fig._density
def dens_(self, ob, k):   # mặt trên và mặt dưới của mỗi chiếc vảy dùng chung một mảnh vẽ: nhẹ hơn một nửa
    if ob.name.startswith('vay'):
        me = ob.data; lv = np.empty(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', lv); g = self.parts[-1 if 'G' in self.parts[-1] else [i for i, p in enumerate(self.parts) if 'G' in p][0]]['G']; n = lv//9; me.uv_layers.active.data.foreach_set('uv', np.stack([g[lv, 0]*.026+(n % 20)*.04, g[lv, 1]*.0100+(n//20)*.03], 1).ravel())
    return _dens(self, ob, k)
Fig._density = dens_
@A('tete', J, tall=.13, reach=.19, tex=1024, azim=-30, elev=14, q=78)
def f(F):
    thansdf = lambda P: np.maximum((np.sqrt(((P[:, 1]-cy(P[:, 0]))/ry(P[:, 0]))**2+(P[:, 2]/rz(P[:, 0]))**2)-1)*np.minimum(ry(P[:, 0]), rz(P[:, 0]))*.9, np.maximum(-.172-P[:, 0], P[:, 0]-.126))
    def da(P, n):    # da: lưng nâu sẫm dưới vảy, bụng hồng xám, lông thưa trắng
        ph = np.abs(np.arctan2(P[:, 2]/rz(P[:, 0]), (P[:, 1]-cy(P[:, 0]))/ry(P[:, 0]))); lim = np.radians(np.interp(P[:, 0], [-.075, -.05, .05, .085, .10, .131], [180, 121, 117, 104, 88, 66])); c = mix(HO, HD, ss(nz3(P, 60, 3), -.2, .7)*.5); c = mix(c, '#fff4ea', ss(nz3(P*np.array([.5, 2, 2]), 210, 6), .42, .62)*.5); return over(c, '#6a4034', ss(lim-ph, -.05, .06))
    F.part('than', field([sdf(thansdf)]), da, None, tris=1500, voxel=.0024, weights=lambda P: cong(P[:, 0]), box=((-.176, -.004, -.046), (.130, .105, .046)), cull=False, tint=(.70, .56, .60))
    V_, F_, G, BX = bo_vay(); T = np.array(F_); s_ = []; g_ = []; rr = np.random.RandomState(1)
    for _ in range(80): w = rr.dirichlet((1, 1, 1), len(T)); s_.append(np.einsum('ij,ijk->ik', w, V_[T])); g_.append(np.einsum('ij,ijk->ik', w, G[T]))
    tr = cKDTree(np.concatenate([V_]+s_)); GG = np.concatenate([G]+g_); fid = np.concatenate([np.arange(len(V_))//9]+[np.arange(len(T))//13]*80)
    def vay(P, n):   # mỗi chiếc: gốc nâu sẫm, mũi vàng óng, vân sừng dọc và viền mỏng
        d, i = tr.query(P); u, v = GG[i, 0], GG[i, 1]; k = np.sin(fid[i]*12.9898)*43758.5453; k = k-np.floor(k); c = mix(V0, V1, ss(u, -.05, .55)); c = mix(c, V2, ss(u, .50, 1.02)*.85); c = mix(c, '#6e4028', ss(np.sin(v*17+k*6), .35, .9)*.26*ss(-u, -.95, -.1)); c = mix(c, '#fff0c8', ss(-np.abs(v), -.16, .0)*ss(u, .1, .5)*.38); return c*(.90+.18*k[:, None])
    F.part('vay', lambda P: tr.query(P)[0]-.0005, vay, None, tris=1e7, voxel=.002, weights=lambda P: cong(BX[cKDTree(V_).query(P)[1]]), cull=False, occl=False, ao=.55, density=1.15, tint=(.62, .48, .52)); F.parts[-1].update(luoi_ve=(V_, F_), G=G)
    F.part('chot', field([ell((-.168, .0130, 0), .0125, .0062, .0105)]), lambda P, n: mix(V1, V2, ss(-P[:, 0], .165, .180)*.8), 'd5', tris=90, voxel=.0014, cull=False, occl=False)
    # đầu: mõm dài, mặt trần, tai chỉ là một gờ nhỏ
    head = field([ell((.115, .0445, 0), .021, .0185, .0175), ell((.130, .0405, 0), .017, .0125, .0125), cap((.135, .039, 0), (.1565, .0330, 0), .0098, .0058)], k=.012)
    def mat(P, n):
        c = mix(HO, '#f6d0bc', ss(n[:, 1], -.2, .9)*.6); c = mix(c, HD, ss(nz3(P, 70, 4), .1, .8)*.25); c = over(c, '#9c6258', ss(P[:, 0], .1568, .1612)*.95); c = over(c, '#4a2c34', soft(np.hypot(P[:, 0]-.1605, np.abs(P[:, 2])-.0024)-.0011, .0005)*(P[:, 1] > .030)); c = over(c, '#8a5650', soft(np.abs(P[:, 1]-(.0285+(.158-P[:, 0])*.10))-.0005, .0005)*(P[:, 0] > .139)*(P[:, 0] < .1585)*.8); return over(c, '#f0948c', np.exp(-(((P[:, 0]-.1330)/.0058)**2+((P[:, 1]-.0385)/.0038)**2))*.5)
    F.part('dau', head, mat, 'dau', tris=800, voxel=.0015, density=1.6, cull=False)
    for s, q in ((1, 'A'), (-1, 'B')):
        F.part('tai', field([ell((.1045, .0500, s*.0178), .0050, .0072, .0026, (0, 0, -20))]), lambda P, n: mix('#f0bca8', '#a86a64', ss(-np.hypot((P[:, 0]-.1045)/.0050, (P[:, 1]-.0500)/.0072), -.65, -.25)), 'dau', tris=120, voxel=.0011, cull=False, occl=False)
        eye3(F, (MAT[0], MAT[1], s*(MAT[2]-.0022)), .0066, 'dau', '#4a2c20', s, ring='#c89084', look=(.25, .15)); F.part('mimat', field([ell((MAT[0], MAT[1], s*(MAT[2]-.0022)), .0076, .0076, .0067)]), lambda P, n: over(mix('#e8b8a4', '#d09a8c', ss(-n[:, 1], -.2, .6)), '#6a4040', soft(np.abs(P[:, 1]-MAT[1]+.0022-((P[:, 0]-MAT[0])/.0077)**2*.0022)-.0006, .0004)), 'mi'+q, tris=150, voxel=.0012, cull=False, occl=False)
        def chan(P, n, s=s): c = plume(P, V0, V1, 96, dirv=(-.5, -1, 0), amt=.55, hi=.35); c = mix(c, HO, ss(-n[:, 2]*s, -.05, .35)); return mix(c, '#b07e70', ss(-P[:, 1], -.012, -.004))
        F.part('truoc', field([ell((.075, .038, s*.027), .0155, .0185, .0110, (0, 0, 12)), cap((.077, .030, s*.0315), (.084, .0105, s*.0345), .0105, .0082), ell((.087, .0070, s*.0345), .0105, .0068, .0088)], k=.008), chan, 'truoc'+q, tris=420, voxel=.0017, cull=False)
        F.part('sau', field([ell((-.020, .034, s*.029), .0190, .0200, .0120, (0, 0, -10)), cap((-.021, .025, s*.0335), (-.020, .0100, s*.0355), .0110, .0092), ell((-.016, .0065, s*.0355), .0125, .0065, .0092)], k=.008), chan, 'sau'+q, tris=420, voxel=.0017, cull=False)
        F.part('vuot', field([cap((.0935, .0085, s*.0345+z), (.1035-abs(z)*.35, .0060, s*.0345+z*1.15), .0029, .0024) for z in (-.0052, 0, .0052)]+[cap((.1035-abs(z)*.35, .0060, s*.0345+z*1.15), (.1085-abs(z)*.45, .0014, s*.0345+z*1.2), .0024, .0010) for z in (-.0052, 0, .0052)], k=.0008), lambda P, n: mix('#a89484', '#fff2dc', ss(P[:, 0], .094, .106)), 'truoc'+q, tris=260, voxel=.0010, cull=False, occl=False, density=1.2)
        F.part('mong', field([cap((-.0055, .0058, s*.0355+z), (.0005, .0018, s*.0355+z*1.1), .0024, .0012) for z in (-.0058, 0, .0058)], k=.0006), '#e8d8c4', 'sau'+q, tris=140, voxel=.0010, cull=False, occl=False)
    F.part('luoi', field([cap((.158, .0312, 0), (.215, .0262, 0), .0026, .0022), cap((.215, .0262, 0), (.262, .0205, 0), .0022, .0016)], k=.002), lambda P, n: mix('#e8607c', '#ff9cac', ss(n[:, 1], 0, 1)), 'luoi', tris=200, voxel=.0010, box=((.153, .015, -.006), (.267, .037, .006)), cull=False, occl=False)
_rm = os.remove
if 'POSE' in os.environ: os.remove = lambda p: None if p.endswith('.png') else _rm(p)
A.run(); os.remove = _rm
CUON = dict(than=-62, b1=-32, b2=-35, co=-44, dau=-47, h1=30, h2=29, d1=27, d2=27, d3=28, d4=31, d5=31)
if 'POSE' in os.environ:   # soi các bước cuộn
    arm = bpy.data.objects['tete_rig']; me = [c for c in arm.children_recursive if c.type == 'MESH'][0]
    for t in (0, .45, .75, 1):
        for b in arm.pose.bones: b.rotation_mode = 'XYZ'; b.rotation_euler = (0, 0, math.radians(CUON.get(b.name, 0)*t)); b.scale = (1, 1, 1)
        for q in 'AB':
            arm.pose.bones['truoc'+q].rotation_euler = (0, 0, math.radians(-75*t)); arm.pose.bones['sau'+q].rotation_euler = (0, 0, math.radians(70*t)); arm.pose.bones['mi'+q].scale = (t+.001,)*3
            for w in ('truoc', 'sau'): arm.pose.bones[w+q].scale = (1-.35*t,)*3
        arm.pose.bones['luoi'].scale = (.04 if t else 1,)*3; bpy.context.view_layer.update(); [snapshot(f'/tmp/35_w/pose_{int(t*100):03d}_{i}.png', [arm], size=420, elev=e, azim=a) for i, (e, a) in enumerate(((8, 0), (18, -40)))]
    _rm('/home/user/book/ch35/models/props/tete.png')
