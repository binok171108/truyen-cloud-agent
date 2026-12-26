import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
def GR(x, z, y):   # ruộng muối phẳng lì cho tới bờ biển phía xa
    k = float(ss(7.6-abs(x), 0, 1.6)); return y*(1-k)
W = World('/home/user/book/ch05', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=5, path='board', theme_over=dict(beach=1), ground=GR); W_init(W)
CR, BL, TE, CO, YE, MI = '#fffaf0', '#3c80a6', '#458a88', '#f0846c', '#f2b84c', '#cdeee8'
W.zone('all', 0); W.water(-60, -5.6, -86, -3.9, y=-.16, shore=1.4); W.water(-7, 8, -86, -15.4, y=-.16, shore=1.6); W.water(7.4, 60, -86, -3.5, y=-.16, shore=1.3)
# ── a · quầy của chú Sóng bên bờ biển
W.zone('a')
W.paving(-7.2, 6.6, -3.3, 2.7, 'sand', '#fff0cc', .008)
W.room(-.8, -.5, w=4.7, d=2.55, h=2.15, wall=('clapboard', '#fdeec8'), floor=('deck', '#ffffff'), roof=('thatch', '#ffe6a4'), back_window=[(-1.35, 1.42, .8, .72), (.8, 1.42, .8, .72)], side=.5, posts=CR, beam='#4a94b0'); ZB = -3.05+.04
W.awning(-.8, 2.2, -.42, 4.9, .62, '#4a9cc0', CR, drop=.24, n=15)
W.sign('Quầy chú Sóng', (-.8, 2.5, .24), 1.9, .34, bg='#3f8ca8', edge='#2f6c88')
YC = counter(W, .05, -2.72, w=1.7, h=.72, col='#5fa8bc', doors=4, d=.46); tilewall(W, .05, .93, ZB, 1.75, .3, '#ffffff', '#ffd9a4'); stove(W, -1.45, -2.7, '#4a8aa6', w=.85, pipe=2.05)
W.cyl((-1.58, .85, -2.62), .12, .13, COP, res=.5); W.box((-1.58, .99, -2.62), (.26, .02, .26), '#f0c45c')
W.shelf(-2.72, -2.86, .72, 1.5, .28, 4, fill='mix', col='#e8c898'); W.curtain(-2.15, 1.42, ZB, .8, .72, CO); W.curtain(0, 1.42, ZB, .8, .72, CO)
potrail(W, -1.72, -.62, 1.86, ZB, 'plo'); jars(W, -.42, YC, -2.84); vz(W, .7, YC, -2.8, '#5a9cb4', '#ffd85a', 1.0); bowl(W, .28, YC, -2.7, .13, '#4a94b0', '#ee5a44')
W.wallshelf(.78, 1.5, ZB, .5, 'jars'); lifering(W, 1.43, 1.35, -2.1, .19, '#e8604c', 90); W.clock(-.98, 1.02, ZB, .13, BL) if False else None
lampL(W, -1.75, 1.7, -1.5, CO, .36); lampL(W, -.25, 1.7, -1.5, CO, .36); W.bunting((-3.05, 1.98, -.42), (1.45, 1.98, -.42), 13, .16)
W.table(-.55, -1.3, 2.05, .7, .52, col='#f0cfa0', leg='#4a94b0', id='ban'); rug2(W, -.9, -.72, 2.9, .4, '#f2a08c', '#fff2dc', '#4a94a8')
W.add([box((0, .17, 0), .125, .17, .115, .012)], '#5fa8bc', at=(.06, .52, -1.34), res=.5); W.add([box((0, y, 0), .134, .022, .124, .008) for y in (.022, .318)], '#fff6e4', at=(.06, .52, -1.34), res=.5); W.add([extr(star(.062, .030, 5), .012, (.06, .69, -1.222))], '#ffd85a', res=.4); W.mark('kelo', .06, .86, -1.34)   # bục gỗ đỡ lọ muối
W.add([ell((0, .055, 0), .17, .04, .08), ell((.02, .10, .05), .16, .04, .07), ell((-.03, .13, -.02), .15, .04, .07)], lambda P, n: mix('#c87c3c', '#ffd48c', ss(n[:, 1]+nz3(P, 26)*.3, -.2, .9)), at=(-1.28, .53, -1.34), res=.5)   # bánh mì
board(W, -1.28, .52, -1.32, .5, .3); stool(W, .82, -1.75, CO, .34)
# bãi biển bên phải: chỗ đặt Kính Mờ, thúng chai, thuyền, dừa
W.mark('gia', 2.6, .008, -.72); W.clear(2.0, 3.2, -1.1, -.3)
W.pier(1.85, 2.85, -8.6, -2.7, y=.1); W.lamp(2.0, -7.9, 1.6, BL)
basketboat(W, 5.2, -1.95, 0, .58, 66, -14, .5); W.block(5.2, -1.8, .55, .3); W.bench(4.15, -1.75, 1.05, '#3c80a6'); buoy(W, 4.9, -1.2, 0, .8, BL); basketboat(W, 6.1, -.95, 0, .52, 0); W.block(6.1, -.95, .5); W.clear(3.4, 6.0, -2.2, -.5)
W.add([ell((0, .5, .06), .055, .32, .02), cap((0, .2, .05), (0, -.5, .05), .02)], CO, at=(5.9, .70, -.72), yaw=20, res=.4)
fishboat(W, 3.6, -6.6, -.18, 2.5, '#3f86b8', '#e8604c', -8); fishboat(W, -4.6, -6.4, -.18, 2.4, '#4aa08c', '#f2b43c', 10); fishboat(W, 6.4, -9.6, -.2, 2.5, '#e07a5c', '#3f86b8', 14); basketboat(W, .4, -5.6, -.2, .5); basketboat(W, 5.2, -4.9, -.2, .5); buoy(W, 2.95, -4.6, -.18, .75); buoy(W, 4.45, -4.2, -.18, .7, '#f2b43c')
palm(W, 3.6, -2.85, 1.1); palm(W, 6.35, -2.5, 1.0); palm(W, -4.1, -3.1, 1.05); palm(W, -6.5, -2.4, 1.05)
# bên trái: giàn lưới, chum, phao
for x in (-6.15, -4.3): W.cyl((x, 0, -1.75), .045, 1.45, '#b88a60', prof='wood', res=.3)
W.add([cap((-6.25, 1.42, -1.75), (-4.2, 1.42, -1.75), .035)], '#b88a60', 'wood', res=.3); W.block(-5.2, -1.75, 1.0, .1)
net(W, [[(-6.1+1.75*i/7, 1.4-.95*j/5-.10*math.sin(math.pi*i/7)*(1-j/5), -1.72+.05*j) for i in range(8)] for j in range(6)], 7, 5) if False else None
for i in range(6): W.box((-6.0+.33*i, 1.13-.04*(i % 2), -1.72), (.25, .5, .02), ('#5aa8c8', '#fffaf0', '#f2b84c', '#5aa8c8', CO, '#fffaf0')[i], 'trim')   # khăn phơi
jar(W, -3.75, 0, -1.2, .22, .46); jar(W, -4.05, 0, -.8, .16, .34, '#d98a5c'); W.block(-3.85, -1.05, .3); buoy(W, -5.35, -1.05, 0, .85); buoy(W, -5.8, -.85, 0, .7, BL); pt(W, 1.86, -.95, .19, .3, '#3f86a4', fl='#f27a90'); pt(W, -3.4, -.3, .19, .3, '#3f86a4', fl='#ffd85a')
for x, z, c in ((3.1, -.35, '#f6b0a0'), (4.6, -.5, '#fff0dc'), (-4.6, -.5, '#f8d0b8'), (1.9, -1.9, '#fff0dc')): W.add([ell((x, .02, z), .055, .028, .045)], c, res=.35)
W.add([extr(star(.09, .045, 5), .025, (3.3, .025, -1.0), (-90, 0, 0))], '#f2906c', res=.4)
# ── b · ruộng muối của cô Mặn Mà
W.zone('b'); W.clear(-8.0, 8.0, -13.4, .0)
SKYC = lambda P, c0, c1: mix(mix(c0, c1, ss(nz3(P*np.array([.55, 0, 1.6]), 1, 3), -.5, .6)), '#ffffff', ss(nz3(P*np.array([.5, 0, 1.9]), 1.4, 8, 2), .18, .5)*.85)
def pan_(x0, x1, z0, z1, kind='nuoc', y=.012, n=9):   # ô ruộng như gương: trời và mây in trên mặt nước; ô 'muoi' đã đóng hạt
    c = {'nuoc': ('#74b8dc', '#b4e0f0'), 'dam': ('#8cc4dc', '#f2d8d4'), 'muoi': ('#dcecf4', '#ffffff')}[kind]; V_ = [(x0+(x1-x0)*i/n, y, z1+(z0-z1)*j/n) for j in range(n+1) for i in range(n+1)]
    W.mesh(V_, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(n) for i in range(n)], lambda P, k: SKYC(P, *c), 'trim', flip_to=(0, 1, 0), bake=False, smooth_=True)
BO = lambda P, n: mix('#b8987c', '#ecd6b0', ss(n[:, 1]+nz3(P, 3)*.4, -.2, .9))
W.mesh([(-7.6, .006, -.12), (7.6, .006, -.12), (7.6, .006, -13.2), (-7.6, .006, -13.2)], [(0, 1, 2, 3)], '#e4cca4', 'stone', 'sand', flip_to=(0, 1, 0))
XS = [-7.4, -4.95, -2.5, 0.0, 2.45, 4.9, 7.35]; ZS = [-.42, -1.86, -3.35, -5.0, -6.8, -8.8, -11.0, -13.2]
for j in range(7):
    for i in range(6):
        if j < 2 and i in (3, 4): continue                     # chỗ của chòi
        k = 'nuoc' if (i+j) % 3 == 0 else 'dam' if (i*2+j) % 4 else 'muoi'
        pan_(XS[i]+.11, XS[i+1]-.11, ZS[j+1]+.11, ZS[j]-.11, 'dam' if (i, j) == (2, 0) else k, n=7 if j < 3 else 5)
for j, z in enumerate(ZS):
    for a, b in ([(-7.45, 0.0), (4.9, 7.4)] if j < 2 else [(-7.45, 7.4)]): W.box(((a+b)/2, .035, z), (b-a, .09, .20), BO, 'stone', r=.03)
for i, x in enumerate(XS): z1 = -3.35 if i == 4 else -.42; W.box((x, .035, (z1-13.2)/2), (.20, .09, z1+13.2), BO, 'stone', r=.03)
SALT = lambda P, n: mix('#a8c4e0', '#ffffff', ss(n[:, 1]*.5+n[:, 2]*.4-n[:, 0]*.35+nz3(P, 14)*.18, -.35, .5))
def heap(x, z, r=.34, h=.42): W.add(lathe([(r, 0), (r*.96, h*.10), (r*.52, h*.58), (r*.16, h*.94), (0, h)], (x, .02, z), n=16), SALT, res=.8)
for x, z, r, h in ((-6.3, -1.1, .36, .46), (-5.6, -1.4, .30, .38), (-4.4, -2.5, .34, .42), (-3.7, -2.75, .28, .34), (-1.8, -4.2, .42, .5), (-.8, -4.3, .38, .46), (-5.9, -4.2, .42, .52), (3.4, -4.2, .42, .5), (5.6, -2.7, .4, .5), (6.5, -2.6, .36, .44), (6.0, -1.2, .4, .5), (-3.4, -6.1, .46, .58), (1.1, -6.0, .46, .58), (4.4, -6.0, .46, .56), (-1.4, -7.8, .5, .62), (-6.2, -7.9, .5, .62), (2.6, -8.2, .5, .62), (6.1, -8.0, .5, .6), (-3.6, -10.0, .55, .66), (.6, -10.1, .55, .66), (4.0, -10.2, .55, .66)): heap(x, z, r, h)
W.room(1.75, -.72, w=3.3, d=1.75, h=2.0, wall=('planks', '#fbe4bc'), floor=('deck', '#ffffff'), roof=('thatch', '#ffe6a4'), back_window=[(-.35, 1.3, .8, .65)], side=False, posts='#d8a468', beam='#4a94b0'); ZN = -2.47+.04
W.table(1.55, -1.02, 1.75, .62, .54, col='#f0cfa0', leg='#4a94b0', id='banthu'); W.shelf(2.85, -2.28, .85, 1.15, .28, 3, fill='pots', col='#d8a468'); W.curtain(1.4, 1.3, ZN, .8, .65, '#5aa8c8'); W.picture(2.25, 1.42, ZN, .42, .34, 'sea'); lampL(W, 1.55, 1.62, -1.5, YE, .3)
for x, z, y in ((2.55, -1.72, None), (3.0, -1.6, None), (2.98, -2.0, None)): W.sack(x, z, .36, y=y, col='#fbf4e4')
cone_hat(W, 2.02, 1.72, ZN+.12, .17); cone_hat(W, 2.42, 1.86, ZN+.12, .15); potrail(W, .62, 1.12, 1.78, ZN, 'ls')
W.sign('Ruộng muối cô Mặn Mà', (1.95, 2.3, -.05), 2.35, .32, bg='#3f8ca8', edge='#2f6c88'); W.sign('Ô cuối: rất mặn', (-4.12, .62, -.30), 1.2, .27, post=True)
def rake(x, z, lean, c='#4a94b0', y=0): W.add([cap((0, .02, 0), (lean, 1.25, -.10), .018)], '#c8925c', at=(x, y, z), res=.35); W.box((x, y+.05, z+.02), (.42, .10, .035), c, 'trim')
rake(3.6, -1.0, .12); rake(3.95, -1.15, -.10, CO); W.block(3.8, -1.1, .3, .12)
W.add([box((0, .30, 0), .26, .10, .34, .03)], '#4a94b0', at=(4.4, 0, -.95), yaw=68, res=.5); W.add([ell((0, .40, 0), .24, .15, .30)], SALT, at=(4.4, 0, -.95), yaw=68, res=.5); W.add([ring((0, .14, -.42), .13, .035, axis='x', n=12)], '#5a4a5c', at=(4.4, 0, -.95), yaw=68, res=.4); W.add([cap((s*.2, .26, .25), (s*.24, .40, .72), .02) for s in (-1, 1)]+[cap((s*.2, .22, .3), (s*.2, 0, .34), .02) for s in (-1, 1)], '#c8925c', at=(4.4, 0, -.95), yaw=68, res=.35); W.block(4.4, -.95, .5, .35)   # xe cút kít
folk(W, -4.6, .06, -5.0, '#5a9cc0', None, 1.15); W.add([cyl((-4.6, .06+.66-.07, -5.0), (-4.6, .06+.66+.08, -5.0), .20, .006)], '#f4dca0', res=.4); folk(W, 2.2, .06, -6.9, CO, None, 1.2); W.add([cyl((2.2, .06+.69-.07, -6.9), (2.2, .06+.69+.08, -6.9), .20, .006)], '#f4dca0', res=.4); folk(W, -2.4, .06, -8.9, YE, None, 1.2); W.add([cyl((-2.4, .06+.69-.07, -8.9), (-2.4, .06+.69+.08, -8.9), .20, .006)], '#f4dca0', res=.4)
windmill(W, -6.6, -12.2, .62, '#fff6e6', '#4f8094'); W.house(5.4, -12.2, w=2.6, d=2.0, wh=1.7, rh=2.9, wall=('clapboard', '#ffe9c4'), roof=('tiles', '#ec8a74')); W.door(5.4, -12.2, .6, 1.2, BL)
palm(W, -7.3, -3.2, .95); palm(W, 7.2, -3.6, 1.0); palm(W, 4.95, -2.0, .85); None
# ── c · chiếc cân khổng lồ trên sân gỗ sát biển
W.zone('c'); W.paving(-7.0, 7.0, -3.0, 2.7, 'sand', '#fff0cc', .008)
W.mesh([(-3.0, .035, -.12), (3.0, .035, -.12), (3.0, .035, -2.85), (-3.0, .035, -2.85)], [(0, 1, 2, 3)], '#ffffff', 'wood', 'deck', flip_to=(0, 1, 0)); W.box((0, .02, -.10), (6.06, .06, .05), '#4a94b0', 'trim'); W.clear(-3.1, 3.1, -2.9, -.05)
W.add([cyl((0, .03, -1.45), (0, .16, -1.45), .62, .58, n=28)], '#fff4e0', 'stone', res=.9); W.add([ring((0, .16, -1.45), .58, .035, n=28)], '#4a94b0', 'trim', res=.4); W.block(0, -1.45, .55); W.mark('can', 0, .16, -1.45); W.block(-1.3, -1.4, .62, .42); W.block(1.3, -1.4, .62, .42)
W.add([cyl((0, 0, -.62), (0, .53, -.62), .17, .15, n=20)], '#fff4e0', 'stone', res=.8); W.add([cyl((0, .53, -.62), (0, .58, -.62), .40, .40, n=26)], '#5fa8bc', 'trim', res=.8); [W.add([ring((s*.19, .59, -.62), .095, .022, n=14)], '#f0c45c', 'trim', res=.5) for s in (-1, 1)]; W.block(0, -.62, .3); W.mark('giatrung', 0, .58, -.62)
W.sign('Nước ngọt', (-1.3, 2.0, -1.24), .78, .21, bg='#5a9cb4', edge='#3c7c98'); W.sign('Nước mặn', (1.3, 2.0, -1.24), .78, .21, bg='#e8806c', edge='#b85a4c')
for x, c0 in ((-6.3, '#5aa8c8'), (-5.05, '#f2b84c'), (-3.8, '#f0846c'), (3.8, '#458a88'), (5.05, '#f0846c'), (6.3, '#5aa8c8')):   # dãy nhà tắm biển sọc màu
    z = -2.55-.12*abs(abs(x)-5.05); W.house(x, z, w=1.0, d=.95, wh=1.45, rh=2.05, wall=('planks', CR), roof=('shingle', c0), oh=.12, ridge=CR, corner=CR)
    [W.box((x-.40+.16*k, .75, z+.012), (.075, 1.36, .012), c0, 'trim') for k in range(6)]; W.door(x, z+.02, .44, 1.08, c0)
for s in (-1, 1): flagpole(W, s*3.05, -2.7, 2.35, (('#f27a6a', '#ffd85a') if s < 0 else ('#5a9cc0', '#a8dc8c')))
W.bunting((-3.05, 2.2, -2.7), (3.05, 2.2, -2.7), 16, .32); W.fence(-2.95, -2.82, 2.95, -2.82, 'rope')
sailship(W, -4.2, -12.5, -.2, 1.15, '#7a5a58', '#fff6e2', 14); fishboat(W, 3.2, -9.0, -.2, 2.6, '#4aa08c', '#f2b43c', -12); fishboat(W, -.6, -14.5, -.2, 2.8, '#3f86b8', '#e8604c', 8); basketboat(W, -2.4, -5.2, -.2, .5); basketboat(W, 2.2, -5.4, -.2, .5); buoy(W, .4, -5.0, -.18, .75)
W.add([lathe([(.62, 0), (.56, .3), (.53, .79), (.53, .81), (.50, 1.34), (.50, 1.36), (.46, 1.94), (.46, 1.96), (.43, 2.44), (.43, 2.46), (.42, 2.6), (.46, 2.66), (.5, 2.8), (.3, 2.8), (.3, 2.83), (.3, 3.23), (.36, 3.28), (0, 3.72)])], lambda P, n: np.where(((P[:, 1] > .8) & (P[:, 1] < 1.35) | (P[:, 1] > 1.95) & (P[:, 1] < 2.45) | (P[:, 1] > 3.24))[:, None], hexrgb('#4a94b0'), np.where(((P[:, 1] > 2.82) & (P[:, 1] < 3.24))[:, None], hexrgb('#ffe6a4'), hexrgb('#fffaf0'))), at=(7.6, -.1, -7.2), scale=1.25, res=.7); W.rock(7.0, -6.9, .7); W.rock(8.5, -6.8, .8); W.rock(7.8, -6.2, .55)
palm(W, -7.4, -2.4, 1.05); palm(W, 7.5, -2.3, 1.05); W.bench(-5.0, -1.2, 1.2, '#4a90b0'); W.bench(5.0, -1.2, 1.2, '#4a90b0'); pt(W, -3.5, -1.9, .2, .32, '#3f86a4', fl='#f27a90'); pt(W, 3.5, -1.9, .2, .32, '#3f86a4', fl='#ffd85a'); basketboat(W, -6.45, -.95, 0, .5, 64, 22, .44); W.block(-6.45, -.85, .45, .25)
W.add([cap((6.3, 0, -1.1), (6.3, 1.75, -1.1), .025)], CR, res=.3); W.add(lathe([(.72, 1.42), (.38, 1.66), (0, 1.76), (0, 1.72), (.36, 1.62)], (6.3, 0, -1.1), n=16), lambda P, n: np.where((np.sin(np.arctan2(P[:, 2]+1.1, P[:, 0]-6.3-W.zones['c'])*4) > 0)[:, None], hexrgb('#f0846c'), hexrgb('#fffaf0')), res=.8); W.block(6.3, -1.1, .1)
W.zone('all', 0); W.orchard(kinds=('palm',), n=3); forest_dry(W, .5, ('palm', 'round')); W.mountains('low', amp=1.5)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
