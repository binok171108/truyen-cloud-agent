# Chương 4 · Vua đầu bếp tí hon.  a: gian bếp gạch men bạc hà của Nếp, cửa sổ tròn, giá xoong đồng (x -12) · b: sân lát gạch có bàn xoay lớn, kệ lọ, cột đèn, tiệm bánh phía sau (x 0) · c: lò gạch vòm, bàn ô vuông dưới giàn đèn dây, góc ngủ nhỏ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from kitchen import potrail, fridge, tilewall, jars, board, hood
from deco import counter, stove, cushion, dish
from worldlib import _sbox
W = World('/home/user/book/ch04', zones=dict(a=-12, b=0, c=12), theme='city', seed=404, path='tiles', theme_over=dict(flowers=dict(butter=1.1, pink=1.0, daisy=1.1, blue=.7)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, PK, WD, MI = '#fffaf0', '#4a88a6', '#458a88', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886', '#8cc8c4'
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (0,h*.92)], (x,y,z), n=14), col, res=1)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.07,3.64,5.21))], lambda P, n: mix('#3f9454', plant, ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    if fl: dots(W, [(x+math.cos(a)*r*.9, y+h+r*(.95+.40*(k%2)), z+math.sin(a)*r*.75+.05) for k, a in enumerate(np.linspace(0,6.28,9)[:-1])], .042, fl)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def shr(W, x, z, s=.4, fl=None, n=5):
    y = W.h(W.x0+x, z); W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, nn: mix('#3f9454', '#a8dc62', ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.24)
    if fl: q = [W.rs.uniform(.45,.95) for _ in range(8)]; dots(W, [(x+math.cos(math.pi*(k+.5)/8)*q[k]*s, y+(.57+.5*math.sin(math.pi*(k+.5)/8)*q[k])*s, z+.50*s-.16*s*q[k]) for k in range(8)], .046, fl)
def bonhoa(cx, y, z, w):
    W.box((cx,y,z), (w,.16,.20), '#c49464', 'wood'); m = int(w/.15)
    W.add([ell((cx-w/2+.10+.20*i, y+.10, z), .12,.075,.10) for i in range(int((w-.05)/.2))], lambda P, n: mix('#3f9454', '#94d054', ss(n[:,1], -.3, .8)), 'foliage', res=.2)
    for j, f in enumerate(('#f29eb6','#fff6ec','#ffd85a')): dots(W, [(cx-w/2+.07+(w-.14)*k/(m-1), y+.17+.03*(k%2), z+.07-.05*(k%2)) for k in range(m) if k % 3 == j], .045, f)
def ke(x, z, w, h, d, rows, col, fill): W.shelf(x, z, w, h, d, rows, col, fill); W.box((x,W._floor(x,z)+h/2+.02,z-d/2+.030), (w-.08,h-.08,.008), '#fff0d6')
def bao(x, z, s=1.0, t='#c49464'):      # bao bột
    y = W._floor(x, z); W.add([ell((x,y+.17*s,z), .17*s,.19*s,.13*s), ell((x,y+.36*s,z), .10*s,.05*s,.08*s)], lambda P, n: mix('#e0c8a0', '#fff4dc', ss(n[:,1]*.4+n[:,2]*.7, -.5, .9)), res=.42); W.add(ring((x,y+.325*s,z), .075*s, .014*s, n=12), CO, res=.3); W.add(extr(star(.055*s,.026*s), .010, (x,y+.18*s,z+.128*s)), CO, res=.35); W.block(x, z, .17*s)
def oliulo(x, y, z, s=1.0):      # lọ ô liu thủy tinh
    W.add(cyl((x,y,z), (x,y+.20*s,z), .080*s, n=16), '#d8ecc8', res=.5); dots(W, [(x+.062*s*math.sin(a+j*.4), y+.035*s+.045*s*j, z+.062*s*math.cos(a+j*.4)) for j in range(4) for a in (-.9,0,.9)], .024*s, '#8cb850'); W.add(cyl((x,y+.20*s,z), (x,y+.24*s,z), .070*s, n=14), CO, res=.5)
def tron(x, y, z, r):      # cửa sổ tròn
    W.add(cyl((x,y,z), (x,y,z+.02), r, n=30), lambda P, n: mix('#a8daec', '#eefaff', ss(P[:,1], y-r, y+r)), 'glow', bake=False, res=.8); W.add(ring((x,y,z+.03), r, .055, axis='z', n=30), CR, 'trim', res=.55); W.box((x,y,z+.03), (.035,2*r,.03), CR); W.box((x,y,z+.03), (2*r,.035,.03), CR)
# ═════ a · gian bếp
W.zone('a'); H = 2.35; ZF = -.25; D_ = 3.1; ZB = ZF-D_; F = .06
W.room(0, ZF, 5.7, D_, H, wall=('plaster', '#e4f2ea'), floor=('floortile', '#fff4e2'), rtype='none', posts='#fffaf0', beam='#fffaf0', side=.50, fy=.06)
W._rp = 'distant'; W.mesh = lambda *a, **k: World.mesh(W, *a, **{**k, 'bake': False}); W.add = lambda *a, **k: World.add(W, *a, **{**k, 'bake': False}); W._roof(-2.95, 2.95, ZF+.05, ZB, H+.08, 3.00, 'x', .34, 'tiles', '#f09a84', curve_=0, ridge='#c86a5a'); W._rp = 'roof'; del W.mesh, W.add
for s in (-1, 1): W.mesh([(s*2.88,H,ZF),(s*2.88,H,ZB),(s*2.88,2.92,(ZF+ZB)/2)], [(0,1,2)], '#fff2dc', 'architecture', 'plaster', flip_to=(s,0,0))
W.cyl((1.75,2.9,-2.3), .20, .95, '#f2e4d0', prof='distant', bake=False) if 0 else W.add(cyl((1.75,2.8,-2.3), (1.75,3.7,-2.3), .20, n=16), '#fff0dc', 'distant', bake=False); W.add(cyl((1.75,3.7,-2.3), (1.75,3.78,-2.3), .27, n=16), CO, 'distant', bake=False)
W.sign('Bếp Của Nếp', (-.35, H+.06, ZF+.50), 1.42, .30, bg='#3f8fa8')
tilewall(W, 0, 1.12, ZB+.02, 5.5, .72, '#ffffff', '#a8dcd0', .18)
tron(-.55, 1.78, ZB+.03, .42); bonhoa(-.55, 1.24, ZB+.14, .95)
counter(W, -1.72, -3.02, 1.75, .74, '#5aa8a0', CR, .50, 3, '#f0c050', True); counter(W, .02, -3.02, 1.10, .74, '#5aa8a0', CR, .50, 2, '#f0c050', False)
stove(W, 1.05, -2.98, '#4a86a0', '#5a6c84', .0, .86) if 0 else None
W.box((1.05,F+.37,-2.98), (.88,.74,.56), '#f0907c'); W.box((1.05,F+.76,-2.98), (.94,.05,.60), '#5c6d86'); W.box((1.05,F+.38,-2.695), (.62,.40,.02), '#4c4658'); W.box((1.05,F+.38,-2.685), (.50,.28,.02), '#ffb870', 'glow', bake=False); W.box((1.05,F+.64,-2.68), (.60,.03,.03), YE); W.add([cyl((1.05+q,F+.785,-2.90), (1.05+q,F+.795,-2.90), .13, n=16) for q in (-.21,.21)], '#3c3a4a', res=.6); W.block(1.05, -2.98, .47, .3)
W.add(lathe([(0,0),(.12,0),(.13,.02),(.13,.15),(.14,.16),(0,.17)], (.84,F+.80,-2.90), n=18), '#ffc84a', res=1); W.add([ball((.84,F+.99,-2.90), .022), cap((.69,F+.93,-2.9), (.99,F+.93,-2.9), .015)], '#c86a50', res=.35)
hood(W, 1.05, 1.62, ZB, .92, '#fff2dc', '#f0907c')
potrail(W, -2.55, -1.15, 1.98, ZB, 'plpop')
fridge(W, 2.28, -2.86, '#8fd0d4', 1.62, .72, .6)
W.box((-2.05,1.46+.02,ZB+.10), (.0+.95,.035,.20), WD) if 0 else None
jars(W, -2.12, F+.80, -3.08); W.add(lathe(curve([(.05,0),(.075,.06),(.06,.16),(.045,.18)],3), (.35,F+.77,-3.05)), CO, res=.6); W.add([cap((.35+dx*.4,F+.88,-3.05), (.35+dx,F+1.16,-3.05), .010) for dx in (-.09,-.02,.07)], WD, res=.3); W.add([ell((.35-.09,F+1.19,-3.05), .030,.045,.012), ell((.35+.07,F+1.19,-3.05), .034,.040,.012), ell((.35-.02,F+1.20,-3.05), .022,.05,.012)], WD, res=.35)
board(W, -.12, F+.77, -2.95, .42, .26, 0); W.add([ball((-.20,F+.84,-2.95), .055), ball((-.07,F+.835,-2.92), .05), ball((-.13,F+.83,-3.02), .05)], '#e8604c', res=.42); W.add([ell((-1.05,F+.83,-3.02), .10,.055,.08)], '#ffe29a', res=.45)
# bàn nhồi bột thấp (Dẻo bẹp trên đó), chỗ đặt thau
BX, BZ, BH = 1.05, -1.28, .30
W.box((BX,F+BH-.03,BZ), (1.62,.06,1.32), WD, 'wood'); W.box((BX,F+BH-.075,BZ), (1.50,.05,1.20), '#c49464', 'wood'); W.add([cyl((BX+sx*.66,F,BZ+sz*.52), (BX+sx*.66,F+BH-.06,BZ+sz*.52), .055,.065, n=14) for sx in (-1,1) for sz in (-1,1)], '#5aa8a0', res=.6); W.block(BX, BZ, .81, .66); W.deck(BX-.80, BX+.80, BZ-.65, BZ+.65, F+BH)
W.add([ell((BX+dx,F+BH,BZ+dz), a,.004,b) for dx, dz, a, b in ((0,0,.68,.54),(-.5,.42,.22,.14),(.52,-.40,.20,.16))], '#fffaf0', res=.5)
W.rug(-.75, -1.10, 2.15, 1.35, '#8cc8d0', '#fff6e6', '#f6b46c'); W.block(-.72, -1.22, .46)
HX, HY, HZ = -.72, .072, -1.22      # thau bột
W.add(lathe([(0,0),(.36,0),(.38,.012),(.455,.20),(.475,.268),(.495,.280),(.495,.296),(.470,.298),(.455,.275),(0,.24)], (HX,HY,HZ), n=36), lambda P, n: np.where((P[:,1] > HY+.262)[:,None], hexrgb(CR), mix('#3f8fa8', '#7cc4d4', ss(n[:,1]*.3+n[:,2]*.6-n[:,0]*.2, -.6, .8))), res=1)
W.add([ell((HX,HY+.235,HZ), .445,.055,.445), ell((HX-.14,HY+.27,HZ+.05), .20,.050,.16), ell((HX+.18,HY+.265,HZ-.08), .18,.050,.18), ell((HX+.05,HY+.27,HZ+.20), .16,.045,.12)], lambda P, n: mix('#e8dcc8', '#fffdf6', ss(n[:,1]+n[:,2]*.3, .0, 1.0)), res=.6); W.add([ell((HX+s*.49,HY+.225,HZ), .020,.050,.050) for s in (-1,1)], YE, res=.4)
W.bunting((-2.6,2.24,-.50), (2.6,2.24,-.50), 17, .20, ('#f27a6a','#ffd85a','#7ab4ec','#82c086','#f29eb6'))
W.hanglamp(-.75, 1.86, -1.55, '#f6c05c', .30); W.hanglamp(1.05, 1.86, -1.55, '#f6c05c', .30)
bao(2.45, -1.95, 1.05); bao(2.42, -1.55, .8); bao(-2.52, -2.35, .95)
W.picture(1.78, 1.90, ZB+.03, .40, .34, 'fruit', '#f6c05c'); clockL(W, .35, 2.02, ZB+.03, .15, '#f0826c')
W.add([cyl((-2.52,F,-1.72), (-2.52,F+.40,-1.72), .15,.17, n=14)], '#d8a868', res=.6); W.add([cap((-2.52+dx,F+.30,-1.72), (-2.52+dx*1.6,F+.78,-1.72), .026) for dx in (-.06,.02,.09)], '#f0c078', res=.4); W.block(-2.52, -1.72, .18)
pt(W, -3.25, -.45, .2, .32, '#4a88a6', fl='#ffd85a'); pt(W, 3.25, -.45, .2, .32, '#f0a878', fl='#f29eb6'); shr(W, -4.1, -1.2, .46, fl='#f8c0d0'); shr(W, 3.9, -1.5, .44, fl='#fff0b0'); W.tree(-5.0, -3.4, 1.1); W.tree(4.6, -3.7, 1.0); W.lamp(-3.85, -2.3, 1.9, '#4f7a8c'); W.bench(-5.2, -1.45, 1.1, '#5aa4b8'); W.fence(-7.6, -2.1, -4.6, -2.1)
W.house(-6.6, -7.0, w=3.0, d=2.6, wh=2.3, rh=3.6, axis='x', wall=('plaster', '#fff2dc'), roof=('tiles', '#e08c74')); W.window(-7.1, 1.2, -7.0, .7, .7, shutters='#458a88'); W.door(-6.0, -7.0, .8, 1.7, '#4a8aa0')
# ═════ b · sân bàn xoay
W.zone('b')
W.paving(-3.6, 3.7, -3.35, -.10, 'floortile', '#f8ead6'); W.clear(-3.6, 3.7, -3.4, -.05)
TX, TZ, TY = 0, -1.0, .50      # tâm mặt bàn xoay, khớp với chapter-script.js
W.add([cyl((TX,0,TZ), (TX,.05,TZ), .46, n=36), cyl((TX,.05,TZ), (TX,.10,TZ), .40,.30, n=36)], '#5aa8a0', 'trim', res=.9); W.add(lathe(curve([(.20,.08),(.12,.16),(.10,.26),(.17,.36)],3), (TX,0,TZ), n=24), CR, 'trim', res=.9); W.add(ring((TX,.20,TZ), .125, .022, n=20), YE, res=.5); W.add(ell((TX,.36,TZ), .19,.07,.19), '#5aa8a0', res=.7); W.block(TX, TZ, .72)
# bục của Vua, ghế để tô
W.box((1.16,.10,-1.02), (.46,.20,.46), '#f6a898', 'wood'); W.box((1.16,.205,-1.02), (.52,.03,.52), CR, 'wood'); W.deck(.92, 1.40, -1.26, -.78, .22); W.add(extr(star(.06,.028), .012, (1.16,.10,-.785)), YE, res=.4)
W.add(cyl((1.00,.34,-.30), (1.00,.38,-.30), .19, n=22), WD, res=.8); W.add([cap((1.00+a*.10,.35,-.30+b*.10), (1.00+a*.15,0,-.30+b*.15), .020) for a in (-1,1) for b in (-1,1)], '#5aa4b8', res=.4); W.block(1.00, -.30, .19); W.mark('gheto', 1.00, .38, -.30)
# kệ lọ: tầng giữa chừa một khoảng cho hai "quả ô liu" biết chớp
KX, KZ = -2.25, -2.72; W.shelf(KX, KZ, 1.35, 1.52, .36, 3, '#ecc79c', 'none'); W.box((KX,.78,KZ-.150), (1.27,1.44,.008), '#fff0d6'); S1, S2 = .052+.505, .052+1.01
oliulo(KX-.45, .06+.52-.02, KZ+.02); oliulo(KX-.22, .06+.52-.02, KZ+.02, .9); jars(W, KX+.33, .06+.52-.02, KZ+.02, ('#f2b84c','#e87a5c','#b08ad0'), .055, .15, .15)
W.mark('mat', KX+.02, S2+.09, KZ+.10); oliulo(KX-.46, S2+.02, KZ+.02, 1.05); jars(W, KX+.47, S2+.02, KZ+.02, ('#f2b84c','#fff4dc'), .055, .15, .15)
W.add([lathe(curve([(0,0),(.10,0),(.13,.10),(.10,.20),(.06,.23)],3), (KX-.38,.075,KZ+.02), n=16), lathe(curve([(0,0),(.10,0),(.13,.10),(.10,.20),(.06,.23)],3), (KX+.38,.075,KZ+.02), n=16)], '#4a9cb0', res=.8); W.add([cyl((KX,.075,KZ+.02), (KX,.075+.24,KZ+.02), .15, n=16)], '#d8a868', res=.7)
oliulo(KX-.35, 1.55, KZ, .9); vaseL(W, KX+.30, 1.54, KZ, '#f0826c', '#ffd85a', .8)
# cột đèn cho Dẻo bay vòng quanh, biển hình bác đầu bếp mũi to (ô liu sẽ dính vào mũi)
W.lamp(1.85, -1.95, 2.05, '#4f7a8c')
CX, CZ = 2.62, -1.42; W.block(CX, CZ, .28, .14)
W.box((CX,.04,CZ), (.62,.08,.30), '#5aa4b8', 'wood'); W.add([ell((CX,.42,CZ), .27,.36,.050)], CR, res=.7); W.add([ell((CX,.86,CZ+.01), .20,.19,.050)], '#fbdcc4', res=.7); W.add([ell((CX,.18,CZ+.02), .27,.10,.050)], '#4a88a6', res=.6); W.add([ell((CX+q*.085,1.13,CZ), .10,.10,.05) for q in (-1,0,1)]+[box((CX,1.04,CZ), .165,.06,.045,.01)], '#ffffff', res=.6)
W.add([ell((CX+q*.07,.91,CZ+.052), .018,.026,.012) for q in (-1,1)], '#3c3038', res=.35); W.add([ell((CX+q*.055,.800,CZ+.055), .062,.022,.014,(0,0,q*14)) for q in (-1,1)], '#8a5a44', res=.4); W.add(ell((CX,.845,CZ+.065), .030), '#f4a898', res=.4); W.add([ell((CX+q*.115,.85,CZ+.044), .030,.022,.010) for q in (-1,1)], '#f6a8a8', res=.35); W.add([ell((CX+q*.05,.655,CZ+.048), .055,.040,.012,(0,0,q*20)) for q in (-1,1)], CO, res=.4); W.add([ball((CX,.50-.12*k,CZ+.050), .018) for k in range(3)], YE, res=.3)
# tiệm bánh phía sau
W.house(.2, -4.15, w=4.3, d=2.2, wh=2.0, rh=3.05, axis='x', wall=('plaster', '#fff0d6'), roof=('tiles', '#5fa8b4'), ridge='#3f7f92', base='#dcd4c4')
for x in (-1.25, 1.65): W.window(x, 1.25, -4.15, .74, .74, shutters='#f0907c'); bonhoa(x, .80, -4.03, .9)
W.door(.2, -4.15, .76, 1.62, '#3c80a6'); W.awning(.2, 1.94, -4.14, 3.9, .50, '#f0907c', CR, .16, 13); W.sign('Tiệm Bánh Tròn', (.2, 2.42, -3.92), 1.60, .30, bg='#e87a64')
W.house(-4.6, -5.2, w=2.6, d=2.2, wh=2.3, rh=3.5, axis='z', wall=('clapboard', '#cfe6e4'), roof=('tiles', '#f0a088')); W.window(-4.6, 1.25, -5.2, .8, .8, shutters='#4a88a6'); W.window(-4.6, 2.45, -5.2, .5, .5)
W.fence(-3.7, -3.45, -2.95, -3.45); W.fence(2.9, -3.35, 4.7, -3.35); W.bunting((-3.35,2.12,-3.2), (1.85,2.02,-1.95), 17, .22, ('#f27a6a','#ffd85a','#7ab4ec','#82c086','#f29eb6')); W.cyl((-3.35,0,-3.2), .035, 2.16, CR, prof='trim')
pt(W, -3.25, -.55, .19, .30, '#f0a878', fl='#ffd85a'); pt(W, 3.25, -.55, .19, .30, '#4a88a6', fl='#f29eb6'); shr(W, 3.35, -2.6, .42, fl='#f8c0d0'); shr(W, -3.4, -2.25, .36, fl='#fff0b0'); W.tree(3.6, -4.7, 1.1); W.tree(-2.5, -4.9, .95); W.tree(5.9, -3.6, 1.0); W.tree(-6.2, -4.0, 1.0); W.bench(4.75, -1.55, 1.1, '#5aa4b8'); shr(W, 5.7, -1.4, .42, fl='#fff0b0'); W.lamp(-4.6, -1.8, 1.9, '#4f7a8c')
bao(2.95, -1.95, .9); bao(2.70, -2.30, 1.0)
# ═════ c · lò gạch, bàn ô vuông, góc ngủ
W.zone('c')
W.paving(-4.6, 2.55, -3.3, -.10, 'paving', '#f8ead6'); W.clear(-4.2, 2.6, -3.4, -.05)
OX, OZ, OW, OD, OH = -3.20, -1.55, 1.75, 1.35, .52      # lò: miệng ở z OZ, sàn lò y OH
W.box((OX,OH/2,OZ-OD/2), (OW,OH,OD), '#f2e4d0', 'stone', 'brick'); W.box((OX,OH+.02,OZ-OD/2+.05), (OW+.14,.07,OD+.16), '#c8d4dc', 'stone'); W.add(ell((OX,OH+.04,OZ-OD/2-.06), OW*.50,.98,OD*.47), lambda P, n: mix('#e09c80', '#ffe6d0', ss(n[:,1]+nz3(P,6)*.3, -.5, .8)), 'stone', res=.9)
W.add([box((OX,OH+.30,OZ-.16), .62,.28,.13,.03)], '#f2c0a4', 'stone', res=.7); W.add(cyl((OX,OH+.42,OZ-.30), (OX,OH+.42,OZ-.028), .60, n=32), '#f2c0a4', 'stone', res=.8)
va = [(OX+math.cos(a)*.52, OH+.06+math.sin(a)*.50) for a in np.linspace(0, math.pi, 15)]; W.mesh([(OX-.52,OH+.055,OZ-.018),(OX+.52,OH+.055,OZ-.018)]+[(x,y,OZ-.018) for x, y in va], [tuple(range(17))], '#5a3440', 'trim', flip_to=(0,0,1), bake=False)
W.add([box((x,y,OZ+.004), .060,.044,.040,.012,(0,0,math.degrees(a))) for a in np.linspace(.10, math.pi-.10, 11) for x, y in [(OX+math.cos(a)*.555, OH+.06+math.sin(a)*.535)]], '#d8705c', res=.5)
[W.add(ell((OX+dx,OH+.20+dy,OZ-.012), .11,.17-.05*abs(dx)*3,.012), c, 'glow', res=.5, bake=False) for dx, dy, c in ((-.24,-.01,'#ff9c48'),(0,.03,'#ffb84e'),(.24,-.01,'#ff9c48'),(-.12,.0,'#ffd86a'),(.12,.0,'#ffd86a'))]
W.box((OX,OH+.055,OZ+.10), (1.20,.05,.26), '#c8d4dc', 'stone'); W.cyl((OX+.10,1.35,OZ-.95), .17, 1.15, '#e8b49c', prof='stone'); W.cyl((OX+.10,2.48,OZ-.95), .23, .09, '#d8705c', prof='stone'); W.block(OX, OZ-OD/2+.1, OW/2+.05, OD/2+.10); W.add(extr([(-.30,0),(.30,0),(.30,.20),(.22,.27),(-.22,.27),(-.30,.20)], .02, (OX,.12,OZ+.012)), '#4c4658', res=.5); W.add([cyl((OX+dx,.18+dy,OZ+.022), (OX+dx,.18+dy,OZ+.05), .050, n=12) for dx, dy in ((-.18,0),(-.06,0),(.06,0),(.18,0),(-.12,.09),(0,.09),(.12,.09))], '#c49464', res=.6)
logsx = [(-4.62+.14*(i % 4)+.07*(i//4 % 2), .07+.12*(i//4)) for i in range(11)]; W.add([cyl((x,y,-2.25), (x,y,-1.75), .065, n=10) for x, y in logsx], '#b07c58', 'wood', res=.7); W.add([cyl((x,y,-1.75), (x,y,-1.745), .050, n=10) for x, y in logsx], '#f0d0a0', res=.7); W.block(-4.42, -2.0, .32, .28)
# bàn ô vuông, giàn đèn dây
QX, QZ, QW, QD, QH = .15, -1.42, 3.05, 1.06, .40
W.box((QX,QH-.025,QZ), (QW,.05,QD), WD, 'wood'); W.add([box((QX+sx*(QW/2-.15),QH/2-.03,QZ+sz*(QD/2-.12)), .045,QH/2-.02,.045,.01) for sx in (-1,1) for sz in (-1,1)], CR, 'trim', res=.5); W.block(QX, QZ, QW/2, QD/2); W.mark('ban', QX, QH+.012, QZ)
nx, nz, V_, F_, C_ = 20, 7, [], [], []
for i in range(nx):
    for j in range(nz): a, b = QX-QW/2-.02+(QW+.04)*i/nx, QZ-QD/2-.02+(QD+.04)*j/nz; w, d = (QW+.04)/nx, (QD+.04)/nz; o = len(V_); V_ += [(a,QH+.010,b),(a+w,QH+.010,b),(a+w,QH+.010,b+d),(a,QH+.010,b+d)]; F_.append((o,o+3,o+2,o+1)); C_ += [('#fffaf0','#f6b0a4','#f0907c')[(i % 2)+(j % 2)]]*4
cc = np.array([hexrgb(c) for c in C_]); xs0 = W.x0+QX-QW/2-.02
W.mesh(V_, F_, lambda P, n: cc if len(P) == len(cc) else np.tile(hexrgb('#f6c0b4'), (len(P),1)), 'prop', flip_to=(0,1,0))
for i in range(nx): a, w = QX-QW/2-.02+(QW+.04)*i/nx, (QW+.04)/nx; W.mesh([(a,QH+.010,QZ+QD/2+.021),(a+w,QH+.010,QZ+QD/2+.021),(a+w,QH-.13,QZ+QD/2+.030),(a+w/2,QH-.17,QZ+QD/2+.032),(a,QH-.13,QZ+QD/2+.030)], [(0,4,3,2,1)], ('#fffaf0','#f0907c')[i % 2], flip_to=(0,0,1))
W.box((1.36,.10,-2.28), (.50,.20,.42), '#f6a898', 'wood'); W.box((1.36,.205,-2.28), (.56,.03,.48), CR, 'wood'); W.deck(1.09, 1.63, -2.52, -2.04, .22)
G = [(-1.22,-.42),(2.35,-.42),(2.35,-2.85),(-1.22,-2.85)]
for x, z in G: W.cyl((x,0,z), .045, 2.18, CR, prof='trim'); W.cyl((x,0,z), .11, .12, '#5aa8a0', prof='trim'); W.ball((x,2.24,z), .07, YE); W.block(x, z, .10)
for (a, b) in ((0,1),(1,2),(3,2),(0,3),(0,2),(3,1)): bulbline(W, (G[a][0],2.16,G[a][1]), (G[b][0],2.16,G[b][1]), 9, .24, ('#ffe9a0','#ffd070','#fff2c0'))
W.fence(-1.6, -3.3, 1.6, -3.3); shr(W, -1.05, -3.05, .36, fl='#f8c0d0'); shr(W, .2, -3.05, .36, fl='#fff0b0'); shr(W, 1.3, -3.05, .34, fl='#f8c0d0')
# góc ngủ
RX = 4.05; W.room(RX, -.80, 2.55, 2.15, 1.95, wall=('plaster', '#cfe2ee'), floor=('deck', '#f6dcb8'), rtype='none', posts='#fffaf0', beam='#fffaf0', side=.65, fy=.06)
W.box((RX,2.10,-.80-1.07), (2.95,.16,2.45), '#6cb4c0', 'distant', bake=False); W.box((RX,2.24,-.80-1.07), (2.55,.14,2.05), '#8cc8d0', 'distant', bake=False); W.sign('Góc Ngủ', (RX, 2.12, -.58), .90, .26, bg='#e87a64')
GX, GZ = RX-.10, -2.28; W.box((GX,F+.17,GZ), (1.62,.20,.98), WD, 'wood'); W.box((GX-.80,F+.38,GZ), (.07,.66,1.04), '#c49464', 'wood'); W.box((GX+.80,F+.26,GZ), (.07,.42,1.04), '#c49464', 'wood'); W.add([ball((GX-.80,F+.74,GZ+s*.48), .055) for s in (-1,1)]+[ball((GX+.80,F+.50,GZ+s*.48), .045) for s in (-1,1)], CO, res=.4); W.block(GX, GZ, .86, .54)
W.add(box((GX,F+.30,GZ), .755,.075,.465,.05), CR, res=.8); W.add(box((GX,F+.345,GZ), .765,.045,.475,.035), lambda P, n: np.where((np.abs(((P[:,0]*4.2) % 1)-.5) < .14)[:,None], hexrgb('#fff2dc'), hexrgb('#8cc0dc')), res=.8); W.add(ell((GX-.56,F+.44,GZ), .17,.075,.30), '#fff0f0', res=.55); W.deck(GX-.76, GX+.76, GZ-.47, GZ+.47, F+.39)
tron(RX+.10, 1.42, -.80-2.15+.03, .34); W.picture(RX-.82, 1.45, -.80-2.15+.03, .36, .32, 'star', '#f6c05c'); W.rug(RX, -1.25, 1.7, .72, '#f6b8a8', '#fff6e6', '#6cb4c0', y=.062) 
W.box((RX+1.00,F+.20,-2.62), (.32,.40,.32), '#8cc8c4', 'wood'); W.add(lathe(curve([(0,0),(.07,0),(.04,.04),(.02,.12),(.02,.16)],3), (RX+1.00,F+.40,-2.62)), CO, res=.45); W.add(lathe(curve([(.115,0),(.09,.08),(.05,.14)],3), (RX+1.00,F+.55,-2.62)), '#ffeaa8', 'glow', two=True, res=.5, bake=False); W.block(RX+1.0, -2.62, .17)
pt(W, 5.65, -.65, .19, .30, '#4a88a6', fl='#ffd85a'); pt(W, -4.85, -.75, .19, .30, '#f0a878', fl='#f29eb6'); shr(W, 6.1, -1.6, .46, fl='#f8c0d0'); W.tree(6.7, -3.4, 1.05); W.tree(-5.2, -3.6, 1.05); W.tree(1.2, -4.7, 1.0); W.tree(8.3, -4.6, 1.0); W.fence(5.7, -2.6, 8.4, -2.6); W.lamp(2.55, -3.15, 1.95, '#4f7a8c'); W.bench(7.4, -1.4, 1.1, '#5aa4b8')
W.house(-1.4, -6.6, w=3.4, d=2.4, wh=2.2, rh=3.5, axis='x', wall=('plaster', '#fff2dc'), roof=('tiles', '#e88a74')); W.window(-2.2, 1.2, -6.6, .7, .7, shutters='#458a88'); W.door(-.8, -6.6, .8, 1.7, '#3f8fa8'); W.window(-.1, 1.2, -6.6, .7, .7, shutters='#458a88')
W.house(4.6, -6.4, w=2.8, d=2.4, wh=2.5, rh=3.9, axis='z', wall=('clapboard', '#d2ecdf'), roof=('tiles', '#5fa8b4')); W.window(4.6, 1.3, -6.4, .8, .8, shutters='#e0895c')
W.zone('all', 0); forest_dry(W, .62, kinds=('round',)); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
