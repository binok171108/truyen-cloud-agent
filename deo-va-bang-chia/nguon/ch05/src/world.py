# Chương 5 · Cửa hàng của Bé Dẻo.  a: chợ ô vải tròn, cây bàng to, giếng nước, tiệm bé xíu (x -12) · b: quảng trường nhỏ lát hoa, vòm hoa giấy, bậc gỗ trước máy bán hàng (x 0) · c: công viên, vòi phun, cầu vòm, cây trụi lá (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from worldlib import _sbox
from deco import archbridge, gazebo, cushion, climb, bike, reeds
W = World('/home/user/book/ch05', margin=17, zones=dict(a=-12, b=0, c=12), theme='olive', seed=505, path='paving', theme_over=dict(ground=['#a4c85c','#c4dc78','#8cb454'], leaf=['#478a6a','#74ac68','#a4c86c','#d0e094'], grass=['#d8ec84','#aed063','#84b454','#588e4e'], flowers=dict(lavender=1.5, butter=1.0, pink=.9, daisy=.6)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886'
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', plant, ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def shr(W, x, z, s=.4, fl=None):
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, nn: mix('#3f9454', '#a8dc62', ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.24)
    if fl: q = [W.rs.uniform(.45,.95) for _ in range(8)]; dots(W, [(x+math.cos(math.pi*(k+.5)/8)*q[k]*s, y+(.57+.5*math.sin(math.pi*(k+.5)/8)*q[k])*s, z+.50*s-.16*s*q[k]) for k in range(8)], .046, fl)
def bonhoa(cx, y, z, w):
    W.box((cx,y,z), (w,.16,.20), '#c49464', 'wood'); m = int(w/.15)
    W.add([ell((cx-w/2+.10+.20*i, y+.10, z), .12,.075,.10) for i in range(int((w-.05)/.2))], lambda P, n: mix('#3f9454', '#94d054', ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    for j, f in enumerate(('#f29eb6','#fff6ec','#ffd85a')): dots(W, [(cx-w/2+.07+(w-.14)*k/(m-1), y+.17+.03*(k%2), z+.07-.05*(k%2)) for k in range(m) if k % 3 == j], .045, f)
def dutron(x, z, y, r, c0, c1, n=10):      # ô vải tròn của sạp chợ, mép lượn, không đổ bóng để mặt người sáng
    q = lambda t, k, h: (x+r*k*math.sin(t), h, z+r*k*.86*math.cos(t)); W.cyl((x,W._floor(x,z),z), .034, y-.05, CR, prof='trim', res=.35)
    for k in range(n):
        a, b = k*2*math.pi/n, (k+1)*2*math.pi/n; m = (a+b)/2; c = c0 if k % 2 else c1
        W.mesh([(x,y+.10,z), q(a,.55,y-.02), q(b,.55,y-.02), q(a,1,y-.26), q(b,1,y-.26), q(m,1.02,y-.42)], [(0,1,2),(1,3,4,2),(3,5,4)], c, 'distant', flip_to=(0,1,0), bake=False)
        W.mesh([(x,y+.07,z), q(a,.99,y-.27), q(b,.99,y-.27)], [(0,1,2)], mix(c, '#fff4dc', np.array([.35]))[0] if 0 else '#fff2dc', 'distant', flip_to=(0,-1,0), bake=False)
    W.ball((x,y+.13,z), .055, YE, res=.4)
def bangtro(x, z, s=1.0):      # cây bàng trụi lá: thân to, cành tầng tầng xòe ngang như cái ô nhiều lớp; cành trùng với tán t1..t6 (props.py: tan)
    y = W.h(W.x0+x, z); bk = lambda P, n: mix('#7c6470', mix('#a07c64', '#c8a488', ss(n[:,0]*-.5+n[:,1]*.5, -.2, .8)), ss(n[:,2]*.6-n[:,0]*.4+nz3(P*np.array([1,.25,1]), 9)*.5, -.7, .4)); p = lambda a, b, c: (x+a*s, y+b*s, z+c*s)
    W.add([cyl(p(0,-.05,0), p(.02,.55,0), .235*s, .175*s, n=16), cyl(p(.02,.55,0), p(-.02,1.7,0), .175*s, .125*s, n=14), cyl(p(-.02,1.7,0), p(0,2.6,0), .125*s, .075*s, n=12), cyl(p(0,2.6,0), p(.03,3.35,0), .075*s, .025*s, n=9)]+[ell(p(.27*math.cos(a), .02, .24*math.sin(a)), .16*s, .10*s, .10*s, (0,-math.degrees(a),0)) for a in (.4,1.5,2.7,3.9,5.3)], bk, 'wood', res=.55)
    C = [((0,1.55),(-1.25,2.12,.12)), ((0,1.60),(1.25,2.18,.14)), ((0,1.75),(.05,2.35,.62)), ((0,2.25),(-.80,2.76,.10)), ((0,2.30),(.85,2.82,.05)), ((0,2.7),(-.40,3.28,-.10)), ((0,2.75),(.45,3.30,.05)), ((0,1.9),(-.6,2.3,-.55)), ((0,1.95),(.7,2.35,-.5))]; L = []
    for (a, b), (cx, cy, cz) in C:
        m = (cx*.55, b+(cy-b)*.35, cz*.5); L += [cyl(p(a,b,0), p(*m), .060*s, .042*s, n=8), cyl(p(*m), p(cx,cy,cz), .042*s, .014*s, n=7)]; g = 1 if cx > 0 else -1
        L += [cyl(p(*m), p(m[0]+g*.12, m[1]+.34, m[2]+.10), .022*s, .008*s, n=5), cyl(p(m[0]+(cx-m[0])*.5, m[1]+(cy-m[1])*.5, m[2]+(cz-m[2])*.5), p(cx-g*.05, cy-.20+.02, cz+.16), .018*s, .007*s, n=5)]
    W.add(L, bk, 'wood', res=.6, bake=False); W.block(x, z, .24*s); W.clear(x-.35, x+.35, z-.35, z+.35)
def cuon(x, y, z, L, r, c, c2=None, yaw=0):      # cuộn vải nằm, đầu cuộn quay ra trước
    W.add(cap((0,r,-L/2), (0,r,L/2), r*.92), c, at=(x,y,z), yaw=yaw, res=.42); W.add([cyl((0,r,L/2+r*.72), (0,r,L/2+r*.98), r*.62, n=12)], c2 or CR, at=(x,y,z), yaw=yaw, res=.5)
def khoi(x, y, z, s, c, yaw=0): W.add(_sbox((0,s/2,0), s/2,s/2,s/2,(0,0,0)), lambda P, n: mix(mix(c, '#5a4a6a', np.array([.12]))[0], mix(c, '#ffffff', np.array([.22]))[0], ss(n[:,1]*.6+n[:,2]*.6, -.4, .7)), at=(x,y,z), yaw=yaw)
def ghem(x, z, w, col): y = W._floor(x, z); W.box((x,y+.27,z), (w,.055,.34), col, 'wood'); W.add([box((x+s*w*.40,y+.13,z), .035,.13,.13,.01) for s in (-1,1)], '#8e6656', 'wood', res=.4); W.block(x, z, w/2, .17); W.clear(x-w/2,x+w/2,z-.2,z+.2)
# ═════ a · chợ ô vải tròn
W.zone('a')
W.paving(-4.9, 4.9, -3.1, -.05, 'paving', '#f8ecd4'); W.add([box((x,.022,-.05), .30,.022,.05,.012) for x in np.arange(-4.6, 4.9, .62)], '#e0cba8', 'stone', res=.35)
bangtro(-1.9, -2.2); W.add([ell((-1.9+.52*math.cos(a), .05, -2.2+.46*math.sin(a)), .115,.075,.085) for a in np.linspace(0, 6.283, 13)[:-1]], lambda P, n: mix('#c4b498', '#f6ecd8', ss(n[:,1], -.2, .8)), 'stone', res=.35)      # vòng đá quanh gốc
# tiệm bé xíu của Bé Dẻo: nhà gỗ nhỏ như cái tủ đồ chơi, mái cong hình cái nơ
SX = 1.15
W.box((SX,.055,-2.35), (2.25,.11,1.05), '#f0d8b0', 'wood', 'deck'); W.deck(SX-1.1, SX+1.1, -2.85, -1.84, .11); W.box((SX,1.02,-2.93), (2.20,1.84,.08), '#fde4d8', 'architecture', 'clapboard')
for s in (-1,1): W.box((SX+s*1.08,1.02,-2.42), (.08,1.84,1.02), '#fde4d8', 'architecture', 'clapboard'); W.box((SX+s*1.08,1.0,-1.86), (.12,1.98,.12), CR, 'trim'); W.block(SX+s*1.08, -2.42, .07, .55)
W.block(SX, -2.93, 1.08, .07)
W.add([box((SX,.93,-2.72), .92,.022,.13,.006), box((SX,.56,-2.72), .92,.022,.13,.006)], WD, 'wood', res=.4); W.box((SX,.30,-2.78), (1.84,.44,.18), '#8cc8c4', 'wood')
W.box((SX,.185,-1.55), (1.40,.37,.30), '#6cb4b8', 'wood'); W.box((SX,.3725,-1.55), (1.52,.030,.40), CR, 'wood'); W.add([ell((SX-.52+.26*k,.20,-1.395), .085,.085,.012) for k in range(5)], YE, res=.4); W.add([ell((SX-.52+.26*k,.20,-1.385), .042,.042,.012) for k in range(5)], CO, res=.35); W.block(SX, -1.55, .72, .17); W.clear(SX-1.2, SX+1.2, -3.0, -1.3)
for k in range(12):      # mái hiên sọc lượn, không che nắng
    a, b = SX-1.32+.22*k, SX-1.10+.22*k; c = '#f0907c' if k % 2 else CR; W.mesh([(a,2.12,-2.35),(b,2.12,-2.35),(b,1.93,-1.42),(a,1.93,-1.42),((a+b)/2,1.79,-1.41)], [(0,3,2,1),(3,4,2)], c, 'distant', flip_to=(0,.7,.7), bake=False); W.mesh([(a,2.10,-2.35),(b,2.10,-2.35),(b,1.91,-1.42),(a,1.91,-1.42)], [(0,1,2,3)], '#fff2dc', 'distant', flip_to=(0,-1,0), bake=False)
W.box((SX,2.14,-2.62), (2.50,.10,.80), '#f0907c', 'distant', bake=False)
W.add([ell((SX+s*.42,2.56,-2.45), .42,.27,.16,(0,0,s*20)) for s in (-1,1)], lambda P, n: mix('#e87c94', '#fbc4d0', ss(n[:,1]*.7+n[:,2]*.5, -.6, .9)), 'distant', bake=False, res=.5); W.add(ell((SX,2.48,-2.40), .16,.17,.16), '#f0826c', 'distant', bake=False, res=.4)
W.sign('Tiệm Bé Dẻo', (SX, 2.08, -1.38), 1.36, .29, bg='#3f8fa8')
W.rug(SX, -1.02, 1.9, .62, '#f6b8a8', '#fff6e6', '#6cb4c0', y=.016); W.picture(SX-.55, 1.45, -2.88, .42, .34, 'flower', '#f6c05c'); W.picture(SX+.52, 1.45, -2.88, .42, .34, 'boat', '#8cc8c4'); clockL(W, SX, 1.50, -2.87, .13, '#f0826c')
pt(W, SX-1.42, -1.70, .17, .28, '#4a88a6', fl='#ffd85a'); pt(W, SX+1.42, -1.62, .17, .28, '#f0a878', fl='#f29eb6')
# sạp vải của bác Tanaka dưới ô lam nhạt
TX = 3.75; dutron(TX, -2.25, 2.25, 1.15, '#8cc4dc', '#fff6e6'); W.table(TX, -1.95, 1.55, .58, .52, col=WD); W.box((TX,.40,-1.655), (1.58,.26,.012), '#fff2dc'); W.add([extr([(-.09,0),(.09,0),(0,-.10)], .010, (TX-.70+.20*k,.30,-1.650)) for k in range(8)], '#6cb4c0', res=.4)
for i, c in enumerate(('#f0826c','#6cb4c0','#f2b84c','#f29eb6','#8cc45c','#b49cdc')): cuon(TX-.62+.245*i, .53, -1.95, .36, .085, c, c2='#fff4dc')
for i, c in enumerate(('#f6c05c','#e87c94','#5aa4b8')): cuon(TX-.46+.45*i, .685, -1.98, .34, .080, c, c2='#fff4dc')
for i, c in enumerate(('#f0a08c','#8cc8d0','#f6d488')): W.add(cap((TX+.95,.09,-2.35+.24*i-.2), (TX+.95+.05*i,.80+.06*i,-2.42+.24*i-.2), .075), c, res=.42)
W.block(TX+.96, -2.3, .12, .35)
# sạp hoa quả dưới ô hồng, bên trái
QX = -4.15; dutron(QX, -2.55, 2.10, 1.05, '#f4b0bc', '#fff6e6'); W.table(QX, -2.30, 1.45, .62, .44, col=WD); W.box((QX,.32,-1.985), (1.48,.22,.012), '#fff2dc')
for i, (c, c2) in enumerate((('#f2a83c','#ffd484'), ('#e8604c','#f8a08c'), ('#8cc45c','#cce89c'))):
    x = QX-.46+.46*i; W.box((x,.475,-2.27), (.40,.09,.44), '#d8a868', 'wood'); W.add([ell((x-.12+.12*(k%3),.545+(.06 if k > 8 else 0),-2.42+.12*(k//3 if k < 9 else .6)+(.0 if k < 9 else .06)), .066) for k in range(11)], (lambda a, b: lambda P, n: mix(a, b, ss(n[:,1]*.7+n[:,2]*.4, -.5, .9)))(c, c2), res=.24)
wbasket(W, QX+.98, -2.05, .18, .22, '#d8a868', fill='#f6c05c'); W.block(QX+.98, -2.05, .18)
# giếng nước có mái nhỏ
GX, GZ = -3.75, -1.05; W.add([ell((GX+.34*math.cos(a), .10+.15*r, GZ+.30*math.sin(a)), .115,.085,.09) for r in range(3) for a in np.linspace(.26*r, 6.283+.26*r, 12)[:-1]], lambda P, n: mix('#b4a894', '#f3ece0', ss(n[:,1]*.6+n[:,2]*.4, -.4, .8)), 'stone', res=.32); W.add(cyl((GX,.36,GZ), (GX,.40,GZ), .30, n=18), '#8bcfec', res=.6)
for s in (-1,1): W.cyl((GX+s*.40,.1,GZ), .030, 1.12, '#a8785c', prof='wood', res=.4)
W.mesh([(GX-.56,1.16,GZ+.36),(GX+.56,1.16,GZ+.36),(GX+.56,1.46,GZ),(GX-.56,1.46,GZ)], [(0,1,2,3)], '#e47e68', 'roof', 'tiles', flip_to=(0,.7,.7)); W.mesh([(GX-.56,1.16,GZ-.36),(GX+.56,1.16,GZ-.36),(GX+.56,1.46,GZ),(GX-.56,1.46,GZ)], [(0,1,2,3)], '#e47e68', 'roof', 'tiles', flip_to=(0,.7,-.7)); W.add([cap((GX-.42,1.0,GZ),(GX+.42,1.0,GZ), .035), cap((GX+.42,1.0,GZ),(GX+.52,.92,GZ), .016)], '#c49464', 'wood', res=.4); W.add([cap((GX,.98,GZ),(GX,.66,GZ), .008), cyl((GX,.50,GZ),(GX,.66,GZ), .075,.095, n=12)], BL, res=.5); W.block(GX, GZ, .44, .40); W.clear(GX-.5,GX+.5,GZ-.45,GZ+.45)
# dãy nhà phố chợ phía sau, cờ, đèn
W.house(-5.4, -5.4, w=3.4, d=2.4, wh=2.2, rh=3.5, axis='x', wall=('plaster', '#d8efe4'), roof=('tiles', '#e88a74')); W.window(-6.2, 1.25, -5.4, .7, .8, shutters='#458a88'); W.door(-5.1, -5.4, .8, 1.7, '#3c80a6'); W.window(-4.2, 1.25, -5.4, .7, .8, shutters='#458a88'); bonhoa(-4.2, .76, -5.28, .9)
W.house(.9, -6.0, w=3.0, d=2.4, wh=2.4, rh=4.0, axis='z', wall=('plaster', '#fff0d6'), roof=('tiles', '#5fa4b4')); W.window(.9, 2.6, -6.0, .6, .7, shutters='#e0895c')
W.house(4.6, -5.6, w=3.2, d=2.4, wh=2.1, rh=3.3, axis='x', wall=('plaster', '#fde0d4'), roof=('tiles', '#e8a070')); W.window(3.8, 1.2, -5.6, .7, .8, shutters='#3c80a6'); W.door(4.7, -5.6, .8, 1.7, '#458a88'); W.window(5.6, 1.2, -5.6, .7, .8, shutters='#3c80a6'); bonhoa(5.6, .72, -5.48, .9)
W.bunting((-5.2,2.55,-3.5), (-.6,2.75,-3.6), 14, .30); W.bunting((2.7,2.75,-3.5), (6.2,2.6,-3.5), 12, .28); W.lamp(-5.6, -2.9, 2.0, '#4f7a8c'); W.lamp(5.55, -2.95, 2.0, '#4f7a8c')
ghem(-5.5, -1.30, .9, '#5aa4b8'); W.crate(-3.0, -2.85, .34); W.crate(2.55, -2.62, .32); W.sack(2.62, -2.10, .22); shr(W, -5.75, -2.35, .40, fl='#f8c0d0'); shr(W, 5.6, -1.5, .46, fl='#fff0b0'); W.tree(-7.0, -3.7, 1.05); W.tree(7.3, -4.4, 1.05); pt(W, 5.0, -.75, .18, .3, '#4a88a6', fl='#f29eb6'); pt(W, -4.75, -.70, .17, .28, '#f0a878', fl='#ffd85a')
# xóm sáu nhà bên trái chợ (nhà là đồ vật 'xom' ở props.py, gốc -9.6): con đường lát, chỗ đặt nhà, cây sau nhà
W.paving(-13.4, -4.9, -1.95, -.05, 'paving', '#f8ecd4'); W.add([box((x,.022,-.05), .30,.022,.05,.012) for x in np.arange(-13.1, -4.8, .62)], '#e0cba8', 'stone', res=.35); W.clear(-13.4, -6.2, -3.4, -.02)
for u in (2.8, 1.7, .57, -.57, -1.7, -2.8): W.block(-9.6+u, -2.86+.105*u*u, .52, .34)
W.tree(-10.6, -5.0, 1.1); W.tree(-13.6, -4.4, 1.0); W.lamp(-5.95, -1.75, 1.9, '#4f7a8c')
# ═════ b · quảng trường nhỏ, vòm hoa giấy
W.zone('b')
W.add(cyl((0,-.02,-1.62), (0,.030,-1.62), 2.35, n=40), '#f3e6cc', 'stone', 'paving', res=1); W.deck(-2.2, 2.2, -3.5, -.05, .0); W.clear(-2.5, 2.5, -3.9, -.02)
W.add([box((1.92*math.cos(a),.034,-1.62+1.92*math.sin(a)), .15,.006,.060,.004,(0,-math.degrees(a)+90,0)) for a in np.linspace(0, 6.283, 33)[:-1]], '#e8a08c', 'stone', res=.3); W.add([box((2.24*math.cos(a),.034,-1.62+2.24*math.sin(a)), .12,.006,.045,.004,(0,-math.degrees(a)+90,0)) for a in np.linspace(0, 6.283, 41)[:-1]], '#8cbcc4', 'stone', res=.3)
W.box((-1.00,.11,-.78), (.54,.22,.42), '#e2b886', 'wood', 'deck'); W.box((-1.00,.222,-.78), (.58,.022,.46), '#fff2dc', 'wood'); W.add([ell((-1.0,.12,-.565), .055,.055,.010)], CO, res=.4); W.deck(-1.27, -.73, -.99, -.57, .235); W.clear(-1.35,-.65,-1.05,-.5)      # bục cho vua đứng
# tường vườn cong phía sau và vòm hoa
W.box((-3.45,.55,-3.55), (2.2,1.10,.20), '#f6ead2', 'architecture', 'stonewall'); W.box((3.45,.55,-3.55), (2.2,1.10,.20), '#f6ead2', 'architecture', 'stonewall'); W.box((-3.45,1.13,-3.55), (2.3,.08,.30), CR, 'trim'); W.box((3.45,1.13,-3.55), (2.3,.08,.30), CR, 'trim')
for s in (-1,1): W.box((s*2.25,.82,-3.45), (.24,1.64,.24), CR, 'trim'); W.ball((s*2.25,1.72,-3.45), .13, '#8cbcc4', res=.5)
A_ = [(2.25*math.cos(a), 1.62+1.05*math.sin(a), -3.45) for a in np.linspace(0, math.pi, 17)]; W.add(tube(A_, .040), '#6ca49c', 'trim', res=.45)
climb(W, A_[1:-1], .17, '#f07aa8', n=3); climb(W, [(-2.25,.5+.25*k,-3.32) for k in range(5)], .12, '#f07aa8', n=2)
bonhoa(-3.45, 1.24, -3.55, 1.9); bonhoa(3.45, 1.24, -3.55, 1.9)
# quán nước ô vàng bên phải, sạp báo bên trái
dutron(3.55, -2.30, 2.08, .98, '#f6cc74', '#fff6e6'); W.table(3.55, -2.05, .9, .60, .46, col='#fff2dc', round_=True); W.teaset(3.55, .47, -2.05, '#f0826c', 1.0); stool(W, 2.95, -2.30, c='#5aa4b8'); stool(W, 4.25, -2.20, c='#f0826c')
NX = -3.55; W.box((NX,.62,-2.35), (1.12,1.24,.62), '#8cc4c0', 'wood'); W.box((NX,1.27,-2.30), (1.24,.07,.80), CR, 'wood'); W.cyl((NX,1.30,-2.35), .60, .42, '#e88a74', r2=.05, prof='roof', res=.7); W.ball((NX,1.76,-2.35), .07, YE); W.box((NX,.86,-2.035), (.92,.52,.02), '#fff2dc')
for k in range(4): W.box((NX-.33+.22*k,.94,-2.015), (.17,.25,.012), ('#f6a898','#8cc8d8','#f6cc74','#a8d8a4')[k]); W.box((NX-.33+.22*k,.985,-2.006), (.12,.06,.006), CR); W.box((NX-.33+.22*k,.89,-2.006), (.12,.02,.006), '#8e7a80'); W.box((NX-.33+.22*k,.70,-2.015), (.17,.10,.012), ('#f6cc74','#f29eb6','#8cc8d8','#f6a898')[k])
W.box((NX,.30,-2.03), (.94,.36,.02), '#f6c05c'); W.block(NX, -2.35, .60, .36); W.clear(NX-.7,NX+.7,-2.8,-1.95)
W.lamp(-2.55, -3.0, 2.05, '#4f7a8c'); W.lamp(2.55, -3.0, 2.05, '#4f7a8c'); W.bench(-5.1, -1.7, 1.2, '#5aa4b8'); pt(W, -2.55, -2.05, .19, .32, '#4a88a6', fl='#ffd85a'); pt(W, 2.48, -2.10, .19, .32, '#f0a878', fl='#f29eb6'); pt(W, -4.45, -1.15, .18, .3, '#f0a878', fl='#f29eb6'); pt(W, 4.75, -1.20, .18, .3, '#4a88a6', fl='#ffd85a')
bike(W, 5.55, 0, -1.95, 1.0, '#e8604c', yaw=8); W.block(5.55, -1.95, .55, .12); shr(W, 5.7, -3.1, .48, fl='#f8c0d0'); shr(W, -5.5, -3.0, .48, fl='#fff0b0'); shr(W, -1.2, -3.9, .5, fl='#f8c0d0'); shr(W, 1.3, -3.9, .5, fl='#fff0b0'); W.tree(-4.9, -5.0, 1.15); W.tree(4.9, -5.2, 1.15); W.tree(-1.7, -6.6, 1.1); W.tree(2.2, -7.2, 1.2); W.tree(6.8, -4.0, .95); W.tree(-6.6, -3.6, .95)
# ═════ c · công viên
W.zone('c')
W.water(-6.2, -3.6, -5.6, -3.2, -.12, shore=.9); archbridge(W, -6.4, -3.3, -4.0, w=.8, rise=.62, col='#efe2cc', y=.04); reeds(W, -3.55, -3.35, n=7, h=.5); W.rock(-3.2, -3.0, .20)
W.box((-3.1,.045,-1.60), (1.80,.09,.95), '#f0dcc0', 'stone', 'paving'); W.clear(-4.1,-2.1,-2.15,-1.05); W.deck(-3.95,-2.25,-2.05,-1.13,.09)
bangtro(2.55, -2.1)
# vòi phun nước nhỏ
FX, FZ = 4.75, -2.55; ston = lambda P, n: mix('#b8b4ac', '#fbf4e6', ss(n[:,1]*.6+n[:,2]*.4+n[:,0]*-.2, -.5, .8))
W.add([lathe([(.95,0),(1.0,.06),(.95,.24),(1.02,.30),(.98,.34),(.86,.30),(.84,.14),(0,.14)], (FX,0,FZ), n=30), lathe([(.16,.10),(.10,.30),(.12,.62),(.42,.74),(.44,.80),(.38,.79),(0,.74)], (FX,0,FZ), n=22), lathe([(.06,.72),(.05,1.02),(.20,1.09),(.21,1.13),(0,1.10)], (FX,0,FZ), n=16)], ston, 'stone', res=.75)
W.add([cyl((FX,.20,FZ),(FX,.255,FZ), .86, n=26), cyl((FX,.75,FZ),(FX,.785,FZ), .385, n=18)], lambda P, n: mix('#5fb4d4', '#c4ecf4', ss(nz3(P, 7), -.3, .5)), res=.8)
for a in np.linspace(0, 6.283, 9)[:-1]: W.add(tube([(FX+r*math.cos(a), y, FZ+r*math.sin(a)) for r, y in ((.18,1.12),(.30,1.16),(.40,1.02),(.47,.82))], .013), '#d8f4fa', res=.3); W.add(tube([(FX+r*math.cos(a+.3), y, FZ+r*math.sin(a+.3)) for r, y in ((.42,.78),(.56,.76),(.66,.56),(.72,.26))], .012), '#d8f4fa', res=.3)
W.add([cap((FX,1.10,FZ),(FX,1.42,FZ),.016), ell((FX,1.44,FZ),.05,.03,.05)], '#d8f4fa', res=.35); W.block(FX, FZ, 1.0, .95); W.clear(FX-1.05,FX+1.05,FZ-1.0,FZ+1.0)
# chỗ dã ngoại: thảm, ghế thấp, đồ chơi công viên
W.rug(-.45, -1.05, 3.5, 1.35, '#f6b8a8', '#fff6e6', '#8cc8b8', y=.014)
wbasket(W, 1.45, -1.72, .19, .22, '#d8a868', fill='#f0826c'); W.block(1.45, -1.72, .2); cushion(W, -2.05, .02, -1.62, '#6cb4c0', .20)
W.bench(-1.55, -2.95, 1.3, '#5aa4b8'); W.lamp(-.45, -3.2, 2.0, '#4f7a8c'); W.bench(.85, -2.95, 1.2, '#f0907c')
def thu(x, z, s, kind):      # bụi cây tỉa hình thú trong chậu
    y = W.h(W.x0+x, z); W.add(lathe([(.15,0),(.20,.20),(.225,.21),(.225,.26),(0,.24)], (x,y,z), n=14), '#4a88a6' if kind else '#f0a878', res=.9); g = lambda P, n: mix('#3f9454', '#a4d85c', ss(n[:,1]+nz3(P,9)*.5, -.4, .9)); q = lambda a, b, c, r, ry=None, rz=None: ell((x+a*s,y+.26+b*s,z+c*s), r*s, (ry or r)*s, (rz or r)*s)
    W.add([q(0,.26,0,.24), q(0,.62,.03,.17)]+([q(-.08,.90,0,.05,.17), q(.08,.90,0,.05,.17), q(0,.60,.18,.05)] if kind else [q(-.15,.76,0,.07), q(.15,.76,0,.07), q(0,.58,.17,.07)]), g, 'foliage', res=.32); W.block(x, z, .22); W.clear(x-.3,x+.3,z-.3,z+.3)
thu(-4.65, -1.55, 1.0, 1); thu(3.55, -1.05, .9, 0); thu(6.3, -1.45, 1.0, 1)
W.fence(-2.7, -3.75, 3.6, -3.75, 'hedge' if 0 else 'picket'); shr(W, -5.6, -2.35, .46, fl='#f8c0d0'); shr(W, 3.35, -3.35, .44, fl='#fff0b0'); shr(W, 1.15, -4.2, .5, fl='#f8c0d0'); shr(W, 6.3, -2.9, .5, fl='#f8c0d0'); pt(W, .10, -2.45, .17, .28, '#4a88a6', fl='#ffd85a'); W.tree(4.6, -5.6, .95); W.tree(7.6, -3.9, 1.05); W.tree(-7.3, -4.4, 1.0)
W.house(-.8, -8.4, w=3.4, d=2.4, wh=2.0, rh=3.3, axis='x', wall=('plaster', '#fde0d4'), roof=('tiles', '#5fa4b4')); W.window(-1.6, 1.1, -8.4, .7, .7, shutters='#e0895c'); W.window(.0, 1.1, -8.4, .7, .7, shutters='#e0895c')
gazebo(W, 7.6, -5.4 if 0 else -6.4, r=1.1, h=1.8, roof_='#f0a08c')
W.zone('all', 0); forest_dry(W, .62, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
