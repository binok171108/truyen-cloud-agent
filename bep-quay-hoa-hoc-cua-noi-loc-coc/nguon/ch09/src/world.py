import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch09', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=9, path='dirt', theme_over=dict(leaf=['#3f8a5c', '#66ac5c', '#96c85c', '#cde684'], ground=['#8cc050', '#a8d862', '#76b048'])); W_init(W)
CR, BL, TE, CO, YE, RED = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#e0483c'
AP = lambda P, n: mix('#c82c3c', '#ff7a5c', ss(n[:, 1]*.7+n[:, 0]*-.3+n[:, 2]*.2, -.3, .95))
def qua(pts, r=.075): [W.add([ell(p, r, r*.94, r) for p in pts], AP, res=.21, bake=False)]
def cay(x, z, s=1.0, n=11, seed=1, band=True):   # cây táo: gốc quét vôi trắng, quả đỏ quanh tán
    W.tree(x, z, s); y0 = W.h(W.x0+x, z); r = random.Random(seed)
    if band: W.add([cyl((x, y0, z), (x+.01*s, y0+.62*s, z), .205*s, .165*s, n=14)], CR, 'trim', res=.5)
    P_ = []
    for k in range(n): a = math.pi*(k+.5)/n+r.uniform(-.1, .1); e = r.uniform(-.55, .62); P_.append((x+.08*s-math.cos(a)*1.10*s*math.cos(e), y0+2.08*s+math.sin(e)*.92*s, z+math.sin(a)*1.10*s*math.cos(e)))
    qua(P_, .085*s)
def gio(x, z, r=.22, h=.24, y=None): y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.74, 0), (r, h*.9), (r*1.06, h), (r*.9, h), (0, h*.8)], (x, y, z), n=14), lambda P, n: mix('#c08850', '#e8c084', ss(np.sin(P[:, 1]*120), -.3, .6)), res=.5); qua([(x+math.cos(a)*r*.58, y+h+.01, z+math.sin(a)*r*.58) for a in np.arange(6)*1.047]+[(x, y+h+.06, z)], r*.34); W.block(x, z, r*.8); W.clear(x-r, x+r, z-r, z+r)
def thung(x, z, s=.46, y=None, yaw=0, col='#d8ac74'):   # thùng gỗ đầy táo
    y = W._floor(x, z) if y is None else y; W.box((x, y+s*.44, z), (s*.94, s*.86, s*.94), mx(col, '#6a4c44', .30), 'wood', rot=(0, yaw, 0)); [W.box((x, y+s*q, z), (s*1.02, s*.22, s*1.02), col, 'wood', rot=(0, yaw, 0)) for q in (.14, .44, .74)]; y < .3 and (W.block(x, z, s*.5), W.clear(x-s/2, x+s/2, z-s/2, z+s/2)); qua([(x+dx*s, y+.90*s+.03, z+dz*s) for dx, dz in ((-.28, .2), (0, .24), (.28, .18), (-.15, -.12), (.17, -.12))], .15*s)
def thungphi(x, z, r=.26, h=.62, col='#b88a5e'):
    y = W._floor(x, z); W.add(lathe(curve([(r*.82, 0), (r, h*.5), (r*.82, h)], 3), (x, y, z), n=16), col, 'wood', res=.6); W.add([cyl((x, y+h*.985, z), (x, y+h, z), r*.80, n=16)], '#e8c890', res=.6); [W.add([cyl((x, y+h*q, z), (x, y+h*(q+.07), z), r*.955, n=16)], '#5c7c98', 'trim', res=.6) for q in (.20, .72)]; W.block(x, z, r); W.clear(x-r, x+r, z-r, z+r)
def thang(x0, z0, x1, y1, z1, w=.34):   # thang gỗ dựa cây
    a, b = np.array([x0, 0, z0]), np.array([x1, y1, z1]); W.add([cap(tuple(a+[s*w/2, 0, 0]), tuple(b+[s*w/2*.8, 0, 0]), .030, .026) for s in (-1, 1)]+[cap(tuple(a+(b-a)*t+[-w/2, 0, 0]), tuple(a+(b-a)*t+[w/2, 0, 0]), .020) for t in np.linspace(.12, .92, 6)], '#e2b06c', 'wood', res=.3)
def toong(x, z, c, c2='#fffaf0'):   # thùng ong
    W.box((x, .30, z), (.46, .04, .40), '#8e6656', 'wood'); [W.box((x, .42+.2*k, z), (.42-.02*k, .19, .36), (c, c2)[k % 2], 'trim') for k in range(2)]; W.box((x, .74, z), (.50, .06, .44), '#5a7c98', 'trim'); W.box((x, .37, z+.185), (.2, .03, .02), '#5c4650', 'trim'); [W.cyl((x+a*.17, 0, z+b*.14), .022, .3, '#8e6656', res=.3) for a in (-1, 1) for b in (-1, 1)]; W.block(x, z, .28)
# ── a · vườn táo, bàn dưới tán cây
W.zone('a')
cay(3.55, -2.15, 1.30, 13, 3); cay(-3.75, -2.75, 1.25, 12, 4); cay(-6.3, -2.2, 1.1, 10, 5); cay(6.3, -2.6, 1.15, 10, 6)
for i, (x, z) in enumerate(((-1.9, -6.4), (.6, -6.9), (4.9, -6.2), (-5.2, -6.2), (-3.4, -9.4), (2.9, -9.6))): cay(x, z, 1.02, 8, 10+i)
CA = [(3.50, 1.02, -2.05), (2.90, 1.28, -1.50), (2.30, 1.40, -1.22), (1.84, 1.44, -1.12), (1.50, 1.40, -1.08)]   # cành thấp trĩu quả
W.add([cap(CA[i], CA[i+1], .085-.016*i, .070-.016*i) for i in range(4)], '#8a6458', 'wood', res=.4); W.add([ell((x, y, z), a, b, c, rot) for x, y, z, a, b, c, rot in ((2.62, 1.52, -1.38, .26, .15, .18, (0, 0, -12)), (2.18, 1.60, -1.20, .28, .15, .18, (0, 0, 8)), (1.72, 1.60, -1.12, .26, .14, .17, (0, 0, -6)), (1.38, 1.50, -1.08, .19, .12, .15, (0, 0, 20)), (2.40, 1.42, -1.10, .13, .08, .10, (0, 0, -20)), (1.98, 1.50, -1.0, .12, .08, .10, (0, 0, 10)))], lambda P, n: mix('#3f8f54', '#b8e070', ss(n[:, 1]+nz3(P, 9)*.7, -.45, .9)), 'foliage', res=.42)
W.mark('canh', 1.98, 1.36, -1.10); wbasket(W, 2.05, -.82, .25, .27, fill=['#e8483c', '#f07a4c'], fr=.06, n=6); W.mark('ro', 2.05, .27, -.82)
thang(4.35, -1.3, 4.02, 2.1, -1.85); W.block(4.35, -1.3, .2)
W.table(.35, -1.22, 1.85, .68, .54, col='#f0cfa0', leg='#5a9cb0', id='ban'); W.mesh([(-.10, .548, -.875), (.80, .548, -.875), (.80, .548, -1.555), (-.10, .548, -1.555)], [(0, 1, 2, 3)], '#7ab8d4', 'trim', flip_to=(0, 1, 0)); W.mesh([(-.02, .550, -.875), (.72, .550, -.875), (.72, .550, -1.555), (-.02, .550, -1.555)], [(0, 1, 2, 3)], '#fffaf0', 'trim', flip_to=(0, 1, 0))
jug(W, 1.12, .54, -1.44, 1.05, '#7ab8c8'); vz(W, -.42, .54, -1.46, '#f29cb0', '#ffd85a', 1.0); stool(W, -.86, -1.55, CO, .36); stool(W, 1.48, -1.72, '#5a86ba', .36); rug2(W, .3, -.70, 2.7, .5, '#f0a05c', '#fff6e0', '#4a94a8', y=.02)
truck(W, .10, -3.15, '#3f86a8', '#f4dcb0', 1.28, 1); qua([(-.92+.26*k, 1.52, -3.15+.18*(k % 2)) for k in range(6)], .14); qua([(-.78+.26*k, 1.68, -3.08) for k in range(5)], .13)   # xe tải nhỏ chở táo
W.add([ell((-.26-q*.055, .97, -2.70), .12, .15, .025) for q in (-1, 1)], AP, res=.5); W.add([ell((-.20, 1.15, -2.69), .075, .028, .015, (0, 0, 24))], '#5cb04c', res=.5); W.add([cap((-.26, 1.06, -2.69), (-.25, 1.17, -2.69), .012)], '#8a5a3c', res=.4)
for x in (-1.98, 1.52): W.cyl((x, 0, -2.42), .075, 2.12, '#3f86a8', prof='trim', res=.4); W.ball((x, 2.18, -2.42), .10, RED, res=.4); W.block(x, -2.42, .1)
W.box((-.23, 2.04, -2.42), (3.75, .10, .11), '#3f86a8', 'trim'); W.sign('Vườn táo Đảo Cún', (-.12, 2.30, -2.34), 2.1, .40, bg='#e0604c', edge='#b84438')
W.mark('gia', -2.35, .012, -.62); thung(-1.72, -1.72, .5); thung(-1.22, -2.05, .46, col='#8ab8cc'); thung(-1.70, -1.75, .42, y=.50, yaw=12)
toong(-5.05, -1.25, '#4a94b4'); toong(-5.75, -1.05, '#f2b84c'); toong(-4.45, -1.65, '#7cc0a0')
W.add([box((0, .36, 0), .36, .13, .24, .03)], '#4a94a8', at=(5.05, 0, -1.15), yaw=-14, res=.5); W.add([cyl((-.52, .16, -.04), (-.52, .16, .04), .16, n=16)]+[cap((-.5, .16, s*.1), (.72, .48, s*.24), .022) for s in (-1, 1)]+[cap((.25, .3, s*.2), (.3, 0, s*.2), .022) for s in (-1, 1)], '#8a6458', at=(5.05, 0, -1.15), yaw=-14, res=.4); qua([(4.85, .53, -1.12), (5.05, .56, -1.05), (5.25, .53, -1.14), (4.95, .55, -1.28), (5.17, .55, -1.27)], .10); W.block(5.05, -1.15, .5, .3); W.clear(4.4, 5.8, -1.5, -.8)
gio(4.35, -.72, .2, .22); thungphi(-3.05, -1.55, .24, .52, '#5a9cb4'); W.pot(-3.05, -1.55, .15, .02, y=.52, plant='#64b84a', fl='#ffd85a') if False else gio(-3.05, -1.55, .2, .10, y=.52)
W.fence(-7.2, -3.9, -2.2, -3.9, 'rail'); W.fence(2.6, -3.9, 7.2, -3.9, 'rail'); pt(W, 4.75, -2.6, .22, .32, '#4a88a6', fl='#f29eb6')
W.house(-6.9, -7.2, w=3.2, d=2.8, wh=2.1, rh=3.6, axis='x', wall=('clapboard', '#fff0d0'), roof=('tiles', '#e87c66')); W.window(-7.6, 1.25, -7.2, .7, .8, shutters=BL); W.door(-6.3, -7.2, .8, 1.6, TE)
qua([(-.55, .06, -.35), (2.9, .06, -1.15), (1.55, .06, -.62), (-4.2, .06, -1.6), (3.3, .06, -.75)], .065)
# ── b · nhà ép táo: nhà khung gỗ mái đá xanh, cửa lùa đỏ mở toang
W.zone('b')
W.room(0, -.40, w=5.9, d=2.85, h=2.28, wall=('plaster', '#fdf0d8'), floor=('floortile', '#dcebf4'), roof=('shingle', '#7ea4c4'), rtype='gable', rh=3.35, back_window=[(-.10, 1.52, 1.0, .8)], side=.6, posts='#4a8ea8', beam='#4a8ea8'); ZB = -3.25+.04
for x in (-2.93, -1.95, 1.95, 2.93): W.box((x, 1.14, ZB+.02), (.10, 2.28, .05), '#5a9cb4', 'trim')   # khung gỗ xanh trên tường
W.box((0, 1.02, ZB+.02), (5.8, .09, .05), '#5a9cb4', 'trim'); [W.box((x, 1.62, ZB+.015), (.08, 1.35, .04), '#5a9cb4', 'trim', rot=(0, 0, a)) for x, a in ((-2.44, 40), (2.44, -40))]
for s in (-1, 1):   # hai cánh cửa lùa
    x = s*3.62; W.box((x, 1.08, -.36), (1.10, 2.06, .07), '#ffa28a', 'architecture', 'planks'); [W.box((x, y, -.315), (1.12, .10, .03), CR, 'trim') for y in (.10, 1.08, 2.06)]; [W.box((x+q*.51, 1.08, -.315), (.10, 2.06, .03), CR, 'trim') for q in (-1, 1)]; [W.box((x, 1.08+q*.49, -.318), (.09, 1.32, .02), CR, 'trim', rot=(0, 0, s*q*45)) for q in (-1, 1)]; W.block(x, -.36, .56, .06)
W.box((0, 2.30, -.30), (8.4, .07, .08), '#5c6d86', 'trim'); W.sign('Nhà ép táo chú Phan', (0, 2.60, .02), 2.5, .38, bg='#4a8ea8', edge='#356c84')
W.shelf(2.42, -2.98, .92, 1.62, .32, 4, fill='none', col='#d8a868'); [jars(W, 2.42, y, -2.95, c, .052, .17, .16, '#c89464') for y, c in ((.10, ('#e8a838', '#f2c45c', '#e8a838', '#f2c45c')), (.51, ('#f2c45c', '#d89030', '#f2c45c', '#e8a838')), (.93, ('#e8604c', '#f2b84c', '#e8604c', '#8cc26c')))]; gio(2.42, -2.95, .15, .13, y=1.66)
W.wallshelf(1.25, 1.44, ZB, .95, 'jars'); W.picture(1.25, 1.86, ZB, .46, .32, 'fruit'); W.picture(-1.35, 1.55, ZB, .5, .4, 'hill'); potrail(W, -1.05, .95, 2.14, ZB, 'lshl') if False else None
W.box((-1.32, 2.02, ZB+.03), (.62, .10, .05), '#c08a5c', 'wood'); W.box((-1.42, 1.93, ZB+.065), (.34, .075, .012), STEEL, 'trim'); W.box((-1.16, 1.945, ZB+.07), (.15, .045, .03), '#5c4650', 'trim')   # dao gài trên cao
W.curtain(-.10, 1.52, ZB, 1.0, .8, '#e87a64'); lampL(W, -.55, 1.78, -1.5, YE, .42); lampL(W, 1.35, 1.78, -1.5, YE, .42); W.clock(.80, 1.98, ZB, .13, CO) if False else None
thungphi(-2.45, -2.80, .30, .72, '#b88a5e'); thungphi(-1.82, -2.92, .26, .62, '#5a9cb4'); thungphi(-2.15, -2.72, .22, .5, '#b88a5e', y=.72) if False else None; thung(-2.62, -1.62, .50); thung(-2.60, -1.62, .44, y=.50, yaw=-10, col='#8ab8cc')
W.table(1.15, -.98, 2.05, .70, .54, col='#f0cfa0', leg='#5a9cb0', id='bancat'); stool(W, 2.42, -1.35, CO, .36); W.mark('ep', -1.45, .05, -1.78); W.block(-1.45, -1.78, .52, .42)
rug2(W, 1.1, -.55, 1.9, .4, '#f0a05c', '#fff6e0', '#4a94a8', y=.055); W.sack(-.45, -2.85, .40, y=.05); W.sack(.05, -2.90, .34, col='#c8dce4', y=.05)
washstand(W, 5.15, -.95); thung(4.45, -1.5, .5); thung(5.9, -1.55, .5, col='#8ab8cc'); gio(-4.55, -.55, .24, .26); gio(-5.05, -.75, .2, .22); cay(-5.4, -2.35, 1.2, 12, 21); cay(6.4, -3.1, 1.15, 11, 22); cay(-3.9, -5.6, 1.1, 8, 23); cay(4.4, -5.2, 1.1, 8, 24)
W.add([cyl((0, .34, -.05), (0, .34, .05), .34, n=22)], '#8a6458', at=(-4.45, 0, -1.05), yaw=8, res=.5) if False else None; W.fence(-7.0, -1.75, -6.0, -1.75, 'picket'); W.fence(5.6, -2.2, 7.2, -2.2, 'picket'); bale(W, -6.2, -1.1, s=.55, col='#ffe29a', strap='#c8963c'); bale(W, -5.65, -1.2, s=.5, col='#ffe29a', strap='#c8963c')
hen(W, -5.0, -.15, 160, '#fff6ea', 1.1) if False else None; hen(W, 4.45, -.55, 200, '#e8a868', 1.1); hen(W, 5.75, -.45, 170, '#fff6ea', 1.1)
W.house(8.2 if False else 6.9, -7.0, w=3.0, d=2.8, wh=2.2, rh=3.6, wall=('plaster', '#dcecf4'), roof=('tiles', '#e87c66')); W.window(6.3, 1.3, -7.0, .7, .8, shutters=TE)
# ── c · sân quả táo: vòng cổng hình quả táo, miếng táo khổng lồ trên bệ
W.zone('c')
W.paving(-3.4, 3.4, -3.1, -.1, 'paving', '#f4ecd8')
W.box((0, .17, -1.40), (2.95, .34, 1.02), '#fff4e0', 'stone'); W.box((0, .345, -1.40), (3.05, .06, 1.12), '#4a94b0', 'trim'); W.box((0, .03, -1.40), (3.1, .06, 1.16), '#e8d8bc', 'stone'); W.block(0, -1.40, 1.55, .58); W.mark('to', 0, .372, -1.42)
W.sign('Để yên', (-.95, .19, -.865), .86, .22, bg='#e0604c', edge='#b84438'); W.sign('Có nước chanh', (.92, .19, -.865), 1.12, .22, bg='#e8a828', edge='#b87c1c')
for s in (-1, 1):   # bục nhỏ hai bên để đứng ngang tầm miếng táo
    W.box((s*2.30, .16, -1.28), (1.30, .32, .82), '#fff4e0', 'stone'); W.box((s*2.30, .335, -1.28), (1.38, .05, .90), '#e0604c', 'trim'); W.box((s*2.30, .08, -.74), (1.1, .16, .30), '#e8d8bc', 'stone'); W.deck(s*2.30-.69, s*2.30+.69, -1.73, -.88, .36); W.deck(s*2.30-.55, s*2.30+.55, -.88, -.58, .16)
def vong(t): c, s = math.cos(t), math.sin(t); r = 1+.10*abs(math.cos(t)); y = 1.86+1.72*s*(1-.05*abs(c)) - .55*math.exp(-((t-math.pi/2)/.30)**2); return (2.08*np.sign(c)*abs(c)**.80, max(y, .12), -2.95)
TT = [-math.pi/2+2*math.pi*k/44 for k in range(45)]; W.add([cap(vong(a), vong(b), .105) for a, b in zip(TT[:-1], TT[1:])], '#e0483c', 'trim', res=.34); W.add([cap((0, 3.0, -2.95), (.12, 3.72, -2.95), .075, .10)], '#8a6458', 'trim', res=.4); W.add([ell((.62, 3.58, -2.95), .52, .20, .07, (0, 0, 20))], '#6cb84c', 'trim', res=.6)
bulbline(W, (-1.75, 2.62, -2.82), (1.75, 2.62, -2.82), 9, .30); [W.block(x, -2.95, .3) for x in (-1.2, 0, 1.2)]
for s in (-1, 1):
    lattice(W, *sorted((s*2.55, s*3.95)), .25, 1.75, -2.75, '#fffaf0', .28); climb(W, line((s*2.65, .4, -2.68), (s*3.85, 1.55, -2.68), 5)+line((s*3.85, .6, -2.68), (s*2.7, 1.4, -2.68), 4), .15, None, c=('#4a9a54', '#b4dc70')); qua([(s*(2.75+.28*k), .55+.42*((k*2) % 3), -2.55) for k in range(5)], .075)
    pt(W, s*3.35, -.55, .22, .34, ('#4a88a6', '#e8a878')[s > 0], fl=('#ffd85a', '#f29eb6')[s > 0]); W.bench(s*4.75, -1.15, 1.25, '#4a90b0'); cay(s*5.1, -3.2, 1.2, 12, 31+s); cay(s*6.9, -2.4, 1.05, 10, 41+s); gio(s*3.45, -1.45, .24, .26); gio(s*4.02, -1.75, .2, .22); W.fence(s*5.6-1.0, -2.0, s*5.6+1.0, -2.0, 'hedge')
cay(-2.6, -6.2, 1.1, 9, 51); cay(2.8, -6.4, 1.1, 9, 52); windmill(W, -6.6, -7.4, 1.0, '#fff6e6', '#4f8094') if False else None; gazebo(W, 6.0, -6.6, 1.1, 1.9, '#5f94b8')
W.zone('all', 0); W.orchard(n=5); forest_dry(W, .7, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
