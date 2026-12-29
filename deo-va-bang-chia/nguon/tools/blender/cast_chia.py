"""Bốn bạn mới của truyện Bảng Chia:  bpy311 tools/blender/cast_chia.py -- OUTDIR ot,mo,mit,op[,goi]   (thiết kế riêng của Cốm's world)
Cùng một nhà với cast_ban.py: chung bộ sọ, thân, mắt, má hồng, tay chân; mỗi bạn thêm vài nét riêng và một món đồ. goi = gối mây của Mơ (đồ riêng, không xương)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cast_ban import *
ALL4 = ['ot', 'mo', 'mit', 'op']; NOW = args[1].split(',') if len(args) > 1 else ALL4

# ═════════ phần giúp việc thêm
def hit(f, o, d, far=.30):
    """điểm mặt ngoài của hình f trên tia từ o theo hướng d"""
    o, d = np.array(o, float), np.array(d, float); d /= np.linalg.norm(d); t = np.linspace(0, far, 1200); v = f(o + t[:, None] * d); k = np.nonzero(v < 0)[0]; return o + d * t[k[-1] if len(k) else 0]
def star2(x, y, R): a = np.arctan2(x, y); return np.hypot(x, y) - R * (.72 + .28 * np.cos(5 * a))          # sao năm cánh tròn đầu
def arms2(F, col, sh=(.054, .163, 0), el_=(.079, .137, .010), ha=(.0885, .113, .025), r=(.0185, .0165, .0190), hand=None, sleeve=None, cuff=None, tips=(), tipcol=None, tint=(.68, .54, .58), at=.74):
    """tay như arms() của cast_ban, thêm ngón / móng tròn và cổ tay áo: tips = [(điểm lệch từ bàn tay, r)]; sleeve = (màu, dài 0..1)"""
    hand = hand or col
    for s, b in ((1, 'armA'), (-1, 'armB')):
        a, e, h = M(s, sh), M(s, el_), M(s, ha); A_, E_, H_ = map(np.array, (a, e, h)); d = H_ - A_; L = np.linalg.norm(d); d = d / L
        T_ = [(cap(tuple(H_ + np.array(M(s, p0))), tuple(H_ + np.array(M(s, p1))), r0, r1)) for p0, p1, r0, r1 in tips]
        def hc(P, n, A_=A_, d=d, L=L, T_=T_):
            w = ss((P - A_) @ d / L + .03 * nz3(P, 170, 3, 1), at - .04, at + .06)[:, None]; c = colfn(col)(P, n) * (1 - w) + colfn(hand)(P, n) * w
            if tipcol: c = over(c, tipcol, soft(np.min([t['sdf'](P) for t in T_], 0) - .0012, .0012) * ss((P - H_x(s, ha)) @ d, .004, .010))
            return c
        F.part('tay', field([cap(a, e, r[0], r[1]), cap(e, h, r[1], r[1] * .98), (ball(h, r[2]), .010), (ell((h[0] - s * .0125, h[1] + .0060, h[2] + .0125), .0085, .0095, .0085), .006)] + [(t, .005) for t in T_], k=.010, disp=fluff(.0005)), hc, b, tris=640, voxel=.0018, cull=False, occl=False, tint=tint)
        if sleeve:
            q = A_ + (H_ - A_) * sleeve[1] if sleeve[1] > .7 else A_ + (E_ - A_) * sleeve[1] * 1.4; dd = q - A_; dl = np.linalg.norm(dd); dd = dd / dl
            sc = lambda P, n, A_=A_, dd=dd, dl=dl: over(colfn(sleeve[0])(P, n), cuff, soft(dl - .0025 - (P - A_) @ dd, .0008)) if cuff else colfn(sleeve[0])(P, n)
            F.part('ongtay', field([cap(tuple(A_ - d * .004), tuple(E_), r[0] + .0062, r[1] + .0070)] + ([cap(tuple(E_), tuple(q), r[1] + .0070, r[1] + .0082)] if sleeve[1] > .7 else []), k=.01, clip=lambda P, A_=A_, dd=dd, dl=dl: (P - A_) @ dd - dl - .0045), sc, b, tris=460, cull=False, occl=False)
def H_x(s, ha): return np.array(M(s, ha))
def lids(ex, ey, ez, r, rx, ry):
    """mí trên ôm con mắt lồi, liền luôn với sọ (extra của skull): dày ở sát mắt, tan dần vào da phía sau"""
    out = []
    for s in (-1, 1):
        C = np.array([s * ex, ey, ez]); RR = np.array(r)
        def f(P, C=C): x, y, z = (P - C).T; d = (np.linalg.norm((P - C) / RR, axis=1) - 1) * RR.mean() - (-.0030 + .0064 * ss(y, -.004, .018) * ss(z, -.030, .004)); return smax(d, np.where(z > -.010, -e2(x, y, 0, 0, rx * 1.16, ry * 1.15), -1) * .9, .0025)
        out.append((sdf(f), .0015))
    return out
def neck(F, col, tint, r=.0300):
    """cổ nối thân với đầu: cúi hay ngẩng đều không hở khe"""
    F.part('coco', field([cap((0, .160, -.004), (0, .226, -.010), r + .003, r)]), col, 'spine', tris=170, voxel=.0024, cull=False, occl=False, tint=tint)
def onpts(c, P, S_, col, R=.0055, w=.0006):
    """sao dán trên mặt cong: S_ = [(điểm, pháp tuyến, cỡ, xoay)]"""
    for p, nn, k, a in S_:
        u = np.cross([0, 1, 0], nn); u /= np.linalg.norm(u); v = np.cross(nn, u); q = P - p; x, y = q @ u, q @ v; c = over(c, col, soft(star2(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), R * k), w) * (np.linalg.norm(q, axis=1) < R * 2.2))
    return c
def around(a, b, r, us, m, ph=0):
    """điểm rải quanh một ống tay / ống quần từ a tới b"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; d /= np.linalg.norm(d); e1 = np.cross(d, [0, 0, 1.]); e1 /= np.linalg.norm(e1); e3 = np.cross(d, e1); out = []
    for i, u in enumerate(us):
        for k in range(m): w = 2 * math.pi * (k + .5 * (i % 2)) / m + ph; nn = e1 * math.cos(w) + e3 * math.sin(w); out.append((a + (b - a) * u + nn * r, nn, (1, .74)[(i + k) % 2], (k * 1.3) % 1 - .5))
    return out
def smile(c, P, y, w, up, col, t=.0014, fr=.02):
    """nét cười dài, vuốt nhọn hai đầu"""
    x, yy = P[:, 0], P[:, 1]
    for s in (-1, 1): c = over(c, col, soft(seg2(x, yy, [(0, y), (s * w * .45, y + up * .16), (s * w * .82, y + up * .62), (s * w, y + up)], t, t * .55), .0005) * (P[:, 2] > fr))
    return c

# ═════════ Ớt: tắc kè hoa nhí tinh nghịch, mắt lồi, đuôi cuộn, nơ đỏ san hô
def ot():
    J = rig(mouth=(0, .238, .110), eyes=(0, .303, .100)); F = fig('ot', J, reach=.27)
    G, G1, G2, Y, O_, PL, PL1 = '#93d169', '#58a45a', '#cdf09c', '#ffd965', '#ffae4e', '#fdf6c4', '#e6dc94'; skin = pelt(G, G1, G2, amt=.10); ex, ey, ez = .0510, .3050, .0620
    H = skull(cy=.284, r=(.102, .090, .096), cheek=(.090, .050, .068), chy=-.040, muz=(.050, .030, .032), my=-.046, mz=.080, amp=.0003, extra=[(ell((s * ex, ey, ez), .0420, .0425, .0405), .010) for s in (-1, 1)] + [(ell((0, .344, -.036), .064, .046, .056, (-22, 0, 0)), .034)] + lids(ex, ey, ez, (.0420, .0425, .0405), .0245, .0280))
    c0 = np.array([0, .288, -.005]); D = fib(64); sp = []
    for i, d in enumerate(D):
        p = hit(H, c0, d)
        if p[1] < .270 or (p[2] > .025 and p[1] < .352) or abs(p[0]) < .010: continue
        sp.append((p, [.0100, .0066, .0082, .0052, .0074][i % 5], i % 3 == 0))
    def spots(c, P, S_=sp):
        for p, r, o in S_: c = over(c, O_ if o else Y, soft(np.linalg.norm(P - p, axis=1) - r, .0010) * .92)
        return c
    def head_c(P, n):
        x, y, z = P.T; fr = z > .012; c = skin(P, n); c = patch(c, P, n, np.where(fr, smin(e2(x, y, 0, .2240, .072, .0300), y - .2400 - 5.2 * x * x, -.004) if False else np.maximum(e2(x, y, 0, .2300, .078, .0360), y - .2385 - 4.6 * x * x), 1), PL, shade=PL1, wob=.0002, edge=.0012)
        c = spots(c, P)
        for s in (-1, 1):
            q = np.linalg.norm((P - np.array([s * ex, ey, ez])) / np.array([1, 1.02, .98]), axis=1); d = e2(x, y, s * ex, ey - .0005, .0325, .0350); c = over(c, Y, soft(np.abs(d) - .0028, .0012) * (z > ez + .006) * .95)
            c = over(c, '#4c8a48', soft(e2(x, y, s * .0085, .2660, .0022, .0015, s * -20), .0005) * (z > .05) * .75)
        c = face(c, P, cy=.284, bx=.0740, by=-.0340, br=(.0140, .0095), blush='#ff9478', ba=.85); return smile(c, P, .2385, .058, .0150, '#4c8a48')
    F.part('head', H, head_c, tris=2800, density=1.35, voxel=.0018, tint=(.56, .66, .52))
    eyes_(F, ('#3c1f1c', '#a4562a', '#ffd070'), cx=ex, cy=ey, rx=.0245, ry=.0280)
    mouth_part(F, .2360, .0165, .0120, inside='#a03c4a', tongue='#ff929c', ink='#6a3a3c')
    # mào: bốn múi tròn thấp dần ra sau
    cr = []
    for a, h in ((27, .0095), (10, .0135), (-9, .0160), (-28, .0145), (-46, .0110)):
        d = np.array([0, math.cos(math.radians(a)), math.sin(math.radians(a))]); p = hit(H, (0, .300, -.010), d); cr.append(ell(tuple(p + d * .001), .0085, h + .003, .0125, (a - 8, 0, 0)))
    F.part('mao', field([(c, .004) for c in cr]), lambda P, n: mix(mix(O_, '#ffd27a', ss(-H(P), -.028, -.012)) if False else mix('#ff9f47', '#ffd76a', ss(H(P), .000, .013)), '#fff0b8', ss(n[:, 1], .5, 1) * .3), 'head', tris=800, voxel=.0016, cull=True, tint=(.80, .56, .44))
    T = torso(amp=.0003); bs = [((s * .058, .140, -.030), .0090, 0) for s in (-1, 1)] + [((.030, .118, -.056), .0100, 1), ((-.026, .148, -.052), .0085, 0), ((-.036, .100, -.050), .0075, 1), ((.064, .108, .004), .0070, 0), ((-.064, .104, .002), .0080, 1), ((.004, .090, -.058), .0070, 0)]
    def bc(P, n): x, y, z = P.T; c = patch(skin(P, n), P, n, np.where(z > 0, e2(x, y, 0, .118, .043, .062), 1), PL, shade=PL1, wob=.0002, edge=.0014); c = over(c, PL1, soft(np.abs(((y - .064) / .0165) % 1 - .5) * .0165 - .0008, .0006) * (e2(x, y, 0, .118, .038, .056) < 0) * (z > 0) * .75); return spots(c, P, [(np.array(p), r, o) for p, r, o in bs])
    F.part('than', T, bc, 'spine', tris=1000, voxel=.0022, tint=(.56, .66, .52))
    neck(F, skin, (.56, .66, .52)); lh = pelt('#a9db7c', '#6fb566', '#dcf5b0', amt=.08); legs(F, skin, footcol=lh, pads='#5a9a50', tint=(.56, .66, .52)); arms2(F, skin, hand=lh, tint=(.56, .66, .52), tips=[((.0040, -.0060, .0060), (.0070, -.0205, .0110), .0092, .0082), ((-.0060, -.0060, .0070), (-.0070, -.0195, .0130), .0088, .0078)])
    # đuôi cuộn tròn như kẹo xoắn
    ct = np.array([.1360, .1330, -.0960]); sp0 = [(0, .078, -.040), (.024, .052, -.084), (.070, .040, -.104)]; th = np.linspace(-105, 480, 30); rs = np.interp(np.linspace(0, 1, 30), [0, 1], [.0830, .0100])
    path = [np.array(p) for p in curve(sp0 + [(ct[0] + rs[i] * math.cos(math.radians(th[i])), ct[1] + rs[i] * math.sin(math.radians(th[i])), ct[2] + .010 * math.sin(i / 29 * math.pi)) for i in range(30)], 2)]
    rad = np.interp(np.linspace(0, 1, len(path)), [0, .08, .3, .7, 1], [.0300, .0250, .0190, .0135, .0105]); Q_ = np.array(path); tr = cKDTree(Q_); al = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q_, axis=0), axis=1))]
    def tc(P, n): d, i = tr.query(P); u = al[i]; k = ss(np.abs((u / .040) % 1 - .5), .36, .30); c = skin(P, n); return over(c, mix(Y, O_, ss(u, .08, .50)), k * .85 * (u > .05))
    F.part('duoi', field([cap(tuple(path[i]), tuple(path[i + 1]), rad[i], rad[i + 1]) for i in range(len(path) - 1)], k=.0015), tc, 'spine', tris=2300, voxel=.0021, tint=(.56, .66, .52))
    CO, CO1 = '#ff7a68', '#d94f56'; cl = cloth_(CO, CO1)
    F.part('no', field(bow((0, .1690, max(hit(T, (0, .160, 0), (0, 0, 1))[2], .0480) + .0050), .0430, .0250, .0100, tails=False), k=.005), lambda P, n: over(over(cl(P, n), '#ffe9d2', soft(np.min([np.hypot(P[:, 0] - x, P[:, 1] - y) for x, y in ((.022, .178), (-.022, .178), (.031, .167), (-.031, .167), (.017, .165), (-.017, .165))], 0) - .0021, .0005) * (n[:, 2] > .1)), CO1, soft(np.abs(np.abs(P[:, 0]) - .0088) - .0009, .0006) * .5), 'spine', tris=520, voxel=.0016, cull=False)
    F.part('co', field([ring((0, .1800, .000), .0430, .0070, n=22)], k=.002), cl, 'spine', tris=300, voxel=.0018)
    return F, 1.02

# ═════════ Mơ: con lười hay buồn ngủ, áo ngủ oải hương có sao
def sleepy(F, dark, mid, light, cx=.0440, cy=.2875, rx=.0215, ry=.0245, ink='#5a3c44', lidc='#b89880', drop=.25, base='head'):
    """mắt lim dim: mí trên khép một phần, cong và hơi trễ ra đuôi mắt; hai đốm sáng nằm dưới mí"""
    for s in (-1, 1):
        x0 = s * cx; ld = lambda x, x0=x0, s=s: cy + ry * (1 - 2 * drop) + .0045 - .100 * (s * (x - x0)) - 15.0 * (x - x0) ** 2; shape = lambda x, y, x0=x0, s=s, ld=ld: np.minimum(e2(x, y, x0, cy, rx * 1.12, ry * 1.12), seg2(x, y, [(x0 + s * rx * .85, ld(x0 + s * rx * .85)), (x0 + s * rx * 1.42, ld(x0 + s * rx) - .0028)], .0022, .0010))
        def col(P, n, x0=x0, s=s, ld=ld):
            x, y = P[:, 0], P[:, 1]; w = .00035; v = (y - cy) / ry; c = mix(light, mid, ss(v, -.95, -.15)); c = mix(c, dark, ss(v, -.15, .55)); c = over(c, dark, soft(e2(x, y, x0, cy - ry * .06, rx * .50, ry * .54), w * 2.4) * .85); c = over(c, dark, ss(e2(x, y, x0, cy, rx, ry), -rx * .20, -rx * .02) * .75)
            c = over(c, light, soft(np.maximum(e2(x, y, x0, cy - ry * .14, rx * .74, ry * .76), -e2(x, y, x0, cy + ry * .06, rx * .80, ry * .74)), w * 2) * .9); c = over(c, '#fffaf2', ss(e2(x, y, x0, cy, rx, ry), -.0002, .0006))
            c = over(c, '#ffffff', soft(e2(x, y, x0 - rx * .30, cy + ry * .08, rx * .34, ry * .27, 20), w)); c = over(c, '#ffffff', soft(e2(x, y, x0 + rx * .40, cy - ry * .48, rx * .16, ry * .13), w) * .95)
            L_ = ld(x); c = over(c, lidc, soft(L_ - y, w * 1.6)); c = over(c, mix(lidc, '#ffffff', np.array([.35]))[0], soft(np.abs(y - L_ - ry * .30) - ry * .05, .0010) * .5 * (y > L_)); return over(c, ink, soft(np.minimum(np.abs(y - L_) - ry * .080, seg2(x, y, [(x0 + s * rx * .85, ld(x0 + s * rx * .85)), (x0 + s * rx * 1.42, ld(x0 + s * rx) - .0028)], .0020, .0008)), w * 1.3))
        F.decal('eye', base, shape, col, lift=.0015, bulge=.0018, bone='eyes', box=((x0 - rx * 1.9, cy - ry * 1.4, .002), (x0 + rx * 1.9, cy + ry * 1.5, .24)))
def mo():
    J = rig(mouth=(0, .235, .108), eyes=(0, .284, .094)); F = fig('mo', J, reach=.24); A, A1, A2, CR, CR1, ST = '#c4a488', '#987662', '#e6cfb4', '#fff3de', '#ecd2b0', '#9a7462'; fur = pelt(A, A1, A2); TT = (.74, .60, .60)
    H = skull(cy=.286, r=(.112, .092, .097), cheek=(.103, .056, .069), muz=(.040, .031, .030), my=-.047, mz=.079)
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .006; c = fur(P, n); d = np.where(fr, smin(np.minimum(e2(x, y, .040, .272, .056, .056), e2(x, y, -.040, .272, .056, .056)), e2(x, y, 0, .238, .066, .040), .014), 1); c = patch(c, P, n, d, CR, shade=CR1, wob=.0006)
        for s in (-1, 1): d = smin(e2(x, y, s * .0450, .2860, .0290, .0300), seg2(x, y, [(s * .050, .282), (s * .068, .271), (s * .090, .262)], .0175, .0080), .012); c = over(c, ST, soft(d + .0005 * nz3(P, 180, 5, 1), .0026) * fr * .80)
        c = face(c, P, cy=.286, blush='#ff9aa0', bx=.0640, by=-.0500, br=(.0145, .0092), ba=.85, brow='#8a6656', bp=((.027, .0450), (.040, .0450), (.053, .0385)), bw=.0022, philtrum=(.254, .243, '#a0705c')); return c
    F.part('head', H, head_c, tris=1900, density=1.35, voxel=.0022, tint=TT)
    sleepy(F, '#33232f', '#7a5670', '#e6c4e0', lidc='#b08c78'); mouth_part(F, .2360, .0145, .0106, inside='#96384a', tongue='#ff9aa4', ink='#7a4640'); nose_(F, .2600, .1065, w=.0165, h=.0100, d=.0090, col='#5f4038', hi='#9a7466'); F.parts[-1]['occl'] = False
    # tóc rẽ ngôi bông xù, thêm hai chỏm cạnh má
    on = lambda p, up=.0055: (lambda q, c: tuple(q + (q - c) / np.linalg.norm(q - c) * up))(hit(H, (0, .286, 0), np.array(p, float) - np.array([0, .286, 0])), np.array([0, .286, 0]))      # điểm nằm sát sọ
    lk = []
    for s in (-1, 1):
        for a, b, c_, r in (((.004, .376, .030), (.026, .372, .062), (.056, .350, .082), .0150), ((.010, .378, .012), (.050, .374, .040), (.082, .336, .050), .0155), ((.012, .378, -.012), (.060, .360, .004), (.100, .318, .012), .0155), ((.012, .374, -.026), (.056, .352, -.040), (.090, .306, -.046), .0165), ((.006, .374, -.036), (.028, .356, -.070), (.050, .300, -.086), .0165)): lk.append((lock([M(s, on(a, .004)), M(s, on(b, .0065)), M(s, on(c_, .0010))], r, .0050, n=5), .010))
    lk.append((lock([on((0, .374, -.030), .004), on((0, .350, -.080), .006), on((.004, .292, -.096), .001)], .0170, .0050, n=5), .010))
    lk += [(lock([(0, .372, .004), (.004, .400, .004), (.018, .412, .012)], .0100, .0030), .010), (lock([(0, .372, -.006), (-.008, .396, -.010), (-.022, .402, -.004)], .0090, .0030), .010)]
    F.part('toc', field(lk, k=.010, disp=lambda P: .0006 * nz3(P, 120, 4, 2)), pelt('#b8967a', '#8a6854', '#e2c6a8'), 'head', tris=1500, voxel=.0020, tint=TT)
    T = torso(rx=.066, ry=.061, rz=.060, y=.113); F.part('than', T, lambda P, n: np.where((P[:, 1] < .10)[:, None], cloth_('#bda6ea', '#8f76c8')(P, n), fur(P, n)), 'spine', tris=600, voxel=.0024, tint=TT)
    neck(F, fur, TT); LV, LV1, YS = '#bda6ea', '#8f76c8', '#fff0a8'; cl = cloth_(LV, LV1)
    def stars(P, n, c=None, su=.0290, sv=.0250, R=.0062, dy=0):
        c = cl(P, n) if c is None else c; u = np.arctan2(P[:, 0], P[:, 2]) * .066 / su; v = (P[:, 1] + dy) / sv; row = np.floor(v); u = u + .5 * (row % 2) + .25; i = np.floor(u); k = (i * 7 + row * 5) % 3; x, y = (u % 1 - .5) * su, (v % 1 - .5) * sv; a = (k - 1) * .35
        return over(over(c, YS, soft(star2(x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a), R * np.where(k == 1, .74, 1)), .0006) * (k != 9)), '#ffffff', soft(np.hypot(u % 1 * su, ((v + .5) % 1 - .5) * sv) - .0014, .0005) * .8)
    def ao_c(P, n):
        x, y, z = P.T; fr = z > 0; c = stars(P, n); pl = np.abs(x) - .0095; c = np.where((fr & (pl < 0))[:, None], cl(P, n), c); c = over(c, '#a68cdc', soft(np.abs(np.where(fr, pl, 1)) - .0006, .0005) * .8); c = over(c, '#f6ecff', soft(y - .0670, .0006)); return c
    base = lambda P: T(np.stack([P[:, 0], np.maximum(P[:, 1], .096), P[:, 2]], 1)) - np.clip((.118 - P[:, 1]) / .05, 0, 1) * .0065
    wear(F, 'ao', base, .0060, lambda P: np.maximum(.0610 - P[:, 1], P[:, 1] - .197), ao_c, tris=1300, density=1.35, voxel=.0020)
    F.part('cuc', field([[ell(tuple(hit(lambda P: base(P) - .0060, (0, y, 0), (0, 0, 1)) + np.array([0, 0, .0006])), .0048, .0048, .0030) for y in (.096, .122, .148)]]), '#fff6da', 'spine', tris=170, voxel=.0010, cull=False)
    # cổ bẻ tròn hai bên
    F.part('co', field([ring((0, .1830, .000), .0440, .0085, n=22)] + [ell(M(s, (.0200, .1690, .0560)), .0195, .0125, .0055, (-26, s * 18, s * -24)) for s in (-1, 1)], k=.006), lambda P, n: mix(mix('#f8f0ff', '#cdbdea', ss(-n[:, 1], -.1, 1) * .6), '#ffffff', ss(n[:, 1], .4, 1) * .5), 'spine', tris=520, voxel=.0017, cull=False)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        X = s * .0350; F.part('ong', field([cap((X, .072, 0), (X, .0300, .001), .0315, .0330)], clip=lambda P: .0255 - P[:, 1]), lambda P, n, S_=around((X, .070, 0), (X, .030, .001), .0325, (.40, .86), 5, .4 * s): over(onpts(cl(P, n), P, S_, YS, .0062), '#f6ecff', soft(P[:, 1] - .0330, .0006)), b, tris=420, cull=False, occl=False)
    SL = [q for s in (-1, 1) for q in around(M(s, (.054, .163, 0)), M(s, (.0830, .1260, .012)), .0242, (.12, .52, .92), 5, .3)]
    claw = '#fff0d2'; legs(F, fur, x=.0350, h=.056, footcol=pelt(A2, A, '#f2e0c8'), pads='#9a7866', tint=TT)
    arms2(F, fur, el_=(.0815, .1320, .010), ha=(.0935, .1020, .026), hand=pelt(A2, A, '#f2e0c8'), tint=TT, sleeve=(lambda P, n: onpts(cl(P, n), P, SL, YS, .0060), .80), cuff='#f6ecff', tips=[((k * .0085, -.0090, .0060 + .002 * (1 - abs(k))), (k * .0115, -.0250, .0125), .0068, .0050) for k in (-1, 0, 1)], tipcol=claw)
    F.part('duoi', field([ball((0, .078, -.066), .0170)], disp=fluff(.0014)), fur, 'spine', tris=140, voxel=.0024, tint=TT)
    return F, 1.02

# ═════════ Mít: hải ly nhí khéo tay, yếm xanh ngọc, bút chì trong túi, mũ giấy gấp
def mit():
    J = rig(mouth=(0, .238, .112)); F = fig('mit', J, reach=.26, tall=.52); A, A1, A2, CR, CR1 = '#d69b5b', '#a06a40', '#f4c88a', '#fff1d8', '#efd0a4'; fur = pelt(A, A1, A2); G, G1, YL = '#49bfae', '#2b8f8a', '#ffcf5a'
    H = skull(cheek=(.094, .053, .068), muz=(.045, .034, .033), my=-.047, mz=.080)
    def head_c(P, n):
        x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .012; c = fur(P, n); d = np.where(fr, smin(np.minimum(e2(x, y, .042, .244, .044, .034), e2(x, y, -.042, .244, .044, .034)), e2(x, y, 0, .238, .046, .034), .010), 1); c = patch(c, P, n, d, CR, shade=CR1)
        c = face(c, P, brow='#7e4c30', bp=((.029, .0430), (.043, .0470), (.057, .0415)), bw=.0021, philtrum=(.256, .245, '#a0603c'))
        for s in (-1, 1):
            for px, py in ((.060, .2560), (.068, .2590), (.0655, .2515)): c = over(c, '#c98a58', soft(np.hypot(x - s * px, y - py) - .0014, .0005) * fr * .8)
        return c
    F.part('head', H, head_c, tris=1900, density=1.35, voxel=.0022, ao=.4, tint=(.76, .56, .50))
    eyes_(F, ('#17383a', '#2c8c86', '#a6f0d6'), girl=True); mouth_part(F, .2370, .0155, .0120, inside='#96384a', tongue='#ff96a0', ink='#7a3f34'); nose_(F, .2610, .1105, w=.0145, h=.0095, d=.0090, col='#5c3630', hi='#9a6e62'); F.parts[-1]['occl'] = False
    zt = hit(H, (0, .2370, 0), (0, 0, 1))[2]; F.part('rang', field([box((s * .0043, .2368, zt + .0004), .0040, .0054, .0030, .0016) for s in (-1, 1)]), lambda P, n: over(mix('#f2e8dc', '#ffffff', ss(n[:, 2], 0, .8)), '#d8c4b4', soft(np.abs(P[:, 0]) - .0004, .0003)), 'head', tris=150, voxel=.0008, cull=False, occl=False)
    for s in (-1, 1): ear(F, s, (.0985, .3400, -.004), .0225, .0110, (4, 24, -44), fur, '#f7b9a0', tris=340)
    # mũ giấy gấp: thân như túp lều, vành gấp lên hai mặt, hai đầu nhọn
    R_ = rotm((-8, 0, -6)); O = np.array([.0, .3630, -.008]); KH = .92; q_ = lambda P: (P - O) @ R_ / KH
    def hat(P):
        q = q_(P); x, y, z = np.abs(q[:, 0]), q[:, 1], np.abs(q[:, 2]); t = np.clip(y / .092, 0, 1)
        lv = np.maximum(np.maximum(z - (.0560 * (1 - t) ** .85 + .0030), x - (.0900 * (1 - t) + .0060)), np.maximum(y - .092, -y - .004)) * .72; zz = .0560 * (1 - np.clip(y / .092, 0, 1)) ** .85 * np.sqrt(np.clip(1 - (x / .118) ** 2, .02, 1)) + .0040
        vn = np.maximum(np.maximum(np.abs(z - zz) - .0036, x - (.1130 - .55 * np.maximum(y, 0))), np.maximum(y - .0330 + .06 * x, -y - .004)) * .72; return smin(lv, vn, .003) * KH
    def hat_c(P, n):
        q = q_(P); x, y, z = q.T; c = mix('#fffaf0', '#dfd6d2', ss(-n[:, 1], -.3, .9) * .55); br = (y < .0325 - .06 * np.abs(x)) ; c = over(c, '#c9d9ea', soft(np.abs(((y - .004) / .0085) % 1 - .5) * .0085 - .0007, .0004) * (~br) * (np.abs(x) < .074 - .8 * y) * .9)
        c = over(c, '#8fd0c8', soft(np.abs(y - .0325 + .06 * np.abs(x) + .0060) - .0016, .0005) * br); c = over(c, '#cfc4c0', soft(np.abs(y - .0335 + .06 * np.abs(x)) - .0007, .0006)); c = over(c, '#d8cecb', soft(np.abs(x) - .0005, .0006) * (~br) * .8)
        return over(c, '#ff8f7a', soft(star2(x, y - .0140, .0085), .0006) * (z > 0))
    F.part('mu', hat, hat_c, 'head', tris=1500, voxel=.0015, density=1.25, cull=True, box=((-.13, .33, -.09), (.13, .47, .09)), tint=(.70, .66, .74))
    T = torso(); F.part('than', T, fur, 'spine', tris=900, voxel=.0022, tint=(.80, .62, .54))
    neck(F, fur, (.76, .56, .50)); bib = lambda x, y: rr(x, y, 0, .130, .0330, .0320, .010)
    def mask(P): x, y = P[:, 0], P[:, 1]; return np.minimum(np.minimum(y - .106, np.where(P[:, 2] > 0, bib(x, y), 1)), np.maximum(np.abs(np.abs(x) - .0260) - .0068, .100 - y))
    def cot(P, n): x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > 0; c = cloth_(G, G1)(P, n); c = stitch(c, P, np.where(fr & (y > .112), bib(x, y) + .0036, 1)); return stitch(c, P, y - .1010)
    wear(F, 'yem', T, .0052, mask, cot, tris=1200, density=1.3)
    pk = lambda x, y: rr(x, y, 0, .1240, .0205, .0165, .006)
    wear(F, 'tui', T, .0098, lambda P: np.where(P[:, 2] > 0, pk(P[:, 0], P[:, 1]), 1), lambda P, n: (lambda c: stitch(stitch(c, P, pk(P[:, 0], P[:, 1]) + .0030), P, P[:, 1] - .1345))(cloth_('#8fdccb', '#4fb3a8')(P, n)), tris=300, voxel=.0015, density=1.4, cull=True, occl=False, k=.002)
    ptop, pt2 = hit(T, (0, .130, 0), (0, 0, 1))[2], hit(T, (0, .160, 0), (0, 0, 1))[2]
    for x, tl, C1, C2 in ((-.0070, -8, YL, '#ff8f7a'), (.0070, 7, '#ff8f7a', '#ffe0a0')):      # bút chì và cây cọ nhỏ ló khỏi túi
        d = np.array([math.sin(math.radians(tl)), math.cos(math.radians(tl)), (pt2 - ptop) / .030]); p = np.array([x, .1300, ptop + .0052]); L = .034 if x < 0 else .026
        F.part('but', field([cap(tuple(p), tuple(p + d * L), .0040), cap(tuple(p + d * L), tuple(p + d * (L + .0105)), .0038, .0006)]), lambda P, n, p=p, d=d, L=L, C1=C1: (lambda u: over(over(mix(C1, '#fff2c0', ss(n[:, 0] + n[:, 1], .4, 1.2) * .4), '#ffe6c2', soft(L - u, .0004)), '#4a3c50', soft(L + .0066 - u, .0004)))((P - p) @ d), 'spine', tris=130, voxel=.0010, cull=False)
    F.part('cuc', field([[ell(tuple(hit(T, M(s, (.0260, .1545, 0)), (0, 0, 1)) + np.array([0, 0, .0062])), .0062, .0062, .0036, (-14, s * 20, 0)) for s in (-1, 1)]]), YL, 'spine', tris=160, voxel=.0011, cull=False)
    dk = pelt('#a86e42', '#7a4a30', '#cf9860'); trouser(F, cloth_(G, G1), cuff='#8fdccb'); legs(F, fur, footcol=dk, pads='#6a4028', tint=(.76, .56, .50)); arms2(F, fur, hand=dk, tint=(.76, .56, .50))
    # đuôi dẹt có vân ô
    rz = 38; TR = rotm((0, 16, rz)); TC = np.array([.1010, .0960, -.0850]); tq = lambda P: (P - TC) @ TR
    def tail_c(P, n): x, y, z = tq(P).T; c = mix(mix('#a87048', '#7c4e36', ss(-n[:, 1], -.2, 1) * .5), '#cf9a6c', ss(n[:, 1], .3, 1) * .45); g = np.minimum(np.abs(((x + y) / .0170) % 1 - .5), np.abs(((x - y) / .0170) % 1 - .5)) * .0170; return over(c, '#6e4430', soft(g - .0007, .0006) * .55 * ss(x, -.045, -.030))
    F.part('duoi', field([(ell(tuple(TC), .0640, .0400, .0120, (0, 16, rz)), .004), (cap((0, .074, -.044), tuple(TC + TR @ np.array([-.036, 0, 0])), .0210, .0150), .020)], disp=lambda P: .0006 * nz3(P, 60, 2)), tail_c, 'spine', tris=620, voxel=.0020, density=1.15, tint=(.66, .50, .48))
    return F, 1.0

# ═════════ DJ Ộp: ếch xanh ngọc, mắt trên đỉnh đầu, tai nghe cam, áo khoác vàng ngắn
def op():
    J = rig(mouth=(0, .240, .108), eyes=(0, .352, .066)); F = fig('op', J, reach=.24); A, A1, A2, PL, PL1 = '#4fc7b4', '#2b9790', '#a8efda', '#f4fbd6', '#cfe6b4'; skin = pelt(A, A1, A2, amt=.10); TT = (.50, .64, .66); ex, ey, ez = .0500, .3480, .0300
    H = skull(cy=.278, r=(.108, .078, .095), cheek=(.099, .050, .070), chy=-.030, muz=(.060, .028, .028), my=-.036, mz=.080, amp=.0003, extra=[(ell((s * ex, ey, ez), .0425, .0425, .0405), .020) for s in (-1, 1)] + lids(ex, ey, ez, (.0425, .0425, .0405), .0235, .0270))
    def head_c(P, n):
        x, y, z = P.T; fr = z > .012; c = skin(P, n); c = patch(c, P, n, np.where(fr, np.maximum(e2(x, y, 0, .2240, .086, .0400), y - .2420 - 3.6 * x * x), 1), PL, shade=PL1, wob=.0002, edge=.0012)
        for s in (-1, 1):
            c = over(c, '#1f7a76', soft(e2(x, y, s * .0085, .2760, .0021, .0015, s * -20), .0005) * (z > .05) * .75); c = over(c, A2, soft(np.abs(e2(x, y, s * ex, ey, .0312, .0342)) - .0020, .0012) * (z > ez + .008) * .75)
        for px, py, r in ((.0, .336, .0065), (.012, .3230, .0040), (-.013, .3210, .0045)): c = over(c, '#35ab9e', soft(np.hypot(x - px, y - py) - r, .0012) * fr * .55)
        c = face(c, P, cy=.278, blush='#ff8fa4', bx=.0760, by=-.0230, br=(.0165, .0110), ba=.95); return smile(c, P, .2420, .060, .0130, '#1f7a76')
    F.part('head', H, head_c, tris=2700, density=1.35, voxel=.0018, tint=TT)
    eyes_(F, ('#2c1c3e', '#7c4aa4', '#e6b6ff'), cx=ex, cy=ey, rx=.0235, ry=.0270)
    mouth_part(F, .2385, .0215, .0145, inside='#a03c52', tongue='#ff929e', ink='#7a3a48')
    # tai nghe: quai sau mắt, hai ốp to
    OR, OR1, DK = '#ff9540', '#dd6a2c', '#5b4a86'; bz = -.0260; arc = [(.1240 * math.sin(math.radians(a)), .3020 + .1040 * math.cos(math.radians(a)), bz) for a in np.linspace(-96, 96, 25)]
    F.part('quai', sdf(lambda P: (lambda a, rr_: np.maximum(np.maximum(np.abs(rr_ - 1) * .108 - .0062, np.abs(P[:, 2] - bz) - .0125), .296 - P[:, 1]) * .9)(0, np.hypot(P[:, 0] / .1190, (P[:, 1] - .2980) / .0990)))['sdf'], lambda P, n: (lambda r: over(over(mix(mix(OR, OR1, ss(-n[:, 1], 0, 1) * .5), '#ffc48a', ss(n[:, 1], .4, 1) * .5), DK, soft(r - .985, .008)), '#fff0d8', soft(np.abs(P[:, 2] - bz) - .0022, .0006) * (r > 1.03)))(np.hypot(P[:, 0] / .1190, (P[:, 1] - .2980) / .0990)), 'head', tris=620, voxel=.0018, cull=False, tint=(.74, .50, .52))
    for s in (-1, 1):
        cy_ = lambda P, x, r, h, k, s=s: (lambda q: np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - k)(np.stack([np.hypot(P[:, 1] - .2850, P[:, 2] + .010) - r + k, np.abs(P[:, 0] - s * x) - h + k], 1))
        F.part('dem', sdf(lambda P, cy_=cy_: cy_(P, .1130, .0380, .0130, .009))['sdf'], lambda P, n: mix(mix(DK, '#3f3266', ss(-n[:, 1], 0, 1) * .5), '#8d7cc0', ss(n[:, 1], .3, 1) * .4), 'head', tris=300, voxel=.0020)
        def cup_c(P, n, s=s): r = np.hypot(P[:, 1] - .2850, P[:, 2] + .010); o = n[:, 0] * s > .3; c = mix(mix(OR, OR1, ss(-n[:, 1], -.1, 1) * .5), '#ffc48a', ss(n[:, 1], .4, 1) * .5); c = over(c, '#fff0d8', soft(np.abs(r - .0230) - .0022, .0006) * o); return over(c, '#fff0d8', soft(star2(-s * (P[:, 2] + .010), P[:, 1] - .2850, .0130), .0007) * o)
        F.part('op', sdf(lambda P, cy_=cy_, s=s: smin(cy_(P, .1290, .0355, .0115, .009), ell((s * .1390, .2850, -.010), .0060, .0280, .0280)['sdf'](P), .006))['sdf'], cup_c, 'head', tris=460, voxel=.0018, density=1.2, cull=False, tint=(.74, .50, .52))
    T = torso(rx=.065, rz=.059, amp=.0003); F.part('than', T, lambda P, n: patch(skin(P, n), P, n, np.where(P[:, 2] > 0, e2(P[:, 0], P[:, 1], 0, .112, .046, .070), 1), PL, shade=PL1, wob=.0002, edge=.0014), 'spine', tris=1000, voxel=.0022, tint=TT)
    neck(F, skin, TT); YE, YE1 = '#ffce4c', '#e89c34'; opn = lambda P: .0190 + .16 * np.maximum(.150 - P[:, 1], 0) + .55 * np.maximum(P[:, 1] - .160, 0)
    def ao(P, n):
        x, y, z = P.T; fr = z > 0; c = cloth_(YE, YE1)(P, n); e = np.where(fr, np.abs(x) - opn(P), 1); c = over(c, '#fff6de', soft(np.abs(e - .0030) - .0012, .0005)); rb = y < .1080; c = np.where(rb[:, None], cloth_('#ff9540', '#dd6a2c')(P, n) * (1 + .05 * np.sign(np.sin(np.arctan2(x, z) * 60)))[:, None], c); c = over(c, '#fff6de', soft(np.abs(y - .1080) - .0009, .0005))
        u, v = (x - .0400) / .0010, (y - .1400) / .0010; nt = np.minimum(np.minimum(e2(u, v, -3.4, -4.2, 2.9, 2.2, 20), e2(u, v, 3.8, -2.8, 2.9, 2.2, 20)), np.minimum(np.minimum(rr(u, v, -1.1, .6, .75, 5.2, .3), rr(u, v, 6.1, 2.0, .75, 5.2, .3)), np.maximum(np.abs(v - 6.2 - .19 * (u - 2.5)) - 1.3, np.abs(u - 2.5) - 4.3))); return over(c, '#7c4aa4', soft(nt * .0010, .0004) * fr)
    wear(F, 'ao', T, .0066, lambda P: np.maximum(np.maximum(.0960 - P[:, 1], P[:, 1] - .197), np.where(P[:, 2] > 0, opn(P) - np.abs(P[:, 0]), -.05)), ao, tris=1200, density=1.35, voxel=.0019)
    co_ = lambda k: .0040 + .0060 * math.sin(math.pi * min(1, max(0, k / 26))) ** .5
    F.part('co', field([(lambda q: cap(q(k), q(k + 1), co_(k), co_(k + 1)))(lambda k: (lambda a: (.0480 * math.cos(a), .1835 - .0150 * max(0, math.sin(a)) ** 3, -.002 + .0530 * math.sin(a)))(math.radians(114 + 312 * k / 26))) for k in range(26)], k=.003), cloth_('#ffdc78', YE1), 'spine', tris=360, voxel=.0018)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        X = s * .0350; pr = [ell((X, .0480, 0), .0245, .0320, .0250), ell((X, .0150, .008), .0240, .0150, .0260)] + [(cap((X, .0120, .012), (X + q * .0200, .0098, .046 - abs(q) * .008), .0105, .0104), .010) for q in (-1, 0, 1)]
        F.part('chan', field(pr, k=.014, clip=lambda P: -P[:, 1]), lambda P, n: over(skin(P, n), '#a8efda', ss(P[:, 2], .030, .046) * .55 * (P[:, 1] < .03)), b, tris=620, voxel=.0019, occl=False, tint=TT)
    arms2(F, skin, tint=TT, sleeve=(cloth_(YE, YE1), .85), cuff='#ff9540', tips=[((k * .0080, -.0060, .0050), (k * .0125, -.0200, .0100), .0066, .0074) for k in (-1, 0, 1)])
    return F, 1.0

# ═════════ gối mây của Mơ (đồ riêng): đáy ở y = 0, mặt trước nhìn +z, cỡ mét trong truyện
def goi(out):
    PUF = [((0, .125, 0), .150, .100, .062), ((-.120, .098, 0), .085, .082, .052), ((.120, .098, 0), .085, .082, .052), ((-.058, .180, 0), .080, .072, .054), ((.062, .172, 0), .070, .062, .052), ((-.045, .062, 0), .085, .060, .052), ((.055, .060, 0), .085, .058, .052)]
    f = field([ell(*p) for p in PUF], k=.013); g_ = f; KG = .86; f = lambda P: g_(P / KG + np.array([0, -.0042, 0])) * KG
    F = Fig('goimay', {}, tex=512); F.reach, F.tall = .24, .28; F.obj('goi')
    def c_(P, n):
        P = P / KG; x, y, z = P.T; c = mix(mix('#fffcf6', '#f1e6e2', ss(-n[:, 1], -.1, 1) * .6), '#ffffff', ss(n[:, 1], .2, 1) * .5); c = over(c, '#efe4ec', ss(nz3(P, 26, 3, 2), .3, 1) * .3); c = over(c, '#fff0a8', soft(star2(x + .062, y - .150, .0230), .0010) * (z > 0)); c = over(c, '#e8c860', soft(np.abs(star2(x + .062, y - .150, .0230)) - .0011, .0006) * (z > 0) * .7)
        for s in (-1, 1): c = over(c, '#9a82c8', soft(seg2(x, y, [(s * .024 - .011 + .018, .118), (s * .024 + .018, .111), (s * .024 + .011 + .018, .118)], .0024, .0018), .0007) * (z > 0)); c = over(c, '#ffb3bc', np.exp(-(((x - .018 - s * .048) / .012) ** 2 + ((y - .101) / .008) ** 2)) * .8 * (z > 0))
        return over(c, '#9a82c8', soft(seg2(x, y, [(.010, .0985), (.018, .0935), (.026, .0985)], .0020, .0014), .0007) * (z > 0))
    F.part('ruot', lambda P: f(P) + .0009 * nz3(P, 30, 2) , c_, 'root', tris=1500, voxel=.0050, density=1.0, cull=False)
    F.part('vien', lambda P: np.hypot(f(P), P[:, 2]) - .0058, lambda P, n: mix(mix('#c3aeec', '#957cce', ss(-n[:, 1], -.1, 1) * .5), '#e6dafc', ss(n[:, 1], .3, 1) * .5), 'root', tris=1100, voxel=.0034, density=.7, cull=False, occl=False)
    return F.build(out, 80)
if __name__ == '__main__':
    for nme in NOW:
        reset()
        if nme == 'goi': goi(f'{OUT}/goi.glb'); continue
        f = scaled(*globals()[nme]()); arm = f.build(f'{OUT}/{nme}.glb', int(os.environ.get('Q', '80'))); body = [c for c in arm.children_recursive if c.type == 'MESH'][0]; P = K(V(body)); print('SIZE', nme, P.min(0).round(3).tolist(), P.max(0).round(3).tolist(), flush=True)
