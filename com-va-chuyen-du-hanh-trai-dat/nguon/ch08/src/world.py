# Chương 8 · Tế bào có nhân và tảo đỏ.  a: cao nguyên đất đỏ trơ trụi, đồi bậc thang, đá vằn sắt, hố va chạm (x -12) · b: bờ vịnh đá cột đội mũ, bàn nước tròn (x 0) · c: đáy biển đá tím xếp cánh (x 12), rồi bãi cạn tảo đỏ (x 19,5)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
from dat import *
def dat_(x, z, y):
    xa = x+12; m = float(ss(xa, -19, -12)*(1-ss(xa, 8.5, 12.5))); return y*(1-m)+doc(xa, z)*m+m*float(ss(-z, 20, 34))*1.2
W = World('/home/user/book/ch08', zones=dict(a=-12, b=0, c=12), theme='desert', seed=88, path=None, margin=21, ground=dat_, theme_over=dict(density=0.0, flowers={}, hill=.45, ground=['#d4704c', '#e8946a', '#b4564a'], far=['#cc7458', '#e0a084'], leaf=['#8c4a54', '#b8604c', '#d88860', '#f0b48c'], grass=['#d4704c', '#c05c48', '#a44c4c', '#8c4450'], mount=['#a8688c', '#d08484', '#f0b898'], edge='#f0a87c', beach=0, waterCol=['#4aa4cc', '#8cd0e0', '#3488bc', '#f0fcff']))
import kho; kho.mo(W, 1.0); r = np.random.default_rng(88); G = lambda x, z: W.h(W.x0+x, z)
ROI = ['#8c3c48', '#c85840', '#e88c5c', '#a84848', '#f4c094', '#d06c4c', '#743a54', '#f0a470']
LAMB = np.array(hexrgb('#7c4a78'))
def toi(c, nn, P, k=.55): u = (k*.72*ss(-(nn[:,1]*.55+nn[:,2]*.5-nn[:,0]*.35), -.25, .75))[:,None]; return c*(1-u)+LAMB*u*.95      # phía khuất nắng ngả tím mận
# ── đồi bậc thang: mỗi tầng một vách đứng và một thềm
def doi(x, z, a, b, H, tang=6, seed=1, thu=.72, n=30, chan=True):
    y0 = G(x, z-b*.3)-.12; sd = seed; V_, C = [], []; k = 1.0; hs = np.random.default_rng(seed).uniform(.7, 1.3, tang); hs = hs/hs.sum()*H; y = 0
    def ring_(k, y, c, kk):
        for i in range(n):
            t = 2*math.pi*i/n; w = 1+.13*math.sin(3*t+sd)+.08*math.sin(5*t+sd*2.1)+.045*math.sin(11*t+kk*.8)+.03*math.sin(17*t+kk); V_.append((x+a*k*w*math.cos(t), y0+y, z+b*k*w*math.sin(t))); C.append(c)
    for j in range(tang):
        c = hexrgb(ROI[(j+seed) % 8]); ring_(k*1.02, y, np.array(c)*.86, j); ring_(k*.965, y+hs[j]*.90, c, j); ring_(k*.935, y+hs[j], mix(c, '#ffd8b0', .5), j); y += hs[j]; k *= thu**(1/ tang)*(1-.35/tang)
        k -= .30/tang
    V_.append((x, y0+y+.03, z)); C.append(hexrgb('#f8cca4')); m = tang*3; F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m-1) for i in range(n)]+[((m-1)*n+i, (m-1)*n+(i+1) % n, len(V_)-1) for i in range(n)]; C = np.array(C)
    W.mesh(V_, [f[::-1] for f in F_], lambda P, nn: np.clip(toi(C*(1+.10*nz3(P*np.array([1,3,1]), 1.4))[:,None], nn, P)+ss(nn[:,1], .5, .95)[:,None]*.05, 0, 1), 'stone', smooth_=True, flip_to=None)
    if chan: W.block(x, z, a*1.05, b*1.05)
# ── đá vằn sắt: phiến uốn cong, sọc đỏ gạch và xanh thép
def van(x, z, L, h, d=.34, nghieng=18, yaw=0, seed=1, nx=18, ny=13):
    y0 = G(x, z)-.10; V_, F_ = [], []; tl, cy, sy = math.tan(math.radians(nghieng)), math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); dinh = lambda t: h*(.50+.50*math.sin(math.pi*min(1, max(0, t))**.8)+.10*math.sin(t*9+seed)+.06*math.sin(t*23+seed))
    N2 = 2*(nx+1); UV = []
    for j in range(ny+1):
        v = j/ny
        for s in (1, -1):
            for i in range(nx+1):
                t = i/nx if s > 0 else 1-i/nx; px = (t-.5)*L*(1-.06*v); py = dinh(t)*v; w = d*(1-.55*v**3)*(1-.75*abs(2*t-1)**5); g = .08*math.sin(py*13+seed)*(1 if s > 0 else -1); pz = s*w*.5+g*.35-py*tl*.35+.10*math.sin(t*4+seed); V_.append((x+px*cy+pz*sy+py*tl*.45, y0+py, z-px*sy+pz*cy)); UV.append((t, py))
    F_ = [(j*N2+i, j*N2+(i+1) % N2, (j+1)*N2+(i+1) % N2, (j+1)*N2+i) for j in range(ny) for i in range(N2)]+[(ny*N2+i, ny*N2+i+1, ny*N2+N2-2-i, ny*N2+N2-1-i) for i in range(nx)]
    def col(P, nn):
        q = P[:,1]-y0+.16*np.sin((P[:,0]-W.x0-x)*2.6/L*2+seed)+nz3(P, .9, seed)*.06; u = np.sin(q*21/max(.8,h)*1.6); c = mix(mix('#c8543c', '#5878a8', ss(u, -.05, .25)), '#f4b888', ss(np.sin(q*9+1), .86, .97)); return toi(c, nn, P, .42)
    W.mesh(V_, F_, col, 'stone', smooth_=True); W.block(x, z, L*.5*max(cy, .4), d*.9+L*.5*abs(sy))
# ── hòn đá tròn: đỏ rỉ hoặc xanh thép
def hon(x, z, s, c=('#9c4448', '#dc7450', '#f8c49c'), y=None, n=14, m=7, sy=.72, seed=None, kh=None):
    y = G(x, z)-s*.14 if y is None else y; sd = seed or int(r.integers(99)); V_ = []
    for j in range(1, m+1):
        ph = math.pi*j/(m+.4); R, hh = math.sin(ph)**.8, math.cos(ph)
        for i in range(n): t = 2*math.pi*i/n; k = 1+.16*nz3(np.array([[math.cos(t)*R*1.2+sd, hh, math.sin(t)*R*1.2]]), 1.2, sd)[0]; V_.append((x+s*R*math.cos(t)*k, y+s*sy*(1+hh*k), z+s*.88*R*math.sin(t)*k))
    V_.append((x, y+s*sy*2, z)); F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m-1) for i in range(n)]+[((i+1) % n, i, len(V_)-1) for i in range(n)]
    W.mesh(V_, F_, lambda P, nn: mix(mix(c[0], c[1], ss(nn[:,1]*.7+nn[:,2]*.35+nz3(P,2/s)*.3, -.5, .5)), c[2], ss(nn[:,1]+nz3(P,2/s)*.25, .5, 1.05)*.85), 'stone', smooth_=True)
    if s > .3 if kh is None else kh: W.block(x, z, s)
THEP = ('#3c5484', '#7c9cc4', '#dce8f0'); DO = ('#9c4448', '#dc7450', '#f8c49c'); HONG = ('#8c5484', '#e09098', '#ffd8c0')
def nutdat(x, z, R, k=.7, n=26, c=('#e49c74', '#f4bc90')):      # mặt đất khô nứt thành từng miếng
    def o_(S):      # ô Voronoi quanh từng hạt: cắt dần một ô vuông lớn bằng các đường trung trực
        O = []
        for j, p in enumerate(S):
            P_ = [np.array(t, float) for t in ((-3,-3),(3,-3),(3,3),(-3,3))]
            for i, q_ in enumerate(S):
                if i == j: continue
                d = q_-p; h = (q_@q_-p@p)/2; N = []
                for a, b in zip(P_, P_[1:]+P_[:1]):
                    u, v = a@d-h, b@d-h
                    if u <= 0: N.append(a)
                    if u*v < 0: N.append(a+(b-a)*u/(u-v))
                P_ = N
            O.append(np.array(P_))
        return O
    q = r.uniform(-1.25, 1.25, (n*2, 2)); 
    for _ in range(3): q = np.array([np.clip(np.clip(g, -1.5, 1.5).mean(0), -1.3, 1.3) for g in o_(q)])
    v = o_(q); V_, F_, C = [], [], []
    for j in range(len(q)):
        P_ = v[j]
        if len(P_) < 3 or np.abs(P_).max() > 1.6 or np.hypot(*q[j]) > 1.0: continue
        c_ = P_.mean(0); b = len(V_); m = len(P_); cc = mix(c[0], c[1], r.uniform(0,1))
        for f, dy in ((.93, .004), (.86, .026), (.45, .020)):
            for p in P_: X, Z = x+(c_[0]+(p[0]-c_[0])*f)*R, z+(c_[1]+(p[1]-c_[1])*f)*R*k; V_.append((X, G(X, Z)+dy, Z)); C.append(np.array(cc)*(.72 if f > .9 else 1.06 if f > .8 else .98))
        F_ += [(b+h*m+i, b+h*m+(i+1) % m, b+(h+1)*m+(i+1) % m, b+(h+1)*m+i) for h in (0,1) for i in range(m)]+[tuple(b+2*m+i for i in range(m))]
    C = np.array(C); W.mesh(V_, F_, lambda P, nn: np.clip(C if len(C) == len(P) else np.tile(hexrgb(c[0]), (len(P),1)), 0, 1), 'stone', flip_to=(0,1,0), bake=False, smooth_=True)
def mang(x, z, R, c0, c1, k=.6):      # mảng màu trên đất
    n = 20; q = r.uniform(0, 6); V_ = [(x+R*(1+.16*math.sin(3*a+q)+.08*math.sin(5*a))*math.cos(a)*s, 0, z+R*k*(1+.14*math.sin(2*a+q))*math.sin(a)*s) for s in (1, .62) for a in np.arange(n)*2*math.pi/n]+[(x, 0, z)]; V_ = [(a, G(a, c)+.012, c) for a, _, c in V_]
    W.mesh(V_, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[(n+i, n+(i+1) % n, 2*n) for i in range(n)], lambda P, nn: mix(c0, c1, ss(np.hypot(P[:,0]-W.x0-x, (P[:,2]-z)/k)/R+nz3(P, 3)*.2, .25, .95)), 'stone', flip_to=(0,1,0), bake=False, smooth_=True)
# ═════ a · cao nguyên đất đỏ
W.zone('a')
W.water(-1.5, .9, -4.35, -3.55, y=-.13, shore=.75)      # vũng nước mưa soi trời xanh
doi(-7.4, -7.4, 3.0, 2.3, 3.7, 7, 1); doi(-7.4, -13.2, 2.3, 1.8, 2.7, 6, 4); doi(10.0, -9.2, 2.7, 2.6, 4.1, 7, 3); doi(-11.5, -14.5, 4.2, 3.2, 5.2, 8, 6)
doi(-3.5, -23.5, 4.2, 2.6, 3.0, 6, 2, chan=False, n=30); doi(6.2, -25.5, 5.2, 2.8, 3.8, 7, 5, chan=False, n=30); doi(13.0, -19.5, 3.4, 2.8, 3.6, 6, 8, chan=False, n=30)
van(4.9, -3.6, 2.6, 1.75, .5, 16, 12, 2); van(6.7, -2.6, 1.7, 1.15, .4, 22, 24, 5); van(-6.2, -3.7, 2.2, 1.35, .45, -16, -14, 7); van(3.7, -4.9, 1.9, 1.1, .4, 14, 4, 9)
for x, z, s, c in ((-5.3,-1.35,.30,THEP), (-5.9,-1.1,.18,DO), (3.95,-2.55,.34,DO), (3.5,-2.25,.18,THEP), (5.6,-1.5,.40,HONG), (6.2,-1.2,.20,THEP), (-2.3,-4.6,.34,HONG), (-2.9,-4.3,.20,THEP), (1.75,-4.7,.30,DO), (1.3,-5.0,.20,THEP), (-5.0,-5.2,.55,DO), (7.9,-4.6,.75,DO), (-8.3,-3.4,.85,HONG), (-1.0,-5.6,.26,DO)): hon(x, z, s, c)
nutdat(2.2, -2.5, 1.35, .55); nutdat(-2.6, -3.0, 1.1, .5, 20); nutdat(-.2, 1.42, 1.5, .28, 24); nutdat(4.1, 1.45, 1.3, .28, 22)
mang(.2, -5.8, 1.7, '#f4b488', '#e08a62', .4); mang(3.6, -6.4, 1.8, '#a84c4c', '#cc6a4c', .35); mang(-3.2, -1.5, 1.2, '#f0a47c', '#dc7c58', .4); mang(5.2, -7.6, 1.6, '#f0ac84', '#d87c58', .35)
nutdat(-.6, -9.6, 2.5, .55, 20); nutdat(4.6, -11.5, 2.2, .6, 16); mang(2.0, -13.0, 3.4, '#f4b88c', '#dc8058', .5); mang(-2.6, -12.2, 2.0, '#b85450', '#d07050', .4); mang(1.2, -8.4, 2.6, '#c8604c', '#dc7c58', .25)
# ═════ b · bờ vịnh: cột đá đội mũ
W.zone('b')
W.water(-9.5, 4.4, -30, -6.6, y=-.16, shore=1.7)
def cot(x, z, h, w=.34, seed=1, mu=1.7, n=16, chan=True):      # cột đá thắt eo, đội phiến đá rộng
    q = np.random.default_rng(seed); y0 = G(x, z)-.08; m = 12; V_ = []; lx = q.uniform(-.10,.10)*h
    rr = [w*(1.55*(1-t)**2.2+.62+.13*math.sin(t*h*6.5+seed)+.05*math.sin(t*h*15)) for t in np.linspace(0,1,m)]; ys = list(np.linspace(0, h*.80, m)); xs = [lx*t*t for t in np.linspace(0,1,m)]
    for R_, y in ((w*mu*.78, h*.815), (w*mu, h*.85), (w*mu*1.03, h*.92), (w*mu*.84, h*.975), (w*mu*.4, h*1.0)): rr.append(R_); ys.append(y); xs.append(lx)
    for R_, y, dx in zip(rr, ys, xs):
        for i in range(n): a = 2*math.pi*i/n; k = 1+.10*math.sin(3*a+seed)+.05*math.sin(5*a+y*2); V_.append((x+dx+R_*k*math.cos(a), y0+y, z+R_*k*.92*math.sin(a)))
    V_.append((x+lx, y0+h*1.005, z)); M = len(ys); F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(M-1) for i in range(n)]+[((M-1)*n+i, (M-1)*n+(i+1) % n, len(V_)-1) for i in range(n)]
    def col(P, nn): t = (P[:,1]-y0)/h; c = mix(mix('#c05444', '#f0a074', ss(np.sin(t*h*8+nz3(P,1.2)*1.2+seed), -.6, .7)), '#fcd8b0', ss(np.sin(t*h*5+seed*2), .72, .95)*.8); c = mix(c, mix('#7c4464', '#a85c64', ss(nn[:,1], -.2, .8)), ss(t, .795, .825)); c = mix(c, '#f4c4a0', ss(nn[:,1]+nz3(P,2)*.2, .6, 1.0)*ss(t, .8, .9)*.9); return toi(c, nn, P, .46)
    W.mesh(V_, [f[::-1] for f in F_], col, 'stone', smooth_=True)
    if chan: W.block(x, z, w*2.0)
for a in ((-4.5,-3.7,2.9,.42,3), (-5.7,-4.7,3.7,.5,5), (-3.5,-5.0,2.0,.34,6), (-6.6,-2.9,1.9,.36,8), (4.9,-4.0,3.3,.46,9), (5.9,-3.0,2.2,.36,11), (6.6,-5.4,4.0,.55,12), (3.9,-5.5,2.2,.34,14), (7.6,-3.9,2.9,.44,15)): cot(*a)
for x, z, h, w, s in ((-2.2,-12.5,3.2,.8,21), (1.9,-15.5,4.4,1.0,22), (-3.0,-19.5,4.8,1.1,23), (3.4,-11.0,2.0,.5,25), (-8.5,-24,6.0,1.4,26)):      # đảo đá đứng giữa vịnh
    W.clay([(ell((0,0,0), w*2.4,.34,w*2.0), lambda P, n: mix('#a04c50', '#f0a880', ss(n[:,1], .2, .95)))], (x, -.20, z), voxel=.12, tris=140); g0 = W.h; W.h = lambda a, b: -.05; cot(x, z, h, w, s, 1.55, chan=False); W.h = g0
doi(9.2, -10.5, 2.4, 2.2, 4.2, 7, 2, n=30); doi(7.3, -16.5, 3.2, 2.6, 5.2, 7, 7, n=30)
for x, z, s, c in ((-3.4,-2.2,.34,THEP), (-3.0,-1.8,.19,DO), (-5.1,-1.7,.42,DO), (-4.5,-1.3,.20,HONG), (4.5,-2.0,.36,THEP), (5.1,-1.5,.26,DO), (-1.9,-4.3,.36,DO), (-1.3,-4.5,.22,THEP), (.6,-4.5,.30,HONG), (2.6,-4.4,.38,THEP), (3.2,-4.1,.20,DO), (-2.6,-5.4,.44,HONG), (5.6,-.95,.22,THEP)): hon(x, z, s, c)
nutdat(-2.2, -3.2, 1.3, .5); nutdat(4.1, -3.1, 1.1, .5, 20); nutdat(.9, 1.42, 1.5, .28, 24); nutdat(-3.4, 1.42, 1.3, .28, 22)
mang(-.2, -3.7, 1.8, '#f8c8a0', '#e8a47c', .35); mang(-4.0, -2.7, 1.3, '#f0b08c', '#d88464', .5); mang(3.6, -1.5, 1.2, '#f4b48c', '#e08c68', .45)
for k, z in enumerate((-5.25, -4.95)):      # viền bọt sóng trên bờ vịnh
    xs = np.arange(-7.5, 4.6, .35); V_ = [(x, max(G(x, z+.12*math.sin(x*1.4+k)+d), -.15)+.018, z+.12*math.sin(x*1.4+k)+d) for x in xs for d in (-.05-.03*math.sin(x*3), .05)]; W.mesh(V_, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(xs)-1)], '#fff6ec' if k == 0 else '#f8dcc8', 'stone', flip_to=(0,1,0), bake=False, smooth_=True)
# ═════ c · đáy biển đá tím xếp cánh; từ x 6 trở đi là bãi cạn tảo đỏ
W.zone('c'); W.sea(-5.6, 70, sand=('#f0c8c4', '#ffe8d4', '#d8a8c0'))
TIM = [('#5c489c', '#a87cd4', '#f4d0f0'), ('#6c4894', '#d088c4', '#ffdcec'), ('#4c5ca8', '#8c98e0', '#e4e4ff'), ('#7c4c8c', '#e89cb4', '#ffe4dc')]; CAM = [('#8c5480', '#f0988c', '#ffe4c8'), ('#6c5c9c', '#dca4bc', '#fff0e0'), ('#3c7ca0', '#84c8cc', '#e4fbf0')]
def canh(x, z, R, n=5, seed=1, pal=TIM, cao=.34, chan=True, M=20):      # đá xếp cánh: những phiến tròn vênh chồng lên nhau như nấm, như cánh hoa đá
    q = np.random.default_rng(seed); y = G(x, z)-.10
    for k in range(n):
        R_ = R*(1-.68*k/n)*q.uniform(.86,1.12); dx, dz = (q.uniform(-.24,.24)*R if k else 0), (q.uniform(-.14,.14)*R if k else 0); h = cao*R_**.35*q.uniform(.8,1.15); c = pal[(k+seed) % len(pal)]; tx, tz = q.uniform(-.10,.10), q.uniform(-.02,.14); ph = q.uniform(0,6); V_ = []
        for f, yy in ((.58,-.10*h), (.93,.56*h), (1.0,.76*h), (.95,.94*h), (.62,.99*h)):
            for i in range(M): a = 2*math.pi*i/M; w = 1+.11*math.sin(4*a+ph)*f+.06*math.sin(9*a+ph*2)*f; X, Z = R_*f*w*math.cos(a), R_*f*w*.80*math.sin(a); V_.append((x+dx+X, y+yy+X*tx+Z*tz+.05*math.sin(6*a+ph)*f*h, z+dz+Z))
        V_.append((x+dx, y+.92*h, z+dz)); F_ = [(j*M+i, j*M+(i+1) % M, (j+1)*M+(i+1) % M, (j+1)*M+i) for j in range(4) for i in range(M)]+[(4*M+i, 4*M+(i+1) % M, len(V_)-1) for i in range(M)]; y1 = y
        W.mesh(V_, [f[::-1] for f in F_], lambda P, nn, c=c, y1=y1, h=h, R_=R_, X0=x+dx, Z0=z+dz: (lambda e: mix(mix(c[0], c[1], ss(nn[:,1]*.55+nn[:,2]*.35+nz3(P,1.5)*.2, -.5, .5)), c[2], np.maximum(ss(e, .86, 1.02)*.9, .35*ss(np.sin(e*22), .6, .95)*ss(nn[:,1], .3, .8))))(np.hypot(P[:,0]-W.x0-X0, (P[:,2]-Z0)/.8)/R_), 'stone', smooth_=True); y += h*.80
    if chan: W.block(x, z, R*.98, R*.80)
    return y
def quat(x, z, s, c, seed=1, n=7, chan=False):      # chùm lưỡi đá mảnh xoè quạt
    y = G(x, z)-.04; q = np.random.default_rng(seed); L = []
    for i in range(n): t = (i-(n-1)/2)/(n/2); h = s*(1-.35*t*t)*q.uniform(.85,1.1); L.append(cyl((x+t*.14*s, y, z+q.uniform(-.08,.08)*s), (x+t*.75*s, y+h, z+q.uniform(-.15,.2)*s), .085*s, .018*s, n=6))
    W.add(L, lambda P, nn: mix(mix(c[0], c[1], ss((P[:,1]-y)/s-nn[:,0]*.25, 0, .7)), c[2], ss((P[:,1]-y)/s, .68, 1.05)), 'stone', smooth_=15)
    if chan: W.block(x, z, s*.5)
TDO = ('#8c1c44', '#e0385c', '#ff9c94'); TXA = ('#1c7c68', '#4cc08c', '#c4f4a8'); THG = ('#a03070', '#f06c9c', '#ffc4cc')
def tao(x, z, h, n, c, seed=1, y=None, xo=.5, w=.020):      # búi tảo sợi đứng yên (búi động là đồ vật)
    y = G(x, z)-.02 if y is None else y; q = np.random.default_rng(seed); V_, F_ = [], []
    for i in range(n):
        a = i*2.4; hh = h*q.uniform(.6,1.08); d = .05*math.sqrt(i); ex, ez = math.cos(a)*xo*h*q.uniform(.2,.8), math.sin(a)*xo*h*.6*q.uniform(.2,.8); p0 = q.uniform(0,6); b = len(V_); m = 7
        for j in range(m):
            t = j/(m-1); X, Y, Z = x+d*math.cos(a)+ex*t*t+.05*h*math.sin(t*6+p0), y+hh*t, z+d*.7*math.sin(a)+ez*t*t; ww = w*(1.25-.75*t)*(h/.5)**.5
            for k in range(3): u = k*math.pi/1.5+.5; V_.append((X+ww*math.cos(u), Y, Z+ww*math.sin(u)))
        F_ += [(b+3*j+k, b+3*j+(k+1) % 3, b+3*j+3+(k+1) % 3, b+3*j+3+k) for j in range(m-1) for k in range(3)]+[tuple(b+3*(m-1)+k for k in range(3))]
    W.mesh(V_, F_, lambda P, nn: mix(mix(c[0], c[1], ss((P[:,1]-y)/h+nn[:,2]*.15, 0, .55)), c[2], ss((P[:,1]-y)/h, .6, 1.05)), 'stone', smooth_=True, bake=False)
def gon(x0, x1, z, amp=.10, h=.032, w=.18, ph=0):      # gợn cát
    xs = np.arange(x0, x1+.01, .42); V_ = []
    for i, x in enumerate(xs): zz = z+amp*math.sin(x*1.3+ph)+.05*math.sin(x*3.1+ph*2); k = math.sin(math.pi*i/(len(xs)-1))**.5; g = G(x, zz); V_ += [(x, g-.006, zz-w*.6), (x, g+h*k+.002, zz), (x, g-.006, zz+w*1.15)]
    W.mesh(V_, [(3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j) for i in range(len(xs)-1) for j in range(2)], lambda P, n: mix('#d8a8bc', '#fff0e0', ss(P[:,1]/h+n[:,2]*.5, .1, 1.1)), 'stone', flip_to=(0,1,0), smooth_=True, bake=False)
# c1 đá tím
canh(-4.3, -3.6, 1.45, 7, 3, cao=.50); canh(-2.9, -5.8, 1.3, 5, 5, cao=.44); canh(5.3, -4.5, 1.5, 7, 7, cao=.50); canh(-5.6, -2.0, .8, 4, 9, cao=.32); canh(.2, -6.6, 1.7, 6, 11, cao=.52); canh(3.6, -7.6, 2.0, 8, 13, cao=.56); canh(-6.6, -6.8, 1.9, 9, 15, cao=.60)
canh(4.35, -2.1, .55, 3, 17, cao=.24); canh(-2.9, -2.7, .55, 3, 19, cao=.24); canh(-.9, -4.2, .7, 3, 21, cao=.28)
for x, z, s, c, sd in ((-3.35,-1.75,.5,TIM[3],1), (-5.0,-1.25,.42,TIM[2],2), (3.75,-3.1,.7,TIM[2],3), (.5,-4.4,.65,TIM[3],4), (-1.9,-3.9,.6,TIM[0],5), (5.2,-2.3,.55,TIM[3],6), (-7.2,-3.0,.8,TIM[2],7), (2.3,-5.4,.7,TIM[1],8)): quat(x, z, s, c, sd)
canh(-9.3, -6.2, 1.9, 6, 16, cao=.60, chan=False)
# c2 bãi cạn tảo đỏ
canh(3.9+3.2, -5.3, 1.25, 4, 31, CAM, .40); T1 = canh(4.9+6.2, -3.9, 1.7, 5, 33, CAM, .40); canh(8.9, -6.4, 1.8, 5, 35, CAM, .44); canh(13.6, -5.6, 2.0, 7, 37, CAM, .50); canh(13.9, -2.5, .85, 3, 39, CAM, .26); canh(7.35, -2.85, .8, 3, 43, CAM, .24); canh(15.5, -3.2, 1.0, 4, 45, CAM, .34)
for k in range(38):      # tảo phủ đá và cát
    x, z = r.uniform(5.6, 14.8), r.uniform(-6.8, -1.25)
    if z > -2.9 and 3.9 < x < 12.9: z -= 2.2
    c = (TDO, TXA, TDO, THG, TXA)[k % 5]; yy = None; best = 0
    for X, Z, R_, top in ((11.1,-3.9,1.7,1.05), (7.1,-5.3,1.25,.9), (8.9,-6.4,1.8,1.2), (13.6,-5.6,2.0,1.9), (7.35,-2.85,.8,.35)):
        d = math.hypot(x-X, (z-Z)/.8)/R_
        if d < .30: yy = top*.97
        elif d < 1.12: yy = 'bo'
    if yy == 'bo': continue
    tao(x, z, r.uniform(.28,.55), 7, c, k, y=yy)
for x, z, h, n, c, s in ((13.1,-1.75,.5,9,TDO,62), (14.5,-1.5,.55,9,TXA,63), (9.9,-7.9,1.3,10,THG,65), (6.3,-7.5,1.5,10,TDO,66), (12.0,-8.0,1.5,10,TXA,67)): tao(x, z, h, n, c, s)
for k, z in enumerate((-1.5,-2.2,-3.0,-3.9,-5.0,1.34,1.74)):
    for x0 in np.arange(-4.4, 20, 5.8): x = x0+r.uniform(-.5,.5)+(k % 2)*2.5; gon(x, x+r.uniform(3.2,4.9), z+r.uniform(-.1,.1), ph=x0*.3+k*.5, w=.15+.03*max(0,-z-1))
for x, z, a, h, sd in ((-7,-17,3.2,8,51), (1.5,-20,4.2,9,52), (9.5,-18,3.6,7,53), (17,-20,4.4,9,54), (24,-16,3.6,8,55), (21.5,-8.5,2.4,7,56), (-3,-12.5,2.4,8,57), (6.0,-12.5,2.3,7,58), (14.5,-12,2.2,6,59)): canh(x, z, a, h, sd, [('#5c70b4','#8ca0dc','#c8d8f8'), ('#7468b4','#a89cdc','#dcd0f8')], .62, chan=False, M=14)
xs, zs = np.arange(-18, 38.1, 1.3), np.r_[np.arange(-4.5, -20, -1.1), np.arange(-20, -50, -3.2)]; nx = len(xs)      # trần nước: nút Z_c__glow, kịch bản bật khi xuống biển
W.mesh([(float(x), 5.5+.10*math.sin(x*1.1+z*.6)+.08*math.sin(z*1.7-x*.5), float(z)) for z in zs for x in xs], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(len(zs)-1) for i in range(nx-1)], lambda P, n: mix(mix('#9cdcf4', '#c8e8fc', ss(nz3(P*np.array([1,1,.6]), .35), -.4, .4)), '#ffffff', ss(-np.abs(nz3(P*np.array([1,1,.7]), .75, 4)), -.16, -.02)*.95), 'glow', flip_to=(0,-1,0), bake=False, smooth_=True)
# ═════ chung: sỏi, đá nối khu
W.zone('all', 0)
for x in np.arange(-29, 31, .62):
    if x < 6.2: z = r.uniform(-1.7,-.95) if r.random() < .6 else r.uniform(1.15,1.75); hon(float(x), z, r.uniform(.05,.11), (THEP, DO, HONG, DO)[int(r.integers(4))], n=7, m=4, kh=False)
    else: z = r.uniform(-1.7,-.95) if r.random() < .6 else r.uniform(1.15,1.75); hon(float(x), z, r.uniform(.05,.11), ((TIM+CAM)[int(r.integers(7))]), n=7, m=4, kh=False)
for x, z, s, c in ((-5.9,-2.1,.5,DO), (-6.3,-3.9,.8,HONG), (-19.4,-2.2,.5,THEP), (-20.6,-4.0,.9,DO), (-23,-2.6,.8,HONG), (7.3,-2.3,.6,HONG), (7.9,-4.3,.9,TIM[1])): hon(x, z, s, c, n=18, m=9)
W.mountains('mesa', amp=.62); report() if 'LIST' in os.environ else None; W.zone('a'); W.mark('dinhsat', 2.6,1.2,-1.72); W.zone('b'); W.mark('bannuoc', 1.6,.6,-1.75); W.zone('c'); W.mark('mantebao', 1.95,1.66,-2.25); W.zone('all', 0); W.finish(bake='nobake' not in sys.argv)
