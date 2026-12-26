import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch19/src/_raw/props')
DO, YE, BL, CR = '#e8604c', '#ffc84a', '#3c80a6', '#fff6e2'
@P('canhgio', elev=6, azim=-10)   # bánh gió nhiều cánh của cối bơm nước, quay quanh trục z
def f():
    b = []
    for k in range(14):
        a = 2*math.pi*k/14; d = np.array([math.cos(a), math.sin(a), 0]); t = np.array([-math.sin(a), math.cos(a), 0]); r0, r1, w0, w1 = .24, .78, .050, .115
        q = lambda r, s, z: tuple(d*r+t*s+np.array([0, 0, z])); b.append((dict(V=[q(r0, -w0, .035), q(r0, w0, -.035), q(r1, w1, -.05), q(r1, -w1, .05)]), k))
    V_ = []; F_ = []
    def g(U, V2):   # mỗi cánh một ô phẳng, vặn nhẹ
        return None
    s = [([cyl((0, 0, -.06), (0, 0, .10), .085, .075)], DO), ([ring((0, 0, .0), .50, .012, 'z')], '#c8d8e0'), ([cap((0, 0, 0), (math.cos(2*math.pi*k/14)*.74, math.sin(2*math.pi*k/14)*.74, 0), .013, .010) for k in range(14)], '#c8d8e0')]
    pr = []
    for k in range(14):
        a = 360*k/14; c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); m = [(.26, -.050), (.26, .050), (.78, .098), (.78, -.098)]; pr.append((extr([(x*c-y*s_, x*s_+y*c) for x, y in m], .020, (0, 0, -.004)), '#f4fbfa' if k % 2 else '#5aa8b8'))
    return sculpt('canh', s+pr, .0105, tris_max=3000, pivot=(0, 0, 0))
@P('gan', elev=4, azim=-20)   # lò xo gân gót: dài đúng 1 đơn vị theo trục y, kéo giãn bằng scale
def f():
    n = 5; pts = [(math.cos(t*2*math.pi*n)*.13, .12+.76*t, math.sin(t*2*math.pi*n)*.13) for t in np.linspace(0, 1, 90)]
    return sculpt('gan', [([tube(pts, .034)], lambda Q, n: mix('#ff8a2c', '#ffe27a', ss(n[:, 1]+n[:, 2]*.4, -.6, .9))), ([cap((0, 0, 0), (0, .10, 0), .052, .075), cap((0, .90, 0), (0, 1, 0), .075, .052)], '#fff2d0')], .016, tris_max=2600)
D_ = '#8a4a34'
def ban(x, z): return [cap((x-.13, .010, z), (x+.05, .010, z), .024, .030), cap((x+.05, .010, z), (x+.17, .010, z), .024, .012), cap((x+.04, .010, z+(.024 if z > 0 else -.024)), (x+.11, .010, z+(.040 if z > 0 else -.040)), .013, .008)]
rim = lambda x0, x1, w: ([box(((x0+x1)/2, .0, 0), (x1-x0)/2, .010, w, .010)], lambda Q, n: mix('#e09a68', '#f8c89a', ss(n[:, 1]+nz3(Q, 9)*.3, .2, 1.1)))
@P('vetcham', elev=46, azim=-8)   # đi chậm: hai bàn chân dài, giữa có vệt đuôi (ba nhịp)
def f():
    out = []
    for k in range(3): x = k*.56; out.append(sculpt(f'v{k+1}', [([ell((x-.02, .0, 0), .27, .012, .20)], lambda Q, n: mix('#e09a68', '#fbd0a4', ss(n[:, 1], .3, 1))), (ban(x, .115)+ban(x, -.115), D_), ([cap((x-.24, .012, 0), (x+.20, .012, 0), .016, .021)], '#3c6c94')], .0085, tris_max=1100, pivot=(x, 0, 0)))
    return out
@P('vetnhay', elev=44, azim=-8)   # nhảy: chỉ có hai bàn chân, không vệt đuôi; kèm cờ
def f():
    return [sculpt('chan', [([ell((.0, .0, 0), .27, .012, .20)], lambda Q, n: mix('#e09a68', '#fbd0a4', ss(n[:, 1], .3, 1))), (ban(0, .115)+ban(0, -.115), D_)], .0085, tris_max=1100),
            sculpt('co', [(cyl((.0, 0, -.30), (.0, .52, -.30), .013, .011), CR), (extr([(0, 0), (.24, -.075), (0, -.15)], .018, (.008, .51, -.30)), lambda Q, n: mix(BL, '#7cc4dc', ss(Q[:, 0], .0, .22))), (ball((0, .53, -.30), .024), YE)], .0085, tris_max=520, pivot=(0, 0, -.30))]
@P('cung', elev=8, azim=0)   # đường vòng của một cú nhảy, dài đúng 1 đơn vị theo x
def f():
    pts = [(t, 4*.40*t*(1-t), 0) for t in np.linspace(.04, .955, 40)]; c = lambda Q, n: mix('#ffb42c', '#fff2a8', ss(n[:, 1]+n[:, 2]*.5, -.3, 1)); s = [([cap(pts[i], pts[i+1], .013, .013) for i in range(39) if i % 4 < 3], c)]; e = np.array(pts[-1]); d = e-np.array(pts[-2]); d /= np.linalg.norm(d); m = np.array([-d[1], d[0], 0]); s.append(([cap(tuple(e-d*.075+m*.05*q), tuple(e+d*.012), .014, .014) for q in (-1, 1)], c))
    return sculpt('cung', s, .0068, tris_max=1300, pivot=(0, 0, 0))
@P('k', elev=8, azim=0)   # viên bi ẩn: thanh kéo dời nó, chương đọc vị trí để tính dáng nhảy
def f(): return sculpt('k', [(ball((0, 0, 0), .02), CR)], .006, tris_max=60)
@P('yenphung', elev=10, azim=0)   # vẹt yến phụng xanh lá bay
def f(): return sculpt('yenphung', [([ell((0, 0, 0), .10, .038, .036), cap((-.06, 0, 0), (-.20, .01, 0), .020, .008)], '#5cb85a'), ([ell((.09, .018, 0), .036, .034, .032)], '#ffd84a'), ([ell((-.01, .045, s*.075), .040, .010, .085, (s*26, 0, 0)) for s in (1, -1)], '#3f9a6c'), ([cap((.12, .012, 0), (.135, .004, 0), .010, .004)], '#c8a05c')], .0065, tris_max=360)
P.run()
