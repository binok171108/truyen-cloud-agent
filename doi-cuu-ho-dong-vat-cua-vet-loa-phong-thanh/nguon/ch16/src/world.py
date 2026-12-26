import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch16', zones=dict(a=-12.5, b=0, c=12.5), theme='meadow', seed=16, path='brick', theme_over=dict(leaf=['#3c8478', '#4f9c84', '#74b48c', '#a4cc94'], density=.75)); W_init(W)
CR, BL, TE, RE, YE, GO = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#9a6450'
W.zone('all', 0); W.water(-4.6, 4.4, -6.8, -4.7, y=-.10, shore=.7); W.water(7.4, 40, -6.8, -4.9, y=-.10, shore=.7)
def dl(x, y, z, r=.13, col='#f2704c', day=.3, kieu=0):   # đèn lồng giấy: tròn hay thon, có dây, có tua
    ry = r*(1.0 if kieu == 0 else 1.45); day > .01 and W.add([rod((x, y+ry, z), (x, y+ry+day, z), .006, m=3)], '#6a5464', res=.3)
    W.add([ell((x, y, z), r, ry, r)], lambda P, n: mix(col, '#ffe9a8', ss(-np.abs(P[:, 1]-y), -ry*.75, 0)*.8), res=.5); W.add([ell((x, y, z), r*1.015, ry*1.015, r*1.015)], lambda P, n: mix(mix(col, '#ffc060', np.array([.55])), '#fff2b8', ss(-np.abs(P[:, 1]-y), -ry*.85, 0)*.9), 'glow', res=.5, bake=False)
    W.add([cyl((x, y+ry*.92, z), (x, y+ry*1.08, z), r*.48), cyl((x, y-ry*1.08, z), (x, y-ry*.92, z), r*.48), cap((x, y-ry*1.1, z), (x, y-ry*1.1-r*.8, z), r*.05, r*.13)], '#f0c65a', res=.3)
def nen(x0, x1, z0, z1, den, c='#cfd2dc'):   # sân gạch có vũng sáng ấm dưới đèn
    nx, nz = max(4, int((x1-x0)/.32)), max(3, int((z1-z0)/.3)); V_ = [(x0+(x1-x0)*i/nx, .014, z1+(z0-z1)*j/nz) for j in range(nz+1) for i in range(nx+1)]; X0 = W.x0
    W.mesh(V_, [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)], lambda P, n: mix(c, '#ffe2a0', np.clip(sum(np.exp(-((P[:, 0]-X0-a)**2+(P[:, 2]-b)**2)/.42) for a, b in den), 0, 1)*.85), 'stone', 'paving', flip_to=(0, 1, 0)); W.clear(x0, x1, z0, z1)
def cayda(x, z, s=1.0):   # cây đa: thân bện nhiều rễ, tán rộng, rễ phụ thả xuống
    y = W.h(W.x0+x, z); r = W.rs; bark = lambda P, n: mix(mix('#6c5a70', '#b89c8c', ss(n[:, 0]*.6+n[:, 2]*.5, -.6, .7)), '#7ca878', ss(nz3(P, 3)+n[:, 1]*.5, .5, .9)*.5)
    W.add([cyl((x+math.cos(a)*.34*s, y-.05, z+math.sin(a)*.26*s), (x+math.cos(a+.5)*.16*s, y+2.0*s, z+math.sin(a+.5)*.13*s), .20*s, .13*s) for a in np.linspace(0, PI2, 8)[:-1]]+[cap((x+math.cos(a)*.38*s, y+.12*s, z+math.sin(a)*.3*s), (x+math.cos(a)*.95*s, y-.02, z+math.sin(a)*.6*s), .12*s, .04*s) for a in (.3, 1.2, 2.1, 3.0, 5.6)], bark, 'wood', res=.36)
    for (dx, dy, dz) in ((-1.5, 2.35, .1), (1.6, 2.45, .2), (-.7, 2.8, .3), (.8, 2.9, .1)): W.add([cap((x, y+1.7*s, z), (x+dx*s*.55, y+(dy-.25)*s, z+dz*s), .13*s, .09*s), cap((x+dx*s*.55, y+(dy-.25)*s, z+dz*s), (x+dx*s, y+dy*s, z+dz*s), .09*s, .05*s)], bark, 'wood', res=.32)
    W.add([ell((x+a*s, y+b*s, z+c*s), q*s, q*.62*s, q*.8*s) for a, b, c, q in ((-1.55, 2.75, 0, .85), (-.6, 3.15, .2, 1.0), (.55, 3.2, .1, 1.0), (1.6, 2.85, 0, .85), (0, 2.75, -.4, 1.0))], lambda P, n: mix(mix('#2f746c', '#58a07c', ss(n[:, 1]+nz3(P, 3)*.6, -.6, .5)), '#a4d08c', ss(n[:, 1]+nz3(P, 5)*.5, .5, 1.1)), 'foliage', res=.42, bake=False)
    for k in range(9): q = x+(-1.7+.42*k+r.uniform(-.08, .08))*s; L = r.uniform(.5, 1.15)*s; W.add([rod((q, y+2.5*s, z+.35*s), (q+r.uniform(-.05, .05), y+2.5*s-L, z+.38*s), .016*s, .007*s, m=4)], '#a08878', 'wood', res=.3, bake=False)
    W.clear(x-1.0*s, x+1.0*s, z-.7*s, z+.7*s); W.block(x, z, .62*s, .48*s)
def cayrom(x, z, s=1.0):   # cây rơm
    y = W.h(W.x0+x, z); W.add(lathe(curve([(.42*s, 0), (.56*s, .35*s), (.50*s, .85*s), (.30*s, 1.25*s), (.05*s, 1.48*s), (0, 1.5*s)], 3), (x, y, z)), lambda P, n: mix('#c49a5c', '#f2d89c', ss(np.sin(np.arctan2(P[:, 2]-z, P[:, 0]-x-W.x0)*17+P[:, 1]*5)+nz3(P, 9)*.9+n[:, 1]*.5, -.7, 1.3)), 'prop', res=.6); W.add([rod((x, y+1.4*s, z), (x, y+1.75*s, z), .025*s, m=5)], '#9a6c48', res=.4); W.clear(x-.6*s, x+.6*s, z-.5*s, z+.5*s); W.block(x, z, .5*s)
def cau(x, z, h=3.2):   # cây cau thẳng tắp
    y = W.h(W.x0+x, z); W.add([cyl((x, y-.05, z), (x, y+h, z), .075, .055, n=10)], lambda P, n: mix('#b8b0a4', '#7c8c84', ss(np.sin(P[:, 1]*26), .5, .9)), 'wood', res=.6, bake=False); W.add([cap((x, y+h, z), (x, y+h+.35, z), .07, .05)], '#8cc474', res=.4); V_, F_ = [], []
    for k in range(8): leaf(V_, F_, (x, y+h+.32, z), PI2*k/8+.2, .95, .16, .55, .75)
    W._two(V_, F_, lambda P, m: mix('#3f8c6c', '#a4d87c', ss(np.hypot(P[:, 0]-x-W.x0, P[:, 2]-z), .1, .9))); W.block(x, z, .10)
# ── a · sân nhà cổ dưới cây đa
W.zone('a')
xetin(W, -2.75, -1.10); cayda(-3.15, -3.35, 1.0)
W.room(1.60, -1.55, w=4.0, d=2.3, h=2.05, wall=('plaster', '#dcecee'), floor=('floortile', '#f4d0b8'), roof=('curvedtile', '#c87868'), rtype='gable', back_window=[(-1.35, 1.25, .66, .82), (1.35, 1.25, .66, .82)], side=.5, posts='#8a5a50', beam='#8a5a50', rh=3.35, oh=.42, ridge='#a85c54', curve_=.55); ZB = -3.85+.04; XR = 1.60
W.sign('Nhà Cụ Đa', (XR, 2.06, -.98), 1.45, .36, bg=TE, edge='#2f6664')
for s in (-1, 1): W.box((XR+s*.72, 1.32, ZB+.02), (.17, .92, .03), '#c8483c', 'trim'); [W.box((XR+s*.72, 1.32+k*.2, ZB+.04), (.08, .10, .012), '#ffd884', 'trim') for k in (-1.5, -.5, .5, 1.5)]
W.picture(XR, 1.45, ZB, .86, .58, 'hill'); W.table(XR, -3.35, 1.3, .42, .72, id='tu', col='#a86c50', leg='#8a5a50'); vz(W, XR-.45, .73, -3.35, '#5aa0c4', '#f29ec0'); vz(W, XR+.45, .73, -3.35, '#5aa0c4', '#ffd85a'); W.teaset(XR, .73, -3.30, '#5aa0c4')
W.box((XR-1.25, .30, -2.55), (1.15, .09, .72), '#b8785a', 'wood'); [W.box((XR-1.25+a*.5, .15, -2.55+b*.28), (.09, .24, .09), '#8a5a50', 'wood') for a in (-1, 1) for b in (-1, 1)]; W.block(XR-1.25, -2.55, .6, .4); cushion(W, XR-1.45, .345, -2.55, RE, .16); cushion(W, XR-1.0, .345, -2.60, BL, .16)
W.shelf(XR+1.55, -3.45, .7, 1.2, .3, 3, col='#a86c50', fill='mix'); jar(W, XR+1.0, .05, -2.95, .19, .40, '#4a94a8'); W.chair(XR+1.40, -2.45, -30, col=BL); fan(W, XR-1.80, 1.35, ZB+.03, .17, '#f2b84c')
for k, x in enumerate((XR-1.78, XR-1.05, XR+1.05, XR+1.78)): dl(x, 1.66, -1.24, .115, ('#f2704c', '#ffb03c', '#5aa0c4', '#f2704c')[k], .22, k % 2)
W.mark('gia', 4.08, .012, -.62); nen(-1.25, 4.75, -1.45, -.10, [(XR-1.78, -1.0), (XR-1.05, -1.0), (XR+1.05, -1.0), (XR+1.78, -1.0)])
jar(W, 5.55, .0, -1.55, .30, .62, '#4a86a0'); W.block(5.55, -1.55, .3); jar(W, 4.85, 0, -2.1, .22, .44, '#c87c5c'); W.block(4.85, -2.1, .22); cau(4.6, -2.75, 3.0); cau(5.95, -2.9, 3.4); W.tree(6.7, -3.4, .8, 'banana'); shr(W, 6.1, -1.25, .42, '#fff0f4')
W.add(lathe([(.42, 0), (.46, .04), (.44, .46), (.48, .50), (.36, .50), (.34, .10), (0, .10)], (-5.15, W.h(W.x0-5.15, -1.55), -1.55)), '#d8dcd4', 'stone', res=.8); W.block(-5.15, -1.55, .48); [W.cyl((-5.15+s*.44, 0, -1.6), .035, 1.35, '#8a5a50', prof='wood', res=.4) for s in (-1, 1)]; W.box((-5.15, 1.35, -1.6), (1.15, .07, .07), '#8a5a50', 'wood'); W.box((-5.15, 1.50, -1.6), (1.25, .05, .62), '#c87868', 'trim'); wbasket(W, -4.35, -1.2, .16, .18, fill=None)
for x, y, z, k in ((-2.05, 1.62, -2.35, 0), (-4.55, 1.95, -2.7, 1)): dl(x, y, z, .15, ('#ffb03c', '#f2704c')[k], .35, k)
W.tree(-6.4, -3.3, .85, 'bamboo'); cayrom(-6.45, -1.35, .85)
# cành đa chìa ra sân: chỗ bạn cú ghé đậu
W.add([cap((-2.6, 1.92, -3.2), (-1.7, 1.56, -2.35), .10, .07), cap((-1.7, 1.56, -2.35), (-1.02, 1.44, -1.62), .07, .045)], '#8a7474', 'wood', res=.4); W.mark('canh', -1.34, 1.545, -1.93); leafy(W, [(-1.75, 2.05, -2.75), (-1.25, 1.85, -2.7), (-1.5, 2.42, -2.8), (-1.05, 2.30, -2.75)], .36, ('#1f5c68', '#3c8a84'), res=.4)
leafy(W, [(-.95, 1.54, -1.58), (-1.0, 1.30, -1.6)], .12, ('#2f746c', '#8cc48c'), res=.36)
# ── b · bìa rừng đêm: bờ tường gạch, cây gạo già có hốc, ruộng lúa
W.zone('b')
TX, TZ = 1.75, -2.25; y0 = W.h(TX, TZ); bk = lambda P, n: mix(mix('#75647c', '#c4aa9c', ss(n[:, 0]*.6+n[:, 2]*.6, -.6, .8)), '#7cb084', ss(nz3(P, 3)+n[:, 1]*.6, .5, .9)*.6)
W.add([cyl((TX, y0-.05, TZ), (TX+.05, y0+3.4, TZ), .52, .36, n=22)]+[extr([(0, -.05), (.95, -.05), (.16, .85), (0, .95)], .10, (TX+math.cos(a)*.35, y0, TZ-math.sin(a)*.35), (0, math.degrees(a), 0)) for a in (.1, 1.0, 2.2, 3.1, 4.0, 5.3)], bk, 'wood', res=.6); W.block(TX, TZ, .85, .6); W.clear(TX-1.1, TX+1.1, TZ-.7, TZ+.8)
W.add([ell((TX-.06, 1.72, TZ+.44), .235, .32, .06)], '#d0b0a0', 'wood', res=.7); W.add([ell((TX-.06, 1.70, TZ+.475), .175, .25, .04)], '#2c2440', 'wood', res=.7)
W.add([cap((TX-.2, 1.10, TZ+.1), (.75, 1.20, -1.75), .13, .10), cap((.75, 1.20, -1.75), (-.35, 1.17, -1.55), .10, .075), cap((-.35, 1.17, -1.55), (-1.10, 1.30, -1.60), .075, .035), cap((-.60, 1.19, -1.57), (-.95, 1.02, -1.45), .035, .02)], bk, 'wood', res=.5); W.mark('canhb', -.12, 1.255, -1.56)
leafy(W, [(-1.18, 1.36, -1.62), (-1.05, 1.0, -1.45), (-1.32, 1.24, -1.65)], .15, ('#2f746c', '#8cc48c'), res=.36); leafy(W, [(TX+.75, 2.9, TZ), (TX-.9, 3.1, TZ-.1), (TX+.1, 3.3, TZ+.1)], .85, ('#2f746c', '#7cb884'), res=.45)
dayleo(W, TX+.35, TX+.9, 2.5, TZ+.35, 3, .9, c=('#3a8a6c', '#a0dc8c'))
# bờ tường gạch thấp: chỗ ngồi yên mà nhìn
for x0, x1 in ((-3.4, 3.5),): W.box(((x0+x1)/2, .15, -.52), (x1-x0, .32, .20), '#e8a890', 'stone', 'brick'); W.box(((x0+x1)/2, .335, -.52), (x1-x0+.08, .06, .28), '#f0e2d0', 'stone'); W.block((x0+x1)/2, -.52, (x1-x0)/2, .14); W.clear(x0, x1, -.75, -.3)
for x in (-3.4, 3.5): W.box((x, .30, -.52), (.30, .62, .30), '#e8a890', 'stone', 'brick'); W.box((x, .64, -.52), (.38, .07, .38), '#f0e2d0', 'stone'); W.block(x, -.52, .2)
dl(3.5, .90, -.52, .14, '#f2704c', .0, 0)
W.sign('Nói khẽ, tắt loa', (-4.25, .82, -.85), 1.15, .32, bg=BL, edge='#2c5c80', post=True)
[dun(W, x, z, 1.05, .24, .7, '#8cc46c', '#5a9c5c') for x, z in ((-1.12, -2.0), (.55, -1.12))]; W.mark('laT', -1.12, .215, -1.96); W.mark('laP', .55, .215, -1.08); W.clear(-1.8, -.5, -2.5, -1.4); W.clear(0, 1.15, -1.55, -.7)
wheat(W, -4.6, -1.6, -4.4, -3.2, 4, .20, .5, '#7cac5c', '#d8e88c'); wheat(W, .0, .9, -4.3, -3.4, 3, .20, .5, '#7cac5c', '#d8e88c')
W.tree(4.7, -2.7, .9, 'bamboo'); cayrom(5.55, -1.45, .95); cayrom(-5.7, -1.9, .8); dacum(W, 4.35, -1.15, .34, '#c8d0d8'); duongxi(W, -2.75, -1.25, .42, c=('#2f7c74', '#8cd494')); duongxi(W, .55, -2.6, .5, c=('#2f7c74', '#8cd494')); reeds(W, -1.0, -4.6, 9, .7); reeds(W, 3.4, -4.5, 9, .8)
# ── c · sân đình: mâm nia tre, phông vải chàm tròn như vầng trăng
W.zone('c')
CZ = -1.75
W.add([cyl((0, 0, CZ), (0, .13, CZ), 1.62, 1.58, n=40)], '#e8a890', 'stone', 'brick', res=.8); W.add([cyl((0, .13, CZ), (0, .18, CZ), 1.52, n=40)], lambda P, n: mix('#e0b878', '#f8dca4', ss(np.sin((P[:, 0]-W.x0)*22)*np.sin(P[:, 2]*22), -.2, .3)), 'trim', res=1.0); W.add([ring((0, .19, CZ), 1.50, .055, 'y')], '#b8824c', 'trim', res=.6); W.block(0, CZ, 1.5, 1.42); W.clear(-1.7, 1.7, -3.4, -.1)
W.add([cyl((-.12, .18, CZ), (-.12, .30, CZ), .42, .36, n=20)], lambda P, n: mix('#a87c60', '#f0cfa0', ss(n[:, 1], .5, .9)), 'wood', res=.8); W.mark('be', -.12, .30, CZ)
RR = 1.62; yc = 1.50; W.mesh([(math.cos(t)*RR*.97, yc+math.sin(t)*RR*.97, -3.62) for t in np.linspace(0, PI2, 41)[:-1]]+[(math.cos(t)*RR*.5, yc+math.sin(t)*RR*.5, -3.62) for t in np.linspace(0, PI2, 41)[:-1]]+[(0, yc, -3.62)], [(k, (k+1) % 40, 40+(k+1) % 40, 40+k) for k in range(40)]+[(40+k, 40+(k+1) % 40, 80) for k in range(40)], lambda P, n: mix('#6cb0d0', '#2f6c9c', ss(np.hypot(P[:, 0]-W.x0, P[:, 1]-yc), .1, 1.6)), 'trim', flip_to=(0, 0, 1), bake=False)
W.add([*rods([(math.cos(t)*RR, yc+math.sin(t)*RR, -3.60) for t in np.linspace(0, PI2, 41)], .060, m=6)], lambda P, n: mix('#c89a54', '#f4d890', ss(n[:, 1]+n[:, 0]*.3, -.4, .9)), 'wood', res=.4, bake=False)
for a, r_, s in ((.55, 1.30, .08), (.95, 1.38, .055), (2.25, 1.32, .08), (2.75, 1.36, .06), (1.95, 1.42, .05), (.2, 1.40, .055)): X, Y = math.cos(a)*r_, yc+math.sin(a)*r_; W.mesh([(X+math.sin(k*math.pi/5)*s*(1 if k % 2 == 0 else .45), Y+math.cos(k*math.pi/5)*s*(1 if k % 2 == 0 else .45), -3.58) for k in range(10)]+[(X, Y, -3.57)], [(k, (k+1) % 10, 10) for k in range(10)], '#ffe28a', 'trim', flip_to=(0, 0, 1), bake=False)
for s in (-1, 1): W.box((s*1.78, 1.0, -3.68), (.13, 2.0, .13), '#8a5a50', 'wood'); W.block(s*1.78, -3.68, .12)
for s in (-1, 1):   # hàng đèn lồng hai bên sân
    x = s*2.55; W.cyl((x, 0, -2.4), .055, 2.15, '#8a5a50', prof='wood', res=.45); W.box((x-s*.22, 2.12, -2.4), (.62, .06, .06), '#8a5a50', 'wood'); W.block(x, -2.4, .12); dl(x-s*.45, 1.72, -2.4, .16, '#f2704c' if s < 0 else '#ffb03c', .16, 1); W.box((x, .07, -2.4), (.34, .14, .34), '#e8e2d2', 'stone')
P0, P1 = (-2.35, 2.12, -2.4), (2.35, 2.12, -2.4)
W.house(-5.2, -3.6, w=3.0, d=2.0, wh=1.55, rh=2.75, axis='x', wall=('plaster', '#e4eeec'), roof=('curvedtile', '#c87868'), curve_=.7, corner='#8a5a50', trimcol='#8a5a50', ridge='#a85c54'); [W.window(-5.2+q, .95, -3.6, .5, .62) for q in (-.85, .85)]; W.door(-5.2, -3.6, .62, 1.25, col=BL); dl(-5.75, 1.22, -3.35, .12, '#ffb03c', .16, 0); dl(-4.65, 1.22, -3.35, .12, '#ffb03c', .16, 0)
W.sign('Cú là bạn nhà nông', (3.75, .90, -1.15), 1.55, .34, bg=TE, edge='#2f6664', post=True); W.mark('nhom', -2.35, .0, -.62)
W.tree(3.9, -3.0, .85, 'bamboo'); cau(5.4, -3.1, 3.3); cayrom(5.6, -1.6, .95); shr(W, -4.55, -1.5, .42, '#ffe08a'); wbasket(W, -3.7, -1.35, .2, .22, fill=None); jar(W, -5.5, 0, -1.9, .28, .56, '#4a86a0'); W.block(-5.5, -1.9, .28); jar(W, 4.75, 0, -1.9, .24, .5, '#4a94a8'); W.block(4.75, -1.9, .24)
[senta(W, x, -.09, z, .8, n=3) for x, z in ((1.0, -5.6), (3.6, -5.5))]; reeds(W, 5.0, -4.7, 9, .8)
# ── chung: xóm xa có cửa sổ sáng
W.zone('all', 0)
for x, z, c in ((-20.5, -7.5, '#e4eeec'), (-6.6, -6.2, '#f4e6cc'), (6.2, -7.2, '#dce8f0'), (20.5, -6.8, '#f4e6cc')): W.house(x, z, w=2.6, d=1.9, wh=1.45, rh=2.55, axis='x', wall=('plaster', c), roof=('curvedtile', '#b87468'), curve_=.6, corner=None, trimcol='#8a5a50'); W.box((x-.5, .85, z+.03), (.42, .46, .04), '#ffd884', 'glow', bake=False); W.box((x+.55, .85, z+.03), (.42, .46, .04), '#ffd884', 'glow', bake=False)
cau(-7.3, -3.6, 3.3); cau(7.2, -3.4, 3.4); W.tree(-19.4, -3.2, .9, 'bamboo'); W.tree(19.6, -3.0, .9, 'bamboo'); duongxi(W, -6.7, -.55, .5, c=('#2f7c74', '#8cd494')); duongxi(W, 6.6, -.5, .5, c=('#2f7c74', '#8cd494'))
W.orchard(n=6); forest_dry(W, .8); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
