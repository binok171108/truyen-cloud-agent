import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from kitchen import *
W = World('/home/user/book/ch12', zones=dict(a=-12.5, b=0, c=12.5), theme='city', seed=12, path='brick'); W_init(W)
CR, BL, TE, CO, YE, VA, TER = '#fffaf0', '#3c80a6', '#458a88', '#f0826c', '#f2b84c', '#ffe3a4', '#e88a68'
r = random.Random(12)
CRUST = lambda P, n: mix('#c4783c', '#ffd890', ss(n[:, 1]+nz3(P, 22)*.35, -.3, .95))
LAN = ['#f0604c', '#ffc84a', '#4aa8c0', '#f28ab0', '#9a7cd0', '#7cc070']
def loaf(x, y, z, k='tron', s=1.0, yaw=0):
    if k == 'tron': p, c = [ell((0, .062*s, 0), .115*s, .075*s, .10*s)], [cap((-.05*s, .135*s, .02*s*q), (.05*s, .135*s, .02*s*q), .007*s) for q in (-1, 1.6)]
    elif k == 'dai': p, c = [cap((-.20*s, .042*s, 0), (.20*s, .042*s, 0), .044*s)], [cap(((q*.1-.02)*s, .084*s, -.018*s), ((q*.1+.02)*s, .084*s, .018*s), .007*s) for q in (-1, 0, 1)]
    else: p, c = [ell((q*.07*s, .06*s, 0), .062*s, .07*s, .075*s) for q in (-1, 0, 1)], []
    W.add(p, CRUST, at=(x, y, z), yaw=yaw, res=.30, bake=False)
    if c and k == 'dai': W.add(c, '#ffeec4', at=(x, y, z), yaw=yaw, res=.2, bake=False)
GLOW = [False]
def den(x, y, z, r_=.13, c=LAN[0], L=.14):   # đèn lồng vải phố cổ, có tua: một lưới nhẹ
    n = 8; pf = [(.0, 1.24), (.5, 1.24), (.5, 1.0), (.88, .52), (1.0, 0), (.88, -.52), (.5, -1.0), (.5, -1.24), (.12, -1.24), (.2, -2.0), (0, -2.0)]
    V, F = [], []
    for q, h in pf: V += [(x+q*r_*math.cos(2*math.pi*k/n), y+h*r_*.95, z+q*r_*math.sin(2*math.pi*k/n)) for k in range(n)]
    for j in range(len(pf)-1): F += [(j*n+k, j*n+(k+1) % n, (j+1)*n+(k+1) % n, (j+1)*n+k) for k in range(n)] if 0 < j < len(pf)-2 else [(j*n+k, j*n+(k+1) % n, (j+1)*n+k) for k in range(n)] if False else [(j*n+k, j*n+(k+1) % n, (j+1)*n+(k+1) % n, (j+1)*n+k) for k in range(n)]
    def col(P, m): h = (P[:, 1]-y)/r_/.95; b = mix(shade(c, .12), '#fff0c8', ss(m[:, 1]*.5+m[:, 2]*.45, .0, 1.2)*.6); return np.where(((np.abs(h) > .97) & (np.abs(h) < 1.3))[:, None], hexrgb('#e8b04c'), b)
    W.mesh(V, F, col, 'prop', bake=False, smooth_=True)
    if L > .1: W.add([cap((x, y+r_*1.2, z), (x, y+r_*1.2+L, z), .007)], '#8e6656', res=.2)
    if GLOW[0]: b_ = 2*n; g = 1.04; W.mesh([(x+q*r_*g*math.cos(2*math.pi*k/n), y+h*r_*.95, z+q*r_*g*math.sin(2*math.pi*k/n)) for q, h in pf[2:7] for k in range(n)], [(j*n+k, j*n+(k+1) % n, (j+1)*n+(k+1) % n, (j+1)*n+k) for j in range(4) for k in range(n)], tex_hex(mix(c, '#ffd890', np.array([.5]))[0]), 'glow', bake=False, smooth_=True)
def day(p0, p1, n, sag=.16, r_=.10, k0=0):   # dây đèn lồng
    q = [tuple(p0[i]+(p1[i]-p0[i])*t-(sag*math.sin(math.pi*t) if i == 1 else 0) for i in range(3)) for t in np.linspace(0, 1, n+1)]; W.add(tube(q, .009), '#8e6656', res=.2); [den(a[0], a[1]-r_*1.7, a[2], r_*(1+.18*(k % 2)), LAN[(k+k0) % 6], .03) for k, a in enumerate(q[1:-1])]
def cuaso(x, y, z, w, h, sh, gl=None):   # cửa sổ nhẹ: khung, kính, hai cánh chớp
    W.box((x, y, z+.02), (w+.12, h+.12, .05), CR, 'trim'); W.box((x, y, z+.035), (w, h, .05), '#a4d8ec', 'trim'); W.box((x, y, z+.055), (.035, h, .03), CR, 'trim'); W.box((x, y+h*.12, z+.055), (w, .035, .03), CR, 'trim')
    if gl: W.box((x, y, z+.045), (w, h, .045), '#ffd486', 'glow')
    for s in (-1, 1): W.box((x+s*(w*.75+.07), y, z+.05), (w*.46, h+.08, .05), sh, 'trim'); W.mesh([(x+s*(w*.75+.07)+q*w*.17, y+h*.5*e, z+.078) for q, e in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 2, 3)], lambda P, n: mix(sh, '#ffffff', .22*np.ones(len(P))), 'trim', flip_to=(0, 0, 1), bake=False)
def cuadi(x, z, w, h, c):   # cửa đi hai cánh
    W.box((x, h/2+.03, z+.02), (w+.16, h+.1, .05), CR, 'trim'); [W.box((x+s*w*.25, h/2, z+.045), (w*.47, h, .05), c, 'trim') for s in (-1, 1)]; W.box((x, h+.2, z+.06), (w+.3, .07, .22), '#e88a68', 'trim')
def nha(x, z, w, d, wh, rh, wall, sh, dr, win=2, roof=TER, axis='x', gl=None, dx=0):   # nhà ống phố cổ: tường vàng, mái ngói âm dương, cửa chớp
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, axis=axis, wall=('plaster', wall), roof=('curvedtile', roof), curve_=.35, ridge='#b8604c'); W.box((x, .16, z+.02), (w+.04, .32, .05), '#e8c890', 'stone')
    cuadi(x+dx, z, .78, 1.6, dr); [cuaso(x+dx+s*(w*.33), 1.25, z, .5, .72, sh, gl) for s in ((-1, 1) if win == 2 else (win,))]
# ── a · hiên ăn sáng phố cổ
W.zone('a')
W.paving(-7.0, 6.9, -3.7, -.12, 'paving', '#f8e6d2')
W.room(-.55, -.5, w=4.7, d=2.35, h=2.3, wall=('plaster', VA), floor=('floortile', '#f4cfb4'), roof=('curvedtile', TER), rtype='shed', back_window=[(-1.55, 1.46, .72, .8)], side=.5, posts='#4a94a0', beam='#3c808e', ridge='#b8604c'); ZB = -2.85+.04
W.box((-.55, .42, ZB+.005), (4.66, .84, .03), '#7cc0bc', 'architecture', 'plaster'); W.box((-.55, .86, ZB+.02), (4.66, .06, .06), CR, 'trim')   # chân tường xanh ngọc
W.door(-.55, ZB-.02, 1.0, 1.72, TE); W.box((-.55, .9, ZB+.045), (.03, 1.7, .03), CR, 'trim'); [W.box((-.55+s*.25, y, ZB+.05), (.36, .42, .02), '#62aca6', 'trim') for s in (-1, 1) for y in (.5, 1.05, 1.5)]
W.add([box((-.55, 2.02, ZB+.04), .42, .11, .02, .01)], '#c8503c', res=.5); dots(W, [(-.55+dx, 2.02, ZB+.07) for dx in (-.24, 0, .24)], .045, '#ffd86a')   # hoành phi và mắt cửa
W.curtain(-2.1, 1.46, ZB, .72, .8, CO); W.picture(-1.42, 1.5, ZB, .36, .46, 'boat'); W.clock(.28, 1.75, ZB, .14, '#4a94a0')
YC = counter(W, 1.12, -2.56, w=1.35, h=.74, col='#5fa8b8', doors=3, d=.44, sink=False); W.wallshelf(1.15, 1.24, ZB, 1.15, 'jars'); W.wallshelf(1.15, 1.62, ZB, 1.15, 'pots')
jug(W, .72, YC, -2.52, 1.1, '#f2b84c'); bowl(W, 1.02, YC, -2.5, .12, CO, '#f8c060'); vz(W, 1.55, YC, -2.6, '#7ab8c8', '#ffd85a', 1.0); [loaf(1.26+.03*i, YC+.02+.07*i, -2.46, 'dai', .8, 12*i-10) for i in range(2)]
W.shelf(-2.52, -2.56, .56, 1.15, .28, 3, fill='pots', col='#e8c08c')
[den(x, 1.86, -.62, .15, c, .2) for x, c in ((-2.35, LAN[0]), (-1.45, LAN[1]), (.35, LAN[2]), (1.25, LAN[3]))]
W.table(-.55, -1.32, 1.42, 1.42, .52, col='#e8b478', leg='#4a94a0', round_=True, id='ban'); W.block(-.55, -1.32, .66); W.add([ring((-.55, .55, -1.32), .71, .022, n=30)], '#4a94a0', 'trim', res=.4)
def am(x, y, z, c='#4aa4b4'): W.add([ell((x, y+.075, z), .085, .072, .085), cyl((x, y, z), (x, y+.02, z), .05), ball((x, y+.158, z), .016)], c, res=.6); W.add([cap((x+.07, y+.07, z), (x+.14, y+.125, z), .022, .012), ring((x-.09, y+.08, z), .042, .011, axis='z', n=12)], '#fff4dc', res=.35)
def ly(x, y, z, c=CR, f='#c8803c'): W.add([cyl((x, y, z), (x, y+.06, z), .034, .042)], c, res=.45); W.add([cyl((x, y+.056, z), (x, y+.062, z), .036)], f, res=.4)
def mut(x, y, z, c): W.add([cyl((x, y, z), (x, y+.085, z), .045)], c, res=.45); W.add([cyl((x, y+.085, z), (x, y+.11, z), .048)], CR, res=.4)
Y0 = .52; am(-1.02, Y0, -1.55); ly(-.86, Y0, -1.36); mut(-.10, Y0, -1.62, '#e8485c'); mut(-.22, Y0, -1.74, '#f2a83c'); ly(-.02, Y0, -1.42)
stool(W, -1.62, -1.62, CO, .36); stool(W, .55, -1.72, '#5a86ba', .36); stool(W, -1.5, -.95, '#5a86ba', .30) if False else None
climb(W, line((2.02, .25, -.40), (1.94, 2.1, -.34), 13)+line((1.8, 2.28, -.2), (.3, 2.46, -.06), 8), .135, '#f0609c', n=2)   # hoa giấy
W.sign('Hiên ăn sáng', (-1.7, 2.56, .02), 1.5, .32, bg='#3c8a94', edge='#2a646c')
# phải: Kính Mờ, chậu hoa, xe đạp bánh mì trước nhà vàng nhỏ
W.mark('gia', 2.72, .02, -.72); pt(W, 3.72, -.55, .24, .34, '#3f86a4', fl=None, plant='#8cc860'); W.mark('chau', 3.72, .34, -.55)
nha(4.25, -2.35, 2.9, 2.4, 2.2, 3.35, '#cfeae0', CO, BL, 2, '#dc7a5c')
W.awning(4.25, 1.98, -2.32, 2.5, .55, '#4aa0b4', CR, drop=.22, n=8); bike(W, 5.15, 0, -.95, 1.05, '#4aa0b4', 0); wbasket(W, 5.75, -.95, .16, .18, fill=None, y=.62); [W.add([cap((5.70+.05*i, .74, -.95+.03*(i % 2)), (5.62+.09*i, 1.10-.03*(i % 2), -.97), .036)], CRUST, res=.4) for i in range(4)]; W.block(5.2, -.95, .7, .2)
day((1.95, 2.52, -.4), (5.9, 2.38, -2.1), 7, .22, .11, 1)
# trái: nhà phố vàng hai tầng có ban công, bàn ăn sáng thứ hai
nha(-4.55, -2.0, 2.6, 2.7, 2.75, 3.9, '#ffd88c', TE, '#c8604c', -1, TER, dx=.35)
W.box((-4.55, 1.98, -1.8), (2.5, .07, .42), '#4a94a0', 'trim'); baluster(W, -5.75, -3.35, -1.62, 2.0, .34, CR, .2); W.window(-5.2, 2.42, -2.0, .5, .5) if False else None
climb(W, line((-5.7, 2.1, -1.55), (-3.4, 2.1, -1.55), 9), .13, '#f0609c', n=4)
W.table(-3.75, -.92, .8, .8, .48, col='#e8b478', leg='#4a94a0', round_=True, id='banphu'); am(-3.85, .48, -.98, CO); ly(-3.62, .48, -.82); W.block(-3.75, -.92, .42); stool(W, -4.42, -.95, YE, .32)
day((-2.95, 2.5, -.4), (-6.6, 2.3, -.9), 6, .2, .11, 3); W.cyl((-6.6, 0, -.9), .035, 2.35, '#4a94a0', prof='trim', res=.3); W.block(-6.6, -.9, .08); pt(W, -5.75, -1.35, .22, .34, '#3f86a4', fl='#ffd85a'); pt(W, -2.95, -.32, .19, .3, '#e08a64', fl='#ffd85a')
nha(7.6, -4.3, 2.8, 2.6, 2.3, 3.5, '#ffdf98', TE, CO, 2)
nha(.5, -6.6, 3.0, 2.6, 2.5, 3.8, '#cfe4ee', CO, BL, 2); W.tree(2.5, -4.9, 1.15); W.tree(-2.9, -5.2, 1.15); W.tree(-6.1, -4.9, 1.1); palm(W, 6.7, -2.9, 1.05)
# ── b · lò nướng của bác Bảy
W.zone('b')
W.paving(-6.2, 6.2, -3.3, -.12, 'paving', '#dcebec')
XL, ZL = -1.6, -.98   # tâm miệng lò, mặt trước
def lo():
    BR = lambda P, n: mix('#e8a080', '#ffd8bc', ss(nz3(P, 9)*.6+n[:, 1]*.4, -.4, .9))
    W.box((XL, .36, ZL-.80), (2.3, .72, 1.6), '#a4d4d8', 'stone', 'brick'); W.box((XL, .75, ZL-.78), (2.44, .08, 1.76), '#8cb8c8', 'stone')
    W.add(ell((XL, .74, ZL-1.02), 1.10, 1.12, .74), lambda P, n: mix('#f6c8a4', '#fff8ea', ss(n[:, 1]*.8+n[:, 2]*.4+nz3(P, 4)*.25, -.5, .8)), 'stone', res=1.0)
    R, H, n = .47, .30, 14   # vòm cửa: bán kính, chân vòm
    pr = [(R, 0), (R, H*.5)]+[(R*math.cos(a), H+R*math.sin(a)) for a in np.linspace(0, math.pi, n)]+[(-R, H*.5), (-R, 0)]
    def dai_(k, z0, z1, k2, col, prof, flip, bake=True):   # dải giữa hai đường vòm
        A_ = [(XL+x*k, .79+y*(k if y else 1), z0) for x, y in pr]; B_ = [(XL+x*k2, .79+y*(k2 if y else 1), z1) for x, y in pr]; m = len(pr)
        W.mesh(A_+B_, [(i, i+1, m+i+1, m+i) for i in range(m-1)], col, prof, bake=bake, smooth_=False, flip_to=flip)
    def strip(k, z0, z1, col, inward, prof='stone'):
        for i in range(len(pr)-1):
            (xa, ya), (xb, yb) = pr[i], pr[i+1]; q = [(XL+xa*k, .79+ya*k, z1), (XL+xb*k, .79+yb*k, z1), (XL+xb*k, .79+yb*k, z0), (XL+xa*k, .79+ya*k, z0)]; mx_, my_ = (xa+xb)/2, (ya+yb)/2-H*.6; s = -1 if inward else 1
            W.mesh(q, [(0, 1, 2, 3)], col, prof, flip_to=(s*mx_, s*my_, 0), bake=False)
    strip(1.0, ZL-.34, ZL+.02, '#f0a070', True, 'trim'); strip(1.36, ZL-1.0, ZL+.02, '#fff0dc', False)
    dai_(1.0, ZL+.02, ZL+.02, 1.36, '#f0906c', 'stone', (0, 0, 1))
    for i, a in enumerate(np.linspace(.10, math.pi-.10, 11)):   # gạch vòm
        c, s = math.cos(a), math.sin(a); W.box((XL+c*R*1.19, .79+(H+s*R)*1.0+s*R*.19-.0, ZL+.035), (.17, .13, .05), ('#e8765c', '#f4a07c')[i % 2], 'trim', rot=(0, 0, math.degrees(a)))
    m = len(pr); W.mesh([(XL+x, .79+y, ZL-.33) for x, y in pr], [tuple(range(m))], lambda P, n: mix('#ffb048', '#d8583c', ss(np.hypot(P[:, 0]-XL-W.x0, P[:, 1]-.86), .1, .75)), 'trim', flip_to=(0, 0, 1), bake=False)
    W.mesh([(XL-R, .792, ZL+.02), (XL+R, .792, ZL+.02), (XL+R, .792, ZL-.33), (XL-R, .792, ZL-.33)], [(0, 1, 2, 3)], '#f0b88c', 'trim', flip_to=(0, 1, 0), bake=False)
    for dx, h, c in ((-.36, .20, '#ff8a3c'), (-.27, .28, '#ffc04a'), (.27, .26, '#ffc04a'), (.36, .20, '#ff8a3c'), (-.17, .2, '#ffe07a'), (.17, .2, '#ffe07a')): W.add(ell((XL+dx, .80+h*.45, ZL-.27), .065, h*.55, .03), c, res=.4, bake=False); W.add(ell((XL+dx, .80+h*.45, ZL-.268), .067, h*.56, .032), c, 'glow', res=.4)
    [W.add([cap((XL+dx-.10, .825, ZL-.26), (XL+dx+.10, .815, ZL-.22), .035)], '#9a6450', res=.35) for dx in (-.32, .32)]
    W.cyl((XL+.25, 1.62, ZL-1.05), .15, .82, '#fff0dc', prof='stone', res=.6); W.cyl((XL+.25, 2.40, ZL-1.05), .20, .09, '#e8765c', res=.5); W.add([cyl((XL+.25, 2.49, ZL-1.05), (XL+.25, 2.60, ZL-1.05), .17, .02)], '#4a94a0', res=.5)
    W.box((XL-1.02, 1.12, ZL-.02), (.05, .62, .42), '#5c7088', 'trim', rot=(0, 0, 0)); W.block(XL, ZL-.8, 1.2, .84)   # cánh cửa sắt mở
lo(); W.mark('lo', XL, .792, ZL-.13)
logs(W, XL-.62, ZL+.10, .62, 3, .07, .3); W.block(XL-.62, ZL+.1, .36, .2)
W.mesh([(-2.9, .02, -.36), (.02, .02, -.36), (.02, .02, -.45), (-2.9, .02, -.45)], [(0, 1, 2, 3)], '#f0503c', 'trim', flip_to=(0, 1, 0), bake=False); W.mesh([(-2.9, .02, -.36), (-2.81, .02, -.36), (-2.81, .02, -2.4), (-2.9, .02, -2.4)], [(0, 1, 2, 3)], '#f0503c', 'trim', flip_to=(0, 1, 0), bake=False)
# mái hiên làm bánh bên phải
W.room(2.3, -.62, w=3.5, d=2.15, h=2.1, wall=('plaster', '#cdeae4'), floor=('floortile', '#f2dcc0'), roof=('curvedtile', '#5aa0b4'), rtype='shed', back_window=[(-.95, 1.42, .7, .7)], side=False, posts=CR, beam='#e8a04c'); ZN = -2.77+.04
W.table(1.98, -1.32, 2.2, .66, .55, col='#f0cfa0', leg='#4a94a0', id='banthu')
W.shelf(2.55, -2.42, 1.0, 1.72, .30, 4, fill='none', col='#e8c08c')
for j, y in enumerate((.10, .50, .92, 1.33)): [loaf(2.25+.30*i, y+.02, -2.36, ('goi', 'tron', 'goi', 'tron')[j], 1.05, 8*(i-1)) for i in range(3)]
[loaf(2.4+.32*i, 1.76, -2.40, 'dai', .9, 10-16*i) for i in range(2)]
W.shelf(3.62, -2.42, .7, 1.2, .3, 3, fill='jars', col='#e8c08c'); W.picture(3.5, 1.56, ZN, .5, .4, 'hill'); W.curtain(1.35, 1.42, ZN, .7, .7, YE); W.crate(1.05, -2.35, .4, col='#5aa0bc') if False else None
YB = counter(W, 1.35, -2.5, w=1.1, h=.68, col='#f0987c', doors=3, d=.4, sink=False); mixbowl(W, 1.1, YB, -2.46); W.add([cap((1.38, YB+.05, -2.44), (1.72, YB+.05, -2.40), .035), cap((1.33, YB+.05, -2.445), (1.77, YB+.05, -2.395), .016)], '#d8a468', res=.45)
lampL(W, 1.4, 1.72, -1.5, CO, .32); lampL(W, 2.9, 1.72, -1.5, CO, .32); W.bunting((.6, 1.98, -.52), (4.0, 1.98, -.52), 12, .15)
# giá gỗ dựng ba lát bánh trên bàn, có bảng tên
W.box((1.98, .565, -1.30), (2.06, .03, .22), '#5aa4b8', 'trim'); W.box((1.98, .60, -1.20), (2.06, .05, .025), '#4a94a0', 'trim')
for i, t in enumerate(('Để ngoài', 'Vàng nâu', 'Quá lâu')): W.sign(t, (1.33+.52*i, .47, -.965), .40, .14, bg=('#6aa8c0', '#d8903c', '#6a5a68')[i], edge=('#4a88a0', '#a8682c', '#4a3c4a')[i]); W.mark(f'gia{i+1}', 1.33+.52*i, .58, -1.30)
W.mark('gia4', 2.86, .58, -1.30)
def catgio(x, y, z, s=1.0): W.add([cyl((x, y, z), (x, y+.018*s, z), .06*s), cyl((x, y+.202*s, z), (x, y+.22*s, z), .06*s)]+[cap((x+.048*s*math.cos(a), y+.01, z+.048*s*math.sin(a)), (x+.048*s*math.cos(a), y+.21*s, z+.048*s*math.sin(a)), .006*s) for a in (.5, 2.6, 4.7)], '#c8803c', res=.45); W.add([lathe([(0, .018*s), (.036*s, .03*s), (.036*s, .07*s), (.008*s, .11*s), (.036*s, .15*s), (.036*s, .19*s), (0, .2*s)], (x, y, z))], lambda P, n: np.where((P[:, 1] < y+.06*s)[:, None], hexrgb('#f8c45c'), hexrgb('#dff2f8')), res=.5)
catgio(1.62, YB, -2.44, 1.25)
W.sack(.55, -2.55, .42); W.sack(.62, -2.1, .34, col='#f6e8c8') if False else None; wbasket(W, 4.35, -.95, .24, .3, fill=None); [W.add([cap((4.35+.06*math.cos(k*1.3), .16, -.95+.06*math.sin(k*1.3)), (4.35+.17*math.cos(k*1.3), .66-.03*(k % 3), -.95+.1*math.sin(k*1.3)), .042)], CRUST, res=.42) for k in range(5)]; W.block(4.35, -.95, .26)
W.sign('Lò bánh bác Bảy', (2.3, 2.42, .06), 2.0, .34, bg='#d8704c', edge='#a04c34')
W.crate(5.35, -1.1, .46, col='#5aa0bc'); wbasket(W, 5.35, -1.1, .2, .16, fill=None, y=.44); [loaf(5.35+.10*i, .54+.03*(i % 2), -1.1, 'tron', .9, 20*i) for i in (-1, 0, 1)]; W.block(5.35, -1.1, .26); pt(W, -3.45, -.95, .22, .34, '#3f86a4', fl='#f27a90'); pt(W, 4.95, -.35, .2, .32, '#e08a64', fl='#ffd85a')
day((-.05, 2.62, -1.9), (.55, 2.5, -.4), 2, .02, .10) if False else None
W.cyl((-4.1, 0, -.75), .04, 2.5, '#4a94a0', prof='trim', res=.3); W.block(-4.1, -.75, .08); day((-4.1, 2.48, -.75), (.55, 2.55, -.35), 8, .24, .11, 2)
nha(-4.6, -3.0, 2.5, 2.6, 2.4, 3.6, '#cfe6ea', TE, BL, 2, '#5a94b4'); 
nha(-1.4, -5.4, 3.0, 2.4, 2.4, 3.6, '#d4ecf0', CO, BL, 2, '#6a9cc4'); nha(5.9, -3.6, 2.6, 2.6, 2.4, 3.6, '#ffe6b0', BL, TE, 2, '#6a9cc4')
W.tree(4.0, -5.0, 1.1); W.tree(-3.0, -5.2, 1.0); palm(W, 7.6, -2.8, 1.05); W.bench(-5.3, -1.6, 1.2, '#4a90b0'); W.bench(6.9, -1.2, 1.2, '#4a90b0')
# ── c · sàn nhảy lát bánh, máy nướng khổng lồ
W.zone('c'); GLOW[0] = True
W.paving(-6.4, 6.4, -4.4, -.12, 'floortile', '#f2dcc6')
W.add([cyl((0, 0, -1.25), (0, .14, -1.25), .92, .90, n=26)], '#fff4e0', 'stone', res=.8); W.add([cyl((0, .08, -1.25), (0, .12, -1.25), .95, n=26)], '#e8a04c', 'trim', res=.8); W.block(0, -1.25, .92); W.mark('san', 0, .14, -1.25)
def may_nuong(x, z):   # máy nướng kiểu xưa, to như cái cổng
    T = lambda P, n: mix('#4a9cac', '#a4e0dc', ss(n[:, 1]*.6+n[:, 2]*.5, -.4, 1.0))
    W.add([box((x, .92, z), 1.42, .74, .46, .30)], T, 'trim', res=1.0); W.box((x, .16, z), (2.7, .2, .86), '#fff0d8', 'trim'); W.add([ell((x+s*.42, 1.12, z+.46), .085, .115, .04) for s in (-1, 1)], '#3c4a64', res=.5, bake=False); W.add([ell((x+s*.42-.03, 1.165, z+.495), .026, .032, .016) for s in (-1, 1)], '#ffffff', res=.4, bake=False); W.add(tube([(x+.24*math.cos(a), .98+.17*math.sin(a), z+.47) for a in np.linspace(math.pi*1.05, math.pi*1.95, 9)], .026), '#3c4a64', res=.4, bake=False); [W.add([cap((x+s*1.0, .02, z+.3), (x+s*1.0, .1, z+.3), .07)], '#5c7088', res=.4) for s in (-1, 1)]
    for s in (-1, 1):
        out = [(-.40, 0), (.40, 0), (.42, .30), (.47, .40), (.44, .56), (.28, .64), (0, .62), (-.28, .64), (-.44, .56), (-.47, .40), (-.42, .30)]
        W.box((x+s*.62, 1.645, z), (1.1, .05, .34), '#5c7088', 'trim'); W.add(extr(out, .20, (x+s*.62, 1.62, z)), '#d88c48', 'trim', res=.6); W.add(extr([(a*.86, b*.86+.03) for a, b in out], .012, (x+s*.62, 1.64, z+.108)), lambda P, n: mix('#f8d088', '#eeac58', ss(nz3(P, 6), -.4, .6)), 'trim', res=.6)
    W.box((x+1.46, .95, z+.05), (.05, .7, .10), '#5c7088', 'trim'); W.add([cap((x+1.46, 1.15, z+.05), (x+1.66, 1.15, z+.05), .06)], '#f0604c', res=.5); W.block(x, z, 1.45, .5)
    [W.add([cyl((x+s*.92, .84, z+.45), (x+s*.92, .84, z+.485), .13, n=18)], '#f8a88c', res=.6) for s in (-1, 1)]
may_nuong(0, -3.05)
for s in (-1, 1): W.cyl((s*3.35, 0, -1.9), .05, 2.65, '#4a94a0', prof='trim', res=.35); W.ball((s*3.35, 2.7, -1.9), .08, '#f0c45c', res=.4); W.block(s*3.35, -1.9, .1); day((s*3.35, 2.6, -1.9), (s*1.15, 2.42, -2.9), 4, .16, .13, 2+s); day((s*3.35, 2.6, -1.9), (s*6.6, 2.35, -2.2), 5, .22, .12, s+3); W.cyl((s*6.6, 0, -2.2), .04, 2.4, '#4a94a0', prof='trim', res=.3); W.block(s*6.6, -2.2, .08)
bulbline(W, (-3.35, 2.45, -1.86), (-1.1, 2.15, -2.75), 6, .14); bulbline(W, (1.1, 2.15, -2.75), (3.35, 2.45, -1.86), 6, .14)
W.sign('Sàn nhảy bánh mì', (0, 2.50, -1.88), 2.0, .32, bg='#d8704c', edge='#a04c34'); W.add([cap((-3.35, 2.66, -1.92), (3.35, 2.66, -1.92), .014)]+[cap((s*.8, 2.66, -1.92), (s*.8, 2.75, -1.92), .02) for s in (-1, 1)], '#8e6656', res=.25)
def loa(x, z, c):   # loa phát nhạc
    W.box((x, .52, z), (.52, 1.04, .40), c, 'trim'); [W.add([cyl((x, y, z+.19), (x, y, z+.215), q*1.15, n=14)], cc, res=.4) for y, q, cc in ((.32, .17, '#fff0d8'), (.78, .11, '#ffd86a'))]; [W.add([cyl((x, y, z+.20), (x, y, z+.222), q, n=12)], '#5c5470', res=.3) for y, q in ((.32, .09), (.78, .055))]; W.block(x, z, .28, .22)
loa(-2.35, -2.35, '#5a86ba'); loa(2.5, -2.55, '#9a7cc0')
nha(-5.5, -3.9, 2.7, 2.6, 2.2, 3.2, '#ffdc94', TE, '#c8604c', 2, TER, gl=True); nha(5.5, -3.9, 2.7, 2.6, 2.2, 3.2, '#f8d0b8', BL, TE, 2, '#dc7a5c', gl=True); None
for s in (-1, 1): W.bench(s*5.0, -1.25, 1.2, '#4a90b0'); pt(W, s*4.05, -1.15, .22, .34, ('#3f86a4', '#e08a64')[s > 0], fl=('#ffd85a', '#f27a90')[s > 0]); W.tree(s*7.2, -3.4, 1.05)
bikeW(W, -6.0, 0, -1.9, 1.0, '#e8604c', 0) if False else None
W.zone('all', 0); W.orchard(kinds=('round',), n=4); forest_dry(W, .55, ('round',)); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
