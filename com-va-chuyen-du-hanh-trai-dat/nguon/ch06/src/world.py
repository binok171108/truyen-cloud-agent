# Chương 6 · Sự sống đầu tiên. Cả chương dưới đáy biển nông ngập nắng, chưa có cá, rong, san hô.
# a: bãi hòn đá tròn khổng lồ, nắng rọi (x -12) · b: hai trụ đá giữa rừng ống khói đáy biển (x 0) · c: vách đá nhiều lớp như bánh kem (x 12)
# CÁCH DỰNG BIỂN (ch9 tới ch12 xem): W.sea trùm cả ba khu + path None + density 0; trần nước = lưới 'glow' ở y 5.4 nhìn từ dưới; gợn cát = dải lưới thấp; lưới nắng lung linh = prop `gon` chạy bằng calls.nang; đá xa to, để sương của mood làm mờ.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
import vach
W = World('/home/user/book/ch06', zones=dict(a=-12, b=0, c=12), theme='reef', seed=66, path=None, theme_over=dict(density=0.0, flowers={}, hill=.28, ground=['#f2d6a0', '#fdeac0', '#dcb488'], far=['#a8c4c8', '#c8d8cc'], leaf=['#a08cb0', '#c4a8b8', '#e0c0b0', '#f4dcc0'], grass=['#f2d6a0', '#e8c894', '#dcb488', '#d0a880'], mount=['#6cb4d0', '#8cccdc', '#b4e4e8'], edge='#fdeac0'))
import kho; kho.mo(W, 1.0); r = np.random.default_rng(66); G = W.h
W.zone('all', 0); W.sea(-60, 60, sand=('#f2d4a0', '#ffedc8', '#d8ac88'))
# ── đá cuội khổng lồ: một quả trứng đất sét, vằn khoáng chạy ngang
PAL = {'dao': ('#8878b0', '#e8a488', '#ffe4bc', '#c8644c'), 'mat': ('#8a74a8', '#f0c07c', '#fff0c8', '#d88a4c'), 'lam': ('#3a6aa8', '#7cc0c8', '#d8f4e4', '#f0b07c'), 'tim': ('#6c68ac', '#b49cd4', '#f4dcec', '#f2a48c'), 'hong': ('#8c6ca4', '#f0a4a4', '#ffe4d4', '#ffd48c'), 'xa': ('#5c94c0', '#88c0d4', '#b8e4e4', '#88c0d4')}
def cuoi(x, z, a, b=None, c=None, pal='dao', y=None, n=22, m=11, yaw=0, chan=True, van=1.0, seed=None, nghieng=0):
    b = b or a*.78; c = c or a*.88; y = (G(W.x0+x, z)-b*.16) if y is None else y; sd = seed if seed is not None else int(r.integers(99)); V_ = []; cy, sy_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); tl = math.radians(nghieng)
    for j in range(1, m+1):
        ph = math.pi*(j/(m+.35)) ; R, h = math.sin(ph)**.86, math.cos(ph)
        for i in range(n):
            t = 2*math.pi*i/n; k = 1+.10*nz3(np.array([[math.cos(t)*R*1.1+sd, h*1.1, math.sin(t)*R*1.1]]), 1.15, sd)[0]; px, py, pz = a*R*math.cos(t)*k, b*h*k, c*R*math.sin(t)*k; px, py = px*math.cos(tl)-py*math.sin(tl), px*math.sin(tl)+py*math.cos(tl); V_.append((x+px*cy+pz*sy_, y+b*.92+py, z-px*sy_+pz*cy))
    tx, ty = -b*math.sin(tl), b*math.cos(tl); V_.append((x+tx*cy, y+b*.92+ty, z-tx*sy_)); F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m-1) for i in range(n)]+[((i+1) % n, i, len(V_)-1) for i in range(n)]
    c0, c1, c2, c3 = PAL[pal]; y0 = y+b*.92
    def col(P, nn): q = (P[:,1]-y0)/b+nz3(P, .9/a, sd)*.30; w = np.abs(((q*2.3+sd*.37) % 1)-.5); return mix(mix(mix(c0, c1, ss(nn[:,1]*.75+nn[:,2]*.25+nz3(P, 1.6/a, sd)*.35, -.55, .45)), c2, ss(nn[:,1]+nz3(P, 2/a)*.25, .45, 1.0)*.9), c3, ss(-w, -.15, -.03)*.42*van)
    W.mesh(V_, F_, col, 'stone', smooth_=True); ob = W.B[(W.zn, 'stone', 'none', True)][-1] if (W.zn, 'stone', 'none', True) in W.B else None
    if chan and y < .3: W.block(x, z, max(a, c)*.96)
    return y+b*1.85
def chong(x, z, L, seed=1):      # đá tròn chồng lên nhau
    y = None; q = np.random.default_rng(seed)
    for k, (a, b, pal) in enumerate(L): y = cuoi(x+(q.uniform(-.14,.14)*a if k else 0), z, a, b, a*.9, pal, y=None if y is None else y-b*.10, yaw=q.uniform(0,360), seed=seed+k, n=20, m=10, nghieng=q.uniform(-7,7) if k else 0)
def soi(x, z, s, pal): cuoi(x, z, s, s*.62, s*.8, pal, n=9, m=5, yaw=r.uniform(0,360), chan=False, van=.6)
def gon(x0, x1, z, amp=.10, h=.035, w=.17, ph=0):      # gợn cát: sống cát thấp uốn lượn
    xs = np.arange(x0, x1+.01, .42); V_ = []
    for i, x in enumerate(xs): zz = z+amp*math.sin(x*1.3+ph)+.05*math.sin(x*3.1+ph*2); k = math.sin(math.pi*i/(len(xs)-1))**.5; g = G(W.x0+x, zz); V_ += [(x, g-.006, zz-w*.6), (x, g+h*k+.002, zz), (x, g-.006, zz+w*1.15)]
    W.mesh(V_, [(3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j) for i in range(len(xs)-1) for j in range(2)], lambda P, n: mix('#e0b890', '#fff2d2', ss(P[:,1]/h+n[:,2]*.5, .1, 1.1)), 'stone', flip_to=(0,1,0), smooth_=True, bake=False)
def tinhthe(x, z, s=.5, c=('#8c6cd0', '#d8b4f4', '#fff0ff'), n=7, seed=1, y=None, khoi=True):      # chùm tinh thể khoáng
    q = np.random.default_rng(seed); y = G(W.x0+x, z) if y is None else y; L = []
    for i in range(n): a = i*2.4; d = .10*s*math.sqrt(i)*2.2; h = s*(1.0-.07*i)*q.uniform(.75,1.05); lx, lz = math.cos(a)*(.12+.10*i/n)*s*(i > 0), math.sin(a)*(.12+.08*i/n)*s*(i > 0); p = (x+d*math.cos(a), y-.03, z+d*math.sin(a)*.7); m_ = (p[0]+lx*2.2, y+h*.8, p[2]+lz*2.2); t_ = (p[0]+lx*2.7, y+h, p[2]+lz*2.7); L += [cyl(p, m_, .085*s*1.2, .10*s*1.2, n=6), cyl(m_, t_, .10*s*1.2, .008, n=6)]
    W.add(L, lambda P, nn: mix(mix(c[0], c[1], ss((P[:,1]-y)/s+nn[:,0]*-.25+nn[:,2]*.25, 0, .7)), c[2], ss((P[:,1]-y)/s+nn[:,1]*.4, .7, 1.1)), 'stone', smooth_=15)
    if khoi and s > .45: W.block(x, z, s*.42)
def mang(x, z, R, c0, c1, k=.75):      # mảng khoáng màu trên cát
    n = 20; q = r.uniform(0, 6); V_ = [(x+R*(1+.16*math.sin(3*a+q)+.08*math.sin(5*a))*math.cos(a)*s, G(W.x0+x, z)+.012+(1-s)*.006, z+R*k*(1+.14*math.sin(2*a+q))*math.sin(a)*s) for s in (1, .62) for a in np.arange(n)*2*math.pi/n]+[(x, G(W.x0+x, z)+.02, z)]
    W.mesh(V_, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[(n+i, n+(i+1) % n, 2*n) for i in range(n)], lambda P, nn: mix(c0, c1, ss(np.hypot(P[:,0]-W.x0-x, (P[:,2]-z)/k)/R+nz3(P, 3)*.2, .25, .95)), 'stone', flip_to=(0,1,0), bake=False, smooth_=True)
def ongkhoi(x, z, h=2.4, w=.34, pal=0, seed=1, vanh=2, n=14):      # ống khói đáy biển: thân lồi lõm, vành xoè, miệng rộng
    c0, c1, c2, c3 = [('#7c6cac', '#f0a07c', '#fff0cc', '#4ca0b4'), ('#5c74b4', '#8ccccc', '#fff6dc', '#f0a468'), ('#8c68a0', '#f2c474', '#fff4d4', '#d8705c')][pal]; q = np.random.default_rng(seed); g = G(W.x0+x, z); m = max(10, int(h*7)); V_ = []; lx, lz = q.uniform(-.10,.10)*h, q.uniform(-.06,.06)*h; vv = sorted(q.uniform(.3,.85,vanh))
    rr = [w*(1.65*(1-t)**2.6+.72+.10*math.sin(t*h*9+seed)+sum(.55*math.exp(-((t-v)*h/.075)**2) for v in vv)+.30*max(0,(t-.90)/.10)) for t in np.linspace(0,1,m)]
    for j, t in enumerate(np.linspace(0,1,m)):
        for i in range(n): a = 2*math.pi*i/n; k = 1+.13*nz3(np.array([[math.cos(a)*1.3+seed, t*h*1.6, math.sin(a)*1.3]]), 1.3, seed)[0]+.05*math.sin(5*a+t*6); V_.append((x+lx*t*t+rr[j]*k*math.cos(a), g-.05+h*t, z+lz*t*t+rr[j]*k*math.sin(a)))
    for i in range(n): a = 2*math.pi*i/n; V_.append((x+lx+w*.55*math.cos(a), g-.05+h-.16, z+lz+w*.55*math.sin(a)))
    V_.append((x+lx, g-.05+h-.22, z+lz)); F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m) for i in range(n)]+[(m*n+i, m*n+(i+1) % n, len(V_)-1) for i in range(n)]
    W.mesh(V_, F_, lambda P, nn: mix(mix(mix(c0, c1, ss((P[:,1]-g)/h+nz3(P, 1.8, seed)*.25+nn[:,1]*.25, .02, .62)), c2, ss((P[:,1]-g)/h+nz3(P, 2.6)*.15+nn[:,1]*.35, .68, 1.05)), c3, ss(nz3(P*np.array([1,.45,1]), 2.4, seed+3), .18, .42)*.55), 'stone', smooth_=True)
    W.block(x, z, w*1.9); return (x+lx, g+h, z+lz)
def rung(x, z, L, seed=1):      # chùm ống khói, gốc đắp đất khoáng
    cuoi(x, z+.05, L[0][2]*3.4, .26, L[0][2]*2.6, 'lam', n=18, m=6, chan=False, van=1.3); return [ongkhoi(x+dx, z+dz, h, w, p, seed+i, n=12 if w < .25 else 15, vanh=1+(h > 1.6)) for i, (dx, dz, w, h, p) in enumerate(L)]
def banh(P0, L, H=None, yk=1.0, seed=0, day=0, mau=None, chinh=False):      # khối đá nhiều lớp; P0 = viền chân (x, z, nx, nz) đi vòng
    n = len(P0); ys = []; a = 0
    for h, c, b in L: ys += [a+h*t for t in ((.015,.14,.28,.36,.44,.62,.70,.78,.88,.985) if chinh and h > .4 else (.015,.16,.38,.62,.84,.985))]; a += h
    V_ = []; C_ = []
    for y in ys:
        for x, z, nx, nz in P0:
            s = vach.song(x) if chinh else .06*math.sin(x*1.1+z*.9+seed)+.03*math.sin(z*2.4+x*1.7)
            o = vach.phinh(y, x if chinh else x+z*.8, L, seed); V_.append((x+nx*o*(1 if chinh else .9), day+y*yk+s*(1 if chinh else min(1, y*3)), z+nz*o*(1 if chinh else .9))); i, tt = vach.lop(y, 0, L); cc = np.array(hexrgb(L[i][1])); C_.append(cc*(np.array([.90,.74,.66]) if chinh and L[i][0] > .4 and (abs(tt-.36) < .02 or abs(tt-.70) < .02) else 1))
    top = ys[-1]; cx, cz = np.mean([p[0] for p in P0]), np.mean([p[1] for p in P0])
    for f, dy in ((.90,.045), (.55,.09)):
        for x, z, nx, nz in P0: V_.append((cx+(x-cx)*f, day+(top+dy)*yk, cz+(z-cz)*f)); C_.append(hexrgb('#fff6e0'))
    V_.append((cx, day+(top+.11)*yk, cz)); C_.append(hexrgb('#fff6e0')); m = len(ys)+2; F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m-1) for i in range(n)]+[((m-1)*n+i, (m-1)*n+(i+1) % n, len(V_)-1) for i in range(n)]; C_ = np.array(C_)
    def col(P, nn): k = C_ if len(C_) == len(P) else C_[np.argmin(((P[:,None,:]-np.array(V_)[None])**2).sum(2), 1)]; sh = ss(nn[:,1]*.8+nn[:,2]*.25+nz3(P, 2.4)*.25, -.75, .35); k = k*(1+.10*np.sin(P[:,1]*46+nz3(P*np.array([.5,1,.5]), 1.6)*5)*(k.mean(1) < .78))[:,None] if 0 else k; return np.clip(k*(.64+.52*sh)[:,None]+(1-sh)[:,None]*np.array(hexrgb('#5a4aa0'))*.20+nz3(P, 7)[:,None]*.018, 0, 1)
    W.mesh(V_, F_, col, 'stone', smooth_=True)
def tronvien(x, z, a, b, n=30, mu=1.0): return [(x+a*math.cos(t)*(1+.05*math.sin(3*t+x)), z-b*math.sin(t)*(1+.05*math.sin(2*t+z)), math.cos(t), -math.sin(t)) for t in np.arange(n)*2*math.pi/n]
# ═════ a · bãi hòn đá tròn
W.zone('a')
cuoi(-5.5, -3.9, 1.55, 1.50, 1.35, 'hong', seed=3, n=28, m=14); cuoi(-3.6, -5.9, 1.9, 1.85, 1.6, 'mat', seed=8, n=28, m=14); cuoi(4.9, -4.1, 1.75, 1.42, 1.4, 'dao', seed=12, n=28, m=14); cuoi(6.9, -2.3, 1.05, .9, .95, 'tim', seed=5)
chong(1.55, -5.6, [(1.35,.95,'lam'), (.92,.62,'hong'), (.58,.42,'mat'), (.30,.25,'dao')], 21)
chong(3.2, -7.9, [(1.7,1.3,'tim'), (1.1,.72,'mat')], 31); chong(-7.3, -2.4, [(.85,.7,'lam'), (.5,.38,'mat')], 41)
for x, z, s, p in ((3.35,-2.35,.56,'lam'), (4.15,-1.65,.34,'mat'), (-.55,-3.9,.62,'tim'), (.35,-3.35,.34,'dao'), (-5.0,-1.5,.40,'mat'), (-5.6,-.9,.24,'hong'), (5.5,-1.2,.34,'hong'), (-1.1,-7.4,1.2,'dao'), (6.6,-6.9,1.6,'lam'), (-8.2,-6.2,1.9,'tim')): cuoi(x, z, s, pal=p)
tinhthe(2.45, -3.1, .62, seed=2); tinhthe(-4.35, -2.55, .44, ('#3c90b0', '#8ce0dc', '#f0fff4'), 6, 4); tinhthe(5.1, -2.35, .5, ('#e07c78', '#ffc0a8', '#fff4e0'), 6, 6); tinhthe(-.2, -5.2, .5, ('#e0a03c', '#ffdc80', '#fffae0'), 6, 7)
mang(2.5, -2.9, 1.15, '#ffd070', '#e8a070'); mang(-4.5, -1.9, .9, '#8cd4cc', '#f0cc98'); mang(-.3, -4.4, 1.2, '#f2b0a0', '#f2cc9c')
L1 = ongkhoi(1.35, -2.75, .55, .17, 2, 9, 1, 12); W.mark('suoi_a', *L1)
# ═════ b · hai trụ đá, rừng ống khói
W.zone('b')
for x, sd in ((.02, 51), (3.36, 57)):      # trụ đá: thớt đá tròn xếp chồng
    y = -.12
    for k, (a, h, p) in enumerate(((.50,.30,'tim'), (.42,.30,'lam'), (.44,.27,'hong'), (.37,.28,'dao'), (.40,.24,'lam'), (.33,.20,'mat'))): cuoi(x+.03*math.sin(k*2+sd), -2.95, a, h, a*.92, p, y=y, n=18, m=8, seed=sd+k, chan=False, van=.8); y += h*1.72
    W.block(x, -2.95, .5)
K = []
K += rung(-4.7, -3.9, [(0,0,.40,3.3,0), (.72,.25,.27,2.2,1), (-.70,.2,.28,1.9,2), (.25,.72,.20,1.2,0)], 61)
K += rung(5.6, -3.9, [(0,0,.42,3.5,2), (-.75,.15,.28,2.1,0), (.72,.2,.28,2.5,1), (-.25,.75,.18,1.1,1)], 71)
K += rung(-1.7, -6.9, [(0,0,.46,4.2,1), (.85,.1,.32,3.0,2), (-.85,.3,.30,2.3,0)], 81)
K += rung(2.2, -7.6, [(0,0,.5,4.6,0), (1.0,.2,.36,3.5,1), (-.95,.3,.30,2.7,2)], 91)
for i, k in enumerate((0, 4, 8, 11)): W.mark(f'khoi{i+1}', *K[k])
rung(-6.9, -1.7, [(0,0,.26,1.5,2), (.45,.15,.18,.9,0)], 101); rung(7.4, -1.9, [(0,0,.28,1.7,0), (-.5,.1,.19,1.0,1)], 107)
for x, z, s, p in ((-3.1,-2.35,.46,'lam'), (-3.0,-4.9,.7,'tim'), (4.35,-2.1,.40,'lam'), (4.7,-1.45,.24,'lam'), (-5.3,-1.35,.42,'lam'), (-2.2,-3.6,.36,'dao'), (.9,-4.6,.6,'hong'), (-8.2,-5.0,1.6,'dao'), (8.6,-6.2,1.8,'tim'), (-3.9,-8.8,1.6,'hong'), (5.3,-8.9,1.9,'mat')): cuoi(x, z, s, pal=p)
tinhthe(-3.75, -2.25, .5, ('#e0a03c', '#ffdc80', '#fffae0'), 7, 11); tinhthe(4.9, -2.45, .55, ('#3c90b0', '#8ce0dc', '#f0fff4'), 7, 12); tinhthe(-1.05, -3.5, .5, seed=13); tinhthe(-5.9, -2.1, .42, ('#e07c78', '#ffc0a8', '#fff4e0'), 6, 14)
mang(-4.6, -3.1, 1.5, '#5cb4c4', '#f0c89c'); mang(5.4, -3.0, 1.5, '#8cd4cc', '#f4d09c'); mang(-1.4, -4.6, 1.3, '#f2a890', '#f2cc9c'); mang(1.7, -3.3, 1.5, '#d8b4dc', '#f4d4b0')
# ═════ c · vách đá bánh kem
W.zone('c'); X0, X1, n = -.55, 6.1, 34; front = [(x, vach.ZF+.10*math.sin(x*.9+.4), 0, 1) for x in np.linspace(X0, X1, n)]
goc = lambda cx, cz, R, a0, a1, m: [(cx+R*math.cos(a), cz+R*math.sin(a), math.cos(a), math.sin(a)) for a in np.radians(np.linspace(a0, a1, m))]
zl, zr = front[0][1], front[-1][1]; vien = [(-1.25, -4.3, -1, 0), (-1.25, -3.8, -1, 0)]+goc(X0, zl-.7, .7, 180, 97, 6)+front+goc(X1, zr-.7, .7, 83, 0, 6)+[(6.8, -3.8, 1, 0), (6.8, -4.3, 1, 0)]
banh(vien[::-1], vach.LOP, chinh=True); W.block(2.78, -3.35, 4.1, 1.0)
for k in range(26):      # sỏi màu và tinh thể nằm kẹt trong lớp đá, như hạt cốm trên bánh
    x = -.4+6.3*((k*.618) % 1); lp = (1, 3, 5, 7)[k % 4]; y = sum(l[0] for l in vach.LOP[:lp])+vach.LOP[lp][0]*r.uniform(.3,.7); y += vach.song(x); s = r.uniform(.045,.085)
    if any(abs(x-a) < .72 and abs(y-b) < .36 for a, b in ((.95,1.44), (2.45,.61), (3.95,1.32))): continue
    W.add([ell((x, y, vach.mat(x, y)), s*1.25, s*.85, s*.7)], ('#6cc4cc', '#f08c78', '#9c88dc', '#ffc860')[k*7 % 4], 'stone', res=.3)
L2 = [(.5,'#c890a4',.10), (.34,'#ffe8c4',.14), (.5,'#f0a888',.10), (.3,'#a898d8',.06), (.5,'#fff0d4',.16), (.36,'#8cc4cc',.08), (.46,'#fbd090',.14), (.42,'#f4b4ac',.10), (.5,'#fff4e0',.16)]
banh(tronvien(3.9, -6.6, 2.5, 1.5, 36), L2, seed=2); banh(tronvien(-4.6, -4.5, 1.25, 1.05, 30), L2[:7], seed=5); banh(tronvien(-4.9, -4.6, .62, .55, 20), L2[2:5], seed=8, day=2.95)
banh(tronvien(-6.9, -2.5, .8, .7, 24), L2[1:4], seed=11); banh(tronvien(-1.9, -8.2, 1.9, 1.3, 30), L2[:6], seed=14); banh(tronvien(8.9, -4.6, 1.3, 1.2, 26), L2[:6], seed=17); banh(tronvien(-3.0, -2.35, .44, .38, 18), L2[3:6], seed=20, yk=.55)
for x, z, a in ((-4.6,-4.5,1.5), (-6.9,-2.5,.95), (-3.0,-2.35,.52), (8.9,-4.6,1.5)): W.block(x, z, a)
for x, z, s, p in ((-5.6,-1.5,.32,'mat'), (-3.9,-2.9,.42,'hong'), (-1.9,-3.9,.5,'tim'), (-1.75,-2.75,.24,'dao'), (6.9,-1.9,.5,'lam'), (6.1,-1.55,.26,'mat'), (-8.3,-5.2,1.5,'lam'), (.2,-9.5,1.6,'hong'), (-2.5,-5.6,.55,'mat')): cuoi(x, z, s, pal=p)
tinhthe(-2.15, -3.05, .46, ('#3c90b0', '#8ce0dc', '#f0fff4'), 6, 22); tinhthe(7.5, -2.5, .6, seed=23); tinhthe(-5.3, -2.5, .5, ('#e0a03c', '#ffdc80', '#fffae0'), 7, 24)
mang(-2.6, -3.3, 1.2, '#8cd4cc', '#f4d09c'); mang(-5.4, -2.9, 1.2, '#f2b0a0', '#f2cc9c'); mang(6.6, -1.9, 1.0, '#ffd070', '#f0b080')
L3 = ongkhoi(-3.55, -1.75, .5, .15, 1, 33, 1, 12); W.mark('suoi_c', *L3)
# ═════ chung: gợn cát, sỏi, đá nối khu, núi đá xa, trần nước
W.zone('all', 0)
for k, z in enumerate((-1.55,-2.1,-2.75,-3.5,-4.4,-5.4,1.32,1.72)):
    for x0 in np.arange(-25, 24, 5.6): x = x0+r.uniform(-.6,.6)+(k % 2)*2.6; gon(x, x+r.uniform(3.2,4.9), z+r.uniform(-.1,.1), ph=x0*.3+k*.5, h=.030+.006*max(0,-z-1), w=.15+.03*max(0,-z-1))
SP = list(PAL)[:5]
for x in np.arange(-25, 25.1, .62):
    z = r.uniform(-1.9,-.95) if r.random() < .62 else r.uniform(1.15,1.75); soi(float(x), z, r.uniform(.05,.12), SP[int(r.integers(5))])
for x, z, s, p in ((-6.1,-2.9,.9,'mat'), (-6.0,-5.9,1.5,'lam'), (6.2,-6.6,1.3,'dao'), (-18.9,-3.0,1.1,'mat'), (-20.6,-5.2,1.9,'dao'), (-22.6,-2.9,1.1,'hong'), (20.7,-6.4,1.8,'hong'), (22.6,-3.2,1.2,'tim'), (-21.4,-1.5,.5,'lam')): cuoi(x, z, s, pal=p)
for x, z, a, b in ((-30,-25,7,4.2), (-21,-30,8,4.6), (-15,-20,3.4,3.0), (-8,-28,7,4.4), (-3.5,-19,2.6,3.5), (1.5,-27,6,4.5), (8.5,-21,3.6,3.3), (14,-29,8,4.6), (19,-20,3.2,3.4), (25,-27,7,4.3), (33,-24,6,4)): cuoi(x, z, a, b, a*.7, 'xa', y=-1.0, n=20, m=9, chan=False, van=.5)
xs, zs = np.arange(-44, 44.1, 1.05), np.r_[np.arange(-4.5, -20, -.85), np.arange(-20, -56, -2.4)]; nx = len(xs)      # trần nước lung linh nhìn từ dưới lên
W.mesh([(float(x), 5.5+.10*math.sin(x*1.1+z*.6)+.08*math.sin(z*1.7-x*.5), float(z)) for z in zs for x in xs], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(len(zs)-1) for i in range(nx-1)], lambda P, n: mix(mix('#8ce4f0', '#b8f4f4', ss(nz3(P*np.array([1,1,.6]), .35), -.4, .4)), '#ffffff', ss(-np.abs(nz3(P*np.array([1,1,.7]), .75, 4)), -.16, -.02)*.95), 'glow', flip_to=(0,-1,0), bake=False, smooth_=True)
W.mountains('low', amp=.35); report() if 'LIST' in os.environ else None; W.zone('b'); W.mark('mantron', 1.69,1.62,-2.3); W.zone('c'); W.mark('vachda', 2.78,1.2,-2.3); W.zone('all', 0); W.finish(bake='nobake' not in sys.argv)
