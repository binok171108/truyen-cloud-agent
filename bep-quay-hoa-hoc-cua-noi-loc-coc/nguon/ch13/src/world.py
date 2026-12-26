import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
# Đồng hoa xanh (a) → bờ cát bên sông (b) → vườn hũ mật (c): một mặt đất liền, màu chuyển dần
W = World('/home/user/book/ch13', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=13, path='sand', theme_over=dict(density=.8, flowers=dict(lavender=1.6, butter=1.4, pink=1.4, daisy=1), mount=['#d8b890', '#ecd0a4', '#fbead0'], hill=.55, edge='#ecd8a0')); W_init(W)
CR, BL, TE, CO, YE, HO = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#f0a030'
_mesh = W.mesh
def mesh(v, f, col, prof='prop', *a, **k):
    if prof == 'terrain':
        g = col
        def col(P, n, g=g):
            b = nz3(P*np.array([1, 0, 1]), .5, 5); s = ss(P[:, 0]+b*1.6, -6.4, -4.2); d = nz3(P*np.array([1, 0, 1]), .22, 9); sand = mix('#f2d8a0', '#fcebc2', ss(d+.3*b, -.4, .5)); oa = ss(-P[:, 2]+b*1.2, 4.4, 5.6)*(1-ss(-P[:, 2], 9.0, 11.5)); sand = mix(sand, '#a4c864', oa*.85)
            c = g(P, n); return c*(1-s[:, None])+sand*s[:, None]
    return _mesh(v, f, col, prof, *a, **k)
W.mesh = mesh
def hexc(cx, cy, r, z, d, col=YE, t=.03, fill=None, prof='trim'):   # một ô tổ ong bằng gỗ, miệng quay ra trước; z = mặt trước
    q = [(math.sin(k*math.pi/3), math.cos(k*math.pi/3)) for k in range(6)]; V_, F_, G_ = [], [], []
    for k in range(6):
        a, b = q[k], q[(k+1) % 6]; o = len(V_); ri = r-t*1.15; V_ += [(cx+a[0]*ri, cy+a[1]*ri, z), (cx+a[0]*r, cy+a[1]*r, z), (cx+b[0]*r, cy+b[1]*r, z), (cx+b[0]*ri, cy+b[1]*ri, z)]+[(cx+a[0]*r, cy+a[1]*r, z-d), (cx+b[0]*r, cy+b[1]*r, z-d), (cx+a[0]*ri, cy+a[1]*ri, z-d), (cx+b[0]*ri, cy+b[1]*ri, z-d)]
        F_ += [(o, o+3, o+2, o+1), (o+1, o+2, o+5, o+4)]; G_.append((o, o+6, o+7, o+3))
    ob = W.mesh(V_, F_+G_, col, prof); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    fr = [f for f in bm.faces if abs(f.normal.y) > .9]; (bmesh.ops.reverse_faces(bm, faces=bm.faces[:]) if fr[0].normal.y > 0 else None); bm.to_mesh(ob.data); bm.free()
    if fill: W.mesh([(cx+(r-t*.6)*math.sin(k*math.pi/3), cy+(r-t*.6)*math.cos(k*math.pi/3), z-d*.75) for k in range(6)], [tuple(range(6))], fill, 'trim', flip_to=(0, 0, 1))
def hu(x, y, z, s=1.0, c='#f6b030', lid='#fff4dc'):   # hũ mật thủy tinh nhỏ
    W.add(lathe([(.075*s, 0), (.092*s, .02*s), (.092*s, .13*s), (.07*s, .155*s), (.07*s, .165*s)], (x, y, z), n=9), lambda P, n: mix('#e08a1c', '#ffd468', ss(n[:, 2]*.55-n[:, 0]*.6, -.3, .9)), res=.42); W.add([cyl((x, y+.16*s, z), (x, y+.195*s, z), .078*s)], lid, res=.3)
def toong(x, z, c, c2=CR, y=0, n=2):   # thùng ong gỗ
    W.box((x, y+.22, z), (.52, .05, .44), '#a87850', 'wood'); [W.box((x, y+.35+.21*k, z), (.46, .20, .40), (c, c2)[k % 2], 'trim') for k in range(n)]; W.box((x, y+.35+.21*n-.07, z), (.55, .06, .48), '#5a8ca8', 'trim'); W.box((x, y+.29, z+.205), (.22, .035, .02), '#5c4650', 'trim'); W.box((x, y+.255, z+.24), (.3, .02, .08), '#e8c890', 'trim')
    [W.cyl((x+a*.19, y, z+b*.15), .024, .22, '#8e6656', res=.3) for a in (-1, 1) for b in (-1, 1)]; W.block(x, z, .3)
def ongbay(x, y, z, s=1.0, yaw=0):   # chú ong nhỏ bằng gỗ treo trang trí
    W.add([ell((0, 0, 0), .10*s, .07*s, .07*s)], stripes('#ffd048', '#5a4048', 42/s, 0), at=(x, y, z), yaw=yaw, res=.5); W.add([ell((.09*s, .015*s, 0), .05*s, .05*s, .05*s)], '#5a4048', at=(x, y, z), yaw=yaw, res=.4); W.add([ell((-.01*s, .09*s, q*.035*s), .05*s, .06*s, .012*s, (q*20, 0, 12)) for q in (-1, 1)], '#e8f8ff', at=(x, y, z), yaw=yaw, res=.4)
def luong(x0, x1, z, h, c, step=.15):   # luống hoa: gò lá thấp và bông nhọn quay về máy quay
    q = W.rs; y = W.h(W.x0+(x0+x1)/2, z); n = max(2, int((x1-x0)/.45)); xs = [x0+(x1-x0)*i/n for i in range(n+1)]
    W.mesh([(x, y+a+(.03*math.sin(x*9) if a else 0), z+b) for a, b in ((-.02, .24), (.15, .12), (.17, -.08)) for x in xs], [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(2) for i in range(n)], lambda P, m: mix('#4c9868', '#a8d46c', ss(P[:, 1], y, y+.18)), 'foliage', bake=False, smooth_=True, flip_to=(0, .5, 1))
    V_, F_ = [], []
    for k in range(int((x1-x0)/step)*2):
        x = x0+(k+.5)*step/2+q.uniform(-.03, .03); zz = z+.10+q.uniform(-.1, .10); H = h*q.uniform(.8, 1.2); w = q.uniform(.034, .046); b = len(V_); V_ += [(x-.012, y+H*.3, zz), (x+.012, y+H*.3, zz), (x+w, y+H*.62, zz), (x, y+H*1.05, zz), (x-w, y+H*.62, zz)]; F_.append((b, b+1, b+2, b+3, b+4))
    W.mesh(V_, F_, lambda P, m: mix(mix('#5a9a58', c, ss(P[:, 1], y+h*.32, y+h*.5)), '#fffaf4', ss(P[:, 1], y+h*.7, y+h*1.2)*.45), 'foliage', bake=False, flip_to=(0, 0, 1)); W.clear(x0-.05, x1+.05, z-.2, z+.25)
# ── a · nhà mật giữa đồng hoa
W.zone('a')
W.room(.35, -.4, w=4.3, d=2.55, h=2.2, wall=('plaster', '#d4ebf4'), floor=('floortile', '#fdf0d4'), roof=('tiles', '#f4b04c'), rtype='gable', rh=3.45, back_window=[(1.45, 1.42, .72, .82)], side=.5, posts=CR, beam='#4a94b0', oh=.3, ridge='#d8843c'); ZB = -2.95+.04
for r, (y, xs) in enumerate(((1.80, (-.72, -.30, .12, .54)), (1.44, (-.93, -.51, -.09, .33, .75)), (1.08, (-.72, -.30, .12, .54)))):   # giá tổ ong xếp hũ mật
    for i, x in enumerate(xs): hexc(x, y, .240, ZB+.22, .22, ('#f2b84c', '#e89a3c')[(i+r) % 2], .024, fill='#fff2cc'); hu(x, y-.165, ZB+.12, (.95, .8)[(i+r) % 4 == 3], lid=('#fff4dc', '#5aa8c8', '#e87a64')[(i+2*r) % 3])
YC = counter(W, .0, -2.62, w=2.1, h=.70, col='#4f94ac', doors=4, d=.46, sink=False); bowl(W, .62, YC, -2.55, .12, '#5aa8c8', '#fff4dc'); jug(W, .86, YC, -2.6, .9, CO); jars(W, -.8, YC, -2.55, ('#f2b84c', '#e87a5c', '#8cc26c'), .045, .11, .12); W.books(.1, YC, -2.6, 4, .8)
W.curtain(1.80, 1.46, ZB+.02, .88, .92, '#f6c05c', '#fffaf0'); W.add([cyl((1.80, .16, -2.5), (1.80, .74, -2.5), .25, n=20)], lambda P, n: mix('#8cb4c8', '#eef8fc', ss(n[:, 2]*.5-n[:, 0]*.6, -.4, .9)), res=.7); W.add([cyl((1.80, y-.014, -2.5), (1.80, y+.014, -2.5), .262, n=18) for y in (.2, .45, .73)], '#4a86a0', res=.4); W.add([cap((1.56, .79, -2.5), (2.04, .79, -2.5), .018), cap((1.80, .74, -2.5), (1.80, .90, -2.5), .018), cap((1.80, .90, -2.5), (1.96, .90, -2.42), .016), cap((1.96, .90, -2.42), (1.96, 1.0, -2.42), .02)], '#c8604c', res=.4); [W.cyl((1.80+a*.18, .04, -2.5+b*.1), .025, .14, '#4a86a0', res=.3) for a in (-1, 1) for b in (-1, 1)]; W.block(1.8, -2.5, .28)   # thùng quay mật
W.shelf(-1.42, -2.72, .72, 1.05, .3, 3, fill='pots', col='#e8c090'); W.clock(-1.45, 1.86, ZB, .14, CO)
W.cyl((-1.45, 1.05, -2.72), .02, .24, '#a8704a', res=.3); W.add([ell((-1.45, 1.36, -2.72), .24, .02, .22), ell((-1.45, 1.40, -2.72), .13, .075, .12)], '#f0d088', res=.6); W.add(lathe([(.17, -.02), (.18, -.16), (.13, -.24), (.14, -.02)], (-1.45, 1.36, -2.72), n=16), '#c8dce4', res=.6)   # mũ lưới
W.table(.35, -1.15, 2.0, .68, .52, col='#f0cfa0', leg='#4a94b0', id='ban'); rug(W, .35, -.62, 2.9, .5, '#f2b04c', '#fff2dc', '#4a94a8'); lampL(W, -.35, 1.75, -1.4, YE, .4); lampL(W, 1.05, 1.75, -1.4, CO, .4); stool(W, -.95, -1.62, CO, .34)
W.sign('Nhà mật cô Mật', (.35, 2.46, -.08), 2.0, .34, bg='#d8843c', edge='#a85c2c'); W.bunting((-1.7, 2.10, -.32), (2.4, 2.10, -.32), 12, .18, cols=('#f2b84c', '#fffaf0', '#5aa8c8', '#e87a64'))
pt(W, 2.80, -.22, .18, .28, '#e08a5c', fl='#c08ad8')
W.mark('gia', -2.92, .008, -.72); W.clear(-3.5, -2.35, -1.1, -.3)
W.add([cyl((3.95, 0, -1.2), (3.95, .10, -1.2), .72, .70, n=26)], '#fff0cc', 'stone', res=.8); W.add([ring((3.95, .10, -1.2), .70, .028, n=26)], HO, 'trim', res=.4); W.clear(3.1, 4.8, -2.0, -.4); W.block(3.95, -1.2, .6); W.mark('to', 3.95, .10, -1.2)   # bệ mô hình tổ ong
# nhà ong sơn màu, sau hàng rào
X = -5.05; W.box((X, .32, -2.75), (2.5, .12, .7), '#c89060', 'wood'); [W.box((X+a, .13, -2.75), (.1, .26, .5), '#8e6656', 'wood') for a in (-1.1, 0, 1.1)]
for r in range(3):
    for k in range(4): c = ('#5aa8c8', '#f2b84c', '#e87a64', CR, '#8cc26c', '#b08ad0', '#4a94b0')[(k*2+r*3) % 7]; W.box((X-.90+k*.6, .60+r*.44, -2.72), (.56, .40, .62), c, 'trim'); W.box((X-.90+k*.6, .48+r*.44, -2.405), (.24, .04, .02), '#5c4650', 'trim'); W.box((X-.90+k*.6, .455+r*.44, -2.36), (.3, .02, .09), '#e8c890', 'trim'); (bloom(W, [(X-.90+k*.6, .67+r*.44, -2.40)], .085, ('#f28aa4', '#fffaf0', '#ffd85a')[(k+r) % 3], 'trim') if (k+r) % 2 else W.add([ell((X-.90+k*.6, .67+r*.44, -2.40), .075, .05, .015)], stripes('#ffd048', '#5a4048', 60, 0), res=.4))
W._roof(X-1.28, X+1.28, -2.3, -3.2, 1.78, 2.35, 'x', .16, 'shingle', '#5f94b8', ridge='#4a7c9c', trimcol=CR); [W.box((X+s*1.24, 1.0, -2.75), (.07, 1.6, .66), CR, 'trim') for s in (-1, 1)]; W.clear(X-1.4, X+1.4, -3.4, -2.2); W.block(X, -2.75, 1.35, .45)
W.fence(-6.7, -1.75, -3.55, -1.75, 'picket'); W.fence(2.95, -2.25, 6.5, -2.25, 'picket')
for x, z, c in ((3.25, -2.85, '#f2b84c'), (4.45, -3.05, '#5aa8c8'), (5.55, -2.85, '#e87a64'), (6.25, -3.4, '#8cc26c')): toong(x, z, c)
for z, c, x0, x1 in ((-3.75, '#c08ae8', 2.8, 6.6), (-4.45, '#f28ab0', -6.6, 6.4), (-5.25, '#ffd050', -6.6, 6.4), (-6.15, '#a98ae0', -4.6, 5.4)): luong(x0, x1, z, .46, c)
W.tree(-6.9, -3.9, 1.1); W.tree(6.9, -4.6, 1.15); W.tree(-2.6, -7.4, 1.15); W.tree(3.6, -7.8, 1.2); shr(W, -3.35, -2.5, .34, fl='#f8c0d0'); shr(W, 6.45, -1.4, .36, fl='#ffd85a'); W.bench(5.75, -1.35, .95, '#4a90b0'); shr(W, 2.75, -1.6, .26, fl='#c08ad8')
bowl(W, -3.95, .0, -1.2, .17, '#e8b468', '#c08ad8'); [ongbay(x, y, z, 1.25, yw) for x, y, z, yw in ((-1.05, 1.62, -.42, 200), (1.75, 1.58, -.42, -20))]; [W.add([cap((x, 1.72, -.42), (x, 2.12, -.42), .005)], CR, res=.16) for x in (-1.05, 1.75)]
# ── b · kho hũ bên sông, ngày xưa
W.zone('b'); W.clear(-7.0, 19.5, -5.2, 2.6); W.water(-7.4, 8.0, -8.8, -5.9, y=-.14, shore=1.1); SA = '#fbe6c0'
def cot(x, z, h=1.98, r=.17):   # cột hoa súng sơn màu
    W.add([cyl((x, 0, z), (x, .10, z), r*1.55, r*1.4, n=18)], '#e8cfa0', 'stone', res=.6)
    seg = [(.10, r*.92), (.20, r*1.0), (.25, r*1.02), (.32, r*1.04), (.7, r*1.02), (1.18, r*.86), (1.26, r*.84), (1.32, r*.83), (1.40, r*.82), (1.46, r*.80)]; N = 14
    for (y0, r0), (y1, r1), col in zip(seg[:-1], seg[1:], (BL, YE, CO, '#fff2d4', '#fff2d4', BL, YE, CO, YE)): W.add([cyl((x, y0, z), (x, y1, z), r0, r1, n=N)], col, 'trim', res=.5)
    for q in range(12): a = q*math.pi/6; W.add([ell((x+math.cos(a)*r*1.05, 1.66, z+math.sin(a)*r*1.05), .055, .20, .04, (math.degrees(math.sin(a))*.35, -math.degrees(a), -14))], ('#4f9cb4', '#6fb878')[q % 2], 'trim', res=.24)
    W.add([cyl((x, 1.46, z), (x, 1.84, z), r*.80, r*1.45, n=N)], '#fff2d4', 'trim', res=.5); W.box((x, h-.06, z), (r*2.5, .16, r*2.5), YE, 'trim'); W.block(x, z, r*1.3)
W.room(0, -.5, w=5.0, d=2.6, h=2.02, wall=('plaster', '#fdeccb'), floor=('paving', '#f8ecd0'), roof=('plaster', '#f6e0b4'), rtype='flat', back_window=[], side=.5, posts='#fbe6c0', beam='#fbe6c0', oh=.16); ZB = -3.1+.04
W.box((0, 2.30, -.36), (5.5, .16, .2), BL, 'trim'); W.box((0, 2.56, -.36), (5.6, .06, .3), YE, 'trim'); [W.box((-2.64+k*.22, 2.45, -.36), (.18, .20, .16), (CR, CO, CR, '#5aa8c8', CR, '#6fb878')[k % 6], 'trim') for k in range(25)]
for x in (-2.42, 2.42): cot(x, -.48)
W.box((0, .92, ZB+.02), (4.9, .06, .03), BL, 'trim'); W.box((0, .98, ZB+.02), (4.9, .03, .03), YE, 'trim'); W.box((0, 1.92, ZB+.02), (4.9, .07, .03), BL, 'trim'); W.box((0, 1.86, ZB+.02), (4.9, .03, .03), CO, 'trim')
def flat(poly, x, y, col, s=1.0, d=.02): W.add(extr([(a*s, b*s) for a, b in poly], d, (x, y, ZB+.03)), col, 'trim', res=.4)
HUV = [(-.10, -.20), (.10, -.20), (.17, -.02), (.15, .12), (.07, .18), (.09, .24), (-.09, .24), (-.07, .18), (-.15, .12), (-.17, -.02)]
for x, c in ((-2.02, '#d8743c'), (-1.62, '#4a94b0'), (1.62, '#d8743c'), (2.02, '#4a94b0')): flat(HUV, x, 1.34, c); W.box((x, 1.34, ZB+.05), (.28, .035, .012), YE, 'trim')
for x in (-1.12, 1.12):   # tranh con ong
    W.add([ell((x, 1.36, ZB+.045), .16, .085, .02, (0, 0, 14))], stripes('#f2b030', '#5a4048', 46, 0), 'trim', res=.5); W.add([ell((x+dx, 1.53, ZB+.045), .07, .12, .015, (0, 0, a)) for dx, a in ((-.07, 24), (.06, -14))], '#5aa8c8', 'trim', res=.4); W.add([ell((x+.17, 1.42, ZB+.045), .055, .055, .02)], '#5a4048', 'trim', res=.4)
W.add([cyl((0, 1.31, ZB+.0), (0, 1.31, ZB+.05), .39, n=26)], '#e8c078', 'trim', res=.7); W.mark('lich', 0, 1.31, ZB+.09)   # chỗ treo vòng ngày đêm
def binh(x, y, z, s=1.0, c='#d88450', b='#fff0cc', mark=True, lid=None):   # hũ gốm bụng tròn, hình ong bằng mực
    pr = [(.07, 0), (.12, .06), (.165, .18), (.15, .30), (.09, .38), (.085, .43), (.105, .45), (.09, .46), (0, .44)]; W.add(lathe([(a*s, h*s) for a, h in pr], (x, y, z), n=12), lambda P, n: np.where(((P[:, 1] > y+.27*s) & (P[:, 1] < y+.31*s))[:, None], hexrgb(b), mix(c, '#ffd8a8', ss(n[:, 2]*.4-n[:, 0]*.5+n[:, 1]*.3, .1, 1.1)*.5)), res=.55)
    if mark: W.add([ell((x, y+.18*s, z+.158*s), .055*s, .030*s, .012*s)], stripes('#ffd048', '#5a4048', 120/s, 0), res=.4); W.add([ell((x+q*.022*s, y+.222*s, z+.150*s), .018*s, .032*s, .008*s, (0, 0, -q*24)) for q in (-1, 1)], CR, res=.3)
    if lid: W.add([ell((x, y+.46*s, z), .105*s, .045*s, .105*s)], lid, res=.45)
W.box((0, .21, -2.72), (4.7, .42, .62), '#f0d8a8', 'stone'); W.box((0, .43, -2.72), (4.76, .04, .66), '#4a94b0', 'trim'); W.block(0, -2.72, 2.35, .3)
for i, x in enumerate((-2.0, -1.5, -1.0, 1.0, 1.5, 2.0)): binh(x, .45, -2.68, (1.0, .84)[i % 2], ('#d88450', '#e8c088', '#4f94ac', '#d88450')[i % 4], lid=(CR, '#5aa8c8', YE)[i % 3])
W.table(0, -1.2, 2.1, .72, .46, col='#fbe8c4', leg='#3c80a6', id='bankho'); W.box((0, .40, -.845), (2.0, .06, .012), YE, 'trim'); rug(W, 0, -.70, 3.0, .36, '#e87a64', '#fff2dc', '#3c80a6', y=.062)
W.sign('Kho hũ bác Hũ', (0, 2.44, -.20), 1.7, .32, bg='#3c80a6', edge='#c8863c')
W.add([cyl((s*2.05, .05, -1.35), (s*2.05, .3, -1.35), .06, .05) for s in (1,)], '#c89060', res=.4); wbasket(W, 2.0, -1.5, .22, .24, fill=['#a8583c', '#c87848']); W.sack(-2.0, -1.55, .34)
# tổ ong ống bùn xếp như khúc gỗ
for r, n in enumerate((4, 3, 2)):
    for k in range(n): x = -4.05+(k-(n-1)/2)*.40; y = .25+r*.345; W.add([cyl((x, y, -2.25), (x, y, -1.45), .195, n=16)], lambda P, n_: mix('#c08a58', '#eccca0', ss(n_[:, 1]*.6+nz3(P, 9)*.4, -.4, .8)), res=.6); W.add([cyl((x, y, -1.46), (x, y, -1.42), .165, n=16)], '#f6e0b8', res=.55); W.add([cyl((x, y-.03, -1.42), (x, y-.03, -1.41), .035, n=10)], '#5c4650', res=.4)
W.box((-4.05, .03, -1.85), (1.75, .08, .95), '#e8cfa0', 'stone'); W.block(-4.05, -1.85, .85, .5); W.sign('Tổ ong ống bùn', (-4.05, .24, -1.15), 1.25, .22, bg='#c8783c', edge='#9c5428')
def thuyen(x, z, y=-.12):   # thuyền buồm tam giác trên sông
    W.add(extr([(-.9, .32), (-.62, .04), (.62, .04), (.95, .40), (.55, .22), (-.5, .22)], .34, (x, y, z)), '#a8644c', 'wood', res=.5); W.add([cap((x+.1, y+.2, z), (x+.1, y+1.45, z), .028), cap((x-.62, y+.45, z+.03), (x+.62, y+2.0, z+.03), .02)], '#8e6656', res=.3)
    W._two([(x-.6, y+.48, z+.05), (x+.6, y+1.95, z+.05), (x+.62, y+.42, z+.12)], [(0, 2, 1)], '#fff6e2')
# bờ sông: cần múc nước, thuyền, sậy
W.add([cap((-6.0, 0, -3.3), (-6.0, 1.5, -3.3), .06), cap((-6.9, .75, -3.0), (-5.0, 2.1, -3.7), .04)], '#a87854', 'wood', res=.4); W.add([ell((-6.95, .72, -3.0), .16, .15, .16)], '#c89868', res=.5); W.add([cap((-5.0, 2.1, -3.7), (-5.0, .9, -3.7), .008)], CR, res=.2); W.add([cyl((-5.0, .68, -3.7), (-5.0, .9, -3.7), .09, .13)], BL, res=.5); W.block(-6.0, -3.3, .2)
thuyen(-4.9, -7.0); reeds(W, -3.9, -5.4, 8, .85); reeds(W, 3.4, -5.4, 7, .8); [lotusf(W, x, -.12, z, c, .11) for x, z, c in ((-4.6, -6.3, '#f29ec0'), (-5.4, -6.6, '#fff2f6'), (4.6, -6.3, '#f29ec0'), (5.5, -6.7, '#fff2f6'))]
def nha(x, z, w, d, h, col, dcol=BL, door=0, win=(), up=None):   # nhà gạch bùn mái bằng
    W._walls(x-w/2, x+w/2, z, z-d, h, h, 'x', 'plaster', col); W.box((x, h+.04, z-d/2), (w+.12, .16, d+.12), CR, 'trim'); W.box((x, h-.12, z+.012), (w, .07, .02), dcol, 'trim'); arch(W, x+door, z+.01, .66, (0, 1.4), dcol); [arch(W, x+a, z+.01, .36, (b, .6), '#8cc8e0') for a, b in win]
    if up: W._walls(x+up-w*.28, x+up+w*.28, z-.35, z-d, h+.9, h+.9, 'x', 'plaster', CR); W.box((x+up, h+.94, z-d/2-.17), (w*.56+.1, .14, d-.28), col, 'trim'); arch(W, x+up, z-.34, .36, (h+.25, .5), '#8cc8e0')
    W.clear(x-w/2-.1, x+w/2+.1, z-d-.1, z+.1); W.block(x, z-d/2, w/2+.06, d/2+.06)
nha(5.55, -2.75, 2.5, 1.8, 1.9, '#fbdcae', '#3c80a6', -.55, ((.5, .85),), .3)
W.awning(5.55, 1.62, -2.72, 2.4, .85, '#e87a64', CR, drop=.28, n=9)
for x, c in ((4.75, '#a8583c'), (5.35, '#f2c04c'), (5.95, '#8cc26c')): wbasket(W, x, -1.75, .24, .26, fill=[c, mx(c, '#ffffff', .3)])
binh(3.55, .06, -1.55, 1.25, '#4f94ac', lid=CR); binh(3.15, .06, -1.95, 1.0, '#d88450', lid=YE); binh(6.6, 0, -1.5, 1.2, '#d88450', lid='#5aa8c8'); W.block(3.4, -1.7, .3)
palm(W, -6.6, -4.4, 1.1); palm(W, 3.35, -4.3, 1.1); palm(W, 7.0, -3.6, 1.05); nha(-1.2, -10.6, 3.2, 2.4, 2.2, '#fff0d0', '#c8683c', .7, ((-.8, .9),), -.4); nha(4.6, -10.8, 2.8, 2.2, 2.0, '#fbdcae', '#3c80a6', -.4, ((.6, .8),)); W.rock(-2.9, -3.6, .22, '#f0d8b0')
# ── c · vườn hũ mật khổng lồ
W.zone('c'); W.paving(-3.6, 3.6, -3.1, -.1, 'floortile', '#ffe9b8'); YP = plinth(W, 0, -1.45, 1.20, .16, '#fff4e0', '#4a94b0'); W.mark('mohu', 0, YP, -1.45)
R = .62; DX, DY = R*math.sqrt(3), R*1.5
for r, xs in ((0, (-2.5, 2.5)), (1, (-2, 2)), (2, (-1.5, -.5, .5, 1.5))):   # cổng tổ ong khổng lồ
    for i, q in enumerate(xs):
        x, y = q*DX, .62+r*DY; hexc(x, y, R, -2.35, .42, ('#f2b84c', '#e8963c')[(i+r) % 2], .085, fill=('#ffcf5c', '#ffe49a')[(i+r) % 2])
        if r < 2: W.add([ell((x, y-.06, -2.50), .22, .15, .12)], stripes('#ffd048', '#5a4048', 26, 0), res=.5); W.add([ell((x+q/abs(q)*-.22, y+.0, -2.48), .10, .10, .09)], '#5a4048', res=.35); W.add([ell((x+k*.08, y+.17, -2.52), .08, .15, .02, (0, 0, -k*200)) for k in (-1, 1)], '#eefaff', res=.3); W.add([ell((x+q/abs(q)*-.25+k*.045, y+.03, -2.395), .022, .028, .012) for k in (-1, 1)], CR, res=.3)
        elif abs(q) > 1: W.add([ell((x+math.cos(k*math.pi/3)*.17, y+math.sin(k*math.pi/3)*.17, -2.58), .13, .10, .03, (0, 0, k*60)) for k in range(6)], ('#f28ab0', '#c08ae8')[q > 0], res=.32); W.add([ell((x, y, -2.54), .11, .11, .05)], '#ffd850', res=.5)
W.block(-2.4, -2.55, .85, .25); W.block(2.4, -2.55, .85, .25)
W.sign('Bên trong hũ mật', (0, 2.50, -2.28), 1.95, .36, bg='#3c80a6', edge='#2c6484')
def que(x, z, h, yaw, lean):   # que lấy mật khổng lồ cắm nghiêng
    a = math.radians(lean); q = lambda t, o=0: (x+math.sin(a)*t+math.cos(a)*o, math.cos(a)*t-math.sin(a)*o, z); W.add([cap(q(0), q(h-.5), .055, .05)], '#c8905c', 'wood', res=.45); W.add([cyl(q(h-.5+k*.11), q(h-.5+k*.11+.075), .17+.05*math.sin((k+.7)/6*math.pi), n=16) for k in range(6)], '#e8b478', 'wood', res=.5); W.add([ell(q(h+.12), .20, .10, .20)], HO, res=.5); W.add([cap(q(h-.1, .20), (q(h-.1, .20)[0], q(h-.1, .20)[1]-.35, z), .06, .02), ball((q(h-.1, .20)[0], q(h-.1, .20)[1]-.38, z), .05)], HO, res=.45); W.block(x, z, .15)
que(-3.75, -1.55, 2.05, 0, -9); que(3.75, -1.55, 2.05, 0, 9)
def hoa(x, z, h, c, r=.42):   # bông hoa khổng lồ
    W.add([cap((x, 0, z), (x+.04, h, z), .045, .035)], '#4f9c5c', res=.4); W.add([ell((x+s*.24, h*.42+s*.05, z), .26, .035, .12, (0, 0, s*28)) for s in (-1, 1)], '#74b858', res=.32); W.add([ell((x+.04+math.cos(k*math.pi/3)*r*.62, h+math.sin(k*math.pi/3)*r*.62, z+.02), r*.42, r*.27, .05, (0, 0, k*60)) for k in range(6)], lambda P, n: mix(c, '#fff4f8', ss(n[:, 1]*.5+n[:, 2]*.4, .3, 1.1)*.6), res=.3); W.add([ell((x+.04, h, z+.06), r*.36, r*.36, .09)], '#ffc840', res=.4); W.block(x, z, .1); W.clear(x-.3, x+.3, z-.2, z+.2)
hoa(-4.7, -2.1, 1.75, '#f28ab0', .5); hoa(-5.6, -1.6, 1.2, '#c08ae8', .4); hoa(4.7, -2.1, 1.75, '#c08ae8', .5); hoa(5.6, -1.6, 1.2, '#f28ab0', .4); 
W.box((1.95, .06, -.72), (.95, .12, .62), '#5aa8c8', 'trim'); W.box((1.95, .125, -.72), (1.0, .03, .66), CR, 'trim'); W.block(1.95, -.72, .5, .32); W.mark('chonap', 1.95, .14, -.72)   # bệ để nắp
for s in (-1, 1): shr(W, s*3.05, -.40, .26, fl=('#ffd85a', '#f28ab0')[s > 0]); W.bench(s*5.0, -.95, 1.0, '#4a90b0'); palm(W, s*4.0, -3.7, 1.1); palm(W, s*6.9, -3.3, 1.05)
toong(-3.15, -3.9, '#5aa8c8'); toong(3.15, -3.9, '#e87a64'); luong(-6.4, -4.6, -3.1, .46, '#c08ae8'); luong(4.6, 6.4, -3.1, .46, '#f28ab0'); luong(-1.7, 1.7, -4.0, .46, '#a98ae0')
nha(-4.6, -8.6, 3.0, 2.4, 2.2, '#fff0d0', '#3c80a6', .6, ((-.7, .9),), -.3); nha(4.8, -8.8, 3.2, 2.4, 2.1, '#fbdcae', '#c8683c', -.6, ((.7, .9),), .4); palm(W, 1.9, -8.8, 1.2)
W.zone('all', 0); forest_dry(W, .26, ('round', 'palm')); W.mountains('dunes')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
