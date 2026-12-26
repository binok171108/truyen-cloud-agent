import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from wild import *
W = World('/home/user/book/ch23', zones=dict(a=-12.5, b=0, c=12.5), theme='tropic', seed=23, path='tiles', theme_over=dict(beach=0, hill=.55, density=.75, waterCol=['#5cb4c4', '#9cdcd8', '#3f94b0', '#e6fbf4'], edge='#a8c868')); W_init(W)
CR, BL, TE, RE, YE, TRE = '#fffaf0', '#3c80a6', '#2f8f9c', '#e8604c', '#ffc84a', '#d8b468'
WY = -.14
W.zone('all', 0); W.water(-60, 60, -15.5, -4.75, y=WY, shore=.6)
# ── sen: lá tròn hình phễu, hoa nhiều lớp cánh, nụ, gương sen
def la(x, y, z, r, tilt=12, yaw=0, y0=WY-.3, c=('#e4f2a0', '#3fa078', '#a4dc8c')):
    ta, ya = math.radians(tilt), math.radians(yaw); k_ = np.array([math.cos(ya), 0, math.sin(ya)]); K_ = np.array([[0, -k_[2], 0], [k_[2], 0, -k_[0]], [0, k_[0], 0]]); R_ = np.eye(3)+math.sin(ta)*K_+(1-math.cos(ta))*K_@K_; n = 16; o = np.array([x, y, z]); a0 = W.rs.uniform(0, 6)
    q = [(0, 0, 0)]+[(math.cos(PI2*i/n)*r*k, r*(h+.055*math.sin(PI2*i/n*3+a0)*k), math.sin(PI2*i/n)*r*k) for k, h in ((.5, .07), (1, .11)) for i in range(n)]; V_ = [tuple(o+R_ @ np.array(p)) for p in q]
    F_ = [(0, 1+(i+1) % n, 1+i) for i in range(n)]+[(1+i, 1+(i+1) % n, 1+n+(i+1) % n, 1+n+i) for i in range(n)]; cx = W.x0+x
    def col(P, m): d = np.sqrt((P[:, 0]-cx)**2+(P[:, 1]-y)**2+(P[:, 2]-z)**2)/r; an = np.arctan2(P[:, 2]-z, P[:, 0]-cx); k = mix(mix(c[0], c[1], ss(d, .0, .55)), c[2], ss(d, .62, 1.05)); return mix(k, '#ffffff', ss(np.cos(an*8), .2, 1)*.16)
    W._two(V_, F_, col)
    if y0 is not None: W.add([rod((x, y0, z), (x, y, z), .012, m=4)], '#5cae60', 'foliage', res=.3, bake=False)
def noi(x, z, r=.24): la(x, WY+.018, z, r, 0, 0, None, ('#c8e88c', '#4ca872', '#b4e48c'))   # lá nổi sát mặt nước
def hoa(x, y, z, s=.2, mo=1.0, y0=WY-.3, c=('#fff2e4', '#f79cc0', '#e85c94')):   # mo = độ nở
    cx = W.x0+x
    for lop, (n, ng, L, cao) in enumerate(((8, 1.0, 1.05, .0), (7, .62, .98, .03), (5, .30, .82, .05))):
        V_, F_ = [], []
        for k in range(n):
            a = PI2*k/n+lop*.4; ca, sa = math.cos(a), math.sin(a); b = len(V_); g = ng*mo
            for t in (0, .28, .62, .86, 1.0):
                rr = s*L*(.10+g*(1-(1-t)**2)*.92+.10*math.sin(t*math.pi)); yy = s*(cao+L*(t*(1.05-.55*g)+.10*g*t*t)); w = s*.30*math.sin(math.pi*min(1, .12+.86*t**.9))**.75*(1 if t < 1 else 0)
                for u in (-1, 0, 1): X, Z = rr+abs(u)*-.05*s, u*w; V_.append((x+X*ca-Z*sa, y+yy+abs(u)*.05*s, z+X*sa+Z*ca))
            F_ += [(b+3*i+j, b+3*i+j+1, b+3*i+j+4, b+3*i+j+3) for i in range(4) for j in range(2)]
        W._two(V_, F_, lambda P, m: mix(mix(c[0], c[1], ss(P[:, 1]-y, .04*s, .50*s)), c[2], ss(P[:, 1]-y, .55*s, 1.1*s)))
    if mo > .6: W.add([cyl((x, y+.05*s, z), (x, y+.34*s, z), .11*s, .17*s, n=12)], lambda P, n: mix('#c8d85c', '#ffe88c', ss(n[:, 1], .2, .9)), 'trim', res=.4)
    if y0 is not None: W.add([rod((x, y0, z), (x, y+.03*s, z), .014, m=5)], '#5cae60', 'foliage', res=.3, bake=False)
def nu(x, y, z, s=.12, y0=WY-.3): W.add([ell((x, y+s*.8, z), s*.42, s, s*.42)], lambda P, n: mix('#ffe0e4', '#e8609a', ss(P[:, 1], y+s*.3, y+s*1.7)), 'trim', res=.4); W.add([rod((x, y0, z), (x, y+.04, z), .012, m=4)], '#5cae60', 'foliage', res=.3, bake=False)
def guong(x, y, z, s=.11): W.add([cyl((x, y, z), (x, y+s*.8, z), s*.35, s, n=12)], lambda P, n: mix('#7cb850', '#d4e484', ss(n[:, 1], .3, .9)), 'trim', res=.4); W.add([rod((x, WY-.3, z), (x, y, z), .012, m=4)], '#5cae60', 'foliage', res=.3, bake=False)
def bui(x, z, w=1.0, n=7, h0=.25, h1=.8, hh=1, r0=.20, r1=.34):   # một đám sen
    r = W.rs
    for k in range(n): a, b = x+(k/(max(1, n-1))-.5)*w*1.7+r.uniform(-.1, .1), z+r.uniform(-.32, .32); la(a, r.uniform(h0, h1), b, r.uniform(r0, r1), r.uniform(6, 22), r.uniform(0, 360))
    for k in range(hh): a, b = x+r.uniform(-.6, .6)*w, z+r.uniform(-.1, .3); hoa(a, h1+r.uniform(.02, .22), b, r.uniform(.17, .22), r.uniform(.55, 1.0))
def tre(p0, p1, r=.035, c=TRE): W.add([cyl(p0, p1, r, n=8)], lambda P, n: mix(mix('#b88a44', '#f2d88c', ss(n[:, 1]+n[:, 2]*.5, -.6, .9)), '#9a7038', ss(np.sin((P[:, 0]+P[:, 1]+P[:, 2])*17), .955, .985)*.7), 'trim', res=.35)
def co_trang(x, y, z, s=1.0, f=1):   # cò trắng
    W.add([ell((x, y+.40*s, z), .17*s, .09*s, .08*s, (0, 0, f*18)), cap((x+f*.12*s, y+.44*s, z), (x+f*.17*s, y+.62*s, z), .032*s, .022*s), cap((x+f*.17*s, y+.62*s, z), (x+f*.13*s, y+.76*s, z), .022*s, .020*s), ell((x+f*.16*s, y+.79*s, z), .046*s, .032*s, .030*s)], lambda P, n: mix('#c4d4e4', '#ffffff', ss(n[:, 1]+n[:, 2]*.4, -.7, .4)), 'trim', res=.36); W.add([cap((x+f*.19*s, y+.785*s, z), (x+f*.32*s, y+.755*s, z), .014*s, .004*s)], '#f2b03c', res=.3); W.add([rod((x-.02*s+k*.05*s, y, z), (x+k*.04*s, y+.36*s, z), .010*s, m=4) for k in (0, 1)], '#4a4a58', res=.3)
def ghe(x, z, L=1.5, yaw=0, c0='#8a5a3c', c1='#c88a54'):   # xuồng ba lá chở sen
    n = 11; V_, F_ = [], []; ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); y = WY-.05
    for i in range(n):
        u = -1+2*i/(n-1); w = .27*(1-abs(u)**2.4)+.012; k = .13*abs(u)**2.2
        for a, b in ((-1, .22), (-.75, .04), (.75, .04), (1, .22), (.85, .22), (.6, .08), (-.6, .08), (-.85, .22)): X, Z = u*L/2, a*w; V_.append((x+X*ca+Z*sa, y+b+k, z-X*sa+Z*ca))
        if i: F_ += [(8*(i-1)+j, 8*i+j, 8*i+(j+1) % 8, 8*(i-1)+(j+1) % 8) for j in range(8)]
    ob = W.mesh(V_, F_, lambda P, m: mix(c0, c1, ss(P[:, 1]-y, .02, .30)), 'trim'); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
    for k, q in enumerate((-.28, -.10, .10, .28)): nu(x+q*L*ca, y+.16+.03*(k % 2), z-q*L*sa+.03, .085, None)
    cone_hat(W, x+.02, y+.34, z-.02, .15) if 0 else None
def lu(x, z, s=1.0, nap=True): jar(W, x, W._floor(x, z), z, .24*s, .52*s, '#a8603c', '#d89058', '#d8b468' if nap else None); W.block(x, z, .26*s)
# ── a · hiên nhà Doozie, bên trái là góc giếng nước với giàn tre
W.zone('a')
xetin(W, -4.05, -1.10)
XR = 1.15; W.room(XR, -1.55, w=4.3, d=2.2, h=2.05, wall=('plaster', '#a4d8e8'), floor=('floortile', '#f0b08c'), roof=('curvedtile', '#f8a88c'), rtype='gable', back_window=[(-1.25, 1.28, .85, .85), (1.2, 1.28, .85, .85)], side=.5, posts='#4a94a0', beam='#4a94a0', rh=3.35, oh=.45, ridge='#d87860'); ZB = -3.75+.04
W.sign('Nhà Doozie · Ao Sen', (XR, 2.14, -1.30), 2.1, .36, bg=TE, edge='#22626e')
for q in (-1.25, 1.2): W.window(XR+q, 1.28, ZB+.02, .78, .82, frame=CR, shutters='#3f93a8')
W.rug(XR+.1, -2.75, 2.2, .9, '#e88a6a', '#fff2dc', '#5a9cb4'); W.table(XR-.05, -2.85, 1.15, .52, .42, id='ban', col='#b07848', leg='#8a5a3c'); W.teaset(XR-.05, .43, -2.85, '#5aa0c0', 1.0); W.chair(XR+.95, -2.75, -38, col='#b07848'); W.chair(XR-1.0, -2.75, 38, col='#b07848')
W.shelf(XR+1.72, -3.42, .62, 1.15, .28, 3, col='#c89a62', fill='pots'); vz(W, XR-1.8, 0, -3.3, '#3c80a6', '#f58ab4') if 0 else None
for x, c in ((XR-1.45, '#f0584c'), (XR+1.45, '#f0584c')): W.lantern(x, 1.70, -1.42, .12, c); W.add([rod((x, 1.83, -1.42), (x, 2.03, -1.42), .008, m=3)], '#7a5a4a', res=.3)
for x in (XR-2.35, XR+2.32): W.pot(x, -1.28, .16, .26, '#d98a5c', '#4cae5c', '#f07ab8')
cone_hat(W, XR+.62, 1.28, ZB+.10, .16) if 0 else None
# kệ tre úp đồ và lu nước có nắp
KX = -1.98
for a in (-1, 1):
    for b in (-1, 1): tre((KX+a*.50, 0, -.98+b*.17), (KX+a*.50, .40, -.98+b*.17), .026)
for b in np.linspace(-.20, .20, 7): tre((KX-.60, .415, -.98+b), (KX+.60, .415, -.98+b), .022)
W.block(KX, -.98, .60, .24); W.mark('ke0', KX-.38, .438, -.98); W.mark('ke1', KX, .438, -.98); W.mark('ke2', KX+.38, .438, -.98); W.clear(KX-.9, KX+.9, -1.4, .0)
lu(-1.62, -2.0, 1.15); lu(-2.35, -2.15, .95)
W.mark('gia', 3.95, .012, -.62); W.clear(3.2, 4.8, -1.2, -.1)
for x, z, s in ((-5.9, -3.0, 1.05), (4.55, -3.1, .95), (5.7, -2.2, .85)): W.tree(x, z, s, 'banana')
for x, z, s in ((-3.2, -3.7, 1.1), (6.2, -3.9, 1.2)): palm(W, x, z, s)
bui(-4.6, -5.6, 1.3, 7, .2, .6, 2); bui(-1.9, -5.4, 1.1, 6, .2, .6, 2); bui(4.3, -5.5, 1.3, 7, .2, .6, 2)
# giàn phơi khăn rằn
tre((4.75, 0, -1.95), (4.75, 1.35, -1.95), .03); tre((6.35, 0, -1.95), (6.35, 1.35, -1.95), .03); tre((4.6, 1.30, -1.95), (6.5, 1.30, -1.95), .022)
for x, c0, c1 in ((5.15, '#3c80a6', '#ffffff'), (5.85, '#f27a6a', '#fff4de')): W.mesh([(x-.24, .72, -1.93), (x+.24, .74, -1.93), (x+.24, 1.31, -1.93), (x-.24, 1.31, -1.93)]+[(x-.24+.06*i, y_, -1.925) for y_ in np.linspace(.76, 1.30, 9) for i in range(9)], [(4+9*j+i, 4+9*j+i+1, 4+9*(j+1)+i+1, 4+9*(j+1)+i) for j in range(8) for i in range(8)], lambda P, n, c0=c0, c1=c1: mix(c1, c0, ((np.floor((P[:, 0]-W.x0-x)/.06+20) % 2)*.5+(np.floor(P[:, 1]/.068) % 2)*.5)), 'trim', bake=False, flip_to=(0, 0, 1))
# ── b · cầu tre giữa ao sen
W.zone('b'); W.water(-5.35, 5.6, -15, -.42, y=WY, shore=.45); W.water(-5.35, 5.6, 1.75, 30, y=WY, shore=.45)
W.box((.12, -.025, .53), (11.5, .09, 1.78), '#ffffff', 'wood', 'bamboo'); W.deck(-5.6, 5.85, -.36, 1.42, .02)
for z in (-.34, 1.40): tre((-5.65, .0, z), (5.9, .0, z), .055)
for x in np.arange(-5.4, 5.8, 1.35):
    x = float(x); abs(x-2.7) < .1 or tre((x, -.8, -.36), (x, .60, -.36), .040); W.block(x, -.36, .06); tre((x, -.8, 1.42), (x, .10, 1.42), .045)
for y in (.34, .57): tre((-5.5, y, -.36), (1.90, y, -.36), .026); tre((3.54, y, -.36), (5.6, y, -.36), .026)
W.block(.1, -.38, 5.7, .06)
W.sign('Lên cầu nhớ\nđi cùng người lớn', (-3.95, .92, -.52), 1.30, .52, bg='#fff4dc', fg='#c8483a', edge='#e0a45c', post=True)
# cọc tre đậu chân và ba cọc đếm
PX, PZ = -.55, -1.35; tre((PX, -.6, PZ), (PX, .86, PZ), .028); W.mark('dau', PX, .862, PZ)
for k, x in enumerate((.18, .53, .88)): tre((x, -.6, -1.75), (x, .56, -1.75), .020); W.mark(f'c{k+1}', x, .74, -1.74)
for x, z, w, n, h0, h1, hh in ((-3.4, -1.75, 1.2, 9, .15, .75, 2), (-1.95, -3.0, 1.0, 7, .1, .5, 2), (.5, -4.3, 1.5, 9, .1, .45, 3), (4.9, -2.1, 1.0, 8, .2, .85, 2), (3.0, -3.6, 1.3, 8, .15, .6, 2), (-4.9, -3.6, 1.3, 7, .2, .8, 2), (-2.6, -6.2, 1.5, 7, .1, .5, 2), (2.0, -6.8, 1.6, 7, .1, .5, 2)): bui(x, z, w, n, h0, h1, hh)
for x, z, r in ((-1.35, -1.25, .24), (-1.7, -.85, .20), (.25, -1.15, .22), (1.2, -1.05, .26), (-.1, -2.3, .28), (1.0, -2.6, .24), (-2.5, -.80, .26), (4.35, -.95, .25), (3.0, 1.9, .26), (-3.4, 1.95, .24), (.4, 2.0, .22)): noi(x, z, r)
nu(-1.55, .72, -1.9, .13); guong(-1.1, .50, -2.05); nu(1.55, .55, -2.4, .12); guong(-2.55, .82, -1.35)
ghe(-.35, -5.2, 1.9, 8); co_trang(1.75, WY-.05, -4.9, 1.0, -1); co_trang(-3.9, WY-.05, -5.2, .9, 1)
W.add([ell((1.2, WY+.06, -1.05), .055, .035, .040), ell((1.24, WY+.085, -1.05), .032, .026, .034)], '#5cb84c', 'trim', res=.32); W.add([ball((1.255, WY+.110, -1.05+d*.02), .011) for d in (-1, 1)], '#ffe08a', res=.3)   # ếch con trên lá
# ô kính nhìn xuyên nước
TX, Z0, Z1, Y0, YW, HW = 2.72, -1.24, -.48, .08, .78, .78; W.mark('be', TX, Y0, (Z0+Z1)/2)
W.box((TX, Y0-.05, (Z0+Z1)/2), (2*HW+.12, .12, Z1-Z0+.12), '#c89868', 'wood'); [tre((TX+a*HW, -.7, z), (TX+a*HW, 1.0 if z == Z0 and a > 2 else .88, z), .036) for a in (-1, 1) for z in (Z0, Z1)]
for z in (Z0, Z1): z == Z0 and tre((TX-HW-.05, .85, z), (TX+HW+.05, .85, z), .026); tre((TX-HW-.03, Y0+.03, z), (TX+HW+.03, Y0+.03, z), .030)
nx, ny = 26, 10; gr = lambda a, b: [(v*(a+1)+u, v*(a+1)+u+1, (v+1)*(a+1)+u+1, (v+1)*(a+1)+u) for v in range(b) for u in range(a)]
W.mesh([(TX-HW+2*HW*u/nx, Y0+(YW-Y0)*v/ny, Z0+.02) for v in range(ny+1) for u in range(nx+1)], gr(nx, ny), lambda P, n: mix(mix('#4aa0a8', '#b8ecdc', ss(P[:, 1]+nz3(P, 4, 3)*.10, Y0, YW)), '#e8fff4', ss(-np.abs(nz3(P, 6, 4)), -.09, -.01)*.45*ss(P[:, 1], Y0+.1, YW)), 'trim', flip_to=(0, 0, 1), bake=False, smooth_=True)
W.mesh([(TX-HW+2*HW*u/nx, Y0+.072+.012*math.sin(u*1.1+v), Z0+(Z1-Z0)*v/5) for v in range(6) for u in range(nx+1)], gr(nx, 5), lambda P, n: mix('#c4a878', '#ecd8a8', ss(nz3(P, 7), -.4, .5)), 'trim', flip_to=(0, 1, 0), bake=False, smooth_=True)
W.mesh([(TX-HW+2*HW*u/nx, YW+.008*math.sin(u*1.3+v*1.7), Z0+(Z0*-1+(Z0+Z1)/2)*v/4) for v in range(5) for u in range(nx+1)], gr(nx, 4), lambda P, n: mix(mix('#7cccd4', '#c4f0ec', ss(nz3(P*np.array([1, 1, 2.4]), 5, 3), -.5, .5)), '#ffffff', ss(-np.abs(nz3(P*np.array([1, 1, 2.2]), 7, 8)), -.07, -.01)*.7), 'trim', flip_to=(0, 1, 0), bake=False, smooth_=True)
W.add(rods([(TX-HW+2*HW*u/30, YW+.010*math.sin(u*1.2), (Z0+Z1)/2) for u in range(31)], .007, m=4), '#f4ffff', 'trim', res=.3, bake=False)
SX, SZ = TX+.12, (Z0+Z1)/2-.03; W.add([cyl((SX, Y0, SZ), (SX, 1.20, SZ), .024, .020, n=10)], lambda P, n: mix('#4c9c50', '#a8dc74', ss(n[:, 0]*-.6+n[:, 2]*.6, -.6, .8)), 'trim', res=.5); hoa(SX, 1.18, SZ, .19, .75, None); W.mark('cong', SX, Y0, SZ)
blades(W, TX-.55, SZ-.1, 9, .42, .16, '#2f8a5c', '#a4dc6c', .022, .2, Y0); blades(W, TX+.60, SZ-.12, 7, .34, .12, '#2f8a5c', '#a4dc6c', .022, .2, Y0); [W.add([ell((TX+q, Y0+.08, SZ+.12+.05*k), .07, .045, .06)], '#d4c8b0', 'stone', res=.4) for k, q in enumerate((-.32, .42, -.62))]; W.block(TX, (Z0+Z1)/2, HW+.05, .42)
W.sign('Dưới ao có ai?', (TX, 1.16, Z0-.05), 1.2, .24, bg=BL, edge='#2a5c7c') if 0 else None
W.house(-8.2, -17.2, w=3.2, d=2.0, wh=1.45, rh=2.5, axis='x', wall=('plaster', '#ffeab8'), roof=('curvedtile', '#d8785a'), corner=CR, oh=.35, ridge='#a85a48'); W.door(-8.2, -17.2, .6, 1.15, '#3f93a8'); bam(W, -5.9, -1.9, 1.0, 5); bam(W, 6.4, -2.2, 1.0, 5)
# ── c · sân lá sen khổng lồ, chiếc quạt giấy làm phông
W.zone('c'); W.water(-3.4, 3.4, -5.4, -1.35, y=WY, shore=.5)
n = 48; R0 = 1.95; CZ = -2.05; rg = [(0, 0), (.35, .02), (.7, .045), (.93, .05), (1, .12)]; V_ = [(0, .03, CZ)]+[(math.cos(PI2*i/n)*R0*k, .03+h+(.022*math.sin(i*PI2/n*7) if k == 1 else 0), CZ+math.sin(PI2*i/n)*R0*k*.72) for k, h in rg[1:] for i in range(n)]
F_ = [(0, 1+(i+1) % n, 1+i) for i in range(n)]+[(1+n*j+i, 1+n*j+(i+1) % n, 1+n*(j+1)+(i+1) % n, 1+n*(j+1)+i) for j in range(3) for i in range(n)]
W.mesh(V_, F_, lambda P, m: (lambda d, a: mix(mix(mix('#e8f4a8', '#4fae80', ss(d, .02, .5)), '#a8e090', ss(d, .75, 1.0)), '#e4f6b8', ss(np.abs(((a*24/PI2) % 1)-.5), .30, .5)*ss(d, .05, .2)*.55))(np.hypot((P[:, 0]-W.x0)/R0, (P[:, 2]-CZ)/(R0*.72)), np.arctan2((P[:, 2]-CZ)/.72, P[:, 0]-W.x0)), 'trim', flip_to=(0, 1, 0), smooth_=True)
W.add([cyl((0, -.25, CZ), (0, .02, CZ), .55, .85, n=24)], '#5cae60', 'trim', res=.6); W.block(0, CZ, R0-.1, 1.30); W.mark('be2', 0, .08, CZ)
# quạt giấy: nan tre và giấy gấp nếp màu nước ao
QC = (0, .12, -3.95); a0, a1 = math.radians(7), math.radians(173); nf = 40; r0, r1 = .80, 2.62; V_ = []; rs_ = np.linspace(r0, r1, 9)
for i in range(nf+1): a = a0+(a1-a0)*i/nf; V_ += [(QC[0]+math.cos(a)*r, QC[1]+math.sin(a)*r, QC[2]+(.045 if i % 2 else -.045)*(r/r1)) for r in rs_]
def giay(P, m):
    x, y = P[:, 0]-W.x0, P[:, 1]-QC[1]; r = np.hypot(x, y); a = np.arctan2(y, x); c = mix('#d8f2ec', '#a4dcdc', ss(r, .9, 2.5)); c = mix(c, '#ffffff', ss(np.sin(r*13+np.sin(a*9)*.7), .75, 1)*.35); return mix(c, '#2f8f9c', ss(r, 2.42, 2.44))
W.mesh(V_, [(9*i+j, 9*i+j+1, 9*i+10+j, 9*i+9+j) for i in range(nf) for j in range(8)], giay, 'trim', flip_to=(0, 0, 1), bake=False)
for i in range(0, nf+1, 4): a = a0+(a1-a0)*i/nf; W.add([rod((QC[0]+math.cos(a)*.05, QC[1]+math.sin(a)*.05, QC[2]+.05), (QC[0]+math.cos(a)*(r1+.02), QC[1]+math.sin(a)*(r1+.02), QC[2]+.07), .022 if i in (0, nf) else .013, m=5)], '#c08a4c', 'wood', res=.4, bake=False)
W.add(rods([(QC[0]+math.cos(a)*(r1+.01), QC[1]+math.sin(a)*(r1+.01), QC[2]+.02) for a in np.linspace(a0, a1, 40)], .030, m=5), '#c08a4c', 'wood', res=.4, bake=False); W.ball((0, QC[1]+.02, QC[2]+.10), .10, YE)
for s in (-1, 1): tre((s*2.45, -.5, -3.98), (s*2.45, .75, -3.98), .05)
# sen khổng lồ hai bên, đường viền sen, bụi
hoa(-3.05, 1.35, -2.75, .46, 1.0, -.2); hoa(3.10, 1.50, -2.85, .50, .9, -.2); la(-3.75, .95, -2.35, .72, 16, 40, -.2); la(3.85, 1.0, -2.45, .75, 16, 150, -.2); la(-2.65, .55, -3.3, .5, 14, 0, -.2); la(2.65, .6, -3.4, .5, 14, 180, -.2); nu(-4.35, 1.0, -2.9, .26, -.2); nu(4.55, 1.15, -3.0, .28, -.2)
bui(-4.9, -4.9, 1.4, 8, .2, .8, 2); bui(4.9, -4.9, 1.4, 8, .2, .8, 2)
W.sign('Soi kỹ rồi hãy kể', (4.35, .92, -.85), 1.35, .34, bg=TE, edge='#22626e', post=True); W.mark('nhom', -2.85, .0, -.55); W.mark('bang', -1.02, .30, -.80)
for x, z, s in ((-5.6, -2.0, 1.0), (5.9, -2.1, 1.0)): W.tree(x, z, s, 'banana')
W.lamp(-4.55, -1.0, 1.6, BL); lu(5.75, -1.5, 1.0); dacum(W, -5.2, -.95, .4); duongxi(W, 5.7, -.8, .5)
# ── chung
W.zone('all', 0)
for x, z in ((-19.4, -4.0), (-6.7, -4.1), (6.7, -3.9), (19.4, -3.9)): palm(W, x, z, 1.15)
for x in (-6.75, 6.6): lato(W, x, -1.5, .8); duongxi(W, x+.5, -.6, .5)
W.orchard(n=8); forest_dry(W, .7, zmin=-19); W.mountains('soft')
os.environ.get('LIST') and report(); W.finish(bake='nobake' not in sys.argv)
