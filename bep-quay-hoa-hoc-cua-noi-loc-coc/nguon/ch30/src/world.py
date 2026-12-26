import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch30', zones=dict(a=-12.5, b=0, c=12.5), theme='autumn', seed=30, path='cobble', theme_over=dict(leaf=['#94608e', '#e88858', '#f8b452', '#ffe28e'])); W_init(W)
CR, BL, TE, CO, YE = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c'
BRI = lambda P, n: mix('#c8603c', mix('#f29a54', '#ffeabc', ss(n[:, 1]*.55+n[:, 2]*.45, .35, 1.0)), ss(n[:, 1]+n[:, 2]*.8, -.7, .4))   # đồng sáng
DUL = lambda P, n: mix('#4c3230', mix('#8a5c4a', '#b88a6c', ss(n[:, 1]*.55+n[:, 2]*.45, .4, 1.0)), ss(n[:, 1]+n[:, 2]*.8, -.7, .4))      # đồng xỉn
def mamtreo(x, y, z, R, dull=False, ring_=True):   # mâm đồng treo tường, mặt tròn quay ra
    c = DUL if dull else BRI; n = 20; L_ = ((0, .022), (.48, .022), (.52, .026), (.60, .026), (.64, .020), (.93, .020)); V_ = [(x+R*q*math.cos(2*math.pi*i/n), y+R*q*math.sin(2*math.pi*i/n), z+h) for q, h in L_ for i in range(n)]
    def cf(P, nn): d = np.hypot(P[:, 0]-(W.x0+x if abs(P[0, 0]-W.x0-x) < 3 and W.x0 else x), P[:, 1]-y)/R; g = c(P, np.stack([nn[:, 0], (P[:, 1]-y)/R*.8, .75+0*d], 1)); return np.where(((d > .5) & (d < .62))[:, None], g*.80, g)
    W.mesh(V_, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(L_)-1) for i in range(n)], cf, 'prop', smooth_=True, flip_to=(0, 0, 1), bake=False)
    W.add([hoop((x, y, z+.03), R*.95, R*.07, 'z', n, 5)], c, bake=False)
def noid(x, y, z, r=.15, dull=False, lid=True):   # nồi đồng nhỏ
    c = DUL if dull else BRI; W.add(lathe([(0, 0), (r*.55, 0), (r*.88, r*.25), (r, r*.65), (r*.94, r*.95), (r*.82, r*1.15), (r*.86, r*1.25), (0, r*1.2)], (x, y, z), n=16), c, res=.8 if r < .3 else 1)
    if lid: W.add([ell((x, y+r*1.25, z), r*.86, r*.28, r*.86)], c, res=.4 if r < .3 else .6); dots(W, [(x, y+r*1.58, z)], r*.16, '#f0b64c')
    W.add([hoop((x+s*r*1.02, y+r*.95, z), r*.2, r*.055, 'z', 8, 4) for s in (-1, 1)], '#f0b64c')
def nai(x, y, z, s=1.0, col=('#4f9c44', '#a8d860')):   # nải chuối xanh
    W.add([cap((x+math.sin(a)*.03*s, y, z), (x+math.sin(a)*.17*s, y-.10*s, z+math.cos(a)*.10*s), .024*s, .017*s) for a in np.linspace(-1.35, 1.35, 6)]+[cap((x+math.sin(a)*.03*s, y, z+.02*s), (x+math.sin(a)*.13*s, y-.15*s, z+.13*s), .024*s, .016*s) for a in np.linspace(-1.1, 1.1, 4)], lambda P, n: mix(col[0], col[1], ss(n[:, 1]+n[:, 2]*.4, -.4, 1)), res=.5); W.add([cap((x, y-.01*s, z), (x, y+.09*s, z-.01), .024*s)], '#7a8c4a', res=.4)
def hong(L_, s=.075):   # quả hồng chín trên cây
    W.add([ell(p, s, s*.82, s) for p in L_], lambda P, n: mix('#e85c2c', '#ffb050', ss(n[:, 1]+n[:, 2]*.4, -.3, 1)), res=.42)
# ── a · sân gạch có bình phong gương tròn; nhà vàng cửa xanh; hiên bếp mái ngói
W.zone('a')
W.paving(-5.6, 6.4, -3.9, -.1, 'floortile', '#ffe6c4')
XM, ZM, YM, RM = -1.55, -1.02, .74, .60
def binhphong():
    x0, x1, h = XM-1.42, XM+1.42, 1.52; n = 40; V, F = [], []; uv = []
    for i in range(n):
        a = 2*math.pi*i/n; c, s = math.cos(a), math.sin(a); V.append((XM+RM*c, YM+RM*s, ZM)); t = min((1.42/abs(c)) if abs(c) > 1e-6 else 9, ((h-YM) if s > 0 else YM)/abs(s) if abs(s) > 1e-6 else 9); V.append((XM+t*c, YM+t*s, ZM))
    for i in range(n): k = (i+1) % n; F.append((2*i, 2*i+1, 2*k+1, 2*k))
    for sx in (-1, 1):   # góc vuông
        for y in (0, h):
            b = len(V); c_ = (XM+sx*1.42, y, ZM); ang = math.atan2(y-YM, sx*1.42) % (2*math.pi); i = int(ang/(2*math.pi)*n); V.append(c_); F.append((2*i+1, b, 2*((i+1) % n)+1))
    W.mesh(V, F, '#fff2d6', 'architecture', 'plaster', flip_to=(0, 0, 1)); W.mesh([(x0, 0, ZM-1.0), (x1, 0, ZM-1.0), (x1, h, ZM-1.0), (x0, h, ZM-1.0)], [(0, 1, 2, 3)], '#fff2d6', 'architecture', 'plaster', flip_to=(0, 0, -1))
    for xx, q in ((x0, -1), (x1, 1)): W.mesh([(xx, 0, ZM), (xx, 0, ZM-1.0), (xx, h, ZM-1.0), (xx, h, ZM)], [(0, 1, 2, 3)], '#fff2d6', 'architecture', 'plaster', flip_to=(q, 0, 0)); W.box((xx, h/2, ZM), (.16, h, .16), '#4a90a4', 'trim'); W.box((xx, .09, ZM), (.26, .18, .26), '#e8dcc8', 'trim')
    W.box((XM, .05, ZM-.45), (3.1, .10, 1.2), '#e8dcc8', 'stone'); W._roof(x0-.05, x1+.05, ZM+.10, ZM-1.1, h+.02, h+.46, 'x', .14, 'curvedtile', '#e8785c', thick=.08, curve_=.35, ridge='#b8584c')
    def bg(P, n):   # cảnh thu phản chiếu trong gương
        y = P[:, 1]+.05*np.sin(P[:, 0]*7)+.03*np.sin(P[:, 0]*17); return np.where((y < .34)[:, None], hexrgb('#f6e4c4'), np.where((y < .62+.10*np.sin(P[:, 0]*5+1))[:, None], hexrgb('#f0b878'), np.where((y < .86+.10*np.sin(P[:, 0]*3.1))[:, None], hexrgb('#f8d4a0'), mix('#d8f0f6', '#a4d8ec', ss(y, .9, 1.4)))))
    m = 22; X_ = np.linspace(x0+.05, x1-.05, m); Y_ = np.linspace(.02, 1.5, 16); W.mesh([(x, y, ZM-.94) for y in Y_ for x in X_], [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(15) for i in range(m-1)], bg, 'distant', flip_to=(0, 0, 1), bake=False)
    W.mesh([(x0+.05, .03, ZM-.95), (x1-.05, .03, ZM-.95), (x1-.05, .03, ZM-.02), (x0+.05, .03, ZM-.02)], [(0, 1, 2, 3)], '#f6e4c4', 'distant', flip_to=(0, 1, 0), bake=False)
    W.add([hoop((XM, YM, ZM+.02), RM+.045, .075, 'z', 36, 7)], BRI); W.add([hoop((XM, YM, ZM+.05), RM-.01, .022, 'z', 36, 4)], '#ffe0a0'); dots(W, [(XM+(RM+.05)*math.cos(a), YM+(RM+.05)*math.sin(a), ZM+.10) for a in np.linspace(0, 2*math.pi, 17)[:-1]], .026, '#ffe8b0')
    for a, w in ((-.30, .055), (-.17, .028)): W.mesh([(XM+a-.10, YM+.20, ZM-.01), (XM+a-.10+w, YM+.20, ZM-.01), (XM+a+.10+w, YM+.44, ZM-.01), (XM+a+.10, YM+.44, ZM-.01)], [(0, 1, 2, 3)], '#ffffff', 'glow', flip_to=(0, 0, 1), bake=False)
    for q in (-1, 1): dots(W, [(XM+q*1.08+.10*math.cos(a), 1.12+.10*math.sin(a), ZM+.015) for a in np.linspace(0, 2*math.pi, 7)[:-1]]+[(XM+q*1.08, 1.12, ZM+.02)], .045, '#e87a64'); W.add([hoop((XM+q*1.08, .52, ZM+.015), .15, .018, 'z', 16, 4), hoop((XM+q*1.08, .52, ZM+.015), .07, .018, 'z', 12, 4)], TE)
    W.block(XM, ZM-.5, 1.55, .62)
binhphong(); W.mark('guong', XM, YM, ZM); W.sign('Gương tròn', (XM, 1.70, ZM+.34), 1.0, .24, bg='#458a88', edge='#2f6664')
W.house(-4.6, -2.5, w=2.5, d=2.8, wh=2.05, rh=3.35, axis='x', wall=('plaster', '#ffdf96'), roof=('curvedtile', '#e8785c'), curve_=.35, ridge='#b8584c'); W.door(-4.95, -2.5, .85, 1.65, BL); W.window(-4.0, 1.25, -2.5, .62, .75, shutters=TE); W.lantern(-4.45, 1.62, -2.3, .11, '#f0705c'); mamtreo(-4.0, .52, -2.47, .22, True)
W.room(2.35, -1.05, w=3.5, d=1.95, h=2.05, wall=('plaster', '#d4ece2'), floor=('floortile', '#f8ecd8'), roof=('curvedtile', '#e8785c'), rtype='gable', rh=3.2, curve_=.35, back_window=[(.1, 1.4, .85, .75)], side=.6, posts='#4a90a4', beam='#c8925c', ridge='#b8584c', oh=.32); ZB = -3.0+.04
YC = counter(W, 2.2, -2.72, w=1.7, h=.72, col='#5fa8bc', doors=4, d=.46); noid(1.62, YC, -2.72, .13); noid(1.95, YC, -2.72, .10, lid=False); bowl(W, 2.85, YC, -2.7, .11, CO, '#fff4dc'); vz(W, 2.45, YC, -2.76, '#7ab8c8', '#f2a04c', .9)
W.curtain(2.45, 1.4, ZB, .85, .75, '#f2b84c'); mamtreo(1.22, 1.45, ZB, .26); mamtreo(1.62, 1.78, ZB, .15); mamtreo(3.32, 1.62, ZB, .24); W.shelf(3.62, -2.7, .72, 1.12, .3, 3, fill='pots', col='#d8a468'); W.clock(3.75, 1.75, ZB, .13, CO); potrail(W, 1.0, 1.75, 1.10, ZB, 'plp')
lampL(W, 2.35, 1.72, -1.7, CO, .3); herbs(W, 1.15, 1.98, -1.05, '#6fae62', 1.1); garlic(W, 3.55, 1.96, -1.05, 5); [W.add([cap((x, 1.98, -1.05), (x, 1.80, -1.05), .010), ell((x, 1.70, -1.05), .035, .09, .035)], '#ffd23c', res=.35) for x in (1.38, 1.5)]
nai(2.92, 1.80, -1.02, 1.25)
W.sign('Nhà bác Gò', (2.35, 2.30, -.62), 1.5, .32, bg='#458a88', edge='#2f6664')
W.table(2.35, -.72, 1.35, .56, .44, col='#f0cfa0', leg='#5a9cb0', id='ban'); W.mark('gia', 4.72, .02, -.74); stool(W, 3.52, -1.45, CO, .34); W.barrel(.32, -1.75, .22, .5, '#c8925c') if False else jar(W, .42, 0, -1.72, .24, .52, '#4a94a8', '#fff4dc')
W.tree(-2.4, -3.9, 1.15); hong([(-3.05, 2.32, -3.2), (-2.75, 2.75, -3.1), (-2.3, 2.45, -3.0), (-1.95, 2.85, -3.1), (-1.75, 2.35, -3.15), (-2.6, 2.05, -3.05), (-2.1, 2.05, -3.05)]); W.tree(5.7, -3.6, 1.05); W.tree(5.0, -2.4, .85, 'banana'); W.tree(-6.6, -3.8, 1.1); wbasket(W, -3.35, -.62, .2, .18, '#d8a868', '#f07a3c'); vegbasket(W, 3.35, -.62, 'lemon', .16, .15)
pt(W, -3.22, -1.28, .2, .32, '#3f86a4', fl='#ffd85a'); pt(W, .22, -1.22, .18, .28, '#e08a5c', fl='#f2a04c'); W.fence(5.0, -3.1, 7.2, -3.1, 'bamboo'); W.fence(-7.2, -2.0, -6.0, -2.0, 'bamboo'); hen(W, -5.1, -.8, 30, '#fff6ea', 1.1); W.bench(-4.75, -1.55, 1.0, '#4a90b0', back=False); pt(W, 5.75, -1.1, .2, .3, '#3f86a4', fl='#f0705c')
W.house(8.0, -5.4, w=3.0, d=2.8, wh=2.0, rh=3.4, axis='x', wall=('plaster', '#d8ecf2'), roof=('curvedtile', '#d86c58'), curve_=.35); W.window(7.4, 1.2, -5.4, .7, .75, shutters=BL)
# ── b · làng gò đồng: xưởng mở có vách treo mâm, đe, bếp lò sau dây chắn; cổng làng, phố nghề phía sau
W.zone('b')
W.paving(-3.2, 5.6, -3.2, -.1, 'dirt', '#ffe4c0')
W.room(-.1, -.95, w=4.4, d=2.0, h=2.15, wall=('plaster', '#d6eaf0'), floor=('dirt', '#ffeccc'), roof=('shingle', '#7fb0c8'), rtype='shed', back_window=[(-1.55, 1.42, .8, .7)], side=.5, posts='#3f7f98', beam='#a8704a'); ZN = -2.95+.04
for x, y, R, d in ((-.62, 1.58, .30, 0), (.06, 1.72, .22, 1), (.60, 1.50, .33, 0), (1.20, 1.74, .20, 0), (-.18, 1.12, .17, 0), (1.68, 1.48, .24, 1)): mamtreo(x, y, ZN, R, bool(d))
W.shelf(1.55, -2.72, .9, .98, .3, 2, fill='none', col='#d8a468'); [noid(1.25+.30*i, y, -2.70, r_, i % 2 == j) for j, (y, r_) in enumerate(((.52, .12), (1.0, .11))) for i in range(3)]
W.box((-1.55, .52, -2.62), (1.15, .06, .42), '#e2b480', 'wood'); [W.box((x, .25, -2.62), (.07, .5, .36), '#5a9cb0', 'trim') for x in (-2.05, -1.05)]; noid(-1.85, .55, -2.62, .14, True); noid(-1.45, .55, -2.62, .12); [W.add([cap((-1.18+.13*k, .56, -2.60), (-1.18+.13*k, .60, -2.60), .05)], BRI, res=.4) for k in range(2)]
W.box((-.35, .78, ZN+.02), (1.0, .05, .05), '#a8704a', 'wood')   # giá búa
for k in range(5): x = -.75+.20*k; W.add([cap((x, .76, ZN+.06), (x, .46, ZN+.06), .013)], '#c8925c', res=.4); W.add([box((x, .80, ZN+.07), .055, .03, .03, .008)], ('#8aa0b8', '#c49464')[k % 2], res=.5)
lampL(W, .6, 1.85, -1.8, CO, .3); lampL(W, -1.2, 1.85, -1.8, CO, .3)
W.table(-.1, -1.02, 2.3, .74, .52, col='#f0cfa0', leg='#5a9cb0', id='banthu')
[W.sign(t, (-.1+(k-1.5)*.55, .405, -.60), .50, .155, bg=c, edge=e) for k, (t, c, e) in enumerate((('Nước', '#3c94b8', '#2c6c88'), ('Muối', '#7a7cb0', '#54568a'), ('Chanh', '#3c8c6c', '#2a644c'), ('Chanh muối', '#d8844c', '#a8603a')))]
W.sign('Xưởng gò bác Gò', (-.1, 2.36, -.50), 1.85, .32, bg='#458a88', edge='#2f6664')
# đe trên gốc cây, mâm đang gò; bếp lò nhỏ sau dây chắn
W.cyl((2.95, 0, -1.45), .24, .36, '#b88a5e', prof='wood', res=.6); W.add([box((2.95, .43, -1.45), .20, .05, .09, .02), box((2.95, .385, -1.45), .10, .03, .07, .01), cap((3.14, .44, -1.45), (3.34, .45, -1.45), .05, .015)], '#7c92ac', res=.6); W.block(2.95, -1.45, .3)
W.add([cap((2.82, .52, -1.42), (2.58, .70, -1.30), .016)], '#c8925c', res=.4); W.add([box((2.86, .51, -1.43), .045, .035, .035, .01)], '#8aa0b8', res=.5)
W.box((4.45, .36, -2.1), (1.1, .72, .8), '#f6e6cc', 'stone', 'plaster'); W.box((4.45, .75, -2.1), (1.2, .06, .9), '#d8b494', 'stone'); W.add([ell((4.45, .80, -2.05), .30, .07, .22)], lambda P, n: mix('#e8502c', '#ffd060', ss(nz3(P, 22), -.2, .7)), 'glow', res=.5); W.mesh([(3.95, 1.55, -1.75), (4.95, 1.55, -1.75), (4.72, 2.1, -2.1), (4.18, 2.1, -2.1), (3.95, 1.55, -2.5), (4.95, 1.55, -2.5)], [(0, 1, 2, 3), (4, 0, 3), (1, 5, 2)], '#8fb8cc', 'architecture', 'plaster'); W.box((4.45, 2.35, -2.25), (.34, 1.0, .34), '#f0dcc0', 'architecture', 'plaster'); [W.box((x, 1.15, -2.45), (.07, .85, .07), '#a8704a', 'wood') for x in (4.0, 4.9)]; W.block(4.45, -2.1, .62, .48)
for x in (3.75, 4.45, 5.15): W.cyl((x, 0, -1.05), .035, .62, CR, prof='trim', res=.45); W.ball((x, .65, -1.05), .055, CO, res=.4); W.block(x, -1.05, .07)
[W.add([tube([(x, .56, -1.05), (x+.35, .44, -1.05), (x+.70, .56, -1.05)], .018)], '#e8604c', res=.45) for x in (3.75, 4.45)]
# chậu của ông nội (sáng) và mâm mới gò (xỉn) bày bên trái
W.box((-3.15, .22, -.95), (1.15, .44, .5), '#3f86a4', 'trim'); W.box((-3.15, .455, -.95), (1.25, .04, .58), '#f0cfa0', 'wood'); W.block(-3.15, -.95, .62, .3); W.mark('bay', -3.15, .475, -.95)
W.house(-5.6, -2.7, w=2.5, d=2.6, wh=2.1, rh=3.4, axis='x', wall=('plaster', '#ffd9a0'), roof=('curvedtile', '#e8785c'), curve_=.35, ridge='#b8584c'); W.door(-5.95, -2.7, .85, 1.65, TE); W.window(-5.0, 1.25, -2.7, .6, .75, shutters=BL); noid(-4.95, .0, -2.3, .22, True)
W.house(1.9, -5.2, w=3.0, d=2.6, wh=2.2, rh=3.7, axis='x', wall=('plaster', '#fff0cc'), roof=('curvedtile', '#d86c58'), curve_=.35); W.window(2.6, 1.6, -5.2, .7, .75, shutters=TE)
# cổng làng bên phải
for x in (5.55, 7.05): W.box((x, 1.0, -2.9), (.40, 2.0, .46), '#ffdf96', 'architecture', 'plaster'); W.box((x, .12, -2.9), (.54, .24, .60), '#e8dcc8', 'trim'); W.block(x, -2.9, .3)
W.box((6.3, 1.92, -2.9), (1.9, .34, .40), '#ffdf96', 'architecture', 'plaster'); W._roof(5.2, 7.4, -2.6, -3.2, 2.12, 2.6, 'x', .16, 'curvedtile', '#e8785c', thick=.08, curve_=.35, ridge='#b8584c'); W.sign('Làng Gò Đồng', (6.3, 1.92, -2.66), 1.4, .26, bg='#458a88', edge='#2f6664')
W.tree(-3.3, -3.9, 1.1); W.tree(4.0, -4.2, 1.1); W.tree(8.2, -3.8, 1.1); W.tree(-7.4, -3.3, 1.0); logs(W, 3.35, -2.55, .75, 3); basket(W, 2.35, -1.95, .17, .2, '#d8a868', '#5c4650'); pt(W, -2.45, -1.0, .18, .28, '#3f86a4', fl='#ffd85a'); pt(W, 2.32, -.72, .17, .26, '#3f86a4', fl='#f2a04c'); hen(W, -4.6, -.95, 40, '#e8a868', 1.1); W.fence(-7.4, -1.9, -4.5, -1.9, 'bamboo')
W.bunting((-2.3, 2.2, -.62), (2.1, 2.2, -.62), 9, .16) if False else None
# ── c · giá treo khổng lồ như giá cồng: hai trụ, xà cong; mâm đồng khổng lồ nằm nghiêng ở giữa
W.zone('c')
W.add([cyl((0, 0, -1.5), (0, .05, -1.5), 3.1, 3.05, n=44)], '#ffe2c4', 'stone', 'floortile', res=.8); W.clear(-3.3, 3.3, -4.4, -.05)
W.add([cyl((0, .05, -1.35), (0, .17, -1.35), 1.62, 1.58, n=40)], '#fffaf0', 'stone', res=.8); W.add([cyl((0, .09, -1.35), (0, .14, -1.35), 1.65, n=40)], '#4a94b0', 'trim', res=.8); W.block(0, -1.35, 1.45); W.mark('matdong', 0, .17, -1.35)
for s in (-1, 1): X = s*1.42; W.box((X, .24, -1.95), (.42, .16, .62), '#3c80a6', 'trim'); W.box((X, 1.25, -1.95), (.20, 2.1, .20), '#3c80a6', 'trim'); W.add([hoop((X, 1.9, -1.95), .17, .03, 'y', 14, 5), hoop((X, .55, -1.95), .17, .03, 'y', 14, 5)], BRI); W.ball((X, 2.42, -1.95), .13, '#f0c45c', res=.6); W.block(X, -1.95, .25)
W.box((0, 2.22, -1.95), (3.5, .17, .24), '#3c80a6', 'trim'); [W.add([cap((s*1.74, 2.22, -1.95), (s*1.98, 2.40, -1.95), .085, .05), ball((s*1.99, 2.42, -1.95), .08)], '#f0c45c', res=.6) for s in (-1, 1)]
W.box((0, 1.24, -2.42), (2.62, 1.84, .05), '#cfe8e6', 'architecture', 'plaster'); [W.box((x, 1.24, -2.42), (.07, 1.92, .09), '#4a90a4', 'trim') for x in (-1.33, 1.33)]; W.box((0, .30, -2.42), (2.7, .08, .09), '#4a90a4', 'trim'); W.block(0, -2.42, 1.35, .08)
for x, y in ((-1.02, 1.86), (1.02, 1.86), (-1.02, .62), (1.02, .62)): W.add([hoop((x, y, -2.385), .16, .018, 'z', 16, 4), hoop((x, y, -2.385), .08, .018, 'z', 12, 4)], '#7ab8c8')
W.sign('Mặt đồng phóng to', (0, 2.42, -1.84), 1.6, .27, bg='#458a88', edge='#2f6664')
for x, y0, r_, d in ((-3.25, 0, .42, 0), (3.25, 0, .42, 0), (-4.1, 0, .32, 1), (4.1, 0, .32, 1)): W.block(x, -1.95, r_); noid(x, .10, -1.95, r_, bool(d)); W.add([cyl((x, 0, -1.95), (x, .12, -1.95), r_*.8, n=20)], '#e8dcc8', 'stone', res=.6)
for s, c in ((-1, ('#f27a6a', '#ffd85a')), (1, ('#5a9cc0', '#a8dc8c'))): flagpole(W, s*2.65, -2.9, 2.35, c)
W.fence(-6.6, -2.3, -4.7, -2.3, 'bamboo'); W.fence(4.7, -2.3, 6.6, -2.3, 'bamboo'); W.house(-5.6, -5.4, w=3.0, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#d8ecf2'), roof=('curvedtile', '#e8785c'), curve_=.35); W.window(-5.0, 1.25, -5.4, .7, .8, shutters=BL); W.door(-6.2, -5.4, .8, 1.6, TE); W.house(5.8, -5.6, w=3.0, d=2.8, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#ffdf96'), roof=('curvedtile', '#d86c58'), curve_=.35); W.window(5.2, 1.25, -5.6, .7, .8, shutters=TE); W.door(6.4, -5.6, .8, 1.6, BL)
for s in (-1, 1): W.tree(s*3.6, -3.9, 1.1); W.tree(s*7.0, -3.2, 1.05); W.bench(s*5.4, -1.35, 1.2, '#4a90b0'); pt(W, s*2.95, -.45, .2, .3, '#3f86a4', fl=('#ffd85a', '#f0705c')[s > 0]); shr(W, s*4.3, -1.05, .36, fl=('#f2a04c', '#ffd85a')[s > 0])
W.tree(0, -5.8, 1.15); W.tree(-1.9, -5.0, 1.0); W.tree(1.9, -5.0, 1.0)
W.zone('all', 0); W.orchard(n=6); forest_dry(W, .7, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
