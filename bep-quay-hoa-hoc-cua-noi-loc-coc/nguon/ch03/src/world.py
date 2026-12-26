import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch03', zones=dict(a=-12.5, b=0, c=12.5), theme='spring', seed=3, path='tiles'); W_init(W)
CR, BL, TE, CO, YE, PK, MI, LI = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#f28ab0', '#bfe8dc', '#c8b4ea'
def candypost(x, z, h, y=0, r=.075, c=PK):   # cột kẹo gậy sọc chéo
    n, m = 10, max(8, int(h/.11)); V_ = [(x+r*math.cos(i*2*math.pi/n), y+h*j/m, z+r*math.sin(i*2*math.pi/n)) for j in range(m+1) for i in range(n)]; F_ = [(j*n+i, j*n+(i+1)%n, (j+1)*n+(i+1)%n, (j+1)*n+i) for j in range(m) for i in range(n)]
    F_ = [f[::-1] for f in F_]; f2 = [f for k, f in enumerate(F_) if ((k//n)+(k%n)) % 5 < 2]; f1 = [f for k, f in enumerate(F_) if ((k//n)+(k%n)) % 5 >= 2]
    W.mesh(V_, f1, CR, 'trim', smooth_=True, bake=False); W.mesh(V_, f2, c, 'trim', smooth_=True, bake=False); W.block(x, z, r+.02)
def lolly(x, y, z, r=.12, L=.3, c=PK, c2='#fffaf0', yaw=0):   # kẹo mút xoắn
    W.add([cap((x, y, z), (x, y+L, z), r*.10)], '#fffaf0', res=.25); cx, cy = x+W.x0, y+L+r*.8
    W.add([cyl((x, cy, z-r*.16), (x, cy, z+r*.16), r, n=22)], c, res=1.0)
    n = 40; V_, F_ = [], []
    for k in range(n+1): t = k/n; a = t*4.6*math.pi; q = r*(.10+.84*t); w = r*.10; V_ += [(x+(q-w)*math.cos(a), cy+(q-w)*math.sin(a), z+r*.17), (x+(q+w)*math.cos(a), cy+(q+w)*math.sin(a), z+r*.17)]
    F_ = [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(n)]; W.mesh(V_, F_, c2, 'trim', flip_to=(0, 0, 1), bake=False)
def candyjar(x, y, z, r=.075, h=.2, cols=(PK, '#fffaf0'), lid='#4a94b0'):   # hũ kẹo sọc to
    n, m = 12, 7; V_ = [(x+r*(1 if 0 < j < m else .86)*math.cos(i*2*math.pi/n), y+h*j/m, z+r*(1 if 0 < j < m else .86)*math.sin(i*2*math.pi/n)) for j in range(m+1) for i in range(n)]
    for q in (0, 1): W.mesh(V_, [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1)%n, j*n+(i+1)%n) for j in range(m) for i in range(n) if ((i+j)//2) % 2 == q], cols[q], 'trim', smooth_=True, bake=False)
    W.add([cyl((x, y+h, z), (x, y+h+.035, z), r*.95), ball((x, y+h+.05, z), r*.26)], lid, res=.42)
def hexc(x, y, z, h, r, c0, c1, lean=(0, 0), prof='prop', n=6, seed=0):   # một mũi pha lê sáu mặt; lean = độ lệch đỉnh (x,z)
    lx, lz = lean; V_ = []; a0 = seed*.7
    for t, q in ((0, .82), (.76, 1.)): V_ += [(x+lx*t+r*q*math.cos(a0+i*2*math.pi/n), y+h*t, z+lz*t+r*q*math.sin(a0+i*2*math.pi/n)) for i in range(n)]
    V_.append((x+lx, y+h, z+lz)); top = 2*n; X0 = W.x0+x
    ob = W.mesh([v for v in V_], [(i, n+i, n+(i+1)%n, (i+1)%n) for i in range(n)]+[(n+i, top, n+(i+1)%n) for i in range(n)], lambda P, k: mix(c0, c1, ss((P[:, 1]-y)/h if h > 0 else (y-P[:, 1])/-h, 0, 1)), prof, bake=prof != 'glow')
    me = ob.data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.split_edges(bm, edges=bm.edges[:]); bm.to_mesh(me); bm.free(); me.update(); P_, N_ = K(V(ob)), K(N(ob))
    W._col(ob, np.clip(mix(c0, c1, ss((P_[:, 1]-y)/h, 0, 1))*(.86+.10*N_[:, 0:1]*-1+.16*np.abs(N_[:, 2:3])+.10*N_[:, 1:2]), 0, 1)); return ob
def cluster(x, z, s=1.0, pal=('#f078b0', '#ffd8ec'), n=6, y=0, seed=0, blk=True):
    r = random.Random(seed+int(x*31)); hexc(x, y-.05, z, .95*s, .17*s, *pal, lean=(r.uniform(-.06, .06), 0), seed=seed)
    for k in range(n): a = k*2*math.pi/n+.4; q = r.uniform(.55, .95); hexc(x+math.cos(a)*.2*s, y-.05, z+math.sin(a)*.14*s, .62*s*q, .11*s*q+.02, *pal, lean=(math.cos(a)*.26*s, math.sin(a)*.18*s), seed=seed+k)
    if blk: W.block(x, z, .26*s); W.clear(x-.3*s, x+.3*s, z-.3*s, z+.3*s)
PKC, BLC, VIC, YEC = ('#ec6ca8', '#ffd6ea'), ('#3f94cc', '#c4f0ff'), ('#8a78d8', '#e4dcff'), ('#f0b04c', '#fff2c0')
# ── a · tiệm kẹo của bà Kẹo Que
W.zone('a')
W.room(-.45, -.4, w=5.3, d=2.75, h=2.25, wall=('clapboard', '#d6eeff'), floor=('floortile', '#fbeef4'), roof=('slate', '#6fb0c4'), back_window=[(-.95, 1.52, .8, .72)], side=.55, ridge='#4a88a6'); ZB = -3.15+.04
for x in (-3.12, 2.22): candypost(x, -.28, 2.12, .05)
W.awning(-.45, 2.20, -.62, 5.1, .7, PK, CR, drop=.26, n=17)
# tường sau: ba kệ hũ kẹo, quầy, bếp nấu đường
for j, y in enumerate((1.18, 1.56, 1.94)):
    W.box((.95, y, ZB+.11), (1.9, .035, .24), '#5a9cb4', 'trim')
    for i in range(8): c = ((PK, CR), ('#5aa8d0', CR), ('#f2b84c', '#fff2c8'), ('#7cc492', CR), ('#b08ad8', '#f4e8ff'))[(i*2+j*3) % 5]; candyjar(.12+i*.237, y+.02, ZB+.12, .068 if (i+j) % 3 else .058, .19 if (i+j) % 2 else .23, c, ('#4a94b0', '#e8a04c', '#e87a9a')[(i+j) % 3])
tilewall(W, -1.0, .96, ZB, 1.75, .24, '#ffffff', '#f8c8dc'); YC = counter(W, .75, -2.84, w=2.5, h=.76, col='#5fa8bc', doors=5, d=.5, sink=False)
YS = counter(W, -1.0, -2.84, w=.9, h=.76, col='#e8a0bc', doors=2, d=.5, sink=False); stove(W, -2.1, -2.8, '#4a8aa6', w=.95, pipe=2.15); hood(W, -2.1, 1.62, ZB, .95, col='#fbe4ee', trim_='#e8709c')
W.add(lathe([(0, 0), (.14, 0), (.22, .10), (.23, .16), (.20, .16), (.19, .1), (0, .05)], (-2.2, .86, -2.74), n=20), COP, res=.7); W.cyl((-2.2, .98, -2.74), .19, .01, '#ffd98a', res=.6); W.add([cap((-2.12, .97, -2.7), (-1.82, 1.28, -2.62), .016)], '#b87c50', res=.3)
W.curtain(-1.4, 1.52, ZB, .8, .72, '#f29eb6'); potrail(W, -2.98, -2.62, 1.6, ZB, 'l') if False else None; W.clock(-2.78, 1.3, ZB, .13, CO); vz(W, -.75, YS, -2.9, '#7ab8c8', '#f28aa4', 1.0); bowl(W, -1.18, YS, -2.76, .12, '#f2b84c', '#fffaf4')
[lolly(-.35+.10*k, YC, -2.8+.05*(k % 2), .062, .17, (PK, '#5aa8d0', '#f2b84c')[k % 3]) for k in range(4)]; board(W, .32, YC, -2.74, .36, .22, 6)
for k, c in enumerate((PK, '#5aa8d0', '#f2b84c', '#8cc26c', '#b08ad8')): W.box((.72+.13*k, YC+.03, -2.74), (.11, .06, .16), c, 'prop', r=.02)
W.box((1.62, YC+.09, -2.8), (.3, .18, .24), '#c8d8e4', 'trim'); W.box((1.62, YC+.21, -2.8), (.34, .04, .28), '#f0c45c', 'trim'); W.add([cap((1.62, YC+.23, -2.8), (1.62, YC+.32, -2.8), .012), ell((1.62, YC+.33, -2.8), .13, .02, .1)], '#e8a04c', res=.4)
W.shelf(2.0, -2.0, .3, .9, .3, 2, fill='none', col='#e2b480') if False else None
W.table(-.35, -1.22, 2.0, .66, .52, col='#fbe8d8', leg='#5a9cb0', id='ban'); rug2(W, -.45, -.72, 3.0, .52, '#f2a0bc', '#fff2dc', '#4a94a8'); lampL(W, -1.1, 1.62, -1.4, '#e8709c', .5); lampL(W, .5, 1.62, -1.4, '#4a94b0', .5)
W.add([ell((-.98, .53, -1.38), .16, .03, .11)], '#fffdf6', res=.5); [W.add([ell((-1.05+.07*k, .565, -1.38+.03*(k % 2)), .032, .024, .024)], (PK, '#5aa8d0', '#f2b84c')[k], res=.4) for k in range(3)]; candyjar(.42, .52, -1.42, .07, .17, (PK, CR)); stool(W, 1.0, -1.55, CO, .36); stool(W, -1.75, -1.75, '#5a86ba', .36)
W.sign('Tiệm kẹo bà Kẹo Que', (.15, 2.50, .10), 2.3, .34, bg='#e8709c', edge='#4a88a6'); [lolly(.15+s*1.5, 2.28, .06, .15, .16, ('#5aa8d0', PK)[s > 0]) for s in (-1, 1)]
W.mark('gia', -2.28, .05, -.62); W.sack(1.72, -2.3, .36); W.sack(1.98, -1.95, .3, '#f4e4c8')
# nhà bên phải với cửa kính bày kẹo
W.house(3.95, -1.7, w=2.7, d=3.0, wh=2.1, rh=3.6, wall=('plaster', '#fbe0ea'), roof=('slate', '#6fb0c4'), ridge='#4a88a6', chimney=(.55, -.4)); W.box((3.95, 1.22, -1.66), (1.9, 1.16, .06), CR, 'trim'); W.box((3.95, 1.22, -1.63), (1.74, 1.0, .03), grad('#7cb8d4', '#d8f0f8', .7, 1.7), 'trim')
W.box((3.95, .60, -1.48), (2.0, .14, .42), '#4a94b0', 'trim'); W.box((3.95, .33, -1.5), (1.86, .42, .34), '#e8a0bc', 'trim'); W.box((3.95, 1.12, -1.56), (1.74, .03, .14), '#5a9cb4', 'trim')
for i in range(6): candyjar(3.24+i*.285, .67, -1.42, .105, .25, ((PK, CR), ('#5aa8d0', CR), ('#f2b84c', '#fff2c8'), ('#7cc492', CR), ('#b08ad8', '#f4e8ff'), ('#f08a5c', CR))[i], ('#4a94b0', '#e8a04c')[i % 2])
[lolly(3.3+i*.33, 1.13, -1.53, .11, .13, (PK, '#5aa8d0', '#f2b84c', '#7cc492', '#b08ad8')[i]) for i in range(5)]; W.awning(3.95, 2.0, -1.66, 2.2, .55, '#5aa8d0', CR, drop=.24, n=9); W.block(3.95, -1.45, 1.0, .25); W.window(3.95, 2.75, -1.7, .5, .5)
[lolly(x, 0, z, r, L, c) for x, z, r, L, c in ((2.62, .0, .26, .62, '#5aa8d0'), (5.62, -.95, .34, .95, PK), (6.15, -1.35, .24, .7, '#f2b84c'), (-3.75, -.75, .32, .85, PK), (-4.3, -1.2, .24, .66, '#7cc492'))]; [W.block(x, z, .08) for x, z in ((2.62, 0), (5.62, -.95), (6.15, -1.35), (-3.75, -.75), (-4.3, -1.2))]
pt(W, -3.35, -.1, .19, .3, '#4a88a6', fl='#ffd85a'); W.fence(-6.8, -1.7, -4.0, -1.7); W.fence(5.6, -2.2, 7.0, -2.2); W.tree(-5.6, -3.0, 1.15); W.tree(-4.3, -4.8, 1.0); W.tree(6.4, -4.0, 1.1); W.bench(-5.3, -1.1, 1.1, '#4a90b0')
W.house(-6.6, -5.6, w=3.0, d=2.6, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#fff0d0'), roof=('tiles', '#ec8a74')); W.window(-6.9, 1.25, -5.6, .7, .8, shutters=TE)
# ── b · gác cửa sổ: phòng áp mái, cửa sổ thật nhìn ra trời
W.zone('b')
X, ZF, D, HW, HK, HR, FY = .15, -.35, 2.7, 2.65, 1.28, 3.45, .10; ZK = ZF-D; WC, WX, WW, WY0, WY1 = '#fff0d4', .55, 1.9, 1.02, 2.22; ZN = ZK+.04
def wall(p, col=WC, d=1): W.mesh([(a, b, ZK) for a, b in p], [tuple(range(len(p)))], col, 'architecture', 'clapboard', flip_to=(0, 0, d))
ytop = lambda x: HR-(HR-HK)*abs(x-X)/HW
wl, wr = WX-WW/2, WX+WW/2; wall([(X-HW, 0), (wl, 0), (wl, ytop(wl)), (X-HW, HK)]); wall([(wr, 0), (X+HW, 0), (X+HW, HK), (wr, ytop(wr))]); wall([(wl, 0), (wr, 0), (wr, WY0), (wl, WY0)]); wall([(wl, WY1), (wr, WY1), (wr, ytop(wr)), (X, HR), (wl, ytop(wl))] if wl < X < wr else [(wl, WY1), (wr, WY1), (wr, ytop(wr)), (wl, ytop(wl))])
for s in (-1, 1): W.mesh([(X+s*HW, 0, ZK), (X+s*HW, 0, ZF-.6), (X+s*HW, HK, ZF-.6), (X+s*HW, HK, ZK)], [(0, 1, 2, 3)], '#cfeaf0', 'architecture', 'clapboard', flip_to=(-s, 0, 0)); W.mesh([(X+s*(HW+.1), 0, ZK), (X+s*(HW+.1), 0, ZF), (X+s*(HW+.1), HK, ZF), (X+s*(HW+.1), HK, ZK)], [(0, 1, 2, 3)], '#cfeaf0', 'architecture', 'clapboard', flip_to=(s, 0, 0)); W.box((X+s*(HW+.05), HK/2, ZF-.02), (.16, HK, .16), BL, 'trim'); W.block(X+s*(HW+.05), (ZK+ZF)/2, .08, D/2)
W._rp = 'roofo'; W._roof(X-HW, X+HW, ZF, ZK, HK, HR, 'z', .30, 'shingle', '#8f9cd8', ridge='#5a6cb0', trimcol=CR); W._rp = 'roof'
for s in (-1, 1): W.mesh([(X, HR-.03, ZF+.26), (X+s*HW, HK-.03, ZF+.26), (X+s*HW, HK-.03, ZK), (X, HR-.03, ZK)], [(0, 1, 2, 3)], '#fbe8cc', 'roofo', 'planks', flip_to=(-s*.6, -1, 0))   # trần gỗ
for z in (ZF+.02, ZF-1.25): [W.box((X+s*HW/2, (HR+HK)/2-.10, z), (.10, .13, math.hypot(HW, HR-HK)) if False else (math.hypot(HW, HR-HK), .13, .10), '#e8c494' if z < ZF else CR, 'trim', rot=(0, 0, -s*math.degrees(math.atan2(HR-HK, HW)))) for s in (-1, 1)]; W.box((X, 2.52, z), (HW*2*(HR-2.52)/(HR-HK), .11, .10), '#e8c494' if z < ZF else CR, 'trim')
W.mesh([(X-HW-.1, FY, ZF+.10), (X+HW+.1, FY, ZF+.10), (X+HW+.1, FY, ZK), (X-HW-.1, FY, ZK)], [(0, 1, 2, 3)], '#ffffff', 'wood', 'deck', flip_to=(0, 1, 0)); W.box((X, FY/2-.01, ZF+.12), (HW*2+.3, FY+.04, .08), '#7ca4c0', 'stone'); W.deck(X-HW, X+HW, ZK, ZF+.1, FY); W.clear(X-HW-.2, X+HW+.2, ZK-.3, ZF+.3); W.block(X, ZK, HW, .1)
# khung cửa sổ và tấm trời phía sau (mặt trời, mặt trăng là đạo cụ quay giữa hai lớp)
CY = (WY0+WY1)/2; W.mesh([(wl-.5, WY0-.5, ZK-.62), (wr+.5, WY0-.5, ZK-.62), (wr+.5, WY1+.5, ZK-.62), (wl-.5, WY1+.5, ZK-.62)], [(0, 1, 2, 3)], grad('#fff0d8', '#8cc8f0', WY0-.1, WY1), 'trim', flip_to=(0, 0, 1), bake=False)
[W.add([ell((x, y, ZK-.56), a, b, .02)], c, 'trim', res=.5, bake=False) for x, y, a, b, c in ((wl+.2, WY0+.02, .42, .20, '#b8e0a0'), (wl+.95, WY0-.02, .55, .22, '#9cd4a4'), (wr-.2, WY0+.03, .5, .24, '#b8e0a0'), (wl+.42, WY0+.80, .17, .06, '#ffffff'), (wl+.52, WY0+.84, .10, .07, '#ffffff'), (wr-.35, WY0+.95, .16, .05, '#ffffff'))]
for c, s in (((WX, WY1+.05, ZK+.03), (WW+.22, .1, .1)), ((WX, WY0-.04, ZK+.09), (WW+.3, .08, .24)), ((wl-.05, CY, ZK+.03), (.1, WY1-WY0+.1, .1)), ((wr+.05, CY, ZK+.03), (.1, WY1-WY0+.1, .1)), ((WX, CY, ZK+.02), (.045, WY1-WY0, .05)), ((WX, WY0+.75, ZK+.02), (WW, .045, .05))): W.box(c, s, BL if s[1] > .2 and s[0] > .06 or s[0] > 1 and s[1] > .07 else CR, 'trim')
W.mark('cuaso', WX, WY0-.10, ZK-.34); W.mark('lich', -.92, 1.52, ZN+.01)
YB = W.table(.62, -1.62, 2.1, .62, .56, col='#fbe4c4', leg='#5a9cb0', id='bangac'); W.mark('bep', -1.32, FY, -1.30)
W.box((-1.32, FY+.20, -1.30), (.86, .40, .62), '#5fa8bc', 'trim', r=.05); W.box((-1.32, FY+.42, -1.30), (.96, .05, .70), '#dfeaf0', 'trim'); W.cyl((-1.32, FY+.445, -1.28), .21, .02, '#5a6c84', res=.7); [W.cyl((-1.60+.19*k, FY+.27, -.985), .035, .001, '#f0c45c', res=.4) for k in range(4)]; [W.add([cyl((-1.60+.19*k, FY+.27, -1.0), (-1.60+.19*k, FY+.27, -.965), .04)], ('#f0c45c', '#fffaf0')[k % 2], res=.45) for k in range(4)]; W.block(-1.32, -1.30, .48, .36); W.mark('bepmat', -1.32, FY+.465, -1.28)
W.mesh([(-1.66, FY+.012, -.62), (-.45, FY+.012, -.62), (-.45, FY+.012, -.70), (-1.66, FY+.012, -.70)], [(0, 1, 2, 3)], '#ffcf3c', 'trim', flip_to=(0, 1, 0), bake=False); [W.cyl((x, FY, -.66), .025, .42, CR, prof='trim', res=.4) for x in (-1.66, -.45)]; W.add(tube([(-1.66+1.21*t, FY+.40-.08*math.sin(math.pi*t), -.66) for t in np.linspace(0, 1, 9)], .016), '#e8604c', res=.35); [W.ball((x, FY+.44, -.66), .042, '#f0c45c', res=.4) for x in (-1.66, -.45)]; W.block(-1.05, -.66, .60, .05)
W.shelf(2.32, -2.72, .78, 1.0, .3, 3, fill='jars', col='#e2b480'); vz(W, 2.2, FY+1.0, -2.75, '#7ab8c8', '#f28aa4', 1.1); W.books(2.5, FY+1.0, -2.75, 4, 1.0); potrail(W, -2.15, -1.2, 1.40, ZN, 'plo') if False else None
W.wallshelf(-1.72, 1.12, ZN, .95, 'jars'); W.picture(-1.55, 1.62, ZN, .34, .30, 'star'); W.shelf(-1.95, -2.85, .8, .82, .26, 2, fill='boxes', col='#e2b480'); W.picture(1.98, 1.62, ZN, .34, .30, 'flower') if False else W.clock(1.92, 1.72, ZN, .15, CO)
rug2(W, .9, -.72, 2.2, .5, '#8ab8e0', '#fff2dc', '#e8709c'); W.basketf = None; wbasket(W, 1.98, -1.55, .17, .2, fill=['#fffaf0', '#f8c8dc', '#bfe4ea']); stool(W, 2.35, -1.75, '#5a86ba', .36); lampL(W, X, 2.05, -1.5, '#e8709c', .5); W.bunting((X-2.2, 1.62, ZF-.05), (X, 2.95, ZF-.02), 6, .18) if False else None
W.add([cyl((X, 2.92, ZF+.10), (X, 2.92, ZF+.16), .20, n=20)], CR, 'trim', res=.8); W.add([cyl((X, 2.92, ZF+.15), (X, 2.92, ZF+.18), .15, n=20)], '#8cc8ec', 'trim', res=.8); W.add([cap((-2.0, 2.0, ZF-1.25), (-.9, 2.0, ZF-1.25), .008)], '#a8794f', res=.3) if False else None
[W.add(tube([(X-.9+.45*k, 2.46, ZF-1.2), (X-.9+.45*k, 2.24-.05*(k % 2), ZF-1.2)], .006)+[ell((X-.9+.45*k, 2.16-.05*(k % 2), ZF-1.2), .035, .07, .035)], (PK, '#f2b84c', '#5aa8d0', '#fffaf0', '#b08ad8')[k], res=.35) for k in range(5) if k != 2]
W.flowerbox(X-HW+.55, .62, ZF+.22, .7) if False else None; W.sign('Gác cửa sổ', (X, 2.50, ZF+.14), 1.45, .32, bg='#5a86ba', edge='#3c6496'); [(lolly(x, 0, z, r, L, c), W.block(x, z, .08)) for x, z, r, L, c in ((3.75, -.9, .28, .74, PK), (4.25, -1.25, .22, .58, '#f2b84c'))]
# hai bên gác: cầu thang, thang dây hoa, nhà láng giềng
W.barrel(3.4, -1.6, .25, .56, '#7ab0c8'); pt(W, 3.25, -.55, .2, .32, '#e8a878', fl='#f29eb6'); W.fence(4.6, -1.7, 7.0, -1.7, 'hedge'); W.fence(-6.8, -1.6, -3.2, -1.6); shr(W, -3.5, -1.1, .42, fl='#f8c0d0'); cat = None
W.add([cap((-3.3+.03*0, 0, -.62), (-2.95, 2.0, -1.0), .03), cap((-3.7, 0, -.75), (-3.35, 2.0, -1.13), .03)]+[cap((-3.3+.35*t, 2.0*t, -.62-.38*t), (-3.7+.35*t, 2.0*t, -.75-.38*t), .022) for t in (.15, .35, .55, .75, .93)], '#e2b480', res=.35); W.block(-3.4, -.8, .28)
W.house(-5.4, -4.2, w=3.0, d=2.8, wh=2.2, rh=3.7, wall=('clapboard', '#cfe6f0'), roof=('tiles', '#f0a07c')); W.window(-6.0, 1.3, -4.2, .7, .8, shutters=BL); W.door(-4.8, -4.2, .8, 1.6, '#e8709c', arch=True)
W.house(5.9, -4.6, w=3.2, d=2.8, wh=2.2, rh=3.7, axis='x', wall=('plaster', '#fbe0ea'), roof=('slate', '#7ab4b8'), ridge='#458a88'); W.window(5.3, 1.3, -4.6, .7, .8, shutters=TE); W.door(6.5, -4.6, .8, 1.6, BL, arch=True)
W.tree(4.9, -4.0, 1.05); W.tree(-3.6, -5.4, 1.1); W.tree(7.2, -3.4, .9); W.bench(5.5, -1.05, 1.15, '#e8a0bc')
# ── c · hang pha lê khổng lồ
W.zone('c')
RX, RY, ZC, DD, TH = 3.0, 3.35, -1.15, 2.1, .42
def dome(o, nu=20, nv=6):   # vòm đá: trong sáng tím lam, ngoài đá xám lam
    V_, F_ = [], []
    for j in range(nv+1):
        for i in range(nu+1):
            a = math.pi*i/nu; ph = j/nv*math.pi/2*.98; k = 1+.05*math.sin(i*2.3+j*1.7)+.04*math.sin(i*5.1-j*2.9); ex, ey = RX+(TH if o else 0), RY+(TH*.75 if o else 0)
            V_.append((ex*k*math.cos(a)*math.cos(ph), max(-.05, ey*k*math.sin(a)*math.cos(ph)), ZC-(DD+(TH if o else 0))*math.sin(ph)))
    n = nu+1; F_ = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(nv) for i in range(nu)]; F_ = F_ if o else [f[::-1] for f in F_]; return V_, F_
def paintd(P, n):   # mỗi mặt đá một sắc: lam, tím, hồng
    m = P.reshape(-1, 4, 3).mean(1).repeat(4, 0); g = np.sin(m[:, 0]*7.3+m[:, 1]*11.1)*.5+.5; c = mix(mix('#6fb0ea', '#b8a4f0', ss(P[:, 1], .3, 2.4)), '#ffb8dc', ss(nz3(m, 1.0, 4), -.1, .7)*.85); return np.clip(c*(.90+.20*g)[:, None], 0, 1)
for o in (0, 1):
    V_, F_ = dome(o, 16, 5); V2 = [V_[i] for f in F_ for i in f]; F2 = [tuple(range(4*k, 4*k+4)) for k in range(len(F_))]; W.mesh(V2, F2, (lambda P, n: mix('#8ca4c8', '#d8dcf0', ss(n[:, 1]+nz3(P, 2)*.3, -.3, .9))) if o else paintd, 'stone' if o else 'trim', bake=not o)
Vi, _ = dome(0, 20, 1); Vo, _ = dome(1, 20, 1); rim = [Vi[i] for i in range(21)]+[Vo[i] for i in range(21)]; W.mesh(rim, [(i, i+1, 22+i, 21+i) for i in range(20)], '#b4c0e4', 'stone', flip_to=(0, 0, 1))
W.paving(-3.3, 3.3, -3.0, -.1, 'floortile', '#e8e4fa'); YP = plinth(W, 0, -1.35, 1.38, .14, '#f4ecff', '#5a9cc0'); W.mark('da', 0, YP, -1.35); W.block(0, -1.35, 1.35)
for i, (a, h, r, pal) in enumerate(tuple((a+da, h*q, r*q, pal) for a, h, r, pal in ((14, .85, .13, PKC), (34, .70, .11, BLC), (52, .95, .14, VIC), (72, .62, .12, PKC), (90, .85, .15, BLC), (109, .62, .11, YEC), (128, .92, .14, PKC), (147, .72, .12, BLC), (166, .85, .13, VIC)) for da, q in ((0, 1.), (5, .66), (-5, .58)))):   # mũi pha lê mọc quanh miệng hang, chĩa ra ngoài
    t = math.radians(a); x, y = (RX+.20)*math.cos(t), (RY+.12)*math.sin(t); d = (math.cos(t), math.sin(t)); V0 = len(W.B); hexr = r
    V_ = []; ax = np.array([d[0], d[1], .25]); ax /= np.linalg.norm(ax); u = np.cross(ax, [0, 0, 1.]); u /= np.linalg.norm(u); w_ = np.cross(ax, u); c = np.array([x, y, ZC+.02])
    for tt, q in ((-.45, .85), (.68, 1.)): V_ += [tuple(c+ax*h*tt+(u*math.cos(k*math.pi/3)+w_*math.sin(k*math.pi/3))*r*q) for k in range(6)]
    V_.append(tuple(c+ax*h)); f = [(k, (k+1) % 6, 6+(k+1) % 6, 6+k) for k in range(6)]+[(6+k, 6+(k+1) % 6, 12) for k in range(6)]; ob = W.mesh([V_[q] for g in f for q in g], [tuple(range(sum(len(z) for z in f[:k]), sum(len(z) for z in f[:k+1]))) for k in range(len(f))], '#ffffff', 'prop')
    bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free(); ob.data.update(); cw = c+np.array([W.x0, 0, 0]); P_, N_ = K(V(ob)), K(N(ob)); W._col(ob, np.clip(mix(pal[0], pal[1], ss((P_-cw)@ax/h, -.1, 1))*(.88+.14*np.abs(N_[:, 2:3])+.08*N_[:, 1:2]), 0, 1))
for k, (x, y, h, r, pal) in enumerate(((-1.7, 2.62, -.62, .10, PKC), (-1.35, 2.85, -.85, .12, VIC), (-.98, 3.0, -.5, .09, BLC), (1.0, 3.0, -.55, .10, PKC), (1.38, 2.84, -.9, .13, BLC), (1.75, 2.6, -.55, .10, YEC))): hexc(x, y+.22, -1.75, h-.2, r, pal[0], pal[1], seed=k)   # nhũ pha lê rủ
for x, z, s, pal in ((-2.35, -1.75, 1.15, PKC), (2.35, -1.75, 1.2, BLC), (-1.72, -2.45, 1.35, BLC), (1.72, -2.45, 1.3, PKC), (0, -2.85, 1.6, VIC), (-2.72, -.95, .62, YEC), (2.72, -.95, .62, VIC)): cluster(x, z, s, pal, seed=int(x*7)+9)
for x, z, s, pal in ((-4.35, -1.25, .85, VIC), (4.35, -1.25, .85, PKC), (-5.3, -2.0, 1.1, BLC), (5.4, -2.1, 1.15, YEC), (-3.75, -2.6, 1.0, PKC), (3.8, -2.7, 1.0, BLC), (-6.4, -1.2, .6, PKC), (6.5, -1.3, .7, VIC)): cluster(x, z, s, pal, 5, seed=int(x*5)+31)
W.sign('Hang pha lê', (-3.75, .92, -.70), 1.35, .34, post=True, bg='#7a78c8', edge='#4a5ca0')
# xe gòong chở pha lê, đèn, ghế
W.box((4.0, .34, -.62), (.86, .34, .52), '#4a88a6', 'trim'); W.box((4.0, .52, -.62), (.94, .06, .60), '#f0c45c', 'trim'); [W.add([cyl((4.0+a*.27, .12, -.62+b*.27), (4.0+a*.27, .12, -.62+b*.32), .12)], '#5c6d86', res=.5) for a in (-1, 1) for b in (-1, 1)]; [hexc(3.72+.14*k, .48, -.66+.08*(k % 2), .34-.05*(k % 3), .07, *(PKC, BLC, YEC, VIC, PKC)[k], lean=(.05*(k-2), 0), seed=k) for k in range(5)]; W.block(4.0, -.62, .48, .34); W.box((4.0, .02, -.42), (2.6, .04, .05), '#8ca0b8', 'trim'); W.box((4.0, .02, -.82), (2.6, .04, .05), '#8ca0b8', 'trim')
W.lamp(-4.75, -.75, 1.5, '#4a78a0'); W.lamp(3.35, -.30, 1.5, '#4a78a0') if False else None; W.lamp(5.55, -.55, 1.5, '#4a78a0'); W.bench(-5.3, -.95, 1.2, '#4a90b0')
for x, z, h, r, c, c2 in ((-1.38, -2.05, .62, .10, PKC, '#ffc4e4'), (1.40, -2.05, .60, .10, BLC, '#b4f0ff'), (-2.02, -1.45, .46, .08, BLC, '#b4f0ff'), (2.05, -1.42, .46, .08, YEC, '#ffeaa8'), (-.62, -2.75, .8, .11, YEC, '#ffeaa8'), (.66, -2.75, .8, .11, PKC, '#ffc4e4')): hexc(x, 0, z, h, r, c[0], c[1]); hexc(x, 0, z, h*1.02, r*1.03, c2, '#ffffff', prof='glow')
W.rock(-3.0, -.55, .22, '#d4d8ec'); W.rock(3.1, -.60, .2, '#d4d8ec'); W.rock(-4.7, -2.7, .5, '#ccd4ec'); W.rock(4.8, -3.0, .55, '#ccd4ec'); W.fence(-7.2, -2.7, -5.9, -2.7, 'rail'); W.fence(6.0, -2.7, 7.2, -2.7, 'rail')
W.tree(-5.4, -3.9, 1.05); W.tree(5.6, -4.1, 1.05); W.tree(-7.4, -4.0, 1.0); W.tree(7.6, -3.9, 1.0)
W.zone('all', 0); W.orchard(n=6); forest_dry(W, .75, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
