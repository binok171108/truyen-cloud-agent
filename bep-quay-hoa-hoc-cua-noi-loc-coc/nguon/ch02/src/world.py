import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch02', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=2, path='cobble', theme_over=dict(beach=1)); W_init(W)
CR, BL, TE, CO, YE, MI = '#fffaf0', '#3c80a6', '#458a88', '#f0826c', '#f6c04c', '#d2ecdf'
def duu(x, z, r=1.4, y=1.98, h=.5, c0=CO, c1=CR, n=12, pole=True, y0=0):   # dù sọc
    P = [(x+math.cos(2*math.pi*k/n)*r, y, z+math.sin(2*math.pi*k/n)*r) for k in range(n)]; M = [(x+math.cos(2*math.pi*k/n)*r*.55, y+h*.62, z+math.sin(2*math.pi*k/n)*r*.55) for k in range(n)]; T = (x, y+h, z)
    for k in range(n):
        q = (k+1) % n; c = (c0, c1)[k % 2]; a = 2*math.pi*(k+.5)/n; o = (math.cos(a)*.5, 1, math.sin(a)*.5); d = [(p[0], p[1]-.13, p[2]) for p in (P[k], P[q])]
        W.mesh([P[k], P[q], M[q], M[k], T], [(0,1,2,3), (3,2,4)], c, 'trim', flip_to=o, bake=False); W.mesh([(p[0], p[1]-.015, p[2]) for p in (P[k], P[q], M[q], M[k], T)], [(0,1,2,3), (3,2,4)], mx(c, '#c89a9a', .22), 'trim', flip_to=(0,-1,0), bake=False)
        W.mesh([P[k], P[q], d[1], d[0]], [(0,1,2,3)], c, 'trim', flip_to=(math.cos(a),0,math.sin(a)), bake=False)
        if math.sin(a) < 0: W.mesh([P[k], P[q], d[1], d[0]], [(0,1,2,3)], mx(c, '#c89a9a', .22), 'trim', flip_to=(-math.cos(a),0,-math.sin(a)), bake=False)
    if pole: W.cyl((x, y0, z), .035, y+h-y0, CR, prof='trim', res=.35)
    W.ball((x, y+h+.05, z), .06, YE, res=.35)
def cone(x, y, z, c='#f7a8b8', s=1.0): W.add([cyl((x, y, z), (x, y+.17*s, z), .008*s, .055*s)], '#e2aa62', res=.4); W.add([ball((x, y+.21*s, z), .068*s)], c, res=.42)
def dablock(x, y, z, w=.5, h=.34, d=.42, yaw=0): W.add([box((0, h/2, 0), w/2, h/2, d/2, .02)], lambda P, n: mix('#8fcbe6', '#f2fcff', ss(n[:, 1]*.75+n[:, 2]*.1+nz3(P, 5)*.35, -.35, .8)), at=(x, y, z), yaw=yaw)
def rom(x, z, r=.2, h=.06, y=None, n=5):   # rơm khô vàng nhạt: vài lọn dẹt và cọng chìa ra
    y = W._floor(x, z) if y is None else y; q = random.Random(int(x*97+z*31+y*13)); c = lambda P, n_: mix('#d9ae58', '#fff0b2', ss(nz3(P*np.array([1, .4, 1]), 30, 3)*.7+n_[:, 1]*.55, -.5, .9))
    W.add([ell((x+q.uniform(-.55, .55)*r, y+h*q.uniform(.25, .7), z+q.uniform(-.4, .4)*r), r*q.uniform(.45, .7), h*.55, r*q.uniform(.28, .42), (q.uniform(-10, 10), q.uniform(0, 180), q.uniform(-12, 12))) for _ in range(n)], c, res=.3)
    for _ in range(7): a = q.uniform(0, 6.28); L = r*q.uniform(.9, 1.25); W.add([rod((x, y+h*.6, z), (x+L*math.cos(a), y+h*q.uniform(.1, 1.5), z+L*.8*math.sin(a)), .009, m=3)], '#f4d88a', res=.2)
# ── a · xe kem trên quảng trường nhỏ bên biển
W.zone('a')
W.water(-9.5, 6.2, -86, -5.0, y=-.16, shore=1.3); W.paving(-6.3, 6.3, -3.9, -.05, 'paving', '#fff0d8')
# xe kem: thùng xe sọc, bánh xe lớn, dù to
QX, QZ, QH = -.35, -1.15, .66
W.box((QX, .42, QZ), (2.5, .42, .74), CR, 'trim'); [W.box((QX-1.25+2.5*(k+.5)/11, .42, QZ+.376), (2.5/22, .42, .012), '#5fb0c8', 'trim') for k in range(11)]; W.box((QX, QH-.025, QZ), (2.66, .05, .86), '#f4d6a4', 'trim'); W.box((QX, .2, QZ), (2.3, .06, .6), BL, 'trim')
for s in (-1, 1): W.add([ring((QX+s*.8, .26, QZ+.42), .235, .034, axis='z', n=22), cyl((QX+s*.8, .26, QZ+.39), (QX+s*.8, .26, QZ+.46), .055, n=12)], CO, res=.5); W.add(spokes((QX+s*.8, .26, QZ+.42), .22, 8, .013), YE)
W.block(QX, QZ, 1.33, .42); W.mark('quay', QX, QH, QZ); W.clear(-1.8, 1.1, -1.7, -.6)
duu(QX, -2.0, 1.55, 2.0, .5); W.box((QX, .11, -1.95), (2.2, .22, .62), '#e2b480', 'wood'); W.deck(QX-1.1, QX+1.1, -2.26, -1.64, .22); W.add([cap((QX+1.33, .56, QZ-.2), (QX+1.62, .72, QZ-.2), .025), cap((QX+1.33, .56, QZ+.2), (QX+1.62, .72, QZ+.2), .025), cap((QX+1.62, .72, QZ-.26), (QX+1.62, .72, QZ+.26), .03)], '#a8704a', res=.4)
W.box((QX-.98, QH+.05, QZ-.2), (.44, .1, .2), BL, 'trim'); [cone(QX-1.12+k*.14, QH+.02, QZ-.2, c, 1.25) for k, c in enumerate(('#f7a8b8', '#fff2d0', '#9ed8b8'))]   # ốc quế mẫu
W.add([cyl((QX+1.06, QH, QZ-.18), (QX+1.06, QH+.2, QZ-.18), .13, .15)], '#8fb8cc', res=.6); [dablock(QX+1.06+dx, QH+.15+dy, QZ-.18+dz, .1, .1, .1, a) for dx, dy, dz, a in ((-.06, 0, .03, 20), (.06, .01, .02, 60), (0, .02, -.06, 40), (0, .07, .02, 10))]   # xô đá
jars(W, QX-.58, QH, QZ-.24, ('#f2b84c', '#e87a5c', '#8cc26c')); W.sign('Kem cô Sương', (QX, 2.80, -1.96), 1.5, .3, bg='#4a94b0', edge='#2f6c88')
# tủ lạnh hỏng đứng cạnh xe
fridge(W, 1.52, -2.0, '#8fd0d4', h=1.35, w=.66, d=.5); W.add([box((0, 0, 0), .15, .022, .008, .004, (0, 0, a)) for a in (45, -45)], CO, at=(1.52, .86, -1.72), res=.5); W.block(1.52, -2.0, .36, .3)
# tiệm, bàn dù, ghế
W.house(-4.35, -2.3, w=2.6, d=2.6, wh=2.15, rh=3.5, wall=('clapboard', '#ffd9c8'), roof=('tiles', '#5a9cb4'), ridge='#3f7c98', chimney=None); W.door(-4.95, -2.3, .8, 1.6, TE, arch=True); W.window(-3.85, 1.15, -2.3, .85, .8, shutters=None, flowers=True); W.awning(-3.85, 1.92, -2.28, 1.25, .55, CO, CR, .2, 7); W.add([cyl((-4.35, 2.75, -2.3), (-4.35, 2.75, -2.25), .22, n=16)], CR, res=.7); cone(-4.35, 2.58, -2.2, '#f7a8b8', 1.4)
W.table(-3.0, -1.0, .8, .8, .5, col=CR, leg='#5a9cb4', round_=True); duu(-3.0, -1.0, .85, 1.62, .32, '#5fb0c8', CR, 10); stool(W, -3.62, -.85, CO, .32); stool(W, -2.42, -1.35, YE, .32); W.add([cyl((-3.0, .5, -.85), (-3.0, .6, -.85), .05, .065)], '#8cd0e0', res=.4); vz(W, -3.2, .5, -1.0, '#f0826c', '#ffd85a', .8)
W.mark('gia', 2.42, .02, -.62); W.lamp(3.5, -1.5, 2.1, '#3c80a6'); W.bench(4.35, -1.5, 1.2, '#4a90b0'); pt(W, 3.42, -.75, .2, .32, '#4a88a6', fl='#ffd85a'); pt(W, 5.25, -1.35, .2, .3, '#e8a878', fl='#f29eb6')
W.bunting((-3.05, 2.05, -2.0), (QX-.5, 2.34, -1.9), 8, .22); W.bunting((QX+.5, 2.34, -1.9), (3.5, 2.2, -1.5), 9, .22)
W.fence(-2.9, -3.75, 6.0, -3.75, 'rope'); lifering(W, 2.55, .34, -3.62, .18); lifering(W, -1.75, .34, -3.62, .18, '#3c80a6')
fishboat(W, -.9, -9.2, -.18, 2.4, '#3f86b8', '#e8604c', 8); fishboat(W, 4.6, -10.5, -.2, 2.6, '#4aa08c', '#f2b43c', -12); sailship(W, 1.9, -15.5, -.2, 1.0, '#7a5a58', '#fff6e2', 14); basketboat(W, 2.9, -6.9, -.2, .55); buoy(W, 1.1, -6.2, -.18, .8)
palm(W, -6.0, -1.9, 1.05); palm(W, 5.9, -2.7, 1.1); palm(W, -2.35, -4.3, .9); palm(W, 3.9, -4.2, .95); shr(W, 6.3, -1.5, .45, fl='#f8c0d0')
# ── b · kho đá gỗ ngày xưa của bác Đông
W.zone('b')
W.paving(-3.0, 3.2, -1.0, -.05, 'planks', '#f4dcb4', .01)
W.room(.1, -.75, w=5.0, d=2.6, h=2.2, wall=('clapboard', '#cdeaf2'), floor=('deck', '#f4e8d0'), roof=('shingle', '#5a9cb4'), rtype='gable', rh=3.7, side=.6, posts='#c4e0ea', beam='#4a88a6', ridge='#3f7c98', back_window=[(0, 1.62, .7, .5)]); ZK = -3.35+.04
W.add([cyl((.1, 2.9, -.72), (.1, 2.9, -.68), .3, n=20)], CR, res=.7); snow = [cap((.1-.2*math.cos(a), 2.9-.2*math.sin(a), -.665), (.1+.2*math.cos(a), 2.9+.2*math.sin(a), -.665), .018) for a in (math.pi/6, math.pi/2, math.pi*5/6)]; W.add(snow, BL, res=.35)
W.sign('Kho đá bác Đông', (.1, 2.34, -.62), 1.9, .32, bg='#4a88a6', edge='#2f6c88')
def da_dong(x, z, rows, dx=.54, h=.33, y=.05):   # đống đá khối vùi rơm
    for j, n in enumerate(rows):
        for i in range(n): dablock(x+(i-(n-1)/2)*dx, y+j*(h+.02), z, .5, h, .46, (i*7+j*5) % 9-4)
    w = rows[0]*dx; [rom(x+(k/3-.5)*w*1.08, z+.27, .2, .085, y) for k in range(4)]; [rom(x+(k-(n-1)/2)*dx*.9, z+.02, .2, .055, y+len(rows)*(h+.02)-.03) for n in (rows[-1],) for k in range(n)]
da_dong(-1.55, -2.72, (3, 3, 2)); da_dong(1.75, -2.72, (3, 3, 2)); W.block(-1.55, -2.72, .85, .35); W.block(1.75, -2.72, .85, .35)
rom(.1, -2.95, .5, .16); dablock(.1, .16, -2.95, .5, .34, .42, 12); rom(-.45, -2.6, .25, .08); rom(.75, -2.62, .25, .08)
# đồ nghề treo tường: cưa đá, kẹp sắt, đèn bão, áo ấm, xẻng
W.add([extr([(-.5, .05), (.5, .1), (.5, .0)]+[(.5-k*.1, (-.06 if k % 2 else -.01)) for k in range(1, 11)], .02, (-1.15, 1.72, ZK+.03))], STEEL, res=.5); W.add([ring((-1.76, 1.79, ZK+.04), .08, .024, axis='z', n=12)], '#a8704a', res=.5)
W.add(tube([(1.0-.13, 1.42, ZK+.05), (1.0-.17, 1.58, ZK+.05), (1.0, 1.74, ZK+.05), (1.0+.1, 1.92, ZK+.05)], .018)+tube([(1.0+.13, 1.42, ZK+.05), (1.0+.17, 1.58, ZK+.05), (1.0, 1.74, ZK+.05), (1.0-.1, 1.92, ZK+.05)], .018), '#5a7088', res=.4)
W.picture(1.75, 1.66, ZK, .5, .4, 'hill'); W.lantern(-2.05, 1.5, -1.25, .1, YE); W.lantern(2.25, 1.5, -1.25, .1, YE); W.clock(-.62, 1.66, ZK, .13, CO)
[W.box((-2.28, .35+k*.26, -2.2-.05*k), (.05, .04, .34), '#c49464', 'wood') for k in range(6)]; W.add([cap((-2.28, .05, -2.02), (-2.28, 1.95, -2.34), .026), cap((-2.28, .05, -2.36), (-2.28, 1.95, -2.7), .026)], '#c49464', res=.4)   # thang gỗ
W.box((.1, .16, -2.13), (1.3, .22, .5), '#c49464', 'wood'); W.deck(-.55, .75, -2.38, -1.88, .27)
W.table(.1, -1.3, 2.2, .95, .54, col='#f0cfa0', leg='#5a9cb0', id='banda')
def nhan(text, c, w, h, bg='#fffaf0', fg='#2f6c88'): W.signs.append((text, w, h, bg, fg, bg)); ob = W.mesh([(c[0]+px, c[1]+py, c[2]) for px, py in ((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))], [(0,1,2,3)], '#ffffff', 'prop', 'signs', uvs=[(0,0),(1,0),(1,1),(0,1)], flip_to=(0,0,1), bake=False); ob['sign'] = len(W.signs)-1
nhan('Muối', (.1-.90, .54+.108, -1.3+.12+.118), .135, .085)
W.barrel(-1.95, -1.25, .22, .5, '#d8a468'); W.add([ell((-1.95, .56, -1.25), .19, .06, .19)], '#ffe0a0', res=.45)   # thùng mùn cưa
W.crate(2.05, -1.35, .42, col='#e2b886'); W.add([cap((2.05+s*.07, .5, -1.35), (2.05+s*.07, .62, -1.35), .05, .06) for s in (-1, 1)], CO, res=.45)   # găng
# ngoài kho: xe trượt chở đá, hàng rào, ròng rọc, suối nhỏ cho nước tan
def sled(x, z): 
    W.add(sum([tube([(x-.75, .06, z+s*.2), (x+.55, .06, z+s*.2), (x+.75, .14, z+s*.2), (x+.8, .3, z+s*.2)], .03) for s in (-1, 1)], []), '#c86a50', res=.4); W.box((x-.05, .2, z), (1.25, .05, .5), '#e2b480', 'wood'); [W.box((x+q, .13, z), (.06, .12, .44), '#a8704a', 'wood') for q in (-.5, .4)]; W.block(x, z, .8, .28); W.clear(x-.8, x+.8, z-.3, z+.3)
sled(-3.75, -1.15); dablock(-4.05, .23, -1.15, .5, .34, .42, 4); dablock(-3.52, .23, -1.15, .5, .34, .42, -5); dablock(-3.8, .58, -1.15, .48, .32, .4, 8); rom(-3.8, -.92, .3, .05, .22)
W.water(3.35, 6.6, -6.4, -1.7, y=-.12, shore=.9); W.pier(3.5, 4.4, -3.6, -1.35, y=.08); reeds(W, 5.1, -1.35, 9, .6); reeds(W, 6.0, -1.25, 9, .7); reeds(W, 3.3, -1.75, 7, .5); W.add([extr([(-.42, .05), (.42, .1), (.42, .0)]+[(.42-k*.084, (-.05 if k % 2 else -.01)) for k in range(1, 11)], .02, (3.95, .55, -2.4), (0, 0, 78))], STEEL, res=.5)
W.sign('Hồ nhỏ', (4.05, .62, -.8), .85, .28, bg='#4a94b0', edge='#2f6c88', post=True); W.fence(-6.4, -2.0, -4.8, -2.0, 'rail'); W.bench(-5.4, -1.2, 1.1, '#5a86ba'); pt(W, -2.95, -.6, .2, .32, '#4a88a6', fl='#f29eb6'); pt(W, 3.0, -.55, .2, .3, '#e8a878', fl='#ffd85a')
W.house(-5.2, -4.9, w=3.0, d=2.8, wh=2.2, rh=3.7, axis='x', wall=('plaster', '#fff0d0'), roof=('tiles', '#f0907c')); W.window(-5.8, 1.25, -4.9, .7, .8, shutters=TE); W.door(-4.6, -4.9, .8, 1.6, BL, arch=True)
W.house(5.9, -8.0, w=3.0, d=2.8, wh=2.2, rh=3.7, wall=('clapboard', '#ffe2b0'), roof=('slate', '#8c9cc0')); W.window(5.3, 1.25, -8.0, .7, .8); W.door(6.5, -8.0, .8, 1.6, CO); None
W.tree(-3.3, -4.3, 1.1); W.tree(3.2, -5.0, 1.05); W.tree(-7.2, -3.0, 1.05); shr(W, -6.6, -1.4, .4, fl='#ffd85a')
# ── c · hồ cạn có viên đá khổng lồ
W.zone('c')
W.paving(-3.9, 3.9, -3.3, -.05, 'floortile', '#e6f2ee')
def ovl(z0, rx, rz, y, col, n=40, prof='stone'): W.mesh([(0, y, z0)]+[(rx*math.cos(2*math.pi*k/n), y, z0+rz*math.sin(2*math.pi*k/n)) for k in range(n)], [(0, 1+(k+1) % n, 1+k) for k in range(n)], col, prof, flip_to=(0, 1, 0))
ovl(-1.5, 2.95, 1.12, .035, '#8fd4e4'); ovl(-1.5, 2.75, 1.0, .04, '#bfe8f0'); W.add([tube([(2.95*math.cos(2*math.pi*k/36), .09, -1.5+1.12*math.sin(2*math.pi*k/36)) for k in range(37)], .1)], CR, 'stone', res=.5); W.clear(-3.0, 3.0, -2.7, -.3); W.block(0, -1.5, 1.92, .72)
W.box((0, .12, -1.5), (3.7, .17, .8), '#fff4e0', 'stone', r=.05); W.box((0, .215, -1.5), (3.78, .035, .88), '#4a94b0', 'trim'); W.mark('be', 0, .235, -1.5)
# khung lục giác to phía sau: cửa sổ nhìn vào viên đá
HX = [(-.52+1.42*math.sin(k*math.pi/3), 1.13+1.42*math.cos(k*math.pi/3)) for k in range(6)]
W.mesh([(x, y, -2.52) for x, y in HX], [tuple(range(6))], '#3c80a6', 'trim', flip_to=(0, 0, 1), bake=False); W.mesh([(-.52+(x+.52)*.93, 1.13+(y-1.13)*.93, -2.515) for x, y in HX], [tuple(range(6))], '#4a90b4', 'trim', flip_to=(0, 0, 1), bake=False)
W.add([cap((*HX[k], -2.5), (*HX[(k+1) % 6], -2.5), .085) for k in range(6)], CR, 'trim', res=.5); W.add([ball((*p, -2.5), .15) for p in HX], '#8fd0e8', 'trim', res=.5); W.block(-.52, -2.55, 1.2, .15)
for x, z, c in ((-3.6, -2.7, (CO, YE)), (3.6, -2.7, ('#5a9cc0', '#a8dc8c'))): flagpole(W, x, z, 2.4, c)
for s in (-1, 1): W.bench(s*4.9, -1.35, 1.2, '#4a90b0'); pt(W, s*3.75, -.55, .2, .32, ('#e8a878', '#4a88a6')[s > 0], fl=('#ffd85a', '#f29eb6')[s > 0]); palm(W, s*5.9, -2.4, 1.05); W.fence(s*4.1, -2.2, s*6.4, -2.2, 'hedge')
W.water(-9, 9, -30, -7.6, y=-.16, shore=1.6); fishboat(W, -4.4, -11.5, -.18, 2.4, '#3f86b8', '#e8604c', 12)
gazebo(W, 4.6, -4.9, 1.1, 1.9, '#5f94b8'); W.house(-5.6, -4.6, w=2.9, d=2.6, wh=2.2, rh=3.6, wall=('clapboard', '#d8eef0'), roof=('tiles', '#f0907c')); W.window(-6.1, 1.25, -4.6, .7, .8, shutters=BL); W.door(-4.95, -4.6, .8, 1.6, YE, arch=True)
W.add([lathe([(.62,0), (.53,.8), (.50,1.34), (.46,1.95), (.43,2.45), (.42,2.6), (.5,2.72), (.3,2.75), (.3,3.15), (.36,3.2), (0,3.62)])], lambda P, n: np.where(((P[:,1] > .75) & (P[:,1] < 1.4) | (P[:,1] > 1.9) & (P[:,1] < 2.5) | (P[:,1] > 3.18))[:,None], hexrgb('#e8705c'), np.where(((P[:,1] > 2.74) & (P[:,1] < 3.17))[:,None], hexrgb('#a8dcf0'), hexrgb('#fffaf0'))), at=(2.75, 0, -6.2), res=.7); W.clear(2.1, 3.4, -6.9, -5.5)
shr(W, -4.2, -3.2, .42, fl='#f29eb6'); shr(W, 6.9, -1.3, .42, fl='#ffd85a'); W.tree(-7.4, -3.4, 1.05)
W.sign('Đá', (-1.66, 1.72, -1.49), .42, .22, bg='#4a94b0', edge='#2f6c88'); W.sign('Sữa', (1.72, 1.72, -1.49), .46, .22, bg='#5a9cb4', edge='#3c7c98')
W.zone('all', 0); W.orchard(n=5); forest_dry(W, .7); W.mountains('soft', amp=.8)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
