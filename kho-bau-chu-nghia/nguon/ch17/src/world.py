# Chương 17 · Thất bại là mẹ thành công.  a: bãi cỏ cuối sân bóng chày: bảng điểm gỗ, khán đài nhỏ, mái chờ, mô cỏ mềm (x -12) · b: băng ghế xanh của Bác Cú dưới cây lớn, kho bóng, bàn nước, ao nhỏ (x 0) · c: đồi thả diều: cối xay gió, chong chóng, giá diều (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
S1 = lambda v, a, b: float(ss(np.array([v]), a, b)[0])
def dat(x, z, y):      # sân bóng dốc thoải lên phía xa để thấy rõ vạch sân; đồi diều ở khu c
    y += (1-S1(abs(x+12), 6.5, 11)) * .085 * min(max(0, -z-3.2), 12)
    for cx, cz, r, h in ((9.2,-8.0,3.6,1.35), (15.8,-9.0,4.2,1.7), (12.4,-12.5,4.5,2.0)): y += h*math.exp(-((x-cx)**2+((z-cz)*1.1)**2)/(r*r*.62))*S1(-z, 3.2, 5.5)
    return y
W = World('/home/user/book/ch17', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=171, path='board', ground=dat, theme_over=dict(leaf=['#3a9a70', '#62b45c', '#96cc5c', '#c8e684'], flowers=dict(butter=1.0, pink=.9, daisy=1.5, blue=.9)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR, PK, RE = '#fffaf0', '#3c80a6', '#3f8f8c', '#e87a64', '#f2b84c', '#a8785c', '#f285ac', '#dc5048'
H = lambda x, z: W.h(W.x0+x, z)
def trai(poly, col, dy, n=1):      # mảnh phẳng trải theo mặt đất: lưới tứ giác (x0,z0)-(x1,z1) có cạnh xiên được
    (ax,az), (bx,bz), (cx,cz), (dx,dz) = poly; V_, F_ = [], []; m = max(2, int(max(math.hypot(dx-ax, dz-az), math.hypot(cx-bx, cz-bz))/.75)+1)
    for i in range(m+1):
        t = i/m
        for j in range(n+1): u = j/n; x = (ax+(bx-ax)*u)*(1-t)+(dx+(cx-dx)*u)*t; z = (az+(bz-az)*u)*(1-t)+(dz+(cz-dz)*u)*t; V_.append((x, H(x,z)+dy, z))
    for i in range(m):
        for j in range(n): a = i*(n+1)+j; F_.append((a, a+1, a+n+2, a+n+1))
    W.mesh(V_, F_, col, 'prop', flip_to=(0,1,0))
def tron(cx, cz, rx, rz, col, dy, n=26, nr=4):
    V_ = [(cx, H(cx,cz)+dy, cz)]; F_ = []
    for k in range(1, nr+1):
        for i in range(n): a = 2*math.pi*i/n; x, z = cx+rx*k/nr*math.cos(a), cz+rz*k/nr*math.sin(a); V_.append((x, H(x,z)+dy, z))
    for i in range(n): F_.append((0, 1+i, 1+(i+1)%n))
    for k in range(1, nr):
        for i in range(n): a = 1+(k-1)*n; b = 1+k*n; F_.append((a+i, b+i, b+(i+1)%n, a+(i+1)%n))
    W.mesh(V_, F_, col, 'prop', flip_to=(0,1,0))
def bong(x, y, z, r=.065): W.ball((x,y+r,z), r, '#fffdf6', res=.5); W.add([ring((x-r*.62,y+r,z+r*.30), r*.70, r*.07, axis='x', n=14)], RE, res=.3)
def chay(x0, y0, x1, y1, z, z1=None, col='#d8a468'): W.add([cap((x0,y0,z), (x1,y1,z if z1 is None else z1), .017, .036)], col, 'wood', res=.4)      # gậy bóng chày
def dieu(x, y, z, s, c0, c1, tilt=0, lean=0, tail=5, prof='prop', day=None):      # con diều tĩnh, mỗi con một màu
    a = math.radians(tilt); R = lambda p, q, d=0: (x+(p*math.cos(a)-q*math.sin(a))*s, y+(p*math.sin(a)+q*math.cos(a))*s*math.cos(math.radians(lean)), z+d-q*s*math.sin(math.radians(lean)))
    T, L, B_, R_, O = (0,.24), (-.25,0), (0,-.38), (.25,0), (0,0)
    for (p, q), c in (((T,L), c0), ((L,B_), c1), ((B_,R_), c0), ((R_,T), c1)):
        for f in (1, -1): W.mesh([R(*O), R(*p), R(*q)], [(0,1,2)], c, prof, flip_to=(0,0,f), bake=False)
    W.add([cap(R(*T,.01), R(*B_,.01), .009*s), cap(R(*L,.01), R(*R_,.01), .009*s)], CR, prof, res=.2, bake=False)
    pts = [R(.07*math.sin(k*1.5), -.38-.13*k, .005) for k in range(tail+1)]; W.add(tube(pts, .007*s), CR, prof, res=.2, bake=False)
    for k in range(1, tail+1): px, py, pz = pts[k]; W.add([ell((px+q*.045*s,py,pz), .045*s,.026*s,.012, (0,0,q*18)) for q in (-1,1)], (YE, '#5ab0c8', c0)[k%3], prof, res=.2, bake=False)
    if day: W.add(cap(R(0,-.02,.03), day, .006), CR, prof, res=.2, bake=False)
def chong(x, z, h=.9, c=('#f07a6a','#ffd45c','#5ab0d0','#8ccc6c'), r=.17, y=None, quay=12):      # chong chóng giấy trên que
    y = H(x,z) if y is None else y; W.add(cap((x,y-.03,z), (x,y+h,z), .012), CR, 'wood', res=.25)
    for k in range(4): W.add(extr([(0,0), (r,.02*r/.17), (r*.62,r*.62), (.02,r*.30)], .010, (x,y+h,z+.028), (0,0,quay+90*k)), c[k%len(c)], res=.3)
    W.ball((x,y+h,z+.045), .026, YE, res=.3)
def co(x, z, n=5, s=.12, y=0):      # khóm cỏ: lá phẳng nhọn, hai mặt
    for d, c in enumerate(('#5cb050', '#8ccc5c')):
        V_, F_ = [], []
        for k in range(d, n+2, 2): a = k*2.4+x*7; bx, bz = x+.05*math.cos(a), z+.04*math.sin(a); h_ = s*(1.15+.35*(k%3)); i = len(V_); V_ += [(bx-.017,y,bz), (bx+.017,y,bz), (bx+.075*math.cos(a),y+h_,bz+.03*math.sin(a))]; F_ += [(i,i+1,i+2), (i,i+2,i+1)]
        W.mesh(V_, F_, c, 'foliage', bake=False)
# ═════ a · bãi cỏ cuối sân bóng chày
W.zone('a')
mep = lambda x: -2.42+.13*math.sin(x*1.9)+.09*math.sin(x*4.3+1)      # mép cỏ cắt lượn, có khóm cỏ và hoa che
for k in range(13): x = -6.2+.95*k; f = 1.0; trai([(x,mep(x)), (x+.95,mep(x+.95)), (x+.95,-13.0), (x,-13.0)], ('#8fd070','#b2e07e')[k%2], .035)      # cỏ cắt sọc
W.clear(-6.4, 6.4, -33.5, -2.45)
tron(0, -9.3, 3.7, 2.75, '#eab88a', .055); QX, QZ = 0, -9.2
trai([(QX,-7.25), (QX+2.0,-9.2), (QX,-11.1), (QX-2.0,-9.2)], '#96d472', .072, 3); tron(QX, -9.2, .42, .36, '#e0a878', .09, 14, 2)
for bx, bz in ((0,-7.0), (2.35,-9.2), (-2.35,-9.2), (0,-11.45)): W.box((bx,H(bx,bz)+.11,bz), (.44,.10,.40), '#ffffff')
for s in (-1, 1): trai([(s*.12,-11.5), (s*.24,-11.5), (s*6.15,-3.4), (s*5.95,-3.4)], '#fffdf4', .078)
# lưới chắn sau gôn nhà
g = [(-2.6,-12.6), (-1.5,-13.4), (0,-13.7), (1.5,-13.4), (2.6,-12.6)]; W.add([cap((x,H(x,z)-.1,z), (x,H(x,z)+2.3,z), .05) for x, z in g]+[cap((g[i][0],H(*g[i])+q,g[i][1]), (g[i+1][0],H(*g[i+1])+q,g[i+1][1]), .03) for i in range(4) for q in (.1, 1.2, 2.28)], TE, 'trim', res=.3)
W.add([cap((g[i][0]+(g[i+1][0]-g[i][0])*(t+a), H(*g[i])+(.1 if a == 0 else 2.28), g[i][1]+(g[i+1][1]-g[i][1])*(t+a)), (g[i][0]+(g[i+1][0]-g[i][0])*(t+.34-a), H(*g[i])+(2.28 if a == 0 else .1), g[i][1]+(g[i+1][1]-g[i][1])*(t+.34-a)), .010) for i in range(4) for t in (0,.33,.66) for a in (0,.34)], CR, 'distant', res=.15, bake=False)
W.house(2.2, -15.6, w=4.6, d=3.0, wh=2.2, rh=3.7, axis='x', wall=('clapboard', '#fff0cc'), roof=('tiles', '#e88a70')); W.window(1.0, 2.5, -15.6, .8, .8, shutters=BL); W.window(3.4, 2.5, -15.6, .8, .8, shutters=BL)
# bảng điểm gỗ
BX, BZ = -3.05, -8.0; by = H(BX,BZ); W.add([cap((BX+s*1.0,by-.1,BZ-.05), (BX+s*1.0,by+2.9,BZ-.05), .07) for s in (-1,1)], BR, 'wood', res=.4)
W.box((BX,by+1.92,BZ), (2.6,1.15,.10), '#2f7f86', 'trim'); W.box((BX,by+2.52,BZ), (2.76,.09,.18), CR, 'trim'); W.box((BX,by+1.33,BZ), (2.76,.09,.18), CR, 'trim'); [W.box((BX+s*1.33,by+1.92,BZ), (.09,1.25,.18), CR, 'trim') for s in (-1,1)]
for j in range(2):
    W.ball((BX-1.02,by+2.18-.50*j,BZ+.08), .13, ('#ffffff', YE)[j], res=.4)
    dots(W, [(BX-.62+.34*i, by+2.18-.50*j, BZ+.07) for i in range(6)], .095, ('#ffe9a0','#ff9a80')[j])
W.sign('Sân Bóng Chày', (BX, by+2.88, BZ+.06), 2.1, .40, bg='#e06a50'); W.block(BX, BZ, 1.1, .15)
# cột đèn sân
for lx, lz in ((-6.6,-10.8), (6.4,-11.2)):
    y = H(lx,lz); W.cyl((lx,y-.1,lz), .09, 4.6, '#5f8fa6', r2=.06, prof='trim'); W.box((lx,y+4.7,lz+.04), (1.3,.62,.12), '#4a86a0', 'trim'); dots(W, [(lx-.42+.28*i, y+4.56+.28*j, lz+.13) for i in range(4) for j in range(2)], .105, '#fff6c8')
# khán đài gỗ nhỏ, quay mặt vào sân cỏ
KX, KZ, KY = 4.15, -4.15, -24; ky = H(KX,KZ)
for k in range(4):
    W.add([box((0,.34+.30*k,-.46*k), 1.45,.030,.17,.01)], ('#4a9cba','#ffd06a','#4a9cba','#f2856c')[k], 'wood', at=(KX,ky,KZ), yaw=KY, res=.5); W.add([box((0,.14+.30*k,-.46*k-.24), 1.45,.020,.13,.008)], '#e0b484', 'wood', at=(KX,ky,KZ), yaw=KY, res=.5)
W.add([cap((s*1.3,-.1,-.46*k), (s*1.3,.33+.30*k,-.46*k), .035) for s in (-1,0,1) for k in range(4)]+[cap((s*1.42,.30,.16), (s*1.42,1.30,-1.42), .03) for s in (-1,1)]+[cap((s*1.42,1.2,-1.55), (s*1.42,2.05,-1.55), .032) for s in (-1,0,1)]+[cap((-1.45,1.70,-1.55), (1.45,1.70,-1.55), .026), cap((-1.45,2.05,-1.55), (1.45,2.05,-1.55), .026)], CR, 'wood', at=(KX,ky,KZ), yaw=KY, res=.4)
W.add([ell((-.75,.42,0), .20,.06,.15), ], PK, at=(KX,ky,KZ), yaw=KY, res=.4); W.add([ell((.55,.72,-.46), .20,.06,.15)], YE, at=(KX,ky,KZ), yaw=KY, res=.4); W.add([cyl((.15,.37,0), (.15,.55,0), .045, .04)], '#5ab0c8', at=(KX,ky,KZ), yaw=KY, res=.4); W.add([ell((-.2,1.02,-.92), .15,.09,.15), box((-.2,.98,-.78), .10,.012,.09,.005)], RE, at=(KX,ky,KZ), yaw=KY, res=.4)
W.block(KX+.25, KZ-.55, 1.45, .95, KY)
c_, s_ = math.cos(math.radians(KY)), math.sin(math.radians(KY)); q = lambda a, b: (KX+a*c_+b*s_, KZ-a*s_+b*c_); p0, p1 = q(-1.45,-1.55), q(1.45,-1.55); W.bunting((p0[0],ky+2.05,p0[1]), (p1[0],ky+2.05,p1[1]), 9, .10)
# mái chờ của đội: ghế, gậy, mũ, giỏ bóng
MX, MZ = -4.15, -2.75; W.room(MX, MZ, w=2.5, d=1.25, h=1.85, wall=('clapboard','#fff2d0'), floor=('deck','#ffffff'), roof=('tiles','#3f8fb0'), rtype='shed', posts=CR, oh=.25, side=.55)
y = W._floor(MX, MZ-.6); W.box((MX-.35,y+.36,MZ-.85), (1.5,.06,.34), '#4a90b0', 'wood'); [W.box((MX-.35+s*.6,y+.17,MZ-.85), (.07,.34,.28), BR) for s in (-1,1)]; W.block(MX-.35, MZ-.85, .75, .2)
W.box((MX+.85,y+.52,MZ-1.08), (.62,.05,.10), BR); W.box((MX+.85,y+.03,MZ-.95), (.62,.05,.20), BR)
for k, c in enumerate(('#d8a468','#c0704c','#e8c088')): chay(MX+.66+.19*k, y+.05, MZ and MX+.66+.19*k, y+.86, MZ-.92, MZ-1.08, c)
for k, c in enumerate((RE, BL, YE)): W.add([ell((MX-.9+.42*k,y+1.36,MZ-1.12), .12,.10,.12), box((MX-.9+.42*k,y+1.31,MZ-1.00), .085,.012,.07,.004)], c, res=.42); W.box((MX-.9+.42*k,y+1.25,MZ-1.12), (.34,.03,.24), BR)
for k in range(3): bong(MX-.75+.17*k, y+.39, MZ-.84)
wbasket(W, -2.55, -2.35, .20, .26, '#d8a868', fill='#fffdf6', fr=.062, n=9); W.block(-2.55, -2.35, .22)
# mô cỏ mềm nơi diều rơi
KDX, KDZ = .55, -.85; hy = KDZ-.52
W.clay([([ell((0,-.02,0), .70,.42,.41), ell((-.42,-.04,-.10), .42,.26,.32), ell((.46,-.05,-.06), .40,.24,.32)], lambda P, n: mix(mix('#5cae54', '#a4dc6a', ss(n[:,1], -.1, .95)), '#7cc45c', ss(nz3(P,9), .0, .6)*.5))], (KDX,0,hy), voxel=.03, tris=900, prof='foliage'); W.block(KDX, hy, .72, .33); W.clear(KDX-.75, KDX+.75, hy-.4, KDZ+.62)
r = np.random.default_rng(5)
for a in (-.72,-.55,.60,.80,.42,-.86): co(KDX+a, hy+.22+abs(a)*.12, 5, .13, .02)
bloom(W, [(KDX+x_, y_, hy+z_) for x_, y_, z_ in ((-.50,.21,.22), (-.62,.17,.18), (.52,.19,.20), (.66,.14,.20), (-.40,.30,.08), (.40,.31,.08))], .042, '#ffffff'); bloom(W, [(KDX+x_, y_, hy+z_) for x_, y_, z_ in ((-.56,.10,.30), (.58,.10,.28), (-.30,.36,.02), (.28,.37,.02))], .042, '#ffd85a')
# găng, bóng, gậy quên trên cỏ
GAX, GAZ = -1.75, -1.75; W.clay([([ell((0,.07,0), .15,.06,.13)]+[cap((-.09+.06*i,.06,-.08), (-.11+.075*i,.09,-.21), .036, .032) for i in range(4)]+[cap((.12,.06,.02), (.20,.10,-.07), .036, .030)], '#c0784c'), (ell((0,.105,.01), .09,.03,.08), '#a05f40')], (GAX,0,GAZ), voxel=.016, tris=700); bong(GAX, .11, GAZ+.01, .06); chay(GAX+.30, .04, GAX+.98, .04, GAZ+.12, GAZ-.12); W.block(GAX+.25, GAZ, .5, .18); W.clear(GAX-.3, GAX+1.1, GAZ-.3, GAZ+.3)
r = np.random.default_rng(12)
for k in range(34):
    x = -6.0+.36*k+r.uniform(-.1,.1)
    co(x, mep(x)+r.uniform(-.02,.16), 5, .11+.05*r.random())
for k, c in enumerate(('#ffffff','#ffd85a','#f59ab8','#8cb8f0')): bloom(W, [(x, .09+.05*r.random(), mep(x)+r.uniform(.05,.30)) for x in np.arange(-5.8+.4*k, 6.0, 1.45)+r.uniform(-.2,.2,1)], .045, c)
for x, z in ((-2.4,-.72), (-3.2,-.62), (-1.35,-.55), (1.35,-.45), (2.35,-.62), (3.2,-.5), (3.9,-.95), (-4.4,-.8), (4.6,-.6), (2.9,-2.05), (-.35,-1.75)): co(x, z, 6, .13); bloom(W, [(x+.09,.12,z+.05), (x-.08,.10,z+.06)], .040, ('#ffffff','#ffd85a','#f59ab8')[int(abs(x*10))%3])
W.tree(5.95, -2.75, 1.05)
pt(W, -5.6, -1.15, .22, .32, '#4a88a6', fl='#ffd85a'); pt(W, 5.55, -1.55, .22, .32, BL, fl='#f29eb6'); shr(W, -3.5, -1.55, .36, fl='#f8c0d0'); shr(W, 5.0, -2.5, .42, fl='#fff0b0'); shr(W, -6.4, -1.9, .5, fl='#ffffff'); W.tree(-7.4, -4.4, 1.25); W.tree(7.6, -4.6, 1.3); W.tree(-8.2, -8.2, 1.3); W.tree(8.2, -8.6, 1.3)
W.fence(-6.3, -5.2, -6.3, -9.4, 'picket', '#fffaf0'); W.fence(6.3, -6.4, 6.3, -10.2, 'picket', '#fffaf0')
# ═════ b · băng ghế của Bác Cú
W.zone('b'); GBX, GBZ = .80, -2.05
W.bench(GBX, GBZ, 1.95, '#4a96b8'); W.mark('bangghe', GBX-.28, .457, GBZ+.05); W.mark('ghecuon', GBX+.52, .457, GBZ+.03)
W.paving(-2.9, 3.4, -2.75, -.35, 'deck', '#fff0d8') if 0 else None
W.tree(3.35, -3.55, 1.75); LX, LZ = 3.9, -2.45      # xích đu bằng gỗ dưới cành
W.add([cap((LX+s*.24,.44,LZ), (LX+s*.20,2.5,LZ-.35), .012) for s in (-1,1)], '#f0dcb0', res=.3); W.box((LX,.43,LZ), (.62,.05,.24), RE, 'wood'); W.block(LX, LZ, .33, .15)
W.table(-1.95, -2.05, .95, .52, .50, id='bannuoc', col='#f0c890'); jug(W, -2.18, .5, -2.10, 1.35, '#5fb0c4'); W.add([cyl((-1.66,.5,-2.16), (-1.66,.60,-2.16), .040, .05)], CO, res=.4)
W.add([box((-1.80,.508,-1.90), .11,.008,.08,.004,(0,14,0))], lambda P, n: mix(CR, '#6cb8d0', (np.sin(P[:,0]*150) > .3)*.8), res=.6)
KBX, KBZ = -4.35, -2.85      # kho bóng
W.room(KBX, KBZ, w=2.7, d=1.6, h=2.1, wall=('clapboard','#cfeae0'), floor=('deck','#ffffff'), roof=('tiles','#ea8064'), rtype='gable', rh=2.95, posts=CR, oh=.3, side=.55)
y = W._floor(KBX, KBZ-.8); [W.box((KBX-.45,y+.05+.43*k,KBZ-1.30), (1.44,.045,.30), '#f2b878') for k in range(4)]; [W.box((KBX-.45+q_*.70,y+.70,KBZ-1.30), (.05,1.40,.30), '#e8a060') for q_ in (-1,1)]; W.block(KBX-.45, KBZ-1.30, .72, .16)
for j in range(3):
    for i in range(4): (bong(KBX-.98+.35*i, y+.075+.43*j, KBZ-1.24, .08) if (i+j) % 3 else W.add([ell((KBX-.98+.35*i,y+.17+.43*j,KBZ-1.24), .12,.10,.11)], (RE, BL, YE, '#8ccc6c')[(i+j)%4], res=.4))
for k, c in enumerate(('#d8a468','#c0704c','#e8c088')): chay(KBX+.62+.17*k, y+.02, KBX+.60+.17*k, y+.84, KBZ-1.0, KBZ-1.48, c)
W.sign('Kho Bóng', (KBX, 1.98, KBZ+.10), 1.15, .30, bg='#3f8fa8'); wbasket(W, KBX+1.05, KBZ+.28, .21, .28, '#d8a868', fill=['#fffdf6','#ffd45c','#f0806c'], fr=.065, n=9); W.block(KBX+1.05, KBZ+.28, .22)
W.fence(-2.7, -4.3, 2.4, -4.3, 'picket', '#fffaf0'); W.fence(4.6, -4.3, 6.2, -4.3, 'picket', '#fffaf0')
for k in range(9): shr(W, -2.5+.6*k, -4.65, .28+.05*(k%2), fl=('#f29eb6','#fff0b0','#ffffff')[k%3], n=4)
W.water(-3.2, 2.0, -9.2, -6.4, -.10); W.house(4.9, -9.4, w=3.4, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster','#ffe4c8'), roof=('tiles','#5a9cb8')); W.window(4.1, 1.2, -9.4, .7, .7, shutters=TE); W.door(5.6, -9.4, .8, 1.7, CO); W.tree(-6.6, -5.6, 1.35); W.tree(-3.8, -10.4, 1.2); W.tree(1.8, -10.6, 1.25); W.tree(7.4, -6.2, 1.2)
W.lamp(-2.75, -2.85, 1.85, '#4f8098'); pt(W, 2.25, -2.65, .20, .30, BL, fl='#ffd85a'); pt(W, -.72, -2.62, .20, .30, TE, fl='#f29eb6'); shr(W, 5.6, -1.7, .48, fl='#f8c0d0'); W.rock(5.0, -.75, .16); shr(W, -6.2, -1.3, .46, fl='#ffffff')
bike(W, 5.4, 0, -2.9, 1.0, TE, 0) ; W.block(5.4, -2.9, .6, .15); W.bunting((-3.05,2.15,-2.85), (2.5,2.45,-3.45), 13, .28)
chong(-1.18, -2.75, .82); chong(2.6, -1.95, .74, ('#5ab0d0',CR,'#f07a6a','#ffd45c'))
# ═════ c · đồi thả diều
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#c08a60', '#8a6050'), kieu='go')
CXX, CZZ = -1.9, -7.7; cy = H(CXX,CZZ)      # cối xay gió trên đồi
W.add(lathe(curve([(.78,-.2), (.70,.4), (.50,2.0), (.46,2.1), (0,2.1)], 3), (CXX,cy,CZZ)), lambda P, n: mix('#ffeccc', '#fffaf0', ss(n[:,0]*-.4+n[:,2]*.6, -.3, .8)), 'architecture', res=.6); W.add(lathe([(.62,0), (.34,.42), (.0,.70)], (CXX,cy+2.06,CZZ)), '#e8705c', 'roof', res=.6)
W.add([box((CXX,cy+.42,CZZ+.68), .20,.38,.04,.01)], BL, res=.4); W.add([box((CXX,cy+1.28,CZZ+.60), .13,.15,.03,.01)], '#5aa0bc', res=.4)
for k in range(4):
    a = math.radians(24+90*k); u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a)); P2 = lambda p, q, d=0: (CXX+u[0]*p+v[0]*q, cy+2.02+u[1]*p+v[1]*q, CZZ+.74+d)
    W.add(cap(P2(0,0), P2(1.35,0), .030), BR, 'wood', res=.3)
    for f in (1,-1): W.mesh([P2(.30,.02,.01), P2(1.32,.02,.01), P2(1.32,.34,.01), P2(.30,.26,.01)], [(0,1,2,3)], CR, 'trim', flip_to=(0,0,f), bake=False)
    W.add([cap(P2(.30+.34*i,.02,.02), P2(.30+.34*i,.27+.024*i,.02), .012) for i in range(4)]+[cap(P2(.30,.26,.02), P2(1.32,.34,.02), .012)], CO, res=.2)
W.ball((CXX,cy+2.02,CZZ+.80), .10, YE, res=.4)
for kx, ky_, kz, s, c0, c1, tl, dy_ in ((.5,3.95,-9.0,1.55,'#5ab0d8','#fff2c0',-18,(-.5,-8.0)), (3.3,4.45,-10.5,1.7,'#ffc44c','#f0806c',14,(3.9,-8.6)), (5.5,3.35,-8.6,1.35,'#8ccc6c','#fffaf0',-12,(5.0,-7.2)), (-4.6,4.25,-10.0,1.5,'#b492e0','#ffd8e8',16,(-4.2,-8.6))):
    dx_, dz_ = dy_; W.add(cap((dx_,H(dx_,dz_)-.1,dz_), (dx_,H(dx_,dz_)+.55,dz_), .035), RE, 'wood', res=.3); dieu(kx, ky_, kz, s, c0, c1, tl, 0, 5, 'distant', (dx_,H(dx_,dz_)+.52,dz_))
SPX, SPZ = -3.55, -2.45      # quầy chong chóng
W.table(SPX, SPZ, 1.5, .55, .62, id='quaychong', col='#f0c890'); W.awning(SPX, 1.95, SPZ-.30, 1.75, .85, '#4fa4bc', CR, .30); [W.cyl((SPX+s*.82,0,SPZ+e), .035, 1.92 if e < 0 else 1.62, CR, prof='wood') for s in (-1,1) for e in (-.32,.50)]; [W.block(SPX+s*.82, SPZ+.50, .06) for s in (-1,1)]
W.box((SPX,.70,SPZ), (1.25,.16,.26), '#e8886c', 'wood')
for i in range(5): chong(SPX-.52+.26*i, SPZ, .36+.10*(i%2), (('#f07a6a','#ffd45c'), ('#5ab0d0',CR), ('#8ccc6c','#ffd45c'), ('#f29eb6',CR), ('#b492e0','#ffe49a'))[i], .13, y=.76, quay=12+17*i)
W.sign('Đồi Gió', (SPX, .33, SPZ+.32), 1.0, .28, bg='#e06a50')
GDX, GDZ = 4.55, -2.75      # giá treo diều
W.add([cap((GDX+s*1.0,0,GDZ), (GDX+s*.92,1.85,GDZ), .042) for s in (-1,1)]+[cap((GDX-1.1,1.82,GDZ), (GDX+1.1,1.82,GDZ), .036), cap((GDX-1.0,.30,GDZ), (GDX+1.0,.30,GDZ), .026)], BR, 'wood', res=.4); [W.block(GDX+s*1.0, GDZ, .1) for s in (-1,1)]; W.block(GDX, GDZ, 1.0, .08)
dieu(GDX-.52, 1.42, GDZ+.07, 1.05, '#ff9a6a', '#fff0b8', 0, 0, 4); dieu(GDX+.30, 1.38, GDZ+.07, 1.15, '#5ab4c8', CR, 0, 0, 4)
SOX, SOZ = 2.75, -4.4; yv = H(SOX,SOZ); W.cyl((SOX,yv-.1,SOZ), .035, 2.75, CR, prof='trim'); [W.add([cap((SOX+.05+.20*k,yv+2.52-.035*k,SOZ), (SOX+.25+.20*k,yv+2.49-.035*k,SOZ), .13-.016*k, .115-.016*k)], (RE, CR)[k%2], res=.4) for k in range(5)]      # ống gió
for i, (x, z, h) in enumerate(((-5.4,-1.45,.80), (-2.35,-3.6,.95), (-1.6,-4.1,1.0), (-.8,-4.5,1.05), (-.05,-4.3,.95), (.7,-4.0,1.35), (1.7,-4.6,1.0), (3.5,-4.9,1.05), (4.2,-5.3,1.05), (5.9,-1.75,.80), (6.3,-3.7,.95), (-5.6,-4.3,1.0))): chong(x, z, h, (('#f07a6a','#ffd45c','#5ab0d0','#8ccc6c'), ('#5ab0d0',CR), ('#f29eb6','#fff0b0'), ('#ffd45c','#f07a6a'))[i%4], .20, quay=9+23*i)
W.fence(-2.4, -3.2, -.4, -3.2, 'rope'); shr(W, -1.75, -2.75, .34, fl='#fff0b0'); shr(W, -5.3, -2.3, .46, fl='#f8c0d0'); shr(W, 6.3, -2.4, .46, fl='#ffffff'); pt(W, 3.35, -1.95, .19, .29, BL, fl='#ffd85a'); pt(W, -2.35, -2.35, .20, .30, '#4a88a6', fl='#f29eb6')
W.tree(-6.6, -4.6, 1.3); W.tree(7.6, -5.0, 1.35); W.tree(-6.0, -9.0, 1.2); W.tree(8.2, -9.4, 1.3); W.rock(-4.9, -.85, .15)
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
