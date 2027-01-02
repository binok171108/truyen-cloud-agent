# Chương 10 · Biển đông vui kỳ lạ.  a: rạn hải miên ống dưới nước trong (x -12) · b: vòm đá lớn và vườn hải miên (x 0) · c: bờ đá cát trống trơn, mỏm đá hình lưỡi nhô ra mặt nước (x 12)
# Kỷ Cam-bri: chưa có san hô kiểu ngày nay, chưa có rong to, cỏ, cây. Rạn là hải miên: ống, cốc, cành.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
import wild, dat as D
CAT = ['#f4e2cc', '#fff4e2', '#e8c8b8']
class The(World):
    def _terrain(self):      # cát đáy biển sáng, vách có vân lớp, bờ đá cát đỏ cam trống trơn
        super()._terrain(); P = K(V(self.terr)); x, y, z = P.T; Q = P*np.array([1,0,1]); a = nz3(Q, .22, 5); b = nz3(Q, .7, 9); e = nz3(Q, 1.7, 3); van = np.sin(y*5.2+1.3*a+.6*b)
        bi = mix(mix(CAT[0], CAT[1], ss(b, -.4, .5)), CAT[2], ss(e+.4*a, .15, .6)*.6); bi = mix(bi, mix('#8c84c4', '#e8a4a0', ss(van, -.5, .6)), ss(y, .35, 1.0)); bi = mix(bi, '#e8b8c0', ss(y, 2.6, 4.4)*.8)
        bo = mix(mix('#f6d6a8', '#ffecca', ss(b, -.4, .4)), '#f0b890', ss(e, .15, .55)*.6); bo = mix(bo, mix(mix('#e08c64', '#f8c48c', ss(van, -.5, .5)), '#c87c78', ss(-van+.4*e, .55, 1.0)*.6), ss(y+.10*e, .22, .7)); bo = mix(bo, mix('#b494c0', '#f2c0a8', ss(b+a, -.5, .5)), ss(y+.3*e, 3.0, 6)*.7)
        bo = mix(bo, mix('#9fe4d8', '#5cc8d4', ss(-y, .25, .7)), ss(-y, .14, .40)*(z < -1.2)*.9)
        self._col(self.terr, mix(bi, bo, ss(x+.12*np.sin(z*3), D.XV-.12, D.XV+.30)))
W = The('/home/user/book/ch10', zones=dict(a=-12, b=0, c=12), theme='reef', seed=104, path=None, ground=D.dat, theme_over=dict(density=0.0, flowers={}, hill=.55, ground=['#f6d6a8', '#ffecca', '#f0b890'], far=['#f0c49c', '#e8b094'], leaf=['#8c7ba6', '#b4a0b8', '#d8c0c0', '#f0dcc8'], grass=['#f2d6a0', '#e8c894', '#dcb488', '#d0a880'], mount=['#d8a098', '#f0c4a4', '#ffe4c8'], edge='#ffecca', beach=0, waterCol=['#54bcd8', '#8ce0ea', '#3ca0cc', '#f4ffff']))
import kho; kho.mo(W, 1.0); r = np.random.default_rng(104); G = W.h
W.zone('all', 0); W.sea(-60, 5.7, sand=tuple(CAT))
MAU = {'vang': ('#d07c34', '#ffc04c', '#fff2b4'), 'hong': ('#b04c8c', '#f490bc', '#ffe0f0'), 'ngoc': ('#2c869c', '#68ccc8', '#e0fff2'), 'tim': ('#6c54b4', '#b09cf0', '#f0e8ff'), 'cam': ('#c8584c', '#ff9c74', '#ffe4c4'), 'xa': ('#6cacd0', '#9cd0e0', '#d4f0f0')}
def thap(x, z, a): return min(G(W.x0+x+a*i, z+a*j) for i, j in ((0,0),(1,0),(-1,0),(0,1),(0,-1)))
# ───── hải miên: tiết diện tròn quét dọc thân cong, miệng loe rỗng. ds = (phần cao, hệ số bán kính)
DO = {'ong': ((0,.80),(.10,.66),(.35,.74),(.65,.90),(.90,1.0),(.97,1.12),(1.0,1.10)), 'coc': ((0,.34),(.08,.20),(.25,.30),(.50,.62),(.78,.92),(.95,1.06),(1.0,1.05)), 'chum': ((0,.85),(.12,.92),(.35,1.08),(.62,1.10),(.85,.92),(.96,.80),(1.0,.76))}
def mieng(x, z, h, a, pal='vang', kieu='ong', ng=(0,0), y=None, n=13, van=0, prof='stone', sd=None, bake=True):
    y = thap(x, z, a*.6)-.03 if y is None else y; sd = int(r.integers(99)) if sd is None else sd; ds = DO[kieu]; V_ = []; S = [(t, k) for t, k in ds]+[(.985,ds[-1][1]*.80), (.80,ds[-3][1]*.66), (.55,ds[-4][1]*.45)]
    for t, k in S:
        cx, cz = x+ng[0]*h*t**1.7+.03*h*math.sin(t*4+sd), z+ng[1]*h*t**1.7
        for i in range(n): q = 2*math.pi*i/n; rr = a*k*(1+(.09*(1 if i % 2 else -1) if van else 0)+.05*math.sin(3*q+sd+t*4)); V_.append((cx+rr*math.cos(q), y+h*t+.02*h*math.sin(q+sd)*(t > .9), cz+rr*math.sin(q)))
    m = len(S); V_.append((np.mean([v[0] for v in V_[-n:]]), y+h*.5, np.mean([v[2] for v in V_[-n:]]))); F_ = [(j*n+(i+1) % n, j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n) for j in range(m-1) for i in range(n)]+[((m-1)*n+(i+1) % n, (m-1)*n+i, len(V_)-1) for i in range(n)]
    c0, c1, c2 = MAU[pal]; M = len(ds)*n; TT = np.array([S[min(k//n, m-1)][0] for k in range(len(V_))]); TR = np.array([k >= M+n for k in range(len(V_))])
    def col(P, nn):
        t = np.clip((P[:,1]-y)/h, 0, 1); c = mix(mix(c0, c1, ss(t+nn[:,1]*.1+nz3(P, 3.0, sd)*.22, -.02, .55)), c2, ss(t, .78, 1.0)*.85); c = mix(c, c0, ss(nz3(P, 9, sd), .30, .46)*.55*(t < .92))
        return mix(c, c0, TR*.9) if len(P) == len(V_) else c
    W.mesh(V_, F_, col, prof, smooth_=True, bake=bake)
def cum(x, z, L, block=None):      # cụm hải miên: (dx, dz, cao, bán kính, màu, kiểu, nghiêng x, nghiêng z)
    for q in L: dx, dz, h, a, p, k = q[:6]; mieng(x+dx, z+dz, h, a, p, k, q[6:8] if len(q) > 6 else (dx*.16, dz*.10), van=k == 'coc', n=14 if a > .16 else 11)
    if block: W.block(x, z, *(block if isinstance(block, tuple) else (block,)))
def nhanh(x, z, s=.8, pal='cam', y=None, sd=1):      # hải miên cành: nhánh tròn chẻ đôi
    q = np.random.default_rng(sd); y = thap(x, z, .1)-.02 if y is None else y; L = []
    def di(p, d, l, a, k):
        e = tuple(p[i]+d[i]*l for i in range(3)); L.append(cap(p, e, a, a*.84))
        if k: [di(e, (d[0]*.7+s_*.55*math.cos(w), .85, d[2]*.7+s_*.55*math.sin(w)*.7), l*.80, a*.82, k-1) for w in (q.uniform(0, 3.1),) for s_ in (-1, 1)]
    for i in range(3): w = i*2.1+q.uniform(-.3,.3); di((x,y,z), (.45*math.cos(w), .9, .35*math.sin(w)), .30*s, .070*s, 2)
    c0, c1, c2 = MAU[pal]; W.add(L, lambda P, n: mix(mix(c0, c1, ss((P[:,1]-y)/s, 0, .6)), c2, ss((P[:,1]-y)/s, .7, 1.05)), 'stone', res=.24); W.block(x, z, .22*s)
def bong_(x, z, a, pal, y=None):      # hải miên quả bóng có múi
    y = thap(x, z, a*.5) if y is None else y; c0, c1, c2 = MAU[pal]; W.add([ell((x,y+a*.66,z), a,a*.80,a*.94)], lambda P, n: mix(mix(c0, c1, ss(n[:,1]+.5*np.cos(9*np.arctan2(P[:,2]-z,P[:,0]-W.x0*0-x)), -.9, .5)), c2, ss(n[:,1], .6, 1.0)*.8), 'stone', res=.5)
def gon(x0, x1, z, amp=.08, h=.03, w=.15, ph=0):      # sống cát thấp
    xs = np.arange(x0, x1+.01, .5); V_ = []
    for i, x in enumerate(xs): zz = z+amp*math.sin(x*1.1+ph)+.04*math.sin(x*2.7+ph*2); k = math.sin(math.pi*i/(len(xs)-1))**.5; g = G(W.x0+x, zz); V_ += [(x, g-.006, zz-w*.6), (x, g+h*k+.002, zz), (x, g-.006, zz+w*1.15)]
    W.mesh(V_, [(3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j) for i in range(len(xs)-1) for j in range(2)], lambda P, n: mix('#e6c4b0', '#fffaf0', ss(P[:,1]/h+n[:,2]*.5, .1, 1.1)), 'stone', flip_to=(0,1,0), smooth_=True, bake=False)
RAN = lambda c0, c1, c2: (lambda P, n: mix(mix(mix(c0, c1, ss(n[:,1]+n[:,2]*.2+nz3(P, 1.6)*.5, -.7, .5)), c2, ss(n[:,1]+nz3(P, 2.4)*.35, .45, 1.0)), '#8c84c4', ss(nz3(P, 1.1, 7), .22, .5)*.45))
def be(x, z, w, h, d, c=('#a0789c', '#f0b09c', '#ffe8cc'), tris=900, seed=1, y=None, chan=True):      # bệ rạn thấp, mặt trên bằng, nơi hải miên bám
    q = np.random.default_rng(seed); y = thap(x, z, min(w,d)*.5)-.06 if y is None else y; L = [ell(((k-(5-1)/2)*w*.42, h*.42*q.uniform(.85,1.1), q.uniform(-.2,.2)*d), w*.36,h*.58,d*.56) for k in range(5)]
    W.clay([(L, RAN(*c))], (x, y, z), voxel=.085, tris=tris, clay_amp=.02); chan and W.block(x, z, w*1.02, d*.72); return y+h*.92
# ═════ a · rạn hải miên ống vàng: một đàn ống cao như đàn phong cầm đứng trên bệ, hai bên là cốc và cành
W.zone('a')
t = be(2.75, -4.35, 1.95, .62, 1.05, tris=1500, seed=3)
for dx, dz, h, a, lx in ((-.05,-.15,3.55,.33,.02), (-.72,.05,2.75,.28,-.10), (.66,.0,3.0,.29,.11), (-1.25,.25,1.95,.23,-.20), (1.28,.18,2.15,.24,.20), (-.36,.46,1.65,.22,-.05), (.38,.52,1.95,.21,.06), (1.0,.58,1.15,.17,.16), (-.90,.66,1.05,.17,-.14), (.05,.74,.85,.15,.0)): mieng(2.75+dx, -4.35+dz, h, a, 'vang', 'ong', (lx, .03), y=t-.30, n=15)
W.mark('haimien', 2.75, 2.2, -4.0)
t = be(-4.6, -4.4, 1.5, .55, .9, seed=5); cum(-4.6, -4.4, [(-.7,0,1.15,.42,'cam','coc'), (.25,-.2,1.6,.52,'hong','coc'), (.95,.15,.9,.34,'tim','coc'), (-.15,.5,.6,.26,'cam','coc')])
cum(6.1, -3.5, [(0,0,1.45,.46,'ngoc','coc'), (-.7,.2,.95,.34,'tim','coc'), (.65,.25,1.05,.36,'ngoc','coc'), (.05,.6,.55,.22,'hong','coc')], (.95,.7))
cum(-.15, -5.4, [(0,0,1.7,.24,'hong','ong'), (-.5,.1,1.25,.20,'hong','ong'), (.45,.1,1.35,.21,'tim','ong'), (.0,.5,.8,.16,'hong','ong')], (.8,.6))
nhanh(.55, -3.3, .85, 'cam', sd=2); nhanh(5.0, -2.35, .72, 'hong', sd=4); nhanh(-5.9, -2.6, .95, 'ngoc', sd=5); nhanh(-1.55, -3.9, .9, 'ngoc', sd=8); nhanh(4.7, -6.2, 1.5, 'tim', sd=9)
for x, z, a, p in ((4.55,-2.95,.26,'tim'), (1.35,-2.95,.22,'ngoc'), (1.75,-2.75,.14,'hong'), (-5.25,-3.0,.24,'vang'), (-3.35,-3.55,.22,'ngoc'), (5.6,-2.05,.16,'cam'), (-.75,-3.2,.17,'tim'), (-6.9,-3.2,.34,'hong')): bong_(x, z, a, p); a > .2 and W.block(x, z, a)
t = be(-1.8, -8.4, 2.6, 1.2, 1.1, seed=7, chan=False); [mieng(-1.8+dx, -8.4+dz, h, a, p, k, y=t-.3) for dx, dz, h, a, p, k in ((-1.8,0,2.2,.34,'vang','ong'), (-1.0,-.2,2.9,.38,'vang','ong'), (0,0,1.5,.6,'hong','coc'), (1.3,0,2.4,.34,'cam','ong'), (2.0,.1,1.7,.30,'cam','ong'))]
t = be(-7.6, -6.8, 2.2, 1.0, 1.1, seed=9, chan=False); [mieng(-7.6+dx, -6.8+dz, h, a, p, k, y=t-.3) for dx, dz, h, a, p, k in ((-1.2,0,2.5,.36,'tim','ong'), (-.3,0,3.1,.40,'tim','ong'), (.9,.1,1.4,.58,'cam','coc'))]
t = be(6.9, -8.2, 2.4, 1.1, 1.1, seed=11, chan=False); [mieng(6.9+dx, -8.2+dz, h, a, p, k, y=t-.3) for dx, dz, h, a, p, k in ((-1.2,0,2.3,.36,'ngoc','ong'), (-.2,0,1.6,.62,'hong','coc'), (1.1,0,2.8,.38,'ngoc','ong'))]
for x, z, s, c in ((3.9,-2.45,.6,'#b4a4dc'), (-6.6,-1.85,.8,'#e8b4a8'), (.15,-4.2,.8,'#b4a4dc')): kho.dat(W, 'da', x, z, s, col=c)
# ═════ b · vòm đá lớn, vườn hải miên nhiều màu
W.zone('b'); VX, VZ, VW, VH = 1.25, -4.9, 2.55, 3.55
q = np.random.default_rng(12); L = []
for t in np.linspace(0, math.pi, 17): L.append(ell((math.cos(t)*VW, math.sin(t)**.86*VH*.88+.10*q.uniform(-1,1), q.uniform(-.12,.12)), .50+.16*abs(math.cos(t))+q.uniform(-.05,.08), .44+q.uniform(-.05,.09), .62+q.uniform(-.05,.1)))
L += [ell((-VW-.15,.35,0), .95,.62,.90), ell((VW+.2,.32,.05), 1.05,.66,.95), ell((-VW-.55,.2,.35), .6,.36,.55), ell((VW+.75,.2,.45), .55,.34,.5)]
def cvom(P, n): van = np.sin((P[:,1]+nz3(P, .8)*.5)*4.6); c = mix(mix('#8c68ac', '#ee9c8c', ss(n[:,1]*.5+n[:,2]*.45+nz3(P, 1.7)*.5, -.5, .5)), '#ffe2c0', ss(n[:,1]+nz3(P, 2.2)*.3, .35, 1.0)); c = mix(c, '#c47890', ss(van, .55, .95)*.35); return mix(c, '#74c8c4', ss(nz3(P, 1.5, 9)+n[:,1]*.25, .36, .6)*.75)
W.clay([(L, cvom)], (VX, thap(VX, VZ, 1)-.05, VZ), voxel=.10, tris=4200, prof='stone', clay_amp=.025); W.mark('vomda', VX, VH*.9, VZ+.3); W.block(VX-VW-.1, VZ, 1.25, .95); W.block(VX+VW+.2, VZ, 1.35, 1.0)
yv = lambda dx: math.sqrt(max(0, 1-(dx/VW)**2))**.86*VH*.88+.34
for dx, h, a, p, k in ((-1.55,.62,.25,'hong','coc'), (-.95,.85,.16,'vang','ong'), (-.62,1.05,.17,'vang','ong'), (-.25,.70,.15,'vang','ong'), (.45,.66,.30,'ngoc','coc'), (1.05,.52,.24,'tim','coc'), (1.65,.72,.15,'cam','ong'), (1.95,.5,.13,'cam','ong')): mieng(VX+dx, VZ+.12, h, a, p, k, (dx*.16, .06), y=yv(dx)-.16, van=k == 'coc')
for x, z, a, p, y in ((VX-VW-.45,VZ+.75,.24,'ngoc',.25), (VX+VW-.05,VZ+.85,.26,'vang',.38), (VX+VW+.95,VZ+.72,.20,'hong',.22), (VX-VW+.3,VZ+.72,.17,'hong',.62)): bong_(x, z, a, p, y)
cum(-4.9, -3.9, [(0,-.1,2.45,.33,'hong','ong'), (-.62,.05,1.85,.28,'tim','ong'), (.60,.05,1.95,.28,'cam','ong'), (-1.15,.25,1.25,.24,'ngoc','ong'), (.20,.45,1.20,.22,'vang','ong'), (-.35,.55,.90,.19,'hong','ong'), (.95,.5,.95,.19,'ngoc','ong')], (1.45,.85))
cum(-2.75, -4.55, [(0,0,1.15,.44,'tim','coc'), (.62,.25,.75,.30,'vang','coc'), (-.45,.35,.70,.28,'cam','coc')], (.9,.6))
cum(-6.55, -2.6, [(0,0,1.05,.36,'vang','coc'), (.5,.25,.65,.24,'hong','coc'), (-.5,.1,.8,.28,'ngoc','coc')], (.75,.5))
cum(4.25, -3.0, [(0,0,1.20,.20,'ngoc','ong'), (-.38,.1,.85,.17,'ngoc','ong'), (.36,.12,.95,.17,'vang','ong'), (.0,.36,.55,.14,'hong','ong')], (.62,.45))
t = be(5.05, -5.0, 1.15, .6, .8, seed=21, c=('#9478b8','#f0a89c','#ffe8cc')); cum(5.05, -4.95, [(0,-.1,3.0,.34,'vang','ong',-.05,0), (-.62,.1,2.2,.28,'hong','ong',-.10,0), (.55,.1,2.3,.28,'vang','ong',.06,0), (-.2,.55,1.35,.36,'ngoc','coc')]); nhanh(-3.6, -3.0, .85, 'cam', sd=12); nhanh(3.3, -3.4, .8, 'hong', sd=14); nhanh(-5.6, -2.1, .62, 'tim', sd=15); nhanh(-1.9, -3.5, .7, 'ngoc', sd=17)
for x, z, a, p in ((-2.45,-3.0,.22,'vang'), (-4.35,-2.45,.20,'ngoc'), (-3.1,-2.5,.15,'hong'), (3.0,-2.55,.17,'tim'), (4.9,-2.2,.16,'cam')): bong_(x, z, a, p); a > .2 and W.block(x, z, a)
t = be(-5.6, -8.0, 2.4, 1.1, 1.1, seed=13, chan=False); [mieng(-5.6+dx, -8.0+dz, h, a, p, k, y=t-.3) for dx, dz, h, a, p, k in ((-1.3,0,2.6,.38,'vang','ong'), (-.4,0,3.2,.42,'vang','ong'), (.8,0,1.6,.6,'ngoc','coc'), (1.7,.1,2.0,.32,'hong','ong'))]
kho.dat(W, 'vomda', 1.5, -10.6, 2.0, col='#9cb4dc')
for x, z, s, c in ((2.35,-2.95,.8,'#e8b4a8'), (-1.35,-2.95,.7,'#b4a4dc'), (-7.4,-2.0,.9,'#e8b4a8'), (.35,-3.15,.5,'#b4a4dc')): kho.dat(W, 'da', x, z, s, col=c)
# ═════ c · bờ trống: mỏm đá cát hình lưỡi nhô ra mặt nước, đồi trơ
W.zone('c'); W.water(-.9, 15.0, -10.5, -1.95, y=D.MAT_C, shore=1.1)
LA = [(.34,'#d8846c',.00), (.22,'#ffe2b8',.14), (.36,'#eea478',.02), (.20,'#b886a8',-.08), (.34,'#ffd49c',.12), (.24,'#e08c70',.0), (.30,'#fff0d0',.18)]
def luoi(tam_, day, seed=0, yk=1.0, doc=0., L=LA):      # khối đá nhiều lớp quét theo đường tâm (x, z, nửa rộng); đầu lưỡi tròn và chìa ra
    TM = np.array(tam_, float); ts = np.linspace(0, 1, 15); C = np.stack([np.interp(ts, np.linspace(0,1,len(TM)), TM[:,k]) for k in range(3)], 1); d = np.gradient(C[:,:2], axis=0); d /= np.linalg.norm(d, axis=1)[:,None]; nx = np.stack([-d[:,1], d[:,0]], 1)
    vong = [(C[i,0]+nx[i,0]*C[i,2], C[i,1]+nx[i,1]*C[i,2], nx[i,0], nx[i,1]) for i in range(len(C))]; e, th = C[-1], math.atan2(nx[-1,1], nx[-1,0]); vong += [(e[0]+e[2]*math.cos(th-g), e[1]+e[2]*math.sin(th-g), math.cos(th-g), math.sin(th-g)) for g in np.linspace(0, math.pi, 9)[1:-1]]; vong += [(C[i,0]-nx[i,0]*C[i,2], C[i,1]-nx[i,1]*C[i,2], -nx[i,0], -nx[i,1]) for i in range(len(C)-1, -1, -1)]
    n = len(vong); V_, CC, y = [], [], day; x0 = C[0,0]; Lx = abs(C[-1,0]-C[0,0]) or 1; cm = C[:,:2].mean(0)
    for li, (h, c, o) in enumerate(L):
        for q_ in (.06, .5, .94):
            for k, (x, z, a, b) in enumerate(vong): g = o*(1 if q_ == .5 else .55)+.05*math.sin(k*.9+li*1.7+seed)-.30*max(0, 1-(y-day)/.55)*(.6+.4*(k % 3 == 0)); hl = 1-doc*abs(x-x0)/Lx; V_.append((x+a*g, day+(y-day+h*q_)*yk*hl+.05*math.sin(x*1.4+seed), z+b*g)); CC.append(hexrgb(c))
        y += h
    for f in (.86, .5, .12):
        for k, (x, z, a, b) in enumerate(vong): j = min(k, n-1-k) if k < 15 or k > n-16 else 14; j = min(j, 14); hl = 1-doc*abs(x-x0)/Lx; V_.append((C[j,0]+(x-C[j,0])*f, day+(y-day)*yk*hl+.05*math.sin(x*1.4+seed)+.05*(1-f), C[j,1]+(z-C[j,1])*f)); CC.append(hexrgb('#fff0d0'))
    m = len(V_)//n; F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m-1) for i in range(n)]; CC = np.array(CC)
    def col(P, nn): c = CC if len(P) == len(CC) else CC[np.argmin(((P[:,None,:]-np.array(V_)[None])**2).sum(2), 1)]; sh = ss(np.abs(nn[:,1])*.6+nn[:,2]*.35+nz3(P, 2.2)*.3, -.5, .5); return np.clip(c*(.74+.34*sh)[:,None]+(1-sh)[:,None]*np.array(hexrgb('#6c54a0'))*.14, 0, 1)
    ob = W.mesh(V_, F_, col, 'stone', smooth_=True); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free(); return y*yk
luoi([(8.6,-5.6,2.1), (6.2,-5.1,1.75), (4.4,-4.55,1.25), (2.9,-4.0,.95), (1.75,-3.75,.72)], -.55, 1, 1.18, .30); W.mark('momcat', 2.9, 1.3, -3.4); W.block(5.3, -4.8, 4.6, 1.9)
luoi([(-7.0,-4.9,1.5), (-5.0,-4.6,1.1), (-3.9,-4.3,.75)], -.35, 5, .78, .35); W.block(-5.2, -4.6, 2.2, 1.3)
LX = [(.5,'#dca08c',.0), (.35,'#f4c8a4',.10), (.5,'#e4ac98',.0), (.45,'#f8d8b4',.12)]
for x0, z0, w, yk, sd in ((-.2,-19.5,2.6,1.25,8), (8.6,-17.5,1.3,2.5,9), (11.6,-20.0,3.0,1.5,11), (20,-17,2.6,2.3,12)): luoi([(x0-w,z0,w*.42), (x0-.2*w,z0-.2,w*.60), (x0+.5*w,z0,w*.66), (x0+w,z0,w*.5)], G(12+x0,z0)-.6, sd, yk, .12, L=LX)
luoi([(-4.3,-9.2,1.1), (-3.9,-7.9,1.35), (-3.5,-6.7,1.05)], -.3, 15, 1.75, .25); W.block(-3.8, -7.6, 1.5, 2.4)      # mấy núi bàn xa, vân lớp
for x, z, s, c in ((1.05,-2.35,1.0,'#f0b48c'), (.3,-3.1,1.3,'#d89484'), (-1.0,-2.5,.8,'#f4c8a0'), (4.9,-2.25,1.0,'#f0b48c'), (5.9,-1.9,.8,'#d89484')): kho.dat(W, 'da', x, z, s, col=c)
for x, z, s, c in ((-2.3,-4.6,1.1,'#e0a088'), (.1,-6.6,1.2,'#d8a498'), (7.2,-2.2,.9,'#f0b48c')): kho.dat(W, 'dongda', x, z, s, col=c)
for i in range(44):      # sỏi trên cát bờ
    x = -4.8+12*((i*.618) % 1); z = r.uniform(-1.5,-1.0) if i % 3 else r.uniform(1.15,1.75); s = r.uniform(.035,.085); W.add([ell((x, G(12+x,z)+s*.3, z), s*1.2,s*.62,s)], ('#e8a884','#ffe8c8','#c48c98','#f4c49c')[i % 4], 'stone', res=.3)
# ═════ chung dưới nước: gợn cát, sỏi, rạn xa, trần nước
W.zone('all', 0)
for k, z in enumerate((-1.5,-2.0,-2.6,-3.4,1.35,1.75)):
    for x0 in np.arange(-22, 2.5, 5.2): x = x0+r.uniform(-.5,.5)+(k % 2)*2.4; gon(x, min(4.9, x+r.uniform(2.6,4.2)), z+r.uniform(-.08,.08), ph=x0*.3+k*.6)
for i, x in enumerate(np.arange(-22, 4.9, .6)):
    z = r.uniform(-1.9,-1.05) if i % 3 else r.uniform(1.15,1.75); s = r.uniform(.04,.09); W.add([ell((float(x), G(float(x),z)+s*.3, z), s*1.2,s*.62,s)], ('#f0b0a0','#fff0dc','#b0a0d8','#8cd0cc')[i % 4], 'stone', res=.3)
for x, z, L in ((-6.0,-4.6,[(0,0,1.35,.25,'cam','ong'), (-.5,.1,1.0,.2,'cam','ong'), (.5,.1,.85,.2,'vang','ong')]), (-20.4,-3.6,[(0,0,1.9,.3,'vang','ong'), (-.6,.1,1.4,.25,'vang','ong'), (.6,.2,1.2,.45,'hong','coc')])): cum(x, z, L, (.8,.55))
wild.nenbien(W, -40, 1.5, z=-13.5, n=9, cols=('#a098d0', '#88b4dc', '#c0a0cc', '#7ca8d0'))
for i in range(15): x = -36+38*i/14+r.uniform(-.8,.8); z = r.uniform(-17,-12); mieng(x, z, r.uniform(2.6,5.0), r.uniform(.45,.8), 'xa', ('ong','ong','coc')[i % 3], y=G(x,z)-.2, n=10, bake=False)      # bóng ống xa mờ trong nước
xs, zs = np.arange(-46, D.XV-.2, 1.05), np.r_[np.arange(-4.5, -20, -.9), np.arange(-20, -50, -2.6)]; nx = len(xs)
W.mesh([(float(x), 5.7+.10*math.sin(x*1.1+z*.6)+.08*math.sin(z*1.7-x*.5), float(z)) for z in zs for x in xs], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(len(zs)-1) for i in range(nx-1)], lambda P, n: mix(mix('#94ecf2', '#c4faf4', ss(nz3(P*np.array([1,1,.6]), .35), -.4, .4)), '#ffffff', ss(-np.abs(nz3(P*np.array([1,1,.7]), .75, 4)), -.16, -.02)*.95), 'glow', flip_to=(0,-1,0), bake=False, smooth_=True)
W.mountains('mesa', amp=.55); W.finish(bake='nobake' not in sys.argv)
