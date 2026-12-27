# Chương 9 · Lửa thử vàng, gian nan thử sức.  a: dốc cỏ và bậc đá lên sườn núi sau trường, lò thử vàng trên bệ đá (x -12) · b: bãi nghỉ giữa rừng thông, bàn học ngoài trời, lều vải, thác nước (x 0) · c: mỏm đá nhìn hồ và dãy núi, cờ gió (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from contextlib import contextmanager
from worldlib import *
from lite import *
from sachworld import gia_sach
YT = .66      # sườn núi cao hơn đường mòn bấy nhiêu
def dat(x, z, y):
    ka = float(ss(x, -18, -16.5))*(1-float(ss(x, -7.5, -6))); y += ka*(min(1, max(0, (-.5-z)/1.5))*YT + float(ss(-z, 6.5, 12))*1.1)
    kc = float(ss(x, 6.8, 9.0)); y = y*(1-kc*.75*float(ss(-z, 5, 9))) - kc*float(ss(-z, 4.1, 6.2))*1.9
    return y
W = World('/home/user/book/ch09', zones=dict(a=-12, b=0, c=12), theme='alpine', seed=94, path='stones', ground=dat, theme_over=dict(hill=.62, leaf=['#2f7a70', '#4c9c78', '#88bc6c', '#c4dc84'], flowers=dict(blue=1.2, daisy=1.5, butter=1.0, pink=.6)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
DA = lambda P, n: mix('#8c9eb4', '#e6e6e0', ss(n[:,1]*.8+n[:,2]*.4+nz3(P, 4)*.35, -.5, .8))
GO = lambda P, n: mix('#a8745a', '#dcae84', ss(n[:,1]*.6+n[:,2]*.4+np.sin(P[:,1]*30)*.12, -.4, .8))
@contextmanager
def nang(dy):      # nhà và đồ đặt trên sườn cao
    k0 = W._keep
    def k(ob, *a, **q): ob.data.transform(Matrix.Translation(Vector((0, 0, dy)))); return k0(ob, *a, **q)
    W._keep = k; yield; W._keep = k0
def tuyet(x, z, s=1.0, col='#ffffff'):      # đá tảng lớn ghép
    y = W.h(W.x0+x, z); W.clay([([ell((0,.30*s,0), .55*s,.42*s,.42*s), ell((.42*s,.16*s,.10*s), .34*s,.26*s,.30*s), ell((-.44*s,.14*s,.06*s), .30*s,.22*s,.28*s)], DA)], (x,y,z), voxel=.045*s, tris=420, prof='stone'); W.clear(x-.8*s, x+.8*s, z-.45*s, z+.45*s); W.block(x, z, .70*s, .36*s)
def cuu(x, z, s=1.0, yaw=0):      # cừu bông
    y = W.h(W.x0+x, z); W.clay([([ell((0,.34,0), .27,.21,.20)]+[ball((.20*math.cos(a),.38+.13*math.sin(a),.09), .10) for a in np.linspace(0,6.28,8)[:-1]], '#fffaf0'), ([ell((.29,.42,.02), .10,.115,.09), ell((.26,.50,-.09), .035,.03,.06), ell((.26,.50,.13), .035,.03,.06)]+[cap((a*.14,0,b*.10), (a*.14,.20,b*.10), .035) for a in (-1,1) for b in (-1,1)], '#6a5a68')], (x,y,z), yaw=yaw, scale=s, voxel=.022, tris=620)
    q = math.radians(yaw); W.clear(x-.4, x+.4, z-.3, z+.3)
def cuichong(x, z, y, w=1.1, rows=4):      # đống củi có mái
    n = int(w/.17)
    for r in range(rows): W.add([cyl((x-w/2+.10+.165*k+.08*(r%2),y+.09+.145*r,z-.22), (x-w/2+.10+.165*k+.08*(r%2),y+.09+.145*r,z+.22), .078, n=9) for k in range(n-(r%2))], lambda P, n: mix('#9a6c58', '#f4d8a4', ss(n[:,2], .6, .9)), 'wood', res=.35)
    W.add([cap((x+s*(w/2+.02),y,z+q), (x+s*(w/2+.02),y+rows*.15+.28,z+q), .03) for s in (-1,1) for q in (-.22,.24)], '#8e6656', 'wood', res=.35); W.box((x,y+rows*.15+.32,z), (w+.30,.05,.74), '#5a92a8', 'roof', rot=(10,0,0)); W.block(x, z, w/2+.06, .28); W.clear(x-w/2-.1, x+w/2+.1, z-.35, z+.35)
# ═════ a · sườn núi sau trường
W.zone('a'); W.deck(-4.5, 4.5, -4.9, -2.0, YT)
W.ramps = [[W.x0-4.5, W.x0+4.5, [[-.5, 0.0], [-2.0, YT]]]]
# trường nhỏ ván gỗ, tháp chuông, phía sau bên trái
with nang(YT+.0):
    SX, SZ = -3.35, -6.6; W.house(SX, SZ, w=3.9, d=2.8, wh=2.0, rh=3.35, axis='x', wall=('clapboard', '#fff0c4'), roof=('shingle', '#4f92a8'), corner=CR, ridge='#3a7488', base='#d8dce0')
    for x in (-1.35, 1.35): W.window(SX+x, 1.12, SZ, .8, .9, shutters='#e0785c'); W.flowerbox(SX+x, .62, SZ+.12, .8)
    W.door(SX, SZ, .8, 1.55, '#3c80a6'); W.sign('Trường Em', (SX, 2.42, SZ+.42), 1.55, .36, bg='#c8584c'); [W.box((SX+s*.55,2.16,SZ+.36), (.06,.24,.06), CR, 'trim') for s in (-1,1)]
    W.box((SX,3.35,SZ-1.4), (.62,.55,.62), CR, 'trim'); W.add(lathe([(.52,0), (.03,.62), (0,.62)], (SX,3.62,SZ-1.4), n=4), '#e0785c', 'roof'); W.add(lathe([(.15,0), (.09,.16), (0,.20)], (SX,3.28,SZ-1.06), n=14), '#f2c050', res=.6)
# bậc đá giữa dốc cỏ
for k in range(6):
    z = -.62-.27*k; y = (-.5-z)/1.5*YT; W.clay([(box((0,-.02,0), .60-.02*(k%2),.055,.145,.035), DA)], (-1.35+.05*math.sin(k*2), y, z), yaw=(-4,3,-2)[k%3], voxel=.035, tris=170, prof='stone')
W.clear(-2.0, -.7, -2.2, -.4)
# bệ đá và lò thử vàng gạch vàng đất, đai thép xanh, ống khói cao
KX, KZ = .55, -4.15; BY = YT+.22
W.clay([([ell((0,.02,0), 1.35,.21,.98), ell((-.95,.05,.35), .42,.20,.36), ell((1.0,.03,.30), .40,.18,.34)], DA)], (KX,YT,KZ), voxel=.05, tris=760, prof='stone')
W.add([cyl((KX,YT+.10,KZ), (KX,BY+.06,KZ), .96, .93, n=30)], '#e8e6de', 'stone', 'stonewall', res=.8)
W.add(lathe(curve([(.82,.04), (.84,.62), (.76,1.08), (.50,1.46), (.27,1.74), (.215,2.20), (.215,2.44), (0,2.44)], 3), (KX,BY,KZ), n=30), '#ffd090', 'stone', 'brick', res=.8)
W.add([cyl((KX,BY+2.36,KZ), (KX,BY+2.48,KZ), .29,.29, n=18), cyl((KX,BY+2.48,KZ), (KX,BY+2.49,KZ), .17,.17, n=14)], lambda P, n: mix('#e8e6de', '#6a5a68', ss(P[:,1], BY+2.482, BY+2.488)), 'stone', res=.6)
W.add([cyl((KX,BY+.94,KZ), (KX,BY+1.03,KZ), .845,.815, n=30), cyl((KX,BY+1.70,KZ), (KX,BY+1.78,KZ), .315,.295, n=18)], '#3f7f9c', res=.6)
WY, FZ = BY+.62, KZ+.84      # tâm cửa kính, mặt trước lò
W.add([cyl((KX,WY,FZ-.24), (KX,WY,FZ-.03), .33, n=26)], '#6a3c40', res=.7)
W.add([ring((KX,WY,FZ+dz), .36, .055, axis='z', n=26) for dz in (-.03,.06)], '#e8e6de', 'stone', res=.28); W.add([ring((KX,WY,FZ+.135), .335, .024, axis='z', n=26)], '#3f7f9c', res=.28)
dots(W, [(KX+.37*math.cos(a),WY+.37*math.sin(a),FZ+.135) for a in np.arange(0,6.2,.785)], .020, YE)
W.mark('cua', KX, WY, FZ+.03)
# khe nóng phía dưới cửa kính và khay sắt để hơ thỏi vàng
W.box((KX,BY+.20,FZ+.02), (1.12,.17,.12), '#e8e6de', 'stone'); W.box((KX,BY+.205,FZ+.082), (1.0,.10,.01), '#ff9c48', 'glow'); W.box((KX,BY+.205,FZ+.080), (1.0,.10,.012), '#f08038'); W.add([cap((KX-.44+.11*k,BY+.15,FZ+.095), (KX-.44+.11*k,BY+.26,FZ+.095), .011) for k in range(9)], '#4a5468', res=.3)
SY = BY+.11; W.box((KX,SY-.02,FZ+.22), (1.22,.045,.27), '#5a7488'); W.box((KX,SY+.012,FZ+.355), (1.24,.05,.025), '#7c98ac'); [W.box((KX+s*.46,SY-.13,FZ+.16), (.06,.20,.10), '#4a6478') for s in (-1,1)]; W.mark('khay', KX, SY+.004, FZ+.22)
W.block(KX, KZ, 1.05); W.block(KX, FZ+.15, .66, .26); W.clear(KX-1.4, KX+1.4, KZ-1.1, FZ+.4)
# bàn đá đặt ba thỏi vàng, khăn xanh
TX, TZ = KX+1.62, FZ+.30; W.box((TX,YT+.19,TZ), (1.16,.38,.36), '#dfe2e0', 'stone', 'stonewall'); W.box((TX,YT+.405,TZ), (1.30,.06,.46), '#eceae2', 'stone'); W.box((TX,YT+.440,TZ+.01), (1.16,.014,.44), '#3f86ac'); W.box((TX,YT+.35,TZ+.234), (1.16,.18,.012), '#3f86ac'); dots(W, [(TX-.52+.13*k,YT+.27,TZ+.245) for k in range(9)], .020, YE)
W.mark('banda', TX, YT+.448, TZ); W.block(TX, TZ, .64, .25); W.clear(TX-.7, TX+.7, TZ-.3, TZ+.35)
# tảng đá nhỏ đỡ hạt chữ
HX, HZ = KX-1.28, FZ+.22; W.clay([([ell((0,.14,0), .24,.20,.20), ell((.13,.07,.06), .15,.11,.13)], DA), (ell((-.02,.325,0), .13,.022,.11), '#8cc464')], (HX,YT,HZ), voxel=.026, tris=420, prof='stone'); W.block(HX, HZ, .24); W.clear(HX-.35, HX+.35, HZ-.3, HZ+.3); W.mark('dahat', HX-.02, YT+.352, HZ+.02)
# vòng đá trắng giữ khoảng cách an toàn
for k, a in enumerate(np.linspace(-62, 62, 9)):
    q = math.radians(a); x, z = KX+math.sin(q)*1.30, FZ-.28+math.cos(q)*1.02
    W.clay([(ell((0,.035,0), .085,.062,.07), '#f6f4ee' if k % 2 else '#7ab4cc')], (x,YT,z), voxel=.022, tris=90, prof='stone')
# quanh lò: đống củi, chum nước, giá kìm sắt, thúng than, thùng gỗ
cuichong(2.75, -5.35, YT, 1.25, 4)
W.barrel(-1.62, -4.15, .27, .60, '#4a8cae'); W.add([cyl((-1.62,YT+.585,-4.15), (-1.62,YT+.595,-4.15), .20)], '#8cd0e4', res=.5)
W.add([cap((-2.45+s*.34,YT,-4.35), (-2.45+s*.34,YT+1.05,-4.35), .032) for s in (-1,1)]+[cap((-2.83,YT+.98,-4.35), (-2.07,YT+.98,-4.35), .028)], '#a8745a', 'wood', res=.4); W.block(-2.45, -4.35, .40, .12)
for k, (h, c) in enumerate(((.52,'#5a7488'), (.44,'#3f7f9c'), (.56,'#5a7488'))): x = -2.67+.22*k; W.add([cap((x-.018,YT+.95,-4.31), (x-.05,YT+.95-h,-4.31), .012), cap((x+.018,YT+.95,-4.31), (x+.05,YT+.95-h,-4.31), .012), ball((x,YT+.80,-4.31), .022)], c, res=.35)
wbasket(W, -2.95, -3.75, .22, .24, '#d8a868', fill='#5c5468'); W.block(-2.95, -3.75, .24)
W.crate(3.75, -4.3, .40, col='#d8ac74')
# dải suối nhỏ chảy xuống dốc bên phải và vũng nước
SU = lambda P, n: mix('#4aa4cc', '#c8eef4', ss(np.sin(P[:,2]*9+np.sin(P[:,0]*14)*1.4), .1, .95)*.7)
sx = lambda t: 4.02+.10*math.sin(t*2.1); zz = np.linspace(-6.2, -.30, 17); V_ = []; F_ = []
for i, z in enumerate(zz):
    for s in (-1, 1): V_.append((sx(z)+s*(.20+.03*math.sin(z*5)), W.h(W.x0+sx(z), float(z))+.035, float(z)))
    if i: b = 2*(i-1); F_.append((b, b+1, b+3, b+2))
W.mesh(V_, F_, SU, 'prop', flip_to=(0,1,0), smooth_=True, bake=False); W.add([ell((4.0,-.02,-.42), .55,.045,.26)], SU, res=.6, bake=False); W.clear(3.5, 4.55, -6.2, -.1); W.block(4.02, -1.7, .30, 1.45); W.block(4.02, -3.9, .30, .9); W.block(-4.35, -1.7, .12, 1.3)
for i, z in enumerate(np.arange(-3.9, -.3, .42)):
    for s in (-1, 1):
        if (i+s) % 3: W.clay([(ell((0,.03,0), .11,.08,.09), DA)], (sx(z)+s*.29, W.h(W.x0+4.0, z), z), voxel=.03, tris=70, prof='stone')
# cây cối, đá, biển chỉ đường, cừu, nhà gỗ xa
for x, z, s in ((-5.6,-4.4,1.25), (-6.6,-2.6,1.05), (4.9,-5.4,1.45), (5.9,-3.9,1.15), (3.9,-7.4,1.2), (-.6,-9.4,1.15), (-6.4,-7.6,1.4)): W.tree(x, z, s, 'pine')
tuyet(-4.55, -3.2, .9); tuyet(5.2, -1.5, .95); W.rock(-3.6, -.72, .26); W.rock(2.95, -.80, .20); W.rock(.55, -.9, .15)
shr(W, -3.35, -1.35, .30, fl='#fff0b0'); shr(W, 1.55, -1.15, .26, fl='#f8c0d0'); shr(W, -5.3, -1.1, .44, fl='#f8c0d0'); shr(W, 5.6, -.9, .42, fl='#fff0b0')
petal(W, [(x, W.h(W.x0+x, z)+.10, z) for x, z in ((-.2,-.75),(.2,-1.35),(1.0,-1.5),(2.2,-1.4),(2.7,-1.6),(-2.6,-1.2),(-2.9,-1.75),(.9,-.8),(1.9,-.72),(-2.4,-.75))], .055, '#5a86d8'); petal(W, [(x, W.h(W.x0+x, z)+.09, z) for x, z in ((0,-1.05),(1.35,-.75),(2.45,-1.0),(-3.1,-.95),(.6,-1.65),(-2.35,-1.55),(3.2,-1.35))], .055, '#ffffff')
wbasket(W, 3.2, -3.62, .19, .20, '#d8a868', fill='#f2b84c'); W.block(3.2, -3.62, .2); cuu(5.3, -2.55, 1.0, 200); cuu(-5.35, -2.2, .9, 10)
with nang(W.h(W.x0+3.4, -11.6)): W.house(3.6, -11.2, w=3.2, d=2.4, wh=1.7, rh=3.0, axis='z', wall=('clapboard', '#e8b48c'), roof=('shingle', '#c8685c'), corner=CR, ridge='#9c4c48'); W.window(3.0, 1.0, -11.2, .6, .65, shutters='#458a88'); W.door(4.2, -11.2, .7, 1.4, '#3c80a6')
W.bunting((KX+.25,BY+2.2,KZ+.1), (4.7,2.9,-5.2), 9, .30)
# ═════ b · bãi nghỉ giữa rừng thông
W.zone('b')
W.box((-.72,.08,-2.44), (.74,.16,.44), '#5a92a8', 'wood'); W.deck(-1.09, -.35, -2.72, -2.10, .16); W.table(.1, -1.75, 1.75, .62, .44, id='banhoc', col='#e0b07c'); W.rug(.1, -1.62, 2.7, 1.5, '#5aa0b8', '#fff2dc', '#f2b45c')
W.box((.82,.46,-1.92), (.26,.04,.20), CO); W.books(.82, .482, -1.92, 3, .72, lying=True); W.add(lathe([(.045,0), (.055,.12), (.045,.12), (.04,.02)], (.62,.44,-1.92)), '#3f8fa8', res=.4); W.add([cap((.62+a*.02,.48,-1.92), (.62+a*.05,.67,-1.92+b*.02), .009) for a, b in ((-1,0),(1,1),(0,-1))], YE, res=.3)
for x, c in ((-.45,'#4a88a6'), (.62,'#e08a5c')): W.add([cyl((x,0,-1.10), (x,.27,-1.10), .17,.155, n=16)], GO, 'wood', res=.5); W.add([cyl((x,.27,-1.10), (x,.30,-1.10), .165, n=16)], c, res=.5); W.block(x, -1.10, .18)
# lều vải sọc
TX, TZ = 3.05, -3.75; r0 = 1.30; nn = 12; V_ = [(TX, 2.35, TZ)]
for i in range(nn+1): a = math.radians(115+(425-115)*i/nn); V_.append((TX+math.cos(a)*r0, 0, TZ+math.sin(a)*r0))
W.mesh(V_, [(0,i,i+1) for i in range(1, nn+1)], '#ffffff', 'roof', smooth_=False, bake=True) if 0 else None
for i in range(nn):
    a, b = math.radians(108+(432-108)*i/nn), math.radians(108+(432-108)*(i+1)/nn); N_ = [(TX+.03*math.cos(a),2.24,TZ+.03*math.sin(a)), (TX+math.cos(a)*r0*.965,0,TZ+math.sin(a)*r0*.965), (TX+math.cos(b)*r0*.965,0,TZ+math.sin(b)*r0*.965)]; T_ = [(TX+.05*math.cos(a),2.30,TZ+.05*math.sin(a)), (TX+math.cos(a)*r0,0,TZ+math.sin(a)*r0), (TX+math.cos(b)*r0,0,TZ+math.sin(b)*r0)]; m = (a+b)/2
    c = ('#3f8fa8', '#fff6e4')[i % 2]; W.mesh(T_, [(0,1,2)], c, 'trim', flip_to=(math.cos(m),.4,math.sin(m)), bake=False); W.mesh(N_, [(0,1,2)], '#dcc4a4', 'trim', flip_to=(-math.cos(m),-.4,-math.sin(m)), bake=False)
W.add([cap((TX+q*.02,2.2,TZ), (TX+q*.20,2.72,TZ+e*.12), .022) for q, e in ((-1,1),(1,-1),(.3,1))], '#a8745a', 'wood', res=.4); W.block(TX, TZ, 1.25); W.clear(TX-1.4, TX+1.4, TZ-1.4, TZ+1.4)
W.add([ell((TX-.02,.10,TZ+.35), .52,.11,.55)], '#f2b45c', res=.6); W.add([ell((TX-.05,.24,TZ+.10), .30,.10,.18)], CO, res=.5); W.lantern(TX, 1.35, TZ+.62, .10)
# thác nước nhỏ trên vách đá phía sau bên trái
CX, CZ = -3.3, -6.3
W.clay([([ell((-1.2,1.0,0), 1.0,1.5,.8), ell((1.15,.9,-.05), .95,1.35,.8), ell((0,1.0,-.45), 1.1,1.45,.6), ell((-2.1,.4,.2), .8,.8,.6), ell((2.0,.35,.2), .75,.75,.6)], DA), (ell((0,2.42,-.45), 1.15,.12,.5), '#8cc464'), (ell((-1.25,2.42,0), .72,.14,.5), '#8cc464'), (ell((1.2,2.16,-.05), .66,.13,.5), '#8cc464')], (CX,0,CZ), voxel=.10, tris=1500, prof='stone')
V_ = []; F_ = []
for i, (y, z) in enumerate(((2.44,-.35), (2.30,.24), (1.6,.40), (.8,.52), (.05,.62))):
    for q in (-1, 0, 1): V_.append((CX+.02+q*(.30+.03*i), y, CZ+z+(.05 if q == 0 else 0)))
    if i:
        for q in (0, 1): b = 3*(i-1)+q; F_.append((b, b+1, b+4, b+3))
W.mesh(V_, F_, lambda P, n: mix('#5ab4d8', '#f4fdff', ss(np.sin((P[:,0]-CX)*17)+np.sin(P[:,1]*5)*.4, -.4, 1.0)), 'prop', flip_to=(0,.2,1), smooth_=True, bake=False)
W.water(-4.9, -1.9, -5.4, -4.0, y=-.10, shore=.9); W.add([ell((CX+dx,.02,CZ+.80+dz), .22,.12,.14) for dx, dz in ((-.35,0),(0,.05),(.35,0))], '#ffffff', res=.5, bake=False)
for x, z, r in ((-5.0,-3.7,.24), (-1.75,-4.2,.26), (-4.1,-3.55,.18), (-2.6,-3.6,.16)): W.rock(x, z, r)
reeds(W, -1.65, -4.7, 7, .7)
# hàng rào gỗ, đồng cỏ có cừu, cây thông, bảng tên, ba lô, dây đèn
W.fence(-1.0, -4.6, 1.5, -4.6, 'rail', '#d8a878'); cuu(-.4, -5.5, 1.05, 15); cuu(.75, -6.1, .95, 190)
for x, z, s in ((-5.3,-2.6,1.0), (4.9,-4.9,1.4), (5.9,-3.1,1.2), (1.1,-8.6,1.1), (-6.4,-4.8,1.35), (-5.9,-7.6,1.5), (3.5,-7.6,1.25), (4.95,-2.0,.8)): W.tree(x, z, s, 'pine')
W.sign('Bãi Nghỉ', (-2.95, .86, -2.55), .84, .26, bg='#c8584c', post=True)
for x, z, c, d in ((-1.62,-2.75,'#e87a64','#fff0c8'), (1.92,-2.55,'#4a88c0','#ffd85a')): W.clay([([box((0,.20,0), .15,.19,.09,.06), box((0,.13,.11), .10,.08,.04,.03)], c), ([box((0,.32,.085), .13,.055,.03,.02), cap((-.11,.38,-.02), (.11,.38,-.02), .018)], d)], (x,0,z), yaw=-15, voxel=.022, tris=420); W.block(x, z, .18)
W.lamp(-1.35, -3.55, 1.75, '#3f7f9c'); bulbline(W, (-1.35,1.95,-3.55), (TX-.1,2.55,TZ+.1), 10, .38)
pt(W, 1.85, -1.35, .17, .26, '#4a88a6', fl='#ffd85a'); shr(W, -3.9, -1.15, .42, fl='#f8c0d0'); shr(W, 3.9, -1.25, .40, fl='#fff0b0'); shr(W, 2.6, -1.9, .26, fl='#f8c0d0')
with nang(W.h(W.x0+5.2, -10.8)): W.house(5.0, -10.4, w=3.4, d=2.4, wh=1.8, rh=3.2, axis='x', wall=('clapboard', '#f4d4a0'), roof=('shingle', '#c8685c'), corner=CR, ridge='#9c4c48', chimney=(.9,0)); W.window(4.1, 1.05, -10.4, .65, .7, shutters='#458a88'); W.window(5.9, 1.05, -10.4, .65, .7, shutters='#458a88'); W.door(5.0, -10.4, .7, 1.45, '#3c80a6')
# ═════ c · mỏm đá nhìn hồ và dãy núi, cờ gió
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#b07a5c', '#80584c'), kieu='da')
W.water(-6.5, 8.5, -30, -9.5, y=-1.30, shore=2.2)
for x, z, r, h in ((-3.9,-3.95,.95,.55), (-2.2,-4.25,.85,.45), (-.5,-4.35,.95,.40), (1.3,-4.4,.95,.36), (3.1,-4.3,.95,.42), (4.9,-4.0,.95,.58)): W.clay([([ell((0,-.18,0), r,h,.55), ell((r*.5,-.25,.1), r*.55,h*.8,.5)], DA)], (x,0,z), yaw=W.rs.uniform(-12,12), voxel=.07, tris=300, prof='stone')
# lan can gỗ dây thừng trên mép đá
PX = [-4.2,-3.0,-1.8,-.6,.6,1.8,3.0,4.2]
W.add([cap((x,0,-3.45), (x,.72,-3.45), .042) for x in PX], GO, 'wood', res=.45); dots(W, [(x,.76,-3.45) for x in PX], .055, YE); [W.add(tube([(a+(b-a)*t, h-.09*math.sin(math.pi*t), -3.45) for t in np.linspace(0,1,6)], .016), '#f6e4c0', res=.35) for a, b in zip(PX, PX[1:]) for h in (.64,.38)]; W.block(0, -3.45, 4.3, .08)
# cờ gió: cột cao treo cờ nheo nhiều màu, cán chong chóng
def coGio(x, z, h, cols, s=1, w=.92):
    W.add([cyl((x,0,z), (x,h,z), .035,.026, n=10)], CR, 'trim', res=.5); W.ball((x,h+.05,z), .06, YE); W.clay([(ell((0,.05,0), .20,.12,.18), DA)], (x,0,z), voxel=.035, tris=120, prof='stone'); W.block(x, z, .18)
    for k, c in enumerate(cols):
        y = h-.10-.34*k; n = 8; V_ = []; F_ = []; ww = w*(1-.10*k)
        for i in range(n+1): t = i/n; q = .145*(1-t*.86); wz = .10*math.sin(t*6+k)*t; V_ += [(x+s*(.03+t*ww), y+q-.05*t+.05*math.sin(t*5+k)*t, z+wz), (x+s*(.03+t*ww), y-q-.05*t+.05*math.sin(t*5+k)*t, z+wz)]
        for i in range(n): b = 2*i; F_.append((b, b+1, b+3, b+2))
        W.mesh(V_, F_, lambda P, n, c=c: mix(c, '#fff6e2', (np.sin((P[:,0]-x)*22) > .55)*.55), 'trim', flip_to=(0,0,1), bake=False, smooth_=True); W.mesh(V_, F_, c, 'trim', flip_to=(0,0,-1), bake=False, smooth_=True)
coGio(-2.75, -2.85, 2.75, ('#e85c4c','#f2b84c','#3f8fc0','#4aa07c')); coGio(3.62, -2.95, 2.95, ('#3f8fc0','#e85c4c','#f2b84c','#b07ad0')); coGio(5.35, -2.4, 2.35, ('#f2b84c','#4aa07c','#e85c4c'), 1, .75); coGio(-4.6, -2.3, 2.3, ('#3f8fc0','#f29eb6','#f2b84c'), 1, .75)
W.bunting((-2.72,1.62,-2.86), (3.6,1.75,-2.96), 15, .22)
# ống nhòm nhìn xa trên giá ba chân
OX, OZ = -1.25, -2.92; W.add([cap((OX,.82,OZ), (OX+dx,0,OZ+dz), .024) for dx, dz in ((-.24,.14),(.24,.14),(0,-.26))], GO, 'wood', res=.4); W.add([cyl((OX-.10,.90,OZ+.12), (OX+.12,1.02,OZ-.22), .060,.085, n=14), ball((OX,.86,OZ), .05)], '#3c80a6', res=.6); W.add([cyl((OX+.115,1.017,OZ-.21), (OX+.135,1.028,OZ-.24), .095, n=14), cyl((OX-.12,.888,OZ+.15), (OX-.09,.905,OZ+.10), .068, n=14)], YE, res=.6); W.block(OX, OZ, .26)
# tháp đá xếp, ghế gỗ, chậu hoa, biển tên mỏm đá
def thap(x, z, s=1.0): y = 0; [W.clay([(ell((0,h*.5,0), r,h*.56,r*.85), DA)], (x+.015*math.sin(k*3),sum(q[1] for q in L_[:k])*s,z), scale=s, voxel=.03, tris=90, prof='stone') for L_ in [((.24,.15),(.19,.13),(.15,.11),(.11,.09),(.07,.07))] for k, (r, h) in enumerate(L_)]; W.block(x, z, .24*s); W.clear(x-.3, x+.3, z-.3, z+.3)
wbasket(W, -3.3, -1.98, .15, .15, '#d8a868', fill='#e85c4c', y=.455); thap(.25, -2.95, 1.0); thap(4.35, -1.75, 1.15); thap(-3.75, -1.55, .9)
W.bench(-3.05, -2.05, 1.15, '#4a90b0', back=False); W.sign('Mỏm Gió', (4.62, .98, -2.95), .84, .26, bg='#3c80a6', post=True)
pt(W, 4.05, -.98, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, -2.35, -2.55, .16, .24, '#e08a5c', fl='#f29eb6'); shr(W, -4.7, -.95, .40, fl='#fff0b0'); shr(W, 5.3, -.95, .42, fl='#f8c0d0')
for x, z, s in ((-6.3,-3.0,1.3), (6.5,-3.3,1.25), (-5.8,-5.2,1.2), (7.4,-1.9,1.05)): W.tree(x, z, s, 'pine')
petal(W, [(-3.4,.06,-.75),(-2.6,.06,-1.45),(-1.9,.06,-.55),(-.9,.06,-.45),(.15,.06,-1.05),(2.6,.06,-.55),(3.3,.06,-1.6),(4.7,.06,-.6),(1.9,.06,-2.5),(-.3,.06,-2.2)], .06, '#7a8ce8'); petal(W, [(-3.0,.06,-.5),(-2.1,.06,-.85),(-.4,.06,-.75),(2.2,.06,-1.0),(3.0,.06,-.9),(4.4,.06,-1.3),(-1.5,.06,-2.1)], .06, '#fff2b0')
# làng nhỏ bên hồ
for x, z, c, r in ((-8.6,-10.6,'#fff0d0','#c8685c'), (-10.4,-12.0,'#dcecec','#5a8ca8'), (-7.4,-13.6,'#ffe4bc','#5a8ca8'), (9.9,-11.2,'#ffe4bc','#5a8ca8'), (11.6,-12.6,'#fff0d0','#c8685c')):
    with nang(W.h(W.x0+x, z)-.05): W.house(x, z, w=1.7, d=1.4, wh=1.0, rh=1.75, axis='z', wall=('plaster', c), roof=('shingle', r), corner=None, ridge=r); W.window(x-.35, .62, z, .32, .38, glow=True); W.door(x+.32, z, .34, .72, '#3c80a6')
W.zone('all', 0); forest_dry(W, .9, kinds=('pine','pine','round'), s=1.0); W.mountains('alps', amp=1.15)
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
