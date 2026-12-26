"""Kitchen, market and "giant model" set pieces for bephoahoc.   from kitchen import *   (brings worldlib + deco along).
Every function: (W, x, …, z) in zone-local metres; `zw` = the back wall plane (z_front - depth + .04)."""
from deco import *
COP = lambda P, n: mix('#a8503a', mix('#e8904c', '#ffe0ac', ss(n[:, 1] * .6 + n[:, 2] * .4, .35, 1.05)), ss(n[:, 1] + n[:, 2] * .6, -.7, .4))
STEEL = lambda P, n: mix('#7c92ac', '#eef6fc', ss(n[:, 1] * .6 + n[:, 0] * -.4 + n[:, 2] * .2, -.6, .8))
def W_init(W, lim=.42): track(W); small(W, lim)      # call once after World(...): light little things, COST list with LIST=1
def pan(W, x, y, zw, r=.12, col=COP, L=.2):          # frying pan hanging flat on the wall, handle up
    W.add([cyl((x, y, zw + .01), (x, y, zw + .055), r, r * 1.06, n=16)], col, res=.8); W.add([cyl((x, y, zw + .052), (x, y, zw + .058), r * .86, n=16)], '#5c4450' if col is COP else '#a8bccc', res=.8); W.add([cap((x, y + r, zw + .03), (x, y + r + L, zw + .03), .013, .017)], '#7a5648', res=.3)
def potrail(W, x0, x1, y, zw, items='pppl'):         # copper rail with pans (p), ladles (l), pots (o), cloth (c), garlic (g), herbs (h), sieve (s)
    W.add([cap((x0, y, zw + .05), (x1, y, zw + .05), .013)], '#f0c45c', res=.3); n = len(items)
    for i, k in enumerate(items):
        x = x0 + (x1 - x0) * (i + .5) / n; j = i % 2
        if k == 'p': pan(W, x, y - .36 - .03 * j, zw, .115 + .025 * j)
        elif k == 'l': W.add([cap((x, y, zw + .05), (x, y - .30, zw + .05), .010)], '#d8a05c', res=.25); W.add(ell((x, y - .34, zw + .055), .042, .05, .03), STEEL, res=.4)
        elif k == 'o': W.add(lathe([(.09, 0), (.115, .02), (.115, .14), (0, .13)], (x, y - .34, zw + .13), n=14), COP, res=.7); W.add([cap((x, y, zw + .05), (x, y - .2, zw + .1), .008)], '#7a5648', res=.25)
        elif k == 'c': W.box((x, y - .17, zw + .055), (.2, .32, .018), '#7cc0dc'); [W.box((x, y - .08 - .11 * q, zw + .068), (.2, .03, .006), '#fffaf0', 'trim') for q in range(3)]
        elif k == 'g': garlic(W, x, y, zw + .07, 5, L=.4)
        elif k == 'h': herbs(W, x, y, zw + .07, ['#6fae62', '#8cb858'][j], 1.1, '#c8a0e0' if j else None)
        elif k == 's': W.add([cyl((x, y - .26, zw + .03), (x, y - .26, zw + .06), .1, n=16)], '#d8a868', res=.7); W.add([cyl((x, y - .26, zw + .055), (x, y - .26, zw + .064), .085, n=16)], '#f6e8c8', res=.7); W.add([cap((x, y - .16, zw + .045), (x, y, zw + .045), .009)], '#a8704a', res=.25)
def fridge(W, x, z, col='#8fd0d4', h=1.62, w=.72, d=.6):   # rounded two-door fridge
    y = W._floor(x, z); W.add(box((x, y + h / 2 + .04, z), w / 2, h / 2, d / 2, .09), col, res=.6); W.box((x, y + h * .66, z + d / 2 + .004), (w * .94, .018, .012), '#5a9cac', 'trim'); [W.add(cap((x - w * .34, y + a, z + d / 2 + .03), (x - w * .34, y + b, z + d / 2 + .03), .016), '#fff6dc', res=.3) for a, b in ((h * .42, h * .60), (h * .72, h * .86))]
    [W.box((x + .1 + .09 * k, y + h * .52 + .07 * (k % 2), z + d / 2 + .008), (.07, .055, .01), c, rot=(0, 0, 8 - 9 * k)) for k, c in enumerate(('#ffd85a', '#f29eb6', '#fffaf0'))]; W.clear(x - w / 2, x + w / 2, z - d / 2, z + d / 2); W.block(x, z, w / 2, d / 2)
def hood(W, x, y, zw, w=1.0, col='#f4ead4', trim_='#e08a5c'): W.mesh([(x-w/2,y,zw+.55),(x+w/2,y,zw+.55),(x+w*.2,y+.6,zw+.28),(x-w*.2,y+.6,zw+.28),(x-w/2,y,zw),(x+w/2,y,zw),(x+w*.2,y+.6,zw),(x-w*.2,y+.6,zw)], [(0,1,2,3),(4,0,3,7),(1,5,6,2)], col, 'trim'); W.box((x, y - .02, zw + .29), (w + .06, .08, .6), trim_, 'trim')
def tilewall(W, x, y, zw, w, h, c0='#ffffff', c1='#bfe4ea', s=.14):   # splash-back of two-tone tiles behind the counter
    V_, F_, n, m = [], [], max(1, round(w / s)), max(1, round(h / s))
    for i in range(n):
        for j in range(m): a, b, u, v = x - w / 2 + w * i / n, y - h / 2 + h * j / m, w / n * .94, h / m * .94; o = len(V_); V_ += [(a, b, zw + .012), (a + u, b, zw + .012), (a + u, b + v, zw + .012), (a, b + v, zw + .012)]; F_.append((o, o + 1, o + 2, o + 3))
    X0 = W.x0 + x - w / 2; W.box((x, y, zw + .002), (w, h, .012), '#e4dcc8', 'trim'); W.mesh(V_, F_, lambda P, k: np.where((((np.floor((P[:, 0] - X0) / (w / n) + .02) + np.floor((P[:, 1] - y + h / 2) / (h / m) + .02)) % 2) < .5)[:, None], hexrgb(c0), hexrgb(c1)), 'trim', flip_to=(0, 0, 1), bake=False)
def jars(W, x, y, z, cols=('#f2b84c', '#e87a5c', '#8cc26c', '#fff4dc', '#b08ad0'), r=.045, h=.12, gap=.115, lid='#c89464'):   # a row of spice jars
    for k, c in enumerate(cols): X = x + (k - (len(cols) - 1) / 2) * gap; W.add([cyl((X, y, z), (X, y + h, z), r)], c, res=.36); W.add([cyl((X, y + h, z), (X, y + h * 1.22, z), r * .86)], lid, res=.3)
def bowl(W, x, y, z, r=.13, col='#5fa4c8', fill=None, inside='#fffaf0'):
    W.add(lathe([(r*.42,0),(r*.55,.01),(r*.92,r*.42),(r,r*.62),(r*.93,r*.62),(r*.8,r*.4),(0,r*.16)], (x, y, z), n=16), lambda P, n: np.where((np.hypot(P[:,0]-x, P[:,2]-z) < r*.94)[:,None] & (n[:,1:2] > .1), hexrgb(inside), hexrgb(col)), res=.7)
    if fill: W.add(ell((x, y + r * .44, z), r * .84, r * .16, r * .84), fill, res=.45)
def board(W, x, y, z, w=.42, d=.26, yaw=0, col='#e2b480'): W.add([box((0, .012, 0), w / 2, .012, d / 2, .01), box((w / 2 + .05, .012, 0), .055, .011, .03, .01)], col, at=(x, y, z), yaw=yaw, res=.4)
def vegbasket(W, x, z, kind='mix', r=.2, h=.2, y=None):   # market basket heaped with produce. kind: mix tomato lemon apple onion potato cabbage egg carrot chili grape lime
    C = dict(tomato=['#ee5a44'], lemon=['#ffd84a'], apple=['#e8483c', '#f07a4c'], onion=['#d89a5c', '#e8b46c'], shallot=['#b05a7c', '#c8708c'], potato=['#d8b07c'], cabbage=['#8a5aa8', '#a878c0'], egg=['#fff2e0', '#f0d0a8'], lime=['#8cc84c'], grape=['#7c5aa8'], chili=['#e8402c'], mix=['#ee5a44', '#ffd84a', '#8cc84c', '#f08a3c'])[kind]
    wbasket(W, x, z, r, h, fill=C, y=y, fr={'grape': .03, 'cabbage': .085, 'egg': .042}.get(kind, .055), n=8 if kind == 'cabbage' else 12)
def stall(W, x, z, w=1.9, d=.8, h=.62, c0='#f27a6a', c1='#fffaf0', post='#fffaf0', top='#e2b480', id=None):   # market stall: counter with a striped cloth roof (front edge at z)
    zc = z - d / 2; W.table(x, zc, w, d, h, col=top, leg='#8e6656', **({'id': id} if id else {})); W.box((x, h * .52, z - .03), (w, h * .74, .03), c1, 'trim'); [W.box((x - w / 2 + w * (k + .5) / 7, h * .52, z - .012), (w / 14, h * .74, .012), c0, 'trim') for k in range(7)]
    for s in (-1, 1): W.cyl((x + s * (w / 2 + .02), 0, z - .06), .035, 1.95, post, prof='trim', res=.3); W.cyl((x + s * (w / 2 + .02), 0, z - d + .04), .035, 2.25, post, prof='trim', res=.3); W.block(x + s * (w / 2 + .02), zc, .06, d / 2)
    W.awning(x, 2.28, z - d, w + .3, d + .35, c0, c1, drop=.38)
def brickoven(W, x, z, w=1.5, col='#e8b49c', fire=True):   # round-topped wood oven, mouth to the camera (z = front)
    d = 1.1; W.box((x, .36, z - d / 2), (w, .72, d), '#f2e4d0', 'stone', 'brick'); W.box((x, .74, z - d / 2 + .04), (w + .12, .07, d + .12), '#c8d4dc', 'stone'); W.add(ell((x, .76, z - d / 2 - .02), w * .46, .58, d * .5), lambda P, n: mix('#d8987c', '#ffe6d0', ss(n[:, 1] + nz3(P, 6) * .3, -.5, .8)), 'stone', res=.8)
    W.add(tube([(x + math.cos(a) * .29, .80 + math.sin(a) * .33, z - .09) for a in np.linspace(0, math.pi, 11)], .055), '#c86a50', res=.35); W.mesh([(x - .25, .79, z - .07), (x + .25, .79, z - .07)] + [(x + math.cos(a) * .25, .82 + math.sin(a) * .28, z - .07) for a in np.linspace(0, math.pi, 9)], [tuple(range(11))], '#4a3040', 'trim', flip_to=(0, 0, 1), bake=False)
    if fire: [W.add(ell((x + dx, .85 + dy, z - .055), .06, .10 - .02 * abs(dx) * 10, .012), c, 'glow', res=.4) for dx, dy, c in ((-.09, 0, '#ffb04a'), (0, .03, '#ffd86a'), (.09, 0, '#ff9a48'))]; [W.add(ell((x + dx, .83, z - .06), .05, .07, .012), '#ffb858', res=.4) for dx in (-.09, 0, .09)]
    W.cyl((x + .12, 1.2, z - d * .7), .11, 1.1, '#e0a890', prof='stone', res=.5); W.cyl((x + .12, 2.28, z - d * .7), .15, .08, '#c86a50', res=.45); W.block(x, z - d / 2, w / 2, d / 2); W.clear(x - w / 2, x + w / 2, z - d, z)
def washstand(W, x, z, col='#5a9cb4'):   # outdoor tap over a basin with a soap dish
    W.box((x, .34, z), (.62, .68, .42), col, 'trim'); W.box((x, .34, z + .215), (.5, .5, .02), '#d4ecf0', 'trim'); W.box((x, .70, z), (.7, .05, .48), '#fffaf0', 'trim'); W.add([cyl((x - .05, .725, z + .03), (x - .05, .735, z + .03), .17, n=18)], '#8cd0e8', res=.8); W.add(ring((x - .05, .73, z + .03), .175, .02, n=20), '#ffffff', res=.5); W.add([cap((x - .05, .72, z - .17), (x - .05, .98, z - .17), .02), cap((x - .05, .98, z - .17), (x - .05, .95, z - .02), .018)], STEEL, res=.35); W.add([box((x + .24, .745, z + .05), .055, .018, .035, .012)], '#f8a8c0', res=.4); W.block(x, z, .34, .24); W.clear(x - .35, x + .35, z - .25, z + .25)
def coop(W, x, z, w=1.7, wall='#e8836a', roof_='#7a9cb8'):   # raised hen house with a ramp (front at z)
    W.house(x, z, w=w, d=1.3, wh=1.35, rh=2.15, axis='z', wall=('clapboard', wall), roof=('shingle', roof_), oh=.2, ridge='#5a7c98'); W.add([cyl((x, 1.62, z), (x, 1.62, z + .03), .14, n=16)], '#fffaf0', res=.8); W.add([cyl((x, 1.62, z + .02), (x, 1.62, z + .04), .10, n=16)], '#5a6c84', res=.8)
    W.box((x - w * .2, .72, z + .02), (.42, .5, .04), '#fffaf0', 'trim'); W.box((x - w * .2, .70, z + .035), (.33, .42, .04), '#5c4458', 'trim'); W.box((x + w * .22, .86, z + .02), (.42, .4, .04), '#fffaf0', 'trim'); W.box((x + w * .22, .86, z + .035), (.33, .31, .04), '#8fc8dc', 'trim'); W.box((x + w * .22, .86, z + .05), (.03, .31, .03), '#fffaf0', 'trim')
    W.mesh([(x - w * .2 - .17, .44, z + .05), (x - w * .2 + .17, .44, z + .05), (x - w * .2 + .17, .03, z + .85), (x - w * .2 - .17, .03, z + .85)], [(0, 1, 2, 3)], '#d8a468', 'wood', flip_to=(0, 1, 0)); [W.box((x - w * .2, .40 - .09 * k, z + .15 + .175 * k), (.34, .025, .03), '#a8704a', rot=(27, 0, 0)) for k in range(4)]; W.block(x - w * .2, z + .45, .18, .4)
def straw(W, x, z, r=.3, h=.09, y=None): y = W._floor(x, z) if y is None else y; W.add([ell((x, y + h * .4, z), r, h, r * .8)], lambda P, n: mix('#d8a848', '#ffe89a', ss(nz3(P * np.array([1, .3, 1]), 40, 3) + n[:, 1] * .4, -.5, .9)), res=.45)
def nest(W, x, y, z, r=.17, eggs=3): W.add([ring((x, y + .05, z), r, .055, n=16)], lambda P, n: mix('#c8963c', '#ffe08a', ss(nz3(P * np.array([1, .3, 1]), 46, 3) + n[:, 1] * .4, -.5, .9)), res=.5); W.add([cyl((x, y, z), (x, y + .03, z), r)], '#d8a848', res=.45); [W.add(ell((x + .07 * math.cos(k * 2.2), y + .075, z + .06 * math.sin(k * 2.2)), .042, .05, .042, (20, 0, 30 * k)), ('#fff2e0', '#f0d0a8')[k % 2], res=.42) for k in range(eggs)]
def lupgate(W, x, z, r=1.35, y=1.75, col=None, handle=True):   # huge copper-rimmed magnifier standing behind the giant model: "we look inside". Put the model about 1 m in front
    c = col or COP; W.add([ring((x, y, z), r, .085, axis='z', n=40)], c, 'trim', res=.55); W.add([cyl((x, y, z - .02), (x, y, z - .005), r * .98, n=32)], lambda P, n: mix('#c4ecf6', '#ffffff', ss((P[:, 0] - W.x0 - x) * .4 + (P[:, 1] - y) * .7, -.9, 1.2)), 'trim', res=.8)
    W.add([ell((x - r * .42, y + r * .45, z + .012), r * .30, r * .055, .008, (0, 0, 42)), ell((x - r * .62, y + r * .16, z + .012), r * .10, r * .035, .008, (0, 0, 62))], '#ffffff', 'trim', res=.4)
    if handle: W.add([cap((x, y - r, z), (x, 0, z), .10, .12)], '#4a86a0', 'trim', res=.45); W.add([cyl((x, y - r - .02, z), (x, y - r - .14, z), .13)], '#f0c45c', res=.45)
    W.box((x, .06, z), (1.3, .12, .6), '#e8dccc', 'stone'); W.block(x, z, .65, .3); W.clear(x - .7, x + .7, z - .35, z + .35)
def plinth(W, x, z, r=.9, h=.16, c0='#fff4e0', c1='#e08a5c', y=0): W.add([cyl((x, y, z), (x, y + h, z), r, r * .97, n=28)], c0, 'stone', res=.9); W.add([ring((x, y + h, z), r * .97, .035, n=28)], c1, 'trim', res=.4); W.clear(x - r, x + r, z - r, z + r); W.block(x, z, r * .92); return y + h
def flagpole(W, x, z, h=2.3, cols=('#f27a6a', '#ffd85a')): W.cyl((x, 0, z), .03, h, '#fffaf0', prof='trim', res=.3); W.ball((x, h + .03, z), .05, '#f0c45c', res=.3); [W.add(extr([(0, 0), (.42, -.09), (0, -.2)], .012, (x + .03, h - .04 - .26 * k, z)), c, res=.4) for k, c in enumerate(cols)]
def mixbowl(W, x, y, z): bowl(W, x, y, z, .16, '#f2b84c', '#fff4dc'); W.add([cap((x + .05, y + .08, z), (x + .2, y + .24, z - .03), .012)], '#a8704a', res=.3)
