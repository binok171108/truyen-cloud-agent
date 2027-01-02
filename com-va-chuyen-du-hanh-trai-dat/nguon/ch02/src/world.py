# Chương 2 · Đám mây bụi khổng lồ.  Cầu kính giữa vũ trụ, KHÔNG có mặt đất.  a: bến đỗ máy, đường ray sao uốn vòng, cột tinh vân (x -12) · b: ban công tròn có vòng cung sao ôm lấy đám mây (x 0) · c: vành đá bay quanh cầu, trụ pha lê (x 12)
# Mẹo vũ trụ: mặt đất thả xuống y -60 (ground=), lối đi là W.deck y 0; phông sao là một vòm lưới màu đỉnh prof 'glow' (không ăn đèn, không ăn sương), sao là hình thoi nhỏ nhiều lớp xa gần. glow của mood < .8 thì vòm trong dần, lộ màu trời ấm phía sau.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
A, B_, C = -12, 0, 12
W = World('/home/user/book/ch02', zones=dict(a=A, b=B_, c=C), theme='desert', seed=22, path=None, ground=lambda x, z, y: -60.0, theme_over=dict(density=0.0, flowers={}, hill=.1, ground=['#6c78c0', '#7c88cc', '#5f6cb4'], far=['#6c78c0', '#7c88cc'], leaf=['#6c78c0', '#8c94d4', '#a8acdc', '#c8c8ec'], grass=['#8c94d4', '#7c88cc', '#6c78c0', '#5f6cb4'], mount=['#8c94d4', '#a8acdc', '#c8c8ec'], edge='#7c88cc', beach=0))
import kho; kho.mo(W, 1.0)
def dat_(self=W):      # mặt đất chỉ còn một tấm nhỏ dưới sâu (kit cần có Terrain_World)
    ob = self.mesh([(-20,-60,-20), (20,-60,-20), (20,-60,10), (-20,-60,10)], [(0,1,2,3)], '#6c78c0', 'terrain', flip_to=(0,1,0), bake=False, zone='all'); self.B.pop(('all','terrain','none',False)); ob.name = 'Terrain_World'; self.terr = ob
W._terrain = dat_
r = np.random.default_rng(22); rad = math.radians
def fbm(P, s, sd=0): return nz3(P, s, sd)*.6+nz3(P, s*2.1, sd+1)*.28+nz3(P, s*4.3, sd+2)*.14
def ong(pts, rr, col, prof='trim', n=6, kin=False):      # ống trơn theo đường cong, nhẹ hơn tube() của claylib nhiều lần
    Q = [np.array(p, float) for p in pts]; V_, F_ = [], []; m = len(Q); u = None
    for i, p in enumerate(Q):
        t = (Q[(i+1) % m]-Q[i-1]) if kin else Q[min(i+1, m-1)]-Q[max(i-1, 0)]; t = t/(np.linalg.norm(t)+1e-9); u = (np.array([0,1,0.]) if abs(t[1]) < .9 else np.array([0,0,1.])) if u is None else u; u = u-t*np.dot(u, t); u = u/np.linalg.norm(u); v = np.cross(t, u); V_ += [tuple(p+rr*(math.cos(2*math.pi*k/n)*u+math.sin(2*math.pi*k/n)*v)) for k in range(n)]
    F_ = [(i*n+k, i*n+(k+1) % n, ((i+1) % m)*n+(k+1) % n, ((i+1) % m)*n+k) for i in range(m if kin else m-1) for k in range(n)]
    W.mesh(V_, F_, col, prof, smooth_=True, bake=prof not in ('glow',))
def vong(c, R, rr, col, prof='trim', axis='y', m=30, n=6): ong([(c[0]+R*math.cos(a), c[1], c[2]+R*math.sin(a)) if axis == 'y' else (c[0]+R*math.cos(a), c[1]+R*math.sin(a), c[2]) for a in np.arange(m)*2*math.pi/m], rr, col, prof, n, True)
# ═════ vòm vũ trụ
W.zone('all', 0)
def vom(R=205, na=92, ne=60):
    az = np.linspace(-82, 82, na); el = np.linspace(-46, 64, ne); V_ = [(R*math.sin(rad(a))*math.cos(rad(e)), 1.7+R*math.sin(rad(e)), -R*math.cos(rad(a))*math.cos(rad(e))) for e in el for a in az]
    F_ = [(j*na+i, j*na+i+1, (j+1)*na+i+1, (j+1)*na+i) for j in range(ne-1) for i in range(na-1)]
    def col(P, n):
        D = P/R; a = np.degrees(np.arctan2(D[:,0], -D[:,2])); e = np.degrees(np.arcsin(np.clip(D[:,1]-.0083, -1, 1))); q = fbm(D, 2.2, 3); w = fbm(D, 4.5, 11); t = fbm(D, 3.0, 23)
        c = mix(mix('#4e58ac', '#3e4a9c', ss(e, 8, 34)), '#35408e', ss(e, 30, 60)); c = mix(c, '#3e4898', ss(-e, 4, 30)); c = mix(c, '#626cc4', ss(q, .0, .5)*.6)
        d = (e-(9+.22*a+7*np.sin(np.radians(a*2.1+20))+9*q))/15; k = np.exp(-d*d)*(.72+.6*w)      # dải tinh vân vắt ngang
        c = mix(c, '#8276ce', np.clip(k*1.15, 0, 1)); c = mix(c, '#cc90cc', ss(k+.35*t, .62, 1.15)*.85); c = mix(c, '#fcc8c8', ss(k+.4*w, .98, 1.4)*.85)
        u = np.exp(-(((a+34)/17)**2+((e-20)/11)**2))+.9*np.exp(-(((a-44)/15)**2+((e+3)/12)**2))+.8*np.exp(-(((a-4)/22)**2+((e+17)/9)**2)); c = mix(c, '#64a8e0', np.clip(u*(.7+.9*t), 0, 1)*.8)
        u2 = np.exp(-(((a-20)/13)**2+((e-26)/9)**2))+.9*np.exp(-(((a+52)/13)**2+((e-2)/12)**2))+.7*np.exp(-(((a+14)/14)**2+((e+9)/7)**2)); c = mix(c, '#d884bc', np.clip(u2*(.7+.9*w), 0, 1)*.75)
        return c
    W.mesh(V_, F_, col, 'glow', bake=False, smooth_=True, flip_to=None, zone='nen')
vom()
SUN, XA = np.array([8, 4, -62.]), np.array([38, 14, -112.]); BO = []
def che(x, y, z, s):      # vật có che Mặt Trời hay đám mây khi nhìn từ trên cầu không (từ b, c; từ a thì che đám mây ở xa)
    p = np.array([W.x0+x, y, z])
    for cx, T, gx, gy in ((-10.4, XA, 15, 9), (-.1, SUN, 23, 15), (.5, SUN, 23, 15), (-1.2, SUN, 21, 14), (11, SUN, 15, 14), (12.6, SUN, 15, 14), (10.2, SUN, 15, 14)):
        c = np.array([cx, 1.9, 5.0]); u, v = p-c, T-c; da = math.degrees(math.atan2(u[0], -u[2])-math.atan2(v[0], -v[2])); de = math.degrees(math.atan2(u[1], -u[2])-math.atan2(v[1], -v[2])); w = math.degrees(math.atan2(s*1.2, -u[2]))
        if (abs(da)/(gx+w))**2+(abs(de)/(gy+w*.7))**2 < 1: BO.append((W.zn, x, y, z)); return True
    return False
def sao4(V_, F_, CC, x, y, z, s, c, k=.24):      # sao bốn cánh, quay mặt về cầu
    b = len(V_); V_.append((x, y, z))
    for i in range(8): a = i*math.pi/4+math.pi/2; q = s if i % 2 == 0 else s*k; V_.append((x+q*math.cos(a)*(.72 if i % 4 == 2 else 1), y+q*math.sin(a), z))
    F_ += [(b, b+1+i, b+1+(i+1) % 8) for i in range(8)]; CC += ['#ffffff']+[c]*8
def sao1(V_, F_, CC, x, y, z, s, c): b = len(V_); V_.extend([(x-s, y, z), (x, y-s, z), (x+s, y, z), (x, y+s, z)]); F_.append((b, b+1, b+2, b+3)); CC.extend([c]*4)
MS = ['#ffffff', '#fff4d0', '#ffe6ee', '#dcf4ff', '#fffbe8', '#e8e0ff']
def rac(n, n4, R0, R1, s0, s1, emin=-40, emax=46, amax=70, zone='all'):
    V_, F_, CC = [], [], []
    for i in range(n+n4):
        a, e, R = rad(r.uniform(-amax, amax)), rad(r.uniform(emin, emax)), r.uniform(R0, R1); x, y, z = R*math.sin(a)*math.cos(e), 1.7+R*math.sin(e), -R*math.cos(a)*math.cos(e); s = s0+(s1-s0)*r.random()**2.6; c = MS[int(r.integers(6))]
        (sao1 if i < n else sao4)(V_, F_, CC, x, y, z, s if i < n else s*2.6, c)
    cc = np.array([hexrgb(c) for c in CC]); W.mesh(V_, F_, lambda P, nn: cc, 'glow', bake=False, flip_to=(0,0,1), zone=zone)
rac(820, 80, 182, 196, .36, 1.05); rac(120, 46, 70, 110, .20, .50); rac(0, 40, 24, 44, .075, .15, -30, 34)
def thienha(x, y, z, s, tilt, roll, c0, c1):      # thiên hà xoắn nhỏ ở rất xa
    V_, F_, CC = [], [], []; cr, sr, ct, st = math.cos(rad(roll)), math.sin(rad(roll)), math.cos(rad(tilt)), math.sin(rad(tilt))
    def pp(u, v, h=0): yy = v*st+h*ct; return (x+u*cr-yy*sr, y+u*sr+yy*cr, z-v*ct)
    for arm in range(2):
        b = len(V_)
        for i in range(15): t = i/14; q = s*(.12+.9*t); th = arm*math.pi+t*4.6; w = s*.17*(1-t)**.6*(.3+1.1*t)+.03*s; V_.extend([pp((q-w)*math.cos(th), (q-w)*math.sin(th)), pp((q+w)*math.cos(th), (q+w)*math.sin(th))]); CC.extend([mix(c0, c1, np.array([t]))[0]]*2)
        F_ += [(b+2*i, b+2*i+1, b+2*i+3, b+2*i+2) for i in range(14)]
    b = len(V_); V_.append(pp(0, 0)); V_ += [pp(s*.22*math.cos(i*math.pi/6), s*.22*math.sin(i*math.pi/6), s*.05) for i in range(12)]; F_ += [(b, b+1+i, b+1+(i+1) % 12) for i in range(12)]; CC += [hexrgb('#fffbe8')]+[hexrgb('#ffe8c8')]*12
    cc = np.array([np.asarray(c, float).ravel() for c in CC]); W.mesh(V_, F_, lambda P, nn: cc, 'glow', bake=False, flip_to=(0,0,1), zone='all')
thienha(-78, 46, -150, 11, 42, -24, '#fff0d8', '#a4c4f4'); thienha(-34, 20, -165, 6, 30, 18, '#ffe0e8', '#c4a4ec'); thienha(64, 54, -160, 9, 55, 30, '#fff0d8', '#f0b0dc'); thienha(96, 16, -150, 8, 35, -14, '#ffeede', '#94cdf0'); thienha(-112, 12, -140, 8, 38, 12, '#fff0d8', '#f4b8d4')
def nan_(parts, at, voxel, tris, **k): ob = sculpt('c', parts, voxel=voxel, tris_max=tris); ob.data.materials.clear(); W._place(ob, at); W._keep(ob, 'glow', None, False)      # cụm nặn tự sáng, không nướng bóng
def maybui(x, y, z, s, n=6, c=None, voxel=None, tris=420, sx=1.5):      # cụm mây bụi nặn tròn mềm, bềnh bồng giữa trời
    if che(x, y, z, s): return
    L = [ell((0,0,0), s*.62*sx*.8, s*.44, s*.5)]
    for i in range(n-1): a = r.uniform(0, 6.28); k = r.uniform(.45, 1.0); L.append(ell((math.cos(a)*s*k*sx*.8, math.sin(a)*s*.34*k+r.uniform(-.08,.08)*s, r.uniform(-.3,.35)*s), s*r.uniform(.26,.44), s*r.uniform(.22,.36), s*r.uniform(.26,.4)))
    nan_([(L, lambda P, n: mix(mix(c[0], c[1], ss(n[:,1]+n[:,2]*.3-n[:,0]*.25, -.75, .6)), c[2], ss(n[:,1]+n[:,2]*.25-n[:,0]*.2, .5, 1.1)*.8))], (x, y, z), voxel=voxel or s*.085, tris=tris, prof='glow')
M1 = ('#6c64bc', '#b08cd8', '#f0c4e4'); M2 = ('#4c74c0', '#78b0e4', '#c8ecfc'); M3 = ('#9060b0', '#dc8cc0', '#ffd4cc'); M4 = ('#5c60b8', '#8c88d8', '#d0c0f4')
def cotvan(x, y0, z, h, s, lean=0, c=M1, tris=900, seed=1):      # cột tinh vân cao, đầu cuộn tròn
    q = np.random.default_rng(seed); L = []; n = 9
    for i in range(n):
        t = i/(n-1); px = lean*t*t+math.sin(t*5+seed)*s*.35; R = s*(1.15-.55*t+.12*math.sin(t*9+seed)); L.append(ell((px, h*t, 0), R, h/n*1.05, R*.8))
        if i % 2: L.append(ell((px+q.choice([-1,1])*R*.85, h*t+q.uniform(-.1,.2)*h/n, R*.3), R*.5, R*.45, R*.45))
    for k in range(4): L.append(ell((lean+q.uniform(-1,1)*s*.7, h+q.uniform(-.2,.5)*s, q.uniform(0,.5)*s), s*.5, s*.45, s*.45))
    nan_([(L, lambda P, n: mix(mix(c[0], c[1], ss(n[:,1]*.5+n[:,0]*-.35+n[:,2]*.4+nz3(P, 1.3/s)*.4, -.5, .6)), c[2], ss(P[:,1]/h+nz3(P, 1/s)*.15, .78, 1.1)*.8))], (x, y0, z), voxel=s*.16, tris=tris, prof='glow')
def tangda(x, y, z, s, c=('#7c74a8', '#b8a0c0', '#f4d8c8'), tris=260, ho=True):      # tảng đá trôi, có hố nhỏ
    if che(x, y, z, s): return
    L = [ell((0,0,0), s, s*.78, s*.85, (r.uniform(-30,30), r.uniform(0,90), r.uniform(-25,25))), ell((s*.45,s*.2,s*.2), s*.6, s*.5, s*.55), ell((-s*.4,-s*.15,s*.15), s*.55, s*.5, s*.5)]; hc = [(r.uniform(-.6,.6)*s, r.uniform(-.3,.5)*s, .8*s) for _ in range(3)]
    def col(P, n):
        k = mix(mix(c[0], c[1], ss(n[:,1]*.7+n[:,2]*.3+nz3(P, 2/s)*.35, -.6, .6)), c[2], ss(n[:,1]+nz3(P,3/s)*.25, .5, 1.05)*.8)
        for h in hc if ho else []: k = mix(k, c[0], ss(.26*s-np.sqrt(((P-np.array(h))[:,:2]**2).sum(1)), -.05*s, .06*s)*.55*(n[:,2] > 0))
        return k
    W.clay([(L, col)], (x, y, z), voxel=max(.03, s*.11), tris=tris)
# ═════ cầu kính
ZB, ZF = -1.38, 1.62
def kinh(P, n):      # mặt kính mờ: vệt sáng chéo, hơi tím ở mép
    u = np.sin(P[:,0]*1.7+P[:,2]*2.6)*.5+.5; c = mix('#a4cdee', '#d4ecfc', ss(u, .45, .95)); c = mix(c, '#bcc0f0', ss(np.abs(P[:,2]-.12), .8, 1.6)*.55); return mix(c, '#7c9cdc', ss(-n[:,1], -.4, .5))
STEP = 1.3
def nep(x0, x1, z, y=.03, w=.05, h=.07, c='#5c8cd0'): W.add([box(((x0+x1)/2, y-h, z), (x1-x0)/2, h, w, .02)], lambda P, n: mix(c, '#a8d0f4', ss(n[:,1], .2, .9)), 'trim')
def trucot(x, z, h=.62): W.add(lathe([(.055,0), (.05,.05), (.022,.09), (.022,h)], (x, 0, z), n=8), lambda P, n: mix('#7ca4e0', '#eaf6ff', ss(n[:,2]+n[:,1]*.4, -.4, .8)), 'trim', res=.5); W.add(ell((x, h+.035, z), .05), '#ffd876', 'trim', res=.3)
def lancan(pts, h=.62, posts=True):
    p = [(a, h-.06, b) for a, b in pts]; q = [(a, h*.52, b) for a, b in pts]; ong(p, .021, '#ffdc8c'); ong(q, .012, '#b4e8ff', 'glow', 4); ong([(a, .1, b) for a, b in pts], .012, '#b4e8ff', 'glow', 4)
    if posts:
        for a, b in pts: trucot(a, b, h)
W.zone('all', 0); HO_B = (-3.25, 3.25)      # khoảng lan can hở ở ban công
for i, x in enumerate(np.arange(-26, 26.1, STEP)):
    x = float(x); W.add([box((x, -.055, .12), STEP/2-.022, .05, (ZF-ZB)/2-.02, .018)], kinh, 'stone'); W.add([box((x+STEP/2, -.06, .12), .024, .052, (ZF-ZB)/2, .008)], '#f8d894', 'trim')
    if i % 2 == 0: W.add([extr([(a*.17, b*.17) for a, b in star(1, .46, 5)], .006, (x, .004, .44), (-90, 0, 0))], ['#fff2c4', '#f4c8e4', '#c8f0ff'][i//2 % 3], 'trim', smooth_=False)
for z in (ZB, ZF): nep(-26.6, 26.6, z); W.add([box((0, .036, z), 26.5, .006, .014, .003)], '#c8f6ff', 'glow')
W.deck(-26.5, 26.5, ZB, ZF, 0.0)
xs = [float(x) for x in np.arange(-26, 26.1, STEP)]
lancan([(x, ZB) for x in xs if x < -3.3]); lancan([(x, ZB) for x in xs if x > 3.3])
def densao(x, z, h=1.95, c='#ffe694', yaw=0):      # cột đèn hình ngôi sao
    W.add(lathe([(.13,0), (.13,.05), (.06,.10), (.035,.2), (.028,h*.6), (.05,h*.62), (.028,h*.65), (.024,h-.12)], (x, 0, z), n=10), lambda P, n: mix('#5c88cc', '#cfe8fc', ss(n[:,2]+n[:,1]*.5-n[:,0]*.3, -.5, .9)), 'trim'); vong((x, h+.08, z), .25, .018, '#ffd876', axis='z', m=20, n=5)
    W.add([extr([(a*.20, b*.20) for a, b in star(1, .5, 5)], .07, (x, h+.08, z-.035))], lambda P, n: mix(c, '#fffbe0', ss(n[:,2], .2, .9)), 'glow', smooth_=25)
# ═════ a · bến đỗ máy, đường ray sao
W.zone('a')
for x in (-5.2, .65, 5.2): densao(x, ZB-.02)
vong((-2.85, -.30, -3.05), 1.42, .07, lambda P, n: mix('#5c8cd0', '#d4ecfc', ss(n[:,1], -.3, .8)), m=40, n=8); vong((-2.85, -.22, -3.05), 1.42, .022, '#a4f4ff', 'glow', m=40, n=5)
for a in range(6): t = a*math.pi/3+.5; W.add([cap((-2.85+1.42*math.cos(t), -.3, -3.05+1.42*math.sin(t)), (-2.85+.5*math.cos(t), -.62, -3.05+.5*math.sin(t)), .035, .05)], '#8cb4e8', 'trim', res=.4)
W.add([ell((-2.85, -.66, -3.05), .52, .16, .52)], lambda P, n: mix('#4c7cc4', '#c4e4fc', ss(n[:,1], -.4, .8)), 'trim'); W.add([box((-2.85, -.07, -1.52), .34, .05, .16, .02)], '#f8d894', 'trim')
RAY = curve([(-16,-3.2,-15), (-10,-1.9,-9.5), (-5.6,-1.2,-5.4), (-1.4,-.95,-4.3), (2.2,-.6,-5.6), (5.0,.6,-8.4), (6.3,3.4,-10.0), (4.7,5.7,-10.6), (2.5,4.6,-11.0), (2.4,2.1,-11.6), (4.2,1.4,-13.4), (4.4,4.4,-17), (2.6,8,-22)], 7)
def duongray(P_, w=.34):
    P_ = [np.array(p, float) for p in P_]; L1, L2, seg = [], [], []
    for i, p in enumerate(P_):
        t = P_[min(i+1, len(P_)-1)]-P_[max(i-1, 0)]; t /= np.linalg.norm(t)+1e-9; s = np.cross(t, [0,1,0]) if abs(t[1]) < .93 else np.array([0,0,1.]); s = s if not seg else s*(1 if np.dot(s, seg[-1]) > 0 else -1); s /= np.linalg.norm(s)+1e-9; s = s if not seg else (s*.5+seg[-1]*.5); s /= np.linalg.norm(s); seg.append(s); L1.append(tuple(p+s*w)); L2.append(tuple(p-s*w))
    [ong(l, .045, lambda P, n: mix('#f0b860', '#fff0b8', ss(n[:,1], -.3, .8))) for l in (L1, L2)]
    for i in range(1, len(P_)-1, 2): a, b = np.array(L1[i]), np.array(L2[i]); W.add([cap(tuple(a), tuple(b), .03, .03)], '#8cc4f0', 'trim', res=.16); m = (a+b)/2; W.add([extr([(u*.15, v*.15) for u, v in star(1, .5, 5)], .05, (float(m[0]), float(m[1])+.06, float(m[2])))], ['#fff2b8', '#ffd4ec', '#c8f4ff'][i//2 % 3], 'glow', smooth_=25)
duongray(RAY)
cotvan(-15, -9, -33, 15, 2.6, 2.5, M1, 1000, 3); cotvan(-21, -9, -36, 11, 2.4, -1.5, M3, 800, 5); cotvan(-9.5, -9.5, -38, 9.5, 2.0, 1.2, M4, 700, 8); cotvan(50, -11, -40, 12, 2.6, -2, M3, 800, 12)
for x, y, z, s, c in ((-7.5,-.9,-6.0,.9,M3), (-.2,-1.7,-7.5,1.0,M4), (8.4,-.6,-7.2,1.0,M2), (13,6.5,-24,2.0,M1), (-11,-1.5,-12,1.5,M4), (4,-3.2,-12,1.8,M1)): maybui(x, y, z, s, 6, c)
for x, y, z, s, c in ((-9.5,4.6,-16,1.3,M3), (-4.2,6.2,-20,1.4,M2), (-12,6.5,-22,1.8,M1)): maybui(x, y, z, s, 6, c)
# ═════ b · ban công tròn, vòng cung sao
W.zone('b'); BX, BZ, BR = 0.0, -1.2, 3.3
def dia(y0=-.006):
    n = 56; V_ = [(BX, y0, BZ)]; RR = [.5, .9, 1.5, 2.2, 2.9, 3.3]
    for q in RR: V_ += [(BX+q*math.cos(2*math.pi*i/n), y0, BZ+q*math.sin(2*math.pi*i/n)) for i in range(n)]
    F_ = [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+j*n+i, 1+j*n+(i+1) % n, 1+(j+1)*n+(i+1) % n, 1+(j+1)*n+i) for j in range(len(RR)-1) for i in range(n)]; F_ = [f for f in F_ if all(V_[k][2] < ZB+.03 for k in f) or min(V_[k][2] for k in f) < ZB-.02]
    W.mesh(V_, F_, kinh, 'stone', smooth_=True, flip_to=(0,1,0))
    A2 = [math.pi*(1+t) for t in np.linspace(0, 1, 26)]
    def cung(q, y, w, c, prof): ong([(BX+q*math.cos(a), y, min(ZB+.0, BZ+q*math.sin(a))) for a in A2], w, c, prof, 6 if w > .03 else 4)
    cung(BR, -.03, .085, lambda P, n: mix('#5c8cd0', '#a8d0f4', ss(n[:,1], .2, .9)), 'trim'); cung(BR, .05, .016, '#c8f6ff', 'glow'); cung(1.5, -.004, .016, '#f8d894', 'trim'); cung(2.4, -.004, .016, '#f4b8dc', 'trim')
    W.add([extr([((1.35 if i % 2 == 0 else .42)*math.cos(i*math.pi/8), (1.35 if i % 2 == 0 else .42)*math.sin(i*math.pi/8)) for i in range(16)], .004, (BX, -.004, BZ-1.3), (-90, 0, 0))], '#fff0c0', 'trim', smooth_=False)
dia(); W.deck(-3.2, 3.2, -4.3, ZB, 0.0)
lancan([(BX+BR*math.cos(a), BZ+BR*math.sin(a)) for a in np.linspace(math.pi*1.02, math.pi*1.98, 11)])
def vongcung(R=4.7, z=-4.75, y=.25):      # vòng cung sao khổng lồ ôm khung cảnh
    pt = lambda a, q=R: (q*math.cos(a), y+q*math.sin(a), z); AA = np.linspace(rad(-24), rad(204), 36)
    ong([pt(a) for a in AA], .11, lambda P, n: mix('#5c8cd0', '#dceffc', ss(n[:,1]*.6+n[:,2]*.6, -.3, .9)), n=9); ong([pt(a, R-.17) for a in AA], .026, '#a8f2ff', 'glow', 4); ong([pt(a, R+.17) for a in AA], .03, '#ffd876', n=5)
    for k, a in enumerate(np.linspace(rad(-10), rad(190), 11)):
        p = pt(a); W.add([ell(p, .17, .17, .14)], '#ffd876', 'trim', res=.4); W.add([extr([(u*(.30 if k == 5 else .17), v*(.30 if k == 5 else .17)) for u, v in star(1, .5, 5)], .08, (p[0], p[1], z+.10))], ['#fff4c0', '#ffdcf0', '#d4f8ff'][k % 3], 'glow', smooth_=25)
    for s in (-1, 1): W.add([cap((s*4.35, -1.7, z), (s*3.25, -.06, -2.4), .07, .05)], '#8cb4e8', 'trim', res=.34)
vongcung()
def kinhvienvong(x, z, yaw=20):      # kính nhìn xa trên ban công
    W.add([cap((0,.72,0), (q*.24,0,w*.24), .024, .03) for q, w in ((-1,-.5), (1,-.5), (0,1))], '#7ca4e0', 'trim', at=(x,0,z), yaw=yaw, res=.4); W.add([cap((0,.72,.34), (0,1.08,-.46), .085, .12)], lambda P, n: mix('#3c80b6', '#a8dcf4', ss(n[:,1]-n[:,0]*.3, -.4, .9)), 'trim', at=(x,0,z), yaw=yaw)
    W.add([cap((0,1.06,-.42), (0,1.115,-.54), .135, .135), cap((0,.71,.36), (0,.69,.41), .10, .07), cap((0,.88,-.02), (0,.90,-.07), .115, .115), ell((0,.74,0), .07)], '#ffd070', 'trim', at=(x,0,z), yaw=yaw, res=.5); W.block(x, z, .34)
kinhvienvong(2.35, -2.5, -18); densao(-3.7, ZB-.02); densao(3.95, ZB-.02)
for x, y, z, s, c in ((-5.6,-.7,-6.5,1.1,M2), (6.4,-.9,-7.0,1.1,M3), (-3.2,-2.2,-9,1.5,M1), (3.4,-2.6,-10,1.5,M2), (-9.5,-1.5,-9,1.3,M4), (9.5,-2,-10,1.5,M1), (-13,6.8,-24,2.0,M2)): maybui(x, y, z, s, 6, c)
cotvan(-17, -12, -40, 13, 2.6, 2, M2, 800, 21)
# ═════ c · vành đá bay, trụ pha lê
W.zone('c')
def phale(x, z, s=1.0, c=('#6c9ce0', '#b4e8ff'), k=5):      # cụm pha lê mọc ở mép cầu
    L = []
    for i in range(k): a = i*2.4; h = s*(1.0-.14*i)*r.uniform(.85,1.1); px, pz = math.cos(a)*.13*s*(i > 0), math.sin(a)*.10*s*(i > 0); lx, lz = px*2.6, pz*2.0; w = .105*s*(1-.07*i); L += [cyl((px,-.03,pz), (px+lx*.6,h*.78,pz+lz*.6), w*.8, w, n=6), cyl((px+lx*.6,h*.78,pz+lz*.6), (px+lx*.8,h,pz+lz*.8), w, .004, n=6)]
    W.add(L, lambda P, n: mix(mix(c[0], c[1], ss(n[:,0]*-.5+n[:,2]*.5+n[:,1]*.3, -.5, .7)), '#fffaff', ss(P[:,1]/s, .7, 1.1)*.6), 'stone', at=(x,0,z), smooth_=15); W.block(x, z, .2*s)
for x, s, c in ((-4.6,1.35,('#6c9ce0','#b4e8ff')), (4.6,1.6,('#b084d8','#f0c4f0')), (6.3,.9,('#6c9ce0','#b4e8ff')), (-6.4,.95,('#e08cb8','#ffd8dc'))): phale(x, ZB-.16, s, c)
densao(-2.9, ZB-.02); densao(3.25, ZB-.02)
DC = [('#9c90cc', '#d4bcdc', '#ffe8d4'), ('#c094ac', '#f0c4b8', '#fff0d4'), ('#8c9cd4', '#bcd0ec', '#f4f8fc'), ('#b090bc', '#e4bccc', '#ffe8cc')]
VD = curve([(-13,-4.2,-10), (-8,-2.4,-7.2), (-3.4,-1.5,-5.4), (1,-1.35,-5.0), (5.2,-.5,-5.8), (9,1.2,-8.2), (12.5,3.8,-12), (15,7,-18)], 8)
for i, p in enumerate(VD):      # dòng đá và bụi cong ngang sau cầu
    for k in range(2):
        s = r.uniform(.06,.17) if k else r.uniform(.14,.34); q = [p[j]+r.normal(0, (.55,.22,.55)[j]) for j in range(3)]; c = DC[int(r.integers(4))]; W.add([ell(tuple(q), s, s*.8, s*.9, (r.uniform(0,90), r.uniform(0,90), 0))], lambda P, n, c=c: mix(mix(c[0], c[1], ss(n[:,1]+n[:,2]*.3, -.6, .7)), c[2], ss(n[:,1], .5, 1)*.7), 'stone', res=.24)
for x, y, z, s, i in ((5.9,4.1,-11,.8,1), (-7.2,2.6,-10,.85,0), (9.3,.6,-6.5,.62,3), (-8.6,-.6,-6.8,.8,1), (3.6,-1.9,-7.5,1.0,0), (-3.4,-2.1,-7.6,.9,2), (11,5.2,-16,1.5,2), (-12.5,4.2,-17,1.4,3), (-6.4,5.6,-17,.6,3)): tangda(x, y, z, s, DC[i], 420 if s > .7 else 260)
for x, y, z, s, c in ((-5.4,-1.3,-9.5,1.3,M3), (7.2,-2.2,-10,1.6,M1), (-10.5,1.2,-13,1.4,M4), (1.0,-3.0,-11,1.5,M4)): maybui(x, y, z, s, 6, c)
for x, y, z, s, c in ((21,7,-22,1.8,M2), (9.5,-1.0,-8.5,1.2,M2)): maybui(x, y, z, s, 6, c)
for x, y, z, s, i in ((5.8,1.9,-6.5,.42,1),): tangda(x, y, z, s, DC[i], 300)
# hai đầu cầu
W.zone('all', 0)
for x in (-24, -19.2, 19.2, 24): densao(x, ZB-.02)
for x, y, z, s, c in ((-22,-1,-7,1.3,M1), (-20,3,-12,1.3,M3), (22,-1,-7,1.3,M2), (21,4,-13,1.4,M4)): maybui(x, y, z, s, 6, c)
print('BO', BO); W.zone('a'); W.mark('raysao', 0,1.2,-5); W.zone('b'); W.mark('mayxoay', 0,2.2,-4.75); W.zone('c'); W.mark('caudda', 1.4,1.16,-2.35); W.zone('all', 0); W.finish(bake='nobake' not in sys.argv)
