import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch04', zones=dict(a=-12.5, b=0, c=12.5), theme='olive', seed=4, path='paving', theme_over=dict(leaf=['#55907e', '#83b08c', '#b0cf9c', '#dbe8b8'], ground=['#9cc05a', '#bcd872', '#80ac50'], far=['#90b46c', '#bcd488'])); W_init(W)
CR, BL, TE, CO, YE, TER = '#fff4dc', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#ee9070'
OLV = ('#7a9c4c', '#5c7c54', '#8c6c94')
def amphora(x, z, s=1.0, c='#e09a74', b='#fff0d8', y=None):   # vò gốm hai quai
    y = W._floor(x, z) if y is None else y; W.add(lathe([(.05*s,0),(.08*s,.02*s),(.17*s,.24*s),(.18*s,.34*s),(.12*s,.47*s),(.06*s,.53*s),(.06*s,.62*s),(.09*s,.65*s),(0,.64*s)], (x,y,z), n=16), lambda P, n: np.where(((P[:,1]-y > .26*s) & (P[:,1]-y < .35*s))[:,None], hexrgb(b), hexrgb(c)), res=.6)
    W.add([tube([(x+q*.06*s,y+.60*s,z), (x+q*.17*s,y+.58*s,z), (x+q*.155*s,y+.43*s,z)], .017*s) for q in (-1,1)], c, res=.3); W.clear(x-.15*s, x+.15*s, z-.15*s, z+.15*s); y < .3 and W.block(x, z, .17*s)
def olivepot(x, z, s=1.0): pt(W, x, z, .2*s, .3*s, '#e09470', plant='#a8c890', dark='#5c9078')
def cruet(x, y, z, c, h=.24, r=.045): W.add(lathe([(0,0),(r,0),(r*1.05,h*.5),(r*.4,h*.75),(r*.45,h),(0,h)], (x,y,z), n=12), c, res=.6); W.add([cyl((x,y+h,z), (x,y+h*1.12,z), r*.42)], '#b8845c', res=.35)
def twig(x, y, z, s=1.0, yaw=0):   # cành ô liu
    a = math.radians(yaw); d = lambda t, q=0: (x+math.cos(a)*t*s, y+.03*math.sin(t*4)*s+q*s, z); W.add([cap(d(-.2), d(.2), .008*s)], '#8a6a5c', res=.25); W.add([ell(d(t, .035*q), .055*s, .018*s, .02*s, (0, 0, q*38)) for t in (-.16, -.05, .06, .17) for q in (-1, 1)], '#8fb486', 'foliage', res=.36); W.add([ell(d(t, -.055), .022*s, .028*s, .022*s) for t in (-.1, .02, .13)], OLV[1], res=.36)
# ── a · bếp ngoài trời dưới tán ô liu
W.zone('a')
W.house(-3.95, -2.45, w=2.7, d=3.0, wh=2.1, rh=3.35, wall=('plaster', CR), roof=('curvedtile', TER), chimney=(.6, -.3)); W.door(-4.35, -2.45, .85, 1.7, BL, arch=True); W.window(-3.2, 1.2, -2.45, .62, .8, shutters=TE, flowers=True)
W.paving(-2.5, 3.55, -3.1, .0, 'floortile', '#f8dcc0'); ZW = -2.96
W.box((.45, .85, -3.1), (5.3, 1.7, .24), '#fff0d2', 'architecture', 'plaster'); W.box((.45, 1.74, -3.1), (5.46, .1, .38), TER, 'roof', 'curvedtile'); W.block(.45, -3.1, 2.7, .15)
for x in (-1.55, 2.62): arch(W, x, ZW+.005, .78, (.62, .95), '#8fd0e8', '#fffaf0')
tilewall(W, .5, 1.06, ZW, 2.7, .42, '#ffffff', '#8cc4dc'); YC = counter(W, .1, -2.68, w=1.75, h=.74, col='#4f94b4', doors=4, d=.5); W.box((1.52, .42, -2.68), (.95, .84, .52), '#fff0d8', 'stone', 'plaster'); W.box((1.52, .86, -2.68), (1.02, .06, .58), TER, 'trim'); W.box((1.52, .44, -2.41), (.42, .36, .03), '#5a4458', 'trim'); [W.add(cap((1.36+.1*k, .33, -2.385), (1.40+.1*k, .35, -2.385), .035), '#b8845c', res=.3) for k in range(4)]
W.add(lathe([(.11,0),(.16,.03),(.16,.16),(0,.15)], (1.42, .89, -2.66), n=16), COP, res=.7); jars(W, -.5, YC, -2.80); bowl(W, .62, YC, -2.62, .13, CO, '#fff4dc'); board(W, -.18, YC, -2.60, .4, .24, 8); W.add([ell((-.24+.09*k, YC+.045, -2.6), .036, .03, .036) for k in range(3)], '#ee5a44', res=.42); jug(W, 1.82, .89, -2.68, 1.1, '#7ab8c8'); vz(W, .86, YC, -2.82, '#fff0d8', '#f2b84c', 1.0)
potrail(W, -.62, 1.62, 1.58, ZW, 'plhpgl')
for x in (-2.35, 3.3):   # giàn gỗ trắng phủ lá
    for z in (-.32, -2.86): W.cyl((x, 0, z), .065, 2.26, '#fffaf0', prof='trim', res=.35); W.block(x, z, .09)
    W.box((x, 2.30, -1.6), (.11, .1, 2.95), '#fffaf0', 'trim')
for z in (-.32, -2.86): W.box((.475, 2.30, z), (6.0, .1, .11), '#fffaf0', 'trim')
for k in range(9): W.box((-2.0+.62*k, 2.38, -1.6), (.07, .07, 3.1), '#f0d8b4', 'trim')
climb(W, line((3.3, .5, -.3), (3.3, 2.2, -.3), 6)+line((3.2, 2.44, -.3), (1.9, 2.46, -.24), 5), .145, None, c=('#5a9a5c', '#b4d878')); climb(W, line((-2.35, 1.3, -.3), (-2.35, 2.2, -.3), 4)+line((-2.25, 2.44, -.3), (-1.2, 2.46, -.24), 4), .14, None, c=('#5a9a5c', '#b4d878'))
for x, y in ((2.9, 2.20), (2.25, 2.24), (-1.9, 2.22), (-1.35, 2.26)): dots(W, [(x+a*.042, y-b*.052, -.24) for b in range(4) for a in ((-1,0,1), (-.5,.5), (-.5,.5), (0,))[b]], .034, '#9468b4')
W.sign('Bàn rau vườn ô liu', (.5, 2.52, -.12), 2.1, .34); lampL(W, -.55, 1.80, -1.4, YE, .42); lampL(W, 1.55, 1.80, -1.4, YE, .42)
W.table(.55, -1.22, 2.05, .70, .52, col='#f0cfa0', leg='#5a9cb0', id='ban'); rug2(W, .5, -.66, 3.0, .54, '#f0b060', '#fff6e0', '#4a94a8')
cruet(-.32, .52, -1.46, '#f0b030', .27, .05); cruet(-.18, .52, -1.48, '#f29cb0', .23, .045); bowl(W, 1.42, .52, -1.44, .10, '#5fa4c8', '#5c7c54'); jug(W, 1.20, .52, -1.47, .9, '#e87a64'); stool(W, 1.95, -1.55, CO, .36); stool(W, -.80, -1.72, '#5a86ba', .36)
vegbasket(W, -1.62, -2.35, 'tomato', .2, .24); vegbasket(W, -1.12, -2.45, 'lemon', .17, .2); vegbasket(W, 2.35, -2.35, 'lime', .19, .22); W.mark('gia', 2.32, .012, -.62); amphora(2.95, -2.3, 1.05); amphora(-2.05, -2.55, .95, '#5a9cb4')
W.tree(-2.75, -3.9, 1.25); W.tree(4.45, -2.7, 1.2); W.bench(4.6, -1.35, 1.2, '#4a90b0'); lemon(W, 3.75, -.62, 1.1); olivepot(-2.75, -.42, 1.05); W.fence(5.3, -2.0, 7.3, -2.0, 'stone'); W.fence(-7.2, -1.75, -5.6, -1.75, 'stone'); lavrow(W, 5.4, 7.0, -1.45); lavrow(W, -7.0, -5.7, -1.2); lemon(W, -5.35, -1.0, 1.05)
cyp(W, 5.65, -3.0, 1.05); cyp(W, 6.45, -3.4, 1.2); cyp(W, -6.4, -3.1, 1.15); W.house(3.2, -6.6, w=3.2, d=2.8, wh=2.3, rh=3.5, axis='x', wall=('plaster', '#fde4c8'), roof=('curvedtile', '#e8866a')); W.window(2.6, 1.6, -6.6, .7, .8, shutters=BL); W.window(3.9, 1.6, -6.6, .7, .8, shutters=BL)
wbasket(W, 3.95, -1.75, .2, .22, fill=OLV)
# ── b · nhà ép dầu
W.zone('b')
W.room(0, -.35, w=5.7, d=2.85, h=2.3, wall=('plaster', '#fdeccb'), floor=('floortile', '#f2ceb0'), roof=('curvedtile', TER), back_window=[(-1.1, 1.45, .75, .8), (1.0, 1.45, .75, .8)], side=.6, posts='#fff6e4', beam='#4f8ea6'); ZB = -3.2+.04
def coi(x, z, s=1.0):   # cối đá: bể tròn, hai bánh đá đứng, trục gỗ
    y = .05; ST = lambda P, n: mix('#a8b4c0', '#f4f0e4', ss(n[:,1]*.7+nz3(P,7)*.35+n[:,2]*.3, -.4, .8)); W.add(lathe([(.74*s,0),(.76*s,.34*s),(.72*s,.44*s),(.62*s,.42*s),(.58*s,.32*s),(0,.32*s)], (x,y,z), n=30), ST, 'stone', res=.8); W.add([ell((x,y+.33*s,z), .58*s,.045*s,.58*s)], lambda P, n: mix('#7a8c4c', '#a8b468', ss(nz3(P,16), -.2, .5)), res=.6)
    for q, a in ((-1, 0), (1, 0)): W.add([cyl((x+q*.20*s,y+.66*s,z+.02), (x+q*.40*s,y+.66*s,z+.02), .33*s, n=26)], ST, 'stone', res=.8); W.add([cyl((x+q*.40*s,y+.66*s,z+.02), (x+q*.425*s,y+.66*s,z+.02), .09*s, n=12)], '#5a86a8', res=.5)
    W.add([cap((x,y+.3*s,z), (x,y+1.45*s,z), .07*s), cap((x-.62*s,y+.66*s,z+.02), (x+.62*s,y+.66*s,z+.02), .045*s)], '#c08a5c', 'wood', res=.4); W.add([cap((x,y+1.2*s,z), (x+.95*s,y+1.0*s,z+.35*s), .04*s)], '#c08a5c', 'wood', res=.4); W.block(x, z, .8*s)
coi(-1.75, -2.18, .92)
def ep(x, z):   # máy ép: giỏ đan xếp chồng, trục vít gỗ
    y = .05; W.box((x, y+.1, z), (1.0, .2, .8), '#e6dcc8', 'stone'); W.add([cyl((x,y+.2,z), (x,y+.235,z), .40, n=24)], '#5a9cb4', res=.8)
    for k in range(6): W.add([cyl((x,y+.24+.095*k,z), (x,y+.325+.095*k,z), .31-.004*(k%2), n=22)], lambda P, n: mix('#a87c48', '#ecc888', ss(np.sin(np.hypot(P[:,0]-x-W.x0*0,P[:,2]-z)*90)+np.sin(np.arctan2(P[:,2]-z,P[:,0]-W.x0-x)*24)*.6, -.6, .8)), res=.7)
    W.box((x, y+.85, z), (.74, .09, .66), '#c08a5c', 'wood'); [W.cyl((x+s*.44, y+.2, z), .055, 1.42, '#a8704a', prof='wood', res=.4) for s in (-1,1)]; W.box((x, y+1.56, z), (1.1, .17, .3), '#c08a5c', 'wood')
    W.cyl((x, y+.89, z), .07, .98, lambda P, n: mix('#e8c08c', '#a8704a', (np.sin(P[:,1]*85) > .2)*.8), res=.6); W.add([cap((x-.34,y+1.22,z+.09), (x+.34,y+1.22,z+.09), .026)], '#5a86a8', res=.4); W.add([cap((x-.30,y+.215,z+.34), (x-.42,y+.16,z+.52), .035)], '#e8b030', res=.4); W.block(x, z, .55, .42)
ep(1.92, -2.45)
W.box((.35, .30, -2.72), (1.15, .5, .62), '#e8e4d8', 'stone', 'stonewall'); W.box((.35, .56, -2.72), (1.24, .06, .70), '#fff6e4', 'trim'); W.box((.35, .565, -2.72), (1.0, .062, .48), '#ffd040', 'trim'); W.add([ell((.35+dx, .60, -2.72+dz), .10, .006, .05) for dx, dz in ((-.28,.05),(.1,-.08),(.3,.1))], '#fff2a8', res=.42)   # bể lắng, dầu vàng nổi trên
W.add([cap((.62, .62, -2.60), (.86, 1.02, -2.52), .014)], '#a8704a', res=.35); W.add([ell((.60, .61, -2.60), .075, .045, .075)], COP, res=.5); W.block(.35, -2.72, .6, .34); W.sign('Bể lắng', (.35, .31, -2.395), .62, .2, bg='#5a94a8', edge='#3d7084')
W.wallshelf(-.02, 1.28, ZB, .8, 'jars'); W.picture(-.02, 1.78, ZB, .46, .36, 'hill'); twig(-1.95, 1.95, ZB+.05, 1.2); twig(1.95, 2.0, ZB+.05, 1.2, 0); lampL(W, -.62, 1.74, -1.4, YE, .4); lampL(W, .75, 1.74, -1.4, YE, .4)
W.table(.0, -.98, 1.95, .66, .54, col='#f0cfa0', leg='#5a9cb0', id='banthu'); W.add(lathe([(0,0),(.075,0),(.085,.02),(.085,.11),(.07,.13),(0,.13)], (.76, .54, -1.10), n=14), '#4a94b0', res=.6); W.add([ell((.76, .67, -1.10), .062,.025,.062)], '#f0b428', res=.5); W.box((.76, .605, -1.015), (.07, .05, .012), '#fffaf0', 'trim'); W.mark('humu', .76, .69, -1.10)
wbasket(W, -.98, -.62, .17, .2, fill=OLV) if False else None; wbasket(W, 2.42, -1.42, .22, .26, fill=OLV); wbasket(W, 2.38, -.85, .19, .22, fill=OLV); amphora(-2.45, -1.15, 1.0, '#5a9cb4'); amphora(-2.42, -.72, .8)
climb(W, line((-2.96, .4, -.3), (-2.96, 2.1, -.3), 6)+line((-2.9, 2.44, -.12), (-1.9, 2.46, -.05), 4), .14, '#f0689c', c=('#5a9a5c', '#b4d878'))
W.sign('Nhà ép dầu bác Mộc', (0, 2.56, .02), 2.4, .34, bg='#4f8ea6', edge='#3a6c84')
amphora(3.3, -.75, 1.15); amphora(3.62, -1.25, 1.0, '#5a9cb4'); amphora(3.85, -.72, .85); W.crate(-3.3, -.72, .4, col='#8ab0c4'); W.crate(-3.4, -1.3, .46); wbasket(W, -3.3, -.72, .15, .12, y=.40, fill=OLV)
W.tree(-4.7, -1.75, 1.25); W.tree(4.9, -2.2, 1.2); W.tree(-6.6, -3.4, 1.1)   # lưới trải hứng quả
W.mesh([(-5.7,.03,-1.0),(-4.0,.03,-1.0),(-3.9,.03,-2.2),(-5.8,.03,-2.2)], [(0,1,2,3)], '#5aa4bc', 'trim', flip_to=(0,1,0)); W.clear(-5.8, -3.9, -2.3, -.95); W.add([ell((-5.5+.21*k, .055, -1.1-.17*((k*3)%5)), .034, .034, .034) for k in range(8)], OLV[1], res=.36); W.add([ell((-5.4+.24*k, .055, -1.2-.2*((k*2)%4)), .034, .034, .034) for k in range(6)], OLV[2], res=.36)
W.add([cap((-4.05, 0, -1.35), (-4.4, 1.75, -1.62), .025), cap((-3.72, 0, -1.45), (-4.12, 1.75, -1.72), .025)]+[cap((-4.05-.07*k, .32*k, -1.35-.05*k), (-3.72-.08*k, .32*k, -1.45-.05*k), .018) for k in range(1, 6)], '#d8a868', 'wood', res=.3)
W.house(5.9, -4.6, w=3.0, d=3, wh=2.3, rh=3.5, wall=('stonewall', '#fff0dc'), roof=('curvedtile', '#e8866a')); W.door(5.5, -4.6, .85, 1.65, BL, arch=True); W.window(6.6, 1.25, -4.6, .6, .8, shutters=TE); cyp(W, 3.7, -3.5, 1.1); cyp(W, -3.75, -3.7, 1.15); W.fence(5.4, -1.5, 7.0, -1.5, 'stone'); lavrow(W, 4.4, 5.3, -.95)
# ── c · sân cột trắng, bể khổng lồ và cân
W.zone('c')
W.paving(-3.6, 3.6, -3.0, -.1, 'floortile', '#f8e6cc')
for k in range(7):   # hàng cột vòng cung đỡ xà
    a = math.radians(-54+18*k); x, z = 3.75*math.sin(a), -1.05-2.05*math.cos(a)*1.0; W.add(lathe([(.17,0),(.17,.09),(.115,.15),(.10,1.9),(.16,2.0),(.16,2.09),(0,2.09)], (x,0,z), n=14), '#fffaf0', 'trim', res=.5); W.block(x, z, .17)
    if k < 6: b = math.radians(-54+18*(k+1)); x2, z2 = 3.75*math.sin(b), -1.05-2.05*math.cos(b); L = math.hypot(x2-x, z2-z)+.12; W.box(((x+x2)/2, 2.18, (z+z2)/2), (L, .19, .30), '#fff0d2', 'trim', rot=(0, -math.degrees(math.atan2(z2-z, x2-x)), 0)); W.box(((x+x2)/2, 2.30, (z+z2)/2), (L, .06, .38), '#5a9cb4', 'trim', rot=(0, -math.degrees(math.atan2(z2-z, x2-x)), 0))
YB = .30; W.box((-.78, .15, -1.30), (2.34, .30, .98), '#fff4e0', 'stone'); W.box((-.78, .305, -1.30), (2.42, .05, 1.06), '#4a94b0', 'trim'); W.block(-.78, -1.30, 1.2, .5); W.mark('be', -.78, .335, -1.36); W.sign('Bể dầu và nước', (-.78, .15, -.80), 1.15, .22, bg='#5a94a8', edge='#3d7084')
YP = plinth(W, 1.66, -1.30, .66, .30, c1='#4a94b0'); W.mark('can', 1.66, YP, -1.40); YH = plinth(W, .84, -.88, .34, .22) if False else None
W.cyl((.70, 0, -.92), .30, .40, '#fff4e0', prof='stone', res=.7); W.add(ring((.70, .40, -.92), .295, .028, n=24), '#e08a5c', 'trim', res=.4); W.block(.70, -.92, .32); W.mark('hu', .70, .40, -1.03)
W.bunting((-3.4, 2.1, -1.9), (-1.2, 2.45, -2.9), 7, .2); W.bunting((1.2, 2.45, -2.9), (3.4, 2.1, -1.9), 7, .2)
for s in (-1, 1): lemon(W, s*3.35, -.62, 1.05); W.bench(s*5.0, -1.2, 1.25, '#4a90b0'); W.tree(s*4.9, -3.3, 1.2); cyp(W, s*3.95, -2.9, 1.1); cyp(W, s*6.2, -2.6, 1.2); W.fence(s*5.6-1.0, -1.95, s*5.6+1.0, -1.95, 'stone'); lavrow(W, *sorted((s*4.1, s*4.5)), -1.0); amphora(s*4.05, -1.7, 1.15, ('#e09a74', '#5a9cb4')[s > 0])
def cau_nuoc(x0, n, w, z, h, col='#f6e4c6'):   # cầu dẫn nước nhiều vòm ở xa
    for k in range(n):
        cx = x0+(k+.5)*w; R = w/2-.2; sp = h-R-.45; W.add(extr([(-w/2, 0), (-R, 0), (-R, sp)]+[(-R*math.cos(t), sp+R*math.sin(t)) for t in np.linspace(0, math.pi, 9)[1:-1]]+[(R, sp), (R, 0), (w/2, 0), (w/2, h), (-w/2, h)], .6, (cx, -.2, z)), col, 'architecture', 'plaster')
    W.box((x0+n*w/2, h-.12, z), (n*w+.2, .16, .8), '#fffaf0', 'trim')
cau_nuoc(-5.2, 6, 1.75, -8.6, 3.3)
W.zone('all', 0); W.orchard(n=6); forest_dry(W, .7, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
