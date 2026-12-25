import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
AX, BX, CX = -13, 0, 13
W = World('/home/user/book/ch35', zones=dict(a=AX, b=BX, c=CX), theme='meadow', seed=35, path='stones'); track(W)
RED = '#d8604e'; TEAL = '#3f8494'; VANG = '#f2c04c'; XANH = '#4a88b8'
def track_clear(x0, x1, z, d=.55): W.clear(x0, x1, z-d, z+d); W.block((x0+x1)/2, z, (x1-x0)/2, .42)
def flowers(x0, x1, z0, z1, n, cols=('#f28aa4','#ffd85a','#fffaf0','#b49ae0')):
    r = W.rs
    for c in cols: dots(W, [(x, W.h(W.x0+x, z)+r.uniform(.10,.2), z) for x, z in ((r.uniform(x0,x1), r.uniform(z0,z1)) for _ in range(n//len(cols)))], .046, c)
# ── a · bảo tàng tàu ngoài trời
W.zone('a')
rails(W, -2.9, 3.5, -2.75); track_clear(-2.9, 3.5, -2.75); W.box((3.42,.32,-2.75), (.12,.3,.7), RED); [W.box((3.52,.22,-2.75+s*.25), (.3,.09,.08), '#8a5c4c', rot=(0,0,-32)) for s in (-1,1)]
W.box((.3,.045,-1.85), (6.4,.09,.62), '#f0e6d4', 'stone', 'paving'); W.box((.3,.095,-2.05), (6.4,.012,.09), '#ffd23c', 'trim'); W.deck(-2.9, 3.5, -2.16, -1.54, .09); W.clear(-3.0, 3.6, -2.2, -1.5)
W.house(.75, -4.3, w=5.0, d=2.6, wh=1.95, rh=3.2, axis='x', wall=('clapboard', '#fff0cc'), roof=('tiles', '#4f94a8'), ridge='#35748a')
for x in (-1.1, .15, 1.35, 2.6): W.window(x, 1.35, -4.3, .6, .8, shutters=RED)
W.awning(.75, 2.0, -4.26, 5.0, .7, RED, '#fffaf0', .22, 14); W.sign('Ga Nhỏ', (.75, 2.42, -3.75), 1.3, .36, bg=TEAL, edge='#2f6474')
# tháp đồng hồ
W.box((-2.65,1.75,-4.6), (1.3,3.5,1.3), '#fff0cc', 'architecture', 'clapboard'); W.add(lathe([(1.15,0),(.6,.55),(.05,1.25),(0,1.26)], (-2.65,3.5,-4.6), n=8), '#4f94a8', 'roof', res=1.0); W.box((-2.65,3.46,-4.6), (1.5,.1,1.5), '#fffaf0', 'trim'); W.clock(-2.65, 2.85, -3.94, .36, RED); W.door(-2.65, -3.95, .7, 1.4, '#3c80a6'); W.window(-2.65, 1.95, -3.95, .5, .5); W.ball((-2.65,4.8,-4.6), .08, VANG, res=.35)
# tháp nước, quầy vé, cột tín hiệu
W.add([cap((4.3+a*.42,0,-3.5+b*.42), (4.3+a*.3,1.75,-3.5+b*.3), .045) for a in (-1,1) for b in (-1,1)] + [cap((4.3-.38,.9,-3.12), (4.3+.38,.9,-3.12), .025)], '#8a5c4c', res=.3); W.add(lathe([(.56,0),(.6,.45),(.56,.9),(0,.9)], (4.3,1.72,-3.5), n=24), wood('#d89868','#a06c50',axis=1), 'wood', res=.7); [W.add(ring((4.3,y,-3.5), .6,.022,n=20), '#6a7a94', res=.35) for y in (1.9,2.42)]; W.add(lathe([(.72,0),(.05,.42),(0,.43)], (4.3,2.6,-3.5), n=20), '#4f94a8', 'roof', res=.7); W.add(tube([(3.75,2.0,-3.5),(3.45,2.0,-3.45),(3.4,1.75,-3.4),(3.4,1.45,-3.4)], .045), '#5a6a84', res=.32); W.block(4.3, -3.5, .55)
W.box((-4.1,.62,-1.75), (.95,1.24,.8), '#7ab4c4'); W.box((-4.1,1.0,-1.34), (.66,.52,.04), '#4a5a78'); W.box((-4.1,.72,-1.28), (.8,.05,.16), '#fffaf0'); W.awning(-4.1, 1.62, -1.72, 1.15, .55, VANG, '#fffaf0', .16, 6); W.box((-4.1,1.62,-1.95), (1.15,.08,.6), '#fffaf0'); W.sign('Vé', (-4.1, 1.86, -1.62), .5, .24, bg=RED, edge='#94403a'); W.block(-4.1, -1.75, .5, .42); W.clear(-4.7,-3.5,-2.3,-1.2)
W.cyl((-3.25,0,-2.3), .045, 2.1, '#fffaf0', res=.3); W.box((-3.02,1.95,-2.3), (.5,.12,.03), RED, rot=(0,0,-18)); W.ball((-3.25,2.14,-2.3), .06, VANG, res=.3); W.block(-3.25,-2.3,.1)
W.sign('Bảo tàng tàu hỏa', (3.85, .95, -1.35), 1.45, .3, bg=TEAL, edge='#2f6474', post=True); W.bench(-2.35, -1.15, 1.1, '#4a90b0'); W.lamp(2.55, -1.1, 1.95, '#3f7c98')
[W.box((x,y,-1.25), (w,h,.26), c) for x, y, w, h, c in ((4.95,.2,.5,.34,'#c8644c'),(5.32,.16,.3,.26,'#4a90b0'),(4.95,.46,.38,.18,VANG))]; W.block(5.05,-1.25,.4,.18)
flowers(-2.8, 3.4, -2.28, -2.2, 24); flowers(-2.8, 3.4, -3.5, -3.25, 60); [W.box((-1.4+1.35*k,.15,-1.42), (.95,.16,.2), '#a87c5c', 'wood') for k in range(4) if k not in (1,)]; [flowers(-1.85+1.35*k, -.95+1.35*k, -1.48, -1.38, 16) for k in range(4) if k != 1]; [W.block(-1.4+1.35*k, -1.42, .5, .1) for k in range(4) if k != 1]
for k in (0,2,3): W.add([ell((-1.75+1.35*k+.17*q,.25,-1.42), .11,.075,.10) for q in range(5)], lambda P, n: mix('#3f9454', '#a8dc62', ss(n[:,1], -.3, .8)), 'foliage', res=.24, bake=False)
W.house(-6.5, -4.4, w=2.8, d=2.6, wh=1.9, rh=3.4, wall=('brick', '#f0b49c'), roof=('slate', '#8aa8c0')); W.window(-7.0, 1.2, -4.4, .5, .75); W.window(-6.0, 1.2, -4.4, .5, .75); W.tree(-5.2, -3.0, 1.0); W.tree(5.7, -3.9, 1.15); W.tree(-8.0, -2.6, 1.0); shr(W, 5.6, -2.0, .4, '#f29eb6'); shr(W, -5.4, -1.3, .38, '#ffd85a'); W.fence(-7.6, -1.7, -5.4, -1.7, 'picket'); pt(W, -3.3, -1.1, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, 3.1, -.75, .19, .3, '#3f86a4', fl='#f2a04c')
W.bunting((-3.25, 2.1, -2.3), (-.1, 2.28, -3.6), 9, .25) 
# ── b · cuộc thi Rainhill
W.zone('b')
rails(W, -6.3, 6.2, -2.75); track_clear(-6.3, 6.2, -2.75)
# khán đài có mái sọc
gx, gz = 3.55, -4.15
for k in range(3): W.box((gx,.2+.26*k,gz-.45*k), (3.7,.4+.52*k,.46), ('#f0d8b0','#e8cca0','#f0d8b0')[k], 'wood'); W.box((gx,.41+.52*k-.26*k+.0,gz-.45*k), (3.72,.04,.47), '#c89468')
W.box((gx,.3,gz+.24), (3.7,.42,.03), RED); [W.add(extr([(-.22,.0),(.22,0),(0,-.24)], .012, (gx-1.6+.4*k,.5,gz+.265)), ('#fffaf0',VANG)[k%2], res=.4) for k in range(9)]
[W.add(cyl((gx+s*1.8,0,z), (gx+s*1.8,2.25,z), .045), '#fffaf0', res=.3) for s in (-1,1) for z in (gz+.25,gz-1.2)]
for k in range(10): a = gx-2.0+4.0*k/10; V_ = [(a,2.2,gz+.5),(a+.4,2.2,gz+.5),(a+.4,2.62,gz-1.35),(a,2.62,gz-1.35)]; W.mesh(V_, [(0,1,2,3)], (XANH,'#fffaf0')[k%2], 'roofo', flip_to=(0,1,.3), bake=False); W.mesh([(x,y-.02,z) for x,y,z in V_], [(0,1,2,3)], ('#7aa4c4','#e8e0d8')[k%2], 'roofo', flip_to=(0,-1,-.3), bake=False); W.mesh([(a,2.2,gz+.5),(a+.4,2.2,gz+.5),(a+.4,2.04,gz+.5),(a,2.04,gz+.5)], [(0,1,2,3)], (XANH,'#fffaf0')[k%2], 'trim', flip_to=(0,0,1), bake=False)
W.block(gx, gz-.4, 1.9, .75); W.clear(gx-1.95, gx+1.95, gz-1.3, gz+.45)
CL = ('#5a8cb0','#c8705c','#6aa07c','#e0a85c','#8a78b0','#d88aa0','#4a90a0'); HT = ('top','#e8c078','top','#fffaf0','#d8605c','top')
for r in range(3):
    for k in range(7-(r%2)): folk(W, gx-1.5+.5*k+.25*(r%2), .42+.26*r, gz-.45*r+.02, CL[(k*3+r*2)%7], HT[(k*5+r)%6], .92, ('#f8d6bc','#f0c4a0','#fbe0cc')[(k+r)%3], dress=(k+r)%2 == 0)
for x, z, c, h, d in ((-2.6,-3.85,'#5a8cb0','top',0), (-2.05,-3.75,'#d88aa0','#fffaf0',1), (-1.4,-3.9,'#6aa07c','top',0), (.2,-3.85,'#e0a85c','#e8c078',1), (.75,-3.75,'#8a78b0','top',0)): folk(W, x, 0, z, c, h, 1.35, dress=bool(d))
# lều ban giám khảo và cờ
def marquee(x, z, w=2.3, d=1.8, h=1.35, rh=2.5, c0=VANG, c1='#fffaf0'):
    n = 8
    for k in range(n):
        a, b = x-w/2+w*k/n, x-w/2+w*(k+1)/n; c = (c0,c1)[k%2]; ta, tb = x+(a-x)*.12, x+(b-x)*.12; W.mesh([(a-.0,h,z+d/2+.12),(b,h,z+d/2+.12),(tb,rh,z),(ta,rh,z)], [(0,1,2,3)], c, 'trim', flip_to=(0,.6,1), bake=False); W.mesh([(a,h,z+d/2+.12),(b,h,z+d/2+.12),(b,h-.18,z+d/2+.12),((a+b)/2,h-.26,z+d/2+.12),(a,h-.18,z+d/2+.12)], [(0,1,2,3,4)], c, 'trim', flip_to=(0,0,1), bake=False); W.mesh([(a,0,z-d/2),(b,0,z-d/2),(b,h,z-d/2),(a,h,z-d/2)], [(0,1,2,3)], mx(c,'#d8c4b0',.25), 'trim', flip_to=(0,0,1), bake=False)
    for s in (-1, 1): W.mesh([(x+s*w/2,h,z+d/2+.12),(x+s*w/2,h,z-d/2),(x+s*w*.06,rh,z)], [(0,1,2)], c0, 'trim', flip_to=(s,.6,0), bake=False)
    [W.add(cyl((x+s*w/2,0,z+q*d/2), (x+s*w/2,h,z+q*d/2), .035), '#fffaf0', res=.3) for s in (-1,1) for q in (-1,1)]; W.cyl((x,rh-.05,z), .025, .55, '#c89468', res=.25); W.add(extr([(0,0),(.4,.1),(0,.22)], .012, (x,rh+.25,z)), RED, res=.4); W.block(x, z, w/2, d/2); W.clear(x-w/2, x+w/2, z-d/2, z+d/2)
marquee(-4.55, -4.6); W.box((-4.55,.35,-4.2), (1.3,.7,.5), '#5a94ac'); W.box((-4.55,.72,-4.2), (1.4,.05,.6), '#fff2dc'); W.clock(-4.55, .98, -4.2, .2, RED); folk(W, -4.95, .0, -4.6, '#4a5a80', 'top', 1.6); folk(W, -4.1, .0, -4.6, '#8a5c6c', 'top', 1.6)
# xe ngựa bước ở trên (một chiếc dự thi)
W.box((-4.35,.42,-2.75), (1.5,.08,.6), '#8ab07c'); [W.box((-4.35,.52+.0,-2.75+s*.3), (1.5,.12,.04), '#6a946c') for s in (-1,1)]; [W.cyl((-4.35+s*.7,.42,-2.75+q*.3), .022, .75, '#fffaf0', res=.25) for s in (-1,1) for q in (-1,1)]; [W.box((-4.35,1.12,-2.75+q*.3), (1.45,.05,.04), '#6a946c') for q in (-1,1)]
for s in (-1,1): W.add([lathe([(.15,-.02),(.18,-.02),(.18,.02),(.15,.02),(.15,-.02)], (-4.35+s*.5,.34,-2.75+.27), rot=(90,0,0), n=36)] + [cyl((-4.35+s*.5,.34,-2.48), (-4.35+s*.5+.16*math.cos(a),.34+.16*math.sin(a),-2.48), .012, n=10) for a in np.linspace(0,5.2,6)], '#6a4c54', res=.5)
horse(W, -4.4, -2.75, .46, 0, .92)
W.table(2.4, -1.32, 1.65, .5, .5, id='banMau', col='#e8c48c', leg='#4f88a4'); W.table(-1.5, -1.0, 1.35, .42, .34, id='banThan', col='#d8ac7c', leg='#8a5c4c')
[W.cyl((x,0,z), .04, 2.6, '#fffaf0', res=.3) for x, z in ((-6.0,-1.9),(-2.9,-1.9),(5.9,-1.9))]; W.bunting((-6.0,2.55,-1.9), (-2.9,2.55,-1.9), 9, .3); [W.add(extr([(0,0),(.55,.12),(0,.3)], .012, (x,2.32,-1.9)), c, res=.4) for x, c in ((5.9,XANH),)]
W.sign('Rainhill 1829', (-4.45, .85, -1.15), 1.3, .32, bg='#4a88a0', edge='#35687c', post=True); brl(W, 4.3, -1.6, .22, .46, '#a8744c'); brl(W, 4.62, -1.5, .22, .46, '#4a7c9c'); W.crate(5.15, -1.2, .4, col='#d8ac74'); basket(W, 5.15, -1.2, .14, .16, fill='#4a4660', y=.4); W.sack(5.6, -1.25, .34); hen(W, -5.6, -.9, 20)
fach(W, .1, -7.8, w=3.4, d=2.6, wh=2.1, rh=3.6, wall='#fff2d8', axis='x', win=True, sh=RED, fl=False); W.house(-2.7, -7.4, w=2.2, d=2.2, wh=1.8, rh=3.3, wall=('brick', '#f0b49c'), roof=('slate', '#8aa8c0')); W.window(-2.7, 1.1, -7.4, .6, .8); W.tree(-6.6, -3.9, 1.15); W.tree(6.0, -4.6, 1.0); W.tree(4.6, -8.6, 1.1); shr(W, 5.75, -1.2, .38, '#ffd85a'); shr(W, -6.2, -1.2, .36, '#f29eb6'); flowers(-6, 6, -3.55, -3.3, 60); pt(W, 4.15, -.62, .18, .28, '#3f86a4', fl='#f2a04c')
# ── c · nhà ga xưa và nay
W.zone('c')
W.box((0,.045,-1.2), (8.4,.09,1.35), '#f4ead8', 'stone', 'paving'); W.box((0,.095,-1.78), (8.4,.014,.10), '#ffd23c', 'trim'); W.deck(-4.2, 4.2, -1.87, -.53, .09); W.clear(-4.3, 4.3, -1.95, -.45)
rails(W, -6.2, 6.4, -2.5); track_clear(-6.2, 6.4, -2.5)
CON = '#ece4d6'
# tầng giữa: bờ tường đá có vòm; tầng trên: cầu cạn
W.box((.1,.575,-4.35), (13.0,1.15,1.5), '#f0e4d0', 'architecture', 'stonewall'); W.box((.1,1.15,-3.62), (13.1,.10,.14), CON, 'stone'); [arch(W, -5.3+1.8*k, -3.58, 1.0, (.02,.8), '#7a8ca8', CON, .04) for k in range(7)] ; rails(W, -6.3, 6.5, -4.3, 1.14, w=.27); W.block(.1, -4.3, 6.5, .7); W.clear(-6.5, 6.7, -5.2, -3.4)
W.box((.1,2.18,-6.2), (13.4,.22,1.3), CON, 'stone'); W.box((.1,2.34,-5.6), (13.4,.16,.08), '#5a94ac', 'trim')
for k in range(7): x = -6.0+2.03*k; W.box((x,1.05,-6.2), (.42,2.1,.9), CON, 'stone'); W.box((x,2.02,-6.2), (.8,.14,1.1), CON, 'stone')
rails(W, -6.5, .1, -6.2, 2.29, w=.32); W.box((3.55,2.43,-6.2), (6.4,.28,.36), '#c4ccd8', 'stone'); W.box((3.55,2.575,-6.2), (6.4,.02,.38), '#5ab4b0', 'trim')
for x in (-5.6, -2.9, -.1, 2.7, 5.5):   # dây điện cho tàu điện
    W.cyl((x,1.15,-4.98), .04, 1.6, '#7a94a8', res=.3, bake=False); W.box((x,2.67,-4.62), (.035,.035,.75), '#7a94a8', bake=False)
W.add([cyl((-6.2,2.59,-4.3), (6.4,2.59,-4.3), .009, n=16)], '#5a6a80', res=.4, bake=False)
# cột biển sáu cánh tay
W.box((0,.12,-1.98), (.36,.12,.36), '#5a94ac'); W.cyl((0,.1,-1.98), .055, 2.42, '#fffaf0', res=.4); W.ball((0,2.58,-1.98), .1, VANG, res=.4); W.block(0, -1.98, .2)
for t, s, y, c in (('Hơi nước',-1,1.4,'#4f8a74'), ('Tàu dầu',1,1.4,'#e07048'), ('Tàu điện',-1,1.78,'#8468b8'), ('Metro',1,1.78,'#3f9c84'), ('Cao tốc',-1,2.16,'#d8604e'), ('Đệm từ',1,2.16,'#3f9ca8')):
    W.sign(t, (s*.46, y, -1.89), .74, .25, bg=c, edge='#fffaf0'); W.add(extr([(0,.165),(.15,0),(0,-.165)] if s > 0 else [(0,.165),(-.15,0),(0,-.165)], .045, (s*.87, y, -1.925)), '#fffaf0', res=.4)
# nhà để tàu cũ bên trái, nhà ga kính bên phải
W.box((-5.4,1.0,-2.5), (.24,2.0,1.7), '#f0b8a0', 'architecture', 'brick'); W.box((-6.0,1.95,-2.5), (1.5,.12,1.9), '#7a94ac', 'roof', 'slate'); W.sign('Nhà nghỉ tàu già', (-5.0, 2.2, -1.62), 1.4, .28, bg='#a8604c', edge='#7a4438'); W.box((-5.35,2.05,-1.66), (2.6,.1,.1), '#8a5c4c', 'trim'); [W.box((x,1.02,-1.66), (.12,2.04,.12), '#8a5c4c', 'trim') for x in (-6.5,-4.1)]; W.mesh([(-6.7,2.1,-1.5),(-4.0,2.1,-1.5),(-4.0,2.62,-3.5),(-6.7,2.62,-3.5)], [(0,1,2,3)], '#8aa8c0', 'roofo', 'slate', uvs=[(0,0),(1.6,0),(1.6,1.2),(0,1.2)], flip_to=(0,1,.2)); W.mesh([(-6.7,2.08,-1.5),(-4.0,2.08,-1.5),(-4.0,2.6,-3.5),(-6.7,2.6,-3.5)], [(0,1,2,3)], '#e0d0bc', 'roofo', flip_to=(0,-1,-.2)); W.block(-4.1, -1.66, .1); W.block(-6.5, -1.66, .1)
V_ = []; m = 8   # vòm kính
for i in range(m+1): a = math.pi*i/m; V_ += [(4.95-1.25*math.cos(a), 1.35+.85*math.sin(a), -1.0), (4.95-1.25*math.cos(a), 1.35+.85*math.sin(a), -1.95)]
for i in range(m): W.mesh(V_, [(2*i,2*i+1,2*i+3,2*i+2)], ('#a4dcec','#c8ecf4')[i%2], 'roofo', flip_to=(0,1,0), bake=False); W.mesh(V_, [(2*i,2*i+1,2*i+3,2*i+2)], '#d4eef4', 'roofo', flip_to=(0,-1,0), bake=False)
[W.add(tube([(4.95-1.27*math.cos(a), 1.35+.87*math.sin(a), z) for a in np.linspace(0,math.pi,11)], .035), '#5a94ac', 'trim', res=.3) for z in (-1.0,-1.95)]; [W.box((4.95+s*1.25,.68,z), (.09,1.36,.09), '#5a94ac', 'trim') for s in (-1,1) for z in (-1.0,-1.95)]; [W.block(4.95+s*1.25, -1.48, .08, .5) for s in (-1,1)]
W.box((4.95,.55,-1.75), (.55,1.1,.34), '#3f9c84'); W.box((4.95,.78,-1.57), (.38,.34,.02), '#d4f0f8'); W.box((4.95,.45,-1.57), (.2,.05,.03), VANG); W.block(4.95,-1.75,.3,.2); W.sign('Vé tàu', (4.95, 1.3, -1.6), .6, .2, bg='#3f9c84', edge='#2c6c5c')
W.lamp(3.55, -.7, 1.95, '#3f7c98'); W.lamp(-3.75, -1.55, 1.95, '#3f7c98'); pt(W, -4.35, -.65, .17, .28, '#3f86a4', fl='#f27a90'); [W.box((x,y,-1.2), (w,h,.24), c) for x, y, w, h, c in ((-4.75,.2,.46,.34,'#5cb0a0'),(-4.4,.15,.28,.26,'#e8806a'))]; W.block(-4.6,-1.2,.35,.16)
shr(W, -6.4, -1.0, .36, '#f29eb6'); shr(W, 6.6, -1.1, .4, '#ffd85a'); W.tree(.2, -8.0, .95); W.tree(-8.2, -7.6, 1.1); flowers(-6, 6.4, -3.35, -3.2, 70); flowers(-6, 6, -5.45, -5.25, 40)
# phía sau: bên trái phố gạch cũ có ống khói, bên phải phố nhà kính mới (cũ -> mới)
def bld(x, z, w, h, c, g='#7cb4d4', roofc='#fffaf0', n=5):
    W.box((x,h/2,z), (w,h,1.4), c, 'architecture'); W.box((x,h+.05,z), (w+.14,.12,1.5), roofc, 'trim')
    for k in range(n): W.box((x, .95+(h-1.3)*k/(n-1), z+.71), (w*.82, (h-1.3)/n*.62, .04), g, 'trim', bake=False)
    for q in (-1, 0, 1): W.box((x+q*w*.21, h/2+.3, z+.735), (.05, h-1.1, .03), c, 'trim', bake=False)
bld(1.9, -9.0, 1.7, 4.3, '#f0e4d8'); bld(3.75, -9.8, 1.6, 5.6, '#c8dcec', '#5a9cc4', '#5a94ac', 6); bld(5.6, -8.9, 1.8, 4.7, '#f4d4c0', '#7cb4d4'); bld(7.6, -9.6, 1.6, 5.3, '#d4e8dc', '#5aa0b4', '#fffaf0', 6)
for x, w, h, c in ((-2.0,2.0,2.7,'#f0b49c'), (-4.2,2.0,3.1,'#e8a890'), (-6.4,2.1,2.6,'#f0b8a4')):
    W.house(x, -8.4, w=w, d=1.8, wh=h, rh=h+1.3, wall=('brick', c), roof=('slate', '#8aa8c0')); [W.box((x+s*w*.24,yy,-8.38), (.36,.5,.05), '#5a7c9c', 'trim') for s in (-1,1) for yy in (1.0,2.1)]; W.box((x+w*.3,h+1.05,-9.0), (.28,1.2,.28), '#c8705c', 'architecture')
W.zone('all', 0); W.orchard(('round',), n=3); W.forest(density=.6, kinds=('round','round','round','pine')); W.mountains('soft')
slim(W, .85); report(); W.finish(bake='nobake' not in sys.argv)
