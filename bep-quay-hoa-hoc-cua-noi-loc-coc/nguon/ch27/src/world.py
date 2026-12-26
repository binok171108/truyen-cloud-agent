import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch27', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=27, path='stones', theme_over=dict(leaf=['#3f8f78', '#62b080', '#9ad07c', '#d0ec94'])); W_init(W)
CR, BL, TE, CO, YE = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c'
r = random.Random(27); WOOD = lambda P, n: mix('#b88050', '#ecc490', ss(n[:, 1]*.6+n[:, 2]*.5, -.5, .9))
OLI = lambda P, n: mix('#6f9c50', '#c4dc8c', ss(n[:, 1]*.6+n[:, 2]*.5-n[:, 0]*.2, -.5, .95))   # xà phòng dầu ô liu
def rr(x0, x1, y0, y1, rt, rb, n=5):   # khung chữ nhật bo góc
    c = [(x1-rb, y0+rb, rb, -90), (x1-rt, y1-rt, rt, 0), (x0+rt, y1-rt, rt, 90), (x0+rb, y0+rb, rb, 180)]
    return [(cx+q*math.cos(math.radians(a+90*k/n)), cy+q*math.sin(math.radians(a+90*k/n))) for cx, cy, q, a in c for k in range(n+1)]
def xe(x, zf, w=2.6, d=1.5):   # xe nhà gỗ đi dã ngoại, thiết kế riêng
    zc = zf-d/2; g = lambda P, n, a, b: mix(a, b, ss(n[:, 1]*.6+n[:, 2]*.6, -.4, .9))
    W.add(extr(rr(-w/2, w/2, .42, 1.12, .02, .22), d, (x, 0, zc)), '#4a98ac', 'trim', res=.9); W.add(extr(rr(-w/2, w/2, 1.12, 2.22, .52, .02, 7), d, (x, 0, zc)), '#fff2d2', 'trim', res=.9)
    W.box((x, 1.13, zf+.012), (w-.02, .07, .03), CO, 'trim'); W.add(extr(rr(-.62, .62, 2.20, 2.34, .10, .02), d*.62, (x+.1, 0, zc)), '#f6d9a4', 'trim', res=.6)
    for q in (-.62, .72): W.add([cyl((x+q, .30, zf-.05), (x+q, .30, zf+.07), .30, n=24)], '#5c6478', 'trim', res=.8); W.add([cyl((x+q, .30, zf+.06), (x+q, .30, zf+.09), .19, n=18)], CR, 'trim', res=.7); W.add([ball((x+q, .30, zf+.10), .055)], CO, res=.4)
    W.door(x+.78, zf, .62, 1.38, CO, y=.52); W.window(x-.42, 1.52, zf, 1.05, .52); W.curtain(x-.42, 1.52, zf+.04, .98, .50, '#f2b84c'); W.flowerbox(x-.42, 1.16, zf+.05, 1.0)
    W.awning(x-.42, 1.98, zf, 1.35, .42, '#f27a6a', '#fffaf0', .16, 8); W.box((x+.78, .20, zf+.24), (.7, .12, .30), '#e2b480', 'wood'); W.box((x+.78, .36, zf+.12), (.7, .12, .22), '#e2b480', 'wood')
    W.add([cap((x-w/2-.42, .46, zc), (x-w/2+.1, .52, zc), .05), cap((x-w/2-.36, 0, zc), (x-w/2-.36, .46, zc), .035)], '#8a9cb0', res=.4); W.add([cap((x+.95, 2.2, zc), (x+.95, 2.62, zc), .055), cyl((x+.95, 2.60, zc), (x+.95, 2.66, zc), .10, .02)], '#8a9cb0', res=.45); W.lantern(x+1.18, 1.75, zf+.1, .09, YE)
    W.block(x, zc, w/2+.08, d/2+.12); W.clear(x-w/2-.4, x+w/2+.1, zf-d, zf+.42)
def bat(x0, x1, zf, zb, h, c0='#4a9ab4', c1='#fff8e4', n=11):   # bạt che sọc căng trên cọc
    y = lambda u, v: h+.42*math.sin(math.pi*min(1, v*1.0))-.16*math.sin(math.pi*u)*(1-math.sin(math.pi*v)*.4); m = 7
    for i in range(n):
        a, b = i/n, (i+1)/n; V_ = [(x0+(x1-x0)*u, y(u, v), zf+(zb-zf)*v) for v in np.linspace(0, 1, m) for u in (a, b)]; F_ = [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(m-1)]; c = c0 if i % 2 == 0 else c1
        W.mesh(V_, F_, c, 'trim', bake=False, smooth_=True, flip_to=(0, 1, 0)); W.mesh([(p, q-.02, s) for p, q, s in V_], F_, mx(c, '#fff0d0', .35), 'trim', bake=False, smooth_=True, flip_to=(0, -1, 0))
        ua = (a+b)/2; W.mesh([(x0+(x1-x0)*a, y(a, 0), zf+.005), (x0+(x1-x0)*b, y(b, 0), zf+.005), (x0+(x1-x0)*b, y(b, 0)-.14, zf+.01), (x0+(x1-x0)*ua, y(ua, 0)-.21, zf+.01), (x0+(x1-x0)*a, y(a, 0)-.14, zf+.01)], [(0, 1, 2, 3, 4)], c, 'trim', bake=False, flip_to=(0, 0, 1))
    for x in (x0, x1):
        for z in (zf, zb): W.cyl((x, 0, z), .045, h+.05, WOOD, prof='trim', res=.45); W.ball((x, h+.08, z), .065, CO, res=.4); W.block(x, z, .08)
        s = -1 if x == x0 else 1; W.add([cap((x, h, zf), (x+s*.42, .02, zf+.12), .010)], '#fff2d8', res=.3) if s > 0 else None
def quay(pr, x, z, col, n=44, prof='trim', y=0, **k):   # tròn xoay nhẹ (lưới của mình)
    m = len(pr); V_ = [(x+q*math.cos(a), y+h, z+q*math.sin(a)) for q, h in pr for a in np.linspace(0, 2*math.pi, n+1)[:-1]]; F_ = [(n*j+i, n*(j+1)+i, n*(j+1)+(i+1) % n, n*j+(i+1) % n) for j in range(m-1) for i in range(n)]; return W.mesh(V_, F_, col, prof, smooth_=True, **k)
def ong(pts, R_, col, n=12, prof='trim'):   # ống uốn (lưới của mình)
    p = np.array(pts, float); T = np.gradient(p, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; S = np.zeros_like(T); s0 = np.array([0, 0, 1.])
    for i in range(len(p)): s0 = s0-T[i]*np.dot(s0, T[i]); s0 /= np.linalg.norm(s0); S[i] = s0
    Bn = np.cross(T, S); V_ = [tuple(p[i]+R_*(S[i]*math.cos(a)+Bn[i]*math.sin(a))) for i in range(len(p)) for a in np.linspace(0, 2*math.pi, n+1)[:-1]]; F_ = [(n*j+i, n*j+(i+1) % n, n*(j+1)+(i+1) % n, n*(j+1)+i) for j in range(len(p)-1) for i in range(n)]; return W.mesh(V_, F_, col, prof, smooth_=True)
def cloths(x0, x1, y, z, L_):   # dây phơi khăn lau chén
    W.add([cap((x0, 0, z), (x0, y+.1, z), .035), cap((x1, 0, z), (x1, y+.1, z), .035)], WOOD, res=.42); W.add([tube([(x0+(x1-x0)*t, y-.10*math.sin(math.pi*t), z) for t in np.linspace(0, 1, 7)], .010)], '#fff2d8', res=.3); W.block(x0, z, .06); W.block(x1, z, .06)
    for t, w, h, c, k in L_:
        x = x0+(x1-x0)*t; yy = y-.10*math.sin(math.pi*t); P0 = [(x-w/2+w*u, yy-h*v, z+.02+.025*math.sin(u*9)*v) for v in (0, .165, .175, .305, .315, .72, 1) for u in np.linspace(0, 1, 6)]; F0 = [(6*j+i, 6*j+i+1, 6*j+i+7, 6*j+i+6) for j in range(6) for i in range(5)]
        W.mesh(P0, F0, lambda P, n, yy=yy, h=h, c=c, k=k: np.where(((yy-P[:, 1] > h*.17) & (yy-P[:, 1] < h*.31))[:, None], hexrgb(k), hexrgb(c)), 'trim', bake=False, smooth_=True, flip_to=(0, 0, 1))
        for q in (-1, 1): W.box((x+q*w*.38, yy, z+.03), (.03, .07, .03), YE, 'prop')
# ── con suối ở xa, chảy dọc phía sau cả ba khu
W.zone('all', 0); W.water(-22, 22, -9.9, -7.9, -.16, .8)
# ── a · bãi cỏ dã ngoại: xe nhà gỗ, bạt sọc, bàn rửa chén
W.zone('a'); W.clear(-2.0, 2.9, -3.2, .0)
xe(-3.55, -1.75); bat(-1.35, 2.35, -.55, -2.95, 2.02); W.paving(-1.55, 2.55, -3.1, -.25, 'fabric', '#f6e2b8'); rug2(W, .5, -.62, 2.9, .50, '#4a9ab4', '#fff2dc', '#f2b84c')
W.box((.42, .085, -2.02), (1.5, .17, .44), '#e2b480', 'wood'); W.deck(-.35, 1.20, -2.28, -1.72, .17); W.table(.5, -1.25, 2.3, .74, .50, col='#f0cfa0', leg='#5a9cb0', id='ban'); W.shelf(-.72, -2.62, .95, 1.10, .32, 3, fill='pots', col='#e2b480'); W.shelf(1.62, -2.62, 1.0, 1.10, .32, 3, fill='jars', col='#e2b480'); potrail(W, -.10, 1.05, 1.50, -2.95, 'plsh'); W.add([cap((-1.35, 1.56, -2.95), (2.35, 1.56, -2.95), .022)], WOOD, res=.42)
W.barrel(.45, -2.55, .24, .56, '#6aa8bc'); wbasket(W, -.98, -1.75, .17, .19) if False else None; vegbasket(W, 2.02, -2.0, 'apple', .17, .17); lampL(W, -.55, 1.92, -1.75, CO, .30); lampL(W, 1.55, 1.92, -1.75, CO, .30); vz(W, -.98, 1.12, -2.62, '#7ab8c8', '#f28aa4', 1.0); W.books(1.40, 1.11, -2.62, 4, .8); stool(W, 2.05, -1.55, CO, .34); W.crate(2.02, -2.62, .36)
W.sign('Bãi cỏ dã ngoại', (.5, 2.14, -.40), 1.7, .32, bg='#458a88', edge='#2f6664'); W.bunting((-2.25, 2.1, -1.65), (-1.35, 2.02, -.55), 4, .12); W.mark('gia', 3.18, .02, -.72)
# bên phải: chăn dã ngoại, đường mòn ra suối, biển nhắc
rug2(W, 5.05, -1.15, 1.9, 1.1, '#f2a08c', '#fff2dc', '#4a94a8'); wbasket(W, 5.55, -1.35, .24, .22); W.add([ell((4.78, .10, -1.2), .20, .10, .13)], lambda P, n: mix('#2f8a50', '#a4dc74', ss(np.sin((P[:, 0]-W.x0)*48), -.1, .5)), res=.6); dish(W, 5.02, .02, -.86, .13); dish(W, 5.42, .02, -.92, .11, '#fff4dc', '#f2b84c')
W.sign('Không xả xà phòng', (5.65, .98, -3.2), 1.7, .34, post=True, bg='#3c80a6', edge='#2a5c7c'); W.mesh([(4.0, .012, -1.9), (4.6, .012, -1.9), (4.3, .012, -7.6), (3.7, .012, -7.6)], [(0, 1, 2, 3)], '#f4dcae', 'stone', 'dirt', flip_to=(0, 1, 0)); W.clear(3.6, 4.7, -7.6, -1.8)
archbridge(W, 3.1, 4.9, -8.9, .9, .5) if False else None; [W.rock(x, z, q) for x, z, q in ((2.4, -7.5, .3), (5.4, -7.45, .36), (6.3, -7.6, .26), (-5.0, -7.5, .3))]; reeds(W, 2.9, -7.9, 7, .8); reeds(W, 5.9, -7.8, 7, .8)
cloths(2.75, 4.35, 1.42, -3.05, ((.17, .40, .56, '#fff6e4', '#f27a6a'), (.50, .42, .50, '#8cc8dc', '#fff6e4'), (.83, .38, .58, '#ffe08a', '#4a94b0')))
W.tree(-6.4, -3.4, 1.15); W.tree(1.2, -5.3, 1.05); W.tree(8.3, -5.4, 1.1); W.tree(-1.6, -5.4, 1.0); pt(W, -1.72, -.35, .19, .28, '#3f86a4', fl='#ffd85a'); shr(W, -5.45, -1.15, .42, fl='#f8c0d0'); W.fence(-7.2, -2.0, -5.6, -2.0, 'log'); logs(W, -5.0, -.75, .6, 2) if False else None; W.bench(-4.6, -.95, 1.1, '#4a90b0')
# ── b · xưởng xà phòng ngày xưa: vạc trên bếp gạch, ống khói tròn, khuôn gỗ, tháp phơi
W.zone('b'); W.paving(-5.3, 5.3, -3.6, -.15, 'floortile', '#f4e8d8')
W.room(.65, -.55, w=4.5, d=2.65, h=2.2, wall=('plaster', '#d9eaf4'), floor=('floortile', '#eef0ec'), roof=('curvedtile', '#ec9074'), rtype='shed', side=.6, posts='#fffaf0', beam='#d8a468', oh=.3); ZB = -3.2+.04
for x in (-.75, .55, 1.85): arch(W, x, ZB+.01, .72, (.92, 1.0), '#9ccde4', CR)
W.picture(1.2, 1.55, ZB, .36, .32, 'flower'); W.clock(-.10, 1.72, ZB, .14, CO)
def banh(x, y, z, ry=0, s=1.0): return box((x, y+.05*s, z), .10*s, .047*s, .05*s, .014*s, (0, ry, 0))
def khoi(x, y, z, tx, tz, a=.10, b=.05, h=.094): return ([(x+tx*a*i-tz*b*j, y+e, z+tz*a*i+tx*b*j) for e in (.002, h) for i, j in ((-1, 1), (1, 1), (1, -1), (-1, -1))], None)
def thap(x, z, R, n, L_, y0=.10, cone=0, col=OLI):   # tháp bánh xà phòng xếp thưa cho gió lùa
    W.add([cyl((x, 0, z), (x, y0-.02, z), R+.17, n=22)], '#d8a468', 'wood', res=.7); q = []
    for k in range(L_):
        Rk = R*(1-cone*k/L_); m = max(4, int(round(n*Rk/R)))
        for i in range(m): a = 2*math.pi*(i+.5*(k % 2))/m; q.append(khoi(x+Rk*math.cos(a), y0+.1*k, z+Rk*math.sin(a), -math.sin(a), math.cos(a)))
    W.mesh(sum((a for a, b in q), []), [tuple(8*i+v for v in f) for i in range(len(q)) for f in ((4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))], col, 'trim'); W.block(x, z, R+.18)
thap(3.62, -.95, .30, 6, 6); [W.add([banh(3.62+.30*math.cos(a), .70, -.95+.30*math.sin(a), math.degrees(math.atan2(-math.cos(a), -math.sin(a))))], OLI, 'trim', res=.5) for a in (4*math.pi/3, 5*math.pi/3)]; W.table(4.74, -.80, 1.24, .40, .36, col='#f0cfa0', leg='#5a9cb0', id='thung'); W.mark('thap', 3.62, .10, -.95)
# trong xưởng: khuôn xà phòng dưới sàn đã rạch ô, kệ bánh, con dấu
W.box((1.95, .10, -2.35), (1.5, .20, .95), '#c89060', 'wood'); W.box((1.95, .185, -2.35), (1.36, .05, .82), '#a4c870', 'trim'); [W.box((1.95+q*.27, .212, -2.35), (.014, .006, .82), '#6f9c50', 'trim') for q in (-2, -1, 0, 1, 2)]; [W.box((1.95, .212, -2.35+q*.2), (1.36, .006, .014), '#6f9c50', 'trim') for q in (-1, 0, 1)]
W.shelf(-1.15, -2.95, .85, .82, .30, 2, fill='boxes', col='#e2b480'); jars(W, -1.42, .84, -2.95, ('#a4c870', '#f2e0a0', '#c8b0e4', '#a4c870')); W.shelf(2.55, -2.98, .6, 1.5, .28, 4, fill='boxes', col='#e2b480') if False else None
potrail(W, -.55, .35, .62, ZB, 'll') if False else None; jug(W, 1.35, .0, -3.0, 1.9, '#5a9cb4'); W.barrel(-.2, -2.85, .22, .52, '#6aa8bc'); lampL(W, -.6, 1.9, -1.7, TE, .32); lampL(W, 1.9, 1.9, -1.7, TE, .32); herbs(W, -.95, 2.05, -.62, '#a98ae0', 1.1); herbs(W, 2.3, 2.05, -.62, '#6fae62', 1.1); W.sack(2.62, -1.95, .34)
W.table(.35, -1.05, 2.3, .74, .54, col='#f0cfa0', leg='#5a9cb0', id='banthu')
W.sign('Nước lã', (-.25, .40, -.645), .74, .17, bg='#e08a4c', edge='#a86034'); W.sign('Có nước rửa chén', (.95, .40, -.645), .98, .17, bg='#3c80a6', edge='#2a5c7c')
W.sign('Xưởng xà phòng', (.65, 2.34, -.10), 1.8, .34, bg='#458a88', edge='#2f6664')
# vạc nấu và ống khói (người lớn làm, sau dây)
BR = lambda P, n: mix('#e09c78', '#ffe0c4', ss(n[:, 2]*.6+n[:, 0]*-.3+nz3(P, 5)*.25, -.6, .8))
W.add([cyl((-3.5, 0, -1.95), (-3.5, .46, -1.95), .80, .76, n=28)], '#f4dcc4', 'stone', 'brick', res=.8); W.add([ring((-3.5, .47, -1.95), .74, .05, n=26)], '#c8d4dc', 'stone', res=.6)
W.add(lathe(curve([(.40, .44), (.62, .56), (.68, .82), (.64, 1.02), (.70, 1.08), (.60, 1.06)], 3), (-3.5, 0, -1.95), n=28), metal('#c87848', '#ffd8ac', '#8a4c38'), res=.8); W.add([cyl((-3.5, .96, -1.95), (-3.5, .985, -1.95), .61, n=26)], '#b8d480', res=.7); W.add([ell((-3.5+q*math.cos(a), .985, -1.95+q*math.sin(a)), s, s*.6, s) for q, a, s in ((.2, .4, .08), (.36, 1.9, .06), (.3, 3.3, .09), (.42, 5.2, .06), (.1, 4.4, .05))], '#e4f0b4', res=.45)
W.add([cap((-3.30, .96, -1.90), (-2.72, 1.82, -1.75), .03)], WOOD, res=.45); W.mesh([(-3.72, .06, -1.13), (-3.28, .06, -1.13)]+[(-3.5+.22*math.cos(a), .18+.16*math.sin(a), -1.13) for a in np.linspace(0, math.pi, 8)], [tuple(range(10))], '#6a4a50', 'trim', flip_to=(0, 0, 1), bake=False); W.add([ell((-3.5+dx, .13, -1.115), .06, .08, .01) for dx in (-.10, 0, .10)], '#ffb84c', 'glow', res=.4); W.block(-3.5, -1.95, .85)
W.add(lathe([(.52, 0), (.46, .5), (.38, 1.6), (.30, 3.0), (.36, 3.02), (.36, 3.16), (.24, 3.16), (0, 3.0)], (-4.62, 0, -3.1), n=22), BR, 'stone', res=.8); [W.add([cyl((-4.62, y, -3.1), (-4.62, y+.14, -3.1), rr_, rr_-.006, n=22)], '#4a94b0', 'stone', res=.7) for y, rr_ in ((1.1, .425), (2.2, .355))]; W.block(-4.62, -3.1, .5)
W.fence(-5.2, -.82, -2.1, -.82, 'rope'); logs(W, -2.35, -2.95, .7, 3); W.sack(-5.25, -1.6, .34, '#e4dcd4'); W.sack(-5.55, -2.15, .32, '#e4dcd4'); jar(W, -2.1, 0, -1.85, .20, .50, '#4a94a8', lid=None)
W.sign('Tro gỗ', (-5.4, .78, -1.28), .72, .20, post=True) ; W.sign('Dầu ô liu', (-2.1, .80, -1.55), .74, .19, bg='#6f9c50', edge='#4c7038') if False else None
# bên phải: giàn phơi, tháp xà phòng cao
thap(4.95, -2.15, .42, 8, 13, cone=.72); thap(5.85, -1.25, .36, 7, 10, cone=.66, col=lambda P, n: mix('#a89c5c', '#eee4b0', ss(n[:, 1]*.6+n[:, 2]*.5, -.5, .95))); W.tree(4.3, -4.6, 1.1); W.tree(-6.4, -3.7, 1.05); W.tree(.4, -5.2, 1.05) ; lemon(W, 6.6, -2.4, 1.0) ; pt(W, 6.1, -.35, .18, .28, '#3f86a4', fl='#f29eb6')
W.house(5.9, -5.0, w=2.6, d=2.4, wh=2.0, rh=3.2, axis='x', wall=('plaster', '#fff0d0'), roof=('curvedtile', '#ec9074')); W.window(5.4, 1.2, -5.0, .7, .75, shutters=BL); W.door(6.5, -5.0, .75, 1.5, TE, arch=True)
# ── c · bồn rửa khổng lồ có vòi nước cong, giá úp đĩa khổng lồ
W.zone('c'); W.add([cyl((0, 0, -1.65), (0, .03, -1.65), 3.0, 2.96, n=44)], '#dff0ee', 'stone', 'floortile', res=.8); W.clear(-3.2, 3.2, -4.7, -.05); ZC = -1.65
quay([(.58, 0), (.58, .46), (0, .46)][::-1], 0, ZC, CR); quay([(1.60, .02), (1.63, .16), (1.62, .28), (1.56, .335), (1.48, .30), (1.45, .16), (1.44, .06)][::-1], 0, ZC, CR); quay([(1.55+.05*math.cos(a), .335+.05*math.sin(a)) for a in np.linspace(0, 2*math.pi, 8)][::-1], 0, ZC, '#4a94b0'); W.block(0, ZC, 1.58)
W.add([ring((0, .20, ZC), 1.03, .40, n=4)], '#ffffff') if False else None
V_ = [(q*math.cos(a), .20, ZC+q*math.sin(a)) for q in (.60, 1.0, 1.47) for a in np.linspace(0, 2*math.pi, 41)[:-1]]; W.mesh(V_, [(40*j+i, 40*j+(i+1) % 40, 40*j+40+(i+1) % 40, 40*j+40+i) for j in range(2) for i in range(40)], lambda P, n: mix('#4fb0dc', '#b4e6f8', ss(nz3(P, 5), -.2, .7)), 'trim', bake=False, flip_to=(0, 1, 0))
W.mark('dia', 0, .62, ZC)
ST = metal('#7fb4c8', '#f4fdff', '#4a7c98'); X = -1.98
W.add([cyl((X, 0, -2.45), (X, .16, -2.45), .36, .32, n=24)], '#4a94b0', 'stone', res=.7); ong([(X, .1, -2.45), (X, .9, -2.45), (X, 1.75, -2.45)]+[(X+.62*(1-math.cos(a)), 1.95+.62*math.sin(a), -2.45+.18*(1-math.cos(a))) for a in np.linspace(0, math.pi/2, 7)]+[(-1.0, 2.57, -2.18), (-.55, 2.55, -1.95)]+[(-.30+.30*math.sin(a), 2.25+.28*math.cos(a), -1.86+.21*math.sin(a)) for a in np.linspace(.2, math.pi/2, 5)]+[(0, 2.10, ZC)], .135, ST); W.add([cyl((0, 2.00, ZC), (0, 2.14, ZC), .175, .15, n=22)], '#4a94b0', 'trim', res=.7); W.add([ring((X, q, -2.45), .15, .04, n=18) for q in (.95, 1.7)], '#f0c45c', 'trim', res=.5); W.block(X, -2.45, .36)
W.add([cap((X, 1.25, -2.40), (X, 1.25, -2.08), .06)], '#f0c45c', res=.45); W.mark('van', X, 1.25, -2.05)
def dia(x, y, z, R, c, yaw=0):   # đĩa khổng lồ dựng đứng
    n = 36; A = np.linspace(0, 2*math.pi, n+1)[:-1]; L_ = ((R, .02), (R, .05), (R*.97, .07), (R*.84, .055), (R*.60, .03), (R*.58, .02))
    V_ = [(x+q*math.cos(a), y+q*math.sin(a), z+d) for q, d in L_ for a in A]; F_ = [(n*k+i, n*k+(i+1) % n, n*(k+1)+(i+1) % n, n*(k+1)+i) for k in range(5) for i in range(n)]+[tuple(n*5+i for i in range(n))]
    W.mesh(V_, F_, lambda P, nn: np.where((np.hypot(P[:, 0]-W.x0-x, P[:, 1]-y) > R*.83)[:, None], hexrgb(c), np.where((np.hypot(P[:, 0]-W.x0-x, P[:, 1]-y) > R*.59)[:, None], hexrgb('#fffdf6'), hexrgb('#eaf3f6'))), 'trim', smooth_=True, flip_to=(0, 0, 1))
for s in (-1, 1):   # giá gỗ úp đĩa phía sau
    x0 = s*3.55; [W.box((x0, y, -3.35+q), (2.5, .09, .09), '#e2b480', 'wood') for y, q in ((.20, .22), (.20, -.22))]; [W.box((x0+e*1.2, .30, -3.35), (.1, .6, .62), '#d8a468', 'wood') for e in (-1, 1)]; [W.add([cap((x0+q, .2, -3.12), (x0+q, .62, -3.12), .035)], '#d8a468', 'wood', res=.42) for q in (-.6, 0, .6)]; W.block(x0, -3.35, 1.3, .35)
    for q, R, c in (((-.72, .72, '#4a94b0'), (.60, .60, '#f27a6a')) if s < 0 else ((-.62, .62, '#f2b84c'), (.62, .74, '#4a94b0'))): dia(x0+q, .22+R, -3.42, R, c)
W.sign('Bồn rửa khổng lồ', (3.55, 1.95, -3.25), 1.7, .32, bg='#458a88', edge='#2f6664') if False else None
W.sign('Bồn rửa khổng lồ', (-4.15, .92, -1.75), 1.6, .32, post=True, bg='#458a88', edge='#2f6664')
W.clay([(box((3.15, .20, -1.75), .42, .20, .26, .06), '#ffe07a'), (box((3.15, .435, -1.75), .42, .055, .26, .04), '#5cae78')], (0, 0, 0), voxel=.03, tris=700); W.block(3.15, -1.75, .45, .3)   # miếng bọt biển khổng lồ làm ghế
W.add([box((4.55, .20, -1.45), .46, .20, .28, .07)], OLI, 'trim', res=.8); W.add([ell((4.55, .41, -1.45), .24, .02, .12)], '#86ac60', res=.5); W.block(4.55, -1.45, .5, .32)
[W.add([ball(p, q)], lambda P, n: mix('#78c4ec', '#f4fcff', ss(n[:, 1]*.6-n[:, 0]*.4+n[:, 2]*.3, .35, .95)), res=.6) for p, q in (((3.0, .60, -1.72), .13), ((3.27, .57, -1.66), .09), ((4.80, .52, -1.40), .12), ((4.30, .48, -1.36), .08), ((3.55, .10, -1.30), .10), ((-4.75, .16, -1.0), .16), ((-4.45, .10, -.85), .10))]
shr(W, -5.9, -1.3, .42, fl='#ffd85a'); pt(W, -2.55, -.45, .19, .30, '#3f86a4', fl='#ffd85a'); pt(W, 2.7, -.40, .19, .30, '#e08a5c', fl='#f29eb6'); W.fence(-7.0, -2.3, -5.2, -2.3, 'hedge'); W.fence(5.3, -2.3, 7.0, -2.3, 'hedge'); W.tree(-5.6, -4.3, 1.1); W.tree(5.7, -4.4, 1.1); W.tree(-1.9, -5.2, 1.0); W.tree(1.9, -5.3, 1.05); W.bench(5.9, -1.1, 1.1, '#4a90b0')
W.zone('all', 0); W.orchard(n=6); forest_dry(W, .7, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
