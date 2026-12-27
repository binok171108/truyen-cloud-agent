# Chương 22 · Chậm mà chắc.  a: gian đồ chơi gỗ trong siêu thị, kệ tròn, tàu gỗ chạy trên ray treo, thảm tròn (x -12) · b: góc dò bài, cột bút chì, mái quyển vở, bảng xanh (x 0) · c: khu vườn dưới vòm kính, ao súng, cầu gỗ, cọ (x 12)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from sachworld import gia_sach
W = World('/home/user/book/ch22', zones=dict(a=-12, b=0, c=12), theme='city', seed=227, path='tiles', theme_over=dict(leaf=['#358a70', '#5cb070', '#98cc68', '#cce888'], flowers=dict(pink=1.2, butter=1.1, blue=.8, daisy=.8)))
track(W); small(W, 1.0)
CR, BL, TE, CO, YE, GO, GR, PU = '#fffaf0', '#2f7f9c', '#3f9490', '#ec6c56', '#f6bc3c', '#e4b07c', '#62b884', '#a88ad4'
MAU = (CO, '#4f9ac4', '#f6c44c', GR, PU, '#f49ab4', '#f08a3c')
# ── dụng cụ nhẹ
def ong(pts, r, c, prof='trim', kin=False, bake=False, m=4):      # thanh cong nhẹ
    Q = [np.array(p, float) for p in pts]; n = len(Q); V_, F_ = [], []
    for i in range(n):
        t = (Q[(i+1) % n]-Q[i-1]) if kin else Q[min(n-1, i+1)]-Q[max(0, i-1)]; t = t/np.linalg.norm(t); u = np.cross(t, (0,0,1)) if abs(t[2]) < .9 else np.cross(t, (0,1,0)); u /= np.linalg.norm(u); v = np.cross(t, u); V_ += [tuple(Q[i]+r*(math.cos(2*math.pi*(k+.5)/m)*u+math.sin(2*math.pi*(k+.5)/m)*v)) for k in range(m)]
    for i in range(n if kin else n-1):
        j = (i+1) % n; F_ += [(i*m+k, i*m+(k+1)%m, j*m+(k+1)%m, j*m+k) for k in range(m)]
    if not kin: F_ += [tuple(range(m))[::-1], tuple((n-1)*m+k for k in range(m))]
    W.mesh(V_, F_, c, prof, smooth_=m > 4, bake=bake)
def vong(c, R_, r, col, axis='y', n=24, prof='trim'): ong([(c[0]+R_*math.cos(a), c[1]+(R_*math.sin(a) if axis == 'z' else 0), c[2]+(0 if axis == 'z' else R_*math.sin(a))) for a in np.linspace(0, 2*math.pi, n, endpoint=False)], r, col, prof, kin=True)
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#6cc054', y=None, dark='#3f9454'):      # chậu cây nhẹ
    q = y; y = W._floor(x, z) if y is None else y; W.add([cyl((x,y,z), (x,y+h*.88,z), r*.66, r*.98, n=10), cyl((x,y+h*.84,z), (x,y+h,z), r*1.12, n=10)], col, res=.3)
    W.add([ell((x+math.cos(a)*r*.5, y+h+r*(.50+.3*(k%2)), z+math.sin(a)*r*.5), r*.70) for k, a in enumerate((.5,2.1,3.7,5.2))], lambda P, n: mix(dark, plant, ss(n[:,1], -.3, .8)), 'foliage', res=.14, bake=False)
    if fl: bloom(W, [(x+math.cos(a)*r*.85, y+h+r*(.85+.5*(k%3)/2), z+r*(.55+.35*math.sin(a))) for k, a in enumerate(np.linspace(.2, 3.0, 7))], max(.034, r*.24), fl)
    if q is None: W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def shr(W, x, z, s=.4, fl=None, c=('#3f9454', '#a8dc62'), y=None):
    y = W.h(W.x0+x, z) if y is None else y; W.add([ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s) for k in range(3)], lambda P, n: mix(c[0], c[1], ss(n[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.42)
    if fl: bloom(W, [(x+math.cos(a)*s*(.55+.3*(k%2)), y+(.52+.42*math.sin(a))*s, z+.46*s) for k, a in enumerate(np.linspace(.2, 2.9, 8))], .13*s, fl)
def cuaso(cx, cy, z, w, h, cua=None):
    hb((cx,cy,z+.03), (w+.16,h+.16,.06), CR, 'trim'); hb((cx,cy,z+.064), (w,h,.01), grad('#8cc8ea', '#e0f4fc', cy-h/2, cy+h/2), 'trim'); hb((cx,cy,z+.075), (.04,h,.02), CR, 'trim'); hb((cx,cy+.05,z+.075), (w,.04,.02), CR, 'trim')
    if cua: [hb((cx+s*(w/2+.17),cy,z+.04), (.24,h+.1,.05), cua, 'trim') for s in (-1,1)]
def nhapho(x, z, w, wh, c, mai, cua, cot=2):
    W.house(x, z, w=w, d=2.2, wh=wh, rh=wh+1.0, axis='x', wall=('plaster', c), roof=('tiles', mai), ridge='#c0645a')
    for j in range(2 if wh > 2.4 else 1):
        for i in range(cot): cuaso(x-w/2+w*(i+.5)/cot, .95+1.4*j, z, .62, .78, cua)
def hb(c, s, col, prof='prop', tex=None, rot=(0,0,0), r=0, bake=False):      # hộp nhẹ: chỉ mặt trước, trên, hai bên
    if not isinstance(col, str): return W.box(c, s, col, prof)
    a = math.radians(rot[1]); ca, sa = math.cos(a), math.sin(a); w, h, d = (q/2 for q in s); f = lambda x, y, z: (c[0]+x*ca+z*sa, c[1]+y, c[2]-x*sa+z*ca)
    Q = [[(-w,-h,d),(w,-h,d),(w,h,d),(-w,h,d)], [(-w,h,d),(w,h,d),(w,h,-d),(-w,h,-d)], [(w,-h,d),(w,-h,-d),(w,h,-d),(w,h,d)], [(-w,-h,-d),(-w,-h,d),(-w,h,d),(-w,h,-d)]]
    W.mesh([f(*v) for q in Q for v in q], [tuple(range(i*4,i*4+4)) for i in range(4)], col, prof, bake=bake)
# ── đồ chơi gỗ nhỏ, đặt đáy ở (x, y, z)
def d_vong(x, y, z, s=1.0, k=0): W.cyl((x,y,z), .11*s, .03*s, GO, res=.3); [W.add([cyl((x,y+(.036+.055*i)*s,z), (x,y+(.084+.055*i)*s,z), (.108-.017*i)*s, n=12)], MAU[(i+k)%6]) for i in range(4)]; W.add([ball((x,y+.29*s,z), .036*s)], YE, res=.3)
def d_xe(x, y, z, s=1.0, k=0): c = MAU[k%7]; hb((x,y+.085*s,z), (.28*s,.075*s,.13*s), c); hb((x-.01*s,y+.155*s,z), (.15*s,.07*s,.11*s), CR); W.add([cyl((x+q*.085*s,y+.045*s,z+.065*s), (x+q*.085*s,y+.045*s,z+.085*s), .045*s, n=10) for q in (-1,1)], '#7a5a50', res=.4)
def d_vit(x, y, z, s=1.0, k=0): W.add([ell((x,y+.125*s,z), .105*s,.070*s,.060*s), ball((x+.075*s,y+.215*s,z), .055*s)], (YE,'#f49ab4','#8cd0e0')[k%3], res=.26); W.add([ell((x+.140*s,y+.210*s,z), .034*s,.014*s,.024*s)], '#f08a3c', res=.3); W.add([cyl((x+q*.065*s,y+.035*s,z+.05*s), (x+q*.065*s,y+.035*s,z+.07*s), .035*s, n=9) for q in (-1,1)], CO, res=.4); dots(W, [(x+.095*s,y+.228*s,z+.054*s)], .010*s, '#3a3444')
def d_nha(x, y, z, s=1.0, k=0): c = MAU[(k+2)%7]; hb((x,y+.085*s,z), (.20*s,.17*s,.13*s), c); W.add([extr([(-.14*s,0), (.14*s,0), (0,.13*s)], .15*s, (x,y+.17*s,z))], MAU[k%7]); hb((x,y+.055*s,z+.068*s), (.05*s,.10*s,.01), CR)
def d_khoi(x, y, z, s=1.0, k=0): [hb((x+dx*s,y+dy*s,z), (.10*s,.10*s,.10*s), MAU[(k+i)%7], rot=(0,(i*7)%11-5,0)) for i, (dx, dy) in enumerate(((-.115,.05), (0,.05), (.115,.05), (-.058,.15), (.058,.15), (0,.25)))]
def d_bup(x, y, z, s=1.0, k=0): c = MAU[k%7]; W.add([ell((x,y+.095*s,z), .098*s,.095*s,.090*s)], c, res=.30); W.add([ball((x,y+.225*s,z), .072*s)], '#ffe2c4', res=.28); W.add([ell((x,y+.262*s,z-.008*s), .080*s,.055*s,.078*s)], MAU[(k+3)%7], res=.24); dots(W, [(x+q*.026*s,y+.222*s,z+.072*s) for q in (-1,1)], .010*s, '#3a3444'); W.add([extr(star(.034*s,.015*s), .008, (x,y+.10*s,z+.092*s))], YE)      # búp bê lật đật
def d_quay(x, y, z, s=1.0, k=0): W.add(lathe([(0,0), (.02*s,.02*s), (.105*s,.115*s), (.095*s,.145*s), (.02*s,.165*s), (.014*s,.235*s), (0,.24*s)], (x,y,z)), lambda P, n: mix(MAU[k%7], CR, (np.sin((P[:,1]-y)*105/s) > .3)*.9), res=.4)
def d_huou(x, y, z, s=1.0, k=0): W.add([ell((x,y+.19*s,z), .105*s,.060*s,.045*s), cap((x+.075*s,y+.20*s,z), (x+.125*s,y+.40*s,z), .028*s, .022*s), ell((x+.155*s,y+.415*s,z), .050*s,.028*s,.026*s)], '#f8c860', res=.22); [hb((x+q*.074*s,y+.08*s,z), (.032*s,.16*s,.06*s), '#f0b850') for q in (-1,1)]; dots(W, [(x+(-.06+.045*i)*s, y+(.18+.03*(i%2))*s, z+.046*s) for i in range(4)]+[(x+(.09+.012*i)*s, y+(.26+.05*i)*s, z+.028*s) for i in range(3)], .013*s, '#c87a4c')
def d_voi(x, y, z, s=1.0, k=0): c = ('#6fb4d0','#f49ab4')[k%2]; W.add([ell((x,y+.15*s,z), .115*s,.085*s,.070*s), ball((x+.115*s,y+.205*s,z), .066*s)]+[cap((x+.170*s,y+.20*s,z), (x+.205*s,y+.10*s,z), .022*s,.015*s)], c, res=.25); W.add([ell((x+.085*s,y+.205*s,z+.060*s), .044*s,.050*s,.012*s)], CR, res=.3); dots(W, [(x+.142*s,y+.225*s,z+.056*s)], .010*s, '#3a3444'); [hb((x+q*.065*s,y+.05*s,z+.01*s), (.052*s,.10*s,.09*s), c) for q in (-1,1)]
def d_dan(x, y, z, s=1.0, k=0): hb((x,y+.025*s,z), (.38*s,.03*s,.05*s), GO); [hb((x+(-.155+.062*i)*s,y+.055*s,z), (.048*s,.02*s,(.21-.02*i)*s), MAU[i%7]) for i in range(6)]
def d_tinh(x, y, z, s=1.0, k=0): [hb((x+q*.13*s,y+.16*s,z), (.026*s,.32*s,.03*s), GO) for q in (-1,1)]; [hb((x,y+(.09+.085*i)*s,z-.01), (.26*s,.010*s,.008*s), GO) for i in range(3)]; hb((x,y+.325*s,z), (.31*s,.028*s,.04*s), GO); [dots(W, [(x+(-.095+.045*j+.055*(j > i+1))*s,y+(.09+.085*i)*s,z) for j in range(4)], .026*s, MAU[(i+k)%7]) for i in range(3)]
def d_cv(x, y, z, s=1.0, k=0):      # cầu vồng gỗ xếp lồng
    for i, c in enumerate((CO, '#f08a3c', YE, GR, '#4f9ac4')):
        a = (.20-.034*i)*s; b = a-.030*s; n = 7; T = np.linspace(0, math.pi, n); W.add([extr([(a*math.cos(t), a*math.sin(t)) for t in T]+[(b*math.cos(t), b*math.sin(t)) for t in T[::-1]], .09*s, (x,y,z))], c)
DO = [d_vong, d_xe, d_khoi, d_vit, d_nha, d_bup, d_huou, d_quay, d_voi, d_cv, d_tinh, d_dan]
def kegia(x0, x1, y0, rows, rh, z, d, back, col=GO, seq=(), n=4, s=1.0):      # kệ gỗ bày đồ chơi, z = mặt trước
    xm, w, h = (x0+x1)/2, x1-x0, rows*rh+.04; W.box((xm,y0+h/2,z-d+.01), (w,h,.02), back)
    for x in (x0, x1): W.box((x,y0+h/2,z-d/2), (.06,h,d), col, 'wood')
    for k in range(rows+1): W.box((xm,y0+.02+k*rh,z-d/2), (w,.04,d), col, 'wood')
    for r in range(rows):
        hb((xm,y0+.02+r*rh,z+.006), (w-.06,.046,.012), MAU[(r+int(x0*3))%4], 'trim')
        for i in range(n): f, k = seq[(r*n+i)%len(seq)]; f(x0+.06+(w-.12)*(i+.5)/n, y0+.04+r*rh, z-d*.42, s, k+r)
def cotkhoi(x, z, H=2.62, r=.13):      # cột ghép từ khối gỗ đồ chơi: trụ, vuông, cầu
    y, i = 0, 0
    while y < H-.05:
        h = (.34,.24,.28,.20)[i%4]; h = min(h, H-y); c = MAU[(i*3+int(abs(x)))%7]
        if i % 4 == 1: W.box((x,y+h/2,z), (r*2.1,h,r*2.1), c, 'trim')
        elif i % 4 == 2: W.add([ell((x,y+h/2,z), r*1.12,h/2+.01,r*1.12)], c, 'trim', res=.4)
        else: W.add([cyl((x,y,z), (x,y+h,z), r, n=14)], c, 'trim')
        y += h; i += 1
    W.block(x, z, r*1.1)
def tham(x, z, y, R_, cs, n=40):      # thảm tròn, vòng màu đồng tâm; cs = [(bán kính ngoài theo tỉ lệ, màu)…]
    r0 = 0; T = np.linspace(0, 2*math.pi, n, endpoint=False)
    for q, c in cs:
        r1 = q*R_; V_ = [(x+r0*math.cos(a), y, z+r0*math.sin(a)) for a in T]+[(x+r1*math.cos(a), y, z+r1*math.sin(a)) for a in T]; W.mesh(V_, [(i, (i+1)%n, n+(i+1)%n, n+i) for i in range(n)] if r0 else [tuple(n+i for i in range(n))], c, 'prop', flip_to=(0,1,0)); r0 = r1
    W.mesh([(x+R_*math.cos(a), y, z+R_*math.sin(a)) for a in T]+[(x+(R_+.012)*math.cos(a), y-.014, z+(R_+.012)*math.sin(a)) for a in T], [(i, (i+1)%n, n+(i+1)%n, n+i) for i in range(n)], cs[-1][1], 'prop', flip_to=(0,1,0))
def dentron(x, y, z, top, c): W.add([cap((x,y+.12,z), (x,top,z), .008)], CR, res=.25); W.add(lathe([(.16,0), (.13,.09), (.04,.15), (0,.155)], (x,y,z)), c, 'trim', res=.4); W.add([ball((x,y+.005,z), .068)], '#ffe8b4', 'glow', res=.3, bake=False)
# ═════ a · gian đồ chơi gỗ trong siêu thị
W.zone('a')
ZF, ZB, XW, HW = -.12, -4.05, 4.15, 2.50
W.mesh([(-XW-.05,.03,ZF), (XW+.05,.03,ZF), (XW+.05,.03,ZB), (-XW-.05,.03,ZB)], [(0,1,2,3)], '#fbf0dc', 'stone', 'floortile', flip_to=(0,1,0)); W.box((0,.01,ZF+.03), (2*XW+.2,.07,.08), '#d8c4b0', 'stone'); W.deck(-XW, XW, ZB, ZF, .03); W.clear(-XW-.1, XW+.1, ZB-.2, ZF+.1)
W.box((0,HW/2,ZB-.06), (2*XW,HW,.12), '#fff0cc', 'architecture', 'plaster'); W.block(0, ZB, XW, .12); W.box((0,HW+.05,ZB+.03), (2*XW+.3,.14,.28), CR, 'trim'); W.box((0,HW-.09,ZB+.03), (2*XW,.09,.10), CO, 'trim')
W.add([extr([(-1.62,0), (-1.62,.52)]+[(-1.62*math.cos(a), .52+.62*math.sin(a)) for a in np.linspace(.1,math.pi-.1,15)]+[(1.62,.52), (1.62,0)], .10, (0,HW+.10,ZB+.06))], BL, 'trim', res=.7); W.sign('Siêu Thị', (0, HW+.92, ZB+.16), 1.45, .34, bg='#ec6c56', edge='#f6bc3c'); W.sign('Đồ Chơi Gỗ', (0, HW+.535, ZB+.16), 1.9, .30, bg='#fff2d4', fg='#c8583c', edge='#f6bc3c')
d_khoi(1.98, HW+.12, ZB+.06, 1.15, 1); d_voi(-2.08, HW+.12, ZB+.06, 1.3, 0); d_huou(2.75, HW+.12, ZB+.06, 1.25, 0); d_cv(-3.0, HW+.12, ZB+.06, 1.5, 0)
# ba gian kệ lớn
kegia(-3.10, -1.12, .10, 3, .60, ZB+.42, .34, '#8ccfd0', seq=((d_vit,0),(d_xe,0),(d_cv,0),(d_bup,1),(d_tinh,0),(d_khoi,2),(d_vong,0),(d_nha,1)), n=4, s=1.25)
kegia(-1.00, 1.00, .10, 3, .60, ZB+.42, .34, '#ffc9a8', seq=((d_huou,0),(d_nha,0),(d_quay,3),(d_voi,0),(d_vong,1),(d_dan,0),(d_bup,3),(d_xe,2)), n=4, s=1.25)
kegia(1.12, 3.10, .10, 3, .60, ZB+.42, .34, '#a8d8a8', seq=((d_xe,1),(d_vong,2),(d_bup,5),(d_cv,0),(d_khoi,0),(d_voi,1),(d_nha,4),(d_vit,1)), n=4, s=1.25)
W.block(0, ZB+.25, 3.15, .20)
for x, c in ((-2.11,'#3b8db6'), (0,CO), (2.11,TE)): W.add([extr([(-.99,.10)]+[p for k in range(6) for p in ((-.99+.33*k,0), (-.99+.33*k+.08,-.085), (-.99+.33*k+.165,-.11), (-.99+.33*k+.25,-.085))]+[(.99,0), (.99,.10)], .025, (x,2.05,ZB+.46))], c, 'trim', res=.4)
# vách hai bên: cửa sổ lớn, thấp dần
for s in (-1, 1): W.box((s*XW,.45,ZB+.85), (.12,.90,1.7), '#bfe4e0', 'architecture', 'plaster'); W.box((s*XW,.92,ZB+.85), (.20,.07,1.75), CR, 'trim'); W.block(s*XW, ZB+.85, .12, .9); [W.box((s*XW,1.7,ZB+q), (.06,1.55,.06), CR, 'trim') for q in (.05,.85,1.66)]; W.box((s*XW,2.44,ZB+.85), (.08,.08,1.7), CR, 'trim')
# khung trần: hai thanh dọc đỡ đường ray, bốn cột ghép khối
for s in (-1, 1): cotkhoi(s*(XW-.10), -1.50, 3.13); W.add([cap((s*(XW-.10),3.17,-1.50), (s*(XW-.10),2.60,-3.0), .055)], GO, 'wood', res=.4)
W.box((0,3.20,-1.50), (2*XW,.11,.13), CR, 'trim'); W.box((0,2.60,-3.0), (2*XW,.09,.11), GO, 'trim')
TX, TY, TZ = .05, 1.98, -2.36      # tàu treo
for r in (1.07, 1.23): vong((TX,TY,TZ), r, .015, '#b8846a', n=36)
for k in range(28): a = 2*math.pi*k/28; W.box((TX+1.15*math.sin(a),TY-.012,TZ+1.15*math.cos(a)), (.045,.022,.27), '#d8a070', rot=(0,math.degrees(a),0), r=0)
for a in (.90, 2.10, 4.18, 5.383): f_ = math.cos(a) > 0; W.add([cap((TX+1.27*math.sin(a),TY-.01,TZ+1.27*math.cos(a)), (TX+1.27*math.sin(a),3.17 if f_ else 2.58,-1.50 if f_ else -3.0), .009)], YE, res=.25)
for a in (.90, 2.10, 4.18, 5.383): W.add([cap((TX+1.04*math.sin(a),TY-.028,TZ+1.04*math.cos(a)), (TX+1.28*math.sin(a),TY-.028,TZ+1.28*math.cos(a)), .010)], YE, res=.25)
W.mark('ray', TX, TY+.004, TZ)
W.bunting((-XW+.2,3.13,-1.42), (-1.5,3.13,-1.42), 7, .24); W.bunting((1.5,3.13,-1.42), (XW-.2,3.13,-1.42), 7, .24)
# thảm tròn lớn, bục xếp tháp
RX, RZ = .10, -1.44
tham(RX, RZ, .044, 1.36, ((.36,'#fff0d8'), (.50,'#f6c860'), (.72,'#fff0d8'), (.80,'#f0887c'), (.93,'#fff0d8'), (1.0,'#4fa0b4'))); [W.add([extr(star(.075,.036), .006, (0,0,0), (-90,0,0))], (CO,'#4fa0b4')[k%2], at=(RX+.83*math.cos(a),.048,RZ+.83*math.sin(a))) for k, a in enumerate(np.arange(.26,6.2,.5236))]; W.clear(RX-1.4, RX+1.4, RZ-1.4, 0)
BX, BZ = .10, -1.42
W.cyl((BX,.044,BZ), .37, .05, TE, prof='wood', res=.9); W.cyl((BX,.094,BZ), .335, .05, '#f6d09c', prof='wood', res=.9); W.block(BX, BZ, .36); W.mark('buc', BX, .144, BZ)
# tháp nhỏ Mây đã xếp chậm, trên ghế đẩu
MX, MZ = 2.18, -1.46; stool(W, MX, MZ, TE, .30, leg='#b8845c'); W.clear(MX-.2, MX+.2, MZ-.2, MZ+.2); y = .33
for w, h, c in ((.235,.075,'#f49ab4'), (.19,.07,'#4f9ac4'), (.145,.07,YE), (.10,.065,GR)): W.box((MX,y+h/2,MZ), (w,h-.003,w*.85), c); y += h
W.add([ball((MX,y+.032,MZ), .036)], CO, res=.4); W.mark('thapmay', MX, .33, MZ)
# kệ tròn ba tầng hai bên
def ketron(x, z, c, k0=0, s=1.0):
    for j, (r, y) in enumerate(((.60,.05), (.46,.52), (.30,.96))):
        W.cyl((x,y,z), r*s, .06, c if j % 2 == 0 else CR, prof='wood', res=.7); W.cyl((x,y+.055,z), r*s*.97, .012, GO, prof='wood', res=.7); n = (7,5,3)[j]
        for i in range(n):
            if j == 2 and i == 1: continue
            a = -1.35+2.7*i/(n-1); f, k = ((d_xe,k0), (d_vong,k0+1), (d_bup,k0+2), (d_vit,k0), (d_khoi,k0+1), (d_quay,k0+4), (d_nha,k0+3))[(i+j*3+k0)%7]; f(x+math.sin(a)*r*s*.74, y+.067, z+math.cos(a)*r*s*.74, .95, k)
    W.cyl((x,.06,z), .10*s, 1.10, c, prof='wood', res=.5); W.add([extr(star(.17,.08), .05, (x,1.36,z))], YE, 'trim'); W.cyl((x,1.1,z), .02, .12, CR); W.cyl((x,0,z), .50*s, .06, c, prof='wood', res=.6); W.block(x, z, .60*s); W.clear(x-.6, x+.6, z-.6, z+.6)
ketron(-2.62, -2.10, BL, 0); ketron(3.10, -2.35, CO, 3)
# ngựa gỗ bập bênh
NX, NZ = -3.28, -.78
W.add([cap((NX-.34+.17*i, .055+.10*((i-2)/2)**2, NZ+q*.11), (NX-.17+.17*i, .055+.10*((i-1)/2)**2, NZ+q*.11), .022) for i in range(4) for q in (-1,1)]+[cap((NX+u*.16,.33,NZ+q*.06), (NX+u*.20,.085,NZ+q*.11), .024) for u in (-1,1) for q in (-1,1)], BL, res=.36); W.add([ell((NX,.39,NZ), .225,.105,.095), cap((NX+.15,.43,NZ), (NX+.25,.62,NZ), .066,.052), ell((NX+.31,.63,NZ), .095,.055,.050,(0,0,-22))], '#f6d09c', res=.55); W.add([ell((NX+.21-.035*i,.71-.055*i,NZ), .042,.038,.030) for i in range(4)]+[ell((NX-.23,.40,NZ), .05,.10,.03,(0,0,-24))], CO, res=.36); W.box((NX-.01,.495,NZ), (.20,.03,.18), TE); W.add([ball((NX+.335,.655,NZ+.044), .012)], '#3a3444', res=.2); W.add([cap((NX+.24,.60,NZ-.10), (NX+.24,.60,NZ+.10), .014)], YE, res=.3); W.block(NX, NZ, .38, .16)
# xe đẩy siêu thị, chồng giỏ
def xeday(x, z, c):
    W.add([cap((x-.30,.34,z+q*.17), (x+.26,.34,z+q*.17), .012) for q in (-1,1)]+[cap((x-.36,.66,z+q*.20), (x+.30,.62,z+q*.20), .015) for q in (-1,1)]+[cap((x-.30+.112*i,.34,z+.17), (x-.36+.132*i,.65,z+.20), .009) for i in range(6)]+[cap((x-.34,.50,z+.187), (x+.28,.48,z+.187), .009)]+[cap((x+u,.34,z+v*.17), (x+u,.62,z+v*.20), .012) for u, v in ((-.31,-1),(.27,-1))]+[cap((x+.28,.62,z-.20), (x+.28,.62,z+.20), .014), cap((x+.28,.34,z-.17), (x+.28,.34,z+.17), .012), cap((x-.30,.34,z-.17), (x-.30,.34,z+.17), .012), cap((x-.24,.34,z+.15), (x-.27,.09,z+.15), .015), cap((x+.22,.34,z+.15), (x+.25,.09,z+.15), .015), cap((x-.24,.34,z-.15), (x-.27,.09,z-.15), .015), cap((x+.22,.34,z-.15), (x+.25,.09,z-.15), .015), cap((x-.28,.16,z+.15), (x+.26,.16,z+.15), .012)], '#8fa8bc', res=.22); W.box((x,.335,z), (.56,.012,.33), '#a8c0d0'); W.add([cap((x-.42,.74,z-.21), (x-.42,.74,z+.21), .024)], c, res=.4); W.add([cap((x-.36,.66,z+q*.20), (x-.42,.74,z+q*.20), .014) for q in (-1,1)], '#8fa8bc', res=.25); W.add([cyl((x+u,.045,z+v-.012), (x+u,.045,z+v+.012), .045, n=10) for u in (-.27,.25) for v in (-.15,.15)], '#5c6d86', res=.4)
    hb((x-.12,.45,z), (.20,.20,.20), YE); hb((x+.11,.43,z-.02), (.18,.16,.22), CO); W.add([ball((x-.02,.61,z+.02), .075)], GR, res=.4); W.block(x, z, .42, .24); W.clear(x-.45, x+.4, z-.25, z+.25)
xeday(3.42, -.86, CO)
for i in range(4): W.add(lathe([(.17,0), (.21,.12), (.195,.12), (.16,.02)], (-1.62,.03+.045*i,-3.02+.0)), (CO, '#4f9ac4')[i%2], res=.5) if 0 else None
# quầy trái cây ngoài hành lang (bên trái) và tủ hoa (bên phải)
for j in range(3):
    x, y, z = -5.35, .22+.24*j, -1.75-.34*j; W.box((x,y/2,z), (1.6,y,.34), ('#58a878','#4a9870','#3f8a68')[j], 'wood')
    for i in range(3): hb((x-.53+.53*i,y+.05,z), (.48,.10,.30), GO, 'wood'); W.add([ball((x-.53+.53*i+dx*.12,y+.12+.05*(dy == 0),z+dy*.08), .068) for dx, dy in ((-1,.8),(1,.8),(0,0))], ('#f08a3c','#e8604c','#a8d05c','#f6c83c','#c070c0','#f49a6c','#e8604c','#f6c83c','#8cc860')[i+j*3], res=.32)
W.block(-5.35, -2.1, .85, .52); W.clear(-6.2, -4.5, -2.7, -1.5); W.awning(-5.35, 1.95, -2.62, 1.9, .8, '#58b088', CR); [W.cyl((-5.35+s*.86,0,-2.62), .035, 1.95, CR, prof='trim') for s in (-1,1)]; W.sign('Trái Cây', (-5.35, 2.08, -2.50), .92, .24, bg='#3f9470')
nhapho(-5.6, -6.6, 3.2, 2.9, '#ffe0c0', '#e88a70', '#4a90a8'); nhapho(6.0, -6.4, 3.0, 2.8, '#d0e8e8', '#e8a070', '#e07a5c'); W.tree(-3.0, -7.2, 1.35); W.tree(2.6, -7.4, 1.4); W.tree(6.0, -4.7, 1.1); W.tree(-7.4, -3.3, 1.15)
pt(W, 4.72, -1.0, .2, .32, '#4a88a6', fl='#ffd85a'); pt(W, 5.35, -1.45, .22, .34, '#ee7a5c', fl='#fff0c0'); shr(W, 6.3, -1.1, .48, fl='#f8c0d0'); W.lamp(4.95, -2.4, 1.8, '#3f7f92')
# ═════ b · góc dò bài: cột bút chì, mái quyển vở mở, bảng xanh
W.zone('b')
FX, FZ0, FZ1 = 0, -3.45, -.35
W.mesh([(FX-2.75,.04,FZ1), (FX+2.75,.04,FZ1), (FX+2.75,.04,FZ0), (FX-2.75,.04,FZ0)], [(0,1,2,3)], '#ffe6c4', 'wood', 'deck', flip_to=(0,1,0)); W.box((FX,.015,FZ1+.03), (5.6,.08,.08), TE, 'trim'); W.deck(FX-2.75, FX+2.75, FZ0, FZ1, .04); W.clear(FX-2.8, FX+2.8, FZ0-.1, FZ1+.1)
def butchi(x, z, H, c, r=.085, y=0): W.add([cyl((x,y,z), (x,y+.13,z), r*1.08, n=9)], '#f49ab4', 'trim', bake=False); W.add([cyl((x,y+.12,z), (x,y+.21,z), r*1.12, n=9)], '#b8c8d4', 'trim', bake=False); W.add([cyl((x,y+.20,z), (x,y+H-.24,z), r, n=6)], c, 'trim', res=.5); W.add([cyl((x,y+H-.24,z), (x,y+H-.05,z), r, r*.30, n=8)], '#ffe2b8', 'trim', bake=False); W.add([cyl((x,y+H-.07,z), (x,y+H,z), r*.36, .006, n=6)], c, 'trim', bake=False)
for x, z, c in ((-2.55,-.62,CO), (2.55,-.62,'#3b8db6'), (-2.55,-3.3,YE), (2.55,-3.3,GR)): butchi(x, z, 2.72, c, .10); W.block(x, z, .13)
# mái: quyển vở mở úp, có dòng kẻ
for s in (-1, 1):
    A, B_ = (0, 2.92), (s*2.95, 2.36); n = 9; N_ = lambda q, z, dy=0: (A[0]+(B_[0]-A[0])*q, A[1]+(B_[1]-A[1])*q+dy, z)
    W.mesh([N_(0,-.30), N_(1,-.30), N_(1,-3.6), N_(0,-3.6)], [(0,1,2,3)], '#fffaf0', 'roofo', flip_to=(0,1,0)); W.mesh([N_(0,-.30,-.05), N_(1,-.30,-.05), N_(1,-3.6,-.05), N_(0,-3.6,-.05)], [(0,1,2,3)], '#ffe0b4', 'roofo', flip_to=(0,-1,0)); W.mesh([N_(0,-.30,.0), N_(1,-.30,.0), N_(1,-.30,-.05), N_(0,-.30,-.05)], [(0,1,2,3)], CO, 'trim', flip_to=(0,0,1)); W.mesh([N_(0,-.26,-.05), N_(1.02,-.26,-.05), N_(1.02,-.26,-.10), N_(0,-.26,-.10)], [(0,1,2,3)], '#3b8db6', 'trim', flip_to=(0,0,1))
    for k in range(6): z = -.7-.5*k; W.mesh([N_(.06,z,.006), N_(.96,z,.006), N_(.96,z-.03,.006), N_(.06,z-.03,.006)], [(0,1,2,3)], '#7ab8dc', 'trim', flip_to=(0,1,0), bake=False)
W.box((0,2.40,-.62), (5.3,.09,.10), GO, 'wood'); W.box((0,2.40,-3.3), (5.3,.09,.10), GO, 'wood')
W.sign('Góc Dò Bài', (0, 2.33, -.53), 1.5, .32, bg='#3f9490', edge='#f6bc3c')
# bảng xanh có hình phấn
W.box((0,1.36,-3.40), (3.1,1.36,.07), GO, 'wood'); W.box((0,1.36,-3.358), (2.92,1.18,.02), '#3f8f84', 'trim'); W.box((0,.66,-3.30), (2.9,.05,.14), GO, 'wood'); W.block(0, -3.42, 1.6, .1); W.box((0,.33,-3.44), (4.4,.62,.05), '#ffd9b0', 'architecture', 'clapboard'); [W.box((s*1.3,.34,-3.42), (.09,.70,.08), GO, 'wood') for s in (-1,1)]
PZ = -3.342; ph = lambda pts, c=CR, r=.013: W.add([cap((a[0],a[1],PZ), (b[0],b[1],PZ), r) for a, b in zip(pts, pts[1:])], c, res=.15)
y = .98
for w in (.52,.42,.33,.24,.15): ph([(-.95-w/2,y), (-.95+w/2,y), (-.95+w/2,y+.13), (-.95-w/2,y+.13), (-.95-w/2,y)], ('#fff6e2','#ffd98a','#ffb8a8','#b8e8c0','#bfe0f4')[int(w*10)%5]); y += .14
W.add([extr(star(.09,.04), .012, (-.95,y+.09,PZ))], YE)
for i in range(3): yy = 1.66-.27*i; ph([(-.28,yy), (.12+.07*(i%2),yy)], CR); ph([(.32,yy+.01), (.38,yy-.06), (.50,yy+.10)], '#ffb0a0', .017)
ph([(.86+.20*math.cos(a), 1.55+.20*math.sin(a)) for a in np.linspace(0,6.283,13)], '#ffe08a'); [ph([(.86+.26*math.cos(a), 1.55+.26*math.sin(a)), (.86+.34*math.cos(a), 1.55+.34*math.sin(a))], '#ffe08a') for a in np.arange(.2,6.3,.785)]; ph([(.70,.92), (.70,1.10), (.86,1.22), (1.02,1.10), (1.02,.92), (.70,.92)], '#bfe0f4'); ph([(1.20,.92), (1.20,1.12)], '#b8e8c0'); W.add([ell((1.20,1.20,PZ), .09,.10,.010)], '#a8dca8', res=.35)
# hai kệ thấp hai bên bảng: vở, hộp bút, quả địa cầu
for s in (-1, 1):
    x = s*2.08; W.box((x,.36,-3.12), (.78,.64,.36), (CO, '#3b8db6')[s > 0], 'wood'); W.box((x,.70,-3.12), (.86,.05,.42), GO, 'wood'); W.block(x, -3.12, .43, .22)
    for r in range(2):
        hb((x,.21+.29*r,-2.945), (.68,.235,.02), '#fff0d8')
        for i in range(8): hb((x-.29+.082*i,.195+.29*r,-2.925), (.062,.19-.02*((i+r)%3),.03), MAU[(i*2+r+(s > 0))%7])
W.books(-2.24, .725, -3.10, 5, 1.0); W.cyl((-1.86,.725,-3.08), .065, .15, TE, res=.4); [W.add([cap((-1.86+.03*q,.80,-3.08), (-1.86+.07*q,1.02-.03*abs(q),-3.08), .012)], MAU[q+2], res=.3) for q in (-1,0,1)]
W.cyl((2.14,.725,-3.10), .09, .03, GO, res=.4); W.add([cap((2.14,.74,-3.10), (2.14,.82,-3.10), .014)], GO, res=.3); W.add([ball((2.14,.97,-3.10), .165)], lambda P, n: mix('#4fa8d4', '#8ccc74', ss(nz3(P, 9), .02, .22)), res=.62); vong((2.14,.97,-3.10), .185, .010, YE, 'z', 18)
hb((-2.08,1.50,-3.28), (.72,.04,.18), GO); [pt(W, -2.30+.22*k, -3.28, .06, .09, (CO,TE,YE)[k], fl=(None,'#f49ab4',None)[k], y=1.52) for k in range(3)]; W.picture(2.08, 1.62, -3.36, .46, .40, 'star'); W.box((-2.08,1.36,-3.41), (.9,1.3,.03), '#ffe0c0', 'architecture'); W.box((2.08,1.36,-3.41), (.9,1.3,.03), '#cfe8e4', 'architecture')
# bàn dò bài: bàn thấp hình bầu dục, giá đỡ vở
DX, DZ = -.05, -1.52
W.add([ell((DX,.44,DZ), .78,.032,.37)], '#f4c48c', 'wood', res=.9); W.add([ell((DX,.418,DZ), .74,.030,.34)], TE, 'wood', res=.8); [W.cyl((DX+a*.48,.04,DZ+b*.17), .038, .38, GO, prof='wood', res=.4) for a in (-1,1) for b in (-1,1)]; W.block(DX, DZ, .76, .36)
W.box((DX,.492,DZ-.02), (.66,.045,.20), '#c88a5c', 'wood'); W.box((DX,.525,DZ+.075), (.66,.05,.025), '#a8705c', 'wood'); W.add([cap((DX+q*.24,.50,DZ-.24), (DX+q*.22,.92,DZ-.24), .016) for q in (-1,1)], '#a8705c', res=.3); W.mark('giavo', DX, .517, DZ+.045); W.mark('bando', DX, .474, DZ)
W.cyl((DX+.56,.468,DZ+.02), .055, .13, CO, res=.4); [W.add([cap((DX+.56+.02*q,.54,DZ+.02), (DX+.56+.055*q,.74-.03*abs(q),DZ+.02), .011)], (YE,GR,'#4f9ac4')[q+1], res=.3) for q in (-1,0,1)]; W.box((DX-.55,.49,DZ+.10), (.10,.045,.06), '#f49ab4', rot=(0,18,0))
tham(DX, DZ+.05, .054, 1.50, ((.30,'#fff2dc'), (.44,'#f6c860'), (.66,'#fff2dc'), (.78,'#f0887c'), (.92,'#fff2dc'), (1.0,'#4fa8b4')))
# hàng rào sáp màu, đèn, cây
for s in (-1, 1):
    for i in range(6): butchi(s*(3.05+.24*i), -2.2-.0*i, .74+.09*(i%2), MAU[(i*2+(s > 0))%7], .075)
    W.box((s*3.65,.36,-2.24), (1.5,.06,.04), CR, 'trim'); W.block(s*3.65, -2.2, .78, .12); W.clear(s*3.65-.8, s*3.65+.8, -2.4, -2.0)
for x, c in ((-1.45,CO), (1.45,'#3b8db6')): dentron(x, 1.95, -1.9, 2.62, c)
def gheduon(x, z, c): W.add([ell((x,.15,z), .27,.13,.25)], lambda P, n: mix(c, '#fff4e4', ss(np.sin(np.arctan2(P[:,2]-z, P[:,0]-x)*6), .6, .95)*.5), res=.4); W.block(x, z, .27)
gheduon(-2.05, -2.42, '#f49ab4'); gheduon(1.98, -2.42, YE); W.box((3.55,.21,-.92), (.42,.42,.34), '#e8b47c', 'wood'); W.books(3.44, .425, -.92, 4, .9, lying=True); W.block(3.55, -.92, .24, .2)
nhapho(-4.3, -6.9, 3.4, 2.8, '#d4e8dc', '#e08a74', '#e07a5c'); nhapho(4.5, -7.0, 3.4, 2.9, '#ffe4c4', '#5f9cb4', '#4a90a8'); 
W.tree(-5.9, -3.4, 1.25); W.tree(5.8, -3.5, 1.2); W.tree(-2.3, -5.6, 1.1); W.tree(2.4, -5.5, 1.15); pt(W, -3.35, -1.05, .2, .32, '#4a88a6', fl='#ffd85a'); pt(W, 4.35, -1.2, .2, .32, '#ee7a5c', fl='#fff0c0'); shr(W, -4.5, -1.25, .46, fl='#f8c0d0'); shr(W, 5.3, -1.4, .48, fl='#fff0b0'); W.lamp(-4.9, -2.5, 1.9, '#3f7f92')
# ═════ c · khu vườn dưới vòm kính
W.zone('c'); GX = 1.05; CX, R0 = .65, 4.25
W.mesh([(CX-R0,.03,ZF), (CX+R0,.03,ZF), (CX+R0,.03,-4.6), (CX-R0,.03,-4.6)], [(0,1,2,3)], '#fbeedc', 'stone', 'paving', flip_to=(0,1,0)); W.clear(CX-R0-.1, CX+R0+.1, -4.7, ZF+.1); W.deck(CX-R0, CX+R0, -4.6, ZF, .03); W.box((CX,.01,ZF+.03), (2*R0+.1,.07,.08), '#d8c4b0', 'stone')
gia_sach(W, GX, -1.55, wood_=('#c08a5c', '#8a5c4c'), kieu='go')
def vom(z, r, c, n=19, Y=1.55, K=.52): ong([(CX+R0*math.cos(a), Y+R0*K*math.sin(a), z) for a in np.linspace(0,math.pi,n)], r, c); [W.box((CX+s*R0,Y/2,z), (r*2.6,Y,r*2.6), c, 'trim') for s in (-1,1)]; [W.block(CX+s*R0, z, .13) for s in (-1,1)]
for z, r, c in ((-.75,.055,BL), (-2.1,.045,CR), (-3.4,.045,CR), (-4.6,.060,BL)): vom(z, r, c)
for k in range(1, 10): a = math.pi*k/10; ong([(CX+R0*math.cos(a), 1.55+R0*.52*math.sin(a), z) for z in (-.75,-4.6)], .020, CR)
top = lambda x: 1.55+R0*.52*math.sqrt(max(0, 1-((x-CX)/R0)**2))
W.box((CX,.30,-4.6), (2*R0,.60,.18), '#8fd0c4', 'architecture', 'plaster'); W.box((CX,.62,-4.6), (2*R0+.1,.07,.30), CR, 'trim'); W.block(CX, -4.6, R0, .14)
for k in range(1, 12): x = CX-R0+2*R0*k/12; W.box((x,(.64+top(x))/2,-4.6), (.035,top(x)-.64,.04), CR, 'trim')
for y in (1.35, 2.05, 2.75): xx = R0*math.sqrt(max(0, 1-((y-1.55)/(R0*.52))**2)) if y > 1.55 else R0; W.box((CX,y,-4.6), (2*xx,.035,.04), CR, 'trim')
ong([(CX+1.1*math.cos(a), 2.05+1.1*math.sin(a), -4.58) for a in np.linspace(0,math.pi,13)], .035, YE); [ong([(CX,2.05,-4.58), (CX+1.1*math.cos(a), 2.05+1.1*math.sin(a), -4.58)], .018, YE) for a in np.linspace(.2,math.pi-.2,6)]
# bồn cây hai bên, thành xanh lơ
def bon(x0, x1, z0, z1, h, c=TE): W.box(((x0+x1)/2,h/2,(z0+z1)/2), (x1-x0,h,z1-z0), c, 'architecture', 'plaster'); W.box(((x0+x1)/2,h+.02,(z0+z1)/2), (x1-x0+.08,.05,z1-z0+.08), CR, 'trim'); W.box(((x0+x1)/2,h+.045,(z0+z1)/2), (x1-x0-.06,.03,z1-z0-.06), '#8a6a5c'); W.block((x0+x1)/2, (z0+z1)/2, (x1-x0)/2+.03, (z1-z0)/2+.03)
def lachuoi(x, y, z, s, n=6, c=('#2f8a5c','#a4dc6c'), seed=1):      # bụi lá bản to
    r = np.random.default_rng(seed); V_, F_ = [], []
    for k in range(n):
        a = 2*math.pi*k/n+r.uniform(-.25,.25); L = s*r.uniform(.8,1.15); H = s*r.uniform(1.0,1.45); w0 = .17*s; dx, dz = math.cos(a), math.sin(a)*.7; o = len(V_)
        for i in range(6): t = i/5; q = L*t**1.2; yy = y+H*math.sin(min(1.9,t*2.0)); w = w0*math.sin(math.pi*min(1,.10+t*.90))**.7*(.35 if i == 0 else 1); V_ += [(x+dx*q-dz*w,yy-.03*s,z+dz*q+dx*w), (x+dx*q,yy+.02*s,z+dz*q), (x+dx*q+dz*w,yy-.03*s,z+dz*q-dx*w)]
        for i in range(5): b = o+i*3; F_ += [(b,b+1,b+4,b+3), (b+1,b+2,b+5,b+4)]
    W._two(V_, F_, lambda P, m: mix(c[0], c[1], ss(P[:,1], y, y+1.35*s)))
bon(-3.35, -.35, -4.45, -3.45, .36); bon(1.9, 4.65, -4.45, -3.45, .36, '#4a90b0')
for x, s, k in ((-2.9,.85,1), (-1.9,.62,2), (-.8,.80,3), (2.4,.62,4), (3.3,.92,5), (4.3,.70,6)): lachuoi(x, .38, -3.95, s, 7, seed=k)
for x, c in ((-2.4,'#f49ab4'), (-1.35,'#ffd85a'), (2.85,'#f49a6c'), (3.85,'#f49ab4')): bloom(W, [(x+.16*math.cos(a), .58+.13*math.sin(a)+.05*(k%2), -3.52) for k, a in enumerate(np.linspace(0,5.8,7))], .062, c); W.add([ell((x,.48,-3.62), .24,.13,.15)], lambda P, n: mix('#3f9454', '#a8dc62', ss(n[:,1], -.3, .8)), 'foliage', res=.4, bake=False)
palm(W, -3.0, -3.0, .95); W.cyl((-3.0,.03,-3.0), .34, .30, CO, prof='trim', res=.6); palm(W, 4.05, -2.75, .90); W.cyl((4.05,.03,-2.75), .32, .30, '#4a90b0', prof='trim', res=.6); W.block(-3.0, -3.0, .36); W.block(4.05, -2.75, .34)
# ao súng có cầu gỗ nhỏ
AX, AZ = -1.55, -2.62
W.add([cyl((AX,.03,AZ), (AX,.17,AZ), .98, n=36)], '#e8dcc8', 'stone', res=1.0); W.add([cyl((AX,.172,AZ), (AX,.180,AZ), .86, n=32)], lambda P, n: mix('#4fb4cc', '#a8e4ec', ss(np.sin(P[:,0]*9+np.sin(P[:,2]*7)*1.6), .2, .95)*.7), res=1.0); W.block(AX, AZ, .98)
for i, a in enumerate(np.linspace(0, 6.283, 13, endpoint=False)): W.add([ell((AX+.92*math.cos(a),.185,AZ+.92*math.sin(a)), .185,.075,.13)], ('#f4ead8','#c8d4d4','#e0d0c0')[i%3], 'stone', res=.35)
for x, z, r in ((-.42,.28,.17), (.38,.40,.20), (.02,-.08,.15), (-.10,.56,.14), (.55,-.10,.14)): W.add([cyl((AX+x,.184,AZ+z), (AX+x,.196,AZ+z), r, n=14)], '#5cb468', res=.5)
for x, z, c in ((-.42,.28,'#f49ab4'), (.40,.38,'#fff0f4'), (.02,-.06,'#f49ab4')): bloom(W, [(AX+x,.245,AZ+z+.02)], .085, c); W.add([ball((AX+x,.235,AZ+z), .024)], YE, res=.25)
W.add([ell((AX+.10,.200,AZ+.27), .085,.014,.030,(0,28,0)), ell((AX-.30,.200,AZ-.18), .075,.014,.028,(0,-40,0))], '#f08a4c', res=.3)
# giỏ treo, dây leo, đèn, ghế, xe hoa, kệ chậu
for x, z, f in ((-2.1,-1.6,'#f49ab4'), (.2,-2.1,'#ffd85a'), (3.3,-1.9,'#f49ab4')): hangpot(W, x, top(x)-1.05, z, f, '#ee8a5c', .16, .92)
climb(W, [(CX-R0+.02,.35+.22*k,-.72) for k in range(6)]+[(CX+R0*math.cos(a), 1.6+R0*.52*math.sin(a), -.72) for a in np.linspace(math.pi,math.pi*.74,6)], .15, '#f49ab4', n=2); climb(W, [(CX+R0-.02,.35+.22*k,-.72) for k in range(6)]+[(CX+R0*math.cos(a), 1.6+R0*.52*math.sin(a), -.72) for a in np.linspace(0,math.pi*.2,5)], .15, '#ffd85a', n=2)
W.bench(-2.75, -1.12, 1.0, '#4a90b0', yaw=22) if 0 else None
pt(W, -3.05, -1.02, .22, .34, '#4a88a6', fl='#ffd85a'); pt(W, 4.35, -1.35, .22, .34, '#4a88a6', fl='#f49ab4'); pt(W, 1.75, -3.0, .18, .28, CO, fl='#fff0c0'); W.lamp(3.35, -3.05, 1.65, '#2f7088'); W.lamp(-.12, -3.28, 1.6, '#2f7088')
for x, z, c in ((-2.3,-3.1,'#8cd0e8'), (2.9,-3.2,'#ffc05c'), (.6,-3.3,'#f49ab4')):      # bướm giấy
    for q in (-1, 1): [W.mesh([(x,1.55,z), (x+q*.10,1.64,z+.03), (x+q*.11,1.54,z+.03), (x+q*.05,1.48,z+.02)], [(0,1,2,3)], c, 'trim', flip_to=(0,0,d), bake=False) for d in (1,-1)]
nhapho(-2.6, -8.0, 3.6, 2.9, '#ffe0c8', '#e88a70', '#4a90a8'); nhapho(3.6, -8.2, 3.8, 2.8, '#d8e8f0', '#e8a070', '#e07a5c', 3); W.tree(.5, -7.0, 1.25); W.tree(-5.4, -4.2, 1.2); W.tree(6.6, -4.0, 1.25); W.tree(-6.6, -6.4, 1.2); shr(W, -4.6, -1.3, .46, fl='#fff0b0'); shr(W, 5.9, -1.3, .48, fl='#f8c0d0')
W.zone('all', 0); forest_dry(W, .8, kinds=('round',)); skyline(W); W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
