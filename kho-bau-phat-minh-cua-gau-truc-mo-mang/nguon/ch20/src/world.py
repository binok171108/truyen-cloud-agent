import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch20', zones=dict(a=-12.5, b=0, c=13), theme='winter', seed=20, path='board')
winterize(W); TEAL, BLUE = '#458a88', '#3c80a6'
# ── a · sân khấu nhỏ có đèn dây trong tuyết
W.zone('a')
W.box((.6,.12,-1.75), (4.3,.26,2.5), '#ffffff', 'wood', 'deck'); W.box((.6,.12,-.49), (4.34,.27,.05), '#c87860', 'trim'); [W.box((-1.2+.6*k,.13,-.455), (.34,.12,.02), '#ffe2a0', 'trim') for k in range(7)]; W.deck(-1.55,2.75,-3.0,-.5,.25); W.clear(-1.6,2.8,-3.05,-.45)
for x in (-1.4, 2.6): W.box((x,1.35,-2.75), (.16,2.3,.16), '#fff4e4', 'trim'); W.box((x,1.2,-.72), (.12,2.0,.12), '#fff4e4', 'trim'); W.block(x,-2.75,.1); W.block(x,-.72,.09)
W.box((.6,2.56,-2.75), (4.5,.2,.2), '#5a9cb4', 'roof'); W.add([ell((.6,2.62,-2.75), 1.0,.36,.09)], '#5a9cb4', res=.6); W.add(extr(star(.2,.09), .06, (.6,2.76,-2.63)), '#ffd85a', res=.5)
def drape(x0, x1, y0, y1, z, c0, c1, n=30, gather=0):   # màn nhung có nếp
    V_ = []; m = n
    for j in range(6):
        t = j/5; g = gather*math.sin(t*math.pi)*.55
        for i in range(m+1): u = i/m; x = x0+(x1-x0)*u; x = x+(x1-x if gather > 0 else x0-x)*abs(g); V_.append((x, y1+(y0-y1)*t, z+.05*math.sin(u*(x1-x0)*13)))
    W.mesh(V_, [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(5) for i in range(m)], lambda P, n_: mix(c0, c1, ss(n_[:,0]*.8+n_[:,2]*.3, -.5, .7)), flip_to=(0,0,1), smooth_=True, bake=False)
drape(-1.35, 2.55, .26, 2.48, -2.86, '#4f7cb8', '#8cb8e0', 40); [W.add(extr(star(.09,.04), .015, (x,y,-2.74)), '#ffe690', res=.4) for x, y in ((-.6,1.9),(.2,2.15),(1.1,1.75),(1.8,2.1),(-.2,1.45),(1.5,1.35),(.6,1.6))]
drape(-1.4, -.75, .26, 2.46, -2.66, '#c8505c', '#f08c84', 12); drape(1.95, 2.6, .26, 2.46, -2.66, '#c8505c', '#f08c84', 12); [W.add(ell((x,1.15,-2.58), .36,.05,.09), '#f0c050', res=.4) for x in (-1.08, 2.28)]
for k in range(8): W.add(ell((-1.1+.485*k,2.4,-2.6), .26,.17,.05), ('#c8505c','#e87c74')[k%2], res=.42)
bulbline(W, (-1.4,2.22,-.72), (2.6,2.22,-.72), 11, .2); bulbline(W, (-1.4,2.22,-.72), (-1.4,2.4,-2.6), 6, .12); bulbline(W, (2.6,2.22,-.72), (2.6,2.4,-2.6), 6, .12)
rug2(W, .6, -1.45, 2.2, .9, '#e88a7a', '#fff2dc', '#5a9cb4', y=.25)
W.add([cyl((-.05,.25,-1.6), (-.05,.28,-1.6), .15), cap((-.05,.28,-1.6), (-.05,.82,-1.6), .014)], '#5a6c84', res=.45); W.add([ell((-.05,.9,-1.6), .055,.075,.055)], '#f0c050', res=.5); W.block(-.05,-1.6,.13)   # micro
W.add([box((1.75,.5,-2.15), .34,.25,.17,.02)], '#8c5c50', res=.5); W.box((1.75,.62,-1.95), (.6,.05,.16), '#fffaf0', 'trim'); [W.box((1.52+.075*k,.65,-1.95), (.03,.03,.1), '#4a4458', 'trim') for k in range(7)]; W.block(1.75,-2.1,.36,.24); W.add(cyl((1.75,.25,-1.72), (1.75,.5,-1.72), .13), '#5a9cb4', res=.5); W.vase(1.98,.75,-2.15,'#f0c050','#f27a8a',.8)   # đàn nhỏ, ghế
W.sign('Sân khấu tuyết', (.6, 2.98, -2.6), 1.6, .32, bg='#3f6c9c', edge='#2f5480') if 0 else W.sign('Sân khấu tuyết', (-2.5, 1.0, -1.0), 1.25, .32, bg='#4a7cac', edge='#355c84', post=True)
W.steps(-1.95, -1.0, .5, 1); W.bench(-3.55, -1.5, 1.2, '#5a94b0'); snowtop(W, -3.55, .46, -1.5, 1.1, .32, .05)
W.house(-4.9, -3.4, w=3.2, d=3, wh=2.2, rh=3.9, wall=('clapboard', '#ffe6cc'), roof=('tiles', '#d8806c')); W.window(-5.65, 1.25, -3.4, .65, .8, shutters=TEAL, glow=True); W.door(-4.15, -3.4, .85, 1.7, BLUE, arch=True); W.add(ring((-4.15,1.25,-3.3), .17,.05, axis='z', n=14), '#5a9c6c', res=.4); [W.ball((-4.15+.17*math.cos(a),1.25+.17*math.sin(a),-3.24), .032, '#e8584c', res=.25) for a in (.6,1.9,3.1,4.4,5.6)]; W.steps(-4.15, -3.1, 1.1, 2); icicles(W, -6.6, -3.2, 2.12, -3.05)
W.house(4.45, -4.4, w=2.6, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#dcebf2'), roof=('shingle', '#8c7cb4')); W.window(3.85, 1.2, -4.4, .5, .75, glow=True, shutters='#c8606c'); W.window(5.05, 1.2, -4.4, .5, .75, glow=True, shutters='#c8606c')
W.lamp(3.35, -.75, 1.95, '#4f7494'); W.lamp(-1.75, -2.4, 1.95, '#4f7494'); W.fence(3.3, -2.5, 5.4, -2.5); W.fence(-7.3, -2.2, -5.6, -2.2)
for x, z, s in ((3.0,-3.9,.95), (-6.9,-3.0,1.15), (-2.3,-4.6,1.2), (2.6,-5.0,1.3)): W.tree(x, z, s, 'pine')
for x, z, w in ((-1.9,-.62,.4), (3.05,-1.3,.45), (-4.6,-1.05,.5), (4.6,-1.4,.6), (-6.2,-1.4,.55), (5.9,-2.2,.7)): drift(W, x, z, w)
# ── b · xưởng ở Menlo Park, tháng mười hai năm 1877
W.zone('b')
W.room(.15, -.4, w=5.2, d=2.75, h=2.3, wall=('clapboard', '#fff2da'), floor=('deck', '#ffffff'), roof=('slate', '#8fb0c8'), rtype='shed', side=.6, posts='#fffaf0', beam='#4f86a4', back_window=[(-1.5, 1.5, .8, .85), (1.35, 1.5, .8, .85)])
zw = -3.11; W.curtain(-1.35, 1.5, zw, .8, .85, '#f0b86c'); W.curtain(1.5, 1.5, zw, .8, .85, '#f0b86c'); W.shelf(-2.0+.02, -2.92, .0001, .1, .1, 1, fill='none') if 0 else None
W.wallshelf(.08, 1.95, zw, 1.15, 'jars', '#c08e64'); W.wallshelf(.08, 1.6, zw, 1.15, 'jars', '#c08e64'); W.wallshelf(.08, 1.25, zw, 1.15, 'mix', '#c08e64')
W.shelf(2.35, -2.9, .7, 1.8, .32, 4, fill='jars', col='#d8b080'); W.shelf(-2.05, -2.9, .6, .8, .3, 2, fill='boxes', col='#d8b080', block=True); W.clock(-2.05, 1.85, zw, .17, '#e0705c')
W.box((.1,.42,-2.86), (2.4,.78,.46), '#7cb0bc', 'wood'); W.box((.1,.83,-2.86), (2.5,.06,.52), '#fff2dc', 'wood'); W.block(.1,-2.86,1.25,.28)
[W.add([cyl((-.9+.17*k,.86,-2.86), (-.9+.17*k,1.02,-2.86), .06)], ('#a8d8e4','#c8e4c0')[k%2], res=.42) for k in range(5)]; [W.add([cyl((-.9+.17*k,1.02,-2.86), (-.9+.17*k,1.06,-2.86), .03)], '#d8a850', res=.35) for k in range(5)]; W.add(tube([(-.9,1.07,-2.86), (-.6,1.14,-2.8), (-.2,1.07,-2.86)], .009), '#e0705c', res=.25)   # giá pin
W.add([box((.75,.9,-2.84), .1,.05,.08,.01), cap((.66,.98,-2.84), (.86,.96,-2.84), .012), cyl((.68,.95,-2.84), (.68,1.0,-2.84), .02)], '#d8a850', res=.4)   # máy điện báo
[W.add([cap((-2.3+.0*k,1.45-.0*k,zw+.05), (-2.3,1.2,zw+.05), .014)], '#8e6656', res=.3) for k in (0,)]; W.add([box((-2.3,1.18,zw+.05), .06,.03,.03,.006)], '#8aa4bc', res=.4)
W.table(-.1, -1.5, 2.5, .74, .56, col='#e6c094', leg='#5a8ca4', id='banMay'); rug2(W, -.1, -.88, 2.5, .72, '#c8607a', '#fff2dc', '#5a7cb4'); gaslamp(W, -1.15, 1.72, -1.6); gaslamp(W, .95, 1.72, -1.6)
W.cyl((-2.05,.05,-1.55), .24, .62, '#5a6c84', res=.6); W.cyl((-2.05,.67,-1.55), .27, .05, '#4a5c78', res=.6); W.cyl((-2.05,.72,-1.62), .07, 1.65, '#5a6c84', res=.4); W.box((-2.05,.36,-1.3), (.22,.2,.04), '#ffb060', 'trim'); W.box((-2.05,.36,-1.275), (.2,.18,.02), '#ffb45c', 'glow'); W.block(-2.05,-1.55,.29)   # lò sưởi
W.sign('Xưởng Menlo Park 1877', (.15, 2.5, .02), 2.4, .34, bg='#4f86a4', edge='#366480'); icicles(W, -2.7, 3.0, 2.3, .02, 20)
W.house(-5.1, -3.2, w=3.1, d=4.6, wh=2.9, rh=4.2, wall=('clapboard', '#fbfaf6'), roof=('slate', '#7c94b8')); [W.window(x, y, -3.2, .5, .75, glow=True) for x, y in ((-6.0,2.2), (-5.1,2.2), (-4.2,2.2), (-6.0,1.0), (-4.2,1.0))]; W.door(-5.1, -3.2, .8, 1.6, BLUE); W.box((-5.1,1.72,-2.9), (1.4,.07,.65), '#7c94b8', 'roof'); [W.box((-5.1+q*.6,.85,-2.65), (.07,1.7,.07), '#fffaf0', 'trim') for q in (-1,1)]
W.house(4.95, -4.3, w=3.2, d=3, wh=2.2, rh=3.3, axis='x', wall=('brick', '#f2c4b0'), roof=('slate', '#8c9cc0'), chimney=(1.0, 0)); W.window(4.15, 1.2, -4.3, .65, .8, glow=True); W.window(5.75, 1.2, -4.3, .65, .8, glow=True); W.door(4.95, -4.3, .75, 1.55, '#c86a5c')
for x in (3.55, 7.1):   # cột điện báo
    W.cyl((x,0,-2.0), .06, 2.9, '#8c6c60', prof='wood', res=.4); W.box((x,2.6,-2.0), (.8,.07,.07), '#8c6c60', 'wood'); [W.ball((x+q,2.68,-2.0), .04, '#8cd0e0', res=.28) for q in (-.33,.33)]; W.block(x,-2.0,.1)
W.add(tube([(3.22+3.55*t,2.7-.28*math.sin(math.pi*t),-2.0) for t in np.linspace(0,1,7)], .008), '#5a5c78', res=.2); W.add(tube([(3.88+3.55*t,2.7-.28*math.sin(math.pi*t),-2.0) for t in np.linspace(0,1,7)], .008), '#5a5c78', res=.2)
W.fence(3.2, -2.45, 6.3, -2.45); W.fence(-6.7, -2.1, -3.0, -2.1, gap=(-5.7, -4.5)); W.crate(3.2, -.95, .44, col='#8fb8c8'); W.barrel(3.65, -1.15, .22, .46); snowtop(W, 3.65, .47, -1.15, .44, .44, .06); snowtop(W, 3.2, .42, -.95, .46, .46, .06)
for x, z, w in ((-3.0,-.75,.45), (4.6,-1.4,.6), (-4.3,-1.5,.5), (-6.6,-1.3,.6), (5.8,-1.7,.6), (2.95,-.3,.3)): drift(W, x, z, w)
W.tree(6.9, -5.2, 1.2, 'pine'); W.tree(-2.9, -5.6, 1.2)
# ── c · tòa báo ở New York, mọi người vây quanh nghe máy
W.zone('c')
W.room(0, -.35, w=5.4, d=2.9, h=2.35, wall=('clapboard', '#e2f0ec'), floor=('floortile', '#f2e6d8'), roof=('slate', '#8c9cc0'), rtype='flat', side=.62, posts='#fff4e0', beam=TEAL, back_window=[(-1.55, 1.5, .9, .95), (1.55, 1.5, .9, .95)])
zw = -3.21; W.curtain(-1.55, 1.5, zw, .9, .95, '#c8607a'); W.curtain(1.55, 1.5, zw, .9, .95, '#c8607a'); W.box((0,.45,zw+.01), (5.3,.8,.03), '#7fb4b4', 'trim'); W.box((0,.87,zw+.03), (5.3,.06,.07), '#fffaf0', 'trim')
def front(x, y, w=.42, h=.56, c='#fff8e6'):   # trang báo đóng khung
    W.box((x,y,zw+.02), (w+.07,h+.07,.03), '#c89a62'); W.box((x,y,zw+.04), (w,h,.015), c, 'trim'); W.box((x,y+h*.38,zw+.052), (w*.8,.05,.008), '#5a5470', 'trim'); W.box((x-w*.2,y+h*.06,zw+.052), (w*.42,h*.34,.008), '#8cb4cc', 'trim'); [W.box((x+w*.23,y+h*(.2-.09*k),zw+.052), (w*.34,.012,.006), '#a89ca8', 'trim') for k in range(5)]; [W.box((x,y-h*(.2+.08*k),zw+.052), (w*.8,.012,.006), '#a89ca8', 'trim') for k in range(3)]
front(-.42, 1.55); front(.12, 1.55); front(.66, 1.55) if 0 else None; W.clock(.62, 1.72, zw, .19, '#e0a84c')
W.shelf(-2.35, -3.0, .5, 1.7, .32, 4, fill='books', col='#c89868'); W.shelf(2.35, -3.0, .5, 1.7, .32, 4, fill='boxes', col='#c89868')
def press(x, z):   # máy in tay
    W.add([box((x,.42,z), .34,.05,.3,.012), box((x-.3,.6,z), .05,.6,.07,.012), box((x+.3,.6,z), .05,.6,.07,.012), box((x,1.2,z), .4,.07,.09,.02)], '#4a7c94', res=.5); W.add([cyl((x,.72,z), (x,1.15,z), .045)], '#d8a850', res=.5); W.box((x,.7,z), (.46,.06,.4), '#5a6c84'); W.add([cap((x,1.0,z+.05), (x+.4,1.02,z+.28), .018), ball((x+.42,1.02,z+.29), .035)], '#c86a5c', res=.4); W.box((x,.49,z+.02), (.5,.03,.44), '#fff8e6', 'trim'); [W.box((x+q*.28,.2,z+r*.22), (.08,.4,.08), '#4a7c94') for q in (-1,1) for r in (-1,1)]; W.block(x, z, .42, .32); W.clear(x-.4,x+.4,z-.3,z+.3)
press(2.05, -1.95); W.add([box((-2.15,.05+.07+.14*k,-1.75), .24-.01*k,.068,.17,.01) for k in range(4)], stripes('#fff8e6', '#d8ccc0', 30, 1, .3), res=.5); W.add([box((-2.15,.05+.07+.14*k,-1.75), .025,.07,.175,.004) for k in range(4)], '#c86a5c', res=.4); W.block(-2.15,-1.75,.27,.2)   # chồng báo
W.table(0, -1.6, 2.0, .74, .56, col='#d8a878', leg='#5a7c98', id='banNghe'); rug2(W, 0, -.95, 2.8, .7, '#5a8cb4', '#fff2dc', '#e0a050'); gaslamp(W, -.9, 1.78, -1.7); gaslamp(W, .9, 1.78, -1.7)
W.sign('Tòa báo ở New York', (0, 2.62, .04), 2.1, .34, bg=TEAL, edge='#2f6a70'); icicles(W, -2.8, 2.8, 2.36, .06, 20)
def town(x, z, w, h, col, dc=BLUE, n=3, top='#fffaf0', awn=None):   # nhà phố gạch bậc thềm, mái phẳng có gờ
    d = 2.8; W._walls(x-w/2, x+w/2, z, z-d, h, h, 'n', 'brick', col); W.box((x,h+.06,z-d/2+.06), (w+.22,.16,d+.2), top, 'roof'); [W.box((x-w/2+.15+k*(w-.3)/6,h-.1,z+.06), (.08,.16,.12), top, 'trim') for k in range(7)]
    for k in range(n):
        cx = x+(k-(n-1)/2)*w/n*.92
        if k == n-1: W.door(cx, z, .66, 1.35, dc, y=.28); W.steps(cx, z+.5, .8, 2); W.box((cx,.14,z+.12), (.8,.28,.26), '#e8dccc', 'stone')
        else: W.window(cx, 1.05, z, .46, .75, glow=True)
        W.window(cx, 2.15, z, .46, .7, glow=True); W.box((cx,1.62,z+.06), (.62,.07,.1), top, 'trim') if k < n-1 else None
    if awn: W.awning(x-w*.16, 1.7, z+.05, w*.6, .45, awn, '#fffaf0', .18, 6)
    W.clear(x-w/2-.1, x+w/2+.1, z-d-.1, z+.15); W.block(x, z-d/2, w/2+.06, d/2+.06)
town(4.9, -3.2, 2.6, 2.75, '#f0bca4'); town(7.7, -3.5, 2.6, 2.6, '#f4d8b8', '#7a5c9c', awn='#4f94ac'); town(-5.0, -3.3, 2.7, 2.7, '#f4ccb4', '#3f7a5c')
W.lamp(3.3, -.75, 2.0, '#4f7494'); W.lamp(-3.35, -.75, 2.0, '#4f7494')
def carriage(x, z):   # xe trượt tuyết
    W.add([box((x,.42,z), .52,.16,.28,.09), box((x-.36,.68,z), .13,.2,.28,.07)], '#c85c5c', res=.5); W.add([box((x+.05,.56,z), .26,.05,.24,.03)], '#5a7cac', res=.45); [W.add(tube([(x-.62,.05,z+q*.24), (x+.45,.05,z+q*.24), (x+.68,.14,z+q*.24), (x+.74,.32,z+q*.24)], .025), '#d8a850', res=.35) for q in (-1,1)]; [W.box((x+a,.18,z+q*.24), (.04,.24,.04), '#d8a850') for a in (-.35,.3) for q in (-1,1)]; W.block(x, z, .7, .32); W.clear(x-.7,x+.75,z-.3,z+.3)
carriage(4.7, -1.4); W.bench(-4.7, -1.4, 1.2, '#5a94b0'); snowtop(W, -4.7, .46, -1.4, 1.1, .32, .05)
for x, z, w in ((-3.9,-.9,.45), (3.2,-1.6,.4), (6.0,-1.5,.6), (-6.2,-1.4,.55), (-2.95,-1.3,.3)): drift(W, x, z, w)
W.tree(6.4, -2.0, .9, 'pine'); W.tree(-6.9, -3.0, .9, 'pine')
W.zone('all', 0); W.orchard(kinds=('pine','round'), n=6, zr=(-13, -8.5)); W.forest(.7, kinds=('round','pine')); W.mountains('soft')
slim(W); W.finish(bake='nobake' not in sys.argv)
