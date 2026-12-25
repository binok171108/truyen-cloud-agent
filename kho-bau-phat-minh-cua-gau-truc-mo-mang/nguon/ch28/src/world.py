import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch28', zones=dict(a=-12.5, b=0, c=12.5), theme='lavender', seed=28, path='paving')
GOLDC = '#e8b84c'; TEAL = '#458a98'
def cypress(x, z, s=1.0): cyp(W, x, z, s)
def lavrow(x0, x1, z, n=None):   # a clipped row of lavender
    n = n or int((x1-x0)/.42)
    for k in range(n): x = x0+(x1-x0)*(k+.5)/n; y = W.h(W.x0+x, z); W.add(ell((x, y+.13, z), .23, .17, .2), lambda P, m: mix('#5a8a68', '#9cc078', ss(m[:,1], -.3, .9)), 'foliage', res=.16); W.add([ell((x+q*.13, y+.33+.03*(q%2), z+.05*(q%2)), .035, .10, .035) for q in (-1,0,1)], '#9a7ad0', 'foliage', res=.14)
    W.clear(x0-.1, x1+.1, z-.2, z+.2)
def arch(x, z, w, h, depth, col, tex=None, t=.16, n=9, prof='architecture'):   # rounded opening: two piers and a half ring
    r = w/2; W.box((x-r-t/2, (h-r)/2, z), (t, h-r, depth), col, prof, tex); W.box((x+r+t/2, (h-r)/2, z), (t, h-r, depth), col, prof, tex)
    pts = [(math.cos(a), math.sin(a)) for a in np.linspace(0, math.pi, n)]; prims = [extr([(x+a[0]*r, h-r+a[1]*r), (x+a[0]*(r+t), h-r+a[1]*(r+t)), (x+b[0]*(r+t), h-r+b[1]*(r+t)), (x+b[0]*r, h-r+b[1]*r)], depth, (0,0,z)) for a, b in zip(pts[:-1], pts[1:])]; W.add(prims, col, prof, res=.4)
# ── a · sân hòa nhạc trong vườn: sân khấu vỏ sò
W.zone('a')
W.cyl((.4, 0, -1.9), 2.35, .14, '#f4e8d4', prof='wood', res=1.0); W.cyl((.4, .135, -1.9), 2.25, .02, '#d8a878', prof='wood', res=1.0); W.deck(-1.55, 2.35, -3.4, -.05, .155); W.clear(-2.0, 2.8, -4.2, .35); W.cyl((.4, 0, -1.9), 2.55, .07, '#e8dcc8', prof='stone', res=1.0)
for k, (c, r, z) in enumerate((('#f29a8a', 2.25, -1.55), ('#fbd08a', 1.98, -1.95), ('#fff2d8', 1.72, -2.35), ('#a8dcd4', 1.46, -2.75), ('#7ab8d8', 1.20, -3.1))):   # shell rings, each one smaller and further back
    n = 18; pts = [(math.cos(a), math.sin(a)*.98) for a in np.linspace(-.12, math.pi+.12, n)]; r2 = r-.36; V_ = []; F_ = []
    for i, (a, b) in enumerate(pts): V_ += [(.4+a*r, .30+b*r, z), (.4+a*r2, .30+b*r2, z-.42), (.4+a*r, .30+b*r, z-.12)]
    for i in range(n-1): q = i*3; F_ += [(q, q+1, q+4, q+3)]
    W.mesh(V_, F_, c, 'trim', smooth_=True, flip_to=(0,-.2,1)); W.mesh([(v[0], v[1], v[2]-.02) for v in V_], [f[::-1] for f in F_], mix(c, '#8a7aa0', .3)[0].tolist() and (lambda P, m, c=c: np.tile(np.asarray(mix(c, '#8a7aa0', .3)).reshape(-1,3)[:1], (len(P),1))), 'trim', smooth_=True, bake=False)
    W.add([ell((.4+a*r, .30+b*r, z), .07, .07, .06) for a, b in pts[1::2]], '#fffaf0', 'trim', res=.2)
W.mesh([(.4+math.cos(a)*.86, .28+math.sin(a)*.84, -3.45) for a in np.linspace(0, math.pi, 15)]+[(.4-.86, .1, -3.45), (.4+.86, .1, -3.45)], [tuple(range(17))], '#4a7ca8', 'trim', flip_to=(0,0,1)); W.add([extr(star(.30, .14, 5), .05, (.4, .82, -3.40))], '#ffd86a', res=.5)
W.block(-1.75, -2.0, .18, .8); W.block(2.55, -2.0, .18, .8); W.block(.4, -3.3, 1.4, .3)
W.table(.95, -1.35, 1.0, .56, .17, id='banDan', col='#f8e4c4', leg='#5a9ab4'); W.rug(.6, -1.0, 2.2, .9, '#8a74b8', '#fff2dc', '#f2a05c', y=.155)
for x, z in ((-.75, -1.9), (1.95, -2.0)): W.add([cap((x,.16,z), (x,.75,z), .018), cap((x-.14,.17,z), (x+.14,.17,z), .015), box((x,.86,z), .16,.12,.012,.008,(-18,0,0))], '#4a7c94', res=.35); W.box((x, .875, z+.02), (.26, .19, .01), '#fffaf0', rot=(-18,0,0)); W.block(x, z, .12)
for x, c in ((-3.2, '#5a86ba'), (-2.45, '#e8806a')): W.chair(x, -.95, 60 if x < 0 else -60, c)
W.sign('Sân Khấu Vỏ Sò', (-3.55, .95, -1.55), 1.35, .34, bg='#7a68a8', edge='#5c4c88', post=True); W.bunting((-4.6, 2.2, -1.3), (-1.75, 2.35, -1.45), 10, .25); W.bunting((2.55, 2.35, -1.45), (5.0, 2.2, -1.3), 9, .25); [W.cyl((x, 0, -1.3), .04, 2.25, '#fffaf0', res=.3) for x in (-4.6, 5.0)]; W.block(-4.6, -1.3, .1); W.block(5.0, -1.3, .1)
W.lamp(3.35, -.6, 1.9, '#7a68a8'); W.bench(4.1, -1.0, 1.1, '#4a90b0')
for z in (-3.6, -4.5, -5.5): lavrow(3.3, 6.2, z, 6); lavrow(-6.4, -2.9, z, 7)
lavrow(-6.4, -4.8, -2.4, 4); cypress(-6.7, -3.2, .9); cypress(6.6, -3.0, .95); cypress(-3.4, -6.8, 1.0); cypress(4.8, -7.2, 1.05)
pt(W, 2.95, -.75, .2, .32, '#3f86a4', fl='#f27a90'); pt(W, -2.0, -.45, .2, .32, '#3f86a4', fl='#ffd85a')
W.house(-1.2, -9.5, w=4.6, d=3.4, wh=2.4, rh=3.8, axis='x', wall=('plaster', '#ffe4c0'), roof=('curvedtile', '#e88a68')); [W.window(x, 1.4, -9.5, .7, .9, shutters=TEAL) for x in (-2.6, .2)]; W.door(-1.2, -9.5, .9, 1.8, '#3c80a6', arch=True)
# ── b · xưởng đàn ở Florence, khoảng năm 1700
W.zone('b')
W.room(.1, -.35, w=5.5, d=2.9, h=2.35, wall=('plaster', '#ffecc8'), floor=('floortile', '#f0d0b0'), roof=('curvedtile', '#e8916c'), rtype='gable', rh=3.55, side=.6, posts='#f6ead6', beam='#4a8494', ridge='#c0684c', back_window=[(-1.75, 1.45, .8, .95)])
zw = -3.21; W.sign('Xưởng Đàn Florence', (.1, 2.52, .08), 2.0, .34, bg='#4a8494', edge='#35606e')
W.curtain(-1.65, 1.45, zw, .8, .95, '#f2b84c'); W.table(-1.45, -1.55, 1.5, .62, .52, id='banTho', col='#d8a874', leg='#4a8494'); W.table(1.6, -1.5, 1.35, .6, .52, id='banBua', col='#d8a874', leg='#4a8494'); W.block(.05, -2.3, .52, .72); W.shelf(2.45, -3.02, .7, 1.55, .28, 4, fill='mix', col='#c89868', y=.05)
# tool wall: saws, planes, clamps, templates of a wing shape
W.box((.45, 1.62, zw), (1.75, .95, .04), '#c89468'); W.box((.45, 1.62, zw+.012), (1.65, .85, .03), '#f0d8b0')
W.add([extr([(-.02,1.92), (.42,1.86), (.42,1.80), (-.02,1.76)], .012, (0,0,zw+.05))], '#b8c8d4', res=.4); W.add(box((-.10,1.84,zw+.05), .075,.075,.014,.03), '#a8644c', res=.4); W.add([cap((.60,1.72,zw+.05), (.60,1.98,zw+.05), .016), box((.60,2.0,zw+.05), .07,.03,.025,.01)], '#8a6656', res=.35); W.add([cap((.78+.12*k,1.78,zw+.05), (.78+.12*k,1.98,zw+.05), .012-.002*k) for k in range(3)], '#5a7c98', res=.3); W.add([ell((.78+.12*k,2.0,zw+.05), .02,.035,.02) for k in range(3)], '#e8a04c', res=.3)
W.add([extr([(-.2,1.25), (.55,1.25), (.55,1.33), (.25,1.42), (-.02,1.62), (-.2,1.62)], .02, (0,0,zw+.05))], '#e8c088', res=.5); W.add([ring((.95,1.42,zw+.05), .11,.012,axis='z',n=14), ring((1.13,1.42,zw+.05), .07,.010,axis='z',n=12)], GOLDC, res=.4)
W.wallshelf(1.62, 1.35, zw, .75, 'jars', '#c89468'); W.picture(1.62, 1.95, zw, .5, .42, 'flower')
# unfinished wing cases and boards leaning, sawhorse, wood shavings, glue pot
W.add([extr([(-.42,0), (.42,0), (.42,.22), (.12,.62), (-.12,1.15), (-.42,1.15)], .07, (0,0,0), (-10,0,0))], wood('#dcae78','#a87a58',30,1), 'prop', at=(2.35, .05, -2.35), res=.5); W.block(2.35, -2.45, .42, .15)
W.add([box((-.13+.09*k,.62,-.02*k), .035,.62,.012,.005,(-9,0,3-3*k)) for k in range(4)], lambda P, n: mix('#e8c08c','#c08a5c', ss(np.sin(P[:,0]*40), -.5, .8)), at=(-2.35, .05, -3.0), res=.3)
W.add([lathe([(0,0), (.05,0), (.06,.08), (.05,.085), (0,.07)], (-2.0,.57,-1.7)), cap((-2.0,.64,-1.7), (-1.95,.79,-1.72), .008)], '#7a5a58', res=.35); W.add([ell((x,.062,z), .05,.018,.035,(0,x*90,0)) for x, z in ((-1.9,-.95), (-1.6,-1.05), (-1.2,-.92), (-2.1,-1.15), (-.95,-1.05), (-1.4,-.8))], '#f4d8a4', res=.3)
W.add([lathe([(0,0), (.035,0), (.045,.10), (.036,.105), (0,.09)], (-.85,.57,-1.75))], '#5a9cb4', res=.35); W.add([cap((-.85+.02*q,.66,-1.75), (-.85+.05*q,.90-.02*abs(q),-1.77), .010,.004) for q in (-2,-1,0,1,2)], '#fffaf0', res=.3)
W.hanglamp(-.6, 1.9, -1.4, '#5a9cb4', .4); W.lantern(-2.45, 1.9, -.2, .12, '#f2b84c'); W.lantern(2.65, 1.9, -.2, .12, '#f2b84c'); W.crate(-2.35, -2.2, .4, y=.05, col='#d8a874')
pt(W, -3.1, -.6, .21, .34, '#3f86a4', fl='#f27a90'); pt(W, 3.3, -.6, .21, .34, '#3f86a4', fl='#ffd85a'); brl(W, 3.35, -1.35, .21, .46, '#b88a5e'); W.crate(3.9, -1.0, .42, col='#d8a874'); W.sack(4.3, -1.35, .3)
W.house(-5.0, -2.9, w=3.0, d=2.8, wh=2.5, rh=3.8, axis='x', wall=('plaster', '#f8c8a0'), roof=('curvedtile', '#e08a68')); W.window(-5.6, 1.4, -2.9, .7, .9, shutters='#3c80a6', flowers=True); W.door(-4.4, -2.9, .85, 1.75, '#458a88', arch=True)
W.house(5.5, -3.4, w=3.0, d=2.8, wh=2.6, rh=3.9, axis='x', wall=('plaster', '#f4d8b8'), roof=('curvedtile', '#d8806a')); W.window(5.0, 1.5, -3.4, .7, .9, shutters='#458a88', flowers=True); W.window(6.2, 1.5, -3.4, .7, .9, shutters='#458a88')
cypress(4.7, -1.75, .62); cypress(-6.7, -1.7, .7)
# far town with a big ribbed dome
def far(x, z, w, h, c, r): W.box((x, h/2-1, z), (w, h, 3), c, 'distant', bake=False); W.add(extr([(-w/2-.2,0), (w/2+.2,0), (0,w*.28)], 3.3, (x, h-1, z)), r, 'distant', bake=False)
rr_ = random.Random(9)
for k in range(13): x = -13+k*2.15; far(x, -40-(k%3)*2, rr_.uniform(2,3), rr_.uniform(3.6,6.2), rr_.choice(('#ecd4bc','#e4c8b4','#f0dcc4')), rr_.choice(('#d8907c','#d09078','#dc9c84')))
W.cyl((3.5, 2.0, -46), 3.3, 4.6, '#f2e4d4', prof='distant', res=.9, bake=False); W.add(ell((3.5, 6.6, -46), 3.5, 4.3, 3.5), lambda P, n: mix('#d07c68', '#f0a48c', ss(np.sin(np.arctan2(P[:,2]+46, P[:,0]-3.5)*8)*.4+n[:,0]*-.4+n[:,1]*.5, -.6, .8)), 'distant', res=1.0, bake=False); W.add([cyl((3.5,10.6,-46), (3.5,12.0,-46), .5), cyl((3.5,12.0,-46), (3.5,13.0,-46), .55, .05)], '#fff4e4', 'distant', res=.5, bake=False); W.box((-2.2, 5.0, -44), (1.7, 11, 1.7), '#f4e4d0', 'distant', bake=False); W.add(cyl((-2.2,10.5,-44), (-2.2,12.4,-44), 1.25,.05,n=4), '#d8907c', 'distant', res=.4, bake=False)
# ── c · phòng khách cung điện
W.zone('c')
W.room(.1, -.3, w=6.0, d=3.0, h=2.4, wall=('plaster', '#dcecdf'), floor=('floortile', '#ffffff'), roof=('slate', '#8cb0c4'), rtype='flat', side=.62, posts='#fffaf0', beam=GOLDC, back_window=[(-2.0, 1.4, .85, 1.25), (2.2, 1.4, .85, 1.25)])
zw = -3.26; W.sign('Phòng Nhạc Cung Điện', (.1, 2.72, .05), 2.2, .34, bg='#a85c74', fg='#ffe9b0', edge='#e8b84c')
for x in (-2.88, 3.08): W.cyl((x, 0, -.3), .16, .14, '#fff4dc', res=.45); W.cyl((x, .1, -.3), .115, 2.15, '#fffaf0', res=.5); W.cyl((x, 2.18, -.3), .17, .14, GOLDC, res=.45)
W.curtain(-1.9, 1.4, zw, .9, 1.25, '#c86a84', '#ffe08a'); W.curtain(2.3, 1.4, zw, .9, 1.25, '#c86a84', '#ffe08a')
for x, y, w, h, k in ((-.75, 1.62, .62, .8, 'flower'), (.1, 1.72, .7, .62, 'hill'), (.95, 1.62, .62, .8, 'fruit')): W.picture(x, y, zw, w, h, k, GOLDC)
for k in range(5): W.box((-1.0+.55*k+0*k, .42, zw+.012), (.46, .5, .02), '#f4f8f0'); W.box((-1.0+.55*k, .42, zw+.02), (.38, .42, .02), '#c4dcd0')
W.box((.1, .82, zw+.03), (5.9, .05, .06), GOLDC, 'trim'); W.rug(.15, -1.35, 3.6, 1.5, '#b85c74', '#ffe9c0', '#4a7c98')
# chandelier
W.add([cap((.15,2.35,-1.5), (.15,1.98,-1.5), .014), ring((.15,1.92,-1.5), .36,.022,n=22), ell((.15,1.92,-1.5), .05,.08,.05)] + [cap((.15,1.92,-1.5), (.15+math.cos(a)*.36,1.92,-1.5+math.sin(a)*.36), .012) for a in np.linspace(0,6.283,6,endpoint=False)], GOLDC, res=.35); W.add([cyl((.15+math.cos(a)*.36,1.93,-1.5+math.sin(a)*.36), (.15+math.cos(a)*.36,2.05,-1.5+math.sin(a)*.36), .02) for a in np.linspace(0,6.283,8,endpoint=False)], '#fffaf0', res=.3); W.add([ell((.15+math.cos(a)*.36,2.09,-1.5+math.sin(a)*.36), .024,.045,.024) for a in np.linspace(0,6.283,8,endpoint=False)], '#ffe28a', 'glow', res=.3); W.add([ell((.15+math.cos(a)*.36,2.09,-1.5+math.sin(a)*.36), .020,.04,.020) for a in np.linspace(0,6.283,8,endpoint=False)], '#fff0b8', res=.25)
for x, yw in ((-2.35, 60), (2.6, -60)):   # gilded armchairs
    W.add([box((0,.36,0), .24,.05,.22,.03), box((0,.70,-.2), .21,.24,.035,.06)], '#5a86ba', at=(x,.05,-2.3), yaw=yw, res=.5); W.add([box((s*.22,.18,b*.18), .025,.18,.025,.008) for s in (-1,1) for b in (-1,1)] + [cap((s*.25,.55,-.18), (s*.25,.55,.18), .025) for s in (-1,1)] + [ell((0,.97,-.2), .1,.05,.04)], GOLDC, at=(x,.05,-2.3), yaw=yw, res=.35); W.block(x, -2.3, .26)
W.cyl((-2.55, .05, -1.35), .035, .6, GOLDC, res=.3); W.cyl((-2.55, .65, -1.35), .2, .03, '#fffaf0', res=.4); vz(W, -2.55, .68, -1.35, '#5a9cb4', '#f28aa4', 1.25); W.block(-2.55, -1.35, .16)
W.block(-1.15, -2.2, .52, .72); W.block(.85, -1.85, .52, .72)
# terrace, clipped trees, fountain, garden wall
for x in (-3.6, 3.85): W.cyl((x, 0, -.75), .22, .3, '#e8e0d0', prof='stone', res=.45); W.add([cap((x,.3,-.75), (x,.75,-.75), .035)], '#8a6656', res=.3); W.add([ell((x,.98,-.75), .3,.3,.3), ell((x,1.42,-.75), .2,.2,.2)], lambda P, n: mix('#2f7e5c', '#8cc870', ss(n[:,1]+nz3(P,7)*.4, -.4, .9)), 'foliage', res=.45); W.block(x, -.75, .25)
W.cyl((5.2, 0, -1.9), .75, .24, '#f0e8d8', prof='stone', res=.6); W.cyl((5.2, .235, -1.9), .64, .02, '#8fd4ee', res=.6); W.cyl((5.2, .2, -1.9), .09, .5, '#f0e8d8', prof='stone', res=.4); W.cyl((5.2, .68, -1.9), .32, .06, '#f0e8d8', r2=.36, prof='stone', res=.45); W.add([tube([(5.2,.78,-1.9), (5.2+math.cos(a)*.16,1.02,-1.9+math.sin(a)*.16), (5.2+math.cos(a)*.34,.76,-1.9+math.sin(a)*.34)], .016) for a in np.linspace(0,6.283,6,endpoint=False)], '#c8ecfa', res=.3); W.block(5.2, -1.9, .78); W.clear(4.4, 6.0, -2.7, -1.1)
W.fence(4.4, -3.4, 7.0, -3.4, 'hedge'); W.fence(-6.4, -2.6, -3.9, -2.6, 'hedge'); lavrow(4.3, 6.6, -.72, 5); lavrow(-6.4, -4.1, -.72, 5); cypress(-4.7, -4.0, .95); cypress(6.7, -4.6, 1.0); cypress(4.4, -5.6, 1.1)
W.zone('all', 0); W.orchard(n=6); forest_dry(W, .85, ('round','round','cypress')); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
