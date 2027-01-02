# Chương 1 · Chiếc máy thời gian của Lịch Nhỏ.  a: phòng học của Tí, cửa sổ tròn, mái đỏ (x -12) · b: hiên sau nhà có ba bảng tranh, đồng hồ hoa (x 0) · c: bãi cất cánh cuối vườn, vòm cổng hoa (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
import lite, deco
from lite import *
from deco import rug, lemon, openbook, lavrow, gazebo, rosebush
A, B_, C = -12, 0, 12
_shr = shr
def shr(W, x, z, s=.4, fl=None): _shr(W, x, z, s, fl, n=5)
W = World('/home/user/book/ch01', zones=dict(a=A, b=B_, c=C), theme='spring', seed=11, path='brick', theme_over=dict(density=.8, hill=.7, leaf=['#35807c', '#5aaa78', '#90cc78', '#cbea98']))
import kho; kho.mo(W, .62)
r = np.random.default_rng(11); RED_ = ('tiles', '#ec8672'); KEM = '#fff6e6'
def anhdao(x, z, s=1.0):      # anh đào tròn, tán hồng nhạt
    y = W.h(W.x0+x, z); W.add([cap((x,y-.05,z), (x+.05*s,y+1.15*s,z), .12*s, .075*s), cap((x+.03*s,y+.75*s,z), (x+.38*s,y+1.25*s,z), .055*s, .035*s)], '#96725a', 'wood', res=.4)
    W.clay([([ell((a*s,b*s,c*s), q*s,q*s*.86,q*s*.9) for a,b,c,q in ((0,1.75,0,.62),(-.55,1.48,.1,.44),(.58,1.50,.08,.46),(.05,1.40,.34,.42),(.28,2.05,-.05,.40),(-.34,1.98,0,.38))], lambda P, n: mix(mix('#d884b0', '#f8b8d0', ss(n[:,1]+nz3(P,5)*.45, -.7, .5)), '#ffe8f0', ss(n[:,1]+nz3(P,7,3)*.5, .5, 1.2)))], (x,y,z), voxel=.075*s, tris=680, prof='foliage'); W.block(x, z, .2)
def tuongtron(x0, x1, zb, h, cx, cy, R, col, tex='plaster'):      # tường sau có ô cửa sổ tròn nhìn ra vườn thật
    an = sorted(set(np.linspace(0, 2*math.pi, 40, endpoint=False).tolist()+[math.atan2(y-cy, x-cx) % (2*math.pi) for x in (x0,x1) for y in (0,h)])); n = len(an); V_ = []
    for a in an:
        c, s = math.cos(a), math.sin(a); t = min([((x1 if c > 0 else x0)-cx)/c if abs(c) > 1e-6 else 1e9, ((h if s > 0 else 0)-cy)/s if abs(s) > 1e-6 else 1e9]); V_ += [(cx+R*c, cy+R*s), (cx+t*c, cy+t*s)]
    F_ = [(2*i, 2*i+1, (2*i+3) % (2*n), (2*i+2) % (2*n)) for i in range(n)]
    for z, d in ((zb, 1), (zb-.12, -1)): W.mesh([(x,y,z) for x, y in V_], F_, col, 'architecture', tex, flip_to=(0,0,d))
    vongnhe((cx,cy,zb-.02), R+.02, .065, '#fffaf0'); W.box((cx,cy,zb-.05), (2*R,.045,.04), '#fffaf0', 'trim'); W.box((cx,cy,zb-.05), (.045,2*R,.04), '#fffaf0', 'trim')
    W.box((cx, cy-R-.09, zb+.07), (R*1.7,.06,.22), '#fffaf0', 'trim')
def ongnhe(pts, r_, col, m=9, prof='trim', kin=False, **k):      # ống nhẹ theo đường gấp khúc trong mặt phẳng xy
    P_ = [np.array(p, float) for p in pts]; n = len(P_); V_ = []
    for i, p in enumerate(P_):
        a, b = (P_[(i-1) % n], P_[(i+1) % n]) if kin else (P_[max(0,i-1)], P_[min(n-1,i+1)]); d = b-a; d /= np.linalg.norm(d); u = np.array([-d[1], d[0], 0]); V_ += [tuple(p+r_*(u*math.cos(q)+np.array([0,0,1])*math.sin(q))) for q in np.arange(m)*2*math.pi/m]
    N_ = n if kin else n-1; W.mesh(V_, [(i*m+j, i*m+(j+1) % m, ((i+1) % n)*m+(j+1) % m, ((i+1) % n)*m+j) for i in range(N_) for j in range(m)], col, prof, smooth_=True, **k)
def vongnhe(c, R, r_, col, n=32, **k): ongnhe([(c[0]+R*math.cos(a), c[1]+R*math.sin(a), c[2]) for a in np.arange(n)*2*math.pi/n], r_, col, kin=True, **k)
# ═════ a · phòng học của Tí
W.zone('a'); X0, X1, ZF, ZB, H = -3.0, 3.0, -.35, -3.25, 2.18; WX, WY, WR = -1.35, 1.54, .55; TU = '#e2f3ee'
tuongtron(X0, X1, ZB, H, WX, WY, WR, TU)
for s, xx in ((1, X0), (-1, X1)):
    W.mesh([(xx,0,ZB),(xx,0,ZB+2.3),(xx,H,ZB+2.3),(xx,H,ZB)], [(0,1,2,3)], '#eef8f2', 'architecture', 'plaster', flip_to=(s,0,0)); W.mesh([(xx-s*.12,0,ZB),(xx-s*.12,0,ZB+2.3),(xx-s*.12,H,ZB+2.3),(xx-s*.12,H,ZB)], [(0,1,2,3)], KEM, 'architecture', 'plaster', flip_to=(-s,0,0))
    W.box((xx-s*.06, H/2, ZB+2.3), (.16,H,.1), '#fffaf0', 'trim'); W.block(xx-s*.06, ZB+1.15, .10, 1.15); W.box((xx-s*.02, H/2, ZF-.02), (.15,H,.15), '#fffaf0', 'trim'); W.box((xx-s*.02, .1, ZF-.02), (.23,.2,.23), '#7fb0c8', 'trim'); W.block(xx-s*.02, ZF-.02, .13)
W.mesh([(X0-.1,.05,ZF+.08),(X1+.1,.05,ZF+.08),(X1+.1,.05,ZB),(X0-.1,.05,ZB)], [(0,1,2,3)], '#e6eef6', 'wood', 'deck', flip_to=(0,1,0)); W.box((0,.015,ZF+.1), (6.24,.09,.08), '#a87c64', 'stone')
W.box((0, H+.02, ZF-.02), (6.3,.16,.16), '#fffaf0', 'trim'); W.box((0, .09, ZB+.02), (5.98,.14,.05), '#fffaf0', 'trim'); W.box((0, H-.06, ZB+.03), (5.98,.10,.06), '#fffaf0', 'trim')
W._rp = 'roofo'; W._roof(X0, X1, ZF, ZB, H, 3.02, 'x', .34, *RED_, trimcol='#fffaf0'); W._rp = 'roof'
for xx, s in ((X0, -1), (X1, 1)): W.mesh([(xx,H,ZF),(xx,H,ZB),(xx,3.02,(ZF+ZB)/2)], [(0,1,2)], KEM, 'architecture', 'plaster', flip_to=(s,0,0))
W.clear(-3.15, 3.15, -3.45, -.15); W.deck(X0-.1, X1+.1, ZB, ZF+.08, .05); W.block(0, ZB-.05, 3.0, .1)
# cửa sổ mái tròn nhỏ, ống khói
DX, DY = 1.25, 2.72; W.add([extr([(-.34,2.26),(.34,2.26),(.34,2.80),(.24,2.98),(0,3.08),(-.24,2.98),(-.34,2.80)], .70, (DX,0,-.72))], KEM, 'architecture', res=.8)
ongnhe([(DX-.44,2.74,-.72),(DX-.30,2.98,-.72),(DX,3.13,-.72),(DX+.30,2.98,-.72),(DX+.44,2.74,-.72)], .001, '#e07c68'); W.mesh([(DX+a,y,z) for z in (-.28,-1.15) for a, y in ((-.46,2.72),(-.31,3.00),(0,3.15),(.31,3.00),(.46,2.72))], [(i,i+1,i+6,i+5) for i in range(4)], '#e07c68', 'roofo', flip_to=(0,1,0))
ongnhe([(DX-.44,2.71,-.28),(DX-.30,2.98,-.28),(DX,3.13,-.28),(DX+.30,2.98,-.28),(DX+.44,2.71,-.28)], .038, '#fffaf0', 6); vongnhe((DX,DY,-.35), .19, .036, '#fffaf0', 22); W.add([cyl((DX,DY,-.375), (DX,DY,-.345), .18, n=24)], '#8ccbe8', 'trim', res=.6); W.box((DX,DY,-.335), (.36,.025,.02), '#fffaf0', 'trim'); W.box((DX,DY,-.335), (.025,.36,.02), '#fffaf0', 'trim')
W.box((-1.75, 3.05, -2.25), (.38,.7,.38), '#f0b49c', 'stone', 'brick'); W.box((-1.75, 3.42, -2.25), (.50,.09,.50), '#fff4e4', 'stone')
# bàn học sát tường, chừa lòng cho ngăn kéo (giữa bàn x -1.35, mặt trước z -2.42)
BX, BT = -1.35, .66; W.mark('ban', A*0+BX, BT, -2.80); W.mark('ngan', BX, .485, -2.42)
W.box((BX, BT-.022, -2.82), (1.86,.045,.84), '#f0c894', 'wood', r=.02); W.box((BX, BT+.004, -2.82), (1.78,.01,.76), '#fbe0b4', 'wood')
for s in (-1,1): W.box((BX+s*.66, .34, -2.84), (.44,.58,.76), '#4a88b2', 'wood', r=.02); W.box((BX+s*.66, .085, -2.84), (.46,.07,.78), '#3f7498', 'wood'); [W.box((BX+s*.66, y, -2.45), (.36,.20,.03), '#a8d4e4', 'wood', r=.012) for y in (.24,.49)]; [W.ball((BX+s*.66, y, -2.42), .024, '#f0b84c', res=.3) for y in (.24,.49)]
W.box((BX, .335, -2.84), (.90,.02,.74), '#e8c490', 'wood'); W.box((BX, .34, -3.18), (.90,.58,.03), '#b8dce4', 'wood'); W.block(BX, -2.84, .95, .44)
W.books(BX-.66, BT+.01, -3.02, 5, 1.1); W.books(BX-.62, BT+.01, -2.66, 3, 1.15, lying=True); W.cyl((BX+.74,BT,-3.05), .05, .12, '#f2a04c', res=.5); [W.add(cap((BX+.74,BT+.08,-3.05), (BX+.74+a,BT+.24+b,-3.05), .009), c, res=.3) for a, b, c in ((-.03,.02,'#e8604c'),(.02,.04,'#5a9cc0'),(.045,0,'#6cb85c'))]
W.add([cyl((BX+.42,BT,-3.06), (BX+.42,BT+.03,-3.06), .085), cap((BX+.42,BT+.03,-3.06), (BX+.52,BT+.30,-3.06), .013), cap((BX+.52,BT+.30,-3.06), (BX+.36,BT+.47,-2.98), .013)], '#e8604c', res=.45); W.add([cyl((BX+.37,BT+.47,-2.98), (BX+.30,BT+.37,-2.93), .045, .10, n=22)], '#f27a6a', res=.5); W.add(ell((BX+.305,BT+.375,-2.932), .07,.05,.07), '#fff0b0', 'glow', res=.4)
# ghế xoay dẹp sang bên
W.add([cyl((-2.56,.40,-2.05), (-2.56,.46,-2.05), .21, n=26)], '#4a8ab4', res=.6); W.add([cap((-2.56,.40,-2.05), (-2.56,.12,-2.05), .028)]+[cap((-2.56,.13,-2.05), (-2.56+.17*math.cos(a),.075,-2.05+.17*math.sin(a)), .018) for a in np.arange(5)*1.257], '#6c8ca8', res=.4); W.add([box((-2.74,.72,-2.12), .035,.17,.17,.03)], '#4a8ab4', res=.6); W.add([cap((-2.68,.43,-2.1), (-2.75,.62,-2.12), .02)], '#6c8ca8', res=.4); W.block(-2.6, -2.05, .26)
# tường: kệ, tranh, bản đồ sao, thước đo, hành tinh treo
rug(W, .05, -1.30, 3.3, 1.45, '#6fb0cc', '#fff4e0', '#2f6c98')
W.shelf(2.15, -3.05, 1.45, 1.55, .32, 3, '#437fa8', fill='books'); W.ball((1.75,1.72,-3.02), .11, '#f6c25c', res=.5); W.add([ring((1.75,1.72,-3.02), .17, .014, n=26)], '#e8907c', res=.5); W.vase(2.35, 1.60, -3.02, '#5a9cc0', '#f29eb6'); W.crate(2.72, -2.55, .36, col='#8cc4d4')
W.picture(.42, 1.62, ZB, .66, .52, 'star', '#5a94b0'); W.picture(1.08, 1.86, ZB, .42, .34, 'sea', '#f0b84c'); W.picture(1.06, 1.42, ZB, .40, .32, 'flower', '#e88a7a'); W.wallshelf(.42, 1.08, ZB, .78, 'plants', '#f0c894')
W.add([extr([(0,.30),(.085,.10),(.085,-.16),(-.085,-.16),(-.085,.10)], .05, (-2.55,1.62,ZB+.05))], '#fffaf0', res=.6); W.add([extr([(-.085,-.02),(-.085,-.18),(-.17,-.24)], .04, (-2.55,1.62,ZB+.05)), extr([(.085,-.02),(.085,-.18),(.17,-.24)], .04, (-2.55,1.62,ZB+.05)), extr([(0,.31),(.07,.13),(-.07,.13)], .065, (-2.55,1.62,ZB+.05))], '#f0705c', res=.5); W.add([cyl((-2.55,1.66,ZB+.07), (-2.55,1.66,ZB+.09), .045, n=18)], '#5a9cc0', res=.5); W.add([ell((-2.55,1.38,ZB+.06), .05,.09,.02)], '#ffc24c', res=.5)
for x, y, z, rr, c in ((.55,1.90,-1.9,.10,'#f0826c'), (.95,1.82,-2.1,.075,'#6cb0d8'), (1.35,1.90,-1.85,.13,'#f6c86c'), (.18,1.92,-2.2,.065,'#9cc87c')): W.add([ball((x,y,z), rr)], lambda P, n, c=c: mix(c, '#fff4e0', ss(np.sin(P[:,1]*60), .5, .9)*.45), res=.6); W.add([cap((x,y+rr,z), (x,2.25,z), .005)], '#e8dcd0', res=.2)
W.add([ring((1.35,1.90,-1.85), .20, .012, n=26)], '#e8907c', res=.5)
W.box((X0+.03, 1.0, -2.35), (.03,1.3,.16), '#ffe8a8'); [W.box((X0+.05, .45+.12*k, -2.35+.02*(k%2)), (.012,.012,.10), '#e88a6c', res=.3) for k in range(10)]
cushion(W, 2.45, .05, -.95, '#f6b84c', .26); cushion(W, 2.62, .05, -1.45, '#7cb8c8', .24)
# nắng in trên tường bàn và sàn
n_ = 24; W.mesh([(-.55+.52*math.cos(a), .072, -1.62+.30*math.sin(a)) for a in np.arange(n_)*2*math.pi/n_]+[(-.55,.072,-1.62)], [(i, (i+1) % n_, n_) for i in range(n_)], '#fff2c0', bake=False, flip_to=(0,1,0))
# vườn nhìn qua cửa sổ và quanh nhà
anhdao(-.55, -6.0, .95); W.tree(-3.4, -7.2, .8, 'round'); W.add([ell((WX+a, .25+b, -4.6), .16,.15,.14) for a, b in ((-.5,.55),(-.25,.62),(0,.52),(.28,.60),(.52,.5))], lambda P, n: mix('#4f9e5c', '#b4e07c', ss(n[:,1], -.4, .9)), 'foliage', res=.5); bloom(W, [(WX+a, .80+b, -4.44) for a, b in ((-.46,.02),(-.2,.06),(.06,-.02),(.3,.05),(.5,-.04))], .065, '#f59ab8')
anhdao(-5.2, -3.3, 1.0); W.tree(5.0, -4.6, .85, 'round'); W.fence(-6.6, -1.75, -3.75, -1.75, 'picket', '#fffaf0'); shr(W, -4.1, -1.35, .42, '#f59ab8'); shr(W, -5.0, -1.25, .36, '#fff0b8'); rosebush(W, -5.9, -1.15, .40, ('#f0788c',)); pt(W, -3.45, -.62, .17, .28, '#4a88a6', '#ffcf5c'); pt(W, 3.45, -.62, .17, .28, '#4a88a6', '#f28aa8')
W.add([cap((-4.55,0,-.35), (-4.55,.66,-.35), .04)], '#c89464', 'wood', res=.4); W.box((-4.55,.76,-.35), (.20,.20,.34), '#5a9cc0', r=.05); W.box((-4.43,.86,-.28), (.02,.14,.05), '#e8604c', r=.005)
deco.bike(W, 4.35, 0, -1.35, .95, '#4a94b8', 8); W.block(4.35, -1.35, .62, .22); shr(W, 5.5, -1.5, .40, '#fff0b8'); lavrow(W, 3.5, 5.6, -2.55); W.bunting((3.1,2.08,-.35), (6.2,2.0,-2.9), 9)
# ═════ b · hiên sau nhà và đồng hồ hoa
W.zone('b'); HX = -2.65
W.house(HX, -2.05, 5.2, 2.7, 2.30, 3.12, 'x', ('clapboard', '#fff4e2'), RED_, oh=.30, corner='#fffaf0', base='#cfe0e4', trimcol='#fffaf0', chimney=None)
W.mesh([(-5.35,.05,-.72),(.05,.05,-.72),(.05,.05,-2.05),(-5.35,.05,-2.05)], [(0,1,2,3)], '#ffffff', 'wood', 'deck', flip_to=(0,1,0)); W.box((HX,.015,-.70), (5.44,.09,.08), '#a87c64', 'stone'); W.deck(-5.35, .05, -2.05, -.72, .05); W.clear(-5.5, .2, -2.2, -.55)
W.door(-.62, -2.04, .78, 1.72, '#4a8cb0', y=.05); W.add([ring((-.62,1.42,-1.95), .14, .035, axis='z', n=22)], lambda P, n: mix('#5aa85c', '#b0dc78', ss(n[:,1], -.3, .8)), res=.5); bloom(W, [(-.62+.14*math.cos(a), 1.42+.14*math.sin(a), -1.91) for a in np.arange(6)*1.047], .045, '#f2849c')
for x in (-5.25, -.02): W.box((x, 1.18, -.84), (.12,2.3,.12), '#fffaf0', 'trim'); W.box((x,.15,-.84), (.2,.2,.2), '#7fb0c8', 'trim'); W.block(x, -.84, .12)
W.box((HX, 2.36, -.84), (5.5,.12,.12), '#fffaf0', 'trim'); [W.box((x, 2.44, -1.42), (.07,.09,1.4), '#fffaf0', 'trim') for x in np.linspace(-5.2, -.05, 9)]
climb(W, [(-5.25,.3+.25*k,-.84) for k in range(8)]+[(-5.1+.33*k,2.46,-.84) for k in range(5)], .13, '#c08ad8'); climb(W, [(-.02,.3+.25*k,-.84) for k in range(8)]+[(-.15-.33*k,2.46,-.84) for k in range(4)], .13, '#c08ad8')
for k in range(7):      # hoa tử đằng rủ
    x = (-4.95+.3*k) if k < 4 else (-1.0+.3*(k-4)); L_ = .26+.08*(k%3); W.add([ell((x+.02*math.sin(q*2), 2.36-L_*q/4, -.80), .060-.010*q,.055,.050-.008*q) for q in range(5)], lambda P, n: mix('#a87cd4', '#e4ccf8', ss(n[:,1]+nz3(P,12)*.4, -.4, .8)), 'foliage', res=.35)
bulbline(W, (-5.2,2.28,-.78), (-.05,2.28,-.78), 13, .10)
pt(W, -5.55, -.45, .18, .30, '#4a88a6', '#ffcf5c'); pt(W, .32, -1.2, .19, .32, '#e08a5c', '#f28aa8'); W.bench(-4.75, -1.72, .8, '#8cc4d4'); cushion(W, -4.75, .47, -1.66, '#f6b84c', .17)
# bệ đá và luống hoa đỡ đồng hồ: tâm mặt (3.0, 1.46, -2.55), ngả ra sau
KX, KZ = 3.0, -2.55; W.mark('dongho', KX, 1.46, KZ)
W.add([cyl((KX,0,KZ-.15), (KX,.20,KZ-.15), 1.72,1.66, n=40)], lambda P, n: mix('#cfc8d8', '#fbf0e0', ss(n[:,1]+nz3(P,7)*.3, -.5, .8)), 'stone', res=.9)
W.add([ell((KX,.16,KZ-.15), 1.50,.20,1.40)], lambda P, n: mix('#6cb05c', '#a8dc70', ss(nz3(P,5)+n[:,1]*.3, -.3, .6)), 'foliage', res=.7)
W.clay([([ell((KX*0,.62,-.62), 1.12,.95,.50), ell((-.7,.30,-.45), .55,.45,.45), ell((.7,.30,-.45), .55,.45,.45)], lambda P, n: mix('#5ca45c', '#a4d870', ss(n[:,1]+nz3(P,4)*.5, -.5, .9)))], (KX,0,KZ), voxel=.06, tris=900, prof='foliage'); W.block(KX, KZ-.15, 1.70, 1.45)
bloom(W, [(KX+1.56*math.sin(a), .30, KZ-.15+1.36*math.cos(a)) for a in np.linspace(-1.45,1.45,17)], .085, '#f59ab8'); bloom(W, [(KX+1.40*math.sin(a), .36, KZ-.15+1.22*math.cos(a)) for a in np.linspace(-1.35,1.35,15)], .070, '#fff4c0'); bloom(W, [(KX+1.58*math.sin(a), .26, KZ-.15+1.38*math.cos(a)) for a in np.linspace(-1.37,1.37,16)], .060, '#7c9ce8')
W.fence(.6, -4.3, 7.4, -4.3, 'picket', '#fffaf0'); anhdao(1.2, -5.2, 1.0); W.tree(6.6, -6.2, .85, 'round'); W.tree(-6.3, -4.6, .8, 'round')
gazebo(W, 4.6, -7.6, 1.15, 1.9, '#5f94b8'); shr(W, 1.05, -3.3, .40, '#fff0b8'); shr(W, 5.35, -3.2, .46, '#f59ab8'); shr(W, 6.1, -2.2, .38, '#c8a0e8'); rosebush(W, .95, -2.0, .34, ('#f0788c',)); lemon(W, 7.0, -1.25, .85); W.block(7.0, -1.25, .3)
W.add([cap((5.35,0,-.95), (5.35,.03,-.95), .0101)], '#a8744c', res=.2)
W.mark('kl1', 5.0, 0, -2.0); W.mark('kl2', 1.15, 0, -1.25)
# ═════ c · bãi cất cánh cuối vườn
W.zone('c'); PX, PZ_ = -1.9, -1.95; GX, GZ = 1.75, -1.75; W.mark('bai', PX, .05, PZ_); W.mark('cong', GX, 0, GZ)
n_ = 44; ring_ = lambda R0, R1, y, col: W.mesh([(PX+R*math.cos(a), y, PZ_+R*.92*math.sin(a)) for R in (R0,R1) for a in np.arange(n_)*2*math.pi/n_], [(i, (i+1) % n_, n_+(i+1) % n_, n_+i) for i in range(n_)], col, 'stone', flip_to=(0,1,0))
ring_(.01,.55,.030,'#8ccbe8'); ring_(.55,.95,.030,'#fff6e4'); ring_(.95,1.18,.030,'#f6c86c'); ring_(1.18,1.50,.030,'#fff6e4'); ring_(1.50,1.66,.026,'#7fb0c8'); W.clear(PX-1.7, PX+1.7, PZ_-1.6, PZ_+1.6)
for k in range(12): a = k*math.pi/6; W.add([ell((PX+1.58*math.cos(a), .055, PZ_+1.46*math.sin(a)), .055,.045,.055)], '#ffe08a' if k % 2 else '#ffb0a0', 'glow', res=.4)
# lối gạch tròn tới cổng, sân trước cổng
for x, z in ((-.05,-1.25),(.42,-1.02),(.9,-.95)): W.add([cyl((x,-.02,z), (x,.022,z), .20,.19, n=12)], '#f4e4d4', 'stone', smooth_=15)
W.mesh([(GX+1.35*math.cos(a), .018, GZ+.1+1.05*math.sin(a)) for a in np.arange(n_)*2*math.pi/n_]+[(GX,.018,GZ+.1)], [(i, (i+1) % n_, n_) for i in range(n_)], lambda P, n: mix('#f6ead8', '#dcd0e0', ss(np.hypot(P[:,0]-GX-C,P[:,2]-GZ-.1), .6, 1.3)), 'stone', flip_to=(0,1,0)); W.clear(GX-1.4, GX+1.4, GZ-1.9, GZ+1.2)
# vòm cổng bằng đá trắng, hoa leo; lòng trong nửa rộng 1.13
VO = [(GX-1.30,-.05,GZ), (GX-1.30,.6,GZ)]+[(GX+1.30*math.cos(a), 1.12+1.30*math.sin(a), GZ) for a in np.linspace(math.pi, 0, 15)]+[(GX+1.30,.6,GZ), (GX+1.30,-.05,GZ)]
ongnhe(VO, .135, lambda P, n: mix(mix('#a8b4d0', '#fff8ee', ss(n[:,1]*.5+n[:,2]*.6, -.5, .6)), '#cfd4e6', ss(nz3(P,9), .15, .4)*.5), 11, 'stone')
for s in (-1,1): W.box((GX+s*1.30, .13, GZ), (.42,.26,.40), '#7fb0c8', 'stone', r=.04); W.block(GX+s*1.30, GZ, .22, .22)
climb(W, [(GX+1.42*math.cos(a), 1.12+1.42*math.sin(a), GZ-.02) for a in np.linspace(2.75, .4, 11)]+[(GX-1.46,y,GZ) for y in (.45,.8,1.15)]+[(GX+1.46,y,GZ) for y in (.5,.9)], .135, '#f59ab8')
W.add([extr(star(.17,.075), .07, (GX,2.66,GZ+.06))], '#ffd24a', res=.6)
# đồi cỏ sau cổng, cối xay gió nhỏ, khinh khí cầu, cây, cờ
W.clay([([ell((0,-.3,0), 4.6,2.15,2.6), ell((3.4,-.4,.4), 2.8,1.5,2.0)], lambda P, n: mix(mix('#5eac5c', '#a8dc6c', ss(n[:,1]+nz3(P,.9)*.4, .2, 1.0)), '#c8ec88', ss(nz3(P, 1.7, 4), .15, .5)*.5))], (2.3, 0, -8.6), voxel=.17, tris=1100, prof='foliage'); W.block(2.6, -8.4, 5.6, 2.3)
bloom(W, [(2.3+a, h_, -8.6+d_) for a, h_, d_ in ((-2.6,1.05,1.9),(-1.9,1.30,1.8),(-1.1,1.45,1.9),(2.0,1.35,1.85),(2.7,1.0,2.0),(-3.3,.75,1.7),(3.6,.85,2.1))], .13, '#fff4c0')
deco.windmill(W, -4.6, -6.4, .95); W.block(-4.6, -6.4, .9)
def khicau(x, y, z, s=1.0, c0='#f0826c', c1='#fff6e4'):      # khinh khí cầu đồ chơi trên trời
    W.add(lathe(curve([(.001,1.35*s),(.55*s,1.22*s),(.86*s,.72*s),(.74*s,.20*s),(.34*s,-.35*s),(.18*s,-.52*s)],4), (x,y,z), n=30), lambda P, n: mix(c0, c1, ss(np.sin(np.arctan2(P[:,2]-z, P[:,0]-x-W.x0)*6), -.15, .15)), 'distant', bake=False, res=.8)
    W.box((x,y-1.0*s,z), (.34*s,.26*s,.34*s), '#c89464', 'distant', bake=False); [W.add([cap((x+a*.15*s,y-.88*s,z), (x+a*.2*s,y-.5*s,z), .012*s)], '#a87c5c', 'distant', bake=False, res=.2) for a in (-1,1)]
khicau(-7.0, 5.4, -15, 1.25, '#5f9ccc'); khicau(6.2, 6.4, -19, 1.35); khicau(.3, 7.4, -24, 1.1, '#f6b84c')
W.fence(-6.8, -3.9, -3.3, -3.9, 'picket', '#fffaf0'); W.fence(4.4, -2.9, 7.6, -2.9, 'picket', '#fffaf0'); anhdao(-6.0, -2.8, .95); anhdao(5.9, -4.1, 1.05)
shr(W, -4.5, -1.6, .42, '#f59ab8'); shr(W, 3.75, -1.5, .40, '#c8a0e8'); shr(W, 4.7, -1.2, .36, '#fff0b8'); rosebush(W, -5.5, -1.35, .40, ('#f0788c',)); shr(W, -.15, -3.7, .44, '#fff0b8'); rosebush(W, 3.6, -3.1, .42, ('#ffb060',)); shr(W, -3.9, -3.1, .40, '#c8a0e8')
for x, z, c in ((-4.1,-.85,'#f0826c'), (3.55,-.75,'#5f9ccc')):      # chong chóng
    W.add([cap((x,0,z), (x,1.05,z), .022)], '#fffaf0', res=.4); [W.add([ell((x+.13*math.cos(a), 1.05+.13*math.sin(a), z+.04), .13,.055,.02,(0,0,math.degrees(a)))], cc, res=.5) for a, cc in zip(np.arange(4)*math.pi/2+.4, (c,'#ffd85a',c,'#fffaf0'))]; W.ball((x,1.05,z+.07), .035, '#ffd24a', res=.35); W.block(x, z, .1)
W.cyl((-3.55,0,-3.5), .035, 2.5, '#fffaf0', res=.4); W.cyl((.25,0,-3.3), .035, 2.3, '#fffaf0', res=.4); W.bunting((-3.55,2.5,-3.5), (.25,2.3,-3.3), 11); W.block(.25, -3.3, .1)
lavrow(W, 4.2, 6.6, -2.3)
# ═════ nối các khu, xa
W.zone('all', 0)
for x, z, s in ((-18.9,-4.4,.85), (-6.0,-7.4,.85), (18.9,-4.2,.85), (-16,-8.2,.8)): W.tree(x, z, s, 'round')
for x, z, f in ((-18.2,-1.5,'#fff0b8'), (18.4,-1.4,'#f59ab8'), (-6.3,-2.2,'#c8a0e8')): shr(W, x, z, .42, f)
W.orchard(n=5); W.forest(.5, s=.8); W.mountains('soft'); W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
