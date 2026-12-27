# Chương 29 · Học ăn, học nói, học gói, học mở.  a: sân đá trên đỉnh núi, năm khung tranh đứng, cổng đá, biển mây (x -12) · b: mép sân nhìn ra mây qua cổng trăng, bàn đá tròn (x 0) · c: mỏm sân có cây thông thế nghiêng, chùa nhỏ trên đỉnh núi trong mây (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
def nen_dat(x, z, y):      # sân nằm trên đỉnh núi: qua mép sau thì dốc hẳn xuống dưới biển mây
    k = float(ss(-z, 4.7, 7.2)); return y*.45*(1-k)-6.5*k
W = World('/home/user/book/ch29', zones=dict(a=-12, b=0, c=12), theme='alpine', seed=297, path='paving', ground=nen_dat, theme_over=dict(hill=.7, ground=['#86c65c', '#a8da6c', '#6cb458'], leaf=['#2a7c74', '#469c78', '#7cc070', '#b4de84'], flowers=dict(blue=1.6, daisy=1.4, pink=.9, lavender=.8), mount=['#90acd8', '#bcd0ec', '#fbfdff']))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#3f8f94', '#e87a64', '#f2b84c', '#a8785c'
DA = lambda P, n: mix(mix('#8c9eb8', '#ece8e0', ss(n[:,1]*.7+n[:,2]*.4+nz3(P, 2.4)*.4, -.55, .85)), '#7cbc70', ss(nz3(P, 2.2, 5)+n[:,1]*.5, .35, .7)*.55)
DAT = lambda P, n: mix('#a4b0c4', '#f0ece4', ss(n[:,1]*.6+n[:,2]*.5+nz3(P, 6)*.25, -.6, .8))
MOI = lambda c, d: (lambda P, n: mix(c, d, (np.sin(P[:,0]*62) > .25)*.55))
def may(L, prof='distant'):      # cụm mây: những khối tròn trắng, chân mây tím hồng
    W.add([ell((x+dx*s,y+dy*s,z), r*s,r*s*.62,r*s*.6) for x, y, z, s in L for dx, dy, r in ((-1.05,-.02,.62), (-.35,.22,.80), (.45,.14,.70), (1.15,-.05,.55))], lambda P, n: mix('#c4cdf0', '#ffffff', ss(n[:,1]*.8+n[:,2]*.35, -.45, .55)), prof, res=.36, bake=False)
def bien_may():      # biển mây gợn sóng phủ kín phía sau sân
    xs, zs = np.arange(-60, 61, 3.0), np.r_[np.arange(-6.2, -16, -1.6), np.arange(-17, -78, -5.0)]; V_ = []
    for z in zs:
        for x in xs: V_.append((float(x), -1.75+.55*math.sin(x*.5+z*.35)+.35*math.sin(x*.9-z*.6)+(-z-6)*.018, float(z+.5*math.sin(x*.7))))
    n = len(xs); W.mesh(V_, [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(len(zs)-1) for i in range(n-1)], lambda P, nn: mix(mix('#b8c6ee', '#ffffff', ss(P[:,1]+(P[:,2]+6)*.018, -2.4, -1.1)), '#fff4ec', ss(-P[:,2], 20, 70)*.6), 'distant', flip_to=(0,1,0), smooth_=True, bake=False)
def dinh(x, z, r, h, cay=2, seed=1):      # ngọn núi đá mọc lên khỏi mây, trên đỉnh có rêu và thông
    q = np.random.default_rng(seed); k0 = W._keep; W._keep = lambda ob, prof, tex, bake=True, zone=None: k0(ob, prof, tex, False, zone); W.clay([([ell((0,h*.30-1.2,0), r,h*.72+.6,r*.85), ell((-.55*r,h*.10-1.2,.2*r), r*.72,h*.55+.5,r*.7), ell((.60*r,h*.02-1.2,.15*r), r*.66,h*.48+.4,r*.66)], lambda P, n: mix('#8ca0c4', '#dfe4ee', ss(n[:,1]*.4+n[:,2]*.4+nz3(P*np.array([1,.25,1]), 1.5)*.6, -.5, .8))),
        ([ell((0,h-.55-.10*h*.2,0), r*.62,.30,r*.52), ell((-.62*r,h*.62-.95,.25*r), r*.42,.22,r*.40), ell((.66*r,h*.48-.95,.2*r), r*.40,.20,r*.38)], lambda P, n: mix('#4c9c60', '#a4d874', ss(n[:,1]+nz3(P, 2)*.4, -.2, .9)))], (x,0,z), voxel=.17, tris=620, prof='distant'); W._keep = k0
    for k in range(cay): W.tree(x+q.uniform(-.35,.35)*r, z+.1*r, .62+.25*q.random(), 'pine', y=h-.55)
def denda(x, z, s=1.0, y=0):      # đèn đá
    W.add([box((x,y+.05*s,z), .19*s,.05*s,.19*s,.02*s), cyl((x,y+.08*s,z), (x,y+.48*s,z), .070*s,.060*s, n=12), box((x,y+.52*s,z), .15*s,.04*s,.15*s,.015*s)]+[box((x+a*.095*s,y+.65*s,z+b*.095*s), .022*s,.10*s,.022*s,.005) for a in (-1,1) for b in (-1,1)]+[ball((x,y+.93*s,z), .045*s)], DAT, 'stone', res=.42)
    W.add(lathe([(.25,0), (.17,.07), (.03,.15), (0,.15)], (x,y+.75*s,z), n=4, rot=(0,45,0), ) if s == 1 else lathe([(.25*s,0), (.17*s,.07*s), (.03*s,.15*s), (0,.15*s)], (x,y+.75*s,z), n=4, rot=(0,45,0)), TE, 'roofo', res=.6)
    W.box((x,y+.65*s,z), (.13*s,.17*s,.13*s), '#ffe2a0'); W.box((x,y+.65*s,z), (.135*s,.175*s,.135*s), '#ffc860', 'glow'); W.block(x, z, .22*s); W.clear(x-.3, x+.3, z-.3, z+.3)
def lancan(x0, x1, z, step=1.05):      # lan can đá trụ đầu tròn
    n = max(1, round((x1-x0)/step)); X = [x0+(x1-x0)*k/n for k in range(n+1)]
    W.add([box((x,.36,z), .085,.36,.085,.02) for x in X]+[box(((x0+x1)/2,.56,z), (x1-x0)/2,.045,.05,.015), box(((x0+x1)/2,.14,z), (x1-x0)/2,.05,.045,.015)]+[cyl((x0+(x1-x0)*(k+.5)/(n*3),.18,z), (x0+(x1-x0)*(k+.5)/(n*3),.52,z), .030, n=7) for k in range(n*3) if (k+.5)/3 % 1 > .12], DAT, 'stone', res=.4)
    W.add([ell((x,.775,z), .085,.075,.085) for x in X], TE, res=.42); W.block((x0+x1)/2, z, (x1-x0)/2+.08, .12); W.clear(x0-.1, x1+.1, z-.2, z+.2)
def chau(x, z, col, fl, s=1.0, y=0):      # chậu men có viền trắng và bụi hoa
    W.add(lathe(curve([(.12*s,0), (.20*s,.10*s), (.22*s,.24*s), (.25*s,.28*s), (.20*s,.28*s), (0,.25*s)], 2), (x,y,z), n=22), MOI(col, mix(col, '#ffffff', np.array([.35]))[0]), res=.5); W.add([ell((x+a*.13*s,y+(.37+b)*s,z+c*.08*s), .15*s,.13*s,.14*s) for a, b, c in ((-1,0,1), (1,.01,1), (0,.09,0), (0,0,-1))], lambda P, n: mix('#3a9460', '#a0d868', ss(n[:,1]+nz3(P, 9)*.4, -.4, 1)), 'foliage', res=.34)
    r = np.random.default_rng(int(abs(x*31+z*17))); bloom(W, [(x+r.uniform(-.24,.24)*s, y+r.uniform(.33,.56)*s, z+(.17+r.uniform(-.02,.05))*s) for _ in range(9)], .045*s, fl, 'foliage'); W.block(x, z, .22*s) if y == 0 else None
def da_(x, z, s=1.0): W.clay([([ell((0,.22*s,0), .42*s,.34*s,.34*s), ell((.34*s,.12*s,.08*s), .28*s,.22*s,.24*s), ell((-.36*s,.10*s,.04*s), .24*s,.18*s,.22*s)], DA)], (x,W.h(W.x0+x, z),z), voxel=.045*s, tris=330, prof='stone'); W.block(x, z, .55*s, .32*s); W.clear(x-.6*s, x+.6*s, z-.4*s, z+.4*s)
def tan_thong(L, tris=260):      # tán thông thành từng tầng mây dẹt
    for x, y, z, r in L: W.add([ell((x+dx*r,y+dy*r,z+dz*r), a*r,b*r,a*r*.8) for dx, dy, dz, a, b in ((0,.10,0,.72,.34), (-.62,0,.08,.48,.25), (.62,.01,.05,.50,.26), (.05,-.02,.38,.50,.24), (-.25,.05,-.30,.45,.22))], lambda P, n: mix('#23695c', '#8cc86c', ss(n[:,1]*.9+nz3(P, 7)*.45, -.35, 1)), 'foliage', res=.36)
def mairoi(x0, x1, zf, zb, wh, rh, c, r, oh=.24, doc=.62):      # mái ngói cong: mép mái luôn cao hơn đầu cột
    run = (zf-zb)/2; w0 = wh+doc*oh*.9; W._roof(x0, x1, zf, zb, w0, max(w0+doc*run, w0+.16) if rh-wh < .5 else w0+.62*run+.1, 'x', oh, 'curvedtile', c, curve_=.8, ridge=r)
# ═════ a · sân đá đỉnh núi
W.zone('a'); W.paving(-5.6, 5.6, -3.5, -.14, 'paving', '#f6ecdc')
# năm khung tranh đứng thành hàng: bệ đá, cột gỗ son xanh, mái ngói nhỏ, ô trống dưới tranh
Z0, X0, PT = -1.95, .90, .74; COT = [X0+(k-2)*PT for k in range(5)]
W.box((X0,.05,Z0), (5*PT+.22,.10,.44), DAT, 'stone'); W.block(X0, Z0, 2.5*PT+.14, .24); W.clear(X0-2.1, X0+2.1, Z0-.5, Z0+1.0)
KH = wood('#4c96a8', '#357a90', axis=1)
W.add([box((X0+(k-2.5)*PT,.68,Z0-.03), .030,.60,.032,.008) for k in range(6)]+[box((X0,y,Z0-.035), 2.5*PT,.018,.022,.006) for y in (1.265,.715,.435)], KH, 'wood', res=.42)
W.add([box((X0,.99,Z0-.075), 2.5*PT-.03,.27,.010,.004)], '#f0dcb8', 'wood')
for k, x in enumerate(COT):
    W.box((x,.575,Z0-.050), (.690,.250,.018), '#5a86a8'); W.box((x,.575,Z0-.040), (.660,.220,.014), '#dcecf2')
    W.mark(f'tranh{k}', x, .990, Z0-.015); W.mark(f'o{k}', x, .575, Z0+.000)
for s in (-1, 1): W.box((X0,1.345,Z0-.04+s*.075), (5*PT+.30,.028,.185), lambda P, n: mix('#3a7fa0', '#6cb8c8', (np.sin(P[:,0]*46) > -.1)*.75), 'roofo', rot=(s*34,0,0))
W.add([cyl((X0-2.5*PT-.17,1.402,Z0-.04), (X0+2.5*PT+.17,1.402,Z0-.04), .030, n=10)], '#e87a64', res=.4)
W.add([ball((X0+s*(2.5*PT+.19),1.402,Z0-.04), .048) for s in (-1,1)], YE, res=.4)
# bệ thấp đặt năm thẻ
ZT = Z0+.66; W.box((X0,.055,ZT), (5*PT+.10,.11,.24), '#d8dee4', 'stone'); W.box((X0,.115,ZT), (5*PT+.02,.014,.20), '#4c90ac'); W.block(X0, ZT, 2.5*PT+.05, .12)
for k, x in enumerate(COT): W.mark(f'be{k}', x, .355, ZT+.01)
W.add([box((x+s*.17,.165,ZT-.02), .018,.055,.050,.008) for x in COT for s in (-1,1)], '#c08c64', 'wood', res=.35)
# trụ đá của Bé Mọt Giấy: chồng sách cổ to
MX, MZ = -1.82, -1.92; W.cyl((MX,0,MZ), .27, .08, DAT, prof='stone'); W.cyl((MX,.08,MZ), .19, .22, DAT, prof='stone'); W.cyl((MX,.30,MZ), .27, .07, DAT, prof='stone')
for k, (c, w, yw) in enumerate((('#3c80a6',.42,6), ('#e87a64',.38,-8), ('#f2b84c',.36,10))): W.box((MX,.40+.075*k,MZ), (w,.070,.30), c, 'prop', rot=(0,yw,0)); W.box((MX+.012,.40+.075*k,MZ+.012), (w-.02,.044,.295), CR, 'prop', rot=(0,yw,0))
W.deck(MX-.24, MX+.24, MZ-.22, MZ+.22, .590)      # không chắn đường: Mọt đứng trên đó, lối đi của các bạn ở phía trước
# cổng đá ba lối phía sau bên trái
GX_, GZ_ = -4.35, -3.55
for dx, h, r in ((-1.45,1.45,.13), (-.62,2.05,.15), (.62,2.05,.15), (1.45,1.45,.13)): W.box((GX_+dx,h/2,GZ_), (r*2,h,r*2), DAT, 'stone', 'stonewall'); W.box((GX_+dx,.10,GZ_), (r*2.6,.20,r*2.6), '#dfe2e4', 'stone'); W.block(GX_+dx, GZ_, r*1.35)
W.box((GX_,2.10,GZ_), (1.66,.20,.24), '#e8e4dc', 'stone'); [W.box((GX_+s*1.04,1.42,GZ_), (.92,.15,.20), '#e8e4dc', 'stone') for s in (-1,1)]
mairoi(GX_-.86, GX_+.86, GZ_+.16, GZ_-.16, 2.24, 2.66, '#4f9cae', '#357a90'); [mairoi(GX_+s*1.10-.44, GX_+s*1.10+.44, GZ_+.12, GZ_-.12, 1.52, 1.82, '#4f9cae', '#357a90') for s in (-1,1)]
W.sign('Đỉnh Mây', (GX_, 1.80, GZ_+.19), 1.02, .30, bg='#c8584c'); W.lantern(GX_-1.04, 1.16, GZ_+.02, .11); W.lantern(GX_+1.04, 1.16, GZ_+.02, .11)
for k in range(3): W.box((GX_,.06-.13*k,GZ_-.42-.34*k), (1.3,.14,.34), '#e4e4e0', 'stone')
# lầu sách nhỏ bên phải, cửa mở thấy kệ
LX, LZ = 5.15, -3.15
W.box((LX,.12,LZ-.72), (2.5,.24,1.9), DAT, 'stone'); W.box((LX,.07,LZ+.40), (1.1,.14,.34), '#e4e4e0', 'stone')
W.box((LX,.92,LZ-1.45), (2.05,1.40,.10), '#fff0cc', 'architecture', 'plaster'); [W.box((LX+s*1.02,.92,LZ-.78), (.10,1.40,1.35), '#fff0cc', 'architecture', 'plaster') for s in (-1,1)]
[W.cyl((LX+s*1.02,.24,LZ-.08), .075, 1.42, '#d8604c', prof='trim') for s in (-1,1)]; W.box((LX,1.62,LZ-.08), (2.2,.13,.12), TE, 'trim')
W.shelf(LX-.02, LZ-1.24, 1.66, 1.15, .24, 3, col='#c08c64', fill='books', y=.24); mairoi(LX-1.06, LX+1.06, LZ+.08, LZ-1.50, 1.68, 2.36, '#4f9cae', '#357a90')
W.block(LX, LZ-.72, 1.27, .97); W.lantern(LX-.62, 1.34, LZ+.02, .10); W.lantern(LX+.62, 1.34, LZ+.02, .10, YE); W.sign('Lầu Sách', (LX, 1.62, LZ+.02), .86, .22, bg='#3f8fa8')
W.box((LX,.34,LZ-.60), (.80,.05,.36), '#d8a470', 'wood'); W.books(LX+.18, .365, LZ-.60, 3, .7, lying=True); jug(W, LX-.24, .365, LZ-.60, .8, '#5fa6b8')
# lan can, đèn đá, chậu hoa, tảng rêu, thông
lancan(-2.55, 3.75, -3.72); lancan(-8.6, -6.2, -3.72)
denda(3.62, -2.62, 1.0); denda(-2.55, -3.05, .92); denda(-6.35, -1.9, 1.0)
chau(-.85, -3.2, '#4a88a6', '#f07aa0', 1.1); chau(.9, -3.25, '#e08a5c', '#ffd85a', 1.0); chau(2.6, -3.2, '#4a88a6', '#ffffff', 1.1); chau(-5.35, -1.15, '#3f8f94', '#f07aa0', 1.05); chau(4.25, -1.35, '#e08a5c', '#7a9cf0', 1.05)
da_(-7.5, -2.3, 1.2); da_(-3.35, -4.35, .9); shr(W, -6.9, -1.05, .42, fl='#f8c0d0'); shr(W, 5.9, -1.0, .42, fl='#fff0b0')
for x, z, s in ((-7.6,-4.0,1.35), (-1.9,-4.65,.95), (6.6,-4.4,1.35), (3.3,-4.55,1.0), (-9.2,-2.4,1.2)): W.tree(x, z, s, 'pine')
W.bunting((GX_+1.5,1.75,GZ_+.2), (X0-2.5*PT-.05,1.50,Z0-.04), 7, .20); W.bunting((X0+2.5*PT+.05,1.50,Z0-.04), (LX-1.1,1.85,LZ+.1), 6, .18)
# ═════ b · mép sân nhìn ra mây, cổng trăng
W.zone('b'); W.paving(-4.4, 4.4, -3.1, -.14, 'paving', '#f8eedc')
CX, CZ, R, CY, HW, HH = -.35, -3.05, .98, 1.16, 1.85, 2.38; N = 48; V_, F_, U_ = [], [], []
for i in range(N):
    a = 2*math.pi*i/N; c, s = math.cos(a), math.sin(a); t = min((HW/abs(c)) if abs(c) > 1e-6 else 9e9, ((HH-CY)/s) if s > 1e-6 else (CY/-s if s < -1e-6 else 9e9)); V_ += [(CX+R*c, CY+R*s, CZ), (CX+t*c, CY+t*s, CZ)]
F_ = [(2*i, 2*i+1, (2*i+3) % (2*N), (2*i+2) % (2*N)) for i in range(N)]; TU = lambda P, n: mix('#fff2dc', '#f4dcc0', ss(nz3(P, 2.2), -.2, .8)*.6)
W.mesh(V_, F_, TU, 'architecture', flip_to=(0,0,1)); W.mesh([(x,y,z-.24) for x, y, z in V_], F_, TU, 'architecture', flip_to=(0,0,-1))
W.add([ring((CX,CY,CZ+.01), R, .060, axis='z', n=32)], TE, 'trim', res=.26); W.add([ring((CX,CY,CZ-.12), R+.03, .13, axis='z', n=32)], '#e8dcc8', 'trim', res=.28)
W.box((CX,.09,CZ-.12), (2*HW+.16,.18,.42), DAT, 'stone'); [W.box((CX+s*HW,HH/2,CZ-.12), (.16,HH,.34), '#fff6e6', 'trim') for s in (-1,1)]
mairoi(CX-HW-.05, CX+HW+.05, CZ+.10, CZ-.34, HH, HH+.42, '#4f9cae', '#357a90')
for s in (-1, 1): W.block(CX+s*1.42, CZ-.12, .50, .22)
for s, c in ((-1,CO), (1,YE)): W.lantern(CX+s*1.42, 1.72, CZ+.16, .12, c); W.add([cap((CX+s*1.42,1.86,CZ+.16), (CX+s*1.42,2.26,CZ+.10), .010)], BR, res=.3)
W.add([extr(star(.12,.055,5), .03, (CX+s*1.42,.86,CZ+.015)) for s in (-1,1)], '#4a90b0', 'trim')
# bàn đá tròn có giá tranh nhỏ, đôn sứ xanh
BX, BZ = -.45, -1.62; W.add(lathe(curve([(.30,0), (.20,.07), (.12,.18), (.15,.36), (.34,.44)], 3), (BX,0,BZ)), DAT, 'stone', res=.6); W.add([cyl((BX,.44,BZ), (BX,.50,BZ), .52,.52, n=32)], '#e8e6e0', 'stone', res=.8); W.add([cyl((BX,.50,BZ), (BX,.506,BZ), .42,.42, n=28)], '#8cc0d0', res=.8); W.block(BX, BZ, .52); W.mark('bantron', BX, .506, BZ)
W.add([cap((BX+s*.27,.51,BZ-.02), (BX+s*.20,.98,BZ-.13), .015) for s in (-1,1)]+[cap((BX,.51,BZ-.32), (BX,.95,BZ-.14), .013), cap((BX-.27,.575,BZ-.03), (BX+.27,.575,BZ-.03), .012)], '#c08c64', 'wood', res=.4); W.box((BX,.605,BZ-.01), (.56,.022,.09), '#c08c64', 'wood')
def don(x, z, c): W.add(lathe(curve([(.12,0), (.17,.08), (.185,.19), (.165,.30), (.13,.36), (0,.37)], 3), (x,0,z)), lambda P, n: mix(c, '#ffffff', (np.sin(P[:,1]*52) > .55)*.75), res=.55); W.block(x, z, .19)
don(BX-.92, BZ-.50, '#3c80a6'); don(BX+.80, BZ-.72, '#3f8f94')
jug(W, 2.62, .52, -2.42, .95, '#5fa6b8')
# vườn đá nhỏ, cầu gỗ ngắn ra mỏm mây, thông thế, đèn đá, chậu
lancan(-5.2, -2.35, -3.15); lancan(1.75, 5.2, -3.15)
W.box((2.55,.25,-2.45), (1.5,.50,.42), DAT, 'stone', 'stonewall'); W.box((2.55,.50,-2.45), (1.6,.04,.50), '#e8e6e0', 'stone'); W.block(2.55, -2.45, .80, .26); chau(2.05, -2.45, '#4a88a6', '#f07aa0', .8, .52)
W.add([cyl((3.0,.52,-2.45), (3.0,.58,-2.45), .15,.17, n=18)], '#e08a5c', res=.5); W.add(tube([(3.0,.57,-2.45), (3.05,.70,-2.44), (2.97,.84,-2.46), (3.06,.95,-2.45)], .022), '#8a6858', 'wood', res=.4); tan_thong([(3.06,.97,-2.45,.17), (2.90,.80,-2.44,.13), (3.17,.77,-2.43,.12)])
denda(-3.05, -1.75, 1.0); denda(4.15, -1.65, 1.05); chau(-3.85, -2.35, '#e08a5c', '#ffd85a', 1.15); chau(-2.35, -2.55, '#4a88a6', '#ffffff', 1.0); chau(1.62, -2.35, '#3f8f94', '#f07aa0', 1.0) if 0 else None
da_(-5.3, -1.75, 1.15); da_(5.6, -2.1, 1.1); shr(W, -4.6, -.95, .40, fl='#f8c0d0'); shr(W, 4.9, -.95, .40, fl='#fff0b0')
for x, z, s in ((-4.6,-4.5,1.15), (6.1,-3.9,1.4), (-3.2,-4.5,.9), (4.0,-4.5,1.05)): W.tree(x, z, s, 'pine')
W.sign('Mép Mây', (3.45, .92, -1.98), .80, .25, bg='#c8584c', post=True)
W.bunting((CX-HW-.1,2.32,CZ+.1), (-5.2,1.75,-3.1), 7, .22); W.bunting((CX+HW+.1,2.32,CZ+.1), (5.2,1.75,-3.1), 8, .22)
# ═════ c · mỏm sân có cây thông thế
W.zone('c'); GX = 1.05; W.paving(-3.6, 4.6, -2.9, -.14, 'paving', '#f6ecdc'); gia_sach(W, GX, -1.55, wood_=('#c08c64', '#8a6054'), kieu='da')
TX, TZ = -2.95, -3.05; VO = lambda P, n: mix('#7a5a54', '#c49a80', ss(n[:,0]*-.4+n[:,2]*.6+np.sin(P[:,1]*19+P[:,0]*7)*.25, -.4, .8))
W.clay([([ell((0,.12,0), .80,.34,.52), ell((.55,.08,.12), .42,.24,.34), ell((-.55,.08,.05), .45,.26,.36)], DA)], (TX,0,TZ), voxel=.06, tris=420, prof='stone')
W.clay([(tube([(-.05,.20,0), (-.22,.62,.02), (-.02,1.05,.05), (.34,1.42,.04), (.62,1.86,.0), (1.05,2.18,.02)], .125)+tube([(.0,1.08,.05), (-.38,1.42,.08), (-.82,1.60,.10)], .070)+tube([(.36,1.44,.04), (.86,1.50,.14), (1.42,1.42,.20)], .065)+tube([(.62,1.86,0), (.40,2.24,-.02), (.02,2.46,0)], .060), VO)], (TX,0,TZ), voxel=.035, tris=900, prof='wood')
tan_thong([(TX-.92,1.66,TZ+.12,.60), (TX+1.52,1.48,TZ+.22,.58), (TX+1.12,2.28,TZ+.02,.74), (TX-.05,2.54,TZ,.64), (TX+.42,1.88,TZ+.20,.40)]); W.block(TX, TZ, .82, .5)
W.lantern(TX-.86, 1.24, TZ+.26, .10); W.add([cap((TX-.86,1.36,TZ+.26), (TX-.86,1.60,TZ+.20), .008)], BR, res=.3); W.lantern(TX+1.50, 1.04, TZ+.36, .10, YE); W.add([cap((TX+1.50,1.16,TZ+.36), (TX+1.50,1.42,TZ+.28), .008)], BR, res=.3)
lancan(-1.75, 4.9, -3.35); lancan(-6.2, -4.15, -3.35)
denda(4.05, -2.35, 1.0); denda(-4.05, -1.75, .95); chau(-1.05, -2.75, '#4a88a6', '#f07aa0', 1.05); chau(3.35, -2.8, '#e08a5c', '#ffd85a', 1.05); chau(-3.35, -1.15, '#3f8f94', '#ffffff', .95); chau(4.55, -1.0, '#4a88a6', '#ffd85a', 1.0)
W.bench(-1.95, -2.15, 1.1, '#4a90b0', back=False); da_(5.6, -2.2, 1.15); da_(-5.3, -2.2, 1.1); shr(W, -4.9, -.95, .40, fl='#f8c0d0'); shr(W, 5.5, -.95, .42, fl='#fff0b0')
for x, z, s in ((5.9,-3.9,1.35), (7.3,-2.6,1.1), (8.6,-4.0,1.35)): W.tree(x, z, s, 'pine')
W.bunting((-1.75,.95,-3.35), (4.9,1.0,-3.35), 13, .14) if 0 else None
# ═════ đỉnh núi trong mây, chùa nhỏ, đàn cò, biển mây
W.zone('all', 0); bien_may()
for i, (x, z, r, h, c) in enumerate(((-17.8,-15.5,1.7,3.7,2), (-13.2,-20,2.3,6.0,3), (-8.6,-14.5,1.5,3.0,2), (-4.4,-19,2.0,5.0,2), (.55,-15,1.45,2.9,0), (3.9,-21,2.4,6.2,3), (7.7,-14.5,1.5,3.4,2), (11.8,-19,2.2,5.0,0), (16.6,-15.5,1.7,4.1,2), (20.5,-21,2.3,5.8,2), (-22.5,-20,2.3,5.4,2))): dinh(x, z, r, h, c, i+1)
def chua(x, y, z, s=1.0, tang=2):      # chùa nhỏ mái cong
    for k in range(tang):
        w = (1.5-.42*k)*s; yy = y+.92*k*s; W.box((x,yy+.32*s,z), (w,.64*s,w*.8), '#ffe8c4', 'distant', bake=False); W.box((x,yy+.30*s,z+w*.4+.01), (.30*s,.48*s,.02), '#c8584c', 'distant', bake=False); W.add([lathe([(w*.98,0), (w*.70,.10*s), (w*.30,.36*s), (0,.36*s)], (x,yy+.60*s,z), n=4, rot=(0,45,0))], '#d86c58', 'distant', bake=False)
    W.ball((x,y+.92*tang*s+.12*s,z), .10*s, YE, prof='distant', bake=False)
chua(-.35-.0+.9, 2.35, -15, .95); chua(11.8, 4.45, -19, 1.35, 3)
may([(-20,-.7,-9.5,1.5), (-15.4,-.8,-8.6,1.35), (-11.2,-.55,-9.6,1.5), (-6.6,-.8,-8.8,1.3), (-2.6,-.65,-9.8,1.45), (1.9,-.85,-8.8,1.25), (5.8,-.6,-9.6,1.5), (9.6,-.8,-8.7,1.3), (14.2,-.6,-9.6,1.5), (18.6,-.75,-8.9,1.4), (-17,.1,-17.5,2.3), (-9.8,.2,-17,2.2), (-1.5,.1,-18,2.3), (6.1,.2,-17.4,2.2), (13.8,.1,-18,2.4), (22,.2,-18,2.4)])
for cx, cy, cz in ((-14.6,5.0,-17), (-9.4,5.6,-18), (2.6,4.6,-17), (15.0,5.2,-16)):      # đàn cò bay
    for k in range(4):
        x, y, z = cx+.62*k, cy+.20*abs(k-1.5)+.16*math.sin(k*2), cz; V_ = [(x-.32,y+.14,z), (x-.03,y,z+.05), (x-.03,y-.05,z-.05), (x+.32,y+.16,z), (x+.03,y,z+.05), (x+.03,y-.05,z-.05)]; W.mesh(V_, [(0,1,2),(3,4,5)], '#ffffff', 'distant', flip_to=(0,0,1), bake=False)
W.clear(-45, 45, -14, -4.8); W.mountains('alps', amp=1.0)
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
