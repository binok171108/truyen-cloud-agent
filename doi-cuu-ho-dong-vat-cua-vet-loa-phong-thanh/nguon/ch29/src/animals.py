import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
import beast
_sn = beast.snapshot
def _views(p, o, **k): _sn(p, o, **k); [_sn(p.replace('_shots/', '_shots/v_').replace('.png', f'_{i}.png'), o, size=420, elev=e, azim=z) for i, (e, z) in enumerate(((8, 0), (14, 50), (10, 88), (60, 20)))]
if 'VIEWS' in os.environ: beast.snapshot = _views
A = Beasts('/home/user/book/ch29')
# Ếch gỗ (Rana sylvatica) ngồi co, đầu hướng +x: nâu nhạt, "mặt nạ" sẫm qua mắt, vạch trắng ở hàm, vạch sáng giữa lưng, bụng kem
HO, GO, CO = (-.078, .054, .036), (-.008, .046, .084), (-.090, .020, .088); VA, KH, TA = (.050, .052, .044), (.034, .030, .072), (.064, .0075, .068)
MA = (.094, .1080, .0370)
J = dict(root=(None, (0, 0, 0)), than=('root', (-.050, .030, 0)), dau=('than', (.056, .080, 0)), hong=('dau', (.088, .066, 0)))
for q, s in (('A', 1), ('B', -1)):
    p = lambda c, s=s: (c[0], c[1], s*c[2])
    J.update({'dui'+q: ('than', p(HO)), 'cang'+q: ('dui'+q, p(GO)), 'ban'+q: ('cang'+q, p(CO)), 'tay'+q: ('than', p(VA)), 'mi'+q: ('dau', p(MA)), 'duc'+q: ('dau', p(MA)), 'tui'+q: ('dau', (.062, .064, s*.046))})
JM = dict(J, tim=('than', (.036, .074, .036)), gan=('than', (.006, .070, .034)), ruot=('than', (-.028, .070, .034)), bang=('than', (.002, .078, .034)))
CAV = field([ell((.003, .0785, .031), .052, .0315, .045)])
def ech(F, mo=False, suong=False, T=1.0, anh=False):   # anh = chỉ để chụp ảnh cho Bảng Tin: mở mắt, không túi kêu
    U = .0021 if suong else 0
    def nen(P, n):   # da nâu hồng lấm tấm, vạch sáng giữa lưng, hai gờ bên lưng, bụng kem
        k = mix('#a8714a', '#d49c68', ss(nz3(P, 46, 3, 2), -.5, .6)); k = mix(k, '#e8b888', ss(n[:, 1], .5, 1)*.30); k = over(k, '#5c3a2c', ss(nz3(P, 78, 9)+.3*nz3(P, 190, 4), .34, .46)*.62*ss(n[:, 1], -.1, .35))
        k = over(k, '#f6dcae', ss(-np.abs(P[:, 2]), -.0046, -.0026)*ss(n[:, 1], .2, .5)*.85); rg = np.abs(np.abs(P[:, 2])-(.036-.10*np.clip(-P[:, 0]-.02, 0, .1))); k = over(k, '#f0c48c', ss(-rg, -.0040, -.0018)*ss(-P[:, 0], -.052, -.040)*ss(n[:, 1], .1, .4)*.8); k = over(k, '#6c4430', ss(-np.abs(rg-.0062), -.0024, -.0010)*ss(-P[:, 0], -.052, -.040)*ss(n[:, 1], .0, .3)*.5)
        w = ss(-n[:, 1]+nz3(P, 60, 6)*.25, .05, .50)*ss(-P[:, 1], -.066, -.046); return mix(k, '#fff3dc', w*.95)
    def bang(P, n):   # phủ sương: xanh băng, bông tuyết li ti
        k = mix('#8fbfe0', '#dcf0fb', ss(nz3(P, 60, 3, 2), -.5, .5)); k = mix(k, '#ffffff', ss(n[:, 1]+nz3(P, 130, 5)*.6, .35, .95)*.9); k = over(k, '#ffffff', ss(nz3(P, 330, 8), .50, .62)*.9); return over(k, '#5f93bc', ss(np.cos(np.arctan2(P[:, 1]-.07, P[:, 0])*9+nz3(P, 30, 7)*5), .95, .995)*.45)
    col = bang if suong else nen; f0 = lambda pr, k: (lambda g: (lambda P: g(P)-U))(field(pr, k=k))
    torso = f0([ell((-.054, .060, 0), .060, .043, .054, (0, 0, 12)), ell((.004, .0715, 0), .064, .050, .058, (0, 0, 10)), ell((.050, .068, 0), .038, .038, .047)], .022)
    if mo:
        cav = (lambda P: CAV(P)-U) if suong else CAV; body = lambda P: np.maximum(torso(P), -cav(P))
        def cb(P, n):
            k = col(P, n)
            if suong: return k
            e = CAV(P); t = torso(P); k = over(k, '#f0c08c', ss(-np.abs(e), -.0040, -.0028)*ss(t, -.0050, -.0020)); return over(k, mix('#f0b494', '#ffe8d0', ss(P[:, 1], .050, .100)), ss(-e, -.0016, -.0004)*ss(-t, .0010, .0026))
        F.part('than', body, cb, 'than', tris=int(1900*T), voxel=.0019, density=1.2)
    else: F.part('than', torso, col, 'than', tris=int(1500*T), voxel=.0021, density=1.2)
    hd = f0([ell((.082, .0860, 0), .046, .0330, .0480, (0, 0, -6)), ell((.118, .0800, 0), .028, .0215, .0310, (0, 0, -10)), ell((MA[0]-.002, .099, .030), .021, .016, .015), ell((MA[0]-.002, .099, -.030), .021, .016, .015)], .014)
    def cd(P, n):
        k = col(P, n)
        if suong: return k
        x, y, z = P[:, 0], P[:, 1], np.abs(P[:, 2]); ym = .0700+.010*ss(-x, -.150, -.060)*0-.05*np.clip(.075-x, 0, 1)*.5
        yc = .0880+(x-.09)*.10; hw = .0060+.0085*ss(-x, -.128, -.080); k = over(k, '#3c241e', ss(hw-np.abs(y-yc), -.0008, .0016)*ss(z, .014, .020)*ss(x, .040, .052))
        k = over(k, '#fffaf0', ss(.0040-np.abs(y-(yc-hw-.0052)), -.0006, .0010)*ss(z, .010, .018)); k = over(k, '#fff3dc', ss(-(y-(yc-hw-.0100)), -.0006, .0012)); k = over(k, '#6a3c30', ss(-np.abs(y-(yc-hw-.0100)), -.0014, -.0004)*.85*ss(x, .052, .062))
        for s in (1, -1): k = over(k, '#3a2420', ss(-np.hypot(x-.1385, np.hypot(y-.0880, P[:, 2]-s*.0110)), -.0026, -.0015))
        k = over(k, '#c88a5c', ss(-np.hypot(x-.062, y-.0850), -.0085, -.0070)*(z > .03)*.55); return k
    F.part('dau', hd, cd, 'dau', tris=int(1250*T), voxel=.0018, density=1.8)
    F.part('hong', f0([ell((.088, .0650, 0), .036, .0165, .0350)], .01), (lambda P, n: mix('#f2dcbc', '#fff8e8', ss(n[:, 0], -.3, .8))) if not suong else col, 'hong', tris=int(320*T), voxel=.0022, density=.9, occl=False)
    for s, q in ((1, 'A'), (-1, 'B')):
        p = lambda c, d=(0, 0, 0): (c[0]+d[0], c[1]+d[1], s*(c[2]+d[2])); ph = np.array([s*0+0, 0, 0])
        def ck(P, n, s=s):   # chân có vằn ngang
            k = col(P, n)
            if suong: return k
            return over(k, '#5c3a2c', ss(np.sin(P[:, 0]*170+P[:, 2]*s*40), .55, .85)*.55*ss(n[:, 1], -.2, .4))
        F.part('dui', f0([cap(p(HO), p(GO), .0235, .0165), ell(p(HO, (.018, .002, .012)), .032, .024, .020, (0, -s*32, 0))], .012), ck, 'dui'+q, tris=int(460*T), voxel=.0020, density=1.0, cull=False)
        F.part('cang', f0([cap(p(GO), p((-.050, .034, .090)), .0150, .0140), cap(p((-.050, .034, .090)), p(CO), .0140, .0085)], .006), ck, 'cang'+q, tris=int(400*T), voxel=.0018, cull=False)
        mid = (-.046, .0085, .100); F.part('ban', f0([cap(p(CO), p(mid), .0088, .0065)]+[cap(p(mid), (mid[0]+math.cos(a)*L, .0040, s*(mid[2]+math.sin(a)*L)), .0044, .0026) for a, L in ((-.42, .040), (-.12, .054), (.14, .060), (.44, .048), (.85, .034))]+[ell((mid[0]+math.cos(a)*L, .0040, s*(mid[2]+math.sin(a)*L)), .0044, .0034, .0044) for a, L in ((-.42, .040), (-.12, .054), (.14, .060), (.44, .048), (.85, .034))]+[ell(p((mid[0]+.018, .0045, mid[2]+.002)), .024, .0024, .013)], .003), col, 'ban'+q, tris=int(640*T), voxel=.0015, cull=False, occl=False)
        F.part('tay', f0([cap(p(VA), p(KH), .0165, .0112), cap(p(KH), p(TA), .0112, .0078)]+[cap(p(TA), (TA[0]+math.cos(a)*L, .0040, s*(TA[2]+math.sin(a)*L)), .0044, .0028) for a, L in ((-.75, .022), (-.15, .028), (.45, .027), (1.1, .021))]+[ell((TA[0]+math.cos(a)*L, .0042, s*(TA[2]+math.sin(a)*L)), .0044, .0036, .0044) for a, L in ((-.75, .022), (-.15, .028), (.45, .027), (1.1, .021))], .005), ck, 'tay'+q, tris=int(620*T), voxel=.0016, cull=False)
        e = (MA[0], MA[1], s*MA[2]); duc = lambda P, n, s=s: over(mix('#b8d4e6', '#ffffff', ss(n[:, 1]+n[:, 2]*s*.6, -.5, .9)), '#9cbcd2', ss(-np.hypot(P[:, 0]-MA[0]-.002, P[:, 1]-MA[1]), -.0088, -.0060)*.55)
        if suong:
            F.part('mi', field([ell((e[0], e[1], e[2]-s*.0036), .0232, .0230, .0152)]), bang, 'dau', tris=200, voxel=.0024, cull=False, occl=False); F.part('duc', field([ell(e, .0182, .0182, .0160)]), duc, 'dau', tris=200, voxel=.0022, cull=False, occl=False)
        else:
            eye3(F, e, .0172, 'dau', '#b87828', s, ring='#c89060', look=(.30, .20), tris=300)
            if anh: continue
            F.part('duc', field([ell(e, .0186, .0186, .0164)]), duc, 'duc'+q, tris=200, voxel=.0022, cull=False, occl=False)
            F.part('mi', field([ell((e[0], e[1]+.0004, e[2]), .0204, .0200, .0184)]), lambda P, n, e=e: over(mix('#b47c52', '#dca874', ss(n[:, 1], -.5, .8)), '#5a382c', ss(-np.abs(P[:, 1]-e[1]+.008), -.0018, -.0007)), 'mi'+q, tris=200, voxel=.0022, cull=False, occl=False)
            if not mo: F.part('tui', field([ell((.062, .062, s*.054), .023, .021, .017)]), lambda P, n: mix('#e8d0b4', '#fff6e6', ss(n[:, 1]+n[:, 0]*.3, -.6, .7)), 'tui'+q, tris=200, voxel=.0024, density=.7, cull=False, occl=False)
    if mo and not suong:
        def tim(P, n): k = mix('#c4283c', '#ff6a6a', ss(n[:, 1]+n[:, 2]*.5, -.3, 1.1)); return over(k, '#8c1c34', ss(-np.abs(P[:, 1]-.0800), -.0014, -.0005)*.6)
        F.part('tim', field([ell((.0355, .0705, .038), .0120, .0125, .0110, (0, 0, 14)), ell((.0290, .0835, .038), .0078, .0070, .0078), ell((.0425, .0840, .038), .0078, .0070, .0078), cap((.0360, .083, .037), (.0370, .0965, .034), .0040, .0034)], k=.0035), tim, 'tim', tris=560, voxel=.0011, density=1.8, cull=False, occl=False)
        gan = lambda P, n: mix('#8c3c30', '#d0745c', ss(n[:, 1]+n[:, 2]*.6+nz3(P, 90, 3)*.2, -.2, 1.2))
        F.part('gan', field([ell((.006, .0680, .036), .0165, .0140, .0120, (0, 0, -16)), ell((-.004, .0790, .034), .0140, .0115, .0110, (0, 0, 24)), ell((.012, .0800, .034), .0095, .0095, .0095)], k=.0022), gan, 'gan', tris=620, voxel=.0012, density=1.6, cull=False, occl=False)
        rt = [(-.018, .060, .044), (-.030, .058, .044), (-.040, .064, .042), (-.036, .072, .044), (-.024, .070, .046), (-.022, .080, .040), (-.034, .084, .038)]; F.part('ruot', field([cap(a, b, .0050, .0050) for a, b in zip(rt[:-1], rt[1:])], k=.0012), lambda P, n: mix('#e88c94', '#ffd0c8', ss(n[:, 1]+n[:, 2]*.5, -.3, 1.1)), 'ruot', tris=520, voxel=.0012, density=1.3, cull=False, occl=False)
        R = np.random.default_rng(4); sh = []
        for k in range(30):   # những mảnh băng tròn cạnh nép sát vách, dưới da, quanh nội tạng: ở NGOÀI tế bào
            a = 2*math.pi*k/30; r0 = (.99, .90)[k % 2]*R.uniform(.97, 1.02); c = (.003+.0465*r0*math.cos(a), .0785+.0272*r0*math.sin(a), R.uniform(.033, .040)+(.004 if k % 2 else 0)); q = R.uniform(.0040, .0058); sh.append(box(c, q, q*R.uniform(.6, .9), q*.8, .0012, (R.uniform(-30, 30), R.uniform(-30, 30), R.uniform(0, 90))))
        F.part('bang', field(sh, k=.0004), lambda P, n: mix('#4fa4dc', '#d8f2ff', ss(n[:, 1]+n[:, 2]*.35-n[:, 0]*.3, -.5, 1.1)), 'bang', tris=1100, voxel=.0011, density=1.2, cull=False, occl=False)
ar = dict(tall=.16, reach=.17, azim=-28, elev=16)
@A('ech', J, **ar, q=80)
def f(F): ech(F)
@A('echmo', JM, **ar, q=80)
def f(F): ech(F, mo=True)
@A('suong', J, **ar, tex=512, q=72)
def f(F): ech(F, mo=True, suong=True, T=.85)
if 'ANH' in os.environ:   # ANH=1 bpy311 animals.py -- echanh, rồi xóa models/props/echanh.glb
    @A('echanh', J, **ar, tex=512, q=60)
    def f(F): ech(F, anh=True)
A.run()
