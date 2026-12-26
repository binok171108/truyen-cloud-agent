import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch27', zones=dict(a=-12.5, b=0, c=12.5), theme='coast', seed=27, path='board', theme_over=dict(ground=['#84b45c', '#b0cc74', '#6c9c5c'], far=['#7cb48c', '#a4cc9c'], density=.55, flowers=dict(daisy=.8, lavender=.5), grass=['#dce494', '#b0cc68', '#7cac5c', '#5c8c54'], waterCol=['#2f7cac', '#4f9cc0', '#1f6494', '#dcf2f6'], mount=['#8cb0cc', '#aecadc', '#e4f0f6'], hill=.25)); W_init(W)
def over(c, col, m): m = np.clip(np.asarray(m, float), 0, 1)[:, None]; return c*(1-m)+hexrgb(col)*m
def soft(d, w): return ss(-d, -w, w)
CR, BL, TE, RE, YE, OR, NA = '#fff6e4', '#3c80a6', '#2f8c98', '#e8604c', '#ffc84a', '#f0884a', '#2f5f84'
r = W.rs; WY = -.16
W.zone('b'); W.water(-70, 70, -46, -5.0, y=WY, shore=1.1)
W.zone('all', 0); V_ = []; F_ = []
for k in range(70):   # đầu sóng bạc ngoài khơi: gió thổi suốt ngày
    x, z = r.uniform(-30, 30), -6.6-r.random()**1.6*20; s = (.5+.05*abs(z))*r.uniform(.6, 1.3); i = len(V_); V_ += [(x+s*a, WY+.012, z+s*b) for a, b in ((-.5, 0), (-.2, .055), (.2, .05), (.5, -.01), (.2, -.045), (-.2, -.03))]; F_ += [(i, i+1, i+2, i+3, i+4, i+5)]
W.mesh(V_, F_, '#f4fcff', 'distant', flip_to=(0, 1, 0), bake=False)
def dem(x, z, s=.4, c=('#5c9c50', '#d4dc6c'), y=None):   # cây đệm tròn xoe, thấp lè tè
    y = W.h(W.x0+x, z) if y is None else y; W.add([ell((x, y+.02, z), s, s*.52, s*.8), ell((x+s*.72, y, z+s*.2), s*.55, s*.34, s*.5)], lambda P, n: mix(mix(c[0], c[1], ss(n[:, 1]+nz3(P, 9)*.3, .0, .95)), '#fff4b0', ss(nz3(P, 24, 3), .72, .92)*ss(n[:, 1], .3, .6)), 'foliage', res=.42); W.clear(x-s, x+s*1.2, z-s*.8, z+s*.8)
def tus(x, z, s=.6, n=18): coto(W, x, z, s, '#7c9c4c', '#ecdc94', n)
def vung(x, z, a, b):   # vũng nước trong giữa cỏ
    q = np.linspace(0, PI2, 25)[:-1]; y = W.h(W.x0+x, z)+.022; W.mesh([(x+a*math.cos(t)*(1+.12*math.sin(3*t)), y, z+b*math.sin(t)*(1+.1*math.cos(2*t))) for t in q]+[(x, y, z)], [(k, (k+1) % 24, 24) for k in range(24)], lambda P, n: mix('#4c9cc0', '#b8e4f0', ss(nz3(P, 5), -.2, .7)), 'trim', flip_to=(0, 1, 0)); W.add([ell((x+a*1.04*math.cos(t)*(1+.12*math.sin(3*t)), y-.02, z+b*1.06*math.sin(t)*(1+.1*math.cos(2*t))), .085, .045, .07, (0, t*50, 0)) for t in q[::2]], '#a0a8b0', 'stone', res=.35); W.clear(x-a*1.2, x+a*1.2, z-b*1.2, z+b*1.2)
def haicau(x, z, s=1.0, f=1):   # hải cẩu voi nằm ườn trên bãi đá xa
    W.add([ell((x, WY+.30, z), .85*s, .24*s, .3*s), cap((x+f*.45*s, WY+.34, z), (x+f*.78*s, WY+.34+.36*s, z+.08), .22*s, .15*s), ell((x+f*.86*s, WY+.40+.40*s, z+.10), .15*s, .13*s, .13*s), ell((x+f*1.0*s, WY+.36+.38*s, z+.12), .07*s, .09*s, .07*s), ell((x-f*.86*s, WY+.24, z), .18*s, .07*s, .22*s)], lambda P, n: mix('#6c5a64', '#c4a898', ss(n[:, 1], -.4, .9)), 'distant', res=.45, bake=False)
def dao(x, z, s, h, snow=True):   # đảo núi xa, đỉnh vương tuyết
    W.add([ell((x+a*s, WY-.3, z+e), c*s, b*h, c*.5*s, (0, 0, t)) for a, b, c, e, t in ((0, 1.0, 2.6, 0, 3), (-2.2, .62, 2.2, .5, -5), (2.4, .70, 2.3, .3, 6), (.9, .82, 1.6, .9, 0))], lambda P, n: mix(mix(mix('#5c84a0', '#8cb4b4', ss(n[:, 0]*.5+nz3(P, .9)*.5, -.4, .7)), '#90c08c', ss(-P[:, 1]/h, -.42, -.10)*.8), '#fbfdff', ss(P[:, 1]/h+nz3(P*np.array([1, .3, 1]), 1.8)*.13, .58, .66)*snow), 'distant', res=.8, bake=False)
def day(a, b, sag=.0, r_=.010, c='#f4e4bc', n=3): W.add(rods([(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t-sag*math.sin(math.pi*t), a[2]+(b[2]-a[2])*t) for t in np.linspace(0, 1, n)], r_, m=4), c, res=.3)
# ── a · trạm đo gió: nhà vòm tròn neo dây chống gió
W.zone('a'); xetin(W, -2.95, -1.15)
HX, HZ, R0, FY = 1.25, -2.45, 1.16, .20
W.add([cyl((HX, .02, HZ), (HX, FY, HZ), R0+.22, R0+.20, n=36)], '#c8986c', 'wood', res=.8); W.box((HX, .08, HZ+R0+.28), (1.0, .14, .34), '#dcb088', 'wood'); W.block(HX, HZ, R0+.05, R0+.10)
def vom(P, n):
    a = np.arctan2(P[:, 0]-HX, P[:, 2]-HZ); k = np.floor((a/PI2*12)+.5) % 2; c = np.where((k == 0)[:, None], hexrgb('#3f9cb4'), hexrgb('#5cb4c4')); y = P[:, 1]; s = np.abs(((a/PI2*12)+.5) % 1-.5); c = over(c, '#2a6c88', ss(s, .470, .490)); c = over(c, CR, soft(np.abs(y-.62)-.085, .01)); return over(c, OR, soft(np.abs(y-.62)-.040, .01))
W.add(lathe(curve([(R0, 0), (R0+.02, .45), (R0*.97, .88), (R0*.80, 1.30), (R0*.48, 1.60), (0, 1.72)], 5), (HX, FY, HZ), n=48), vom, 'architecture', res=1.0)
W.add([cyl((HX, FY+1.66, HZ), (HX, FY+1.86, HZ), .16, .13, n=14)], CR, 'trim', res=.5); W.add([ell((HX, FY+1.88, HZ), .20, .07, .20)], OR, 'trim', res=.5)
W.add([box((HX, FY+.62, HZ+R0-.01), .37, .62, .07, .14)], CR, 'trim', res=.6); W.add([box((HX, FY+.60, HZ+R0+.05), .30, .56, .04, .12)], YE, 'trim', res=.6); W.add([cyl((HX, FY+.82, HZ+R0+.07), (HX, FY+.82, HZ+R0+.10), .13, n=20)], '#a8dcec', 'trim', res=.6); W.add([ring((HX, FY+.82, HZ+R0+.10), .135, .018, 'z', 20)], CR, 'trim', res=.4); W.ball((HX+.22, FY+.50, HZ+R0+.11), .030, RE, res=.4)
for s in (-1, 1):   # cửa sổ tròn
    a = s*math.radians(46); c = np.array([HX+math.sin(a)*(R0-.02), FY+.98, HZ+math.cos(a)*(R0-.02)]); d = np.array([math.sin(a), .20, math.cos(a)]); W.add([cyl(tuple(c-d*.03), tuple(c+d*.05), .215, n=22)], CR, 'trim', res=.6); W.add([cyl(tuple(c), tuple(c+d*.065), .165, n=22)], lambda P, n: mix('#7cc4e0', '#e0f4fa', ss(P[:, 1], 1.02, 1.35)), 'trim', res=.6)
for a in (-1.05, 1.05, 2.3, -2.3): day((HX+math.sin(a)*.86, FY+1.42, HZ+math.cos(a)*.86), (HX+math.sin(a)*1.95, .05, HZ+math.cos(a)*1.62)); W.add([cap((HX+math.sin(a)*1.98, 0, HZ+math.cos(a)*1.65), (HX+math.sin(a)*1.92, .16, HZ+math.cos(a)*1.60), .025)], RE, res=.3)
W.sign('Trạm Đo Gió', (HX, 2.24, HZ+.34), 1.62, .35, bg=NA, edge='#ffd884'); [W.box((HX+q*.52, 1.88, HZ+.26), (.07, .62, .06), '#8c6a58', 'wood') for q in (-1, 1)]
# cột gió
MX, MZ = -.82, -2.35; W.cyl((MX, 0, MZ), .13, .14, '#8c98ac', prof='trim'); W.cyl((MX, 0, MZ), .036, 3.02, CR, prof='trim', res=.45); [W.cyl((MX, .5+k*.62, MZ), .039, .20, RE, prof='trim', res=.4) for k in range(4)]; W.box((MX, 2.62, MZ), (.86, .035, .035), '#5a6c8c', 'trim'); W.cyl((MX+.40, 2.62, MZ), .018, .20, '#5a6c8c', prof='trim', res=.4); W.mark('choc', MX+.40, 2.90, MZ); W.mark('tui', MX-.04, 2.36, MZ+.05); W.mark('tuic', 0, 0, 0); W.block(MX, MZ, .16)
for a in (-.7, .75): day((MX, 2.1, MZ), (MX+a, .03, MZ+.35))
# lều khí tượng chớp gỗ, tấm pin mặt trời, thùng đồ
SX, SZ = 3.05, -2.75
for a in (-1, 1): [W.box((SX+a*.24, .38, SZ+b*.18), (.045, .76, .045), CR, 'wood') for b in (-1, 1)]
W.box((SX, 1.03, SZ), (.62, .54, .48), CR, 'trim'); [W.box((SX, .84+k*.085, SZ+.245), (.52, .040, .03), '#c4d4e4', 'trim', rot=(28, 0, 0)) for k in range(5)]; W.box((SX, 1.35, SZ), (.76, .07, .62), '#3f8cac', 'trim'); W.block(SX, SZ, .34, .27)
W.box((5.15, .62, -2.35), (1.15, .05, .72), '#2a4c80', 'trim', rot=(38, -12, 0)); [W.box((5.15+q*.27, .645, -2.33), (.018, .05, .71), '#9cc4e4', 'trim', rot=(38, -12, 0)) for q in (-1, 0, 1)]; [W.cyl((5.15+q*.42, 0, -2.45), .03, .60, '#8c98ac', prof='trim', res=.4) for q in (-1, 1)]; W.block(5.15, -2.4, .6, .3)
W.barrel(4.55, -3.05, .20, .48, '#e8784c'); W.barrel(4.98, -3.25, .20, .48, '#3f8cac'); W.crate(-1.55, -2.95, .38, col='#5aa4b8'); W.crate(-1.62, -2.95, .28, y=.39, col='#ecb868'); lifering(W, -1.55, .24, -2.72, .13, RE)
W.mark('gia', 3.75, .012, -.62); W.clear(3.0, 4.6, -1.2, -.1)
W.table(2.72, -1.62, .62, .40, .46, id='ban', col='#e8c08c', leg=BL)
vung(5.3, -.95, .62, .26); dem(5.95, -1.55, .40); dem(-4.7, -1.75, .42); dem(-1.75, -1.72, .26, ('#6c9c5c', '#e4dc7c')); dem(6.6, -2.6, .55); dem(-.15, -3.9, .45); tus(-5.35, -1.0, .75); tus(-4.35, -3.1, .85); tus(6.15, -3.5, .85); tus(4.35, -1.85, .5); tus(-2.4, -3.6, .7); dacum(W, -5.6, -2.6, .6, '#a8b4c4'); dacum(W, 6.9, -1.4, .45, '#a8b4c4'); dacum(W, 2.4, -4.55, .5, '#a0acc0')
haicau(-3.1, -7.0, .95, 1); W.add([ell((-2.9, WY-.05, -7.0), 2.3, .20, .8)], '#8c9cb0', 'distant', res=.6, bake=False); haicau(-4.6, -7.2, .7, -1); dao(-7.0, -26, 1.5, 5.4); dao(7.5, -30, 1.1, 3.2, False)
# ── b · sườn dốc cỏ có tổ, nhìn thẳng ra biển
W.zone('b')
def goto(x, z, R_, H, mk):   # tổ: gò tròn bằng cỏ, rêu, đất
    W.add(lathe(curve([(R_*1.15, 0), (R_*.98, H*.55), (R_*.80, H*.97), (R_*.62, H), (R_*.40, H*.84), (0, H*.80)], 4), (x, W.h(W.x0+x, z)-.02, z), n=26), lambda P, n: mix(mix('#8c7448', '#dcc484', ss(np.sin(P[:, 1]*70+nz3(P, 10)*2.4), -.4, .9)), '#94b45c', ss(nz3(P, 6, 4), .15, .6)*.8), 'foliage', res=.55); W.mark(mk, x, W.h(W.x0+x, z)+H*.80-.03, z); W.block(x, z, R_)
    for t in np.linspace(0, PI2, 10)[:-1]: blades(W, x+math.cos(t)*R_*1.12, z+math.sin(t)*R_*1.05, 6, .17, .12, '#7c9c4c', '#ece09c', .018, .5)
goto(-1.95, -2.55, .60, .34, 'to'); goto(3.75, -4.05, .46, .26, 'ton')
W.add([ell((.72, -.04, -2.60), 1.05, .25, .62), ell((1.35, -.05, -2.75), .75, .20, .5)], lambda P, n: mix('#7cac58', '#c0d47c', ss(n[:, 1]+nz3(P, 4)*.25, .2, 1)), 'foliage', res=.55); W.mark('go', .72, .205, -2.60); W.block(.72, -2.6, .95, .5); W.clear(-.5, 2.2, -3.2, -1.9)
W.fence(-3.9, -1.18, 4.3, -1.18, 'rope'); W.sign('Đi trên lối ván', (4.15, .80, -1.36), 1.25, .30, bg=RE, edge='#a83c34', post=True)
vung(-.45, -3.85, .7, .26); dem(-3.35, -2.05, .40); dem(2.6, -2.05, .28, ('#6c9c5c', '#e4dc7c')); dem(-.55, -1.72, .20); dem(5.0, -1.8, .46); dem(-4.7, -.95, .36); dem(2.35, -3.9, .42); tus(-3.75, -3.2, .85, 22); tus(-5.1, -1.9, .85, 22); tus(4.6, -3.0, .9, 22); tus(5.9, -1.1, .7); tus(-.9, -4.4, .6); tus(5.5, -4.1, .85); tus(1.4, -4.6, .5)
dacum(W, -5.75, -3.2, .65, '#a8b4c4'); dacum(W, 5.95, -2.4, .55, '#a0acc0'); dacum(W, 2.9, -5.7, .45, '#8c9cb4')
for x, z, s, h in ((-4.6, -9.0, .8, 2.0), (-5.8, -9.6, .7, 1.2), (6.0, -10.5, .8, 1.5)): W.add([ell((x, WY, z), .95*s, h*.62, .7*s, (0, 0, 7)), ell((x+.30*s, WY+h*.35, z+.1), .55*s, h*.55, .45*s, (0, 0, -9)), ell((x-.75*s, WY-.05, z+.2), .8*s, h*.30, .5*s), ell((x+.95*s, WY-.05, z+.2), .5*s, h*.22, .4*s)], lambda P, n, h=h: mix(mix('#5c7494', '#a8b8c8', ss(n[:, 0]*.5+nz3(P*np.array([1, 2.6, 1]), 1.4)*.5, -.4, .7)), '#9cc47c', ss(n[:, 1], .5, .8)), 'distant', res=.55, bake=False)
dao(5.5, -30, 1.3, 3.4)
# ── c · sân gió: vũng biển có viền đá, sau lưng là con sóng khổng lồ
W.zone('c'); ZS = -1.75
q = np.linspace(0, PI2, 41)[:-1]; W.mesh([(2.55*math.cos(t), .13, ZS+1.02*math.sin(t)) for t in q]+[(0, .13, ZS)], [(k, (k+1) % 40, 40) for k in range(40)], lambda P, n: mix('#2f7cac', '#7ccce0', ss(nz3(P*np.array([1, 1, 2.6]), 3.2), -.1, .6)), 'trim', flip_to=(0, 1, 0)); W.block(0, ZS, 2.6, 1.02); W.clear(-2.8, 2.8, -3.0, -.6); W.mark('be', 0, .13, ZS)
W.add([ell((2.66*math.cos(t), .07, ZS+1.10*math.sin(t)), .23+.05*math.sin(k*2.3), .13+.035*math.sin(k*1.7), .16+.03*math.cos(k*3.1), (0, -math.degrees(t)+90, 0)) for k, t in enumerate(np.linspace(0, PI2, 35)[:-1])], lambda P, n: mix(mix('#8494ac', '#d4dae0', ss(n[:, 1]+nz3(P, 5)*.3, -.2, .9)), '#90b468', ss(nz3(P, 3.2, 2)+n[:, 1]*.3, .42, .62)), 'stone', res=.5)
HW = lambda u: .55+2.05*np.exp(-((u-.24)/.25)**2)+.75*ss(u, .30, .62)*np.clip(1.15-u*.55, 0, 1)
nu, nv = 46, 13; U = np.linspace(0, 1, nu); Q = np.linspace(0, 1, nv); PT = []
for v in Q:
    for u in U: h = float(HW(u)); PT.append((-3.75+7.4*u-.55*v**2.2*math.exp(-((u-.2)/.3)**2), h*(1-(1-v)**1.45)+.0, -3.30-.95*math.sin(math.pi*.80*v)+.75*v**4*min(1, h/2)))
def nuoc(P, n): u = (P[:, 0]-W.x0+3.75)/7.4 if abs(P[:, 0]).max() > 6 else (P[:, 0]+3.75)/7.4; t = P[:, 1]/HW(np.clip(u, 0, 1)); c = mix(mix('#1f5c94', '#2f88b4', ss(t, .05, .55)), '#8cd8e0', ss(t, .66, 1.0)); s = np.sin(u*46+3.2*t+1.4*np.sin(u*9)); return over(c, '#d8f4f6', ss(s, .80, .98)*ss(t, .12, .9)*.60)
W.mesh(PT, [(j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)], nuoc, 'trim', flip_to=(0, 0, 1), smooth_=True, bake=False)
TOP = PT[-nu:]; bk = []
for k in range(0, nu, 1):   # bọt sóng: cụm to nhỏ không đều, vài móng bọt chảy xuống
    x, y, z = TOP[k]; s = (.055+.075*min(1.3, y/2))*r.uniform(.75, 1.35); bk.append(ell((x, y+.01, z+.05), s*1.35, s, s))
    if k % 3 == 0 and y > .9: L = r.uniform(.6, 1.5); bk += [cap((x, y-.02, z+.09), (x-.05*L, y-.16*L*y/2, z+.10), s*.62, s*.26)]
    if y > 1.6 and r.random() < .35: bk.append(ball((x-.10-.12*r.random(), y+.10+.14*r.random(), z+.05), .028))
for k in range(16): t = k/15; bk.append(ell((-3.6+7.1*t, .06, -3.18+.05*math.sin(k*2)), .30, .10+.04*math.sin(k*1.7), .16))
W.add(bk, lambda P, n: mix('#b4dcec', '#ffffff', ss(n[:, 1]+n[:, 2]*.4, -.3, .7)), 'trim', res=.40, bake=False)
for s in (-1, 1): x = s*4.25; W.cyl((x, 0, -2.75), .11, .14, '#8c98ac', prof='trim'); W.cyl((x, 0, -2.75), .034, 2.55, CR, prof='trim', res=.45); [W.cyl((x, .4+k*.62, -2.75), .037, .22, (TE, OR)[k % 2], prof='trim', res=.4) for k in range(3)]; W.ball((x, 2.58, -2.75), .07, YE, res=.4); W.block(x, -2.75, .14)
W.mark('tuic', 4.22, 2.34, -2.70); W.mark('tuid', -4.28, 2.34, -2.70)
W.sign('Sân Gió', (4.75, 1.02, -1.55), 1.10, .32, bg=NA, edge='#ffd884', post=True); W.mark('nhom', -3.10, .0, -.62)
dem(-3.75, -1.65, .44); dem(3.35, -2.35, .30); dem(-5.0, -.9, .36); dem(5.75, -1.0, .40); dem(-3.0, -2.65, .30, ('#6c9c5c', '#e4dc7c')); tus(-4.75, -2.3, .85, 22); tus(5.2, -2.6, .9, 22); tus(4.75, -.75, .45, 12); tus(-5.7, -1.7, .7); tus(6.4, -1.6, .8); dacum(W, -5.7, -3.2, .65, '#a8b4c4'); dacum(W, 6.2, -3.1, .6, '#a0acc0'); vung(6.0, -.75, .5, .2)
dao(4.0, -28, 1.4, 4.0)
# ── chung
W.zone('all', 0)
for x in (-6.4, 6.4): dem(x, -1.4, .45); tus(x+.6, -2.3, .8); dacum(W, x-.5, -3.2, .5, '#a8b4c4')
for x in (-19.0, 19.0): tus(x, -1.6, .9); dem(x*.97, -2.6, .5); dacum(W, x*1.02, -3.6, .7, '#a8b4c4')
W.mountains('low', amp=.55)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
