import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch33', zones=dict(a=-12.5, b=0, c=12.5), theme='city', seed=33, path=None, theme_over=dict(density=.2, hill=.35)); W_init(W)
CR, BL, TE, RE, YE, GO, WD, WL = '#fffaf0', '#3c80a6', '#458a88', '#e8503c', '#ffc84a', '#f2c65a', '#6e4a40', '#8a5c4c'
NGHE, NGOI = '#ffc954', '#a8897c'                              # tường vàng nghệ · ngói âm dương nâu xám
LUA = ('#f0483c', '#ffa62c', '#2f9cc8', '#e85aa0', '#3cb488', '#8c6cd0', '#ffd23c')   # màu lụa
KDL = dict(tron=[(.30, -1), (.80, -.62), (1.0, 0), (.80, .62), (.30, 1)], toi=[(.26, -1.15), (.62, -.86), (1.02, -.25), (.80, .35), (.42, .72), (.24, 1.1)], tram=[(.28, -1.2), (.95, -.15), (.95, .15), (.28, 1.2)], ong=[(.52, -1.35), (.66, -1.1), (.66, 1.1), (.52, 1.35)], bi=[(.35, -.78), (.95, -.52), (1.18, 0), (.95, .52), (.35, .78)])
def dl(x, y, z, r=.13, c=0, k='tron', day=.2):   # đèn lồng lụa: nan tre nổi thành múi, hai vành vàng, tua rua
    col = LUA[c % 7]; X0 = W.x0+x; p = [(r*a, r*b) for a, b in KDL[k]]; top, bot = p[-1][1], p[0][1]
    def mau(P, n): a = np.arctan2(P[:, 2]-z, P[:, 0]-X0); c_ = mix(mix(col, '#fff0b0', ss(-np.abs(P[:, 1]-y), -r*.9, r*.15)*.50), mix_hex(col, '#5a2c3c', .30), ss(np.cos(a*6), .3, .95)*.60); return mix(c_, '#ffffff', ss(-np.hypot((P[:, 0]-X0)+r*.3, P[:, 1]-y-r*.35), -r*.6, 0)*.30)
    W.add([lathe(p, (x, y, z), n=12)], mau, 'glow', res=1.0, bake=False)   # tự sáng: mọi cảnh đều đặt glow
    W.add([cyl((x, y+top-.004, z), (x, y+top+r*.14, z), p[-1][0]*1.12, n=6), cyl((x, y+bot-r*.14, z), (x, y+bot+.004, z), p[0][0]*1.12, n=6), rod((x, y+bot-r*.1, z), (x, y+bot-r*1.25, z), r*.05, r*.17, m=4)]+([rod((x, y+top, z), (x, y+top+day, z), .007, m=3)] if day > .01 else []), GO, res=.4, bake=False)
def day(p, q, n, cs, r=.13, sag=.22, ks=('tron', 'toi', 'tram', 'ong', 'bi'), t0=0):   # dây đèn lồng căng ngang phố
    f = lambda t: (p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t-sag*4*t*(1-t), p[2]+(q[2]-p[2])*t); W.add(rods([f(t) for t in np.linspace(0, 1, 9)], .008, m=3), '#5a4450', res=.3, bake=False)
    for i in range(n): x, y, z = f((i+.6)/(n+.2)); k = ks[(i+t0) % len(ks)]; h = r*KDL[k][-1][1]; dl(x, y-h-.10, z, r, cs+i*(2 if n % 2 else 3), k, .10)
HG = ('#e81c7c', '#ff5cae')
def giay(pts, r=.17, n=5, c=0): climb(W, pts, r, None, ('#2f8a5c', '#8cd068'), jit=.07); q = W.rs; bloom(W, [(x+q.uniform(-1, 1)*r*1.05, y+q.uniform(-.9, .9)*r, z+r*q.uniform(.62, .9)) for x, y, z in pts for _ in range(int(n*1.3))], .052, HG[c])
def chau(x, z, s=1.0, c='#3a78a4', k=0):   # chậu sành trồng hoa giấy
    W.add(lathe([(.15*s, 0), (.25*s, .22*s), (.23*s, .42*s), (.19*s, .50*s), (.21*s, .54*s), (.15*s, .53*s), (0, .48*s)], (x, W.h(W.x0+x, z), z), n=14), lambda P, m: mix(c, mix_hex(c, '#fff4e0', .6), ss(-np.abs(P[:, 1]-.34*s), -.05, -.04)*.8+ss(m[:, 0]*-.4+m[:, 1]*.6, .1, 1)*.3), 'stone', res=.6); W.add([rod((x, .5*s, z), (x+.05*s, .95*s, z), .03*s, .02*s)], '#8a6450', res=.4); giay([(x-.16*s, .78*s, z), (x+.02, .98*s, z+.02), (x+.18*s, .84*s, z), (x+.03, 1.14*s, z)], .15*s, 5, k); W.block(x, z, .27*s)
def nhapho(x, z, w=2.6, wh=1.95, rh=2.75, c=NGHE, cua='xanh', d=1.6, seed=0, far=False):   # nhà phố cổ: tường vàng, cửa gỗ, cửa chớp, ngói âm dương
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, axis='x', wall=('plaster', c), roof=('curvedtile', NGOI), curve_=.5, corner=None, trimcol=WL, ridge='#8a6c64', oh=.24)
    sh = dict(xanh=TE, lam=BL, go=WL)[cua]; W.box((x-w*.22, .60, z+.03), (w*.34, 1.20, .06), WD, 'wood'); [W.box((x-w*.22+k*w*.085, .60, z+.065), (w*.074, 1.10, .03), mx(WL, '#c08c6c', .25*(k % 2)), 'wood') for k in (-1.5, -.5, .5, 1.5)]
    W.window(x+w*.24, .92, z, w*.22, .62, shutters=sh, frame='#fff2d4'); W.box((x, wh*.78, z+.10), (w*.98, .05, .24), WD, 'wood')
def nhaxa(x, z, w, wh, rh, c, sh):   # nhà bên kia sông: thật nhẹ
    W.box((x, wh/2, z-.6), (w, wh, 1.2), c, 'architecture', bake=False); W.mesh([(x-w/2-.14, wh-.05, z+.28), (x+w/2+.14, wh-.05, z+.28), (x+w/2+.14, rh, z-.6), (x-w/2-.14, rh, z-.6)], [(0, 1, 2, 3)], NGOI, 'roof', 'curvedtile', flip_to=(0, .5, 1), bake=False); W.box((x, rh, z-.6), (w+.34, .13, .16), '#8a6c64', 'trim', bake=False)
    W.box((x-w*.2, .58, z+.02), (w*.34, 1.16, .05), WD, 'trim', bake=False); [W.box((x-w*.2+k*w*.115, .60, z+.05), (w*.09, 1.0, .03), WL, 'trim', bake=False) for k in (-1, 0, 1)]; [W.box((x+w*.24+q*w*.15, .92, z+.03), (w*.10, .56, .05), sh, 'trim', bake=False) for q in (-1, 1)]; W.box((x+w*.24, .92, z+.02), (w*.19, .52, .05), '#ffe08a', 'glow', bake=False)
def cot(x, z, h, base=True): W.cyl((x, 0, z), .055, h, WD, prof='wood', res=.45); base and W.box((x, .07, z), (.24, .14, .24), '#d8ccb8', 'stone'); W.block(x, z, .13)
# ── a · phố đèn lồng: tiệm đèn trong nhà cổ tường vàng, dây lồng đèn bắc ngang phố
W.zone('a'); W.paving(-6.6, 6.3, -3.0, 2.5, col='#c4d6e6')
xetin(W, -3.45, -1.15)
XR = 1.35
W.room(XR, -1.55, w=3.9, d=2.2, h=2.02, wall=('plaster', '#ffd06a'), floor=('floortile', '#f0c0a0'), roof=('curvedtile', NGOI), rtype='gable', side=.5, posts=WD, beam=WD, rh=3.25, oh=.42, ridge='#8a6c64', curve_=.55); ZB = -3.75+.04
W.box((XR, 1.93, -1.12), (3.86, .05, .92), '#d8f6f2', 'roofo'); [W.box((XR+q, 1.885, -1.12), (.07, .06, .92), WD, 'wood') for q in (-1.9, 1.9)]   # trần hiên gỗ sơn xanh ngọc
W.box((XR, 1.93, -.64), (4.1, .10, .07), WD, 'roofo')
W.sign('Tiệm Đèn Lồng', (XR, 2.20, -.60), 1.75, .36, bg='#a83c34', edge=GO, fg='#ffe9a8')
W.box((XR, 1.25, ZB+.03), (3.66, 1.16, .05), '#3f8fa4', 'trim'); [W.box((XR, y, ZB+.06), (3.76, .06, .06), WD, 'wood') for y in (.66, 1.84)]   # vách trưng đèn sơn xanh
# trong tiệm: giá treo đèn, bàn thợ có khung tre, cuộn lụa
for i in range(5):
    for j in range(2): dl(XR-1.42+i*.71, 1.50-j*.48, ZB+.24, .15, i*3+j*2+1, ('tron', 'toi', 'bi', 'tram', 'ong')[(i+j*2) % 5], .10)
W.cyl((XR-1.7, 1.72, ZB+.24), .02, .001, WD); W.add([rod((XR-1.75, 1.74, ZB+.24), (XR+1.75, 1.74, ZB+.24), .018, m=5), rod((XR-1.75, 1.26, ZB+.24), (XR+1.75, 1.26, ZB+.24), .018, m=5)], WL, res=.4)
W.table(XR-.75, -2.72, 1.35, .5, .60, id='tho', col='#c08458', leg=WL); [W.add(ell((XR-1.2+k*.17, .66, -2.70), .055, .055, .20), LUA[k], res=.5) for k in range(4)]
for a in np.linspace(0, math.pi, 7)[:-1]: W.add(rods([(XR-.35+math.cos(a)*math.sin(t)*.17, .80-math.cos(t)*.19, -2.68+math.sin(a)*math.sin(t)*.17) for t in np.linspace(0, PI2, 13)], .007, m=3), '#e8c484', res=.3, bake=False)   # khung nan tre
W.shelf(XR+1.35, -3.35, .8, 1.05, .32, 3, col='#a86c50', fill='boxes'); W.bench(XR+.55, -2.75, .9, col='#a86c50', back=False) if 0 else stool(W, XR+.35, -2.35, BL)
for q in (-1.72, 1.72): dl(XR+q, 1.60, -.78, .13, (0, 2)[q > 0], 'tron', .14)
nhapho(-2.55, -3.1, 3.0, 2.0, 2.95, '#ffd77c', 'lam'); nhapho(5.05, -3.0, 2.7, 1.9, 2.8, '#ffc04c', 'xanh'); nhapho(-5.75, -3.3, 2.9, 1.8, 2.7, '#ffcf68', 'go')
dl(-3.55, 1.42, -2.85, .12, 3, 'toi', .10); dl(-1.75, 1.42, -2.85, .12, 4, 'tron', .10); dl(4.1, 1.35, -2.75, .12, 5, 'tram', .10); dl(6.0, 1.35, -2.75, .12, 1, 'bi', .10)
cot(-5.35, -.85, 2.75); cot(5.6, -1.05, 2.75); W.block(5.6, -1.05, .13)
day((-5.35, 2.72, -.85), (XR-2.1, 2.45, -.95), 5, 0, .135, .10); day((XR+2.1, 2.45, -.95), (5.6, 2.72, -1.05), 5, 1, .135, .08, t0=2)
W.mark('gia', 3.95, .012, -.62); W.clear(3.2, 4.7, -1.2, -.1); chau(4.95, -1.75, 1.0, '#3a78a4'); chau(-2.05, -2.65, .9, '#3f8a98', 1)
giay(line((3.6, 1.55, -2.72), (4.4, 2.12, -2.70), 6)+line((4.4, 2.12, -2.70), (5.9, 2.16, -2.72), 8), .16, 5)
# chum nước mưa không nắp và chiếc ghế để nắp
jar(W, -1.60, 0, -1.72, .32, .66, '#3c80a6'); W.add([cyl((-1.60, .60, -1.72), (-1.60, .635, -1.72), .235, n=20)], '#7cd0e4', res=.8); W.block(-1.60, -1.72, .34); W.mark('chum', -1.60, .665, -1.72); stool(W, -.98, -1.12, '#c08458', .30); W.mark('ghe', -.98, .305, -1.12); W.block(-.98, -1.12, .3)
for z in (1.22,): cone_hat(W, 5.0, .02, z, .2)
# ── b · sân trời và mái hiên: bức tường vàng nhìn thẳng, trần gỗ xanh ngọc, một ngọn đèn gọi côn trùng
W.zone('b'); ZW = -2.40; LX, LY = .10, 1.66
nx, ny = 34, 14; x0, x1 = -2.9, 2.9; V_ = [(x0+(x1-x0)*i/nx, 2.22*j/ny, ZW) for j in range(ny+1) for i in range(nx+1)]; F_ = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
def tuong(P, n): c = mix('#ffbe44', '#ffe48c', np.exp(-((P[:, 0]-W.x0-LX)**2*.75+(P[:, 1]-LY)**2*1.1))*.95); return mix(c, '#e8a03c', ss(-P[:, 1], -.40, -.36)*.55)
W.mesh(V_, F_, tuong, 'architecture', 'plaster', flip_to=(0, 0, 1)); W.box((0, 1.1, ZW-.12), (5.8, 2.2, .2), NGHE, 'architecture', 'plaster'); W.block(0, ZW-.05, 2.95, .14)
W.box((0, 2.27, -1.72), (6.1, .06, 1.44), '#c4eeea', 'roofo'); [W.box((q, 2.215, -1.72), (.08, .07, 1.44), WD, 'roofo') for q in (-2.55, -1.55, -.62, .82, 1.75, 2.65)]
W.box((0, 2.25, -.98), (6.2, .14, .10), WD, 'roofo')
R0, R1 = (2.33, -.72), (3.02, -2.75); W.mesh([(-3.2, R0[0], R0[1]), (3.2, R0[0], R0[1]), (3.2, R1[0], R1[1]), (-3.2, R1[0], R1[1])], [(0, 1, 2, 3)], NGOI, 'roofo', 'curvedtile', flip_to=(0, 1, .3)); W.box((0, 3.05, -2.75), (6.4, .16, .16), '#8a6c64', 'stone'); W.box((0, R0[0]-.02, R0[1]), (6.4, .07, .06), WL, 'roofo')
for q in (-3.12, 3.12): W.add([ell((q, 3.18, -2.75), .10, .15, .08)], '#8a6c64', 'stone', res=.5)
for q in (-2.75, 2.75): cot(q, -.98, 2.2)
W.paving(-6.2, 6.2, -3.1, 2.5, col='#cfdce4', y=.008); W.paving(-3.0, 3.0, ZW, -.50, 'floortile', '#f4c4a4', y=.016)
# cửa gỗ và cửa sổ chấn song hai bên, giữa tường để trống cho thạch sùng
W.box((-2.05, .82, ZW+.03), (1.0, 1.64, .06), WD, 'wood'); [W.box((-2.05+q, .82, ZW+.07), (.44, 1.52, .04), WL, 'wood') for q in (-.235, .235)]; [W.box((-2.05+q, y, ZW+.095), (.30, .34, .02), '#b07c5c', 'wood') for q in (-.235, .235) for y in (.42, .86, 1.30)]; W.box((-2.05, 1.76, ZW+.05), (1.1, .20, .05), '#a83c34', 'trim'); [W.ball((-2.05+q, 1.76, ZW+.09), .045, GO, res=.4) for q in (-.3, 0, .3)]
W.box((2.02, 1.02, ZW+.02), (.98, 1.02, .04), '#3c5c7c', 'trim'); [W.box((2.02+q, 1.02, ZW+.05), (.05, 1.0, .04), '#7cc0c4', 'trim') for q in np.linspace(-.42, .42, 7)]; [W.box((2.02, y, ZW+.06), (1.08, .08, .07), TE, 'trim') for y in (.50, 1.54)]; [W.box((2.02+q, 1.02, ZW+.06), (.08, 1.1, .07), TE, 'trim') for q in (-.52, .52)]
# ngọn đèn tường
W.add([rod((LX, LY+.30, ZW), (LX, LY+.30, ZW+.16), .016, m=6), rod((LX, LY+.30, ZW+.16), (LX, LY+.16, ZW+.16), .014, m=6)], WD, res=.5); W.add(lathe([(.13, 0), (.10, .05), (.03, .09), (0, .095)], (LX, LY+.08, ZW+.16), n=18), BL, res=.8); W.add([ell((LX, LY+.03, ZW+.16), .075, .085, .075)], '#fff0b0', res=.7, bake=False); W.add([ell((LX, LY+.03, ZW+.16), .077, .087, .077)], '#fffbe0', 'glow', res=.7, bake=False); W.mark('den', LX, LY, ZW+.16)
W.mark('tuong', 0, 1.4, ZW+.005); W.mark('tran', 0, 2.238, -1.7)
# bàn trà gỗ, đôn, chum có nắp
W.table(1.95, -1.55, .95, .50, .52, id='tra', col='#a86c50', leg=WD); W.teaset(1.95, .53, -1.52, '#5aa0c4'); stool(W, 1.22, -1.62, '#c08458', .32); W.block(1.22, -1.62, .2); W.block(1.95, -1.55, .55, .32)
jar(W, -1.22, .012, -2.05, .22, .46, '#4a94a8'); W.add([cyl((-1.22, .46, -2.05), (-1.22, .50, -2.05), .20, n=16), ell((-1.22, .52, -2.05), .05, .035, .05)], '#c08458', 'wood', res=.6); W.block(-1.22, -2.05, .24)
for q, c, k in ((-2.05, 0, 'toi'), (2.10, 2, 'tron')): dl(q, 1.90, -1.02, .125, c, k, .20)
# hàng chậu thấp: đứng sau hàng này mà ngắm
for k, q in enumerate(np.arange(-1.55, 1.6, .62)): pt(W, float(q), -.62, .10, .13, ('#3c80a6', '#fff4dc', '#458a88')[k % 3], ('#f28ab0', '#ffd45a')[k % 2]); W.block(float(q), -.62, .12)
W.sign('Ngắm khẽ thôi nhé', (-3.75, .92, -.95), 1.35, .32, bg=BL, edge='#2c5c80', post=True)
# tường bên sân trời, giàn hoa giấy, hồ cá nhỏ
for q, c in ((-4.4, '#ffd77c'), (4.45, '#ffcf68')): W.box((q, .95, -2.65), (2.3, 1.9, .16), c, 'architecture', 'plaster'); W.box((q, 1.94, -2.65), (2.4, .12, .30), NGOI, 'roof', 'curvedtile'); W.block(q, -2.65, 1.2, .14)
W.add([*ring((-4.4, 1.15, -2.56), .42, .05, 'z', 24)] if isinstance(ring((0, 0, 0), 1, .1), list) else [ring((-4.4, 1.15, -2.56), .42, .05, 'z', 24)], '#fff2d4', 'trim', res=.6); W.add([cyl((-4.4, 1.15, -2.575), (-4.4, 1.15, -2.56), .40, n=24)], '#6cb0c8', 'trim', res=.8); [W.box((-4.4+q, 1.15, -2.55), (.035, .70, .03), '#fff2d4', 'trim') for q in (-.2, 0, .2)]; W.box((-4.4, 1.15, -2.55), (.76, .035, .03), '#fff2d4', 'trim')
giay(line((3.5, 1.98, -2.50), (5.5, 2.02, -2.50), 12), .20, 6, 1); giay([(3.55, 1.7, -2.5), (3.48, 1.42, -2.5), (3.6, 1.15, -2.5)], .13, 5); giay([(5.3, 1.72, -2.5), (5.4, 1.45, -2.5)], .13, 5)
jar(W, 4.35, 0, -1.75, .34, .42, '#4a94a8'); lotusf(W, 4.35, .42, -1.75, '#f29ec0', .11); lotusf(W, 4.2, .40, -1.6, '#fff0f4', .08); W.block(4.35, -1.75, .36); chau(-3.35, -1.95, .95, '#c8604c', 1); chau(3.40, -1.75, .9, '#3a78a4'); pt(W, -5.2, -1.6, .24, .34, '#3f8a98', '#ffd45a'); W.block(-5.2, -1.6, .26)
cot(-5.4, -.95, 2.7); cot(5.45, -.95, 2.7); day((-5.4, 2.66, -.95), (-3.2, 2.42, -.85), 3, 4, .13, .06); day((3.2, 2.42, -.85), (5.45, 2.66, -.95), 3, 1, .13, .06, t0=1)
nhapho(-3.9, -5.3, 3.0, 2.0, 3.2, '#ffd77c', 'lam'); nhapho(3.7, -5.4, 3.0, 2.1, 3.3, '#ffbe4c', 'xanh')
# ── c · bến sông Hoài: khung cửa gỗ có tấm kính, vòng đèn khổng lồ làm kính lúp, hoa đăng trôi
W.zone('c'); W.water(-6.6, 40, -9.2, -3.3, y=-.16, shore=.4); W.water(-5.4, 4.6, -14, -8.6, y=-.16, shore=.4); W.water(-11, 10, -62, -13.5, y=-.16, shore=.4)
W.box((0.6, .02, -3.05), (14.6, .16, .24), '#d8c4a8', 'stone')
for k in range(17): W.box((-6.3+k*.84, -.06, -3.12), (.74, .22, .22), ('#c8b8a8', '#d8c8b4', '#b8aca4')[k % 3], 'stone')
W.paving(-6.3, 6.6, -2.95, 2.5, 'tiles', '#e8b8a0')
FX, FZ, FY = -.75, -1.78, .60
for s in (-1, 1): W.box((FX+s*1.10, 1.14, FZ), (.14, 2.28, .16), WD, 'wood'); W.box((FX+s*1.10, .08, FZ), (.30, .16, .42), '#d8ccb8', 'stone'); W.block(FX+s*1.10, FZ, .18, .24)
W.box((FX, 2.23, FZ), (2.66, .16, .18), WD, 'wood'); W.box((FX, 2.34, FZ), (2.86, .07, .26), '#a83c34', 'trim'); W.box((FX, FY-.05, FZ), (2.10, .10, .15), WD, 'wood'); W.box((FX, .30, FZ), (2.10, .46, .08), BL, 'trim'); W.box((FX, .05, FZ), (2.10, .10, .12), WD, 'wood')
[W.box((FX+q, .30, FZ+.05), (.56, .32, .03), '#6cb4c8', 'trim') for q in (-.66, 0, .66)]; [W.add([ell((FX+q, .30, FZ+.07), .10, .10, .015), ell((FX+q-.15, .30, FZ+.07), .05, .05, .012), ell((FX+q+.15, .30, FZ+.07), .05, .05, .012)], GO, res=.4) for q in (-.66, 0, .66)]
for s in (-1, 1): W.add(extr([(0, 0), (-s*.26, 0), (-s*.16, -.07), (-s*.07, -.16), (0, -.26)], .05, (FX+s*1.03, 2.15, FZ)), '#b07c5c', 'wood', res=.6)
W.block(FX, FZ, 1.1, .16); W.mark('chan', FX, 1.32, FZ-.035); W.mark('kinh_to', FX, 1.375, FZ)
for s, c, k in ((-1, 0, 'toi'), (1, 1, 'tron')): W.box((FX+s*1.30, 2.23, FZ), (.34, .06, .08), WD, 'wood'); dl(FX+s*1.40, 1.86, FZ, .15, c, k, .18)
# vòng đèn khổng lồ: nền lụa xanh thẫm, vành tre, tua vàng, treo trên khung gỗ
LX, LYc, RR = 1.80, 1.30, .74
W.add([cyl((LX, LYc, FZ-.10), (LX, LYc, FZ-.06), RR, n=40)], lambda P, n: mix('#5aa4c4', '#235a88', ss(np.hypot(P[:, 0]-W.x0-LX, P[:, 1]-LYc), .05, .72)), 'trim', res=1.0, bake=False)
W.add(rods([(LX+math.cos(t)*RR, LYc+math.sin(t)*RR, FZ-.02) for t in np.linspace(0, PI2, 37)], .055, m=6), lambda P, n: mix('#c8503c', '#ffb46c', ss(n[:, 1]+n[:, 2]*.4, -.2, 1)), 'wood', res=.5, bake=False); W.add(rods([(LX+math.cos(t)*(RR-.05), LYc+math.sin(t)*(RR-.05), FZ+.02) for t in np.linspace(0, PI2, 37)], .018, m=4), GO, res=.5, bake=False)
for s in (-1, 1): W.box((LX+s*.90, 1.14, FZ-.06), (.10, 2.28, .10), WD, 'wood'); W.box((LX+s*.90, .07, FZ-.06), (.24, .14, .40), '#d8ccb8', 'stone'); W.block(LX+s*.90, FZ-.05, .15, .22)
W.box((LX, 2.25, FZ-.06), (2.10, .10, .12), WD, 'wood'); W.add([rod((LX, 2.24, FZ-.04), (LX, 2.05, FZ-.04), .025), rod((LX, LYc-RR-.03, FZ), (LX, LYc-RR-.36, FZ), .02, .06, m=7), ell((LX, LYc-RR-.05, FZ), .06, .06, .06)], GO, res=.5); W.block(LX, FZ-.05, .85, .16)
W.mark('lup', LX, LYc, FZ+.02); W.mark('nhom', -2.95, .0, -.72)
W.sign('Bến Hoa Đăng', (4.30, .92, -1.35), 1.30, .34, bg='#a83c34', edge=GO, fg='#ffe9a8', post=True)
chau(-4.35, -1.75, 1.0, '#3a78a4'); chau(3.55, -2.2, .95, '#3f8a98', 1); chau(5.6, -1.9, 1.0, '#c8604c')
cot(-5.3, -2.55, 2.7); cot(5.0, -2.6, 2.7); day((-5.3, 2.66, -2.55), (FX-1.3, 2.62, FZ-.6), 4, 2, .14, .12); day((LX+1.05, 2.58, FZ-.6), (5.0, 2.66, -2.6), 3, 5, .14, .08, t0=3); cot(FX-1.30, FZ-.62, 2.66); cot(LX+1.10, FZ-.62, 2.62)
def hoadang(x, z, c, s=1.0): W.add([lathe([(.02*s, 0), (.10*s, .02*s), (.15*s, .10*s), (.09*s, .05*s)], (x, -.12, z), n=9)], lambda P, n: mix(c, '#fff4c0', ss(P[:, 1], -.10, .02)*.7), 'glow', res=1.0, bake=False); W.add([ell((x, -.04, z), .05*s, .075*s, .05*s)], '#fff0a8', 'glow', res=.22, bake=False)
q = random.Random(5)
for k in range(15): hoadang(-5.6+k*.85+q.uniform(-.25, .25), -4.1-2.6*((k*7) % 5)/5-q.uniform(0, .4), LUA[k % 7], 1.25)
fishboat(W, 3.9, -5.6, y=-.18, L=2.2, hull='#3f86b8', band='#e8604c', yaw=6); dl(3.9, 1.05, -5.4, .16, 1, 'tron', .1); fishboat(W, -4.4, -6.3, y=-.18, L=2.2, hull='#3aa088', band='#ffc84a', yaw=-8)
for k, (x, w, c, cu) in enumerate(((-12.2, 2.7, '#ffd77c', 'go'), (-9.5, 2.6, '#ffc04c', 'xanh'), (-6.9, 2.4, '#ffe09c', 'lam'), (6.2, 2.6, '#ffc954', 'xanh'), (8.9, 2.5, '#ffd77c', 'go'), (11.6, 2.6, '#ffbe4c', 'lam'))):   # chừa mặt sông và trời đêm sau tấm kính
    nhaxa(x, -10.0, w, 1.8+.2*(k % 2), 2.75+.25*(k % 2), c, dict(xanh=TE, lam=BL, go=WL)[cu]); [dl(x+q_*w*.36, 1.28, -9.65, .16, k*2+(q_ > 0), 'tron', .08) for q_ in (-1, 1)]
# ── chung
W.zone('all', 0)
for x, z, c, cu in ((-21.3, -3.4, '#ffd77c', 'xanh'), (-6.75, -3.5, '#ffc04c', 'go'), (5.80, -4.1, '#ffd77c', 'go'), (20.2, -3.0, '#ffcf68', 'xanh')): nhapho(x, z, 2.5, 1.85, 2.75, c, cu)
for x, z in ((-18.8, -5.0), (-9.2, -5.4), (8.4, -4.6)): palm(W, x, z, 1.15) if x != 8.4 else None
forest_dry(W, .35); W.trees = [t for t in W.trees if not (8 < t[0] < 24 and t[2] < -12)]; W.mountains('soft')
W.zone('all', 0); W.clear(-24, 24, 1.4, 7)   # màn hình dọc: không để cỏ che tường
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
