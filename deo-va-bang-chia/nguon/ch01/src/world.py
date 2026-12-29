# Chương 1 · Vua Tí Hon chia cho một.  a: nhà hai gian mái cong xanh ngọc, gian trái là phòng Cốm, gian phải là phòng tiệc, giữa có cửa tò vò (x -12) · b: ga tàu hoàng gia (x 0) · c: cửa hàng hình hộp quà của Khoai (trái), sân cát (phải) (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from worldlib import _sbox
W = World('/home/user/book/ch01', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=101, path='brick', theme_over=dict(leaf=['#3f9468', '#6cb45c', '#a0cc5c', '#cfe888'], flowers=dict(butter=1.1, pink=1.1, daisy=1.2, blue=.6)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886'
# bản nhẹ của chậu, bụi, bồn hoa: hoa là hạt 8 tam giác
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', plant, ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def shr(W, x, z, s=.4, fl=None, n=5):
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, nn: mix('#3f9454', '#a8dc62', ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.24)
    if fl: q = [W.rs.uniform(.45,.95) for _ in range(8)]; dots(W, [(x+math.cos(math.pi*(k+.5)/8)*q[k]*s, y+(.57+.5*math.sin(math.pi*(k+.5)/8)*q[k])*s, z+.50*s-.16*s*q[k]) for k in range(8)], .046, fl)
def bonhoa(cx, y, z, w):
    W.box((cx,y,z), (w,.16,.20), '#c49464', 'wood'); m = int(w/.15)
    W.add([ell((cx-w/2+.10+.20*i, y+.10, z), .12,.075,.10) for i in range(int((w-.05)/.2))], lambda P, n: mix('#3f9454', '#94d054', ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    for j, f in enumerate(('#f29eb6','#fff6ec','#ffd85a')): dots(W, [(cx-w/2+.07+(w-.14)*k/(m-1), y+.17+.03*(k%2), z+.07-.05*(k%2)) for k in range(m) if k % 3 == j], .045, f)
def bong(x, y, z, r, c, y0):      # bóng bay có dây
    W.add(ell((x,y,z), r, r*1.16, r), lambda P, n: mix(mix(c, '#5a4a6a', np.array([.16]))[0], mix(c, '#ffffff', np.array([.45]))[0], ss(n[:,1]*.7+n[:,2]*.4, -.7, 1.0)), res=.5); W.add(tube([(x,y-r*1.15,z), (x+.03,(y+y0)/2,z+.02), (x,y0,z)], .006), CR, res=.2)
def goi(x, y, z, w, d, h, c): W.add(ell((x,y+h/2,z), w/2, h*.62, d/2), lambda P, n: mix(c, '#fffaf0', ss(n[:,1], -.2, 1.1)*.4), res=.5)
def gau(x, y, z, s=1.0, c=('#b8845c','#e2b48c'), yaw=0):      # gấu bông tự nghĩ
    W.add([ell((0,.12*s,0), .095*s,.11*s,.085*s), ell((0,.27*s,.01*s), .085*s,.078*s,.078*s)]+[ell((q*.065*s,.335*s,0), .030*s) for q in (-1,1)]+[ell((q*.085*s,.05*s,.07*s), .040*s,.038*s,.055*s) for q in (-1,1)]+[ell((q*.105*s,.15*s,.03*s), .032*s,.055*s,.035*s) for q in (-1,1)], lambda P, n: mix(c[0], c[1], ss(n[:,1]*.5+n[:,2]*.5, -.4, .9)), at=(x,y,z), yaw=yaw, res=.22); W.add([ell((0,.25*s,.075*s), .040*s,.032*s,.025*s), ell((0,.12*s,.070*s), .055*s,.065*s,.030*s)], '#fff0dc', at=(x,y,z), yaw=yaw, res=.2); W.add([ell((q*.032*s,.285*s,.080*s), .0095*s) for q in (-1,1)]+[ell((0,.262*s,.099*s), .011*s,.008*s,.008*s)], '#3c3038', at=(x,y,z), yaw=yaw, res=.16)
def hien(x, y, z, w, d, c0, c1, drop, n):      # mái hiên sọc không che nắng, để kệ và mặt người bên trong sáng
    for k in range(n):
        a, b = x-w/2+k*w/n, x-w/2+(k+1)*w/n; c = c0 if k % 2 else c1; W.mesh([(a,y,z),(b,y,z),(b,y-drop,z+d),(a,y-drop,z+d),(b,y-drop-.14,z+d+.01),(a,y-drop-.14,z+d+.01)], [(0,3,2,1),(3,5,4,2)], c, 'distant', flip_to=(0,.7,.7), bake=False); W.mesh([(a,y-.02,z),(b,y-.02,z),(b,y-drop-.02,z+d),(a,y-drop-.02,z+d)], [(0,1,2,3)], c, 'distant', flip_to=(0,-1,0), bake=False)
def khoi(x, y, z, s, c, yaw=0): W.add(_sbox((0,s/2,0), s/2,s/2,s/2,(0,0,0)), lambda P, n: mix(mix(c, '#5a4a6a', np.array([.12]))[0], mix(c, '#ffffff', np.array([.22]))[0], ss(n[:,1]*.6+n[:,2]*.6, -.4, .7)), at=(x,y,z), yaw=yaw)
def ke(x, z, w, h, d, rows, col, fill): W.shelf(x, z, w, h, d, rows, col, fill); W.box((x,W._floor(x,z)+h/2+.02,z-d/2+.030), (w-.08,h-.08,.008), '#fff0d6')
def denlong(x, y, z, r, c): W.lantern(x, y, z, r, c); W.add(cap((x,y+r*1.2,z), (x,y+r*1.2+.22,z), .005), '#8e6656', res=.2)
# ═════ a · nhà hai gian
W.zone('a'); H = 2.35; ZF = -.25; D_ = 3.0; ZB = ZF-D_
W.room(-2.08, ZF, 4.10, D_, H, wall=('plaster', '#fde9d6'), floor=('deck', '#f6dcb8'), rtype='none', posts='#fffaf0', beam='#fffaf0', side=.50, fy=.06)
W.room(2.08, ZF, 4.10, D_, H, wall=('plaster', '#d3ece2'), floor=('floortile', '#fff4e2'), rtype='none', posts='#fffaf0', beam='#fffaf0', side=.50, fy=.06)
W._rp = 'distant'; W.mesh = lambda *a, **k: World.mesh(W, *a, **{**k, 'bake': False}); W.add = lambda *a, **k: World.add(W, *a, **{**k, 'bake': False}); W._roof(-4.15, 4.15, ZF+.05, ZB, H+.10, 3.72, 'x', .42, 'curvedtile', '#5fb4ac', curve_=.62, ridge='#3f8f92'); W._rp = 'roof'; del W.mesh, W.add      # mái không đổ bóng: hai gian sáng, mặt người rõ
for s in (-1, 1): W.mesh([(s*4.13,H,ZF),(s*4.13,H,ZB),(s*4.13,3.6,(ZF+ZB)/2)], [(0,1,2)], '#fff2dc', 'architecture', 'plaster', flip_to=(s,0,0)); W.ball((s*4.55,2.62,ZF+.42), .085, YE)
W.ball((0,3.98,(ZF+ZB)/2), .15, YE); W.add(cap((0,3.98,(ZF+ZB)/2), (0,4.35,(ZF+ZB)/2), .05, .008), YE, res=.4)
# cửa tò vò giữa hai gian: vách sau có sẵn tới z -1.75, vòm từ đó ra cột trước
z0, z1, yv = -1.75, -.36, 1.38; r_ = (z1-z0)/2; zc = (z0+z1)/2; A_ = np.linspace(0, math.pi, 13); arc = [(zc+r_*math.cos(a), yv+r_*.78*math.sin(a)) for a in A_]
for sx, c in ((-1, '#fde9d6'), (1, '#d3ece2')):
    for (za, ya), (zb_, yb) in zip(arc, arc[1:]): W.mesh([(sx*.05,ya,za),(sx*.05,yb,zb_),(sx*.05,H,zb_),(sx*.05,H,za)], [(0,1,2,3)], c, 'architecture', 'plaster', flip_to=(sx,0,0))
W.add(tube([(0,yv+.02+(y-yv)*1.0,z) for z, y in arc], .058), YE if 0 else '#f6c05c', 'trim', res=.5); W.add([cyl((0,.06,z), (0,yv+.03,z), .058, n=14) for z in (z0+.0, z1)], '#f6c05c', 'trim', res=.5); W.block(0, z1+.02, .08)
W.add(extr(star(.13,.06), .05, (0,yv+r_*.78+.06,zc), (0,90,0)), CO, res=.5)
# ── gian trái: phòng Cốm
X = -2.08; F = .06
W.window(X-.95, 1.42, ZB+.01, 1.05, .95); W.curtain(X-.95, 1.98, ZB+.10, 1.5, 1.12, '#f6b0a0'); bonhoa(X-.95, .86, ZB+.13, 1.0)
W.box((X-1.18,F+.15,-2.55), (1.55,.22,.98), WD, 'wood'); W.box((X-1.98,F+.42,-2.55), (.08,.74,1.04), WD, 'wood'); W.box((X-.40,F+.26,-2.55), (.07,.40,1.04), WD, 'wood'); W.add([ball((X-1.98,F+.82,-2.55+s*.48), .055) for s in (-1,1)]+[ball((X-.40,F+.49,-2.55+s*.48), .045) for s in (-1,1)], CO, res=.4); W.block(X-1.18, -2.55, .85, .52)
W.add(box((X-1.18,F+.31,-2.55), .74,.09,.46,.06), CR, res=.7)
P4 = [hexrgb(c) for c in ('#f6a8b8', '#fff2dc', '#8cc8d8', '#fbd27a', '#a8d8b0')]
def chan(P, n): i = np.floor((P[:,0]-W.x0*(np.abs(P[:,0]).mean() > 8))/.155+40).astype(int); j = np.floor(P[:,2]/.155+40).astype(int)+np.floor(P[:,1]/.13).astype(int); return np.array(P4)[(i*2+j*3) % 5]
xs = np.linspace(X-1.38, X-.46, 19); zs = np.linspace(-3.02, -2.05, 17); Vq = [(x, F+.425+.018*math.sin(x*9)*math.sin(z*8)-(.0 if z < -2.12 else .30*((z+2.12)/.07)), min(z, -2.12)+(.0 if z < -2.12 else .055*min(1,(z+2.12)/.02))) for z in zs for x in xs]; W.mesh(Vq, [(j*19+i, j*19+i+1, (j+1)*19+i+1, (j+1)*19+i) for j in range(16) for i in range(18)], chan, flip_to=(0,1,.6), smooth_=True)
goi(X-1.66, F+.38, -2.62, .38, .66, .16, '#8cc8d8'); goi(X-1.55, F+.42, -2.38, .30, .34, .15, '#f6a8b8'); gau(X-1.30, F+.43, -2.30, .82, yaw=12)
ke(X+1.30, -3.02, 1.05, 1.46, .32, 4, '#ecc79c', 'mix'); vaseL(W, X+1.55, F+1.46, -3.0, '#f0826c', '#ffd85a', .9)
W.box((X+.28,F+.27,-2.98), (.62,.50,.40), '#8cc8c4', 'wood'); W.box((X+.28,F+.54,-2.98), (.70,.05,.46), CR, 'wood'); W.add([box((X+.28,F+.18+.20*k,-2.775), .25,.080,.008,.004) for k in (0,1)], '#fff2dc', res=.4); W.add([ball((X+.28,F+.18+.20*k,-2.76), .020) for k in (0,1)], YE, res=.35); W.block(X+.28, -2.98, .34, .22)
W.add(lathe(curve([(0,0),(.09,0),(.055,.05),(.025,.15),(.025,.20)],3), (X+.18,F+.565,-2.98)), CO, res=.45); W.add(lathe(curve([(.145,0),(.115,.10),(.065,.17)],3), (X+.18,F+.75,-2.98)), '#fff0c0', two=True, res=.5); W.add(ell((X+.18,F+.80,-2.98), .055), '#ffe9a8', 'glow', res=.4); clockL(W, X+.28, 1.95, ZB+.03, .15, '#f0826c'); W.books(X+.38, F+.565, -2.95, 3, .7, lying=True)
W.picture(X+1.08, 1.93, ZB+.02, .48, .36, 'hill', '#f6c05c'); W.picture(X+1.62, 1.93, ZB+.02, .40, .36, 'sea', '#8cc8c4')
W.rug(X-.32, -1.05, 2.35, 1.35, '#f6b8a8', '#fff6e6', '#6cb4c0')
for k, (dx, dz, c) in enumerate(((-1.62,-1.72,'#f6c05c'), (-1.46,-1.60,'#f0826c'), (-1.55,-1.67,'#6cb4c0'))): khoi(X+dx, F+(.15 if k == 2 else 0), dz, .15, c, 14+k*23)
W.ball((X-.22,F+.12,-1.92), .12, '#f0826c'); W.add(ring((X-.22,F+.12,-1.92), .121, .010, axis='z', n=18), CR, res=.3)
wbasket(W, X+.72, -2.55, .17, .22, '#d8a868', fill='#8cc8d8'); W.block(X+.72, -2.55, .18)
for k in range(9): x = X-1.75+.44*k; y = 2.16-.10*math.sin(math.pi*((k*.44) % 1.76)/1.76); W.add(extr(star(.055,.024), .014, (x,y,ZF-.20)), (YE,PK,'#8cc8d8')[k % 3], res=.35)
for k in range(2): W.add(tube([(X-1.75+1.76*k+1.76*t, 2.24-.10*math.sin(math.pi*t), ZF-.21) for t in np.linspace(0,1,8)], .006), CR, res=.2)
W.hanglamp(X+.35, 1.78, -1.75, '#f6c05c', .36)
# ── gian phải: phòng tiệc
X = 2.10
W.table(X+.05, -1.75, 2.40, .64, .38, id='bantiec', col=WD, y=F); W.box((X+.05,F+.382,-1.75), (2.44,.012,.68), '#fffaf0'); W.box((X+.05,F+.31,-1.405), (2.44,.15,.012), '#fffaf0'); W.box((X+.05,F+.3885,-1.75), (2.445,.003,.44), '#f7b3a4'); W.add([box((X+.05,F+.3885,-1.75+q*.232), 1.222,.0015,.010,.001) for q in (-1,1)], YE, res=.3); W.box((X+.06,F+.05,-2.44), (2.32,.10,.60), '#8cc8c4', 'wood'); W.box((X+.06,F+.105,-2.44), (2.36,.02,.64), CR, 'wood'); W.deck(X-1.12, X+1.24, -2.76, -2.12, F+.115); W.add([extr([(-.10,0),(.10,0),(0,-.11)], .010, (X+.05-1.10+.20*k,F+.24,-1.400)) for k in range(12)], '#f6a08c', res=.4); W.add([ball((X+.05-1.00+.20*k,F+.26,-1.392), .014) for k in range(11)], YE, res=.25)
W.window(X-.95, 1.45, ZB+.01, .86, .86); W.curtain(X-.95, 1.98, ZB+.10, 1.16, 1.02, '#6cb4c0', '#fff4e4'); W.window(X+1.10, 1.45, ZB+.01, .86, .86); W.curtain(X+1.10, 1.98, ZB+.10, 1.16, 1.02, '#6cb4c0', '#fff4e4')
W.sign('Tiệc Mừng Vua', (X, H+.10, ZF+.16), 1.42, .30, bg='#e87a64'); W.sign('Phòng Của Cốm', (-2.08, H+.10, ZF+.16), 1.42, .30, bg='#3f8fa8'); W.picture(X+.08, 1.86, ZB+.02, .46, .40, 'flower', '#f6c05c')
W.box((X+.08,F+.33,-3.03), (1.0,.62,.34), '#8cc8c4', 'wood'); W.box((X+.08,F+.66,-3.03), (1.08,.05,.40), CR, 'wood'); W.add([box((X+.08+s*.25,F+.33,-2.855), .20,.24,.008,.004) for s in (-1,1)], '#fff2dc', res=.4); W.add([ball((X+.08+s*.07,F+.36,-2.84), .020) for s in (-1,1)], YE, res=.35); W.block(X+.08, -3.03, .52, .2)
W.teaset(X-.18, F+.685, -2.98, '#f0826c', 1.1)
for k, (r0, y0) in enumerate(((.17,0), (.125,.13), (.08,.25))): W.add(cyl((X+.36,F+.70+y0,-3.02), (X+.36,F+.70+y0+.12,-3.02), r0, n=18), ('#fff2dc','#f6a8b8','#fff2dc')[k], res=.5); dots(W, [(X+.36+r0*math.sin(a),F+.70+y0+.115,-3.02+r0*math.cos(a)) for a in np.linspace(0, 6.28, 12)[:-1]], .021, ('#f6a8b8','#fff6e6','#f0826c')[k])
W.add(ball((X+.36,F+1.09,-3.02), .032), '#e8604c', res=.4)
ke(X-1.68, -3.04, .56, 1.15, .28, 3, '#ecc79c', 'jars'); ke(X+1.72, -3.04, .50, 1.15, .28, 3, '#ecc79c', 'pots')
bong(X-1.72, 1.86, -2.92, .15, CO, 1.24); bong(X-1.45, 1.70, -2.98, .13, YE, 1.24); bong(X+1.62, 1.74, -2.96, .14, PK, 1.24); bong(X+1.82, 1.92, -2.92, .15, '#6cb4d8', 1.24)
for (p, q, n, sg) in (((X-1.98,2.24,-.55), (X+1.98,2.24,-.55), 13, .22), ((X-1.98,2.22,-1.75), (X+1.98,2.22,-1.75), 12, .30)): W.bunting(p, q, n, sg, ('#f27a6a','#ffd85a','#7ab4ec','#82c086','#f29eb6'))
W.rug(X+.05, -1.55, 3.3, 1.85, '#f6c878', '#fff6e6', '#f0907c', y=F-.006)
denlong(X-1.0, 1.80, -1.15, .11, '#f0826c'); denlong(X+1.15, 1.80, -1.15, .11, '#f2b84c')
# hộp quà mừng vua ở góc phải
for x, z, sz, c, c2 in ((X+1.72,-2.76,.30,'#6cb4d8','#fff6e6'), (X+1.76,-2.48,.19,'#f6c05c','#f0826c')): khoi(x, F, z, sz, c, 12); W.add([box((0,sz/2,0), sz*.10,sz/2+.006,sz/2+.006,.004), box((0,sz/2,0), sz/2+.006,sz/2+.006,sz*.10,.004)]+[ell((q*sz*.16,sz*1.10,0), sz*.17,sz*.10,sz*.09,(0,0,q*25)) for q in (-1,1)], c2, at=(x,F,z), yaw=12, res=.3)
W.block(X+1.74, -2.68, .17, .30)
# ── vườn trước và quanh nhà
for x, c, f in ((-4.72,'#4a88a6','#ffd85a'), (4.72,'#f0a878','#f29eb6')): pt(W, x, -.35, .2, .32, c, fl=f)
pt(W, -4.6, -1.15, .17, .26, '#f0a878', fl='#f29eb6'); shr(W, -5.5, -1.1, .48, fl='#f8c0d0', n=5); shr(W, 5.35, -1.3, .46, fl='#fff0b0', n=5); W.tree(-6.4, -3.4, 1.15); W.tree(5.4, -4.4, 1.05); W.fence(-7.6, -2.1, -5.1, -2.1); W.lamp(-5.05, -2.6, 1.9, '#4f7a8c'); W.bench(-6.35, -1.45, 1.1, '#5aa4b8'); W.rock(-7.4, -.9, .2)
W.house(-7.9, -7.0, w=3.2, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#fff2dc'), roof=('tiles', '#e08c74')); W.window(-8.5, 1.1, -7.0, .7, .7, shutters='#458a88'); W.door(-7.3, -7.0, .8, 1.7, '#4a8aa0')
# ═════ b · ga tàu hoàng gia
W.zone('b'); PZ0, PZ1 = -1.93, -.12; W.deck(-4.9, 4.5, PZ0, PZ1, .06)
W.box((-.2,.03,(PZ0+PZ1)/2), (9.4,.06,PZ1-PZ0), '#f3e8d6', 'stone', 'paving'); W.clear(-4.95, 4.55, PZ0-.05, PZ1+.05); W.rug(-.07, -.82, 3.75, .60, '#f0907c', '#fff2dc', '#f6c05c', y=.056); W.box((-.2,.062,PZ0+.10), (9.4,.010,.09), '#f6c05c'); W.box((-.2,.035,PZ1+.02), (9.44,.075,.07), '#e0d2ba', 'stone')
RX0, RX1, RZ = -5.9, 7.22, -2.42      # đường ray chạy suốt sang cửa hàng
W.mesh([(RX0,.012,RZ+.44),(RX1,.012,RZ+.44),(RX1,.012,RZ-.44),(RX0,.012,RZ-.44)], [(0,1,2,3)], '#e0d0b8', 'stone', 'cobble', flip_to=(0,1,0)); W.clear(RX0-.1, RX1+.1, RZ-.52, RZ+.50)
W.add([_sbox((x,.030,RZ), .055,.022,.33, (0,0,0)) for x in np.arange(RX0+.15, RX1, .34)], '#a8805c', 'wood', res=.3); W.add([_sbox(((RX0+RX1)/2,.066,RZ+s*.215), (RX1-RX0)/2,.016,.022, (0,0,0)) for s in (-1,1)], '#8a9cb4', 'prop', res=.3)
for x, s in ((RX0-.05,1), (RX1+.05,-1)): W.box((x,.24,RZ), (.10,.13,.66), '#f0826c', 'wood'); W.add([box((x-s*.04,.15,RZ+q*.2), .05,.15,.04,.008) for q in (-1,1)], '#8e6656', res=.4); W.add([cyl((x+s*.05,.24,RZ+q*.2), (x+s*.12,.24,RZ+q*.2), .05, n=12) for q in (-1,1)], YE, res=.4)
W.deck(-3.86, 2.40, RZ-.22, RZ+.22, .42)      # sàn trong các toa: vua đứng lên được
# nhà ga nhỏ có tháp đồng hồ sau đoàn tàu
W.house(-.9, -3.55, w=4.4, d=2.2, wh=1.95, rh=2.95, axis='x', wall=('plaster', '#fff0d6'), roof=('tiles', '#e88a74'), ridge='#c05c50', base='#dcd4c4')
for x in (-2.55, -1.65, -.15, .75): W.window(x, 1.30, -3.55, .54, .74, shutters='#5aa4b8')
W.door(-.90, -3.55, .72, 1.62, '#3c80a6'); bonhoa(-2.10, .84, -3.43, 1.2); bonhoa(.30, .84, -3.43, 1.2)
W.box((-.9,2.42,-3.62), (.98,1.90,.92), '#fff0d6', 'architecture', 'plaster'); W._rp = 'roof'; W.add(lathe([(.78,0),(.40,.36),(.0,.98)], (-.9,3.36,-3.62), n=4) if 0 else cyl((-.9,3.36,-3.62), (-.9,4.10,-3.62), .74, .02, n=4), '#5fb4ac', 'roof', res=1); W.add(cap((-.9,4.05,-3.62), (-.9,4.38,-3.62), .03, .01), YE, res=.4)
clockL(W, -.9, 2.98, -3.15, .27, '#f0826c'); W.sign('Ga Hoàng Gia', (-.9, 2.44, -3.10), 1.42, .30, bg='#3f8fa8')
W.awning(-.9, 1.92, -3.54, 3.9, .52, '#f0907c', CR, .16, 13)
# cột treo cờ và giỏ hoa hai đầu sân ga
for x in (-4.45, 4.05):
    W.cyl((x,.06,-1.72), .042, 2.10, '#fffaf0', prof='trim'); W.cyl((x,.06,-1.72), .11, .10, '#8cc8c4', prof='trim'); W.ball((x,2.20,-1.72), .075, YE); W.block(x, -1.72, .1)
hangpot(W, -4.13, 1.42, -1.72, '#f29eb6'); hangpot(W, 3.73, 1.42, -1.72, '#ffd85a'); W.add([cap((-4.45,1.86,-1.72), (-4.05,1.86,-1.72), .018), cap((4.05,1.86,-1.72), (3.65,1.86,-1.72), .018)], CR, res=.3)
W.bunting((-4.45,2.12,-1.72), (4.05,2.12,-1.72), 26, .30); W.cyl((-.2,.06,-1.86), .030, 2.24, '#fffaf0', prof='trim') if 0 else None
# bàn thư kí nhỏ, ống cắm vé
BX, BZ = 2.20, -.66; W.box((BX,.06+.11,BZ), (.62,.22,.30), '#8cc8c4', 'wood'); W.box((BX,.06+.24,BZ), (.72,.045,.38), CR, 'wood'); W.add(extr([(-.05,0),(-.06,.075),(-.028,.040),(0,.09),(.028,.040),(.06,.075),(.05,0)], .012, (BX,.12,BZ+.152)), YE, res=.4); W.block(BX, BZ, .36, .19); W.clear(BX-.4, BX+.4, BZ-.22, BZ+.22); W.mark('banve', BX, .3225, BZ); W.add(box((BX,.3225+.016,BZ), .30,.016,.050,.004), '#e8a070', res=.4)
# hành lí, ghế, chậu hoa, đèn
def vali(x, y, z, w, h, d, c, yaw=0): W.add(box((0,h/2,0), w/2,h/2,d/2,.03), c, at=(x,y,z), yaw=yaw, res=.6); W.add([box((s*w*.28,h/2,0), .018,h/2+.004,d/2+.004,.004) for s in (-1,1)]+[cap((-.07,h+.035,0), (.07,h+.035,0), .012), cap((-.07,h,0), (-.07,h+.035,0), .010), cap((.07,h,0), (.07,h+.035,0), .010)], '#fff2dc', at=(x,y,z), yaw=yaw, res=.35)
vali(3.72, .06, -1.38, .50, .34, .22, '#f0907c', 8); vali(3.78, .40, -1.38, .36, .24, .20, '#5aa4b8', -6); vali(3.78, .06, -1.00, .30, .26, .18, '#f6c05c', 24); W.block(3.76, -1.28, .30, .22)
W.bench(-5.70, -1.95, 1.0, '#5aa4b8'); W.lamp(-3.55, -3.12, 1.95, '#4f7a8c'); W.lamp(2.2, -3.12, 1.95, '#4f7a8c'); pt(W, -4.45, -.55, .18, .30, '#f0a878', fl='#ffd85a'); pt(W, 4.05, -.50, .18, .30, '#4a88a6', fl='#f29eb6')
# cột tín hiệu, bồn nước, cây sau ga
W.cyl((3.35,0,-3.25), .05, 2.1, CR, prof='trim'); W.box((3.57,1.86,-3.25), (.52,.13,.04), '#f0826c'); W.box((3.75,1.86,-3.225), (.07,.13,.01), CR); W.add([cyl((3.35,1.55,-3.19), (3.35,1.55,-3.15), .085, n=16)], '#8cd8a8', res=.5); W.ball((3.35,2.14,-3.25), .06, YE)
TX, TZ = 4.75, -4.4; W.add([cap((TX+sx*.50,0,TZ+sz*.42), (TX+sx*.42,1.45,TZ+sz*.35), .055) for sx in (-1,1) for sz in (-1,1)], WD, 'wood', res=.4); W.add(cyl((TX,1.45,TZ), (TX,2.45,TZ), .66, n=26), lambda P, n: mix('#5aa4b8', '#9cd4d8', ss(np.sin(np.arctan2(P[:,2]-TZ, P[:,0]-P[:,0].mean())*22), -.4, .6)), 'wood', res=.8); W.add(cyl((TX,2.45,TZ), (TX,3.0,TZ), .78, .04, n=26), '#e88a74', 'roof', res=.8); W.add([cyl((TX,y-.022,TZ), (TX,y+.022,TZ), .678, n=22) for y in (1.62,2.28)], YE, res=1)
W.tree(-4.4, -4.6, 1.2); W.tree(2.3, -5.4, 1.1); W.tree(6.8, -4.6, 1.0); W.tree(-5.6, -3.7, .95); shr(W, 3.9, -3.35, .44, fl='#f8c0d0', n=5); shr(W, 1.95, -3.35, .40, fl='#fff0b0', n=5); shr(W, -3.8, -3.3, .42, fl='#f8c0d0', n=5); shr(W, 6.0, -3.30, .42, fl='#fff0b0', n=5); W.fence(4.9, -3.2, 7.2, -3.2); W.fence(-5.9, -3.15, -4.3, -3.15)
shr(W, 4.95, -1.45, .40, fl='#f8c0d0', n=5); W.rock(5.05, -.80, .16)
# ═════ c · cửa hàng hộp quà (trái) và sân cát (phải)
W.zone('c'); SX, SZ, SW, SD, SH_ = -2.70, -1.02, 3.30, 2.05, 2.02
W.room(SX, SZ, SW, SD, SH_, wall=('plaster', '#fff0dc'), floor=('deck', '#f6dcb8'), rtype='none', posts='#f0826c', beam='#f6c05c', side=.8, fy=.06, oh=.16)
W.box((SX,SH_+.30,SZ-SD/2), (SW+.50,.20,SD+.40), '#f0907c', 'distant', bake=False); W.box((SX,SH_+.30,SZ+.235), (.36,.205,.02), YE, 'distant', bake=False); W.box((SX,SH_+.405,SZ-SD/2), (.36,.012,SD+.42), YE, 'distant', bake=False)
# nơ to trên nắp hộp
NY, NZ = SH_+.41, SZ-.55; W.add([ell((SX+s*.36,NY+.30,NZ), .36,.24,.17,(0,0,s*24)) for s in (-1,1)], lambda P, n: mix('#e8a030', '#ffdc78', ss(n[:,1]*.7+n[:,2]*.5, -.6, .9)), 'distant', bake=False, res=.5); W.add([ell((SX+s*.38,NY+.30,NZ+.14), .20,.12,.07,(0,0,s*24)) for s in (-1,1)], '#d88c34', 'distant', bake=False, res=.38); W.add(ell((SX,NY+.20,NZ+.05), .15,.15,.15), '#ffce54', 'distant', bake=False, res=.38); W.add([ell((SX+s*.28,NY+.03,NZ+.30), .24,.045,.10,(0,s*-30,s*-10)) for s in (-1,1)], '#f6bc48', 'distant', bake=False, res=.38)
hien(SX, SH_+.02, SZ+.04, SW+.25, .56, '#5aa4b8', CR, .22, 12); W.sign('Đồ Chơi Của Khoai', (SX, SH_+.30, SZ+.30), 1.72, .30, bg='#3f8fa8')
SB = SZ-SD
ke(SX-1.08, SB+.22, .95, 1.62, .34, 4, '#ecc79c', 'boxes'); ke(SX+1.08, SB+.22, .95, 1.62, .34, 4, '#ecc79c', 'none')
for i, (dx, c) in enumerate(((-.30,('#b8845c','#e2b48c')), (.0,('#8a9cc0','#c4d0ea')), (.30,('#d88c9c','#f6c4cc')))): gau(SX+1.08+dx, F+.03+.39*2+.05, SB+.24, .78, c)
for i in range(4): W.ball((SX+1.08-.33+.22*i,F+.03+.39*3+.05+.075,SB+.24), .078, res=.3, col=('#f0826c','#6cb4d8','#f6c05c','#82c086')[i]); khoi(SX+1.08-.33+.22*i, F+.05+.39, SB+.24, .13, ('#f6c05c','#f29eb6','#82c086','#6cb4d8')[i], 12*i); W.add([cyl((SX+1.08-.33+.22*i,F+.06+.03*k,SB+.24), (SX+1.08-.33+.22*i,F+.09+.03*k,SB+.24), .085-.022*k, n=9) for k in range(3)], ('#f29eb6','#f6c05c','#6cb4d8','#f0826c')[i], res=1)
W.box((SX,F+.30,SB+.36), (.92,.56,.34), '#f6a898', 'wood'); W.box((SX,F+.60,SB+.36), (1.0,.05,.40), CR, 'wood'); W.block(SX, SB+.36, .50, .2); W.picture(SX, 1.52, SB+.02, .62, .44, 'boat', '#f6c05c')
for k, c in enumerate(('#e8604c','#f2b84c','#3f9c84')):      # ba lọ bi trên quầy
    x = SX-.28+.28*k; W.add(lathe([(.085,0),(.092,.03),(.092,.15),(.070,.17),(.070,.19)], (x,F+.625,SB+.38)), '#d8f0f8', res=.45); dots(W, [(x+.052*math.cos(a+j)*1.35,F+.655+.040*j,SB+.38+.058*math.sin(a+j)*1.35) for j in range(3) for a in (.6,1.7,2.6,5.2)], .024, c); W.cyl((x,F+.815,SB+.38), .076, .028, YE)
denlong(SX-.9, 1.46, SZ-.55, .10, '#f2b84c'); denlong(SX+.9, 1.46, SZ-.55, .10, '#f0826c')
W.paving(SX-1.95, SX+1.95, SZ+.08, -.05, 'paving', '#f8ead6'); W.rug(SX, -.52, 3.05, .82, '#8cc8d0', '#fff6e6', '#f6b46c', y=.014)
# hộp quà, chong chóng, ngựa gỗ hai bên cửa
for x, z, s, c, c2 in ((SX-1.98,-1.22,.34,'#6cb4d8','#fff6e6'), (SX-2.02,-.80,.22,'#f29eb6','#ffc84a')): khoi(x, 0, z, s, c, 14); W.add([box((0,s/2,0), s*.10,s/2+.006,s/2+.006,.004), box((0,s/2,0), s/2+.006,s/2+.006,s*.10,.004)]+[ell((q*s*.16,s*1.10,0), s*.17,s*.10,s*.09,(0,0,q*25)) for q in (-1,1)], c2, at=(x,0,z), yaw=14, res=.4); W.block(x, z, s*.62); W.clear(x-s,x+s,z-s,z+s)
def chongchong(x, z, h, cs, y=0): W.add(cap((x,y,z), (x,y+h,z), .014), CR, res=.3); [W.add(extr([(0,0),(.13,.035),(.115,.125)], .012, (x,y+h,z+.02), (0,0,k*72)), cs[k % len(cs)], res=.3) for k in range(5)]; W.ball((x,y+h,z+.04), .022, YE)
chongchong(SX+1.88, -1.18, .95, ('#f0826c','#ffc84a','#6cb4d8')); chongchong(SX+2.08, -1.02, .72, ('#f29eb6','#82c086','#ffc84a')); pt(W, SX+1.95, -1.45, .16, .26, '#f0a878', fl='#ffd85a'); W.block(SX+1.98, -1.2, .16)
# ── sân cát
QX0, QX1, QZ0, QZ1 = .55, 4.95, -3.0, -.28; W.deck(QX0+.05, QX1-.05, QZ0, QZ1, .05); W.clear(QX0-.15, QX1+.15, QZ0-.15, QZ1+.12)
nx, nz = 27, 17; V_ = [(QX0+(QX1-QX0)*i/(nx-1), .05+.020*float(noise2(i*.85, j*.85, 1.0, 5)), QZ0+(QZ1-QZ0)*j/(nz-1)) for j in range(nz) for i in range(nx)]; W.mesh(V_, [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)], lambda P, n: mix('#f0d8a8', '#fdeecb', ss(nz3(P, 3.2)+nz3(P, 14)*.5, -.7, .8)), 'stone', flip_to=(0,1,0), smooth_=True)
def khuc(xa, za, xb, zb, r, c): W.add(cap((xa,r*.75,za), (xb,r*.75,zb), r), lambda P, n: mix('#a8785c', c, ss(n[:,1], -.5, .6)), 'wood', res=.5)
khuc(QX0, QZ0, QX1, QZ0, .10, '#e2b886'); khuc(QX0, QZ0, QX0, QZ1-.55, .09, '#e2b886'); khuc(QX1, QZ0, QX1, QZ1, .09, '#e2b886')
for i, x in enumerate(np.arange(QX0+.12, QX1, .27)): W.add(ell((x,.030,QZ1+.03), .125,.050,.085), res=.26, col=('#f0a08c','#fbe2b0','#8cc8d0')[i % 3])
# lâu đài cát, dù che, phao, bóng (xô xẻng là đồ rời: props.py)
def cat(P, n): return mix('#d8ac74', '#fbe4b4', ss(n[:,1]*.5+n[:,2]*.4+n[:,0]*-.2+nz3(P, 18)*.15, -.5, .9))
LX, LZ = 4.10, -2.55; W.add([cyl((LX+dx,.05,LZ+dz), (LX+dx,.05+h,LZ+dz), r*1.08, r, n=20) for dx, dz, r, h in ((-.36,.10,.15,.52), (.36,.10,.15,.52), (0,-.08,.21,.80))]+[box((LX,.22,LZ+.10), .36,.17,.09,.02), box((LX,.11,LZ+.05), .60,.06,.30,.03)], cat, 'stone', res=.7); W.add([cyl((LX+dx,.05+h,LZ+dz), (LX+dx,.05+h+r*1.5,LZ+dz), r*1.12, .01, n=20) for dx, dz, r, h in ((-.36,.10,.15,.52), (.36,.10,.15,.52), (0,-.08,.21,.80))], cat, 'stone', res=.7); W.add([cap((LX,1.14,LZ-.08), (LX,1.40,LZ-.08), .010)], CR, res=.25); W.mesh([(LX+.01,1.40,LZ-.08),(LX+.01,1.27,LZ-.08),(LX+.19,1.335,LZ-.08)], [(0,1,2)], CO, 'trim', flip_to=(0,0,1), bake=False); W.add([cyl((LX,.05,LZ+.17), (LX,.22,LZ+.17+.035), .075, n=14)], '#a87c54', res=.4); W.block(LX, LZ, .62, .32)
UX, UZ = 1.00, -2.52; W.add(cap((UX,0,UZ), (UX+.16,1.98,UZ), .032), CR, res=.4); W.block(UX, UZ, .12)
for k in range(8): a, b = k*math.pi/4, (k+1)*math.pi/4; q = lambda t, r, y: (UX+.16+r*math.cos(t)-.0, y, UZ+r*math.sin(t)); W.mesh([(UX+.16,2.06,UZ), q(a,.52,1.92), q(b,.52,1.92), q(a,.92,1.68), q(b,.92,1.68), q(a,.92,1.60), q(b,.92,1.60)], [(0,1,2),(1,3,4,2),(3,5,6,4)], ('#f0826c','#fffaf0')[k % 2], 'roofo', flip_to=(0,1,0)); W.mesh([(UX+.16,2.05,UZ), q(a,.92,1.67), q(b,.92,1.67)], [(0,1,2)], ('#f0a08c','#fff2e0')[k % 2], 'roofo', flip_to=(0,-1,0))
W.ball((UX+.16,2.09,UZ), .05, YE); W.add(ell((1.52,.19,-2.62), .15), lambda P, n: np.array([hexrgb(c) for c in ('#f0826c','#fffaf0','#6cb4d8','#fffaf0','#ffc84a','#fffaf0')])[(np.floor(np.arctan2(P[:,1]-.19, P[:,0]-np.median(P[:,0]))/(math.pi/3))+3).astype(int) % 6], res=.8); W.block(1.52, -2.62, .15); lifering(W, 2.02, .16, -2.88, .17)
# sau sân cát: cầu trượt, hàng rào, cây; bên phải cổng hoa
GX, GZ = 2.75, -4.35; W.add([box((GX-.95+s*.28,.75,GZ), .035,.75,.035,.01) for s in (-1,1)]+[box((GX-.95+s*.28,.75,GZ-.5), .035,.75,.035,.01) for s in (-1,1)], CR, 'trim', res=.5); W.box((GX-.95,1.46,GZ-.25), (.66,.06,.60), '#5aa4b8'); W.add([box((GX-.95+s*.30,1.72,GZ-.25), .022,.24,.28,.01) for s in (-1,1)], '#f6c05c', res=.4); W.add(cyl((GX-.95,1.98,GZ-.25), (GX-.95,2.50,GZ-.25), .56, .02, n=4), '#5fb4ac', 'roof', res=1)
W.mesh([p for t in np.linspace(0,1,12) for p in ((GX-.62+1.85*t,1.46-1.32*(t**1.15)+.10*math.sin(t*6.28)*.6,GZ-.02), (GX-.62+1.85*t,1.46-1.32*(t**1.15)+.10*math.sin(t*6.28)*.6,GZ-.50))], [(2*i,2*i+2,2*i+3,2*i+1) for i in range(11)], '#ffce54', flip_to=(0,1,0), smooth_=True); W.add([tube([(GX-.62+1.85*t,1.53-1.32*(t**1.15)+.10*math.sin(t*6.28)*.6,GZ+z) for t in np.linspace(0,1,12)], .035) for z in (-.02,-.50)], '#f0826c', res=.45); W.block(GX, GZ-.25, 1.4, .4); W.clear(GX-1.5, GX+1.5, GZ-.75, GZ+.25)
W.fence(.3, -3.45, 1.4, -3.45); W.fence(4.0, -3.45, 6.2, -3.45); W.tree(.2, -4.7, .95); W.tree(7.3, -4.6, 1.0); W.tree(-5.3, -4.5, 1.1); W.tree(-.35, -3.75, .85); shr(W, 5.75, -1.2, .46, fl='#f8c0d0', n=5); shr(W, 5.55, -2.45, .42, fl='#fff0b0', n=5); shr(W, -.15, -2.45, .40, fl='#f8c0d0', n=5); W.lamp(.12, -1.75, 1.85, '#4f7a8c'); W.bench(6.7, -1.55, 1.1, '#5aa4b8'); pt(W, 5.35, -.55, .18, .3, '#4a88a6', fl='#ffd85a')
W.house(-1.2, -7.2, w=3.4, d=2.4, wh=2.0, rh=3.3, axis='x', wall=('clapboard', '#cfe6e4'), roof=('tiles', '#e08c74')); W.window(-2.0, 1.1, -7.2, .7, .7, shutters='#e0895c'); W.door(-.6, -7.2, .8, 1.7, '#3f8fa8')
W.zone('all', 0); forest_dry(W, .72, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
