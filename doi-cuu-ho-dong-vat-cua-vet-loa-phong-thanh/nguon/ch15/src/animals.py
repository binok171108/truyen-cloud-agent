import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch15')
# Ngỗng trán trắng (Anser albifrons): nâu xám, vệt trắng quanh gốc mỏ, mỏ hồng, chân cam, bụng vạch đen, đuôi viền trắng
BR, BR1, HE, PA, WH, PK, OR, BK = '#bca28c', '#80685c', '#987a68', '#f0e4d2', '#fffaf2', '#ff9f9a', '#ff9238', '#3a3038'
def longthan(P, n, y0, h, dirv, x0=-.12, x1=.07):   # lưng nâu có viền lông nhạt, ngực xám sáng, bụng vạch đen lẻ, gần đuôi trắng
    t = (P[:, 1]-y0)/h; c = plume(P, BR, BR1, 60, dirv=dirv, amt=.55, hi=.42); br = plume(P, '#e0ccb4', '#bca48e', 76, dirv=dirv, amt=.4, hi=.3)
    e = ss(-t+.06*nz3(P, 60, 4), .02, .42)[:, None]; c = c*(1-e)+br*e; u = (P[:, 0]-x0)/(x1-x0); bar = ss(np.sin(P[:, 0]*170+3.2*nz3(P, 22, 8)), .10, .5)*ss(-t, .22, .50)*ss(u, .30, .40)*ss(-u, -.86, -.72); c = over(c, BK, bar*.88)
    return over(c, WH, ss(-u+.05*nz3(P, 50, 3), -.24, -.14)*ss(-t, -.35, .10))
def dauco(F, H, bone, wt, s, y0):   # đầu tròn, má phồng, mỏ hồng, trán trắng. H = tâm đầu, s = cỡ
    hx, hy = H
    def col(P, n):
        c = plume(P, HE, '#5e4840', 150, dirv=(-1, -.15, 0), amt=.4, hi=.16); x, y = P[:, 0]-hx, P[:, 1]-hy; c = mix(c, '#b89880', ss(n[:, 1], .2, 1)*.35); return over(c, WH, soft(np.abs(x-.0215*s+.004*s*np.cos(y*120/s))-.0088*s, .0012)*1.0 + 0*x)
    F.part('dau', field([ell((hx, hy, 0), .0262*s, .0222*s, .0200*s), ell((hx+.013*s, hy-.004*s, 0), .0165*s, .0150*s, .0150*s)], k=.010*s), col, bone, tris=1000, voxel=.0017*s, density=1.4, tint=(.62, .52, .56))
    F.part('mo', field([cap((hx+.024*s, hy-.0010*s, 0), (hx+.050*s, hy-.0075*s, 0), .0118*s, .0062*s), ell((hx+.054*s, hy-.0085*s, 0), .0062*s, .0050*s, .0066*s)], k=.006*s, clip=lambda P: -(P[:, 1]-(hy-.0085*s-.12*(P[:, 0]-hx-.024*s)))), lambda P, n: over(mix(PK, '#ffcfc4', ss(n[:, 1], .2, 1)*.7), '#fff4e8', ss(P[:, 0], hx+.052*s, hx+.055*s)), bone, tris=360, voxel=.0014*s, density=1.3)
    F.part('hamduoi', field([cap((hx+.022*s, hy-.0105*s, 0), (hx+.050*s, hy-.0125*s, 0), .0080*s, .0046*s)], k=.002, clip=lambda P: P[:, 1]-(hy-.0085*s-.12*(P[:, 0]-hx-.024*s))), '#f0807c', 'ham', tris=200, voxel=.0014*s, cull=False)
    for q in (1, -1): eye3(F, (hx+.0068*s, hy+.0062*s, q*.0172*s), .0068*s, bone, '#4a3022', q, ring='#5a443c', look=(.3, .2), tris=200)
def chieucanh(P, s, z0, z1, root):   # màu cánh: vai nâu viền nhạt, mép trước xám xanh, lông bay sẫm có khía
    z = s*P[:, 2]; return z
# ── ngỗng đang bay: cổ duỗi thẳng, chân gập về sau, sải cánh gấp đôi thân
J = dict(root=(None, (0, 0, 0)), than=('root', (0, .110, 0)), co=('than', (.052, .114, 0)), dau=('co', (.112, .124, 0)), ham=('dau', (.128, .115, 0)), duoi=('than', (-.098, .114, 0)), vaiA=('than', (.012, .128, .024)), tayA=('vaiA', (.016, .134, .140)), vaiB=('than', (.012, .128, -.024)), tayB=('vaiB', (.016, .134, -.140)))
LEAD = lambda q: .050+.012*np.sin(np.clip(q/.45, 0, 1)*math.pi)-.075*np.clip((q-.42)/.58, 0, 1)**1.7      # mép trước cánh theo q = 0 ở vai … 1 ở đầu cánh
CH = lambda q: .094-.020*np.clip(q/.45, 0, 1)-.052*np.clip((q-.45)/.55, 0, 1)**1.5
Z0, Z1 = .016, .312
def canh(s, a, b):
    def g(P):
        z = s*P[:, 2]; q = np.clip((z-Z0)/(Z1-Z0), 0, 1); f = np.abs(((q*19) % 1)-.5)*2; ld = LEAD(q); w = CH(q)*np.sqrt(np.clip(1-np.clip((q-.90)/.10, 0, 1)**2*.92, .02, 1)); tr = ld-w+(.0070+.013*ss(q, .52, .85))*f**2.2
        th = .0034+.0050*np.clip(1-(ld-P[:, 0])/.035, 0, 1)*np.clip(1.1-q, 0, 1); return np.maximum(np.maximum(np.maximum(P[:, 0]-ld, tr-P[:, 0]), np.maximum(a-z, z-b))*.75, np.abs(P[:, 1]-.128-.020*np.sin(np.clip(q, 0, 1)*2.2)+.05*(P[:, 0]-ld+.03)*1.0)-th)
    return g
def maucanh(s):
    def c(P, n):
        z = s*P[:, 2]; q = np.clip((z-Z0)/(Z1-Z0), 0, 1); d = (LEAD(q)-P[:, 0])/CH(q); k = plume(P*np.array([1, 1, 1]), BR, BR1, 58, dirv=(-1, 0, .15*s), amt=.5, hi=.55); top = n[:, 1] > -.1
        k = mix(k, '#b4bcc8', ss(-d, -.42, -.20)*ss(q, .18, .40)*.85); f = np.abs(((q*19) % 1)-.5)*2; fly = mix('#4c4048', '#7c6c6a', f**2*.8); fly = over(fly, '#fff2e0', ss(f, .90, .99)*.55); m = ss(d+.02*np.sin(q*120), .50, .56); m = np.maximum(m, ss(q, .60, .68)*ss(d, .30, .40)); k = over(k, WH, ss(-np.abs(d-.52), -.028, -.012)*ss(-q, -.62, -.52)); k = k*(1-m[:, None])+fly*m[:, None]
        und = mix('#8c8284', '#b8aaa2', ss(-d, -.45, -.25)); und = und*(1-m[:, None]*.6)+hexrgb('#6a5e62')*m[:, None]*.6; return np.where(top[:, None], k, und)
    return c
@A('ngong', J, tall=.26, reach=.34, elev=58, azim=90)
def f(F):
    F.part('than', field([ell((-.018, .108, 0), .092, .036, .036, (0, 0, 2)), ell((.036, .108, 0), .042, .033, .032), ell((-.088, .112, 0), .040, .017, .021)], k=.03), lambda P, n: longthan(P, n, .108, .036, (-1, -.05, 0)), 'than', tris=1500, voxel=.0024)
    F.part('co', field([cap((.040, .112, 0), (.080, .119, 0), .0250, .0162), cap((.080, .119, 0), (.116, .1245, 0), .0162, .0150)], k=.02), lambda P, n: mix(plume(P, HE, '#5e4840', 150, dirv=(-1, 0, 0), amt=.30, hi=.10), '#c0a48e', np.clip(ss(-n[:, 1], -.1, .8)*.6+ss(-P[:, 0], -.066, -.046)*.5, 0, 1)), 'co', tris=700, voxel=.0020, weights=chain(['than', 'co', 'dau'], 0, [.030, .056, .108]))
    dauco(F, (.126, .1265), 'dau', None, 1.16, 0)
    F.part('duoi', field([sdf(lambda P: np.maximum(np.maximum(np.abs(P[:, 1]-.113)-.0030, (np.abs(P[:, 2])-(.017+(-.105-P[:, 0])*.55))*.85), np.maximum((-.158-P[:, 0]+6.0*P[:, 2]**2), P[:, 0]+.095)))]), lambda P, n: over(over(mix('#4c4046', '#6c5a56', ss(np.abs(((np.arctan2(P[:, 2], -.06-P[:, 0])*9) % 1)-.5), .2, .5)), WH, ss(-P[:, 0]-6.0*P[:, 2]**2, .140, .146)), WH, ss(P[:, 0], -.118, -.112)), 'duoi', tris=320, voxel=.0020, box=((-.165, .10, -.06), (-.09, .126, .06)), cull=False, occl=False)
    for s, v, t in ((1, 'vaiA', 'tayA'), (-1, 'vaiB', 'tayB')):
        wt = lambda P, v=v, t=t, s=s: (lambda k: {v: 1-k, t: k})(ss(s*P[:, 2], .118, .162))
        F.part('canh', field([sdf(canh(s, Z0, Z1))]), maucanh(s), v, tris=1150, voxel=.0024, density=1.15, box=((-.06, .095, min(s*.010, s*.318)), (.072, .165, max(s*.010, s*.318))), cull=False, occl=False, weights=wt)
        F.part('chan', field([cap((-.066, .078, s*.016), (-.112, .092, s*.015), .0050, .0042)] + [cap((-.112, .092, s*.015), (-.146, .0945, s*(.015+k*.009)), .0036, .0024) for k in (-1, 0, 1)] + [ell((-.130, .0938, s*.015), .014, .0022, .0085)], k=.004), lambda P, n: mix(OR, '#ffc470', ss(n[:, 1], .1, 1)*.5), 'than', tris=240, voxel=.0017, cull=False)
# ── ngỗng đứng trên bờ
JD = dict(root=(None, (0, 0, 0)), than=('root', (0, .080, 0)), co1=('than', (.058, .148, 0)), co2=('co1', (.080, .186, 0)), co3=('co2', (.080, .222, 0)), dau=('co3', (.088, .256, 0)), ham=('dau', (.102, .250, 0)), duoi=('than', (-.092, .128, 0)), chanA=('than', (.0, .070, .018)), chanB=('than', (.0, .070, -.018)))
@A('ngongdung', JD, tall=.32, reach=.20, elev=8, azim=-26)
def f(F):
    F.part('than', field([ell((-.012, .120, 0), .088, .046, .043, (0, 0, 8)), ell((.046, .132, 0), .038, .037, .035), ell((-.082, .122, 0), .034, .017, .020)], k=.03), lambda P, n: longthan(P, n, .122+(P[:, 0]+.01)*.12, .046, (-1, -.15, 0), -.115, .075), 'than', tris=1500, voxel=.0024)
    for s in (1, -1):
        def cx(P, n, s=s):
            d = P[:, 0]; k = plume(P, BR, BR1, 58, dirv=(-1, .10, 0), amt=.55, hi=.62); w = ss(-d, .050, .062); f = np.abs(((P[:, 1]*160+d*60) % 1)-.5); k = over(k, WH, ss(-np.abs(P[:, 1]-.112-(d+.03)*-.05), -.0032, -.0014)*ss(-d, -.03, .0)*ss(d, -.085, -.07)); return k*(1-w[:, None])+mix('#4c4048', '#8c7c78', ss(f, .3, .5)*.7)*w[:, None]
        F.part('canh', field([ell((-.004, .136, s*.031), .058, .028, .018, (0, s*-6, 4)), ell((-.062, .137, s*.021), .048, .014, .010, (0, s*-10, 4)), ell((-.098, .138, s*.010), .030, .0075, .0065, (0, s*-6, 4))], k=.014), cx, 'than', tris=620, voxel=.0020, cull=False)
        L = s*.018
        F.part('chan', field([cap((.0, .082, L), (.002, .046, L), .0100, .0052), cap((.002, .046, L), (-.004, .010, L), .0052, .0046)], k=.004), lambda P, n: mix(OR, '#ffc470', ss(n[:, 2]*s, .1, 1)*.4), 'chanA' if s > 0 else 'chanB', tris=240, voxel=.0018, cull=False)
        F.part('bandchan', field([cap((-.004, .008, L), (.034-abs(k)*.004, .0045, L+k*.016), .0046, .0030) for k in (-1, 0, 1)] + [cap((-.004, .008, L), (-.018, .004, L), .0040, .0026), ell((.014, .0036, L), .017, .0026, .0125)], k=.004), lambda P, n: mix(OR, '#ffc470', ss(n[:, 1], .1, 1)*.45), 'chanA' if s > 0 else 'chanB', tris=300, voxel=.0017, cull=False)
    F.part('co', field([cap((.046, .138, 0), (.074, .172, 0), .0270, .0185), cap((.074, .172, 0), (.080, .214, 0), .0185, .0155), cap((.080, .214, 0), (.090, .258, 0), .0155, .0150)], k=.02), lambda P, n: mix(plume(P, HE, '#5e4840', 150, dirv=(-.3, -1, 0), amt=.30, hi=.10), '#cbb6a0', ss(-P[:, 1]+.006*nz3(P, 40), -.186, -.152)), 'co1', tris=900, voxel=.0020, weights=chain(['than', 'co1', 'co2', 'co3', 'dau'], 1, [.130, .150, .186, .222, .254]))
    dauco(F, (.096, .2615), 'dau', None, 1.14, 0)
    F.part('duoi', field([sdf(lambda P: np.maximum(np.maximum(np.abs(P[:, 1]-.126+(P[:, 0]+.10)*.12)-.0032, (np.abs(P[:, 2])-(.015+(-.10-P[:, 0])*.25))*.9), np.maximum(-.142-P[:, 0]+7*P[:, 2]**2, P[:, 0]+.086)))]), lambda P, n: over(over('#54484c' if 0 else mix('#4c4046', '#6c5a56', ss(P[:, 2], -.02, .02)), WH, ss(-P[:, 0]-7*P[:, 2]**2, .128, .133)), WH, ss(P[:, 0], -.106, -.100)), 'duoi', tris=260, voxel=.0018, box=((-.150, .112, -.035), (-.08, .142, .035)), cull=False, occl=False)
A.run()
