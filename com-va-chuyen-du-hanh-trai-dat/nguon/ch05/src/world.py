# Chương 5 · Cơn mưa dài và đại dương đầu tiên.  a: đồng đá xám lam nứt vỡ, hơi nước (x -12) · b: sườn đá bậc thang, máng nước, lòng chảo (x 0) · c: mỏm muối trắng nhìn ra biển (x 12)
# Không cỏ, không cây, không rêu, không con vật nào.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
import dat as D
A, B_, C = -12, 0, 12
def dam(c, k=1.24): L = (c@np.array([.299,.587,.114]))[:,None]; return np.clip(L+(c-L)*k, 0, 1)      # tăng độ tươi cả khu cho khỏi bạc
class The(World):
    def _keep(self, ob, prof, tex, bake=True, zone=None):
        ca = ob.data.color_attributes.active_color
        if ca is not None and prof not in ('glow', 'terrain'): q = np.zeros(len(ca.data)*4); ca.data.foreach_get('color_srgb', q); q = q.reshape(-1,4); q[:,:3] = dam(q[:,:3]); ca.data.foreach_set('color_srgb', q.ravel())
        return super()._keep(ob, prof, tex, bake, zone)
    def _terrain(self):      # tô lại mặt đất theo từng khu: đá xám lam · đá ướt · muối trắng, đáy biển
        super()._terrain(); P = K(V(self.terr)); x, y, z = P.T; Q = P*np.array([1,0,1]); a = nz3(Q, .22, 5); b = nz3(Q, .7, 9); e = nz3(Q, 1.6, 3)
        c = mix('#8fb3d0', '#b4d0e2', ss(a+.3*b, -.35, .45)); c = mix(c, '#739cc4', ss(-a+.2*e, .2, .75)*.75); c = mix(c, '#ecd3bc', ss(b-.3*a, .18, .6)*.75)
        c = mix(c, '#8ab4d4', ss(-z, 14, 32)*.6)
        k = ss(x+.8*b, 6.2, 9.2)*ss(z+.5*b, -3.6, -2.4); c = mix(c, mix(mix('#cfe5f3', '#f6f1ea', ss(b, -.4, .4)), '#fbd8c8', ss(a+.5*e, .08, .5)*.85), k*.95); c = mix(c, '#a6cbe2', k*ss(e, .2, .55)*.75)
        m = ss(-y, .12, .5)*(z < -1.5)*(x > 5); c = mix(c, mix('#b4daec', mix('#f2dcc0', '#9fd0e2', ss(a+.4*b, -.3, .5)), ss(-y, .6, 1.7)), m)
        self._col(self.terr, dam(c))
W = The('/home/user/book/ch05', zones=dict(a=A, b=B_, c=C), theme='desert', seed=57, path=None, ground=D.dat, theme_over=dict(density=0.0, flowers={}, hill=.7, ground=['#8fb3d0', '#b4d0e2', '#739cc4'], far=['#8fb0c6', '#b6cddb'], leaf=['#6c8aa8', '#90aac0', '#b4c8d6', '#dce6ea'], grass=['#bccdd6', '#9db4c6', '#839fb8', '#6c8aa8'], mount=['#8fb0d0', '#b4cce0', '#e4eef4'], edge='#c8d4da', beach=0, waterCol=['#5cb8e0', '#8ed6f0', '#3e9cd2', '#f2fcff']))
import kho; kho.mo(W, 1.0)
r = np.random.default_rng(57)
def da_(c0='#4f7cab', c1='#8fb4d2', c2='#e2edf0', am='#efcfb4'): return lambda P, n: mix(mix(mix(c0, c1, ss(n[:,1]+nz3(P, 2.6)*.5, -.7, .6)), am, ss(nz3(P, 1.7, 4), .08, .5)*.62), c2, ss(n[:,1]+nz3(P, 2.2)*.3, .5, 1.1)*.8)
DA = da_(); DM = da_('#84add2', '#d2e4f0', '#ffffff', '#fbd8cc')      # DM: đá phủ muối trắng
def lop(c0, c1, c2, f=7.0, am='#f0cdae'): return lambda P, n: mix(mix(mix(c0, c1, ss(np.sin(P[:,1]*f+nz3(P, 1.3)*1.6)+n[:,1]*.5, -.7, .9)), am, ss(np.sin(P[:,1]*f*.62+1.3+nz3(P, .9, 5)*1.8), .55, .95)*.72), c2, ss(n[:,1]+nz3(P, 1.6)*.2, .55, 1.0)*.85)
LOP = lop('#527fae', '#98bcd6', '#e4eef0'); LAM = lop('#4774a6', '#82abce', '#d6e6ee', 5.0); LM = lop('#9cc2e0', '#eef6fb', '#ffffff', 8.0, '#fbd0c4')
def khoi(x, z, s=.5, c=None, y=None, tris=300, chan=True, k=2):      # tảng đá vuông tròn cạnh, chồng lệch
    y = W.h(W.x0+x, z) if y is None else y; q = [box((0,s*.36,0), s*r.uniform(.75,.95), s*.42, s*r.uniform(.6,.75), s*.2, (r.uniform(-7,7), r.uniform(0,90), r.uniform(-8,8)))]
    for i in range(k-1): a = r.uniform(0, 6.28); q.append(box((math.cos(a)*s*.75, s*.18, math.sin(a)*s*.5), s*r.uniform(.3,.45), s*r.uniform(.22,.34), s*r.uniform(.3,.42), s*.13, (r.uniform(-12,12), r.uniform(0,90), r.uniform(-12,12))))
    W.clay([(q, c or DA)], (x, y, z), voxel=max(.03, s*.08), tris=tris)
    if s > .34 and chan: W.block(x, z, s*.95)
def goi(x, z, s=1.0, n=5, y=None, c=None, tris=620):      # đá gối tròn xếp chồng (đá chảy nguội trong nước, trong mưa)
    y = W.h(W.x0+x, z) if y is None else y; q = []
    for i in range(n): a = i*2.4+r.uniform(-.3,.3); d = s*.52*math.sqrt(i); q.append(ell((d*math.cos(a), s*(.30+.34*max(0, 1.5-i*.5)*(i < 3)), d*math.sin(a)*.7), s*r.uniform(.42,.58), s*r.uniform(.30,.40), s*r.uniform(.38,.5), (0, r.uniform(0,90), r.uniform(-8,8))))
    W.clay([(q, c or DA)], (x, y, z), voxel=s*.075, tris=tris); W.block(x, z, s*.98)
def manh(x, z, w, d, day=.16, ng=(0,0), yaw=0, y=0, c=None, n=7):      # mảng vỏ đá vỡ, nghiêng như tảng băng
    R = [(w*(1+r.uniform(-.16,.12))*math.cos(2*math.pi*i/n+r.uniform(-.16,.16)), d*(1+r.uniform(-.16,.12))*math.sin(2*math.pi*i/n+r.uniform(-.16,.16))) for i in range(n)]
    V_ = [(px*.93, day, pz*.93) for px, pz in R]+[(px, day*.72, pz) for px, pz in R]+[(px*.97, -.10, pz*.97) for px, pz in R]; a, b, g = math.radians(ng[0]), math.radians(ng[1]), math.radians(yaw)
    def q(p):
        X, Y, Z = p; Y, Z = Y*math.cos(a)-Z*math.sin(a), Y*math.sin(a)+Z*math.cos(a); X, Y = X*math.cos(b)-Y*math.sin(b), X*math.sin(b)+Y*math.cos(b); X, Z = X*math.cos(g)+Z*math.sin(g), -X*math.sin(g)+Z*math.cos(g); return (x+X, y+Y, z+Z)
    F_ = [tuple(range(n))]+[(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(2) for i in range(n)]; V2 = [q(p) for p in V_]
    ob = W.mesh(V2, F_, c or (lambda P, nn: mix(mix('#5a88b4', '#9fc2da', ss(nn[:,1]+nz3(P, 2.2)*.35, -.4, .8)), '#f2dcc8', ss(nz3(P, 1.4)+nn[:,1]*.4, .45, .9)*.8)), 'stone'); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
def nut(pts, w=.05, y=.018, c=('#ff8a3c', '#ffd070')):      # vết nứt cam còn sót lại
    V_, F_ = [], []
    for i, (x, z) in enumerate(pts):
        x0, z0 = pts[max(0,i-1)]; x1, z1 = pts[min(len(pts)-1,i+1)]; dx, dz = x1-x0, z1-z0; L = math.hypot(dx, dz) or 1; q = w*(.3 if i in (0, len(pts)-1) else 1)*r.uniform(.7,1.3); V_ += [(x-dz/L*q, y, z+dx/L*q), (x+dz/L*q, y, z-dx/L*q)]
        if i: b = 2*(i-1); F_.append((b, b+1, b+3, b+2))
    W.mesh(V_, F_, lambda P, n: mix(c[0], c[1], ss(nz3(P, 4), -.3, .5)), 'glow', bake=False, flip_to=(0,1,0))
def ngoan(x0, z0, x1, z1, n=6, amp=.2): return [(x0+(x1-x0)*t+r.uniform(-amp,amp)*(0<i<n), z0+(z1-z0)*t+r.uniform(-amp,amp)*(0<i<n)) for i, t in enumerate(np.linspace(0,1,n+1))]
def vach(x, z, w=2.0, h=2.6, d=1.2, n=4, c=None, seed=1, tris=900, y=None, vx=.10):      # vách đá nhiều lớp, lớp thò lớp thụt
    q = np.random.default_rng(seed); y = W.h(W.x0+x, z)-.1 if y is None else y; L = []
    for i in range(n): k = 1-.55*(i/n)**1.5; hh = h/n; L.append(box((q.uniform(-.14,.14)*w, hh*(i+.5), q.uniform(-.1,.1)*d), w*k*q.uniform(.86,1.05), hh*.60, d*k*q.uniform(.88,1.05), min(hh*.42, .34), (0, q.uniform(-7,7), q.uniform(-2.5,2.5))))
    W.clay([(L, c or LOP)], (x, y, z), voxel=vx, tris=tris); W.block(x, z, w*1.0, d*1.0)
def cotxa(x, z, s=1.0, n=8):      # cột hơi trắng đứng xa
    y0 = W.h(W.x0+x, z); L = [ell((.014*i*i*s+.12*math.sin(i*1.9)*s, y0+(.25+.52*i)*s, .05*math.cos(i*2.3)*s), (.36+.11*i)*s, (.44+.06*i)*s, (.34+.09*i)*s) for i in range(n)]+[ell((.014*i*i*s+(-1)**i*(.26+.10*i)*s, y0+(.45+.52*i)*s, .12*s), (.22+.085*i)*s, (.24+.065*i)*s, (.22+.08*i)*s) for i in range(1,n)]
    W.clay([(L, lambda P, n_: mix('#c4dcf2', '#ffffff', ss(n_[:,1]*.7-n_[:,0]*.3+n_[:,2]*.4, -.8, .5)))], (x, 0, z), voxel=.12*s, tris=900, clay_amp=0)
def mienghoi(x, z, s=1.0):      # miệng khe phun hơi: gờ đá tròn viền khoáng kem, lòng còn cam
    q = [ell((math.cos(a)*.40*s, .06*s, math.sin(a)*.26*s), .17*s*k, .13*s*k, .14*s*k) for a, k in zip(np.arange(9)*.7, (1,1.2,.9,1.1,1.25,.95,1.15,1,1.1))]
    W.clay([(q, lambda P, n: mix(mix('#6d8cab', '#b4c6d0', ss(n[:,1]+nz3(P,5)*.3, -.5, .7)), '#fbeed8', ss(n[:,1]+nz3(P,4)*.3, .5, .95)*.9))], (x, 0, z), voxel=.032*s, tris=620)
    W.mesh([(x+.33*s*math.cos(a), .035, z+.20*s*math.sin(a)) for a in np.arange(14)*2*math.pi/14]+[(x, .03, z)], [(i, (i+1) % 14, 14) for i in range(14)], lambda P, n: mix('#ff9a48', '#ffdf8c', ss(nz3(P, 7), -.3, .4)), 'glow', bake=False, flip_to=(0,1,0)); W.block(x, z, .5*s)
def ria(x0, x1, z, h, seed, c=('#7fa8d2', '#a6c6e2', '#dcebf6'), dx=1.5):      # dãy núi xa nhiều nếp, hai đầu hạ dần
    xs = np.arange(x0, x1+.1, dx); V_, F_ = [], []; K_ = [(-5,3.2), (.02,2.6), (.34,1.5), (.68,.6), (1,-.4)]; m = len(K_)
    for i, x in enumerate(xs):
        k = float(D.ss(x, x0, x0+14)*(1-D.ss(x, x1-16, x1))); H = h*(.40+.42*abs(math.sin(x*.10+seed))**1.2+.22*abs(math.sin(x*.27+2*seed))+.12*noise2(x,0,.45,seed))*k-.6
        for q, zz in K_: V_.append((x-W.x0+.55*noise2(x,q*7,.8,seed+2)*(q > 0), -5 if q < 0 else H*q, z+zz+1.3*noise2(x,q*5,.35,seed+4)*(0 < q < 1)))
        if i: b = m*(i-1); F_ += [(b+j_, b+m+j_, b+m+j_+1, b+j_+1) for j_ in range(m-1)]
    W.mesh(V_, F_, lambda P, n: mix(mix(c[0], c[1], ss(P[:,1]+2*n[:,0], 0, h*.55)), c[2], ss(P[:,1]+nz3(P,.3)*1.6, h*.45, h*.85)), 'distant', flip_to=(0,0,1), bake=False, zone='all')
# ═════ a · đồng đá xám nứt vỡ
W.zone('a')
VH = [(-3.65,-2.50), (-2.05,-3.35), (-.50,-2.65)]
for i, (x, z) in enumerate(VH): mienghoi(x, z, [1.0,1.12,1.0][i]); W.mark(f'khe{i+1}', x, .12, z)
for x, z, w, d, t, ng, yw in ((-4.9,-2.0,.95,.6,.20,(7,-5),20), (-2.65,-2.05,.62,.34,.13,(3,4),-15), (-.95,-2.0,.55,.34,.12,(-3,-3),30), (-3.0,-5.2,1.1,.6,.2,(8,5),10), (-.7,-5.0,1.05,.6,.2,(8,-6),-12), (1.5,-4.4,1.05,.7,.20,(8,6),24), (-5.2,-4.4,1.15,.8,.24,(8,-10),0), (5.7,-2.5,.9,.55,.18,(6,5),-20), (4.1,-4.5,1.2,.7,.24,(11,-6),14), (-6.5,-2.7,.8,.6,.2,(5,8),0), (6.5,-3.3,1.0,.7,.22,(8,-8),12), (1.1,-3.1,.5,.34,.12,(4,2),40)): manh(x, z, w, d, t, ng, yw)
for x, z, w, d, ng, yw, y in ((-4.6,-5.8,1.0,.5,(38,8),12,.15), (5.6,-5.4,1.1,.5,(36,12),20,.15), (-6.6,-5.2,1.0,.5,(34,-12),-15,.15)): manh(x, z, w, d, .22, ng, yw, y)      # mảng dựng đứng
nut(ngoan(-6.1,-1.3,-4.2,-1.55), 0.128); nut(ngoan(-4.2,-1.55,-3.6,-2.1,4,.1), 0.09); nut(ngoan(-3.9,-1.15,-2.1,-1.45,6,.12), 0.105); nut(ngoan(-5.4,-6.6,-2.0,-6.9,8,.25), 0.195); nut(ngoan(-.9,-7.2,2.0,-7.6,8,.25), 0.195); nut(ngoan(-3.9,-4.1,-4.7,-5.0,5,.12), 0.12); nut(ngoan(.5,-3.6,2.2,-4.9,6,.15), 0.135); nut(ngoan(-3.0,-2.75,-2.3,-3.2,4,.08), 0.09); nut(ngoan(-1.35,-3.25,-.6,-2.75,4,.08), 0.09); nut(ngoan(.3,-2.6,1.4,-2.35,4,.1), 0.075); nut(ngoan(3.6,-.95,6.0,-1.3), 0.128); nut(ngoan(-2.6,1.25,-.4,1.5,5,.12), 0.053); nut(ngoan(1.6,1.3,3.4,1.55,5,.12), 0.053); nut(ngoan(-1.9,-3.9,-1.6,-5.2,5,.12), 0.09); nut(ngoan(2.7,-3.9,3.2,-5.4,5,.12), 0.075)
goi(-6.5,-3.9,.9,6); goi(6.3,-4.4,.95,6); goi(-4.9,-3.1,.38,4,tris=340); goi(3.0,-6.2,.7,5); goi(5.5,-1.45,.36,4,tris=300)
vach(-8.0,-8.2,2.2,3.7,1.3,5,seed=3); vach(-3.9,-10.8,1.7,1.5,1.0,3,LAM,5); vach(4.4,-9.8,1.9,3.5,1.2,5,seed=8); vach(1.2,-12.5,1.4,1.5,1.0,3,LAM,11); vach(8.6,-7.4,1.7,2.7,1.2,4,LAM,9)
cotxa(-5.2,-16,1.0); cotxa(.9,-19,1.25); cotxa(7.2,-17,.95)
for x, z, s in ((-5.7,-1.3,.26), (4.6,-1.0,.2), (-2.3,-1.55,.14), (-.9,-1.5,.11), (6.6,-1.9,.42), (.6,-1.75,.13)): khoi(x, z, s, tris=170)
# ═════ b · sườn bậc thang, máng nước, lòng chảo
W.zone('b')
xs = np.arange(-9.3, 7.3, .165); zs = np.r_[np.arange(-3.75, -9.9, -.115), np.arange(-9.9, -13.2, -.5)]; XX, ZZ = np.meshgrid(xs, zs); YY = D.suon(XX, ZZ); nx = len(xs)
keep_ = lambda j, i: max(YY[j,i], YY[j,i+1], YY[j+1,i], YY[j+1,i+1]) > -.055
def mausuon(P, n):
    b = nz3(P, .9, 4); c = mix(mix('#4f7eae', '#8ab2d0', ss(np.sin(P[:,1]*19+nz3(P*np.array([1,.3,1]), 1.2)*1.5), -.8, .8)), '#c4d3da', ss(n[:,1]+.25*b, .45, .95)); c = mix(c, '#e6ebe8', ss(n[:,1]+.2*nz3(P, 2.2, 7), .86, 1.1)*.7); c = mix(c, '#f2d0b2', ss(b, .15, .55)*.65); c = mix(c, '#74c6e8', ss(n[:,1], .93, .99)*ss(nz3(P*np.array([1,0,1]), .75, 12), -.05, .3)*.85*ss(P[:,1], .3, .5)); return mix(c, '#5f9fc8', (1-ss(D.gan(P[:,0], P[:,2]), .28, .75))*.75)
W.mesh([(float(XX[j,i]), float(YY[j,i]), float(ZZ[j,i])) for j in range(len(zs)) for i in range(nx)], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(len(zs)-1) for i in range(nx-1) if keep_(j, i)], mausuon, 'stone', smooth_=True, flip_to=(0,1,0), bake=False)
W.block(-1.0, -7.4, 7.6, 3.1)
x0, z0, a0, b0 = D.CHAO; n = 48; V_ = [(x0+q*a0*(1+.05*math.sin(3*t+1)+.03*math.sin(5*t))*math.cos(t), y*(1+.0*t), z0+q*b0*(1+.05*math.sin(3*t+1)+.03*math.sin(5*t))*math.sin(t)) for q, y in D.PC[:0:-1] for t in np.arange(n)*2*math.pi/n]+[(x0, D.PC[0][1], z0)]; m = len(D.PC)-1
W.mesh(V_, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(m-1) for i in range(n)]+[((m-1)*n+i, (m-1)*n+(i+1) % n, len(V_)-1) for i in range(n)], lambda P, nn: mix(mix(mix('#7ba6c8', '#c6dcea', ss(nn[:,1]+nz3(P, 2)*.3, .5, 1.05)), '#f2d4ba', ss(nz3(P, 1.1, 6), .2, .55)*.6), '#5f95bc', ss(-P[:,1]+.05*nz3(P, 3), .05, .5)), 'stone', smooth_=True, flip_to=(0,1,0), bake=False)
W.water(x0-.95, x0+.95, z0-.28, z0+.28, y=-.62, shore=.75); W.block(x0, z0, a0*1.05, b0*1.02)
for t in np.arange(.2, 6.3, .52):      # đá kè quanh lòng chảo, chừa chỗ máng nước và phía trước
    px, pz = x0+math.cos(t)*a0*1.17, z0+math.sin(t)*b0*1.2
    if not (abs(px+1.9) < .75 and pz < z0) : khoi(px, pz, r.uniform(.15,.34) if pz < z0+.5 else r.uniform(.10,.16), tris=190, chan=False, y=-.02)
vach(-7.6,-3.4,1.1,2.5,.9,4,LAM,21); vach(6.7,-4.3,1.2,2.9,1.0,5,seed=22); vach(-3.8,-12.6,2.7,6.2,1.4,6,seed=24,y=0,tris=1000,vx=.13); vach(4.3,-12.9,2.2,5.2,1.3,5,LAM,25,y=0,vx=.13)
goi(4.6,-3.5,.72,5); goi(-5.6,-2.4,.5,5,tris=420); goi(3.1,-2.75,.42,4,tris=340); goi(6.0,-1.9,.42,4,tris=340)
for x, z, w, d, t, ng, yw in ((1.9,-3.3,.7,.42,.15,(5,3),10), (4.7,-2.0,.8,.45,.16,(5,-4),-20), (-6.1,-1.3,.75,.42,.15,(4,5),12), (2.6,-1.9,.5,.3,.11,(3,-3),30)): manh(x, z, w, d, t, ng, yw)
for x, z, s in ((-5.0,-1.15,.2), (3.8,-1.35,.2), (.95,-2.2,.18), (.75,-1.75,.11), (5.2,-1.1,.16)): khoi(x, z, s, tris=170)
for x, z, s in ((-5.0,-5.0,.34), (3.4,-5.2,.34), (4.6,-6.3,.4), (-4.2,-6.3,.36), (2.5,-7.3,.3), (-6.0,-7.2,.45), (3.9,-8.4,.42), (-2.9,-8.6,.34)): khoi(x, z, s, y=float(D.suon(x, z))-.03, tris=210, chan=False)
nut(ngoan(-6.6,-.7,-5.2,-.95,4,.1), .035); nut(ngoan(3.6,1.25,5.2,1.45,5,.1), .03)
# ═════ c · mỏm muối trắng, biển
W.zone('c')
W.water(-52, 60, -88, -3.4, y=2.0, shore=.1)
for x in np.arange(-6.2, 6.6, .78):      # tảng đá trắng viền mép mỏm
    if abs(x+.85) < .42: continue
    e = -float(D.mep(12+x))-.18; s = r.uniform(.20,.32)*(1.0 if abs(x) < 3.4 else 1.5); khoi(float(x), e+r.uniform(-.1,.1), s, DM, y=-.13 if abs(x) < 3.4 else -.08, tris=240, chan=False)
W.block(0, -2.5, 7.0, .42)
hx = .62; canh = set()      # gờ muối trắng kết thành ô sáu cạnh trên mặt mỏm
for i in range(-12, 13):
    for j in range(-4, 5):
        cx, cz = i*hx*1.5, j*hx*1.732+(i % 2)*hx*.866; L = [(round(cx+hx*math.cos(k*math.pi/3), 2), round(cz+hx*math.sin(k*math.pi/3), 2)) for k in range(6)]
        for k in range(6): canh.add(tuple(sorted((L[k], L[(k+1) % 6]))))
V_, F_ = [], []; jt = {}
for a, b in sorted(canh):
    P2 = [jt.setdefault(p, (p[0]+r.uniform(-.11,.11), p[1]*.92+r.uniform(-.09,.09))) for p in (a, b)]; (xa, za), (xb, zb) = P2
    if max(za, zb) > 2.3 or min(za, zb) < -float(D.mep(12+xa))+.12 or abs(xa) > 7.4 or r.random() < .07: continue
    dx, dz = xb-xa, zb-za; l = math.hypot(dx, dz); nx_, nz_ = -dz/l, dx/l; w = r.uniform(.026, .046); q = len(V_)
    for x, z in P2: V_ += [(x+nx_*w, .004, z+nz_*w), (x, .026, z), (x-nx_*w, .004, z-nz_*w)]
    F_ += [(q, q+1, q+4, q+3), (q+1, q+2, q+5, q+4)]
W.mesh(V_, F_, '#ffffff', 'stone', bake=False, smooth_=True, flip_to=(0,1,0))
def thapmuoi(x, z, h=2.0, s=.5, seed=1, y=None):      # tháp muối trắng: khối tròn xếp cao, chóp nhỏ
    q = np.random.default_rng(seed); y = W.h(W.x0+x, z)-.1 if y is None else y; L = []; yy = 0; k = s
    while yy < h: L.append(ell((q.uniform(-.12,.12)*s, yy+k*.5, q.uniform(-.1,.1)*s), k*q.uniform(.9,1.1), k*.72, k*q.uniform(.85,1.0))); yy += k*.82; k = max(.14, k*.84)
    for i in range(3): a = q.uniform(0, 6.28); L.append(ell((math.cos(a)*s*.9, s*.25, math.sin(a)*s*.7), s*.55, s*.42, s*.5))
    W.clay([(L, LM)], (x, y, z), voxel=max(.045, s*.11), tris=620); W.block(x, z, s*1.2)
thapmuoi(-4.75,-2.15,2.1,.56,1); thapmuoi(-3.85,-2.45,1.0,.34,2); thapmuoi(5.5,-1.95,1.7,.55,3); thapmuoi(6.5,-2.3,2.6,.66,4); thapmuoi(4.7,-2.35,.8,.32,5)
vach(-5.3,-4.9,1.35,4.3,1.1,6,LOP,31,y=-2.1); vach(6.3,-5.0,1.35,4.0,1.1,6,LAM,32,y=-2.1)      # hai vách có thác đổ xuống lòng biển
for x, z, w, h, sd in ((3.9,-12.5,.95,4.6,33), (7.6,-19,1.5,5.4,34), (-3.2,-17,1.0,3.9,35), (-9.5,-22,2.2,6.5,36), (14,-24,2.0,5.0,37)): vach(x, z, w, h, w*.8, 5, LOP if sd % 2 else LAM, sd, y=float(W.h(12+x, z))-.1, tris=560, vx=.12)      # đảo đá dựng giữa biển
def tinhthe(x, z, s=.3, y=0):      # chùm hạt muối vuông
    L = [box((q0*s, s*h*.5, q1*s), s*w, s*w*1.05, s*w, s*.05, (a, b, c_)) for q0, q1, h, w, a, b, c_ in ((0,0,.75,.36,8,20,6), (.52,.12,.45,.25,-12,50,10), (-.5,.10,.5,.27,14,-30,-8), (.12,.42,.32,.20,0,35,20), (-.2,-.38,.55,.26,-10,60,0))]
    W.clay([(L, lambda P, n: mix(mix('#b4d2ea', '#ffffff', ss(n[:,1]*.8+n[:,2]*.5, -.5, .6)), '#ffe3dc', ss(nz3(P, 3/s), .25, .6)*.35))], (x, y, z), voxel=s*.055, tris=420, clay_amp=0)
for x, z, s in ((-4.5,-1.15,.34), (-3.55,-1.7,.22), (4.0,-1.45,.30), (5.0,-1.05,.24), (3.4,-1.95,.18), (-5.3,-.95,.24), (-3.2,-2.0,.16), (6.0,-1.1,.36)): tinhthe(x, z, s)
for x, z, w, d, t, ng, yw in ((-3.0,-1.5,.55,.32,.10,(3,3),10), (3.0,-1.5,.55,.3,.10,(3,-3),-15), (-6.3,-1.0,.7,.4,.14,(4,5),12), (6.9,-1.0,.7,.4,.14,(4,-5),0)): manh(x, z, w, d, t, ng, yw, c=lambda P, nn: mix('#a4bfd2', '#f8f9f6', ss(nn[:,1]+nz3(P, 2)*.3, -.2, .8)))
# ═════ đoạn nối, lối đá, núi xa
W.zone('all', 0)
for x in np.arange(-24, 24.1, .62):
    z = PZ+r.uniform(-.5,.5); a, b = r.uniform(.17,.32), r.uniform(.11,.19); k = ['#b4c6d2', '#a2b8c8', '#c8d5da', '#93acc0'][int(r.integers(4))] if x < 6.5 else ['#dfe9ee', '#f6f5f0', '#d2e0e8', '#eef2f2'][int(r.integers(4))]; W.add([cyl((float(x),-.03,z), (float(x),.022,z), a, a*.92, n=7)], k, 'stone', smooth_=15)
for x, z, s in ((-6.3,-1.3,.3), (-19.0,-2.2,.5), (-20.5,-1.6,.34), (18.9,-1.6,.42), (20.4,-1.9,.6), (-22.5,-2.6,.7)): khoi(x, z, s, DM if x > 6 else DA)
vach(-20.6,-5.2,1.6,3.0,1.2,5,seed=41); vach(21.6,-4.4,1.5,2.6,1.1,4,LM,43,y=-1.2)
ria(-78, 1.5, -40, 11, 1.3); ria(-62, -4, -52, 15, 2.6, ('#a4c2e2', '#bed6ec', '#eef5fb'), 2.2)
W.zone('b'); W.mark('thacda', 0,2,-6); W.zone('c'); W.mark('thapmuoi', 6.5,1.6,-2.3); W.zone('all', 0); W.finish(bake='nobake' not in sys.argv); report()
