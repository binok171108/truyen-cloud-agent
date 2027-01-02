"""taykhop: arms with a real elbow, a wrist, four fingers and a thumb, for any figure of figlib. Moved by shared/tay.js.
  H = xuong(F, S, L1, L2, ab, k, ...)      adds the joints: armA (shoulder, the kit's own) > tayA (upper arm) > khA (elbow) > baA (hand) > ngA (index finger), cuA (the other three); the same with B
  canhtay(F, H, skin, r=(top, elbow, wrist))   the bare arm and hand in one skin       vong(F, H, side, ...)  a band round the wrist
The arm is built straight, `ab` degrees out from the body, thumb to the front, palm to the body: tay.js reads the lengths from the joints and expects exactly this."""
from figlib import *

class Tay:
    def __init__(self, S, L1, L2, ab, k, bu, ngan):
        self.S0, self.L1, self.L2, self.ab, self.k, self.bu, self.ngan = np.array(S, float), L1, L2, math.radians(ab), k, bu, ngan
    def ben(self, s):
        """frame of one side: shoulder, along the arm, to the thumb, out of the palm"""
        S = self.S0 * np.array([s, 1, 1]); u = np.array([s * math.sin(self.ab), -math.cos(self.ab), 0]); return S, u, np.array([0, 0, 1.]), np.array([-s * math.cos(self.ab), -math.sin(self.ab), 0])
    KN = [(.0178, .0084), (.0188, .0029), (.0184, -.0027), (.0168, -.0080)]; LEN = [.0150, .0166, .0156, .0120]
    def ngon(self, s):
        """capsules of the hand: [index, middle, ring, little], thumb, palm"""
        S, u, t, p = self.ben(s); W = S + u * (self.L1 + self.L2); k, b = self.k, self.bu; at = lambda a, c, d: W + (u * a + t * c + p * d) * k
        F_ = []
        for (a, c), l in zip(self.KN, self.LEN):
            l = l * self.ngan; F_.append([(at(a, c, 0), at(a + l * .55, c * 1.09, .0006), .0039 * k * b, .0037 * k * b), (at(a + l * .55, c * 1.09, .0006), at(a + l, c * 1.13, .0026), .0037 * k * b, .0031 * k * b)])
        T = [(at(.0040, .0062, .0014), at(.0112, .0142, .0034), .0052 * k * b, .0046 * k * b), (at(.0112, .0142, .0034), at(.0112 + .0082 * self.ngan, .0176, .0044), .0046 * k * b, .0037 * k * b)]
        P_ = [(at(.0010, c * .62, 0), at(a, c, 0), .0056 * k * min(b, 1.12), .0046 * k * b) for a, c in self.KN]; return F_, T, P_

def xuong(F, S, L1, L2, ab=24, k=1.0, bu=1.0, ngan=1.0):
    H = Tay(S, L1, L2, ab, k, bu, ngan)
    for s, b in ((1, 'A'), (-1, 'B')):
        S_, u, t, p = H.ben(s); W = S_ + u * (L1 + L2); kn = [W + (u * a + t * c) * k for a, c in H.KN]; T = lambda v: tuple(float(x) for x in v)
        F.J['arm' + b] = ('spine', T(S_)); F.J['tay' + b] = ('arm' + b, T(S_)); F.J['kh' + b] = ('tay' + b, T(S_ + u * L1)); F.J['ba' + b] = ('kh' + b, T(W)); F.J['ng' + b] = ('ba' + b, T(kn[0])); F.J['cu' + b] = ('ba' + b, T(kn[2]))
    F.bones = BONES + [n + b for b in 'AB' for n in ('tay', 'kh', 'ba', 'ng', 'cu')]; F.taykhop = H; return H

def _d(P, c): a, b, r0, r1 = c; ab = b - a; t = np.clip(((P - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(P - (a + t[:, None] * ab), axis=1) - (r0 + (r1 - r0) * t)

def canhtay(F, H, skin, r=(.0150, .0132, .0098), dau=.25, tay_ao=None, tris=2300, voxel=.0013, bend=.014):
    """dau: where the skin starts, as a share of the upper arm (inside the sleeve); tay_ao = (how far down, colour): the part a sleeve hides is painted like the sleeve"""
    k = H.k; L = H.L1 + H.L2
    for s, b in ((1, 'A'), (-1, 'B')):
        S, u, t, p = H.ben(s); at = lambda d, f=0., g=0.: S + u * d + t * f + p * g; FN, TH, PA = H.ngon(s); C = lambda c: cap(tuple(c[0]), tuple(c[1]), c[2], c[3])['sdf']
        arm = [C((at(H.L1 * dau), at(H.L1 * .92), r[0], r[1] * 1.03)), C((at(H.L1 * .92), at(H.L1 + H.L2 * .30, .0004), r[1] * 1.03, r[1] * 1.02)), C((at(H.L1 + H.L2 * .30, .0004), at(L - .0015), r[1] * 1.02, r[2]))]
        def f(P, arm=arm, FN=FN, TH=TH, PA=PA):
            a = arm[0](P)
            for g in arm[1:]: a = smin(a, g(P), .010)
            h = None
            for c in PA: h = _d(P, c) if h is None else smin(h, _d(P, c), .0055 * k)
            q = None
            for c in FN: d = np.minimum(_d(P, c[0]), _d(P, c[1])); q = d if q is None else smin(q, d, .0009 * k)      # fingers stay apart
            th = smin(_d(P, TH[0]), _d(P, TH[1]), .003 * k); h = smin(smin(h, q, .0030 * k), th, .0045 * k); return smin(a, h, .009 * k)
        def wt(P, FN=FN, TH=TH, S=S, u=u, b=b):
            x = (P - S) @ u; e = ss(x, H.L1 - bend, H.L1 + bend); w = ss(x, L - .0065, L + .0045); D = np.stack([np.minimum(_d(P, c[0]), _d(P, c[1])) for c in FN], 1); th = np.minimum(_d(P, TH[0]), _d(P, TH[1])) < D.min(1)
            g = ss(x - L, .0158 * k, .0215 * k) * ~th; i = D.argmin(1) == 0; return {'tay' + b: 1 - e, 'kh' + b: e - e * w, 'ba' + b: e * w * (1 - g), 'ng' + b: e * w * g * i, 'cu' + b: e * w * g * ~i}
        def col(P, n, FN=FN, S=S, u=u, p=p):
            c = np.asarray(colfn(skin)(P, n), float); x = (P - S) @ u; D = np.sort(np.stack([np.minimum(_d(P, c_[0]), _d(P, c_[1])) for c_ in FN], 1), 1); g = (1 - ss(D[:, 1] - D[:, 0], .0003 * k, .0022 * k)) * ss(x - L, .0150 * k, .0200 * k)
            c = over(c, '#d98d76', g * .62); c = over(c, '#f4a08c', ss(n @ p, .3, 1.) * ss(x, L - .002, L + .010) * .22)      # lines between the fingers, a warmer palm
            return over(c, tay_ao[1], soft(x - tay_ao[0], .0005)) if tay_ao else c
        Fig.part(F, 'canhtay' + b, f, col, 'arm' + b, voxel=voxel, tris=tris, weights=wt, cull=False, occl=False, ao=0, smooth=1, density=1.0)

def vong(F, H, s, at_, r, col, w=.0040, mat=None, voxel=.0012):
    """a band round the wrist, at_ metres above it; mat = colours of a watch face (on the back of the wrist)"""
    S, u, t, p = H.ben(s); c = S + u * (H.L1 + H.L2 - at_); b = 'kh' + 'AB'[s < 0]
    Fig.part(F, 'vong', field([cyl(tuple(c - u * w), tuple(c + u * w), r, r, n=18)]), col, b, tris=200, voxel=voxel, cull=False, occl=False)
    if mat:
        o = -p; q = c + o * r * .96
        def m(P, n): v = np.linalg.norm((P - q) - ((P - q) @ o)[:, None] * o, axis=1); return over(over(np.tile(hexrgb(mat[0]), (len(P), 1)), mat[1], soft(v - .0072, .0004)), '#fff6dc', soft(np.minimum(v - .0012, np.abs(v - .0056) - .0005), .0003) * .9)
        Fig.part(F, 'mat', field([cyl(tuple(q - o * .0010), tuple(q + o * .0036), .0098, .0092, n=20)]), m, b, tris=220, voxel=.0010, cull=False, occl=False)
