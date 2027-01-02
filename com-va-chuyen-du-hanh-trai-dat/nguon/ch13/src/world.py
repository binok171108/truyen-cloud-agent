# Chương 13 · Khu rừng than đá.  a: bìa rồi giữa rừng cây thân vảy trong đầm lầy, máy đậu trên gò rêu (x -12) · b: hồ đầm, cây cổ đổ ngang hồ, bờ bùn (x 0) · c: hố đất cắt lát, vách ba tầng có vỉa than, rừng ở trên mép (x 12)
# Kỷ Than Đá: chưa có cỏ, hoa, chim. Chỉ cây thân vảy (rẽ đôi ở ngọn), cột sọc Sigillaria (chùm lá dài), mộc tặc có đốt, dương xỉ thân gỗ, dương xỉ thấp.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
from than import *
A, B_, C = -12, 0, 12
def zc(lx): return -4.75+1.75*min(1, abs(lx)/6.0)**2.2      # chân vách đất khu c: lõm vào như nửa vòng tròn
def dat_(x, z, y):
    n1 = math.sin(x*1.25+z*.9)+.6*math.sin(x*2.6-z*1.7+1); g = y+(.045*n1+.05)*float(ss(-z, 1.5, 3.2))
    k = float(ss(x, 5.7, 7.2)); d = -(z-zc(x-12)); return g*(1-k)+k*(2.55*float(ss(d, .55, 1.75))+.03*n1*float(ss(-z, 1.2, 2.4)))
class The(World):
    def _terrain(self):
        super()._terrain(); P = K(V(self.terr)); x, y, z = P.T; Q = P*np.array([1,0,1]); a = nz3(Q, .22, 5); b = nz3(Q, .7, 9); e = nz3(Q, 1.7, 3)
        ru = mix(mix('#5c9a68', '#8cc07a', ss(b+.4*a, -.45, .5)), '#b8d88c', ss(e-.2*b, .18, .6)*.6); ru = mix(ru, mix('#7c6a6c', '#a88c78', ss(e, -.4, .5)), ss(a-.3*e+.1, .10, .5)*.72)      # rêu xen bùn than
        bu = mix(mix('#8a6a5c', '#b08c70', ss(b+.5*e, -.5, .5)), '#d8b898', ss(e-.3*b, .22, .6)*.7); bu = mix(bu, '#7a8a9c', ss(-e+.3*a, .25, .65)*.45)
        dt = mix(mix('#c09468', '#dcb684', ss(b+.3*e, -.45, .5)), '#a07a64', ss(a-.3*e, .12, .5)*.55); dt = mix(dt, '#8cb070', ss(y, 2.0, 2.4))
        kb = ss(x+.5*b, .6, 2.0)*(1-ss(x, 5.6, 7.0))*ss(z+.3*b, -3.6, -2.6); c = mix(ru, bu, np.clip(kb, 0, 1)); c = mix(c, bu, ss(-y, .03, .30)*(x < 6)*.85); c = mix(c, dt, ss(x+.4*b, 5.9, 7.4)); c = mix(c, '#6cae94', ss(-z, 13, 26)*.7); self._col(self.terr, c)
W = The('/home/user/book/ch13', zones=dict(a=A, b=B_, c=C), theme='wetland', seed=131, path=None, ground=dat_, theme_over=dict(density=0.0, flowers={}, hill=.3, ground=['#6fae6c', '#94c880', '#5c8c64'], far=['#6cae94', '#98ccac'], beach=0, edge='#a88c78', mount=['#7cb4bc', '#a0ccc8', '#d0e8dc'], grass=['#8cb87c', '#74a870', '#5c9468', '#4c8060'], waterCol=['#5aa8b0', '#8cd0c4', '#3c8c9c', '#e4fff0']))
import kho; kho.mo(W, 1.0); r = np.random.default_rng(131); H = lambda x, z: W.h(W.x0+x, z)
def xanh(M):      # mọi lá, thân xanh của thời Than Đá đều dựng ở đây; lá đã xoay mặt về máy quay nên chỉ cần một mặt
    W.mesh(M.V, M.F, lambda P, n: np.array(M.C), 'foliage', bake=False, smooth_=True, flip_to=None if getattr(M, 'kin', 0) else (0, .35, 1)) if M.V else None
def go(M, day=False): W.mesh([tuple(v) for v in M.V], [f[::-1] for f in M.F], lambda P, n: np.array(M.C), 'wood', smooth_=True, bake=day)
def re(G, x, y, z, R, n=5, sd=0, dai=1.0):      # rễ bò rẽ đôi quanh gốc
    for i in range(n):
        a = sd+2*math.pi*i/n+r.uniform(-.2, .2); f = lambda d, h, da=0: (x+math.cos(a+da)*d, y+h, z+math.sin(a+da)*d*.8); L = R*r.uniform(2.6, 3.4)*dai; cl = lambda v, t: tr(tr('#5a5470', '#b8a08c', .5+.5*v[1]), '#74a46c', .35*max(0, v[1]))
        ong(G, [f(R*.7, .34*R+.10), f(R*1.5, .22*R+.03), f(L*.72, .04)], [R*.42, R*.30, R*.20], cl, 6)
        for s in (-.28, .30): ong(G, [f(L*.68, .045), f(L*1.0, .02, s*.6), f(L*1.35, -.06, s)], [R*.19, R*.13, R*.05], cl, 5)
def thanvay(x, z, h, R, n=8, y=None, bac=3, sd=1, ngon=True, mo=None, nx=0., hv=None, chan=True, dai=1.0):      # cây thân vảy
    y = H(x, z)-.10 if y is None else y; q = np.random.default_rng(sd); G, M = Gio(), Gio(); than_vay(G, (h, thang(x, y, z, nx)), R, n, hv or R*(.72 if z > -5 else 1.02), sd=sd, mo=mo); re(G, x, y+.10, z, R, sd=sd, dai=dai) if z > -4.4 and y < 1 else None
    if ngon: o = (x+nx*h, y+h-.05, z); [nhanh(G, M, o, d, .95*h/7, R*.62, bac-1, q, la=.86*h/7+.08, nl=14 if z > -5 else 12, w=.085 if z > -5 else .10, k=1) for d in ((-.75, 1, .15), (.72, 1.05, -.2), (.05, 1.1, .7))[:2 if z < -5 else 3]]
    go(G, False); xanh(M)
    if chan: W.block(x, z, R*1.5)
def cotsoc(x, z, h, R=.27, y=None, sd=1, re_=True, doi=True, chan=True):      # Sigillaria: thân cột có sọc dọc và hàng dấu lá, ngọn rẽ một lần, chùm lá dài như bờm
    y = H(x, z)-.10 if y is None else y; q = np.random.default_rng(sd+40); G, M = Gio(), Gio(); n = 12 if z > -5.5 else 8; m = int(h/(.34 if z > -5.5 else .48)); V_, C_ = [], []
    for j in range(m+1):
        yy = h*j/m; rr = loe(yy, R)
        for k in range(n): a = 2*math.pi*k/n; go_ = k % 2 == 0; d = np.array([math.cos(a), 0, math.sin(a)]); V_.append((x+d[0]*rr*(1.05 if go_ else .93), y+yy, z+d[2]*rr*(1.05 if go_ else .93))); s = .5+.5*(d @ dv((-.45, .2, .85))); c = tr('#5f6a80', '#b0a490', .25+.75*s); c = tr(c, '#ecd8b0', .75*s) if go_ and (j+k//2) % 2 else c if go_ else tr(c, '#54526e', .7); C_.append(tr(c, '#6c9a6a', .6*(1-yy/.45)) if yy < .45 else c)
    G.them(V_, [f for j in range(m) for k in range(n) for f in ((j*n+k, (j+1)*n+k, (j+1)*n+(k+1) % n, j*n+(k+1) % n),)], C_)
    if re_: re(G, x, y+.10, z, R, 4, sd, .8)
    for s in ((-1, 1) if doi else (0,)):
        p = (x+s*.34*h/4, y+h+(.42 if s else .1)*h/4, z); ong(G, [(x, y+h-.10, z), (x+s*.20*h/4, y+h+.12*h/4, z), p], [R*.9, R*.74, R*.66], lambda v, t: tr('#5f6a80', '#c8b898', .5+.45*(v @ dv((-.45, .2, .85)))), 8); chum(M, p, (s*.35, 1, 0), 1.02*h/4+.1, 24 if z > -4 else 20, q, w=.050 if z > -4 else .09, xoe=1.12, ru=.62, k=2 if z > -4 else 1)
    go(G, False); xanh(M)
    if chan: W.block(x, z, R*1.5)
def duongxigo(x, z, h, s=1.0, y=None, sd=1, n=11, chan=True, c=('#237560', '#4caa62', '#b8e480')):      # dương xỉ thân gỗ: thân bện rễ, tán tàu lá cong như ô
    y = H(x, z)-.08 if y is None else y; q = np.random.default_rng(sd+70); G, M = Gio(), Gio(); k = 8 if z > -4 else 6; cl = lambda v, t: tr('#5c4a5c', '#b08c70', .45+.5*(v @ dv((-.45, .2, .85)))+.25*math.sin(t*h*22))
    ong(G, [(x+.05*math.sin(t*3), y+h*t, z) for t in np.linspace(0, 1, 7)], [s*(.155+.13*(1-t)**2.2+.012*(i % 2)) for i, t in enumerate(np.linspace(0, 1, 7))], cl, k)
    for i in range(7 if z > -2.6 and y < 1 else 0): a = i*.9+sd; ong(G, [(x+math.cos(a)*s*.20, y+.5*h*q.uniform(.5, 1), z+math.sin(a)*s*.20), (x+math.cos(a)*s*.30, y+.12, z+math.sin(a)*s*.28), (x+math.cos(a)*s*.40, y-.02, z+math.sin(a)*s*.36)], [.022*s, .034*s, .024*s], cl, 4)
    o = (x+.05*math.sin(3), y+h-.04, z)
    for i in range(n): a = 2*math.pi*i/n+q.uniform(-.12, .12); tau(M, o, a, s*q.uniform(1.18, 1.42), s*.30, q.uniform(.55, .78), q.uniform(.80, 1.02), 9 if z > -4 else 7, c)
    for i in range(2 if z > -2.6 and y < 1 else 0): non(M, o, i*2.9+sd, s*.72)
    go(G, False); xanh(M)
    if chan: W.block(x, z, .3*s)
def khommoctac(x, z, h, n=3, rr=.35, sd=1, r0=.055, la=5, y=None):      # khóm mộc tặc
    q = np.random.default_rng(sd+9); M = Gio()
    for i in range(n): a = i*2.4+sd; d = rr*math.sqrt(i/max(1, n-1)) if n > 1 else 0; px, pz = x+d*math.cos(a), z+d*.7*math.sin(a); hh = h*q.uniform(.62, 1.0) if i else h; moc_tac(M, px, (H(px, pz) if y is None else y)-.06, pz, hh, r0*(.6+.4*hh/h), q, la=la, n=4 if z > -3 else 3, nx=q.uniform(-.06, .06))
    xanh(M)
def xa(x, z, h, sd):      # cây xa mờ trong sương: thân thẳng, ngọn xòe
    q = np.random.default_rng(sd); M = Gio(); t = min(1, (-z-11)/16); nen = tr('#4f8c84', '#9cccc0', t); y = H(x, z)-.3; ong(M, [(x, y, z), (x, y+h, z)], [.20, .13], lambda v, u: tr(nen, '#c4dcd0', .25+.3*(v @ dv((-.5, 0, .8)))), 5); la = (tr('#3c8878', '#8cc4b4', t), tr('#62ac88', '#a8d8c0', t), tr('#a0d49c', '#c8e8d0', t))
    if sd % 3: [chum(M, (x+a*h*.12, y+h*(1+b), z), (a*.8, 1, 0), h*.19, 11, q, la, w=.085, xoe=1.05, ru=.45, k=1) for a, b in ((-1, .05), (1, .08), (0, .16))]
    else: chum(M, (x, y+h, z), (0, 1, 0), h*.27, 18, q, la, w=.085, xoe=1.15, ru=.65, k=2)
    xanh(M)
def ngoan(x0, z0, x1, z1, n=6, amp=.2): return [(x0+(x1-x0)*t+r.uniform(-amp, amp)*(0 < i < n), z0+(z1-z0)*t+r.uniform(-amp, amp)*(0 < i < n)) for i, t in enumerate(np.linspace(0, 1, n+1))]
def rebo(pts, w=.06):      # rễ bò trên mặt đất
    G = Gio(); p = [(x, H(x, z)+.012+.02*math.sin(i*2.1), z) for i, (x, z) in enumerate(pts)]; ong(G, p, [w*(1-.75*i/(len(p)-1)) for i in range(len(p))], lambda v, t: tr('#64586c', '#b49c88', .5+.5*v[1]), 6); go(G)
def vung(x, z, a, b, c=('#4c8c9c', '#9cd8d0')):      # vũng nước nông phản trời
    n = 20; R_ = [1+.14*math.sin(3*t+x*2)+.07*math.sin(5*t+z) for t in np.arange(n)*2*math.pi/n]; y = H(x, z)+.016; V_ = [(x+a*R_[i]*math.cos(2*math.pi*i/n), y, z+b*R_[i]*math.sin(2*math.pi*i/n)) for i in range(n)]+[(x, y+.002, z)]; V2 = [(x+(v[0]-x)*1.18, y-.006, z+(v[2]-z)*1.22) for v in V_[:n]]+[(x, y-.004, z)]; F_ = [(i, (i+1) % n, n) for i in range(n)]
    W.mesh(V2, F_, '#8a705f', 'stone', flip_to=(0, 1, 0), bake=False); W.mesh(V_, F_, lambda P, nn: mix(mix(c[0], c[1], ss(nz3(P*np.array([.8, 1, 2]), 2.2), -.3, .5)), '#f0fff4', ss(nz3(P*np.array([.7, 1, 3]), 3, 4), .42, .6)*.8), 'glow', flip_to=(0, 1, 0), bake=False)
def rung_thap(L, y=None):      # dương xỉ thấp trong kho, ba sắc xanh
    S = (('#237a60', '#94d878'), ('#2f8a5c', '#b0e070'), ('#1f6c68', '#7cc48c'))
    for i, (x, z, s) in enumerate(L): kho.dat(W, 'duongxi', x, z, s, c=S[i % 3], n=8 if z > -2.2 else 6)
# ═════ a · rừng cây thân vảy
W.zone('a'); W.water(-.4, 3.5, -5.3, -3.35, y=-.11, shore=.55)
thanvay(4.65, -1.75, 8.4, .50, 12, sd=3, mo=(.42, 2.42), hv=.165, dai=.72); W.mark('thanvay', 4.65, 1.5, -1.75)
for x, z, h, R, sd in ((-1.55,-4.3,7.4,.40,5), (1.95,-3.95,7.0,.36,8), (-5.5,-4.2,6.6,.36,11), (7.0,-3.9,7.2,.40,14), (-3.4,-7.4,6.2,.34,17), (3.9,-6.9,6.4,.36,20), (.7,-8.0,5.6,.32,23)): thanvay(x, z, h, R, 8 if z > -5 else 6, sd=sd, bac=2, nx=r.uniform(-.015, .015))
for x, z, h, sd in ((-2.95,-5.2,3.7,1), (.45,-5.6,4.1,2), (5.9,-5.4,3.8,3), (-7.0,-2.9,3.3,4), (2.5,-10.0,4.8,6)): cotsoc(x, z, h, .25, sd=sd)
duongxigo(.95, -2.3, 2.15, 1.18, sd=2, n=12); duongxigo(-6.2, -2.3, 1.45, .95, sd=5); duongxigo(7.3, -2.1, 1.6, 1.0, sd=9); duongxigo(-1.0, -6.6, 2.3, 1.15, sd=12)
khommoctac(-.75, -2.75, 2.2, 3, .36, 3); khommoctac(2.45, -2.35, 1.35, 4, .34, 6, .042); khommoctac(6.1, -2.3, 1.9, 3, .36, 9); khommoctac(-4.3, -4.2, 2.5, 3, .4, 12); khommoctac(-6.5, -1.3, .9, 4, .3, 18, .03); khommoctac(3.2, -1.35, .62, 4, .24, 21, .024, 8); khommoctac(-.3, -1.75, .5, 4, .22, 24, .02, 8)
rung_thap([(-5.5,-1.1,.9), (-1.75,-2.6,1.15), (.35,-1.55,.8), (1.75,-1.75,1.0), (2.9,-2.1,1.1), (5.7,-1.3,1.0), (3.75,-2.3,1.2), (-2.1,-3.5,1.3), (-6.3,-3.2,1.4), (4.9,-3.4,1.4), (1.0,-3.0,1.1), (-3.6,-4.3,1.4), (6.6,-1.5,1.0), (-.2,1.75,.5), (-4.1,1.7,.55), (4.3,1.75,.5), (5.9,-3.0,1.3), (-.2,-3.1,1.0)])
kho.dat(W, 'khucgo', -2.2, -1.55, .8); kho.dat(W, 'khucgo', 2.25, -1.45, .6); vung(-1.9, -.95, .42, .15); vung(1.9, -.8, .5, .17); vung(5.9, -.75, .5, .15); vung(.3, 1.45, .55, .13)
for q in ((3.2,-1.1,1.6,-1.25), (5.6,-1.0,6.9,-.85), (-1.0,-2.0,-2.4,-1.2)): rebo(ngoan(*q), .05)
# ═════ b · hồ đầm
W.zone('b'); W.water(-4.5, 4.9, -7.6, -2.75, y=-.11, shore=.75)
G_, M_ = Gio(), Gio(); g0, g1 = (-2.75, .30, -4.05), (4.15, .02, -5.35); Hn, fn = nam(*g0, *g1); than_vay(G_, (Hn, fn), .47, 12, .20, sd=4, loe_=False); W.mark('caydo', -2.75, .9, -4.05)
d0 = dv(np.array(g0)-np.array(g1)); e1 = dv(np.cross(d0, (0, 0, 1.))); e2 = np.cross(d0, e1); o0 = np.array(g0)      # bánh rễ dựng ngược
ong(G_, [o0-d0*.30, o0, o0+d0*.20, o0+d0*.34], [.48, .66, .70, .20], lambda v, t: tr('#4e4862', '#9c7c70', .5+.5*(v @ dv((-.4, .5, .7)))), 12)
for i in range(13):
    a = i*2*math.pi/13+.2; u = e1*math.cos(a)+e2*math.sin(a); L = r.uniform(.95, 1.5); p = [o0+d0*.12+u*.45, o0+d0*.24+u*.45*L+np.array([0, .05, 0]), o0+d0*(.20+.25*math.sin(i*2))+u*.85*L+np.array([0, .10*math.sin(i), 0]), o0+d0*(.42+.2*math.sin(i*3))+u*1.02*L]; ong(G_, p, [.17, .12, .075, .025], lambda v, t: tr('#5a506c', '#c0a088', .45+.5*(v @ dv((-.4, .5, .7)))), 6)
go(G_, True)
for s, x0, dx in ((.9, -1.3, .5), (.8, .5, .2), (.7, 1.9, 0)): tau_ = Gio(); t = (x0+2.75)/6.9; px, py, pz = (np.array(g0)+(np.array(g1)-np.array(g0))*t); [tau(tau_, (px+dx*.2, py+.40, pz+.1), a, .62*s, .16*s, .9, .95, 8) for a in np.arange(7)*.9+x0]; xanh(tau_)      # dương xỉ mọc trên thân đổ
for x, z, h, R, sd in ((-5.9,-8.8,7.0,.38,31), (-2.3,-10.2,6.6,.36,34), (1.5,-9.6,7.2,.38,37), (5.7,-9.0,6.8,.38,40), (-6.1,-3.6,7.2,.38,43)): thanvay(x, z, h, R, 7, sd=sd, bac=2, nx=r.uniform(-.02, .02))
for x, z, h, sd in ((-4.3,-9.6,3.9,11), (3.7,-10.4,4.4,13), (6.5,-6.3,3.6,15)): cotsoc(x, z, h, .25, sd=sd)
duongxigo(-5.4, -5.6, 1.6, 1.0, sd=21); duongxigo(-3.3, -8.7, 1.5, 1.05, sd=23); duongxigo(2.9, -8.6, 1.4, 1.05, sd=25); duongxigo(5.9, -4.3, 1.7, 1.1, sd=27)
khommoctac(-4.7, -2.5, 1.7, 5, .5, 31); khommoctac(5.5, -2.5, 1.5, 5, .5, 34, .045); khommoctac(-3.7, -2.35, .75, 5, .3, 37, .026); khommoctac(.1, -2.6, .55, 5, .3, 40, .02, 8); khommoctac(-5.6, -1.6, .95, 4, .3, 43, .03); khommoctac(4.55, -2.2, .6, 4, .25, 46, .022, 8); khommoctac(-.2, -7.9, 1.5, 4, .7, 48)
rung_thap([(-5.1,-1.35,.95), (-2.9,-2.05,.7), (-3.9,-1.6,.75), (5.6,-1.5,.9), (6.2,-2.0,1.1), (-6.3,-2.2,1.2), (-5.7,-4.4,1.3), (6.3,-3.4,1.2), (-1.0,-8.4,1.3), (4.4,-8.4,1.3), (-3.3,1.75,.5), (2.0,1.8,.42), (-.6,-2.25,.55)])
for x, z, a, b in ((2.3,-.75,.42,.13), (4.5,-1.25,.40,.14), (1.5,-1.65,.30,.11), (-3.1,-.95,.42,.13), (3.4,1.5,.5,.12)): vung(x, z, a, b)
for i in range(16):      # gò bùn tròn bên bờ phải
    x = 1.4+4.2*((i*.618) % 1); z = -2.15+1.0*((i*.755) % 1) if i % 4 else 1.55; s = r.uniform(.07, .17)
    if not (1.9 < x < 4.3 and z > -2.3 and i % 4): W.add(ell((x, H(x, z)+.01, z), s*1.5, s*.42, s), lambda P, n: mix(mix('#80645c', '#b8947c', ss(n[:,1]+nz3(P, 6)*.4, -.2, .9)), '#ecd4b8', ss(n[:,1]*.8-n[:,0]*.3+n[:,2]*.3, .8, 1.05)), 'stone', res=.3)
kho.dat(W, 'khucgo', 5.0, -1.65, .7)
for q in ((-2.3,-1.3,-4.2,-1.15), (.9,-1.5,-.6,-1.35)): rebo(ngoan(*q), .045)
# ═════ c · hố đất cắt lát
W.zone('c')
LOP = [(0, '#74849c'), (.50, '#8c9cb0'), (.62, '#282a3c'), (.94, '#2c3044'), (1.20, '#3a3e58'), (1.28, '#b89070'), (1.62, '#d8b084'), (1.90, '#b4825e'), (2.20, '#946a58'), (2.44, '#7c5c54'), (2.52, '#74a866'), (2.75, '#9ccc78')]
xs = np.arange(-6.6, 9.5, .35); SEC = [(0, -.25), (.02, .18), (.05, .42), (.03, .56), (-.02, .64), (.0, .80), (-.03, .96), (.02, 1.12), (-.02, 1.20), (-.10, 1.26), (-.46, 1.30), (-.52, 1.40), (-.50, 1.56), (-.53, 1.70), (-.50, 1.84), (-.58, 1.92), (-.92, 1.96), (-.98, 2.06), (-.95, 2.22), (-.98, 2.38), (-.93, 2.50), (-1.02, 2.60), (-1.45, 2.64), (-2.1, 2.56)]
V_, C_ = [], []; nx_ = len(xs)
for j, (dz, yy) in enumerate(SEC):
    for x in xs:
        e = float(ss(x, -6.4, -4.9)); w = .05*math.sin(x*1.7+yy*2)+.03*math.sin(x*4.1); nn = nz3(np.array([[x*1.3, yy*2.2, 3.]]), 1.0, 7)[0]; y = (yy+w*(0 < j < len(SEC)-1)*(yy > .3))*e-.2*(1-e); z = zc(x)+dz+.10*nn*(yy > 0)*(yy < 2.5); V_.append((x, y, z)); k = yy+w*.3
        c = c_(LOP[0][1])
        for (a0, c0), (a1, c1) in zip(LOP, LOP[1:]):
            if k >= a0: c = tr(c0, c1, (k-a0)/(a1-a0))
        if .58 < k < 1.24: c = tr(c, '#8c98c4', .42*max(0, nz3(np.array([[x*3.1, yy*9, 1.]]), 1.0, 3)[0]))      # than óng ánh
        else: c = tr(c, '#f4dcb8' if k > 1.2 else '#c0ccd8', .45*max(0, nz3(np.array([[x*.9, yy*7, 2.]]), 1.0, 5)[0]))
        C_.append(c)
W.mesh(V_, [(j*nx_+i, j*nx_+i+1, (j+1)*nx_+i+1, (j+1)*nx_+i) for j in range(len(SEC)-1) for i in range(nx_-1)], lambda P, n: np.array(C_), 'stone', flip_to=(0, .5, 1), smooth_=True); W.mark('vachthan', 0, 1.2, zc(0))
THAN = lambda P, n: mix(mix('#282a3c', '#4c5274', ss(n[:,1]*.7+n[:,2]*.3+nz3(P, 7)*.4, -.3, .8)), '#c0cce8', ss(n[:,1]*.6-n[:,0]*.5+n[:,2]*.4, .72, 1.0)*.75)
def cucda(x, z, s, y=None, k=3, yaw=0):      # khối than lăn dưới chân vách: cạnh bo, mặt óng
    y = H(x, z) if y is None else y; W.clay([([box((i*s*.85-(k-1)*s*.42, s*.36+(.50*s if i == 1 and k > 2 else 0), (i % 2)*s*.34), s*.46, s*.38, s*.42, s*.13, (r.uniform(-14, 14), r.uniform(0, 80), r.uniform(-14, 14))) for i in range(k)], THAN)], (x, y-.02, z), yaw, voxel=max(.022, s*.10), tris=130)
for x, z, s, k in ((-3.3,-3.6,.30,3), (-1.0,-4.2,.34,3), (.9,-4.3,.28,3), (4.3,-3.3,.32,3), (5.4,-2.6,.26,3), (-5.0,-2.9,.26,2), (-2.2,-3.9,.18,2), (2.4,-4.1,.20,2), (-4.3,-1.5,.15,2), (4.9,-1.55,.16,2)): cucda(x, z, s, k=k, yaw=r.uniform(0, 90))
for x, y, R in ((-3.9,1.52,.17), (-1.9,1.60,.20), (.35,1.50,.18), (2.6,1.62,.21), (4.4,1.5,.16)):      # đầu thân cây cổ còn nằm trong đất, vòng gỗ sáng
    G = Gio(); z = zc(x)-.50; than_vay(G, nam(x+.05, y, z-.1, x-.02, y, z+.22), R, 8, .09, sd=3, loe_=False); ong(G, [(x-.02, y, z+.215), (x-.02, y, z+.235)], [R*.74, .01], lambda v, t: tr('#e8c898', '#9a7458', t), 14); go(G)
for x in np.arange(-5.4, 8, .62):      # rễ thò ra khỏi mép đất
    x = float(x)+r.uniform(-.2, .2); z = zc(x)-.93; G = Gio(); q = r.uniform(.25, .7); ong(G, [(x, 2.42, z-.1), (x+.06, 2.36, z+.12), (x+r.uniform(-.1,.1), 2.36-q*.6, z+.12), (x+r.uniform(-.16,.16), 2.34-q, z+.07)], [.035, .032, .022, .006], lambda v, t: tr('#6a5058', '#c8a484', .5+.5*(v @ dv((-.4, .3, .8)))), 5); go(G)
for x, dz, h, R, sd in ((-4.6,-1.9,5.6,.30,51), (-1.5,-2.6,6.0,.32,54), (2.0,-2.2,5.8,.30,57), (5.4,-2.3,5.8,.32,60), (8.0,-2.0,5.6,.30,63)): thanvay(x, zc(x)+dz, h, R, 6, y=2.45, sd=sd, bac=2)
for x, dz, h, sd in ((-3.1,-1.75,2.3,21), (.35,-1.8,2.5,22), (6.8,-1.6,2.4,24)): cotsoc(x, zc(x)+dz, h, .19, y=2.45, sd=sd, re_=False)
for x, dz, h, sd in ((-.7,-1.6,.8,43), (2.9,-1.5,.7,45), (5.9,-1.5,.9,47)): duongxigo(x, zc(x)+dz, h, .85, y=2.5, sd=sd, n=10)
for i, x in enumerate(np.arange(-5.2, 8.4, 1.2)): kho.dat(W, 'duongxi', float(x)+r.uniform(-.2, .2), zc(x)-1.28, r.uniform(.8, 1.15), y=2.58, c=(('#237a60', '#94d878'), ('#2f8a5c', '#b0e070'))[i % 2], n=6)
khommoctac(-5.55, -1.9, 1.5, 4, .36, 61); khommoctac(6.3, -1.8, 1.7, 4, .4, 64); khommoctac(-4.7, -2.1, .7, 4, .25, 67, .026); rung_thap([(-5.0,-1.4,.9), (-3.9,-2.4,.7), (5.5,-1.35,.85), (7.0,-2.2,1.1), (4.9,-2.2,.6), (-4.9,1.7,.5), (3.9,1.75,.45)])
for x, z, s in ((-5.3,-4.4,1.3), (-4.4,-5.3,1.2), (-5.5,-5.9,1.4), (-4.9,-7.2,1.4), (-5.9,-7.6,1.3), (-3.9,-6.9,1.3)): kho.dat(W, 'duongxi', x, z, s, c=('#2f8a5c', '#b0e070'), n=6)      # sườn đất nhìn từ hồ
khommoctac(-5.0, -6.4, 1.9, 3, .45, 71); duongxigo(-5.9, -6.3, 1.3, 1.1, sd=61)
W.water(1.3, 4.4, -2.95, -2.15, y=-.10, shore=.42); vung(-3.0, -1.1, .5, .15); vung(-.4, 1.5, .5, .12); vung(.2, -2.9, .7, .2)
for x, z, s in ((1.0,-3.5,.9), (3.2,-3.6,.9), (-2.6,-2.6,.8)): kho.dat(W, 'da', x, z, s, col='#c8b8a8')
# ═════ rừng xa, đoạn nối
W.zone('all', 0)
for i, x in enumerate(np.arange(-31, 31.5, 1.8)): z = -12.5-(i % 4)*3.6+r.uniform(-.8, .8); xa(float(x)+r.uniform(-.5, .5), z, r.uniform(5.2, 7.0)+(-z-12)*.10, i)
thanvay(-21.5, -3.6, 6.8, .38, 8, sd=71, bac=2); thanvay(20.9, -6.2, 5.4, .34, 8, sd=74, bac=2, y=2.4); cotsoc(-19.6, -5.0, 3.9, sd=31); duongxigo(-23.4, -2.8, 1.7, sd=53)
W.mountains('soft', amp=.55); report() if 'LIST' in os.environ else None; W.finish(bake='nobake' not in sys.argv)
