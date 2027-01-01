"""The village friends of the word-treasure book:  bpy311 cast_ban.py -- OUTDIR ti,may,bap[,nhim,en,khoai,nep,dau,na,ngo,lichnho]   (original designs of Cốm's world)
One family: the same skull, torso, eyes, nose, blush and brows for everyone (helpers below); each friend adds ears, a tail and one simple piece of clothing."""
from figlib import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
ALL = ['ti', 'may', 'bap', 'nhim', 'en', 'khoai', 'nep', 'dau', 'na', 'ngo', 'lichnho']
OUT = args[0] if args else '/tmp/ban'; ONLY = args[1].split(',') if len(args) > 1 else ALL; os.makedirs(OUT, exist_ok=True)
SHOT = int(os.environ.get('SHOT', '560')); TEX = int(os.environ.get('TEX', '1024'))
M = lambda s, p: (p[0] * s, p[1], p[2])
MR = lambda s, r: (r[0], r[1] * s, r[2] * s)          # mirror a rotation
CREAM, CREAM1, BLUSH, INK = '#fff4e0', '#f6dfc0', '#ff8f96', '#33222c'

# ═════════ family helpers
def rig(neck=.186, sh=(.056, .164, 0), hip=(.033, .062, 0), mouth=(0, .243, .108), eyes=(0, .290, .092), spine=.070):
    return {'root': (None, (0, 0, 0)), 'spine': ('root', (0, spine, 0)), 'head': ('spine', (0, neck, 0)), 'armA': ('spine', sh), 'armB': ('spine', M(-1, sh)), 'legA': ('root', hip), 'legB': ('root', M(-1, hip)), 'mouth': ('head', mouth), 'eyes': ('head', eyes)}
def fig(name, J, reach=.25, tall=.50): F = Fig(name, J, tex=TEX); F.reach, F.tall = reach, tall; return F
def scaled(F, s):
    """the whole figure s times as big (shapes, colours, boxes and joints)"""
    if s == 1: return F
    F.parts = [dict(p) for p in F.parts]        # copies: the eye and mouth skins still look up their unscaled base part
    for p in F.parts:
        p['f'] = (lambda f: lambda P: f(P / s) * s)(p['f']); p['color'] = (lambda c: lambda P, n: c(P / s, n))(colfn(p['color'])); p['voxel'] *= s
        if p['weights']: p['weights'] = (lambda w: lambda P: w(P / s))(p['weights'])
        if p['box'] is not None: p['box'] = tuple(tuple(v * s for v in q) for q in p['box'])
    F.J = {j: (par, tuple(v * s for v in pos)) for j, (par, pos) in F.J.items()}; F.reach *= max(1, s); F.tall *= max(1, s); return F
def rr(x, y, cx, cy, hx, hy, r=.006): qx, qy = np.abs(x - cx) - hx + r, np.abs(y - cy) - hy + r; return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r     # rounded rectangle
def smax(a, b, k): return -smin(-a, -b, k)
def pelt(a, b, hi=None, amt=.16, seed=2):
    """clean short fur: fine streaks, a little lighter on top, a little deeper underneath (never blotchy)"""
    hi = hi or mix(a, '#ffffff', np.array([.35]))[0]
    return lambda P, n: mix(mix(mix(a, b, ss(nz3(P * np.array([1, .35, 1]), 190, seed, 2), -.2, 1.0) * amt), b, ss(-n[:, 1], -.05, 1) * .45), hi, ss(n[:, 1], .35, 1) * .42)
def fluff(amp=.0007, f=170): return lambda P: amp * nz3(P * np.array([1, .5, 1]), f, 6, 2)
def patch(c, P, n, d, col, edge=.0022, wob=.0010, shade='#e9c9a4'):
    """a pale fur patch with a soft edge; d = signed distance"""
    a = soft(d + wob * nz3(P, 190, 3, 1), edge)[:, None]; k = mix(col, shade, ss(-n[:, 1], .05, 1) * .35); return c * (1 - a) + k * a
def face(c, P, cy=.288, blush=BLUSH, bx=.071, by=-.042, br=(.0150, .0100), ba=.85, brow=None, bp=((.028, .0430), (.043, .0460), (.058, .0395)), bw=.0024, philtrum=None):
    x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .015
    for s in (-1, 1):
        c = over(c, blush, np.exp(-(((x - s * bx) / br[0]) ** 2 + ((y - cy - by) / br[1]) ** 2)) * ba * fr)
        if brow: c = over(c, brow, soft(seg2(x, y, [(s * a, cy + b) for a, b in bp], bw, bw * .4), .0005) * fr)
    if philtrum: c = over(c, philtrum[2], soft(np.maximum(np.abs(x) - .0008, np.abs(y - (philtrum[0] + philtrum[1]) / 2) - abs(philtrum[0] - philtrum[1]) / 2), .0004) * fr * .8)
    return c
def skull(cy=.288, r=(.106, .094, .096), cheek=(.090, .052, .066), chy=-.042, chz=.026, muz=(.038, .030, .030), my=-.049, mz=.077, k=.026, amp=.0007, extra=()):
    p = [ell((0, cy, 0), *r), ell((0, cy + chy, chz), *cheek)] + ([(ell((0, cy + my, mz), *muz), .016)] if muz else []); return field(p + list(extra), k=k, disp=fluff(amp))
def eyes_(F, iris, cx=.0430, cy=.2900, rx=.0195, ry=.0250, girl=False, rim='#fffdf8', ink=INK, lid=0, lidcol=None, **kw): eye_parts(F, cx, cy, rx, ry, *iris, ink=ink, lash=girl, wing=.95 if girl else 0, rim=rim, lift=.0015, bulge=.0018, lid=lid, lidcol=lidcol, **kw)
def nose_(F, y, z, w=.0125, h=.0088, d=.0085, col='#5a3440', hi='#8f6070'):
    F.part('mui', field([ell((0, y, z), w, h, d), ell((0, y - h * .45, z), w * .55, h * .75, d * .85)], k=.004), lambda P, n: over(mix(col, hi, ss(n[:, 1], .1, 1) * .7), '#ffffff', soft(e2(P[:, 0], P[:, 1], -w * .28, y + h * .42, w * .34, h * .24), .0006) * .9), 'head', tris=240, voxel=.0012, density=1.5)
def torso(rx=.064, ry=.062, rz=.057, y=.112, tx=.051, ty=.152, tz=.045, amp=.0006): return field([ell((0, y, 0), rx, ry, rz), ell((0, ty, 0), tx, .036, tz), ball((0, .182, 0), .034)], k=.028, disp=fluff(amp))
def wear(F, name, base, off, mask, col, bone='spine', k=.0035, **kw):
    """cloth that follows the body: the body's own shape pushed out by `off` and trimmed by mask(P) < 0 with a soft hem"""
    kw = dict(dict(tris=1000, voxel=.0019, density=1.1), **kw); f = lambda P: smax(base(P) - off, mask(P), k); F.part(name, f, col, bone, **kw); return f
def arms(F, col, sh=(.054, .163, 0), el_=(.079, .137, .010), ha=(.0885, .113, .025), r=(.0185, .0165, .0190), hand=None, sleeve=None, tint=(.68, .54, .58)):
    """soft arms a little away from the body; sleeve = (colour, length 0..1)"""
    hand = hand or col
    for s, b in ((1, 'armA'), (-1, 'armB')):
        a, e, h = M(s, sh), M(s, el_), M(s, ha); d = np.array(h) - np.array(a); d /= np.linalg.norm(d); L = np.linalg.norm(np.array(h) - np.array(a)); hc = lambda P, n, a=a, d=d, L=L: (lambda w: colfn(col)(P, n) * (1 - w) + colfn(hand)(P, n) * w)(ss((P - np.array(a)) @ d / L + .03 * nz3(P, 170, 3, 1), .70, .80)[:, None])
        F.part('tay', field([cap(a, e, r[0], r[1]), cap(e, h, r[1], r[1] * .98), (ball(h, r[2]), .010), (ell((h[0] - s * .0125, h[1] + .0060, h[2] + .0125), .0085, .0095, .0085), .006)], k=.010, disp=fluff(.0005)), hc, b, tris=560, occl=False, tint=tint)
        if sleeve: F.part('ongtay', field([cap(tuple(np.array(a) - d * .004), tuple(np.array(a) + (np.array(e) - np.array(a)) * sleeve[1]), r[0] + .0062, r[1] + .0075)], k=.01), sleeve[0], b, tris=320, occl=False)
def legs(F, col, x=.0345, h=.058, r=.0255, foot=(.0265, .0180, .0350), fz=.012, footcol=None, pads=None, tint=(.68, .54, .58)):
    fc = footcol or col
    for s, b in ((1, 'legA'), (-1, 'legB')):
        X = s * x
        def c_(P, n, X=X):
            c = colfn(col)(P, n); w = ss(-P[:, 1] + .001 * nz3(P, 170, 3, 1), -.030, -.026)[:, None]; c = c * (1 - w) + colfn(fc)(P, n) * w
            for k in (-1, 1): c = over(c, pads, soft(np.maximum(np.abs(P[:, 0] - X - k * .0075) - .0008, P[:, 1] - .0230), .0005) * (P[:, 2] > fz + foot[2] * .5) * .8) if pads else c
            return c
        F.part('chan', field([ell((X, h * .82, 0), r, h * .55, r * 1.02), ell((X, foot[1] * .95, fz), *foot)], k=.014, clip=lambda P: -P[:, 1], disp=fluff(.0005)), c_, b, tris=560, occl=False, tint=tint)
def trouser(F, col, x=.0345, top=.070, hem=.030, r=.0305, cuff=None):
    for s, b in ((1, 'legA'), (-1, 'legB')):
        X = s * x; F.part('ong', field([cap((X, top, 0), (X, hem + .004, .001), r * .98, r)], clip=lambda P: hem - P[:, 1]), lambda P, n: over(colfn(col)(P, n), cuff, soft(P[:, 1] - hem - .0085, .0006)) if cuff else colfn(col)(P, n), b, tris=320, occl=False)
def ear(F, s, c, r, d, rot, col, inner, ry=None, deep=.62, name='tai', tris=420, extra=()):
    """a soft dished ear; inner = colour of the hollow"""
    ry = ry or r; C, Q = np.array(M(s, c)), rotm(MR(s, rot)); at = lambda p: tuple(C + Q @ np.array(p, float))
    def ec(P, n): q = (P - C) @ Q; w = soft(np.hypot(q[:, 0] / r, (q[:, 1] + ry * .06) / ry) - .70, .05) * (q[:, 2] > -d * .2); return over(colfn(col)(P, n), inner, w)
    F.part(name, field([ell(tuple(C), r, ry, d, MR(s, rot))] + list(extra), k=.01, carve=[ell(at((0, -ry * .06, d * 1.05)), r * .70, ry * .70, d * deep + d * .35, MR(s, rot))], kc=.004, disp=fluff(.0005)), ec, 'head', tris=tris, voxel=.0018)
def strap(F, base, p0, p1, col, off=.0034, w=.0042, name='dayeo'):
    """a cross-body strap: a flat band where a slanted plane cuts the body"""
    d = np.array(p1, float) - np.array(p0, float); nn = np.array([-d[1], d[0]]) / np.hypot(*d); k = nn @ np.array(p0, float)
    return wear(F, name, base, off, lambda P: np.maximum(np.abs(P[:, 0] * nn[0] + P[:, 1] * nn[1] - k) - w, P[:, 1] - .200), col, k=.0015, tris=460, voxel=.0016, cull=True, occl=False)
def stitch(c, P, d, col='#fff6da', w=.0007, freq=330, a=.85):
    """a dashed seam along the line d(P) = 0"""
    return over(c, col, soft(np.abs(d) - w, .0004) * (np.sin((P[:, 0] + P[:, 1]) * freq * 2) > -.45) * a)
def cloth_(a, b=None, amt=.35):
    b = b or mix(a, '#4a3466', np.array([.28]))[0]; hi = mix(a, '#ffffff', np.array([.38]))[0]
    return lambda P, n: mix(mix(a, b, ss(-n[:, 1], -.1, 1) * amt), hi, ss(n[:, 1], .3, 1) * .35) * (1 + .012 * np.sin(P[:, 0:1] * 900) * np.sin(P[:, 1:2] * 900))
def tuft(F, pts, col, r=.0085, name='toc'): F.part(name, field([lock(p, r, .0022) for p in pts], k=.005), col, 'head', tris=300, voxel=.0015, cull=False)
def plumage(a, b, su=.022, sv=.019, amt=.30, hi=None):
    """rows of soft rounded feather tips, low contrast"""
    base = pelt(a, b, hi, amt=.08)
    def f(P, n): u, v = np.arctan2(P[:, 0], P[:, 2]) * .09 / su, -P[:, 1] / sv; row = np.floor(v); du = (u + .5 * (row % 2)) % 1 - .5; e = v % 1 - (1 - 3.0 * du * du) * .92; return mix(base(P, n), b, ss(e, -.16, .08) * (1 - ss(e, .08, .5)) * amt)
    return f
def wings(F, col, tip, sh=(.056, .166, 0), n=4, L=1.0, spread=1.0, point=0):
    """wings that serve as arms: a soft shoulder and rounded finger feathers"""
    for s, b in ((1, 'armA'), (-1, 'armB')):
        a = np.array(sh); e = a + np.array([.0270, -.0280, .0080]) * L; pr = [cap(M(s, a), M(s, e), .0190, .0215 * (.6 + .4 * L)), ell(M(s, e + np.array([.0030, -.0100, .0020]) * L), .0135, .0240 * L, .0230 * L, (0, 0, s * 20))]
        for k in range(n): t = k / (n - 1); q = e + np.array([.0040, -.0040, (.0190 - .0360 * t) * spread * (1 - .30 * point)]) * L; w = q + np.array([.0135 + .002 * math.sin(t * 3), -.0400 - .0120 * math.sin(t * math.pi) - point * (.0300 * t - .0120), .0100 - .0240 * t - point * (.0090 - .0040 * t)]) * L; pr.append((cap(M(s, q), M(s, w), (.0105 + .0020 * point) * (.6 + .4 * L), (.0074 - .0014 * point) * (.6 + .4 * L)), .006 + .012 * point))
        tp = colfn(tip); y0 = e[1] - .0200 * L
        F.part('canh', field(pr, k=.012, disp=fluff(.0005)), lambda P, m: (lambda w: colfn(col)(P, m) * (1 - w) + tp(P, m) * w)(ss(-P[:, 1] + .0015 * nz3(P, 150, 3, 1), -y0, -y0 + .010)[:, None]), b, tris=760, voxel=.0018, occl=False)
def webfeet(F, col='#ff9f3d', dark='#e8772a', x=.036, h=.056, s_=1.0):
    for s, b in ((1, 'legA'), (-1, 'legB')):
        X = s * x; P0 = [cap((X, h, .000), (X, .012, .002), .0100 * s_, .0088 * s_)] + [(cap((X, .0100, .006), (X + q * .0165 * s_, .0085, (.044 - abs(q) * .006) * s_), .0088, .0095 * s_), .012) for q in (-1, 0, 1)] + [cap((X, .010, .002), (X, .0085, -.014 * s_), .0088, .0070)]
        F.part('chan', field(P0, k=.008, clip=lambda P: -P[:, 1]), lambda P, n, X=X: over(mix(col, '#ffc777', ss(n[:, 1], .3, 1) * .55), dark, soft(np.minimum(np.abs((P[:, 0] - X) - .19 * P[:, 2]), np.abs((P[:, 0] - X) + .19 * P[:, 2])) - .0008, .0006) * (P[:, 2] > .018) * (n[:, 1] > .2) * .55), b, tris=460, voxel=.0017, occl=False)

# ═════════ Tí: a dreamy squirrel boy in leaf-green dungarees
def ti():
    J = rig(); F = fig('ti', J, reach=.27); A, A1, G, G1 = '#c0713d', '#94482a', '#79bb58', '#4f9447'; fur = pelt(A, A1, '#e29a5c')
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .01; c = fur(P, n); d = np.where(fr, smin(np.minimum(e2(x, y, .046, .246, .046, .036), e2(x, y, -.046, .246, .046, .036)), e2(x, y, 0, .240, .036, .032), .01), 1); c = patch(c, P, n, d, CREAM)
        c = over(c, A1, soft(seg2(x, y, [(0, .392), (0, .340)], .0085, .0020), .002) * fr * .55); return face(c, P, brow='#7a3a24', bp=((.027, .0480), (.041, .0480), (.057, .0405)), philtrum=(.254, .243, '#a0523c'))
    F.part('head', skull(), head_c, tris=1800, density=1.35, voxel=.0022, tint=(.72, .54, .54))
    eyes_(F, ('#3a2018', '#7c4a22', '#f6b65a')); mouth_part(F, .2365, .0145, .0112, inside='#96384a', tongue='#ff96a0', ink='#7a3a34'); nose_(F, .2595, .1055)
    F.part('rang', field([box((0, .2378, .1070), .0052, .0042, .0032, .0014)]), '#ffffff', 'head', tris=90, voxel=.0009, cull=False, occl=False)
    for s in (-1, 1): ear(F, s, (.070, .378, -.004), .0250, .0115, (6, 22, -24), fur, '#ffc7a8', ry=.0330, extra=[(cap(M(s, (.079, .402, -.006)), M(s, (.092, .428, -.012)), .0085, .0020), .012)])
    tuft(F, [[(0, .374, .030), (.004, .398, .034), (.016, .408, .046)], [(-.006, .374, .024), (-.010, .396, .022), (-.022, .404, .032)]], fur)
    T = torso(); F.part('than', T, lambda P, n: patch(fur(P, n), P, n, np.where(P[:, 2] > 0, e2(P[:, 0], P[:, 1], 0, .130, .040, .060), 1), CREAM), 'spine', tris=900, voxel=.0022, tint=(.72, .54, .54))
    def mask(P): x, y = P[:, 0], P[:, 1]; return np.minimum(np.minimum(y - .108, np.where(P[:, 2] > 0, rr(x, y, 0, .128, .031, .030, .009), 1)), np.maximum(np.abs(np.abs(x) - .0250) - .0068, .100 - y))
    def cot(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > 0; c = cloth_(G, G1)(P, n); bib = rr(x, y, 0, .128, .031, .030, .009); c = stitch(c, P, np.where(fr & (y > .112), bib + .0036, 1)); c = stitch(c, P, y - .1035 + 0 * x)
        pk = rr(x, y, 0, .1250, .0165, .0125, .006); c = over(c, '#a5d97c', soft(pk, .0006) * fr); c = stitch(c, P, np.where(fr, pk + .0026, 1), '#fff6da'); lf = np.maximum(np.hypot(x - .0045, y - .124) - .0085, np.hypot(x + .0045, y - .124) - .0085); return over(c, '#fff3c4', soft(lf, .0005) * fr)
    wear(F, 'yem', T, .0052, mask, cot, tris=1300, density=1.3)
    F.part('cuc', field([[ell(M(s, (.0250, .1535, .0500)), .0062, .0062, .0040, (-14, s * 20, 0)) for s in (-1, 1)]]), '#ffd35c', 'spine', tris=160, voxel=.0011, cull=False)
    trouser(F, cloth_(G, G1), cuff='#a5d97c'); legs(F, fur, footcol=pelt(CREAM, CREAM1), pads='#c99a78'); arms(F, fur, hand=pelt(CREAM, CREAM1))
    # the big curled tail peeks out beside the head
    path = [(0, .072, -.045), (.012, .074, -.100), (.066, .112, -.142), (.118, .180, -.150), (.146, .258, -.142), (.140, .326, -.146), (.108, .362, -.166), (.076, .344, -.186), (.076, .310, -.188)]; q = [np.array(p) for p in curve(path, 5)]; rad = np.interp(np.linspace(0, 1, len(q)), [0, .15, .36, .58, .78, .92, 1], [.020, .034, .049, .056, .044, .028, .014]); Q_ = np.array(q); tr = cKDTree(Q_)
    def furrow(P): d, i = tr.query(P); t = i / (len(q) - 1); v = P - Q_[i]; a = np.arctan2(v[:, 0], v[:, 1] * .6 - v[:, 2] * .8); return .0020 * np.sin(a * 7 + 5 * t) * np.clip(d / .03, 0, 1) + .0008 * nz3(P, 140, 4, 2)
    def tail_c(P, n): d, i = tr.query(P); t = i / (len(q) - 1); c = fur(P, n); a = np.sin(np.arctan2((P - Q_[i])[:, 0], ((P - Q_[i]) @ np.array([0, .6, -.8]))) * 7 + 5 * t); c = mix(c, '#e6a468', ss(a, .2, 1) * .35); return over(c, '#ffe3b8', ss(t + .05 * nz3(P, 60, 5, 2), .72, .90) * .9)
    F.part('duoi', field([cap(tuple(q[i]), tuple(q[i + 1]), rad[i], rad[i + 1]) for i in range(len(q) - 1)], k=.012, disp=furrow), tail_c, 'spine', tris=1500, voxel=.0026, tint=(.72, .54, .54))
    return F, 1.03

# ═════════ Mây: a gentle otter girl with a yellow neckerchief and a sketchbook at her hip
def may():
    J = rig(); F = fig('may', J, reach=.26); A, A1, Y = '#8aa8c2', '#5d7c9e', '#ffcf4e'; fur = pelt(A, A1, '#b9d2e4'); PALE, PALE1 = '#fffaf0', '#dfe4ea'
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .012; c = fur(P, n); d = np.where(fr, smin(np.minimum(e2(x, y, .036, .246, .040, .034), e2(x, y, -.036, .246, .040, .034)), e2(x, y, 0, .232, .050, .032), .012), 1); c = patch(c, P, n, d, PALE, shade=PALE1)
        c = face(c, P, brow='#4a6484', philtrum=(.254, .243, '#7d6a84'), bp=((.030, .0425), (.043, .0465), (.056, .0415)), bw=.0020)
        for s in (-1, 1):
            for k in range(3): c = over(c, '#8a90a8', soft(np.hypot(x - s * (.0205 + .0052 * k), y - .2470 - .0030 * (k % 2)) - .0011, .0004) * fr * .8)
        return c
    F.part('head', skull(r=(.108, .090, .096), muz=(.044, .031, .030), cheek=(.094, .052, .066)), head_c, tris=1800, density=1.35, voxel=.0022, tint=(.60, .60, .74))
    eyes_(F, ('#22304a', '#3f6e96', '#9fe0f0'), girl=True); mouth_part(F, .2360, .0140, .0106, inside='#96384a', tongue='#ff9aa4', ink='#6a4058'); nose_(F, .2595, .1060, w=.0145, h=.0090, col='#3f4660', hi='#7d88a8')
    for s in (-1, 1): ear(F, s, (.092, .342, -.010), .0195, .0100, (0, 28, -38), fur, '#f6bcc0', tris=320)
    tuft(F, [[(0, .370, .030), (-.004, .390, .036), (-.017, .398, .048)], [(.004, .370, .024), (.010, .392, .026), (.004, .404, .036)], [(.006, .370, .020), (.020, .386, .018), (.026, .398, .024)]], fur, r=.0052)
    T = torso(rx=.062, ry=.064); F.part('than', T, lambda P, n: patch(fur(P, n), P, n, np.where(P[:, 2] > 0, e2(P[:, 0], P[:, 1], 0, .112, .044, .062), 1), PALE, shade=PALE1), 'spine', tris=1100, voxel=.0022, tint=(.60, .60, .74))
    strap(F, T, (.030, .180), (-.054, .092), lambda P, n: mix('#a8693f', '#7c4630', ss(-n[:, 1], 0, 1) * .5))
    # sketchbook with a wave on the cover and a pencil in the spine
    R_ = rotm((-6, -45, 4)); O = np.array([-.0440, .0880, .0440]); q_ = lambda P: (P - O) @ R_; w_ = lambda p: tuple(O + R_ @ np.array(p, float))
    def book_c(P, n):
        q = q_(P); x, y, z = q.T; c = mix('#fffaf0', '#d8cdbd', ss(np.sin(z * 2600), .2, 1) * .5); cov = np.abs(z) > .0050; c = np.where(cov[:, None], hexrgb('#ff8f6b'), c); c = over(c, '#fff3d4', soft(rr(x, y, .002, 0, .0135, .0175, .003), .0005) * (z > .005)); yy = y + .0030 * np.sin(x * 620); return over(c, '#4f9cc4', soft(np.maximum(np.minimum(np.abs(yy - .003), np.abs(yy + .005)) - .0014, np.abs(x - .002) - .0100), .0004) * (z > .005))
    F.part('so', field([box(w_((0, 0, 0)), .0190, .0235, .0072, .0025, (-6, -45, 4))]), book_c, 'spine', tris=260, voxel=.0012, density=1.7, cull=False)
    F.part('but', field([cap(w_((-.0215, -.018, .001)), w_((-.0215, .020, .001)), .0034), cap(w_((-.0215, .020, .001)), w_((-.0215, .0285, .001)), .0032, .0008)]), lambda P, n: over(over(np.tile(hexrgb('#5cb7a4'), (len(P), 1)), '#ffe0b4', soft(.0195 - q_(P)[:, 1], .0004)), '#3c3850', soft(.0262 - q_(P)[:, 1], .0004)), 'spine', tris=150, voxel=.0011, cull=False)
    scarf(F, Y, '#e79a2c', '#fffbe8'); legs(F, fur, footcol=pelt('#6f8fb0', '#4f6d92'), pads='#48607f'); arms(F, fur, hand=pelt('#6f8fb0', '#4f6d92'))
    F.part('duoi', field([lock([(0, .072, -.040), (.004, .040, -.092), (.022, .026, -.142), (.060, .028, -.176)], .0290, .0090, n=5)], k=.010, clip=lambda P: .001 - P[:, 1]), fur, 'spine', tris=460, voxel=.0022, tint=(.60, .60, .74))
    return F, 1.06
def scarf(F, a, b, dot, y=.1790, R=.0440, r=.0110, flapw=1.0, front=.0545):
    """a neckerchief: a soft roll round the neck and a dotted flap in front"""
    def c_(P, n): x, y_ = P[:, 0], P[:, 1]; c = mix(mix(a, b, ss(-n[:, 1], -.2, 1) * .55), '#fff2b8', ss(n[:, 1], .3, 1) * .35); u, v = (x / .0135) % 1 - .5, ((y_ + .002) / .0125 + .5 * (np.floor(x / .0135) % 2)) % 1 - .5; return over(c, dot, soft(np.hypot(u * .0135, v * .0125) - .0019, .0005) * (P[:, 2] > front - .008) * (y_ < y - .004))
    F.part('khan', field([ring((0, y, .002), R, r, n=24), (sdf(lambda P: np.maximum(np.maximum(np.abs(P[:, 0]) - (P[:, 1] - y + .043) * .98 * flapw, P[:, 1] - y - .002), np.abs(P[:, 2] - front - (y - P[:, 1]) * .10 + 6 * P[:, 0] ** 2) - .0046) * .8), .006)], k=.004), c_, 'spine', tris=900, voxel=.0017, density=1.2, cull=False)
# ═════════ Bắp: a big round honey-gold bear cub in a striped brick-red scarf
def bap():
    J = rig(neck=.192, sh=(.070, .164, 0), hip=(.042, .060, 0), mouth=(0, .247, .118), eyes=(0, .300, .098)); F = fig('bap', J, reach=.24); A, A1, P0 = '#f0ae45', '#cc7f2c', '#fff0cc'; fur, dk = pelt(A, A1, '#ffd27c'), pelt('#c98038', '#a05f28', '#e29c50')
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .04; c = fur(P, n); c = patch(c, P, n, np.where(fr, e2(x, y, 0, .2500, .0480, .0355), 1), P0)
        return face(c, P, cy=.298, bx=.078, by=-.044, br=(.0165, .0110), blush='#ff8268', brow='#8a4a20', bp=((.030, .0490), (.046, .0530), (.063, .0455)), bw=.0032, philtrum=(.260, .246, '#a0603c'))
    F.part('head', skull(cy=.298, r=(.116, .096, .102), cheek=(.102, .056, .070), muz=(.046, .036, .034), my=-.052, mz=.081), head_c, tris=1800, density=1.35, voxel=.0024, tint=(.78, .56, .48))
    eyes_(F, ('#33201c', '#6e4226', '#e8a95c'), cx=.0460, cy=.3010, rx=.0190, ry=.0240); mouth_part(F, .2385, .0195, .0150, inside='#93384a', tongue='#ff929c', ink='#7a4030'); nose_(F, .2670, .1130, w=.0175, h=.0110, d=.0095, col='#5c3330', hi='#96665c')
    for s in (-1, 1): ear(F, s, (.084, .372, -.006), .0310, .0140, (0, 22, -32), fur, '#f7cf96')
    tuft(F, [[(0, .384, .020), (.004, .408, .024), (.018, .416, .034)], [(-.006, .384, .014), (-.010, .404, .012), (-.024, .410, .020)]], fur, r=.0095)
    T = torso(rx=.092, ry=.072, rz=.080, y=.110, tx=.070, ty=.152, tz=.060); F.part('than', T, lambda P, n: patch(fur(P, n), P, n, np.where(P[:, 2] > 0, e2(P[:, 0], P[:, 1], 0, .104, .062, .056), 1), P0), 'spine', tris=1200, voxel=.0024, tint=(.78, .56, .48))
    R0, R1, CR = '#c8503c', '#96323a', '#ffe9c4'
    def khan(P, n): a = np.arctan2(P[:, 0], P[:, 2]); c = cloth_(R0, R1)(P, n); c = over(c, CR, soft(np.abs((a * 7 / math.pi) % 1 - .5) - .10, .03)); return c * (1 + .03 * np.sin(P[:, 1:2] * 1500))
    F.part('khan', field([ring((0, .1840, .002), .0590, .0150, n=26)], disp=lambda P: .0010 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 12 + P[:, 1] * 300)), khan, 'spine', tris=900, voxel=.0020, density=1.1, cull=False)
    F.part('duoikhan', field([sdf(lambda P: (lambda x, y, z: np.maximum(rr(x, y, .0330 + (.176 - y) * .18, .1400, .0165, .0400, .006), np.abs(z - (.0760 + .010 * np.sin(np.clip((.178 - y) / .07, 0, 1) * 2.4))) - .0058) * .85)(*P.T)), (ball((.030, .1800, .0680), .0165), .008)] , k=.004), lambda P, n: over(over(cloth_(R0, R1)(P, n), CR, soft(np.abs(((P[:, 1] - .100) / .020) % 1 - .5) - .16, .05) * (P[:, 1] < .165)), CR, soft(P[:, 1] - .1085, .0008)), 'spine', tris=460, voxel=.0017, density=1.2, cull=False)
    legs(F, fur, x=.043, h=.060, r=.0330, foot=(.0330, .0210, .0400), fz=.012, footcol=dk, pads='#8a5024'); arms(F, fur, sh=(.068, .163, 0), el_=(.102, .134, .012), ha=(.114, .106, .030), r=(.0245, .0215, .0240), hand=dk)
    F.part('duoi', field([ball((0, .086, -.084), .0220)], disp=fluff(.0014)), fur, 'spine', tris=200, voxel=.0022)
    return F, 1.10

# ═════════ Nhím: a small show-off hedgehog in a purple waistcoat, soft round spikes
def fib(n): i = np.arange(n) + .5; y = 1 - 2 * i / n; r = np.sqrt(1 - y * y); a = i * 2.399963; return np.stack([r * np.cos(a), y, r * np.sin(a)], 1)
def nhim():
    J = rig(); F = fig('nhim', J, reach=.25); CR, CR1, B_, B1, TIP = '#ffe9cc', '#eec49a', '#b78360', '#8c5c44', '#f3d3a8'; fur = pelt(CR, CR1, '#fff6e6', amt=.10); PU, PU1 = '#9a6ad0', '#6b44a4'
    H = skull(r=(.100, .090, .092), cheek=(.088, .050, .066), muz=(.034, .029, .036), my=-.047, mz=.078)
    F.part('head', H, lambda P, n: face(fur(P, n), P, brow='#8a5a3c', bp=((.029, .0400), (.044, .0430), (.059, .0360)), bw=.0026, philtrum=(.252, .243, '#a0604c')), tris=1500, density=1.4, voxel=.0022, tint=(.80, .62, .58))
    eyes_(F, ('#2a1c30', '#6a4270', '#e8a8d8'), cx=.0415, cy=.2870, rx=.0185, ry=.0235); mouth_part(F, .2370, .0140, .0106, inside='#93384a', tongue='#ff96a0', ink='#7a4038'); nose_(F, .2595, .1160, w=.0125, h=.0095, d=.0095, col='#4a2e34', hi='#8a666c')
    # the spiky coat: a cap over the head with a scalloped hair line, rounded spikes that lean back
    hl = lambda P: np.where(P[:, 2] > -.004, e2(P[:, 0], P[:, 1], 0, .2560, .0880, .0760), .05 + 0 * P[:, 0])       # inside = bare face
    pr = []; c0, rad = np.array([0, .288, 0]), np.array([.100, .090, .092])
    for d in fib(156):
        p = c0 + d * rad * np.array([1, 1, 1.0]); e = float(hl(p[None])[0])
        if e < .004 or p[1] < .205: continue
        nn = d / rad; nn /= np.linalg.norm(nn); ln = nn + np.array([0, .10, -.42]) * (1 if p[2] > -.05 else .45) + np.array([0, -.25, 0]) * (p[1] < .27); ln /= np.linalg.norm(ln); L = .0240 if e > .02 else .0180
        pr.append(cap(tuple(p - nn * .004), tuple(p + ln * L), .0166, .0062))
    cp = lambda P: smax(H(P) - .0050, -hl(P) + .001, .004); K0 = np.array([0, .288, 0])
    def spike_c(P, n): h = H(P); c = mix(B_, B1, ss(-n[:, 1], -.1, 1) * .45); c = over(c, B1, ss(-h, -.0100, -.0050) * .55); return over(c, TIP, ss(h, .0110, .0255) * .85)
    F.part('gai', field([sdf(cp)] + pr, k=.004), spike_c, 'head', tris=2100, voxel=.0022, density=.55, tint=(.62, .48, .52))
    for s in (-1, 1): ear(F, s, (.080, .336, .052), .0215, .0100, (0, 30, -36), pelt('#d9a67c', '#b98560'), '#ffc4b4', tris=300)
    T = torso(rx=.060, ry=.060, rz=.055); F.part('than', T, fur, 'spine', tris=600, voxel=.0022, tint=(.80, .62, .58))
    rump = []
    for d in fib(64):
        p = np.array([0, .110, 0]) + d * np.array([.060, .058, .055])
        if p[2] > -.018 or p[1] > .096 or p[1] < .058: continue
        ln = d + np.array([0, -.25, -.35]); ln /= np.linalg.norm(ln); rump.append(cap(tuple(p - d * .004), tuple(p + ln * .0200), .0115, .0042))
    F.part('gaiduoi', field([sdf(lambda P: np.maximum(T(P) - .0035, np.maximum(P[:, 2] + .012, P[:, 1] - .098)))] + rump, k=.004), lambda P, n: over(mix(B_, B1, ss(-n[:, 1], -.1, 1) * .45), TIP, ss(T(P), .0110, .0200) * .85), 'spine', tris=430, voxel=.0020, density=.55, tint=(.62, .48, .52))
    op = lambda P: .0085 + .55 * np.maximum(P[:, 1] - .140, 0) + .45 * np.maximum(.106 - P[:, 1], 0)
    def ao(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > 0; c = cloth_(PU, PU1)(P, n); e = np.abs(x) - op(P); c = over(c, '#ffd35c', soft(np.where(fr, np.abs(e - .0028) - .0011, 1), .0005)); c = over(c, '#ffd35c', soft(np.abs(y - .0880) - .0011, .0005) * (~fr | (e > .003)))
        pk = rr(np.abs(x), y, .0350, .1160, .0090, .0022, .002); return over(c, PU1, soft(pk, .0005) * fr)
    wear(F, 'ao', T, .0056, lambda P: np.maximum(np.maximum(.083 - P[:, 1], P[:, 1] - .196), np.where(P[:, 2] > 0, op(P) - np.abs(P[:, 0]), -.05)), ao, tris=900, density=1.2)
    F.part('cuc', field([[ell((.0165, y, .0610 - .06 * abs(y - .118)), .0052, .0052, .0036, (-6, 14, 0)) for y in (.102, .118, .134)]]), '#ffd35c', 'spine', tris=180, voxel=.0010, cull=False)
    legs(F, pelt('#e8bd92', '#c8966c'), h=.056, pads='#a06e50'); arms(F, fur)
    return F, 1.02

# ═════════ Én: a cheerful swallow girl with a patchwork craft bag; her wings are her arms
def en():
    J = rig(sh=(.058, .164, 0), mouth=(0, .2400, .102)); F = fig('en', J, reach=.27); N_, N1, W_, R0, R1 = '#3f5d9c', '#2b3f78', '#fffaf0', '#d9614a', '#b0443c'; pl = plumage(N_, N1, hi='#7f9fd8')
    def fd(P): x, y = P[:, 0], P[:, 1]; return np.where(P[:, 2] > .012, np.minimum(np.minimum(e2(x, y, .044, .284, .043, .046), e2(x, y, -.044, .284, .043, .046)), e2(x, y, 0, .2470, .0560, .0340)), 1)
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .012; c = pl(P, n); c = patch(c, P, n, fd(P), W_, shade='#ecd8cc'); t = np.where(fr, e2(x, y, 0, .1980, .0720, .0290), 1); c = over(c, R0, soft(t + .0004 * nz3(P, 150, 3, 1), .0012))
        return face(c, P, bx=.0690, by=-.030, brow='#2b3f78', bp=((.031, .0385), (.044, .0405), (.057, .0350)), bw=.0019)
    F.part('head', skull(muz=None, r=(.106, .096, .098)), head_c, tris=1900, density=1.4, voxel=.0022, tint=(.62, .54, .74))
    eyes_(F, ('#241c34', '#4a4a86', '#a8c8ff'), cx=.0420, cy=.2885, rx=.0190, ry=.0240, girl=True); mouth_part(F, .2365, .0130, .0092, inside='#8e2f40', tongue='#ffa0a4', ink='#7a2e34')
    F.part('mo', field([ell((0, .2590, .1010), .0140, .0085, .0120), cap((0, .2580, .1050), (0, .2545, .1190), .0070, .0022)], k=.007), lambda P, n: over(mix('#f7a93c', '#ffd98a', ss(n[:, 1], .0, 1)), '#ffffff', soft(e2(P[:, 0], P[:, 1], -.004, .2640, .0036, .0018), .0006) * .8), 'head', tris=260, voxel=.0012, density=1.5)
    tuft(F, [[(0, .372, .016), (.000, .398, -.004), (.002, .412, -.030)], [(.006, .368, -.004), (.008, .386, -.030), (.010, .394, -.056)]], pl, r=.0105)
    T = torso(rx=.062, rz=.058)
    def body_c(P, n): x, y, z = P.T; c = pl(P, n); c = patch(c, P, n, np.where(z > -.02, e2(x, y, 0, .108, .054, .078), 1), W_, shade='#ecd8cc'); return over(c, R0, soft(np.where(z > 0, e2(x, y, 0, .1880, .0560, .0270), 1) + .0012 * nz3(P, 150, 3, 1), .0020))
    F.part('than', T, body_c, 'spine', tris=1100, voxel=.0022, tint=(.62, .54, .74)); wings(F, pl, plumage('#34508c', '#22346a', hi='#6f8fc8'), L=1.15, point=1); webfeet(F, '#e9925a', '#b8603c', s_=.86)
    for s in (-1, 1): F.part('duoi', field([lock([(s * .006, .092, -.042), (s * .022, .074, -.086), (s * .056, .058, -.130), (s * .098, .062, -.160)], .0165, .0036, n=5), cap((s * .004, .094, -.040), (s * .012, .074, -.080), .0180, .0120)], k=.008), pl, 'spine', tris=360, voxel=.0018)
    strap(F, T, (.032, .180), (-.052, .098), '#e8b45a', off=.0040)
    R_ = rotm((-8, -45, 5)); O = np.array([-.0460, .0890, .0460]); q_ = lambda P: (P - O) @ R_; w_ = lambda p: tuple(O + R_ @ np.array(p, float))
    def bag_c(P, n):
        x, y, z = q_(P).T; c = cloth_('#ffdf9c', '#e2a860')(P, n); c = np.where(((x < 0) & (y < .004))[:, None], hexrgb('#8fd0c4'), c); c = np.where(((x >= 0) & (y < .004))[:, None], hexrgb('#ff9f8c'), c); c = np.where((y > .006)[:, None], cloth_('#7f9bdc')(P, n), c); g = np.where(y > .0045, np.abs(y - .0052), np.minimum(np.abs(x), np.abs(y - .0052))); c = over(c, '#fff8e6', soft(g - .0008, .0004) * (np.sin((x + y) * 1500) > -.3)); return over(c, '#ff8fa0', np.where(y < 0, soft(np.hypot(x - .010, y + .010) - .0034, .0005), 0))
    F.part('tui', field([box(w_((0, -.003, 0)), .0220, .0200, .0105, .0085, (-8, -45, 5))], k=.004), bag_c, 'spine', tris=380, voxel=.0014, density=1.6, cull=False)
    F.part('cuc', field([ell(w_((0, .0050, .0112)), .0050, .0050, .0030, (-8, -45, 5))]), '#ff7f6c', 'spine', tris=110, voxel=.0010, cull=False)
    return F, 1.04

# ═════════ Khoai: a cosy field mouse with puffy cheeks, a leaf hat and a striped jumper
def khoai():
    J = rig(); F = fig('khoai', J, reach=.26); A, A1 = '#b8937a', '#8f6a58'; fur = pelt(A, A1, '#d9bba2'); PK, PK1 = '#ffb9b0', '#f09a98'
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .012; c = fur(P, n); d = np.where(fr, smin(np.minimum(e2(x, y, .050, .243, .046, .036), e2(x, y, -.050, .243, .046, .036)), e2(x, y, 0, .236, .034, .030), .012), 1); c = patch(c, P, n, d, '#fff3e2')
        return face(c, P, bx=.074, by=-.046, br=(.0165, .0110), ba=.95, brow='#6e4a40', bp=((.029, .0410), (.043, .0450), (.057, .0405)), philtrum=(.253, .243, '#a0604c'))
    F.part('head', skull(r=(.106, .090, .094), cheek=(.090, .050, .064), muz=(.034, .029, .031), extra=[(ell((.066, .240, .034), .044, .036, .044), .02), (ell((-.066, .240, .034), .044, .036, .044), .02)]), head_c, tris=1900, density=1.35, voxel=.0022, tint=(.70, .56, .56))
    eyes_(F, ('#2c1c20', '#6a4238', '#e0a084'), cx=.0410, cy=.2920, rx=.0180, ry=.0230); mouth_part(F, .2365, .0135, .0104, inside='#93384a', tongue='#ff96a0', ink='#7a4038'); nose_(F, .2590, .1100, w=.0105, h=.0085, d=.0085, col='#f07f86', hi='#ffc0bc')
    for s in (-1, 1):
        ear(F, s, (.108, .352, -.016), .0460, .0130, (0, 20, -28), fur, PK, tris=560)
        F.part('ria', field([[cap(M(s, (.066, .2480 + .008 * k, .072)), M(s, (.108, .2500 + .017 * k, .072)), .0013, .0007) for k in (-1, 0, 1)]]), '#8f6a58', 'head', tris=120, voxel=.0008, cull=False, occl=False)
    # leaf hat: one big soft leaf that folds over the crown, with a curled stem
    hc = np.array([0, .3560, .004]); G, G1, G2 = '#7cc25a', '#4a9648', '#d4f09a'
    Hh = skull(r=(.106, .090, .094), cheek=(.090, .050, .064), muz=None, amp=0)
    def lf(P): x, z = P[:, 0], P[:, 2]; t = np.clip((z + .086) / .176, 0, 1); w = .0700 * np.sin(np.pi * np.clip(t, .02, .98)) ** .62 * (1 - .18 * t) + .0020 * np.sin(t * 40); return np.maximum(np.abs(x) - w, np.maximum(-.090 - z, z - .094))
    def hat(P): d = Hh(P); lift = .0085 + .10 * np.abs(P[:, 0]) * 0 + 1.6 * P[:, 0] ** 2; return smax(np.maximum(np.abs(d - lift) - .0036, lf(P)), .318 - P[:, 1], .003)
    def hat_c(P, n): x, z = P[:, 0], P[:, 2]; c = mix(G, G1, ss(-n[:, 1], -.1, 1) * .5); c = over(c, G2, ss(n[:, 1], .5, 1) * .22); v = (z + 1.0 * np.abs(x)) / .024; c = over(c, G2, soft(np.minimum(np.abs(x) - .0014 , (np.abs(v % 1 - .5) - .045) * .024), .0006) * .85); return over(c, G1, soft(-lf(P) - .0022, .0008) * .6)
    F.part('mu', sdf(hat)['sdf'], hat_c, 'head', tris=1200, voxel=.0017, density=1.2, cull=False, box=((-.10, .30, -.12), (.10, .42, .13)), tint=(.50, .66, .56))
    F.part('cuong', field([lock([(0, .384, -.030), (.002, .408, -.034), (.012, .424, -.024), (.022, .420, -.012)], .0062, .0042)], k=.003), lambda P, n: mix('#8ac65c', '#5a9a48', ss(-n[:, 1], 0, 1)), 'head', tris=200, voxel=.0014, cull=False)
    T = torso(rx=.068, ry=.064, rz=.062); F.part('than', T, fur, 'spine', tris=800, voxel=.0022, tint=(.70, .56, .56))
    st = lambda P, n: (lambda c: over(c, '#fff0cc', soft(np.abs(((P[:, 1] - .078) / .0230) % 1 - .5) - .20, .04)))(cloth_('#e88a4c', '#b85a3c')(P, n)); wear(F, 'ao', T, .0055, lambda P: np.maximum(.078 - P[:, 1], P[:, 1] - .196), st, tris=1200, density=1.1)
    F.part('vien', sdf(lambda P: np.maximum(np.abs(T(P) - .0056) - .0030, np.abs(P[:, 1] - .0800) - .0052))['sdf'], cloth_('#c8603c'), 'spine', tris=420, voxel=.0016)
    legs(F, fur, h=.056, footcol=pelt(PK, PK1), pads='#d07a7c'); arms(F, fur, hand=pelt(PK, PK1), sleeve=(cloth_('#e88a4c', '#b85a3c'), .85))
    F.part('duoi', field(tube([tuple(p) for p in curve([(0, .068, -.050), (.012, .030, -.090), (.042, .014, -.122), (.082, .013, -.134), (.114, .028, -.130), (.130, .052, -.122), (.128, .070, -.118)], 5)], .0085, .0040), k=.004), pelt(PK, PK1), 'spine', tris=460, voxel=.0017)
    return F, 1.02

# ═════════ Nếp: a white rabbit girl who bakes, in a peach apron
def nep():
    J = rig(); F = fig('nep', J, reach=.24, tall=.56); W_, W1, PK, PE, PE1 = '#fcf2ec', '#f0d2cc', '#ffb9c0', '#ffb48c', '#ee8a6a'; fur = pelt(W_, W1, '#ffffff', amt=.10); TT = (.86, .70, .74)
    F.part('head', skull(muz=(.038, .030, .028)), lambda P, n: face(fur(P, n), P, blush='#ff9caa', brow='#c08a88', bp=((.030, .0425), (.043, .0465), (.056, .0415)), bw=.0019, philtrum=(.254, .243, '#d08a90')), tris=1800, density=1.35, voxel=.0022, tint=TT)
    eyes_(F, ('#4a1e34', '#a84a6c', '#ffb4c4'), girl=True, rim='#fff0f0', ink='#5a3040'); mouth_part(F, .2360, .0138, .0106, inside='#a03c52', tongue='#ff9aa4', ink='#96505c'); nose_(F, .2590, .1035, w=.0095, h=.0070, d=.0070, col='#f58a9a', hi='#ffc4ca')
    # ears: one tall, one folded over in the middle
    def earc(line, wd):
        L = np.array([list(p) for p in curve(line, 6)]); tr = cKDTree(L)
        def f(P, n): d, i = tr.query(P); return over(fur(P, n), PK, soft(np.abs(P[:, 0] - L[i][:, 0]) - wd * np.sin(np.pi * np.clip(i / (len(L) - 1), .06, .97)) ** .5, .0020) * (n[:, 2] > .15) * .95)
        return f
    la = [(.040, .366, -.004), (.050, .420, -.010), (.056, .470, -.010), (.060, .512, -.002)]; qa = [np.array(p) for p in curve(la, 4)]; ra = np.interp(np.linspace(0, 1, len(qa)), [0, .35, .7, 1], [.0170, .0235, .0225, .0120])
    F.part('tai', field([ell(tuple((qa[i] + qa[i + 1]) / 2), (ra[i] + ra[i + 1]) / 2, .0160, .0105, (0, 0, -7)) for i in range(len(qa) - 1)] + [cap((.038, .362, -.004), (.042, .384, -.006), .0150, .0130)], k=.014, disp=fluff(.0005)), earc(la, .0120), 'head', tris=640, voxel=.0020, tint=TT)
    lb = [(-.040, .366, -.004), (-.052, .412, -.006), (-.072, .444, .004), (-.104, .440, .022), (-.124, .404, .034), (-.128, .372, .038)]; qb = [np.array(p) for p in curve(lb, 4)]; rb = np.interp(np.linspace(0, 1, len(qb)), [0, .3, .5, .8, 1], [.0165, .0185, .0190, .0220, .0125]); bl = []
    for i in range(len(qb) - 1): d = qb[i + 1] - qb[i]; bl.append(ell(tuple((qb[i] + qb[i + 1]) / 2), (rb[i] + rb[i + 1]) / 2, .0135, .0105, (0, -14, math.degrees(math.atan2(d[1], d[0])) - 90)))
    Lb = np.array(qb); tb = cKDTree(Lb)
    def eb_c(P, n):
        d, i = tb.query(P); j = np.minimum(i + 1, len(Lb) - 1); t = Lb[j] - Lb[np.maximum(j - 1, 0)]; t = t / np.linalg.norm(t, axis=1, keepdims=True); v = P - Lb[i]; w = np.abs(v[:, 0] * t[:, 1] - v[:, 1] * t[:, 0]); u = i / (len(Lb) - 1); return over(fur(P, n), PK, soft(w - .0112 * np.sin(np.pi * np.clip(u, .06, .97)) ** .5, .0020) * (n[:, 2] > .15) * (u < .40) * .95)
    F.part('tai', field(bl + [cap((-.038, .362, -.004), (-.044, .386, -.005), .0150, .0130)], k=.014, disp=fluff(.0005)), eb_c, 'head', tris=700, voxel=.0020, tint=TT)
    T = torso(rx=.063); F.part('than', T, fur, 'spine', tris=1000, voxel=.0022, tint=TT)
    # apron: bib, straps, a gently flared skirt, heart on the pocket, a bow behind
    def base(P): fl = np.clip((.118 - P[:, 1]) / .06, 0, 1); return T(np.stack([P[:, 0], np.maximum(P[:, 1], .100), P[:, 2]], 1)) - fl * .010 - fl * .0020 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 13)
    bibd = lambda x, y: rr(x, y, 0, .146, .0310, .0310, .009)
    def mask(P): x, y, z = P.T; sk = np.maximum(np.maximum(y - .120, .054 - y), -.030 - z); return np.minimum(np.minimum(sk, np.where(z > 0, bibd(x, y), 1)), np.minimum(np.maximum(np.abs(np.abs(x) - .0250) - .0055, .150 - y), np.abs(y - .1180) - .0052))
    def ap(P, n):
        x, y, z = P.T; fr = z > 0; c = cloth_(PE, PE1)(P, n); c = over(c, '#fff6ea', soft(np.abs(y - .0600) - .0026, .0006) * (z > -.028)); c = over(c, '#fff6ea', soft(np.abs(y - .1180) - .0042, .0006) * .9); c = stitch(c, P, np.where(fr & (y > .124), bibd(x, y) + .0040, 1), '#fffaf0')
        pk = rr(x, y, 0, .0880, .0200, .0150, .006); c = over(c, '#ffd9bc', soft(pk, .0006) * fr); c = stitch(c, P, np.where(fr, pk + .0028, 1), '#ee8a6a'); u, v = np.abs(x) / .0085, (y - .0865) / .0085; hd = u * u + (v * 1.15 - .62 * np.sqrt(u)) ** 2 - .55; return over(c, '#f0667a', ss(-hd, -.08, .08) * fr)
    wear(F, 'tapde', base, .0055, mask, ap, tris=1700, density=1.3, voxel=.0018)
    F.part('no', field(bow((0, .1190, -.0655), .036, .020, .0065, yaw=180), k=.004), cloth_('#fff1e2', '#e8bfa8'), 'spine', tris=460, voxel=.0016, cull=False)
    legs(F, fur, pads='#e8a8ac', tint=TT); arms(F, fur, tint=TT); F.part('duoi', field([ball((0, .080, -.066), .0215)], disp=fluff(.0016)), fur, 'spine', tris=200, voxel=.0022, tint=TT)
    return F, 0.94

# ═════════ Đậu: a calm turtle girl with a teal shell and a coral bow
def dau():
    J = rig(); F = fig('dau', J, reach=.25); G, G1, G2, SH, SH1, RIM = '#a5d98a', '#6fb572', '#d6f5b0', '#35a5a0', '#1f7a82', '#ffe7ae'; skin = pelt(G, G1, G2, amt=.05)
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .012; c = skin(P, n); c = patch(c, P, n, np.where(fr, e2(x, y, 0, .2380, .0640, .0340), 1), '#f8ffdc', edge=.0060, shade='#d8e8a8')
        for a, b, q in ((.052, .010, .012), (.030, -.030, .009), (.066, -.030, .008), (-.056, -.004, .011), (-.030, -.036, .008)): c = over(c, '#86c878', soft(np.hypot(x - a, P[:, 2] - b) - q, .0015) * (n[:, 1] > .25) * .8)
        for s in (-1, 1): c = over(c, '#5c9a64', soft(np.hypot((x - s * .0060) * 1.2, y - .2620) - .0017, .0005) * (P[:, 2] > .05))
        return face(c, P, brow='#4c8a5c', bp=((.029, .0430), (.043, .0465), (.057, .0405)), bw=.0021)
    F.part('head', skull(r=(.108, .092, .098), cheek=(.092, .052, .068), muz=(.046, .032, .026), my=-.045, amp=0), head_c, tris=1800, density=1.35, voxel=.0022, tint=(.52, .66, .62))
    eyes_(F, ('#1e3038', '#2f7a78', '#a8f0d0'), girl=True, cy=.2910); mouth_part(F, .2420, .0160, .0100, inside='#93384a', tongue='#ff96a0', ink='#4c7a54')
    F.part('no', field(bow((.056, .3700, .034), .038, .024, .0100, yaw=20, tails=False, rz=-24) + [ball((.0575, .3700, .0440), .0095)], k=.005), lambda P, n: over(cloth_('#ff8276', '#d6505c')(P, n), '#fff0e0', soft(np.hypot(((P[:, 0] + P[:, 1]) / .011) % 1 - .5, ((P[:, 0] - P[:, 1]) / .011) % 1 - .5) - .16, .05) * .9), 'head', tris=560, voxel=.0015, density=1.4, cull=False)
    T = torso(rx=.062, ry=.062, rz=.054, amp=0)
    def body_c(P, n):
        x, y, z = P.T; d = np.where(z > 0, e2(x, y, 0, .112, .046, .058), 1); c = patch(skin(P, n), P, n, d, '#fff3c0', shade='#ecd08c'); g = np.minimum(np.minimum(np.abs(y - .1300), np.abs(y - .0960)), np.abs(x) + .0)
        return over(c, '#e8bf72', soft(g - .0008, .0008) * soft(d + .004, .001) * .8)
    F.part('than', T, body_c, 'spine', tris=1000, voxel=.0022, tint=(.52, .66, .62))
    # shell: a dome of rounded plates with a cream rim
    C0 = np.array([0, .1200, -.0300]); Rr = np.array([.0860, .0840, .0680]); pts = [(0, 0)] + [(.62 * math.cos(math.radians(a)), .62 * math.sin(math.radians(a))) for a in range(30, 390, 60)] + [(1.13 * math.cos(math.radians(a)), 1.13 * math.sin(math.radians(a))) for a in range(0, 360, 30)]; pts = np.array(pts)
    def cells(P): q = (P - C0) / Rr; r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(r, np.maximum(-q[:, 2], 1e-3)) / (math.pi / 2) * 1.0; k = a / np.maximum(r, 1e-6); U = np.stack([q[:, 0] * k, q[:, 1] * k], 1); D = np.sort(np.linalg.norm(U[:, None] - pts[None], axis=2), 1); return D[:, 1] - D[:, 0], D[:, 0]
    dome = ell(tuple(C0), *Rr)['sdf']
    def shell(P):
        d = dome(P); m = np.abs(d) < .012; e = np.zeros(len(P)); 
        if m.any(): e[m] = ss(cells(P[m])[0], 0, .20)
        return smax(d - .0055 * e + .003, P[:, 2] + .0300, .004)
    F.part('mai', shell, lambda P, n: (lambda g, r: over(mix(mix(SH, SH1, ss(-n[:, 1], -.1, 1) * .45), '#84dcc8', ss(n[:, 1], .1, 1) * .45 + ss(-r, -.12, 0) * .35), '#176a74', ss(-g, -.075, -.015) * .75))(*cells(P)), 'spine', tris=1700, voxel=.0020, density=1.1, tint=(.46, .60, .72))
    F.part('vien', sdf(lambda P: (lambda q: np.hypot((np.hypot(q[:, 0] / 1.0, q[:, 1] * .0860 / .0840) - .0830), (q[:, 2] - .0030) * .85) - .0095)(P - C0))['sdf'], lambda P, n: over(mix(RIM, '#eebc6c', ss(-n[:, 1], -.1, 1) * .5), '#e8b060', soft(np.abs((np.arctan2(P[:, 0], P[:, 1] - .120) / math.pi * 9) % 1 - .5) - .03, .02) * .7), 'spine', tris=900, voxel=.0020, tint=(.80, .62, .52))
    legs(F, skin, pads='#5c9a64', tint=(.52, .66, .62)); arms(F, skin, sh=(.056, .160, .012), el_=(.084, .134, .022), ha=(.094, .110, .036), tint=(.52, .66, .62)); F.part('duoi', field([lock([(0, .058, -.040), (0, .036, -.074), (.004, .032, -.106)], .0150, .0040)], k=.004), skin, 'spine', tris=180, voxel=.0018)
    return F, 1.06

# ═════════ Na and Ngô: a bossy-kind duck sister in butter yellow and her tiny brother under half an eggshell
def bill(F, y, z, w=.0300, k_=1.0, col='#ff9f3d', dark='#e47a2c'):
    """an open, smiling bill: the upper half sits on the head, the lower half and the tongue on the mouth joint"""
    def cu(P, n): c = mix(mix(col, dark, ss(-n[:, 1], .0, 1) * .5), '#ffd08a', ss(n[:, 1], .35, 1) * .6); c = over(c, '#c8601e', soft(np.hypot((np.abs(P[:, 0]) - .0075 * k_) * 1.0, P[:, 2] - z - .010 * k_) - .0016, .0005) * (n[:, 1] > .1)); return over(c, '#ffffff', soft(np.hypot((P[:, 0] + .012 * k_) / 1.8, P[:, 1] - y - .0060 * k_) - .0018 * k_, .0006) * (n[:, 1] > .0) * (P[:, 2] > z + .008 * k_) * .75)
    F.part('mo', field([ell((0, y, z), w, .0110 * k_, .0330 * k_, (4, 0, 0)), ell((0, y + .0050 * k_, z - .006), w * .62, .0130 * k_, .0230 * k_, (6, 0, 0))], k=.010, disp=lambda P: .0035 * k_ * ss(np.abs(P[:, 0]) / w, .55, 1.0) * 1.0, clip=lambda P: (y - .0045 * k_ + 9 * P[:, 0] ** 2 / k_) - P[:, 1]), cu, 'head', tris=520, voxel=.0014, density=1.5, tint=(.84, .52, .40))
    F.part('ham', field([ell((0, y - .0105 * k_, z - .0060 * k_), w * .74, .0105 * k_, .0270 * k_, (10, 0, 0))], k=.004, clip=lambda P: P[:, 1] - (y - .0068 * k_ + 9 * P[:, 0] ** 2 / k_)), lambda P, n: over(mix(col, dark, ss(-n[:, 1], -.3, .9) * .8), '#9c3444', soft(e2(P[:, 0], P[:, 2], 0, z - .0065 * k_, w * .62, .0225 * k_), .0006) * (n[:, 1] > .35)), 'mouth', tris=300, voxel=.0013, density=1.4, cull=False, tint=(.84, .52, .40))
    F.part('luoi', field([ell((0, y - .0090 * k_, z - .0020 * k_), w * .40, .0050 * k_, .0150 * k_, (10, 0, 0))]), '#ff8c98', 'mouth', tris=130, voxel=.0012, cull=False, occl=False)
def na():
    J = rig(sh=(.058, .164, 0), mouth=(0, .2520, .088)); F = fig('na', J); A, A1 = '#ffd95c', '#f2ad38'; pl = plumage(A, A1, amt=.22, hi='#fff0a8'); fur = pelt(A, A1, '#fff0a8', amt=.08); TT = (.90, .62, .44); B0, B1 = '#3f9ed0', '#2872ac'
    F.part('head', skull(muz=None, r=(.105, .096, .098), amp=.0005), lambda P, n: face(fur(P, n), P, bx=.0740, by=-.040, blush='#ff9478', brow='#a8641e', bp=((.028, .0445), (.043, .0490), (.058, .0440)), bw=.0024), tris=1700, density=1.35, voxel=.0022, tint=TT)
    eyes_(F, ('#2a2030', '#2f6a98', '#9fe0ff'), cx=.0430, cy=.2950, rx=.0185, ry=.0240, girl=True); bill(F, .2560, .1020)
    F.part('no', field(bow((.030, .3860, .022), .050, .032, .0130, yaw=10, tails=False, rz=-12) + [ball((.0320, .3860, .0350), .0125)], k=.006), lambda P, n: over(cloth_(B0, B1)(P, n), '#ffffff', soft(np.hypot(((P[:, 0] + P[:, 1]) / .0145) % 1 - .5, ((P[:, 0] - P[:, 1]) / .0145) % 1 - .5) - .15, .04) * .95), 'head', tris=760, voxel=.0018, density=1.3, cull=False, tint=(.56, .56, .78))
    tuft(F, [[(-.020, .378, .012), (-.026, .400, .006), (-.040, .410, -.006)], [(-.012, .380, .004), (-.012, .404, -.006), (-.020, .418, -.022)]], fur, r=.0080)
    T = torso(rx=.066, rz=.062); F.part('than', field([sdf(T), (cap((0, .096, -.040), (0, .104, -.084), .034, .014), .02), (cap((0, .104, -.082), (0, .126, -.100), .012, .0045), .008)], k=.01), lambda P, n: patch(pl(P, n), P, n, np.where(P[:, 2] > 0, e2(P[:, 0], P[:, 1], 0, .112, .044, .058), 1), '#fff4c4', shade='#ffd98a'), 'spine', tris=1200, voxel=.0022, tint=TT)
    # a short dotted skirt with a cream hem
    def base(P): fl = np.clip((.122 - P[:, 1]) / .05, 0, 1); return T(np.stack([P[:, 0], np.maximum(P[:, 1], .104), P[:, 2]], 1)) - fl * .015 - fl * .0030 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 14)
    def vay(P, n): x, y, z = P.T; a = np.arctan2(x, z) * .075; c = cloth_(B0, B1)(P, n); c = over(c, '#fffaf0', soft(np.abs(y - .0780) - .0036, .0006)); r_ = np.floor((y - .078) / .015); return over(over(c, '#ffffff', soft(np.hypot((a / .017 + .5 * (r_ % 2)) % 1 - .5, ((y - .078) / .015) % 1 - .5) - .14, .04) * (y > .086) * (y < .117) * .95), '#fffaf0', soft(np.abs(y - .1215) - .0034, .0006))
    wear(F, 'vay', base, .0050, lambda P: np.maximum(.0735 - P[:, 1], P[:, 1] - .1255), vay, tris=1500, density=1.1, cull=False)
    wings(F, pl, pelt('#ffe48a', '#f2ad38', '#fff6c4')); webfeet(F); return F, 1.04
def ngo():
    J = rig(neck=.150, sh=(.050, .132, 0), hip=(.028, .050, 0), mouth=(0, .2160, .082), eyes=(0, .258, .086), spine=.056); F = fig('ngo', J, reach=.22, tall=.44); A, A1 = '#fff0a0', '#f4c85c'; fur = pelt(A, A1, '#fffbd8', amt=.14); TT = (.92, .68, .48); fz = lambda P: .0016 * nz3(P * np.array([1, .6, 1]), 95, 6, 2); cy = .254
    H = field([ell((0, cy, 0), .102, .092, .094), ell((0, cy - .038, .022), .088, .052, .066)], k=.026, disp=fz)
    F.part('head', H, lambda P, n: face(fur(P, n), P, cy=cy, bx=.0720, by=-.036, br=(.0165, .0115), blush='#ff9a84', ba=.95, brow='#b07a34', bp=((.027, .0440), (.039, .0480), (.051, .0435)), bw=.0020), tris=1700, density=1.4, voxel=.0022, tint=TT)
    eyes_(F, ('#2a2028', '#6a4636', '#ffc890'), cx=.0410, cy=.2560, rx=.0200, ry=.0255); bill(F, .2190, .0960, w=.0230, k_=.80)
    # half an eggshell, zigzag edge, tipped a little
    R_ = rotm((-8, 0, -9)); O = np.array([0, .3080, -.006]); q_ = lambda P: (P - O) @ R_
    def rim(q): a = np.arctan2(q[:, 0], q[:, 2]) / (2 * math.pi) * 11; return -.0100 + .0190 * np.abs((a % 1) - .5) * 2 + .004 * np.sin(np.arctan2(q[:, 0], q[:, 2]) * 3 + 1)
    def egg(P): q = q_(P); e = np.array([.0960, .0850, .0920]); k0 = np.linalg.norm(q / e, axis=1); d = k0 * (k0 - 1) / np.maximum(np.linalg.norm(q / (e * e), axis=1), 1e-9); return smax(np.abs(d) - .0032, (rim(q) - q[:, 1]) * .72, .0016)
    def egg_c(P, n):
        q = q_(P); c = mix('#fffdf6', '#ecd9c8', ss(-n[:, 1], -.1, 1) * .5); f = fib(46); u = q / np.maximum(np.linalg.norm(q, axis=1, keepdims=True), 1e-9); s_ = np.arange(46) * 7 % 5; d = np.min(np.stack([np.linalg.norm(u - f[k] - 0, axis=1) - (.040 + .016 * s_[k]) for k in range(46) if s_[k] != 2], 1), 1); return over(c, '#a9d6d2', soft(d, .012) * .85)
    F.part('trung', egg, egg_c, 'head', tris=1500, voxel=.0019, density=1.1, cull=False, box=((-.12, .27, -.12), (.12, .42, .12)), tint=(.82, .70, .70))
    T = field([ell((0, .090, 0), .062, .054, .058), ball((0, .134, 0), .038)], k=.03, disp=fz); F.part('than', field([sdf(T), (cap((0, .080, -.040), (0, .094, -.076), .026, .009), .016)], k=.01), lambda P, n: patch(fur(P, n), P, n, np.where(P[:, 2] > 0, e2(P[:, 0], P[:, 1], 0, .088, .042, .046), 1), '#fffbe0', edge=.005, shade='#ffe6a0'), 'spine', tris=900, voxel=.0022, tint=TT)
    wings(F, fur, pelt('#ffe48a', '#f0be50', '#fff8cc'), sh=(.050, .134, 0), n=3, L=.72, spread=.9); webfeet(F, x=.030, h=.044, s_=.80); return F, .87

# ═════════ Lịch Nhỏ: a talking tear-off desk calendar on little wooden easel legs
def lichnho():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .080, 0)), 'head': ('spine', (0, .100, 0)), 'armA': ('head', (.094, .176, .004)), 'armB': ('head', (-.094, .176, .004)), 'legA': ('root', (.052, .082, 0)), 'legB': ('root', (-.052, .082, 0)), 'mouth': ('head', (0, .184, .036)), 'eyes': ('head', (0, .232, .036))}
    F = fig('lichnho', J, reach=.22, tall=.46); PG, RED, RED1, WD, WD1 = '#fffaf0', '#ef5f50', '#c23f44', '#dda262', '#b0713e'
    wd = lambda P, n: mix(mix(WD, WD1, ss(np.sin(P[:, 0] * 260 + nz3(P * np.array([1, .3, 1]), 40, 3, 2) * 4), .1, 1) * .35), '#f6cc92', ss(n[:, 1], .4, 1) * .4)
    B_ = box((0, .2200, .004), .0960, .1230, .0300, .016)
    def page_c(P, n):
        x, y, z = P.T; fr = n[:, 2] > .35; c = mix(PG, '#ecd9c6', ss(-n[:, 1], .1, 1) * .5); c = over(c, '#cdbbb4', (~fr) * ss(np.sin(z * 1300), .35, .95) * .55)                      # page edges
        dg = (.096 - x) + (y - .097); c = over(c, '#f7dcc0', soft(dg - .034, .0006) * fr); c = over(c, '#d8b496', soft(np.abs(dg - .034) - .0008, .0005) * fr)       # turned page corner
        for s in (-1, 1):
            c = over(c, BLUSH, np.exp(-(((x - s * .0640) / .0150) ** 2 + ((y - .1920) / .0100) ** 2)) * .9 * fr); c = over(c, '#8a4a44', soft(seg2(x, y, [(s * .027, .2735), (s * .041, .2765), (s * .055, .2700)], .0026, .0011), .0005) * fr)
        return c
    puff = lambda P: .0040 * np.clip(1 - (P[:, 0] / .100) ** 2, 0, 1) * np.clip(1 - ((P[:, 1] - .220) / .130) ** 2, 0, 1) + .0003 * nz3(P, 60, 2)      # a slightly cushioned page (never perfectly flat: flat faces hang the unwrapper)
    F.part('head', field([B_], disp=puff), page_c, tris=900, voxel=.0024, density=1.5, tint=(.84, .72, .72))
    eyes_(F, ('#33222e', '#7a4636', '#ffb47a'), cx=.0400, cy=.2280, rx=.0200, ry=.0262, rim='#ffffff'); mouth_part(F, .1810, .0185, .0140, inside='#93384a', tongue='#ff929c', ink='#7a3a3c')
    def band_c(P, n):
        x, y, z = P.T; c = mix(mix(RED, RED1, ss(-n[:, 1], -.1, 1) * .5), '#ff9a86', ss(n[:, 1], .4, 1) * .5); c = over(c, '#fff0d8', soft(np.abs(y - .3010) - .0020, .0006))
        return over(c, '#fff0d8', soft(np.minimum(np.hypot(x, y - .3230) - .0045, np.abs(np.hypot(x, y - .3230) - .0078) - .0009) * 1.0, .0005) * (n[:, 2] > .3) * (np.abs(x) < .02))
    F.part('dai', field([box((0, .3200, .004), .1000, .0265, .0345, .014)], disp=lambda P: .0020 * np.clip(1 - (P[:, 0] / .104) ** 2, 0, 1) + .0003 * nz3(P, 60, 4)), band_c, 'head', tris=620, voxel=.0022, density=1.2, tint=(.72, .46, .52))
    for s in (-1, 1): F.part('khoen', field([ring(M(s, (.0480, .3440, .004)), .0225, .0048, 'x', 26)]), lambda P, n: mix(mix('#f0b440', '#b87828', ss(-n[:, 1], .1, 1) * .5), '#fff2b8', ss(n[:, 1] * .7 + n[:, 2] * .4, .45, .95) * .85), 'head', tris=460, voxel=.0015, cull=False)
    # wooden stand: back board, tray, a hind leg; two short front legs with round shoes
    F.part('gia', field([box((0, .1900, -.0320), .0780, .1100, .0075, .006), box((0, .0905, .004), .0900, .0110, .0370, .008), (cap((0, .150, -.040), (0, .0120, -.0880), .0110, .0100), .004)], k=.003, disp=lambda P: .0005 * nz3(P, 60, 5)), wd, 'spine', tris=900, voxel=.0022, tint=(.70, .54, .54))
    for s, b in ((1, 'legA'), (-1, 'legB')):
        F.part('chan', field([cap(M(s, (.0520, .084, .004)), M(s, (.0580, .026, .010)), .0125, .0115)]), wd, b, tris=220, voxel=.0018, occl=False, tint=(.70, .54, .54))
        F.part('giay', field([ell(M(s, (.0590, .0165, .020)), .0230, .0175, .0310)], clip=lambda P: -P[:, 1]), lambda P, n: over(mix(mix(RED, RED1, ss(-n[:, 1], -.1, 1) * .5), '#ff9a86', ss(n[:, 1], .3, 1) * .5), '#fff0d8', soft(P[:, 1] - .0060, .0006)), b, tris=300, voxel=.0017, occl=False)
    for s, b in ((1, 'armA'), (-1, 'armB')): F.part('tay', field([cap(M(s, (.0900, .1760, .004)), M(s, (.1180, .1540, .016)), .0095, .0088), cap(M(s, (.1180, .1540, .016)), M(s, (.1300, .1440, .026)), .0088, .0088), (ball(M(s, (.1350, .1420, .030)), .0155), .006), (ell(M(s, (.1260, .1530, .036)), .0075, .0085, .0075), .006)], k=.008), lambda P, n: (lambda t: over(wd(P, n), '#fff8ec', t))(ss(np.abs(P[:, 0]), .1235, .1255)), b, tris=520, voxel=.0017, occl=False)
    return F, 1.06
if __name__ == '__main__':
    for nme in ONLY:
        reset(); f = scaled(*globals()[nme]()); arm = f.build(f'{OUT}/{nme}.glb', 80); body = [c for c in arm.children_recursive if c.type == 'MESH'][0]; P = K(V(body)); print('SIZE', nme, 'height', P[:, 1].max().round(3), 'min', P.min(0).round(3).tolist(), 'max', P.max(0).round(3).tolist(), flush=True)
        for k, az in enumerate((-22, 150)): snapshot(f'{OUT}/{nme}_{k}.png', [arm], size=SHOT, elev=7, azim=az)
