import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch07', zones=dict(a=-12.5, b=0, c=12.5), theme='desert', seed=7, path='sand', theme_over=dict(density=.34, flowers=dict(butter=.6, pink=.5))); W_init(W)
CR, BL, TE, CO, YE, SA = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#fdeed0'
W.zone('all', 0); W.water(-60, 60, -9.6, -7.0, y=-.16, shore=1.3); W.water(-6.8, 7.2, -9.0, -3.75, y=-.16, shore=1.2)   # con suối xanh qua ốc đảo, rộng ra ở bãi cát
def dome(x, z, w, d, h, col=SA, dc='#4a94b0', door=None, win=(), dcol=BL, r=None):   # nhà ốc đảo mái vòm
    W._walls(x-w/2, x+w/2, z, z-d, h, h, 'x', 'plaster', col); W.box((x, h+.05, z-d/2), (w+.16, .18, d+.16), CR, 'trim'); r = r or min(w, d)*.42
    if z > -5:
      for k in range(int(w/.42)): W.box((x-w/2+.21+k*(w-.42)/max(1, int(w/.42)-1), h+.22, z-.04), (.2, .18, .1), CR, 'trim')
    W.add([cyl((x, h+.12, z-d/2), (x, h+.36, z-d/2), r*1.02, n=20)], CR, 'trim', res=(.6 if z > -5 else .4)); W.add(lathe([(r, 0), (r*1.03, r*.3), (r*.86, r*.72), (r*.45, r*1.02), (.05, r*1.2), (0, r*1.22)], (x, h+.34, z-d/2), n=20), lambda P, n: mix(dc, '#d4f0f4', ss(n[:, 1]*.6+n[:, 0]*-.3+n[:, 2]*.3, .1, 1.2)*.7), 'roof', res=(.7 if z > -5 else .5)); W.ball((x, h+.40+r*1.22, z-d/2), .07, '#f0c45c', res=.4)
    if door is not None: arch(W, x+door, z+.01, .8, (0, 1.6), dcol); W.ball((x+door+.24, .78, z+.09), .035, '#f0c45c', res=.3)
    for cx, cy in win: arch(W, x+cx, z+.01, .46, (cy, .72), '#8cc8e0')
    W.box((x, .1, z-d/2), (w+.12, .2, d+.12), '#e4d0b0', 'stone'); W.clear(x-w/2-.1, x+w/2+.1, z-d-.1, z+.1); W.block(x, z-d/2, w/2+.08, d/2+.08)
def spice(x, z, col, r=.19, h=.22, y=None, bag='#ecd8ac'):   # bao gia vị mở miệng, bột vun thành chóp
    y = W._floor(x, z) if y is None else y
    W.add([lathe([(r*.86, 0), (r*1.06, h*.45), (r*.96, h*.9), (r*1.10, h), (r*.92, h*1.04), (0, h*.9)], (x, y, z), n=14)], lambda P, n: mix(bag, '#b8946c', ss(nz3(P, 24), .2, .5)*.4), res=.6)
    W.add([lathe([(r*.9, 0), (r*.45, r*.62), (r*.12, r*1.02), (0, r*1.08)], (x, y+h*.96, z), n=14)], lambda P, n: mix(col, '#fff4d8', ss(n[:, 0]*-.5+n[:, 2]*.5+nz3(P, 30)*.25, .2, 1.1)*.5), res=.6)
    if y < .3: W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
SP = ['#f0a030', '#d8503c', '#8cb04c', '#e8c040', '#b8683c', '#c05a7c']
def camel(x, z, yaw=0, s=1.0, c='#e8bc84', y=None):   # lạc đà nằm nghỉ, tròn trịa
    W.clay([([ell((0, .34, 0), .46, .24, .25), ell((-.02, .60, 0), .20, .20, .16), cap((.38, .38, 0), (.62, .60, 0), .12, .09), cap((.62, .60, 0), (.64, .92, 0), .09, .075), ell((.74, .98, 0), .16, .095, .09, (0, 0, -8)), cap((-.44, .38, 0), (-.54, .20, 0), .03, .025)], lambda P, n: mix(c, '#fbe4b8', ss(n[:, 1]+nz3(P, 6)*.3, -.2, 1.0))),
            ([ell((a, .10, q*.24), .20, .09, .08) for a in (-.26, .26) for q in (-1, 1)], '#d0a070'), ([ell((.62, 1.06, q*.075), .03, .05, .02) for q in (-1, 1)], '#d0a070'), ([ell((-.02, .52, 0), .26, .17, .20)], stripes('#4a94b0', '#fff2dc', 26, 0)), ([ball((.80, 1.02, q*.075), .016) for q in (-1, 1)], '#3a2a30')], (x, W._floor(x, z) if y is None else y, z), yaw, s, voxel=.022, tris=1100); W.block(x, z, .6*s, .35*s, yaw=yaw); W.clear(x-.6*s, x+.6*s, z-.35*s, z+.35*s)
def parasol(x, z, h=1.85, r=.95, c='#4a9cc0', c2=CR):
    W.add([cap((x, 0, z), (x, h, z), .03)], CR, res=.3); X0 = W.x0+x; W.add(lathe([(r, h-.38), (r*.55, h-.08), (0, h+.04), (0, h-.02), (r*.5, h-.14)], (x, 0, z), n=20), lambda P, n: np.where((np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-X0)*5) > 0)[:, None], hexrgb(c), hexrgb(c2)), res=.9); W.block(x, z, .08)
# ── a · kho gia vị của cô Lụa
W.zone('a')
dome(-4.55, -2.55, 2.5, 2.4, 2.0, '#ffe2bc', '#4a94b0', door=.55, win=((-.55, .85),))
W.room(.75, -.4, w=4.9, d=2.7, h=2.25, wall=('plaster', '#dcf0e6'), floor=('floortile', '#fbf0dc'), roof=('plaster', '#fff0d2'), rtype='flat', back_window=[], side=.5, posts=CR, beam='#4a94b0', oh=.18); ZB = -3.1+.04
for k in range(9): W.box((-1.45+k*.55, 2.60, -.30), (.26, .22, .12), CR, 'trim')
W.add([cyl((2.55, 2.42, -1.75), (2.55, 2.66, -1.75), .74, n=22)], CR, 'trim', res=.6); W.add(lathe([(.72, 0), (.75, .22), (.62, .52), (.33, .75), (.05, .88), (0, .9)], (2.55, 2.64, -1.75), n=22), lambda P, n: mix('#3f8cac', '#d4f0f4', ss(n[:, 1]*.6+n[:, 0]*-.3+n[:, 2]*.3, .1, 1.2)*.7), 'roof', res=.7); W.ball((2.55, 3.58, -1.75), .07, '#f0c45c', res=.4)
W.sign('Kho gia vị cô Lụa', (.2, 2.62, .0), 2.1, .36, bg='#3f8ca8', edge='#2f6c88'); drape(W, .75, 2.12, -.34, 4.7, .24, '#e87a64', '#ffd88a', 7)
tilewall(W, .75, .84, ZB, 4.6, .28, '#ffffff', '#8ccad8'); arch(W, .72, ZB, .9, (1.05, 1.0), '#a4d8ec'); W.box((.72, 1.06, ZB+.1), (1.1, .05, .2), CR, 'trim'); [W.box((.72+dx, 1.5, ZB+.09), (.04, .84, .03), CR, 'trim') for dx in (-.15, .15)]; W.curtain(.72, 1.56, ZB+.03, 1.05, .95, YE)
YC = counter(W, .72, -2.82, w=1.75, h=.70, col='#4f9cb4', doors=4, d=.46, sink=False); jars(W, .36, YC, -2.92, ('#f0a030', '#d8503c', '#8cb04c', '#e8c040', '#b08ad0'), .05, .13, .125)
W.add([cap((1.18, YC, -2.8), (1.18, YC+.34, -2.8), .014), cap((.98, YC+.32, -2.8), (1.38, YC+.32, -2.8), .010), ball((1.18, YC+.36, -2.8), .025)]+[cyl((1.18+q*.2, YC+.14, -2.8), (1.18+q*.2, YC+.155, -2.8), .085, .095, n=14) for q in (-1, 1)]+[cap((1.18+q*.2, YC+.16, -2.8), (1.18+q*.2, YC+.32, -2.8), .004) for q in (-1, 1)]+[cyl((1.18, YC, -2.8), (1.18, YC+.03, -2.8), .1, n=14)], '#f0c45c', res=.45)   # cân đĩa
W.shelf(-1.12, -2.9, .95, 1.75, .3, 5, fill='jars', col='#e8c090'); W.shelf(2.55, -2.9, .95, 1.75, .3, 5, fill='mix', col='#e8c090'); W.wallshelf(-.28, 1.45, ZB, .62, 'jars'); W.wallshelf(1.72, 1.45, ZB, .62, 'jars')
for x, c in ((-.35, '#e84c38'), (-.15, '#fff2dc'), (1.62, '#e84c38'), (1.82, '#f2b84c')): dots(W, [(x+.03*(j % 2-.5), 1.98-.052*j, ZB+.09+.012*(j % 3)) for j in range(6)], .042, c)   # chùm ớt, tỏi, chanh khô
herbs(W, .02, 2.0, ZB+.08, '#6fae62', 1.0); herbs(W, 1.42, 2.0, ZB+.08, '#8cb858', 1.0, '#c8a0e0')
for s in (-1, 1): W.add([cap((-1.62+s*.13, .05, -2.2), (-1.55+s*.11, 1.75, -2.68), .022)], '#a8704a', 'wood', res=.25) if False else None
W.table(.35, -1.22, 2.35, .72, .52, col='#f0cfa0', leg='#4a94b0', id='ban'); rug2(W, .35, -.68, 3.1, .5, '#f2a08c', '#fff2dc', '#4a94a8')
for x, c in ((-.75, CO), (.75, YE), (2.2, '#5aa8c8')): lampL(W, x, 1.72, -1.45, c, .4)
stool(W, -1.2, -1.75, CO, .34); W.barrel(2.72, -1.15, .22, .5); jar(W, 2.72, .5, -1.15, .11, .22, '#4a94a8')
for i, x in enumerate((3.75, 4.3, 4.85, 5.4)): spice(x, -.98, SP[i]); spice(x+.16, -1.52, SP[(i+3) % 6], y=.30, h=.18); 
W.box((4.75, .15, -1.52), (2.3, .3, .5), '#c89060', 'wood'); W.block(4.75, -1.52, 1.15, .27); W.clear(3.5, 6.0, -1.9, -.7)
for x in (3.6, 5.95): W.cyl((x, 0, -.75), .035, 1.75, CR, prof='trim', res=.3); W.cyl((x, 0, -1.95), .035, 2.0, CR, prof='trim', res=.3); W.block(x, -.75, .06)
W.awning(4.78, 2.02, -1.98, 2.6, 1.35, '#f2b84c', CR, drop=.36, n=11)
W.mark('gia', -2.6, .008, -.72); W.clear(-3.2, -2.0, -1.1, -.3); pt(W, 3.32, -.25, .19, .3, '#e08a5c', fl='#ffd85a')
jar(W, -3.35, 0, -2.05, .24, .5, '#4a94a8'); jar(W, -5.35, 0, -2.1, .22, .44, '#e08a5c'); W.block(-3.35, -2.05, .24); W.bench(-4.75, -1.6, 1.1, '#3c80a6'); spice(-5.75, -1.5, SP[1]); spice(-6.2, -1.15, SP[3]); W.crate(-6.35, -1.75, .42)
camel(6.9, -2.5, 200, 1.0); palm(W, -6.9, -2.6, 1.05); palm(W, 6.35, -3.3, 1.1); palm(W, -2.55, -4.9, 1.05); dome(3.0, -11.4, 3.4, 2.6, 2.3, '#ffecc8', '#e08a5c', door=0, win=((-1.0, .9), (1.0, .9))); dome(-6.6, -11.2, 3.0, 2.6, 2.2, '#f8dcc0', '#4a94b0', door=.6, win=((-.6, .9),))
reeds(W, 1.5, -6.4, 10, .75); reeds(W, -4.2, -6.3, 8, .7); sailship(W, -1.0, -8.5, -.22, .62, '#a8644c', '#fff2dc', 8)
# ── b · bãi cát bên dòng nước xanh
W.zone('b'); W.clear(-6.6, 6.6, -3.6, 0)
W.mesh([(-2.45, .06, -.62), (2.45, .06, -.62), (2.45, .06, -2.75), (-2.45, .06, -2.75)], [(0, 1, 2, 3)], '#ffffff', 'wood', 'deck', flip_to=(0, 1, 0)); W.box((0, .02, -.6), (4.98, .1, .06), '#c89060', 'wood'); W.deck(-2.45, 2.45, -2.75, -.6, .06)
for x in (-2.4, 2.4):
    for z, h in ((-.72, 2.1), (-2.7, 2.4)): W.cyl((x, 0, z), .05, h, CR, prof='trim', res=.35); W.ball((x, h+.05, z), .075, '#f0c45c', res=.35); W.block(x, z, .08)
def sail(x0, x1, z0, y0, z1, y1, dip=.26, n=10, m=4, c0='#4a9cc0', c1=CR):   # mái vải võng xuống
    V_ = [(x0+(x1-x0)*i/n, y0+(y1-y0)*j/m-dip*math.sin(math.pi*i/n)*(.55+.45*math.sin(math.pi*j/m)), z0+(z1-z0)*j/m) for j in range(m+1) for i in range(n+1)]; F_ = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(m) for i in range(n)]
    for q in range(n):
        f = [F_[j*n+q] for j in range(m)]; W.mesh(V_, f, (c0, c1)[q % 2], 'roofo', flip_to=(0, 1, 0), smooth_=True); W.mesh([(a, b-.02, c) for a, b, c in V_], f, ('#6cb4d0', '#fff2dc')[q % 2], 'roofo', flip_to=(0, -1, 0), smooth_=True)
sail(-2.4, 2.4, -.72, 2.1, -2.7, 2.4)
W.bunting((-2.4, 2.02, -.68), (2.4, 2.02, -.68), 12, .3); W.sign('Bãi thử núi lửa', (-3.75, .95, -1.75), 1.5, .34, post=True, bg='#3f8ca8', edge='#2f6c88')
W.table(0, -1.27, 2.75, .98, .34, col='#f0cfa0', leg='#4a94b0', id='bannui'); W.box((0, .27, -.80), (2.7, .15, .03), '#f6dcae', 'trim'); [W.box((x, .27, -.782), (.18, .10, .012), c, 'trim') for x, c in zip((-1.1, -.55, 0, .55, 1.1), ('#5aa8c8', '#f2b84c', '#e87a64', '#f2b84c', '#5aa8c8'))]
W.sign('Nước', (-.76,   .455, -.80), .42, .14, bg='#3f8cb8', edge='#2f6c98'); W.sign('Giấm', (.76,   .455, -.80), .42, .14, bg='#e08a3c', edge='#b8682c')
rug2(W, 0, -2.25, 3.6, .5, '#f2b84c', '#fff2dc', '#e87a64', y=.068); W.crate(-3.0, -2.5, .36); W.sack(3.0, -2.45, .3); lampL(W, -1.35, 1.72, -1.9, CO, .4); lampL(W, 1.35, 1.72, -1.9, YE, .4)
def castle(x, z, s=1.0):   # lâu đài cát
    SD = lambda P, n: mix('#d8ac6c', '#fff0c4', ss(n[:, 1]*.6+n[:, 2]*.3+nz3(P, 20)*.3, -.3, .9))
    W.add([cyl((q*.27*s, 0, dz*s), (q*.27*s, h*s, dz*s), .13*s, .115*s, n=12) for q, dz, h in ((-1, 0, .34), (1, 0, .34), (0, -.1, .5))]+[cyl((q*.27*s, h*s, dz*s), (q*.27*s, (h+.16)*s, dz*s), .13*s, .01*s, n=12) for q, dz, h in ((-1, 0, .34), (1, 0, .34), (0, -.1, .5))]+[box((0, .12*s, .02*s), .27*s, .12*s, .08*s, .01)], SD, at=(x, 0, z), res=.7); W.add([cap((0, .64*s, -.1*s), (0, .86*s, -.1*s), .01)], CR, at=(x, 0, z), res=.3); W.add(extr([(0, 0), (.16*s, -.05*s), (0, -.1*s)], .01, (x, .86*s, z-.1*s)), CO, res=.4); W.block(x, z, .42*s, .22*s)
castle(-4.75, -1.15, 1.1); castle(4.35, -2.6, 1.0); W.zone('b')
def pail(x, z, c): W.add(lathe([(.09, 0), (.125, .2), (.135, .21), (.115, .21), (.1, .15), (0, .15)], (x, 0, z), n=14), c, res=.6); W.add(ring((x, .20, z), .125, .010, axis='z', a0=0, a1=180, n=8), CR, res=.35); W.block(x, z, .13)
pail(-3.95, -.75, CO); pail(3.05, -.8, BL); pail(5.0, -2.1, YE); W.add([cap((3.35, .03, -.75), (3.62, .05, -.95), .016), ell((3.70, .04, -1.0), .08, .02, .06, (0, 40, 0))], CO, res=.4)
parasol(4.7, -1.45, 1.9, 1.0, '#e87a64'); W.box((4.6, .03, -1.0), (1.3, .03, .5), '#5aa8c8', 'trim'); [W.box((4.6+q, .048, -1.0), (.12, .006, .5), CR, 'trim') for q in (-.4, 0, .4)]; W.crate(5.65, -1.2, .36); vegbasket(W, 3.95, -1.45, 'lemon', .17, .17)
palm(W, -5.9, -2.7, 1.1); palm(W, 6.1, -2.9, 1.05); palm(W, -3.1, -3.35, 1.0); reeds(W, -4.9, -3.5, 10, .7); reeds(W, 2.9, -3.45, 9, .7); reeds(W, 5.3, -3.5, 9, .7); W.rock(-6.4, -1.7, .32, '#f0d8b0'); W.rock(3.4, -3.2, .26, '#f0d8b0'); W.rock(-2.2, -3.4, .24, '#f0d8b0')
sailship(W, 2.0, -7.0, -.22, .85, '#3f86a4', '#fff2dc', -10); basketboat(W, -3.6, -5.3, -.2, .5); archbridge(W, -8.4, -5.4, -5.9, .9, .6) if False else None
dome(-3.6, -11.6, 3.6, 2.8, 2.4, '#fff0d0', '#4a94b0', door=.8, win=((-.9, .9), (-.1, .9))); dome(1.6, -12.4, 2.8, 2.6, 2.9, '#ffe2bc', '#e08a5c', door=0, win=((-.8, 1.4), (.8, 1.4))); dome(6.2, -11.4, 3.0, 2.6, 2.1, '#f8e4c8', '#5f9cb8', door=-.6, win=((.6, .85),))
palm(W, -.8, -10.8, 1.2); palm(W, 4.1, -10.9, 1.15)
# ── c · xưởng bong bóng khổng lồ
W.zone('c'); W.paving(-3.5, 3.5, -3.0, -.1, 'tiles', '#cfe6ee')
YP = plinth(W, 0, -1.55, 1.2, .16, '#fff4e0', '#e08a5c'); W.mark('binh', 0, YP, -1.55)
for s in (-1, 1):   # khung treo có ròng rọc và ống dẫn
    W.box((s*2.35, 1.45, -2.45), (.2, 2.9, .2), '#4a94b0', 'trim'); W.box((s*2.35, .1, -2.45), (.5, .2, .5), CR, 'stone'); W.block(s*2.35, -2.45, .25); W.add([cap((s*2.35, 2.2, -2.45), (s*1.65, 2.85, -2.45), .05)], '#4a94b0', 'trim', res=.35)
    W.add([extr(gear(.36, .28, 12), .07, (s*2.35, 1.35, -2.30))], ('#f2b84c', CO)[s > 0], 'trim', res=.6); W.add([cyl((s*2.35, 1.35, -2.27), (s*2.35, 1.35, -2.22), .09, n=12)], CR, res=.5); W.add([extr(gear(.23, .17, 9), .07, (s*2.35-s*.33, .92, -2.30))], ('#5aa8c8', '#8cc26c')[s > 0], 'trim', res=.6)
W.box((0, 2.92, -2.45), (5.1, .2, .22), '#3c80a6', 'trim'); W.sign('Xưởng bong bóng', (0, 2.94, -2.30), 2.3, .38, bg='#e08a5c', edge='#b8623c')
for x, c in ((-1.75, '#f27a90'), (1.75, '#ffd85a')): W.cyl((x, 2.35, -2.45), .012, .5, CR, res=.3); W.add(lathe([(.05, 0), (.06, .16), (.24, .42), (.25, .45), (.2, .43), (0, .2)], (x, 1.95, -2.45), n=16), c, res=.7)   # phễu treo
def shed(x, wall, rf, fill):   # hai gian kệ hai bên
    W.room(x, -1.25, w=2.1, d=1.55, h=2.0, wall=('clapboard', wall), floor=('deck', '#ffffff'), roof=('tiles', rf), side=.6, posts=CR, beam='#4a94b0', oh=.2); zb = -2.8+.04
    W.shelf(x, zb+.14, 1.7, 1.55, .28, 4, fill='none', col='#e8c090')
    for r in range(4):
        for k in range(6 if r % 2 else 5):
            X = x-.68+k*(1.36/(5 if r % 2 else 4)); y = .10+r*.385; c = ('#f29eb6', '#5aa8c8', '#ffd85a', '#8cc26c', '#e87a64', '#b08ad0')[(k*2+r) % 6]
            if (r+k) % 2: W.add(lathe([(.075, 0), (.08, .02), (.025, .15), (.025, .2), (0, .2)], (X, y+.02, zb+.2), n=8), c, res=.36)
            else: W.add([ell((X, y+.13, zb+.2), .075, .095, .075), ], c, res=.34)
    lampL(W, x, 1.72, -1.75, YE, .3); W.table(x, -1.55, 1.1, .4, .46, col='#f0cfa0', leg='#4a94b0'); bowl(W, x-.3, .46, -1.55, .12, '#5aa8c8', '#fff6e4'); jug(W, x+.05, .46, -1.6, 1.0, CO); jars(W, x+.35, .46, -1.55, ('#ffd85a', '#f29eb6'), .045, .11, .12)
shed(-4.55, '#ffe2bc', '#e08a5c', 0); shed(4.55, '#dcf0e6', '#5f9cb8', 1)
def balloons(x, z, y, cols, n=5):   # chùm bóng buộc dây
    for k in range(n):
        a = k*2.4; q = (x+math.cos(a)*.24*(k > 0), y+.18*(k % 3)+(.2 if k == 0 else 0), z+math.sin(a)*.16); W.add([ell(q, .15, .18, .15), ], lambda P, n, c=cols[k % len(cols)]: mix(c, '#ffffff', ss(n[:, 1]*.6-n[:, 0]*.5+n[:, 2]*.4, .75, 1.15)*.8), res=.42); W.add([cap((q[0], q[1]-.17, q[2]), (x, y-.75, z), .005)], CR, res=.16)
for x, y, c in ((-3.35, 2.75, ('#f27a90', '#ffd85a', '#5aa8c8')), (3.35, 2.75, ('#8cc26c', '#e87a64', '#ffe48a'))): W.cyl((x, 0, -1.0), .035, 2.05, CR, prof='trim', res=.3); balloons(x, -1.0, y, c, 6); W.block(x, -1.0, .08)
W.box((-6.1, .3, -1.5), (.7, .6, .5), '#5aa8c8', 'trim'); W.box((-6.1, .62, -1.5), (.78, .05, .58), CR, 'trim'); balloons(-6.1, -1.5, 1.45, ('#f2b84c', '#b08ad0', '#f29eb6'), 5); W.block(-6.1, -1.5, .4, .3); W.bench(6.2, -1.2, 1.1, '#3c80a6'); balloons(6.75, -1.6, 1.4, ('#5aa8c8', '#f27a90', '#ffd85a'), 4)
bulbline(W, (-3.35, 2.0, -.95), (-2.35, 2.6, -2.3), 5, .15); bulbline(W, (2.35, 2.6, -2.3), (3.35, 2.0, -.95), 5, .15); pt(W, -3.0, -.35, .2, .32, '#3f86a4', fl='#f27a90'); pt(W, 3.0, -.35, .2, .32, '#e08a5c', fl='#ffd85a')
dome(-4.4, -11.6, 3.4, 2.8, 2.5, '#fff0d0', '#4a94b0', door=.7, win=((-.7, .9),)); dome(4.6, -11.8, 3.6, 2.8, 2.4, '#ffe2bc', '#5f9cb8', door=-.7, win=((.7, .9),)); dome(0, -12.6, 2.6, 2.4, 3.3, '#f8e4c8', '#e08a5c', win=((0, 1.6),)); palm(W, -6.3, -3.6, 1.1); palm(W, 6.4, -3.5, 1.1); palm(W, 2.4, -5.2, 1.0); palm(W, -2.5, -5.0, 1.05); reeds(W, 0, -6.4, 10, .8); reeds(W, 4.2, -6.3, 9, .7)
W.zone('all', 0); W.orchard(kinds=('palm',), n=2, zr=(-15, -10.8)); forest_dry(W, .34, ('palm', 'round')); W.mountains('dunes')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
