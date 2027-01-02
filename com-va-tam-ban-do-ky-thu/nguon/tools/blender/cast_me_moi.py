"""Mẹ of the stories from the user's own model (me.glb, 28/12/2026), her shape kept as it is:  bpy311 cast_me_moi.py -- DIR OUT.glb   (DIR holds han.npz, kit.npz, mau.png, see cong-cu/)
Same way as cast_ba_moi.py. Lips closed in the model: cut along their line, the dark of the mouth behind. The pendant is a plain drop. Lengths are shares of her height; T = the place in the model as it came."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_a = sys.argv[sys.argv.index('--') + 1:]; DIR, OUTF = _a[0], _a[1]; sys.argv = sys.argv[:1]
from moi_chung import *; from moi_chung import _poly_sdf, _z
M_ = Mau(DIR); W0, TW, NV, CV = M_.W0, M_.TW, M_.NV, M_.CV; x, y, z = W0.T; ax = np.abs(x)
AB = env('AB', 50.); S0 = np.array([.100, .724, -.018]); L1, L2 = .140, .112; LT_ = L1 + L2
TOCV = M_.min_dinh(((CV[:, 0] < 37) & (CV[:, 2] > -7) & (y > .66) & ~((np.abs(x) < .058) & (y > .80) & (y < .905) & (z > .03))).astype(float), y > .60, 2) > .5; DUOI_ = TOCV & (y < .860) & (z < -.045)          # hair; the tail
M_.ha_tay(S0, AB, than=(ax < .150) & ((ax < .076) | (y < .645) | (y > .800)) | DUOI_, tay=.150, lan=(.080, .145), y=(.65, .70)); PW = M_.PW
M_.nguon(); Q0, QL = M_.Q0, M_.QL; x, y, z = Q0.T; ax = np.abs(x); med = M_.med
# ───────── even colours
_o = (np.abs(ax - .031) < .024) & (y > .862) & (y < .903) & (z > .03); DAM = (QL[:, 0] > 58) & (QL[:, 1] > 6) & (QL[:, 2] > 9) & ~_o & ~((ax < .031) & (y > .808) & (y < .830) & (z > .05)); chuoi = (y > .708) & (y < .772) & (ax < .045) & (z > 0)
LDA = M_.deu(DAM & ~chuoi & ((y > .69) & (z > -.03) | (ax > .25)), 110); LCO = M_.deu(DAM & (y > .705) & (y < .775) & (ax < .05) & (QL[:, 1] > 8) & (QL[:, 0] < 82), 160); LAO = M_.deu((QL[:, 2] < -12) & (y > .44) & (y < .80), 50); LTO = M_.deu((QL[:, 0] < 40) & (y > .90) & (z > -.05), 90)[:, :1]; LCH = M_.deu((y < .322) & (y > .06) & (QL[:, 0] > 55) & (QL[:, 1] > 6), 60)
R_da = med(DAM & (z > .05) & (y > .90)); R_ao = med((y > .55) & (y < .66) & (QL[:, 2] < -14)); R_gau = med((ax > .208) & (ax < .232) & (QL[:, 2] < -3)); R_so = med((y > .38) & (y < .43) & (z > .02)); R_ch = med((y > .1) & (y < .3)); R_tay = med((ax > .26) & (ax < .31)); M_.NEN = np.c_[LDA, LAO, LTO, LCO, LCH]; print('REF', *[np.round(q, 1) for q in (R_da, R_ao, R_gau, R_so, R_ch, R_tay)], 'tail', DUOI_.sum())
D_DA, D_AO, D_GAU, D_SO, D_TRONG, D_GIAY = [hlab(h) for h in ('#ffd8c0', '#7ea3d3', '#c9d9ee', '#f9eeda', '#fffaf2', '#4a4350')]
GAU = [.3629, .3645, .3661, .3677, .3676, .3657, .3637, .3596, .3556, .3550, .3559, .3582, .3629]; NUT = [(.0327, .7110), (.0363, .6754), (.0263, .6364), (-.0014, .5988), (-.0005, .5616), (-.0014, .5235)]
TREN = [(.0178, .8708), (.0188, .8752), (.0215, .8802), (.0265, .8837), (.0325, .8849), (.0385, .8838), (.0435, .8806), (.0478, .8768)]; DUOI = [(.0455, .8752), (.0415, .8727), (.0365, .8705), (.0310, .8696), (.0250, .8701), (.0200, .8712)]
MAT = np.array(cg(TREN) + cg(DUOI)); MI = [[(.0452, .8784), (.0490, .8783), (.0526, .8794)], [(.0436, .8804), (.0472, .8812), (.0508, .8829)]]
def mat_o(x, y): a = np.abs(x); return np.minimum(_poly_sdf(np.stack([a, y], 1), MAT), np.minimum(*[seg2(a, y, q, .0010, .0004) for q in MI]))
MAY = np.array(cg([(.0148, .8962), (.0180, .8996), (.0260, .9004), (.0360, .9005), (.0440, .8991), (.0500, .8953), (.0545, .8896)]) + cg([(.0532, .8895), (.0470, .8926), (.0400, .8939), (.0300, .8941), (.0205, .8937), (.0160, .8940)]))
UM = .0285; ip = lambda *v: (lambda x: np.interp(np.abs(x), [0, .005, .009, .014, .018, .024, .0285], v)); yB = ip(.8198, .8199, .8201, .8206, .8213, .8232, .8252); yU = ip(.8257, .8262, .8260, .8257, .8255, .8256, .8258); yL = ip(.8137, .8138, .8143, .8157, .8180, .8217, .8248)
def mau(mo):
    def f(P, n):
        lab, q, nen = M_.tim(P, n); x, y, z = q.T; ax = np.abs(x); N_ = len(q); L, a, b = lab.T; rt = np.hypot(y - .721, z + .018); one = lambda m: m.astype(float); tay = ax > .150
        # what each spot is made of
        gau = (ax > .1985) & (ax < .2418) & (rt > .0275) & (y > .66); xanh = ss(-b - .45 * np.maximum(a, 0), 5.5, 9.5) * (y > .42) * (y < .815) * (ax < .206) * ~((y > .69) & (L < 34) & (b > -8)); xanh = np.where((ax > .110) & (ax < .1985) & (y > .60) & (z < .06), 1., xanh); xanh = np.where(gau, 0, xanh); xanh = np.where((z > .03) & (np.min([np.hypot(x - X, y - Y) for X, Y in NUT], 0) < .0085), 1., xanh)
        toc = ss(-L, -42, -36) * (b > -9) * (y > .66) * ~tay * ~((ax < .058) & (y > .80) & (y < .905) & (z > .03)); toc = np.maximum(toc, one((y < .86) & (y > .66) & (ax < .090) & (z < -.050) & (b > -9) & (xanh < .5))); toc = np.maximum(toc, ss(-L, -52, -44) * (y > .90) * (a < 9))
        zh = np.interp(y, [.8157, .842, .860, .884], [-.033, -.0205, -.016, -.0135]); v = (y > .8157) & (y < .884) & (ax > .040) & (z < .0175); tai = ((z - .0010) / .0158) ** 2 + ((y - .8605) / .0226) ** 2 < 1; toc = np.where(v, np.where(z < zh, 1., np.where(tai, 0., toc)), toc); toi = (toc > .5) & (y < .81) & (z > -.045); toc = np.where((y < .8157) & (z > -.045), 0, toc); xanh = np.where(toi & (y > .69), 1., xanh)
        hem = np.interp(np.degrees(np.arctan2(z, ax - .052)), np.arange(-180, 181, 30), GAU)
        so = ss(y - hem, -.0004, .0006) * (y < .545) * np.where(y < .40, 1., ss(13 - a - .30 * np.maximum(b - 8, 0), 6, 9)) * (1 - xanh) * ~tay; trong = ss(L, 66, 72) * ss(5.5 - np.hypot(a, b), 0, 1.5) * (z > .02) * (y > .585) * (y < .722) * (ax < .050) * (1 - xanh)
        giay = ss(-L, -52, -45) * (y < .075); vang = ss(b, 13, 19) * (y < .034) * (z > .040) * ss(a * -1, -9, -6) * (L > 30)
        # skin
        nk = np.where((y > .765)[:, None], nen[:, :3], np.where((y > .60)[:, None], nen[:, 7:10], np.where((y < .36)[:, None], nen[:, 10:13], nen[:, :3]))); mt = (y > .765) & (z > .0); do = np.where(mt, .55, np.where(y < .36, .55, np.where(tay, .55, .30))); gan = ss(ax - .2418, .001, .012) * ss(np.abs(x - .3325), .012, .024); do = np.where(tay, do * gan, do); do = np.where(y < .37, do * ss(hem - y, .003, .030), do); s_ = nk + np.clip(lab - nk, [-10, -4, -5], [6, 4, 5]) * do[:, None]; ref = np.where(tay[:, None], R_tay, np.where((y < .36)[:, None], R_ch, np.where((y > .765)[:, None], R_da, R_da + [-3, 1, 1])))
        c = rgb(doi(s_, ref, D_DA, .44, .45, .18))
        # clothes
        v = xanh > .5; la = lab.copy(); la[v] = np.where((b[v] > -9)[:, None], nen[v, 3:6], lab[v]); A = rgb(doi(la, R_ao, D_AO, .80, .55, .03)); c = c * (1 - xanh)[:, None] + A * xanh[:, None]; g = one(gau); c = c * (1 - g)[:, None] + rgb(doi(np.c_[np.maximum(L, 46), a, b], R_gau, D_GAU, .55, .4, 0)) * g[:, None]
        c = over(c, '#8fa5c8', soft(np.abs(ax - .2012) - .0008, .0007) * (rt > .027) * (y > .66) * .8); c = c * (1 - trong)[:, None] + rgb(doi(lab, np.array([90., 0, 1]), D_TRONG, .45, .3, .06)) * trong[:, None]; c = c * (1 - so)[:, None] + rgb(doi(lab, R_so, D_SO, .72, .5, .10)) * so[:, None]
        for i, (X, Y) in enumerate(NUT): r = np.hypot(x - X, y - Y); m = (z > .03) & (r < .008); c = over(c, '#c98f3c', soft(r - .0046, .0006) * m); c = over(c, '#f3c768', soft(r - .0037, .0006) * m); c = over(c, '#a9762f', soft(np.hypot(np.abs(x - X) - .0012, y - Y) - .0006, .0004) * m)
        r = np.hypot(x - .0025, y - .5085); c = over(over(c, '#cdbfa6', soft(r - .0052, .0006) * (z > .03)), '#fff8ea', soft(r - .0040, .0006) * (z > .03))
        c = c * (1 - giay)[:, None] + rgb(doi(np.minimum(lab, [42, 6, 6]), np.array([18., 0, 1.5]), D_GIAY, .75, .3, 0)) * giay[:, None]; c = c * (1 - vang)[:, None] + rgb(np.stack([80 + 12 * np.tanh((L - 58) / 18), 7 - .1 * (L - 58), 50 + 0 * L], 1)) * vang[:, None]
        # chain, pendant, watch
        co = (z > .0) & (y > .70) & (y < .79) & (xanh < .5); c = over(c, '#d8a645', soft(seg2(ax, y, [(0, .7272), (.0080, .7318), (.0180, .7410), (.0310, .7580), (.0400, .7720)], .00062), .0004) * co); d = np.minimum(np.hypot(x, y - .7200) - .0050, np.maximum(np.abs(x) - (.7288 - y) * .56, .7215 - y)); c = over(c, '#d39b36', soft(d - .0008, .0005) * co); c = over(c, '#ffd97a', soft(d + .0004, .0005) * co); c = over(c, '#fff6d8', soft(np.hypot(x + .0016, y - .7212) - .0011, .0004) * co)
        w = np.stack([x - .3325, z + .0190], 1); day = soft(np.abs(x - .3325) - .0098, .0006) * (y > .66); c = over(c, mix(flat(N_, '#fffaf1'), '#dcd8e2', ss(-n[:, 1], -.3, .8) * .5), day); hop = soft(np.sqrt((w[:, 0] / .0125) ** 2 + (w[:, 1] / .0088) ** 2) * .0100 - .0100, .0005) * (y > .728); c = over(c, '#cfd2e0', hop); c = over(c, '#8fb2d8', soft(np.sqrt((w[:, 0] / .0092) ** 2 + (w[:, 1] / .0060) ** 2) * .0075 - .0075, .0005) * (y > .728))
        # hair: strands of the picture, warm brown, a soft ring of light
        u = (np.minimum(L, 40) - nen[:, 6]) / 7.; H = mix(flat(N_, '#2f201e'), '#4d352d', ss(u, -1.1, .9)); H = mix(H, '#6f4f42', ss(u, .5, 2.0) * .7); H = mix(H, '#9a7058', np.exp(-((n[:, 1] - .50) / .20) ** 2) * (y > .80) * (.12 + .26 * ss(u, -.8, 1.4))); day_ = ss(-np.abs(y - (.8465 - .30 * (z + .062))), -.0085, -.0065) * (z < -.054) * (z > -.092) * ss(b * -1, -2.2, .5) * (L > 14); H = over(H, '#8a78a6', day_ * .9); c = c * (1 - toc)[:, None] + H * toc[:, None]
        m = (z > .03) & (y > .775) & (y < .93) & (ax < .075) & (toc < .5)
        if m.any():
            C, X, Y, Z = c[m], x[m], y[m], z[m]; aX = np.abs(X); K_ = len(X); gs = lambda px, py, rx, ry: np.exp(-(((aX - px) / rx) ** 2 + ((Y - py) / ry) ** 2)); C = over(C, '#ff9c98', gs(.0500, .8420, .0150, .0100) * .40); C = over(C, '#fff1e4', gs(0, .7990, .018, .008) * .30 + gs(0, .8480, .0045, .0060) * .35)
            C = over(C, mix(flat(K_, '#5b4038'), '#7a574a', ss(-aX, -.026, -.015) * .7), soft(_poly_sdf(np.stack([aX, Y], 1), MAY), .0010) * (.92 - .25 * ss(-aX, -.024, -.015)))
            lm = (Z > .05) & (aX < .034); tr = soft(np.maximum(np.maximum(Y - yU(X), yB(X) - Y), aX - UM), .0009) * lm; du = soft(np.maximum(np.maximum(yL(X) - Y, Y - yB(X)), aX - UM), .0011) * lm; C = over(C, '#dc8280', tr * .82); C = over(C, '#e29489', du * .80); C = over(C, '#f3b5a6', np.exp(-((aX / .0080) ** 2 + ((Y - .8168) / .0012) ** 2)) * .30 * lm); C = over(C, '#b04a55', soft(np.maximum(np.abs(Y - yB(X)) - .00042 - .0004 * ss(aX, .020, .027), aX - .0292), .0005) * .85 * lm)
            if mo:
                dm = _poly_sdf(np.stack([aX, Y], 1), MAT); E = mix(flat(K_, '#ffffff'), '#dcdde9', ss(Y, .8790, .8840)); dx, dy = aX - .0305, Y - .8775; rr = np.hypot(dx / .0086, dy / .0085); ir = soft((rr - 1) * .0085, .0005); I = mix(flat(K_, '#2a1916'), '#8a5333', ss(-dy, -.0015, .0065) * ss(-rr, -1., -.72)); I = over(I, '#1b1112', soft(np.hypot(dx, dy) - .0040, .0007)); E = E * (1 - ir)[:, None] + I * ir[:, None]
                E = over(E, '#ffffff', soft(np.hypot(X - np.sign(X) * .0305 + .0030, Y - .8808) - .0021, .0004)); E = over(E, '#ffffff', soft(np.hypot(X - np.sign(X) * .0305 - .0034, Y - .8735) - .0010, .0003) * .9); w_ = soft(dm, .0004); C = C * (1 - w_)[:, None] + E * w_[:, None]
                for s, r0, r1 in ((TREN, .0008, .0011), (TREN[2:8], .0014, .0013), (MI[0], .0008, .0002), (MI[1], .0007, .0002)): C = over(C, '#2c1b1c', soft(seg2(aX, Y, s, r0, r1), .0004))
                C = over(C, '#b0705f', soft(seg2(aX, Y, DUOI, .0003), .0004) * .7); C = over(C, '#d9987f', soft(seg2(aX, Y, [(.0215, .8850), (.0270, .8882), (.0340, .8889), (.0420, .8870)], .0004, .0003), .0005) * .75)
            else:
                C = over(C, '#3a2420', soft(seg2(aX, Y, [(.0185, .8752), (.0240, .8722), (.0315, .8710), (.0390, .8722), (.0465, .8762)], .0009, .0012), .0004))
                for a_, b_ in (((.0412, .8730), (.0450, .8712)), ((.0452, .8752), (.0496, .8742))): C = over(C, '#3a2420', soft(seg2(aX, Y, [a_, b_], .0008, .0003), .0004))
            c[m] = C
        return np.clip(c, 0, 1)
    return f
# ───────── weights
def trong_so():
    x, y, z = W0.T; ax = np.abs(x); W = {}; sk = CV[:, 1] > 6; one = (ax > .142) & (y > .60) & ~DUOI_; zero = ~one & ((ax < env('VAI', .070)) | (y < .660) | DUOI_); w = M_.dieu(one | zero, one); w = w * w * (3 - 2 * w) * .5 + w * .5; rt = np.hypot(y - .721, z + .018); cuff = (rt > .0285) & (ax > .19)
    tay_khop(M_, w, S0, W, (.108, .172), lambda a: np.where(cuff & (a < .245), 0, ss(a, .218, .268)), (.344, .364), None, (.394, .414), lambda a, z: (a < .4155) & (z > .0025), (-.0155, -.0095)); o = 1 - w
    xanh = (CV[:, 2] < -9) & ~TOCV; hd = np.maximum(ss(y, .772, .800), ss(z, .035, .060) * (y > .776)) * ~xanh; hd = np.where(TOCV, 1., hd); hd = np.where(DUOI_, .42 + .58 * ss(y, .700, .830), hd); W['head'] = o * hd; r = o * (1 - hd); ch = ss(-y, -.475, -.375) * ~(xanh & (y > .42)); sd = np.where(y < .345, (x > 0) * 1., ss(x, -.016, .016)); W['legA'] = r * ch * sd; W['legB'] = r * ch * (1 - sd); ng = ss(-y, -.580, -.490) * (1 - ch); ng = np.where(DUOI_, 0, ng); ch = np.where(DUOI_, 0, ch); W['root'] = r * ng; W['spine'] = r * (1 - ch - ng); return W
WW = trong_so(); YP = .8500; D0 = env('D0', .0125)
def ha(p): x, y, z = p.T; dy = np.maximum(yB(x) - y, 0); r = np.abs(x) / (UM + .70 * dy); return (y > .775) * D0 * np.maximum(0, 1 - np.minimum(r, 1) ** 2) ** 1.2 * (y < yB(x)) * ss(z, .050, .080) * np.exp(-(dy / .030) ** 4)
def vung(A): return np.where(A[:, 2] > .03, np.where((np.abs(A[:, 0]) < .036) & (A[:, 1] > .805) & (A[:, 1] < .832), .0046, np.where(mat_o(A[:, 0], A[:, 1]) < .008, .0056, 0)), 0)
SO = env('SO', 12000); _LUU = {}
def _me(self, p):
    if p['name'] == 'than':
        P, T = PW, TW; x, y, z = W0.T; ax = np.abs(x); P = min_toc(M_, np.arange(NV), P, TOCV & (z < .05), env('MUOT', 2)); dm = mat_o(x, y); P = min_vung(M_, None, P, T, ss(-np.abs(dm - .001), -.0050, -.0030) * (y > .8730) * (z > .03) * (y < .893), 40); w = np.full(NV, .34); w[y < .34] = .42; w[y < .075] = .16; w[TOCV] = .24; w[DUOI_] = .26; w[(ax > .20) & (ax < .33)] = .24; w[ax > .318] = .13; w[(ax > .193) & (ax < .247)] = .06; w[(y > .69) & (y < .81) & (z > 0) & (ax < .075) & ~TOCV] = .14; w[(ax < .055) & (y > .59) & (y < .72) & (z > .03)] = .16; w[(z > .02) & (y > .775) & (y < .95) & ~TOCV] = .11; w[(y > .86) & (y < .96) & (z > .02) & (CV[:, 0] > 36) & (CV[:, 0] < 66)] = .06; w[(z > .05) & (y > .806) & (y < .831) & (ax < .033)] = 0; w[(z > .03) & (mat_o(x, y) < .004) & (y < .90)] = .02; w[(ax > .072) & (y > .82) & (y < .89) & (z > -.04) & ~TOCV] = .13; w[(y > .343) & (y < .374)] = .05
        P, T = chia(*nhe(P, T, w, SO), vung); P, T, up, lo = cat_moi(P, T, yB, UM, .055, .014); _LUU.update(P=P, T=T, up=up, lo=lo); print('   cut lips', len(up), 'tris', len(T)); return dat_luoi('than', P, T)
    if p['name'] == 'mat': return manh_mat(_LUU['P'], _LUU['T'], lambda P: (mat_o(P[:, 0], P[:, 1]) < .0030) & (P[:, 2] > .03))
    return tam_toi(_LUU)
Fig._mesh = _me; mat_do(lambda c, n: ((c[:, 2] > .030) & (c[:, 1] > .782) | (c[:, 2] > 0) & (c[:, 1] > .704) & (c[:, 1] < .772) & (np.abs(c[:, 0]) < .046) & (M_.tim(c * SC, n)[0][:, 2] > 4)) & (c[:, 1] < .950) & (np.abs(c[:, 0]) < .075) & (n[:, 2] > .20) & ((c[:, 1] < .776) | (np.abs(c[:, 0]) < .055) & (c[:, 1] < .905) | (lambda L: (L[:, 0] > 50) & (L[:, 1] > 6))(M_.tim(c * SC, n)[0])), env('DAY', 3.4), ('trong',))
F = Fig('me', {'root': (None, (0, 0, 0)), 'spine': ('root', KB(0, .520, -.010)), 'head': ('spine', KB(0, .785, -.020)), 'mouth': ('head', KB(0, YP, .095)), 'eyes': ('head', KB(0, .8770, .030)), 'legA': ('root', KB(.050, .425, -.005)), 'legB': ('root', KB(-.050, .425, -.005))}, tex=env('TEX', 1536))
F.le = .004; H = xuong(F, KB(*S0), L1 * SC, L2 * SC, ab=AB, k=1.59)
F.part('than', _z, mau(False), weights=M_.nang(WW, ha, YP), **O_); F.part('mat', _z, mau(True), 'eyes', **O_)
F.part('trong', _z, mau_toi(UM, .42), 'head', **O_)
if __name__ == '__main__': reset(); F.build(OUTF, webp_q=env('WQ', 82)); ghep(OUTF, lambda x, y, z, nz: ss(z, .020, .055) * ss(y, .782, .798) * ss(-y, -.945, -.925) * ss(-np.abs(x), -.084, -.070) * ss(nz, -.1, .4), sau=toi_vao_cho(_LUU, ha, YP))
