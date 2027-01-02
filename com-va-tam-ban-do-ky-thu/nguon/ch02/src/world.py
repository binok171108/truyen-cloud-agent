# Chương 2 · Chiếc thìa biến mất.  a: mặt tiền Nhà Én mái cong hai tai mèo, hàng rào, cổng có chuông (x -12) · b: bếp bánh màu bạc hà, bàn tiệc (x 0) · c: sảnh tường vàng bơ, cầu thang cong, hốc sau rèm nhung (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
import deco, kitchen
from kitchen import potrail, fridge, tilewall, jars, bowl, board, vegbasket, hood
W = World('/home/user/book/ch02', zones=dict(a=-12, b=0, c=12), theme='spring', seed=1202, path='brick', theme_over=dict(flowers=dict(butter=1.2, pink=1.2, daisy=1.3, blue=.8)))
track(W); small(W, 1.0)
_k0 = W._keep; NOSH = [False]
def _keep(ob, prof, tex, bake=True, zone=None): return _k0(ob, 'roofo' if NOSH[0] and prof in ('architecture', 'trim', 'roof', 'wood', 'prop') else prof, tex, bake, zone)      # vỏ phòng mở không hắt bóng gắt vào trong
W._keep = _keep
def sang(on): NOSH[0] = bool(on)
CR, SAN, SANN, VANG, HONG, LAM, NGOC, GO, GOD = '#fffaf0', '#f0826c', '#e47e68', '#ffc84a', '#f29eb6', '#4a88a6', '#458a88', '#e2b886', '#8e6656'
def hoi(P, n, a, b): return mix(a, b, ss(n[:,1]*.6+n[:,2]*.5, -.5, .9))
def shr(x, z, s=.4, fl=None):      # bụi tròn, hoa quay ra máy
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, nn: mix('#3f9454', '#a8dc62', ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.26)
    if fl: q = [W.rs.uniform(.45,.95) for _ in range(8)]; dots(W, [(x+math.cos(math.pi*(k+.5)/8)*q[k]*s, y+(.57+.5*math.sin(math.pi*(k+.5)/8)*q[k])*s, z+.50*s-.16*s*q[k]) for k in range(8)], .046, fl)
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', plant, ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def vongt(x, y, z, R_, w, col, n=22, d=.035, prof='trim', bake=True):      # vành tròn dẹt quay ra máy, nhẹ
    V_ = []; 
    for k in range(n): a = 2*math.pi*k/n; c, q = math.cos(a), math.sin(a); V_ += [(x+(R_-w)*c,y+(R_-w)*q,z), (x+(R_-w*.6)*c,y+(R_-w*.6)*q,z+d), (x+(R_+w*.6)*c,y+(R_+w*.6)*q,z+d), (x+(R_+w)*c,y+(R_+w)*q,z)]
    W.mesh(V_, [(4*k+j, 4*((k+1)%n)+j, 4*((k+1)%n)+j+1, 4*k+j+1) for k in range(n) for j in range(3)], col, prof, flip_to=(0,0,1), smooth_=True, bake=bake)
def meobui(x, z, s=.42):      # bụi cây tỉa hình mèo ngồi, dáng tự nghĩ
    y = W.h(W.x0+x, z); lk = lambda P, n: mix('#3f9454', '#a8dc62', ss(n[:,1]+nz3(P,7)*.6, -.4, .9))
    W.add([ell((x,y+.62*s,z), .62*s,.68*s,.52*s), ell((x,y+1.55*s,z+.05*s), .50*s,.44*s,.42*s)]+[cap((x+q*.26*s,y+1.85*s,z+.05*s), (x+q*.40*s,y+2.24*s,z+.05*s), .17*s, .04*s) for q in (-1,1)]+[cap((x+.52*s,y+.30*s,z-.05*s), (x+.98*s,y+.62*s,z-.05*s), .15*s, .11*s), cap((x+.98*s,y+.62*s,z-.05*s), (x+.92*s,y+1.05*s,z-.05*s), .11*s, .08*s)], lk, 'foliage', res=.34)
    dots(W, [(x+q*.19*s, y+1.60*s, z+.46*s) for q in (-1,1)], .062*s, '#3c3038'); dots(W, [(x, y+1.44*s, z+.48*s)], .055*s, HONG); W.clear(x-.6*s, x+.6*s, z-.6*s, z+.6*s); W.block(x, z, .55*s)
def bunt(p0, p1, n=12, sag=.25, y_=.15):
    q = [tuple(p0[i]+(p1[i]-p0[i])*t-(sag*math.sin(math.pi*t) if i == 1 else 0) for i in range(3)) for t in np.linspace(0,1,n+1)]; W.add(tube(q, .008), CR, res=.14)
    for k in range(n):
        a, b = q[k], q[k+1]; W.mesh([(a[0]+.02,a[1]-.004,a[2]+.006),(b[0]-.02,b[1]-.004,b[2]+.006),((a[0]+b[0])/2,(a[1]+b[1])/2-y_,(a[2]+b[2])/2+.01)], [(0,1,2)], ('#f27a6a','#ffd85a','#7ab4ec','#82c086','#f29eb6')[k % 5], 'trim', flip_to=(0,0,1), bake=False)
TAI = lambda x, y, w, h, s=1: [(x-w/2,y),(x+w/2,y),(x+w*.42,y+h*.30),(x+w*.20*1+s*w*.10,y+h*.78),(x+s*w*.16,y+h),(x+s*w*.02,y+h*.90),(x-w*.26,y+h*.55),(x-w*.44,y+h*.22)]      # tai mèo hơi nghiêng ra ngoài (s = 1 phải, -1 trái)
def tai(x, y, w, h, s): q = TAI(0, 0, w, h, 1); return [(x+s*a, y+b) for a, b in (q if s > 0 else q[::-1])]
def ghemeo(x, z, col, col2, yaw=0, y=None, s=1.0):      # ghế bành lưng có hai tai mèo
    y = W._floor(x, z) if y is None else y; C = lambda P, n: hoi(P, n, col, col2)
    W.add([box((0,.26,.02), .30,.09,.26,.05), box((0,.55,-.21), .30,.30,.07,.06)]+[box((q*.30,.34,.02), .065,.17,.26,.05) for q in (-1,1)], C, at=(x,y,z), yaw=yaw, scale=s, res=.6)
    W.add([extr(tai(q*.19, .80, .20, .20, q), .11, (0,0,-.21)) for q in (-1,1)], C, at=(x,y,z), yaw=yaw, scale=s); W.add([extr(tai(q*.19, .815, .11, .12, q), .02, (0,0,-.148)) for q in (-1,1)], '#ffd9d2', at=(x,y,z), yaw=yaw, scale=s)
    W.add([ell((0,.37,.05), .23,.055,.20)], CR, at=(x,y,z), yaw=yaw, scale=s, res=.4); W.add([cyl((a*.24,0,b*.20), (a*.24,.17,b*.20), .035) for a in (-1,1) for b in (-1,1)], GOD, at=(x,y,z), yaw=yaw, scale=s, res=.3); W.block(x, z, .34*s, .28*s)
def tubep(x, z, w, h, col, d=.52, n=3, sink=False): return deco.counter(W, x, z, w, h, col, '#fffaf0', d, n, '#f0c050', sink)

# ═════ a · mặt tiền Nhà Én
W.zone('a'); HX, HZ, HW, HD = .85, -2.35, 4.7, 2.5
x0, x1 = HX-HW/2, HX+HW/2; WH = 2.32
W._walls(x0, x1, HZ, HZ-HD, WH, WH, 'q', 'plaster', '#fdeadf'); W.box((HX,.13,HZ-HD/2), (HW+.14,.28,HD+.14), '#e6dcc8', 'stone')
W.clear(x0-.2, x1+.2, HZ-HD-.2, HZ+.25); W.block(HX, HZ-HD/2, HW/2+.08, HD/2+.08)
for x in (x0+.03, x1-.03): W.box((x, WH/2+.1, HZ+.01), (.17,WH-.12,.12), CR, 'trim')
W.box((HX,1.28,HZ+.03), (HW+.06,.09,.09), CR, 'trim'); dots(W, [(x, 1.235, HZ+.055) for x in np.arange(x0+.12, x1-.05, .125)], .060, CR, 'trim')
# mái gối tròn: mềm như mũ len, viền kem, vằn mèo mướp
RX, RZ, RCZ = HW/2+.36, HD/2+.36, HZ-HD/2
def cao(u, v): return WH-.02+1.34*max(0,(1-abs(u)**2.5))**.62*max(0,(1-abs(v)**2.6))**.60+.05*(abs(u)**8+abs(v)**8)
us = [-1,-.985,-.95,-.88,-.78,-.65,-.5,-.34,-.17,0,.17,.34,.5,.65,.78,.88,.95,.985,1]; vs = [1,.985,.95,.87,.74,.56,.34,.1,-.2,-.5,-.8,-.96,-1]
V_ = [(HX+u*RX, cao(u,v), RCZ+v*RZ) for v in vs for u in us]; n_ = len(us)
def maumai(P, n):
    x = P[:,0]-(W.x0+HX); z = P[:,2]; k = np.sin((P[:,1]*3.6+np.abs(x)*1.25+nz3(P,1.6)*.35)*3.4); c = mix('#e98f7c', '#f7ad98', ss(n[:,1]*.5+n[:,2]*.6, -.3, 1.0)); return mix(c, '#d97765', ss(k, .72, .90)*.55)
W.mesh(V_, [(j*n_+i, j*n_+i+1, (j+1)*n_+i+1, (j+1)*n_+i) for j in range(len(vs)-1) for i in range(n_-1)], maumai, 'roof', 'shingle', flip_to=(0,1,.3), smooth_=True)
W.mesh([(HX-RX,WH-.03,RCZ+RZ),(HX+RX,WH-.03,RCZ+RZ),(HX+RX,WH-.03,RCZ-RZ),(HX-RX,WH-.03,RCZ-RZ)], [(0,1,2,3)], '#f6ddcc', 'trim', flip_to=(0,-1,0), bake=False)
W.add([cap((HX-RX,WH+.03,RCZ+RZ-.02),(HX+RX,WH+.03,RCZ+RZ-.02),.075), cap((HX-RX,WH+.03,RCZ+RZ-.02),(HX-RX,WH+.03,RCZ-RZ),.075), cap((HX+RX,WH+.03,RCZ+RZ-.02),(HX+RX,WH+.03,RCZ-RZ),.075)], CR, 'trim', res=.4)
# hai tai mèo to trên mái
for s in (-1, 1):
    ex, ez = HX+s*1.42, HZ-.52; yb = 3.02
    W.clay([([extr(tai(0, 0, 1.24, 1.24, s), .30, (0,0,0))], lambda P, n: mix('#e58672', '#f8b19c', ss(n[:,2]*.6+n[:,1]*.6, -.4, 1.0)))], (ex,yb,ez), voxel=.045, tris=620, prof='roof')
    W.add(extr(tai(0, .16, .74, .80, s), .05, (0,0,.165)), lambda P, n: mix('#f7b9bf', '#ffdcd6', ss(P[:,1], .1, .9)), 'trim', at=(ex+s*.02,yb,ez))
# ống khói hình đuôi mèo cong
W.add(tube([(HX+1.95,2.7,-4.25),(HX+2.28,3.18,-4.25),(HX+2.42,3.62,-4.25),(HX+2.26,3.98,-4.25),(HX+1.98,4.06,-4.25)], .17, .13), lambda P, n: mix('#f2a48e', '#fff0de', ss(np.sin(P[:,1]*15), .1, .4)), 'roof', res=.6)
# hai cửa sổ tròn tầng trên như đôi mắt, có mi
for s in (-1, 1):
    wx, wy = HX+s*1.28, 1.80; vongt(wx, wy, HZ+.03, .315, .055, NGOC, d=.06); W.add(cyl((wx,wy,HZ), (wx,wy,HZ+.035), .31, n=22), grad('#8cc0e6', '#e8f6fc', wy-.3, wy+.3), 'trim', res=.8)
    W.box((wx,wy,HZ+.05), (.035,.60,.035), CR, 'trim'); W.box((wx,wy+.05,HZ+.05), (.58,.035,.035), CR, 'trim'); dots(W, [(wx+.085*k, wy+.420-.020*abs(k), HZ+.07) for k in (-4,-3,-2,-1,0,1,2,3,4)], .052, SAN, 'trim')
W.add([ell((HX,1.86,HZ+.06), .10,.075,.045)], HONG, 'trim', res=.6); W.add([tube([(HX+s*.02,1.78,HZ+.05),(HX+s*.10,1.70,HZ+.05),(HX+s*.22,1.73,HZ+.05)], .016) for s in (-1,1)]+[tube([(HX+s*.36,1.84+.07*k,HZ+.04),(HX+s*.68,1.85+.14*k,HZ+.04)], .013) for s in (-1,1) for k in (-1,0,1)], '#c98a7c', 'trim', res=.3)
# khung cửa hình mặt mèo, trong nhà sáng ấm (cánh cửa là đạo cụ 'cua')
DX = HX; W.add([extr([(DX-.50,.0),(DX+.50,0),(DX+.50,.78),(DX+.40,1.03),(DX+.20,1.13),(DX-.20,1.13),(DX-.40,1.03),(DX-.50,.78)], .06, (0,0,HZ+.03))], CR, 'trim')
W.add([extr(tai(DX+s*.29, 1.02, .30, .30, s), .06, (0,0,HZ+.03)) for s in (-1,1)], CR, 'trim')
W.add([extr([(DX-.41,.02),(DX+.41,.02),(DX+.41,.76),(DX+.33,.96),(DX+.16,1.04),(DX-.16,1.04),(DX-.33,.96),(DX-.41,.76)], .012, (0,0,HZ+.064))], lambda P, n: mix('#f0b878', '#ffe9b8', ss(P[:,1], .05, .85)), 'distant', bake=False); W.box((DX,.09,HZ+.075), (.80,.16,.012), '#c98a6c', 'distant', bake=False); W.box((DX+.20,.42,HZ+.074), (.20,.26,.010), '#e8a88c', 'distant', bake=False); W.add([ell((DX+.20,.62,HZ+.075), .09,.08,.008)], '#94cc62', 'distant', bake=False, res=.4)
W.add([cyl((DX,.0,HZ+.22), (DX,.07,HZ+.22), .66,.62, n=26)], '#e6dcc8', 'stone', res=.8)
# cửa sổ tầng dưới, bồn hoa, đèn, hoa leo
for s in (-1, 1):
    wx = HX+s*1.62; W.window(wx, .82, HZ, .62, .56, shutters=None); W.awning(wx, 1.23, HZ+.03, 1.0, .34, SAN if s < 0 else LAM, CR, .16, 7); W.box((wx,.40,HZ+.15), (.86,.15,.20), GO, 'wood'); bloom(W, [(wx-.38+.085*k,.52+.045*(k % 2),HZ+.24) for k in range(10)], .062, (HONG, VANG)[s > 0]); W.add([ell((wx-.33+.13*k,.47,HZ+.17), .09,.06,.08) for k in range(6)], lambda P, n: mix('#3f9454', '#94d054', ss(n[:,1], -.4, .8)), 'foliage', res=.22)
    lx = HX+s*.80; W.add(cap((lx,1.02,HZ+.02), (lx,1.02,HZ+.14), .014), '#5c6d86', res=.3); W.add(ell((lx,.94,HZ+.15), .062,.075,.062), '#ffe9a8', 'glow', res=.4); W.add(cyl((lx,1.0,HZ+.15), (lx,1.04,HZ+.15), .075,.02), '#5c6d86', res=.4)
climb(W, [(x0+.10,.1,HZ+.09),(x0+.18,.5,HZ+.08),(x0+.06,.9,HZ+.08),(x0+.16,1.3,HZ+.10),(x0+.10,1.7,HZ+.08),(x0+.34,2.05,HZ+.10),(x0+.72,2.18,HZ+.12)], .125, '#f07aa8'); climb(W, [(x1-.08,.1,HZ+.09),(x1-.16,.5,HZ+.08),(x1-.06,.95,HZ+.09),(x1-.14,1.4,HZ+.09)], .115, '#ffd85a')
# lối gạch từ cổng tới cửa, hàng rào trắng, cổng có chuông (cánh cổng và chuông là đạo cụ)
W.paving(DX-.46, DX+.46, HZ+.2, .06, 'paving', '#fff0dc', y=.016)
GZ = -.92; W.fence(-3.85, GZ, DX-.70, GZ); W.fence(DX+.70, GZ, 4.25, GZ)
for s in (-1, 1): W.box((DX+s*.64,.64,GZ), (.13,1.28,.13), CR, 'trim'); W.add([ell((DX+s*.64,1.33,GZ), .085,.095,.095)], SAN, 'trim', res=.45); W.block(DX+s*.64, GZ, .10)
W.add(tube([(DX+.64*math.cos(a),1.24+.27*math.sin(a),GZ) for a in np.linspace(0, math.pi, 13)], .045), CR, 'trim', res=.4); W.add([extr(tai(DX+s*.27, 1.46, .20, .20, s), .06, (0,0,GZ)) for s in (-1,1)], SAN, 'trim')
climb(W, [(DX+.67*math.cos(a),1.22+.28*math.sin(a),GZ+.03) for a in np.linspace(2.5, 3.1, 3)]+[(DX-.70,1.02,GZ+.05),(DX-.66,.85,GZ+.05)], .085, '#f07aa8', n=2)
W.sign('Nhà Én', (DX+1.27, .96, GZ+.09), .88, .30, bg='#3f8fa8'); [W.box((DX+1.27+q*.32,.49,GZ+.02), (.06,1.0,.06), GOD, 'wood') for q in (-1,1)]
# vườn trước, vườn hông
meobui(-1.15, -1.62, .43); meobui(3.55, -1.66, .38)
for x, c, f in ((DX-.95,'#4a88a6','#ffd85a'), (DX+.95,'#f0a878','#f29eb6')): pt(W, x, HZ+.42, .15, .25, c, fl=f)
shr(-2.35, -1.45, .42, '#f8c0d0'); shr(2.75, -1.42, .36, '#fff0b0'); shr(-3.5, -1.55, .44, '#fff0b0'); shr(-4.6, -1.1, .46, '#f8c0d0'); shr(4.75, -1.25, .46, '#fff0b0'); shr(-3.0, -2.9, .5, '#fff0b0'); shr(4.05, -2.7, .5, '#f8c0d0')
bloom(W, [(-3.5+.19*k,.30+.05*(k % 3),GZ+.16+.03*(k % 2)) for k in range(15)], .070, '#f29eb6'); bloom(W, [(2.95+.18*k,.28+.05*(k % 3),GZ+.17) for k in range(7)], .070, '#ffd85a'); W.add([ell((-3.45+.33*k,.13,GZ+.12), .20,.17,.13) for k in range(9)]+[ell((3.0+.32*k,.12,GZ+.12), .19,.16,.13) for k in range(4)], lambda P, n: mix('#3f9454', '#a0d85c', ss(n[:,1]+nz3(P,8)*.4, -.4, .9)), 'foliage', res=.24)
W.lamp(-4.95, -1.75, 1.95, '#4f7a8c'); W.bench(-6.1, -1.35, 1.2, '#5aa4b8'); W.rock(-5.35, -.62, .15)
W.add([cap((-2.95,0,-3.45),(-2.95,1.75,-3.45),.05), cap((-1.72,0,-3.45),(-1.72,1.75,-3.45),.05), cap((-3.05,1.72,-3.45),(-1.62,1.72,-3.45),.045)], GO, 'wood', res=.4)
W.tree(-4.3, -4.4, 1.2); W.tree(-6.6, -3.7, 1.1); W.tree(5.6, -4.2, 1.15); W.tree(-1.9, -6.4, 1.25); W.tree(3.6, -6.6, 1.2); W.tree(-9.2, -4.4, 1.15); W.tree(-12.4, -3.4, 1.1); shr(-7.6, -1.6, .5, '#f8c0d0'); shr(-9.6, -1.9, .5, '#fff0b0'); W.fence(-9.4, -2.7, -7.0, -2.7)
W.house(-8.3, -6.2, w=3.0, d=2.4, wh=1.9, rh=3.2, axis='x', wall=('clapboard', '#d8ecea'), roof=('tiles', '#8fb4d0')); W.window(-9.0, 1.1, -6.2, .7, .7, shutters='#e0895c'); W.door(-7.7, -6.2, .75, 1.6, '#e0895c')

# ═════ b · bếp bánh
W.zone('b'); FZ, BW, BD, BH = -.10, 7.0, 3.1, 2.34; ZB = FZ-BD; zw = ZB+.03
sang(1); W.room(0, FZ, w=BW, d=BD, h=BH, wall=('plaster', '#fff0dc'), floor=('floortile', '#fdf0da'), roof=('tiles', '#ee9c8a'), rtype='gable', posts=CR, beam=CR, rh=3.45, oh=.34, side=.72, ridge='#d97765'); sang(0)
dots(W, [(x, BH-.09, FZ+.045) for x in np.arange(-3.4, 3.45, .16)], .078, HONG, 'trim')
W.box((0,BH-.17,zw+.004), (BW-.03,.34,.012), '#cfe8f6', 'roofo'); W.box((0,BH-.35,zw+.02), (BW-.04,.04,.05), CR, 'roofo'); W.box((0,.92,zw+.02), (BW-.04,.07,.07), CR, 'trim')      # nẹp tường
tilewall(W, -1.62, 1.20, zw, 2.45, .50, '#ffffff', '#bfe4ea', .165)
# dãy tủ sau, tủ lạnh, bếp lò
fridge(W, -3.06, -2.83, '#8fd0d4', 1.55, .68, .56)
h = tubep(-1.88, -2.88, 1.56, .72, '#f4b8a4', .46, 4, sink=True)
jars(W, -2.35, h, -2.98, ('#f2b84c','#e87a5c','#8cc26c')); vz(W, -1.35, h, -2.95, '#4a88a6', '#ffd85a', 1.0); bowl(W, -1.36+.24, h, -2.86, .12, '#5fa4c8', '#fff2c8')
W.wallshelf(-2.35, 1.56, zw, 1.0, 'jars'); W.wallshelf(-2.35, 1.90, zw, 1.0, 'mix'); potrail(W, -1.66, -.86, 1.92, zw, 'plp')
SX, SZ = -.12, -2.82; W.box((SX,.44,SZ), (.98,.74,.54), CR); W.box((SX,.83,SZ), (1.04,.06,.60), '#5c6d86'); W.box((SX,.42,SZ+.275), (.76,.46,.03), LAM, 'trim'); W.add([box((SX,.42,SZ+.295), .30,.16,.012,.05)], lambda P, n: mix('#f08a4c', '#ffd98a', ss(-((P[:,0]-W.x0*0-SX)*3.2)**2-((P[:,1]-.38)*5)**2, -1, 0)), 'trim', res=.6, bake=False); W.add([cap((SX-.28,.68,SZ+.33),(SX+.28,.68,SZ+.33),.016)], '#f0d79a', res=.4)
dots(W, [(SX-.33+.165*k,.755,SZ+.285) for k in range(5)], .032, SAN); W.block(SX, SZ, .52, .32); W.clear(SX-.5, SX+.5, SZ-.3, SZ+.3); hood(W, SX, 1.42, zw-.02, .98, '#fff2dc', SAN); W.box((SX,2.18,zw+.14), (.38,.36,.27), '#fff2dc', 'trim')
W.add([ell((SX-.24,.97,SZ+.02), .15,.115,.15), cap((SX-.12,.98,SZ+.02),(SX+.02,1.06,SZ+.02),.030,.018), ell((SX-.24,1.09,SZ+.02), .03)], LAM, res=.5); W.add(tube([(SX-.34,1.04,SZ+.02),(SX-.30,1.17,SZ+.02),(SX-.18,1.17,SZ+.02),(SX-.14,1.04,SZ+.02)], .011), '#f0d79a', res=.3)
W.add([cyl((SX+.26,.86,SZ), (SX+.26,1.0,SZ), .135, n=18), cyl((SX+.26,1.0,SZ), (SX+.26,1.02,SZ), .142, n=18)], SAN, res=.6); W.add(ell((SX+.26,1.04,SZ), .028), VANG, res=.4)
# ô cửa sổ cao, tủ chén, tranh, đồng hồ, găng tay
KX, KY = 1.42, 1.72; W.window(KX, KY, zw-.03, 1.05, .62, frame=CR, bars=False); W.box((KX,KY,zw+.02), (.035,.62,.035), CR, 'trim'); dots(W, [(KX-.62+.124*k, KY+.44-.018*(k % 2), zw+.09) for k in range(11)], .070, SAN, 'trim'); W.mark('cuaso', KX, KY-.02, zw+.06)
W.box((KX,KY-.43,zw+.12), (1.2,.03,.20), GO, 'wood'); [pt(W, KX+q, zw+.12, .055, .09, c, plant='#8cd060', y=KY-.415) for q, c in ((-.42,LAM),(.42,'#e08a5c'))]
W.shelf(2.92, -3.0, .84, 1.46, .28, 4, GO, 'none'); [W.add(cyl((2.62+.20*i,.05+.20+.352*j,-3.06), (2.62+.20*i,.05+.20+.352*j,-3.03), .095, n=14), ((SAN,LAM,VANG,HONG)[(i+j) % 4]), res=1) or W.add(cyl((2.62+.20*i,.05+.20+.352*j,-3.03), (2.62+.20*i,.05+.20+.352*j,-3.022), .066, n=12), CR, res=1) for i in range(4) for j in range(4)]; W.picture(.62, 1.62, zw, .38, .32, 'fruit'); clockL(W, .62, 2.06, zw, .15, LAM); W.picture(2.45, 1.95, zw, .34, .28, 'flower')
W.add([box((.52+.17*k,1.12,zw+.05), .055,.075,.02,.03) for k in (0,1)]+[ell((.52+.17*k+.055,1.12,zw+.05), .028,.035,.02) for k in (0,1)], '#f6a48e', res=.4)
vegbasket(W, 1.28, -2.9, 'lemon', .17, .20); vegbasket(W, 1.72, -2.9, 'apple', .18, .20); W.sack(2.25, -2.9, .36)
# bàn tiệc dưới cửa sổ
TX, TZ, TH = 1.35, -1.26, .32; W.table(TX, TZ, 2.06, .82, TH, id='tiec', col=GO); ty = W._floor(TX, TZ)+TH
W.box((TX,ty+.006,TZ), (2.12,.014,.88), '#fff4e6', 'prop', r=.004); W.mesh([(TX-1.06,ty+.012,TZ+.441),(TX+1.06,ty+.012,TZ+.441),(TX+1.06,ty-.16,TZ+.452),(TX-1.06,ty-.16,TZ+.452)], [(0,1,2,3)], '#fff4e6', flip_to=(0,0,1), bake=False); dots(W, [(TX-1.0+.111*k,ty-.16,TZ+.448) for k in range(19)], .052, SAN, 'trim')
W.mesh([(TX-1.06,ty+.0145,TZ+q) for q in (.36,.40)]+[(TX+1.06,ty+.0145,TZ+q) for q in (.40,.36)], [(0,1,2,3)], '#f6a48e', flip_to=(0,1,0), bake=False)
W.mark('mat', TX, ty+.014, TZ); W.rug(TX, -1.15, 2.95, 1.75, '#8cc8d0', '#fff2dc', '#f6b06c')
W.rug(-1.75, -.85, 1.9, .82, '#f4a08c', '#fff2dc', '#8cc8d0')
bunt((.05,2.16,-2.2), (2.9,2.16,-2.2), 13, .16, .15); [lampL(W, x, 1.93, z, c, .28) for x, z, c in ((-1.62,-1.5,SAN),(TX,-1.35,'#4a88a6'))]
stool(W, -2.85, -1.55, SAN, .34); pt(W, 3.12, -.62, .15, .28, LAM, fl='#f29eb6'); pt(W, -3.16, -.55, .15, .28, '#e08a5c', fl='#ffd85a'); W.crate(-3.12, -2.10, .32)
def vachl(x, zb, d, h, c0, c1, w=.05, q=math.radians(30)):      # vách trái khuất nắng: lớp lá mỏng xếp nghiêng ra máy nên vẫn bắt nắng, nhìn như một mảng phẳng
    a, b = w*math.cos(q), w*math.sin(q); n = int(d/b); V_ = [p for k in range(n) for p in ((x,.06,zb+d-k*b),(x+a,.06,zb+d-(k+1)*b),(x+a,h,zb+d-(k+1)*b),(x,h,zb+d-k*b))]
    W.mesh(V_, [(4*k,4*k+1,4*k+2,4*k+3) for k in range(n)], lambda P, n_: mix(c0, c1, ss(P[:,1], 0, h)), 'distant', flip_to=(math.sin(q),0,math.cos(q)), bake=False)
# vách hông: lớp sơn sáng, tạp dề, chổi, khăn treo
def vach(x, s, zb, d, h, c0, c1): W.mesh([(x,.06,zb),(x,.06,zb+d),(x,h,zb+d),(x,h,zb)], [(0,1,2,3)], lambda P, n: mix(c0, c1, ss(P[:,1], 0, h)), 'distant', flip_to=(s,0,0), bake=False)
vachl(-BW/2+.004, ZB+.01, BD*.72-.02, BH-.02, '#eebf94', '#f4d0a8'); vach(BW/2-.006, -1, ZB+.01, BD*.72-.01, BH-.02, '#f4cfa8', '#f9dcba')
def treo(x, s, z, y, c, c2, w=.34, h=.52): W.add([_sbox((x+s*.035,y-h*.5,z), .012,h*.32,w/2,(0,0,0)), _sbox((x+s*.035,y-h*.10,z), .012,h*.12,w*.27,(0,0,0))], c, res=.4); W.add([_sbox((x+s*.052,y-h*.52,z), .006,h*.11,w*.28,(0,0,0))], c2, res=.4); W.add(cap((x,y+.03,z),(x+s*.06,y+.03,z),.016), '#f0c45c', res=.3)
from worldlib import _sbox
W.box((BW/2-.03,1.52,-1.72), (.04,.07,1.35), GO, 'wood'); [treo(BW/2-.045, -1, z, 1.48, c, c2) for z, c, c2 in ((-2.12,SAN,CR),(-1.70,'#5aa4b8','#ffd85a'),(-1.28,HONG,CR))]
W.box((-BW/2+.07,1.52,-1.72), (.04,.07,1.0), GO, 'wood'); [treo(-BW/2+.085, 1, z, 1.48, c, c2, .30, .44) for z, c, c2 in ((-1.98,'#ffd98a',SAN),(-1.50,'#8cc8d8',CR))]
# tường sau: lớp sơn kem ấm, tự tô đậm nhẹ ở góc và chân tường
_gx, _gy = np.linspace(-BW/2+.01, BW/2-.01, 29), np.linspace(.06, BH-.35, 11)
def sontuong(P, n): x = np.abs(P[:,0]-W.x0); return mix(mix('#f3c9a0', '#f9dcba', ss(P[:,1], .1, 1.7)), '#e8b88c', (ss(x, BW/2-.55, BW/2)*.55+ss(P[:,1], BH-.62, BH-.35)*.40+ss(-P[:,1], -.5, -.06)*.45).clip(0, .8))
W.mesh([(x,y,ZB+.014) for y in _gy for x in _gx], [(j*29+i,j*29+i+1,(j+1)*29+i+1,(j+1)*29+i) for j in range(10) for i in range(28)], sontuong, 'distant', flip_to=(0,0,1), bake=False)
# bục gỗ sau tủ bánh cho Nếp đứng
W.box((-1.43,.135,-1.985), (.66,.17,.52), GO, 'wood'); W.deck(-1.78, -1.08, -2.26, -1.71, .22)
# quanh bếp
W.add([box((-2.2,3.32,-2.35), .22,.42,.22,.02)], '#f6ddcc', 'stone', res=.5); W.box((-2.2,3.76,-2.35), (.56,.09,.56), CR, 'stone')
W.sign('Bếp Bánh Của Nếp', (0, 2.72, FZ+.42), 1.95, .34, bg='#3f8fa8')
W.tree(-5.4, -3.9, 1.1); W.tree(5.0, -4.6, 1.15); W.tree(-3.4, -6.2, 1.3); W.tree(1.6, -6.6, 1.3); shr(-4.35, -1.15, .46, '#fff0b0'); shr(-4.4, -2.4, .46, '#f8c0d0'); shr(4.35, -1.1, .44, '#f8c0d0'); shr(4.6, -2.6, .5, '#fff0b0'); W.fence(-6.4, -2.1, -5.0, -2.1); W.lamp(4.55, -.95-.75, 1.9, '#4f7a8c'); vegbasket(W, -4.1, -.45, 'cabbage', .18, .18); W.crate(-4.45, -.55, .34)
pt(W, 3.98, -.42, .15, .26, '#f0a878', fl='#ffd85a'); W.fence(5.2, -2.2, 6.9, -2.2); W.tree(7.0, -4.2, 1.05); shr(6.0, -1.5, .46, '#f8c0d0')

# ═════ c · sảnh
W.zone('c'); CW, CD, CH = 6.6, 3.5, 2.42; CB = FZ-CD; cw = CB+.03
sang(1); W.room(0, FZ, w=CW, d=CD, h=CH, wall=('plaster', '#fdf0cc'), floor=('plaster', '#fffaf0'), roof=('tiles', '#fff6ea'), rtype='none', posts=CR, beam=CR, side=.74)
T_ = .55; q0 = [(-CW/2+T_*i, FZ-T_*j) for i in range(12) for j in range(6)]      # sàn ô cờ kem và ngọc nhạt
for (i, j) in [(i, j) for i in range(12) for j in range(7) if (i+j) % 2]: a, b = -CW/2+T_*i, FZ+.05-T_*j; W.mesh([(a+.012,.054,b-.012),(a+T_-.012,.054,b-.012),(a+T_-.012,.054,max(CB,b-T_+.012)),(a+.012,.054,max(CB,b-T_+.012))], [(0,1,2,3)], '#b8dcdc', 'stone', flip_to=(0,1,0)) if b-.1 > CB else None
W.box((0,CH+.13,FZ-CD/2), (CW+.5,.12,CD+.45), '#fff0dc', 'roofo'); W.box((0,CH+.06,FZ+.20), (CW+.56,.14,.10), SAN, 'trim')      # mái bằng, lan can
for z in (FZ+.12,): W.add([cyl((x,CH+.19,z), (x,CH+.47,z), .032,.026, n=8) for x in np.arange(-3.3,3.35,.22)], CR, 'trim', res=.4); W.box((0,CH+.50,z), (CW+.35,.06,.09), CR, 'trim')
for x in (-3.4, -1.1, 1.1, 3.4): W.box((x,CH+.36,FZ+.12), (.15,.42,.15), CR, 'trim'); W.add(ell((x,CH+.63,FZ+.12), .085), VANG if abs(x) > 2 else SAN, 'trim', res=.4)
for x, c in ((-2.2,HONG),(0,VANG),(2.2,HONG)): W.box((x,CH+.30,FZ-.30), (1.2,.22,.26), '#e08a5c'); W.add([ell((x-.48+.19*k,CH+.50+.03*(k % 2),FZ-.28), .14,.12,.13) for k in range(6)], lambda P, n: mix('#3f9454', '#a0d85c', ss(n[:,1], -.4, .8)), 'foliage', res=.22); bloom(W, [(x-.5+.11*k,CH+.56+.05*(k % 2),FZ-.13) for k in range(10)], .062, c)
# tháp nhỏ mái nón có cờ đuôi mèo
W.add([cyl((-2.55,CH+.18,-2.75), (-2.55,3.42,-2.75), .74, n=20)], '#fdeadf', 'architecture', res=.8); W.add(lathe([(.95,0),(.84,.12),(.50,.52),(.20,.88),(.0,1.02)], (-2.55,3.36,-2.75), n=22), lambda P, n: mix('#4a8aa4', '#8cc4d4', ss(n[:,1]*.5+n[:,2]*.6, -.3, 1)), 'roof', res=.8)
W.add([cyl((-2.55,3.0,-2.02), (-2.55,3.0,-1.985), .22, n=20)], '#bfe0f0', 'trim', res=.8); vongt(-2.55, 3.0, -1.99, .23, .035, CR)
sang(0); W.box((0,CH-.19,cw+.004), (CW-.03,.38,.012), '#cfe8f6', 'roofo'); W.box((0,CH-.39,cw+.02), (CW-.04,.04,.05), CR, 'roofo')
# lambri chân tường, phào
for x, w in ((-1.18,4.2),): W.box((x,.36,cw+.02), (w,.62,.04), '#8cc4cc', 'trim'); W.box((x,.70,cw+.04), (w,.05,.07), CR, 'trim'); [W.box((x-w/2+.35+.70*k,.37,cw+.045), (.52,.40,.012), '#b4dcdc', 'trim') for k in range(6)]
# cầu thang cong: tâm ở góc sau trái, bậc đi lên từ trái ra sau phải
QX, QZ, R0, R1, NB = -3.22, -3.55, .62, 1.66, 9
for k in range(NB):
    a0, a1 = math.radians(4+88*k/NB), math.radians(4+88*(k+1)/NB); y1 = .05+.155*(k+1); f = lambda r, a: (QX+r*math.sin(a) if 0 else QX+r*math.sin(a), QZ+r*math.cos(a)); A, B_, C_, D = f(R0,a0), f(R1,a0), f(R1,a1), f(R0,a1)
    V8 = [(p[0],y,p[1]) for y in (.04,y1) for p in (A,B_,C_,D)]; W.mesh(V8, [(4,5,6,7)], '#e8b48c', 'wood', flip_to=(0,1,0)); W.mesh(V8, [(1,2,6,5)], CR, 'trim', flip_to=(math.sin((a0+a1)/2),0,math.cos((a0+a1)/2))); W.mesh(V8, [(0,1,5,4)], '#fff0dc', 'trim', flip_to=(-math.cos(a0),0,math.sin(a0)))
    W.mesh([(p[0],y1+.004,p[1]) for p in (f(R0+.24,a0),f(R1-.16,a0),f(R1-.16,a1),f(R0+.24,a1))], [(0,1,2,3)], '#4a94ac', 'trim', flip_to=(0,1,0))
    m = f(R1-.05,(a0+a1)/2); W.add(cyl((m[0],y1,m[1]), (m[0],y1+.42,m[1]), .024, n=8), CR, 'trim', res=.4)
tv = [(QX+(R1-.05)*math.sin(math.radians(4+88*(k+.5)/NB)), .05+.155*(k+1)+.44, QZ+(R1-.05)*math.cos(math.radians(4+88*(k+.5)/NB))) for k in range(NB)]; W.add(tube(tv, .036), '#c8865c', 'wood', res=.4); W.add([cyl((tv[0][0]-.10,.05,tv[0][2]+.03), (tv[0][0]-.10,.78,tv[0][2]+.03), .05), ell((tv[0][0]-.10,.84,tv[0][2]+.03), .075)], '#c8865c', 'wood', res=.5)
W.block(-2.55, -2.75, .80, .85); W.block(-3.0, -2.1, .3, .2)
# hốc sau rèm: vách ngọc, cửa sổ tròn, gối, kệ mứt
NX, NZ, NW = 1.92, -2.50, 1.98
for s in (-1, 1): x = NX+s*NW/2; W.box((x,CH/2+.02,(NZ+CB)/2), (.12,CH-.04,NZ-CB), '#fdecbc', 'architecture', 'plaster'); W.box((x,CH/2+.02,NZ+.03), (.20,CH-.02,.16), CR, 'trim'); W.add([cyl((x,.05,NZ+.05), (x,.20,NZ+.05), .15,.13, n=18), cyl((x,CH-.28,NZ+.05), (x,CH-.14,NZ+.05), .13,.16, n=18)], CR, 'trim', res=.5); W.block(x, (NZ+CB)/2, .10, (NZ-CB)/2+.08)
W.mesh([(NX-NW/2+.05,.05,cw+.005),(NX+NW/2-.05,.05,cw+.005),(NX+NW/2-.05,CH,cw+.005),(NX-NW/2+.05,CH,cw+.005)], [(0,1,2,3)], lambda P, n: mix('#a8d8d4', '#cdeae4', ss(P[:,1], 0, 2.2)), 'distant', flip_to=(0,0,1), bake=False)
W.add([cyl((NX-.42,1.52,cw+.01), (NX-.42,1.52,cw+.035), .28, n=24)], grad('#8cc0e6', '#f2fafc', 1.24, 1.8), 'distant', res=.8, bake=False); vongt(NX-.42, 1.52, cw+.03, .29, .045, CR, bake=False); W.box((NX-.42,1.52,cw+.05), (.03,.56,.03), CR, 'trim', bake=False)
W.wallshelf(NX+.46, 1.42, cw+.01, .72, 'jars'); W.wallshelf(NX+.46, 1.06, cw+.01, .72, 'jars'); cushion(W, NX-.60, .05, -3.22, SAN, .24); cushion(W, NX+.66, .05, -3.25, LAM, .22)
W.box((NX,CH-.06,NZ+.13), (NW+.24,.24,.36), CR, 'trim'); dots(W, [(NX-NW/2-.04+.123*k,CH-.19,NZ+.30) for k in range(17)], .062, VANG, 'trim'); W.add(cap((NX-NW/2,CH-.24,NZ+.20),(NX+NW/2,CH-.24,NZ+.20),.026), '#f0c45c', res=.4)
# tường giữa: tủ thấp, gương mặt mèo, tranh, đồng hồ; ghế tai mèo hai bên
W.box((-.28,.37,-3.38), (1.02,.60,.32), NGOC); W.box((-.28,.69,-3.38), (1.10,.05,.38), GO, 'wood'); [W.box((-.28+q*.25,.37,-3.215), (.44,.46,.02), '#7cc0bc', 'trim') for q in (-1,1)]; dots(W, [(-.28+q*.06,.38,-3.19) for q in (-1,1)], .024, VANG); W.block(-.28, -3.38, .52, .18)
vz(W, -.58, .715, -3.36, '#fffaf0', '#f07aa8', 1.25); W.books(-.02, .715, -3.38, 4, .8)
W.add([cyl((-.28,1.42,cw), (-.28,1.42,cw+.045), .34, n=28)]+[extr(tai(-.28+s*.20, 1.68, .24, .24, s), .045, (0,0,cw+.022)) for s in (-1,1)], '#f0b45c', 'trim', res=.9); W.add([cyl((-.28,1.42,cw+.04), (-.28,1.42,cw+.052), .275, n=28)], grad('#a8d4ec', '#f0fafc', 1.15, 1.7), 'trim', res=.9)
W.picture(.52, 1.62, cw, .42, .34, 'hill'); W.picture(.52, 1.18, cw, .34, .28, 'star'); W.picture(-1.05, 1.98, cw, .40, .32, 'boat'); clockL(W, -1.02, 1.52, cw, .17, SAN)
ghemeo(.50, -3.12, '#5a9cb4', '#9cd0dc', 0); ghemeo(-2.72, -1.12, '#e8806c', '#f8b4a0', 62)
W.rug(-.45, -2.62, 1.7, .55, '#f4b46c', '#fff2dc', '#4a88a6'); lampL(W, -.35, 1.92, -1.9, SAN, .34); lampL(W, 1.92, 1.96, -1.5, LAM, .30)
pt(W, 3.06, -2.12, .13, .26, '#e08a5c', plant='#7cc85c'); pt(W, 3.02, -.55, .16, .30, '#4a88a6', fl='#ffd85a'); W.box((3.04,.24,-.98), (.34,.38,.34), GO, 'wood'); W.add([cyl((3.04,.43,-.98),(3.04,.62,-.98),.035,.03), cyl((3.04,.60,-.98),(3.04,.80,-.98),.15,.09, n=18)], '#ffe2a0', res=.5); W.block(3.04, -.98, .18)
vach(-CW/2+.006, 1, CB+.01, CD*.74-.01, CH-.02, '#f6e2b0', '#fdf2d4'); vach(CW/2-.006, -1, CB+.01, CD*.74-.01, CH-.02, '#f9e8bc', '#fdf4da')
W.box((CW/2-.03,1.42,-1.62), (.04,.07,1.15), GO, 'wood'); [treo(CW/2-.045, -1, z, 1.38, c, c2, w, h) for z, c, c2, w, h in ((-1.98,'#5aa4b8',CR,.30,.60),(-1.24,SAN,'#ffd85a',.28,.56))]; W.add([cap((CW/2-.09,1.34,-1.62),(CW/2-.09,.72,-1.62),.040,.012), tube([(CW/2-.09,.74,-1.62),(CW/2-.09,.66,-1.62),(CW/2-.09,.64,-1.56),(CW/2-.09,.70,-1.53)], .011)], '#8a78c0', res=.4)
# quanh sảnh
W.tree(-4.6, -4.6, 1.1); W.tree(5.0, -4.2, 1.2); W.tree(7.4, -3.6, 1.1); W.tree(1.4, -6.8, 1.35); W.tree(-1.2, -7.2, 1.3); shr(4.15, -1.0, .46, '#f8c0d0'); shr(4.3, -2.5, .5, '#fff0b0'); shr(-4.2, -1.6, .46, '#fff0b0'); shr(5.9, -1.4, .46, '#fff0b0'); W.fence(4.9, -2.3, 7.4, -2.3); W.lamp(4.75, -1.75, 1.95, '#4f7a8c'); W.bench(6.6, -1.45, 1.2, '#f0a878'); meobui(5.4, -3.1, .40); pt(W, 3.85, -.42, .15, .26, '#f0a878', fl='#f29eb6'); W.rock(7.7, -.9, .18); W.tree(10.0, -3.8, 1.15); shr(9.0, -1.7, .5, '#f8c0d0')
W.house(9.4, -6.2, w=3.0, d=2.4, wh=1.9, rh=3.2, axis='x', wall=('plaster', '#fff2dc'), roof=('tiles', '#e47e68')); W.window(8.7, 1.1, -6.2, .7, .7, shutters='#458a88'); W.door(10.0, -6.2, .75, 1.6, '#3c80a6')
W.zone('all', 0); forest_dry(W, 1.0); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
