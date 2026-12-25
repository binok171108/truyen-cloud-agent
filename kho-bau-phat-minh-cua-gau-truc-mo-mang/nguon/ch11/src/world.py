import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch11', zones=dict(a=-12, b=0, c=13), theme='coast', seed=11, path='sand'); track(W)
def beachhut(x, z, c0, c1='#fffaf0', roof_='#4a94b0', w=.92, d=.9, h=1.35):   # chòi thay đồ sọc màu trên bãi biển
    n = 7
    for k in range(n): W.box((x-w/2+w*(k+.5)/n, h/2+.1, z), (w/n*1.01, h, .06), c0 if k % 2 == 0 else c1, 'trim')
    for s_ in (-1, 1): W.box((x+s_*w/2, h/2+.1, z-d/2), (.06, h, d), c1 if s_ < 0 else c0, 'trim')
    W.add(extr([(-w/2,0), (w/2,0), (0,.42)], .06, (x, h+.1, z)), c1, 'trim'); W.box((x, .06, z-d/2+.05), (w+.12, .12, d+.2), '#e8c898', 'wood')
    for s_ in (-1, 1): L = math.hypot(w/2+.1, .46); W.box((x+s_*(w/4+.02), h+.33, z-d/2+.03), (L+.04, .05, d+.2), roof_, 'roof', rot=(0,0,-s_*math.degrees(math.atan2(.42, w/2))))
    W.box((x, .62, z+.045), (w*.5, .98, .03), '#fffaf0', 'trim'); W.box((x, .6, z+.06), (w*.42, .9, .02), roof_, 'trim'); W.ball((x+w*.14, .6, z+.08), .025, '#f0c050', res=.3); W.add(cyl((x, h+.24, z+.03), (x, h+.24, z+.05), .08), roof_, 'trim', res=.5)
    W.block(x, z-d/2, w/2+.04, d/2+.05); W.clear(x-w/2, x+w/2, z-d, z+.1)
def sphinx(x, z, s_=1.0, yaw=0):   # tượng nhân sư nhỏ, mặt hiền, khăn sọc xanh
    y = W._floor(x, z); W.box((x, y+.12, z), (.62*s_, .24, .86*s_), '#fdf0cc', 'stone'); W.box((x, y+.2, z+.435*s_), (.63*s_, .06, .02), '#3f86a8', 'trim'); y += .24
    ST = lambda P, n: mix('#d8a868', '#ffe6b4', ss(n[:,1]*.6+n[:,2]*.5, -.4, .9))
    W.clay([([ell((0,.17,-.12), .17,.16,.3), ell((0,.27,.06), .15,.17,.14)]+[cap((q*.11,.05,.0), (q*.11,.05,.36), .055) for q in (-1,1)]+[ell((q*.15,.12,-.28), .07,.12,.13) for q in (-1,1)], ST), (ell((0,.53,.09), .125,.13,.115), ST), (([ell((0,.6,.055), .155,.1,.13)]+[cap((q*.135,.56,.08), (q*.125,.36,.12), .045,.055) for q in (-1,1)]), lambda P, n: mix('#3f86b4', '#f6cf5e', ss(np.abs(P[:,1]-(P[:,1].max()-.115)), .035, .015)))], (x,y,z), scale=s_, voxel=.017, tris=1100, prof='stone')
    for q in (-1, 1): W.ball((x+q*.045*s_, y+.54*s_, z+.2*s_), .014*s_, '#4a3a48', res=.3)
    W.add(tube([(x+q*.035*s_, y+(.485+.008*q*q)*s_, z+.205*s_) for q in (-1,0,1)], .006*s_), '#a8644c', res=.25); W.block(x, z, .34*s_, .45*s_); W.clear(x-.35, x+.35, z-.5, z+.5)
def jar(x, z, r, h, c, y=None, band='#fff0cc'): y0 = W._floor(x, z) if y is None else y; W.add(lathe([(0,0), (r*.5,0), (r,h*.45), (r*.95,h*.62), (r*.45,h*.82), (r*.6,h), (r*.4,h), (0,h*.8)], (x,y0,z)), lambda P, n: np.where((np.abs(P[:,1]-y0-h*.5) < h*.06)[:,None], hexrgb(band), hexrgb(c)), res=.42); y is None and W.block(x, z, r)
def papyrus(x, z, n=7, h=1.0, y=None):   # khóm cói giấy
    y = W._floor(x, z) if y is None else y; q = W.rs; V_, F_ = [], []
    for k in range(n):
        a = k*2.4; r = .05+.03*(k%3); H = h*q.uniform(.75,1.1); tx, tz = x+math.cos(a)*r*3.2, z+math.sin(a)*r*2.2; W.add([cap((x+math.cos(a)*r, y, z+math.sin(a)*r), (tx, y+H, tz), .011, .008)], '#5fa052', 'foliage', res=.22)
        for j in range(8): t = j*.785; L = .16; b = len(V_); V_ += [(tx,y+H,tz), (tx+math.cos(t)*L*.6-math.sin(t)*.018, y+H+.1, tz+math.sin(t)*L*.6+math.cos(t)*.018), (tx+math.cos(t)*L, y+H+.045, tz+math.sin(t)*L), (tx+math.cos(t)*L*.6+math.sin(t)*.018, y+H+.1, tz+math.sin(t)*L*.6-math.cos(t)*.018)]; F_.append((b,b+1,b+2,b+3))
    W._two(V_, F_, lambda P, m: mix('#5fa84c', '#c8e47c', ss(nz3(P, 9), -.4, .5)))
def lotusf(x, y, z, c='#f29ec0', r=.07): W.add([ell((x+math.cos(a)*r*.5, y+r*.5, z+math.sin(a)*r*.5), r*.32, r*.75, r*.32, (math.sin(a)*-30, 0, -math.cos(a)*30)) for a in (0,1.05,2.1,3.14,4.2,5.2)]+[ell((x,y+r*.6,z), r*.3,r*.7,r*.3)], c, res=.28); W.add(ell((x,y+.004,z), r*1.7,.006,r*1.5), '#5fae5c', 'foliage', res=.4)
def parasol(x, z, h, r, c0, c1, y=0, n=12, tilt=0, drop=.32, pole='#fffaf0'):   # beach / paper umbrella as static dressing: striped shallow cone
    a = math.radians(tilt); T = lambda p: (x+p[0]*math.cos(a)-p[1]*math.sin(a), y+p[0]*math.sin(a)+p[1]*math.cos(a), z+p[2])
    W.add([cap(T((0,0,0)), T((0,h+.06,0)), .022)], pole, 'prop', res=.4); V_ = [T((0,h,0))]; 
    for k in range(n*2): t = math.pi*k/n; V_.append(T((r*.55*math.cos(t), h-drop*.42, r*.55*math.sin(t))))
    for k in range(n*2): t = math.pi*k/n; rr_ = r*(1 if k % 2 == 0 else .95); V_.append(T((rr_*math.cos(t), h-drop-(.0 if k % 2 == 0 else .03), rr_*math.sin(t))))
    for s, c in ((0, c0), (1, c1)):
        F_ = []
        for k in range(n*2):
            if (k//2) % 2 != s: continue
            q = (k+1) % (n*2); F_ += [(0, 1+q, 1+k), (1+k, 1+q, 1+n*2+q, 1+n*2+k)]
        W.mesh(V_, F_, c, 'trim', bake=False, smooth_=True); W.mesh([(p[0], p[1]-.012, p[2]) for p in V_], [f[::-1] for f in F_], mix(c, '#4a5a8a', .25)[0].tolist() and (lambda P, nn, c=c: np.tile(mix(c, '#5a6a98', .28), (len(P), 1))), 'trim', bake=False, smooth_=True)
    W.ball(T((0,h+.07,0)), .035, '#f0c050', res=.3)
# ── a · bãi biển
W.zone('a')
W.water(-9, 5.2, -30, -5.2, y=-.16, shore=1.5); W.paving(-6.6, 5.4, -4.3, 2.4, 'sand', '#fff0cc', .008)
W.room(2.35, -1.3, w=2.5, d=1.9, h=2.05, wall=('clapboard', '#d8f0ea'), floor=('deck', '#ffffff'), roof=('thatch', '#f6dc9c'), rtype='shed', side=.7, posts='#fffaf0', beam='#4a9ab0', back_window=[(.35, 1.3, .7, .6)])
W.table(2.2, -1.75, 1.7, .42, .62, id='quayBien', col='#e2bc88', leg='#5a9ab4'); W.shelf(1.55, -3.05, .7, 1.4, .24, 3, fill='cloth', col='#e8c898'); W.sign('Quán bãi biển', (2.35, 2.3, -.88), 1.5, .32, bg='#4a9ab0', edge='#35768c'); W.awning(2.35, 2.0, -.9, 2.6, .5, '#f27a6a', '#fffaf0', .22, 9)
for k, (dx, c) in enumerate(((-.76, '#f2a04c'), (-.62, '#f2a04c'), (-.69, '#f8c45c'))): W.ball((2.2+dx, .62+.055+(.09 if k == 2 else 0), -1.75), .058, c, res=.4)
W.add(lathe([(0,0), (.05,0), (.06,.16), (.05,.16), (0,.03)], (2.94, .62, -1.72)), '#f8f0c8', res=.4); W.add([cap((2.94, .7, -1.72), (2.98, .88, -1.72), .008)], '#f27a6a', res=.3)
W.curtain(2.7, 1.3, -3.16, .7, .6, '#f6b84c'); W.picture(3.33, 1.36, -3.16, .34, .42, 'fruit'); W.wallshelf(2.0, 1.86, -3.16, 1.0, 'mix', '#e8c898'); W.hanglamp(1.75, 1.5, -1.95, '#f27a6a', .34); W.hanglamp(2.95, 1.5, -1.95, '#4a9ab0', .34)
W.box((2.35, .3, -1.535), (2.3, .5, .05), '#fffaf0', 'trim'); [W.box((1.35+.25*k, .3, -1.505), (.125, .5, .02), '#7cc4d0', 'trim') for k in range(9)]
basket(W, 1.5, -2.72, .15, .15, fill=('#f2a04c','#e8604c','#8cc054','#ffd84a'), y=1.45, fr=.05)
def coco(x, y, z): W.add(ell((x,y+.065,z), .07,.066,.07), lambda P, n: mix('#8a5e44', '#c89870', ss(n[:,1]*.5+n[:,0]*.4, -.4, .8)), res=.42); W.add(cyl((x,y+.112,z), (x,y+.124,z), .05), '#fffaf0', res=.42); W.add([cap((x+.01,y+.11,z), (x+.05,y+.26,z), .007)], '#f27a6a', res=.28); W.add([ell((x-.045,y+.15,z), .035,.035,.008)], '#ffd84a', res=.35)
coco(3.12, .62, -1.72)
for k, (x, c0, r_) in enumerate(((-6.9, '#f27a6a', '#4a94b0'), (-5.8, '#f2c04c', '#3f86a8'), (-4.7, '#58b0b8', '#e8705c'))): beachhut(x, -2.75-.12*k, c0, '#fffaf0', r_)
# bóng, xô xẻng, khăn trải, dừa, hải đăng xa
W.add(ball((-2.6, .2, -.35), .2), lambda P, n: np.where((np.abs(n[:,1]) > .93)[:,None], hexrgb('#fffaf0'), np.stack([hexrgb(('#f27a6a','#fffaf0','#4a9ab0','#fffaf0','#f6c84c','#fffaf0')[int(i) % 6]) for i in np.floor((np.arctan2(n[:,2], n[:,0])/(2*math.pi) % 1)*6)])), res=.8); W.block(-2.6, -.35, .2)
W.add(lathe([(.075,0), (.1,.15), (.108,.16), (.09,.16), (0,.12)], (1.02, 0, -.62)), '#f2b84c', res=.42); W.add(ell((1.02, .15, -.62), .085,.03,.085), '#f6dca0', res=.35); W.add([cap((1.04,.12,-.6), (1.16,.34,-.58), .012)], '#f27a6a', res=.3); W.add([ell((1.18,.38,-.58), .035,.05,.014)], '#f27a6a', res=.35); W.block(1.02, -.62, .12)

W.add([box((3.98+q*.17, .3, -.5), .02,.32,.02,.005) for q in (-1,1)], '#a87448', at=(0,0,0)); W.box((3.98, .42, -.485), (.4,.46,.03), '#3f6a78', 'trim', rot=(-8,0,0)); W.box((3.98, .42, -.49), (.46,.52,.02), '#c89a62', 'trim', rot=(-8,0,0)); W.add([ell((3.98,.5,-.45), .06,.05,.008), ell((3.98,.56,-.455), .05,.045,.008)], '#ffc4cc', res=.35); W.add(extr([(-.05,.0), (.05,.0), (0,-.14)], .012, (3.98,.46,-.455)), '#f0b45c', res=.4); W.block(3.98, -.5, .2, .1)
W.add([ell((-2.6,-.2,-14), 1.5,.5,1.0), ell((-1.8,-.1,-14.2), .8,.55,.7)], lambda P, n: mix('#9ab0a8', '#a8dc78', ss(n[:,1], .3, .8)), 'stone', res=.5); W.add(cyl((-2.6,.2,-14), (-2.6,3.2,-14), .5,.34,n=16), lambda P, n: np.where((np.sin(P[:,1]*4.4) > 0)[:,None], hexrgb('#fffaf0'), hexrgb('#e8604c')), 'trim', res=.9); W.add([cyl((-2.6,3.2,-14), (-2.6,3.28,-14), .48), cyl((-2.6,3.7,-14), (-2.6,3.78,-14), .4)], '#4a7c94', 'trim', res=.6); W.add(cyl((-2.6,3.28,-14), (-2.6,3.7,-14), .26), '#ffe9a0', 'trim', res=.6); W.add(lathe([(.42,0), (0,.4)], (-2.6,3.78,-14)), '#e8604c', 'roof', res=.6)
for x, z, y in ((1.7,-11,.55), (2.3,-11.4,.8), (-.2,-10.5,.95)): W.mesh([(x-.22,1.6+y+.06,z), (x,1.6+y,z), (x+.22,1.6+y+.06,z), (x,1.6+y+.025,z)], [(0,1,3), (3,1,2)], '#ffffff', 'trim', flip_to=(0,0,1), bake=False)   # mòng biển
W.block(-1.0, -.5, .1); W.clear(-1.2, -.8, -.7, -.3); W.block(.35, -.4, .36)
for x, c in ((-3.15, '#4a90b8'), (-2.05, '#f2c04c')):   # sun loungers
    W.add([box((0,.26,.18), .27,.03,.42,.015), box((0,.48,-.38), .27,.03,.3,.015,(52,0,0))], c, at=(x,0,-1.2), yaw=6); W.add([cap((s*.24,0,z_), (s*.24,.26,z_), .022) for s in (-1,1) for z_ in (-.18,.5)], '#fffaf0', at=(x,0,-1.2), yaw=6, res=.35); W.block(x, -1.15, .32, .5)
W.add([ell((-3.15, .34, -.95), .2, .035, .14)], '#fffaf0', res=.4)
for x, a_, c in ((.35, 8, '#4a90b8'), (.68, 3, '#f08c78')): W.add([ell((x, .85, -3.0), .2, .85, .035, (-6, 0, a_))], lambda P, n, c=c, x=x: np.where((np.abs(P[:,1]-1.05) < .1)[:,None], hexrgb('#fffaf0'), hexrgb(c)), res=.7); W.block(x, -3.0, .22, .1)
W.pier(-3.2, -2.0, -9.5, -4.3, y=.1); 
W.add([ell((-.9, .12, -6.3), .95, .3, .38)], lambda P, n: np.where((P[:,1] > .2)[:,None], hexrgb('#fffaf0'), hexrgb('#e0705c')), res=.6); W.cyl((-.9, .3, -6.3), .035, 2.3, '#c49464'); W.mesh([(-.84,.55,-6.3), (.1,.6,-6.3), (-.84,2.45,-6.3)], [(0,1,2)], '#fffaf0', 'trim', flip_to=(0,0,1)); W.mesh([(-.97,.55,-6.3), (-1.55,.6,-6.3), (-.97,2.1,-6.3)], [(0,1,2)], '#7ac0dc', 'trim', flip_to=(0,0,1))
palm(W, -3.75, -2.5, 1.0); palm(W, 4.45, -2.0, 1.05); palm(W, 5.3, -3.6, .95)
W.rock(-5.7, -1.0, .3); W.rock(-5.25, -.9, .18); W.rock(4.2, -3.6, .34); shr(W, 5.0, -1.5, .4, fl='#f29eb6'); shr(W, -6.6, -1.2, .42, fl='#ffd85a'); W.crate(4.75, -.95, .38); [W.ball((4.75+dx, .4+dy, -.95+dz), .085, '#a87850', res=.36) for dx, dy, dz in ((-.09,0,.05), (.09,0,0), (0,.12,.02))]; pt(W, .95, -1.05, .2, .32, '#3f86a4', fl='#f27a6a'); pt(W, 3.82, -1.15, .19, .3, '#3f86a4', fl='#ffd85a')
W.add(ring((-1.1, .55, -3.05), .2, .065, axis='z', n=9), lambda P, n: np.where((np.sin(np.arctan2(P[:,1]-.55, P[:,0]+1.1)*4) > .1)[:,None], hexrgb('#e8604c'), hexrgb('#fffaf0')), res=.35); W.cyl((-1.1, 0, -3.12), .05, 1.05, '#4a90b8'); W.block(-1.1, -3.1, .2)
for x, z, c in ((-1.35, -.9, '#f6b0a0'), (.75, -.7, '#fff0dc'), (-.4, -1.3, '#f8d0b8'), (1.0, .95, '#fff0dc')): W.add([ell((x, .02, z), .05, .025, .04)], c, res=.3)
# ── b · Ai Cập cổ
W.zone('b')
W.paving(-6.8, 6.4, -9.4, 2.6, 'sand', '#ffe9b8', .008); LIM = '#fbe8c0'; W.water(-5.4, 6.0, -17, -10, y=-.16, shore=1.2)
def lotus(x, z, h, c='#fdf0cc'):   # painted temple column with an open flower capital
    band = lambda P, n: np.where((np.abs(P[:,1]-h*.24) < .05)[:,None], hexrgb('#3f86a8'), np.where((np.abs(P[:,1]-h*.33) < .035)[:,None], hexrgb('#e0705c'), np.where((np.abs(P[:,1]-h*.74) < .05)[:,None], hexrgb('#4a9a90'), hexrgb(c))))
    W.add([cyl((x,.0,z), (x,.12,z), .3), cyl((x,.12,z), (x,h*.2,z), .2,.2), cyl((x,h*.2,z), (x,h*.3,z), .2), cyl((x,h*.3,z), (x,h*.7,z), .2,.19), cyl((x,h*.7,z), (x,h*.8,z), .19)], band, 'trim', res=.42); W.add(lathe([(.18,h*.8), (.2,h*.86), (.33,h*.985), (0,h)], (x,0,z)), lambda P, n: mix('#4a9a90', '#f6d06a', ss(P[:,1], h*.86, h*.98)), 'trim', res=.42); W.box((x, h+.06, z), (.46,.12,.46), c, 'trim'); W.block(x, z, .3)
for q, x in enumerate((-3.35, -1.25, 1.75, 3.85)):   # cột cờ gỗ trước cổng đền, cờ đuôi nheo
    W.add([cap((x+.25*0, 0, -2.86), (x, 3.75, -2.98), .035, .025)], '#a86a4c', 'wood', res=.35); W.ball((x, 3.8, -2.98), .05, '#f2b84c', res=.35); W.mesh([(x+.02,3.7,-2.96), (x+.62,3.6,-2.9), (x+.44,3.5,-2.92), (x+.62,3.38,-2.9), (x+.02,3.35,-2.96)], [(0,1,2,3,4)], ('#e0705c','#3f86a8','#3f86a8','#e0705c')[q], 'trim', flip_to=(0,0,1), bake=False)
# temple gate: two sloping towers and a door between them
for s in (-1, 1):
    cx = s*2.35+.25; w0, w1, H = 1.45, 1.2, 3.35
    W.mesh([(cx-w0,0,-3.0), (cx+w0,0,-3.0), (cx+w1,H,-3.25), (cx-w1,H,-3.25)], [(0,1,2,3)], LIM, 'architecture', 'mudbrick', flip_to=(0,0,1)); W.mesh([(cx-w0,0,-3.0), (cx-w1,H,-3.25), (cx-w1,H,-4.4), (cx-w0,0,-4.6)], [(0,1,2,3)], LIM, 'architecture', 'mudbrick', flip_to=(-1,0,0)); W.mesh([(cx+w0,0,-3.0), (cx+w1,H,-3.25), (cx+w1,H,-4.4), (cx+w0,0,-4.6)], [(0,1,2,3)], LIM, 'architecture', 'mudbrick', flip_to=(1,0,0))
    W.box((cx, H+.08, -3.8), (2*w1+.24,.2,1.3), '#fdf0cc', 'trim'); W.box((cx, H-.14, -3.215), (2*w1,.12,.05), '#3f86a8', 'trim'); W.box((cx, .22, -2.985), (2*w0-.06,.12,.05), '#3f86a8', 'trim'); W.clear(cx-w0, cx+w0, -4.6, -2.9); W.block(cx, -3.8, w0, .85)
    for k in range(5): W.box((cx-1.0+.5*k, H-.42, -3.19), (.3,.3,.03), ('#e0705c','#4a9a90','#f2b84c','#3f86a8','#e0705c')[k], 'trim')
    for k in range(14): bx = cx-w0+.12+k*(2*w0-.24)/13; W.mesh([(bx-.09,.32,-2.985), (bx+.09,.32,-2.985), (bx,.56,-3.0)], [(0,1,2)], ('#4a9a90','#e0705c','#f2b84c')[k%3], 'trim', flip_to=(0,0,1), bake=False)   # dải tam giác màu chân tường
    for k in range(3):   # simple painted wall pictures: sun, water, lotus
        px = cx-.72+.72*k; pz = -3.0-.25*1.45/H+.035; W.box((px, 1.45, pz), (.56,.86,.025), '#fff6dc', 'trim')
        if k == 0: W.add([cyl((px,1.62,pz), (px,1.62,pz+.03), .14)], '#f0a040', 'trim', res=.5); [W.box((px-.14+.09*j, 1.28, pz+.02), (.035,.24-.05*abs(j-1.5),.02), '#f0a040', 'trim') for j in range(4)]
        if k == 1: [W.box((px+(.05 if j % 2 else -.05), 1.2+.13*j, pz+.02), (.36,.045,.02), '#3f86a8', 'trim') for j in range(4)]; W.add([ell((px,1.72,pz+.015), .13,.05,.015)], '#e0705c', 'trim', res=.4)
        if k == 2: W.add([cap((px,1.12,pz+.02), (px,1.5,pz+.02), .016)], '#4a9a90', 'trim', res=.3); W.add([ell((px+d,1.62,pz+.02), .055,.13,.015,(0,0,-d*220)) for d in (-.09,0,.09)], '#e88aa0', 'trim', res=.35)
W.box((.25, 2.5, -3.6), (1.95,.42,1.0), LIM, 'architecture', 'mudbrick'); W.box((.25, 2.78, -3.55), (2.0,.14,1.14), '#fdf0cc', 'trim'); W.add([cyl((.25,2.5,-3.1), (.25,2.5,-3.06), .13)], '#f0a040', 'trim', res=.5); W.add([ell((.25+s*.36,2.5,-3.07), .26,.06,.02,(0,0,s*6)) for s in (-1,1)], '#3f86a8', 'trim', res=.4)
W.mesh([(-.75,0,-4.3), (1.25,0,-4.3), (1.25,2.4,-4.3), (-.75,2.4,-4.3)], [(0,1,2,3)], '#e8b878', 'architecture', 'plaster', flip_to=(0,0,1)); W.box((.25, 1.05, -4.24), (.95,2.0,.06), '#3c80a6', 'trim')
W.box((.35, .08, -1.45), (2.3,.16,1.2), '#fdf0cc', 'stone'); W.box((.35, .1, -.84), (2.34,.09,.04), '#3f86a8', 'trim'); W.deck(-.8, 1.5, -2.05, -.85, .16); W.clear(-.85, 1.55, -2.1, -.8)
W.box((1.15, .5, -1.75), (.62,.68,.5), '#f2c458', 'prop'); W.box((1.15, 1.0, -1.97), (.62,.75,.1), '#f2c458', 'prop'); W.box((1.15, .86, -1.74), (.52,.06,.42), '#4a90b0', 'prop'); W.box((1.15, 1.05, -1.91), (.46,.5,.03), '#4a90b0', 'prop'); W.block(1.15, -1.75, .33, .27)
rug2(W, .35, -1.42, 1.9, .85, '#c8604c', '#fff2dc', '#3f86a8', y=.158); W.add([cap((1.15+q*.33, .9, -1.95), (1.15+q*.33, .9, -1.56), .04) for q in (-1,1)], '#f6d47c', res=.4); W.add([ball((1.15+q*.33, .92, -1.54), .06) for q in (-1,1)], '#e0705c', res=.42); W.add(cyl((1.15,1.5,-1.96), (1.15,1.5,-1.9), .16), '#f0a040', 'trim', res=.6); W.add([ell((1.15+q*.2,1.5,-1.93), .14,.05,.02,(0,0,q*8)) for q in (-1,1)], '#3f86a8', 'trim', res=.4)
sphinx(-2.45, -1.05, 1.0); sphinx(4.95, -1.35, .95)
# hồ sen lát đá
W.box((3.25, .06, -.78), (1.5, .16, .82), '#fdf0cc', 'stone'); W.box((3.25, .12, -.78), (1.26, .06, .58), '#5ab4d8', 'trim'); W.box((3.25, .02, -.365), (1.52, .06, .02), '#3f86a8', 'trim'); [lotusf(*q) for q in ((2.95,.155,-.66,'#f29ec0'), (3.5,.155,-.7,'#8cc0f0'), (3.2,.155,-.92,'#f29ec0'))]; papyrus(3.75, -.95, 6, .7, .15); papyrus(2.72, -.95, 5, .6, .15); W.block(3.25, -.78, .78, .42)
# bàn lễ vật giữa hai cột, bình nước trên giá
W.table(3.2, -2.2, 1.1, .46, .56, col='#d8a868', leg='#3f86a8'); basket(W, 2.92, -2.2, .16, .13, fill=('#a8506a','#c8644c'), y=.56, fr=.042); basket(W, 3.5, -2.2, .15, .12, fill=('#ffd84a','#8cc054'), y=.56, fr=.05); [W.add(ell((3.2+.09*(k-1), .6+.05*(k%2), -2.16), .085,.045,.06), '#e8b468', res=.4) for k in range(3)]
W.box((-2.45, .3, -2.35), (1.25, .08, .4), '#a87448', 'wood'); [W.box((-2.45+q*.55, .14, -2.35), (.07, .28, .34), '#a87448', 'wood') for q in (-1,1)]; [jar(-2.85+.4*k, -2.35, .16, .46, ('#d98a5c','#3f86a8','#e6a878')[k], y=.34) for k in range(3)]; W.block(-2.45, -2.35, .63, .2)
papyrus(-4.25, -.95, 8, 1.05); papyrus(5.6, -.8, 7, 1.0)
# lư trầm hai bên bậc
for x in (-1.0, 1.72): W.add(lathe([(.13,0), (.13,.05), (.03,.1), (.03,.5), (.12,.58), (.12,.62), (.09,.62), (0,.58)], (x,0,-1.0 if x > 0 else -1.55)), '#f2b84c', res=.42); W.block(x, -1.0 if x > 0 else -1.55, .13)
# thuyền buồm trên sông xa
for bx, bz, s_, c in ((-3.9,-12.5,1.0,'#fff6e0'), (4.6,-13.5,.9,'#f6b87c')): W.add(ell((bx,.05,bz), 1.0*s_,.2*s_,.3*s_), '#b8784c', 'wood', res=.5); W.cyl((bx,.1,bz), .03, 1.9*s_, '#8e6656', res=.25); W.mesh([(bx-.7*s_,.5*s_,bz+.03), (bx+.75*s_,.7*s_,bz+.03), (bx+.1*s_,2.3*s_,bz+.03)], [(0,1,2)], c, 'trim', flip_to=(0,0,1), bake=False)
lotus(-1.55, -1.75, 2.15); lotus(2.35, -1.75, 2.15); lotus(-3.35, -1.5, 2.15); lotus(4.1, -1.5, 2.15)
W.add([cyl((-4.9,0,-2.6), (-4.9,3.3,-2.6), .24,.15,n=4), cyl((-4.9,3.3,-2.6), (-4.9,3.6,-2.6), .15,.01,n=4)], '#fbe0b0', 'stone', res=1, smooth_=False); W.box((-4.9,.12,-2.6), (.75,.24,.75), '#fdf0cc', 'stone'); W.block(-4.9, -2.6, .38)
jar(-3.0, -.7, .15, .4, '#d98a5c'); jar(-3.3, -.85, .12, .3, '#3f86a8'); jar(4.35, -.8, .14, .38, '#e6a878')
palm(W, -4.1, -3.4, 1.15); palm(W, 5.2, -2.6, 1.2); palm(W, -6.0, -3.6, 1.0); palm(W, 6.4, -2.6, 1.05); palm(W, -7.2, -6.2, 1.1); palm(W, 6.6, -6.6, 1.15); palm(W, -5.9, -8.0, 1.0)
for x, z, s in ((.3, -38, 13.0),):   # one pyramid framed by the gate
    H = s*.78; V_ = [(x-s,-1,z+s), (x+s,-1,z+s), (x+s,-1,z-s), (x-s,-1,z-s), (x,H,z)]; W.mesh(V_, [(0,1,4), (1,2,4), (3,0,4)], lambda P, n, H=H: mix('#e8b878', '#ffe8b4', ss(n[:,2]-n[:,0]*.4+P[:,1]/H*.2, .1, .9)), 'distant', bake=False)
# ── c · phố ô giấy dầu
W.zone('c')
W.paving(-5.6, 6.2, -.05, 1.52, 'cobble', '#d4e0e6', .032); W.deck(-5.6, 6.2, -.05, 1.52, .03); W.paving(-5.6, 6.2, -2.4, -.05, 'paving', '#dce8ea', .02)
W.room(.2, -.5, w=4.3, d=2.4, h=2.2, wall=('plaster', '#fdf2dc'), floor=('deck', '#ffffff'), roof=('curvedtile', '#5f98a8'), rtype='gable', rh=3.35, curve_=.6, side=.6, posts='#3f8494', beam='#c8564c', ridge='#3f7484')
W.table(-.45, -1.6, 1.6, .56, .52, id='banO', col='#d8a878', leg='#4a86a6'); W.shelf(1.75, -2.72, .9, 1.5, .28, 3, fill='cloth', col='#6aa4b0')
W.box((-.4, 1.35, -2.84), (.95,1.15,.05), '#c8564c'); W.box((-.4, 1.35, -2.82), (.85,1.05,.04), '#fff8e4'); W.add([cap((-.62,.95,-2.79), (-.3,1.4,-2.79), .013), cap((-.3,1.4,-2.79), (-.1,1.72,-2.79), .01), cap((-.42,1.24,-2.79), (-.12,1.3,-2.79), .008)], '#6a5a68', res=.4); W.add([ball((-.62+.13*k, 1.02+.2*k, -2.785), .034) for k in range(4)] + [ball((-.14,1.32,-2.785), .034), ball((-.24,1.6,-2.785), .03)], '#f27a90', res=.3)
for x, c0, c1, y in ((-1.35,'#f2a04c','#fff0c0',1.62), (1.35,'#e8789a','#ffdce4',1.66), (2.0,'#7cbf8c','#e8f6dc',1.5)): parasol(x, -1.75, 0, .34, c0, c1, y=y, n=6, drop=.19); W.add([cap((x,y,-1.75), (x,2.6,-1.75), .006)], '#8e6656', res=.22)   # ô con treo xà nhà
W.wallshelf(-1.45, 1.42, -2.86, .85, 'jars', '#c08e64'); [W.add([cap((-1.72+.14*k,1.3,-2.8), (-1.72+.14*k,1.08,-2.8), .012)], '#d8bc70', res=.28) for k in range(5)]; [W.add([ell((-1.72+.14*k,1.05,-2.8), .022,.05,.018)], ('#5c4650','#e8705c','#3f86a8','#5c4650','#f0a84c')[k], res=.3) for k in range(5)]   # bút vẽ treo
W.add([cap((-1.72+.05*k-.02*(k%2), .05, -2.45+.05*(k%2)), (-1.68+.045*k, 1.25+.08*(k%3), -2.66), .018) for k in range(8)], lambda P, n: mix('#b8c868', '#e8dc98', ss(np.sin(P[:,1]*18), .3, .9)), res=.24); W.block(-1.6, -2.5, .2)   # bó nan tre dựng góc
basket(W, .75, -2.45, .2, .3, '#d8b468'); [W.add([cap((.75+.08*math.cos(k*1.26), .3, -2.45+.08*math.sin(k*1.26)), (.75+.13*math.cos(k*1.26), .82+.06*(k%2), -2.45+.09*math.sin(k*1.26)), .034)], ('#fff6e4','#f8d8d0','#fff0c0','#d8ecf0','#fff6e4')[k], res=.34) for k in range(5)]   # cuộn giấy
rug2(W, .2, -.86, 2.6, .5, '#c8564c', '#fff2dc', '#3f86a8')
W.add([cyl((1.7,.05,-1.72), (1.7,.36,-1.72), .15,.13), cyl((1.7,.36,-1.72), (1.7,.4,-1.72), .19)], '#c08458', res=.45); W.teaset(1.7, .4, -1.72, '#7ab8c8', .8); W.block(1.7, -1.72, .2)
W.sign('Tiệm ô giấy dầu', (.2, 2.42, .05), 1.8, .34, bg='#a8443c', fg='#ffe6a0', edge='#7c302c')
for x, y, c in ((-1.72, 1.92, '#f27a6a'), (2.12, 1.92, '#f27a6a')): W.lantern(x, y-.12, -.25, .13, c); W.cyl((x, y+.03, -.25), .006, .16, '#8e6656')

# open umbrellas drying on the ground and hanging from a bamboo frame
for x, z, h, r, c0, c1, tl in ((-2.75, -.95, .62, .52, '#f08a78', '#ffd8c4', 32), (2.95, -.8, .62, .52, '#58b0b8', '#d4f0ec', -34), (3.55, -1.35, .66, .5, '#f2c04c', '#fff0b8', -20)): parasol(x, z, h, r, c0, c1, tilt=tl, n=6, drop=.24, pole='#c8a468'); W.block(x, z, .3); W.clear(x-.5, x+.5, z-.45, z+.45)
W.add([cap((-4.6+dx, 0, -1.7), (-4.6+dx, 2.3, -1.7), .035) for dx in (0, 2.0)] + [cap((-4.8, 2.2, -1.7), (-2.4, 2.2, -1.7), .032)], '#b8b860', 'wood', res=.4); W.block(-4.6, -1.7, .08); W.block(-2.6, -1.7, .08)
for x, c0, c1 in ((-4.2, '#f6b84c', '#fff0c0'), (-3.6, '#e8789a', '#ffdce4'), (-3.0, '#5a9cc8', '#d8ecf8')): parasol(x, -1.7, 0, .36, c0, c1, y=2.06, n=6, drop=.2)
W.house(-4.3, -4.0, w=3.2, d=2.8, wh=2.2, rh=3.5, axis='x', wall=('plaster', '#fdeedc'), roof=('curvedtile', '#5f98a8'), curve_=.6, ridge='#3f7484', corner='#3f8494', trimcol='#3f8494'); W.window(-5.1, 1.25, -4.0, .75, .75, frame='#3f8494', glow=True); W.door(-3.7, -4.0, .8, 1.65, '#c8564c', frame='#3f8494')
W.house(5.0, -3.6, w=3.0, d=2.8, wh=2.2, rh=3.5, axis='x', wall=('plaster', '#e4f2ea'), roof=('curvedtile', '#6c8cb8'), curve_=.6, ridge='#4a6894', corner='#3f8494', trimcol='#3f8494'); W.window(5.7, 1.25, -3.6, .75, .75, frame='#3f8494', glow=True); W.door(4.3, -3.6, .8, 1.65, '#c8564c', frame='#3f8494'); [W.lantern(x, 1.95, -3.25, .12, '#f27a6a') for x in (3.75, 4.9)]
bam(W, 3.0, -2.9, .82); bam(W, 6.2, -1.4, .75); pt(W, -2.3, -.35, .19, .3, '#3f86a4', fl='#f29eb6'); pt(W, 2.62, -.3, .19, .3, '#3f86a4', fl='#fff0dc'); shr(W, 4.6, -1.7, .36, fl='#f27a90'); brl(W, -5.5, -1.1)
# hàng bánh hấp bên đường, dây đèn, vũng nước
W.table(4.45, -.98, .95, .46, .5, col='#d8a878', leg='#a8443c'); [W.add([cyl((4.28,.5+.1*k,-.98), (4.28,.59+.1*k,-.98), .16)], ('#e0b878','#c89a5c')[k%2], res=.5) for k in range(3)]; W.add([cyl((4.7,.5,-.98), (4.7,.58,-.98), .15)], '#e0b878', res=.5); [W.add(ell((4.7+.06*math.cos(k*2.1),.61,-.98+.06*math.sin(k*2.1)), .05,.045,.05), '#fffaf0', res=.36) for k in range(3)]
W.add([cap((4.0,0,-1.2), (4.0,1.72,-1.2), .025), cap((4.9,0,-1.2), (4.9,1.72,-1.2), .025)], '#a87448', res=.3); W.awning(4.45, 1.74, -1.24, 1.15, .55, '#e8705c', '#fff2dc', .2, 6); W.block(4.95, -1.2, .06)
P_ = [(-2.2+(i/12)*-2.3, 2.62-.28*math.sin(math.pi*i/12), -.6-(i/12)*.5) for i in range(13)]; W.add(tube(P_, .009), '#8e6656', res=.25); [W.lantern(P_[k][0], P_[k][1]-.13, P_[k][2], .095, c) for k, c in ((2,'#f27a6a'), (5,'#f2b84c'), (8,'#f27a6a'), (11,'#f2b84c'))]
for x, z, a, b in ((-1.35,.62,.34,.1), (1.5,.95,.4,.12), (3.1,.35,.3,.09), (-3.0,.9,.36,.11)): W.add(ell((x,.036,z), a,.006,b), '#8cc4dc', 'trim', res=.6)
_t = W.tree; W.tree = lambda x, z, s=1.0, kind='round', y=None: (palm(W, x, z, s*1.05) if z > -20 and abs(W.x0+x) < 6 and kind == 'round' else None) if abs(W.x0+x) < 8.5 and z > -30 else (None if W.x0+x < -7 and z > -19 and W.x0+x > -17 else _t(x, z, s, kind, y))   # Ai Cập chỉ có cọ, bãi biển nhìn thoáng ra khơi
W.zone('all', 0); _t(-5.1, -19.5, 2.3); W.orchard(n=4, avoid=()); W.forest(); W.mountains('soft')
slim(W, 1.0); os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
