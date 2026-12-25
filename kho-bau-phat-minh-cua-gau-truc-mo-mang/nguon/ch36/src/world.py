import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
AX, BX, CX = -13, 0, 13
W = World('/home/user/book/ch36', zones=dict(a=AX, b=BX, c=CX), theme='lavender', seed=36, path='paving', theme_over=dict(leaf=['#3f8a6c', '#66ac6c', '#98cc6c', '#cce488'], ground=['#8cc058', '#aad86c', '#78b04c'], grass=['#d0ec7c', '#a0d460', '#70b454', '#4a944c'], flowers=dict(lavender=1.2, daisy=1.2, butter=1.1, pink=.9))); track(W)
TEAL, BLUE, CORAL = '#458a88', '#3c80a6', '#e8705c'
def poplar(x, z, s=1.0): cyp(W, x, z, s, ('#4c9a68', '#b8dc78'))
def cone(x, z, s=1.0):   # cọc tiêu cam trắng
    y = W._floor(x, z); W.box((x,y+.012*s,z), (.2*s,.024*s,.2*s), '#e8604c'); W.add(lathe([(.08*s,0), (.02*s,.27*s), (0,.28*s)], (x,y+.02*s,z)), lambda P, n: np.where((np.abs(P[:,1]-y-.13*s) < .035*s)[:,None], hexrgb('#fffaf0'), hexrgb('#f0784c')), res=.42); W.block(x, z, .09)
def helmet(x, y, z, c, s=1.0): W.add([ell((x,y+.035*s,z), .10*s,.075*s,.12*s)], c, res=.42); W.add([ell((x,y+.028*s,z+.02*s), .104*s,.016*s,.122*s)], '#fff6e4', res=.42); W.add([cap((x+q*.04*s,y+.09*s,z+.05*s), (x+q*.045*s,y+.085*s,z-.06*s), .010*s) for q in (-1,0,1)], '#fff6e4', res=.25)
def wheelW(x, y, z, r, tire='#5a5470', sp='#c8d4de', w=.02, n=9): W.add(hoop((x,y,z), r, w), tire); W.add(spokes((x,y,z), r, n, .006), sp); W.add(ball((x,y,z), .028), '#f0c45c', res=.3)
def tentroof(x, z, r, y0, y1, c0, c1, n=12):   # mái nón sọc của vòng ngựa gỗ
    for k in range(n):
        a, b = 2*math.pi*k/n, 2*math.pi*(k+1)/n; q = [(x,y1,z), (x+math.cos(a)*r,y0,z+math.sin(a)*r), (x+math.cos(b)*r,y0,z+math.sin(b)*r)]; W.mesh(q, [(0,1,2)], c0 if k % 2 else c1, 'roofo', flip_to=(math.cos((a+b)/2), .6, math.sin((a+b)/2)), bake=False)
        W.mesh([q[1], q[2], (q[2][0],y0-.26,q[2][2]), (q[1][0],y0-.26,q[1][2])], [(0,1,2,3)], c1 if k % 2 else c0, 'trim', flip_to=(math.cos((a+b)/2), 0, math.sin((a+b)/2)), bake=False)
def horse(x, z, s=1.0, yaw=0, c='#b8785a', mane='#6a4a50', y=None, sad=None, tr=850):   # ngựa đất nặn, nhìn về +x
    y = W._floor(x, z) if y is None else y; P_ = [([ell((0,.62,0), .36,.19,.17), ell((-.26,.64,0), .16,.19,.165), cap((.26,.70,0), (.46,1.02,0), .13,.085), ell((.56,1.05,0), .15,.075,.072,(0,0,-28)), ell((.66,.985,0), .065,.055,.058)]+[cap((a,.55,b*.09), (a+.01,.05,b*.09), .06,.043) for a in (-.27,.24) for b in (-1,1)]+[cap((.44,1.12,q*.035), (.43,1.2,q*.045), .024,.008) for q in (-1,1)], c), ([cap((.20,.86,0), (.42,1.14,0), .05,.035), cap((.44,1.16,0), (.54,1.12,0), .03,.02), cap((-.40,.74,0), (-.50,.36,0), .05,.03)], mane), ([ell((a+.01,.035,b*.09), .055,.035,.05) for a in (-.27,.24) for b in (-1,1)], '#5a4654'), ([ball((.575,1.085,q*.066), .015) for q in (-1,1)], '#33242e')]
    if sad: P_.append(([ell((-.02,.72,0), .15,.11,.182)], sad))
    W.clay(P_, (x,y,z), yaw, s, voxel=.024, tris=tr); W.block(x, z, .42*s, .16*s, yaw)
# ── a · công viên tập xe
W.zone('a')
W.room(2.0, -.75, w=3.1, d=1.9, h=2.05, wall=('clapboard', '#fff0d0'), floor=('deck', '#fff4e0'), roof=('tiles', '#4f9ab0'), rtype='gable', rh=3.0, side=.55, posts='#fffaf0', beam=CORAL, ridge='#35748a', back_window=[(.0, 1.42, .75, .7)]); zw = -2.61
W.sign('Trạm Xe Nhỏ', (2.0, 2.22, -.3), 1.6, .34, bg=CORAL, edge='#a84a3c'); W.curtain(2.0, 1.42, zw, .75, .7, '#f2b84c'); W.table(2.0, -1.75, 1.7, .56, .5, id='banTram', col='#e8c898', leg='#4a90a8'); rug2(W, 2.0, -1.18, 2.3, .5, '#5a9cb4', '#fff2dc', '#e8806a')
W.box((1.05,1.62,zw+.11), (.72,.03,.22), '#c49464'); W.box((1.05,1.22,zw+.11), (.72,.03,.22), '#c49464'); [helmet(.84+.21*k, 1.24+.4*j, zw+.13, ('#e8604c','#4a9cc0','#f2c04c','#7cc08c','#b08ad8','#f29eb6')[k+3*j], .88) for j in range(2) for k in range(3)]
wheelW(2.98, 1.55, zw+.04, .23, '#4c5a78'); wheelW(3.2, 1.05, zw+.05, .16, CORAL, w=.024); W.shelf(2.95, -2.42, .62, .8, .26, 2, fill='boxes', col='#e8c898'); W.hanglamp(1.35, 1.72, -1.6, CORAL, .32); W.hanglamp(2.65, 1.72, -1.6, CORAL, .32)
[W.add([cyl((1.32+.13*k,.5,-1.86), (1.32+.13*k,.63,-1.86), .036)], c, res=.4) for k, c in enumerate(('#7ab8d8','#f2a04c','#8cc8a4'))]; [W.add([cyl((1.32+.13*k,.63,-1.86), (1.32+.13*k,.665,-1.86), .02)], '#fffaf0', res=.35) for k in range(3)]; vz(W, 2.68, .5, -1.86, '#5a9cb4', '#f27a90', .9); W.books(2.3, .5, -1.86, 3, .8, True)
W.box((.55,.32,-1.05), (.42,.54,.3), '#5a94b0'); W.box((.55,.62,-1.05), (.46,.06,.34), '#fff6e4'); W.block(.55, -1.05, .24, .18)   # tủ đồ nghề
W.bunting((-3.9, 2.35, -1.6), (.4, 2.25, -.8), 13, .32); W.cyl((-3.9,0,-1.6), .045, 2.4, '#fffaf0', prof='trim', res=.35); W.block(-3.9, -1.6, .08)
# sân tập: vòng đường nhỏ có vạch, cọc tiêu, cầu gỗ
W.paving(-3.3, .15, -1.75, -.3, 'paving', '#e4ecf0', .013); [W.box((-3.0+.62*k,.018,-1.02), (.32,.008,.055), '#fffaf0') for k in range(5)]; [W.box((q,.018,-1.02), (.05,.008,1.38), '#f2c45c') for q in (-3.24,.1)]
for x, z in ((-2.75,-1.45), (-1.95,-1.45), (-1.15,-1.45), (-.35,-1.45)): cone(x, z)
n = 7; X = np.linspace(-6.0, -4.4, n); Y = [.03+.26*math.sin(math.pi*k/(n-1)) for k in range(n)]
for k in range(n-1): m = (X[k]+X[k+1])/2; a = math.degrees(math.atan2(Y[k+1]-Y[k], X[k+1]-X[k])); W.box((m,(Y[k]+Y[k+1])/2,-.95), ((X[k+1]-X[k])*1.06,.05,.62), ('#f2c45c','#7cc0d0')[k%2], rot=(0,0,a))
[W.box((x,.12,-.95), (.07,.2,.56), '#c49464') for x in (-5.6,-5.2,-4.8)]; W.block(-5.2, -.95, .8, .34); W.clear(-6.1, -4.3, -1.35, -.55)
# khu chơi: cầu trượt, xích đu, vòng ngựa gỗ
W.add([cap((-3.1+q*.62,0,-2.9+e*.42), (-3.1+q*.62,1.95,-2.9), .05) for q in (-1,1) for e in (-1,1)]+[cap((-3.85,1.95,-2.9), (-2.35,1.95,-2.9), .055)], '#4a94b0', res=.35)
for q in (-.28, .28): W.add([cap((-3.1+q-.13,1.93,-2.9), (-3.1+q-.13,.55,-2.86), .010), cap((-3.1+q+.13,1.93,-2.9), (-3.1+q+.13,.55,-2.86), .010)], '#8a9cb0', res=.2); W.box((-3.1+q,.53,-2.86), (.34,.04,.18), CORAL)
W.block(-3.1, -2.9, .8, .45); W.clear(-3.9, -2.3, -3.4, -2.4)
W.add([cap((-5.3+q*.24,0,-2.5+e*.24), (-5.3+q*.24,1.35,-2.5+e*.24), .045) for q in (-1,1) for e in (-1,1)], '#f2b84c', res=.35); W.box((-5.3,1.02,-2.5), (.62,.06,.62), '#fff2dc'); W.add(extr([(-.42,0),(.42,0),(0,.42)], .7, (-5.3,1.38,-2.5)), CORAL, 'roofo'); sl = [(-5.0,1.05), (-4.72,.92), (-4.3,.5), (-3.98,.2), (-3.75,.14)]
[W.box(((a[0]+b[0])/2,(a[1]+b[1])/2,-2.5), (math.dist(a,b)*1.06,.04,.42), '#5ab0c8', rot=(0,0,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])))) for a, b in zip(sl[:-1], sl[1:])]; [W.add([cap((a[0],a[1]+.09,-2.5+e*.22), (b[0],b[1]+.09,-2.5+e*.22), .03) for a, b in zip(sl[:-1], sl[1:])], '#3f8aa8', res=.3) for e in (-1,1)]; W.block(-4.7, -2.5, .95, .32); W.clear(-5.7, -3.7, -2.95, -2.1)
cx, cz = -.55, -5.6; W.cyl((cx,0,cz), 1.55, .16, '#f2dcae', prof='stone', res=.7); W.cyl((cx,.16,cz), .16, 2.2, '#fff0d4', res=.5); tentroof(cx, cz, 1.7, 2.3, 3.25, '#e8705c', '#fff6e4'); W.ball((cx,3.3,cz), .1, '#f2c45c', res=.35)
for k, c in enumerate(('#fff4e4','#c88a68','#8a9cb8','#f2d0a0','#fff4e4')): a = .35+k*.62; hx, hz = cx+1.12*math.cos(a), cz+1.12*math.sin(a); W.cyl((hx,.16,hz), .025, 2.1, '#f2c45c', res=.3); horse(hx, hz, .62, (0,12,24,30,60)[k]*0-math.degrees(a)+90, c, ('#e8705c','#5a4a58','#fff4e4','#8a6050','#4a90b0')[k], y=.3+.1*(k%2), sad=('#4a90b0','#f2c45c','#e8705c','#4a90b0','#f2c45c')[k], tr=330)
W.clear(cx-1.7, cx+1.7, cz-1.7, cz+1.7)
# giá để xe, đèn, ghế, nhà bên, rặng cây dài
W.add([cap((4.35,.0,-1.45), (4.35,.42,-1.45), .022), cap((5.75,0,-1.45), (5.75,.42,-1.45), .022), cap((4.35,.42,-1.45), (5.75,.42,-1.45), .022)], '#8a9cb0', res=.3); bike(W, 4.65, 0, -1.25, .85, '#f2a84c', 24); bike(W, 5.4, 0, -1.3, .85, '#4a9cb4', 24); W.block(5.05, -1.35, .75, .25); W.clear(4.2, 5.9, -1.6, -1.0)
W.house(6.0, -3.8, w=2.8, d=2.7, wh=2.2, rh=3.8, wall=('clapboard', '#dcecf0'), roof=('tiles', '#e88a74')); W.window(5.45, 1.2, -3.8, .6, .75, shutters=TEAL, flowers=True); W.door(6.55, -3.8, .75, 1.6, BLUE)
W.lamp(-.02, -2.0, 1.95, '#3f7c98'); W.lamp(3.95, -.75, 1.95, '#3f7c98'); W.bench(-1.6, -2.35, 1.2, '#4a90b0'); W.fence(-7.4, -3.6, .2, -3.6, 'hedge'); pt(W, .3, -.5, .17, .28, '#3f86a4', fl='#f27a90'); pt(W, 3.65, -.62, .17, .28, '#3f86a4', fl='#ffd85a'); W.sign('Đường tập xe', (-4.25, .78, -.42), 1.1, .3, bg='#458a88', edge='#2f6a70', post=True)
shr(W, -6.6, -2.1, .42, fl='#f29eb6'); shr(W, 4.55, -2.6, .42, fl='#fff0f4'); [poplar(x, -8.6-.4*(k%2), 1.12+.1*(k%3)) for k, x in enumerate(np.arange(-8.6, 8.0, 1.75))]
# ── b · Mannheim năm 1817
W.zone('b')
def timber(x, z, w, wh, col='#8a5e50'):   # khung gỗ kiểu nhà Đức
    for k in range(5): W.box((x-w/2+w*k/4,wh/2+.12,z+.035), (.1,wh-.15,.05), col, 'trim')
    for yy in (.95, wh*.62, wh-.04): W.box((x,yy,z+.04), (w,.09,.05), col, 'trim')
    for s in (-1, 1): W.box((x+s*w*.375,.6,z+.03), (.07,.92,.04), col, 'trim', rot=(0,0,s*38))
W.house(-4.3, -2.3, w=3.3, d=2.8, wh=2.35, rh=4.1, wall=('plaster', '#fff2d8'), roof=('tiles', '#d8745c'), corner='#8a5e50', trimcol='#8a5e50', chimney=(-.8,-.4)); timber(-4.3, -2.3, 3.3, 2.35); W.box((-4.3,3.0,-2.265), (2.3,.09,.05), '#8a5e50', 'trim'); W.box((-4.3,3.2,-2.265), (.1,1.5,.05), '#8a5e50', 'trim')
W.window(-5.25, 1.42, -2.28, .55, .62, shutters=TEAL, flowers=True, frame='#fff6e4'); W.door(-3.5, -2.28, .85, 1.6, BLUE, arch=True); W.sign('Trạm xe ngựa', (-4.3, 2.42, -2.18), 1.5, .3, bg='#458a88', edge='#2f6a70'); W.window(-4.75, 2.95, -2.26, .4, .5, frame='#fff6e4'); W.window(-3.85, 2.95, -2.26, .4, .5, frame='#fff6e4')
# xưởng gỗ của ông Drais
W.room(-.05, -.9, w=3.3, d=1.75, h=2.0, wall=('clapboard', '#f8e6c0'), floor=('deck', '#fff0d8'), roof=('shingle', '#7c9cac'), rtype='shed', side=.6, posts='#a8785c', beam='#4a8494', back_window=[(-.95, 1.35, .7, .65)]); zw = -2.61
W.sign('Xưởng gỗ ông Drais', (-.05, 2.2, -.5), 1.95, .32, bg='#a8785c', edge='#7a5444'); W.table(.15, -1.95, 1.7, .56, .52, col='#e0b888', leg='#4a8494', id='banDrais'); W.curtain(-1.0, 1.35, zw, .7, .65, '#8cc0c4')
def rimW(x, y, z, r): W.add(hoop((x,y,z), r, .024), '#c08a5c'); W.add(spokes((x,y,z), r, 8, .013), '#e0b888'); W.add(cyl((x,y,z-.02), (x,y,z+.035), .045), '#8a5e50', res=.4)
rimW(1.15, 1.55, zw+.05, .24); rimW(.62, 1.5, zw+.05, .18); rimW(1.36, .32, -2.35, .25)
W.box((-.12,1.42,zw+.02), (.72,.62,.03), '#a8785c'); W.box((-.12,1.42,zw+.035), (.64,.54,.03), '#fff6e4'); [W.add(hoop((-.12+q*.17,1.34,zw+.056), .085,.009, n=12, m=4), '#5a7ca0') for q in (-1,1)]; W.add([cap((-.29,1.34,zw+.056), (-.17,1.44,zw+.056), .008), cap((-.17,1.44,zw+.056), (.0,1.44,zw+.056), .008), cap((.0,1.44,zw+.056), (.05,1.34,zw+.056), .008), cap((0,1.44,zw+.056), (.02,1.54,zw+.056), .008)], '#c8644c', res=.25)   # bản vẽ xe
[W.box((-1.45+.09*k,.62+.05*(k%2),-2.5), (.07,1.15+.1*(k%2),.05), ('#e8c898','#c89468','#d8ac7c')[k%3], rot=(-6,0,0)) for k in range(4)]; W.wallshelf(-.12, 1.85, zw, .8, 'jars', '#a8785c') if 0 else None; W.add([cyl((-.45,.52,-2.0), (-.45,.64,-2.0), .045)], '#4a90a8', res=.4); W.add([cap((-.47+.02*k,.6,-2.0), (-.5+.04*k,.78,-2.0), .008) for k in range(3)], '#c89468', res=.25)
W.add([box((.75,.565,-1.95), .16,.03,.045,.01), cap((.68,.6,-1.95), (.66,.68,-1.95), .02)], '#8a5e50', res=.4); curls(W, 14, -.2, .7, -2.1, -1.8, .525); curls(W, 16, -.9, 1.2, -1.5, -1.05, .055); W.hanglamp(.3, 1.66, -1.6, '#4a94a8', .3); W.barrel(-1.35, -1.3, .17, .4, y=.05)
# xe ngựa trạm màu vàng
def coach(x, z, s=1.0):
    y = 0; W.add([box((x,.82*s,z), .52*s,.36*s,.34*s,.09*s)], '#f2b43c', res=.7); W.add([box((x,.55*s,z), .46*s,.12*s,.30*s,.06*s)], '#e89a34', res=.6); W.box((x,1.21*s,z), (1.18*s,.07*s,.78*s), '#5a5478'); W.box((x+.02*s,.94*s,z+.345*s), (.34*s,.3*s,.02), '#bfe4f0', 'trim'); W.box((x+.02*s,.60*s,z+.345*s), (.36*s,.3*s,.02), '#f8cc6c', 'trim'); [W.box((x+q*.36*s,.94*s,z+.342*s), (.2*s,.24*s,.02), '#bfe4f0', 'trim') for q in (-1,1)]
    W.box((x+.72*s,.78*s,z), (.32*s,.06*s,.6*s), '#a8644c'); W.box((x+.62*s,.95*s,z), (.05*s,.3*s,.6*s), '#a8644c'); W.box((x+.74*s,.55*s,z), (.36*s,.05*s,.5*s), '#5a5478'); W.box((x-.05*s,1.33*s,z-.02*s), (.6*s,.16*s,.42*s), '#a8644c'); W.box((x-.22*s,1.34*s,z), (.2*s,.17*s,.44*s), '#c8906c')
    for q, r in ((-.45,.34), (.62,.26)): W.add(hoop((x+q*s,r*s,z+.4*s), r*s*.93,.03*s), '#5a4a5c'); W.add(spokes((x+q*s,r*s,z+.4*s), r*s*.9, 8, .015*s), '#e8604c'); W.add(ball((x+q*s,r*s,z+.42*s), .06*s), '#f2c45c', res=.35); W.add(hoop((x+q*s,r*s,z-.4*s), r*s*.93,.03*s, n=14, m=4), '#5a4a5c')
    W.add([cap((x+.85*s,.5*s,z+e*.2*s), (x+2.0*s,.58*s,z+e*.2*s), .022*s) for e in (-1,1)], '#a8644c', res=.3); W.ball((x+.5*s,1.05*s,z+.4*s), .06*s, '#ffe49a', res=.35); W.block(x+.15*s, z, .85*s, .42*s); W.clear(x-.7*s, x+2.1*s, z-.5*s, z+.5*s)
coach(2.95, -1.55, .95); horse(4.6, -1.55, .92, 0, '#c08262', '#5a4450', sad='#458a88'); W.clear(4.0, 5.3, -1.9, -1.2)
bale(W, 5.95, -1.25, s=.46, col='#f2d488', strap='#b8884c'); W.barrel(-2.35, -1.2, .2, .46, '#a87c5c'); W.crate(-5.9, -1.3, .42); W.sack(-5.45, -1.35, .3)
W.add(lathe([(.36,0),(.4,.34),(.34,.34),(.3,.12),(0,.12)], (-3.0,0,-1.15), kz=.62), '#d8d4c8', 'stone', res=.5); W.add(ell((-3.0,.27,-1.15), .32,.015,.19), '#7cc0dc', res=.5); W.block(-3.0, -1.15, .36, .24)   # máng nước cho ngựa
W.add(box((1.95,.36,-.62), .13,.36,.1,.05), '#e8e2d4', 'stone', res=.5); W.sign('Schwetzingen', (1.95, .56, -.505), .66, .17, bg='#f4efe2', fg='#5a4a50', edge='#c8c0b0'); W.block(1.95, -.62, .3, .12)
hen(W, -3.9, -.95, 20); hen(W, -4.45, -1.2, 200, '#e8a878'); shr(W, -6.6, -1.7, .4, fl='#b49ae0'); pt(W, -1.95, -.7, .18, .28, '#3f86a4', fl='#f2a04c')
# lâu đài vàng ở xa, đồng lúa mì, rặng cây dài hai bên đường
for x, w, h in ((1.6,8.6,2.5), (-3.2,1.9,3.2), (6.4,1.9,3.2), (1.6,2.3,3.4)):
    W.box((x,h/2-.2,-15.4), (w,h+.4,1.6), '#f6d890', 'architecture', 'plaster'); V_ = [(x-w/2-.12,h,-14.5), (x+w/2+.12,h,-14.5), (x+w/2-.3,h+.75,-15.4), (x-w/2+.3,h+.75,-15.4)]; W.mesh(V_, [(0,1,2,3)], '#7c94b8', 'roof', 'slate', [(p[0]/1.7, p[1]/1.7) for p in V_], flip_to=(0,.6,1)); W.box((x,h-.05,-14.56), (w+.16,.12,.12), '#fffaf0', 'trim')
    [W.box((x-w/2+.45+k*(w-.9)/max(1,int(w/.85)-1),yy,-14.57), (.3,.52,.05), '#8cb4d8', 'trim') for k in range(max(1,int(w/.85))) for yy in (.7, 1.7)]
W.add(ell((1.6,4.25,-15.2), .55,.5,.5), '#6a86ac', 'roof', res=.5); W.cyl((1.6,4.6,-15.2), .05, .6, '#f2c45c', res=.3); W.clear(-4.4, 7.6, -16.4, -14.4)
wheat(W, 1.9, 7.4, -5.6, -3.4, 6, .2, .6); wheat(W, -2.4, 1.6, -5.2, -3.8, 4, .2, .56)
[poplar(x, -7.4-.5*(k%2), 1.25+.1*(k%3)) for k, x in enumerate((-7.6,-6.1,-2.6,-1.2,7.6,9.0))]; W.fence(1.9, -2.75, 7.0, -2.75, 'rail', '#d8b08c')
# ── c · phố thợ Coventry năm 1885
W.zone('c')
W.paving(-6.6, 6.8, -2.6, -.1, 'cobble', '#e8ecf0', .012)
W.room(-1.75, -.55, w=4.0, d=2.4, h=2.25, wall=('clapboard', '#f4ecd0'), floor=('deck', '#ffeeda'), roof=('slate', '#7c98b8'), rtype='gable', rh=3.3, side=.58, posts='#4a7c94', beam='#4a7c94', ridge='#5a7898', back_window=[(-1.2, 1.45, .75, .75), (1.2, 1.45, .75, .75)]); zw = -2.91
W.sign('Xưởng xe Starley 1885', (-1.75, 2.42, -.12), 2.35, .34, bg='#c8584c', edge='#8e3c36'); W.table(-1.7, -1.75, 2.35, .56, .46, col='#e4c090', leg='#4a7c94', id='banXe')
[W.curtain(-1.75+q*1.2, 1.45, zw, .75, .75, '#7cb4c8') for q in (-1,1)]; wheelW(-1.98, 1.78, zw+.05, .24, '#4c5a78'); wheelW(-1.45, 1.72, zw+.05, .2, '#4c5a78'); wheelW(-1.75, 1.22, zw+.05, .2, '#4c5a78'); W.box((-1.75,.92,zw+.05), (1.1,.05,.14), '#a8785c')
W.shelf(-3.4, -2.72, .56, 1.0, .26, 3, fill='boxes', col='#d8ac7c'); W.shelf(-.1, -2.72, .56, 1.0, .26, 3, fill='jars', col='#d8ac7c'); rug2(W, -1.75, -1.0, 2.2, .5, '#c86a5c', '#fff2dc', '#4a90a8'); W.hanglamp(-2.6, 1.84, -1.6, '#4a94a8', .34); W.hanglamp(-.9, 1.84, -1.6, '#4a94a8', .34)
W.box((-3.3,.3,-1.4), (.5,.5,.36), '#5a94b0'); [W.box((-3.3,.2+.2*k,-1.21), (.42,.15,.02), '#8cc0d0', 'trim') for k in range(2)]; W.box((-3.3,.57,-1.4), (.54,.05,.4), '#e8c898'); W.block(-3.3, -1.4, .27, .2); W.add([box((-3.36,.62,-1.4), .1,.03,.05,.01), cyl((-3.18,.6,-1.42), (-3.18,.7,-1.42), .04)], '#c8644c', res=.4)
# nhà phố gạch đỏ có cửa sổ lồi, nhà khung gỗ
W.house(4.3, -3.2, w=3.1, d=2.8, wh=2.6, rh=3.9, axis='x', wall=('brick', '#f4b8a0'), roof=('slate', '#8ca4c0'), chimney=(-1.0,0), oh=.2); W.box((3.55,.95,-3.06), (1.0,1.35,.34), '#fffaf0', 'trim'); W.box((3.55,1.05,-2.88), (.84,.9,.03), grad('#8cc0e6','#e8f6fc',.6,1.5), 'trim'); [W.box((3.55+q*.21,1.05,-2.86), (.03,.9,.03), '#fffaf0', 'trim') for q in (-1,1)]; W.box((3.55,1.68,-3.02), (1.12,.1,.46), '#5a7898', 'trim'); W.door(5.0, -3.2, .75, 1.6, '#3f7c74'); [W.window(x, 2.15, -3.2, .5, .6) for x in (3.5, 4.3, 5.1)]; W.box((5.0,.08,-3.0), (.9,.16,.36), '#e8e0d0', 'stone')
W.house(7.4, -2.9, w=2.6, d=2.6, wh=2.4, rh=3.9, wall=('plaster', '#fff4e0'), roof=('tiles', '#c87860'), corner='#6a4c50', trimcol='#6a4c50'); timber(7.4, -2.9, 2.6, 2.4, '#6a4c50'); W.window(7.0, 1.5, -2.88, .5, .6); W.door(7.95, -2.88, .7, 1.5, '#c8584c')
W.house(-5.6, -3.0, w=2.9, d=2.8, wh=2.5, rh=3.9, axis='x', wall=('brick', '#f0c4a4'), roof=('slate', '#8ca4c0'), chimney=(.8,0), oh=.2); W.awning(-5.6, 1.75, -2.96, 2.7, .5, '#4a94a8', '#fffaf0', .2, 9); W.box((-6.05,.8,-2.95), (1.2,.95,.06), '#9cd0ec', 'trim'); W.door(-4.75, -3.0, .72, 1.45, '#3c80a6'); W.sign('Tiệm bánh', (-5.6, 2.12, -2.9), 1.2, .28, bg='#c8584c', edge='#8e3c36'); [W.add([ell((-6.4+.26*k,.42+.36*j,-2.88), .09,.05,.04)], ('#e8b070','#d8925c')[(k+j)%2], res=.4) for k in range(4) for j in range(2)]
def spire(x, z, h, s=1.0):   # tháp chuông nhọn
    W.box((x,h*.25,z), (1.1*s,h*.5,1.1*s), '#e8cdb4', 'stone', 'stonewall'); W.add(cyl((x,h*.5,z), (x,h,z), .62*s, .02, n=8), '#c8b0a8', 'roof', res=1.0); [W.add(cyl((x+a*.48*s,h*.5,z+.48*s), (x+a*.48*s,h*.5+.6*s,z+.48*s), .1*s, .01, n=6), '#e8cdb4', 'trim', res=1.0) for a in (-1,1)]; W.box((x,h*.36,z+.56*s), (.26*s,.7*s,.03), '#8ca4c8', 'trim')
spire(1.6, -13.0, 6.2, 1.05); spire(-2.9, -15.5, 7.2, 1.1); spire(5.4, -15.2, 5.6, .95); W.box((1.6,1.0,-14.2), (3.4,2.0,1.6), '#e8cdb4', 'stone', 'stonewall')
# sân phố: đèn khí, thùng thư, ghế, thùng gỗ
W.lamp(1.05, -.95, 2.15, '#3f6c84'); W.lamp(6.2, -1.0, 2.15, '#3f6c84'); W.add([cyl((5.75,0,-1.65), (5.75,.72,-1.65), .15)], '#d8483c', res=.6); W.add(ell((5.75,.74,-1.65), .17,.07,.17), '#d8483c', res=.5); W.box((5.75,.6,-1.5), (.15,.03,.02), '#4a2a30', 'trim'); W.block(5.75, -1.65, .18)
W.bench(2.2, -2.45, 1.1, '#4a88a4'); W.crate(-4.2, -1.35, .4); W.crate(-4.25, -1.8, .4, col='#c8a07c'); W.barrel(-5.2, -1.7, .2, .46, '#8a9cb0'); basket(W, -6.1, -1.5, .2, .24, fill='#e8604c'); pt(W, .55, -.55, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, -4.0, -.55, .19, .3, '#3f86a4', fl='#ffd85a'); pt(W, 2.95, -2.75, .18, .3, '#3f86a4', fl='#b49ae0')
bike(W, 4.95, .012, -2.2, .95, '#5a7ca8', 0); W.block(4.95, -2.2, .6, .12); W.bunting((.55, 2.2, -.5), (6.2, 2.3, -1.0), 14, .34, ('#e8604c','#fffaf0','#4a90b0','#f2c45c')); W.tree(-8.0, -2.6, 1.05); W.tree(2.0, -5.6, 1.1); shr(W, -7.0, -1.5, .4, fl='#f29eb6')
W.deck(1.35, 6.6, -.86, -.34, .17)   # làn thử xe: người ngồi trên xe cao hơn mặt đất (không có hình)
[poplar(x, -9.0-.5*(k%2), 1.15+.1*(k%3)) for k, x in enumerate((-8.4,-6.4,8.2,9.6))]
_t = W.tree; W.tree = lambda x, z, s=1.0, kind='round', y=None: None if -1.5 < W.x0+x < 7.4 and -31 < z < -4 else _t(x, z, s, kind, y)   # chừa trống để thấy lâu đài vàng
W.zone('all', 0); _t(6.55, -2.6, 1.1); _t(-6.9, -3.6, 1.05); W.orchard(n=4); W.forest(density=.62); W.mountains('soft')
slim(W, 1.1); os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
