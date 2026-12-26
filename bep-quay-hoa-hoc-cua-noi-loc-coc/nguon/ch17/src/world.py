import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch17', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=17, path='board', theme_over=dict(leaf=['#3f8a78', '#5aa874', '#88c46c', '#bce08a'])); W_init(W)
CR, BL, TE, CO, YE = '#fffaf0', '#3c80a6', '#458a88', '#e8705c', '#f2b84c'
def fire(pts, r=.022): [W.mesh([(x-r, y, z), (x, y-r, z), (x+r, y, z), (x, y+r, z)], [(0, 1, 2, 3)], '#fff2a0', 'glow', flip_to=(0, 0, 1), bake=False) for x, y, z in pts]
def ice(x, y, z, w=.5, h=.3, d=.4, yaw=0):   # khối đá cưa vuông
    W.add([box((0, h/2, 0), w/2, h/2, d/2, .03)], lambda P, n: mix(mix('#8fcbe8', '#d8f2fc', ss(n[:, 1]*.6+n[:, 2]*.4, -.4, .7)), '#ffffff', ss(n[:, 1], .7, 1.)*.7), 'trim', at=(x, y, z), yaw=yaw, res=.3)
def rom(x, z, r=.3, h=.09, y=None): straw(W, x, z, r, h, y)
# ── a · hiên bếp nhà Cốm trong đêm hè
W.zone('a')
W.room(.55, -.42, w=5.9, d=2.35, h=2.2, wall=('clapboard', '#ffdcc4'), floor=('deck', '#fff0d8'), roof=('shingle', '#8cc0e0'), rtype='gable', rh=3.1, side=.55, posts='#fff4e2', beam='#4a88a6', ridge='#4a7ca8', back_window=[(-.42, 1.42, .82, .9)] if False else ()); ZB = -2.77+.04
W.box((.55, .42, ZB), (5.86, .76, .03), '#5aa0b4', 'trim'); W.box((.55, .82, ZB+.012), (5.88, .06, .05), CR, 'trim'); [W.box((-2.2+.36*k, .42, ZB+.018), (.03, .74, .012), '#4488a0', 'trim') for k in range(16)]
# cửa sổ tròn nhìn ra đêm trăng phía sau kính mờ
for cx, cy, r in ((-1.35, 1.52, .40),):
    W.add([cyl((cx, cy, ZB), (cx, cy, ZB+.02), r, n=30)], '#7cb8e8', 'trim', res=1); W.add([cyl((cx, cy, ZB), (cx, cy, ZB+.024), r*.98, n=30)], '#5a7cc8', 'glow', res=1) if False else None
    W.add([ring((cx, cy, ZB+.03), r, .045, axis='z', n=22)], CR, 'trim', res=.3); W.add([cap((cx-r, cy, ZB+.04), (cx+r, cy, ZB+.04), .018), cap((cx, cy-r, ZB+.04), (cx, cy+r, ZB+.04), .018)], CR, 'trim', res=.4)
W.sign('Bếp nhà Cốm', (.55, 2.44, .02), 1.8, .34, bg=BL, edge='#2c6488')
YC = counter(W, 2.15, -2.46, w=2.0, h=.74, col='#f0a07c', doors=4, d=.5); tilewall(W, 2.15, .98, ZB, 2.2, .3, c1='#ffe0a8'); W.window(2.0, 1.66, ZB-.02, .95, .62); W.curtain(2.0, 1.66, ZB, .95, .62, '#ffd06c')
jars(W, 1.32, YC, -2.6); bowl(W, 2.72, YC, -2.4, .13, TE, '#fff4dc'); vz(W, 2.95, YC, -2.6, '#7ab8c8', '#f28aa4', 1.0); jug(W, 1.62, YC, -2.36, 1.0, CO); 0
W.shelf(-1.42, -2.56, 1.35, .98, .3, 2, fill='boxes', col='#f0c890'); W.books(-1.75, 1.03, -2.56, 5, .95)
potrail(W, .38, 1.02, 1.75, ZB, 'lp'); W.clock(.70, 1.18, ZB, .15, CO); W.picture(-2.15, 1.55, ZB, .4, .5, 'star', BL)
W.table(2.4, -1.42, 1.44, .68, .54, col='#f6d8a8', leg='#4a94b0', id='ban'); stool(W, 1.55, -1.95, CO, .34) if False else None; stool(W, 3.28, -2.0, CO, .34); bowl(W, 2.88, .59, -1.52, .13, '#5fa4c8', '#fff6e4'); W.add([ball((2.83, .68, -1.5), .05), ball((2.93, .68, -1.53), .05), ball((2.88, .73, -1.5), .045)], '#ff8c5c', res=.35)
W.table(.60, -1.62, .84, .5, .5, col='#ffe4b8', leg=CO, id='xe'); [W.add([cyl((.60+a*.34, .09, -1.62+b*.21-.02), (.60+a*.34, .09, -1.62+b*.21+.02), .055, n=14)], BL, res=.5) for a in (-1, 1) for b in (-1, 1)]; W.box((.60, .28, -1.62), (.76, .03, .42), '#ffe4b8'); W.add([ell((.5, .345, -1.6), .10, .045, .08)], '#8cc8dc', res=.4)
W.mark('tu', -.36, .05, -2.38); W.block(-.36, -2.38, .46, .34); rug2(W, .2, -.98, 1.9, .46, '#f2a08c', '#fff2dc', '#4a94a8')
W.mark('gia', -1.72, .05, -.86)
for x in (-1.3, .55, 2.4): W.lantern(x, 1.86, -.62, .11, (CO, YE, '#7cc0dc')[int(x+2) % 3]); W.add([cap((x, 1.98, -.62), (x, 2.16, -.62), .008)], '#8e6656', res=.25)
lampL(W, .62, 1.80, -1.62, YE, .36); lampL(W, 2.12, 1.80, -1.45, YE, .36); W.add(ell((2.12, 1.40, -1.45), .06, .06, .06), '#ffe6a4', 'glow'); W.add(ell((.62, 1.40, -1.62), .06, .06, .06), '#ffe6a4', 'glow')
hangpot(W, -2.0, 1.72, -.28, '#f29eb6'); hangpot(W, 3.05, 1.72, -.28, '#ffd85a'); bulbline(W, (-2.45, 2.12, -.30), (.5, 2.12, -.30), 8, .16); bulbline(W, (.6, 2.12, -.30), (3.5, 2.12, -.30), 8, .16)
pt(W, 3.85, -.45, .22, .34, BL, fl='#fff4dc'); pt(W, -2.85, -.55, .2, .32, '#e8a878', fl='#ffd85a')
# trái: xích đu, đèn sân · phải: chum nước, giàn hoa, nhà hàng xóm sáng đèn
W.add([cap((-5.0+s*.72, 0, -1.75), (-5.0+s*.62, 1.75, -1.75), .05) for s in (-1, 1)]+[cap((-5.70, 1.75, -1.75), (-4.30, 1.75, -1.75), .05)], CR, 'trim', res=.4); W.add([cap((-5.0+s*.42, 1.75, -1.75), (-5.0+s*.42, .48, -1.65), .012) for s in (-1, 1)], '#8e6656', res=.3); W.box((-5.0, .46, -1.65), (.98, .05, .36), BL, 'trim'); W.box((-5.0, .70, -1.82), (.98, .28, .04), BL, 'trim'); W.clear(-5.8, -4.2, -2.1, -1.3); W.block(-5.0, -1.7, .75, .28); cushion(W, -5.22, .47, -1.62, CO, .15); cushion(W, -4.80, .47, -1.62, YE, .15)
climb(W, [(-5.65+.22*k, 1.80+.03*(k % 2), -1.72) for k in range(7)], .12, '#fff4fa', n=1); W.lamp(-3.55, -1.35, 1.75, BL); jar(W, 4.6, .0, -1.55, .26, .5, '#4a88a6'); jar(W, 5.15, 0, -1.7, .22, .42, '#e08a5c'); W.fence(4.3, -2.35, 7.0, -2.35); W.fence(-7.2, -2.6, -3.2, -2.6); W.lamp(6.1, -1.45, 1.75, BL)
W.house(6.2, -5.4, w=3.0, d=2.7, wh=2.1, rh=3.5, axis='x', wall=('plaster', '#fff0d8'), roof=('tiles', '#e88a78')); W.window(5.5, 1.25, -5.4, .7, .8, glow=True, shutters=BL); W.window(6.3, 1.25, -5.4, .6, .8, glow=True); W.door(7.15, -5.4, .75, 1.55, TE, arch=True)
W.house(-5.6, -5.8, w=3.0, d=2.7, wh=2.1, rh=3.6, wall=('clapboard', '#dcecf0'), roof=('tiles', '#e88a78')); W.window(-6.2, 1.25, -5.8, .7, .8, glow=True, shutters=CO); W.door(-4.95, -5.8, .75, 1.55, BL)
W.tree(-3.4, -4.2, 1.1); W.tree(4.9, -5.9, 1.1); W.tree(-7.4, -3.5, 1.05); W.tree(7.7, -3.2, 1.0); shr(W, -6.6, -1.6, .42, fl='#fff0f6'); shr(W, 6.9, -1.2, .4, fl='#f8c0d0')
r_ = random.Random(3); fire([(r_.choice((-1, 1))*r_.uniform(3.4, 6.8), r_.uniform(.5, 2.1), r_.uniform(-3.2, .9)) for _ in range(26)]); fire([(r_.uniform(-3, 4), r_.uniform(.25, .55), r_.uniform(1.0, 1.5)) for _ in range(9)], .016)
# ── b · hầm băng dưới gò cỏ
W.zone('b')
ZF, RI, HI, DI = -.62, 2.18, 2.20, 2.55; n_ = 28
def vom(u, v): a = math.pi*u; b = v*math.pi/2; return (-RI*math.cos(a)*math.cos(b)**.42, .05+HI*math.sin(a)**.80*math.cos(b)**.42, ZF-DI*math.sin(b))
def luoi(f, nu, nv, col, prof, tex, to, uvs=None): V_ = [f(i/nu, j/nv) for j in range(nv+1) for i in range(nu+1)]; return W.mesh(V_, [(j*(nu+1)+i, j*(nu+1)+i+1, (j+1)*(nu+1)+i+1, (j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)], col, prof, tex, uvs(V_, nu, nv) if uvs else None, smooth_=True, bake=True), V_
def uvv(V_, nu, nv): return [(i/nu*3.4, j/nv*1.9) for j in range(nv+1) for i in range(nu+1)]
ob, _ = luoi(vom, n_, 12, '#dcecf4', 'architecture', 'brick', None, uvv); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free(); c_ = Vector(B((W.x0, .8, ZF-.8))); [f.flip() for f in ob.data.polygons if f.normal.dot(c_-f.center) < 0]; ob.data.update()
W.mesh([(-RI, .05, ZF+.02), (RI, .05, ZF+.02), (RI, .05, ZF-DI), (-RI, .05, ZF-DI)], [(0, 1, 2, 3)], '#e4eef2', 'stone', 'paving', flip_to=(0, 1, 0)); W.deck(-RI, RI, ZF-DI, ZF+.02, .05); W.clear(-3.6, 3.6, -5.2, ZF+.3); W.box((0, .02, ZF+.03), (2*RI+.3, .09, .12), '#e8e0d0', 'stone')
# vòm đá mặt trước
for k in range(17):
    a = math.pi*(k+.5)/17; W.box((-(RI+.17)*math.cos(a), .05+(HI+.17)*math.sin(a)**.80, ZF-.02), (.40, .44, .40), ('#f6eedc', '#e6dcc8')[k % 2], 'stone', rot=(0, 0, 90-math.degrees(a)), r=.03)
def go_(u, v):   # gò cỏ úp lên vòm
    a = math.pi*u; t = [0, .18, .42, .72, 1.0]; r = np.interp(v, t, [RI+.30, RI+.98, RI+1.30, RI+.85, .05]); z = np.interp(v, t, [ZF-.10, ZF-.30, ZF-1.35, ZF-3.1, ZF-4.3]); hh = np.interp(v, t, [HI+.32, HI+.62, HI+.72, HI+.45, HI*.8]); return (-r*math.cos(a), max(-.08, hh*math.sin(a)**.74-.02), z+.08*math.sin(a*7+v*5))
def cog(P, n): return mix(mix('#62a848', '#8ecc54', ss(nz3(P, 1.6), -.3, .5)), '#b4e06c', ss(n[:, 1]+nz3(P, 5)*.3, .55, 1.15)*.75)
ob, VG = luoi(go_, 34, 12, cog, 'foliage', None, None); [f.flip() for f in ob.data.polygons if f.normal.dot(f.center-Vector(B((W.x0, .4, -2.6)))) < 0]; ob.data.update()
for k in range(26):   # bụi cỏ và hoa trên gò
    u, v = .10+.80*((k*.618) % 1), .22+.30*((k*.381) % 1); p = go_(u, v); [W.mesh([(p[0]+q*.05-.03, p[1]-.03, p[2]+.02), (p[0]+q*.05+.03, p[1]-.03, p[2]+.02), (p[0]+q*.13, p[1]+.19+.04*(q == 0), p[2]+.05)], [(0, 1, 2)], '#b4e468', 'foliage', flip_to=(0, 0, 1), bake=False) for q in (-1, 0, 1)]
bloom(W, [tuple(np.array(go_(.08+.84*((k*.618) % 1), .12+.34*((k*.733) % 1)))+np.array([0, .07, .05])) for k in range(30)], .06, '#fff4fa'); bloom(W, [tuple(np.array(go_(.12+.78*((k*.541) % 1), .16+.3*((k*.377) % 1)))+np.array([0, .07, .05])) for k in range(18)], .055, '#ffd85a')
W.cyl((1.15, 2.55, -2.2), .17, .52, '#e6dcc8', prof='stone', res=.6); W.add([cyl((1.15, 3.07, -2.2), (1.15, 3.24, -2.2), .27, .03, n=14)], BL, 'trim', res=.8)   # ống thông hơi
W.sign('Hầm băng chú Băng', (0, 2.60, -.32), 2.0, .32, bg='#4a88a6', edge='#2f6c88')
# trong hầm: đá xếp lớp với rơm, thang, đồ nghề
def dong(x, z, rows, dx=.50, h=.29, y=.05, s=1):
    for j, n in enumerate(rows):
        for i in range(n): ice(x+(i-(n-1)/2)*dx, y+j*(h+.05)+.03, z-.05*j, .47, h, .40, (i*5+j*7) % 9-4)
        w = n*dx; [rom(x+((k+.5)/n-.5)*w, z+.05-.05*j, .24, .075, y+(j+1)*(h+.05)-.02) if j == len(rows)-1 or k in (0, n-1) else 0 for k in range(n)]
    [rom(x+(k/3-.5)*rows[0]*dx*1.05, z+.24, .2, .08, y) for k in range(4)]
dong(.72, -2.58, (4, 3, 2)); dong(-1.15, -2.42, (2, 2)); W.block(.72, -2.55, 1.05, .3); W.block(-1.15, -2.42, .52, .3)
W.add([cap((-.42, .05, -2.30), (-.42, 1.95, -2.62), .03), cap((-.12, .05, -2.30), (-.12, 1.95, -2.62), .03)]+[cap((-.42, .25+.27*k, -2.333-.0455*k), (-.12, .25+.27*k, -2.333-.0455*k), .022) for k in range(7)], '#c8925c', res=.4)
W.add(tube([(-1.02-.14, 1.12, -2.78), (-1.02-.19, 1.30, -2.78), (-1.02, 1.46, -2.76), (-1.02+.1, 1.62, -2.76)], .02)+tube([(-1.02+.14, 1.12, -2.78), (-1.02+.19, 1.30, -2.78), (-1.02, 1.46, -2.76), (-1.02-.1, 1.62, -2.76)], .02), '#5a7088', res=.4)
W.lantern(-1.35, 1.52, -1.35, .11, YE); W.add([cap((-1.35, 1.64, -1.35), (-1.35, 1.90, -1.35), .008)], '#8e6656', res=.25); W.lantern(1.35, 1.52, -1.35, .11, YE); W.add([cap((1.35, 1.64, -1.35), (1.35, 1.90, -1.35), .008)], '#8e6656', res=.25)
# kệ đá lạnh bên phải trong hầm (chén lạnh) và bệ nắng bên trái ngoài trời (chén ấm)
def be_da(): W.box((.98, .24, -1.02), (.86, .38, .56), '#8fcbe8', 'trim', r=.03); ice(.72, .43, -1.18, .30, .20, .22, 6); ice(1.26, .43, -1.18, .30, .22, .22, -5); W.mark('lanh', .98, .43, -.94); W.block(.98, -1.02, .46, .30); rom(.62, -.80, .16, .05, .05); rom(1.34, -.80, .16, .05, .05)
be_da()
W.box((-1.02, .22, -.42), (.80, .40, .56), '#ffcf8c', 'stone', r=.04); W.box((-1.02, .435, -.42), (.88, .05, .62), '#fff0cc', 'stone', r=.02); W.mark('am', -1.02, .46, -.40); W.block(-1.02, -.42, .44, .31); W.crate(0, -.92, .32, col='#e2b886'); W.mark('dong', 0, .352, -.92); W.crate(0, -.40, .30, col='#8cc0d4'); W.box((0, .305, -.40), (.44, .03, .34), '#ffe4b8', 'wood'); W.mark('thung', 0, .32, -.40); W.block(0, -.4, .24, .18)
W.sign('Chỗ ấm', (-1.02, .22, -.115), .62, .20, bg='#e88a4c', edge='#b8603c'); W.sign('Chỗ lạnh', (.98, .22, -.715), .66, .20, bg='#4a94b4', edge='#2f6c88')
W.add([cap((x, .0, -.30), (x, .52, -.30), .028) for x in (.38, 2.0)], CR, 'trim', res=.4) if False else None
# ngoài hầm: xe trượt chở đá, mùn cưa, thùng rơm, hồ
def xe(x, z): W.add(sum([tube([(x-.7, .06, z+s*.2), (x+.5, .06, z+s*.2), (x+.7, .14, z+s*.2), (x+.75, .3, z+s*.2)], .03) for s in (-1, 1)], []), CO, res=.22); W.box((x-.05, .2, z), (1.2, .05, .5), '#e2b480', 'wood'); W.block(x, z, .75, .28); W.clear(x-.8, x+.8, z-.3, z+.3); ice(x-.32, .23, z, .46, .28, .38, 4); ice(x+.2, .23, z, .46, .28, .38, -5); rom(x-.06, z+.02, .34, .06, .51)
xe(3.95, -1.15); W.barrel(2.95, -.62, .22, .48, '#d8a468'); W.add([ell((2.95, .54, -.62), .19, .07, .19)], '#ffe0a0', res=.45); W.barrel(-2.95, -.72, .22, .48, BL); W.add([ell((-2.95, .54, -.72), .19, .07, .19)], '#ffe89a', res=.45)
bale(W, -3.75, -1.1, s=.6, col='#ffe29a', strap='#c8863c'); bale(W, -4.45, -1.25, s=.6, col='#ffe29a', strap='#c8863c'); 0
W.water(4.6, 7.2, -8.2, -2.5, y=-.12, shore=.9); W.pier(5.2, 5.9, -4.6, -2.1, y=.08); reeds(W, 4.5, -2.2, 9, .6); reeds(W, 6.7, -2.1, 9, .65); W.sign('Hồ lấy đá', (4.75, .80, -1.55), .95, .28, bg='#4a94b0', edge='#2f6c88', post=True)
W.fence(-7.2, -2.0, -4.9, -2.0, 'rail'); snow_ = None; pt(W, -2.45, -.35, .18, .28, BL, fl='#f29eb6') if False else None; pt(W, 3.5, -.3, .18, .28, '#e8a878', fl='#ffd85a')
W.tree(-4.4, -4.4, 1.1); W.tree(4.3, -5.6, 1.1, 'pine'); W.tree(7.6, -9.4, 1.1, 'pine'); W.lamp(-5.3, -1.15, 1.7, BL)
# ── c · sân thi hai làn: bên cam mùa hè, bên xanh mát lạnh
W.zone('c')
W.paving(-3.9, 3.9, -3.2, -.06, 'floortile', '#f4f0e2'); W.paving(-2.85, -.12, -2.5, -.35, 'floortile', '#ffd9a8', .02); W.paving(.12, 2.85, -2.5, -.35, 'floortile', '#b8e2f2', .02)
W.mark('lanam', -1.52, .02, -1.32); W.mark('lanlanh', 1.52, .02, -1.32); W.block(-1.52, -1.35, 1.1, .68); W.block(1.52, -1.35, 1.1, .68); W.mark('chuong', 0, .02, -1.0); W.block(0, -1.0, .2)
W.sign('Làn ấm', (-1.52, .165, -.655), .80, .19, bg='#e0703c', edge='#b0502c'); W.sign('Làn lạnh', (1.52, .165, -.655), .84, .19, bg='#3c8cb4', edge='#2c6488')
YB = .30; W.box((0, YB/2, -2.05), (.72, YB, .62), '#5a9cb8', 'trim'); W.box((0, YB, -2.05), (.80, .05, .70), CR, 'trim'); W.deck(-.38, .38, -2.38, -1.72, YB+.02)
# khán đài: hàng khán giả đất sét phía sau, mái vải hai màu
for s, c0, c1 in ((-1, '#ff9a5c', '#fff4dc'), (1, '#5ab0d8', '#f4fcff')):
    W.awning(s*2.35, 2.42, -3.55, 2.6, 1.0, c0, c1, .34, 8); [W.cyl((s*2.35+q*1.24, 0, -2.62), .045, 2.12, CR, prof='trim', res=.35) for q in (-1, 1)]
    for j in range(2): W.box((s*2.35, .30+.32*j, -3.0-.42*j), (2.5, .60+.64*j if False else .10, .40), ('#ffd0a0' if s < 0 else '#a8d8ee'), 'trim'); W.box((s*2.35, .13+.16*j, -3.0-.42*j), (2.46, .26+.32*j, .34), ('#e88a5c' if s < 0 else '#4a94b4'), 'trim')
    for k in range(6): j = k % 2; folk(W, s*2.35+(-1.0+.4*k), .35+.32*j, -3.0-.42*j, ('#f27a6a', '#5a9cc0', '#ffd45c', '#7cb884', '#c08ad8')[(k*2+(s > 0)) % 5], s=.62, skin=('#f8d6bc', '#e8b48c')[k % 2])
for x, c in ((-3.95, (CO, YE)), (3.95, ('#5a9cc0', '#a8dcf0'))): flagpole(W, x, -2.35, 2.5, c)
W.bunting((-3.95, 2.42, -2.35), (-.06, 2.58, -2.6), 9, .22); W.bunting((.06, 2.58, -2.6), (3.95, 2.42, -2.35), 9, .22)
# góc mùa hè: dù, ghế, cọ chậu · góc mát lạnh: đá xếp, thông
W.cyl((-4.95, 0, -1.55), .03, 1.75, CR, prof='trim', res=.35); W.add([cyl((-4.95, 1.62, -1.55), (-4.95, 2.02, -1.55), .85, .03, n=16)], lambda P, n: np.where((np.sin(np.arctan2(P[:, 2]+1.55, P[:, 0]+4.95-0*W.x0)*8) > 0)[:, None], hexrgb('#ff9a5c'), hexrgb('#fff4dc')), 'trim', res=.9); W.bench(-4.95, -1.4, 1.15, CO); shr(W, -6.2, -1.35, .42, fl='#ffb43c'); pt(W, -4.35, -.35, .2, .32, BL, fl='#ffb43c')
for x, y, z, a in ((4.75, 0, -1.5, 6), (5.3, 0, -1.45, -8), (5.0, .33, -1.48, 3)): ice(x, y, z, .5, .32, .42, a)
W.block(5.0, -1.48, .55, .28); W.clear(4.4, 5.6, -1.8, -1.2); pt(W, 4.35, -.35, .2, .32, BL, fl='#fffaf0'); W.tree(6.2, -2.3, .85, 'pine'); W.tree(7.4, -3.4, 1.1, 'pine'); W.lamp(4.25, -1.05, 1.7, BL) if False else None; W.fence(-6.0, -2.3, -4.3, -2.3, 'hedge'); W.fence(4.3, -2.75, 7.2, -2.75, 'hedge')
W.house(6.0, -6.2, w=3.0, d=2.7, wh=2.1, rh=3.6, wall=('clapboard', '#dcecf4'), roof=('slate', '#7a9cc0')); W.window(5.4, 1.25, -6.2, .7, .8, shutters=BL); W.door(6.6, -6.2, .8, 1.6, CO); W.tree(-3.7, -5.2, 1.1); W.tree(4.2, -5.2, 1.1); W.tree(0, -6.4, 1.25)
W.zone('all', 0); W.orchard(n=5); forest_dry(W, .7, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
