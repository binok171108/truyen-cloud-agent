import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch17', zones=dict(a=-12, b=0, c=12), theme='spring', seed=17, path='brick', theme_over=dict(leaf=['#4f967c', '#8cc484', '#c6e098', '#fbeed0'], flowers=dict(pink=2.2, daisy=1.2, butter=.5)))
ROSE = ('#f0688c', '#ffb0a0', '#f8d070'); TEAL = '#458a88'; BLUE = '#3c80a6'
# ── a · vườn hồng, giàn hoa trắng
W.zone('a')
x0, x1, zf, zb, H = -.75, 2.95, -.55, -2.75, 2.2
W.paving(x0-.1, x1+.1, zb-.05, zf+.12, 'floortile', '#f2e4d8')
for x in (x0, (x0+x1)/2+.0, x1):
    for z in (zf, zb):
        if z == zf and x not in (x0, x1): continue
        W.box((x, H/2, z), (.12, H, .12), '#fffaf2', 'trim'); W.box((x, .1, z), (.2, .2, .2), '#fffaf2', 'trim'); W.block(x, z, .1)
for z in (zf, zb): W.box(((x0+x1)/2, H, z), (x1-x0+.7, .13, .09), '#fffaf2', 'trim')
for k in range(11): W.box((x0-.12+k*(x1-x0+.24)/10, H+.1, (zf+zb)/2), (.07, .1, zf-zb+.7), '#fffaf2', 'trim')
lattice(W, x0+.06, (x0+x1)/2-.06, .5, 1.95, zb+.02); lattice(W, (x0+x1)/2+.06, x1-.06, .5, 1.95, zb+.02)
W.fence(x0+.1, zb+.08, x1-.1, zb+.08, 'hedge')
G = ('#3f9458', '#9cd668')
leafy(W, [(x0-.1+k*.55, H+.26+.05*(k%2), zf-.1-.05*(k%3)) for k in range(8)], .27, G); leafy(W, [(x0+.1+k*.7, H+.28, zb+.3+.3*(k%3)) for k in range(6)], .3, G)
leafy(W, [(x1+.02, 1.95-.3*k, zf+.02) for k in range(4)], .16, G); leafy(W, [(x0-.03, 1.95-.36*k, zf+.03) for k in range(4)], .16, G); leafy(W, [(x0+.35, 1.2, zb+.1), (x0+.3, 1.65, zb+.1), (2.6, 1.15, zb+.1), (2.7, 1.7, zb+.1), (.95, 1.75, zb+.1)], .22, G)
for k in range(26): u = k/25; glob(W, x0-.25+u*(x1-x0+.5), H+.14+.24*W.rs.random(), zf+.1+.05*(k%2), .072, ROSE[k%2])
for k in range(5): glob(W, x1+.05*(-1)**k, 2.0-.24*k, zf+.17, .062, ROSE[k%2]); glob(W, x0-.05*(-1)**k, 1.95-.27*k, zf+.17, .062, ROSE[(k+1)%2])
for x, y in ((x0+.3,1.3),(x0+.42,1.68),(x0+.2,1.05),(2.55,1.2),(2.75,1.6),(2.5,1.75),(.9,1.8),(1.08,1.66),(2.72,1.0)): glob(W, x, y, zb+.3, .065, ROSE[0] if x < 1 else ROSE[1])
W.table(1.35, -1.55, 1.7, .62, .54, id='banVuon', col='#e6c094', leg='#5a94a8'); W.bench(-.05, -2.25, 1.1, '#5a94b0'); W.shelf(2.5, -2.4, .7, 1.25, .3, 3, fill='pots', col='#7fb4bc')
W.sign('Vườn hồng', (1.1, 2.74, -.12), 1.4, .32, bg='#458a88', edge='#2f6a70'); W.hanglamp(1.35, 1.68, -1.6, '#e8a04c', .35)
W.house(-4.3, -3.0, w=3.2, d=3, wh=2.15, rh=3.7, wall=('clapboard', '#fff0d8'), roof=('tiles', '#6f9fbe'), ridge='#4f82a4'); W.window(-5.1, 1.2, -3.0, .7, .85, shutters=TEAL, flowers=True); W.door(-3.45, -3.0, .85, 1.7, BLUE, arch=True); W.steps(-3.45, -2.7, 1.1, 2)
leafy(W, [(-2.8, .5+.38*k, -2.92) for k in range(5)], .2, G); [glob(W, -2.8+.1*(-1)**k, .5+.36*k, -2.74, .06, ROSE[k%3]) for k in range(6)]
paneroof(W, 4.6, -3.4, 2.2, 2.6, 1.7, 2.9); [pt(W, 4.0+.5*k, -3.15, .13, .2, '#e08a5c', ROSE[k%3]) for k in range(3)]
rosebush(W, -2.05, -1.5, .5, ('#f0688c', '#ffc0cc')); rosebush(W, 3.75, -1.55, .5, ('#ffb08c', '#ffe0a0')); rosebush(W, -4.6, -1.35, .44, ('#f8d070', '#fff0c0')); rosebush(W, 5.4, -1.25, .42, ('#f0688c',)); rosebush(W, -6.1, -1.9, .5, ('#f29eb6',))
W.add(lathe(curve([(.2,0),(.1,.08),(.07,.35),(.1,.5),(.32,.6),(.34,.65),(.28,.65),(.1,.57),(0,.57)],3), (-1.55,0,-2.6)), '#f4ece0', 'stone', res=.5); W.cyl((-1.55,.6,-2.6), .28, .02, '#8cd0e8', res=.5); W.block(-1.55, -2.6, .3); W.add([ell((-1.42,.7,-2.5), .07,.055,.05), ball((-1.35,.75,-2.48), .036)], '#5a9cc8', res=.4)
W.fence(-6.8, -2.3, -6.1, -2.3); W.fence(3.3, -2.35, 3.75, -2.35); W.tree(-6.9, -3.0, 1.1); W.tree(6.9, -2.3, 1.1); W.add(lathe([(.1,0),(.13,.2),(.13,.24),(.1,.24),(0,.05)], (2.05,.54,-1.45)), '#5a9cb4', res=.4); [W.add(cap((2.05+.03*k,.75,-1.45), (2.05+.07*k,1.02+.04*(k%2),-1.45), .008), '#5fae5c', 'foliage', res=.25) for k in (-1,0,1)]; [glob(W, 2.05+.07*k, 1.05+.04*(k%2), -1.43, .055, ROSE[k+1]) for k in (-1,0,1)]
# ── b · bếp nhà Dickson năm 1920
W.zone('b')
W.room(.1, -.4, w=5.2, d=2.65, h=2.25, wall=('clapboard', '#fff0d0'), floor=('floortile', '#e2efec'), roof=('slate', '#8cb0cc'), rtype='gable', rh=3.25, ridge='#5f84a8', side=.6, posts='#fffaf0', beam='#5f98a8', back_window=[(.55, 1.45, 1.05, .8)])
zw = -3.01; W.box((.1, .42, zw+.01), (5.1, .72, .03), '#9ccad0', 'trim'); W.box((.1, .8, zw+.03), (5.1, .06, .07), '#fffaf0', 'trim')
stove(W, -1.6, -2.65, pipe=2.25); W.curtain(.65, 1.45, zw, 1.05, .8, '#f29a8a'); Y = counter(W, .65, -2.72, 1.75); dish(W, .05, Y, -2.68); dish(W, .05, Y+.02, -2.68, .08, '#fff0c8'); W.vase(1.32, Y, -2.72, '#5a9cc0', '#f8c84a')
W.shelf(2.18, -2.82, .85, 1.85, .34, 4, fill='jars', col='#fff2dc'); W.wallshelf(-.55, 1.62, zw, .9, 'jars', '#c08e64'); W.wallshelf(-.55, 1.2, zw, .9, 'plants', '#c08e64'); W.clock(-1.62, 1.78, zw+.02, .17, '#e0705c'); W.picture(-2.18, 1.55, zw, .42, .36, 'fruit')
[W.add([cap((-2.3+.16*k,1.18,zw+.05), (-2.3+.16*k,1.0,zw+.05), .012), cyl((-2.3+.16*k,.94,zw+.06), (-2.3+.16*k,.94,zw+.03), .06)], ('#8aa4bc', '#e0a060', '#8aa4bc')[k], res=.35) for k in range(3)]
W.table(.1, -1.5, 2.3, .72, .56, col='#f0cfa0', leg='#5a94a8', id='banBep'); W.chair(-1.65, -1.55, 70, '#5a86ba'); W.chair(1.9, -1.45, -70, '#5a86ba'); rug2(W, .1, -.95, 2.5, .8, '#f0a08a', '#fff2dc', '#5a9cb4'); W.hanglamp(-.9, 1.74, -1.55, '#5fa8a0', .3)
W.box((-.78, .575, -1.5), (.42, .03, .28), '#c89058'); W.add([cap((-.9+.0*k,.61,-1.56+.07*k), (-.68,.61,-1.55+.07*k), .03, .012) for k in range(3)], '#f28c4c', res=.35); W.add([ell((-.93,.63,-1.56+.07*k), .045,.02,.02) for k in range(3)], '#6cb84c', 'foliage', res=.3); W.add([ball((-.62,.63,-1.4), .045), ball((-.72,.63,-1.38), .04)], '#e8584c', res=.4)
W.sign('Bếp nhà chú Dickson 1920', (.1, 2.52, .06), 2.5, .32, bg='#5f98a8', edge='#3f7484')
W.house(-4.75, -3.7, w=3.2, d=3, wh=2.3, rh=4.0, wall=('clapboard', '#dcebf0'), roof=('shingle', '#d8806c')); W.window(-5.5, 1.3, -3.7, .65, .85, shutters='#5f8fb0', flowers=True); W.door(-4.05, -3.7, .85, 1.75, '#c86a5c', arch=True); W.steps(-4.05, -3.4, 1.1, 2)
W.house(5.6, -4.2, w=3.4, d=3, wh=2.4, rh=3.4, axis='x', wall=('plaster', '#ffe4c8'), roof=('tiles', '#e4806c'), chimney=(.9, 0)); W.window(4.9, 1.4, -4.2, .7, .9, shutters=TEAL); W.window(6.4, 1.4, -4.2, .7, .9, shutters=TEAL)
W.fence(-6.4, -1.75, -3.1, -1.75, gap=(-4.8, -3.8)); W.fence(3.1, -2.0, 6.3, -2.0, gap=(4.3, 5.2)); W.tree(-7.1, -2.3, 1.1); W.tree(3.9, -5.0, 1.2)
W.box((3.55, .5, -.75), (.08, 1.0, .08), '#fffaf0', 'trim'); W.add([box((3.55,1.08,-.75), .13,.1,.2,.05)], '#4f94ac', res=.5); W.box((3.7, 1.16, -.68), (.02, .16, .05), '#e8604c'); W.block(3.55, -.75, .14)
pt(W, -2.85, -.6, .2, .32, '#4a88a6', '#f27a8a'); pt(W, 3.0, -.95, .18, .28, '#4a88a6', '#ffd85a'); rosebush(W, 4.7, -1.45, .42, ('#ffb08c',)); rosebush(W, -4.0, -1.2, .42, ('#f29eb6',)); shr(W, -5.6, -1.3, .4, '#ffd85a')
# ── c · xưởng bông băng năm 1921
W.zone('c')
W.room(-.1, -.35, w=5.4, d=2.75, h=2.3, wall=('clapboard', '#e6f2e8'), floor=('deck', '#ffffff'), roof=('tiles', '#e08a74'), side=.6, posts='#fff2d8', beam='#458a88', back_window=[(-1.0, 1.55, .9, .75), (1.0, 1.55, .9, .75)])
zw = -3.06; W.curtain(-1.1, 1.55, zw, .9, .75, '#f0c060'); W.curtain(.9, 1.55, zw, .9, .75, '#f0c060'); W.clock(-.1, 1.8, zw, .19, '#e0705c'); W.wallshelf(-.1, 1.22, zw, .8, 'mix', '#c08e64')
W.shelf(-2.2, -2.85, 1.0, 1.85, .34, 4, fill='boxes', col='#d8b080'); W.shelf(2.05, -2.85, 1.0, 1.85, .34, 4, fill='cloth', col='#d8b080')
W.box((-.1, .4, -2.8), (2.3, .76, .5), '#7cb4bc', 'wood'); W.box((-.1, .8, -2.8), (2.4, .06, .56), '#fff2dc', 'wood'); W.block(-.1, -2.8, 1.2, .3)
for k in range(4): W.add(cyl((-.98+.32*k,.92,-2.95), (-.98+.32*k,.92,-2.62), .09), '#fffaf2', res=.45); W.add(cyl((-.98+.32*k,.92,-2.625), (-.98+.32*k,.92,-2.6), .035), '#e8a878', res=.4)
W.books(.75, .83, -2.75, 4); W.teaset(.4, .83, -2.7, '#e88a78', .9)
W.table(-.1, -1.45, 2.1, .72, .56, col='#e8c090', leg='#5a7c94', id='banXuong'); rug2(W, -.2, -.85, 2.6, .7, '#7ab4c8', '#fff2dc', '#e88a7a'); W.hanglamp(-.95, 1.72, -1.5, '#e0705c', .4); W.hanglamp(.6, 1.72, -1.5, '#e0705c', .4)
bale(W, -2.3, -1.75, s=.58); bale(W, -2.3, -1.75, .47, .46, yaw=8); W.crate(2.2, -1.3, .42, col='#e6bc84')
W.sign('Xưởng bông băng 1921', (-.1, 2.55, .06), 2.3, .33, bg='#458a88', edge='#2f6a70')
W.house(5.5, -3.9, w=4.0, d=3.2, wh=3.2, rh=3.9, axis='x', wall=('brick', '#f4c4ac'), roof=('slate', '#8fb0cc'), chimney=(1.2, 0)); [W.window(4.25+.85*k, y, -3.9, .5, .72) for k in range(4) for y in (1.0, 2.35) if not (k == 1 and y == 1.0)]; W.door(5.1, -3.9, .8, 1.5, BLUE)
truck(W, -4.35, -1.5, flip=-1); bale(W, 4.1, -1.35, s=.62, yaw=-6); bale(W, 5.0, -1.5, s=.62, yaw=8); bale(W, 4.5, -1.42, .48, .54, yaw=4); W.crate(3.45, -.95, .4, col='#9cc0c8')
W.lamp(-3.05, -.7, 2.0, '#4f7c94'); pt(W, 2.85, -.65, .2, .32, '#4a88a6', '#f29eb6'); W.fence(5.9, -1.9, 7.0, -1.9); rosebush(W, 6.2, -1.25, .42, ('#f0688c',)); rosebush(W, -6.3, -1.2, .4, ('#f8d070',)); W.tree(7.5, -2.8, 1.15); W.tree(-7.2, -2.7, 1.0); W.tree(3.0, -5.4, 1.15)
W.zone('all', 0); W.orchard(n=6); W.forest(.9); W.mountains('soft')
slim(W); W.finish(bake='nobake' not in sys.argv)
