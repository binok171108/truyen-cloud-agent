"""Ba of the stories from the user's own model (ba.glb, 28/12/2026), his shape kept as it is:  bpy311 cast_ba_moi.py -- DIR OUT.glb   (DIR holds han.npz, kit.npz, mau.png, see cong-cu/)
The arms are laid down from the T first; glasses are a piece of their own; the colours of the picture are laid in the clean light colours of the stories; print on the shirt: a star.
Lengths are shares of his height (1 = sole to hair); T = the place in the model as it came, arms out."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_a = sys.argv[sys.argv.index('--') + 1:]; DIR, OUTF = _a[0], _a[1]; sys.argv = sys.argv[:1]
from moi_chung import *; from moi_chung import _poly_sdf, _z
M_ = Mau(DIR); W0, TW, SDF, NV, ED, ADJ, CV, US, T0 = M_.W0, M_.TW, M_.SDF, M_.NV, M_.ED, M_.ADJ, M_.CV, M_.US, M_.T0
AB = env('AB', 50.); S0 = np.array([.112, .692, -.043]); LT_ = .268; L1 = L2 = LT_ / 2; _x = np.abs(W0[:, 0])
M_.ha_tay(S0, AB, than=(_x < .158) & ((_x < .080) | (W0[:, 1] < .585) | (W0[:, 1] > .765))); PW = M_.PW
# ───────── glasses apart
g = (W0[:, 1] > .825) & (W0[:, 1] < .90) & (W0[:, 2] > -.04) & (np.abs(W0[:, 0]) < .112) & (SDF < .0085); e = ED[g[ED].all(1)]; _, l = connected_components(sp.coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(NV, NV)), False); cy = np.bincount(l, W0[:, 1] * g) / np.maximum(1, np.bincount(l, g)); KINH = g & (cy[l] < .8825) & (np.bincount(l, g)[l] > 3)
for _ in range(2): KINH |= ((ADJ @ KINH.astype(float)) >= .6 * np.asarray(ADJ.sum(1)).ravel()) & (CV[:, 0] < 52) & (SDF < .02)
KT = cKDTree(W0[KINH])
# ───────── the picture, by place
M_.nguon(KINH); Q0, QL, QK, min_, tim, med = M_.Q0, M_.QL, M_.QK, M_.deu, M_.tim, M_.med
x, y, z = Q0.T; xam = (QL[:, 2] > 26) & (QL[:, 0] > 45); AO = (y > .40) & (y < .76) & (np.abs(x) < .212) & (QL[:, 2] > 34); in_ = (np.abs(x) < .100) & (y > .525) & (y < .690) & (z > 0); toi = in_ & (QL[:, 2] < 30); _d = cKDTree(Q0[toi]).query(Q0, distance_upper_bound=.006)[0]; LAO = min_(AO & ~(in_ & (_d < .0045)), 60)
DAM = (y > .745) & ~QK & (QL[:, 0] > 56) & (QL[:, 1] > 6) & (KT.query(Q0)[0] > .0035); LDA = min_(DAM & (z > .0) | (np.abs(x) > .215) & (QL[:, 0] > 54) & (QL[:, 1] > 6) & (np.abs(x - .3585) > .024), 110)
_dk = cKDTree(Q0[(QL[:, 0] < 46) & (np.abs(x) > .06) & (np.abs(x) < .112) & (y > .858) & (y < .886) & (z > -.036) | QK]).query(Q0)[0]; LKH = min_((y > .84) & (np.abs(x) < .096) & (_dk > .0045), 30)          # what lies under the temples of the glasses
_m = W0[:, 1] < .10; _b = M_.min_dinh(np.where(_m, CV[:, 2], -3.), _m, 6)
TOCQ = (y > .93) & (QL[:, 0] < 30); M_.NEN = np.c_[LAO, LDA, min_(TOCQ, 120)[:, :1], LKH, _b]          # even shirt, even skin, even hair
R_da = med(DAM & (z > .05) & (y > .90)); R_ao = med(AO & (z > .02)); R_quan = med((y > .12) & (y < .36)); R_giay = med((y < .05) & (y > .025)); R_tay = med((np.abs(x) > .22) & (np.abs(x) < .33) & (QL[:, 0] > 50)); print('REF', *[np.round(q, 1) for q in (R_da, R_ao, R_quan, R_giay, R_tay)], 'glasses', KINH.sum())
# ───────── colours of the stories
D_DA, D_AO, D_QUAN, D_GIAY, D_DH = [hlab(h) for h in ('#ffd3b6', '#f5c65a', '#434766', '#4b4653', '#3d3a47')]
TREN = [(.0205, .8606), (.0226, .8652), (.0266, .8690), (.0318, .8708), (.0372, .8709), (.0440, .8696), (.0496, .8668), (.0538, .8638)]; DUOI = [(.0515, .8643), (.0478, .8630), (.0430, .8617), (.0360, .8609), (.0270, .8608)]
MAT = np.array(cg(TREN) + cg(DUOI)); mat_o = lambda x, y: _poly_sdf(np.stack([np.abs(x), y], 1), MAT)
MAY = np.array(cg([(.0156, .8850), (.0168, .8882), (.0212, .8914), (.0300, .8939), (.0380, .8949), (.0455, .8951), (.0508, .8936), (.0565, .8893), (.0632, .8838)]) + cg([(.0626, .8826), (.0580, .8829), (.0500, .8836), (.0400, .8842), (.0300, .8837), (.0222, .8825), (.0176, .8819), (.0158, .8832)]))
UM = .0382; ip = lambda *v: (lambda x: np.interp(np.abs(x), [0, .009, .018, .025, .032, .0382], v)); yU = ip(.8056, .8059, .8066, .8073, .8079, .8086); yT = ip(.7960, .7966, .7980, .8003, .8050, .8086); yL = ip(.7930, .7934, .7948, .7976, .8030, .8080); yB = ip(.7955, .7957, .7967, .7995, .8053, .8080)
GAU = [.1943, .1966, .1992, .2018, .2038, .2053, .2057, .2057, .2051, .2025, .2000, .1960, .1943]; SAO = np.array(star(.0300, .0135)); SAO = SAO @ np.array([[1, 0], [0, 1]]) + [0, .6120]
def mau(mo):
    def f(P, n):
        lab, q, nen = tim(P, n); x, y, z = q.T; ax = np.abs(x); N_ = len(q); c = np.zeros((N_, 3)); dau = (y > .735) & (ax < .125); 
        # shirt
        near = in_box = ss(-ax, -.104, -.094) * ss(y, .520, .530) * ss(-y, -.692, -.680) * (z > -.01); m = near > 0
        if m.any(): lab[m] = lab[m] * (1 - near[m])[:, None] + nen[m, :3] * near[m][:, None]
        sh = (y > .395) & (y < .757) & (ax < .222); b = ss(lab[:, 2] - 3 * lab[:, 1], 2, 14) * sh; b = np.maximum(b, near); b = np.where((y > .44) & (y < .685) & (ax < .150), 1., b)
        g_ = np.interp(z, [-.120, .078], [.4156, .4074]); g1 = (y < .4215) & (y > .390) & (ax < .150); b = np.where(g1, soft(g_ - y, .0005), b); v = g1 & (b > .5) & (lab[:, 2] - 3 * lab[:, 1] < 20); lab[v] = nen[v, :3] - [4, 0, 0]; v = g1 & (b < .5) & (lab[:, 2] > 3); lab[v] = R_quan
        r_ = np.hypot(z + .043, y - .689); hem = np.interp(np.degrees(np.arctan2(z + .043, y - .689)), np.arange(-180, 181, 30), GAU) + .0004; tn = (ax > .150) & (y > .60); b = np.where(tn, soft(ax - hem, .0006) * np.where(ax > .176, ss(r_, .0385, .0415), 1.), b); v = tn & (b > .5) & (lab[:, 2] - 3 * lab[:, 1] < 14); lab[v] = nen[v, :3] - [6, 0, 0]
        tx = tn & (b < .5); lab_t = lab.copy(); lab_t[tx] = nen[tx, 3:6] + np.clip(lab[tx] - nen[tx, 3:6], [-10, -4, -6], [5, 3, 5]) * (.45 * ss(np.abs(x[tx] - .3585), .016, .030) * ss(ax[tx] - hem[tx], .002, .012))[:, None]
        A = rgb(doi(lab, R_ao, D_AO, .62, .40, .10))
        s = soft(_poly_sdf(np.stack([x, y], 1), SAO) - .0022, .0007) * (z > 0); a_ = soft(np.maximum(np.abs(y - (.5730 + 5.2 * x * x)) - .0021 * np.sqrt(np.maximum(1 - (x / .0335) ** 2, 0)), np.abs(x) - .0335), .0007) * (z > 0); A = over(A, '#c98f35', soft(np.abs(ax - hem + .0092) - .0004, .0005) * tn * .55); A = over(A, '#474b80', np.maximum(s, a_) * .95)
        # trousers, shoes, arms, watch
        gy = np.where(y < .043, 1., ss(nen[:, 10], -1.95, -1.55) * ss(-y, -.074, -.071)); Qn = rgb(doi(lab, R_quan, D_QUAN, .85, .5, .05)); G = rgb(doi(lab, R_giay, D_GIAY, .8, .4, .05)); G = over(G, '#fff4e4', soft(np.abs(y - .0232) - .0016, .0006) * (ss(np.abs(n[:, 1]), .97, .80)))
        T_ = rgb(doi(lab_t, R_tay, D_DA, .34, .42, .20)); dh = soft(np.where(y > .704, np.minimum(np.abs(x - .3585) - .0108, np.hypot(x - .3565, z + .0475) - .0178), np.abs(x - .3585) - .0108), .0007); mk = ss(.0118 - np.hypot(x - .3565, z + .0475), -.0008, .0008) * (y > .712); DH = rgb(doi(np.minimum(lab, [40, 5, 5]), np.array([22., 0, 2]), D_DH, .8, .3, 0)); DH = over(DH, '#fff3dc', mk); v = np.stack([x - .3565, z + .0475], 1); r = np.hypot(*v.T); DH = over(DH, '#3d3a47', soft(np.minimum(seg2(v[:, 0], v[:, 1], [(0, 0), (0, -.0078)], .0008), seg2(v[:, 0], v[:, 1], [(0, 0), (.0054, .0022)], .0009)), .0004) * mk)
        ngon = np.exp(-((lab[:, 0] - R_tay[0] + 16) / 8.) ** 2) * (ax > .43); T_ = over(T_, '#e59a80', ngon * .25); T_ = T_ * (1 - dh)[:, None] + DH * dh[:, None]
        tay = (ax > .185); c = A * b[:, None] + (1 - b)[:, None] * np.where(tay[:, None], T_, np.where((y > .60)[:, None], rgb(doi(lab, R_da, D_DA, .40, .45, .20)), Qn * (1 - gy)[:, None] + G * gy[:, None]))
        if dau.any():
            m = dau & (b < .5); L, X, Y, Z = lab[m], x[m], y[m], z[m]; aX = np.abs(X); nn_ = n[m]; fr = ss(Z, .015, .045) * ss(nn_[:, 2], -.15, .15); near_k = KT.query(q[m])[0]; hk = ss(aX, .066, .072) * ss(Y, .852, .858) * ss(-Y, -.892, -.886) * ss(Z, -.046, -.038) * ss(-aX, -.0955, -.0930); L = L * (1 - hk)[:, None] + nen[m, 7:10] * hk[:, None]; sm = nen[m, 3:6]; trc = (Z > .02) & (Y < .93) & (Y > .752) & (aX < .098); kx = trc[:, None] * 1.
            chi = np.clip(L - sm, [-9, -4, -5], [5, 4, 5]) * (.45 * ss(near_k, .004, .009) * ss(np.abs(Y - .874) - .0, .012, .018))[:, None]; S_ = L * (1 - kx) + (sm + chi) * kx; skin = rgb(doi(S_, R_da, D_DA, .42, .45, .20))
            # hair and the short sides
            zb = np.interp(Y, [.8017, .8233, .853, .880, .884, .900, .911, .930, .9417, .96], [-.0633, -.0523, -.0433, -.034, .0033, .010, .0213, .0167, .0193, .04]); tc = np.maximum(ss(zb - Z, -.0011, .0011) * ss(Y, .7985, .8045), ss(-L[:, 0], -50, -42) * (Y > .925)); yh = np.interp(aX, [0, .04, .055, .065, .072, .078], [.9575, .9578, .953, .946, .938, .930]); tr_ = (Z > .02) & (aX < .078); tc = np.where(tr_ & (Y > .92) & (Z > zb), ss(Y - yh, -.0007, .0007), np.where(tr_ & (Y > yh), 1., tc)); tai = (aX > .0925) & (Z > -.060) & (Y < .890); tc = tc * ~tai
            u = ss(L[:, 0], 15, 47); h = mix(flat(len(L), '#33272a'), '#8f6c60', u); hp = L[:, 0] - nen[m, 6]; h = np.clip(h * (1 + np.clip(hp, -6, 9)[:, None] * .022 * (1 - u)[:, None]), 0, 1); ring = np.exp(-((nn_[:, 1] - .62) / .17) ** 2) * (Y > .945) * (1 - u); h = mix(h, '#7a5a4e', ring * (.30 + .20 * ss(hp, -2, 5))); C = skin * (1 - tc)[:, None] + h * tc[:, None]
            gs = lambda px, py, rx, ry: np.exp(-(((aX - px) / rx) ** 2 + ((Y - py) / ry) ** 2)); C = over(C, '#ff9d95', gs(.0600, .8330, .0170, .0110) * .28 * trc); C = over(C, '#fff0e0', gs(0, .7705, .020, .009) * .30 * trc + gs(0, .8330, .0050, .0060) * .35 * trc)
            # brows
            C = over(C, mix(flat(len(X), '#3a2a2b'), '#5b4038', ss(Y, .886, .895) * .8), soft(_poly_sdf(np.stack([aX, Y], 1), MAY) - .0006 - .0014 * ss(-nn_[:, 2], -.75, -.35), .0007) * (Z > .035))
            # mouth
            mz = (Z > .055) & (aX < .044); i_ = np.maximum(np.maximum(Y - yU(X), yL(X) - Y), aX - UM); C = over(C, '#dd9180', soft(np.maximum(np.abs(Y - (yL(X) - .0026)) - .0018, aX - .028), .0016) * .42 * mz); C = over(C, '#e39a88', soft(np.maximum(np.abs(Y - (yU(X) + .0024)) - .0016, aX - .032), .0014) * .40 * mz)
            hoc = soft(i_, .0005) * mz; M = mix(flat(len(X), '#5c212c'), '#86404a', ss(yB(X) - Y, .0004, .0022)); rg = soft(np.maximum(yT(X) + .0006 - Y, aX - .0318), .0004); R = mix(flat(len(X), '#fffaf3'), '#efe0d8', ss(aX, .016, .031) * .8 + ss(Y - yU(X), -.0022, 0) * .6)
            for a in (.0, .0098, .0182, .0252): R = over(R, '#dccbc4', soft(np.abs(aX - a) - .00022, .0003) * .55)
            M = M * (1 - rg)[:, None] + R * rg[:, None]; C = C * (1 - hoc)[:, None] + M * hoc[:, None]; C = over(C, '#8d4038', soft(np.maximum(np.abs(Y - yU(X)) - .00055, aX - .0392), .0005) * .85 * mz); C = over(C, '#a3524a', soft(np.maximum(np.abs(Y - yL(X)) - .00030 - .0004 * ss(aX, .024, .036), aX - .0385), .0005) * .55 * mz)
            # eyes: open on their own skin, closed below it
            dm = mat_o(X, Y)
            if mo:
                E = mix(flat(len(X), '#ffffff'), '#dfe0ea', ss(Y, .8655, .8695)); dx, dy = aX - .0352, Y - .8662; ir = soft((np.hypot(dx / .0089, dy / .0098) - 1) * .009, .0005); I = mix(flat(len(X), '#2b1a18'), '#8a5333', ss(-dy, -.0010, .0052) * ss(np.hypot(dx / .0089, dy / .0098), 1.0, .72)); I = over(I, '#1d1213', soft(np.hypot(dx, dy) - .0040, .0007)); E = E * (1 - ir)[:, None] + I * ir[:, None]
                E = over(E, '#ffffff', soft(np.hypot(X - np.sign(X) * .0352 + .0030, Y - .8683) - .0017, .0004)); E = over(E, '#ffffff', soft(np.hypot(X - np.sign(X) * .0352 - .0034, Y - .8634) - .0008, .0003) * .9); w = soft(dm, .0004) * (Z > .03); C = C * (1 - w)[:, None] + E * w[:, None]
                C = over(C, '#2c1b1c', soft(seg2(aX, Y, TREN, .0009, .0011), .0004) * (Z > .03)); C = over(C, '#2c1b1c', soft(seg2(aX, Y, TREN[2:7], .0014, .0013), .0004) * (Z > .03)); C = over(C, '#a86a58', soft(seg2(aX, Y, DUOI, .0003, .0003), .0004) * .7 * (Z > .03)); C = over(C, '#d99a80', soft(seg2(aX, Y, [(.0250, .8712), (.0320, .8738), (.0400, .8738), (.0480, .8712)], .0004, .0003), .0005) * .7 * (Z > .03))
            else: C = over(C, '#3a2420', soft(seg2(aX, Y, [(.0212, .8640), (.0280, .8616), (.0362, .8607), (.0445, .8617), (.0530, .8646)], .0009, .0011), .0004) * (Z > .03))
            c[m] = c[m] * b[m][:, None] + C * (1 - b[m])[:, None]
        return np.clip(c, 0, 1)
    return f
def mau_kinh(P, n): return mix(flat(len(P), '#33272d'), '#6a545a', ss(n[:, 1], .45, .95) * .7)
# ───────── weights
def trong_so():
    x, y, z = W0.T; ax = np.abs(x); W = {}; o = np.ones(NV); vai = (y > .60) & (y < .765)
    one = (ax > .152) & (y > .55); zero = ~one & ((ax < env('VAI', .078)) | (y < .600)); w = M_.dieu(one | zero, one); w = w * w * (3 - 2 * w) * .5 + w * .5
    tay_khop(M_, w, S0, W, (.122, .187), (.201, .291), (.372, .392), None, (.428, .447), lambda ax, z: (ax < .437) & (z > -.0105), (-.0325, -.0265)); o = 1 - w
    skin = CV[:, 2] < 40; hd = np.maximum(ss(y, .740, .768), ss(z, .012, .040) * (y > .742)) * ((y > .77) | skin); W['head'] = o * hd; o = o * (1 - hd); ch = ss(-y, -.430, -.340); sd = ss(x, -.018, .018); sd = np.where(y < .335, (x > 0) * 1., sd); W['legA'] = o * ch * sd; W['legB'] = o * ch * (1 - sd); ng = ss(-y, -.500, -.415) * (1 - ch); W['root'] = o * ng; W['spine'] = o * (1 - ch - ng); return W
WW = trong_so()
YP = .8380; D0 = env('D0', .0125)
def ha(p): x, y, z = p.T; dy = np.maximum(yB(x) - y, 0); r = np.abs(x) / (UM + .62 * dy); return (y > .74) * D0 * np.maximum(0, 1 - np.minimum(r, 1) ** 2) ** 1.1 * (y < yB(x)) * ss(z, .045, .075) * np.exp(-(dy / .036) ** 4)
def vung(A): mi = (np.abs(A[:, 0]) < .043) & (A[:, 1] > .785) & (A[:, 1] < .811); return np.where(A[:, 2] > .03, np.where(mi, .0046, np.where((mat_o(A[:, 0], A[:, 1]) < .006) & (A[:, 1] < .8815), .0052, 0)), 0)
def cau(P, T):          # the bridge and the nose side of the rims, as round wire: in the model they had grown into the nose
    f = P[(P[:, 2] > .085) & (P[:, 1] > .835)]; X = np.c_[np.ones(len(f)), f[:, 0] ** 2, f[:, 1] - .86]; h = np.linalg.lstsq(X, f[:, 2], rcond=None)[0]; zf = lambda x, y: h[0] + h[1] * x * x + h[2] * (y - .86); r = .00145; O, F_ = [P], [T]; n0 = len(P); print('   rim plane', h.round(4))
    def ong(q, r):
        nonlocal n0; c = np.array(curve([tuple(v) for v in q], 4)); t = np.gradient(c, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; u = np.cross(t, [.1, .2, 1.]) if abs(t[:, 2]).max() < .5 else np.cross(t, [0, 1., 0]); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(t, u); m = len(c); w = np.arange(6) * math.pi / 3; R = (c[:, None] + r * (np.cos(w)[None, :, None] * u[:, None] + np.sin(w)[None, :, None] * v[:, None])).reshape(-1, 3); k = [(i * 6 + a, i * 6 + (a + 1) % 6, i * 6 + 6 + (a + 1) % 6, i * 6 + 6 + a) for i in range(m - 1) for a in range(6)]; t3 = np.array([g_ for a, b, c_, d in k for g_ in ((a, b, c_), (a, c_, d))]); n_ = vn(R, t3); t3 = t3 if ((R - np.repeat(c, 6, 0)) * n_).sum() > 0 else t3[:, ::-1]; O.append(R); F_.append(t3 + n0); n0 += len(R)
    for s_ in (1, -1): f = np.array([(.0820, .8767, .024), (.0834, .8785, .011), (.0846, .8802, .002), (.0856, .8798, -.010), (.0866, .8778, -.022), (.0872, .8752, -.033)]) * [s_, 1, 1]; ong(f, .0021)
    for pts in ([(s * a, b) for a, b in VONG] for s in (1, -1)), ([(-.0118, .8706), (-.0060, .8733), (0, .8741), (.0060, .8733), (.0118, .8706)],):
        for q in pts:
            ong([(a, b, zf(a, b)) for a, b in q], r)
    return np.concatenate(O), np.concatenate(F_)
VONG = [(.0240, .8806), (.0195, .8790), (.0150, .8762), (.0120, .8712), (.0106, .8650), (.0104, .8585), (.0117, .8520), (.0148, .8462), (.0190, .8415), (.0235, .8383)]
SO = env('SO', 11800); _LUU = {}
def _me(self, p):
    if p['name'] == 'kinh': v = W0[TW]; hut = ((np.abs(v[..., 0]) < .0172) & (v[..., 1] > .842) & (v[..., 1] < .8792)).any(1); u, P, T = gon(PW, TW[KINH[TW].all(1) & ~hut]); P, T = cau(P, T); print('   glasses', len(T)); return dat_luoi('kinh', P, T)
    if p['name'] == 'than':
        u, P, T = gon(PW, TW[~KINH[TW].any(1)]); T, k = va(P, T); u, P = u[k], P[k]; x, y, z = W0[u].T; C = CV[u]; ax = np.abs(x); toc = (y > .925) & (C[:, 0] < 34); P = min_toc(M_, u, P, toc, env('MUOT', 5)); P = min_vung(M_, u, P, T, ss(-np.abs(ax - .0125), -.0125, -.0080) * ss(-np.abs(y - .858), -.0190, -.0140) * (z > .070), 60)
        w = np.full(len(u), .32); w[y < .40] = .50; w[(y < .075)] = .30; w[toc] = .20; w[(ax > .10) & (ax < .20) & (y > .6)] = .16; w[(ax > .20) & (ax < .30)] = .22; w[ax > .33] = .13; w[(ax > .172) & (ax < .220)] = .0; w[(x > .338) & (x < .378)] = .06; w[(z > .02) & (y > .745) & (y < .93)] = .10; w[(z > .05) & (y > .782) & (y < .813) & (ax < .043)] = .0; w[(z > .04) & (y > .855) & (y < .8965) & (ax < .066) & (ax > .013)] = .02; w[(ax > .085) & (y > .80) & (y < .89) & (z > -.06)] = .14
        P, T = chia(*nhe(P, T, w, SO), vung); P, T, up, lo = cat_moi(P, T, yB, UM, .055, .007); _LUU.update(P=P, T=T, up=up, lo=lo); print('   cut', len(up)); print('   tris', len(T)); return dat_luoi('than', P, T)
    if p['name'] == 'trong': return tam_toi(_LUU, True)
    return manh_mat(_LUU['P'], _LUU['T'], lambda P: (mat_o(P[:, 0], P[:, 1]) < .0030) & (P[:, 2] > .03) & (P[:, 1] < .8800))
Fig._mesh = _me; mat_do(lambda c, n: (c[:, 2] > .030) & (c[:, 1] > .758) & (c[:, 1] < .950) & (np.abs(c[:, 0]) < .082) & ((c[:, 2] > .055) & (np.abs(c[:, 0]) < .042) & (np.abs(c[:, 1] - yB(c[:, 0])) < .0075) | (n[:, 2] > np.where((np.abs(np.abs(c[:, 0]) - .039) < .028) & (np.abs(c[:, 1] - .889) < .0085), -.1, .20))) & ((M_.tim(c * SC, n)[0][:, 0] > 40) | (c[:, 1] < .90)), env('DAY', 3.6), ('kinh',))
F = Fig('ba', {'root': (None, (0, 0, 0)), 'spine': ('root', KB(0, .425, -.015)), 'head': ('spine', KB(0, .752, -.015)), 'mouth': ('head', KB(0, YP, .095)), 'eyes': ('head', KB(0, .8660, .030)), 'legA': ('root', KB(.056, .390, -.022)), 'legB': ('root', KB(-.056, .390, -.022))}, tex=env('TEX', 1536))
F.le = .004; H = xuong(F, KB(*S0), L1 * SC, L2 * SC, ab=AB, k=1.56)
F.part('than', _z, mau(False), weights=M_.nang(WW, ha, YP), **O_); F.part('kinh', _z, mau_kinh, 'head', **{**O_, 'density': .55}); F.part('mat', _z, mau(True), 'eyes', **O_); F.part('trong', _z, mau_toi(UM), 'head', **O_)
if __name__ == '__main__': reset(); F.build(OUTF, webp_q=env('WQ', 82)); ghep(OUTF, lambda x, y, z, nz: ss(z, .020, .055) * ss(y, .752, .770) * ss(-y, -.955, -.935) * ss(-np.abs(x), -.096, -.078) * ss(nz, -.1, .4), sau=toi_vao_cho(_LUU, ha, YP))
