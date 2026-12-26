import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch19', zones=dict(a=-12.5, b=0, c=12.5), theme='alpine', seed=19, path='dirt', theme_over=dict(leaf=['#3c8a6c', '#5aa868', '#8cc864', '#c0e080'])); W_init(W)
CR, BL, TE, CO, YE, LI = '#fffaf0', '#3c80a6', '#458a88', '#e8705c', '#f2b84c', '#b49ad8'
PAL = ('#f27a6a', '#ffd06c', '#7cc0dc', '#fff0d8', '#8cc88c', '#5a9cc0', '#f2a0b8', '#b49ad8')
def surf(f, nu, nv, col, prof, inward, tex=None, uv=None, c=None):   # mặt cong; pháp tuyến quay vào hoặc ra khỏi tâm c
    V_ = [f(i/nu, j/nv) for j in range(nv+1) for i in range(nu+1)]; F_ = [(j*(nu+1)+i, j*(nu+1)+i+1, (j+1)*(nu+1)+i+1, (j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    ob = W.mesh(V_, F_, col, prof, tex, [(i/nu*uv[0], j/nv*uv[1]) for j in range(nv+1) for i in range(nu+1)] if uv else None, smooth_=True, bake=True)
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free(); C_ = Vector(B((W.x0+c[0], c[1], c[2])))
    [p.flip() for p in ob.data.polygons if (p.normal.dot(C_-p.center) < 0) == inward]; ob.data.update(); return ob
def quilt(x, y, z, w, h, nx, ny, seed=0, horiz=False, edge=BL):   # chăn chắp vải: từng ô một màu
    W.box((x, y, z-.012) if not horiz else (x, y-.012, z), (w+.06, h+.06, .02) if not horiz else (w+.06, .02, h+.06), edge, 'trim')
    a, b = w/nx, h/ny
    for i in range(nx):
        for j in range(ny):
            c = PAL[(i*3+j*5+seed) % 8]; u, v = x-w/2+a*(i+.5), (y if not horiz else z)-h/2+b*(j+.5); q = .46
            P_ = [(u-a*q, v-b*q), (u+a*q, v-b*q), (u+a*q, v+b*q), (u-a*q, v+b*q)]
            W.mesh([(p, r, z+.004) if not horiz else (p, y+.004, r) for p, r in P_], [(0, 1, 2, 3)], c, 'trim', flip_to=(0, 1, 0) if horiz else (0, 0, 1), bake=False)
def hu(x, y, z, s=1.0, cap_=CO, knit=True):   # hũ sữa chua đội mũ len
    W.add([cyl((x, y, z), (x, y+.13*s, z), .058*s, .058*s, n=14)], '#fffdf6', 'trim', res=.6); W.add([cyl((x, y+.045*s, z), (x, y+.085*s, z), .0595*s, n=14)], '#8cc4dc', 'trim', res=.6)
    W.add([ell((x, y+.135*s, z), .066*s, .05*s, .066*s)]+([ball((x, y+.195*s, z), .022*s)] if knit else []), cap_, 'trim', res=.3)
def stack(x, y, z, w=.7, d=.5, n=4, k0=0): [W.box((x+.01*(k % 2), y+.04+.078*k, z), (w-.02*k, .07, d-.02*k), PAL[(k*3+k0) % 8], 'trim', r=.03) for k in range(n)]
def yarn(x, y, z, r, c): W.add(ball((x, y, z), r), lambda P, n: mix(c, '#ffffff', ss(np.sin((P[:, 0]+P[:, 1])*150), .2, .9)*.35), res=.42)
def ger(x, z, s=1.0, band=BL, door=CO):   # lều tròn đóng kín ở xa
    y = W.h(W.x0+x, z)-.05; W.add([cyl((x, y, z), (x, y+1.05*s, z), 1.4*s, 1.4*s, n=24)], lambda P, n: mix('#e6dcd0', '#fffaf0', ss(n[:, 0]*-.5+n[:, 2]*.6, -.7, .6)), 'architecture', res=.8)
    W.add([cyl((x, y+1.03*s, z), (x, y+1.75*s, z), 1.5*s, .30*s, n=24)], lambda P, n: mix('#e4dcd6', '#fffdf8', ss(n[:, 0]*-.5+n[:, 2]*.5+n[:, 1]*.3, -.4, .8)), 'architecture', res=.8)
    W.add([hoop((x, y+1.03*s, z), 1.46*s, .05*s, 'y', 24, 4)], band, 'trim', res=.4); W.add([hoop((x, y+.45*s, z), 1.41*s, .022*s, 'y', 24, 3)], '#d8a468', 'trim', res=.35); W.add([hoop((x, y+1.76*s, z), .30*s, .05*s, 'y', 12, 4)], door, 'trim', res=.4)
    W.box((x, y+.48*s, z+1.40*s), (.62*s, .94*s, .08), door, 'trim'); W.box((x, y+.48*s, z+1.42*s), (.44*s, .74*s, .08), '#ffc46c', 'trim'); W.box((x, y+.48*s, z+1.44*s), (.14*s, .4*s, .08), band, 'trim')
def pole(x, z, h, c=CR, r=.045): W.cyl((x, 0, z), r, h, c, prof='trim', res=.4)
def pail(x, y, z, s=1.0, col='#d8a468', milk=True):   # xô gỗ nẹp hai đai
    W.add([cyl((x, y, z), (x, y+.24*s, z), .12*s, .15*s, n=16)], lambda P, n: hexrgb(col)*(1-.10*(np.sin(np.arctan2(P[:, 2:3]-z, P[:, 0:1]-x)*8) > .5)), res=1.0); W.add([cyl((x, y+.235*s, z), (x, y+.246*s, z), .132*s, n=14)], '#fffdf6' if milk else '#c8925c', res=1.0)
    W.add([hoop((x, y+q*s, z), r*s, .010*s, 'y', 16, 4) for q, r in ((.05, .129), (.185, .147))]+[hoop((x, y+.24*s, z), .143*s, .012*s, 'y', 16, 4)], BL, 'trim')
def sheep(x, z, yaw=0, s=1.0): cuu(W, x, z, s, yaw)

# ── a · hiên nhà bà Sáu Men, chiều tối
W.zone('a')
W.room(.35, -.42, w=6.1, d=2.35, h=2.18, wall=('plaster', '#ffe6cc'), floor=('deck', '#fff0d8'), roof=('curvedtile', '#6cb4a0'), rtype='gable', rh=3.15, side=.5, posts='#f4d8ae', beam='#e8a878', ridge='#3f8a80'); ZB = -2.77+.04
W.box((.35, .40, ZB), (6.05, .72, .03), '#a8d4cc', 'trim'); W.box((.35, .78, ZB+.012), (6.08, .06, .05), CR, 'trim'); [W.box((-2.55+.36*k, .40, ZB+.018), (.03, .7, .012), '#7cb8b0', 'trim') for k in range(17)]
W.sign('Hiên nhà bà Sáu Men', (.35, 2.42, .02), 2.15, .34, bg=TE, edge='#2c6a68')
W.door(.95, ZB-.02, .82, 1.72, BL, arch=True, y=.05); W.window(-.38, 1.42, ZB-.02, .98, .82, glow=True); W.curtain(-.38, 1.42, ZB, .98, .82, '#f2a0a8'); W.flowerbox(-.38, .92, ZB+.1, .95)
W.shelf(-1.86, -2.55, 1.15, 1.42, .3, 3, fill='none', col='#f0cc94')
for j, y in enumerate((.11, .575, 1.045, 1.49)):
    for i in range(4): hu(-2.27+.273*i, y+.02, -2.54, 1.42, (CO, YE, '#6cb4d8', '#8cc88c', LI, '#f2a0b8')[(i*2+j*3) % 6])
W.clock(1.78, 1.72, ZB, .17, CO); W.picture(2.42, 1.62, ZB, .52, .42, 'hill', BL); W.picture(3.02, 1.42, ZB, .34, .42, 'flower', CO); W.wallshelf(2.45, 1.10, ZB, .95, 'jars')
# chõng tre xếp chăn, thùng xốp ủ sữa
W.box((2.62, .36, -2.32), (1.42, .08, .74), '#e2b480', 'wood', 'planks'); [W.box((2.62+a*.64, .18, -2.32+b*.3), (.08, .36, .08), '#c8925c', 'wood') for a in (-1, 1) for b in (-1, 1)]; W.block(2.62, -2.32, .74, .4); stack(2.95, .40, -2.36, .66, .56, 5); stack(2.22, .40, -2.36, .56, .5, 3, 5); quilt(2.62, .27, -1.935, 1.3, .28, 7, 2, 3)
W.table(-.35, -1.38, 1.85, .72, .54, col='#f6d8a8', leg='#4a94a8', id='ban'); rug2(W, .3, -.76, 3.2, .5, '#f2a08c', '#fff2dc', '#4a94a8')
W.mark('thungrac', -2.02, .05, -1.32); W.block(-2.02, -1.32, .2); W.mark('gia', 2.38, .05, -.86); stool(W, .95, -1.85, CO, .34)
wbasket(W, 1.35, -2.28, .19, .2, '#e2b06c') if False else None; yarn(1.48, .14, -2.36, .09, CO); yarn(1.70, .12, -2.28, .07, '#5a9cc0'); yarn(1.60, .25, -2.36, .08, YE)
jug(W, -1.12, .60, -1.5, 1.1, '#7ab8c8'); vz(W, .42, .60, -1.58, '#5a9cc0', '#ffd06c', 1.0)
for x in (-1.35, .35, 2.05): lampL(W, x, 1.80, -1.35, (CO, YE, '#5ab0c8')[int(x+2) % 3], .36); W.add(ell((x, 1.40, -1.35), .06, .06, .06), '#ffe6a4', 'glow')
hangpot(W, -2.35, 1.74, -.24, '#f29eb6'); hangpot(W, 3.05, 1.74, -.24, '#ffd85a'); bulbline(W, (-2.6, 2.10, -.30), (3.3, 2.10, -.30), 14, .20)
pt(W, -2.98, -.35, .21, .32, BL, fl='#fff0c0'); pt(W, 3.72, -.35, .22, .34, '#e8a878', fl='#f29eb6')
# trái: dây phơi chăn chắp vải, cối, bình sữa · phải: bò trong rào, giếng, chuồng
for x in (-6.35, -3.75): pole(x, -2.0, 1.72, '#e2b480'); W.box((x, 1.72, -2.0), (.34, .05, .05), '#e2b480', 'wood')
W.add([cap((-6.35, 1.72, -2.0), (-3.75, 1.72, -2.0), .012)], '#8e6656', res=.3); quilt(-5.62, 1.22, -2.0, 1.02, .92, 5, 4, 1); quilt(-4.42, 1.28, -2.0, .92, .80, 4, 4, 6, edge=CO); W.block(-5.0, -2.0, 1.4, .1)
for x, z in ((-3.55, -1.15), (-3.98, -1.3)): W.add(lathe([(.13, 0), (.145, .03), (.145, .32), (.08, .40), (.08, .45), (.1, .46), (.1, .49), (0, .5)], (x, 0, z)), STEEL, 'trim', res=.45); W.add([cyl((x, .15, z), (x, .19, z), .15, n=14)], CO, res=.7); W.block(x, z, .16)
W.bench(-5.2, -1.05, 1.1, BL); cushion(W, -5.45, .42, -1.0, YE, .16); cushion(W, -4.98, .42, -1.0, '#f27a6a', .16)
cow(W, 5.35, -1.75, 205, 1.05, '#b87c5c'); W.fence(4.0, -1.05, 7.1, -1.05, 'rail'); W.fence(4.0, -2.9, 7.1, -2.9, 'rail'); bale(W, 6.75, -2.2, s=.6, col='#ffe29a', strap='#c8863c'); bale(W, 6.6, -2.25, y=.44, s=.5, col='#ffe29a', strap='#c8863c')
W.house(-5.3, -5.2, w=3.1, d=2.7, wh=1.9, rh=3.5, wall=('clapboard', '#d8ecf0'), roof=('shingle', '#ec9a7c')); W.window(-5.95, 1.15, -5.2, .7, .8, glow=True, shutters=BL); W.door(-4.6, -5.2, .75, 1.5, CO, arch=True)
W.house(5.4, -6.2, w=3.2, d=2.8, wh=1.8, rh=3.3, axis='x', wall=('plaster', '#fff0d8'), roof=('shingle', '#7a9cc0')); W.window(4.8, 1.1, -6.2, .7, .75, glow=True, shutters=CO); W.door(6.1, -6.2, .8, 1.45, BL)
W.tree(-7.6, -3.4, 1.05, 'pine'); W.tree(-3.0, -5.6, 1.1); W.tree(3.4, -5.0, 1.05, 'pine'); W.tree(7.9, -3.4, 1.05); shr(W, -6.9, -1.2, .4, fl='#fff0f6'); shr(W, 4.25, -.45, .26, fl='#f8c0d0') if False else None; W.lamp(-3.2, -1.95, 1.75, BL) if False else None

# ── b · lều tròn trên thảo nguyên, cắt nửa trước như nhà búp bê
W.zone('b')
XC, ZC, RX, RZ, HW, HT, RC = -1.25, -.95, 2.62, 2.35, 1.52, 2.62, .36
A0, A1 = math.radians(-6), math.radians(186)
def wl(u, v, k=1.0): a = A0+(A1-A0)*u; return (XC+RX*k*math.cos(a), .02+HW*v, ZC-RZ*k*math.sin(a))
def rf(u, v, k=1.0, dy=0.0): a = A0+(A1-A0)*u; r = 1+v*(RC/RX-1); return (XC+RX*k*r*math.cos(a), HW+dy+(HT-HW)*v, ZC-RZ*k*r*math.sin(a))
CI = (XC, 1.0, ZC-.6); surf(wl, 40, 5, '#fff6e2', 'roofo', True, 'fabric', (14, 1.6), CI); surf(lambda u, v: wl(u, v, 1.035), 36, 2, '#fffaf0', 'roofo', False, None, None, CI)
surf(rf, 40, 4, '#fff2d8', 'roofo', True, None, None, CI); surf(lambda u, v: rf(u, v, 1.05, .05), 36, 3, lambda P, n: mix('#e8e0d8', '#fffdf8', ss(n[:, 1]*.5+n[:, 2]*.3-n[:, 0]*.4, -.2, .9)), 'roofo', False, None, None, CI)
def strip(p, q, w, col, prof='trim'):   # nan dẹt nối hai điểm trên vách, mặt quay vào trong
    p, q = np.array(p), np.array(q); d = (q-p)/np.linalg.norm(q-p); m = np.array(CI)-(p+q)/2; m[1] *= .3; n = m-d*np.dot(m, d); n /= np.linalg.norm(n); s = np.cross(d, n)*w; W.mesh([tuple(p-s), tuple(p+s), tuple(q+s), tuple(q-s)], [(0, 1, 2, 3)], col, prof, flip_to=tuple(n), bake=False)
for k in range(-6, 30):   # vách đan (khana)
    for sg in (1, -1):
        L_ = [(k/29+sg*j*.0345, .02+.96*j/5) for j in range(6)]; L_ = [(u, v) for u, v in L_ if -.001 <= u <= 1.001]
        for (u0, v0), (u1, v1) in zip(L_[:-1], L_[1:]): strip(wl(u0, v0, .985-.004*(sg > 0)), wl(u1, v1, .985-.004*(sg > 0)), .014, '#e8a064', 'roofo')
for k in range(27): u = (k+.5)/27; strip(rf(u, 0, .985), rf(u, .97, .985, -.02), .022, '#e8785c', 'roofo')   # đòn mái sơn đỏ cam
for v0, c in ((.985, BL),): [strip(wl(k/40, v0, .975), wl((k+1)/40, v0, .975), .045, c) for k in range(40)]
W.add([ring((XC, HT+.02, ZC-.02), RC*1.02, .055, n=22)], CO, 'trim', res=.45); W.add([cap((XC-RC, HT+.03, ZC), (XC+RC, HT+.03, ZC), .028), cap((XC, HT+.03, ZC-RC), (XC, HT+.03, ZC+RC), .028)], YE, 'trim', res=.4)
for u in (0, 1):   # mép cắt: nỉ trắng dày viền xanh
    q = [wl(u, 0, 1.017), wl(u, 1, 1.017), rf(u, .5, 1.025, .025), rf(u, 1, 1.025, .025)]; W.add(tube(q, .075), CR, 'trim', res=.5); W.add(tube([(a, b, c+.055) for a, b, c in q], .034), BL, 'trim', res=.4)
W.add([cyl((XC, .0, ZC-.6), (XC, .05, ZC-.6), 1)], CR, res=.2) if False else None
FL = [(XC, .05, ZC)]+[(XC+RX*math.cos(t), .05, ZC+(-RZ if math.sin(t) > 0 else .80)*abs(math.sin(t))) for t in np.linspace(0, 2*math.pi, 41)[:-1]]
W.mesh(FL, [(0, 1+k, 1+(k+1) % 40) for k in range(40)], '#ffe8c4', 'wood', 'planks', uvs=[(p[0]*.6, p[2]*.6) for p in FL], flip_to=(0, 1, 0)); W.deck(XC-RX*.9, XC+RX*.9, ZC-RZ, ZC+.55, .05); W.clear(XC-RX-.2, XC+RX+.1, ZC-RZ-.3, ZC+.95)
W.add([cap(FL[1+k], FL[1+(k+1) % 40], .045) for k in range(20, 40)], '#c8925c', 'wood', res=.35)
rug2(W, XC, -.62, 3.3, .78, '#5a9cc0', '#fff2dc', '#e8705c'); rug2(W, XC+.02, -1.75, 1.6, .8, '#f2a08c', '#fff2dc', '#4a94a8') if False else None
# trong lều: giường, rương sơn, bếp giữa lều, kệ xô, túi da
def ruong(x, z, w=.8, h=.42, d=.36, c=CO, y=.05):
    W.box((x, y+h/2, z), (w, h, d), c, 'trim', r=.02); W.box((x, y+h/2, z+d/2+.006), (w*.86, h*.72, .012), YE, 'trim'); W.box((x, y+h/2, z+d/2+.012), (w*.78, h*.58, .012), BL, 'trim'); W.add([hoop((x+q*w*.2, y+h/2, z+d/2+.024), h*.17, .011, 'z', 12, 3) for q in (-1, 1)]+[ell((x+q*w*.2, y+h/2, z+d/2+.022), h*.07, h*.07, .01) for q in (-1, 1)], '#ffe6a4', 'trim', res=.35); W.block(x, z, w/2, d/2)
ruong(XC-.52, -2.92); ruong(XC+.42, -2.95, .84, .42, .36, '#e88a4c'); ruong(XC-.48, -2.98, .6, .3, .3, '#e88a4c', .47); W.picture(XC+.36, .72, -2.98, .34, .28, 'hill', YE); [W.add([ell((XC+.12+.14*k, .52, -2.8), .045, .04, .045)], (YE, '#5a9cc0', CO)[k], res=.4) for k in range(3)]; bowl(W, XC+.66, .47, -2.86, .1, '#5fa4c8', '#fffdf6')
def giuong(x, z, yaw, c): W.box((x, .22, z), (1.22, .30, .56), '#e8a064', 'trim', rot=(0, yaw, 0)); W.box((x, .40, z), (1.16, .10, .52), c, 'trim', rot=(0, yaw, 0), r=.04); W.block(x, z, .5, .4)
giuong(XC-1.75, -1.85, 62, BL); W.add([ell((XC-1.95, .53, -2.2), .2, .1, .16)], CO, res=.4); giuong(XC+1.62, -2.15, -55, '#5ab0a8'); W.add([ell((XC+1.40, .53, -2.42), .2, .1, .16)], YE, res=.4)
SX, SZ = XC+.55, -1.95; W.add(lathe([(.23, 0), (.25, .05), (.25, .40), (.27, .42), (.27, .46), (0, .46)], (SX, .10, SZ), n=20), '#5a86a8', 'trim', res=.6); W.box((SX, .32, SZ+.25), (.22, .17, .03), '#ffb04c', 'glow'); W.box((SX, .32, SZ+.262), (.26, .03, .03), '#3f6484', 'trim'); W.cyl((SX+.06, .55, SZ-.06), .05, 2.3, '#7ca0bc', prof='trim', res=.4); W.add(lathe([(.10, 0), (.17, .08), (.18, .17), (.165, .17), (0, .13)], (SX-.02, .56, SZ+.04), n=18), COP, 'trim', res=.5); W.block(SX, SZ, .28)
[pail(XC-1.30+.0*k, .05, -2.62, 1.1) for k in range(1)]; W.add([ell((XC-1.12, .92, -2.70), .13, .22, .06), cap((XC-1.12, 1.08, -2.70), (XC-1.10, 1.30, -2.74), .035, .02)], '#c88a5c', res=.5); W.add([ring((XC-1.12, .92, -2.65), .08, .012, axis='z', n=14)], YE, res=.35)   # túi da đựng sữa
W.add([ell((XC+1.15, 1.02, -2.86), .11, .11, .02)], YE, res=.4)
for x, c in ((XC-.95, CO), (XC+1.0, BL)): W.add([cap((x, 1.38, -2.75), (x, .98, -2.75), .07, .05)], c, res=.35) if False else None
# cửa lều cuốn sang, bàn thấp chỗ ấm / chỗ lạnh
XW, XL = -.05, 2.35
def be(x, z, c, y=0): W.box((x, y+.17, z), (.74, .30, .52), c, 'trim', r=.03); W.box((x, y+.34, z), (.86, .05, .62), '#ffe8c4', 'wood', r=.02); W.block(x, z, .44, .32)
be(XW, -.62, '#f0945c', .03); W.mark('am', XW, .395, -.62); be(XL, -.62, '#5a9cc0'); W.mark('lanh', XL, .365, -.62)
W.box((1.15, .17, -.62), (.52, .30, .44), '#ffd06c', 'trim', r=.03); W.box((1.15, .34, -.62), (.68, .05, .54), '#ffe8c4', 'wood', r=.02); W.block(1.15, -.62, .35, .28); W.mark('giua', 1.15, .365, -.62)
W.sign('Chỗ ấm', (XW, .20, -.345), .58, .19, bg='#d8703c', edge='#b0502c'); W.sign('Gió lạnh', (XL, .17, -.345), .62, .19, bg=BL, edge='#2c6488')
W.mark('cau', (XW+XL)/2, 0, -1.02); W.block(XW, -1.02, .06); W.block(XL, -1.02, .06)
# ngoài lều: cột dải lụa, cọc ngựa, đàn cừu, bình sữa, lều hàng xóm
pole(3.55, -1.35, 2.35, '#f4d8ae'); W.add([ring((3.55, 2.30, -1.35), .06, .03, n=10)], YE, res=.35); W.mark('gio', 3.55, 2.12, -1.35)
for x in (4.35, 6.15): pole(x, -1.75, 1.0, '#c8925c', .05)
W.add([cap((4.35, .92, -1.75), (6.15, .92, -1.75), .028)], '#c8925c', res=.35); horse(W, 5.25, -2.35, 0, 12, .95); W.block(5.25, -1.9, .95, .2); sheep(4.5, -.75, 200, 1.0); sheep(5.45, -.95, 160, .9); sheep(6.4, -.8, 20, 1.0); sheep(4.25, -3.3, 30, 1.0); sheep(4.6, -4.3, 170, 1.0)
ger(5.6, -5.6, 1.15); ger(-5.9, -4.6, 1.25, TE, BL); ger(9.0, -9.5, 1.2, CO, BL) if False else None
for k in range(2): pail(-4.62-.42*k, 0, -1.15-.1*k, 1.25, ('#d8a468', '#e2b480')[k]); W.block(-4.62-.42*k, -1.15-.1*k, .2)
W.fence(-7.2, -1.9, -4.35, -1.9, 'rail'); sheep(-5.7, -2.6, 15, 1.0); sheep(-6.6, -3.0, 170, .95); W.sign('Lều bà Sarnai', (XC, 2.24, -.66), 1.35, .32, bg=BL, edge='#2c6488'); logs(W, 1.95, -2.35, .8, 3, .075, .4); W.tree(-7.6, -5.8, 1.0, 'pine'); W.tree(3.2, -7.6, 1.1, 'pine'); W.tree(8.0, -5.0, 1.0, 'pine')

# ── c · giọt sữa rơi từ chiếc gáo khổng lồ
W.zone('c')
W.paving(-3.5, 3.5, -2.9, -.06, 'floortile', '#f6efe0'); W.cyl((0, 0, -1.55), 1.36, .10, '#5a9cc0', prof='stone', res=1.0); YP = plinth(W, 0, -1.55, 1.18, .22, '#fff4e0', CO); W.mark('giot', 0, YP, -1.55); W.block(0, -1.55, 1.2, 1.0)
# gáo gỗ trên hai cột
pole(2.75, -2.55, 2.95, '#e2b480', .08); pole(1.95, -2.75, 2.95, '#e2b480', .08); W.add([cap((1.85, 2.95, -2.65), (2.9, 2.95, -2.65), .06)], CO, 'trim', res=.45)
W.add([cap((.55, 2.93, -2.3), (3.75, 3.10, -2.62), .062, .075)], '#c8925c', 'wood', res=.55); W.add([ell((3.80, 3.10, -2.62), .12, .12, .12)], BL, 'trim', res=.45)
W.add(lathe(curve([(0, -.34), (.30, -.28), (.50, -.05), (.56, .14), (.52, .15), (.44, -.02), (.2, -.2), (0, -.22)], 4), (.05, 2.98, -2.3), n=22), lambda P, n: mix('#b8784c', '#f0c48c', ss(n[:, 1]*.3+n[:, 2]*.6-n[:, 0]*.3, -.5, .9)), 'wood', res=.7); W.add([ring((.05, 3.12, -2.3), .54, .035, n=26)], BL, 'trim', res=.45); W.add([cyl((.05, 3.02, -2.3), (.05, 3.08, -2.3), .49, n=26)], '#fffdf6', 'trim', res=.7)
W.add([cap((-.42, 2.98, -1.98), (-.40, 2.72, -1.98), .045, .03), ell((-.40, 2.66, -1.98), .05, .075, .05)], '#fffdf6', 'trim', res=.45) if False else None
W.sign('Bên trong giọt sữa', (1.36, 3.19, -2.36), 1.36, .32, bg=BL, edge='#2c6488')
for x, c in ((-3.6, (CO, YE)), (3.6, ('#5a9cc0', '#a8dcf0'))): flagpole(W, x, -2.4, 2.45, c)
W.bunting((-3.6, 2.35, -2.4), (-.55, 2.95, -2.4), 9, .28); W.bunting((2.0, 2.85, -2.7), (3.6, 2.35, -2.4), 5, .12)
[pail(x, 0, z, 1.7, c) for x, z, c in ((2.95, -1.55, '#d8a468'), (3.55, -1.35, '#e8a064'))]; [W.block(x, z, .28) for x, z in ((2.95, -1.55), (3.55, -1.35))]
W.bench(-5.3, -1.2, 1.25, BL); W.bench(5.5, -1.2, 1.25, CO); pt(W, -4.35, -.45, .2, .32, '#e8a878', fl='#ffd85a'); pt(W, 4.45, -.45, .2, .32, BL, fl='#f29eb6'); W.fence(-7.0, -2.3, -3.9, -2.3, 'rail'); W.fence(4.0, -2.3, 7.0, -2.3, 'rail')
ger(-5.7, -5.4, 1.15, BL, CO); ger(6.0, -5.9, 1.15, TE, '#e88a4c'); horse(W, -4.6, -3.1, 0, -14, .9, '#e8c090', '#fff0d8'); sheep(4.8, -3.2, 25, 1.0); sheep(5.9, -3.4, 165, .95); sheep(-6.4, -2.95, 10, .95); W.tree(-2.9, -6.2, 1.1, 'pine'); W.tree(3.1, -6.0, 1.05, 'pine'); W.tree(-8.0, -4.0, 1.0, 'pine'); W.tree(8.0, -3.6, 1.0)
W.zone('all', 0); W.orchard(n=4); forest_dry(W, .42, ('pine', 'round')); W.mountains('alps')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
