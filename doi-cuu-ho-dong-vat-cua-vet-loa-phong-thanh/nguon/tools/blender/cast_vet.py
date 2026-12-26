"""The two new friends of this book:  bpy311 cast_vet.py -- OUTDIR vet,cunkl     (vet = Vẹt Loa Phóng Thanh, cunkl = Cún Kiểm Lâm)"""
from figlib import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = args[0] if args else '/tmp/look'; ONLY = args[1].split(',') if len(args) > 1 else ['vet', 'cunkl']; os.makedirs(OUT, exist_ok=True)
M = lambda s, p: (p[0] * s, p[1], p[2])
RED, RED1, YEL, YEL1, BLU, BLU1, GRN, CREAM = '#ee4a3e', '#b82a3a', '#ffd048', '#f0a030', '#2f8fd8', '#1f5fa8', '#3cae78', '#fff4e2'
def feathers(P, n, a, b, f=1.0, seed=2):     # rows of rounded feather tips, painted
    x, y, z = P[:, 0], P[:, 1], P[:, 2]; ph = np.arctan2(x, z) * 9 * f; v = -y * 62 * f; row = np.floor(v); du = (ph + .5 * (row % 2)) % 1 - .5; dv = v % 1
    e = dv - (1 - 3.2 * du * du) * .92; c = mix(a, b, ss(e, -.16, .10) * .26); return mix(c, '#ffffff', ss(-dv, -.42, -.02) * ss(-np.abs(du), -.30, -.05) * .13)
def text_sdf(word, cx, cy, h):               # crisp letters as coverage from a font mask
    from PIL import ImageDraw, ImageFont
    fnt = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'Baloo2-Bold.ttf'), 160); w = int(fnt.getlength(word)) + 20; im = Image.new('L', (w, 200), 0); ImageDraw.Draw(im).text((w / 2, 100), word, font=fnt, fill=255, anchor='mm'); im = im.crop(im.getbbox()); A = np.asarray(im, float) / 255; H, W_ = A.shape; k = h / H
    def f(x, y): i = np.round((cy + h / 2 - y) / k).astype(int); j = np.round((x - cx) / k + W_ / 2).astype(int); ok = (i >= 0) & (i < H) & (j >= 0) & (j < W_); return np.where(ok, A[np.clip(i, 0, H - 1), np.clip(j, 0, W_ - 1)], 0)
    return f
def vet():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .062, 0)), 'head': ('spine', (0, .188, .002)), 'armA': ('spine', (.074, .176, .0)), 'armB': ('spine', (-.074, .176, .0)),
         'legA': ('root', (.031, .062, .004)), 'legB': ('root', (-.031, .062, .004)), 'mouth': ('head', (0, .2300, .086)), 'eyes': ('head', (0, .284, .080))}
    F = Fig('vet', J); fz = lambda P: .0009 * nz3(P * np.array([1, .5, 1]), 150, 6, 2)
    # ── head: red, with a cream face patch round the eyes, fluffy cheeks
    def head_c(P, n):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; c = feathers(P, n, RED, RED1, 1.1); c = mix(c, '#ff8a5c', ss(n[:, 1], .3, 1) * .30); fr = z > .012
        for s in (-1, 1):
            d = np.minimum(e2(x, y, s * .0480, .2740, .0400, .0390, s * -12), e2(x, y, s * .0560, .2480, .0270, .0230)); a = (soft(d + .0010 * nz3(P, 170, 3), .0011) * fr)[:, None]; k = mix(CREAM, '#f3d9c2', ss(-n[:, 1], -.1, 1) * .7); c = c * (1 - a) + k * a
            for q in range(3): c = over(c, '#e2584a', soft(seg2(x, y, [(s * (.0330 + q * .0105), .2430 - q * .0010), (s * (.0420 + q * .0105), .2385 - q * .0005), (s * (.0500 + q * .0095), .2400)], .0011, .0007), .0004) * fr * .8)
            c = over(c, '#ff8d86', np.exp(-(((x - s * .0700) / .0140) ** 2 + ((y - .2500) / .0095) ** 2)) * .9 * fr); c = over(c, '#7d2430', soft(seg2(x, y, [(s * .0350, .3225), (s * .0470, .3275), (s * .0600, .3225)], .0024, .0010), .0005) * fr)
        return c
    F.part('head', field([ell((0, .2760, 0), .0980, .0920, .0880), ell((0, .2440, .012), .0920, .0560, .0760)], k=.03, disp=fz), head_c, 'head', tris=1900, density=1.4, tint=(.78, .46, .50), voxel=.0021)
    # ── beak: big hooked upper half on the head, small lower half on the mouth joint
    def beak_c(P, n): c = mix('#4c4658', '#8d86a0', ss(n[:, 1] + n[:, 2] * .25, -.1, 1.05)); c = over(c, '#e9dfe4', soft(e2(P[:, 0], P[:, 1], -.0060, .2660, .0055, .0095, 20), .0012) * (P[:, 2] > .08) * .85); return over(c, '#2e2838', soft(np.hypot(np.abs(P[:, 0]) - .0085, P[:, 1] - .2700) - .0019, .0004) * (P[:, 2] > .08))
    F.part('beak', field([ell((0, .2580, .0800), .0245, .0215, .0260), cap((0, .2580, .0960), (0, .2370, .1080), .0185, .0095), cap((0, .2370, .1080), (0, .2250, .1040), .0095, .0022)], k=.010), beak_c, 'head', tris=620, voxel=.0014, density=1.5, tint=(.55, .5, .66))
    F.part('tongue', field([ell((0, .2310, .0880), .0100, .0060, .0100)]), '#f0707c', 'mouth', tris=120, voxel=.0012, cull=False)
    F.part('jaw', field([ell((0, .2250, .0790), .0170, .0105, .0190)], k=.004), lambda P, n: mix('#3c3648', '#6f687f', ss(n[:, 1] + n[:, 2] * .3, -.2, 1)), 'mouth', tris=260, voxel=.0014, cull=False)
    eye_parts(F, .0440, .2860, .0172, .0212, '#2c1c22', '#7a4a20', '#ffc04a', ink='#2a1c24', lash=False, rim='#ffffff', lift=.0016, bulge=.0016)
    # ── a cheeky three-feather tuft behind the cap, a sky-blue cap with the word TIN
    for k, (x0, col, col1) in enumerate(((-.014, YEL, YEL1), (0, GRN, '#2a8058'), (.014, BLU, BLU1))):
        F.part('tuft', field([lock([(x0 * .6, .335, -.066), (x0 * 1.3, .372, -.092), (x0 * 2.1, .394 + .010 * (k == 1), -.112), (x0 * 2.8, .392 + .016 * (k == 1), -.134)], .0125, .0040)], k=.003), lambda P, n, a=col, b=col1: mix(a, b, ss(-n[:, 1], -.3, .8) * .7), 'head', tris=260, voxel=.0016, cull=False)
    Rc = rotm((-13, 0, 0)); cc = np.array([0, .3385, -.006]); q_ = lambda P: (P - cc) @ Rc
    TIN = text_sdf('TIN', 0, .3680, .0150)
    def cap_c(P, n):
        q = q_(P); a = np.arctan2(q[:, 0], q[:, 2]); c = mix('#3a94c8', '#7cc6ea', ss(n[:, 1], -.2, 1) * .7); c = over(c, '#1f6c9c', soft(np.abs((a / (2 * math.pi) * 6) % 1 - .5) - .012, .008) * (q[:, 1] > .008) * .55); c = over(c, '#fff4d8', soft(np.abs(q[:, 1] - .0050) - .0030, .0005))
        b = np.maximum(np.abs(P[:, 0]) - .0225, np.abs(P[:, 1] - .3680) - .0115); f = P[:, 2] > .03; c = over(c, '#fff8e6', soft(b, .0010) * f); c = over(c, '#e0523e', soft(np.abs(b) - .0009, .0004) * f); return over(c, '#d43c34', TIN(P[:, 0], P[:, 1]) * f * (b < 0))
    F.part('cap', field([sdf(lambda P: (lambda q: np.maximum(np.linalg.norm(q / np.array([.0905, .0560, .0830]), axis=1) - 1, 0) * .056 + np.minimum(np.linalg.norm(q / np.array([.0905, .0560, .0830]), axis=1) - 1, 0) * .056)(q_(P)))], clip=lambda P: -q_(P)[:, 1] - .002), cap_c, 'head', tris=1100, voxel=.0018, density=1.5, tint=(.60, .62, .80))
    F.part('visor', field([sdf(lambda P: (lambda q: np.maximum(np.maximum(e2(q[:, 0], q[:, 2], 0, .0740, .0660, .0620), .0600 - q[:, 2] - .55 * np.abs(q[:, 0])), np.abs(q[:, 1] - .0035 + .30 * np.maximum(q[:, 2] - .070, 0) + 2.0 * q[:, 0] ** 2) - .0046) * .8)(q_(P)))]), lambda P, n: over(mix('#e8573f', '#ff9a6c', ss(n[:, 1], -.1, 1) * .7), '#a8323a', ss(-n[:, 1], .2, .9) * .6), 'head', tris=420, voxel=.0017)
    F.part('capbutton', field([ell((0, .3945, -.017), .0085, .0060, .0085)]), YEL, 'head', tris=120, voxel=.0014, cull=False)
    # ── body: red breast that melts into a yellow then green tummy band, round
    def body_c(P, n):
        y = P[:, 1]; w = .0035 * nz3(P, 90, 4, 2); c = feathers(P, n, RED, RED1, 1.25); t = ss(.108 - y + w, -.004, .006)[:, None]; c = c * (1 - t) + feathers(P, n, YEL, YEL1, 1.25) * t; t = ss(.080 - y + w, -.004, .006)[:, None]; return c * (1 - t) + feathers(P, n, '#4cb888', '#2a8a64', 1.25) * t
    F.part('body', field([ell((0, .1180, .002), .0800, .0720, .0740), ell((0, .1700, -.002), .0720, .0480, .0640), ell((0, .2050, 0), .0720, .0300, .0620)], k=.028, disp=fz), body_c, 'spine', tris=1500, density=1.1, tint=(.78, .46, .50), voxel=.0021)
    # ── tail: five long feathers behind, touching the ground softly
    for k, (dx, col, col1, L) in enumerate(((-.030, BLU, BLU1, .8), (.030, BLU, BLU1, .8), (-.015, RED, RED1, .92), (.015, RED, RED1, .92), (0, YEL, YEL1, 1.0))):
        F.part('tail', field([ell((dx * 1.25, .0560 + .012 * (1 - L), -.1120 - .012 * L), .0150, .0105, .0600 * L, (-26, dx * -420, 0)), ell((dx * .7, .0880, -.0680), .0170, .0140, .0320, (-30, 0, 0))], k=.010), lambda P, n, a=col, b=col1, dx=dx: over(mix(a, b, ss(-n[:, 1], -.3, .7) * .6), b, soft(np.abs(P[:, 0] - dx * (.7 + (-P[:, 2] - .05) * 8)) - .0010, .0006) * .5), 'spine', tris=300, voxel=.0018, cull=False)
    # ── wings = arms: shoulder red, middle yellow, long blue finger feathers
    for s, b in ((1, 'armA'), (-1, 'armB')):
        sh, el_, ti = np.array(M(s, (.0760, .1760, 0))), np.array(M(s, (.1060, .1340, .002))), np.array(M(s, (.1200, .0830, .006)))
        prims = [ell(tuple(sh + np.array([s * .006, -.012, 0])), .0210, .0320, .0400, (0, 0, s * 30)), ell(tuple(el_), .0145, .0420, .0440, (0, 0, s * 18))] + [ell(tuple(ti + np.array([s * (.002 - .002 * abs(k)), .008 * abs(k - .5) - .004, .0175 * k])), .0080, .0380 - abs(k) * .003, .0112, (k * -13, 0, s * 12)) for k in (-2, -1, 0, 1, 2)]
        def wing(P, n, s=s, sh=sh, ti=ti):
            t = np.clip(((P - sh) @ (ti - sh)) / ((ti - sh) @ (ti - sh)), -.3, 1.5) + .025 * nz3(P, 110, 4); c = feathers(P, n, RED, RED1, 1.4); a = ss(t, .40, .47)[:, None]; c = c * (1 - a) + feathers(P, n, YEL, YEL1, 1.4) * a; a = ss(t, .70, .77)[:, None]; return c * (1 - a) + mix(BLU, BLU1, ss(-n[:, 1], -.2, .9) * .5) * a
        F.part('wing', field(prims, k=.007, disp=fz), wing, b, tris=950, voxel=.0018, occl=False, tint=(.66, .50, .62))
    # ── paper megaphone in his right wing: narrow end toward the beak when he lifts it
    a, d = np.array(M(-1, (.1300, .0880, .052))), np.array([-.16, -.16, .97]); d /= np.linalg.norm(d); p0, p1 = a - d * .030, a + d * .066; at = lambda P: (P - p0) @ d
    def cone(P): h = at(P); r = np.linalg.norm((P - p0) - h[:, None] * d, axis=1); L = .096; R = .0125 + (.0400 - .0125) * np.clip(h / L, 0, 1) ** 1.25; return np.maximum(np.abs(r - R) - .0020, np.abs(h - L / 2) - L / 2) * .85
    F.part('loa', field([sdf(cone)]), lambda P, n: over(np.where((at(P) % .032 < .016)[:, None], hexrgb('#fff8ea'), hexrgb('#ff7a52')), '#ffd04a', soft(np.abs(at(P) - .0925) - .0038, .0006)), 'armB', tris=700, voxel=.0014, density=1.2, cull=False, occl=False)
    # ── wooden binoculars on a strap
    F.part('strap', field([ring((0, .2010, .002), .0730, .0032, n=26), [cap(M(s, (.0420, .1960, .0600)), M(s, (.0230, .1520, .0760)), .0032) for s in (-1, 1)]], k=.003), '#8a5438', 'spine', tris=420, voxel=.0015, cull=False)
    wd = lambda P, n: mix('#e0a868', '#9c6238', ss(np.sin(P[:, 0] * 300 + nz3(P, 60) * 2) + nz3(P, 40), -.2, 1.4) * .7)
    F.part('binoc', field([[cap(M(s, (.0165, .1420, .0660)), M(s, (.0165, .1420, .0940)), .0145) for s in (-1, 1)], box((0, .1420, .0780), .010, .0060, .0070, .003)], k=.003), wd, 'spine', tris=460, voxel=.0014, cull=False)
    F.part('binocrim', field([[ring(M(s, (.0165, .1420, .1050)), .0140, .0028, 'z', 18) for s in (-1, 1)]]), '#f4c452', 'spine', tris=300, voxel=.0012, cull=False)
    F.part('binocglass', field([[ell(M(s, (.0165, .1420, .1050)), .0125, .0125, .0030) for s in (-1, 1)]]), lambda P, n: mix('#3a78a8', '#d8f4ff', ss(P[:, 1] - .142 - (np.abs(P[:, 0]) - .0165) * .6, -.004, .008)), 'spine', tris=160, voxel=.0012, cull=False)
    # ── legs and feet
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x = s * .032
        F.part('leg', field([cap((x, .066, .004), (x, .040, .004), .0190, .0140)], disp=fz), lambda P, n: feathers(P, n, '#4cb888', '#2a8a64', 1.4), b, tris=180, voxel=.0018, occl=False)
        F.part('foot', field([cap((x, .040, .004), (x, .012, .006), .0090, .0090)] + [cap((x, .0100, .008), (x + k * .0150, .0080, .0370 - abs(k) * .004), .0090, .0075) for k in (-1, 0, 1)] + [cap((x, .0100, .004), (x, .0080, -.0180), .0085, .0065)], k=.005, clip=lambda P: -P[:, 1]), lambda P, n: over(mix('#6c667e', '#a9a2ba', ss(n[:, 1], -.1, 1)), '#3a3448', ss(P[:, 2], .0385, .0420) * .8), b, tris=420, voxel=.0015, occl=False)
    return F
# ═════════ Cún Kiểm Lâm: a chocolate-and-white puppy in a ranger's hat, leaf-green neckerchief with a leaf badge
def cunkl():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .078, 0)), 'head': ('spine', (0, .178, 0)), 'armA': ('spine', (.050, .160, 0)), 'armB': ('spine', (-.050, .160, 0)),
         'legA': ('root', (.029, .078, 0)), 'legB': ('root', (-.029, .078, 0)), 'mouth': ('head', (0, .2235, .120)), 'eyes': ('head', (0, .280, .094))}
    F = Fig('cunkl', J); A, A1, CR, CR1 = '#a9683f', '#7a4430', '#fff9ee', '#ecdcc4'
    fur = lambda a, b, seed=2: (lambda P, n: mix(a, b, ss(nz3(P * np.array([1, .45, 1]), 150, seed, 2), .1, 1.0) * .45)); br, cre = fur(A, A1), fur(CR, CR1, 6); fuzz = lambda P: .0008 * nz3(P * np.array([1, .5, 1]), 165, 6, 2)
    def blend(P, n, w): w = np.clip(w, 0, 1)[:, None]; return br(P, n) * (1 - w) + cre(P, n) * w
    def head_c(P, n):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; w = np.maximum(ss(.0160 + .022 * ss(.262 - y, 0, .05) - np.abs(x + .004) + .0018 * nz3(P, 150, 2), -.002, .004) * (z > .02), ss(.0530 - np.hypot(x, (y - .2300) * 1.05) + .0016 * nz3(P, 170, 3), -.002, .003) * (z > .03)); c = blend(P, n, w)
        for s in (-1, 1):
            c = over(c, '#ff9f92', np.exp(-(((x - s * .0660) / .0135) ** 2 + ((y - .2440) / .0085) ** 2)) * .8 * (z > .03)); c = over(c, '#fff4dc', soft(e2(x, y, s * .0400, .3150, .0100, .0052, s * -12), .0010) * (z > .03))
        return over(c, '#5c3a34', soft(np.minimum(seg2(x, y, [(0, .2430), (0, .2335)], .0008), np.minimum(seg2(x, y, [(0, .2335), (.0090, .2280), (.0200, .2340)], .0010), seg2(x, y, [(0, .2335), (-.0090, .2280), (-.0200, .2340)], .0010))), .0004) * (z > .09))
    F.part('head', field([ell((0, .280, 0), .099, .091, .090), ell((0, .243, .040), .068, .047, .058), (ell((.0165, .2370, .0890), .0245, .0200, .0215), .010), (ell((-.0165, .2370, .0890), .0245, .0200, .0215), .010)], k=.026, disp=fuzz), head_c, 'head', tris=1900, density=1.4, tint=(.72, .56, .56), voxel=.0021)
    F.part('nose', field([ell((0, .2520, .1115), .0140, .0100, .0085)]), lambda P, n: over(np.tile(hexrgb('#3c262c'), (len(P), 1)), '#ffffff', soft(e2(P[:, 0], P[:, 1], -.0035, .2562, .0044, .0019), .0006) * .85), 'head', tris=220, voxel=.0012, density=1.6)
    eye_parts(F, .0395, .2800, .0160, .0202, '#2c1a18', '#6c4024', '#f4b05c', ink='#2a1a1c', lash=False, lift=.0014, bulge=.0012)
    F.part('tongue', field([ell((0, .2225, .1040), .0100, .0105, .0060)]), lambda P, n: mix('#f6838e', '#dc5a6c', ss(-np.abs(P[:, 0]), -.0013, 0) * .7), 'mouth', tris=150, voxel=.0011, density=1.4)
    for s in (-1, 1):   # one ear half up, one ear down: he is always listening
        up = s > 0; F.part('ear', field([cap(M(s, (.064, .338, -.010)), M(s, (.100, .330 + .02 * up, -.002)), .0220, .0215), ell(M(s, (.1160, .300 + .022 * up, .006)), .0190, .0440, .0310, (0, 0, s * (26 + 30 * up)))], k=.022, disp=lambda P: .0020 * nz3(P * np.array([110, 45, 110]), 1, 4, 2)), lambda P, n: mix('#7c4632', '#54302a', ss(nz3(P * np.array([150, 40, 150]), 1, 7, 2), -.1, .95) * .55), 'head', tris=760, voxel=.0019, tint=(.62, .46, .50))
    # ranger's hat: flat brim, four dents, leaf-green band, gold leaf pin
    T = rotm((-7, 0, 4)); O = np.array([0, .3500, -.004]); w = lambda p: tuple(O + T @ np.array(p, float)); q = lambda P: (P - O) @ T
    straw = lambda P, n: mix('#e8c88c', '#b88a52', ss(-n[:, 1] + .15 * nz3(P, 60, 3), -.4, .9) * .75)
    F.part('brim', field([sdf(lambda P: (lambda Q: np.maximum(np.hypot(Q[:, 0], Q[:, 2]) - .1120, np.abs(Q[:, 1] - .20 * np.maximum(np.hypot(Q[:, 0], Q[:, 2]) - .085, 0)) - .0040) * .85)(q(P)))]), lambda P, n: over(straw(P, n), '#8a6038', soft(np.abs(np.hypot(q(P)[:, 0], q(P)[:, 2]) - .1075) - .0016, .0006) * .7), 'head', tris=760, voxel=.0019)
    F.part('crown', field([cyl(w((0, 0, 0)), w((0, .046, 0)), .0600, .0520), (ell(w((0, .046, 0)), .0520, .0170, .0520), .014)], k=.006, carve=[ell(w((.044 * math.cos(a), .066, .044 * math.sin(a))), .0190, .0170, .0190) for a in (.8, 2.36, 3.93, 5.5)], kc=.012), straw, 'head', tris=700, voxel=.0019)
    F.part('band', field([sdf(lambda P: (lambda Q: np.maximum(np.abs(np.hypot(Q[:, 0], Q[:, 2]) - .0598 + Q[:, 1] * .17) - .0026, np.abs(Q[:, 1] - .0100) - .0072))(q(P)))]), lambda P, n: mix('#3f9a66', '#8fd49a', ss(n[:, 1] + n[:, 2] * .3, -.2, 1) * .6), 'head', tris=420, voxel=.0015, cull=False)
    F.part('leafpin', field([ell(w((0, .0130, .0600)), .0085, .0125, .0040, (0, 0, 32))]), lambda P, n: mix('#e0a030', '#ffeeaa', ss(n[:, 1] + n[:, 2] * .4, 0, 1)), 'head', tris=140, voxel=.0011, cull=False)
    def body_c(P, n): return blend(P, n, soft(e2(P[:, 0], P[:, 1], 0, .1120, .0400, .0500) + .0014 * nz3(P, 180, 4), .0015) * (P[:, 2] > 0))
    F.part('body', field([ell((0, .114, .001), .0620, .0560, .0540), ell((0, .150, 0), .0520, .0340, .0450), ball((0, .182, 0), .036)], k=.026, disp=fuzz), body_c, 'spine', tris=1100, tint=(.72, .56, .56), voxel=.0021)
    leafy = lambda P: np.minimum(np.abs(e2(P[:, 0], P[:, 1], .000, .1530, .0072, .0125, 0)) - .0009, np.maximum(np.abs(P[:, 0]) - .0007, np.abs(P[:, 1] - .1500) - .0140))
    F.part('scarf', field([ring((0, .1775, .004), .0445, .0105), (sdf(lambda P: np.maximum(np.maximum(np.abs(P[:, 0]) - (P[:, 1] - .1330) * .95, P[:, 1] - .1790), np.abs(P[:, 2] - .0560 + (.176 - P[:, 1]) * .02) - .0052) * .8), .006)], k=.004), lambda P, n: over(mix('#3f9a5c', '#92d68c', ss(n[:, 1] + n[:, 2] * .3, -.1, 1) * .7), '#fff6d8', soft(leafy(P), .0005) * (P[:, 2] > .04)), 'spine', tris=900, voxel=.0016, density=1.3, cull=False)
    for s, b in ((1, 'armA'), (-1, 'armB')):
        F.part('arm', field([cap(M(s, (.049, .160, 0)), M(s, (.0660, .1330, .014)), .0205, .0185), cap(M(s, (.0660, .1330, .014)), M(s, (.0640, .1130, .0340)), .0185, .0190), (ell(M(s, (.0630, .1080, .0400)), .0205, .0190, .0195), .006)], k=.010, disp=fuzz), lambda P, n: blend(P, n, ss(-P[:, 1] + .0012 * nz3(P, 170, 3), -.1240, -.1190)), b, tris=620, voxel=.0019, occl=False)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x = s * .0315
        def leg(P, n, x=x):
            c = blend(P, n, ss(.034 - P[:, 1] + .0012 * nz3(P, 160, 3), -.002, .003)); u, y, z = P[:, 0] - x, P[:, 1], P[:, 2]
            for k in (-1, 1): c = over(c, '#b8987c', soft(np.abs(u - k * .0070) - .0007, .0004) * (z > .034) * (y < .022))
            return c
        F.part('leg', field([ell((x, .052, .000), .0275, .0400, .0290), ell((x, .0165, .0180), .0275, .0175, .0330)], k=.016, disp=fuzz, clip=lambda P: -P[:, 1]), leg, b, tris=640, voxel=.0019, occl=False)
    F.part('tail', field([[cap((0, .100, -.048), (.010, .132, -.082), .0140, .0165), cap((.010, .132, -.082), (.004, .166, -.074), .0165, .0085)]], k=.01, disp=lambda P: 1.4 * fuzz(P)), lambda P, n: blend(P, n, ss(P[:, 1] + .004 * nz3(P, 140), .142, .150)), 'spine', tris=300, voxel=.0017)
    return F
if __name__ == '__main__':
    for nme in ONLY:
        reset(); f = globals()[nme](); a_ = f.build(f'{OUT}/{nme}.glb'); [snapshot(f'{OUT}/{nme}{az}.png', [a_], elev=6, azim=az, size=560) for az in (-18, 150)]
