import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch07')
# Cá chuồn cánh vàng (họ Exocoetidae), đang lướt: đầu hướng +x, hai vây ngực xòe ngang, hai vây bụng nhỏ, đuôi chẻ thùy dưới dài hơn
Y = .100
J = dict(root=(None, (0, 0, 0)), than=('root', (0, Y, 0)), cuong=('than', (-.062, Y, 0)), duoi=('cuong', (-.118, Y, 0)), thuy=('duoi', (-.130, Y-.004, 0)), ham=('than', (.112, Y-.002, 0)),
         vaiA=('than', (.052, .110, .019)), canhA=('vaiA', (.052, .110, .021)), vaiB=('than', (.052, .110, -.019)), canhB=('vaiB', (.052, .110, -.021)),
         bungA=('than', (-.040, .084, .012)), bungB=('than', (-.040, .084, -.012)))
@A('cachuon', J, tall=.20, reach=.25, elev=30, azim=-34)
def f(F):
    NA, BL, TQ, SI, CR = '#1d4f9c', '#2f86d8', '#4cc8d8', '#e6f2fa', '#fff8ec'
    def da(P, n):      # lưng xanh thẫm, sọc ngọc bên hông, bụng bạc; vảy xếp hàng
        y = P[:, 1]-Y; up = plume(P, BL, NA, 96, dirv=(-1, 0, 0), amt=.55, hi=.30); up = mix(up, '#173f86', ss(n[:, 1], .55, 1)*.55); lo = plume(P, SI, '#b4cfe4', 96, dirv=(-1, 0, 0), amt=.40, hi=.35); lo = mix(lo, CR, ss(-n[:, 1], .1, .8)*.7)
        c = up*(1-ss(-y, -.004, .003)[:, None])+lo*ss(-y, -.004, .003)[:, None]; c = over(c, TQ, ss(-np.abs(y-.0012), -.0036, -.0014)*.95*(np.abs(P[:, 2]) > .006)); k = ss(P[:, 0], .070, .082)[:, None]; hd = mix(mix('#e8f4fa', '#ffffff', ss(-n[:, 1], 0, 1)), NA, ss(y+.35*(P[:, 0]-.1)*0, .006, .012)); hd = over(hd, BL, ss(-np.abs(y-.0095), -.004, -.001)*.8); c = c*(1-k)+hd*k
        g = np.abs(np.hypot((P[:, 0]-.092)*1.0, (y+.001)*.8)-.0195); c = over(c, '#8fb4d0', ss(-g, -.0016, -.0005)*(P[:, 0] < .084)*(y < .010)*(y > -.015))   # nắp mang
        return over(c, '#f8a8a0', soft(np.hypot(P[:, 0]-.108, (y+.0085)*1.2)-.0050, .0035)*.55)
    body = field([box((.022, Y, 0), .066, .0225, .0190, .017), ell((.082, Y+.001, 0), .048, .0225, .0200), ell((-.050, Y, 0), .052, .0190, .0150), cap((-.070, Y, 0), (-.122, Y, 0), .0125, .0078)], k=.016)
    F.part('than', body, da, 'than', tris=2300, voxel=.0020, tint=(.62, .68, .74), weights=chain(['than', 'cuong', 'duoi'], 0, [0.0, -.062, -.118]), density=1.2)
    F.part('ham', field([ell((.121, Y-.0075, 0), .0125, .0052, .0095)]), lambda P, n: mix('#f4f8fa', '#ffffff', ss(-n[:, 1], 0, 1)), 'ham', tris=200, voxel=.0014, cull=False)
    F.part('moi', field([cap((.1255, Y-.0028, .0052), (.1300, Y-.0024, 0), .0010, .0010), cap((.1300, Y-.0024, 0), (.1255, Y-.0028, -.0052), .0010, .0010), cap((.1255, Y-.0028, .0052), (.117, Y-.0056, .0112), .0010, .0007), cap((.1255, Y-.0028, -.0052), (.117, Y-.0056, -.0112), .0010, .0007)], k=.001), '#2c4a78', 'than', tris=160, voxel=.0009, cull=False, occl=False)
    for s in (1, -1): eye3(F, (.0985, Y+.0052, s*.0152), .0125, 'than', '#c88a2c', s, ring='#cfe6f2', look=(.25, .12))
    RA, FI, TI = '#fff0b0', '#ffc23c', '#e8862c'
    def fin(z0, L, x0, back, c0, w0, ymid, dih, th, s):    # tấm vây: mép trước cong về sau, giữa rộng, mút tròn
        def shp(P):
            z = np.clip((s*P[:, 2]-z0)/L, -.2, 1.2); q = np.clip(z, 0, 1); lead = x0-back*q**1.7; ch = w0+c0*np.sin(np.clip(q, 0, 1)**.80*math.pi*.80)*np.sqrt(np.clip(1-q**5, 0, 1)); tr = lead-ch-.0022*np.cos((s*P[:, 2]-z0)*0+q*42)*(q > .3); d = np.maximum(np.maximum(P[:, 0]-lead, tr-P[:, 0]), np.maximum(-z, z-1)*L); return np.maximum(d*.8, np.abs(P[:, 1]-ymid-dih*(q*L)-.10*L*q*(1-q)*.5)-th)
        return shp
    def vay(z0, L, x0, back, s, dots=True):
        def col(P, n):
            z = s*P[:, 2]-z0; q = np.clip(z/L, 0, 1); x = P[:, 0]-(x0+.004); th = np.arctan2(-x, z+.016); rays = np.abs(((th*11.5) % 1)-.5); c = mix('#3f9ad0', FI, ss(q, .02, .30)); c = mix(c, '#ffd868', ss(q, .25, .7)*.7); c = mix(c, RA, ss(rays, .34, .48)*.75); c = mix(c, TI, ss(-rays, -.07, -.01)*.45)
            if dots:
                r = np.hypot(x, z+.016); u, v = r*62, th*11.5; k = np.floor(u); d = np.hypot((u-k-.5)*.8, ((v+.5*(k % 2)) % 1)-.5); c = over(c, '#3a5a94', ss(-d, -.26, -.17)*ss(q, .22, .30)*ss(-q, -.93, -.86)*.85)
            lead = x0-back*q**1.7; return over(c, '#2a6cb4', ss(P[:, 0]-lead, -.0060, -.0032))
        return col
    for s, v, c, b in ((1, 'vaiA', 'canhA', 'bungA'), (-1, 'vaiB', 'canhB', 'bungB')):
        F.part('goc', field([ell((.045, .1095, s*.0195), .013, .0045, .0055)]), BL, v, tris=150, voxel=.0014, cull=False)
        z0, L = .019, .176
        F.part('vay', field([sdf(fin(z0, L, .060, .058, .062, .017, .1095, .16, .0016, s))]), vay(z0, L, .060, .058, s), c, tris=900, voxel=.0017, box=((-.10, .09, min(s*.012, s*.204)), (.075, .155, max(s*.012, s*.204))), cull=False, occl=False, density=1.5)
        F.part('bung', field([sdf(fin(.010, .078, -.034, .034, .030, .010, .0835, -.05, .0014, s))]), vay(.010, .078, -.034, .034, s, False), b, tris=320, voxel=.0014, box=((-.12, .065, min(s*.005, s*.095)), (-.02, .098, max(s*.005, s*.095))), cull=False, occl=False, density=1.2)
    def dep(pts, th): # tấm phẳng đứng (mặt phẳng xy)
        q = np.array(pts, float)
        def g(P):
            p = P[:, :2]; d = np.full(len(P), 1e9); ins = np.zeros(len(P), bool)
            for i in range(len(q)):
                a, b_ = q[i], q[(i+1) % len(q)]; e = b_-a; t = np.clip(((p-a) @ e)/(e @ e), 0, 1); d = np.minimum(d, np.linalg.norm(p-a-t[:, None]*e, axis=1)); ins ^= ((a[1] > p[:, 1]) != (b_[1] > p[:, 1])) & (p[:, 0] < (b_[0]-a[0])*(p[:, 1]-a[1])/(b_[1]-a[1]+1e-12)+a[0])
            return np.maximum(np.where(ins, -d, d)-.0015, np.abs(P[:, 2])-th)
        return g
    def duoi(o, tip):
        o, tip = np.array(o), np.array(tip); e = (tip-o)/np.linalg.norm(tip-o); w = np.array([-e[1], e[0]])
        def col(P, n): d = P[:, :2]-o; a, b_ = d @ e, d @ w; ray = np.abs(((np.arctan2(b_, a+.02)*14) % 1)-.5); c = mix('#2a78c8', '#58c4dc', ss(a, .01, .07)); c = mix(c, '#c4f0f4', ss(ray, .34, .48)*.6); return mix(c, '#1d4f9c', ss(-ray, -.08, -.01)*.4)
        return col
    F.part('thuyT', field([sdf(dep([(-.112, Y+.007), (-.135, Y+.016), (-.176, Y+.050), (-.164, Y+.020), (-.146, Y+.000), (-.125, Y-.004)], .0017))]), duoi((-.115, Y), (-.176, Y+.050)), 'duoi', tris=420, voxel=.0014, box=((-.185, Y-.012, -.006), (-.105, Y+.060, .006)), cull=False, occl=False)
    F.part('thuyD', field([sdf(dep([(-.112, Y-.007), (-.134, Y-.020), (-.168, Y-.050), (-.205, Y-.074), (-.186, Y-.042), (-.166, Y-.016), (-.146, Y-.000), (-.125, Y+.004)], .0018))]), duoi((-.115, Y), (-.200, Y-.072)), 'thuy', tris=520, voxel=.0014, box=((-.215, Y-.084, -.006), (-.105, Y+.012, .006)), cull=False, occl=False)
    F.part('lung', field([sdf(dep([(-.046, Y+.014), (-.056, Y+.036), (-.074, Y+.029), (-.098, Y+.020), (-.104, Y+.008)], .0012))]), lambda P, n: mix('#2a6cb4', '#7cd0e0', ss(P[:, 1]-Y, .012, .034)*.8+.3*(np.sin(P[:, 0]*900) > .3)), 'cuong', tris=220, voxel=.0012, box=((-.112, Y, -.005), (-.038, Y+.044, .005)), cull=False, occl=False)
    F.part('hau', field([sdf(dep([(-.070, Y-.010), (-.078, Y-.026), (-.092, Y-.020), (-.106, Y-.006)], .0012))]), '#bfe4f0', 'cuong', tris=140, voxel=.0012, box=((-.114, Y-.032, -.005), (-.064, Y, .005)), cull=False, occl=False)
# Mòng biển nhỏ: vỗ cánh thật, để so với cá
JM = dict(root=(None, (0, 0, 0)), than=('root', (0, .10, 0)), dau=('than', (.050, .112, 0)), duoi=('than', (-.060, .100, 0)), vaiA=('than', (.012, .113, .018)), coA=('vaiA', (.012, .116, .092)), vaiB=('than', (.012, .113, -.018)), coB=('vaiB', (.012, .116, -.092)))
@A('mongbien', JM, tall=.2, reach=.25, tex=512, elev=24, azim=-34)
def f(F):
    WH, GR, BK = '#fffdf8', '#9cb4cc', '#3c4660'
    F.part('than', field([ell((0, .100, 0), .066, .026, .025), ell((.034, .104, 0), .034, .025, .023)], k=.02), lambda P, n: mix(mix('#d8e2ec', WH, ss(n[:, 1], -.9, .1)), GR, ss(n[:, 1], .55, .9)*ss(-P[:, 0], -.03, .0)*.9), 'than', tris=700, voxel=.0024)
    F.part('dau', field([ell((.072, .120, 0), .025, .022, .021), ell((.050, .112, 0), .024, .019, .018)], k=.012), WH, 'dau', tris=500, voxel=.002)
    F.part('mo', field([cap((.092, .118, 0), (.118, .115, 0), .0062, .0040), ell((.119, .112, 0), .005, .005, .0035)], k=.004), lambda P, n: mix('#ffb42c', '#f0603c', ss(P[:, 0], .110, .116)), 'dau', tris=200, voxel=.0014)
    for s in (1, -1): eye3(F, (.078, .1245, s*.0165), .0066, 'dau', '#4a3a30', s, look=(.3, .2), tris=160)
    F.part('duoi', field([sdf(lambda P: np.maximum(np.maximum(np.abs(P[:, 1]-.100)-.0022, np.abs(P[:, 2])-(.010+(-.055-P[:, 0])*.42)), np.maximum(-.112-P[:, 0], P[:, 0]+.050)))]), WH, 'duoi', tris=200, voxel=.0018, box=((-.12, .09, -.045), (-.045, .11, .045)), cull=False, occl=False)
    def wing(s, a, b, w0, w1, tip):
        def g(P): z = s*P[:, 2]; q = np.clip((z-a)/(b-a), 0, 1); lead = .034+(.010*q if not tip else .010-.052*q**1.5); w = w0+(w1-w0)*q; w = w*np.sqrt(np.clip(1-q**4, 0.02, 1)) if tip else w; return np.maximum(np.maximum(np.maximum(P[:, 0]-lead, lead-w-P[:, 0]), np.maximum(a-z, z-b))*.8, np.abs(P[:, 1]-.1145-.03*(z-.018))-.0026)
        return g
    for s, v, c in ((1, 'vaiA', 'coA'), (-1, 'vaiB', 'coB')):
        F.part('canh', field([sdf(wing(s, .010, .098, .052, .056, False))]), lambda P, n: mix(GR, WH, np.maximum(ss(-P[:, 0], .010, .016), ss(P[:, 0], .034, .040))), v, tris=300, voxel=.0022, box=((-.04, .10, min(s*.006, s*.102)), (.055, .13, max(s*.006, s*.102))), cull=False, occl=False)
        F.part('ban', field([sdf(wing(s, .088, .215, .056, .020, True))]), lambda P, n, s=s: over(mix(GR, WH, ss(-P[:, 0], .012, .018)*ss(-s*P[:, 2], -.16, -.14)), BK, ss(s*P[:, 2], .168, .176)), c, tris=360, voxel=.0022, box=((-.06, .10, min(s*.084, s*.22)), (.055, .135, max(s*.084, s*.22))), cull=False, occl=False)
A.run()
