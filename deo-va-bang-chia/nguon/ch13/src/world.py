# Chương 13 · Tàu Tích Tắc Ngược Thời Gian.  a: sân ga trên đỉnh tháp đồng hồ (x 0, hiện tại) · b: Ga Thời Gian trên mây (x +12, quá khứ) · c: khu vườn tương lai (x -12). Đường ray chạy suốt ở z -1,15.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
W = World('/home/user/book/ch13', zones=dict(a=0, b=12, c=-12), theme='alpine', seed=1313, path='cobble')
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886'
ngau = lambda a, b, n: [W.rs.uniform(a, b) for _ in range(n)]
def pt2(x, z, r=.2, h=.3, col='#4a88a6', fl=None, y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', '#7cc85c', ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def sh2(x, z, s=.4, fl=None): shr(W, x, z, s, fl)
def nhaxa(x, z, w, wh, rh, wall, roof, sh):
    W.house(x, z, w=w, d=2.2, wh=wh, rh=rh, axis='x', wall=('plaster', wall), roof=('tiles', roof))
    for s in (-1,1): W.box((x+s*w*.26,wh*.56,z+.03), (.74,.84,.05), CR, 'trim'); W.box((x+s*w*.26,wh*.56,z+.06), (.6,.7,.02), '#a8d8e8', 'trim'); W.box((x+s*w*.26,wh*.56,z+.075), (.04,.7,.02), CR, 'trim'); [W.box((x+s*w*.26+q*.42,wh*.56,z+.05), (.2,.78,.04), sh, 'trim') for q in (-1,1)]
def matdh(x, y, z, r, vien='#f2c064', gio=10, phut=2, nen='#fffaf0', lech=0):      # mặt đồng hồ hướng ra máy quay
    W.add(cyl((x,y,z-.05), (x,y,z+.03), r*1.12, n=22), lambda P, n: mix('#d8963c', vien, ss(n[:,1]*.6+n[:,2]*.6, -.4, .9)), 'trim', res=.8); W.add(cyl((x,y,z), (x,y,z+.045), r, n=22), nen, 'trim', res=.8)
    vs, fs = [], []
    for q in range(12):
        a = q*math.pi/6; w, l = (r*.030, r*.055) if q%3 else (r*.045, r*.10); c, d = math.cos(a), math.sin(a)
        for u, v in ((-w,-l),(w,-l),(w,l),(-w,l)): vs.append((x+(r*.84+v)*d+u*c, y+(r*.84+v)*c-u*d, z+.050))
        fs.append(tuple(range(q*4, q*4+4)))
    W.mesh(vs, fs, '#3c80a6', 'trim', flip_to=(0,0,1), bake=False)
    for q, d, w, c in ((gio*30+lech, .52, .040, '#3c80a6'), (phut*30+lech, .74, .028, '#e0604c')): a = math.radians(q); W.add(cap((x,y,z+.062), (x+r*d*math.sin(a),y+r*d*math.cos(a),z+.062), r*w), c, 'trim', res=.35)
    W.add(ell((x,y,z+.068), r*.075,r*.075,.02), '#e0604c', 'trim', res=.35)
may = lambda P, n: mix('#c4bce8', '#ffffff', ss(n[:,1]*.75+n[:,2]*.35, -.75, .5))
mayh = lambda P, n: mix('#d4b8e4', '#fff0f4', ss(n[:,1]*.75+n[:,2]*.35, -.75, .5))
def dam(x, y, z, r, c=None, res=.30, prof='stone', **k):      # một đám mây
    W.add([ell((x+dx*r,y+dy*r,z+dz*r), q*r, q*r*.82, q*r*.8) for dx, dy, dz, q in ((0,.18,0,.62),(-.62,.0,.05,.46),(.62,.02,.05,.48),(-.26,.42,-.08,.42),(.34,.38,-.05,.40),(1.02,-.10,0,.28),(-1.0,-.10,0,.28))[:5 if prof == 'distant' else 7]], c or may, prof, res=res, **k)
def cong(x, c0, c1, saos):      # cổng thời gian vắt ngang đường ray: tàu chạy qua giữa
    q = [(x,0,-2.10),(x,1.05,-2.10)]+[(x,1.35+1.10*math.sin(a),-1.18-.92*math.cos(a)) for a in np.linspace(.0,math.pi,13)]+[(x,1.05,-.26),(x,0,-.26)]
    W.add(tube(q, .070), lambda P, n: mix(c0, c1, ss(n[:,1]*.5+n[:,0]*.5, -.6, .8)), 'trim', res=.36); W.add([ell((x+.075,y,z), .042) for _, y, z in q[1:-1:1]], saos, 'glow', res=.3, bake=False)
    for z in (-2.10,-.26): W.box((x,.07,z), (.28,.14,.24), CR, 'trim'); W.block(x, z, .13)
def cot(x, z, h=2.2, c=TE): W.cyl((x,0,z), .045, h, c, r2=.032, prof='trim', res=.45); W.ball((x,h+.05,z), .075, YE, res=.4); W.block(x, z, .09)
LC = ('#ff9c88','#ffe07a','#9cdcea','#f8b0c8')

# ═════ a · sân ga trên đỉnh tháp
W.zone('a')
W.paving(-5.0, 5.0, -3.35, -.05, 'paving', '#f6ecdc'); W.add([box((x,.022,-.05), .30,.022,.05,.012) for x in np.arange(-4.7, 5.0, .62)], '#d8ccd0', 'stone', res=.35)
# lan can tường thành phía sau, dưới kia là mái nhà của thị trấn
W.box((0,.26,-3.42), (10.4,.52,.26), '#f2e6d4', 'stone', 'stonewall'); W.box((0,.54,-3.42), (10.5,.06,.34), CR, 'trim'); W.block(0, -3.42, 5.2, .18)
for x in np.arange(-4.9, 5.0, .82):
    if abs(x+3.35) > .9: W.box((x,.74,-3.42), (.46,.36,.26), '#f2e6d4', 'stone', 'stonewall'); W.box((x,.94,-3.42), (.52,.05,.33), CR, 'trim')
for x, z, h, w, c in ((-5.4,-7.2,.9,1.5,'#e88a74'),(-1.7,-6.4,.8,1.7,'#7ea4c4'),(.5,-7.6,1.35,1.5,'#e88a74'),(2.6,-6.6,.7,1.8,'#f0a878'),(5.4,-7.4,1.1,1.7,'#7ea4c4'),(-3.6,-8.8,1.6,1.4,'#f0a878'),(4.0,-9.2,1.7,1.4,'#e88a74')):
    W.box((x,h/2,z), (w,h,1.4), '#fdf2e0', 'architecture', 'plaster'); W.add(lathe([(w*.80,h-.04),(w*.40,h+.42),(0,h+1.05)], (x,0,z), n=4+8), c, 'roof', res=.6); W.box((x,h*.72,z+.72), (.26,.34,.03), '#ffeaa0', 'trim')
# tháp đồng hồ
TX = -3.35
W.box((TX,1.35,-3.05), (1.55,2.70,.95), '#fdf2e0', 'architecture', 'plaster'); W.block(TX, -3.05, .82, .52); [W.box((TX+s*.76,1.35,-2.58), (.14,2.70,.10), '#8cbcc4', 'trim') for s in (-1,1)]; W.box((TX,2.74,-3.05), (1.86,.12,1.22), CR, 'trim'); W.box((TX,1.10,-2.56), (1.66,.08,.10), CR, 'trim')
W.add(lathe([(1.18,2.80),(.72,3.20),(.34,3.72),(.0,4.15)], (TX,0,-3.05), n=8), lambda P, n: mix('#c8604e', '#f6a48e', ss(n[:,1]*.4+n[:,2]*.6, -.4, .9)), 'roof', res=.8); W.ball((TX,4.2,-3.05), .085, YE, res=.5); matdh(TX, 1.96, -2.56, .58, gio=8, phut=0)
W.box((TX,.50,-2.56), (.62,1.0,.06), '#3c80a6', 'trim'); W.add(cyl((TX,1.0,-2.59),(TX,1.0,-2.53), .31, n=22), '#3c80a6', 'trim', res=.6); W.ball((TX+.20,.52,-2.51), .035, YE, res=.4)
# chuông ga trên khung gỗ
for s in (-1,1): W.cyl((-1.75+s*.42,0,-2.72), .045, 1.72, '#8e6656', prof='wood', res=.4)
W.box((-1.75,1.74,-2.72), (1.15,.09,.12), '#96725a', 'wood'); W.add(lathe([(.03,.36),(.10,.33),(.14,.20),(.17,.06),(.215,0),(.19,.0),(.0,.22)], (-1.75,1.30,-2.72), n=22), lambda P, n: mix('#c8862c', '#ffe08c', ss(n[:,1]*.5+n[:,2]*.6-n[:,0]*.2, -.4, .95)), 'trim', res=.8); W.ball((-1.75,1.28,-2.72), .045, '#a86c34', res=.4); W.add(cap((-1.75,1.26,-2.72),(-1.75,.92,-2.70), .010), CO, res=.3); W.block(-1.75, -2.72, .48, .08)
# nhà chờ mở mặt trước: ghế dài, ô bán vé, tranh
RX = 2.35
W.room(RX, -2.15, 3.3, 1.18, 2.05, ('plaster','#d8ecec'), ('floortile','#f6e8d4'), ('tiles','#e88a74'), rtype='shed', side=False, posts='#fffaf0', back_window=[])
W.bench(RX-.85, -2.92, 1.15); picture(W, RX-.85, 1.35, -3.28, .62, .44, 'hill') if 'picture' in globals() else W.picture(RX-.85, 1.35, -3.28, .62, .44, 'hill'); W.box((RX+.72,1.10,-3.27), (1.0,.86,.06), CR, 'trim'); W.box((RX+.72,1.10,-3.24), (.84,.70,.03), '#ffeaa0', 'trim'); [W.box((RX+.72+k*.17,1.10,-3.22), (.025,.70,.02), '#d8963c', 'trim') for k in (-2,-1,0,1,2)]; W.box((RX+.72,.62,-3.14), (1.10,.06,.26), WD, 'wood')
W.sign('Ga Tích Tắc', (RX+.12, 1.74, -2.02), 1.45, .30, bg='#3f8fa8')
W.add([box((3.15,.14,-2.42), .22,.14,.13,.03), box((3.12,.37,-2.44), .16,.09,.11,.025)], lambda P, n: mix('#a85c4c', '#e8907c', ss(n[:,1]*.6+n[:,2]*.5, -.4, .9)), res=.6); W.block(3.15, -2.42, .26, .18)
# cây con trong chậu buộc nơ đỏ (ở vườn tương lai nó to bằng ngôi nhà)
SX, SZ = -4.35, -1.98
W.add(lathe([(.13,0),(.19,.24),(.21,.25),(.21,.31),(0,.28)], (SX,.02,SZ), n=16), '#4a88a6', res=1); W.cyl((SX,.30,SZ), .028, .42, '#96725a', prof='wood', res=.4); W.add([ell((SX+dx,.84+dy,SZ+dz), r) for dx, dy, dz, r in ((0,.10,0,.17),(-.12,-.02,.02,.12),(.12,-.01,.02,.12))], lambda P, n: mix('#3f9454','#a4d868',ss(n[:,1],-.3,.8)), 'foliage', res=.3); W.add([ell((SX-.045,.52,SZ+.045), .05,.034,.02,(0,0,-24)), ell((SX+.045,.52,SZ+.045), .05,.034,.02,(0,0,24)), ell((SX,.52,SZ+.055), .022)], '#e8604c', res=.4); W.block(SX, SZ, .22)
for x, z, r, h, c, f in ((-2.42,-2.95,.17,.28,'#f0a878','#ffd85a'),(-.75,-2.95,.18,.30,'#4a88a6','#f29eb6'),(.35,-2.72,.16,.26,'#f0a878','#c0a0e4'),(4.55,-2.45,.21,.34,'#4a88a6','#ffd85a')): pt2(x, z, r, h, c, f)
W.lamp(-5.35, -2.3, 1.95, '#4f7a8c'); W.lamp(4.62, -.42, 1.9, '#4f7a8c'); cot(-.28, -3.05, 2.3); cot(-2.48, -3.18, 2.45); bulbline(W, (-2.48,2.42,-3.18), (-.28,2.27,-3.05), 6, .22, LC)
W.add([box((x,.60,-3.24), .10,.012,.004,.002,(0,0,0)) for x in (-1.2,1.0)], '#ffffff', res=.2)

# ═════ b · Ga Thời Gian trên mây
W.zone('b')
W.paving(-8.45, 5.2, -3.2, -.06, 'plaster', '#f0e8fa'); W.add([ell((x,.0,-.07+.05*math.sin(x*3)), .30,.075,.13) for x in np.arange(-5.2, 5.2, .50)], may, 'stone', res=.24)
# vòm ga: hai cột, dầm cong, biển
for s in (-1,1): W.cyl((s*2.05+.3,0,-2.72), .13, 2.25, '#b8a4e4', r2=.105, prof='trim', res=.6); W.box((s*2.05+.3,.09,-2.72), (.42,.18,.42), CR, 'trim'); W.box((s*2.05+.3,2.28,-2.72), (.36,.10,.36), CR, 'trim'); W.ball((s*2.05+.3,2.44,-2.72), .14, YE, res=.6); W.block(s*2.05+.3, -2.72, .22)
W.add(tube([(.3+2.05*math.cos(a), 2.28+.78*math.sin(a), -2.72) for a in np.linspace(0,math.pi,17)], .062), lambda P, n: mix('#a98ad6', '#e4d4fa', ss(n[:,1], -.6, .8)), 'trim', res=.5); W.add([extr([(x*.10,y*.10) for x, y in star(1,.48)], .022, (.3+2.05*math.cos(a), 2.28+.78*math.sin(a)+.10, -2.68)) for a in np.linspace(.35,math.pi-.35,7)], '#ffd860', 'trim', res=.4)
W.sign('Ga Thời Gian', (4.55, 1.18, -2.10), 1.0, .26, bg='#7c62b8', post=True); W.block(4.55, -2.12, .5, .08); matdh(.3, 2.86, -2.66, .25, '#ffd884', 2, 10)
# đồng hồ cát khổng lồ
GX, GZ = 3.55, -2.55
for y in (.06, 1.62): W.cyl((GX,y,GZ), .48, .10, '#e8a04c', prof='wood', res=1)
W.add(lathe([(.36,.16),(.40,.34),(.30,.66),(.055,.88),(.30,1.10),(.40,1.42),(.36,1.62)], (GX,0,GZ), n=24), '#d8f0f4', 'trim', res=1); W.add(lathe([(.36,.17),(.405,.30),(.36,.46),(0,.62)], (GX,0,GZ+.012), n=24), '#ffcc70', 'trim', res=.9); W.add(lathe([(.0,.92),(.27,1.11),(.36,1.26),(0,1.27)], (GX,0,GZ+.03), n=24), '#ffcc70', 'trim', res=.9)
for a in (.5,2.6,3.9,5.6): W.cyl((GX+.43*math.cos(a),.12,GZ+.43*math.sin(a)), .024, 1.54, '#c8803c', prof='wood', res=.4)
W.block(GX, GZ, .50)
# cột chỉ đường với mấy mặt đồng hồ lệch giờ
for x, z, y, r, g, p, v in ((-1.10,-2.98,1.42,.30,4,5,'#f8b0c8'),(1.42,-3.02,1.18,.24,7,11,'#a8dce4')): W.cyl((x,0,z), .036, y-r*.9, '#8ca4c4', prof='trim', res=.4); matdh(x, y, z, r, v, g, p); W.block(x, z, .08)
W.bench(.45, -2.40, 1.2)
# đám mây bên trái: Bé Dư nấp ở sau
dam(-3.05, .34, -2.42, .74, res=.45); W.block(-3.05, -2.42, .74, .34)
dam(-4.55, .30, -2.75, .60, mayh, .3); dam(2.35, .16, -3.10, .42, mayh, .25); dam(-1.95, .15, -3.12, .40, may, .25); dam(5.4, .32, -2.7, .66, may, .3); [W.block(x, z, r, .3) for x, z, r in ((-4.55,-2.75,.6),(5.4,-2.7,.6))]
# biển mây phía sau, cầu vồng
for x, y, z, r, c in ((-4.3,.6,-5.2,2.0,mayh),(-1.0,.35,-5.4,1.9,may),(2.2,.55,-5.6,2.1,mayh),(5.6,.7,-5.2,2.0,may),(-2.6,1.1,-7.4,2.6,may),(3.8,1.2,-7.8,2.7,mayh),(.6,.9,-8.2,2.4,may),(8.4,.9,-6.2,2.2,mayh)): dam(x, y, z, r, c, .24, 'distant', bake=False)
for k, c in enumerate(('#f8a8a8','#fcd094','#fbeca0','#b4e4b4','#a4d4f0','#ccb8ec')):
    A_ = np.linspace(.12, math.pi-.12, 25); R0, R1 = 3.98-.17*k, 3.81-.17*k; W.mesh([(-1.2+R*math.cos(a), .4+(R-.5)*math.sin(a), -9.6) for a in A_ for R in (R0, R1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(24)], c, 'distant', flip_to=(0,0,1), bake=False)
W.lamp(-3.95, -2.05, 1.9, '#8c74c0'); cot(2.62, -.0-3.12, 2.2, '#8c74c0')
# đường hầm mây giữa a và b (tàu lùi qua đây)
cong(-8.55, '#a98ad6', '#e4d4fa', '#ffe08c')
for x, y, z, r, c in ((-7.9,.5,-3.6,1.25,may),(-6.6,.75,-3.9,1.45,mayh),(-5.2,.5,-3.9,1.30,may),(-7.2,2.0,-5.2,1.7,mayh),(-5.5,2.2,-5.4,1.8,may),(-6.4,3.1,-6.8,1.9,mayh),(-8.6,1.4,-5.4,1.5,may),(-4.2,1.5,-5.6,1.5,mayh)): dam(x, y, z, r, c, .24, 'distant', bake=False)
W.add([ell((x,.0,z), .34,.085,.18) for x, z in [(-8.1,-2.35),(-7.5,-2.5),(-6.9,-2.35),(-6.3,-2.5),(-5.7,-2.35),(-7.8,-.30),(-7.1,-.24),(-6.4,-.30),(-5.8,-.24)]], may, 'stone', res=.26); W.clear(-8.4, -5.2, -4.6, -.1)
matdh(-7.45, 1.62, -3.05, .30, '#f8b0c8', 9, 1); W.cyl((-7.45,0,-3.1), .034, 1.36, '#8ca4c4', prof='trim', res=.4); W.block(-7.45,-3.1,.08); matdh(-5.55, 1.32, -3.0, .24, '#a8dce4', 5, 8); W.cyl((-5.55,0,-3.05), .034, 1.12, '#8ca4c4', prof='trim', res=.4); W.block(-5.55,-3.05,.08)

# ═════ c · khu vườn tương lai
W.zone('c')
W.paving(-4.9, 4.9, -2.35, -.06, 'paving', '#ecf0e4'); W.add([box((x,.022,-.06), .30,.022,.05,.012) for x in np.arange(-4.6, 4.9, .62)], '#c8d4c8', 'stone', res=.35)
# cây con ngày xưa giờ khổng lồ, vẫn buộc nơ đỏ
KX, KZ = -1.35, -3.75
W.add(lathe([(1.08,0),(.84,.22),(.70,.60),(.64,1.3),(.66,2.1),(.80,2.7)], (KX,0,KZ), n=20), lambda P, n: mix('#7c5a50', '#c49a74', ss(n[:,2]*.6-n[:,0]*.3+.35*np.sin(np.arctan2(P[:,2]-KZ,P[:,0]-KX)*17+P[:,1]*2), -.7, .9)), 'wood', res=1); W.block(KX, KZ, .95)
W.add([cap((KX+.6*math.cos(a),.22,KZ+.6*math.sin(a)), (KX+1.25*math.cos(a),.02,KZ+1.15*math.sin(a)), .17,.07) for a in (.4,1.2,1.9,2.8)], '#94705c', 'wood', res=.6)
W.add([cap((KX,2.2,KZ),(KX+dx,2.9,KZ+dz), .24,.15) for dx, dz in ((-1.2,.1),(1.2,.1),(.2,.5))], '#8e6656', 'wood', res=.5)
W.add([ell((KX+dx,y,KZ+dz), r,r*.74,r*.86) for dx, y, dz, r in ((0,3.55,.1,1.15),(-1.35,3.15,.15,.90),(1.35,3.20,.15,.92),(-.70,3.05,.62,.62),(.72,3.02,.62,.64),(-2.05,2.98,-.1,.55),(2.10,3.02,-.1,.55),(0,4.05,-.3,.8))], lambda P, n: mix('#2f8058', '#94d054', ss(n[:,1]*.75+n[:,2]*.35, -.5, .9)), 'foliage', res=.45)
dots(W, [(KX+x, y, KZ+z) for x, y, z in ((-1.5,2.75,1.0),(-.9,2.72,1.24),(-.2,2.86,1.22),(.5,2.68,1.25),(1.2,2.80,1.05),(1.8,2.72,.6),(-2.1,2.75,.5),(0,3.4,1.15),(-1.0,3.3,1.0),(1.0,3.4,1.0))], .085, '#ffa88c')
W.add(ring((KX,1.42,KZ), .665,.055, n=30), '#e8604c', 'trim', res=.6); W.add([ell((KX-.23,1.44,KZ+.72), .24,.16,.07,(0,0,-22)), ell((KX+.23,1.44,KZ+.72), .24,.16,.07,(0,0,22)), ell((KX,1.42,KZ+.76), .10), cap((KX-.05,1.36,KZ+.74),(KX-.20,.98,KZ+.74),.05,.075), cap((KX+.05,1.36,KZ+.74),(KX+.20,.98,KZ+.74),.05,.075)], lambda P, n: mix('#c84c40', '#fc8c78', ss(n[:,1]*.5+n[:,2]*.6, -.4, .9)), 'trim', res=.7)
W.add(lathe([(.16,0),(.22,.26),(.24,.27),(.24,.33),(0,.28)], (KX+.98,.0,KZ+1.05), (0,0,18), n=14), '#4a88a6', res=1)      # cái chậu cũ
# ngôi nhà nhỏ đứng cạnh cho thấy cây to bằng nhà
nhaxa(1.85, -4.45, 2.3, 1.75, 2.75, '#fff0d8', '#e88a74', '#458a88')
# cổng hoa hồng, ghế đá, đèn hoa
HX = 3.72
for s in (-1,1): climb(W, line((HX+s*.62,.05,-2.05),(HX+s*.62,1.55,-2.05),7), .13, '#f07aa8'); W.block(HX+s*.62, -2.05, .16)
climb(W, [(HX+.62*math.cos(a), 1.55+.62*math.sin(a), -2.05) for a in np.linspace(.1,math.pi-.1,9)], .14, '#f8a0c0')
W.sign('Vườn tương lai', (HX, 1.62, -1.86), .88, .20, bg='#458a88')
W.box((.72,.40,-2.25), (1.15,.10,.36), '#e4dccc', 'stone'); [W.box((.72+s*.42,.18,-2.25), (.16,.36,.30), '#d0c8bc', 'stone') for s in (-1,1)]; W.block(.72, -2.25, .60, .22)
def hoato(x, z, h, c, c2):      # hoa khổng lồ
    W.add(tube([(x,0,z),(x+.05,h*.5,z),(x,h,z)], .034), '#4c9c58', 'foliage', res=.4); W.add([ell((x+s*.17,h*.34,z), .18,.05,.08,(0,0,s*28)) for s in (-1,1)], '#64b45c', 'foliage', res=.24); W.add([ell((x+.17*math.cos(a),h+.17*math.sin(a),z+.02), .13,.13,.05) for a in np.linspace(0,2*math.pi,7)[:-1]], lambda P, n: mix(c, c2, ss(n[:,1]*.5+n[:,2]*.6, -.4, .9)), 'foliage', res=.24); W.add(ell((x,h,z+.05), .10,.10,.05), '#ffd460', res=.4); W.block(x, z, .10)
for x, z, h, c, c2 in ((-3.55,-2.55,1.35,'#e88ca8','#fcc8d8'),(-4.25,-2.15,1.0,'#a98ad6','#dcccf8'),(-2.95,-2.15,.85,'#f0a050','#ffd8a0'),(2.55,-2.45,1.15,'#a98ad6','#dcccf8'),(4.75,-2.35,1.25,'#e88ca8','#fcc8d8'),(-5.0,-2.9,1.5,'#f0a050','#ffd8a0')): hoato(x, z, h, c, c2)
def nam(x, z, h, r, c):      # nấm đèn
    W.add(lathe([(r*.32,0),(r*.24,h*.5),(r*.28,h)], (x,0,z), n=12), CR, res=.7); W.add(lathe([(r,h*.98),(r*.92,h*1.16),(r*.55,h*1.42),(0,h*1.52)], (x,0,z), n=18), c, res=.8); W.add([ell((x+r*.62*math.sin(a),h*1.24,z+r*.66*math.cos(a)), r*.12,r*.09,r*.09) for a in (-.8,0,.8)], CR, res=.35); W.block(x, z, r*.5)
nam(-3.95, -2.95, .52, .34, '#f08c78'); nam(2.05, -2.95, .40, .28, '#8ccad0'); nam(4.28, -2.9, .60, .36, '#f6bc4c')
pt2(-.55+3.4, -2.28+.0, .15, .26, '#4a88a6', '#ffd85a'); W.lamp(-5.45, -2.2, 1.9, '#4f7a8c')
cong(6.0, '#e88ca4', '#fcd0dc', '#fff0b0'); W.tree(-5.6, -4.8, 1.5); W.tree(4.6, -5.2, 1.35); W.tree(7.6, -4.4, 1.25); sh2(5.3, -2.9, .5, '#f8c0d0'); sh2(6.9, -2.6, .5, '#fff0b0'); sh2(7.9, -2.5, .46, '#f8c0d0'); hoato(7.3, -2.55, .95, '#e88ca8', '#fcc8d8'); sh2(-6.4, -2.4, .5, '#fff0b0'); W.fence(6.3, -3.2, 8.4, -3.2)

# ═════ đường ray chạy suốt
W.zone('all', 0)
W.box((0,.012,-1.15), (36,.036,1.16), '#dcd0c4', 'stone'); W.clear(-18, 18, -1.85, -.52)
W.add([box((x,.040,-1.15), .075,.016,.52,.008) for x in np.arange(-17.6, 17.7, .46)], lambda P, n: mix('#8e6656', '#c49a74', ss(n[:,1], .2, .9)), 'wood', res=.14); [W.box((0,.066,-1.15+s*.40), (36,.036,.045), '#94a4bc', 'trim') for s in (-1,1)]
forest_dry(W, .42, kinds=('round',)); W.mountains('alps')
W.finish(bake='nobake' not in sys.argv)
