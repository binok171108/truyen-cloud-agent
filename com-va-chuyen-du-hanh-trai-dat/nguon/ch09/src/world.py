# Chương 9 · Trái Đất quả cầu tuyết.  a: bờ đá đen trong mưa, vây đá nghiêng chĩa ra biển (x -12) · b: khe băng xanh ngọc, hai vòm băng (x 0) · d: đồng băng lát tấm nhiều cạnh, núi lửa đen (x 12) · c: biển sâu có lá Charnia, rồi thềm cát nông của Dickinsonia (x 25 và 33,5)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
import hinh as H
class Dat(World):
    def _terrain(self):
        super()._terrain(); P = K(V(self.terr)); x, y, z = P.T; Q = P*np.array([1,0,1]); a = nz3(Q, .22, 5); b = nz3(Q, .7, 9); e = nz3(Q, 1.7, 3)
        da = mix(mix('#6a7594', '#8e9ab6', ss(b+.4*e, -.5, .5)), '#a9b0c4', ss(e-.2*a, .15, .6)*.65); da = mix(da, '#545d80', ss(a+.3*b, .15, .6)*.55); da = mix(da, '#c8b8b4', ss(e+b, .5, 1.1)*.5)
        khe = mix(mix('#bfe6f4', '#ecfaff', ss(b+.3*a, -.45, .5)), '#8fd0ea', ss(e-.3*b, .12, .55)*.75); khe = mix(khe, mix('#5cb8dc', '#a4e0f0', ss(b, -.4, .5)), ss(y+.15*e, .4, 1.3)*.8)
        khe = mix(khe, '#b4c6de', ss(-z, 7, 11))
        bg = mix(mix('#a8d0fa', '#e2f0ff', ss(b+.3*a, -.45, .5)), '#7cb8f4', ss(e-.3*b, .15, .6)*.6); bg = mix(bg, '#ffc4c8', ss(a-.2*e, .05, .5)*.75)
        sau = mix(mix('#c4b0c4', '#ead8d0', ss(b+.3*a, -.45, .5)), '#a898c4', ss(e-.3*b, .1, .6)*.6)
        nong = mix(mix('#f0d4a4', '#fff0cc', ss(b+.3*a, -.45, .5)), '#dcb0a0', ss(e-.2*b, .15, .6)*.6)
        xr = x-.35*np.sin(z*.7); c = mix(da, khe, ss(xr+.35*np.sin(z*.7), -5.5, -4.8)); c = mix(c, bg, ss(xr, 5.8, 6.5)); c = mix(c, sau, ss(xr, 18.0, 18.9)); c = mix(c, nong, ss(xr+.8*b, 28.6, 31.2)); self._col(self.terr, c)
W = Dat('/home/user/book/ch09', zones=dict(a=H.A, b=H.B_, d=H.D_, c=H.C), theme='desert', seed=93, path=None, ground=H.dat, margin=14, theme_over=dict(density=0.0, flowers={}, hill=.5, ground=['#8e9ab6', '#a9b0c4', '#6a7594'], far=['#a8bcd8', '#d4e2f2'], leaf=['#7c8cb0', '#a4b4d0', '#ccd8e8', '#eef4fa'], grass=['#a9b0c4', '#8e9ab6', '#7c88a8', '#6a7594'], mount=['#90a8d0', '#bccce6', '#eef4fc'], edge='#a9b0c4', beach=0))
import kho; kho.mo(W, 1.0); r = np.random.default_rng(93); G = W.h
def thap(x, z, a): return min(G(W.x0+x+a*i, z+a*j) for i, j in ((0,0),(1,0),(-1,0),(0,1),(0,-1)))
def khoi(x, z, prof, col, n=16, y=None, am=.12, f=1.5, sd=None, sq=.9, prof_='stone', sm=True, bake=True, chan=0):      # khối tròn mềm quanh trục, prof = (bán kính, cao) từ chân lên
    y = thap(x, z, prof[0][0]*.8) if y is None else y; sd = int(r.integers(99)) if sd is None else sd; yaw = r.uniform(0, 6.28); m = len(prof); V_ = []
    for rr, h in prof:
        for i in range(n): t = 2*math.pi*i/n; k = 1+am*nz3(np.array([[math.cos(t)*1.1+sd, h*f*.5, math.sin(t)*1.1]]), f, sd)[0]; V_.append((x+rr*k*math.cos(t+yaw), y+h, z+rr*k*sq*math.sin(t+yaw)))
    V_.append((x, y+prof[-1][1]+.02*prof[-1][0], z)); F_ = [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(m-1) for i in range(n)]+[(len(V_)-1, (m-1)*n+(i+1) % n, (m-1)*n+i) for i in range(n)]; W.mesh(V_, F_, col, prof_, smooth_=sm, bake=bake)
    if chan: W.block(x, z, prof[0][0]*chan)
tron = lambda a, h: [(a*.96, -.1), (a, h*.25), (a*.86, h*.62), (a*.55, h*.90), (a*.2, h)]
# ═════ a · bờ đá đen
DEN = lambda sd=0: lambda P, n: mix(mix(mix('#3e4768', '#7583a6', ss(n[:,1]*.7+n[:,2]*.25+nz3(P, 1.7, sd)*.5, -.6, .6)), '#b4c4de', ss(n[:,1]+nz3(P, 3, sd)*.3, .45, 1.0)*.85), '#8c7c98', ss(np.sin(P[:,1]*5+nz3(P, 1.2, sd+4)*3+P[:,0]*1.4), .55, .95)*.45)
W.zone('a')
for v in H.VAY:      # phiến đá nghiêng như vây cá, mỗi chỗ vài phiến song song
    x, z, L, h, t, yaw, ng, sd = v; q = np.random.default_rng(sd); xa = z < -7
    for k in range(3 if not xa else 2):
        kk = (1, .74, .55)[k]; v2 = (x+(0,-.55,.62)[k]*L*.22, z+(0,.44,-.40)[k]*(1 if k < 2 else 1), L*kk, h*kk, t*(1,.85,.8)[k], yaw+q.uniform(-4,4), ng, sd+k*20); vien = H.vien_vay(v2[2], v2[3], v2[7]); m = len(vien); c = np.mean(vien, 0); g = min(thap(v2[0], v2[1], L*.3), 0)-.1; T = v2[4]/2
        P_ = [(px, py, s*T*.55) if e else (c[0]+(px-c[0])*.90, c[1]+(py-c[1])*.90, s*T) for s, e in ((1,0), (1,1), (-1,1), (-1,0)) for px, py in vien]; V_ = H.goc_vay(v2, P_, g)
        W.mesh(V_, [tuple(range(m))[::-1], tuple(range(3*m, 4*m))]+[(j*m+i, j*m+(i+1) % m, (j+1)*m+(i+1) % m, (j+1)*m+i) for j in range(3) for i in range(m)], DEN(sd+k), 'stone', smooth_=False)
    if z > -6: W.block(x, z, L*.5, .7, yaw=yaw)
for x, z, a, h in ((-1.4,-3.9,.62,.30), (.6,-4.1,.8,.34), (-4.1,-4.3,.5,.34), (6.3,-2.2,.5,.42), (-6.4,-2.3,.6,.5), (3.0,-4.2,.5,.3), (-.4,-4.9,.5,.22), (-2.3,-5.2,.6,.3), (2.3,-6.2,.7,.3), (-5.6,-1.5,.32,.24), (5.3,-1.6,.36,.26)): khoi(x, z, tron(a, h), DEN(int(x*7) % 9), n=12, am=.16, sq=.75, chan=.95)
for i in range(44): x = -6.6+13*((i*.618) % 1); z = -1.5-2.1*((i*.755) % 1) if i % 3 else r.uniform(1.2, 1.75); s = r.uniform(.05,.12); khoi(x, z, [(s, -.02), (s*.95, s*.35), (s*.5, s*.6)], DEN(i % 7), n=7, am=.1)
for x, z, a in ((-1.9,-1.75,.52), (.35,-2.75,.62), (3.9,-1.7,.48), (-4.6,-.95,.34), (1.5,1.45,.5), (-2.6,1.5,.42), (4.7,1.35,.36), (-.7,-3.1,.36)):      # vũng nước mưa trên đá
    n = 18; q = r.uniform(0, 6); W.mesh([(x+a*s*(1+.16*math.sin(3*t+q)+.08*math.sin(5*t))*math.cos(t), G(W.x0+x, z)+y, z+a*.56*s*(1+.14*math.sin(2*t+q))*math.sin(t)) for s, y in ((1,.012), (.86,.016)) for t in np.arange(n)*2*math.pi/n]+[(x, G(W.x0+x, z)+.018, z)], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[(n+i, n+(i+1) % n, 2*n) for i in range(n)], lambda P, nn: mix(mix('#7cb8dc', '#c8ecf8', ss(nz3(P, 2.4), -.3, .5)), '#e8f8ff', ss(P[:,2]-z+nz3(P,3)*.1, -.1*a, .5*a)*.6), 'stone', flip_to=(0,1,0), smooth_=True, bake=False)
W.water(-16, 4.6, -66, -5.2, H.BIEN_A, shore=1.5); W.mark('diacau', 2.35, 1.35, -2.55)
# ═════ b · khe băng xanh ngọc
W.zone('b')
NG = lambda sd=0, sau=0.0: lambda P, n: mix(mix(mix('#2f93c4', '#7fd4ea', ss(n[:,1]*.45+n[:,2]*.35+nz3(P, 1.1, sd)*.55+P[:,1]*.14-.25-sau, -.6, .6)), '#e6fbff', ss(n[:,1]*.8+nz3(P, 1.6, sd+3)*.4+P[:,1]*.10-.2-sau, .32, 1.0)), '#4f78cc', ss(np.sin(P[:,1]*3.4+nz3(P, .8, sd+5)*2.6), .62, .98)*.38)
def vach(path, h, sd, nx=26, ny=11, nga=.5):      # vách băng uốn lượn, lõm từng vốc như thìa múc kem, mép trên phủ tuyết
    p = np.array(path, float); s = np.linspace(0, len(p)-1, nx); px = np.interp(s, range(len(p)), p[:,0]); pz = np.interp(s, range(len(p)), p[:,1]); tx, tz = np.gradient(px), np.gradient(pz); L = np.hypot(tx, tz); ax, az = -tz/L, tx/L; V_ = []      # (ax, az) quay vào lòng khe
    if ax[nx//2]*(-px[nx//2]) < 0: ax, az = -ax, -az
    for j in range(ny+2):
        t = min(1, j/ny)
        for i in range(nx):
            hh = h*(.86+.16*math.sin(i*.55+sd)+.08*math.sin(i*1.3)); vo = .22*math.sin(i*.9+j*.35+sd)*math.sin(j*1.15+.5*math.sin(i*.6)); o = vo+nga*t**2.2-.18*(1-t)+(0 if j <= ny else -.55*(j-ny)); V_.append((px[i]+ax[i]*o, -.15+hh*t+(.16 if j == ny+1 else 0), pz[i]+az[i]*o))
    F_ = [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny+1) for i in range(nx-1)]; W.mesh(V_, F_, NG(sd), 'stone', smooth_=True, flip_to=(0,.05,1))
TR = [(-6.9,-1.5), (-5.3,-2.3), (-4.2,-3.6), (-3.5,-5.6), (-2.9,-8.2), (-1.8,-11)]; PH = [(7.0,-1.5), (5.6,-2.4), (4.7,-3.8), (4.1,-5.8), (3.6,-8.4), (2.6,-11)]
vach(TR, 3.5, 2); vach(PH, 3.9, 7)
for x, z in TR[:3]+PH[:3]: W.block(x, z, .95)
def vom(z0, xa, xb, cao, rr, sd, nga=.0, n=30, m=12):      # vòm băng: ống to nhỏ bắc qua khe, bụng lõm
    V_ = []
    for i in range(n+1):
        t = math.pi*i/n; cx, cw = (xa+xb)/2, (xb-xa)/2; c = (cx-cw*math.cos(t)*(1-.06*math.sin(t)), -.3+(cao+.3)*math.sin(t)**.72, z0+nga*math.sin(t)); d = (cw*math.sin(t), cao*.9*math.cos(t)); L = math.hypot(*d); ux, uy = -d[1]/L, d[0]/L; w = rr*(1.35-.55*math.sin(t)+.13*math.sin(i*1.1+sd)+.07*math.sin(i*2.3))
        for k in range(m): a = 2*math.pi*k/m; q = w*(1+.12*math.sin(3*a+i*.5+sd)); V_.append((c[0]+ux*q*math.cos(a), c[1]+uy*q*math.cos(a), c[2]+q*.85*math.sin(a)))
    W.mesh(V_, [(i*m+k, (i+1)*m+k, (i+1)*m+(k+1) % m, i*m+(k+1) % m) for i in range(n) for k in range(m)], NG(sd, .05), 'stone', smooth_=True)
vom(-4.7, -4.7, 5.1, 3.75, .52, 3, .25); vom(-7.7, -3.6, 4.2, 3.35, .46, 11, -.2, 24, 10); W.mark('vombang', .2, 3.75, -4.7)
xs, ys = np.linspace(-3.4, 4.2, 15), np.linspace(-.2, 5.2, 10); W.mesh([(float(x), float(y), -11.2+.25*math.sin(x*2)) for y in ys for x in xs], [(j*15+i, j*15+i+1, (j+1)*15+i+1, (j+1)*15+i) for j in range(9) for i in range(14)], lambda P, n: mix(mix('#4fb0dc', '#a8e8f4', ss(P[:,1]+nz3(P,.9)*.6, .4, 2.6)), '#f6ffff', ss(P[:,1]-.25*np.abs(P[:,0]-.3)+nz3(P,1.3)*.5, 2.2, 4.0)), 'glow', bake=False, flip_to=(0,0,1), smooth_=True)
def dun_(x, z, a, h, sq=.7, sd=0, chan=0): khoi(x, z, tron(a, h), lambda P, n: mix(mix('#7cc4e6', '#dff4fc', ss(n[:,1]+n[:,2]*.3+nz3(P,2,sd)*.3, -.1, .7)), '#ffffff', ss(n[:,1], .72, .98)), n=16, am=.10, sq=sq, chan=chan)
for x, z, a, h in ((-4.6,-1.75,.75,.42), (-3.3,-3.2,.8,.5), (4.7,-1.9,.65,.40), (-1.1,-5.6,1.2,.45), (2.2,-6.2,1.3,.5), (-5.9,-.95,.5,.3), (5.9,-1.1,.5,.3), (-.3,-9.0,1.5,.7)): dun_(x, z, a, h, sd=int(x*3) % 7, chan=.9)
def nhu(x, y0, z, L, a, sd):      # nhũ băng rủ, mềm như kem chảy
    W.add([cap((x, y0+.1, z), (x+.02, y0-L*.55, z), a, a*.55), cap((x+.02, y0-L*.5, z), (x+.01, y0-L, z), a*.55, a*.10)], lambda P, n: mix(mix('#56b4dc', '#c4f0fa', ss(n[:,2]*.6+n[:,1]*.3+(P[:,1]-y0)/L*.6, -.8, .5)), '#ffffff', ss(n[:,2]-n[:,0]*.4, .7, 1.1)), 'stone', res=.36)
for i, t in enumerate(np.linspace(.20, .80, 15)):      # một hàng nhũ băng dưới bụng vòm trước
    a = math.pi*t; x = .2-4.9*math.cos(a); y = -.3+4.05*math.sin(a)**.72-.50; nhu(x, y, -4.55+.25*math.sin(a)+.12*(i % 2), (.34,.62,.42,.80,.30)[i % 5], .085+.02*(i % 3), i)
for i in range(26): x = -5.2+10.4*((i*.618) % 1); z = -1.4-1.3*((i*.755) % 1) if i % 3 else r.uniform(1.2, 1.75); s = r.uniform(.05,.12); khoi(x, z, [(s, -.02), (s*.9, s*.5), (s*.4, s*.8)], NG(i % 5, -.3), n=7, am=.15)
# ═════ d · đồng băng và núi lửa đen
W.zone('d'); X0, X1, Z0, Z1 = H.VINH; W.water(X0, X1, Z0, Z1, H.VINH_Y, shore=.7)
TU = lambda P, n: mix(mix('#74b0f0', '#d8ecff', ss(n[:,1]+n[:,2]*.35+nz3(P,1.5)*.3, .0, .85)), '#ffffff', ss(n[:,1], .74, .98))
NUI = lambda sd, hh: lambda P, n: mix(mix(mix(mix('#4c3f6c', '#8c6c98', ss(n[:,1]*.6+n[:,2]*.3+nz3(P,1.2,sd)*.5, -.6, .7)), '#d08c90', ss(nz3(P*np.array([1.4,.4,1.4]),1.3,sd+2), .2, .6)*.6), '#eef6ff', ss(.30-P[:,1]/hh+.22*np.sin(np.arctan2(P[:,2]-P[:,2].mean(), P[:,0]-P[:,0].mean())*7+sd), -.05, .07)), '#ff9a5c', ss(P[:,1]/hh, .86, 1.0)*(hh > 1.6)*(hh < 4)*.8)
NLX, NLZ = 1.9, -12.2; PF = [(5.4,-.5), (4.5,.35), (3.6,1.15), (2.75,2.15), (2.15,3.05), (1.85,3.65), (1.62,3.80), (1.35,3.62), (1.2,3.2)]
khoi(NLX, NLZ, PF, NUI(4, 3.8), n=36, y=0, am=.10, f=1.2, sd=5, sq=.9); khoi(NLX-3.1, NLZ+1.4, [(1.9,-.3), (1.5,.5), (1.05,1.2), (.72,1.62), (.58,1.66), (.42,1.45)], NUI(9, 1.7), n=20, y=.1, am=.10)
W.mesh([(NLX+1.2*math.cos(t), 3.35, NLZ+1.1*math.sin(t)) for t in np.arange(18)*2*math.pi/18]+[(NLX, 3.45, NLZ)], [(i, (i+1) % 18, 18) for i in range(18)], '#ff9a54', 'glow', bake=False, flip_to=(0,1,0)); W.mark('mieng', NLX, 3.8, NLZ); W.mark('mieng2', NLX-3.1, 1.75, NLZ+1.4)
for x, z, a, h, sd in ((-5.6,-10.5,2.4,3.2,21), (-8.2,-14,3.2,4.4,22), (7.4,-11.5,2.6,3.5,24), (5.9,-16.5,3.0,4.0,25), (-2.6,-19,3.4,4.3,26)):      # đỉnh đá nhọn nhô khỏi băng
    khoi(x, z, [(a, -.3), (a*.74, h*.26), (a*.50, h*.55), (a*.27, h*.82), (a*.07, h)], NUI(sd, h*1.35), n=13, y=0, am=.20, f=1.0, sd=sd)
V_ = []; n = 9      # lưỡi băng hà chảy từ núi xuống vịnh
for i in range(15):
    t = i/14; cx, cz = -4.9+1.5*t+.5*math.sin(t*4), -11.5+5.2*t; w = 1.0+.5*t; yy = 2.0*(1-t)**1.4+.25
    for k in range(n): u = k/(n-1)*2-1; V_.append((cx+w*u, yy+.20*(1-u*u)+.05*math.sin(k*2.6+i*.8)-.30*abs(u)**3, cz+.55*(1-u*u)*t))
W.mesh(V_, [(i*n+k, i*n+k+1, (i+1)*n+k+1, (i+1)*n+k) for i in range(14) for k in range(n-1)], lambda P, nn: mix(mix('#5cacec', '#d8f0ff', ss(nn[:,1]+nz3(P,1.5)*.3, .4, 1.0)), '#8c94b8', ss(np.sin(P[:,0]*7+P[:,2]*.8+nz3(P,.8)*2), .72, .98)*.5), 'stone', flip_to=(0,1,0), smooth_=True)
def song(x0, x1, z, h=.09, w=.34, ph=0):      # sống tuyết gió thổi: một bên thoải, một bên dốc
    xs = np.arange(x0, x1+.01, .42); V_ = []
    for i, x in enumerate(xs): zz = z+.14*math.sin(x*1.1+ph)+.05*math.sin(x*2.9+ph); k = math.sin(math.pi*i/(len(xs)-1))**.6; g = G(W.x0+x, zz); V_ += [(x, g-.01, zz-w), (x+.05, g+h*k, zz), (x, g-.01, zz+w*.45)]
    W.mesh(V_, [(3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j) for i in range(len(xs)-1) for j in range(2)], lambda P, nn: mix('#9cc0ee', '#ffffff', ss(nn[:,1]+nn[:,2]*.2, .55, 1.0)), 'stone', flip_to=(0,1,0), smooth_=True, bake=False)
for x0, x1, z, h in ((-5.2,-2.2,-1.75,.10), (3.1,5.4,-1.55,.12), (-1.6,.8,1.45,.07), (2.2,4.6,1.5,.08), (-5.4,-3.0,1.3,.07), (-4.8,-1.5,-7.4,.2), (.2,4.4,-7.3,.2), (3.4,6.4,-8.6,.24), (5.3,7.2,-3.4,.16), (5.4,7.4,-5.2,.2), (-7.2,-5.1,-3.2,.16), (-7.4,-5.2,-5.2,.2)): song(x0, x1, z, h, .30+h, x0)
L = {}      # khe nứt nhiều cạnh trên mặt băng
def dinh(i, j):
    if (i,j) not in L: L[i,j] = (-6.6+1.15*i+(.57 if j % 2 else 0)+r.uniform(-.18,.18), 1.9-.66*j+(.14 if (i+j) % 2 else -.14)+r.uniform(-.08,.08))
    return L[i,j]
def nut(a, b, w=.022):
    (x0,z0), (x1,z1) = a, b; d = math.hypot(x1-x0, z1-z0); ux, uz = -(z1-z0)/d*w, (x1-x0)/d*w; m = ((x0+x1)/2+ux*1.5, (z0+z1)/2+uz*1.5); P_ = [a, m, b]; V_ = [(x+s*ux*k, G(W.x0+x, z)+.012, z+s*uz*k) for (x, z), k in zip(P_, (1.2,.8,1.2)) for s in (1,-1)]; W.mesh(V_, [(0,2,3,1), (2,4,5,3)], '#58a8ec', 'stone', bake=False, flip_to=(0,1,0))
for j in range(7):
    for i in range(12):
        nut(dinh(i,j), dinh(i+1,j)); 
        if (i+j) % 2 and j < 6: nut(dinh(i,j), dinh(i,j+1))
for x, z, a, h in ((-6.3,-1.6,.7,.28), (6.2,-1.7,.8,.3), (-5.9,-7.2,1.2,.5), (6.6,-7.0,1.3,.5), (-3.0,1.75,.5,.12), (5.2,1.7,.55,.13)): khoi(x, z, tron(a, h), TU, n=16, am=.08, sq=.62)
# ═════ c · biển: lá Charnia ở chỗ sâu, thềm cát nông ở x + 8,5
W.zone('c'); W.sea(-6.2, 60, sand=('#d8c4c8', '#f0e0d4', '#b4a0c0'))
def gon(x0, x1, z, amp=.10, h=.035, w=.17, ph=0, c=('#a890bc', '#f2e0dc')):      # gợn cát
    xs = np.arange(x0, x1+.01, .45); V_ = []
    for i, x in enumerate(xs): zz = z+amp*math.sin(x*1.3+ph)+.05*math.sin(x*3.1+ph*2); k = math.sin(math.pi*i/(len(xs)-1))**.5; g = G(W.x0+x, zz); V_ += [(x, g-.006, zz-w*.6), (x, g+h*k+.004, zz), (x, g-.006, zz+w*1.15)]
    W.mesh(V_, [(3*i+j, 3*i+3+j, 3*i+4+j, 3*i+1+j) for i in range(len(xs)-1) for j in range(2)], lambda P, n: mix(c[0], c[1], ss(n[:,1]*1.5+n[:,2]*.6, 1.0, 1.9)), 'stone', flip_to=(0,1,0), smooth_=True, bake=False)
for k, z in enumerate((-1.3,-1.95,-2.7,-3.5,-4.5,1.4)):
    for x0 in np.arange(-5.5, 16, 5.0): x = x0+r.uniform(-.5,.5)+(k % 2)*2.2; gon(x, x+r.uniform(2.8,4.2), z, ph=x0+k, w=.16+.03*k, c=('#a890bc', '#f2e0dc') if x < 4.5 else ('#dcae94', '#fff4d8'))
MC = [('#8c4a88', '#e48ca8', '#ffe0d0'), ('#5a5cb0', '#a49ce4', '#f0e4ff'), ('#a8586c', '#f2a888', '#fff0c8')]
def charnia(x, z, h, mau=0, ng=0, sd=1, N_=10, chan=False):      # lá Charnia đứng yên ở lớp sau: cuống, hai hàng nếp phồng so le
    y = G(W.x0+x, z); a = math.radians(ng); c0, c1, c2 = MC[mau]; L = [cap((x, y-.05, z), (x+.18*h*math.sin(a), y+.18*h, z), .035*h, .026*h), ell((x, y, z), .10*h, .05*h, .10*h)]; ax = lambda t: (x+math.sin(a)*(.18+.82*t)*h+.05*h*math.sin(t*2.4), y+(.16+.84*t)*h*math.cos(a*.6), z)
    for i in range(N_):
        for s in (-1, 1): t = (i+(.5 if s > 0 else 0))/N_; w = .25*h*math.sin(math.pi*min(1, t*.86+.15))**.75+.015*h; p = ax(t); q = (p[0]+s*w*.86, p[1]+w*.62, p[2]+.03*h); L.append(cap(p, q, .050*h*(1-.45*t), .030*h*(1-.4*t)))
    W.add(L, lambda P, n: mix(mix(c0, c1, ss(np.abs(P[:,0]-W.x0*0-x-math.sin(a)*(P[:,1]-y))/(.26*h)+n[:,1]*.3+nz3(P,4)*.2, .05, .8)), c2, ss(n[:,1]*.6+n[:,2]*.4, .55, 1.0)*.8), 'stone', res=.30, smooth_=50)
    if chan: W.block(x, z, .3)
for x, z, h, m, ng, sd in ((3.1,-4.2,3.1,0,-6,1), (4.35,-5.2,3.6,1,5,2), (1.6,-5.6,3.3,2,4,3), (-.9,-6.4,3.0,1,-5,4), (-3.4,-4.6,3.0,0,7,5), (-4.6,-3.4,2.3,2,-6,6), (-3.9,-7.8,3.2,1,5,7), (.4,-8.6,3.5,0,-4,8), (3.0,-9.2,3.8,1,6,9), (-2.6,-9.0,3.4,2,-5,10), (5.6,-8.4,3.3,0,5,11)): charnia(x, z, h, m, ng, sd, 10 if z > -6 else 7)
for x, z in ((3.1,-4.2), (-3.4,-4.6), (-4.6,-3.4)): W.block(x, z, .4)
W.mark('charnia', 2.2, 1.7, -2.6)
TIM = lambda sd: lambda P, n: mix(mix('#6c68ac', '#b8a0d0', ss(n[:,1]+nz3(P,1.4,sd)*.5, -.6, .6)), '#f2dce4', ss(n[:,1]+nz3(P,3,sd)*.2, .5, 1.0)*.85)
CAT = lambda sd: lambda P, n: mix(mix('#c48c90', '#f0c4a0', ss(n[:,1]+nz3(P,1.4,sd)*.5, -.6, .5)), '#fff2d4', ss(n[:,1]+nz3(P,3,sd)*.2, .4, .95))
for x, z, a, h in ((-5.6,-2.2,.8,.5), (-2.0,-3.6,.5,.26), (4.9,-2.9,.55,.32), (-6.0,-7.6,2.0,1.3), (2.3,-7.0,1.1,.5), (-3.8,-7.6,1.3,.7)): khoi(x, z, tron(a, h), TIM(int(x) % 7), n=16, am=.12, chan=.9 if z > -5 else 0)
# thềm cát nông: bậc thấp phủ thảm vi khuẩn nhăn như da voi
for x, z, a, b, c in ((6.9,-3.3,1.5,.8,0), (10.6,-3.5,1.7,.8,1), (9.0,-5.2,2.3,1.0,0), (12.8,-5.0,1.9,.9,1), (5.9,-5.8,1.5,.8,1), (13.2,-2.7,1.0,.6,0)):
    y = max(G(W.x0+x, z-b*.5), G(W.x0+x, z))-.05; n, m = 26, 5; V_ = []
    for s, dy in ((1.06,-.25), (1,.06), (.93,.12), (.6,.14), (.3,.15)):
        for t in np.arange(n)*2*math.pi/n: k = 1+.10*math.sin(3*t+x)+.06*math.sin(5*t+z); V_.append((x+a*k*s*math.cos(t), y+dy, z+b*k*s*math.sin(t)))
    V_.append((x, y+.155, z)); W.mesh(V_, [(j*n+i, (j+1)*n+i, (j+1)*n+(i+1) % n, j*n+(i+1) % n) for j in range(m-1) for i in range(n)]+[(len(V_)-1, (m-1)*n+(i+1) % n, (m-1)*n+i) for i in range(n)], lambda P, nn, c=c: mix(mix(('#c88c8c','#c89a7c')[c], ('#eec0a0','#f4d4a0')[c], ss(nn[:,1]+nz3(P,2)*.3, .1, .9)), '#fff0cc', ss(-np.abs(nz3(P*np.array([1,1,1.6]), 3.2, 4)), -.10, -.01)*.7), 'stone', smooth_=True)
def coc(x, z, k, n, sd, y=None, ng=0, s0=.16):      # ống vỏ cứng như cốc chồng cốc
    y = G(W.x0+x, z)-.04 if y is None else y; q = np.random.default_rng(sd); L = []; p = np.array([x, y, z], float); d = np.array([math.sin(math.radians(ng)), 1, q.uniform(-.1,.15)])
    for i in range(n): a = s0*k*(.72+.28*(i/n)); h = .20*k; e = p+d*h; L += [cyl(tuple(p), tuple(e), a*.66, a, n=12), ell(tuple(e), a*1.02, a*.16, a*1.02)]; p = p+d*h*.74; d = d+np.array([q.uniform(-.08,.08), 0, q.uniform(-.05,.05)])
    W.add(L, lambda P, nn: mix(mix('#c87c6c', '#f8d0a0', ss(nn[:,1]*.5+nn[:,2]*.4+nz3(P,3)*.3, -.5, .6)), '#fffaea', ss(nn[:,1], .5, .95)), 'stone', res=.4, smooth_=50); return tuple(p)
for i, (x, z, k, n, ng) in enumerate(((5.6,-4.1,1.6,7,-6), (6.2,-4.4,1.9,9,5), (6.85,-4.2,1.5,6,10), (13.0,-4.2,1.9,9,-8), (12.3,-4.5,1.6,7,4), (13.7,-4.0,1.5,6,9), (9.3,-7.2,2.1,9,-5), (10.2,-7.4,1.8,8,7), (5.0,-7.2,2.0,8,6), (14.2,-7.0,2.1,9,-4))): coc(x, z, k, n, i+3, ng=ng)
for x, z in ((6.2,-4.3), (13.0,-4.2)): W.block(x, z, .9, .5)
for x, z, a, h in ((15.4,-3.0,1.1,.8), (4.6,-1.5,.34,.2), (12.2,-1.5,.3,.18), (16.2,-6.5,2.0,1.6), (7.9,-9.5,2.2,1.4), (12.0,-9.8,2.3,1.6)): khoi(x, z, tron(a, h), CAT(int(x) % 7), n=16, am=.12, chan=.9 if z > -4 else 0)
for i in range(40): x = -5.4+19.5*((i*.618) % 1); z = -1.3-1.4*((i*.755) % 1) if i % 3 else r.uniform(1.15, 1.75); s = r.uniform(.05,.11); khoi(x, z, [(s, -.02), (s*.95, s*.35), (s*.5, s*.6)], (TIM if x < 4.5 else CAT)(i % 7), n=7, am=.1)
for x, z, a, h in ((-8,-22,5,3.4), (1,-25,6,4.4), (9,-23,5,3.2), (17,-26,7,4.6), (25,-22,5,3.6), (-15,-27,7,4.8)): khoi(x, z, [(a, -1), (a*.9, h*.4), (a*.66, h*.78), (a*.3, h)], lambda P, n: mix('#5c94c4', '#9cc8e0', ss(n[:,1]+nz3(P,.5)*.4, -.4, .8)), n=14, y=0, am=.14, f=.6, prof_='glow', bake=False)
xs, zs = np.arange(-7.5, 44, 1.2), np.r_[np.arange(-4.5, -20, -1.0), np.arange(-20, -56, -3.0)]; nx = len(xs)      # trần nước lung linh
W.mesh([(float(x), 5.5+.10*math.sin(x*1.1+z*.6)+.08*math.sin(z*1.7-x*.5), float(z)) for z in zs for x in xs], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(len(zs)-1) for i in range(nx-1)], lambda P, n: mix(mix('#7cd0ec', '#b0ecf4', ss(nz3(P*np.array([1,1,.6]), .35), -.4, .4)), '#ffffff', ss(-np.abs(nz3(P*np.array([1,1,.7]), .75, 4)), -.16, -.02)*.9), 'glow', flip_to=(0,-1,0), bake=False, smooth_=True)
W.zone('all', 0); W.mountains('alps', amp=.55); W.finish(bake='nobake' not in sys.argv)
