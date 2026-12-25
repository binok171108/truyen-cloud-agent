import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch16', zones=dict(a=-12.5, b=0, c=13), theme='city', seed=16, path='paving')
ROAD = '#c0d0e2'
def road(x0, x1, zc=None, cross=None):   # street behind the pavement, kerbs, dashes, zebra crossing, optional side street
    W.paving(x0, x1, -2.45, -.28, 'cobble', ROAD, .014)
    for z in (-.24, -2.5): W.box(((x0+x1)/2, .04, z), (x1-x0,.09,.1), '#f4efe4', 'stone')
    for x in np.arange(x0+.4, x1-.3, .8):
        if cross is None or abs(x-cross) > .75: W.mesh([(x-.2,.021,-1.34), (x+.2,.021,-1.34), (x+.2,.021,-1.4), (x-.2,.021,-1.4)], [(0,1,2,3)], '#fffaf0', 'stone', flip_to=(0,1,0))
    if cross is not None:
        for k in range(6): z = -.52-.35*k; W.mesh([(cross-.52,.023,z+.1), (cross+.52,.023,z+.1), (cross+.52,.023,z-.1), (cross-.52,.023,z-.1)], [(0,1,2,3)], '#fffdf6', 'stone', flip_to=(0,1,0))
def block_(x, z, w, h, wall, trim, floors=2, tex='brick', shop=None, col='#3c80a6', awn='#4a90a8', cornice='#f6ecd8', nw=3, d=2.4):   # flat-roofed city house with a shop below
    W.box((x, h/2, z-d/2), (w, h, d), wall, 'architecture', tex); W.box((x, h+.06, z-d/2), (w+.24,.16,d+.2), cornice, 'trim'); W.box((x, h-.16, z+.03), (w+.06,.08,.08), cornice, 'trim'); W.box((x, .2, z+.02), (w+.06,.4,.08), '#e8e0d0', 'stone')
    W.clear(x-w/2-.1, x+w/2+.1, z-d, z+.1); W.block(x, z-d/2, w/2+.05, d/2+.05); wy, wn = 1.93+(h-2.13)/2, (h-2.13)*.74
    for f in range(floors-1):
        for k in range(nw): W.window(x+(k-(nw-1)/2)*w/(nw+.35), wy, z, w/(nw+.35)*.55, wn, glow=(k+f) % 2 == 0)
    if shop: W.window(x-w*.15, .88, z, w*.44, .78); W.door(x+w*.29, z, w*.22, 1.32, col); W.awning(x-w*.13, 1.52, z+.03, w*.62, .4, awn, '#fffaf0', .17, 7); W.sign(shop, (x, 1.7, z+.07), min(1.5, w*.62), .26, bg=col, edge='#4c4a66')
def far_city(z=-50, n=30):   # pale rows of town houses behind the trees
    r = random.Random(9); W.x0 = 0
    for k in range(n):
        x = W.xmin-26+(W.xmax-W.xmin+52)*k/n+r.uniform(-.7,.7); w, h = r.uniform(2.4,4.2), r.uniform(4.5,9.5); c = ('#b8c8e4','#ccd6ec','#a8bcdc','#dcdff0')[k % 4]
        W.add(box((x,h/2-1,z-r.uniform(0,7)), w/2, h/2, 1.2, .02), lambda P, nn, c=c: mix(c, '#fff4d8', ss(np.sin(P[:,1]*5.2)*np.sin(P[:,0]*6), .55, .7)*.45), 'distant', bake=False)
        if k % 3 == 0: W.add(extr([(-w/2-.15,0), (w/2+.15,0), (0,w*.5)], 2.6, (x,h-1,z-3)), '#d8a8b0', 'distant', bake=False)
# ── a · khu phố đồ chơi
W.zone('a')
road(-6.2, 6.0, cross=.95)
def toy(x, z, w, h, wall, roof, door, win='#fff'):   # chubby toy house
    W.house(x, z, w=w, d=2.2, wh=h, rh=h+w*.52, wall=('plaster', wall), roof=('tiles', roof), ridge=roof, oh=.26); W.door(x-w*.2, z, w*.27, h*.62, door, arch=True); W.window(x+w*.22, h*.52, z, w*.26, h*.34, glow=True, flowers=True); W.add(cyl((x,h+w*.14,z+.02), (x,h+w*.14,z+.07), w*.1), '#fffaf0', 'trim', res=.5); W.add(cyl((x,h+w*.14,z+.06), (x,h+w*.14,z+.08), w*.075), '#8fd0ee', 'trim', res=.5)
toy(-4.6, -3.0, 2.0, 1.75, '#ffe0b8', '#f0887a', '#3c80a6'); toy(-2.35, -3.15, 1.9, 2.05, '#cfeee4', '#5fa8b8', '#e8785c'); toy(3.9, -3.1, 2.1, 1.85, '#f8d4dc', '#8a8cc8', '#458a88')
W.room(.85, -2.75, w=3.3, d=1.5, h=2.02, wall=('clapboard', '#fff2d4'), floor=('floortile', '#f6e4d0'), roof=('tiles', '#f2b04c'), side=.8, posts='#fffaf0', beam='#e8785c', back_window=[]); W.sign('Khu phố đồ chơi', (.85, 2.32, -2.27), 1.75, .32, bg='#e8785c', edge='#a84c3c')
W.shelf(-.2, -4.05, 1.05, 1.5, .28, 3, fill='boxes', col='#8cc4cc'); W.shelf(1.95, -4.05, 1.05, 1.5, .28, 3, fill='mix', col='#8cc4cc'); W.table(.85, -3.55, 1.0, .5, .55, col='#f0d8a8', leg='#4a8aa8'); W.picture(.88, 1.35, -4.2, .6, .5, 'star')
for k, (dx, c) in enumerate(((-.3,'#e8604c'), (0,'#4a9ac8'), (.3,'#f2b84c'))): W.box((.85+dx,.67,-3.5), (.24,.09,.13), c, r=.03); W.box((.85+dx-.02,.74,-3.5), (.13,.08,.12), '#e4f2f8', r=.02); W.add([cyl((.85+dx+s*.07,.62,-3.43), (.85+dx+s*.07,.62,-3.41), .03) for s in (-1,1)], '#4c4a66', res=.4)
for x, z in ((-1.35,-2.72), (2.72,-2.72)): W.add([lathe([(.13,0), (.12,.03), (.035,.36), (0,.37)], (x,.02,z)), box((x,.02,z), .15,.02,.15,.01)], lambda P, n: np.where((np.abs(P[:,1]-.2) < .045)[:,None], hexrgb('#fffaf0'), hexrgb('#f2844c')), res=.55); W.block(x, z, .16)
# slide and ball in the little park
W.add([box((5.55,.62,-3.3), .26,.03,.22,.01)] + [cap((5.55+s*.22,0,-3.3+q*.18), (5.55+s*.22,1.0,-3.3+q*.18), .025) for s in (-1,1) for q in (-1,1)], '#4a90b8', res=.4); W.mesh([(5.35,.64,-3.1), (5.75,.64,-3.1), (5.75,.06,-2.65), (5.35,.06,-2.65)], [(0,1,2,3)], '#f2b84c', flip_to=(0,1,.5)); [W.box((5.55+s*.21,.4,-2.87), (.03,.1,.76), '#e8785c', rot=(52,0,0)) for s in (-1,1)]; W.block(5.55, -3.05, .3, .5)
W.lamp(-3.5, -2.72, 1.9, '#4c84a8'); W.fence(-6.8, -2.9, -5.8, -2.9); W.tree(-6.3, -3.9, 1.0); W.bunting((-1.0, 1.98, -2.6), (2.6, 1.98, -2.6), 11, .2); pt(W, -.95, -2.72, .16, .26, '#4a88a6', fl='#ffd85a'); shr(W, 6.25, -3.4, .34, fl='#f29eb6')
# big building blocks, a hopping game on the pavement, a balloon bunch
for x, y, z, c, a_ in ((-3.55,.17,-2.8,'#e8785c',12), (-3.2,.17,-2.78,'#4a9ac8',-10), (-3.38,.49,-2.8,'#f2c04c',24)): W.add(box((0,0,0), .155,.155,.155,.03), c, at=(x,y+.03,z), yaw=a_)
for k, c in enumerate(('#f8b4a4','#ffe08a','#a8dcc4','#f8b4a4','#9cc8ec')): W.mesh([(-3.0+.36*k-.16,.026,.02), (-3.0+.36*k+.16,.026,.02), (-3.0+.36*k+.16,.026,-.2), (-3.0+.36*k-.16,.026,-.2)], [(0,1,2,3)], c, 'stone', flip_to=(0,1,0))
for x, y, c in ((2.35,1.5,'#f27a6a'), (2.52,1.68,'#5aa4c8'), (2.2,1.72,'#ffd45c')): W.add(ell((x,y,-2.62), .11,.135,.11), c, res=.5); W.add(cap((x,y-.13,-2.62), (2.36,.62,-2.66), .005), '#fffaf0', res=.2)
# ── b · ngã tư Detroit năm 1920
W.zone('b')
road(-6.6, 6.4, cross=2.1); [W.box((-.1, .024, z), (13.0,.012,.03), '#8ea4bc', 'stone') for z in (-2.05, -1.72)]
block_(-4.6, -3.2, 3.0, 3.05, '#f0b8a0', None, 2, 'brick', 'Tiệm bánh mì', '#3c80a6', '#f27a6a'); block_(-1.55, -3.3, 2.7, 2.8, '#fff0d4', None, 2, 'plaster', 'Tiệm mũ', '#b8544c', '#4a90a8'); block_(4.55, -3.2, 3.1, 2.95, '#cfe4ec', None, 2, 'plaster', 'Nhà hát nhỏ', '#458a88', '#f2b84c')
# side street running away between the houses
W.paving(.35, 2.6, -13, -2.5, 'cobble', ROAD, .016); [W.box((x, .04, -7.6), (.1,.09,10.1), '#f4efe4', 'stone') for x in (.33, 2.62)]; W.house(-.2-1.2, -7.6, w=2.4, d=2.4, wh=2.4, rh=3.6, wall=('plaster', '#f6dcc4'), roof=('slate', '#8c9cc0')); W.house(4.2, -7.6, w=2.6, d=2.4, wh=2.4, rh=3.6, wall=('plaster', '#dcecd8'), roof=('slate', '#c88a80'))
# signal tower with a little cabin for the policeman
tx, tz = -3.05, -2.78
W.add([cap((tx+a*.3,0,tz+b*.2), (tx+a*.2,1.5,tz+b*.14), .035) for a in (-1,1) for b in (-1,1)] + [cap((tx-.27,.5,tz+.19), (tx+.24,1.1,tz+.16), .02), cap((tx+.27,.5,tz+.19), (tx-.24,1.1,tz+.16), .02)], '#4a7c9c', res=.4); W.box((tx,1.55,tz), (.8,.08,.62), '#4a7c9c'); W.box((tx,1.82,tz), (.68,.46,.5), '#f2dca8'); W.box((tx,2.2,tz), (.62,.32,.44), '#a8dcf0'); [W.box((tx+s*.31,2.2,tz+.22), (.05,.34,.05), '#f2dca8') for s in (-1,0,1)]; W.box((tx,2.42,tz), (.86,.09,.68), '#4a7c9c'); W.block(tx, tz, .34, .26)
for k, c in enumerate(('#e8604c','#f2b84c','#5ab878')): W.cyl((tx-.2+.2*k,2.46,tz), .055, .1, '#4c5a78', res=.45); W.ball((tx-.2+.2*k,2.6,tz), .068, c, res=.45)
W.lamp(3.15, -2.72, 2.0, '#4c6484'); W.barrel(-6.2, -2.8, .2, .42, '#5a9ab4') if False else brl(W, -6.35, -2.8, .2, .42, '#5a9ab4'); pt(W, -.05, -2.76, .18, .3, '#4a88a6', fl='#ffd85a'); pt(W, 2.95, -2.98, .16, .26, '#4a88a6', fl='#f29eb6'); W.bench(-1.55, -2.85, 1.1); W.crate(5.9, -2.75, .34)
# fruit stand, letter box and posters
W.box((-4.95, .42, -2.8), (1.25,.06,.4), '#c49464'); W.box((-4.95, .2, -2.84), (1.15,.4,.28), '#5a9ab0'); W.block(-4.95, -2.82, .62, .22)
for k, c in enumerate(('#e8604c','#f2a04c','#8cc054','#ffd45c')): W.box((-5.4+.3*k, .49, -2.8), (.27,.09,.34), '#e2b880'); [W.ball((-5.4+.3*k+dx, .56, -2.8+dz), .055, c, res=.35) for dx, dz in ((-.06,-.08),(.06,-.08),(-.06,.05),(.06,.05),(0,-.02))]
W.box((3.55,.45,-2.78), (.3,.5,.26), '#4a7cb0', r=.04); W.add(cyl((3.55,.68,-2.91), (3.55,.68,-2.65), .15), '#4a7cb0', res=.55); W.box((3.55,.1,-2.78), (.1,.24,.1), '#3a5c80'); W.box((3.55,.66,-2.64), (.18,.03,.02), '#fff4dc'); W.block(3.55, -2.78, .17)
for x, y, c, d in ((5.7,.85,'#ffd87a','#e8604c'), (5.35,.8,'#a8dcc4','#4a7cb0')): W.box((x,y,-3.17), (.28,.4,.02), c); W.add(ell((x,y+.05,-3.155), .08,.08,.01), d, res=.45); W.box((x,y-.12,-3.155), (.18,.03,.01), d)
W.add([cyl((-.62,.0,-2.76), (-.62,.32,-2.76), .1,.085), ell((-.62,.36,-2.76), .1,.08,.1), cyl((-.75,.2,-2.76), (-.49,.2,-2.76), .04)], '#e8604c', res=.45)   # hydrant
# ── c · góc phố Cleveland năm 1923
W.zone('c')
road(-6.4, 6.6, cross=-1.55)
block_(-4.75, -3.2, 2.9, 2.75, '#fbe6c4', None, 2, 'plaster', 'Tiệm may', '#458a88', '#e8789a'); block_(1.3, -3.25, 3.2, 3.0, '#f4c4ac', None, 2, 'brick', 'Tiệm kem', '#3c80a6', '#5fb0a0', nw=4); block_(4.75, -3.3, 2.7, 2.75, '#dce8f4', None, 2, 'plaster', 'Tiệm hoa', '#b8544c', '#f2b84c')
# small square with a clock tower between the houses
W.paving(-3.2, -.45, -6.6, -2.5, 'paving', '#efe4d4', .016); W.box((-1.85, 1.35, -5.6), (1.15,2.7,1.15), '#fff0d8', 'architecture', 'plaster'); W.box((-1.85, 2.76, -5.6), (1.35,.14,1.35), '#4a90a0', 'trim'); W.box((-1.85, 3.2, -5.6), (1.0,.8,1.0), '#fff0d8', 'architecture', 'plaster'); W.add(extr([(-.68,0), (.68,0), (0,.95)], 1.36, (-1.85,3.6,-5.6)), '#5a94b4', 'roof', 'slate'); W.clock(-1.85, 3.2, -5.09, .32, '#e8a04c'); W.door(-1.85, -5.02, .6, 1.35, '#3c80a6', arch=True); W.block(-1.85, -5.6, .6, .6)
W.bench(-2.65, -3.6, 1.0, yaw=0); W.tree(-.75, -4.3, .82); W.lamp(-3.05, -2.75, 2.0, '#4c6484'); W.lamp(3.1, -2.75, 2.0, '#4c6484')
W.box((4.3, .42, -2.72), (1.5,.07,.36), '#c49464'); W.box((4.3, .2, -2.74), (1.4,.4,.28), '#5a9ab0'); [pt(W, 3.75+.36*k, -2.72, .1, .15, ('#4a88a6','#e8a05c')[k % 2], fl=('#f27a8a','#ffd85a','#f0a8d0','#fff0dc')[k], y=.46) for k in range(4)]; W.block(4.3, -2.74, .75, .2)
W.table(.55, -2.8, .5, .5, .5, round_=True, col='#fffaf0', leg='#4a8aa8'); W.chair(.12, -2.8, 80, '#e8785c', .85); W.chair(.98, -2.8, -80, '#e8785c', .85); W.vase(.55, .5, -2.8, '#7ab8c8', '#f28aa4', .9); W.crate(-5.9, -2.75, .36); pt(W, -3.35, -2.98, .16, .26, '#4a88a6', fl='#ffd85a'); W.tree(6.9, -3.6, 1.1)
# ice-cream sign, a letter box and a poster pillar
W.add(extr([(-.1,.3), (.1,.3), (0,-.06)], .06, (2.35,1.02,-2.95)), '#e8b060', res=.5); W.add([ball((2.35,1.38,-2.95), .115)], '#f8b4c4', res=.55); W.add([ball((2.35,1.5,-2.95), .085)], '#fff4dc', res=.5); W.ball((2.35,1.6,-2.95), .035, '#e8483c', res=.4); W.cyl((2.35,.02,-2.95), .025, .95, '#8e6656', res=.4); W.block(2.35, -2.95, .1)
W.cyl((-3.6,.02,-2.85), .2, 1.25, '#f6ecd4', res=.6); W.cyl((-3.6,1.27,-2.85), .25, .07, '#458a88', res=.6); W.add(lathe([(.22,0), (.06,.16), (0,.18)], (-3.6,1.34,-2.85)), '#5fb0a0', res=.6); W.cyl((-3.6,.02,-2.85), .23, .1, '#458a88', res=.6); W.box((-3.6,.85,-2.655), (.24,.4,.02), '#f2b84c'); W.add(ell((-3.6,.92,-2.64), .07,.07,.01), '#e8604c', res=.45); W.block(-3.6, -2.85, .24)
W.bunting((-.2, 2.1, -3.05), (2.85, 2.1, -3.05), 10, .15)
W.zone('all', 0); W.orchard(n=6); W.forest(density=.8); far_city(); W.mountains('low')
W.finish(bake='nobake' not in sys.argv)
