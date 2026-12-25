import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch29', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=29, path='paving')
TEAL = '#3f8ca8'; NAVY = '#2f4f8c'
def panel(x, y, z, w, h, tilt, nx=4, ny=3, yaw=0, prof='trim'):   # static solar panel: dark blue cells in a pale frame; centre at x,y,z; tilt = degrees back from standing
    a = math.radians(tilt); fz = lambda u, v, d: (u, v*math.cos(a)+d*math.sin(a), -v*math.sin(a)+d*math.cos(a)); W.add([box(fz(0,0,0), w/2, h/2, .022, .004, (-tilt,0,0))], '#dfe8ee', prof, at=(x,y,z), yaw=yaw, res=.3)
    q, F_ = [], []; ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); cw, ch = (w-.06)/nx, (h-.06)/ny
    for i in range(nx):
        for j in range(ny):
            b = len(q); F_.append((b, b+1, b+2, b+3)); u0, v0 = -w/2+.03+cw*i, -h/2+.03+ch*j
            for u, v in ((u0+.008,v0+.008), (u0+cw-.008,v0+.008), (u0+cw-.008,v0+ch-.008), (u0+.008,v0+ch-.008)): X, Y, Z = fz(u, v, .026); q.append((x+X*ca+Z*sa, y+Y, z-X*sa+Z*ca))
    W.mesh(q, F_, lambda P, n: mix('#28478c', '#6494d8', ss((P[:,1]-y)*1.1+(P[:,0]-W.x0-x)*.45+nz3(P, 3)*.2, -.5, .9)), prof, flip_to=(0,.6,.6))
def pole(x, z, h=3.0):   # wooden telephone pole
    W.cyl((x, -.05, z), .075, h, '#a47c60', r2=.055, prof='wood', res=.35); W.box((x, h-.3, z), (.95, .07, .07), '#8e6656', 'wood'); W.box((x, h-.62, z), (.7, .06, .06), '#8e6656', 'wood'); W.add([cyl((x+q, h-.27, z), (x+q, h-.16, z), .03, .022) for q in (-.42,-.2,.2,.42)], '#8fd0e0', res=.25); W.block(x, z, .1); W.clear(x-.12, x+.12, z-.12, z+.12)
def wires(a, b, h=2.73, sag=.22):
    for q in (-.42, .42): W.add(tube([(a[0]+(b[0]-a[0])*t+q, h+.12-sag*math.sin(math.pi*t), a[1]+(b[1]-a[1])*t) for t in np.linspace(0,1,6)], .007), '#5a5f78', res=.15)
# ── a · nhà kính, dây phơi, tấm pin nhỏ
W.zone('a'); W.water(-10, 6.2, -86, -5.4, y=-.16, shore=1.5)
def ribs(x, z0, z1, w, n, col='#fffaf0'):   # greenhouse of white arches
    R = w/2; hs = 1.05
    for z in np.linspace(z0, z1, n): W.add([cyl((x+s*R, 0, z), (x+s*R, hs, z), .035) for s in (-1,1)], col, 'trim', res=.2); W.add(tube([(x+math.cos(a)*R, hs+math.sin(a)*1.12, z) for a in np.linspace(0, math.pi, 11)], .034), col, 'trim', res=.22)
    for a in np.linspace(0, math.pi, 7): W.add(cyl((x+math.cos(a)*R, hs+math.sin(a)*1.12, z0), (x+math.cos(a)*R, hs+math.sin(a)*1.12, z1), .022), col, 'trim', res=.2)
    for s in (-1, 1):
        for y in (.35, .7): W.add(cyl((x+s*R, y, z0), (x+s*R, y, z1), .02), col, 'trim', res=.2)
        W.block(x+s*R, (z0+z1)/2, .06, abs(z1-z0)/2)
        W.box((x+s*R, .16, (z0+z1)/2), (.10, .32, abs(z1-z0)), '#f0e4d0', 'stone')
    pts = [(x+math.cos(a)*R*.985, hs+math.sin(a)*1.10, z1+.0) for a in np.linspace(0, math.pi, 15)]+[(x-R*.985, 0, z1), (x+R*.985, 0, z1)]; W.mesh(pts, [tuple(range(17))], lambda P, n: mix('#a4dcec', '#e8fbff', ss(P[:,1]+(P[:,0]-W.x0-x)*.25, .1, 2.0)), 'trim', flip_to=(0,0,1), bake=False)
    for k in (-1, 0, 1): W.add(cyl((x+k*R*.5, 0, z1+.02), (x+k*R*.5, hs+math.sqrt(1-(k*.5)**2)*1.12, z1+.02), .022), col, 'trim', res=.2)
    for y in (.6, 1.2, 1.75): W.add(cyl((x-R*(1 if y < 1.05 else math.sqrt(1-((y-hs)/1.12)**2)), y, z1+.02), (x+R*(1 if y < 1.05 else math.sqrt(1-((y-hs)/1.12)**2)), y, z1+.02), .02), col, 'trim', res=.2)
    W.block(x, z1, R, .08); W.clear(x-R-.1, x+R+.1, z1-.2, z0+.2)
ribs(-2.2, -.75, -3.35, 3.7, 4); W.paving(-4.0, -.4, -3.3, -.6, 'floortile', '#e4f0ee', .03); W.deck(-4.0, -.4, -3.3, -.6, .03)
W.sign('Nhà Kính Của Cốm', (-2.2, 2.42, -.68), 1.7, .32, bg='#4f9a78', edge='#3a7a5c')
W.table(-1.2, -2.0, 1.3, .5, .52, id='banKinh', col='#e2bc88', leg='#5a9ab4', y=.03); W.table(-3.35, -2.5, 1.0, .45, .5, col='#e2bc88', leg='#5a9ab4', y=.03); W.table(-2.1, -3.02, 1.7, .32, .62, col='#e2bc88', leg='#5a9ab4', y=.03)
def seedling(x, y, z, c, k=0, s=1.0): W.add(lathe([(.04*s,0), (.06*s,.08*s), (.05*s,.08*s), (0,.07*s)], (x,y,z)), c, res=.3); W.add([ell((x+math.cos(a)*.035*s, y+.13*s+.02*(i%2), z+math.sin(a)*.03*s), .045*s,.05*s,.04*s) for i, a in enumerate((0,2.1,4.2))], lambda P, n: mix('#3f9454', '#a4d868', ss(n[:,1], -.3, .8)), 'foliage', res=.24); k and W.ball((x, y+.2*s, z+.02), .032*s, ('#f27a90','#ffd45c','#f29a5c')[k%3], res=.22)
for x, y, z, c, k in ((-3.7,.53,-2.5,'#e08a5c',1), (-3.45,.53,-2.55,'#5a9cb4',2), (-3.15,.53,-2.45,'#e08a5c',3), (-2.95,.53,-2.55,'#f0c060',1), (-2.75,.65,-3.0,'#e08a5c',2), (-2.45,.65,-3.02,'#5a9cb4',1), (-2.1,.65,-3.0,'#e08a5c',3), (-1.75,.65,-3.02,'#f0c060',2), (-1.45,.65,-3.0,'#5a9cb4',1)): seedling(x, y, z, c, k, 1.25)
W.hanglamp(-2.9, 1.55, -1.9, '#4f9a78', .35); pt(W, -3.75, -1.2, .2, .32, '#3f86a4', fl='#f27a90'); pt(W, -.05, -.65, .2, .32, '#3f86a4', fl='#ffd85a')
# washing line between two posts on the right, basket and cottage with panels on its roof
for x in (2.35, 4.75): W.cyl((x, 0, -1.7), .045, 1.85, '#fffaf0', res=.35); W.box((x, 1.82, -1.7), (.09, .06, .5), '#fffaf0'); W.block(x, -1.7, .1)
W.add([tube([(2.35+2.4*t, 1.80-.10*math.sin(math.pi*t), -1.7) for t in np.linspace(0,1,9)], .012)], '#f2c45c', res=.25); W.mark('dayPhoi', 3.55, 1.71, -1.7)
W.house(5.9, -3.7, w=2.8, d=2.4, wh=2.0, rh=3.5, axis='x', wall=('clapboard', '#ffe9c8'), roof=('tiles', '#ec8a74')); W.window(5.2, 1.15, -3.7, .65, .75, shutters=TEAL, flowers=True); W.door(6.4, -3.7, .75, 1.5, '#3c80a6')
for k in range(2): panel(5.45+.95*k, 2.93, -4.06, .82, .72, 45, 3, 3)
palm(W, -5.3, -1.6, 1.05); palm(W, 6.7, -1.8, 1.05); shr(W, -4.9, -2.7, .42, fl='#f29eb6'); shr(W, 1.6, -2.7, .36, fl='#ffd85a'); W.rock(1.3, -3.4, .24); W.fence(.6, -3.9, 4.2, -3.9, 'picket')
fishboat(W, 1.6, -9.5, -.2, 2.4, '#3f86b8', '#e8604c', 8); fishboat(W, -4.6, -11.5, -.2, 2.4, '#4aa08c', '#f2b43c', -10); buoy(W, 3.6, -7.2, -.18, .8)
# ── b · phòng thí nghiệm năm 1954
W.zone('b')
W.room(.1, -.3, w=5.8, d=3.0, h=2.35, wall=('clapboard', '#e4f2e6'), floor=('floortile', '#f0ead8'), roof=('slate', '#8fb4c8'), rtype='flat', back_window=[(-2.15, 1.45, .85, .95), (2.3, 1.45, .8, .95)], side=.65, posts='#fffaf0', beam=TEAL)
zw = -3.26; W.sign('Phòng thí nghiệm 1954', (.1, 2.66, .02), 2.3, .34, bg='#c86a50', edge='#94483a')
W.box((-.35, 1.62, zw), (1.75, .92, .05), '#c49464'); W.box((-.35, 1.62, zw+.012), (1.65, .82, .05), '#3f7c74')
W.add([ball((-1.0+.2*i, 1.38+.18*j, zw+.045), .026) for i in range(4) for j in range(4)], '#ffe9a8', res=.25); W.add([cap((-1.0+.2*i, 1.38+.18*j, zw+.042), (-1.0+.2*(i+1), 1.38+.18*j, zw+.042), .006) for i in range(3) for j in range(4)] + [cap((-1.0+.2*i, 1.38+.18*j, zw+.042), (-1.0+.2*i, 1.38+.18*(j+1), zw+.042), .006) for i in range(4) for j in range(3)], '#bfe4d8', res=.2)
W.add([ring((.12, 1.80, zw+.045), .09, .012, axis='z', n=14)] + [cap((.12+math.cos(a)*.12, 1.80+math.sin(a)*.12, zw+.045), (.12+math.cos(a)*.17, 1.80+math.sin(a)*.17, zw+.045), .008) for a in np.linspace(0,6.283,8,endpoint=False)] + [cap((.12, 1.66, zw+.045), (.12, 1.40, zw+.045), .01), cap((.12, 1.40, zw+.045), (.06, 1.47, zw+.045), .01), cap((.12, 1.40, zw+.045), (.18, 1.47, zw+.045), .01)], '#ffd86a', res=.3)
for i in range(5):
    for j in range(3): W.box((.82+.13*i, 1.42+.15*j, zw+.02), (.11, .13, .02), ('#f2b4a0','#ffe08a','#a8d8c8','#a8c8f0','#d8b8e8')[(i+2*j)%5])
W.clock(1.08, 2.0, zw, .14, '#c86a50'); W.curtain(-2.05, 1.45, zw, .85, .95, '#f2b45c'); W.curtain(2.4, 1.45, zw, .8, .95, '#f2b45c')
W.table(-.95, -1.6, 2.15, .66, .54, id='banDo', col='#f4f0e4', leg='#5a8ca4'); W.table(1.65, -1.6, 1.6, .66, .54, id='banQuay', col='#f4f0e4', leg='#5a8ca4')
def cabinet(x, z, w, h, col, seed=1):   # grey-green instrument with dials
    W.box((x, .05+h/2, z), (w, h, .38), col); r = random.Random(seed); f = z+.2
    W.add(cyl((x-w*.18, .05+h*.72, f), (x-w*.18, .05+h*.72, f+.02), .10), '#a8f0d8', res=.4); W.add(tube([(x-w*.18-.075+.03*k, .05+h*.72+.035*math.sin(k*1.9), f+.024) for k in range(6)], .006), '#3f8a78', res=.25)
    for k in range(3): W.add(cyl((x-w*.28+k*w*.28, .05+h*.42, f), (x-w*.28+k*w*.28, .05+h*.42, f+.03), .042), ('#e8705c','#f2c45c','#fffaf0')[k], res=.35)
    for k in range(4): W.box((x-w*.3+k*w*.2, .05+h*.2, f), (.05, .025, .015), '#fffaf0')
    W.box((x+w*.26, .05+h*.72, f), (.16, .12, .015), '#fff6dc'); W.block(x, z, w/2, .2)
cabinet(-1.55, -3.02, .9, 1.05, '#7ca4a8', 3); cabinet(.35, -3.02, .85, .95, '#8cacb8', 4); W.shelf(1.45, -3.05, .75, 1.0, .28, 3, fill='jars', col='#eef2ec', y=.05); W.books(-1.75, 1.10, -3.0, 4, 1.0); vz(W, -1.3, 1.10, -3.0, '#c86a50', '#ffd85a', .9); W.hanglamp(-.9, 1.9, -1.5, TEAL, .35); W.hanglamp(1.65, 1.9, -1.5, TEAL, .35); W.chair(2.6, -2.3, 200, '#5a86ba'); W.rug(.1, -.72, 3.0, .55, '#c86a50', '#fff2dc', '#5a9cb4')
W.books(2.25, .59, -1.72, 4, .9, True); W.add([ring((-2.5,.12+.05*k,-2.4), .16, .028, n=14) for k in range(4)], '#e09a5c', res=.35); W.block(-2.5, -2.4, .2)
# outside: telephone poles, little round car of the fifties, brick building
pole(4.0, -2.0, 3.0); pole(6.9, -4.2, 3.2); pole(-4.6, -3.2, 3.1); wires((4.0,-2.0), (6.9,-4.2), 2.7); wires((-4.6,-3.2), (-8.0,-5.0), 2.8)
W.add([box((0,.30,0), .72,.15,.30,.12), ell((-.04,.50,0), .40,.21,.26)], lambda P, n: mix('#e8806a', '#ffb49c', ss(n[:,1], -.2, .9)), at=(5.2, 0, -1.15), yaw=-8, res=.6); W.add([ell((-.04,.53,.05), .33,.13,.24), ell((-.04,.53,-.05), .33,.13,.24)], '#a8dcf0', at=(5.2, 0, -1.15), yaw=-8, res=.45); W.add([cyl((s*.42,.15,z), (s*.42,.15,z+.09), .15) for s in (-1,1) for z in (-.34,.25)], '#4a4a60', at=(5.2, 0, -1.15), yaw=-8, res=.45); W.add([cyl((s*.42,.15,.345), (s*.42,.15,.355), .075) for s in (-1,1)] + [ball((.70,.34,s*.18), .055) for s in (-1,1)], '#fffaf0', at=(5.2, 0, -1.15), yaw=-8, res=.35); W.block(5.2, -1.15, .8, .36)
W.house(-5.3, -4.6, w=3.4, d=3, wh=2.6, rh=3.4, axis='x', wall=('brick', '#f0c4b0'), roof=('slate', '#a4b8cc')); [W.window(x, 1.45, -4.6, .75, 1.0) for x in (-6.3, -5.3, -4.3)]
pt(W, 3.3, -.6, .2, .32, '#3f86a4', fl='#f27a90'); pt(W, -3.15, -.6, .2, .32, '#3f86a4', fl='#ffd85a'); W.bench(-4.1, -1.05, 1.1, '#4a90b0'); W.lamp(-3.5, -1.9, 2.0, TEAL); shr(W, 6.6, -1.8, .42, fl='#f29eb6')
# ── c · cánh đồng pin bên biển, ngọn hải đăng
W.zone('c'); W.water(-6.5, 12, -86, -7.4, y=-.16, shore=1.5)
for x, z in ((-4.1,-4.6), (-2.3,-4.75), (-.5,-4.85), (1.3,-4.85), (-4.8,-6.1), (-3.0,-6.25), (-1.2,-6.35), (.6,-6.4)):   # rows of fixed panels
    y = W.h(W.x0+x, z); panel(x, y+.62, z, 1.5, .82, 42, 5, 3); W.add([cyl((x+s*.5,y-.05,z+.12), (x+s*.5,y+.52,z+.02), .028) for s in (-1,1)], '#b8c8d4', res=.2); W.clear(x-.75, x+.75, z-.4, z+.45)
W.add([lathe([(.72,0), (.66,.3), (.615,.88), (.615,.92), (.575,1.43), (.575,1.47), (.535,1.98), (.535,2.02), (.50,2.48), (.50,2.52), (.48,2.75), (.54,2.8), (.60,2.92), (.36,2.92)], n=40)], lambda P, n: np.where(((P[:,1] > .9) & (P[:,1] < 1.45) | (P[:,1] > 2.0) & (P[:,1] < 2.5))[:,None], hexrgb('#e8604c'), hexrgb('#fffaf0')), at=(3.9, 0, -3.0), res=.8); W.add([ring((3.9,3.12,-3.0), .56,.018,n=24)] + [cyl((3.9+math.cos(a)*.56,2.92,-3.0+math.sin(a)*.56), (3.9+math.cos(a)*.56,3.12,-3.0+math.sin(a)*.56), .014) for a in np.linspace(0,6.283,12,endpoint=False)], '#3c5a78', res=.25)
W.cyl((3.9, 2.92, -3.0), .33, .08, '#fffaf0', res=.6); [W.cyl((3.9+math.cos(a)*.30, 2.98, -3.0+math.sin(a)*.30), .022, .46, '#3c5a78', res=.25) for a in np.linspace(.4,6.683,6,endpoint=False)]; W.add(lathe([(.42,0), (.36,.06), (.06,.36), (0,.38)], (3.9,3.44,-3.0)), '#e8604c', res=.6); W.ball((3.9, 3.86, -3.0), .06, '#f2c45c', res=.35)
W.mark('denHaiDang', 3.9, 3.0, -3.0); W.block(3.9, -3.0, .75); W.clear(3.1, 4.7, -3.8, -2.2); W.door(3.9, -2.34, .55, 1.05, '#3c80a6', arch=True); W.window(3.9, 1.75, -2.50, .26, .34); W.steps(3.9, -2.05, .9, 2)
# control hut: batteries and switches
W.room(-3.6, -.7, w=2.2, d=1.3, h=1.95, wall=('clapboard', '#ffeccc'), floor=('deck', '#ffffff'), roof=('tiles', '#5a9cb4'), rtype='shed', side=.75, posts='#fffaf0', beam='#e8806a', oh=.28)
W.sign('Trạm Nắng', (-3.6, 2.1, -.36), 1.3, .32, bg='#f2a84c', fg='#6a3f2c', edge='#c87c3c'); W.shelf(-4.3, -1.84, .55, 1.05, .22, 3, fill='boxes', col='#e8c898', y=.05); W.clock(-3.45, 1.5, -1.96, .13); W.picture(-3.0, 1.45, -1.96, .5, .4, 'hill'); W.table(-3.55, -1.65, .8, .34, .5, col='#e2bc88', leg='#5a9ab4'); W.teaset(-3.6, .55, -1.62, '#f2a05c')
W.fence(4.9, -1.2, 6.8, -1.2, 'picket'); shr(W, 5.6, -2.2, .45, fl='#f29eb6'); shr(W, -5.4, -1.5, .42, fl='#ffd85a'); palm(W, 6.0, -3.6, 1.05); palm(W, -5.7, -3.0, 1.0); pt(W, 3.1, -1.7, .19, .3, '#3f86a4', fl='#ffd85a'); W.rock(5.1, -3.9, .3); W.rock(2.7, -4.0, .22); W.rock(-5.2, -1.0, .2)
sailship(W, -1.5, -14.5, -.2, .8, '#a8644c', '#fff6e2', 8); fishboat(W, 2.4, -11.5, -.2, 2.4, '#4aa08c', '#f2b43c', -12)
W.zone('all', 0); W.orchard(n=7); forest_dry(W); W.mountains('soft', amp=.8)
W.finish(bake='nobake' not in sys.argv)
