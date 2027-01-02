# Chương 7 · Những người thợ làm ra ôxy.  a: vịnh nước nông cắt ngang, nửa trên trời nửa dưới nước, đá phủ thảm xanh (x -12) · b: đồng băng trắng, núi lửa xa (x 0) · c: bờ biển Úc ngày nay, đá nấm trong nước trong, cồn cát đỏ có cỏ bụi (x 12)
# CÁCH DỰNG VỊNH: nước là lưới mặt nước ở y 1,42 bắt đầu từ z -1,55 (nhìn như cắt ngang bể), phông dưới nước là vách màu ở z -15; đá tô sẵn màu ngả lam ở phần chìm (hàm chim). Ở khu a chỉ thảm vi khuẩn là màu xanh lá.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
import dat as D
A, B_, C = -12, 0, 12; SURF, ZT = D.SURF, D.ZT
def chim(P, c, nen=.10):      # phần chìm trong nước ngả lam theo độ sâu
    k = (P[:,1] < SURF)*(P[:,2] < ZT+.15)*(nen+.80*ss(-P[:,2], 1.6, 13)); return mix(c, mix('#4fb4cf', '#8fe0e2', ss(P[:,1], -.4, 1.5)), k)
class The(World):
    def _terrain(self):
        super()._terrain(); P = K(V(self.terr)); x, y, z = P.T; Q = P*np.array([1,0,1]); a = nz3(Q, .22, 5); b = nz3(Q, .7, 9); e = nz3(Q, 1.7, 3)
        va = mix(mix('#f4d9a8', '#ffeecb', ss(b, -.4, .5)), '#e2b98e', ss(e+.4*a, .15, .6)*.7); va = mix(va, mix('#8c7ba6', '#e6b49c', ss(e+y*.3, -.4, .8)), ss(y, .25, .7)*(z < -1.5)); va = chim(P, va, .16)
        bg = mix(mix('#c0dcf6', '#eef5ff', ss(b+.3*a, -.45, .5)), '#94c4f0', ss(e-.3*b, .15, .6)*.8); bg = mix(bg, '#f8cfe0', ss(a-.2*e, .15, .6)*.7); bg = mix(bg, mix('#8cb8ec', '#c4b8ec', ss(b+a, -.4, .5)), ss(y+.15*e, .5, 1.6)*(1-ss(y+.3*e, 2.6, 4.2))*.6)
        uc = mix(mix('#fbe7c6', '#fff6e2', ss(b, -.4, .4)), '#f2cfa2', ss(e, .15, .55)*.6); uc = mix(uc, mix(mix('#e08a58', '#f6b880', ss(b+.5*e, -.5, .6)), '#dc8a64', ss(a-.3*b, .2, .7)*.6), ss(y+.12*e, .16, .55)); uc = mix(uc, mix('#b08cb8', '#f0b8a4', ss(b+a, -.5, .5)), ss(y+.3*e, 1.8, 4.2)*.75); uc = mix(uc, mix('#8fe0d6', '#4cc4d0', ss(-z, 2.4, 7.5)), ss(-y, .10, .5)*(z < -1.5)*.92)
        xr = x-.35*np.sin(z*.7); k1 = ss(xr, -6.0, -5.55); k2 = ss(xr, 6.12, 6.55); c = mix(mix(va, bg, k1), uc, k2); self._col(self.terr, c)
W = The('/home/user/book/ch07', zones=dict(a=A, b=B_, c=C), theme='desert', seed=71, path=None, ground=D.dat, theme_over=dict(density=0.0, flowers={}, hill=.45, ground=['#f4d9a8', '#ffeecb', '#e2b98e'], far=['#cfe2f0', '#e8f2fa'], leaf=['#8c7ba6', '#b4a0b8', '#d8c0c0', '#f0dcc8'], grass=['#f4d9a8', '#e8c894', '#dcb488', '#d0a880'], mount=['#a4bce4', '#c4d6f0', '#f4f8ff'], edge='#fdeac0', beach=0))
import kho; kho.mo(W, 1.0); r = np.random.default_rng(71); G = W.h
def thap(x, z, a): return min(G(W.x0+x+a*i, z+a*j) for i, j in ((0,0),(1,0),(-1,0),(0,1),(0,-1)))      # chỗ đất thấp nhất dưới chân, để không hở gầm
def khoi(x, z, prof, col, n=18, y=None, am=.12, f=1.5, sd=None, sq=.9, prof_='stone', yaw=None, sm=True, goc=0, bake=True):      # khối đá vòng quanh trục: prof = (bán kính, cao) từ chân lên; goc > 0: cạnh gãy như băng
    y = thap(x, z, prof[0][0]*.8) if y is None else y; sd = int(r.integers(99)) if sd is None else sd; yaw = r.uniform(0, 6.28) if yaw is None else yaw; V_ = []; m = len(prof)
    for rr, h in prof:
        for i in range(n):
            t = 2*math.pi*i/n; q = np.array([[math.cos(t)*1.1+sd, h*f*.5, math.sin(t)*1.1]]); k = 1+am*nz3(q, f, sd)[0]+(goc*((int(t*goc_(sd)/6.283+.01) % 2)*.16-.08) if goc else 0); V_.append((x+rr*k*math.cos(t+yaw), y+h, z+rr*k*sq*math.sin(t+yaw)))
    V_.append((x, y+prof[-1][1]+.02*prof[-1][0], z)); F_ = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m-1) for i in range(n)]+[((m-1)*n+i, (m-1)*n+(i+1) % n, len(V_)-1) for i in range(n)]
    return W.mesh(V_, [f_[::-1] for f_ in F_], col, prof_, smooth_=sm, bake=bake)
def goc_(sd): return 7+sd % 4
def C3(P, *q): c = hexrgb(q[0]) if isinstance(q[0], str) else q[0]; return c
# ═════ a · vịnh nước nông
DAA = [('#70619a', '#c894a4', '#ffe0bc'), ('#5f6ea6', '#a8a4cc', '#f4dcd8'), ('#8a6488', '#e09c84', '#ffe6bc')]
def da_a(k, g=.5, sd=1):      # đá khô ấm ở trên, thảm vi khuẩn xanh dưới mặt nước (g = phủ nhiều hay ít), vạch nước trắng
    c0, c1, c2 = DAA[k]
    def f(P, n):
        q = nz3(P, 2.0, sd); c = mix(mix(c0, c1, ss(n[:,1]*.7+n[:,2]*.25+q*.5, -.6, .6)), c2, ss(n[:,1]+q*.3, .5, 1.05)*.9); c = mix(c, c0, ss(np.sin(P[:,1]*6+q*2), .6, .95)*.35)
        m = ss(nz3(P*np.array([1,.55,1]), 1.9, sd+3)*.75+n[:,1]*.62+nz3(P, 5, sd+3)*.22+(g-.5)*.9-ss(P[:,1], .5, SURF)*.12, .02, .22)*ss(SURF-.10-P[:,1]+q*.10, -.02, .06); gr = mix(mix('#14906c', '#3cbc86', ss(n[:,1]*.8+nz3(P, 7)*.5, -.5, .5)), '#a6ecc0', ss(n[:,1]*.7+nz3(P, 11, 5)*.55, .55, 1.0)*.85); c = mix(c, gr, m)
        return mix(chim(P, c), '#f4ffff', ss(-np.abs(P[:,1]-SURF-.015*q), -.045, -.015)*.8*(P[:,2] < ZT))
    return f
def cot(x, z, a, h, k=0, g=.5, n=20, chan=True, vat=.0):      # hòn đá đứng trong vịnh; vat = mặt trên phẳng
    top = [(1-.10*vat, .90), (.93, .955), (.80, .99), (.45, 1.0)] if vat else [(.84, .76), (.68, .89), (.42, .97), (.16, 1.0)]
    khoi(x, z, [(a*1.18, -.25), (a*1.14, h*.10), (a*1.05, h*.25), (a*.98, h*.42), (a*.97, h*.58)]+[(a*q, h*t) for q, t in top], da_a(k, g, int(x*7) % 9), n=n, am=.13 if not vat else .07)
    if chan: W.block(x, z, a*1.12)
def hon(x, z, a, k=0, g=.8, n=12, chan=False):
    khoi(x, z, [(a*.96, -.1), (a, a*.22), (a*.86, a*.48), (a*.55, a*.68), (a*.2, a*.74)], da_a(k, g, int(x*5) % 9), n=n, am=.15)
    if chan: W.block(x, z, a)
W.zone('a')
cot(-3.35, -3.15, 1.42, SURF+.36, 0, .62, 28, vat=1); W.mark('bemay', -3.35, G(A-3.35,-3.15)+SURF+.36, -3.15)      # bệ đá máy đậu
for x, z, a, h, k, g in ((4.55,-4.5,1.05,2.95,2,.5), (3.6,-7.2,.8,2.2,1,.5), (-1.5,-7.6,.75,2.0,1,.5), (1.3,-10.2,.9,2.3,2,.45), (-6.9,-5.4,1.6,3.4,2,.45), (-9.0,-9.0,2.0,4.4,1,.45), (-4.4,-10.2,1.2,2.6,0,.45)): cot(x, z, a, h, k, g, 24 if a > 1 else 20)
cot(-1.35, -4.9, .52, 1.30, 2, .9, 16); cot(1.75, -4.9, .60, 1.34, 0, .95, 16); cot(-5.9, -2.5, .62, 1.9, 1, .7, 18)
for x, z, a, k in ((-.15,-3.6,.46,0), (1.0,-3.4,.34,1), (3.6,-3.3,.48,2), (-1.55,-3.0,.30,1), (4.9,-2.2,.30,0), (2.6,-4.0,.42,1), (.25,-4.9,.5,1), (-5.0,-1.95,.34,2), (6.3,-1.9,.36,2), (-2.6,-5.9,.55,1), (4.9,-6.6,.7,0)): hon(x, z, a, k, .95, 13, a > .3 and z > -3)
for i in range(46):      # sỏi trên cát
    x = -8+16*((i*.618) % 1); z = -2.0-4.4*((i*.755) % 1) if i % 3 else r.uniform(1.15, 1.7); s = r.uniform(.05,.11); khoi(x, z, [(s, -.02), (s*.95, s*.3), (s*.5, s*.55)], da_a(i % 3, .2 if i % 4 else 1.1), n=7, am=.1)
def gonc(x0, x1, z, amp=.10, h=.035, w=.17, ph=0, c=('#dcb890', '#fff2d2')):      # gợn cát
    xs = np.arange(x0, x1+.01, .45); V_ = []
    for i, x in enumerate(xs): zz = z+amp*math.sin(x*1.3+ph)+.05*math.sin(x*3.1+ph*2); k = math.sin(math.pi*i/(len(xs)-1))**.5; g = G(W.x0+x, zz); V_ += [(x, g-.006, zz-w*.6), (x, g+h*k+.004, zz), (x, g-.006, zz+w*1.15)]
    W.mesh(V_, [(3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j) for i in range(len(xs)-1) for j in range(2)], lambda P, n: chim(P, mix(c[0], c[1], ss(n[:,1]*1.5+n[:,2]*.6, 1.0, 1.9)), .16), 'stone', flip_to=(0,1,0), smooth_=True, bake=False)
for k, z in enumerate((-1.25,-1.85,-2.5,-3.2,-4.1,-5.2,1.35)):
    for x0 in np.arange(-9, 5.2, 4.9): x = x0+r.uniform(-.5,.5)+(k % 2)*2.2; gonc(x, min(5.6, x+r.uniform(2.8,4.3)), z, ph=x0+k, w=.16+.03*k)
# mặt nước: nhìn được cả từ trên lẫn từ dưới; mép cắt sáng; vách phông dưới nước
xs, zs = np.arange(-41, -5.2, .9), np.r_[np.arange(ZT, -7, -.6), np.arange(-7, -20, -1.5), np.arange(-20, -89, -7)]; nx = len(xs); W.zone('all', 0)
VN = [(float(x), SURF+(.018*math.sin(x*1.9+z*1.1)+.012*math.sin(z*3.1-x))*(z > -20), float(min(z, ZT-.6*D.ss(x, -7.3, -6.6)))) for z in zs for x in xs]; FN = [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(len(zs)-1) for i in range(nx-1)]
song = lambda a, b, tr: lambda P, n: mix(mix(a, b, ss(nz3(P*np.array([.8,1,1.3]), .5), -.4, .4)), '#ffffff', ss(-np.abs(nz3(P*np.array([.7,1,1.6]), .9, 4)), -.10, -.01)*tr*ss(P[:,2], -26, -6))
W.mesh(VN, FN, lambda P, n: mix(song('#54bedc', '#8fe0ec', .8)(P, n), '#8cc8ee', ss(-P[:,2], 18, 70)), 'glow', flip_to=(0,1,0), bake=False, smooth_=True)
W.mesh([(x, y-.012, z) for x, y, z in VN], FN, song('#7cd8e4', '#b4f2ee', .95), 'glow', flip_to=(0,-1,0), bake=False, smooth_=True)
xm = np.arange(-41, -6.75, .3); W.mesh([(float(x), SURF+.020*math.sin(x*2.3)+.014*math.sin(x*5.1+1)+d, ZT+.012) for d in (-.060, .030) for x in xm], [(i, i+1, len(xm)+i+1, len(xm)+i) for i in range(len(xm)-1)], lambda P, n: mix('#ffffff', '#b8f4f4', ss(np.sin(P[:,0]*3.3), -.2, 1)), 'glow', flip_to=(0,0,1), bake=False, smooth_=True)
W.mesh([(float(x), SURF+.020*math.sin(x*2.3)+.014*math.sin(x*5.1+1)+d, ZT+.010) for d in (-.125, -.055) for x in xm], [(i, i+1, len(xm)+i+1, len(xm)+i) for i in range(len(xm)-1)], '#2f9cc0', 'glow', flip_to=(0,0,1), bake=False, smooth_=True)
ys = (-1.2, -.3, .2, .6, 1.0, SURF+.01); xv = np.arange(-42, -3.8, 2.0); W.mesh([(float(x), y, -15.5-.6*math.sin(x*.4)) for y in ys for x in xv], [(j*len(xv)+i, j*len(xv)+i+1, (j+1)*len(xv)+i+1, (j+1)*len(xv)+i) for j in range(len(ys)-1) for i in range(len(xv)-1)], lambda P, n: mix(mix('#4cb0cc', '#74d0de', ss(P[:,1], -.3, .7)), '#a8ecec', ss(P[:,1]+.1*np.sin(P[:,0]), .7, 1.45)), 'glow', flip_to=(0,0,1), bake=False, smooth_=True)
for x, z, a, h in ((-30,-30,3.5,5.0), (-26,-34,5,4.0), (-15.5,-38,4.5,4.6), (-11,-42,6,3.8), (-19.5,-33,2.0,3.2)): khoi(x, z, [(a*1.2, -1), (a*1.05, h*.4), (a*.8, h*.75), (a*.4, h*.95), (a*.1, h)], lambda P, n: mix(mix('#8c9cd0', '#c4b8dc', ss(n[:,1]+nz3(P,.5)*.5, -.5, .6)), '#f8dcd4', ss(P[:,1]+nz3(P,.6), 2.6, 4.6)), n=14, y=0, am=.14, f=.6, prof_='distant', bake=False)      # đảo đá xa
for x, z, a, h, k in ((-7.0,-2.35,.55,1.15,0), (-6.8,-1.75,.34,.62,1)): cot(x, z, a, h, k, .7, 18)      # đá dưới chân mỏm ngăn vịnh với đồng băng
# ═════ b · đồng băng
W.zone('b')
BG = lambda sd=0, xanh=0.0: lambda P, n: mix(mix(mix('#5fa8e0', '#b8e0f8', ss(n[:,1]*.5+n[:,2]*.35-n[:,0]*.25+nz3(P, 1.6, sd)*.45, -.6, .55)), '#ffffff', ss(n[:,1]+nz3(P, 2.2, sd)*.25, .30, .72)), '#4a74cc', ss(nz3(P*np.array([.6,2.2,.6]), 1.5, sd+2), .22, .5)*.45*(1-ss(n[:,1], .3, .7)))
def bang(x, z, a, h, sd=None, n=9, chan=True, k=2, tron=.0):      # khối băng gãy cạnh, mặt dốc, chóp tuyết
    sd = int(r.integers(99)) if sd is None else sd; q = np.random.default_rng(sd)
    for i in range(k):
        dx, dz = (0, 0) if i == 0 else (a*q.choice((-1,1))*q.uniform(.75,1.0), a*q.uniform(.0,.6)); aa, hh = (a, h) if i == 0 else (a*q.uniform(.5,.7), h*q.uniform(.42,.68)); m = 7; lx, lz = q.uniform(-.14,.14)*hh, q.uniform(-.08,.06)*hh; g = thap(x+dx, z+dz, aa*.9)-.08; ry = q.uniform(0,6.28); R_ = [q.uniform(.80,1.12) for _ in range(m)]; V_ = []
        for rr, hq, nghi in ((1.10,0,0), (1.0,.35,0), (.86,.74,.0), (.70,.96,1.0), (.40,1.03,1.0)):
            for t in range(m): an = ry+2*math.pi*t/m; V_.append((x+dx+aa*rr*R_[t]*math.cos(an)+lx*hq, g+hh*(hq+nghi*.10*math.cos(an+sd)), z+dz+aa*rr*R_[t]*.85*math.sin(an)+lz*hq))
        V_.append((x+dx+lx, g+hh*1.04, z+dz+lz)); F_ = [(j*m+t, (j+1)*m+t, (j+1)*m+(t+1) % m, j*m+(t+1) % m) for j in range(4) for t in range(m)]+[(4*m+t, len(V_)-1, 4*m+(t+1) % m) for t in range(m)]; W.mesh(V_, F_, BG(sd), 'stone', smooth_=False)
        if chan: W.block(x+dx, z+dz, aa*.98)
def tuyet(x, z, a, h=.3, b=None, n=18, chan=False):      # đụn tuyết tròn mềm
    khoi(x, z, [(a, -.06), (a*.90, h*.42), (a*.68, h*.76), (a*.38, h*.95), (a*.12, h)], lambda P, nn: mix(mix('#a8ccf0', '#eef6ff', ss(nn[:,1]+nn[:,2]*.3, .1, .8)), '#ffffff', ss(nn[:,1], .75, .98)), n=n, am=.08, sq=b or .6)
    if chan: W.block(x, z, a*.9, a*(b or .6)*.9)
NLX, NLZ = .95, -15.0; PFN = [(4.3,-.6), (3.55,.35), (2.75,1.30), (2.05,2.25), (1.42,3.20), (1.0,3.95), (.84,4.30), (.66,4.24), (.50,4.0)]      # núi lửa xa phủ tuyết
khoi(NLX, NLZ, PFN, lambda P, n: mix(mix(mix('#5460b0', '#a898cc', ss(n[:,1]+nz3(P, 1.1)*.5, -.1, .8)), '#ffffff', ss(nz3(P*np.array([1.5,.28,1.5]), .95, 6)+.55*n[:,1]-.16*(P[:,1]-2.2), -.02, .26)), '#ff9a5c', ss(P[:,1]+nz3(P,2)*.3, 4.0, 4.35)*.85), n=34, y=0, am=.07, f=1.1, sq=1.0)
W.mesh([(NLX+.52*math.cos(t), 4.06, NLZ+.52*math.sin(t)) for t in np.arange(16)*2*math.pi/16]+[(NLX, 4.16, NLZ)], [(i, (i+1) % 16, 16) for i in range(16)], '#ffb04c', 'glow', bake=False, flip_to=(0,1,0)); W.mark('mieng', NLX, 4.35, NLZ)
for a_, y_ in ((1.25,3.7), (1.9,3.9)):      # vệt đỏ chảy trên sườn
    L = [(NLX+math.cos(a_)*np.interp(y, [p[1] for p in PFN[1:7]], [p[0] for p in PFN[1:7]])*1.03, y, NLZ+math.sin(a_+.05*math.sin(y*4))*np.interp(y, [p[1] for p in PFN[1:7]], [p[0] for p in PFN[1:7]])*1.05) for y in np.linspace(4.28, y_-1.4, 6)]; W.add([cap(p, q, .085-.010*i, .085-.010*(i+1)) for i, (p, q) in enumerate(zip(L, L[1:]))], '#ff8a4c', 'glow', res=.3, bake=False)
for x, z, a, h in ((-3.4,-34,6,6.4), (3.8,-37,6.5,7.4), (.2,-42,7,6.2), (-4.4,-22,2.6,3.3), (4.6,-22,2.4,2.9)):      # dãy núi băng xa
    khoi(x, z, [(a, -1), (a*.72, h*.30), (a*.44, h*.62), (a*.20, h*.88), (a*.05, h)], lambda P, n, h=h: mix(mix('#7c9cdc', '#c8dcf6', ss(n[:,0]*-.6+n[:,2]*.3+nz3(P,.6)*.4, -.5, .5)), '#ffffff', ss(P[:,1]/h+nz3(P,.8)*.25, .38, .62)*.9), n=11, y=0, am=.20, f=.7, prof_='distant', sm=False, bake=False)
for x, z, a, h, s in ((-5.05,-4.9,.9,2.5,4), (-3.0,-6.7,.85,1.7,9), (4.7,-4.9,.95,2.7,14), (3.3,-6.6,.75,1.55,21), (-5.6,-2.55,.55,1.05,26), (5.5,-2.5,.60,1.25,31), (-1.1,-8.7,.9,1.5,37), (4.5,-8.4,1.0,2.7,44), (-4.6,-8.2,1.0,2.9,47), (4.2,-9.6,.9,2.0,52)): bang(x, z, a, h, s, k=3 if a > .8 else 2)
for x, z, a, h in ((-4.3,-3.6,1.1,.34), (-1.6,-4.4,1.3,.30), (1.1,-5.2,1.5,.36), (3.6,-3.5,1.0,.32), (-3.4,-9.4,2.2,.6), (2.4,-10.4,2.6,.7), (-5.3,-1.55,.55,.20), (5.1,-1.5,.5,.18), (-7.4,-6,1.4,.5), (-2.9,1.55,.6,.10), (3.1,1.6,.7,.10)): tuyet(x, z, a, h)
def phien(x, z, w, d, ng, yaw, sd):      # phiến băng dựng nghiêng, mép xanh
    q = np.random.default_rng(sd); m = 6; R_ = [(w*q.uniform(.78,1.1)*math.cos(2*math.pi*i/m), d*q.uniform(.78,1.1)*math.sin(2*math.pi*i/m)) for i in range(m)]; M_ = rotm((ng, yaw, 0)); g = G(W.x0+x, z); V_ = [tuple(np.array([x, g+.10, z])+M_@np.array([a*k, y, b*k])) for y, k in ((.09,.92), (.05,1.0), (-.10,.97)) for a, b in R_]
    W.mesh(V_, [tuple(range(m))[::-1]]+[(j*m+i, j*m+(i+1) % m, (j+1)*m+(i+1) % m, (j+1)*m+i) for j in (0,1) for i in range(m)], BG(sd), 'stone', smooth_=False)
for i, (x, z) in enumerate(((-2.35,-3.5), (.25,-3.3), (1.05,-3.6), (-.5,-3.55), (4.2,-2.1), (4.75,-2.9), (2.9,-4.7), (-1.9,-5.6), (5.9,-1.45))): phien(x, z, r.uniform(.34,.52), r.uniform(.24,.34), r.uniform(-52,-20), r.uniform(-40,40), 60+i)
def nut(pts, w=.05, y=.014, c=('#58b4ec', '#a4e0fa')):      # khe băng xanh
    V_, F_ = [], []
    for i, (x, z) in enumerate(pts):
        x0, z0 = pts[max(0,i-1)]; x1, z1 = pts[min(len(pts)-1,i+1)]; dx, dz = x1-x0, z1-z0; L = math.hypot(dx, dz) or 1; q = w*(.25 if i in (0, len(pts)-1) else 1)*r.uniform(.7,1.3); V_ += [(x-dz/L*q, G(W.x0+x,z)+y, z+dx/L*q), (x+dz/L*q, G(W.x0+x,z)+y, z-dx/L*q)]
        if i: b = 2*(i-1); F_.append((b, b+1, b+3, b+2))
    W.mesh(V_, F_, lambda P, n: mix(c[0], c[1], ss(nz3(P, 4), -.3, .5)), 'stone', bake=False, flip_to=(0,1,0))
def ngoan(x0, z0, x1, z1, n=6, amp=.14): return [(x0+(x1-x0)*t+r.uniform(-amp,amp)*(0<i<n), z0+(z1-z0)*t+r.uniform(-amp,amp)*(0<i<n)) for i, t in enumerate(np.linspace(0,1,n+1))]
for q in ((-5.0,-.9,-3.2,-1.4), (-3.2,-1.4,-2.3,-1.05), (.3,-1.5,1.2,-2.3), (2.9,-1.0,5.0,-.65), (-2.2,1.25,.1,1.5), (1.5,1.3,3.4,1.55), (-.9,-2.4,.3,-1.5), (-4.4,.9,-3.4,1.5), (3.4,-1.8,2.9,-1.0)): nut(ngoan(*q), .045)
for i in range(30): x = -6+12*((i*.618) % 1); z = r.uniform(-2.3,-1.25) if i % 3 else r.uniform(1.2,1.7); s = r.uniform(.05,.12); khoi(x, z, [(s, -.02), (s*.8, s*.6), (s*.3, s*.85)], BG(i), n=5, am=.1, sm=False)
def mom(x, zn, k, c0, c1):      # mỏm đá đầu sống núi: nửa bên trái màu khu này, nửa bên phải màu khu kia
    W.zone(zn); g0, g1 = c0, c1; khoi(x, -2.75, [(1.10, 0), (1.04, .7), (.96, 1.5), (.80, 2.3), (.58, 2.85), (.30, 3.15)], lambda P, n: mix(g0(P, n), g1(P, n), ss(P[:,0]-(P[:,0].max()+P[:,0].min())/2+.2*nz3(P, 2), -.08, .22)), n=22, y=-.3, am=.13, sd=k); W.block(x, -2.75, 1.1)
mom(-5.95, 'b', 5, da_a(2, .35, 4), BG(5)); mom(6.05, 'b', 8, BG(8), lambda P, n: mix(mix('#c8683f', '#f4ac78', ss(np.sin(P[:,1]*6+nz3(P,1.2)*2)+n[:,1], -.8, .9)), '#ffe0b8', ss(n[:,1], .4, .9)))
# ═════ c · bờ biển Úc ngày nay
W.zone('c')
def nam(x, z, a, h, n=18, y=None, sd=None):      # đá nấm xtrô-ma-tô-lít: chân thắt, mũ phồng, lớp ngang; phần nhô khỏi nước phủ màng xanh ô liu
    sd = int(r.integers(99)) if sd is None else sd; y = G(W.x0+x, z)-.05 if y is None else y; wy = D.NUOC_C
    def col(P, nn):
        q = nz3(P, 2.6/max(a,.3), sd); l = np.sin(P[:,1]*52+q*2.2); c = mix(mix('#a87858', '#e8bc8c', ss(l, -.6, .7)), '#f4d8ac', ss(nn[:,2]*.5+nn[:,1]*.3+q*.3, .2, .8)*.5); m = ss(nn[:,1]+q*.40, .48, .88); g = mix(mix('#55855c', '#93ae68', ss(q+nn[:,1]*.3, -.3, .6)), '#dce4a0', ss(nn[:,1]+nz3(P, 9/max(a,.3))*.35, .85, 1.2)*.9); c = mix(c, g, m)
        u = ss(wy-P[:,1], -.02, .05); return mix(mix(c, '#2f9aa8', u*(.45+.35*ss(-z, 2, 8))), '#f0fff8', ss(-np.abs(P[:,1]-wy-.01*q), -.030, -.008)*.75)
    khoi(x, z, [(a*.66, 0), (a*.60, h*.20), (a*.66, h*.38), (a*.94, h*.54), (a*1.0, h*.66), (a*.96, h*.79), (a*.80, h*.91), (a*.52, h*.975), (a*.2, h)], col, n=n, y=y, am=.10, f=1.3, sd=sd, sq=.94); W.block(x, z, a)
NAM = [(-.75,-2.85,.42,.90), (.60,-3.25,.50,1.02), (2.85,-2.75,.44,.92), (-1.75,-4.5,.50,1.04), (1.85,-4.6,.56,1.12), (3.75,-4.5,.52,1.06), (.15,-5.8,.60,1.18), (2.9,-6.7,.60,1.22), (-1.5,-7.5,.62,1.26), (1.1,-8.9,.70,1.40), (4.4,-8.6,.66,1.34), (-.8,-11.0,.74,1.55), (3.1,-11.4,.78,1.6)]
for i, (x, z, a, h) in enumerate(NAM): nam(x, z, a, h, 20 if z > -4.2 else 15 if z > -7 else 12, sd=i*3)
# biển xa, bọt sóng mép bờ
W.zone('all', 0); xs = np.arange(7.5, 46, 1.6); zs = np.r_[np.arange(-7.2, -20, -1.6), np.arange(-20, -89, -8)]; nx = len(xs); W.mesh([(float(x)-(6 if z < -18 else 0), D.NUOC_C-.03, float(z)) for z in zs for x in xs], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(len(zs)-1) for i in range(nx-1)], lambda P, n: mix(mix(mix('#48c0d0', '#1f7cb6', ss(-P[:,2]+nz3(P,.2)*3, 8.0, 17)), '#6cbcec', ss(-P[:,2], 48, 88)), '#ffffff', ss(-np.abs(nz3(P*np.array([.5,1,1.6]), .8, 4)), -.07, -.01)*.55*ss(P[:,2], -34, -12)), 'glow', flip_to=(0,1,0), bake=False, smooth_=True)
W.zone('c')
mep = [(x, -1.72-.10*math.sin(x*1.4)-.06*math.sin(x*3.1)) for x in np.arange(-2.4, 6.5, .3)]; nut([(x, z) for x, z in mep], .055, .0, ('#ffffff', '#f4fffa'))
# cỏ cồn, bụi thấp (chỉ khu này)
def co(x, z, s=.5, n=15, c=('#7c8a4c', '#c8c070', '#f4e4a4'), sd=1):
    q = np.random.default_rng(int(abs(x*31+z*17))+sd); V_, F_ = [], []; g = G(W.x0+x, z)-.02
    for i in range(n):
        an = q.uniform(0, 6.28); ln = s*q.uniform(.65,1.1); be = q.uniform(.18,.75); px, pz = -math.sin(an), math.cos(an); b = len(V_)
        for t, w in ((0,.022), (.45,.018), (.8,.010), (1,.0015)): o = be*ln*t*t; V_ += [(x+math.cos(an)*(.05*s+o)+px*w*s*2, g+ln*(t-.25*be*t*t), z+math.sin(an)*(.05*s+o)+pz*w*s*2), (x+math.cos(an)*(.05*s+o)-px*w*s*2, g+ln*(t-.25*be*t*t), z+math.sin(an)*(.05*s+o)-pz*w*s*2)]
        for j in range(3): f = (b+2*j, b+2*j+1, b+2*j+3, b+2*j+2); F_ += [f]
    W.mesh(V_, F_, lambda P, nn: mix(mix(c[0], c[1], ss((P[:,1]-g)/s, 0, .5)), c[2], ss((P[:,1]-g)/s, .45, .95)), 'foliage', flip_to=(0,.3,1), bake=False, smooth_=True)
def bui(x, z, s=.5, c=('#5c8a66', '#a8c484'), n=5):
    q = np.random.default_rng(int(abs(x*13+z*29))); g = thap(x, z, s*.7); W.add([ell((x+q.uniform(-.55,.55)*s, g+.30*s+q.uniform(-.05,.2)*s, z+q.uniform(-.35,.35)*s), s*q.uniform(.38,.58), s*q.uniform(.30,.44), s*q.uniform(.36,.5)) for _ in range(n)], lambda P, nn: mix(mix(c[0], c[1], ss(nn[:,1]+nz3(P, 7/s*.5)*.7, -.4, .8)), '#e0e8ac', ss(nn[:,1]+nz3(P, 12/s*.5, 3)*.5, .85, 1.25)), 'foliage', res=.36)
    if s > .34: W.block(x, z, s*.8)
for x, z, s in ((-5.3,-1.9,.5), (-4.7,-1.7,.5), (-4.1,-2.9,.6), (-2.6,-3.6,.55), (-3.7,-4.5,.7), (6.3,-1.75,.5), (6.9,-2.3,.6), (7.6,-1.8,.55), (6.6,-3.3,.65), (7.7,-3.3,.7), (8.6,-2.4,.6), (7.2,-4.6,.75), (8.6,-4.8,.8), (-5.4,1.5,.36), (5.4,1.55,.34), (2.0,1.75,.24), (-2.3,1.75,.26)): co(x, z, s, 17 if s > .45 else 11)
for x, z, s, c in ((-3.5,-4.3,.62,('#3f8478','#9cc48c')), (-2.3,-3.3,.30,('#7c9468','#ccd08c')), (-4.1,-5.3,.6,('#3a7a7a','#8cbc90')), (-3.9,-6.6,.8,('#6c8c60','#b8c880')), (7.1,-2.9,.55,('#3f8478','#9cc48c')), (8.3,-3.9,.75,('#7c9468','#ccd08c')), (6.7,-5.6,.7,('#3a7a7a','#8cbc90')), (8.9,-6.4,1.0,('#3f8478','#9cc48c')), (-4.9,-1.45,.30,('#7c9468','#ccd08c'))): bui(x, z, s, c)
# vách sa thạch đỏ xa, hải đăng (ngày nay có người ở), cầu gỗ đi xem đá, thuyền buồm
DOv = lambda P, n: mix(mix(mix('#d07458', '#f2a870', ss(np.sin(P[:,1]*5.5+nz3(P,.8)*1.5)+n[:,1]*.5, -.7, .8)), '#ffe0b0', ss(n[:,1]+nz3(P,1)*.2, .55, .95)*.9), '#8468a0', ss(-P[:,1]+nz3(P,.7)*.4, .0, .8)*.3)
for x, z, a, h, q in ((9.6,-13.5,3.4,2.5,.8), (13.5,-15.5,4,3.2,.8), (-1.6,-27,3.2,2.4,.7), (2.6,-31,4.2,1.9,.6)): khoi(x, z, [(a*1.06, -.9), (a, 0), (a*.95, h*.35), (a*.97, h*.42), (a*.90, h*.72), (a*.92, h*.80), (a*.84, h), (a*.4, h*1.03)], DOv, n=26, y=0, am=.14, f=.9, sq=q)
hx, hz, hy = 9.0, -13.6, 2.45; W.add(lathe([(.50,0), (.46,.1), (.30,1.9), (.40,1.95), (.40,2.02), (.24,2.04), (.24,2.34), (.34,2.36), (.05,2.66), (0,2.70)], (hx,hy,hz), n=20), lambda P, n: mix(mix('#fffaf0', '#e8604c', (np.sin((P[:,1]-hy)*6.6+.3) > 0)*(P[:,1] < hy+1.92)), '#e8604c', (P[:,1] > hy+2.33)*1.0), 'architecture', res=.5); W.add(cyl((hx,hy+2.05,hz), (hx,hy+2.33,hz), .245, .245, n=14), '#ffe89a', 'glow', bake=False)
W.pier(4.55, 5.55, -6.9, -1.35, y=.10, col='#f0d4a8')
for x in (4.62, 5.48):
    for z in np.arange(-1.5, -6.9, -1.05): W.cyl((x, .08, float(z)), .038, .52, '#b88a62', prof='wood', r2=.034)
    W.add([tube([(x, .55-.09*math.sin(math.pi*((t*5.2) % 1.0001)), -1.5-t*5.25) for t in np.linspace(0, 1, 26)], .016)], '#fff4dc', 'prop', res=.3)
W.block(5.05, -1.75, .52, .4); lifering(W, 4.60, .34, -1.44, .17)
sailship(W, -3.4, -24, D.NUOC_C, 1.25, sail='#fffaf0'); sailship(W, 3.6, -33, D.NUOC_C, 1.5, hull='#3f86b8', sail='#ffe0a8'); buoy(W, 1.9, -13.5, D.NUOC_C, 1.3)
for i in range(34):      # vỏ sò, sỏi trắng trên bãi
    x = -5+11*((i*.618) % 1); z = r.uniform(-1.5,-.95) if i % 3 else r.uniform(1.15,1.75); s = r.uniform(.03,.06); W.add(ell((x, G(C+x,z)+s*.25, z), s*1.2, s*.5, s, (0, r.uniform(0,90), 0)), ('#ffffff', '#ffd8c4', '#f4b49c', '#fff0d0')[i % 4], 'stone', res=.3)
W.add([tube(curve([(-2.25,.05,-1.42), (-1.9,.10,-1.52), (-1.55,.07,-1.50), (-1.25,.13,-1.62)], 4), .060, .035), cap((-1.85,.10,-1.52), (-1.72,.27,-1.60), .026, .012)], lambda P, n: mix('#a88c74', '#f0dcc0', ss(n[:,1]+nz3(P*np.array([1,5,5]), 5)*.4, -.5, .8)), 'wood', res=.4)      # khúc gỗ trôi
for k, z in enumerate((-.95,-1.3,1.35,1.75)):
    for x0 in (-5.2, -1.2, 2.6): gonc(x0+(k % 2)*.9, x0+(k % 2)*.9+3.2, z, ph=x0+k, c=('#f0d0a4', '#fff8e8'), h=.022)
W.mountains('low', amp=.42); report() if 'LIST' in os.environ else None; W.zone('c'); W.mark('danam', .6,.9,-3.25); W.zone('all', 0); W.finish(bake='nobake' not in sys.argv)
