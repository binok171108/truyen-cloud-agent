# Chương 3 · Trái Đất nóng như lửa.  a: bãi đá nóng bên hồ đá chảy, máy đậu trên đá (x -12) · b: chân núi lửa lớn, sông đá chảy (x 0) · c: cao nguyên hố tròn dưới trời sao băng (x 12)
# Không cỏ, không cây, không nước. Đá tím hồng, bóng lam, đá chảy cam vàng.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
from nui import *
A, B_, C = -12, 0, 12
W = World('/home/user/book/ch03', zones=dict(a=A, b=B_, c=C), theme='desert', seed=33, path=None, theme_over=dict(density=0.0, flowers={}, hill=.75, ground=['#c4929a', '#e4b4a8', '#a07c9c'], far=['#b890a8', '#dcb0b0'], leaf=['#7c6890', '#a084a4', '#c4a0b0', '#e0c0c0'], grass=['#d4a8b0', '#b890a4', '#9c7c98', '#806890'], mount=['#a89ccc', '#ccb0d0', '#f6d0c4'], edge='#ecc4b0', beach=0, waterCol=['#ff8a3c', '#ffb64c', '#f0643a', '#fff0a0']))
import kho; kho.mo(W, 1.0)
r = np.random.default_rng(33)
def da_(c0='#665888', c1='#ac90a8', c2='#f0ccbc'): return lambda P, n: mix(mix(c0, c1, ss(n[:,1]+nz3(P, 3)*.5, -.7, .6)), c2, ss(n[:,1]+nz3(P, 2.2)*.3, .55, 1.15)*.75)
DA = da_()
def tang_(x, z, s=.5, k=3, y=None, tris=420):      # cụm đá tảng bóng lam, đỉnh hồng
    y = W.h(W.x0+x, z) if y is None else y; q = [ell((0,s*.42,0), s*.95, s*.70, s*.80, (0,0,r.uniform(-10,10)))]
    for i in range(k-1): a = r.uniform(0, 6.28); q.append(ell((math.cos(a)*s*.85, s*.22, math.sin(a)*s*.55), s*r.uniform(.4,.6), s*r.uniform(.3,.45), s*r.uniform(.4,.55)))
    W.clay([(q, DA)], (x, y, z), voxel=max(.03, s*.075), tris=tris)
    if s > .34: W.block(x, z, s*.9)
def cotda(x, z, n=7, h=1.8, w=.26, seed=1):      # cột đá sáu cạnh đứng sát nhau, cao thấp như đàn ống
    q = np.random.default_rng(seed); L = []
    for i in range(n):
        a = i*2.4; d = w*1.05*math.sqrt(i); hh = h*(1-.09*i)*q.uniform(.78,1.06); px, pz = x+d*math.cos(a), z+d*math.sin(a)*.8; L.append(cyl((px,-.05,pz), (px+.03,hh,pz), w*.56, w*.54, n=6))
    W.add(L, lambda P, n: mix(mix('#54487c', '#9680ac', ss(n[:,0]*-.5+n[:,2]*.5, -.5, .7)), '#f4cebc', ss(n[:,1], .6, .9)), 'stone', smooth_=20); W.block(x, z, w*math.sqrt(n)*.95)
def nut(pts, w=.05, y=.018):      # khe nứt đỏ trên mặt đất
    V_, F_ = [], []
    for i, (x, z) in enumerate(pts):
        x0, z0 = pts[max(0,i-1)]; x1, z1 = pts[min(len(pts)-1,i+1)]; dx, dz = x1-x0, z1-z0; L = math.hypot(dx, dz) or 1; q = w*(.35 if i in (0, len(pts)-1) else 1)*r.uniform(.75,1.25); V_ += [(x-dz/L*q, y, z+dx/L*q), (x+dz/L*q, y, z-dx/L*q)]
        if i: b = 2*(i-1); F_.append((b, b+1, b+3, b+2))
    W.mesh(V_, F_, lambda P, n: mix('#ff8a3c', '#ffe07a', ss(nz3(P, 4), -.3, .5)), 'glow', bake=False, flip_to=(0,1,0))
def ngoan(x0, z0, x1, z1, n=6, amp=.22): return [(x0+(x1-x0)*t+r.uniform(-amp,amp)*(0<i<n), z0+(z1-z0)*t+r.uniform(-amp,amp)*(0<i<n)) for i, t in enumerate(np.linspace(0,1,n+1))]
def nui(x, z, s=1.0, mieng=True, n=40, day=True):      # nón núi lửa
    y0 = W.h(W.x0+x, z) if not day else 0; rows = [(rr, y) for rr, y in curve(PF, 3)]; V_, F_ = [], []
    for j, (rr, y) in enumerate(rows):
        for i in range(n): a = 2*math.pi*i/n; am = .035 if math.cos(a) > .5 else .09; k = 1+am*nz3(np.array([[math.cos(a)*3+x, y*1.3, math.sin(a)*3]]), 1.1, 5)[0]*min(1, (5-y)); V_.append((x+rr*k*math.sin(a)*s, y0+y*s, z+rr*k*math.cos(a)*s))
    m = len(rows); ry = rows[-1][1]
    for rr, y in ((.86, ry-.10), (.60, ry-.32)):
        for i in range(n): a = 2*math.pi*i/n; V_.append((x+rr*math.sin(a)*s, y0+y*s, z+rr*math.cos(a)*s))
    m += 2; F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m-1) for i in range(n)]
    W.mesh(V_, F_, lambda P, nn: mix(mix(mix('#62527e', '#9c7c9c', ss(nn[:,1]*.9+nn[:,2]*.25+nz3(P*np.array([1,.5,1]), 1.1)*.55, -.1, .95)), '#e8a890', ss(P[:,1]/s+nz3(P,.9)*.8, 3.0, 4.8)*.6), '#7a5a88', ss(-P[:,1]/s+nz3(P,1.4)*.5, -.7, .2)*.35), 'stone', smooth_=True, flip_to=None)
    V2 = [(x+.62*math.sin(2*math.pi*i/20)*s, y0+(ry-.24)*s, z+.62*math.cos(2*math.pi*i/20)*s) for i in range(20)]+[(x, y0+(ry-.12)*s, z)]; W.mesh(V2, [(i, (i+1) % 20, 20) for i in range(20)], '#ffb84c', 'glow', bake=False, flip_to=(0,1,0))
def khoida(x, z, s=1.0, nghieng=1):      # cột khói tròn mềm trên miệng núi xa
    y0 = 4.35*s; L = [ell((nghieng*(.10*i*i*.35)*s, y0+(.35+.62*i)*s, 0), (.42+.17*i)*s, (.36+.11*i)*s, (.36+.13*i)*s) for i in range(5)]+[ell((nghieng*(.10*i*i*.35+(-1)**i*.35)*s, y0+(.5+.62*i)*s, .15*s), (.24+.11*i)*s, (.2+.08*i)*s, (.24+.1*i)*s) for i in range(1,5)]
    V = lambda P, n: mix(mix('#b8a4c8', '#f0d4d8', ss(n[:,1], -.6, .7)), '#ffb07c', ss(-P[:,1]+y0*1.0+.9*s, -.2*s, .7*s)*.8)
    W.clay([(L, V)], (x, 0, z), voxel=.16*s, tris=520)
def vanhho(x, z, R0=1.0, h=.26, long_='#8c7090'):      # hố tròn cũ: vành đất đội cao, lòng tối
    n = 30; pr = [(1.42,.0), (1.20,h*.45), (1.0,h), (.86,h*.72), (.72,.035), (0,.02)]; V_ = [(x+q*R0*(1+.03*math.sin(3*a+x))*math.cos(a), y, z+q*R0*.86*math.sin(a)) for q, y in pr[:-1] for a in np.arange(n)*2*math.pi/n]+[(x, .02, z)]
    F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(pr)-2) for i in range(n)]+[((len(pr)-2)*n+i, (len(pr)-2)*n+(i+1) % n, len(V_)-1) for i in range(n)]
    W.mesh(V_, F_, lambda P, nn: mix(mix('#8a7294', '#c8a6ac', ss(nn[:,1]*.5+nn[:,2]*.5+nz3(P,2.5)*.35, -.3, .9)), long_, ss(.045-P[:,1], -.01, .02)*.7), 'stone', smooth_=True, flip_to=(0,1,0)); W.block(x, z, R0*1.2, R0*1.05)
# ═════ a · bãi đá nóng
W.zone("a");
W.water(.15, 4.6, -4.7, -2.05, y=-.13, shore=.55)      # hồ đá chảy
for a in np.arange(0, 6.28, .42):      # đá kè quanh bờ hồ
    x, z = 2.4+math.cos(a)*2.95, -3.35+math.sin(a)*1.95
    if not (z > -1.9 and abs(x-2.2) < 1.5): tang_(x, z, r.uniform(.20,.42), 2, tris=230)
for x, s in ((1.0,.13), (1.75,.10), (2.7,.14), (3.5,.11)): tang_(x, -1.42+r.uniform(-.05,.05), s, 2, y=0, tris=130)
cotda(-5.1, -3.5, 9, 2.7, .34, 3); cotda(-4.0, -4.7, 7, 1.9, .32, 5); cotda(5.7, -3.9, 8, 2.3, .33, 7); cotda(4.9, -5.8, 6, 3.1, .36, 9)
W.clay([([tube(curve([(-1.9,-.1,0), (-1.75,1.1,.05), (-1.0,2.05,0), (0,2.35,-.05), (1.05,1.95,0), (1.65,.9,.05), (1.8,-.1,0)], 4), .36, .30)]+[ell((-1.9,.1,.1), .62,.42,.5), ell((1.8,.1,.1), .55,.4,.5)], DA)], (-.9, 0, -6.9), voxel=.075, tris=1100)      # vòm đá
for x, z, s in ((-2.9,-6.2,.75), (2.0,-6.6,.8), (-5.9,-1.8,.42), (-4.3,-2.2,.26), (6.2,-1.9,.5), (-.75,-3.3,.34)): tang_(x, z, s, 3)
nut(ngoan(-5.6,-1.0,-3.9,-1.55), .045); nut(ngoan(-3.9,-1.55,-3.2,-.95,4,.1), .03); nut(ngoan(-1.0,-2.3,-.1,-2.75,4,.1), .05); nut(ngoan(3.6,-.75,5.6,-1.2), .04); nut(ngoan(-2.2,1.25,-.2,1.5,5,.12), .035); nut(ngoan(1.4,1.3,3.2,1.55,5,.12), .035)
nui(-7.5, -27, 1.25, day=False, n=26); khoida(-7.5, -27, 1.25, 1); nui(5.5, -31, 1.6, day=False, n=26); khoida(5.5, -31, 1.6, -1)
# ═════ b · chân núi lửa
W.zone('b'); NX, NZ = .3, -8.6
nui(NX, NZ, 1.0); W.block(NX, NZ, 5.0); W.mark('nui', NX, 0, NZ)
W.water(-5.4, 6.0, -3.25, -2.45, y=-.12, shore=.50)      # sông đá chảy dưới chân núi
for x in np.arange(-5.6, 6.3, .74):
    if r.random() < .8: tang_(float(x)+r.uniform(-.15,.15), -1.88+r.uniform(-.06,.10), r.uniform(.13,.30), 2, y=-.03, tris=170)
    if r.random() < .5: tang_(float(x), -3.75, r.uniform(.2,.36), 2, y=-.03, tris=170)
cotda(-5.5, -5.0, 8, 2.4, .36, 12); cotda(6.1, -4.9, 9, 2.9, .36, 14); cotda(5.0, -1.3, 5, .95, .24, 15); cotda(-5.2, -1.2, 5, .8, .24, 16)
for x, z, s in ((-3.9,-1.35,.3), (3.9,-1.25,.34), (-6.3,-2.5,.5), (6.7,-2.2,.55)): tang_(x, z, s, 3)
nut(ngoan(-4.6,-.6,-2.7,-1.15), .045); nut(ngoan(2.4,-1.1,4.4,-.55), .045); nut(ngoan(-1.6,1.35,.6,1.5,5,.12), .035); nut(ngoan(2.0,1.2,3.4,1.5,5,.12), .035)
nui(-11.5, -24, 1.15, day=False, n=26); khoida(-11.5, -24, 1.15, 1); nui(11.5, -22, 1.05, day=False, n=26); khoida(11.5, -22, 1.05, -1); nui(16.5, -30, 1.4, day=False, n=26); khoida(16.5, -30, 1.4, -1)
W.mark('xa1', -11.5, W.h(-11.5,-24)+4.4*1.15, -24); W.mark('xa2', 11.5, W.h(11.5,-22)+4.4*1.05, -22); W.mark('xa3', 16.5, W.h(16.5,-30)+4.4*1.4, -30)
# ═════ c · cao nguyên hố tròn
W.zone('c')
vanhho(-3.4, -2.9, .95, .24); vanhho(3.7, -3.1, 1.25, .30); vanhho(-1.4, -5.9, 1.5, .34); vanhho(4.9, -6.6, 1.2, .28); vanhho(-5.6, -5.2, .9, .22); vanhho(5.6, -.9, .55, .16)
for x, z, q in ((3.7,-3.1,.62), (-1.4,-5.9,.74), (-3.4,-2.9,.36)):      # lòng hố còn đỏ
    n = 22; V2 = [(x+q*(1+.10*math.sin(3*a+x))*math.cos(a), .045, z+q*.82*(1+.08*math.sin(4*a))*math.sin(a)) for a in np.arange(n)*2*math.pi/n]+[(x, .055, z)]; W.mesh(V2, [(i, (i+1) % n, n) for i in range(n)], lambda P, nn: mix('#ff8a40', '#ffd070', ss(nz3(P, 3.5), -.4, .5)), 'glow', bake=False, flip_to=(0,1,0))
W.clay([([box((0,.55,0), 1.5,.55,.8,.25), box((.35,1.35,-.1), 1.05,.42,.6,.22), box((-.2,1.95,-.15), .62,.30,.42,.18)], lambda P, n: mix(mix('#75688c', '#b89cac', ss(np.sin(P[:,1]*9+nz3(P,2)*1.2)+n[:,1], -.8, 1.0)), '#f4cebc', ss(n[:,1], .6, 1.0)*.8))], (1.3, 0, -8.6), voxel=.075, tris=1000)      # ngọn đá bậc
cotda(-6.0, -2.6, 7, 1.7, .32, 21); cotda(6.9, -4.6, 7, 2.2, .34, 23); cotda(-3.6, -8.2, 8, 2.7, .38, 25)
for x, z, s in ((2.1,-4.6,.30), (-2.0,-1.75,.18), (1.9,-1.75,.16), (6.4,-2.5,.42), (-4.9,-1.2,.3), (.6,-6.6,.45), (-6.8,-4.2,.6)): tang_(x, z, s, 3)
nut(ngoan(-5.2,-.5,-3.7,-1.0), .04); nut(ngoan(2.6,-1.35,4.3,-.95), .04); nut(ngoan(-1.8,1.3,.4,1.5,5,.12), .035); nut(ngoan(1.8,1.25,3.4,1.5,5,.12), .035); nut(ngoan(-.6,-3.6,1.4,-4.1), .05)
nui(1.0, -33, 1.7, day=False, n=26); khoida(1.0, -33, 1.7, 1); nui(11.5, -27, 1.2, day=False, n=26); khoida(11.5, -27, 1.2, -1)
# đá rải trên lối, đoạn nối
W.zone('all', 0)
for x in np.arange(-24, 24.1, .62):
    z = PZ+r.uniform(-.5,.5); a, b = r.uniform(.15,.30), r.uniform(.10,.18); W.add([cyl((float(x),-.03,z), (float(x),.022,z), a, a*.92, n=8)], ['#dcbcb8', '#ccacb4', '#e8ccc0', '#bfa0b0'][int(r.integers(4))], 'stone', smooth_=15)
for x, z, s in ((-6.0,-1.6,.32), (-5.7,-3.9,.6), (6.0,-1.7,.32), (5.8,-7.6,.8), (-18.6,-2.2,.5), (-19.5,-4.5,.8), (18.8,-2.0,.5), (19.8,-4.2,.8), (-22,-2.5,.7), (22.5,-2.6,.7), (-17,-6.5,.7)): tang_(x, z, s, 3)
cotda(-21, -5.5, 8, 2.4, .38, 31); cotda(21.5, -5.8, 8, 2.6, .38, 33)
W.mountains('alps', amp=.62); W.zone('a'); W.mark('holua', -5.1,1.2,-3.5); W.zone('c'); W.mark('holon', 3.7,.3,-3.1); W.zone('all', 0); W.finish(bake='nobake' not in sys.argv)
