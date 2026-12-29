"""Extra set pieces for every chapter (static, one painted texture, one node each): shared/models/set/garden.glb"""
from figlib import *
import random
F = Fig('garden', {}, tex=1024); F.k = 1.0; F.reach = .60; F.tall = 1.2
SUM = dict(tint=(.62, .60, .78)); G0, G1, G2 = '#4f9a58', '#2f6f4a', '#9fd06a'; R = random.Random(11)
leafc = lambda P, n: mix(mix(G0, G1, ss(-n[:, 1] + .4 * nz3(P, 40, 2), -.4, .9)), G2, ss(n[:, 1] + .3 * nz3(P, 55, 4), .35, 1.1) * .6)
def two(a, b, y0, y1): return lambda P, n: mix(a, b, ss(P[:, 1], y0, y1))
def pot(h, r, col, dark, band='#fff0d8'):
    F.part('pot', field([cyl((0, 0, 0), (0, h * .78, 0), r * .72, r * .92), cyl((0, h * .76, 0), (0, h, 0), r * 1.06, r * 1.08)], k=.010), lambda P, n: over(mix(col, dark, ss(nz3(P, 18, 3), 0, 1) * .35 + ss(-n[:, 1], .2, 1) * .4), band, soft(np.abs(P[:, 1] - h * .42) - .009, .002)), 'root', tris=420, voxel=.008, **SUM)
# ── tulips in a teal pot
F.obj('tulip'); pot(.17, .120, '#4f98a8', '#2f6a80')
T = [(-.075, .40, .02, '#ff6a5e'), (.070, .44, -.02, '#ffc93c'), (.0, .36, .075, '#ff9cc4'), (-.02, .47, -.05, '#fff4e4'), (.115, .33, .045, '#ff6a5e'), (-.125, .32, -.03, '#ffc93c')]
F.part('stem', field([cap((x * .35, .15, z * .35), (x, y, z), .0085, .0070) for x, y, z, c in T]), G0, 'root', tris=200, voxel=.006, **SUM)
F.part('leaf', field([lock([(math.cos(a) * .03, .15, math.sin(a) * .03), (math.cos(a) * .10, .27, math.sin(a) * .09), (math.cos(a) * .17, .30 + .05 * (i % 2), math.sin(a) * .14)], .030, .005, 6, .35, (0, 1, 0)) for i, a in enumerate(np.arange(0, 6.28, .70))], k=.006), leafc, 'root', tris=620, voxel=.007, **SUM)
for col in sorted({t[3] for t in T}):
    q = [t for t in T if t[3] == col]; F.part('fl', field([ell((x + math.cos(a) * .017, y + .026 + .004 * i, z + math.sin(a) * .017), .023, .042, .021) for x, y, z, c in q for i, a in enumerate((.4, 2.5, 4.6))] , k=.005), lambda P, n, c=col: mix(mix(c, '#ffffff', ss(n[:, 1], .1, 1) * .30), mix(c, '#a03050', .35), ss(-n[:, 1], .0, .9) * .5), 'root', tris=170 * len(q), voxel=.0055, density=1.2, ao=.5, **SUM)
# ── hydrangea bush
F.obj('camTuCau')
F.part('leaf', field([ell((0, .15, 0), .21, .15, .17), ell((-.14, .13, .04), .13, .11, .12), ell((.15, .14, .03), .13, .12, .12)], k=.04, disp=lambda P: .024 * nz3(P, 24, 2, 2)), leafc, 'root', tris=760, voxel=.011, **SUM)
H = [(-.13, .26, .09, .080, '#7fb0f0'), (.02, .32, .08, .092, '#f29cc8'), (.16, .25, .08, .078, '#9c94ee'), (-.03, .19, .17, .074, '#8cc4f4'), (.11, .15, .16, .066, '#f6b4d4'), (-.17, .14, .13, .062, '#b0a0f0')]
for x, y, z, r, c in H:
    F.part('fl', field([ell((x, y, z), r, r * .86, r)], disp=lambda P: .0075 * np.maximum(nz3(P, 85, 5, 1), -.2)), lambda P, n, c=c: mix(mix(c, '#5a62b0', ss(-nz3(P, 85, 5, 1), -.1, .5) * .45), '#ffffff', ss(n[:, 1] + .5 * nz3(P, 85, 5, 1), .25, 1.1) * .55), 'root', tris=330, voxel=.007, density=1.3, ao=.6, **SUM)
# ── toadstools
F.obj('namDo'); M = [(0, .17, 0, .095), (.105, .10, .045, .062), (-.095, .075, .055, .050)]
F.part('stem', field([cap((x * .9, 0, z), (x, h, z), r * .34, r * .26) for x, h, z, r in M], k=.004), two('#e8dcc8', '#fffaf0', 0, .1), 'root', tris=260, voxel=.006, **SUM)
sp = [(m, math.cos(a) * q, math.sin(a) * q) for m in range(3) for a, q in ((.3, .2), (1.5, .62), (2.7, .55), (4.0, .65), (5.2, .58))]
def capc(P, n):
    c = mix('#f0574a', '#b83848', ss(-n[:, 1], -.3, .6))
    for m, u, v in sp: x, h, z, r = M[m]; c = over(c, '#fff6e6', soft(np.hypot(P[:, 0] - x - u * r, P[:, 2] - z - v * r) - r * .15, .002) * (n[:, 1] > .1) * (np.hypot(P[:, 0] - x, P[:, 2] - z) < r * 1.05))
    return over(c, '#f6e4d0', ss(-n[:, 1], .55, .8))
F.part('cap', field([ell((x, h + r * .10, z), r, r * .62, r) for x, h, z, r in M], carve=[ell((x, h - r * .42, z), r * 1.1, r * .5, r * 1.1) for x, h, z, r in M]), capc, 'root', tris=560, voxel=.006, density=1.3, **SUM)
# ── fern
F.obj('duongXi')
fr = []
for i in range(11):
    a = i * 2.4; L = .20 + .05 * (i % 3); h = .20 + .06 * ((i * 7) % 4) / 3; c, s = math.cos(a), math.sin(a) * .85
    fr.append(lock(curve([(c * .01, .0, s * .01), (c * L * .45, h, s * L * .45), (c * L * .95, h * .92, s * L * .95), (c * L * 1.25, h * .55, s * L * 1.25)]), .030, .006, 7, .30, (0, 1, 0)))
F.part('leaf', field(fr, k=.004, disp=lambda P: .006 * np.sin(np.hypot(P[:, 0], P[:, 2]) * 260)), leafc, 'root', tris=1300, voxel=.0075, **SUM)
# ── basket of apples
F.obj('gioTao')
wv = lambda P, n: mix('#d8a668', '#a87444', ss(np.sin(P[:, 1] * 230) * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 22), -.2, .8) * .8)
F.part('b', field([cyl((0, 0, 0), (0, .115, 0), .125, .155), ring((0, .118, 0), .155, .014, 'y', 26)], carve=[cyl((0, .06, 0), (0, .2, 0), .125, .140)], k=.006), wv, 'root', tris=640, voxel=.008, density=1.2, **SUM)
F.part('h', field(tube([(-.152, .118, 0), (-.13, .24, 0), (-.06, .305, 0), (.06, .305, 0), (.13, .24, 0), (.152, .118, 0)], .0105)), wv, 'root', tris=220, voxel=.007)
AP = [(-.065, .125, .035), (.055, .128, .050), (0, .130, -.055), (.082, .125, -.035), (-.085, .124, -.045), (0, .168, .010)]
for k, col in enumerate(('#f0584c', '#9cc84e', '#f8a13c')):
    q = [p for i, p in enumerate(AP) if i % 3 == k]; F.part('ap', field([ell(p, .046, .043, .046) for p in q]), lambda P, n, c=col: mix(mix(c, '#7a2a3a', ss(-n[:, 1], 0, 1) * .4), '#fff0d0', ss(n[:, 1], .5, 1) * .35), 'root', tris=180 * len(q), voxel=.006, density=1.1, **SUM)
# ── teal watering can
F.obj('binhTuoi'); en = lambda P, n: over(mix(mix('#5aa6b4', '#33708a', ss(-n[:, 1], -.1, .9) * .6), '#d4f2f4', ss(n[:, 1], .4, 1) * .4), '#fff0d8', soft(np.abs(P[:, 1] - .125) - .010, .002) * (np.abs(P[:, 0]) < .12))
F.part('b', field([cyl((0, 0, 0), (0, .165, 0), .092, .082), cyl((0, .160, 0), (0, .180, 0), .058, .056)], carve=[cyl((0, .15, 0), (0, .2, 0), .046, .046)], k=.012), en, 'root', tris=560, voxel=.007, **SUM)
F.part('s', field(tube([(.075, .055, 0), (.15, .11, 0), (.205, .205, 0)], .016) + [cap((.200, .200, 0), (.228, .236, 0), .018, .038)] + tube([(-.075, .145, 0), (-.150, .150, 0), (-.155, .085, 0), (-.082, .045, 0)], .011) + tube([(-.055, .178, 0), (-.02, .245, 0), (.045, .235, 0), (.058, .178, 0)], .010), k=.006), en, 'root', tris=620, voxel=.0065, **SUM)
# ── ginger cat, sitting
F.obj('meo')
fur = lambda P, n: over(mix(mix('#f2a45c', '#d27a3c', ss(np.sin(P[:, 1] * 95 + np.abs(P[:, 0]) * 40), .45, .95) * .8), '#a85c34', ss(-n[:, 1], .2, 1) * .35), '#fff2e0', soft(np.minimum.reduce([e2(P[:, 0], P[:, 1], 0, .085, .042, .062), e2(P[:, 0], P[:, 1], 0, .218, .040, .026)]), .006) * (P[:, 2] > .03))
def catc(P, n):
    c = fur(P, n); f = P[:, 2] > .05
    for s in (-1, 1): c = over(c, '#2c2028', soft(e2(P[:, 0], P[:, 1], s * .032, .252, .0110, .0145), .0014) * f); c = over(c, '#ffffff', soft(np.hypot(P[:, 0] - s * .032 + .003, P[:, 1] - .258) - .0040, .0010) * f); c = over(c, '#ff9c94', np.exp(-(((P[:, 0] - s * .052) / .013) ** 2 + ((P[:, 1] - .228) / .009) ** 2)) * .6 * f); c = over(c, '#ff9c94', soft(np.hypot(P[:, 0] - s * .042, P[:, 1] - .305) - .011, .004) * (P[:, 2] > .02) * (P[:, 1] > .295))
    c = over(c, '#e8687c', soft(np.hypot(P[:, 0], (P[:, 1] - .234) * 1.2) - .0065, .001) * f)
    for s in (-1, 1): c = over(c, '#8a4a3c', soft(np.abs(np.hypot(P[:, 0] - s * .009, P[:, 1] - .2265) - .0088) - .0014, .0008) * f * (P[:, 1] < .2265))
    return c
F.part('b', field([ell((0, .095, -.02), .078, .098, .080), ell((0, .245, .020), .072, .062, .060), ell((.030, .085, .050), .022, .075, .022), ell((-.030, .085, .050), .022, .075, .022), ell((.034, .014, .068), .024, .015, .030), ell((-.034, .014, .068), .024, .015, .030), ell((.066, .040, .015), .030, .040, .050), ell((-.066, .040, .015), .030, .040, .050), cap((.044, .290, .010), (.054, .332, .012), .022, .005), cap((-.044, .290, .010), (-.054, .332, .012), .022, .005)], k=.014), catc, 'root', tris=1200, voxel=.0055, density=1.8, **SUM)
F.part('t', field(tube(curve([(.03, .035, -.08), (.13, .025, -.07), (.165, .035, .01), (.12, .04, .065)]), .018), k=.01), fur, 'root', tris=240, voxel=.006)
# ── duck
F.obj('vit')
def dk(P, n):
    c = mix(mix('#fffdf4', '#d8dcea', ss(-n[:, 1], 0, 1) * .7), '#ffffff', ss(n[:, 1], .2, 1) * .5); c = over(c, '#e6e2ee', soft(np.abs(e2(P[:, 2], P[:, 1], -.03, .105, .062, .034, -8)) - .0035, .002) * (np.abs(P[:, 0]) > .04))
    for s in (-1, 1): c = over(c, '#2c2028', soft(np.hypot(P[:, 2] - .098, P[:, 1] - .238) - .0088, .0012) * (P[:, 0] * s > .012)); c = over(c, '#ffffff', soft(np.hypot(P[:, 2] - .101, P[:, 1] - .242) - .0028, .0008) * (P[:, 0] * s > .012)); c = over(c, '#ffb4a4', np.exp(-(((P[:, 2] - .098) / .012) ** 2 + ((P[:, 1] - .218) / .008) ** 2)) * .7 * (P[:, 0] * s > .012))
    return c
F.part('b', field([ell((0, .095, -.015), .072, .066, .108), ell((0, .228, .075), .050, .050, .052), cap((0, .13, .055), (0, .20, .070), .040, .036), cap((0, .110, -.09), (0, .165, -.135), .030, .008), ell((.062, .105, -.025), .016, .038, .066), ell((-.062, .105, -.025), .016, .038, .066)], k=.022), dk, 'root', tris=820, voxel=.006, density=1.6, **SUM)
F.part('beak', field([ell((0, .218, .138), .024, .009, .028), ell((0, .209, .130), .019, .006, .020)], k=.002), '#ffa53c', 'root', tris=140, voxel=.004, density=1.4)
F.part('leg', field([cap((s * .028, .045, .0), (s * .028, .008, .008), .008, .007) for s in (-1, 1)] + [ell((s * .028, .008, .026), .022, .007, .026) for s in (-1, 1)], k=.004), '#ff9a4a', 'root', tris=180, voxel=.005)
# ── cactus in a pot
F.obj('xuongRong'); pot(.13, .095, '#e08a5c', '#b0603e')
def cac(P, n): a = np.arctan2(P[:, 0], P[:, 2]); return over(mix(mix('#4fa07a', '#2f7060', ss(-np.cos(a * 11), .2, 1) * .7), '#a8dc98', ss(n[:, 1], .3, 1) * .4), '#fff6da', ss(np.cos(a * 11), .90, .98) * ss(np.sin(P[:, 1] * 170), .55, .8))
F.part('c', field([cap((0, .13, 0), (0, .34, 0), .060, .054), cap((.05, .22, 0), (.115, .235, 0), .026, .027), cap((.115, .235, 0), (.120, .31, 0), .027, .025), cap((-.05, .19, 0), (-.105, .20, 0), .023, .024), cap((-.105, .20, 0), (-.108, .255, 0), .024, .022)], k=.01, disp=lambda P: .004 * np.cos(np.arctan2(P[:, 0], P[:, 2]) * 11) * (np.abs(P[:, 0]) < .07)), cac, 'root', tris=900, voxel=.0065, density=1.4, **SUM)
F.part('fl', field([ell((math.cos(a) * .018, .398, math.sin(a) * .018), .016, .012, .016) for a in np.arange(0, 6.2, 1.2566)] + [ell((.120 + math.cos(a) * .010, .338, math.sin(a) * .010), .009, .008, .009) for a in np.arange(0, 6.2, 1.2566)], k=.003), '#ff86ae', 'root', tris=260, voxel=.0045)
# ── pumpkins
F.obj('biNgo'); PK = [(0, .11, 0, .150, '#f29a3c'), (.20, .075, .06, .100, '#f6b85a'), (-.17, .062, .075, .082, '#e8804a')]
for x, y, z, r, c in PK:
    F.part('p', field([ell((x, y, z), r, r * .74, r)], disp=lambda P, x=x, z=z, r=r: .055 * r * np.cos(np.arctan2(P[:, 0] - x, P[:, 2] - z) * 9)), lambda P, n, c=c, x=x, z=z: mix(mix(c, '#b85a34', ss(-np.cos(np.arctan2(P[:, 0] - x, P[:, 2] - z) * 9), .2, 1) * .55), '#fff0c0', ss(n[:, 1], .3, 1) * .28), 'root', tris=int(2600 * r), voxel=.009, density=1.0, **SUM)
F.part('st', field([cap((x, y + r * .62, z), (x + r * .15, y + r * 1.02, z), r * .14, r * .09) for x, y, z, r, c in PK]), '#7a9a5a', 'root', tris=180, voxel=.006)
reset(); F.build('/tmp/look/garden.glb', webp_q=76)
