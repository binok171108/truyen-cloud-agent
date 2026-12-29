# Chương 10 · Tàu Mười Lên Mặt Trăng.  a: buồng lái tròn, cửa sổ sao, kén phi công, phòng rửa tay (x -12) · b: khoang hàng không trọng lực, đuôi tàu (x 0) · c: Mặt Trăng, cửa tàu, gốc đa chú Cuội (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
MOON = dict(ground=['#b9c3dc', '#ccd5ea', '#a5b1ce'], far=['#a9b4d4', '#c2cbe4'], hill=.30, density=0.0, flowers={}, edge='#d6dcec', leaf=['#3f8a72', '#5cae74', '#90cc72', '#c4e48c'], grass=['#cfe8a8', '#a0d090', '#78b890', '#5a9c88'], bark=['#8a6670', '#b08874', '#d4b090'], mount=['#94a4d0', '#b0bce0', '#d4dcf4'], beach=0)
HO = [(9.4,-6.2,2.0), (15.6,-7.4,2.6), (19.5,-4.6,1.8), (5.0,-9.0,2.4), (12.4,-11.5,3.0), (22.5,-9.0,2.6), (-19.5,-5,1.8), (18.0,3.6,1.5)]      # hố nông: x, z, r
def dat_(x, z, y):
    for cx, cz, r in HO:
        d = math.hypot(x-cx, (z-cz)*1.15)/r
        if d < 1.6: y += .20*r*math.exp(-((d-1)/.22)**2)*.8 - .17*r*max(0, 1-d*d)
    return y
W = World('/home/user/book/ch10', zones=dict(a=-12, b=0, c=12), theme='desert', seed=1010, path='board', theme_over=MOON, ground=dat_)
track(W); small(W, 1.7)
CR, KEM, TE, BL, CO, YE, PK, WD, MI, DAO = '#fffaf0', '#fdf0da', '#458a88', '#4a88a6', '#f0826c', '#ffc84a', '#f29eb6', '#e2b886', '#cfe6e4', '#f6cdb8'
ZW, HW = -2.40, 2.20
def quad(p0, p1, y0, y1, col, prof='architecture', tex='plaster', to=(0,0,1), **k): W.mesh([(p0[0],y0,p0[1]),(p1[0],y0,p1[1]),(p1[0],y1,p1[1]),(p0[0],y1,p0[1])], [(0,1,2,3)], col, prof, tex, flip_to=to, **k)
def tuonglo(cx, cy, r, x0, x1, y0, y1, z, col, n=32):      # mảng tường có lỗ tròn: cửa sổ thật, nhìn xuyên ra ngoài
    V_, F_ = [], []
    for i in range(n):
        a = 2*math.pi*i/n; c, s = math.cos(a), math.sin(a); t = min((x1-cx)/c if c > 1e-6 else 9e9, (x0-cx)/c if c < -1e-6 else 9e9, (y1-cy)/s if s > 1e-6 else 9e9, (y0-cy)/s if s < -1e-6 else 9e9); V_ += [(cx+r*c, cy+r*s, z), (cx+t*c, cy+t*s, z)]
    for i in range(n): j = (i+1) % n; F_.append((2*i, 2*j, 2*j+1, 2*i+1))
    for px, py in ((x0,y0),(x1,y0),(x1,y1),(x0,y1)):      # lấp bốn góc
        k = max(range(n), key=lambda i: 0 if 0 else -abs(math.atan2(math.sin(2*math.pi*(i+.5)/n-math.atan2(py-cy,px-cx)), math.cos(2*math.pi*(i+.5)/n-math.atan2(py-cy,px-cx))))); V_.append((px,py,z)); F_.append((2*k+1, 2*((k+1)%n)+1, len(V_)-1))
    W.mesh(V_, F_, col, 'architecture', 'plaster', flip_to=(0,0,1))
def cuaso(cx, cy, r, z, col=CO):      # khung cửa sổ tròn dày, đinh tán
    W.add([ring((cx,cy,z+.03), r+.05, .055, 'z', 24)], col, res=.36); W.add([ring((cx,cy,z-.05), r+.01, .045, 'z', 20)], CR, res=.28); dots(W, [(cx+(r+.05)*math.cos(a),cy+(r+.05)*math.sin(a),z+.085) for a in np.linspace(0,6.283,9)[:-1]], .018, YE)
def saoden(pts, r, z): dots(W, [(x,y,z+.01) for x, y in pts], r, '#fffbe8')
def den(x, y, z, c='#ffd890'):      # đèn tròn úp trần, tường
    W.add([cyl((x,y,z), (x,y,z+.05), .115, n=16)], TE, res=.5); W.add(ell((x,y,z+.06), .088,.088,.05), '#ffe6ac', res=.4); W.add(ell((x,y,z+.062), .090,.090,.052), c, 'glow', res=.4, bake=False)
def suon(x, y1=2.92, z1=-.55, col=TE, r=.045):      # gân vòm kính
    W.add(tube([(x,0,ZW+.03),(x,1.2,ZW+.03),(x,2.05,ZW+.05),(x,2.45,ZW+.32),(x,2.74,ZW+.85),(x,y1,z1)], r), col, 'trim', res=.55)
def damtran(x0, x1, z=-.55, y=2.92): W.add([cap((x0,y,z), (x1,y,z), .050)], CO, 'trim', res=.5); W.add([cap((x0,2.58,ZW+.52), (x1,2.58,ZW+.52), .028)], TE, 'trim', res=.45)
def tran(x0, x1, col=KEM):      # một khoang trần đặc, có đệm và đèn
    P = [(2.20,ZW),(2.45,ZW+.32),(2.74,ZW+.85),(2.90,-.62)]
    for (ya,za),(yb,zb) in zip(P[:-1], P[1:]): W.mesh([(x0,ya,za),(x1,ya,za),(x1,yb,zb),(x0,yb,zb)], [(0,1,2,3)], col, 'distant', flip_to=(0,-1,.4), bake=False)
def dem(x0, x1, y0, y1, col, n=5, rows=2):      # tường bọc đệm ô vuông, cúc ở giữa
    w, h = (x1-x0)/n, (y1-y0)/rows; W.add([box((x0+w*(i+.5),y0+h*(j+.5),ZW+.03), w/2-.012,h/2-.012,.035,.03) for i in range(n) for j in range(rows)], lambda P, nn: mix(col, '#fff6ea', ss(nn[:,1]*.6+nz3(P,2)*.2, .1, .9)*.5), 'architecture', res=.4); dots(W, [(x0+w*(i+.5),y0+h*(j+.5),ZW+.068) for i in range(n) for j in range(rows)], .013, YE)
def ken(x, z, c, c2='#fff2dc'):      # kén phi công: vỏ trứng dựng đứng, lòng đệm sáng, bệ tròn
    W.add([ell((x,.62,z-.05), .37,.62,.25)], c, res=.42); W.add([ell((x,.64,z+.10), .29,.52,.145)], c2, res=.36); W.add([cyl((x,0,z), (x,.09,z), .36,.30, n=16)], TE, res=.4); W.add([ell((x,1.02,z+.20), .17,.08,.06)], c, res=.4); W.add([cap((x+s*.30,.55,z+.12), (x+s*.30,.40,z+.24), .024) for s in (-1,1)], YE, res=.4); W.block(x, z-.02, .37, .26)
def phim(pts, r=.026, cols=('#f0826c','#ffc84a','#5fb0a8','#f29eb6','#8cc4e8')):
    for k, c in enumerate(cols): q = [p for i, p in enumerate(pts) if i % len(cols) == k]; q and W.add([ell(p, r, r*.7, r) for p in q], c, res=.3)
def hopque(x, y, z, w, h, d, c, day='#fff2dc'): W.add([box((x,y+h/2,z), w/2,h/2,d/2,.02)], c, res=.2); W.add([box((x,y+h/2,z+d/2), w*.10,h/2+.004,.008,.0)], day, res=.2)
def day(pts, r=.020, c=CO): W.add(tube(pts, r), c, res=.4)
def da(x, z, r, c='#c6cfe4'): y = W.h(W.x0+x, z); W.clay([([ell((0,r*.42,0), r,r*.72,r*.82), ell((r*.55,r*.24,r*.2), r*.55,r*.42,r*.5)], lambda P, n: mix('#8c9cc4', c, ss(n[:,1]*.7+n[:,0]*.2+nz3(P,3)*.35, -.5, .5)))], (x,y,z), voxel=r*.12, tris=260, prof='stone'); W.block(x, z, r*.95)
def ho(x, z, r):      # hố nhỏ: vành đất nhô, lòng sẫm hơn
    y = W.h(W.x0+x, z); W.add(lathe([(r*.70,.008),(r*.86,r*.13),(r*1.0,r*.15),(r*1.25,.0)], (x,y-.004,z), n=20, kz=.72), lambda P, n: mix('#a0acd0', '#e4e9f6', ss(n[:,1]+nz3(P,4)*.2, .1, .95)), 'stone', res=.5); W.add([ell((x,y+.002,z), r*.80,.010,r*.58)], '#97a4ca', 'stone', res=.4)

# ═════ sàn, tường, vòm chung của con tàu (từ mũi tới đuôi)
W.zone('a')
SAN = '#ffe2c8'; SANB = '#c4ecdf'
W.paving(-5.3, 5.95, -2.4, 2.9, 'floortile', SAN); W.paving(5.95, 6.6, -2.4, 2.9, 'floortile', SANB); W.add([box((x,.018,-.10), .52,.012,.035,.006) for x in np.arange(-4.6, 6.4, 1.12)], '#f6c86c', res=.3)
# sao và hành tinh ngoài cửa sổ: lớp nền xanh đêm lùi sau tường
W.mesh([(-6.6,-.4,-4.1),(6.6,-.4,-4.1),(6.6,2.2,-4.1),(-6.6,2.2,-4.1)], [(0,1,2,3)], lambda P, n: mix('#3a4aa0', '#6a5cb4', ss(np.sin(P[:,0]*.7)+P[:,1]*.4, -1, 1.4)), 'distant', flip_to=(0,0,1), bake=False)
saoden([(W.rs.uniform(-6.2,6.2), W.rs.uniform(.5,2.1)) for _ in range(54)], .015, -4.08); saoden([(W.rs.uniform(-6,6), W.rs.uniform(.6,2.0)) for _ in range(16)], .032, -4.08)
W.ball((-2.35,1.72,-3.6), .22, '#f6b48c', prof='distant', bake=False); W.add([ring((-2.35,1.72,-3.6), .34,.018,'y',22)], '#ffe6b4', 'distant', bake=False); W.ball((.35,1.32,-3.7), .13, '#8cd0c8', prof='distant', bake=False); W.ball((-4.2,1.5,-3.5), .16, '#f2a4b8', prof='distant', bake=False)
# ═════ a · buồng lái
R1, R2 = (-2.30,1.52,.44), (-.55,1.52,.44)
quad((-3.6,ZW), (2.10,ZW), 0, .86, DAO); quad((3.34,ZW), (5.65,ZW), 0, .86, DAO)
xs = [(-3.6,-3.05,None), (-3.05,-1.55,R1), (-1.55,-1.30,None), (-1.30,.20,R2), (.20,1.85,None)]
for x0, x1, r in xs:
    if r: tuonglo(r[0], r[1], r[2], x0, x1, .86, HW, ZW, KEM); cuaso(*r, ZW)
    else: quad((x0,ZW), (x1,ZW), .86, HW, KEM)
dem(-3.5, 1.80, .08, .80, DAO, 7); W.box((-.9,.88,ZW+.04), (5.4,.06,.09), CO, 'trim'); W.block(-.9, ZW, 2.7, .08)
# mũi tàu cong bên trái, cửa sổ lớn nhìn thẳng
NM = [(-3.6,ZW),(-4.45,-2.02),(-5.05,-1.30),(-5.30,-.45)]
for (p, q) in zip(NM[:-1], NM[1:]): quad(p, q, 0, .86, DAO, to=(.6,0,.6)); quad(p, q, .86, HW, KEM, to=(.6,0,.6))
for (x, z), (u, v) in zip(NM[:-1], NM[1:]): W.add([cap((x,.88,z+.03), (u,.88,v+.03), .035)], CO, 'trim', res=.45); W.add([cap((x,HW,z+.02), (u,HW,v+.02), .05)], TE, 'trim', res=.45)
for x, z in NM[1:]: W.add([cap((x,0,z+.02), (x,HW,z+.02), .045)], TE, 'trim', res=.45)
for x, z in ((-4.05,-2.2),(-4.75,-1.66),(-5.17,-.88)): W.block(x, z, .30, .16)
for (cx, cz, a) in ((-4.74,-1.64,50),):      # ô kính tròn dựng nghiêng theo mũi
    g = lambda r, t, d: [ell((cx+math.cos(math.radians(a))*r*math.cos(q)+.05, 1.50+r*math.sin(q), cz-math.sin(math.radians(a))*r*math.cos(q)+.06), t) for q in np.linspace(0,6.283,25)[:-1]]
    W.add([cyl((cx+.01,1.50,cz+.01), (cx+.05,1.50,cz+.04), .36, n=26)], '#3f4fa6', 'distant', res=.7, bake=False); W.add(g(.38,.045,0), CO, res=.24); dots(W, [(cx+.07+math.cos(math.radians(a))*u,1.50+v,cz+.055-math.sin(math.radians(a))*u) for u, v in ((-.2,.1),(.05,.2),(.18,-.05),(-.08,-.18),(.1,-.22),(-.25,-.08),(.0,.02))], .016, '#fffbe8')
W.block(-.35, -.36, .30)
# bàn điều khiển ở mũi: mặt nghiêng, vô lăng, đồng hồ, nút nhỏ
W.add([box((-4.05,.30,-1.25), .42,.30,.20,.05,(0,38,0))], BL, res=.5); W.add([box((-4.02,.64,-1.22), .46,.045,.27,.03,(-22,38,0))], '#fff2dc', res=.45); W.block(-4.05, -1.25, .42, .24, yaw=38)
phim([(-4.02+u*.79+v*.4,.70-v*.30,-1.20-u*.55+v*.62) for v in (.0,.13) for u in (-.36,-.22,-.08,.08,.22,.36)]); W.add([ring((-3.80,.90,-.98), .125,.016,'z',18), cap((-3.80,.90,-.98), (-3.90,.70,-1.10), .018)], TE, res=.42)
# kén phi công
for x, c in ((-3.30,'#5aa8a4'), (-2.45,'#f0a08c'), (-1.60,'#f2bc5c'), (-.75,'#8cb0dc'), (.10,'#ec9cb4'), (.95,'#5aa8a4')): ken(x, -1.82, c)
W.sign('Tàu Mười', (1.32, 1.90, ZW+.05), .98, .28, bg='#3f8fa8'); den(1.32, 1.44, ZW)
# phòng rửa tay: hốc sau tường, cửa là đồ rời (cuaws)
WX, WW, WH = 2.72, 1.24, 1.62; ZB = ZW-1.0
quad((1.85,ZW), (WX-WW/2,ZW), .86, HW, KEM); quad((WX+WW/2,ZW), (5.65,ZW), .86, HW, KEM); quad((WX-WW/2,ZW), (WX+WW/2,ZW), WH, HW, KEM)
quad((WX-WW/2,ZB), (WX+WW/2,ZB), 0, WH, '#c4e4e4', 'distant', 'none', bake=False)
for s in (-1,1): quad((WX+s*WW/2,ZB), (WX+s*WW/2,ZW), 0, WH, '#b4dadc', 'distant', 'none', to=(-s,0,0), bake=False); W.box((WX+s*(WW/2+.05),WH/2,ZW+.03), (.11,WH+.06,.13), TE, 'trim')
W.mesh([(WX-WW/2,.012,ZB),(WX+WW/2,.012,ZB),(WX+WW/2,.012,ZW),(WX-WW/2,.012,ZW)], [(0,1,2,3)], '#eaf4f0', 'distant', flip_to=(0,1,0), bake=False); W.mesh([(WX-WW/2,WH,ZB),(WX+WW/2,WH,ZB),(WX+WW/2,WH,ZW),(WX-WW/2,WH,ZW)], [(0,1,2,3)], '#d8ecec', 'distant', flip_to=(0,-1,0), bake=False)
W.box((WX,WH+.06,ZW+.03), (WW+.30,.13,.15), TE, 'trim'); W.add([box((WX-.5+.2*i,.42+.2*j,ZB+.01), .094,.094,.006,.004) for i in range(6) for j in range(5) if (i+j) % 2], '#fffaf0', 'distant', res=.3, bake=False)
W.add([box((WX-.40,.52,ZB+.17), .17,.035,.14,.02), cyl((WX-.40,.0,ZB+.14), (WX-.40,.5,ZB+.14), .045, n=10)], CR, res=.4); W.add([tube([(WX-.40,.55,ZB+.05),(WX-.40,.70,ZB+.06),(WX-.40,.72,ZB+.16),(WX-.40,.66,ZB+.20)], .016)], YE, res=.4); W.add([ring((WX-.40,1.08,ZB+.02), .17,.018,'z',18)], CO, res=.4); W.add([cyl((WX-.40,1.08,ZB), (WX-.40,1.08,ZB+.02), .16, n=18)], '#e4f4f8', 'distant', res=.5, bake=False)
W.block(WX-WW/2-.05, ZW, .10, .10); W.block(WX+WW/2+.05, ZW, .10, .10); W.block(WX, ZB+.15, .62, .30); W.block(4.55, ZW, 1.15, .08); dem(3.55, 5.55, .08, .80, DAO, 3)
# ống dẫn, kệ, tranh ở phần nối
day([(3.55,1.95,ZW+.07),(4.3,1.95,ZW+.07),(4.55,1.75,ZW+.07),(4.55,1.05,ZW+.07)], .035, BL); day([(3.55,1.80,ZW+.07),(4.10,1.80,ZW+.07),(4.25,1.62,ZW+.07),(4.25,.95,ZW+.07)], .028, YE); W.picture(5.05, 1.52, ZW+.02, .52, .42, 'star', '#f0a08c'); W.wallshelf(3.86, 1.28, ZW+.02, .5, 'books'); W.block(4.7, -2.05, .5, .22)
for x, c, h in ((4.42,'#8cc4c8',.42), (4.95,'#f6c05c',.34)): hopque(x, 0, -2.06, .46, h, .36, c)
hopque(4.55, .42, -2.06, .34, .26, .28, '#f0a08c')
pt(W, 1.72, -2.10, .15, .26, '#4a88a6', fl='#ffd85a'); pt(W, 5.42, -1.96, .15, .28, '#f0a878', fl='#f29eb6')
for x in (-3.6, -1.42, .32, 1.92, 3.70, 5.55): suon(x)
damtran(-3.6, 17.0); tran(-1.42, .32); den(-.55, 2.60, -1.86);
W.add([cap((-3.6,2.92,-.55), (-5.2,HW+.05,-.42), .05)], CO, 'trim', res=.45)
# chóp mũi bên ngoài
W.add(lathe([(1.30,0),(1.22,.35),(.95,.95),(.55,1.45),(.16,1.80),(0,1.86)], (-5.42,1.15,-1.25), (0,0,90), n=26), CR, 'trim', res=.8); W.add(lathe([(.60,1.40),(.17,1.82),(0,1.90)], (-5.42,1.15,-1.25), (0,0,90), n=22), CO, 'trim', res=.7); W.add([ring((-5.75,1.15,-1.25), 1.24,.05,'x',26)], TE, 'trim', res=.5); W.block(-6.2, -1.25, .85, 1.1)
# vành cửa giữa hai khoang
def vanh(x):
    P = [(x, .02, -2.32),(x,1.2,-2.34),(x,2.0,-2.15),(x,2.42,-1.55),(x,2.55,-.55),(x,2.42,.45),(x,2.05,1.25),(x,1.3,1.68),(x,.02,1.75)]; Q_ = curve(P, 4) if False else P
    W.add(tube(Q_, .075), TE, 'trim', res=.6); W.add(tube([(x+.09,y,z) for _, y, z in Q_], .045), YE, 'trim', res=.5); W.block(x, 1.75, .09, .09)

# ═════ b · khoang hàng
W.zone('b')
vanh(-6.1); W.paving(-5.4, 5.6, -2.4, 2.9, 'floortile', SANB); W.add([box((x,.018,-.10), .52,.012,.035,.006) for x in np.arange(-5.0, 5.4, 1.12)], '#f6c86c', res=.3)
W.mesh([(-5.5,-.4,-4.1),(5.8,-.4,-4.1),(5.8,2.2,-4.1),(-5.5,2.2,-4.1)], [(0,1,2,3)], lambda P, n: mix('#3a4aa0', '#6a5cb4', ss(np.sin(P[:,0]*.7)+P[:,1]*.4, -1, 1.4)), 'distant', flip_to=(0,0,1), bake=False); saoden([(W.rs.uniform(-5.2,5.4), W.rs.uniform(.6,2.1)) for _ in range(46)], .015, -4.08); saoden([(W.rs.uniform(-5,5), W.rs.uniform(.8,2.0)) for _ in range(14)], .030, -4.08)
W.ball((-2.7,1.55,-3.7), .15, '#8cd0c8', prof='distant', bake=False); W.ball((1.05,1.68,-3.6), .13, '#f6b48c', prof='distant', bake=False); W.add([ring((1.05,1.68,-3.6), .22,.013,'y',20)], '#ffe6b4', 'distant', bake=False)
MB, MB2 = '#9cd8cc', '#ffe6b4'
LO = [(-2.75,1.55,.34), (1.05,1.62,.30)]
quad((-6.35,ZW), (5.4,ZW), 0, .86, MB); x0 = -6.35
for cx, cy, r in LO: quad((x0,ZW), (cx-.60,ZW), .86, HW, MB2); tuonglo(cx, cy, r, cx-.60, cx+.60, .86, HW, ZW, MB2, 28); cuaso(cx, cy, r, ZW, YE); x0 = cx+.60
quad((x0,ZW), (5.4,ZW), .86, HW, MB2); dem(-5.9, 5.3, .08, .80, MB, 13); W.box((-.4,.88,ZW+.04), (11.6,.06,.09), YE, 'trim'); W.block(-.4, ZW, 5.8, .08)
for x in (-4.4, -2.0, -.35, 1.80, 3.6, 5.3): suon(x)
tran(-2.0, -.35, '#fff0cc'); den(-1.2, 2.60, -1.86); tran(3.6, 5.3, '#fff0cc'); den(4.45, 1.86, ZW)
W.sign('Khoang hàng', (-1.18, 1.96, ZW+.05), 1.30, .28, bg='#c49464'); W.sign('Đuôi tàu', (4.45, 1.46, ZW+.05), .92, .28, bg='#d8705c')
# kệ hàng có dây đai, lưới giữ đồ
def kehang(x, w, hs, cols, k0=0):
    H = 1.34; W.add([box((x+s*w/2,H/2,-2.18), .03,H/2,.17,.01) for s in (-1,1)], TE, 'trim', res=.4); W.add([box((x,y,-2.18), w/2,.022,.18,.008) for y in (.06,.50,.94,H)], WD, 'wood', res=.42); k = k0
    for y in (.082,.522,.962):
        u = x-w/2+.08
        while u < x+w/2-.22:
            b, h = hs[k % len(hs)]; b = min(b, x+w/2-.05-u); hopque(u+b/2, y, -2.17, b-.03, h, .26, cols[k % len(cols)]); u += b+.015; k += 1
    day([(x-w/2,.34,-1.98),(x,.31,-1.96),(x+w/2,.34,-1.98)], .014, CO); day([(x-w/2,.78,-1.98),(x,.75,-1.96),(x+w/2,.78,-1.98)], .014, CO); W.block(x, -2.18, w/2+.03, .20)
CB = ('#f0a08c','#f6cc80','#8cc4c8','#f4b8c8','#a8c8e8','#fff0d4')
kehang(-4.75, 1.30, ((.30,.24),(.24,.32),(.36,.20)), CB); kehang(-.60, 1.05, ((.24,.30),(.32,.22),(.26,.26)), CB, 2)
W.add([ring((3.05,1.48,ZW+.03), .20,.045,'z',18)], CO, res=.32); W.add([ring((3.05,1.48,ZW+.031), .20,.046,'z',4,k,k+22) for k in (0,90,180,270)], CR, res=.4)      # phao treo tường
day([(1.55,2.02,ZW+.07),(2.4,2.02,ZW+.07),(2.6,1.86,ZW+.07),(2.6,.95,ZW+.07)], .032, BL); day([(-4.0,2.02,ZW+.07),(-3.3,2.02,ZW+.07)], .032, BL); W.wallshelf(-3.75, 1.38, ZW+.02, .5, 'jars'); den(2.15, 1.50, ZW); den(-4.75, 1.80, ZW)
W.add([box((-3.42,.012+.26,-2.10), .17,.26,.14,.03)], '#f6c05c', res=.42); W.add([cyl((-3.42,.54,-2.10), (-3.42,.60,-2.10), .06, n=12)], CR, res=.4); W.block(-3.42, -2.10, .18, .15)
W.barrel(4.86, -2.05, .24, .56, col='#8cb4d4'); hopque(4.30, 0, -2.08, .44, .36, .34, '#f4b8c8'); hopque(4.30, .36, -2.08, .30, .22, .26, '#f6cc80'); W.block(4.30, -2.08, .24, .18); W.block(5.42, -1.9, .1, .45)
W.rug(-1.1, -1.05, 2.2, .85, '#f0a08c', '#fff6e6', '#6cb4c0', y=.016); W.rug(3.0, -1.05, 1.9, .85, '#6cb4c0', '#fff6e6', '#f6c86c', y=.016)

# ═════ c · đuôi tàu, cửa tàu, Mặt Trăng
W.zone('c')
XT, YT, ZT = -5.55, 1.22, -1.62      # thân trụ kín ở đuôi: trục nằm ngang theo x
W.add(cyl((-6.75,YT,ZT), (-4.55,YT,ZT), 1.20, n=34), lambda P, n: mix('#e6dcd2', '#fffaf0', ss(n[:,1]*.6+n[:,2]*.7, -.4, .8)), 'trim', res=.9); W.add([lathe([(1.20,0),(1.14,.20)], (-4.55,YT,ZT), (0,0,-90), n=28), lathe([(1.02,.44),(.82,.62),(.60,.72)], (-4.55,YT,ZT), (0,0,-90), n=28)], '#f8ecdc', 'trim', res=.9); W.add(lathe([(1.13,.19),(1.17,.22),(1.05,.43),(1.0,.45)], (-4.55,YT,ZT), (0,0,-90), n=28), CO, 'trim', res=.9)
W.add(lathe([(.42,.0),(.50,.22),(.66,.52),(.58,.52),(.36,.1)], (-3.86,YT,ZT), (0,0,-90), n=22), '#5c7c98', 'trim', res=.6); W.add([cyl((-3.42,YT,ZT), (-3.40,YT,ZT), .56, n=20)], '#ffc87a', 'distant', res=.5, bake=False)
for x in (-6.72, -4.60): W.add([ring((x,YT,ZT), 1.20,.055,'x',28)], TE, 'trim', res=.32)
W.add([extr([(0,0),(1.05,0),(1.30,.78),(.86,.72),(.10,.20)], .09, (-5.10,YT+1.12,ZT))], CO, 'trim', res=.5)      # vây
W.sign('Tàu Mười', (-5.30, 2.02, ZT+.98), 1.02, .27, bg='#3f8fa8')
DX, DZ = -5.60, ZT+1.17      # cửa tròn nhìn ra máy
W.add([cyl((DX,.98,DZ-.10), (DX,.98,DZ+.045), .60, n=30)], TE, 'trim', res=1); W.add([cyl((DX,.98,DZ-.06), (DX,.98,DZ+.055), .50, n=28)], '#4c4a86', 'distant', res=1, bake=False); W.add([cyl((DX,.80,DZ-.06), (DX,.80,DZ+.062), .30, n=22)], '#8c6c98', 'distant', res=1, bake=False); dots(W, [(DX+.55*math.cos(a),.98+.55*math.sin(a),DZ+.055) for a in np.linspace(0,6.283,11)[:-1]], .020, YE)
W.add([cyl((DX-1.0,1.02,DZ+.06), (DX-.92,1.02,DZ+.15), .48, n=26)], CO, 'trim', res=.6); W.add([ring((DX-.95,1.02,DZ+.14), .20,.03,'z',18)], YE, res=.42)      # cánh cửa mở sang bên
for k in range(3): W.box((DX,.10+.115*k,DZ+.34-.13*k), (.86,.05,.20), WD, 'wood')
W.add([cap((DX+s*.46,.02,DZ+.42), (DX+s*.46,.72,DZ+.06), .022) for s in (-1,1)], YE, res=.4); W.block(-5.12, ZT, 1.62, 1.16); W.block(DX, DZ+.20, .50, .22); W.block(-4.0, ZT, .62, .9)
for x in (-6.4, -4.75): W.add([cap((x,.45,ZT+.75), (x+.12*(1 if x > -5 else -1),.02,ZT+1.05), .045), ell((x+.14*(1 if x > -5 else -1),.03,ZT+1.07), .14,.035,.12)], '#5c7c98', 'trim', res=.45)
# cây đa chú Cuội: gốc xoè, thân bện, rễ phụ thả, tán to vẽ kiểu cây của kit
TX, TZ = 2.75, -2.35
B0 = lambda P, n: mix(mix('#8e6656', '#c49a78', ss(n[:,2]*.5+n[:,0]*.4+nz3(P*np.array([3,.5,3]),3)*.7, -.5, .8)), '#e8c8a0', ss(n[:,1], .3, 1)*.4)
prs = [cap((0,-.05,0), (.05,1.25,0), .42,.30), cap((.05,1.2,0), (-.55,2.15,.05), .24,.14), cap((.05,1.2,0), (.70,2.10,.05), .24,.14), cap((.05,1.2,0), (.08,2.35,-.1), .22,.14)]
for k, a in enumerate(np.linspace(0, 6.283, 9)[:-1]): prs.append(cap((.30*math.cos(a),.34,.26*math.sin(a)), (.82*math.cos(a+.2),-.02,.62*math.sin(a+.2)), .13,.055))
for x, z, y in ((-.62,.18,1.95),(-.95,.05,1.85),(.78,.20,1.95),(1.08,.02,1.8),(.40,.28,1.9),(-.32,.30,1.9)): prs.append(cap((x*.85,y,z*.7), (x,-.02,z), .05,.042))
W.clay([(prs, B0)], (TX,0,TZ), voxel=.034, tris=2600, prof='wood')
W.add([ell((TX,1.05,TZ+.30), .15,.20,.10)], '#5c4450', res=.4); W.block(TX, TZ, .78, .52); W.block(TX-1.0, TZ+.05, .1, .1); W.block(TX+1.08, TZ, .1, .1)
for x, y, z, s in ((-1.05,2.45,.05,.80),(1.12,2.40,.05,.80),(.05,3.05,-.15,1.0),(-.45,2.60,.35,.62),(.60,2.62,.35,.62)): W.add(ell((TX+x,y,TZ+z), .98*s,.70*s,.90*s), lambda P, n: mix('#3f8a72', '#5cae74', ss(n[:,1], -.5, .6)), 'foliage', res=.30, bake=False); W.trees.append((W.x0+TX+x, y-2.12*s, TZ+z, s))
W.sign('Cuội đi vắng', (TX-.02, .70, TZ+.62), .82, .24, bg='#c49464'); climb(W, [(TX-.62,y,TZ+.22) for y in (.4,.8,1.2,1.6)], r=.08, fl='#fff0b0')
# chõng tre, ấm trà, đèn lồng của chú Cuội
W.add([box((TX+1.75,.30,-1.92), .52,.03,.26,.012)], lambda P, n: mix('#d8b070', '#f4dca0', (np.sin(P[:,0]*60) > .2)*.6), 'wood', res=.5); W.add([cap((TX+1.75+a*.44,.0,-1.92+b*.20), (TX+1.75+a*.44,.30,-1.92+b*.20), .032) for a in (-1,1) for b in (-1,1)], '#c49464', 'wood', res=.4); W.teaset(TX+1.62, .33, -1.92, '#5aa4b8', .9); W.block(TX+1.75, -1.92, .54, .28); cushion(W, TX+2.05, .33, -1.92, '#f0a08c', .15)
W.lantern(TX-1.05, 1.62, TZ+.30, .13, '#f27a6a'); W.lantern(TX+1.18, 1.58, TZ+.28, .13, '#f6b84c'); W.add([ell((TX+a,b,TZ+c), .145) for a, b, c in ((-1.05,1.62,.30),(1.18,1.58,.28))], '#ffd890', 'glow', res=.3, bake=False)
# cỏ rêu, hoa sao, nấm sáng quanh gốc
W.add([ell((TX+x,.012,TZ+z), r,.030,r*.55) for x, z, r in ((-.55,.62,.42),(.55,.66,.46),(1.25,.40,.36),(-1.25,.42,.34))], lambda P, n: mix('#6aac88', '#b0dc98', ss(nz3(P,6)+n[:,1]*.4, -.1, .8)), 'foliage', res=.4)
bloom(W, [(TX+x,.075,TZ+z) for x, z in ((-.85,.72),(-.42,.86),(.30,.90),(.82,.80),(1.20,.56),(-1.30,.55),(1.42,.40))], .040, '#fff0a8')
for x, z, s, c in ((-1.55,-.10,1.0,'#8ce0d4'),(-1.72,.12,.7,'#a8e8dc'),(2.55,.85,.9,'#f4b0c8'),(2.72,.70,.6,'#f8c4d4')): W.add(cap((TX+x,0,TZ+z), (TX+x,.15*s,TZ+z), .028*s), CR, res=.35); W.add(ell((TX+x,.17*s,TZ+z), .10*s,.062*s,.10*s), c, res=.42)
# đá, hố, cờ, tinh thể, cột đèn
for x, z, r in ((-.95,-2.75,.34),(.35,-3.35,.46),(5.75,-1.75,.36),(6.3,-2.3,.52),(-2.55,-3.0,.38),(7.6,-1.1,.30),(-1.95,-4.2,.5)): da(x, z, r)
for x, z, r in ((-1.75,-1.95,.30),(-.35,-2.10,.24),(.75,-2.75,.34),(-2.75,-2.25,.22),(5.1,-.75,.24),(6.7,-.6,.30),(-1.0,-3.7,.5),(8.4,-2.0,.5)): ho(x, z, r)
for x, z, s, c in ((-1.62,-3.15,1.0,'#a8b8f0'),(-1.42,-3.05,.65,'#c8b4f0'),(5.55,-2.65,1.1,'#9cdce0'),(5.80,-2.55,.7,'#b8c8f8'),(.95,-3.55,.8,'#f0b8d0')): W.add([cyl((x,-.05,z), (x+.10*s,.46*s,z), .10*s,.03*s, n=6), cyl((x+.10*s,.46*s,z), (x+.115*s,.54*s,z), .03*s,.002, n=6)], lambda P, n, c=c: mix(c, '#ffffff', ss(n[:,1]*.5+n[:,2]*.4+P[:,1]*.6, .1, .9)*.6), res=.35)
W.add([cap((-.70,0,-2.42), (-.70,1.30,-2.42), .020)], '#fffaf0', res=.4); W.mesh([(-.69,1.28,-2.42),(-.08,1.22,-2.38),(-.10,.90,-2.38),(-.69,.94,-2.42)], [(0,1,2,3)], '#58aca4', 'prop', flip_to=(0,0,1), bake=False); W.add([cyl((-.40,1.09,-2.40), (-.40,1.09,-2.375), .11, n=18)], '#fff2c8', res=.5); W.add([cyl((-.36,1.12,-2.39), (-.36,1.12,-2.372), .085, n=16)], '#58aca4', res=.5)      # cờ trăng khuyết; W.block(-.70, -2.42, .06)
W.lamp(4.95, -2.9, 1.9, '#4f7a8c'); W.lamp(-2.35, -2.55, 1.7, '#4f7a8c')
# nhà tranh nhỏ của chú Cuội lùi sau, con trâu đá, đồi trăng, Trái Đất, hành tinh
W.house(6.9, -4.4, w=2.2, d=1.9, wh=1.35, rh=2.5, axis='x', wall=('plaster','#fbeed6'), roof=('thatch','#f0d49c')); W.add([box((6.55,.68,-4.37), .22,.24,.02,.01), box((7.35,.52,-4.37), .20,.52,.02,.01)], '#c49464', 'wood', res=.4); W.box((6.55,.68,-4.345), (.36,.40,.01), '#ffe2a0'); W.box((6.55,.68,-4.338), (.36,.40,.006), '#ffe6a8', 'glow', bake=False)
for x, z, r, h in ((-14,-26,9,3.0),(-2,-34,12,3.8),(12,-30,10,3.2),(26,-28,12,4.2),(-30,-32,12,3.6),(-46,-30,12,3.4),(5,-20,5.5,1.9),(20,-18,5,1.8)): W.add(ell((x,-.6,z), r,h,r*.5), lambda P, n: mix('#94a2cc', '#c4cce8', ss(n[:,1]+nz3(P,.4)*.2, .0, .9)), 'distant', res=.5, bake=False)
def tinhcau(x, y, z, r): W.add(ell((x,y,z), r), lambda P, n: mix(mix('#4a90cc', '#8cc8ec', ss(n[:,1]*.4+n[:,0]*-.4+n[:,2]*.4, -.4, .9)), mix('#6cb872', '#a8dc8c', ss(n[:,1], -.4, .6)), ss(nz3(n*1.7,1,3)+.12*nz3(n*4,1), .08, .16)), 'distant', res=1.0, bake=False); W.add([ell((x+r*a,y+r*b,z+r*.93), r*.30,r*.05,r*.05,(0,0,c)) for a, b, c in ((-.30,.34,14),(.22,-.10,-10),(-.05,-.42,8))], '#ffffff', 'distant', res=.4, bake=False)
tinhcau(-9.5, 15.5, -52, 4.6); W.ball((17.5,18.5,-60), 2.3, '#f6b48c', prof='distant', bake=False); W.add([ring((17.5,18.5,-60), 3.7,.20,'y',34)], '#ffe6b4', 'distant', bake=False)
# đầu bên kia mũi tàu, đất trăng ngoài hai mép
W.zone('a'); da(-8.2, -2.4, .6); da(-9.4, -.9, .4); ho(-8.6, -1.2, .4); ho(-10.2,-2.6,.6)
W.zone('all', 0); W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
