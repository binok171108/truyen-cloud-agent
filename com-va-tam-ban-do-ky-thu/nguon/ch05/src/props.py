# Đồ của chương 5: chong chóng của Tí, chong chóng con, gà gió, dây phơi, dây lịch, tờ lịch bay, luồng gió, cờ trường, thang thấp, sào tre, rổ, trống trường, ví tiền, nước mắt, chổi của cô
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch05/src/_raw/props')
KEM, CAM, VANG, LAM, NGOC, HONG = '#fffaf0', '#f0826c', '#ffc84a', '#4a88a6', '#458a88', '#f29eb6'
BONG = lambda a, b: (lambda P_, n: mix(a, b, ss(n[:,1]*.8+n[:,2]*.25, -.2, .95)))
def nhe(name, parts, res=.5, pivot=None, ao=.0, jit=.02):      # khối nặn nhẹ: giữ nguyên lưới của từng khối
    import claylib as C
    obs = []
    for prims, col, *r_ in parts:      # phần tử thứ ba: độ mịn riêng
        C.RES = r_[0] if r_ else res; bm = bmesh.new()
        for p in flat(prims): p['mesh'](bm)
        C.RES = 1.0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); paint(ob, col, ao=ao, jitter=jit)
        for f in me.polygons: f.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(40)); vmat(ob, name); obs.append(ob)
    return fuse(name, obs, pivot)
def hai(name, f, nu, nv, col, d=.003):      # tấm mỏng hai mặt
    a = grid(name, f, nu, nv, col, wrap=False); b = grid(name, lambda u, v: f(u, v)-np.array([0,0,d]), nu, nv, col, wrap=False, flip=True); return [a, b]
# ───────── chong chóng giấy bốn cánh: gốc ở chỗ cầm, mặt quay về +z
def canh(name, c, R, y, z, mau, diem=True):
    o = []; n = len(mau)
    for k in range(n):
        a0 = 2*math.pi*k/n+.25; w = 2*math.pi/n*.92
        def f(u, v, a0=a0): r = R*v*(1-.30*u**1.5); a = a0+u*w; return np.stack([c+r*np.cos(a), y+r*np.sin(a), z+.010+R*.34*np.sin(np.pi*np.minimum(1, u*1.08))*v**.8*(1-.35*v)], 1)
        m0, m1 = mau[k]; o += hai(name, f, 9, 6, (lambda P_, n_, m0=m0, m1=m1: mix(m0, m1, ss(np.hypot(P_[:,0]-c, P_[:,1]-y), R*.55, R*.98))), d=.004)
        if diem: a = a0+w*.42; o.append(nhe(name, [([ell((c+R*q*math.cos(a), y+R*q*math.sin(a), z+.018+R*.34*q**.8*(1-.35*q)), R*s, R*s, .006) for q, s in ((.46,.060),(.72,.075))], KEM)], res=.4))
    o.append(nhe(name, [([cyl((c, y, z-.012), (c, y, z+.045+R*.12), R*.060, n=18)], '#e8604c'), ([ell((c, y, z+.050+R*.14), R*.15, R*.15, R*.09)], VANG)], res=.7)); return fuse(name, o, pivot=(c, y, z))
@P('chongchong', size=420)
def f():
    que = nhe('que', [([cap((0, -.16, 0), (0, .44, 0), .014)], lambda P_, n: mix('#fff2dc', '#f0826c', (np.sin(P_[:,1]*62+P_[:,0]*90) > .2)*.9)), ([ell((0, -.165, 0), .020, .020, .020)], VANG), ([ell((0, .40, .004), .024, .024, .020)], '#e8604c')], res=.7)
    return [que, canh('canh', 0, .215, .40, .020, [('#f0604c', '#ff9a80'), ('#ffc030', '#ffe48c'), ('#3c9cc4', '#a0daf0'), ('#f07aa0', '#ffc4d4')])]
@P('cccon', size=420)
def f():      # ba chong chóng con cắm bồn hoa: nút c1, c2, c3
    o = [nhe('que', [([cap((x, 0, 0), (x+dx, h, 0), .010)], KEM) for x, dx, h in ((-.20, -.02, .42), (.02, 0, .60), (.22, .03, .46))], res=.5)]
    for i, (x, h, m) in enumerate(((-.22, .42, (('#f0826c', '#ffc4b0'), ('#fff4dc', '#fffaf0'))), (.02, .60, (('#4a9cc0', '#a8dcf0'), ('#ffd85a', '#fff0b0'))), (.25, .46, (('#f07aa0', '#ffc8d8'), ('#fff4dc', '#fffaf0'))))): o.append(canh(f'c{i+1}', x, .125, h, .012, [*m, *m], diem=False))
    return o
# ───────── gà gió trên nóc tháp: gốc ở chân cột, nút ga quay quanh y
@P('gagio')
def f():
    cot = nhe('cot', [([cap((0, 0, 0), (0, .36, 0), .016)], '#5c6d86'), ([cap((-.17, .14, 0), (.17, .14, 0), .009), cap((0, .14, -.17), (0, .14, .17), .009)], '#5c6d86'), ([ball((s*.18, .14, 0), .022) for s in (-1, 1)]+[ball((0, .14, s*.18), .022) for s in (-1, 1)], VANG)], res=.5)
    ga = nhe('ga', [([ell((0, .46, 0), .115, .085, .030), ell((.10, .55, 0), .050, .055, .026)], '#f2b84c'), ([ell((-.13, .53, 0), .060, .090, .020, (0, 0, 28)), ell((-.17, .47, 0), .060, .055, .018, (0, 0, 50))], '#e8705c'), ([ell((.095+.022*k, .612, 0), .017, .024, .012) for k in (-1, 0, 1)], '#e8604c'), ([cyl((.145, .55, 0), (.19, .542, 0), .016, .002, n=10)], '#f29a4c'), ([cap((-.24, .365, 0), (.24, .365, 0), .010), extr([(.22, .325), (.31, .365), (.22, .405)], .012)], '#5c6d86')], res=.6, pivot=(0, .4, 0))
    return [cot, ga]
# ───────── dây phơi bay trong gió: nút v1..v4, bản lề ở mép trên
def vai(name, x, y, w, h, c0, c1, kieu):
    if kieu == 'ao': P0 = [(-w*.5, 0), (-w*.20, 0), (0, -h*.07), (w*.20, 0), (w*.5, 0), (w*.66, -h*.30), (w*.46, -h*.38), (w*.36, -h*.26), (w*.38, -h), (-w*.38, -h), (-w*.36, -h*.26), (-w*.46, -h*.38), (-w*.66, -h*.30)]
    elif kieu == 'quan': P0 = [(-w*.36, 0), (w*.36, 0), (w*.44, -h), (w*.06, -h), (0, -h*.40), (-w*.06, -h), (-w*.44, -h)]
    else: P0 = [(-w*.5, 0), (w*.5, 0), (w*.5, -h), (-w*.5, -h)]
    return nhe(name, [([extr(P0, .014, (x, y, 0))], lambda P_, n: mix(c0, c1, (np.sin((P_[:,1]-y)*70) > .72)*.9)), ([extr([(-w*.38, -h*.93), (w*.38, -h*.93), (w*.38, -h), (-w*.38, -h)], .018, (x, y, 0))] if kieu != 'quan' else [box((x, y-.012, 0), w*.36, .014, .010)], c1), ([box((x+s*w*.30, y+.01, 0), .008, .030, .012, .003) for s in (-1, 1)], '#e2b886')], res=.5, pivot=(x, y, 0))
@P('dayphoi', size=420)
def f():
    W_ = .80; q = lambda x: -.10*(1-(x/W_)**2); day = nhe('day', [(tube([(x, q(x), 0) for x in np.linspace(-W_, W_, 9)], .007), KEM)], res=.3)
    return [day]+[vai(f'v{i+1}', x, q(x), w, h, a, b, k) for i, (x, w, h, a, b, k) in enumerate(((-.56, .24, .30, '#f29eb6', KEM, 'ao'), (-.18, .20, .30, '#5a9cb4', '#bfe0ee', 'quan'), (.18, .24, .28, '#ffd070', '#f0826c', 'ao'), (.56, .28, .26, '#fff4e2', '#8cc8b4', 'khan')))]
# ───────── tờ lịch bay theo gió: ba tờ t1, t2, t3
@P('tolich')
def f():
    TAM = lambda w, h, y, z, d: extr([(-w, y-h), (w, y-h), (w, y+h), (-w, y+h)], d, (0, 0, z))
    def to(n, c): return nhe(n, [([TAM(.11, .13, 0, 0, .010)], '#fffdf4'), ([TAM(.11, .028, .104, .001, .016)], c), ([box((s*.055, .135, .004), .008, .014, .006, .002) for s in (-1, 1)], '#8a97a8'), ([box((0, -.01, .005), .012, .055, .002, .001), cap((-.030, .024, .005), (0, .046, .005), .008)] if n == 't1' else [ring((0, -.008, .005), .038, .010, 'z', n=12)], c, .32), ([box((0, -.10, .005), .07, .004, .002, .001)], '#d8cdb8')], res=.5, pivot=(0, 0, 0))
    return [to('t1', '#e8604c'), to('t2', '#4a9cb4'), to('t3', '#f0b040')]
# ───────── luồng gió: ba dải cuộn trắng trong, tên glass nên thấy xuyên qua. g1, g2, g3
@P('gio', size=420)
def f():
    o = []
    for i, (y, L, R, z) in enumerate(((0, 1.25, .17, 0), (-.34, 1.0, .12, .06), (.30, .85, .11, -.05))):
        pts = [(-L+1.9*L*t, y+.06*math.sin(t*6+i), z) for t in np.linspace(0, 1, 16)]; x0, y0 = pts[-1][0], pts[-1][1]; pts += [(x0+R*math.sin(a)*(1-a/9.5), y0+R*(1-math.cos(a)*(1-a/9.5))-R*0, z) for a in np.linspace(.35, 5.2, 15)]
        A = np.array(pts); d = np.gradient(A, axis=0); nn = np.stack([-d[:,1], d[:,0], 0*d[:,0]], 1); nn /= np.linalg.norm(nn, axis=1)[:,None]+1e-9; w = .026*np.sin(np.pi*np.linspace(.02, .98, len(A)))**.6
        def g(u, v, A=A, nn=nn, w=w): i = np.clip((u*(len(A)-1)).round().astype(int), 0, len(A)-1); return A[i]+nn[i]*(w[i]*(v*2-1))[:,None]
        o.append(fuse(f'glass_g{i+1}', hai(f'glass_g{i+1}', g, len(A), 2, '#ffffff', d=.002), pivot=(0, y, 0)))
    return o
# ───────── lá cờ trường: cờ vàng nhạt có bông hoa, bản lề ở cán
@P('coto', size=420)
def f():
    w, h = .86, .50      # cờ đuôi nheo ba góc nền vàng bơ, chấm nhiều màu: cờ trang trí, không giống cờ nước nào
    def g(u, v): X = u*w; return np.stack([X, (v-.5)*h*(1-.88*u)-.05*u, .07*np.sin(u*6.4)*u**.6], 1)
    def col(P_, n):
        c = mix('#ffdf84', '#ffdf84', P_[:,0]*0)
        for k, (x, y, r_) in enumerate(((.09, .12, .050), (.10, -.11, .050), (.22, .0, .055), (.33, .09, .042), (.35, -.10, .042), (.46, -.02, .042), (.58, -.035, .030))): c = np.where((np.hypot(P_[:,0]-x, P_[:,1]-y) < r_)[:,None], hexrgb(('#f07aa0', '#3c9cc4', '#f0826c', '#58b890', '#a888d8')[k % 5]), c)
        return c
    o = hai('vai', g, 34, 22, col)
    return [fuse('vai', o, pivot=(0, 0, 0))]
# ───────── thang chữ A thấp ba bậc: gốc giữa chân, bậc quay ra +z
@P('thang', size=420)
def f():
    G = wood('#f0c48c', '#c8945c', 46, axis=1); A = lambda s: [cap((s*.215, .0, .24), (s*.165, .52, .03), .024)]; B_ = lambda s: [cap((s*.215, .0, -.28), (s*.165, .50, -.10), .020)]
    st = [box((0, y, .24-.21*y/.52), .195+(.5-y)*.07, .016, .058, .008) for y in (.17, .345)]
    return [nhe('thang', [(A(-1)+A(1), G), (B_(-1)+B_(1), G), (st, wood('#e8b67c', '#c08a58', 40, axis=0)), ([box((0, .515, -.035), .195, .020, .115, .010)], '#f0826c'), ([cap((-.20, .20, -.21), (.20, .20, -.21), .012), cap((-.205, .28, .12), (-.205, .28, -.18), .008), cap((.205, .28, .12), (.205, .28, -.18), .008)], '#8a97a8'), ([ell((s*.217, .012, z), .034, .016, .034) for s in (-1, 1) for z in (.245, -.285)], '#5a6a80')], res=.6)]
# ───────── sào tre có móc: gốc ở chỗ cầm, thân theo y, nút cay
@P('sao', size=420)
def f():
    Y0, Y1 = -.62, 1.84; tre = lambda P_, n: mix(mix('#cfae58', '#f0dc90', ss(n[:,0]*.4+n[:,2]*.6, -.5, .9)), '#a07c40', (np.abs(((P_[:,1]+3) % .31)-.155) < .010)*.9)
    return [nhe('cay', [([cyl((0, Y0, 0), (0, Y1, 0), .0215, .0150, n=20)], tre), ([ring((0, Y0+.31*k-.0+.158, 0), .0200-.0008*k, .0042, 'y', n=10) for k in range(8)], '#b08c48', .30), ([cyl((0, -.13, 0), (0, .13, 0), .026, n=18)], '#f0826c'), (tube([(0, Y1-.02, 0), (0, Y1+.06, 0), (.045, Y1+.115, 0), (.095, Y1+.10, 0), (.105, Y1+.055, 0)], .012), '#7a90a8'), ([cyl((0, Y1-.07, 0), (0, Y1+.0, 0), .021, n=16)], '#7a90a8')], res=.7, pivot=(0, 0, 0))]
# ───────── rổ tre hứng: gốc ở đáy
@P('ro')
def f():
    R = .285; dan = lambda P_, n: mix('#e8c07c', '#b8844c', (np.sin(np.arctan2(P_[:,2], P_[:,0])*30)*np.sin(P_[:,1]*120+.6) > .1)*.75)
    return [nhe('ro', [([lathe(curve([(.15, 0), (.235, .045), (R, .135), (R-.012, .140), (.222, .058), (.14, .016), (0, .016)], 3), n=44)], dan), ([ring((0, .140, 0), R, .016, 'y', n=30)], '#a8744a', .40), ([ring((0, .140, 0), R-.0, .0085, 'y', a0=k*45, a1=k*45+16, n=3) for k in range(8)], CAM, .36)], res=.9)]
# ───────── trống trường: trống to đặt nghiêng trên giá đỏ, mặt quay về +z; nút mat, dui
@P('trong', size=420)
def f():
    y = .66; gia = nhe('gia', [([cap((s*.36, 0, .22), (s*.28, .40, .05), .030) for s in (-1, 1)]+[cap((s*.36, 0, -.26), (s*.28, .40, -.05), .030) for s in (-1, 1)]+[cap((-.33, .15, .15), (.33, .15, .15), .022), cap((-.33, .15, -.18), (.33, .15, -.18), .022)], '#c8624e'), ([ball((s*.28, .43, 0), .045) for s in (-1, 1)], VANG)], res=.6)
    than = nhe('than', [([lathe(curve([(.285, -.27), (.335, -.16), (.350, 0), (.335, .16), (.285, .27)], 3), (0, y, 0), (82, 0, 0), n=40)], lambda P_, n: mix('#e8604c', '#ff9a80', ss(n[:,1]*.7+n[:,2]*.3, -.2, 1))), ([ell((.300*math.cos(a), y+.300*math.sin(a)*.99+.030, .235), .016, .016, .012) for a in np.linspace(0, 2*math.pi, 21)[:-1]], VANG, .36)], res=.9)
    mat = nhe('mat', [([cyl((0, y+.0355, .250), (0, y+.0395, .282), .285, n=48)], '#fff0d0'), ([ring((0, y+.0400, .283), .17, .008, 'z', n=26)], '#f0b070', .34), ([ell((0, y+.040, .284), .055, .055, .006)], '#f0826c')], res=1, pivot=(0, y+.037, .26))
    dui = nhe('dui', [([cap((.42, y+.44, .40), (.10, y+.10, .375), .016)], '#e2b886'), ([ell((.085, y+.085, .372), .045, .045, .045)], '#f7c257')], res=.7, pivot=(.42, y+.44, .40))
    return [gia, than, mat, dui]
# ───────── ví tiền của Nhím
@P('vi')
def f(): return [sculpt('vi', [([ell((0, .060, 0), .105, .078, .045)], BONG('#4a9cb4', '#a0d8e4')), ([cap((-.075, .118, 0), (.075, .118, 0), .014)], VANG), ([ball((s*.014, .140, 0), .016) for s in (-1, 1)], '#f0a830')], .0062, tris_max=1100, clay_amp=.0004), nhe('xu', [([cyl((x, yy, .004+.01*i), (x+.006, yy+.002, .022+.01*i), .038, n=26)], '#ffd25a') for i, (x, yy) in enumerate(((-.05, .165), (.045, .180)))]+[([cyl((x, yy, .021+.01*i), (x, yy, .026+.01*i), .024, n=20)], '#f0a830') for i, (x, yy) in enumerate(((-.046, .166), (.049, .181)))], res=.8)]
# ───────── hai giọt nước mắt (gắn vào đầu): t trái, p phải
@P('lemat')
def f(): return [nhe(n, [([ell((x, 0, 0), .017, .020, .012), cap((x, .010, 0), (x, .034, -.002), .0125, .002)], lambda P_, q: mix('#5ab4ec', '#e4f8ff', ss(q[:,1]*.6+q[:,2]*.5-q[:,0]*.3, -.1, .95)))], res=.8, pivot=(x, .034, 0)) for n, x in (('t', -.075), ('p', .075))]
# ───────── chậu hoa giữa vòng tròn: chong chóng cắm vào đây
@P('chau')
def f():
    return [nhe('chau', [([lathe([(.13, 0), (.19, .20), (.215, .205), (.215, .25), (.18, .25), (0, .22)], n=40)], lambda P_, n: mix('#e8805c', '#ffb898', ss(n[:,2]*.6+n[:,1]*.4-n[:,0]*.3, -.4, 1))), ([ring((0, .13, 0), .168, .010, 'y', n=22)], KEM, .34), ([ell((.12*math.cos(a), .28+.02*(k%2), .12*math.sin(a)), .085, .060, .085) for k, a in enumerate(np.linspace(0, 6.28, 7)[:-1])], BONG('#4c9a54', '#b4e070')), ([ell((.17*math.cos(a), .33+.025*(k%2), .17*math.sin(a)), .030, .024, .030) for k, a in enumerate(np.linspace(0, 6.28, 11)[:-1])], HONG, .4), ([ell((.09*math.cos(a+.4), .355, .09*math.sin(a+.4)), .028, .022, .028) for a in np.linspace(0, 6.28, 6)[:-1]], VANG, .4)], res=.6)]
# ───────── hòn sỏi làm Tí vấp
@P('soi')
def f(): return [sculpt('soi', [([ell((0, .030, 0), .060, .036, .046), ell((.03, .026, .01), .036, .026, .034)], BONG('#a8b4c4', '#eef0ee'))], .006, tris_max=420)]
P.run()
