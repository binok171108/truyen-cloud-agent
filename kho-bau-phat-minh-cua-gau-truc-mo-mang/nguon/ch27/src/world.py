import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
AX, BX, CX = -12.5, 0, 12.5
# đường ray thật ở khu c: ra khỏi cửa hầm P0, chạy theo hướng D
P0 = np.array([CX-2.35, -5.3]); AN = math.radians(23); D = np.array([math.cos(AN), math.sin(AN)]); NV = np.array([-D[1], D[0]])
def hill(x, z, y):
    q = np.array([x, z])-P0; u, v = q@D, q@NV      # u<0: trong lòng núi
    k = float(ss(-u, .05, 1.5))*float(ss(-abs(v+.3), -5.2, -1.6)); return y+k*(2.75+.35*math.sin(x*1.3)+.4*math.sin(z*1.1)+.5*float(ss(-u, 1.5, 5)))
W = World('/home/user/book/ch27', zones=dict(a=AX, b=BX, c=CX), theme='autumn', seed=27, path='stones', ground=hill)
RED = '#c8584c'; TEAL = '#3f8494'
def slantern(x, z, s=1.0):   # stone garden lantern
    y = W.h(W.x0+x, z); W.add([cyl((0,0,0), (0,.08,0), .2), cyl((0,.08,0), (0,.5,0), .075), cyl((0,.5,0), (0,.57,0), .17), box((0,.68,0), .11,.1,.11,.015), lathe([(0,.98), (.05,.92), (.12,.86), (.25,.78), (0,.78)])], lambda P, n: mix('#9aa8b0', '#e4e2d8', ss(n[:,1]+n[:,2]*.5, -.4, .9)), 'stone', at=(x,y,z), scale=s, res=.32); W.add(box((0,.68,0), .114,.06,.06,.01), '#ffe0a0', 'glow', at=(x,y,z), scale=s, res=.3); W.add([box((0,.68,.108), .055,.055,.01,.01)], '#ffe9b8', at=(x,y,z), scale=s, res=.3); W.block(x, z, .2*s); W.clear(x-.22, x+.22, z-.22, z+.22)
def maple(x, z, s=1.0): W.tree(x, z, s)
def rails(p, q, w=.26, y=.0, sl=.3):   # straight track from p to q (zone-relative x,z)
    p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q-p); d = (q-p)/L; yaw = -math.degrees(math.atan2(d[1], d[0])); m = (p+q)/2
    W.box((m[0], y+.045, m[1]), (L, .09, w*3.4), '#cfc8bc', 'stone', rot=(0,yaw,0))
    for k in range(int(L/sl)): c = p+d*(k+.5)*sl; W.box((c[0], y+.105, c[1]), (.11, .035, w*2.7), '#a07a62', 'wood', rot=(0,yaw,0))
    for s in (-1, 1): c = m+np.array([-d[1], d[0]])*w*s; W.box((c[0], y+.15, c[1]), (L, .06, .045), '#8fa4b8', 'trim', rot=(0,yaw,0))
# ── a · ga tàu đồ chơi
W.zone('a')
W.room(.3, -.65, w=4.4, d=2.1, h=2.2, wall=('clapboard', '#fdf0d2'), floor=('deck', '#ffffff'), roof=('tiles', '#4f94a8'), rtype='gable', rh=3.3, side=.55, posts='#fffaf0', beam=RED, ridge='#35748a', back_window=[(-1.2, 1.35, .85, .75), (1.25, 1.35, .85, .75)])
zw = -2.71; W.sign('Ga Tàu Tí Hon', (.3, 2.36, -.22), 1.7, .36, bg='#c8584c', edge='#94403a'); W.curtain(-.9, 1.35, zw, .85, .75, '#f2b84c'); W.curtain(1.55, 1.35, zw, .85, .75, '#f2b84c')
W.clock(.3, 1.75, zw, .2); W.shelf(-1.55, -2.52, .6, .85, .24, 2, fill='boxes', col='#e8c898'); W.shelf(2.15, -2.52, .6, .85, .24, 2, fill='books', col='#e8c898'); W.rug(.3, -1.1, 2.6, .6, '#5a9cb4', '#fff2dc', '#e8806a')
W.picture(.3, 1.28, zw, .6, .36, 'hill'); W.hanglamp(-.9, 1.8, -1.6, '#e8806a', .35); W.hanglamp(1.5, 1.8, -1.6, '#e8806a', .35); W.bench(1.6, -2.25, 1.0, '#4a90b0'); W.table(.25, -1.35, 2.3, .72, .46, id='banTau', col='#e8c898', leg='#5a86a8')
W.lamp(-2.45, -.35, 1.9, '#3f7c98'); W.sign('Đường ray số 1', (3.55, .85, -.7), 1.15, .3, bg='#3f8494', edge='#2f6474', post=True)
# signal, trolley with suitcases, planters
W.cyl((3.0, 0, -1.6), .05, 2.2, '#fffaf0', res=.3); W.box((3.0, 2.2, -1.58), (.22, .5, .12), '#3c5a78'); W.ball((3.0, 2.33, -1.5), .065, '#e8604c', res=.3); W.ball((3.0, 2.1, -1.5), .065, '#7cd08a', res=.3); W.box((3.0, 1.65, -1.6), (.62, .1, .03), '#e8604c'); W.block(3.0, -1.6, .12)
W.box((-3.2, .26, -.95), (.95, .06, .5), '#c49464'); W.box((-3.35, .45, -.95), (.42, .32, .3), '#c8644c'); W.box((-2.95, .41, -.95), (.3, .24, .26), '#4a90b0'); W.box((-3.35, .68, -.95), (.34, .14, .24), '#f2c45c'); [W.cyl((-3.2+s*.36, .1, -.7), .1, .04, '#4a5a78', res=.3) for s in (-1,1)]; W.add([cyl((-3.2+s*.34, .1, z), (-3.2+s*.34, .1, z+.04), .1) for s in (-1,1) for z in (-1.2, -.74)], '#4a5a78', res=.35); W.block(-3.2, -.95, .5, .27)
W.house(-5.0, -2.8, w=2.8, d=2.6, wh=2.1, rh=3.7, wall=('clapboard', '#e8f0e4'), roof=('tiles', '#d87860')); W.window(-5.4, 1.2, -2.8, .7, .8, shutters=TEAL, flowers=True); W.door(-4.25, -2.8, .75, 1.6, '#3c80a6')
pt(W, -2.05, -.45, .2, .32, '#3f86a4', fl='#f2a04c'); pt(W, 2.75, -.45, .2, .32, '#3f86a4', fl='#f27a90'); W.fence(4.4, -1.6, 6.4, -1.6, 'picket'); shr(W, 5.2, -2.4, .45, fl='#ffd85a'); maple(4.6, -3.2, 1.05); maple(-6.6, -1.6, .85); shr(W, -4.1, -1.7, .4, fl='#f8c0d0')
# ── b · bờ suối và chòi thử
W.zone('b')
W.water(-5.2, -.75, -14, -1.6, y=-.16, shore=1.0)
for x, z, r in ((-4.9,-1.0,.24), (-3.9,-.92,.17), (-.55,-1.7,.3), (-.45,-2.5,.24), (-3.0,-2.9,.22), (-1.4,-3.8,.26), (-5.3,-2.2,.3)): W.rock(x, z, r)
for x, z in ((-4.4,-1.15), (-3.3,-1.05), (-.85,-1.2), (-5.4,-1.5)): reeds(W, x, z, 8, .55)
def col(P, n): return mix('#7a5a58', '#b08a70', ss(n[:,1]*.6+nz3(P*np.array([1,4,1]), 5)*.6, -.5, .8))
W.clay([([cap((0,-.1,0), (-.05,1.0,.02), .24,.18), cap((-.05,1.0,.02), (.12,2.3,0), .18,.13), cap((-.04,.95,.02), (-.7,1.28,.15), .10,.075), cap((-.7,1.28,.15), (-1.35,1.22,.22), .075,.05), cap((-1.35,1.22,.22), (-1.75,1.34,.22), .045,.02), cap((-.9,1.27,.17), (-1.2,1.55,.1), .04,.018)], col)], (-.15, 0, -2.75), 0, voxel=.03, tris=900, prof='wood'); W.trees.append((BX-.05, .05, -2.8, 1.05)); W.block(-.15, -2.75, .26); W.clear(-.45, .15, -3.0, -2.45)
for x, y, z in ((-1.85,1.36,-2.52), (-1.38,1.62,-2.62), (-1.0,1.40,-2.6), (-1.6,1.18,-2.5)): W.add([ell((x+q*.05, y+.03*q, z+.02), .05, .018, .035, (0, q*40, q*20)) for q in (-1,0,1)], '#f2864c', 'foliage', res=.3)
W.mark('canh', -1.62, 1.30, -2.5)
def bridge(x0, x1, z, w=.8, H=.55):   # small red arched bridge
    n = 11; X = np.linspace(x0, x1, n); Y = lambda x: .02+H*math.sin(math.pi*(x-x0)/(x1-x0))
    for a, b in zip(X[:-1], X[1:]): m = (a+b)/2; ang = math.degrees(math.atan2(Y(b)-Y(a), b-a)); W.box((m, (Y(a)+Y(b))/2, z), ((b-a)*1.04, .06, w), '#c89468', 'wood', rot=(0,0,ang))
    for s in (-1, 1):
        for a, b in zip(X[:-1], X[1:]): W.add(cyl((a, Y(a)+.42, z+s*w/2), (b, Y(b)+.42, z+s*w/2), .032), RED, res=.25)
        for x in X[::2]: W.cyl((x, Y(x), z+s*w/2), .036, .5, RED, res=.25); W.ball((x, Y(x)+.52, z+s*w/2), .05, '#f2c458', res=.22)
bridge(-5.4, -.9, -5.6, .9, .7)
W.room(2.75, -.65, w=3.5, d=2.2, h=2.2, wall=('plaster', '#fdf4e2'), floor=('deck', '#ffffff'), roof=('curvedtile', '#5a8ca4'), rtype='gable', rh=3.15, curve_=.5, side=.6, posts='#a8785c', beam='#4a7c94', ridge='#3f6c84')
zw = -2.81; W.sign('Chòi thử nghiệm', (2.75, 2.26, .02), 1.6, .34, bg='#4a7c94', edge='#35607a')
W.box((1.75, 1.4, zw+.02), (.95, .95, .03), '#fffaf0'); [W.box((1.75+k*.32, 1.4, zw+.045), (.035, .95, .03), '#a8785c') for k in (-1.5,-.5,.5,1.5)]; [W.box((1.75, 1.4+k*.32, zw+.045), (.99, .035, .03), '#a8785c') for k in (-1.5,-.5,.5,1.5)]
W.box((3.45, 1.5, zw+.02), (1.5, .85, .04), '#c89468'); W.box((3.45, 1.5, zw+.035), (1.4, .75, .03), '#f4faf6'); W.add([ell((3.2,1.62,zw+.06), .3,.09,.01), extr([(3.42,1.67), (3.92,1.6), (3.42,1.55)], .012, (0,0,zw+.06))], '#6fb0cc', res=.5); W.add([ell((3.1,1.32,zw+.06), .13,.07,.01), extr([(3.2,1.36), (3.55,1.31), (3.2,1.28)], .012, (0,0,zw+.06))], '#f2944c', res=.4); W.add(cap((2.95,1.45,zw+.06), (3.95,1.45,zw+.06), .006), '#a8b8c0', res=.3)
W.table(2.65, -1.75, 1.9, .6, .5, id='banThu', col='#d8ac7c', leg='#4a7c94'); W.shelf(4.2, -2.6, .55, 1.0, .26, 3, fill='boxes', col='#d8ac7c', y=.05); W.rug(2.7, -1.02, 2.2, .5, '#c86a5c', '#fff2dc', '#4a90a8'); W.hanglamp(2.75, 1.82, -1.5, '#f2b84c', .35); W.books(3.45, .55, -1.88, 3, .9, True); W.lantern(1.2, 1.85, -.5, .12, '#f27a6a'); W.lantern(4.3, 1.85, -.5, .12, '#f27a6a')
slantern(.6, -.95, 1.0); pt(W, 4.75, -.45, .2, .32, '#3f86a4', fl='#ffd85a'); bam(W, 5.5, -1.7, .8); maple(5.8, -3.4, 1.1); maple(-6.3, -2.6, 1.1); maple(-2.9, -7.6, 1.1); shr(W, -5.9, -.75, .4, fl='#f29eb6'); W.sign('Suối Bói Cá', (-4.6, .78, -.55), 1.05, .3, bg='#c49464', post=True)
W.house(1.6, -7.2, w=3.4, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#fbf2e0'), roof=('curvedtile', '#6c84a4'), curve_=.6, ridge='#4a6484', corner='#a8785c', trimcol='#a8785c'); W.window(.9, 1.2, -7.2, .8, .7, frame='#a8785c'); W.door(2.3, -7.2, .8, 1.55, '#3c80a6', frame='#a8785c')
# ── c · cửa hầm, đường ray, hiên nhà bà cụ
W.zone('c'); p0 = P0-np.array([CX, 0]); e = p0+D*11.6
rails(p0-D*.5, e, .30, .02); yaw = -math.degrees(AN)
def port(u, v, y): q = p0+D*u+NV*v; return (q[0], y, q[1])
CON = lambda P, n: mix('#b4bcc4', '#f2eee4', ss(n[:,1]*.5+n[:,2]*.4+n[:,0]*.4, -.3, .8))
# portal: ring of concrete blocks round a dark opening, wing walls
def pbox(u, v, y, s, c, rot=0, **k): x, yy, z = port(u, v, y); W.add(box((0,0,0), s[0]/2, s[1]/2, s[2]/2, .02, (rot, 0, 0)), c, 'stone', at=(x, yy, z), yaw=yaw, res=.3)
R = .98; cy = .78
for k in range(11): a = math.pi*(k+.5)/11; pbox(.12, math.cos(a)*(R+.13), cy+math.sin(a)*(R+.13), (.5, .27, .34), CON, -math.degrees(a)+90 if 0 else 90-math.degrees(a))
for s in (-1, 1): pbox(.12, s*(R+.13), .4, (.5, .82, .27), CON); pbox(-.02, s*(R+1.05), 1.1, (.3, 2.2, 1.75), '#d8d4c8'); pbox(.05, s*(R+1.05), 2.25, (.42, .14, 1.85), CON)
pbox(-.02, 0, 2.32, (.3, .55, 2.6), '#d8d4c8'); pbox(.05, 0, 2.66, (.42, .14, 4.0), CON)
x, y, z = port(-.10, 0, 0); W.add([cyl((-.02,cy,0), (.02,cy,0), R), box((0,cy/2,0), .02,cy/2,R,.0)], lambda P, n: mix('#3a4468', '#54649a', ss(P[:,1], .2, 1.7)), 'prop', at=(x,y,z), yaw=yaw, res=.5) 
x, y, z = port(.34, 0, 2.4); W.sign('Hầm Lá Đỏ', (-1.75, .72, -2.1), 1.0, .28, bg='#4a7c94', edge='#35607a', post=True)
q0 = port(2.6, 0, 0)
for u in (2.2, 5.0, 7.8, 10.6): # catenary poles
    x, _, z = port(u, -.95, 0); W.cyl((x, 0, z), .05, 2.35, '#8fa4b8', res=.3); a, b = port(u, -.95, 2.2), port(u, .1, 2.2); W.add([cyl(a, b, .022), cyl(port(u, -.95, 1.9), port(u, -.3, 2.2), .016)], '#8fa4b8', res=.2); W.block(x, z, .1)
W.add([cyl(port(-.2, 0, 1.98), port(11.4, 0, 1.98), .009), cyl(port(-.2, 0, 2.2), port(11.4, 0, 2.2), .007)], '#5a6a80', res=.2)
c = port(5.6, 0, 0); W.block(c[0], c[2], 5.9, .55, yaw=yaw)
for k in range(12): u = k*1.0; x, _, z = port(u, 0, 0); W.clear(x-.6, x+.6, z-.62, z+.62)
# grandmother's veranda
W.room(-3.95, -.55, w=2.5, d=1.6, h=2.0, wall=('plaster', '#fbf2dc'), floor=('deck', '#ffffff'), roof=('curvedtile', '#5a90a8'), rtype='gable', rh=2.85, curve_=.45, side=.7, posts='#4a7c94', beam='#4a7c94', ridge='#3f6c84', oh=.32)
zw = -2.11; W.box((-4.4, 1.25, zw+.02), (.9, .9, .03), '#fffaf0'); [W.box((-4.4+k*.3, 1.25, zw+.045), (.03, .9, .03), '#a8785c') for k in (-1.5,-.5,.5,1.5)]; [W.box((-4.4, 1.25+k*.3, zw+.045), (.94, .03, .03), '#a8785c') for k in (-1.5,-.5,.5,1.5)]
W.picture(-3.45, 1.35, zw, .5, .62, 'flower'); W.shelf(-3.1, -1.95, .45, .7, .22, 2, fill='pots', col='#d8ac7c', y=.05); W.lantern(-2.95, 1.7, -.42, .11, '#f27a6a'); W.rug(-3.95, -1.1, 1.7, .7, '#5a9cb4', '#fff2dc', '#f2a05c'); vz(W, -3.1, .75, -1.95, '#5a9cb4', '#f2944c', .8)
W.table(-3.5, -.98, .7, .42, .4, id='banTra', col='#a8705c', leg='#8a5648'); slantern(-2.35, -1.5, .95); slantern(3.9, -.75, .9); pt(W, -5.35, -.4, .19, .3, '#3f86a4', fl='#f27a90')
W.fence(4.6, -.72, 6.6, -.72, 'bamboo'); W.tree(5.6, -6.0, 1.25, 'pine'); W.tree(-.4, -7.4, 1.35, 'pine'); W.tree(2.8, -7.8, 1.3, 'pine'); brl(W, -5.55, -1.0, .22, .46, '#4a7c9c'); [W.add(lathe(curve([(0,0), (.13,0), (.19,.16), (.13,.32), (.09,.34), (0,.33)], 3), (x,0,z)), c, res=.4) for x, z, c in ((-2.55,-1.05,'#3f7ca0'), (-2.3,-.95,'#5a94b0'))]; W.block(-2.45, -1.0, .24); [W.mesh([(-5.05+.42*k,1.95,-.50), (-4.66+.42*k,1.95,-.50), (-4.66+.42*k,1.62,-.49), (-5.05+.42*k,1.62,-.49)], [(0,3,2,1)], '#3f6ca8', 'trim', flip_to=(0,0,1), bake=False) for k in range(5)]; [W.add([ring((-4.855+.42*k,1.79,-.485), .07, .012, axis='z', n=12)], '#f4f8ff', res=.35) for k in range(5)]
W.cyl((1.75, 0, -1.05), .045, 1.05, '#a8785c', res=.35); W.box((1.75, 1.08, -1.05), (.42, .05, .2), '#c89468'); W.mark('cocCu', 1.75, 1.105, -1.05); W.block(1.75, -1.05, .12)
maple(-6.4, -1.3, .95); maple(6.6, -4.9, 1.15); maple(4.0, -6.6, 1.2); maple(1.2, -8.4, 1.2); shr(W, 1.2, -1.3, .3, fl='#ffd85a') ; shr(W, 6.4, -1.4, .4, fl='#f29eb6')
for u, v, s in ((-1.6, 1.4, .62), (-2.4, -1.2, .7), (-3.6, .6, .8), (-1.9, -2.9, .66), (-3.2, 2.6, .7)): q = p0+D*u+NV*v; maple(q[0], q[1], s)
for u, v, r in ((.6, 2.5, .3), (.5, -2.4, .34), (1.1, 1.7, .2)): q = p0+D*u+NV*v; W.rock(q[0], q[1], r)
W.zone('all', 0); W.orchard(('round','pine'), n=9); forest_dry(W, 1.0, ('round','pine','round'))
# one far snow-topped cone above the hills
n = 26; V_ = [(6+math.cos(a)*r*1.0, y, -84+math.sin(a)*r*.4) for r, y in ((46,-6), (24,9), (9,20.5), (4.2,24)) for a in np.linspace(0, 6.283, n+1)[:-1]]; F_ = [(j*n+i, j*n+(i+1)%n, (j+1)*n+(i+1)%n, (j+1)*n+i) for j in range(3) for i in range(n)]+[tuple(3*n+i for i in range(n))]
W.mesh(V_, F_, lambda P, m: mix(mix('#a4b4dc', '#8ea2d2', ss(P[:,1], -4, 12)), '#f8fbff', ss(P[:,1]+np.sin(np.arctan2(P[:,2]+84, P[:,0]-6)*9)*2.0, 13, 16)), 'distant', bake=False, smooth_=True)
W.mountains('low', amp=1.5)
W.finish(bake='nobake' not in sys.argv)
