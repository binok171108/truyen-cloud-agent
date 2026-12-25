import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch09', zones=dict(a=-12.5, b=0, c=12.5), theme='lavender', seed=9, path='paving', theme_over=dict(density=.7, flowers=dict(lavender=2.6, daisy=.5)))
BLUE, TEAL, LAV = '#3c80a6', '#458a88', '#8a78c8'
if os.environ.get('LIST'): track(W)
def lampL(x, y, z, col='#e8a04c', drop=.4):   # đèn treo nhẹ
    W.box((x,y+.15+drop/2,z), (.014,drop,.014), '#5c5470'); W.add(lathe([(.14,0),(.12,.05),(.045,.13),(.0,.15)], (x,y,z), n=14), col, two=True, res=.3); W.add(ell((x,y+.012,z), .052,.04,.052), '#ffe9a8', 'glow', res=.28)
def vaseL(x, y, z, col='#7ab8c8', fl='#f28aa4', s=1.0):   # bình hoa nhẹ
    W.add(lathe([(.045*s,0),(.062*s,.06*s),(.034*s,.12*s),(.044*s,.15*s),(0,.14*s)], (x,y,z), n=12), col, res=.4); P_ = [(x+math.cos(a)*.06*s, y+.225*s+.045*s*(k % 2), z+math.sin(a)*.055*s) for k, a in enumerate(np.arange(0, 6.2, .9))]
    W.mesh([q for p in P_ for q in ((x-.006,y+.13*s,z), (x+.006,y+.13*s,z), p)], [(3*i,3*i+1,3*i+2) for i in range(len(P_))], '#4f9a58', 'foliage', flip_to=(0,0,1), bake=False); dots(W, P_[::2], .042*s, fl); dots(W, P_[1::2], .04*s, '#fff4dc')
W.hanglamp, W.vase = lampL, vaseL
def lavrows(x0, x1, z0, z1, n):   # luống oải hương
    for k in range(n):
        z = z0+(z1-z0)*k/max(1, n-1); L = x1-x0; m = int(L/.72)
        for i in range(m): x = x0+(i+.5)*L/m; y = W.h(W.x0+x, z); W.add(ell((x, y+.16, z), .36, .27+.04*(i % 2), .24), lambda P, nn, y=y: mix('#5f9a68', mix('#7a68c4', '#c4b0f0', ss(P[:,1]-y+nz3(P, 9)*.06, .24, .42)), ss(P[:,1]-y, .12, .2)), 'foliage', res=.24)
        W.clear(x0, x1, z-.25, z+.25)
def wist(x, y, z, s=1.0, c=('#7c68c8', '#d4c0f8'), n=30):   # chùm hoa tử đằng: nhiều cánh nhỏ xếp thành chùm rủ, nhọn dần xuống dưới
    q = W.rs; V_, F_ = [], []
    for k in range(n):
        t = (k+q.random())/n; rr = (.115*(1-t)**.75+.012)*s; a = q.uniform(-.4, 3.54); px, py, pz = x+math.cos(a)*rr*q.uniform(.4, 1), y-t*.44*s, z+math.sin(a)*rr*.8; w, h = .036*s*(1.15-.5*t), .046*s*(1.15-.5*t); b = len(V_); V_ += [(px-w,py,pz), (px,py-h,pz+.012), (px+w,py,pz), (px,py+h*.7,pz+.02)]; F_ += [(b,b+1,b+3), (b+1,b+2,b+3)]
    W.mesh(V_, F_, lambda P, m: mix(c[0], c[1], np.clip(ss(P[:,1]-y, -.44*s, 0)*.7+nz3(P, 24)*.45+.15, 0, 1)), 'foliage', bake=False, flip_to=(0,0,1))
def leafb(x, y, z, r=.2): W.add(ell((x, y, z), r*1.25, r*.6, r), lambda P, n: mix('#4a8a62', '#b0d87c', ss(n[:,1]+nz3(P, 7)*.5, -.5, .9)), 'foliage', res=.3)
def openbook(x, y, z, yaw=0, c='#e0794f'): W.add([box((s*.1, .018, 0), .095, .012, .075, .008, (0, 0, -s*7)) for s in (-1, 1)], '#fff8e4', at=(x, y, z), yaw=yaw, res=.3); W.box((x, y+.004, z), (.42, .012, .17), c, rot=(0, yaw, 0))
def loop(x, y, z, R, r, n=9): return [cyl((x+math.cos(6.283*k/n)*R, y+math.sin(6.283*k/n)*R, z), (x+math.cos(6.283*(k+1)/n)*R, y+math.sin(6.283*(k+1)/n)*R, z), r) for k in range(n)]
# ── a · thư viện dưới giàn hoa
W.zone('a')
W.room(.55, -.35, w=4.6, d=2.5, h=2.15, wall=('clapboard', '#ddecf4'), floor=('paving', '#fff4e4'), roof=('tiles', '#ffffff'), rtype='none', back_window=[(-.05, 1.42, .95, .85)], side=.5, posts='#fffaf0', beam='#fffaf0')
W.box((.55, 2.17, -2.85), (4.9, .16, .16), '#fffaf0', 'trim')
for k in range(9): W.box((-1.65+.55*k, 2.3, -1.6), (.09, .1, 3.1), '#f4e6cc', 'trim')
r = W.rs
for k in range(12): leafb(-1.7+.41*k, 2.42+r.uniform(-.02, .05), -.38+r.uniform(-.1, .05), r.uniform(.19, .25))
for k in range(8): leafb(-1.6+.62*k, 2.44, -1.6+r.uniform(-.5, .5), .26)
climb(W, line((-1.85, 2.4, -.22), (2.95, 2.4, -.22), 15), .2, None, ('#4a8a62', '#b4dc7c')); climb(W, line((-1.8, .15, -.34), (-1.8, 2.2, -.34), 8), .11, '#b49cf0'); climb(W, line((2.9, .15, -.34), (2.9, 2.2, -.34), 8), .11, '#f0b0dc')
for k in range(20): wist(-1.7+.238*k+r.uniform(-.06, .06), 2.3+r.uniform(-.04, .04), -.24+r.uniform(-.08, .12), r.uniform(.85, 1.4), (('#7c68c8', '#d4c0f8'), ('#b06cc0', '#f4c4ec'))[k % 5 == 3])
W.shelf(-1.05, -2.62, 1.15, 1.62, .32, 4, fill='books', col='#e8c898'); W.shelf(2.15, -2.62, 1.15, 1.62, .32, 4, fill='books', col='#e8c898')
zw = -2.81; W.curtain(.5, 1.42, zw, .95, .85, '#b8a4e4', '#fff8ec'); W.picture(-.22, 1.66, zw, .3, .3, 'star'); W.clock(1.32, 1.66, zw, .14, '#8a78c8')
W.vase(-1.3, 1.68, -2.62, '#7ab4c8', '#f0a0c0', 1.0); W.books(-.86, 1.68, -2.62, 4, .9, lying=True); W.ball((2.4, 1.86, -2.62), .13, lambda P, n: mix('#6fb4dc', '#94d08c', ss(nz3(P, 7, 3), .0, .2)), res=.45); W.cyl((2.4, 1.68, -2.62), .06, .06, '#c49464', res=.4); W.books(1.95, 1.68, -2.62, 4, .85)
rug2(W, .5, -.98, 2.7, 1.0, '#a99ae0', '#fff6e8', '#f0a890'); W.table(.5, -2.5, .85, .42, .5, col='#e6c094', leg='#5a94a8'); W.books(.3, .55, -2.5, 4, .95, lying=True); W.vase(.76, .55, -2.52, '#f0c05c', '#b49cf0', .85)
cushion(W, 2.4, .05, -1.95, '#f0a07a', .2); cushion(W, 2.42, .16, -1.97, '#7cb8d0', .18); cushion(W, -1.35, .05, -.85, '#b49cf0', .2); W.books(2.45, .055, -1.4, 5, 1.0, lying=True); basket(W, -.45, -2.55, .17, .22); [W.box((-.45+.06*k, .3, -2.55), (.045, .24, .16), c_, rot=(0,0,-6+6*k)) for k, c_ in zip((-1, 0, 1), ('#e87a6a', '#5a9cc0', '#f2c04c'))]
for x_ in (-.75, 1.75): W.hanglamp(x_, 1.72, -1.55, '#f0b45c', .42)
W.table(.45, -1.05, 1.5, .6, .48, id='banSach', col='#e6c094', leg='#5a94a8'); W.chair(1.95, -1.5, -60, '#5a86ba'); W.chair(-.95, -1.5, 60, '#5a86ba')
W.sign('Thư viện giàn hoa', (.55, 2.0, .02), 1.75, .3, bg='#6f68b0', edge='#4f4a88')
W.house(-4.6, -3.0, w=3.4, d=3.0, wh=2.2, rh=3.7, wall=('plaster', '#fff0d4'), roof=('tiles', '#d88a78')); W.window(-5.4, 1.2, -3.0, .7, .85, shutters=LAV, flowers=True); W.door(-3.9, -3.0, .84, 1.7, BLUE, arch=True)
W.bench(-3.0, -1.35, 1.25, '#5a94b0'); pt(W, -2.12, -.62, .2, .3, '#4a88a6', '#c4a8f0'); lavrows(3.4, 7.2, -5.0, -3.4, 2)
climb(W, line((-4.42, .3, -2.9), (-4.42, 1.75, -2.9), 6)+line((-4.3, 1.95, -2.86), (-3.45, 1.95, -2.86), 5), .13, '#f28ab0'); W.paving(-4.35, -3.45, -2.9, -.15, 'paving', '#fff6e8'); herbbed(W, -5.35, -2.35, 1.35, .5, cols=('#a98ae0', '#fff0c8', '#f29eb6')); lavrow(W, -5.9, -4.6, -1.35)
# đài phun nước nhỏ, xe sách, hàng hoa
W.add(lathe([(.72,0),(.74,.24),(.66,.27),(.6,.2),(0,.18)], (4.75,0,-1.75), n=20), '#eee4d4', 'stone', res=.6); W.cyl((4.75,.2,-1.75), .6, .02, '#7cc4e4', 'trim', res=.6) if 0 else W.add(cyl((4.75,.2,-1.75), (4.75,.225,-1.75), .62, n=20), '#7cc4e4', 'trim', res=.6)
W.add(lathe([(.12,.2),(.08,.5),(.1,.62),(.34,.72),(.36,.77),(.05,.75),(.05,.95),(.1,1.02),(0,1.08)], (4.75,0,-1.75), n=16), '#f4ecdc', 'stone', res=.5); [W.add(tube([(4.75+math.cos(a)*.3, .77, -1.75+math.sin(a)*.3), (4.75+math.cos(a)*.42, .7, -1.75+math.sin(a)*.42), (4.75+math.cos(a)*.47, .24, -1.75+math.sin(a)*.47)], .014), '#c4ecf8', 'trim', res=.2) for a in np.linspace(0, 5.5, 8)]; W.block(4.75, -1.75, .75); W.clear(3.95, 5.55, -2.5, -1.0)
W.lamp(3.55, -.95, 1.9, '#5f7ca8', glow=False); shr(W, 3.6, -2.3, .42, '#f0688c'); shr(W, 5.95, -2.2, .42, '#d8a8f0'); lavrow(W, 5.8, 7.0, -1.35); shr(W, -6.6, -2.5, .5, '#f8b8d8'); cyp(W, 6.7, -2.9, 1.15); cyp(W, -7.2, -3.6, 1.2)
# ── b · xưởng yên ngựa ở làng Coupvray
W.zone('b')
W.room(-.6, -.4, w=4.6, d=2.6, h=2.2, wall=('plaster', '#fff0d2'), floor=('deck', '#fff4e6'), roof=('shingle', '#c8a090'), rtype='shed', back_window=[(.15, 1.42, .9, .85)], side=.6, posts='#a8785c', beam='#7a5c54')
for x in (-2.85, -1.0, .85, 1.62): W.box((x, 1.1, -2.94), (.1, 2.2, .06), '#a87c60', 'trim')
W.box((-.6, .72, -2.94), (4.5, .09, .06), '#a87c60', 'trim'); W.box((-.6, .36, -2.95), (4.5, .64, .04), '#86b4c0', 'trim')
zw = -2.97; W.curtain(-.45, 1.42, zw+.02, .9, .85, '#e8a080'); W.hanglamp(-.75, 1.74, -1.8, '#5f8fa8', .42)
W.box((.42, 1.46, zw+.04), (.62, .5, .03), '#c49464'); [W.add([cap((.2+.14*k, 1.62, zw+.08), (.2+.14*k, 1.44, zw+.08), .016)], DARK, res=.3) for k in range(4)]; [W.add(e_, c_, res=.34) for e_, c_ in (([box((.2,1.4,zw+.08), .05,.025,.02,.006)], '#8a9cb4'), ([ell((.34,1.38,zw+.08), .035,.05,.012)], '#a8b4c4'), ([box((.48,1.39,zw+.08), .02,.055,.01,.004)], '#8a9cb4'), ([ring((.62,1.37,zw+.08), .035,.01, axis='z', n=10)], '#e8c060'))]   # giá dụng cụ
W.add(extr([(-.3,.34),(-.12,.3),(0,.38),(.12,.3),(.3,.34),(.24,.05),(.3,-.24),(.12,-.3),(0,-.22),(-.12,-.3),(-.3,-.24),(-.24,.05)], .02, (-2.62, 1.3, -2.2), (0, 72, 0)), '#f0a878', res=.5, bake=False)   # tấm da treo vách
basket(W, -1.72, -2.55, .18, .3, col='#c8985c'); [W.add(cap((-1.72+.07*math.cos(a), .2, -2.55+.07*math.sin(a)), (-1.72+.11*math.cos(a), .72, -2.55+.1*math.sin(a)), .045), c_, res=.32) for a, c_ in ((.3,'#a8604a'), (2.1,'#d89a6c'), (3.6,'#7c5a78'), (5.0,'#5a8ca4'))]   # da cuộn
W.table(-.45, -2.68, 1.2, .42, .54, col='#d8a878', leg='#5a8c9c'); [W.cyl((-.9+.15*k, .59, -2.68), .045, .1, c_, res=.38) for k, c_ in enumerate(('#e8705c', '#f4e4c0', '#5f9fc4', '#e8b84c'))]; W.box((-.2, .64, -2.68), (.3, .1, .22), '#5a94a8'); [W.add(loop(-.02+.13*k, .68, -2.62, .045, .01, 7), '#e8c060', res=.16) for k in range(1)]
rug2(W, -.7, -.76, 2.3, .62, '#c8705c', '#fbeccc', '#5a8cac'); W.cyl((.72, .05, -1.75), .17, .3, '#c49464', prof='wood', res=.45); W.block(.72, -1.75, .18)
W.table(-.75, -1.0, 1.7, .64, .48, id='banDa', col='#d8a878', leg='#5a8c9c')
def saddle(x, y, z, yaw=0, c='#a8604a', s=1.0): W.clay([([ell((0, .1, 0), .2, .075, .14), ell((.17, .17, 0), .05, .09, .1), ell((-.17, .15, 0), .06, .07, .13)], c), ([ell((0, .0, q*.13), .11, .17, .025, (q*8, 0, 0)) for q in (-1, 1)], '#c87c58'), ([ring((.02, -.2, q*.15), .045, .011, axis='z', n=10) for q in (-1, 1)], '#c4ccd8')], (x, y, z), yaw, s, voxel=.013, tris=440)
for x, c in ((-2.3, '#a8604a'), (1.25, '#7c5a78')): W.box((x, .56, -2.35), (.12, .1, .62), '#c49464'); [W.add(cap((x+q*.2, .05, -2.35+e*.24), (x, .56, -2.35+e*.24), .03), '#a07a5c', 'wood', res=.25) for q in (-1, 1) for e in (-1, 1)]; saddle(x, .66, -2.3, -70 if x > 0 else 70, c); W.block(x, -2.35, .25, .35)
for k, (x, c) in enumerate(((-2.1, '#a8604a'), (-1.72, '#4a88a6'), (-1.34, '#7c5a78'))):   # dây cương, móng ngựa treo tường
    W.add(loop(x, 1.45, -2.86, .15, .022), c, res=.14); W.add(cap((x-.02, 1.3, -2.86), (x-.05, .95, -2.86), .018), c, res=.22); W.add(loop(x, 1.45, -2.84, .05, .014, 6), '#e8c060', res=.14)
W.box((.35+.95, 1.42, -2.84), (.62, .05, .2), '#c49464'); [W.cyl((1.1+.16*k, 1.445, -2.84), .055, .16, c, res=.35) for k, c in enumerate(('#7fb0c8', '#e8b080', '#8fc0a0'))]
W.sign('Xưởng yên ngựa', (-.6, 2.42, .02), 1.9, .34, bg='#8a6058', edge='#6a4a4a')
# chuồng ngựa có chú ngựa nhỏ
W.room(3.6, -1.0, w=2.2, d=1.9, h=1.75, wall=('clapboard', '#e8d4b4'), floor=('dirt', '#ffffff'), roof=('thatch', '#ffffff'), rtype='shed', side=1, posts='#a8785c', beam='#7a5c54')
for y in (.3, .55, .8): W.box((3.6, y, -.98), (2.0, .16, .05), '#4f8f9c', 'trim')
W.box((3.6, .55, -.94), (.1, .72, .04), '#fff4e0', 'trim')
W.clay([([ell((0, .86, -.12), .24, .23, .36), cap((0, .98, .1), (0, 1.28, .26), .15, .11), ell((0, 1.34, .36), .115, .12, .17), ell((0, 1.28, .52), .085, .08, .09)] + [cap((q*.12, .75, e), (q*.12, .1, e), .07, .05) for q in (-1, 1) for e in (-.36, .1)], '#d8a070'), ([ell((0, 1.26, .575), .075, .065, .055)], '#f8e6d0'), ([cap((0, 1.5-.09*k, .24-.075*k), (0, 1.44-.09*k, .16-.075*k), .06) for k in range(5)] + [ell((0, 1.47, .4), .05, .06, .06)], '#6a4a50'), ([ell((q*.075, 1.49, .31), .03, .065, .025, (0, 0, -q*14)) for q in (-1, 1)], '#c88c60'), ([ball((q*.1, 1.37, .44), .022) for q in (-1, 1)], '#3a2a30'), ([ball((q*.035, 1.27, .62), .012) for q in (-1, 1)], '#a8786a')], (3.55, .03, -1.75), 8, 1.0, voxel=.022, tris=1200)
W.house(-5.2, -2.9, w=3.2, d=3.0, wh=2.2, rh=3.9, wall=('plaster', '#f8e4c4'), roof=('shingle', '#b89498')); W.window(-5.9, 1.2, -2.9, .66, .8, shutters=TEAL, flowers=True); W.door(-4.5, -2.9, .82, 1.6, '#3f7a8c')
[W.box((-5.2+q*1.55, 1.1, -2.86), (.12, 2.2, .06), '#a87c60', 'trim') for q in (-1, .02, 1)]; W.box((-5.2, 2.1, -2.86), (3.2, .12, .06), '#a87c60', 'trim'); W.add([cyl((-6.6, 2.15, -2.87), (-5.2, 3.75, -2.87), .06), cyl((-3.8, 2.15, -2.87), (-5.2, 3.75, -2.87), .06)], '#a87c60', 'trim', res=.2)
W.fence(4.95, -1.5, 6.6, -1.5, 'rail', '#d8b890'); pt(W, -3.35, -.7, .2, .3, '#4a88a6', '#ffd85a'); shr(W, -3.5, -2.2, .4, '#fff0f4'); climb(W, line((-3.7, .2, -2.78), (-3.7, 2.0, -2.78), 7), .13, '#f28a7a')
herbbed(W, -5.3, -2.3, 1.5, .5, cols=('#f2788c', '#ffe08a', '#a98ae0')); hen(W, 2.55, -.62, 200, '#fff6ea', 1.25); hen(W, -4.35, -.95, -20, '#fff6ea', 1.2)
for x_, y_, z_ in ((5.35, 0, -2.05), (5.95, 0, -2.2), (5.65, .36, -2.12)): W.add([box((0,.19,0), .28,.18,.2,.04)], lambda P, n: mix('#d8a448', '#ffe498', ss(nz3(P*np.array([1,4,1]), 7), -.5, .6)), at=(x_, y_, z_), res=.5)   # bó cỏ khô
W.block(5.65, -2.1, .6, .3); W.box((4.05, .2, -.62), (.9, .26, .34), '#8fa4b0', 'stone'); W.box((4.05, .325, -.62), (.8, .02, .24), '#7cc4e0', 'trim'); W.block(4.05, -.62, .46, .18)   # máng nước
wh = (2.12, .42, -1.12); W.add(ring(wh, .36, .04, axis='z', n=20), '#a87c58', 'wood', res=.4); W.add([cap(wh, (wh[0]+.35*math.cos(a), wh[1]+.35*math.sin(a), wh[2]), .02) for a in np.linspace(0, 5.5, 8)]+[ball(wh, .07)], '#c49464', 'wood', res=.26); W.block(2.12, -1.12, .36, .08)   # bánh xe ngựa dựng cạnh chuồng
garl = [(-2.55+.24*k, 2.0, -2.86) for k in range(3)]; [W.add([cap(p, (p[0], p[1]-.2, p[2]), .03, .012)], '#7a9c6c', res=.3) or dots(W, [(p[0]+.03*math.cos(a), p[1]-.24-.03*(a % 2), p[2]+.03) for a in range(5)], .03, '#a98ae0') for p in garl]   # bó oải hương khô
W.house(1.4, -7.6, w=2.6, d=4.2, wh=2.6, rh=4.2, wall=('plaster', '#f4ead8'), roof=('slate', '#8fa0c4')); W.box((1.4, 3.0, -7.4), (1.1, 5.4, 1.1), '#f4ead8', 'architecture', 'plaster'); W.add(lathe([(.86, 0), (0, 2.0)], (1.4, 5.7, -7.4), n=16), '#7c8cb8', 'roof', res=.25); W.box((1.4, 4.9, -6.83), (.4, .6, .04), '#5f7ca0', 'trim')
# ── c · trường Paris năm 1824
W.zone('c')
W.room(0, -.35, w=5.2, d=2.8, h=2.3, wall=('plaster', '#e4ecf0'), floor=('deck', '#fff0dc'), roof=('slate', '#8fa8c8'), rtype='shed', back_window=[(-1.55, 1.45, .8, 1.15), (1.55, 1.45, .8, 1.15)], side=.65, posts='#f0e8d8', beam='#5f7ca4')
for x in (-1.55, 1.55): W.box((x, 1.45, -3.09), (.8, 1.15, .012), grad('#ffc870', '#fff0c0', .9, 2.0), 'glow')
W.box((0, .4, -3.1), (5.1, .74, .05), '#8ca8c4', 'trim'); W.box((0, .79, -3.08), (5.1, .06, .08), '#fffaf0', 'trim')
W.box((0, 1.5, -3.1), (1.7, .92, .05), '#3f7a78'); W.box((0, 1.5, -3.115), (1.82, 1.04, .04), '#c49464')
zw = -3.1; [W.curtain(x_, 1.45, zw+.03, .8, 1.1, '#7c9cd0', '#fff4e0') for x_ in (-1.55, 1.55)]; [W.hanglamp(x_, 1.8, -1.9, '#e8a04c', .44) for x_ in (-1.0, .95)]; W.clock(0, 2.16, zw, .13, '#c49464')
[W.box((0, 1.4+.075*k, zw+.05), (1.3, .008, .006), '#e4f4ec', 'trim') for k in range(5)]; dots(W, [(-.45+.18*k, y_, zw+.055) for k, y_ in enumerate((1.4, 1.475, 1.55, 1.475, 1.625, 1.55))], .028, '#fff6e0'); [W.box((-.425+.18*k, y_+.075, zw+.053), (.01, .15, .006), '#fff6e0', 'trim') for k, y_ in enumerate((1.4, 1.475, 1.55, 1.475, 1.625, 1.55))]   # khuông nhạc trên bảng
W.box((0, 1.0, zw+.06), (1.5, .04, .1), '#c49464'); [W.box((-.3+.12*k, 1.035, zw+.07), (.07, .025, .025), c_) for k, c_ in enumerate(('#fffaf0', '#f8d0d8', '#ffe8a4'))]
rug2(W, -.15, -.96, 3.3, .9, '#6f8cc8', '#fff4e4', '#e8987c')
for q, c_ in ((-.4, '#5a86ba'), (.62, '#5a86ba')): W.box((q, .3, -2.45), (.86, .05, .24), '#dcb084'); [W.box((q+e*.35, .17, -2.45), (.06, .26, .2), c_) for e in (-1, 1)]; W.block(q, -2.45, .45, .13)   # ghế băng học trò
W.books(-.55, .335, -2.45, 3, .9, lying=True); [(W.mesh([(-2.54, y_, -1.5-.5*k+a) for a, y_ in ((-.17,.86),(.17,.86),(.1,1.36),(.21,1.06),(.27,1.11),(.16,1.46),(.06,1.53),(-.06,1.53),(-.16,1.46),(-.27,1.11),(-.21,1.06),(-.1,1.36))], [(0,1,2,11), (2,3,4,5), (8,9,10,11), (2,5,6,7,8,11)], c_, 'trim', flip_to=(1,0,0), bake=False), dots(W, [(-2.52, .98+.14*j, -1.5-.5*k) for j in range(4)], .02, '#f0d070')) for k, c_ in enumerate(('#5f8cd0', '#a88ad8'))]   # áo học trò treo vách
W.add([ell((2.42,.33,-1.75), .05,.19,.17), ell((2.42,.62,-1.75), .05,.14,.13)], lambda P, n: mix('#a8603c', '#d8925c', ss(n[:,2]+n[:,1]*.5, -.3, .8)), at=(0,0,0), res=.5); W.box((2.4,.95,-1.75), (.05,.6,.05), '#6a4a4a'); W.add([ell((2.4,1.27,-1.75), .035,.05,.035)], '#6a4a4a', res=.35); [W.add(cap((2.365,.3,-1.75+q), (2.365,1.2,-1.75+q*.6), .004), '#fff4dc', res=.18) for q in (-.02, .02)]; W.block(2.4, -1.75, .1, .18)   # đàn xen-lô
W.table(-.2, -1.15, 2.3, .64, .5, id='banHoc', col='#dcb084', leg='#5a7ca0'); W.shelf(-2.2, -2.85, .74, 1.5, .3, 4, fill='books', col='#b8906c'); W.shelf(2.25, -2.85, .74, 1.5, .3, 4, fill='mix', col='#b8906c')
W.chair(1.6, -2.0, -40, '#5a86ba'); W.table(-1.8, -2.1, .85, .45, .46, id='banPhu', col='#dcb084', leg='#5a7ca0'); 
W.cyl((.95, .05, -2.6), .16, .05, DARK, res=.4); W.cyl((.95, .1, -2.6), .025, .5, DARK, res=.3); W.ball((.95, .82, -2.6), .2, lambda P, n: mix('#5fa8d4', '#8fcf80', ss(nz3(P, 5, 3), .0, .2)), res=.5); W.block(.95, -2.6, .2)   # quả địa cầu nổi
W.sign('Trường học Paris 1824', (0, 2.6, .02), 2.3, .34, bg='#4f6c98', edge='#38507a')
def paris(x, z, w, d, h, col, dc=BLUE, door=None, rows=(1.25,), n=2):   # nhà phố mái dốc
    W._walls(x-w/2, x+w/2, z, z-d, h, h, 'x', 'plaster', col); t = 1.15
    V_ = [(x-w/2-.14, h, z+.14), (x+w/2+.14, h, z+.14), (x+w/2-.3, h+t, z-.42), (x-w/2+.3, h+t, z-.42), (x-w/2-.14, h, z-d-.14), (x+w/2+.14, h, z-d-.14), (x+w/2-.3, h+t, z-d+.42), (x-w/2+.3, h+t, z-d+.42)]; F_ = [(0, 1, 2, 3), (1, 5, 6, 2), (4, 0, 3, 7), (3, 2, 6, 7)]
    ob = W.mesh(V_, F_, '#8498c0', 'roof', 'slate'); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); [f.normal_flip() for f in bm.faces if f.normal.z < 0]; bm.to_mesh(ob.data); bm.free()
    W.box((x, h, z+.08), (w+.36, .14, .24), '#fffaf0', 'trim'); W.box((x, .16, z-d/2), (w+.1, .34, d+.1), '#e0d8c8', 'stone')
    for k in range(n):
        cx = x+(k-(n-1)/2)*w/n*.95; W.box((cx, h+.52, z-.12), (.62, .8, .5), '#fffaf0', 'trim'); W.box((cx, h+.5, z+.14), (.4, .56, .03), '#7fb0d4', 'trim'); W.add(extr([(-.38, 0), (.38, 0), (0, .24)], .56, (cx, h+.92, z-.12)), '#6f84b0', 'roof')
        for y in rows:
            if door is not None and abs(cx-x-door) < .3 and y < 1.6: continue
            W.window(cx, y, z, .5, .82); [W.box((cx+s*.4, y, z+.05), (.22, .9, .05), dc, 'trim') for s in (-1, 1)]
    if door is not None: W.door(x+door, z, .84, 1.7, dc, arch=True)
    W.clear(x-w/2-.1, x+w/2+.1, z-d-.1, z+.1); W.block(x, z-d/2, w/2+.06, d/2+.06)
paris(4.75, -2.3, 3.0, 3, 2.4, '#fbe8cc', door=-.71, dc='#3f6f9c'); paris(-4.9, -4.6, 2.8, 3, 2.7, '#f4dcd0', dc='#8a78b8', rows=(1.4,)); paris(8.2, -4.8, 2.8, 3, 2.9, '#e8ecf0', dc=TEAL, rows=(1.5,))
W.lamp(-3.35, -.75, 2.0, '#4f6488'); W.lamp(3.3, -.6, 2.0, '#4f6488'); W.tree(-3.7, -2.5, 1.05); W.bench(6.35, -1.45, 1.2, '#5a86ac'); pt(W, 3.05, -.95, .2, .32, '#4a88a6', '#f2a0b8'); climb(W, line((3.42, .2, -2.2), (3.42, 2.1, -2.2), 8), .13, '#f0a0c8')
# xe hoa trên phố
W.box((-4.65, .5, -1.35), (1.15, .3, .5), '#5f9ab4'); W.box((-4.65, .66, -1.35), (1.22, .05, .57), '#fffaf0', 'trim'); [W.add([ring((-4.65+q*.38,.22,-1.06), .2,.03, axis='z', n=14)]+[cap((-4.65+q*.38+.18*math.cos(a),.22+.18*math.sin(a),-1.06), (-4.65+q*.38-.18*math.cos(a),.22-.18*math.sin(a),-1.06), .013) for a in (0,1.05,2.1)], '#c49464', 'wood', res=.32) for q in (-1, 1)]
for k, c_ in enumerate(('#f2788c', '#ffd85a', '#c49cf0', '#fff4ec', '#f2a45c')):
    x_ = -5.12+.235*k; W.add([ell((x_+.05*math.cos(a), .76+.05*(a % 2), -1.33+.1*math.sin(a)), .09,.08,.09) for a in range(3)], lambda P, n: mix('#4c9460', '#a8d87c', ss(n[:,1], -.3, .9)), 'foliage', res=.26); dots(W, [(x_+.085*math.cos(a*1.3), .86+.05*(a % 3)-.02, -1.3+.1*math.sin(a*1.9)) for a in range(9)], .042, c_)
[W.cyl((-4.65+q*.56, .62, -1.55), .025, 1.1, '#fffaf0', prof='trim', res=.25) for q in (-1, 1)]; W.awning(-4.65, 1.78, -1.62, 1.35, .72, '#f0a0b4', '#fffaf0', .22, 7); W.block(-4.65, -1.3, .62, .32); W.clear(-5.3, -4.0, -1.7, -1.0)
W.cyl((5.05, 0, -1.2), .2, .03, '#5f6c88', res=.45); W.cyl((5.05, 0, -1.2), .03, .52, '#5f6c88', res=.35); W.cyl((5.05, .52, -1.2), .3, .035, '#fffaf0', res=.6); W.vase(5.05, .555, -1.2, '#8a9cd8', '#f2a0b8', .9); W.block(5.05, -1.2, .3); W.chair(4.5, -1.35, 60, '#5a86ba', .9); W.chair(5.6, -1.3, -60, '#5a86ba', .9)
W.zone('c'); W.zn = 'all'; W.add(lathe(curve([(2.0, 0), (2.0, 2.4), (2.1, 2.5), (1.9, 3.1), (1.2, 4.2), (.35, 4.7), (.3, 5.3), (0, 5.9)], 3), (1.0, 2.0, -30), n=30), lambda P, n: mix('#dcd4e4', '#8c9cc8', ss(P[:,1], 4.3, 4.6)), 'distant', res=.6, bake=False); W.box((1.0, 1.4, -30), (7, 3.4, 4), '#e4dce8', 'distant', bake=False)   # mái vòm xa
W.zone('all', 0); W.zone('a'); [dots(W, [(x_, W.h(W.x0+x_, z_)+.3+.08*(k % 2), z_) for k, x_ in enumerate(np.arange(-7.5, 7.6, .27))], .2, c_) for z_, c_ in ((-8.2, '#a48ce0'), (-9.3, '#8c78d0'))]; W.zone('all', 0)
W.orchard(n=5, zr=(-14, -10.5)); W.forest(.65); W.mountains('soft'); W.bush(-18.4, -1.6, .5); W.bush(18.4, -1.0, .5)
slim(W, .85); os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
