# Chương 24 · Đói cho sạch, rách cho thơm.  a: phố cổ tường vàng mùa thu, ghế đá dưới cây lá đỏ, đồng hồ phố, xe đạp, đèn lồng (x -12) · b: tiệm bánh góc phố, quầy bánh mì, lò gạch, bàn ngoài hiên (x 0) · c: ngõ nhỏ có giàn hoa sử quân tử, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch24', zones=dict(a=-12, b=0, c=12), theme='autumn', seed=241, path='cobble', theme_over=dict(leaf=['#dc7c48', '#eea04c', '#f8c45c', '#fce494'], ground=['#8fb052', '#bccb66', '#74a04c'], grass=['#dce07c', '#a8c25c', '#78a850', '#5c8a4c'], flowers=dict(butter=1.2, daisy=1, lavender=.7)))
track(W); small(W, 1.0)
VA, VA2, CR, BL, TE, GO, DO = '#ffd98a', '#ffe9b4', '#fffaf0', '#3c80a6', '#3f8f8c', '#a8684c', '#e0604c'
rs = np.random.default_rng(24)
def la_roi(x0, x1, z0, z1, n, y=.02):      # lá thu rụng nằm trên đất
    for c in ('#e0603c', '#f2a040', '#f8cc58', '#c84c48'):
        V_, F_ = [], []
        for _ in range(n//4):
            x, z, a, s = rs.uniform(x0, x1), rs.uniform(z0, z1), rs.uniform(0, 6.28), rs.uniform(.045, .075); k = len(V_); yy = max(W.h(W.x0+x, z), 0)+y+rs.uniform(0, .008)
            for u, v, h in ((-1.1,0,0), (-.2,.55,.012), (.6,.38,.014), (1.25,0,.004), (.6,-.38,.014), (-.2,-.55,.012)): V_.append((x+s*(u*math.cos(a)-v*math.sin(a)), yy+h, z+s*(u*math.sin(a)+v*math.cos(a))))
            F_ += [(k,k+1,k+5), (k+1,k+2,k+4), (k+1,k+4,k+5), (k+2,k+3,k+4)]
        W.mesh(V_, F_, c, 'prop', None, flip_to=(0,1,0), bake=False)
def nha(x, z, w, wh, rh, tuong, ngoi, cua, chop, d=2.8, axis='x', hoa=(-1,1), den=True):      # nhà phố cổ: cửa gỗ, cửa chớp, ban công nhỏ, đèn lồng
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, axis=axis, wall=('plaster', tuong), roof=('curvedtile', ngoi), ridge='#a8544c', base='#d8d4cc', curve_=.35, corner=CR)
    W.door(x, z, .95, 1.75, cua); W.box((x,1.90,z+.10), (1.35,.09,.26), '#c8604c', 'trim')
    for s in (-1, 1):
        W.window(x+s*w*.32, 1.12, z, .72, .95, shutters=chop); (W.flowerbox(x+s*w*.32, .56, z+.12, .8) if s in hoa else None)
        if den: W.lantern(x+s*.62, 1.72, z+.24, .10, (DO, '#f2b84c')[s > 0])
def keo_den(p0, p1, n, sag=.3, r=.105, cols=(DO, '#f2b84c', '#4a9ab8', '#e87a9c')):      # dây đèn lồng giăng ngang phố
    q = [(p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*math.sin(math.pi*t), p0[2]+(p1[2]-p0[2])*t) for t in np.linspace(0, 1, n+2)]; W.add(tube(q, .009), '#5c5470', res=.14)
    for k, a in enumerate(q[1:-1]):
        c = cols[k % len(cols)]; W.add(ell((a[0],a[1]-.17,a[2]), r*1.05,r*.95,r*1.05), lambda P, n, c=c, x=a[0], z=a[2]: mix(c, '#fff0c0', ss(np.sin(np.arctan2(P[:,2]-z, P[:,0]-x)*9), .55, .95)*.55), res=.3); W.add([cyl((a[0],a[1]-.09,a[2]), (a[0],a[1]-.05,a[2]), .045), cyl((a[0],a[1]-.29,a[2]), (a[0],a[1]-.26,a[2]), .045)], '#f0c65a', res=.2); W.add(cap((a[0],a[1]-.29,a[2]), (a[0],a[1]-.42,a[2]), .016, .006), c, res=.2)
def cuc(x, z, col, pot='#4a88a6', r=.2, h=.3, n=16, y=None):      # chậu cúc thu nở tròn
    y0 = (y if y is not None else W._floor(x, z)); W.add(lathe([(r*.62,0), (r*.95,h*.9), (r*1.06,h*.9), (r*1.06,h), (0,h*.96)], (x,y0,z), n=14), pot, 'stone', res=.35); W.add(ell((x,y0+h+.09,z), r*1.12,.15,r*1.05), lambda P, n: mix('#3f8a4c', '#8cc058', ss(n[:,1], -.4, .8)), 'foliage', res=.25, bake=False)
    a = rs.uniform(0, 6.28, n); e = rs.uniform(-.1, 1.0, n); dots(W, [(x+r*1.15*math.cos(e_)*math.sin(a_*.5-1.57), y0+h+.10+.16*math.sin(e_), z+r*1.1*math.cos(e_)*abs(math.cos(a_*.5-1.57))) for a_, e_ in zip(a, e)], .042, col)
    if y is None: W.block(x, z, r)
# ═════ a · phố cổ tường vàng
W.zone('a')
W.paving(-6.3, 6.3, -3.9, -.12, 'paving', '#f4e4d0')
nha(-3.15, -4.1, 4.1, 2.25, 3.4, VA, '#e08870', '#3c80a6', '#3f8f8c'); nha(4.0, -4.4, 3.7, 2.2, 3.35, '#ffe4a4', '#5a98ac', '#458a88', '#4a88b0', hoa=(-1,))
W.house(.75, -9.2, w=3.6, d=2.6, wh=1.9, rh=3.1, axis='z', wall=('plaster', '#ffeec4'), roof=('curvedtile', '#5a98ac'), ridge='#3f7f92', corner=CR); W.window(.05, 1.1, -9.2, .7, .8, shutters=DO); W.window(1.45, 1.1, -9.2, .7, .8, shutters=DO)
W.house(-7.4, -6.2, w=3.2, d=2.6, wh=2.1, rh=3.4, axis='z', wall=('plaster', '#f8d8b0'), roof=('curvedtile', '#5a98ac'), ridge='#3f7f92'); W.window(-7.4, 1.2, -6.2, .8, .9, shutters=TE)
keo_den((-1.25, 2.62, -3.6), (2.35, 2.55, -3.9), 5)
# ghế đá hai chân dày, mặt nhẵn
GX, GZ = .25, -1.32; da = lambda P, n: mix(mix('#9fb0c4', '#eef0ee', ss(n[:,1]*.9+n[:,2]*.35, -.5, .9)), '#b4c0d0', ss(nz3(P, 8), .1, .8)*.45)
W.clay([([box((0,.385,0), .86,.045,.25,.035), box((0,.325,0), .78,.025,.20,.015)], da), ([box((s*.58,.16,0), .13,.17,.19,.04) for s in (-1,1)]+[box((s*.58,.03,0), .17,.035,.225,.02) for s in (-1,1)], da)], (GX,0,GZ), voxel=.017, tris=1500); W.block(GX, GZ, .88, .25); W.clear(GX-1, GX+1, GZ-.4, GZ+.4); W.mark('ghe', GX, .43, GZ)
donuts(W, [(GX+s*.58,.17,GZ+.195) for s in (-1,1)], .062, .014, '#7f94ac')
# cây lá đỏ có bồn đá tròn sau ghế
TX, TZ = -1.62, -2.60; W.tree(TX, TZ, 1.05, 'round'); W.add([ell((TX+.62*math.cos(a),.09,TZ+.62*math.sin(a)), .15,.10,.12) for a in np.linspace(0,6.28,12)[:-1]], '#d8dce0', 'stone', res=.35); W.add(cyl((TX,0,TZ), (TX,.10,TZ), .58), '#9a7058', res=.5); W.block(TX, TZ, .68); W.clear(TX-.7, TX+.7, TZ-.7, TZ+.7)
bloom(W, [(TX+rs.uniform(-.5,.5), .16+rs.uniform(0,.08), TZ+rs.uniform(.25,.52)) for _ in range(18)], .05, '#ffd85a', 'foliage')
# đồng hồ phố trên cột
KX, KZ = 1.95, -2.35; W.cyl((KX,0,KZ), .17, .12, '#3f6f8c'); W.cyl((KX,.1,KZ), .055, 1.95, '#3f6f8c'); W.add([cyl((KX,2.28,KZ-.07), (KX,2.28,KZ+.07), .27, n=26)], '#3f6f8c', res=.6); W.add([cyl((KX,2.28,KZ+.06), (KX,2.28,KZ+.08), .225, n=26)], '#fffdf4', res=.6)
W.add([cap((KX,2.28,KZ+.09), (KX+.02,2.43,KZ+.09), .012), cap((KX,2.28,KZ+.09), (KX+.11,2.23,KZ+.09), .013), ball((KX,2.28,KZ+.09), .022)], '#c84c48', res=.3); dots(W, [(KX+.185*math.sin(a), 2.28+.185*math.cos(a), KZ+.085) for a in np.arange(12)*math.pi/6], .013, '#35507c'); W.add([ell((KX,2.58,KZ), .06,.05,.06), ring((KX,1.55,KZ), .09, .02, axis='y', n=14)], '#f0c65a', res=.3); W.sign('Đảo Đồng Hồ', (KX, 1.80, KZ+.10), .98, .25, bg='#c8584c'); W.block(KX, KZ, .18); W.clear(KX-.2, KX+.2, KZ-.2, KZ+.2)
# bảng chỉ đường tới tiệm bánh, xe đạp dựng cạnh nhà, chậu cúc, giỏ lá
W.sign('Tiệm Bánh', (3.45, 1.12, -1.55), .92, .28, bg='#3f8f8c', post=True); W.add([extr([(-.02,-.19), (.20,0), (-.02,.19)], .04, (3.96,1.12,-1.575))], '#3f8f8c', 'trim', res=.4); W.add([ell((3.45,1.38,-1.57), .17,.075,.06)], '#d8924c', res=.45); W.add([cap((3.45+k*.085-.02,1.41,-1.53), (3.45+k*.085+.03,1.35,-1.52), .010) for k in (-1,0,1)], '#ffe2a8', res=.3)
bike(W, -3.55, 0, -2.75, 1.25, '#4a9ab8'); W.block(-3.55, -2.75, .75, .15); W.clear(-4.4, -2.7, -2.95, -2.5)
W.add(lathe([(.10,0), (.15,.17), (.13,.17), (0,.03)], (-2.92,.86,-2.72), n=12), '#d8a868', res=.4); bloom(W, [(-2.92+rs.uniform(-.1,.1), 1.05+rs.uniform(0,.08), -2.66) for _ in range(9)], .045, '#f58ab8')
cuc(-4.9, -2.75, '#f8c83c'); cuc(-.55, -3.35, '#f07aa8', '#3f8f8c'); cuc(2.75, -3.75, '#ffd85a', '#4a88a6'); cuc(5.35, -3.7, '#f29eb6', '#c8604c'); cuc(2.55, -1.75, '#f8a03c', '#4a88a6', .19, .28); cuc(-2.55, -1.35, '#ffd85a', '#c8604c', .19, .28)
wbasket(W, -4.7, -1.55, .24, .30, '#d8a868', fill='#f2a040'); W.block(-4.7, -1.55, .25); W.add([cap((-4.35,0,-1.75), (-4.48,1.15,-2.0), .017)], GO, 'wood', res=.4); W.add([cap((-4.35+.03*k,.02,-1.72), (-4.36+.005*k,.28,-1.78), .020,.012) for k in range(-3,4)], '#e8c060', res=.3)
la_roi(-2.4, 2.5, -2.3, -.9, 40); la_roi(-5.5, 5.5, -.6, 1.3, 26); W.tree(6.3, -6.2, .95); W.tree(-7.6, -3.6, 1.1); shr(W, 5.6, -1.4, .46, fl='#f8c0d0')
# ═════ b · tiệm bánh góc phố
W.zone('b'); BX, BZ = -.95, -1.75
W.paving(-6.0, 6.2, -4.2, -.12, 'paving', '#f4e4d0')
W.room(BX, BZ, w=3.9, d=2.0, h=2.2, wall=('plaster', '#fff0c4'), floor=('floortile', '#f4e8dc'), roof=('curvedtile', '#e08870'), rtype='gable', rh=3.15, posts=CR, beam='#3f8f8c', side=.55, wain='#5aa8a8', curve_=.35, ridge='#a8544c')
W.awning(BX, 2.12, BZ+.06, 4.0, .62, '#4a90b8', '#fffaf0', .24, 12); W.sign('Tiệm Bánh Góc Phố', (BX, 2.52, BZ+.44), 2.1, .36, bg='#c8584c')
zb = BZ-2.0
def ke(x, w, ys):      # kệ gỗ treo tường đầy bánh
    for y in ys: W.box((x,y,zb+.16), (w,.045,.30), '#e8b884', 'distant', bake=False); W.box((x,y-.07,zb+.29), (w,.09,.025), '#d89a68', 'distant', bake=False)
    for s in (-1, 1): W.box((x+s*(w/2+.02),sum(ys)/len(ys)+.14,zb+.16), (.04,max(ys)-min(ys)+.42,.30), '#c88a60', 'wood')
bm = lambda P, n: mix('#b86c34', '#f4c078', ss(n[:,1]*.9+n[:,2]*.2, -.5, .8))
XA = lambda z: dict(prof='distant', bake=False) if z < zb+.4 else {}      # bánh trên kệ trong tiệm: không để bóng mái làm xám
def o_tron(x, y, z, r=.075, c=None): W.add(ell((x,y+r*.6,z), r,r*.68,r*.9), c or bm, res=.3, **XA(z))
def o_dai(x, y, z, L=.13, r=.05): W.add(cap((x-L,y+r*.8,z), (x+L,y+r*.8,z), r), bm, res=.3, **XA(z))
def vong(x, y, z, r=.065, c='#d88a48'): donuts(W, [(x,y+r+.02,z)], r, .026, c)
W.box((BX,1.57,zb+.012), (3.84,1.24,.012), '#ffeab8', 'distant', bake=False)
for x, w in ((BX-1.15, 1.25), (BX+1.0, 1.15)):
    ke(x, w, (1.05, 1.42, 1.79))
    for i in range(5): o_tron(x-w/2+.14+i*(w-.28)/4, 1.07, zb+.20)
    for i in range(4): o_dai(x-w/2+.20+i*(w-.40)/3, 1.44, zb+.19, .085, .055)
    for i in range(6): vong(x-w/2+.12+i*(w-.24)/5, 1.80, zb+.20, .055, ('#d88a48', '#f08aa0', '#fff0d4')[i % 3])
W.window(BX-.06, 1.45, zb, .72, .85, glow=True)
# quầy bánh trước tiệm
QZ = BZ-.42; W.box((BX-.10,.29,QZ), (2.7,.58,.46), '#4f9ab0', 'wood'); W.box((BX-.10,.60,QZ), (2.84,.06,.56), '#f4d8a8', 'wood'); W.block(BX-.10, QZ, 1.42, .28)
for k in range(5): W.box((BX-.10-1.08+k*.54,.30,QZ+.235), (.44,.38,.02), '#fff4dc', 'wood'); vong(BX-.10-1.08+k*.54, .21, QZ+.262, .072, ('#d88a48', '#e87a9c')[k % 2])
for x0, k in ((BX-1.15, 0), (BX-.45, 1), (BX+.30, 2), (BX+.98, 0)):
    W.box((x0,.655,QZ+.02), (.56,.05,.36), ('#d8604c', '#fffaf0', '#3f8f8c')[k], 'prop')
    if k == 0: [o_tron(x0-.18+.18*i, .68+.0*j, QZ-.07+.17*j, .078) for i in range(3) for j in range(2)]; o_tron(x0-.09, .75, QZ+.01, .072); o_tron(x0+.09, .75, QZ+.01, .072)
    elif k == 1: [o_dai(x0, .68, QZ-.10+.12*j, .19, .055) for j in range(3)]; o_dai(x0, .76, QZ-.03, .18, .055)
    else: [W.add([ell((x0-.18+.18*i,.73,QZ-.06+.16*j), .075,.05,.065)], ('#ffe0ea', '#f8a8bc')[(i+j) % 2], res=.3) for i in range(3) for j in range(2)]; dots(W, [(x0-.18+.18*i,.79,QZ-.05+.16*j) for i in range(3) for j in range(2)], .022, '#e0483c')
# lò gạch vòm cong, giỏ bánh mì dài
LX, LZ = BX+1.42, zb+.55; W.lampL(BX-.9, 1.72, BZ-.7) if 0 else (lampL(W, BX-.95, 1.70, BZ-.75, '#e8a04c'), lampL(W, BX+.85, 1.70, BZ-.75, '#5aa8b8'))
for gx, gz in ((BX-2.35, BZ+.42), (BX+2.30, BZ+.40)):
    wbasket(W, gx, gz, .19, .34, '#d8a868'); W.add([cap((gx+a*.05,.12,gz+b*.05), (gx+a*.11,.64+.05*(k%2),gz+b*.06), .042) for k, (a, b) in enumerate(((-1,0),(1,.2),(0,1),(-.4,-1),(.6,-.9)))], bm, res=.32); W.block(gx, gz, .2)
# góc phố bên phải: bàn tròn, ghế, xe đạp giao bánh, dây đèn lồng
MX, MZ = 2.75, -1.55; W.table(MX, MZ, .95, .95, .50, round_=True, id='bantron', col='#fff0d8', leg='#3f8f8c'); stool(W, MX+.85, MZ+.05, '#d8604c'); stool(W, MX+.1, MZ-.78, '#4a90b0'); W.add(cyl((MX,.50,MZ), (MX,.515,MZ), .19), '#5aa8c0', res=.4); o_dai(MX-.02, .515, MZ-.05, .13, .06); o_tron(MX+.02, .515, MZ+.09, .065); vaseL(W, MX+.28, .50, MZ-.15, '#4f9ac4', '#f28aa4')
nha(4.55, -4.7, 3.6, 2.2, 3.3, VA, '#5a98ac', '#c8604c', '#3f8f8c', hoa=(1,)); bike(W, 4.35, 0, -2.9, 1.2, DO); W.block(4.35, -2.9, .75, .15); W.box((3.82,.88,-2.88), (.34,.24,.30), '#d8a868', 'wood'); [o_tron(3.74+.08*i, .98, -2.84, .06) for i in range(3)]; W.clear(3.5, 5.2, -3.1, -2.7)
W.house(1.6, -8.6, w=3.2, d=2.4, wh=2.2, rh=3.7, axis='z', wall=('plaster', '#ffe8bc'), roof=('curvedtile', '#5a98ac'), ridge='#3f7f92', corner=CR); W.window(1.6, 1.35, -8.6, .9, .9, shutters=DO)
nha(-4.75, -5.6, 2.5, 2.05, 3.1, '#f8dcb4', '#5a98ac', '#3c80a6', '#c8604c', den=False, hoa=(1,))
keo_den((BX+2.05, 2.45, BZ-.3), (4.7, 2.42, -3.9), 4, .22); W.lamp(5.6, -2.3, 1.85, '#3f6f8c'); W.lamp(-3.7, -2.2, 1.85, '#3f6f8c'); cuc(-3.75, -1.3, '#ffd85a'); cuc(1.62, -2.35, '#f07aa8', '#3f8f8c'); cuc(4.35, -1.25, '#f8a03c'); cuc(5.7, -3.7, '#ffd85a', '#c8604c');  la_roi(-4.5, 5.5, -1.3, 1.3, 36)
W.bench(-5.0, -1.9, 1.2, '#4a90b0')
# ═════ c · ngõ nhỏ giàn hoa sử quân tử
W.zone('c'); GX = 1.05
W.paving(-5.4, 6.4, -4.4, -.12, 'paving', '#f0e4d8')
gia_sach(W, GX, -1.55, wood_=('#b8785c', '#8a5a50'), kieu='go')
def su_quan(pts, n=7):      # chùm hoa sử quân tử rủ xuống: trắng, hồng, đỏ
    for c, (a, b) in (('#fff4f0', (0, .35)), ('#f79ab8', (.25, .75)), ('#e0405c', (.6, 1.0))): bloom(W, [(x+rs.uniform(-.10,.10)*(1-t*.4), y-.06-t*.30, z+.07+rs.uniform(0,.05)) for x, y, z in pts for t in rs.uniform(a, b, max(2, n//3))], .050, c)
PZ = -2.62
for x in (-3.05, -.55, 2.85, 5.0): W.cyl((x,0,PZ), .055, 2.18, '#c89470', prof='wood'); W.cyl((x,0,PZ), .11, .10, '#d8dce0', prof='stone'); W.block(x, PZ, .1)
W.add([cap((-3.4,2.2,PZ), (5.35,2.2,PZ), .045), cap((-3.4,2.2,PZ-.75), (5.35,2.2,PZ-.75), .04)]+[cap((x,2.26,PZ-.95), (x,2.26,PZ+.30), .026) for x in np.linspace(-3.2,5.2,12)], '#c89470', 'wood', res=.35)
def day(a, b, n, rr, j):      # dây lá dày, so le
    p = line(a, b, n); W.add([ell((x+rs.uniform(-j,j), y+rs.uniform(-j,j)*.8, z+rs.uniform(-.02,.06)), rr*rs.uniform(.7,1.25), rr*rs.uniform(.5,.85), rr*.7, (0,0,rs.uniform(-40,40))) for x, y, z in p], lambda P, m: mix('#3f8f54', '#a8d868', ss(m[:,1]+nz3(P, 9)*.8, -.45, .9)), 'foliage', res=.14, bake=False)
day((-3.45,2.30,PZ+.14), (5.4,2.30,PZ+.14), 34, .19, .09); day((-3.3,2.38,PZ-.45), (5.3,2.38,PZ-.45), 13, .24, .08); day((-3.05,2.1,PZ+.06), (-3.02,.25,PZ+.08), 13, .12, .07); day((5.0,2.1,PZ+.06), (5.02,.4,PZ+.08), 12, .12, .07); day((2.85,2.1,PZ+.06), (2.86,1.35,PZ+.07), 6, .10, .06); day((-.55,2.1,PZ+.06), (-.55,1.5,PZ+.07), 5, .10, .06)
su_quan([(x+rs.uniform(-.08,.08), 2.24+rs.uniform(-.06,.08), PZ+.26) for x in np.linspace(-3.4,5.35,28)], 9); su_quan([(-3.05,1.85,PZ+.12), (-3.0,1.25,PZ+.14), (-3.08,.8,PZ+.14), (5.0,1.8,PZ+.12), (5.04,1.2,PZ+.14), (2.86,1.8,PZ+.1), (-.55,1.85,PZ+.1)], 12)
nha(-3.6, -4.9, 4.0, 2.15, 3.2, VA, '#e08870', '#3f8f8c', '#3c80a6', hoa=()); nha(4.75, -4.9, 3.7, 2.15, 3.2, '#ffe4a4', '#5a98ac', '#3c80a6', '#458a88', hoa=())
W.house(.75, -10.2, w=3.4, d=2.4, wh=2.4, rh=4.0, axis='z', wall=('plaster', '#ffeec8'), roof=('curvedtile', '#5a98ac'), ridge='#3f7f92', corner=CR); W.window(.75, 1.5, -10.2, .9, .9, shutters=DO, glow=True); keo_den((-1.5, 2.75, -4.7), (2.8, 2.75, -4.7), 4, .25)
W.box((1.0,.42,-5.6), (1.9,.84,.16), VA2, 'stone', 'plaster'); W.box((1.0,.87,-5.6), (2.0,.07,.26), '#c86c58', 'trim'); climb(W, line((.1,.92,-5.5), (1.9,.92,-5.5), 5), .13, '#f07aa8', n=3)
W.bench(-2.35, -2.95, 1.25, '#4a90b0') if 0 else None
cuc(-3.7, -1.55, '#ffd85a'); cuc(-1.55, -2.75, '#f8a03c', '#4a88a6'); cuc(3.75, -2.3, '#f07aa8', '#3f8f8c'); cuc(4.45, -1.35, '#ffd85a', '#4a88a6'); W.crate(-4.4, -2.6, .48); jug(W, -4.4, .48, -2.6, 1.3, '#4f9ac4')
W.add(lathe(curve([(0,0), (.17,0), (.28,.20), (.26,.42), (.19,.52), (.22,.56), (.18,.56), (0,.50)], 3), (-2.35,0,-2.75)), lambda P, n: mix('#2f7f94', '#8cd0d4', ss(n[:,0]*-.4+n[:,1]*.5+n[:,2]*.4, -.2, .9)), 'stone', res=.55); W.add(cyl((-2.35,.50,-2.75), (-2.35,.515,-2.75), .185), '#a4dcec', res=.4); W.block(-2.35, -2.75, .28)
bike(W, 5.65, 0, -2.0, 1.1, '#4a9ab8') if 0 else None
W.tree(8.2, -3.8, 1.1); shr(W, 5.7, -1.3, .45, fl='#f8c0d0'); la_roi(-4.5, 5.5, -1.0, 1.3, 26)
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
