import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch21', zones=dict(a=-12, b=0, c=12), theme='meadow', seed=21, path='tiles'); track(W)
PAS = ('#f7a08e', '#8fd4c0', '#ffd97a', '#a9c4f2', '#d0b0e8', '#f7b6cc')
def brk(x, y, z, nx, nz, u, h, col, res=.3, studs=True):   # our own brick: soft corners, domed button studs
    p = [box((x, y+h/2, z), nx*u/2-.004, h/2-.002, nz*u/2-.004, min(.022, u*.18))]
    if studs: p += [cyl((x+(i-(nx-1)/2)*u, y+h-.004, z+(j-(nz-1)/2)*u), (x+(i-(nx-1)/2)*u, y+h+u*.2, z+(j-(nz-1)/2)*u), u*.33, u*.25, n=26) for i in range(nx) for j in range(nz)]
    W.add(p, lambda P, n, c=col: mix(c, '#ffffff', ss(P[:,1]-y-h, 0, .05)*.3), 'trim', res=res)
def toycar(x, y, z, s, c, c2='#fff6e0', yaw=0):
    W.add([box((0,.075,0), .13,.035,.055,.02), box((-.015,.13,0), .07,.035,.048,.02)], c, at=(x,y,z), yaw=yaw, scale=s, res=.32); W.add([cyl((a*.075,.035,b*.05), (a*.075,.035,b*.068), .035) for a in (-1,1) for b in (-1,1)], '#e8c088', at=(x,y,z), yaw=yaw, scale=s, res=.35)
def toyduck(x, y, z, s, c='#f2c45c', yaw=0):
    W.add([ell((0,.11,0), .1,.06,.05), ell((.075,.19,0), .045,.045,.04), cap((-.08,.13,0), (-.135,.17,0), .024,.012)], c, at=(x,y,z), yaw=yaw, scale=s, res=.32); W.add([ell((.125,.18,0), .028,.012,.022)], '#e8804c', at=(x,y,z), yaw=yaw, scale=s, res=.35); W.add([box((0,.045,0), .1,.014,.04,.01)] + [cyl((a*.06,.03,b*.045), (a*.06,.03,b*.06), .03) for a in (-1,1) for b in (-1,1)], '#4a94ac', at=(x,y,z), yaw=yaw, scale=s, res=.35)
# ── a · sân xếp hình bên đồng lúa mì
W.zone('a')
W.room(.95, -.45, w=4.3, d=2.4, h=2.15, wall=('clapboard', '#dcf0ea'), floor=('deck', '#ffffff'), roof=('tiles', '#f0907c'), side=.55, back_window=[(1.0, 1.32, .8, .8)]); ZB = -2.85+.04
W.sign('Sân xếp hình', (.95, 2.36, -.02), 1.6, .32, bg='#4a94a8', edge='#35728a'); W.bunting((-1.0, 2.05, -.38), (2.95, 2.05, -.38), 11, .2)
W.table(.75, -1.3, 1.75, .66, .46, col='#fff4dc', leg='#4a8fa8', id='banXep'); rug(W, .85, -.98, 2.7, 1.3, '#f2a48e', '#fff2dc', '#5aa0b4')
W.shelf(-.7, -2.62, .8, 1.35, .28, 3, fill='boxes', col='#f0dcb4'); W.shelf(2.65, -2.62, .75, 1.6, .28, 4, fill='mix', col='#f0dcb4')
W.picture(.35, 1.62, ZB, .55, .44, 'sea', '#4a94a8'); W.curtain(1.95, 1.32, ZB, .8, .8, '#f7b6cc'); W.wallshelf(.35, 1.08, ZB, .8, 'books'); W.hanglamp(.7, 1.66, -1.5, '#f0a84c', .32); W.clock(-.7, 1.72, ZB, .15)
W.chair(1.75, -2.25, -25, '#5a86ba')
for k, (nx, c) in enumerate(((3, PAS[1]), (2, PAS[4]), (2, PAS[2]))): brk(-.72+.03*k, 1.36+.13*k, -2.62, nx, 2, .13, .125, c)
toycar(2.6, 1.61, -2.6, .95, '#e87a6a'); toyduck(2.85, .06, -.85, 1.35, '#ffd86a', -40); W.crate(2.7, -1.45, .42, col='#8cc0d0'); [brk(2.62+.13*(k%2), .4+.06*(k//2), -1.5+.1*(k%2), 2, 1, .08, .08, PAS[(k*2+1)%6]) for k in range(4)]
# lâu đài gạch khổng lồ
bx, bz, u, h = -2.95, -1.95, .22, .2
for side in (-1, 1):
    for r in range(8): brk(bx+side*.88, h*r, bz, 2, 2, u, h, PAS[(r+(side > 0)*2) % 6], studs=(r == 7))
    for s in (-1, 1): brk(bx+side*.88+s*.11, h*8, bz, 1, 2, u, h*.8, PAS[(3+(side > 0)) % 6])
    W.cyl((bx+side*.88, h*8, bz), .02, .95, '#fffaf0', prof='trim', res=.3); yy = h*8+.8; W.mesh([(bx+side*.88, yy+.14, bz), (bx+side*.88, yy-.14, bz), (bx+side*.88+.38, yy, bz)], [(0,1,2)], '#f27a6a' if side < 0 else '#4a94c0', 'trim', flip_to=(0,0,1), bake=False)
for r in range(5):
    for s in (-1, 1):
        if r < 5: brk(bx+s*.5, h*r, bz, 1, 2, u, h, PAS[(r*2+1+(s > 0)*3) % 6], studs=False)
brk(bx, h*5, bz, 6, 2, u, h, PAS[2], studs=False); brk(bx, h*6, bz, 5, 2, u, h, PAS[1])
W.block(bx-.88, bz, .26); W.block(bx+.88, bz, .26); W.block(bx, bz, .6, .24); W.clear(bx-1.2, bx+1.2, bz-.3, bz+.3); W.box((bx, .5, bz-.16), (.72, 1.0, .04), '#3f7f98', 'trim')
brk(-4.35, 0, -.95, 3, 2, .2, .18, PAS[0]); brk(-4.3, .18, -.95, 2, 2, .2, .18, PAS[3]); W.block(-4.35, -.95, .34, .24); brk(-1.6, 0, -1.2, 2, 2, .17, .15, PAS[4]); W.block(-1.6, -1.2, .2)
# cầu trượt nhỏ
sx, sz = 4.55, -1.7
W.add([cap((sx+a*.32, 0, sz+b*.3), (sx+a*.32, 1.62, sz+b*.3), .045) for a in (-1,1) for b in (-1,1)], '#4a8fb0', 'trim', res=.4); W.box((sx, .95, sz), (.72, .06, .7), '#ffd97a', 'trim'); W.add(extr([(-.52,0), (.52,0), (0,.5)], .78, (sx, 1.62, sz)), '#f0907c', 'roof', 'tiles'); W.add([cap((sx-.32,y,sz+.3), (sx+.32,y,sz+.3), .028) for y in (.25,.48,.71)], '#f27a6a', res=.35)
W.add([box((sx+.82,.5,sz), .66,.03,.24,.02,(0,0,-39))], '#f7a08e', 'trim'); W.add([box((sx+.82,.58,sz+s*.25), .67,.07,.025,.02,(0,0,-39)) for s in (-1,1)], '#f27a6a', 'trim'); W.block(sx+.4, sz, .95, .36); W.clear(sx-.5, sx+1.5, sz-.45, sz+.45)
W.house(-6.3, -3.4, w=3.0, d=2.8, wh=2.1, rh=3.7, wall=('clapboard', '#ffd9c4'), roof=('slate', '#7c9cc0')); W.window(-6.9, 1.2, -3.4, .6, .8, shutters='#458a88', flowers=True); W.door(-5.6, -3.4, .8, 1.6, '#3c80a6', arch=True)
wheat(W, -4.7, -1.45, -4.6, -2.7, 5, .2, .8); wheat(W, 3.5, 7.2, -4.8, -2.6, 5, .21, .85); wheat(W, 5.7, 7.2, -2.2, -1.2, 3, .2, .7)
pt(W, -1.5, -.55, .2, .32, '#4a88a6', fl='#f29eb6'); pt(W, 3.35, -.5, .2, .32, '#4a88a6', fl='#ffd85a'); shr(W, 3.45, -1.7, .36, fl='#f8c0d0')
# ── b · xưởng mộc đồ chơi (những năm 1930)
W.zone('b')
W.room(.15, -.35, w=5.5, d=2.8, h=2.3, wall=('clapboard', '#ffefcc'), floor=('deck', '#fff2dc'), roof=('tiles', '#e88a70'), side=.6, back_window=[(-.35, 1.42, 1.0, .85)], posts='#4a8c9c', beam='#4a8c9c'); ZB = -3.15+.04
W.sign('Xưởng đồ chơi gỗ 1932', (.15, 2.52, .02), 2.4, .34, bg='#3f7f94', edge='#2f6074')
W.table(-.35, -1.4, 2.1, .66, .54, col='#e8c088', leg='#4a8c9c', id='banMoc')
W.shelf(-2.05, -2.92, .95, 1.75, .3, 4, fill='none', col='#f0d4a4')   # đồ chơi gỗ bày trên kệ
for k, y0 in enumerate((.1, .525, .95, 1.375)):
    if k == 0: toycar(-2.3, y0, -2.9, 1.15, '#5aa0c0'); toycar(-1.85, y0, -2.9, 1.0, '#f0b84a')
    elif k == 1: toyduck(-2.28, y0, -2.9, 1.15, '#f2c45c'); toyduck(-1.86, y0, -2.9, .95, '#f8e8c8')
    elif k == 2: toycar(-2.28, y0, -2.9, 1.1, '#e87a6a'); W.add([box((-1.87,y0+.08,-2.9), .12,.05,.05,.02), box((-1.95,y0+.15,-2.9), .04,.05,.045,.01), cyl((-1.82,y0+.12,-2.9), (-1.82,y0+.19,-2.9), .02)] , '#5a9c84', res=.35)
    else: toyduck(-1.9, y0, -2.9, 1.0, '#a9c4f2'); W.add([ball((-2.32,y0+.06,-2.9), .06), ball((-2.2,y0+.05,-2.88), .05)], '#e88a7a', res=.4)
W.curtain(-.2, 1.42, ZB, 1.0, .85, '#8fc4c8'); W.picture(.72, 1.62, ZB, .5, .4, 'hill'); W.hanglamp(-.35, 1.78, -1.7, '#4a94a8', .34)
W.box((1.72, 1.55, ZB+.01), (1.05, .72, .04), '#5a9aa8', 'trim')   # bảng treo dụng cụ
W.add([extr([(0,-.05), (.42,-.03), (.42,.02), (0,.07)], .014, (1.3,1.68,ZB+.05))], '#dce6ee', res=.4); W.add([box((1.26,1.69,ZB+.05), .05,.075,.014,.02)], '#c07c4c', res=.4)
W.add([cap((1.95,1.32,ZB+.05), (1.95,1.6,ZB+.05), .014)], '#c89460', res=.35); W.add([box((1.95,1.62,ZB+.055), .075,.03,.022,.01)], '#64788c', res=.35)
for k in range(4): W.add([cap((1.32+.1*k,1.36,ZB+.05), (1.32+.1*k,1.44,ZB+.05), .016)], '#e0a058', res=.3); W.add([box((1.32+.1*k,1.31,ZB+.05), .011,.045,.006,.003)], '#c8d4de', res=.3)
W.books(.7, 1.02, ZB+.12, 4, .85); W.box((.72, 1.0, ZB+.1), (.6, .03, .2), TIMBER)
W.add([box((-.95,.585,-1.55), .13,.03,.035,.01), box((-1.02,.64,-1.55), .02,.03,.022,.01)], '#b87c50', res=.4); W.add([box((-.9,.63,-1.55), .012,.035,.028,.004,(0,0,24))], '#c8d4de', res=.3)   # cái bào
curls(W, 16, -1.5, .5, -.98, -.5, .055)
brl(W, 2.55, -.75, .2, .46, '#c89460'); W.add([cap((2.5+.06*k,.4,-.78+.03*(k%2)), (2.44+.09*k,.95+.05*k,-.8), .018) for k in range(4)], '#ecc890', res=.3)
for k in range(5): W.box((-3.25, .06+.075*k, -.95), (.62-.04*(k % 2), .06, .5), ('#e8c088', '#d8a870')[k % 2], 'wood')
W.block(-3.25, -.95, .32, .27); W.clear(-3.6, -2.9, -1.25, -.65); toyduck(-3.25, .42, -.95, 1.5, '#ffd86a', 25)
# nhà khung gỗ mái rơm kiểu Đan Mạch
W.house(-5.6, -3.0, w=3.6, d=3.0, wh=2.0, rh=3.9, axis='x', wall=('plaster', '#ffe7a8'), roof=('thatch', '#e4c07c'), ridge='#b88a58', corner='#3f7a8c', chimney=(.9, 0)); W.window(-6.4, 1.15, -3.0, .6, .7, frame='#fffaf0', flowers=True); W.window(-4.55, 1.15, -3.0, .6, .7, frame='#fffaf0', flowers=True); W.door(-5.5, -3.0, .75, 1.6, '#3f8a7c')
for x in (-7.3, -6.85, -5.98, -5.02, -3.95): W.box((x, 1.02, -2.97), (.07, 1.95, .05), '#3f7a8c', 'trim')
W.box((-5.6, .62, -2.965), (3.5, .07, .05), '#3f7a8c', 'trim'); W.box((-5.6, 1.66, -2.965), (3.5, .07, .05), '#3f7a8c', 'trim')
windmill(W, 6.6, -8.5, 1.15); wheat(W, 3.6, 9.0, -6.8, -4.6, 4, .22); 
W.tree(5.4, -3.9, 1.05); pt(W, 3.15, -.55, .2, .32, '#4a88a6', fl='#f27a6a'); W.bench(4.7, -1.1, 1.3, '#4a94b0'); shr(W, -4.4, -2.2, .36, fl='#f29eb6'); shr(W, 5.6, -2.0, .42, fl='#ffd85a'); W.fence(5.3, -3.2, 7.4, -3.2, 'picket')
# ── c · phòng thử gạch năm 1958
W.zone('c')
W.room(0, -.35, w=5.2, d=2.8, h=2.35, wall=('clapboard', '#e2eff6'), floor=('floortile', '#f6ead6'), roof=('slate', '#8fb0c8'), rtype='flat', side=.6, back_window=[(1.55, 1.45, 1.1, .85)], posts='#fffaf0', beam='#e88a74'); ZB = -3.15+.04
W.sign('Phòng thử gạch 1958', (0, 2.7, .02), 2.2, .34, bg='#e07a64', edge='#b0584c')
W.table(-.1, -1.4, 2.3, .68, .54, col='#fff6e4', leg='#4a8ca4', id='banThu'); rug(W, -.05, -.95, 3.0, 1.25, '#6aa8bc', '#fff2dc', '#f0a088')
W.shelf(-2.05, -2.92, .95, 1.8, .3, 4, fill='none', col='#f4e4c8')
for k in range(4):
    y0 = .1+.4375*k; c = [PAS[(k+q*2) % 6] for q in range(3)]
    W.box((-2.3, y0+.09, -2.9), (.36, .18, .24), ('#4a94ac', '#f0b84a', '#5a9c84', '#e87a6a')[k]); [brk(-2.38+.09*q, y0+.18, -2.88, 1, 2, .08, .06, c[q]) for q in range(3)]
    if k % 2: brk(-1.83, y0, -2.9, 3, 2, .1, .09, c[0]); brk(-1.85, y0+.09, -2.9, 2, 2, .1, .09, c[1])
    else: W.books(-1.84, y0, -2.9, 5, .95)
W.curtain(1.55, 1.45, ZB, 1.1, .85, '#f2b46c'); W.hanglamp(-.1, 1.82, -1.6, '#e87a64', .34); W.hanglamp(1.5, 1.82, -1.8, '#e87a64', .34)
# bảng phác nhiều kiểu ruột gạch
W.box((-.55, 1.5, ZB), (1.45, .86, .04), '#3f7f94', 'trim'); W.box((-.55, 1.5, ZB+.015), (1.33, .74, .04), '#fffaf0', 'trim'); Q = ZB+.04
for k in range(6):
    cx, cy = -1.0+.45*(k % 3), 1.68-.35*(k//3); W.add([box((cx,cy+s*.09,Q), .155,.01,.004,.002) for s in (-1,1)] + [box((cx+s*.15,cy,Q), .01,.1,.004,.002) for s in (-1,1)], '#4a7a9c', 'trim', res=.3)
    if k == 0: W.add([box((cx,cy,Q), .008,.085,.004,.002)], '#e07a64', 'trim', res=.3)
    elif k == 1: W.add([box((cx+d,cy,Q), .008,.085,.004,.002) for d in (-.05,.05)], '#e07a64', 'trim', res=.3)
    elif k == 2: W.add([box((cx,cy,Q), .1,.008,.004,.002,(0,0,r)) for r in (30,-30)], '#e07a64', 'trim', res=.3)
    elif k == 3: W.add([box((cx,cy,Q), .14,.008,.004,.002)], '#e07a64', 'trim', res=.3)
    elif k == 4: W.add([p for d in (-.05,.05) for p in ring((cx+d,cy,Q), .036,.009,axis='z',n=8)], '#e07a64', 'trim', res=.3)
    else: W.add([ell((cx+d,cy,Q), .02,.02,.004) for d in (-.08,0,.08)], '#e07a64', 'trim', res=.4)
# đồng hồ chỉ 13 giờ 58
cx, cy = .62, 1.68; W.add(cyl((cx,cy,ZB), (cx,cy,ZB+.04), .2, .19), '#4a8ca4', res=.7); W.add(cyl((cx,cy,ZB+.038), (cx,cy,ZB+.05), .165), '#fffaf0', res=.7); W.mark('dongho', cx, cy, ZB+.06)
for k in range(12): a = k*math.pi/6; W.add(ell((cx+math.sin(a)*.135, cy+math.cos(a)*.135, ZB+.052), .011 if k % 3 == 0 else .006, .011 if k % 3 == 0 else .006, .004), '#4c465c', res=.25)
for a, L, r, c in ((59, .08, .010, '#4c465c'), (348, .125, .007, '#4c465c')): t = math.radians(a); W.add(cap((cx,cy,ZB+.056), (cx+math.sin(t)*L, cy+math.cos(t)*L, ZB+.056), r), c, res=.35)
W.add([ball((cx,cy,ZB+.058), .014)], '#e07a64', res=.35)
W.shelf(2.2, -2.95, .75, .95, .28, 2, fill='mix', col='#f4e4c8'); W.books(2.15, 1.01, -2.95, 5, .9); W.chair(1.35, -2.35, -15, '#5a86ba'); W.wallshelf(.62, 1.15, ZB, .6, 'jars')
W.books(-.98, .59, -1.6, 2, .8, lying=True); W.cyl((.95, .54, -1.62), .045, .1, '#e87a6a', res=.45); W.add([cap((.93+.02*k,.6,-1.62), (.9+.035*k,.74+.02*(k%2),-1.63), .007) for k in range(4)], '#f0b84a', res=.3); W.box((.55, .545, -1.58), (.34, .01, .24), '#fffdf4', rot=(0,8,0)); W.crate(-2.1, -1.0, .4, col='#f0b84a'); [brk(-2.2+.14*(k%2), .38+.05*(k//2), -1.05+.09*(k%2), 2, 1, .08, .08, PAS[(k*2)%6]) for k in range(4)]
W.house(5.6, -3.6, w=4.0, d=3.0, wh=2.9, rh=3.2, axis='x', wall=('brick', '#f8c8b0'), roof=('slate', '#a4b8cc'), ridge=None); [W.window(x, 1.75, -3.6, .75, .9) for x in (4.3, 5.6, 6.9)]; W.door(5.0, -3.6, .8, 1.15, '#3c80a6'); W.awning(5.6, 2.55, -3.56, 3.8, .45, '#4fa09a', '#fffaf0', .2, 12)
W.house(-5.4, -3.5, w=3.2, d=3, wh=2.3, rh=4.0, wall=('clapboard', '#fff0d4'), roof=('tiles', '#e88a70')); W.window(-6.1, 1.25, -3.5, .65, .85, shutters='#458a88', flowers=True); W.door(-4.75, -3.5, .85, 1.7, '#c86a5c', arch=True)
def van(x, z):   # xe chở đồ chơi, dáng tự vẽ
    c = '#5aa8b8'; W.add([box((x+.12,.62,z), .58,.33,.34,.12), box((x-.62,.45,z), .26,.2,.31,.12)], c, res=.5); W.box((x+.12, .36, z+.345), (1.1, .09, .02), '#fffaf0', 'trim'); W.box((x-.36, .76, z), (.12, .24, .6), '#dff4fa', 'trim'); W.box((x-.22, .74, z+.345), (.26, .24, .02), '#dff4fa', 'trim')
    for q, cc in ((.12, PAS[2]), (.36, PAS[0])): brk(x+q, .52, z+.33, 2, 1, .1, .09, cc)
    for s in (-.5, .5): W.add([cyl((x+s,.19,z+.27), (x+s,.19,z+.38), .19)], '#4a5068', res=.5); W.add([cyl((x+s,.19,z+.37), (x+s,.19,z+.395), .1)], '#fff6e4', res=.45)
    W.add([ball((x-.86,.46,z+.18), .055)], '#ffe49a', res=.4); W.block(x-.1, z, .85, .42); W.clear(x-1, x+.8, z-.45, z+.45)
van(4.55, -1.4); W.tree(6.7, -1.9, 1.1); W.tree(-7.0, -2.0, 1.05, 'birch'); W.lamp(3.15, -.65, 2.1, '#4f7c94'); W.bench(-4.3, -1.2, 1.3, '#5a94b0'); pt(W, -2.95, -.6, .2, .32, '#4a88a6', fl='#f27a6a'); pt(W, 2.85, -1.5, .18, .3, '#4a88a6', fl='#ffffff'); shr(W, -3.4, -2.4, .38, fl='#f29eb6'); W.fence(-7.4, -2.6, -6.9, -2.6)
W.zone('all', 0); W.orchard(n=6); W.forest(density=.7); W.mountains('low')
report(); W.finish(bake='nobake' not in sys.argv)
