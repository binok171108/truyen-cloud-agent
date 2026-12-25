import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch40', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=40, path='paving'); track(W); small(W, 1.0); W.clock = lambda *a: clockL(W, *a)
hang = lambda *a: lampL(W, *a); vase = lambda *a: vaseL(W, *a)
CR, BL, TE, CO, YE, BR = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c'
def dish(x, y, z, r=.1, c='#fffaf0', rim='#5a9cc0', food=None, h=.02):
    W.add(lathe([(r*.5,0), (r*.95,h), (r,h*1.3), (r*.86,h*1.2), (0,h*.5)], (x,y,z), n=16), lambda P, n: np.where((np.hypot(P[:,0]-x,P[:,2]-z) > r*.84)[:,None], hexrgb(rim), hexrgb(c)), res=.8)
    if food: W.add([ell((x+math.cos(k*2.4)*r*.38,y+h*1.1+.012*(k%2),z+math.sin(k*2.4)*r*.38), r*.3,r*.2,r*.26) for k in range(5)], food, res=.24)
def bowl(x, y, z, r=.065, c='#fffaf0', rim='#5a9cc0', rice=True): W.add(lathe([(r*.45,0), (r*.5,r*.15), (r,r*.75), (r*.9,r*.75), (0,r*.3)], (x,y,z), n=14), lambda P, n: np.where((P[:,1]-y > r*.55)[:,None], hexrgb(rim), hexrgb(c)), res=.8); rice and W.add(ell((x,y+r*.72,z), r*.84,r*.42,r*.84), '#fffdf6', res=.26)
def tower(x, z, w, h, col, win='#fdf0c8', y=0, nx=4, d=2.0, cap_=None, gap=.62):   # nhà cao tầng, cửa sổ vẽ bằng ô phẳng
    W.box((x,y+h/2,z-d/2), (w,h,d), col, 'architecture'); f = z+.012; q = []
    for i in range(nx):
        for j in range(int((h-.5)/gap)):
            a, b = x-w/2+w*(i+.5)/nx, y+.45+j*gap; s = w/nx*.28; q += [(a-s,b,f),(a+s,b,f),(a+s,b+gap*.55,f),(a-s,b+gap*.55,f)]
    W.mesh(q, [(i,i+1,i+2,i+3) for i in range(0,len(q),4)], win, 'architecture', bake=False, flip_to=(0,0,1)); W.box((x,y+h+.04,z-d/2), (w+.16,.12,d+.12), cap_ or CR, 'trim')
def car(x, z, c='#ffc93c', yaw=0, top=None, check=False, s=1.0):   # xe hơi tròn trịa, dáng tự vẽ
    A = dict(at=(x,0,z), yaw=yaw, scale=s); W.add([box((0,.35,0), .74,.13,.31,.09), box((.50,.40,0), .22,.08,.29,.06), box((-.54,.41,0), .2,.08,.29,.06)], c, res=.42, **A); W.add([box((-.04,.60,0), .36,.14,.27,.09)], top or c, res=.42, **A); W.add([box((-.04+q,.60,0), .15,.09,.279,.02) for q in (-.17,.17)], '#8fc8dc', res=.35, **A)
    W.add([cyl((q,.17,e*.24), (q,.17,e*.33), .165) for q in (-.44,.44) for e in (-1,1)], '#47506a', res=.4, **A); W.add([cyl((q,.17,.33), (q,.17,.34), .085) for q in (-.44,.44)], '#e8eef2', res=.4, **A); W.add([ell((.735,.40,q*.19), .03,.05,.05) for q in (-1,1)], '#fff2c0', res=.28, **A); W.add([box((0,.28,.312), .70,.018,.008,.003)], CR, res=.3, **A)
    if check: W.add([box((-.32+.09*k,.42,.313), .022,.022,.008,.003) for k in range(8)], '#4a4a60', res=.3, **A); W.add([box((-.04,.785,0), .10,.045,.05,.015)], '#fff4d0', res=.35, **A)
    W.block(x, z, .76*s, .34*s); W.clear(x-.85, x+.85, z-.42, z+.42)
def steppot(x, y, z, c, s=1.0): W.add(lathe([(.08*s,0), (.105*s,.02*s), (.105*s,.13*s), (.115*s,.14*s), (.10*s,.14*s), (0,.10*s)], (x,y,z), n=16), c, res=.8); W.add([cap((x+q*.10*s,y+.10*s,z), (x+q*.145*s,y+.10*s,z), .013*s) for q in (-1,1)], '#5c4c5c', res=.25)
# ── a · bữa cơm ngoài vườn
W.zone('a')
W.box((.35,.03,-.93), (5.2,.08,1.62), '#ffffff', 'wood', 'deck'); W.deck(-2.2, 2.9, -1.72, -.14, .07); W.clear(-2.3, 3.0, -1.85, -.08); W.box((.35,.0,-.11), (5.2,.1,.05), BR, 'trim')
W.room(.9, -1.75, w=4.3, d=1.75, h=2.15, wall=('clapboard', '#ffeccb'), floor=('floortile', '#f0ead8'), roof=('tiles', '#5b9fb4'), rtype='gable', rh=3.05, side=.6, posts=CR, beam='#d8745c', ridge='#3f7c92', back_window=[(-1.2, 1.4, .85, .75)], fy=.07); ZB = -3.5+.04
W.sign('Bếp Vườn', (.9, 2.36, -1.2), 1.35, .32, bg='#d8745c', edge='#a04c3c')
W.curtain(-.3, 1.4, ZB, .85, .75, '#7cc0b8'); W.box((-.3,.42,-3.12), (1.5,.72,.52), '#6fb0b4', 'trim'); W.box((-.3,.80,-3.12), (1.6,.06,.58), CR, 'trim'); [W.box((-.79+.49*k,.42,-2.85), (.42,.56,.02), '#a4d4d0', 'trim') for k in range(3)]; dots(W, [(-.65+.49*k,.55,-2.83) for k in range(3)], .022, YE)
steppot(-.65, .83, -3.1, CO, 1.15); steppot(-.2, .83, -3.1, '#4a94b0', .95); W.add([cyl((.2,.83,-3.12), (.2,1.0,-3.12), .055)], YE, res=.4); W.add([cap((.18+.015*k,.95,-3.12), (.14+.045*k,1.2,-3.13), .009) for k in range(4)], '#b88a5e', res=.24)
W.box((1.15,.5,-3.14), (.85,.88,.5), '#e8eef0', 'trim'); W.box((1.15,.40,-2.88), (.62,.42,.02), '#5c6d86', 'trim'); W.box((1.15,.96,-3.14), (.9,.05,.54), '#5c6d86', 'trim'); dots(W, [(.86+.19*k,.80,-2.87) for k in range(4)], .03, CO); steppot(1.0, .985, -3.14, '#c8d4dc', 1.1); W.box((1.15,1.98,-3.3), (.7,.32,.3), '#d8745c', 'trim'); W.box((1.15,1.80,-3.24), (.86,.06,.42), CR, 'trim')
W.shelf(2.35, -3.28, 1.0, 1.7, .3, 4, fill='jars', col='#e8c898', y=.07); W.wallshelf(1.15, 1.35, ZB, .9, 'plants'); W.clock(.45, 1.72, ZB, .14, CO)
W.add([cap((.62,1.62,ZB+.05), (1.68,1.62,ZB+.05), .012)], '#8e6656', res=.2) if 0 else None
hang(-.35, 1.7, -2.3, CO, .34); hang(2.1, 1.7, -2.3, CO, .34); W.rug(.6, -2.3, 2.6, .7, '#e8967c', '#fff2dc', '#4a94a8')
# bàn ăn dọn sẵn
W.table(.35, -.98, 2.5, .74, .46, col='#e8bc80', leg='#8e6656', id='banAn'); Y0 = .07+.46
W.box((.35,Y0+.006,-.98), (1.5,.012,.76), '#fff6e4', 'trim'); [W.box((.35+s*.68,Y0+.0135,-.98), (.06,.004,.765), CO, 'trim') for s in (-1,1)]; W.mark('canh', .35, Y0+.14, -1.0)
W.add(lathe([(.09,0), (.17,.055), (.185,.10), (.165,.10), (0,.055)], (.35,Y0+.012,-1.0), n=18), lambda P, n: np.where((P[:,1]-Y0 > .085)[:,None], hexrgb('#4a94b0'), hexrgb('#fffaf0')), res=.8); W.add(ell((.35,Y0+.088,-1.0), .160,.012,.160), '#f2a860', res=.35); W.add([ell((.35+a,Y0+.102,-1.0+b), .035,.014,.028) for a, b in ((-.07,.03),(.05,-.05),(.08,.06),(-.03,-.08))], '#8cc05c', res=.25); W.add([ell((.35+a,Y0+.103,-1.0+b), .026,.014,.026) for a, b in ((0,.02),(-.09,-.04),(.02,.10))], '#e8604c', res=.25)
dish(-.05, Y0+.012, -1.12, .125, food='#7cbc54', rim='#7cbf8c'); dish(.76, Y0+.012, -1.12, .125, food='#e8a050', rim='#e87a64'); dish(-.02, Y0+.012, -.82, .10, food='#ffd45c', rim=YE)
for x, z in ((-.42,-1.12), (-.36,-.78), (.35,-.72), (.72,-.80), (1.05,-1.12)): bowl(x, Y0+.012, z); W.add([cap((x+.09,Y0+.018,z-.06), (x+.105,Y0+.018,z+.07), .006)]+[cap((x+.115,Y0+.018,z-.06), (x+.125,Y0+.018,z+.07), .006)], BR, res=.2)
W.cyl((-.72,Y0,-1.05), .085, .16, '#c8d8e0', res=.45); W.add(ell((-.72,Y0+.165,-1.05), .087,.03,.087), '#e4eef2', res=.35); W.ball((-.72,Y0+.2,-1.05), .02, CO, res=.3); vase(-.62, Y0, -.78, '#7ab8c8', '#f28aa4', .95)
[W.chair(x, z, yw, c, .92) for x, z, yw, c in ((-1.25,-1.15,75,'#5a86ba'), (1.95,-1.15,-75,'#5a86ba'))]; stool(W, 1.72, -.52, '#e87a64', .34) if 0 else None
# nhà, cây treo đèn, luống rau, xích đu, bồn hoa
W.house(-4.35, -2.5, w=3.1, d=3.0, wh=2.25, rh=3.9, wall=('clapboard', '#dceee4'), roof=('tiles', '#ea8a70')); W.window(-4.95, 1.25, -2.5, .7, .85, shutters='#e0895c', flowers=True, glow=True); W.door(-3.6, -2.5, .85, 1.7, BL, arch=True)
W.tree(4.75, -1.6, 1.1)
bulbline(W, (-2.75,2.25,-1.9), (.9,2.38,-1.25), 8, .28); bulbline(W, (.9,2.38,-1.25), (4.6,2.1,-1.5), 7, .24)
for r in range(2):
    W.box((5.75,.07,-.75-.62*r), (1.9,.14,.42), '#b88a60', 'wood'); W.box((5.75,.135,-.75-.62*r), (1.8,.03,.34), '#8a6456', 'trim'); W.add([ell((4.98+.31*k,.22,-.75-.62*r), .12,.10,.11) for k in range(6)], (lambda P, n: mix('#3f9454','#b4e070', ss(n[:,1],-.4,.8))) if r else (lambda P, n: mix('#c8503c','#ff9c74', ss(n[:,1],-.4,.8))), 'foliage', res=.24)
W.block(5.75, -1.05, 1.0, .5); W.clear(4.75, 6.75, -1.65, -.5); pt(W, -2.45, -.35, .2, .32, '#4a88a6', fl='#f29eb6'); pt(W, 3.2, -.45, .19, .3, '#4a88a6', fl='#ffd85a'); W.fence(-6.8, -1.7, -5.95, -1.7); W.fence(5.0, -2.3, 7.0, -2.3); shr(W, -5.55, -1.45, .4, fl='#ffd85a'); shr(W, -2.75, -2.1, .34, fl='#f29eb6'); wbasket(W, 2.62, -.42, .17, .2, fill=('#e8604c','#ffb43c'), y=.07)
W.house(6.6, -6.0, w=3.2, d=3, wh=2.3, rh=3.8, axis='x', wall=('plaster', '#f8dcc8'), roof=('tiles', '#7a9cb8'), ridge='#5a7c98'); W.window(5.9, 1.3, -6.0, .7, .8, glow=True); W.tree(-6.6, -3.6, 1.1); W.tree(6.15, -3.1, 1.15)
# ── b · vỉa hè New York năm 1973
W.zone('b')
W.paving(-6.2, 6.2, -1.45, -.14, 'paving', '#fff8ec'); W.mesh([(-6.4,.012,-1.5),(6.4,.012,-1.5),(6.4,.012,-3.0),(-6.4,.012,-3.0)], [(0,1,2,3)], '#8c9cb4', 'stone', flip_to=(0,1,0)); W.clear(-6.4, 6.4, -3.3, -1.4); W.box((0,.03,-1.47), (12.6,.09,.08), '#e8e2d4', 'stone'); W.box((0,.03,-3.02), (12.6,.09,.08), '#e8e2d4', 'stone')
[W.box((-5.4+1.2*k,.02,-2.25), (.6,.012,.06), CR, 'trim') for k in range(10)]; W.paving(-6.2, 6.2, -3.7, -3.06, 'paving', '#f8f0e4')
# dãy nhà bên kia phố
W.house(-1.55, -3.7, w=3.7, d=2.4, wh=3.3, rh=3.5, axis='x', wall=('clapboard', '#ffe9c8'), roof=('slate', '#8ca4c0'), ridge=None, corner=CR); W.box((-1.55,3.42,-3.66), (3.9,.16,.2), CR, 'trim'); W.awning(-1.55, 2.05, -3.66, 1.7, .62, '#3f7f98', '#fffaf0', .16, 8); W.door(-1.95, -3.7, .62, 1.6, '#c86a50', glow=False); W.door(-1.15, -3.7, .62, 1.6, '#c86a50'); W.sign('Khách sạn Đại Lộ', (-1.55, 2.38, -3.6), 2.1, .3, bg='#3f7f98', edge='#2f6074')
[W.window(x, 2.88, -3.7, .5, .5) for x in (-2.9,-2.0,-1.1,-.2)]; [W.window(x, 1.15, -3.7, .55, .8, flowers=True) for x in (-2.95,-.15)]; [W.add([cap((x,0,-3.15), (x,1.86,-3.15), .03)], YE, res=.25) for x in (-2.35,-.75)]
W.box((-1.55,.02,-3.38), (1.0,.02,.6), '#d8604c', 'trim')
W.house(1.55, -3.7, w=2.3, d=2.4, wh=2.7, rh=2.9, axis='x', wall=('brick', '#f4bca0'), roof=('slate', '#a4b8cc'), ridge=None, corner=CR); W.box((1.55,2.82,-3.66), (2.5,.16,.2), CR, 'trim'); W.awning(1.55, 1.75, -3.66, 2.0, .5, '#e87a64', '#fffaf0', .18, 8); W.box((1.2,.85,-3.66), (1.2,.95,.04), '#a8dcec', 'trim'); W.box((1.2,.40,-3.64), (1.3,.08,.1), CR, 'trim'); W.door(2.25, -3.7, .6, 1.5, TE); W.sign('Hoa tươi', (1.55, 2.08, -3.6), 1.2, .26, bg='#4f9470', edge='#38704f'); [W.window(x, 2.42, -3.7, .5, .4) for x in (.9,1.55,2.2)]
W.add([ell((.75+.2*k,.62+.05*(k%2),-3.62), .085,.075,.06) for k in range(5)], '#f27a90', res=.24); W.add([ell((.85+.2*k,.52,-3.62), .1,.07,.06) for k in range(4)], '#5cae5c', 'foliage', res=.24)
W.house(-5.2, -3.7, w=2.9, d=2.4, wh=2.9, rh=3.05, axis='x', wall=('brick', '#e8b49c'), roof=('slate', '#8ca4c0'), ridge=None, corner=CR); W.box((-5.2,3.0,-3.66), (3.1,.16,.2), CR, 'trim'); W.steps(-4.6, -3.25, .8, 2); W.door(-4.6, -3.7, .7, 1.55, BL, y=.2); W.window(-5.8, 1.35, -3.7, .7, .9, shutters=TE); [W.window(x, 2.5, -3.7, .55, .6) for x in (-6.1,-5.2,-4.3)]
W.house(5.3, -3.7, w=2.9, d=2.4, wh=3.1, rh=3.25, axis='x', wall=('clapboard', '#d4e8f0'), roof=('slate', '#8ca4c0'), ridge=None, corner=CR); W.box((5.3,3.2,-3.66), (3.1,.16,.2), CR, 'trim'); [W.window(x, 2.6, -3.7, .55, .6) for x in (4.4,5.3,6.2)]; W.door(4.5, -3.7, .7, 1.6, '#c86a50'); W.window(5.7, 1.2, -3.7, 1.0, .9)
for x, z, w, h, c in ((-7.6,-9,2.6,7.4,'#cfe0ec'), (-3.9,-10,2.3,9.4,'#f4d4c0'), (.35,-10.5,2.2,7.9,'#d8e8d8'), (3.6,-9.5,2.4,10.4,'#dcd4f0'), (7.4,-10.5,2.7,8.2,'#fbe4c0')): tower(x, z, w, h, c)
W.add([cap((3.6,10.5,-10.5), (3.6,12.2,-10.5), .09,.02)], '#8ca4c0', res=.3); W.box((-3.9,9.75,-11), (1.3,.7,1.2), '#f8e0d0', 'trim'); W.box((-3.9,10.3,-11), (.7,.6,.7), CR, 'trim')
# văn phòng của anh Engel (mặt trước mở)
W.room(3.95, -.38, w=2.5, d=1.05, h=2.1, wall=('clapboard', '#e0f0e8'), floor=('deck', '#ffffff'), roof=('slate', '#a4b8cc'), rtype='flat', side=.75, posts=CR, beam='#4a8ca4', oh=.2); ZB = -1.43+.04; W.sign('Văn phòng của Joel', (3.95, 2.42, -.1), 1.85, .3, bg='#4a8ca4', edge='#35687c')
W.box((3.7,1.38,ZB), (1.1,.72,.04), BR, 'trim'); W.box((3.7,1.38,ZB+.015), (1.02,.64,.04), '#4f8f7c', 'trim'); HB = [(3.7+dx*.19,1.38+dy*.165) for dx, dy in ((-1,0),(0,0),(1,0),(-.5,1),(.5,1),(-.5,-1),(.5,-1))]; hexlines(W, HB, .110, .013, '#f4fff4', ZB+.042); dots(W, [(3.7+dx*.19,1.38+dy*.165,ZB+.05) for dx, dy in ((-1,0),(0,0),(1,0),(-.5,1),(.5,1),(-.5,-1),(.5,-1))], .018, YE); W.wallshelf(4.68, 1.35, ZB, .5, 'books'); hang(3.7, 1.72, -.85, CO, .22)
W.table(3.55, -.82, 1.05, .42, .5, col='#e8c088', leg='#4a8ca4', id='banJoel'); yj = .55; W.add([box((3.35,yj+.035,-.84), .085,.035,.075,.02)], '#4a5a78', res=.4); W.add([cyl((3.35,yj+.06,-.79), (3.35,yj+.085,-.775), .042)], CR, res=.42); [W.box((3.78+.006*k,yj+.012+.02*k,-.84), (.24,.018,.17), (CR,'#cfe4ec')[k%2], rot=(0,k*9%14-7,0)) for k in range(4)]
# xe hơi mở cốp: bộ điện thoại to đùng
car(-4.35, -.92, '#5aa4ac', 180, '#fff6e6'); W.add([box((-3.86,.62,-.92), .02,.22,.27,.01,(0,0,-32))], '#5aa4ac', res=.35); W.box((-3.72,.47,-.92), (.34,.12,.5), '#4a5a78', 'trim'); W.box((-3.74,.60,-.92), (.34,.22,.46), '#d8c8a0', 'trim'); W.box((-3.74,.62,-.685), (.28,.13,.02), '#4a5a78', 'trim'); dots(W, [(-3.83+.06*k,.62,-.67) for k in range(4)], .018, YE); W.add(tube([(-3.60,.68,-.8), (-3.5,.74,-.72), (-3.46,.66,-.66)], .012), '#4a4a60', res=.2); W.mark('copxe', -3.74, .72, -.8)
car(-5.6, -2.55, '#ffc93c', 0, None, True); car(3.1, -1.98, '#ffc93c', 180, None, True); car(5.4, -2.6, '#e8806a', 0, CR)
# quầy báo, vòi nước, cột đèn, xe bánh mì vòng, thùng thư
W.table(.55, -.88, 1.15, .5, .52, col='#e8c088', leg='#3f7f98', id='banPho'); W.box((.55,.27,-.64), (1.05,.36,.03), '#5aa0b4', 'trim'); [W.box((.55+s*.26,.27,-.62), (.42,.26,.02), '#fff0d0', 'trim') for s in (-1,1)]
W.box((-1.75,.45,-1.0), (.95,.7,.5), '#e87a64', 'trim'); W.box((-1.75,.83,-1.0), (1.05,.06,.6), CR, 'trim'); [W.add([cyl((-2.0+s*0+.5*s+.0,.14,-.76), (-2.0+.5*s,.14,-.70), .14)], '#47506a', res=.4) for s in (0,1)]; W.add([cap((-1.75,.86,-1.05), (-1.75,1.75,-1.05), .02)], CR, res=.25); W.block(-1.75, -1.0, .5, .27); W.clear(-2.3, -1.2, -1.3, -.65)
for k in range(8): a0, a1 = 2*math.pi*k/8, 2*math.pi*(k+1)/8; W.mesh([(-1.75+.72*math.cos(a0),1.62,-1.05+.6*math.sin(a0)), (-1.75+.72*math.cos(a1),1.62,-1.05+.6*math.sin(a1)), (-1.75,1.98,-1.05)], [(0,1,2)], (YE,CR)[k%2], 'trim', flip_to=(math.cos(a0+.4),.8,math.sin(a0+.4)), bake=False)
donuts(W, [(-1.98,.95,-1.0), (-1.75,.95,-1.0), (-1.52,.95,-1.0)], .055, .022, '#c88a50'); W.add([cyl((-1.75,.45,-.745), (-1.75,.45,-.735), .15)], CR, res=.5); donuts(W, [(-1.75,.45,-.73)], .085, .03, '#c88a50')
W.add([cyl((-.62,0,-1.22), (-.62,.36,-1.22), .075), cyl((-.62,.33,-1.22), (-.62,.37,-1.22), .10), ell((-.62,.40,-1.22), .08,.07,.08), cyl((-.74,.24,-1.22), (-.50,.24,-1.22), .04)], '#e8604c', res=.4); W.block(-.62, -1.22, .12); W.lamp(2.35, -1.2, 2.2, '#3f7f98'); W.lamp(-2.85, -1.2, 2.2, '#3f7f98')
W.box((1.75,.42,-1.15), (.34,.62,.3), BL, 'trim'); W.add(cyl((1.75,.73,-1.3), (1.75,.73,-1.0), .17), BL, 'trim', res=.5); W.box((1.75,.66,-.99), (.2,.03,.02), CR, 'trim'); W.block(1.75, -1.15, .2); W.tree(-5.9, -1.15, .85) if 0 else None; pt(W, -2.95, -.45, .18, .3, '#4a88a6', fl='#ffd85a'); pt(W, 2.42, -.42, .18, .3, '#4a88a6', fl='#f27a90'); W.tree(-6.6, -1.25, .95)
for x, z, c, d in ((1.15,-.32,'#a8b4cc',1), (.92,-.24,'#d8dce8',-1), (2.95,-.02,'#a8b4cc',-1)):   # chim bồ câu nhặt vụn bánh
    W.add([ell((x,.075,z), .075,.05,.045,(0,0,14*d)), ball((x+.065*d,.135,z), .03), ell((x-.08*d,.075,z), .045,.014,.025)], c, res=.28); W.add([cap((x+.09*d,.135,z), (x+.115*d,.128,z), .008,.003)], '#f0a83c', res=.2)
W.box((2.35,1.72,-1.13), (.86,.2,.03), '#3f8a5c', 'trim') if 0 else W.sign('Đại lộ số 6', (-2.85, 1.8, -1.1), .95, .22, bg='#3f8a5c', edge='#2c6844')
W.add([cyl((-3.35,0,-1.2), (-3.35,.42,-1.2), .14,.16)], '#5c8a94', res=.42); W.cyl((-3.35,.42,-1.2), .17, .04, '#3f6470', res=.4); W.block(-3.35, -1.2, .18)
for x in (-3.4, 1.0): W.box((x,.16,-3.38), (.5,.26,.3), '#c89464', 'wood'); W.add([ell((x+.13*q,.34,-3.36), .12,.11,.11) for q in (-1,0,1)], lambda P, n: mix('#3f9454','#a8dc62', ss(n[:,1],-.4,.8)), 'foliage', res=.24); dots(W, [(x+.09*q,.42+.03*(q%2),-3.27) for q in (-2,-1,0,1,2)], .034, '#f27a90')
# ── c · đồi cột sóng, những ô sáu cạnh
W.zone('c'); HX = (-3.9, -.85, 2.2); R = 1.76; HZ = -1.78
def hexz(cx, cz, c):
    V_ = [(cx,.018,cz)]+[(cx+R*math.sin(k*math.pi/3), W.h(W.x0+cx+R*math.sin(k*math.pi/3), cz+R*math.cos(k*math.pi/3))+.018, cz+R*math.cos(k*math.pi/3)) for k in range(6)]; W.mesh(V_, [(0,k+1,(k+1)%6+1) for k in range(6)], c, 'trim', flip_to=(0,1,0), bake=False)
    for k in range(6): a, b = V_[k+1], V_[(k+1)%6+1]; m = [(a[i]+b[i])/2 for i in range(3)]; W.box((m[0],m[1]+.008,m[2]), (R*1.0,.02,.07), CR, 'trim', rot=(0,-math.degrees(math.atan2(b[2]-a[2], b[0]-a[0])),0), bake=False)
    W.clear(cx-R*.8, cx+R*.8, cz-R*.8, cz+R*.8)
for x, c in zip(HX, ('#b4e4c4','#ffdca4','#cfc8f6')): hexz(x, HZ, c)
for x, c in ((-5.43,'#ffd0c4'), (-2.375,'#cfe6fa'), (.675,'#f8c8dc'), (3.725,'#d4ecb0')): hexz(x, HZ-R*1.5, c)
W.box((-.35,.03,HZ), (10.6,.03,.86), '#8c9cb4', 'stone', bake=False); [W.box((-5.3+.9*k,.05,HZ), (.45,.012,.05), CR, 'trim') for k in range(12)]; W.clear(-5.7, 5.0, HZ-.5, HZ+.5)
def mast(x, z, h=3.5, c='#e8705c', y=0, rec=True):   # cột sóng ba chân, sơn hai màu
    n = 5; P_ = lambda k, t: (x+.34*(1-t*.80)*math.sin(k*2.094), y+h*t, z+.34*(1-t*.80)*math.cos(k*2.094))
    for i in range(n): W.add([cyl(P_(k,i/n), P_(k,(i+1)/n), .042) for k in range(3)]+[cyl(P_(k,i/n), P_(k+1,(i+1)/n), .018) for k in range(3)], (c, CR)[i%2], 'trim', res=.17, smooth_=80)
    W.add([box((x+.17*math.sin(k*2.094+.5),y+h*.93,z+.17*math.cos(k*2.094+.5)), .05,.22,.035,.015,(0,math.degrees(k*2.094+.5),0)) for k in range(3)], '#e4eef4', res=.35); W.add([cap((x,y+h,z), (x,y+h+.32,z), .018)], '#5c6d86', res=.25); W.ball((x,y+h+.35,z), .05, YE, res=.3); rec and W.block(x, z, .32); W.clear(x-.35, x+.35, z-.35, z+.35)
    W.box((x+.42,y+.2,z+.1), (.26,.4,.22), '#6fb0b4', 'trim'); W.box((x+.42,y+.22,z+.215), (.18,.26,.012), '#a8d8d4', 'trim')
MZ = -2.72
for k, x in enumerate(HX): mast(x, MZ, 2.35, (CO,'#4a94b8','#8a78c8')[k]); W.mark(f'cot{k+1}', x, 2.2, MZ+.34)
W.add(tube([(HX[0]+.42,.07,MZ+.32), (-3.1,.07,MZ+.44), (-2.2,.07,MZ+.40), (HX[1]+.0,.07,MZ+.44), (HX[1]+.42,.07,MZ+.34), (.4,.07,MZ+.44), (1.4,.07,MZ+.40), (HX[2]+.42,.07,MZ+.32)], .055), '#f2843c', res=.2); W.mark('capdat', HX[0]+.42, .12, MZ+.33)
# đồi, nhà trong các ô, chòi trưng bày máy
for x, z, w, wc, rc in ((-5.3,-4.6,1.9,'#fff0d4','#ea8a70'), (-2.3,-4.75,1.8,'#dceef4','#e8a05c'), (.75,-4.75,1.8,'#fbe0d4','#6fa4bc'), (3.7,-4.7,1.9,'#e4f2d8','#ea8a70')): W.house(x, z, w=w, d=1.6, wh=1.5, rh=2.5, axis='x', wall=('clapboard', wc), roof=('tiles', rc), oh=.2); W.window(x-.4, .9, z, .45, .5, glow=True, bars=False); W.door(x+.42, z, .5, 1.05, (BL,TE,'#c86a50',BL)[int(x) % 4])
W.room(4.85, -.5, w=2.5, d=1.5, h=2.1, wall=('clapboard', '#fff0d8'), floor=('deck', '#ffffff'), roof=('tiles', '#4f9cb0'), rtype='gable', rh=2.8, side=.6, posts=CR, beam='#d8745c', ridge='#35748a', oh=.28); ZB = -2.0+.04; W.sign('Máy to, máy nhỏ', (4.85, 2.3, -.1), 1.6, .3, bg='#d8745c', edge='#a04c3c')
W.table(4.8, -.62, 2.0, .26, .22, col='#c8dce8', leg='#4a94a8', id='banTam'); W.table(4.8, -1.15, 2.0, .56, .46, col='#f0d4a4', leg='#4a94a8', id='banMay'); [W.box((4.8-.72+.48*k, .05+.46+.03, -1.17), (.42,.06,.34), ('#f2a08c','#ffd88c','#a8d8c0','#a8c8f0')[k], 'trim') for k in range(4)]
W.box((4.8,1.42,ZB), (1.5,.62,.04), BR, 'trim'); W.box((4.8,1.42,ZB+.015), (1.4,.52,.04), '#eaf6f4', 'trim'); [W.add([box((4.32+.33*k,1.18+(.16-.035*k),ZB+.045), .10-.019*k,.15-.03*k,.008,.012)], ('#4a5a78','#e87a64','#4a94a8','#8a78c8')[k], res=.35) for k in range(4)]; W.add([cap((4.2,1.09,ZB+.045), (5.42,1.09,ZB+.045), .008)], '#8e6656', res=.2); hang(4.85, 1.72, -1.1, CO, .22); W.rug(4.85, -.86, 2.2, .7, '#7cc0b8', '#fff2dc', '#e8967c') if 0 else None; W.picture(3.98, 1.02, ZB, .34, .3, 'star'); W.picture(5.72, 1.02, ZB, .34, .3, 'hill'); W.wallshelf(4.85, .84, ZB, .95, 'mix')
W.sign('Mỗi ô một cột sóng', (-2.38, .72, -.42), 1.45, .28, bg='#3f7f98', edge='#2f6074', post=True) if 0 else W.sign('Đồi Cột Sóng', (-5.35, .8, -.5), 1.2, .3, bg='#3f7f98', edge='#2f6074', post=True)
W.bench(-6.3, -1.3, 1.1, '#4a90b0') if 0 else None; [W.fence(x0, -3.9, x1, -3.9, 'picket') for x0, x1 in ((-6.4,-5.5), (-2.05,-1.5), (1.0,1.55), (3.95,4.7))]; bike(W, -4.45, .02, -3.72, .85, CO); [shr(W, x, -3.75, .26, fl=c, n=6) for x, c in ((-3.2,'#f29eb6'), (.05,'#ffd85a'), (2.9,'#f27a6a'))]; W.tree(-6.3, -4.4, .9); W.tree(7.7, -2.4, 1.05); shr(W, 6.6, -1.2, .36, fl='#ffd85a'); pt(W, 3.42, -.42, .17, .28, '#4a88a6', fl='#f29eb6'); mast(6.8, -11.0, 4.2, '#4a94b8', 1.2, False)
W.zone('all', 0); W.orchard(('round',), n=4, avoid=()); forest_dry(W, .6, ('round',)); skyline(W, z=-44, n=20, hmin=3, hmax=8); W.mountains('soft', amp=.8)
report(); W.finish(bake='nobake' not in sys.argv)
