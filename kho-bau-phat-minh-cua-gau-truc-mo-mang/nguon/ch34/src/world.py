import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
AX, BX, CX = -12.5, 0, 12.5
W = World('/home/user/book/ch34', zones=dict(a=AX, b=BX, c=CX), theme='spring', seed=34, path='dirt', theme_over=dict(leaf=['#3f8a62', '#6cb060', '#a0d060', '#d0ec84'], flowers=dict(butter=2.6, daisy=1.0, pink=.3), bark=['#6a5458', '#94705c', '#b89478'])); track(W)
XANH = '#3c88b0'; VANG = '#f2c04c'; HONG = '#e8806a'; KEM = '#fff6e2'
def buttercups(x0, x1, z0, z1, n, c='#ffd23c'):   # thảm hoa vàng
    r = W.rs; dots(W, [(x, W.h(W.x0+x, z)+r.uniform(.10,.2), z) for x, z in ((r.uniform(x0,x1), r.uniform(z0,z1)) for _ in range(n))], .042, c)
# ── a · trạm y tế xã
W.zone('a')
W.room(.45, -.55, w=4.6, d=2.4, h=2.15, wall=('plaster', '#eef8f0'), floor=('floortile', '#fbf4e4'), roof=('tiles', '#e2876a'), rtype='gable', rh=3.15, side=.55, posts='#fffdf6', beam=XANH, ridge='#b8604c', back_window=[(-.35, 1.45, .8, .72)])
zw = -2.91; W.sign('Trạm Y Tế Xã', (.45, 2.42, -.02), 1.8, .36, bg=XANH, edge='#2c6688')
def heart(x, y, z, s=1.0, c='#5cb88a', c2='#fffdf6'): W.add(extr([(s*(.0092*16*math.sin(t)**3), s*.0092*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0,6.283,25)[:-1]], .02, (x,y,z)), c, res=.5); W.box((x,y+.01*s,z+.014), (.13*s,.04*s,.012), c2); W.box((x,y+.01*s,z+.014), (.04*s,.13*s,.012), c2)
heart(-.75, 2.44, -.0, 1.25); heart(1.65, 2.44, 0, 1.25)
W.box((.45,.5,zw+.01), (4.5,.9,.03), '#a8d8d0', 'trim'); W.box((.45,.96,zw+.02), (4.5,.05,.05), '#fffdf6', 'trim'); W.curtain(.1, 1.45, zw, .8, .72, '#7cc4cc')
W.table(1.85, -2.2, 1.3, .55, .55, id='banYta', col='#f4dcb0', leg='#5a9cb8'); W.vase(2.3, .55, -2.25, '#5fb0c8', '#f2c04c', .9); W.books(1.5, .55, -2.25, 4, .9); W.box((1.9,.6,-2.12), (.3,.1,.2), '#fffdf6'); W.box((1.9,.66,-2.12), (.31,.03,.21), '#5cb88a'); W.chair(1.9, -2.72, 0, '#7cc4cc', .9)
W.shelf(-1.4, -2.72, .7, 1.7, .28, 4, fill='jars', col='#fffaf0')
W.box((-.42,.25,-1.95), (.82,.44,.5), '#5a9cb8'); W.box((-.42,.50,-1.95), (.88,.09,.56), '#f2b0a0'); W.box((-.42,.85,-2.21), (.86,.62,.08), '#f2b0a0'); [W.box((-.42+s*.44,.66,-1.98), (.08,.07,.5), '#5a9cb8') for s in (-1,1)]; W.mark('ghe', -.42, .55, -1.88); W.block(-.42, -1.98, .46, .3)
# bảng đo mắt, thước cao hươu, tranh rửa tay
W.box((.92,1.5,zw+.02), (.46,.72,.03), '#fffdf6'); [W.add([box((x+a*r,y+b*r,zw+.04), hx*r,hy*r,.006,.001) for x, y, r, m in [(.92+(k-(n-1)/2)*g, 1.76-.14*j, r, (j+k)%3) for j, (n, r, g) in enumerate(((1,.055,0),(2,.042,.15),(3,.03,.12),(4,.02,.09))) for k in range(n)] for a, b, hx, hy in [((-.8*(1-2*(m==1)),0,.2,1),(0,.8,1,.2),(0,0,1,.2),(0,-.8,1,.2)), ((0,.8*(1-2*(m==1)),1,.2),(.8,0,.2,1),(0,0,.2,1),(-.8,0,.2,1))][m==2]], '#4c5a78', bake=False)]
W.box((2.45,1.12,zw+.02), (.3,1.75,.02), '#fff2c8'); W.add([cap((2.45,.3,zw+.04), (2.45,1.55,zw+.04), .055), ell((2.45,1.66,zw+.05), .085,.065,.02), cap((2.42,1.7,zw+.05), (2.41,1.82,zw+.05), .012), cap((2.48,1.7,zw+.05), (2.49,1.82,zw+.05), .012)], '#f2b84c', res=.35); W.add([ell((2.45+.025*(-1)**k,.42+.17*k,zw+.09), .022,.03,.01) for k in range(7)], '#b8744c', res=.3); [W.box((2.34,.4+.2*k,zw+.035), (.07,.012,.01), '#4c5a78') for k in range(7)]
W.picture(1.6, 1.5, zw, .5, .4, 'fruit'); lampL(W, -.55, 1.72, -1.5, HONG, .32); lampL(W, 1.5, 1.72, -1.5, HONG, .32); rug2(W, .4, -1.05, 2.5, .5, '#7cc4cc', '#fff6e2', '#f2b84c')
W.table(2.25, -1.05, .5, .4, .42, col='#f4dcb0', leg='#5a9cb8'); W.add(ell((2.25,.52,-1.05), .1,.08,.08), VANG, res=.35); W.add([ell((2.33,.6,-1.03), .055,.05,.05)], VANG, res=.35); W.add(ell((2.39,.59,-1.02), .03,.015,.025), '#f08a4c', res=.3)
# gốc cây to bên trái, xích đu, cây rơm, nhà ngói
W.tree(-2.95, -1.25, 1.25); W.bench(-4.35, -1.35, 1.2, '#f2b84c'); basket(W, -3.7, -.75, .17, .2, fill=('#f2a04c','#e8604c'))
def rom(x, z, s=1.0): W.add(lathe(curve([(.62,0),(.78,.35),(.72,.85),(.42,1.45),(.08,1.9),(0,1.92)],3), (0,0,0)), lambda P, n: mix('#c89a4c', '#f8dc88', ss(nz3(P*np.array([9,1.4,9]),1)+n[:,1]*.5, -.6, .8)), 'wood', at=(x,0,z), scale=s, res=.55); W.cyl((x,1.8*s,z), .035*s, .55*s, '#a87850', res=.3); W.block(x, z, .7*s)
rom(-5.75, -2.6, 1.1)
W.house(-3.6, -5.2, w=3.6, d=2.8, wh=1.9, rh=3.2, axis='x', wall=('plaster', '#fff0cc'), roof=('tiles', '#d8785c')); W.window(-4.5, 1.1, -5.2, .7, .8, shutters=XANH); W.door(-3.4, -5.2, .8, 1.5, XANH); W.window(-2.5, 1.1, -5.2, .6, .8, shutters=XANH)
def swing(x, z):
    W.add([cap((x+s*.85,0,z+q), (x+s*.72,1.75,z), .04) for s in (-1,1) for q in (-.38,.38)], '#e8806a', res=.32); W.add(cap((x-.8,1.75,z), (x+.8,1.75,z), .045), XANH, res=.35)
    for k, u in enumerate((-.36,.36)): W.add([cap((x+u+q*.14,1.73,z), (x+u+q*.14,.42,z+.05*(k*2-1)), .012) for q in (-1,1)], '#e8d0a0', res=.2); W.box((x+u,.41,z+.05*(k*2-1)), (.36,.045,.18), VANG)
    W.block(x, z, .9, .3); W.clear(x-1, x+1, z-.45, z+.45)
swing(4.35, -1.85); bikeW(W, 3.55, 0, -.85, .72, '#5a9cc0', 12); W.block(3.55, -.85, .5, .15)
W.tree(5.6, -3.0, 1.15); W.tree(-7.0, -3.4, 1.1, 'banana'); W.tree(3.1, -3.8, 1.0, 'banana'); W.tree(-6.6, -1.2, .8, 'banana'); shr(W, 5.75, -1.3, .4, '#ffd23c'); shr(W, -5.0, -.95, .34, '#ffd23c'); pt(W, -2.12, -.42, .19, .3, '#3f86a4', fl='#f2a04c'); pt(W, 2.98, -.42, .19, .3, '#3f86a4', fl='#f2c04c'); W.fence(-8.0, -2.3, -6.2, -2.3, 'bamboo')
buttercups(-6.4, -3.2, -2.4, -.6, 36); buttercups(3.2, 6.2, -1.5, -.5, 30)
# ── b · trang trại Berkeley, nhà nhỏ mái rạ của bác Jenner
W.zone('b')
W.room(1.75, -.6, w=3.7, d=2.2, h=2.0, wall=('stonewall', '#fff2dc'), floor=('planks', '#ffffff'), roof=('thatch', '#fff2d0'), rtype='gable', rh=3.2, side=.6, posts='#a87c5c', beam='#a87c5c', ridge='#d8b070', oh=.5)
zw = -2.76; W.box((1.75,1.0,zw+.012), (3.6,1.96,.03), '#fdf0d6', 'architecture', 'plaster'); [W.box((1.75+s*1.835,1.0,-2.12), (.03,1.96,1.26), '#fdf0d6', 'architecture', 'plaster') for s in (-1,1)]; W.sign('Nhà nhỏ của bác sĩ', (1.75, 2.28, .02), 1.75, .32, bg='#4a88a0', edge='#35687c')
[W.add([cap((x,.02,-.62), (x+.03,2.0,-.62), .085,.07), cap((x+.02,1.5,-.6), (x+s*.42,1.98,-.6), .05,.04)], wood('#a87c5c','#7a564c',axis=1), 'wood', res=.4) for x, s in ((-.08,1), (3.58,-1))]
W.table(1.72, -1.38, 1.85, .62, .52, id='banLinh', col='#e8c48c', leg='#4a88a0'); W.box((1.72,.58,-1.47), (1.5,.12,.26), '#e4dccc', 'stone'); [W.box((1.06+.22*k,.665,-1.57), (.12,.06,.05), '#e4dccc', 'stone') for k in range(7)]; W.shelf(.42, -2.6, .7, 1.6, .28, 4, fill='books', col='#c89468'); W.shelf(3.1, -2.6, .75, 1.6, .28, 4, fill='jars', col='#c89468'); W.window(1.75, 1.42, zw, .8, .75); W.curtain(1.75, 1.42, zw+.02, .8, .75, '#e8a08c')
W.picture(1.02, 1.5, zw+.02, .34, .42, 'flower'); W.picture(2.45, 1.5, zw+.02, .38, .34, 'hill'); rug2(W, 1.75, -.92, 2.2, .4, '#d07a64', '#fff2dc', '#4a90a8'); lampL(W, 1.0, 1.55, -1.7, '#4a90a8', .34); lampL(W, 2.5, 1.55, -1.7, '#4a90a8', .34); W.chair(3.02, -1.75, -40, '#4a90a8', .9)
# lâu đài thấp (tháp đá), nhà thờ làng, chuồng bò
def tower(x, z, s=1.0): W.box((x,1.9*s,z), (1.7*s,3.8*s,1.7*s), '#f4e6d0', 'architecture', 'stonewall'); W.box((x,3.82*s,z), (1.9*s,.16*s,1.9*s), '#e8dcc8', 'stone'); [W.box((x+(k-1.5)*.52*s,4.05*s,z+.86*s), (.3*s,.32*s,.18*s), '#f0e2cc', 'stone') for k in range(4)]; [W.box((x+q*.86*s,4.05*s,z+(k-1)*.6*s), (.18*s,.32*s,.3*s), '#f0e2cc', 'stone') for q in (-1,1) for k in range(3)]; W.box((x,2.7*s,z+.86*s), (.45*s,.8*s,.05), '#4a7c9c', 'trim'); W.box((x,1.2*s,z+.86*s), (.4*s,.7*s,.05), '#4a7c9c', 'trim')
tower(-1.6, -8.6, 1.05); W.house(.7, -8.8, w=3.2, d=2.6, wh=1.9, rh=3.5, axis='x', wall=('stonewall', '#f4e6d0'), roof=('slate', '#8aa8bc')); [W.window(.0+.8*k, 1.1, -8.8, .4, .9) for k in range(3)]
W.house(-4.7, -3.5, w=3.4, d=2.6, wh=1.7, rh=3.3, axis='z', wall=('clapboard', '#e0a07c'), roof=('thatch', '#fff0cc'), corner='#fff4e0'); W.box((-4.7,.75,-3.47), (1.5,1.5,.05), '#6a4c54', 'trim'); [W.box((-4.7+s*.95,.75,-3.42), (.75,1.5,.05), '#4a90a0', 'trim') for s in (-1,1)]; [W.box((-4.7+s*.95,yy,-3.385), (.75,.09,.03), '#fff4e0', 'trim') for s in (-1,1) for yy in (.2,.75,1.3)]; W.box((-4.7,2.25,-3.47), (.5,.5,.05), '#fff4e0', 'trim'); W.box((-4.7,2.25,-3.44), (.38,.38,.04), '#4a90a0', 'trim')
def hay(x, z, s=1.0, yaw=0): W.add([cyl((-.3,.28,0), (.3,.28,0), .28)], lambda P, n: mix('#d0a450', '#fbe08c', ss(nz3(P*np.array([3,14,14]),1), -.5, .7)), 'wood', at=(x,0,z), yaw=yaw, scale=s, res=.5); W.block(x, z, .3*s)
hay(-3.35, -2.35, 1.0, 20); hay(-3.95, -2.05, .9, -10)
for x, z in ((-1.05,-2.1), (-.72,-1.95)): W.add(lathe([(.13,0),(.14,.03),(.14,.28),(.08,.36),(.08,.41),(.10,.43),(0,.44)], (x,0,z)), lambda P, n: mix('#8ea8bc', '#f4fafc', ss(n[:,0]*.7+n[:,1]*.5+.2, -.5, .8)), 'trim', res=.42); W.block(x, z, .15)
W.fence(-6.7, -1.7, -5.0, -1.7, 'rail', '#e4c494'); W.fence(-3.0, -3.3, -.4, -3.3, 'stone'); W.fence(4.0, -2.9, 6.8, -2.9, 'stone'); cow(W, -6.0, -5.6, 25, 1.1, '#a8684c', True)
hen(W, -4.2, -.95, 20, '#fff6ea', 1.0); hen(W, -4.85, -1.15, 200, '#e0a070', .95); hen(W, 4.35, -1.2, 160, '#fff6ea', 1.0); W.tree(4.75, -2.05, 1.1); W.tree(-6.9, -3.4, 1.05); W.tree(-2.7, -6.2, 1.2); W.tree(6.4, -5.8, 1.1); W.add([lathe([(.42,0),(.46,.46),(.38,.46),(.36,.1),(0,.1)], (5.75,0,-1.45))], '#e8dcc8', 'stone', res=.5); W.cyl((5.75,.38,-1.45), .36, .02, '#8cd0e8', res=.5); W.add([cap((5.75+s*.42,.4,-1.45), (5.75+s*.42,1.25,-1.45), .035) for s in (-1,1)] + [cap((5.3,1.2,-1.45), (6.2,1.2,-1.45), .03)], '#a87c5c', res=.3); W.add(extr([(-.6,0),(.6,0),(0,.34)], .7, (5.75,1.25,-1.45)), '#4a90a0', 'trim', res=.5); W.block(5.75, -1.45, .46)
shr(W, 4.1, -.95, .34, '#ffd23c'); shr(W, -5.6, -2.6, .4, '#fff4dc'); pt(W, -.42, -.52, .18, .28, '#3f86a4', fl='#f2c04c'); pt(W, 3.95, -.5, .18, .28, '#3f86a4', fl='#f28a7c'); brl(W, 4.05, -1.65, .22, .46, '#a8744c'); basket(W, -.42, -1.15, .16, .18, fill='#fff4dc')
buttercups(-6.6, -.6, -3.0, -.5, 90); buttercups(4.0, 6.6, -2.7, -.5, 40); buttercups(-7, 7, -7, -3.8, 60)
# ── c · quảng trường bản đồ thế giới
W.zone('c')
W.paving(-3.4, 3.4, -3.1, -.25, 'paving', '#fff4e0'); W.box((0,.10,-1.85), (3.5,.2,1.1), '#e8c48c', 'wood'); W.box((0,.21,-1.85), (3.6,.03,1.2), '#fff0d0', 'wood', 'deck'); W.block(0, -1.85, 1.75, .55); W.mark('banDo', 0, .325, -1.8)
W.box((0,.27,-1.8), (2.5,.1,.3), '#4a90a8'); [W.box((-1.4+.56*k,.1,-1.285), (.42,.12,.02), ('#e8806a','#f2c04c','#5cb0a0')[k%3]) for k in range(6)]
[W.cyl((s*1.85,0,-1.95), .05, 2.35, '#fffaf0', res=.35) for s in (-1,1)]; [W.ball((s*1.85,2.4,-1.95), .09, VANG, res=.35) for s in (-1,1)]; W.box((0,2.2,-1.95), (3.6,.07,.07), '#4a90a8', 'trim'); W.sign('Ngày vui 1980', (0, 2.4, -1.88), 1.6, .34, bg='#d8705c', edge='#a04c40')
W.bunting((-1.85, 2.3, -1.9), (-4.9, 2.5, -.9), 11, .32); W.bunting((1.85, 2.3, -1.9), (4.9, 2.5, -.9), 11, .32); [W.cyl((s*4.9,0,-.9), .04, 2.55, '#fffaf0', res=.3) for s in (-1,1)]
def balloons(x, z, y=1.3, cols=('#f28a7c','#f2c04c','#5fb0c8')):
    for k, (dx, dy, c) in enumerate(((-.13,0,cols[0]), (.12,.06,cols[1]), (0,.24,cols[2]))): W.add(ell((x+dx,y+dy,z+.03*k), .115,.14,.11), c, res=.34); W.add(cap((x+dx,y+dy-.13,z+.03*k), (x,.5,z), .005), '#fffaf0', res=.15)
    W.box((x,.24,z), (.3,.48,.3), '#5cb0a0'); W.block(x, z, .2)
balloons(-2.35, -1.35); balloons(2.35, -1.35, cols=('#5fb0c8','#f2a04c','#f28ab0'))
# nhà ở nhiều nơi trên thế giới
def roundhut(x, z, s=1.0):   # nhà tròn mái lá
    W.add(lathe([(1.05,0),(1.08,1.25),(0,1.25)], (x,0,z), n=20), lambda P, n: np.where((np.abs(P[:,1]-.95+.06*np.sin(np.arctan2(P[:,2]-z,P[:,0]-x)*16)) < .05)[:,None], hexrgb('#c8604c'), np.where((P[:,1] < .22)[:,None], hexrgb('#4a90a8'), hexrgb('#f4d8a4'))), 'architecture', res=.75, scale=1); W.add(lathe([(1.45,0),(.8,.62),(.06,1.35),(0,1.36)], (x,1.12,z), n=20), lambda P, n: mix('#b88a50', '#f4d68c', ss(nz3(P*np.array([8,2,8]),1)+n[:,1]*.4, -.6, .8)), 'roof', res=.75); W.box((x,.52,z+1.03), (.5,1.04,.08), '#6a4c54', 'trim'); W.box((x,.52,z+1.05), (.4,.98,.06), '#4a90a8', 'trim'); W.block(x, z, 1.1)
roundhut(-4.1, -3.0)
W.house(4.3, -3.4, w=2.7, d=2.4, wh=1.9, rh=3.1, axis='x', wall=('plaster', '#fff4e0'), roof=('curvedtile', '#6a98b0'), curve_=.7, ridge='#4a7890', corner='#b85c4c', trimcol='#b85c4c'); W.door(3.9, -3.4, .7, 1.35, '#c8604c'); W.window(4.9, 1.15, -3.4, .6, .65, glow=True, frame='#b85c4c'); W.lantern(3.3, 1.6, -3.1, .13, '#e8604c'); W.lantern(5.35, 1.6, -3.1, .13, '#e8604c')
fach(W, -1.6, -6.0, w=2.6, d=2.4, wh=2.2, rh=3.8, wall='#fff2d8', beam='#5a7c94', roof=('tiles','#dc7a62'), bays=4, fl=False)
W.box((1.9,1.1,-6.4), (2.4,2.2,2.2), '#fffaf0', 'architecture', 'plaster'); W.add(ell((1.9,2.2,-6.4), .95,.85,.95), '#5aa0bc', 'roof', res=.8); W.ball((1.9,3.12,-6.4), .09, VANG, res=.35); arch(W, 1.9, -5.28, .7, (.05,1.3), '#4a90a8'); [W.box((1.9+s*.8,1.5,-5.28), (.35,.55,.05), '#4a90a8', 'trim') for s in (-1,1)]
W.house(-6.6, -4.6, w=2.6, d=2.4, wh=1.8, rh=2.6, axis='x', wall=('plaster', '#f0b48c'), roof=('tiles', '#c86a54')); W.window(-6.6, 1.05, -4.6, .6, .7, shutters='#4a90a0', flowers=True)
# xe đạp chở thùng mát, xe đẩy, trống
bikeW(W, 3.6, 0, -.85, .8, '#e8806a', -8); W.box((3.18,.62,-.84), (.3,.24,.26), '#4aa0c0', 'trim'); W.box((3.18,.75,-.84), (.32,.04,.28), '#fffaf0', 'trim'); W.block(3.55, -.85, .6, .16)
W.box((-3.45,.4,-1.0), (.95,.07,.5), '#c89468'); [W.box((-3.68+.44*k,.57,-1.0), (.36,.28,.32), ('#4aa0c0','#5cb88a')[k]) for k in range(2)]; [W.box((-3.68+.44*k,.72,-1.0), (.38,.04,.34), '#fffaf0') for k in range(2)]; W.box((-3.46,.88,-1.0), (.36,.26,.3), '#f2b84c'); [W.add([ring((-3.45+s*.28,.2,-.74), .17,.024,axis='z',n=12), cyl((-3.45+s*.28,.2,-.77), (-3.45+s*.28,.2,-.71), .04)], '#6a4c54', res=.24) for s in (-1,1)]; W.add([cap((-3.9,.42,-.8), (-4.25,.62,-.8), .02), cap((-3.9,.42,-1.2), (-4.25,.62,-1.2), .02), cap((-4.25,.62,-1.22), (-4.25,.62,-.78), .02)], '#8a5c4c', res=.3); W.block(-3.5, -1.0, .55, .3)
for x, c in ((2.75,'#e8604c'), (3.02,'#f2b84c')): W.add(lathe(curve([(.12,0),(.17,.2),(.13,.4)],3), (x,0,-1.95)), c, res=.42); W.cyl((x,.39,-1.95), .135, .03, '#fff6e2', res=.4); W.block(x, -1.95, .15)
W.lamp(-2.75, -.6, 1.95, '#3f7c98'); W.bench(-5.6, -1.4, 1.2, '#4a90b0'); W.bench(5.55, -1.6, 1.2, '#4a90b0'); W.tree(6.7, -2.4, 1.05); W.tree(3.0, -8.2, 1.2); W.tree(6.2, -5.4, 1.1, 'palm'); pt(W, -5.0, -.55, .19, .3, '#3f86a4', fl='#f2c04c'); pt(W, 4.85, -1.5, .19, .3, '#3f86a4', fl='#f28ab0'); shr(W, 6.6, -1.2, .4, '#ffd23c'); shr(W, -7.0, -2.0, .4, '#f28ab0')
buttercups(3.8, 6.8, -2.6, -.6, 30); buttercups(-7, -4.4, -2.4, -.6, 30)
W.zone('all', 0); W.orchard(('round',), n=5); W.forest(density=.7, kinds=('round','round','round','pine')); W.mountains('soft')
slim(W, .85); report(); W.finish(bake='nobake' not in sys.argv)
