import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch32', zones=dict(a=-12.5, b=0, c=12.5), theme='savanna', seed=32, path='dirt',
          theme_over=dict(ground=['#e6c2a0', '#f4dcbc', '#d2a888'], far=['#9a96c0', '#bcb0cc'], hill=.35, density=.55, grass=['#ffeec0', '#f0d08c', '#c8a468', '#a88460'], flowers=dict(), leaf=['#2c6a70', '#4a9484', '#8cc49c', '#c8e4b0'], mount=['#5a78c0', '#7c98d4', '#a8bce8'], edge='#f8e0b8', bark=['#6e5868', '#8c6c68', '#b8948c'])); W_init(W)
CR, BL, TE, RE, YE, NA = '#fff4dc', '#3c80a6', '#458a88', '#e8503c', '#ffc84a', '#2c4a88'
DEN = []; _m = W.mesh
def mesh(V_, F_, col, prof='prop', *a, **k):   # quanh mỗi chụp đèn đỏ, cát ửng cam ấm
    if prof == 'terrain' and callable(col):
        c0 = col
        def col(P, n):
            c = c0(P, n)
            for x, z, r in DEN: c = mix(c, '#ffb48c', np.exp(-(((P[:, 0]-x)/r)**2+((P[:, 2]-z)/(r*.8))**2))*.75)
            return c
    return _m(V_, F_, col, prof, *a, **k)
W.mesh = mesh
def coc(p, y1, r=.035, col='#8c6458'): W.add([cap(p, (p[0], y1, p[2]), r*1.1, r)], col, 'wood', res=.35)
def dendo(x, z, h=1.35, s=1.0, blk=True):   # cột đèn chụp đỏ, bóng úp xuống đất
    y = W.h(W.x0+x, z); W.add([cap((x, y, z), (x, y+h+.18, z), .026, .020), cap((x, y+h+.18, z), (x+.20*s, y+h+.18, z), .018), cyl((x, y, z), (x, y+.05, z), .10, .07)], '#4a6a94', 'trim', res=.36); X = x+.20*s
    W.add([lathe([(.03, .17), (.055, .15), (.155, .0), (.140, .0), (.04, .13), (.02, .13)], (X, y+h-.02, z), n=18)], RE, 'trim', res=.6, two=True); W.add([ell((X, y+h-.005, z), .118, .040, .118)], '#ffb070', 'glow', res=.5); DEN.append((W.x0+X, z+.25, 1.25)); blk and W.block(x, z, .10); W.clear(x-.15, x+.15, z-.15, z+.15)
def dai(x, z, r, y=.02): pass
def linhduong(x, z, s=.7, f=1, col='#7484b8'):
    y = W.h(W.x0+x, z); X = lambda q: x+q*f*s; Y = lambda q: y+q*s; W.add([ell((X(0), Y(.62), z), .34*s, .17*s, .13*s), cap((X(.28), Y(.68), z), (X(.42), Y(.95), z), .07*s, .05*s), ell((X(.50), Y(1.0), z), .12*s, .06*s, .05*s)]+[cap((X(a), Y(.55), z+b*.05*s), (X(a*1.05), Y(0), z+b*.06*s), .035*s, .022*s) for a in (-.24, .24) for b in (-1, 1)], lambda P, n: mix(col, '#c8d4f4', ss(n[:, 1], .1, .9)), 'distant', res=.28, bake=False); W.add([cap((X(.44), Y(1.04), z+b*.03*s), (X(.32), Y(1.34), z+b*.07*s), .016*s, .008*s) for b in (-1, 1)], '#5a688c', 'distant', res=.2, bake=False)
def co(x0, x1, z, n, s=.5): [coto(W, x0+(x1-x0)*(k+.5)/n+W.rs.uniform(-.1, .1), z+W.rs.uniform(-.12, .12), s*W.rs.uniform(.8, 1.2)) for k in range(n)]
def bui(x, z, s=.5): y = W.h(W.x0+x, z); leafy(W, [(x-.5*s, y+.3*s, z), (x+.5*s, y+.32*s, z), (x, y+.62*s, z-.1*s), (x+.1*s, y+.28*s, z+.3*s)], .5*s, ('#2c6a74', '#8cc4a0'), res=.36); W.clear(x-.8*s, x+.8*s, z-.4*s, z+.5*s); W.block(x, z, .75*s, .4*s)
DA = '#b8b8d8'
# ── a · trại ngắm sao: nhà tròn mái cỏ, kính thiên văn lớn, bản đồ sao
W.zone('a')
HX, HZ, HR = 1.45, -3.05, 1.18
W.add([lathe([(HR+.10, 0), (HR+.10, .16), (HR, .18), (HR-.02, 1.50), (0, 1.52)], (HX, 0, HZ), n=40)], lambda P, n: mix(mix('#f6e6d2', '#e0c4b4', ss(nz3(P, 2.2, 3), -.3, .7)*.5), '#a88474', ss(-P[:, 1], -.19, -.15)), 'architecture', res=1.0)
for k in range(34):   # dải hoa văn tam giác quanh tường
    a = PI2*k/34; r0 = HR+.004; c = (BL, '#e8804c')[k % 2]; p = lambda q, y: (HX+math.cos(q)*r0, y, HZ+math.sin(q)*r0); d = PI2/68*.86; up = k % 2; W.mesh([p(a-d, 1.18 if up else 1.36), p(a+d, 1.18 if up else 1.36), p(a, 1.36 if up else 1.18)], [(0, 1, 2)], c, 'trim', flip_to=(math.cos(a), 0, math.sin(a))) if math.sin(a) > -.15 else None
W.add([lathe(curve([(1.62, 1.38), (1.56, 1.52), (1.02, 2.02), (.46, 2.42), (.10, 2.66), (0, 2.68)], 3), (HX, 0, HZ), n=44)], lambda P, n: mix(mix('#b88c58', '#e8c48a', ss(np.sin(np.arctan2(P[:, 2]-HZ, P[:, 0]-HX)*44)+.7*np.sin(P[:, 1]*24), -.7, 1.2)), '#8c6450', ss(-P[:, 1], -1.46, -1.38)), 'roofo', res=1.0); W.add([cyl((HX, 2.58, HZ), (HX, 2.76, HZ), .16, .08, n=14), ball((HX, 2.82, HZ), .075)], BL, 'trim', res=.5)
W.block(HX, HZ, HR+.12, HR+.12); W.clear(HX-1.4, HX+1.4, HZ-1.3, HZ+1.4)
W.door(HX, HZ+HR-.035, .66, 1.12, BL); [W.window(HX+s*.72, .86, HZ+math.sqrt(HR**2-.72**2)+.02, .40, .42, glow=True, frame=CR, yaw=s*37) for s in (-1, 1)]; W.box((HX, .05, HZ+HR+.22), (.95, .10, .42), '#c0a4a0', 'stone')
W.sign('Trại Ngắm Sao', (HX, 1.56, HZ+HR+.52), 1.62, .34, bg=NA, edge='#1c3468')
# kính thiên văn lớn trên bệ gỗ tròn
KX, KZ = -.85, -2.0; W.add([cyl((KX, 0, KZ), (KX, .12, KZ), .74, .72, n=30)], '#d0a888', 'wood', res=.8); W.add([ring((KX, .12, KZ), .70, .025, n=30)], BL, 'trim', res=.6); W.block(KX, KZ, .74); W.clear(KX-.8, KX+.8, KZ-.8, KZ+.8)
W.add([cap((KX+math.cos(a)*.42, .13, KZ+math.sin(a)*.40), (KX, .98, KZ), .034, .028) for a in (.6, 2.6, 4.7)]+[ring((KX, .52, KZ), .22, .014)], '#8c6458', 'wood', res=.42); W.add([ball((KX, 1.02, KZ), .095)], YE, 'trim', res=.6)
o, d = np.array([KX, 1.10, KZ]), np.array([.62, .74, .10]); d /= np.linalg.norm(d); q = lambda t: tuple(o+d*t)
W.add([cyl(q(-.50), q(.62), .135, .150, n=26)], '#f4f4fa', 'trim', res=.8); [W.add([cyl(q(t), q(t+.055), .162, .162, n=26)], c, 'trim', res=.8) for t, c in ((-.50, BL), (-.06, YE), (.20, YE))]; W.add([cyl(q(.60), q(.80), .178, .182, n=26)], BL, 'trim', res=.8); W.add([cyl(q(.801), q(.806), .150, n=26)], '#8cd0f0', 'trim', res=.8); W.add([cyl(q(-.66), q(-.50), .052, .062, n=16), cap(q(-.66), (KX-.47, .60, KZ+.16), .045, .040)], '#3a4a70', 'trim', res=.5); w_ = np.array([-.13, .16, .06]); W.add([cyl(tuple(o+d*.0+w_), tuple(o+d*.42+w_), .034, .040, n=12)], RE, 'trim', res=.5)
W.box((KX-.62, .17, KZ+.62), (.34, .34, .26), '#c89a78', 'wood'); W.mark('kinhtv', KX, 1.1, KZ)
# bản đồ sao: tấm bảng xanh thẫm, Dải Ngân Hà vắt chéo, các chấm sao
MX, MY, MZ = 5.05, 1.08, -1.95; W.box((MX, MY, MZ), (1.62, 1.12, .06), '#c89a78', 'wood'); r = W.rs; n = 26
Vb = [(MX-.74+1.48*i/n, MY-.49+.98*j/14, MZ+.036) for j in range(15) for i in range(n+1)]; W.mesh(Vb, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(14) for i in range(n)], lambda P, m: (lambda X, Y: mix(mix('#24427e', '#3c64a8', ss(Y, .4, -.4)), '#dce4ff', np.exp(-((Y-.42*X-.03*np.sin(X*9))/.13)**2)*(.62+.38*nz3(P, 7, 2))))(P[:, 0]-W.x0-MX, P[:, 1]-MY), 'trim', flip_to=(0, 0, 1), smooth_=True)
[W.add([ell((MX+a, MY+b, MZ+.045), s, s, .008)], c, 'trim', res=.4) for a, b, s, c in [(r.uniform(-.68, .68), r.uniform(-.44, .44), r.uniform(.009, .020), ('#ffffff', '#ffe6a0', '#cfe0ff')[k % 3]) for k in range(26)]]
for ps in (((-.52, .30), (-.36, .36), (-.22, .24), (-.30, .10)), ((.20, -.30), (.38, -.22), (.52, -.34))): W.add([rod((MX+a[0], MY+a[1], MZ+.045), (MX+b[0], MY+b[1], MZ+.045), .006, m=4) for a, b in zip(ps[:-1], ps[1:])]+[ell((MX+a, MY+b, MZ+.05), .024, .024, .010) for a, b in ps], '#ffd45a', 'trim', res=.4)
[coc((MX+s*.70, 0, MZ), 1.66, .04) for s in (-1, 1)]; W.block(MX, MZ, .80, .12); W.sign('Bản đồ sao', (MX, 1.80, MZ+.02), .92, .24, bg=TE, edge='#2f6664')
xetin(W, -3.25, -1.15); leu(W, -5.75, -2.5, '#4a8cc0', 1.05, 24); W.mark('gia', 3.55, .012, -.62); W.clear(2.8, 4.3, -1.2, -.1)
dendo(3.05, -2.0, 1.30); dendo(-1.75, -2.55, 1.30, -1); dendo(6.35, -1.2, 1.25, -1)
''; W.crate(3.05, -2.75, .42, col='#c8a088'); W.barrel(3.6, -2.75, .22, .54, BL); W.crate(-2.1, -3.2, .44, col='#c8a088')
acacia(W, -4.4, -4.9, 1.05); acacia(W, 4.6, -5.2, 1.0); gomoi(W, 6.6, -3.2, .8, '#b87c78'); dacum(W, -6.7, -1.2, .42, DA); bui(-.3, -4.6, .5); bui(3.3, -4.2, .6); co(-6.2, -4.4, -3.7, 6, .5); co(5.4, 6.8, -2.4, 4, .45); co(-2.0, -.9, -3.6, 3, .45)
# ── b · sân cát tròn thử đường đi
W.zone('b'); SX, SZ, RX, RZ = .10, -2.05, 1.72, 1.26
def dia(x, z, rx, rz, y, c0, c1, k=1.0):
    m = 48; V_ = [(x, y, z)]+[(x+rx*q*math.cos(a), y if q < 1 else y-.03, z+rz*q*math.sin(a)) for q in (.33, .66, .97, 1.0) for a in np.linspace(0, PI2, m+1)[:-1]]; F_ = [(0, 1+i, 1+(i+1) % m) for i in range(m)]+[(1+m*j+i, 1+m*j+(i+1) % m, 1+m*(j+1)+(i+1) % m, 1+m*(j+1)+i) for j in range(3) for i in range(m)]; W.mesh(V_, F_, lambda P, n: mix(c0, c1, ss(nz3(P, 2.6, 3), -.6, .7)), 'stone', flip_to=(0, 1, 0), smooth_=True)
dia(SX, SZ, RX, RZ, .022, '#ffe8c8', '#fff6e2'); W.clear(SX-RX-.2, SX+RX+.2, SZ-RZ-.2, SZ+RZ+.2); W.block(SX, SZ, RX+.06, RZ+.04); W.mark('san', SX, .024, SZ)
for k in range(44):   # vòng ván thấp che cỏ cây: sau cao, trước thấp để nhìn vào
    a = PI2*(k+.5)/44; h = .10+.20*max(0, -math.sin(a)); W.add([box((SX+math.cos(a)*(RX+.05), h/2, SZ+math.sin(a)*(RZ+.05)), .118, h/2, .022, .008, (0, -math.degrees(math.atan2(math.cos(a)*RZ, -math.sin(a)*RX)) if 0 else math.degrees(math.atan2(RX*math.sin(a)*-1, RZ*math.cos(a)))*0+math.degrees(math.atan2(-math.cos(a)*RZ, -math.sin(a)*RX)), 0))], ('#4a80b4', '#5a92c4')[k % 2], 'trim', res=.4)
choi(W, -4.35, -2.75, 1.7, 1.35, 1.35, '#c0988c', '#c8a878', .40); W.sign('Chòi Canh Đêm', (-4.35, 1.62, -1.74), 1.18, .27, bg=NA, edge='#1c3468'); W.add([cap((-4.6, .98, -2.5), (-4.2, 1.10, -2.4), .06, .075)], BL, 'trim', res=.5); [W.add([cap((-4.42, .95, -2.46), (-4.42+a, .46, -2.46+b), .015)], '#7a5a58', 'wood', res=.3) for a, b in ((-.16, .1), (.16, .1), (0, -.16))]; W.hanglamp(-3.95, 1.55, -2.5, RE)
PX = [-2.35, -1.15, .05, 1.25, 2.45, 3.4]; [coc((x, 0, -.56), .36, .036, '#c0a49c') for x in PX]
for a, b in zip(PX[:-1], PX[1:]): W.add([tube([(a+(b-a)*t, 0.33-.10*math.sin(math.pi*t), -.56) for t in np.linspace(0, 1, 9)], .014)], '#ffe2a8', res=.3)
W.block(.52, -.56, 2.95, .06); W.sign('Nói khẽ nhé!', (4.35, .74, -.85), 1.12, .30, bg=RE, edge='#a83c34', post=True)
dendo(-2.55, -1.55, .95); dendo(2.62, -.98, .95, -1); dendo(5.35, -1.7, 1.25, -1)
W.mark('dong', 2.72, .0, -2.55); W.clear(2.2, 3.4, -3.1, -2.0); W.block(2.72, -2.55, .32, .25)
acacia(W, 4.7, -4.0, 1.1); acacia(W, -1.9, -5.6, 1.0); gomoi(W, 4.2, -2.75, .85, '#b87c78'); gomoi(W, -6.4, -3.4, .9, '#b87c78'); dacum(W, 6.2, -2.6, .55, DA); dacum(W, -2.3, -3.9, .5, DA); khuc(W, 5.4, -.75, 1.0, .12, 8, '#a08488', False); bui(1.4, -4.6, .6); bui(-5.9, -1.9, .45); bui(6.3, -4.4, .7)
co(-1.2, 3.6, -3.95, 9, .46); co(-6.4, -5.4, -1.2, 3, .42); co(5.6, 6.6, -1.5, 3, .42)
# ── c · sân đá la bàn sao, lưng quay ra trời đêm
W.zone('c'); ZS, RS = -1.95, 1.62
W.add([cyl((0, 0, ZS), (0, .10, ZS), RS+.24, RS+.18, n=48)], '#a8a4c8', 'stone', res=1.0); W.add([cyl((0, .10, ZS), (0, .17, ZS), RS, RS-.03, n=48)], '#ece0dc', 'stone', res=1.0)
for k in range(8):
    a = PI2*k/8; L = (1.42, .92)[k % 2]; w = (.20, .15)[k % 2]; e = lambda q, s: (math.cos(a)*q-math.sin(a)*s, .174+.001*(k % 2 == 0), ZS+math.sin(a)*q+math.cos(a)*s)
    for s in (1, -1): W.mesh([e(.02, 0), e(L*.30, s*w), e(L, 0)], [(0, 1, 2)], (('#3c70b4', '#8cb4e4') if k % 2 == 0 else ('#e8a04c', '#ffd890'))[s > 0], 'trim', flip_to=(0, 1, 0))
W.add([ring((0, .17, ZS), RS-.09, .020, n=48)], YE, 'trim', res=.7); W.block(0, ZS, RS+.22, RS+.20); W.clear(-2, 2, -3.9, 0); W.mark('be', 0, .172, ZS); W.mark('nhom', -2.95, .0, -.62)
for t in np.linspace(math.radians(202), math.radians(338), 9):   # hàng ghế đá thấp vòng cung phía sau
    x, z = 3.0*math.cos(t), ZS+2.15*math.sin(t); W.add([box((x, .15, z), .40, .15, .19, .05, (0, -math.degrees(t)-90, 0))], lambda P, n: mix('#7c84b4', '#dcd8ec', ss(n[:, 1]+nz3(P, 4)*.3, -.2, .8)), 'stone', res=.45); W.block(x, z, .36, .22)
def tang(x, z, s=1.0, y=0.0, rx=1.0, ry=.8, rz=.8, yaw=0, blk=True):
    W.clay([([ell((0, .55*ry*s, 0), rx*s, ry*s, rz*s, (0, yaw, 0)), ell((.35*rx*s, .30*ry*s, .1*s), .72*rx*s, .55*ry*s, .75*rz*s)], lambda P, n: mix(mix('#c8a8a8', '#5a68a0', .6), mix('#e0c4bc', '#fff4f0', .3), ss(n[:, 1]*.8+n[:, 2]*.2+nz3(P, 2.4)*.45, -.55, .75)))], (x, y, z), 0, voxel=.085*s, tris=360, clay_amp=.03*s, prof='stone'); blk and (W.clear(x-rx*s, x+rx*s, z-rz*s, z+rz*s), W.block(x, z, rx*s, rz*s*.9))
tang(-4.15, -3.2, .85, rx=1.2); tang(-5.2, -2.7, .60); tang(-4.35, -3.25, .50, y=.98, blk=False); tang(-4.25, -3.2, .30, y=1.55, blk=False)
tang(4.55, -3.1, .80, rx=1.25); tang(5.55, -2.5, .55); tang(4.75, -3.1, .55, y=.92, rx=1.1, blk=False)
baobab(W, -6.1, -4.9, .95); baobab(W, 6.5, -5.0, 1.0); dendo(-2.55, -2.55, 1.15); dendo(2.55, -2.55, 1.15, -1); dendo(5.35, -1.35, 1.2, -1); dendo(-4.35, -1.45, 1.2)
W.sign('Soi dưới trời sao', (4.05, .86, -1.0), 1.36, .32, bg=TE, edge='#2f6664', post=True); W.crate(-5.2, -1.35, .42, col=BL); W.crate(6.2, -1.6, .44, col='#c8a088'); bui(3.5, -3.9, .55); bui(-3.1, -4.5, .5); co(-6.8, -5.6, -1.4, 3, .45); co(6.0, 6.9, -1.0, 2, .4); co(-2.6, 2.8, -4.9, 7, .42)
# ── chung
W.zone('all', 0)
for x, z, f in ((-15.6, -9.6, 1), (-14.4, -10.4, -1), (-2.6, -9.6, 1), (3.4, -9.4, -1), (4.5, -10.3, 1), (15.8, -9.7, -1)): linhduong(x, z, .8, f)
for x, z, s in ((-20.5, -6.2, 1.2), (-7.4, -8.8, .95), (7.3, -9.4, 1.0), (20.5, -5.6, 1.2)): acacia(W, x, z, s)
for x in (-6.3, 6.3): co(x-.7, x+.7, -1.4, 3, .45); dacum(W, x+.2, -2.7, .45, DA)
W.mountains('low', amp=.85)
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
