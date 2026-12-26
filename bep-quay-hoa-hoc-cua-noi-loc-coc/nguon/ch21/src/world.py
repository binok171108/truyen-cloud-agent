import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch21', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=21, path='dirt'); W_init(W)
CR, BL, TE, CO, YE, CH = '#fffaf0', '#3c80a6', '#458a88', '#f0826c', '#f2b84c', '#9a6248'
W.zone('all', 0); W.water(-30, 34, -86, -13.0, y=-.16, shore=1.8)
r = random.Random(21)
# ── đồ riêng của chương
def duathang(x, z, s=1.0, lean=0):   # dừa thân thẳng: buộc võng được
    zs, W.zn = W.zn, W.zn; y0 = W._floor(x, z); T0 = (x+lean, y0+2.75*s, z)
    W.add([cyl((x+lean*t*t, y0-.05+2.8*s*t, z), (x+lean*(t+.2)**2, y0-.05+2.8*s*(t+.2), z), (.13-.04*t)*s, (.115-.04*t)*s) for t in (0, .2, .4, .6, .8)], lambda P, n: mix('#a87e62', '#dcbc90', ss(n[:, 0]*.5+np.sin(P[:, 1]*24)*.5, -.4, .6)), 'wood', res=.24, bake=False); V_, F_ = [], []
    for k in range(9):
        a = 2*math.pi*k/9+.3*(k % 2); L = r.uniform(1.0, 1.3)*s; dx, dz = math.cos(a), math.sin(a); o = len(V_)
        for i in range(6): t = i/5; q = L*t; yy = T0[1]+.32*s*math.sin(t*2.2)-.62*s*t*t; w = .20*s*math.sin(math.pi*min(1, .12+t*.88))**.7; V_ += [(T0[0]+dx*q-dz*w, yy-.07*s, T0[2]+dz*q+dx*w), (T0[0]+dx*q, yy+.05*s, T0[2]+dz*q), (T0[0]+dx*q+dz*w, yy-.07*s, T0[2]+dz*q-dx*w)]
        for i in range(5): c = o+i*3; F_ += [(c, c+1, c+4, c+3), (c+1, c+2, c+5, c+4)]
    W._two(V_, F_, lambda P, n: mix('#3f9c5c', '#a8dc6c', ss(np.hypot(P[:, 0]-T0[0]-W.x0, P[:, 2]-T0[2])/(1.3*s)+nz3(P, 4)*.2, 0, 1)))
    [W.ball((T0[0]+math.cos(q*2.1+.6)*.14*s, T0[1]-.12*s, T0[2]+math.sin(q*2.1+.6)*.14*s), .10*s, '#8cc05c', bake=False, res=.28) for q in range(3)]; W.block(x, z, .16*s); W.clear(x-.16, x+.16, z-.16, z+.16)
def trai(c, L=.13, R=.062, col=('#e8862c', '#ffd45c'), rot=(0, 0, 0), res=.30):   # trái ca cao có khía
    W.add([ell(c, R, L, R, rot)], lambda P, n: mix(col[0], col[1], ss(np.sin(np.arctan2(n[:, 2], n[:, 0])*5)*.6+n[:, 1]*.3+n[:, 2]*.3, -.6, .8)), 'foliage', res=res, bake=False)
MAU = (('#e07a24', '#ffc850'), ('#d8503c', '#ff9c6c'), ('#c8a020', '#ffe470'), ('#8aa83c', '#dce87c'))
def cacao(x, z, s=1.0, pods=6, leaves=46):   # cây ca cao: thân chia nhánh, trái mọc ngay trên thân, lá to rủ
    y0 = W._floor(x, z); f = (x, y0+.92*s, z); B_ = [((x, y0-.05, z), f, .10, .075)]+[(f, (x+a*s, y0+1.62*s, z+b*s), .06, .032) for a, b in ((-.42, .08), (.40, .02), (.02, -.3))]
    W.add([cap(p, q, a*s, b*s) for p, q, a, b in B_], lambda P, n: mix('#8a6656', '#cfa888', ss(n[:, 0]*.5+n[:, 2]*.4+nz3(P, 9)*.5, -.6, .8)), 'wood', res=.28, bake=False)
    for k in range(pods):
        if k < 4: a = (-.6, .5, .05, -.25)[k]; y = y0+(.42, .62, .86, .70)[k]*s; p = (x+math.sin(a)*.13*s, y, z+math.cos(a)*.13*s)
        else: q = (-1, 1)[k % 2]; p = (x+q*.24*s, y0+1.16*s, z+.12*s)
        trai(p, .125*s, .062*s, MAU[(k+int(abs(x)*3)) % 4], (0, 0, r.uniform(-10, 10)))
    V_, F_ = [], []
    for k in range(leaves):
        a = r.uniform(0, 6.28); h = r.uniform(1.42, 2.25)*s; R_ = (1.0-.55*abs(h/s-1.7))*r.uniform(.25, .72)*s; bx, by, bz = x+math.cos(a)*R_, y0+h, z+math.sin(a)*R_*.8; L = r.uniform(.42, .62)*s; dx, dz = math.cos(a), math.sin(a); w = .105*s; b = len(V_)
        V_ += [(bx, by, bz), (bx+dx*L*.45-dz*w, by-.02*s, bz+dz*L*.45+dx*w), (bx+dx*L*.45, by+.05*s, bz+dz*L*.45), (bx+dx*L*.45+dz*w, by-.02*s, bz+dz*L*.45-dx*w), (bx+dx*L*.9, by-.30*s, bz+dz*L*.9)]; F_ += [(b, b+2, b+1), (b, b+3, b+2), (b+1, b+2, b+4), (b+2, b+3, b+4)]
    W._two(V_, F_, lambda P, n: mix(mix('#2f8a60', '#8ed068', ss(n[:, 1]*.4+nz3(P, 3)*.8+(P[:, 1]-y0-1.7*s)*.8, -.5, .8)), '#e8a07c', ss(nz3(P, 5, 3), .42, .6)*.35)); W.block(x, z, .13*s); W.clear(x-.15, x+.15, z-.15, z+.15)
    W.add(ell((x, y0+1.80*s, z-.06*s), .62*s, .40*s, .52*s), lambda P, n: mix('#2f8a60', '#6cbc60', ss(n[:, 1]+nz3(P, 4)*.5, -.5, .8)), 'foliage', res=.22, bake=False)
def thoi(x, y, z, c, c2='#fff2cc', w=.20, h=.09, d=.05, yaw=0): W.box((x, y+h/2, z), (w, h, d), c, 'trim', rot=(0, yaw, 0)); W.box((x, y+h/2, z), (w*.42, h+.004, d+.004), c2, 'trim', rot=(0, yaw, 0))
def hatphoi(x, z, w=1.5, d=.72, h=.40, n=0):   # giàn phơi hạt: mặt sàn nan, hạt trải đều
    W.box((x, h, z), (w, .05, d), '#e8c088', 'wood', 'planks'); [W.box((x, h+.045, z+q*(d/2-.025)), (w+.06, .08, .05), '#5a9cb4', 'trim') for q in (-1, 1)]; [W.box((x+q*(w/2), h+.045, z), (.05, .08, d), '#5a9cb4', 'trim') for q in (-1, 1)]
    [W.box((x+a*(w/2-.08), h/2, z+b*(d/2-.07)), (.07, h, .07), '#c08c60', 'wood') for a in (-1, 1) for b in (-1, 1)]
    W.box((x, h+.03, z), (w-.05, .02, d-.05), '#b47850'); [dots(W, [(x+r.uniform(-.47, .47)*w, h+.050+r.uniform(0, .02), z+r.uniform(-.44, .44)*(d-.1)) for k in range(46)], .034, c) for c in ('#a8684a', '#c8885c')]; W.block(x, z, w/2, d/2); W.clear(x-w/2, x+w/2, z-d/2, z+d/2)
# ── a · tiệm sô-cô-la cô Mai cạnh chiếc võng
W.zone('a')
W.room(-1.2, -.42, w=4.5, d=2.75, h=2.24, wall=('clapboard', '#ffe8d8'), floor=('floortile', '#eaf2ee'), roof=('shingle', '#63aebc'), rtype='gable', rh=3.45, back_window=[(-2.15, 1.45, .8, .8)], side=.5, posts=CR, beam='#f0987c', ridge='#3f8498'); ZB = -3.17+.04
W.sign('Sô-cô-la cô Mai', (-1.2, 2.58, .02), 2.1, .36, bg='#3f8ea4', edge='#2c6478')
tilewall(W, -.55, .98, ZB, 2.7, .34, '#ffffff', '#a8dce4'); YC = counter(W, -.75, -2.86, w=1.75, h=.74, col='#4f9cb0', doors=4, d=.5); stove(W, .52, -2.82, '#4a8aa6', w=.75, pipe=2.2)
W.cyl((.52, .85, -2.74), .16, .11, '#e8f0f4', res=.5); W.add([lathe([(.06, .10), (.15, .19), (.16, .19), (.16, .205), (.145, .205), (0, .16)], (.52, .85, -2.74))], '#7cc0dc', res=.5); W.cyl((.52, 1.02, -2.74), .13, .012, '#8a543c', res=.5)   # nồi cách thủy
W.curtain(-2.15, 1.45, ZB, .8, .8, YE); W.wallshelf(-.55, 1.50, ZB, 1.9, 'none') if False else W.box((-.55, 1.50, ZB+.10), (2.0, .04, .2), '#e2b480', 'wood')
for k in range(7): thoi(-1.40+.28*k, 1.52, ZB+.11, ('#e87a64', '#5aa0c4', '#f2b84c', '#7cbc8c', '#b08ad0', '#f29eb6', '#4a94a8')[k], h=.13)
W.box((-.55, 1.86, ZB+.10), (2.0, .04, .2), '#e2b480', 'wood')
for k in range(5):   # hộp tròn thắt nơ
    x = -1.34+.40*k; c = ('#f29eb6', '#7cc0dc', '#ffd070', '#f0907c', '#8cc8a0')[k]; W.cyl((x, 1.88, ZB+.11), .10, .10, c, res=.5); W.cyl((x, 1.975, ZB+.11), .11, .025, CR, res=.5); W.add([ell((x+q*.035, 2.015, ZB+.12), .035, .022, .018, (0, 0, 25*q)) for q in (-1, 1)], '#e8604c', res=.3)
W.shelf(-3.02, -2.55, .62, 1.5, .34, 4, fill='boxes', col='#e8c492'); potrail(W, .28, .92, 1.95, ZB, 'pl'); jars(W, -1.52, YC, -2.98, cols=('#a8684a', '#fff4dc', '#f2b84c', '#e87a5c'), r=.05, h=.13, gap=.125)
bowl(W, -.98, YC, -2.76, .13, CO, '#a86848'); W.add([cap((-.94, YC+.10, -2.76), (-.80, YC+.27, -2.80), .012)], '#d8a468', res=.3)
for k in range(3): W.box((-.30+.02*k, YC+.02+.035*k, -2.80), (.36, .03, .26), ('#5aa0c4', '#f29eb6', '#ffd070')[k], 'trim', rot=(0, 4*k-4, 0))   # khuôn xếp chồng
W.picture(.02, 1.22, ZB, .30, .26, 'fruit') if False else None; W.clock(.98-.05, 1.62, ZB, .12, CO) if False else None
W.table(-1.05, -1.32, 2.2, .74, .54, col='#f6dcb0', leg='#4a94a8', id='ban'); rug2(W, -1.05, -.74, 2.6, .34, '#f2a08c', '#fff2dc', '#4a94a8')
lampL(W, -1.95, 1.76, -1.4, CO, .42); lampL(W, -.25, 1.76, -1.4, '#4a94a8', .42); stool(W, -2.55, -1.75, '#5a86ba', .36); stool(W, .55, -1.72, CO, .36); vz(W, -1.98, .54, -1.55, '#7ab8c8', '#f28aa4', .95)
hangpot(W, -2.95, 1.72, -.22, '#ffd85a'); hangpot(W, .55, 1.72, -.22, '#f29eb6'); W.bunting((-3.4, 2.06, -.30), (1.0, 2.06, -.30), 12, .13); pt(W, -3.75, -.32, .22, .34, '#4a88a6', fl='#ffd85a')
W.mark('gia', 2.02, .012, -.62)
DX, DZ = 4.35, -1.55; duathang(DX-1.42, DZ, 1.0, -.16); duathang(DX+1.42, DZ, .94, .2); W.mark('vong', DX, .012, DZ); W.block(DX, DZ, 1.2, .22)
W.add([ring((DX+q*1.42+.02*q, 1.16, DZ), .115, .018, n=14) for q in (-1, 1)], CR, res=.3)
rug2(W, DX-.05, -.66, 1.5, .62, '#5aa4b8', '#fff2dc', '#f2a08c'); wbasket(W, DX+.36, -.72, .15, .18, fill=('#f2b84c', '#e8604c', '#f79a3c')); W.cushion = None; cushion(W, DX-.42, .02, -.74, '#f0826c', .19)
W.add([cyl((DX+1.95, 0, -.95), (DX+1.95, .30, -.95), .15, .13)], '#e2b480', res=.5); W.add([ell((DX+1.95, .42, -.95), .13, .13, .13)], '#8cc05c', res=.45); W.add([cap((DX+1.97, .52, -.95), (DX+2.06, .72, -.93), .012)], '#f0604c', res=.3)   # trái dừa cắm ống hút
W.fence(-6.8, -1.7, -4.4, -1.7, 'bamboo'); W.tree(-4.7, -2.9, .85, 'banana'); palm(W, -6.6, -3.6, 1.05); palm(W, 1.6, -5.0, 1.1); palm(W, 7.2, -3.4, 1.0)
shr(W, -5.6, -2.5, .45, fl='#f29eb6'); shr(W, 6.9, -1.8, .42, fl='#ffd85a'); shr(W, 2.0, -2.6, .40, fl='#f29eb6'); W.rock(6.6, -.95, .2)
W.house(4.9, -6.4, w=3.0, d=2.6, wh=2.0, rh=3.3, axis='x', wall=('plaster', '#d8ecf2'), roof=('thatch', '#ffe8b0')); W.window(4.2, 1.2, -6.4, .7, .8, shutters=CO); W.door(5.6, -6.4, .8, 1.5, BL)
W.house(-5.0, -6.2, w=2.8, d=2.6, wh=2.0, rh=3.3, wall=('plaster', '#fff0d0'), roof=('tiles', '#ee9478')); W.window(-5.5, 1.2, -6.2, .65, .75, shutters=TE); W.door(-4.4, -6.2, .75, 1.5, TE, arch=True)
sailship(W, 3.0, -24, -.2, 1.2, '#c0705c', CR); fishboat(W, -7.5, -18, -.1, 2.6, '#3f86b8', '#e8604c')
# ── b · vườn ca cao, sân phơi hạt của chú Năm
W.zone('b')
W.paving(-3.3, 3.5, -2.35, -.12, 'paving', '#f4e6cc')
W.room(2.05, -2.0, w=2.9, d=1.75, h=2.0, wall=('planks', '#ffe6bc'), floor=('deck', '#ffffff'), roof=('thatch', '#ffe8b0'), rtype='shed', back_window=[], side=.45, posts='#5a9cb0', beam='#458a9c'); ZN = -3.75+.04
W.sign('Vườn ca cao chú Năm', (-3.05, .98, -1.62), 1.75, .34, post=True, bg='#3f8ea4', edge='#2c6478')
for k, x in enumerate((1.12, 1.86)):   # thùng gỗ ủ hạt, đậy lá chuối
    W.box((x, .32, -3.2), (.66, .56, .56), '#e0ac70', 'wood', 'planks'); [W.box((x, y, -2.915), (.70, .06, .03), '#4a90a8', 'trim') for y in (.14, .50)]; [W.add([ell((x+q*.16, .63, -3.2+.03*q), .22, .025, .24, (0, 20*q, 0))], ('#4fa858', '#8ccc68')[q > 0], 'foliage', res=.4, smooth_=False) for q in (-1, 1)]
W.shelf(2.95, -3.45, .8, 1.55, .32, 4, fill='boxes', col='#e2b480'); cone_hat(W, 1.12, 1.52, ZN, .17); W.picture(1.75, 1.48, ZN, .42, .34, 'fruit'); lampL(W, 2.05, 1.62, -2.7, CO, .36); W.sack(2.55, -2.45, .36); W.sack(2.98, -2.35, .32, col='#f4e0b8')
W.box((2.4, 1.55, ZN+.03), (.05, .5, .03), '#c08c60'); W.add([cap((2.4, 1.3, ZN+.05), (2.4, 1.85, ZN+.05), .012), tube([(2.4, 1.85, ZN+.05), (2.5, 1.92, ZN+.05), (2.56, 1.84, ZN+.05)], .012)], '#5c7c98', res=.3)
W.table(.0, -1.05, 2.3, .74, .50, col='#f0cfa0', leg='#5a9cb0', id='banthu')
hatphoi(-3.05, -.68, 1.35, .60, .34); hatphoi(4.55, -.95, 1.6, .7, .36)
W.add([cap((5.15, .42, -.82), (5.75, 1.25, -1.28), .017)], '#d8a468', 'wood', res=.3); W.box((5.12, .44, -.80), (.30, .05, .05), '#4a90a8', 'trim', rot=(0, 40, 0))   # cào gỗ
def giotrai(x, z, R=.24, h=.24, n=6):   # sọt trái ca cao
    wbasket(W, x, z, R, h, fill=None); [trai((x+.13*math.cos(k*1.05)*(k < 5), W._floor(x, z)+h+.03+.07*(k == 5), z+.11*math.sin(k*1.05)*(k < 5)), .12, .06, MAU[k % 4], (0, k*50, 80)) for k in range(n)]; W.block(x, z, R)
giotrai(-1.62, -1.95); giotrai(3.32, -.62, .22, .22); 
for x, z, s in ((-4.55, -1.75, 1.08), (-1.15, -3.25, 1.12), (-3.1, -3.35, 1.05), (4.55, -2.35, 1.1), (6.1, -1.9, 1.05), (-6.1, -2.3, 1.1)): cacao(x, z, s)
for x, z, s in ((-5.4, -4.6, 1.0), (.4, -5.0, 1.0), (3.2, -5.4, 1.05), (5.6, -4.3, 1.0)): cacao(x, z, s, 3, 30)
palm(W, -4.0, -5.6, 1.15); palm(W, 1.6, -6.2, 1.2); palm(W, 6.9, -5.2, 1.1); None
shr(W, -3.95, -1.35, .3, fl='#fff0f4'); jar(W, 3.72, 0, -1.7, .2, .44, '#4a94a8', '#fff4dc'); W.block(3.72, -1.7, .2)
hen(W, 5.9, -.55, 200, '#e8a868', 1.1)
W.house(-6.2, -7.6, w=3.0, d=2.6, wh=2.0, rh=3.3, axis='x', wall=('plaster', '#fff0d0'), roof=('tiles', '#ee9478')); W.window(-6.8, 1.2, -7.6, .7, .8, shutters=TE)
# ── c · sân khấu bức tường bơ ca cao
W.zone('c')
W.paving(-3.6, 3.6, -3.0, -.12, 'floortile', '#f6ead6')
W.add([cyl((0, 0, -2.0), (0, .13, -2.0), 2.15, 2.1, n=36)], '#fff2dc', 'stone', res=.9); W.add([ring((0, .13, -2.0), 2.1, .04, n=36)], '#e08a5c', 'trim', res=.4); W.clear(-2.15, 2.15, -3.9, .3); W.block(0, -1.45, 1.8, 1.45)
W.mark('san', 0, .13, -1.32)
# phông là tờ giấy gói sô-cô-la khổng lồ mở ra, mép răng cưa
def rang(w, y0, y1, n, t): top = [(-w+2*w*k/(2*n), y1+(t if k % 2 else 0)) for k in range(2*n+1)]; return [(w, y0), (-w, y0)][::-1]+top[::-1]
W.add(extr(rang(1.62, .10, 2.42, 13, .10), .05, (0, 0, -2.62)), '#eef4f8', 'trim', res=.6); W.add(extr(rang(1.50, .10, 2.22, 12, .09), .05, (0, 0, -2.57)), '#3c86a4', 'trim', res=.6)
[W.box((0, y, -2.535), (2.98, .035, .012), '#6cb4c8', 'trim') for y in (2.14, .34)]; dots(W, [(x, y, -2.53) for x in np.linspace(-1.35, 1.35, 10) for y in (2.06,)], .035, '#ffd85a', 'trim')
[W.box((q*1.58, 1.1, -2.72), (.09, 2.1, .09), '#e8c492', 'wood') for q in (-1, 1)]
W.sign('Bơ ca cao', (0, .30, .36), 1.15, .27, bg='#e07a5c', edge='#b4543c', post=True) if False else W.sign('Bơ ca cao', (0, 1.87, -2.50), .95, .21, bg='#e07a5c', edge='#b4543c')
def traito(x, z, s, col, rot):   # trái ca cao khổng lồ trang trí, có khía sâu
    y = .36*s
    def f(u, v): a = u*2*math.pi; t = v*math.pi; rr = np.sin(t)**.8*(1+.09*np.cos(a*8)); h = -np.cos(t); return np.stack([h*.78*s*(1), rr*.36*s*np.cos(a), rr*.36*s*np.sin(a)], 1)
    R_ = rotm(rot); U = np.linspace(0, 1, 33); V = np.linspace(0, 1, 11); P_ = np.concatenate([f(U[:-1], np.full(32, v)) for v in V])@R_.T+np.array([x, y, z]); F_ = [(j*32+i, j*32+(i+1) % 32, (j+1)*32+(i+1) % 32, (j+1)*32+i) for j in range(10) for i in range(32)]; A = None
    W.mesh([tuple(p) for p in P_], F_, lambda P, n: mix(col[0], col[1], ss(n[:, 1]*.5+n[:, 2]*.4+nz3(P, 3)*.25, -.5, .8)), 'trim', smooth_=True); W.add(cap(tuple(np.array([.74*s, 0, 0])@R_.T+np.array([x, y, z])), tuple(np.array([.98*s, .06, 0])@R_.T+np.array([x, y, z])), .05*s), '#8a6656', 'wood', res=.4); W.block(x, z, .6*s, .3*s); W.clear(x-.8*s, x+.8*s, z-.4*s, z+.4*s)
traito(-3.55, -2.35, 1.35, ('#ec8434', '#ffd878'), (0, 28, 12)); traito(3.75, -2.25, 1.25, ('#ec6a54', '#ffb48c'), (0, 150, 10)); traito(5.3, -1.5, .75, ('#a8a030', '#f0e47c'), (0, 20, 0))
for x, c in ((-2.75, ('#f27a6a', '#ffd85a')), (2.75, ('#5a9cc0', '#a8dc8c'))): flagpole(W, x, -2.75, 2.5, c)
bulbline(W, (-2.75, 2.45, -2.75), (-1.62, 2.40, -2.7), 5, .16); bulbline(W, (1.62, 2.40, -2.7), (2.75, 2.45, -2.75), 5, .16)
for q in (-1, 1): W.bench(q*5.0-(.5 if q < 0 else -1.6), -1.2, 1.25, '#4a90b0'); palm(W, q*5.2, -3.6, 1.1); W.tree(q*4.2, -4.4, .95, 'banana'); pt(W, q*4.05, -.5, .2, .32, ('#e8a878', '#4a88a6')[q > 0], fl=('#ffd85a', '#f29eb6')[q > 0]); W.fence(q*4.6 if q > 0 else -7.4, -2.6 if q > 0 else -2.1, q*7.4 if q > 0 else -5.6, -2.6 if q > 0 else -2.1, 'hedge')
shr(W, -4.6, -1.1, .42, fl='#f29eb6'); cacao(-6.4, -3.0, 1.05); cacao(6.3, -3.4, 1.05); gazebo(W, -4.6, -7.2, 1.2, 1.9, '#5f94b8'); W.house(4.6, -7.4, w=3.0, d=2.6, wh=2.0, rh=3.3, wall=('plaster', '#ffe4d0'), roof=('thatch', '#ffe8b0')); W.window(4.0, 1.2, -7.4, .7, .8, shutters=TE); W.door(5.2, -7.4, .75, 1.5, BL); sailship(W, -2.6, -23, -.2, 1.2, '#4a7ca0', '#ffe8c8')
W.zone('all', 0)
for x, z in ((-19.6, -7.5), (-15.4, -9.6), (-8.0, -9.6), (3.6, -10.0), (9.0, -9.4), (17.6, -9.6)): palm(W, x, z, 1.25)
W.orchard(n=5); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
