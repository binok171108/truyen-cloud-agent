import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch14', zones=dict(a=-12.5, b=0, c=12.5), theme='olive', seed=14, path='cobble', theme_over=dict(leaf=['#4f8c74', '#7cae84', '#a8cc90', '#d8e6b0'], ground=['#9cc05a', '#bcd872', '#80ac50'], far=['#90b46c', '#bcd488'])); W_init(W)
CR, BL, TE, CO, YE, TER = '#fff4dc', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#ee9070'
def olivepot(x, z, s=1.0, c='#5a9cb4'): pt(W, x, z, .2*s, .3*s, c, plant='#a8c890', dark='#5c9078')
def banhtron(x, y, z, r=.13, h=.09, c='#f4d488', top=None):   # bánh phô mai tròn
    W.add(lathe([(r*.92, 0), (r, h*.2), (r, h*.8), (r*.92, h), (0, h)], (x, y, z), n=16), c, res=.6); W.add([cyl((x, y+h, z), (x, y+h+.004, z), r*.55, n=12)], top or '#fff2cc', res=.6)
def dungtron(x, y, z, r=.13, c='#f4d488', c2='#fff2cc', d=.09):   # bánh dựng đứng, mặt tròn quay ra trước
    W.add([cyl((x, y+r, z), (x, y+r, z+d), r, n=18)], c, res=.7); W.add([cyl((x, y+r, z+d), (x, y+r, z+d+.006), r*.72, n=14)], c2, res=.7)
def treo(x, y, z, c='#ffe9b4', s=1.0):   # phô mai hình quả lê treo dây
    W.add([ell((x, y-.24*s, z), .085*s, .10*s, .08*s), ball((x, y-.115*s, z), .046*s)], lambda P, n: mix(mx(c, '#c89858', .4), c, ss(n[:, 1]*.4+n[:, 2]*.6, -.4, .6)), res=.42); W.add([cap((x, y-.14*s, z), (x, y, z), .008)], '#b8845c', res=.25)
def binh(x, z, s=1.0, c='#a8c0d0', y=None):   # bình sữa thiếc
    y = W._floor(x, z) if y is None else y; W.add(lathe([(.13*s, 0), (.15*s, .03*s), (.15*s, .30*s), (.085*s, .39*s), (.085*s, .45*s), (.11*s, .47*s), (.11*s, .50*s), (0, .52*s)], (x, y, z), n=16), lambda P, n: mix('#7c98ac', '#eef6fa', ss(n[:, 0]*-.4+n[:, 2]*.6+n[:, 1]*.4, -.6, .9)), res=.6); W.block(x, z, .15*s); W.clear(x-.15, x+.15, z-.15, z+.15)
def nha(x, z, w, wh, wall, sh, d=2.4, rh=None, door=None, wins=((-.5, 1.7), (.5, 1.7)), rc='#ee9070'):   # nhà phố ô liu
    W.house(x, z, w=w, d=d, wh=wh, rh=rh or wh+.95, axis='x', wall=('plaster', wall), roof=('curvedtile', rc), ridge='#c86a50'); [W.window(x+dx, y, z, .5, .68, shutters=sh, flowers=(k == 0 and z > -4)) for k, (dx, y) in enumerate(wins)]; door is not None and W.door(x+door, z, .75, 1.5, sh, arch=True)
# ── a · tiệm pizza ngoài phố: dãy nhà màu, mái hiên sọc, lò vòm khảm gạch
W.zone('a')
nha(-3.55, -3.05, 2.5, 2.35, '#d6e8ee', TE, wins=((.62, 1.55), (-.55, 1.55)), door=-.55 if False else None); nha(.35, -3.05, 5.2, 2.5, '#ffe9bc', BL, wins=((-2.05, 1.95), (2.15, 1.95)), rh=3.35); nha(4.35, -3.25, 2.7, 2.2, '#f8cdb8', TE, door=-.55, wins=((.6, 1.35),))
W.paving(-3.4, 3.7, -3.0, -.02, 'paving', '#fbe8d0'); ZW = -3.02
tilewall(W, .75, .98, ZW, 3.0, .36, '#ffffff', '#8cc4dc'); YC = counter(W, .75, -2.74, w=2.9, h=.74, col='#4f94b4', doors=6, d=.48, sink=False)
W.awning(.75, 2.22, -3.0, 3.6, 1.0, '#5c9c84', '#fffaf0', drop=.36, n=12); W.sign('Pizza bác Vành', (.75, 2.36, -2.42), 2.0, .36, bg='#e07a5c', edge='#b4543c')
[W.cyl((x, 0, -2.03), .035, 1.82, '#fffaf0', prof='trim', res=.3) for x in (-1.02, 2.52)]
W.wallshelf(.05, 1.42, ZW, 1.1, 'jars'); W.picture(.98, 1.56, ZW, .36, .3, 'boat'); garlic(W, 1.42, 1.78, ZW+.06, 5); herbs(W, 1.68, 1.74, ZW+.08, s=1.2); garlic(W, 1.94, 1.78, ZW+.06, 4, c='#e8604c')
jars(W, -.45, YC, -2.82, cols=('#e8604c', '#f2b84c', '#6fae62', '#fff4dc')); W.add([cap((.42, YC+.035, -2.70), (.80, YC+.035, -2.64), .030)], '#d8a468', 'wood', res=.42); W.add([ell((1.10+.11*k, YC+.05, -2.72+.03*(k % 2)), .062, .046, .062) for k in range(4)], '#fff2dc', res=.5)   # cây cán bột, viên bột
bowl(W, 1.72, YC, -2.72, .13, '#e87a64', '#c8402c'); jug(W, 2.02, YC, -2.76, 1.05, '#e0a848'); [W.add([cyl((-.02+.0*k, YC+.012+.016*k, -2.70), (-.02, YC+.024+.016*k, -2.70), .13, n=16)], ('#fffaf0', '#8cc4dc')[k % 2], res=.6) for k in range(5)]
def lovom(x, z, w=1.55):   # lò vòm: bệ trắng, củi bên dưới, vòm khảm gạch xanh trắng, miệng lò cam
    d = 1.35; W.box((x, .36, z-d/2), (w, .72, d), '#fff4e2', 'stone', 'plaster'); W.box((x, .745, z-d/2+.05), (w+.16, .07, d+.16), '#5a9cb4', 'trim')
    W.mesh([(x-.42, .06, z+.006), (x+.42, .06, z+.006)]+[(x+.42*math.cos(a), .22+.36*math.sin(a), z+.006) for a in np.linspace(0, math.pi, 11)], [tuple(range(13))], '#6a4c50', 'trim', flip_to=(0, 0, 1)); W.add([cyl((x-.27+.135*(k % 5)+(.067 if k > 4 else 0), .13+(.12 if k > 4 else 0), z-.12), (x-.27+.135*(k % 5)+(.067 if k > 4 else 0), .13+(.12 if k > 4 else 0), z+.04), .062, n=10) for k in range(9)], lambda P, n: mix('#a86c48', '#f0cc94', ss(n[:, 2], .3, .9)), res=.5)
    def moz(P, n):
        a = np.arctan2(P[:, 2]-(z-d/2), P[:, 0]-W.x0*0-x); h = (P[:, 1]-.78)/.72; row = np.floor(h*7); c = np.floor(a*7+row*.5); k = (row*3+c*5) % 7; return np.where((k < 2)[:, None], hexrgb('#5aa4c4'), np.where((k < 3)[:, None], hexrgb('#a8d8e4'), hexrgb('#fffaf0')))
    def dome(u, v): o = v*math.pi/2; a = u*2*math.pi; return np.stack([x+w*.49*np.cos(o)*np.cos(a), .78+.70*np.sin(o), z-d/2-.02+d*.47*np.cos(o)*np.sin(a)], 1)
    n, m = 44, 15; V_, F_, = [], []   # gạch khảm: mỗi ô một màu
    for j in range(8):
        for i in range(26):
            a0, a1 = (i+(j % 2)*.5)/26, (i+1+(j % 2)*.5)/26; b0, b1 = j/8, (j+1)/8; q = dome(np.array([a0, a1, a1, a0]), np.array([b0, b0, b1, b1])); cc = q.mean(0); 
            if cc[2] < z-d*.86: continue
            k = (i*5+j*3) % 7; F_.append((q, ('#5aa4c4' if k < 2 else '#a4d6e4' if k == 2 else '#f6b48c' if k == 3 and j % 2 else '#fffaf0')))
    for c in ('#5aa4c4', '#a4d6e4', '#f6b48c', '#fffaf0'):
        vs, fs = [], []
        for q, cc in F_:
            if cc == c: b = len(vs); vs += [tuple(p) for p in q]; fs.append((b+3, b+2, b+1, b))
        ob = W.mesh(vs, fs, c, 'trim')
    W.add(tube([(x+math.cos(a)*.36, .80+math.sin(a)*.40, z-.02) for a in np.linspace(0, math.pi, 13)], .07), '#e07a5c', res=.38); W.add([cyl((x, .8, z-.35), (x, .8, z-.36), .02)], '#fff') if False else None
    W.mesh([(x-.31, .785, z+.01), (x+.31, .785, z+.01)]+[(x+math.cos(a)*.31, .82+math.sin(a)*.34, z+.01) for a in np.linspace(0, math.pi, 11)], [tuple(range(13))], '#5a3a40', 'trim', flip_to=(0, 0, 1), bake=False)
    [W.add(ell((x-.13+dx, .87+dy, z+.03), .055, .11-.2*abs(dx), .012), c, 'glow', res=.4) for dx, dy, c in ((-.08, -.01, '#ff9a48'), (0, .02, '#ffb04a'), (.08, -.01, '#ff9a48'))]; [W.add(ell((x-.13+dx, .84, z+.045), .032, .06, .010), '#ffe08a', res=.4) for dx in (-.07, 0, .07)]
    W.cyl((x, 1.4, z-d*.72), .12, .95, '#fff4e2', prof='stone', res=.5); W.cyl((x, 2.33, z-d*.72), .17, .08, '#e07a5c', prof='trim', res=.45); W.block(x, z-d/2, w/2, d/2); W.clear(x-w/2, x+w/2, z-d, z+.1); W.mark('lo', x, .82, z-.12)
lovom(-2.05, -1.42)
W.add([cap((-1.08, .03, -1.75), (-1.13, 1.55, -1.98), .022)], '#d8a468', 'wood', res=.35); W.add([box((-1.14, 1.72, -2.0), .15, .19, .012, .03, (8, 0, 2))], '#e8bc80', 'wood', res=.5)   # xẻng gỗ dựng cạnh lò
W.box((-2.0, .018, -.92), (2.3, .012, .07), '#3c9cc8', 'trim'); W.box((-.88, .018, -1.30), (.07, .012, .83), '#3c9cc8', 'trim')   # vạch xanh an toàn trước lò
W.table(.72, -1.30, 2.15, .74, .52, col='#f0cfa0', leg='#5a9cb0', id='ban'); vz(W, 1.66, .52, -1.55, '#fff4dc', '#e8604c', .95); cruet = None
W.add(lathe([(0, 0), (.045, 0), (.047, .13), (.02, .20), (.02, .25), (0, .25)], (1.44, .52, -1.58), n=12), '#e8b030', res=.6); vegbasket(W, 2.12, -2.35, 'tomato', .2, .24); vegbasket(W, 2.78, -2.5, 'lemon', .18, .22); wbasket(W, 2.98, -2.05, .17, .2, fill=('#7a9c4c', '#5c7c54', '#6c4c74')); W.sack(-.72, -2.62, .36); None
W.mark('gia', 2.55, .012, -.62)
def du(x, z, c0, c1, y=0):   # bàn cà phê tròn, dù sọc
    W.table(x, z, .72, .72, .5, col='#fffaf0', leg='#5a9cb0', round_=True); W.cyl((x, .5, z), .022, 1.35, '#fffaf0', prof='trim', res=.3)
    for k in range(10): a, b = k*math.pi/5, (k+1)*math.pi/5; W.mesh([(x, 2.02, z), (x+.82*math.cos(a), 1.70, z+.82*math.sin(a)), (x+.82*math.cos(b), 1.70, z+.82*math.sin(b)), (x+.82*math.cos(a), 1.60, z+.82*math.sin(a)), (x+.82*math.cos(b), 1.60, z+.82*math.sin(b))], [(0, 1, 2), (1, 3, 4, 2)], (c0, c1)[k % 2], 'trim', bake=False, flip_to=(0, 1, .2))
    W.ball((x, 2.04, z), .04, '#f0c45c', res=.3); [stool(W, x+s*.62, z+.05, (CO, '#5a86ba')[s > 0], .34) for s in (-1, 1)]; vz(W, x+.12, .5, z+.12, '#7ab8c8', '#ffd85a', .8)
du(4.75, -1.65, '#e87a64', '#fffaf0'); bulbline(W, (-1.02, 1.86, -1.98), (-3.3, 2.15, -2.7), 6); bulbline(W, (2.52, 1.86, -1.98), (4.2, 2.1, -3.0), 6)
W.tree(-4.7, -2.2, 1.15); olivepot(-3.45, -.62, 1.15); olivepot(3.98, -.85, 1.0, '#e09470'); W.fence(-7.0, -1.75, -5.5, -1.75, 'stone'); cyp(W, -6.1, -3.0, 1.2); cyp(W, 6.35, -2.8, 1.1); bikeW(W, 5.95, 0, -1.35, .9, '#4a94b8', yaw=12)
nha(-5.2, -6.4, 2.8, 2.7, '#fbe0c4', BL, wins=((-.6, 2.0), (.6, 2.0))); nha(2.0, -7.2, 3.0, 3.1, '#dcecee', TE, wins=((-.6, 2.5), (.6, 2.5)), rc='#e8866a')
# ── b · xưởng phô mai
W.zone('b')
W.room(.15, -.35, w=5.9, d=2.9, h=2.3, wall=('plaster', '#dcf0ee'), floor=('floortile', '#f0e2cc'), roof=('curvedtile', TER), rtype='gable', rh=3.35, back_window=[(-1.95, 1.5, .7, .75)], side=.5, posts='#fff6e4', beam='#4f8ea6'); ZB = -3.25+.04
tilewall(W, .15, .52, ZB, 5.7, .84, '#ffffff', '#b4dce4')
W.sign('Xưởng phô mai cô Sợi', (.15, 2.50, .14), 2.5, .36, bg='#4f8ea6', edge='#3a6c84')
def thungkeo(x, z, r=.50, h=.36):   # thùng gỗ nước nóng
    y = .05; W.add(lathe([(r*.92, 0), (r, h), (r*.9, h), (r*.9, h*.86), (0, h*.86)], (x, y, z), n=20), lambda P, n: mix('#c08a5c', '#ecc898', ss(np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-x)*13), -.7, .6)), 'wood', res=.8); [W.add(ring((x, y+q*h, z), r*(.93+.075*q)+.006, .016, n=20), '#5a86a8', 'trim', res=.3) for q in (.2, .78)]
    W.add([cyl((x, y+h*.86, z), (x, y+h*.90, z), r*.89, n=26)], lambda P, n: mix('#c8ecf4', '#ffffff', ss(nz3(P, 9), -.1, .6)), 'trim', res=.8); W.block(x, z, r); W.mark('thung', x, y+h*.90, z)
thungkeo(-1.70, -1.45); 
W.shelf(1.62, -3.02, 2.3, 1.75, .34, 4, fill='none', col='#d8a468')
for j, y in enumerate((.10, .52, .94, 1.36)):
    pass
CH = ('#f6c85c', '#fff0c8', '#e8705c', '#f4dca0', '#f0a04c'); YS = [.05+.1+(1.75-.1)*k/4 for k in range(4)]
W.zone('b'); PHO = []
def ke(x0, x1, y, z, kinds):
    for k, x in enumerate(np.linspace(x0, x1, len(kinds))): c = CH[(k*2+int(y*7)) % 5]; (dungtron(x, y, z-.03, .145, c) if kinds[k] == 'd' else (banhtron(x, y, z, .15, .09, c), banhtron(x, y+.095, z, .14, .08, CH[(k+int(y*5)) % 5])))
W._ke = ke
[ke(.72, 2.52, y, -3.0, q) for y, q in zip(np.array([.13, .55, .97, 1.39]), ('tdtd', 'dtdt', 'tddt', 'dtdt'))]
W.add([cap((-1.35, 2.02, ZB+.28), (.35, 2.02, ZB+.28), .018)], '#b8845c', 'wood', res=.3); [treo(-1.25+.25*k, 2.02, ZB+.28, ('#ffe9b4', '#f4c878')[k % 2], 1.15) for k in range(7)]
W.table(.62, -1.05, 2.25, .74, .54, col='#f0cfa0', leg='#5a9cb0', id='banthu'); lampL(W, -.15, 1.74, -1.4, YE, .4); lampL(W, 1.45, 1.74, -1.4, YE, .4)
W.box((-.42, .38, -2.86), (1.25, .66, .55), '#8cc0cc', 'trim'); W.box((-.42, .73, -2.86), (1.34, .06, .62), '#fffaf0', 'trim'); W.box((-.42, .735, -2.84), (1.0, .062, .40), '#7ccce8', 'trim'); W.block(-.42, -2.86, .66, .3)   # chậu nước lạnh, viên phô mai nổi
W.add([ell((-.78+.18*k, .775, -2.80-.10*(k % 2)), .062, .045, .062) for k in range(5)], '#fffdf4', res=.5); W.cyl((-.95, .76, -2.98), .02, .3, STEEL, res=.3); W.add([cap((-.95, 1.05, -2.98), (-.95, 1.03, -2.82), .018)], STEEL, res=.3)
W.clock(-.55, 1.52, ZB, .15, CO); W.picture(.18, 1.50, ZB, .4, .32, 'hill'); binh(-2.45, -2.35, 1.05); binh(-2.42, -1.98, .9); binh(2.62, -1.95, 1.0); binh(2.72, -.95, .85); [W.add([cap((-2.68, .1, -2.95+.0*k), (-2.68+.14*k, 1.35, -3.12), .02)], '#d8a468', 'wood', res=.3) for k in range(2)]
olivepot(-3.15, -.12, 1.05); olivepot(3.66, -.45, 1.05, '#e09470');
cow(W, 4.75, -1.75, 200, 1.15, c1='#8a6a5c'); W.fence(3.7, -2.55, 6.9, -2.55, 'rail'); W.fence(3.9, -1.05, 5.6, -1.05, 'rail'); bale(W, 6.1, -1.75, s=.6, col='#ffe29a', strap='#c8963c'); binh(3.72, -.62, 1.1); W.tree(6.6, -3.6, 1.15); None
W.tree(-4.4, -2.3, 1.25); W.bench(-5.0, -.75, 1.2, '#4a90b0'); cyp(W, -5.9, -2.8, 1.2); cyp(W, -3.55, -3.5, 1.05); W.fence(-6.9, -1.75, -6.0, -1.75, 'stone'); nha(-6.4, -5.6, 2.8, 2.3, '#ffe6bc', TE)
# ── c · quảng trường tháp chuông, sân khấu dây đạm
W.zone('c')
W.paving(-3.7, 3.7, -3.0, -.02, 'floortile', '#f6e6d0')
W.box((0, .15, -1.35), (3.9, .30, 1.06), '#fff4e0', 'stone'); W.box((0, .305, -1.35), (3.98, .05, 1.14), '#e08a5c', 'trim'); W.block(0, -1.35, 2.0, .55); W.mark('san', 0, .33, -1.35); [W.box((0, .335, -1.35+s*.20), (3.7, .02, .04), '#5a86a8', 'trim') for s in (-1, 1)]
W.sign('Sợi đạm trong phô mai', (0, .15, -.80), 1.7, .23, bg='#5a94a8', edge='#3d7084')
PB = [(-1.42, .30), (1.42, .30), (1.42, 1.50)]+[(1.42*math.cos(a), 1.50+.62*math.sin(a)) for a in np.linspace(0, math.pi, 13)[1:-1]]+[(-1.42, 1.50)]   # phông vòm xanh đậm sau dây
W.mesh([(x, y, -2.02) for x, y in PB], [tuple(range(len(PB)))], '#3f7f8c', 'trim', flip_to=(0, 0, 1)); W.mesh([(x, y, -2.10) for x, y in PB], [tuple(range(len(PB)))], '#3f7f8c', 'trim', flip_to=(0, 0, -1)); W.add(tube([(x, y, -2.04) for x, y in PB[2:]], .055), '#fff4dc', 'trim', res=.4); [W.cyl((s*1.42, 0, -2.04), .07, 1.52, '#fff4dc', prof='trim', res=.4) for s in (-1, 1)]; W.block(0, -2.06, 1.5, .1)
dots(W, [(math.cos(a)*r, 1.0+math.sin(a)*r*.75, -2.005) for a, r in [(k*2.4, .35+.10*k) for k in range(10)] if abs(math.cos(a)*r) < 1.25 and 1.0+math.sin(a)*r*.75 < 1.9], .022, '#6fb0b8')
def khoi(x, z, s=1.0, f=1, c='#f8cc58'):   # miếng phô mai khổng lồ có lỗ, làm tượng hai bên
    P0 = [(-.62*f*s, 0), (.62*f*s, 0), (.62*f*s, .95*s)]; W.add(extr(P0 if f > 0 else P0[::-1], .62*s, (x, .0, z)), lambda P, n: mix(c, '#ffeeb0', ss(n[:, 1], .2, .9)), 'trim', res=.6)
    W.add([ell((x+f*s*a, b*s, z+.312*s), r*s, r*s, .012) for a, b, r in ((.38, .22, .10), (.05, .18, .07), (.42, .55, .075), (.17, .42, .055), (-.25, .11, .05))], '#dc9c34', res=.45); W.block(x, z, .62*s, .33*s); W.clear(x-.65*s, x+.65*s, z-.33*s, z+.35*s)
khoi(-3.0, -2.25, 1.15, 1); khoi(3.0, -2.25, 1.15, -1); dungtron(-3.55, 0, -1.25, .32, '#e8705c', '#ffe6a0', .2); dungtron(3.62, 0, -1.25, .32, '#5a9cb4', '#ffe6a0', .2)
W.house(-4.9, -4.3, w=1.5, d=1.5, wh=3.5, rh=4.25, axis='z', wall=('plaster', '#fff0d2'), roof=('curvedtile', TER)); arch(W, -4.9, -4.3, .55, (2.45, .8), '#5a86a8'); W.add([ell((-4.9, 2.85, -4.22), .14, .17, .05)], '#f0c45c', res=.5); W.clock(-4.9, 1.85, -4.3, .28, BL); W.door(-4.9, -4.3, .7, 1.35, TE, arch=True)   # tháp chuông
nha(3.9, -4.6, 2.5, 2.4, '#d8eaf0', BL, door=-.5, wins=((.5, 1.5),)); nha(6.4, -4.4, 2.3, 2.1, '#ffd9c0', TE, door=.4, wins=((-.5, 1.4),)); None
for s in (-1, 1): W.bench(s*5.2, -1.3, 1.25, '#4a90b0'); olivepot(s*4.25, -.72, 1.1); W.tree(s*6.4, -2.6, 1.1); None
bulbline(W, (-4.15, 2.6, -3.4), (-1.6, 2.25, -2.9), 7); bulbline(W, (1.6, 2.25, -2.9), (4.0, 2.3, -4.4), 7)
W.zone('all', 0); W.orchard(n=5); forest_dry(W, .65, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
