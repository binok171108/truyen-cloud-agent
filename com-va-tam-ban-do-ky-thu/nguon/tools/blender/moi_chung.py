"""moi_chung: what Ba and Mẹ made from the user's own models share (cast_ba_moi.py, cast_me_moi.py).
A model opened by mo.py is read (doc), its arms are laid down from the T (ha_tay), colours are looked up on its picture by place (Nguon), then laid in the story's colours (doi)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figlib import *
from taykhop import xuong
from claylib import _poly_sdf, star
import igl
from scipy import ndimage as ndi, sparse as sp
from scipy.sparse.linalg import spsolve, splu
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from skimage.color import rgb2lab, lab2rgb
SC = .534; env = lambda k, d: type(d)(os.environ.get(k, d)); KB = lambda x, y, z: (x * SC, y * SC, z * SC); hx = lambda h: np.asarray(hexrgb(h), float); flat = lambda n, h: np.tile(hx(h), (n, 1)); hlab = lambda h: rgb2lab(hx(h)[None, None])[0, 0]
rgb = lambda L: lab2rgb(np.clip(L, [0, -80, -80], [100, 90, 95])[None])[0]; cg = lambda pts, n=8: [q[:2] for q in curve([(a, b, 0) for a, b in pts], n)]; hang = lambda pts, col, w: 0
def lay(A, uv): h, w = A.shape[:2]; xy = [uv[:, 1] * h - .5, uv[:, 0] * w - .5]; return np.stack([ndi.map_coordinates(A[..., i], xy, order=1, mode='nearest') for i in range(A.shape[2])], 1)
def vn(P, T): f = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); n = np.zeros_like(P); [np.add.at(n, T[:, i], f) for i in range(3)]; return n / np.maximum(1e-12, np.linalg.norm(n, axis=1, keepdims=True))
def doi(lab, R, D, gL, gc, am=.12, tr=28):          # model colour -> story colour; shade softer, and warmer instead of grey
    R = np.asarray(R).T; dL = lab[:, 0] - R[0]; dL = np.where(dL < 0, -tr * np.tanh(-dL * gL / tr), 9 * np.tanh(dL * gL / 9)); return np.stack([D[0] + dL, D[1] + (lab[:, 1] - R[1]) * gc + np.maximum(-dL, 0) * am, D[2] + (lab[:, 2] - R[2]) * gc], 1)
class Mau:
    def __init__(m, DIR):
        H = np.load(f'{DIR}/han.npz'); m.W0, m.TW, m.SDF, m.k = H['P'], H['T'], H['sdf'], H['k']; K_ = np.load(f'{DIR}/kit.npz'); m.US, T0 = K_['UV'], K_['T']; m.LAB = rgb2lab(np.asarray(Image.open(f'{DIR}/mau.png').convert('RGB'), float) / 255); m.NV = len(m.W0)
        o = m.k[T0]; m.T0 = T0[(o[:, 0] != o[:, 1]) & (o[:, 1] != o[:, 2]) & (o[:, 2] != o[:, 0])]; assert (m.k[m.T0] == m.TW).all()
        T = m.TW; m.ED = np.unique(np.sort(np.r_[T[:, :2], T[:, 1:], T[:, [2, 0]]], 1), axis=0); E = m.ED; m.ADJ = sp.coo_matrix((np.ones(len(E) * 2), (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), shape=(m.NV,) * 2).tocsr(); m.DG = np.asarray(m.ADJ.sum(1)).ravel()
        m.CV = np.zeros((m.NV, 3)); np.add.at(m.CV, m.k, lay(m.LAB, m.US)); m.CV /= np.bincount(m.k, minlength=m.NV)[:, None]
    def ha_tay(m, S0, AB, than, tay=.158, lan=(.085, .150), y=(.60, .66)):          # arms down to AB degrees out from the body, the shoulder as rigid as possible; than = what stays
        W0, NV = m.W0, m.NV; ax = np.abs(W0[:, 0]); R = np.radians(90 - AB); c, q = math.cos(R), math.sin(R); X = W0.copy(); M_ = {s: np.array([[c, s * q, 0], [-s * q, c, 0], [0, 0, 1]]) for s in (1, -1)}; w = ss(ax, *lan) * np.where(ax < lan[1], ss(W0[:, 1], *y), 1.) * ~(than & (ax < tay))
        for s in (1, -1): i = W0[:, 0] * s > .02; o = S0 * [s, 1, 1]; X[i] = (W0 + ((W0 - o) @ M_[s].T + o - W0) * w[:, None])[i]
        arm = ~than & (ax > tay); fix = than | arm; u = ~fix; act = u | ((m.ADJ @ u.astype(float)) > 0); C = igl.cotmatrix(W0, m.TW).tocoo(); k = (C.row != C.col) & (act[C.row] | act[C.col]); i, j, v = C.row[k], C.col[k], np.maximum(C.data[k], 1e-6); E0 = W0[i] - W0[j]; Lw = sp.coo_matrix((v, (i, j)), shape=(NV, NV)).tocsr(); D = (sp.diags(np.asarray(Lw.sum(1)).ravel()) - Lw).tocsr(); lu = splu(D[u][:, u].tocsc()); Df = D[u][:, fix]
        for _ in range(45):
            M = np.zeros((NV, 3, 3)); np.add.at(M, i, v[:, None, None] * E0[:, :, None] * (X[i] - X[j])[:, None, :]); Rr = np.tile(np.eye(3), (NV, 1, 1)); U, _s, Vt = np.linalg.svd(M[u]); det = np.linalg.det(np.einsum('nij,njk->nik', U, Vt)); Vt[:, 2] *= np.sign(det)[:, None]; Rr[u] = np.einsum('nji,nkj->nik', Vt, U)
            for s in (1, -1): Rr[arm & (W0[:, 0] * s > 0)] = M_[s]
            b = np.zeros((NV, 3)); np.add.at(b, i, .5 * v[:, None] * np.einsum('nij,nj->ni', Rr[i] + Rr[j], E0)); rh = b[u] - Df @ X[fix]; X[u] = np.stack([lu.solve(rh[:, a]) for a in range(3)], 1)
        m.PW = X; m.fn = np.cross(X[m.TW[:, 1]] - X[m.TW[:, 0]], X[m.TW[:, 2]] - X[m.TW[:, 0]]); m.ar = np.linalg.norm(m.fn, axis=1); m.fn /= np.maximum(m.ar, 1e-12)[:, None]; m.cay = cKDTree(X); m.yen = np.abs(X - W0).max(1) < 1e-7
    def nguon(m, bo=None):          # many spots of the picture: Q0 their place in the T, QL their colour; bo = vertices left out of all look-ups
        T = m.TW; r = np.random.default_rng(1); a = m.ar * np.where(m.W0[T[:, 0], 1] > .74, 3., 1.); m._k = np.repeat(np.arange(len(T)), np.clip(a / a.sum() * 260000, 2, 90).astype(int)); m._w = r.dirichlet([1, 1, 1], len(m._k)); g = lambda A, t: np.einsum('nk,nkd->nd', m._w, A[t[m._k]]); m._T6 = cKDTree(np.c_[g(m.PW, T), m.fn[m._k] * .02]); m.Q0 = g(m.W0, T); m.QL = lay(m.LAB, g(m.US, m.T0)); bo = np.zeros(m.NV, bool) if bo is None else bo; m.QK = bo[T[m._k]].any(1); m.FA = np.nonzero(~bo[T].any(1))[0]; m.NEN = np.zeros((m.NV, 0))
    def deu(m, ok, k): t = cKDTree(m.Q0[ok]); c = m.QL[ok]; e, i = t.query(m.W0, k); w = np.exp(-(e / np.maximum(e[:, -1:], 1e-6)) ** 2 * 1.5); return (c[i] * w[..., None]).sum(1) / w.sum(1)[:, None]          # an even colour from the good spots round every vertex
    def tim(m, P, n):          # -> colour on the model's picture, the place in the T, the even colours there
        p = P / SC; T = m.TW; _, t, c = igl.point_mesh_squared_distance(p, m.PW, T[m.FA]); t = m.FA[t]; a, b, d = (m.PW[T[t]][:, i] for i in range(3)); v0, v1, v2 = b - a, d - a, c - a; d00, d01, d11, d20, d21 = [(q * r).sum(1) for q, r in ((v0, v0), (v0, v1), (v1, v1), (v2, v0), (v2, v1))]; k = np.maximum(d00 * d11 - d01 * d01, 1e-18); v = (d11 * d20 - d01 * d21) / k; w = (d00 * d21 - d01 * d20) / k; B_ = np.clip(np.stack([1 - v - w, v, w], 1), 0, 1); x = (m.fn[t] * n).sum(1) < .05
        if x.any(): _, i = m._T6.query(np.c_[p[x], n[x] * .02]); t[x] = m._k[i]; B_[x] = m._w[i]
        B_ /= B_.sum(1, keepdims=True); g = lambda A, t_: np.einsum('ij,ijk->ik', B_, A[t_]); q = np.where(m.yen[T[t]].all(1)[:, None], p, g(m.W0, T[t])); return lay(m.LAB, g(m.US, m.T0[t])), q, g(m.NEN, T[t])          # where nothing was moved the place is the point itself
    def med(m, q): return np.median(m.QL[q], 0)
    def min_dinh(m, f, q, n): 
        f = f.copy()
        for _ in range(n): f = np.where(q, .4 * f + .6 * (m.ADJ @ f) / m.DG, f)
        return f
    def dieu(m, co, gt): Lp = sp.diags(m.DG + 1e-9) - m.ADJ; u = ~co; w = gt.astype(float).copy(); w[u] = spsolve(Lp[u][:, u].tocsc(), -Lp[u][:, co] @ gt[co].astype(float)); return np.clip(w, 0, 1)          # weights that glide along the surface
    def nang(m, W, ha, YP):          # weights for any point, with the lips: ha(p) = how far the point sinks when the mouth is wide open
        def f(P):
            p = P / SC; e, i = m.cay.query(p, 3); v = 1 / (e + 1e-5) ** 2; v /= v.sum(1, keepdims=True); o = {k: (w[i] * v).sum(1) for k, w in W.items()}; h = np.clip(ha(p) / (.9 * np.maximum(YP - p[:, 1], .012)), 0, 1); o['mouth'] = o['head'] * h; o['head'] = o['head'] * (1 - h); return o
        return f
def chia(P, T, vung):          # shorter edges where asked: vung(P) = longest edge allowed at each point (0 = leave)
    for _ in range(3):
        P = list(map(tuple, P)); A = np.array(P); L = vung(A); new = {}; out = []
        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k in new: return new[k]
            if not (L[a] and L[b]) or np.linalg.norm(A[a] - A[b]) < L[a]: return None
            new[k] = len(P); P.append(tuple((A[a] + A[b]) / 2)); return new[k]
        for a, b, c in T: tach(out, (a, b, c), mid(a, b), mid(b, c), mid(c, a))
        T = out; P = np.array(P)
    return P, np.array(T)
def tach(out, v, *m):
    n = sum(q is not None for q in m)
    if n == 0: return out.append(v)
    if n == 3: a, b, c = v; out += [(a, m[0], m[2]), (m[0], b, m[1]), (m[2], m[1], c), (m[0], m[1], m[2])]; return
    i = next(i for i in range(3) if m[i] is not None and (n == 1 or m[(i + 2) % 3] is not None)); p, q, r = v[i], v[(i + 1) % 3], v[(i + 2) % 3]
    if n == 1: out += [(p, m[i], r), (m[i], q, r)]
    else: w = m[(i + 2) % 3]; out += [(p, m[i], w), (m[i], q, r), (m[i], r, w)]
def cat_moi(P, T, yB, UM, z0, dy=.02):          # split along the line between closed lips -> P, T, upper and lower rim
    x, y, z = P.T; g = y - yB(x); g = np.where(np.abs(g) < 1e-7, 1e-7, g); Pk = list(map(tuple, P)); new = {}; out = []; ok = (z > z0) & (np.abs(y - yB(x)) < dy)
    def mid(a, b):
        k = (min(a, b), max(a, b))
        if k in new: return new[k]
        if not (ok[a] and ok[b]) or g[a] * g[b] >= 0: return None
        A, B_ = P[k[0]], P[k[1]]; lo, hi = 0., 1.
        for _ in range(26): t = (lo + hi) / 2; q = A + (B_ - A) * t; e = q[1] - yB(q[0]); lo, hi = (t, hi) if e * g[k[0]] > 0 else (lo, t)
        if abs(q[0]) > UM * 1.12: return None
        new[k] = len(Pk); Pk.append(tuple(q)); return new[k]
    for a, b, c in T: tach(out, (a, b, c), mid(a, b), mid(b, c), mid(c, a))
    Pk = np.array(Pk); T = np.array(out); cut = np.array(sorted(new.values())); cut = cut[np.argsort(Pk[cut, 0])]; mo = cut[np.abs(Pk[cut, 0]) < UM * .97]; low = {c: len(Pk) + i for i, c in enumerate(mo)}; Pk[mo, 1] = yB(Pk[mo, 0]) + 4e-6; n0 = len(P); G_ = np.where(T < n0, g[np.minimum(T, n0 - 1)], 0); cen = Pk[T].mean(1); un = np.where((T < n0).any(1), G_.sum(1) < 0, cen[:, 1] < yB(cen[:, 0])); Pk = np.r_[Pk, Pk[mo] - [0, 8e-6, 0]]
    T = np.array([[low.get(v, v) if d else v for v in t] for t, d in zip(T, un)]); return Pk, T, mo, np.array([low[c] for c in mo])
def dat_luoi(ten, P, T): me = bpy.data.meshes.new(ten); me.from_pydata([B(q) for q in P * SC], [], [tuple(map(int, t)) for t in T]); me.uv_layers.new(name='UVMap'); me.update(); ob = link(bpy.data.objects.new(ten, me)); shade_smooth(ob); activate(ob); return ob
def gon(P, T): u, k = np.unique(T, return_inverse=True); return u, P[u], k.reshape(-1, 3)
def va(P, T):          # close small openings
    bm = bmesh.new(); vs = [bm.verts.new(q) for q in P]; [bm.faces.new([vs[i] for i in t]) for t in T if len(set(t)) == 3 and bm.faces.get([vs[i] for i in t]) is None]; ho = lambda: [e for e in bm.edges if e.is_boundary]
    for _ in range(4):
        while True:          # loose teeth at the rim first
            r = [f for f in bm.faces if sum(e.is_boundary for e in f.edges) >= 2]
            if not r: break
            bmesh.ops.delete(bm, geom=r, context='FACES')
        bmesh.ops.delete(bm, geom=[e for e in bm.edges if e.is_wire], context='EDGES'); q = bmesh.ops.holes_fill(bm, edges=ho(), sides=0)['faces']; bmesh.ops.triangulate(bm, faces=q)
        nut = {v for e in ho() for v in e.verts}
        if not nut: break
        bmesh.ops.delete(bm, geom=list({f for v in nut for f in v.link_faces}), context='FACES')
    bm.verts.ensure_lookup_table(); bm.verts.index_update(); P2 = np.array([v.co[:] for v in bm.verts]); T2 = np.array([[v.index for v in f.verts] for f in bm.faces]); print('   closed', len(T2) - len(T), 'left open', len(ho())); bm.free(); return T2, np.r_[cKDTree(P).query(P2)[1]]
def lat(bm):          # slivers that fell over: smoothed until they face like their neighbours
    for _ in range(12):
        bm.normal_update(); xau = {v for e in bm.edges if len(e.link_faces) == 2 and e.link_faces[0].normal.dot(e.link_faces[1].normal) < -.55 for f in e.link_faces if f.calc_area() < 2.2e-5 * SC * SC for v in f.verts}
        if not xau: break
        bmesh.ops.smooth_vert(bm, verts=list(xau), factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    print('   fallen slivers left at', len(xau))
def min_vung(m, u, P, T, q, n):          # smooth a small place (q = how much, 0..1 per vertex)
    A = sp.coo_matrix((np.ones(len(T) * 6), (np.r_[T[:, 0], T[:, 1], T[:, 2], T[:, 1], T[:, 2], T[:, 0]], np.r_[T[:, 1], T[:, 2], T[:, 0], T[:, 0], T[:, 1], T[:, 2]])), shape=(len(P),) * 2).tocsr(); A.data[:] = 1; d = np.maximum(1, np.asarray(A.sum(1)).ravel())
    for _ in range(n): P = P + .7 * q[:, None] * ((A @ P) / d[:, None] - P)
    return P
def nhe(P, T, w, SO):          # lighter: w = how freely each vertex may go (0 = stays)
    ob = dat_luoi('nhe', P, T); vg = ob.vertex_groups.new(name='g'); [vg.add(np.nonzero(w == v)[0].tolist(), float(v), 'REPLACE') for v in np.unique(w[w > 0])]; d = ob.modifiers.new('d', 'DECIMATE'); d.vertex_group = 'g'; d.ratio = SO / len(T); bpy.ops.object.modifier_apply(modifier=d.name); bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.dissolve_degenerate(bm, dist=.00035 * SC, edges=bm.edges); lat(bm); bmesh.ops.triangulate(bm, faces=bm.faces); bm.to_mesh(ob.data); print('   open edges', sum(e.is_boundary for e in bm.edges)); bm.free(); P2 = K(V(ob)) / SC; T2 = np.array([q.vertices[:] for q in ob.data.polygons]); bpy.data.objects.remove(ob); T2, _k = va(P2, T2); P2 = P2[_k]; y = P2[T2].mean(1)[:, 1]; print('   welded', len(T), 'now', len(T2), 'head', (y > .76).sum()); return P2, T2
def min_toc(m, u, P, toc, n):          # hair a little softer, as large as before
    A = m.ADJ[u][:, u]; d = np.maximum(1, np.asarray(A.sum(1)).ravel())
    for i in range(2 * n): P = P + (.55 if i % 2 == 0 else -.50) * toc[:, None] * ((A @ P) / d[:, None] - P)
    return P
def manh_mat(P, T, trong_mat, day=.0009):          # the open eyes: a skin of their own over the face, lids painted below
    n = vn(P, T); i = trong_mat(P) & (n[:, 2] > .05); t = T[i[T].any(1)]; u, q, k = gon(P, t); e = np.sort(np.r_[k[:, :2], k[:, 1:], k[:, [2, 0]]], 1); eu, c = np.unique(e, axis=0, return_counts=True); v = np.isin(np.arange(len(u)), np.unique(eu[c == 1])); print('   eyes', len(t)); return dat_luoi('mat', q + n[u] * (day * ~v + .00012)[:, None], k)
# the dark of the mouth (its rims sit on the rims of the lips, no gap; shut = no area): a strip laid out away from the figure while it is painted, then put behind the parted lips
XA = .55
def tam_toi(LU, lot=False):          # lot = a second, wider strip a little deeper, so that no light shows through a hairline at the rim
    P = LU['P']; m = len(LU['up']); X = P[LU['up'], 0]; q = [np.c_[X, np.full(m, y), np.full(m, XA + d)] for d in ((0, .04) if lot else (0,)) for y in (.74, .73)]; return dat_luoi('trong', np.concatenate(q), [t for o in range(0, len(q) * m, 2 * m) for i in range(o, o + m - 1) for t in ((i, i + m, i + 1), (i + 1, i + m, i + m + 1))])
def mau_toi(UM, rang=0):          # no tongue: pink low in the mouth reads as a tongue put out. rang = the share of the opening the upper teeth take
    def f(P, n): v = (P[:, 1] / SC - .73) / .01; a = np.abs(P[:, 0]) / (UM * SC); c = mix(flat(len(P), '#7b2f3b'), '#4c1a24', ss(v, .10, .85)); return over(c, '#fff8f0', soft(np.maximum((1 - rang * (1 - (a / .80) ** 4)) - v, (a - .74) * .5), .05)) if rang else c
    return f
def toi_vao_cho(LU, ha, YP):
    def f(T): P, n, J, W, nm = T['P'], T['N'], T['J'], T['W'], T['nm']; q = P[:, 2] > (XA - .02) * SC; Q = P[q] / SC; up = Q[:, 1] > .735; C = LU['P'][LU['up']]; R = np.stack([Q[:, 0], np.interp(Q[:, 0], C[:, 0], C[:, 1]), np.interp(Q[:, 0], C[:, 0], C[:, 2]) ], 1); w = ha(R - [0, 1.2e-5, 0]) / (.9 * (YP - R[:, 1])) * ~up; lot = Q[:, 2] > XA + .02; R = R + np.stack([np.where(np.abs(R[:, 0]) > np.abs(C[:, 0]).max() * .985, np.sign(R[:, 0]) * .0012, 0), np.where(up, .0009, -.0011), 0 * w - .0014], 1) * lot[:, None]; b = np.round(np.clip(w, 0, 1) * 255); J[q] = [nm.index('head'), nm.index('mouth'), 0, 0]; W[q] = np.stack([255 - b, b, b * 0, b * 0], 1); P[q] = R * SC; n[q] = [0, .2, .98]
    return f
_d0 = Fig._density
def mat_do(truoc, DAY, rieng=()):          # the front of the face is laid out flat as seen from the front, with more picture; truoc(centre, normal) = which faces
    def den(self, ob, k):
        nm = ob.name.split('.')[0]; _d0(self, ob, k); me = ob.data
        if nm == 'trong': lv = np.empty(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', lv); me.uv_layers.active.data.foreach_set('uv', (K(V(ob))[lv][:, :2] * 2).ravel()); return
        if nm in rieng: return
        lv = np.empty(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', lv); p = K(V(ob))[lv] / SC; f = np.repeat(np.arange(len(lv) // 3), 3); q = p.reshape(-1, 3, 3); n = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); n /= np.maximum(1e-12, np.linalg.norm(n, axis=1, keepdims=True)); g = np.ones(len(q), bool) if nm == 'mat' else truoc(q.mean(1), n); uv = np.empty(len(lv) * 2); me.uv_layers.active.data.foreach_get('uv', uv); uv = np.where(g[f][:, None], p[:, :2] * SC * DAY + (5 if nm == 'than' else 9), uv.reshape(-1, 2)); me.uv_layers.active.data.foreach_set('uv', uv.ravel())
    Fig._density = den
def ghep(path, vung, k=.50, sau=None):
    """light of the face evened, as for Cốm (vung(x, y, z, nz) = how much); the bone of the eyes is turned so that the kit's blink (scale .12 along its y) draws the open eyes back into the head"""
    d = bytearray(open(path, 'rb').read()); jl = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + jl]); b = bytearray(d[28 + jl:]); A = j['meshes'][0]['primitives'][0]['attributes']; g = lambda i: (j['accessors'][i], j['bufferViews'][j['accessors'][i]['bufferView']]); R_ = lambda i, dt, n: np.frombuffer(bytes(b), dt, g(i)[0]['count'] * n, g(i)[1]['byteOffset']).reshape(-1, n).copy()
    def ghi(i, a): o = g(i)[1]['byteOffset']; r = a.tobytes(); b[o:o + len(r)] = r
    P = R_(A['POSITION'], '<f4', 3); N_ = R_(A['NORMAL'], 'i1', 4); J = R_(A['JOINTS_0'], 'u1', 4); W = R_(A['WEIGHTS_0'], 'u1', 4); sk = j['skins'][0]; nm = [j['nodes'][i]['name'] for i in sk['joints']]; n = N_[:, :3] / 127.; T = dict(P=P, N=n, J=J, W=W, nm=nm); 
    if sau: sau(T); ghi(A['POSITION'], T['P']); ghi(A['JOINTS_0'], T['J']); ghi(A['WEIGHTS_0'], T['W']); a = j['accessors'][A['POSITION']]; a['min'], a['max'] = [float(v) for v in P.min(0)], [float(v) for v in P.max(0)]
    x, y, z = (P / SC).T; me = (J[:, 0] == nm.index('eyes')) & (W[:, 0] > 200); n[me] = n[~me][cKDTree(P[~me]).query(P[me])[1]]; f = vung(x, y, z, n[:, 2]) * k; n = n * (1 - f)[:, None] + np.array([0, .18, .98]) * f[:, None]; n /= np.linalg.norm(n, axis=1, keepdims=True); N_[:, :3] = np.round(n * 127); ghi(A['NORMAL'], N_)
    e = nm.index('eyes'); nd = j['nodes'][sk['joints'][e]]; r = math.sqrt(.5); nd['rotation'] = [r, 0, 0, r]; I = R_(sk['inverseBindMatrices'], '<f4', 16); M = I[e].reshape(4, 4).T; Q = np.eye(4); Q[:3, :3] = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]]); I[e] = (Q @ M).T.ravel(); ghi(sk['inverseBindMatrices'], I)
    js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4); open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(js) + len(b)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(b), 0x004E4942) + bytes(b))
O_ = dict(tris=1e9, cull=False, occl=False, ao=0, density=1.); _z = lambda P: np.full(len(P), 1.)
def tay_khop(m, w, S0, W, up, el, co, tay, ngon, cai, tro):          # the chain of one skin: shoulder, upper arm, forearm, hand, index, the other fingers (thumb stays with the hand)
    x, y, z = m.W0.T; ax = np.abs(x)
    for s, b in ((1, 'A'), (-1, 'B')):
        ws = w * (x * s > 0); u = ss(ax, *up); e = el(ax) if callable(el) else ss(ax, *el); h = ss(ax, *co); g = ss(ax, *ngon) * ~cai(ax, z); i = ss(z, *tro)
        W['arm' + b] = ws * (1 - u); W['tay' + b] = ws * u * (1 - e); W['kh' + b] = ws * u * e * (1 - h); W['ba' + b] = ws * u * e * h * (1 - g); W['ng' + b] = ws * u * e * h * g * i; W['cu' + b] = ws * u * e * h * g * (1 - i)
