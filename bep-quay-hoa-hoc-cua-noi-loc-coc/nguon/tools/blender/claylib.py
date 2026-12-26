"""Clay toolkit for the bephoahoc book (headless Blender, bpy 5).
A model = clay masses (ellipsoids, tapered capsules, rounded boxes, lathes, extrusions) -> joined -> voxel remesh into ONE surface
-> sculpt strokes (crease / ridge / draw / dent / clay noise) -> vertex paint by the nearest mass + cavity shading -> decimate -> GLB.
All coordinates are KIT coords: x right, y up, z toward the camera, metres. Origin = bottom centre unless noted.
"""
import bpy, bmesh, math, random, os, sys, json, struct
import numpy as np
from mathutils import Vector, Matrix, noise
from scipy.spatial import cKDTree
from scipy import sparse

# ───────── basics
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def link(ob):
    bpy.context.scene.collection.objects.link(ob); return ob

def activate(ob):
    vl = bpy.context.view_layer; vl.update()          # without the update Blender sometimes crashes on a stale object list
    for o in list(bpy.data.objects):
        if o.name in vl.objects: o.select_set(False)
    vl.objects.active = ob; ob.select_set(True)

def B(p):                      # kit -> Blender
    return (p[0], -p[2], p[1])

def hexrgb(h):
    h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])

def ss(x, a, b):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def mix(a, b, t):
    a = hexrgb(a) if isinstance(a, str) else np.asarray(a, float)
    b = hexrgb(b) if isinstance(b, str) else np.asarray(b, float)
    t = np.asarray(t, float)
    if t.ndim == 1: t = t[:, None]
    return a * (1 - t) + b * t

def rotm(rot):
    """kit-axes rotation (rx, ry, rz) degrees: first rz, then rx, then ry"""
    rx, ry, rz = [math.radians(v) for v in rot]
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]); Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]); Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Ry @ Rx @ Rz

RES = 1.0      # mesh resolution of the source masses (worldlib lowers it: those pieces are not remeshed)
_P = np.random.default_rng(12345).permutation(256)
def nz3(p, scale=1.0, seed=0, octaves=1):
    """fast vectorised value noise, about -1..1"""
    p = np.asarray(p, float) * scale + np.array([seed * 13.17, seed * 7.31, seed * 3.77]) + 1000.0
    out = np.zeros(len(p)); amp = 1.0; tot = 0
    for _ in range(octaves):
        i = np.floor(p).astype(int); f = p - i; f = f * f * (3 - 2 * f)
        def h(dx, dy, dz):
            return _P[(_P[(_P[(i[:, 0] + dx) & 255] + i[:, 1] + dy) & 255] + i[:, 2] + dz) & 255] / 127.5 - 1
        x0 = h(0,0,0)*(1-f[:,0])+h(1,0,0)*f[:,0]; x1 = h(0,1,0)*(1-f[:,0])+h(1,1,0)*f[:,0]
        x2 = h(0,0,1)*(1-f[:,0])+h(1,0,1)*f[:,0]; x3 = h(0,1,1)*(1-f[:,0])+h(1,1,1)*f[:,0]
        out += amp * ((x0*(1-f[:,1])+x1*f[:,1])*(1-f[:,2]) + (x2*(1-f[:,1])+x3*f[:,1])*f[:,2])
        tot += amp; amp *= 0.5; p = p * 2.03 + 17.1
    return out / tot * 1.25

# ───────── clay masses: each is dict(sdf=fn(P Nx3)->N, mesh=fn(bm) adds closed geometry in Blender coords)
def _put(bm, verts, faces):
    vs = [bm.verts.new(B(v)) for v in verts]
    for f in faces:
        try: bm.faces.new([vs[i] for i in f])
        except ValueError: pass

def ell(c, sx, sy=None, sz=None, rot=(0, 0, 0)):
    sy = sx if sy is None else sy; sz = sx if sz is None else sz
    c = np.array(c, float); r = np.array([sx, sy, sz], float); R = rotm(rot)
    def sdf(P):
        q = (P - c) @ R
        k0 = np.linalg.norm(q / r, axis=1); k1 = np.linalg.norm(q / (r * r), axis=1)
        return k0 * (k0 - 1) / np.maximum(k1, 1e-9)
    def mesh(bm):
        n, m = max(8, int(28*RES)), max(5, int(16*RES))
        V = [tuple(c + R @ (r * np.array([math.sin(math.pi*j/m)*math.cos(2*math.pi*i/n), math.cos(math.pi*j/m), math.sin(math.pi*j/m)*math.sin(2*math.pi*i/n)]))) for j in range(1, m) for i in range(n)]
        V += [tuple(c + R @ (r * np.array([0, 1, 0]))), tuple(c + R @ (r * np.array([0, -1, 0])))]
        F = [(j*n+i, j*n+(i+1)%n, (j+1)*n+(i+1)%n, (j+1)*n+i) for j in range(m-2) for i in range(n)]
        t, b = len(V)-2, len(V)-1
        F += [(t, (i+1)%n, i) for i in range(n)] + [(b, (m-2)*n+i, (m-2)*n+(i+1)%n) for i in range(n)]
        _put(bm, V, F)
    return dict(sdf=sdf, mesh=mesh)

def ball(c, r): return ell(c, r)

def _frame(d):
    d = d / max(1e-9, np.linalg.norm(d)); a = np.array([0, 1, 0.]) if abs(d[1]) < 0.9 else np.array([1., 0, 0])
    u = np.cross(a, d); u /= np.linalg.norm(u); return d, u, np.cross(d, u)

def cap(p0, p1, r0, r1=None):
    """capsule from p0 to p1, radius r0 -> r1 (rounded ends)"""
    r1 = r0 if r1 is None else r1; a, b = np.array(p0, float), np.array(p1, float); ab = b - a; L2 = max(1e-12, ab @ ab)
    def sdf(P):
        t = np.clip(((P - a) @ ab) / L2, 0, 1); return np.linalg.norm(P - (a + t[:, None] * ab), axis=1) - (r0 + (r1 - r0) * t)
    def mesh(bm):
        d, u, w = _frame(ab); n, k = max(6, int(16*RES)), max(2, int(5*RES)); rings = []
        for j in range(1, k + 1):
            f = math.pi / 2 * j / k; rings.append((a - d * r0 * math.cos(f), r0 * math.sin(f)))
        for j in range(0, k):
            f = math.pi / 2 * j / k; rings.append((b + d * r1 * math.sin(f), r1 * math.cos(f)))
        V = [tuple(o + (u * math.cos(2*math.pi*i/n) + w * math.sin(2*math.pi*i/n)) * r) for o, r in rings for i in range(n)]
        V += [tuple(a - d * r0), tuple(b + d * r1)]
        m = len(rings); F = [(j*n+i, j*n+(i+1)%n, (j+1)*n+(i+1)%n, (j+1)*n+i) for j in range(m-1) for i in range(n)]
        F += [(len(V)-2, (i+1)%n, i) for i in range(n)] + [(len(V)-1, (m-1)*n+i, (m-1)*n+(i+1)%n) for i in range(n)]
        _put(bm, V, F)
    return dict(sdf=sdf, mesh=mesh)

def tube(pts, r, r1=None):
    """bent rod through points"""
    n = len(pts) - 1; r1 = r if r1 is None else r1
    return [cap(pts[i], pts[i + 1], r + (r1 - r) * i / n, r + (r1 - r) * (i + 1) / n) for i in range(n)]

def ring(c, R, r, axis='y', n=20, a0=0, a1=360):
    """torus (or arc) of radius R, thickness r, around kit axis x|y|z"""
    pts = []
    for k in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * k / n); u, v = R * math.cos(a), R * math.sin(a)
        pts.append({'y': (c[0]+u, c[1], c[2]+v), 'z': (c[0]+u, c[1]+v, c[2]), 'x': (c[0], c[1]+u, c[2]+v)}[axis])
    return tube(pts, r)

def box(c, hx, hy, hz, r=0.008, rot=(0, 0, 0)):
    """rounded box, half sizes hx hy hz"""
    c = np.array(c, float); R = rotm(rot); r = min(r, hx * .95, hy * .95, hz * .95); h = np.array([hx, hy, hz]) - r
    def sdf(P):
        q = np.abs((P - c) @ R) - h
        return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - r
    def mesh(bm):
        V, F = [], []
        k = r * 0.42
        H = np.array([hx, hy, hz])
        for ax in range(3):        # chamfered cuboid: 24 verts
            pass
        S = [(sx, sy, sz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        idx = {}
        for s in S:
            for ax in range(3):
                p = np.array([s[i] * (H[i] if i == ax else H[i] - r) for i in range(3)], float)
                idx[(s, ax)] = len(V); V.append(tuple(c + R @ p))
        bm2 = bmesh.new(); vs = [bm2.verts.new(B(v)) for v in V]
        bmesh.ops.convex_hull(bm2, input=vs)
        me = bpy.data.meshes.new('t'); bm2.to_mesh(me); bm2.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    return dict(sdf=sdf, mesh=mesh)

def cyl(p0, p1, r0, r1=None, n=36):
    """flat-ended cylinder / cone frustum between two points"""
    r1 = r0 if r1 is None else r1; a, b = np.array(p0, float), np.array(p1, float); ab = b - a; L = np.linalg.norm(ab)
    def sdf(P):
        d = ab / L; t = (P - a) @ d; rho = np.linalg.norm((P - a) - t[:, None] * d, axis=1)
        rr = r0 + (r1 - r0) * np.clip(t / L, 0, 1); q = np.stack([rho - rr, np.abs(t - L / 2) - L / 2], 1)
        return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0)
    def mesh(bm):
        d, u, w = _frame(ab); m = max(7, int(n*RES))
        V = [tuple(o + (u * math.cos(2*math.pi*i/m) + w * math.sin(2*math.pi*i/m)) * r) for o, r in ((a, max(r0, 1e-4)), (b, max(r1, 1e-4))) for i in range(m)]
        F = [(i, (i+1)%m, m+(i+1)%m, m+i) for i in range(m)] + [tuple(range(m))[::-1], tuple(range(m, 2*m))]
        _put(bm, V, F)
    return dict(sdf=sdf, mesh=mesh)

def _poly_sdf(P2, poly):
    pts = np.array(poly, float); n = len(pts); d = np.full(len(P2), 1e9); inside = np.zeros(len(P2), bool)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]; e = b - a; w = P2 - a
        t = np.clip((w @ e) / max(1e-12, e @ e), 0, 1); d = np.minimum(d, np.linalg.norm(w - t[:, None] * e, axis=1))
        c = ((a[1] > P2[:, 1]) != (b[1] > P2[:, 1])) & (P2[:, 0] < (b[0] - a[0]) * (P2[:, 1] - a[1]) / ((b[1] - a[1]) if abs(b[1] - a[1]) > 1e-12 else 1e-12) + a[0])
        inside ^= c
    return np.where(inside, -d, d)

def lathe(profile, c=(0, 0, 0), rot=(0, 0, 0), n=40, kz=1.0):
    """solid of revolution round local y. profile = [(radius, y), ...] walking the OUTLINE; closed along the axis.
    A hollow vessel: walk up the outside, over the rim and back down the inside."""
    c = np.array(c, float); R = rotm(rot); pf = [(max(0.0, r), y) for r, y in profile]
    poly = list(pf)
    if poly[0][0] > 1e-6: poly = [(0, poly[0][1])] + poly
    if poly[-1][0] > 1e-6: poly = poly + [(0, poly[-1][1])]
    full = poly + [(-r, y) for r, y in reversed(poly) if r > 1e-6]
    def sdf(P):
        q = (P - c) @ R; return _poly_sdf(np.stack([np.hypot(q[:, 0], q[:, 2] / kz), q[:, 1]], 1), full)
    def mesh(bm):
        V, F, rows = [], [], []; m = max(8, int(n*RES))
        for r, y in poly:
            if r < 1e-6: rows.append([len(V)]); V.append(tuple(c + R @ np.array([0, y, 0])))
            else:
                rows.append(list(range(len(V), len(V) + m)))
                V += [tuple(c + R @ np.array([r * math.cos(2*math.pi*i/m), y, kz * r * math.sin(2*math.pi*i/m)])) for i in range(m)]
        for a, b in zip(rows[:-1], rows[1:]):
            for i in range(m):
                f = [a[i % len(a)], a[(i+1) % len(a)], b[(i+1) % len(b)], b[i % len(b)]]
                f = [v for k, v in enumerate(f) if v not in f[:k]]
                if len(f) >= 3: F.append(f)
        _put(bm, V, F)
    return dict(sdf=sdf, mesh=mesh)

def extr(poly, depth, c=(0, 0, 0), rot=(0, 0, 0)):
    """flat shape: polygon in local x,y extruded +-depth/2 along local z"""
    c = np.array(c, float); R = rotm(rot)
    def sdf(P):
        q = (P - c) @ R; d2 = _poly_sdf(q[:, :2], poly); w = np.stack([d2, np.abs(q[:, 2]) - depth / 2], 1)
        return np.linalg.norm(np.maximum(w, 0), axis=1) + np.minimum(w.max(1), 0)
    def mesh(bm):
        n = len(poly); V = [tuple(c + R @ np.array([x, y, z])) for z in (-depth / 2, depth / 2) for x, y in poly]
        F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i+1)%n, n+(i+1)%n, n+i) for i in range(n)]
        bm2 = bmesh.new(); _put(bm2, V, F); bmesh.ops.recalc_face_normals(bm2, faces=bm2.faces[:]); bmesh.ops.triangulate(bm2, faces=bm2.faces[:])
        me = bpy.data.meshes.new('t'); bm2.to_mesh(me); bm2.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    return dict(sdf=sdf, mesh=mesh)

def circle(r, n=28, sx=1, sy=1): return [(r * sx * math.cos(2*math.pi*i/n), r * sy * math.sin(2*math.pi*i/n)) for i in range(n)]
def star(R, r, n=5, a0=90): return [((R if i % 2 == 0 else r) * math.cos(math.radians(a0 + 180 / n * i)), (R if i % 2 == 0 else r) * math.sin(math.radians(a0 + 180 / n * i))) for i in range(2 * n)]
def gear(R, r, n=12): 
    out = []
    for i in range(n):
        for k, rr in ((0.0, r), (0.22, R), (0.5, R), (0.72, r)):
            a = 2 * math.pi * (i + k) / n; out.append((rr * math.cos(a), rr * math.sin(a)))
    return out

def flat(prims):
    out = []
    for p in (prims if isinstance(prims, (list, tuple)) else [prims]):
        if isinstance(p, (list, tuple)): out += flat(p)
        else: out.append(p)
    return out

# ───────── mesh arrays
def V(ob):
    a = np.empty(len(ob.data.vertices) * 3); ob.data.vertices.foreach_get('co', a); return a.reshape(-1, 3)
def setV(ob, co): ob.data.vertices.foreach_set('co', np.asarray(co, float).ravel()); ob.data.update()
def N(ob):
    a = np.empty(len(ob.data.vertices) * 3); ob.data.vertex_normals.foreach_get('vector', a); return a.reshape(-1, 3)
def K(co): return np.stack([co[:, 0], co[:, 2], -co[:, 1]], 1)         # Blender arrays -> kit
def KB(co): return np.stack([co[:, 0], -co[:, 2], co[:, 1]], 1)
def _adj(ob):
    e = np.empty(len(ob.data.edges) * 2, np.int64); ob.data.edges.foreach_get('vertices', e); e = e.reshape(-1, 2); n = len(ob.data.vertices)
    A = sparse.coo_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(n, n)).tocsr()
    deg = np.maximum(np.asarray(A.sum(1)).ravel(), 1); return sparse.diags(1 / deg) @ A
def smooth(ob, it=1, k=0.5, mask=None):
    A = _adj(ob); co = V(ob)
    for _ in range(it):
        w = k if mask is None else (k * mask(K(co)))[:, None]; co = co + (A @ co - co) * w
    setV(ob, co)
def shade_smooth(ob): ob.data.polygons.foreach_set('use_smooth', np.ones(len(ob.data.polygons), bool)); ob.data.update()
def join(objs, name):
    activate(objs[0])
    for o in objs[1:]: o.select_set(True)
    if len(objs) > 1: bpy.ops.object.join()
    objs[0].name = name; return objs[0]
def decimate(ob, ratio):
    if ratio >= 1: return
    activate(ob); m = ob.modifiers.new('dec', 'DECIMATE'); m.ratio = ratio; bpy.ops.object.modifier_apply(modifier=m.name)
def tris(ob): return sum(len(p.vertices) - 2 for p in ob.data.polygons)

# ───────── sculpt strokes (kit coords); w = smooth falloff
def _fall(d, r): t = np.clip(1 - d / r, 0, 1); return t * t * (3 - 2 * t)
def _seg(P, a, b):
    a, b = np.array(a, float), np.array(b, float); ab = b - a; t = np.clip(((P - a) @ ab) / max(1e-12, ab @ ab), 0, 1); q = a + t[:, None] * ab
    return np.linalg.norm(P - q, axis=1), q
def draw(ob, c, r, s):
    co, n = V(ob), N(ob); w = _fall(np.linalg.norm(K(co) - np.array(c), axis=1), r) * s; setV(ob, co + n * w[:, None])
def crease(ob, pts, r, depth):
    for a, b in zip(pts[:-1], pts[1:]):
        co, n = V(ob), N(ob); d, _ = _seg(K(co), a, b); setV(ob, co - n * (_fall(d, r) * depth)[:, None])
def ridge(ob, pts, r, h): crease(ob, pts, r, -h)
def clay(ob, scale, amp, seed=1, octaves=2):
    co, n = V(ob), N(ob); setV(ob, co + n * (nz3(K(co), scale, seed, octaves) * amp)[:, None])

# ───────── colour helpers: a colour is '#hex' or fn(P kit Nx3, n kit Nx3) -> Nx3
def solid(h): return lambda P, n: np.tile(hexrgb(h), (len(P), 1))
def colfn(c): return solid(c) if isinstance(c, str) else c
def wood(base='#c49464', dark='#8e6656', scale=60, axis=0, seed=1, amt=0.55):
    """painted grain running along axis (0=x, 1=y, 2=z)"""
    def f(P, n):
        o = [i for i in range(3) if i != axis]; g = nz3(np.stack([P[:, o[0]] * scale * .5, P[:, o[1]] * scale * .5, P[:, axis] * scale * .06], 1), 1, seed, 2)
        t = ss(np.sin(g * 7 + (P[:, o[0]] + P[:, o[1]]) * scale * 1.4), -0.4, 0.95); return mix(base, dark, t * amt)
    return f
def grad(c0, c1, y0, y1, axis=1): return lambda P, n: mix(c0, c1, ss(P[:, axis], y0, y1))
def speck(base, spot, scale=60, th=0.35, seed=1, amt=1): return lambda P, n: mix(base, spot, ss(nz3(P, scale, seed), th, th + 0.15) * amt)
def lit(base, top, a=0.0, b=0.9): return lambda P, n: mix(base, top, ss(n[:, 1], a, b))
def stripes(c0, c1, freq, axis=0, duty=0.5, soft=0.15):
    def f(P, n):
        u = np.abs(((P[:, axis] * freq) % 1) - 0.5) * 2; return mix(c0, c1, ss(u, 1 - duty - soft, 1 - duty + soft))
    return f
def check(c0, c1, f1, a0=0, a1=1):
    def f(P, n):
        u = (np.sin(P[:, a0] * f1) > 0).astype(float); v = (np.sin(P[:, a1] * f1) > 0).astype(float); return mix(c0, c1, (u + v) / 2)
    return f
def metal(base='#d9a441', hi='#ffe9a8', lo='#9a6a3c'): return lambda P, n: mix(mix(lo, base, ss(n[:, 1], -0.8, 0.1)), hi, ss(n[:, 1] * .7 + n[:, 2] * .5, 0.45, 0.98) * .8)
BRASS = metal('#dca94a', '#fff0b8', '#a8703e'); IRON = metal('#66768e', '#b8c8dc', '#465068'); STEEL = metal('#a9bacb', '#f0f7ff', '#7486a0'); COPPER = metal('#d98a5c', '#ffd0a8', '#9c5a48')
OAK = wood('#c99a68', '#93694f'); DARKWOOD = wood('#93694f', '#66484a'); PALEWOOD = wood('#e6c594', '#c49b6c')

def paint(ob, col, ao=0.4, jitter=0.03, seed=1, light=0.08):
    """col: Nx3 or colour fn; adds cavity darkening, top light and a soft painterly hue drift"""
    co, n = V(ob), N(ob); P, kn = K(co), K(n)
    c = np.asarray(colfn(col)(P, kn) if (callable(col) or isinstance(col, str)) else col, float)
    if ao > 0:
        A = _adj(ob); d = A @ co - co; cav = np.einsum('ij,ij->i', d, n)
        e = np.sqrt(np.median(np.sum(d * d, 1))) + 1e-9; cav = np.clip(cav / (e * 1.2), -1, 1)
        for _ in range(3): cav = 0.4 * cav + 0.6 * (A @ cav)
        sh = np.clip(cav, 0, 1)[:, None] * ao; c = c * (1 - sh) + c * np.array([0.62, 0.52, 0.66]) * sh; c = c * (1 + 0.10 * ao * np.clip(-cav, 0, 1)[:, None])
    c = c * ((1 - light) + light * kn[:, 1:2])
    if jitter: c = c * (1 + jitter * nz3(P, 9, seed)[:, None] * np.array([1.0, .7, .4]))
    c = np.clip(c, 0, 1); me = ob.data
    for a in list(me.color_attributes): me.color_attributes.remove(a)
    ca = me.color_attributes.new('Col', 'BYTE_COLOR', 'POINT'); ca.data.foreach_set('color_srgb', np.concatenate([c, np.ones((len(c), 1))], 1).ravel())
    me.color_attributes.active_color = ca; me.color_attributes.render_color_index = 0
    return c

def vmat(ob, name='clay', rough=0.8):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes.get('Principled BSDF')
    ca = nt.nodes.new('ShaderNodeVertexColor'); ca.layer_name = 'Col'; nt.links.new(ca.outputs['Color'], bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value = rough; ob.data.materials.clear(); ob.data.materials.append(m); return m

def _raw(name, prims, voxel, it=2):
    bm = bmesh.new()
    for p in prims: p['mesh'](bm)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); ob = link(bpy.data.objects.new(name, me)); activate(ob)
    ob.data.remesh_voxel_size = voxel; ob.data.remesh_voxel_adaptivity = 0; bpy.ops.object.voxel_remesh()
    if len(ob.data.vertices) == 0: raise RuntimeError('empty remesh ' + name)
    smooth(ob, it, 0.5); return ob

def _weights(P, parts, soft):
    D = np.stack([np.min(np.stack([p['sdf'](P) for p in flat(pr)], 1), 1) for pr, *_ in parts], 1)
    W = np.exp(-(D - D.min(1, keepdims=True)) / soft); return D, W / W.sum(1, keepdims=True)

def sculpt(name, parts, voxel=0.005, tris_max=2600, strokes=None, clay_amp=None, soft=None, pivot=None, ao=0.4, jitter=0.03, seed=1, it=2):
    """parts = [(clay masses, colour), ...] -> one painted object named `name` (a GLB node). pivot = kit point that becomes the node origin."""
    prims = flat([p[0] for p in parts]); ob = _raw(name, prims, voxel, it)
    if strokes: strokes(ob)
    clay(ob, 0.10 / voxel, voxel * 0.28 if clay_amp is None else clay_amp, seed)
    P = K(V(ob)); kn = K(N(ob)); _, W = _weights(P, parts, soft or voxel * 0.45); col = np.zeros((len(P), 3))
    for j, (_, c) in enumerate(parts):
        m = W[:, j] > 1e-3
        if m.any(): col[m] += W[m, j:j + 1] * colfn(c)(P[m], kn[m])
    paint(ob, col, ao=ao, jitter=jitter, seed=seed); t = tris(ob); decimate(ob, min(1, tris_max / max(1, t))); shade_smooth(ob); vmat(ob, name)
    if pivot is not None: set_pivot(ob, pivot)
    return ob

def set_pivot(ob, p):
    b = Vector(B(p)); ob.data.transform(Matrix.Translation(-b)); ob.location = b; return ob

def export(path, objs):
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in objs:
        o.select_set(True)
        for c in o.children_recursive: c.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_yup=True, export_apply=True, export_vertex_color='ACTIVE',
                              export_all_vertex_colors=False, export_materials='EXPORT', export_skins=True, export_animations=False, export_normals=True, export_texcoords=os.environ.get('UV') == '1')

def snapshot(path, objs, size=300, elev=16, azim=-28, spp=10):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = spp; sc.cycles.use_denoising = True
    sc.render.resolution_x = sc.render.resolution_y = size; sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'
    w = bpy.data.worlds.new('w'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.93, .9, .85, 1); sc.world = w
    bpy.context.view_layer.update(); pts = []
    for o in objs:
        for c in [o] + list(o.children_recursive):
            if c.type == 'MESH': pts += [np.array(c.matrix_world @ Vector(v)) for v in c.bound_box]
    pts = np.array(pts); mn, mx = pts.min(0), pts.max(0); ctr = (mn + mx) / 2; rad = np.linalg.norm(mx - mn) / 2
    cd = bpy.data.cameras.new('cam'); cd.lens = 70; cd.clip_start = 0.001; cam = link(bpy.data.objects.new('cam', cd)); d = rad * 4.1; el, az = math.radians(elev), math.radians(azim)
    pos = Vector(ctr) + Vector((math.sin(az)*math.cos(el)*d, -math.cos(az)*math.cos(el)*d, math.sin(el)*d)); cam.location = pos; cam.rotation_euler = (Vector(ctr) - pos).to_track_quat('-Z', 'Y').to_euler(); sc.camera = cam
    ld = bpy.data.lights.new('key', 'SUN'); ld.energy = 2.6; ld.angle = 0.2; key = link(bpy.data.objects.new('key', ld)); key.rotation_euler = (math.radians(50), math.radians(-10), math.radians(-35))
    sc.render.filepath = path; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(cam); bpy.data.objects.remove(key)

class Props:
    """batch runner:  P = Props(outdir);  @P('ten_model')\n def f(): return [node, node2]   ;  P.run()"""
    def __init__(self, out, only=None):
        a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
        self.out = out; self.only = only or (a[0].split(',') if a else None); self.jobs = []; os.makedirs(out, exist_ok=True); os.makedirs(out + '/_shots', exist_ok=True)
    def __call__(self, name, **kw):
        def deco(fn): self.jobs.append((name, fn, kw)); return fn
        return deco
    def run(self):
        import time
        for name, fn, kw in self.jobs:
            if self.only and name not in self.only: continue
            t = time.time(); reset(); objs = fn(); objs = objs if isinstance(objs, (list, tuple)) else [objs]
            export(f'{self.out}/{name}.glb', objs); snapshot(f'{self.out}/_shots/{name}.png', objs, **kw)
            pts = []
            for o in objs:
                for v in o.bound_box: pts.append(K(np.array(o.matrix_world @ Vector(v))[None])[0])
            pts = np.array(pts); print('PROP', name, 'nodes', [o.name for o in objs], 'tris', sum(tris(o) for o in objs), 'size', (pts.max(0) - pts.min(0)).round(3).tolist(), 'ymin', round(pts[:, 1].min(), 3), f'{time.time()-t:.1f}s', flush=True)

def curve(profile, n=5):
    """Catmull-Rom smoothing of a lathe profile / polyline (keeps end points)"""
    p = [np.array(q, float) for q in profile]; out = []
    for i in range(len(p) - 1):
        a = p[max(0, i - 1)]; b = p[i]; c = p[i + 1]; d = p[min(len(p) - 1, i + 2)]
        for k in range(n):
            t = k / n; out.append(tuple(0.5 * ((2*b) + (c-a)*t + (2*a-5*b+4*c-d)*t*t + (3*b-a-3*c+d)*t**3)))
    out.append(tuple(p[-1])); return [(max(0.0, q[0]), *q[1:]) if len(q) == 2 else q for q in out]

# ───────── direct painted surfaces: crisp stripes and rims (no remesh, no decimate). u wraps round 0..1, v runs 0..1 along the profile
def grid(name, f, us, vs, col, ao=0, jitter=0.02, flip=False, wrap=True):
    """f(U, V arrays) -> Nx3 kit points. us / vs = count or explicit list of samples (put samples where a colour edge must be crisp)."""
    us = np.linspace(0, 1, us, endpoint=not wrap) if np.isscalar(us) else np.array(us, float); vs = np.linspace(0, 1, vs) if np.isscalar(vs) else np.array(vs, float)
    nu, nv = len(us), len(vs); U, W = np.meshgrid(us, vs); P = np.asarray(f(U.ravel(), W.ravel()), float); F = []
    for j in range(nv - 1):
        for i in range(nu if wrap else nu - 1):
            a, b = j*nu + i, j*nu + (i + 1) % nu; q = (a, b, b + nu, a + nu); F.append(q[::-1] if flip else q)
    me = bpy.data.meshes.new(name); me.from_pydata([B(p) for p in P], [], F); me.update(); ob = link(bpy.data.objects.new(name, me))
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(me); bm.free(); me.update()
    paint(ob, col, ao=ao, jitter=jitter); shade_smooth(ob); vmat(ob, name); return ob

def fuse(name, obs, pivot=None):
    ob = join(list(obs), name); m = ob.data.materials[0]; ob.data.materials.clear(); ob.data.materials.append(m); ob.data.polygons.foreach_set('material_index', np.zeros(len(ob.data.polygons), int))
    if pivot is not None: set_pivot(ob, pivot)
    return ob

def edges(n, marks=(), eps=.004):
    """n even samples 0..1 plus a pair of samples round every mark -> crisp colour change there"""
    return sorted(set(np.round(np.linspace(0, 1, n), 4)) | {round(m + s*eps, 4) for m in marks for s in (-1, 1)})
