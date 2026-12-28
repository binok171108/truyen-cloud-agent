"""Ba and Mẹ of Cốm, grown-up proportions:  bpy311 ba_me.py -- OUTDIR ba,me     (cartoon figures, own design of Cốm's world)
The head is made from three outlines (width, front, back) so the face can be long, with cheekbones, a jaw and a chin; shirt and sleeves are one piece
that bends softly at the shoulder. Same nine kit bones, same distances from shoulder to hand as before."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cast_nguoi as CN
from cast_nguoi import *
from cast_nguoi import _mesh_nhanh

HP, NK, SY, LX = .185, .352, .322, .033
def smax(a, b, k): return -smin(-a, -b, k)
def dense(pts, m=240):
    """smooth outline through (y, value) points, sampled along its length, so it can close to zero at the ends"""
    p = np.array(pts, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; q = np.linspace(0, s[-1], m); y, v = PchipInterpolator(s, p[:, 0])(q), PchipInterpolator(s, p[:, 1])(q); o = np.argsort(y); return y[o], v[o]
def unit(f, e=.0007):
    """make a field behave like a true distance near its surface"""
    def g(P):
        d = f(P); near = np.abs(d) < .03; G = np.ones(len(P)); Q = P[near]
        if len(Q): G[near] = np.sqrt(sum(((f(Q + v) - f(Q - v)) / (2 * e)) ** 2 for v in np.eye(3) * e))
        return d / np.maximum(G, .35)
    return g
def outline(width, front, back, n=2.2):
    """a closed form with half width(y), front z(y), back z(y); cross-sections are rounded boxes of power n(y)"""
    W, A, Z = dense(width), dense(front), dense(back); nf = n if callable(n) else (lambda y: n)
    y0, y1 = W[0][0], W[0][-1]
    def f(P):
        y = np.clip(P[:, 1], y0, y1); w = np.maximum(np.interp(y, *W), .0015); a, b = np.interp(y, *A), np.interp(y, *Z); c, h = (a + b) / 2, np.maximum((a - b) / 2, .0015); k = nf(y)
        r = (np.abs(P[:, 0] / w) ** k + np.abs((P[:, 2] - c) / h) ** k) ** (1 / k); return smax(np.maximum((r - 1) * np.minimum(w, h), P[:, 1] - y1), y0 - P[:, 1], .012 if W[1][0] > .005 else .0001)
    return f
class Lon(Fig):          # a grown-up figure
    def __init__(self, name, sx, eye, mouth):
        J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, HP, 0)), 'head': ('spine', (0, NK, 0)), 'armA': ('spine', (sx, SY, 0)), 'armB': ('spine', (-sx, SY, 0)), 'legA': ('root', (LX, HP, 0)), 'legB': ('root', (-LX, HP, 0)), 'mouth': ('head', mouth), 'eyes': ('head', eye)}
        super().__init__(name, J); self.k = .5; self.i = 0; self.le = .009
    def _density(self, ob, k):
        if ob.name.split('.')[0] == 'head':       # the face is unrolled round the head in one sheet, so no seam crosses it
            me = ob.data; lv = np.empty(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', lv); P = K(V(ob))[lv]; a = np.arctan2(P[:, 0], P[:, 2] + .006); st = np.empty(len(me.polygons), np.int64); me.polygons.foreach_get('loop_start', st); n = np.empty(len(st), np.int64); me.polygons.foreach_get('loop_total', n); f = np.repeat(np.arange(len(st)), n)
            hi = np.full(len(st), -9.); np.maximum.at(hi, f, a); lo = np.full(len(st), 9.); np.minimum.at(lo, f, a); a = np.where((hi - lo)[f] > math.pi, np.where(a < 0, a + 2 * math.pi, a), a); g = P[:, 1] - .30 * np.clip(.375 - P[:, 1], 0, .03) * 0
            me.uv_layers.active.data.foreach_set('uv', np.stack([a * .054, g], 1).ravel())
        super()._density(ob, k)
    def add(self, bone, prims, color, k=.007, disp=None, clip=None, name=None, tris=600, **kw):
        self.i += 1; nm = name or f'{bone}{self.i}'; Fig.part(self, nm, field(prims, k=k, disp=disp, clip=clip), color, bone, tris=tris, **kw); return nm

# ───────── the parts both share
def tai(F, x, y, z, skin, h=.0165):
    def c(P, n): d = np.hypot((P[:, 1] - y - .001) / (h * .62), (P[:, 2] - z - .003) / .0062); return over(mix(skin, '#e89a80', .22 + 0 * P[:, 0]), '#c9785f', ss(1 - d, -.1, .7) * .55)
    for s in (-1, 1): F.add('head', [ell((s * x, y, z), .0062, h, .0105, (0, s * -22, s * -6)), ell((s * (x - .001), y - h * .62, z + .001), .0048, .0060, .0062)], c, k=.006, tris=260, voxel=.0014)
def mat(F, cx, cy, hw, hh, ink, iris=.0070, tilt=.0010, low=.72, wing=0., dark='#2a1a18', mid='#5a3626', light='#a8683c', lash=.0011):
    """almond eyes: white, a big warm iris under the lid, a dark upper lash line, a soft lower one"""
    for s in (-1, 1):
        x0 = s * cx
        def uv(x, y, s=s, x0=x0): u = (x - x0) / hw * s; return u, y - cy - tilt * u
        top = lambda u: hh * np.maximum(0, 1 - np.abs(np.clip(u, -1, 1)) ** 2.3) ** .80
        bot = lambda u: -hh * low * np.maximum(0, 1 - np.abs(np.clip(u, -1, 1)) ** 2.2) ** .85
        def shape(x, y, uv=uv):
            u, v = uv(x, y); d = np.maximum(np.maximum(v - top(u) - lash, bot(u) - .0004 - v), (np.abs(u) - 1.10) * hw)
            if wing: d = np.minimum(d, seg2(u * hw, v, [(hw * .72, hh * .62), (hw * 1.10, hh * .34), (hw * 1.36, hh * .74)], lash * .85, .0003))
            return d
        def col(P, n, uv=uv, x0=x0):
            x, y = P[:, 0], P[:, 1]; u, v = uv(x, y); w = .00032; c = mix('#fffdf8', '#cfc4d6', ss(v, hh * .15, hh * 1.0) * .75); iy = cy + hh * .20; r = np.hypot(x - x0, y - iy)
            k = mix(light, mid, ss((y - iy) / iris, -.75, .05)); k = mix(k, dark, ss((y - iy) / iris, -.05, .8)); k = over(k, dark, soft(r - iris * .46, w * 2)); k = over(k, dark, ss(r, iris * .80, iris * .98) * .8)
            a = np.clip(soft(r - iris, w), 0, 1)[:, None]; c = c * (1 - a) + k * a
            c = over(c, '#ffffff', soft(np.hypot(x - x0 + iris * .34, y - iy - iris * .34) - iris * .25, w)); c = over(c, '#ffffff', soft(np.hypot(x - x0 - iris * .38, y - iy + iris * .40) - iris * .11, w) * .9)
            c = over(c, ink, soft(top(u) - .0002 - v, w)); c = over(c, '#9a6a5c', soft(v - bot(u) - .0003, w) * .55); c = over(c, ink, soft((1.0 - np.abs(u)) * hw - .0004, w))
            return over(c, ink, soft(seg2(u * hw, v, [(hw * .72, hh * .62), (hw * 1.10, hh * .34), (hw * 1.36, hh * .74)], lash * .85, .0003), w)) if wing else c
        F.decal('eye', 'head', shape, col, lift=.0009, bulge=.0008, bone='eyes', tris=300, box=((x0 - hw * 1.6, cy - hh * 2, .01), (x0 + hw * 1.6, cy + hh * 2.2, .12)))
def cuoi2(F, y, w, h, lip, lt=.0013, up=.0042, teeth=.74):
    """a wide smile: corners up, upper teeth, thin lips"""
    a = lambda u: up * np.clip(u, -1.15, 1.15) ** 2; top = lambda u: y + a(u); bot = lambda u: y + a(u) - h * np.maximum(0, 1 - np.abs(np.clip(u, -1, 1)) ** 2.1) ** .75
    inn = lambda x, v: np.maximum(np.maximum(v - top(x / w), bot(x / w) - v), np.abs(x) - w)
    def col(P, n):
        x, v = P[:, 0], P[:, 1]; u = x / w; d = inn(x, v); c = mix(lip, '#ffffff', ss(v, y - h * .4, y - h * 1.3) * .16); m = soft(d, .0003); c = over(c, '#7c2f3c', m)
        t = np.maximum(np.maximum(d + .0003, top(u) - v - h * teeth * np.maximum(.25, 1 - np.abs(u) ** 2.4)), 0 * v - 1); c = over(c, '#fffdf7', soft(t, .0003)); q = np.abs(((x / (w * .27)) + .5) % 1 - .5) * w * .27
        c = over(c, '#d9cbcf', soft(q - .00016, .00022) * soft(t, .0003) * .55); return over(c, mix(lip, '#5a2430', np.array([.55]))[0], soft(np.maximum(np.abs(v - top(u)) - .0003, np.abs(x) - w * 1.02), .0003) * .8)
    F.decal('mouth', 'head', lambda x, v: inn(x, v) - lt, col, lift=.0008, bone='mouth', tris=320, voxel=.0007, box=((-w * 1.5, y - h * 1.8, .01), (w * 1.5, y + h * 1.4, .12)))
def tay(F, sx, skin, r0=.0168, r1=.0118, al=.104, k=1., vai=None, ex=.60):
    for s, b in ((1, 'armA'), (-1, 'armB')):
        sh, el, ha = np.array((s * sx, SY, 0)), np.array((s * (sx + al * .20), SY - al * .48, al * .24)), np.array((s * (sx + al * .32), SY - al * .90, al * .62)); w = ha + np.array([0, -.0050, .0030]); q = lambda *a: tuple(w + np.array([s * a[0], a[1], a[2]]) * k)
        P_ = [(cap(tuple(sh + (el - sh) * .80), tuple(el), r0 * .94, r0 * .92), .010), (cap(tuple(el), tuple(el + (ha - el) * .45), r0 * .94, r0 * .86), .010), (cap(tuple(el + (ha - el) * .45), tuple(ha), r0 * .86, r1), .010), (ell(q(0, -.002, .003), .0128 * k, .0140 * k, .0125 * k, (30, 0, 0)), .008)]
        for i, x in enumerate((.0088, .0030, -.0030, -.0086)): P_ += [(cap(q(x, -.0085, .0085), q(x * .92, -.0165 + abs(x - .001) * .22, .0150), .0044 * k, .0038 * k), .0018)]
        P_ += [(cap(q(-.0095, .0010, .0070), q(-.0145, -.0010, .0165), .0048 * k, .0042 * k), .005)]
        s0, e0 = np.array((s * sx * .84, SY - .0085, 0)), el; u = (e0 - s0) / np.linalg.norm(e0 - s0); L = np.linalg.norm(e0 - s0) * (ex + .14)
        sk = (lambda P, n, s0=s0, u=u, L=L: over(F.skinf(P, n), vai, soft((P - s0) @ u - L + .0030, .0005))) if vai else F.skinf      # what the sleeve hides is painted like the shirt
        F.add(b, P_, sk, tris=860, cull=False, voxel=.0016)
def ao_thun(F, sx, prof, color, ex=.60, r0=.0245, r1=.0232, al=.104, tris=2300, fold=None, y0=.168):
    """T-shirt: body and short sleeves in one skin; the sleeves follow the arms through soft weights"""
    A0 = shell(prof, y0, .345, fold=fold)['sdf']; A = A0; B_ = {}
    for s, b in ((1, 'armA'), (-1, 'armB')):
        sh, el = np.array((s * sx * .84, SY - .0085, 0)), np.array((s * (sx + al * .20), SY - al * .48, al * .24)); u = (el - sh) / np.linalg.norm(el - sh); L = np.linalg.norm(el - sh) * (ex + .14); e = sh + u * L; c = cap(tuple(sh), tuple(e + u * .02), r0, r1)['sdf']
        B_[b] = (lambda P, c=c, e=e, u=u: smax(c(P), (P - e) @ u, .003))
    def f(P): d = A(P); [d := smin(d, g(P), .017) for g in B_.values()]; return d
    def wt(P):
        a = A(P); W = {b: ss(a - g(P), -.004, .014) * ss(np.abs(P[:, 0]), sx * .62, sx * 1.02) * (P[:, 0] * (1 if b == 'armA' else -1) > 0) for b, g in B_.items()}; W['spine'] = 1 - W['armA'] - W['armB']; return W
    F.sleeves = B_; Fig.part(F, 'ao', unit(f), lambda P, n: color(P, n, np.minimum(B_['armA'](P), B_['armB'](P)) < A(P)), 'spine', tris=tris, weights=wt, cull=False, voxel=.0019)
def coao2(F, col, rib, r=.0262, y=.3475, tr=.0036, dip=.0060):
    q = [(math.sin(t) * r * 1.10, y - dip * (.5 + .5 * math.cos(t)), math.cos(t) * r - .001) for t in np.linspace(0, 2 * math.pi, 25)]; F.add('spine', [cap(a, b, tr, tr) for a, b in zip(q, q[1:])], lambda P, n: mix(col, rib, .30 + .25 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 70)), k=.0, tris=560, cull=False, voxel=.0015)
def cotay2(F, sx, at_, s, r, col, face=None, w=.0040):
    F.tayp = (sx, SY, .104); CN.HX, h0 = .32, CN.HX; CN.ctay(F, s, at_, r, col, face, w); CN.HX = h0
def quan2(F, col, shoe, sole, pw=.0575, pd=.0475, lw=.0264, r1=.0225):
    """trousers in one skin: hips follow the spine, each leg its own bone"""
    dk = mix(col, '#2a2030', np.array([.30]))[0]; A = field([([ell((0, HP + .006, .001), pw * .98, .034, pd * .97)], .0)]); L_ = {b: cap((s * LX, HP - .010, 0), (s * LX * 1.05, .030, .002), lw, r1)['sdf'] for s, b in ((1, 'legA'), (-1, 'legB'))}
    def f(P): d = smin(L_['legA'](P), L_['legB'](P), .004); d = smin(d, A(P), .016); return np.maximum(np.maximum(d, P[:, 1] - HP - .012), .0275 - P[:, 1])
    def wt(P): t = ss(-P[:, 1], -(HP - .004), -(HP - .042)); q = ss(P[:, 0], -.004, .004); return {'spine': 1 - t, 'legA': t * q, 'legB': t * (1 - q)}
    Fig.part(F, 'quan', unit(f), fabric(lambda P, n: over(flatc(P, col), dk, soft(np.abs(P[:, 1] - .0380) - .0009, .0005) * .8)), 'spine', tris=1500, weights=wt, cull=False, voxel=.0021)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x1 = s * LX * 1.06
        F.add(b, [ell((x1, .0190, .0120), .0215, .0185, .0350), ell((x1, .0230, -.0060), .0185, .0185, .0190)], lambda P, n: over(over(mix(shoe, '#ffffff', ss(n[:, 1], .5, 1) * .14), sole, soft(P[:, 1] - .0068, .0005)), mix(shoe, '#2a1c24', np.array([.45]))[0], soft(np.abs(P[:, 1] - .0085) - .0006, .0004) * .6), k=.012, clip=lambda P: -P[:, 1], tris=440, cull=False)
def da(skin, warm='#f2a58c'): return lambda P, n: mix(skin, warm, ss(-n[:, 1], .1, 1) * .22)

KI = os.environ.get('KIEU', 'A')          # A softer and rounder, B a little longer, closer to the people it is drawn from
def egg(W, H, C, rows, top):
    Y = lambda t: C + H * t; r = lambda k, p: [(Y(t), v * k) for t, v in p]
    core = outline(r(W, rows), r(W, [(-.005, .60), (.05, .74), (.14, .84), (.26, .895), (.40, .91), (.54, .90), (.68, .86), (.80, .74), (.90, .46), (.95, -.02)]), r(W, [(-.005, .20), (.05, .02), (.14, -.30), (.28, -.66), (.45, -.90), (.62, -.97), (.78, -.86), (.88, -.62), (.93, -.34), (.95, -.02)]), n=2.04)
    return [(sdf(core), 0), (ell((0, Y(top), -.004), W * 1.0, H * (1 - top), W * .955), .010)]
def mieng(F, y, w, h, line, up=.0036, teeth=.60, lt=.0006):
    """a soft open smile: one white band, a warm inside, no hard outline"""
    a = lambda u: up * np.clip(u, -1.2, 1.2) ** 2; top = lambda u: y + a(u); bot = lambda u: y + a(u) - h * np.maximum(0, 1 - np.abs(np.clip(u, -1, 1)) ** 2.2) ** .62; inn = lambda x, v: smax(np.maximum(v - top(x / w), bot(x / w) - v), np.abs(x) - w, .0012)
    def col(P, n):
        x, v = P[:, 0], P[:, 1]; u = x / w; d = inn(x, v); c = flatc(P, line); c = over(c, '#a4444e', soft(d + .0001, .0004)); c = over(c, '#f2929a', soft(np.maximum(d + .0004, e2(x, v, 0, y - h * 1.02, w * .60, h * .42)), .0005))
        return over(c, '#fffaf4', soft(np.maximum(d + .0005, top(u) - v - h * teeth * np.sqrt(np.maximum(.05, 1 - np.clip(u, -1, 1) ** 2))), .0004))
    F.decal('mouth', 'head', lambda x, v: inn(x, v) - lt, col, lift=.0008, bone='mouth', tris=260, voxel=.0007, box=((-w * 1.5, y - h * 1.8, .01), (w * 1.5, y + h * 1.6, .12)))
def moi(F, y, w, up, lo, line, light, cong=.0026):
    """full soft lips that close to a point at each corner, a cupid's bow, a small smile with one white band"""
    a = lambda u: cong * np.clip(u, -1.3, 1.3) ** 2; k = lambda u, p: np.maximum(0, 1 - np.clip(np.abs(u), 0, 1) ** 2) ** p
    U = lambda u: y + a(u) + up * k(u, .75) * (1 - .30 * np.exp(-(u / .17) ** 2)); D = lambda u: y + a(u) - lo * k(u, .56)
    ui = lambda u: y + a(u) + up * .10 * k(u / .84, 1.); di = lambda u: y + a(u) - lo * .60 * k(u / .84, .60)
    lens = lambda x, v: np.maximum(np.maximum(v - U(x / w), D(x / w) - v), np.abs(x) - w)
    def col(P, n):
        x, v = P[:, 0], P[:, 1]; u = x / w; c = flatc(P, line); c = mix(c, light, np.exp(-((u / .42) ** 2 + ((v - y - a(u) + lo * .80) / (lo * .13)) ** 2)) * .75); c = mix(c, light, np.exp(-((u / .50) ** 2 + ((v - y - up * .62) / (up * .22)) ** 2)) * .30)
        d = np.maximum(np.maximum(v - ui(u), di(u) - v), np.abs(x) - w * .84); c = over(c, '#a8424f', soft(d, .00035)); return over(c, '#fffaf4', soft(np.maximum(d + .0003, y + a(u) - lo * .38 * k(u / .84, .9) - v), .00035))
    F.decal('mouth', 'head', lambda x, v: lens(x, v), col, lift=.0008, bone='mouth', tris=420, voxel=.0005, box=((-w * 1.2, y - lo * 1.5, .01), (w * 1.2, y + up + cong * 1.6, .12)))
def matcom(F, cx, cy, rx, ry, eye, wing=0, lid=.0):
    CN._eye(F, cx, cy, rx, ry, eye, mix(eye, '#c8784a', np.array([.55]))[0], mix(eye, '#f0b078', np.array([.72]))[0], ink='#33222c', lash=True, wing=wing)
    for p in F.parts[-2:]: p['tris'] = 560
def mat_da(skin, F, W, Y, hong, may, mw, by, ny, amt=.60):
    """soft skin: a blush like Cốm's, thin brows, one warm dot on the nose"""
    def f(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .01; c = mix(skin, '#f6b49c', ss(-n[:, 1], .2, 1) * .18); bx = W * .60; yb = Y(.262)
        for s in (-1, 1):
            c = over(c, hong, np.exp(-(((x - s * bx) / (W * .185)) ** 2 + ((y - yb) / (W * .105)) ** 2) * 1.1) * amt * fr)
            c = over(c, may[0], soft(seg2(x, y, [(s * a, b) for a, b in by], *mw), .0006) * may[1] * fr)
        return over(c, '#f0977f', np.exp(-((x / .0052) ** 2 + ((y - ny) / .0040) ** 2)) * .42 * fr)
    return f
def mem(path, head, k=.38):
    """light the face evenly: its normals lean to the front, so no hard edge of shade runs down a cheek"""
    d = bytearray(open(path, 'rb').read()); jl = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + jl]); o = 28 + jl; A = j['meshes'][0]['primitives'][0]['attributes']; g = lambda i: (j['accessors'][i], j['bufferViews'][j['accessors'][i]['bufferView']])
    a, v = g(A['POSITION']); P = np.frombuffer(d, '<f4', a['count'] * 3, o + v['byteOffset']).reshape(-1, 3).astype(float); a, v = g(A['NORMAL']); q = o + v['byteOffset']; N_ = np.frombuffer(d, 'i1', a['count'] * 4, q).reshape(-1, 4).copy(); n = N_[:, :3] / 127.
    w = (np.abs(head(P)) < .0028) * ss(P[:, 1], .345, .375) * ss(n[:, 2], -.35, .35) * k; n = n * (1 - w)[:, None] + np.array([0, .18, .98]) * w[:, None]; n /= np.linalg.norm(n, axis=1, keepdims=True); N_[:, :3] = np.round(n * 127); d[q:q + N_.nbytes] = N_.tobytes(); open(path, 'wb').write(d)
def khoi(W, Y, ey, ny, my, cx, erx, ery, nose=1., lip=0.):
    """the modelling of the face: cheeks, a real nose tip, lips and chin that stand out, shallow eye sockets, a dip under the lip"""
    A = [([ell((s * W * .47, Y(.300), W * .575), W * .27, W * .225, W * .235) for s in (-1, 1)], .024), (cap((0, ey - .004, W * .800), (0, ny + .004, W * .875), .0036 * nose, .0046 * nose), .016), (ell((0, ny, W * .955), .0062 * nose, .0052 * nose, .0058 * nose), .0075),
         ([ell((s * .0052 * nose, ny - .0010, W * .900), .0036 * nose, .0032 * nose, .0040 * nose) for s in (-1, 1)], .006), (ell((0, my + .0010, W * .745), W * .30, W * .185, W * .150), .022), (ell((0, Y(.050), W * .600), W * .185, W * .135, W * .165), .022)]
    if lip: A += [(ell((0, my - .0070 * lip, W * .885), .0076 * lip, .0024 * lip, .0040), .005)]
    C_ = [ell((s * cx, ey + .0010, W * 1.020), erx * 1.62, ery * 1.36, W * .205) for s in (-1, 1)] + [ell((0, my - .0118, W * 1.010), .0090, .0040, W * .140)]
    return A, C_
def bongda(c0, W, Y, ey, ny, my, cx, erx, ery, hairf, a=1., am=(.915, .735, .690)):
    """painted light and shade that follows the form, warm like Cốm's: sides, under the chin and nose, under the fringe, round the eyes; light on brow, cheeks, nose, chin"""
    def f(P, n):
        c = np.asarray(c0(P, n), float); x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .01; ax = np.abs(x)
        d = np.minimum(hairf(P + np.array([0, .0050, .0040])), hairf(P + np.array([0, .0100, .0050]))); toc = (1 - ss(d, -.001, .0150)) * ss(y, Y(-.05), Y(.18))
        ben = ss(np.abs(n[:, 0]), .45, 1.) * .50; duoi = ss(-n[:, 1], .15, .90) * (.70 - .40 * ss(y, Y(.10), Y(.36))); co = ss(-(y - Y(.03)), -.014, .012) * .50 * ss(-P[:, 2], -W * .75, -W * .35)
        eo = e2(ax, y, cx, ey + .0012, erx * 1.10, ery * 1.12); mat_ = np.exp(-(np.maximum(eo, 0) / .0052) ** 2) * (.34 + .26 * ss(y, ey, ey + ery)) * fr; goc = np.exp(-(((ax - cx * .46) / .0060) ** 2 + ((y - ey - .001) / .0100) ** 2)) * .34 * fr
        mui = np.exp(-((x / .0072) ** 2 + ((y - ny + .0062) / .0026) ** 2)) * .62 * fr + np.exp(-(((ax - .0078) / .0030) ** 2 + ((y - ny + .0004) / .0050) ** 2)) * .22 * fr; moi = np.exp(-((x / .0095) ** 2 + ((y - my + .0118) / .0024) ** 2)) * .42 * fr + np.exp(-(((ax - .0175) / .0032) ** 2 + ((y - my - .0030) / .0042) ** 2)) * .20 * fr
        t = np.clip(a * (toc * .78 + ben + duoi + co + mat_ + goc + mui + moi), 0, 1.15)[:, None]; c = c * (1 - t * (1 - np.array(am)))
        s_ = np.exp(-((x / (W * .42)) ** 2 + ((y - Y(.665)) / .0135) ** 2)) * .34 + np.exp(-(((ax - W * .50) / (W * .20)) ** 2 + ((y - Y(.335)) / .0072) ** 2)) * .50 + np.exp(-(((x + .0010) / .0030) ** 2 + ((y - ny - .0022) / .0026) ** 2)) * .85 + np.exp(-((x / .0024) ** 2 + ((y - (ey + ny) / 2) / .0085) ** 2)) * .26 + np.exp(-((x / .0095) ** 2 + ((y - Y(.045)) / .0050) ** 2)) * .34
        return over(c, '#fffaf2', np.clip(s_, 0, 1) * (1 - t[:, 0] * .8) * fr)
    return f
def mat_truoc(f, x, y):      # where the front of a form lies at x, y
    z = np.linspace(.11, -.02, 261); d = f(np.stack([np.full(261, x), np.full(261, y), z], 1)); h = np.nonzero(d <= 0)[0]; return z[h[0]] if len(h) else 0.

# ───────── Ba
def ba():
    A = KI == 'A'; SK, SH, SH1, NV, HC = '#ffdec2', '#eebb39', '#cf9626', '#4c4a86', '#38303a'; sx = .067; W, C, H = (.0675, .357, .168) if A else (.0630, .355, .172); Y = lambda t: C + H * t
    ey = Y(.455 if A else .465); ny = Y(.305 if A else .315); my = Y(.185 if A else .190)
    F = Lon('ba', sx, (0, ey, W * .85), (0, my, W * .85)); F.skinf = da(SK, '#f6b49c')
    rows = [(-.005, .27), (.05, .450), (.12, .625), (.21, .768), (.32, .890), (.45, .980), (.60, 1.), (.74, .955), (.84, .82), (.90, .60), (.94, .30), (.95, 0)] if A else [(-.005, .30), (.05, .480), (.12, .650), (.21, .790), (.32, .895), (.45, .970), (.60, 1.), (.74, .965), (.84, .83), (.90, .60), (.94, .30), (.95, 0)]
    cx = W * .395; E = (.0112, .0146); K_, C_ = khoi(W, Y, ey, ny, my, cx, *E, nose=1.08); head = unit(field(egg(W, H, C, rows, .66) + K_ + [(cap((0, .320, -.006), (0, Y(.12), -.005), .0238, .0225), .012)], carve=C_, kc=.014))
    phi = lambda P: np.degrees(np.abs(np.arctan2(P[:, 0], P[:, 2] + .004))); fh = .800 if A else .812
    L3 = lambda a: Y(PchipInterpolator([0, 20, 40, 52, 64, 80, 100, 130, 160, 181], [fh + .004, fh - .004, fh - .034, fh - .062, .725, .700, .690, .640, .590, .575])(a)); L0 = lambda a: Y(PchipInterpolator([0, 40, 50, 58, 67, 76, 82, 90, 100, 112, 140, 181], [fh, fh - .02, .71, .62, .53, .435, .40, .50, .50, .34, .17, .14])(a))
    da_ = mat_da(SK, F, W, Y, '#f7a898', ('#4a3b40', .88), (.00170, .00080) if A else (.00200, .00090), [(W * .20, Y(.622)), (W * .36, Y(.638)), (W * .52, Y(.632)), (W * .65, Y(.604))] if A else [(W * .19, Y(.606)), (W * .36, Y(.622)), (W * .53, Y(.617)), (W * .67, Y(.590))], ny, .42)
    def mau(P, n):
        y = P[:, 1]; c = da_(P, n); a = phi(P); l = L0(a); k = ss(y, l - .003, L3(a) + .004) ** 1.25 * ss(a, 44, 58); g = 1 + nz3(P, 1300, 5, 2) * .10; return over(c, mix(HC, SK, np.array([.12]))[0], np.clip(k * g * .97, 0, 1))
    def toc(P):
        a = phi(P); e = P[:, 1] - L3(a); sd = ss(a, 40, 66); h = .0003 + .0040 * ss(e, 0, .016) * (1 - sd) + .0030 * ss(e, 0, .034) * sd + .0040 * ss(P[:, 1], Y(.80), Y(1.0)); q = np.arctan2(P[:, 0], P[:, 2] + .02); return smax(head(P) - h - .0013 * np.sin(q * 9 + P[:, 1] * 60) * ss(np.hypot(P[:, 0], P[:, 2] + .02), .008, .030) * ss(e, .004, .02) * ss(-a, -70, -40), -e * .8, .0060)
    Fig.part(F, 'head', head, bongda(mau, W, Y, ey, ny, my, cx, *E, toc), 'head', tris=3800, density=1.6, voxel=.0015, ao=.55, tint=(.86, .64, .60))
    hp_ = hair_paint(HC, mix(HC, '#2a1a34', np.array([.42]))[0], mix(HC, '#fff4e0', np.array([.42]))[0], (.004, Y(.62), -.012), 26, (.66, .13), 4, .34)
    def mtoc(P, n): e = P[:, 1] - L3(phi(P)); return over(hp_(P, n), mix(HC, SK, np.array([.22]))[0], (1 - ss(e, 0, .016)) * .60 * ss(phi(P), 40, 60))
    Fig.part(F, 'toc', toc, mtoc, 'head', tris=1500, density=1.0, voxel=.0018, cull=False, ao=.6); tai(F, W * .985, Y(.405), -.004, SK, h=.0160)
    matcom(F, cx, ey, *((.0112, .0146) if A else (.0101, .0126)), '#3a2826')
    if A: mieng(F, my, .0155, .0086, '#c27468')
    else: mieng(F, my, .0172, .0092, '#bd7064', up=.0042, teeth=.66)
    # round, slightly square glasses round the eyes
    g = []; RX, RY = (.0212, .0200) if A else (.0204, .0182); X0 = cx + .0006; zs = lambda x, y: mat_truoc(head, x, y) + .0058; tr = .00115
    for s in (-1, 1):
        P_ = [(s * X0 + RX * np.sign(math.cos(t)) * abs(math.cos(t)) ** .86, ey - .0004 + RY * np.sign(math.sin(t)) * abs(math.sin(t)) ** .86) for t in np.linspace(0, 2 * math.pi, 29)]; m = [zs(s * abs(x) if abs(x) < W * .80 else s * W * .80, y) for x, y in P_]; zc = np.polyfit([p[0] * s for p in P_], m, 2); zf = lambda x: float(np.polyval(zc, x * s)) + .0012
        g += [cap((a[0], a[1], zf(a[0])), (b[0], b[1], zf(b[0])), tr) for a, b in zip(P_, P_[1:])]; e = s * (X0 + RX); g += [cap((e, ey + .0040, zf(e)), (s * W * 1.02, ey + .0040, .016), tr), cap((s * W * 1.02, ey + .0040, .016), (s * W * 1.02, ey + .0020, -.002), tr)]; zi = zf(s * (X0 - RX))
    g += [cap((-(X0 - RX), ey + .0036, zi), (0, ey + .0054, zi + .0010), tr), cap((0, ey + .0054, zi + .0010), (X0 - RX, ey + .0036, zi), tr)]
    F.add('head', g, '#4a4048', k=.0, tris=1700, voxel=.0008, cull=False, occl=False, ao=0)
    def ao(P, n, tay_):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > 0; c = mix(SH, SH1, ss(nz3(P * np.array([1, .6, 1]), 60, 4, 2), .1, 1.) * .22); X, Y_ = x, y - .2670
        for q in range(5): t = q * 2 * math.pi / 5; tip = (math.sin(t) * .0165, math.cos(t) * .0165); c = over(c, NV, soft(seg2(X, Y_, [(0, 0), (tip[0] * .62, tip[1] * .62), tip], .0058, .0015), .0005) * fr * ~tay_)
        c = over(c, NV, soft(seg2(X, Y_, [(-.0230, -.0165), (-.0115, -.0230), (0, -.0245), (.0115, -.0230), (.0230, -.0165)], .0013, .0013), .0004) * fr * ~tay_); return over(c, SH1, soft(np.abs(y - .1750) - .0005, .0004) * .8 * ~tay_)
    ao_thun(F, sx, [(.168, .0635, .0530), (.200, .0615, .0525), (.240, .0620, .0525), (.275, .0650, .0530), (.300, .0660, .0500), (.316, .0640, .0455), (.328, .0550, .0395), (.338, .0410, .0335), (.345, .0310, .0295)], ao, r0=.0238, r1=.0225, fold=lambda a, y: .0014 * np.sin(a * 5 + 1) * np.clip((.23 - y) / .06, 0, 1))
    coao2(F, SH, SH1, r=.0285, y=.3440, dip=.0080); quan2(F, '#4a4756', '#f7f2ea', '#cfd6e6'); tay(F, sx, SK, r0=.0156, r1=.0112, k=.98, vai=SH1, ex=.60); cotay2(F, sx, .74, 1, .0142, '#3c3947', ('#3c3947', '#5b6a9a'), w=.0040)
    b = F.build(f'{OUT}/ba.glb', 82); mem(f'{OUT}/ba.glb', head); return b

# ───────── Mẹ
def me():
    SK, DE, DE1 = '#ffe3d3', '#4a4655', '#736c84'; H0, H1, HS = '#5d3f36', '#36221f', '#dcae90'; sx = .056; W, C, H = .0640, .358, .156; Y = lambda t: C + H * t
    ey = Y(.442); ny = Y(.302); my = Y(.196); cx = W * .392; E = (.0125, .0165)
    F = Lon('me', sx, (0, ey, W * .85), (0, my, W * .85)); F.skinf = da(SK, '#f6b49c')
    rows = [(-.005, .24), (.040, .450), (.10, .665), (.19, .830), (.31, .938), (.45, .990), (.60, 1.), (.74, .945), (.84, .80), (.90, .58), (.94, .30), (.95, 0)]
    K_, C_ = khoi(W, Y, ey, ny, my, cx, *E, nose=.86, lip=1.); head = unit(field(egg(W, H, C, rows, .66) + K_ + [(cap((0, .320, -.008), (0, Y(.12), -.006), .0180, .0172), .012)], carve=C_, kc=.013))
    da_ = mat_da(SK, F, W, Y, '#ff96a0', ('#74504a', .86), (.00135, .00050), [(W * .20, Y(.634)), (W * .35, Y(.648)), (W * .52, Y(.643)), (W * .68, Y(.612))], ny, .70)
    # hair made of layered locks, like Cốm's: a parting on her left, a fringe that sweeps over the brow, waves down to the shoulders
    P0, P1, P2 = (.013, .5160, .018), (.013, .5130, .030), (.013, .5180, .000); G = lambda s, p: [(s * a, b, c) for a, b, c in p]; L = []
    L += [lock([P0, (-.016, .5050, .0440), (-.042, .4790, .0530), (-.0600, .4460, .0470), (-.0655, .4100, .0350)], .0125, .0040), lock([P1, (-.010, .4960, .0540), (-.034, .4700, .0610), (-.0535, .4440, .0530), (-.0610, .4200, .0430)], .0090, .0013),
          lock([P2, (-.034, .5080, .0230), (-.0600, .4760, .0290), (-.0705, .4340, .0200), (-.0700, .3960, .0150)], .0150, .0070),
          lock([P0, (.0360, .5000, .0420), (.0560, .4710, .0450), (.0650, .4360, .0370), (.0670, .4040, .0310)], .0120, .0040), lock([P1, (.0290, .4920, .0510), (.0470, .4660, .0545), (.0580, .4380, .0480), (.0625, .4170, .0420)], .0084, .0012),
          lock([P2, (.0440, .5050, .0200), (.0650, .4720, .0240), (.0720, .4320, .0170), (.0700, .3960, .0140)], .0150, .0070)]
    for s, u in ((-1, 0.), (1, .006)):
        L += [lock(G(s, [(.0480, .4680, .0230), (.0635, .4290 - u, .0270), (.0680, .3980 - u, .0315), (.0650, .3700 - u, .0420), (.0545, .3470 - u, .0470), (.0635, .3200 - u, .0550), (.0625, .2980 - u, .0610), (.0465, .2810 - u, .0610), (.0390, .2830 - u, .0590)]), .0108, .0020, 5),
              lock(G(s, [(.0490, .4680, .0060), (.0640, .4300 + u, .0100), (.0705, .3930 + u, .0130), (.0670, .3600 + u, .0180), (.0670, .3340 + u, .0240), (.0730, .3070 + u, .0330), (.0690, .2830 + u, .0390), (.0550, .2690 + u, .0400)]), .0142, .0028, 5),
              lock(G(s, [(.0460, .4680, -.0200), (.0605, .4260, -.0230), (.0695, .3860, -.0250), (.0665, .3490 - u, -.0290), (.0690, .3200, -.0360), (.0750, .2920 - u, -.0400), (.0670, .2680, -.0400), (.0520, .2580, -.0350)]), .0165, .0032, 5),
              lock(G(s, [(.0280, .4700, -.0380), (.0400, .4300, -.0490), (.0480, .3760, -.0590), (.0450, .3360 + u, -.0640), (.0500, .3010, -.0660), (.0450, .2700 - u, -.0620), (.0330, .2560, -.0530)]), .0200, .0036, 5),
              lock(G(s, [(.0600, .4420, .0460), (.0655, .4120 - u, .0470), (.0620, .3850 - u, .0525), (.0545, .3650 - u, .0520), (.0560, .3490 - u, .0510), (.0515, .3400 - u, .0500)]), .0056, .0008, 5)]
    L += [lock([(0, .4750, -.0450), (0, .4300, -.0580), (.0060, .3720, -.0710), (-.0050, .3320, -.0690), (.0050, .2960, -.0700), (0, .2640, -.0640), (.0020, .2520, -.0550)], .0245, .0045, 5)]
    crown = (.010, .5190, -.006); xo = strands(crown, 26, .0013, 3)
    toc = field([ell((0, .4530, -.0050), .0715, .0700, .0725), ell((0, .4000, -.0300), .0680, .0780, .0450)] + [(q, .0060) for q in L], k=.020, carve=[ell((0, .4140, .0770), .0580, .0760, .0600), cap((0, .358, .040), (0, .270, .075), .043, .042)], kc=.008, disp=xo)
    def toc2(P): return np.minimum(toc(P), khoa(P))
    khoa = field([(q, .0) for q in L], disp=xo)      # the locks themselves are never cut by the opening
    Fig.part(F, 'head', head, bongda(da_, W, Y, ey, ny, my, cx, *E, toc2, .85, (.950, .780, .760)), 'head', tris=4400, density=1.6, voxel=.0014, ao=.40, tint=(.92, .74, .72))
    matcom(F, cx, ey, *E, '#4a2c22', wing=1.12); moi(F, my, .0140, .0023, .0066, '#e8788a', '#ffc2c8', .0034)
    hp_ = hair_paint(H0, H1, HS, crown, 30, (.46, .14), 4, .52); one = [field([(q, .0)]) for q in L]
    def lop(P):
        """each lock a shade of its own, and a dark line where two of them meet"""
        D = np.stack([g(P) for g in one], 1); o = np.argsort(D, 1)[:, :2]; i = np.arange(len(P)); d1, d2 = D[i, o[:, 0]], D[i, o[:, 1]]; return (1 - ss(d2 - d1, .0002, .0042)) * ss(-d1, -.006, -.001), (np.sin(o[:, 0] * 2.4) * .5 + .5) * ss(-d1, -.008, -.002)
    def mtoc(P, n):
        c = hp_(P, n); y = P[:, 1]; a = np.arctan2(P[:, 0], P[:, 2] + .01); s = nz3(np.stack([np.cos(a) * 34, np.sin(a) * 34, y * 7], 1), 1, 8, 2); c = mix(c, H1, ss(-n[:, 2] * np.sign(P[:, 2]) , .2, 1.) * .22); q = np.stack([np.cos(a) * 70, np.sin(a) * 70, y * 2.2], 1); t = nz3(q, 1, 21, 1); c = mix(c, H1, ss(t, .10, .60) * .34); c = mix(c, '#84594a', ss(-t, .16, .65) * .30)
        song = np.exp(-((n[:, 1] - .22) / .16) ** 2) * ss(-y, -.415, -.385) * ss(s, -.4, .4); khe, sac = lop(P); c = mix(c, '#7d5446', sac * .30); c = mix(over(c, HS, song * .30), '#2c1a1a', khe * .62); return c
    Fig.part(F, 'toc', toc2, mtoc, 'head', tris=7600, density=1.05, voxel=.0018, cull=True, ao=1.0, tint=(.46, .38, .40))
    def ao(P, n, tay_): y = P[:, 1]; c = mix(DE, DE1, ss(nz3(P * np.array([1, .6, 1]), 60, 7, 2), .1, 1.) * .30); return over(c, DE1, soft(np.abs(y - .1740) - .0006, .0004) * .9 * ~tay_)
    ao_thun(F, sx, [(.168, .0625, .0535), (.190, .0590, .0515), (.225, .0515, .0460), (.250, .0520, .0480), (.278, .0560, .0515), (.300, .0565, .0480), (.315, .0545, .0415), (.327, .0450, .0345), (.337, .0330, .0285), (.345, .0255, .0245)], ao, r0=.0200, r1=.0190, ex=.56, fold=lambda a, y: .0014 * np.sin(a * 7) * np.clip((.215 - y) / .045, 0, 1))
    coao2(F, DE, DE1, r=.0230, y=.3435, tr=.0030, dip=.0090); quan2(F, '#6b6684', '#fff0dc', '#e8a27c', pw=.0525, pd=.0440, lw=.0246, r1=.0215); tay(F, sx, SK, r0=.0132, r1=.0094, k=.88, vai=DE, ex=.56); cotay2(F, sx, .80, -1, .0110, '#ffc94a', w=.0012)
    b = F.build(f'{OUT}/me.glb', 82); mem(f'{OUT}/me.glb', head); return b

if __name__ == '__main__':
    import time; os.makedirs(OUT, exist_ok=True)
    for nme in [n for n in ONLY if n in ('ba', 'me')]:
        t = time.time(); reset(); arm = globals()[nme](); body = [c for c in arm.children_recursive if c.type == 'MESH'][0]; P = K(V(body)); print('BEAST', nme, 'tris', tris(body), 'KB', round(os.path.getsize(f'{OUT}/{nme}.glb') / 1024), 'min', P.min(0).round(3).tolist(), 'max', P.max(0).round(3).tolist(), f'{time.time()-t:.0f}s', flush=True)
        if os.environ.get('MAT'):
            for k, az in enumerate((0, -35, -90, 180)): snapshot(f'{OUT}/{nme}_m{k}.png', [arm], size=900, elev=3, azim=az, spp=6)
        os.path.exists(f'{OUT}/{nme}.png') and os.remove(f'{OUT}/{nme}.png')
