import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch30', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=30, path='cobble', theme_over=dict(density=.8, leaf=['#2a7a60', '#4aa468', '#84c864', '#c0e484'], grass=['#c0ec70', '#84d058', '#52ac50', '#348a50'], flowers=dict(blue=1, daisy=1, lavender=.6))); W_init(W)
CR, BL, TE, RE, YE = '#fffaf0', '#3c80a6', '#2f8f9c', '#e8604c', '#ffc84a'
R0, R1, M0, M1 = '#7c90a4', '#c4d0d4', '#2f8a54', '#b4e468'
def dareu(P, n, k=.35): c = mix(R0, R1, ss(n[:, 1]*.5+n[:, 2]*.4+nz3(P, 4)*.5, -.6, .8)); g = ss(n[:, 1]*.9+nz3(P, 3.1, 5)*.75, k, k+.25); return mix(c, mix(M0, M1, ss(n[:, 1]+nz3(P, 11)*.4, -.1, 1)), g)
def vungnuoc(x, z, rx, rz): W.add([ell((x, .008, z), rx, .012, rz)], lambda P, n: mix('#8cc8e4', '#e4f6fc', ss(nz3(P*np.array([1, 1, 3]), 3), -.3, .6)), 'trim', res=.7); W.clear(x-rx, x+rx, z-rz, z+rz)   # vũng nước mưa
def tuongda(x0, x1, z, h, d=.45, rows=4, seed=1, block=True):   # tường đá xếp phủ rêu
    r = random.Random(seed); pr = []
    for j in range(rows):
        x = x0+(.16 if j % 2 else 0); hh = h/rows
        while x < x1-.12:
            w = min(r.uniform(.42, .74), x1-x+.04); pr.append(box((x+w/2, hh*(j+.5), z+r.uniform(-.04, .04)), w/2*.985, hh/2*.99, d/2*r.uniform(.9, 1.06), .075, (r.uniform(-3, 3), r.uniform(-4, 4), r.uniform(-2, 2)))); x += w
    W.add(pr, lambda P, n: dareu(P, n, .42), 'stone', res=.36); W.clear(x0-.1, x1+.1, z-d/2-.1, z+d/2+.1); block and W.block((x0+x1)/2, z, (x1-x0)/2, d/2+.04)
def tham(x, y, z, w=.5, d=.22, h=.09, n=46): W.add([ell((x, y, z), w/2, h*.75, d/2)], lambda P, m: mix(M0, M1, ss(m[:, 1]+nz3(P, 14)*.5, -.1, 1)), 'foliage', res=.4); blades(W, x, z, n, h*1.5, w*.42, '#3c9c58', '#d4f484', .009, .3, y=y+h*.35)   # thảm rêu
def hat(L, r=.017): [W.add([ell((x, y, z), r, r*1.1, r)], lambda P, n: mix('#6cc0e4', '#ffffff', ss(n[:, 1]*.7-n[:, 0]*.4+n[:, 2]*.4, -.1, .85)), 'trim', res=.3) for x, y, z in L]   # giọt nước đọng
def phuthuy(x, z, y=0, s=.26, c='#ec6a58'):   # ô xòe phơi sau mưa
    W.add([lathe([(0, .30*s*2), (.55*s*2, .14*s*2), (.98*s*2, -.16*s*2), (.94*s*2, -.17*s*2), (.5*s*2, .10*s*2), (0, .26*s*2)], (0, 0, 0), n=16)], lambda P, n: np.where((np.floor((np.arctan2(P[:, 2]-z, P[:, 0]-W.x0-x)/PI2+.5)*8) % 2 == 0)[:, None], hexrgb(c), hexrgb('#fff4de')), 'trim', at=(x, y+.34, z), res=.6)
# ── a · hiên sau nhà Doozie: bàn soi kính, màn tròn, thùng hứng nước mưa
W.zone('a')
xetin(W, 3.95, -1.15, flip=-1)
W.house(-5.1, -3.5, 3.0, 2.0, 2.0, 3.35, wall=('plaster', '#a4d8e8'), roof=('curvedtile', '#f8a88c'), curve_=.3); W.window(-5.0, 1.15, -3.47, .8, .85, shutters='#3f93a8')
XR = -.35; W.room(XR, -1.55, w=4.3, d=2.3, h=2.1, wall=('stonewall', '#eef2ea'), floor=('paving', '#e8e0d0'), roof=('shingle', '#6cb4b8'), rtype='shed', posts='#f6f0e2', beam='#e8b878', rh=2.75, oh=.45, back_window=[(-1.45, 1.25, .8, .8), (1.45, 1.25, .8, .8)], side=.5); ZB = -3.85+.04
W.sign('Hiên Soi Kính', (XR, 2.40, -1.04), 1.7, .34, bg=BL, edge='#28587c')
W.table(XR+1.25, -2.35, 1.15, .58, .52, id='ban', col='#e0b078', leg=TE); W.shelf(XR-1.55, -3.42, .9, 1.3, .3, 3, col='#c89a62', fill='jars'); vz(W, XR+1.65, .53, -2.45, '#5aa8c0', '#f0705c'); W.chair(XR+.25, -3.05, 14, col='#5a9cb4'); W.picture(XR, 1.22, ZB, .5, .42, 'flower')
W.mark('hv', XR+1.12, .53, -2.28); W.mark('man', XR+.05, 1.30, -1.98); W.box((XR+.05, 2.03, -1.98), (1.0, .04, .04), '#9a6c48', 'wood')
W.barrel(2.12, -1.15, .27, .66, '#5a9cb4'); W.add([cyl((2.12, .655, -1.15), (2.12, .672, -1.15), .235, n=16)], '#a8dcf0', 'trim', res=.6); W.add([cyl((1.75, 1.98, -1.18), (2.10, 1.52, -1.15), .040, n=8)], '#c8d068', 'trim', res=.5); W.mark('mang', 2.12, 1.48, -1.14)
phuthuy(-1.62, -2.42, .02, .25); W.block(-1.62, -2.42, .48); [W.add([cap((-2.15+q, .05, -1.22), (-2.13+q, .24, -1.22), .062, .068), cap((-2.15+q, .05, -1.22), (-2.13+q, .05, -1.10), .062, .058)], c, res=.5) for q, c in ((0, YE), (.17, YE), (.42, RE), (.57, RE))]   # ô phơi, ủng đi mưa
W.mark('gia', -3.40, .012, -.66); W.clear(-4.1, -2.8, -1.2, -.1); vungnuoc(-1.9, 1.05, .42, .13); vungnuoc(2.75, 1.12, .34, .11)
duongxi(W, -4.55, -1.5, .55); duongxi(W, -2.75, -2.1, .5); lato(W, -4.75, -.85, .7); duongxi(W, 2.75, -2.3, .55); W.pot(XR-2.3, -1.45, .15, .26, '#d98a5c', '#4cae5c', '#8cb4f0'); W.shrub(-3.4, -2.3, .5, '#2f8a5c', '#9cdc70', '#8cb4f0'); W.shrub(5.6, -2.2, .5, '#2f8a5c', '#9cdc70', '#b8a4f0')
W.tree(-6.6, -2.6, 1.0, 'round'); W.tree(3.3, -4.9, 1.0, 'birch'); W.tree(5.2, -4.0, .95, 'round'); dacum(W, -6.0, -.9, .38, '#c4d0d4', 3)
# ── b · tường đá đầy rêu
W.zone('b')
tuongda(-3.9, 4.0, -2.75, 1.30, .5, 4, 3); tuongda(-5.3, -3.95, -2.45, .85, .45, 3, 5); tuongda(4.05, 5.5, -2.45, .8, .45, 3, 6)
for x, w in ((-3.2, .8), (-1.95, .9), (-.75, 1.0), (.55, .9), (1.75, 1.0), (3.0, .9)): tham(x, 1.28, -2.72, w, .42, .10, 60)
for x, y in ((-3.4, .98), (-1.05, .66), (.35, .98), (2.55, .66), (3.3, .98), (1.5, .33)): tham(x, y, -2.47, .42, .16, .07, 26)
for x, z, s in ((-3.75, -2.2, .5), (.15, -2.35, .34), (3.35, -2.2, .5), (4.9, -1.75, .5), (-5.0, -1.7, .55)): duongxi(W, x, z, s)
duongxi(W, 2.25, -2.62, .36, 1.32); duongxi(W, -1.3, -2.66, .34, 1.32); duongxi(W, 1.05, -2.46, .24, .66)
hat([(-.95+.13*k, 1.42-.02*(k % 2), -2.50) for k in range(5)]+[(1.4+.14*k, 1.42-.02*(k % 2), -2.50) for k in range(5)]+[(-1.15+.1*k, .60, -2.38) for k in range(3)], .020)
# mái che nhỏ: rêu bên dưới không dính mưa
W.box((-2.35, 1.02, -2.10), (1.35, .05, .78), '#5aa8b0', 'roof', 'shingle', rot=(16, 0, 0)); [W.cyl((-2.35+q*.6, 0, -1.76), .035, .92, '#9a6c48', prof='wood', res=.4) for q in (-1, 1)]; W.add([box((-2.35, .23, -2.05), .62, .22, .30, .07)], lambda P, n: dareu(P, n, .95), 'stone', res=.5); W.mark('khohan', -2.35, .455, -2.0); W.block(-2.35, -2.02, .68, .36)
# bàn đá: kính hiển vi, đĩa, màn tròn
W.add([box((1.05, .50, -1.72), .98, .05, .34, .04)], lambda P, n: dareu(P, n, 1.5), 'stone', res=.6); W.add([box((1.05+q*.68, .22, -1.72), .13, .24, .24, .05) for q in (-1, 1)], lambda P, n: dareu(P, n, .9), 'stone', res=.45); W.block(1.05, -1.72, .98, .36); W.clear(0, 2.1, -2.1, -1.3); Y = .552
W.mark('hvb', 1.62, Y, -1.74); W.mark('dia', 1.12, Y, -1.62); W.mark('nhum', .42, Y, -1.60); W.mark('ong', .74, Y+.02, -1.60); W.mark('manb', -.42, 1.02, -1.66); W.add([ell((.42, Y+.006, -1.60), .12, .008, .085)], '#8cc46c', 'foliage', res=.5); W.add([box((.74, Y+.012, -1.60), .035, .014, .03, .008)], '#9a6c48', res=.4)
[W.cyl((-.42+q*.52, 0, -1.74), .03, 1.72, '#9a6c48', prof='wood', res=.4) for q in (-1, 1)]; W.box((-.42, 1.70, -1.74), (1.16, .05, .05), '#9a6c48', 'wood'); W.block(-.42, -1.72, .58, .14); W.clear(-1.0, .15, -1.9, -1.4)
# hũ mật Vẹt đặt để dụ gấu
W.add([lathe(curve([(.10, 0), (.15, .10), (.13, .22), (.10, .25), (.115, .28), (0, .28)], 4), (3.15, 1.40, -2.62), n=14)], '#e09a4c', res=.6); W.add([ell((3.15, 1.665, -2.62), .105, .035, .105)], YE, res=.5); W.sign('Mời gấu!', (3.72, 1.62, -2.60), .62, .27, bg='#fff4dc', fg='#c8483a', edge='#e0a45c')
W.sign('Nhìn thật gần nhé', (-4.55, .72, -1.15), 1.3, .30, bg=TE, edge='#1f5a6c', post=True)
W.add([ell((2.02, 1.44, -2.60), .085, .080, .055)], lambda P, n: mix('#c8784c', '#ffe0a8', ss(np.sin(np.hypot(P[:, 0]-W.zones['b']-2.02, P[:, 1]-1.44)*110), -.3, .5)), res=.6); W.add([cap((1.92, 1.375, -2.60), (2.17, 1.375, -2.60), .026, .020), cap((2.16, 1.38, -2.60), (2.205, 1.45, -2.60), .020, .016), rod((2.20, 1.45, -2.59), (2.225, 1.51, -2.57), .005), rod((2.20, 1.45, -2.61), (2.235, 1.50, -2.63), .005)], '#f0d8a8', res=.4)   # ốc sên
vungnuoc(-3.1, 1.08, .4, .12); vungnuoc(2.9, 1.10, .45, .13); W.rock(4.35, -1.15, .24, '#c4d0d4'); W.rock(-4.0, -.95, .0 or .18, '#c4d0d4')
W.tree(-4.7, -4.0, 1.0, 'round'); W.tree(4.6, -4.3, 1.0, 'birch'); W.tree(-1.6, -5.0, .9, 'birch'); W.tree(5.75, -4.5, 1.1, 'round'); W.shrub(5.2, -1.2, .4, '#2f8a5c', '#9cdc70', '#8cb4f0'); W.bush(1.4, -4.4, .5)
# ── c · thế giới rêu tưởng tượng (to bằng hạt cát)
W.zone('c'); W.sea(-5.6, 40, ('#7cb48c', '#a4d49c', '#5a9484'))
def kinhlup(x, z=.55, R=1.55):   # cổng kính lúp khổng lồ: chui qua là tưởng tượng mình bé xíu
    ya = math.radians(24); u = np.array([math.sin(ya), 0, math.cos(ya)]); c = np.array([x, R*.86, z]); n = 26; T_ = np.linspace(0, PI2, n+1); p = lambda t, q=R: tuple(c+u*q*.9*math.cos(t)+np.array([0, q*math.sin(t), 0]))
    W.add([cap(p(T_[k]), p(T_[k+1]), .105) for k in range(n)], lambda P, m: mix('#b8783c', '#ffdc8c', ss(m[:, 1]*.6+m[:, 0]*-.4, -.6, .9)), 'trim', res=.3); W.add([cap(p(T_[k], R*.93), p(T_[k+1], R*.93), .035) for k in range(n)], '#fffaf0', 'trim', res=.24)
    f = [p(t, R*.95) for t in T_[:-1]]; W.mesh(f+[tuple(c)], [(k, (k+1) % n, n) for k in range(n)]+[((k+1) % n, k, n) for k in range(n)], lambda P, m: mix('#d8f8ff', '#fffdf4', ss(nz3(P, 1.4), -.4, .5)), 'clear', bake=False)
    a = c+u*R*.9*math.cos(-.55)+np.array([0, R*math.sin(-.55), 0]); W.add([cyl(tuple(a), tuple(a+u*.16+np.array([0, -.06, 0])), .10, .10, n=12)], '#ffe6a0', 'trim', res=.5); W.add([cap(tuple(a+u*.16+np.array([0, -.06, 0])), tuple(a+u*1.5+np.array([0, -.42, 0])), .13, .17)], lambda P, m: mix('#8a4a34', '#e8784c', ss(m[:, 1], -.4, .9)), 'trim', res=.6)
kinhlup(-5.35)
def reucay(x, z, H=3.6, s=1.0, c=('#1f7a5c', '#5cc468', '#d8f88c'), gap=.20, bake=None, y=-.05, nghieng=0.0):   # thân rêu cao như cây, lá mỏng ôm quanh thân như vảy
    r = W.rs; V_, F_ = [], []; m = int(H/gap/s); nx = lambda t: x+nghieng*t*t*H
    for k in range(m*2+3):
        t = min(1, k/(m*2)); yy = y+.12+t*H; a = k*2.4+r.uniform(-.2, .2); L = s*(.62-.24*t); leaf(V_, F_, (nx(t), yy, z), a, L, L*.23, .62, .22, 3, .62)
    W.add(rods([(nx(t), y+t*H, z) for t in np.linspace(0, 1, 6)], .055*s, m=6), '#5c8c4c', 'foliage', res=.4)
    W._two(V_, F_, lambda P, n: mix(mix(c[0], c[1], ss(np.hypot(P[:, 0]-W.zones['c']-x-nghieng*((P[:, 1]-y)/H)**2*H, P[:, 2]-z)/s, .04, .40)), c[2], ss(np.hypot(P[:, 0]-W.zones['c']-x-nghieng*((P[:, 1]-y)/H)**2*H, P[:, 2]-z)/s+nz3(P, 5)*.12, .28, .66))); z > -4.2 and W.block(x, z, .16*s)
def bogia(x, z, H=3.3, dx=.5, col='#e8743c'):   # cuống mang nang bào tử, trông như chiếc đèn lồng
    q = [(x+dx*t*t, -.05+H*(t-.10*t**6), z) for t in np.linspace(0, 1, 9)]; W.add(rods(q, .028, m=6), lambda P, n: mix('#8a3c34', '#f0905c', ss(n[:, 0]+n[:, 1]*.3, -.7, .8)), 'trim', res=.4); e = q[-1]
    W.add([ell((e[0]+.07, e[1]-.02, z), .13, .27, .13, (0, 0, -24))], lambda P, n: mix(col, '#ffd88c', ss(n[:, 1]*.4-n[:, 0]*.5+n[:, 2]*.4, -.6, .9)), 'trim', res=.6); W.add([lathe([(.115, 0), (.09, .10), (.012, .27), (0, .28)], (0, 0, 0), n=12)], '#8cc45c', 'trim', at=(e[0]+.17, e[1]+.12, z), res=.5)
def giotto(x, y, z, r): X = W.x0+x; W.add([ell((x, y+r*.94, z), r, r*.94, r)], lambda P, n: (lambda k: mix(mix(k, '#e8fff8', ss(-n[:, 1]+n[:, 0]*.3, .45, .95)*.75), '#ffffff', ss(-np.hypot(n[:, 0]+.40, n[:, 1]-.50), -.24, -.17)))(mix('#3c9cc0', '#c4f0f4', ss(n[:, 2]+n[:, 1]*.15, .15, .95))), 'trim', res=.95 if r > .5 else .55, bake=False)   # giọt nước to như nhà
def catda(x, z, s=.6, col=('#c8844c', '#ffe4ac')): W.add([box((0, .5*s, 0), .52*s, .46*s, .40*s, .10*s, (6, 20, 12)), box((.25*s, .42*s, .1*s), .38*s, .40*s, .34*s, .10*s, (14, -30, -20))], lambda P, n: mix(mix(col[0], col[1], ss(n[:, 1]*.7+n[:, 2]*.5+nz3(P, 3)*.2, -.6, .9)), '#ffffff', ss(n[:, 1]*.7-n[:, 0]*.5, .75, .95)*.6), 'stone', at=(x, -.04, z), yaw=W.rs.uniform(0, 90), res=.6); W.block(x, z, .62*s, .5*s)   # hạt cát to như tảng đá
# bệ: một chiếc lá rêu nằm ngang
ZC = -1.80
def labe():
    nu, nv = 41, 13; V_, F_ = [], []
    for i in range(nu):
        u = -1+2*i/(nu-1); w = .92*(1-abs(u)**2.6)**.8*(1-.18*u)+.004
        for j in range(nv): v = -1+2*j/(nv-1); V_.append((u*2.15, .30+.16*abs(u)**2.5+(.05 if v > 0 else .13)*v*v-.03*(abs(v) < .1), ZC+v*w))
    F_ = [(i*nv+j, i*nv+j+1, (i+1)*nv+j+1, (i+1)*nv+j) for i in range(nu-1) for j in range(nv-1)]; X = W.x0
    W._two(V_, F_, lambda P, n: mix(mix(mix('#3f9c5c', '#8cd468', ss(np.abs(P[:, 2]-ZC), .05, .75)), '#e4fca0', np.maximum(ss(-np.abs(P[:, 2]-ZC), -.07, -.02), ss(np.abs(P[:, 2]-ZC)/(.92*(1-np.clip(np.abs((P[:, 0]-X)/2.15), 0, .999)**2.6)**.8*(1-.18*(P[:, 0]-X)/2.15)+.004), .90, .99))), '#2f8454', ss(np.sin((P[:, 0]-X)*22+np.abs(P[:, 2]-ZC)*16), .7, 1)*.35))
labe(); W.add([ell((0, -.06, ZC), 1.75, .36, .62)], lambda P, n: mix('#3c7c6c', '#8cc488', ss(n[:, 1]+nz3(P, 5)*.4, -.2, 1)), 'stone', res=.8); W.block(0, ZC, 2.0, .88); W.mark('be', 0, .30, ZC)
# phông lá rêu sẫm sau bạn gấu nước
def laphong(x, z, H, w, ng, c0='#17645f', c1='#3f9f84'):   # lá rêu đứng khổng lồ, gân giữa sáng
    n = 9; V_, F_ = [], []; X = W.x0
    for i in range(n+1):
        t = i/n; k = w*math.sin(math.pi*min(1, .16+.84*t))**.8; cx, cy = x+ng*t*t*H*.5, -.1+t*H
        V_ += [(cx-k, cy, z+.14*(1-t)+.10), (cx-k*.5, cy, z+.02), (cx, cy, z-.05), (cx+k*.5, cy, z+.02), (cx+k, cy, z+.14*(1-t)+.10)]
    F_ = [(5*i+j, 5*i+j+1, 5*i+j+6, 5*i+j+5) for i in range(n) for j in range(4)]
    W._two(V_, F_, lambda P, m: mix(mix(c0, c1, ss(P[:, 1]/H+nz3(P, 3)*.15, .25, 1.05)), '#8cd8a0', ss(-np.abs(P[:, 0]-X-x-ng*.5*H*np.clip((P[:, 1]+.1)/H, 0, 1)**2), -.05, -.01)*.7))
for x, H, w, ng in ((-1.75, 2.2, .46, -.42), (-.95, 2.65, .52, -.20), (0, 2.85, .56, 0), (.95, 2.65, .52, .20), (1.75, 2.2, .46, .42)): laphong(x, -3.35+.12*(abs(x) > .9), H, w, ng)
for x, z, H, s, g in ((-3.55, -2.35, 4.3, 1.25, -.04), (3.7, -2.55, 4.5, 1.3, .04), (-5.2, -3.4, 4.6, 1.3, .03), (5.6, -3.2, 4.6, 1.3, -.03), (-2.65, -4.2, 3.6, 1.1, .05), (2.75, -4.3, 3.5, 1.1, -.05), (7.6, -2.4, 4.4, 1.3, 0)): reucay(x, z, H, s, nghieng=g)
for x, z, H, q in ((-4.5, 1.35, .75, .5), (4.6, 1.4, .8, .5), (-3.75, -.95, .8, .5), (4.35, -.75, .75, .48), (2.55, -1.6, 1.0, .55), (-2.45, -1.75, .95, .5)): reucay(x, z, H, q, ('#2a8a5c', '#74d064', '#ecfca4'), .24)
bogia(-2.75, -2.75, 3.15, -.45); bogia(2.85, -3.1, 3.35, .45, '#f0913c'); bogia(4.75, -2.1, 2.6, .35)
giotto(-4.35, -.05, -1.55, .72); giotto(4.95, -.05, -1.45, .62); giotto(-1.9, 2.05, -4.6, .42); giotto(3.05, -.03, -1.75, .30); giotto(7.6, -.1, -4.6, 1.5); giotto(1.55, .42, -1.45, .085); giotto(-1.62, .40, -1.42, .07)
catda(-3.1, -1.35, .42); catda(6.1, -1.2, .75, ('#8c9cb8', '#f0f4ff')); catda(-5.9, -1.3, .6, ('#b88ca0', '#ffe8e4')); catda(-3.0, 1.55, .26); catda(4.1, 1.5, .28, ('#8c9cb8', '#f0f4ff'))
for p0, p1, h in (((-4.9, 1.6, -4.0), (-1.5, 2.6, -5.0), .7), ((1.9, 2.9, -5.0), (5.4, 1.9, -4.0), .8), ((2.2, .3, -3.2), (4.3, 1.5, -3.5), .5)): W.add(rods([tuple(np.array(p0)*(1-t)+np.array(p1)*t+np.array([0, h*math.sin(math.pi*t), 0])) for t in np.linspace(0, 1, 9)], .020, m=5), '#f8fff4', 'trim', res=.4, bake=False)   # sợi mốc
W.sign('Thế giới tưởng tượng', (3.35, 1.34, -1.0), 1.55, .34, bg=TE, edge='#1f5a6c', post=True); W.mark('nhom', -2.55, .0, -.62)
def nenreu(z, n, H, c0, c1, x0=-9, x1=30):   # rừng rêu xa mờ: thân mảnh, lá nhọn cong lên hai bên
    r = random.Random(int(-z*3)); zs, W.zn = W.zn, 'all'; V_, F_ = [], []
    for k in range(n):
        x = x0+(x1-x0)*(k+r.uniform(.15, .85))/n; h = H*r.uniform(.72, 1.1); b = len(V_); V_ += [(x-.09, -.5, z), (x+.09, -.5, z), (x+.04, h, z), (x-.04, h, z)]; F_.append((b, b+1, b+2, b+3)); m = int(h/.24)
        for j in range(m):
            t = j/m; sg = 1 if j % 2 else -1; L = .95*(1-.55*t)*r.uniform(.85, 1.1); y = h*(.05+.93*t); b = len(V_); V_ += [(x, y-.05, z+.02), (x+sg*L*.45, y+L*.10, z+.05), (x+sg*L*.95, y+L*.62, z+.05), (x+sg*L*.40, y+L*.40, z+.05)]; F_.append((b, b+1, b+2, b+3) if sg > 0 else (b+3, b+2, b+1, b))
    W.mesh(V_, F_, lambda P, m: mix(c0, c1, ss(P[:, 1]/H+nz3(P, 2.4)*.25, .0, 1.05)), 'distant', flip_to=(0, 0, 1), bake=False); W.zn = zs
nenreu(-7.2, 17, 4.4, '#3f9484', '#94d8a8', -4.6, 15.5); nenreu(-11.5, 20, 6.2, '#74b8a8', '#b8e8c8', -4.2, 22)
# ── chung
W.zone('all', 0)
def cauvong(cx, cy, z, R, w=.34):   # cầu vồng sau mưa
    for k, c in enumerate(('#f8a8a0', '#fcd0a0', '#fcf0b0', '#b8e8b8', '#a8d4f4', '#c8bcf0')):
        T_ = np.linspace(.46, math.pi-.46, 31); r0, r1 = R-k*w, R-(k+1)*w; V_ = [(cx+math.cos(t)*q, cy+math.sin(t)*q, z-.01*k) for t in T_ for q in (r0, r1)]; W.mesh(V_, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(30)], c, 'distant', flip_to=(0, 0, 1), bake=False)
cauvong(-10.8, -1.2, -18, 8.6, .32)
for x in (-6.7, -6.0): duongxi(W, x, -1.3, .5)
W.orchard(n=6); forest_dry(W, .7); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
