# đồ vật chương 8: kính hầm, kính vòm, cá ba kiểu, cá to mở mang, rùa biển, sứa, cá ngựa, bạch tuộc, rong, đàn cá nhỏ, ba lô, số đếm, thanh chắn, hải âu, cua
import sys; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, '/home/user/book/ch08/src')
from claylib import *
from chu3d import chu
from hinh import *
import claylib
P = Props('/home/user/book/ch08/src/_raw/props', only=sys.argv[1:] and [a for a in sys.argv[1:] if a.isalnum()] or None)
KEM, LAM, NGOC, SAN, VANG, HONG = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6'
MAT, MA = '#2f2836', '#f7a8a8'
def Y(c, d, a=-.6, b=.7): return lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, a, b))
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
def tam(name, V_, F_, col, two=False):      # tấm mỏng
    if two: n = len(V_); V_ = V_+V_; F_ = F_+[tuple(reversed([i+n for i in f])) for f in F_]
    me = bpy.data.meshes.new(name); me.from_pydata([B(v) for v in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=0); vmat(ob, name); shade_smooth(ob); return ob
# ── kính
def cung(x, a, k=1.): return (x, H(x)+.03+math.sin(a)*RY*k, ZC+math.cos(a)*RZ*k)
@P('kinh')
def f():      # kính hầm: nửa sau và nóc, thêm vệt bóng loáng phía trước
    X = np.linspace(-10.5, 11.2, 46); A = np.linspace(math.pi*.36, math.pi*.985, 12); V_ = [cung(x, a, .985) for x in X for a in A]; n = len(A)
    F_ = [(i*n+j, (i+1)*n+j, (i+1)*n+j+1, i*n+j+1) for i in range(len(X)-1) for j in range(n-1)]
    g1 = tam('glass1', V_, F_, lambda P, n: mix('#6cc0dc', '#b4ecf6', ss(nz3(P, .9, 2), -.2, .6)), True)
    V_ = []; F_ = []
    for k in range(13):      # vệt sáng nghiêng trên kính sau và trên nóc
        x0 = -9.9+1.66*k
        for a0, a1, w, dx in ((.90, .62, .10, .22), (.86, .60, .035, .42)):
            b = len(V_); q = np.linspace(a0*math.pi, a1*math.pi, 7); V_ += [cung(min(11.1, x0+dx+s*w+(.30*(i/6))), a, .975) for i, a in enumerate(q) for s in (-1, 1)]; F_ += [(b+2*i, b+2*i+1, b+2*i+3, b+2*i+2) for i in range(6)]
    return [g1, tam('glassy2', V_, F_, '#ffffff', True)]
@P('kinhvom')
def f():      # kính Vòm Ngắm, tọa độ thế giới
    D = [math.radians(d) for d in np.linspace(163, 377, 32)]; E = np.linspace(.02, 1.44, 9); v = lambda a, e, k=.985: (CX+math.cos(a)*math.cos(e)*CR*k, HC+.03+math.sin(e)*CH*k, CZ+math.sin(a)*math.cos(e)*CR*k)
    n = len(E); F_ = [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(len(D)-1) for j in range(n-1)]; F_ = [f for f in F_ if not (abs(163+(f[0]//n)*214/31-180) < 27 and f[0] % n < 5)]
    g1 = tam('glass1', [v(a, e) for a in D for e in E], F_, lambda P, n: mix('#6cc0dc', '#b4ecf6', ss(nz3(P, .9, 2), -.2, .6)), True)
    V_ = []; F_ = []
    for d in (212, 246, 288, 324, 354):
        for w, dx in ((3.2, 0), (1.1, 7)):
            b = len(V_); V_ += [v(math.radians(d+dx+s*w+i*1.5), e, .972) for i, e in enumerate(np.linspace(.28, 1.02, 8)) for s in (-1, 1)]; F_ += [(b+2*i, b+2*i+1, b+2*i+3, b+2*i+2) for i in range(7)]
    return [g1, tam('glassy2', V_, F_, '#ffffff', True)]
# ── cá
def mm(name, ob, M, res=.55, them=(), pivot=None): o = fuse(name, [ob, nhe('m', [(a, b, res) for a, b, *_ in M]+list(them), res)], **({} if pivot is None else dict(pivot=pivot))); return o
def mat(x, y, z, r, s): return [([ell((x,y,z), r, r, r*.55)], '#fffdf8'), ([ell((x+r*.16,y,z+s*r*.32), r*.70, r*.74, r*.38)], MAT), ([ell((x+r*.34,y+r*.30,z+s*r*.62), r*.24, r*.26, r*.14)], '#ffffff'), ([ell((x-r*.14,y-r*.28,z+s*r*.64), r*.12, r*.13, r*.08)], '#ffffff')]
def ca(than, bung, soc, vay, cao=1., kieu=0):
    L, h, w = .165, .118*cao, .062
    def c(P, n): return mix(bung, than, ss(P[:,1]/h+n[:,1]*.25, -.75, .15))
    V1 = lambda P, n: mix(vay, '#fff6dc', ss(np.sin(np.arctan2(P[:,1], -P[:,0]-.1)*26), .55, .9)*.5)
    b = sculpt('than', [([ell((0,0,0), L, h, w), ell((.085,-.006,0), .078, h*.74, w*.96)], c), ([ell((-.005,h*.98,0), .088, .040, .012, (0,0,-10)), ell((-.065,h*.86,0), .040, .034, .010, (0,0,24))], V1), ([ell((-.045,-h*.98,0), .044, .030, .010, (0,0,28))], V1),
        ([ell((.118,-.030,s*.048), .018, .013, .012) for s in (-1,1)], MA), ([tube([(.158,-.030,s*.012),(.150,-.038,s*.026),(.138,-.036,s*.036)], .0042) for s in (-1,1)], '#a8505c')], .0062, tris_max=1100, clay_amp=.0005)
    SO = []
    if kieu == 0: SO = [([ell((x,0,0), .0125, h*math.sqrt(1-(x/L)**2)*1.045, w*math.sqrt(1-(x/L)**2)*1.10, (0,0,-8)) for x in (.042,-.030,-.095)], soc, .62)]
    elif kieu == 1: SO = [([tube([(x, y+.012*math.cos(x*9), s*w*1.012*math.sqrt(max(.02, 1-(x/L)**2-(y/h)**2))) for x in np.linspace(-.13,.045,7)], .0070,.0045) for y in (.050,.008,-.034) for s in (-1,1)], soc, .5)]
    else: SO = [([ell((x,y,s*w*.985*math.sqrt(max(.02, 1-(x/L)**2-(y/h)**2))), .0135,.0135,.005) for x,y in ((-.01,.055),(-.055,.030),(-.02,.010),(-.085,-.008),(-.045,-.030),(.01,-.042),(.03,.072),(-.095,.040)) for s in (-1,1)], soc, .45)]
    b = mm('than', b, [q for s in (-1,1) for q in mat(.098,.022,s*.047,.034,s)], .6, SO)
    d = sculpt('duoi', [([ell((-.212,.052,0), .066, .030, .011, (0,0,-34)), ell((-.212,-.052,0), .066, .030, .011, (0,0,34)), ell((-.172,0,0), .036, .026, .018)], V1)], .0066, tris_max=300, clay_amp=0, pivot=(-.150,0,0))
    v = sculpt('vay', [([ell((-.005,-.040,.070), .038, .024, .008, (20,0,34))], V1)], .0060, tris_max=130, clay_amp=0, pivot=(.022,-.022,.058))
    return [b, d, v]
@P('ca1')
def f(): return ca('#ffc24a', '#ffeaa8', '#5aa8d8', '#f59a4c', 1.0, 0)
@P('ca2')
def f(): return ca('#f2849c', '#ffe0dc', '#ffd0d8', '#b884dc', 1.12, 2)
@P('ca3')
def f(): return ca('#4cb0c8', '#d4f4ee', '#e8fbf4', '#ffc84a', .92, 1)
@P('ca4')
def f(): return ca('#f0705c', '#ffdcc4', '#fff0dc', '#ffb44c', 1.0, 0)
@P('catto')
def f():      # bạn cá to dài 1,2 m nhìn về +x; 'mangT' 'mangP' nắp mang (bản lề ở mép trước), 'duoi', 'vay', 'ham'
    def vay_ca(P, n): u = np.sin((P[:,0]-P[:,1]*.55)*46); v = np.sin((P[:,0]+P[:,1]*.55)*46); return mix(mix('#8fd6d0', '#f4f6dc', ss(-P[:,1]-n[:,1]*.05, -.04, .15)), '#3f9cae', ss(P[:,1]+n[:,1]*.06, .05, .22)), ss(u*v, .25, .7)
    def c(P, n): a, k = vay_ca(P, n); return mix(a, mix(a, '#ffffff', np.full(len(P), .42)), k*ss(-P[:,0], -.06, .0))
    V1 = lambda P, n: mix('#f6a24c', '#ffe09a', ss(np.sin(np.arctan2(P[:,1], -P[:,0]-.25)*30), .1, .9)); R = (.335, .235, .135)
    khe = [ell((.135-.030*k, -.010, s*(.126-.004*k)), .010, .098-.010*k, .012, (0,0,-4)) for k in range(4) for s in (-1,1)]
    b = sculpt('than', [([ell((0,0,0), *R), ell((.20,-.005,0), .165, .182, .118), ell((-.28,0,0), .15, .10, .060)], c), ([ell((.105,-.012,s*.101), .070, .128, .030) for s in (-1,1)], '#e8788a'), (khe, '#b84860'), ([ell((.02,.228,0), .200, .075, .018, (0,0,-8)), ell((-.17,.170,0), .080, .055, .014, (0,0,20))], V1), ([ell((-.12,-.205,0), .075, .052, .014, (0,0,28))], V1),
        ([ell((.300,-.045,s*.070), .030, .020, .020) for s in (-1,1)], MA), ([tube([(.362,-.052,s*.012),(.350,-.072,s*.040),(.322,-.070,s*.068)], .0075) for s in (-1,1)], '#8a4a5c')], .0115, tris_max=3000, clay_amp=.0012)
    VR = []; FR = []
    for i in range(6):
        for j in range(5):
            x = .02-.068*i+(.034 if j%2 else 0); y = .125-.058*j; 
            if (x/.335)**2+(y/.235)**2 > .74 or x > .035: continue
            for s in (-1, 1):
                k0 = len(VR); zz = lambda px, py: s*(.135*math.sqrt(max(.05, 1-(px/.335)**2-(py/.235)**2))+.004)
                for a in np.linspace(math.pi*.55, math.pi*1.45, 6):
                    for q in (1.0, .78): px, py = x+.032*math.cos(a)*q, y+.029*math.sin(a)*(q if 0 else 1); VR.append((px, py, zz(px, py)))
                FR += [(k0+2*i, k0+2*i+1, k0+2*i+3, k0+2*i+2) for i in range(5)]
    b = mm('than', b, [q for s in (-1,1) for q in mat(.262,.058,s*.090,.052,s)], .8); b = fuse('than', [b, tam('v', VR, FR, '#dcf6ee', True)])
    d = sculpt('duoi', [([ell((-.515,.105,0), .135, .058, .018, (0,0,-36)), ell((-.515,-.105,0), .135, .058, .018, (0,0,36)), ell((-.420,0,0), .070, .055, .034)], V1)], .0125, tris_max=520, clay_amp=0, pivot=(-.385,0,0))
    nap = []
    for s, n_ in ((1,'mangT'), (-1,'mangP')): nap.append(sculpt(n_, [([ell((.118,-.008,s*.126), .088, .150, .020, (0,s*9,0))], lambda P, n: mix('#62bcc4', '#a8e4da', ss(n[:,1]+n[:,2]*s*.3, -.5, .8))), ([tube([(.118+.086*math.cos(a), -.008+.148*math.sin(a), s*(.128+.006*math.cos(a))) for a in np.linspace(math.pi*.58, math.pi*1.42, 9)], .0085)], '#fff0c8')], .0095, tris_max=620, clay_amp=0, pivot=(.196,-.008,s*.112)))
    v = [sculpt(n_, [([ell((-.045,-.095,s*.172), .105, .050, .012, (s*24,s*26,30))], V1)], .0110, tris_max=240, clay_amp=0, pivot=(.030,-.065,s*.128)) for s, n_ in ((1,'vayT'), (-1,'vayP'))]
    return [b, d]+nap+v
@P('rua')
def f():      # rùa biển dài 1,05 m, đầu về +z; 'vT' 'vP' vây trước, 'cT' 'cP' chân sau, 'dau'
    def mai(P, n):
        x, z = P[:,0], P[:,2]; c = mix('#5c9a62', '#a8cc74', ss(n[:,1], .1, .95)); d = np.full(len(P), 9.)
        C_ = [(0,.20),(0,0),(0,-.20)]+[(s*.19,q) for s in (-1,1) for q in (.12,-.09)]
        D = np.sort(np.stack([np.hypot((x-a)*1.0, (z-b_)*1.05) for a, b_ in C_], 1), 1); k = D[:,1]-D[:,0]; c = mix('#f6e6a4', c, ss(k, .014, .034)); return mix(c, '#3f7c5c', ss(-n[:,1], -.05, .3)*.6)
    da = lambda P, n: mix(mix('#6cb48c', '#c4e8b0', ss(n[:,1]*.6+n[:,2]*.4, -.5, .8)), '#3f8f74', ss(nz3(P, 22, 4), .30, .44)*.55)
    def mnet(P, n): return mix('#c87848', '#f4bc70', ss(n[:,1]+P[:,1]*1.5, .5, 1.2))
    b = sculpt('than', [([ell((0,.055,0), .335, .175, .395)], lambda P, n: mix('#a8714c', '#fbe6b0', ss(n[:,1], -.05, .35))), ([ell((0,-.005,0), .345, .065, .405)], '#e0d48c'), ([ell((0,-.045,.0), .285, .085, .345)], lambda P, n: mix('#f8ecc0', '#e4cc8c', ss(np.sin(P[:,2]*26), .6, .9)*.6)), ([cap((0,.005,.34),(0,.055,.47), .088, .080)], da), ([cap((0,-.01,-.36),(0,-.02,-.46), .030,.008)], da)], .0120, tris_max=2300, clay_amp=.0014)
    def vay_(x, z, r, n=6, a0=0):      # một mảnh mai sáu cạnh ôm theo mặt mai
        y = .055+.175*math.sqrt(max(.03, 1-(x/.335)**2-(z/.395)**2)); nx, ny, nz = x/.335**2, (y-.055)/.175**2, z/.395**2; l = math.sqrt(nx*nx+ny*ny+nz*nz); N3 = np.array([nx,ny,nz])/l; u = np.cross(N3, [0,0,1.]); u /= np.linalg.norm(u); v = np.cross(N3, u); c0 = np.array([x,y,z])
        def m(bm):
            T = [bm.verts.new(B(tuple(c0+N3*.014+(u*math.cos(a0+2*math.pi*k/n)+v*math.sin(a0+2*math.pi*k/n))*r*.80))) for k in range(n)]; D = [bm.verts.new(B(tuple(c0-N3*.030+(u*math.cos(a0+2*math.pi*k/n)+v*math.sin(a0+2*math.pi*k/n))*r))) for k in range(n)]; t = bm.verts.new(B(tuple(c0+N3*.022)))
            for k in range(n): bm.faces.new((T[k], T[(k+1)%n], t)); bm.faces.new((D[k], D[(k+1)%n], T[(k+1)%n], T[k]))
        return dict(mesh=m)
    VM = [vay_(0,.215,.112), vay_(0,.0,.124), vay_(0,-.215,.112)]+[vay_(s*.180,q,.110) for s in (-1,1) for q in (.115,-.110)]; VN = [vay_(s*.125,.300,.062) for s in (-1,1)]+[vay_(s*.268,.0,.066) for s in (-1,1)]+[vay_(s*.125,-.300,.062) for s in (-1,1)]
    b = fuse('than', [b, nhe('m', [(VM, mnet), (VN, lambda P, n: mix('#b0683f', '#e49c5c', ss(n[:,1], .2, 1)))], .6, goc=24)])
    hd = sculpt('dau', [([ell((0,.085,.555), .112, .108, .118), ell((0,.055,.635), .070, .060, .060)], da), ([ell((s*.082,.050,.620), .024, .017, .016) for s in (-1,1)], MA), ([tube([(-.050,.040,.668),(-.022,.026,.690),(0,.024,.695),(.022,.026,.690),(.050,.040,.668)], .0060)], '#4a6a5c'), ([ell((s*.014,.074,.692), .005, .006, .004) for s in (-1,1)], '#3c5c54')], .0078, tris_max=1500, clay_amp=.0006)
    hd = mm('dau', hd, [q for s in (-1,1) for q in [([ell((s*.082,.108,.610), .030, .040, .038)], '#fffdf8'), ([ell((s*.094,.106,.622), .022, .030, .029)], MAT), ([ell((s*.104,.120,.638), .008, .011, .010)], '#ffffff')]], .7, pivot=(0,.05,.46))
    o = [b, hd]
    for s, a in ((1,'T'), (-1,'P')):
        o.append(sculpt('v'+a, [([ell((s*.40,.0,.245), .150, .026, .088, (0,s*16,0)), ell((s*.585,-.004,.150), .150, .020, .062, (0,s*40,0))], da)], .0110, tris_max=620, clay_amp=.0006, pivot=(s*.285,.0,.245)))
        o.append(sculpt('c'+a, [([ell((s*.275,-.010,-.355), .125, .022, .066, (0,s*48,0))], da)], .0110, tris_max=300, clay_amp=.0006, pivot=(s*.205,-.005,-.290)))
    return o
@P('sua')
def f():      # sứa phát sáng cao 0,55 m; 'chuong' phập phồng, 't1' 't2' 't3' tua
    ch = sculpt('chuong', [([lathe(curve([(0,.165),(.075,.155),(.140,.100),(.165,.025),(.150,0),(.120,.022),(.060,.070),(0,.085)], 3), n=30)], lambda P, n: mix(mix('#f29ad0', '#fff0fa', ss(P[:,1], .02, .17)), '#c88af0', ss(np.sin(np.arctan2(P[:,2],P[:,0])*8), .5, .9)*.55))], .0085, tris_max=1100, clay_amp=0, ao=.1)
    ch = mm('chuong', ch, [([ell((s*.046,.072,.138), .016, .021, .011) for s in (-1,1)], MAT), ([ell((s*.046+.005,.079,.148), .0055, .007, .004) for s in (-1,1)], '#ffffff'), ([ell((s*.088,.046,.134), .016, .010, .008) for s in (-1,1)], '#ff9ab4'), ([tube([(-.018,.046,.158),(-.009,.041,.161),(0,.039,.162),(.009,.041,.161),(.018,.046,.158)], .0042)], '#a04c80')], .6)
    o = [ch]
    for k in range(3):
        Q = []
        for j in range(3): a = (k+j*3)*2*math.pi/9; R = .105 if j else .05; Q.append(tube([(R*math.cos(a)*(1-.1*i)+.014*math.sin(i*1.5+k), .03-.072*i, R*math.sin(a)*(1-.1*i)) for i in range(6)], .0125, .004))
        o.append(nhe(f't{k+1}', [(Q, lambda P, n: mix('#fbd0f0', '#b898f4', ss(-P[:,1], 0, .36)), .42)], pivot=(0,.03,0)))
    return o
@P('cangua')
def f():      # cá ngựa cao 0,42 m, nhìn về +x
    c = lambda P, n: mix(mix('#f6b048', '#ffe49a', ss(n[:,0]*.7+n[:,2]*.3, -.2, .9)), '#e08a3c', ss(np.sin(P[:,1]*120), .45, .9)*.45)
    q = [(.005,.235,0),(-.012,.180,0),(.010,.120,0),(.014,.060,0),(-.012,.005,0),(-.030,-.050,0),(-.014,-.096,0),(.024,-.108,0),(.046,-.082,0),(.034,-.056,0)]
    b = sculpt('than', [([tube(q, .050, .010), ell((.012,.110,0), .058, .070, .046), ell((.022,.262,0), .052, .046, .040), cap((.055,.250,0),(.112,.236,0), .019,.015), ell((.118,.235,0), .016,.022,.020)], c), ([ell((-.006+.016*k,.312-.005*k*k,0), .010, .020, .008, (0,0,-16*k)) for k in range(-1,2)], '#f0705c'), ([ell((.046,.234,s*.034), .014, .010, .008) for s in (-1,1)], '#ff9a8c')], .0062, tris_max=1500, clay_amp=.0004)
    b = mm('than', b, [r for s in (-1,1) for r in mat(.036,.270,s*.032,.019,s)], .6)
    v = sculpt('vay', [([ell((-.072,.120,0), .034, .046, .007)], lambda P, n: mix('#f0705c', '#ffd8a0', ss(np.sin(P[:,1]*190), .2, .8)))], .0062, tris_max=180, clay_amp=0, pivot=(-.040,.120,0))
    return [b, v]
@P('bachtuoc')
def f():      # bạch tuộc con màu tím hồng cao 0,40; 'dau', 'x1' 'x2' hai nhóm xúc tu
    c = lambda P, n: mix('#a070cc', '#e8b8f0', ss(n[:,1]*.7+n[:,2]*.5+nz3(P, 16)*.15, -.5, .9)); U = lambda P, n: mix(c(P, n), '#ffe0ec', ss(-n[:,1], .25, .6)*.8)
    d = sculpt('dau', [([ell((0,.240,-.012), .128, .138, .118), ell((0,.120,.005), .098, .070, .088)], c), ([ell((s*.092,.140,.072), .018, .012, .010) for s in (-1,1)], '#ff9ab8'), ([tube([(-.022,.128,.098),(0,.118,.102),(.022,.128,.098)], .0052)], '#6a3c78')], .0090, tris_max=1300, clay_amp=.0006)
    d = mm('dau', d, [r for s in (-1,1) for r in [([ell((s*.050,.186,.084), .034, .040, .022)], '#fffdf8'), ([ell((s*.049,.184,.097), .024, .030, .014)], MAT), ([ell((s*.049+.008,.196,.109), .008, .010, .006)], '#ffffff')]], .7, pivot=(0,.09,0))
    o = [d]
    for g in (0, 1):
        Q = []
        for k in range(4): a = (k*2+g)*math.pi/4+.2; Q.append(tube([(math.cos(a)*r, y, math.sin(a)*r*.85) for r, y in ((.050,.100),(.100,.060),(.155,.028),(.210,.030),(.245,.062),(.228,.092))], .034, .010))
        o.append(sculpt(f'x{g+1}', [(Q, U)], .0100, tris_max=900, clay_amp=0, pivot=(0,.08,0)))
    return o
@P('cua')
def f():      # cua nhỏ giơ càng, rộng 0,30; 'cT' 'cP' hai càng
    R = Y('#f58a6c', '#d8584c'); b = sculpt('than', [([ell((0,.070,0), .092, .050, .066)], R), ([cap((s*.07,.060,z),(s*.135,.070,z*1.5),.012,.010) for s in (-1,1) for z in (-.035,.0,.035)]+[cap((s*.135,.070,z*1.5),(s*.152,.006,z*1.8),.010,.006) for s in (-1,1) for z in (-.035,.0,.035)], R), ([cap((s*.032,.10,.030),(s*.036,.140,.040),.008) for s in (-1,1)], R), ([ell((s*.036,.145,.042), .012, .012, .012) for s in (-1,1)], R)], .0070, tris_max=900, clay_amp=.0004)
    b = mm('than', b, [([ell((s*.036,.154,.042), .022, .022, .020) for s in (-1,1)], '#fffdf8'), ([ell((s*.035,.154,.056), .0135, .0155, .009) for s in (-1,1)], MAT), ([ell((s*.035+.005,.160,.064), .005, .006, .003) for s in (-1,1)], '#ffffff'), ([tube([(-.020,.072,.066),(0,.063,.070),(.020,.072,.066)], .0042)], '#8a3a40')], .6)
    return [b]+[sculpt(n, [([cap((s*.075,.080,.035),(s*.125,.125,.050),.014), ell((s*.140,.165,.052), .034, .042, .022, (0,0,s*-20)), ell((s*.118,.200,.052), .012, .026, .012, (0,0,s*-24)), ell((s*.160,.200,.052), .014, .028, .012, (0,0,s*14))], R)], .0070, tris_max=420, clay_amp=.0004, pivot=(s*.075,.08,.035)) for s, n in ((1,'cT'), (-1,'cP'))]
@P('rong')
def f():      # bụi rong lá to cao 1,5 m, hai thân 'r1' 'r2' đung đưa quanh gốc
    o = []
    for g, (x, h, sd) in enumerate(((-.12,1.5,1), (.16,1.15,5))):
        V_, F_ = [], []; r = random.Random(sd); p = lambda t: (x+.08*math.sin(1+t*6+sd)*t, h*t, .05*math.sin(t*5+sd)*t); n = 13
        for k in range(n):
            t = (k+1)/(n+.2); q = p(t); s = 1 if k % 2 else -1; L = (.34-.12*t)*r.uniform(.85,1.1); w = .050; b = len(V_)
            for i, (u, ww) in enumerate(((0,.3),(.33,1),(.68,.85),(1,.05))): V_ += [(q[0]+s*L*u, q[1]+.20*u-.10*u*u-w*ww, q[2]+.05*math.sin(u*3+k)), (q[0]+s*L*u, q[1]+.20*u-.10*u*u+w*ww, q[2]+.05*math.sin(u*3+k))]
            F_ += [(b+2*i, b+2*i+2, b+2*i+3, b+2*i+1) for i in range(3)]
        la = tam('la', V_, F_, lambda P, n, h=h: mix('#3f9a72', '#c4e078', ss(P[:,1]/h+nz3(P, 6)*.18, .05, .95)), True); th = nhe('th', [([tube([p(t) for t in np.linspace(0, 1, 9)], .020, .008)], '#5aa070', .4)]); o.append(fuse(f'r{g+1}', [la, th], pivot=(x,0,0)))
    return o
@P('danca')
def f():      # đàn cá bạc nhỏ xa xa, hai nhóm 'g1' 'g2'
    o = []
    for g in (0, 1):
        r = random.Random(7+g); Q = []; D = []
        for k in range(8): x, y, z = r.uniform(-.75,.75), r.uniform(-.28,.28), r.uniform(-.25,.25); Q.append(ell((x,y,z), .070,.026,.014)); D += [extr([(x-.062,y),(x-.100,y+.026),(x-.090,y),(x-.100,y-.026)], .006, (0,0,z))]
        o.append(nhe(f'g{g+1}', [(Q, Y('#eaf6fa', '#8cb8dc') if g else Y('#fff0b8', '#f0b45c'), .5), (D, '#a8cce4' if g else '#f6c87c', .3)]))
    return o
@P('balo')
def f():      # ba lô của Cốm cao 0,27, đeo sau lưng (mặt ngoài về -z). Gốc ở giữa mặt áp lưng; 'nap' nắp mở
    b = sculpt('tui', [([box((0,-.010,-.062), .098, .112, .052, .045)], Y('#8cccc8', '#5aa4a8')), ([box((0,-.045,-.118), .066, .052, .016, .016)], '#f6c2a8'), ([box((0,-.022,-.136), .040, .0055, .003, .002)], '#fffaf0'), ([ell((0,-.055,-.137), .018, .018, .005)], VANG)], .0068, tris_max=1100, clay_amp=.0004)
    n = sculpt('nap', [([box((0,.098,-.070), .104, .020, .062, .018), box((0,.070,-.124), .104, .036, .012, .012)], '#f0907c'), ([ell((0,.050,-.138), .014, .014, .008)], VANG)], .0068, tris_max=480, clay_amp=.0004, pivot=(0,.105,-.012))
    d = nhe('day', [([tube([(s*.062,.095,-.010),(s*.074,.115,.030),(s*.080,.085,.066),(s*.078,.0,.072),(s*.076,-.075,.030),(s*.070,-.095,-.010)], .0095) for s in (-1,1)], '#f6c2a8', .5)])
    return [b, n, d]
@P('so')
def f():      # bảy con số đặt trên đầu bảy con cá, tọa độ thế giới khu b
    M = ['#e8604c','#e88a2c','#3c80a6','#c8508c','#458a88','#e8604c','#3c80a6']; o = []
    for k, (x, y, z) in enumerate(CA):
        n = nhe('nen', [([ell((x,y+.315,z+.05), .125, .125, .022)], KEM, .55), ([ring((x,y+.315,z+.062), .122,   .0120, 'z', n=16)], M[k], .4)]); c = chu('c', str(k+1), .215, .016, (x, y+.243, z+.074), M[k], res=1); o.append(fuse(f'n{k+1}', [n, c], pivot=(x,y+.315,z+.05)))
    return o
@P('chan')
def f():      # thanh chắn trước miệng hầm; 'can' nhấc lên quanh trục z
    tru = nhe('tru', [([cyl((0,0,0),(0,.66,0),.070,.060,n=16)], '#3c80a6'), ([cyl((0,.0,0),(0,.07,0),.12,.10,n=16)], KEM), ([ell((0,.70,0), .060,.060,.060)], VANG)])
    can = nhe('can', [([cyl((0,.56,.10+.155*k),(0,.56,.10+.155*(k+1)),.032,n=12) for k in range(0,9,2)], SAN, .5), ([cyl((0,.56,.10+.155*k),(0,.56,.10+.155*(k+1)),.032,n=12) for k in range(1,9,2)], KEM, .5), ([ell((0,.56,1.52), .046,.046,.046)], VANG, .6), ([box((0,.56,.03), .045,.060,.075,.02)], KEM, .6)], pivot=(0,.56,0))
    return [tru, can]
@P('haiau')
def f():      # hải âu sải cánh 0,8 m, bay về +x; 'cT' 'cP' cánh
    t = sculpt('than', [([ell((0,0,0), .145, .062, .060), ell((.135,.042,0), .055, .050, .048), ell((-.150,.010,0), .062, .018, .050)], Y('#ffffff', '#c4d4e8')), ([cap((.180,.036,0),(.225,.026,0), .016,.005)], '#f6a83c'), ([ell((.155,.055,s*.042), .009, .010, .005) for s in (-1,1)], MAT)], .0085, tris_max=800, clay_amp=0)
    return [t]+[sculpt(n, [([ell((-.005,.025,s*.130), .070,.014,.110,(s*-10,0,0)), ell((-.045,.030,s*.285), .050,.011,.125,(s*6,s*18,0))], lambda P, n_: mix('#ffffff', '#7c8cac', ss(np.abs(P[:,2]), .30, .36)))], .0085, tris_max=420, clay_amp=0, pivot=(0,.018,s*.045)) for s, n in ((1,'cT'), (-1,'cP'))]
P.run()
