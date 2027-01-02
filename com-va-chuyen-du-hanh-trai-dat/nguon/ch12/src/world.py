# Chương 12 · Thế giới của loài cá.  a: đồi cát lượn sóng dưới nước xanh thẫm (x -12) · b: thung lũng giữa hai dãy rạn đá nhiều bậc, nước lam ngọc (x 0) · c: bờ bùn nông ngập nắng, khúc cây trôi còn nguyên bộ rễ (x 12)
# Cả ba khu dưới nước. a trống, thấp, toàn đường cong; b dựng đứng, bậc thang hai bên; c trần nước sát đầu, bùn dốc lên tận mặt nước. Con cá là lưới riêng (animals.py).
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
import wild, dat as D
CATA, CATB, BUN = ['#8ca4dc', '#b8c8f0', '#6c86cc'], ['#ecdcc4', '#fdf2de', '#cfc2cc'], ['#c49a82', '#ecc99c', '#94748a']
class The(World):
    def _terrain(self):      # màu đáy: cát thẫm lam, cát kem, bùn hồng nâu
        super()._terrain(); P = K(V(self.terr)); x, y, z = P.T; Q = P*np.array([1,0,1]); a = nz3(Q, .22, 5); b = nz3(Q, .7, 9); e = nz3(Q, 1.7, 3)
        ca = mix(mix(CATA[0], CATA[1], ss(b+.5*np.sin(z*2.1+x*.5+a), -.6, .7)), CATA[2], ss(e+.4*a, .15, .6)*.5); ca = mix(ca, '#7488cc', ss(-z, 9, 26)*.7)
        cb = mix(mix(CATB[0], CATB[1], ss(b, -.4, .5)), CATB[2], ss(e+.4*a, .15, .6)*.6); cb = mix(cb, '#8cc4d4', ss(-z, 9, 26)*.6)
        cc = mix(mix(BUN[0], BUN[1], ss(b+.4*a, -.5, .5)), BUN[2], ss(e-.3*b, .10, .6)*.55); cc = mix(cc, '#f4dca4', ss(y, 1.0, 2.9)*.6)
        self._col(self.terr, mix(mix(ca, cb, ss(x+.3*np.sin(z), -7.4, -5.4)), cc, ss(x+.3*np.sin(z*1.3), 6.4, 8.6)))
W = The('/home/user/book/ch12', zones=dict(a=-12, b=0, c=12), theme='desert', seed=121, path=None, ground=D.dat, theme_over=dict(density=0.0, flowers={}, hill=.5, ground=CATB, far=['#8cb4dc', '#a8cce4'], leaf=['#8c7ba6', '#b4a0b8', '#d8c0c0', '#f0dcc8'], grass=['#f2d6a0', '#e8c894', '#dcb488', '#d0a880'], mount=['#6c9cd0', '#8cb8dc', '#b4d8e8'], edge='#fdf2de', beach=0))
import kho; kho.mo(W, 1.0); r = np.random.default_rng(121); G = W.h
W.zone('all', 0); W.sea(-60, 60, sand=tuple(CATB))
def thap(x, z, a): return min(G(W.x0+x+a*i, z+a*j) for i, j in ((0,0),(1,0),(-1,0),(0,1),(0,-1)))
# ───── đồi cát: sống đồi lượn theo x, sườn trước thoải có vân gợn, sườn sau dốc
def doi(x0, x1, z, h, truoc, sau=1.1, c=('#5c78c8', '#8ca8e4', '#dce6fc'), ph=0., nx=34, nz=13, bake=True, cung=.9, chan=True):
    V_, H = [], []; xs = np.linspace(x0, x1, nx)
    for i, x in enumerate(xs):
        u = i/(nx-1); m = math.sin(math.pi*u)**.72; zc = z-cung*(1-4*(u-.5)**2)*.8+.35*math.sin(x*.9+ph); hh = h*m*(1+.12*math.sin(x*1.3+ph*2)); tr = truoc*(.45+.55*m)
        for j in range(nz+3):
            if j <= nz: t = j/nz; zz = zc+tr*(1-t); y = hh*(t**1.55*(1-.10*t))/.90+(.016*h if j % 2 else -.006*h)*math.sin(math.pi*t)*m
            else: t = (j-nz)/2; zz = zc-sau*t*m-.02; y = hh*(1-t)**1.2
            V_.append((float(x), max(G(W.x0+x, zz)-.05, -.2)*(1-.0)+y, float(zz))); H.append((t if j <= nz else 1-t*.9, j % 2 if j <= nz else .4))
    H = np.array(H); n = nz+3; c0, c1, c2 = c
    def col(P, nn): q = H if len(P) == len(H) else H[np.argmin(((P[:,None]-np.array(V_)[None])**2).sum(2), 1)]; k = mix(c0, c1, ss(q[:,0]+.25*nz3(P, .8, 4), .0, .62)); k = mix(k, c2, ss(q[:,0], .66, 1.0)*.9); return mix(k, c2, q[:,1]*.38*ss(q[:,0], .05, .5))
    W.mesh(V_, [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(nx-1) for j in range(n-1)], col, 'stone', flip_to=(0,1,0), smooth_=True, bake=bake)
    if chan: W.block((x0+x1)/2, z-.2, (x1-x0)*.36, .8)
def gon(x0, x1, z, amp=.08, h=.03, w=.15, ph=0, c=('#8c9cd4', '#f0f2ff')):      # gợn cát thấp
    xs = np.arange(x0, x1+.01, .5); V_ = []
    for i, x in enumerate(xs): zz = z+amp*math.sin(x*1.1+ph)+.04*math.sin(x*2.7+ph*2); k = math.sin(math.pi*i/(len(xs)-1))**.5; g = G(W.x0+x, zz); V_ += [(x, g-.006, zz-w*.6), (x, g+h*k+.002, zz), (x, g-.006, zz+w*1.15)]
    W.mesh(V_, [(3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j) for i in range(len(xs)-1) for j in range(2)], lambda P, n: mix(c[0], c[1], ss(P[:,1]/h+n[:,2]*.5, .1, 1.1)), 'stone', flip_to=(0,1,0), smooth_=True, bake=False)
MAU = {'dao': ('#c8645c', '#f4a07c', '#ffe4c0'), 'hong': ('#b0548c', '#ee94b8', '#ffe2ec'), 'vang': ('#cc8434', '#f8c868', '#fff4c8'), 'tim': ('#7460b8', '#b4a4ee', '#f0eaff'), 'ngoc': ('#3c8ca8', '#80cccc', '#e4fff4')}
def ong(DS, mau, n=6):      # nhiều ống cong liền một lưới: DS = [(các điểm, các bán kính)], đầu ống khum tròn
    V_, F_ = [], []
    for P_, R_ in DS:
        P_ = np.array(P_, float); T = np.gradient(P_, axis=0); T /= np.linalg.norm(T, axis=1)[:,None]; e = T[len(P_)-1]*R_[-1]*.8; P_ = np.vstack([P_, P_[-1]+e]); T = np.vstack([T, T[-1]]); R_ = list(R_)+[R_[-1]*.5]; b = len(V_); h = np.array([0,0,1.]) if abs(T[0][2]) < .8 else np.array([1.,0,0])
        for p, t, q in zip(P_, T, R_): u = np.cross(t, h); u /= np.linalg.norm(u); v = np.cross(t, u); V_ += [tuple(p+(u*math.cos(k*6.2832/n)+v*math.sin(k*6.2832/n))*q) for k in range(n)]
        F_ += [(b+i*n+k, b+i*n+(k+1) % n, b+(i+1)*n+(k+1) % n, b+(i+1)*n+k) for i in range(len(P_)-1) for k in range(n)]; V_.append(tuple(P_[-1]+e*.5)); F_ += [(b+(len(P_)-1)*n+k, b+(len(P_)-1)*n+(k+1) % n, len(V_)-1) for k in range(n)]
    return W.mesh(V_, F_, mau, 'stone', smooth_=True)
def hue(x, z, h=1.5, pal='dao', y=None, s=1.0, ng=.12, sd=1, tay=7):      # huệ biển: cuống đốt cong mềm, đài tròn, chùm tay lông uốn ra như đoá hoa
    y = thap(x, z, .1)-.03 if y is None else y; c0, c1, c2 = MAU[pal]; q = np.random.default_rng(sd); a0 = q.uniform(0, 6.28); dx, dz = ng*math.cos(a0)*h, ng*.5*math.sin(a0)*h; ct = (x+dx, y+h, z+dz)
    th = [(x+dx*t**1.6+.05*h*math.sin(t*5+sd)*(1-t), y+h*t, z+dz*t**1.6) for t in np.linspace(0, 1, 9)]; DS = [(th, [(.050 if i % 2 else .033)*s*(1.5 if i == 0 else 1) for i in range(8)]+[.060*s])]
    for k in range(3): w = a0+k*2.1; DS.append(([(x, y+.08, z), (x+.09*s*math.cos(w), y+.05, z+.08*s*math.sin(w)), (x+.18*s*math.cos(w), y-.01, z+.15*s*math.sin(w))], [.030*s, .024*s, .014*s]))
    DS.append(([(ct[0], ct[1]-.05*s, ct[2]), (ct[0], ct[1], ct[2]), (ct[0], ct[1]+.06*s, ct[2])], [.045*s, .094*s, .100*s]))
    for k in range(tay):
        w = a0+k*6.283/tay; rr = .30*s*q.uniform(.85, 1.1); p = curve([(ct[0]+math.cos(w)*rr*f, ct[1]+(.05+g)*s, ct[2]+math.sin(w)*rr*f*.9) for f, g in ((.12,.0), (.50,.13), (.92,.36), (.96,.50), (.78,.60))], 2); DS.append((p, list(np.linspace(.036, .017, len(p))*s)))
    ong(DS, lambda P, n: np.where((P[:,1] < ct[1]-.01)[:,None], mix(c0, c1, ss((P[:,1]-y)/h+n[:,1]*.2+.15*np.sin(P[:,1]*40), .1, 1.0)), mix(mix(c0, c1, ss(P[:,1]-ct[1], -.02*s, .22*s)), c2, ss(P[:,1]-ct[1], .30*s, .62*s))))
def khom(x, z, L, block=.3):
    for i, (dx, dz, h, p, s) in enumerate(L): hue(x+dx, z+dz, h, p, s=s, sd=int(abs(x*7+z*3))+i*5)
    block and W.block(x, z, block)
# ═════ a · đồi cát lượn sóng
W.zone('a')
doi(-8.2, -.4, -3.9, 1.25, 1.55, ph=.3); doi(-1.2, 6.6, -5.5, 2.35, 2.35, ph=1.7, nx=40, nz=17); W.mark('doicat', 2.9, 2.2, -5.9)
doi(-10.5, 1.8, -7.6, 3.0, 2.9, ph=2.6, c=('#5480cc', '#7c9ce0', '#b8d0f8'), nx=28, chan=False); doi(.4, 8.2, -10.5, 4.3, 3.6, ph=.9, c=('#5088d0', '#7098e0', '#a4c4f4'), nx=30, chan=False); doi(-20, 3, -14, 5.9, 4.2, ph=4.0, c=('#4c88d0', '#68a0e0', '#94c0f0'), nx=26, nz=9, bake=False, chan=False); doi(-9, 8, -20, 7.2, 5, ph=5.0, c=('#4c90d4', '#64a4e0', '#8cc0ee'), nx=26, nz=7, bake=False, chan=False)
for x, z, s, c in ((-4.9,-2.35,1.3,'#8c84c4'), (-5.5,-2.0,.8,'#b0a4dc'), (6.5,-2.3,1.0,'#9c8cc8'), (.35,-3.1,.7,'#a89cd8'), (-1.1,-2.85,.55,'#c4b4e4'), (5.9,-1.9,.9,'#8c94d0'), (2.3,-2.95,.5,'#c4b4e4')): kho.dat(W, 'da', x, z, s, col=c)
kho.dat(W, 'dongda', -3.3, -2.95, .9, col='#9c90cc'); kho.dat(W, 'dongda', 6.6, -3.0, 1.2, col='#8c88c8')
khom(-4.2, -2.65, [(0,0,1.75,'dao',1.1), (.42,.12,1.25,'vang',.9), (-.40,.10,1.05,'hong',.85)], .35); khom(6.1, -3.5, [(0,-.1,1.95,'hong',1.15), (-.45,.08,1.35,'dao',.95), (.42,.14,1.0,'vang',.8)], .38); khom(1.3, -3.2, [(0,0,1.15,'vang',.85), (.34,.1,.8,'dao',.7)], .22); khom(-6.1, -3.1, [(0,0,1.5,'tim',1.0), (.4,.1,1.05,'hong',.85)], .3); khom(-2.2, -4.5, [(0,0,1.3,'tim',.9), (.35,0,.95,'dao',.75)], 0)
for k, z in enumerate((-1.35,-1.75,-2.2,1.30,1.70)):
    for x0 in np.arange(-8.4, 5.0, 4.6): x = x0+r.uniform(-.4,.4)+(k % 2)*1.9; gon(x, x+r.uniform(2.6,3.8), z+r.uniform(-.06,.06), ph=x0*.3+k*.6, h=.036)
# ═════ b · hai dãy rạn đá nhiều bậc ôm một thung lũng
W.zone('b'); DAI = [('#7c5ca8', '#b488c8'), ('#c8708c', '#f0a89c'), ('#9468b0', '#cc9ccc'), ('#dc8c84', '#fcc8a8')]
def thot(x, z, a, b, h, seed=0, y=None, n=24, lop=3, xa=0., chan=True, mep=.10, bake=True):      # một bậc đá: khối tròn dẹt nhiều lớp, mép lớp phình ra, mặt trên phẳng phủ cát kem
    y = thap(x, z, min(a,b)*.7)-.12 if y is None else y; V_, L = [], []; hl = h/lop
    def vong(k, yy, tag):
        for i in range(n): t = 2*math.pi*i/n; c, s = math.cos(t), math.sin(t); q = (abs(c)**2.7+abs(s)**2.7)**(-1/2.7)*(1+.05*math.sin(3*t+seed)+.035*math.sin(5*t+seed*2.1)+.02*math.sin(7*t+yy*3)); V_.append((x+a*k*q*c, yy, z+b*k*q*s)); L.append(tag)
    for j in range(lop):
        o = mep*(.4+.6*math.sin(seed*1.7+j*2.1)**2); vong(1.05-.045*j-.02, y+hl*j+.02, j); vong(1.05-.045*j+o, y+hl*(j+.32), j); vong(1.05-.045*j+o*.9, y+hl*(j+.74), j); vong(1.05-.045*j-.03, y+hl*(j+.97), j)
    vong(.93-.045*lop+.06, y+h+.05, 9); vong(.55, y+h+.085, 9); m = len(V_)//n; V_.append((x, y+h+.095, z)); L.append(9); L = np.array(L)
    F_ = [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(m-1) for i in range(n)]+[((m-1)*n+i, len(V_)-1, (m-1)*n+(i+1) % n) for i in range(n)]; PV = np.array(V_)
    def col(P, nn):
        t = L if len(P) == len(L) else L[np.argmin(((P[:,None]-PV[None])**2).sum(2), 1)]; c = np.zeros((len(P), 3)); g = ss(nn[:,1]*.8+nn[:,2]*.25+nz3(P, 1.9, seed)*.5, -.7, .6)
        for j in range(lop): u, v = DAI[(j+seed) % 4]; mk = t == j; c[mk] = mix(u, v, g[mk])
        c = mix(c, '#7cc8c4', ss(nz3(P, 1.3, seed+4)+nn[:,1]*.2, .28, .55)*.55); tr = mix('#f4d8c8', '#fff6e0', ss(nz3(P, 1.6, 3), -.4, .5)); c = np.where((t == 9)[:,None], tr, c); return mix(c, '#84c4e0', np.full(len(P), xa))
    ob = W.mesh(V_, F_, col, 'stone', smooth_=True, bake=bake)
    if chan: W.block(x, z, a*1.02, b*.98)
    return y+h+.06
BAC = {}
for ten, x, z, a, b, h, sd in (('p1',3.7,-4.35,1.35,.95,.85,1), ('p2',5.5,-5.3,1.75,1.3,1.95,2), ('p3',7.2,-6.5,2.0,1.6,3.25,3), ('p4',4.4,-7.9,1.7,1.3,2.9,6), ('p5',7.4,-9.3,2.4,1.8,4.6,4), ('t1',-4.1,-4.5,1.25,.9,.75,5), ('t2',-5.6,-5.6,1.6,1.25,1.75,8), ('t3',-4.4,-7.6,1.6,1.3,2.5,7), ('t4',-7.2,-8.3,2.1,1.7,3.9,9)): BAC[ten] = (x, z, thot(x, z, a, b, h, sd, lop=max(2, round(h/.62)), n=22 if a < 1.9 else 26), a, b)
for x, z, a, b, h, sd, q in ((-1.9,-12.5,1.7,1.5,2.2,11,.35), (2.2,-13.5,1.6,1.4,3.0,12,.40), (-5.6,-14,2.6,2,4.6,13,.45), (10.6,-14.5,3.2,2.2,6.0,14,.50), (-.6,-19,2.8,2.2,3.6,15,.62), (5.2,-20,3.4,2.4,5.2,16,.66), (-10.5,-20,3.6,2.4,6.2,17,.66)): thot(x, z, a, b, h, sd, lop=3, n=18, xa=q, chan=False, bake=False)
W.mark('cagiap', 1.3, 1.5, -2.8)
def tren(ten, mon, dx, dz, s, **k): x, z, y, *_ = BAC[ten]; kho.dat(W, mon, x+dx, z+dz, s, y=y-.03, **k)
for t in (('p1','sanhonao',-.55,.25,.85,dict(col='#f0b45c')), ('p1','quatbien',.45,-.05,1.15,dict(col='#f0788c')), ('p1','sanhonao',.1,.45,.5,dict(col='#e88ca4')), ('p2','sanho',-.7,.35,1.25,dict(col='#f4a04c')), ('p2','sanhonao',.35,.5,.95,dict(col='#a48ce0')), ('p3','quatbien',-.7,.5,1.6,dict(col='#f08c5c')), ('p3','sanho',.5,.5,1.3,dict(col='#f078a0')), ('p4','sanho',0,.4,1.4,dict(col='#f4a04c')), ('t1','sanho',.35,.15,1.15,dict(col='#f0788c')), ('t1','sanhonao',-.40,.25,.8,dict(col='#f0c060')), ('t2','quatbien',.55,.35,1.35,dict(col='#f4a04c')), ('t2','sanhonao',-.35,.4,.95,dict(col='#e88ca4')), ('t3','quatbien',.5,.3,1.5,dict(col='#b488e0'))): tren(*t[:5], **t[5])
for t, dx, dz, h, p, s in (('p2',.95,.2,1.35,'dao',1.0), ('p3',-.1,.2,1.5,'vang',1.1), ('t2',-.9,.1,1.25,'hong',1.0), ('t3',-.4,.3,1.5,'vang',1.1), ('t4',.6,.5,1.6,'dao',1.2)): hue(BAC[t][0]+dx, BAC[t][1]+dz, h, p, y=BAC[t][2]-.04, s=s, sd=int(h*9))
for x, z, s, c in ((2.15,-3.5,.9,'#c890b8'), (-2.75,-3.75,.8,'#e0a098'), (5.3,-3.2,.9,'#b088cc'), (-5.6,-3.1,1.0,'#c890b8'), (-6.3,-2.4,.7,'#e0a098'), (6.3,-2.5,.8,'#e0a098')): kho.dat(W, 'da', x, z, s, col=c)
kho.dat(W, 'sanho', 2.75, -3.1, .8, col='#f0788c'); kho.dat(W, 'sanhonao', -3.3, -3.2, .75, col='#8cc8b8'); kho.dat(W, 'haiquy', 5.0, -2.5, .9, col='#f29ab0'); kho.dat(W, 'saobien', -4.6, -2.3, 1.2, col='#f4945c'); kho.dat(W, 'saobien', 4.0, -1.5, 1.0, col='#e8789c')
for k, z in enumerate((-1.6,-2.3,1.35)):
    for x0 in np.arange(-5.5, 5.0, 5.0): x = x0+r.uniform(-.4,.4)+(k % 2)*1.9; gon(x, x+r.uniform(2.4,3.6), z, ph=x0*.3+k, c=('#d4c0bc', '#fffaf0'))
# ═════ c · bờ bùn nông, khúc cây trôi còn nguyên bộ rễ
W.zone('c')
GO = lambda P, n: mix(mix(mix('#7c5468', '#b8866c', ss(n[:,1]+n[:,2]*.3+nz3(P*np.array([.5,2,2]), 2.2)*.6, -.7, .5)), '#f0c894', ss(n[:,1]+nz3(P, 3)*.25, .45, 1.0)), '#8c6478', ss(np.sin(P[:,1]*15+P[:,2]*11+3*nz3(P, 1.4)), .55, .95)*.45)
def ngoan(a, b, n=8, amp=.1, sd=0): a, b = np.array(a, float), np.array(b, float); return [tuple(a+(b-a)*t+np.array([math.sin(t*6+sd), .8*math.sin(t*5+sd*2), math.cos(t*7+sd)])*amp*math.sin(math.pi*t)) for t in np.linspace(0, 1, n)]
GX, GY, GZ = 3.60, 1.12, -3.75; d = np.array([-.64, .22, -.72]); d /= np.linalg.norm(d); TH = [tuple(np.array([GX, GY, GZ])+d*t+np.array([0, .10*math.sin(t*.9), 0])) for t in np.linspace(0, 6.6, 10)]; RA = [.46, .42, .40, .385, .37, .355, .34, .32, .30, .27]
L = [cap(p, q, a, b) for p, q, a, b in zip(TH, TH[1:], RA, RA[1:])]+[cap(TH[4], tuple(np.array(TH[4])+[.15,.75,.35]), .17, .11), cap(TH[6], tuple(np.array(TH[6])+[-.35,.55,.45]), .15, .09), cap(TH[2], tuple(np.array(TH[2])+[-.30,-.30,.55]), .16, .10)]
W.clay([(L, GO)], (0,0,0), voxel=.085, tris=1900, prof='stone', clay_amp=.02)
u = np.cross(d, [0,1,0]); u /= np.linalg.norm(u); v = np.cross(u, d); L = [ell((GX+.10, GY-.02, GZ+.05), .50, .56, .50)]; q = np.random.default_rng(5)
for k in range(13):      # bộ rễ toả tròn quanh gốc như vành mặt trời
    w = k*6.283/13+q.uniform(-.12,.12); R1 = q.uniform(1.15, 1.75); c0 = np.array([GX, GY, GZ])-d*.18; p = [c0+(u*math.cos(w)+v*math.sin(w))*R1*t-d*(.42*t-.35*t*t)*(.7+.5*(k % 3)/2)+np.array([0, .10*math.sin(t*5+k), 0])*t for t in np.linspace(.16, 1, 6)]
    p = [np.array([a[0], max(a[1], G(12+a[0], a[2])-.06), a[2]]) for a in p]; L += [cap(tuple(a), tuple(b), .150*(1-.15*i), .150*(1-.15*(i+1))) for i, (a, b) in enumerate(zip(p, p[1:]))]
    if k % 2 == 0: e = p[3]+(p[4]-p[3])*.3; L.append(cap(tuple(e), tuple(e+np.array([.18*math.cos(w*2), .22*math.sin(w*3), .24])), .065, .025))
W.clay([(L, GO)], (0,0,0), voxel=.065, tris=3400, prof='stone', clay_amp=.015); W.mark('bobun', GX, GY+.3, GZ+.5); W.block(GX, GZ+.1, 1.25, 1.0); W.block(1.7, -5.9, 2.0, .7, yaw=-48)
def re(x, z, n=6, R=.9, sd=1):      # rễ ngoằn ngoèo nửa chìm trong bùn
    q = np.random.default_rng(sd); DS = []
    for k in range(n): w = q.uniform(0, 6.28); x1, z1 = x+R*math.cos(w), z+R*.6*math.sin(w); cao = q.uniform(.5, 1.2); DS.append(([(a, G(12+a, b)+.02+.16*math.sin(math.pi*t)*cao, b) for t in np.linspace(0,1,8) for a, b in ((x+(x1-x)*t+.07*math.sin(t*9+k), z+(z1-z)*t+.06*math.cos(t*8+k)),)], list(np.linspace(.060, .022, 8))))
    ong(DS, GO)
re(-7.6, -2.9, 6, .9, 3); re(5.9, -2.35, 7, 1.1, 4); re(-2.3, -3.9, 5, .9, 6); re(.6, -3.6, 5, .7, 8); re(4.5, -1.75, 4, .7, 9); W.block(-7.6, -2.9, .5); W.block(5.9, -2.35, .5)
def bun(x, z, a, h, b=None, c=('#a07c84', '#d8a888', '#fbdcae'), y=None):      # gò bùn mềm bóng nước
    y = G(12+x, z) if y is None else y; W.add([ell((x, y-.03, z), a, h, b or a*.62), ell((x+a*.55, y-.03, z+.06), a*.6, h*.7, (b or a*.62)*.7)], lambda P, n: mix(mix(c[0], c[1], ss(n[:,1]+.35*nz3(P, 2.2), -.1, .75)), c[2], ss(n[:,1], .72, 1.0)*.8), 'stone', res=.34)
for x, z, a, h in ((-3.9,-3.3,1.1,.34), (-.9,-3.4,.95,.26), (2.0,-3.2,.8,.24), (5.6,-3.4,1.2,.42), (-6.2,-2.0,.9,.26), (-1.6,-5.2,1.5,.45), (-4.9,-5.6,1.8,.55), (1.9,-7.3,1.8,.5), (6.2,-5.6,1.7,.55), (-.2,1.62,.7,.09), (3.6,1.7,.8,.09), (-3.6,1.7,.7,.08), (.45,-1.05,.62,.12)): bun(x, z, a, h)
for x, z, s, c in ((-.3,-2.6,.75,'#b08c9c'), (-2.9,-2.75,.6,'#dcb090'), (1.05,-2.85,.55,'#b08c9c'), (4.9,-2.6,.7,'#dcb090'), (-6.4,-3.4,1.2,'#a88494'), (6.9,-2.6,1.1,'#a88494')): kho.dat(W, 'da', x, z, s, col=c)
kho.dat(W, 'khucgo', -4.3, -4.2, 1.15, yaw=-18, col='#b08068', nam=False); kho.dat(W, 'dongda', -6.9, -4.7, 1.1, col='#a88494')
for k, z in enumerate((-1.45,-2.05,1.3)):
    for x0 in np.arange(-5.5, 5.0, 4.4): x = x0+r.uniform(-.4,.4)+(k % 2)*1.9; gon(x, x+r.uniform(2.2,3.4), z, ph=x0*.3+k, h=.026, c=('#b08878', '#fce4b8'))
# ═════ chung: sỏi cuội, trần nước
W.zone('all', 0)
SO = (('#8c90cc','#dcd8f4','#a4b4e4','#e8b8b4'), ('#f0b0a0','#fff0dc','#b0a0d8','#8cd0cc'), ('#a88494','#f8dcb4','#c89880','#dcb0a0'))
for i, x in enumerate(np.arange(-20.5, 20.6, .74)):
    k = 0 if x < -6 else 1 if x < 7 else 2; z = r.uniform(-2.0,-1.0) if i % 3 else r.uniform(1.15,1.8); s = r.uniform(.035,.095); W.add([ell((float(x), G(float(x),z)+s*.3, z), s*1.25,s*.62,s)], SO[k][i % 4], 'stone', res=.2)
for x, z, s, c in ((-18.9,-5.2,1.2,'#9c90cc'), (-5.9,-3.4,1.0,'#a48cc8'), (18.9,-3.9,1.2,'#b08c9c')): kho.dat(W, 'dongda', x, z, s, col=c)
def tran(x0, x1, y, zs, c, doc=None, buoc=1.4, f=.75, am=.10):      # mặt nước nhìn từ dưới lên: gợn trắng lấp loáng
    xs = np.arange(x0, x1+.01, buoc); nx = len(xs); W.mesh([(float(x), y+(doc(x) if doc else 0)+am*math.sin(x*1.1+z*.6)+am*.8*math.sin(z*1.7-x*.5), float(z)) for z in zs for x in xs], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(len(zs)-1) for i in range(nx-1)], lambda P, n: mix(mix(c[0], c[1], ss(nz3(P*np.array([1,1,.6]), .35), -.4, .4)), c[2], ss(-np.abs(nz3(P*np.array([1,1,.7]), f, 4)), -.15, -.02)*.95), 'glow', flip_to=(0,-1,0), bake=False, smooth_=True)
ZT = np.r_[np.arange(-4.5, -20, -1.1), np.arange(-20, -50, -3.)]
tran(-46, -6, D.TRAN, ZT, ('#5c9ce0', '#8cc4f2', '#e4f6ff')); tran(-6.3, 7.6, D.TRAN, ZT, ('#7cdce4', '#b4f2ee', '#ffffff')); tran(7.2, 42, D.TRAN_C, np.r_[np.arange(.5, -14, -1.0), np.arange(-14, -40, -3.)], ('#a8dcc4', '#f0f0b8', '#fffdf0'), buoc=1.1, f=1.1, am=.05)
W.mountains('dunes', amp=.4); W.finish(bake='nobake' not in sys.argv)
