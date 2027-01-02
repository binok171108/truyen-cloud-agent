"""Cốm of the stories from the user's own model (com-truyen.glb), her shape kept as it is:  bpy311 cast_com_truyen.py -- DIR OUT.glb   (DIR holds kit.npz and mau.png, see com_truyen_mo.py)
The mesh is welded and made lighter where nobody looks; lips cut apart, open eyes as their own skin over painted closed lids, the joints of taykhop.py.
Colours: every spot is looked up in the model's picture, then laid in the clean light colours of the stories (soft shades, no grey)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_a = sys.argv[sys.argv.index('--') + 1:]; DIR, OUTF = _a[0], _a[1]; sys.argv = sys.argv[:1]
from figlib import *
from taykhop import xuong
import igl
from scipy import ndimage as ndi, sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from skimage.color import rgb2lab, lab2rgb
SC = .41; gb = lambda P: (P[:, 0] / SC, P[:, 1] / SC, P[:, 2] / SC); KB = lambda x, y, z: (x * SC, y * SC, z * SC); k_ = lambda u, a, b: np.maximum(0, 1 - np.minimum(np.abs(u), 1) ** a) ** b; hx = lambda h: np.asarray(hexrgb(h), float)
flat = lambda P, h: np.tile(hx(h), (len(P), 1))
# ───────── the model and its picture
_K = np.load(f'{DIR}/kit.npz'); PS, TS, US = _K['P'], _K['T'], _K['UV']; IM = np.asarray(Image.open(f'{DIR}/mau.png').convert('RGB'), float) / 255; IMM = np.stack([ndi.median_filter(IM[::2, ::2, i], 13) for i in range(3)], 2); LAB = rgb2lab(IM); LHP = LAB[..., 0] - ndi.gaussian_filter(LAB[..., 0], 7.)
fn = np.cross(PS[TS[:, 1]] - PS[TS[:, 0]], PS[TS[:, 2]] - PS[TS[:, 0]]); ar = np.linalg.norm(fn, axis=1); fn /= np.maximum(ar, 1e-12)[:, None]
def lay(A, uv): h, w = A.shape[:2]; xy = [uv[:, 1] * h - .5, uv[:, 0] * w - .5]; return ndi.map_coordinates(A, xy, order=1, mode='nearest') if A.ndim == 2 else np.stack([ndi.map_coordinates(A[..., i], xy, order=1, mode='nearest') for i in range(A.shape[2])], 1)
_r = np.random.default_rng(1); _k = np.repeat(np.arange(len(TS)), np.clip(ar / ar.sum() * 150000, 2, 60).astype(int)); _w = _r.dirichlet([1, 1, 1], len(_k)); _Q = np.einsum('nk,nkd->nd', _w, PS[TS[_k]]); _T6 = cKDTree(np.c_[_Q, fn[_k] * .02])
def tim(P, n):          # where on the model's picture a point lies; thin layers are told apart by the way they face
    p = P / SC; _, t, c = igl.point_mesh_squared_distance(p, PS, TS); a, b, d = (PS[TS[t]][:, i] for i in range(3)); v0, v1, v2 = b - a, d - a, c - a; d00, d01, d11, d20, d21 = [(q * r).sum(1) for q, r in ((v0, v0), (v0, v1), (v1, v1), (v2, v0), (v2, v1))]; k = np.maximum(d00 * d11 - d01 * d01, 1e-18); v = (d11 * d20 - d01 * d21) / k; w = (d00 * d21 - d01 * d20) / k; uv = np.einsum('ij,ijk->ik', np.clip(np.stack([1 - v - w, v, w], 1), 0, 1), US[TS[t]])
    x = (fn[t] * n).sum(1) < .05
    if x.any(): _, i = _T6.query(np.c_[p[x], n[x] * .02]); uv[x] = np.einsum('ij,ijk->ik', _w[i], US[TS[_k[i]]])
    return uv
# ───────── colours
LOP = dict(vay=((70, 6.5, -2.5), '#cfc0e6', .62), hong=((68, 23, 9), '#f8b0be', .62), kem=((85, 2.5, 8.5), '#fff4e4', .75), bacha=((81, -8, 3), '#b4e6d4', .70), vang=((64, 10, 55), '#f9c03f', .62), nau=((30, 13, 24), '#b27a45', .70), da=((75, 14, 18), '#ffd5b9', .42), toc=((13, 5, 3), '#3a2622', 1.))
TEN = list(LOP); REF = np.array([LOP[k][0] for k in TEN], float); DICH = rgb2lab(np.array([hx(LOP[k][1]) for k in TEN])[None])[0]; GL = np.array([LOP[k][2] for k in TEN])
SX = np.array([.097, .655, .008]); AB = 30.6; U_ = np.array([math.sin(math.radians(AB)), -math.cos(math.radians(AB)), 0]); L1, L2 = .122, .112; LT_ = L1 + L2
def truc(p): q = p * [1, 1, 1]; q = np.c_[np.abs(q[:, 0]), q[:, 1:]] - SX; t = q @ U_; return t, np.linalg.norm(q - t[:, None] * U_, axis=1)
XB = lambda y: np.interp(y, [.36, .40, .42, .44, .46, .48, .50, .52, .54], [.176, .166, .159, .148, .1395, .1280, .1140, .1078, .1062])          # her side: what lies further out is sleeve or hand
def lop(p, lab, n, nach):          # what each spot is made of: by its colour, among the things that can be there
    x, y, z = p.T; t, r = truc(p); hand = (t > LT_ - .035) & ((r < .0605) | (np.abs(x) > .172) & (y > .372)) & (np.abs(x) > .16) & (y < .52); dau = (y > .655) & (np.abs(x) < .20); D = ((lab[:, None, 1] - REF[None, :, 1]) ** 2 + (lab[:, None, 2] - REF[None, :, 2]) ** 2) / 36 + ((lab[:, None, 0] - REF[None, :, 0]) / 26) ** 2; i = TEN.index; F9 = 60.
    D[:, i('da')] += F9 * ~(hand | dau); D[:, i('toc')] += F9 * (~dau | (y < .705) & ((np.abs(x) < .056) & (z > -.02) | (lab[:, 0] > 21))); D[:, i('toc')] += F9 * ((np.abs(x) < .070) & (y < .702) & (z > 0) | (y > .655) & (y < .726) & (np.abs(x) < .063) & (z > -.075) & ((z > -.012) & (n[:, 1] > -.2) | (n[:, 1] > .25) & (n[:, 0] * np.sign(x) > .15))); D[:, i('nau')] += F9 * (y > .11); D[:, i('vang')] += F9 * ((y > .11) & (y < .90)); D[:, i('bacha')] += F9 * ~((t > .10) & (np.abs(x) > .10) & (y > .42) & (y < .60)); D[:, i('vay')] += F9 * ((y > .62) | hand | (y > .532) & (t < .085)); duoi = (np.abs(x) > .078) & (y > .672) & (y < .72) & (lab[:, 1] < 12); lon = (x > -.1005) & (x < -.0903) & (y > .757) & (y < .797) & (z > .030) & (z < .0580); D[:, i('hong')] += F9 * ((y < .33) | dau & (y > .70) & (y < .84)); D[:, i('kem')] += F9 * ((y < .33) | (y > .70) & (y < .86) | hand)
    D[:, [i('hong'), i('kem'), i('bacha')]] += (F9 * ((y < .522) & ((np.abs(x) < XB(y) + .001) | (y < .372)) & (z < .080)))[:, None]          # the skirt where the sleeves touched it
    nach = nach & (y > .50); D[nach] += 90.; D[nach, i('hong')] = 0; D[duoi | lon] += 90.; D[duoi | lon, i('toc')] = 0          # the tips of her hair and the lock at her ear
    # shade keeps its colour: dark pink is still pink
    d = D.min(1); W = np.exp(-(D - d[:, None]) / 1.1); return W / W.sum(1, keepdims=True)
EX, EY = .0430, .7850; UM, YM = .0192, .7337; yB = lambda u: YM - .0045 * k_(u, 2., 1.)
mat_o = lambda x, y: (np.sqrt(((np.abs(x) - .0490) / .0262) ** 2 + ((y - .7875) / .0252) ** 2) - 1) * .025          # the open eye with its lashes, signed distance
def mau(mo):
    def f(P, n):
        p = P / SC; x, y, z = p.T; uv = tim(P, n); s = lay(IM, uv); lab = rgb2lab(s[None])[0]; hp = lay(LHP, uv); t, r = truc(p); ax = np.abs(x)
        vaio = (y > .50) & (y < .69) & (ax > .080) & (t < .072)          # thin stitch lines on the shoulders: the even colour round them
        lm = rgb2lab(lay(IMM, uv)[None])[0]; vaio = vaio | (ax > .107) & (ax < .150) & (y > .735) & (y < .815) & (z > -.02) & (lm[:, 0] > 50)          # … and at the ears
        if vaio.any(): lab[vaio] = rgb2lab(lay(IMM, uv[vaio])[None])[0]
        co = (y > .655) & (y < .726) & (ax < .063) & (z > -.075) & ((z > -.012) & (n[:, 1] > -.2) | (n[:, 1] > .25) & (n[:, 0] * np.sign(x) > .15)); nach = np.zeros(len(p), bool) if NACH is None else NACH.query(p, distance_upper_bound=.0045)[0] < .0045; W = lop(p, lab, n, nach); kh = (1 - ss(np.hypot((ax - .0500) / .0300, (y - .7880) / .0270), .86, 1.22)) * (z > .04); khoe = kh > .3; W[khoe] = np.eye(len(TEN))[TEN.index('da')]; lk = lab.copy(); lab = lab * (1 - kh)[:, None] + np.array([75.5, 14.5, 18]) * kh[:, None]; top = (y > .885) & (ax < .050) & (np.hypot(lab[:, 1], lab[:, 2]) < 15); W[top] = np.eye(len(TEN))[TEN.index('toc')]; dL = lab[:, :1] - REF[None, :, 0]; dL = np.where(dL < 0, -28 * np.tanh(-dL * GL / 28), dL * GL * .8); g = np.array([.45, .45, .4, .5, .45, .5, .92, 0]); out = []
        L_ = DICH[None, :, 0] + dL; a_ = DICH[None, :, 1] + (lab[:, 1:2] - REF[None, :, 1]) * g + np.array([0, 0, 0, 0, 0, 0, 1.6, 0]) + np.maximum(-dL, 0) * .16; b_ = DICH[None, :, 2] + (lab[:, 2:3] - REF[None, :, 2]) * g; trong = (y < .5) & (lab[:, 0] < 47) & (y > .075); L_[trong, 0] = np.maximum(L_[trong, 0], 52); q = TEN.index('kem'); L_[co, q] = np.maximum(L_[co, q], 84); a_[co, q] = np.minimum(a_[co, q], 4)
        c = lab2rgb(np.stack([(L_ * W).sum(1), (a_ * W).sum(1), (b_ * W).sum(1)], 1)[None])[0]
        # hair: strands of the picture, warmer and lighter, with a soft ring of light
        wt = W[:, TEN.index('toc')]; v = hp / 2.6 + (np.minimum(lab[:, 0], np.where(y < .73, 20, 99)) - 13) / 14; v = np.where(top, 0, v); h = mix(flat(P, '#241613'), '#4a3029', ss(v, -.9, .75)); h = mix(h, '#6d4a3d', ss(v, .35, 1.7) * .75); ring = np.exp(-((n[:, 1] - .50) / .20) ** 2) * (y > .74); h = mix(h, '#94694f', ring * (.14 + .28 * ss(hp, -.6, 1.6))); h = mix(h, '#2a1b1e', ss(3.0 - lm[:, 1], 0, 1.2) * ss(15 - lm[:, 0], 0, 4) * (y > .80) * (z > -.02)); c = c * (1 - wt)[:, None] + h * wt[:, None]
        face = (z > .05) & (y > .69) & (y < .845) & (ax < .115); wd = W[:, TEN.index('da')]
        gs = lambda px, py, rx, ry: np.exp(-(((ax - px) / rx) ** 2 + ((y - py) / ry) ** 2)); c = over(c, '#ff9d95', gs(.0600, .7560, .0190, .0125) * .42 * face * wd); c = over(c, '#fff1e2', gs(0, .7100, .030, .012) * .35 * face * wd)
        # brows, mouth and the tip of the nose stay as they are drawn
        br = soft(seg2(ax, y, [(.0345, .8244), (.0445, .8245), (.0540, .8236), (.0620, .8212), (.0690, .8176)], .0026, .0014), .0010) * ss(74 - lab[:, 0], 5, 24) * (z > .05); c = c * (1 - br)[:, None] + mix(s, '#4e3027', np.array([.35])) * br[:, None]
        q = soft(np.maximum(np.abs(y - yB(x / UM)) - .0030, ax - .0225), .0014) * (z > .05) * ss(76 - lab[:, 0], 3, 14); c = c * (1 - q)[:, None] + (s * [1.05, .99, .98] + [.0, .0, .0]) * q[:, None]; q = np.exp(-((np.maximum(np.abs(y - yB(x / UM)) - .00030, 0)) / .00065) ** 2) * k_(x / .0208, 3, 1) * (z > .05); c = over(c, '#c2605c', q * .75)
        eo = (soft(mat_o(x, y) - .0003, .0009) if mo else ss(-mat_o(x, y), -.004, .010)) * (z > .04)
        if mo:
            e = s.copy(); dx, dy = ax - EX, y - EY; iris = soft((np.hypot(dx / .0150, dy / .0186) - 1) * .016, .0010) * (s.max(1) < .62); e = over(e, '#8a5333', iris * ss(-dy, -.002, .015) * np.exp(-(dx / .011) ** 2) * .80); e = over(e, '#ffffff', soft(np.hypot(x - np.sign(x) * EX - .0050, dy + .0088) - .0019, .0005) * .92 * (z > .04))
            eye = ss(72 - lk[:, 0], 5, 26) + ss(s.min(1), .72, .80) * (np.hypot((ax - .0500) / .0230, (y - .7835) / .0210) < 1); eye = np.clip(np.maximum(eye, soft((np.hypot((ax - .0475) / .0192, (y - .7850) / .0190) - 1) * .018, .0012)), 0, 1) * eo; c = c * (1 - eye)[:, None] + e * eye[:, None]
        else:
            c = c * (1 - eo)[:, None] + mix(np.where(kh[:, None] > .9, lab2rgb(np.tile(DICH[TEN.index('da')] + [0, 1.6, 0], (len(P), 1))[None])[0], c), '#f7b99c', gs(.0480, .7880, .017, .010) * .30) * eo[:, None]
            c = over(c, '#3a2420', soft(seg2(ax, y, [(.0285, .7772), (.0370, .7728), (.0480, .7716), (.0590, .7742), (.0680, .7800)], .0011, .0016), .0006) * (z > .04))
            for a, b in (((.0600, .7750), (.0655, .7728)), ((.0655, .7782), (.0720, .7772))): c = over(c, '#3a2420', soft(seg2(ax, y, [a, b], .0010, .0004), .0005) * (z > .04))
        return np.clip(c, 0, 1)
    return f
# ───────── one mesh: welded, cut, lighter
def han():
    q, k = np.unique(np.round(PS * 2e5).astype(int), axis=0, return_inverse=True); k = k.ravel(); P = np.zeros((len(q), 3)); np.add.at(P, k, PS); P /= np.bincount(k)[:, None]; T = k[TS]; ok = (T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 2] != T[:, 0]); s = lay(IM, US); C = np.zeros((len(q), 3)); np.add.at(C, k, s); return P, T[ok], C / np.bincount(k)[:, None]
NHAN = []; NACH = None; TRG = float(os.environ.get('TRG', .030)); EB = float(os.environ.get('EB', .046))
def roi(P, T, C):          # sleeves and skirt grew together where they touch: parted there, both sides closed again
    t, r = truc(P); arm = (t > .070) & (np.abs(P[:, 0]) > XB(P[:, 1])) & (P[:, 1] > .372) & (r < .10); lo = P[:, 1] < .545
    NHAN.append(arm); m = arm[T]; x = lo[T].any(1) & m.any(1) & ~m.all(1); T1 = T[~x]; c = np.sort(np.r_[T1[:, :2], T1[:, 1:], T1[:, [2, 0]]], 1); eu, k = np.unique(c, axis=0, return_counts=True); e = eu[k == 1]; cu = np.sort(np.r_[T[:, :2], T[:, 1:], T[:, [2, 0]]], 1); eu0, k0 = np.unique(cu, axis=0, return_counts=True); cu = set(map(tuple, eu0[k0 == 1])); e = [tuple(q) for q in e if tuple(q) not in cu]
    bm = bmesh.new(); vs = [bm.verts.new(q) for q in P]; [bm.faces.new([vs[i] for i in q]) for q in T1 if bm.faces.get([vs[i] for i in q]) is None]; ed = [bm.edges.get((vs[a], vs[b])) for a, b in e]; n0 = len(bm.faces); q = bmesh.ops.holes_fill(bm, edges=[a for a in ed if a], sides=0)['faces']; bmesh.ops.triangulate(bm, faces=q); bm.verts.index_update(); T2 = np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); q = T2[n0:]; q = q[arm[q].any(1) & ~arm[q].all(1)]; print('   web faces', len(q)); globals().update(_WEB=q); print('   parted', x.sum(), 'closed with', len(T2) - n0)
    P = P.copy(); q = ~arm & (P[:, 1] > .400) & (P[:, 1] < .545) & (np.abs(P[:, 2]) < .070) & (t > .03); lim = np.interp(P[:, 1], [.40, .42, .44, .46, .48, .50, .52, .545], [.157, .150, .141, .132, .122, .1105, .1025, .1015]); P[q, 0] = np.sign(P[q, 0]) * np.minimum(np.abs(P[q, 0]), lim[q])          # no splinters left standing out
    q = arm & (r > .057) & (t < LT_ - .05); ax_ = np.c_[np.abs(P[:, :1]), P[:, 1:]]; mid = SX + t[:, None] * U_; ax_[q] = mid[q] + (ax_ - mid)[q] * (.057 / r[q])[:, None]; P[q] = ax_[q] * np.c_[np.sign(P[q, 0]), np.ones((q.sum(), 2))]
    # the inner side of the sleeve lies flatter and smooth, so that it folds cleanly when the elbow bends
    sg = np.sign(P[:, :1]) ** [[1, 0, 0]]; A = P * sg; t = (A - SX) @ U_; mid = SX + t[:, None] * U_; Nb = np.array([-U_[1], U_[0], 0]) * -1; h_ = (A - mid) @ Nb; lim = np.interp(t, [.050, .082, .165, .195], [.060, TRG, TRG, .060]); q = arm & (h_ > lim); A[q] -= (h_ - lim)[q][:, None] * Nb; e = np.unique(np.sort(np.r_[T2[:, :2], T2[:, 1:], T2[:, [2, 0]]], 1), axis=0); m = arm & (h_ > .6 * lim) & (t > .060) & (t < .190); M = sp.coo_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(len(P),) * 2).tocsr(); dg = np.asarray(M.sum(1)).ravel(); dg[dg == 0] = 1; print('   sleeve smoothed', q.sum(), m.sum())
    for _ in range(8): A[m] += .6 * ((M @ A) / dg[:, None] - A)[m]
    P = A * sg; NHAN.append(m); return P, T2, C
PW, TW, CW = roi(*han()); NACH = cKDTree(np.einsum('nk,mkd->mnd', np.random.default_rng(3).dirichlet([1, 1, 1], 900), PW[_WEB]).reshape(-1, 3)) if len(_WEB) else None; LW = rgb2lab(CW[None])[0]; NV = len(PW); ED = np.unique(np.sort(np.r_[TW[:, :2], TW[:, 1:], TW[:, [2, 0]]], 1), axis=0)
def noi(m): i = np.nonzero(m)[0]; r = -np.ones(NV, int); r[i] = np.arange(len(i)); e = r[ED]; e = e[(e >= 0).all(1)]; n, l = connected_components(sp.coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(i),) * 2), False); return i, l
def dieu(co, gt):          # weights that glide between the known places, along the surface
    A = sp.coo_matrix((np.ones(len(ED) * 2), (np.r_[ED[:, 0], ED[:, 1]], np.r_[ED[:, 1], ED[:, 0]])), shape=(NV, NV)).tocsr(); Lp = sp.diags(np.asarray(A.sum(1)).ravel() + 1e-9) - A; u = ~co; w = gt.astype(float).copy(); w[u] = spsolve(Lp[u][:, u].tocsc(), -Lp[u][:, co] @ gt[co].astype(float)); return np.clip(w, 0, 1)
def trong_so():
    x, y, z = PW.T; t, r = truc(PW); W = {}; hair = (LW[:, 0] < 30) & (y > .64); chroma = np.hypot(LW[:, 1], LW[:, 2]); skin = (LW[:, 2] > 13) & (LW[:, 0] > 40)
    wa = {}
    for s, b in ((1, 'A'), (-1, 'B')):
        m = (x * s > .09) & NHAN[0] & (y < .60); i, l = noi(m); sd = np.nonzero((x * s > .19) & (y < .43) & skin)[0]; c = np.bincount(l[np.isin(i, sd)]).argmax(); arm = np.zeros(NV, bool); arm[i[l == c]] = True; print('   arm', b, arm.sum(), 'lowest', y[arm].min().round(3), 'inner', (x * s)[arm].min().round(3))
        zero = (x * s < .080) | (y < .56) & ~arm | (y > .69) | hair; w = dieu(arm | zero, arm); wa[b] = w; e = ss(t, L1 - EB, L1 + EB); cuff = ~skin; h = ss(t, LT_ - .006, LT_ + .014) * ~cuff * arm; g = ss(t, LT_ + .044, LT_ + .064) * h * (z < .046); i1 = ss(z, .016, .026); up = ss(t, .035, .080)
        W['arm' + b] = w * (1 - up); W['tay' + b] = w * up * (1 - e); W['kh' + b] = w * up * e * (1 - h); W['ba' + b] = w * up * e * h * (1 - g); W['ng' + b] = w * up * e * g * i1; W['cu' + b] = w * up * e * g * (1 - i1)
    o = 1 - wa['A'] - wa['B']; hd = np.where(hair, 1., ss(y, .672, .692)) * ((y > .69) | hair | skin & (np.abs(x) < .075)); jac = (y < .70) & ~hair & ~skin; hd = np.where(jac & (y < .695), 0, hd)
    chan = (y < .078) | (y < .20) & (np.hypot(np.abs(x) - .055, z - .0) < .058); lac = .34 * ss(-y, -.44, -.10); rs = ss(x, -.07, .07); la = np.where(chan, 1. * (x > 0), lac * rs); lb = np.where(chan, 1. * (x <= 0), lac * (1 - rs)); o = o * (1 - hd); W['head'] = hd * (1 - wa['A'] - wa['B']); W['legA'] = o * la; W['legB'] = o * lb; ng = ss(-y, -.535, -.475); W['spine'] = o * (1 - la - lb) * (1 - ng); W['root'] = o * (1 - la - lb) * ng;          # the skirt hangs from the waist when she bends
    return W
WW = trong_so(); _cay = cKDTree(PW)
YP = .7640; D0 = .0135; EP = .868
def ha(p): x, y, z = p.T; dy = np.maximum(yB(x / UM) - y, 0); r = np.abs(x) / (UM + .70 * dy); return D0 * np.maximum(0, 1 - np.minimum(r, 1) ** 2) ** 1.2 * (y < yB(x / UM)) * ss(z, .05, .08) * np.exp(-(dy / .026) ** 4)
def nang(P):
    p = P / SC; e, i = _cay.query(p, 3); v = 1 / (e + 1e-5) ** 2; v /= v.sum(1, keepdims=True); W = {k: (w[i] * v).sum(1) for k, w in WW.items()}; m = np.clip(ha(p) / (.9 * np.maximum(YP - p[:, 1], .012)), 0, 1); W['mouth'] = W['head'] * m; W['head'] = W['head'] * (1 - m); return W
def chia(P, T, dai):          # shorter edges round lips and eyes; the surface stays where it is
    for _ in range(3):
        P = list(map(tuple, P)); A = np.array(P); ok = (A[:, 2] > .05) & ((np.abs(A[:, 0]) < .030) & (np.abs(A[:, 1] - .730) < .016) | (mat_o(A[:, 0], A[:, 1]) < .010)); new = {}; out = []
        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k in new: return new[k]
            if not (ok[a] and ok[b]) or np.linalg.norm(A[a] - A[b]) < dai * (1.6 if A[a][1] > .755 else 1): return None
            new[k] = len(P); P.append(tuple((A[a] + A[b]) / 2)); return new[k]
        for a, b, c in T:
            m = [mid(a, b), mid(b, c), mid(c, a)]; n = sum(q is not None for q in m); v = [a, b, c]
            if n == 0: out.append((a, b, c)); continue
            if n == 3: out += [(a, m[0], m[2]), (m[0], b, m[1]), (m[2], m[1], c), (m[0], m[1], m[2])]; continue
            i = next(i for i in range(3) if m[i] is not None and (n == 1 or m[(i + 2) % 3] is not None)); p, q, r = v[i], v[(i + 1) % 3], v[(i + 2) % 3]
            if n == 1: out += [(p, m[i], r), (m[i], q, r)]
            else: w = m[(i + 2) % 3]; out += [(p, m[i], w), (m[i], q, r), (m[i], r, w)]
        T = out; P = np.array(P)
    return P, np.array(T)
def cat_moi(P, T):          # split along the line between the lips
    x, y, z = P.T; g = y - yB(x / UM); g = np.where(np.abs(g) < 1e-7, 1e-7, g); Pk = list(map(tuple, P)); new = {}; out = []; ok = (z > .05) & (np.abs(y - .730) < .02)
    def mid(a, b):
        k = (min(a, b), max(a, b))
        if k in new: return new[k]
        if not (ok[a] and ok[b]) or g[a] * g[b] >= 0: return None
        A, B_ = P[k[0]], P[k[1]]; lo, hi = 0., 1.
        for _ in range(26): t = (lo + hi) / 2; q = A + (B_ - A) * t; e = q[1] - yB(q[0] / UM); lo, hi = (t, hi) if e * g[k[0]] > 0 else (lo, t)
        if abs(q[0]) > UM * 1.12: return None
        new[k] = len(Pk); Pk.append(tuple(q)); return new[k]
    for a, b, c in T:
        m = [mid(a, b), mid(b, c), mid(c, a)]; n = sum(q is not None for q in m); v = [a, b, c]
        if n == 0: out.append((a, b, c)); continue
        i = next(i for i in range(3) if m[i] is not None and (n == 1 or m[(i + 2) % 3] is not None)); p, q, r = v[i], v[(i + 1) % 3], v[(i + 2) % 3]
        if n == 1: out += [(p, m[i], r), (m[i], q, r)]
        else: w = m[(i + 2) % 3]; out += [(p, m[i], w), (m[i], q, r), (m[i], r, w)]
    Pk = np.array(Pk); T = np.array(out); cut = np.array(sorted(new.values())); cut = cut[np.argsort(Pk[cut, 0])]; mo = cut[np.abs(Pk[cut, 0]) < UM * .97]; low = {c: len(Pk) + i for i, c in enumerate(mo)}; Pk[mo, 1] = yB(Pk[mo, 0] / UM) + 4e-6; n0 = len(P); G_ = np.where(T < n0, g[np.minimum(T, n0 - 1)], 0); cen = Pk[T].mean(1); un = np.where((T < n0).any(1), G_.sum(1) < 0, cen[:, 1] < yB(cen[:, 0] / UM)); Pk = np.r_[Pk, Pk[mo] - [0, 8e-6, 0]]
    T = np.array([[low.get(v, v) if d else v for v in t] for t, d in zip(T, un)]); return Pk, T, mo, np.array([low[c] for c in mo])
def dat_luoi(ten, P, T): me = bpy.data.meshes.new(ten); me.from_pydata([B(q) for q in P * SC], [], [tuple(map(int, t)) for t in T]); me.uv_layers.new(name='UVMap'); me.update(); ob = link(bpy.data.objects.new(ten, me)); shade_smooth(ob); activate(ob); return ob
SO = int(os.environ.get('SO', 12600)); _LUU = {}; XA = .55
def _me(self, p):
    if p['name'] == 'than':
        ob = dat_luoi('than', PW, TW); x, y, z = PW.T; face = (z > .055) & (y > .690) & (y < .842) & (np.abs(x) < .100); w = np.full(NV, .30); w[y < .5] = .42; w[(y > .84) & (LW[:, 0] < 30)] = .40; w[face] = .0; hoa = (y > .86) & (LW[:, 1] > 10) & (z > .02); w[hoa] = .22; w[(y > .07) & (y < .100)] = .20; w[(z > .085) & (y > .33) & (y < .69)] = .24; w[(np.abs(x) > .17) & (y < .48) & (LW[:, 2] > 13)] = .12; w[(y > .80) & (y < .935) & (LW[:, 0] > 50) & (np.hypot(LW[:, 1], LW[:, 2]) < 16) & (np.abs(x) > .05)] = 0; w[(x > .02) & (x < .115) & (y > .555) & (y < .665) & (z > .06) & (LW[:, 0] > 72) & (LW[:, 1] < 8)] = .10
        w[NHAN[1]] = 0; vg = ob.vertex_groups.new(name='g')
        for v in np.unique(w[w > 0]): vg.add(np.nonzero(w == v)[0].tolist(), float(v), 'REPLACE')
        m = ob.modifiers.new('d', 'DECIMATE'); m.vertex_group = 'g'; m.ratio = SO / len(TW); bpy.ops.object.modifier_apply(modifier=m.name); P = K(V(ob)) / SC; T = np.array([q.vertices[:] for q in ob.data.polygons]); print('   welded', len(TW), 'now', len(T)); bpy.data.objects.remove(ob); P, T, up, lo = cat_moi(*chia(P, T, .0058)); _LUU.update(P=P, T=T, up=up, lo=lo); print('   cut lips', len(up), 'tris', len(T)); return dat_luoi('than', P, T)
    if p['name'] == 'mat':
        P, T = _LUU['P'], _LUU['T']; f = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); n = np.zeros_like(P); [np.add.at(n, T[:, i], f) for i in range(3)]; n /= np.maximum(1e-12, np.linalg.norm(n, axis=1, keepdims=True)); i = (mat_o(P[:, 0], P[:, 1]) < .0048) & (P[:, 2] > .045) & (n[:, 2] > .05); t = T[i[T].any(1)]; u, k = np.unique(t, return_inverse=True); k = k.reshape(-1, 3); e = np.sort(np.r_[t[:, :2], t[:, 1:], t[:, [2, 0]]], 1); eu, c = np.unique(e, axis=0, return_counts=True); v = np.isin(u, np.unique(eu[c == 1])); print('   eyes', len(t)); return dat_luoi('mat', P[u] + n[u] * (.0007 * ~v + .00012)[:, None], k)
    P = _LUU['P']; m = len(_LUU['up']); X = P[_LUU['up'], 0]; q = np.r_[np.c_[X, np.full(m, .74), np.full(m, XA)], np.c_[X, np.full(m, .73), np.full(m, XA)]]; return dat_luoi('trong', q, [t for i in range(m - 1) for t in ((i, i + m, i + 1), (i + 1, i + m, i + m + 1))])
DAY = float(os.environ.get('DAY', 3.0)); _d0 = Fig._density
def _den(self, ob, k):
    nm = ob.name.split('.')[0]; me = ob.data; lv = np.empty(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', lv); p = K(V(ob))[lv] / SC
    if nm == 'trong': me.uv_layers.active.data.foreach_set('uv', (p[:, :2] * SC * 2).ravel()); return
    _d0(self, ob, k); f = np.repeat(np.arange(len(lv) // 3), 3); q = p.reshape(-1, 3, 3); n = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); n /= np.maximum(1e-12, np.linalg.norm(n, axis=1, keepdims=True)); c = q.mean(1); s = lay(LAB[..., 0], tim(c * SC, n)); g = (c[:, 2] > .060) & (c[:, 1] > .692) & (c[:, 1] < .828) & (np.abs(c[:, 0]) < .100) & (n[:, 2] > .22) & ((s > 42) | (c[:, 1] < .815) & (mat_o(c[:, 0], c[:, 1]) < .009))
    if nm == 'mat': g[:] = True
    uv = np.empty(len(lv) * 2); me.uv_layers.active.data.foreach_get('uv', uv); uv = np.where(g[f][:, None], p[:, :2] * SC * DAY + (5 if nm == 'than' else 9), uv.reshape(-1, 2)); me.uv_layers.active.data.foreach_set('uv', uv.ravel())
Fig._mesh, Fig._density = _me, _den
F = Fig('com', {'root': (None, (0, 0, 0)), 'spine': ('root', KB(0, .500, 0)), 'head': ('spine', KB(0, .685, .004)), 'mouth': ('head', KB(0, YP, .10)), 'eyes': ('head', KB(0, EP, .08)), 'legA': ('root', KB(.055, .285, 0)), 'legB': ('root', KB(-.055, .285, 0))}, tex=int(os.environ.get('TEX', 1536)))
F.le = .004; H = xuong(F, KB(*SX), L1 * SC, L2 * SC, ab=AB, k=1.12)
_z = lambda P: np.full(len(P), 1.)
F.part('than', _z, mau(False), weights=nang, tris=1e9, cull=False, occl=False, ao=0, density=1.); F.part('mat', _z, mau(True), 'eyes', tris=1e9, cull=False, occl=False, ao=0, density=1.)
F.part('trong', _z, lambda P, n: (lambda v: over(mix(flat(P, '#8a2f3c'), '#5f1f2b', ss(v, .55, 1.)), '#f08a94', soft(np.hypot(P[:, 0] / (UM * SC * .60), (v - .02) / .50) - 1, .12)))((P[:, 1] / SC - .73) / .01), 'head', tris=1e9, cull=False, occl=False, ao=0, density=1.)
def ghep(path, k=.50):          # the dark of the mouth into its place; the light of the face evened, as for Ba and Mẹ
    d = bytearray(open(path, 'rb').read()); jl = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + jl]); o = 28 + jl; A = j['meshes'][0]['primitives'][0]['attributes']; g = lambda i: (j['accessors'][i], j['bufferViews'][j['accessors'][i]['bufferView']]); R_ = lambda i, dt, n: np.frombuffer(d, dt, g(i)[0]['count'] * n, o + g(i)[1]['byteOffset']).reshape(-1, n).copy()
    P = R_(A['POSITION'], '<f4', 3); N_ = R_(A['NORMAL'], 'i1', 4); J = R_(A['JOINTS_0'], 'u1', 4); W = R_(A['WEIGHTS_0'], 'u1', 4); nm = [j['nodes'][i]['name'] for i in j['skins'][0]['joints']]; n = N_[:, :3] / 127.; q = P[:, 2] > (XA - .02) * SC; Q = P[q] / SC; up = Q[:, 1] > .735; C = _LUU['P'][_LUU['up']]; R = np.stack([Q[:, 0], np.interp(Q[:, 0], C[:, 0], C[:, 1]), np.interp(Q[:, 0], C[:, 0], C[:, 2]) - .0010], 1); w = ha(R - [0, 1.2e-5, 0]) / (.9 * (YP - R[:, 1])) * ~up; b = np.round(np.clip(w, 0, 1) * 255)
    J[q] = [nm.index('head'), nm.index('mouth'), 0, 0]; W[q] = np.stack([255 - b, b, b * 0, b * 0], 1); P[q] = R * SC; n[q] = [0, .2, .98]; x, y, z = gb(P); me = (J[:, 0] == nm.index('eyes')) & (W[:, 0] > 200); n[me] = n[~me & ~q][cKDTree(P[~me & ~q]).query(P[me])[1]]; f = ss(z, .050, .080) * ss(y, .690, .705) * ss(-y, -.835, -.820) * ss(-np.abs(x), -.112, -.090) * ss(n[:, 2], -.1, .4) * k * ~q; n = n * (1 - f)[:, None] + np.array([0, .18, .98]) * f[:, None]; n /= np.linalg.norm(n, axis=1, keepdims=True); N_[:, :3] = np.round(n * 127)
    for i, a in ((A['POSITION'], P), (A['NORMAL'], N_), (A['JOINTS_0'], J), (A['WEIGHTS_0'], W)): s = o + g(i)[1]['byteOffset']; r = a.tobytes(); d[s:s + len(r)] = r
    a = j['accessors'][A['POSITION']]; a['min'], a['max'] = [float(v) for v in P.min(0)], [float(v) for v in P.max(0)]; js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4); r = bytes(d[o:]); open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(js) + len(r)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(r), 0x004E4942) + r)
if __name__ == '__main__': reset(); F.build(OUTF, webp_q=int(os.environ.get('WQ', 82))); ghep(OUTF)
