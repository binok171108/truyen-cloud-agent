"""People, a robot, two puppies and small animals of the word-treasure book:  bpy311 cast_nguoi.py -- OUTDIR ba,me,...   (original designs of Cốm's world)
Speaking friends (nine kit bones): ba me bacu tanaka covi khach1 khach2 bin pixie puggie.  Little animals (own joints, face +z): kien khi gacon nghe."""
import people2
from people2 import *
from scipy.interpolate import PchipInterpolator
from taykhop import xuong, canhtay
ALL = ['ba', 'me', 'bacu', 'tanaka', 'covi', 'khach1', 'khach2', 'bin', 'pixie', 'puggie', 'kien', 'khi', 'gacon', 'nghe']
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = args[0] if args else '/tmp/nguoi'; ONLY = args[1].split(',') if len(args) > 1 else ALL
_lock = lock
def lock(pts, r0, r1=.002, n=4): return _lock(pts, r0, r1, n)
M = lambda s, p: (p[0] * s, p[1], p[2])
def flatc(P, c): return np.tile(hexrgb(c) if isinstance(c, str) else c, (len(P), 1))
def furry(a, b, seed=2, amt=.45, sc=150): return lambda P, n: mix(a, b, ss(nz3(P * np.array([1, .45, 1]), sc, seed, 2), .1, 1.0) * amt)

def _mesh_nhanh(self, p):
    """same as Fig._mesh, but only the blocks of the grid near the surface are worked out (four times faster)"""
    lo, hi = self._bounds(p); v = p['voxel']; q = 4; nb = np.ceil((hi - lo) / v / q).astype(int) + 1; n = nb * q
    g = [lo[i] + (np.arange(nb[i]) * q + (q - 1) / 2) * v for i in range(3)]; G = np.meshgrid(*g, indexing='ij'); dc = p['f'](np.stack([a.ravel() for a in G], 1)); act = np.nonzero(np.abs(dc) < q * v * .866 * 1.7 + .0015)[0]
    D = np.broadcast_to(dc.reshape(nb)[:, None, :, None, :, None], (nb[0], q, nb[1], q, nb[2], q)).astype(np.float32).copy(); ix = np.stack(np.unravel_index(act, nb), 1)
    o = np.stack(np.meshgrid(*[np.arange(q)] * 3, indexing='ij'), -1).reshape(-1, 3)
    for a in range(0, len(ix), 4000):
        b = ix[a:a + 4000]; P = lo + (b[:, None, :] * q + o[None]) * v; D[b[:, 0], :, b[:, 1], :, b[:, 2], :] = p['f'](P.reshape(-1, 3)).reshape(len(b), q, q, q)
    D = D.reshape(n); V_, F_, _, _ = measure.marching_cubes(D, 0.0, spacing=(v, v, v)); V_ = V_ + lo
    me = bpy.data.meshes.new(p['name']); me.from_pydata([B(r) for r in V_], [], F_[:, ::-1].tolist()); me.validate(); me.update(); ob = link(bpy.data.objects.new(p['name'], me)); activate(ob); smooth(ob, p['smooth'], .5)
    P = K(V(ob)); nn = K(N(ob)); s = p['f'](P[:400] + nn[:400] * v) - p['f'](P[:400] - nn[:400] * v)
    if np.mean(s) < 0: ob.data.flip_normals()
    return ob
Fig._mesh = _mesh_nhanh
# ═════════ people: head by people2.human (bigger eyes and smile), hair, body and clothes made here
EYE, MOUTH = [1.16], [1.0]
_eye, _mouth = people2.eye_parts, people2.mouth_part
people2.eye_parts = lambda F, cx, cy, rx, ry, *a, **k: _eye(F, cx, cy, rx * EYE[0], ry * EYE[0], *a, **k)
people2.mouth_part = lambda F, y, w, h, *a, **k: _mouth(F, y - .0025, .0160 * MOUTH[0], .0098 * MOUTH[0], *a, **k)
class Nguoi(Figure):
    toc = than = mat = None
    def hair(self, prims, col, c, f): super().hair(Nguoi.toc(c, f) if Nguoi.toc else prims, col, c, f)
    def build(self, strokes=None, **kw):
        self.k = .455; self.parts = [p for p in self.parts if p['bone'] in ('head', 'mouth', 'eyes')]
        if Nguoi.mat: h = self.parts[0]; h['color'] = Nguoi.mat(h['color'])
        Nguoi.than(self); return Fig_build(self, 78)
    def add(self, bone, prims, color, k=.007, disp=None, clip=None, **kw):      # any part: k = blend, disp = relief, clip = sdf that cuts
        n = len(self.parts); self.part(bone, prims, '#ffffff', **kw); p = self.parts[-1]; p['color'] = color; p['f'] = field(p['prims'], k=k, disp=disp, clip=clip); return p['name']
def Fig_build(F, q): b = Fig.build; Fig.build = lambda self, out: b(self, out, q); r = Figure.build(F, None); Fig.build = b; return r
people2.Figure = Nguoi
def nguoi(name, than, toc=None, mat=None, eyes=1.16, mouth=1.0, **kw):
    Nguoi.toc, Nguoi.than, Nguoi.mat = toc, than, mat; EYE[0], MOUTH[0] = eyes, mouth; people2.OUTP = OUT; return human(name, **kw)
CAP = lambda hy, f: [ell((0, hy + .026*f, -.012*f), .107*f, .088*f, .1*f)]
def lk(hy, f, pts, r0, r1=.002, s=1): return lock([(s * x * f, hy + y * f, z * f) for x, y, z in pts], r0 * f, r1)

def shell(prof, y0, y1, fold=None, kz=None):
    """a garment: rows (y, half width, half depth) from hem to neck; fold(angle, y) = extra radius"""
    a = np.array(sorted(prof)); X_, Z_ = PchipInterpolator(a[:, 0], a[:, 1]), PchipInterpolator(a[:, 0], a[:, 2])
    def f(P):
        y = np.clip(P[:, 1], a[0, 0], a[-1, 0]); rx, rz = X_(y), Z_(y)
        if fold is not None: e = fold(np.arctan2(P[:, 0], P[:, 2]), P[:, 1]); rx, rz = rx + e, rz + e
        r = np.sqrt((P[:, 0] / rx) ** 2 + (P[:, 2] / rz) ** 2); return np.maximum(np.maximum((r - 1) * np.minimum(rx, rz) * .85, P[:, 1] - y1), y0 - P[:, 1])
    return sdf(f)
AO_NAM = [(.140, .0640, .0540), (.175, .0620, .0525), (.215, .0600, .0505), (.260, .0640, .0510), (.292, .0650, .0470), (.312, .0560, .0410), (.326, .0400, .0350), (.338, .0290, .0300)]
AO_NU = [(.138, .0672, .0580), (.164, .0655, .0560), (.190, .0588, .0510), (.222, .0535, .0462), (.262, .0600, .0500), (.292, .0605, .0450), (.312, .0520, .0400), (.326, .0370, .0340), (.338, .0285, .0295)]
def fat(prof, kx, kz, y0=.13, y1=.27): return [(y, x * (1 + (kx - 1) * math.exp(-((y - .195) / .065) ** 2)), z * (1 + (kz - 1) * math.exp(-((y - .195) / .060) ** 2))) for y, x, z in prof]
def tayao(F, col, skin, kind='dai', sx=.064, cuff=None, sy=.300, al=.104, aw=.0215, k=1.0, inner=None):
    """arms with a sleeve (dai long, xan rolled to the elbow, ngan short, rong wide) and a mitten hand with a thumb; hands meet in front as in people2"""
    ex, ez, hx, hz = sx + al * .20, al * .24, sx + al * .12, al * .62
    for s, b in ((1, 'armA'), (-1, 'armB')):
        sh, el, ha = np.array((s * sx * .96, sy, 0)), np.array((s * ex, sy - al * .48, ez)), np.array((s * hx, sy - al * .90, hz)); at = lambda t: tuple(sh + (el - sh) * t) if t <= 1 else tuple(el + (ha - el) * (t - 1))
        d = (ha - el) / np.linalg.norm(ha - el); kw = dict(cull=False)
        if kind in ('dai', 'rong', 'bay'):
            e = {'dai': 1.72, 'bay': 1.45, 'rong': 1.62}[kind]; r1 = {'dai': .98, 'bay': 1.12, 'rong': 1.42}[kind]
            F.add(b, [cap(at(0), at(1), aw * 1.04, aw * .98), cap(at(1), at(e), aw * .98, aw * r1)], fabric(col), k=.008, **kw); c0, c1, cr = at(e + .02), at(e + .17), aw * r1 * 1.03
            F.add(b, [cyl(tuple(np.array(c0) + d * aw * r1 * .55), tuple(np.array(c0) + d * (aw * r1 * .55 + .010)), cr * .93, cr * .91)], fabric(cuff or col), k=.0, tris=220, **kw)
            if e < 1.6: F.add(b, [cap(at(1.3), tuple(ha), aw * .76, aw * .68)], F.skinf, tris=260, **kw)
        elif kind == 'xan':
            F.add(b, [cap(at(0), at(1), aw * 1.05, aw * 1.0)], fabric(col), tris=420, **kw); q = np.array(at(1.0)); F.add(b, [cap(at(.9), tuple(ha), aw * .80, aw * .68)], F.skinf, tris=360, **kw)
            F.add(b, [cyl(tuple(q + d * .003), tuple(q + d * .017), aw * 1.10, aw * 1.08)], fabric(cuff or col), tris=300, disp=lambda P: -.0010 * soft(np.abs((P - q) @ d - .010) - .0008, .0008), **kw)
        else:
            u = (el - sh) / np.linalg.norm(el - sh); q = np.array(at(.62)); F.add(b, [cap(at(0), at(.55), aw * 1.12, aw * 1.10)], fabric(col), tris=360, clip=lambda P, q=q, u=u: (P - q) @ u, **kw)
            F.add(b, [cyl(tuple(q - u * .002), tuple(q + u * .006), aw * 1.14, aw * 1.13)], fabric(cuff or col), tris=200, **kw); F.add(b, [cap(at(.3), at(1), aw * .82, aw * .80), cap(at(1), tuple(ha), aw * .80, aw * .68)], F.skinf, tris=420, **kw)
        w = ha + np.array([0, -.0050, .0030]); F.add(b, [ell(tuple(w), .0165 * k, .0180 * k, .0165 * k), ell(tuple(w + np.array([-s * .0015, -.0070, .0060]) * k), .0148 * k, .0125 * k, .0140 * k), cap(tuple(w + np.array([-s * .0090, .0040, .0080]) * k), tuple(w + np.array([-s * .0150, .0030, .0180]) * k), .0062 * k, .0052 * k)], F.skinf, k=.006, tris=360, **kw)
def aotay(F, H, col, cuff, aw=.0205, r1=.0188, bend=.014):
    """long sleeves for arms with elbows (taykhop): they bend with the arm"""
    for s, b in ((1, 'A'), (-1, 'B')):
        S, u, t, p = H.ben(s); at = lambda d: tuple(S + u * d); L = H.L1 + H.L2; x = lambda P, S=S, u=u: (P - S) @ u; wt = lambda P, b=b, x=x: (lambda e: {'tay' + b: 1 - e, 'kh' + b: e})(ss(x(P), H.L1 - bend, H.L1 + bend))
        F.add('arm' + b, [cap(at(0), at(H.L1), aw * 1.04, aw * .96), cap(at(H.L1), at(L - .0180), aw * .96, r1)], fabric(col), k=.008, clip=lambda P, x=x: x(P) - L + .0100, weights=wt, tris=900, cull=False, occl=False)
        F.add('kh' + b, [cyl(at(L - .0150), at(L - .0050), r1 * .98, r1 * .95)], fabric(cuff), k=.0, tris=220, cull=False, occl=False)
def quan(F, col, shoe, sole='#fff4e2', kind='pants', lx=.032, hp=.165, pw=.060, pd=.050, lw=.0275, sock=None, top=.186):
    """hips and two legs with shoes. kind pants | wide | skin (bare lower legs under a skirt)"""
    if kind != 'skin': F.add('spine', [ell((0, hp + .008, .001), pw, .036, pd)] + [cap((s * lx, hp - .008, 0), (s * lx * 1.03, hp * .80, .001), lw * 1.05, lw * 1.02) for s in (-1, 1)], fabric(col), clip=lambda P: P[:, 1] - top, k=.010)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x = s * lx; x1 = x * 1.05
        if kind == 'skin': F.add(b, [cap((x, hp * .62, 0), (x1, .030, .002), lw * .66, lw * .56)], F.skinf if not sock else (lambda P, n: over(F.skinf(P, n), sock, soft(P[:, 1] - .052, .0006))), tris=300, cull=False)
        else: r1 = lw * (1.02 if kind == 'wide' else .88); F.add(b, [cap((x, hp - .017, 0), (x1, .040, .002), lw, r1)], fabric(lambda P, n: over(flatc(P, col), mix(col, '#2a2030', .30 * np.ones(1))[0], soft(np.abs(P[:, 1] - .0365) - .0009, .0005) * .8)), tris=520, cull=False, clip=lambda P: .026 - P[:, 1])
        F.add(b, [ell((x1, .0190, .0100), .0225, .0190, .0330), ell((x1, .0230, -.0060), .0190, .0185, .0190)], lambda P, n: over(over(mix(shoe, '#ffffff', ss(n[:, 1], .5, 1) * .14), sole, soft(P[:, 1] - .0068, .0005)), mix(shoe, '#2a1c24', np.array([.45]))[0], soft(np.abs(P[:, 1] - .0085) - .0006, .0004) * .6), k=.012, clip=lambda P: -P[:, 1], tris=420, cull=False)
def chanvay(F, prof, y0, y1, color, folds=10, amp=.0028, lx=.035, voxel=.0021, tris=1100):
    """a skirt that follows both legs a little"""
    lo = y0; F.add('spine', [shell(prof, y0, y1, fold=lambda a, y: amp * np.sin(a * folds) * np.clip((y1 - y) / (y1 - y0), 0, 1))], color, tris=tris, voxel=voxel, clip=lambda P: (lambda r: .8 * (np.minimum(.012, np.maximum(0, .6 * (np.interp(y0, *map(np.array, zip(*[(a[0], a[1]) for a in sorted(prof)]))) - r))) + y0 - P[:, 1]))(np.hypot(P[:, 0], P[:, 2])))
    F.parts[-1]['weights'] = lambda P: (lambda t, r: {'spine': 1 - t, 'legA': t * r, 'legB': t * (1 - r)})(ss(-P[:, 1], -(y0 + (y1 - y0) * .75), -y0) * .45, ss(P[:, 0], -.03, .03))
def coao(F, base, pts, col, lift=.0032, edge=None, bone='spine', tris=200, z0=.0):
    """a flat piece of cloth lying on the front of part `base`: polygon in x, y (mirrored pieces: call twice)"""
    from people2 import np as _n; poly = np.array(pts, float)
    def shape(x, y): return claylib_poly(np.stack([x, y], 1), poly) - .0016
    def c(P, n): k = flatc(P, col); return over(k, edge, soft(np.abs(shape(P[:, 0], P[:, 1]) + .0030) - .0007, .0005)) if edge else k
    lo, hi = poly.min(0) - .006, poly.max(0) + .006; F.decal('manh', base, shape, c, lift=lift, bone=bone, tris=tris, density=1.4, voxel=.0012, box=((lo[0], lo[1], z0), (hi[0], hi[1], .12)))
import claylib
def claylib_poly(P2, poly): return claylib._poly_sdf(P2, poly)
def cuc(F, base, x, y, col, r=.0042, hole=True):
    F.decal('cuc', base, lambda a, b: np.hypot(a - x, b - y) - r, lambda P, n: over(over(flatc(P, col), '#ffffff', soft(np.hypot(P[:, 0] - x + r * .3, P[:, 1] - y - r * .35) - r * .28, .0004) * .8), mix(col, '#2a1c24', np.array([.5]))[0], soft(np.abs(np.hypot(P[:, 0] - x, P[:, 1] - y) - r * .85) - .0004, .0003) * .7), lift=.0022, bone='spine', tris=90, density=2, voxel=.0009, box=((x - r * 2, y - r * 2, 0), (x + r * 2, y + r * 2, .14)))
def daskin(F, skin): F.skinf = lambda P, n: mix(skin, '#f2a58c', ss(-n[:, 1], .1, 1) * .22)
def nhan(hy, f, col, old=True):     # soft smile lines and crow's feet for the old ones
    def w(c0):
        g = colfn(c0)
        def c(P, n):
            k = g(P, n); x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .02
            for s in (-1, 1):
                k = over(k, col, soft(seg2(x, y, [(s * .0170 * f, hy - .0270 * f), (s * .0245 * f, hy - .0360 * f), (s * .0265 * f, hy - .0470 * f)], .0009, .0004), .0005) * .7 * fr)
                for a, b in ((.004, .008), (-.003, -.002)): k = over(k, col, soft(seg2(x, y, [(s * .0590 * f, hy + a * f), (s * .0680 * f, hy + b * f)], .0008, .0004), .0005) * .6 * fr)
            return k
        return c
    return w

# ───────── first version of Ba (26 Dec), kept for reference: sky blue shirt with rolled sleeves
def ba_cu():
    SK, SH, SH1, WH = '#f6cda8', '#a4d2f6', '#6fa9de', '#f4faff'
    def toc(hy, f):
        H = CAP(hy, f) + [ell((-.012*f, hy + .088*f, .030*f), .078*f, .034*f, .062*f, (14, 0, 6))]
        for a, b, c, z in ((.052, -.012, .060, .070), (.046, -.036, .056, .070), (.040, -.060, .052, .062), (.048, -.082, .046, .042)): H += lk(hy, f, [(a, .092, .040), ((a + b) / 2, .088, z + .006), (b, c, z + .010)], .0190, .005)
        H += lk(hy, f, [(.052, .092, .036), (.076, .078, .054), (.088, .050, .044)], .0180, .005)
        for s in (-1, 1): H += [cap((s*.094*f, hy + .038*f, .018*f), (s*.098*f, hy + .004*f, .022*f), .0125*f, .008*f)]
        return H + [ell((0, hy - .012*f, -.060*f), .086*f, .056*f, .046*f)]
    def than(F):
        daskin(F, SK)
        def ao(P, n):
            x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > 0; c = flatc(P, SH); c = over(c, SH1, soft(np.abs(np.abs(x) - .0080) - .0005, .0004) * fr * (y < .318) * .8)
            return over(c, SH1, soft(np.abs(y - .1465) - .0005, .0004) * .7)
        b = F.add('spine', [shell(AO_NAM, .138, .336, fold=lambda a, y: .0010 * np.sin(a * 5 + 1) * np.clip((.20 - y) / .06, 0, 1))], fabric(ao), tris=1100); quan(F, '#46547c', '#8a5a40', pw=.058, pd=.049)
        F.add('spine', [shell([(.318, .0350, .0350), (.330, .0310, .0325), (.344, .0290, .0305)], .322, .343)], fabric(SH1), tris=260)
        for s in (-1, 1): coao(F, b, [(s*.003, .3290), (s*.034, .3330), (s*.040, .3130), (s*.021, .2950)], SH, lift=.0042, edge=SH1)
        coao(F, b, [(.016, .276), (.044, .276), (.044, .250), (.030, .243), (.016, .250)], SH, lift=.0022, edge=SH1)
        for y in (.287, .258, .229, .200, .171): cuc(F, b, 0, y, '#fffaf0', .0036)
        tayao(F, SH, SK, 'xan', cuff='#8cc2ee')
    return nguoi('ba', than, toc, skin=SK, hair='short', hair_col='#3b3038', eye='#3a2826')

# ───────── first version of Mẹ (26 Dec), kept for reference: hair tied low, coral blouse
def me_cu():
    SK, CO, CO1, CR = '#fad6b8', '#ff8f7c', '#e0665c', '#fff3e2'
    def toc(hy, f):
        H = CAP(hy, f)
        for s in (-1, 1): H += lk(hy, f, [(.004, .108, .030), (.040, .092, .066), (.074, .058, .062), (.092, .016, .038)], .0190, .008, s) + lk(hy, f, [(.010, .110, .020), (.062, .092, .046), (.094, .050, .034), (.098, .004, .014)], .0200, .010, s) + lk(hy, f, [(.088, .022, .046), (.096, -.016, .046), (.092, -.050, .046)], .0085, .002, s)
        H += [ell((0, hy - .018*f, -.052*f), .092*f, .060*f, .052*f), ell((0, hy - .062*f, -.074*f), .044*f, .030*f, .030*f)]
        return H
    def than(F):
        daskin(F, SK); hy, f = .425, .92
        dark, hi = mix('#3a2e3a', '#2a1a34', np.array([.42]))[0], mix('#3a2e3a', '#fff4e0', np.array([.45]))[0]
        F.add('head', lk(hy, f, [(0, -.066, -.088), (.004, -.120, -.108), (-.004, -.180, -.104), (.006, -.236, -.096)], .0290, .004) + lk(hy, f, [(-.012, -.080, -.090), (-.020, -.140, -.100), (-.012, -.206, -.094)], .0180, .003), hair_paint('#3a2e3a', dark, hi, (0, hy + .02, -.09), 22, (.05, .20), 4, .42), k=.010, tris=620, cull=False)
        F.add('head', bow((0, hy - .070*f, -.121*f), .034, .022, .0075, yaw=180), lambda P, n: mix('#fff6e6', '#f7c6a8', ss(-n[:, 1], -.1, 1) * .7), k=.004, tris=420, voxel=.0014, cull=False)
        def hoa(P):
            u, v = np.arctan2(P[:, 0], P[:, 2]) * .056 / .030, P[:, 1] / .028; r = np.floor(v); du = (u + .5 * (r % 2)) % 1 - .5; dv = v % 1 - .5; X, Y = du * .030, dv * .028; a = np.arctan2(Y, X); q = np.hypot(X, Y); return q - .0040 * (.72 + .28 * np.cos(a * 5)), q
        def ao(P, n): d, q = hoa(P); y = P[:, 1]; c = flatc(P, CO); c = over(c, CR, soft(d, .0005) * (y < .318)); c = over(c, '#ffc94f', soft(q - .0012, .0004) * (y < .318)); return over(c, CR, soft(np.abs(y - .1440) - .0014, .0004))
        b = F.add('spine', [shell(AO_NU, .138, .333, fold=lambda a, y: .0024 * np.sin(a * 9) * np.clip((.185 - y) / .045, 0, 1))], fabric(ao), tris=1200)
        quan(F, '#5f8fae', '#fff0dc', sole='#e8a27c', pw=.0555, pd=.0470, top=.172, kind='wide', lw=.0270)
        for s in (-1, 1): F.decal('coao', b, lambda x, y, s=s: np.maximum(e2(x, y, s * .0190, .3140, .0190, .0150, s * 24), -s * x - .0000), lambda P, n: over(flatc(P, CR), '#f3cdb0', soft(np.abs(e2(P[:, 0], P[:, 1], s * .0190, .3140, .0190, .0150, s * 24) + .0026) - .0006, .0004)), lift=.0040, bone='spine', tris=200, density=1.5, voxel=.0012, box=((-.045, .290, 0), (.045, .345, .08)))
        F.add('spine', [shell([(.318, .0370, .0345), (.330, .0330, .0330), (.342, .0300, .0310)], .324, .340)], fabric(CR), tris=240)
        for y in (.284, .258, .232, .206): cuc(F, b, 0, y, '#fff6e6', .0034)
        tayao(F, CO, SK, 'bay', sx=.060, cuff=CR, aw=.0200, k=.95)
    return nguoi('me', than, toc, skin=SK, hair='long', hair_col='#3a2e3a', eye='#3a2422', blush='#ff9c98')

# ───────── a wide warm smile with a band of white teeth (Ba, Mẹ)
def cuoi(F, y, w, h, *a, base='head', **k):
    y += .0025; w, h = w * CUOI[0], h * CUOI[1]
    def shape(x, yy): return np.maximum(e2(x, yy, 0, y, w, h), yy - (y + h * .10) - (x / w) ** 2 * h * .60)
    def col(P, n):
        x, yy = P[:, 0], P[:, 1]; c = flatc(P, '#8e3346'); c = over(c, '#f08a94', soft(e2(x, yy, 0, y - h * 1.02, w * .62, h * .52), .0004)); top = y + h * .10 + (x / w) ** 2 * h * .60
        c = over(c, '#fffdf6', soft(np.maximum(top - .0002 - yy - h * CUOI[2], np.abs(x) - w * .93), .0003)); return over(c, '#7a3040', ss(shape(x, yy), -.0010, -.0002))
    F.decal('mouth', base, shape, col, lift=.0011, bone='mouth', tris=170, box=((-w * 1.5, y - h * 1.6, .02), (w * 1.5, y + h * 1.8, .24)))
CUOI = [1., 1., .6]; HX = .12
def ctay(F, s, at_, r, col, mat=None, w=.0040):
    """a thin band round the wrist (watch strap, bracelet): s = side, at_ = how far down the forearm (0..1), mat = colours of a watch face"""
    sx, sy, al = F.tayp; ex, ez, hx, hz = sx + al * .20, al * .24, sx + al * HX, al * .62; el, ha = np.array((s * ex, sy - al * .48, ez)), np.array((s * hx, sy - al * .90, hz)); d = (ha - el) / np.linalg.norm(ha - el); c = el + (ha - el) * at_; b = 'armA' if s > 0 else 'armB'
    F.add(b, [cyl(tuple(c - d * w), tuple(c + d * w), r, r, n=18)], col, k=.0, tris=200, voxel=.0012, cull=False)
    if mat:
        o = np.array([s * .55, .62, .56]); o = o - d * (o @ d); o /= np.linalg.norm(o); q = c + o * r * .96
        F.add(b, [cyl(tuple(q - o * .0010), tuple(q + o * .0036), .0098, .0092, n=20)], lambda P, n: (lambda v: over(over(flatc(P, mat[0]), mat[1], soft(v - .0072, .0004)), '#fff6dc', soft(np.minimum(v - .0012, np.abs(v - .0056) - .0005), .0003) * .9))(np.linalg.norm((P - q) - ((P - q) @ o)[:, None] * o, axis=1)), k=.0, tris=220, voxel=.0010, cull=False)
def coco(F, col, rib, r=.0385):      # round neck of a T-shirt
    F.add('spine', [shell([(.314, r + .0035, r + .0005), (.326, r - .0020, r - .0035), (.340, r - .0075, r - .0070)], .3160, .3335)], lambda P, n: mix(col, rib, .35 + .30 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 60)), tris=300)

# ───────── Ba: crew cut with short sides, thin round-square glasses, big smile, mustard T-shirt with a small star, black watch
def ba():
    SK, SH, SH1, NV = '#f5cba4', '#f0bf3e', '#d39a28', '#4c4a86'; CUOI[:] = [2.05, 1.62, .72]; hy, f = .425, .92
    def toc(hy, f):
        H = [ell((0, hy + .030*f, -.015*f), .1000*f, .0785*f, .0930*f), ell((0, hy + .074*f, .010*f), .0700*f, .0330*f, .0620*f), ell((0, hy - .004*f, -.050*f), .0850*f, .0540*f, .0490*f)]
        for i, x in enumerate(np.linspace(-.058, .058, 9)): z = .072 - abs(x) * .32; H += lk(hy, f, [(x * .96, .078 - abs(x) * .16, z - .012), (x, .093 - abs(x) * .20, z + (.003 if i % 2 else .000))], .0112, .0050)       # short brushed-up front
        return H
    def than(F):
        daskin(F, SK); F.tayp = (.064, .300, .104)
        F.parts[0]['prims'] = F.parts[0]['prims'] + [ell((s*.040*f, hy - .040*f, .040*f), .050*f, .040*f, .046*f) for s in (-1, 1)] + [ell((0, hy - .062*f, .036*f), .054*f, .034*f, .046*f)]        # full cheeks and chin
        h = next(p for p in F.parts[1:] if p.get('disp') is not None); c0 = h['color']
        def phai(P, n):      # the sides are clipped short: skin shows through towards the ears
            t = ss(-(P[:, 1] - hy) / f, -.070, .000) * np.maximum(ss(np.abs(P[:, 0]) / f, .046, .080), ss(-(P[:, 1] - hy) / f, -.030, .030) * .8); return mix(c0(P, n), '#a98372', t * .70)
        h['color'] = phai
        def ao(P, n):
            x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > 0; c = mix(SH, SH1, ss(nz3(P * np.array([1, .6, 1]), 60, 4, 2), .1, 1.) * .22); X, Y = x, y - .2440; a = np.arctan2(X, Y); r = np.hypot(X, Y); k = np.cos((a + math.pi / 5) % (2 * math.pi / 5) - math.pi / 5)
            c = over(c, NV, soft(r * (.62 + .38 * np.cos(a * 5) * -1 * -1) / .62 * .62 - .0102 * (.80 + .20 * np.cos(a * 5)), .0005) * fr * 0)
            for q in range(5):
                t = q * 2 * math.pi / 5; tip, b0, b1 = (math.sin(t) * .0175, math.cos(t) * .0175), t - .62, t + .62; c = over(c, NV, soft(seg2(X, Y, [(0, 0), (tip[0] * .62, tip[1] * .62), tip], .0062, .0016), .0005) * fr)
            for w in (-1, 1): c = over(c, NV, soft(seg2(X, Y, [(w * .0240, -.0165), (w * .0120, -.0235), (0, -.0252)], .0013, .0013), .0004) * fr)
            return over(c, SH1, soft(np.abs(y - .1455) - .0005, .0004) * .8)
        F.add('spine', [shell([(y, x * 1.03, z * 1.05) for y, x, z in AO_NAM], .138, .334, fold=lambda a, y: .0012 * np.sin(a * 5 + 1) * np.clip((.20 - y) / .06, 0, 1))], ao, tris=1100); coco(F, SH, SH1)
        quan(F, '#4a4756', '#f7f2ea', sole='#cfd6e6', pw=.0585, pd=.0495)
        tayao(F, SH, SK, 'ngan', cuff=SH1); ctay(F, 1, .66, .0182, '#3c3947', ('#3c3947', '#5b6a9a'), w=.0046)
        # glasses: thin dark frames, a little square, following the face
        g = []; X0, RX, RY = .0372*f, .0275*f, .0245*f; zf = lambda x: .1045*f - (x / f) ** 2 * 5.2 * f
        for s in (-1, 1):
            P_ = [(s * X0 + RX * np.sign(math.cos(t)) * abs(math.cos(t)) ** .72, hy - .0035*f + RY * np.sign(math.sin(t)) * abs(math.sin(t)) ** .72) for t in np.linspace(0, 2 * math.pi, 21)]; g += [cap((a[0], a[1], zf(a[0])), (b[0], b[1], zf(b[0])), .00165*f) for a, b in zip(P_, P_[1:])]
            e = s * (X0 + RX); g.append(cap((e, hy + .006*f, zf(e)), (s*.0985*f, hy + .010*f, .010*f), .00165*f))
        g.append(cap((-.0100*f, hy + .004*f, zf(.0100*f)), (.0100*f, hy + .004*f, zf(.0100*f)), .0017*f)); F.detail('head', g, '#3b3540', voxel=.0009); F.parts[-1]['tris'] = 900
    people2.mouth_part, m0 = cuoi, people2.mouth_part
    try: return nguoi('ba', than, toc, skin=SK, hair='short', hair_col='#38303a', eye='#3a2826', eyes=.98)
    finally: people2.mouth_part = m0

# ───────── Mẹ: long straight dark brown hair with a side parting, gentle smile, soft black T-shirt, thin gold bracelet
def me():
    SK, DE, DE1 = '#fad7b9', '#4a4655', '#736c84'; CUOI[:] = [1.85, 1.45, .68]; hy, f = .425, .92; HC = '#5c3f36'
    def toc(hy, f):
        H = CAP(hy, f); p = .026      # the parting
        for a, b, c, z in ((.020, -.020, -.060, .078), (.014, -.044, -.084, .056), (.004, -.062, -.098, .030)): H += lk(hy, f, [(p + a * .3, .110, .022), ((a + b) / 2 - .012, .092, z - .010), (b - .020, .070, z - .006), (c - .004, .022, z * .52)], .0180, .010)
        for b, c, z in ((.056, .088, .062), (.070, .098, .036)): H += lk(hy, f, [(p + .006, .110, .022), (b - .006, .090, z - .012), (b + .016, .066, z - .012), (c + .004, .020, z * .55)], .0175, .010)
        for s in (-1, 1): H += [cap((s*.090*f, hy + .044*f, .020*f), (s*.096*f, hy - .020*f, .016*f), .0200*f, .0200*f), cap((s*.096*f, hy - .020*f, .014*f), (s*.098*f, hy - .125*f, .012*f), .0205*f, .0185*f), cap((s*.080*f, hy + .010*f, -.040*f), (s*.088*f, hy - .125*f, -.038*f), .0330*f, .0310*f), cap((s*.099*f, hy + .020*f, -.012*f), (s*.100*f, hy - .115*f, -.012*f), .0205*f, .0205*f)]
        return H + [ell((0, hy - .020*f, -.056*f), .0960*f, .0800*f, .0480*f), ell((0, hy - .095*f, -.060*f), .0960*f, .0860*f, .0330*f)]
    def than(F):
        daskin(F, SK); F.tayp = (.060, .300, .104)
        F.parts[0]['prims'] = F.parts[0]['prims'] + [ell((s*.034*f, hy - .040*f, .040*f), .046*f, .038*f, .044*f) for s in (-1, 1)]
        dark, hi = mix(HC, '#2a1a34', np.array([.42]))[0], mix(HC, '#fff0d8', np.array([.42]))[0]; L = []
        for s in (-1, 1):       # straight lengths: in front of the shoulders and down the back
            L += lk(hy, f, [(.094, -.040, .008), (.096, -.110, .012), (.093, -.155, .022), (.084, -.200, .032)], .0195, .0060, s) + lk(hy, f, [(.086, -.050, -.032), (.090, -.140, -.034), (.086, -.236, -.040)], .0285, .0110, s) + lk(hy, f, [(.048, -.050, -.054), (.050, -.150, -.058), (.047, -.244, -.058)], .0330, .0130, s)
        L += lk(hy, f, [(0, -.050, -.058), (.001, -.150, -.062), (0, -.248, -.062)], .0340, .0140)
        F.add('head', L, hair_paint(HC, dark, hi, (.020, hy + .10, -.02), 30, (.02, .16), 4, .30), k=.010, tris=1150, cull=False, voxel=.0024)
        def ao(P, n): y = P[:, 1]; c = mix(DE, DE1, ss(nz3(P * np.array([1, .6, 1]), 60, 7, 2), .1, 1.) * .30); return over(c, DE1, soft(np.abs(y - .1440) - .0006, .0004) * .9)
        F.add('spine', [shell(AO_NU, .138, .333, fold=lambda a, y: .0016 * np.sin(a * 7) * np.clip((.185 - y) / .045, 0, 1))], ao, tris=1100); coco(F, DE, DE1, r=.0365)
        quan(F, '#6b6684', '#fff0dc', sole='#e8a27c', pw=.0555, pd=.0470, top=.172, kind='wide', lw=.0270)
        tayao(F, DE, SK, 'ngan', sx=.060, cuff=DE1, aw=.0200, k=.95); ctay(F, -1, .70, .0158, '#ffc94a', w=.0013)
    people2.mouth_part, m0 = cuoi, people2.mouth_part
    try: return nguoi('me', than, toc, skin=SK, hair='long', hair_col=HC, eye='#40281f', blush='#ff9c98', eyes=1.08)
    finally: people2.mouth_part = m0

# ───────── Bà cụ: silver bun, brown áo bà ba, checked khăn rằn
def bacu():
    SK, NA, NA1 = '#eec39c', '#a5694a', '#7c4a38'
    def toc(hy, f):
        H = CAP(hy, f)
        for s in (-1, 1): H += lk(hy, f, [(.002, .108, .032), (.040, .094, .064), (.076, .060, .058), (.094, .018, .030)], .0180, .008, s) + lk(hy, f, [(.006, .112, .010), (.060, .092, .036), (.096, .046, .020), (.096, .004, -.006)], .0200, .012, s)
        return H + [ell((0, hy - .010*f, -.056*f), .088*f, .058*f, .050*f)]
    def than(F):
        daskin(F, SK); hy, f = .425, .92; a = '#ded8dc'
        F.add('head', [ell((0, hy + .046*f, -.120*f), .046*f, .044*f, .034*f)], lambda P, n: (lambda t: mix(mix('#e6e0e2', '#b3a9b6', ss(np.sin(t), .0, 1) * .8), '#ffffff', ss(n[:, 1], .4, 1) * .6))(np.arctan2(P[:, 0], P[:, 1] - hy - .046*f) * 2 + np.hypot(P[:, 0], P[:, 1] - hy - .046*f) * 420), tris=420, cull=False)
        F.add('head', [cap((-.056, hy + .064*f, -.112), (.056, hy + .036*f, -.112), .0032, .0026), ball((-.058, hy + .0645*f, -.112), .0068)], lambda P, n: mix('#4aa88c', '#b8f0d4', ss(n[:, 1], 0, 1)), tris=200, voxel=.0014, cull=False)
        def ao(P, n):
            x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > 0; c = flatc(P, NA); c = over(c, NA1, soft(np.abs(x) - .0007, .0004) * fr * .9); c = over(c, NA1, soft(np.abs(y - .1380) - .0006, .0004) * .8); c = over(c, NA1, soft(np.maximum(np.abs(x), 0) * 0 + np.abs(np.abs(P[:, 2]) - .0000) - .0010, .0005) * (y < .165)); return c
        b = F.add('spine', [shell([(.126, .0660, .0565), (.150, .0645, .0555)] + [(y, x * 1.02, z * 1.02) for y, x, z in AO_NU[2:]], .126, .334)], fabric(ao), tris=1100)
        quan(F, '#3d3a4c', '#8a6248', sole='#e8c89c', pw=.0555, pd=.0470, kind='wide', lw=.0270, top=.168)
        for s in (-1, 1): coao(F, b, [(s*.014, .186), (s*.042, .186), (s*.042, .156), (s*.014, .156)], '#b37654', lift=.0026, edge=NA1)
        for y in (.262, .236, .210, .184, .158): cuc(F, b, 0, y, '#f0d2a0', .0034)
        def ran(P, n):
            a = np.arctan2(P[:, 0], P[:, 2]) * .052; u = np.where(P[:, 1] > .292, a, P[:, 0]); v = np.where(P[:, 1] > .292, (P[:, 1] - .28) * .9 + np.hypot(P[:, 0], P[:, 2]) * .8, P[:, 1]); q = .0118; A, B_ = ((u / q) % 1 < .5), ((v / q) % 1 < .5); return mix('#fffdf6', '#3f3a50', (A * .5 + B_ * .5) * .94)
        F.add('spine', [ring((0, .3230, .001), .0420, .0135, n=26), ring((0, .3080, .004), .0480, .0110, n=26)], ran, k=.008, tris=900, cull=False, density=1.3)
        F.add('spine', [box((.0185, .2720, .0610), .0130, .0330, .0050, .004, (4, 8, 4)), box((-.0060, .2800, .0600), .0120, .0240, .0048, .004, (4, -6, -8)), ell((.0060, .3040, .0540), .0150, .0120, .0100)], ran, k=.005, tris=520, voxel=.0015, cull=False, density=1.4)
        tayao(F, NA, SK, 'rong', sx=.060, cuff=NA1, aw=.0195, k=.95)
    return nguoi('bacu', than, toc, nhan(.425, .92, '#c98660'), age='old', skin=SK, hair='bun', hair_col='#d6d0d6', eye='#4a3630', eyes=1.06, blush='#f59a90')

# ───────── Bác Tanaka: round noodle cook, twisted white headband, navy happi with waves
def tanaka():
    SK, NV, NV1, WH = '#f7cfac', '#3c5c9e', '#28407c', '#fffaf0'
    def toc(hy, f):
        H = CAP(hy, f) + [ell((0, hy - .010*f, -.058*f), .088*f, .056*f, .048*f)]
        for k in range(6): x = (-.062 + k * .0248); H += lk(hy, f, [(x * .7, .100, .040), (x, .082, .070), (x * 1.08, .064, .074)], .0165, .007)
        for s in (-1, 1): H += [cap((s*.095*f, hy + .036*f, .016*f), (s*.099*f, hy - .006*f, .020*f), .0125*f, .009*f)]
        return H
    def than(F):
        daskin(F, SK); hy, f = .425, .92; T = rotm((-8, 0, 0)); O = np.array([0, hy + .058*f, -.006*f])
        def bang(P): q = (P - O) @ T; a = np.arctan2(q[:, 0], q[:, 2]); return (np.hypot(np.sqrt((q[:, 0] / .108) ** 2 + (q[:, 2] / .103) ** 2) * .1055 - .1000, q[:, 1]) - .0098 - .0018 * np.sin(a * 22 + q[:, 1] * 190)) * .8
        F.add('head', [sdf(bang)], lambda P, n: (lambda q: mix('#ffffff', '#b9c4dc', ss(-np.sin(np.arctan2(q[:, 0], q[:, 2]) * 22 + q[:, 1] * 190), .35, 1.) * .75))((P - O) @ T), tris=900, cull=False)
        F.add('head', bow((.052, hy + .066*f, .083*f), .022, .013, .0055, yaw=32, tails=True), lambda P, n: mix('#ffffff', '#cfd8ea', ss(-n[:, 1], -.1, 1) * .8), k=.004, tris=380, voxel=.0014, cull=False)
        for s in (-1, 1): F.add('head', lk(hy, f, [(0, -.0270, .103), (.0110, -.0285, .102), (.0230, -.0355, .094)], .0068, .0022, s), lambda P, n: mix('#c9c4cc', '#f4f0f2', ss(n[:, 1], 0, 1)), k=.003, tris=170, voxel=.0012, cull=False, occl=False)
        pr = fat([(.118, .0680, .0580), (.140, .0680, .0580)] + AO_NAM[1:], 1.20, 1.30)
        mo = lambda y: .0050 + np.clip((y - .200) / .13, 0, 1) * .0300          # half opening of the happi
        def ao(P, n):
            x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > 0; c = flatc(P, NV); a = np.arctan2(x, P[:, 2]) * .070; u, v = a / .0220, (y - .118) / .0100; w = np.zeros(len(P))
            for r in (0, 1, 2): uu = (u + .5 * (r % 2)) % 1 - .5; d = np.hypot(uu * .0220, (v - r) * .0100); m = (d < .0112) & (v > r); w = np.where(m, np.maximum(soft(np.abs(d - .0098) - .0010, .0005), np.maximum(soft(np.abs(d - .0058) - .0010, .0005), 0)), w)
            c = over(c, '#dcecff', w * (y < .1420)); bk = P[:, 2] < 0; R_ = np.hypot(x, y - .262)
            c = over(c, WH, soft(R_ - .0240, .0006) * bk); X, Y = x, y - .262; c = over(c, '#e8604e', soft(np.maximum(np.hypot(X, Y - .0010) - .0150, Y - .0000), .0005) * bk); c = over(c, NV, soft(np.maximum(np.abs(X) - .0060, np.abs(Y + .0155) - .0016), .0005) * bk)
            for k in (-1, 0, 1): c = over(c, NV, soft(seg2(X, Y, [(k * .0070 - .0015, .0045), (k * .0070 + .0015, .0085), (k * .0070 - .0010, .0130)], .0011), .0004) * bk)
            c = over(c, WH, soft(np.abs(x) - mo(y), .0006) * fr); return c
        b = F.add('spine', [shell(pr, .118, .336)], fabric(ao, .22), tris=1300); Pz = PchipInterpolator(*np.array([(y, z) for y, x, z in pr]).T); Px = PchipInterpolator(*np.array([(y, x) for y, x, z in pr]).T)
        def nep(x, y): return np.maximum(np.abs(np.abs(x) - mo(y) - .0062) - .0062, np.maximum(y - .334, .1200 - y))
        F.decal('nep', b, nep, lambda P, n: over(flatc(P, '#fffaf0'), NV, soft(np.abs(np.abs(P[:, 0]) - mo(P[:, 1]) - .0062) - .0012, .0004)), lift=.0040, bone='spine', tris=640, density=1.4, voxel=.0014, box=((-.05, .112, 0), (.05, .34, .10)))
        F.add('spine', [sdf(lambda P: (lambda y: np.maximum(np.abs((np.sqrt((P[:, 0] / Px(y)) ** 2 + (P[:, 2] / Pz(y)) ** 2) - 1) * Pz(y) * .9 - .0036) - .0030, np.abs(P[:, 1] - .1880) - .0095))(np.clip(P[:, 1], .12, .33)))], lambda P, n: over(flatc(P, '#e8604e'), '#ffb08c', soft(np.abs(P[:, 1] - .1880) - .0012, .0005)), tris=460, cull=False)
        F.add('spine', [box((.0100, .1830, float(Pz(.188)) + .0062), .0130, .0085, .0050, .004, (0, 0, 0)), box((.0040, .1670, float(Pz(.17)) + .0060), .0050, .0150, .0030, .002, (-6, 0, -10)), box((.0170, .1680, float(Pz(.17)) + .0055), .0050, .0130, .0030, .002, (-6, 0, 10))], '#f0705c', k=.003, tris=300, voxel=.0014, cull=False)
        quan(F, '#e9dcc6', '#6a5a78', sole='#fff4e2', pw=.064, pd=.055, lw=.0290, lx=.034, top=.172)
        tayao(F, NV, SK, 'rong', sx=.067, cuff='#fffaf0', aw=.0215, k=1.04)
    def mat(c0): return nhan(.425, .92, '#d99a78')(c0)
    return nguoi('tanaka', than, toc, mat, age='old', skin=SK, hair='short', hair_col='#b9b2bc', eye='#3f2c2c', stout=1.2, eyes=1.06, mouth=.92, blush='#ff9a90')

# ───────── Cô gái mất ví: chestnut bob with a clip, mustard cardigan, long plum skirt
def covi():
    SK, MU, MU1, CR = '#fbdabf', '#f2b03c', '#cf8428', '#fff7ea'
    def toc(hy, f):
        H = CAP(hy, f) + [ell((s*.090*f, hy - .022*f, -.004*f), .027*f, .064*f, .048*f, (0, 0, s * -4)) for s in (-1, 1)] + [ell((0, hy - .022*f, -.058*f), .090*f, .066*f, .048*f)]
        for a, b, c, z in ((.034, .004, .044, .084), (.026, -.022, .040, .084), (.020, -.046, .038, .076), (.016, -.068, .036, .062)): H += lk(hy, f, [(a, .092, .038), ((a + b) / 2 - .006, .080, z - .006), (b, c, z + .008)], .0172, .006)
        H += lk(hy, f, [(.036, .092, .034), (.066, .076, .058), (.086, .040, .056)], .0180, .007)
        for s in (-1, 1): H += lk(hy, f, [(.092, .030, .040), (.100, -.020, .042), (.090, -.070, .046)], .0135, .003, s)
        return H
    def than(F):
        daskin(F, SK); hy, f = .425, .92; F.add('head', [cap((.066, hy + .070*f, .062*f), (.084, hy + .050*f, .048*f), .0050, .0050)], '#ff7f8c', tris=130, voxel=.0012, cull=False)
        mo = lambda y: .0070 + np.clip((y - .215) / .11, 0, 1) * .0230
        def ao(P, n):
            x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > 0; rib = .5 + .5 * np.sin(np.arctan2(x, P[:, 2]) * 46); c = mix(MU, MU1, rib * (.12 + .45 * soft(y - .1520, .0006))); v = over(flatc(P, CR), '#e6d6cc', soft(np.abs(x) - .0006, .0004) * .9); m = soft(np.abs(x) - mo(y), .0006) * fr; return c * (1 - m[:, None]) + v * m[:, None]
        b = F.add('spine', [shell(AO_NU, .140, .334)], fabric(ao, .22), tris=1200)
        F.decal('nep', b, lambda x, y: np.maximum(np.abs(np.abs(x) - mo(y) - .0046) - .0046, np.maximum(y - .332, .1420 - y)), lambda P, n: mix(MU, MU1, (.5 + .5 * np.sin(P[:, 1] * 900)) * .35), lift=.0034, bone='spine', tris=560, density=1.3, voxel=.0014, box=((-.045, .134, 0), (.045, .34, .09)))
        F.add('spine', [shell([(.318, .0370, .0345), (.330, .0325, .0325), (.344, .0290, .0305)], .322, .343)], fabric(CR), tris=240)
        for s in (-1, 1): coao(F, b, [(s*.001, .3270), (s*.022, .3310), (s*.025, .3170), (s*.012, .3070)], CR, lift=.0048, edge='#e2c8bc', tris=150)
        for s in (-1, 1): coao(F, b, [(s*.026, .188), (s*.048, .188), (s*.048, .162), (s*.026, .162)], MU, lift=.0030, edge=MU1)
        for y in (.196, .172, .150): cuc(F, b, .0118, y, '#8a4f2c', .0036)
        VA, VA1 = '#8f6fb8', '#6f519a'
        def vay(P, n): a = np.arctan2(P[:, 0], P[:, 2]); c = mix(VA, VA1, ss(-np.sin(a * 11), .0, 1.) * .5); return over(over(c, '#ffd9ec', soft(np.abs(P[:, 1] - .0560) - .0018, .0005)), '#ffd9ec', soft(np.abs(P[:, 1] - .0500) - .0007, .0004))
        chanvay(F, [(.038, .0920, .0830), (.070, .0860, .0770), (.110, .0740, .0660), (.150, .0590, .0510), (.175, .0520, .0450)], .038, .175, vay, folds=11, amp=.0034)
        quan(F, SK, '#c8604c', sole='#fff0dc', kind='skin', lw=.0270, sock='#fffaf0')
        H = xuong(F, (.0560, .3000, 0), .0590, .0550, ab=25, k=.96); aotay(F, H, MU, MU1); canhtay(F, H, F.skinf, r=(.0130, .0120, .0092))
    return nguoi('covi', than, toc, skin=SK, hair='bob', hair_col='#7a4c3a', eye='#5a3a26', blush='#ff9ea0')

# ───────── Khách 1: a cheerful man with a green cap and a checked shirt
def khach1():
    SK, A, B1, C_ = '#e2ab80', '#fff4e0', '#ef7c5a', '#4aa67c'
    def toc(hy, f): return CAP(hy, f) + [ell((0, hy - .012*f, -.058*f), .088*f, .056*f, .046*f)] + [cap((s*.094*f, hy + .036*f, .020*f), (s*.099*f, hy - .010*f, .022*f), .0135*f, .008*f) for s in (-1, 1)]
    def than(F):
        daskin(F, SK); hy, f = .425, .92; T = rotm((-6, 0, 0)); O = np.array([0, hy + .046*f, -.006*f]); w = lambda p: tuple(O + T @ np.array(p, float)); loc = lambda P: (P - O) @ T
        def mu(P, n):
            q = loc(P); a = np.arctan2(q[:, 0], q[:, 2]); c = flatc(P, C_); c = over(c, '#2f7f60', soft(np.abs(np.sin(a * 3)) * .1 - .0016 - q[:, 1] * 0, .0012) * .6); fr = q[:, 2] > .05; r = np.hypot(q[:, 0], q[:, 1] - .036); th = np.arctan2(q[:, 1] - .036, q[:, 0])
            c = over(c, '#fff4d8', soft(r - .0220, .0007) * fr); c = over(c, '#ffb43c', soft(r - .0095, .0006) * fr); return over(c, '#ffb43c', soft(np.maximum(np.abs(r - .0148) - .0026, np.abs(((th / 6.2832 * 8) % 1) - .5) * r * .78 - .0016), .0005) * fr)
        F.add('head', [ell(w((0, .012, 0)), .1040, .0800, .1000)], mu, clip=lambda P: -loc(P)[:, 1] - .004, tris=1000, density=1.2, cull=False); F.add('head', [ball(w((0, .0925, 0)), .0080)], '#2f7f60', tris=110, cull=False, voxel=.0014)
        F.add('head', [sdf(lambda P: (lambda q: np.maximum(np.abs((np.sqrt((q[:, 0] / .1035) ** 2 + (q[:, 2] / .0995) ** 2) - 1) * .1 - .0004) - .0034, np.abs(q[:, 1] - .0060) - .0085) * .85)(loc(P)))], fabric('#3a9470'), tris=560, voxel=.0017, cull=False)
        def luoi(P): q = loc(P); x, y, z = q[:, 0], q[:, 1] + (q[:, 0] / .075) ** 2 * .018 + np.clip(q[:, 2] - .085, 0, 1) * .22, q[:, 2]; return np.maximum(np.maximum(np.sqrt((x / .076) ** 2 + ((z - .070) / .078) ** 2) - 1, 0) * .05 + np.minimum(np.sqrt((x / .076) ** 2 + ((z - .070) / .078) ** 2) - 1, 0) * .05, np.abs(y - .0020) - .0046) * .8
        F.add('head', [sdf(luoi)], lambda P, n: (lambda q: over(flatc(P, '#3a9470'), '#2b7458', soft(np.abs(np.sqrt((q[:, 0] / .076) ** 2 + ((q[:, 2] - .070) / .078) ** 2) - .88) - .010, .006) * .8))(loc(P)), tris=560, voxel=.0016, cull=False)
        def ca(P, n):
            a = np.where(np.abs(P[:, 0]) > 1, 0, np.arctan2(P[:, 0], P[:, 2]) * .062); y = P[:, 1]; q = .0210; u, v = (a / q + .5) % 1, (y / q) % 1; k = soft(np.abs(u - .5) - .20, .02) * .5 + soft(np.abs(v - .5) - .20, .02) * .5; c = mix(A, B1, k * .92); return over(c, '#8a4a3c', soft(np.abs(np.abs(P[:, 0]) - .0080) - .0005, .0004) * (P[:, 2] > 0) * .55)
        pr = fat(AO_NAM, 1.07, 1.10); b = F.add('spine', [shell(pr, .136, .336)], fabric(ca, .22), tris=1100, density=1.2)
        F.add('spine', [shell([(.318, .0360, .0355), (.330, .0320, .0330), (.344, .0295, .0310)], .322, .343)], fabric('#e06a4c'), tris=260)
        for s in (-1, 1): coao(F, b, [(s*.003, .3290), (s*.034, .3330), (s*.040, .3130), (s*.021, .2950)], '#f58e6c', lift=.0044, edge='#c8583e')
        for y in (.284, .254, .224, .194, .164): cuc(F, b, 0, y, '#fffaf0', .0036)
        def tay(P, n): q = .0210; u, v = (P[:, 2] / q) % 1, (P[:, 1] / q) % 1; return mix(A, B1, (soft(np.abs(u - .5) - .20, .02) * .5 + soft(np.abs(v - .5) - .20, .02) * .5) * .92)
        quan(F, '#c9a26c', '#4f7ea8', pw=.061, pd=.053, lw=.0285); tayao(F, tay, SK, 'ngan', cuff='#e06a4c', sx=.065)
    return nguoi('khach1', than, toc, skin=SK, hair='short', hair_col='#43343a', eye='#3a2622', mouth=1.12, blush='#f08c78')

# ───────── Khách 2: a little girl in a yellow dress, two bunches with ribbons
def khach2():
    SK, YE, YE1, CR = '#fad4b4', '#ffd24c', '#f2a92e', '#fffaf0'
    def toc(hy, f):
        H = CAP(hy, f)
        for k, (x, y, z) in enumerate(((-.066, .046, .058), (-.042, .040, .076), (-.015, .036, .086), (.013, .037, .086), (.040, .041, .076), (.064, .047, .058))): H += lk(hy, f, [(x * .60, .092, .034), (x * .95, .074, z - .010), (x * 1.04, y, z + .005)], .0170, .007)
        for s in (-1, 1): H += [cap((s*.092*f, hy + .036*f, .026*f), (s*.098*f, hy - .012*f, .032*f), .0125*f, .005*f), ball((s*.100*f, hy + .050*f, -.026*f), .024*f)]
        return H + [ell((0, hy - .010*f, -.054*f), .088*f, .056*f, .048*f)]
    def than(F):
        daskin(F, SK); hy, f = .275, 1.0; d, h_ = mix('#5a3a34', '#2a1a34', np.array([.42]))[0], mix('#5a3a34', '#fff4e0', np.array([.5]))[0]
        for s in (-1, 1):
            F.add('head', lk(hy, f, [(.112, .050, -.026), (.146, .034, -.024), (.158, -.010, -.016), (.146, -.050, -.008)], .0290, .003, s) + lk(hy, f, [(.118, .040, -.012), (.136, .000, -.004), (.130, -.036, .002)], .0190, .003, s), hair_paint('#5a3a34', d, h_, (s * .11, hy + .06, -.03), 20, (.35, .18), 4, .5), k=.010, tris=520, cull=False)
            F.add('head', bow((s * .110, hy + .066, .010), .034, .024, .0080, yaw=s * 30, tails=False), lambda P, n: mix('#ff8a9c', '#e85c78', ss(-n[:, 1], -.1, 1) * .7), k=.004, tris=360, voxel=.0015, cull=False)
        PR = [(.052, .0800, .0730), (.070, .0750, .0680), (.098, .0600, .0530), (.116, .0490, .0430), (.138, .0510, .0430), (.156, .0500, .0390), (.170, .0390, .0330), (.182, .0275, .0275)]
        def vay(P, n):
            x, y = P[:, 0], P[:, 1]; a = np.arctan2(x, P[:, 2]); c = mix(YE, YE1, ss(-np.sin(a * 10), .1, 1.) * .35 * (y < .11)); u, v = a / (2 * math.pi) * 14, (y - .050) / .021; r = np.floor(v); du = ((u + .5 * (r % 2)) % 1 - .5) * .030; dv = (v % 1 - .5) * .021; c = over(c, CR, soft(np.hypot(du, dv) - .0036, .0005) * (y < .108)); c = over(c, CR, soft(np.abs(y - .0565) - .0024, .0005)); return c
        chanvay(F, PR, .050, .180, vay, folds=10, amp=.0030, tris=1500, voxel=.0019); b = F.parts[-1]['name']
        F.add('spine', [sdf(lambda P: np.maximum(np.abs((np.sqrt((P[:, 0] / .0500) ** 2 + (P[:, 2] / .0440) ** 2) - 1) * .046 - .0016) - .0024, np.abs(P[:, 1] - .1160) - .0060))], '#ff8a9c', tris=300, cull=False)
        F.add('spine', bow((0, .1160, -.0500), .030, .018, .0062, yaw=180), lambda P, n: mix('#ff8a9c', '#e85c78', ss(-n[:, 1], -.1, 1) * .7), k=.004, tris=360, voxel=.0015, cull=False)
        for s in (-1, 1): F.decal('coao', b, lambda x, y, s=s: np.maximum(e2(x, y, s * .0175, .1660, .0185, .0130, s * 20), -s * x), lambda P, n: over(flatc(P, CR), '#f5cf9c', soft(np.abs(e2(P[:, 0], P[:, 1], s * .0175, .1660, .0185, .0130, s * 20) + .0024) - .0006, .0004)), lift=.0040, bone='spine', tris=180, density=1.5, voxel=.0012, box=((-.04, .145, 0), (.04, .19, .07)))
        cuc(F, b, 0, .144, '#ff8a9c', .0032); cuc(F, b, 0, .130, '#ff8a9c', .0032)
        quan(F, SK, '#f0657c', sole='#fff4e2', kind='skin', lx=.026, hp=.078, lw=.0270, sock=CR)
        ex = .050
        for s, bn in ((1, 'armA'), (-1, 'armB')):
            sh, el, ha = (s * .049, .163, 0), (s * .066, .137, .014), (s * .061, .113, .036); F.add(bn, [ell((s * .0545, .1590, .002), .0210, .0190, .0205, (0, 0, s * -30))], fabric(YE), tris=300, cull=False, disp=lambda P: .0010 * np.sin(np.arctan2(P[:, 2], P[:, 1] - .159) * 9)); F.add(bn, [cap(sh, el, .0140, .0138), cap(el, ha, .0138, .0122)], F.skinf, tris=320, cull=False)
            F.add(bn, [ell((s * .0605, .1085, .0390), .0150, .0158, .0150), cap((s * .0525, .1120, .0460), (s * .0475, .1110, .0540), .0054, .0046)], F.skinf, k=.005, tris=260, cull=False)
    return nguoi('khach2', than, toc, age='kid', skin=SK, hair='braids', hair_col='#5a3a34', eye='#4a2c22', eyes=1.18, mouth=1.06, blush='#ff9ca0')

# ═════════ Robot Bin: a round enamel water carrier, white and mint, dark glass face with glowing eyes, water gauge on the tummy
def bin():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .060, 0)), 'head': ('spine', (0, .196, 0)), 'armA': ('spine', (.084, .160, .004)), 'armB': ('spine', (-.084, .160, .004)),
         'legA': ('root', (.036, .055, 0)), 'legB': ('root', (-.036, .055, 0)), 'mouth': ('head', (0, .2470, .080)), 'eyes': ('head', (0, .2820, .100))}
    F = Fig('bin', J); F.reach = .22; F.tall = .46; F.k = .50; W, W1, MI, MI1, OR, GL = '#fffdf6', '#dfe6ea', '#7fdcc0', '#45b196', '#ffa552', '#24395c'
    enamel = lambda c, d: (lambda P, n: over(mix(c, d, ss(-n[:, 1], -.1, 1) * .8), '#ffffff', ss(n[:, 1] * .7 + n[:, 2] * .3 - n[:, 0] * .35, .62, .98) * .65))
    def dau(P, n):
        x, y, z = P.T; c = enamel(W, W1)(P, n); c = over(c, MI, soft(np.abs(x) - .0165, .0006) * ((y > .27) | (z < 0)) * (z < .075)); c = over(c, '#ffffff', soft(np.abs(np.abs(x) - .0165) - .0010, .0005) * ((y > .27) | (z < 0)) * (z < .075)); d = kinh(x, y)
        return over(c, MI, soft(np.abs(d - .0052) - .0036, .0006) * (z > .02))
    def kinh(x, y): qx, qy = np.abs(x) - .0400, np.abs(y - .2720) - .0140; return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - .0350
    F.part('head', field([ell((0, .272, 0), .1130, .0830, .0960), box((0, .272, 0), .068, .044, .054, .04)], k=.03), dau, tris=1900, density=1.2, voxel=.0022, tint=(.74, .74, .84))
    def man(P, n): x, y = P[:, 0], P[:, 1]; c = mix(GL, '#3f6288', ss(y, .262, .315) * .8); c = over(c, '#8fc4e0', soft(np.maximum(np.abs((x + .052) * .8 + (y - .296) * .6) - .0050, np.abs(y - .2950) - .0110), .0012) * .45); c = over(c, '#8fc4e0', soft(np.maximum(np.abs((x + .038) * .8 + (y - .296) * .6) - .0020, np.abs(y - .2950) - .0110), .0012) * .4); return over(c, '#0f1c34', ss(kinh(x, y), -.0050, .0) * .6)
    F.decal('manhinh', 'head', kinh, man, lift=.0030, bone='head', tris=620, density=1.6, voxel=.0016, box=((-.09, .21, .02), (.09, .335, .13)))
    CY, CY1 = '#7ff5ea', '#e8fffb'
    for s in (-1, 1):
        x0 = s * .0370
        def mat(P, n, x0=x0):
            x, y = P[:, 0], P[:, 1]; d = e2(x, y, x0, .2820, .0165, .0215); c = mix('#38cfd2', CY, ss(y, .262, .295)); c = over(c, CY1, ss(-d, .0030, .0120) * .55); c = over(c, '#163a5c', soft(e2(x, y, x0, .2820, .0082, .0120), .0006)); c = over(c, '#ffffff', soft(e2(x, y, x0 - .0040, .2890, .0052, .0050), .0004)); return over(c, '#ffffff', soft(e2(x, y, x0 + .0050, .2745, .0024, .0024), .0004))
        F.decal('mat', 'manhinh_', lambda x, y, x0=x0: e2(x, y, x0, .2820, .0165, .0215), mat, lift=.0046, bulge=.0008, bone='eyes', tris=260, box=((x0 - .03, .25, .02), (x0 + .03, .315, .13))) if 0 else F.decal('mat', 'head', lambda x, y, x0=x0: e2(x, y, x0, .2820, .0165, .0215), mat, lift=.0044, bulge=.0008, bone='eyes', tris=260, box=((x0 - .03, .25, .02), (x0 + .03, .315, .13)))
        F.decal('ma', 'head', lambda x, y, s=s: e2(x, y, s * .0600, .2540, .0095, .0052), lambda P, n: flatc(P, '#ff9fb0'), lift=.0040, bone='head', tris=100, box=((s * .06 - .015, .245, .02), (s * .06 + .015, .263, .13)))
    def mieng(x, y): return np.maximum(e2(x, y, 0, .2490, .0170, .0140), y - .2490 - (x / .0170) ** 2 * .0030)
    F.decal('mouth', 'head', mieng, lambda P, n: over(over(flatc(P, '#1d8f98'), '#ff9fb0', soft(e2(P[:, 0], P[:, 1], 0, .2350, .0100, .0060), .0005)), CY, ss(mieng(P[:, 0], P[:, 1]), -.0026, -.0014)), lift=.0044, bone='mouth', tris=200, box=((-.025, .228, .02), (.025, .258, .13)))
    for s in (-1, 1):       # ear dials
        F.part('tai', field([cyl(M(s, (.104, .272, 0)), M(s, (.1210, .272, 0)), .0300, .0270), cyl(M(s, (.120, .272, 0)), M(s, (.1270, .272, 0)), .0160, .0140)], k=.004), lambda P, n, s=s: over(enamel(MI, MI1)(P, n), OR, soft(np.hypot(P[:, 1] - .272, P[:, 2]) - .0150, .0006) * (np.abs(P[:, 0]) > .1195)), tris=420, cull=False)
    F.part('ang', field([cap((0, .345, 0), (0, .372, 0), .0050, .0045), cyl((0, .3500, 0), (0, .3580, 0), .0175, .0140)], k=.004), enamel(MI, MI1), tris=240, cull=False)
    F.part('giot', field([ball((0, .3900, 0), .0190), cap((0, .3960, 0), (.0020, .4240, 0), .0140, .0018)], k=.010), lambda P, n: over(mix('#4fb8f0', '#bdeaff', ss(P[:, 1] + n[:, 1] * .02 - n[:, 0] * .012, .385, .425)), '#ffffff', soft(np.hypot(P[:, 0] + .0070, P[:, 1] - .3950) - .0042, .0006) * (P[:, 2] > 0)), tris=300, cull=False)
    # body = round tank
    def bung(P, n):
        x, y, z = P.T; c = enamel(W, W1)(P, n); e = enamel(MI, MI1)(P, n); a = soft(y - .0800 - .0040 * np.sin(np.arctan2(x, z) * 6), .0007)[:, None]; c = c * (1 - a) + e * a
        c = over(c, MI1, soft(np.abs(y - .1720) - .0009, .0005) * .8)
        for k in range(12): b = k * math.pi / 6 + .26; c = over(c, '#a9b8c4', soft(np.hypot(((np.arctan2(x, z) - b + math.pi) % (2 * math.pi) - math.pi) * .085, y - .1790) - .0026, .0005) * .9)
        q = np.hypot(x, y - .1300) * 1.0; h = np.maximum(np.maximum(np.abs(x * .866 + (y - .130) * .5), np.abs(x * .866 - (y - .130) * .5)), np.abs(y - .130)); return over(c, OR, soft(e2(x, y, 0, .1240, .0130, .0130), .0006) * (z < 0) * 0)
    F.part('than', field([ell((0, .124, 0), .0920, .0800, .0840), ell((0, .100, 0), .0860, .0600, .0790)], k=.03, clip=lambda P: .036 - P[:, 1]), bung, 'spine', tris=1500, voxel=.0022, tint=(.74, .74, .84))
    F.part('co', field([ring((0, .1960, 0), .0420, .0100, n=26)]), enamel(OR, '#e07c30'), 'spine', tris=360, cull=False)
    def pill(x, y): return np.hypot(x, np.maximum(np.abs(y - .1240) - .0220, 0)) - .0190      # water gauge
    def nuoc(P, n):
        x, y = P[:, 0], P[:, 1]; lv = .1300 + .0028 * np.sin(x * 260 + .6); c = flatc(P, '#eafaff'); c = over(c, '#46b4ee', soft(y - lv, .0005)); c = over(c, '#2f8fd8', ss(-y, -.118, -.092) * .7); c = over(c, '#d8f6ff', soft(np.abs(y - lv) - .0010, .0004))
        for a, b, r in ((-.006, .108, .0030), (.005, .117, .0024), (.001, .096, .0020)): c = over(c, '#c8f0ff', soft(np.hypot(x - a, y - b) - r, .0004) * .9)
        for k in range(4): c = over(c, MI1, soft(np.maximum(np.abs(x - .0130) - .0035, np.abs(y - .101 - k * .015) - .0008), .0003))
        c = over(c, '#ffffff', soft(np.maximum(np.abs(x + .0105) - .0016, np.abs(y - .1240) - .0200), .0006) * .8); return over(c, MI1, ss(pill(x, y), -.0040, -.0030))
    F.decal('dongho', 'than', pill, nuoc, lift=.0032, bone='spine', tris=380, density=2.2, voxel=.0012, box=((-.026, .078, .03), (.026, .170, .12)))
    # filler cap and carrying handle on the back
    F.part('nap', field([cyl((0, .1300, -.074), (0, .1300, -.094), .0300, .0270), cap((-.0140, .1300, -.0960), (.0140, .1300, -.0960), .0050)], k=.004), lambda P, n: mix(OR, '#ffd09a', ss(n[:, 1], .1, 1) * .7), 'spine', tris=420, cull=False)
    for s, b in ((1, 'armA'), (-1, 'armB')):
        F.part('vai', field([ell(M(s, (.0880, .1600, .004)), .0200, .0200, .0200)]), enamel(MI, MI1), b, tris=300, cull=False, occl=False)
        F.part('tay', field([cap(M(s, (.0920, .1560, .006)), M(s, (.1090, .1240, .0240)), .0140, .0155)], disp=lambda P: .0012 * np.sin((P[:, 1] - P[:, 2] * .4) * 420)), enamel(W, W1), b, tris=380, cull=False, occl=False)
        F.part('ban', field([ell(M(s, (.1110, .1130, .0300)), .0200, .0195, .0195), cap(M(s, (.1000, .1170, .0420)), M(s, (.0930, .1160, .0510)), .0080, .0070)], k=.007), enamel(MI, MI1), b, tris=400, cull=False, occl=False)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        F.part('chan', field([cap((s * .036, .058, 0), (s * .038, .030, .002), .0190, .0180)], disp=lambda P: .0010 * np.sin(P[:, 1] * 480)), enamel(W1, '#b8c6d0'), b, tris=240, cull=False, occl=False)
        F.part('ban', field([ell((s * .040, .0200, .0100), .0280, .0220, .0370)], clip=lambda P: -P[:, 1]), lambda P, n: over(enamel(MI, MI1)(P, n), '#3a8f7c', soft(P[:, 1] - .0060, .0005)), b, tris=420, cull=False, occl=False)
    return F

# ═════════ Pixie Pup: small fluffy cream and caramel puppy, pink collar with a gold star
def pixie():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .078, 0)), 'head': ('spine', (0, .176, 0)), 'armA': ('spine', (.050, .156, 0)), 'armB': ('spine', (-.050, .156, 0)),
         'legA': ('root', (.029, .078, 0)), 'legB': ('root', (-.029, .078, 0)), 'mouth': ('head', (0, .2285, .080)), 'eyes': ('head', (0, .2760, .094))}
    lock = lambda p, a, b=.002: _lock(p, a, b, 3); F = Fig('pixie', J); F.reach = .20; F.tall = .46; F.k = .56; A, A1, CR, CR1 = '#e9a562', '#c47c42', '#fff6e4', '#f0dcc0'; br, cre = furry(A, A1), furry(CR, CR1, 6)
    fuzz = lambda P: .0012 * nz3(P * np.array([1, .5, 1]), 150, 6, 2); lo = lambda P, w: (lambda c, d, w: c * (1 - w) + d * w)(cre(P, None), br(P, None), np.clip(w, 0, 1)[:, None])
    def head_c(P, n):
        x, y, z = P.T; wob = .0022 * nz3(P, 130, 3); w = np.maximum(ss(.0440 - np.hypot((x - .0420) * .95, (y - .2900) * .8) + wob, -.002, .003) * (z > .0), ss(y - .300 + np.abs(x) * .3 + wob, -.004, .004) * (np.abs(x) > .016) * 0 + ss(-z + wob * 2, .006, .016) * ss(np.abs(x) - .012, 0, .01) * 0); w = np.maximum(w, ss(-z + wob * 3, .012, .022)); c = lo(P, w)
        for s in (-1, 1): c = over(c, '#ff9c9c', np.exp(-(((x - s * .0670) / .0140) ** 2 + ((y - .2420) / .0085) ** 2)) * .85 * (z > .03)); c = over(c, '#b8743e' if s < 0 else '#fff2d8', soft(e2(x, y, s * .0400, .3140, .0085, .0042, s * -14), .0008) * (z > .03) * .85)
        return over(c, '#7a4a3a', soft(np.minimum(seg2(x, y, [(0, .2440), (0, .2365)], .0008), np.minimum(seg2(x, y, [(0, .2365), (.0085, .2325), (.0185, .2385)], .0010), seg2(x, y, [(0, .2365), (-.0085, .2325), (-.0185, .2385)], .0010))), .0004) * (z > .085))
    F.part('head', field([ell((0, .274, 0), .0980, .0900, .0900), ell((0, .240, .040), .068, .046, .056), (ell((.0150, .2380, .0840), .0215, .0170, .0190), .010), (ell((-.0150, .2380, .0840), .0215, .0170, .0190), .010)] + [(q, .012) for s in (-1, 1) for q in lock([M(s, (.080, .246, .030)), M(s, (.100, .224, .036)), M(s, (.108, .206, .034))], .0190, .002) + lock([M(s, (.066, .224, .040)), M(s, (.078, .202, .046)), M(s, (.080, .188, .044))], .0160, .002)], k=.026, disp=fuzz), head_c, tris=2000, density=1.35, voxel=.0024, tint=(.78, .62, .58))
    F.part('mui', field([ell((0, .2510, .1040), .0125, .0092, .0080)]), lambda P, n: over(flatc(P, '#4a2c30'), '#ffffff', soft(e2(P[:, 0], P[:, 1], -.0032, .2548, .0042, .0018), .0006) * .85), tris=220, voxel=.0012, density=1.6, cull=False)
    eye_parts(F, .0390, .2765, .0180, .0225, '#33201c', '#7a4826', '#ffc068', ink='#33222c', lash=False, lift=.0014, bulge=.0014)
    mouth_part(F, .2265, .0125, .0088, inside='#9c3f4a', tongue='#ff98a2', ink='#6a3a38')
    for s in (-1, 1):       # long floppy ears with wavy tips
        F.part('tai', field([ell(M(s, (.082, .336, -.008)), .030, .024, .026)] + lock([M(s, (.092, .336, -.006)), M(s, (.124, .306, .002)), M(s, (.128, .252, .008))], .0270, .0060) + lock([M(s, (.092, .330, .006)), M(s, (.112, .290, .018)), M(s, (.112, .240, .020))], .0210, .0040) + lock([M(s, (.098, .330, -.014)), M(s, (.132, .290, -.012)), M(s, (.142, .246, -.008))], .0200, .0040), k=.012, disp=lambda P: .0022 * nz3(P * np.array([120, 40, 120]), 1, 4, 2)), lambda P, n: mix(A, A1, np.clip(ss(nz3(P * np.array([150, 40, 150]), 1, 7, 2), -.1, .95) * .6 + ss(-P[:, 1], -.29, -.24) * .35, 0, 1)), tris=900, voxel=.0024, tint=(.70, .50, .48), cull=False)
    F.part('mao', field([q for a, b, h, c, r in ((.004, .012, .372, .052, .0165), (.014, .036, .362, .044, .0140), (-.010, -.022, .364, .044, .0140), (-.022, -.040, .350, .040, .0110)) for q in lock([(a * .5, .346, .004), (a, .366, c - .024), (b, h - .012, c)], r, .0036)], k=.006, disp=fuzz), lambda P, n: lo(P, ss(P[:, 0] + nz3(P, 90, 2) * .003, .004, .010) * .9), tris=520, voxel=.0020, cull=False, tint=(.80, .62, .56))
    F.part('body', field([ell((0, .112, .001), .0610, .0560, .0540), ell((0, .148, 0), .0510, .0340, .0450), ball((0, .180, 0), .036)] + [(q, .012) for a, b, r in ((0, .060, .018), (.020, .057, .015), (-.020, .057, .015)) for q in lock([(a * .8, .146, .036), (a, .128, b - .005), (a * 1.1, .106, b)], r, .002)], k=.026, disp=fuzz), lambda P, n: lo(P, ss(-P[:, 2] + .003 * nz3(P, 120, 4), .004, .012)), 'spine', tris=1200, voxel=.0024, tint=(.78, .62, .58))
    F.part('vong', field([ring((0, .1770, .003), .0425, .0082, n=28)]), lambda P, n: over(mix('#ff86ac', '#e8588a', ss(-n[:, 1], -.1, 1) * .7), '#ffe0ec', soft(np.abs(P[:, 1] - .1770) - .0010, .0004) * .9), 'spine', tris=480, voxel=.0016, cull=False)
    F.part('sao', field([extr(star(.0185, .0098), .0070, (0, .1560, .0660), (-10, 0, 0)), ring((0, .1740, .0570), .0050, .0018, 'x', n=10)], disp=lambda P: .0008 * np.ones(len(P))), lambda P, n: mix('#ffbe38', '#fff0a8', ss(n[:, 1] + n[:, 2] * .4 - np.hypot(P[:, 0], P[:, 1] - .156) * 20, 0, 1)), 'spine', tris=240, voxel=.0011, cull=False)
    for s, b in ((1, 'armA'), (-1, 'armB')): F.part('tay', field([cap(M(s, (.049, .157, 0)), M(s, (.0670, .1310, .014)), .0205, .0185), cap(M(s, (.0670, .1310, .014)), M(s, (.0640, .1110, .0330)), .0185, .0185), (ell(M(s, (.0630, .1060, .0390)), .0205, .0185, .0195), .006)] + [(q, .01) for q in lock([M(s, (.070, .134, -.002)), M(s, (.080, .116, -.008)), M(s, (.082, .102, -.010))], .0130, .002)], k=.010, disp=fuzz), lambda P, n: lo(P, ss(P[:, 1] + .0014 * nz3(P, 160, 3), .1240, .1290) * ss(P[:, 1], 0, .1) * (.0 if s < 0 else 1)), b, tris=640, voxel=.0022, cull=False, occl=False)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x = s * .0315
        def leg(P, n, x=x, s=s):
            c = lo(P, ss(P[:, 1] + .0014 * nz3(P, 160, 3), .036, .041) * (1. if s < 0 else 0)); u = P[:, 0] - x
            for k in (-1, 1): c = over(c, '#c49a78', soft(np.abs(u - k * .0070) - .0007, .0004) * (P[:, 2] > .034) * (P[:, 1] < .022))
            return c
        F.part('chan', field([ell((x, .052, .000), .0275, .0400, .0290), ell((x, .0165, .0180), .0275, .0175, .0330)], k=.016, disp=fuzz, clip=lambda P: -P[:, 1]), leg, b, tris=640, voxel=.0022, cull=False, occl=False)
    F.part('duoi', field(lock([(0, .094, -.046), (.010, .118, -.092), (.024, .162, -.104), (.040, .184, -.084)], .0230, .003) + lock([(.004, .104, -.076), (-.008, .138, -.112), (.000, .172, -.116)], .0170, .002), k=.012, disp=lambda P: 1.5 * fuzz(P)), lambda P, n: lo(P, ss(-P[:, 1] + .006 * nz3(P, 130), -.150, -.142)), 'spine', tris=620, cull=False, tint=(.78, .62, .58))
    return F

# ═════════ Puggie Paws: chubby fawn pug with a dark mask and a baker's checked neckerchief
def puggie():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .066, 0)), 'head': ('spine', (0, .176, 0)), 'armA': ('spine', (.062, .150, .004)), 'armB': ('spine', (-.062, .150, .004)),
         'legA': ('root', (.034, .062, 0)), 'legB': ('root', (-.034, .062, 0)), 'mouth': ('head', (0, .2100, .075)), 'eyes': ('head', (0, .2660, .098))}
    F = Fig('puggie', J); F.reach = .20; F.tall = .40; F.k = .56; A, A1, DK, DK1, CR = '#f0c795', '#d3a06c', '#4c3a40', '#352830', '#ffe8c8'; fa = furry(A, A1, 2, .4)
    def head_c(P, n):
        x, y, z = P.T; fr = z > .02; wob = .0012 * nz3(P, 140, 3); c = fa(P, n); c = over(c, CR, np.exp(-((x / .075) ** 2 + ((y - .300) / .020) ** 2)) * .35 * fr)
        m = np.minimum(e2(x, y, 0, .2300, .0460, .0300), np.minimum(e2(x, y, .0400, .2590, .0285, .0290, -28), e2(x, y, -.0400, .2590, .0285, .0290, 28))) + wob; c = over(c, mix(DK, '#6e545a', ss(n[:, 1], .1, .9) * .6), soft(m, .0024) * fr)
        for k, (yy, w) in enumerate(((.3040, .0200), (.3130, .0260), (.3225, .0170))): c = over(c, '#a8744c', soft(seg2(x, y, [(-w, yy + .0045), (-w * .45, yy - .0005), (0, yy - .0030), (w * .45, yy - .0005), (w, yy + .0045)], .0012, .0006), .0006) * .8 * fr)
        for s in (-1, 1): c = over(c, '#ff9484', np.exp(-(((x - s * .0800) / .0130) ** 2 + ((y - .2330) / .0090) ** 2)) * .85 * fr)
        return over(c, '#241a22', soft(np.minimum(seg2(x, y, [(0, .2390), (0, .2300)], .0009), np.minimum(seg2(x, y, [(0, .2300), (.0110, .2235), (.0260, .2245), (.0355, .2325)], .0013, .0008), seg2(x, y, [(0, .2300), (-.0110, .2235), (-.0260, .2245), (-.0355, .2325)], .0013, .0008))), .0005) * (z > .07))
    F.part('head', field([ell((0, .266, 0), .1130, .0880, .0940), ell((0, .238, .030), .0880, .0560, .0660), (ell((.0190, .2270, .0800), .0290, .0220, .0220), .012), (ell((-.0190, .2270, .0800), .0290, .0220, .0220), .012), (ell((0, .2080, .0740), .0230, .0130, .0190), .010)], k=.026, disp=lambda P: -.0011 * np.exp(-((np.abs(P[:, 1] - .3055 - 9 * P[:, 0] ** 2 * 1.0) / .0022) ** 2)) * (P[:, 2] > .04) * (np.abs(P[:, 0]) < .03)), head_c, tris=2100, density=1.35, voxel=.0021, tint=(.72, .56, .58))
    F.part('mui', field([ell((0, .2460, .1000), .0150, .0092, .0085)]), lambda P, n: over(flatc(P, '#1f161e'), '#ffffff', soft(e2(P[:, 0], P[:, 1], -.0038, .2500, .0048, .0019), .0006) * .85), tris=220, voxel=.0012, density=1.6, cull=False)
    eye_parts(F, .0430, .2660, .0185, .0215, '#24161a', '#6e4024', '#f8b45a', ink='#241a22', lash=False, rim='#fff6ea', lift=.0016, bulge=.0024)
    mouth_part(F, .2085, .0165, .0108, inside='#a8404e', tongue='#ff9aa4', ink='#241a22')
    for s in (-1, 1): F.part('tai', field([ell(M(s, (.0760, .3370, .004)), .0270, .0200, .0200, (0, 0, s * -36)), cap(M(s, (.0860, .3360, .016)), M(s, (.1020, .3060, .036)), .0170, .0090), cap(M(s, (.0700, .3400, .018)), M(s, (.0900, .3120, .042)), .0130, .0070)], k=.016), lambda P, n: mix(DK, DK1, ss(-n[:, 1], -.3, .8)), tris=520, cull=False, voxel=.0019)
    F.part('body', field([ell((0, .106, .004), .0810, .0640, .0720), ell((0, .144, 0), .0640, .0380, .0540), ball((0, .176, 0), .040)], k=.03), lambda P, n: (lambda c: over(c, CR, soft(e2(P[:, 0], P[:, 1], 0, .1000, .0500, .0520) + .0012 * nz3(P, 160, 4), .003) * (P[:, 2] > 0)))(fa(P, n)), 'spine', tris=1300, voxel=.0021, tint=(.74, .58, .56))
    def ca(P, n): u, v = (np.arctan2(P[:, 0], P[:, 2]) * .052 / .0118) % 1, ((P[:, 1] - .0) / .0118 + (P[:, 2] > .055) * 0) % 1; c = mix('#fffaf0', '#e8584c', ((u < .5) * .5 + (v < .5) * .5)); return over(c, '#d8433c', soft(np.abs((.1870 - P[:, 1]) - (.0560 - np.abs(P[:, 0])) * 1.0) - .0018, .0005) * (P[:, 2] > .045) * (P[:, 1] < .165))
    F.part('khan', field([ring((0, .1740, .003), .0500, .0120, n=30), (sdf(lambda P: np.maximum(np.maximum((np.abs(P[:, 0]) - (P[:, 1] - .1270) * 1.0) * .75, P[:, 1] - .1780), np.abs(P[:, 2] - np.interp(P[:, 1], [.125, .150, .175], [.0765, .0690, .0540]) + 6 * P[:, 0] ** 2) - .0042) * .8), .006)], k=.004), ca, 'spine', tris=1000, voxel=.0017, density=1.3, cull=False)
    F.part('nut', field([ell((s * .014, .1760, -.0600), .0150, .0100, .0070, (0, 0, s * 22)) for s in (-1, 1)] + [cap((s * .004, .172, -.0620), (s * .018, .1480, -.0680), .0060, .0085) for s in (-1, 1)], k=.004), ca, 'spine', tris=360, voxel=.0016, cull=False)
    for s, b in ((1, 'armA'), (-1, 'armB')): F.part('tay', field([cap(M(s, (.0600, .1500, .004)), M(s, (.0810, .1240, .020)), .0230, .0205), cap(M(s, (.0810, .1240, .020)), M(s, (.0770, .1040, .0400)), .0205, .0200), (ell(M(s, (.0760, .0980, .0460)), .0220, .0200, .0205), .006)], k=.010), lambda P, n: over(fa(P, n), mix(DK, A1, np.array([.35]))[0], ss(-P[:, 1] + .001 * nz3(P, 150), -.1020, -.0960) * .55), b, tris=600, cull=False, occl=False)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x = s * .0400
        def leg(P, n, x=x):
            c = fa(P, n); u = P[:, 0] - x
            for k in (-1, 1): c = over(c, '#a8744c', soft(np.abs(u - k * .0075) - .0008, .0004) * (P[:, 2] > .036) * (P[:, 1] < .024))
            return c
        F.part('chan', field([ell((x, .046, .000), .0320, .0360, .0330), ell((x, .0175, .0190), .0300, .0185, .0340)], k=.016, clip=lambda P: -P[:, 1]), leg, b, tris=560, cull=False, occl=False)
    q = [(.0, .116, -.066), (0, .140, -.088), (0, .166, -.090), (.006, .172, -.066), (.016, .156, -.060), (.020, .142, -.076), (.022, .152, -.090)]
    F.part('duoi', field(lock(q, .0145, .0075), k=.004), fa, 'spine', tris=420, cull=False, voxel=.0017)
    return F

# ═════════ little animals with their own joints, facing +z
def vat(name, J, reach, tall, tex=1024, k=.66): F = Fig(name, J, tex); F.bones = list(J); F.reach, F.tall, F.k = reach, tall, k; return F
def kien():
    J = {'root': (None, (0, 0, 0)), 'than': ('root', (0, .062, 0)), 'dau': ('than', (0, .084, .030)), 'rauL': ('dau', (.018, .140, .062)), 'rauR': ('dau', (-.018, .140, .062)), 'chanL': ('than', (.018, .060, 0)), 'chanR': ('than', (-.018, .060, 0))}
    F = vat('kien', J, .19, .24, 384, 1.0); A, A1, HI = '#c9573a', '#8f3328', '#ff9a6c'
    sk = lambda P, n: over(mix(A, A1, ss(-n[:, 1], -.25, .9) * .75), HI, ss(n[:, 1] * .8 + n[:, 2] * .3, .45, 1.) * .55)
    def bung(P, n): c = sk(P, n); return over(c, A1, soft(np.minimum(np.abs(P[:, 2] + .062), np.abs(P[:, 2] + .092)) - .0016, .0014) * .6)
    F.part('than', field([ell((0, .066, 0), .0250, .0230, .0290), ell((0, .078, -.072), .0430, .0400, .0500, (14, 0, 0)), cap((0, .068, -.02), (0, .070, -.04), .0120)], k=.008), bung, 'than', tris=236, voxel=.0024, density=.8, tint=(.6, .42, .48))
    def mat(P, n):
        x, y, z = P.T; c = sk(P, n)
        for s in (-1, 1): c = over(c, '#ff8f8a', np.exp(-(((x - s * .0400) / .0085) ** 2 + ((y - .0890) / .0055) ** 2)) * .9 * (z > .04))
        m = np.maximum(e2(x, y, 0, .0865, .0120, .0085), y - .0885 - 14 * x ** 2); c = over(c, '#6a1f24', soft(m, .0007) * (z > .05)); return over(c, '#ff9a90', soft(np.maximum(e2(x, y, 0, .0790, .0070, .0045), m + .0008), .0005) * (z > .05))
    F.part('dau', field([ell((0, .106, .056), .0500, .0430, .0420), ell((0, .092, .066), .0380, .0250, .0320)], k=.02), mat, 'dau', tris=270, voxel=.0024, density=1.7, tint=(.6, .42, .48))
    eye_parts(F, .0215, .1130, .0140, .0175, '#2a1c22', '#6a3a2c', '#ffc46a', ink='#2a1c22', lash=False, rim='#fffaf0', lift=.0016, bulge=.0020, base='dau')
    for p in F.parts[-2:]: p['bone'] = 'dau'; p['tris'] = 120; p['density'] = 2.2
    for s, b in ((1, 'rauL'), (-1, 'rauR')): F.part('rau', field(tube([M(s, (.018, .138, .062)), M(s, (.036, .168, .074)), M(s, (.054, .172, .090))], .0038) + [ball(M(s, (.057, .172, .093)), .0082)], k=.003), lambda P, n: mix(sk(P, n), '#ffc06a', ss(np.abs(P[:, 0]), .049, .051)), b, tris=58, voxel=.0017, density=.6, cull=False)
    for s, b in ((1, 'chanL'), (-1, 'chanR')):
        L = []
        for z0, z1, z2 in ((.014, .034, .052), (.0, -.002, -.004), (-.014, -.036, -.058)): L += [cap(M(s, (.016, .060, z0)), M(s, (.054, .066, z1)), .0062, .0058), cap(M(s, (.054, .066, z1)), M(s, (.072, .010, z2)), .0056, .0052), ell(M(s, (.076, .0070, z2 + .004)), .0100, .0072, .0110)]
        F.part('chan', field(L, k=.004, clip=lambda P: -P[:, 1]), lambda P, n: mix(A1, A, ss(P[:, 1], .02, .06)), b, tris=186, voxel=.0020, density=.6, cull=False, occl=False)
    return F

def gacon():
    J = {'root': (None, (0, 0, 0)), 'than': ('root', (0, .040, 0)), 'dau': ('than', (0, .110, .008)), 'canhL': ('than', (.058, .094, .002)), 'canhR': ('than', (-.058, .094, .002)), 'chanL': ('root', (.024, .036, .004)), 'chanR': ('root', (-.024, .036, .004))}
    F = vat('gacon', J, .15, .26, 384, 1.0); A, A1, HI, OR = '#ffd848', '#f5aa30', '#fff3a0', '#ff9340'; fz = lambda P: .0016 * nz3(P * np.array([1, .6, 1]), 110, 5, 2)
    lg = lambda P, n: over(mix(A, A1, np.clip(ss(nz3(P * np.array([1, .5, 1]), 110, 3, 2), .1, 1.) * .18 + ss(-n[:, 1], .0, 1) * .5, 0, 1)), HI, ss(n[:, 1], .3, 1) * .55)
    F.part('than', field([ell((0, .080, -.004), .0640, .0520, .0620), cap((0, .092, -.050), (0, .112, -.080), .0200, .0060)], k=.02, disp=fz), lg, 'than', tris=300, voxel=.0024, tint=(.90, .62, .46))
    def mat(P, n):
        c = lg(P, n); x, y, z = P.T
        for s in (-1, 1): c = over(c, '#ff8a7c', np.exp(-(((x - s * .0400) / .0095) ** 2 + ((y - .1470) / .0065) ** 2)) * .85 * (z > .02))
        return c
    F.part('dau', field([ell((0, .160, .010), .0580, .0530, .0530)] + [(q, .006) for a, b, h, r in ((.002, .024, .238, .0110), (.018, .000, .224, .0085)) for q in lock([(a * .3, .204, .004), (a * .6, .218, .004 + b * .2), (a * 1.2, h, b)], r, .0045, 2)], k=.02, disp=lambda P: fz(P) * .7), mat, 'dau', tris=380, voxel=.0022, density=1.5, tint=(.90, .62, .46))
    eye_parts(F, .0240, .1640, .0118, .0150, '#2e1e1c', '#6c4226', '#ffb850', ink='#2e1e1c', lash=False, lift=.0014, bulge=.0016, base='dau')
    for p in F.parts[-2:]: p['bone'] = 'dau'; p['tris'] = 64
    F.part('mo', field([ell((0, .1515, .0660), .0130, .0070, .0150, (10, 0, 0)), ell((0, .1435, .0620), .0100, .0052, .0110, (24, 0, 0))], k=.001), lambda P, n: over(mix(OR, '#ffc27a', ss(n[:, 1], .0, 1.)), '#a03c34', soft(np.abs(P[:, 1] - .1468 + (P[:, 2] - .062) * .05) - .0011, .0005) * (P[:, 2] > .063)), 'dau', tris=100, voxel=.0015, density=1.4, cull=False)
    for s, b in ((1, 'canhL'), (-1, 'canhR')): F.part('canh', field([ell(M(s, (.0660, .0840, -.002)), .0125, .0250, .0270, (0, 0, s * 16)), cap(M(s, (.072, .070, -.016)), M(s, (.080, .058, -.032)), .0100, .0050), cap(M(s, (.072, .066, -.004)), M(s, (.082, .050, -.012)), .0095, .0050)], k=.008), lambda P, n: mix(lg(P, n), A1, ss(-P[:, 1], -.085, -.055) * .6), b, tris=110, voxel=.0020, cull=False, occl=False)
    for s, b in ((1, 'chanL'), (-1, 'chanR')): x = s * .026; F.part('chan', field([cap((x, .040, .004), (x, .010, .008), .0058, .0056)] + [cap((x, .0070, .010), (x + q * .0150, .0062, .032 - abs(q) * .005), .0066, .0056) for q in (-1, 0, 1)] + [cap((x, .0065, .006), (x, .0058, -.010), .0056, .0046)], k=.004, clip=lambda P: -P[:, 1]), lambda P, n: mix(OR, '#e0702c', ss(-n[:, 1], -.2, .8)), b, tris=140, voxel=.0016, density=.8, cull=False, occl=False)
    return F

def khi():
    J = {'root': (None, (0, 0, 0)), 'than': ('root', (0, .060, 0)), 'dau': ('than', (0, .166, .004)), 'tayL': ('than', (.046, .146, .004)), 'tayR': ('than', (-.046, .146, .004)), 'chanL': ('than', (.028, .070, .002)), 'chanR': ('than', (-.028, .070, .002)), 'duoi': ('than', (0, .078, -.040)), 'mieng': ('dau', (0, .2120, .062)), 'eyes': ('dau', (0, .2450, .080))}
    F = vat('khi', J, .26, .40, 1024, .52); A, A1, CR, CR1 = '#9a5f40', '#70402e', '#ffe6c4', '#f3c89c'; br = furry(A, A1, 2, .5); fz = lambda P: .0011 * nz3(P * np.array([1, .5, 1]), 150, 6, 2)
    def dau(P, n):
        x, y, z = P.T; fr = z > .015; c = br(P, n); d = np.minimum(np.minimum(e2(x, y, .0300, .2530, .0370, .0360), e2(x, y, -.0300, .2530, .0370, .0360)), e2(x, y, 0, .2180, .0560, .0330)) + .0008 * nz3(P, 160, 3); a = (soft(d, .0014) * fr)[:, None]; c = c * (1 - a) + mix(CR, CR1, ss(-n[:, 1], .0, 1) * .8) * a
        for s in (-1, 1): c = over(c, '#ff968c', np.exp(-(((x - s * .0560) / .0135) ** 2 + ((y - .2220) / .0085) ** 2)) * .85 * fr); c = over(c, '#7a4a34', soft(seg2(x, y, [(s * .021, .2825), (s * .033, .2840), (s * .045, .2785)], .0020, .0009), .0005) * fr); c = over(c, '#8a5040', soft(e2(x, y, s * .0052, .2290, .0026, .0020, s * 30), .0005) * (z > .05))
        return c
    F.part('dau', field([ell((0, .250, 0), .0880, .0820, .0800), ell((0, .218, .036), .0580, .0360, .0480), cap((0, .160, 0), (0, .190, 0), .028)] + [(q, .007) for a, b, h, r in ((.006, .040, .360, .0130), (-.022, .022, .346, .0110), (.028, .020, .344, .0110)) for q in lock([(a * .4, .318, .010), (a * .7, .338, .012 + b * .2), (a * 1.2, h, b)], r, .0034)], k=.024, disp=fz), dau, 'dau', tris=2000, density=1.35, voxel=.0021, tint=(.70, .52, .52))
    eye_parts(F, .0320, .2510, .0175, .0215, '#2c1a18', '#6c3e22', '#ffb95e', ink='#2c1a1c', lash=False, lift=.0014, bulge=.0016, base='dau')
    mouth_part(F, .2110, .0185, .0112, inside='#9a3a46', tongue='#ff949e', ink='#6a3430', base='dau'); F.parts[-1]['bone'] = 'mieng'
    for s in (-1, 1): F.part('tai', field([ell(M(s, (.0960, .2520, -.006)), .0280, .0290, .0110, (0, s * -18, 0))], carve=[ell(M(s, (.0990, .2510, .0080)), .0170, .0180, .0080, (0, s * -18, 0))], kc=.006), lambda P, n, s=s: over(br(P, n), '#ffc0a4', soft(e2(P[:, 0], P[:, 1], s * .0985, .2512, .0180, .0190), .0014) * (n[:, 2] > .1)), 'dau', tris=420, voxel=.0017, cull=False)
    F.part('than', field([ell((0, .108, 0), .0540, .0560, .0480), ell((0, .144, 0), .0450, .0300, .0390)], k=.024, disp=fz), lambda P, n: over(br(P, n), CR, soft(e2(P[:, 0], P[:, 1], 0, .1100, .0350, .0440) + .001 * nz3(P, 160, 4), .0018) * (P[:, 2] > 0)), 'than', tris=1000, tint=(.70, .52, .52))
    for s, b in ((1, 'tayL'), (-1, 'tayR')):
        F.part('tay', field([cap(M(s, (.0450, .1460, .004)), M(s, (.0780, .1160, .012)), .0165, .0145), cap(M(s, (.0780, .1160, .012)), M(s, (.0800, .0860, .0400)), .0145, .0140)], k=.008, disp=fz), br, b, tris=460, cull=False, occl=False)
        F.part('ban', field([ell(M(s, (.0800, .0790, .0470)), .0160, .0170, .0150), cap(M(s, (.0690, .0840, .0530)), M(s, (.0620, .0840, .0610)), .0056, .0048)], k=.006), lambda P, n: mix(CR, CR1, ss(-n[:, 1], -.1, 1) * .7), b, tris=320, cull=False, occl=False)
    for s, b in ((1, 'chanL'), (-1, 'chanR')):
        F.part('chan', field([ell((s * .034, .062, .006), .0250, .0320, .0270), cap((s * .037, .050, .004), (s * .040, .022, .002), .0165, .0140)], k=.010, disp=fz), br, b, tris=420, cull=False, occl=False)
        F.part('ban', field([ell((s * .0410, .0130, .0180), .0190, .0140, .0330), cap((s * .0250, .0110, .0160), (s * .0170, .0100, .0290), .0072, .0060)], k=.007, clip=lambda P: -P[:, 1]), lambda P, n: mix(CR, CR1, ss(-n[:, 1], -.1, 1) * .7), b, tris=360, cull=False, occl=False)
    q = [(0, .078, -.036), (.004, .058, -.080), (.018, .062, -.130), (.038, .108, -.158), (.050, .162, -.150), (.052, .194, -.122), (.050, .186, -.096), (.049, .164, -.098), (.049, .160, -.116)]
    F.part('duoi', field(lock(q, .0112, .0078), k=.004, disp=lambda P: .6 * fz(P)), lambda P, n: over(br(P, n), CR1, soft(np.hypot(P[:, 1] - .176, P[:, 2] + .112) - .0290, .003) * (P[:, 1] > .150) * (P[:, 2] > -.118) * .9), 'duoi', tris=760, voxel=.0019, cull=False)
    return F

def nghe():
    J = {'root': (None, (0, 0, 0)), 'than': ('root', (0, .100, -.020)), 'dau': ('than', (0, .190, .070)), 'tai': ('dau', (0, .262, .092)), 'mieng': ('dau', (0, .2000, .150)), 'eyes': ('dau', (0, .2480, .150)), 'duoi': ('than', (0, .176, -.136)),
         'chanTL': ('than', (.044, .100, .050)), 'chanTR': ('than', (-.044, .100, .050)), 'chanSL': ('than', (.046, .100, -.090)), 'chanSR': ('than', (-.046, .100, -.090))}
    F = vat('nghe', J, .24, .42, 1024, .50); A, A1, CR, PK, HF = '#b29c96', '#8c7474', '#f4e2d0', '#e8b4a8', '#584850'; br = furry(A, A1, 2, .45, 120); fz = lambda P: .0011 * nz3(P * np.array([1, .5, 1]), 130, 6, 2)
    def than(P, n):
        x, y, z = P.T; c = br(P, n); c = over(c, CR, ss(-n[:, 1] + .2 * nz3(P, 60, 3), .45, .95) * .6); w = seg2(x, y, [(-.050, .176), (0, .140), (.050, .176)], .0068); return over(c, CR, soft(w + .0014 * nz3(P, 150, 3), .0014) * (z > .03) * .95)
    F.part('than', field([ell((0, .140, -.050), .0740, .0660, .0920), ell((0, .146, .020), .0660, .0640, .0680), cap((0, .160, .030), (0, .205, .072), .0500, .0430)], k=.04, disp=fz), than, 'than', tris=1700, voxel=.0024, tint=(.66, .56, .60))
    def dau(P, n):
        x, y, z = P.T; fr = z > .09; c = br(P, n); c = over(c, CR, soft(e2(x, y, 0, .2060, .0520, .0300) + .001 * nz3(P, 150, 3), .003) * (z > .11)); c = over(c, PK, soft(e2(x, y, 0, .2190, .0300, .0125), .0040) * (z > .13) * .75)
        for s in (-1, 1): c = over(c, '#7a5250', soft(e2(x, y, s * .0165, .2200, .0050, .0036, s * 24), .0007) * (z > .13)); c = over(c, '#ff9a8e', np.exp(-(((x - s * .0600) / .0130) ** 2 + ((y - .2210) / .0085) ** 2)) * .8 * fr); c = over(c, CR, soft(e2(x, y, s * .0370, .2850, .0110, .0050, s * -12), .0012) * fr * .8)
        return c
    F.part('dau', field([ell((0, .250, .096), .0760, .0680, .0680), ell((0, .212, .134), .0500, .0350, .0420), (ell((0, .206, .096), .056, .040, .052), .03)], k=.03, disp=lambda P: fz(P) * .8), dau, 'dau', tris=2100, density=1.35, voxel=.0022, tint=(.66, .56, .60))
    eye_parts(F, .0400, .2540, .0185, .0225, '#2a1c20', '#5a3a30', '#f0b070', ink='#2a1c22', lash=True, wing=.8, lift=.0016, bulge=.0018, base='dau')
    mouth_part(F, .1985, .0165, .0092, inside='#93404a', tongue='#ff9aa2', ink='#5a3a3c', base='dau'); F.parts[-1]['bone'] = 'mieng'
    for s in (-1, 1):
        F.part('sung', field(lock([M(s, (.034, .306, .088)), M(s, (.046, .326, .084)), M(s, (.050, .340, .078))], .0125, .0060), k=.004), lambda P, n: mix('#6a5650', '#d8c0a0', ss(P[:, 1], .312, .336)), 'dau', tris=170, voxel=.0016, cull=False)
        F.part('tai', field([ell(M(s, (.1020, .2660, .084)), .0420, .0210, .0120, (0, s * 16, s * -10)), cap(M(s, (.060, .268, .088)), M(s, (.090, .268, .088)), .0120, .0130)], k=.012, carve=[ell(M(s, (.1040, .2640, .0990)), .0280, .0110, .0080, (0, s * 16, s * -10))], kc=.006), lambda P, n, s=s: over(br(P, n), '#f0b0a4', soft(e2(P[:, 0], P[:, 1], s * .1040, .2650, .0300, .0125, s * -10), .002) * (n[:, 2] > .1)), 'tai', tris=480, voxel=.0018, cull=False)
    F.part('mao', field([q for a, b, r in ((0, .006, .0130), (.014, .022, .0115), (-.014, -.018, .0115), (.004, -.004, .0110)) for q in lock([(a * .5, .312, .096), (a, .328, .114), (b, .318, .138)], r, .002)], k=.006), lambda P, n: mix('#6e5654', '#a07c70', ss(n[:, 1], 0, 1) * .8), 'dau', tris=420, cull=False)
    a = np.array([0, .184, .050]); T = rotm((40, 0, 0))
    def day(P): q = (P - a) @ T; th = np.arctan2(q[:, 0], q[:, 2]); return (np.hypot(np.hypot(q[:, 0], q[:, 2] / 1.0) - .0560, q[:, 1]) - .0078 - .0011 * np.sin(th * 24 + np.arctan2(q[:, 1], np.hypot(q[:, 0], q[:, 2]) - .0560) * 2)) * .85
    F.part('day', field([sdf(day)]), lambda P, n: (lambda q: mix('#eec27c', '#b07c44', ss(-np.sin(np.arctan2(q[:, 0], q[:, 2]) * 24 + np.arctan2(q[:, 1], np.hypot(q[:, 0], q[:, 2]) - .0560) * 2), .2, 1.) * .8))((P - a) @ T), 'than', tris=900, voxel=.0018, cull=False)
    F.part('mo', field([box((0, .1330, .1060), .0170, .0150, .0110, .005, (-6, 0, 0)), cap((0, .114, .1050), (0, .108, .1040), .0040, .0055)], k=.002), lambda P, n: wood('#d89a58', '#a8683c', 90, 0)(P, n), 'than', tris=240, voxel=.0015, cull=False)
    for nm, x, z in (('chanTL', .044, .050), ('chanTR', -.044, .050), ('chanSL', .046, -.090), ('chanSR', -.046, -.090)):
        def leg(P, n): y = P[:, 1]; c = br(P, n); c = over(c, CR, soft(y - .046 + .002 * nz3(P, 140, 3), .0014) * .92); return over(c, HF, soft(y - .0190, .0006))
        F.part('chan', field([ell((x, .100, z), .0290, .0400, .0340), cap((x * 1.02, .080, z), (x * 1.04, .030, z + .002), .0215, .0185), ell((x * 1.04, .0130, z + .006), .0225, .0155, .0245)], k=.014, clip=lambda P: -P[:, 1]), leg, nm, tris=560, voxel=.0021, cull=False, occl=False)
    F.part('duoi', field(lock([(0, .180, -.132), (.004, .160, -.158), (.012, .118, -.168), (.018, .090, -.168)], .0110, .0060) + [ell((.0200, .0740, -.1690), .0125, .0230, .0125), cap((.021, .062, -.169), (.026, .042, -.170), .0100, .0020)], k=.006), lambda P, n: mix(br(P, n), HF, soft(P[:, 1] - .0880, .003)), 'duoi', tris=420, voxel=.0018, cull=False)
    return F

if __name__ == '__main__':
    import time; os.makedirs(OUT, exist_ok=True)
    for nme in ONLY:
        t = time.time(); reset(); r = globals()[nme](); arm = r.build(f'{OUT}/{nme}.glb', dict(kien=60, gacon=72).get(nme, 84)) if isinstance(r, Fig) else r
        body = [c for c in arm.children_recursive if c.type == 'MESH'][0]; P = K(V(body)); print('BEAST', nme, 'tris', tris(body), 'KB', round(os.path.getsize(f'{OUT}/{nme}.glb') / 1024), 'min', P.min(0).round(3).tolist(), 'max', P.max(0).round(3).tolist(), f'{time.time()-t:.0f}s', flush=True)
        for k, az in enumerate((-24, 150)): snapshot(f'{OUT}/{nme}_{k}.png', [arm], size=460, elev=7, azim=az)
        if os.environ.get('MAT'):
            for k, az in enumerate((0, -32, 180)): snapshot(f'{OUT}/{nme}_m{k}.png', [arm], size=1100, elev=4, azim=az, spp=6)
        os.path.exists(f'{OUT}/{nme}.png') and os.remove(f'{OUT}/{nme}.png')
