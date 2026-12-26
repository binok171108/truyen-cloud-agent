import sys, json; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch28/src/_raw/props')
def dat(c0, c1, sd):   # mẩu đất nặn hình nhánh san hô có vòng dây; gốc tọa độ là chỗ buộc
    r = random.Random(sd); z = lambda: r.uniform(-.025, .03); A1, A2 = (-.075, .085, z()), (.080, .10, z()); pr = [cap((0, -.13, 0), (0, .04, 0), .036, .033), cap((0, .03, 0), A1, .032, .027), cap((0, .03, 0), A2, .032, .027), cap(A1, (-.145, .155, z()), .027, .021), cap(A1, (-.050, .195, z()), .027, .021), cap(A2, (.045, .205, z()), .027, .021), cap(A2, (.150, .170, z()), .027, .021), ell((0, -.135, 0), .055, .022, .045)]
    return [sculpt('than', [(pr, lambda P_, n: mix(mix(c0, c1, ss(np.hypot(P_[:, 0], P_[:, 1]), .05, .19)), '#ffffff', ss(n[:, 1], .4, 1)*.25))], .0060, tris_max=900)]
@P('dat1')
def f(): return dat('#e8483c', '#ffa890', 1)
@P('dat2')
def f(): return dat('#e8a020', '#ffe68c', 2)
@P('dat3')
def f(): return dat('#2f8ad0', '#a4e0ff', 3)
@P('nut')   # nút dây buộc
def f(): return [sculpt('nut', [([ring((0, 0, 0), .040, .011, 'x', 14), ring((.012, 0, 0), .040, .010, 'x', 14), cap((0, .035, .02), (-.035, .065, .035), .008, .006), cap((0, .035, .02), (.035, .062, .035), .008, .006)], '#fffdf2')], .0040, tris_max=420)]
CX = [-.78, -.40, -.02, .36, .74]
@P('cat', elev=40, azim=0)   # lớp vụn và rêu mịn trên cát: năm khoảnh, mỗi khoảnh biến mất khi hải sâm đi qua
def f():
    out = []
    for i, x in enumerate(CX):
        r = random.Random(i); g = grid(f'm{i+1}', lambda U, V_, x=x, i=i: np.stack([x+np.cos(U*2*math.pi)*V_*(.225+.020*np.sin(U*18.85+i)), .010-.008*V_**3+0*U, np.sin(U*2*math.pi)*V_*(.205+.018*np.sin(U*25.1+i*2))], 1), 40, 12, lambda P_, n: mix(mix('#8c9a5c', '#b8b074', ss(nz3(P_, 20, 3), -.4, .6)), '#6a6440', ss(nz3(P_, 70, 5), .35, .6)*.8), flip=True)
        v = [(ell((x+r.uniform(-.17, .17), .012, r.uniform(-.15, .15)), .014+r.random()*.010, .009, .012, (0, r.uniform(0, 180), 0)), ('#c8743c', '#5c8a4c', '#e8b060', '#8a5a7c')[k % 4]) for k in range(15)]; s = sculpt('v', v, .0050, tris_max=420); out.append(fuse(f'm{i+1}', [g, s], (x, 0, 0)))
    return out
@P('xucxich', elev=30, azim=0)   # xúc xích cát sạch thả lại phía sau
def f():
    out = []
    for i, x in enumerate((-.95, -.62, -.26, .10)):
        c = [(x+dx, .024+dy, dz) for dx, dy, dz in ((-.07, 0, .05), (-.02, .004, .07), (.04, 0, .05), (.06, .006, 0), (.02, .02, -.03), (-.04, .022, -.02), (-.06, .036, .02), (0, .044, .03))]; out.append(sculpt(f'x{i+1}', [(tube(c, .021), lambda P_, n: mix(mix('#c89a60', '#f0d4a0', ss(n[:, 1], -.4, .8)), '#a87c4c', ss(nz3(P_, 120, 2), .3, .6)*.6))], .0056, tris_max=460, pivot=(x, 0, 0)))
    return out
@P('chai', elev=8, azim=-20)   # chai nhựa rỗng, nằm nghiêng
def f(): return [sculpt('chai', [(lathe([(0, 0), (.050, .004), (.056, .03), (.050, .09), (.056, .15), (.052, .20), (.022, .25), (.021, .27), (0, .27)]), lambda P_, n: mix(mix('#58b4e4', '#d8f6ff', ss(n[:, 2]+n[:, 0]*.4, -.3, .9)), '#fffaf0', ss(-np.abs(P_[:, 1]-.12), -.030, -.024)*.9)), (cyl((0, .262, 0), (0, .30, 0), .027, .027), '#e8503c')], .0056, tris_max=800)]
@P('coc', elev=16, azim=-20)
def f(): return [sculpt('coc', [(lathe([(0, 0), (.046, 0), (.066, .15), (.070, .158), (.060, .152), (.042, .016), (0, .014)]), lambda P_, n: mix('#fff4e4', '#ff8a5c', ss(-np.abs(P_[:, 1]-.085), -.034, -.026))), (cap((.02, .02, 0), (.055, .245, 0), .0075), '#38a878')], .0052, tris_max=800)]
@P('tui', elev=12, azim=-20)   # túi ni lông nhàu
def f():
    def c(P_, n): return mix(mix('#b8d0e8', '#ffffff', ss(n[:, 1]*.6+n[:, 2]*.5, -.4, .8)), '#3c8cd8', ss(np.sin(P_[:, 0]*92+.6), .55, .75)*ss(-P_[:, 1], -.150, -.142)*.85)
    return [sculpt('tui', [([box((0, .085, 0), .095, .072, .034, .030, (0, 0, 3)), ell((.02, .06, .02), .075, .05, .04), tube([(-.086, .14, 0), (-.080, .200, .004), (-.050, .206, .006), (-.040, .14, 0)], .0115), tube([(.040, .14, 0), (.046, .196, -.004), (.078, .204, -.006), (.088, .14, 0)], .0115)], c)], .0058, tris_max=1000)]
OC = json.load(open('/home/user/book/ch28/src/_raw/oc.json'))
def tuacon(L):   # sáu tua nhỏ mỗi ổ
    r = random.Random(1); pr = []
    for p, n in L:
        p, n = np.array(p), np.array(n); u = np.cross(n, [0, 1., .2]); u /= np.linalg.norm(u); v = np.cross(n, u)
        for i in range(6): a = 2*math.pi*(i+.5*r.random())/6; d = u*math.cos(a)+v*math.sin(a); pr.append((p+n*.03+d*.012, p+n*.115+d*.105))
    return pr
def dan(L):
    pr = tuacon(L)
    V, F, C = [], [], []
    for a, b in pr:
        a, b = np.array(a), np.array(b); d = b-a; d /= np.linalg.norm(d); u = np.cross(d, [.3, 1, .2]); u /= np.linalg.norm(u); v = np.cross(d, u); k = len(V)
        for c_, w, t in ((a, .021, 0), (b-d*.016, .018, .75), (b, .004, 1)):
            for i in range(3): g = 2*math.pi*i/3; V.append(c_+(u*math.cos(g)+v*math.sin(g))*w); C.append(t)
        F += [(k+j*3+i, k+j*3+(i+1) % 3, k+j*3+3+(i+1) % 3, k+j*3+3+i) for j in range(2) for i in range(3)]
    V = np.array(V); C = np.array(C)
    return V, F, C
def luoi(name, L, col, tip, pivot):
    V, F, C = dan(L)
    me = bpy.data.meshes.new(name); me.from_pydata([B(tuple(v)) for v in V], [], F); me.update(); ob = link(bpy.data.objects.new(name, me))
    K0, K1 = hexrgb(col), hexrgb(tip); c = np.clip(K0[None]*(1-C[:, None])+K1[None]*C[:, None], 0, 1); ca = me.color_attributes.new('Col', 'BYTE_COLOR', 'POINT'); ca.data.foreach_set('color_srgb', np.concatenate([c, np.ones((len(c), 1))], 1).ravel())
    me.color_attributes.active_color = ca; me.color_attributes.render_color_index = 0; vmat(ob, name); set_pivot(ob, pivot); return ob
P_A = [o for o in OC if o[0][0] < 0]; P_B = [o for o in OC if o[0][0] > 0]
@P('danA', elev=10, azim=0)
def f(): return [luoi('dan', P_A, '#f07ab8', '#fff2b0', (-3.35, .3, -3.0))]
@P('danB', elev=10, azim=0)
def f(): return [luoi('dan', P_B, '#3cb4d0', '#fff8d8', (3.35, .3, -3.0))]
P.run()
