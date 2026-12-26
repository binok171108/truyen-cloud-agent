import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch06', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=6, path='cobble'); W_init(W)
CR, BL, TE, CO, YE = '#fffaf0', '#3c80a6', '#458a88', '#f0846c', '#f2b84c'
CRUST = lambda P, n: mix('#c4783c', '#ffd890', ss(n[:, 1]+nz3(P, 22)*.35, -.3, .95))
def loaf(x, y, z, k='tron', s=1.0, yaw=0):   # bánh mì: tròn, dài, gối
    if k == 'tron': p, c = [ell((0, .062*s, 0), .115*s, .075*s, .10*s)], [cap((-.05*s, .135*s, .02*s*q), (.05*s, .135*s, .02*s*q), .007*s) for q in (-1, 1.6)]
    elif k == 'dai': p, c = [cap((-.20*s, .042*s, 0), (.20*s, .042*s, 0), .044*s)], [cap(((q*.1-.02)*s, .084*s, -.018*s), ((q*.1+.02)*s, .084*s, .018*s), .007*s) for q in (-1, 0, 1)]
    else: p, c = [ell((q*.07*s, .06*s, 0), .062*s, .07*s, .075*s) for q in (-1, 0, 1)], []
    W.add(p, CRUST, at=(x, y, z), yaw=yaw, res=.42)
    if c: W.add(c, '#ffeec4', at=(x, y, z), yaw=yaw, res=.25)
def baguettes(x, y, z, n=5, h=.5): [W.add([cap((x+dx, y, z+dz), (x+dx*1.7, y+h*(1-.06*(k % 3)), z+dz*1.5), .034)], CRUST, res=.4) for k, (dx, dz) in enumerate([(-.07, 0), (.0, -.05), (.07, .01), (-.02, .06), (.05, .07)][:n])]
def sheaf(x, z, h=.9, y=None, tie=CO):   # bó lúa mì
    y = W._floor(x, z) if y is None else y; r = random.Random(int(abs(x*97)+abs(z*31)))
    W.add(lathe([(h*.23, 0), (h*.12, h*.42), (h*.22, h*.72), (h*.18, h*.82), (0, h*.84)], (x, y, z), n=12), lambda P, n: mix('#d49a3c', '#ffe290', ss(np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-x-W.x0*0)*14)*.5+nz3(P, 9)*.4, -.6, .8)), res=.4)
    V_, F_ = [], []
    for q, m in ((.20, 9), (.10, 6)):
        for k in range(m):   # bông lúa: khối tám mặt thuôn dài
            a = k*6.283/m+q*9; c = np.array([x+math.cos(a)*q*h, y+h*(.90+.09*r.random()), z+math.sin(a)*q*h]); d = np.array([math.cos(a)*.34, 1, math.sin(a)*.34])*h*.13; e = h*.05; b = len(V_)
            V_ += [tuple(c+d), tuple(c-d), tuple(c+[e, 0, 0]), tuple(c+[0, 0, e]), tuple(c-[e, 0, 0]), tuple(c-[0, 0, e])]; F_ += [(b, b+3, b+2), (b, b+4, b+3), (b, b+5, b+4), (b, b+2, b+5), (b+1, b+2, b+3), (b+1, b+3, b+4), (b+1, b+4, b+5), (b+1, b+5, b+2)]
    W.mesh(V_, F_, lambda P, n: mix('#e0a440', '#fff0a8', ss(n[:, 1]+nz3(P, 20)*.4, -.4, .9)), 'foliage', bake=False)
    W.add([ring((x, y+h*.42, z), h*.125, h*.03, n=12)], tie, res=.18); W.clear(x-h*.25, x+h*.25, z-h*.25, z+h*.25)
def beams(xs, ys, z, x0, x1, y0, y1, col='#4a8aa6'):   # khung gỗ xanh trên tường vữa
    [W.box((x, (y0+y1)/2, z), (.085, y1-y0, .05), col, 'trim') for x in xs]; [W.box(((x0+x1)/2, y, z), (x1-x0, .085, .05), col, 'trim') for y in ys]
# ── a · tiệm bánh bác Tơ lúc rạng sáng
W.zone('a')
W.room(.75, -.4, w=5.6, d=2.7, h=2.3, wall=('plaster', '#ffeadb'), floor=('floortile', '#e6eef2'), roof=('slate', '#7fa8cc'), rtype='gable', rh=3.75, back_window=[(-1.85, 1.42, 1.15, .95)], side=.5, posts='#4a8aa6', beam='#3c80a6', ridge='#5a84a8'); ZB = -3.1+.04
beams((-1.95, -.42, .68, 1.78, 3.45), (2.22,), ZB, -2.0, 3.5, .05, 2.25); W.box((-1.1, .86, ZB), (1.5, .07, .05), '#4a8aa6', 'trim')
YC = counter(W, -1.15, -2.82, w=1.45, h=.72, col='#5fa8bc', doors=3, d=.46, sink=False); W.curtain(-1.1, 1.42, ZB, 1.15, .85, CO)
mixbowl(W, -1.55, YC, -2.76); jars(W, -1.2, YC, -2.94, cols=('#fff4dc', '#f2b84c', '#fff4dc')); W.add([cyl((-.66, YC, -2.78), (-.66, YC+.05, -2.78), .10, .07), cyl((-.66, YC+.05, -2.78), (-.66, YC+.16, -2.78), .022), box((-.66, YC+.17, -2.78), .15, .012, .02, .005)], '#3c80a6', res=.45); [W.add([lathe([(0, 0), (.05, .008), (.075, .035), (.066, .035), (0, .014)], (-.66+s*.13, YC+.185, -2.78))], '#f0c45c', res=.4) for s in (-1, 1)]   # cân
# kệ bánh ở giữa, lò gạch bên phải
W.shelf(1.23, -2.9, .98, 1.86, .30, 4, fill='none', col='#e8c08c')
for r_, y in enumerate((.52, .97, 1.42)):
    for i in range(3): loaf(.93+.30*i, y+.0, -2.86, ('tron', 'goi', 'tron')[r_], 1.12, 8*(i-1))
[loaf(.93+.30*i, .07, -2.86, 'goi', 1.1) for i in range(3)]; loaf(1.05, 1.89, -2.9, 'dai', 1.0, 8); loaf(1.35, 1.89, -2.88, 'dai', 1.0, -10)
brickoven(W, 2.62, -1.98, 1.5, '#f2d2c0'); W.mark('lo', 2.62, .80, -1.98)
W.add([cap((1.72, .05, -2.5), (1.66, 1.6, -2.94), .018)], '#c8925c', 'wood', res=.35); W.add([ell((1.66, 1.68, -2.95), .11, .15, .012)], '#e8c08c', res=.45)   # xẻng gỗ
for x in (1.86, 3.38): W.cyl((x, .05, -1.72), .028, .42, CO, prof='trim', res=.35)
W.add([cap((1.86, .43, -1.72), (3.38, .43, -1.72), .014)], '#fffaf0', res=.3); W.mesh([(1.8, .058, -1.60), (3.46, .058, -1.60), (3.46, .058, -1.67), (1.8, .058, -1.67)], [(0, 1, 2, 3)], '#f0604c', 'trim', flip_to=(0, 1, 0))   # vạch an toàn trước lò
W.table(.75, -1.25, 2.1, .76, .52, col='#f6dcb0', leg='#4a94b0', id='ban'); W.add([ell((.78, .522, -1.18), .50, .004, .24)], '#fffdf6', res=.5)
W.box((.04, .16, -1.96), (.66, .22, .52), '#5fa8bc', 'wood'); W.box((.04, .275, -1.96), (.70, .03, .56), '#f0cfa0', 'wood'); W.deck(-.30, .38, -2.24, -1.68, .29)   # bục cho Cốm đứng nhào bột
rug2(W, .55, -.66, 2.6, .36, '#6ab0c8', '#fff2dc', '#3c80a6'); lampL(W, -.1, 1.78, -1.4, YE, .36); lampL(W, 1.7, 1.78, -1.4, YE, .36); hangpot(W, -2.0, 1.74, -.2, '#f29eb6'); hangpot(W, 3.5, 1.74, -.2, '#ffd85a')
W.picture(3.12, 1.82, ZB, .42, .34, 'hill'); garlic(W, -.42, 1.98, ZB+.06, 4) if False else None; W.sack(-.32, -2.72, .40, col='#fbf4e4'); W.sack(.38, -2.78, .34, col='#fbf4e4'); W.sign('Bột', (-.32, .28, -2.50), .20, .13, bg=BL, edge='#2f6c88')
[W.add(extr([(0, 0), (.20, 0), (.10, .15)], .01, (-.36+.0*k, 1.62-.0*k, ZB))) if False else None for k in range(1)]
W.sign('Tiệm bánh bác Tơ', (.75, 2.52, .06), 2.1, .36, bg='#3f8ca8', edge='#2f6c88'); W.mark('gia', -1.32, .05, -.66); W.bunting((-2.0, 2.14, -.3), (3.5, 2.14, -.3), 15, .17)
# phố nhỏ hai bên
fach(W, -4.6, -2.5, w=2.7, d=2.8, wh=2.0, rh=3.6, wall='#e4eef6', beam='#5a7c98', roof=('tiles', '#ec8a74'), sh=CO, door=.0, bays=4); W.lamp(-2.75, -.85, 1.7, BL); pt(W, -2.4, -.55, .19, .3, '#3f86a4', fl='#f27a90') if False else None
W.bench(-3.75, -1.5, 1.0, '#4a90b0'); pt(W, -5.95, -1.2, .2, .32, '#e8a878', fl='#ffd85a'); sheaf(-6.5, -1.6, .85); sheaf(-6.95, -1.25, .7, tie=BL)
fach(W, 6.0, -3.0, w=3.0, d=2.8, wh=2.0, rh=3.7, wall='#fff0d0', beam='#4a7c98', roof=('tiles', '#e88a74'), axis='x', sh=TE, door=.6, bays=4)
W.table(4.55, -1.45, 1.0, .5, .5, col='#f0cfa0', leg='#4a94b0'); W.awning(4.55, 1.55, -1.0, 1.25, .6, CO, CR, drop=.18, n=7); [W.cyl((4.55+s*.56, 0, -1.55), .03, 1.55, CR, prof='trim', res=.3) for s in (-1, 1)]; wbasket(W, 4.55, -1.48, .15, .16, y=.5); baguettes(4.55, .54, -1.48, 5, .34); loaf(4.22, .5, -1.4, 'tron', .95); loaf(4.9, .5, -1.4, 'goi', .95)
bike(W, 5.95, 0, -1.55, 1.0, '#3c80a6', 6, 0, '#d8a868'); logs(W, 3.95, -2.45, .8, 3); W.lamp(3.85, -.72, 1.7, BL); W.fence(6.6, -1.3, 7.4, -1.3)
W.tree(-7.4, -3.4, 1.05); W.tree(3.6, -5.6, 1.15); W.tree(-1.9, -5.4, 1.1)
# ── b · cối xay gió giữa đồng lúa mì
W.zone('b')
W.room(.2, -.9, w=4.8, d=2.1, h=1.92, wall=('plaster', '#e2f0ea'), floor=('deck', '#ffffff'), roof=('planks', '#e8c494'), rtype='flat', back_window=[(.75, 1.25, .8, .68)], side=.5, posts='#4a8aa6', beam='#3c80a6', oh=.3); ZN = -3.0+.04
TX, TZ = .2, -2.35
W.add(lathe([(1.12, 2.1), (.98, 2.55), (.74, 3.62), (.70, 3.7), (0, 3.7)], (TX, 0, TZ), n=24), '#fff4e2', 'architecture', 'plaster', res=.7); W.add([ring((TX, 2.2, TZ), 1.11, .05, n=24), ring((TX, 3.66, TZ), .74, .05, n=24)], '#3c80a6', 'trim', res=.4); W.add(ell((TX, 3.72, TZ), .80, .62, .80), '#4f94b0', 'roof', res=.6)
for y, zz in ((2.75, TZ+.93), (3.3, TZ+.81)): W.box((TX, y, zz), (.26, .30, .1), '#fffaf0', 'trim'); W.box((TX, y, zz+.03), (.18, .22, .08), '#7fc0e0', 'trim')
W.add(cyl((TX, 3.78, TZ+.5), (TX, 3.78, -1.12), .085), '#a87454', 'wood', res=.4); W.mark('canh', TX, 3.78, -1.08)
W.box((TX, 2.46, -.56), (5.0, .05, .05), CR, 'trim'); [W.box((TX-2.45+.35*k, 2.30, -.56), (.04, .32, .04), CR, 'trim') for k in range(15)]   # lan can tầng trên
# thớt đá và phễu ở bên trái, có rào chắn
W.add([cyl((-1.3, .05, -2.15), (-1.3, .34, -2.15), .60, .56, n=24)], '#c8925c', 'wood', res=.7); W.add([cyl((-1.3, .34, -2.15), (-1.3, .52, -2.15), .50, .50, n=26)], '#c4ccd8', 'stone', res=.7); W.mark('thot', -1.3, .52, -2.15); W.block(-1.3, -2.1, .62, .6)
W.add([box((-1.3+a*.50, .98, -2.15+b*.42), .03, .62, .03, .01) for a in (-1, 1) for b in (-1, 1)], '#b07c58', 'wood', res=.35); W.mesh([(-1.3+a*.42, 1.42, -2.15+b*.36) for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))]+[(-1.3+a*.10, 1.08, -2.15+b*.09) for a, b in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(0, 4, 5, 1), (1, 5, 6, 2), (3, 2, 6, 7), (0, 3, 7, 4)], '#e8c08c', 'wood', 'planks'); W.box((-1.3, 1.38, -2.15), (.80, .03, .66), '#f4c860', 'prop')   # phễu đầy lúa mì
W.add([lathe([(0, 0), (.16, 0), (.20, .16), (.17, .16), (0, .08)], (-.62, .05, -1.72))], '#d8a868', res=.6); W.add([ell((-.62, .20, -1.72), .165, .07, .165)], '#fffdf6', res=.5); W.add([box((-.80, .40, -1.95), .20, .025, .07, .01, (0, -40, -24))], '#c8925c', 'wood', res=.4)
W.fence(-2.1, -1.22, -.45, -1.22, 'rope')
W.table(1.0, -1.12, 1.75, .66, .54, col='#f6dcb0', leg='#4a94b0', id='banthu'); W.shelf(2.1, -2.82, .78, 1.35, .28, 3, fill='boxes', col='#e8c08c'); W.curtain(.95, 1.25, ZN, .8, .68, YE)
for x, z, y in ((-.18, -2.65, None), (.18, -2.72, None), (0, -2.7, .40)): W.sack(x, z, .42 if y is None else .34, y=y, col='#fbf4e4')
W.clock(1.62, 1.6, ZN, .13, CO); W.picture(-.05, 1.45, ZN, .46, .36, 'hill'); lampL(W, 1.0, 1.5, -1.7, CO, .3); potrail(W, -2.0, -1.55, 1.7, ZN, 'ls') if False else None; cone_hat(W, 2.42, 1.62, ZN, .15); rug2(W, 1.0, -.62, 1.9, .3, '#f2a08c', '#fff2dc', '#4a94a8') if False else None
W.sign('Cối xay gió chú Lộng', (.2, 2.02, -.50), 2.2, .30)
W.fence(-3.9, -.62, -2.45, -.62, 'picket'); W.fence(3.6, -1.0, 6.4, -1.0, 'picket')
wheat(W, -7.4, -2.9, -6.6, -1.5, rows=8, step=.24, h=.72); wheat(W, 3.3, 7.4, -6.8, -1.6, rows=8, step=.24, h=.72); wheat(W, -2.8, 3.2, -5.6, -4.0, rows=3, step=.27, h=.75)
horse(W, -4.55, -.72, 0, 8, .92) if False else None; sheaf(-3.15, -.98, .82); sheaf(-6.0, -.8, .9, tie=BL); sheaf(-6.55, -1.0, .75); sheaf(3.35, -.52, .7) if False else None; bale(W, 5.6, -.62, s=.55, col='#ffe29a', strap='#c8963c') if False else None
sheaf(-4.55, -.95, .85); sheaf(-5.05, -.75, .7, tie=BL)
W.box((4.6, .34, -.62), (1.0, .10, .52), '#4a94b0', 'wood'); [W.box((4.6, .50, -.62+s*.25), (1.0, .22, .04), '#5fa8bc', 'wood') for s in (-1, 1)]; [W.add([ring((4.6+dx, .19, -.62+.31), .17, .03, axis='z', n=16)], '#a87454', res=.4) for dx in (-.3, .3)]; [W.sack(4.35+.36*k, -.62, .36, y=.38, col='#fbf4e4') for k in range(2)]; W.block(4.6, -.62, .55, .3); W.clear(4.0, 5.2, -1.0, -.25)   # xe chở bột
W.tree(7.6, -5.0, 1.1); W.tree(-7.9, -5.4, 1.1); washstand(W, 3.15, -1.65)
# ── c · sân lúa mì: cục bột khổng lồ
W.zone('c')
W.paving(-3.1, 3.1, -3.0, -.1, 'paving', '#e6eef0'); YP = plinth(W, 0, -1.55, 1.34, h=.16, c0='#fff4e0', c1='#3c80a6'); W.add([lathe([(1.02, 0), (1.18, .16), (1.13, .20), (1.05, .17), (.94, .04), (0, .04)], (0, YP, -1.55), n=30)], lambda P, n: mix('#a4683c', '#f0c88c', ss(np.sin(P[:, 1]*75)*.4+n[:, 1]*.5+n[:, 2]*.3, -.5, .8)), 'trim', res=.8); W.mark('bot', 0, YP+.05, -1.55)
W.add([cyl((-1.86, 0, -.95), (-1.86, .40, -.95), .13, .11)], '#fff4e0', 'stone', res=.6); W.add([cyl((-1.86, .40, -.95), (-1.86, .45, -.95), .36, .36, n=24)], '#5fa8bc', 'trim', res=.7); W.mark('khayduong', -1.86, .45, -.95); W.block(-1.86, -.95, .34)
W.add([cyl((1.80, 0, -1.1), (1.80, .14, -1.1), .30, .27, n=22)], '#fff4e0', 'stone', res=.7); W.mark('nhietke', 1.80, .14, -1.1); W.block(1.80, -1.1, .3)
for y, t, b, e in ((1.50, 'Nóng quá', '#e8745c', '#b85a4c'), (1.10, 'Vừa ấm', '#5cae6a', '#3f8a54'), (.66, 'Lạnh quá', '#5a9cd0', '#3c7cac')): W.sign(t, (2.34, y, -1.12), .60, .19, bg=b, edge=e)
W.cyl((2.34, 0, -1.2), .035, 1.62, '#fffaf0', prof='trim', res=.35)
for s in (-1, 1): sheaf(s*2.55, -2.75, 2.35, y=0, tie=(CO, BL)[s > 0]); W.block(s*2.55, -2.75, .5); flagpole(W, s*3.35, -2.2, 2.3, (('#f27a6a', '#ffd85a') if s < 0 else ('#5a9cc0', '#a8dc8c')))
W.bunting((-2.4, 2.0, -2.5), (2.4, 2.0, -2.5), 14, .16)
def pin(x, z, L=1.3, r=.17, yaw=0): W.add([cap((-L/2, r, 0), (L/2, r, 0), r)], '#f0cfa0', 'wood', at=(x, .02, z), yaw=yaw, res=.6); W.add([cap((s*(L/2+.12), r, 0), (s*(L/2+.40), r, 0), .06) for s in (-1, 1)], BL, 'trim', at=(x, .02, z), yaw=yaw, res=.45); W.block(x, z, L/2+.35, r); W.clear(x-L/2-.4, x+L/2+.4, z-r-.05, z+r+.1)
pin(-4.55, -1.0, yaw=6); pin(4.6, -1.0, yaw=-6)   # cây cán bột khổng lồ làm ghế ngồi
W.house(-5.4, -4.2, w=2.9, d=2.8, wh=2.1, rh=3.8, wall=('clapboard', '#fff0d8'), roof=('tiles', '#e88a74'), corner='#5a9cb4'); W.window(-6.1, 1.3, -4.2, .6, .75, shutters=BL); W.window(-4.7, 1.3, -4.2, .6, .75, shutters=BL); W.door(-5.4, -4.2, .7, 1.5, BL); fach(W, 5.6, -4.3, w=3.2, d=2.8, wh=2.1, rh=3.7, wall='#e4eef6', beam='#8a6a5c', roof=('slate', '#7fa8cc'), axis='x', sh=CO, door=.6, bays=4)
wheat(W, -3.6, 3.6, -7.0, -3.9, rows=4, step=.29, h=.85); [pt(W, s*3.3, -.55, .2, .32, '#3f86a4', fl=('#f27a90', '#ffd85a')[s > 0]) for s in (-1, 1)]; sheaf(-6.7, -1.4, .85); sheaf(6.8, -1.4, .85, tie=BL); W.fence(-6.3, -2.0, -3.8, -2.0, 'picket'); W.fence(3.8, -2.0, 6.3, -2.0, 'picket')
W.tree(-7.6, -3.4, 1.1); W.tree(7.8, -3.4, 1.1)
W.zone('all', 0); W.orchard(n=4); forest_dry(W, .6, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
