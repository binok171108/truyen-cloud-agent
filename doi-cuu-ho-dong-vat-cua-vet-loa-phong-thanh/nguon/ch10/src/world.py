import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch10', zones=dict(a=-12.5, b=0, c=12.5), theme='savanna', seed=10, path='dirt'); W_init(W)
CR, BL, TE, RE, YE, DA = '#fff4dc', '#3c80a6', '#458a88', '#e8604c', '#ffc84a', '#aab4c8'
W.zone('all', 0); W.water(-21.5, 60, -7.4, -5.3, y=-.10, shore=1.0)   # hồ nước dài: nền xanh cho bộ lông vàng
XANH = ('#4c8a5c', '#a8c860')
def bui(x, z, s=.5): y = W.h(W.x0+x, z); leafy(W, [(x-.5*s, y+.3*s, z), (x+.5*s, y+.32*s, z), (x, y+.62*s, z-.1*s), (x+.1*s, y+.28*s, z+.3*s)], .5*s, XANH, res=.36); W.clear(x-.8*s, x+.8*s, z-.4*s, z+.5*s); W.block(x, z, .75*s, .4*s)
def tang_da(x, z, s=1.0, y=0.0, col=DA, rx=1.0, ry=.8, rz=.8, yaw=0, blk=True):   # tảng đá tròn của gò đá, nắng chiếu mặt trên
    W.clay([([ell((0, .55*ry*s, 0), rx*s, ry*s, rz*s, (0, yaw, 0)), ell((.35*rx*s, .30*ry*s, .1*s), .72*rx*s, .55*ry*s, .75*rz*s)], lambda P, n: mix(mix(col, '#5f74a0', .55), mix(col, '#fff4e4', .45), ss(n[:, 1]*.8+n[:, 2]*.2+nz3(P, 2.4)*.45, -.55, .75)))], (x, y, z), 0, voxel=.085*s, tris=360, clay_amp=.03*s, prof='stone'); blk and (W.clear(x-rx*s, x+rx*s, z-rz*s, z+rz*s), W.block(x, z, rx*s, rz*s*.9))
def linhduong(x, z, s=.7, f=1, col='#d8985c'):   # linh dương đứng gặm cỏ rất xa
    y = W.h(W.x0+x, z); X = lambda q: x+q*f*s; Y = lambda q: y+q*s; W.add([ell((X(0), Y(.62), z), .34*s, .17*s, .13*s), cap((X(.28), Y(.68), z), (X(.42), Y(.95), z), .07*s, .05*s), ell((X(.50), Y(1.0), z), .12*s, .06*s, .05*s)]+[cap((X(a), Y(.55), z+b*.05*s), (X(a*1.05), Y(0), z+b*.06*s), .035*s, .022*s) for a in (-.24, .24) for b in (-1, 1)], lambda P, n: mix('#fff0d8', col, ss(n[:, 1], -.5, .0)), 'distant', res=.28, bake=False); W.add([cap((X(.44), Y(1.04), z+b*.03*s), (X(.32), Y(1.34), z+b*.07*s), .016*s, .008*s) for b in (-1, 1)], '#4a3a40', 'distant', res=.2, bake=False)
def nguavan(x, z, s=.8, f=1):
    y = W.h(W.x0+x, z); X = lambda q: x+q*f*s; Y = lambda q: y+q*s; st = lambda P, n: mix('#fffaf0', '#4a4454', ss(np.sin((P[:, 0]-x)*26/s+(P[:, 1]-y)*6/s), -.1, .3)); W.add([ell((X(0), Y(.66), z), .42*s, .22*s, .17*s), cap((X(.32), Y(.74), z), (X(.52), Y(1.02), z), .12*s, .09*s), ell((X(.64), Y(1.02), z), .17*s, .085*s, .075*s)]+[cap((X(a), Y(.55), z+b*.07*s), (X(a*1.05), Y(0), z+b*.08*s), .05*s, .035*s) for a in (-.28, .28) for b in (-1, 1)], st, 'distant', res=.34, bake=False)
def co(x0, x1, z, n, s=.6): [coto(W, x0+(x1-x0)*(k+.5)/n+W.rs.uniform(-.1, .1), z+W.rs.uniform(-.12, .12), s*W.rs.uniform(.8, 1.2)) for k in range(n)]
def coc(p, y1, r=.035, col='#9a6c48'): W.add([cap(p, (p[0], y1, p[2]), r*1.1, r)], col, 'wood', res=.35)
# ── a · lều bạt trạm theo dấu
W.zone('a')
XT = 1.15; W.box((XT, .05, -2.65), (3.7, .10, 2.3), '#ffffff', 'wood', 'deck'); W.deck(XT-1.85, XT+1.85, -3.8, -1.5, .10)
for sx in (-1, 1): [coc((XT+sx*1.72, .10, z), h, .045, TE) for z, h in ((-1.62, 1.86), (-3.68, 1.86))]
for sx in (-.0,): [coc((XT, .10, z), 2.62, .05, TE) for z in (-3.68,)]
V_, F_ = [], []; nx, nz = 24, 8     # mái bạt võng mềm, hai mái dốc, viền cam
for j in range(nz+1):
    for i in range(nx+1): u = -1+2*i/nx; v = j/nz; V_.append((XT+u*2.05, 2.68-.82*abs(u)**1.12-.10*math.sin(math.pi*min(1, abs(u)))-.05*math.sin(math.pi*v), -3.95+2.65*v))
F_ = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]
soc = lambda P, n: mix('#fff2d4', '#f0a04c', ss(np.sin((P[:, 0]-XT)*7.66+1.57), .0, .12))
W.mesh(V_, F_, soc, 'trim', flip_to=(0, 1, 0), smooth_=True, bake=False); W.mesh([(a, b-.03, c) for a, b, c in V_], F_, '#e8c890', 'trim', flip_to=(0, -1, 0), smooth_=True, bake=False)
E_ = V_[-(nx+1):]; W.mesh([p for q in E_ for p in ((q[0], q[1]+.01, q[2]), (q[0], q[1]-.27, q[2]+.01))], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(nx)], lambda P, n: mix('#fff2d4', '#e8604c', ss(np.sin((P[:, 0]-XT)*7.66+1.57), -.02, .02)), 'trim', flip_to=(0, 0, 1), bake=False)
W.mesh([(XT-1.72, .10, -3.70), (XT+1.72, .10, -3.70), (XT+1.72, 1.86, -3.70), (XT, 2.62, -3.70), (XT-1.72, 1.86, -3.70)], [(0, 1, 2, 3, 4)], '#d4e8e4', 'architecture', 'fabric', flip_to=(0, 0, 1)); W.mesh([(XT-1.72, .10, -3.74), (XT+1.72, .10, -3.74), (XT+1.72, 1.86, -3.74), (XT, 2.62, -3.74), (XT-1.72, 1.86, -3.74)], [(0, 1, 2, 3, 4)], '#c8dcd8', 'architecture', flip_to=(0, 0, -1))
ZB = -3.69; W.sign('Trạm Theo Dấu', (XT, 1.98, -1.24), 1.75, .36, bg=BL, edge='#2c6080')
W.box((XT-.62, 1.30, ZB+.02), (1.25, .84, .04), '#a87048'); W.box((XT-.62, 1.30, ZB+.045), (1.15, .74, .02), '#fbeac0', 'trim')   # bản đồ đồng cỏ
W.add([ell((XT-.62+a, 1.30+b, ZB+.06), c, d, .006) for a, b, c, d in ((-.25, .12, .22, .13), (.28, -.16, .24, .10))], '#a8cc7c', res=.4); W.add([tube([(XT-1.10, 1.08, ZB+.066), (XT-.85, 1.18, ZB+.066), (XT-.60, 1.30, ZB+.066), (XT-.30, 1.38, ZB+.066), (XT-.15, 1.58, ZB+.066)], .018)], '#5aa8d0', res=.3); W.add([ell((XT-.95+k*.13, 1.50-.07*(k % 2)-.02*k, ZB+.068), .026, .020, .006) for k in range(6)], RE, res=.3)
W.picture(XT+.55, 1.46, ZB, .44, .36, 'hill'); W.wallshelf(XT+1.05, 1.02, ZB, .9, 'jars'); W.hanglamp(XT+.1, 2.30, -2.7, YE)
W.table(XT-.50, -2.85, 1.5, .6, .56, id='ban', col='#e0b078', leg=BL, y=.10); openbook(W, XT-.72, .67, -2.80, .95); vz(W, XT-1.08, .66, -2.92, '#5aa8c0', '#f0705c'); W.box((XT-.12, .75, -2.88), (.30, .20, .14), RE, 'trim'); W.add([cyl((XT-.18, .75, -2.81), (XT-.18, .75, -2.79), .06, n=12)], CR, res=.4); W.add([rod((XT-.02, .85, -2.88), (XT+.10, 1.18, -2.92), .008, m=4)], '#7a6a5a', res=.3)
W.chair(XT+.55, -2.75, -28, col=TE); W.crate(XT+1.28, -3.2, .46, y=.10); W.crate(XT+1.25, -3.2, .34, y=.52, col='#c89a62'); W.barrel(XT-1.42, -3.3, .22, .56, BL, y=.10); W.sack(XT+1.38, -2.35, .30, y=.10)
for s, c in ((-1, '#f27a6a'), (1, '#ffd85a')): W.lantern(XT+s*1.62, 1.50, -1.48, .10, c)
xetin(W, 4.55, -1.15, flip=-1); leu(W, -5.1, -2.5, '#4a94b0', 1.0, 24)
W.mark('gia', -3.35, .012, -.62); W.clear(-4.1, -2.6, -1.2, -.1)
# bếp trà nhỏ trước lều
W.add([ell((-1.05+math.cos(a)*.24, .04, -1.05+math.sin(a)*.20), .085, .06, .07) for a in np.linspace(0, PI2, 9)[:-1]], '#a8b0c0', 'stone', res=.36); W.add([cap((-1.17, .05, -1.05), (-.93, .07, -1.0), .03, .03), cap((-1.10, .05, -.94), (-1.0, .08, -1.14), .03, .03)], '#7a5040', 'wood', res=.3); W.add([lathe(curve([(0, .15), (.10, .15), (.13, .22), (.11, .30), (.05, .335), (0, .335)], 3), (-1.05, 0, -1.05)), cap((-.94, .20, -1.05), (-.84, .29, -1.05), .024, .016), ball((-1.05, .35, -1.05), .022)], '#5a9cb4', res=.42); W.block(-1.05, -1.05, .30); W.clear(-1.4, -.7, -1.35, -.75)
acacia(W, -3.4, -4.72, 1.15); acacia(W, 6.3, -3.4, 1.05); bui(3.0, -4.3, .7); bui(-1.6, -4.7, .45); tang_da(-6.6, -1.2, .42); dacum(W, 6.4, -.75, .42, DA); gomoi(W, -6.5, -3.6, .8)
co(-6.3, -1.4, -3.55, 10, .52); co(3.6, 6.4, -2.6, 6, .55); co(-4.7, -3.9, -.95, 2, .42); co(2.6, 3.2, -1.4, 1, .40)
W.sign('Xe đậu yên\ntắt loa nhé', (2.62, .78, -.78), .92, .50, bg=CR, fg='#c8483a', edge='#e0a45c', post=True)
W.bunting((XT-2.05, 1.86, -1.30), (-3.0, 1.75, -3.2), 7, .22)
# ── b · gò đá và bãi chạy
W.zone('b')
def dat(x, z, rx, rz, y=.022, c0='#d89a68', c1='#eabb88'):   # bãi đất đỏ hồng nện chặt
    m = 40; q = [(x, y, z)]+[(x+rx*k*math.cos(a)*(1+.05*math.sin(5*a)), y if k < 1 else -.01, z+rz*k*math.sin(a)*(1+.06*math.sin(4*a+1))) for k in (.5, .86, 1.0) for a in np.linspace(0, PI2, m+1)[:-1]]
    f = [(0, 1+i, 1+(i+1) % m) for i in range(m)]+[(1+m*j+i, 1+m*j+(i+1) % m, 1+m*(j+1)+(i+1) % m, 1+m*(j+1)+i) for j in range(2) for i in range(m)]; W.mesh(q, f, lambda P, n: mix(c0, c1, ss(nz3(P, 2.2, 3), -.6, .7)), 'trim', flip_to=(0, 1, 0), smooth_=True); W.clear(x-rx, x+rx, z-rz*.86, z+rz*.86)
dat(.95, -2.95, 3.35, 1.30); dat(.30, -1.32, 1.95, .52, .018, '#e0a878', '#f0c698')
tang_da(-4.6, -3.6, 1.15, ry=1.15, rx=1.25); tang_da(-3.35, -4.35, .95, ry=1.0); tang_da(-5.7, -2.5, .72); tang_da(-4.05, -4.2, .60, y=1.45, blk=False); tang_da(-4.75, -3.5, .50, y=1.95, blk=False); bui(-5.5, -4.6, .9)
W.clay([([box((0, .20, 0), 1.12, .20, .52, .16), ell((.75, .10, .15), .55, .18, .50), ell((-.8, .12, .1), .5, .22, .48)], lambda P, n: mix(mix(DA, '#5f74a0', .5), mix(DA, '#fff4e4', .55), ss(n[:, 1]+nz3(P, 3)*.35, -.4, .7)))], (-3.05, 0, -2.15), 0, voxel=.055, tris=620, clay_amp=.02, prof='stone'); W.clear(-4.4, -1.7, -2.8, -1.5); W.block(-3.05, -2.15, 1.3, .55); W.mark('bede', -3.05, .405, -2.15)   # phiến đá phẳng để nằm nghỉ
acacia(W, -2.0, -4.9, 1.2); acacia(W, 5.9, -4.2, 1.15); gomoi(W, 5.0, -3.3, .85); bui(4.4, -4.7, .7); bui(1.6, -4.85, .5); bui(-.3, -4.9, .45)
for x, z in ((-.35, -2.95), (2.25, -2.95)): [coto(W, x+a, z+b, .55, '#b88a3c', '#ffe08c', 12) for a, b in ((-.10, 0), (.10, .04), (0, -.08))]; W.block(x, z, .28)
PX = [-2.2, -1.55, 2.12, 3.15, 4.15]; [coc((x, 0, -.66), .70, .045, '#b89478') for x in PX]   # dây chăn: chừa khoảng trống nhìn dấu chân
for a, b in zip(PX[:-1], PX[1:]): W.add([tube([(a+(b-a)*t, .62-(.30 if b-a > 2 else .12)*math.sin(math.pi*t), -.66) for t in np.linspace(0, 1, 11)], .016)], '#e8d4a4', res=.3)
W.block(.98, -.66, 3.2, .06); W.clear(-2.3, 4.3, -.72, -.60); W.sign('Đứng sau dây', (4.75, .74, -.78), 1.15, .32, bg=RE, edge='#a83c34', post=True)
W.box((5.35, .36, -1.75), (1.25, .08, .95), '#e0b078', 'wood', 'deck'); [coc((5.35+a*.55, 0, -1.75+b*.40), .36 if b > 0 else 1.0, .04) for a in (-1, 1) for b in (-1, 1)]; W.box((5.35, .95, -2.15), (1.2, .06, .06), BL, 'trim'); W.block(5.35, -1.75, .68, .52); W.add([cap((5.15, .95, -1.70), (5.48, 1.06, -1.78), .075, .055)], BL, res=.5); [W.add([cap((5.32, .92, -1.74), (5.32+a, .40, -1.74+b), .018, .018)], '#7a5a48', 'wood', res=.3) for a, b in ((-.2, .1), (.2, .1), (0, -.2))]; W.crate(4.62, -1.65, .34)
[coto(W, x, -4.42+.08*(k % 2), .52, '#4c9468', '#b4dc7c', 16) for k, x in enumerate(np.linspace(-2.2, 4.4, 11))]; co(-6.2, -4.6, -1.25, 4, .55); co(3.6, 4.6, -1.25, 3, .45); co(-6.4, -5.2, -.55, 3, .4)
W.sign('Gò Đá Tròn', (-4.35, .80, -.80), 1.0, .32, bg=TE, edge='#2f6664', post=True)
# ── c · mâm xoay dưới hai cây keo
W.zone('c'); ZM = -2.05; RM = 1.80
W.add([cyl((0, 0, ZM), (0, .15, ZM), RM+.22, RM+.12, n=48)], '#c88a5c', 'stone', res=1.0, bake=True); W.add([ring((0, .15, ZM), RM+.08, .055, n=48)], '#fff0cc', 'trim', res=.7); [W.ball((math.cos(a)*(RM+.17), .13, ZM+math.sin(a)*(RM+.17)), .055, (RE, YE, BL)[k % 3], res=.35) for k, a in enumerate(np.linspace(0, PI2, 25)[:-1])]
W.block(0, ZM, RM+.15, RM+.12); W.clear(-2.1, 2.1, -4.1, 0); W.mark('mam', 0, .152, ZM); W.mark('nhom', -2.95, .0, -.75)
# phông vải trời căng giữa hai cột tre: dải xanh nhạt, viền răng cưa cam
Vp = [(u*2.75, .25+v*(2.55+.35*math.cos(u*1.35))+.0, -4.40-.22*math.cos(u*1.5)) for v in np.linspace(0, 1, 7) for u in np.linspace(-1, 1, 17)]
W.mesh(Vp, [(j*17+i, j*17+i+1, j*17+i+18, j*17+i+17) for j in range(6) for i in range(16)], lambda P, n: mix('#f4f6e4', '#a4d4e8', ss(P[:, 1], .4, 2.6)), 'trim', flip_to=(0, 0, 1), smooth_=True, bake=False)
top = Vp[-17:]; W.mesh([p for i in range(16) for p in ((top[i][0], top[i][1]+.02, top[i][2]+.02), (top[i+1][0], top[i+1][1]+.02, top[i+1][2]+.02), ((top[i][0]+top[i+1][0])/2, top[i][1]-.26, top[i][2]+.02))], [(3*i, 3*i+1, 3*i+2) for i in range(16)], lambda P, n: mix('#f0703c', '#ffb44c', ss(np.sin(P[:, 0]*4.6), -.1, .1)), 'trim', flip_to=(0, 0, 1), bake=False)
W.mesh([(a[0], .25+b, a[2]+.015) for a in Vp[:17] for b in (0, .16)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(16)], TE, 'trim', flip_to=(0, 0, 1), bake=False)
for s in (-1, 1): coc((s*2.82, 0, -4.40), 3.05, .06, '#c89a5a'); W.ball((s*2.82, 3.10, -4.40), .10, RE, res=.4); acacia(W, s*4.9, -4.6, 1.25); bui(s*3.9, -3.7, .65)
tang_da(4.0, -2.0, .55); tang_da(4.75, -2.6, .62, ry=1.0); dacum(W, -4.3, -1.9, .55, DA); gomoi(W, -5.6, -2.8, .8); tang_da(-4.9, -3.3, .5)
co(-6.0, -3.4, -1.3, 5, .5); co(3.0, 3.7, -1.35, 2, .45); co(5.3, 6.2, -1.35, 2, .5); co(2.7, 3.4, -3.2, 2, .55); co(-3.4, -2.7, -3.3, 2, .55)
W.sign('Soi từ mũi tới đuôi', (4.42, .92, -1.25), 1.36, .34, bg=TE, edge='#2f6664', post=True); flagpole(W, 5.5, -1.9, 2.1, (RE, YE)); flagpole(W, -5.9, -1.5, 1.9, (BL, YE))
# ── chung: thú đứng thật xa
W.zone('all', 0)
for x, z, f in ((-16.4, -9.4, 1), (-15.2, -10.4, -1), (-3.2, -9.6, 1), (2.9, -9.3, -1), (4.2, -10.2, 1), (17.6, -9.6, -1)): linhduong(x, z, .8, f)
for x, z, f in ((-13.9, -9.8, 1), (.4, -10.2, 1), (1.5, -9.7, -1), (8.7, -9.4, -1), (9.9, -10.3, 1)): nguavan(x, z, .85, f)
for x, z, s in ((-20.5, -6.0, 1.3), (-7.2, -8.8, 1.0), (6.9, -8.6, 1.05), (13.5, -9.6, 1.1), (20.5, -5.2, 1.3)): acacia(W, x, z, s)
for x in (-6.4, 6.4): co(x-.7, x+.7, -1.5, 3, .5); bui(x, -3.4, .6)
W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
