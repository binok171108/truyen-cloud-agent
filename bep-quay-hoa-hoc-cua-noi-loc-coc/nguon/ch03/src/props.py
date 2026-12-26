import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch03/src/_raw/props')
R0 = random.Random
# ── khối phẳng cạnh sắc: mỗi mặt một màu, dùng cho hạt đường và pha lê (khối hơi xiên, không vuông như muối)
def facet(name, solids, col, pivot=None, jitter=.0):
    """solids = [(8 góc Nx3 | (verts, faces)), …]; col(n, tâm mặt, k)->rgb"""
    V_, F_, C_ = [], [], []
    for k, s in enumerate(solids):
        vs, fs = s; vs = np.array(vs, float); m = vs.mean(0)
        for f in fs:
            q = vs[list(f)]; n = np.cross(q[1]-q[0], q[2]-q[0]); n /= max(1e-9, np.linalg.norm(n)); c = q.mean(0)
            if n @ (c-m) < 0: q = q[::-1]; n = -n
            o = len(V_); V_ += list(q); F_.append(tuple(range(o, o+len(q)))); C_ += [np.clip(col(n, p, k)+(.13*((p-c) @ np.array([-.6, .8, 0]))/max(1e-9, np.linalg.norm(p-c)))*np.array([1, 1, .8]), 0, 1) for p in q]
    me = bpy.data.meshes.new(name); me.from_pydata([B(v) for v in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); paint(ob, np.array(C_), ao=0, jitter=0, light=0); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob
BF = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
def brick(c, a, b, d, sk=.30, rot=(0, 0, 0)):   # a,b,d nửa cạnh; sk = độ xiên của cạnh đứng
    R = rotm(rot); return ([tuple(np.array(c)+R @ np.array([x*a+sk*y*b, y*b, z*d])) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], BF)
def sug(c0='#d07c28', c1='#f4b04a', c2='#ffe8a4'):   # vàng mật trong: mặt trên sáng, mặt bên vàng, mặt khuất đậm
    A, B_, C = hexrgb(c0), hexrgb(c1), hexrgb(c2); L = np.array([-.35, .72, .60]); L /= np.linalg.norm(L)
    def f(n, p, k):
        t = float(n @ L); g = .11*math.sin(k*2.4)+.05*math.sin(p[0]*30+p[1]*23); t = np.clip(t+g, -1, 1); return A*(1-(t+.6)/.9)+B_*((t+.6)/.9) if t < .3 else B_*(1-(t-.3)/.7)+C*((t-.3)/.7)
    return f
GOLD = sug('#e08c1c', '#ffbe3c', '#ffe68c')
CLEARSUG = sug('#c86c18', '#f6a62c', '#ffe08c')
# ── ly thủy tinh, que gác ngang có dây treo và vật nặng sạch
WAT = lambda P_, n: mix('#f0c878', '#fff4d0', ss(n[:, 1], -.2, .9))
def ly(band=None, h=.30, r=.095):
    shell = grid('glass', lambda u, v: (lambda t, y, q: np.stack([q*np.cos(t), y, q*np.sin(t)], 1))(u*2*math.pi, .012+v*(h-.012), r*(.90+.10*v)), 28, 6, lambda P_, n: np.tile(hexrgb('#a8d8ee'), (len(P_), 1)), flip=True)
    nuoc = grid('glassnuoc', lambda u, v: (lambda t, y, q: np.stack([q*np.cos(t), y, q*np.sin(t)], 1))(u*2*math.pi, np.where(v < .8, .022+v/.8*(h*.80-.022), h*.80), np.where(v < .8, r*(.86+.09*v/.8), r*.95*(1-v)/.2)), 26, [0, .4, .8, .81, 1.], lambda P_, n: np.where((P_[:, 1] > h*.795)[:, None], hexrgb('#fff6d8'), hexrgb('#ffdf9a')), flip=True)
    parts = [(ring((0, h, 0), r, .0055, n=28), '#e8f8ff'), (cyl((0, 0, 0), (0, .014, 0), r*.90, r*.92), '#bfe2f0')]
    if band: parts += [(ring((0, h*.90, 0), r*1.005, .0115, n=28), band)]
    return [sculpt('vanh', parts, .0042, tris_max=900), nuoc, shell]
@P('ly')
def f(): return ly()
@P('lycam')
def f(): return ly('#f08a3c')
@P('lyxanh')
def f(): return ly('#3a94c4')
def que(col='#d8a05c', tie='#ffffff'):   # gốc = giữa que ngang; dây thả xuống
    w = wood(col, '#a8704a', scale=160)
    return sculpt('que', [(cap((-.145, 0, 0), (.145, 0, 0), .0095), w), (cap((0, 0, 0), (0, -.215, 0), .0042), '#fffaf0'), (ring((0, 0, 0), .0125, .005, axis='x', n=12), tie), (ell((0, -.226, 0), .014, .011, .014), '#8ca8bc')], .0036, tris_max=700)
def candy(name, n, s, L0=-.055, L1=-.20, seed=1, col=CLEARSUG, fat=1.0, pv=(0, -.13, 0)):   # chùm pha lê đường quanh dây
    r = R0(seed); out = []
    for k in range(n):
        t = (k+.5)/n; y = L0+(L1-L0)*t; a = k*2.399; w = math.sin(math.pi*(.12+.8*t)); q = s*(.75+.5*r.random()); d = .020*fat*w; out.append(brick((math.cos(a)*d, y, math.sin(a)*d), q*1.15, q*.8, q*.9, .32, (r.uniform(-40, 40), r.uniform(0, 180), r.uniform(-40, 40))))
    return facet(name, out, col, pivot=pv)
@P('queke', elev=8)
def f(): return [que(), candy('to', 46, .0235, fat=1.25, seed=3)]
@P('quecam', elev=8)
def f(): return [que(tie='#f08a3c'), candy('moi', 60, .0042, -.05, -.205, seed=5, fat=.32, col=sug('#e8dcc8', '#fffaf0', '#ffffff')), candy('to', 44, .0225, fat=1.2, seed=7)]
@P('quexanh', elev=8)
def f(): return [que(tie='#3a94c4'), candy('to', 15, .0125, fat=.62, seed=9)]
@P('khayduong')
def f():   # khay đường cát để lăn dây
    return sculpt('khay', [(box((0, .010, 0), .24, .010, .115, .008), '#4a94b0'), ([box((0, .022, s*.112), .245, .020, .010, .008) for s in (-1, 1)]+[box((s*.238, .022, 0), .010, .020, .118, .008) for s in (-1, 1)], '#5fa8c4'), (box((0, .020, 0), .226, .010, .100, .008), lambda P_, n: mix('#f0e4d4', '#ffffff', ss(nz3(P_, 160)+n[:, 1]*.5, -.3, .8)))], .0058, tris_max=1500, clay_amp=.001)
COPPER2 = lambda P_, n: mix('#b0583c', mix('#ec9a58', '#ffe2b0', ss(n[:, 1]*.6+n[:, 2]*.4, .35, 1.05)), ss(n[:, 1]+n[:, 2]*.6, -.7, .4))
@P('noiduong', elev=34)
def f():   # nồi đồng nấu đường: đống đường, nước, thìa gỗ quay quanh tâm
    r, h = .20, .17
    pot = sculpt('noi', [(lathe([(0, 0), (r*.86, 0), (r, .03), (r, h), (r*1.05, h+.006), (r*1.05, h+.016), (r*.93, h+.012), (r*.92, .035), (0, .022)]), lambda P_, n: np.where((np.hypot(P_[:, 0], P_[:, 2]) < r*.945)[:, None], mix('#e8a878', '#ffe6c8', ss(n[:, 1], 0, 1)), COPPER2(P_, n))), ([cap((s*r*1.0, h*.72, z), (s*r*1.24, h*.80, z*.6), .013) for s in (-1, 1) for z in (-.05, .05)]+[cap((s*r*1.24, h*.80, -.03), (s*r*1.24, h*.80, .03), .013) for s in (-1, 1)], '#f0c45c')], .0066, tris_max=1900)
    hat = sculpt('hat', [([ell((0, .070, 0), .135, .062, .125), ell((.05, .078, .035), .07, .045, .06), ell((-.05, .085, -.02), .07, .055, .06)], speck('#ffffff', '#f0e2d0', 150))], .0072, tris_max=700, clay_amp=.0022, pivot=(0, .035, 0))
    nuoc = grid('glassyn', lambda u, v: np.stack([v*r*.925*np.cos(u*2*math.pi), .112+.003*np.sin(u*2*math.pi*3+v*7), v*r*.925*np.sin(u*2*math.pi)], 1), 28, 5, lambda P_, n: np.where((np.sin(np.arctan2(P_[:, 2], P_[:, 0])*2+np.hypot(P_[:, 0], P_[:, 2])*44) > .55)[:, None], hexrgb('#ffffff'), hexrgb('#ffd98c')), flip=True)
    if N(nuoc)[:, 2].mean() < 0: nuoc.data.flip_normals()
    tan = grid('vang', lambda u, v: np.stack([v*r*.92*np.cos(u*2*math.pi), .100+0*u, v*r*.92*np.sin(u*2*math.pi)], 1), 26, 4, lambda P_, n: np.tile(hexrgb('#ffdc8c'), (len(P_), 1)), flip=True)
    if N(tan)[:, 2].mean() < 0: tan.data.flip_normals()
    w = wood('#e0b078', '#a8704a', axis=1); muong = sculpt('muong', [(cap((.095, .06, .0), (.17, .42, -.03), .0125), w), (ell((.088, .062, 0), .042, .046, .016, (0, 0, -10)), w)], .0056, tris_max=520, pivot=(0, 0, 0))
    return [pot, hat, tan, nuoc, muong]
@P('troi', elev=0, azim=0)
def f():   # mặt trời và mặt trăng trên một vòng quay
    sun = [grid('s', lambda u, v: np.stack([.60+(v*(.125+.035*np.where(v > .7, np.cos(u*2*math.pi*10), 0)))*np.cos(u*2*math.pi)*1.0, v*(.125+.035*np.where(v > .7, np.cos(u*2*math.pi*10), 0))*np.sin(u*2*math.pi), .012-0*v], 1), 60, [0, .35, .66, .69, 1.], lambda P_, n: np.where((np.hypot(P_[:, 0]-.60, P_[:, 1]) < .087)[:, None], hexrgb('#ffe27a'), hexrgb('#ffb43c')), flip=False)]
    mo = sculpt('m', [(ell((-.60, 0, 0), .11, .11, .016), speck('#fff8d8', '#e8dcb8', 22)), (ell((-.60, 0, -.004), .135, .135, .010), '#c8d4f8')], .006, tris_max=700)
    st = [star(.045, .018, 5)]; s2 = sculpt('st', [([extr(st[0], .014, (-.60+.30*math.cos(a), .30*math.sin(a), 0)) for a in (.9, 2.0, 3.6, 5.2)], '#fff0a8')], .0045, tris_max=500)
    ob = sun[0]
    if -N(ob)[:, 1].mean() < 0: ob.data.flip_normals()
    return fuse('troi', [ob, mo, s2])
@P('lich', elev=0, azim=0)
def f():   # lịch bảy ô, mỗi ngày một dấu gạch
    pos = [(-.135+.09*(k % 4), .045-.095*(k//4)) for k in range(7)]
    base = sculpt('to', [(box((0, 0, 0), .20, .165, .008, .006), '#fffaf0'), (box((0, .135, .003), .20, .036, .010, .006), '#e8709c'), ([ring((x, .172, .004), .012, .004, axis='z', n=10) for x in (-.1, .1)], '#f0c45c'), ([box((x, y-.012, .008), .037, .036, .003, .002) for x, y in pos], '#bfe2f0'), (star(.026, .011) and extr(star(.028, .012), .012, (.135, -.062, .010)), '#ffc23c')], .0042, tris_max=1500, clay_amp=0)
    return [base]+[sculpt(f'x{k+1}', [([cap((x-.022, y-.034, .016), (x+.022, y+.010, .016), .0052), cap((x+.022, y-.034, .016), (x-.022, y+.010, .016), .0052)], '#d8405c')], .0036, tris_max=150) for k, (x, y) in enumerate(pos)]
# ── mô hình khổng lồ: ly nước đường, sợi dây có hạt mồi, viên đường xiên, bi nước
A_, B2, D_ = .125, .088, .115   # nửa cạnh một viên
SK = .32
def slot(i, j, k): return ((i-1.5)*2*A_*1.03+(j-1.5)*2*B2*SK*1.0, .82+(j-1.5)*2*B2*1.03, .16-k*2*D_*1.03)
FRONT = [(0, 3, 0), (3, 3, 0), (0, 0, 0), (3, 1, 0)]; MID = (0, .82, .04)
def br(i, j, k, s=1.0): return brick(slot(i, j, k), A_*s, B2*s, D_*s, SK)
SEED = [(1, 1, 0), (2, 2, 0), (1, 2, 1), (2, 1, 1)]
ALL = [(i, j, k) for i in range(4) for j in range(4) for k in range(2)]
REST = [q for q in ALL if q not in SEED and q not in FRONT and (q[0], q[1], 0) not in FRONT]
def ball_lo(c, r, n=9, m=6):
    V_ = [(c[0], c[1]+r, c[2])]+[(c[0]+r*math.sin(math.pi*j/m)*math.cos(2*math.pi*i/n), c[1]+r*math.cos(math.pi*j/m), c[2]+r*math.sin(math.pi*j/m)*math.sin(2*math.pi*i/n)) for j in range(1, m) for i in range(n)]+[(c[0], c[1]-r, c[2])]; L = len(V_)-1
    return V_, [(0, 1+(i+1) % n, 1+i) for i in range(n)]+[(1+j*n+i, 1+j*n+(i+1) % n, 1+(j+1)*n+(i+1) % n, 1+(j+1)*n+i) for j in range(m-2) for i in range(n)]+[(L, L-n+i, L-n+(i+1) % n) for i in range(n)]
def balls(name, pts, pivot):   # bi nước xanh bóng
    V_, F_ = [], []
    for c, r in pts: a, b = ball_lo(c, r); o = len(V_); V_ += a; F_ += [tuple(o+i for i in f) for f in b]
    me = bpy.data.meshes.new(name); me.from_pydata([B(v) for v in V_], [], F_); me.update(); ob = link(bpy.data.objects.new(name, me)); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(me); bm.free(); me.update()
    n = K(N(ob)); paint(ob, mix(mix('#2f86c8', '#6cc4ee', ss(n[:, 1]*.7+n[:, 2]*.4, -.6, .5)), '#f0fcff', ss(n[:, 1]*.72+n[:, 0]*-.35+n[:, 2]*.5, .80, .96)), ao=0, jitter=0, light=0); shade_smooth(ob); vmat(ob, name); set_pivot(ob, pivot); return ob
def around(n, seed, r0=.62, r1=1.02, y0=.30, y1=1.42):
    r = R0(seed); return [((lambda a, q: (q*math.cos(a), y0+(y1-y0)*((k*.618+r.random()*.2) % 1), q*math.sin(a)))(k*2.399+seed, r.uniform(r0, r1))) for k in range(n)]
@P('bignuoc', elev=8)
def f():
    r = R0(4); out = []
    for nm, sd in (('g1', 1), ('g2', 2), ('g3', 3)): out.append(facet(nm, [brick(c, A_*.8, B2*.8, D_*.8, SK, (r.uniform(-50, 50), r.uniform(0, 180), r.uniform(-50, 50))) for c in around(7, sd, .55, .95)], GOLD, pivot=MID))
    out.append(balls('bi1', [(c, .075) for c in around(16, 5) if c[2] < .25 or abs(c[0]) > .8], MID)); out.append(balls('bi2', [(c, .066) for c in around(12, 6, .5, 1.0)], MID)); out.append(balls('hoi', [((-.5+.25*k, 1.42+.06*(k % 2), .1*(k % 3)), .06) for k in range(5)], (0, 1.45, 0))); return out
@P('bigday', elev=8)
def f():
    rope = sculpt('day', [(cap((-1.30, 1.86, .04), (1.30, 1.86, .04), .052), wood('#e2b078', '#a8704a', scale=26)), (cap((0, 1.86, .04), (0, .16, .04), .034), stripes('#fffaf0', '#f0d8b8', 11, axis=1)), (ring((0, 1.86, .04), .075, .030, axis='x', n=14), '#e8709c'), (ell((0, .16, .04), .09, .06, .09), '#8ca8bc')], .021, tris_max=1100)
    top = [q for q in REST if q[1] >= 2]; low = [q for q in REST if q[1] < 2]
    return [rope, facet('moi', [br(*q) for q in SEED], GOLD, pivot=MID), facet('l1', [br(*q) for q in low], GOLD, pivot=MID), facet('l2', [br(*q) for q in top], GOLD, pivot=MID)]
@P('vien', elev=14)
def f(): return facet('vien', [brick((0, 0, 0), A_, B2, D_, SK)], sug('#e8702c', '#ff9c4c', '#ffd890'))
@P('odat')
def f():   # khung mờ chỉ ô còn trống
    out = []
    for q in FRONT:
        v, _ = br(*q, .97); e = [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (1, 3), (4, 6), (5, 7), (0, 4), (1, 5), (2, 6), (3, 7)]; out += [cap(v[a], v[b], .0095) for a, b in e]
    return sculpt('khung', [(out, '#ffffff')], .0062, tris_max=1500, it=1)
@P('bigly', elev=8)
def f():
    R, h = 1.22, 1.62; shell = grid('glass', lambda u, v: np.stack([R*(.94+.06*v)*np.cos(u*2*math.pi), .03+v*h, R*(.94+.06*v)*np.sin(u*2*math.pi)], 1), 40, 4, lambda P_, n: np.tile(hexrgb('#a8dcf4'), (len(P_), 1)), flip=True)
    return [sculpt('vanh', [(ring((0, h+.03, 0), R, .034, n=40), '#e4f8ff'), (cyl((0, 0, 0), (0, .05, 0), R*.95, R*.95), '#9cd0e8')], .022, tris_max=1100), shell]
@P('nhietke', elev=4)
def f():   # nhiệt kế khổng lồ, cột đỏ co lại khi nguội
    return [sculpt('than', [(box((0, .84, 0), .12, .80, .030, .03), '#fffaf0'), (box((0, .84, -.02), .15, .84, .022, .03), '#4a94b0'), (cap((0, .22, .032), (0, 1.52, .032), .034), '#d4e8f0'), (cyl((0, 0, 0), (0, .05, 0), .22, .20), '#5a86ba'), ([box((.082, .40+.18*k, .034), .024, .006, .005, .002) for k in range(7)], '#5a6c84')], .0115, tris_max=1300),
            sculpt('bau', [(ell((0, .20, .044), .075, .075, .045), '#e8483c')], .010, tris_max=260), sculpt('cot', [(cap((0, .22, .052), (0, 1.44, .052), .024), '#f05a48')], .009, tris_max=320, pivot=(0, .22, .052))]
@P('bigfull', elev=8)   # chỉ để vẽ lên kính: khối đã xếp xong
def f(): return [sculpt('day', [(cap((0, 1.62, .04), (0, .22, .04), .034), '#c8a884')], .021, tris_max=300), facet('k', [br(*q) for q in ALL], GOLD)]
@P('bigmoi', elev=8)
def f(): return [sculpt('day', [(cap((0, 1.62, .04), (0, .22, .04), .034), '#c8a884')], .021, tris_max=300), facet('k', [br(*q) for q in SEED], GOLD)]
# ── cảnh cuối
@P('diakeo')
def f():   # đĩa ba mẩu kẹo nhỏ
    d = sculpt('dia', [(lathe([(0, 0), (.09, 0), (.17, .020), (.175, .030), (.10, .015), (0, .013)]), lambda P_, n: mix('#fffdf8', '#f29eb6', ss(np.hypot(P_[:, 0], P_[:, 2]), .150, .160)))], .0045, tris_max=900); r = R0(2); out = []
    for k in range(3):
        a = k*2.094+.5; c = np.array([math.cos(a)*.075, .036, math.sin(a)*.065]); out += [brick(c+np.array([r.uniform(-.022, .022), r.uniform(-.006, .016), r.uniform(-.018, .018)]), .020, .015, .017, .32, (r.uniform(-40, 40), r.uniform(0, 180), r.uniform(-40, 40))) for _ in range(6)]
    return [d, facet('mau', out, CLEARSUG)]
@P('banhcun')
def f():   # bát bánh quy riêng của Cún Bơ
    bone = lambda c, yw: [cap((c[0]-.03*math.cos(yw), c[1], c[2]-.03*math.sin(yw)), (c[0]+.03*math.cos(yw), c[1], c[2]+.03*math.sin(yw)), .014)]+[ball((c[0]+s*.036*math.cos(yw)+q*.014*math.sin(yw), c[1], c[2]+s*.036*math.sin(yw)-q*.014*math.cos(yw)), .016) for s in (-1, 1) for q in (-1, 1)]
    return sculpt('bat', [(lathe([(0, 0), (.105, 0), (.12, .015), (.105, .07), (.09, .07), (.088, .045), (0, .04)]), '#4a94b0'), ([bone((-.02, .07, .01), .3), bone((.03, .082, -.02), 1.4), bone((.0, .095, .03), 2.3)], '#e2a860')], .0052, tris_max=1500)
@P('banchai')
def f():   # ly bàn chải và ống kem
    b = []
    for x, z, c, t in ((-.03, 0, '#f27a9a', -.05), (.02, .015, '#3a94c4', .04), (.0, -.03, '#f2b84c', .0)): b += [(cap((x, .03, z), (x+t, .25, z), .0085), c), (box((x+t*1.05+.0, .262, z+.004), .011, .028, .010, .005), '#ffffff'), (box((x+t*1.05, .262, z+.016), .010, .024, .009, .004), '#bfe8f4')]
    return sculpt('ban', [(lathe([(0, 0), (.055, 0), (.066, .13), (.060, .13), (.05, .012), (0, .012)]), lambda P_, n: mix('#8cd0dc', '#fffaf0', (np.sin(P_[:, 1]*95) > .2)*1.0))]+b+[(box((.115, .022, .03), .032, .020, .075, .014, (0, 12, 0)), '#fffaf0'), (box((.115, .030, .03), .024, .014, .05, .010, (0, 12, 0)), '#5fb88c'), (cyl((.133, .022, .108), (.138, .022, .135), .015, .013), '#e8604c')], .0052, tris_max=2300)
P.run()
