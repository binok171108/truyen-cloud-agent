# Chương 3 · Nước đến chân mới nhảy.  a: bờ đá hồ sao ước: cầu đá cong, liễu rủ, sen, thủy đình (x -12) · b: góc học buổi tối trong nhà ven hồ (x 0) · c: bến thuyền giấy và đèn hoa đăng (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch03', zones=dict(a=-12, b=0, c=12), theme='spring', seed=33, path='paving', theme_over=dict(leaf=['#c8648c', '#ee94b4', '#fcbccc', '#ffe4ea'], flowers=dict(pink=1.0, daisy=1.3, blue=1.0, butter=.8)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
def sen(x, y, z, s=1.0, fl='#f58ab4', n=5, seed=1):      # khóm sen: lá tròn khuyết, một hai bông
    r = np.random.default_rng(seed)
    for k in range(n):
        a = k*2.4+seed; d = .0 if k == 0 else r.uniform(.28,.62)*s; q = r.uniform(.17,.27)*s; X, Z = x+d*math.cos(a), z+d*math.sin(a)*.8; m = 9; g = r.uniform(0,6)
        V_ = [(X,y+.006,Z)]+[(X+q*math.cos(g+i*5.7/m), y+.022, Z+q*math.sin(g+i*5.7/m)*.92) for i in range(m+1)]
        W.mesh(V_, [(0,i+1,i+2) for i in range(m)], lambda P, nn: mix('#7cc86c', '#3f9c6c', ss(nz3(P,9), -.5, .8)), 'foliage', flip_to=(0,1,0), bake=False, smooth_=True)
    for k in range(1 if n < 5 else 2):
        X, Z, Y = x+(.12-.42*k)*s, z+(.20-.30*k)*s, y+(.17+.10*k)*s; W.cyl((X,y-.05,Z), .012, Y-y+.05, '#5aa45c', prof='foliage')
        W.add([ell((X+.058*s*math.cos(a), Y+.055*s, Z+.058*s*math.sin(a)), .034*s, .075*s, .020*s, (0,-math.degrees(a)+90,0)) for a in np.arange(0,6.2,1.05)]+[ell((X,Y+.07*s,Z), .040*s,.070*s,.040*s)], lambda P, nn: mix(fl, '#fff0f4', ss(P[:,1]-Y, .13*s, .02*s)), res=.20); W.add([ell((X,Y+.115*s,Z), .022*s)], '#ffd45c', res=.2)
def lieu(x, z, s=1.0, seed=2, side=-1):      # liễu rủ: tán xanh ngọc, dây lá thả xuống nước
    y = W.h(W.x0+x, z); r = np.random.default_rng(seed)
    W.add([cap((x,y-.1,z), (x+side*.10*s,y+1.1*s,z), .19*s,.14*s), cap((x+side*.10*s,y+1.05*s,z), (x+side*.55*s,y+1.95*s,z+.05), .13*s,.07*s), cap((x+side*.08*s,y+1.1*s,z), (x-side*.45*s,y+1.95*s,z-.1), .11*s,.06*s)], lambda P, n: mix('#7c6474', '#b89880', ss(n[:,0]*-.5+n[:,2]*.5, -.3, .8)), 'wood', res=.5)
    B_ = [(side*.55,2.15,.0,.62), (-side*.45,2.2,-.1,.60), (.05,2.5,-.05,.66), (side*1.05,2.0,.05,.42), (-side*.95,2.0,0,.40)]
    W.add([ell((x+a*s,y+b*s,z+c*s), q*s, q*.62*s, q*.75*s) for a, b, c, q in B_], lambda P, n: mix('#3c8c74', '#b4dc74', ss(n[:,1]*.7+n[:,2]*.3+nz3(P,4)*.5, -.5, .9)), 'foliage', res=.45, bake=False)
    V_, F_ = [], []
    for k in range(46):
        a, b, c, q = B_[k % 5]; u = r.uniform(-1,1); X, Z = x+(a+u*q*.95)*s, z+(c+r.uniform(-.2,.75)*q)*s; Y = y+(b-.25*q)*s; L = r.uniform(.75,1.35)*s*(1.0-.25*abs(u)); g = r.uniform(-.08,.08)
        for i in range(7):
            t = i/7; t2 = t+.17; w = .034*s*(1-.45*t); sx = (1 if i % 2 else -1); m0 = (X+g*t*t, Y-L*t, Z); p = len(V_)
            V_ += [m0, (m0[0]+sx*w*1.9, m0[1]-.045*s, Z+.012), (X+g*t2*t2+sx*w*.3, Y-L*t2, Z), (m0[0]-w*.35, m0[1]-.06*s, Z)]; F_ += [(p,p+1,p+2,p+3)]
    W._two(V_, F_, lambda P, n: mix('#4a9c70', '#c0e27c', ss(nz3(P,5)+(P[:,1]-y-1.0)*.4, -.6, .9))); W.block(x, z, .24*s); W.clear(x-.3, x+.3, z-.3, z+.3)
def den_da(x, z, s=1.0, y=None):      # đèn đá sân vườn
    y = W._floor(x, z) if y is None else y; c = lambda P, n: mix('#9aa8bc', '#e4e4dc', ss(n[:,1]*.5+n[:,2]*.5+nz3(P,8)*.3, -.5, .9))
    W.add([cyl((x,y,z), (x,y+.09*s,z), .17*s,.14*s, n=6), cyl((x,y+.08*s,z), (x,y+.42*s,z), .065*s,.055*s), cyl((x,y+.42*s,z), (x,y+.50*s,z), .09*s,.16*s, n=6), cyl((x,y+.72*s,z), (x,y+.86*s,z), .24*s,.05*s, n=6), ell((x,y+.90*s,z), .045*s)]+[cap((x+.10*s*math.cos(a),y+.5*s,z+.10*s*math.sin(a)), (x+.10*s*math.cos(a),y+.73*s,z+.10*s*math.sin(a)), .020*s) for a in np.arange(.5,6.5,1.571)], c, 'stone', res=.36); W.add([ell((x,y+.61*s,z), .078*s,.10*s,.078*s)], '#ffe09a', res=.3); W.add([ell((x,y+.61*s,z), .080*s,.102*s,.080*s)], '#ffd27a', 'glow', res=.3)
    if y > -.02: W.block(x, z, .17*s); W.clear(x-.2, x+.2, z-.2, z+.2)
def vit(x, y, z, s=1.0, yaw=0, c='#e8a04c', d='#3f8fa8'):      # vịt bơi
    W.add([ell((0,.05,0), .15,.085,.095), cap((-.12,.08,0), (-.19,.15,0), .035,.012)], c, at=(x,y,z), yaw=yaw, scale=s, res=.4); W.add([ell((.02,.09,s_*.07), .085,.045,.03) for s_ in (-1,1)], '#fff4e0', at=(x,y,z), yaw=yaw, scale=s, res=.35); W.add([cap((.10,.09,0), (.13,.18,0), .035,.03), ell((.14,.215,0), .055)], d, at=(x,y,z), yaw=yaw, scale=s, res=.35); W.add([ell((.20,.205,0), .035,.013,.022)], '#ffc24c', at=(x,y,z), yaw=yaw, scale=s, res=.3); W.add([ball((.165,.232,s_*.042), .009) for s_ in (-1,1)], '#2c2838', at=(x,y,z), yaw=yaw, scale=s, res=.2)
def dinh(x, z, y, s=1.0, tuong='#fff0dc', mai='#6c84c8', cot='#d8604c'):      # thủy đình trên hồ
    W.box((x,y+.10*s,z), (2.5*s,.22*s,1.9*s), '#dcd8d4', 'stone'); [W.cyl((x+a*1.02*s,y+.2*s,z+b*.72*s), .06*s, 1.35*s, cot, prof='trim') for a in (-1,1) for b in (-1,1)]; [W.cyl((x+a*.34*s,y+.2*s,z+.72*s), .045*s, 1.35*s, cot, prof='trim') for a in (-1,1)]
    W.box((x,y+1.58*s,z+.72*s), (2.2*s,.14*s,.12*s), tuong, 'trim'); W.box((x,y+1.58*s,z-.72*s), (2.2*s,.14*s,.12*s), tuong, 'trim'); W._roof(x-1.25*s, x+1.25*s, z+.95*s, z-.95*s, y+1.62*s, y+2.35*s, 'x', .28*s, 'curvedtile', mai, curve_=.8, ridge='#4f62a4'); W.add([ell((x,y+2.45*s,z), .10*s)], YE, res=.3)
    for a in (-1, 1): W.box((x+a*.68*s,y+.52*s,z+.74*s), (.62*s,.05*s,.04*s), CR, 'trim'); W.box((x+a*.68*s,y+.36*s,z+.74*s), (.62*s,.03*s,.03*s), CR, 'trim'); W.lantern(x+a*.68*s, y+1.32*s, z+.76*s, .10*s)
def thuyen(x, y, z, s, col, yaw=0):      # thuyền giấy gấp
    c, n_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); T = lambda p: (x+(p[0]*c+p[2]*n_)*s, y+p[1]*s, z+(-p[0]*n_+p[2]*c)*s); L, H = .5, .26
    for sz in (1, -1):
        q = [T(p) for p in ((-L,H,0), (-.26,0,0), (.26,0,0), (L,H,0), (.16,.20,sz*.17), (-.16,.20,sz*.17), (0,.52,0))]
        for F_, k in (((0,1,5),.0), ((1,2,4,5),.25), ((2,3,4),.1), ((5,4,6),.5)):
            W.mesh([q[i] for i in F_], [tuple(range(len(F_)))], lambda P, m, k=k: mix(col, '#ffffff', np.full(len(P), .25+k)), 'prop', bake=False, flip_to=(n_*sz,.35,c*sz)); W.mesh([q[i] for i in F_], [tuple(range(len(F_)))][::1], col, 'prop', bake=False, flip_to=(-n_*sz,-.35,-c*sz))
def hoadang(x, y, z, s=1.0, col='#f58ab4'):      # đèn hoa đăng hình sen thả trên nước
    W.add([ell((x+.10*s*math.cos(a), y+.055*s, z+.10*s*math.sin(a)), .050*s,.070*s,.026*s, (0,-math.degrees(a)+90,0)) for a in np.arange(0,6.2,.9)]+[cyl((x,y,z), (x,y+.03*s,z), .12*s, n=12)], lambda P, n: mix(col, '#fff4ec', ss(P[:,1]-y, .02*s, .13*s)), res=.18); W.add([cyl((x,y+.03*s,z), (x,y+.15*s,z), .05*s, n=10)], '#ffe7a8', res=.3); W.add([cyl((x,y+.03*s,z), (x,y+.152*s,z), .052*s, n=10), ell((x,y+.18*s,z), .022*s,.045*s,.022*s)], '#ffd070', 'glow', res=.3)
def tuong_da(x0, x1, z, seed=1):      # hàng đá viền mép bờ
    r = np.random.default_rng(seed); x = x0
    while x < x1:
        w = min(r.uniform(.42,.72), x1-x+.1); W.box((x+w/2, -.16+r.uniform(0,.012), z+r.uniform(-.02,.02)), (w-.02,.42,.30), ('#d4d4d8','#e4dfd4','#c4ccd8')[r.integers(3)], 'stone', r=.035); x += w
# ═════ a · bờ đá hồ sao ước
W.zone('a')
W.water(-6.2, 6.0, -9.6, -4.1, y=-.10, shore=1.25)
W.paving(-3.7, 3.7, -2.72, -.22, 'paving', '#f4ecdc'); tuong_da(-3.8, 3.8, -2.84, 4)
# phiến đá phẳng của Tí, viên đá nhỏ đỡ hạt
SX, SZ = 1.72, -1.80
W.clay([([ell((0,.085,0), .98,.125,.58), ell((-.45,.075,.22), .55,.115,.36), ell((.42,.08,-.16), .60,.12,.42)], lambda P, n: mix(mix('#8c9cb4', '#e0e2e0', ss(n[:,1]*.8+n[:,2]*.4, -.4, .8)), '#b4c0d0', ss(nz3(P,5), .1, .8)*.5))], (SX, 0, SZ), voxel=.026, tris=1100, prof='stone'); W.deck(SX-.86, SX+.86, SZ-.42, SZ+.50, .20); W.clear(SX-1, SX+1, SZ-.6, SZ+.6)
W.add([ell((SX+a,q,SZ+b), rr,.035,rr*.7) for a,b,q,rr in ((-.86,.05,.08,.15),(-.70,-.28,.10,.12),(.80,.36,.07,.16),(.95,.10,.07,.12),(.30,.55,.05,.13))], lambda P, n: mix('#5c9c54', '#b4dc70', ss(n[:,1]+nz3(P,14)*.5, -.2, 1)), 'foliage', res=.4); bloom(W, [(SX-.86,.13,SZ+.08), (SX-.72,.14,SZ-.22), (SX+.82,.12,SZ+.42), (SX+.96,.12,SZ+.15), (SX+.28,.10,SZ+.60)], .040, '#ffffff')
cushion(W, SX+.62, .175, SZ-.34, '#f2b84c', .16); W.box((SX+.70,.235,SZ+.10), (.17,.06,.24), '#4f9ab0'); W.box((SX+.70,.285,SZ+.10), (.16,.045,.22), CO)
W.clay([(ell((0,.045,0), .15,.055,.12), lambda P, n: mix('#9cacc0', '#eceae4', ss(n[:,1], -.3, .8)))], (.55,0,-.66), voxel=.012, tris=260, prof='stone'); W.mark('dahat', .55, .098, -.66); W.block(.55, -.66, .15)
# bảng ba ngày bằng gỗ và ghế đá kê thẻ việc
KX, KZ = -1.85, -2.05
W.add([cap((KX+s*.86,0,KZ+.02), (KX+s*.86,1.36,KZ), .038) for s in (-1,1)], '#a8745a', 'wood', res=.4); W.box((KX,.86,KZ-.02), (1.74,.80,.045), '#4a8ca4', 'wood'); W.box((KX,1.30,KZ), (1.86,.07,.09), '#e8b878', 'wood'); W.box((KX,.44,KZ+.02), (1.86,.07,.13), '#e8b878', 'wood')
W._roof(KX-.98, KX+.98, KZ+.16, KZ-.20, 1.42, 1.62, 'x', .06, 'curvedtile', '#e07c88', curve_=.3, ridge='#b8506c')
for k in range(3):
    X = KX+(k-1)*.54; W.box((X,.755,KZ+.012), (.46,.50,.02), '#fff4dc'); W.box((X,.755,KZ+.026), (.38,.36,.012), '#e8dcc0'); W.sign(f'Ngày {k+1}', (X,1.135,KZ+.055), .40, .17, bg=('#e8705c','#e09a3c','#4a9a6c')[k]); W.mark(f'ngay{k+1}', X, .592, KZ+.056)
W.block(KX, KZ, .95, .14); W.clear(KX-1, KX+1, KZ-.2, KZ+.3)
W.box((KX,.23,KZ+.92), (1.62,.08,.30), '#e4e0d8', 'stone', r=.03); [W.box((KX+s*.58,.095,KZ+.92), (.20,.19,.24), '#b8c4d0', 'stone') for s in (-1,1)]; W.block(KX, KZ+.92, .81, .15); W.mark('ghethe', KX, .272, KZ+.92)
# cầu đá cong bắc ra thủy đình
BX, BZ, R_ = -2.35, -5.1, 2.15; up = lambda x: -.05+.98*math.sqrt(max(0, 1-(x/2.75)**2)); lo = lambda x: -.35+.86*math.sqrt(max(0, 1-(x/1.15)**2))
xs = np.linspace(-2.6, 2.6, 23); V_ = [(BX+x, up(x), BZ+z) for z in (.42,-.42) for x in xs]; n = len(xs)
W.mesh(V_, [(i,i+1,n+i+1,n+i) for i in range(n-1)], '#efe6d8', 'stone', 'paving', flip_to=(0,1,0))
for z, f in ((.42,1), (-.42,-1)):
    V2, F2 = [], []
    for i, x in enumerate(xs): V2 += [(BX+x, up(x), BZ+z), (BX+x, (lo(x) if abs(x) < 1.15 else -.6), BZ+z)]
    for i in range(n-1): F2.append((2*i,2*i+1,2*i+3,2*i+2))
    W.mesh(V2, F2, '#e8dccc', 'stone', 'stonewall', flip_to=(0,0,f))
    W.add(tube([(BX+x, up(x)+.02, BZ+z*1.06) for x in xs[::2]], .035), '#fff6e8', 'stone', res=.3); W.add(tube([(BX+x, up(x)+.40, BZ+z*1.04) for x in xs[::2]], .036), '#fff6e8', 'stone', res=.3)
    for x in np.linspace(-2.4, 2.4, 7): W.box((BX+x, up(x)+.20, BZ+z*1.04), (.09,.42,.09), '#f4ecdf', 'stone'); W.add([ell((BX+x, up(x)+.47, BZ+z*1.04), .058)], CO if f > 0 else '#f4ecdf', res=.3)
W.add(tube([(BX+1.17*math.cos(a), -.35+.88*math.sin(a), BZ+.44) for a in np.linspace(.32,math.pi-.32,13)], .045), '#fff6e8', 'stone', res=.3)
dinh(2.0, -9.0, -.08, 1.25); W.house(-5.6, -11.5, w=3.4, d=2.6, wh=1.9, rh=3.2, axis='x', wall=('plaster', '#fbe6e0'), roof=('curvedtile', '#6c9cc0'), curve_=.6); W.window(-5.6, 1.1, -11.5, .8, .8, shutters='#458a88')
lieu(3.75, -3.35, 1.28, 2, -1); lieu(-5.4, -3.2, 1.05, 7, 1); den_da(-3.35, -2.45, 1.15); den_da(3.05, -2.52, .95)
for q in ((.2,-3.75,1.0,'#f58ab4',5,1), (1.6,-4.6,1.15,'#fff0f4',5,2), (-.5,-6.4,1.2,'#f58ab4',5,3), (3.3,-5.6,1.2,'#f7a0c0',5,4), (-3.7,-3.8,.9,'#fff0f4',5,5), (-5.4,-5.6,1.2,'#f58ab4',5,8), (2.5,-3.55,.8,'#f58ab4',3,9)): sen(q[0], -.085, *q[1:])
vit(.95, -.10, -5.5, 1.3, 20); vit(1.75, -.10, -6.2, 1.15, 160, '#f4e4c4', '#f4e4c4'); vit(-.55, -.10, -4.5, 1.0, -20, '#ffd45c', '#ffd45c')
reeds(W, 4.75, -3.2, 10, .8, -.1); reeds(W, -4.3, -3.25, 9, .7, -.1); reeds(W, .95, -3.15, 5, .42, -.1)
W.rock(-4.35, -2.4, .28); W.rock(4.35, -2.1, .30); W.rock(-3.9, -3.4, .22)
pt(W, 3.35, -.62, .2, .3, '#4a88a6', fl='#ffd85a'); pt(W, -3.45, -.62, .2, .3, '#3f8fa8', fl='#f29eb6'); shr(W, -4.7, -1.1, .44, fl='#fff0b0'); shr(W, 4.6, -1.0, .46, fl='#f8c0d0')
for x, z, c in ((-3.78,-2.75,YE), (.10,-2.90,'#f58ab4')):      # cọc đèn sao ước
    W.cyl((x,-.1,z), .032, 1.62, '#4f7a8c', prof='wood'); W.add([cap((x,1.50,z), (x+.26,1.50,z), .018)], '#4f7a8c', res=.3); W.add([cyl((x+.24,1.38,z), (x+.24,1.5,z), .006)], CR, res=.2); W.add(extr(star(.17,.082), .07, (x+.24,1.24,z+.01)), c, res=.4); W.add(extr(star(.172,.084), .072, (x+.24,1.24,z+.01)), '#ffd070', 'glow', res=.4); W.block(x, z, .06)
# ═════ b · góc học buổi tối trong nhà ven hồ
W.zone('b'); RZ, RD, RW = -.42, 2.75, 5.4; ZB = RZ-RD+.04
W.room(0, RZ, w=RW, d=RD, h=2.04, wall=('plaster', '#ffe8bc'), floor=('planks', '#ffffff'), roof=('curvedtile', '#8a8cd0'), rtype='gable', rh=2.8, side=.6, beam=CR, curve_=.45, ridge='#5c5ca8')
# cửa sổ tròn nhìn ra trăng
MX, MY = .95, 1.38; W.add([cyl((MX,MY,ZB+.005), (MX,MY,ZB+.02), .52, n=30)], '#4a6cb4', 'prop', res=.7, bake=False); W.add([cyl((MX+.16,MY+.16,ZB+.02), (MX+.16,MY+.16,ZB+.032), .15, n=20)], '#fff2c0', res=.6, bake=False); W.add([cyl((MX+.16,MY+.16,ZB+.022), (MX+.16,MY+.16,ZB+.036), .152, n=20)], '#fff0b0', 'glow', res=.6); W.add([extr(star(r_,r_*.45), .014, (MX+a,MY+b,ZB+.028)) for a, b, r_ in ((-.25,.22,.035), (-.10,.02,.025), (-.34,-.02,.022), (.33,-.10,.028))], '#fff0b0', 'glow', res=.4)
W.add([ell((MX-.18,MY-.44,ZB+.03), .30,.12,.012), ell((MX+.24,MY-.42,ZB+.03), .24,.10,.012)], '#3c6c94', res=.4); W.add(ring((MX,MY,ZB+.04), .54, .045, axis='z', n=30), '#a8684c', 'wood', res=.4); W.box((MX,MY,ZB+.05), (.030,1.02,.03), '#a8684c', 'wood'); W.box((MX,MY-.12,ZB+.05), (1.02,.030,.03), '#a8684c', 'wood')
# bàn học dưới cửa sổ
W.table(MX, ZB+.36, 1.35, .50, .56, id='banhoc', col='#e8bc88'); books(W, 0,0,0) if 0 else W.books(MX-.42, .612, ZB+.30, 5, .75); W.add(lathe([(.045,0), (.055,.12), (.045,.12), (.04,.02)], (MX+.30,.612,ZB+.32)), CO, res=.4); W.add([cap((MX+.30+a*.02,.66,ZB+.32), (MX+.30+a*.05,.84,ZB+.32+b*.02), .009) for a, b in ((-1,0),(1,1),(0,-1))], YE, res=.3)
W.add([cyl((MX+.52,.612,ZB+.34), (MX+.52,.632,ZB+.34), .075), cap((MX+.52,.63,ZB+.34), (MX+.58,.86,ZB+.34), .012), cap((MX+.58,.86,ZB+.34), (MX+.46,.96,ZB+.36), .011)], BL, res=.4); W.add([cyl((MX+.40,.90,ZB+.38), (MX+.47,.99,ZB+.36), .095,.03)], BL, res=.4); W.add([ell((MX+.405,.895,ZB+.38), .06,.035,.06)], '#ffe6a0', 'glow', res=.3)
stool(W, MX+.10, ZB+.86, '#4a88a6', .34); W.obs.pop() if 0 else W.block(MX+.10, ZB+.86, .16)
# giường nhỏ, kệ sách, tranh, bảng ghi nhớ
GX = -1.92; W.box((GX,.20,ZB+.52), (1.36,.22,.94), '#c89470', 'wood'); W.box((GX,.36,ZB+.52), (1.30,.14,.90), CR, r=.05); W.box((GX+.20,.42,ZB+.53), (.92,.10,.93), '#5c94c0', r=.04); [W.box((GX-.16+.24*k,.474,ZB+.53), (.07,.012,.935), '#ffe08c') for k in range(4)]; W.box((GX-.48,.48,ZB+.50), (.28,.12,.50), '#ffd0d8', r=.05); W.box((GX-.70,.52,ZB+.52), (.07,.72,.98), '#b87c5c', 'wood', r=.03); W.block(GX, ZB+.52, .70, .50)
W.wallshelf(GX+.05, 1.16, ZB, 1.15, 'mix'); W.picture(GX-.28, 1.66, ZB, .44, .32, 'boat'); W.picture(GX+.36, 1.66, ZB, .44, .32, 'star'); W.shelf(2.28, ZB+.18, .72, 1.55, .30, 4, fill='books', col='#d8a878'); vaseL(W, 2.28, 1.60, ZB+.18, '#5fa6b8', '#f58ab4', .9)
CX_ = -.42; W.box((CX_,1.36,ZB+.02), (.86,.66,.04), '#b87c5c', 'wood'); W.box((CX_,1.36,ZB+.045), (.78,.58,.02), '#f0d8ac')      # bảng ghim lịch ba ngày
for k in range(3): W.box((CX_-.25+.25*k,1.34,ZB+.062), (.21,.26,.012), ('#ffd0cc','#ffe6b0','#cdeccc')[k]); W.box((CX_-.25+.25*k,1.44,ZB+.070), (.21,.055,.012), ('#e8705c','#e09a3c','#4a9a6c')[k]); W.add([cap((CX_-.29+.25*k,1.32,ZB+.074), (CX_-.255+.25*k,1.285,ZB+.074), .009), cap((CX_-.255+.25*k,1.285,ZB+.074), (CX_-.20+.25*k,1.375,ZB+.074), .009)], '#4a9a6c', res=.25)
clockL(W, .16, 1.76, ZB, .13); [W.lantern(x, 1.70, RZ-.35, .11, c) for x, c in ((-1.75,'#f27a6a'), (1.75,'#f2b84c'))]; W.add([cyl((x,1.80,RZ-.35), (x,2.04,RZ-.35), .006) for x in (-1.75,1.75)], CR, res=.2)
W.rug(0, -1.24, 3.0, 1.35, '#f29aa8', '#fff2dc', '#5a9cb4')
W.box((0,.345,-1.22), (1.62,.05,.56), '#e8bc88', 'wood'); [W.box((s*.68,.185,-1.22+t*.19), (.08,.27,.08), BR, 'wood') for s in (-1,1) for t in (-1,1)]; W.block(0, -1.22, .81, .28); W.mark("bansoan", 0, .371, -1.22)
W.box((0,.13,-2.06), (.66,.18,.46), '#4a88a6', 'wood'); W.deck(-.34, .34, -2.30, -1.82, .22)      # bục cho Lịch Nhỏ
wbasket(W, 2.25, -1.55, .19, .24, '#d8a868', fill='#8cc8dc'); W.block(2.25, -1.55, .2)
den_da(-3.35, -.72, 1.0); den_da(3.35, -.72, 1.0); W.tree(-5.0, -3.5, 1.15); W.tree(5.0, -3.5, 1.2); W.tree(3.7, -5.4, 1.1); bam(W, -5.6, -2.3, 1.0, 5); shr(W, -4.6, -.95, .42, fl='#ffffff'); shr(W, 4.6, -.95, .45, fl='#fff0b0'); W.fence(3.3, -1.9, 5.8, -1.9, 'bamboo')
# ═════ c · bến thuyền giấy và đèn hoa đăng
W.zone('c'); GX = 1.05
W.water(-5.8, 6.4, -10.0, -4.35, y=-.10, shore=1.2)
W.paving(-4.4, 5.0, -3.02, -.24, 'paving', '#f2e8e4'); tuong_da(-4.5, 5.1, -3.14, 9)
gia_sach(W, GX, -1.55, wood_=('#b87c5c', '#8a5a4c'), kieu='da')
W.pier(-3.55, -2.15, -6.3, -2.95, .03)
for z in (-3.2, -4.6, -6.1):
    for x in (-3.55, -2.15): W.cyl((x,-.5,z), .055, 1.55, '#4f7a8c', prof='wood')
W.add([cap((x,.80,-3.2), (x,.80,-6.1), .018) for x in (-3.55,-2.15)], CR, res=.3); [W.lantern(x, 1.12, z, .11, c) for x, z, c in ((-3.55,-3.2,'#f27a6a'), (-2.15,-3.2,'#f2b84c'), (-3.55,-6.1,'#f2b84c'), (-2.15,-6.1,'#f27a6a'))]
thuyen(-1.15, -.12, -4.9, 1.5, '#f58ca0', 14); thuyen(2.15, -.12, -5.6, 2.0, '#f6f4ff', -12); thuyen(4.25, -.12, -5.2, 1.5, '#5cb0dc', 20); thuyen(.3, -.12, -7.6, 2.1, '#ffc850', -20); thuyen(5.6, -.12, -7.6, 1.8, '#7ccc98', 8); thuyen(-4.7, -.12, -5.4, 1.4, '#9c90e0', -8)
for i, (x, z) in enumerate(((.45,-4.1), (2.55,-4.25), (-1.45,-5.4), (.35,-6.2), (2.9,-6.2), (-4.4,-4.2), (4.9,-4.3), (3.5,-7.6), (-2.7,-7.7))): hoadang(x, -.09, z, 1.55, ('#f58ab4','#ffb070','#f7a0c0','#fff0d8')[i % 4])
for a, b, sd in (((-1.75,1.98,-3.05), (2.2,2.02,-3.1), 1), ((2.2,2.02,-3.1), (4.75,1.95,-3.05), 2)):
    pts = [tuple(a[i]+(b[i]-a[i])*t-(.24*math.sin(math.pi*t) if i == 1 else 0) for i in range(3)) for t in np.linspace(0,1,11)]; W.add(tube(pts, .010), '#5c6a94', res=.25)
    for k in range(1, 10, 2 if sd == 1 else 3): x, y, z = pts[k]; W.add(extr(star(.115,.056), .05, (x,y-.13,z)), ('#f58ab4','#ffd45c','#7cc8e4','#ff9c7c')[(k//2+sd) % 4], res=.35); W.add(extr(star(.117,.058), .052, (x,y-.13,z)), '#ffd070', 'glow', res=.35)
for x in (-1.75, 2.2, 4.75): W.cyl((x,-.1,-3.07), .035, 2.12, '#4f7a8c', prof='wood'); W.block(x, -3.07, .07)
dinh(3.4, -10.6, -.08, 1.35, mai='#e08894', cot='#4a8ca4'); W.house(-3.6, -12.2, w=3.6, d=2.6, wh=1.9, rh=3.2, axis='x', wall=('plaster', '#fff0d8'), roof=('curvedtile', '#8a8cd0'), curve_=.6); W.window(-4.3, 1.1, -12.2, .8, .8, glow=True); W.window(-2.9, 1.1, -12.2, .8, .8, glow=True)
lieu(5.35, -3.05, 1.15, 5, -1); den_da(4.05, -1.9, 1.05); den_da(-3.55, -1.55, 1.05); W.bench(-2.6, -2.55, 1.1, '#4a90b0', back=False); pt(W, 4.35, -.85, .2, .3, '#4a88a6', fl='#ffd85a'); shr(W, -4.9, -1.2, .44, fl='#f8c0d0'); reeds(W, -4.9, -3.5, 9, .7, -.1); reeds(W, 6.1, -3.6, 9, .8, -.1); sen(-.1, -.085, -3.95, .8, '#f58ab4', 4, 12); sen(3.05, -.085, -3.9, .8, '#fff0f4', 4, 14)
W.zone('all', 0); forest_dry(W, 1.0, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
