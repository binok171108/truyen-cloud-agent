import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from beast import *
A = Beasts('/home/user/book/ch26')
RED, RED2, RED3, CUT = '#dc7a52', '#8a5a80', '#ffb88a', '#eab083'
# ── hình dáng chung của tháp (cùng số với chapter-script.js)
YW, WW = [.155, .23, .31, .38, .43, .458], [.122, .098, .074, .050, .028, .010]
w_ = lambda y: np.interp(y, YW, WW)
c_ = lambda y: .022*np.clip((np.asarray(y, float)-.155)/.3, 0, 1.1)**2
def go(P, n=6, seed=3):   # gờ dọc như nến chảy
    th = np.arctan2(P[:, 2], P[:, 0]-c_(P[:, 1])); return .10*np.sin(n*th+1.2+2.2*np.sin(P[:, 1]*14))+.05*np.sin((n*2+1)*th+P[:, 1]*30)
def datdo(P, n):   # mặt ngoài: đất đỏ trát từng viên
    v = nz3(P, 210, 5, 2); c = mix(RED, RED2, ss(-n[:, 1]*.6-n[:, 2]*.2+nz3(P, 24, 2)*.5, .0, .9)*.55); c = mix(c, RED3, ss(n[:, 1]*.5+n[:, 2]*.35+n[:, 0]*.25+nz3(P, 30, 7)*.35, .25, 1.0)*.75); return mix(mix(c, '#ffd0a0', ss(v, .25, .9)*.28), '#84506c', ss(-v, .35, .95)*.30)
# ═════════ tháp ngoài đồng
@A('thap', dict(root=(None, (0, 0, 0)), than=('root', (0, .02, 0))), tall=.50, reach=.24, azim=-20)
def f(F):
    lump = lambda P: .0045*nz3(P, 46, 4, 2)+.0018*nz3(P, 150, 9)
    def d(P):
        y = P[:, 1]+.10; r = np.hypot(P[:, 0]-c_(y)*1.7, P[:, 2]*1.08); q = (r-np.interp(P[:, 1], [-.01, 0, .02, .06, .13, .21, .29, .35, .40,   .435, .458], [.215, .200, .172, .136, .108, .086, .066, .047, .030, .018, .008])*(1+go(P, 5)))*.78
        for (x, z, h, R) in ((-.088, .050, .215, .036), (.096, .024, .155, .034), (.020, .098, .125, .034), (-.02, -.09, .20, .036)): q = smin(q, np.maximum((np.hypot(P[:, 0]-x*(1-P[:, 1]*1.2), P[:, 2]-z*(1-P[:, 1]*1.2))-R*np.sqrt(np.clip(1-(P[:, 1]/h)**2, .0001, 1)))*.8, P[:, 1]-h), .030)
        return np.maximum(np.maximum(q-lump(P), P[:, 1]-.462), -P[:, 1])
    F.part('than', sdf(d)['sdf'], datdo, 'than', tris=5200, voxel=.0034, box=((-.24, -.004, -.24), (.24, .47, .24)), cull=False, tint=(.62, .44, .50))
# ═════════ ngôi sao: tháp cắt đôi, mặt cắt nằm đúng z = 0
def ong(pts, r, r1=None): return [cap((*a, 0), (*b, 0), r, r1 or r) for a, b in zip(pts[:-1], pts[1:])]
OL = lambda y: float(c_(y)-(w_(y)-.022)); OR = lambda y: float(c_(y)+(w_(y)-.022)); YS = np.linspace(.155, .372, 12)
KHOANG = ell((0, .082, 0), .112, .062, .062)
BIEN = [q for sg, O in ((-1, OL), (1, OR)) for q in ong([(sg*.086, .106), (sg*.0985, .126)]+[(O(y), y) for y in YS]+[(float(c_(.392))+sg*.006, .394)], .0118)]
GIUA = ong([(float(c_(y)), y) for y in np.linspace(.130, .394, 12)], .0192)
NGANG = [q for sg, O in ((-1, OL), (1, OR)) for y in (.218, .292) for q in ong([(O(y), y), (float(c_(y)), y-.008)], .0062)]
LO = [q for sg, O in ((-1, OL), (1, OR)) for y0 in (.196, .286) for dy in (-.010, .010) for q in ong([(O(y0+dy), y0+dy), (O(y0+dy)+sg*.060, y0+dy+.004)], .0074)]
RONG = field([KHOANG]+BIEN+GIUA+NGANG+LO, k=.0)
VUA = ell((0, .0415, 0), .0500, .0200, .040)   # buồng mối chúa
NHA = field([ell((0, .034, 0), .066, .034, .060), box((0, .0665, -.03), .110, .0032, .034, .002)], k=.004)   # vách và sàn trong tổ
VUAF = field([VUA])
def ruot(P): return np.maximum(np.minimum(np.maximum(RONG(P), -NHA(P)), VUAF(P)), -.2)   # phần rỗng
@A('thapcat', dict(root=(None, (0, 0, 0)), chua=('root', (-.004, .040, -.012)), dauc=('chua', (.027, .040, -.010)), **{f'nam{k}': ('root', (x, y, -.012)) for k, (x, y) in enumerate(((-.058, .070), (.002, .070), (.060, .070), (-.083, .040), (.083, .040)))}), tall=.47, reach=.29, elev=6, azim=0, q=78)
def f(F):
    def dac(P):
        y = P[:, 1]; r = np.hypot(P[:, 0]-c_(y), P[:, 2]*1.12); t = np.maximum((r-w_(y)*(1+go(P)*ss(-P[:, 2], .002, .03)))*.80, np.maximum(.10-y, y-.462)); x = np.abs(P[:, 0]); top = .153+.005*np.sin(P[:, 0]*31+1)+.004*np.sin(P[:, 2]*60); b = np.maximum(np.maximum(y-top, -y+.004), np.maximum(x-.272+.006*np.sin(y*40), -.118-P[:, 2])); cr = .028; q = np.stack([x-.272+cr, np.abs(y-.079)-.075+cr], 1); b = np.maximum(b, np.linalg.norm(np.maximum(q, 0), axis=1)+np.minimum(q.max(1), 0)-cr)
        return smin(t, b, .022)-.0014*nz3(P, 110, 5)*ss(-P[:, 2], .002, .02)
    def than(P): return np.maximum(np.maximum(dac(P), P[:, 2]), -ruot(P))
    def mau(P, n):
        x, y, z = P.T; cut = ss(n[:, 2], .72, .9)*(z > -.0016); dr = ruot(P*np.array([1, 1, 0])+np.array([0, 0, -.0001])); gl = .1525+.004*np.sin(x*31+1)
        dep = gl-y+.007*np.sin(x*19+.6)+.003*np.sin(x*47); soil = mix('#e4ab80', '#d0906a', ss(dep, .030, .042)); soil = mix(soil, '#b87866', ss(dep, .088, .100)); soil = mix(soil, '#ffd9a8', ss(-np.abs(dep-.036), -.0022, -.0010)*.5+ss(-np.abs(dep-.094), -.0018, -.0008)*.4); soil = soil*(1+.05*nz3(P*np.array([1, 2.5, 1]), 60, 3, 2)[:, None]); soil = mix(soil, '#f6d8b4', ss(nz3(P*np.array([1, 1.4, 1]), 90, 8), .60, .66)*.8)
        tw = mix(CUT, '#d88c62', ss(nz3(P*np.array([1, .5, 1]), 70, 4, 2), -.1, .8)*.6); tw = mix(tw, '#fbd8ac', ss(nz3(P, 210, 2), .35, .8)*.45)
        face = mix(tw, soil, ss(gl-y, -.003, .003)); inn = ss(-((w_(y)-np.abs(x-c_(y)))), -.0125, -.0085)*(y > gl); face = mix(face, '#c8683f', inn*.55)   # lớp vỏ mỏng sẫm hơn
        nest = ss(-(np.hypot(x/.130, (y-.082)/.080)-1), -.02, .02)*(y < gl); face = mix(face, '#efbd90', nest*.75)
        face = mix(face, '#fff0d4', ss(-np.abs(dr-.0016), -.0016, -.0008)*.75)
        out = datdo(P, n); gr = ss(n[:, 1], .55, .85)*(y < .175)*(np.abs(x-c_(y)) > .10); out = mix(out, mix('#d07c54', '#eab07c', ss(nz3(P, 60, 3), -.4, .6)), gr*.8); c = out*(1-cut[:, None])+face*cut[:, None]
        wall = ss(-(dr), -.0012, .0002)*(z < -.0008); dp = ss(-z, .0, .045); deep = mix(mix('#8a5058', '#5c3448', dp), '#c08070', ss(n[:, 1], .3, .9)*.55); deep = mix(deep, mix('#a8685c', '#6c3c4c', dp), nest*.8); return c*(1-wall[:, None])+deep*wall[:, None]
    F.part('khoi', than, mau, 'root', tris=6400, voxel=.0021, box=((-.285, -.002, -.122), (.285, .468, .004)), cull=False, occl=False, tint=(.62, .46, .54), ao=.5)
    # vườn nấm: tảng xốp trắng xám nhiều hốc
    gy = lambda P: (lambda q: np.sin(q[:, 0])*np.cos(q[:, 1])+np.sin(q[:, 1])*np.cos(q[:, 2])+np.sin(q[:, 2])*np.cos(q[:, 0]))(P*430)
    for k, (x, y, rx, ry) in enumerate(((-.058, .083, .0265, .0145), (.002, .084, .0265, .0150), (.060, .083, .0255, .0145), (-.083, .0495, .0150, .0105), (.083, .0495, .0150, .0105))):
        F.part(f'nam{k}', field([ell((x, y, -.020), rx, ry, .017), ell((x+rx*.35, y-.003, -.017), rx*.62, ry*.80, .015), ell((x-rx*.40, y-.002, -.018), rx*.58, ry*.86, .015)], k=.004, disp=lambda P: .0024*np.clip(np.abs(gy(P)), 0, 1)-.0014), lambda P, n: mix(mix('#b8a698', '#f4efe4', ss(np.abs(gy(P)), .02, .50)), '#ffffff', ss(nz3(P, 420, 3), .42, .55)*.8), f'nam{k}', tris=900 if k < 3 else 420, voxel=.0013, cull=False, occl=False, density=1.5)
    # mối chúa: bụng dài màu kem, vân nâu, đầu bé
    B0 = [(-.036, .0385), (-.024, .0405), (-.008, .0410), (.008, .0400), (.018, .0395)]; R0 = [.0100, .0138, .0146, .0118, .0072]
    F.part('chua', field([cap((*B0[i], -.012), (*B0[i+1], -.012), R0[i], R0[i+1]) for i in range(4)], k=.006, disp=lambda P: .0007*np.sin(P[:, 0]*620)), lambda P, n: (lambda s: over(mix(mix('#f0cfa8', '#fff6e4', ss(n[:, 1]*.6+n[:, 2]*.5, -.2, .9)), '#e6b48c', ss(np.sin(P[:, 0]*620), -.9, -.4)*0+ss(-np.sin(P[:, 0]*620), .3, .95)*.5), '#a0603c', ss(np.sin(P[:, 0]*207+.4), .72, .86)*ss(n[:, 1], .15, .5)*.9))(0), 'chua', tris=1000, voxel=.0012, cull=False, occl=False, density=1.8)
    F.part('dauc', field([ell((.0320, .0410, -.010), .0098, .0090, .0085), ell((.0235, .0400, -.0115), .0058, .0072, .0072)], k=.003), lambda P, n: mix('#a05a38', '#e8a468', ss(n[:, 1]*.6+n[:, 2]*.4, -.2, .9)), 'dauc', tris=420, voxel=.0010, cull=False, occl=False, density=2)
    eye3(F, (.0340, .0418, -.0036), .0024, 'dauc', '#2a1c24', 1, tris=120)
    for s in (1, -1): F.part('rauc', field([cap((.037, .0445, -.010+s*.003), (.0455, .0520, -.008+s*.0055), .0011, .0009)]+[ball((.037+.0085*t, .0445+.0075*t, -.010+s*.003+(.002+s*.0025)*t), .0016) for t in (.2, .45, .7, .95)], k=.0004), '#c88450', 'dauc', tris=170, voxel=.0007, cull=False, occl=False)
    for x in (.012, .019, .025): F.part('chanc', field([cap((x, .034, -.004), (x+.002, .0245, -.001), .0014, .0010)]), '#b87048', 'chua', tris=60, voxel=.0009, cull=False, occl=False)
# ═════════ mảng vách phóng to sau kính lúp: đất trát từng viên, một lỗ thủng tối
@A('mieng', dict(root=(None, (0, 0, 0))), tall=.24, reach=.25, tex=1024, azim=0, elev=0)
def f(F):
    H = lambda P: np.hypot((P[:, 0]-.064)/1.15, P[:, 1]-.008); q2 = lambda P: P*np.array([1, 1, 0])+np.array([0, 0, .03])
    d = lambda P: np.maximum(np.maximum(P[:, 2]-.0035*nz3(q2(P), 30, 3, 2)-.0022*nz3(q2(P), 90, 5)-.0045*ss(-np.abs(H(P)-.066), -.014, 0), -P[:, 2]-.040), np.maximum(np.hypot(P[:, 0], P[:, 1])-.24, -np.maximum(H(P)-.058-.004*np.sin(9*np.arctan2(P[:, 1]-.008, P[:, 0]-.064)), -P[:, 2]-.036)))
    def co(P, n): h = H(P); c = datdo(P, np.stack([0*h, n[:, 1]+.3, .6+0*h], 1)); c = mix(c, '#f0a878', ss(nz3(q2(P), 52, 11, 2), .1, .7)*.45); c = mix(c, '#7c3a38', ss(-np.abs(nz3(q2(P), 40, 6)), -.06, -.01)*.35); return mix(c, '#40202c', ss(-P[:, 2], .004, .022))
    F.part('mieng', d, co, 'root', tris=2600, voxel=.0026, box=((-.245, -.245, -.045), (.245, .245, .012)), cull=False, occl=False)
# ═════════ mối thợ (không mắt, râu thẳng như chuỗi hạt, không thắt eo)
LEG = [(.036, 24), (.012, -4), (-.012, -30)]
JT = dict(root=(None, (0, 0, 0)), than=('root', (0, .052, 0)), dau=('than', (.052, .058, 0)), bung=('than', (-.020, .056, 0)), rauA=('dau', (.104, .070, .016)), rauB=('dau', (.104, .070, -.016)))
for i, (x, a) in enumerate(LEG): JT[f'c{i}A'] = ('than', (x, .046, .020)); JT[f'c{i}B'] = ('than', (x, .046, -.020))
def moi(F, linh=False):
    H0, H1 = ('#a8562c', '#eca05c') if linh else ('#d08848', '#ffd494'); hs = 1.35 if linh else 1.0
    def bung(P, n):
        q = (P[:, 0]+.02)*-1; v = np.sin(q*330); c = mix('#ecc498', '#fff3dc', ss(n[:, 1]*.7+n[:, 2]*.2, -.4, .9)); c = mix(c, '#c89468', ss(-v, .55, .95)*.55); return mix(c, '#b88060', ss(n[:, 1], .55, .95)*ss(v, -.2, .6)*.28)
    F.part('bung', field([ell((-.062, .054, 0), .058, .034, .036), ell((-.020, .054, 0), .036, .028, .030), ell((-.100, .050, 0), .030, .024, .026)], k=.022, disp=lambda P: .0011*np.sin((P[:, 0]+.02)*-330)*ss(-P[:, 0], .01, .03)), bung, 'bung', tris=1100, voxel=.0024, cull=False)
    F.part('nguc', field([ell((.040, .057, 0), .020, .023, .025), ell((.018, .056, 0), .020, .025, .028), ell((-.004, .055, 0), .020, .026, .029)], k=.008), lambda P, n: mix(mix('#c88c5c', '#ffe0b0', ss(n[:, 1], -.3, .9)), '#a86c48', ss(-np.abs(np.sin((P[:, 0]-.007)*140)), -.16, -.04)*.5), 'than', tris=700, voxel=.0022, cull=False)
    F.part('dau', field([ell((.084, .062, 0), .034*hs, .030*(1.12 if linh else 1), .033*(1.15 if linh else 1)), ell((.106 if not linh else .118, .052, 0), .018, .015, .020)], k=.012), lambda P, n: over(over(mix(mix(H0, H1, ss(n[:, 1]*.7+n[:, 2]*.2*np.sign(P[:, 2]), -.3, .9)), '#fff4d8', ss(-np.hypot((P[:, 0]-.082)/1.6, P[:, 2]-.010), -.010, -.003)*(P[:, 1] > .08)*.8), '#f49a7c', ss(-np.hypot(P[:, 0]-.097, P[:, 1]-.056), -.0075, -.003)*(np.abs(P[:, 2]) > .015)*.55), '#8a4c30', soft(seg2(P[:, 0], P[:, 1], [(.101, .0515), (.108, .0475), (.116, .0485)], .0012), .0008)*(np.abs(P[:, 2]) > .006)), 'dau', tris=900, voxel=.0020, cull=False, density=1.4)
    for s, b in ((1, 'A'), (-1, 'B')):
        L = .040 if linh else .017; x0 = .126 if linh else .118
        F.part('ham', field([cap((x0, .048, s*.012), (x0+L*.7, .046, s*.013), .0052, .0040), cap((x0+L*.7, .046, s*.013), (x0+L, .046, s*.004), .0040, .0018)], k=.002), '#6c3428', 'dau', tris=170, voxel=.0014, cull=False)
        o, e = np.array([.104, .072, s*.016]), np.array([.176, .108, s*.052]); N_ = 10
        F.part('rau', field([cap(tuple(o), tuple(e), .0016)]+[ell(tuple(o+(e-o)*(k+.5)/N_), .0045, .0045, .0045) for k in range(N_)]), lambda P, n: mix('#c07c48', '#ffe0a8', ss(n[:, 1], -.3, .8)), 'rau'+b, tris=560, voxel=.0014, cull=False, occl=False)
        for i, (x, a) in enumerate(LEG):
            r = math.radians(a); k = (x+math.sin(r)*.030, .060, s*.052); t = (x+math.sin(r)*.056, .004, s*.074); F.part('chan', field([cap((x, .046, s*.018), k, .0060, .0048), cap(k, t, .0046, .0026), cap(t, (t[0]+.010, .0025, t[2]+s*.003), .0030, .0020)], k=.002), lambda P, n: mix('#c08450', '#ffdca4', ss(n[:, 1], -.4, .8)), f'c{i}{b}', tris=230, voxel=.0017, cull=False, occl=False)
@A('moitho', JT, tall=.13, reach=.19, tex=512, azim=-32, elev=24)
def f(F): moi(F)
@A('moilinh', JT, tall=.13, reach=.20, tex=512, azim=-32, elev=24)
def f(F): moi(F, True)
A.run()
