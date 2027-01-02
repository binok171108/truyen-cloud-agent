# Chương 8 · Đường hầm dưới biển.  a: bờ biển, tháp vỏ ốc, trạm của Đậu, miệng hầm hình sóng (x -15, cao 3,2) · b: hầm kính dưới đáy (x 0) · c: cuối hầm gần mặt nước và Vòm Ngắm (x 13)
import sys, os; sys.path.insert(0, '/home/user/book/tools/blender'); sys.path.insert(0, '/home/user/book/ch08/src')
from worldlib import *
from lite import *
from wild import *
import wild
from hinh import *
KEM, SAN, VANG, LAM, NGOC, HONG = '#fffaf0', '#f0826c', '#f7c257', '#4a88a6', '#458a88', '#f29eb6'
def nen(x, z, y):
    k = float(ss(x, -11.2, -9.9)); bo = y+HB
    if k <= 0: return bo
    hx = H(x); u = float(ss(-z, 3.6, 8.5)); n = noise2(x, z, .55, 3)
    bien = hx+u*(.75+.42*n+.5*float(ss(-z, 9, 16)))-.34*float(ss(z, 1.5, 3.2)); bien = min(bien, max(hx, 2.35))
    return bo*(1-k)+bien*k
class Wd(World):      # khu a nằm trên bờ cao: mọi món đặt như mặt đất là 0, tự nâng lên
    y0 = 0.
    def zone(s, z, x=0.): s.y0 = HB if z == 'a' else 0.; return super().zone(z, x)
    def _place(s, ob, at, yaw=0, scale=1.): return super()._place(ob, (at[0], at[1]+s.y0, at[2]), yaw, scale)
    def mesh(s, verts, faces, col, *a, **k): y = s.y0; return super().mesh([(v[0], v[1]+y, v[2]) for v in verts], faces, col, *a, **k)
    def deck(s, a, b, c, d, y): super().deck(a, b, c, d, y+s.y0)
    def mark(s, n, x, y, z): super().mark(n, x, y+s.y0, z)
    def h(s, x, z): return super().h(x, z)-s.y0
    def tree(s, *a, **k): i = len(s.trees); super().tree(*a, **k); s.trees[i:] = [(t[0], t[1]+s.y0, *t[2:]) for t in s.trees[i:]]
W = Wd('/home/user/book/ch08', zones=dict(a=-15, b=0, c=13), theme='coast', seed=81, path='sand', ground=nen, margin=13, theme_over=dict(ground=['#eedcae', '#f8eac4', '#dcc898'], density=.20, hill=.3, flowers=dict(pink=.9, daisy=.7, butter=.6), edge='#f2e2b8'))
track(W); small(W, 1.0); W.y0 = 0.
W.zone('all', 0); W.water(-9.9, 70, -48, ZC-RZ-1.53, y=MN, shore=.5); W.water(-9.9, 70, ZC+RZ+1.53, 13, y=MN, shore=.5); W.water(-2.9, 70, ZC-.03, ZC+.03, y=MN, shore=.5);      # chừa lòng hầm cho khô (mặt nước tự nới thêm 1,5 m mỗi phía)
W.water(-70, -9.9, -48, -8.6, y=MN, shore=1.3)
W.zone('b', 0); W.sea(-10.1, 60, sand=('#ecd8cc', '#f8e8dc', '#cfc2c0')); W.zone('b')
_k0 = W._keep; TIET = dict(a=.54, b=.46, c=.46, all=.60); DAY = [False]
def giam(ob, prof):      # món nặn dày lưới mà đứng nhỏ trong khung: rút bớt tam giác, giữ dáng và màu
    me = ob.data; t = sum(len(q.vertices)-2 for q in me.polygons)
    if prof not in ('prop', 'roof', 'wood', 'foliage', 'stone') or t < 90 or DAY[0]: return
    bpy.ops.object.select_all(action='DESELECT'); m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = TIET.get(W.zn, .6); m.use_collapse_triangulate = True; dg = bpy.context.evaluated_depsgraph_get(); n = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); ob.modifiers.clear(); ob.data = n
def _keep(ob, prof, tex, bake=True, zone=None):
    if not tex: giam(ob, prof)
    return _k0(ob, prof, tex, bake, zone)
W._keep = _keep
def ong(pts, r, m=6, rs=None):      # ống liền theo đường gấp khúc, hai đầu bịt kín; rs: bán kính từng điểm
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
def bk(cols, i): return cols[i % len(cols)]
# ═════ hầm kính: sàn lát gạch, gờ, gân vòm (tính theo x thế giới)
W.zone('all', 0)
def cung(x, a, k=1.): return (x, H(x)+.03+math.sin(a)*RY*k, ZC+math.cos(a)*RZ*k)      # a = 0 phía máy quay, pi phía sau
def san(z0, z1, x0, x1, col, dy, dx=.3, prof='stone', tex=None):
    xs = np.linspace(x0, x1, max(2, int(round((x1-x0)/dx))+1)); V_ = [(float(x), H(x)+dy, z) for x in xs for z in (z0, z1)]
    return W.mesh(V_, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(xs)-1)], col, prof, tex, flip_to=(0,1,0), smooth_=True)
XH0, XH1 = -10.9, 11.25
NO = 6; XO = np.linspace(XH0, XH1, 45)
for mau_, c in enumerate(('#f8f1df', '#cfe8e6')):
    V_ = []; F_ = []
    for i in range(len(XO)-1):
        for j in range(NO):
            if (i+j) % 2 != mau_: continue
            z0, z1 = ZC-RZ+.02+(2*RZ-.04)*j/NO, ZC-RZ+.02+(2*RZ-.04)*(j+1)/NO; b = len(V_); V_ += [(float(XO[i]), H(XO[i])+.035, z1), (float(XO[i+1]), H(XO[i+1])+.035, z1), (float(XO[i+1]), H(XO[i+1])+.035, z0), (float(XO[i]), H(XO[i])+.035, z0)]; F_.append((b, b+1, b+2, b+3))
    W.mesh(V_, F_, c, 'stone', flip_to=(0,1,0), smooth_=True)
for z0, z1, c in ((ZC-.05-.56, ZC-.05-.50, '#7cc4c8'), (ZC-.05+.50, ZC-.05+.56, '#7cc4c8')): san(z0, z1, XH0, XH1, c, .044, prof='trim')
for x in np.arange(XH0+.3, XH1-.3, .9): san(ZC-.085, ZC-.015, x, x+.42, '#f7c257', .046, .21, 'trim')
for x in (-7.2, -3.6, 2.6, 9.6):      # mũi tên vàng trên sàn
    y = lambda q: H(q)+.05; W.mesh([(x,y(x),ZC+.62),(x+.26,y(x+.26),ZC+.80),(x,y(x),ZC+.98),(x+.09,y(x+.09),ZC+.80)], [(0,1,2,3)], '#f0a04c', 'trim', flip_to=(0,1,0))
for s, h in ((-1,.20), (1,.10)):      # gờ đá hai chân vòm
    z = ZC+s*RZ; xs = np.linspace(XH0, XH1, 64); V_ = []
    for x in xs: y = H(x); V_ += [(float(x), y-.10, z+.09), (float(x), y+h, z+.09), (float(x), y+h, z-.09), (float(x), y-.10, z-.09)]
    F_ = [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4) for i in range(len(xs)-1) for j in range(3)]; ob = W.mesh(V_, F_, '#5496b8' if s < 0 else '#8cc0d0', 'stone', smooth_=False); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
    for f in ob.data.polygons:
        c = f.center; 
        if abs(f.normal.z) > .6 and f.normal.z < 0: f.flip()
GAN = lambda P, n: mix('#5a9cb4', '#eef8f4', ss(n[:,1]*.5+n[:,2]*.5, -.5, .7))
XG = [XH0+.35+1.66*k for k in range(14)]      # gân vòm: cái lẻ đi trọn vòng, cái chẵn chỉ tới đỉnh để không che mặt người
for k, x in enumerate(XG):
    if x > XH1-.1: break
    full = k % 2 == 1; A = np.linspace(.02 if full else math.pi*.40, math.pi-.02, 19 if full else 13); W.add(ong([cung(x, a) for a in A], .045 if full else .036, 6), GAN, 'trim', bake=False)
    for a in ((math.pi-.05, .05) if full else (math.pi-.05,)): p = cung(x, a); W.add([cyl((p[0], H(x)-.02, p[2]), (p[0], H(x)+.17, p[2]), .085,.062, n=10)], '#f7c257', 'trim', res=.6)
for a in (math.pi*.40, math.pi*.56, math.pi*.72, math.pi*.87): W.add(ong([cung(x, a) for x in np.linspace(XH0+.35, XH1, 46)], .020, 4), GAN, 'trim', bake=False)
# đèn nhỏ sát gờ sau, sáng khi tối
for x in np.arange(XH0+1.1, XH1-.2, 1.66): p = (x, H(x)+.24, ZC-RZ+.10); W.add([ell(p, .055,.045,.040)], '#fff0b8', 'glow', res=.22, bake=False); W.box((p[0], p[1]-.04, p[2]-.01), (.15,.05,.09), '#5a9cb4', 'trim')
for x0, x1, y in ((-1.5, 4.6, .04), (8.2, 11.1, HC+.04)): W.deck(x0, x1, ZC-RZ+.1, ZC+RZ-.1, y)
for a, b in ((-10.3, -1.5), (4.6, 8.2)):
    for x in np.arange(a, b-.01, .4): W.deck(float(x), float(min(b, x+.4)), ZC-RZ+.1, ZC+RZ-.1, H(x+.2)+.04)
# ═════ a · bờ biển
W.zone('a')
# miệng hầm hình con sóng: vòm quét theo x, càng về phía cửa càng cao rồi cuộn mép
PR = [(5.55,1.02), (5.1,1.10), (4.6,1.24), (4.15,1.42), (3.72,1.60), (3.35,1.72), (3.02,1.74), (2.80,1.66), (2.72,1.52), (2.80,1.40), (2.94,1.38)]; NA = 41      # (x trong khu, tỉ lệ so với vòm hầm)
PR = [(float(np.interp(t, range(len(PR)), [q[0] for q in PR])), float(np.interp(t, range(len(PR)), [q[1] for q in PR]))) for t in np.linspace(0, 10, 21)]
V_ = []
for i, (x, k) in enumerate(PR):
    for j in range(NA):
        a = math.pi*(j/(NA-1)); cao = k if 1 else k; b = math.sin(a)**.8; x_ = x-(.62*b if i > 10 else .62*b*ss(np.array([k]),1.1,1.7)[0]); V_.append((x_, math.sin(a)*RY*(1+(k-1)*.86)-.06*(1-b), ZC+math.cos(a)*RZ*(1+(k-1)*(.28 if j < NA/2 else .62))))
F_ = [(i*NA+j, i*NA+j+1, (i+1)*NA+j+1, (i+1)*NA+j) for i in range(len(PR)-1) for j in range(NA-1)]
def songc(P, n):
    x = P[:,0]-W.x0; a = np.arctan2((P[:,1]-HB)/RY, (P[:,2]-ZC)/RZ); c = mix('#3f8fb8', '#8ad4e4', ss(x+np.sin(a*9)*.10, 5.2, 3.2)); return mix(c, '#fffdf8', ss(-x+.16*np.sin(a*13), -3.42, -3.05))
for fl in (0, 1):
    W.mesh([(x+(.03 if fl else 0), y*(.975 if fl else 1), ZC+(z-ZC)*(.975 if fl else 1)) for x, y, z in V_], [f if fl else tuple(reversed(f)) for f in F_], songc if fl == 0 else (lambda P, n: mix('#5aa8c8', '#dff4f2', ss(P[:,1]-HB, 0, 2.6))), 'trim', bake=False, smooth_=True)
r = random.Random(4)
for j0 in (5, 9, 14, 20, 26, 31, 36):      # vệt nước trắng uốn theo dòng
    L_ = []
    for i in range(1, 15):
        q = min(NA-1.01, max(0., j0+(20-i)*.16*(1 if j0 > 20 else -1))); k = int(q); u = q-k; A_, B_ = V_[i*NA+k], V_[i*NA+k+1]; L_.append(tuple(A_[d]*(1-u)+B_[d]*u for d in range(3)))
    W.add(ong([(x, y*1.012, ZC+(z-ZC)*1.012) for x, y, z in L_], 0, 5, rs=[.012+.040*math.sin(math.pi*(q+.5)/14) for q in range(14)]), '#eefbfb', 'trim', bake=False)
for j in range(1, NA-1, 2):      # bọt trắng dọc mép sóng
    v = V_[15*NA+j]
    if j < 9: continue
    W.add([ell((v[0]-.02+r.uniform(-.05,.05), v[1]+r.uniform(-.03,.05), v[2]+r.uniform(-.04,.04)), *(3*[r.uniform(.095,.155)]))], lambda P, n: mix('#cfeaf2', '#ffffff', ss(n[:,1], -.5, .5)), 'trim', res=.45)
W.block(4.1, ZC-RZ-.62, 1.5, .42); W.block(4.1, ZC+RZ+.62, 1.5, .42)
W.sign('Hầm Kính Đại Dương', (3.30, 2.60, 1.52), 1.75, .36, bg='#3c80a6', edge='#fff1d8')
for q in (-1, 1): W.add([cap((3.30+q*.62, 2.05, 1.50), (3.30+q*.62, 2.45, 1.48), .030)], '#fff1d8', 'trim', res=.4)
# tháp vỏ ốc xoắn
TX, TZ = -3.7, -4.9; T_ = np.linspace(0, 1, 92); vong = 5.2
Rr = lambda t: 1.02*(1-t)**.92+.03; yy = lambda t: .42+4.15*(1-(1-t)**1.25)
def vo(P, n):
    a = np.arctan2(P[:,2]-TZ, P[:,0]-TX); h = P[:,1]; c = mix('#f6c8a4', '#fff6e6', ss(n[:,1]*.9+n[:,2]*.3, -.5, .7)); return mix(c, '#f0907c', ss(np.sin(a*9+h*1.5), .45, .8)*.62)
W.add(ong([(TX+Rr(t)*.72*math.cos(t*vong*2*math.pi+2.2), yy(t), TZ+Rr(t)*.72*math.sin(t*vong*2*math.pi+2.2)) for t in T_], 0, 12, rs=[.70*Rr(t)+.03 for t in T_]), vo, 'trim')
W.add([cyl((TX,0,TZ), (TX,3.2,TZ), .95,.22, n=18)], '#f8dcc0', 'trim', res=.8); W.add([ell((TX,.10,TZ), 1.75,.20,1.55)], '#e8d8b8', 'stone', res=.6); W.block(TX, TZ, 1.62, 1.4); W.clear(TX-1.9, TX+1.9, TZ-1.7, TZ+1.7)
W.add([ell((TX+.35,.86,TZ+1.28), .52,.80,.30)], lambda P, n: mix('#f0907c', '#fff2dc', ss(np.abs(P[:,0]-TX-.35), .30, .36)), 'trim', res=.9); W.add([ell((TX+.35,.80,TZ+1.45), .33,.62,.17)], '#3c80a6', 'trim', res=.8); W.ball((TX+.53,.78,TZ+1.61), .035, VANG, res=.4)
for dx, y, z, q in ((-.52,2.18,.90,.17), (.42,2.62,.78,.15), (-.10,3.22,.60,.125), (.16,3.80,.44,.095)): W.add([ell((TX+dx,y,TZ+z), q*1.3,q*1.3,.10)], KEM, 'trim', res=.6); W.add([ell((TX+dx,y,TZ+z+.05), q,q,.07)], '#8ccce0', 'trim', res=.6)
W.cyl((TX,4.5,TZ), .022, .75, '#c49464', prof='wood'); W.mesh([(TX+.02,5.22,TZ),(TX+.62,5.06,TZ+.05),(TX+.02,4.88,TZ)], [(0,1,2)], SAN, 'trim', flip_to=(0,0,1)); W.ball((TX,5.26,TZ), .045, VANG, res=.4)
W.sign('Tháp Xoắn', (TX-1.55, 1.02, TZ+1.95), .95, .28, bg='#e8705c', edge='#fff1d8', post=True)
W.clear(-10, 5, -2.35, 1.25); W.clear(-2.4, 2.7, -4.6, -2)
# trạm của Đậu: mái hình vỏ đậu, hạt đậu lộ ra
SX, SZ = -.15, -3.25; LX = 1.95
W.paving(SX-1.9, SX+1.9, SZ-1.15, SZ+.95, 'floortile', '#f6efe0')
pod = lambda P, n: mix('#5aa05c', '#a8dc74', ss(n[:,1]*.8+n[:,2]*.4, -.4, .9))
V_ = []; NU, NV = 25, 11
for i in range(NU):
    u = -1+2*i/(NU-1); w = (1-abs(u)**2.6)**.5
    for j in range(NV): a = math.pi*(j/(NV-1)); V_.append((SX+u*LX*1.12, 2.02+.10*u*u+math.sin(a)*.62*w, SZ-.10+math.cos(a)*1.10*w))
F_ = [(i*NV+j, i*NV+j+1, (i+1)*NV+j+1, (i+1)*NV+j) for i in range(NU-1) for j in range(NV-1)]
W.mesh(V_, [tuple(reversed(f)) for f in F_], pod, 'roofo', bake=False, smooth_=True); W.mesh(V_, F_, '#d8efb0', 'roofo', bake=False, smooth_=True)
W.add(ong([V_[i*NV] for i in range(NU)], .062, 7), '#4a9454', 'trim', bake=False)
for k in range(5): u = (k-2)*.36; W.add([ell((SX+u*LX, 2.20-.02*abs(k-2), SZ+.98*(1-abs(u)**2.6)**.5), .215-.022*abs(k-2),.215-.022*abs(k-2),.14)], lambda P, n: mix('#7cc060', '#dcf49c', ss(n[:,1]*.5+n[:,2]*.6, -.1, .95)), 'trim', res=.8)
W.add([tube([(SX+LX*1.1,2.12,SZ-.1),(SX+LX*1.25,2.26,SZ-.1),(SX+LX*1.32,2.48,SZ-.05)], .05,.025)], '#4a9454', 'trim', res=.6)
for s in (-1, 1):
    for z in (SZ-.85, SZ+.62): W.cyl((SX+s*1.55,0,z), .055, 2.12, KEM, prof='trim'); W.block(SX+s*1.55, z, .10)
W.box((SX,.92,SZ-1.10), (3.3,1.84,.08), '#fff2dc', 'architecture', 'clapboard'); W.block(SX, SZ-1.1, 1.65, .1)
W.sign('Trạm Của Đậu', (SX, 1.70, SZ+.72), 1.60, .34, bg='#3c80a6', edge='#fff1d8')
W.shelf(SX-.95, SZ-.86, .95, 1.35, .28, 3, fill='boxes', col='#c99a68'); W.picture(SX+.15, 1.28, SZ-1.04, .58, .42, 'sea'); lifering(W, SX+.82, 1.26, SZ-1.02, .17); W.table(SX+.85, SZ-.72, 1.0, .46, .55, col='#d8a878', id='quay'); jug(W, SX+.60, .56, SZ-.72, .9, '#f0826c'); vz(W, SX+1.15, .56, SZ-.72, '#5a9cb4', '#ffd85a')
def lopn(x, y, z, r, h=.125): return lathe([(r*.42,.012), (r*.62,0), (r*.90,.006), (r,h*.3), (r,h*.7), (r*.90,h-.006), (r*.62,h), (r*.42,h-.012)], (x,y,z), n=28)
for k in range(3): W.add(lopn(SX-1.05, .12*k, SZ+.35, .22), ('#6a6480','#f0826c','#6a6480')[k], res=.5)
W.block(SX-1.05, SZ+.35, .25); lampL(W, SX-.5, 1.98, SZ-.2, '#f0a04c'); lampL(W, SX+.6, 1.98, SZ-.2, '#5a9cb4')
# bảng tin: tờ giấy ghim cạnh lông chim
BX, BZ = 2.02, -2.55
W.box((BX,1.16,BZ), (1.16,.86,.07), '#d8a878', 'wood'); W.box((BX,1.16,BZ+.02), (1.04,.74,.05), '#f2dcb4', 'trim')
for q in (-1, 1): W.box((BX+q*.46,.5,BZ-.05), (.08,1.0,.07), '#8e6656', 'wood')
W.add([cap((BX-.68,1.64,BZ+.05), (BX,1.84,BZ+.05), .045), cap((BX,1.84,BZ+.05), (BX+.68,1.64,BZ+.05), .045)], SAN, 'trim', res=.5)
W.sign('Đi chậm thôi,\ncá đẹp lắm!', (BX-.10, 1.17, BZ+.088), .68, .46, bg='#fffaf0', fg='#3c5a80', edge='#f2e6cc'); W.ball((BX-.10,1.37,BZ+.11), .028, '#e8604c', res=.5); W.block(BX, BZ, .62, .12); W.mark('bangtin', BX-.10, 1.17, BZ+.10); W.mark('longchimg', BX+.42, 1.16, BZ+.085)
# thuyền, phao, dừa, ô, đồ bãi biển
fishboat(W, 1.6, -11.6, MN-HB, 2.7, '#3f86b8', '#e8604c', 172); fishboat(W, -8.4, -14.5, MN-HB, 2.6, '#4a9c94', '#ffc84a', 14); sailship(W, -15.5, -31, MN-HB, 1.9); buoy(W, 3.6, -7.0, MN-HB-.08, .9); buoy(W, 6.6, -3.9, MN-HB-.08, .8, VANG)
basketboat(W, -6.15, -2.7, y=0, r=.66, tilt=62, yaw=18); W.block(-6.15, -2.7, .6, .3)
for x, z, s in ((-5.9,-4.4,1.15), (-7.6,-3.3,1.0), (-1.75,-6.3,1.1), (2.3,-5.6,1.15), (-9.6,-5.6,1.1), (-11.6,-3.4,1.0)): palm(W, x, z, s)
UX, UZ = -7.05, -.95+.1      # ô che nắng, ghế
W.cyl((UX,0,UZ), .03, 1.75, KEM, prof='trim'); W.add([cyl((UX,1.55,UZ), (UX,1.98,UZ), .95,.04, n=12)], lambda P, n: mix(SAN, KEM, (np.sin(np.arctan2(P[:,2]-UZ, P[:,0]-UX)*6) > 0)*1.), 'roofo', bake=False, res=1); W.block(UX, UZ, .15); rug(W, UX+.1, UZ+.05, 1.3, .8, '#5a9cb4', '#fff2dc', '#f0826c')
for x, z, s, fl in ((-2.05,-2.55,.34,'#f8c0d0'), (-5.0,-2.35,.32,'#fff0b0'), (3.0,-3.4,.42,'#f8c0d0'), (1.55,-4.6,.44,'#ffd98a'), (-8.6,-2.2,.42,'#f8c0d0'), (2.95,-1.98,.26,'#ffd98a')): shr(W, x, z, s, fl=fl)
pt(W, SX-1.85, SZ+.95, .18, .28, '#4a88a6', fl='#ffd85a'); pt(W, SX+1.72, SZ+1.0, .18, .28, '#e8a878', fl='#f29eb6'); W.crate(-2.35, -3.35, .40); W.crate(-2.32, -3.33, .30, y=.37, col='#e8c890'); W.barrel(-2.75, -2.95, .2, .46, '#5a9cb4')
W.bunting((TX+1.0,2.5,TZ+1.1), (SX-1.5,2.2,SZ+.66), n=8, sag=.28); W.bunting((SX+1.95,2.25,SZ+.45), (BX+.68,1.86,BZ+.05), n=4, sag=.10)
for x, z in ((-4.8,1.28), (-.9,1.30), (-7.4,1.25), (1.5,1.32)): saobien(W, x, z, .10, bk(['#ff8a5c','#ffd45a'], int(x*3)))
for x, z in ((-3.4,1.30), (.7,1.27), (-6.0,1.33), (2.2,-1.0)): vooc(W, x, z, .085)
W.fence(-13.0, -2.6, -9.4, -2.6, 'rope'); dacum(W, 2.85, -4.35, .50, '#dcd8d4', 4); dacum(W, -4.4, -7.1, .55, '#dcd8d4', 4); W.lamp(-2.35, -2.2, 1.9, '#5c86a4')
# đá hai bên cửa hầm, chỗ cát gặp nước
for x, z, s in ((4.6,-2.75,.62), (5.5,-3.0,.5), (5.35,2.1,.44), (6.1,2.35,.34)): dacum(W, x, z, s, '#d4dce0', 4)
# ═════ dưới biển
SANHO = ['#f0788c', '#ff9a6c', '#b07ad8', '#ffc84a', '#6cc4b4', '#f07aa0', '#8cc46c']
W.zone('b')
def y_(x, z): return W.h(W.x0+x, z)
# đoạn dốc: đá, rong, san hô thưa dần
for x, z, s, c in ((-8.6,-3.0,.55,'#a8bccc'), (-7.0,-3.5,.7,'#9cb0c8'), (-5.1,-3.1,.55,'#a8b0d0'), (-3.9,-4.1,.85,'#98a4cc')): daobien(W, x, z, s, c)
for x, z, s, c in ((-7.9,-2.6,.42,'#ff9a6c'), (-6.1,-2.7,.5,'#f0788c'), (-4.3,-2.65,.46,'#ffc84a')): sung(W, x, z, s, c, n=5)
quat(W, -5.4, -3.6, .9, '#b07ad8'); banso(W, -6.7, -4.6, 1.0, '#6cc4b4'); vomda(W, -2.5, -5.4, 2.6, 2.0, '#98a0cc')
# khu b: rạn san hô sau vách kính
for x, z, s, c in ((-2.6,-3.2,.62,'#a8a8d0'), (-.7,-4.3,.95,'#a0a4cc'), (1.5,-4.9,1.0,'#98a8cc'), (4.6,-3.7,.85,'#a8b0d4'), (3.1,-5.6,1.1,'#9ca0c8')): daobien(W, x, z, s, c)
for x, z, s, c in ((-3.3,-2.55,.50,'#f0788c'), (-1.35,-2.75,.55,'#ffb06c'), (.75,-3.3,.62,'#f07aa0'), (4.05,-2.7,.5,'#ff9a5c'), (5.5,-2.9,.6,'#f0788c')): sung(W, x, z, s, c, n=5)
for x, z, s, c in ((-2.0,-3.9,1.05,'#b07ad8'), (2.2,-3.9,1.15,'#e87aa8'), (5.1,-4.6,1.2,'#8c8ce0')): quat(W, x, z, s, c)
for x, z, s, c in ((-.52,-2.62,.46,'#8cc46c'), (2.95,-2.60,.40,'#ffb06c'), (1.35,-2.45,.28,'#f29ac0')): nao(W, x, z, s, c)
for x, z, s, c in ((-3.0,-4.6,1.1,'#6cc4b4'), (3.9,-4.7,1.15,'#f0a06c')): banso(W, x, z, s, c)
for x, z, s, c in ((-1.15,-3.35,.62,'#4aa8c4'), (2.4,-2.95,.52,'#ffc84a'), (4.75,-2.55,.45,'#b88ae0')): ongbien(W, x, z, s, c)
haiquy(W, -2.35,-2.42,.30,'#ffe0a8','#8c6ad8', n=14); haiquy(W, 3.5,-2.48,.30,'#f8b8cc','#e8705c', n=14)
for x, z in ((-1.9,-2.3), (.35,-2.35), (1.95,-2.25), (5.0,-2.25)): saobien(W, x, z, .11, bk(SANHO, int(x*7)))
caugai(W, .05, -3.0, .14); caugai(W, 4.4, -2.35, .12); vooc(W, -.6, -2.3, .10, '#f8c8d0'); vooc(W, 2.55, -2.25, .10)
for x, z, h in ((-3.7,-3.0,.55), (.3,-3.8,.6), (3.4,-3.2,.5), (5.9,-2.5,.5), (-5.8,-2.45,.45)): cobien(W, x, z, h, 12)
for x, z, h in ((-4.6,-5.0,1.6), (-.1,-6.0,2.2), (6.2,-5.4,1.7)): taobe(W, x, z, h, 3, ('#3f8a64','#b4d46c'))
# hũ đất cổ ngủ dưới đáy, mỏ neo
def hu(x, z, s, c, rz): W.add(lathe(curve([(0,0),(.16,.02),(.24,.22),(.17,.44),(.10,.52),(.13,.58),(.09,.58),(.07,.5),(0,.48)],3), n=18), lambda P, n: mix(c, '#fff0d4', (np.abs(P[:,1]-.30) < .035)*.8), at=(x, y_(x,z)+.14*s, z), scale=s, res=.6) if 0 else W.add(lathe(curve([(0,0),(.16,.02),(.24,.22),(.17,.44),(.10,.52),(.13,.58),(.09,.58),(.07,.5),(0,.48)],3), (0,0,0), (0,0,rz), n=18), lambda P, n: mix(c, '#fff0d4', ss(nz3(P, 9), .2, .5)*.4), at=(x, y_(x,z)+.10*s, z), scale=s, res=.6)
hu(-1.75, -3.05, .9, '#c88a5c', 62); hu(-3.1, -3.75, 1.1, '#4a94a8', 0)
# ═════ c · cuối hầm, Vòm Ngắm giữa rạn san hô đỏ
W.zone('c'); c0 = W.x0
DX = CX-c0
W.add([cyl((DX,HC-.16,CZ), (DX,HC+.035,CZ), CR+.16,CR+.10, n=56)], '#9cc8d4', 'stone', res=1.)
NA2 = 48
def vanh(q0, q1, cols, dy):      # một vành gạch, màu xen kẽ
    for m_, c in enumerate(cols):
        V_ = []; F_ = []
        for k in range(NA2):
            if (k//4) % len(cols) != m_: continue
            b_ = len(V_); a0, a1 = 2*math.pi*k/NA2, 2*math.pi*(k+1)/NA2; V_ += [(DX+q*math.cos(a), HC+dy, CZ+q*math.sin(a)) for q, a in ((q0,a0),(q1,a0),(q1,a1),(q0,a1))]; F_.append((b_, b_+1, b_+2, b_+3))
        W.mesh(V_, F_, c, 'stone', flip_to=(0,1,0), smooth_=True)
vanh(0, 1.16, ('#fff4d8',), .040); vanh(1.16, 1.24, ('#5aa8b8',), .040); vanh(1.24, 1.92, ('#f8f1df', '#cfe8e6'), .040); vanh(1.92, 2.04, ('#f0826c',), .040); vanh(2.04, CR+.02, ('#cfe8e6', '#f8f1df'), .040)
W.deck(DX-2.15, DX+2.15, CZ-2.15, CZ+2.15, HC+.04); W.deck(DX-3.0, DX-2.1, ZC-RZ+.1, ZC+RZ-.1, HC+.04)
# cá nhỏ khảm giữa sàn
W.mesh([(DX+x, HC+.046, CZ+.15+z) for x, z in [(.62*math.cos(t), .34*math.sin(t)) for t in np.linspace(0, 2*math.pi, 25)[:-1]]], [tuple(range(24))], '#f7c257', 'trim', flip_to=(0,1,0)); W.mesh([(DX-.55,HC+.046,CZ+.15),(DX-1.02,HC+.046,CZ-.16),(DX-.90,HC+.046,CZ+.15),(DX-1.02,HC+.046,CZ+.46)], [(0,1,2,3)], '#f0826c', 'trim', flip_to=(0,1,0)); W.mesh([(DX+.36+.055*math.cos(t),HC+.050,CZ+.06+.055*math.sin(t)) for t in np.linspace(0,2*math.pi,13)[:-1]], [tuple(range(12))], '#4c4658', 'trim', flip_to=(0,1,0))
vomd = lambda a, e, k=1.: (DX+math.cos(a)*math.cos(e)*CR*k, HC+.03+math.sin(e)*CH*k, CZ+math.sin(a)*math.cos(e)*CR*k)      # a: 90 độ là phía máy quay
GA = [18, 55, 125, 203, 236, 270, 306, 342]      # kinh tuyến; chừa phía trước và hai đầu
for d in GA: W.add(ong([vomd(math.radians(d), e) for e in np.linspace(.03, 1.44, 15)], .042, 6), GAN, 'trim', bake=False); p = vomd(math.radians(d), .02); W.add([cyl((p[0],HC,p[2]), (p[0],HC+.20,p[2]), .10,.07, n=10)], '#f7c257', 'trim', res=.6)
for e, d0, d1 in ((.52, 205, 395), (.98, 118, 422)): W.add(ong([vomd(math.radians(d), e) for d in np.linspace(d0, d1, 34)], .022, 4), GAN, 'trim', bake=False)
W.add([ell((DX,HC+CH-.02,CZ), .44,.085,.44)], '#f7c257', 'trim', res=.42); W.add([ell((DX,HC+CH+.03,CZ), .30,.12,.30)], '#8ccad0', 'trim', res=.42)
for d in np.arange(208, 401, 20): p = vomd(math.radians(d), .02, .99); W.add([ell((p[0],HC+.16,p[2]), .05,.04,.05)], '#fff0b8', 'glow', res=.22, bake=False)
V_ = []; D_ = np.linspace(209, 389, 37)      # bệ ngồi vòng cung sát kính
for d in D_:
    a = math.radians(d)
    for q, y in ((2.44,0),(2.44,.27),(2.80,.27),(2.80,0)): V_.append((DX+math.cos(a)*q, HC+.03+y, CZ+math.sin(a)*q))
F_ = [(4*i+j, 4*i+j+1, 4*i+j+5, 4*i+j+4) for i in range(len(D_)-1) for j in range(3)]; ob = W.mesh(V_, F_, '#8ccad0', 'trim', bake=False); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(ob.data); bm.free()
me = ob.data; c1 = np.array([DX+c0, 0, CZ])
tp = [p for p in me.polygons if abs(p.normal.z) > .7]; 
if tp and tp[0].normal.z < 0: [p.flip() for p in me.polygons]
for k, d in enumerate(np.arange(217, 386, 17)):
    a = math.radians(d); W.add([ell((DX+math.cos(a)*2.62, HC+.34, CZ+math.sin(a)*2.62), .24,.065,.17, (0,-d+90,0))], bk(['#f0826c','#fff2dc','#f7c257'], k), 'prop', res=.5)
for d in np.arange(215, 389, 18): a = math.radians(d); W.block(DX+math.cos(a)*2.62, CZ+math.sin(a)*2.62, .30)
W.sign('Vòm Ngắm', (DX+1.78, HC+1.06, CZ-1.02), 1.06, .29, bg='#e8705c', edge='#fff1d8')
W.add([cap((DX+1.78+q*.40, HC+1.18, CZ-1.05), (DX+1.78+q*.36, HC+1.50, CZ-1.02), .013) for q in (-1, 1)], KEM, 'trim', res=.3)
DO = ['#f0503c', '#f46a50', '#e84a50', '#f57858', '#f0587c']
def sungdo(x, z, s, col, n=5):      # san hô sừng đỏ tươi, gốc đậm, ngọn cam hồng
    y = _g8(x, z); r = W.rs; pr = []
    for k in range(n):
        a = 2*math.pi*k/n+r.uniform(-.3, .3); l = r.uniform(.22, .42); q = (x+math.cos(a)*l*s, y+r.uniform(.45, .8)*s, z+math.sin(a)*l*.6*s); pr.append(cap((x+math.cos(a)*.06*s, y, z), q, .088*s, .066*s))
        for u in (-1, 1): e = (q[0]+(math.cos(a)*.16+u*.13)*s, q[1]+r.uniform(.2, .36)*s, q[2]+.05*u*s); pr.append(cap(q, e, .060*s, .046*s))
    W.add(pr, lambda P, m: mix(mix(col, '#a82c50', np.full(len(P), .35)), mix(col, '#ffb48c', np.full(len(P), .45)), ss((P[:, 1]-y)/s+m[:, 1]*.15, .05, 1.05)), res=.24); W.block(x, z, .32*s)
_g8 = lambda x, z: W.h(W.x0+x, z)
for k, (x, z, s) in enumerate(((-6.2,-2.9,.55), (-4.7,-3.0,.6), (-3.1,-3.4,.75), (-2.3,-4.6,.9), (-.3,-4.55,.85), (1.3,-4.75,.95), (3.2,-4.5,.9), (4.5,-3.4,.8), (5.3,-2.2,.7), (4.9,1.2,.42), (-1.1,-5.4,1.0), (6.5,-.9,.6), (6.9,-3.1,.8))): sungdo(x, z, s, bk(DO, k))
for k, (x, z, s) in enumerate(((-5.4,-3.8,1.25), (-3.9,-4.5,1.35), (.5,-5.2,1.6), (2.4,-5.6,1.6), (4.0,-5.0,1.5), (5.9,-3.4,1.3))): quat(W, x, z, s, bk(['#e84838','#f05c74','#f05840'], k))
for x, z, s, c in ((-5.9,-5.0,1.2,'#f06a50'), (-1.6,-6.2,1.4,'#f07a58'), (3.1,-6.6,1.5,'#f0604c'), (5.8,-4.8,1.2,'#f4a06c')): banso(W, x, z, s, c)
for x, z, s, c in ((-4.1,-2.65,.34,'#ffb06c'), (-2.6,-2.75,.36,'#f29ac0'), (5.2,-.6,.36,'#ffc86c')): nao(W, x, z, s, c)
for x, z, s, c in ((-5.1,-2.55,.5,'#ffc84a'), (-1.5,-4.25,.6,'#ffc84a'), (2.2,-4.35,.6,'#4aa8c4'), (4.95,-1.4,.5,'#ffc84a')): ongbien(W, x, z, s, c, n=4)
for x, z, s, c in ((-3.2,-6.0,1.1,'#b0a4cc'), (.9,-7.0,1.3,'#a8a0cc'), (5.0,-6.2,1.2,'#b0a8d0'), (-6.8,-4.0,.9,'#a8b0d4'), (6.6,-1.9,.8,'#b0b4d4'), (7.6,-.4,.6,'#a8b4d8')): daobien(W, x, z, s, c)
haiquy(W, -3.55,-2.62,.34,'#ffd0c0','#e8604c', n=16); haiquy(W, 4.75,.35,.30,'#f8c0d0','#e8604c', n=14)
for x, z, h in ((-7.3,-3.2,.5), (-.9,-4.1,.5), (5.6,-.1,.45), (3.9,-3.9,.5)): cobien(W, x, z, h, 12)
for x, z, h in ((-7.4,-5.6,1.5), (6.9,-5.6,1.5)): taobe(W, x, z, h, 3, ('#3f8a64','#b4d46c'))
for x, z in ((-5.7,-2.35), (-3.0,-2.45), (5.0,.75), (-1.9,2.75)): saobien(W, x, z, .12, bk(['#ffd45a','#ff8a5c'], int(x*5)))
W.zone('b'); nenbien(W, -7.5, 24, -8.6, 9, cols=('#8890c4','#7ca0cc','#a094c8','#7098c0'))
W.zone('all', 0); W.y0 = 0.
for x, z, s in ((-25.5,-4.8,1.05), (-28.5,-3.2,1.0)):
    i = len(W.trees); W.y0 = HB; W.tree(x, z, s); W.y0 = 0.
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
if os.environ.get('LIST'): report()
