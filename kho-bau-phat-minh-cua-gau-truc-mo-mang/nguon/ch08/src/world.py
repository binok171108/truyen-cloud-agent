import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch08', zones=dict(a=-12.5, b=0, c=13), theme='city', seed=8, path='cobble', theme_over=dict(density=.75, flowers=dict(pink=.8, butter=.8, daisy=1.0, blue=1.0), beach=0))
BLUE, TEAL = '#3c80a6', '#458a88'
if os.environ.get('LIST'): track(W)
def cow(x, z, yaw=0, s=1.0, c='#fffaf0', c2='#6a5c74'):   # bò sữa khoang
    W.clay([([ell((0,.62,0), .42,.25,.22), cap((.32,.7,0), (.46,.82,0), .13,.1), ell((.57,.84,0), .14,.1,.1,(0,0,-18))], lambda P, n: mix(c, c2, ss(nz3(P, 3.2, 5), .10, .2))), ([ell((.68,.79,0), .065,.065,.08)], '#f6bcae'), ([cap((a,.5,q*.13), (a,.03,q*.13), .06,.05) for a in (-.27,.27) for q in (-1,1)], c), ([ell((.5,.93,q*.13), .04,.03,.07,(q*-20,0,0)) for q in (-1,1)]+[cap((-.4,.72,0), (-.47,.35,0), .022,.03)], c2), ([cap((.54,.93,q*.05), (.55,1.0,q*.075), .02,.01) for q in (-1,1)], '#e8d4a4'), ([ball((.63,.87,q*.083), .019) for q in (-1,1)], '#33283a')], (x, W._floor(x, z), z), yaw, s, voxel=.021, tris=1000); W.block(x, z, .45*s, .22*s, yaw=yaw)
def cloth(x, y, z, c, L=.62, yaw=0): W.add(cyl((-L/2,0,0), (L/2,0,0), .062), c, at=(x, y+.06, z), yaw=yaw, res=.32); W.add([cyl((q*L/2-.004,0,0), (q*L/2+.004,0,0), .03) for q in (-1, 1)], '#fff6e4', at=(x, y+.06, z), yaw=yaw, res=.3)
def clothshelf(x, z, w, h, d, rows, col):   # kệ vải: xấp vải gấp và cuộn vải nhìn đầu cuộn
    W.shelf(x, z, w, h, d, rows, fill='none', col=col); y0 = W._floor(x, z); q = W.rs; C_ = ['#f29eb6','#6fa8dc','#ffd878','#9cd0a8','#b890d8','#fbf0dc','#e8786a','#5a9cb4']; rh = (h-.05)/rows
    for k in range(rows):
        yy = y0+.05+k*rh; xx = x-w/2+.07
        while xx < x+w/2-.16:
            if q.random() < .62:
                for j in range(int(rh/.062)-1-q.randint(0, 1)): W.box((xx+.11, yy+.028+j*.056, z+.02), (.21-.01*(j % 3), .05, d*.78), q.choice(C_), r=.0)
                xx += .235
            else:
                for a, b in ((0,0), (1,0), (.5,.86)): W.add(cyl((xx+.055+a*.105, yy+.052+b*.105, z-d*.35), (xx+.055+a*.105, yy+.052+b*.105, z+d*.42), .05), q.choice(C_), res=.24)
                xx += .23
def candle(x, y, z): W.add(lathe([(.055,0),(.055,.012),(.018,.02),(.018,.06),(0,.06)], (x,y,z)), '#f0c050', res=.35); W.cyl((x,y+.05,z), .014, .1, '#fff6e2', res=.3); W.add(ell((x,y+.17,z), .012,.026,.012), '#ffd27a', 'glow', res=.3)
def lotus(x, z, y, n=5, r=1.0, fl=2):   # lá sen nổi + hoa
    rs = W.rs
    for k in range(n):
        a, q = rs.uniform(0, 6.28), rs.uniform(.15, 1)*r; cx, cz, R = x+math.cos(a)*q, z+math.sin(a)*q*.7, rs.uniform(.2, .34); a0 = rs.uniform(0, 6.28); yy = y+.03+rs.uniform(0, .02)
        W.mesh([(cx, yy, cz)]+[(cx+math.cos(a0+.25+5.8*i/12)*R, yy+.012, cz+math.sin(a0+.25+5.8*i/12)*R) for i in range(13)], [(0, i, i+1) for i in range(1, 13)], lambda P, n_, cx=cx+W.x0, cz=cz, R=R: mix('#c4e48c', '#4fa468', ss(np.hypot(P[:,0]-cx, P[:,2]-cz)/R, .0, .8)), 'foliage', flip_to=(0, 1, 0), bake=False)
        if k < fl:
            fx, fz = cx+.12, cz+.06; W.cyl((fx, y-.05, fz), .014, .36, '#6fae5c', res=.17)
            for ring_, (m, op, L) in enumerate(((6, .35, .15), (5, .85, .15))):
                for j in range(m):
                    b = 6.28*j/m+ring_*.4; ca, sa = math.cos(b), math.sin(b); p = lambda s, h, w: (fx+ca*s-sa*w, y+.3+h, fz+sa*s+ca*w); V_ = [p(.01, 0, 0), p(.07/op**.3*.8, .05+.04*op, -.045), p(.11*(1.2-op*.7), .06+L*op, 0), p(.07/op**.3*.8, .05+.04*op, .045)]
                    for f in (1, -1): W.mesh(V_, [(0, 1, 2, 3)], lambda P, n_: mix('#fff0ee', '#f07a9c', ss(P[:,1]-y-.3, .02, .16)), 'trim', flip_to=(ca*f, .3*f, sa*f), bake=False)
def reeds(x, z, s=.5, n=8, y=-.2, c=('#3f8460', '#b8dc74')):
    for j, a in enumerate(np.linspace(0, 6, n)):
        bx, bz, tx, tz, hh = x+math.cos(a)*.16, z+math.sin(a)*.1, x+math.cos(a)*.38, z+math.sin(a)*.25, (1.0+.3*(j % 3))*s*2-.1
        for f in (1, -1): W.mesh([(bx-.03, y, bz), (bx+.03, y, bz), ((bx+tx)/2+.025, hh*.6, (bz+tz)/2), (tx, hh, tz), ((bx+tx)/2-.025, hh*.6, (bz+tz)/2)], [(0, 1, 2, 3, 4)], lambda P, n: mix(*c, ss(P[:,1], 0, 1.0)), 'foliage', flip_to=(0, 0, f), bake=False)
        if j % 3 == 0: W.add(cyl((tx, hh-.1, tz), (tx, hh+.12, tz), .03, .024), '#a8704c', 'foliage', res=.17)
def canal(x0, x1, z0, z1):   # kênh có bờ đá
    W.water(x0, x1, z0, z1, -.22, .35)
    for x in (x0-.16, x1+.16): W.box((x, -.12, (z0+z1)/2), (.42, .42, z1-z0+.5), '#e4dccc', 'stone', 'stonewall')
    W.box(((x0+x1)/2, -.12, z1+.16), (x1-x0+.74, .42, .42), '#e4dccc', 'stone', 'stonewall'); W.block((x0+x1)/2, (z0+z1)/2, (x1-x0)/2+.3, (z1-z0)/2+.3)
def stephouse(x, z, w, d, h, col, n=4, door=None, dc=BLUE, rows=(1.3,), win=2, sh='#458a88', tex='brick', trimc='#fffaf0', lite=False):
    """Dutch canal house: stepped gable to the street"""
    g = w*.62; W._walls(x-w/2, x+w/2, z, z-d, h, h+g*.98, 'z', tex, col); W._roof(x-w/2, x+w/2, z-.12, z-d, h, h+g, 'z', .06, 'tiles', '#e4806c', ridge='#c0645a')
    sw = w/2/n
    for k in range(n):
        xx = w/2-sw*(k+.5); yy = h+g*(k+1.0)/n*.98; W.box((x-xx, (h+yy)/2-.1, z-.06), (sw+.01, yy-h+.24, .16), col, 'architecture', tex); W.box((x+xx, (h+yy)/2-.1, z-.06), (sw+.01, yy-h+.24, .16), col, 'architecture', tex)
        for s in (-1, 1): W.box((x+s*xx, yy+.05, z-.06), (sw+.05, .07, .24), trimc, 'trim')
    W.box((x, h+g*1.0+.18, z-.06), (sw*1.1, .3, .16), col, 'architecture', tex); W.box((x, h+g+.36, z-.06), (sw*1.4, .07, .24), trimc, 'trim')
    W.box((x, h-.02, z+.03), (w+.04, .08, .06), trimc, 'trim'); W.box((x, .14, z-d/2), (w+.1, .3, d+.1), '#d8d4cc', 'stone')
    if door is not None: W.door(x+door, z, .74, 1.55, dc); W.box((x+door, 1.84, z+.03), (.7, .26, .04), '#bfe0f0', 'trim'); W.box((x+door, .08, z+.22), (1.0, .16, .4), '#e8e2d4', 'stone')
    for r, y in enumerate(rows):
        for k in range(win):
            cx = x+(k-(win-1)/2)*(w/win*.86)
            if door is not None and r == 0 and abs(cx-x-door) < .62: continue
            if lite: W.box((cx, y, z+.03), (.5, .7, .04), trimc, 'trim'); W.box((cx, y, z+.055), (.4, .6, .02), '#7fb0d4', 'trim'); W.box((cx, y, z+.07), (.03, .6, .02), trimc, 'trim')
            else: W.window(cx, y, z, .46, .66); [W.box((cx+s*.36, y-.0, z+.05), (.2, .74, .05), sh, 'trim') for s in (-1, 1)]
    W.box((x, h+g*.42, z+.03), (.44, .54, .05), trimc, 'trim'); W.box((x, h+g*.42, z+.055), (.34, .44, .03), '#7fb0d4', 'trim')
    W.clear(x-w/2-.1, x+w/2+.1, z-d-.1, z+.1); W.block(x, z-d/2, w/2+.06, d/2+.06)
def tulips(x, z, w, cols=('#f27a6a', '#ffd85a', '#f29eb6')):   # chậu gỗ dài trồng tuy líp
    W.box((x, .14, z), (w, .26, .28), '#7fb0c4'); W.block(x, z, w/2, .16)
    for k in range(int(w/.11)): xx = x-w/2+.07+k*.11; zz = z+(.05 if k % 2 else -.05); W.box((xx, .36, zz), (.02, .2, .02), '#5fae5c', 'foliage'); W.add(ell((xx, .5+.04*(k % 3), zz), .045, .06, .045), W.rs.choice(cols), res=.2)
# ── a · hiên nhà bên ao sen
W.zone('a')
W.room(-1.35, -.6, w=3.7, d=2.3, h=2.15, wall=('clapboard', '#fff0d2'), floor=('deck', '#ffffff'), roof=('tiles', '#6f9fbe'), ridge='#4f82a4', back_window=[(.95, 1.35, .85, .8)], side=.55)
zw = -2.86; W.door(-2.25, -2.88, .82, 1.66, BLUE, arch=True, y=.05); W.shelf(-1.35, -2.72, .74, 1.5, .3, 4, fill='mix', col='#8fb8b0'); W.curtain(-.4, 1.35, zw, .85, .8, '#86c0d4'); W.picture(.27, 1.62, zw, .3, .34, 'flower'); W.clock(-1.35, 1.78, zw, .15)
W.table(-.35, -2.3, .95, .5, .5, col='#e6c094', leg='#5a94a8'); W.teaset(-.42, .55, -2.28, '#7ab4c8', 1.1); W.vase(-.05, .55, -2.32, '#f0b84a', '#f28aa4', .95); W.books(-.7, .55, -2.32, 3, .9, lying=True)
W.chair(-1.05, -1.75, 35, '#5a86ba', .95); rug2(W, -1.15, -1.25, 1.9, .8, '#8cc4d4', '#fff8ea', '#f0a07a'); W.hanglamp(-.75, 1.7, -1.75, '#e8a04c', .4)
for k, c_ in enumerate(('#ffd45c', '#e87a6a')):   # áo mưa treo vách trái
    zz = -2.45+.5*k; W.mesh([(-3.1,y_,zz+a) for a, y_ in ((-.21,.72),(.21,.72),(.12,1.36),(.26,1.0),(.33,1.06),(.2,1.5),(.07,1.58),(-.07,1.58),(-.2,1.5),(-.33,1.06),(-.26,1.0),(-.12,1.36))], [(0,1,2,11), (2,3,4,5), (8,9,10,11), (2,5,6,7,8,11)], c_, 'trim', flip_to=(1,0,0), bake=False); W.add(ell((-3.08,1.6,zz), .03,.1,.1), c_, res=.4); dots(W, [(-3.08,.85+.17*j,zz) for j in range(4)], .022, '#fffaf0'); W.box((-3.09,.98,zz+.11), (.02,.12,.1), '#fff2d0', 'trim')
W.add([cap((-2.78+q*.1,.06,-1.05), (-2.78+q*.1,.26,-1.08), .045,.05) for q in (-1,1)]+[ell((-2.78+q*.1,.09,-.99), .045,.04,.08) for q in (-1,1)], '#e87a6a', res=.4)   # ủng
W.cyl((.28,.05,-1.05), .1, .34, '#5a9cb4', res=.4); [W.add(cap((.28+q*.03,.2,-1.05), (.28+q*.09,.78,-1.05), .025,.04), c_, res=.3) for q, c_ in ((-1,'#5f9fc4'), (1,'#f2a45c'))]; W.block(.28, -1.05, .12)   # ống ô
W.sign('Nhà bên ao sen', (-1.35, 2.38, -.18), 1.75, .32, bg='#5f98a8', edge='#3f7484'); W.bunting((-3.1, 1.98, -.5), (.4, 1.98, -.5), 10, .2)
climb(W, line((-3.24, .3, -.52), (-3.24, 2.0, -.52), 7)+line((-3.1, 2.12, -.4), (-2.3, 2.14, -.4), 4), .12, '#fff0f4'); climb(W, line((.56, .3, -.54), (.56, 2.0, -.54), 7), .12, '#f29eb6')
W.house(-5.4, -2.9, w=3.0, d=2.8, wh=2.1, rh=3.5, wall=('plaster', '#d8ecdf'), roof=('tiles', '#6f9fbe'), ridge='#4f82a4'); W.window(-5.9, 1.2, -2.9, .8, .8, shutters=TEAL, flowers=True); W.door(-4.7, -2.9, .78, 1.55, '#e0906a', arch=True)
herbbed(W, -5.9, -2.35, 1.3, .5, cols=('#f2788c', '#ffe08a', '#c8a0ec')); W.paving(-5.1, -4.3, -2.8, -.1, 'paving', '#fff4e4')
W.water(1.3, 6.2, -5.3, -1.5, -.16, .8); [lotus(x, z, -.16, n, r, f) for x, z, n, r, f in ((2.0, -2.2, 6, .7, 2), (4.35, -2.3, 7, .8, 3), (2.1, -3.7, 5, .8, 2), (4.9, -3.9, 6, .9, 2))]
W.pier(2.75, 3.65, -5.5, -1.2, .07); gazebo(W, 3.2, -6.75, 1.15, 1.85, '#6f9fbe'); reeds(1.3, -3.1, .5); reeds(5.9, -2.0, .5); reeds(6.2, -3.6, .6)
for x, z, r_ in ((1.55, -1.25, .2), (2.3, -1.12, .16), (4.2, -1.12, .19), (4.75, -1.2, .26), (5.4, -1.35, .2), (1.0, -1.75, .17)): W.rock(x, z, r_, '#e4e0d8')
W.clay([([ell((0,.07,0), .1,.07,.09), ell((0,.13,.04), .075,.05,.065)], '#7cc464'), ([ball((q*.045,.175,.05), .024) for q in (-1,1)], '#d8f0a0'), ([ball((q*.047,.182,.069), .011) for q in (-1,1)], '#33283a'), ([ell((q*.1,.03,.03), .035,.025,.07) for q in (-1,1)], '#5fae5c')], (4.75, .2, -1.2), -12, 1.25, voxel=.011, tris=420)   # chú ếch trên đá
W.pot(-3.6, -.62, .2, .3, '#4a88a6', fl='#f29eb6'); shr(W, -3.95, -1.9, .4, '#ffd85a'); shr(W, 6.3, -1.35, .42, '#c8a0ec'); shr(W, .9, -3.3, .4, '#f8b8c8')
W.tree(-7.4, -2.4, 1.1); W.tree(6.9, -4.8, 1.1); W.table(-.85, -.34, 1.12, .42, .42, id='banRua', col='#e6c094', leg='#5a94a8')
# ── b · Delft năm 1674, tiệm vải bên kênh
W.zone('b')
W.room(-.75, -.4, w=4.5, d=2.5, h=2.2, wall=('plaster', '#fff0cc'), floor=('floortile', '#e6eef0'), roof=('tiles', '#e08470'), rtype='shed', back_window=[(-.1, 1.42, .95, .95)], side=.6, posts='#e8d4b0', beam='#458a88')
W.box((-.75, .36, -2.86), (4.46, .62, .05), '#7fb4bc', 'trim'); W.box((-.75, .69, -2.84), (4.46, .06, .08), '#fffaf0', 'trim')
zw = -2.87; W.curtain(-.85, 1.42, zw, .95, .95, '#f0a87c'); W.hanglamp(-.95, 1.74, -1.75, '#d8a04c', .4); rug2(W, -.95, -.86, 2.5, .84, '#d8705c', '#fff2dc', '#4f7cb0')
for k in range(15): x = -2.86+.3*k; W.box((x, .56, zw+.05), (.24, .2, .012), '#fffaf0', 'trim'); dots(W, [(x, .56, zw+.06), (x-.05, .53, zw+.06), (x+.05, .53, zw+.06)], .024, '#4f7cc0')   # gạch men xanh trắng
W.box((.02, 1.5, zw+.02), (.62, .74, .03), '#a8785c'); W.box((.02, 1.5, zw+.04), (.54, .66, .012), '#f4e4bc', 'trim'); [W.add(ell((.02+a, 1.5+q, zw+.05), rx, ry, .008), c_, 'trim', res=.4) for a, q, rx, ry, c_ in ((-.1,.12,.12,.15,'#9ccc94'), (.12,.05,.1,.2,'#f0b47c'), (-.05,-.18,.17,.09,'#8cc0d8'), (.13,-.2,.07,.07,'#e88a7a'))]   # bản đồ treo tường
W.chair(-.3, -2.0, -25, '#5a86ba', .95); basket(W, -2.62, -2.2, .17, .3, col='#c8985c'); [W.add(cap((-2.62+.07*math.cos(a), .2, -2.2+.07*math.sin(a)), (-2.62+.11*math.cos(a), .82, -2.2+.1*math.sin(a)), .05), c_, res=.32) for a, c_ in ((.3,'#e8705c'), (2.1,'#5f9fc4'), (3.6,'#f4c65a'), (5.0,'#9ccc94'))]   # giỏ vải cuộn đứng
W.box((1.35, .3, -1.22), (.42, .5, .42), '#8fb8c0'); [cloth(1.35, .55+.12*k, -1.26+.13*(k == 0)*0, c_, .44) for k, c_ in enumerate(('#c8a0dc', '#f0b84a'))]; W.block(1.35, -1.22, .24)
candle(1.3, .5, -1.75); W.books(.86, .5, -1.66, 2, .9, lying=True)
clothshelf(-2.35, -2.68, 1.05, 1.62, .34, 4, '#d8b080'); clothshelf(.9, -2.68, 1.05, 1.62, .34, 4, '#d8b080')
W.table(-.95, -.95, 1.9, .62, .5, id='banMai', col='#e0b482', leg='#5a94a8'); W.table(1.0, -1.85, .8, .5, .5, col='#e0b482', leg='#5a94a8')
for k, (c, y) in enumerate((('#4f86c6', .56), ('#f29eb6', .56), ('#ffe08a', .66))): W.add(cyl((.68, y+.03, -2.0+.14*k-(.21 if k == 2 else 0)), (1.32, y+.03, -2.0+.14*k-(.21 if k == 2 else 0)), .065), c, res=.35)
for k, c in enumerate(('#e8705c', '#5f9fc4', '#f4c65a')): W.box((-2.72+.27*k, 1.56, -.45), (.2, .9, .03), c, 'trim', 'fabric')   # vải treo trước tiệm
W.box((-2.45, 2.03, -.45), (.95, .05, .05), DARK, 'wood')
W.sign('Tiệm vải Delft 1674', (-.75, 2.42, .02), 2.1, .34, bg='#458a88', edge='#2f6a70')
canal(2.55, 4.55, -17, -1.35)
stephouse(-4.75, -2.3, 2.5, 3, 2.35, '#ffd0b4', door=.55, dc='#3f7a5c', rows=(1.25,), win=2)
stephouse(6.45, -1.9, 2.6, 3, 2.3, '#f6e0bc', door=-.6, dc='#c8604c', rows=(1.25,), win=2, tex='plaster', sh=BLUE)
stephouse(6.2, -5.6, 2.3, 3, 3.0, '#f0b49c', rows=(1.2, 2.4), lite=True); stephouse(6.4, -9.4, 2.6, 3, 2.7, '#dfe8e4', rows=(1.2, 2.2), lite=True, tex='plaster'); stephouse(1.0, -5.6, 2.4, 3, 3.0, '#f4dcb8', rows=(1.2, 2.4), lite=True, tex='plaster'); stephouse(.8, -9.6, 2.6, 3, 2.8, '#f2bca4', rows=(1.2, 2.3), lite=True); stephouse(-2.2, -7.4, 2.6, 3, 3.3, '#dce8ec', rows=(2.4,), lite=True, tex='plaster')
# cầu vòm bắc qua kênh
bz = -4.6; arc = [(2.1+2.9*t, .02+.62*math.sin(math.pi*t)) for t in np.linspace(0, 1, 9)]
for a, b in zip(arc[:-1], arc[1:]): W.mesh([(a[0], a[1], bz+.45), (b[0], b[1], bz+.45), (b[0], b[1], bz-.45), (a[0], a[1], bz-.45)], [(0, 1, 2, 3)], '#ffffff', 'stone', 'paving', flip_to=(0, 1, 0))
for a, b in zip(arc[:-1], arc[1:]):
    lo = lambda q: -.3+.72*max(0, 1-((q-3.55)/.86)**2)**.5 if abs(q-3.55) < .86 else -.3
    W.mesh([(a[0], lo(a[0]), bz+.46), (b[0], lo(b[0]), bz+.46), (b[0], b[1]+.02, bz+.46), (a[0], a[1]+.02, bz+.46)], [(0, 1, 2, 3)], '#f0c8b0', 'stone', 'brick', flip_to=(0, 0, 1)); W.add(cyl((a[0], a[1]+.42, bz+.42), (b[0], b[1]+.42, bz+.42), .03), '#fffaf0', 'trim', res=.18); W.box((a[0], a[1]+.2, bz+.42), (.04, .42, .04), '#fffaf0', 'trim')
def boat(x, z, s, yaw, c='#4f86a4', y=-.2):
    V_ = []; pr = [(-1, .30, .02), (-.75, .16, .2), (0, .10, .3), (.75, .16, .2), (1, .32, .02)]
    for px, py, hw in pr: V_ += [(px*s, y+.32*s+py*.4*s-.1*s, hw*s), (px*.9*s, y, hw*.6*s), (px*.9*s, y, -hw*.6*s), (px*s, y+.32*s+py*.4*s-.1*s, -hw*s)]
    ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); V2 = [(x+p[0]*ca+p[2]*sa, p[1], z-p[0]*sa+p[2]*ca) for p in V_]; F_ = [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4) for i in range(4) for j in range(3)]
    W.mesh(V2, F_, lambda P, n: mix('#2f5f7c', c, ss(P[:,1], y, y+.3)), 'wood', flip_to=(0, 0, 1)); W.mesh(V2, F_, '#d8ac7c', 'wood', flip_to=(0, 0, -1)); W.mesh([V2[k*4] for k in range(5)]+[V2[k*4+3] for k in range(4, -1, -1)], [tuple(range(10))], '#c89868', 'wood', flip_to=(0, 1, 0))
    for q in (-.35, .35): W.box((x+q*s*ca, y+.27*s, z-q*s*sa), (.12*s, .04, .5*s), '#f0d0a0', 'wood', rot=(0, yaw, 0))
boat(3.5, -2.7, .8, 78); [W.add(ell((3.5+a, .0+.1*(k % 2), -2.65+b_), .13, .1, .12), c_, res=.35) for k, (a, b_, c_) in enumerate(((-.08,.15,'#f4dcae'), (.08,-.05,'#e8c890'), (-.05,-.25,'#f4dcae')))]; boat(3.75, -7.4, .8, 95, '#c8705c')
W.lamp(2.05, -.75, 1.9, '#4f7488'); tulips(-3.95, -1.95, 1.0, ('#ffd85a', '#f27a6a')); tulips(7.3, -1.5, .9, ('#f29eb6', '#fff4e0', '#c08ad8')); W.bench(-5.3, -1.6, 1.2, '#5a94b0'); pt(W, -3.3, -.75, .2, .32, '#4a88a6', '#f27a6a')
# quầy phô mai bên kênh
W.table(5.5, -1.15, 1.25, .5, .5, col='#e0b482', leg='#5a94a8'); [W.cyl((x_, y_, z_), r_, .11, c_, res=.5) for x_, y_, z_, r_, c_ in ((5.1,.5,-1.15,.14,'#ffd05c'), (5.1,.61,-1.15,.13,'#ffdc7c'), (5.42,.5,-1.2,.14,'#f0a84c'), (5.74,.5,-1.1,.13,'#ffd05c'), (5.97,.5,-1.22,.1,'#e8705c'))]
[W.cyl((5.5+q*.66, 0, -1.38), .035, 1.72, DARK, prof='wood', res=.3) for q in (-1, 1)]; W.awning(5.5, 1.76, -1.5, 1.5, .72, '#5f9fc4', '#fffaf0', .24, 7)
brl(W, 6.45, -.95, .2, .42, '#c08e64'); W.crate(4.95, -1.75, .34, col='#8fb8c0'); brl(W, 1.95, -1.35, .19, .42, '#c08e64'); brl(W, 1.98, -1.75, .19, .42, '#b88458'); W.sack(-3.35, -1.35, .3)
climb(W, line((-3.55, .2, -2.2), (-3.55, 2.0, -2.2), 7), .13, '#f29eb6')
# tháp nhà thờ xa ở cuối kênh
W.zn = 'all'; W.box((3.4, 3.2, -24), (2.2, 7.4, 2.2), '#e8d0c0', 'distant', bake=False); W.box((3.4, 7.4, -24), (1.7, 1.4, 1.7), '#f4e6d4', 'distant', bake=False); W.add(lathe([(1.0, 0), (.85, .4), (.3, 2.6), (.06, 4.4), (0, 4.4)], (3.4, 8.0, -24), n=16), '#7f9cc0', 'distant', res=.5, bake=False); W.add(cyl((3.4, 5.6, -22.9), (3.4, 5.6, -22.84), .55), '#fff8e4', 'distant', res=.5, bake=False)
W.zone('b')
# ── c · hồ nước ngoài thành
W.zone('c')
W.water(-9, 10, -13.5, -3.1, -.2, 1.5); boat(-2.2, -3.9, .85, 12); W.pier(-1.5, -.6, -4.9, -2.0, .07)
W.room(1.75, -.55, w=2.9, d=1.9, h=1.95, wall=('clapboard', '#e2f0ea'), floor=('deck', '#ffffff'), roof=('tiles', '#e08470'), rtype='shed', back_window=[(-.55, 1.3, .95, .9)], side=0, posts='#fffaf0', beam='#458a88')
zw = -2.41; W.curtain(1.2, 1.3, zw, .95, .9, '#f2b0a0'); W.wallshelf(2.12, 1.52, zw, .5, 'jars', '#c08e64'); W.hanglamp(1.95, 1.52, -1.6, '#d8a04c', .3); rug2(W, 1.6, -.85, 2.2, .6, '#6a9cc8', '#fff6e4', '#f0a07a')
for k, (x_, y_, c_) in enumerate(((2.02, 1.12, '#7cc48c'), (2.32, 1.12, '#8cb4e0'))):   # tranh vẽ sinh vật tí hon
    W.box((x_, y_, zw+.015), (.26, .32, .02), '#c89a62'); W.box((x_, y_, zw+.03), (.2, .26, .012), '#fff6e2', 'trim'); W.add([ell((x_+a, y_+b_, zw+.038), .035+.02*k, .03, .006) for a, b_ in ((-.03,.06), (.03,-.04))], c_, 'trim', res=.32)
basket(W, .52, -1.95, .18, .24, fill=('#e8705c', '#f2b84c', '#9ccc64')); W.books(1.98, .53, -1.32, 3, .85, lying=True); candle(2.17, .53, -1.12)
climb(W, line((.24, .2, -.5), (.24, 1.85, -.5), 7), .11, '#fff0c8'); climb(W, line((3.26, .2, -.5), (3.26, 1.85, -.5), 7), .11, '#f29eb6')
cow(-4.35, -2.05, -22, 1.05); cow(-5.9, -2.25, 200, .95, '#fff6e8', '#b0785c'); 
for j, c_ in enumerate(('#f0705c', '#ffd24c', '#f29ac0', '#c088dc')): dots(W, [(-8.5+.3*i, W.h(W.x0-8.5+.3*i, -13.9-.7*j)+.32, -13.9-.7*j) for i in range(58)], .17, c_)   # luống tuy líp bên kia hồ
for x_, z_ in ((-2.9, -2.35), (4.6, -2.15)): W.add([cap((x_, 0, z_), (x_+.45, 1.5, z_-.6), .018,.01)], '#a07a5c', 'wood', res=.22)   # cần câu
brl(W, 3.75, -1.7, .2, .42, '#c08e64'); tulips(-2.5, -1.3, .8, ('#f27a6a', '#ffd85a', '#f29eb6')); shr(W, 5.0, -1.9, .45, '#ffd85a'); shr(W, -1.75, -2.6, .32, '#f8b8c8'); W.sack(4.35, -.95, .3)
W.table(1.45, -1.2, 1.7, .6, .48, id='banSoi', col='#e0b482', leg='#5a94a8'); W.shelf(2.75, -2.25, .7, 1.4, .28, 3, fill='mix', col='#8fb8b0'); W.sign('Chòi soi kính', (1.75, 2.24, .0), 1.4, .3, bg='#458a88', edge='#2f6a70')
for x, z, s in ((-3.2, -2.9, .5), (-.1, -2.9, .45), (-4.6, -3.0, .6), (4.0, -2.9, .5), (5.4, -3.0, .6), (-6.4, -2.7, .55), (.1, -3.9, .4)): reeds(x, z, s)
lotus(-3.6, -4.6, -.2, 6, 1.1, 0); lotus(.9, -4.4, -.2, 5, .8, 0); W.fence(-6.8, -1.6, -5.2, -1.6, 'rail', '#e8d8b8'); W.tree(6.4, -2.0, 1.0, 'birch'); 
def mill(x, z, s=1.0, col='#f4e2c4'):   # thân cối xay gió, cánh là đạo cụ quay
    y = -.1; W.add(lathe([(1.0*s, 0), (.95*s, .5*s), (.7*s, 2.6*s), (.66*s, 2.7*s), (0, 2.7*s)], (x, y, z), n=20), col, 'architecture', 'plaster', res=.6); W.add(lathe([(1.3*s, 0), (1.3*s, .1*s), (0, .1*s)], (x, y+.95*s, z), n=20), DARK, 'wood', res=.6); W.add(ell((x, y+2.75*s, z), .72*s, .62*s, .72*s), '#4f8a94', 'roof', res=.5)
    W.box((x, y+.55*s, z+.96*s), (.5*s, .9*s, .1), '#c8604c', 'trim'); [W.box((x+q*.0, y+h*s, z+.88*s-.1*h*s*.5), (.26*s, .3*s, .12), '#7fb0d4', 'trim') for q, h in ((0, 1.5), (0, 2.15))]; W.add(cyl((x, y+2.8*s, z+.4*s), (x, y+2.8*s, z+.98*s), .1*s), DARK, 'wood', res=.4); W.clear(x-1.2, x+1.2, z-1.2, z+1.2)
W.zone('c'); mill(-4.6, -15.6, 1.35); mill(4.8, -17.4, 1.15, '#f0d0b8'); W.mark('coixay', -4.6, 3.68, -14.2); W.mark('coixay2', 4.8, 3.12, -16.2)
stephouse(.6, -17.4, 2.4, 2.4, 1.7, '#f4c8b0', lite=True, rows=(1.0,))
W.zone('all', 0); W.orchard(n=6, zr=(-14, -9)); W.forest(.65); W.mountains('low'); W.bush(-18.2, -1.7, .5); W.bush(19.2, -1.6, .5)
slim(W, .7); os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
