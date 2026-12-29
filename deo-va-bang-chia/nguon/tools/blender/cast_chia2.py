"""Three friends of the times-table book:  bpy311 cast_chia2.py -- OUTDIR ongrua,besao,tien,gay      (own designs of Cốm's world)
ongrua = an old, slow and kind turtle: brown hexagon shell, silver brows and beard, small round glasses low on his nose, a knitted scarf.
besao  = a baby star with a chubby body, in a romper and a glowing green nightcap.
tien   = the wind fairy, a grown-up as small as a flower: face made like Mẹ's (ba_me3), jade hair wound like a gust, a dress of petals, dragonfly wings, arms with elbows (tay.js); she stands on a little whirl of wind.
gay    = the walking stick of ongrua, a separate prop."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cast_ban as CB, ba_me3 as BM, cast_nguoi as CN
from cast_ban import *
from ba_me3 import mat_truoc, unit, outline, xuong, canhtay
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = args[0] if args else '/tmp/cast2_out'; ONLY = args[1].split(',') if len(args) > 1 else ['ongrua', 'besao', 'tien', 'gay']; os.makedirs(OUT, exist_ok=True)
NHO = os.environ.get('SHOT')
_msh = Fig._mesh
def _bao(self, p):
    try: ob = _msh(self, p); print('   phần', p['name'], p['tris'] and round(p['tris'] * (1 if p['tris'] < 200 else self.k)), flush=True); return ob
    except ValueError as e: raise ValueError(p['name']) from e
Fig._mesh = _bao
def ben(f, y, z, s, dx=0.):          # a point on the side of a form
    x = np.linspace(.13, 0, 261); h = np.nonzero(f(np.stack([x, np.full(261, y), np.full(261, z)], 1)) <= 0)[0]; return (s * (float(x[h[0]] if len(h) else 0) + dx), y, z)
def mi(F, cx, cy, rx, ry, lidcol, ink, cao=.62, xuoi=.30):
    """soft upper lids: an arch that droops a little to the outside, so the look is kind and a bit sleepy"""
    for p in F.parts:
        if p['name'] != 'eye': continue
        def c2(P, n, c0=p['color']):
            c = np.asarray(colfn(c0)(P, n), float); s = np.sign(P[:, 0]); u = (np.abs(P[:, 0]) - cx) / rx; y = cy + ry * (cao + .12 - .42 * u * u - xuoi * .5 * u); c = over(c, lidcol, soft(y - P[:, 1], .0006)); return over(c, ink, soft(np.abs(P[:, 1] - y) - .0010, .0005))
        p['color'] = c2
def tintof(F, t, *names):
    for p in F.parts:
        if p['name'] in names: p['tint'] = np.array(t)
onf = lambda f, x, y, dz=0.: (x, y, float(mat_truoc(f, x, y)) + dz)          # a point on the front of a form

# ═════════ Ông Rùa
def ongrua():
    J = rig(neck=.180, sh=(.058, .158, .004), hip=(.036, .062, 0), mouth=(0, .2330, .118), eyes=(0, .3060, .092)); F = fig('ongrua', J, reach=.26)
    G, G1, G2 = '#c3cc92', '#93a468', '#e2e9bd'; SV, SV1 = '#f7f8fb', '#b9c0d2'; SH, SH1, SH2, KE, RIM = '#bf8547', '#8d5a31', '#ecbd78', '#74482a', '#f1d6a0'; TT = (.62, .62, .50)
    skin = pelt(G, G1, G2, amt=.07)
    # a pear-shaped old head: narrow at the crown, heavy soft cheeks, a long blunt nose
    H = field([ell((0, .3060, .002), .0900, .0830, .0880), ell((0, .2600, .024), .0940, .0520, .0700), (ell((0, .2560, .082), .0520, .0330, .0400), .022)], k=.030)
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .012; c = skin(P, n); c = patch(c, P, n, np.where(fr, e2(x, y, 0, .2370, .0700, .0350), 1), '#f4f1cf', edge=.0070, shade='#d6cf9a')
        for a, b, q in ((.046, .016, .012), (.020, -.030, .010), (.064, -.026, .008), (-.050, .000, .011), (-.026, -.040, .009), (-.012, .030, .009)): c = over(c, '#a5b478', soft(np.hypot(x - a, P[:, 2] - b) - q, .0018) * (n[:, 1] > .25) * .75)
        ax = np.abs(x)
        for pts, w in (([(.0600, .2990), (.0680, .3000), (.0750, .3040)], .0009), ([(.0600, .2945), (.0670, .2935), (.0740, .2950)], .0008), ([(.0270, .2835), (.0400, .2800), (.0530, .2840)], .0009)): c = over(c, '#7f9058', soft(seg2(ax, y, pts, w, w * .4), .0006) * fr * .62)      # smile lines and soft bags under the eyes
        c = over(c, '#6d7d4c', soft(np.hypot((ax - .0085) * 1.0, (y - .2665) * 1.3) - .0021, .0006) * (P[:, 2] > .085) * .9)
        return face(c, P, cy=.300, bx=.0720, by=-.0440, br=(.0170, .0115), blush='#f59a86', ba=.80)
    F.part('head', H, head_c, tris=1640, density=1.35, voxel=.0022, tint=TT)
    eyes_(F, ('#2b2a2c', '#6b5636', '#d8b878'), cx=.0390, cy=.3060, rx=.0165, ry=.0205, ink='#4c4a3a', rim='#fffdf2'); mi(F, .0390, .3060, .0165, .0205, '#b4c184', '#5d6444'); mouth_part(F, .2300, .0165, .0110, inside='#93384a', tongue='#f59aa0', ink='#6d6a48')
    silver = lambda P, n: mix(mix(mix(SV, SV1, ss(np.sin(P[:, 0] * 900 + nz3(P, 60, 3, 2) * 5), .1, 1) * .35), SV1, ss(-n[:, 1], -.1, 1) * .55), '#ffffff', ss(n[:, 1], .3, 1) * .6)
    # silver: bushy brows, a moustache in two sweeps, a long soft beard
    br = []
    for s in (-1, 1): br += [lock([M(s, onf(H, .0170, .3395, .0030)), M(s, onf(H, .0360, .3480, .0050)), M(s, onf(H, .0580, .3400, .0060)), M(s, onf(H, .0700, .3250, .0080))], .0072, .0022), lock([M(s, onf(H, .0240, .3420, .0040)), M(s, onf(H, .0420, .3540, .0060)), M(s, onf(H, .0600, .3510, .0085))], .0052, .0014)]
    F.part('may', field([br], k=.0035), silver, 'head', tris=520, voxel=.0014, cull=False, tint=(.74, .76, .86))
    ria = [lock([(s * .0030, .2540, .1215), (s * .0170, .2530, .1190), (s * .0320, .2450, .1080), (s * .0470, .2480, .0960)], .0066, .0016) for s in (-1, 1)]
    F.part('ria', field([ria], k=.003), silver, 'head', tris=420, voxel=.0014, cull=False, tint=(.74, .76, .86))
    rau = [lock([(x0 * 1.05, .2140 + abs(x0) * .10, .0960 - abs(x0) * .55), (x0 * 1.30, .1940, .1030 - abs(x0) * .45), (x0 * 1.0 + c, y1 + .016, .1010 - abs(x0) * .3), (x0 * .55 + c, y1, .1060 - abs(x0) * .3)], r0, .0022) for x0, y1, r0, c in ((0, .1360, .0155, .004), (.0160, .1540, .0115, .002), (-.0160, .1500, .0115, .003), (.0290, .1760, .0085, 0), (-.0290, .1740, .0085, 0))]
    F.part('rau', field([rau], k=.0035), silver, 'head', tris=540, voxel=.0017, cull=False, tint=(.74, .76, .86))
    F.part('toc', field([lock([(x, .3830, z), (x * 1.5 + .002, .4000, z - .004), (x * 2.2 + .010, .4070, z + .010)], .0058, .0014) for x, z in ((-.006, .012), (.004, .004), (.000, .022))], k=.003), silver, 'head', tris=240, voxel=.0014, cull=False, tint=(.74, .76, .86))
    # round wire glasses that slid down his nose
    g = []; X0, Y0, R0, tr = .0262, .2820, .0215, .0014; ts = np.linspace(0, 2 * math.pi, 25); zc = np.polyfit([.006, .02, .035, .048], [mat_truoc(H, x, .2790) + .0045 for x in (.006, .02, .035, .048)], 2); zf = lambda x, y: float(np.polyval(zc, abs(x))) - (y - Y0) * .28
    for s in (-1, 1):
        q = [(s * X0 + R0 * math.cos(t), Y0 + R0 * .96 * math.sin(t)) for t in ts]; g += [cap((*a, zf(*a)), (*b, zf(*b)), tr) for a, b in zip(q, q[1:])]; e = s * (X0 + R0); pt = [(e, Y0 + .004, zf(e, Y0 + .004))] + [ben(H, y_, z_, s, .0022) for y_, z_ in ((.2910, .058), (.2940, .040), (.2970, .020), (.2985, .000), (.2950, -.016))]; g += [cap(a, b, tr) for a, b in zip(pt, pt[1:])]
    i = X0 - R0; g += [cap((-i, Y0 + .003, zf(i, Y0 + .003)), (0, Y0 + .0055, zf(0, Y0) + .001), tr), cap((0, Y0 + .0055, zf(0, Y0) + .001), (i, Y0 + .003, zf(i, Y0 + .003)), tr)]
    F.part('kinh', field(g, k=0), lambda P, n: mix('#a8773a', '#f3d58c', ss(n[:, 1], -.2, .9) * .8), 'head', tris=860, voxel=.0010, cull=False, occl=False, ao=0)
    T = field([ell((0, .112, 0), .068, .063, .058), ell((0, .154, .002), .052, .036, .045), cap((0, .170, .004), (0, .215, .010), .034, .036)], k=.028)
    def body_c(P, n):
        x, y, z = P.T; d = np.where(z > 0, e2(x, y, 0, .108, .050, .058), 1); c = patch(skin(P, n), P, n, d, '#f8e9bf', shade='#dcc186'); g_ = np.minimum(np.minimum(np.abs(y - .1240 + 4 * x * x), np.abs(y - .0900 + 4 * x * x)), np.abs(x)); return over(c, '#d3ae6c', soft(g_ - .0008, .0008) * soft(d + .004, .001) * .75)
    F.part('than', T, body_c, 'spine', tris=900, voxel=.0022, tint=TT)
    # the shell: true hexagons, raised in the middle
    C0 = np.array([0, .1220, -.0300]); Rr = np.array([.0960, .0930, .0780]); a_ = .60; pts = np.array([(a_ * (i + j / 2), a_ * j * .8660) for i in range(-4, 5) for j in range(-3, 4)]); pts = pts[np.hypot(*pts.T) < 1.75]; dome = ell(tuple(C0), *Rr)['sdf']
    def cells(P): q = (P - C0) / Rr; r = np.hypot(q[:, 0], q[:, 1]); k = np.arctan2(r, np.maximum(-q[:, 2], 1e-3)) / (math.pi / 2) / np.maximum(r, 1e-6); U = np.stack([q[:, 0] * k, q[:, 1] * k], 1); D = np.sort(np.linalg.norm(U[:, None] - pts[None], axis=2), 1); return D[:, 1] - D[:, 0], D[:, 0]
    def shell(P):
        d = dome(P); m = np.abs(d) < .014; e = np.zeros(len(P))
        if m.any(): e[m] = ss(cells(P[m])[0], 0, .17)
        return smax(d - .0062 * e + .003, P[:, 2] + .0290, .004)
    def shell_c(P, n):
        g_, r = cells(P); c = mix(mix(SH, SH1, ss(-n[:, 1], -.1, 1) * .45), SH2, ss(n[:, 1], .1, 1) * .35 + ss(-r, -.17, -.03) * .55); c = over(c, SH1, soft(np.abs(r - .175) - .010, .010) * .40); return over(c, KE, ss(-g_, -.070, -.018) * .80)
    F.part('mai', shell, shell_c, 'spine', tris=1300, voxel=.0020, density=1.1, tint=(.66, .52, .46))
    F.part('vien', sdf(lambda P: (lambda q: np.hypot((np.hypot(q[:, 0], q[:, 1] * .0960 / .0930) - .0930), (q[:, 2] - .0030) * .85) - .0100)(P - C0))['sdf'], lambda P, n: over(mix(RIM, '#dba865', ss(-n[:, 1], -.1, 1) * .5), '#c9914f', soft(np.abs((np.arctan2(P[:, 0], P[:, 1] - .122) / math.pi * 9) % 1 - .5) - .03, .02) * .7), 'spine', tris=700, voxel=.0020, tint=(.78, .62, .50))
    # a thick knitted scarf, dusty blue with cream bands
    B0, B1, CR = '#6f9fc0', '#48759b', '#fff2d8'
    def knit(P, n, u, v, band):
        c = cloth_(B0, B1)(P, n); c = over(c, CR, band); k = np.abs(((v / .0062 + np.abs((u / .0078) % 1 - .5) * .9)) % 1 - .5); return c * (1 - .15 * ss(k, .28, .48))[:, None]
    def khan_c(P, n): a = np.arctan2(P[:, 0], P[:, 2]); u = a * .055; return knit(P, n, P[:, 1] + np.hypot(P[:, 0], P[:, 2]) * .8, u, soft(np.abs((a * 5 / math.pi) % 1 - .5) - .11, .03))
    F.part('khan', field([ring((0, .1870, .006), .0540, .0155, n=26)], disp=lambda P: .0011 * np.sin(np.arctan2(P[:, 0], P[:, 2] - .006) * 26)), khan_c, 'spine', tris=880, voxel=.0020, density=1.1, cull=False)
    zt = lambda y: .0690 + .010 * np.sin(np.clip((.185 - y) / .075, 0, 1) * 2.6)
    def duoi_k(P): x, y, z = P.T; x0 = .0420 + (.180 - y) * .14; f_ = .0030 * (np.abs((((x - x0) / .0066) % 1) - .5) * 2) * (y < .100); return np.maximum(rr(x, y - f_, x0, .1400, .0170, .0440, .005), np.abs(z - zt(y) + .10 * (x - .042) + 4 * (x - .042) ** 2) - .0062) * .85
    F.part('duoikhan', field([sdf(duoi_k), (ell((.0400, .1830, .0620), .0190, .0160, .0140), .008)], k=.004), lambda P, n: over(knit(P, n, P[:, 0], P[:, 1], soft(np.abs(((P[:, 1] - .104) / .024) % 1 - .5) - .17, .05) * (P[:, 1] < .168)), CR, soft(P[:, 1] - .1030, .0008)), 'spine', tris=460, voxel=.0017, density=1.2, cull=False)
    legs(F, skin, x=.0370, h=.060, r=.0285, foot=(.0290, .0190, .0370), pads='#7f9058', tint=TT); arms(F, skin, sh=(.058, .158, .010), el_=(.088, .134, .020), ha=(.098, .108, .035), r=(.0195, .0175, .0200), tint=TT)
    F.part('duoi', field([lock([(0, .058, -.050), (0, .036, -.086), (.004, .030, -.112)], .0150, .0040)], k=.004), skin, 'spine', tris=170, voxel=.0018)
    return F, 1.0

# ═════════ Bé Sao
def besao():
    J = rig(neck=.148, sh=(.042, .126, 0), hip=(.0260, .052, 0), mouth=(0, .2170, .074), eyes=(0, .2480, .072), spine=.058); F = fig('besao', J, reach=.24, tall=.50)
    Y0, Y1, Y2 = '#ffe794', '#ffcc62', '#fff8d2'; TT = (.97, .80, .60); cy = .2440; at = lambda a, r, z=0.: (r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)), z)
    # a soft star: a round face in the middle, five plump points
    H = field([ell((0, cy, .004), .0740, .0710, .0690)] + [(cap(at(a, .030), at(a, r), .0470, .0170), .022) for a, r in ((90, .118), (17, .124), (163, .124), (-51, .110), (-129, .110))], k=.022)
    def skin(P, n): return mix(mix(Y0, Y1, ss(-n[:, 1], -.10, 1) * .50), Y2, ss(n[:, 1], .25, 1) * .55)
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .006; c = skin(P, n); c = mix(c, '#ffc04e', ss(np.hypot(x, y - cy), .078, .142) * .62); c = mix(c, '#fff4c4', np.exp(-((x / .056) ** 2 + ((y - cy - .002) / .048) ** 2)) * .55 * fr)
        for a, b, q in ((.108, .276, .0032), (.094, .262, .0017), (-.112, .274, .0028), (-.062, .164, .0026), (.068, .170, .0030), (.056, .158, .0015)): c = over(c, '#fffdf0', soft(np.hypot(x - a, y - b) - q, .0006) * fr * .95)
        return face(c, P, cy=.248, bx=.0590, by=-.0300, br=(.0165, .0115), blush='#ff8a92', ba=.95, brow='#c98a3a', bp=((.025, .0355), (.035, .0370), (.045, .0320)), bw=.0018)
    F.part('head', H, head_c, tris=2000, density=1.45, voxel=.0021, tint=TT)
    eyes_(F, ('#3a2418', '#8a5426', '#ffc45e'), cx=.0340, cy=.2465, rx=.0175, ry=.0225, ink='#4a2c1c', rim='#fffaf0'); mouth_part(F, .2160, .0125, .0100, inside='#a03c40', tongue='#ff9a96', ink='#8a4a30')
    # the nightcap sits on the top point like on a small head, flops over to one side and glows softly
    N0, N1, N2, NW = '#86f0b8', '#45c795', '#d2ffe0', '#f7fff0'; line = lambda P: P[:, 1] - .3240 + .14 * P[:, 0] + .10 * P[:, 2]
    path = [np.array(p) for p in curve([(0, .3340, -.002), (.007, .3680, -.006), (-.010, .3960, -.010), (-.048, .4060, -.006), (-.086, .3860, .010), (-.106, .3460, .026)], 5)]; rad = np.interp(np.linspace(0, 1, len(path)), [0, .2, .45, .7, 1], [.0440, .0400, .0310, .0215, .0110]); Q_ = np.array(path); tr = cKDTree(Q_)
    cone = field([cap(tuple(path[i]), tuple(path[i + 1]), rad[i], rad[i + 1]) for i in range(len(path) - 1)], k=.010, disp=lambda P: .0013 * np.sin(P[:, 0] * 150 + P[:, 1] * 60) * ss(P[:, 1], .345, .375))
    mu = lambda P: smax(smin(np.maximum(H(P) - .0060, np.maximum(.30 - P[:, 1], np.abs(P[:, 0]) - .050)), cone(P), .014), -line(P) + .002, .004)
    sao_ = []
    for t, a in ((.10, 10), (.16, -48), (.14, 75), (.30, -14), (.36, 40), (.33, -80), (.52, 5), (.62, -45), (.55, 80), (.74, 10), (.12, 150), (.30, 180), (.55, 170), (.20, -140), (.80, 180)):
        i = int(t * (len(Q_) - 1)); T_ = Q_[i + 1] - Q_[i]; T_ /= np.linalg.norm(T_); f0 = np.array([0, 0, 1.]) - T_ * T_[2]; f0 /= np.linalg.norm(f0); r0 = np.cross(T_, f0); d = f0 * math.cos(math.radians(a)) + r0 * math.sin(math.radians(a)); u = np.cross(T_, d); sao_.append((Q_[i] + d * rad[i], u, T_, .0056 * (1 - .40 * t)))
    def mu_c(P, n):
        c = mix(mix(N0, N1, ss(-n[:, 1], -.15, 1) * .55), N2, ss(n[:, 1], .15, 1) * .60)
        for p, u, v, R in sao_: q = P - p; m = np.linalg.norm(q, axis=1) < R * 2.2; a, b = q @ u, q @ v; an = np.arctan2(b, a); c = over(c, NW, soft(np.hypot(a, b) - R * (.72 + .30 * np.cos(an * 5 - math.pi / 2)), .0005) * m)
        return c
    F.part('mu', mu, mu_c, 'head', tris=1300, voxel=.0020, density=1.15, cull=False, tint=(.56, .80, .78))
    F.part('vien', sdf(lambda P: np.hypot(np.maximum(np.abs(np.hypot(P[:, 0], P[:, 2] * 1.02 + .001) - .0470) - .0010, 0), np.maximum(np.abs(line(P)) - .0060, 0)) - .0072 - .0010 * nz3(P, 170, 5, 2) - .0008 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 22))['sdf'], lambda P, n: mix(mix(NW, '#b4ead0', ss(-n[:, 1], -.1, 1) * .7), '#ffffff', ss(n[:, 1], .3, 1) * .5), 'head', tris=700, voxel=.0019, cull=False, tint=(.70, .86, .82))
    F.part('bong', field([ball((-.1080, .3290, .0290), .0190)], disp=lambda P: .0022 * nz3(P, 150, 7, 2)), lambda P, n: mix(mix('#fdfff0', '#b9f2cc', ss(-n[:, 1], -.1, 1) * .6), '#ffffff', ss(n[:, 1], .2, 1) * .6), 'head', tris=260, voxel=.0017, cull=False, tint=(.74, .88, .80))
    # a round baby body in a romper
    T = field([ell((0, .0880, .002), .0540, .0490, .0500), ell((0, .1240, 0), .0400, .0300, .0370), ball((0, .1480, 0), .0280)], k=.026)
    F.part('than', T, skin, 'spine', tris=420, voxel=.0022, tint=TT)
    R0, R1 = '#dff8ea', '#9fd9c0'
    def ro_c(P, n):
        x, y, z = P.T; fr = z > 0; c = cloth_(R0, R1)(P, n); a = np.arctan2(x, z) * .055; r_ = np.floor((y - .05) / .020); c = over(c, '#8fe0b8', soft(np.hypot(((a / .024 + .5 * (r_ % 2)) % 1 - .5) * .024, (((y - .05) / .020) % 1 - .5) * .020) - .0024, .0005) * ~(fr & (np.abs(x) < .0065)) * .9)
        c = over(c, '#5ccf9e', soft(np.abs(np.abs(x) - .0062) - .0005, .0004) * fr * (y > .070) * .8); c = stitch(c, P, y - .1385 + 0 * x, '#5ccf9e'); return c
    wear(F, 'ao', T, .0050, lambda P: np.maximum(.036 - P[:, 1], P[:, 1] - .1440), ro_c, tris=1000, density=1.15)
    F.part('co', field([sdf(lambda P: (lambda a: np.hypot((np.hypot(P[:, 0], P[:, 2]) - .0390 - .0022 * np.cos(a * 9)) * .8, (P[:, 1] - .1470 - .0012 * np.cos(a * 9)) * 1.35) - .0072)(np.arctan2(P[:, 0], P[:, 2])))]), lambda P, n: mix(mix('#ffffff', '#c9efe0', ss(-n[:, 1], -.1, 1) * .7), '#ffffff', ss(n[:, 1], .3, 1)), 'spine', tris=520, voxel=.0018, cull=False, tint=(.74, .88, .84))
    F.part('cuc', field([[ell(onf(T, 0, y, .0058), .0046, .0046, .0032) for y in (.126, .108, .090)]]), '#ffd35c', 'spine', tris=150, voxel=.0010, cull=False)
    legs(F, skin, x=.0270, h=.048, r=.0235, foot=(.0235, .0165, .0300), fz=.010, tint=TT); trouser(F, cloth_(R0, R1), x=.0265, top=.0740, hem=.0300, r=.0262, cuff='#8fe0b8')
    arms(F, skin, sh=(.0400, .1260, 0), el_=(.0640, .1060, .006), ha=(.0765, .0880, .018), r=(.0185, .0172, .0190), sleeve=(cloth_(R0, R1), .72), tint=TT); tintof(F, (.62, .80, .78), 'ongtay', 'ong', 'ao')
    return F, .95

# ═════════ Cô Tiên
def tien():
    SK = '#ffe4d8'; H0, H1, HS = '#a3e0cf', '#5cad a2'.replace(' ', ''), '#f2fffa'; sx, hp, nk, sy, lx = .0400, .1640, .2780, .2560, .0200
    W, C, H = .0720, .2860, .1720; Yy = lambda t: C + H * t; ey = Yy(.440); ny = Yy(.296); my = Yy(.186); cx = W * .420; E = (.0154, .0204)
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, hp, 0)), 'head': ('spine', (0, nk, 0)), 'armA': ('spine', (sx, sy, 0)), 'armB': ('spine', (-sx, sy, 0)), 'legA': ('root', (lx, hp, 0)), 'legB': ('root', (-lx, hp, 0)), 'mouth': ('head', (0, my, W * .85)), 'eyes': ('head', (0, ey, W * .85))}
    F = BM.Lon('tien', sx, (0, ey, W * .85), (0, my, W * .85)); F.J = J; F.k = .5; F.tall = .62; F.reach = .30; F.skinf = BM.da(SK, '#f6b49c')
    # ── face: an oval that narrows softly to a small chin, with real cheeks, nose and lips
    rows = [(-.005, .20), (.035, .400), (.095, .620), (.185, .815), (.30, .945), (.44, 1.), (.60, 1.), (.74, .945), (.84, .80), (.90, .58), (.94, .30), (.95, 0)]
    K_, C_ = BM.khoi(W, Yy, ey, ny, my, cx, *E, nose=.80, lip=.70); C_ = C_[:-1]; head = unit(field(BM.egg(W, H, C, rows, .66) + K_ + [(cap((0, .262, -.006), (0, Yy(.12), -.005), .0165, .0165), .012)], carve=C_, kc=.013))
    da_ = BM.mat_da(SK, F, W, Yy, '#ff93a4', ('#5f9a90', .90), (.00150, .00055), [(W * .22, Yy(.640)), (W * .38, Yy(.655)), (W * .54, Yy(.650)), (W * .70, Yy(.620))], ny, .80)
    # ── hair: a side parting, a fringe that sweeps away, wisps by the cheeks, everything drawn up into a whirl
    G = lambda s, p: [(s * a, b, c) for a, b, c in p]; top = Yy(.97); L = []
    L += [lock([(.018, top - .010, .034), (-.012, top - .018, .058), (-.044, top - .042, .062), (-.068, top - .078, .046), (-.0745, top - .108, .030)], .0125, .0030), lock([(.018, top - .016, .044), (-.004, top - .030, .066), (-.032, top - .052, .070), (-.056, top - .080, .060)], .0088, .0012),
          lock([(.018, top - .008, .014), (-.034, top - .012, .036), (-.066, top - .044, .034), (-.079, top - .090, .016)], .0150, .0060),
          lock([(.018, top - .010, .034), (.040, top - .024, .052), (.062, top - .052, .050), (.0745, top - .090, .032)], .0115, .0030), lock([(.018, top - .016, .044), (.034, top - .034, .062), (.052, top - .060, .062)], .0076, .0010),
          lock([(.018, top - .008, .014), (.050, top - .020, .030), (.074, top - .060, .024), (.080, top - .100, .010)], .0140, .0060)]
    for s, u in ((-1, 0.), (1, .010)): L += [lock(G(s, [(.0690, Yy(.66), .0400), (.0760, Yy(.48), .0400), (.0745, Yy(.28) + u, .0430), (.0700, Yy(.12) + u, .0470), (.0740, Yy(-.02) + u, .0490), (.0830, Yy(-.03) + u, .0500)]), .0056, .0009, 5)]
    crown = (.004, top - .002, -.030); xo = strands(crown, 26, .0012, 3)
    # a round knot high at the back, combed round and round, and three gusts of hair that blow away from it
    O = np.array([.002, top + .0200, -.0300]); ax = np.array([.30, .86, .34]); ax /= np.linalg.norm(ax)
    def xoay(P): q = P - O; u = np.cross(ax, [0, 0, 1.]); u /= np.linalg.norm(u); w = np.cross(ax, u); return np.arctan2(q @ w, q @ u), q @ ax
    def mo(P): q = P - O; return ss(np.linalg.norm(np.cross(q, ax), axis=1), .003, .014)          # the relief fades at the two poles
    def gan(P): a, t = xoay(P); return .0022 * np.sin(a * 4 + t * 150) * mo(P)
    GU = [[(-.014, .012, .012), (-.040, .028, .011), (-.070, .025, .011), (-.090, .006, .012), (-.086, -.011, .014), (-.073, -.010, .014)], [(-.014, -.008, .016), (-.040, -.004, .016), (-.066, -.013, .012), (-.088, -.030, .010), (-.104, -.029, .010), (-.108, -.019, .010)], [(-.004, .022, .000), (-.024, .044, .000), (-.050, .052, .000), (-.070, .044, .002), (-.072, .033, .002), (-.064, .031, .002)]]
    gu = [lock([tuple(O + np.array(q)) for q in g_], r_, .0018, 5) for g_, r_ in zip(GU, (.0128, .0092, .0098))]
    bkh = field([ell(tuple(O), .0360, .0345, .0350)], disp=gan); bui = field([sdf(bkh)] + [(q, .0055) for q in gu])
    khoa = field([(q, .0) for q in L], disp=xo); mui = field([ell((0, Yy(.60), -.006), W * 1.085, H * .422, W * 1.075), ell((0, Yy(.42), -.024), W * .90, H * .27, W * .74)] + [(q, .006) for q in L], k=.020, carve=[ell((0, Yy(.33), .080), W * .90, H * .455, .0610), cap((0, nk - .02, .040), (0, nk - .10, .075), .043, .042)], kc=.008, disp=xo)
    toc = lambda P: np.minimum(mui(P), khoa(P))
    Fig.part(F, 'head', head, BM.bongda(da_, W, Yy, ey, ny, my, cx, *E, toc, .62, (.965, .825, .805)), 'head', tris=2360, density=1.6, voxel=.0015, ao=.40, tint=(.92, .76, .74))
    CN._eye(F, cx, ey, *E, '#1d4a5e', '#3f97a4', '#b4f4e4', ink='#3a4250', lash=True, wing=1.05)
    for p in F.parts[-2:]: p['tris'] = 480
    BM.moi(F, my, .0128, .0021, .0062, '#ef8090', '#ffc9cc', .0034); BM.tai(F, W * .985, Yy(.40), -.002, SK, h=.0150); [p.update(tris=90) for p in F.parts[-2:]]; F.parts[-3]['tris'] = 360
    hp_ = hair_paint(H0, H1, HS, crown, 30, (.46, .16), 4, .62)
    def mtoc(P, n): c = hp_(P, n); a = np.arctan2(P[:, 0], P[:, 2] + .01); t = nz3(np.stack([np.cos(a) * 60, np.sin(a) * 60, P[:, 1] * 2.2], 1), 1, 21, 1); c = mix(c, H1, ss(t, .10, .60) * .34); return mix(c, '#d4f6ea', ss(-t, .16, .65) * .35)
    Fig.part(F, 'toc', toc, mtoc, 'head', tris=1760, density=1.0, voxel=.0019, cull=True, ao=1.0, tint=(.50, .70, .72))
    kb = hair_paint(H0, H1, HS, tuple(O + ax * .036), 20, (.45, .18), 7, .66)
    def mbui(P, n): a, t = xoay(P); v = np.sin(a * 4 + t * 150) * mo(P); g_ = soft(bkh(P) - .0015, .0015); c = mix(kb(P, n), H1, ss(-v, .35, 1.) * .55 * g_); c = mix(c, HS, ss(v, .55, 1.) * .34 * g_ * ss(n[:, 1], -.3, .5)); return mix(c, HS, (1 - g_) * (ss(n[:, 1], .2, .9) * .45 + ss(-P[:, 0], .03, .11) * .35))
    Fig.part(F, 'bui', bui, mbui, 'head', tris=1040, density=1.0, voxel=.0016, cull=True, tint=(.50, .70, .72))
    # ── a wreath of small leaves, three white flowers
    la, hoa = [], []; Rm = rotm((-16, 0, 0)); ow = np.array([0, Yy(.80), -.010])
    ws = lambda a: ow + Rm @ np.array([W * 1.03 * math.sin(a), 0, W * 1.02 * math.cos(a)])
    for i in range(14):
        a = 2 * math.pi * (i + .5) / 14; p = ws(a); o = np.array([p[0], 0, p[2] + .01]); o /= np.linalg.norm(o); z = np.linspace(-.02, .03, 101); q = p[None] + o[None] * z[:, None]; dd = toc(q); k = np.nonzero(dd < 0)[0]; p = q[k[-1]] + o * .0022 if len(k) else p; la.append((p, a, i))
    def leaf(p, a, i):
        R = rotm((0, math.degrees(a), 0)) @ rotm((-14, 14 * (-1) ** i, 34 * (-1) ** i + 8)); return p, R
    LF = [leaf(*q) for q in la]
    def vong_f(P):
        d = np.full(len(P), 9.)
        for p, R in LF:
            q = (P - p) @ R; m = (np.abs(q) < .03).all(1)
            if not m.any(): continue
            u, v, w = q[m].T; t = np.clip((v + .0125) / .025, 0, 1); hw = .0082 * np.sin(np.pi * t ** .8) ** .8 + .0002; g = np.maximum(np.maximum(np.abs(u) - hw, np.abs(v) - .0125), np.abs(w + 14 * u * u - 8 * v * v) - .0019); d[m] = np.minimum(d[m], g)
        return d
    def vong_c(P, n):
        c = mix(mix('#7cc66a', '#4d9c58', ss(-n[:, 1], -.1, 1) * .5), '#c9ee9c', ss(n[:, 1], .3, 1) * .4); D = np.stack([np.linalg.norm(P - p, axis=1) for p, _ in LF], 1); i = D.argmin(1); u = np.array([(P[k] - LF[j][0]) @ LF[j][1][:, 0] for k, j in enumerate(i)]); return over(c, '#d8f5ac', soft(np.abs(u) - .0006, .0005) * .8)
    Fig.part(F, 'vong', vong_f, vong_c, 'head', tris=840, density=1.1, voxel=.0010, cull=False, tint=(.55, .72, .58), box=((-.12, Yy(.55), -.12), (.12, Yy(1.05), .12)))
    # ── dress: a soft bodice and two rows of petals, sky blue to white, lifted by the wind
    S0, S1, S2, WH = '#79c2f0', '#4a9bd8', '#c2e8fb', '#ffffff'
    body = field([ell((0, .2380, 0), .0355, .0270, .0285), ell((0, .2060, 0), .0290, .0300, .0245), ell((0, .1700, 0), .0360, .0280, .0320), ell((0, .2560, -.001), .0300, .0110, .0230)], k=.016)
    Fig.part(F, 'co', field([cap((0, .245, -.002), (0, .300, -.006), .0168, .0160), ell((0, .2590, -.001), .0325, .0115, .0205)], k=.012), F.skinf, 'spine', tris=300, voxel=.0017, cull=True, ao=.6, tint=(.92, .76, .74))
    cut = lambda P: P[:, 1] - (.2560 - .0075 * np.exp(-(P[:, 0] / .0100) ** 2) * (P[:, 2] > 0) + .10 * np.abs(P[:, 0]) * 0)
    Fig.part(F, 'ao', lambda P: smax(body(P) - .0014, np.maximum(cut(P), .1620 - P[:, 1]), .002), lambda P, n: over(mix(mix(S0, S1, ss(-n[:, 1], -.2, 1) * .30), S2, ss(P[:, 1], .215, .256) * .8), WH, soft(np.abs(cut(P) + .0016) - .0013, .0005)), 'spine', tris=700, voxel=.0017, cull=False, tint=(.60, .68, .84))
    def canhhoa(P, m, off, r0, y1, r1, wave):
        """one row of petals as a thin curved sheet; returns distance, petal coordinate, height along the petal"""
        x, y, z = P.T; a = np.arctan2(x, z); q = a * m / (2 * math.pi) + off; u = (q % 1 - .5) * 2; id_ = np.floor(q); y0 = .2020; lift = .010 * np.sin(a * 1 + 2.2) + .006 * np.sin(id_ * 2.3); ytip = y1 + lift; t = np.clip((y0 - y) / (y0 - ytip), 0, 1.15); rho = np.hypot(x, z / .94)
        R = r0 + (r1 - r0) * t ** 1.25 + .0060 * np.sin(np.clip(t, 0, 1) * np.pi) * 1. + (.0075 * (1 - u * u) - .0030) * ss(t, .12, .75) + .010 * ss(t, .78, 1.1) + wave * np.sin(a * 2 + t * 3) * t; hem = 1 - .36 * np.abs(u) ** 2.6 - .05 * np.exp(-(u / .10) ** 2) * -1; return np.maximum(np.maximum(np.abs(rho - R) * .72 - .0019, (t - hem) * (y0 - ytip) * .8), y - y0), u, t
    def vay(m, off, r0, y1, r1, wave, nm, c0, tr__):
        f = lambda P: canhhoa(P, m, off, r0, y1, r1, wave)[0]
        def c(P, n): _, u, t = canhhoa(P, m, off, r0, y1, r1, wave); c = mix(c0, S2, ss(t, .25, .62)); c = mix(c, WH, ss(t, .52, .92)); c = over(c, S1, ss(np.abs(u), .80, 1.) * (1 - ss(t, .55, 1.)) * .42); return over(c, S0, soft(np.abs(np.abs(u) - .34 * (1 - t * .4)) * .02 - .0003, .0004) * ss(t, .1, .4) * (1 - ss(t, .70, .95)) * .35)
        Fig.part(F, nm, f, c, 'spine', tris=tr__, voxel=.0018, cull=False, density=1.0, tint=(.62, .70, .86), weights=lambda P: (lambda t, r: {'spine': 1 - t, 'legA': t * r, 'legB': t * (1 - r)})(ss(-P[:, 1], -.170, -.105) * .42, ss(P[:, 0], -.03, .03)), box=((-.13, .06, -.13), (.13, .215, .13)))
    vay(6, .0, .0275, .0960, .0830, .0030, 'vayduoi', '#62b2ea', 1200); vay(6, .5, .0300, .1290, .0700, .0025, 'vaytren', S0, 980)
    F.add('spine', [sdf(lambda P: np.maximum(np.abs(np.hypot(P[:, 0], P[:, 2] / .90) - .0302) - .0028, np.abs(P[:, 1] - .2030) - .0046))], lambda P, n: mix('#9fdcae', '#e2f8cf', ss(n[:, 1], -.2, 1) * .7), tris=240, voxel=.0015, cull=False)
    F.add('spine', [[ell((.0045 * math.cos(q), .2035 + .0045 * math.sin(q), .0325), .0034, .0034, .0022) for q in np.linspace(0, 2 * math.pi, 6)[:-1]], ell((0, .2035, .0345), .0027, .0027, .0020)], lambda P, n: over(flat_(P, '#ffffff'), '#ffd35c', soft(np.hypot(P[:, 0], P[:, 1] - .2035) - .0026, .0004)), k=.001, tris=170, voxel=.0009, cull=False)
    # ── arms with elbows, petal sleeves
    TK = xuong(F, (sx * .92, sy - .0060, 0), .0430, .0410, ab=36, k=.80, bu=1.08, ngan=.95); canhtay(F, TK, F.skinf, r=(.0098, .0092, .0070), dau=.10, tay_ao=(.0120, S2), tris=1080, voxel=.0012, bend=.010)
    for s, b in ((1, 'armA'), (-1, 'armB')):
        S_, u, _, _ = TK.ben(s); c = S_ + u * .0040
        def tay_f(P, S_=S_, u=u, s=s):
            v = P - S_; h = v @ u; w = v - h[:, None] * u; a = np.arctan2(w[:, 2], w @ np.array([s * u[1] * -1 * s, 0, 0]) + 1e-9); r = np.linalg.norm(w, axis=1); R = .0125 + .0048 * ss(h, -.004, .020) + .0014 * np.cos(a * 5); return np.maximum(np.maximum(np.abs(r - R) * .85 - .0016, h - .0190 - .0035 * np.cos(a * 5)), -.002 - h)
        F.add(b, [ell(tuple(c), .0142, .0138, .0140), sdf(tay_f)], lambda P, n, S_=S_, u=u: mix(S0, WH, ss((P - S_) @ u, .002, .019)), k=.004, tris=280, voxel=.0014, cull=False, ao=.5)
    # ── legs, a little bent, in petal slippers
    for s, b, bk in ((1, 'legA', 0.), (-1, 'legB', 1.)):
        x = s * lx; kn = (x, .1080 + bk * .004, .0060 + bk * .004); an = (x * .92, .0560 + bk * .010, -.0040 - bk * .020); to = (x * .92, .0330 + bk * .008, .0080 - bk * .018)
        F.add(b, [cap((x, hp, 0), kn, .0165, .0112), cap(kn, an, .0112, .0078), cap(an, to, .0076, .0066)], F.skinf, k=.006, tris=240, voxel=.0016, cull=True, ao=.5)
        F.add(b, [cap(tuple(np.array(an) + (0, -.004, 0)), to, .0104, .0088), (cap(to, tuple(np.array(to) + (0, -.0050, .0100)), .0084, .0034), .004)], lambda P, n: mix(mix('#8fd0f4', S1, ss(-n[:, 1], 0, 1) * .4), WH, ss(n[:, 1], .1, 1) * .5), k=.004, tris=230, voxel=.0014, cull=False, ao=.4)
    F.add('spine', [ell((0, .1600, 0), .0370, .0230, .0320)], '#f4fbff', tris=90, cull=True)
    # ── four dragonfly wings, very pale, on joints of their own
    for s, b in ((1, 'A'), (-1, 'B')): F.J['canh' + b] = ('spine', (s * .010, .2300, -.0300))
    F.bones = F.bones + ['canhA', 'canhB']
    for s, b in ((1, 'canhA'), (-1, 'canhB')):
        WG = []
        for ang, Ln, wd, yaw in ((37, .1850, .0275, 20), (-7, .1400, .0235, 26)): d = np.array([math.cos(math.radians(ang)) * math.cos(math.radians(yaw)) * s, math.sin(math.radians(ang)), -math.cos(math.radians(ang)) * math.sin(math.radians(yaw))]); up = np.array([-math.sin(math.radians(ang)) * s, math.cos(math.radians(ang)), 0]); nn = np.cross(d, up); nn /= np.linalg.norm(nn); up = np.cross(nn, d); WG.append((np.array([s * .010, .2300 + (.008 if ang > 0 else -.008), -.0300]), d, up, nn, Ln, wd))
        def wq(P, WG=WG):
            out = []
            for o, d, up, nn, Ln, wd in WG:
                v = P - o; t = v @ d / Ln; w = v @ up; h = v @ nn; tt = np.clip(t, 0, 1); hw = wd * (.12 * (1 - tt) ** 2 + np.sin(np.pi * tt ** 1.30) ** .62); mid = -.004 * tt; out.append((t, w - mid, h - .012 * tt * tt, hw, Ln))
            return out
        def wf(P, wq=wq): return np.min(np.stack([np.maximum(np.maximum(np.abs(w) - hw, np.maximum(-t, t - 1.) * Ln), np.abs(h) - .0017) for t, w, h, hw, Ln in wq(P)], 1), 1)
        def wc(P, n, wq=wq):
            Q = wq(P); D = np.stack([np.maximum(np.abs(w) - hw, np.maximum(-t, t - 1.) * Ln) for t, w, h, hw, Ln in Q], 1); i = D.argmin(1); r = np.arange(len(P)); t, w, hw = (np.stack([q[k] for q in Q], 1)[r, i] for k in (0, 1, 3)); v = w / np.maximum(hw, 1e-6); c = mix('#e3f7ff', '#ffffff', ss(t, .25, .9) * .7); c = mix(c, '#d9f5e8', ss(-v, .1, .9) * .55); c = mix(c, '#f6e6fb', ss(v, .2, 1) * .45)
            k = np.minimum(np.abs(v - .10) - .035, np.abs(v - .55 * t ** .4) - .022); ch = np.abs(((t * 11 + v * 1.6) % 1) - .5) / 11 * .15; c = over(c, '#8fcbe6', soft(k * .02, .0006) * .75); c = over(c, '#a5d6ea', soft(ch - .0004, .0005) * .50); c = over(c, '#8fcbe6', soft(hw - np.abs(w) - .0014, .0006) * .75); return over(c, '#7db9dd', soft(np.hypot((t - .90) * .16, (v - .35) * .02) - .0040, .0008) * .7)
        Fig.part(F, 'canh', wf, wc, b, tris=400, voxel=.0013, cull=False, occl=False, ao=0, density=.95, box=((min(0, s * .20), .16, -.12), (max(0, s * .20), .38, .01)))
    # ── the puff of breeze she glides on: a tiny cloud with two curls
    may_ = [ell((0, .0150, 0), .0420, .0140, .0340), ball((-.0300, .0170, .0060), .0165), ball((.0290, .0200, -.0020), .0195), ball((.0060, .0170, .0230), .0170), ball((-.0170, .0190, .0190), .0140), ball((-.0060, .0230, -.0190), .0200), ball((.0190, .0160, -.0200), .0150), ball((.0450, .0130, .0060), .0125)]
    cu = [lock([(-.0360, .0110, .008), (-.0580, .0095, .010), (-.0760, .0150, .011), (-.0800, .0280, .011), (-.0680, .0340, .011), (-.0610, .0260, .011), (-.0670, .0215, .011)], .0090, .0016, 5)]
    F.add('root', may_ + [(q, .006) for q in cu], lambda P, n: mix(mix('#e9f8ff', '#a9d9f0', ss(-n[:, 1], -.35, .9) * .75), '#ffffff', ss(n[:, 1], .1, .9) * .85), k=.011, clip=lambda P: -P[:, 1], tris=600, voxel=.0017, cull=False, ao=.35, tint=(.74, .86, .94))
    F.head_ = head; F.Wm = (Yy(.0), Yy(.12)); return F, 1.0
def flat_(P, c): return np.tile(hexrgb(c), (len(P), 1))
def mem(path, head, y0, y1, k=.38):
    """light the face evenly (as in ba_me3): its normals lean to the front"""
    d = bytearray(open(path, 'rb').read()); jl = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + jl]); o = 28 + jl; A = j['meshes'][0]['primitives'][0]['attributes']; g = lambda i: (j['accessors'][i], j['bufferViews'][j['accessors'][i]['bufferView']])
    a, v = g(A['POSITION']); P = np.frombuffer(d, '<f4', a['count'] * 3, o + v['byteOffset']).reshape(-1, 3).astype(float); a, v = g(A['NORMAL']); q = o + v['byteOffset']; N_ = np.frombuffer(d, 'i1', a['count'] * 4, q).reshape(-1, 4).copy(); n = N_[:, :3] / 127.
    w = (np.abs(head(P)) < .0028) * ss(P[:, 1], y0, y1) * ss(n[:, 2], -.35, .35) * k; n = n * (1 - w)[:, None] + np.array([0, .18, .98]) * w[:, None]; n /= np.linalg.norm(n, axis=1, keepdims=True); N_[:, :3] = np.round(n * 127); d[q:q + N_.nbytes] = N_.tobytes(); open(path, 'wb').write(d)

# ═════════ the walking stick (a prop with its foot on the ground, 0.46 m)
def gay():
    F = Fig('gay_', {}, tex=256); F.obj('gay'); F.reach, F.tall = .12, .50; q = [tuple(p) for p in curve([(0, .006, 0), (.004, .10, .002), (-.003, .22, 0), (.003, .33, -.002), (.000, .395, 0), (.010, .436, 0), (.036, .452, 0), (.058, .436, 0), (.056, .410, 0), (.040, .402, 0)], 6)]; r = np.interp(np.linspace(0, 1, len(q)), [0, .55, .8, 1], [.0085, .0105, .0125, .0095])
    wd = lambda P, n: mix(mix('#b98050', '#865432', ss(np.sin(P[:, 1] * 120 + nz3(P * np.array([1, .3, 1]), 60, 3, 2) * 5), .1, 1) * .45), '#ecc48c', ss(n[:, 1] * .5 + n[:, 0] * .4 + n[:, 2] * .4, .3, 1) * .5)
    F.part('gay', field([cap(q[i], q[i + 1], r[i], r[i + 1]) for i in range(len(q) - 1)] + [(ball((.012, .225, .004), .0075), .006), (ball((-.010, .125, .002), .0065), .006)], k=.003), wd, 'root', tris=900, voxel=.0020, cull=False)
    F.part('khau', field([cyl((0, 0, 0), (0, .020, 0), .0115, .0110, n=20)]), lambda P, n: mix('#6b5a50', '#a8948a', ss(n[:, 1], 0, 1)), 'root', tris=120, voxel=.0020, cull=False)
    F.part('day', field([ring((0, .372, 0), .0125, .0032, n=16), ring((0, .379, 0), .0125, .0032, n=16)], k=.001), lambda P, n: mix('#6f9fc0', '#a9cfe2', ss(n[:, 1], 0, 1)), 'root', tris=200, voxel=.0016, cull=False)
    F.part('la', field([ell((.026, .362, .008), .0150, .0060, .0022, (10, 0, -28)), ell((.018, .384, .012), .0110, .0050, .0020, (10, 0, 30)), cap((.010, .370, .004), (.018, .368, .007), .0018)], k=.002), lambda P, n: mix('#8ccb66', '#4f9a50', ss(-n[:, 1], -.3, 1) * .5), 'root', tris=180, voxel=.0012, cull=False)
    return F, 1.0
if __name__ == '__main__':
    for nme in ONLY:
        reset(); f, s = globals()[nme](); f = f if s == 1 else scaled(f, s); arm = f.build(f'{OUT}/{nme}.glb', 62 if nme == 'tien' else 74)
        if nme == 'tien': mem(f'{OUT}/tien.glb', f.head_, *f.Wm)
        if NHO and nme != 'gay':
            for k, az in enumerate((0, -45)): snapshot(f'{OUT}/{nme}_{k}.png', [arm], size=int(NHO), elev=5, azim=az, spp=8)
        os.path.exists(f'{OUT}/{nme}.png') and os.remove(f'{OUT}/{nme}.png')
