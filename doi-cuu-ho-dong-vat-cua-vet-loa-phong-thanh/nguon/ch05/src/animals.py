import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch05')
# Tôm tít công (Odontodactylus scyllarus): lưng xanh lục, vảy râu cam, càng đỏ có chùy tròn, đuôi viền đỏ, mắt xanh trên cuống. Đầu hướng +x
S, E, C, AZ = (.070, .108), (.158, .098), (.098, .054), .046      # vai · khuỷu · tâm chùy khi gập · độ xa của càng
J = dict(root=(None, (0, 0, 0)), than=('root', (0, .100, 0)), bung1=('than', (-.012, .102, 0)), bung2=('bung1', (-.062, .096, 0)), bung3=('bung2', (-.110, .086, 0)), duoi=('bung3', (-.146, .078, 0)), dau=('than', (.086, .126, 0)))
for s, k in ((1, 'A'), (-1, 'B')):
    J['mat'+k] = ('dau', (.116, .160, s*.022)); J['rau'+k] = ('dau', (.126, .134, s*.012)); J['vai'+k] = ('than', (*S, s*.036)); J['tay'+k] = ('vai'+k, (*E, s*AZ)); J['chuy'+k] = ('tay'+k, (*C, s*AZ))
    J['yen'+k] = ('vai'+k, (.120, .1185, s*AZ)); J['chot'+k] = ('vai'+k, (.151, .114, s*AZ)); J['co'+k] = ('vai'+k, (.100, .104, s*.050))
    for i in range(3): J[f'chan{i+1}{k}'] = ('than', (.046-.029*i, .090, s*.026))
BOI = [(-.022, 'bung1'), (-.046, 'bung1'), (-.070, 'bung2'), (-.094, 'bung2'), (-.118, 'bung3')]
for i, (x, b) in enumerate(BOI): J[f'boi{i+1}'] = (b, (x, .076+.1*x+.004, 0))
G0, G1, GL, CAM, DO, KEM, NAU, LAM = '#2fa870', '#146a62', '#8cf0a0', '#ff8a34', '#e23c34', '#fff0d0', '#5a2c2c', '#2f78d8'
AX = lambda x: .108+.13*np.minimum(x-.01, 0)+.10*np.clip(x-.01, 0, .06)                       # đường trục thân
SEG = lambda x: (-(x-.022)/.0245)                                                           # đốt thân
@A('tomtit', J, tall=.245, reach=.275, azim=-20, elev=14, q=64)
def f(F):
    def than(P, n):     # lưng xanh lục ngời, mép đốt viền cam đỏ, bụng kem
        c = mix(G1, G0, ss(P[:, 1]-AX(P[:, 0])+.004*nz3(P, 90, 3), -.022, .014)); c = mix(c, GL, ss(n[:, 1], .45, 1)*.38); c = mix(c, '#1c8a90', ss(nz3(P, 46, 7), .15, .8)*.40)
        u = SEG(P[:, 0]); q = u % 1; m = (u > 0); c = over(c, '#0e4a50', ss(-np.abs(q-.93), -.10, -.03)*.6*m); c = over(c, CAM, ss(-np.abs(q-.80), -.10, -.05)*m); c = over(c, '#ffd884', ss(-np.abs(q-.80), -.035, -.01)*.7*m)
        side = ss(-(P[:, 1]-AX(P[:, 0])), .010, .018); c = mix(c, '#d8743c', side*.75); return mix(c, KEM, ss(-n[:, 1], .35, .8)*.85)
    ab = [((x, AX(x), 0), .023, (.0255 if x > -.12 else .0225), (.0345 if x > -.10 else .032)) for x in (.018, -.004, -.026, -.048, -.070, -.092, -.114, -.132)]
    gai = lambda P: .0032*(1-(SEG(P[:, 0]) % 1))**1.5*(SEG(P[:, 0]) > 0)*ss(P[:, 1]-AX(P[:, 0]), -.022, -.006)
    F.part('than', field([ell(c, a, b, d) for c, a, b, d in ab], k=.016, disp=gai), than, tris=1750, voxel=.0021, density=1.1, tint=(.5, .55, .6), weights=chain(['duoi', 'bung3', 'bung2', 'bung1', 'than'], 0, [-.152, -.112, -.064, -.014, .010]))
    SP = [(.030, .128), (.047, .137), (.040, .116), (.058, .124), (.066, .139), (.074, .127), (.052, .106), (.031, .106), (.083, .140), (.088, .129), (.066, .112), (.020, .117), (.022, .136)]
    def giap(P, n):     # giáp đầu: lưng xanh, hai bên kem có đốm báo
        c = mix(G1, G0, ss(P[:, 1], .10, .150)); c = mix(c, GL, ss(n[:, 1], .5, 1)*.45); c = mix(c, '#1c8a90', ss(nz3(P, 50, 5), .2, .8)*.35); w = ss(-(P[:, 1]-.1455+.0025*nz3(P, 60)), -.002, .003)*ss(np.abs(n[:, 2]), .25, .5); c = mix(c, '#ffe9bc', w*.96)
        for k, (a, b) in enumerate(SP): r = .0046+.0012*((k*7) % 3); d = np.hypot(P[:, 0]-a, P[:, 1]-b)+.0008*nz3(P, 200, k); c = over(c, '#7a3a28', ss(-d, -r, -r+.0014)*w); c = over(c, '#c8743c', ss(-d, -r*.45, -r*.2)*w*.7)
        return over(c, CAM, ss(-np.abs(P[:, 0]-.0145-.003*ss(P[:, 1], .1, .15)), -.0036, -.0022))
    F.part('giap', field([ell((.052, .127, 0), .043, .030, .0385), ell((.082, .132, 0), .024, .020, .026), ell((.104, .141, 0), .012, .0055, .010)], k=.016, clip=lambda P: -(P[:, 1]-.099)), giap, 'than', tris=1100, voxel=.0020, density=1.6, tint=(.55, .5, .55))
    def dau(P, n): c = mix(G1, '#46b48a', ss(n[:, 1], -.3, .8)); c = mix(c, '#ffd8a0', ss(-P[:, 1], -.126, -.116)); return over(c, '#7a2c3c', ss(-np.abs(P[:, 1]-.1195-6*(P[:, 0]-.108)**2), -.0016, -.0006)*(P[:, 0] > .098)*.0)
    F.part('dau', field([ell((.100, .128, 0), .023, .019, .021)], k=.01), dau, 'dau', tris=360, voxel=.0019)
    for s, k in ((1, 'A'), (-1, 'B')):
        F.part('mieng', field([cap((.104, .112, s*.010), (.116, .094, s*.012), .0044, .0026), cap((.094, .110, s*.014), (.106, .088, s*.016), .0044, .0024)], k=.003), lambda P, n: mix('#ffb06a', KEM, ss(P[:, 1], .09, .11)), 'dau', tris=150, voxel=.0014, cull=False)
        F.part('cuong', field([cap((.106, .140, s*.015), (.116, .160, s*.022), .0066, .0056)]), lambda P, n: mix('#ff9a4c', '#58c8a8', ss(P[:, 1], .146, .156)), 'dau', tris=130, voxel=.0014, cull=False)
        c = np.array([.119, .1735, s*.0245]); r = np.array([.0162, .0172, .0156]); d = np.array([.27, .12, .95]) if s > 0 else np.array([.70, .10, .71]); d = d/np.linalg.norm(d)
        def mat(P, n, c=c, r=r, d=d):     # mắt quả trứng xanh, dải ngang nhiều vạch chia đôi, đồng tử to
            u = (P-c)/r; u = u/np.linalg.norm(u, axis=1)[:, None]; k = mix('#2a62c8', '#4cc8dc', ss(np.abs(u[:, 1]), .1, .95)); k = over(k, '#a0f0ec', ss(np.sin(u[:, 0]*24)*np.sin(u[:, 1]*24)*np.sin(u[:, 2]*24+1), .35, .6)*.5)
            h = np.abs(u[:, 1]); k = over(k, '#ffdf9a', ss(-h, -.24, -.20)); k = over(k, '#f0648c', ss(-np.abs(h-.13), -.05, -.02)); k = over(k, '#7a4cc8', ss(-h, -.045, -.02))
            a = u @ d; up = np.cross(np.cross(d, [0, 1., 0]), d); up /= np.linalg.norm(up); rt = np.cross(up, d); X, Y = u @ rt, u @ up; q = np.hypot(X, Y*.92); fr = a > 0
            k = over(k, '#12182c', ss(-q, -.56, -.51)*fr); k = over(k, '#3c4c8c', ss(-np.hypot(X, Y+.28), -.24, -.05)*fr*.7); k = over(k, '#ffffff', ss(-np.hypot(X+.18, (Y-.24)), -.185, -.145)*fr); return over(k, '#ffffff', ss(-np.hypot(X-.22, Y+.22), -.085, -.05)*fr*.9)
        F.part('mat', field([ell(tuple(c), *r)]), mat, 'mat'+k, tris=460, voxel=.0018, density=2.6, cull=False, occl=False)
        # vảy râu: mái chèo cam viền hồng
        def vay(P, n, s=s): e = np.hypot((P[:, 0]-.147)/.026, (P[:, 1]-.1500-.25*(P[:, 0]-.147))/.0125); k = mix('#ff7a2c', '#ffb84c', ss(-e, -.8, -.1)); k = over(k, '#d83a5c', ss(e, .74, .80)); return over(k, '#fff0d0', ss(-np.abs(P[:, 1]-.1500-.25*(P[:, 0]-.147)), -.0014, -.0005)*ss(-e, -.7, -.6))
        F.part('vay', field([ell((.147, .1500, s*.034), .026, .0125, .0030, (0, s*-16, 14)), cap((.112, .134, s*.018), (.128, .1445, s*.028), .0050, .0036)], k=.004), vay, 'dau', tris=300, voxel=.0014, density=1.5, cull=False, occl=False)
        def rau(P, n): return mix('#ff7a3c', KEM, ss(np.sin(P[:, 0]*520), .1, .5)*.8)
        F.part('rau', field([cap(a, b, .0019, .0015) for L in ([(.122, .136, s*.010), (.150, .166, s*.018), (.182, .196, s*.026), (.214, .212, s*.032), (.246, .214, s*.036)], [(.122, .134, s*.010), (.158, .156, s*.024), (.196, .172, s*.040), (.232, .176, s*.052)]) for a, b in zip(L[:-1], L[1:])], k=.001), rau, 'rau'+k, tris=210, voxel=.0010, density=.8, cull=False, occl=False)
        # CÀNG ĐẤM: cánh tay (cửa sổ cơ hồng) · mảnh yên ngựa vàng · chốt xanh · cẳng tay · chùy đỏ
        z = s*AZ; ax = np.array([E[0]-S[0], E[1]-S[1]]); al = np.linalg.norm(ax); ax = ax/al
        def canh(P, n, s=s):
            t = ((P[:, 0]-S[0])*ax[0]+(P[:, 1]-S[1])*ax[1]); k = mix('#1c7a70', '#4cc48c', ss(n[:, 1], -.5, .7)); k = mix(k, '#e8604c', ss(t, .066, .082)); e = np.hypot((P[:, 0]-.100)/.0215, (P[:, 1]-.104)/.0098); return over(k, '#fff4dc', ss(-e, -1.22, -1.14)*(P[:, 2]*s > AZ*.99))
        F.part('canh', field([cap((*S, s*.038), (.110, .1035, z), .0135, .0165), cap((.110, .1035, z), (*E, z), .0165, .0125)], k=.006), canh, 'vai'+k, tris=520, voxel=.0017, density=1.9, cull=False)
        def co(P, n): q = np.sin((P[:, 1]-.104)*900+np.sin(P[:, 0]*60)*1.2); return mix(mix('#e8506c', '#ffb0b0', ss(q, -.2, .7)), '#fff0e8', ss(np.abs(P[:, 0]-.100), .0165, .0195))
        F.part('co', field([ell((.100, .104, s*(AZ+.0085)), .0195, .0084, .0100)]), co, 'co'+k, tris=260, voxel=.0014, density=2.2, cull=False, occl=False)
        YN = lambda P, z=z: .1212+.0085*((P[:, 0]-.120)/.022)**2-.0075*((P[:, 2]-z)/.0145)**2
        def yen(P, n, z=z): e = np.hypot((P[:, 0]-.120)/.022, (P[:, 2]-z)/.0145); k = mix('#ffa62c', '#ffe07a', ss(-e, -.8, -.1)); k = over(k, '#c8601c', ss(-np.abs((e*3.2) % 1-.5), -.16, -.06)*.55); return over(k, '#fff6d8', ss(e, .84, .90))
        F.part('yen', field([sdf(lambda P, z=z, YN=YN: np.maximum(np.abs(P[:, 1]-YN(P))*.82-.0017, (np.hypot((P[:, 0]-.120)/.022, (P[:, 2]-z)/.0145)-1)*.0145))]), yen, 'yen'+k, tris=420, voxel=.0011, box=((.094, .108, z-.018), (.146, .136, z+.018)), density=2.2, cull=False, occl=False)
        F.part('chot', field([cap((.151, .110, z), (.1535, .1225, z), .0050, .0062)]), lambda P, n: mix('#2f6cd0', '#a8e0ff', ss(n[:, 1]+n[:, 0]*.4, -.2, .9)), 'chot'+k, tris=170, voxel=.0012, density=2, cull=False, occl=False)
        d2 = np.array([C[0]-E[0], C[1]-E[1]]); L2 = np.linalg.norm(d2); d2 = d2/L2
        def cang(P, n):
            t = (P[:, 0]-E[0])*d2[0]+(P[:, 1]-E[1])*d2[1]; k = mix('#f07a4c', '#ffb05c', ss(n[:, 1], -.3, .8)); k = mix(k, DO, ss(t, .036, .052)); k = mix(k, '#ff8a7a', ss(n[:, 1]+np.abs(n[:, 2])*.5, .7, 1.4)*.5); k = over(k, '#fff0d8', ss(-np.abs(t-.045), -.0030, -.0016)); return over(k, '#8a1c34', ss(t, L2+.0095, L2+.0135)*.85)
        F.part('cang', field([ell((*E, z), .0138, .0138, .0130), (cap((*E, z), (C[0]-d2[0]*.022, C[1]-d2[1]*.022, z), .0088, .0100), .004), (ell((*C, z), .0205, .0190, .0172, (0, 0, math.degrees(math.atan2(d2[1], d2[0])))), .006), (cap((C[0]+.004, C[1]+.015, z), (C[0]+.034, C[1]+.030, z), .0052, .0018), .003)], k=.004), cang, 'tay'+k, tris=620, voxel=.0016, density=1.9, cull=False)
        for i in range(3):     # ba đôi chân đi
            x = .046-.029*i; F.part('chan', field([cap((x, .092, s*.024), (x+.006-.006*i, .060, s*.050), .0056, .0042), cap((x+.006-.006*i, .060, s*.050), (x+.010-.012*i, .003, s*.056), .0040, .0019)], k=.002), lambda P, n: mix(mix('#4c9ac8', '#ffd8a0', ss(P[:, 1], .020, .050)), '#e8743c', ss(P[:, 1], .062, .080)), f'chan{i+1}{k}', tris=170, voxel=.0014, density=.8, cull=False, occl=False)
    for i, (x, b) in enumerate(BOI):   # năm đôi chân bơi như mái chèo nhỏ
        y = .080+.1*x; F.part('boi', field([ell((x-.003, y-.026, q*.019), .0060, .0205, .0125, (0, 0, -10)) for q in (1, -1)], k=.001), lambda P, n, y=y: mix(DO, '#ffc07a', ss(P[:, 1]-y, -.040, -.012)), f'boi{i+1}', tris=220, voxel=.0017, density=.7, cull=False, occl=False)
    # quạt đuôi: tấm giữa có gai, bốn mảnh bên viền đỏ
    def duoi(P, n):
        r = np.hypot(P[:, 0]+.140, P[:, 2]*.9); k = mix(G1, '#2f9ac0', ss(r, .010, .040)); k = mix(k, '#ffe08a', ss(np.sin(np.arctan2(P[:, 2], -(P[:, 0]+.120))*26), .55, .95)*.35); k = over(k, '#ffd45a', ss(-np.abs(r-.0475), -.0040, -.0022)); return over(k, DO, ss(r, .0505, .0525))
    fan = [ell((-.172, .082, 0), .028, .0046, .020, (0, 0, -8))] + [cap((-.192, .085, q*.010), (-.205, .088, q*.013), .0034, .0012) for q in (-1, 1)]
    for q in (1, -1): fan += [ell((-.164, .078, q*.034), .031, .0040, .0145, (0, q*32, -6)), ell((-.150, .074, q*.045), .026, .0036, .0120, (0, q*60, -4))]
    F.part('duoi', field(fan, k=.003), duoi, 'duoi', tris=640, voxel=.0016, density=1.4, cull=False)
A.run()
