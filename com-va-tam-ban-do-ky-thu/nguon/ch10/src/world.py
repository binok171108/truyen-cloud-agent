# Chương 10 · Bác Cú và bức vẽ cuối cùng.  a: Bến Kỳ Quan, cầu đá ven biển, cổng hội, tháp bia, lều sọc, đảo có kim tự tháp xa (x -14) · b: sân lát khảm, bệ xếp kim tự tháp, hàng cột hoa sen treo cờ, mèo đá, lều vẽ của Bác Cú có giá vẽ (x 0) · c: phòng gác của Cốm ban đêm (x 14)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, '/home/user/book/ch01/src')
from worldlib import *
from worldlib import _sbox
from lite import *
from nha_com import phong_com
W = World('/home/user/book/ch10', zones=dict(a=-14, b=0, c=14), theme='desert', seed=1010, path='sand', theme_over=dict(density=.30, grass=['#dce884', '#a8cc60', '#7cae58', '#56904e'], flowers=dict(butter=1.1, pink=1.2, daisy=.8, blue=.5)))
track(W); small(W, 1.0)
_k0 = W._keep; NOSH = [False]; DAY = [False]
TIET = dict(a=.62, b=.62, c=.50, all=.58)
def giam(ob, prof):      # món nặn dày lưới mà đứng nhỏ trong khung: rút bớt tam giác, giữ dáng và màu
    me = ob.data; t = sum(len(q.vertices)-2 for q in me.polygons)
    if prof not in ('prop', 'roof', 'wood', 'foliage') or t < 90 or DAY[0]: return
    bpy.ops.object.select_all(action='DESELECT'); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = TIET.get(W.zn, .66); m.use_collapse_triangulate = True; dg = bpy.context.evaluated_depsgraph_get(); n = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); ob.modifiers.clear(); ob.data = n
def _keep(ob, prof, tex, bake=True, zone=None):
    if not tex: giam(ob, prof)
    return _k0(ob, 'roofo' if NOSH[0] and prof in ('architecture', 'trim', 'roof', 'wood', 'prop') else prof, tex, bake, zone)
W._keep = _keep
KEM, GO, GOD, LAM, NGOC, SAN, VANG, HONG = '#fffaf0', '#e2b886', '#a8785c', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6'
CAT, CATS, XANH = '#e6c48c', '#fceac0', '#3f92b0'
DACAT = lambda P, n: mix(mix('#d4ac78', CAT, ss(n[:,1]*.5+n[:,2]*.5+nz3(P, 3)*.4, -.6, .5)), CATS, ss(n[:,1]*.4+n[:,2]*.6+nz3(P, 1.3)*.3, .1, 1))
def chau(x, z, r=.17, h=.28, col=LAM, fl=None, plant='#8cc25c', y=None): pt(W, x, z, r, h, col, fl=fl, plant=plant, y=y)
def khoi4(x, y, z, w0, d0, w1, d1, h, col, prof='prop', **k):      # khối đá thon dần lên
    V_ = [(x+a*w0/2, y, z+b*d0/2) for a, b in ((-1,1),(1,1),(1,-1),(-1,-1))]+[(x+a*w1/2, y+h, z+b*d1/2) for a, b in ((-1,1),(1,1),(1,-1),(-1,-1))]
    return W.mesh(V_, [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)], col, prof, **k)
def bia(x, z, h=2.9, c='#f2b8a4', y=0):      # tháp bia nhọn đầu vàng, có dải màu và hình khắc
    W.box((x,y+.10,z), (.80,.20,.80), CATS, 'stone'); khoi4(x, y+.20, z, .50, .50, .32, .32, h-.5, lambda P, n: mix(mix(c, '#fff0dc', ss(P[:,1], .2, h)), c, ss(-n[:,2], .2, .8)*.4)); khoi4(x, y+h-.30, z, .33, .33, .01, .01, .30, '#ffc84a')
    for k, (q, c2) in enumerate(((.55, XANH), (1.15, '#ffc84a'), (1.75, '#e8705c'))):
        if q < h-.7: t = q/(h-.5); hw = .25-.09*t; zz = z+.25-.09*t+.012; W.add(extr(star(.085,.038) if k == 1 else circle(.070, 16), .016, (x, y+.2+q, zz)) if k != 2 else tube([(x+u, y+.2+q+.025*math.sin(u*40), zz) for u in np.linspace(-.11,.11,9)], .015), c2, res=.5)
    W.block(x, z, .42, .42); W.clear(x-.5,x+.5,z-.5,z+.5)
def coc(x, z, h=3.1, c=XANH, y=0):      # cột cờ hội sọc có quả cầu vàng
    W.add(cyl((x,y,z),(x,y+h,z),.045,.035,n=10), lambda P, n: np.where((np.sin(P[:,1]*9+np.arctan2(P[:,2]-z,P[:,0]-x)) > 0)[:,None], hexrgb(KEM), hexrgb(c)), 'prop', res=1.6); W.ball((x,y+h+.05,z), .075, VANG, res=.5); W.add(cyl((x,y,z),(x,y+.10,z),.16,.13,n=14), CATS, res=1); W.block(x, z, .13)
def phuon(x, y1, z, w, L, c, c2=KEM, hinh=None, n=5, m=7, mui=True):      # cờ dài rủ, đuôi nhọn, sóng nhẹ
    V_ = [(x+(i/(n-1)-.5)*w, y1-L*j/(m-1)-(.10*w/.5*(1-abs(i/(n-1)*2-1)) if mui and j == m-1 else 0), z+.018*math.sin(i*1.7+j*1.1+x)) for j in range(m) for i in range(n)]
    W.mesh(V_, [(j*n+i,(j+1)*n+i,(j+1)*n+i+1,j*n+i+1) for j in range(m-1) for i in range(n-1)], lambda P, q: mix(c, c2, np.maximum(ss(P[:,1], y1-L*.17, y1-L*.165), ss(-P[:,1], -(y1-L*.86), -(y1-L*.865)))*.9), 'propClean', bake=False, smooth_=True, flip_to=(0,0,1))
    if hinh: W.add(extr(hinh, .012, (x, y1-L*.50, z+.030)), c2, 'trim', res=.5)
def long2d(s=1.0): return [(x*s, y*s) for x, y in ((0,-.16),(.030,-.07),(.050,.02),(.040,.10),(0,.17),(-.040,.10),(-.050,.02),(-.030,-.07))]
def denl(x, y, z, r=.11, c='#f0705c'):      # đèn lồng
    W.add(lathe(curve([(r*.5,0),(r*.92,r*.45),(r,r*1.15),(r*.92,r*1.85),(r*.5,r*2.3)], 3), (x,y-r*1.15,z), n=14), c, 'prop', res=.9, bake=False); W.add([cyl((x,y+r*1.1,z),(x,y+r*1.3,z),r*.55,n=10), cyl((x,y-r*1.3,z),(x,y-r*1.1,z),r*.55,n=10)], VANG, res=.8); W.add(ell((x,y,z), r*1.01, r*1.12, r*1.01), '#ffd890', 'glow', res=.5)
def khoaday(p0, p1, n, sag, cs, r=.10):      # dây đèn lồng
    L = [(p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*4*t*(1-t), p0[2]+(p1[2]-p0[2])*t) for t in np.linspace(0,1,n+2)]; W.add(tube(L, .008), '#b98a62', res=.3)
    for k, q in enumerate(L[1:-1]): denl(q[0], q[1]-r*1.35, q[2], r, cs[k % len(cs)])
def dia(x, z, r, y, col, n=40, sx=1.0, prof='stone'): W.mesh([(x+r*sx*math.cos(a), y, z+r*math.sin(a)) for a in np.linspace(0,2*math.pi,n+1)[:-1]], [tuple(range(n))], col, prof, flip_to=(0,1,0), bake=False)
def vanh(x, z, r0, r1, y, cs, n=40, sx=1.0):
    V_, F_ = [], []
    for k in range(n): a0, a1 = 2*math.pi*k/n, 2*math.pi*(k+1)/n; o = len(V_); V_ += [(x+r*sx*math.cos(a), y, z+r*math.sin(a)) for r, a in ((r0,a0),(r1,a0),(r1,a1),(r0,a1))]; F_.append((o,o+1,o+2,o+3))
    C_ = np.array([hexrgb(cs[k % len(cs)]) for k in range(n) for _ in range(4)]); W.mesh(V_, F_, lambda P, q: C_ if len(P) == len(C_) else np.tile(hexrgb(cs[0]), (len(P),1)), 'stone', flip_to=(0,1,0), bake=False)

# ═════ biển sau bến, đảo xa có kim tự tháp, tháp tròn, nhà vòm
W.zone('all', 0); W.water(-70, -7.4, -46, -3.9, y=-.16, shore=.7)
W.zone('a')
def xa(x, z, w, h, c0, c1, y=-.1): khoi4(x, y, z, w, w, .02, .02, h, lambda P, n: mix(mix(c0, c1, ss(n[:,0]*-.6+n[:,2]*.6, -.3, .9)), c1, ss(P[:,1], 0, h)*.3), 'distant', bake=False)
W.add([ell((1.5,-.45,-25), 15,.95,3.4), ell((-16,-.5,-27), 7,.9,3)], lambda P, n: mix('#f4dca4', '#a8cc78', ss(n[:,1]+nz3(P,.5)*.6, .5, 1.0)), 'distant', res=.9, bake=False)
xa(-2.2, -26, 7.6, 5.6, '#eec890', '#fdecc4'); xa(3.8, -27, 5.6, 4.1, '#f0c49a', '#fbe4c0'); xa(7.4, -25.5, 3.6, 2.6, '#eec890', '#fdecc4')
W.add([cyl((-9.6,.0,-25),(-9.6,3.4,-25),.85,.62,n=18), ell((-9.6,3.5,-25), .95,.9,.95), cap((-9.6,4.2,-25),(-9.6,5.0,-25),.12,.02), cyl((-11.8,0,-25.4),(-11.8,1.9,-25.4),1.1,1.0,n=18), ell((-11.8,2.0,-25.4), 1.2,1.0,1.2)], lambda P, n: np.where((P[:,1] > 3.1)[:,None] | ((P[:,1] > 1.85)[:,None] & (P[:,0] < -24.5)[:,None]), hexrgb('#7cb4d0'), hexrgb('#fff0dc')), 'distant', res=.7, bake=False)
for x, z, s in ((12.5,-25,1.5),(10.4,-24.4,1.2),(-5.9,-24.2,1.3),(-7.2,-24.6,1.0),(-14.6,-25,1.3)): W.add([cap((x,-.1,z),(x+.25*s,1.9*s,z),.10*s,.07*s)]+[ell((x+.25*s+.55*s*math.cos(a),1.95*s+.16*s*math.sin(a*2+1)-.05,z+.2*math.sin(a)), .52*s,.10*s,.2*s,(0,0,-math.degrees(math.cos(a))*.45)) for a in (0,1.1,2.1,3.14)], lambda P, n, z=z: mix('#6cae7c','#b4d88c', ss(n[:,1], -.3, .9)), 'distant', res=.42, bake=False)
sailship(W, 6.2, -12.5, -.30, .72, hull='#c87c5c', yaw=24); fishboat(W, -7.9, -10.5, -.28, 1.7, hull='#5aa4b8', yaw=-18)

# ═════ a · Bến Kỳ Quan
W.paving(-6.6, 6.4, -3.15, -.16, 'paving', '#fbe8c4', y=.02)
W.box((0,-.17,-3.22), (13.2,.50,.22), '#f0d4a0', 'stone'); W.box((0,.065,-3.20), (13.2,.07,.26), CATS, 'stone'); dots(W, [(x,-.10,-3.105) for x in ()], .05, XANH) if 0 else None
for x in (-6.1, -3.3, .7, 2.9, 5.2): W.add([cyl((x,.09,-3.2),(x,.34,-3.2),.085,.075,n=12), cyl((x,.34,-3.2),(x,.40,-3.2),.12,.11,n=12)], '#3c80a6', res=1); W.block(x, -3.2, .14)
for a, b in ((.7,2.9),(2.9,5.2)): W.add(tube([(a+(b-a)*t, .30-.17*4*t*(1-t), -3.16) for t in np.linspace(0,1,9)], .020), '#e8c48c', res=.42)
W.block(0, -3.45, 6.8, .24)
# cổng hội: hai tháp đá thon, thanh ngang cong, mặt trời vàng, biển tên
GX, GZ = -2.35, -2.62
for s in (-1, 1):
    x = GX+s*1.28; W.box((x,.10,GZ), (.92,.20,.72), CATS, 'stone'); khoi4(x, .20, GZ, .74, .56, .54, .42, 2.05, DACAT, 'prop'); W.box((x,2.30,GZ), (.66,.11,.54), XANH, 'prop'); W.box((x,2.41,GZ), (.76,.11,.62), CATS, 'prop')
    for k, c in enumerate(('#e8705c','#ffc84a',XANH)): hw = .74-.20*(.22+.14*k)/2.05; W.box((x,.42+.14*k,GZ+.285-.010*k), (hw-.02,.085,.014), c, 'trim')
    phuon(x, 2.10, GZ+.262, .34, 1.02, '#ee7f68' if s < 0 else '#4f9fb8', hinh=long2d(1.15)); W.block(x, GZ, .46, .36)
W.add(tube([(GX+1.5*u, 2.56+.30*(1-u*u), GZ) for u in np.linspace(-1,1,13)], .085), '#f2b84c', res=.5); W.sign('Bến Kỳ Quan', (GX, 2.58, GZ+.12), 1.72, .40, bg='#3f92b0', edge='#f2c45c')
W.add([cyl((GX,3.08,GZ-.03),(GX,3.08,GZ+.05),.22,n=24)], '#ffd45c', res=1); W.add([cap((GX+.27*math.cos(a),3.08+.27*math.sin(a),GZ),(GX+.37*math.cos(a),3.08+.37*math.sin(a),GZ),.030,.012) for a in np.linspace(0,2*math.pi,13)[:-1]], '#f6a84c', res=.4); W.mark('matroi', GX, 3.08, GZ)
W.clear(GX-1.8, GX+1.8, GZ-.5, GZ+.5)
# dây cờ, đèn lồng, cột cờ: hội treo đầy
coc(-6.05, -2.2, 3.25, '#e8705c'); coc(.62, -2.95, 3.35, XANH); coc(6.0, -2.35, 3.25, '#e8705c')
BAYC = ('#f27a6a','#ffd85a','#7ab4ec','#82c086','#f29eb6')
W.bunting((-6.05,3.15,-2.2), (GX-1.28,2.50,GZ), 9, .30, BAYC); W.bunting((GX+1.28,2.50,GZ), (.62,3.28,-2.95), 7, .22, BAYC); W.bunting((.62,3.28,-2.95), (6.0,3.15,-2.35), 17, .55, BAYC); khoaday((.62,2.72,-2.93), (6.0,2.62,-2.33), 7, .42, ('#f0826c','#ffc84a','#5fa8c8'), .105)
# hai tháp bia, lều sọc bán đèn và mô hình nhỏ
bia(1.75, -2.62, 2.75, '#f0b49c'); bia(3.30, -2.62, 2.35, '#a8d4d0')
LX, LZ = 5.0, -1.72
for k in range(12):
    a0, a1 = math.pi*2*k/12, math.pi*2*(k+1)/12; R0 = 1.02; q = lambda r, a, y: (LX+r*math.cos(a), y, LZ-.18+r*.74*math.sin(a)); W.mesh([q(.03,a0,2.62),q(.03,a1,2.62),q(R0*.55,a1,2.04),q(R0*.55,a0,2.04),q(R0,a1,1.72),q(R0,a0,1.72),q(R0*1.01,a1,1.56),q(R0*1.01,(a0+a1)/2,1.49),q(R0*1.01,a0,1.56)], [(0,1,2,3),(3,2,4,5),(5,4,6,7,8)], ('#f0826c',KEM)[k % 2], 'roof', bake=False, flip_to=(math.cos((a0+a1)/2), .6, math.sin((a0+a1)/2)))
W.ball((LX,2.67,LZ-.18), .07, VANG, res=.5); [W.add(cyl((LX+a*.80,.02,LZ-.18+b*.50),(LX+a*.80,1.74,LZ-.18+b*.50),.030,n=8), KEM, res=1) for a in (-1,1) for b in (-1,1)]
W.box((LX,.30,LZ+.18), (1.70,.56,.50), '#5aa4b8', 'prop'); W.box((LX,.60,LZ+.18), (1.82,.05,.60), '#f0cc98', 'wood'); [W.box((LX-.68+.34*k,.30,LZ+.44), (.26,.40,.014), ('#8cc8cc','#a4d4d0')[k % 2], 'trim') for k in range(5)]; W.block(LX, LZ+.1, .95, .48); W.clear(LX-1,LX+1,LZ-.7,LZ+.5)
W.mesh([(LX+.78*s, y, LZ-.66) for y in (.30,1.66) for s in (-1,1)], [(0,1,3,2)], '#ffe6c0', 'propClean', bake=False, flip_to=(0,0,1))
khoi4(LX-.52, .625, LZ+.16, .30,.30,.01,.01,.24, '#f0c878'); W.add([cyl((LX-.12,.625,LZ+.14),(LX-.12,.80,LZ+.14),.075,.065,n=12), ell((LX-.12,.80,LZ+.14), .082,.070,.082)], lambda P, n: np.where((P[:,1] > .80)[:,None], hexrgb('#6cb4d0'), hexrgb(KEM)), res=.6); khoi4(LX+.20, .625, LZ+.16, .10,.10,.05,.05,.28, '#f0a890'); W.add([ball((LX+.55,.72,LZ+.12), .10)], lambda P, n: mix('#5fb0d4','#a8d87c',ss(nz3(P,9,3),0,.25)), res=.6); [denl(LX-.55+.37*k, 1.38, LZ-.40, .085, ('#f0826c','#ffc84a','#5fa8c8','#8cc27c')[k]) for k in range(4)]
# quanh bến: cọ, chậu hoa, thùng, lưới, phao, chim biển, ghế đá
palm(W, -6.9, -1.9, 1.15); palm(W, 7.15, -2.5, 1.25); palm(W, -7.5, .2-1.9, .9)
chau(-5.25, -1.15, .21, .30, '#e8705c', fl='#ffd85a'); chau(-.55, -2.80, .18, .28, '#f2b84c', fl='#f7b4c4'); chau(3.95, -1.35+.0, .17, .26, '#e8705c', fl='#fff0b0') if 0 else None; chau(6.35, -1.25, .22, .32, LAM, fl='#ffd85a')
W.crate(-5.75, -1.85, .40); W.crate(-5.35, -1.98, .34); W.crate(-5.60, -1.92, .30, y=.42); lifering(W, -5.40, .62, -1.78, .17); wbasket(W, -4.75, -1.95, .17, .19, '#d8a868', fill='#f29a4c', n=7); W.barrel(3.95, -2.30, .21, .46, '#4a88a6')
W.bench(-4.0, -2.15+.0, .01) if 0 else None
for x, y, z, yaw in ((.72,.42,-3.2,30), (5.2,.42,-3.2,-40)): W.clay([([ell((0,.085,0), .050,.046,.088,(-14,0,0)), ell((0,.150,.066), .034,.033,.036)], KEM), ([ell((s*.040,.092,-.022), .014,.034,.080,(-10,0,0)) for s in (-1,1)], '#a8b8cc'), ([cap((0,.146,.096),(0,.140,.128), .010,.003), cap((-.016,0,.01),(-.016,.05,.0),.006), cap((.016,0,.01),(.016,.05,.0),.006)], '#f2a03c')], (x,y,z), yaw, voxel=.010, tris=420)
# nền mô hình cũ: bệ gỗ thấp
BX_, BZ_ = 1.55, -1.72; W.box((BX_,.075,BZ_), (1.9,.11,.74), '#d8a874', 'wood'); [W.box((BX_-.78+.39*k,.075,BZ_+.375), (.30,.07,.016), ('#3f92b0','#f2c45c')[k % 2], 'trim') for k in range(5)]; W.block(BX_, BZ_, .97, .40)

# ═════ lối nối a–b: hai hàng cọ, luống hoa, bia nhỏ, biển chỉ đường
W.zone('all', -7.1)
W.paving(-.9, 1.0, -1.7, -.2, 'paving', '#fbe8c4', y=.02); palm(W, -.2, -3.3, 1.2); palm(W, 1.9, -2.3, 1.0); W.lamp(.05, -1.1, 1.9, '#4f8aa0'); shr(W, -1.0, -1.7, .42, fl='#f7b4c4'); shr(W, 1.15, -1.35, .40, fl='#ffe08a'); W.sign('Sân Kim Tự Tháp', (.95, .98, -1.95), 1.35, .32, bg='#e8705c', edge='#f2c45c', post=True); chau(-.55, -.80, .17, .26, '#f2b84c', fl='#fffaf0')

# ═════ b · sân xếp kim tự tháp
W.zone('b'); PX, PZ = -.70, -2.05
W.paving(-5.9, 5.9, -3.3, -.14, 'paving', '#fdebc8', y=.02)
vanh(PX, -1.55, 1.98, 2.12, .034, ('#3f92b0',), 44, 1.35); vanh(PX, -1.55, 2.12, 2.36, .032, ('#f4b8a0','#fff0d0','#8cc8cc','#fff0d0'), 44, 1.35); vanh(PX, -1.55, 2.36, 2.46, .034, ('#f2c45c',), 44, 1.35)
# bệ hai bậc; mặt bệ .24
W.box((PX,.06,-1.84), (4.30,.12,2.06), '#f0d09c', 'stone'); W.box((PX,.18,-1.92), (3.84,.12,1.78), CATS, 'stone'); W.box((PX,.18,-1.025), (3.80,.075,.016), XANH, 'trim'); dots(W, [(PX+x,.18,-1.012) for x in np.arange(-1.74,1.75,.29)], .028, '#ffd45c'); W.box((PX,.06,-.805), (4.26,.06,.014), '#ee9478', 'trim')
W.deck(PX-2.15, PX+2.15, -2.87, -.81, .12); W.deck(PX-1.92, PX+1.92, -2.81, -1.03, .24); W.mark('be', PX, .24, PZ); W.clear(PX-2.3,PX+2.3,-3,-.7)
BXo = PX+1.62; W.box((BXo,.37,-2.10), (.56,.26,.56), '#d89a64', 'wood'); W.box((BXo,.63,-2.20), (.50,.26,.36), '#e8b47c', 'wood'); [W.box((BXo,y,z), (w,.05,.012), XANH, 'trim') for y, z, w in ((.37,-1.815,.50),(.63,-2.015,.44))]; W.deck(BXo-.28, BXo+.28, -2.02, -1.82, .50); W.deck(BXo-.25, BXo+.25, -2.38, -2.02, .76)
# hàng cột hoa sen sau bệ, xà ngang, cờ dài, giàn hoa
CZ = -3.72; CXs = [-5.35,-3.65,-1.95,-.25,1.45]
for i, x in enumerate(CXs):
    W.box((x,.10,CZ), (.62,.20,.62), CATS, 'stone'); W.add(lathe(curve([(.215,.20),(.20,.5),(.185,1.3),(.165,1.98)], 3), (x,0,CZ), n=16), lambda P, n: mix(mix(CAT, '#fff2d4', ss(n[:,2]*.7+n[:,0]*.3, -.5, .8)), '#e0b880', ss(np.cos(np.arctan2(P[:,2]-CZ, P[:,0]-x)*8), .5, .95)*.5), res=1)
    for yy, c in ((.34,'#e8705c'),(.43,VANG),(1.80,XANH),(1.89,VANG)): W.add(cyl((x,yy,CZ),(x,yy+.07,CZ), .215-.018*yy, n=16), c, res=1)
    W.add(lathe(curve([(.16,1.96),(.20,2.10),(.30,2.28),(.33,2.34),(.0,2.34)], 3), (x,0,CZ), n=16), lambda P, n: mix('#4fa08c', '#f2d48c', ss(np.cos(np.arctan2(P[:,2]-CZ, P[:,0]-x)*8), -.1, .5)*ss(P[:,1], 2.0, 2.3)), res=1); W.block(x, CZ, .32)
W.box((-1.95,2.43,CZ), (7.5,.18,.46), CATS, 'prop'); W.box((-1.95,2.57,CZ), (7.7,.12,.56), '#e8b070', 'prop'); W.box((-1.95,2.43,CZ+.236), (7.48,.09,.014), XANH, 'trim'); dots(W, [(x,2.43,CZ+.248) for x in np.arange(-5.5,1.7,.37)], .034, '#ffd45c')
for k, x in enumerate((-4.5,-2.8,-1.1,.6)): phuon(x, 2.32, CZ+.10, .62, 1.50, ('#ee7f68','#4f9fb8','#f2b84c','#6cb07c')[k], hinh=(star(.13,.058), long2d(1.3), circle(.10,18), star(.13,.058))[k], n=6, m=8)
climb(W, line((-5.6,2.62,CZ+.1), (-4.2,2.66,CZ+.1), 6), .13, '#f07aa8', n=3); climb(W, line((.1,2.66,CZ+.1), (1.75,2.62,CZ+.1), 6), .13, '#ffd85a', n=3)
# mèo đá ngồi trên bệ, cổ đeo vòng xanh vàng
MX_, MZ_ = -4.75, -2.25; W.box((MX_,.17,MZ_), (1.0,.34,1.0), CATS, 'stone'); W.box((MX_,.17,MZ_+.506), (.96,.12,.016), XANH, 'trim'); M_ = lambda P, n: mix('#e0a860', '#fde4a8', ss(n[:,1]*.5+n[:,2]*.5-n[:,0]*.2, -.5, .9))
DAY[0] = True; W.clay([([ell((0,.38,-.06), .24,.40,.27), ell((0,.24,-.10), .30,.26,.30), cap((-.10,.55,.14),(-.11,.05,.22),.068,.060), cap((.10,.55,.14),(.11,.05,.22),.068,.060), ell((-.11,.045,.27), .070,.045,.095), ell((.11,.045,.27), .070,.045,.095), ell((0,.90,.05), .20,.180,.175), cap((-.12,1.00,.03),(-.15,1.20,.01),.070,.018), cap((.12,1.00,.03),(.15,1.20,.01),.070,.018), ell((0,.85,.205), .070,.050,.050)]+tube([(.24,.06,-.14),(.36,.05,.02),(.34,.055,.20),(.24,.06,.28)], .042), M_), ([ell((0,.655,.03), .175,.050,.165)], XANH), ([ell((0,.600,.03), .190,.034,.185), ell((0,.56,.215), .040,.050,.024)], '#ffd45c'), ([ell((s*.078,.925,.200), .030,.036,.020) for s in (-1,1)], '#4c6480'), ([ell((0,.872,.252), .018,.012,.010)], '#e8705c')], (MX_,.34,MZ_), 24, voxel=.020, tris=1500); DAY[0] = False; W.block(MX_, MZ_, .55, .55); W.clear(MX_-.6,MX_+.6,MZ_-.6,MZ_+.6)
# lều vẽ của Bác Cú: mái vải ngọc kem, thảm, giá vẽ, bàn màu, kệ cuộn giấy, kính viễn vọng
SX, SZ = 4.15, -2.05
[W.add(cyl((SX+a*1.50,.02,SZ+b),(SX+a*1.50,h,SZ+b),.036,n=10), '#c8875c', 'wood', res=1) or W.block(SX+a*1.50, SZ+b, .07) for a in (-1,1) for b, h in ((.95,2.05),(-1.0,2.42))]
for k in range(10):
    x0, x1 = SX-1.68+3.36*k/10, SX-1.68+3.36*(k+1)/10; c = ('#58a8a4',KEM)[k % 2]; L = [(2.44,-1.12),(2.34,-.55),(2.24,.0),(2.13,.55),(2.03,1.08)]; V_ = [(x, y-.03*math.sin(math.pi*i/4), SZ+z) for i, (y, z) in enumerate(L) for x in (x0,x1)]; V_ += [(x0,1.84,SZ+1.10),((x0+x1)/2,1.76,SZ+1.11),(x1,1.84,SZ+1.10)]; W.mesh(V_, [(2*i,2*i+1,2*i+3,2*i+2) for i in range(4)]+[(8,9,12,11,10)], c, 'roof', bake=False, flip_to=(0,.8,.6)); W.mesh([(a, b-.012, d) for a, b, d in V_[:10]], [(2*i,2*i+1,2*i+3,2*i+2) for i in range(4)], mix(c, '#ffe8c0', np.array([.25]))[0] if 0 else ('#a8d4cc','#fff0d8')[k % 2], 'propClean', bake=False, flip_to=(0,-.8,-.3))
W.mesh([(SX+1.48*s, y, SZ-1.02) for y in (.04,2.40) for s in (-1,1)], [(0,1,3,2)], lambda P, n: mix('#f8dcb0', '#fff0d4', ss(P[:,1], .2, 1.8)), 'propClean', 'fabric', flip_to=(0,0,1), bake=False); W.box((SX,.06,SZ-1.02), (2.98,.07,.05), '#c8875c', 'wood'); W.block(SX, SZ-1.04, 1.5, .07)
W.rug(SX-.15, SZ+.10, 2.5, 1.35, '#ee8c74', '#fff2dc', '#4f9fb8')
# giá vẽ: hai chân trước, chân sau, gờ đỡ ở y .56
EX, EZ = 3.45, -2.02; W.add([cap((EX+s*.60,.03,EZ+.22),(EX+s*.14,1.92,EZ-.16),.030) for s in (-1,1)]+[cap((EX,.03,EZ-.62),(EX,1.86,EZ-.17),.026)], '#c8875c', 'wood', res=.5); W.box((EX,.545,EZ+.155), (1.34,.045,.13), '#e2b070', 'wood'); W.box((EX,1.62,EZ-.10), (.60,.06,.04), '#e2b070', 'wood'); W.mark('giave', EX, .57, EZ+.16); W.block(EX, EZ-.12, .68, .36)
W.table(5.02, -2.50, .96, .52, .58, col='#f0cc98', leg='#c8875c'); t_ = .58+.02
for k, (x, z, c) in enumerate(((4.72,-2.42,'#e8604c'),(4.88,-2.56,'#ffc84a'),(5.03,-2.40,'#56a8d8'),(5.18,-2.55,'#7cb884'),(5.32,-2.40,'#a98ad6'))): W.add([cyl((x,t_,z),(x,t_+.11,z),.050,.055,n=12)], KEM, res=1); W.add([cyl((x,t_+.10,z),(x,t_+.118,z),.046,n=12)], c, res=1); W.box((x,t_+.055,z+.050), (.05,.05,.012), c, 'trim')
W.add([cap((5.36+a*.02,t_+.05,-2.62),(5.36+a*.07,t_+.32,-2.64),.009) for a in (-1,0,1)], '#c8875c', res=.4); W.add([cyl((5.36,t_,-2.62),(5.36,t_+.13,-2.62),.05,n=12)], '#4a88a6', res=1)
for k in range(7): x = 3.0+.13*(k % 4)+(.065 if k > 3 else 0); y = .10+.115*(k > 3); W.add([cyl((x,y,-3.00),(x,y,-2.62),.058,n=10)], '#fff0d0', res=1); W.add([cyl((x,y,-2.625),(x,y,-2.615),.040,n=10), cyl((x,y,-2.84),(x,y,-2.79),.061,n=10)], ('#e8705c','#4f9fb8')[k % 2], res=1)
KX, KZ = 6.55, -1.30; W.add([cap((KX,.62,KZ),(KX+a*.24,.03,KZ+b*.22),.020) for a, b in ((-1,.6),(1,.6),(0,-1))], '#c8875c', 'wood', res=.4); W.add([cyl((KX+.20,.62,KZ+.06),(KX-.34,.94,KZ-.10),.050,.075,n=14), cyl((KX-.30,.916,KZ-.088),(KX-.36,.952,KZ-.106),.086,n=14)], metal('#e0a83c','#fff0b0','#b07c3c'), res=1); W.block(KX, KZ, .30)
W.mark('daytranh', SX, 1.93, SZ-.85)
for y in (1.84, 1.42): W.add(tube([(SX-.05+1.48*t, y-.05*4*t*(1-t)*.5, -3.00) for t in np.linspace(0,1,7)], .006), '#a8785c', res=.3); [W.box((x+q*.17,y-.03,-2.955), (.022,.06,.02), '#e8705c', 'trim') for x in (4.38,4.91,5.44) for q in (-1,1)]
chau(2.52, -2.95, .19, .30, '#e8705c', fl='#ffd85a'); chau(5.98, -2.35, .22, .34, LAM, fl='#f7b4c4'); khoaday((2.66,2.0,SZ+1.0), (5.64,2.0,SZ+1.0), 4, .12, ('#f0826c','#ffc84a','#5fa8c8'), .085)
# viền sân: cọ, đèn, chậu, dây cờ, hồ sen sau hàng cột
coc(2.28, -3.35, 3.05, '#e8705c'); coc(-6.05, -2.4, 3.1, XANH); W.bunting((-6.05,3.0,-2.4), (-5.35,2.62,CZ+.1), 3, .10, BAYC); W.bunting((1.75,2.62,CZ+.1), (2.28,2.98,-3.35), 3, .08, BAYC); W.bunting((2.28,2.98,-3.35), (SX-1.5,2.44,SZ-1.0), 3, .06, BAYC)
chau(-3.35, -2.95, .20, .30, LAM, fl='#fffaf0'); chau(-5.65, -1.25, .20, .30, '#e8705c', fl='#ffd85a')
W.water(-9.5, 9.0, -11.5, -6.2, y=-.20, shore=1.2)
for k, (x, z) in enumerate(((-4.2,-6.9),(-2.9,-7.4),(-.9,-6.8),(.6,-7.5),(2.2,-6.9),(3.4,-7.6))): W.add(ell((x,-.17,z), .30,.018,.24), '#6cb46c', 'foliage', res=.5, bake=False); W.add([ell((x+.02+.07*math.cos(a),-.08,z+.05*math.sin(a)), .045,.075,.035,(0,0,-math.degrees(math.cos(a))*.5)) for a in (0,1.25,2.5,3.77,5)], BONG_ if 0 else '#f7b4c4', 'prop', res=.3, bake=False)
palm(W, -7.3, -4.6, 1.3); palm(W, 2.9, -5.0, 1.25); palm(W, 6.9, -3.6, 1.15); palm(W, -2.4, -13.0, 1.5); palm(W, 4.6, -12.6, 1.4); palm(W, -6.4, -12.4, 1.35); palm(W, 8.2, -11.8, 1.2)
xa(-1.4, -21, 5.4, 4.4, '#eec890', '#fdecc4', y=0); xa(5.2, -23, 4.0, 3.2, '#f0c49a', '#fbe4c0', y=0); xa(-8.6, -22, 3.6, 2.9, '#f0c49a', '#fbe4c0', y=0)

# ═════ c · phòng gác của Cốm, ban đêm
W.zone('c'); phong_com(W, ngoai='dem', den=True, ban=('but','den'), bong=('#f58ab8',), canh=False, chan=False)
W.add([cap((2.24,.06,-2.30),(2.24,1.20,-2.30),.004)], '#fff6e2', res=.25) if 0 else None
bulbline(W, (-1.05,2.52,-2.12), (1.05,2.52,-2.12), 8, .07, ('#ffe07a','#ffc08c','#ffe9b0'))
chau(3.3, -.62, .19, .29, LAM, fl='#ffd85a'); chau(-3.3, -.62, .19, .29, '#e8705c', fl='#fff0b0'); shr(W, -4.1, -1.3, .5, fl='#f7b4c4'); shr(W, 4.0, -1.4, .44, fl='#fff0b0'); shr(W, -5.2, -.9, .46); W.tree(-5.9, -3.6, 1.1); W.tree(5.0, -3.9, 1.1); W.tree(-3.9, -6.6, 1.15); W.tree(3.6, -7.0, 1.2); W.fence(-6.4, -2.2, -3.3, -2.2); W.fence(3.3, -2.2, 6.6, -2.2); W.lamp(4.9, -1.0, 1.9, '#4f7a8c')
W.zone('all', 7.9); shr(W, -.9, -1.6, .46, fl='#ffe08a'); palm(W, -.4, -3.0, 1.1); shr(W, .7, -2.0, .5); W.tree(1.5, -4.4, 1.0)
W.zone('all', 0); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
