# Chương 10 · Cái khó ló cái khôn.  a: trang trại nhà Na: giếng có tời gỗ, hố nông mới đào để trồng cây, chuồng đỏ, cối xay gió (x -12) · b: sân sau nhà Na dưới gốc táo, bàn hộp bánh, dây phơi chăn, ao vịt, thùng ong (x 0) · c: kho rơm mở cửa, xe bò, tháp thóc mái xanh, Cuốn Sách Cổ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
HX, HZ = -.375, -.875      # tâm hố nông (khu a), nằm giữa bốn nút lưới đất
def dat(x, z, y): return -1.6 if abs(abs(x+12-HX)-.375) < .05 and abs(abs(z-HZ)-.375) < .05 else y
W = World('/home/user/book/ch10', zones=dict(a=-12, b=0, c=12), theme='olive', seed=107, path='dirt', ground=dat, theme_over=dict(flowers=dict(butter=1.3, daisy=1.3, blue=1.0, pink=.4)))
track(W); small(W, 1.0)
CR, BL, TE, RED, YE, HAY = '#fffaf0', '#3c80a6', '#458a88', '#d8604c', '#f2b84c', '#f0cc6c'
GO = lambda P, n: mix('#b88a62', '#8e6450', ss(np.sin(P[:,1]*60+np.sin(P[:,0]*9)*2), -.3, .9)*.5)
def rom(c0='#f6d880', c1='#d8a848'): return lambda P, n: mix(c0, c1, ss(np.sin(P[:,0]*46+P[:,1]*88+nz3(P,9)*3), -.2, .95)*.7)
def kien_rom(x, y, z, w=.72, h=.38, d=.42, yaw=0, chan=True):      # kiện rơm có hai dây buộc
    W.add([box((0,h/2,0), w/2,h/2,d/2,.05)], rom(), at=(x,y,z), yaw=yaw, res=.45); W.add([box((s*w*.24,h/2,0), .012,h/2+.008,d/2+.008,.004) for s in (-1,1)], '#b0604c', at=(x,y,z), yaw=yaw)
    if chan and y < .1: W.block(x, z, w/2+.02, d/2+.02); W.clear(x-w/2, x+w/2, z-d/2, z+d/2)
def huong(x, z, h=1.1, r=.15, seed=0):      # hoa hướng dương
    y = W.h(W.x0+x, z); W.add([cap((x,y,z), (x+.03,y+h,z), .020,.014)]+[ell((x+s*.11,y+h*q,z+.02), .11,.025,.06,(0,0,s*24)) for s, q in ((-1,.45),(1,.6))], '#5a9c48', 'foliage', res=.3)
    W.add([ell((x+.03+math.cos(a)*r*.82,y+h+.02+math.sin(a)*r*.82,z+.05), r*.42,r*.27,.012,(0,0,math.degrees(a))) for a in np.arange(0,6.2,.785)], '#ffc83c', 'foliage', res=.25); W.add([ell((x+.03,y+h+.02,z+.06), r*.56,r*.56,.03)], '#8a5a44', 'foliage', res=.35)
def bap(x, z, h=1.25, k=0):      # cây ngô
    y = W.h(W.x0+x, z); W.add([cap((x,y,z), (x,y+h,z), .022,.012)]+[ell((x+s*.15,y+h*q,z+.02*s), .19,.022,.042,(0,0,s*a)) for s, q, a in ((-1,.35,34),(1,.5,38),(-1,.66,40),(1,.82,46))], lambda P, n: mix('#4c9448', '#a8d060', ss(n[:,1], -.4, .9)), 'foliage', res=.28)
    W.add([ell((x+.045*(1 if k%2 else -1),y+h*.55,z+.05), .038,.095,.038,(0,0,-14 if k%2 else 14))], '#ffd454', 'foliage', res=.35); W.add([ell((x,y+h+.05,z), .035,.09,.02)], '#e8c878', 'foliage', res=.25)
def tao(x, z, s=1.0, n=16, seed=4, col='#e8483c'):      # cây táo sai quả
    W.tree(x, z, s); r = np.random.default_rng(seed); y = W.h(W.x0+x, z); tx, ty, tz, tr = [t for t in W.trees][-1][:4]; pts = []
    for _ in range(n): a = r.uniform(-1.25,1.25); pts.append((tx-W.x0+math.sin(a)*tr*1.02*.92, ty+.95*tr+r.uniform(-.55,.5)*tr, tz+math.cos(a)*tr*1.0))
    W.add([ell(p, .062,.060,.062) for p in pts], lambda P, n: mix(col, '#ff9c70', ss(n[:,1], .2, .95)), 'foliage', res=.3)
def bo(x, z, yaw=0, s=1.0, c='#d89058'):      # con bò vàng
    k = lambda P, n: mix(mix(c, '#f2c08c', ss(-P[:,1]+.42, -.05, .15)), '#fff4e2', ss(nz3(P, 7, 3), .22, .28)*.95)
    W.clay([([ell((0,.56,0), .40,.25,.21), ell((.30,.64,0), .20,.20,.17), ell((-.32,.58,0), .16,.21,.19)], k), ([cap((dx,.42,dz), (dx,.04,dz), .068,.055) for dx in (-.28,.28) for dz in (-.11,.11)], c), ([cyl((dx,0,dz), (dx,.055,dz), .060) for dx in (-.28,.28) for dz in (-.11,.11)], '#6c5a68'),
            (ell((.56,.82,0), .15,.155,.135), c), (ell((.67,.755,0), .105,.085,.110), '#ffdcc8'), ([ball((.765,.77,s_*.040), .014) for s_ in (-1,1)], '#a86a68'), ([ell((.50,.90,s_*.17), .035,.045,.085,(s_*18,0,0)) for s_ in (-1,1)], '#c07c4c'), ([cap((.52,.95,s_*.07), (.55,1.05,s_*.11), .026,.012) for s_ in (-1,1)], '#fff2d8'), ([ball((.655,.86,s_*.092), .024) for s_ in (-1,1)], '#3a3444'), (cap((-.47,.66,0), (-.53,.30,.02), .020,.014), c), (ell((-.53,.27,.02), .035,.06,.035), '#8a5a48'), ([ring((.44,.70,0), .155, .018, axis='x'), ball((.52,.55,0), .034)], BL)], (x, 0, z), yaw=yaw, voxel=.02, tris=1900); W.block(x, z, .55, .3, yaw=yaw)
def ga(x, z, yaw=0, c='#fff6e8'):      # gà mái
    W.clay([([ell((0,.16,0), .13,.105,.10), ell((.09,.25,0), .058,.085,.055), ell((-.12,.22,0), .075,.075,.045,(0,0,-35))], lambda P, n: mix(c, '#e8c49c', ss(nz3(P,18), .1, .5)*.5)), (ball((.105,.325,0), .056), c), ([ball((.09+.028*i,.385,0), .020) for i in range(3)]+[ball((.155,.285,0), .018)], RED), (cap((.15,.325,0), (.19,.315,0), .018,.006), YE), ([ball((.135,.34,s*.040), .010) for s in (-1,1)], '#3a3444'), ([cap((.01,.08,s*.04), (.02,.0,s*.04), .010,.012) for s in (-1,1)], '#f0a850')], (x, 0, z), yaw=yaw, voxel=.014, tris=700); W.block(x, z, .15)
def banhxe(c, r, dep=.05, col='#a87050'):      # bánh xe gỗ tám nan
    x, y, z = c; W.add([ring((x,y,z), r, .036, axis='z', n=22), cyl((x,y,z-dep), (x,y,z+dep), .06, n=12)]+[cap((x,y,z), (x+r*math.cos(a),y+r*math.sin(a),z), .020) for a in np.arange(0,6.2,math.pi/4)], col, 'wood', res=.4)
# ═════ a · trang trại, giếng và hố nông
W.zone('a')
W.house(-4.3, -5.9, w=3.4, d=2.8, wh=2.2, rh=4.0, axis='z', wall=('clapboard', '#e0705a'), roof=('shingle', '#5a8ea8'), ridge='#3f7288', corner=CR)      # chuồng đỏ
W.box((-4.3,.92,-5.86), (1.7,1.84,.06), '#c85444', 'trim', 'clapboard'); W.box((-4.3,1.87,-5.82), (1.9,.10,.06), CR, 'trim'); [W.box((-4.3+s*.90,.92,-5.82), (.10,1.84,.06), CR, 'trim') for s in (-1,0,1)]
[W.add(cap((-4.3+s*.08,.10,-5.81), (-4.3+s*.84,1.78,-5.81), .038), CR, 'trim') for s in (-1,1)]; [W.add(cap((-4.3+s*.84,.10,-5.81), (-4.3+s*.08,1.78,-5.81), .038), CR, 'trim') for s in (-1,1)]
W.window(-4.3, 2.75, -5.9, .7, .7); W.sign('Trang Trại', (-4.3, 2.10, -5.72), 1.35, .27, bg='#3c80a6')
MX, MZ = 3.1, -7.6      # cối xay gió
W.cyl((MX,0,MZ), .98, 3.0, '#fff2dc', r2=.62, prof='architecture', tex='plaster'); W.cyl((MX,0,MZ), 1.06, .34, '#d8d0c4', prof='stone', tex='stonewall'); W.add(lathe([(0,3.75), (.30,3.55), (.60,3.2), (.76,2.98), (.70,2.94), (0,2.94)], (MX,0,MZ)), BL, 'trim', res=.6)
W.add([cyl((MX,3.02,MZ+.5), (MX,3.02,MZ+1.05), .10, n=14)], '#a87050', 'wood'); W.door(MX, MZ+.98, .7, 1.45, '#4a88a6'); W.window(MX, 2.1, MZ+.80, .42, .5)
for a in (18, 108, 198, 288):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); q = lambda u, v: (MX+c*u-s*v, 3.02+s*u+c*v, MZ+1.02); W.add([cap(q(0,0), q(1.62,0), .036)]+[cap(q(.34+.21*k,0), q(.34+.21*k,.36), .012) for k in range(7)], '#a87050', 'wood', res=.35); W.mesh([(p[0],p[1],p[2]-.02) for p in (q(.34,.04), q(1.60,.04), q(1.60,.36), q(.34,.36))], [(0,1,2,3)], '#fff4dc', 'trim', flip_to=(0,0,1))
# giếng: thành đá tròn, tời gỗ có tay quay, mái ngói xanh, ván kê gàu
GX_, GZ_ = -1.75, -1.95
W.cyl((GX_,0,GZ_), .50, .40, '#e4dcd0', prof='stone', tex='stonewall')
for lop, (y, m) in enumerate(((.10,13),(.27,13),(.445,12))): W.add([ell((GX_+.475*math.cos(a+lop*.24),y,GZ_+.475*math.sin(a+lop*.24)), .125,.088,.105,(0,-math.degrees(a+lop*.24)+90,0)) for a in np.linspace(0,2*math.pi,m,endpoint=False)], lambda P, n: mix(mix('#9cacbc', '#e6e2d8', ss(n[:,1]*.8+n[:,2]*.4, -.5, .8)), '#c8b8a4', ss(nz3(P, 5), 0, .6)*.6), 'stone', res=.3)
W.add([cyl((GX_,.40,GZ_), (GX_,.425,GZ_), .40, n=20)], '#5cb4d4', res=.5)
for s in (-1, 1): W.add([cap((GX_+s*.56,0,GZ_-.02), (GX_+s*.56,1.52,GZ_-.02), .052)], GO, 'wood', res=.45)
W.add([cyl((GX_-.52,1.12,GZ_-.02), (GX_+.52,1.12,GZ_-.02), .095, n=14)], '#d8a878', 'wood', res=.5); W.add([cyl((GX_-.18+.046*k,1.12,GZ_-.02), (GX_-.142+.046*k,1.12,GZ_-.02), .122, n=12) for k in range(7)], '#e8d0a0', res=.3)
W.add([cap((GX_+.56,1.12,GZ_-.02), (GX_+.72,1.12,GZ_-.02), .024), cap((GX_+.72,1.12,GZ_-.02), (GX_+.72,.92,GZ_+.10), .024), cap((GX_+.72,.92,GZ_+.10), (GX_+.88,.92,GZ_+.10), .030)], '#4f7a94', res=.4); W.add([cap((GX_+.02,1.04,GZ_+.06), (GX_+.02,.43,GZ_+.06), .014)], '#e8d0a0', res=.35)
W._roof(GX_-.80, GX_+.80, GZ_+.50, GZ_-.54, 1.50, 2.02, 'x', .08, 'shingle', '#5a9cb8', ridge='#3f7f9a', thick=.06, trimcol='#c89468'); W.block(GX_, GZ_, .60); W.clear(GX_-.7, GX_+.7, GZ_-.7, GZ_+.7)
W.box((-1.42,.545,-1.60), (.34,.035,.30), '#dcae7c', 'wood', rot=(0,38,0)); W.mark('mienggieng', -1.42, .564, -1.60)
# hố nông: vành đất, thành hố thoai thoải; đất phủ ra ngoài cho kín chỗ nền trũng
def ho():
    X0 = W.x0+HX; n = 40; V_, F_ = [], []; prof = [(.02,-.345), (.20,-.34), (.34,-.325), (.405,-.25), (.445,-.10), (.475,.0), (.515,.040), (.58,.050), (.68,.026), (.80,.010)]
    for r, y in prof:
        for k in range(n): a = 2*math.pi*k/n; w = 1+.035*math.sin(3*a+1)+.025*math.sin(5*a); V_.append((HX+math.cos(a)*r*w, y+(.010*math.sin(7*a) if .5 < r < .7 else 0), HZ+math.sin(a)*r*w))
    for g, y in ((1.0,.009), (1.09,.006)):
        for k in range(n):
            a = 2*math.pi*k/n; c, s = math.cos(a), math.sin(a); q = 1.17/max(abs(c), abs(s))**.92*g*(1+.028*max(0,math.sin(5*a+1))); V_.append((HX+c*q, y, HZ+s*q))
    for j in range(len(prof)+1): F_ += [(j*n+k, j*n+(k+1)%n, (j+1)*n+(k+1)%n, (j+1)*n+k) for k in range(n)]
    F_.append(tuple(range(n)))
    def col(P, nn):
        d = np.hypot(P[:,0]-X0, P[:,2]-HZ); c = mix('#cc9864', '#e0b684', ss(nz3(P,5), -.4, .5)); c = mix(c, '#c07444', ss(-P[:,1], .01, .16)); c = mix(c, '#d08a54', ss(-P[:,1], .02, .12)*ss(X0-P[:,0], .02, .22)*.6); c = mix(c, '#e2be90', ss(P[:,1], .02, .05)); return mix(c, '#a4ac58', ss(np.maximum(np.abs(P[:,0]-X0), np.abs(P[:,2]-HZ))**.5*d**.5, 1.20, 1.27))
    W.mesh(V_, F_, col, 'prop', bake=False, smooth_=True, flip_to=(0,1,0)); W.block(HX, HZ, .56); W.clear(HX-.95, HX+.95, HZ-.95, HZ+.85)
    r = np.random.default_rng(8)
    for k in range(17): a = r.uniform(0, 6.28); q = r.uniform(.56,.78); b = r.uniform(.025,.055); W.add([ell((HX+math.cos(a)*q,.035,HZ+math.sin(a)*q), b*1.2,b*.8,b)], ('#b08464','#d8b490','#c8c0b8')[k%3], res=.4)
ho(); W.mark('ho', HX, -.335, HZ)
# đống đất mới xúc và cái xẻng, cây con chờ trồng
W.clay([([ell((0,.05,0), .33,.17,.24), ell((.17,.04,.06), .18,.11,.15), ell((-.16,.05,.03), .19,.12,.16)], lambda P, n: mix('#a87a58', '#d0a47c', ss(n[:,1]+nz3(P,12)*.5, -.2, .9)))], (-.42, 0, -2.16), voxel=.025, tris=420); W.block(-.42, -2.16, .32, .22); W.clear(-.8,-.05,-2.45,-1.9)
W.add([cap((-.30,.12,-2.18), (-.14,.98,-2.30), .020)], '#d8a878', 'wood', res=.4); W.add([cap((-.22,1.0,-2.31), (-.05,.98,-2.31), .022)], RED, res=.4)
W.sack(.20, -2.42, .24); W.block(.20, -2.42, .15); W.add([cap((.20,.24,-2.42), (.21,.74,-2.42), .016,.010)], '#a8785c', res=.35); W.add([ell((.21+dx,.62+dy,-2.40+dz), .085,.055,.05,(0,0,r)) for dx, dy, dz, r in ((-.09,.02,0,-25),(.10,.06,.02,25),(-.05,.15,.03,-40),(.07,.18,0,35),(.0,.06,.05,0))], lambda P, n: mix('#4f9c50', '#b4e070', ss(n[:,1], -.3, .9)), 'foliage', res=.32)
# hàng rào có cành cây và cuộn dây
W.fence(1.05, -2.45, 5.0, -2.45, 'rail', '#c89c78'); W.fence(-6.4, -2.9, -3.1, -2.9, 'rail', '#c89c78'); W.mark('rao', 1.75, 0, -2.30); W.mark('coc', 2.86, .66, -2.37); W.block(1.75, -2.30, .12); W.add([cap((2.86,.66,-2.42), (2.86,.68,-2.24), .016)], '#8e6656', res=.4); W.box((2.86,.42,-2.43), (.09,.84,.07), '#b8845c', 'wood')
# ghế gỗ dài để ghép cành với dây
W.box((1.50,.215,-.98), (1.16,.05,.32), '#dcae7c', 'wood'); [W.add([cyl((1.50+s*.42,.0,-.98), (1.50+s*.42,.195,-.98), .10, n=14)], '#a87050', 'wood', res=.45) for s in (-1,1)]; W.block(1.50, -.98, .58, .17); W.clear(.87, 2.12, -1.2, -.78); W.mark('ghe', 1.50, .241, -.98)
# vườn ngô, hướng dương, bí ngô, kiện rơm, chậu hoa
for k in range(11): bap(1.35+.36*k, -3.25-.42*(k%2), 1.22+.12*((k*5)%3), k)
for k, (x, z) in enumerate(((-3.35,-3.35),(-2.9,-3.6),(-3.75,-3.65),(-2.5,-3.3),(.65,-3.2))): huong(x, z, 1.15+.14*(k%3), .16)
kien_rom(-3.55, 0, -1.75, yaw=8); kien_rom(-3.95, 0, -1.25, yaw=-12) if 0 else None; kien_rom(-3.5, .38, -1.78, .66, .34, .38, yaw=-10); kien_rom(-4.5, 0, -1.95, yaw=-6)
W.barrel(-2.85, -2.35, .24, .56, '#4a88a6'); W.add([cyl((-2.85,.555,-2.35), (-2.85,.57,-2.35), .19, n=16)], '#7cc4dc', res=.5)
for x, z, r in ((3.0,-1.55,.21),(3.42,-1.78,.17),(3.28,-1.28,.13)): W.add([ell((x+math.cos(a)*r*.45,r*.72,z+math.sin(a)*r*.45), r*.62,r*.72,r*.62) for a in np.arange(0,6.2,.9)], lambda P, n: mix('#e8843c', '#ffb868', ss(n[:,1], -.2, .9)), res=.3); W.cyl((x,r*1.35,z), .022, r*.4, '#6c9c4c'); W.block(x, z, r)
ga(-2.75, -.95, 25); ga(-3.35, -.72, 160, '#e8a060'); ga(2.35, -1.62, 200, '#fff6e8') if 0 else None
pt(W, 4.0, -.95, .17, .28, '#4a88a6', fl='#ffd85a'); shr(W, -4.9, -.95, .42, fl='#fff0b0'); shr(W, 4.6, -1.35, .46, fl='#9cc4f0'); W.house(.2, -8.6, w=3.0, d=2.6, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#fff0cc'), roof=('tiles', '#e88a70')); W.window(-.5, 1.1, -8.6, .7, .7, shutters='#3f8fa8'); W.door(.9, -8.6, .8, 1.7, BL)
tao(-6.0, -4.0, 1.15, 14, 5); W.tree(5.6, -4.6, 1.2); W.tree(.4, -5.2, .8); W.fence(4.9, -5.5, 7.4, -5.5, 'picket')
# ═════ b · sân sau nhà Na
W.zone('b')
W.house(-1.3, -5.2, w=4.6, d=2.8, wh=2.25, rh=3.7, axis='x', wall=('clapboard', '#fff0c4'), roof=('tiles', '#5fa0b0'), ridge='#3f7f92', chimney=(1.3,-.6))
for x in (-2.9, .35): W.window(x, 1.3, -5.2, .8, .95, shutters='#e0705a'); W.flowerbox(x, .78, -5.08, .95)
W.door(-1.25, -5.2, .95, 1.95, BL); W.steps(-1.25, -4.98, 1.3, 2); W.awning(-1.25, 2.28, -5.15, 1.7, .7, c0='#4a94b0'); W.sign('Nhà Na', (.35, 2.02, -5.06), .82, .24, bg='#e0705a')
W.paving(-2.6, 2.4, -2.9, -.75, 'paving', '#f4e2c8'); W.paving(-1.75, -.75, -4.6, -2.9, 'paving', '#f4e2c8')
# bàn hộp bánh: khăn ca rô, bình sữa, cốc, rổ táo
TX, TZ = .05, -1.52
W.table(TX, TZ, 1.36, .60, .42, id='banbanh', col='#d8a878'); W.box((TX,.432,TZ), (1.40,.018,.64), '#fff6ea')
for k in range(7):
    for j in range(3):
        if (k+j) % 2 == 0: W.box((TX-.60+.20*k,.4425,TZ-.21+.21*j), (.20,.004,.21), '#5fa6bc', r=.001)
W.add([box((TX+dx,.36,TZ+.325), .034,.065,.006,.004) for dx in np.arange(-.64,.66,.16)], '#5fa6bc', res=.4); W.mark('bb', TX, .446, TZ)
jug(W, TX-.57, .444, TZ-.18, 1.25, '#fff4e0'); [W.add([cyl((TX-.60+.13*k,.444,TZ+.12), (TX-.60+.13*k,.525,TZ+.12), .036, .043)], c, res=.4) for k, c in enumerate((RED, YE))]
wbasket(W, 1.35, -1.02, .19, .17, '#d8a868', fill='#e8483c'); W.block(1.35, -1.02, .2)
W.box((TX-.28,.10,TZ-.60), (.70,.20,.42), '#4a88a6', 'wood'); W.deck(TX-.66, TX+.10, TZ-.84, TZ-.36, .20)
stool(W, -1.75, -.95, '#e0705a', .30); W.block(-1.75, -.95, .16)
tao(3.05, -3.1, 1.25, 20, 9); W.bench(3.0, -2.0, 1.2, '#4a90b0'); [W.box((3.9+.62*k,.42,-1.75-.18*k), (.46,.40,.38), c) for k, c in enumerate(('#ffd45c','#7cc0cc'))]; [W.box((3.9+.62*k,.66,-1.75-.18*k), (.54,.07,.46), CR) for k in range(2)]; [W.box((3.9+.62*k,.10,-1.75-.18*k), (.34,.20,.30), '#a87050', 'wood') for k in range(2)]; [W.box((3.9+.62*k,.32,-1.555-.18*k), (.22,.035,.02), '#6c5a58') for k in range(2)]; [W.block(3.9+.62*k, -1.75-.18*k, .26, .22) for k in range(2)]
# dây phơi chăn
for x in (-5.0, -2.75): W.add([cap((x,0,-3.05), (x,1.75,-3.05), .045), cap((x-.22,1.66,-3.05), (x+.22,1.66,-3.05), .03)], '#b8845c', 'wood', res=.45); W.block(x, -3.05, .1)
W.add([cap((-5.0,1.66,-3.05), (-2.75,1.66,-3.05), .010)], CR, res=.3)
for x, w, c0, c1 in ((-4.45,.72,'#f29a8c','#fff2dc'), (-3.62,.78,'#5fa6bc','#fff4dc')):
    for i in range(4):
        for j in range(4): W.box((x-w/2+w/8+w/4*i,1.62-.115-.23*j,-3.04+.02*math.sin(i*1.4)), (w/4,.23,.025), c0 if (i+j)%2 else c1)
W.water(3.9, 6.6, -5.6, -4.3, -.10, .9)      # ao vịt
for x, z, c in ((4.7,-4.65,CR),(5.4,-4.9,'#ffe08a')): W.add([ell((x,-.02,z), .17,.10,.11), ball((x+.13,.13,z), .068)], c, res=.35); W.add([ell((x+.21,.12,z), .045,.016,.03)], '#f0983c', res=.4)
reeds(W, 4.0, -4.35, 6, .6) ; W.fence(-6.6, -3.9, -4.4, -3.9, 'picket'); W.fence(1.6, -4.2, 3.6, -4.2, 'picket')
for k, (x, z) in enumerate(((1.9,-4.6),(2.35,-4.75),(-5.6,-4.3))): huong(x, z, 1.2+.12*(k%2), .16)
pt(W, -2.55, -1.55, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, 2.15, -1.05, .17, .28, '#e0895c', fl='#fff0b0') if 0 else None; shr(W, -4.4, -1.15, .45, fl='#9cc4f0'); shr(W, 5.6, -1.0, .42, fl='#ffd0b0'); W.tree(-6.0, -5.4, 1.15); W.tree(6.6, -3.0, 1.1); ga(-3.3, -1.5, 20); W.bunting((-2.9,2.25,-4.95), (.8,2.25,-4.95), 11, .16)
# ═════ c · kho rơm mở cửa, xe bò
W.zone('c'); GX = 1.05
gia_sach(W, GX, -1.55, wood_=('#c08a60', '#8e6450'), kieu='go')
KX, KZ = -1.75, -2.75
W.room(KX, KZ, w=4.0, d=2.1, h=2.15, wall=('clapboard', '#ffc478'), floor=('dirt', '#ffffff'), roof=('shingle', '#5a8ea8'), rtype='none', posts='#d8604c', beam='#d8604c', side=.75, ridge='#3f7288', back_window=[(1.35,1.45,.6,.6)])
W.mesh([(KX-2.0,2.2,KZ+.02), (KX+2.0,2.2,KZ+.02), (KX+2.0,2.75,KZ-.30), (KX-2.0,2.75,KZ-.30)], [(0,1,2,3)], '#e0705a', 'trim', 'clapboard', flip_to=(0,0,1)) if 0 else None
W._rp = 'roofo'; W._roof(KX-2.0, KX+2.0, KZ, KZ-2.1, 2.30, 3.45, 'x', .34, 'shingle', '#5a8ea8', ridge='#3f7288', trimcol='#d8604c'); W._rp = 'roof'; W.sign('Kho Rơm', (KX, 1.84, KZ+.36), 1.10, .27, bg='#3c80a6')
for s in (-1, 1):      # hai cánh cửa đỏ mở ra hai bên
    x = KX+s*2.50; W.box((x,.98,KZ+.02), (.86,1.86,.06), '#e0705a', 'trim', 'clapboard'); W.box((x,1.88,KZ+.06), (.88,.08,.04), CR, 'trim'); W.box((x,.10,KZ+.06), (.88,.08,.04), CR, 'trim'); [W.box((x+q*.41,.98,KZ+.06), (.07,1.84,.04), CR, 'trim') for q in (-1,1)]; W.add(cap((x-.36,.18,KZ+.065), (x+.36,1.80,KZ+.065), .032), CR, 'trim'); W.block(x, KZ+.03, .45, .08)
for x, y, z, q in ((KX-1.45,.05,KZ-1.5,0),(KX-.68,.05,KZ-1.55,4),(KX+.10,.05,KZ-1.5,-3),(KX-1.1,.43,KZ-1.52,3),(KX-.32,.43,KZ-1.55,-5),(KX-.72,.81,KZ-1.55,0),(KX-1.5,.05,KZ-.85,8),(KX+1.35,.05,KZ-1.4,90)): kien_rom(x, y, z, yaw=q, chan=False)
W.clay([([ell((-1.05,.0,-.05), 1.0,1.50,.34), ell((-.1,.0,0), .85,1.05,.36), ell((.95,.0,-.05), .95,1.40,.32), ell((-1.6,.0,.05), .5,.9,.34)], rom('#ffde70', '#f4b444'))], (KX, .05, KZ-1.72), voxel=.06, tris=900); W.block(KX-.7, KZ-1.5, 1.2, .3); W.block(KX-1.5, KZ-.85, .38, .23); W.block(KX+1.35, KZ-1.4, .24, .38)
W.box((KX,1.62,KZ-1.70), (3.8,.06,.70), '#c89468', 'wood'); [kien_rom(KX-1.3+.86*k, 1.65, KZ-1.70, .7, .36, .40, chan=False) for k in range(4)]
W.add([cap((KX+.95,.05,KZ-1.85), (KX+.78,1.35,KZ-1.98), .020)], '#d8a878', 'wood', res=.4); W.add([cap((KX+.78+dx,1.35,KZ-1.98), (KX+.75+dx*1.2,1.60,KZ-2.0), .010) for dx in (-.08,0,.08)]+[cap((KX+.70,1.35,KZ-1.98), (KX+.86,1.35,KZ-1.98), .013)], '#5a7c94', res=.35)
W.lantern(KX-1.0, 1.78, KZ-.05, .10, '#f2b84c'); W.lantern(KX+1.0, 1.78, KZ-.05, .10, '#f2b84c')
# xe bò chở rơm và con bò
CX, CZ = 6.1, -2.45
W.box((CX,.62,CZ), (1.5,.07,.74), '#d8a878', 'wood'); [W.box((CX,.82,CZ+s*.36), (1.5,.06,.05), '#c08a60', 'wood') for s in (-1,1)]; W.add([cap((CX-.68+.34*k,.62,CZ+s*.36), (CX-.70+.35*k,.98,CZ+s*.40), .022) for k in range(5) for s in (-1,1)], '#c08a60', 'wood', res=.35); W.add([cap((CX-.72,.60,CZ+s*.25), (CX-1.45,.48,CZ+s*.22), .032,.026) for s in (-1,1)], '#c08a60', 'wood', res=.4)
banhxe((CX+.12,.40,CZ+.46), .37, col='#4a88a6'); W.cyl((CX+.12,.40,CZ-.44), .03, .02, '#4a88a6'); W.clay([([ell((0,.18,0), .68,.32,.36), ell((-.25,.32,.02), .38,.24,.30), ell((.28,.34,-.02), .36,.22,.30)], rom())], (CX, .66, CZ), voxel=.045, tris=560); W.block(CX, CZ, .85, .5); W.clear(CX-1.5, CX+.8, CZ-.5, CZ+.5)
bo(4.40, -2.45, 176, .95)
W.cyl((4.0,0,-7.2), .82, 3.0, '#ffd488', prof='architecture', tex='plaster'); W.add([ell((4.0,3.0,-7.2), .86,.72,.86)], BL, 'trim', res=.6); W.cyl((5.7,0,-7.6), .66, 2.3, '#ffd488', prof='architecture', tex='plaster'); W.add([ell((5.7,2.3,-7.6), .70,.58,.70)], TE, 'trim', res=.6)
W.fence(2.6, -4.3, 7.2, -4.3, 'rail', '#c89c78'); W.fence(-7.0, -3.6, -5.0, -3.6, 'rail', '#c89c78'); [bap(2.7+.42*k, -4.9-.4*(k%2), 1.25, k) for k in range(3)]; [huong(x, z, 1.15, .16) for x, z in ((-5.2,-3.1),(-5.65,-3.3))]
W.barrel(-4.95, -2.2, .24, .56, '#4a88a6') if 0 else W.barrel(-5.1, -1.9, .24, .56, '#4a88a6'); kien_rom(-4.4, 0, -1.55, yaw=14); W.tree(-6.6, -4.8, 1.2); tao(1.9, -6.2, 1.1, 14, 3); W.tree(7.2, -5.6, 1.15); shr(W, 6.4, -1.3, .45, fl='#fff0b0')
W.zone('all', 0); forest_dry(W, .85, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
