# đồ vật chương 3: đèn ngủ hạt sáng, thanh trượt đẩy sao, giấy gấp đôi, giấy gấp năm cánh, sao giấy, que miết, đàn phím nhỏ, túi ngủ, gối ôm, chăn bông, túi hạt sáng, hộp bánh, vầng trăng, đôn kê đàn
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
P = Props('/home/user/book/ch03/src/_raw/props')
KEM, SAN, VANG, HONG, LAM, TIM, GO, GODAM = '#fffaf0', '#f0826c', '#ffd45c', '#f29eb6', '#5a86c8', '#8a7ad0', '#e2b886', '#a8785c'
def nhe(name, parts, res=.6, pivot=None, goc=38, jitter=.012):
    obs = []
    for prims, col, *rr in parts:
        claylib.RES = rr[0] if rr else res; bm = bmesh.new()
        for p in flat([prims]): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=0, jitter=jitter); obs.append(ob)
    for ob in obs: vmat(ob, name)
    o = fuse(name, obs) if len(obs) > 1 else obs[0]; o.name = name
    for f in o.data.polygons: f.use_smooth = True
    o.data.set_sharp_from_angle(angle=math.radians(goc))
    if pivot is not None: set_pivot(o, pivot)
    return o
def Y(c, d): return lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, -.6, .7))
def hop(c, hx, hy, hz, rot=(0,0,0)): return box(c, hx, hy, hz, min(hx, hy, hz)*.5, rot)
def luoi(ds, mats):      # khối ghép từ các mặt phẳng: ds = [(đỉnh…)], hệ toạ độ kit
    def mesh(bm):
        for v in ds: bm.faces.new([bm.verts.new(B(p)) for p in v])
    return dict(mesh=mesh)
def phang(name, ds, col, pivot=None):      # mảnh giấy mỏng: giữ đúng chiều từng mặt
    bm = bmesh.new()
    for v in ds: bm.faces.new([bm.verts.new(B(p)) for p in v])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me))
    me.set_sharp_from_angle(angle=math.radians(12)); bpy.context.view_layer.objects.active = ob; [e.select_set(e is ob) for e in bpy.context.view_layer.objects]; m = ob.modifiers.new('e', 'EDGE_SPLIT'); m.split_angle = math.radians(12); bpy.ops.object.modifier_apply(modifier='e')
    paint(ob, col, ao=0, jitter=.006); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
def tam(poly, y0, y1):      # tấm phẳng dày y0..y1 theo đường viền (x,z)
    n = len(poly); return [[(x,y1,z) for x, z in poly], [(x,y0,z) for x, z in poly[::-1]]]+[[(poly[i][0],y0,poly[i][1]), (poly[(i+1)%n][0],y0,poly[(i+1)%n][1]), (poly[(i+1)%n][0],y1,poly[(i+1)%n][1]), (poly[i][0],y1,poly[i][1])] for i in range(n)]
GIAY = lambda P, n: np.where((n[:,1] > .3)[:,None], mix('#ffcf52', '#ffe07a', ss(P[:,0]*3+P[:,2]*2, -.4, .5)), hexrgb('#fff3c4'))

@P('den')
def f():      # đèn ngủ bé xíu: đế hoa, bầu thủy tinh tròn (tâm cao .165), lá che nhỏ; h1..h8 hạt sáng đậu quanh
    than = nhe('than', [(lathe(curve([(0,0),(.074,0),(.082,.012),(.060,.030),(.026,.050),(.022,.085),(.040,.098),(0,.100)],3)), Y('#c4b4f4', '#8a7ad0')), (ring((0,.030,0), .058,.007), VANG, .4), ([ell((.026*math.cos(a),.246+.004,.026*math.sin(a)), .032,.009,.018,(0,-math.degrees(a),0)) for a in (0,2.1,4.2)], Y('#a8d878','#5ca860'), .4), (cap((0,.236,0),(.004,.272,0), .006,.004), '#5ca860', .4)], .7)
    bong = nhe('bong', [(ell((0,.165,0), .076,.076,.076), lambda P, n: mix('#ffdc8c', '#fff6d0', ss(n[:,1]*.5+n[:,2]*.6, -.3, .9)))], .9)
    H = []; r = np.random.default_rng(3)
    for k in range(8):
        a = k*2.399; q = [(.078*math.cos(a+j*.5), .118+.013*k+.012*(j%3), .078*math.sin(a+j*.5)) for j in range(4)]; H.append(nhe(f'h{k+1}', [([ball(tuple(np.array([0,.165,0])+(np.array(p)-[0,.165,0])/np.linalg.norm(np.array(p)-[0,.165,0])*.080), .0085+.002*(j%2)) for j, p in enumerate(q)], VANG)], .28))
    return [than, bong]+H
@P('de')
def f():      # thanh gỗ có rãnh: x = khoảng cách tới tâm đèn. 'truot' con trượt có que đỡ sao, nằm sẵn ở x .66
    ray = nhe('ray', [([hop((.60,.010,q*.052), .42,.010,.013) for q in (-1,1)]+[hop((x,.006,0), .012,.006,.06) for x in (.20,1.0)], Y('#f0d0a0','#c89868')), ([ell((x,.014,.082), .007,.005,.007) for x in np.linspace(.25,.95,8)], VANG, .3), (extr([(.026*math.cos(t),.026*math.sin(t)) for t in np.linspace(1.1,5.2,9)]+[(-.004+.018*math.cos(t),.018*math.sin(t)) for t in np.linspace(5.0,1.3,8)], .012, (.215,.026,.0), (-90,0,0)), HONG, .5)], .6)
    tr = nhe('truot', [(hop((.66,.026,0), .045,.012,.050), Y('#b8a8f0','#8070c8')), (cap((.66,.03,0),(.66,.165,0), .0075,.0065), Y('#f0d0a0','#c89868')), ([ell((.66,.030,s*.056), .016,.013,.010) for s in (-1,1)], VANG, .4), (hop((.66,.168,0), .012,.006,.030), Y('#f0d0a0','#c89868'))], .6, pivot=(.66,0,0))
    return [ray, tr]
@P('giay')
def f():      # tờ giấy vàng: 'tam' nửa trái, 'nua' nửa phải lật qua nếp giữa (trục z), 'nep' vệt nếp phẳng sáng
    h = .185; a = phang('tam', tam([(-.185,h),(0,h),(0,-h),(-.185,-h)], 0, .0025), GIAY)
    b = phang('nua', tam([(0,h),(.185,h),(.185,-h),(0,-h)], 0, .0025), lambda P, n: np.where((n[:,1] > .3)[:,None], GIAY(P, n), hexrgb('#ffcc3e')), pivot=(0,.0032,0)); c = nhe('nep', [(cap((0,.007,-h),(0,.007,h), .0055), '#fffdf0')], .4, pivot=(0,.007,0)); return [a, b, c]
@P('giay5')
def f():      # giấy năm cánh trải phẳng: 'loi' ngũ giác, f1..f5 cánh tam giác gập vào theo trục x của riêng nó. 'dai' vệt keo tròn
    R = .115; ap = R*math.cos(math.pi/5); hw = R*math.sin(math.pi/5); loi = phang('loi', tam([(R*math.sin(math.pi/5+k*2*math.pi/5), R*math.cos(math.pi/5+k*2*math.pi/5)) for k in range(5)], 0, .0025), GIAY); L = [loi]
    for k in range(5):
        o = phang(f'f{k+1}', tam([(-hw*.99,0),(hw*.99,0),(0,.138)], -.0012, .0012), lambda P, n: np.where((n[:,1] > .3)[:,None], GIAY(P, n), hexrgb(('#ffcc3e','#ffc02e')[k % 2]))); a = [math.pi*.8, -math.pi*.8, -math.pi*.4, 0, math.pi*.4][k]
        o.location = Vector(B((ap*math.sin(a), .0014, ap*math.cos(a)))); o.rotation_euler = (0, 0, a); L.append(o)
    return L
def sao_gap(R, r, t, dz=0):      # ngôi sao gấp giấy có gân nổi hai mặt
    O = [((R if i % 2 == 0 else r)*math.cos(math.pi/2+i*math.pi/5), (R if i % 2 == 0 else r)*math.sin(math.pi/2+i*math.pi/5), 0) for i in range(10)]; F = []
    for s in (1, -1):
        for i in range(10): f = [O[i], O[(i+1)%10], (0,0,s*t)]; F.append(f if s > 0 else f[::-1])
    return F
@P('saogiay')
def f():      # sao giấy vàng nở bung, tâm ở giữa sao; mỗi cánh nửa sáng nửa đậm như nếp gấp thật
    def col(P, n): a = np.arctan2(n[:,1], n[:,0]); return mix(mix('#f5b63c', '#ffe78c', ss(np.sin(a)*.5+np.cos(a)*-.6, -.7, .7)), '#fff6c8', ss(.02-np.hypot(P[:,0],P[:,1]), 0, .02)*.6)
    s = phang('sao', sao_gap(.130, .062, .030), col); return [s]
@P('keomiet')
def f(): return nhe('keomiet', [(ell((0,.010,0), .018,.009,.085), Y('#fff4dc','#d8b890')), (ring((0,.010,.045), .017,.004, axis='z'), SAN, .4)], .6)
@P('danru')
def f():      # đàn phím nhỏ: thân gỗ hình đám mây, năm phím màu dài (trầm, bên trái) tới ngắn (cao, bên phải). Gốc giữa đáy, mặt đàn ngửa lên và nghiêng ra trước
    than = sculpt('than', [([ell((-.135,.045,.0), .075,.036,.085), ell((-.05,.050,-.025), .095,.042,.105), ell((.055,.050,-.015), .090,.042,.100), ell((.14,.045,.012), .070,.036,.078), box((0,.045,.03), .15,.034,.075,.03)], lambda P, n: mix('#d89a68', '#f6cc98', ss(n[:,1]*.7+n[:,2]*.4+nz3(P*np.array([1,1,4]),22)*.25, -.5, .9))), (ell((0,.084,.052), .030,.006,.030), '#8a5c4c'), ([cap((-.150,.092,-.062),(.150,.092,-.062), .009)], '#5a86c8')], .0085, tris_max=1500, clay_amp=.0002)
    L = []
    for k, c in enumerate(('#6a7ad8','#5ab0c8','#8cc86c','#ffc84a','#f0826c')):
        x = -.112+.056*k; l = .150-.020*k; L.append(nhe(f'p{k+1}', [(hop((x,.104,-.078+l/2), .021,.0055,l/2), Y(c, c)), (ell((x,.110,-.078+l-.020), .013,.005,.013), KEM, .4)], .6, pivot=(x,.100,-.070)))
    return [than]+L
@P('tuingu')
def f():      # túi ngủ cuộn tròn có quai, hình trăng nhỏ
    def m(P, n): return mix(mix('#4f8fb8', '#8cc4e4', ss(n[:,1]*.6+n[:,2]*.5, -.6, .9)), '#fff2c0', (nz3(P*np.array([1,1.0,1]), 24, 4) > .52)*.0)
    return nhe('tuingu', [(cap((-.13,0,0),(.13,0,0), .085), m, .6), ([ring((s*.075,0,0), .087,.012, axis='x') for s in (-1,1)], SAN, .3), ([ring((s*.205,0,0), r, .007, axis='x', n=16) for s in (-1,1) for r in (.022,.045)], '#fff2dc', .25), (extr(star(.034,.017), .010, (0,.022,.084)), VANG, .5)], .7)
def gau(P, n): return mix('#f6a8c0', '#ffdce6', ss(n[:,1]*.5+n[:,2]*.6, -.6, .9))
@P('goiom')
def f():      # gối ôm phồng, có vầng trăng thêu
    s = sculpt('goiom', [([ell((0,0,0), .150,.100,.060), ell((-.085,.045,0), .070,.058,.046), ell((.085,.045,0), .070,.058,.046), ell((-.085,-.045,0), .070,.058,.046), ell((.085,-.045,0), .070,.058,.046)], gau), (tube([(.030*math.cos(t)-.002,.034*math.sin(t),.061-.35*(.030*math.cos(t))**2*8) for t in np.linspace(.9,5.4,8)], .008), VANG)], .0085, tris_max=900, clay_amp=.0002); return [s]
def bong(cx, cz, rx, rz, h, kx, kz):      # chăn bông: vòm phồng chia múi
    def ham(U, V):
        a = U*2*np.pi; r = np.sqrt(np.clip(V, 0, 1)); x = np.sign(np.cos(a))*np.abs(np.cos(a))**.8*rx*r; z = np.sign(np.sin(a))*np.abs(np.sin(a))**.8*rz*r; g = np.abs(np.sin(x*kx)*np.sin(z*kz))**.4
        return np.stack([cx+x, h*(1-r**3.2)*(.86+.14*g)+.018*g*(1-r**6), cz+z], 1)
    def mau(P, n):
        x, z = P[:,0]-cx, P[:,2]-cz; g = np.abs(np.sin(x*kx)*np.sin(z*kz))**.4; k = (np.floor(x*kx/np.pi)+np.floor(z*kz/np.pi)) % 2; return mix(mix('#7c96dc', '#a8bcf4', g), mix('#f0b0c8', '#ffd8e4', g), k)
    return ham, mau
@P('chan')
def f():      # chăn: 'ngoi' ụ chăn quanh người ngồi, 'nam' chăn đắp người nằm nghiêng (đầu về +x). Gốc ở mặt nệm giữa giường
    a, m = bong(.02, .0, .44, .375, .17, 18, 18); A = grid('ngoi', a, 64, list(np.linspace(0,1,15)), m, jitter=.006)
    b, m2 = bong(-.36, .02, .42, .37, .25, 18, 18); C = grid('nam', b, 64, list(np.linspace(0,1,15)), m2, jitter=.006); return [A, C]
@P('tuihat')
def f():      # túi lụa đựng hạt sáng
    return nhe('tuihat', [([ell((0,.050,0), .060,.052,.050), ell((0,.022,0), .052,.024,.044)], Y('#d0c0fa','#9484d8'), .7), (ring((0,.094,0), .030,.009), VANG, .4), (lathe([(.026,.094),(.048,.124),(.044,.126),(.022,.098)]), '#e4dafc', .5), ([ball((.018*math.cos(a),.118+.006*(k%2),.018*math.sin(a)), .014) for k, a in enumerate((0,1.6,3.1,4.7))]+[ball((0,.130,0),.015)], '#fff0a0', .35)], .6)
@P('banhngu')
def f():      # hộp bánh ngủ ngon của Nếp: khay giấy, bánh hình trăng và sao, nơ
    def tr(x, z, y, a): c = math.radians(a); return [ell((x+.030*math.cos(t+c), y, z+.030*math.sin(t+c)), .013+.006*math.sin((t-.8)/4.6*math.pi), .010, .013+.006*math.sin((t-.8)/4.6*math.pi)) for t in np.linspace(.8,5.4,8)]
    return nhe('banhngu', [(hop((0,.020,0), .115,.020,.080), Y('#a8d8d4','#6cb0b0')), ([hop((0,.046,s*.082), .115,.012,.006) for s in (-1,1)]+[hop((s*.115,.046,0), .006,.012,.082) for s in (-1,1)], '#fffaf0', .5), (tr(-.065,-.02,.056,20)+tr(.062,-.03,.056,200), Y('#ffe0a0','#e0a860'), .42), ([extr(star(.032,.016), .018, (-.02,.056,.030), (-90,0,0)), extr(star(.030,.015), .018, (.055,.056,.036), (-90,14,0)), extr(star(.028,.014), .018, (-.075,.056,.044), (-90,20,0))], Y('#ffd890','#d89850'), .5), ([ell((s*.020,.020,.086), .020,.013,.008,(0,0,s*20)) for s in (-1,1)]+[ball((0,.020,.088), .009)], SAN, .4)], .55)
@P('trang')
def f():      # vầng trăng lớn sau cửa sổ
    def m(P, n): k = sum(ss(r-np.hypot(P[:,0]-x, P[:,1]-y), 0, .02) for x, y, r in ((-.12,.14,.09),(.14,.05,.07),(-.02,-.16,.10),(.17,-.18,.045),(-.24,-.06,.05))); return mix('#fff6d4', '#ecdcb4', np.clip(k, 0, 1)*.8)
    return nhe('trang', [(cyl((0,0,-.02),(0,0,.0), .42, n=48), m, 1.0), (ell((0,0,0), .418,.418,.05), m, 1.4)], 1)
@P('donke')
def f():      # đôn bông kê đàn. Mặt trên cao .24
    return nhe('donke', [(lathe(curve([(0,0),(.19,.0),(.225,.05),(.228,.16),(.20,.222),(0,.240)],4)), lambda P, n: mix('#6fa8c8', '#b4dcf0', ss(np.sin(np.arctan2(P[:,2],P[:,0])*8), -.6, .8)), .7), (ring((0,.115,0), .232,.010, n=28), KEM, .4), (ell((0,.240,0), .024,.010,.024), VANG, .4)], .7)
P.run()
