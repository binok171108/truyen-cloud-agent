import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch01', zones=dict(a=-12.5, b=0, c=12.5), theme='spring', seed=1, path='stones', theme_over=dict(leaf=['#478a6a', '#74ae6c', '#a4cc6c', '#d4e68c'])); W_init(W)
CR, BL, TE, CO, YE = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c'
# ── a · bếp mở nhà Doozie
W.zone('a')
W.house(-3.75, -2.5, w=2.7, d=3.0, wh=2.15, rh=3.7, wall=('clapboard', '#ffe9c4'), roof=('tiles', '#ec8a74'), chimney=(.6, -.3)); W.door(-3.75, -2.5, .85, 1.75, BL, arch=True); W.add([cyl((-3.75, 2.75, -2.5), (-3.75, 2.75, -2.44), .24)], CR, res=.6); W.add([cyl((-3.75, 2.75, -2.5), (-3.75, 2.75, -2.425), .18)], '#8cc0e6', res=.6)
W.room(.45, -.4, w=5.3, d=2.75, h=2.3, wall=('clapboard', '#d2ecdf'), floor=('floortile', '#eef4ea'), roof=('tiles', '#ec8a74'), back_window=[(-.35, 1.5, 1.05, .85)], side=.55); ZB = -3.15 + .04
tilewall(W, .1, .98, ZB, 3.1, .34); YC = counter(W, .1, -2.84, w=1.9, h=.74, col='#5fa8bc', doors=4, d=.5)
stove(W, 1.58, -2.8, '#4a8aa6', w=.95, pipe=2.2); hood(W, 1.58, 1.62, ZB, 1.0); W.cyl((1.44, .85, -2.72), .12, .13, COP, res=.5); W.box((1.44, .99, -2.72), (.26, .02, .26), '#f0c45c')
fridge(W, 2.62, -2.78, '#f6b8a0'); potrail(W, -2.05, -.95, 1.86, ZB, 'plph'); W.wallshelf(-1.5, 1.12, ZB, 1.0, 'jars'); W.shelf(-1.62, -2.92, .95, .82, .32, 2, fill='pots', col='#e2b480')
W.curtain(.1, 1.5, ZB, 1.05, .85, '#f2b84c'); W.clock(2.62, 1.98, ZB, .15, CO); jars(W, -.55, YC, -2.98); bowl(W, .72, YC, -2.76, .13, CO, '#fff4dc'); vz(W, .95, YC, -2.98, '#7ab8c8', '#f28aa4', 1.0); board(W, -.22, YC, -2.72, .4, .24, 8)
W.table(.55, -1.22, 1.9, .66, .52, col='#f0cfa0', leg='#5a9cb0', id='ban'); rug2(W, .5, -.72, 3.0, .56, '#f2a08c', '#fff2dc', '#4a94a8'); lampL(W, -.2, 1.72, -1.4, CO, .4); lampL(W, 1.3, 1.72, -1.4, CO, .4)
W.add([ell((.98, .53, -1.4), .15, .035, .11)], '#fffdf6', res=.5); bowl(W, 1.28, .52, -1.42, .11, '#5fa4c8', '#fff6e4'); jug(W, -.18, .52, -1.44, 1.0, '#7ab8c8'); stool(W, 1.86, -1.55, CO, .36); stool(W, -.75, -1.7, '#5a86ba', .36)
W.sign('Bếp nhà Doozie', (.45, 2.5, .02), 1.9, .34); W.bunting((-2.1, 2.18, -.3), (3.0, 2.18, -.3), 12, .2); hangpot(W, -1.75, 1.72, -.2, '#f29eb6'); hangpot(W, 2.7, 1.72, -.2, '#ffd85a')
pt(W, -2.45, -.35, .2, .3, '#e8a878', fl='#f29eb6'); pt(W, 3.42, -.25, .22, .34, '#4a88a6', fl='#ffd85a'); W.mark('gia', 2.32, .05, -.62); W.bench(-3.0, -1.35, 1.05, '#4a90b0')
bed(W, 3.9, 5.6, -1.35, 'cai'); bed(W, 3.9, 5.6, -2.2, 'cachua'); W.fence(3.75, -2.9, 6.9, -2.9); W.add([cap((5.95, 0, -1.1), (5.95, 1.3, -1.1), .035)], '#b88a60', res=.3); W.box((5.95, 1.42, -1.1), (.28, .28, .24), '#8cc0cc', 'trim'); W.add(extr([(-.22, 0), (.22, 0), (0, .19)], .32, (5.95, 1.55, -1.1)), CO, res=.3); W.add([cyl((5.95, 1.42, -.985), (5.95, 1.42, -.97), .05)], '#5c4650', res=.4); W.block(5.95, -1.1, .08)
W.fence(-6.7, -1.6, -5.2, -1.6); shr(W, -5.7, -2.4, .5, fl='#f8c0d0'); W.tree(-6.6, -3.5, 1.05); W.tree(4.6, -4.9, 1.1); W.house(6.6, -5.4, w=3.2, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#dcecf4'), roof=('tiles', '#7a9cb8'), ridge='#5a7c98'); W.window(6.0, 1.25, -5.4, .7, .8, shutters='#e0895c'); W.door(7.2, -5.4, .8, 1.6, '#c86a50', arch=True)
# ── b · sân chuồng gà của cô Lành
W.zone('b')
coop(W, -2.6, -2.55, 1.9); W.room(1.05, -.95, w=3.0, d=1.9, h=2.1, wall=('planks', '#f8dcb0'), floor=('deck', '#ffffff'), roof=('thatch', '#ffe6a8'), rtype='shed', back_window=[(.0, 1.35, .9, .7)], side=.5, posts='#d8a468', beam='#a8704a'); ZN = -2.85 + .04
for j, y in enumerate((.42, .86)):   # ổ đẻ lót rơm
    for i, x in enumerate((-.02, .46)): W.box((x, y, ZN + .2), (.44, .38, .4), '#c89060', 'wood'); W.box((x, y + .02, ZN + .385), (.36, .3, .05), '#7a5648', 'trim'); nest(W, x, y - .14, ZN + .42, .13, 1 + (i + j) % 3)
W.shelf(2.15, -2.65, .72, 1.45, .3, 3, fill='boxes', col='#d8a468'); W.picture(1.55, 1.42, ZN, .4, .36, 'flower'); potrail(W, 1.55, 2.42, 1.9, ZN, 'hs'); lampL(W, 1.05, 1.5, -1.7, TE, .36)
W.table(.25, -.52, 1.6, .72, .54, col='#f0cfa0', leg='#5a9cb0', id='bantrung')
washstand(W, 3.35, -.95); W.sign('Trại gà cô Lành', (-1.5, 1.02, -1.5), 1.5, .34, post=True); W.fence(-6.4, -1.55, -4.0, -1.55, 'rail'); W.fence(4.2, -1.7, 6.6, -1.7, 'rail')
for x, z, a, c in ((-3.95, -.75, 20, '#fff6ea'), (-1.35, -.85, 160, '#e8a868'), (4.55, -.75, 200, '#fff6ea'), (-3.2, -1.25, 100, '#e8a868')): hen(W, x, z, a, c, 1.15)
straw(W, -3.7, -1.0, .42); straw(W, 2.75, -2.0, .3); W.add(lathe([(.2, 0), (.24, .05), (.20, .09), (0, .05)], (-1.75, 0, -.55), n=16), '#e87a64', res=.7); W.add([cyl((-1.75, .05, -.55), (-1.75, .34, -.55), .11, .09)], '#fffaf0', res=.6); W.add([ell((-1.75, .36, -.55), .10, .05, .10)], '#e87a64', res=.5); W.clear(-2.0, -1.5, -.8, -.3)
bale(W, 4.9, -2.3, s=.62, col='#ffe29a', strap='#c8963c'); bale(W, 5.75, -2.45, s=.62, col='#ffe29a', strap='#c8963c'); bale(W, 5.3, -2.4, y=.45, s=.55, col='#ffe29a', strap='#c8963c'); [W.add([ell((x, .09, -.78), .055, .09, .10), ell((x, .05, -.70), .05, .045, .08)], '#3c80a6', res=.4) for x in (2.42, 2.56)]
W.house(5.9, -4.8, w=3.4, d=3, wh=2.5, rh=4.0, wall=('planks', '#e88c74'), roof=('shingle', '#8fa8c4'), ridge='#6a84a4'); W.door(5.9, -4.8, 1.3, 1.7, CR); [W.box((5.9, .87, -4.74), (.06, 1.75, .02), '#e88c74', rot=(0, 0, a)) for a in (35, -35)]; W.window(5.9, 2.75, -4.8, .7, .6)
W.tree(-5.2, -3.6, 1.15); W.tree(3.4, -4.2, 1.05); wheat(W, -6.6, -4.3, -4.6, -3.6) if False else None; pt(W, -.95, -.55, .17, .26, '#4a88a6', fl='#ffd85a') if False else None; vegbasket(W, 1.55, -1.28, 'egg', .17, .17); W.sack(2.2, -1.4, .34)
# ── c · vườn mô hình khổng lồ
W.zone('c')
W.paving(-3.3, 3.3, -2.7, -.1, 'floortile', '#f4ead8'); lupgate(W, 0, -2.75, 1.42, 1.72); YP = plinth(W, -1.25, -1.35, .92); plinth(W, 1.25, -1.35, .92, c1='#4a94b0'); W.mark('mamchin', -1.25, YP, -1.35); W.mark('mamsong', 1.25, YP, -1.35)
W.sign('Trứng chín', (-1.25, .40, -.30), .9, .24, post=True); W.sign('Trứng sống', (1.25, .40, -.30), .9, .24, post=True, bg='#5a9cb4', edge='#3c7c98')
for x, c in ((-3.35, ('#f27a6a', '#ffd85a')), (3.35, ('#5a9cc0', '#a8dc8c'))): flagpole(W, x, -2.3, 2.45, c)
W.bunting((-3.3, 2.3, -2.3), (-1.3, 2.75, -2.7), 6, .2); W.bunting((1.3, 2.75, -2.7), (3.3, 2.3, -2.3), 6, .2); W.fence(-6.2, -2.0, -3.7, -2.0, 'hedge'); W.fence(3.7, -2.0, 6.2, -2.0, 'hedge')
for s in (-1, 1): rosebush(W, s * 4.3, -1.15) if False else shr(W, s * 4.35, -1.2, .42, fl=('#f29eb6', '#ffd85a')[s > 0]); W.bench(s * 5.4, -1.2, 1.25, '#4a90b0'); pt(W, s * 2.95, -.35, .2, .32, ('#e8a878', '#4a88a6')[s > 0], fl=('#ffd85a', '#f29eb6')[s > 0]); W.tree(s * 4.8, -3.6, 1.1); W.tree(s * 7.0, -2.9, 1.0)
gazebo(W, -5.6, -4.9, 1.1, 1.9, '#5f94b8'); W.house(5.8, -5.6, w=3.0, d=2.8, wh=2.2, rh=3.7, wall=('clapboard', '#fff0d0'), roof=('tiles', '#ec8a74')); W.window(5.2, 1.3, -5.6, .7, .8, shutters=TE); W.door(6.5, -5.6, .8, 1.6, BL)
[W.add([cyl((x, 0, -2.45), (x, .36, -2.45), .10, .08), ell((x, .40, -2.45), .12, .05, .12)], '#c8d8e4', 'trim', res=.4) for x in (-2.55, 2.55)]
W.zone('all', 0); W.orchard(n=6); forest_dry(W, .75, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
