import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch25')
# Bồng chanh (bói cá thường, Alcedo atthis) đang đậu, mỏ hướng +x, đế bàn chân ở y .036. Cánh khép và cánh mở là hai bộ khớp riêng, truyện đổi qua lại bằng size.
C0 = (-.004, .108, 0)
J = dict(root=(None, (0, 0, 0)), than=('root', C0), dau=('than', (.044, .172, 0)), hamd=('dau', (.090, .184, 0)), mangA=('dau', (.098, .197, .0392)), mangB=('dau', (.098, .197, -.0392)), camo=('dau', (.158, .184, 0)), duoi=('than', (-.052, .056, 0)),
         gapA=('than', (.022, .150, .030)), gapB=('than', (.022, .150, -.030)), moA=('than', (.016, .150, .030)), moB=('than', (.016, .150, -.030)), taA=('moA', (.012, .152, .092)), taB=('moB', (.012, .152, -.092)))
U = np.array([.66, .75, 0]); BK = np.array([-.75, .66, 0])   # dọc thân (đuôi -> đầu), phía lưng
AZ, AZ1, DK, GR, GR1, OR, OR1, WH = '#2fb4f0', '#8ae4ff', '#1668b0', '#12808c', '#0c5a78', '#f58a34', '#ffb45c', '#fffaf0'
@A('boica', J, tall=.27, reach=.20, azim=-30)
def f(F):
    def than(P, n):
        q = P-np.array(C0); b = q @ BK; c = plume(P, OR, OR1, 96, dirv=(-.66, -.75, 0), hi=.10); c = mix(c, '#ffd090', ss(-(q @ U), .02, .06)*.45); c = over(c, WH, ss(P[:, 1]+P[:, 0]*.30+.003*nz3(P, 90), .160, .170)*ss(-b, .000, .012))
        bl = plume(P, AZ, AZ1, 88, dirv=(-.66, -.75, 0), amt=.55, hi=.30); bl = mix(bl, DK, ss(np.abs(P[:, 2]), .018, .036)*.55); return over(c, bl, ss(b+.003*nz3(P, 100, 5), .006, .014))
    F.part('than', field([ell(C0, .063, .043, .043, (0, 0, 48)), ell((.030, .148, 0), .034, .036, .038), ell((-.040, .066, 0), .032, .022, .024, (0, 0, 44))], k=.022), than, 'than', tris=1500, voxel=.0021, tint=(.60, .62, .72))
    def dau(P, n):
        x, y, z = P[:, 0], P[:, 1], np.abs(P[:, 2]); w = .0022*nz3(P, 130, 4)
        c = plume(P, '#1f86c8', DK, 104, dirv=(-1, -.15, 0), amt=.8, hi=.10); bar = ss(np.sin((x*.9+y*.35)*560+np.sin(z*260)*1.2), .45, .8)*ss(np.sin(z*620+np.floor(x*90)*1.7), -.3, .3); c = over(c, '#7fdcf8', bar*ss(y, .200, .214)*.85)
        c = over(c, WH, ss(-(y+w-.180+(x-.045)*.30), -.002, .004)*ss(x, .018, .030))                                                    # họng trắng
        c = over(c, OR, ss(-np.hypot((x-.040-(y-.186)*.5)/.030, (y+w-.187)/.0125), -1.0, -.82)*(z > .014))                                  # má cam sau mắt
        c = over(c, WH, ss(-np.hypot((x-.004)/.015, (y+w-.183)/.0135), -1.0, -.78)*(z > .014))                                              # vệt cổ trắng
        c = over(c, OR1, ss(-np.hypot((x-.0885)/.0085, (y-.1955)/.0050), -1.0, -.6)*(z > .006))                                             # chấm cam trước mắt
        c = over(c, '#1c78c0', ss(-(np.abs((y+w)-.1705-(x-.05)*.22)-.0052), -.0012, .0012)*ss(x, .012, .02)*ss(-x, -.080, -.074)*(z > .014))
        return c
    F.part('dau', field([ell((.052, .190, 0), .045, .038, .041), ell((.026, .176, 0), .030, .034, .038), ell((.080, .186, 0), .024, .022, .024)], k=.016), dau, 'dau', tris=1500, voxel=.0019, density=1.35, tint=(.60, .62, .72))
    F.part('motren', field([cap((.088, .189, 0), (.128, .1895, 0), .0112, .0082), cap((.128, .1895, 0), (.196, .1857, 0), .0086, .0015)], k=.004, clip=lambda P: .1850-P[:, 1]), lambda P, n: mix('#2a2a38', '#6c7084', ss(n[:, 1]+n[:, 2]*.3, .1, 1)*.7), 'dau', tris=420, voxel=.0013, density=1.2, cull=False)
    F.part('hamduoi', field([cap((.086, .1830, 0), (.128, .1835, 0), .0098, .0066), cap((.128, .1835, 0), (.191, .1843, 0), .0068, .0013)], k=.004, clip=lambda P: P[:, 1]-.1848), lambda P, n: mix(mix('#f0703c', '#ffa468', ss(-n[:, 1], -.4, .8)), '#3a3040', ss(P[:, 0], .172, .190)), 'hamd', tris=360, voxel=.0013, density=1.2, cull=False)
    for s, m in ((1, 'mangA'), (-1, 'mangB')):
        eye3(F, (.0740, .1975, s*.0335), .0118, 'dau', '#4a2a1c', s, ring='#123a5c', look=(.35, .25))
        F.part('mang', field([ell((.0740, .1975, s*.0352), .0138, .0134, .0118)], clip=lambda P, s=s: -(P[:, 2]*s-.0385)), lambda P, n: mix('#a8e4f4', '#f4feff', ss(n[:, 1]+np.sin((P[:, 0]+P[:, 1])*420)*.35, -.2, .8)), m, tris=240, voxel=.0014, cull=False, occl=False)   # mí mắt thứ ba
    ca_ = lambda P, n: over(over(mix('#c8d8e4', '#ffffff', ss(P[:, 1], .176, .194)), '#5a8ab0', ss(P[:, 1], .189, .196)), '#241c28', soft(np.hypot(P[:, 0]-.1555, P[:, 1]-.187)-.0030, .0006)*(np.abs(P[:, 2]) > .026)) if 0 else mix(mix('#b8ccdc', '#ffffff', ss(n[:, 1]+n[:, 0]*.3, -.7, .5)), '#5088b4', ss(n[:, 1], .55, .95))
    F.part('camo', field([ell((.157, .184, .004), .0100, .0115, .034), ell((.157, .184, -.038), .0035, .0150, .012, (24, 0, 0))], k=.007), ca_, 'camo', tris=360, voxel=.0017, cull=False, occl=False); F.part('camat', field([ell((.1655, .187, .022), .0030, .0034, .0034)]), '#1c1824', 'camo', tris=60, voxel=.0010, cull=False, occl=False)
    F.part('duoi', field([cap((-.046, .058, z), (-.086, .020, z*1.5), .0080, .0072) for z in (-.011, 0, .011)], k=.005, clip=lambda P: np.abs((P-np.array([-.066, .039, 0])) @ BK)-.0040), lambda P, n: mix(mix(DK, '#3c9ce0', ss(np.abs(np.sin(P[:, 2]*285)), .2, 1)*.7), OR, ss(-(n @ BK), .5, .9)*0), 'duoi', tris=320, voxel=.0017, cull=False)
    def canh(P, n, v=(-.66, -.75, 0)):   # cánh xanh lục đậm chấm sáng
        c = plume(P, GR, GR1, 92, dirv=v, amt=.7, hi=.10); d = P @ np.array([.66, .75, 0])*84; e = P @ BK*84+P[:, 2]*60; r = np.floor(d); dot = np.hypot((d % 1)-.5, ((e+.5*(r % 2)) % 1)-.5); return over(c, '#9cf0ee', ss(-dot, -.24, -.12)*ss(P[:, 1], .098, .125))
    for s, g, m, t in ((1, 'gapA', 'moA', 'taA'), (-1, 'gapB', 'moB', 'taB')):
        F.part('gap', field([ell((-.006, .122, s*.0375), .052, .0265, .0115, (0, 0, 50)), cap((-.030, .088, s*.034), (-.070, .040, s*.018), .0120, .0040)], k=.014), canh, g, tris=620, voxel=.0018, cull=False)
        def canhmo(P, n, s=s):
            z = np.abs(P[:, 2]); x = P[:, 0]; c = canh(P, n, (-1, 0, 0)); lk = ss(-x, -.004, .012); fe = np.abs(((z*92+x*18*(z > .09)) % 1)-.5); q = mix(mix('#0f6c8c', '#2f9cc0', ss(z, .04, .17)), '#0a3c60', ss(fe, .40, .49)*.8); c = c*(1-lk[:, None])+q*lk[:, None]; return over(c, '#f7a45c', ss(-n[:, 1], .1, .6)*.75)
        def hinh(P, s=s, inner=True):
            z = np.clip((np.abs(P[:, 2])-.026)/.152, -.2, 1.2); x = P[:, 0]; lead = .030+.010*np.sin(np.clip(z, 0, 1)*2.6)-.046*np.clip(z, 0, 1)**3; tr = lead-(.066-.030*np.clip(z, 0, 1)**1.8)*np.sqrt(np.clip(1.02-np.clip(z, 0, 1)**5, 0, 1))-.0032*np.abs(np.sin(np.abs(P[:, 2])*290)); d = np.maximum(np.maximum(x-lead, tr-x), np.maximum(-z, z-1)*.152); return np.maximum(d*.8, np.abs(P[:, 1]-.151-.007*np.sin(np.clip(z, 0, 1)*2.8))-.0030)
        F.part('canhmo', field([sdf(hinh)]), canhmo, tris=820, voxel=.0019, box=((-.06, .135, min(s*.018, s*.186)), (.06, .172, max(s*.018, s*.186))), cull=False, occl=False, density=1.1, weights=lambda P, m=m, t=t: (lambda k: {m: 1-k, t: k})(ss(np.abs(P[:, 2]), .078, .106)))
        F.part('chan', field([cap((.004, .072, s*.014), (.006, .050, s*.016), .0072, .0052)]+[cap((.006, .046, s*.016), (.006+dx, .0395, s*.016+dz), .0052, .0036) for dx, dz in ((.026, .007), (.030, 0), (.026, -.007), (-.018, 0))], k=.004), lambda P, n: mix('#e8442c', '#ff8a5c', ss(n[:, 1], 0, 1)), 'root', tris=300, voxel=.0016, cull=False)
A.run()
