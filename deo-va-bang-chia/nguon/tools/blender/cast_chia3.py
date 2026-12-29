"""Bé Dư, người bạn thứ năm của truyện Bảng Chia:  bpy311 tools/blender/cast_chia3.py -- OUTDIR [du,matdu]     (thiết kế riêng của Cốm's world)
du    = cục bông tím oải hương nhạt, bé xíu và nhút nhát: thân liền một khối (nửa dưới theo khớp spine, nửa trên theo head), hai sợi tóc xoăn, túi vải trước bụng đựng những món "thừa một".
matdu = chỉ đôi mắt bạn ấy trong bóng tối: nút `toi` (mảng tối mềm, luôn hiện), `mo` (mắt mở), `nham` (mắt nhắm); gốc ở giữa, nhìn về +z, cùng cỡ và cùng màu mắt với du.glb."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cast_ban as CB
from cast_ban import *
from cast_ban import M
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT3 = args[0] if args else '/tmp/du_out'; ONLY3 = args[1].split(',') if len(args) > 1 else ['du', 'matdu']; os.makedirs(OUT3, exist_ok=True)

L0, L1, L2, KEM, KEM1 = '#cbb9ee', '#a28cd2', '#ece3ff', '#fbf5ff', '#dccdf2'          # lông: gốc, bóng, sáng; mặt kem ngả tím
TT = (.70, .62, .82)
CX, CY, RX, RY = .0440, .2140, .0272, .0300          # đôi mắt: dùng chung cho cả hai file
def hit(f, o, d, far=.30): o, d = np.array(o, float), np.array(d, float); d /= np.linalg.norm(d); t = np.linspace(0, far, 1200); k = np.nonzero(f(o + t[:, None] * d) < 0)[0]; return o + d * t[k[-1] if len(k) else 0]

# ═════════ con mắt tròn xoe nâu ấm: lòng trắng kem, vành nâu, con ngươi to, hai đốm sáng cùng một phía
def mat_hinh(x0, cy): return lambda x, y: e2(x, y, x0, cy, RX, RY)
def mat_mau(x0, cy, vien='#4e3348'):
    def col(P, n):
        x, y = P[:, 0], P[:, 1]; w = .0004; s = np.sign(x0); ix = x0 - s * .0014; iy = cy - .0004; rx, ry = RX * .85, RY * .86; v = (y - iy) / ry
        c = mix('#fffdf8', '#e9ddec', ss(y, cy + RY * .25, cy + RY)); i = mix(mix('#f3b56a', '#a8683c', ss(v, -.95, -.10)), '#5c3222', ss(v, -.05, .85))
        i = over(i, '#4a281e', ss(e2(x, y, ix, iy, rx, ry), -rx * .20, -rx * .02) * .70); i = over(i, '#2b1a1c', soft(e2(x, y, ix, iy + ry * .05, rx * .60, ry * .62), w * 2.2))
        i = over(i, '#ffd79a', soft(np.maximum(e2(x, y, ix, iy - ry * .08, rx * .80, ry * .82), -e2(x, y, ix, iy + ry * .12, rx * .84, ry * .80)), w * 2) * .75)
        a = soft(e2(x, y, ix, iy, rx, ry), w)[:, None]; c = c * (1 - a) + i * a
        c = over(c, '#ffffff', soft(e2(x, y, ix - rx * .32, iy + ry * .36, rx * .36, ry * .34, 20), w)); c = over(c, '#ffffff', soft(e2(x, y, ix + rx * .38, iy - ry * .40, rx * .17, ry * .16), w) * .95)
        return over(c, vien, ss(e2(x, y, x0, cy, RX, RY) + .0014 * ss(y, cy, cy + RY * .8), -.0014, -.0005) * (.30 + .70 * ss(y, cy - RY * .1, cy + RY * .5)))
    return col

# ═════════ Bé Dư
def du():
    J = rig(neck=.150, sh=(.0980, .1400, .0380), hip=(.0380, .0480, 0), mouth=(0, .1690, .110), eyes=(0, CY, .100), spine=.085); J['spine'] = ('root', (0, .085, .030)); F = fig('du', J, reach=.20, tall=.46); F.k = .66
    # thân tròn: trên to dưới nhỏ, phẳng nhẹ ở mặt trước để mắt miệng nằm êm
    B0 = field([ell((0, .2280, -.002), .1270, .1060, .1060), ell((0, .1120, 0), .0960, .0700, .0860), (ell((0, .1880, .032), .1040, .0560, .0770), .03)], k=.044)
    mask = lambda P: np.maximum(1 - ss(np.where(P[:, 2] > 0, e2(P[:, 0], P[:, 1], 0, .2020, .0980, .0780), 1), -.004, .012), 1 - ss(P[:, 1], .118, .150) * 1.0)      # chỗ phải phẳng: mặt, bụng dưới
    rs = np.random.default_rng(5); D = fib(165); D = D + rs.normal(0, .035, D.shape); C = np.array([hit(B0, (0, .20, 0), d) for d in D]); tr = cKDTree(C)
    def bong(P):          # những cụm bông tròn, chỗ giáp nhau lõm nhẹ
        d, _ = tr.query(P, k=3); h = np.sqrt(np.maximum(0, 1 - (d / .0285) ** 2)); return smax(smax(h[:, 0], h[:, 1], .25), h[:, 2], .25)
    H = lambda P: B0(P) - .0125 * (bong(P) - .60) * (1 - .92 * mask(P)) - .0006 * nz3(P, 90, 4, 2)
    fur = pelt(L0, L1, L2, amt=.10)
    def than_c(P, n):
        x, y, z = P.T; c = fur(P, n); c = mix(c, L1, (1 - ss(bong(P), .40, .88)) * (1 - mask(P)) * .36); c = mix(c, L2, ss(bong(P), .90, 1.0) * (1 - mask(P)) * .30)
        a = np.arctan2(y - .200, x); d = smin(np.minimum(e2(x, y, .0400, .2060, .0520, .0580), e2(x, y, -.0400, .2060, .0520, .0580)), e2(x, y, 0, .1840, .0780, .0470), .014) + .0032 * np.abs(np.sin(a * 9 + .4)) - .0012; c = patch(c, P, n, np.where(z > .01, d, 1), KEM, edge=.0034, wob=.0008, shade=KEM1)
        for s in (-1, 1): c = over(c, '#8a70b4', soft(seg2(x, y, [(s * .0290, CY + .0490), (s * .0400, CY + .0475), (s * .0520, CY + .0395)], .0026, .0013), .0006) * (z > .02))      # mày hơi nhướng ở giữa: rụt rè
        return face(c, P, cy=.214, bx=.0700, by=-.0360, br=(.0175, .0120), blush='#ff97ac', ba=.95)
    F.part('head', H, than_c, 'head', tris=3300, density=1.25, voxel=.0024, tint=TT, weights=lambda P: (lambda t: {'head': t, 'spine': 1 - t})(ss(P[:, 1], .105, .175)))
    for s in (-1, 1): F.decal('eye', 'head', mat_hinh(s * CX, CY), mat_mau(s * CX, CY), lift=.0016, bulge=.0026, bone='eyes', box=((s * CX - RX * 1.2, CY - RY * 1.2, .02), (s * CX + RX * 1.2, CY + RY * 1.2, .20)))
    mouth_part(F, .1705, .0118, .0092, inside='#9c3c56', tongue='#ff9cac', ink='#6e4470')
    # hai sợi tóc xoăn, mỗi sợi uốn một phía
    def xoan(x, s, h, R, r0):
        top = np.array([s * (x + .012), h, .004]); cen = top + np.array([s * R, 0, 0]); p = [(s * x * .9, .3220, 0), (s * x * .35, .3440, -.001), (s * x * .9, (.340 + h) / 2 + .002, -.003)] + [tuple(cen + np.array([-s * k * math.cos(t), k * math.sin(t), .004 * t / 6])) for t, k in ((t, R * (1 - .58 * t / 7.4)) for t in np.linspace(0, 7.4, 16))]; return lock(p, r0, .0022, n=3)
    F.part('toc', field([(q, .004) for q in xoan(.0065, 1, .3920, .0190, .0066) + xoan(.0100, -1, .3680, .0160, .0060)], k=.004), lambda P, n: mix(mix(mix(L0, '#9478d0', ss(P[:, 1], .335, .378)), '#7c64b6', ss(-n[:, 1], -.1, 1) * .45), '#e2d5fd', ss(n[:, 1], .2, 1) * .55), 'head', tris=1100, voxel=.0014, density=1.0, cull=True, tint=TT)
    F.part('chom', field([ball((.004, .3320, .006), .0170), ball((-.0170, .3290, .000), .0135), ball((.0200, .3280, -.004), .0135), ball((.001, .3310, -.0160), .0140)], k=.006), lambda P, n: mix(fur(P, n), L2, ss(n[:, 1], .2, 1) * .4), 'head', tris=330, voxel=.0022, cull=True, tint=TT)
    # túi vải trước bụng, đai vải quanh mình, nơ nhỏ sau lưng
    T0, T1, SAN, NG = '#f6d189', '#d9a456', '#f29a86', '#8ccbc4'; zf = float(hit(B0, (0, .078, 0), (0, 0, 1))[2]); line = lambda P: P[:, 1] - .1040 + .06 * P[:, 2]
    dai = lambda P: smax(B0(P) - .0042, np.abs(line(P)) - .0052, .002)
    F.part('dai', dai, lambda P, n: stitch(cloth_('#eab766', '#c08a48')(P, n), P, line(P), '#fff4d6', freq=170), 'spine', tris=600, voxel=.0020, density=.9, cull=True, occl=False, tint=(.74, .60, .56))
    tz = zf + .0060; tui_ = field([ell((0, .0800, tz), .0440, .0300, .0215), (ell((0, .0910, tz + .001), .0405, .0190, .0195), .012)], k=.012); mieng = lambda P: P[:, 1] - .1030 - .10 * (P[:, 2] - tz)
    def tui_c(P, n):
        x, y, z = P.T; c = cloth_(T0, T1)(P, n); va = rr((x - .0110) * .985 + (y - .077) * .17, (y - .0770) * .985 - (x - .011) * .17, 0, 0, .0125, .0110, .003); fr = z > tz; c = over(c, NG, soft(va, .0005) * fr); c = stitch(c, P, np.where(fr, va + .0021, 1), '#fffaf0', w=.0006)
        h = lambda X, Y: np.minimum(np.minimum(np.hypot(X - .0030, Y - .0018), np.hypot(X + .0030, Y - .0018)) - .0038, np.maximum(np.abs(X) + np.abs(Y + .0002) * .92 - .0066, Y - .002)); c = over(c, SAN, soft(h(x + .0185, y - .0830), .0005) * fr)
        return over(c, '#fff3d6', soft(-mieng(P) - .0052, .0006) * .95)
    F.part('tui', lambda P: smax(tui_(P), mieng(P), .003), tui_c, 'spine', tris=780, voxel=.0017, density=1.3, cull=True, tint=(.74, .60, .56))
    # đồ thừa ló khỏi miệng túi: bánh quy, viên bi, kẹo
    bq = np.array([-.0170, .1085, tz + .0045]); Rb = rotm((-8, 0, 14)); qb = lambda P: (P - bq) @ Rb
    def bq_c(P, n):
        q = qb(P); c = mix('#e2ac68', '#f7d79c', ss(n[:, 1] + n[:, 2] * .5, -.1, 1.1))
        for a, b in ((.002, .008), (-.007, .004), (.008, .001), (-.001, .0005)): c = over(c, '#7a4a34', soft(np.hypot(q[:, 0] - a, q[:, 1] - b) - .0021, .0005) * (np.abs(q[:, 2]) > .0015))
        return c
    F.part('banh', sdf(lambda P: (lambda q: smax(np.hypot(q[:, 0], q[:, 1]) - .0165, np.abs(q[:, 2]) - .0036, .003))(qb(P)))['sdf'], bq_c, 'spine', tris=260, voxel=.0014, density=1.2, cull=True, occl=False, tint=(.74, .58, .52))
    bi = np.array([.0050, .1080, tz + .0070]); F.part('bi', field([ball(tuple(bi), .0100)]), lambda P, n: over(over(mix('#4aa6b8', '#a4e2e2', ss(n[:, 1], -.6, .9)), '#ffe08a', soft(np.abs(P[:, 0] - bi[0] + .5 * (P[:, 1] - bi[1]) + .003 * np.sin(P[:, 1] * 400)) - .0016, .0006)), '#ffffff', soft(np.hypot(P[:, 0] - bi[0] + .0035, P[:, 1] - bi[1] - .0048) - .0020, .0005) * (P[:, 2] > bi[2])), 'spine', tris=190, voxel=.0013, density=1.2, cull=True, occl=False)
    kc = np.array([.0230, .1070, tz + .0020]); F.part('keo', field([ball(tuple(kc), .0085), (cap(tuple(kc + [.005, .006, 0]), tuple(kc + [.0110, .0135, 0]), .0022, .0062), .003)]), lambda P, n: mix(mix('#f29eb6', '#d9708f', ss(-n[:, 1], -.2, 1) * .5), '#ffe3ea', soft(np.abs(((P[:, 0] - P[:, 1]) / .0060) % 1 - .5) - .18, .05) * .85), 'spine', tris=230, voxel=.0013, density=1.2, cull=True, occl=False)
    zb = float(hit(B0, (0, .104, 0), (0, 0, -1))[2]); F.part('no', field(bow((0, .1080, zb - .0065), .0250, .0140, .0062, yaw=180), k=.004), cloth_('#eab766', '#c08a48'), 'spine', tris=360, voxel=.0017, cull=True, occl=False)
    # tay chân ngắn cũn
    tay = pelt('#d6c7f4', L1, L2, amt=.08)
    for s, b in ((1, 'armA'), (-1, 'armB')):          # tay để nguyên cả khúc vai: giơ lên không hở
        a, e, h = M(s, J['armA'][1]), M(s, (.1230, .1200, .0480)), M(s, (.1380, .0985, .0600)); A_ = np.array(a); d = np.array(h) - A_; Ln = np.linalg.norm(d); d = d / Ln
        F.part('tay', field([cap(a, e, .0195, .0180), cap(e, h, .0180, .0176), (ball(h, .0208), .010), (ell((h[0] - s * .0135, h[1] + .0065, h[2] + .0130), .0088, .0098, .0088), .006)], k=.010, disp=fluff(.0005)), lambda P, n, A_=A_, d=d, Ln=Ln: (lambda w: fur(P, n) * (1 - w) + tay(P, n) * w)(ss((P - A_) @ d / Ln, .60, .85)[:, None]), b, tris=640, voxel=.0018, ao=.55, cull=False, occl=False, tint=TT)
    legs(F, tay, x=.0400, h=.050, r=.0260, foot=(.0285, .0175, .0300), fz=.009, footcol=pelt('#b8a3e4', '#8e78c4', '#d9ccf6', amt=.08), pads='#8069b4', tint=TT)
    return F

# ═════════ đôi mắt trong bóng tối
def matdu(out):
    F = Fig('matdu_', {}, tex=512); F.reach, F.tall = .11, .10; f0 = lambda P: P + np.array([0, CY, 0]); bx = lambda x, y, z: ((-x, -y, -z), (x, y, z))
    lens = lambda s, k=1.: (lambda P: (lambda q: np.linalg.norm(q / np.array([RX * k, RY * k, .0130]), axis=1) * 1.0)(P - np.array([s * CX, 0, .0060])))
    F.obj('toi'); an = np.linspace(0, 2 * math.pi, 15)[:-1]
    F.part('toi', field([ell((0, 0, -.0120), .0720, .0370, .0150)] + [(ell((.0650 * math.cos(a), .0310 * math.sin(a), -.0130), .0165, .0165, .0100), .010) for a in an], k=.010), lambda P, n: mix('#443a58', '#6d5f8c', ss(np.hypot(P[:, 0] / .080, P[:, 1] / .046), .72, 1.02)), 'root', tris=1100, voxel=.0020, density=.8, cull=False, occl=False, ao=0, box=bx(.10, .066, .036))
    F.obj('mo')
    for s in (-1, 1): F.part('eye', lambda P, s=s: (np.linalg.norm((P - np.array([s * CX, 0, .0010])) / np.array([RX, RY, .0100]), axis=1) - 1) * .0100, lambda P, n, s=s: mat_mau(s * CX, 0, '#fffdf8')(P, n), 'root', tris=760, voxel=.0012, density=1.5, cull=False, occl=False, ao=0, box=bx(.082, .040, .020))
    F.obj('nham')
    F.part('nham', field([[cap(tuple(a), tuple(b), .0030) for a, b in zip(q, q[1:])] for s in (-1, 1) for q in [curve([(s * CX - .0215, .0050, .0040), (s * CX - .0120, -.0050, .0065), (s * CX, -.0085, .0072), (s * CX + .0120, -.0050, .0065), (s * CX + .0215, .0050, .0040)], 4)]], k=.0005), '#fbeeff', 'root', tris=560, voxel=.0012, density=.8, cull=False, occl=False, ao=0, box=bx(.078, .020, .016))
    F.build(out, 88)
    # tự sáng nhẹ bằng chính ảnh màu, để trong đêm vẫn thấy rõ đôi mắt
    d = open(out, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + n]); b = d[20 + n:]
    for m in j['materials']: m['emissiveTexture'] = dict(m['pbrMetallicRoughness']['baseColorTexture']); m['emissiveFactor'] = [.36, .33, .30]
    js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4); open(out, 'wb').write(struct.pack('<III', 0x46546C67, 2, 20 + len(js) + len(b)) + struct.pack('<II', len(js), 0x4E4F534A) + js + b)

if __name__ == '__main__':
    for nme in ONLY3:
        reset()
        if nme == 'matdu': matdu(f'{OUT3}/matdu.glb'); continue
        arm = du().build(f'{OUT3}/du.glb', int(os.environ.get('Q', '78'))); body = [c for c in arm.children_recursive if c.type == 'MESH'][0]; P = K(V(body)); print('SIZE', P.min(0).round(3).tolist(), P.max(0).round(3).tolist(), flush=True)
