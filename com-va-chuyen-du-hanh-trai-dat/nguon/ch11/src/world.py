# Chương 11 · Biển ốc anh vũ và cây rêu đầu tiên.  a: vườn san hô có tháp nhiều tầng dưới nước (x -18) · b: bờ đá ướt, tảng đá rêu, ba vũng nước (x 0) · c: vịnh cực nam, vách băng mặt phẳng có sọc cột (x 18)
# Kỷ Ô-đô-vích: san hô tổ ong, san hô sừng. Trên bờ chỉ có đá; rêu là đồ động (props) chỉ bám sát mép nước.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
import wild, hinh as H
CAT = ['#f0dccb', '#fff6e6', '#dcc4cc']
class The(World):
    def h(self, x, z): w = self.waters; self.waters = [q for q in w if q[0] < 9]; y = super().h(x, z); self.waters = w; return y      # vịnh khu c tự có đáy thoải riêng
    def _terrain(self):
        super()._terrain(); P = K(V(self.terr)); x, y, z = P.T; Q = P*np.array([1,0,1]); a = nz3(Q, .22, 5); b = nz3(Q, .7, 9); e = nz3(Q, 1.7, 3); van = np.sin(y*4.4+1.1*a+.8*b)
        bi = mix(mix(CAT[0], CAT[1], ss(b, -.4, .5)), CAT[2], ss(e+.4*a, .15, .6)*.6); bi = mix(bi, mix('#7c86c8', '#c8a0cc', ss(van, -.5, .6)), ss(y, .35, 1.0)); bi = mix(bi, '#d8b8dc', ss(y, 2.6, 4.4)*.8)
        bo = mix(mix('#c49cc8', '#f0c8cc', ss(b+.3*e, -.4, .5)), '#a084cc', ss(-a+.4*e, .1, .7)*.6); bo = mix(bo, mix('#dc9cb4', '#f8bcb4', ss(van+.3*e, -.5, .6)), ss(y, .25, .9)); bo = mix(bo, '#ffe0cc', ss(y+.3*e, 2.4, 4.6)*.7); bo = mix(bo, '#6c80d0', ss(-z, 1.75, 2.5)*ss(z, -4.5, -3)*ss(x, -3.8, -2.6)*ss(y, .5, .1)*.55); bo = mix(bo, '#5cb8c4', ss(-y, .16, .5)*.8)
        ba = mix(mix('#acb8ec', '#dce8fc', ss(b+.3*e, -.4, .5)), '#a890dc', ss(-a+.5*e, .1, .7)*.6); ba = mix(ba, '#f4f8fe', ss(y, .5, 2.2)*.85); day = mix(mix('#dc9c80', '#ffd8a0', ss(b+.5*np.sin(z*5+x*.6+e), -.6, .8)), '#8c9cb8', ss(-y, .75, 1.15)); ba = mix(ba, day, ss(-y, .04, .18))
        c = mix(bi, bo, ss(x+.12*np.sin(z*3), H.X1-.12, H.X1+.30)); self._col(self.terr, mix(c, ba, ss(x+.3*np.sin(z*2), H.X2-.4, H.X2+.6)))
W = The('/home/user/book/ch11', zones=dict(a=-18, b=0, c=18), theme='reef', seed=115, path=None, ground=H.dat, theme_over=dict(density=0.0, flowers={}, hill=.5, ground=['#c49cc8', '#f0c8cc', '#a084cc'], far=['#a8a8e0', '#d4c4ec'], leaf=['#7c7ca8', '#8c90dc', '#c8c0d4', '#e8e0e8'], grass=['#a6a2c0', '#cfc6d2', '#b8b0c8', '#9890b4'], mount=['#98a4d0', '#c4c8e4', '#f4f0f4'], edge='#f0c8cc', beach=0, waterCol=['#4cb4d4', '#84dce8', '#3898c8', '#f4ffff']))
import kho; kho.mo(W, 1.0); r = np.random.default_rng(115); G = W.h
W.zone('all', 0); W.sea(-60, H.X1-.2, sand=tuple(CAT))
MAU = {'do': ('#c0443c', '#ff8258', '#ffe0b4'), 'cam': ('#d06a2c', '#ffae54', '#fff0b8'), 'hong': ('#b8487c', '#f68cae', '#ffe2ea'), 'tim': ('#6450b0', '#a890ec', '#eee4ff'), 'ngoc': ('#247c94', '#5cc8c8', '#dcfff0'), 'vang': ('#c88828', '#ffd05c', '#fff6c8'), 'xa': ('#64a4cc', '#94c8dc', '#ccecf0'), 'bac': ('#a89cb4', '#d8d0da', '#fbf6f2')}
def day_(x, z, a): return min(G(W.x0+x+a*i, z+a*j) for i, j in ((0,0),(1,0),(-1,0),(0,1),(0,-1)))
def khoi(x, z, prof, col, n=18, am=.10, f=1.0, sq=.8, sd=0, y=None, prof_='stone', bake=True, chan=0, sm=True):      # khối tròn xoay méo nhẹ
    y = day_(x, z, prof[0][0]*.8) if y is None else y; V_ = []; m = len(prof)
    for rr, h in prof:
        for i in range(n): t = 2*math.pi*i/n; k = 1+am*nz3(np.array([[math.cos(t)*1.1+sd, h*f*.5, math.sin(t)*1.1]]), f, sd)[0]; V_.append((x+rr*k*math.cos(t), y+h, z+rr*k*sq*math.sin(t)))
    V_.append((x, y+prof[-1][1]+.02*prof[-1][0], z)); W.mesh(V_, [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(m-1) for i in range(n)]+[(len(V_)-1, (m-1)*n+(i+1) % n, (m-1)*n+i) for i in range(n)], col, prof_, smooth_=sm, bake=bake); chan and W.block(x, z, prof[0][0]*chan)
tron = lambda a, h: [(a*.96, -.1), (a, h*.25), (a*.86, h*.62), (a*.55, h*.90), (a*.2, h)]
# ───── san hô: tháp nhiều tầng đĩa, ụ tổ ong nở hoa, sừng có vành tua
def thapsan(x, z, h, a, pal='do', tang=6, sd=1, y=None, n=20, prof='stone', bake=True, lx=0, chan=True):      # mỗi tầng một chiếc đĩa loe, mép lượn sóng, nhỏ dần lên trên
    y = day_(x, z, a*.4)-.04 if y is None else y; q = np.random.default_rng(sd); V_, T_ = [], []; d = h/(tang+.35); R_ = [a*(1-.11*i)*q.uniform(.72,1.20) for i in range(tang)]; ox = np.cumsum(q.uniform(-.13,.13,tang+1))*a*2; oz = np.cumsum(q.uniform(-.10,.10,tang+1))*a
    for i in range(tang):
        s0 = R_[i]*.40; ph = q.uniform(0,6.28); m = int(q.integers(5,8))
        for rr, hh, t, w in ((s0,0,0,0), (s0*.95,.14,.10,0), (R_[i]*.86,.26,.25,.12), (R_[i]*1.04,.42,.75,.15), (R_[i]*.92,.66,1.,.11), (R_[i]*.60,.86,.8,.05)):
            for k in range(n): g = 2*math.pi*k/n; rk = rr*(1+w*math.sin(m*g+ph)); V_.append((x+lx*h*(i+hh)/tang+ox[i]+rk*math.cos(g), y+d*(i+hh)+.05*d*w*8*math.sin(m*g+ph+1), z+oz[i]+rk*.86*math.sin(g))); T_.append(t)
    top = y+d*tang
    for rr, hh in ((R_[-1]*.42,.02), (R_[-1]*.44,.16), (R_[-1]*.30,.29)):
        for k in range(n): g = 2*math.pi*k/n; V_.append((x+lx*h+ox[-2]+rr*math.cos(g), top+d*hh, z+oz[-2]+rr*.86*math.sin(g))); T_.append(.75)
    V_.append((x+lx*h+ox[-2], top+d*.34, z+oz[-2])); T_.append(.9); M = (len(V_)-1)//n; T_ = np.array(T_); c0, c1, c2 = MAU[pal]
    def col(P, nn):
        t = T_ if len(P) == len(T_) else np.full(len(P), .6); c = mix(mix(c0, c1, ss(t+nn[:,1]*.25+nz3(P, 2.6, sd)*.15, .05, .7)), c2, ss(t+nn[:,1]*.1, .85, 1.08)*.9); return mix(c, c0, ss(nz3(P, 7, sd), .28, .45)*.35*(t < .95))
    W.mesh(V_, [(j*n+(k+1) % n, j*n+k, (j+1)*n+k, (j+1)*n+(k+1) % n) for j in range(M-1) for k in range(n)]+[((M-1)*n+(k+1) % n, (M-1)*n+k, len(V_)-1) for k in range(n)], col, prof, smooth_=True, bake=bake); chan and W.block(x, z, a*.8); return top+d*.3
def utoong(x, z, a, pal='cam', h=None, no=22, y=None, sd=1, chan=True, hoa_='#fff2cc'):      # ụ san hô tổ ong: vòm tròn, mỗi ô là một bông tám cánh xoè
    h = a*.82 if h is None else h; y = day_(x, z, a*.6)-.05 if y is None else y; c0, c1, c2 = MAU[pal]; khoi(x, z, [(a*.92,0), (a,h*.28), (a*.90,h*.60), (a*.62,h*.88), (a*.25,h)], lambda P, n: mix(mix(c0, c1, ss(n[:,1]+n[:,2]*.25+nz3(P,3,sd)*.25, -.5, .5)), c2, ss(n[:,1], .75, 1.0)*.5), n=20, am=.06, sq=.9, sd=sd, y=y)
    V_, F_, T_ = [], [], []
    for i in range(no):
        g = i*2.39996; c = math.acos(1-.90*(i+.5)/no); d = np.array([math.sin(c)*math.cos(g), math.cos(c), math.sin(c)*math.sin(g)])
        if d[2] < -.55: continue
        ln = (1-max(0,d[1])**3)*.5+.5; p = np.array([x+a*d[0]*.97, y+h*(.06+.94*d[1]), z+a*.9*d[2]*.97]); u = np.cross(d, (0,1,.01)); u /= np.linalg.norm(u); v = np.cross(d, u); rr = a*.155*(1.0+.25*math.sin(i*1.7)); o = len(V_); V_.append(tuple(p+d*.012)); T_.append(0)
        for k in range(12): t = math.pi*2*k/12; q = rr*(1 if k % 2 == 0 else .66); V_.append(tuple(p+(u*math.cos(t)+v*math.sin(t))*q+d*(.030 if k % 2 == 0 else .018))); T_.append(1)
        F_ += [(o, o+1+k, o+1+(k+1) % 12) for k in range(12)]
        for f in range(len(F_)-12, len(F_)):
            A_, B2, C_ = (np.array(V_[j]) for j in F_[f])
            if np.cross(B2-A_, C_-A_).dot(d) < 0: F_[f] = F_[f][::-1]
    T_ = np.array(T_); W.mesh(V_, F_, lambda P, n: mix(c0, hoa_, T_ if len(P) == len(T_) else .8), 'stone', bake=False); chan and W.block(x, z, a*.95)
def sungsan(x, z, h, a, pal='hong', ng=.3, y=None, n=12, sd=1, tua='#fff0c8'):      # san hô sừng: chiếc sừng cong, miệng có vành tua như hoa cúc
    y = day_(x, z, a*.4)-.03 if y is None else y; c0, c1, c2 = MAU[pal]; V_ = []; S = ((0,.26),(.15,.34),(.35,.52),(.6,.74),(.82,.93),(.95,1.04),(1.,1.),(.97,.72),(.86,.5)); cx = lambda t: x+ng*h*t**1.8; tx = lambda t: ng*1.8*max(t,.02)**.8
    for t, k in S:
        L = math.hypot(1, tx(t)); ux, uy = 1/L, -tx(t)/L
        for i in range(n): g = 2*math.pi*i/n; q = a*k*(1+(.05 if i % 2 else -.03)); V_.append((cx(t)+ux*q*math.cos(g), y+h*t+uy*q*math.cos(g), z+q*math.sin(g)))
    m = len(S); V_.append((cx(.84), y+h*.84, z)); W.mesh(V_, [(j*n+(i+1) % n, j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n) for j in range(m-1) for i in range(n)]+[((m-1)*n+(i+1) % n, (m-1)*n+i, len(V_)-1) for i in range(n)], lambda P, nn: mix(mix(c0, c1, ss((P[:,1]-y)/h+.25*np.sin((P[:,1]-y)*34/h), .0, .7)), c2, ss((P[:,1]-y)/h, .86, 1.0)*.8), 'stone', smooth_=True)
    V2, F2 = [], []; L = math.hypot(1, tx(1)); ux, uy = 1/L, -tx(1)/L; wx, wy = -uy, ux
    for i in range(14):      # tua: cánh nhỏ dẹt xoè ra ngoài
        g = 2*math.pi*i/14; q = lambda e, up, dg=0: (cx(1)+ux*a*e*math.cos(g+dg)+wx*up, y+h+uy*a*e*math.cos(g+dg)+wy*up, z+a*e*math.sin(g+dg)); o = len(V2); V2 += [q(.80,-.01,-.15), q(.80,-.01,.15), q(1.30,.16*a*2,.11), q(1.62,.10*a*2,0), q(1.30,.16*a*2,-.11)]; F2.append((o,o+1,o+2,o+3,o+4))
    [W.mesh(V2, ff, lambda P, nn: mix(tua, c2, ss(nz3(P,8), -.3, .5)), 'stone', bake=False, smooth_=True) for ff in (F2, [q[::-1] for q in F2])]
def gon(x0, x1, z, amp=.08, h=.03, w=.15, ph=0, c=('#d8c0c8', '#fffaf0')):      # sống cát thấp
    xs = np.arange(x0, x1+.01, .5); V_ = []
    for i, x in enumerate(xs): zz = z+amp*math.sin(x*1.1+ph)+.04*math.sin(x*2.7+ph*2); k = max(0, math.sin(math.pi*i/(len(xs)-1)))**.5; g = G(W.x0+x, zz); V_ += [(x, g-.006, zz-w*.6), (x, g+h*k+.002, zz), (x, g-.006, zz+w*1.15)]
    W.mesh(V_, [(3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j) for i in range(len(xs)-1) for j in range(2)], lambda P, n: mix(c[0], c[1], ss(n[:,1]*1.5+n[:,2]*.6, 1.0, 1.9)), 'stone', flip_to=(0,1,0), smooth_=True, bake=False)
# ═════ a · vườn san hô: tháp đỏ cam nhiều tầng cao nhất ở sau bạn ốc, hai bên là ụ tổ ong và sừng
W.zone('a')
t = thapsan(3.55, -4.7, 3.9, 1.35, 'do', 5, 3); W.mark('thapsanho', 3.55, 2.3, -3.9); thapsan(5.15, -5.1, 2.2, .95, 'cam', 3, 5, chan=False); thapsan(2.0, -5.5, 2.7, 1.0, 'hong', 4, 8, chan=False)
thapsan(-1.15, -5.3, 1.9, 1.0, 'tim', 3, 11); thapsan(-4.75, -4.6, 2.9, 1.1, 'cam', 4, 14); thapsan(-5.9, -3.9, 1.7, .75, 'hong', 4, 17); thapsan(.35, -7.6, 3.0, 1.2, 'tim', 4, 19, chan=False, n=15); thapsan(-3.0, -8.2, 4.0, 1.5, 'hong', 5, 21, chan=False, n=15); thapsan(6.6, -8.4, 4.2, 1.5, 'tim', 5, 23, chan=False, n=15); thapsan(-7.8, -7.4, 3.8, 1.5, 'vang', 5, 25, chan=False, n=15)
thapsan(7.9, -5.0, 3.1, 1.15, 'do', 4, 27, chan=False, n=15); thapsan(-9.2, -4.6, 2.6, 1.1, 'hong', 4, 29, chan=False, n=15); thapsan(6.5, -5.4, 2.0, .75, 'vang', 4, 33, chan=False, n=15)
for x, z, a, p, no in ((7.2,-3.2,.55,'hong',22), (.55,-3.35,.62,'cam',30), (-.55,-2.95,.38,'hong',20), (1.55,-3.0,.36,'vang',18), (-1.9,-3.7,.60,'do',28), (-4.0,-3.25,.50,'hong',24), (-5.35,-2.45,.46,'vang',22), (5.05,-3.15,.56,'tim',26), (2.75,-3.25,.34,'ngoc',18), (-7.1,-3.0,.7,'tim',26), (4.15,-2.95,.30,'hong',16)): utoong(x, z, a, p, no=no, sd=int(x*7) % 9, hoa_='#ffe48c' if p in ('tim','ngoc','hong') else '#fff6dc')
for x, z, h, a, p, ng in ((-.05,-4.35,1.05,.25,'hong',.22), (.42,-4.55,1.35,.28,'tim',-.10), (-.45,-4.5,.80,.20,'vang',-.28), (-3.15,-3.5,.72,.19,'cam',.25), (-2.85,-3.9,1.00,.23,'ngoc',-.18), (-6.1,-2.75,.70,.19,'do',.25), (5.75,-3.3,.95,.23,'do',.2), (6.1,-3.6,1.25,.26,'vang',-.15), (1.15,-3.95,.85,.21,'do',.25), (4.6,-3.65,.90,.22,'vang',-.2)): sungsan(x, z, h, a, p, ng, sd=int(z*9) % 7)
for x, z, s, c in ((-1.05,-3.35,1.0,'#ff8c6c'), (2.2,-3.9,1.3,'#5cc4cc'), (-3.9,-4.1,1.2,'#8c84e0'), (5.5,-2.6,.8,'#ff9c58'), (-6.6,-2.3,.9,'#5cc4cc'), (-2.3,-5.9,1.9,'#ff8c6c')): kho.dat(W, 'sanho', x, z, s, col=c)
for x, z, s, c in ((-.1,-2.5,.55,'#8cd0b8'), (3.6,-2.75,.6,'#f4a4b8')): kho.dat(W, 'sanhonao', x, z, s, col=c)
for x, z, s, c in ((-4.75,-2.3,.7,'#b0a4dc'), (1.95,-2.55,.5,'#e8b0b0'), (-2.55,-2.75,.6,'#b0a4dc'), (4.75,-2.3,.55,'#e8b0b0'), (-7.6,-1.9,.9,'#b0a4dc')): kho.dat(W, 'da', x, z, s, col=c)
# ═════ b · bờ đá ướt: cụm đá tròn sát nước, ba vũng nước, ngón đá nghiêng ngoài khơi, thềm đá trơ lên cao bên trái
W.zone('b'); W.water(-3.2, 6.3, -12, -3.1, y=H.MAT_B, shore=1.3); W.water(-8.5, 8.9, -58, -12.5, y=H.MAT_B-.01, shore=1.3)
DAU = lambda sd=0: lambda P, n: mix(mix(mix('#4858b0', '#8c94dc', ss(n[:,1]*.8+n[:,2]*.3+nz3(P,1.5,sd)*.45, -.6, .6)), '#dcd8f8', ss(n[:,1]+nz3(P,2.6,sd)*.3, .5, 1.05)*.85), '#2c70b4', ss(.34-P[:,1]+nz3(P,2,sd+3)*.12, -.05, .3)*.6)      # đá ướt: chân sẫm lam
KHO_ = lambda sd=0: lambda P, n: mix(mix(mix('#a05c98', '#ec9cac', ss(n[:,1]*.7+n[:,2]*.35+nz3(P,1.3,sd)*.45, -.6, .6)), '#ffe0cc', ss(n[:,1]+nz3(P,2.6,sd)*.25, .55, 1.05)*.85), '#b45c98', ss(np.sin(P[:,1]*7+nz3(P,1.1,sd+4)*2.4), .55, .95)*.4)      # đá khô: nhạt, có vân
W.clay([([ell(e[:3], *e[3:]) for e in H.DAB], DAU(2))], (0,0,0), voxel=.065, tris=3600, clay_amp=.006, prof='stone'); W.mark('tangreu', 2.05, 1.0, -2.4); W.block(2.05, -2.9, 2.1, .95); W.block(2.1, -1.95, 1.2, .40)
for k, (x, z, a, b) in enumerate(H.VUNG):      # vũng nước: vành đá tròn, đáy xanh, mấy viên sỏi
    n = 26; y = .0; am = lambda t, k=k: 1+.07*math.sin(3*t+k*2)+.04*math.sin(5*t+k); V_ = [(x+a*s*am(t)*math.cos(t), y+h_, z+b*s*am(t)*math.sin(t)) for s, h_ in ((1.52,-.03), (1.36,.085), (1.16,.135), (1.0,.10), (.95,.035), (.5,.02)) for t in np.arange(n)*2*math.pi/n]+[(x, y+.018, z)]; RR = np.array([s for s in (1.52,1.36,1.16,1.0,.95,.5) for _ in range(n)]+[0])
    W.mesh(V_, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(5) for i in range(n)]+[(5*n+i, 5*n+(i+1) % n, 6*n) for i in range(n)], lambda P, nn, RR=RR: mix(mix('#6c70c8', '#d0c4f4', ss(nn[:,1]+nz3(P,4)*.3, .3, 1.0)), mix('#3494b8', '#7cd4dc', ss(nz3(P,5), -.4, .5)), (RR < .98)*1. if len(P) == len(RR) else 0), 'stone', flip_to=(0,1,0), smooth_=True, bake=False); W.block(x, z, a*1.45, b*1.45)
    for i in range(7): g = i*2.4; q = .72*math.sqrt((i+.5)/7); W.add([ell((x+a*q*math.cos(g)*1.05, .04, z+b*q*math.sin(g)*1.05), .045,.022,.036)], ('#f4d8c0','#8c84c0','#ffffff','#e0a8a8')[i % 4], 'stone', res=.3)
def them(x, z, a, b, h, sd, col=None, y=None, chan=True):      # thềm đá phẳng, rìa bo tròn
    y = min(G(W.x0+x, z+b*.6), G(W.x0+x, z))-.08 if y is None else y; khoi(x, z, [(a*1.04,-.15), (a*1.02,h*.45), (a,h*.80), (a*.95,h*.95), (a*.55,h), (a*.2,h*1.01)], col or KHO_(sd), n=24, am=.15, f=.8, sq=b/a, sd=sd, y=y); chan and W.block(x, z, a*.95, b*.9)
for i, (x, z, a, b, h) in enumerate(((-4.9,-4.1,1.6,.9,.75), (-3.2,-4.7,1.15,.7,.50), (-5.4,-5.6,1.7,1.0,1.5), (-3.9,-6.2,1.3,.8,1.1), (-5.6,-7.6,2.0,1.2,2.2))): them(x, z, a, b, h, i+2, y=.0 if i < 2 else None)
for i, (x, z, a, b, h) in enumerate(((-7.6,-5.6,1.5,1.2,3.0), (-8.6,-3.4,1.3,1.0,2.0), (-7.4,-8.6,1.9,1.5,4.4), (7.6,-5.4,1.3,1.1,2.1), (8.4,-3.2,1.1,.9,1.3), (7.9,-9.2,1.9,1.4,4.8), (9.6,-12.5,2.4,1.6,6.0))): them(x, z, a, b, h, i+11, y=-.25)
def ngon(x, z, h, a, ng, sd, col=None, prof_='stone', bake=True):      # ngón đá tròn nghiêng, giữa phình ra, đầu tù
    y = -.7; V_ = []; n = 16; S = ((0,1.15),(.12,.95),(.30,.84),(.48,.98),(.66,1.06),(.82,.92),(.93,.62),(.99,.26))
    for t, k in S:
        for i in range(n): g = 2*math.pi*i/n; q = a*k*(1+.13*nz3(np.array([[math.cos(g)*1.2+sd, t*2.2, math.sin(g)*1.2]]), 1.0, sd)[0]); V_.append((x+ng*h*t**1.3+q*math.cos(g), y+h*t-.12*q*math.cos(g)*ng*3, z+q*.85*math.sin(g)))
    m = len(S); V_.append((x+ng*h, y+h, z)); W.mesh(V_, [(j*n+(i+1) % n, j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n) for j in range(m-1) for i in range(n)]+[((m-1)*n+(i+1) % n, (m-1)*n+i, len(V_)-1) for i in range(n)], col or DAU(sd), prof_, smooth_=True, bake=bake)
for i, (x, z, h, a, ng) in enumerate(((-.9,-7.4,3.5,.62,.13), (.25,-8.0,2.3,.55,-.10), (4.5,-7.2,2.9,.66,-.16), (-2.3,-10.4,4.2,.85,-.05), (3.3,-13.5,5.0,1.0,.12), (4.9,-14.5,3.4,.9,-.1), (-4.5,-17,5.4,1.2,.1))): ngon(x, z, h, a, ng, i+3)
for x, z, s, c in ((-5.75,-1.0,.9,'#e08cac'), (4.75,-1.5,1.0,'#8c90dc'), (-.05,-2.35,.8,'#7088d4'), (-3.6,-3.3,.9,'#e8a0b0'), (4.55,-2.75,1.3,'#7088d4'), (-1.35,-2.75,.9,'#7088d4'), (.35,-1.95,.5,'#7088d4')): kho.dat(W, 'da', x, z, s, col=c)
for x, z, s, c in ((-2.45,-3.25,1.0,'#8c90dc'), (5.25,-3.3,1.2,'#8c90dc')): kho.dat(W, 'dongda', x, z, s, col=c)
# ═════ c · vịnh cực nam: vách băng cao mặt phẳng, sọc cột đứng như đàn ống, mép tuyết chìa ra; vịnh cạn bên trái, đồi đá bên phải
W.zone('c'); W.water(-5.0, 2.2, -11.5, -1.9, y=H.MAT_C, shore=.6)
p = np.array([(-7.9,-4.6), (-6.6,-7.0), (-4.4,-8.9), (-1.6,-9.9), (1.2,-9.9), (4.0,-9.2), (7.4,-9.6), (11,-9.0)], float); nx = 150; s = np.linspace(0, len(p)-1, nx); q_ = lambda k: np.interp(s, range(len(p)), np.convolve(np.pad(p[:,k],1,'edge'), (.2,.6,.2),'valid')); px, pz = q_(0), q_(1); tx, tz = np.gradient(px), np.gradient(pz); L = np.hypot(tx, tz); ax, az = -tz/L, tx/L
cs = np.cumsum(L); bac = np.array([(0,.55,.15,.85,.35,1.0,.5,.2)[int(c/2.3) % 8] for c in cs]); bac = np.convolve(np.pad(bac,2,'edge'), np.ones(5)/5, 'valid'); HB = 3.1+1.15*bac; cot = .30*np.abs(np.sin(cs*2.15+.5*np.sin(cs*.7)))**.7+.10*np.abs(np.sin(cs*5.1)); V_, TT = [], []
for t, o, k in ((0,.22,1), (.22,.06,1), (.5,.0,1), (.78,.06,1), (.90,.12,.9), (.915,.42,.35), (.975,.50,.2), (1.,.30,.15), (1.02,-.5,0), (1.03,-4.5,0)):
    for i in range(nx): V_.append((px[i]+ax[i]*(o+cot[i]*k), -1.3+(HB[i]+1.3)*t, pz[i]+az[i]*(o+cot[i]*k))); TT.append((t, cot[i]))
TT = np.array(TT); W.mesh(V_, [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(9) for i in range(nx-1)], lambda P, n: mix(mix(mix('#2c84c4', '#8cd4f0', ss(TT[:,1]*2.4+TT[:,0]*.35+nz3(P,.8)*.2, .15, .95)), '#3c6cc0', ss(np.sin(P[:,1]*5.2+nz3(P,.4)*1.6), .72, .98)*.35*(TT[:,0] < .9)), '#fbfdff', ss(TT[:,0], .895, .925)) if len(P) == len(TT) else np.tile(hexrgb('#8cd4f0'), (len(P),1)), 'stone', smooth_=True, flip_to=(0,.3,1)); W.mark('vachbang', -1.2, 2.2, -9.2)
W.clay([([ell(e[:3], *e[3:]) for e in H.NUI], lambda P, n: mix(mix('#7858a8', '#c898cc', ss(n[:,1]*.7+n[:,2]*.3+nz3(P,1.2)*.5, -.6, .6)), '#fcdce0', ss(n[:,1]+nz3(P,2)*.3, .6, 1.1)*.7))], (0,0,0), voxel=.11, tris=2600, clay_amp=.02, prof='stone'); W.block(5.2, -5.0, 2.8, 1.5)
# sinh cảnh trên bãi cạn: nằm dưới nước lúc đầu, lộ ra khi nước rút
for x, z, a, pl, no in ((-3.4,-4.1,.42,'bac',20), (-.6,-4.5,.50,'hong',24), (-1.9,-5.4,.55,'bac',22), (1.0,-4.0,.34,'cam',18)): utoong(x, z, a, pl, no=no, h=a*.55, sd=int(x*5) % 7, chan=False)
for x, z, h, a, pl, ng in ((-2.7,-4.5,.42,.14,'hong',.3), (-2.35,-4.35,.34,.12,'cam',-.3), (.25,-4.9,.44,.15,'bac',.3), (.55,-5.1,.36,.13,'tim',-.25), (-4.1,-4.8,.42,.14,'tim',.25)): sungsan(x, z, h, a, pl, ng, sd=3)
for x, z, s, c in ((-1.25,-4.0,.6,'#e8a8b0'), (-4.4,-3.9,.5,'#c8c0e0'), (1.45,-4.7,.6,'#e0c8b0'), (-.2,-3.75,.4,'#c8c0e0')): kho.dat(W, 'sanho', x, z, s, col=c)
for x, z, s, c in ((-2.9,-3.5,.5,'#c494c8'), (.2,-3.6,.45,'#c494c8'), (1.75,-3.5,.7,'#8c90dc'), (-4.9,-3.2,.8,'#8c90dc'), (-1.9,-3.3,.35,'#c8b0a8')): kho.dat(W, 'da', x, z, s, col=c)
for k, z in enumerate((-2.3,-4.15,-4.8,-5.6)): gon(-4.6+.2*k, 1.9-.25*k, z, ph=k*1.3, h=.035, c=('#b89888','#fbe8cc'))
for x, z, a, h in ((3.2,-2.9,.7,.36), (5.9,-2.5,.8,.4), (-5.7,-2.3,.7,.45), (7.4,-3.0,1.1,.7), (2.55,-3.9,.6,.3)): khoi(x, z, tron(a, h), lambda P, n: mix(mix('#8cb8e4', '#e4f0fc', ss(n[:,1]+n[:,2]*.3, -.1, .7)), '#ffffff', ss(n[:,1], .72, .98)), n=16, am=.08, sq=.7, chan=.9)
for i in range(46):      # sỏi trên bờ khu b và c
    x = 30*((i*.618) % 1); w = x-7 if x < 15 else x-3.5; z = r.uniform(-1.25,-.98) if i % 3 == 1 else r.uniform(1.15,1.75); s_ = r.uniform(.035,.085); W.zone('all', 0); W.add([ell((w, G(w,z)+s_*.3, z), s_*1.2,s_*.62,s_)], ('#8c88b4','#f0e4e4','#b49cb8','#dcd4e4')[i % 4], 'stone', res=.3)
# ═════ chung dưới nước: gợn cát, sỏi, rạn xa, trần nước
W.zone('all', 0)
for k, z in enumerate((-1.4,-1.95,-2.6,-3.3,1.35,1.75)):
    for x0 in np.arange(-28, -12.5, 5.0): x = x0+r.uniform(-.5,.5)+(k % 2)*2.2; gon(x, min(-10.9, x+r.uniform(2.6,4.2)), z+r.uniform(-.08,.08), ph=x0*.3+k*.6)
for i, x in enumerate(np.arange(-26, -11.2, .55)):
    z = r.uniform(-1.9,-1.05) if i % 3 else r.uniform(1.15,1.75); s_ = r.uniform(.04,.09); W.add([ell((float(x), G(float(x),z)+s_*.3, z), s_*1.2,s_*.62,s_)], ('#f0a898','#fff0dc','#a8a0dc','#8cd0cc')[i % 4], 'stone', res=.3)
thapsan(-28.2, -3.9, 2.4, .9, 'do', 5, 31); wild.nenbien(W, -48, -12, z=-13.5, n=8, cols=('#a098d0', '#88b4dc', '#c0a0cc', '#7ca8d0'))
for i in range(9): thapsan(-44+31*i/8+r.uniform(-.8,.8), r.uniform(-17,-12), r.uniform(1.8,4.6), r.uniform(1.2,2.1), 'xa', 3, 40+i, n=9, bake=False, chan=False)
xs, zs = np.arange(-52, H.X1-.1, 1.3), np.r_[np.arange(-4.5, -20, -.9), np.arange(-20, -50, -2.6)]; nx = len(xs)
W.mesh([(float(x), 5.7+.10*math.sin(x*1.1+z*.6)+.08*math.sin(z*1.7-x*.5), float(z)) for z in zs for x in xs], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(len(zs)-1) for i in range(nx-1)], lambda P, n: mix(mix('#94ecf2', '#c4faf4', ss(nz3(P*np.array([1,1,.6]), .35), -.4, .4)), '#ffffff', ss(-np.abs(nz3(P*np.array([1,1,.7]), .75, 4)), -.16, -.02)*.95), 'glow', flip_to=(0,-1,0), bake=False, smooth_=True)
W.mountains('soft', amp=.5); W.finish(bake='nobake' not in sys.argv)
