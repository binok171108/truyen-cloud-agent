import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch30')
# Gấu nước: thân mập có đốt, tám chân mềm không khớp, đôi cuối chĩa ra sau; miệng tròn ở đầu mõm; 'tun' = viên khô co tròn
LX = {1: .078, 2: .022, 3: -.036}
J = dict(root=(None, (0, 0, 0)), than=('root', (0, .080, 0)), dot1=('than', (.075, .082, 0)), dot2=('than', (.020, .084, 0)), dot3=('than', (-.038, .084, 0)), dot4=('than', (-.092, .080, 0)), dau=('dot1', (.118, .088, 0)), mom=('dau', (.160, .080, 0)), tun=('root', (0, .054, 0)))
for k, d in ((1, 'dot1'), (2, 'dot2'), (3, 'dot3')):
    for s, c in ((1, 'A'), (-1, 'B')): J[f'c{k}{c}'] = (d, (LX[k], .062, s*.036))
for s, c in ((1, 'A'), (-1, 'B')): J[f'c4{c}'] = ('dot4', (-.122, .058, s*.022))
LO, MI, HI = '#8f9a92', '#e6dfc6', '#fffdf2'
def da(P, n, gut=1.0, f=430, seed=3):   # da mỏng gần như trong: kem sáng, nếp nhăn ngang, thức ăn xanh mờ bên trong
    q = nz3(P*np.array([.6, 1, 1]), 38, seed); w = np.sin(P[:, 0]*f+q*2.6); c = mix(LO, MI, ss(n[:, 1]+n[:, 2]*np.sign(P[:, 2])*.55+.12*q, -.95, .30)); c = mix(c, HI, ss(n[:, 1]+.10*q, .25, .95)*.9)
    if gut: g = ss(-np.abs(P[:, 1]-.082-.010*np.sin(P[:, 0]*52)), -.030, -.006)*ss(-P[:, 0], -.10, -.05)*ss(P[:, 0], -.125, -.085)*ss(np.abs(P[:, 2]), .030, .046); c = mix(c, mix('#7ea34c', '#b9c874', ss(nz3(P, 95, 5), -.3, .5)), g*.85*gut)
    c = mix(c, '#8e6c48', ss(w, .74, 1.0)*.26); return mix(c, '#ffffff', ss(-w, .80, 1.0)*.22)
nhan = lambda P: .0011*np.sin(P[:, 0]*430+nz3(P*np.array([.6, 1, 1]), 38, 3)*2.6)
@A('gaunuoc', J, tall=.19, reach=.215, elev=10, azim=-22, q=60)
def f(F):
    F.part('d2', field([ell((.022, .086, 0), .046, .062, .060)], disp=nhan), da, 'dot2', tris=860, voxel=.0023, tint=(.66, .56, .46))
    F.part('d3', field([ell((-.040, .087, 0), .046, .065, .063)], disp=nhan), da, 'dot3', tris=860, voxel=.0023, tint=(.66, .56, .46))
    F.part('d1', field([ell((.076, .086, 0), .040, .053, .053)], disp=nhan), da, 'dot1', tris=900, voxel=.0022, tint=(.66, .56, .46))
    F.part('d4', field([ell((-.094, .080, 0), .044, .053, .053), ell((-.122, .068, 0), .026, .034, .036)], k=.02, disp=nhan), da, 'dot4', tris=900, voxel=.0022, tint=(.66, .56, .46))
    F.part('dau', field([ell((.126, .089, 0), .036, .042, .044), ell((.148, .082, 0), .022, .028, .029)], k=.02, disp=lambda P: nhan(P)*.6), lambda P, n: da(P, n, 0, 330), 'dau', tris=900, voxel=.0020, tint=(.66, .56, .46), density=1.2)
    F.part('mom', field([cap((.150, .079, 0), (.181, .074, 0), .0195, .0160)], k=.004), lambda P, n: mix(da(P, n, 0, 520), '#d79a62', ss(P[:, 0], .176, .188)*.8), 'mom', tris=380, voxel=.0015, cull=False, density=1.3)
    F.part('moi', field(flat([ring((.1935, .0725, 0), .0112, .0046, 'x')])), lambda P, n: mix('#c9824a', '#ffd9a0', ss(n[:, 0]+n[:, 1]*.4, -.2, 1)), 'mom', tris=380, voxel=.0011, cull=False, occl=False)
    F.part('hong', field([ell((.1935, .0725, 0), .0030, .0104, .0104)]), '#5a2f3a', 'mom', tris=140, voxel=.0011, cull=False, occl=False)
    F.part('kim', field([cap((.1920, .0755, s*.0042), (.2030, .0735, s*.0022), .0018, .0007) for s in (1, -1)]), '#fff8ec', 'mom', tris=110, voxel=.0006, cull=False, occl=False)
    for s in (1, -1): eye3(F, (.146, .1005, s*.0318), .0124, 'dau', '#3a2a34', s, look=(.35, .25), tris=240)
    for k in (1, 2, 3, 4):
        for s, c in ((1, 'A'), (-1, 'B')):
            if k < 4: a, m, e = (LX[k], .064, s*.034), (LX[k]+.004, .040, s*.054), (LX[k]+.010, .017, s*.064); fw, up = np.array([.86, 0, s*.30]), 0
            else: a, m, e = (-.120, .060, s*.020), (-.148, .043, s*.031), (-.170, .026, s*.038); fw, up = np.array([-.92, 0, s*.22]), 0
            F.part('chan', field([cap(a, m, .0245, .0205), cap(m, e, .0205, .0150)], k=.012, disp=lambda P: .0009*np.sin(P[:, 1]*520)), lambda P, n: mix(mix(LO, MI, ss(n[:, 1]+n[:, 2]*np.sign(P[:, 2])*.7, -.9, .35)), mix('#8e6c48', HI, ss(n[:, 1]+n[:, 2]*np.sign(P[:, 2])*.4, -.6, .8)), ss(np.sin(P[:, 1]*520), .72, 1)*.38+ss(n[:, 1], .4, 1)*.4), f'c{k}{c}', tris=420, voxel=.0017, tint=(.66, .56, .46))
            pr = []; sd = np.array([-fw[2], 0, fw[0]])
            for q, L in ((-1.5, .82), (-.5, 1.08), (.5, 1.08), (1.5, .82)):   # bốn vuốt cong
                o = np.array(e)+fw*.010+sd*q*.0066+np.array([0, -.004, 0]); p1 = o+(fw*.012+sd*q*.0018+np.array([0, .0015, 0]))*L; p2 = o+(fw*.0205+sd*q*.0030+np.array([0, -.0095, 0]))*L; pr += [cap(tuple(o), tuple(p1), .0027, .0022), cap(tuple(p1), tuple(p2), .0022, .0007)]
            F.part('vuot', field(pr, k=.0015), lambda P, n: mix('#7a3f22', '#e8974a', ss(n[:, 1], -.4, .9)), f'c{k}{c}', tris=230, voxel=.0010, cull=False, occl=False)
    def td(P): q = nz3(P*np.array([.5, 1, 1]), 30, 7); return .0032*np.sin(P[:, 0]*165+q*2.2)+.0018*nz3(P, 70, 9)
    F.grp = 1
    F.part('vien', field([ell((0, .054, 0), .068, .046, .049)], disp=td), lambda P, n: mix(mix(mix('#94703f', '#e2c08a', ss(n[:, 1]+n[:, 2]*.5, -.9, .35)), '#fff0cc', ss(n[:, 1], .3, 1)*.8), '#7c5632', ss(-np.sin(P[:, 0]*165+nz3(P*np.array([.5, 1, 1]), 30, 7)*2.2), .45, 1)*.55), 'tun', tris=1100, voxel=.0022, tint=(.62, .52, .42), occl=False)
A.run()
