import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
def GR(x, z, y): t = float(ss(-z, 15, 18)); return 2.5*t+y*t*.45
W = World('/home/user/book/ch23', zones=dict(a=-12.5, b=0, c=12.5), theme='alpine', seed=23, path='stones', ground=GR, theme_over=dict(ground=['#84c452', '#a4da64', '#6cb04c'], leaf=['#2e8070', '#4ca468', '#84c868', '#c0e480'])); W_init(W)
CR, BL, TE, CO, YE, IN, TRE = '#fffaf0', '#3c80a6', '#458a88', '#f0826c', '#f2b84c', '#4a68b4', '#e0bc74'
r = random.Random(23); BAM = lambda P, n: mix(TRE, '#b88c4c', ss(np.sin(P[:, 1]*15+P[:, 0]*15), .82, .97)*.8)
# ── ruộng bậc thang: những dải cong xếp lên nhau sau cả ba khu
W.zone('all', 0); W.water(8.2, 17.6, -5.0, -3.7, y=-.10, shore=.5)
XS = np.arange(W.xmin-14, W.xmax+14.1, .9); fz = lambda j, x: -6.3-1.22*j+.62*np.sin(x*.27+j*.5)+.24*np.sin(x*.8+j*1.3)
TOP = ['#b4e064', '#9cdcec', '#d0e868', '#a4d85c', '#a8e0f0', '#f0e07c', '#98d060', '#c4e46c']
for j in range(8):
    y, y0, n = .30*(j+1), .30*j-.06, len(XS); z = fz(j, XS); zn = fz(j+1, XS)-.3 if j < 7 else np.full(n, -18.5)
    W.mesh([(x, y0, a+.05) for x, a in zip(XS, z)]+[(x, y+.035, a) for x, a in zip(XS, z)], [(i, i+1, n+i+1, n+i) for i in range(n-1)], lambda P, m: mix('#6c9c4c', '#a8cc5c', ss(P[:, 1]-y0, .05, .34)), 'foliage', bake=False, flip_to=(0, .2, 1), smooth_=True)
    W.mesh([(x, y+.035, a) for x, a in zip(XS, z)]+[(x, y+.035, a-.13) for x, a in zip(XS, z)], [(i, i+1, n+i+1, n+i) for i in range(n-1)], '#d8ec90', 'foliage', bake=False, flip_to=(0, 1, 0))
    W.mesh([(x, y, a-.12) for x, a in zip(XS, z)]+[(x, y, a) for x, a in zip(XS, zn)], [(i, i+1, n+i+1, n+i) for i in range(n-1)], (lambda P, m, c=TOP[j]: mix(c, '#ffffff', ss(nz3(P*np.array([.5, 1, 2.2]), 1.1, 3), .1, .7)*.35)), 'foliage', bake=False, flip_to=(0, 1, 0))
def lua(L_, h=.34):   # khóm lúa nhỏ trên bờ ruộng
    V, F = [], []
    for x, y, z in L_:
        for q in (-.09, -.03, .03, .09): b = len(V); V += [(x+q*.5-.014, y, z), (x+q*.5+.014, y, z), (x+q*1.7, y+h*(1-abs(q)*2.2), z+.02)]; F.append((b, b+1, b+2))
    W.mesh(V, F, lambda P, m: mix('#6cb048', '#e8ec7c', ss(nz3(P, 3), -.4, .7)), 'foliage', bake=False, flip_to=(0, .2, 1))
lua([(x+r.uniform(-.15, .15), .30*(j+1), float(fz(j, x))-.42-.36*q) for j in (0, 2, 3, 6) for q in range(2) for x in np.arange(-19, 19.1, .85)])
def nhanho(x, j, s=1.0, c='#f6e4b8', mai='#d8a860', dz=-.8):   # nhà sàn nhỏ ở xa, đứng trên bậc ruộng
    y = .30*(j+1); z = float(fz(j, x))+dz*1.0; w, d, h0, h1, h2 = 1.7*s, 1.1*s, .5*s, 1.15*s, 1.95*s
    for a in (-1, 0, 1): W.box((x+a*w*.44, y+h0/2, z+d*.42), (.08*s, h0, .08*s), '#a8744c', 'trim')
    W.box((x, y+(h0+h1)/2, z), (w, h1-h0, d), c, 'architecture', 'planks'); W.box((x, y+h0, z), (w+.14, .07*s, d+.14), '#a8744c', 'trim'); W.box((x-.3*s, y+.88*s, z+d/2+.01), (.3*s, .3*s, .02), TE, 'trim'); W.box((x+.32*s, y+.84*s, z+d/2+.01), (.28*s, .56*s, .02), BL, 'trim')
    o = .22*s; V = [(x-w/2-o, y+h1-.1*s, z+d/2+o), (x+w/2+o, y+h1-.1*s, z+d/2+o), (x+w/2+o*.4, y+h2, z), (x-w/2-o*.4, y+h2, z), (x-w/2-o, y+h1-.1*s, z-d/2-o), (x+w/2+o, y+h1-.1*s, z-d/2-o)]
    W.mesh(V, [(0, 1, 2, 3), (5, 4, 3, 2), (0, 3, 4), (1, 5, 2)], mai, 'roof', 'thatch')
for x, j, s, c, m in ((-19.2, 1, 1.1, '#fbe8c0', '#e0b068'), (-7.0, 1, 1.15, '#d8ecec', '#e0a868'), (-5.0, 4, .9, '#fbe8c0', '#d8a868'), (5.9, 1, 1.2, '#fff0cc', '#e0b068'), (8.0, 4, .95, '#d8ecec', '#d8a060'), (19.4, 1, 1.1, '#ffe8d0', '#e0b068')): nhanho(x, j, s, c, m)
def mai(x0, x1, zf, zb, wh, rh, oh=.4, col='#f0cc84', ridge='#b88850'): W._rp = 'roofo'; W._roof(x0, x1, zf, zb, wh, rh, 'x', oh, 'thatch', col, curve_=.25, ridge=ridge, trimcol='#c89458'); W._rp = 'roof'
def ngo(x, y, z, n=6, c='#ffcf4c'): W.add([ell((x+(k % 3-1)*.055, y-.10-.055*(k//3), z+.02*(k % 2)), .032, .085, .032, (0, 0, (k % 3-1)*14)) for k in range(n)], lambda P, m: mix('#f0a42c', c, ss(np.sin(P[:, 1]*160)*.5+m[:, 2], -.2, .8)), res=.3); W.add([ell((x, y, z), .06, .05, .04)], '#f0e4b4', res=.3)
def cham(x, y, z, w, h, c0='#4a68b4', c1='#fff6e0', c2='#f0826c'):   # tấm vải chàm có đường thêu
    W.box((x, y-h/2, z), (w, h, .014), c0, 'trim')
    for v, c, t in ((.16, c2, .030), (.24, c1, .016), (.80, c1, .016), (.88, YE, .034)): W.box((x, y-h*v, z+.010), (w, t, .008), c, 'trim')
    m = max(3, int(w/.12)); W.mesh([p for k in range(m) for q in [x-w/2+(k+.5)*w/m] for p in ((q-.035, y-h*.52, z+.012), (q, y-h*.52-.045, z+.012), (q+.035, y-h*.52, z+.012), (q, y-h*.52+.045, z+.012))], [(4*k, 4*k+1, 4*k+2, 4*k+3) for k in range(m)], c1, 'trim', flip_to=(0, 0, 1))
def gui(x, z, y=None, s=1.0, fill=None):   # chiếc gùi đan
    y = W._floor(x, z) if y is None else y; W.add(lathe([(0, 0), (.10*s, 0), (.12*s, .06*s), (.17*s, .40*s), (.185*s, .42*s), (.165*s, .42*s), (.13*s, .2*s), (0, .16*s)], (x, y, z)), lambda P, m: mix('#e8bc78', '#b07c44', ss(np.sin(P[:, 1]*110)*np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-W.x0-x)*13), 0, .5)*.6), res=.5)
    if fill: W.add([ell((x+.08*s*math.cos(a), y+.42*s, z+.08*s*math.sin(a)), .07*s, .05*s, .07*s) for a in (0, 1.3, 2.6, 3.9, 5.2)], fill, 'foliage', res=.3)
# ── a · bếp dưới nhà sàn của bà Nếp
W.zone('a'); X0, X1, XM, ZF, ZB = -2.85, 1.75, -.55, -.42, -3.17+.04
W.room(XM, ZF, w=4.6, d=2.75, h=1.80, wall=('clapboard', '#fff0c4'), floor=('floortile', '#f8ead0'), rtype='none', back_window=[(-.35, 1.12, .95, .72)], side=.5, posts='#c08c54', beam='#a87448')
W.box((XM, 1.90, -1.80), (5.0, .12, 3.15), '#c08c54', 'roofo'); W.box((XM, 2.36, -2.0), (4.5, .86, 2.2), '#ffe6b4', 'roofo', 'planks')
for x in np.arange(X0-.1, X1+.2, .27): W.box((x, 2.10, -.30), (.05, .32, .05), '#e8c484', 'trim')
W.box((XM, 2.27, -.30), (5.0, .055, .07), '#a87448', 'trim'); mai(X0-.05, X1+.05, ZF-.1, ZB, 2.68, 3.92, .46)
for x in (X0+.35, X1-.35): cham(x, 2.24, -.255, .52, .36)
W.sign('Bếp nhà sàn bà Nếp', (XM, 2.12, -.235), 1.95, .30, bg='#3f8a94', edge='#2c6474')
for q in (-.18, .18): W.add([cap((-4.75, 0, -1.25+q), (-2.95, 1.95, -1.25+q), .045)], '#b88450', 'wood', res=.35)   # cầu thang lên sàn
for k in range(8): t = (k+.6)/8.2; W.box((-4.75+1.8*t, 1.95*t, -1.25), (.20, .035, .44), '#e8bc7c', 'trim')
W.block(-4.05, -1.25, .75, .25); W.clear(-4.9, -3.0, -1.6, -.9)
YC = counter(W, -2.0, -2.84, w=1.4, h=.66, col='#4f98ac', top='#fff6e4', doors=3, d=.5, sink=False); jars(W, -2.55, YC, -2.95, cols=('#b08ad0', '#f2b84c', '#f0826c', '#8cc26c', '#5a8ce0')); bowl(W, -1.62, YC, -2.80, .13, CO, '#fff4dc'); board(W, -2.1, YC, -2.72, .4, .22, 8)
W.wallshelf(-2.05, 1.22, ZB, 1.05, 'jars'); W.curtain(-.9, 1.12, ZB, .95, .72, '#5a7cc4')
# bếp đất và chõ gỗ
W.box((.62, .20, -2.72), (1.35, .40, .62), '#f0cfa8', 'stone'); W.box((.62, .41, -2.72), (1.42, .05, .68), '#e8a884', 'trim'); W.box((.32, .19, -2.40), (.36, .24, .03), '#6a4a4c', 'trim'); W.add([ell((.32+q*.07, .13, -2.37), .045, .08, .03) for q in (-1, 0, 1)], lambda P, m: mix('#ff8c3c', '#ffe070', ss(P[:, 1], .08, .18)), 'glow', res=.35)
W.add(lathe([(0, .43), (.17, .43), (.20, .52), (.18, .62), (0, .62)], (.32, 0, -2.70)), '#5c7c94', res=.6); W.add(lathe([(0, .62), (.155, .62), (.185, 1.02), (.195, 1.04), (0, 1.04)], (.32, 0, -2.70)), wood('#e8b878', '#b8804c', 40, 1), res=.6); W.add([ring((.32, y, -2.70), q, .010, n=16) for y, q in ((.70, .166), (.95, .184))], '#a8703c', res=.35); W.add([cyl((.32, 1.04, -2.70), (.32, 1.09, -2.70), .20, .12), ball((.32, 1.12, -2.70), .035)], '#f0cc88', res=.5)
W.mark('cho', .32, 1.12, -2.70); W.add(lathe([(0, .43), (.13, .43), (.16, .52), (.12, .60), (0, .60)], (.95, 0, -2.70)), '#e08a5c', res=.5); W.ball((.95, .62, -2.70), .035, YE, res=.3); logs(W, 1.38, -2.78, .42, 4, .05, .34)
for x, k in ((.02, 6), (.95, 6), (1.35, 6)): ngo(x, 1.72, ZB+.10, k)
garlic(W, .62, 1.70, ZB+.09, 4, L=.4); cone_hat(W, 1.40, 1.20, ZB+.02, .20); cham(-.0+.48, 1.44, ZB+.02, .34, .46, '#5a78c4')
W.add([cap((-2.8, 1.70, -1.6), (1.7, 1.70, -1.6), .022)], '#b8844c', 'trim', res=.35); [herbs(W, x, 1.68, -1.6, c) for x, c in ((-2.45, '#6fae62'), (-1.95, '#9a7ac8'), (1.05, '#6fae62'), (1.4, '#d8a44c'))]; lampL(W, -1.35, 1.40, -1.5, CO, .34); lampL(W, .55, 1.40, -1.5, CO, .34)
W.table(XM, -1.18, 2.35, .78, .52, col='#f4d4a0', leg='#4f8cb0', id='ban'); rug2(W, XM, -.70, 2.9, .34, '#5a7cc4', '#fff2dc', '#f0826c'); stool(W, 1.25, -1.55, CO, .32); stool(W, -2.35, -1.75, '#5a86ba', .32); gui(-2.45, -.95, s=1.05, fill='#8cc45c'); jar(W, 1.38, .05, -1.95+.0, .17, .36, '#3f86a4')
# phải: kính mờ, giàn phơi vải chàm, vườn rau, chuối
W.mark('gia', 3.02, .02, -.62)
for x in (3.95, 6.05): W.add([cyl((x, 0, -1.75), (x, 1.62, -1.75), .04)], BAM, 'trim', res=.4); W.block(x, -1.75, .08)
W.add([cap((3.8, 1.55, -1.75), (6.2, 1.55, -1.75), .028)], TRE, 'trim', res=.35)
for x, w, h, c in ((4.35, .5, 1.05, '#4a68b4'), (4.95, .52, 1.2, '#5a94c8'), (5.6, .56, 1.05, '#8a78c8')): cham(x, 1.54, -1.72, w, h, c)
bed(W, 4.5, 5.9, -.95, 'cai'); pt(W, 2.2+.0, -2.6, .2, .3, '#3f86a4', fl='#ffd85a') if False else None
W.tree(2.75, -4.4, 1.0, 'banana'); W.tree(6.7, -3.4, .95, 'banana'); bam(W, -6.6, -3.0, 1.0); W.tree(-4.3, -4.5, 1.1); logs(W, -3.45, -2.4, .7, 4, .06, .4) if False else None
hen(W, -5.35, -.95, 20, '#fff6ea', 1.1); W.fence(-6.9, -1.7, -5.1, -1.7, 'bamboo'); pt(W, -3.05, -.32, .19, .30, '#3f86a4', fl='#ffd85a'); W.box((-5.9, .22, -1.35), (.62, .44, .42), '#e8b878', 'planks') if False else None
# ── b · vườn cây cho màu và chòi tranh
W.zone('b'); HX = 1.45
W.room(HX, -1.05, w=2.7, d=1.75, h=1.98, wall=('clapboard', '#e4f4dc'), floor=('deck', '#ffe8c0'), rtype='none', back_window=[(.05, 1.25, .8, .62)], side=.45, posts='#c8a058', beam='#b08048'); mai(HX-1.4, HX+1.4, -1.05, -2.8, 2.05, 3.05, .42); ZH = -2.80+.04
W.sign('Vườn màu', (HX, 2.12, -.60), 1.25, .30, bg='#3f8a94', edge='#2c6474')
W.wallshelf(.78, 1.18, ZH, .8, 'jars'); W.shelf(2.42, -2.58, .7, .82, .3, 2, fill='boxes', col='#e8bc7c'); cone_hat(W, .52, 1.68, ZH+.02, .16); garlic(W, 2.05, 1.86, ZH+.08, 4, L=.35); herbs(W, 1.05, 1.86, ZH+.12, '#9a7ac8'); herbs(W, 1.85, 1.90, -1.3, '#6fae62'); lampL(W, 1.45, 1.52, -1.9, CO, .3); cham(.52, 1.34, ZH+.02, .32, .42)
W.table(HX, -.78, 1.75, .66, .54, col='#f4d4a0', leg='#4f8cb0', id='banthu'); gui(2.95, -.95, s=1.15, fill='#84c460'); washstand(W, 3.75, -1.05, '#4f98ac')
def gacq(x, y, z, s=1.0): W.add([ell((x, y, z), .088*s, .112*s, .088*s)], lambda P, m: mix('#f07a28', '#ffb44c', ss(np.sin((P[:, 1]-y)*95/s)*np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-W.x0-x)*11), .0, .7)), res=.5); W.add([cap((x, y+.10*s, z), (x+.01, y+.17*s, z), .010)], '#5f9c48', res=.25)
GAN = [(-3.75, -1.7), (-2.75, -1.7), (-3.75, -1.25), (-2.75, -1.25)]   # giàn gấc
for x, z in GAN: W.add([cyl((x, 0, z), (x, 1.55, z), .036)], BAM, 'trim', res=.4); W.block(x, z, .06)
for z in (-1.7, -1.25): W.add([cap((-3.95, 1.55, z), (-2.55, 1.55, z), .026)], TRE, 'trim', res=.3)
leafy(W, [(x, 1.62+.05*math.sin(x*7), z) for x in np.arange(-3.9, -2.5, .24) for z in (-1.72, -1.46, -1.22)]+[(-3.78, y, -1.68) for y in (.5, .85, 1.2)]+[(-2.73, y, -1.68) for y in (.7, 1.15)], .15, c=('#3a8c54', '#a4d868'))
for x, y, z, s in ((-3.55, 1.24, -1.28, 1.0), (-2.95, 1.16, -1.30, 1.05), (-3.25, 1.30, -1.62, .9), (-3.62, 1.10, -1.60, .8)): gacq(x, y, z, s)
W.fence(-2.40, -1.98, -1.25, -1.98, 'bamboo')   # hoa đậu biếc leo rào tre
P1 = [(x, .28+.60*q+.06*math.sin(x*9+q*5), -1.93) for q in (0, .5, 1) for x in np.arange(-2.35, -1.25, .2)]; leafy(W, P1, .115, c=('#3f9454', '#a0d868'))
W.mesh([p for x, y, z, a in [(-2.32+.115*k, .34+.62*((k*37) % 10)/10, -1.80+.02*(k % 3), k) for k in range(10)] for p in ((x-.052, y+.035, z), (x, y-.045, z+.01), (x+.052, y+.035, z), (x, y+.060, z+.01))], [(4*k, 4*k+1, 4*k+2, 4*k+3) for k in range(10)], '#3c62e4', 'prop', bake=False, flip_to=(0, 0, 1)); dots(W, [(-2.32+.115*k, .345+.62*((k*37) % 10)/10, -1.785+.02*(k % 3)) for k in range(10)], .014, '#fff6b0')
def luong(x0, x1, z): W.box(((x0+x1)/2, .08, z), (x1-x0, .16, .46), '#d8a468', 'wood'); W.box(((x0+x1)/2, .165, z), (x1-x0-.08, .02, .38), '#8e6656', 'stone'); W.block((x0+x1)/2, z, (x1-x0)/2, .23); W.clear(x0-.08, x1+.08, z-.3, z+.3)
def la(L_, w, c0, c1, y0, y1, two=None):   # lá cong: [(x, y, z, hướng x, dài, cao)]
    V, F = [], []
    for x, y, z, dx, L, h in L_:
        b = len(V); V += [(x-w*.3, y, z), (x+w*.3, y, z), (x+dx*L*.45-w*.55, y+h*.62, z+.02), (x+dx*L*.45+w*.55, y+h*.62, z+.02), (x+dx*L, y+h, z+.05)]; F += [(b, b+1, b+3, b+2), (b+2, b+3, b+4)]
    W.mesh(V, F, lambda P, m: mix(c0, c1, ss(P[:, 1], y0, y1)), 'foliage', bake=False, smooth_=True, flip_to=(0, .3, 1))
luong(-2.35, -1.25, -1.28)   # luống lá cẩm: lá to, sống lá tím
CAM = [(x+r.uniform(-.03, .03), .17, -1.28+zz, s*r.uniform(.7, 1.2), .19, h+r.uniform(-.03, .03)) for x in np.arange(-2.24, -1.3, .155) for zz, h in ((-.12, .36), (.0, .27), (.10, .17)) for s in (-1, 1)]
la(CAM, .17, '#7a3f98', '#7cc468', .16, .50); la([(x, y+.03, z+.025, d, L*.9, h*.95) for x, y, z, d, L, h in CAM], .028, '#c05cc8', '#e0a0e8', .16, .50)
luong(-.98, -.02, -1.95)   # luống nghệ: lá cao, củ vàng lộ trên đất
la([(x, .17, -1.95+zz, d, .24, h) for x in np.arange(-.88, -.05, .2) for zz, d, h in ((-.06, -.9, .72), (.0, .2, .92), (.05, .95, .70), (.08, -.4, .55))], .15, '#3f9450', '#c0e46c', .2, 1.05)
luong(-.98, -.02, -1.22)   # bụi lá dứa: lá dài như thanh kiếm
la([(x, .17, -1.22+zz, d, .30, h) for x in np.arange(-.88, -.05, .19) for zz, d, h in ((-.08, -1.0, .30), (-.04, -.45, .44), (.0, .1, .50), (.04, .6, .40), (.09, 1.1, .26))], .055, '#2f8c4c', '#a4e05c', .17, .62)
for t, x, y, z in (('Gấc', -2.70, .50, -1.05), ('Đậu biếc', -1.10-.0, .98, -2.10), ('Lá cẩm', -1.80, .10, -.98), ('Nghệ', -.24, 1.24, -2.25), ('Lá dứa', -.34, .10, -.92)): W.sign(t, (x, y, z), .58 if len(t) > 5 else .44, .19, post=t in ('Gấc', 'Đậu biếc', 'Nghệ'), bg='#4a94a8', edge='#2c6c80')
W.clear(-3.0, .25, -1.0, .0); W.mark('gio', -1.20, .0, -.46); W.fence(4.4, -1.7, 6.7, -1.7, 'bamboo'); W.fence(-6.9, -1.75, -4.4, -1.75, 'bamboo'); bam(W, 4.4, -3.4, 1.0, 4); W.tree(-5.0, -3.9, 1.05, 'banana'); W.tree(-6.6, -4.4, 1.05); W.tree(3.0+.4, -4.9, 1.05); gui(4.35, -1.0, s=.9) if False else None; W.rock(5.8, -1.0, .24)
def sao(z): pass
# ── c · sân hai bể khổng lồ bên cọn nước
W.zone('c')
W.paving(-3.7, 3.7, -2.95, -.1, 'floortile', '#f6e8d0')

def be_(x, z, r_, h, c1): W.cyl((x, 0, z), r_, h, '#fff4e0', prof='stone', res=.55); W.add([ring((x, h, z), r_*.97, .035, n=22)], c1, 'trim', res=.28); W.clear(x-r_, x+r_, z-r_, z+r_); W.block(x, z, r_); return h+.0
YP = be_(-.78, -1.35, .80, .20, '#4a94b0'); be_(.98, -1.35, .80, .20, '#e8a040'); W.mark('benuoc', -.78, YP, -1.30); W.mark('bedau', .98, YP, -1.30); YM = be_(-2.32, -1.15, .46, .20, '#e08a5c'); W.mark('coito', -2.32, YM, -1.15)
W.sign('Bể nước', (-.78, 1.47, -2.12), .95, .25, post=True, bg='#4a94b8', edge='#2c6c90'); W.sign('Bể dầu', (.98, 1.47, -2.12), .95, .25, post=True, bg='#e09a3c', edge='#a8682c')
W.box((.10, .08, -.16), (2.6, .16, .30), '#f0c888', 'wood'); W.box((.10, .165, -.16), (2.66, .03, .34), '#4a94b0', 'trim'); W.mark('ke', .10, .175, -.16); W.block(.10, -.16, 1.25, .16)
def con(x, y, z, R=1.25, w=.34):   # cọn nước: bánh xe tre có ống múc
    W.add(ring((x, y, z+w/2), R, .034, axis='z', n=20)+ring((x, y, z-w/2), R, .03, axis='z', n=16)+ring((x, y, z+w/2), R*.52, .022, axis='z', n=12), '#c89a54', 'wood', res=.3, bake=False); W.add([cap((x, y, z-w), (x, y, z+w), .07)], '#8a6048', res=.4)
    for k in range(14): a = k*2*math.pi/14; W.add([cap((x, y, z+w/2), (x+math.cos(a)*R, y+math.sin(a)*R, z+w/2), .02)], TRE, 'wood', res=.18, bake=False); W.box((x+math.cos(a)*(R+.06), y+math.sin(a)*(R+.06), z), (.20, .03, w*1.1), ('#e8c070', '#5a9cb4')[k % 2], 'trim', rot=(0, 0, math.degrees(a)+20))
    for q in (-1, 1): W.add([cap((x+q*.55, -.1, z+.32), (x, y, z+.30), .05)], '#a8744c', 'wood', res=.35)
con(.10, 1.42, -4.25, 1.3); W.block(.10, -4.25, 1.3, .4)
W.add([cap((-1.05, 2.0, -3.75), (-3.5, 1.72, -3.45), .055)], '#d8b464', 'trim', res=.45); [W.add([cap((x-.12, 0, -3.5), (x, y, -3.52), .032), cap((x+.12, 0, -3.5), (x, y, -3.52), .032)], '#b8844c', 'trim', res=.35) for x, y in ((-1.55, 1.92), (-3.1, 1.73))]
def choi(x, z, w=1.7, d=1.3):   # chòi nghỉ mái tranh
    for a in (-1, 1): [W.box((x+a*w/2, .85, z+b*d/2), (.09, 1.7, .09), '#c08c54', 'trim') for b in (-1, 1)]; W.block(x+a*w/2, z+d/2, .08)
    W.box((x, .20, z), (w+.1, .10, d+.1), '#e8c080', 'wood', 'deck'); mai(x-w/2, x+w/2, z+d/2, z-d/2, 1.72, 2.55, .32); W.box((x, .62, z-d/2), (w, .06, .05), '#c08c54', 'trim')
choi(3.75, -2.55); W.add([cyl((3.75, .25, -2.5), (3.75, .50, -2.5), .30)], '#f0cc88', res=.5); W.teaset(3.75, .50, -2.5, '#5a9cc4'); [cushion(W, 3.75+q*.55, .25, -2.4, c, .17) for q, c in ((-1, CO), (1, '#5a86ba'))]
W.sign('Màu thích ai?', (3.75, 1.38, -1.78), 1.25, .27, bg='#3f8a94', edge='#2c6474')
for x, w, h, c in ((-5.05, .5, .95, '#4a68b4'), (-5.62, .5, 1.05, '#8a78c8'), (-6.2, .5, .95, '#5a94c8')): cham(x, 1.42, -2.12, w, h, c)
for x in (-6.6, -4.65): W.add([cyl((x, 0, -2.15), (x, 1.5, -2.15), .038)], BAM, 'trim', res=.4)
W.add([cap((-6.75, 1.43, -2.15), (-4.5, 1.43, -2.15), .026)], TRE, 'trim', res=.3); W.block(-5.6, -2.15, 1.0, .1)
gui(-4.45, -1.0, s=1.25, fill='#a07ad0'); gui(5.3, -1.0, s=1.15, fill='#f0943c'); W.bench(5.0+1.0, -1.45, 1.2, '#4a90b0'); pt(W, 4.6, -.6, .2, .32, '#3f86a4', fl='#ffd85a'); pt(W, -3.95+.0, -.35, .2, .32, '#3f86a4', fl='#f29eb6') if False else None
bam(W, -6.7, -3.4, 1.05, 4); bam(W, 6.4, -3.2, 1.05, 4); W.tree(1.6, -5.6, .95, 'banana'); W.rock(-4.3, -3.4, .3); reeds(W, 1.9, -3.4); reeds(W, -1.4, -5.2) if False else None
W.zone('all', 0); [W.tree(x, float(fz(j, x))-1.0, s, k, y=.30*(j+1)) for x, j, s, k in ((-22.5, 2, 1.0, 'round'), (-16.4, 3, .95, 'round'), (-9.0, 4, .9, 'round'), (-2.6, 2, .85, 'round'), (2.4, 4, .9, 'round'), (11.0, 2, .9, 'round'), (15.2, 3, 1.0, 'round'), (22.4, 2, 1.0, 'round'))]
forest_dry(W, .48, ('round',)); W.mountains('alps')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
