import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch31/src/_raw/props')
HA, HB, DD, BK, CH = '#ffa8bc', '#fa86a4', '#f4708f', '#5a4470', '#f77f9c'
lung = lambda P_, n: mix(mix(HB, HA, ss(n[:, 1], -.5, .7)), '#ffd0d8', ss(n[:, 1], .5, 1)*.5)
def dau(o, d, u):   # đầu nhỏ cho đàn xa: o tâm sọ, d hướng mỏ, u phía lưng mỏ
    o, d, u = (np.array(v, float) for v in (o, d, u)); return [(ell(tuple(o), .062, .054, .048), HA), ([cap(tuple(o+d*.045), tuple(o+d*.10-u*.02), .034, .028)], DD), ([cap(tuple(o+d*.10-u*.02), tuple(o+d*.125-u*.085), .027, .014)], BK)]
THAN = [([ell((0, .62, 0), .20, .115, .105, (0, 0, 8)), ell((-.16, .585, 0), .13, .062, .070, (0, 0, 14)), ell((.10, .65, 0), .10, .095, .085)], lung), ([ell((-.03, .635, s*.085), .155, .072, .035, (0, 0, 10)) for s in (1, -1)], lambda P_, n: mix(DD, '#ff8aa2', ss(n[:, 1], -.3, .8)))]
def chan(b=False): return [([cap((0, .53, .035), (-.03, .27, .035), .022, .016), cap((-.03, .27, .035), (.01, -.10, .035), .017, .014), ell((-.03, .27, .035), .024)] + ([] if b else [cap((-.01, .53, -.035), (.01, .27, -.035), .022, .016), cap((.01, .27, -.035), (.05, -.10, -.035), .017, .014), ell((.01, .27, -.035), .024)]), CH)]
@P('dan1')   # chim đứng ngẩng cổ, dáng gọn cho cả đàn ở xa
def f(): return sculpt('dan1', THAN+chan()+[(tube(curve([(.13, .66, 0), (.24, .72, 0), (.28, .84, 0), (.25, .98, 0), (.24, 1.09, 0)], 4), .040, .030), HA)]+dau((.27, 1.12, 0), (1, 0, 0), (0, 1, 0)), .0125, tris_max=640)
@P('dan2')   # chim cúi ăn, đầu lộn ngược, mỏ chĩa về phía chân
def f(): return sculpt('dan2', THAN+chan()+[(tube(curve([(.12, .66, 0), (.25, .66, 0), (.34, .54, 0), (.35, .38, 0), (.32, .22, 0), (.29, .13, 0)], 4), .040, .030), HA)]+dau((.265, .09, 0), (-.6, -.75, 0), (.75, -.6, 0)), .0125, tris_max=640)
@P('dan3')   # chim ngủ đứng một chân, đầu vùi trong lông lưng
def f(): return sculpt('dan3', THAN+chan(True)+[(tube(curve([(.12, .66, 0), (.23, .72, .02), (.21, .83, .03), (.09, .82, .05), (-.02, .76, .05)], 4), .042, .036), HA), (ell((-.03, .745, .05), .062, .046, .046), HA)], .0125, tris_max=560)
@P('bay', elev=30)   # chim bay: cổ và chân duỗi thẳng, viền cánh đen lộ ra
def f():
    b = [([ell((0, 0, 0), .20, .085, .085), ell((-.15, -.005, 0), .10, .05, .06)], lung), ([cap((.15, .01, 0), (.52, .045, 0), .034, .024)], HA)]+dau((.56, .05, 0), (1, 0, 0), (0, 1, 0))+[([cap((-.20, -.01, s*.02), (-.62, -.03, s*.02), .015, .011) for s in (1, -1)], CH)]
    def canh(s): return extr([(.13, .05), (.15, .30), (.10, .62), (-.02, .74), (-.10, .60), (-.13, .30), (-.12, .05)], .020, (0, .035, 0), (90*s, 0, 0))
    cc = lambda P_, n: mix(mix(HA, '#f0587a', ss(np.abs(P_[:, 2]), .1, .4)*.8), BK, np.maximum(ss(-P_[:, 0], .028, .050)*ss(np.abs(P_[:, 2]), .10, .16), ss(np.abs(P_[:, 2]), .56, .62)))
    return sculpt('bay', b+[([canh(s)], cc) for s in (1, -1)], .0125, tris_max=760)
@P('thungson', elev=24)   # thùng sơn hồng bà quét lan can, cọ gác ngang miệng
def f():
    s = [(lathe([(0, 0), (.115, 0), (.125, .02), (.130, .21), (.142, .222), (.130, .232), (.118, .215), (.114, .165), (0, .165)]), lambda P_, n: mix('#e4d4c4', '#fffaf0', ss(n[:, 1]+n[:, 2]*.4, -.4, .6))), (cyl((0, .150, 0), (0, .186, 0), .117), '#ff6f94'), ([cap((.118, .215, .05), (.128, .12, .055), .016, .020), cap((.09, .215, .098), (.092, .13, .104), .016, .022), cap((.02, .216, .134), (.02, .165, .136), .014, .020), cap((-.05, .215, .125), (-.052, .145, .128), .013, .019)], '#ff6f94'), (ring((0, .222, 0), .134, .010, 'y'), '#e8f0f4')]
    s += [([cap((-.02, .262, .03), (-.21, .318, -.04), .015, .020)], '#e0a45c'), (box((.040, .247, .050), .042, .018, .034, .008, (0, -18, 14)), '#8c98a8'), (box((.105, .230, .075), .038, .017, .036, .010, (0, -18, 14)), '#ff5f88')]
    return sculpt('thungson', s, .0062, tris_max=2200)
@P('so', elev=0, azim=0)   # ba tấm biển tròn đếm nhóm mười, mỗi số một nút
def f():
    out = []
    from PIL import Image, ImageDraw, ImageFont
    for t in (10, 20, 30):
        im = Image.new('L', (400, 400), 0); ImageDraw.Draw(im).text((200, 196), str(t), fill=255, font=ImageFont.truetype('/home/user/book/tools/blender/fonts/Baloo2-Bold.ttf', 250), anchor='mm'); M = np.asarray(im)/255.
        def f_(U, V_): a, r = U*2*math.pi, V_*.20; return np.stack([r*np.cos(a), r*np.sin(a), np.full(len(r), .02)-.03*(V_ > .985)], 1)
        nx = 64
        def g(U, V_): return np.stack([(U-.5)*.40, (V_-.5)*.40, np.full(len(U), .020)], 1)
        def col(P_, n, M=M): r = np.hypot(P_[:, 0], P_[:, 1]); c = mix('#fff8ea', '#f2708c', ss(r, .168, .172)); i = np.clip(np.round((P_[:, 0]+.2)/.4*399).astype(int), 0, 399); j = np.clip(np.round((.2-P_[:, 1])/.4*399).astype(int), 0, 399); return mix(c, '#2f6f8c', M[j, i]) if 0 else c*(1-M[j, i][:, None])+hexrgb('#2f6f8c')*M[j, i][:, None]
        d = grid('d', f_, 40, [0, .2, .4, .6, .8, .84, .86, .95, 1], lambda P_, n: mix('#fff8ea', '#f2708c', ss(np.hypot(P_[:, 0], P_[:, 1]), .166, .170)), flip=True)
        # chữ số: từng ô vuông nhỏ gộp hàng ngang, nét sắc
        rows = []; N = 46
        for y in range(N):
            ys = .125-.25*(y+.5)/N; row = [M[int((.2-ys)/.4*399), int((-.16+.32*(x+.5)/N+.2)/.4*399)] > .5 for x in range(N)]; x = 0
            while x < N:
                if row[x]:
                    e = x
                    while e < N and row[e]: e += 1
                    rows.append((-.16+.32*x/N, -.16+.32*e/N, ys)); x = e
                else: x += 1
        h = .25/N/2+.0004; import bpy
        V_ = [v for a, b, y in rows for v in ((a, y-h), (b, y-h), (b, y+h), (a, y+h))]; q = len(rows)
        pts = np.array([(a, b, .026) for a, b in V_])
        gr = [grid('s', (lambda a, b, y: lambda U, V: np.stack([a+(b-a)*U, y+h*(2*V-1), np.full(len(U), .026)], 1))(a, b, y), [0, 1], [0, 1], '#2f6f8c', wrap=False) for a, b, y in rows]
        out.append(fuse(f's{t}', [d]+gr, (0, 0, 0)))
    return out
@P('tao', elev=8)   # tảo lam xoắn tí hon phóng to: lò xo xanh, bên trong có hạt màu cam hồng
def f():
    L = np.linspace(0, 1, 74); hx = [(-.26+.52*t, .055*math.sin(t*2*math.pi*4.5), .055*math.cos(t*2*math.pi*4.5)) for t in L]
    xo = sculpt('xoan', [(tube(hx, .021), lambda P_, n: mix('#1f8f84', '#7fe0b4', ss(n[:, 1]+n[:, 2]*.4, -.4, 1)))], .0068, tris_max=2300)
    ma = sculpt('mau', [([ell((x+.004, y*1.02, z+.016), .017) for x, y, z in hx[3::6]], lambda P_, n: mix('#ff6a3c', '#ffd08c', ss(n[:, 1], 0, 1)))], .0052, tris_max=900); return [xo, ma]
@P('dong')   # mũi tên nước: vao (nước xanh ùa vào từ chóp mỏ), ra (nước trong chảy ra hai bên); cùng không gian với daumo
def f():
    def mt(a, m, b, w, n=5): p = [np.array(q, float) for q in curve([a, m, b], n)]; d = p[-1]-p[-2]; d /= np.linalg.norm(d); return [cap(tuple(p[i]), tuple(p[i+1]), w*.55, w*.8) for i in range(len(p)-1)]+[cap(tuple(p[-1]), tuple(p[-1]+d*w*3.4), w*1.9, w*.25)]
    va = sculpt('vao', [([*mt((-.252, .150, .03), (-.226, .118, .034), (-.196, .100, .034), .0085), *mt((-.262, .072, .03), (-.234, .082, .034), (-.204, .092, .034), .0075)], lambda P_, n: mix('#1f8f84', '#8ce8c0', ss(n[:, 1]+n[:, 2]*.5, -.3, 1.1)))], .0034, tris_max=900)
    ra = sculpt('ra', [([*mt((-.050, .070, .052), (-.056, .046, .060), (-.074, .018, .064), .0085), *mt((-.100, .066, .052), (-.110, .044, .060), (-.130, .018, .064), .0085), *mt((-.146, .070, .046), (-.158, .050, .054), (-.180, .026, .058), .0070)], lambda P_, n: mix('#4aa8e0', '#d8f4ff', ss(n[:, 1]+n[:, 2]*.5, -.3, 1.0)))], .0034, tris_max=1100); return [va, ra]
@P('nhom10', elev=14)   # đúng mười con thành một nhóm, để bé đếm nhóm mười
def f():
    import bpy, mathutils
    A_ = sculpt('n1', THAN+chan()+[(tube(curve([(.13, .66, 0), (.24, .72, 0), (.28, .84, 0), (.25, .98, 0), (.24, 1.09, 0)], 4), .042, .032), HA)]+dau((.27, 1.12, 0), (1, 0, 0), (0, 1, 0)), .0150, tris_max=340)
    B_ = sculpt('n2', THAN+chan()+[(tube(curve([(.12, .66, 0), (.25, .66, 0), (.34, .54, 0), (.35, .38, 0), (.32, .22, 0), (.29, .13, 0)], 4), .042, .032), HA)]+dau((.265, .09, 0), (-.6, -.75, 0), (.75, -.6, 0)), .0150, tris_max=340); out = []
    for k, (x, z, yaw, kind) in enumerate(((-.78, .30, 0, 0), (-.40, .42, 180, 1), (.02, .36, 10, 0), (.42, .44, 175, 0), (.80, .30, 170, 1), (-.62, -.22, 5, 1), (-.20, -.16, 0, 0), (.20, -.24, 180, 0), (.60, -.18, 0, 1), (.92, -.34, 185, 0))):
        o = (B_ if kind else A_).copy(); o.data = o.data.copy(); bpy.context.collection.objects.link(o); s = .9+.12*((k*3) % 4)/3; o.data.transform(mathutils.Matrix.Translation((x, -z, 0)) @ mathutils.Matrix.Rotation(math.radians(yaw), 4, 'Z') @ mathutils.Matrix.Scale(s, 4) @ o.matrix_world); o.matrix_world = mathutils.Matrix.Identity(4); out.append(o)
    for o in (A_, B_): bpy.data.objects.remove(o)
    return fuse('nhom10', out, (0, 0, 0))
P.run()
