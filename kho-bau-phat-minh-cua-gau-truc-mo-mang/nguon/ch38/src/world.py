import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
AX, BX, CX = -13, 0, 13
W = World('/home/user/book/ch38', zones=dict(a=AX, b=BX, c=CX), theme='meadow', seed=38, path='tiles', theme_over=dict(leaf=['#3f8e74', '#6ab070', '#a4d06c', '#dcea8c'], flowers=dict(butter=1.5, daisy=1.2, blue=1, pink=.5))); track(W)
TEAL, BLUE, CORAL = '#458a88', '#3c80a6', '#e8705c'
# ── a · góc học tập bên chiếc xe buýt cũ
W.zone('a')
def busbody(x, z, L=4.6, H=1.45, c0='#4fa0b8', c1='#fff2d8'):   # xe buýt tròn trịa, mũi quay sang phải; hông xe mở ra thành tủ sách
    y0 = .34; W.add([box((x,y0+H*.5,z), L/2, H/2, .62, .22)], lambda P, n: np.where((P[:,1] > y0+H*.52)[:,None], hexrgb(c1), hexrgb(c0)), res=.8); W.add([box((x+L*.5-.05,y0+H*.30,z), .34, H*.30, .56, .16)], c0, res=.7); W.box((x-.1,y0+H*.53,z+.625), (L*.96,.05,.03), '#f2b84c')
    W.box((x,y0+H+.06,z), (L*.72,.05,.95), '#c89468'); [W.box((x+q*L*.3,y0+H+.03,z), (.05,.08,.9), '#8a5e50') for q in (-1,0,1)]; W.box((x-1.0,y0+H+.24,z), (.7,.3,.5), '#c8644c'); W.box((x-1.0,y0+H+.24,z+.255), (.08,.3,.02), '#8a3c34'); W.box((x-.35,y0+H+.19,z), (.5,.2,.45), '#f2c45c'); W.add(cyl((x+.55,y0+H+.18,z-.25), (x+.55,y0+H+.18,z+.25), .1), '#7cc08c', res=.45)
    for k in range(5): wx = x-L*.41+k*L*.155; W.box((wx,y0+H*.76,z+.615), (L*.12,H*.30,.03), grad('#8cc4e4','#e4f4fa',y0+H*.6,y0+H*.92), 'trim')
    W.box((x+L*.405,y0+H*.48,z+.615), (.40,H*.80,.035), '#e8604c', 'trim'); W.box((x+L*.405,y0+H*.70,z+.635), (.29,H*.32,.02), '#bfe4f0', 'trim'); W.box((x+L*.5+.02,y0+H*.76,z), (.05,H*.3,.95), '#bfe4f0', 'trim')
    for q in (-.30, .27): W.add([cyl((x+q*L,.32,z+.40), (x+q*L,.32,z+.66), .32)], '#4c4a68', res=.7); W.add([cyl((x+q*L,.32,z+.65), (x+q*L,.32,z+.685), .18)], '#fff2d8', res=.6); W.add(ball((x+q*L,.32,z+.69), .06), '#f2b84c', res=.4); W.add([hoop((x+q*L,.33,z+.63), .37, .045, 'z', 20, 5)], c0)
    [W.add(ell((x+L*.5+.26,y0+H*.28,z+e*.36), .07,.09,.09), '#ffe9a0', res=.45) for e in (-1,1)]; W.box((x+L*.5+.24,y0+.02,z), (.12,.12,1.2), '#dfe8f0'); W.block(x+.1, z, L/2+.3, .68); W.clear(x-L/2-.1, x+L/2+.4, z-.7, z+.8)
busbody(1.0, -2.8, 6.0, 1.62)
W.awning(.05, 1.80, -2.16, 3.5, 1.1, '#e8705c', '#fffaf0', .24, 11); [W.add(rod((q,.05,-.98), (q,1.57,-1.02), .035, m=7), '#fffaf0') for q in (-1.68,1.78)]; [W.block(q, -.98, .08) for q in (-1.78,1.88)]; W.sign('Góc học tập', (.75, 2.33, -2.3), 1.5, .34, bg='#458a88', edge='#2f6a70')
W.box((.05,.03,-1.45), (4.0,.06,1.4), '#e8c898', 'wood', 'deck'); W.deck(-1.95, 2.05, -2.1, -.78, .06); W.clear(-2.0, 2.1, -2.2, -.7)
W.table(.05, -1.55, 1.7, .62, .46, id='banHoc', col='#f0d4a4', leg='#4a90a8'); rug2(W, .05, -1.02, 2.4, .40, '#5a9cb4', '#fff2dc', '#f2b84c'); W.hanglamp(-.85, 1.30, -1.45, '#f2b84c', .2); W.hanglamp(1.0, 1.30, -1.45, '#f2b84c', .2)
W.shelf(-1.45, -1.95, .6, 1.0, .24, 3, fill='books', col='#f0d4a4'); W.shelf(1.58, -1.95, .55, 1.0, .24, 3, fill='mix', col='#f0d4a4'); pt(W, -1.45, -1.95, .09, .12, '#e08a5c', y=1.07); W.add(cyl((1.58,1.06,-1.95), (1.58,1.10,-1.95), .08), '#8a5e50', res=.4); W.add(ball((1.58,1.24,-1.95), .13), lambda P, n: np.where((nz3(P, 9) > .05)[:,None], hexrgb('#7cc08c'), hexrgb('#6fb4dc')), res=.6); W.add([hoop((1.58,1.24,-1.95), .145, .010, 'z', 16, 4)], '#f2c45c')   # quả địa cầu
W.books(-.62, .52, -1.7, 4, .85); W.add([cyl((.72,.52,-1.72), (.72,.63,-1.72), .042)], '#e8705c', res=.42); [W.add(rod((.70+.02*k,.6,-1.72), (.68+.04*k,.76+.02*(k%2),-1.72), .009, m=5), c) for k, c in enumerate(('#f2b84c','#4a9cc0','#7cc08c'))]
for x, z, c in ((-1.2,-1.12,'#e88aa0'), (1.35,-1.1,'#7cc0a0')): W.add([ell((x,.17,z), .24,.14,.21), ell((x,.27,z-.07), .18,.15,.13)], c, res=.5); W.block(x, z, .22)
# vườn quanh xe: chong chóng gió, bảng đen, thùng thư, xe kéo chở sách, nhà bên
W.add(rod((-3.35,0,-1.7), (-3.35,1.85,-1.7), .035, m=7), '#fffaf0'); [W.mesh([(-3.35,1.85,-1.62), (-3.35+.44*math.cos(a),1.85+.44*math.sin(a),-1.62), (-3.35+.36*math.cos(a+.72),1.85+.36*math.sin(a+.72),-1.58)], [(0,1,2)], ('#e8705c','#f2c45c','#4a9cc0','#7cc08c')[k%4], 'trim', flip_to=(0,0,1), bake=False) for k, a in enumerate(np.linspace(.2, .2+2*math.pi, 9)[:-1])]; W.ball((-3.35,1.85,-1.6), .05, '#fffaf0', res=.35); W.block(-3.35, -1.7, .08)
W.box((-2.75,.62,-1.1), (.86,.66,.05), '#c89468', rot=(-8,0,0)); W.box((-2.75,.62,-1.07), (.76,.56,.03), '#3f6c70', rot=(-8,0,0)); [W.add(rod((-2.75+q*.36,0,-.98), (-2.75+q*.30,.98,-1.16), .025, m=5), '#c89468') for q in (-1,1)]; W.add(rod((-2.75,.95,-1.16), (-2.75,0,-1.5), .025, m=5), '#c89468'); W.block(-2.75, -1.15, .42, .18)
def num(W, t, x, y, z, s, c, tilt=0):   # chữ số nét que trên bảng
    G = {'2': [(0,1),(1,1),(1,.5),(0,.5),(0,0),(1,0)], '3': [(0,1),(1,1),(.35,.55),(1,.45),(1,0),(0,0)], '5': [(1,1),(0,1),(0,.5),(1,.5),(1,0),(0,0)], '+': None, '=': None, '1': [(.2,.8),(.6,1),(.6,0)]}
    for ch in t:
        k = s*.55
        if ch == '+': W.add([rod((x,y+s*.5,z), (x+k,y+s*.5,z), s*.07, m=4), rod((x+k/2,y+s*.25,z), (x+k/2,y+s*.75,z), s*.07, m=4)], c)
        elif ch == '=': W.add([rod((x,y+s*q,z), (x+k,y+s*q,z), s*.07, m=4) for q in (.35,.65)], c)
        elif G.get(ch): W.add(rods([(x+a*k,y+b*s,z) for a, b in G[ch]], s*.07, 4), c)
        x += k+s*.32
num(W, '2+3=', -3.05, .56, -1.045, .17, '#fff6dc')
W.add([box((5.0,.30,-1.15), .36,.10,.22,.03)], '#e8604c', res=.5); [W.add([cyl((5.0+a*.24,.14,-1.15+b*.22), (5.0+a*.24,.14,-1.15+b*.27), .12)], '#4c4a68', res=.5) for a in (-1,1) for b in (-1,1)]; W.add(rods([(5.35,.28,-1.15), (5.7,.62,-1.15), (5.7,.62,-1.0)], .02, 5), '#4c4a68'); [W.books(4.85+.28*k, .4, -1.15, 3, .95, True) for k in range(2)]; W.block(5.05, -1.15, .5, .25)
W.house(6.5, -4.0, w=2.9, d=2.8, wh=2.2, rh=3.9, wall=('clapboard', '#ffe8cc'), roof=('tiles', '#e88a74')); W.window(5.9, 1.2, -4.0, .6, .8, shutters=TEAL, flowers=True); W.door(7.15, -4.0, .75, 1.6, BLUE); W.window(6.5, 2.75, -4.0, .5, .5)
W.house(-5.6, -4.0, w=3.0, d=2.8, wh=2.1, rh=3.6, axis='x', wall=('plaster', '#dcecf0'), roof=('shingle', '#8cacc4')); W.window(-6.2, 1.15, -4.0, .6, .8, shutters='#e08a74', flowers=True); W.door(-4.95, -4.0, .75, 1.55, '#e8a04c')
W.fence(-7.0, -2.6, -3.9, -2.6, 'picket'); W.fence(4.7, -2.7, 7.4, -2.7, 'picket'); shr(W, -4.6, -1.7, .42, fl='#ffd85a'); shr(W, 5.3, -1.7, .4, fl='#8cb4f0'); pt(W, -2.05, -.62, .17, .27, '#3f86a4', fl='#f2a04c'); pt(W, 4.35, -1.75, .17, .27, '#3f86a4', fl='#f27a90'); W.tree(-3.3, -4.6, 1.1); W.tree(3.4, -5.2, 1.1); W.bunting((-3.35, 1.75, -1.7), (-1.68, 1.56, -1.02), 6, .12)
# ── b · phòng máy ENIAC năm 1946: tủ máy xếp hình chữ U kín căn phòng
W.zone('b')
W.room(0, -.35, w=7.0, d=2.9, h=2.4, wall=('plaster', '#f4ead2'), floor=('floortile', '#eef0e8'), roof=('slate', '#8ca4c0'), rtype='flat', side=.62, posts='#fffaf0', beam='#4a7c94', back_window=[]); zb = -3.21
def tu(x, z, yaw, w=.60, h=1.95, k0=0):   # một tấm tủ: mặt thép xanh, núm xoay, đèn nhỏ, khe thoát nóng
    y = .05; c = '#54769a' if k0 % 2 else '#4c6c90'; at = dict(at=(x,y,z), yaw=yaw)
    W.add(_sbox_(0,h/2,-.16,w-.02,h,.32), c, **at); W.add(_sbox_(0,h*.80,.008,w*.86,h*.30,.018), '#6c90b0', **at); W.add(_sbox_(0,h*.47,.008,w*.86,h*.26,.018), '#dfe4e0', **at); W.add(_sbox_(0,h+.03,-.16,w+.02,.06,.36), '#3f5c80', **at)
    W.add([_sbox_(0,h*(.08+.055*j),.012,w*.7,.022,.02) for j in range(5)], '#3f5c80', **at)
    a = math.radians(yaw); T = lambda px, py, pz: (x+px*math.cos(a)+pz*math.sin(a), y+py, z-px*math.sin(a)+pz*math.cos(a))
    dots(W, [T(-w*.34+i*w*.68/5, h*(.70+.07*j), .022) for i in range(6) for j in range(4) if (i*3+j*5+k0) % 4], .017, '#ffd45c', 'prop'); dots(W, [T(-w*.34+i*w*.68/5, h*(.70+.07*j), .022) for i in range(6) for j in range(4) if not (i*3+j*5+k0) % 4], .017, '#f07a58', 'prop')
    W.add([hoop((-w*.28+i*w*.28,h*(.40+.12*j),.022), .038, .011, 'z', 9, 4) for i in range(3) for j in range(2)], '#3f5c80', **at)
def _sbox_(cx, cy, cz, sx, sy, sz): return box((cx,cy,cz), sx/2, sy/2, sz/2, .001) if 0 else (lambda c, h: dict(mesh=lambda bm: claylib._put(bm, [(c[0]+a*h[0],c[1]+b*h[1],c[2]+d*h[2]) for a in (-1,1) for b in (-1,1) for d in (-1,1)], [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]), sdf=None))((cx,cy,cz), (sx/2,sy/2,sz/2))
XS = [-2.72+.605*k for k in range(10)]
for k, x in enumerate(XS): tu(x, zb+.36, 0, k0=k)
for s in (-1, 1):
    for k in range(3): tu(s*3.12, -2.42+.60*k, -s*90, .58, 1.95, k+11*(s>0))
W.block(0, zb+.2, 3.1, .22); [W.block(s*3.25, -1.85, .24, .95) for s in (-1,1)]
# dây cắm vắt từ tủ này sang tủ kia
q_ = random.Random(5)
for k in range(17):
    a = q_.uniform(-2.8, 2.0); L = q_.choice((.45,.6,.9,1.2)); y0, y1 = q_.uniform(.78,1.12), q_.uniform(.78,1.12); dr = .14+.22*L*q_.uniform(.6,1); z0 = zb+.40
    W.add(rods([(a+L*t, y0+(y1-y0)*t-dr*math.sin(math.pi*t), z0+.10*math.sin(math.pi*t)) for t in np.linspace(0,1,8)], .013, 4), ('#3a4664','#3a4664','#e8705c','#f2b84c','#3a4664','#7cc0d0')[k%6], bake=False)
for k in range(5):
    for s in (-1, 1): a = -2.55+.32*k; W.add(rods([(s*(3.09-.09*math.sin(math.pi*t)), 1.0-.30*math.sin(math.pi*t)-.05*k*t, a+.5*t) for t in np.linspace(0,1,7)], .013, 4), ('#3a4664','#f2b84c','#e8705c')[k%3], bake=False)
W.sign('Phòng máy ENIAC 1946', (0, 2.62, .0), 2.6, .34, bg='#c8584c', edge='#8e3c36'); [W.hanglamp(x, 1.98, -1.7, '#4a94a8', .3) for x in (-2.0, 0, 2.0)]
rug2(W, 0, -.82, 3.6, .55, '#5a94b0', '#fff2dc', '#e8806a')
def cart(x, z, w=.95, h=.5, id=None):   # xe đẩy có bánh, đặt bảng cắm dây và khay bóng đèn
    y = .05; W.box((x,y+h-.025,z), (w,.05,.42), '#e8c898'); W.box((x,y+.16,z), (w*.94,.04,.38), '#c89468'); [W.add(rod((x+a*(w/2-.04),y+.05,z+b*.17), (x+a*(w/2-.04),y+h-.04,z+b*.17), .022, m=5), '#4a7c94') for a in (-1,1) for b in (-1,1)]; [W.add([cyl((x+a*(w/2-.04),y+.045,z+b*.17-.015), (x+a*(w/2-.04),y+.045,z+b*.17+.015), .045)], '#4c4a68', res=.4) for a in (-1,1) for b in (-1,1)]; W.mark(id, x, y+h, z); W.block(x, z, w/2, .22)
cart(-1.35, -1.75, 1.15, .5, 'xeBang'); cart(1.35, -1.75, 1.15, .5, 'xeBong'); W.crate(1.15, -1.72, .2, y=.23, col='#8cc0d0'); W.crate(1.5, -1.72, .2, y=.23, col='#f2c88c')
W.box((-1.35,.27,-1.75), (.5,.1,.28), '#fff6e4'); W.box((-1.32,.33,-1.75), (.42,.03,.26), '#8cc0d0'); scroll(W, -1.05, .23, -1.7, .26, .03, 20)
W.table(2.35, -.95, .7, .42, .5, col='#dcae7c', leg='#4a7c94') if 0 else None
# bảng sơ đồ nối dây giữa phòng, giỏ bản vẽ cuộn, khay bìa đục lỗ
W.box((.02,1.12,-2.42), (.92,.70,.04), '#c89468', rot=(-6,0,0)); W.box((.02,1.12,-2.395), (.84,.62,.02), '#fff8e6', rot=(-6,0,0)); [W.add(rod((.02+q*.40,.05,-2.30), (.02+q*.36,1.45,-2.47), .022, m=5), '#a8785c') for q in (-1,1)]; W.add(rod((.02,1.4,-2.48), (.02,.05,-2.72), .02, m=5), '#a8785c'); W.block(.02, -2.45, .46, .16)
zq = lambda y: -2.372-(y-1.12)*.105
[W.box((-.27+.29*i,.96+.27*j,zq(.96+.27*j)), (.15,.13,.012), ('#8cc0d8','#f2c88c','#a8d8b8')[(i+j)%3], 'trim', rot=(-6,0,0)) for i in range(3) for j in range(2)]
for c, L in (('#e8604c', [(-.27,1.02),(-.27,1.10),(.02,1.10),(.02,1.17)]), ('#3f8ab8', [(.02,.99),(.15,1.07),(.31,1.17)]), ('#e8604c', [(-.19,1.23),(-.06,1.23)]), ('#3f8ab8', [(.10,1.25),(.23,1.25)])): W.add(rods([(x,y,zq(y)+.012) for x, y in L], .008, 4), c)
basket(W, -2.75, -.62, .15, .28, '#d8a868'); [W.add(cap((-2.81+.06*k,.24,-.63+.03*(k%2)), (-2.86+.11*k,.62,-.66), .024), c, res=.3) for k, c in enumerate(('#fff6e4','#8cc0d8','#fff6e4'))]
W.box((1.72,.60,-1.62), (.24,.08,.14), '#4a7c94'); [W.box((1.63+.03*k,.655,-1.62), (.014,.09,.12), ('#fff0c8','#ffe2a0')[k%2], rot=(0,0,-8)) for k in range(7)]
# sân trường gạch đỏ hai bên, dây thường xuân, tháp đồng hồ
def hall(x, z, w, h, c='#f0b49c'):
    W.box((x,h/2,z-1.3), (w,h,2.6), c, 'architecture', 'brick'); V_ = [(x-w/2-.1,h,z+.1), (x+w/2+.1,h,z+.1), (x+w/2-.35,h+.8,z-1.2), (x-w/2+.35,h+.8,z-1.2)]; W.mesh(V_, [(0,1,2,3)], '#8ca4c0', 'roof', 'slate', [(p[0]/1.7, p[1]/1.7) for p in V_], flip_to=(0,.6,1)); W.box((x,h,z+.05), (w+.24,.13,.22), '#fffaf0', 'trim')
    n = int(w/.8); [arch(W, x-w/2+.5+k*(w-1.0)/max(1,n-1), z, .46, (.75, 1.05), '#8cb8dc') for k in range(n)]; [W.window(x-w/2+.5+k*(w-1.0)/max(1,n-1), h-.55, z, .42, .5) for k in range(n)]; W.block(x, z-1.3, w/2+.05, 1.3); W.clear(x-w/2-.1, x+w/2+.1, z-2.7, z+.2)
hall(-5.6, -2.9, 2.7, 2.7); hall(5.6, -2.9, 2.7, 2.7, '#f4bea4'); climb(W, line((-4.35,.3,-2.82), (-4.4,2.5,-2.82), 7), .17, None, n=0); climb(W, line((6.75,.3,-2.82), (6.6,2.4,-2.82), 7), .17, None, n=0)
W.box((-1.9,2.0,-13.2), (1.5,4.0,1.5), '#e8b094', 'architecture', 'brick'); W.box((-1.9,4.3,-13.2), (1.25,1.0,1.25), '#fffaf0', 'architecture', 'plaster'); W.add(cyl((-1.9,4.8,-13.2), (-1.9,6.6,-13.2), 1.0,.02,n=4), '#5a8c94', 'roof', res=1.0); W.add(cyl((-1.9,4.3,-12.56), (-1.9,4.3,-12.5), .4), '#fff2c8', res=.6); W.add([rod((-1.9,4.3,-12.48), (-1.9,4.58,-12.48), .025), rod((-1.9,4.3,-12.48), (-1.72,4.2,-12.48), .025)], '#4c465c'); W.clear(-3, -.8, -14.2, -12.2)
W.lamp(-3.95, -.8, 2.05, '#3f6c84'); W.lamp(3.95, -.8, 2.05, '#3f6c84'); W.bench(-5.4, -1.5, 1.3, '#4a88a4'); bike(W, 5.3, 0, -1.6, .95, '#e8705c', 0); W.block(5.3, -1.6, .6, .14); shr(W, -6.9, -1.8, .42, fl='#fff0f4'); shr(W, 6.8, -1.8, .42, fl='#ffd85a'); pt(W, -3.62, -.2, .18, .28, '#3f86a4', fl='#f27a90'); pt(W, 3.62, -.2, .18, .28, '#3f86a4', fl='#ffd85a')
# ── c · gara của cô Nora, những năm 1970
W.zone('c')
W.room(-.9, -.75, w=4.4, d=2.4, h=2.15, wall=('clapboard', '#fdeccb'), floor=('paving', '#f0f0ec'), roof=('shingle', '#d88470'), rtype='gable', rh=3.35, side=.6, posts='#fffaf0', beam='#4a90a8', ridge='#a85c50', back_window=[(1.45, 1.45, .75, .7)]); zw = -3.11
W.box((-.9,2.04,-1.15), (4.2,.06,.9), '#8cc0d0'); [W.box((-.9,2.0,-.8-.18*k), (4.1,.02,.02), '#5a94a8') for k in range(4)]   # cửa cuốn kéo lên trần
W.sign('Gara của Nora', (-.9, 2.5, -.32), 1.7, .32, bg='#458a88', edge='#2f6a70'); W.table(-.9, -2.35, 2.9, .62, .52, id='banGara', col='#dcae7c', leg='#4a7c94'); W.curtain(.55, 1.45, zw, .75, .7, '#f2b84c')
W.box((-1.55,1.45,zw+.02), (1.7,.95,.03), '#e0b888'); dots(W, [(-2.3+.15*i, 1.06+.16*j, zw+.04) for i in range(11) for j in range(6)], .010, '#a8785c')   # bảng treo đồ nghề
for k, c in enumerate(('#e8604c','#f2b84c','#4a9cc0','#7cc08c')): W.add([rod((-2.2+.2*k,1.42,zw+.06), (-2.2+.2*k,1.62,zw+.06), .026, m=6)], c); W.add([rod((-2.2+.2*k,1.22,zw+.06), (-2.2+.2*k,1.42,zw+.06), .010, m=5)], '#c4d0dc')
W.add([rod((-1.3,1.2,zw+.06), (-1.3,1.55,zw+.06), .018, m=5), box((-1.3,1.6,zw+.06), .10,.035,.03,.008)], '#8a5e50', res=.4); W.add([hoop((-1.02,1.5,zw+.06), .09, .016, 'z', 14, 5), hoop((-1.0,1.24,zw+.06), .07, .014, 'z', 14, 5)], '#e8705c'); W.add(extr([(-.82,1.3),(-.82,1.62),(-.92,1.3)], .02, (0,0,zw+.06)), '#c4d0dc')
W.shelf(-2.72, -2.92, .6, 1.1, .28, 3, fill='boxes', col='#d8ac7c'); W.hanglamp(-1.6, 1.62, -2.0, '#e8705c', .34); W.hanglamp(-.2, 1.62, -2.0, '#e8705c', .34); rug2(W, -.9, -1.35, 2.6, .62, '#c86a5c', '#fff2dc', '#4a90a8')
W.add([box((-2.05,.68,-2.4), .19,.11,.08,.02)], '#c8644c', res=.5); W.add([cyl((-2.13,.68,-2.325), (-2.13,.68,-2.31), .065)], '#ffe2a8', res=.6); W.add([box((-1.95,.70,-2.315), .045,.03,.006,.003)], '#5a4458'); W.add(rod((-1.9,.79,-2.4), (-1.78,1.05,-2.42), .006, m=4), '#c4d0dc')   # đài nhỏ
[W.add([box((.16+.02*k,.575+.035*k,-2.45), .13,.016,.09,.004)], c) for k, c in enumerate(('#7cc08c','#f2c45c','#8cb4e0'))]; W.stool = None
W.cyl((-1.75,.05,-1.62), .15, .03, '#5a6480', res=.45); W.cyl((-1.75,.05,-1.62), .035, .36, '#5a6480', res=.4); W.cyl((-1.75,.41,-1.62), .17, .05, '#4a94b0', res=.5); W.block(-1.75, -1.62, .17)
W.house(-5.4, -3.0, w=3.6, d=3.0, wh=2.3, rh=3.7, axis='x', wall=('clapboard', '#dcecdc'), roof=('shingle', '#d88470'), chimney=(-1.0,0)); W.window(-6.3, 1.25, -3.0, .8, .85, shutters='#4a90a8', flowers=True, glow=True); W.door(-5.2, -3.0, .85, 1.65, CORAL); W.window(-4.2, 1.25, -3.0, .7, .85, shutters='#4a90a8', glow=True); W.box((-5.2,.08,-2.75), (1.2,.16,.5), '#e8e0d0', 'stone')
W.house(5.6, -4.4, w=3.4, d=2.8, wh=2.2, rh=3.5, axis='x', wall=('plaster', '#ffe4cc'), roof=('tiles', '#7ca0b8')); W.window(4.8, 1.2, -4.4, .8, .8, glow=True, shutters=TEAL); W.door(6.3, -4.4, .8, 1.6, BLUE)
W.paving(1.35, 3.9, -3.6, -.12, 'paving', '#e8ecf0', .013)
def oldcar(x, z, s=1.0, c='#e8a04c'):   # ô tô nhỏ tròn, kiểu riêng của truyện
    W.add([box((x,.42*s,z), .88*s,.20*s,.40*s,.12*s)], c, res=.7); W.add([box((x-.06*s,.74*s,z), .50*s,.20*s,.34*s,.13*s)], '#fff2d8', res=.7); [W.box((x-.06*s+q*.25*s,.76*s,z+.345*s), (.42*s,.24*s,.02), '#a8d4e8', 'trim') for q in (-1,1)]; W.box((x,.40*s,z+.405*s), (1.6*s,.035*s,.02), '#fff2d8', 'trim')
    for q in (-.52, .52): W.add([cyl((x+q*s,.21*s,z+.28*s), (x+q*s,.21*s,z+.43*s), .21*s)], '#4c4a68', res=.6); W.add([cyl((x+q*s,.21*s,z+.42*s), (x+q*s,.21*s,z+.445*s), .11*s)], '#dfe8f0', res=.5)
    W.add(ell((x+.86*s,.46*s,z+.24*s), .05*s,.07*s,.07*s), '#ffe9a0', res=.4); W.block(x, z, .95*s, .45*s); W.clear(x-1.0*s, x+1.0*s, z-.5*s, z+.5*s)
oldcar(5.3, -2.0, 1.05, '#5aa4b8')
W.add(rod((3.95,0,-3.35), (3.95,2.3,-3.35), .05, m=7), '#8a9cb0'); W.box((3.95,2.35,-3.28), (.9,.62,.05), '#fffaf0'); W.box((3.95,2.28,-3.24), (.34,.26,.02), '#e8705c'); W.add([hoop((3.95,2.08,-3.02), .18, .018, 'y', 16, 5)], '#e8705c'); W.block(3.95, -3.35, .1)   # cột bóng rổ
W.add(rod((-3.55,0,-1.0), (-3.55,.72,-1.0), .03, m=6), '#a8785c'); W.add([box((-3.55,.82,-1.0), .10,.10,.17,.03)], '#4a94b0', res=.5); W.box((-3.43,.92,-1.0), (.02,.14,.05), '#e8604c'); W.block(-3.55, -1.0, .12)
bike(W, 2.35, .012, -3.05, .95, '#7cc08c', 0, basket='#c89468'); W.block(2.35, -3.05, .6, .14); W.ball((3.45,.15,-2.7), .15, '#f08a4c', res=.6); W.crate(1.62, -1.55, .4) if 0 else None
W.table(3.1, -1.35, .85, .52, .46, id='banSan', col='#e8c898', leg='#4a7c94'); W.fence(6.0, -1.2, 7.8, -1.2, 'picket'); W.fence(-7.6, -1.7, -4.2, -1.7, 'picket'); pt(W, 4.05, -.62, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, -3.3, -1.75, .18, .28, '#3f86a4', fl='#ffd85a'); shr(W, -4.4, -2.45, .4, fl='#f29eb6'); shr(W, 7.4, -2.3, .42, fl='#fff0f4'); W.lamp(4.55, -.85, 2.05, '#3f6c84'); W.tree(8.2, -3.3, 1.1)
_t = W.tree; W.tree = lambda x, z, s=1.0, kind='round', y=None: None if -7.5 < W.x0+x < 7.5 and -13.5 < z < -4 else _t(x, z, s, kind, y)
W.zone('all', 0); W.orchard(n=6); W.forest(density=.75); W.mountains('soft')
slim(W, 1.1); os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
