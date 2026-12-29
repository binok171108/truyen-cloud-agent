# Chương 12 · Tiệc Ghế Âm Nhạc.  a: nhà kính tiệc bóng bay, bục trống (x -12) · b: sân nhảy ba vòng đèn, thềm khán giả, góc rèm (x 0) · c: bếp bánh vòng mái vảy, hai bàn tròn (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
W = World('/home/user/book/ch12', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=1212, path='paving')
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886'
ngau = lambda a, b, n: [W.rs.uniform(a, b) for _ in range(n)]
def pt2(x, z, r=.2, h=.3, col='#4a88a6', fl=None, y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', '#7cc85c', ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def sh2(x, z, s=.4, fl=None): shr(W, x, z, s, fl)
def bongbay(x, y, z, cs, s=1.0, r0=.15):      # chùm bóng bay, dây chụm xuống y
    P_ = [(-.17,.52,.0),(.16,.56,-.03),(0,.76,.02),(-.24,.80,-.06),(.25,.84,-.06),(.02,.40,.07),(.04,1.0,-.08)][:len(cs)]
    for (dx, dy, dz), c in zip(P_, cs): W.add(ell((x+dx*s,y+dy*s,z+dz*s), r0*s*.92,r0*s*1.08,r0*s*.92), lambda P, n, c=c: mix(mix(c, '#fff4ec', ss(n[:,1]*.5+n[:,2]*.3-n[:,0]*.3, -.2, 1.1)*.55), '#ffffff', ss(n@np.array([-.5,.65,.57]), .955, .985)*.9), res=.33); W.add(cap((x,y,z), (x+dx*s,y+(dy-.15)*s,z+dz*s), .005), CR, res=.2)
BB = ['#f08c78', '#8ccad0', '#ffd070', '#f6a8bc', '#b4a4e0', '#a4d88c', '#8cbce8']
def quad(p0, p1, y0, y1, col, prof='architecture', tex='plaster', to=(0,0,1), **k): W.mesh([(p0[0],y0,p0[1]),(p1[0],y0,p1[1]),(p1[0],y1,p1[1]),(p0[0],y1,p0[1])], [(0,1,2,3)], col, prof, tex, flip_to=to, **k)
def nhaxa(x, z, w, wh, rh, wall, roof, sh):
    W.house(x, z, w=w, d=2.2, wh=wh, rh=rh, axis='x', wall=('plaster', wall), roof=('tiles', roof))
    for s in (-1,1): W.box((x+s*w*.26,wh*.56,z+.03), (.74,.84,.05), CR, 'trim'); W.box((x+s*w*.26,wh*.56,z+.06), (.6,.7,.02), '#a8d8e8', 'trim'); W.box((x+s*w*.26,wh*.56,z+.075), (.04,.7,.02), CR, 'trim'); [W.box((x+s*w*.26+q*.42,wh*.56,z+.05), (.2,.78,.04), sh, 'trim') for q in (-1,1)]
def coday(a, b, n, cols, y=.0):      # dây cờ tam giác võng
    q = [(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t-.24*4*t*(1-t), a[2]+(b[2]-a[2])*t) for t in np.linspace(0, 1, n+1)]; W.add(tube(q, .008), CR, res=.25)
    for i in range(n): m = [(q[i][k]+q[i+1][k])/2 for k in range(3)]; W.add([extr([(-.075,0),(0,-.17),(.075,0)], .010, tuple(m))], cols[i%len(cols)], res=.4)

# ═════ a · nhà kính tiệc bóng bay
W.zone('a')
W.paving(-4.7, 4.7, -3.1, -.04, 'floortile', '#f8efe2'); W.add([box((x,.022,-.04), .30,.022,.05,.012) for x in np.arange(-4.4, 4.7, .62)], '#d8ccd0', 'stone', res=.35)
XA, ZA, HA = 4.55, -3.05, 1.75
quad((-XA,ZA), (XA,ZA), 0, .62, '#fbf3e4', tex='clapboard'); W.box((0,.65,ZA+.02), (XA*2+.1,.07,.16), CR, 'trim')
quad((-XA,ZA-.02), (XA,ZA-.02), .62, HA, '#d4eef0', 'trim'); W.block(0, ZA, XA, .10)
for i, x in enumerate(np.linspace(-XA, XA, 13)):
    W.box((x,1.2,ZA+.02), (.055 if i%3 else .10,1.12,.07), CR, 'trim')
W.box((0,1.20,ZA+.02), (XA*2,.045,.06), CR, 'trim'); W.box((0,HA+.03,ZA+.02), (XA*2+.12,.10,.14), CR, 'trim')
W.add([box((x,1.0+.35*(i%2),ZA+.0), .16,.012,.004,.002,(0,0,52)) for i, x in enumerate(np.linspace(-4.1,4.1,10))], '#f2fbfa', 'trim', res=.3)      # vệt sáng trên kính
# vòm kính: sáu nhịp cong, dải kính nhạt ở phía sau
ap = [(math.radians(a)) for a in np.linspace(4, 90, 8)]
vom = [(HA+1.02*math.sin(a), ZA+1.62*(1-math.cos(a))) for a in ap]
for i in range(len(vom)-1):
    (y0, z0), (y1, z1) = vom[i], vom[i+1]
    if i < 4: W.mesh([(-XA,y0,z0),(XA,y0,z0),(XA,y1,z1),(-XA,y1,z1)], [(0,1,2,3)], '#dcf2f2' if i % 2 else '#cfeaee', 'distant', flip_to=(0,-.4,1), bake=False)
for x in np.linspace(-XA, XA, 7):
    W.add(tube([(x,HA,ZA)]+[(x,y,z) for y, z in vom], .036), CR, 'trim', res=.42)
for k in (2, 4, 7): W.box((0,vom[k][0],vom[k][1]), (XA*2,.045,.045), CR, 'trim')
for s in (-1,1):
    W.cyl((s*XA,0,-1.43), .055, HA+.98, CR, r2=.045, prof='trim', res=.5); W.ball((s*XA,HA+1.12,-1.43), .09, YE, res=.45); W.block(s*XA, -1.43, .09); quad((s*XA,ZA), (s*XA,-1.45), 0, .62, '#f4eadc', tex='clapboard', to=(-s,0,0)); W.box((s*XA,.65,(ZA-1.45)/2), (.12,.07,1.6), CR, 'trim'); W.block(s*XA, -2.25, .08, .80)
    quad((s*XA,ZA), (s*XA,-1.45), .66, HA, '#dcf0f0', 'trim', to=(-s,0,0)); W.box((s*XA,1.2,-2.25), (.06,1.1,.06), CR, 'trim'); W.box((s*XA,HA+.03,-2.25), (.12,.10,1.65), CR, 'trim')
coday((-4.4,2.42,-1.55), (0,2.52,-1.60), 13, ['#f08c78','#ffd070','#8ccad0','#f6a8bc']); coday((0,2.52,-1.60), (4.4,2.42,-1.55), 13, ['#8ccad0','#f6a8bc','#f08c78','#ffd070'])
# bục trống tròn bên phải, bàn tiệc bên trái, dãy chậu cây, xích đu cây
BX = 2.72; W.cyl((BX,0,-1.55), 1.02, .10, '#6cb0b8', prof='wood', res=1); W.cyl((BX,.10,-1.55), .97, .015, '#fff2da', prof='wood', res=1); W.add([ell((BX+1.01*math.cos(a),.055,-1.55+1.01*math.sin(a)), .035) for a in np.linspace(.0,3.14,13)], YE, res=.3); W.deck(BX-.93, BX+.93, -2.45, -.66, .115)
W.table(-3.20, -2.42, 1.45, .55, .56, col=CR); W.add([box((-3.20,.50,-2.13), .73,.055,.010,.01)], '#f6a8bc', res=.5); W.add([ell((-3.88+.155*k,.44,-2.13), .075,.045,.012) for k in range(10)], '#fff2e8', res=.35)
W.cyl((-3.20,.57,-2.42), .20, .12, '#fbd4dc'); W.cyl((-3.20,.69,-2.42), .14, .10, CR); W.add([ell((-3.20+.17*math.cos(a),.70,-2.42+.17*math.sin(a)), .030) for a in np.linspace(0,6.283,10)[:-1]], CO, res=.3); W.add(cyl((-3.20,.79,-2.42), (-3.20,.90,-2.42), .010, n=8), BL, res=.4); W.ball((-3.20,.92,-2.42), .028, YE, res=.3)
jug(W, -3.68, .57, -2.36, 1.1, '#8ccad0'); [W.add(cyl((x,.57,-2.30), (x,.66,-2.30), .034,.042, n=12), c, res=.6) for x, c in ((-2.82,'#f08c78'),(-2.70,'#ffd070'),(-2.92,'#8ccad0'))]
for x, z, r, h, c, f in ((-4.12,-1.62,.20,.32,'#4a88a6','#ffd85a'),(-1.95,-2.78,.17,.30,'#f0a878','#f29eb6'),(-1.20,-2.80,.15,.26,'#4a88a6',None),(1.12,-2.80,.17,.30,'#458a88','#ffd85a'),(4.10,-2.72,.20,.34,'#f0a878','#f29eb6')): pt2(x, z, r, h, c, f)
palm(W, -4.02, -2.72, .62);
W.box((-.25,1.02,ZA+.14), (1.9,.05,.24), WD, 'wood')
for i, (x, c) in enumerate(((-1.02,'#f0a878'),(-.62,'#4a88a6'),(-.22,'#f6bc4c'),(.18,'#458a88'),(.56,'#f0826c'))): W.add(lathe([(.055,0),(.075,.10),(0,.09)], (x,1.045,ZA+.15), n=10), c, res=.6); W.add([ell((x+.045*math.cos(a),1.19+.03*(k%2),ZA+.16), .055) for k, a in enumerate((0,2.1,4.2))], lambda P, n: mix('#3f9454','#a4d868',ss(n[:,1],-.3,.8)), 'foliage', res=.22)
hangpot(W, -2.35, 1.72, -1.95); hangpot(W, 1.30, 1.72, -1.95, fl='#ffd85a', c='#4a88a6')
bongbay(-4.42, .95, -1.42, BB[:6], .95); bongbay(4.42, .95, -1.42, BB[1:7], .95); bongbay(-1.60, .95, -2.92, BB[2:5], .72); bongbay(.98, .95, -2.92, BB[3:6], .72); bongbay(3.45, .80, -2.90, BB[0:3], .75)
W.add([box((x,.024,z), .024,.003,.012,.002,(0,a*57,0)) for x, z, a in zip(ngau(-4.2,4.2,26), ngau(-2.7,-.15,26), ngau(0,3,26))], '#f49c86', res=.2); W.add([box((x,.024,z), .024,.003,.012,.002,(0,a*57,0)) for x, z, a in zip(ngau(-4.2,4.2,24), ngau(-2.7,-.15,40), ngau(0,3,24))], '#8ccad0', res=.2)
nhaxa(-6.9, -5.8, 2.8, 2.0, 3.2, '#fff0d8', '#e88a74', '#458a88'); W.tree(-5.9, -3.6, 1.05); W.tree(-2.4, -5.8, 1.35); W.tree(2.0, -6.2, 1.45); W.tree(6.0, -3.9, 1.1); sh2(-5.5, -1.7, .48, '#f8c0d0'); sh2(5.6, -1.9, .50, '#fff0b0'); W.fence(5.3, -2.9, 7.0, -2.9); W.lamp(5.4, -.72, 1.9, '#4f7a8c')
# ═════ b · sân nhảy
W.zone('b')
W.paving(-5.2, 5.3, -1.86, -.02, 'paving', '#f4ecf0'); W.add([box((x,.022,-.02), .30,.022,.05,.012) for x in np.arange(-4.9, 5.3, .62)], '#d4c8dc', 'stone', res=.35)
VD = [(-1.90,'#ffd884'), (-.45,'#ffb8a8'), (1.00,'#a8dce4')]
for x, c in VD:      # ba vòng đèn trên sàn
    W.add([cyl((x,.018,-.92), (x,.030,-.92), .70, n=40)], '#fffaf0', 'stone', res=1); W.add([cyl((x,.030,-.92), (x,.035,-.92), .655, n=40)], c, 'stone', res=1); W.add([cyl((x,.035,-.92), (x,.038,-.92), .50, n=36)], '#fff0cc', 'stone', res=1); W.add([cyl((x,.037,-.92), (x,.040,-.92), .66, n=36)], '#fff2c0', 'glow', res=1, bake=False)
    W.add([ell((x+.70*math.cos(a),.035,-.92+.70*math.sin(a)), .026) for a in np.linspace(0,6.283,13)[:-1]], YE, res=.2)
# thềm khán giả phía sau
W.box((-1.0,.10,-2.55), (6.6,.20,1.36), '#f2e4d4', 'stone', 'stonewall'); W.box((-1.0,.205,-2.55), (6.66,.02,1.42), '#fbf2e4', 'stone', 'plaster'); W.deck(-4.3, 2.3, -3.2, -1.90, .215)
for x in np.arange(-4.15, 2.3, .40): W.add(lathe([(.045,0),(.028,.09),(.050,.20),(.026,.34),(.044,.40)], (x,.215,-3.12), n=7), CR, 'trim', res=.5)
W.box((-1.0,.655,-3.12), (6.6,.07,.15), CR, 'trim'); W.block(-1.0, -3.14, 3.3, .10)
for x in (-4.28, 2.28): W.box((x,.45,-3.12), (.20,.72,.22), CR, 'trim'); W.ball((x,.90,-3.12), .13, '#8cbcc4', res=.55)
# cột đèn dây
for x, z in ((-5.85,-1.95), (-1.0,-3.42), (3.05,-2.75), (5.45,-1.75)): W.cyl((x,0,z), .045, 2.35, TE, r2=.032, prof='trim', res=.45); W.ball((x,2.40,z), .075, YE, res=.4); W.block(x, z, .09)
LC = ('#ff9c88','#ffe07a','#9cdcea','#f8b0c8')
bulbline(W, (-5.85,2.34,-1.95), (-1.0,2.34,-3.42), 7, .30, LC); bulbline(W, (-1.0,2.34,-3.42), (3.05,2.34,-2.75), 7, .30, LC); bulbline(W, (3.05,2.34,-2.75), (5.45,2.34,-1.75), 4, .2, LC)
# góc tối bên trái: giàn lá thấp che nắng, đèn tắt; chậu, ghế băng, hàng rào
for x in (-4.35, -3.15): W.cyl((x,0,-3.36), .05, 1.75, '#8e6656', prof='wood', res=.45)
W.add([ell((x,1.86+.06*math.sin(i*2.3),-3.40+.12*math.cos(i*1.7)), .30,.20,.26) for i, x in enumerate(np.linspace(-4.7,-2.8,7))], lambda P, n: mix('#2f8058', '#84c458', ss(n[:,1]*.8+n[:,2]*.3, -.4, .9)), 'foliage', res=.3); dots(W, [(x,1.70+.10*(i%3),-3.12) for i, x in enumerate(np.linspace(-4.7,-2.85,13))], .045, '#c0a0e4')
W.sign('Sân nhảy', (-3.75, 1.36, -3.28), .96, .26, bg='#3f8fa8')
for x, z, r, h, c, f in ((-5.0,-2.25,.20,.32,'#4a88a6','#c0a0e4'),(2.62,-3.0,.20,.32,'#f0a878','#ffd85a'),(3.52,-2.45,.17,.28,'#4a88a6','#f29eb6'),(5.70,-1.10,.18,.30,'#458a88','#ffd85a')): pt2(x, z, r, h, c, f)
nhaxa(-3.4, -6.4, 3.4, 2.2, 3.5, '#fbe8dc', '#7ea4c4', '#e0895c'); nhaxa(3.9, -6.8, 3.6, 2.4, 3.8, '#e4f0ea', '#e88a74', '#4a88a6'); W.tree(.3, -5.4, 1.3); W.tree(-6.2, -4.2, 1.15); W.tree(6.4, -4.0, 1.2); W.tree(1.5, -8.2, 1.5); sh2(-1.9, -4.15, .5, '#f8c0d0'); sh2(1.15, -4.10, .48, '#fff0b0'); sh2(4.7, -2.95, .46, '#f8c0d0')
bongbay(-4.28, .95, -3.05, BB[1:4], .7); bongbay(2.28, .95, -3.05, BB[3:6], .7)
# ═════ c · bếp bánh vòng
W.zone('c')
W.paving(-4.9, 4.9, -3.2, -.03, 'floortile', '#f6e8dc'); W.add([box((x,.022,-.03), .30,.022,.05,.012) for x in np.arange(-4.6, 4.9, .62)], '#e0c8bc', 'stone', res=.35)
# tường bếp cong một nửa vòng tròn, mái vảy thấp phía sau
CX, RB = -.20, 3.45
pc_ = lambda a, r, y: (CX+r*math.sin(a), y, -.55-(r-.75)*math.cos(a))
AW = np.linspace(-1.02, 1.02, 13); HW = 2.0
for i in range(12):
    a0, a1 = AW[i], AW[i+1]; p, q = pc_(a0,RB,0), pc_(a1,RB,0); m = pc_((a0+a1)/2,RB,0); nn = (CX-m[0], 0, 1.2)
    W.mesh([(p[0],0,p[2]),(q[0],0,q[2]),(q[0],HW,q[2]),(p[0],HW,p[2])], [(0,1,2,3)], '#fdf4e2' if i % 2 else '#fbeed8', 'architecture', 'plaster', flip_to=nn); W.block((p[0]+q[0])/2, (p[2]+q[2])/2-.05, abs(q[0]-p[0])/2+.02, abs(q[2]-p[2])/2+.06)
    b, c = pc_(a0,RB-.02,0), pc_(a1,RB-.02,0); W.mesh([(b[0],0,b[2]),(c[0],0,c[2]),(c[0],.58,c[2]),(b[0],.58,b[2])], [(0,1,2,3)], '#a8d4d0' if i % 2 else '#c4e4de', 'trim', flip_to=nn)
W.add(tube([pc_(a,RB-.03,.60) for a in AW], .030), CR, 'trim', res=.4); W.add(tube([pc_(a,RB-.02,HW) for a in AW], .055), CR, 'trim', res=.4)
VY = ['#e88a74', '#f6a48e', '#e47e68']
for k in range(5):      # mái ngói vảy
    r0, r1 = RB+.22-.34*k, RB+.22-.34*(k+1); y0, y1 = HW+.02+.26*k, HW+.02+.26*(k+1); N_ = 19-k*2; A_ = np.linspace(-1.08, 1.08, N_+1)
    for i in range(N_):
        a, b = A_[i], A_[i+1]; P0, P1, P2, P3 = pc_(a,r0,y0), pc_(b,r0,y0), pc_(b,r1,y1), pc_(a,r1,y1); M = pc_((a+b)/2,r0+.02,y0-.10)
        W.mesh([P0, M, P1, P2, P3], [(0,1,2,3,4)], VY[(i+k*2)%3], 'distant', flip_to=(0,.3,1), bake=False)
W.add(lathe([(.20,0),(.215,-.10),(.36,-.165),(.505,-.10),(.52,0)], (CX,3.05,-1.92), (90,0,0), n=20), lambda P, n: mix('#d89c5c', '#f6cc8c', ss(n[:,1], -.5, .9)), 'trim', two=True, res=1); W.add(lathe([(.195,.0),(.225,.10),(.36,.155),(.495,.10),(.525,.0)], (CX,3.05,-1.92), (90,0,0), n=20), lambda P, n: mix('#e4809a', '#fbbccc', ss(n[:,1]*.6+n[:,2]*.4, -.4, .9)), 'trim', two=True, res=1)
W.add([cap((CX+.36*math.cos(a)+dx,3.05+.36*math.sin(a)+dy,-1.705), (CX+.36*math.cos(a)-dx,3.05+.36*math.sin(a)-dy,-1.705), .014) for a, dx, dy in zip(np.linspace(0,6.283,15)[:-1], ngau(-.04,.04,14), ngau(-.04,.04,14))], '#ffe48c', 'trim', res=.25)
W.sign('Bếp bánh vòng', (CX, 1.72, -3.12), 1.75, .32, bg='#3f8fa8')
# quầy cong phía sau, khay bánh, lò
def banh(x, y, z, c, r=.055):
    h = r*.52; q = [(r-h*.96,h*.75),(r-h*.55,h*1.75),(r+h*.35,h*1.85),(r+h*.95,h*1.05)]; t = [(r+h*.98,h*1.05),(r+h*.80,h*.18),(r*.6,0)]
    W.add(lathe(q, (x,y,z), n=9), c, res=1); W.add(lathe(t, (x,y,z), n=9), '#eab878', res=1)
W.box((-.20,.30,-2.62), (2.7,.60,.42), '#f8e0c4', 'wood'); W.box((-.20,.62,-2.62), (2.84,.05,.52), CR, 'trim'); W.block(-.20, -2.62, 1.42, .28); W.add([ell((-1.40+.30*k,.33,-2.405), .085,.085,.012) for k in range(9)], '#f6a8bc', res=.4)
KB_ = ['#f49cb0', '#8c6458', '#fff2dc', '#a8d8c0', '#ffd070']
for k in range(9): banh(-1.38+.295*k, .645, -2.62, KB_[k%5], .072)
for yy in (1.02, 1.36):
    W.box((-.20,yy,-3.10), (2.5,.045,.22), WD, 'wood')
    for k in range(8): banh(-1.28+.31*k, yy+.02, -3.08, KB_[(k*2+int(yy*3))%5], .060)
W.cyl((2.45,0,-2.38), .42, 1.02, '#f2b0a0', r2=.36, prof='stone', tex='brick', res=.8); W.ball((2.45,1.02,-2.38), .38, '#f6c4b4', res=.7); W.cyl((2.45,1.3,-2.38), .09, .75, '#e4a090', res=.5); W.add([ell((2.45,.60,-2.01), .20,.18,.05)], '#6a4c5c', res=.6); W.add([ell((2.45,.56,-1.985), .15,.11,.03)], '#ffb45c', res=.6); W.add([ell((2.45,.56,-1.97), .15,.11,.03)], '#ffc87a', 'glow', res=.6, bake=False); W.block(2.45, -2.38, .45)
W.box((2.45,.36,-1.93), (.56,.05,.18), CR, 'trim')
# hai bàn tròn
for x, c in ((-1.60,'#f49c86'), (.65,'#8ccad0')):
    W.cyl((x,0,-.78), .17, .035, '#8e6656', r2=.14, prof='wood', res=.6); W.cyl((x,.03,-.78), .040, .31, '#a8785c', prof='wood', res=.5); W.add(lathe([(0,.33),(.32,.33),(.335,.345),(.32,.365),(0,.365)], (x,0,-.78), n=30), CR, 'prop', res=1); W.add(lathe([(.33,.30),(.345,.352),(.30,.369),(.0,.369)], (x,0,-.78), n=30), c, res=1); W.add(lathe([(0,.368),(.245,.368),(.245,.372),(0,.373)], (x,0,-.78), n=28), CR, res=1)
    W.add(lathe([(0,.375),(.10,.375),(.17,.400),(.10,.384),(0,.383)], (x,0,-.78), n=22), '#d8ecf0', res=1); [banh(x+.075*math.cos(a), .388, -.78+.075*math.sin(a), KB_[k%5], .046) for k, a in enumerate((.5,2.6,4.7))]; banh(x, .435, -.78, KB_[3], .046); W.block(x, -.78, .30)
bongbay(-3.62, .60, -2.05, BB[:5], .85); W.crate(-3.62, -2.05, .46); W.add([ell((-3.62+.13*math.cos(a),.50,-2.05+.12*math.sin(a)), .07,.05,.07) for a in (0,1.6,3.2,4.7)], '#f4d8a8', res=.35)
for x, z, r, h, c, f in ((-4.35,-1.35,.20,.32,'#4a88a6','#ffd85a'),(3.55,-2.05,.18,.30,'#458a88','#f29eb6'),(-2.75,-2.10,.15,.26,'#f0a878','#ffd85a'),(6.05,-1.05,.17,.28,'#4a88a6','#f29eb6')): pt2(x, z, r, h, c, f)
for x, z in ((-4.65,-.80+-1.4), (4.55,-2.25)): W.cyl((x,0,z), .045, 2.35, TE, r2=.032, prof='trim', res=.45); W.ball((x,2.40,z), .075, YE, res=.4); W.block(x, z, .09)
bulbline(W, (-4.65,2.34,-2.2), (-2.75,2.30,-1.85), 4, .2, LC); bulbline(W, (2.45,2.30,-1.85), (4.55,2.34,-2.25), 4, .2, LC)
nhaxa(-6.6, -5.4, 2.8, 2.0, 3.2, '#e4f0ea', '#e88a74', '#4a88a6'); nhaxa(5.9, -5.6, 3.0, 2.2, 3.5, '#fff0d8', '#7ea4c4', '#e0895c'); W.tree(-5.0, -4.2, 1.15); W.tree(4.2, -5.2, 1.25); W.tree(7.0, -3.6, 1.1); W.tree(-1.4, -7.4, 1.4); sh2(-5.7, -1.9, .48, '#f8c0d0'); sh2(6.4, -1.8, .5, '#fff0b0'); W.fence(5.4, -2.7, 7.4, -2.7); W.lamp(5.9, -.72, 1.9, '#4f7a8c')
W.zone('all', 0); forest_dry(W, .6, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
