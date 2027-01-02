# Chương 9 · Robot Bin bị lạc lệnh.  a (x -21): bến cảng đá · giữa a và b: biển · b (x 8): đảo, Xưởng Tí Hon mái là vỏ thuyền úp · c (x 22.2): Mũi Hải Đăng
# Mặt biển có sóng do chapter-script.js vẽ (calls.song), ở đây chỉ khoét đáy. Cầu gỗ nằm z -1,55..-0,1; thuyền đậu phía trước cầu (z 0,62)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender')
from worldlib import *
from lite import *
from wild import *
import claylib
KEM, SAN, VANG, LAM, NGOC, HONG = '#fffaf0', '#f0826c', '#f7c257', '#4a88a6', '#458a88', '#f29eb6'
WL = -.34      # mặt nước
AA, BB, CC = -21, 8, 22.2
def nen(x, z, y):
    if x > BB-4.6 and z > -7: return max(-.02, min(y, .02)) if x < CC+7.5 else y
    return y
W = World('/home/user/book/ch09', zones=dict(a=AA, b=BB, c=CC), theme='coast', seed=97, path=None, ground=nen, margin=10, theme_over=dict(hill=.28, density=.62))
track(W); small(W, 1.0)
W.zone('all', 0)
XA, XB, XC = AA+4.55, BB-5.35, CC+8; W.water(XA, XB, -48, 13, y=WL, shore=.35); W.water(-70, XA, -48, -6.9, y=WL, shore=.6); W.water(XB, XC, -48, -7.7, y=WL, shore=1.2); W.water(XC, 76, -48, 13, y=WL, shore=1.4)
_k0 = W._keep; TIET = dict(a=.46, b=.52, c=.50, all=.42)
def giam(ob, prof):
    me = ob.data; t = sum(len(q.vertices)-2 for q in me.polygons)
    if prof not in ('prop', 'roof', 'wood', 'foliage', 'stone', 'trim') or t < 60 or max(v.co.z for v in me.vertices)-min(v.co.z for v in me.vertices) < .06: return
    bpy.ops.object.select_all(action='DESELECT'); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = TIET.get(W.zn, .6); m.use_collapse_triangulate = True; dg = bpy.context.evaluated_depsgraph_get(); n = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); ob.modifiers.clear(); ob.data = n
def _keep(ob, prof, tex, bake=True, zone=None):
    if not tex: giam(ob, prof)
    return _k0(ob, prof, tex, bake, zone)
W._keep = _keep
def ong(pts, r, m=6, rs=None):
    from claylib import _frame, _put
    def mesh(bm):
        Q = [np.array(p, float) for p in pts]; V_ = []; F_ = []; u = None
        for k, p in enumerate(Q):
            d = Q[min(k+1, len(Q)-1)]-Q[max(k-1, 0)]; d = d/np.linalg.norm(d); R = rs[k] if rs is not None else r
            if u is None: _, u, w = _frame(d)
            u = u-d*(u@d); u /= np.linalg.norm(u); w = np.cross(d, u); V_ += [tuple(p+(u*math.cos(2*math.pi*i/m)+w*math.sin(2*math.pi*i/m))*R) for i in range(m)]
            if k: a = (k-1)*m; F_ += [(a+i, a+(i+1)%m, a+m+(i+1)%m, a+m+i) for i in range(m)]
        F_ += [tuple(range(m)), tuple(range(len(V_)-m, len(V_)))]; _put(bm, V_, F_)
    return dict(mesh=mesh)
def bk(c, i): return c[i % len(c)]
def Y(c, d, a=-.6, b=.7): return lambda P, n: mix(d, c, ss(n[:,1]*.7+n[:,2]*.5, a, b))
def hai(V_, F_, c, prof='trim', tex=None, **k): W.mesh(V_, F_, c, prof, tex, bake=False, smooth_=True, **k); W.mesh(V_, [tuple(reversed(f)) for f in F_], c, prof, tex, bake=False, smooth_=True, **k)
def cau(x0, x1, z0=-1.55, z1=-.10, y=.06):      # cầu gỗ trên cọc, cọc buộc dây thừng
    W.pier(x0, x1, z0, z1, y=y, posts=False)
    for x in np.arange(x0+.35, x1+.01, 1.45):
        for z, h in ((z1+.02, .10), (z0-.02, .62)): W.cyl((float(x), -1.1, z), .075, 1.1+y+h, '#b48c6c', prof='wood', res=.5); W.add([ring((float(x), y+h-.09+.03*k, z), .080, .018, 'y', n=7) for k in range(1)], '#f2dcae', 'trim', res=.4) if h > .2 else None
    xs = [float(x) for x in np.arange(x0+.35, x1+.01, 1.45)]
    for a, b in zip(xs, xs[1:]): W.add([ong([(a+(b-a)*t, y+.54-.13*math.sin(math.pi*t), z0-.02) for t in np.linspace(0, 1, 8)], .016, 5)], '#f2dcae', 'trim')
# ═════ a · bến cảng
W.zone('a')      # mép bến ở x 4.45 (thế giới -11.55)
E_ = 4.45
W.paving(-13, E_-.02, -6.6, 5.2, 'paving', '#f4ead8', y=.012)
W.box((E_-.12, -.34, -.8), (.55, .76, 12.4), '#d8d4c8', 'stone', 'stonewall'); W.box((E_-.10, .045, -.8), (.52, .09, 12.5), '#f3ece0', 'stone')
W.box((-4.5, -.34, -6.75), (18, .76, .5), '#d8d4c8', 'stone', 'stonewall'); W.box((-4.5, .045, -6.72), (18, .09, .5), '#f3ece0', 'stone')
for z0, z1, c in ((-.42, 1.30, '#ffffff'),): W.paving(-12.5, E_-.35, .02, 1.14, 'deck', '#fff6ea', y=.022)      # lối ván gỗ chạy dọc bến
cau(E_-.1, 8.9); W.crate(4.05, -1.02, .44, y=.0, col='#8ccac4'); W.block(4.05, -1.02, .25)      # thùng để áo phao
# quầy vé tròn, mái vải sọc
KX, KZ = .55, -3.2
W.add([cyl((KX,0,KZ), (KX,.78,KZ), .92,.92, n=28)], lambda P, n: mix('#8ccac4', KEM, ((np.sin(np.arctan2(P[:,2]-KZ, P[:,0]-KX)*12) > 0))*.9), 'architecture', res=1.); W.add([cyl((KX,.78,KZ), (KX,.86,KZ), 1.02,1.02, n=28)], '#e2b886', 'wood', res=1.)
for a in np.arange(6)*math.pi/3+.52: W.cyl((KX+.84*math.cos(a), .8, KZ+.84*math.sin(a)), .035, 1.12, KEM, prof='trim')
N = 24; V_ = [(KX, 2.72, KZ)]+[(KX+r*math.cos(2*math.pi*i/N), y, KZ+r*math.sin(2*math.pi*i/N)) for r, y in ((.58, 2.28), (1.22, 1.96)) for i in range(N)]+[(KX+1.24*math.cos(2*math.pi*i/N), 1.76+(.05 if i % 2 else 0), KZ+1.24*math.sin(2*math.pi*i/N)) for i in range(N)]
for m_, c in enumerate((SAN, KEM)):
    F_ = []
    for i in range(N):
        if (i//2) % 2 != m_: continue
        j = (i+1) % N; F_ += [(0, 1+j, 1+i), (1+i, 1+j, 1+N+j, 1+N+i), (1+N+i, 1+N+j, 1+2*N+j, 1+2*N+i)]
    hai(V_, F_, c, 'roofo')
W.ball((KX, 2.78, KZ), .085, VANG, res=.6); W.clear(KX-1.3, KX+1.3, KZ-1.3, KZ+1.3); W.block(KX, KZ, 1.0)
W.sign('Bến Cảng', (KX, 2.02, KZ+1.30), 1.30, .36, bg='#3c80a6', edge='#fff1d8')
pt(W, KX-.35, KZ+.55, .10, .14, '#f0826c', fl='#ffd85a', y=.86); jug(W, KX+.30, .86, KZ+.60, .8, '#5a9cb4'); W.books(KX+.02, .86, KZ+.66, 3, lying=True); W.add([ell((KX,1.28,KZ-.1), .26,.30,.20)], '#f2e2c4', 'trim', res=.5) if 0 else None; lampL(W, KX, 1.96, KZ+.2, VANG)
# ba nhà thuyền đầu hồi: cửa vòm, trong có thuyền con
def nhathuyen(x, z, w, wh, rh, tg, mai, cua, so):
    W.house(x, z, w, 2.2, wh, rh, 'z', wall=('clapboard', tg), roof=('shingle', mai), oh=.24, ridge=mix_hex(mai, '#5a5480', .25))
    a = [(-.52*w*.62, 0), (-.52*w*.62, wh*.52)]+[(-.52*w*.62*math.cos(t), wh*.52+.52*w*.62*math.sin(t)) for t in np.linspace(.2, math.pi-.2, 9)]+[(.52*w*.62, wh*.52), (.52*w*.62, 0)]; n = len(a)
    W.mesh([(x+p*1.14, q*1.05, z+.035) for p, q in a], [tuple(range(n))], KEM, 'trim', flip_to=(0,0,1)); W.mesh([(x+p, q, z+.05) for p, q in a], [tuple(range(n))], mix_hex(cua, '#4c4a78', .45), 'trim', flip_to=(0,0,1))
    W.add([ell((x, .30, z+.06), w*.25, .17, .12), cap((x-w*.24,.43,z+.13), (x+w*.24,.43,z+.13), .022)], Y(so, mix_hex(so, '#5a5480', .3)), 'prop', res=.6); W.window(x, wh+.40*(rh-wh)*.62, z+.03, .34, .34, arch=True, bars=False)
    lifering(W, x+w*.38, wh*.72, z+.05, .12, SAN)
nhathuyen(-2.05, -4.4, 1.75, 1.75, 2.75, '#fff2dc', '#5a9cb4', '#4a88a6', '#f0826c'); nhathuyen(-4.05, -4.55, 1.75, 1.95, 3.05, '#cfe6e4', '#e88a74', '#458a88', '#f7c257'); nhathuyen(-6.05, -4.4, 1.75, 1.70, 2.65, '#f8d8cc', '#5a9c94', '#b0645c', '#5a9cb4')
# cột cờ hiệu: cờ vuông nhiều màu
CX_, CZ_ = 2.75, -2.55
W.cyl((CX_,0,CZ_), .055, 3.35, KEM, r2=.035, prof='trim'); W.ball((CX_,3.40,CZ_), .07, VANG, res=.6); W.add([cap((CX_-.62,2.35,CZ_),(CX_+.62,2.35,CZ_), .024)], '#c49464', 'wood', res=.5); W.add([cyl((CX_,0,CZ_),(CX_,.16,CZ_), .28,.22)], '#d8d4c8', 'stone', res=.7); W.block(CX_, CZ_, .26)
def coh(x, y, z, a, b, k, w=.34, h=.25):      # một lá cờ hiệu: k 0 chữ thập, 1 hai nửa, 2 ô giữa, 3 chéo
    hai([(x,y,z),(x+w,y-.02,z+.03),(x+w,y-h-.02,z+.03),(x,y-h,z)], [(0,3,2,1)], a); q = lambda u, v, dz: (x+w*u, y-h*v-.02*u, z+.03*u+dz)
    for dz, rv in ((.006, 0), (-.006, 1)):
        R_ = dict([(0, [[(.40,0),(.60,0),(.60,1),(.40,1)], [(0,.36),(1,.36),(1,.64),(0,.64)]]), (1, [[(.5,0),(1,0),(1,1),(.5,1)]]), (2, [[(.28,.28),(.72,.28),(.72,.72),(.28,.72)]]), (3, [[(0,0),(1,0),(1,1)]])])[k]
        for r in R_: W.mesh([q(u, v, dz) for u, v in r], [(0,1,2,3)[:len(r)]], b, 'trim', bake=False, flip_to=(0,0,1 if not rv else -1))
for i, (y, a, b, k) in enumerate(((3.20,'#f08a7c',KEM,0), (2.88,'#7ccbd0',KEM,1), (2.56,'#f9d672','#5a80b0',2))): coh(CX_+.05, y, CZ_, a, b, k)
for i, (y, a, b, k) in enumerate(((2.28,KEM,'#5a9cb4',2), (1.98,'#f7ae72','#fffaf0',3))): coh(CX_+.44, y, CZ_, a, b, k, .30, .22)
for i, (y, a, b, k) in enumerate(((2.28,'#9fd08a',KEM,0), (1.98,KEM,'#f08a7c',1))): coh(CX_-.80, y, CZ_, a, b, k, .30, .22)
W.bunting((CX_, 3.1, CZ_), (KX+.9, 2.15, KZ+.9), n=6, sag=.25); W.bunting((CX_, 3.1, CZ_), (8.75, 1.42, -1.55), n=10, sag=.45); W.cyl((8.75,0,-1.55), .035, 1.45, KEM, prof='trim')
# giàn phơi lưới có phao
GX, GZ = -1.35, -1.75
for s in (-1, 1): W.add([cap((GX+s*.78,0,GZ-.16),(GX+s*.78,1.20,GZ), .030), cap((GX+s*.78,0,GZ+.16),(GX+s*.78,1.20,GZ), .030)], '#c49464', 'wood', res=.5)
W.add([cap((GX-.90,1.18,GZ),(GX+.90,1.18,GZ), .030)], '#c49464', 'wood', res=.5); W.block(GX, GZ, .85, .2)
NU, NV = 12, 7; luoi = [[(GX-.76+1.52*i/NU, 1.16-.86*j/NV-.07*math.sin(math.pi*((i*3)%NU)/NU)*(j/NV), GZ+.045+.05*math.sin(i*1.3+j*.6)*(j/NV)) for j in range(NV+1)] for i in range(NU+1)]
W.add([ong([luoi[min(NU, max(0, i+(j if s > 0 else -j)))][j] for j in range(NV+1) if 0 <= i+(j if s > 0 else -j) <= NU], .0075, 3) for i in range(-NV+1, NU+NV) for s in (-1, 1) if len([j for j in range(NV+1) if 0 <= i+(j if s > 0 else -j) <= NU]) > 2], '#6cb4b0', 'trim', res=.3)
for i in range(0, NU+1, 2): W.ball(tuple(luoi[i][NV]), .045, bk([SAN, VANG, KEM], i//2), res=.4)
# mỏ neo, cuộn dây, thùng, két cá, xe kéo
W.add([cap((-3.15,.10,-1.95),(-3.02,.98,-2.05), .045), tube([(-3.55,.42,-1.9),(-3.42,.16,-1.9),(-3.13,.07,-1.93),(-2.84,.18,-1.95),(-2.72,.44,-1.96)], .050,.030), cap((-3.24,.82,-2.02),(-2.82,.86,-2.04), .028), ring((-3.01,1.06,-2.06), .075,.022,'z')], Y('#8a9cb8', '#5c6d86'), 'prop', res=.7); W.block(-3.13, -1.95, .45, .15)
def cuon(x, z, r=.24, y=.0, n=4, c='#f2dcae'): W.add([ring((x+.01*(k%2), y+.035+.055*k, z), r-.012*k, .034, 'y', n=12) for k in range(n)], lambda P, m: mix('#c8a070', c, ss(m[:,1]*.6+m[:,2]*.4, -.5, .6)), 'prop', res=.3)
cuon(3.55, -1.95); cuon(-4.3, -1.85, .27, n=3, c='#cfe6e4'); cuon(6.9, -1.25, .17, y=.06, n=3)
W.barrel(1.95, -2.15, .22, .50, '#5a9cb4'); W.barrel(1.55, -2.35, .20, .44, '#e0a25c'); brl(W, 1.80, -1.72, .17, .36, '#f0a08c')
def ket(x, z, y=0., s=.40, ca=None, yaw=0):
    W.crate(x, z, s, y=y, col='#e8c48c', yaw=yaw)
    if ca: W.add([ell((x+(k-1.5)*.075, y+s*.88, z+(.05 if k % 2 else -.05)), .060,.030,.085) for k in range(4)], Y(ca, mix_hex(ca, '#5a5480', .3)), 'prop', res=.45)
ket(-5.3, -2.15, ca='#a8c8e0'); ket(-5.78, -2.25, ca='#f4a898'); ket(-5.5, -2.2, y=.36, s=.36, ca='#f9d68a'); W.block(-5.53, -2.2, .48, .24)
W.bench(-7.4, -2.5, 1.3, '#5a9cb4'); W.lamp(-.3, -2.05, 2.1, '#5c86a4'); W.lamp(-8.5, -2.4, 2.1, '#5c86a4')
for x, z in ((3.95,1.75), (3.95,-3.9)):      # cọc bích buộc tàu
    W.add(lathe(curve([(0,.09),(.13,.09),(.095,.14),(.085,.28),(.15,.33),(.13,.40),(0,.42)],3), (x,0,z)), Y('#7c8cac', '#4c5878'), 'prop', res=.7); W.add([ring((x,.20+.035*k,z), .10,.020,'y', n=10) for k in range(2)], '#f2dcae', 'trim', res=.4); W.block(x, z, .16)
for x, z, s in ((-9.6,-3.6,1.1), (-11.3,-4.9,1.2), (1.95,-5.3,1.05), (-12.6,-2.9,1.0)): palm(W, x, z, s)
for x, z, c, f in ((1.95,-4.0,'#4a88a6','#f29eb6'), (-1.0,-3.95,'#e8a878','#ffd85a'), (-3.05,-4.1,'#4a88a6','#f29eb6'), (-5.05,-4.1,'#e8a878','#fff0b0'), (-7.3,-4.0,'#4a88a6','#f8c0d0'), (-8.0,-1.75,'#8ccac4','#ffd85a')): pt(W, x, z, .18, .28, c, fl=f)
W.fence(-8.8, -6.3, 3.6, -6.3, 'rope')
# tàu thuyền neo xa, phao
fishboat(W, 6.9, -8.4, WL, 2.7, '#4a94b0', '#f0826c', 168); fishboat(W, 2.1, -9.6, WL, 2.5, '#5aa898', '#f7c257', 12); fishboat(W, -3.4, -10.4, WL, 2.6, '#8a8cc4', '#f0a08c', 176); sailship(W, 11.5, -33, WL, 1.5, hull='#4a8c9c'); sailship(W, -9, -34, WL, 1.7, hull='#5a7cb0')
W.zone('all', 0); W.deck(XA+.85, XB, .02, 1.25, WL); W.deck(XA+.85, AA+8.8, -.12, .03, .06); W.deck(BB-6.4, XB, -.12, .03, .06)      # lối thuyền đi: bộ tìm đường coi là chỗ đứng được
# ═════ biển giữa a và b: đảo nhỏ xa, đá có chim
W.zone('all', 0)
def dao(x, z, s, h, c1, c0, n=3, coi=0):      # đảo xa: vài gò thoai thoải, chân cát, càng xa càng nhạt
    r = random.Random(int(x*7+z)); pr = [ell((x+(k-(n-1)/2)*1.35*s+r.uniform(-.2,.2)*s, WL-.25*h, z+r.uniform(-.4,.4)*s), (1.35-.2*abs(k-1))*s, h*(1.25-.35*abs(k-(n-1)/2)), .9*s) for k in range(n)]
    W.add(pr, lambda P, m: mix(mix('#f0e2bc', c0, ss(P[:,1], WL+.06*h, WL+.20*h)), c1, ss(P[:,1]/h+m[:,1]*.4, .25, 1.1)), 'foliage', res=.62); W.add([ell((x, WL-.02, z+.1*s), 2.9*s, .05*s, 1.25*s)], '#f6ecd0', 'foliage', res=.5)
    for k in range(coi): q = x+r.uniform(-1.6, 1.6)*s; W.add([cap((q, h*.5, z+.3*s), (q+.10*s, h*.5+.85*s, z+.3*s), .045*s,.03*s)]+[cap((q+.10*s,h*.5+.85*s,z+.3*s), (q+.10*s+math.cos(a)*.42*s, h*.5+(.80+.18*math.sin(a*2))*s, z+.3*s+math.sin(a)*.3*s), .05*s,.012*s) for a in np.arange(6)*math.pi/3], lambda P, m: mix('#a8846c', '#7cc08c', ss(P[:,1], h*.5+.70*s, h*.5+.80*s)), 'foliage', res=.35)
for x, z, k, h, c1, c0, n, co in ((-10.5,-25,1.9,1.9,'#b4dcae','#84c0a0',3,3), (-2.0,-34,2.7,3.2,'#b8dcd0','#98c8cc',3,0), (-20,-38,3.0,3.0,'#bcdcd8','#a4ccd6',3,0), (8.5,-37,2.6,2.6,'#bcdcd8','#a4ccd6',2,0), (22.5,-32,2.4,2.8,'#b8dcd0','#98c8cc',3,0), (34,-36,3.2,3.6,'#bcdcd8','#a4ccd6',3,0), (-33,-30,2.6,2.7,'#b8dcd0','#98c8cc',3,0)): dao(x, z, k, h, c1, c0, n, co)
sailship(W, -4.6, -21, WL, .95, hull='#5a80a8', yaw=8); sailship(W, 17, -25, WL, 1.0, hull='#5a80a8', yaw=172)
W.add([ell((-3.2,WL+.02,-6.2), .62,.34,.40), ell((-2.65,WL,-6.0), .40,.22,.30), ell((-3.65,WL-.03,-6.05), .34,.18,.26)], lambda P, n: mix('#8c9cb8', '#dcd8d0', ss(n[:,1]+nz3(P,3)*.4, -.4, .6)), 'stone', res=.8)
# ═════ b · đảo, Xưởng Tí Hon
W.zone('b')
cau(-6.5, -3.55)
for x0, x1, t, c in ((-3.6, -3.05, 'deck', '#fff6ea'), (3.15, 11.0, 'paving', '#fbf4e6')): W.paving(x0, x1, .0, 1.14, t, c, y=.018)
W.paving(-3.62, -3.05, -1.55, .0, 'deck', '#fff6ea', y=.018)
# sàn: viền gỗ và ô vuông .74 m, cột x -1.36 -.62 .12 .86, hàng z .42 -.32 -1.06 -1.80
RX0, RX1, RZ0, RZ1, FY = -3.05, 3.15, -3.05, 1.12, .05
W.box(((RX0+RX1)/2, .0, (RZ0+RZ1)/2), (RX1-RX0, .09, RZ1-RZ0), '#d8ab78', 'wood'); W.paving(RX0+.03, RX1-.03, RZ0+.02, RZ1-.03, 'clapboard', '#c4dbe0', y=FY); W.deck(RX0, RX1, RZ0, RZ1, FY+.008)
CE = .74; X0, Z0 = -1.36-CE/2, .42+CE/2
W.mesh([(X0-.05,FY+.003,Z0+.05),(X0+4*CE+.05,FY+.003,Z0+.05),(X0+4*CE+.05,FY+.003,Z0-4*CE-.05),(X0-.05,FY+.003,Z0-4*CE-.05)], [(0,1,2,3)], '#7cb4bc', 'stone', flip_to=(0,1,0))
for m_, c in enumerate(('#fffaf0', '#d6ebe6')):
    V_ = []; F_ = []
    for i in range(4):
        for j in range(4):
            if (i+j) % 2 != m_: continue
            b_ = len(V_); a, b = X0+i*CE+.014, Z0-j*CE-.014; s = CE-.028; V_ += [(a,FY+.007,b),(a+s,FY+.007,b),(a+s,FY+.007,b-s),(a,FY+.007,b-s)]; F_.append((b_,b_+1,b_+2,b_+3))
    W.mesh(V_, F_, c, 'stone', flip_to=(0,1,0))
# vách sau bằng ván sơn bạc hà, chân vách kem; cửa sổ tròn nhìn ra biển
BZ = RZ0+.06
W.box((.05, 1.12, BZ), (6.1, 2.15, .09), '#e4f2ec', 'architecture', 'clapboard'); W.box((.05,.22,BZ+.06), (6.1,.36,.05), '#8ccac4', 'trim'); W.box((.05,.42,BZ+.065), (6.1,.05,.06), KEM, 'trim'); W.block(.05, BZ, 3.06, .10)
def cuaso(x, y, r):
    W.add([cyl((x,y,BZ+.05),(x,y,BZ+.10), r+.085, n=26)], '#c49464', 'wood', res=.8); W.add([cyl((x,y,BZ+.06),(x,y,BZ+.112), r, n=26)], lambda P, n: mix('#7cc4cc', '#d8eff2', ss(P[:,1]-y, -.05, .05)), 'trim', res=.8); W.add([cap((x-r,y,BZ+.125),(x+r,y,BZ+.125), .018), cap((x,y-r,BZ+.125),(x,y+r,BZ+.125), .018)], KEM, 'trim', res=.4)
cuaso(-2.55, 1.42, .25); cuaso(1.05, 1.50, .30)
# cột, xà, mái là vỏ thuyền úp: sống thuyền trên nóc, mũi cong về bên phải
for x in (RX0+.08, RX1-.10):
    for z, h in ((.02, 2.30), (RZ0+.10, 2.30)): W.cyl((x,0,z), .070, h, '#fff2dc', prof='trim'); W.block(x, z, .11); W.add([ring((x,.30+.035*k,z), .078,.018,'y', n=7) for k in range(2)], '#f2dcae', 'trim', res=.4)
MZ, MW = -1.52, 1.72
def vo(u): w = MW*(1-max(0., (u-.48)/.52)**2.3)**.60*(.86+.14*min(1, u*3.0))+.012; return -3.55+7.75*u, w, 2.30+.10*(1-u)**2+.42*max(0., u-.66)**1.5*2.2, 1.02*(.90+.10*min(1, u*3))*(1-.22*max(0., (u-.62)/.38)**1.6)
NU_, NT = 29, 19; A_ = np.linspace(0, math.pi, NT); V_ = []
for i in range(NU_):
    x, w, y0, h = vo(i/(NU_-1))
    for a in A_: V_.append((x+(.28*math.sin(a) if i == NU_-1 else 0), y0+h*math.sin(a)**.80, MZ+w*(math.copysign(abs(math.cos(a))**.72, math.cos(a)))))
SOC = ['#f0937c','#fff2dc','#6cb4c4','#5aa4b8','#6cb4c4','#5aa4b8','#6cb4c4','#5aa4b8','#6cb4c4']      # từ mép lên nóc
for k in range(NT-1):
    q = min(k, NT-2-k); c = SOC[min(q, 8)]; W.mesh(V_, [(i*NT+k, (i+1)*NT+k, (i+1)*NT+k+1, i*NT+k+1) for i in range(NU_-1)], c, 'roofo', bake=False, smooth_=True, flip_to=None)
VT = [(x-.02, y-.05 if 0 < (q % NT) < NT-1 else y, MZ+(z-MZ)*.965) for q, (x, y, z) in enumerate(V_)]; W.mesh(VT, [(i*NT+k+1, (i+1)*NT+k+1, (i+1)*NT+k, i*NT+k) for i in range(NU_-1) for k in range(NT-1)], '#ecd0a4', 'roofo', bake=False, smooth_=True)
d0 = V_[:NT]; W.mesh(d0+[(d0[0][0], 2.38, MZ)], [(i, i+1, NT) for i in range(NT-1)], '#f0937c', 'trim', bake=False, flip_to=(-1,0,0))
top = [(V_[i*NT+NT//2][0], V_[i*NT+NT//2][1]+.03, MZ) for i in range(NU_)]; W.add([ong(top+[(4.44, 3.10, MZ), (4.62, 3.42, MZ)], .070, 7)], Y('#fff2dc', '#d0a888'), 'trim'); W.ball((4.66, 3.48, MZ), .10, VANG, res=.6)
for s in (0, NT-1): W.add([ong([V_[i*NT+s] for i in range(NU_)], .060, 7)], Y('#fff2dc', '#c8a080'), 'trim')
# chân vịt và bánh lái cũ ở đuôi vỏ thuyền, ống khói nhỏ, ô cửa tròn trên mái
W.add([ell((-3.72, 2.95+.20*math.sin(a), MZ+.20*math.cos(a)), .030,.13,.085, (math.degrees(a)+20,0,0)) for a in np.arange(3)*2*math.pi/3]+[ell((-3.74,2.95,MZ), .075,.060,.060)], VANG, 'trim', res=.6)
for u in (.12, .27, .72):
    x, w, y0, h = vo(u); z, y = MZ+w*.74, y0+h*.62; W.add([cyl((x,y-.03,z-.06),(x,y+.07,z+.11), .215, n=20)], KEM, 'trim', res=.7); W.add([cyl((x,y-.02,z-.05),(x,y+.083,z+.130), .150, n=20)], '#ffeaa0', 'glow', res=.7, bake=False)
W.cyl((-1.9, 3.1, MZ-.45), .13, .85, '#f0937c', prof='trim', res=.8); W.cyl((-1.9, 3.9, MZ-.45), .17, .10, KEM, prof='trim', res=.8)
W.sign('Xưởng Tí Hon', (.42, 2.86, .17), 2.15, .42, bg='#e8705c', edge='#fff1d8')
# đồ trong xưởng: kệ, bảng treo dụng cụ, bàn thợ, robot nhỏ, lò xo, hộp ốc vít
W.shelf(2.35, BZ+.24, 1.15, 1.55, .30, 4, fill='mix', col='#d8ab78'); W.block(2.35, BZ+.24, .60, .2)
TX, TZ = 2.62, -1.35      # bàn thợ dọc bên phải
W.box((TX, .56, TZ), (.72,.07,1.55), '#8ccac4', 'wood'); [W.box((TX+a*.28,.28,TZ+b*.68), (.08,.52,.08), '#4a88a6', 'wood') for a in (-1,1) for b in (-1,1)]; W.box((TX,.20,TZ), (.62,.04,1.35), '#c49464', 'wood'); W.block(TX, TZ, .38, .80)
def robocon(x, y, z, s, c, c2):      # robot đồ chơi
    W.add([box((x,y+.10*s,z), .07*s,.075*s,.055*s,.015*s), cap((x-.10*s,y+.12*s,z),(x-.13*s,y+.05*s,z), .018*s), cap((x+.10*s,y+.12*s,z),(x+.13*s,y+.05*s,z), .018*s)], c, 'prop', res=.5); W.add([box((x,y+.235*s,z), .085*s,.055*s,.06*s,.018*s), cap((x,y+.29*s,z),(x,y+.34*s,z), .006*s), ell((x,y+.35*s,z), .018*s)], c2, 'prop', res=.5); W.add([ell((x+q*.034*s,y+.24*s,z+.060*s), .018*s,.020*s,.010*s) for q in (-1,1)], '#3a3450', 'prop', res=.35); W.add([ell((x+q*.035*s,y+.015*s,z+.01*s), .030*s,.020*s,.042*s) for q in (-1,1)], '#5c6d86', 'prop', res=.4)
robocon(TX-.05, .595, TZ-.50, 1.05, '#f0937c', '#fff2dc'); robocon(TX+.12, .595, TZ-.08, .85, '#7ccbd0', '#f9d672'); robocon(2.15, 1.72, BZ+.24, .8, '#9fd08a', '#fff2dc')
W.add([box((TX-.02,.66,TZ+.42), .13,.05,.07,.01), cap((TX-.02,.71,TZ+.36),(TX-.02,.71,TZ+.55), .014), box((TX-.02,.73,TZ+.32), .12,.035,.02,.008)], '#5a80a8', 'prop', res=.5)
for k, (z, c) in enumerate(((TZ-.45,SAN), (TZ-.05,VANG), (TZ+.35,'#5a9cb4'))): W.box((TX-.05, .29, z), (.40,.15,.28), c, 'prop')
W.box((-1.0-.0+2.95-2.1, 1.42, BZ+.06), (.01,.01,.01), KEM, 'trim')
PX, PY = .02, 1.50      # bảng treo dụng cụ (sau bảng lệnh, thấy phía trên bên phải)
def dungcu(x, y):
    z = BZ+.09; W.box((x, y, BZ+.055), (.78,.72,.03), '#f6d8a4', 'trim')
    W.add([cap((x-.26,y+.24,z+.02),(x-.26,y-.12,z+.02), .017)], '#c49464', 'wood', res=.4); W.add([box((x-.26,y+.24,z+.03), .075,.032,.028,.008)], '#6a7c9c', 'prop', res=.4)
    W.add([cap((x-.05,y+.10,z+.02),(x-.05,y-.20,z+.02), .016), ring((x-.05,y+.17,z+.02), .050,.018,'z', n=10)], '#5a9cb4', 'prop', res=.45); W.add([cap((x+.14,y+.24,z+.02),(x+.14,y+.04,z+.02), .024)], SAN, 'prop', res=.4); W.add([cap((x+.14,y+.04,z+.02),(x+.14,y-.20,z+.02), .010)], '#8a9cb8', 'prop', res=.4); W.add([extr(gear(.085,.066,8), .03, (x+.28,y-.14,z+.02))], VANG, 'prop', res=.4)
W.add([ring((-2.72+.0, .05+.05*k, -2.45), .13-.004*k, .020, 'y', n=10) for k in range(5)], '#8a9cb8', 'prop', res=.3)      # lò xo to
W.barrel(2.72, -.22, .20, .44, '#5a9cb4'); W.add([cap((2.72+dx,.42,-.22+dz),(2.72+dx*1.9,.78+.06*k,-.22+dz*1.7), .020) for k,(dx,dz) in enumerate(((-.06,.02),(.05,.05),(.0,-.06)))], '#c49464', 'wood', res=.4)
for x, c in ((-1.95,'#f0937c'), (.55,'#f9d672'), (2.2,'#7ccbd0')): lampL(W, x, 2.30, -1.35, c, drop=.28)
W.bunting((RX0+.1, 2.28, .04), (-.95, 2.30, .10), n=5, sag=.12); W.bunting((1.05, 2.30, .10), (RX1-.1, 2.28, .04), n=5, sag=.12)
# bục gỗ cho Bé Sao, kệ sao, biển hướng
W.box((-.16, .30, -2.42), (.50,.50,.46), '#8ccac4', 'prop'); W.box((-.16,.575,-2.42), (.56,.045,.52), '#fff2dc', 'trim'); W.deck(-.43, .11, -2.67, -2.17, .60)
KSX, KSZ = .30, -1.06      # kệ ngôi sao: bên phải ô thứ hai
W.box((KSX,.045+.05,KSZ), (.56,.05,.44), '#c49464', 'wood'); W.box((KSX,.60,KSZ), (.60,.05,.48), '#e2b886', 'wood'); W.box((KSX,.34,KSZ), (.52,.04,.40), '#e2b886', 'wood')
for a in (-1, 1): W.box((KSX+a*.255,.33,KSZ), (.045,.55,.42), '#8ccac4', 'trim')
W.block(KSX, KSZ, .30, .24); W.books(KSX-.05, .365, KSZ+.04, 4); brl(W, KSX-.10, KSZ+.02, .0001, .0001) if 0 else None; W.mark('kesao', KSX-.06, .625, KSZ+.02)
W.sign('Bắc', (-.62, 2.0, BZ+.14), .58, .30, bg='#4a88a6', edge='#fff1d8'); W.sign('Đông', (1.95, 1.0, -1.06), .62, .30, bg='#4a88a6', edge='#fff1d8', post=True); W.block(1.95, -1.10, .10)
# sân ngoài
for x, z, s in ((-4.6,-4.6,1.1), (-6.0,-5.4,1.15), (4.4,-5.5,1.15), (6.6,-5.9,1.05)): palm(W, x, z, s)
GXX, GZZ = 5.05, -3.35      # cối gió nhỏ (cánh là đồ vật)
W.add([cyl((GXX,0,GZZ),(GXX,2.35,GZZ), .52,.30, n=20)], lambda P, n: mix('#fff2dc', '#f0b09c', (np.sin(P[:,1]*8.4) > .55)*1.), 'architecture', res=1.); W.add([ell((GXX,2.38,GZZ), .36,.34,.36)], '#5a9cb4', 'trim', res=.8); W.add([cap((GXX,2.42,GZZ+.2),(GXX,2.42,GZZ+.52), .045)], '#8e6656', 'wood', res=.5); W.block(GXX, GZZ, .55); W.clear(GXX-.6, GXX+.6, GZZ-.6, GZZ+.6); W.door(GXX, GZZ+.50, .42, .85, '#e8705c', arch=True); W.mark('truccoi', GXX, 2.42, GZZ+.56)
for x, z, r_, c in ((3.9,-1.9,.34,'#7ccbd0'), (4.35,-1.7,.24,'#f9c862')): W.add([extr(gear(r_, r_*.82, 12), .09, (x, r_*.92, z), (-8,0,10))], Y(c, mix_hex(c, '#5a5480', .3)), 'prop', res=.7); W.add([cyl((x,r_*.92,z+.03),(x,r_*.92,z+.075), r_*.3)], KEM, 'prop', res=.5); W.block(x, z, r_, .1)
ket(-3.75, -2.75, s=.42); ket(-3.35, -3.0, s=.34); brl(W, 3.7, -3.0, .22, .46, '#e0a25c')
for x, z, s, fl in ((-4.2,-3.3,.42,'#f8c0d0'), (3.9,-3.8,.44,'#fff0b0'), (6.3,-3.2,.44,'#f8c0d0'), (7.6,-2.3,.36,'#ffd98a'), (-5.0,-2.6,.36,'#fff0b0'), (6.0,-2.0,.30,'#f8c0d0'), (-3.2,-4.1,.5,'#f8c0d0'), (1.0,-4.2,.5,None)): shr(W, x, z, s, fl=fl)
for x, z, c, f in ((3.55,-.35,'#4a88a6','#ffd85a'), (-3.35,-.45-1.4,'#e8a878','#f29eb6')): pt(W, x, z, .17, .27, c, fl=f)
W.add([cap((-3.42,0,-1.30+.0),(-3.42,1.02,-1.30), .040), cap((-3.42,.92,-1.30),(-3.24,.99,-1.18), .022)], '#c49464', 'wood', res=.5) if 0 else None
W.cyl((-3.95, .0, -1.66), .050, 1.12, '#c49464', prof='wood'); W.add([cap((-3.95,.92,-1.62),(-3.95,.97,-1.46), .024)], '#c49464', 'wood', res=.5); W.ball((-3.95,1.15,-1.66), .065, VANG, res=.5); W.mark('moctreo', -3.95, .80, -1.44)
dacum(W, -5.3, -3.6, .6, '#e2dcd0', 4); dacum(W, -2.0, -5.6, .6, '#e2dcd0', 4); dacum(W, 2.9, -6.2, .6, '#e2dcd0', 4)
for x, z in ((-3.9,1.55), (-4.15,-2.1)): saobien(W, x, z, .10, '#ff9a6c')
for x, z in ((-4.3,1.25), (-4.55,-2.4)): vooc(W, x, z, .085)
# ═════ c · Mũi Hải Đăng
W.zone('c')
PX_, PZ_ = .2, -.75; n = 40      # sân đá tròn
for q0, q1, c, y in ((0, .55, '#f7d9a0', .026), (.55, .62, '#5a9cb4', .026), (.62, 2.05, '#f6efe2', .024), (2.05, 2.16, '#7cb4bc', .026), (2.16, 2.75, '#e6dcc8', .022)):
    V_ = []; F_ = []
    for k in range(n): a0, a1 = 2*math.pi*k/n, 2*math.pi*(k+1)/n; b_ = len(V_); V_ += [(PX_+q*1.25*math.cos(a), y, PZ_+q*.82*math.sin(a)) for q, a in ((q0,a0),(q1,a0),(q1,a1),(q0,a1))]; F_.append((b_,b_+1,b_+2,b_+3))
    W.mesh(V_, F_, c, 'stone', flip_to=(0,1,0), smooth_=True)
for k in range(8): a = k*math.pi/4; W.mesh([(PX_+.66*1.25*math.cos(a-.09), .030, PZ_+.66*.82*math.sin(a-.09)), (PX_+(1.85 if k % 2 == 0 else 1.2)*1.25*math.cos(a), .030, PZ_+(1.85 if k % 2 == 0 else 1.2)*.82*math.sin(a)), (PX_+.66*1.25*math.cos(a+.09), .030, PZ_+.66*.82*math.sin(a+.09))], [(0,1,2)], '#f0937c' if k % 2 == 0 else '#7cb4bc', 'stone', flip_to=(0,1,0))
W.clear(PX_-3.5, PX_+3.5, PZ_-2.3, PZ_+2.3); W.paving(-6.0, -3.0, .05, 1.10, 'paving', '#fbf4e6', y=.018)
# hải đăng cao, dải xoắn san hô, ban công, chụp xanh
HX, HZ = 2.15, -4.75; HH = 3.0
def rh(y): return .98-.46*(y/HH)**.85
def soan(P, m):
    a = np.arctan2(P[:,2]-HZ, P[:,0]-HX); k = np.sin(a+P[:,1]*2.35); return mix(mix('#fff6e6', '#dcd0d8', ss(-m[:,0], .2, 1)), '#f08a78', ss(k, .50, .60))
V_ = []; F_ = []; NA, NY = 32, 30
for j in range(NY+1):
    y = HH*j/NY
    for i in range(NA): a = 2*math.pi*i/NA; V_.append((HX+rh(y)*math.cos(a), y, HZ+rh(y)*math.sin(a)))
F_ = [(j*NA+i, (j+1)*NA+i, (j+1)*NA+(i+1)%NA, j*NA+(i+1)%NA) for j in range(NY) for i in range(NA)]; W.mesh(V_, F_, lambda P, m: soan(P-np.array([0,0,0]), m), 'architecture', smooth_=True, bake=False)
W.add([cyl((HX,0,HZ),(HX,.34,HZ), 1.22,1.08, n=28)], '#d8d4c8', 'stone', res=1.); W.add([cyl((HX,HH,HZ),(HX,HH+.10,HZ), .78,.78, n=28)], KEM, 'trim', res=1.); W.add([ring((HX,HH+.40,HZ), .74,.022,'y', n=28)], '#5a80a8', 'trim', res=.6)
for a in np.arange(14)*2*math.pi/14: W.cyl((HX+.74*math.cos(a),HH+.08,HZ+.74*math.sin(a)), .014, .32, '#5a80a8', prof='trim', res=.35)
W.add([cyl((HX,HH+.10,HZ),(HX,HH+.62,HZ), .33,.33, n=20)], '#ffeaa0', 'glow', res=.8, bake=False)
for a in np.arange(8)*math.pi/4: W.cyl((HX+.345*math.cos(a),HH+.10,HZ+.345*math.sin(a)), .018, .54, KEM, prof='trim', res=.35)
W.add([cyl((HX,HH+.62,HZ),(HX,HH+1.02,HZ), .50,.06, n=24)], '#4a98a8', 'trim', res=.9); W.ball((HX,HH+1.07,HZ), .075, VANG, res=.6); W.mark('denbien', HX, HH+.36, HZ)
W.door(HX, HZ+1.00, .55, 1.05, '#3c80a6', arch=True, y=.10); W.add([cyl((HX,0,HZ+1.25),(HX,.10,HZ+1.25), .48,.42)], '#e6dcc8', 'stone', res=.7)
for y, a in ((1.62, 1.35), (2.35, 1.85)): r = rh(y); W.add([ell((HX+(r)*math.cos(a), y, HZ+(r)*math.sin(a)), .15,.20,.07, (0,90-math.degrees(a),0))], KEM, 'trim', res=.6); W.add([ell((HX+(r+.03)*math.cos(a), y, HZ+(r+.03)*math.sin(a)), .10,.15,.06, (0,90-math.degrees(a),0))], '#ffeaa0', 'glow', res=.6, bake=False)
W.block(HX, HZ, 1.15); W.clear(HX-1.4, HX+1.4, HZ-1.4, HZ+1.6)
# nhà người gác đèn: thấp, mái cỏ tròn
NX, NZ = -2.55, -4.5
W.add([ell((NX,.0,NZ), 1.35,1.45,1.05)], lambda P, m: mix('#5aa868', '#b8dc80', ss(m[:,1]+nz3(P,3)*.3, -.1, .9)), 'foliage', res=1.); W.add([ell((NX,.52,NZ+.80), .72,.66,.42)], '#fff2dc', 'trim', res=.9); W.door(NX, NZ+1.21, .46, .88, '#e8705c', arch=True); W.block(NX, NZ, 1.35, 1.1); W.clear(NX-1.4, NX+1.4, NZ-1.1, NZ+1.5)
for s in (-1, 1): W.add([cyl((NX+s*.50,.62,NZ+1.10),(NX+s*.50,.62,NZ+1.16), .12, n=16)], '#ffeaa0', 'glow', res=.6, bake=False); W.add([ring((NX+s*.50,.62,NZ+1.16), .13,.022,'z', n=16)], KEM, 'trim', res=.5)
W.cyl((NX+.62,1.05,NZ-.1), .10, .62, '#f0937c', prof='trim', res=.7); bloom(W, [(NX-.8,.95,NZ+.62), (NX-.45,1.25,NZ+.45), (NX+.35,1.28,NZ+.45), (NX+.85,.90,NZ+.60), (NX,1.42,NZ+.2)], .07, '#f8c0d0')
# lan can dây quanh mỏm đá, ghế, ống nhòm, chuông, đèn
W.fence(-3.6, -2.85, 1.0, -2.95, 'rope'); W.fence(1.1, -2.95, 4.4, -2.55, 'rope')
W.bench(-1.75, -2.25, 1.25, '#5a9cb4')
OX, OZ = 3.15, -1.75; W.add([cap((OX,.62,OZ),(OX+.20*math.cos(a),0,OZ+.20*math.sin(a)), .020) for a in np.arange(3)*2*math.pi/3+.5], '#c49464', 'wood', res=.5); W.add([cap((OX-.16,.72,OZ+.06),(OX+.22,.90,OZ-.10), .062,.082)], '#5a80a8', 'prop', res=.7); W.add([cap((OX+.20,.89,OZ-.09),(OX+.25,.915,OZ-.112), .092)], VANG, 'prop', res=.6); W.block(OX, OZ, .24)
UX, UZ = -3.05, -1.35      # chuông trên giá
W.add([cap((UX-.32,0,UZ),(UX-.28,1.22,UZ), .035), cap((UX+.32,0,UZ),(UX+.28,1.22,UZ), .035), cap((UX-.40,1.22,UZ),(UX+.40,1.22,UZ), .040)], '#c49464', 'wood', res=.5); W.add(lathe(curve([(0,1.16),(.06,1.15),(.10,1.02),(.13,.86),(.17,.80),(.15,.80),(0,.84)],3), (UX,0,UZ)), Y('#ffd06a', '#c08a3c'), 'prop', res=.7); W.ball((UX,.79,UZ), .035, '#8e6656', res=.4); W.block(UX, UZ, .40, .10)
W.sign('Mũi Hải Đăng', (-.55, 1.52, -2.72), 1.62, .36, bg='#3c80a6', edge='#fff1d8', post=True); W.block(-.55, -2.74, .12)
W.lamp(-4.35, -1.9, 2.1, '#5c86a4'); W.lamp(4.45, -1.5, 2.1, '#5c86a4')
BX_, BZ_ = .10, -.62      # bệ đá tròn đặt ngọn hải đăng tí hon
W.add(lathe(curve([(0,0),(.27,0),(.25,.06),(.17,.12),(.16,.34),(.27,.41),(.30,.45),(.29,.49),(0,.49)],3), (BX_,0,BZ_)), Y('#f3ece0', '#a4acc0'), 'stone', res=.8); W.block(BX_, BZ_, .28); W.mark('beda', BX_, .49, BZ_)
for x, z, s, c in ((-5.0,-3.4,.7,'#dcd8d8'), (-.9,-5.9,.9,'#d4d4dc'), (4.6,-3.9,.95,'#dcd8d8'), (5.9,-2.0,.85,'#d4d4dc'), (6.3,.6,.6,'#dcd8d8'), (4.9,-6.0,.9,'#d4d4dc')): dacum(W, x, z, s, c, 4)
for x, z, s, fl in ((-4.4,-4.6,.46,'#f8c0d0'), (-.6,-4.2,.42,'#fff0b0'), (.6,-3.6,.36,'#f8c0d0'), (3.95,-3.35,.40,'#d8b8f0'), (-3.75,-3.35,.36,'#d8b8f0'), (5.2,-1.0,.34,'#f8c0d0'), (-5.3,-2.0,.40,'#fff0b0'), (5.0,-2.9,.40,'#f8c0d0')): shr(W, x, z, s, fl=fl)
for x, z, c, f in ((-.95,-2.35,'#4a88a6','#f29eb6'), (1.15,-3.35,'#e8a878','#ffd85a'), (3.3,-3.3,'#4a88a6','#f8c0d0')): pt(W, x, z, .17, .27, c, fl=f)
fishboat(W, -1.6, -10.5, WL, 2.5, '#4a94b0', '#f7c257', 10)
# ═════
W.zone('all', 0)
for x, z, s in ((BB+6.4,-4.6,1.1), (BB+7.9,-5.6,1.15), (CC+9.4,-4.5,1.1), (-34.0,-3.6,1.1)): palm(W, x, z, s)
for x, z, s, fl in ((BB+5.0,-2.4,.4,'#f8c0d0'), (BB+7.0,-2.2,.46,'#ffd98a'), (BB+8.2,-3.3,.5,'#f8c0d0'), (BB+6.1,-3.5,.5,None)): shr(W, x, z, s, fl=fl)
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
