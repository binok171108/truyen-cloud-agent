# Chương 7 · Bay lên trang trại.  a: vườn khinh khí cầu, lều sọc tròn, cọc neo (x -13) · giữa a và b, phía xa: thung lũng làng đồ chơi để nhìn từ trên cao · b: trang trại của Na, chuồng đỏ mái gãy, tháp ủ cỏ, vũng bùn (x 0) · c: ba hàng ruộng bậc thoai thoải, bù nhìn, cối xay gió (x 12.5)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
import deco
gfn = lambda x, z, y: y*(1-.55*float(ss(-z, 8, 12))*float(ss(x, -24, -18))*(1-float(ss(x, 5, 11))))      # thung lũng giữa a và b thoai thoải để đặt làng nhỏ
W = World('/home/user/book/ch07', zones=dict(a=-13, b=0, c=12.5), theme='alpine', seed=707, path='dirt', ground=gfn, theme_over=dict(hill=1.05, pine=['#3f8272', '#9cd08c'], far=['#84bc7c', '#a8d48c'], ground=['#9cc870', '#b8dc88', '#8cbc68'], grass=['#d8ec94', '#acd67c', '#84c06c', '#609c64'], leaf=['#4a8a74', '#70b07c', '#9ccc80', '#c8e0a0'], flowers=dict(daisy=1.5, butter=1.1, pink=.8, blue=.8)))
track(W); small(W, 1.0)
_k0 = W._keep; TIET = dict(a=.55, b=.54, c=.46, all=.45)
def giam(ob, prof):      # món nặn dày lưới mà đứng nhỏ trong khung: rút bớt tam giác, giữ dáng và màu
    t = sum(len(q.vertices)-2 for q in ob.data.polygons)
    if prof not in ('prop', 'roof', 'wood', 'foliage') or t < 110: return
    bpy.ops.object.select_all(action='DESELECT'); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = TIET.get(W.zn, .6); m.use_collapse_triangulate = True; dg = bpy.context.evaluated_depsgraph_get(); n = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); ob.modifiers.clear(); ob.data = n
def _keep(ob, prof, tex, bake=True, zone=None):
    if not tex: giam(ob, prof)
    return _k0(ob, prof, tex, bake, zone)
W._keep = _keep
KEM, GO, GOD, LAM, NGOC, SAN, VANG, HONG, DO = '#fffaf0', '#e2b886', '#a8785c', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2604e'
H_ = lambda x, z: W.h(W.x0+x, z)
def quad(P, col, prof='trim', d=(0,0,1), **k): W.mesh(P, [tuple(range(len(P)))], col, prof, flip_to=d, bake=k.pop('bake', False), **k)
def phu(x0, x1, z0, z1, col, dy=.05, step=1.0, prof='distant'):      # thửa ruộng, đường, ao: tấm phủ theo mặt đất
    nx, nz = max(2, int((x1-x0)/step)+1), max(2, int((z1-z0)/step)+1); xs, zs = np.linspace(x0, x1, nx), np.linspace(z0, z1, nz)
    W.mesh([(float(x), H_(x, z)+dy, float(z)) for z in zs for x in xs], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)], col, prof, flip_to=(0,1,0), bake=False, smooth_=True)
def dai(pts, w, col, dy=.07, prof='distant'):      # dải lượn theo mặt đất: đường làng, suối
    V_ = []
    for i, (x, z) in enumerate(pts):
        a, b = pts[max(0,i-1)], pts[min(len(pts)-1,i+1)]; l = math.hypot(b[0]-a[0], b[1]-a[1]); nx, nz = -(b[1]-a[1])/l, (b[0]-a[0])/l
        V_ += [(x+nx*w*s, H_(x+nx*w*s, z+nz*w*s)+dy, z+nz*w*s) for s in (-1,1)]
    W.mesh(V_, [(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pts)-1)], col, prof, flip_to=(0,1,0), bake=False, smooth_=True)
def nhaxiu(x, z, s, c, rc, yaw=0, thap=False):      # nhà làng bé xíu nhìn từ trên cao: khối tường, mái chóp, cửa, ống khói
    y = H_(x, z)-.03; A = dict(at=(x,y,z), yaw=yaw, scale=s, bake=False); w, d, h, r = (.62,.46,.56,.42) if not thap else (.34,.34,1.15,.62)
    W.add([box((0,h/2,0), w/2,h/2,d/2,.01)], c, 'distant', res=.3, **A)
    W.add([extr([(-d/2-.09,h-.04),(d/2+.09,h-.04),(0,h+r)], w+.14, (0,0,0), (0,90,0))], lambda P, n: mix(rc, '#fff0dc', ss(n[:,1], .5, 1)*.18), 'distant', res=.3, **A)
    W.add([box((0 if thap else -.12,.15,d/2+.006), .07,.15,.008,.002)], '#4a88a6', 'distant', res=.2, **A); W.add([box((q,.33 if not thap else .72,d/2+.006), .055,.06,.008,.002) for q in ((.14,) if not thap else (0,))], '#ffeaa0', 'distant', res=.2, **A)
    if not thap: W.add([box((.18,h+r*.72,-.06), .045,.14,.045,.004)], '#e8d8c4', 'distant', res=.2, **A)
def thongxiu(x, z, s): y = H_(x, z)-.02; W.add([cyl((x,y+.16*s,z),(x,y+.62*s,z),.25*s,.0,n=7), cyl((x,y+.45*s,z),(x,y+.98*s,z),.19*s,.0,n=7), cyl((x,y,z),(x,y+.2*s,z),.05*s,n=5)], lambda P, n: mix('#3a8266', '#8ccc72', ss(P[:,1], y+.1*s, y+.95*s)), 'distant', res=.3, bake=False)
def cayxiu(x, z, s, c='#8cc85c'): y = H_(x, z); W.add([ell((x,y+.42*s,z), .30*s,.30*s,.30*s), ell((x+.16*s,y+.33*s,z+.08*s), .20*s,.19*s,.20*s)], lambda P, n: mix('#4a9a5c', c, ss(n[:,1], -.4, .8)), 'distant', res=.3, bake=False)
def huongduong(x, z, h=.85, y=None):
    y = H_(x, z) if y is None else y; W.add([cap((x,y,z),(x+.02,y+h,z),.016)], '#6cb04c', 'foliage', res=.3); W.add([ell((x+q*.09,y+h*.48+q*.05,z+.02), .095,.022,.05,(0,0,q*24)) for q in (-1,1)], '#7cc25c', 'foliage', res=.3)
    W.add([ell((x+.02+.088*math.cos(a),y+h+.088*math.sin(a),z+.03), .052,.030,.012,(0,0,math.degrees(a))) for a in np.linspace(0,2*math.pi,11)[:-1]], '#ffc84a', res=.28); W.add([ell((x+.02,y+h,z+.045), .062,.062,.022)], '#96684c', res=.34)

# ═════ a · vườn khinh khí cầu. Giỏ của truyện đứng ở x -14.0 z -1.6, vải bóng nằm dài sang phải tới x -8.6
W.zone('a')
W.clear(-5.3, 5.2, -3.9, -.15); gx, gz = -1.0, -1.6
# vòng đất dọn sạch quanh giỏ, viền đá trắng
V_ = [(gx, .016, gz)]+[(gx+1.55*math.cos(a), .014, gz+1.25*math.sin(a)) for a in np.linspace(0, 2*math.pi, 33)[:-1]]; W.mesh(V_, [(0, 1+(k+1)%32, 1+k) for k in range(32)], lambda P, n: mix('#e8d4a4', '#f6ecc8', ss(nz3(P,3), -.4, .5)), 'stone', flip_to=(0,1,0), bake=False, smooth_=True)
for k in range(18): a = 2*math.pi*k/18+.1; W.add([ell((gx+1.56*math.cos(a), .03, gz+1.26*math.sin(a)), .085,.045,.065,(0,k*40,0))], lambda P, n: mix('#c4ccd0', KEM, ss(n[:,1], -.2, .7)), 'stone', res=.3)
# bậc gỗ trèo vào giỏ, bên trái
for k, (w_, h_) in enumerate(((.62,.15),(.34,.30))): W.box((-2.28+.14*k,h_/2,-1.6), (w_,h_,.66), ('#d8a878',GO)[k], 'wood')
W.block(-2.26, -1.6, .33, .35)
# lều sọc tròn: tường rủ xếp nếp, mái nhọn, diềm lượn, cờ; quầy gỗ trước cửa
TX, TZ, R = -4.45, -3.15, 1.12
SO_ = 22; mo0, mo1 = math.pi/2-.62, math.pi/2+.62      # sọc thật: mỗi sọc một mảnh; khe cửa quay ra máy quay
vong = lambda r_, a: (TX+r_*math.cos(a), TZ+r_*math.sin(a))
for k in range(SO_):
    a0, a1 = 2*math.pi*k/SO_, 2*math.pi*(k+1)/SO_; am = (a0+a1)/2; c = ('#f08a78', KEM)[k % 2]; d = (math.cos(am), .15, math.sin(am)); (x0, z0), (x1, z1) = vong(R, a0), vong(R, a1)
    if not mo0 < am < mo1: W.mesh([(x0,0,z0),(x1,0,z1),(x1,1.34,z1),(x0,1.34,z0)], [(0,1,2,3)], c, 'trim', bake=False, flip_to=d); W.mesh([(x0,0,z0),(x1,0,z1),(x1,1.34,z1),(x0,1.34,z0)], [(0,1,2,3)], '#ffe6c4', 'distant', bake=False, flip_to=tuple(-q for q in d))
    (x0, z0), (x1, z1), (xm, zm) = vong(R+.20, a0), vong(R+.20, a1), vong(R+.22, am); dm = (math.cos(am), .8, math.sin(am)); W.mesh([(TX,2.52,TZ),(x0,1.36,z0),(x1,1.36,z1)], [(0,1,2)], c, 'roof', bake=False, flip_to=dm); W.mesh([(x0,1.36,z0),(x1,1.36,z1),(x1,1.25,z1),(xm,1.16,zm),(x0,1.25,z0)], [(0,1,2,3,4)], ('#e8705c', '#fff0d4')[k % 2], 'trim', bake=False, flip_to=d)
    W.mesh([(TX,2.49,TZ),(x0,1.34,z0),(x1,1.34,z1)], [(0,1,2)], '#ffe6c4', 'distant', bake=False, flip_to=(0,-1,0))
for q in (-1, 1): a = math.pi/2+q*.62; x, z = vong(R, a); W.add([cap((x,0,z),(x,1.34,z),.03)], '#e8705c', 'trim', res=.4, bake=False)
W.add([cap((TX,2.45,TZ),(TX,2.95,TZ),.022)], GOD, res=.4); W.ball((TX,2.97,TZ), .05, VANG, res=.4); quad([(TX+.02,2.92,TZ),(TX+.02,2.68,TZ),(TX+.48,2.80,TZ)], LAM, two=False) if 0 else W.mesh([(TX+.02,2.92,TZ),(TX+.02,2.66,TZ),(TX+.50,2.79,TZ)], [(0,1,2),(2,1,0)], LAM, 'trim', bake=False)
W.box((TX,.28,TZ+R-.06), (1.0,.56,.34), '#5a9cb4', 'prop'); W.box((TX,.575,TZ+R-.04), (1.14,.05,.44), GO, 'wood'); [W.box((TX-.34+.34*k,.28,TZ+R+.12), (.25,.40,.02), '#8cc4d4', 'trim') for k in range(3)]; W.block(TX, TZ, 1.15); W.block(TX, TZ+R-.06, .58, .26)
jug(W, TX-.34, .60, TZ+R-.04, 1.1, '#ffd45c'); [W.add(lathe([(.030,0),(.040,.085),(.034,.085),(.026,.01),(0,.01)], (TX-.05+.13*k,.60,TZ+R)), ('#f0826c','#8cc4d4','#8cc26c')[k], res=.42) for k in range(3)]; vaseL(W, TX+.42, .60, TZ+R-.08, LAM, '#ffd85a', .8)
# biển vườn trên hai cột, dây cờ
for q in (-1, 1): W.add([cyl((2.6+q*1.28,0,-4.55),(2.6+q*1.28,2.15,-4.55),.055,n=12)], GO, 'wood', res=.7); W.ball((2.6+q*1.28,2.2,-4.55), .085, SAN, res=.5); shr(W, 2.6+q*1.34, -4.25, .30, fl=('#fff6e2','#ffd85a')[q > 0])
W.sign('Vườn Khinh Khí Cầu', (2.6, 1.78, -4.50), 2.42, .42, bg='#4a88a6', edge='#c8875c'); W.bunting((1.32,1.50,-4.5), (3.88,1.50,-4.5), 9, .16); W.bunting((TX+.9,1.9,TZ+.2), (1.32,2.15,-4.55), 15, .55)
# ống gió sọc, thùng, bao cát, giỏ picnic, bàn gỗ
W.add([cyl((-6.2,0,-2.2),(-6.2,2.45,-2.2),.030,n=8)], '#8aa0b4', res=.6); W.add([cyl((-6.15+.20*k,2.36-.035*k,-2.2),(-5.95+.20*k,2.325-.035*k,-2.2),.145-.017*k,.128-.017*k,n=14) for k in range(5)], lambda P, n: np.where((np.floor((P[:,0]+6.15)/.20) % 2 == 0)[:,None], hexrgb('#f29a4c'), hexrgb(KEM)), 'trim', res=1, bake=False); W.block(-6.2, -2.2, .07)
for x, z, s in ((-5.95,-1.15,.34),(-6.35,-1.35,.30)): W.sack(x, z, s)
W.crate(5.35, -1.25, .42); wbasket(W, 5.35, -1.25, .17, .14, '#d8a868', fill='#f0826c', y=.42, n=7); W.crate(4.92, -1.72, .36, col='#8cb8c4'); W.barrel(5.85, -2.5, .22, .48, '#4a88a6')
W.bench(-3.3, -5.1, 1.1, '#5aa4b8'); W.lamp(4.9, -4.9, 2.0, '#4f7a8c')
# dây neo hai quả bóng phía sau (bóng là đạo cụ kkc): cọc gỗ, dây
for (bx, by, bz) in ((2.55,.35,-8.3), (-4.6,1.75,-8.6)):
    for q, w in ((-1,.55),(1,.55),(-1,-.4),(1,-.4)):
        px, pz = bx+q*1.05, bz+w*1.5; y = H_(px, pz); W.add([cap((px,y-.05,pz),(px+q*.05,y+.20,pz),.035)], GOD, 'wood', res=.35); W.add([cap((px,y+.15,pz),(bx+q*.38,H_(bx,bz)+by+.30,bz+w*.5),.011)], '#fff2dc', 'trim', res=.25, bake=False)
for x, z, s in ((-9.4,-4.6,1.0),(-10.9,-2.9,.85),(-8.3,-7.4,1.15),(-6.9,-10.6,1.2),(5.7,-7.6,.85)): W.tree(x, z, s, 'pine')
W.tree(-7.4, -3.9, .95, 'birch'); W.tree(-11.6, -6.9, 1.0); W.tree(-1.2, -12.2, 1.2, 'pine'); W.tree(.6, -13.6, 1.3, 'pine')
for x, z, s, f in ((-7.6,-1.5,.42,'#ffd85a'),(-6.9,-4.9,.4,'#fff6e2'),(-2.2,-4.7,.34,'#f29eb6'),(6.5,-3.4,.40,'#ffd85a'),(.1,-5.0,.34,'#fff6e2')): shr(W, x, z, s, fl=f)
W.fence(-9.0, -2.4, -6.9, -2.7, 'log'); W.fence(5.4, -3.6, 7.4, -3.9, 'log'); W.rock(-8.6, -.75, .22); W.rock(6.9, -1.2, .18); deco.cuu(W, -8.3, -3.6, .9, 30)

# ═════ thung lũng làng đồ chơi: nhìn từ giỏ bay thì nhà cửa bé xíu (nhà cao chừng .8 m, đứng xa sau lưng giỏ)
W.zone('all', -6.5); r = random.Random(77)
SOCR = lambda c0, c1, f, ax=0: (lambda P, n: mix(c0, c1, ss(np.sin(P[:,ax]*f), -.25, .25)))
for x0, x1, z0, z1, c in ((-11.5,-7.2,-17.5,-13.6,SOCR('#f4dc94','#fff0bc',7)),(-6.6,-3.4,-16.8,-13.2,SOCR('#bce094','#a4d080',8,2)),(4.1,8.0,-17.2,-13.0,SOCR('#c8b8e8','#d8c8f4',8)),(-11.0,-6.6,-23.2,-18.6,SOCR('#a8d488','#c8e4a0',6,2)),(3.4,8.2,-23.0,-18.4,SOCR('#f4d478','#fff0b0',6)),(-3.2,1.2,-28.6,-24.6,SOCR('#f4b4c4','#fbdce4',6)),(-11,-5.6,-29.6,-25.0,SOCR('#ffe08c','#f0c860',5,2)),(4.0,9.2,-29.4,-24.8,SOCR('#b0d890','#c4e88c',5))): phu(x0, x1, z0, z1, c)
song = [(-12+.9*k, -11.4-5.2*ss(k/24, .25, .8)-1.1*math.sin(k*.55)) for k in range(26)]; song = [(a, float(b)) for a, b in song]; dai(song, .62, '#f2e6c0', .045); dai(song, .46, lambda P, n: mix('#6cbce0', '#b4e4f2', ss(np.sin(P[:,0]*3+P[:,2]*2), .2, .9)*.7), .065)
duong = [(1.9+.9*math.sin(k*.42), -12.2-1.0*k) for k in range(20)]; dai(duong, .20, '#f4e6c4', .075); dai([(-9.5+1.0*k, -18.1+.35*math.sin(k*.9)) for k in range(18)], .17, '#f4e6c4', .07)
MAU = (('#fffaf0','#e8705c'),('#ffe9c0','#4a88a6'),('#d8ecea','#f0a04c'),('#fbd8d4','#8a7ac0'),('#fff2c8','#e2604e'),('#e0ecf8','#458a88'))
NHA = [(-1.9,-13.6,1.05,14),(-.5,-14.6,1.0,-10),(-2.1,-15.6,1.0,20),(.1,-16.4,1.1,-16),(3.1,-14.0,1.0,-24),(3.3,-15.8,1.05,-12),(-1.0,-17.0,1.1,6),(-2.7,-19.3,1.1,24),(-1.1,-19.6,1.05,-8),(.5,-19.0,1.1,10),(-3.9,-21.3,1.1,0),(-1.9,-21.8,1.15,16),(.6,-21.6,1.1,-18),(-5.3,-19.6,1.05,30),(-4.9,-23.4,1.2,10),(2.6,-24.6,1.2,-20),(-7.9,-24.3,1.1,20),(9.3,-19.4,1.1,-20),(9.0,-15.0,1.0,-30),(-12.6,-15.2,1.1,24),(-12.3,-20.4,1.1,10)]
for k, (x, z, s, yw) in enumerate(NHA): nhaxiu(x, z, s, *MAU[k % 6], yw)
nhaxiu(1.0, -17.8, 1.25, '#fffaf0', '#e8705c', -8, True)
for k in range(50):
    x, z = r.uniform(-13.5, 10.5), r.uniform(-30, -12.6)
    if any(abs(x-a) < .75 and abs(z-b) < .9 for a, b, *_ in NHA) or min(math.hypot(x-a, z-b) for a, b in song+duong) < .8: continue
    (thongxiu if k % 3 else cayxiu)(x, z, r.uniform(.75, 1.15))
for k in range(9): cayxiu(-3.0+.55*k, -12.7+.25*math.sin(k*2), .62, '#f4a0b8' if k % 2 else '#b4dc70')
for k in range(7): x, z = (-9.9+.62*k, -12.55+.3*math.sin(k*2.4)); y = H_(x, z); W.add([ell((x,y+.10,z), .11,.085,.075), ell((x+.11,y+.13,z), .045,.045,.04)], ('#fffdf6','#fffdf6','#f6e4cc')[k % 3], 'distant', res=.22, bake=False)
for x, z, s, k in ((-6.0,-9.6,.9,'pine'),(-1.6,-10.4,.8,'pine'),(.4,-8.9,.85,'birch')): W.tree(x, z, s, k)
# giữa a và b: bụi hoa, rào gỗ, biển chỉ đường
W.zone('all', -6.5); shr(W, -.4, -3.2, .44, fl='#fff6e2'); shr(W, .8, -3.9, .5, fl='#ffd85a'); W.fence(-1.3, -2.8, 1.5, -3.0, 'log'); W.rock(1.7, -1.1, .2); W.add([cyl((.35,0,-1.5),(.35,1.35,-1.5),.04,n=8)], GO, 'wood', res=.6); W.block(.35, -1.5, .07); W.sign('Trang trại', (.52, 1.18, -1.44), .86, .25, bg='#e0604e', edge='#c8875c')
for k in range(4): huongduong(-.9+.30*k, -2.55+.1*(k % 2), .80+.07*(k % 3))

# ═════ b · trang trại của Na
W.zone('b')
# bãi đáp tròn bên trái: cỏ cắt, vòng vôi trắng
LX, LZ = -3.5, -1.75; W.clear(-5.2, -1.9, -3.4, -.15); W.mesh([(LX+r_*math.cos(a), .017, LZ+r_*.78*math.sin(a)) for a in np.linspace(0, 2*math.pi, 41) for r_ in (1.42, 1.56)], [(2*k,2*k+1,2*k+3,2*k+2) for k in range(40)], KEM, 'trim', flip_to=(0,1,0), bake=False)
# chuồng đỏ mái gãy
BX, BZ, BW, BD = 1.95, -2.95, 1.72, 2.5; G = [(-BW,0),(-BW,1.42),(-1.32,2.28),(0,2.92),(1.32,2.28),(BW,1.42),(BW,0)]
for z, d in ((BZ, 1), (BZ-BD, -1)): W.mesh([(BX+a, b, z) for a, b in G], [tuple(range(7))], '#f4826e', 'architecture', 'clapboard', flip_to=(0,0,d))
for s in (-1, 1): W.mesh([(BX+s*BW,0,BZ),(BX+s*BW,0,BZ-BD),(BX+s*BW,1.42,BZ-BD),(BX+s*BW,1.42,BZ)], [(0,1,2,3)], '#f4826e', 'architecture', 'clapboard', flip_to=(s,0,0))
Q = [(-BW-.16,1.30),(-1.36,2.36),(0,3.03),(1.36,2.36),(BW+.16,1.30)]
for i in range(4): (a, b), (c, d) = Q[i], Q[i+1]; W.mesh([(BX+a,b,BZ+.28),(BX+c,d,BZ+.28),(BX+c,d,BZ-BD-.2),(BX+a,b,BZ-BD-.2)], [(0,1,2,3)], '#7ca4c4', 'roof', 'shingle', flip_to=((a+c)*.3,1,0)); W.mesh([(BX+a,b-.05,BZ+.28),(BX+c,d-.05,BZ+.28),(BX+c,d-.05,BZ),(BX+a,b-.05,BZ)], [(0,1,2,3)], '#f6e2c4', 'trim', flip_to=(0,-1,0), bake=False); W.add([cap((BX+a,b-.02,BZ+.28),(BX+c,d-.02,BZ+.28),.045)], KEM, 'trim', res=.4)
W.add([cap((BX,3.05,BZ+.3),(BX,3.05,BZ-BD-.2),.05)], '#4f7c9c', 'roof', res=.4)
for s in (-1, 1): W.box((BX+s*(BW-.05),.71,BZ+.02), (.11,1.42,.05), KEM, 'trim')
W.box((BX,1.46,BZ+.02), (2*BW-.02,.085,.05), KEM, 'trim'); W.box((BX,.06,BZ+.03), (2*BW,.12,.05), '#d8d4c8', 'stone')
for s in (-1, 1):      # hai cánh cửa lớn chữ X
    x = BX+s*.475; W.box((x,.68,BZ+.035), (.92,1.30,.05), '#ee705c', 'trim'); [W.box((x+q*.43,.68,BZ+.07), (.075,1.30,.03), KEM, 'trim') for q in (-1,1)]; [W.box((x,.68+q*.61,BZ+.07), (.92,.085,.03), KEM, 'trim') for q in (-1,1)]
    for q in (-1, 1): W.box((x,.68,BZ+.064), (1.36,.065,.022), KEM, 'trim', rot=(0,0,q*54.5))
    W.ball((BX+s*.06,.66,BZ+.10), .030, VANG, res=.3)
W.sign('Trang Trại Na', (BX, 1.66, BZ+.10), 1.62, .30, bg='#4a88a6', edge='#fff6e2')
W.add([cyl((BX,2.24,BZ),(BX,2.24,BZ+.03),.27,n=24)], '#8a5c54', 'trim', res=1); W.add(ring((BX,2.24,BZ+.035), .28,.045, axis='z', n=22), KEM, 'trim', res=.4); W.add([ell((BX+a,2.10+b,BZ+.06), .15,.10,.07) for a, b in ((-.11,0),(.10,.01),(0,.05))], lambda P, n: mix('#e8b44c', '#ffe69a', ss(nz3(P,16), -.3, .4)), res=.4)      # cửa gác đầy cỏ khô
W.block(BX, BZ-BD/2, BW+.1, BD/2+.08); W.clear(BX-BW-.1, BX+BW+.1, BZ-BD-.1, BZ+.15)
for s in (-1, 1): W.window(BX+s*1.33, .82, BZ+.01, .36, .44, frame=KEM); pt(W, BX+s*1.40, BZ+.34, .14, .22, LAM, fl=('#ffd85a','#fff0b0')[s > 0]); W.block(BX+s*1.40, BZ+.34, .17)
# chong chóng gió hình gà trên nóc
W.add([cap((BX,3.0,BZ+.05),(BX,3.46,BZ+.05),.014), cap((BX-.17,3.28,BZ+.05),(BX+.17,3.28,BZ+.05),.010)], '#5c6d86', res=.35); W.add([ell((BX,3.54,BZ+.05), .12,.075,.018), ell((BX+.10,3.64,BZ+.05), .045,.05,.016), ell((BX-.12,3.62,BZ+.05), .05,.085,.014,(0,0,24))], VANG, res=.4); W.add([ell((BX+.10,3.695,BZ+.05), .030,.022,.014)], SAN, res=.3)
# tháp ủ cỏ sọc kem lam, chóp ngọc
SX, SZ = 4.35, -4.3; W.add([cyl((SX,0,SZ),(SX,3.0,SZ),.72,n=24)], lambda P, n: mix('#f4ead6', '#b8d4de', ss(np.sin(P[:,1]*10.4), .55, .8)), 'architecture', res=1); W.add([ell((SX,3.0,SZ), .78,.52,.78)], lambda P, n: mix('#3f8a94', '#8cccc8', ss(n[:,1]*.7+n[:,2]*.4, -.2, .9)), 'roof', res=.7); W.block(SX, SZ, .76)
W.add([cap((SX+q,.1,SZ+.74),(SX+q,2.7,SZ+.74),.014) for q in (-.12,.12)]+[cap((SX-.12,.3+.3*k,SZ+.74),(SX+.12,.3+.3*k,SZ+.74),.011) for k in range(8)], '#8aa0b4', res=.25)
# vũng bùn trước cửa chuồng, rìa đất mềm
MX, MZ = 1.75, -1.30
def vung(rx, rz, y, col, prof): W.mesh([(MX,y,MZ)]+[(MX+rx*(1+.07*math.sin(3*a+1)+.05*math.sin(5*a))*math.cos(a), y, MZ+rz*(1+.07*math.sin(3*a+1)+.05*math.sin(5*a))*math.sin(a)) for a in np.linspace(0,2*math.pi,41)[:-1]], [(0,1+(k+1)%40,1+k) for k in range(40)], col, prof, flip_to=(0,1,0), bake=False, smooth_=True)
vung(1.74, .86, .012, '#b4906c', 'stone'); vung(1.58, .74, .020, lambda P, n: mix('#8a6248', '#a87c5c', ss(nz3(P,2.2), -.3, .5)), 'stone'); W.clear(MX-1.8, MX+1.8, MZ-.95, MZ+.95)
for a, b, q, w in ((-.72,.22,.34,.060),(.58,-.18,.42,.070),(.15,.38,.24,.040),(-.30,-.34,.28,.045),(1.02,.22,.20,.040)): W.add([ell((MX+a,.0215,MZ+b), q,.002,w,(0,6,0))], '#cfae90', 'trim', res=.5, bake=False)
for a in np.linspace(.2, 6.1, 15): W.add([ell((MX+1.72*math.cos(a),.008,MZ+.87*math.sin(a)), .15,.045,.09,(0,-math.degrees(a)+90,0))], lambda P, n: mix('#a07a5c', '#c8a680', ss(n[:,1], 0, .9)), 'stone', res=.3)
# giếng bơm và chậu rửa tay, xà phòng, khăn
deco.pump(W, 4.30, -1.45); W.add([cap((5.00,0,-1.55),(5.00,.62,-1.55),.028), cap((4.82,.60,-1.55),(5.18,.60,-1.55),.016)], GOD, res=.4); W.mesh([(4.85+.29*i/5, .605-.34*j/3, -1.525+.012*math.sin(i*2)) for j in range(4) for i in range(6)], [(j*6+i,(j+1)*6+i,(j+1)*6+i+1,j*6+i+1) for j in range(3) for i in range(5)], lambda P, n: mix('#fbb4b4', KEM, (np.sin(P[:,1]*60) > .5)*.8), 'trim', bake=False, smooth_=True, flip_to=(0,0,1)); W.block(5.0, -1.55, .2)
# ghế dài thấp để ủng, đống cỏ khô, thùng sữa, xe cút kít
W.box((-.98,.255,-2.05), (1.66,.05,.30), GO, 'wood'); [W.box((-.98+q*.72,.115,-2.05), (.07,.23,.26), GOD, 'wood') for q in (-1,1)]; W.block(-.98, -2.05, .84, .17); W.mark('gheung', -.98, .28, -2.05)
def cokho(x, y, z, yaw=0, s=1.0): W.add([box((0,.17*s,0), .33*s,.17*s,.21*s,.03)], lambda P, n: mix('#e0a840', '#ffe28c', ss(nz3(P*np.array([1,3,1]),15), -.4, .5)), at=(x,y,z), yaw=yaw, res=.6); W.add([box((q*.15*s,.17*s,0), .010,.175*s,.215*s,.004) for q in (-1,1)], '#e87a5c', at=(x,y,z), yaw=yaw, res=.3)
for x, y, z, yw in ((-.98,0,-3.15,4),(-.28,0,-3.3,-6),(-1.66,0,-3.35,10),(-.66,.34,-3.22,-4),(-1.32,.34,-3.26,8),(-.98,.68,-3.24,2)): cokho(x, y, z, yw)
W.block(-.97, -3.25, .98, .28)
for x, z, s in ((5.55,-2.35,1.0),(5.92,-2.15,.86)): W.add(lathe([(.13*s,0),(.15*s,.05*s),(.15*s,.34*s),(.08*s,.44*s),(.08*s,.50*s),(.105*s,.53*s),(.05*s,.56*s),(0,.56*s)], (x,0,z), n=18), lambda P, n: mix('#8ca8bc', '#e4eef4', ss(n[:,0]*-.4+n[:,2]*.7+n[:,1]*.3, -.2, .9)), res=.6); W.block(x, z, .16)
# bãi rào gỗ: bò, cừu, gà
W.fence(5.9, -3.1, 9.0, -3.1, 'rail', KEM); W.fence(9.0, -3.1, 9.3, -5.2, 'rail', KEM); deco.cow(W, 7.25, -3.95, 200, .95, '#8a6a74'); deco.cuu(W, 6.45, -3.75, .9, -20); deco.cuu(W, 8.35, -4.2, .95, 190)
deco.hen(W, -2.25, -2.75, 20, '#fff6ea', 1.05); deco.hen(W, -5.55, -2.1, -30, '#f0b070', 1.0); deco.hen(W, 3.95, -2.35, 200, '#fff6ea', .95); deco.hen(W, -5.9, -1.5, 160, '#fff6ea', .9); [W.ball((-5.25+.13*k, .045, -1.55+.10*(k % 2)), .045, '#ffe07a', res=.3) for k in range(4)]
# máy cày lam nhỏ, hàng hướng dương về phía ruộng
tx, tz = 7.6, -1.65; W.add([box((tx+.28,.44,tz), .36,.15,.17,.06), box((tx-.18,.36,tz), .26,.10,.20,.04)], lambda P, n: mix('#3f7ea4', '#7cbcdc', ss(n[:,1]*.7+n[:,2]*.4, -.3, .9)), res=.6); W.add([box((tx+.655,.44,tz), .012,.11,.12,.01)], KEM, res=.5); W.add([cap((tx+.42,.56,tz),(tx+.42,.86,tz),.026), cap((tx-.02,.55,tz),(tx-.10,.70,tz),.012)], '#5c6d86', res=.4); W.add(ring((tx-.12,.71,tz), .10,.014, n=14), '#5c6d86', res=.35); W.add([box((tx-.32,.52,tz), .13,.035,.15,.02), box((tx-.45,.62,tz), .03,.11,.15,.02)], SAN, res=.5)
for dx, r_ in ((-.26,.34),(.42,.20)):
    for q in (-1, 1): W.add([cyl((tx+dx,r_,tz+q*.20),(tx+dx,r_,tz+q*.32),r_,n=24)], '#56607a', res=1); W.add([cyl((tx+dx,r_,tz+q*.30),(tx+dx,r_,tz+q*.335),r_*.56,n=18)], VANG, res=1)
W.block(tx+.08, tz, .72, .40)
[huongduong(9.15+.34*k, -2.25+.12*(k % 2), .84+.08*(k % 3)) for k in range(0)]
for x, z, s, f in ((3.6,-6.2,.5,'#fff6e2'),(-5.9,-3.0,.44,'#ffd85a'),(-2.4,-4.6,.42,'#f29eb6'),(-6.9,-1.9,.0,None)): s and shr(W, x, z, s, fl=f)
for x, z, s, k in ((-5.5,-5.6,1.0,'pine'),(-3.9,-6.8,1.15,'pine'),(6.4,-7.0,1.15,'pine'),(8.6,-7.6,1.05,'pine'),(3.0,-8.3,1.2,'pine')): W.tree(x, z, s, k)
W.tree(5.9, -5.9, .9, 'birch'); W.fence(-5.4, -4.2, -2.3, -4.2, 'rail', KEM)
W.add([cyl((-5.05,0,-3.95),(-5.05,1.5,-3.95),.03,n=8),cyl((-2.75,0,-3.95),(-2.75,1.5,-3.95),.03,n=8)], GO, res=.5) if 0 else None

# ═════ c · ba hàng ruộng bậc thoai thoải: Nam sát lối đi, giữa cao .20, Bắc cao .42
W.zone('c'); HW = 3.35; BAC = ((0, -1.45, 0), (1, -3.05, .20), (2, -4.60, .42)); W.clear(-4.6, 4.5, -5.6, -.15)
W.mesh([(-HW-.3,.013,-.12),(HW+.3,.013,-.12),(HW+.3,.013,-2.22),(-HW-.3,.013,-2.22)], [(0,1,2,3)], lambda P, n: mix('#b8d078', '#d0e08c', ss(nz3(P,1.4), -.4, .5)), 'stone', flip_to=(0,1,0), bake=False)
for k, z, y in BAC[1:]:      # bậc: mặt cỏ, kè gỗ tròn phía trước và hai bên
    z1, z0 = z+.84, z-.72; W.mesh([(-HW,y,z1),(HW,y,z1),(HW,y,z0),(-HW,y,z0)], [(0,1,2,3)], lambda P, n: mix('#b0cc70', '#cce084', ss(nz3(P,1.4), -.4, .5)), 'stone', flip_to=(0,1,0), bake=False); h0 = BAC[k-1][2]
    for s in (-1, 1): W.mesh([(s*HW,0,z1),(s*HW,0,z0),(s*HW,y,z0),(s*HW,y,z1)], [(0,1,2,3)], '#b08c64', 'stone', flip_to=(s,0,0), bake=False)
    for j in range(2): W.add([cyl((-HW-.04,h0+(y-h0)*(j+.5)/2,z1+.02),(HW+.04,h0+(y-h0)*(j+.5)/2,z1+.02),(y-h0)/3.6,n=10)], lambda P, n: mix('#a87c58', '#e0b484', ss(n[:,1]*.5+n[:,2]*.6, -.3, .9)), 'wood', res=.7)
    W.deck(-HW, HW, z0, z1, y)
for s in (-1, 1): W.box((s*2.85,.05,-2.12), (.62,.10,.22), '#d8c8a4', 'stone'); W.box((s*2.85,.25,-3.68), (.62,.10,.22), '#d8c8a4', 'stone')      # đá bước lên bậc
def luong(z, y): W.add([ell((0,y-.02,z), 2.55,.155,.40)], lambda P, n: mix('#7a5f60', '#a8887c', ss(n[:,1]+nz3(P,7)*.5, .1, 1)), 'stone', res=.9); W.block(0, z-(.12 if y == 0 else 0), 2.5, .45 if y == 0 else .33)
for k, z, y in BAC: luong(z, y)
def la(x, y, z, a, L, w, up, col, t=.010): d = (math.cos(a), math.sin(a)); W.add([ell((x+d[0]*L*.5*math.cos(up),y+L*.5*math.sin(up),z+d[1]*L*.5*math.cos(up)), L*.55,t,w,(0,-math.degrees(a),math.degrees(up)))], col, 'foliage', res=.32, bake=False)
def capcai(x, y, z, s=1.0):
    W.add([ell((x,y+.155*s,z), .145*s,.135*s,.145*s)], lambda P, n: mix('#9cd070', '#e2f4ac', ss(n[:,1]+.35*np.sin(np.arctan2(P[:,2]-z,P[:,0]-x)*6), -.5, .9)), 'foliage', res=.42, bake=False)
    for k in range(5): la(x, y+.02, z, k*1.257+.3, .25*s, .11*s, .55, lambda P, n: mix('#5aa454', '#a8dc78', ss(P[:,1], y, y+.20*s)))
def caro(x, y, z, s=1.0):
    W.add([ell((x,y+.05*s,z), .058*s,.065*s,.058*s)], '#f58a34', res=.36, bake=False); W.add([cap((x,y+.09*s,z),(x+.13*s*math.cos(a),y+(.30+.05*(k%2))*s,z+.10*s*math.sin(a)),.012*s,.022*s) for k, a in enumerate(np.linspace(0,6.28,7)[:-1])]+[ell((x+.13*s*math.cos(a),y+(.32+.05*(k%2))*s,z+.10*s*math.sin(a)), .045*s,.065*s,.035*s) for k, a in enumerate(np.linspace(0,6.28,7)[:-1])], lambda P, n: mix('#4f9c48', '#a4dc64', ss(P[:,1], y+.08, y+.36*s)), 'foliage', res=.26, bake=False)
def cailon(x, y, z, s=1.0, c=('#7cb44c','#d4ec88')):      # rau lá to hàng Nam
    for k in range(6): la(x, y+.02, z, k*1.047+.2, (.30+.05*(k%2))*s, .095*s, .72 if k % 2 else .48, lambda P, n: mix(c[0], c[1], ss(P[:,1], y, y+.28*s)))
    W.add([cap((x,y,z),(x+.02,y+.22*s,z),.03*s,.018*s)], '#e4f4c0', res=.3, bake=False)
TRUOC = (-1.35, 0.0, 1.35)      # chỗ ba khóm rau bé chạm (đạo cụ), chừa trống
for x in (-2.2,-1.78,-.90,-.45,.45,.90,1.78,2.2): capcai(x, .42+.10, -4.60+.05*math.sin(x*5), 1.0); caro(x, .20+.10, -3.05+.05*math.sin(x*4), 1.05)
for x in (-2.25,-1.83,-.90,-.45,0,.45,.90,1.86,2.25): cailon(x, .10, -1.45+.04*math.sin(x*6), 1.0)
# cọc ghi tên hàng
for (k, z, y), t, c in zip(BAC, ('Nam','Giữa','Bắc'), (LAM,'#f29a4c',DO)): W.add([cyl(((-3.52 if k == 0 else -3.20),y,z+.1),((-3.52 if k == 0 else -3.20),y+.62,z+.1),.026,n=8)], GO, 'wood', res=.6); W.sign(t, ((-3.52 if k == 0 else -3.20), y+.60, z+.14), .54, .25, bg=c, edge='#fff6e2'); W.block((-3.52 if k == 0 else -3.20), z+.1, .06)
# bù nhìn
sx, sz = 3.05, -3.0; sy = .20; W.add([cap((sx,sy,sz),(sx,sy+1.32,sz),.028), cap((sx-.52,sy+.86,sz),(sx+.52,sy+.86,sz),.024)], GOD, res=.45); W.clay([([ell((0,.70,0), .19,.25,.13), cap((-.14,.86,0),(-.42,.86,0),.085,.065), cap((.14,.86,0),(.42,.86,0),.085,.065)], lambda P, n: mix('#5a94c4', '#a4d0ec', ((np.sin(P[:,0]*52) > .4)|(np.sin(P[:,1]*52) > .4))*.6)), ([ell((0,1.13,0), .155,.15,.14)], '#f6dca8'), ([ell((.0,.48,0), .17,.10,.12)], '#e8705c')], (sx,sy,sz), 0, voxel=.018, tris=900)
W.add([cyl((sx,sy+1.235,sz),(sx,sy+1.26,sz),.27,n=18), cyl((sx,sy+1.25,sz),(sx,sy+1.42,sz),.145,.10,n=16)], lambda P, n: mix('#e0b04c', '#ffe49a', ss(np.sin(np.hypot(P[:,0]-sx,P[:,2]-sz)*120), -.3, .6)), res=.7); W.add([ring((sx,sy+1.275,sz), .145,.016, n=16)], SAN, res=.35)
W.add([ell((sx+q*.055,sy+1.15,sz+.135), .016,.020,.008) for q in (-1,1)], '#3c3038', res=.3); W.add([ell((sx+q*.088,sy+1.105,sz+.125), .024,.015,.008) for q in (-1,1)], '#f6a08c', res=.3); W.add(tube([(sx+.05*t,sy+1.085-.018*(1-t*t),sz+.138) for t in np.linspace(-1,1,6)], .006), '#a04c40', res=.25); W.add([cap((sx+q*(.47+.03*k),sy+.86,sz),(sx+q*(.57+.01*k),sy+.80+.05*k,sz+.03*(k-1)),.010) for q in (-1,1) for k in range(3)], '#ffe08a', res=.25); W.block(sx, sz, .14)
# trước ruộng: sọt rau, xe cút kít, bình tưới, xẻng
wbasket(W, -3.95, -1.05, .21, .24, '#d8a868', fill='#f58a34', n=8); wbasket(W, -3.80, -1.60, .19, .20, '#c8965c', fill='#c4e88c', n=7); wx, wz = 3.95, -1.15
W.add([extr([(-.34,.22),(.26,.22),(.40,.46),(-.42,.46)], .40, (wx,0,wz))], lambda P, n: mix('#4a94a0', '#8cccc8', ss(n[:,1]+n[:,2]*.3, -.2, .9)), res=.6); W.add([cyl((wx+.42,.13,wz-.04),(wx+.42,.13,wz+.04),.13,n=18)], '#56607a', res=.8); W.add([cap((wx-.34,.24,wz+q*.17),(wx-.78,.40,wz+q*.19),.018) for q in (-1,1)]+[cap((wx-.28,.24,wz+q*.15),(wx-.32,.0,wz+q*.16),.018) for q in (-1,1)], GO, res=.4); W.add([ell((wx+a,.47,wz+b), .10,.09,.10) for a, b in ((-.24,.05),(-.02,-.06),(.20,.05))], '#f4a04c', res=.4); W.block(wx-.05, wz, .5, .24)
W.add([cyl((-4.5,0,-1.25),(-4.5,.24,-1.25),.115,.105,n=16), cap((-4.40,.10,-1.25),(-4.20,.27,-1.25),.020), cyl((-4.20,.265,-1.25),(-4.165,.30,-1.25),.022,.05,n=10)], '#f0826c', res=.6); W.add(tube([(-4.58-.12*math.sin(t),.14+.14*math.cos(t)*-1+.02,-1.25) for t in np.linspace(0,math.pi,8)], .014), '#f0826c', res=.3)
# sau ruộng: đồng lúa vàng, cối xay gió (cánh là đạo cụ), cây
deco.wheat(W, -4.4, 3.2, -7.3, -5.75, rows=5, step=.24, h=.62); deco.millbody(W, 5.0, -8.4, 1.12, '#fff2dc', '#4f94a4', y=H_(5.0, -8.4)-.1); W.mark('truccoi', 5.0, H_(5.0, -8.4)-.1+2.8*1.12, -8.4+1.02*1.12)
W.fence(-6.4, -2.4, -4.5, -2.6, 'rail', KEM); W.fence(4.5, -2.7, 7.4, -2.5, 'rail', KEM); [huongduong(4.75+.36*k, -2.35+.10*(k % 2), .86+.08*(k % 3), 0) for k in range(5)]; [huongduong(-6.1+.36*k, -2.10+.10*(k % 2), .82+.08*((k+1) % 3), 0) for k in range(4)]
for x, z, s, k in ((-5.9,-5.2,1.05,'pine'),(-7.2,-7.0,1.2,'pine'),(7.9,-5.8,1.1,'pine'),(9.8,-4.4,1.0,'pine'),(-2.0,-9.6,1.2,'pine'),(1.3,-10.2,1.25,'pine')): W.tree(x, z, s, k)
W.tree(-4.6, -8.8, 1.15); W.tree(8.8, -8.6, 1.2); W.tree(6.9, -4.2, .85, 'birch'); shr(W, 6.6, -1.7, .42, fl='#f29eb6'); shr(W, 8.0, -2.9, .5, fl='#fff6e2'); shr(W, -4.9, -3.9, .44, fl='#ffd85a'); deco.cuu(W, 7.6, -3.7, .9, 20); W.rock(5.9, -.8, .17)

# hai bìa xa, dải rừng thông phía sau (chừa thung lũng), núi tuyết
W.zone('all', 0)
for k, x in enumerate(np.arange(-45, 46, 3.6)):
    if -21 < x < 4.5: continue
    W.tree(float(x)+W.rs.uniform(-1,1), -18-(k % 3)*3, 1.15+W.rs.uniform(0,.4), 'pine' if k % 3 else 'round')
for k, x in enumerate(np.arange(-44, 46, 6.2)): W.tree(float(x)+W.rs.uniform(-1.6,1.6), -35-(k % 2)*4, 1.3+W.rs.uniform(0,.3), 'pine' if k % 2 else 'round')
W.mountains('alps')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
