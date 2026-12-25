import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lite import *
W = World('/home/user/book/ch10', zones=dict(a=-12, b=0, c=12), theme='olive', seed=10, path='paving', theme_over=dict(leaf=['#4a8672', '#74a878', '#a4c888', '#d4e4a8'], ground=['#9cc05a', '#bcd872', '#80ac50'], far=['#90b46c', '#bcd488'])); track(W)
CREAM = '#fff0d2'; TERRA = '#ee9070'; STO = '#f3ead6'
def arcade(x0, n, w, z, spring, top, col=CREAM, d=.24, cc='#fbf6ea', skip=()):   # row of round arches on slim columns
    for k in range(n):
        cx = x0 + (k+.5)*w; R = w/2-.09
        poly = [(-w/2, spring), (-R, spring)] + [(-R*math.cos(t), spring+R*math.sin(t)) for t in np.linspace(0, math.pi, 11)[1:-1]] + [(R, spring), (w/2, spring), (w/2, top), (-w/2, top)]
        W.add(extr(poly, d, (cx, 0, z)), col, 'architecture', 'plaster')
    for k in range(n+1):
        if k in skip: continue
        x = x0 + k*w; W.add(lathe([(.13,0), (.13,.1), (.075,.16), (.07,spring-.16), (.12,spring-.04), (.12,spring), (0,spring)], (x,0,z)), cc, 'trim', res=.26); W.block(x, z, .13)
    W.box((x0+n*w/2, top+.04, z), (n*w+.16, .1, d+.12), TRIM, 'trim')
def olivepot(x, z, s=1): pt(W, x, z, .2*s, .3*s, '#e09470', plant='#a8c890', dark='#5c9078')
# ── a · gác sách dưới cây ô liu
W.zone('a')
W.tree(-2.55, -1.55, 1.35); W.bench(-2.35, -.85, 1.25, '#5a94b0'); W.box((-1.95, .5, -.82), (.26, .06, .2), '#e0794f'); W.box((-1.94, .555, -.82), (.22, .05, .17), '#7ab4ec')
W.room(1.0, -.4, w=3.7, d=2.4, h=2.15, wall=('plaster', CREAM), floor=('floortile', '#f6d2b4'), roof=('curvedtile', TERRA), back_window=[(0, 1.3, .9, .85)], side=.55, beam='#fcf8f0')
W.shelf(-.28, -2.62, .95, 1.75, .3, 4, fill='books', col='#e2bc88'); W.shelf(2.28, -2.62, .95, 1.75, .3, 4, fill='books', col='#e2bc88')
W.table(1.0, -1.4, 1.35, .6, .5, id='banDoc', col='#d8a878'); W.chair(.08, -1.75, 55, '#5a86ba'); W.rs.seed(4)
W.add(lathe([(0,0), (.3,0), (.34,.07), (.3,.16), (0,.18)], (2.35, .05, -1.35)), '#5aa8a0', res=.6); W.add(lathe([(0,0), (.26,0), (.3,.06), (.26,.13), (0,.15)], (2.33, .22, -1.36)), '#f2a08c', res=.6)
rug2(W, 1.0, -.86, 2.3, .8, '#e88a7a', '#fff2dc', '#5a9cb4')
W.box((1.0, .24, -2.6), (1.45, .38, .36), '#e2bc88', 'wood'); W.box((1.0, .455, -2.6), (1.5, .06, .4), '#5a9cb4'); W.add([ell((.62, .56, -2.62), .17, .11, .09), ell((1.4, .56, -2.62), .17, .11, .09)], '#f2a08c', res=.45); W.add([ell((.86, .55, -2.6), .14, .1, .08)], '#ffe0a0', res=.45); W.block(1.0, -2.6, .75, .2)   # ghế nệm dưới cửa sổ
W.hanglamp(.1, 1.72, -1.35, '#e8a04c', .36); W.hanglamp(1.95, 1.72, -1.35, '#e8a04c', .36)
W.books(.55, .5, -1.5, 4, 1.0, lying=True); W.vase(.46+.36, .5, -1.6, '#5aa8a0', '#f28aa4', 1.0)
for x, c in ((-.5, '#4a88a6'), (2.5, '#e08a5c')): pt(W, x, -2.62, .1, .14, c, y=1.8)
W.books(-.12, 1.8, -2.62, 4, .95); W.ball((2.12, 1.93, -2.62), .12, lambda P, n: mix('#6ab4dc', '#8ccc78', ss(nz3(P, 9), .0, .25)), res=.55); W.cyl((2.12, 1.8, -2.62), .07, .03, '#a87448')   # quả địa cầu

climb(W, line((2.98, .5, -.34), (2.98, 2.05, -.34), 6)+line((2.9, 2.3, -.2), (1.95, 2.32, -.1), 4), .14, '#f0689c'); climb(W, line((-.98, 1.5, -.34), (-.98, 2.1, -.34), 3)+line((-.9, 2.32, -.2), (-.35, 2.34, -.1), 4), .13, '#f0689c')
# tủ sách nhỏ ngoài vườn
W.cyl((3.72, 0, -.72), .045, .62, '#8e6656', prof='wood'); W.box((3.72, .84, -.72), (.56, .46, .3), '#4a94a8'); W.box((3.72, .85, -.58), (.46, .36, .04), '#fff0d0'); W.add(extr([(-.36,0), (.36,0), (0,.24)], .42, (3.72, 1.07, -.72)), '#e8705c', 'trim'); W.books(3.62, .69, -.545, 5, 1.05); W.books(3.86, .69, -.545, 3, .95); W.block(3.72, -.72, .28, .16)
W.sign('Góc đọc sách', (1.0, 2.36, .02), 1.5, .32, bg='#5a94a8', edge='#3d7084'); W.bunting((-.75, 2.05, -.3), (2.75, 2.05, -.3), 11, .2)
W.house(4.7, -3.6, w=2.9, d=3, wh=2.3, rh=3.7, wall=('stonewall', '#fff0dc'), roof=('curvedtile', TERRA)); W.window(5.3, 1.25, -3.6, .6, .8, shutters=None, flowers=True); W.door(4.25, -3.6, .8, 1.6, '#3c80a6', arch=True)
W.house(-5.4, -4.4, w=3.2, d=3, wh=2.2, rh=3.4, axis='x', wall=('plaster', '#fde4c8'), roof=('curvedtile', '#e8866a'), chimney=(.8, 0)); W.window(-6.1, 1.25, -4.4, .6, .8, shutters='#458a88'); W.door(-4.7, -4.4, .8, 1.6, '#4a88a6')
pt(W, -1.12, -.42, .2, .3, '#4a88a6', fl='#c08ad8'); pt(W, 3.12, -.42, .18, .3, '#4a88a6', fl='#ffd85a'); lemon(W, 4.75, -.95, 1.15); W.fence(-5.6, -1.6, -3.7, -1.6, 'stone'); lemon(W, -4.25, -.78, 1.05); cyp(W, 5.8, -1.7, 1.0); lavrow(W, 3.5, 5.6, -1.75); lavrow(W, -6.0, -3.9, -1.25)
basket(W, -3.25, -.62, .19, .2, fill=('#7a9c4c','#5c7c54','#8c6c94')); basket(W, -1.55, -.92, .15, .17, fill=('#e8705c','#f0b84a'), n=7)
W.lantern(-1.75, 1.75, -1.1, .09, '#f6c860'); W.cyl((-1.75, 1.86, -1.1), .006, .35, '#8e6656')
# ── b · xưởng kính nước Ý
W.zone('b')
W.room(0, -.3, w=5.3, d=2.8, h=2.3, wall=('plaster', '#fdeccb'), floor=('floortile', '#f2ceb0'), roof=('curvedtile', TERRA), back_window=[(-.55, 1.45, .8, .85), (.65, 1.45, .8, .85)], side=.6, posts='#f8ecd4', beam='#4f8ea6')
W.table(-.35, -1.4, 2.3, .66, .54, col='#d8ac7c', leg='#8a7a9c', id='banMai')
W.shelf(-2.05, -2.92, 1.0, 1.65, .3, 4, fill='jars', col='#8fc0c8')
W.table(.02, -2.86, 1.7, .32, .6, col='#d8ac7c', leg='#4f8ea6')   # bàn sát tường: bát cát, bình thuỷ tinh, giá đĩa kính
for x, c in ((-.68, '#f0d9a0'), (-.4, '#e8c890')): W.add(lathe([(.06,0), (.12,.09), (.105,.09), (0,.05)], (x, .6, -2.84)), '#5aa8b8', res=.42); W.add(ell((x, .675, -2.84), .1, .035, .1), c, res=.4)
for x, h, c in ((-.12, .24, '#e88a9c'), (.06, .3, '#5ab0c8'), (.24, .2, '#f2b84c'), (.72, .26, '#9ccc84')): W.add(lathe([(0,0), (.055,0), (.065,h*.4), (.022,h*.72), (.03,h), (0,h)], (x, .6, -2.84)), c, res=.42)
W.box((.48, .63, -2.84), (.26, .05, .12), '#a87448'); W.add([cyl((.4+.08*k, .7, -2.86), (.4+.08*k, .7, -2.835), .06) for k in range(3)], '#bfe8f0', res=.45)
for k in range(6): x = -1.0+.42*k; W.add([cap((x, 1.98, -3.03), (x, 1.84-.06*(k%2), -3.0), .005)], '#6a5c70', res=.25); W.add([cyl((x, 1.75-.06*(k%2), -3.0), (x, 1.75-.06*(k%2), -2.98), .085)], ('#f2a45c','#6cc0d8','#e8889c','#a4d484')[k % 4], res=.5)   # đĩa kính màu treo trước cửa sổ
for k, (a, b) in enumerate(((0, .52), (.12, .6), (.24, .46))): x = -1.42+a; W.add([cap((x, 1.62, -3.05), (x, 1.62-b, -3.05), .013), cap((x-.03, 1.62-b, -3.05), (x+.03, 1.62-b, -3.05), .013)], '#7488a4', res=.3); W.ball((x, 1.66, -3.06), .022, '#a87448', res=.3)   # kìm, kéo, que treo tường
W.lantern(-1.5, 1.72, -1.05, .1, '#f6c860'); W.cyl((-1.5, 1.83, -1.05), .006, .44, '#8e6656'); W.lantern(.95, 1.78, -1.0, .1, '#f6c860'); W.cyl((.95, 1.89, -1.0), .006, .4, '#8e6656')
rug2(W, -.35, -.74, 2.2, .5, '#d88a64', '#fff2dc', '#5a9cb4')
W.sack(-2.28, -1.75, .3); W.sack(-2.3, -1.25, .26, '#f2e4c0'); W.add(lathe([(.11,0), (.15,.24), (.16,.25), (.135,.25), (.1,.03), (0,.03)], (-2.25, .05, -.82)), '#5a9cb4', res=.42); W.add(ell((-2.25, .25, -.82), .13, .015, .13), '#bfe8f4', res=.4); W.block(-2.25, -.82, .16)
W.add([cyl((2.2, .11+.12*j, -1.52+.14*k+.07*(j%2)), (2.55, .11+.12*j, -1.52+.14*k+.07*(j%2)), .065) for j in range(3) for k in range(3-j)], lambda P, n: mix('#b98a64', '#f0d0a0', ss(np.abs(n[:,0]), .6, .9)), 'wood', res=.32); W.block(2.38, -1.36, .2, .24)
fx, fz = 1.78, -2.35   # glass furnace: sculpted brick dome, handled only by the craftsman
W.add(lathe(curve([(.62,0), (.62,.62), (.54,.98), (.32,1.28), (.2,1.42), (.2,2.5), (0,2.5)], 2), (fx, .05, fz)), '#f0b49a', 'stone', 'brick', res=.5); W.cyl((fx, .62, fz), .67, .07, '#d8e0e0', prof='stone', res=.6)
W.add(extr([(-.2,0), (.2,0)]+[(.2*math.cos(t), .2+.2*math.sin(t)) for t in np.linspace(0, math.pi, 9)], .16, (fx-.12, .74, fz+.52), (0, -14, 0)), '#5a4a5c', 'stone'); W.add(extr([(-.15,.03), (.15,.03)]+[(.15*math.cos(t), .19+.15*math.sin(t)) for t in np.linspace(0, math.pi, 9)], .16, (fx-.125, .74, fz+.545), (0, -14, 0)), grad('#ffe070', '#ff8a3c', .76, 1.1), 'prop'); W.block(fx, fz, .68)
for k, (dx, h, c) in enumerate(((0, .22, '#7cc8d8'), (.17, .15, '#f0a8a0'), (.31, .26, '#a8d8a0'))): W.add(lathe([(0,0), (.06,0), (.07,h*.45), (.025,h*.75), (.032,h), (0,h)], (-1.42+dx*.9, .54, -1.56)), c, res=.5)
W.add(lathe([(.1,0), (.16,.12), (.13,.36), (.15,.4), (.11,.4), (0,.3)], (2.38, .05, -.82)), '#4a94a8', res=.45); W.add([cap((2.33+.05*k, .3, -.82), (2.26+.12*k, 1.25+.06*k, -.88), .013) for k in range(3)], '#6a7a94', res=.35); W.add([ball((2.26+.12*k, 1.27+.06*k, -.88), .035) for k in (0, 2)], '#8cd4e0', res=.4); W.block(2.38, -.82, .18)
W.add([box((0, 1.98-.0*k, -3.05+.0), 1.9, .02, .06, .006) for k in range(1)], '#8a7a9c', at=(0, 0, 0))
climb(W, line((-2.78, .4, -.24), (-2.78, 2.2, -.24), 6)+line((-2.7, 2.44, -.1), (-1.75, 2.46, -.02), 4), .14, None)
for k in range(5): x, y = ((-2.72, 1.75), (-2.5, 2.2), (-2.1, 2.26), (-2.82, 1.2), (-1.8, 2.3))[k]; dots(W, [(x+a*.045, y-b*.055, -.0) for b in range(4) for a in ((-1,0,1), (-.5,.5), (-.5,.5), (0,))[b]], .036, '#8c64b0')
W.sign('Xưởng kính nước Ý', (0, 2.62, .04), 2.2, .34, bg='#4f8ea6', edge='#3a6c84')
W.crate(-3.2, -.8, .36, col='#8ab0c4'); W.crate(-3.3, -1.45, .44); W.sack(3.2, -.62, .34); lemon(W, 3.45, -1.3, 1.2); pt(W, -2.95, .0, .16, .24, '#4a88a6', fl='#f29eb6')
tx, tz = 5.0, -5.6   # white round bell tower with arcades, leaning just a little
for k in range(5):
    y = k*1.02; lx = tx+.07*k; W.cyl((lx, y, tz), .86, .96, '#f4ecdc', prof='architecture', tex='plaster', res=.8); W.cyl((lx, y+.94, tz), 1.0, .08, '#fffdf4', prof='trim', res=.5)
    for q in range(6): a = math.pi*(q+.5)/6; W.add(cyl((lx+math.cos(a)*.98, y, tz+math.sin(a)*.98), (lx+math.cos(a)*.98, y+.94, tz+math.sin(a)*.98), .05), '#fffdf6', 'trim', res=.15); q % 2 == 0 and W.box((lx+math.cos(a+.17)*.87, y+.42, tz+math.sin(a+.17)*.87), (.2, .56, .03), '#8fb0c8', 'trim', rot=(0, 90-math.degrees(a+.17), 0))
W.cyl((tx+.37, 5.1, tz), .62, .7, '#f4ecdc', prof='architecture', tex='plaster', res=.7); W.add(lathe([(.72,0), (0,.36)], (tx+.38, 5.8, tz)), TERRA, 'roof', res=.6); W.block(tx, tz, 1.0); W.clear(tx-1, tx+1, tz-1, tz+1)
W.house(-5.0, -3.5, w=3.0, d=3, wh=2.5, rh=3.6, axis='x', wall=('plaster', '#f8d2b4'), roof=('curvedtile', '#e8866a')); W.window(-5.7, 1.4, -3.5, .6, .85, shutters='#458a88', flowers=True); W.door(-4.4, -3.5, .8, 1.7, '#3c80a6', arch=True)
cyp(W, 3.75, -2.7, 1.0); cyp(W, 6.2, -2.3, 1.15); W.bench(-4.6, -1.0, 1.2, '#5a94b0'); lavrow(W, 4.1, 6.4, -1.45); lavrow(W, -6.6, -5.4, -1.6)
hx, hz = 4.7, -.86   # xe đẩy tay chở bình kính lót rơm
W.box((hx, .42, hz), (.95, .06, .46), '#c89060', 'wood'); [W.box((hx, .53, hz+s*.22), (.95, .18, .03), '#5a9cb4', 'wood') for s in (-1, 1)]; W.add([cap((hx-.45, .44, hz+s*.18), (hx-.95, .62, hz+s*.18), .022) for s in (-1, 1)] + [cap((hx-.4, .42, hz+s*.18), (hx-.4, 0, hz+s*.18), .024) for s in (-1, 1)], '#a87448', res=.32)
for s in (-1, 1): W.add(ring((hx+.2, .25, hz+s*.28), .22, .026, axis='z', n=14), '#8e6656', res=.32); W.add([cap((hx+.2-.2*math.cos(a), .25-.2*math.sin(a), hz+s*.28), (hx+.2+.2*math.cos(a), .25+.2*math.sin(a), hz+s*.28), .014) for a in (0, 1.05, 2.1)], '#b88a5e', res=.25)
W.add([ell((hx-.2, .5, hz), .28, .1, .19), ell((hx+.22, .5, hz), .26, .1, .19)], '#f2d68c', res=.45)
for dx, h, c in ((-.3, .3, '#5ab0c8'), (-.08, .24, '#e88a9c'), (.13, .32, '#9ccc84'), (.33, .22, '#f2b84c')): W.add(lathe([(0,0), (.07,0), (.085,h*.45), (.03,h*.75), (.042,h), (0,h)], (hx+dx, .55, hz)), c, res=.45)
W.block(hx-.05, hz, .55, .32); W.clear(hx-.9, hx+.55, hz-.35, hz+.35)

# ── c · hành lang tu viện
W.zone('c')
W.mesh([(-3.4,0,-2.9), (3.4,0,-2.9), (3.4,2.5,-2.9), (-3.4,2.5,-2.9)], [(0,1,2,3)], '#fdf0d8', 'architecture', 'plaster', flip_to=(0,0,1)); W.paving(-3.4, 3.4, -2.9, -.75, 'floortile', '#f4d8bc', .05); W.deck(-3.4, 3.4, -2.9, -.75, .05); W.block(0, -2.95, 3.4, .1); W.clear(-3.5, 3.5, -3, -.6)
W.box((0, .02, -.72), (6.9, .1, .1), STONE, 'stone')
arcade(-3.3, 2, 1.12, -.85, 1.32, 2.16); arcade(1.06, 2, 1.12, -.85, 1.32, 2.16); W.box((0, 2.05, -.85), (2.12, .2, .2), '#4f8ea6', 'trim'); W.box((0, 2.2, -.85), (2.3, .1, .36), TRIM, 'trim')
W._rp = 'roofo'; V_ = [(-3.6,3.0,-3.1), (3.6,3.0,-3.1), (3.6,2.3,-.5), (-3.6,2.3,-.5)]; V_ += [(a, b-.1, c) for a, b, c in V_]; W.mesh(V_, [(0,3,2,1), (4,5,6,7), (3,7,6,2), (0,4,7,3), (1,2,6,5)], TERRA, 'roofo', 'curvedtile', [(v[0]/1.5, 0 if i % 4 < 2 else -1.8) for i, v in enumerate(V_)], flip_to=None); W._rp = 'roof'
for x in (-2.75, -1.62, 1.62, 2.75): W.window(x, 1.35, -2.9, .5, .8, arch=True, glow=True)
W.box((0, 1.56, -2.88), (1.62, 1.06, .05), '#c89a52', 'trim'); W.box((0, 1.56, -2.86), (1.48, .92, .04), '#9cd4ea', 'trim'); q_ = -2.835   # tranh tường: đồi ô liu, nhà nguyện, mặt trời
W.add([ell((-.34, 1.24, q_), .36, .13, .008), ell((.36, 1.26, q_), .36, .16, .009)], '#8cc070', res=.5); W.add([ell((0, 1.18, q_+.006), .68, .08, .01)], '#b4d880', res=.5); W.box((0, 1.03, -2.86), (1.6, .16, .05), '#c89a52', 'trim'); W.add([cyl((.42, 1.82, q_), (.42, 1.82, q_+.015), .09)], '#ffd25a', res=.6)
W.box((-.02, 1.36, q_), (.26, .22, .02), '#fff4e0', 'trim'); W.add(extr([(-.17,0), (.17,0), (0,.13)], .024, (-.02, 1.47, q_)), '#e8705c', 'trim'); W.box((.16, 1.43, q_), (.1, .36, .02), '#fff4e0', 'trim'); W.add(extr([(-.07,0), (.07,0), (0,.09)], .024, (.16, 1.61, q_)), '#e8705c', 'trim')
for x, y, r in ((-.52, 1.42, .09), (-.3, 1.36, .07), (.42, 1.44, .08), (.6, 1.4, .07)): W.box((x, y-.08, q_+.004), (.02, .12, .015), '#8e6656', 'trim'); W.add([ell((x, y+.02, q_+.01), r, r*.85, .012)], '#4f9a68', res=.45)
W.shelf(-2.2, -2.7, 1.5, 1.0, .26, 2, fill='books', col='#d8ac7c'); W.books(-2.6, 1.0, -2.68, 4, 1.0, lying=True); W.books(-1.78, 1.0, -2.68, 4, 1.05); [scroll(W, -2.2+.05*(k%2), 1.0+.055*(k//2), -2.72+.07*(k%2), .26, .03, 8, ('#c8604c','#4a88a6','#e0a84c')[k]) for k in range(3)]
rug2(W, 0, -1.45, 3.0, .7, '#c8607a', '#fff2dc', '#4f7cac')
W.box((0, .3, -2.62), (1.3, .07, .34), '#d8ac7c', 'wood'); [W.box((s*.5, .16, -2.62), (.09, .24, .3), '#8a7a9c') for s in (-1, 1)]; W.add([ell((s*.3, .38, -2.62), .24, .06, .15) for s in (-1, 1)], '#5a9cb4', res=.45); W.block(0, -2.62, .65, .2)
for x in (-1.08, 1.02):   # giá nến sắt
    W.add([cap((x, .05, -2.5), (x, 1.12, -2.5), .018), cap((x-.13, 1.12, -2.5), (x+.13, 1.12, -2.5), .014)] + [cap((x, .2, -2.5), (x+.13*math.cos(a), .05, -2.5+.13*math.sin(a)), .014) for a in (.5, 2.6, 4.7)], '#5c6a84', res=.32); W.add([cyl((x+d, 1.13, -2.5), (x+d, 1.27, -2.5), .024) for d in (-.12, 0, .12)], '#fff4d8', res=.35); W.add([ell((x+d, 1.3, -2.5), .014, .03, .014) for d in (-.12, 0, .12)], '#ffc04c', res=.3); W.block(x, -2.5, .1)
for x in (-2.2, 2.2): W.lantern(x, 1.62, -1.35, .11, '#f6c860'); W.cyl((x, 1.74, -1.35), .006, .7, '#8e6656')
W.add(lathe([(.14,0), (.18,.24), (.19,.27), (.16,.27), (.13,.05), (0,.05)], (2.95, .05, -1.35)), '#d8a868', res=.42); [W.add([cap((2.95+.07*math.cos(k*1.3), .12, -1.35+.07*math.sin(k*1.3)), (2.95+.13*math.cos(k*1.3), .62+.05*(k%2), -1.37+.1*math.sin(k*1.3)), .026)], '#fbf0d4', res=.32) for k in range(5)]; W.block(2.95, -1.35, .2)
W.table(1.75, -2.3, 1.3, .5, .52, id='banChep', col='#d8ac7c', leg='#8a7a9c')
W.add([lathe([(0,0), (.045,0), (.05,.06), (.02,.085), (.022,.1), (0,.1)], (1.4, .52, -2.25))], '#3f7ea0', res=.6); W.add([cap((1.41, .6, -2.25), (1.52, .85, -2.27), .008, .022)], '#fffaf0', res=.6); W.box((1.9, .55, -2.25), (.36, .05, .26), '#c8604c'); W.box((1.9, .585, -2.25), (.33, .03, .24), '#fff6dc'); W.chair(1.75, -1.82, 180, '#5a86ba', .9); W.vase(2.28, .52, -2.35, '#5a9cb4', '#fff4ea', 1.0); scroll(W, 2.12, .52, -2.17, .2, .024, 70)
# nhà nguyện + tháp chuông, giếng, vườn trong sân
W.house(-1.2, -4.2, w=3.6, d=4.6, wh=3.0, rh=4.2, wall=('plaster', '#fff4e0'), roof=('curvedtile', TERRA)); W.add(cyl((-1.2, 3.42, -4.2), (-1.2, 3.42, -4.15), .36), '#fffdf6', 'trim', res=.6); W.add(cyl((-1.2, 3.42, -4.2), (-1.2, 3.42, -4.12), .27), '#7cb4d4', 'trim', res=.6)
W.box((2.6, 2.3, -5.2), (1.2, 4.6, 1.2), '#fbe6c8', prof='architecture', tex='plaster'); W.add(extr([(-.8,0), (.8,0), (0,.7)], 1.5, (2.6, 4.6, -5.2)), TERRA, 'roof', 'curvedtile'); W.box((2.6, 3.9, -4.59), (.56, .8, .04), '#6a94b4', 'trim'); W.ball((2.6, 3.8, -4.56), .17, '#f0c050', sy=1.1)
W.add(lathe([(.42,0), (.42,.5), (.48,.52), (.48,.6), (.36,.6), (.36,.3), (0,.3)], (4.4, 0, -1.2)), '#f0e4cc', 'stone', 'stonewall', res=.4); W.add([cap((4.4+s*.4, .55, -1.2), (4.4+s*.4, 1.4, -1.2), .035) for s in (-1, 1)] + [cap((3.95, 1.42, -1.2), (4.85, 1.42, -1.2), .035)], '#7a8ca8', res=.4); W.add(lathe([(0,0), (.09,0), (.12,.17), (.1,.17), (0,.04)], (4.4, .82, -1.2)), '#4a88a6', res=.3); W.cyl((4.4, 1.0, -1.2), .01, .42, '#e0cc98'); W.block(4.4, -1.2, .5); W.clear(3.9, 4.9, -1.7, -.7)
W.sign('Hành lang tu viện', (0, 2.5, -.58), 2.1, .34, bg='#4f8ea6', edge='#3a6c84')
climb(W, line((-3.42, .5, -.72), (-3.42, 1.9, -.72), 6)+line((-3.3, 2.18, -.66), (-2.3, 2.2, -.66), 4), .12, '#fff0f4'); climb(W, line((3.42, .5, -.72), (3.42, 1.9, -.72), 6)+line((3.3, 2.18, -.66), (2.3, 2.2, -.66), 4), .12, '#f07a9c')
herbbed(W, -4.75, -1.15, 1.5, .6); herbbed(W, 5.75, -1.15, 1.3, .6, cols=('#fff0c8','#a98ae0')); lemon(W, 3.72, -1.25, 1.0, fr='#ffa64a')
W.fence(-5.8, -1.9, -3.9, -1.9, 'hedge'); W.fence(5.0, -1.9, 6.6, -1.9, 'hedge'); cyp(W, -4.35, -2.9, 1.2); cyp(W, -5.9, -3.3, 1.35); cyp(W, 5.8, -2.6, 1.25); olivepot(-3.75, -.75, 1.2); pt(W, 3.72, -.45, .2, .3, '#4a88a6', fl='#c08ad8'); 
W.zone('all', 0); W.orchard(n=3); W.forest(); W.mountains('soft'); W.bush(-18.2, -1.7, .5); W.bush(18.6, -1.6, .5)
slim(W, 1.0); os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
