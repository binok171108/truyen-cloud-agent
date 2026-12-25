import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch18', zones=dict(a=-12.5, b=0, c=13), theme='olive', seed=18, path='paving', theme_over=dict(beach=0, leaf=['#44806c', '#74a676', '#a8c486', '#dce4ac']))
TEAL, BLUE = '#458a88', '#3c80a6'
# ── a · đồi ngắm sao: sàn gỗ, chòi mái vòm, lều, bản đồ sao
W.zone('a')
W.pier(-.75, 3.25, -2.75, -.35, .09, posts=False); W.box((1.25, .03, -.33), (4.0, .1, .08), DARK, 'wood')
for x in (-.65, 3.15):
    for z in (-.45, -2.65): W.box((x, 1.05, z), (.09, 2.1, .09), '#fffaf0', 'trim'); W.ball((x, 2.14, z), .08, '#f0c050', res=.35); W.block(x, z, .09)
def bulbs(p0, p1, n=8, sag=.22):
    q = [(p0[0]+(p1[0]-p0[0])*t, p0[1]+(p1[1]-p0[1])*t-sag*math.sin(math.pi*t), p0[2]+(p1[2]-p0[2])*t) for t in np.linspace(0, 1, n+1)]; W.add(tube(q, .008), '#5c6480', res=.22)
    for k, a in enumerate(q[1:-1]): W.add(cyl((a[0],a[1]-.03,a[2]), (a[0],a[1],a[2]), .018), '#5c6480', res=.2); W.add(ell((a[0],a[1]-.065,a[2]), .036,.045,.036), '#ffe9a0', res=.24); W.add(ell((a[0],a[1]-.065,a[2]), .042,.052,.042), '#ffe28a', 'glow', res=.24)
bulbs((-.65, 2.08, -.45), (3.15, 2.08, -.45), 10); bulbs((-.65, 2.08, -2.65), (3.15, 2.08, -2.65), 10); bulbs((-.65, 2.08, -.45), (-.65, 2.08, -2.65), 5, .16); bulbs((3.15, 2.08, -.45), (3.15, 2.08, -2.65), 5, .16)
W.fence(-.6, -2.72, 3.1, -2.72, 'rail', '#e8d0a8')
W.table(1.55, -1.75, 1.35, .6, .5, id='banSao', col='#e6c094', leg='#5a94a8'); rug2(W, 1.35, -1.0, 2.6, .8, '#7c8cc8', '#fff2dc', '#f0b060')
cushion(W, 2.55, .1, -.85, '#f29a8a'); cushion(W, 2.85, .1, -1.25, '#8cc4d4'); W.add([box((2.75,.23,-2.05), .2,.12,.14,.03)], '#d8a868', res=.45); W.add(ring((2.75,.33,-2.05), .13,.016, axis='z', n=12, a0=0, a1=180), '#b0805a', res=.3); [W.ball((2.67+.09*k, .37, -2.03), .055, c, res=.3) for k, c in enumerate(('#e8584c', '#f0b84a'))]
def starmap(x, z, w=1.05, h=.78, y=.75):   # bản đồ sao trên giá
    yy = W._floor(x, z); [W.box((x+q*w*.34, yy+.45, z-.02), (.05, .9, .05), DARK, 'wood', rot=(0, 0, -q*5)) for q in (-1, 1)]; W.box((x, yy+y+h/2-.1, z), (w+.09, h+.09, .04), '#e0b880'); W.box((x, yy+y+h/2-.1, z+.02), (w, h, .02), '#3f5a98', 'trim')
    P_ = [(-.36,.12),(-.2,.22),(-.05,.14),(.05,-.02),(.24,-.06),(.28,-.22),(.08,-.2),(.05,-.02)]; Q = [(.2,.24),(.34,.14),(.4,.26),(-.34,-.14),(-.2,-.24),(-.1,-.12)]
    for A_ in (P_, Q[:3], Q[3:]):
        for a, b in zip(A_[:-1], A_[1:]): W.add(cyl((x+a[0]*w,yy+y+h/2-.1+a[1]*h*1.5,z+.035), (x+b[0]*w,yy+y+h/2-.1+b[1]*h*1.5,z+.035), .006), '#a8c0ec', 'trim', res=.18)
        for a in A_: W.add(ell((x+a[0]*w,yy+y+h/2-.1+a[1]*h*1.5,z+.036), .022,.022,.01), '#ffe690', 'trim', res=.24)
    W.block(x, z, w/2, .1); W.clear(x-w/2, x+w/2, z-.1, z+.1)
starmap(.1, -2.4)
# chòi thiên văn mái vòm xanh
W.add(lathe([(1.3,0),(1.3,.25),(1.24,.26),(1.24,1.95),(1.34,1.96),(1.34,2.06),(0,2.06)], (-3.1,0,-3.2), n=30), lambda P, n: mix('#fff4dc', '#e8dcc8', (P[:,1] < .26)*1.0), 'architecture', 'plaster', res=.9); W.add(ell((-3.1,2.02,-3.2), 1.24,1.12,1.24), lambda P, n: mix('#4a80ac', '#8cc0dc', ss(n[:,1]+n[:,0]*.3, -.2, 1)), 'roof', res=1.0)
W.box((-2.98, 2.62, -2.42), (.34, .95, .5), '#33507c', 'trim', rot=(-34, 0, 0)); W.add([cyl((-2.98,2.42,-2.55), (-2.9,3.0,-1.7), .12,.14), cyl((-2.905,2.96,-1.76), (-2.89,3.07,-1.6), .165)], '#f0c050', res=.55)
W.door(-3.1, -1.98, .8, 1.5, BLUE, arch=True); arch(W, -3.98, -2.3, .34, (.95, .55), '#8cc0e6', glow=True); arch(W, -2.22, -2.3, .34, (.95, .55), '#8cc0e6', glow=True); W.block(-3.1, -3.2, 1.35); W.clear(-4.5, -1.7, -4.6, -1.85); W.steps(-3.1, -1.7, 1.0, 2)
# lều sọc
def tent(x, z, w=1.9, d=1.7, h=1.6, c0='#f29a86', c1='#fff4e0'):
    for s in (-1, 1):
        n = 6
        for k in range(n):
            za, zb_ = z-d*k/n, z-d*(k+1)/n; W.mesh([(x+s*w/2,.02,za), (x+s*w/2,.02,zb_), (x,h,zb_), (x,h,za)], [(0,1,2,3)], c0 if k % 2 else c1, 'roofo', flip_to=(s,.7,0)); W.mesh([(x+s*w/2*.98,.02,za), (x+s*w/2*.98,.02,zb_), (x,h*.98,zb_), (x,h*.98,za)], [(0,1,2,3)], '#f8d8c0', 'trim', flip_to=(-s,-.7,0))
        W.mesh([(x+s*w/2,.02,z+.01), (x+s*w*.24,.02,z+.09), (x,h,z+.01)], [(0,1,2)], c1, 'trim', flip_to=(0,0,1)); W.mesh([(x+s*w*.24,.02,z+.09), (x+s*w*.18,.02,z+.03), (x,h,z+.01)], [(0,1,2)], c0, 'trim', flip_to=(0,0,1)); W.add(cap((x+s*w*.55,0,z+.2), (x+s*.02,h,z), .008), '#fff4e0', res=.2)
    W.mesh([(x-w/2,.02,z-d), (x+w/2,.02,z-d), (x,h,z-d)], [(0,1,2)], '#f0c0a4', 'trim', flip_to=(0,0,1)); W.add(cyl((x,0,z), (x,h+.12,z), .035), DARK, res=.3); W.ball((x,h+.15,z), .055, '#f0c050', res=.3); W.block(x, z-d/2, w/2, d/2); W.clear(x-w/2, x+w/2, z-d, z+.1); W.box((x,.05,z-d*.5), (w*.6,.08,d*.8), '#7fb0c8'); W.add(ell((x,.17,z-d*.8), .26,.08,.13), '#fffaf0', res=.4)
tent(4.75, -1.75); W.add([ell((5.9,.05,-1.0), .16,.07,.13), ell((5.75,.04,-.85), .1,.05,.09)], '#cfd4da', 'stone', res=.35)
W.sign('Đồi ngắm sao', (-1.5, .95, -1.0), 1.15, .32, bg='#4f6cae', edge='#38508a', post=True)
for x, z, s in ((-4.7,-1.45,.4), (3.75,-.85,.32), (-5.6,-2.5,.44), (-1.4,-2.5,.4)): shr(W, x, z, s, '#b49ae0', ('#5a9070', '#b4cc98'))
cyp(W, -5.9, -3.6, 1.15); cyp(W, -6.8, -2.6, .95); cyp(W, 6.7, -3.4, 1.1); W.rock(3.75, -2.4, .34); W.rock(-5.2, -1.1, .22)
W.lamp(-4.75, -1.0, 1.6, '#4f6c98'); pt(W, 3.65, -.45, .18, .28, '#4a88a6', '#ffd85a')
# ── b · tiệm kính ở Middelburg năm 1608, bến cảng
W.zone('b')
W.room(-.35, -.4, w=5.0, d=2.6, h=2.2, wall=('plaster', '#fff0d0'), floor=('floortile', '#eef0e6'), roof=('tiles', '#e08470'), rtype='shed', side=.6, posts='#e8d4b0', beam=TEAL, back_window=[(-1.05, 1.45, .85, .8), (1.05, 1.45, .85, .8)])
zw = -2.96; W.box((-.35, .38, zw+.01), (4.9, .66, .03), '#8cbcb8', 'trim'); W.box((-.35, .73, zw+.03), (4.9, .06, .07), '#fffaf0', 'trim'); W.curtain(-1.4, 1.45, zw, .85, .8, '#7cb0d0'); W.curtain(.7, 1.45, zw, .85, .8, '#7cb0d0')
W.shelf(-2.35, -2.76, .85, 1.75, .32, 4, fill='mix', col='#d8b080'); W.shelf(1.68, -2.76, .85, 1.75, .32, 4, fill='jars', col='#d8b080')
W.box((-.35, 1.5, zw+.02), (.86, .82, .03), '#c89058')   # bảng treo kính đeo mắt
def specs(x, y, z, r=.055, col='#e0a840', lens='#bfe4f0'): W.add([ring((x+q*r*1.25,y,z), r, .011, axis='z', n=12) for q in (-1,1)]+[cap((x-r*.3,y,z), (x+r*.3,y,z), .009)], col, res=.32); W.add([cyl((x+q*r*1.25,y,z-.006), (x+q*r*1.25,y,z), r) for q in (-1,1)], lens, 'trim', res=.4)
[specs(-.56+.42*(k%2), 1.76-.25*(k//2), zw+.07, col=c) for k, c in enumerate(('#e0a840', '#a8644c', '#5a7c94', '#e0a840', '#a8644c', '#e0a840'))]
W.wallshelf(-.35, .95, zw, .85, 'mix', '#c08e64')
W.table(-.35, -1.45, 2.4, .7, .56, col='#e6c094', leg='#5a8c94', id='banKinh'); rug2(W, -.35, -.86, 2.5, .72, '#e08a7a', '#fff2dc', '#5a8cb4'); W.hanglamp(-1.35, 1.72, -1.5, '#e8a04c', .4)
W.chair(1.55, -1.5, -70, '#5a86ba'); W.cyl((-2.35, .05, -1.35), .3, .42, '#b8906a', prof='wood', res=.6); W.add(cyl((-2.35,.47,-1.35), (-2.35,.53,-1.35), .26), '#d8dce0', 'stone', res=.7); W.add(cap((-2.35,.53,-1.35), (-2.35,.62,-1.35), .03), '#8e6656', res=.3); W.block(-2.35, -1.35, .3)   # bàn mài
W.sign('Tiệm kính Middelburg 1608', (-.35, 2.42, .02), 2.6, .34, bg=TEAL, edge='#2f6a70')
W.cyl((2.45, 0, -.15), .05, 2.1, '#5a6c84'); W.box((2.78, 2.02, -.15), (.75, .05, .05), '#5a6c84'); W.block(2.45, -.15, .1); [W.add(cap((2.62+.32*k,2.0,-.15), (2.62+.32*k,1.86,-.15), .008), '#5a6c84', res=.2) for k in (0, 1)]; specs(2.78, 1.72, -.15, .14, '#e0a840', '#a8dcf0')   # biển hiệu cặp kính
W.house(-4.55, -2.6, w=2.4, d=3, wh=2.7, rh=4.6, wall=('brick', '#f0c0a4'), roof=('tiles', '#c8705c')); [W.window(x, y, -2.6, .5, .7) for x, y in ((-5.1,1.9), (-4.0,1.9), (-4.55,3.05))]; W.door(-4.05, -2.6, .75, 1.35, '#3f7a5c', y=.05); W.window(-5.1, .95, -2.6, .5, .7); W.box((-4.55, 3.85, -2.35), (.09, .09, .6), DARK, 'wood')
W.house(-6.95, -4.6, w=2.2, d=3, wh=2.3, rh=3.9, wall=('plaster', '#dcebe6'), roof=('tiles', '#e08470')); W.window(-6.95, 1.4, -4.6, .8, .8, shutters=TEAL, flowers=True)
W.water(3.6, 7.0, -16, -2.55, -.25, .35); W.box((5.25, -.12, -2.32), (3.9, .42, .42), '#e8dece', 'stone', 'stonewall'); W.box((3.35, -.12, -8), (.42, .42, 11.6), '#e8dece', 'stone', 'stonewall'); W.block(5.3, -5, 1.9, 2.7)
bigship(W, 5.75, -4.9, -.25, 1.15); W.zn = 'all'; bigship(W, 5.6, -11.0, -.25, .95, '#5f88a4', '#f0c050'); W.zone('b')
for x in (3.9, 5.4, 6.8): W.cyl((x, 0, -2.0), .08, .34, '#7a8ca4', res=.45); W.ball((x, .37, -2.0), .1, '#7a8ca4', sy=.6, res=.35)
brl(W, 4.55, -1.35, .22, .46, '#c08e64'); brl(W, 4.95, -1.6, .2, .42, '#c08e64'); W.crate(3.35, -1.35, .42, col='#8fb8c0'); W.sack(3.3, -.85, .3); W.crate(5.6, -1.4, .4)
W.zn = 'all'; millbody(W, 2.0, -16.5, 1.25); W.mark('coixay', 2.0, 3.4, -15.2)
W.box((-2.4, 3.0, -15.5), (1.7, 7.0, 1.7), '#ecc8b4', 'distant', bake=False); W.box((-2.4, 6.7, -15.5), (1.4, .8, 1.4), '#f6e8d8', 'distant', bake=False); W.add(lathe([(.85,0),(.75,.4),(.3,2.0),(.05,3.6),(0,3.6)], (-2.4,7.1,-15.5), n=16), '#6f98bc', 'distant', res=.5, bake=False); W.add(cyl((-2.4,5.6,-14.65), (-2.4,5.6,-14.6), .45), '#fff8e4', 'distant', res=.5, bake=False)
for x, w, h, c, r_ in ((-.3,2.2,2.2,'#f4dcb8','#dc8470'), (-5.2,2.2,2.6,'#f0c0a4','#c8705c'), (.9,1.5,1.9,'#dce8e4','#e08a74')): W.box((x,h/2,-9.5), (w,h,2.4), c, 'architecture', 'plaster'); W.add(extr([(-w/2-.1,0),(w/2+.1,0),(0,w*.75)], 2.5, (x,h,-9.5)), r_, 'roof'); [W.box((x+q*w*.24,h*.62,-8.28), (.36,.5,.04), '#7fb0d4', 'trim') for q in (-1,1)]; W.box((x,h+w*.22,-8.24), (.3,.36,.04), '#7fb0d4', 'trim'); W.clear(x-w/2,x+w/2,-11,-8.2)
W.zone('b'); pt(W, -3.15, -.55, .2, .32, '#4a88a6', '#f27a6a'); shr(W, -5.8, -1.7, .36, '#ffd85a'); W.tree(-8.0, -2.0, .95); W.bench(-4.3, -1.3, 1.2, '#5a94b0')
# ── c · sân thượng ở Padua, đêm đông năm 1610
W.zone('c')
W.paving(-4.6, 4.7, -3.75, -.2, 'floortile', '#f0c8a8', .05); W.deck(-4.6, 4.7, -3.75, -.2, .05); W.box((.05, .0, -.18), (9.3, .1, .1), '#e8dcc8', 'stone'); baluster(W, -2.7, .55, -3.65)
W.room(2.45, -.75, w=3.6, d=2.5, h=2.2, wall=('plaster', '#ffe8c8'), floor=('floortile', '#ecd8c0'), roof=('curvedtile', '#e89a78'), rtype='shed', side=.0, posts='#f4e8d4', beam='#5f88a8', back_window=[(.95, 1.5, .8, .8)])
zw = -3.21; [W.add([cyl((x,.06,-.77), (x,1.75,-.77), .095,.08), cyl((x,1.75,-.77), (x,1.85,-.77), .13), cyl((x,.05,-.77), (x,.16,-.77), .14)], '#fff4e0', 'stone', res=.5) for x in (.68, 4.22)]
W.shelf(1.25, -3.02, .95, 1.8, .32, 4, fill='books', col='#c89868'); W.curtain(3.4, 1.5, zw, .8, .8, '#5f88b8'); W.box((3.4,1.5,zw+.05), (.78,.78,.012), '#ffe2a0', 'glow'); W.picture(2.2, 1.72, zw, .5, .4, 'star'); W.wallshelf(2.2, 1.2, zw, .75, 'mix', '#c08e64'); W.hanglamp(2.55, 1.66, -1.85, '#e8a04c', .4)
W.table(2.45, -1.95, 1.75, .66, .56, col='#d8a878', leg='#5a7c98', id='banGali'); rug2(W, 2.45, -1.3, 2.3, .62, '#c8607a', '#fff2dc', '#5a7cb4'); W.chair(3.95, -1.75, -60, '#5a86ba')
W.cyl((3.85, .05, -2.85), .035, .5, DARK); W.add(ring((3.85,.78,-2.85), .24,.014, axis='z', n=18), '#e0a840', res=.4); W.ball((3.85,.78,-2.85), .2, '#7cb8d0', res=.6); [W.add(ell((3.85+a,.78+b,-2.68), .07,.05,.03), '#9ccc84', res=.35) for a, b in ((-.05,.05),(.07,-.05))]; W.block(3.85,-2.85,.24)
W.house(-4.35, -2.9, w=3.1, d=3, wh=2.6, rh=3.9, wall=('plaster', '#fbdcb8'), roof=('curvedtile', '#e08a6c'), base='#e8dcc8'); [arch(W, -4.35+q*.95, -2.88, .5, (1.35,.95), '#7fb0d4', glow=True) for q in (-1,0,1)]; W.door(-3.75, -2.88, .75, 1.15, '#3c80a6', y=.06) if 0 else None; W.box((-4.35, 1.12, -2.8), (3.0, .07, .14), '#fff4e0', 'stone'); W.door(-4.35, -2.88, .8, .98, BLUE, y=.05); [W.pot(-4.35+q*1.1, -2.6, .15, .26, '#d98a5c', fl=None) for q in (-1, 1)]
def pot_tree(x, z): W.add(lathe([(.14,0),(.21,.3),(.23,.3),(.23,.36),(0,.34)], (x,.05,z)), '#e0906a', res=.45); W.cyl((x,.38,z), .03, .4, '#8a6a5c'); leafy(W, [(x,.98,z)], .3, ('#3f8460', '#a4d078'), .6); [W.ball((x+.2*math.cos(a),.98+.14*math.sin(a*1.7),z+.2), .045, '#f4a84c', res=.28) for a in (.3,1.4,2.6)]; W.block(x, z, .23)
pot_tree(-2.55, -3.1); pot_tree(.2, -3.05); pot_tree(4.35, -.45)
W.add(lathe([(.1,0),(.06,.05),(.05,.3),(.2,.4),(.23,.5),(.18,.5),(0,.42)], (-2.45,.05,-1.0)), '#5a6c84', res=.5); W.add([ball((-2.45+.08*math.cos(a),.53,-1.0+.08*math.sin(a)), .06) for a in (0,1.6,3.1,4.7)], '#e8745c', res=.3); W.add([ball((-2.45+.07*math.cos(a),.55,-1.0+.07*math.sin(a)), .065) for a in (0,1.6,3.1,4.7)], '#ffb45c', 'glow', res=.3); W.block(-2.45, -1.0, .24)   # lò than sưởi
W.bench(-3.45, -1.35, 1.1, '#5a94b0'); W.box((-1.35,.1,-3.1), (.5,.1,.35), '#d8a878', 'wood')
# thành phố: tháp chuông, mái vòm
W.zn = 'all'
W.box((-.7,1.75,-9.0), (1.55,3.7,1.55), '#f4c8a8', 'architecture', 'brick'); W.box((-.7,3.6,-9.0), (1.8,.16,1.8), '#fff4e0', 'trim'); W.box((-.7,4.15,-9.0), (1.4,1.0,1.4), '#fbe4c8', 'architecture', 'plaster'); [arch(W, -.7+q*.36, -8.29, .36, (3.75,.75), '#5a6ca0', glow=False) for q in (-1,1)]; W.box((-.7,4.68,-9.0), (1.66,.14,1.66), '#fff4e0', 'trim'); W.add(lathe([(1.05,0),(.05,1.05),(0,1.05)], (-.7,4.74,-9.0), n=4, rot=(0,45,0)), '#e08a6c', 'roof', res=2.0); [W.box((-.7,y,-8.2), (.22,.5,.04), '#7088b8', 'trim') for y in (1.9,)]; W.clear(-1.6,.2,-9.9,-8.1)
W.add(cyl((-.7,2.95,-8.2), (-.7,2.95,-8.16), .34), '#fff4d8', 'trim', res=.6)
for x, r_, y in ((4.2,1.5,2.6), (6.6,1.15,2.1), (2.2,1.1,2.1)): W.add(cyl((x,-.2,-15), (x,y,-15), r_*.92), '#f8dcbc', 'distant', res=.7, bake=False); W.add(ell((x,y,-15), r_,r_*.95,r_), lambda P, n: mix('#6f8cc0', '#b4c8e8', ss(n[:,1], -.2, 1)), 'distant', res=.8, bake=False); W.add([cyl((x,y+r_*.9,-15), (x,y+r_*1.25,-15), .16), cap((x,y+r_*1.25,-15), (x,y+r_*1.6,-15), .12,.01)], '#fbe8cc', 'distant', res=.5, bake=False)
for x, w, h, c in ((-3.4,2.6,1.8,'#f6d8b8'), (2.2,2.4,1.9,'#fbe6cc'), (4.9,2.6,1.6,'#f2ccb0')): W.box((x,h/2,-8.3), (w,h,2.2), c, 'architecture', 'plaster'); W.add(extr([(-1.35,0),(1.35,0),(0,.75)], w+.3, (x,h,-8.3), (0,90,0)), '#e8987a', 'roof'); [W.box((x+q*w*.27,h*.62,-7.18), (.32,.5,.04), '#7088b8', 'trim') for q in (-1,0,1)]; [W.box((x+q*w*.27,h*.62,-7.15), (.3,.48,.02), '#ffd890', 'glow') for q in ((-1,) if w > 2.5 else (1,))]; W.clear(x-w/2,x+w/2,-9.5,-7.1)
W.zone('c'); cyp(W, 5.6, -4.4, 1.15); W.tree(6.4, -2.4, 1.0); shr(W, 5.4, -1.3, .4, '#b49ae0', ('#5a9070', '#b4cc98')); shr(W, -5.6, -1.4, .38, '#b49ae0', ('#5a9070', '#b4cc98'))
_t = W.tree; W.tree = lambda x, z, s=1.0, kind='round', y=None: None if abs(W.x0+x+12.5) < 9 and z < -4.5 else _t(x, z, s, kind, y)   # đồi ngắm sao: trời thoáng, không cây chắn phía sau
W.zone('all', 0); W.orchard(n=6, zr=(-13, -10)); W.forest(.75); W.mountains('soft')
slim(W); W.finish(bake='nobake' not in sys.argv)
