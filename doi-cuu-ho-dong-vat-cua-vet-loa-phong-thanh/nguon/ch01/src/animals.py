import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch01')
# Chim ruồi đuôi hung (Amazilia tzacatl) đang đứng giữa trời, mỏ hướng +x
J = dict(root=(None, (0, 0, 0)), than=('root', (-.005, .165, 0)), dau=('than', (.050, .222, 0)), duoi=('than', (-.052, .100, 0)), vaiA=('than', (.012, .196, .034)), coA=('vaiA', (.012, .198, .072)), vaiB=('than', (.012, .196, -.034)), coB=('vaiB', (.012, .198, -.072)))
@A('chimruoi', J, tall=.34, reach=.27, azim=-32)
def f(F):
    G0, G1, TH, BE, RU, RU1 = '#2fae6a', '#14705c', '#5ee07a', '#c8c0b4', '#c8643a', '#8a3c2c'
    ax = np.array([.62, .78, 0])                                  # trục thân: đuôi dưới, đầu trên
    def lung(P, n):      # lưng xanh ánh đồng, bụng xám tro, họng xanh lấp lánh
        back = plume(P, G0, G1, 104, dirv=(-.6, -.8, 0)); back = mix(back, '#e8c860', ss(n[:, 1]+n[:, 2]*.3, .55, 1.1)*.42); w = (P-np.array([-.005, .165, 0])) @ np.array([.78, -.62, 0]); e = ss(w+.004*nz3(P, 120, 4), -.002, .012)[:, None]; bel = plume(P, BE, '#9a9088', 92, dirv=(-.6, -.8, 0)); return back*(1-e)+bel*e
    F.part('than', field([ell((-.006, .164, 0), .036, .062, .038, (0, 0, -38)), ell((.022, .194, 0), .034, .040, .036, (0, 0, -38)), ell((-.036, .118, 0), .022, .034, .022, (0, 0, -42))], k=.022), lung, 'than', tris=1700, voxel=.0020, tint=(.55, .62, .60))
    def dau(P, n):
        c = plume(P, G0, G1, 128, dirv=(-1, -.3, 0)); c = mix(c, '#f0d870', ss(n[:, 1], .5, 1)*.35); t = ss(.226-P[:, 1]+(P[:, 0]-.05)*.25+.002*nz3(P, 160), -.003, .004)[:, None]; g = plume(P, TH, '#1f9a58', 110, dirv=(-.7, -.7, 0), amt=.75, hi=.55); c = c*(1-t)+g*t; return over(c, '#f4f0e4', soft(np.hypot((P[:, 0]-.050)*1.2, P[:, 1]-.2440)-.0052, .0010)*(np.abs(P[:, 2]) > .02))
    F.part('dau', field([ell((.066, .236, 0), .034, .031, .031), ell((.045, .212, 0), .030, .032, .031, (0, 0, -30))], k=.018), dau, 'dau', tris=1300, voxel=.0017, tint=(.55, .62, .60), density=1.3)
    F.part('mo', field([cap((.092, .235, 0), (.150, .240, 0), .0082, .0044), cap((.150, .240, 0), (.206, .246, 0), .0044, .0020)], k=.004), lambda P, n: mix(mix('#e85a5c', '#ff9a8a', ss(n[:, 1], 0, 1)), '#4a2c34', np.maximum(ss(P[:, 0], .176, .196), ss(np.abs(P[:, 1]-.2352-(P[:, 0]-.092)*.09)*-1, -.0010, -.0002)*.6*(P[:, 0] > .096))), 'dau', tris=420, voxel=.0012, density=1.4)
    for s in (1, -1): eye3(F, (.074, .2425, s*.0255), .0118, 'dau', '#3a2420', s, ring='#1c4a3c', look=(.3, .2))
    for k, (a, L) in enumerate(((-26, .070), (-13, .078), (0, .082), (13, .078), (26, .070))):   # đuôi hung xòe quạt
        d = np.array([-.62, -.78, 0]); z = math.sin(math.radians(a)); o = np.array([-.054, .100, 0]); p1 = o+d*.012; p2 = o+d*L+np.array([0, 0, z*L*.75]); m = (p1+p2)/2; mid = p1*.35+p2*.65
        F.part('duoi', field([cap(tuple(p1), tuple(mid), .0062, .0105), cap(tuple(mid), tuple(p2), .0105, .0080)], k=.006, clip=lambda P, m=m: np.abs((P-m) @ np.array([.78, -.62, 0]))-.0026-.0004*abs(k-2)), lambda P, n, p1=p1, p2=p2: (lambda t: over(mix(mix(RU, '#f09a5c', ss(n[:, 0]+n[:, 1]*.4, -.2, 1)*.5), '#4a2430', ss(t, .86, .94)), RU1, ss(-np.abs((P-p1) @ np.cross((p2-p1)/np.linalg.norm(p2-p1), [.78, -.62, 0])), -.0012, -.0004)*.6))(((P-p1) @ (p2-p1))/((p2-p1) @ (p2-p1))), 'duoi', tris=260, voxel=.0014, occl=False, cull=False)
    for s, a, b in ((1, 'vaiA', 'coA'), (-1, 'vaiB', 'coB')):   # cánh: phần vai ngắn, phần "bàn tay" rất dài
        def vai(P, n): c = plume(P, G0, G1, 100, dirv=(0, 0, s)); return mix(c, '#e8d060', ss(n[:, 1], .4, 1)*.3)
        F.part('vai', field([ell((.010, .197, s*.050), .021, .0075, .030), ell((.014, .198, s*.074), .017, .0065, .018)], k=.010), vai, a, tris=420, voxel=.0015, cull=False)
        def canh(P, n, s=s):
            z = np.abs(P[:, 2])-.070; x = P[:, 0]-.018; r = np.hypot(z+.02, x*1.3); th = np.arctan2(-x, z+.02); ln = np.abs(((th*13) % 1)-.5); c = mix('#4a4466', '#8c84ac', ss(-x, -.01, .05)); c = mix(c, '#c8c4dc', ss(ln, .36, .50)*.55); c = mix(c, '#2c2844', ss(-ln, -.06, -.01)*.5); c = mix(c, '#3f9a78', ss(-r, -.052, -.030)*.85); return over(c, '#2a2440', ss(x, .000, .006)*.8)
        def shape(P, s=s):    # lưỡi cánh thon cong về sau
            z = (np.abs(P[:, 2])-.066)/.172; x = P[:, 0]; lead = .026-.030*np.clip(z, 0, 1)**2.2; tr = lead-.048*np.sqrt(np.clip(1-(np.clip(z, 0, 1)-.24)**2*1.35, 0, 1))*np.clip(1.06-np.clip(z, 0, 1)**3.4, 0, 1); d = np.maximum(np.maximum(x-lead, tr-x), np.maximum(-z, z-1)*.172); return np.maximum(d*.8, np.abs(P[:, 1]-.198-.006*np.sin(np.clip(z, 0, 1)*2.6))-.0019)
        F.part('canh', field([sdf(shape)]), canh, b, tris=620, voxel=.0016, box=((-.05, .185, min(s*.060, s*.245)), (.05, .215, max(s*.060, s*.245))), cull=False, occl=False, density=1.3)
        F.part('chan', field([cap((-.006, .128, s*.013), (.010, .120, s*.014), .0042, .0030)] + [cap((.010, .120, s*.014), (.019+k*.001, .115-abs(k)*.002, s*.014+k*.006), .0026, .0016) for k in (-1, 0, 1)], k=.003), '#5a4650', 'than', tris=140, voxel=.0012, cull=False)
A.run()
