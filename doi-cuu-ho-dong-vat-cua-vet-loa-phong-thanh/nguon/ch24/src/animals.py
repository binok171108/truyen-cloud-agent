import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
import beast
_sn = beast.snapshot
def _views(p, o, **k): _sn(p, o, **k); [_sn(p.replace('_shots/', '_shots/v_').replace('.png', f'_{i}.png'), o, size=420, elev=e, azim=z) for i, (e, z) in enumerate(((8, 0), (14, 50), (10, 88), (60, 20)))]
if 'VIEWS' in os.environ: beast.snapshot = _views
A = Beasts('/home/user/book/ch24')
# Axolotl (Ambystoma mexicanum), đầu hướng +x, chân chạm y = 0. Đầu dẹt rộng, mắt nhỏ KHÔNG mí, mỗi bên ba nhánh mang lông vũ, vây mỏng từ lưng tới đuôi, tay bốn ngón, chân năm ngón.
VA, KH, CT = (.050, .031), (.047, .018, .043), (.058, .0055, .054); HO, GO, CC = (-.036, .030), (-.032, .017, .040), (-.045, .0055, .051)
DX = [-.045, -.078, -.112]; YB = .036
MG = [((.070, .0580, .0235), (-.30, .88, .48), .056), ((.067, .0500, .0290), (-.50, .40, .80), .060), ((.066, .0420, .0285), (-.62, -.06, .80), .052)]   # gốc, hướng, chiều dài của ba nhánh mang
def joints(big=False, ho=False):
    J = dict(root=(None, (0, 0, 0)), than=('root', (0, YB, 0)), dau=('than', (.064, .042, 0)), ham=('dau', (.080, .0390, 0)))
    if ho: J['vay'] = ('than', (-.060, YB, 0))
    else: J.update(duoi1=('than', (DX[0], YB, 0)), duoi2=('duoi1', (DX[1], YB, 0)), duoi3=('duoi2', (DX[2], YB, 0)))
    for q, s in (('A', 1), ('B', -1)):
        J['vai'+q] = ('than', (*VA, s*.022)); J['hong'+q] = ('than', (*HO, s*.018))
        for i, (o, d, L) in enumerate(MG): J[f'mang{q}{i+1}'] = ('dau', (o[0], o[1], s*o[2]))
    if big: J.update(tay=('vaiA', (KH[0], KH[1], KH[2])), ngon=('tay', (CT[0]+.004, CT[1], CT[2])), mam=('vaiA', (KH[0], KH[1], KH[2])))
    return J
PAL = dict(
    nau=dict(a='#6c5236', b='#8c6e48', bung='#c8a878', dom='#3c2c24', vang='#ffd450', cuong='#8c5650', soi='#b42c48', soi2='#f0687c', vay='#7e6540', vay2='#c4a668', iris='#e0aa38', ring='#5a4630'),
    hong=dict(a='#ffb4bc', b='#ffd0d0', bung='#fff0ea', dom='#ff9cae', vang='#fff4dc', cuong='#ff9cae', soi='#e8304e', soi2='#ff7088', vay='#ffc0c8', vay2='#ffe8e6', iris='#4a2430', ring='#ffc8cc'),
    ho=dict(a='#35505a', b='#47666c', bung='#8ca49c', dom='#f6c83a', vang='#ffe48a', cuong='#56707a', soi='#a8405c', soi2='#e87c90', vay='#567880', vay2='#9cc0bc', iris='#e0aa38', ring='#2c4048'))
def ym(P): return .0392+.0075*ss(np.abs(P[:, 2]), .016, .034)-.0015*ss(P[:, 0], .10, .135)       # đường miệng: hai mép cong lên như cười
def con(F, kind, big=False, ho=False):
    c_ = PAL[kind]; T = 1.15 if big else 1.0
    def da(P, n, fr=1.0):    # da trơn: nền, mảng sẫm, đốm vàng li ti, bụng sáng
        k = mix(c_['a'], c_['b'], ss(nz3(P, 60, 3, 2), -.4, .6)); k = mix(k, c_['b'], ss(n[:, 1], .5, 1)*.35)
        if kind == 'ho': k = over(k, c_['dom'], ss(nz3(P, 66, 9)+.25*nz3(P, 160, 4), .20, .32)*.95)
        else: k = over(k, c_['dom'], ss(nz3(P, 105, 5, 2), .16, .42)*(.62 if kind == 'nau' else .28)); k = over(k, c_['vang'], ss(nz3(P, 430, 8), .60, .72)*(.95 if kind == 'nau' else .25)*fr)
        k = mix(k, c_['bung'], ss(-n[:, 1], .25, .9)*.85); return shade(k, n, '#5a4458' if kind != 'hong' else '#e88ca0', .22)
    def suon(P, n):   # rãnh sườn mờ
        k = da(P, n); r = ss(np.cos((P[:, 0]+.002)*2*math.pi/.0135), .72, 1.0)*ss(-np.abs(P[:, 0]-.006), -.040, -.028)*ss(-np.abs(P[:, 1]-.036), -.017, -.008); return mix(k, c_['dom'] if kind != 'hong' else '#f08ca0', r*.38)
    # thân mềm + gốc đuôi, uốn theo ba khớp đuôi
    torso = [ell((.030, .0365, 0), .040, .0225, .0245), ell((-.012, .0360, 0), .044, .0225, .0245), cap((-.040, .0355, 0), (-.085, .0350, 0), .0165, .0088), cap((-.085, .0350, 0), (-.146, .0350, 0), .0088, .0030)]
    names = ['than', 'duoi1', 'duoi2', 'duoi3']; W = None if ho else chain(names, 0, [-.025]+DX)
    F.part('than', field(torso, k=.012), suon, 'than', weights=W, tris=int(1150*T), voxel=.0021, density=1.0)
    def fin(P):   # vây mỏng chạy từ lưng tới chót đuôi, có cả mép dưới đuôi
        x = P[:, 0]; t = np.clip((.030-x)/.185, 0, 1); top = .050+.0215*ss(t, .02, .55)*(1-ss(t, .70, 1.0)*.35)-.034*ss(t, .80, 1.0)**2+.0012*np.sin(x*260); bot = .035-.0225*ss(t, .42, .68)+.022*ss(t, .78, 1.0)**2; d = np.maximum(np.maximum(P[:, 1]-top, bot-P[:, 1]), np.maximum(x-.034, -.156-x)); return np.maximum(d*.75, np.abs(P[:, 2])-(.0024-.0009*ss(np.abs(P[:, 1]-.035), .01, .035)))
    def cfin(P, n):
        e = np.abs(P[:, 1]-.035); k = mix(c_['vay'], c_['vay2'], ss(e, .012, .034)); k = mix(k, c_['dom'], ss(np.sin((P[:, 0]*1.0+e*.55)*520), .55, 1)*.30); return over(k, c_['vang'] if kind == 'nau' else c_['vay2'], ss(nz3(P, 400, 8), .60, .72)*.7)
    F.part('vay', field([sdf(fin)]), cfin, 'vay' if ho else 'than', weights=W, tris=int(620*T), voxel=.0016, box=((-.160, .008, -.005), (.038, .076, .005)), cull=False, occl=False, density=1.0)
    # đầu dẹt rộng, tách hàm dưới theo đường cười
    hd = field([ell((.094, .0445, 0), .037, .0215, .0365), ell((.112, .0425, 0), .027, .0170, .0310), ell((.066, .0410, 0), .026, .0215, .0270)], k=.014)
    ngoai = lambda P: np.minimum(P[:, 0]-.080, 1)      # phần miệng nằm trước khớp hàm
    def md(P, n):
        k = da(P, n, .7); k = over(k, '#ff8c98' if kind != 'ho' else c_['b'], ss(1-np.hypot((P[:, 0]-.108)/.012, (P[:, 1]-.049)/.0075), 0, .9)*(np.abs(P[:, 2]) > .020)*(.55 if kind == 'hong' else .30))
        k = over(k, '#4a2c34' if kind != 'hong' else '#c84a64', ss(-np.abs(P[:, 1]-ym(P)), -.00150, -.00055)*(P[:, 0] > .0815)*ss(hd(P), -.0024, -.0010))
        for s in (1, -1): k = over(k, '#5a3a3c' if kind != 'hong' else '#e07088', ss(-np.hypot(P[:, 0]-.1345, np.hypot(P[:, 1]-.0470, P[:, 2]-s*.0085)), -.0021, -.0012))   # lỗ mũi
        return k
    trong = lambda P, n: ss(-hd(P), .0010, .0022)
    F.part('dau', lambda P: np.maximum(hd(P), np.minimum(np.minimum(P[:, 0]-.0790, ym(P)-P[:, 1]), .02) if 0 else -np.maximum(-(P[:, 0]-.0790), P[:, 1]-ym(P))), lambda P, n: over(md(P, n), '#f07c8c', trong(P, n)*(P[:, 1] < ym(P)+.0012)), 'dau', tris=int(1150*T), voxel=.0016, density=1.9)
    F.part('ham', lambda P: np.maximum(np.maximum(hd(P), .0775-P[:, 0]), P[:, 1]-ym(P)+.0001), lambda P, n: over(md(P, n), '#ff98a4', trong(P, n)*(P[:, 1] > ym(P)-.0012)), 'ham', tris=int(520*T), voxel=.0016, density=1.6, box=((.070, .020, -.045), (.148, .052, .045)), cull=False, occl=False)
    F.part('co', field([ell((.074, .0375, 0), .017, .0150, .0215)]), lambda P, n: '#f07c8c' if 0 else mix('#e8707f', '#ff98a4', ss(n[:, 0], 0, 1)), 'dau', tris=130, voxel=.0024, density=.5, occl=False)
    for s in (1, -1): eye3(F, (.1125, .0575, s*.0240), .0066 if not ho else .0070, 'dau', c_['iris'], s, ring=c_['ring'], look=(.45, .25), tris=230)
    # sáu nhánh mang như lông vũ: cuống mềm, sợi xếp hai bên
    for s, q in ((1, 'A'), (-1, 'B')):
        for i, (o, d, L) in enumerate(MG):
            if ho: L = L*.62
            o = np.array([o[0], o[1], s*o[2]]); d = np.array([d[0], d[1], s*d[2]]); d /= np.linalg.norm(d); N = np.array([.93, .12, s*.36]); f = np.cross(d, N); f /= np.linalg.norm(f); f *= (1 if f[1] > 0 else -1); bend = np.array([-.20, .30, 0])
            g = lambda t: o+d*L*t+bend*L*.55*t*t; pr = [cap(tuple(g(a)-d*(.006 if a == 0 else 0)), tuple(g(b)), .0062-.0040*a, .0062-.0040*b) for a, b in ((0, .35), (.35, .70), (.70, 1.0))]; n_ = 8 if big else 7
            for k in range(n_):
                t = .20+.80*k/(n_-1); l = L*(.30+.10*math.sin(math.pi*t))*(1.08-.45*t)
                for u in (1, -1): e = g(t)+(f*u*.86+d*.62)*l; pr.append(cap(tuple(g(t)), tuple(e), .0030 if not big else .0026, .0014))
            def cm(P, n, o=o, d=d, f=f, L=L):
                h = np.abs((P-o) @ f); t = (P-o) @ d/L; k = mix(c_['soi'], c_['soi2'], ss(h, .004, .017)); k = mix(k, c_['soi2'], ss(n[:, 0]*.5+n[:, 1]*.6, .2, 1)*.35); return mix(k, c_['cuong'], ss(-h, -.0062, -.0030)*(1-.75*ss(t, .35, 1.0))*.9)
            F.part('mang', field(pr, k=.0012), cm, f'mang{q}{i+1}', tris=(720 if big else 480 if not ho else 260), voxel=.00125 if not ho else .0013, cull=False, occl=False, density=.85, tint=(.72, .42, .50))
        # tay bốn ngón, chân năm ngón
        S1 = (VA[0], VA[1], s*.022); K1 = (KH[0], KH[1], s*KH[2]); C1 = (CT[0], CT[1], s*CT[2]); H1 = (HO[0], HO[1], s*.017); G1 = (GO[0], GO[1], s*GO[2]); D1 = (CC[0], CC[1], s*CC[2])
        tay = [cap(K1, C1, .0078, .0060), ell((C1[0]+.003, C1[1]-.0008, C1[2]), .0098, .0043, .0092)]; ngt = [cap((C1[0]+.004, C1[1]-.001, C1[2]), (C1[0]+.004+math.cos(a)*.0185, .0024, C1[2]+s*math.sin(a)*.0185), .0032, .0018) for a in np.radians([-46, -10, 26, 62])]
        up = [cap(S1, K1, .0108, .0086)]
        if big and s > 0:
            F.part('tay', field(up, k=.004), da, 'vaiA', tris=360, voxel=.0016, cull=False)
            F.part('tay', field(tay, k=.006), lambda P, n: mix(da(P, n), '#e8b088', .18), 'tay', tris=360, voxel=.0015, cull=False); F.part('tay', field(ngt, k=.002), lambda P, n: mix(da(P, n), '#e8b088', .30), 'ngon', tris=420, voxel=.0012, cull=False, occl=False, density=.9)
            F.part('mam', field([ell((K1[0]+.0022, K1[1]-.0040, K1[2]+.0030), .0094, .0094, .0094)]), lambda P, n: mix('#e89a84', '#ffd0b4', ss(n[:, 1]+n[:, 2]*.4, -.3, 1)), 'mam', tris=200, voxel=.0014, cull=False, occl=False)
        else: F.part('tay', field(up+tay+ngt, k=.0035), da, 'vai'+q, tris=int(560*T), voxel=.0015, cull=False)
        F.part('chan', field([cap(H1, G1, .0115, .0088), cap(G1, D1, .0082, .0060), ell((D1[0]-.002, D1[1]-.0008, D1[2]), .0098, .0043, .0096)]+[cap((D1[0]-.002, D1[1]-.001, D1[2]), (D1[0]-.002+math.cos(a)*.0180, .0024, D1[2]+s*math.sin(a)*.0180), .0031, .0017) for a in np.radians([-8, 27, 62, 97, 132])], k=.0035), da, 'hong'+q, tris=int(600*T), voxel=.0015, cull=False)
ar = dict(tall=.13, reach=.165, azim=38, elev=16)
@A('axo', joints(), **ar, q=70)
def f(F): con(F, 'nau')
@A('axohong', joints(), **ar, q=70)
def f(F): con(F, 'hong')
@A('axoto', joints(True), **ar, q=58)
def f(F): con(F, 'nau', big=True)
@A('hohang', joints(ho=True), **ar, tex=512, q=78)
def f(F): con(F, 'ho', ho=True)
A.run()
