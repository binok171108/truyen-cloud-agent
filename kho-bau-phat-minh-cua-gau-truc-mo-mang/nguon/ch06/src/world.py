import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch06', zones=dict(a=-12, b=0, c=12), theme='autumn', seed=6, path='dirt', theme_over=dict(leaf=['#7c5090', '#d06a5c', '#f2a44c', '#fbd070'], grass=['#ecdc7c', '#c8c464', '#8cac5c', '#4f8468'], bark=['#54507c', '#7c6a80', '#a48c84'])); track(W); small(W, .56)
def tuong(x0, z0, x1, z1, rows=3, cols=('#e6e4dc','#cfd4d8','#f3f0e8','#bcc6d0')):   # dry stone wall
    L = math.hypot(x1-x0, z1-z0); n = max(2, int(L/.42)); yaw = -math.degrees(math.atan2(z1-z0, x1-x0))
    for r_ in range(rows):
        for k in range(n):
            t = min(1, (k+.5+(r_%2)*.45)/n); x, z = x0+(x1-x0)*t, z0+(z1-z0)*t; y = W.h(W.x0+x, z)
            W.add(ell((x, y+.11+r_*.18, z), .24, .115, .15, (W.rs.uniform(-7,7), yaw+W.rs.uniform(-12,12), 0)), W.rs.choice(cols), 'stone', res=.28, smooth_=False)
    W.block((x0+x1)/2, (z0+z1)/2, L/2, .14, yaw=yaw); W.clear(min(x0,x1)-.1, max(x0,x1)+.1, min(z0,z1)-.12, max(z0,z1)+.12)
def cuu(x, z, s=1.0, yaw=0):   # a woolly sheep
    y = W.h(W.x0+x, z); r = random.Random(int(x*7+z*3)); wool = [ell((0,.34,0), .24,.17,.17)]+[ball((r.uniform(-.2,.2), .34+r.uniform(-.05,.15), r.uniform(-.13,.13)), .085) for _ in range(12)]
    W.clay([(wool, lambda P, n: mix('#d8d8e4', '#fffdf6', ss(n[:,1]+nz3(P,14)*.4, -.6,.6))), ([ell((.3,.42,0), .1,.075,.07,(0,0,-22))]+[ell((.25,.45,q*.085), .02,.025,.05) for q in (-1,1)]+[cap((a*.13,.2,b*.08),(a*.13,.02,b*.08),.03) for a in (-1,1) for b in (-1,1)], '#5c5468')], (x,y,z), yaw, s, voxel=.024, tris=420); W.block(x, z, .24*s)
# ── a · góc vẽ dưới cây phong
W.zone('a')
W.house(-3.0, -3.2, w=3.2, d=2.8, wh=2.0, rh=3.5, wall=('clapboard', '#d4ecea'), roof=('shingle', '#e07a5c')); W.window(-3.75, 1.15, -3.2, .65, .8, shutters='#3c80a6', flowers=True); W.door(-2.3, -3.2, .85, 1.6, '#3c80a6', arch=True); W.steps(-2.3, -2.9, 1.1, 2)
W.paving(-1.2, 3.6, -2.7, -.25, 'floortile', '#f4ecdc')
for x in (-1.05, 3.45):   # light pergola over the drawing table
    for z in (-.45, -2.55): W.box((x, 1.08, z), (.12, 2.16, .12), TRIM, 'trim'); W.box((x, .08, z), (.2, .16, .2), '#4a88a6', 'trim'); W.block(x, z, .1)
for z in (-.45, -2.55): W.box((1.2, 2.2, z), (5.0, .12, .1), TRIM, 'trim')
for k in range(9): W.box((-1.15+k*.587, 2.3, -1.5), (.08, .08, 2.7), '#4a94a8', 'trim')
for k in range(22): W.ball((-1.2+W.rs.uniform(0,4.8), 2.36+W.rs.uniform(0,.12), -1.75+W.rs.uniform(-1.2,1.0)), W.rs.uniform(.09,.17), W.rs.choice(('#f2a44c','#e0744a','#fbd070','#c8584a','#9cc060')), sy=.6, prof='foliage', res=.3)
W.table(1.0, -1.45, 1.8, .64, .52, col='#e8cc98', leg='#4a88a6', id='banVe'); stool(W, .55, -2.0, '#5a86ba'); stool(W, 1.55, -2.0, '#e0866a'); rug(W, .95, -.72, 2.1, .56, '#e8946c', '#fff2dc', '#4a94a8')
# góc màu vẽ: tủ thấp để lọ màu và cọ, kệ giấy màu, dây tranh lá, đèn lồng, giỏ táo và lá khô
yc = counter(W, -.42, -2.5, .95, .36, .66, '#fff0d0', '#4a94a8', '#8cc8cc', 2, '#f0a04c'); cupof(W, -.75, yc, -2.5, ('#e0574c','#f0b84a','#4a94c0','#82c086'), .055, .11, '#fffaf0', .2, True); [(W.cyl((-.58+.13*k,yc,-2.44), .045, .08, '#fffaf0', res=.38), W.cyl((-.58+.13*k,yc+.075,-2.44), .038, .014, c, res=.36)) for k, c in enumerate(('#e0574c','#ffd040','#4a94c0','#82c086'))]
W.shelf(2.78, -2.5, .85, 1.3, .3, 3, fill='none', col='#e8c494')
for k in range(3):
    y0 = .1+.417*k
    for q in range(3):
        x = 2.5+.28*q; m = (k*2+q) % 4
        if m == 0: cupof(W, x, y0, -2.46, ('#e0574c','#ffd040','#4a94c0','#82c086','#8a78c8'), .06, .1, ('#f6e4c4','#8cc8cc')[k%2], .16)
        elif m == 1: [W.box((x,y0+.014+.027*j,-2.46), (.22,.024,.2), c) for j, c in enumerate(('#fffaf0','#f4b46c','#a8d8f0','#f29eb6'))]
        elif m == 2: W.box((x,y0+.085,-2.46), (.2,.17,.2), ('#5a9cb4','#e0866a','#f0b84a')[k]); W.box((x,y0+.09,-2.355), (.12,.07,.01), '#fff6e4', 'trim')
        else: W.books(x, y0, -2.46, 4, 1.0)
for k in range(6):   # tranh lá kẹp trên dây
    x = -.75+.78*k; y = 1.86-.06*math.sin(math.pi*k/5); W.box((x,y,-2.46), (.27,.33,.012), '#fffdf4', rot=(0,0,(-4,3,-2,5,-3,4)[k])); W.add([ell((x+.045*a,y+.02+.045*b,-2.448), .045,.075,.008, (0,0,ro)) for a, b, ro in ((-1,0,50),(1,0,-50),(0,1,0))], ('#e0744a','#f2a44c','#c8584a','#9cc060','#fbc040','#d8648c')[k], res=.36); W.add([cap((x,y-.03,-2.446), (x,y-.12,-2.446), .006)], '#8e6656', res=.22)
W.add(tube([(-1.0,2.1,-2.47), (.2,2.0,-2.47), (1.2,1.97,-2.47), (2.2,2.0,-2.47), (3.4,2.1,-2.47)], .007), '#a07c60', res=.25)
[(W.lantern(x, 1.92, -.45, .11, c), W.add([cap((x,2.03,-.45), (x,2.16,-.45), .006)], '#8e6656', res=.2)) for x, c in ((-.45,'#f2a44c'), (2.85,'#e0744a'))]
basket(W, 3.05, .012, -1.75, .17, ('#e8604c','#f2b43c','#e8604c'), n=8); W.block(3.05, -1.75, .18); basket(W, -.62, .012, -1.75, .2, ('#e0744a','#f2a44c','#fbd070','#c8584a'), n=9, sy=.5); W.block(-.62, -1.75, .2)
[W.add([ell((x,.016,z), .06,.006,.04, (0,a,0))], c, res=.3) for x, z, a, c in ((-.3,-.42,20,'#e0744a'), (.3,-1.05,70,'#f2a44c'), (2.1,-.5,40,'#c8584a'), (2.9,-.95,10,'#fbd070'), (1.75,-.4,100,'#e0744a'), (-1.7,-.75,60,'#f2a44c'), (-2.8,-.7,30,'#c8584a'), (4.5,-.7,80,'#fbd070'))]
logs(W, -5.0, -1.0, 1.0, 3, .08, .4)
cols = ('#e0574c','#f0a04c','#ffd040','#82c086','#4a94c0','#8a78c8','#f29eb6')
for k in range(15):   # fence of giant coloured pencils
    x = -.95+k*.31; c = cols[k%7]; h_ = .95+.12*(k%2); W.add(cyl((x,0,-2.95),(x,h_,-2.95),.105), c, res=.17, smooth_=20); W.add(cyl((x,h_,-2.95),(x,h_+.2,-2.95),.1,.032), '#f4dcb0', res=.17); W.add(cyl((x,h_+.19,-2.95),(x,h_+.27,-2.95),.034,.004), c, res=.17)
W.clear(-1.1, 3.6, -3.1, -2.8); W.box((1.2,.35,-3.08), (4.6,.06,.04), TRIM, 'trim')
W.sign('Góc vẽ lá phong', (1.2, 2.44, -.36), 1.8, .34, bg='#458a88', edge='#2f6670')
for x, z, yaw, c in ((3.95,-1.3,-20,'#a8d8f0'), (-2.05,-1.55,16,'#ffe6a8')):   # spare easels with finished pictures
    a = math.radians(yaw); W.add([cap((s*.22,0,.05),(s*.06,1.05,-.03),.022) for s in (-1,1)]+[cap((0,0,-.34),(0,1.0,-.05),.02), box((0,.42,.05),.3,.02,.04,.006)], DARK, at=(x,0,z), yaw=yaw, res=.4); W.box((x+.04*math.sin(a), .72, z+.04*math.cos(a)), (.56,.5,.03), '#fffdf6', rot=(-6,yaw,0)); W.box((x+.066*math.sin(a), .72, z+.066*math.cos(a)), (.48,.42,.02), c, rot=(-6,yaw,0)); W.ball((x+.08*math.sin(a), .76, z+.08*math.cos(a)), .11, '#e0744a', sy=1.0, res=.5); W.block(x, z, .28); W.clear(x-.3,x+.3,z-.35,z+.2)
W.tree(4.9, -2.7, 1.45); W.tree(-5.6, -2.4, 1.3); W.tree(-.6, -5.6, 1.35); W.fence(-6.4, -3.8, -4.7, -3.8, 'picket'); shr(W, -5.3, -2.6, .45, fl='#fff0c8', c=('#a8683c','#f6c45c')); W.bush(6.6, -2.2, .5)
for x, z, r in ((-4.0,-1.4,.2), (-4.35,-1.55,.26), (-3.7,-1.65,.17)): W.add([ell((x+math.cos(a)*r*.5, r*.75, z+math.sin(a)*r*.5), r*.62, r*.75, r*.62) for a in np.linspace(0,6.28,6,endpoint=False)], lambda P, n: mix('#d8642c','#ffb04c', ss(n[:,1], -.4,.9)), res=.4, smooth_=False); W.cyl((x, r*1.35, z), .03, .1, '#6a9a4c', res=.3); W.block(x, z, r)
W.mark('sotrac', 2.55, .0, -.55)
# ── b · đồi cừu Borrowdale, nước Anh, khoảng năm 1565
W.zone('b')
W.water(-7.5, 5.5, -15.5, -7.2, -.2, 1.5)
W.house(-4.3, -3.4, w=3.2, d=2.6, wh=1.7, rh=3.1, axis='x', wall=('stonewall', '#fbf6ea'), roof=('slate', '#8fa8c4'), corner=None, chimney=(1.1, 0, '#d8dce0'), ridge='#7089a8'); W.door(-3.85, -3.4, .75, 1.4, '#3c80a6'); W.window(-4.95, .95, -3.4, .6, .6, flowers=True); W.barrel(-2.45, -2.9, .22, .46, '#6c98a8')
def da(x, y, z, r, sy=.8, c='#c4ccd8', c0='#7f92aa'): 
    q = W.rs; cr = [[(q.uniform(-1,1)*r, q.uniform(-.2,1)*r*sy, q.uniform(-1,1)*r) for _ in range(3)] for _ in range(6)]
    W.clay([(ell((0,0,0), r, r*sy, r*.85), lambda P, n: mix(mix(c0, c, ss(n[:,1]+nz3(P,2.4/r)*.8, -.6, .7)), '#a4b868', ss(n[:,1]+nz3(P,5/r,3)*.35, .72, 1.0)*.85))], (x,y,z), q.uniform(0,360), voxel=r*.075, tris=420, clay_amp=r*.13, prof='stone', seed=q.randint(1,99), strokes=lambda o: [crease(o, [tuple(np.array(p)*(r*1.0/max(.01,np.linalg.norm(p)))) for p in c_], r*.2, r*.12) for c_ in cr])
for q in ((2.6,.3,-2.5,.95,1.0), (3.75,.55,-3.0,1.25,1.15), (4.95,.3,-2.7,.95,.9), (3.3,1.55,-3.4,.85,.8), (4.4,1.75,-3.6,.8,.9), (1.85,.12,-2.2,.5,.8), (5.8,.15,-2.2,.6,.7), (3.2,.1,-1.75,.42,.7)): da(*q)
W.block(3.9, -2.8, 1.9, .75); W.clear(1.4, 6.2, -3.8, -1.7)
for x, y, z, a, b, ro in ((2.45,.62,-1.76,.3,.13,18), (2.9,.95,-1.94,.3,.11,30), (3.6,1.3,-1.98,.34,.12,14), (3.25,.52,-1.98,.2,.09,-20), (4.3,1.15,-2.02,.28,.1,-16)): c_, s_ = math.cos(math.radians(ro)), math.sin(math.radians(ro)); W.add([ell((x+q*a*.62*c_,y+q*a*.62*s_+.03*(k_%2)*b/.1,z-.02*abs(q)), a*(.5-.12*abs(q)), b*(1-.25*abs(q)), .11, (0,k_*40,ro+(-14,9,-6)[k_])) for k_, q in enumerate((-1,0,1))], lambda P, n: mix('#323a54','#90a4cc', ss(n[:,1]*.7+nz3(P,16)*.7, .1,.9)), 'stone', res=.34, smooth_=False)
W.mark('moThan', 2.42, .68, -1.62)
for x, z in ((2.1,-1.5), (2.75,-1.45), (3.6,-1.5)): W.add(ell((x,.05,z), .09,.06,.08,(0,x*50,0)), '#46506c', 'stone', res=.35, smooth_=False)
cuu(-3.0, -5.6, .85, 30); [heather(W, x, z, s_) for x, z, s_ in ((-1.2,-6.4,.45),(3.6,-5.2,.45),(1.5,-1.95,.26),(-2.6,-4.9,.35),(.4,-5.3,.35))]; tuong(-2.3, -2.55, 1.2, -2.55); tuong(-7.2, -2.0, -5.9, -2.0); tuong(6.4, -3.6, 8.0, -3.0)
cuu(-.2, -3.5, 1.0, 20); cuu(.9, -4.3, .95, 160); cuu(-1.7, -4.4, .9, -20); cuu(-5.6, -1.2, .95, 10); cuu(5.6, -1.2, .8, 170)
W.fence(-2.35, -1.05, -2.35, -2.4, 'rail', '#b89478'); W.sign('Đồi Borrowdale\nkhoảng năm 1565', (-3.75, .92, -.85), 1.35, .52, bg='#4f8f9c', edge='#35697c', post=True)
W.tree(-6.4, -3.6, 1.2); W.tree(1.7, -6.0, 1.1, 'birch'); W.tree(7.3, -4.6, 1.25); [heather(W, x, z, s_) for x, z, s_ in ((1.2,-2.9,.4), (5.25,-1.6,.36), (-6.9,-1.3,.4), (-1.75,-2.2,.3), (4.2,-1.55,.26), (-5.0,-2.95,.3), (6.5,-1.5,.4))]; W.rock(4.6, -.6, .2)
# đồ nghề mỏ: cuốc, xẻng, giỏ than chì, xe đẩy; đồ của bác chăn cừu: kiện rơm, bao len, thùng sữa, tổ ong rơm, máng nước, gậy móc
basket(W, 3.05, 0, -1.05, .2, ('#46506c','#5c6884','#38425c'), '#d8a868', n=9); W.block(3.05, -1.05, .2); W.clear(2.8,3.3,-1.3,-.85)
W.add([cap((3.75,.02,-1.25), (3.98,1.02,-1.5), .022)], '#c49464', res=.36); W.add([cap((3.76,1.02,-1.5), (3.98,1.09,-1.5), .022, .034), cap((3.98,1.09,-1.5), (4.2,1.0,-1.5), .034, .018)], '#7c8ca4', res=.34); W.add([cap((4.32,.2,-1.3), (4.42,1.05,-1.48), .02)], '#b8845c', res=.34); W.add([ell((4.3,.12,-1.28), .1,.15,.02)], '#8ca0b4', res=.36)
W.add([box((0,.36,0), .3,.03,.22,.01), box((0,.46,-.22), .32,.1,.02,.01), box((0,.46,.22), .32,.1,.02,.01), box((-.3,.46,0), .02,.1,.22,.01), cap((.28,.36,-.18),(.88,.44,-.18),.022), cap((.28,.36,.18),(.88,.44,.18),.022), cap((.32,.35,.16),(.38,.02,.16),.022)], '#4f94a8', at=(5.75,0,-.75), yaw=168); W.add(cyl((6.05,.16,-.79),(6.05,.16,-.72),.16), '#6a5f78', res=.5); [W.add([ell((5.6+.12*k,.5+.05*(k%2),-.75+.06*((k*2)%3-1)), .1,.08,.09)], ('#46506c','#5c6884')[k%2], res=.28, smooth_=False) for k in range(4)]; W.block(5.7, -.75, .5, .28); W.clear(5.1,6.3,-1.05,-.45)
bale(W, -5.2, -1.9, 1.0, 8); bale(W, -4.55, -2.15, 1.0, -12); y1 = W.h(W.x0-4.9, -2.0); W.add([box((-4.9,y1+.6,-2.02), .36,.2,.22,.03)], '#f6d078', res=.4); churn(W, -3.05, -2.85, 1.05); churn(W, -2.75, -2.65, .9, '#c4d4e0'); skep(W, -6.55, -2.35, 1.0); skep(W, -7.15, -2.6, .95)
W.box((-1.35,.16,-3.15), (1.0,.28,.36), '#a8784c', 'wood', 'planks'); W.box((-1.35,.29,-3.15), (.9,.02,.27), '#9cd4e8', 'trim'); [W.add([ell((-3.6+.36*k,.24,-2.35+.05*k), .19,.24,.17), ell((-3.6+.36*k,.5,-2.35+.05*k), .08,.06,.08)], ('#fffaf0','#ece0cc')[k], res=.42) for k in range(1)]
W.add(tube([(-2.55,0,-2.5), (-2.42,1.05,-2.55), (-2.44,1.2,-2.55), (-2.56,1.23,-2.55), (-2.6,1.12,-2.55)], .02), '#b88458', res=.3)
W.tree(8.4, -4.6, 1.1)
reeds(W, [(-3.2+.5*k, -6.75-.1*(k%3)) for k in range(4)], .7, '#8c9450', '#f0d880')
W.zone('b'); [W.add([ell((x,-.2,z),.5,.14,.2)], '#e8dcc0', res=.4) for x, z in ()]
# ── c · xưởng của Conté ở Paris, năm 1795
W.zone('c')
W.paving(-3.2, 3.4, -.3, -.05, 'paving', '#f0ece4')
W.room(.1, -.3, w=5.3, d=2.9, h=2.3, wall=('plaster', '#f8f0dc'), floor=('floortile', '#e4ecf0'), roof=('slate', '#7f9cc4'), rtype='gable', rh=3.3, back_window=[(-.35, 1.4, .8, .95), (.95, 1.4, .8, .95)], side=.6, posts='#5f98a8', beam='#5f98a8', ridge='#6484ac')
W.table(.75, -1.12, 2.1, .64, .52, col='#e8cc98', leg='#4f7ea0', id='banTron'); W.shelf(2.2, -2.95, .95, 1.75, .3, 4, fill='none', col='#d0a47c'); W.shelf(-1.0, -3.0, .46, 1.7, .28, 4, fill='boxes', col='#d0a47c')
for k in range(4):
    y0 = .1+.425*k
    for q in range(3):
        x = 1.9+.3*q; m = (k*2+q) % 5
        if m == 0: cupof(W, x, y0, -2.92, ('#e0a878','#4a5470','#e0a878','#c8584a','#4a5470'), .07, .12, '#8cb8c8', .16)
        elif m == 1: slats(W, x, y0, -2.92, 4, .26)
        elif m == 2: W.cyl((x,y0,-2.93), .08, .16, ('#e8a47c','#5c6884')[k%2], res=.4); W.cyl((x,y0+.16,-2.93), .084, .025, '#fff4e0', res=.36)
        elif m == 3: W.books(x, y0, -2.93, 4, 1.1, cols=('#c8604c','#4a7ca4','#e8b04c','#6a9c7c'))
        else: W.add([ell((x,y0+.075,-2.92), .105,.08,.09)], '#d8906c', res=.4)
# bàn thợ dưới cửa sổ: khối đất sét, que ruột bút phơi, thanh gỗ, cưa, cối; rèm, đồng hồ, bản vẽ, đèn, thảm
ZC = -3.2+.04; yb = counter(W, .4, -2.93, 2.1, .44, .74, '#f4dcae', '#5a88a4', '#9cc0d0', 4); [W.curtain(x, 1.4, ZC, .8, .95, '#e8a08c') for x in (-.25, 1.05)]; W.clock(.4, 1.78, ZC, .13, '#4f7ea0')
W.box((-.42,yb+.09,-2.92), (.3,.18,.24), '#d8906c', r=.04); W.box((-.05,yb+.012,-2.88), (.36,.02,.26), '#c89468'); [W.add([cap((-.2,yb+.032,-2.97+.045*k), (.1,yb+.032,-2.97+.045*k), .011)], '#4a5470', res=.25) for k in range(5)]
slats(W, .5, yb, -2.92, 6, .62); W.add(lathe([(.05,0),(.1,.05),(.11,.13),(.09,.13),(.07,.05),(0,.05)], (1.02,yb,-2.9)), '#c8d0d8', res=.42); W.add([cap((1.0,yb+.08,-2.9), (1.1,yb+.26,-2.92), .02)], '#c49464', res=.32); cupof(W, 1.3, yb, -2.92, ('#4a5470','#e0a878','#4a5470'), .05, .1, '#e8c878', .16)
W.hanglamp(-.1, 1.76, -1.5, '#4f7ea0', .5); W.hanglamp(1.55, 1.76, -1.5, '#4f7ea0', .5); rug(W, .75, -.55, 2.2, .44, '#5a88b0', '#fff2dc', '#e0866a')
W.box((1.72,1.62,ZC), (.02,.02,.02), '#fff') if 0 else None; brl(W, 2.45, -1.05, .2, .44, '#c89468'); W.add([ell((2.45,.5,-1.05), .16,.08,.16)], '#d8906c', res=.4); W.sack(-2.2, -.95, .34, '#f0e0c0')
W.sign('Xưởng của Conté, Paris năm 1795', (.1, 2.42, .16), 2.9, .32, bg='#3f6f9c', edge='#2c4f74'); W.mark('loNung', -1.65, .05, -1.7); W.block(-1.65, -1.7, .5, .42)
W.cyl((-1.65, 1.2, -1.95), .11, 1.1, '#8a98b0', res=.5); W.box((-2.2,.12,-2.75), (.6,.24,.3), '#8e6656'); [W.add(cap((-2.45,.3+.1*(k//3),-2.85+.1*(k%3)),(-1.95,.3+.1*(k//3),-2.85+.1*(k%3)),.05), '#a8744c', res=.35) for k in range(5)]
W.add(lathe(curve([(.1,0),(.13,.03),(.17,.16),(.17,.19),(.14,.19),(.1,.08),(0,.07)],3),(1.72,.52,-1.32)), '#8fa4bc', res=.5); W.cyl((1.72,.62,-1.32), .125, .02, '#343c54', res=.5); W.add(cap((1.7,.6,-1.32),(1.86,.86,-1.36),.026), '#c49464', res=.5)   # mortar of black powder

def nhapho(x, z, w, wh, wall, rf, door='#3c80a6', shop=None):   # Paris town house with mansard roof and dormers
    d = 2.6; W.house(x, z, w=w, d=d, wh=wh, rh=wh+1.15, axis='x', wall=('plaster', wall), roof=('slate', rf), corner='#fffaf0', ridge='#6484ac', chimney=(w*.3, 0, '#e8b8a0'))
    for q in (-w*.24, w*.24):
        W.window(x+q, wh-.62, z, .5, .75, shutters=None); W.box((x+q, wh+.42, z-.42), (.5,.55,.5), '#fffaf0', 'architecture'); W.box((x+q, wh+.42, z-.16), (.3,.36,.03), '#8cc0e6', 'trim'); W.add(cyl((x+q, wh+.68, z-.7),(x+q, wh+.68, z-.12),.29), rf, 'roof', res=.35)
        W.box((x+q, wh-1.08, z+.1), (.66,.05,.16), '#4c5f80', 'trim'); [W.box((x+q-.28+k*.14, wh-.97, z+.16), (.02,.2,.02), '#4c5f80', 'trim') for k in range(5)]
    W.door(x-w*.24, z, .7, 1.25, door, arch=False); W.window(x+w*.2, .85, z, .85, .75)
    if shop: W.awning(x+w*.2, 1.42, z+.06, 1.15, .45, shop, '#fffaf0', .18, 6)
nhapho(-4.55, -3.1, 2.7, 2.55, '#fbe8cc', '#7f9cc4', '#458a88', '#e0866a'); nhapho(4.75, -3.0, 2.8, 2.75, '#f8dcd0', '#8898c8', '#3c80a6', '#5a94c0'); nhapho(7.6, -3.8, 2.5, 2.5, '#e8f0dc', '#7f9cc4', '#c86a5c')
W.lamp(-3.15, -.5, 2.1, '#4c5f80'); W.lamp(3.6, -.5, 2.1, '#4c5f80'); W.tree(-6.8, -2.2, 1.15); W.tree(7.0, -1.9, 1.05)
# phố Paris: xe hoa, bàn cà phê nhỏ, thùng gỗ bạch dương, ghế
def xehoa(x, z):
    W.box((x,.46,z), (1.15,.12,.5), '#4a94a8'); W.box((x,.54,z), (1.05,.06,.42), '#8e6656'); [W.add(ring((x+q*.36,.2,z+.27), .18, .02, axis='z', n=14), '#e0866a', res=.3) for q in (-1,1)]; [W.add([cap((x+q*.36-.15*math.cos(a),.2-.15*math.sin(a),z+.27), (x+q*.36+.15*math.cos(a),.2+.15*math.sin(a),z+.27), .01)], '#e0866a', res=.2) for q in (-1,1) for a in (0,1.05,2.1)]
    for k in range(8): W.add([ell((x-.46+.13*k,.66+.05*(k%2),z+.06*(1-2*(k%2))), .1,.1,.1)], lambda P, n: mix('#3f9454','#a8dc62', ss(n[:,1],-.4,.8)), 'foliage', res=.26, smooth_=False)
    for j, c in enumerate(('#f29eb6','#ffd85a','#e8604c','#fffaf0')): dots(W, [(x-.5+.26*j+.07*(q%3), .74+.05*((q*2)%3), z+.14-.09*(q%4)) for q in range(7)], .042, c)
    [W.box((x+q*.52,1.0,z-.2), (.04,.95,.04), '#fffaf0', 'trim') for q in (-1,1)]; W.awning(x, 1.5, z-.24, 1.25, .55, '#e0866a', '#fffaf0', .16, 6); W.block(x, z, .6, .3); W.clear(x-.65,x+.65,z-.32,z+.34)
xehoa(4.75, -1.3); W.table(-4.5, -1.35, .62, .62, .56, col='#fffaf0', leg='#4c5f80', round_=True); W.chair(-5.05, -1.4, 70, '#5a94b4'); W.chair(-3.95, -1.4, -70, '#5a94b4'); W.vase(-4.5, .56, -1.35, '#e0866a', '#f2b43c'); W.cyl((-4.34,.56,-1.25), .03, .05, '#fffaf0', res=.36); W.cyl((-4.66,.56,-1.25), .03, .05, '#fffaf0', res=.36)
W.crate(3.45, -1.55, .42); slats(W, 3.45, .4, -1.55, 5, .5); pt(W, 3.2, -.75, .2, .32, '#4a88a6', fl='#ffd85a', plant='#a8c050'); pt(W, -3.0, -1.35, .2, .32, '#e0866a', fl='#fff0e4', plant='#a8c050'); W.bunting((-6.0, 2.3, -1.0), (-2.7, 2.25, -.35), 9, .25, ('#4a7cb8','#fffaf0','#e0574c')); W.bunting((2.8, 2.25, -.35), (6.2, 2.3, -1.0), 9, .25, ('#4a7cb8','#fffaf0','#e0574c')); [W.cyl((x,0,-1.0), .04, 2.4, '#fffaf0', prof='trim', res=.3) for x in (-6.0, 6.2)]
W.zone('all', 0); W.orchard(n=7, avoid=()); W.forest(density=.75); W.mountains('soft', amp=1.15); W.bush(19.2, -1.4, .5)
report(); W.finish(bake='nobake' not in sys.argv)
