# Chương 4 · Mặt Trăng ra đời.  a: ban công kính tròn có gọng vòm, sát bên Trái Đất nứt đỏ (x -12) · b: bãi ba đĩa tròn, quả cầu vòng vàng, mảnh đá nóng trôi (x 0) · c: mặt đất cam, đá chồng, đồi tròn, Mặt Trăng khổng lồ (x 12)
# a, b ở giữa vũ trụ: calls.vutru hạ Terrain_World, Z_c, dãy núi xuống sâu và hiện vòm sao (zone nen); tới c thì đổi ngược lại. Trái Đất, Mặt Trăng là đồ vật (props) đặt ở xa.
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from worldlib import *
from lite import *
A, B_, C = -12, 0, 12
W = World('/home/user/book/ch04', zones=dict(a=A, b=B_, c=C), theme='desert', seed=44, path=None, theme_over=dict(density=0.0, flowers={}, hill=.5, ground=['#dc8c58', '#f0b47c', '#b8684c'], far=['#c87c64', '#e0a080'], leaf=['#8c5868', '#b47c78', '#dca48c', '#f4d0b0'], grass=['#e8a878', '#d08c64', '#b87058', '#94586c'], mount=['#7c6cac', '#b084b0', '#f0b0a0'], edge='#f8cc9c', beach=0))
W.zones['nen'] = 0; import kho; kho.mo(W, 1.0)
r = np.random.default_rng(44); rad = math.radians
def dat_(self=W):      # mặt đất cam, chỉ khu c dùng; bên trái thấp xuống một chút để không chạm sàn kính
    xs = np.r_[np.arange(-52, -4, 4.0), np.arange(-4, 30, .8), np.arange(30, 76, 4.0)]; zs = np.r_[np.arange(-72, -16, 4.0), np.arange(-16, 6.4, .8)]; self.x0 = 0; n = len(xs); ha = lambda x: -.42*float(ss(7.5-x, 0, 1.6))
    VV = [(float(x), self.h(float(x), float(z))+ha(x), float(z)) for z in zs for x in xs]; F_ = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(len(zs)-1) for i in range(n-1)]
    def col(P, nn):
        Q = P*np.array([1,0,1]); a = nz3(Q, .22, 5); b = nz3(Q, .8, 9); w = np.sin(P[:,2]*2.6+P[:,0]*.7+2.4*nz3(Q, .35, 3))*.5+.5; c = mix('#dc8c58', '#f2b880', ss(a+.3*b, -.35, .45)); c = mix(c, '#b8684c', ss(-a-.2*b, .2, .7)*.65); c = mix(c, '#fbd0a0', ss(w, .72, 1)*.35*ss(-P[:,2], -8, 4)); c = mix(c, '#fbd4a8', np.clip(1-np.abs(P[:,2]-.55)/1.2, 0, 1)*.55)
        c = mix(c, '#a8628c', ss(-P[:,2], 14, 46)*.55); return c
    ob = self.mesh(VV, F_, col, 'terrain', flip_to=(0,1,0), bake=False, smooth_=True, zone='all'); self.B.pop(('all','terrain','none',False)); ob.name = 'Terrain_World'; self.terr = ob
W._terrain = dat_
def fbm(P, s, sd=0): return nz3(P, s, sd)*.6+nz3(P, s*2.1, sd+1)*.28+nz3(P, s*4.3, sd+2)*.14
def ong(pts, rr, col, prof='trim', n=6, kin=False, zone=None):
    Q = [np.array(p, float) for p in pts]; V_, F_ = [], []; m = len(Q); u = None
    for i, p in enumerate(Q):
        t = (Q[(i+1) % m]-Q[i-1]) if kin else Q[min(i+1, m-1)]-Q[max(i-1, 0)]; t = t/(np.linalg.norm(t)+1e-9); u = (np.array([0,1,0.]) if abs(t[1]) < .9 else np.array([0,0,1.])) if u is None else u; u = u-t*np.dot(u, t); u = u/np.linalg.norm(u); v = np.cross(t, u); V_ += [tuple(p+rr*(math.cos(2*math.pi*k/n)*u+math.sin(2*math.pi*k/n)*v)) for k in range(n)]
    F_ = [(i*n+k, i*n+(k+1) % n, ((i+1) % m)*n+(k+1) % n, ((i+1) % m)*n+k) for i in range(m if kin else m-1) for k in range(n)]
    W.mesh(V_, F_, col, prof, smooth_=True, bake=prof not in ('glow',), zone=zone)
# ═════ vòm trời sao tím sẫm
W.zone('nen')
def vom(R=205, na=84, ne=54):
    az = np.linspace(-84, 84, na); el = np.linspace(-48, 62, ne); V_ = [(R*math.sin(rad(a))*math.cos(rad(e)), 1.7+R*math.sin(rad(e)), -R*math.cos(rad(a))*math.cos(rad(e))) for e in el for a in az]; F_ = [(j*na+i, j*na+i+1, (j+1)*na+i+1, (j+1)*na+i) for j in range(ne-1) for i in range(na-1)]
    def col(P, n):
        D = P/R; a = np.degrees(np.arctan2(D[:,0], -D[:,2])); e = np.degrees(np.arcsin(np.clip(D[:,1]-.0083, -1, 1))); q = fbm(D, 2.0, 3); w = fbm(D, 4.2, 11); t = fbm(D, 3.0, 23)
        c = mix(mix('#6464b0', '#5458a8', ss(e, 6, 34)), '#4c509e', ss(e, 30, 60)); c = mix(c, '#6c5ca8', ss(-e, 0, 30)); c = mix(c, '#6e70bc', ss(q, .0, .5)*.7)
        d = (e-(20-.35*a+8*np.sin(np.radians(a*1.7))+8*q))/12; k = np.exp(-d*d)*(.7+.7*w); c = mix(c, '#8470c4', np.clip(k, 0, 1)*.9); c = mix(c, '#c088cc', ss(k+.35*t, .7, 1.2)*.65)      # dải mây sao chéo
        u = np.exp(-(((a-40)/16)**2+((e-16)/12)**2))+.8*np.exp(-(((a+50)/14)**2+((e-6)/12)**2)); return mix(c, '#6494d0', np.clip(u*(.7+.9*t), 0, 1)*.6)
    W.mesh(V_, F_, col, 'glow', bake=False, smooth_=True, flip_to=None)
vom(); MS = ['#ffffff', '#fff4d0', '#ffe0ea', '#d4ecff', '#fffbe8', '#e0d8ff']
def rac(n, n4, R0, R1, s0, s1, emin=-40, emax=46, amax=72):
    V_, F_, CC = [], [], []
    for i in range(n+n4):
        a, e, R = rad(r.uniform(-amax, amax)), rad(r.uniform(emin, emax)), r.uniform(R0, R1); x, y, z = R*math.sin(a)*math.cos(e), 1.7+R*math.sin(e), -R*math.cos(a)*math.cos(e); s = s0+(s1-s0)*r.random()**2.6; c = MS[int(r.integers(6))]; b = len(V_)
        if i < n: V_.extend([(x-s, y, z), (x, y-s, z), (x+s, y, z), (x, y+s, z)]); F_.append((b, b+1, b+2, b+3)); CC.extend([c]*4)
        else:
            s *= 2.6; V_.append((x, y, z)); [V_.append((x+(s if k % 2 == 0 else s*.22)*math.cos(k*math.pi/4+math.pi/2), y+(s if k % 2 == 0 else s*.22)*math.sin(k*math.pi/4+math.pi/2), z)) for k in range(8)]; F_ += [(b, b+1+k, b+1+(k+1) % 8) for k in range(8)]; CC += ['#ffffff']+[c]*8
    cc = np.array([hexrgb(c) for c in CC]); W.mesh(V_, F_, lambda P, nn: cc, 'glow', bake=False, flip_to=(0,0,1))
rac(900, 70, 180, 196, .30, .95)
def nan_(parts, at, voxel, tris): ob = sculpt('c', parts, voxel=voxel, tris_max=tris); ob.data.materials.clear(); W._place(ob, at); W._keep(ob, 'glow', None, False)
def maybui(x, y, z, s, c, tris=420, sx=1.6):      # cụm mây bụi tím xa
    L = [ell((0,0,0), s*.62*sx*.8, s*.44, s*.5)]
    for i in range(6): a = r.uniform(0, 6.28); k = r.uniform(.45, 1.0); L.append(ell((math.cos(a)*s*k*sx*.8, math.sin(a)*s*.34*k, r.uniform(-.3,.35)*s), s*r.uniform(.26,.44), s*r.uniform(.22,.36), s*r.uniform(.26,.4)))
    nan_([(L, lambda P, n: mix(mix(c[0], c[1], ss(n[:,1]+n[:,2]*.3-n[:,0]*.25, -.75, .6)), c[2], ss(n[:,1]+n[:,2]*.25-n[:,0]*.2, .5, 1.1)*.8))], (x, y, z), s*.085, tris)
M1 = ('#5c549c', '#8070bc', '#b494d4'); M2 = ('#4c70a8', '#6c9ccc', '#a0cce8'); M3 = ('#74549c', '#a870b4', '#dc9cc0')
for x, y, z, s, c in ((-62,25,-96,9,M1), (-88,9,-100,10,M3), (70,32,-110,10,M2), (88,8,-104,11,M1), (34,44,-120,8,M3), (-34,48,-124,8,M2), (104,-14,-104,10,M3), (-104,-18,-100,10,M1), (52,-34,-96,11,M1)): maybui(x, y, z, s, c)
def dalo(x, y, z, s, tris=200):      # tảng đá trôi, bụng ửng cam vì Trái Đất nóng
    L = [ell((0,0,0), s, s*.74, s*.85, (r.uniform(-30,30), r.uniform(0,90), 0)), ell((s*.45,s*.2,s*.2), s*.6, s*.5, s*.55), ell((-s*.4,-s*.15,s*.15), s*.55, s*.5, s*.5)]
    nan_([(L, lambda P, n: mix(mix('#a07090', '#7468ac', ss(n[:,1]+nz3(P, 2/s)*.35, -.9, -.1)), '#b4a4dc', ss(n[:,1]+nz3(P,3/s)*.25, .45, 1.05)*.8))], (x, y, z), max(.03, s*.12), tris)
for x, y, z, s in ((-22,7.5,-22,.9), (-19.5,3.6,-16,.42), (-24,1.2,-19,.6), (20,-3,-24,1.1), (-27,-4,-20,1.1)): dalo(x, y, z, s)
# ═════ sàn kính, đồ trên ban công
TIM = lambda P, n: mix('#5c6cb4', '#a8c0f0', ss(n[:,1]+n[:,2]*.25, -.2, .95))
VANG = lambda P, n: mix('#d88c4c', '#ffe09c', ss(n[:,1]+n[:,2]*.3, -.4, .9))
def san(P, n, cx=0, cz=-.9, k=12):      # kính tím lam, vệt sáng, mép sau ửng cam ánh Trái Đất
    u = np.sin(P[:,0]*1.5+P[:,2]*2.4)*.5+.5; c = mix('#7c90d4', '#b4ccf6', ss(u, .5, .98)*.8); c = mix(c, '#9c98dc', ss(nz3(P, .8), 0, .5)*.5); return mix(c, '#f49c70', ss(-P[:,2], .6, 4.6)*.72)
def dia(x, z, R, y=-.004, vongs=(), n=52, mep=True):      # đĩa kính tròn
    V_ = [(x, y, z)]; RR = np.linspace(R/5, R, 5)
    for q in RR: V_ += [(x+q*math.cos(2*math.pi*i/n), y, z+q*math.sin(2*math.pi*i/n)) for i in range(n)]
    W.mesh(V_, [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+j*n+i, 1+j*n+(i+1) % n, 1+(j+1)*n+(i+1) % n, 1+(j+1)*n+i) for j in range(4) for i in range(n)], san, 'stone', smooth_=True, flip_to=(0,1,0))
    P_ = [(x+R*math.cos(a), y-.05, z+R*math.sin(a)) for a in np.arange(n)*2*math.pi/n]; ong(P_, .085, TIM, n=7, kin=True); ong([(a, y+.045, c) for a, b, c in P_], .016, '#ffcf80', 'glow', 4, True)
    for q, w, c in vongs: ong([(x+q*math.cos(a), y, z+q*math.sin(a)) for a in np.arange(40)*2*math.pi/40], w, c, 'trim', 4, True)
ZB, ZF = -.78, 1.66
def cau(x0, x1):      # cầu nối
    n = max(1, round((x1-x0)/1.2)); w = (x1-x0)/n
    for i in range(n): x = x0+(i+.5)*w; W.add([box((x, -.055, (ZB+ZF)/2), w/2-.02, .05, (ZF-ZB)/2-.02, .014)], san, 'stone'); W.add([box((x+w/2, -.06, (ZB+ZF)/2), .020, .052, (ZF-ZB)/2, .006)], VANG, 'trim')
    for z in (ZB, ZF): W.add([box(((x0+x1)/2, -.05, z), (x1-x0)/2, .07, .05, .02)], TIM, 'trim'); W.add([box(((x0+x1)/2, .032, z), (x1-x0)/2, .006, .014, .003)], '#ffcf80', 'glow')
W.zone('all', 0); cau(-20.4, -16.2); cau(-7.8, -3.0); cau(3.0, 7.4); W.deck(-20.4, 7.4, ZB, ZF, 0.0)
def tru(x, z, h=.62, r_=.03): W.add(lathe([(r_*2,0), (r_*1.9,.04), (r_*.8,.09), (r_*.75,h)], (x, 0, z), n=8), TIM, 'trim', res=.5); W.add(ell((x, h+.03, z), r_*1.5), VANG, 'trim', res=.3)
def lancan(pts, h=.62, kinh=False):
    ong([(a, h-.05, b) for a, b in pts], .024, VANG); ong([(a, h*.5, b) for a, b in pts], .011, '#a8dcff', 'glow', 4); [tru(a, b, h) for a, b in pts[::2]]
for x0, x1 in ((-20.4,-16.3), (-7.7,-3.3), (3.3,7.0)): lancan([(float(x), ZB) for x in np.linspace(x0+.15, x1-.15, 7)])
def densen(x, z, h=1.5, c='#ffd890', sc=1):      # đèn nụ sen
    W.add(lathe([(.13,0), (.12,.05), (.045,.10), (.03,.2), (.026,h-.16), (.07,h-.12), (.03,h-.08)], (x, 0, z), n=10), TIM, 'trim'); W.add(ell((x, h+.05, z), .125*sc, .16*sc, .125*sc), lambda P, n: mix(c, '#fffbe4', ss(n[:,2]+n[:,1]*.3, .1, .9)), 'glow', res=.5)
    for k in range(5): a = k*1.257; W.add([cap((x+.05*math.cos(a), h-.10, z+.05*math.sin(a)), (x+.15*sc*math.cos(a), h+.05, z+.15*sc*math.sin(a)), .035, .012)], VANG, 'trim', res=.3)
# ═════ a · ban công kính tròn có gọng vòm
W.zone('a'); AZ, AR = -.55, 4.35
dia(0, AZ, AR, vongs=((1.35,.018,'#ffd890'), (2.9,.014,'#a8c8ff'), (3.1,.014,'#ffd890'))); W.deck(-3.3, 3.3, AZ-3.1, AZ+3.1, 0.0); W.deck(-4.2, 4.2, AZ-1.2, AZ+1.2, 0.0); W.deck(-2.2, 2.2, AZ-3.9, AZ+3.9, 0.0)
W.add([extr([((1.30 if i % 2 == 0 else .5)*math.cos(i*math.pi/8), (1.30 if i % 2 == 0 else .5)*math.sin(i*math.pi/8)) for i in range(16)], .004, (0, .0, AZ), (-90, 0, 0))], '#c8d4f8', 'trim', smooth_=False)
AA = [math.pi*(1+t) for t in np.linspace(.0, 1.0, 25)]; lancan([(AR*.975*math.cos(a), AZ+AR*.975*math.sin(a)) for a in AA if AZ+AR*.975*math.sin(a) < ZB-.05], .66)
def gong(a0, h=5.2, r0=1.5, w=.055):      # gọng vòm từ mép sàn cong lên, chụm về vành trên cao
    L = []
    for t in np.linspace(0, 1, 15): u = t*math.pi/2; R_ = r0+(AR-r0)*math.cos(u)**.8; L.append((R_*math.cos(a0), h*math.sin(u), AZ+R_*math.sin(a0)))
    ong(L, w, lambda P, n: mix('#4a569c', '#b8ccf8', ss(n[:,2]*.7+n[:,1]*.5, -.3, .9)), n=7); ong([(x, y, z+w*.9) for x, y, z in L], .012, '#ffcf80', 'glow', 4); W.add(ell((L[0][0], .05, L[0][2]), .17, .10, .17), VANG, 'trim', res=.5); W.block(L[0][0], L[0][2], .2)
for d in (184, 216, 324, 356): gong(rad(d))
for h, R_ in ((5.2,1.5), (3.72,3.55)): ong([(R_*math.cos(a), h, AZ+R_*math.sin(a)) for a in AA], .05 if h > 5 else .034, VANG, n=6)
ong([(3.55*math.cos(a), 3.72, AZ+3.55*math.sin(a)) for a in AA[::2]], .012, '#ffe8b0', 'glow', 4)
W.add(lathe([(AR,-.10), (AR*.86,-.55), (AR*.55,-1.0), (.5,-1.3), (.2,-2.0), (0,-2.1)], (0, 0, AZ), n=36), lambda P, n: mix(mix('#3c4484', '#7c8ccc', ss(n[:,1]+n[:,2]*.6, -.9, .6)), '#e88860', ss(-P[:,2], 1.5, 4)*.6), 'trim')
def ghe(x, z, yaw, w=.62):      # ghế dài cong có đệm
    W.add([box((0,.20,0), w,.045,.19,.03)], TIM, 'wood', at=(x,0,z), yaw=yaw); W.add([box((s*w*.5,.275,0), w*.46,.04,.17,.035) for s in (-1,1)], lambda P, n: mix('#d8646c', '#ffb0a4', ss(n[:,1], -.2, .9)), 'prop', at=(x,0,z), yaw=yaw); W.add([cap((s*w*.72,0,0), (s*w*.72,.17,0), .05,.035) for s in (-1,1)], VANG, 'trim', at=(x,0,z), yaw=yaw, res=.4); W.block(x, z, w, .24, yaw)
ghe(2.95, -2.05, -38)
def bandk(x, z, yaw):      # bàn điều khiển tròn có màn nghiêng
    W.add(lathe([(.26,0), (.26,.04), (.10,.10), (.08,.52), (.16,.60)], (0,0,0), n=16), TIM, 'trim', at=(x,0,z), yaw=yaw); W.add([cyl((0,.60,0), (0,.70,.06), .25, .25, n=24)], VANG, 'trim', at=(x,0,z), yaw=yaw); W.add([cyl((0,.695,.058), (0,.712,.068), .205, .205, n=24)], lambda P, n: mix('#3c5cac', '#8cd0f4', ss(np.sin(np.hypot(P[:,0],P[:,2])*60), -.2, .8)), 'glow', at=(x,0,z), yaw=yaw); W.block(x, z, .3)
bandk(3.75, -.98, -30)
for a in (199, 341): densen(4.0*math.cos(rad(a)), AZ+4.0*math.sin(rad(a)), 1.25)
for a in (250, 290): densen(4.02*math.cos(rad(a)), AZ+4.02*math.sin(rad(a)), .95, '#ffc490', .9)
# ═════ b · ba đĩa tròn, quả cầu vòng vàng
W.zone('b')
dia(0, -.35, 3.0, vongs=((2.0,.016,'#ffd890'),)); dia(-3.5, -2.3, 1.75, y=-.012, vongs=((1.2,.014,'#ffb8a8'),), n=40); dia(3.4, -2.15, 1.65, y=-.012, vongs=((1.1,.014,'#a8c8ff'),), n=40)
W.deck(-2.6, 2.6, -1.9, ZF, 0.0); W.deck(-1.6, 1.6, -2.9, ZF+.4, 0.0); W.deck(-4.7, -2.3, -3.5, ZB, 0.0); W.deck(2.3, 4.6, -3.3, ZB, 0.0)
def cung(cx, cz, R_, a0, a1, n=11): return [(cx+R_*math.cos(rad(a)), cz+R_*math.sin(rad(a))) for a in np.linspace(a0, a1, n)]
lancan(cung(-3.5, -2.3, 1.68, 118, 318, 13), .6); lancan(cung(0, -.35, 2.93, 244, 296, 7), .6); lancan(cung(3.4, -2.15, 1.58, 222, 422, 13), .6)
def cauvong(x, z, y=1.55, R_=1.02):      # quả cầu vòng: ba vành nghiêng lồng nhau quanh một hòn lửa nhỏ
    W.add(lathe(curve([(.42,0), (.42,.06), (.20,.14), (.10,.30), (.13,.42), (.06,.50)], 3), (x,0,z), n=18), TIM, 'trim'); W.add(ring((x,.05,z), .40, .025, n=24), VANG, 'trim', res=.5)
    for tx, tz, q, w, c in ((0,0,1,.045,VANG), (62,10,.90,.034,lambda P, n: mix('#5c8cd0', '#c8e8fc', ss(n[:,1]+n[:,2]*.4, -.3, .9))), (100,35,.80,.030,lambda P, n: mix('#c86c94', '#ffc8d4', ss(n[:,1]+n[:,2]*.4, -.3, .9)))):
        L = []
        for a in np.arange(40)*2*math.pi/40: u, v = q*R_*math.cos(a), q*R_*math.sin(a); p = np.array([u, v, 0.]); ax, az_ = rad(tx), rad(tz); p = np.array([p[0], p[1]*math.cos(ax)-p[2]*math.sin(ax), p[1]*math.sin(ax)+p[2]*math.cos(ax)]); L.append((x+p[0]*math.cos(az_)-p[1]*math.sin(az_), y+p[0]*math.sin(az_)+p[1]*math.cos(az_), z+p[2]))
        ong(L, w, c, n=7, kin=True); i = 7; W.add(ell(L[i], .085), '#ffe9a4', 'trim', res=.4)
    W.add(ell((x,y,z), .25), lambda P, n: mix('#ff8c48', '#ffe48c', ss(n[:,1]*.5+n[:,2]*.6+nz3(P,6)*.4, -.4, .7)), 'glow', res=.7); W.add([cap((x,.45,z), (x,y-R_,z), .035)], VANG, 'trim', res=.4); W.block(x, z, .55)
cauvong(-3.6, -2.35)
for x, z, h in ((2.55,-3.1,1.2), (4.55,-2.9,1.55), (4.75,-1.2,.95), (-5.0,-1.5,1.0)): densen(x, z, h)
ghe(3.45, -2.0, -28, .58)
def dayden(p0, p1, vong_=.28, n=9):      # dây đèn hạt giữa hai cột
    L = [tuple(np.array(p0)*(1-t)+np.array(p1)*t-np.array([0, vong_*4*t*(1-t), 0])) for t in np.linspace(0, 1, n)]; ong(L, .009, VANG, n=4)
    for k, p in enumerate(L[1:-1]): W.add(ell((p[0], p[1]-.05, p[2]), .042, .052, .042), ['#ffe8a8', '#ffc8d4', '#c0ecff'][k % 3], 'glow', res=.3)
densen(-1.55, -2.86, 1.75); densen(1.55, -2.86, 1.75); dayden((-1.55,1.62,-2.86), (1.55,1.62,-2.86), .30, 11); dayden((1.55,1.62,-2.86), (2.55,1.10,-3.1), .16, 6)
def kebi(x, z, yaw):      # kệ bi hành tinh: năm viên trên giá thấp
    W.add([box((0,.40,0), .62,.035,.16,.025)]+[], TIM, 'wood', at=(x,0,z), yaw=yaw); W.add([cap((s*.48,.0,0), (s*.44,.38,0), .045,.03) for s in (-1,1)], VANG, 'trim', at=(x,0,z), yaw=yaw, res=.4)
    for k, (c0, c1, q) in enumerate((('#5c84dc','#c0dcff',.095), ('#e0a868','#ffe8b4',.12), ('#c86c94','#ffc8d4',.085), ('#4ca4a8','#b8f0e4',.105), ('#d87858','#ffc894',.075))): px = -.46+.23*k; W.add(ell((px,.435+q,0), q), lambda P, n, c0=c0, c1=c1: mix(c0, c1, ss(n[:,1]*.8+n[:,2]*.3+np.sin(P[:,1]*60)*.12, -.4, .8)), 'prop', at=(x,0,z), yaw=yaw, res=.6)
    W.block(x, z, .6, .2, yaw)
kebi(4.15, -1.30, -62)
for x, z in ((-4.3,-.95),): W.add(ell((x,.14,z), .30,.15,.28), lambda P, n: mix('#3c80a6', '#a4d4ee', ss(n[:,1], -.3, .9)), 'prop', res=.6); W.block(x, z, .3)
W.zones['manh'] = 0; W.zone('manh')
def nong(x, y, z, s, tris=240):      # tảng đá nóng vừa văng ra, trôi quanh
    L = [ell((0,0,0), s, s*.70, s*.8, (r.uniform(-30,30), r.uniform(0,90), 0)), ell((s*.5,s*.2,s*.2), s*.6, s*.5, s*.5), ell((-s*.45,-s*.1,s*.15), s*.55, s*.45, s*.5)]
    nan_([(L, lambda P, n: mix(mix('#ffd468', '#ff8440', ss(n[:,1]+nz3(P, 2.4/s)*.5, -.9, -.25)), '#ac4a68', ss(n[:,1]+nz3(P,2/s,4)*.5, -.05, .7)))], (x, y, z), max(.03, s*.12), tris)
for x, y, z, s in ((-7.6,1.0,-8,.55), (-6.2,3.9,-10,.36), (-9.5,-.9,-10,.8), (8.4,-.2,-8.5,.55), (10.4,1.5,-12.5,.50), (6.0,-1.6,-7,.7), (-4.0,-1.8,-7.5,.7), (1.5,-2.2,-8,.8), (-12,4.5,-14,.7), (12.5,4.2,-15,.8), (11,-2,-11,1.0)): nong(x, y, z, s)
# ═════ c · mặt đất cam
W.zone('c')
def dacol(c0='#7c4c6c', c1='#c47c6c', c2='#fcd0a4'): return lambda P, n: mix(mix(mix(c0, c1, ss(n[:,1]+nz3(P, 2.6)*.5, -.7, .6)), '#6c6ca8', ss(-n[:,1]-n[:,2]*.3, .1, .9)*.45), c2, ss(n[:,1]+nz3(P, 2)*.3, .5, 1.1)*.8)
DA = dacol()
def chong(x, z, s=1.0, n=4, sd=1):      # đá tròn chồng lên nhau, to dưới nhỏ trên
    q = np.random.default_rng(sd); y = -.06; L = []; dx = 0
    for i in range(n): w = s*(.62-.115*i)*q.uniform(.92,1.08); h = w*q.uniform(.50,.66); L.append(ell((dx, y+h, q.uniform(-.04,.04)), w, h, w*.86, (0,q.uniform(0,90),q.uniform(-7,7)))); y += h*1.84; dx += q.uniform(-.10,.10)*s
    for i, e in enumerate(L): W.clay([([e], dacol(*[('#6c4468','#b46c6c','#f4c09c'), ('#8c5468','#d48c70','#ffdcb0'), ('#5c5490','#a07ca0','#f0c4b8'), ('#94505c','#dc8c68','#ffd8a4')][(i+sd) % 4]))], (x, 0, z), voxel=max(.04, s*.07), tris=260)
    W.block(x, z, s*.66)
def tang(x, z, s=.5, k=3, tris=300):
    y = W.h(W.x0+x, z); q = [ell((0,s*.40,0), s*.95, s*.66, s*.80, (0,0,r.uniform(-10,10)))]
    for i in range(k-1): a = r.uniform(0, 6.28); q.append(ell((math.cos(a)*s*.85, s*.2, math.sin(a)*s*.55), s*r.uniform(.4,.6), s*r.uniform(.3,.45), s*r.uniform(.4,.55)))
    W.clay([(q, DA)], (x, y, z), voxel=max(.035, s*.085), tris=tris)
    if s > .3: W.block(x, z, s*.95)
def doi(x, z, w, h, d=2.5, tris=520):      # đồi tròn thoai thoải nhiều lớp
    y = min(0, W.h(W.x0+x, z)); L = [ell((0,0,0), w, h, d), ell((w*.62,-.1,d*.2), w*.55, h*.62, d*.8), ell((-w*.58,-.1,d*.15), w*.6, h*.70, d*.8)]
    W.clay([(L, lambda P, n: mix(mix(mix('#a85c60', '#e0946c', ss(n[:,1]+nz3(P,.8)*.4, -.2, .8)), '#fcc894', ss(np.sin(P[:,1]*5.5+nz3(P,.9)*1.6), .35, .95)*.55), '#8c64a0', ss(-P[:,2]-z, 9, 24)*.4))], (x, y-.15, z), voxel=w*.055, tris=tris)
doi(-7.4, -9.5, 3.6, 1.9); doi(8.2, -10.5, 3.8, 1.9); doi(-.6, -16, 5.2, 1.15, 3); doi(-14, -19, 6, 3.6, 4); doi(17.5, -20, 6.5, 3.4, 4); doi(6.4, -26, 8, 1.9, 4)
chong(-5.3, -2.5, 1.0, 5, 3); chong(5.1, -3.0, 1.15, 5, 6); chong(3.1, -5.4, .72, 4, 8); chong(-3.3, -5.8, .80, 4, 5); chong(7.4, -5.0, .8, 3, 9); chong(-7.9, -5.2, .9, 4, 11)
W.clay([([tube(curve([(-1.5,-.1,0), (-1.45,.9,.05), (-.9,1.7,0), (0,2.0,-.05), (.9,1.65,0), (1.35,.8,.05), (1.45,-.1,0)], 4), .30, .26)]+[ell((-1.5,.1,.1), .55,.36,.45), ell((1.45,.1,.1), .48,.34,.45)], DA)], (-3.6, 0, -9.4), voxel=.075, tris=900)      # vòm đá
for x, z, s in ((-3.9,-1.55,.26), (4.0,-1.25,.24), (1.9,-3.4,.34), (-1.7,-3.9,.30), (6.3,-1.6,.42), (.4,-5.6,.4), (-6.5,-1.5,.36), (-4.7,-7.3,.5), (5.3,-7.4,.55), (-2.6,-2.6,.16), (2.9,-2.3,.17), (8.6,-2.6,.6)): tang(x, z, s)
for x, z, s in ((-3.6,2.3,.17), (-2.5,2.5,.12), (3.3,2.35,.16), (4.3,2.2,.22), (.6,2.6,.11), (-4.9,2.1,.24)): tang(x, z, s, 2, 150)
def vung(x, z, a_, b_, sd):      # vũng đá chảy đang nguội, viền đá sẫm
    n = 30; q = lambda a: 1+.12*math.sin(3*a+sd)+.07*math.sin(5*a+sd*2); V_ = [(x, .022, z)]+[(x+k*a_*q(a)*math.cos(a), .022, z+k*b_*q(a)*math.sin(a)) for k in (.5, 1) for a in np.arange(n)*2*math.pi/n]; F_ = [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+i, 1+(i+1) % n, 1+n+(i+1) % n, 1+n+i) for i in range(n)]
    W.mesh(V_, F_, lambda P, nn: mix(mix('#ffdc78', '#ff9244', ss(nz3(P, 2.6, sd), -.35, .4)), '#d8543c', ss(np.hypot((P[:,0]-x)/a_, (P[:,2]-z)/b_), .72, 1.0)), 'glow', bake=False, flip_to=(0,1,0)); ong([(x+1.04*a_*q(a)*math.cos(a), .012, z+1.04*b_*q(a)*math.sin(a)) for a in np.arange(n)*2*math.pi/n], .055, DA, 'stone', 6, True)
vung(-1.2, -3.0, .8, .36, 1); vung(3.4, -4.2, .9, .36, 3); vung(-4.0, -4.3, .7, .3, 5); vung(1.0, -7.0, 1.2, .45, 7); vung(6.4, -3.6, .6, .26, 2)
def nut(pts, w=.04, y=.02):
    V_, F_ = [], []
    for i, (x, z) in enumerate(pts):
        x0, z0 = pts[max(0,i-1)]; x1, z1 = pts[min(len(pts)-1,i+1)]; dx, dz = x1-x0, z1-z0; L = math.hypot(dx, dz) or 1; q = w*(.3 if i in (0, len(pts)-1) else 1)*r.uniform(.75,1.25); V_ += [(x-dz/L*q, y, z+dx/L*q), (x+dz/L*q, y, z-dx/L*q)]
        if i: b = 2*(i-1); F_.append((b, b+1, b+3, b+2))
    W.mesh(V_, F_, '#ffa850', 'glow', bake=False, flip_to=(0,1,0))
def ngoan(x0, z0, x1, z1, n=6, amp=.16): return [(x0+(x1-x0)*t+r.uniform(-amp,amp)*(0<i<n), z0+(z1-z0)*t+r.uniform(-amp,amp)*(0<i<n)) for i, t in enumerate(np.linspace(0,1,n+1))]
for q in ((-5.2,-1.0,-3.6,-1.3), (2.2,-1.6,3.6,-1.9), (-2.4,1.45,-.6,1.6), (1.8,1.4,3.6,1.55), (4.6,-.8,6.0,-1.1)): nut(ngoan(*q), .032)
for x in np.arange(-3.6, 9, .66): z = .55+r.uniform(-.5,.5); a, b = r.uniform(.15,.28), 0; W.add([cyl((float(x),-.03,z), (float(x),.020,z), a, a*.92, n=8)], ['#f8d0a4', '#f0bc90', '#fcdcb4', '#e4a884'][int(r.integers(4))], 'stone', smooth_=15)
W.zone('all', 0); W.mountains('soft', z=-74, amp=.26); W.zone('a'); W.mark('traidatdo', 0,2,-9); W.zone('b'); W.mark('cauvong', -3.6,1.55,-2.35); W.zone('c'); W.mark('chongda', 5.1,1,-3.0); W.zone('all', 0); W.finish(bake='nobake' not in sys.argv)
