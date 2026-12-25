import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch14', zones=dict(a=-12.5, b=0, c=12.5), theme='autumn', seed=14, path='board', theme_over=dict(pathcol='#fff0dc'))
R_ = random.Random(14)
def bottles(x0, x1, y, z, cols=('#7cc4d8','#e8a45c','#8cc890','#e88a7a','#b8a4e0','#f2d06a'), s=1.0):   # a row of chemist's jars on a shelf
    x = x0; k = 0
    while x < x1:
        r = R_.uniform(.034,.05)*s; h = R_.uniform(.1,.17)*s; c = cols[(k*3+int(y*10)) % len(cols)]; W.cyl((x+r,y,z), r, h, c, res=.3); W.cyl((x+r,y+h,z), r*.55, .035*s, '#c49464', res=.25); x += 2*r+R_.uniform(.02,.05); k += 1
def plank(x, y, z, w, d=.22, col='#c89460'): W.box((x,y-.018,z+d/2), (w,.036,d), col); [W.box((x+s*w*.4,y-.09,z+.05), (.035,.12,.09), col) for s in (-1,1)]
def carved(x, z, r, y=0, yaw=0):   # smiling pumpkin lantern
    W.add([ell((x+math.cos(a)*r*.38, y+r*.72, z+math.sin(a)*r*.38), r*.62, r*.72, r*.62) for a in np.linspace(0, 6.283, 6, endpoint=False)], lambda P, n: mix('#d86a34', '#ffb05c', ss(n[:,1]*.6+n[:,2]*.5, -.5, .9)), res=.36); W.add(cap((x,y+r*1.35,z), (x+.02,y+r*1.62,z), .022), '#6c8a4c', res=.35); f = z+r*.98
    for s in (-1, 1): W.add(extr([(-.05*r*4,-.03*r*4), (.05*r*4,-.03*r*4), (0,.05*r*4)], .05, (x+s*r*.32,y+r*.9,f-.02)), '#ffd878', 'glow', res=.4)
    W.add(extr([(-.42*r,.06*r), (-.2*r,-.12*r), (.2*r,-.12*r), (.42*r,.06*r), (.16*r,-.02*r), (-.16*r,-.02*r)], .05, (x,y+r*.5,f-.005)), '#ffd878', 'glow', res=.4); W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r)
# ── a · hiên nhà Doozie trong đêm
W.zone('a')
W.house(-3.6, -3.0, w=3.3, d=3.0, wh=2.25, rh=3.9, wall=('clapboard', '#ffe8c4'), roof=('shingle', '#e08a70'), chimney=(.9, -.3)); W.window(-4.3, 1.25, -3.0, .7, .85, shutters='#458a88', glow=True, flowers=True); W.door(-2.95, -3.0, .82, 1.7, '#3c80a6', arch=True)
W.room(.85, -.6, w=4.2, d=2.3, h=2.14, wall=('clapboard', '#ffeed0'), floor=('deck', '#ffffff'), roof=('shingle', '#e08a70'), back_window=[(-1.25, 1.42, .75, .75), (1.25, 1.42, .75, .75)], side=.5, posts='#fffaf0', beam='#4a90a0')
W.curtain(-.4, 1.42, -2.86, .75, .75, '#7ab8c8'); W.curtain(2.1, 1.42, -2.86, .75, .75, '#7ab8c8'); W.picture(.85, 1.6, -2.86, .62, .46, 'star', '#c89a62'); W.wallshelf(.85, 1.12, -2.86, .9, 'books', '#c49464')
# sofa with cushions
W.box((.75, .3, -2.35), (1.75, .26, .62), '#5a94b4', r=.05); W.box((.75, .62, -2.62), (1.75, .5, .2), '#6aa6c4', r=.07); [W.box((.75+s*.86, .42, -2.36), (.18, .42, .62), '#4a84a6', r=.06) for s in (-1,1)]; W.add(box((.3,.56,-2.42), .17,.15,.07,.05,(-18,14,8)), '#f2b84c', res=.5); W.add(box((1.2,.56,-2.42), .17,.15,.07,.05,(-18,-12,-6)), '#f08a78', res=.5); W.block(.75, -2.42, .95, .36); W.clear(-.2, 1.7, -2.8, -2.0)
W.table(-.75, -1.75, .8, .55, .46, id='banTra', col='#d8a878', leg='#8e6656'); W.teaset(-.8, .51, -1.78, '#f0a45c', 1.05); W.shelf(2.55, -2.62, .68, 1.1, .28, 3, fill='books', col='#d8b080'); W.vase(2.5, 1.15, -2.62, '#5a9cb4', '#f2a04c', 1.1); rug(W, .75, -1.3, 2.1, .85, '#e8907c', '#fff2dc', '#5a9cb4')
W.sign('Hiên nhà Doozie', (.85, 2.44, -.13), 1.65, .32, bg='#4a90a0', edge='#2f6a7a')
for k in range(7): t = k/6; W.lantern(-1.15+4.0*t, 1.93-.16*math.sin(math.pi*t), -.5, .072, ('#f2a04c','#f27a6a','#f6cf5e')[k % 3])
W.add(tube([(-1.25+4.2*t, 2.06-.16*math.sin(math.pi*t), -.5) for t in np.linspace(0,1,9)], .008), '#7a5c5c', res=.2)
carved(-1.75, -.75, .24); carved(-2.15, -1.1, .17); carved(3.45, -.6, .22); W.fence(-6.8, -1.9, -5.4, -1.9); W.tree(4.9, -2.5, 1.15); W.tree(-6.6, -2.9, 1.1); W.bench(4.35, -1.0, 1.15); pt(W, -5.05, -1.3, .2, .32, '#4a88a6', fl='#ffd85a'); brl(W, 3.45, -1.45, .2, .42, '#5a9ab4'); shr(W, -5.6, -2.5, .42, c=('#a8683c','#f2c05c'))
# ── b · xưởng Menlo Park tháng 10 năm 1879
W.zone('b')
W.room(0, -.3, w=5.6, d=2.95, h=2.32, wall=('clapboard', '#fff6e2'), floor=('deck', '#fff4e0'), roof=('shingle', '#9aaccc'), rtype='gable', rh=3.45, back_window=[(-1.75, 1.52, .7, 1.0), (0, 1.52, .7, 1.0), (1.75, 1.52, .7, 1.0)], side=.6, posts='#fbf6ea', beam='#4f86a0', ridge='#7484a8')
for x in (-.88, .88): [(plank(x, y, -3.22, .92), bottles(x-.42, x+.38, y, -3.1)) for y in (1.12, 1.46, 1.8)]
for x in (-2.42, 2.42): [(plank(x, y, -3.22, .52), bottles(x-.22, x+.16, y, -3.1)) for y in (1.12, 1.5, 1.86)]
W.table(-.1, -1.4, 2.5, .66, .56, id='banDen', col='#d8a878', leg='#4a86a6')
W.table(-2.2, -2.72, 1.05, .5, .62, col='#c89460', leg='#8e6656'); W.table(2.2, -2.72, 1.05, .5, .62, col='#c89460', leg='#8e6656')
# battery jars in a wooden rack
W.box((2.2, .7, -2.7), (.92,.06,.36), '#8e6656')
for k in range(5):
    x = 1.86+.17*k; W.cyl((x,.72,-2.7), .068, .2, '#9cd4dc', res=.4); W.cyl((x,.9,-2.7), .02, .1, '#d98a5c', res=.3); W.cyl((x+.045,.9,-2.7), .012, .08, '#b8c8d4', res=.3)
W.add(tube([(1.87+.17*k/2, 1.0+(.035 if k % 2 else 0), -2.7) for k in range(9)], .008), '#d98a5c', res=.2)
# small iron oven with a chimney pipe, minded by the grown-ups
W.box((-2.2, .84, -2.7), (.5,.4,.38), '#5c7490', r=.03); W.box((-2.2, .82, -2.5), (.3,.22,.03), '#465c78'); W.box((-2.2, .8, -2.48), (.2,.09,.02), '#ffb050', 'glow'); W.add([cap((-2.05,1.02,-2.74), (-2.05,2.3,-2.74), .05)], '#6f86a0', res=.4); W.add([cyl((-1.8,.67,-2.62), (-1.8,.82,-2.62), .05)], '#e8a45c', res=.4)
W.hanglamp(-1.15, 1.8, -1.55, '#4f86a0', .32); W.hanglamp(1.15, 1.8, -1.55, '#4f86a0', .32); W.clock(1.75, 2.13, -3.22, .13, '#e8a04c')
W.chair(-2.35, -1.6, 60, '#5a86ba'); W.crate(2.4, -1.55, .4, col='#e2b880'); W.books(2.4, .42+.03, -1.55, 3, 1.1, lying=True); rug(W, 0, -.72, 2.3, .56, '#7a9cc4', '#fff2dc', '#e8a05c')
W.sign('Xưởng Menlo Park 1879', (0, 2.5, .05), 2.35, .34, bg='#4f86a0', edge='#35647c')
W.house(-5.0, -3.8, w=2.9, d=2.6, wh=2.1, rh=3.6, wall=('clapboard', '#e6eef4'), roof=('shingle', '#8c9cc0'), chimney=(-.7, 0)); W.window(-5.55, 1.25, -3.8, .6, .8, glow=True, shutters='#e08a6c'); W.door(-4.45, -3.8, .75, 1.6, '#3c80a6', glow=True)
W.fence(-7.0, -1.8, -3.5, -1.8); W.lamp(3.5, -.75, 2.05, '#4c6484'); W.tree(5.0, -3.0, 1.2); W.tree(-6.6, -2.7, 1.0); carved(3.1, -.55, .2); pt(W, -3.15, -.5, .19, .3, '#4a88a6', fl='#f2a04c'); W.bench(4.6, -1.2, 1.2); shr(W, 6.1, -2.3, .42, c=('#a8683c','#f2c05c')); W.sack(-3.6, -1.1, .32)
# ── c · con phố nhỏ thắp đèn đêm cuối năm
W.zone('c')
def shopfront(x, z, w, name, wall, roof, door, awn, d=2.7, wh=2.35, rh=3.7):
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, wall=('clapboard', wall), roof=('shingle', roof)); W.door(x+w*.26, z, .72, 1.62, door, glow=True); W.window(x-w*.17, 1.12, z, w*.36, .95, glow=True); W.awning(x-w*.1, 2.05, z+.03, w*.72, .42, awn, '#fffaf0', .2, 7); W.sign(name, (x, 2.55, z+.08), min(1.35, w*.5), .28, bg=door, edge='#5a4a5c')
shopfront(-3.55, -2.55, 2.7, 'Tiệm bánh', '#ffe8c8', '#e08a70', '#3c80a6', '#f27a6a'); shopfront(-.35, -2.75, 2.9, 'Nhà khách', '#e2f0ec', '#8c9cc0', '#c8604c', '#4a90a0', wh=2.5, rh=3.95); shopfront(2.95, -2.55, 2.7, 'Tiệm sách', '#fff2d8', '#7ca4b0', '#458a88', '#f2b84c')
W.window(-.35, 3.05, -2.75, .5, .5, glow=True); W.window(-3.55, 2.95, -2.55, .45, .42, glow=True)
W.add([lathe(curve([(0,0), (.07,.02), (.09,.05), (.0,.08)], 3), (-4.2+.24*k, .74, -2.35)) for k in range(4)], '#e8a45c', res=.35); W.box((-3.85, .7, -2.33), (1.1,.06,.3), '#c49464'); W.box((-3.85, .35, -2.36), (1.0,.66,.22), '#5a9ab0'); W.block(-3.85, -2.33, .55, .18)
W.box((2.5, .62, -2.3), (1.05,.06,.34), '#c49464'); W.box((2.5, .3, -2.32), (.95,.6,.24), '#5a86ba'); W.books(2.35, .65, -2.3, 7, 1.0); W.books(2.85, .65, -2.28, 3, 1.0, lying=True); W.block(2.5, -2.3, .53, .2)
W.paving(-5.6, 5.6, -2.5, -.14, 'paving', '#e6dcd8', .02)
for x in (-5.35, 5.2): carved(x, -1.2, .22)
pt(W, -1.6, -2.35, .2, .34, '#4a88a6', fl='#f2a04c'); pt(W, 1.05, -2.35, .2, .34, '#4a88a6', fl='#f2a04c'); W.bench(.0, -2.15, 1.2); W.tree(-6.3, -2.4, 1.15); W.tree(6.1, -2.6, 1.2); brl(W, 4.55, -2.1); W.crate(4.75, -1.55, .36)
W.house(8.6, -4.2, w=3, d=2.6, wh=2.2, rh=3.6, axis='x', wall=('clapboard', '#f4e0d4'), roof=('shingle', '#c88a80')); W.window(8.0, 1.25, -4.2, .65, .75, glow=True); W.window(9.2, 1.25, -4.2, .65, .75, glow=True)
W.zone('all', 0); W.orchard(n=6); W.forest(); W.mountains('soft'); W.bush(-19.0, -1.6, .5)
W.finish(bake='nobake' not in sys.argv)
