import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch35', zones=dict(a=-12.5, b=0, c=12.5), theme='rainforest', seed=35, path='dirt', theme_over=dict(ground=['#46a080', '#66ba88', '#348874'], far=['#3c8c88', '#5cae9c'], leaf=['#1a5c66', '#2a8070', '#4aa474', '#8ccc7c'], grass=['#7cc878', '#4cac70', '#2f8c6c', '#206c60'], density=.7, flowers=dict(pink=.2, blue=.8, butter=.2), mount=['#5c94b4', '#84b4c8', '#bcdce0'])); W_init(W)
CR, BL, TE, RE, YE, OR, WO = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#f08a3c', '#c8925c'
L_NEN = lambda P, n: mix('#6a5058', '#94705c', ss(n[:, 1]+nz3(P, 5)*.4, -.4, .8))
def den(x, y, z, s=1.0, col='#ffd884', treo=0):   # đèn bão: đế thép xanh, bóng kính vàng, quai
    treo and W.add([rod((x, y+.26*s, z), (x, y+.26*s+treo, z), .007, m=3)], '#5c4a50', res=.3)
    W.add([cyl((x, y, z), (x, y+.045*s, z), .075*s, .070*s, n=14), cyl((x, y+.19*s, z), (x, y+.25*s, z), .062*s, .030*s, n=14)]+[rod((x+a*.066*s, y+.04*s, z), (x+a*.060*s, y+.20*s, z), .006*s, m=4) for a in (-1, 1)], BL, 'trim', res=.4)
    W.add([ell((x, y+.115*s, z), .056*s, .078*s, .056*s)], col, 'trim', res=.4); W.add([ell((x, y+.115*s, z), .058*s, .080*s, .058*s)], mix_hex(col, '#fff4c8', .5), 'glow', res=.4, bake=False)
def la(x, y, z, a, L=.9, w=.30, c=('#2a8464', '#8cd484')):   # tàu lá chuối trải nằm
    V_, F_ = [], []; n = 7
    for i in range(n):
        u = i/(n-1); q = w*math.sin(math.pi*min(1, u*.92+.08))**.6*.5; cx_, cz = x+math.cos(a)*L*u, z+math.sin(a)*L*u*.72; b = len(V_); px, pz = -math.sin(a), math.cos(a)*.72
        V_ += [(cx_-px*q, y+.004+.02*math.sin(u*5), cz-pz*q), (cx_, y+.030+.02*math.sin(u*5), cz), (cx_+px*q, y+.004+.02*math.sin(u*5), cz+pz*q)]
        if i: F_ += [(b-3, b-2, b+1, b), (b-2, b-1, b+2, b+1)]
    W.mesh(V_, F_, lambda P, n_: mix(c[0], c[1], ss(P[:, 1]-y, .0, .045)), 'foliage', flip_to=(0, 1, 0))
def cayrung(x, z, s=1.0, H=3.6):   # cây rừng già: thân xám xanh, rễ bạnh, rêu ngả lam
    caygo(W, x, z, s, H=H)
# suối sáng trăng sau khu a, b; sau khu c là rừng
W.zone('all', 0); W.water(-30, 7.0, -7.4, -4.9, y=-.10, shore=.8)
# ── a · trạm cứu hộ: hiên gỗ có bàn trực đêm, radio nhỏ; hốc lá cạnh trạm
W.zone('a')
xetin(W, -2.95, -1.15)
XR = .95; W.room(XR, -1.55, w=4.0, d=2.2, h=2.05, wall=('clapboard', '#e4c89c'), floor=('deck', '#ffffff'), roof=('shingle', '#4a8494'), rtype='shed', back_window=[(1.15, 1.28, 1.05, .78)], side=.55, posts='#3c6f86', beam='#3c6f86', oh=.42); ZB = -3.75+.04
W.sign('Trạm Cứu Hộ', (XR, 1.80, -1.06), 1.50, .34, bg=TE, edge='#2f6664')
W.table(XR-.62, -2.30, 1.55, .56, .62, id='ban', col='#d8a468', leg=BL)   # bàn trực đêm
RX, RY, RZ_ = XR-.95, .64, -2.30; W.add([box((RX, RY+.12, RZ_), .19, .12, .075, .03)], '#e8743c', 'trim', res=.7); W.add([cyl((RX-.075, RY+.12, RZ_+.07), (RX-.075, RY+.12, RZ_+.085), .080, n=18)], '#fff0d0', 'trim', res=.6); [W.box((RX-.075, RY+.12+q*.035, RZ_+.089), (.12-.03*abs(q), .010, .008), '#8a5a4a', 'trim') for q in (-1, 0, 1)]; W.box((RX+.095, RY+.165, RZ_+.078), (.11, .05, .012), '#ffe08a', 'trim'); W.box((RX+.095, RY+.165, RZ_+.082), (.11, .05, .012), '#ffd45a', 'glow'); [W.ball((RX+.065+q*.06, RY+.08, RZ_+.078), .017, '#fff0d0', res=.4) for q in (0, 1)]; W.add([rod((RX+.15, RY+.23, RZ_-.02), (RX+.30, RY+.62, RZ_-.04), .007, m=4), ball((RX+.30, RY+.62, RZ_-.04), .015)], '#a8b4bc', 'trim', res=.3); W.add([tube([(RX-.15, RY+.24, RZ_), (RX-.10, RY+.30, RZ_), (RX+.10, RY+.30, RZ_), (RX+.15, RY+.24, RZ_)], .012)], '#5c4a50', 'trim', res=.4)
W.mark('radio', RX, RY+.30, RZ_+.1); W.mark('thiepban', RX+.42, RY+.135, RZ_+.05); den(XR-.02, RY, RZ_-.05, 1.05); openbook(W, XR-.30, RY, RZ_+.10, .8)
W.add([cyl((RX+.62+q*.03, RY, RZ_-.16), (RX+.62+q*.05, RY+.20, RZ_-.17), .008) for q in (-1, 0, 1)], '#f0b83c', 'trim', res=.3); W.add([cyl((RX+.62, RY, RZ_-.16), (RX+.62, RY+.11, RZ_-.16), .05, .055, n=14)], TE, 'trim', res=.4)
W.chair(XR-.62, -2.95, 0, col='#5a9cb4'); W.shelf(XR+1.60, -3.42, .62, 1.25, .3, 3, col=WO, fill='mix')
W.box((XR-1.20, 1.36, ZB+.02), (.86, .66, .03), '#d8a468', 'trim'); W.box((XR-1.20, 1.36, ZB+.04), (.78, .58, .02), '#dff0e0', 'trim')   # bản đồ rừng
W.add([ell((XR-1.38, 1.42, ZB+.052), .15, .12, .008), ell((XR-1.03, 1.28, ZB+.052), .18, .13, .008)], '#6cb88c', 'trim', res=.4); W.add([tube([(XR-1.55, 1.20, ZB+.06), (XR-1.25, 1.33, ZB+.06), (XR-1.10, 1.46, ZB+.06), (XR-.85, 1.52, ZB+.06)], .011)], '#4a94c8', 'trim', res=.3); [W.ball((XR-1.20+a, 1.36+b, ZB+.065), .022, c, res=.4) for a, b, c in ((-.2, .1, RE), (.12, -.1, YE), (.24, .14, RE))]
W.crate(XR+1.02, -3.0, .46, col='#d8ac74'); cushion(W, XR+1.02, .50, -3.0, '#7cc0d0', .19); W.crate(XR+1.62, -2.45, .36, col=BL)   # thùng gỗ lót vải mềm
W.add([cyl((XR+.45, .05, -2.9), (XR+.45, .10, -2.9), .17, n=18), box((XR+.45, .32, -3.02), .02, .24, .02), cyl((XR+.45, .60, -3.03), (XR+.45, .60, -2.98), .12, n=18)], TE, 'trim', res=.5); W.add([cyl((XR+.45, .60, -2.985), (XR+.45, .60, -2.97), .095, n=18)], CR, 'trim', res=.5)   # cân
for x in (XR-1.55, XR+.95): den(x, 1.42, -1.42, 1.15, treo=.36)
W.window(XR-.10, 1.28, ZB, .5, .55, frame='#3c6f86')
W.mark('gia', 3.62, .012, -.62); W.clear(2.95, 4.35, -1.2, -.1)
def hocla(x, z):   # hốc đất lót lá: mái rêu, cửa tối, ổ lá phía trước
    W.clay([([ell((0, .44, -.30), .92, .66, .52), ell((-.62, .24, -.02), .36, .36, .36), ell((.66, .22, -.04), .36, .34, .36)], lambda P, n: mix(mix('#7a5a58', '#b08a70', ss(n[:, 1]*.5+n[:, 2]*.5, -.5, .8)), '#5cae78', ss(n[:, 1]+nz3(P, 5)*.35, .45, .85)))], (x, 0, z), 0, voxel=.045, tris=900, clay_amp=.02, prof='stone')
    W.add([ell((x, .40, z+.13), .44, .38, .14)], lambda P, n: mix('#2a2438', '#5a4450', ss(P[:, 1], .05, .75)), 'trim', res=.6, bake=False); W.add([ell((x, .02, z+.30), .74, .16, .40)], L_NEN, 'stone', res=.6); W.mark('o', x, .175, z+.30); W.block(x, z, .95, .55)
    for k in range(9): la(x-.04, .165, z+.30, .7*k, .52, .17, ('#b07040', '#f0bc6c') if k % 3 == 0 else ('#4a9464', '#a8d47c'))
    duongxi(W, x-.98, z+.36, .44); duongxi(W, x+.98, z+.30, .46); [W.ball((x+q, .78+.12*(1-abs(q)), z-.02), .035, '#ffe6a0', res=.3) for q in (-.4, .1, .42)]
hocla(5.75, -1.35)
cayrung(-5.7, -2.7, 1.1); cayrung(3.9, -3.7, 1.05); cayrung(7.35, -3.0, 1.2); lato(W, -4.55, -2.0, .95); duongxi(W, -4.6, -.75, .5); lato(W, 4.75, -2.75, 1.05); W.tree(-1.9, -4.4, .85, 'banana'); duongxi(W, 3.35, -1.7, .5)
dayleo(W, -6.4, -5.0, 2.8, -2.2, 4, 1.1, hoa='#c8b4f4'); W.sign('Nói khẽ\nđi nhẹ', (-1.55, .74, -1.02), .78, .46, bg='#fff4dc', fg='#2f6664', edge=TE, post=True)
# ── b · lối mòn rừng đêm: bờ đất cao, ụ mối, suối sáng trăng, núi đá xa
W.zone('b')
YB = .495
W.clay([([ell((x, .16, z), .82, .34, .56) for x, z in ((-2.3, .02), (-1.3, .10), (-.3, .06), (.7, .10), (1.7, .02), (2.6, -.05))], lambda P, n: mix(mix('#6a5060', '#a88470', ss(n[:, 1]*.5+n[:, 2]*.5, -.5, .8)), '#4e9c78', ss(n[:, 1]+nz3(P, 4)*.35, .35, .8)))], (0, 0, -1.95), 0, voxel=.055, tris=1500, clay_amp=.018, prof='stone'); W.block(.15, -1.95, 3.1, .62)
W.clay([([ell((x, .315, .02), .66, .185, .46) for x in (-2.0, -1.2, -.4, .4, 1.2, 2.0)], lambda P, n: mix(mix('#7c5c5c', '#b48c70', ss(n[:, 1]+nz3(P, 6)*.4, .2, .9)), '#58a87c', ss(n[:, 1]*.3+nz3(P, 3.2)*.9-.55*ss(P[:, 2], .1, .4), .55, .75)*.8))], (0, 0, -1.95), 0, voxel=.045, tris=1100, clay_amp=.008, prof='stone')   # mặt lối tê tê hay đi
W.clear(-3.2, 3.4, -2.7, -1.2); W.mark('bo', -.55, YB, -1.92)
MX = 1.30; W.clay([([ell((0, .26, 0), .42, .40, .33), ell((.10, .58, -.02), .24, .42, .21), ell((.14, .92, -.03), .12, .26, .11), ell((-.20, .40, .05), .17, .26, .17), ell((.36, .24, .06), .20, .30, .19), ell((-.06, .16, .22), .20, .20, .14)], lambda P, n: mix(mix('#7c5048', '#c88c64', ss(n[:, 1]*.4+n[:, 2]*.6+nz3(P, 7)*.4, -.6, .8)), '#f0c08c', ss(n[:, 1], .5, 1)*.5))], (MX, YB-.10, -1.98), 0, voxel=.035, tris=1100, clay_amp=.02, prof='stone')   # ụ mối thấp
W.add([ell((MX-.335, YB+.15, -1.80), .040, .088, .045, (0, 40, 10)), ell((MX-.350, YB+.075, -1.79), .050, .040, .045, (0, 40, 0))], '#3a2830', 'trim', res=.5); W.mark('lo', MX-.37, YB+.135, -1.79)
W.fence(-4.1, -.66, 3.9, -.66, 'rope'); W.sign('Đứng sau dây,\nnói thầm', (-3.62, 1.10, -.90), 1.02, .50, bg='#fff4dc', fg='#c8483a', edge=OR, post=True)
W.cyl((3.35, 0, -.92), .035, 1.25, '#5c4a50', prof='wood', res=.4); W.add([cap((3.35, 1.22, -.92), (3.12, 1.26, -.92), .022)], '#5c4a50', 'wood', res=.3); den(3.12, .95, -.92, 1.1, '#ff8a6c', .04); W.block(3.35, -.92, .08); W.box((2.55, .30, -.98), (.75, .05, .30), WO, 'wood'); [W.box((2.55+a*.3, .14, -.98), (.05, .28, .22), '#9a6c48', 'wood') for a in (-1, 1)]; W.block(2.55, -.98, .40, .18); W.mark('ghe', 2.42, .325, -.98)
khuc(W, -4.5, -1.55, 1.3, .17, 14); duongxi(W, -2.75, -2.55, .52, y=.2); duongxi(W, 2.75, -2.45, .55, y=.2); duongxi(W, .15, -2.75, .5, y=.12); lato(W, -3.75, -2.7, 1.0); lato(W, 4.05, -2.35, .95); duongxi(W, 4.45, -1.0, .45)
cayrung(-5.6, -3.2, 1.2); cayrung(5.6, -3.0, 1.2); cayrung(-2.9, -4.35, .8, 4.6); W.tree(4.3, -4.3, .85, 'banana'); dayleo(W, -5.0, -3.4, 3.0, -2.9, 4, 1.3, hoa='#c8b4f4'); dayleo(W, 4.0, 5.3, 3.0, -2.7, 4, 1.2)
for x, y in ((-5.45, 1.2), (-5.1, 1.55), (5.35, 1.3)): phonglan(W, x, y, -2.75, '#d8c0ff', 1.3)
W.add([ell((q, -.03, -5.9+.3*(k % 2)), .34, .10, .24) for k, q in enumerate((-1.3, -.5, .3, 1.1))], '#b4c4d4', 'stone', res=.5); reeds(W, 2.6, -4.85, 9, .8); reeds(W, -1.9, -4.8, 8, .7)
# ── c · rạp lá trong rừng: ổ lá khổng lồ, màn vải màu trăng căng giữa bốn cột tre
W.zone('c')
CX_, CZ_ = -.35, -1.95
W.add([cyl((CX_, -.02, CZ_), (CX_, .10, CZ_), 1.95, 1.88, n=40)], L_NEN, 'stone', res=.9, at=None) if 0 else W.mesh([(CX_+math.cos(t)*2.0*q, y, CZ_+math.sin(t)*1.02*q) for q, y in ((1.0, .0), (.96, .10), (.0, .135)) for t in np.linspace(0, PI2, 33)[:-1]], [(j*32+k, j*32+(k+1) % 32, (j+1)*32+(k+1) % 32, (j+1)*32+k) for j in (0, 1) for k in range(32)], L_NEN, 'stone', flip_to=(0, 1, 0))
for k in range(18): t = PI2*k/18+.1; la(CX_+math.cos(t)*1.02, .125, CZ_+math.sin(t)*.50, t, 1.0, .46, (('#2a8468', '#94d88c'), ('#2f7484', '#7cc8bc'), ('#4a9464', '#bcdc84'))[k % 3])
for k in range(12): t = PI2*k/12; la(CX_, .150, CZ_, t, 1.12, .50, (('#a86c44', '#ecb870'), ('#3c8c6c', '#a4d88c'))[k % 2])
W.block(CX_, CZ_, 1.95, .98); W.mark('be', CX_, .185, CZ_)
XT = [-3.05, 2.35]; ZM = -3.55
for x in XT: W.add(rods([(x, 0, ZM), (x+.02, 1.45, ZM), (x, 2.75, ZM)], .055, m=8), lambda P, n: mix('#8cb868', '#d4d884', ss(np.sin(P[:, 1]*13), .6, .95)), 'wood', res=.5); W.block(x, ZM, .1)
W.add([cap((XT[0]-.25, 2.66, ZM), (XT[1]+.25, 2.66, ZM), .045)], '#b8c474', 'wood', res=.4)
nx, ny = 30, 9; VV = [(XT[0]+.10+(XT[1]-XT[0]-.20)*i/nx, .34+.05*math.sin(i*.9)*(j == 0)+2.27*j/ny, ZM+.03+.045*math.sin(i*1.15+.4*j)*(1-.6*j/ny)) for j in range(ny+1) for i in range(nx+1)]
W.mesh(VV, [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)], lambda P, n: mix(mix('#a4c8ec', '#f0f6ff', ss(-np.hypot((P[:, 0]-12.5-CX_)/2.4, (P[:, 1]-1.35)/1.5), -1.05, -.25)), '#6c9cd0', ss(np.abs(n[:, 0]), .10, .45)*.35), 'trim', flip_to=(0, 0, 1), bake=False)
for k, x in enumerate(np.linspace(XT[0]+.3, XT[1]-.3, 6)): den(float(x), 2.24-.10*math.sin(k*2.1), ZM+.16, .95, ('#ffd884', '#ffb87c')[k % 2], .16)
W.mark('nhom', -3.35, 0, -.55); W.mark('tam', 2.62, 0, -1.30); W.block(2.62, -1.32, .70, .22); W.clear(1.9, 3.35, -1.7, -.9)
KX = 1.62
for q in (-1, 1): W.box((KX+q*.34, .46, -1.32), (.05, .92, .24), WO, 'wood')
for y in (.13, .40, .67): W.box((KX, y, -1.30), (.68, .035, .24), '#e0b078', 'wood')
W.box((KX, .50, -1.43), (.66, .80, .02), '#3c7c8c', 'trim'); W.block(KX, -1.32, .38, .14)
W.sign('Xem thật khẽ', (5.35, .90, -1.55), 1.15, .32, bg=RE, edge='#a83c34', post=True)
dacum(W, -4.45, -1.65, .5, col='#a8b4c8'); dacum(W, 4.75, -2.15, .5, col='#a8b4c8'); duongxi(W, -4.35, -.85, .45); duongxi(W, 4.45, -1.25, .42); lato(W, -4.1, -3.0, 1.0); lato(W, 3.55, -2.95, .95); khuc(W, 6.35, -1.7, 1.2, .16, -12)
cayrung(-5.7, -3.3, 1.2); cayrung(5.7, -3.4, 1.2); cayrung(-1.9, -5.4, .9, 4.6); cayrung(2.6, -5.6, .95, 4.6); dayleo(W, -5.2, -3.7, 3.0, -2.9, 4, 1.2, hoa='#c8b4f4')
# ── chung
W.zone('all', 0)
for x in (-6.5, 6.3): lato(W, x, -1.9, .95); duongxi(W, x+.7, -.8, .5)
for x, z, s in ((-20, -26, 1.1), (-9, -30, 1.3), (-1.5, -27, 1.0), (5.5, -31, 1.25), (17, -28, 1.2)): nuidavoi(W, x, z, s, '#8cb0cc')
[blades(W, x, 2.0, 10, .42, .30, '#1f6c64', '#6cc48c') for x in np.arange(-20, 21, 3.3)]
forest_dry(W, .8); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
