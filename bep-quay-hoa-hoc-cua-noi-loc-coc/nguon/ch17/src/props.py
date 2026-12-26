import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
import claylib
P = Props('/home/user/book/ch17/src/_raw/props')
W1, W2 = wood('#e8bc84', '#b8855a'), wood('#c8925c', '#94643f', axis=1)
KEM, NUOC, SUA, INKC = '#fffaf0', '#d4f0fa', '#fdfdfa', '#3a3450'
XANH, CAM, VANG = '#3c80a6', '#f0894c', '#ffcf4c'
def child(p, c): bpy.context.view_layer.update(); c.parent = p; c.matrix_parent_inverse = p.matrix_world.inverted(); return c
def raw(name, parts, pivot=None, res=.5, ang=38, jit=.012):   # khối cạnh nét, không remesh
    out = []
    for prims, col in parts:
        claylib.RES = res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        claylib.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new('r'); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new('r', me))
        paint(ob, colfn(col), ao=0, jitter=jit); shade_smooth(ob); me.set_sharp_from_angle(angle=math.radians(ang)); vmat(ob, 'r'); out.append(ob)
    return fuse(name, out, pivot)
def bi(c, r, col, us=9, vs=6, k=(1, 1, 1)):
    def f(u, v): t = v*math.pi; a = u*2*math.pi; return np.stack([c[0]+r*k[0]*np.sin(t)*np.cos(a), c[1]-r*k[1]*np.cos(t), c[2]+r*k[2]*np.sin(t)*np.sin(a)], 1)
    return grid('b', f, us, vs, col, flip=True, jitter=0)
def lat(name, segs, us=26, c=(0, 0, 0), kz=1.0):
    out = []
    for pts, col in segs:
        q = np.array(pts, float); n = len(q)
        def f(u, v, q=q, n=n): t = v*(n-1); r = np.interp(t, range(n), q[:, 0]); y = np.interp(t, range(n), q[:, 1]); a = u*2*math.pi; return np.stack([c[0]+r*np.cos(a), c[1]+y, c[2]+r*kz*np.sin(a)], 1)
        out.append(grid('s', f, us, n, col, flip=True, jitter=0))
    return fuse(name, out)
def flake(c, r, w, z): return [cap((c[0]-r*math.cos(a), c[1]-r*math.sin(a), z), (c[0]+r*math.cos(a), c[1]+r*math.sin(a), z), w) for a in (math.pi/6, math.pi/2, math.pi*5/6)]
# ── tủ lạnh mở được: thân, lòng tủ, cánh cửa bản lề bên trái, kệ kính, ngăn đông
TX, TH = '#64b4d4', .815
def chainuoc(c=(0, 0, 0), s=1.0):
    return [lat('v', [([(0, .002), (.038*s, .002), (.044*s, .02*s), (.044*s, .15*s), (.02*s, .195*s), (.018*s, .215*s)], '#9adcf4')], 18, c), lat('n', [([(.0445*s, .06*s), (.0455*s, .062*s), (.0455*s, .115*s), (.0445*s, .117*s)], KEM)], 18, c), lat('m', [([(.024*s, .208*s), (.024*s, .24*s), (0, .243*s)], CAM)], 14, c)]
@P('tulanh', elev=8, azim=20)
def f():
    vo = [(box((s*.40, TH, 0), .03, .745, .30, .022), TX) for s in (-1, 1)]+[(box((0, TH, -.275), .43, .745, .025, .02), TX), (box((0, 1.53, 0), .43, .03, .30, .022), TX), (box((0, .10, 0), .43, .03, .30, .022), TX), ([cyl((a*.33, 0, b*.2), (a*.33, .08, b*.2), .035, .045) for a in (-1, 1) for b in (-1, 1)], '#5c6c88')]
    than = raw('than', vo)
    L = '#f2fbff'; long_ = raw('long', [(box((0, .815, -.246), .368, .685, .004, 0), lambda P_, n: mix('#cfeaf6', '#ffffff', ss(P_[:, 1], .2, 1.3))), ([box((s*.3665, .815, -.02), .003, .685, .228, 0) for s in (-1, 1)], '#e2f3fa'), (box((0, .133, -.02), .365, .003, .228, 0), '#d4ecf6'), (box((0, 1.497, -.02), .365, .003, .228, 0), '#d4ecf6'),
        ([box((0, y, -.05), .362, .009, .19, 0) for y in (.47, .83)], '#a4d8ee'), ([box((0, y, .142), .362, .014, .008, .004) for y in (.47, .83)], '#ffffff'),
        (box((0, 1.345, -.05), .362, .145, .19, .01), '#e6f5fb'), (box((0, 1.345, .146), .34, .125, .008, .006), '#bfe6f6'), (flake((0, 1.36), .075, .010, .158), '#ffffff'), (box((0, 1.245, .162), .09, .010, .010, .004), XANH), (box((0, 1.185, .06), .16, .010, .03, .004), '#fff0b4')])
    cua = raw('cua', [(box((0, TH, .347), .43, .745, .036, .03), TX), (box((0, TH, .304), .405, .72, .010, 0), '#e4f4fa'), (box((0, 1.17, .386), .37, .008, .004, 0), '#4a94b4'), ([cap((.335, .82, .418), (.335, 1.08, .418), .017), cap((.335, .84, .38), (.335, .84, .42), .012), cap((.335, 1.06, .38), (.335, 1.06, .42), .012)], '#fff0c0'),
        ([box((x, y, .390), .052, .040, .006, .004, (0, 0, a)) for x, y, a in ((-.2, .98, 7), (-.06, 1.03, -6))], KEM), (star_(-.19, .985, .4), CAM), (box((-.05, 1.03, .398), .028, .022, .003, 0, (0, 0, -6)), '#8fd078'), (flake((0, 1.34), .062, .009, .388), '#eaf8ff'),
        ([box((0, y, .235), .33, .010, .06, 0) for y in (.40, .80, 1.15)]+[box((0, y+.05, .180), .33, .05, .006, 0) for y in (.40, .80, 1.15)]+[box((s*.325, y+.05, .235), .006, .05, .055, 0) for y in (.40, .80, 1.15) for s in (-1, 1)], '#bfe4f2')], pivot=(-.43, 0, .31))
    lo = fuse('lo', [lat('a', [([(.034, 0), (.036, .02), (.036, .11), (.016, .15), (.016, .17), (0, .172)], c)], 14, (x, .811, .238)) for x, c in ((-.2, '#e8604c'), (-.1, '#f2b43c'))]+[lat('a', [([(.04, 0), (.042, .01), (.042, .08), (0, .082)], '#ffe08a'), ([(.044, .08), (.044, .10), (0, .101)], CAM)], 14, (.14, 1.161, .238))]); child(cua, lo)
    ch = fuse('chai', chainuoc((.03, .411, .236), 1.15)); child(cua, ch)
    do = fuse('do', [lat('t', [([(.05, 0), (.10, .05), (.105, .055), (0, .05)], '#f2c04c')], 20, (.22, .48, -.05))]+[bi((.22+x, .48+y, -.05+z), .042, c, 10, 7) for x, y, z, c in ((-.045, .07, .03, '#f0604c'), (.045, .07, .025, '#8ccc54'), (0, .07, -.04, '#f0604c'), (0, .125, .0, '#ffb43c'))]+[raw('h', [(box((.21, .885, -.05), .10, .042, .085, .012), '#d8f0f8'), (box((.21, .935, -.05), .108, .012, .093, .008), '#6cbc7c')])])
    return [than, long_, cua, lo, ch, do]
def star_(x, y, z): return extr([((.026 if k % 2 == 0 else .012)*math.sin(k*math.pi/5), (.026 if k % 2 == 0 else .012)*math.cos(k*math.pi/5)) for k in range(10)], .006, (x, y, z))
# ── hũ sữa có nắp, thấy sữa bên trong: sữa mịn và sữa đã vón là hai chặng riêng
R, H = .085, .20
@P('husua', elev=10, azim=0)
def f():
    q = R*.92
    vo = lat('glass_vo', [([(0, .002), (R*.92, .002), (R, .016), (R, H-.03), (R*.86, H-.008), (R*.86, H)], '#d4f0fa')], 24); vien = lat('vien', [([(R*1.01, .118), (R*1.02, .121), (R*1.02, .132), (R*1.01, .135)], '#5aa4c8')], 24)
    nap = raw('nap', [(lathe([(0, H-.012), (R*.95, H-.012), (R*.98, H+.022), (R*.9, H+.030), (0, H+.032)], n=24), '#ffb84c'), (cyl((0, H+.03, 0), (0, H+.05, 0), .022, .018), '#fff0c8')], res=.7)
    sua = lat('sua', [([(0, .008), (q*.9, .008), (q, .02), (q, .150)], SUA), ([(q, .150), (0, .152)], '#ffffff')], 24)
    r = random.Random(4); k_ = [bi((q*.70*math.cos(a), .088+.022*(k % 3)+.006*r.random(), q*.70*math.sin(a)), .017+.005*r.random(), '#fffdf4' if k % 2 else '#f6efd4', 8, 5) for k, a in enumerate(np.linspace(0, 2*math.pi, 15)[:-1])]+[bi((.028*math.cos(a), .142, .028*math.sin(a)), .024, '#fffdf4', 8, 5) for a in (0, 2, 4)]+[bi((q*.78*math.cos(a), .040+.014*(k % 2), q*.78*math.sin(a)), .013, '#f6efd4', 7, 4) for k, a in enumerate(np.linspace(.2, 6.4, 8)[:-1])]
    return [vo, vien, nap, sua, fuse('von', [lat('w', [([(0, .008), (q*.9, .008), (q*.96, .02), (q*.96, .112)], '#dfd68e'), ([(q*.96, .112), (0, .114)], '#ece4a8')], 24)]+k_)]
@P('nhietke', elev=4, azim=0)
def f():   # nhiệt kế đứng: cột đỏ co giãn từ bầu
    b = raw('bang', [(box((0, .31, 0), .075, .26, .014, .012), KEM), (box((0, .31, -.004), .085, .27, .012, .012), '#5a9cb8'), (box((0, .018, 0), .09, .018, .06, .010), '#5a9cb8'), (cap((0, .11, .016), (0, .51, .016), .016), '#dce8ee'), ([box((.040, .16+.045*k, .015), .018 if k % 2 == 0 else .011, .0035, .002, 0) for k in range(8)], '#6a7490'),
        ([ell((-.046, .47, .015), .020, .020, .004)]+[cap((-.046+.024*math.cos(a), .47+.024*math.sin(a), .015), (-.046+.031*math.cos(a), .47+.031*math.sin(a), .015), .003) for a in np.linspace(0, 6.28, 9)[:-1]], '#f8a030'), (flake((-.046, .185), .024, .0038, .015), '#3c94c8')], res=.4)
    bau = raw('bau', [(ball((0, .10, .022), .030), '#ea4c44')], res=.5); cot = raw('cot', [(cap((0, .115, .024), (0, .48, .024), .0115), '#ea4c44')], (0, .115, .024), res=.4); return [b, bau, cot]
# ── vòng ngày đêm có đồng hồ ở giữa
def mat_dong_ho(name, c, r, z, bands=None):
    f = [(cyl((c[0], c[1], z-.012), (c[0], c[1], z), r, r), '#5a9cb8'), (cyl((c[0], c[1], z), (c[0], c[1], z+.004), r*.90, r*.90), KEM)]
    f += [([box((c[0]+r*.76*math.sin(a), c[1]+r*.76*math.cos(a), z+.006), r*.022, r*(.085 if k % 3 == 0 else .05), .002, 0, (0, 0, -math.degrees(a))) for k, a in enumerate(np.linspace(0, 2*math.pi, 13)[:-1])], '#5a6484')]
    return f
@P('dongho', elev=4, azim=0)
def f():
    c = (0, .50, 0); chan = raw('chan', [(cap((0, .02, -.03), (0, .46, -.03), .022), '#a8784c'), (cyl((0, 0, -.03), (0, .03, -.03), .12, .10), '#c8925c')]+mat_dong_ho('m', c, .135, .02), res=.7)
    def sky(P_, n): a = P_[:, 1]-c[1]; return np.where((a > 0)[:, None], hexrgb('#8fd8f6'), hexrgb('#44589c'))
    ks = sorted(set(np.linspace(0, 1, 40, endpoint=False).round(4)) | {.5}); rr = lambda u, v: np.stack([(.13+.125*v)*np.cos(u*2*math.pi), c[1]+(.13+.125*v)*np.sin(u*2*math.pi), 0*u-.002], 1)
    top = grid('s', lambda u, v: rr(u*.5, v), 22, 2, '#8fd8f6', wrap=False, jitter=0); bot = grid('s', lambda u, v: rr(.5+u*.5, v), 22, 2, '#44589c', wrap=False, jitter=0)
    vong = fuse('vong', [top, bot, raw('r', [(ring((0, c[1], -.004), .258, .013, axis='z', n=30), '#f0c45c'), (cyl((0, c[1], -.016), (0, c[1], -.006), .255, .255), '#5a86ba'), ([ell((0, c[1]+.193, .004), .036, .036, .008)]+[cap((.046*math.cos(a), c[1]+.193+.046*math.sin(a), .004), (.058*math.cos(a), c[1]+.193+.058*math.sin(a), .004), .005) for a in np.linspace(0, 6.28, 9)[:-1]], '#ffb830'), (extr([(.034*math.cos(a), .034*math.sin(a)) for a in np.linspace(.9, 5.4, 14)]+[(.012+.026*math.cos(a), .026*math.sin(a)) for a in np.linspace(5.1, 1.2, 12)], .010, (0, c[1]-.193, .004)), '#ffeeb0'), ([ell((s*.09, c[1]-.165-.03*abs(s), .003), .007, .007, .004) for s in (-1, 1)], '#fff6d0')])], (0, c[1], 0))
    kim = raw('kim', [(cap((0, c[1]-.02, .032), (0, c[1]+.095, .032), .006), '#e8584c'), (ell((0, c[1], .034), .014, .014, .008), '#e8584c')], c, res=.4); return [chan, vong, kim]
# ── c · hai làn thi: bậc thềm tám hàng, mỗi hàng chứa tám vi khuẩn
WD, N8, RISE, DEP, Y0, Z0 = 2.06, 8, .118, .158, .24, .632
def bac(name, c0, c1, o=0.0):
    z1 = Z0-N8*DEP; ps = [(box((0, (Y0+RISE*k+o)/2, (Z0-DEP*k+o+z1)/2 if o == 0 else Z0-DEP*k-DEP/2+o/2), WD/2+o, (Y0+RISE*k+o)/2, (Z0-DEP*k-z1)/2 if o == 0 else DEP/2+o/2, 0), c0 if k % 2 == 0 else c1) for k in range(N8)]
    return raw(name, ps, (-WD/2-.004, 0, 0) if o else None, jit=.02)
def lan(c0, c1, rail, over):
    top = Y0+RISE*(N8-1); zb = Z0-N8*DEP; b = bac('buc', c0, c1); r = []
    for s in (-1, 1): r += [cap((s*(WD/2+.05), .0, Z0), (s*(WD/2+.05), Y0+.30, Z0), .030), cap((s*(WD/2+.05), 0, zb), (s*(WD/2+.05), top+.30, zb), .030), cap((s*(WD/2+.05), Y0+.27, Z0), (s*(WD/2+.05), top+.27, zb), .022)]
    q = [(r, rail), ([ball((s*(WD/2+.05), y, z), .046) for s in (-1, 1) for y, z in ((Y0+.33, Z0), (top+.33, zb))], VANG)]
    ck = [([box((-WD/2+WD/16*(k+.5), top+.003, zb+DEP*(.25+.5*j)), WD/32, .003, DEP/4, 0) for k in range(16) for j in range(2) if (k+j) % 2 == a], c) for a, c in ((0, KEM), (1, '#4a5478'))]
    out = [b, raw('rao', q+ck, res=.42)]
    if over: out.append(bac('xanh', over[0], over[1], .004))
    return out
@P('duongam', elev=24, azim=0)
def f(): return lan('#ffb66c', '#ffa04e', '#fff4e0', ('#84cdee', '#64b8e2'))
@P('duonglanh', elev=24, azim=0)
def f(): return lan('#84cdee', '#64b8e2', '#fff4e0', None)
def cho(row, col): return ((col-3.5)*.242, Y0+RISE*row+.070, Z0-DEP*(row+.5)+.012)
def vk(c, col, mat=True):   # vi khuẩn: viên tròn có mắt (ít nét vì có tới sáu mươi tư bạn)
    x, y, z = c; o = [bi(c, .078, lambda P_, n: mix(col, mix(col, '#ffffff', np.array([.5]))[0], ss(n[:, 1]*.7+n[:, 2]*.2, .1, 1.)), 8, 5, (1.12, .96, .86))]
    if mat: o += [bi((x+s*.031, y+.016, z+.054), .0255, '#ffffff', 6, 3, (1, 1.12, .7)) for s in (-1, 1)]+[bi((x+s*.029, y+.013, z+.069), .0135, INKC, 5, 3, (1, 1.2, .5)) for s in (-1, 1)]+[qd([(x-.014, y-.026), (x, y-.034), (x+.014, y-.026)], .004, z+.069, '#7a4a54')]
    return o
def qd(pts, w, z, col):   # nét cong mỏng
    V_ = np.array([(px, py+e*w, z) for e in (-1, 1) for px, py in pts]); n = len(pts); return grid('q', lambda u, v: np.stack([np.interp(u, np.linspace(0, 1, n), [p[0] for p in pts]), np.interp(u, np.linspace(0, 1, n), [p[1] for p in pts])+(v*2-1)*w, 0*u+z], 1), n, 2, col, wrap=False, flip=False, jitter=0)
def mi(c, khan):   # mí mắt nhắm và khăn quàng
    x, y, z = c; o = []
    for s in (-1, 1): o += [bi((x+s*.031, y+.016, z+.0585), .0305, '#bdea7c', 6, 4, (1.05, 1.1, .75)), qd([(x+s*.031-.019, y+.018), (x+s*.031, y+.004), (x+s*.031+.019, y+.018)], .0045, z+.0835, INKC)]
    return o+[lat('k', [([(.082, -.046), (.092, -.028), (.082, -.012)], khan)], 7, c, .88)]
GR = [[(0, 3)], [(0, 4)], [(0, 2), (0, 5)], [(0, 1), (0, 6), (0, 0), (0, 7)], [(1, k) for k in range(8)], [(j, k) for j in (2, 3) for k in range(8)], [(j, k) for j in (4, 5, 6, 7) for k in range(8)]]
PV = [cho(0, 3), cho(0, 3), cho(0, 3.5), cho(0, 3.5), cho(0, 3.5), cho(.5, 3.5), cho(1.5, 3.5)]
@P('dan', elev=24, azim=0)
def f():
    C_ = ('#8fd25a', '#a8dc58', '#72c878', '#8fd25a', '#b4e060', '#72c878', '#9ad85c'); return [fuse(f'g{i}', sum([vk(cho(*q), C_[i]) for q in g], []), PV[i]) for i, g in enumerate(GR)]+[fuse('mi', sum([mi(cho(j, k), ('#f27a8a', '#5a86d0', '#f8c04c')[(j+k) % 3]) for j in range(8) for k in range(8)], []))]
def zz(x, y, z, s): return [cap((x-s, y+s, z), (x+s, y+s, z), s*.22), cap((x+s, y+s, z), (x-s, y-s, z), s*.22), cap((x-s, y-s, z), (x+s, y-s, z), s*.22)]
@P('ngu', elev=24, azim=0)
def f():
    a, b = cho(0, 3), cho(0, 4); return [fuse('b1', vk(a, '#8fd25a')+mi(a, '#f27a8a'), a), fuse('b2', vk(b, '#a8dc58')+mi(b, '#f8c04c'), a), raw('zz', [(zz(a[0]-.10, a[1]+.14, a[2]+.02, .026)+zz(a[0]-.19, a[1]+.24, a[2], .036), '#ffffff')], (a[0], a[1], a[2]), res=.4)]
DG = {'1': [[(-.3, .55), (.05, 1), (.05, -1)]], '2': [[(-.5, .6), (-.3, .95), (.2, 1), (.5, .6), (.4, .15), (-.5, -1), (.55, -1)]], '3': [[(-.5, .8), (0, 1), (.45, .7), (.35, .2), (-.05, .05), (.45, -.2), (.5, -.7), (0, -1), (-.5, -.8)]], '4': [[(.25, -1), (.25, 1), (-.55, -.35), (.6, -.35)]],
      '6': [[(.4, .85), (0, 1), (-.4, .5), (-.5, -.4), (-.2, -.95), (.25, -.95), (.5, -.5), (.25, -.05), (-.2, -.05), (-.48, -.4)]], '8': [[(0, .05), (.4, .4), (.3, .85), (0, 1), (-.3, .85), (-.4, .4), (0, .05), (.5, -.4), (.35, -.85), (0, -1), (-.35, -.85), (-.5, -.4), (0, .05)]]}
@P('bangso', elev=2, azim=0)
def f():   # bảng đếm: mỗi con số là một mảnh
    o = [raw('bang', [(box((0, .30, 0), .40, .205, .022, .02), '#2f6488'), (box((0, .30, -.006), .43, .235, .020, .02), VANG), ([cap((s*.30, -1.06, -.02), (s*.30, .15, -.02), .026) for s in (-1, 1)], KEM)])]
    for n in (1, 2, 4, 8, 16, 32, 64):
        t = str(n); w = .24; p = []
        for i, ch in enumerate(t):
            x0 = (i-(len(t)-1)/2)*w
            for ln in DG[ch]: q = [(x0+a*.125, .30+b*.125, .036) for a, b in ln]; p += [cap(q[k], q[k+1], .021) for k in range(len(q)-1)]
        o.append(raw(f'n{n}', [(p, '#fff2b8')], (0, .30, .036), res=.34))
    return o
@P('chuong', elev=4, azim=0)
def f():   # đồng hồ hai mươi phút có chuông
    c = (0, .62, 0); r = .27; z = .03
    ph = [grid('p', lambda u, v, k=k: np.stack([c[0]+r*.62*v*np.sin((k+u)*2*math.pi/3), c[1]+r*.62*v*np.cos((k+u)*2*math.pi/3), 0*u+z+.008], 1), 12, 2, col, wrap=False, flip=True, jitter=0) for k, col in enumerate(('#ffd98c', '#bfe6f4', '#ffc4b4'))]
    ch = fuse('chan', [raw('r', [(cap((0, .02, -.03), (0, .5, -.03), .036), '#fff4e0'), (cyl((0, 0, -.03), (0, .05, -.03), .20, .17), '#5a9cb8'), (cyl((0, .05, -.03), (0, .08, -.03), .14, .12), VANG)]+mat_dong_ho('m', c, r, z), res=.7)]+ph)
    kim = raw('kim', [(cap((0, c[1]-.03, z+.022), (0, c[1]+.185, z+.022), .012), '#e8584c'), (ell((0, c[1], z+.024), .028, .028, .012), '#e8584c')], c, res=.45)
    bell = raw('chuong', [(lathe([(.115, 0), (.105, .02), (.082, .10), (.040, .145), (0, .15)], (0, .905, 0), n=20), lambda P_, n: mix('#d8943c', '#ffe49a', ss(n[:, 1]*.5+n[:, 2]*.6-n[:, 0]*.3, -.2, .95))), (ball((0, .90, 0), .030), '#8a5c44'), (ball((0, 1.065, 0), .022), '#e8584c')], (0, 1.05, 0), res=.6); return [ch, kim, bell]
# ── cảnh 4 · món cất tủ
@P('hopcanh', elev=22)
def f(): return fuse('hop', [lat('a', [([(0, .002), (.075, .002), (.092, .02), (.098, .10)], '#ffb27a')], 24), raw('n', [(lathe([(0, .10), (.105, .10), (.107, .118), (.085, .132), (0, .136)], n=24), '#5ab07c'), (cyl((0, .134, 0), (0, .156, 0), .024, .028), KEM), ([box((s*.108, .105, 0), .012, .022, .030, .004) for s in (-1, 1)], '#3c8c64')], res=.7), lat('c', [([(.0895, .032), (.094, .034), (.0965, .062), (.0945, .064)], KEM)], 24)])
@P('hopthit', elev=22)
def f(): return raw('hop', [(box((0, .055, 0), .135, .055, .095, .014), '#f0a4a0'), (box((0, .118, 0), .145, .014, .105, .010), '#d8584c'), (box((0, .058, .097), .062, .032, .003, .003), KEM), ([ell((0, .058, .101), .034, .018, .003), ell((.040, .070, .101), .010, .010, .003), ell((.040, .046, .101), .010, .010, .003)], '#e8786c'), ([box((s*.146, .10, 0), .008, .026, .035, .004) for s in (-1, 1)], '#a83c3c')])
@P('chainuoc')
def f(): return fuse('chai', chainuoc((0, 0, 0), 1.15))
@P('khaysua', elev=26)
def f():
    o = [raw('k', [(lathe([(0, 0), (.21, 0), (.225, .022), (.21, .022), (.20, .012), (0, .012)], n=28), '#5a9cb8')], res=.8)]
    for x, z, c in ((-.11, .03, CAM), (.11, .03, '#6cbc7c'), (0, -.10, VANG), (0, .125, '#f29eb6')): o += [lat('c', [([(.036, .013), (.048, .10)], '#fdfdfa'), ([(.0485, .10), (.050, .118), (.042, .118), (.040, .104), (0, .104)], '#ffffff'), ([(.0425, .05), (.0455, .052), (.047, .068), (.0445, .07)], c)], 16, (x, 0, z))]
    return fuse('khay', o)
@P('banhcun', elev=26)
def f():
    def x(c, ry): d = (math.cos(math.radians(ry))*.045, 0, -math.sin(math.radians(ry))*.045); return [cap((c[0]-d[0], c[1], c[2]-d[2]), (c[0]+d[0], c[1], c[2]+d[2]), .014)]+[ball((c[0]+e*d[0]+q*d[2]*.35, c[1], c[2]+e*d[2]-q*d[0]*.35), .019) for e in (-1, 1) for q in (-1, 1)]
    return [lat('bat', [([(.115, 0), (.12, .004), (.108, .05)], '#5a9cb8'), ([(.1075, .05), (.100, .066), (.092, .066), (.088, .045), (0, .044)], '#fffaf0')], 24), sculpt('banh', [([x((-.02, .062, .02), 20), x((.02, .074, -.015), -30), x((0, .088, .01), 70)], speck('#e8b878', '#c8925c', 60))], .0042, tris_max=700)]
@P('domdom', elev=2)
def f():
    r = random.Random(8); return fuse('d', [bi((.42*math.cos(a), r.uniform(-.35, .4), .42*math.sin(a)), .017, '#fff2a0', 6, 4) for a in np.linspace(0, 6.28, 8)[:-1]], (0, 0, 0))
@P('warm17', elev=8, azim=0)
def f(): return fuse('w', sum([vk(((i-1.5)*.19, .09+j*.155, -j*.05), ('#8fd25a', '#b4e060', '#72c878')[(i+j) % 3]) for j in range(3) for i in range(4)], []))
@P('cold17', elev=8, azim=0)
def f(): return fuse('c', sum([vk((x, .1, 0), c)+mi((x, .1, 0), k) for x, c, k in ((-.11, '#8fd25a', '#f27a8a'), (.11, '#b4e060', '#5a86d0'))], [])+[raw('z', [(zz(-.02, .27, 0, .030)+zz(.09, .38, 0, .042), '#3c80a6')])])
P.run()
