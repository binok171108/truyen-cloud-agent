import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch26', zones=dict(a=-13, b=0, c=13), theme='tropic', seed=26, path='tiles', theme_over=dict(beach=0, hill=.5))
STEEL = '#e8f0f4'; TEAL = '#3f8ca8'
W.zone('all', 0); W.water(-24, 24, -34, -2.35, y=-.16, shore=.7)
# ── bờ kè, lan can và ghế dọc sông (chung cho ba khu)
def quay(x0, x1):
    W.box(((x0+x1)/2, -.02, -1.72), (x1-x0, .34, .26), '#e8e2d4', 'stone'); W.box(((x0+x1)/2, .17, -1.72), (x1-x0, .06, .34), '#f6f0e2', 'stone'); n = int((x1-x0)/1.25)
    for k in range(n+1): x = x0+(x1-x0)*k/n; W.cyl((x, .18, -1.72), .035, .46, TEAL, res=.3); W.ball((x, .67, -1.72), .05, '#f2c458', res=.25)
    for y in (.36, .58): W.add(cyl((x0, y, -1.72), (x1, y, -1.72), .018), TEAL, res=.2)
    W.clear(x0, x1, -1.95, -1.4); W.block((x0+x1)/2, -1.72, (x1-x0)/2, .14)
def lamp2(x, z, h=2.0):   # riverside lamp with two round lights
    W.cyl((x, 0, z), .1, .14, TEAL, res=.35); W.cyl((x, 0, z), .038, h, TEAL, res=.3); W.add(cap((x-.3, h, z), (x+.3, h, z), .022), TEAL, res=.3)
    for s in (-1, 1): W.ball((x+s*.3, h+.14, z), .12, '#fff4dc', res=.4); W.ball((x+s*.3, h+.14, z), .125, '#ffe2a0', prof='glow', res=.4)
    W.block(x, z, .12); W.clear(x-.12, x+.12, z-.12, z+.12)
def lanternline(p0, p1, n, sag=.25, cols=('#f27a6a', '#ffd85a', '#5fb0c8', '#f29eb6', '#8ac46a')):
    pts = [(p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*math.sin(math.pi*t), p0[2]+(p1[2]-p0[2])*t) for t in np.linspace(0, 1, n+2)]; W.add(tube(pts, .01), '#8e6656', res=.2)
    for k, q in enumerate(pts[1:-1]): c = cols[k % len(cols)]; W.add(ell((q[0], q[1]-.15, q[2]), .1, .12, .1), c, res=.35); W.add(ell((q[0], q[1]-.15, q[2]), .103, .123, .103), lambda P, n, c=c: np.tile(np.asarray(mix(c, "#fff0c0", .42)).reshape(-1,3)[:1], (len(P),1)), 'glow', res=.35)
def tiles(x0, x1, z0=-1.6, z1=-.1, col='#dfe8ea'): W.paving(x0, x1, z0, z1, 'paving', col, .02)
def pier_(x, z, y): W.box((x, y/2-.5, z), (.5, y+1.0, 1.2), '#e4e0d8', 'stone'); W.box((x, .02, z), (.85, .34, 1.6), '#d4d0c8', 'stone')
def deckpiece(x0, x1, z, y, d=1.05): W.box(((x0+x1)/2, y, z), (x1-x0, .18, d), '#b8c4d0', 'stone'); W.box(((x0+x1)/2, y+.02, z+d/2), (x1-x0, .24, .06), STEEL, 'trim'); W.box(((x0+x1)/2, y+.2, z+d/2), (x1-x0, .03, .03), TEAL, 'trim'); W.box(((x0+x1)/2, y+.095, z), (x1-x0, .012, .05), '#fff6d8', 'trim')
def glints(x0, x1, z0, z1, n, cols, seed=1):   # long reflections of the town lights on the river
    r = random.Random(seed)
    for k in range(n): x = r.uniform(x0, x1); z = r.uniform(z0, z1); W.mesh([(x-.07, -.115, z), (x+.07, -.115, z), (x+.03, -.115, z-r.uniform(.9, 2.4)), (x-.03, -.115, z-r.uniform(.9, 2.4))], [(0,1,2,3)], r.choice(cols), 'glow', flip_to=(0,1,0), bake=False)
def lotus(x, z, c='#f29eb6', s=1.0):   # little lotus lamps floating on the river
    y = -.14; W.add([ell((x+math.cos(a)*.1*s, y+.05*s, z+math.sin(a)*.1*s), .06*s, .07*s, .035*s, (0, 90-math.degrees(a), 0)) for a in np.linspace(0, 6.283, 6, endpoint=False)], c, res=.24); W.add(ell((x, y+.075*s, z), .05*s, .07*s, .05*s), '#ffe9a8', res=.25); W.add(ell((x, y+.075*s, z), .054*s, .076*s, .054*s), '#fff0b0', 'glow', res=.25); W.mesh([(x-.16*s,-.125,z+.1), (x+.16*s,-.125,z+.1), (x+.07*s,-.125,z+.75*s), (x-.07*s,-.125,z+.75*s)], [(0,1,2,3)], '#ffd9a0', 'glow', flip_to=(0,1,0), bake=False)
def stool(x, z, c): W.add([lathe([(0,.27), (.13,.27), (.14,.24), (.10,.23), (.12,0), (.085,0), (.07,.2), (0,.2)], (x,.02,z))], c, res=.3); W.block(x, z, .14)
def ltable(x, z, c='#4a90b0'):   # low street table with two iced sweet soups
    W.cyl((x,.02,z), .05, .36, c, res=.3); W.cyl((x,.38,z), .3, .035, c, res=.5); W.block(x, z, .3)
    for dx, q in ((-.1,'#f2a0b4'), (.1,'#a8d48c')): W.add(lathe([(0,0), (.035,0), (.05,.11), (.042,.11), (0,.09)], (x+dx,.415,z)), q, res=.3); W.add([cap((x+dx,.49,z), (x+dx+.03,.62,z), .007)], '#fffaf0', res=.2)
def planter(x, z, w=1.3, fl=('#f27a90','#ffd85a','#fff4e0')):
    W.box((x, .16, z), (w, .28, .32), '#f4ead8', 'stone'); W.box((x, .31, z), (w+.05, .045, .37), TEAL, 'trim'); W.block(x, z, w/2, .17); W.clear(x-w/2, x+w/2, z-.2, z+.2)
    for k in range(int(w/.16)): q = x-w/2+.12+k*.16; W.add(ell((q, .42+.03*(k%2), z), .12, .12, .13), lambda P, n: mix('#3a8f5c', '#8fd468', ss(n[:,1], -.3, .8)), 'foliage', res=.24); W.ball((q+.03, .53+.03*(k%2), z+.05), .042, fl[k%len(fl)], res=.2)
def medal(x, z, r=.95, cs=('#5fb0c8','#fff4dc','#f2a05c','#fff4dc','#5fb0c8')):   # inlaid round floor pattern
    for k, c in enumerate(cs): W.mesh([(x+math.cos(a)*r*(1-k*.19)*1.25, .026+k*.003, z+math.sin(a)*r*(1-k*.19)*.52) for a in np.linspace(0, 6.283, 25)[:-1]], [tuple(range(24))[::-1]], c, 'stone', flip_to=(0,1,0))
def festoon(xs, z=-1.5, h=2.45, n=7):   # poles with strings of round paper lanterns between them
    for x in xs: W.cyl((x, 0, z), .035, h, '#a8744c', res=.3); W.ball((x, h+.04, z), .06, '#f2c458', res=.25); W.block(x, z, .1)
    for a, b in zip(xs[:-1], xs[1:]): lanternline((a, h-.05, z), (b, h-.05, z), n, .22)
def balloons(x, z, y=1.35):
    for k, c in enumerate(('#f27a6a','#ffd45c','#5fb0c8','#f29eb6','#8cc86a')): a = k*1.257; q = (x+math.cos(a)*.17, y+.12*(k%2)+.1, z+math.sin(a)*.1); W.add(ell(q, .125, .15, .125), lambda P, n, c=c: mix(c, '#ffffff', ss(n[:,1]*.7+n[:,2]*.4-n[:,0]*.3, .55, 1.0)*.7), res=.4); W.add(cyl((x, .75, z), (q[0], q[1]-.14, q[2]), .005), '#fffaf0', res=.15)
# ── a · công viên bờ sông
W.zone('a'); quay(-6.4, 6.4); tiles(-6.2, 6.2)
W.room(-2.7, -.55, w=3.3, d=1.9, h=2.15, wall=('clapboard', '#fff0cc'), floor=('floortile', '#dcecf0'), roof=('tiles', '#ee8a70'), rtype='gable', rh=3.25, side=.6, posts='#fffaf0', beam=TEAL, ridge='#c0584c', back_window=[(.75, 1.32, .8, .75)])
zw = -2.41; W.sign('Chòi vui chơi', (-2.7, 2.32, -.12), 1.5, .34, bg=TEAL, edge='#2f6c88'); W.rug(-2.7, -1.1, 1.7, .7, '#f2a05c', '#fff2dc', '#5a9cb4'); W.curtain(-1.95, 1.32, zw, .8, .75, '#f29eb6')
W.shelf(-3.85, -2.24, .75, 1.35, .26, 3, fill='mix', col='#e8c898'); W.picture(-2.85, 1.5, zw, .55, .42, 'boat'); W.table(-2.0, -2.0, 1.1, .4, .5, col='#e2bc88', leg='#5a9ab4'); W.teaset(-2.2, .5, -1.98, '#5fb0c8'); W.books(-1.7, .5, -2.0, 3, .9, True); W.hanglamp(-2.7, 1.72, -1.2, '#f2b84c', .3); W.clock(-3.15, 1.85, zw, .12)
lanternline((-4.2, 2.05, -.4), (-1.2, 2.05, -.4), 6, .12)
lamp2(4.05, -1.35); lamp2(-5.0, -1.3); W.bench(3.05, -1.3, 1.2, '#4a90b0'); festoon((-.72, 1.75, 3.9), -1.52, 2.4, 6); medal(.95, -.72, 1.15); balloons(2.2, -1.42); W.crate(2.2, -1.42, .3, y=.02, col='#e2b886'); [lotus(x, z, c, 1.2) for x, z, c in ((1.1,-3.0,'#f29eb6'), (2.9,-3.6,'#ffd0a0'), (-.3,-3.4,'#ffd0a0'), (3.7,-2.9,'#f29eb6'))]; W.table(.95, -.72, 1.15, .62, .45, id='banCau', col='#f2dcb0', leg='#5a9ab4')
# carp fountain
W.cyl((5.2, 0, -.95), .62, .2, '#e8e2d4', prof='stone', res=.6); W.cyl((5.2, .2, -.95), .53, .015, '#8fd4ee', res=.6); W.add([ell((5.2,.62,-.95), .16,.32,.13,(0,0,14)), ell((5.12,.9,-.95), .13,.13,.12), extr([(-.05,0), (.22,.14), (.16,-.02), (.2,-.16)], .05, (5.3,.34,-.95)), extr([(0,0), (.14,.1), (.1,-.1)], .04, (5.34,.66,-.95))], lambda P, n: mix('#f08a4c', '#ffd070', ss(n[:,1]+np.sin(P[:,1]*46)*.35, -.4, .9)), res=.55); W.add([tube([(5.05,.99,-.93), (4.93,1.12,-.93), (4.82,1.02,-.93), (4.78,.24,-.93)], .02)], '#c8ecfa', res=.4); W.block(5.2, -.95, .62); W.clear(4.5, 5.9, -1.6, -.3)
fishboat(W, 2.2, -6.6, -.2, 2.7, '#3f86b8', '#e8604c', 6); basketboat(W, 4.6, -4.2, -.2, .55); basketboat(W, .2, -4.0, -.2, .5); fishboat(W, -3.6, -9.5, -.2, 2.6, '#4aa08c', '#f2b43c', -8)
for x, c in ((-.75, '#f27a90'), (2.05, '#ffd85a')): pt(W, x, -1.3, .2, .32, '#3f86a4', fl=c)
# ── b · cầu Sông Hàn (nhịp giữa là đạo cụ quay thật; hai đầu cầu đứng yên)
W.zone('b'); quay(-6.4, 6.4); tiles(-6.2, 6.2); ZB = -6.4; YB = 1.12
for s in (-1, 1):
    x0, x1 = sorted((s*3.72, s*8.6)); deckpiece(x0, x1, ZB, YB); pier_(s*4.3, ZB, YB); pier_(s*7.0, ZB, YB)
    for k in range(3): x = s*(4.3+1.5*k); W.cyl((x, YB, ZB-.45), .02, .7, STEEL, res=.25); W.ball((x, YB+.74, ZB-.45), .07, '#fff0c0', res=.3); W.ball((x, YB+.74, ZB-.45), .08, '#ffe2a0', prof='glow', res=.3)
W.mark('truGiua', 0, 0, ZB)
# mini food cart, ticket kiosk, flag posts
W.box((-4.1, .55, -1.05), (1.3, .8, .55), '#3f8ca8'); W.box((-4.1, .98, -1.03), (1.42, .06, .66), '#fffaf0'); W.awning(-4.1, 1.95, -1.2, 1.6, .55, '#f27a6a', '#fffaf0', .2, 7); [W.cyl((-4.1+s*.68, .95, -1.2), .02, 1.0, '#fffaf0', res=.25) for s in (-1,1)]; W.sign('Chè sông Hàn', (-4.1, .58, -.755), 1.05, .3, bg='#f2b84c', fg='#7a4a34', edge='#c8864c')
for k, c in enumerate(('#f2a0b4', '#8cc88c', '#f2c45c', '#b8a0dc')): W.add(lathe([(0,0), (.05,0), (.065,.13), (.055,.13), (0,.1)], (-4.5+.24*k, 1.01, -1.0)), c, res=.35)
W.block(-4.1, -1.05, .72, .34); W.clear(-4.9, -3.3, -1.5, -.6); W.lantern(-4.75, 1.62, -.72, .1, '#f27a6a'); W.lantern(-3.45, 1.62, -.72, .1, '#f2b84c')
lamp2(4.35, -1.35); lamp2(-2.75, -1.35, 1.9); medal(.35, -.6, 1.2, ('#f2a05c','#fff4dc','#5fb0c8','#fff4dc','#f2a05c')); planter(1.6, -1.3, 1.5); stool(-5.0, -.35, '#e8604c'); stool(-4.45, -.15, '#f2b84c'); [lotus(x, z, c, 1.25) for x, z, c in ((-.6,-3.0,'#f29eb6'), (.7,-3.5,'#ffd0a0'), (3.2,-3.0,'#f29eb6'), (3.9,-4.2,'#ffd0a0'), (-3.4,-3.6,'#f29eb6'), (-.2,-4.4,'#f8b8c8'))]; W.bench(3.2, -1.2, 1.2, '#4a90b0'); pt(W, 5.1, -1.2, .22, .34, '#3f86a4', fl='#f27a90'); pt(W, -5.3, -1.1, .22, .34, '#3f86a4', fl='#ffd85a'); W.tree(6.2, -.95, .72); palm(W, -6.2, -.95, 1.05)
# old ferry boat moored at the steps: the story from before the bridge
W.add([ell((0,.1,0), .82,.22,.3), box((0,.2,0), .56,.04,.24,.02)], lambda P, n: np.where((P[:,1] > .17)[:,None], hexrgb('#e2b886'), hexrgb('#8a6650')), at=(-1.9, -.2, -2.75), yaw=8, res=.6); W.add([cap((-.7,.35,.1), (.75,.62,.18), .018)], '#c49464', at=(-1.9,-.2,-2.75), yaw=8, res=.4); W.add([extr([(math.cos(a)*.26, math.sin(a)*.26) for a in np.linspace(0, math.pi, 9)], .5, (0,.24,0), (0,90,0))], '#c8a468', at=(-1.9,-.2,-2.75), yaw=8, res=.5)
# ── c · cầu Rồng (thân rồng là đạo cụ)
W.zone('c'); quay(-6.4, 6.4); tiles(-6.2, 6.2); ZC = -6.2; YC = 1.0
deckpiece(-8.2, 8.0, ZC, YC, 1.3); [pier_(x, ZC, YC) for x in (-4.9, -1.6, 1.7, 5.0)]; W.mark('mocRong', 0, YC+.1, ZC)
for x in (-6.4, -3.2, 0, 3.2, 6.4): W.ball((x, YC-.02, ZC+.7), .07, '#8fe0f8', prof='glow', res=.3)
W.room(-3.85, -.75, w=2.3, d=1.0, h=1.95, wall=('clapboard', '#d8eef0'), floor=('floortile', '#dcecf0'), roof=('tiles', '#5a9cb4'), rtype='shed', side=.8, posts='#fffaf0', beam='#e8806a', oh=.25); W.sign('Trạm điều khiển', (-3.85, 2.12, -.42), 1.55, .32, bg='#e8806a', edge='#c0584c')
W.shelf(-4.55, -1.6, .6, 1.0, .22, 3, fill='boxes', col='#eef2f0', y=.05); W.clock(-3.35, 1.5, -1.71, .13); W.picture(-3.95, 1.5, -1.71, .5, .4, 'star'); W.table(-3.45, -1.45, .8, .34, .5, col='#f4f8f8', leg='#8fa8b8'); W.box((-3.55, .66, -1.5), (.34,.26,.04), '#4a6a8a'); W.box((-3.55, .67, -1.475), (.28,.19,.012), '#a8e4f4'); vz(W, -3.2, .5, -1.42, '#5a9cb4', '#f28aa4', .7)
lamp2(4.3, -1.35); lamp2(-2.45, -1.4, 1.9); medal(.6, -.6, 1.2); planter(.35, -1.35, 1.5); [lotus(x, z, c, 1.25) for x, z, c in ((-1.0,-3.0,'#f29eb6'), (.6,-3.4,'#ffd0a0'), (2.4,-3.0,'#f29eb6'), (3.6,-3.8,'#ffd0a0'), (-2.6,-3.8,'#f8b8c8'))]; stool(4.9, -.55, '#5aa88c'); stool(5.45, -.4, '#e8604c'); pt(W, 3.4, -1.3, .22, .34, '#3f86a4', fl='#f27a90'); pt(W, 5.2, -1.2, .22, .34, '#3f86a4', fl='#ffd85a'); W.bench(2.2, -1.25, 1.1, '#4a90b0') ; palm(W, 6.1, -.95, 1.05); W.tree(-6.2, -1.0, .75)
lanternline((-5.0, 1.9, -.45), (-2.7, 1.9, -.45), 4, .1)
# ── bờ bên kia: phố, đèn, núi Sơn Trà
W.zone('all', 0); r = random.Random(5); X = -46
while X < 46:
    w, h = r.uniform(1.7, 3.2), r.uniform(2.2, 7.5); z = -35-r.uniform(0, 5); c = r.choice(('#b8d0e4', '#d4e0ec', '#e8dccc', '#c4d8d8', '#e4c8c0')); W.box((X, h/2-.4, z), (w, h, 2.0), c, 'distant', bake=False)
    if r.random() < .3: W.box((X, h+.1, z), (w*.5, .9, 1.4), c, 'distant', bake=False)
    for i in range(int(w/.55)):
        for j in range(int(h/.75)):
            if r.random() < .5: W.mesh([(X-w/2+.3+i*.55+a, .1+j*.75+b, z+1.02) for a, b in ((-.13,-.18), (.13,-.18), (.13,.18), (-.13,.18))], [(0,1,2,3)], r.choice(('#ffe2a0', '#ffd080', '#fff4d0', '#a8e4f8')), 'glow', flip_to=(0,0,1), bake=False)
    X += w+r.uniform(.1, .9)
for x in np.arange(-44, 44, 3.4): W.add(cyl((float(x), -.3, -32.6), (float(x), .75, -32.6), .5, .1), '#4a9a68', 'distant', res=.25, bake=False)
glints(-20, 20, -26, -8, 46, ('#ffd890', '#ffc870', '#9fe4f8', '#f8b0c0'), 3)
W.mountains('soft', amp=.75)
W.finish(bake='nobake' not in sys.argv)
