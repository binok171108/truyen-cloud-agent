import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *; import deco, worldlib; deco.worldlib = worldlib
W = World('/home/user/book/ch25', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=25, path='stones', theme_over=dict(beach=0, hill=1.0, density=.6, waterCol=['#7cc8b4', '#b4e6cc', '#4a9c94', '#f0fff0'], mount=['#7cb4b8', '#a4d0c8', '#d4ece0'], edge='#e0cc8c')); W_init(W)
CR, BL, TE, RE, YE, TRE, NAU = '#fffaf0', '#3c80a6', '#2f8f9c', '#e8604c', '#ffc84a', '#d8b468', '#8a5a3c'
WY = -.16
W.zone('all', 0); W.water(-60, 60, -14.5, -4.7, y=WY, shore=.5)
def tre(p0, p1, r=.035, c0='#b88a44', c1='#f2d88c', res=.35): W.add([cyl(p0, p1, r, n=8)], lambda P, n: mix(mix(c0, c1, ss(n[:, 1]+n[:, 2]*.5, -.6, .9)), '#9a7038', ss(np.sin((P[:, 0]+P[:, 1]+P[:, 2])*17), .955, .985)*.7), 'trim', res=res)
def phen(x0, x1, y0, y1, z, c0='#d8b06c', c1='#f6dfa4', s=.10, tz=0):   # tấm phên nan đan
    nx, ny = max(2, int((x1-x0)/s)), max(2, int((y1-y0)/s)); q = lambda i, j: (x0+(x1-x0)*i/nx, y0+(y1-y0)*j/ny, z+tz*j/ny); V_, F_, C_ = [], [], []
    for j in range(ny):
        for i in range(nx): b = len(V_); V_ += [q(i, j), q(i+1, j), q(i+1, j+1), q(i, j+1)]; F_.append((b, b+1, b+2, b+3))
    X = W.x0; W.mesh(V_, F_, lambda P, n: mix(c0, c1, .5+.5*np.sign(np.sin((P[:, 0]-X-x0)/(x1-x0)*nx*math.pi)*np.sin((P[:, 1]-y0)/(y1-y0)*ny*math.pi))*ss(np.minimum(np.abs(np.sin((P[:, 0]-X-x0)/(x1-x0)*nx*math.pi)), 1), -.5, .5)), 'trim', flip_to=(0, 0, 1), bake=False)
def vai(x, y0, y1, z, w, c0, c1, n=5):   # tấm vải chàm dệt sọc phơi trên sào
    V_ = [(x+w*(u/6-.5), y0+(y1-y0)*v/9, z+.025*math.sin(u*1.9+x*3)*(1-v/9)) for v in range(10) for u in range(7)]; W._two(V_, [(v*7+u, v*7+u+1, (v+1)*7+u+1, (v+1)*7+u) for v in range(9) for u in range(6)], lambda P, m: mix(c0, c1, ss(np.sin((P[:, 1]-y0)/(y1-y0)*n*2*math.pi), .55, .75)))
def do_(x, z, L=2.0, yaw=0, y=WY-.06, mui=True, c0='#5a4a54', c1='#a87a54'):   # con đò gỗ có mui tre
    n = 13; V_, F_ = [], []; ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); T = lambda X, Y, Z: (x+X*ca+Z*sa, y+Y, z-X*sa+Z*ca)
    for i in range(n):
        u = -1+2*i/(n-1); w = .36*(1-abs(u)**2.6)+.03; k = .26*abs(u)**2.6
        for a, b in ((-1, .27), (-.72, .04), (.72, .04), (1, .27), (.86, .27), (.6, .10), (-.6, .10), (-.86, .27)): V_.append(T(u*L/2, b+k, a*w))
        if i: F_ += [(8*(i-1)+j, 8*i+j, 8*i+(j+1) % 8, 8*(i-1)+(j+1) % 8) for j in range(8)]
    ob = W.mesh(V_, F_, lambda P, m: mix(mix(c0, c1, ss(P[:, 1]-y, .02, .28)), TE, ss(-np.abs(P[:, 1]-y-.235), -.03, -.02)*.0), 'trim'); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
    if mui:
        V_, F_ = [], []; nu, nv = 10, 7
        for i in range(nu+1):
            for j in range(nv+1): a = math.pi*j/nv; V_.append(T(-.42*L/2+.84*L/2*i/nu, .27+.46*math.sin(a), .33*math.cos(a)))
        W._two(V_, [(i*(nv+1)+j, i*(nv+1)+j+1, (i+1)*(nv+1)+j+1, (i+1)*(nv+1)+j) for i in range(nu) for j in range(nv)], lambda P, m: mix('#c89854', '#f0d490', ss(np.sin(P[:, 0]*24)*np.sin(P[:, 1]*26), -.25, .25)))
        for q in (-.42, 0, .42): W.add(rods([T(q*L/2, .27+.475*math.sin(a), .34*math.cos(a)) for a in np.linspace(0, math.pi, 9)], .016, m=5), NAU, 'wood', res=.3)
def tang_da(x, z, s): W.add([ell((x, WY+.03, z), .30*s, .10*s, .20*s, (0, x*50, 0))], lambda P, n: mix('#8c9c98', '#dce4d4', ss(n[:, 1], -.2, .9)), 'stone', res=.42)
def bo(x0, x1, zf, h, d=1.5, holes=(), y0=-.35, s=.16):   # bờ đất cát dựng đứng, có vỉa ngang, cỏ rủ ở mép, cửa hang tròn
    nx, ny = int((x1-x0)/s), int((h-y0)/s); X = W.x0; zz = lambda x, y: zf+.13*math.sin(x*2.1+y)+.07*math.sin(x*5.3)-.10*(y/h)+.06*math.sin(y*7+x)
    W.mesh([(x0+(x1-x0)*i/nx, y0+(h-y0)*j/ny+(.05*math.sin(i*1.3) if j == ny else 0), zz(x0+(x1-x0)*i/nx, y0+(h-y0)*j/ny)) for j in range(ny+1) for i in range(nx+1)], [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)], lambda P, n: mix(mix(mix('#d8965c', '#f4cc90', ss(np.sin(P[:, 1]*9+np.sin((P[:, 0])*1.6)*.7)+nz3(P, 3)*.8, -.8, .9)), '#a86844', ss(nz3(P*np.array([1, 3, 1]), 5, 4), .35, .7)*.6), '#7c5038', ss(P[:, 1], h-.20, h-.08)), 'stone', flip_to=(0, 0, 1), smooth_=True)
    for xs, sx in ((x0, -1), (x1, 1)): W.mesh([p for j in range(ny+1) for p in ((xs, y0+(h-y0)*j/ny, zz(xs, y0+(h-y0)*j/ny)), (xs, y0+(h-y0)*j/ny, zf-d))], [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(ny)], lambda P, n: mix('#d09058', '#f0c48c', ss(np.sin(P[:, 1]*9)+nz3(P, 3)*.8, -.8, .9)), 'stone', flip_to=(sx, 0, 0))
    m = 14; W.mesh([p for i in range(m+1) for p in ((x0-.05+(x1-x0+.1)*i/m, h-.02, zz(x0+(x1-x0)*i/m, h)+.05), (x0-.05+(x1-x0+.1)*i/m, h+.05, zf-d))], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(m)], '#8ccc5c', 'foliage', flip_to=(0, 1, 0)); W.add([ell((q, h-.02+.02*math.sin(q*9), zz(q, h)+.06), .17, .085, .10) for q in np.arange(x0+.05, x1, .26)], lambda P, n: mix('#3f9450', '#b8e46c', ss(n[:, 1], -.3, .9)), 'foliage', res=.22)
    for hx, hy, r in holes:
        zq = zz(hx, hy)+.030; W.add([ell((hx, hy, zq), r*1.0, r*.95, .030)], '#5a3424', res=.42, bake=False); W.add([ell((hx+.004, hy+r*.10, zq+.018), r*.76, r*.70, .022)], '#2c1a18', res=.4, bake=False); W.add([ell((hx, hy-r*1.0-.06*k, zz(hx, hy-r-.06*k)+.022), r*(.66-.12*k), .06, .022) for k in range(3)], '#f0c484', res=.36, bake=False)
    W.block((x0+x1)/2, zf-d/2, (x1-x0)/2, d/2)
def trebui(x, z, s=1.0, n=7):   # khóm tre nhẹ: thân năm cạnh có mắt, lá thuôn rủ
    r = W.rs; zs, W.zn = W.zn, 'all'; y0 = W.h(W.x0+x, z) if z > -2.8 or W.h(W.x0+x, z) > -.1 else -.1; V_, F_, L_, G_ = [], [], [], []; ys = [0, .16, .165, .33, .335, .5, .505, .67, .675, 1]
    for k in range(n):
        ax, az = x+r.uniform(-.45, .45)*s, z+r.uniform(-.3, .3)*s; H_ = r.uniform(2.5, 3.6)*s; ln = r.uniform(-.2, .2)*s; b = len(V_); f = lambda t: (ax+ln*t*t*2, y0-.05+H_*t, az)
        for i, t in enumerate(ys): p = f(t); q = .043*s*(1-.45*t)*(1.12 if i % 4 in (1, 2) else 1); V_ += [(p[0]+q*math.cos(PI2*j/5), p[1], p[2]+q*math.sin(PI2*j/5)) for j in range(5)]
        F_ += [(b+5*i+j, b+5*i+5+j, b+5*i+5+(j+1) % 5, b+5*i+(j+1) % 5) for i in range(len(ys)-1) for j in range(5)]
        for q in range(11):
            t = r.uniform(.42, 1); bx, by, bz = f(t); a = r.uniform(0, 6.28); L = r.uniform(.40, .66)*s; dx, dz = math.cos(a), math.sin(a)*.6; c = len(L_); w = .060*s; L_ += [(bx, by, bz), (bx+dx*L*.45-dz*w, by-.02*s, bz+dz*L*.45+dx*w), (bx+dx*L, by-.24*s, bz+dz*L), (bx+dx*L*.45+dz*w, by+.05*s, bz+dz*L*.45-dx*w)]; G_.append((c, c+1, c+2, c+3))
    ob = W.mesh(V_, F_, lambda P, m: mix('#6cac48', '#b4dc68', ss(m[:, 0]*.6+m[:, 2]*.5+.4*np.sin(P[:, 1]*3), -.6, .9)), 'foliage', bake=False, smooth_=True); W._two(L_, G_, lambda P, m: mix('#4fa04c', '#c0e878', ss(nz3(P, 5), -.5, .6))); W.zn = zs; W.clear(x-.5*s, x+.5*s, z-.3*s, z+.3*s); W.block(x, z, .42*s)
# ── a · nhà sàn ven sông, bến giặt, con đò
W.zone('a'); W.water(2.75, 9, -8, -1.75, y=WY, shore=.35)
xetin(W, -3.55, -1.15)
XH, ZH, WD, DP, FL = .55, -2.05, 3.7, 1.9, .92   # nhà sàn: tâm, mép trước, rộng, sâu, sàn cao
for x in (-1.72, -.58, .58, 1.72):
    for z in (0, -.95, -DP+.08): W.add([cyl((XH+x, -.05, ZH+z-.06), (XH+x, 2.02 if z != -.95 else 1.0, ZH+z-.06), .058, .050, n=10)], lambda P, n: mix('#2f6f94', '#5a9cbc', ss(n[:, 0]*.5+n[:, 2]*.6, -.7, .7)), 'trim', res=.45); z == 0 and W.add([ell((XH+x, .02, ZH-.06), .11, .07, .10)], '#c8ccc0', 'stone', res=.4)
W.box((XH, FL-.03, ZH-DP/2), (WD+.12, .08, DP+.12), '#ffffff', 'wood', 'bamboo'); W.box((XH, FL-.06, ZH+.05), (WD+.2, .13, .06), BL, 'trim')
ZW = ZH-.72   # vách nhà lùi vào sau hiên
phen(XH-WD/2+.10, XH+WD/2-.10, FL+.02, 2.06, ZW, '#ffc85c', '#ffe490'); [W.box((XH+x, 1.50, ZW+.02), (.07, 1.12, .05), NAU, 'wood') for x in (-1.72, -.42, .42, 1.72)]
W.box((XH, 1.43, ZW-.01), (.76, .98, .03), '#5c4038', 'wood'); W.box((XH-.22, 1.43, ZW+.03), (.34, .98, .03), '#9a6844', 'wood')
for q in (-1.07, 1.07): W.box((XH+q, 1.52, ZW+.015), (.70, .54, .03), '#4a5a68', 'wood'); W.box((XH+q, 1.52, ZW+.02), (.62, .46, .035), '#a8dcec', 'trim'); [W.box((XH+q+a*.10, 1.52, ZW+.045), (.028, .50, .02), BL, 'trim') for a in (-2, -1, 0, 1, 2)]
W.box((XH, 1.42, ZH-DP), (WD, 1.1, .05), '#d8b06c', 'wood')
for s in (-1, 1): W.mesh([(XH+s*WD/2, FL, ZW), (XH+s*WD/2, FL, ZH-DP), (XH+s*WD/2, 2.05, ZH-DP), (XH+s*WD/2, 2.05, ZW)], [(0, 1, 2, 3)], '#e0b874', 'wood', 'bamboo', flip_to=(s, 0, 0))
W._roof(XH-WD/2, XH+WD/2, ZH+.05, ZH-DP, 2.02, 3.02, 'x', .42, 'thatch', '#ffffff', thick=.15, ridge='#c89a5c', trimcol='#b88850')
for s in (-1, 1): W.mesh([(XH+s*WD/2, 2.02, ZH+.05), (XH+s*WD/2, 2.02, ZH-DP), (XH+s*WD/2, 3.0, (ZH+.05+ZH-DP)/2)], [(0, 1, 2)], '#e0b874', 'wood', 'bamboo', flip_to=(s, 0, 0)); W.add([rod((XH+s*(WD/2+.42), 3.12, ZH-.92), (XH+s*(WD/2+.66), 3.42, ZH-.80), .032, m=6), rod((XH+s*(WD/2+.42), 3.12, ZH-.92), (XH+s*(WD/2+.66), 3.42, ZH-1.05), .032, m=6)], NAU, 'wood', res=.4)
for y in (FL+.20, FL+.40): tre((XH-WD/2, y, ZH-.02), (XH-.98, y, ZH-.02), .024); tre((XH-.32, y, ZH-.02), (XH+WD/2, y, ZH-.02), .024)
for q in list(np.arange(-1.6, -.9, .2))+list(np.arange(-.3, 1.8, .2)): tre((XH+float(q), FL, ZH-.02), (XH+float(q), FL+.42, ZH-.02), .016, res=.3)
W.sign('Nhà Sàn Bến Đò', (-1.68, 1.40, -1.32), 1.40, .34, bg=TE, edge='#22626e', post=True)
XL = XH-.65   # cầu thang gỗ
for s in (-1, 1): W.add([cap((XL+s*.24, .02, ZH+.72), (XL+s*.24, FL+.02, ZH+.02), .035)], BL, 'trim', res=.45)
[W.box((XL, FL*k/6, ZH+.72-.70*k/6), (.52, .04, .13), '#d8a468', 'wood') for k in range(1, 6)]; W.block(XL, ZH+.42, .32, .36)
# gầm sàn: vách phên sáng, củi, lu nước, khung dệt, thúng
phen(XH-1.7, XH+1.7, .02, FL-.12, ZH-1.25, '#ffc464', '#ffe094', .24); logs(W, XH+.15, ZH-.95, .82, 3, .07, .35); jar(W, XH+1.25, 0, ZH-.42, .20, .46, '#a8603c', '#d89058', '#d8b468'); jar(W, XH+1.62, 0, ZH-.62, .15, .34, '#3c80a6', '#fff4dc'); W.block(XH+.4, ZH-.85, 1.75, .85); basket(W, XH+.72, ZH-.22, .16, .20, fill=None); W.pot(XH-1.95, ZH+.10, .15, .24, '#d98a5c', '#4cae5c', '#f07ab8')
for q, c in ((-1.30, '#f0584c'), (-.62, '#f0584c')): W.lantern(XH+q, 1.72, ZH+.12, .10, c); W.add([rod((XH+q, 1.83, ZH+.12), (XH+q, 2.02, ZH+.12), .007, m=3)], '#7a5a4a', res=.3)
# sào phơi vải chàm bên hông nhà
tre((-3.05, 0, -2.65), (-3.05, 1.62, -2.65), .032); tre((-1.62, 0, -2.65), (-1.62, 1.62, -2.65), .032); tre((-3.25, 1.56, -2.65), (-1.45, 1.56, -2.65), .022)
for x, c0, c1 in ((-2.75, '#2f5f9c', '#f0f4ec'), (-2.33, '#3c80a6', '#ffd070'), (-1.92, '#2f5f9c', '#f4a4a0')): vai(x, .55, 1.57, -2.64, .36, c0, c1)
# bến giặt: ván gỗ bắc ra nước, thau đồng, chày; đò neo cạnh bến
W.pier(3.05, 4.15, -3.05, -1.20, y=.05, posts=False); [W.cyl((x, -.6, z), .055, .85, NAU, prof='wood', res=.4) for x in (3.08, 4.12) for z in (-3.0, -2.1)]
W.add([cyl((3.42, .05, -2.05), (3.42, .17, -2.05), .17, .22, n=18)], BL, 'trim', res=.5); W.add([cyl((3.42, .155, -2.05), (3.42, .175, -2.05), .195, n=18)], '#dff6fa', res=.5); W.add([ell((3.42+a, .19, -2.05+b), .08, .06, .07) for a, b in ((-.07, 0), (.06, .03), (0, -.07))], '#ffffff', res=.35); W.box((3.80, .10, -2.35), (.34, .07, .24), '#e8bc84', 'wood', rot=(0, 14, 0)); W.block(3.6, -2.2, .55, .5)
do_(6.05, -2.75, 2.1, 8); W.add([rod((4.15, .22, -2.2), (5.1, .18, -2.6), .012, m=4)], '#fff0c8', res=.3); W.add([cyl((4.15, .04, -2.15), (4.15, .32, -2.15), .045, n=8)], NAU, 'wood', res=.4)
wheel(W, 6.75, .62, -4.0, .95, .34); W.add([cyl((6.75, -.6, -4.0+s*.36), (6.75, .75, -4.0+s*.36), .06, n=8) for s in (-1, 1)], NAU, 'wood', res=.4)
W.mark('gia', 3.05, .012, -.56); W.clear(2.3, 3.9, -1.1, -.1)
trebui(-5.4, -2.9, 1.1); trebui(-4.55, -4.2, 1.15); trebui(3.0, -4.6, .0001) if 0 else None; trebui(5.0, -1.0, .85) if 0 else None; W.tree(-1.95, -4.6, 1.0, 'banana'); duongxi(W, -2.35, -1.55, .42); duongxi(W, 2.55, -1.45, .32); reeds(W, 2.55, -2.35, 8, .7); lato(W, -4.95, -.95, .75); lato(W, 6.2, -1.15, .7); [tang_da(x, z, s) for x, z, s in ((2.75, -3.3, 1.0), (4.6, -3.6, .8), (6.0, -1.75, .9))]
# ── b · khúc sông có cành cây chìa ra, bờ đất có hang
W.zone('b'); W.water(-5.4, 5.8, -14.5, -1.05, y=WY, shore=.35)
bo(1.35, 5.3, -2.75, 1.62, 1.6, ((2.05, 1.02, .085), (2.85, 1.18, .075), (4.15, .98, .080)))
trebui(4.45, -3.6, .85); trebui(2.35, -3.9, .75); duongxi(W, 1.75, -3.25, .36, y=1.62); duongxi(W, 3.35, -3.1, .40, y=1.62); W.add([rod((x, 1.60, -2.66), (x+.05, 1.60-L, -2.62), .012, m=4) for x, L in ((1.7, .35), (2.45, .28), (3.45, .42), (4.7, .3))], '#8a5a3c', res=.3, bake=False)
# cây ven sông và cành đậu
def goc(P, n): return mix(mix('#6c5048', '#b88c68', ss(n[:, 0]*.5+n[:, 2]*.6, -.7, .7)), '#7cb860', ss(nz3(P, 3)+n[:, 1]*.6, .5, .9)*.7)
W.clay([([ell((0, 0, 0), .95, .26, .55)], lambda P, n: mix('#a87850', '#8ccc60', ss(n[:, 1], .3, .8)))], (-3.35, -.16, -1.95), voxel=.05, tris=420, clay_amp=0, prof='stone')
W.add([cap((-3.42, 0, -2.05), (-3.20, .85, -2.05), .24, .17), cap((-3.20, .85, -2.05), (-3.32, 2.0, -2.12), .17, .13), cap((-3.32, 2.0, -2.12), (-3.1, 3.1, -2.2), .13, .09)]+[cap((-3.4, .15, -2.0), (-3.4+a, -.10, -2.0+b), .11, .05) for a, b in ((-.5, .2), (.45, .25), (-.1, .42))]+[cap((-3.24, 1.0, -2.05), (-2.3, 1.20, -2.12), .085, .060), cap((-2.3, 1.20, -2.12), (-1.35, .94, -2.16), .060, .042), cap((-1.35, .94, -2.16), (-.30, .68, -2.10), .042, .020), cap((-2.3, 1.20, -2.12), (-1.8, 1.62, -2.3), .04, .018)], goc, 'wood', res=.5)
W.add([cap((-1.02, .855, -2.15), (-1.02, .895, -1.72), .030, .024)], goc, 'wood', res=.45); W.mark('canh', -1.02, .92, -1.80)
leafy(W, [(-3.6, 2.7, -2.2), (-2.9, 2.95, -2.1), (-3.2, 3.3, -2.3), (-4.0, 3.05, -2.3), (-2.45, 2.75, -2.3)], .42, ('#2f8a5c', '#a4dc68'), res=.36)
V_, F_ = [], []
for k, (x, y) in enumerate(((-.30, .68), (-.42, .72), (-.62, .77), (-1.8, 1.62), (-1.95, 1.50), (-2.1, 1.34), (-1.55, 1.02), (-2.65, 1.10))):
    for j in range(3): leaf(V_, F_, (x, y, -2.12-.05*(k > 2)), PI2*j/3+k*.9, .24, .065, .35, .55, 3)
W._two(V_, F_, lambda P, m: mix('#3f9c54', '#c4ec78', ss(m[:, 1]+nz3(P, 5)*.5, -.3, 1)))
# phên tre để nấp, chòi, gốc cây đặt chậu
phen(-2.62, .72, .08, .48, -.60, '#c89c48', '#f4dc9c', .11)
for x in (-2.62, -1.5, -.4, .72): tre((x, -.05, -.57), (x, .56, -.57), .036); W.block(x, -.58, .06)
tre((-2.70, .49, -.56), (.80, .49, -.56), .028); W.block(-.95, -.60, 1.70, .06)
W.add([ell((x, .48, -.62), .10, .035, .05, (0, 0, x*40)) for x in (-2.3, -1.95, -1.15, -.75, -.05, .35)], lambda P, n: mix('#3f9450', '#b8e46c', ss(n[:, 1], -.3, .9)), 'foliage', res=.32)
W.sign('Nấp sau phên\nnói thật khẽ', (-3.75, .84, -.66), 1.10, .50, bg='#fff4dc', fg='#c8483a', edge='#e0a45c', post=True)
W.add([cyl((2.05, -.02, -.52), (2.05, .40, -.52), .30, .26, n=16)], lambda P, n: np.where((n[:, 1] > .7)[:, None], mix('#f0cc98', '#c89058', ss(np.sin(np.hypot(P[:, 0]-W.x0-2.05, P[:, 2]+.52)*110), .1, .9)), goc(P, n)), 'wood', res=.5); W.block(2.05, -.52, .30, .30); W.mark('goc', 2.05, .40, -.52); W.clear(1.5, 2.6, -1.0, 0)
reeds(W, 1.22, -2.62, 11, 1.15, y=WY); reeds(W, .98, -1.25, 9, .8); reeds(W, -2.35, -1.42, 8, .7); reeds(W, 3.3, -1.35, 9, .8); [tang_da(x, z, s) for x, z, s in ((.35, -2.9, 1.1), (-.4, -3.4, .8), (1.15, -2.1, .8), (-4.6, -2.6, 1.2), (.9, -4.4, 1.2))]; duongxi(W, -4.35, -1.0, .45); lato(W, 4.2, -.85, .7); duongxi(W, 3.35, -.72, .40); trebui(-5.3, -2.7, 1.0)
# ── c · lát cắt khúc sông: nước bên trái, bờ đất bên phải, nong tre làm phông
W.zone('c'); ZF, ZB, YW, YF, X0, X1, X2, YB = -1.25, -2.30, 1.12, .16, -2.30, .75, 2.58, 2.02
W.box(((X0+X2)/2, .05, -1.78), (X2-X0+.36, .10, 1.42), BL, 'trim'); W.block((X0+X2)/2, -1.78, (X2-X0)/2+.18, .66)
nz_ = lambda P: nz3(P, 2.6, 3); nx, ny = 30, 9
W.mesh([(X0+(X1-X0)*u/nx, YF+(YW-YF)*v/ny, ZB) for v in range(ny+1) for u in range(nx+1)], [(v*(nx+1)+u, v*(nx+1)+u+1, (v+1)*(nx+1)+u+1, (v+1)*(nx+1)+u) for v in range(ny) for u in range(nx)], lambda P, n: mix(mix('#3a9c9c', '#a4e4cc', ss(P[:, 1]+nz_(P)*.12, YF, YW)), '#e8fff0', ss(-np.abs(nz3(P, 4.2, 4)), -.09, -.01)*.40*ss(P[:, 1], YF+.1, YW)), 'glow', flip_to=(0, 0, 1), bake=False, smooth_=True)
W.mesh([(X0+(X1-X0)*u/nx, YW+.010*math.sin(u*1.3+v*1.7), -1.62+(ZB+1.62)*v/5) for v in range(6) for u in range(nx+1)], [(v*(nx+1)+u, v*(nx+1)+u+1, (v+1)*(nx+1)+u+1, (v+1)*(nx+1)+u) for v in range(5) for u in range(nx)], lambda P, n: mix(mix('#6cc4b4', '#bcecd0', ss(nz_(P*np.array([1, 1, 2.4])), -.5, .5)), '#ffffff', ss(-np.abs(nz3(P*np.array([1, 1, 2.2]), 3.4, 8)), -.07, -.01)*.7), 'glow', flip_to=(0, 1, 0), bake=False, smooth_=True); W.add(rods([(X0+(X1-X0)*u/30, YW+.012*math.sin(u*1.2), -1.62) for u in range(31)], .013, m=4), '#f8ffff', 'glow', res=.3, bake=False)
W.box(((X0+X1)/2, .13, -1.78), (X1-X0, .10, 1.06), '#e8cc94', 'stone'); W.add([ell((x, .19, z), r, r*.55, r*.8) for x, z, r in ((-2.0, -1.5, .13), (-1.72, -1.7, .09), (-.75, -1.55, .10), (-.35, -1.9, .13), (.48, -1.75, .14), (.62, -1.45, .08), (-1.2, -1.95, .12))], lambda P, n: mix('#8c9c98', '#e4e8d8', ss(n[:, 1], -.2, .9)), 'stone', res=.42)
for x, z in ((-2.1, -1.95), (-1.5, -2.1), (.35, -2.1), (.6, -1.95)): blades(W, x, z, 9, .52, .16, '#2f8a5c', '#a8e070', .022, .3, y=.18)
for x in (X0-.06,): W.box((x, .58, -1.78), (.10, 1.16, 1.12), '#4a98b4', 'trim'); W.box((x, 1.17, -1.78), (.14, .05, 1.16), '#fff0c8', 'trim')
# bờ đất cắt đôi: mặt trước có rãnh hầm khoét sâu vào
E0, E1, CH, CR_ = np.array([.75, 1.52]), np.array([1.92, 1.66]), np.array([2.09, 1.70]), np.array([.225, .185]); R_ = .105
def khoet(x, y):
    p = np.array([x, y]); t = np.clip(((p-E0) @ (E1-E0))/((E1-E0) @ (E1-E0)), -.2, 1); d = np.linalg.norm(p-(E0+(E1-E0)*t)); q = 0.0
    if d < R_: q = .20*math.sqrt(1-(d/R_)**2)+.05
    e = np.linalg.norm((p-CH)/CR_); return max(q, (.26*math.sqrt(1-e*e)+.05) if e < 1 else 0)
xs = sorted(set(np.round(list(np.linspace(X1, X2, 46)), 4))); ys = [.10, .4, .7, .95, 1.12, 1.25, 1.33]+list(np.linspace(1.37, 1.90, 28))+[1.96, YB]; n_ = len(xs)
def dat(P, n):
    x, y = P[:, 0]-W.x0, P[:, 1]; k = np.array([khoet(a, b) for a, b in zip(x, y)]); c = mix(mix('#cc8850', '#f0c488', ss(np.sin(y*13+np.sin(x*2.6)*.8)+nz3(P, 4)*.7, -.8, .9)), '#a86844', ss(nz3(P*np.array([1, 2, 1]), 9, 4), .4, .7)*.6); c = mix(c, '#8a5c44', ss(-y, -YW-.03, -YW+.05)*.55); c = mix(c, '#6c4430', ss(y+.02*np.sin(x*11), 1.86, 1.91)); return mix(c, '#94481c', ss(k, .02, .09))
trong = lambda j, i: sum(khoet(xs[i+c], ys[j+b]) > 0 for b in (0, 1) for c in (0, 1)) >= 3
W.mesh([(x, y, ZF-khoet(x, y)+.012*math.sin(x*9+y*7)*(khoet(x, y) == 0)) for y in ys for x in xs], [(j*n_+i, j*n_+i+1, (j+1)*n_+i+1, (j+1)*n_+i) for j in range(len(ys)-1) for i in range(n_-1) if not trong(j, i)], dat, 'stone', flip_to=(0, 0, 1), bake=False, smooth_=True)
W.mesh([(x, y, ZF-khoet(x, y)) for y in ys for x in xs], [(j*n_+i, j*n_+i+1, (j+1)*n_+i+1, (j+1)*n_+i) for j in range(len(ys)-1) for i in range(n_-1) if trong(j, i)], lambda P, n: mix('#a8683c', '#54301f', ss(ZF-P[:, 2], .03, .20)+ss(-n[:, 1], .0, .8)*.25), 'glow', flip_to=(0, 0, 1), bake=False, smooth_=True)   # lòng hầm
g0, g1 = 1.52-R_-.01, 1.52+R_+.01; W.mesh([(X1, .1, ZF), (X1, g0, ZF), (X1, g0, ZB), (X1, .1, ZB), (X1, g1, ZF), (X1, YB, ZF), (X1, YB, ZB), (X1, g1, ZB), (X1, g0, ZF-.25), (X1, g1, ZF-.25)], [(0, 1, 2, 3), (4, 5, 6, 7), (8, 9, 7, 2)], '#c88c58', 'stone', flip_to=(-1, 0, 0)); W.mesh([(X2, .1, ZF), (X2, YB, ZF), (X2, YB, ZB), (X2, .1, ZB)], [(0, 1, 2, 3)], '#c88c58', 'stone', flip_to=(1, 0, 0)); W.mesh([(X1, YB, ZF), (X2, YB, ZF), (X2, YB, ZB), (X1, YB, ZB)], [(0, 1, 2, 3)], '#8ccc5c', 'foliage', flip_to=(0, 1, 0))
W.add([ell((x, YB+.02*math.sin(x*9), ZF+.02), .15, .075, .09) for x in np.arange(X1+.05, X2, .20)], lambda P, n: mix('#3f9450', '#b8e46c', ss(n[:, 1], -.3, .9)), 'foliage', res=.22); duongxi(W, 1.25, -1.75, .34, y=YB); duongxi(W, 2.2, -1.85, .40, y=YB); trebui(1.75, -2.75, .85)
W.mark('trung', 2.075, 1.545, -1.34); W.mark('cua', .72, 1.50, -1.20)
# sào và cành đậu cho chim khổng lồ
W.add([cap((-2.36, 0, -2.42), (-2.30, 1.55, -2.42), .10, .08), cap((-2.30, 1.55, -2.42), (-1.62, 1.375, -2.36), .075, .055), cap((-1.62, 1.375, -2.36), (-1.02, 1.48, -2.42), .055, .03), cap((-2.30, 1.55, -2.42), (-2.42, 2.05, -2.46), .06, .03), cap((-1.62, 1.375, -2.38), (-1.60, 1.375, -1.32), .052, .045)], goc, 'wood', res=.5); V_, F_ = [], []
for k, (x, y) in enumerate(((-1.02, 1.48), (-1.15, 1.46), (-2.42, 2.05), (-2.40, 1.9))):
    for j in range(3): leaf(V_, F_, (x, y, -2.42), PI2*j/3+k, .26, .075, .35, .5, 3)
W._two(V_, F_, lambda P, m: mix('#3f9c54', '#c4ec78', ss(m[:, 1], -.3, 1)))
# nong tre khổng lồ
NX, NY, NR, NZ = -1.02, 1.66, 1.36, -2.95; Q = 22; pts = [(NX+NR*(2*i/Q-1), NY+NR*(2*j/Q-1)) for j in range(Q+1) for i in range(Q+1)]
def tronn(x, y): d = math.hypot(x-NX, y-NY); return (x, y) if d <= NR else (NX+(x-NX)*NR/d, NY+(y-NY)*NR/d)
V_, F_, wv = [], [], []
for j in range(Q):
    for i in range(Q):
        if math.hypot((i+.5)*2/Q-1, (j+.5)*2/Q-1) < 1.03: b = len(V_); V_ += [(*tronn(*pts[(j+a)*(Q+1)+i+c]), NZ+.012*((i+j) % 2)) for a, c in ((0, 0), (0, 1), (1, 1), (1, 0))]; F_.append((b, b+1, b+2, b+3))
W.mesh(V_, F_, lambda P, n: mix('#faeac4', '#fff5d8', ss(P[:, 2]-NZ, .002, .010)), 'trim', flip_to=(0, 0, 1), bake=False); W.add([ring((NX, NY, NZ+.03), NR+.02, .062, 'z', 30)], '#4a90b0', 'trim', res=.22, bake=False); W.add([ring((NX, NY, NZ+.07), NR-.06, .022, 'z', 26)], '#e8c480', 'trim', res=.16, bake=False)
[W.add([ell((NX+(NR+.02)*math.cos(a), NY+(NR+.02)*math.sin(a), NZ+.05), .05, .075, .075, (0, 0, math.degrees(a)))], YE, 'trim', res=.35) for a in np.linspace(.2, 6.0, 12)]; [tre((NX+s*1.05, -.05, NZ-.10), (NX+s*.95, 1.3, NZ-.06), .045) for s in (-1, 1)]
W.sign('Lát Cắt Khúc Sông', (3.98, .95, -.72), 1.42, .34, bg=RE, edge='#a83c34', post=True); W.mark('nhom', -3.05, .0, -.55)
trebui(-4.3, -3.0, 1.1); trebui(4.75, -2.9, 1.05); trebui(-5.6, -3.5, 1.0); W.tree(5.9, -2.5, .85, 'banana'); duongxi(W, -3.75, -1.6, .5); lato(W, 3.55, -1.75, .85); lato(W, -5.0, -1.2, .8); dacum(W, -3.7, -2.4, .4, '#d4dcd0'); duongxi(W, 4.95, -1.15, .45); jar(W, 3.45, 0, -1.10, .17, .38, BL, '#fff4dc'); W.block(3.45, -1.10, .2); basket(W, -3.85, -.95, .19, .22, fill=None); do_(4.6, -5.6, 1.9, 5)
# ── chung
W.zone('all', 0)
for x in (-6.4, 6.5): trebui(x, -3.6, 1.0); duongxi(W, x+.4, -.75, .45)
for x, z, s in ((-23, -24, 1.0), (-14, -27, 1.25), (-4.5, -25, .9), (5.5, -27, 1.2), (16, -25, 1.0), (25, -27, 1.2)): nuidavoi(W, x, z, s, '#c4dcd8')
forest_dry(W, .75); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
