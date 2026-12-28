"""The friends of the word-treasure book:  bpy311 cast_cn.py -- OUTDIR baccu,butlong,mot[,ech]   (original designs of Cốm's world)"""
from figlib import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = args[0] if args else '/tmp/look'; ONLY = args[1].split(',') if len(args) > 1 else ['baccu', 'butlong', 'mot', 'ech']; os.makedirs(OUT, exist_ok=True)
M = lambda s, p: (p[0] * s, p[1], p[2])
def feather(a, b, sx=.021, sy=.017, seed=2, amt=.55):
    """rows of soft rounded feathers"""
    def f(P, n):
        u, v = np.arctan2(P[:, 0], P[:, 2]) * .11 / sx, P[:, 1] / sy; row = np.floor(v); du = (u + .5 * (row % 2)) % 1 - .5; dv = v % 1
        r = np.hypot(du * 1.25, dv - .95); c = mix(a, b, ss(nz3(P, 120, seed, 2), .1, 1.) * .22); return mix(c, b, (soft(np.abs(r - .80) - .07, .05) + ss(r, .55, .80) * .35) * amt)
    return f

# ═════════ Bác Cú: an old owl teacher in a teal áo dài and a dark blue khăn đóng, a pencil tucked in the turban
def baccu():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .075, 0)), 'head': ('spine', (0, .185, 0)), 'armA': ('spine', (.072, .172, 0)), 'armB': ('spine', (-.072, .172, 0)),
         'legA': ('root', (.034, .05, 0)), 'legB': ('root', (-.034, .05, 0)), 'mouth': ('head', (0, .243, .118)), 'eyes': ('head', (0, .290, .108))}
    F = Fig('baccu', J); F.reach = .26; F.tall = .50; A, A1, CR, CR1 = '#b67c50', '#8a5638', '#fff1d8', '#f0d2a8'; TEAL, TEAL1, GOLD, NAVY, NAVY1 = '#3f97a4', '#2b7486', '#ffd36a', '#3d568f', '#2b3c6c'
    plume = feather(A, A1)
    def fuzz(P): return .0009 * nz3(P * np.array([1, .6, 1]), 130, 6, 2)
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .02; c = plume(P, n)
        d = np.minimum(np.minimum(e2(x, y, .0460, .2860, .0480, .0500), e2(x, y, -.0460, .2860, .0480, .0500)), e2(x, y, 0, .2440, .0420, .0300)) + .0009 * nz3(P, 170, 3, 1)      # heart-shaped pale face
        c = over(c, '#8f5a3c', soft(np.abs(d) - .0026, .0012) * fr * .9); a = (soft(d, .0012) * fr)[:, None]; f = mix(CR, CR1, np.clip(.5 + .5 * np.sin(np.arctan2(y - .286, np.abs(x) - .046) * 22), 0, 1) * ss(d, -.026, -.004) * .55); c = c * (1 - a) + f * a
        for s in (-1, 1):
            c = over(c, '#ff9d92', np.exp(-(((x - s * .0800) / .0125) ** 2 + ((y - .2460) / .0085) ** 2)) * .75 * fr)
            c = over(c, '#7c4a34', soft(seg2(x, y, [(s * .022, .3420), (s * .046, .3440), (s * .070, .3330)], .0030, .0012), .0005) * fr)
        return c
    F.part('head', field([ell((0, .288, 0), .118, .098, .104), ell((0, .246, .040), .086, .046, .068)], k=.03, disp=fuzz), head_c, tris=1900, density=1.3, tint=(.70, .56, .60), voxel=.0023)
    eye_parts(F, .0450, .2870, .0215, .0240, '#3a2418', '#8a5426', '#ffc257', ink='#3a2a26', lash=False, rim='#fffaf0', lift=.0016, bulge=.0022)
    F.part('beak', field([ell((0, .2590, .1190), .0118, .0125, .0125, (18, 0, 0)), cap((0, .2560, .1240), (0, .2440, .1255), .0075, .0022)], k=.008), lambda P, n: over(mix('#f29a38', '#ffc96c', ss(n[:, 1] + n[:, 2] * .3, -.1, 1)), '#ffffff', soft(e2(P[:, 0], P[:, 1], -.0035, .2640, .0035, .0022), .0006) * .8), tris=260, voxel=.0012, density=1.5)
    mouth_part(F, .2305, .0090, .0052, inside='#a04a3c', tongue='#f59a86', ink='#6a4034')
    for s in (-1, 1):       # ear tufts beside the turban, brow feathers
        F.part('tuft', field([lock([M(s, (.070, .345, .012)), M(s, (.094, .388, .006)), M(s, (.120, .418, -.006))], .0230, .0040), lock([M(s, (.082, .335, .010)), M(s, (.110, .366, .004)), M(s, (.134, .378, -.004))], .0190, .0035)], k=.010, disp=fuzz), lambda P, n: mix(A, A1, ss(P[:, 1], .372, .415)), tris=420, tint=(.70, .56, .60))
        F.part('beard', field([lock([M(s, (.020, .226, .098)), M(s, (.030, .206, .104)), M(s, (.026, .188, .098))], .0140, .0026)], k=.006), lambda P, n: mix('#fffaf0', '#e6d6c4', ss(-P[:, 1], -.205, -.188)), tris=220)
    F.part('beard', field([lock([(0, .224, .104), (0, .200, .112), (.004, .176, .104)], .0160, .0026)], k=.006), lambda P, n: mix('#fffaf0', '#e6d6c4', ss(-P[:, 1], -.200, -.176)), tris=220)
    # khăn đóng: a wound ring
    def tq(P): q = P - np.array([0, .3560, -.006]); return q @ rotm((-9, 0, 0))
    def turban(P): q = tq(P); r = np.hypot(q[:, 0], q[:, 2] / .92); a = np.arctan2(q[:, 0], q[:, 2]); return np.hypot((r - .0740) * 1.05, q[:, 1] * .92) - .0245 - .0016 * np.sin(q[:, 1] * 260 + np.sin(a) * 1.6)
    F.part('khan', field([sdf(turban), (sdf(lambda P: (lambda q: e2(np.hypot(q[:, 0], q[:, 2] / .92), q[:, 1], 0, .002, .066, .017))(tq(P))), .006)]), lambda P, n: (lambda q: over(mix(NAVY, NAVY1, ss(np.sin(q[:, 1] * 260 + np.sin(np.arctan2(q[:, 0], q[:, 2])) * 1.6), -.2, -1.) * .8), '#7f9bdc', ss(n[:, 1] + .3 * n[:, 2], .55, 1.1) * .5))(tq(P)), tris=1000, voxel=.0020)
    # pencil behind the turban
    p0, p1 = np.array([.058, .352, .070]), np.array([.128, .404, -.034]); ax = (p1 - p0) / np.linalg.norm(p1 - p0); pc_ = lambda P: (P - p0) @ ax
    F.part('butchi', field([cap(tuple(p0), tuple(p1), .0078), cap(tuple(p0), tuple(p0 - ax * .020), .0074, .0012)]), lambda P, n: (lambda t: over(over(over(np.tile(hexrgb('#ff8a4c'), (len(P), 1)), '#ffdfb0', soft(t - .001, .0006)), '#4a4058', soft(t + .013, .0006)), '#ff9fb4', soft(-(t - .118), .0006)))(pc_(P)), tris=240, voxel=.0014, cull=False, occl=False)
    # áo dài: long robe, stand-up collar, round gold patterns, side buttons
    Rr = lambda y: np.interp(y, [.030, .060, .100, .140, .175, .195], [.0920, .0900, .0860, .0800, .0690, .0520])
    def robe(P): y = P[:, 1]; ph = np.arctan2(P[:, 0], P[:, 2]); rho = np.hypot(P[:, 0], P[:, 2] / .92); r = Rr(y) + np.clip((.10 - y) / .07, 0, 1) * .0022 * np.sin(ph * 9); return np.maximum(np.maximum((rho - r) * .9, y - .200), .030 - y - np.clip(.070 - rho, 0, .02) * .8)
    def robe_c(P, n):
        x, y = P[:, 0], P[:, 1]; ph = np.arctan2(x, P[:, 2]); c = mix(TEAL, TEAL1, ss(nz3(P, 30, 5, 2), .0, 1.) * .4); u, v = ph / (2 * math.pi) * 11, (y - .022) / .042; row = np.floor(v); du = ((u + .5 * (row % 2)) % 1 - .5) * .050; dv = (v % 1 - .5) * .042; r = np.hypot(du, dv)
        c = over(c, '#8fd3d2', (soft(np.abs(r - .0098) - .0010, .0005) + soft(np.maximum(np.abs(du) - .0044, np.abs(dv) - .0010), .0005) + soft(np.maximum(np.abs(dv) - .0044, np.abs(du) - .0010), .0005)) * .75)
        c = over(c, GOLD, soft(np.abs(y - .0380) - .0030, .0005)); L = [(0, .200), (.016, .182), (.046, .170), (.066, .150)]; c = over(c, TEAL1, soft(seg2(x, y, L, .0018), .0004) * (P[:, 2] > 0) * .9)
        for bx, by in ((.002, .1955), (.030, .1765), (.056, .1630)): c = over(c, GOLD, soft(np.hypot(x - bx, y - by) - .0046, .0005) * (P[:, 2] > 0))
        return c
    F.part('ao', field([sdf(robe)]), robe_c, 'spine', tris=1500, density=1.1, weights=lambda P: (lambda t, r: {'spine': 1 - t, 'legA': t * r, 'legB': t * (1 - r)})(ss(-P[:, 1], -.085, -.035) * .35, ss(P[:, 0], -.03, .03)))
    F.part('co', field([sdf(lambda P: np.maximum(np.abs(np.hypot(P[:, 0], P[:, 2] / .95) - .0560) - .0050, np.abs(P[:, 1] - .1990) - .0100))]), lambda P, n: over(np.tile(hexrgb(TEAL), (len(P), 1)), GOLD, soft(np.abs(P[:, 1] - .2070) - .0014, .0004)), 'spine', tris=320)
    # wings = sleeves of the robe with feather fingers
    for s, b in ((1, 'armA'), (-1, 'armB')):
        F.part('tay', field([cap(M(s, (.066, .174, 0)), M(s, (.098, .134, .014)), .0270, .0260), ell(M(s, (.103, .124, .018)), .0265, .0230, .0255)], k=.012), lambda P, n, s=s: over(robe_c(P * np.array([0, 0, 0]) + np.array([.3, .11, -.02]), n), GOLD, soft(np.abs((P[:, 0] * s - .066) * .62 - (P[:, 1] - .174) * .78 - .062) - .0024, .0005)), b, tris=520, occl=False)
        F.part('canh', field([ell(M(s, (.108, .106, .024)), .0170, .0230, .0165), lock([M(s, (.102, .104, .034)), M(s, (.100, .086, .042)), M(s, (.096, .074, .046))], .0105, .0040), lock([M(s, (.112, .102, .026)), M(s, (.114, .082, .032)), M(s, (.110, .068, .036))], .0110, .0040), lock([M(s, (.116, .104, .014)), M(s, (.122, .086, .016)), M(s, (.120, .074, .018))], .0100, .0036)], k=.006), lambda P, n: mix(A, A1, ss(-P[:, 1], -.10, -.07) * .8), b, tris=520, occl=False)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x = s * .038; L = [cap((x, .040, .004), (x, .014, .010), .0125, .0120)] + [cap((x, .0125, .014), (x + q * .0190, .0095, .050 - abs(q) * .006), .0105, .0080) for q in (-1, 0, 1)] + [cap((x, .012, .006), (x, .009, -.020), .0095, .0070)]
        F.part('chan', field(L, k=.006, clip=lambda P: -P[:, 1]), lambda P, n: mix('#f6a944', '#e07f2e', ss(-n[:, 1], -.2, .8)), b, tris=560, voxel=.0018, occl=False)
    F.part('duoi', field([lock([(0, .085, -.074), (0, .050, -.112), (0, .024, -.128)], .0280, .0100)], k=.01), plume, 'spine', tris=260)
    return F

# ═════════ Bút Lông Thần: a chubby magic writing brush that floats; bamboo-gold handle, red cord, ink-blue tip
def butlong():
    J = {b: (None if b == 'root' else 'root', (0, 0, 0)) for b in BONES}; J['armA'] = ('root', (.047, -.006, 0)); J['armB'] = ('root', (-.047, -.006, 0)); J['mouth'] = ('root', (0, -.0090, .05)); J['eyes'] = ('root', (0, .016, .05))
    F = Fig('butlong', J, tex=1024); F.reach = .12; F.tall = .20; RED, RED1 = '#ef5b4c', '#c43a3c'; LO = -.160
    box_ = ((-.11, -.175, -.10), (.11, .175, .10))
    prof = curve([(0, .1130, 0), (.0300, .1110, 0), (.0370, .1000, 0), (.0385, .0720, 0), (.0430, .0350, 0), (.0500, .0050, 0), (.0490, -.0250, 0), (.0400, -.0450, 0), (.0330, -.0500, 0)], 6)
    ys, rs = np.array([p[1] for p in prof])[::-1], np.array([p[0] for p in prof])[::-1]
    def than(P): y = P[:, 1]; r = np.hypot(P[:, 0], P[:, 2]); return np.maximum(np.maximum((r - np.interp(y, ys, rs)) * .85, y - .113), -.050 - y)
    def than_c(P, n):
        x, y = P[:, 0], P[:, 1]; c = mix('#ffd98a', '#f3b45c', ss(nz3(P * np.array([1, .18, 1]), 90, 3, 2), -.2, .9) * .55); c = over(c, '#fff3c8', ss(n[:, 0] * -.6 + n[:, 1] * .3 + n[:, 2] * .3, .55, .95) * .5)
        for yy in (.0640, .0935): c = over(c, '#d98c3c', soft(np.abs(y - yy) - .0016, .0006)); c = over(c, '#fff0c0', soft(np.abs(y - yy - .0032) - .0010, .0006) * .8)
        for s in (-1, 1): c = over(c, '#ff8f7c', np.exp(-(((x - s * .0335) / .0085) ** 2 + ((y + .0040) / .0055) ** 2)) * .85 * (P[:, 2] > .01))
        for s in (-1, 1): c = over(c, '#8a5a3a', soft(seg2(x, y, [(s * .0125, .0410), (s * .0205, .0440), (s * .0285, .0410)], .0017, .0008), .0004) * (P[:, 2] > .01))
        for k in range(5): a = k * 1.2566 + .3; c = over(c, '#4aa7b8', soft(np.hypot(np.arctan2(x, P[:, 2]) * .04 - (k - 2) * .045, y - .0785) - .0050, .0006) * .9)
        return c
    F.part('head', field([sdf(than)]), than_c, 'root', tris=1500, voxel=.0018, tint=(.90, .66, .46), density=1.3, box=box_)
    eye_parts(F, .0190, .0160, .0112, .0150, '#2f2744', '#4c5fa8', '#9fd4ff', ink='#33284a', lash=False, lift=.0010, bulge=.0014)
    mouth_part(F, -.0085, .0090, .0062, inside='#a03c44', tongue='#ff9a94', ink='#7a3040')
    F.part('vong', field([ring((0, -.0500, 0), .0345, .0080, n=28)], disp=lambda P: .0010 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 16)), metal_c('#e9a63a', '#fff0b0'), 'root', tris=420, voxel=.0015, box=box_)
    hp = [(.0330, -.0520), (.0400, -.0700), (.0400, -.0900), (.0300, -.1180), (.0140, -.1430), (.0020, LO)]
    hy, hr = np.array([p[1] for p in curve([(a, b, 0) for a, b in hp], 6)])[::-1], np.array([p[0] for p in curve([(a, b, 0) for a, b in hp], 6)])[::-1]
    def long_(P): y = P[:, 1]; sw = np.clip((-.09 - y) / .07, 0, 1) ** 1.6 * .012; x = P[:, 0] - sw; r = np.hypot(x, P[:, 2]); a = np.arctan2(x, P[:, 2]); return np.maximum(np.maximum((r - np.interp(y, hy, hr) - .0012 * np.sin(a * 17) * (y < -.056)) * .8, y + .0490), LO - y)
    F.part('long', field([sdf(long_)]), lambda P, n: (lambda t: over(over(mix('#fffaf0', '#e9d8cc', ss(np.sin(np.arctan2(P[:, 0], P[:, 2]) * 17), .1, -1.) * .6), '#7f9be6', ss(t, .030, .058)), '#2f3f96', ss(t, .052, .085)))(-P[:, 1] - .052 + .006 * nz3(P, 60, 4, 2)), 'root', tris=1000, voxel=.0017, density=1.1, box=box_, tint=(.72, .66, .80))
    # red cord with a coin and tassel on the head
    F.part('day', field([ring((0, .1130, 0), .0140, .0050), ball((0, .1200, 0), .0090)] + tube([(0, .122, 0), (.010, .142, .002), (.030, .148, .006), (.046, .134, .010)], .0040) + [ball((.0480, .1290, .0110), .0095)], k=.004), lambda P, n: mix(RED, '#ff8f7a', ss(n[:, 1], .1, 1) * .7), 'root', tris=640, voxel=.0014, box=box_)
    F.part('tua', field([cap((.0485, .1230, .0110), (.0520, .0830, .0140), .0070, .0125)], disp=lambda P: .0011 * np.sin(np.arctan2(P[:, 0] - .05, P[:, 2] - .0125) * 9), clip=lambda P: .0860 - P[:, 1]), lambda P, n: over(mix(RED1, RED, ss(n[:, 0] + n[:, 1], -.4, .8)), '#ffd86a', soft(np.abs(P[:, 1] - .1150) - .0026, .0006)), 'root', tris=360, voxel=.0014, box=box_)
    for s, b in ((1, 'armA'), (-1, 'armB')): F.part('tay', field([cap(M(s, (.0460, -.0060, .004)), M(s, (.0680, -.0200, .014)), .0068, .0062), ball(M(s, (.0725, -.0220, .0170)), .0098), ball(M(s, (.0690, -.0140, .0220)), .0048)], k=.005), lambda P, n: mix('#ffd38a', '#f6b660', ss(-n[:, 1], 0, 1)), b, tris=300, voxel=.0014, box=box_, occl=False)
    for p in F.parts:
        if p['bone'] == 'head': p['bone'] = 'root'
    return F
def metal_c(a, hi): return lambda P, n: mix(mix(a, '#b87426', ss(-n[:, 1], .1, 1) * .6), hi, ss(n[:, 1] * .7 + n[:, 2] * .4, .4, .95) * .85)

# ═════════ Bé Mọt Giấy: a plump little paper-worm in a folded paper hat, two milk teeth
def mot():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .06, 0)), 'head': ('spine', (0, .165, .01)), 'armA': ('spine', (.055, .135, .02)), 'armB': ('spine', (-.055, .135, .02)),
         'legA': ('root', (.03, .02, .03)), 'legB': ('root', (-.03, .02, .03)), 'mouth': ('head', (0, .208, .1)), 'eyes': ('head', (0, .250, .09))}
    F = Fig('mot', J); F.reach = .25; F.tall = .48; V, V1, B0 = '#b7a4ee', '#8d78cf', '#fff3e0'
    def skin(P, n): return mix(mix(V, V1, ss(nz3(P, 40, 3, 2), .1, 1.) * .4), '#ddd2ff', ss(n[:, 1], .35, 1) * .5)
    def belly(P, n, c): return over(c, B0, soft(e2(P[:, 0], P[:, 1], 0, .085, .040, .075), .006) * (n[:, 2] > .15))
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .02; c = skin(P, n); c = over(c, B0, soft(e2(x, y, 0, .2130, .0560, .0400), .010) * fr * .95)
        for s in (-1, 1): c = over(c, '#ff94a8', np.exp(-(((x - s * .0700) / .0150) ** 2 + ((y - .2170) / .0095) ** 2)) * .85 * fr); c = over(c, '#6f5bb0', soft(seg2(x, y, [(s * .024, .2950), (s * .040, .3010), (s * .056, .2950)], .0026, .0010), .0005) * fr)
        return over(c, '#8a6ac0', np.exp(-((x / .0060) ** 2 + ((y - .2290) / .0040) ** 2)) * .8 * fr)
    F.part('head', field([ell((0, .250, 0), .108, .094, .098), ell((0, .212, .040), .076, .044, .058)], k=.03), head_c, tris=1700, density=1.35, voxel=.0022, tint=(.66, .56, .80))
    eye_parts(F, .0420, .2560, .0210, .0270, '#2e2448', '#6a4a9c', '#ffb7dc', ink='#33284a', lash=False, rim='#fffdf8', lift=.0014, bulge=.0018)
    mouth_part(F, .2020, .0165, .0110, inside='#93384e', tongue='#ff94a4', ink='#5c3a74')
    F.part('rang', field([box((s * .0052, .2030, .0985), .0046, .0062, .0040, .0018) for s in (-1, 1)]), '#ffffff', 'head', tris=120, voxel=.0010, cull=False, occl=False)
    seg = [(0, .150, .000, .062), (0, .108, -.006, .072), (0, .062, -.010, .078)]
    F.part('than', field([ell((x, y, z), r, r * .56, r * .92) for x, y, z, r in seg], k=.010), lambda P, n: belly(P, n, over(skin(P, n), V1, soft(np.minimum(np.abs(P[:, 1] - .1300), np.abs(P[:, 1] - .0850)) - .0020, .0014) * .6)), 'spine', tris=1000, voxel=.0022, tint=(.66, .56, .80))
    F.part('duoi', field([ell((.010, .040, -.080), .062, .034, .046), ell((.044, .030, -.116), .046, .026, .034), ell((.082, .024, -.126), .030, .019, .024), cap((.100, .022, -.124), (.124, .034, -.116), .012, .004)], k=.008), skin, 'root', tris=620, voxel=.0022, tint=(.66, .56, .80))
    for s, b in ((1, 'armA'), (-1, 'armB')): F.part('tay', field([cap(M(s, (.054, .136, .020)), M(s, (.080, .112, .046)), .0160, .0135), ball(M(s, (.083, .108, .051)), .0165)], k=.008), skin, b, tris=320, occl=False)
    for s, b in ((1, 'legA'), (-1, 'legB')): F.part('chan', field([ell((s * .036, .020, .040), .0290, .0200, .0370)], clip=lambda P: -P[:, 1]), lambda P, n: mix(V1, '#c9b9f6', ss(n[:, 1], 0, 1)), b, tris=240, occl=False)
    for s in (-1, 1): F.part('rau', field(tube([M(s, (.050, .325, .010)), M(s, (.078, .372, .014)), M(s, (.108, .384, .018))], .0052) + [ball(M(s, (.114, .386, .019)), .0125)], k=.004), lambda P, n: mix('#8d78cf', '#ffc46a', soft(.104 - np.abs(P[:, 0]), .003)), 'head', tris=260, cull=False)
    # paper hat (a folded newsprint boat)
    R_ = rotm((0, 0, 9)); c0 = np.array([-.004, .333, -.006])
    def hat(P):
        q = (P - c0) @ R_; x, y, z = q[:, 0], q[:, 1], q[:, 2]; t = np.clip(y / .092, 0, 1); d1 = np.maximum(np.maximum(np.abs(x) * .80 + y * .60 - .0560, np.abs(z) - (.040 * (1 - t) + .004)), -y); d2 = np.maximum(np.maximum(np.abs(x) - .088 + (y + .004) * .5, np.abs(y - .010) - .016), np.abs(z) - (.050 * np.sqrt(np.clip(1 - (x / .100) ** 2, 0, 1)) + .004)); return np.minimum(d1, d2) * .75 - .002
    def hat_c(P, n):
        q = (P - c0) @ R_; x, y = q[:, 0], q[:, 1]; c = mix('#fffdf6', '#e8e0d4', ss(-n[:, 0] - n[:, 1] * .3, 0, 1) * .6); ln = soft(np.abs((y % .0105) - .005) - .0011, .0004) * (np.sin(np.floor(y / .0105) * 5 + np.floor(x * 60)) > -.6) * (y > .030); c = over(c, '#8f9ab8', ln * .75); c = over(c, '#ef6f5c', soft(np.abs(y - .010) - .0034, .0005) * (np.abs(n[:, 2]) > .3)); return c
    F.part('mu', field([sdf(hat)]), hat_c, 'head', tris=520, voxel=.0018, cull=False, density=1.1, ao=.6, box=((-.13, .30, -.09), (.13, .47, .09)))
    return F

# ═════════ Chú ếch in the well (a prop with its own joints: than ma mieng mat mi chanTL chanTR chanSL chanSR)
def ech():
    J = {'root': (None, (0, 0, 0)), 'than': ('root', (0, .02, 0)), 'dau': ('than', (0, .125, .01)), 'ma': ('dau', (0, .132, .045)), 'mieng': ('dau', (0, .1330, .125)), 'eyes': ('dau', (0, .205, .06)),
         'chanTL': ('than', (.055, .085, .055)), 'chanTR': ('than', (-.055, .085, .055)), 'chanSL': ('than', (.080, .045, -.02)), 'chanSR': ('than', (-.080, .045, -.02))}
    F = Fig('ech', J); F.bones = list(J); F.reach = .24; F.tall = .32; G, G1, G2, CR = '#82cf5a', '#4fa24a', '#c4ee84', '#fff6d0'
    def skin(P, n):
        c = mix(G, G1, ss(nz3(P, 22, 5, 2), .0, .9) * .45); c = over(c, G2, ss(n[:, 1], .55, 1.) * .35)
        for a, b, r in ((.032, -.052, .014), (-.040, -.040, .017), (.006, -.088, .012), (-.012, -.018, .009), (.062, -.012, .010), (-.070, -.004, .009)): c = over(c, G1, soft(np.hypot(P[:, 0] - a, P[:, 2] - b) - r, .0016) * (n[:, 1] > .1) * .8)
        return c
    def body_c(P, n): c = skin(P, n); return over(c, CR, soft(e2(P[:, 0], P[:, 1], 0, .062, .066, .066), .006) * (P[:, 2] > .012))
    F.part('than', field([ell((0, .080, -.010), .094, .076, .092, (-14, 0, 0)), ell((0, .060, .018), .078, .058, .066)], k=.03), body_c, 'than', tris=1200, voxel=.0022, tint=(.48, .66, .62))
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .0; c = skin(P, n); d = y - (.1370 + .010 * (x / .08) ** 2 * 1.6); c = over(c, CR, ss(-d, -.004, .003) * fr * (n[:, 2] > -.2)); c = over(c, '#3f7a42', soft(np.abs(d) - .0020, .0006) * (np.abs(x) < .085) * (P[:, 2] > .02))
        for s in (-1, 1): c = over(c, '#3f8a44', soft(np.hypot(x - s * .0090, y - .1640) - .0026, .0006) * (P[:, 2] > .06)); c = over(c, '#ff9c94', np.exp(-(((x - s * .0790) / .0120) ** 2 + ((y - .1500) / .0070) ** 2)) * .8 * fr)
        return c
    F.part('dau', field([ell((0, .146, .032), .100, .056, .086), (ell((.054, .196, .040), .0370, .0370, .0360), .020), (ell((-.054, .196, .040), .0370, .0370, .0360), .020)], k=.02), head_c, 'dau', tris=1700, voxel=.0021, density=1.3, tint=(.48, .66, .62))
    eye_parts_b(F, .0545, .2030, .0235, .0245)
    for s in (-1, 1): F.part('ma', field([ell(M(s, (.0600, .1230, .062)), .0340, .0230, .0320)]), lambda P, n: mix(CR, '#ffd9b4', ss(-n[:, 1], 0, 1) * .5), 'ma', tris=300, occl=False, cull=False)
    F.decal('mieng', 'dau', lambda x, y: np.maximum(e2(x, y, 0, .1320, .0290, .0215), y - .1385), lambda P, n: over(over(np.tile(hexrgb('#8e3a44'), (len(P), 1)), '#ff97a0', soft(e2(P[:, 0], P[:, 1], 0, .1130, .0190, .0130), .0006)), '#3f7a42', ss(np.maximum(e2(P[:, 0], P[:, 1], 0, .1320, .0290, .0215), P[:, 1] - .1385), -.0024, -.0008)), lift=.0016, bone='mieng', tris=220, box=((-.045, .100, .04), (.045, .150, .14)))
    for s, a, b in ((1, 'chanTL', 'chanSL'), (-1, 'chanTR', 'chanSR')):
        F.part('tt', field([cap(M(s, (.054, .088, .054)), M(s, (.082, .050, .074)), .0190, .0135), cap(M(s, (.082, .050, .074)), M(s, (.066, .014, .092)), .0135, .0105)] + [cap(M(s, (.066, .010, .094)), M(s, (.066 + q * .024, .008, .122 - abs(q) * .008)), .0085, .0095) for q in (-1, 0, 1)], k=.006, clip=lambda P: -P[:, 1]), skin, a, tris=560, voxel=.0019, occl=False)
        F.part('ts', field([ell(M(s, (.092, .052, -.022)), .0370, .0440, .0600, (0, s * 14, s * -10)), cap(M(s, (.108, .026, -.050)), M(s, (.118, .014, .030)), .0170, .0130)] + [cap(M(s, (.118, .011, .034)), M(s, (.118 + q * .026 + .010, .008, .070 - abs(q) * .008)), .0100, .0105) for q in (-1, 0, 1)], k=.012, clip=lambda P: -P[:, 1]), skin, b, tris=800, voxel=.0021, occl=False)
    return F
def eye_parts_b(F, cx, cy, rx, ry):
    eye_parts(F, cx, cy, rx, ry, '#2f2a30', '#7a5a24', '#ffd45c', ink='#2f3a30', lash=False, rim='#fffdf0', lift=.0014, bulge=.0026, base='dau')
if __name__ == '__main__':
    for nme in ONLY:
        reset(); f = globals()[nme](); arm = f.build(f'{OUT}/{nme}.glb')
        for k, az in enumerate((-22, 145)): snapshot(f'{OUT}/{nme}_{k}.jpg' if 0 else f'{OUT}/{nme}_{k}.png', [arm], size=460, elev=8, azim=az)
