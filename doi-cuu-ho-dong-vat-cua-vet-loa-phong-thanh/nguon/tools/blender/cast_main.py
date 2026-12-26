"""The four friends every chapter shares:  python cast_main.py -- OUTDIR com,doozie,gautruc,sao"""
from figlib import *
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = args[0] if args else '/tmp/look'; ONLY = args[1].split(',') if len(args) > 1 else ['noi', 'cunbo']; os.makedirs(OUT, exist_ok=True)
M = lambda s, p: (p[0] * s, p[1], p[2])          # mirror

def leg_w(k=.55, y0=.17, y1=.09):
    def w(P): t = ss(-P[:, 1], -y0, -y1) * k; r = ss(P[:, 0], -.03, .03); return {'spine': 1 - t, 'legA': t * r, 'legB': t * (1 - r)}
    return w
def arm(F, s, bone, sleeve_f, sleeve_c, skin, sh=(.050, .190, .0), el_=(.069, .156, .004), wr=(.076, .127, .012), r=(.0140, .0125, .0112), hand=.0142, cuff=None, sleeve_t=700):
    a, b, c = M(s, sh), M(s, el_), M(s, wr); hd = np.array(c) + np.array([s * .003, -.012, .004])
    F.part('arm', field([cap(a, b, r[0], r[1]), cap(b, c, r[1], r[2]), ell(tuple(hd), hand * .86, hand, hand * .92), (cap(tuple(hd + np.array([-s * .004, .004, .009])), tuple(hd + np.array([-s * .007, -.004, .015])), .0050, .0044), .006)], k=.010), lambda P, n: mix(skin, '#f0937e', ss(-P[:, 1], -(hd[1] + .004), -(hd[1] - .012)) * .28), bone, tris=560, voxel=.0017, occl=False)
    if sleeve_f: F.part('sleeve', sleeve_f, sleeve_c, bone, tris=sleeve_t)

# ═════════ Cốm: ink-black hair in two buns, pink pinafore over a white puff-sleeve blouse
def com():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .1, 0)), 'head': ('spine', (0, .215, 0)), 'armA': ('spine', (.05, .193, 0)), 'armB': ('spine', (-.05, .193, 0)),
         'legA': ('root', (.025, .095, 0)), 'legB': ('root', (-.025, .095, 0)), 'mouth': ('head', (0, .262, .08)), 'eyes': ('head', (0, .292, .074))}
    F = Fig('com', J); SK = '#fed9ce'; PINK, PINK2, ROSE, WHITE = '#fca9c0', '#ffd0dc', '#ef6f97', '#fffaf4'; H0, H1, HS = '#3b3040', '#211a28', '#8d7ba6'
    hd = [ell((0, .292, -.002), .087, .082, .078), ell((0, .268, .015), .079, .051, .060)]
    F.part('head', field(hd + [(ell((0, .2745, .0775), .0045, .0038, .0045), .008), (ell((.087, .276, -.004), .011, .015, .009), .008), (ell((-.087, .276, -.004), .011, .015, .009), .008)], k=.03),
           face_paint(SK, '#fb8fa6', None, '#5a434f', [(.0235, .3248), (.036, .3268), (.0490, .3222)], nose=(.274, .45, '#f39a90')), tris=1500, density=1.5)
    F.part('neck', field([cap((0, .19, -.002), (0, .235, -.004), .024, .026)]), SK, 'spine', tris=160)
    eye_parts(F, .0365, .2905, .0162, .0212, '#3a2230', '#7d4650', '#f0a894')
    mouth_part(F, .2585, .0098, .0062)
    # hair
    crown = (.004, .385, -.01); HC = hair_paint(H0, H1, HS, crown, 30, (.50, .13), 4, .62); L = []
    for s, a in ((-1, 0.0), (1, .004)):
        L += [lock([(.004, .386, .036), M(s, (.030, .375, .068)), M(s, (.064, .346 + a, .073)), M(s, (.086, .304 + a, .053))], .0150, .0034),
              lock([(.004, .389, .016), M(s, (.046, .376, .046)), M(s, (.083, .332, .046)), M(s, (.096, .284, .030)), M(s, (.092, .238, .022))], .0185, .004),
              lock([(.004, .384, .046), M(s, (.018, .371, .074)), M(s, (.042, .355, .085)), M(s, (.063, .332 + a, .079))], .0090, .0014),
              lock([M(s, (.090, .315, .022)), M(s, (.097, .268, .024)), M(s, (.091, .228, .022)), M(s, (.080, .208, .024))], .0135, .0018),
              lock([M(s, (.088, .300, -.020)), M(s, (.098, .255, -.022)), M(s, (.090, .220, -.026)), M(s, (.078, .204, -.018))], .0160, .0025),
              lock([M(s, (.060, .300, -.060)), M(s, (.066, .250, -.066)), M(s, (.058, .216, -.062)), M(s, (.046, .202, -.052))], .0180, .0030)]
    L += [lock([(0, .30, -.075), (0, .25, -.080), (.004, .215, -.070), (.008, .200, -.060)], .0200, .0030), lock([(.010, .385, .050), (.018, .366, .080), (.012, .3465, .0880)], .0048, .0009)]
    F.part('hair', field([ell((0, .302, -.012), .0985, .092, .088), ell((0, .262, -.034), .090, .058, .058)] + [(q, .008) for q in L], k=.03, carve=[ell((0, .262, .072), .0745, .084, .062)], kc=.010, disp=strands(crown, 26, .0017, 3)), HC, tris=2600, density=1.1, tint=(.55, .48, .66), voxel=.0021)
    for s in (-1, 1):
        c = np.array(M(s, (.083, .372, -.018))); ax = np.array([s * .62, .78, -.05]); ax /= np.linalg.norm(ax)
        def swirl(P, c=c, ax=ax): q = P - c; u = np.cross(ax, [0, 0, 1.]); u /= np.linalg.norm(u); w = np.cross(ax, u); a = np.arctan2(q @ w, q @ u); t = q @ ax; return .0015 * np.sin(a * 5 + t * 190)
        F.part('bun', field([ell(tuple(c + ax * .010), .0315, .0300, .0310)], disp=swirl), hair_paint(H0, H1, HS, tuple(c + ax * .03), 20, (.45, .16), 7, .62), tris=520, tint=(.55, .48, .66))
        F.part('bow', field([bow(tuple(c + np.array([s * -.002, -.014, .034])), .031, .021, .0062, yaw=s * 20, rz=s * -14)], k=.004), lambda P, n: mix(ROSE, '#ff9dba', ss(n[:, 1] + .4 * n[:, 2], -.3, 1.0) * .8), tris=520, voxel=.0012, density=1.1)
    # dress
    R = lambda y: np.interp(y, [.078, .086, .11, .14, .165, .178], [.0790, .0765, .0650, .0510, .0415, .0400])
    def skirt(P):
        ph = np.arctan2(P[:, 0], P[:, 2]); y = P[:, 1]; pl = np.clip((.165 - y) / .08, 0, 1); r = R(y) + pl * .0034 * np.sin(ph * 14); rho = np.hypot(P[:, 0], P[:, 2] / .92); hem = .080 + .0012 * np.sin(ph * 14)
        return np.maximum(np.maximum((rho - r) * .86, y - .176), hem - y - np.clip(.060 - rho, 0, .02) * .8)
    def dress_c(P, n):
        ph = np.arctan2(P[:, 0], P[:, 2]); y = P[:, 1]; c = mix(PINK, PINK2, ss(np.sin(ph * 14), .1, 1) * .45); c = mix(c, ROSE, ss(-np.sin(ph * 14), .55, 1) * .28)
        u, v = ph / (2 * math.pi) * 26, y / .0165; row = np.floor(v); du = (u + .5 * (row % 2)) % 1 - .5; dv = v % 1 - .5; c = over(c, WHITE, soft(np.hypot(du * .0135, dv * .0165) - .0021, .0004) * (y < .158) * (y > .098) * .95)
        c = over(c, WHITE, soft(np.abs(y - .0905) - .0021, .0004)); c = over(c, ROSE, soft(np.abs(y - .0955) - .0007, .0003)); return c
    F.part('skirt', field([sdf(skirt)]), dress_c, tris=1300, density=1.05, weights=leg_w(), voxel=.0019)
    F.part('lace', field([sdf(lambda P: np.hypot(np.hypot(P[:, 0], P[:, 2] / .92) - .0780 - .0030 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 14), (P[:, 1] - .0790 - .0016 * np.abs(np.sin(np.arctan2(P[:, 0], P[:, 2]) * 21))) * .8) - .0033)]), WHITE, tris=760, weights=leg_w(), voxel=.0014)
    F.part('blouse', field([ell((0, .184, -.001), .0440, .026, .0350), ell((0, .204, -.002), .028, .012, .026)], k=.012), cloth(WHITE, '#e6cfd8'), 'spine', tris=420)
    bib = lambda P: np.maximum(np.maximum(np.abs(P[:, 0]) - .0255 - (P[:, 1] - .17) * -.10, P[:, 1] - .2010), -P[:, 2] + .005)
    bf = field([ell((0, .180, -.001), .0462, .032, .0378)], clip=bib)
    def bib_c(P, n):
        x, y = P[:, 0], P[:, 1]; c = np.tile(hexrgb(PINK), (len(P), 1)); c = over(c, WHITE, soft(np.abs(np.maximum(np.abs(x) - .0205, y - .1968)) - .0004, .0003) * .9)
        ht = np.minimum(np.hypot(np.abs(x) - .0038, y - .1845) - .0050, (np.abs(x) + np.abs(y - .1815) * 1.0) - .0078); return over(c, WHITE, soft(ht, .0004))
    F.part('bib', bf, bib_c, 'spine', tris=300, density=1.6)
    F.part('straps', field([[cap(M(s, (.022, .198, .026)), M(s, (.027, .212, .004)), .0052), cap(M(s, (.027, .212, .004)), M(s, (.021, .190, -.032)), .0052)] for s in (-1, 1)], k=.004), PINK, 'spine', tris=260)
    col_ = [ell(M(s, (.0150, .2090, .0195)), .0165, .0045, .0135, (28, s * -22, s * -16)) for s in (-1, 1)]
    F.part('collar', field(col_ + [ring((0, .211, -.002), .0245, .0052)], k=.003), lambda P, n: mix('#ffffff', '#f7dce4', ss(-n[:, 1], -.2, .8)), 'spine', tris=460, voxel=.0013)
    F.part('sash', field([sdf(lambda P: np.maximum(np.abs(np.hypot(P[:, 0], P[:, 2] / .92) - .0412) - .0030, np.abs(P[:, 1] - .1665) - .0062)), bow((0, .1655, -.047), .036, .024, .0075, yaw=180)], k=.003), lambda P, n: mix(ROSE, '#ff9dba', ss(n[:, 1], -.2, 1) * .6), 'spine', tris=900, voxel=.0014)
    for s, b in ((1, 'armA'), (-1, 'armB')):
        c = np.array(M(s, (.0560, .1840, 0)))
        def puff(P, c=c, s=s): q = P - c; a = np.arctan2(q[:, 2], q[:, 1] * 1.0 + 1e-9); return .0013 * np.sin(np.arctan2(q[:, 2], q[:, 0]) * 11)
        sl = field([ell(tuple(c), .0225, .0215, .0228), (ring(M(s, (.0665, .1655, .002)), .0135, .0036), .004)], k=.008, disp=puff)
        arm(F, s, b, sl, lambda P, n: mix('#fffaf6', '#efd3de', ss(-n[:, 1], .0, 1) * .7), SK)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x = s * .025
        F.part('leg', field([cap((x, .10, 0), (x, .04, 0), .0145, .0128)]), lambda P, n: mix(SK, '#f3a492', ss(-P[:, 1], -.06, -.045) * .2), b, tris=200)
        F.part('sock', field([cap((x, .049, 0), (x, .024, .001), .0150, .0145), ring((x, .0515, 0), .0136, .0036)], k=.004), lambda P, n: over(np.tile(hexrgb('#fffdf8'), (len(P), 1)), '#f799b4', soft(np.abs(P[:, 1] - .0445) - .0009, .0003)), b, tris=300)
        F.part('shoe', field([ell((x, .0145, .013), .0190, .0135, .0275), ell((x, .017, -.004), .0172, .0165, .0170)], k=.012, carve=[ell((x, .0325, .001), .0135, .0125, .0145)], kc=.004, clip=lambda P: .0040 - P[:, 1]), lambda P, n: mix('#e8648c', '#ff9dba', ss(n[:, 1], -.1, 1) * .7), b, tris=520, voxel=.0014)
        F.part('sole', field([sdf(lambda P, x=x: np.maximum(np.minimum(e2(P[:, 0], P[:, 2], x, .013, .0205, .0290), e2(P[:, 0], P[:, 2], x, -.004, .0185, .0185)), np.abs(P[:, 1] - .0028) - .0026))]), '#fff6ea', b, tris=130, voxel=.0014)
        F.part('strap', field([sdf(lambda P, x=x: np.hypot(np.hypot(P[:, 0] - x, (P[:, 1] - .0165) * 1.0) - .0178, P[:, 2] - .0065) - .0027), (ball((x + s * .0165, .0230, .0085), .0036), .001)], clip=lambda P: .010 - P[:, 1]), lambda P, n: mix('#d94f7c', '#ffe3a0', soft(np.hypot(P[:, 0] - (x + s * .0165), P[:, 1] - .0230) - .0036, .0005)), b, tris=220, voxel=.0012)
    return F

# ═════════ Doozie: cinnamon hair with two puffs and pink ribbons, apricot tee, sky-denim dungarees
def doozie():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .1, 0)), 'head': ('spine', (0, .215, 0)), 'armA': ('spine', (.05, .193, 0)), 'armB': ('spine', (-.05, .193, 0)),
         'legA': ('root', (.025, .095, 0)), 'legB': ('root', (-.025, .095, 0)), 'mouth': ('head', (0, .262, .08)), 'eyes': ('head', (0, .292, .074))}
    F = Fig('doozie', J); SK = '#f6c39c'; H0, H1, HS = '#cc7647', '#94492f', '#ffc78e'; DEN, DEN1, DENL = '#6fb0ea', '#4a86c8', '#bfe2fb'; TEE, TEE1 = '#ffa25c', '#ec7a3c'
    F.part('head', field([ell((0, .292, -.002), .088, .082, .078), ell((0, .268, .015), .081, .051, .060), (ell((0, .2745, .0775), .0046, .0038, .0045), .008), (ell((.088, .276, -.004), .011, .015, .009), .008), (ell((-.088, .276, -.004), .011, .015, .009), .008)], k=.03),
           (lambda g: lambda P, n: [over_freckles(g(P, n), P)][0])(face_paint(SK, '#f77f70', None, '#8e4a2e', [(.0235, .3250), (.036, .3272), (.0490, .3226)], nose=(.274, .5, '#ec8a66'), warm='#e88a62')), tris=1500, density=1.5)
    F.part('neck', field([cap((0, .19, -.002), (0, .235, -.004), .024, .026)]), SK, 'spine', tris=160)
    eye_parts(F, .0370, .2905, .0166, .0218, '#4c2418', '#a3562a', '#ffb45e', ink='#3a201e')
    mouth_part(F, .2580, .0112, .0072, inside='#93382e', tongue='#f58f7a', ink='#7c3428')
    crown = (-.004, .384, -.01); HC = hair_paint(H0, H1, HS, crown, 28, (.50, .13), 14, .60); L = []
    for s, a in ((-1, .0), (1, .0)):
        L += [lock([M(s, (.090, .312, .024)), M(s, (.099, .262, .026)), M(s, (.093, .224, .024)), M(s, (.104, .206, .030))], .0140, .0020),
              lock([M(s, (.088, .300, -.022)), M(s, (.100, .252, -.022)), M(s, (.093, .216, -.024)), M(s, (.106, .198, -.022))], .0170, .0025),
              lock([M(s, (.058, .300, -.062)), M(s, (.066, .248, -.068)), M(s, (.060, .212, -.064)), M(s, (.070, .194, -.066))], .0190, .0030)]
    # swept fringe from a side parting: full, fluffy tufts
    L += [lock([(-.030, .383, .030), (.000, .378, .070), (.036, .361, .084), (.066, .328, .075)], .0160, .0028), lock([(-.030, .384, .026), (.018, .382, .058), (.060, .354, .066), (.086, .308, .050)], .0190, .0040),
          lock([(-.032, .380, .040), (-.018, .367, .080), (.004, .351, .0895), (.024, .3375, .0880)], .0105, .0016), lock([(-.034, .383, .028), (-.052, .366, .064), (-.070, .334, .068), (-.086, .300, .050)], .0170, .0036),
          lock([(-.036, .379, .042), (-.044, .361, .077), (-.056, .339, .080), (-.064, .323, .076)], .0095, .0015), lock([(0, .30, -.078), (0, .25, -.084), (.003, .212, -.076), (.010, .194, -.080)], .0210, .0030)]
    F.part('hair', field([ell((0, .302, -.012), .0995, .0915, .089), ell((0, .260, -.034), .092, .060, .060)] + [(q, .008) for q in L], k=.03, carve=[ell((0, .261, .072), .0755, .083, .062)], kc=.010, disp=strands(crown, 26, .0018, 13)), HC, tris=2600, density=1.1, tint=(.66, .46, .46), voxel=.0021)
    for s in (-1, 1):
        c = np.array(M(s, (.078, .385, -.016)))
        def curls(P, c=c): q = P - c; return .0026 * nz3(q, 95, 8, 2) + .0012 * np.sin(np.arctan2(q[:, 2], q[:, 0]) * 7 + q[:, 1] * 160)
        F.part('puff', field([ell(tuple(c), .0350, .0300, .0320), ell(tuple(c + np.array([s * .016, .010, .006])), .021, .020, .021)], k=.014, disp=curls), hair_paint(H0, H1, HS, tuple(c + np.array([0, .028, 0])), 20, (.48, .16), 17, .60), tris=640, tint=(.66, .46, .46))
        F.part('bow', field([bow(tuple(c + np.array([s * .006, -.022, .036])), .031, .022, .0062, yaw=s * 18, rz=s * -10)], k=.004), lambda P, n: mix('#ee5f8e', '#ffa6c0', ss(n[:, 1] + .4 * n[:, 2], -.3, 1.0) * .8), tris=560, voxel=.0012, density=1.1)
    # tee and dungarees
    F.part('tee', field([ell((0, .178, -.001), .0455, .034, .0355), ell((0, .204, -.002), .028, .012, .026)], k=.012), cloth(TEE, TEE1), 'spine', tris=460)
    F.part('neckband', field([ring((0, .2115, -.002), .0245, .0050)]), '#fff1dc', 'spine', tris=240, voxel=.0014)
    def denim(P, n):
        y = P[:, 1]; c = mix(DEN, DEN1, ss(nz3(P, 34, 5, 3), -.1, 1.0) * .45); c = c * (1 + .035 * np.sin((P[:, 0] + P[:, 1]) * 1500)[:, None]); return mix(c, DENL, ss(nz3(P, 26, 9, 2), .3, 1.1) * .35)
    st = lambda d: soft(np.abs(d) - .00045, .0003)
    def pants_c(P, n):
        x, y = P[:, 0], P[:, 1]; c = denim(P, n); fr = P[:, 2] > 0
        c = over(c, '#ffd58a', st(np.abs(np.abs(x) - .0405)) * (np.sin(y * 1700) > -.3) * (y < .15)); pk = np.maximum(np.abs(np.abs(x) - .030) - .010, np.abs(y - .139) - .0095 - (np.abs(np.abs(x) - .030) * .25)); c = over(c, DEN1, soft(pk, .0004) * fr * .45); c = over(c, '#ffd58a', st(pk + .0014) * fr * .9); c = over(c, DEN1, st(x) * (y < .150) * .5); return c
    legs = [[cap((s * .0265, .120, 0), (s * .0275, .043, .001), .0255, .0215)] for s in (-1, 1)]
    F.part('pants', field([ell((0, .140, -.001), .0480, .034, .0400)] + legs, k=.010), pants_c, tris=1200, density=1.15, weights=lambda P: (lambda t, r: {'spine': 1 - t, 'legA': t * r, 'legB': t * (1 - r)})(ss(-P[:, 1], -.118, -.088), ss(P[:, 0], -.004, .004)))
    clipb = lambda P: np.maximum(np.maximum(np.abs(P[:, 0]) - .0245 + (P[:, 1] - .165) * .10, P[:, 1] - .2000), -P[:, 2] + .004)
    def bib_c(P, n):
        x, y = P[:, 0], P[:, 1]; c = denim(P, n); c = over(c, '#ffd58a', st(np.maximum(np.abs(x) - .0205, y - .1962)) * .9); pk = np.maximum(np.abs(x) - .0125, np.abs(y - .1760) - .0088); c = over(c, DENL, soft(pk, .0004) * .65); c = over(c, '#ffd58a', st(pk + .0013) * .9)
        a = np.arctan2(y - .1755, x); r = np.hypot(x, y - .1755); c = over(c, '#ffffff', soft(r - .0040 - .0014 * np.cos(a * 5), .0004)); return over(c, '#ffc23c', soft(r - .0019, .0003))
    F.part('bib', field([ell((0, .176, -.001), .0482, .040, .0392)], clip=clipb), bib_c, 'spine', tris=340, density=1.7)
    F.part('straps', field([[cap(M(s, (.0205, .197, .028)), M(s, (.027, .2135, .004)), .0056), cap(M(s, (.027, .2135, .004)), M(s, (.016, .165, -.038)), .0056)] for s in (-1, 1)], k=.004), denim, 'spine', tris=300)
    F.part('buttons', field([ell(M(s, (.0195, .1935, .0365)), .0046, .0046, .0024) for s in (-1, 1)]), lambda P, n: mix('#e0a030', '#ffe9a0', ss(n[:, 1] + n[:, 2] * .3, -.2, 1)), 'spine', tris=160, voxel=.0009, cull=False)
    for s, b in ((1, 'armA'), (-1, 'armB')):
        sl = field([cap(M(s, (.046, .196, 0)), M(s, (.0640, .1690, .002)), .0205, .0195)], clip=lambda P, s=s: -(P[:, 1] - .1640 - (P[:, 0] * s - .064) * .75))
        arm(F, s, b, sl, lambda P, n, s=s: over(cloth(TEE, TEE1)(P, n), '#fff1dc', soft(np.abs(P[:, 1] - .1690 - (P[:, 0] * s - .064) * .75) - .0016, .0004)), SK, sleeve_t=420)
        x = s * .0275
        F.part('cuff', field([sdf(lambda P, x=x: np.maximum(np.abs(np.hypot(P[:, 0] - x, P[:, 2] - .001) - .0225) - .0034, np.abs(P[:, 1] - .0405) - .0066))], disp=None), lambda P, n: over(np.tile(hexrgb('#a9d6f7'), (len(P), 1)), '#ffd58a', soft(np.abs(P[:, 1] - .0440) - .0005, .0003) * .9), 'legA' if s > 0 else 'legB', tris=320, voxel=.0014)
        lb = 'legA' if s > 0 else 'legB'
        F.part('ankle', field([cap((x, .05, 0), (x, .02, .001), .0145)]), '#fff6e8', lb, tris=120)
        F.part('shoe', field([ell((x, .0160, .014), .0205, .0150, .0300), ell((x, .0200, -.004), .0190, .0190, .0185)], k=.012, clip=lambda P: .0050 - P[:, 1]), lambda P, n, x=x: over(over(mix('#c9683c', '#ea9058', ss(n[:, 1], -.1, 1) * .7), '#fff4e2', soft(np.minimum(np.minimum(np.abs(P[:, 2] - .016), np.abs(P[:, 2] - .0215)), np.abs(P[:, 2] - .0105)) - .0008, .0003) * (np.abs(P[:, 0] - x) < .0085) * (n[:, 1] > .35)), '#fff4e2', soft(P[:, 2] * -1 + .0355, .0006)), lb, tris=460, voxel=.0015)
        F.part('sole', field([sdf(lambda P, x=x: np.maximum(np.minimum(e2(P[:, 0], P[:, 2], x, .0145, .0222, .0315), e2(P[:, 0], P[:, 2], x, -.004, .0203, .0203)), np.abs(P[:, 1] - .0033) - .0031))]), '#fff4e2', lb, tris=180, voxel=.0014)
    return F
def over_freckles(c, P):
    x, y = P[:, 0], P[:, 1]; fr = P[:, 2] > .03
    for s in (-1, 1):
        for a, b in ((.026, .2715), (.032, .2690), (.0205, .2685)): c = over(c, '#d98054', soft(np.hypot(x - s * a, y - b) - .0010, .0004) * .65 * fr)
    return c

# ═════════ Gấu Trúc Mơ Màng: round sleepy panda librarian, tilted terracotta beret, gold reading glasses, sage bow tie
def gautruc():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .075, 0)), 'head': ('spine', (0, .17, 0)), 'armA': ('spine', (.07, .155, 0)), 'armB': ('spine', (-.07, .155, 0)),
         'legA': ('root', (.038, .07, 0)), 'legB': ('root', (-.038, .07, 0)), 'mouth': ('head', (0, .245, .116)), 'eyes': ('head', (0, .288, .108))}
    F = Fig('gautruc', J); W, W1, K, K1 = '#fffaf0', '#eedfce', '#4a4050', '#2e2734'
    fur = lambda a, b, seed=2: (lambda P, n: mix(a, b, ss(nz3(P * np.array([1, .45, 1]), 150, seed, 2), .1, 1.0) * .38))
    white, black = fur(W, W1), fur(K, '#6c6076', 4)
    def fuzz(P): return .0007 * nz3(P * np.array([1, .5, 1]), 170, 6, 2)
    def head_c(P, n):
        c = white(P, n); x, y = P[:, 0], P[:, 1]; k = black(P, n); fr = P[:, 2] > .03
        for s in (-1, 1):
            d = np.minimum(e2(x, y, s * .0455, .2800, .0315, .0290, s * -32), e2(x, y, s * .0600, .2640, .0215, .0190, s * -40)) + .0007 * nz3(P, 190, 3, 1)
            a = (soft(d, .0011) * fr)[:, None]; c = c * (1 - a) + k * a
            c = over(c, '#f994a0', np.exp(-(((x - s * .083) / .0165) ** 2 + ((y - .2430) / .0105) ** 2)) * .85 * (P[:, 2] > .02))
        c = over(c, '#8a6f76', soft(seg2(x, y, [(0, .2475), (0, .2395)], .0009), .0004) * (P[:, 2] > .09)); return c
    F.part('head', field([ell((0, .286, 0), .122, .111, .110), ell((0, .246, .058), .076, .046, .060), (ell((0, .2470, .0960), .036, .0245, .0270), .02)], k=.03, disp=fuzz), head_c, tris=1900, density=1.25, tint=(.72, .60, .66), voxel=.0023)
    for s in (-1, 1):
        F.part('ear', field([ell(M(s, (.089, .378, -.012)), .0360, .0350, .0230)], carve=[ell(M(s, (.090, .378, .016)), .0225, .0225, .0130)], kc=.006, disp=fuzz), lambda P, n, s=s: over(black(P, n), '#a98a98', soft(np.hypot(P[:, 0] - s * .090, P[:, 1] - .378) - .019, .002) * (P[:, 2] > -.004) * .8), tris=420)
    F.part('nose', field([ell((0, .2545, .1235), .0125, .0082, .0080)]), lambda P, n: over(np.tile(hexrgb('#3a2e38'), (len(P), 1)), '#ffffff', soft(e2(P[:, 0], P[:, 1], -.0035, .2580, .0042, .0018), .0006) * .85), tris=200, voxel=.0012, density=1.6)
    eye_parts(F, .0455, .2825, .0160, .0182, '#33211f', '#7c4c2c', '#f3b45c', ink='#241c26', lash=False, rim='#fff6e4', lift=.0016, bulge=.0016)
    # sleepy upper lids and little brow tufts
    for s in (-1, 1):
        F.decal('lid', 'head', lambda x, y, s=s: np.maximum(e2(x, y, s * .0455, .2825, .0190, .0212), (.2945 - s * (x - s * .0455) * .17) - y), lambda P, n, s=s: over(black(P, n), '#241c26', soft(np.abs((.2945 - s * (P[:, 0] - s * .0455) * .17) - P[:, 1]) - .0011, .0004)), lift=.0040, bone='eyes', tris=200, density=1.6, box=((s * .0455 - .024, .280, .05), (s * .0455 + .024, .310, .14)))
    mouth_part(F, .2360, .0115, .0066, inside='#8e3a44', tongue='#f59aa0', ink='#4a3038')
    G = []
    for s in (-1, 1):
        G += ring((s * .0465, .2820, .1235), .0268, .0021, 'z', 28); G += [cap(M(s, (.0725, .2850, .1210)), M(s, (.1130, .2960, .0400)), .0017)]
    G += tube([(-.0200, .2850, .1245), (0, .2890, .1290), (.0200, .2850, .1245)], .0021)
    F.part('glasses', field(G), lambda P, n: mix('#d99a2c', '#ffeaa6', ss(n[:, 1] * .8 + n[:, 2] * .3, -.1, .95)), tris=900, voxel=.0013, density=.8, cull=False, occl=False, ao=0)
    # beret: soft, tilted, with a band and a stalk
    Rb = rotm((-8, 0, -11)); bc = np.array([.014, .384, -.012])
    def bq(P): return (P - bc) @ Rb
    def ber(P): q = bq(P); r = np.hypot(q[:, 0], q[:, 2]); a = np.arctan2(q[:, 0], q[:, 2]); return e2(r, q[:, 1], 0, .0150, .1010 + .004 * np.sin(a * 3 + 1), .0300 + .004 * np.sin(a * 2)) * .9
    F.part('beret', field([sdf(ber), (sdf(lambda P: (lambda q: np.maximum(np.abs(np.hypot(q[:, 0], q[:, 2]) - .0790) - .0050, np.abs(q[:, 1] + .0060) - .0100))(bq(P))), .010), (cap(tuple(bc + Rb @ np.array([0, .040, 0])), tuple(bc + Rb @ np.array([.004, .057, 0])), .0048, .0040), .006)], k=.01),
           lambda P, n: (lambda q: over(over(mix('#e2703f', '#b9482c', ss(nz3(P, 36, 7, 3), -.1, 1.) * .45), '#ff9d6a', ss(n[:, 1], .5, 1) * .35 * ss(nz3(P, 20, 3), -.4, .6)), '#8c3826', soft(np.abs(q[:, 1] + .0025) - .0010, .0005) * (np.hypot(q[:, 0], q[:, 2]) < .0870)))(bq(P)), tris=900, voxel=.0022)
    F.part('beretbadge', field([sdf(lambda P: (lambda q: np.maximum(_poly2(q[:, 0] - .044, q[:, 1] - .0150), np.abs(q[:, 2] - .0880) - .014))(bq(P)))], clip=lambda P: ber(P) - .0022), lambda P, n: mix('#f4b63a', '#fff0b0', ss(n[:, 1], -.2, .9)), tris=120, voxel=.0010, cull=False)
    # body
    def body_c(P, n): c = white(P, n); a = soft(.1430 + .0065 * np.cos(np.arctan2(P[:, 0], P[:, 2]) * 2) + .0012 * nz3(P, 200, 4) - P[:, 1], .0012)[:, None]; return c * (1 - a) + black(P, n) * a
    F.part('body', field([ell((0, .114, .001), .0830, .0680, .0740), ell((0, .155, 0), .0700, .0360, .0600), ball((0, .19, 0), .050)], k=.03, disp=fuzz), body_c, 'spine', tris=1200, tint=(.72, .60, .66), voxel=.0023)
    F.part('bowtie', field([bow((0, .1775, .0665), .0330, .0215, .0085, tails=False)], k=.005), lambda P, n: over(mix('#4f9a7c', '#8fd0a8', ss(n[:, 1] + n[:, 2] * .3, -.2, 1) * .8), '#fff4d8', soft(np.hypot((P[:, 0] * 90 % 1 - .5) / 90, (P[:, 1] * 90 % 1 - .5) / 90) - .0016, .0004) * .9), 'spine', tris=520, voxel=.0014, density=1.3, cull=False)
    for s, b in ((1, 'armA'), (-1, 'armB')):
        F.part('arm', field([cap(M(s, (.068, .156, 0)), M(s, (.090, .128, .014)), .0300, .0265), cap(M(s, (.090, .128, .014)), M(s, (.090, .104, .034)), .0265, .0270), (ell(M(s, (.074, .108, .050)), .0105, .0120, .0110), .008)], k=.012, disp=fuzz), black, b, tris=700, tint=(.6, .52, .66), voxel=.0022, occl=False)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x = s * .041
        def paw(P, n, x=x):
            c = black(P, n); y, z = P[:, 1] - .024, P[:, 2]; u = P[:, 0] - x; a = soft(e2(u, y, 0, -.004, .0135, .0105), .0006) * (n[:, 2] > .25)
            for k in (-1, 0, 1): a = np.maximum(a, soft(e2(u, y, k * .0115, .0130 - abs(k) * .003, .0044, .0052), .0006) * (n[:, 2] > .1))
            return over(c, '#f7a9b4', a)
        F.part('leg', field([ell((x, .046, .002), .0345, .0440, .0340), ell((x, .0215, .0250), .0350, .0245, .0360)], k=.018, disp=fuzz, clip=lambda P: -P[:, 1]), paw, b, tris=700, tint=(.6, .52, .66), voxel=.0022, occl=False)
    F.part('tail', field([ball((0, .080, -.074), .0190)], disp=fuzz), black, 'spine', tris=140)
    return F
def _poly2(x, y, R=.0078, r=.0040):
    from claylib import _poly_sdf, star
    return _poly_sdf(np.stack([x, y], 1), star(R, r))

# ═════════ Sao Ước: a soft wishing star
def sao():
    J = {b: (None if b == 'root' else 'root', (0, 0, 0)) for b in BONES}
    F = Fig('sao', J, tex=512); F.J = J
    pts = np.array(star(.0900, .0500)) * np.array([1, 1])
    from claylib import _poly_sdf
    def st(P):
        d = _poly_sdf(P[:, :2], pts); d = d + .010; dz = np.abs(P[:, 2]); th = .0090 + .021 * np.sqrt(np.clip(-d / .045, 0, 1)); w = np.stack([d, dz - th], 1)
        return (np.linalg.norm(np.maximum(w, 0), axis=1) + np.minimum(w.max(1), 0) - .0100) * .8
    def c(P, n):
        d = _poly_sdf(P[:, :2], pts); x, y = P[:, 0], P[:, 1]; k = mix('#ffd84a', '#fff2a8', ss(y - x * .4, -.03, .09) * .8); k = mix(k, '#f8a52c', ss(d, -.016, .001) * .85); k = over(k, '#fff8d0', soft(e2(x, y, -.030, .038, .014, .0045, 34), .003) * .8)
        fr = P[:, 2] > 0
        for s in (-1, 1): k = over(k, '#ff8f7c', np.exp(-(((x - s * .0385) / .0092) ** 2 + ((y + .0120) / .0058) ** 2)) * .8 * fr)
        return k
    F.part('head', field([sdf(st)]), c, 'root', tris=1500, voxel=.0018, tint=(.95, .66, .42), density=1.2, box=((-.105, -.10, -.05), (.105, .105, .05)))
    eye_parts(F, .0215, .0045, .0092, .0135, '#3a2418', '#7a4a24', '#ffb84e', ink='#3a2418', lash=False, lift=.0010, bulge=.0012)
    mouth_part(F, -.0135, .0085, .0060, inside='#a03c34', tongue='#ff9a86', ink='#7a3020')
    for p in F.parts[1:]: p['bone'] = 'root'
    return F
# ═════════ Nồi Lốc Cốc: a round hammered-copper pot. The lid is the "head" joint (it hops and rattles), the face is on the belly, the two handles are the arms
def noi():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .045, 0)), 'head': ('spine', (0, .212, 0)), 'armA': ('spine', (.112, .165, .006)), 'armB': ('spine', (-.112, .165, .006)),
         'legA': ('root', (.046, .050, 0)), 'legB': ('root', (-.046, .050, 0)), 'mouth': ('spine', (0, .108, .118)), 'eyes': ('spine', (0, .148, .112))}
    F = Fig('noi', J); C0, C1, C2, HI = '#ea8a4a', '#c25a34', '#8c3a30', '#ffe0ac'; BR, BR1, BRH = '#f0b64c', '#b87a2c', '#fff0b4'; NAVY = '#3f87ae'
    PR = curve([(0, .030, 0), (.060, .031, 0), (.094, .050, 0), (.119, .088, 0), (.1235, .128, 0), (.114, .168, 0), (.100, .194, 0), (.097, .210, 0)], 5); pr = np.array([(a, b) for a, b, _ in PR])
    def belly(P):   # distance to the turned body (radius as a function of height)
        r = np.hypot(P[:, 0], P[:, 2] / .97); R = np.interp(P[:, 1], pr[1:, 1], pr[1:, 0]); return np.maximum(np.maximum((r - R) * .84, P[:, 1] - .210), .031 - P[:, 1])
    def ham(P):     # hammer marks, none on the face
        ph = np.arctan2(P[:, 0], P[:, 2]); face = np.exp(-((ph / .95) ** 2 + ((P[:, 1] - .135) / .055) ** 2) ** 2); u = ph * 11; v = P[:, 1] * 95; row = np.floor(v); du = (u / 1.0 + .5 * (row % 2)) % 1 - .5; dv = v % 1 - .5
        return -.0011 * np.clip(1 - (du * du + dv * dv) * 5.5, 0, 1) * (1 - face)
    def copper(P, n, a=C0, b=C1, d=C2):
        c = mix(a, b, ss(nz3(P, 26, 5, 3), -.2, 1.0) * .45); c = mix(c, d, ss(-n[:, 1], .05, .95) * .55); ph = np.arctan2(P[:, 0], P[:, 2]); g = np.exp(-(((ph + .95) / .16) ** 2)) * ss(P[:, 1], .07, .11) * ss(-P[:, 1], -.200, -.165); c = over(c, HI, g * .72)
        u = ph * 11; v = P[:, 1] * 95; du = (u + .5 * (np.floor(v) % 2)) % 1 - .5; dv = v % 1 - .5; h = du * du + dv * dv; face = np.exp(-((ph / .95) ** 2 + ((P[:, 1] - .135) / .055) ** 2) ** 2); c = over(c, '#ffc080', ss(-h, -.10, -.02) * ss(dv, -.1, .3) * .34 * (1 - face)); c = over(c, '#8a3c2c', ss(h, .13, .24) * .20 * (1 - face)); c = over(c, '#8c3a30', ss(-P[:, 1], -.085, -.035) * .38)
        g2 = np.exp(-(((ph + .66) / .045) ** 2)) * ss(P[:, 1], .10, .12) * ss(-P[:, 1], -.190, -.170); return over(c, '#fff3dc', g2 * .55)
    def body_c(P, n):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; c = copper(P, n); fr = z > .03; c = mix(c, '#f7ad74', np.exp(-((x / .075) ** 2 + ((y - .135) / .045) ** 2) ** 2) * fr * .55)
        for s in (-1, 1):
            c = over(c, '#ff7f78', np.exp(-(((x - s * .0660) / .0165) ** 2 + ((y - .1140) / .0095) ** 2) * 1.05) * .85 * fr)
            for k in (-1, 0, 1): c = over(c, '#d8505c', soft(seg2(x, y, [(s * .0660 + k * .0060 - .0013, .1110), (s * .0660 + k * .0060 + .0013, .1172)], .0007), .0004) * .5 * fr)
            c = over(c, '#7a3524', soft(seg2(x, y, [(s * .0250, .1845), (s * .0400, .1885), (s * .0560, .1835)], .0026, .0011), .0005) * fr)
        return c
    F.part('body', field([sdf(belly)], disp=ham), body_c, 'spine', tris=2300, density=1.45, tint=(.70, .46, .46), voxel=.0021)
    F.part('rim', field([ring((0, .2085, 0), .0985, .0062, n=40)]), lambda P, n: mix(BR1, mix(BR, BRH, ss(n[:, 1] + n[:, 2] * .3, .1, 1)), ss(n[:, 1], -.7, .3)), 'spine', tris=620, voxel=.0017, cull=False)
    F.part('soup', field([cyl((0, .188, 0), (0, .2035, 0), .094)]), lambda P, n: mix('#8ea0b8', '#dfe8f0', ss(np.hypot(P[:, 0], P[:, 2]) * -1, -.09, -.02)), 'spine', tris=130, voxel=.003, cull=False)
    eye_parts(F, .0400, .1480, .0186, .0232, '#3a201c', '#7c4228', '#ffb45c', ink='#3a1f1e', lash=False, base='body', lift=.0016, bulge=.0016)
    mouth_part(F, .1085, .0165, .0110, inside='#7c2c34', tongue='#f58a80', ink='#6a2a26', base='body')
    F.part('nose', field([ell((0, .1265, .1205), .0085, .0070, .0058)]), lambda P, n: mix(BR, BRH, ss(n[:, 1] + n[:, 2] * .2, .0, 1.0)), 'spine', tris=160, voxel=.0011, density=1.4, cull=False)
    # the lid sits level ON the rim (rim top .2147, lid ring bottom O-.0068): nothing of it dips into the body; a turned wooden knob
    T = rotm((0, 0, 0)); O = np.array([0, .2206, 0]); q_ = lambda P: (P - O) @ T
    def lid(P): q = q_(P); r = np.hypot(q[:, 0], q[:, 2]); d = e2(r, q[:, 1], 0, -.004, .1075, .0470); return np.maximum(d, -.004 - q[:, 1]) * .92
    def lid_c(P, n):
        q = q_(P); r = np.hypot(q[:, 0], q[:, 2]); c = copper(P, n, '#f0a066', '#d0703f'); c = over(c, '#a8512f', soft(np.abs(r - .062) - .0011, .0006)); a = np.arctan2(q[:, 0], q[:, 2]); return over(c, '#fff0d4', np.exp(-(((a + .8) / .22) ** 2 + ((r - .078) / .010) ** 2)) * .75)
    F.part('lid', field([sdf(lid)], disp=lambda P: ham(P) * .6), lid_c, 'head', tris=1000, density=1.1, tint=(.70, .46, .46), voxel=.0021)
    F.part('lidrim', field([sdf(lambda P: (lambda q: np.hypot(np.hypot(q[:, 0], q[:, 2]) - .1065, q[:, 1] + .0010) - .0058)(q_(P)))]), lambda P, n: mix(BR1, mix(BR, BRH, ss(n[:, 1] + n[:, 2] * .3, .1, 1)), ss(n[:, 1], -.7, .3)), 'head', tris=640, voxel=.0017, cull=False)
    w = lambda p: tuple(O + T @ np.array(p, float))
    F.part('stem', field([cap(w((0, .040, 0)), w((0, .054, 0)), .0125, .0095)]), lambda P, n: mix(BR1, BRH, ss(n[:, 1] * .5 + n[:, 2] * .5, -.4, 1)), 'head', tris=180, voxel=.0014, cull=False)
    F.part('knob', field([ell(w((0, .066, 0)), .0205, .0180, .0205)]), lambda P, n: over(mix('#c8483c', '#f07a5c', ss(n[:, 1] + n[:, 2] * .2, -.3, .9)), '#ffe4d0', soft(e2(P[:, 0], P[:, 1], w((0, .066, 0))[0] - .006, w((0, .066, 0))[1] + .008, .0050, .0032, 30), .001) * (P[:, 2] > 0) * .85), 'head', tris=300, voxel=.0014)
    # a checked kitchen cloth tied under the rim: he learns to sneeze into it
    def ck(P, n):
        a = np.arctan2(P[:, 0], P[:, 2]) * 13; b = P[:, 1] * 150; u = (np.sin(a * 1.0) > 0).astype(float); v = (np.sin(b * 1.4) > 0).astype(float); c = mix('#fbfdff', '#7cc0dc', (u + v) * .5); c = over(c, NAVY, u * v); return c * (1 - .12 * ss(-n[:, 1], 0, 1))[:, None]
    F.part('cloth', field([sdf(lambda P: (lambda r, y: np.maximum(np.abs(r - np.interp(y, pr[1:, 1], pr[1:, 0]) - .0022) - .0036, np.abs(y - .1915 + .0025 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 7)) - .0085))(np.hypot(P[:, 0], P[:, 2] / .97), P[:, 1])), (bow((.074, .1850, .084), .034, .023, .0075, yaw=40, rz=-10), .003)], k=.003), ck, 'spine', tris=1300, voxel=.0016, density=1.2, cull=False, occl=False)
    for s, b in ((1, 'armA'), (-1, 'armB')):
        F.part('rivet', field([ell(M(s, (.1135, .1650, .006)), .0080, .0165, .0150)]), lambda P, n: mix(BR1, BRH, ss(n[:, 1], -.4, .9)), 'spine', tris=170, voxel=.0014, cull=False)
        F.part('arm', field([[cap(M(s, (.112, .1660, .006)), M(s, (.1400, .1600, .012)), .0098, .0098), cap(M(s, (.1400, .1600, .012)), M(s, (.1480, .1330, .030)), .0098, .0092), cap(M(s, (.1480, .1330, .030)), M(s, (.1360, .1140, .048)), .0092, .0088)]], k=.010), lambda P, n: mix(BR1, mix(BR, BRH, ss(n[:, 1] + n[:, 2] * .3, .2, 1)), ss(n[:, 1], -.8, .2)), b, tris=520, voxel=.0017, occl=False)
        hd = np.array(M(s, (.1330, .1060, .0540)))
        F.part('hand', field([ell(tuple(hd), .0190, .0180, .0185), (cap(tuple(hd + np.array([-s * .008, .008, .006])), tuple(hd + np.array([-s * .016, .013, .011])), .0074, .0064), .006), ring(tuple(hd + np.array([s * .001, .0135, -.0055])), .0125, .0042)], k=.006), lambda P, n: mix('#fff6e6', '#ecc9a8', ss(-n[:, 1], -.1, 1) * .6), b, tris=520, voxel=.0015, occl=False)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x = s * .047
        F.part('leg', field([cap((x, .052, 0), (x, .022, .004), .0150, .0130)]), lambda P, n: mix(BR1, BRH, ss(n[:, 1] + n[:, 2] * .6, -.4, 1)), b, tris=170, voxel=.0018, occl=False)
        F.part('shoe', field([ell((x, .0150, .014), .0250, .0165, .0320), ell((x, .020, -.004), .0215, .0190, .0200)], k=.012, clip=lambda P: -P[:, 1]), lambda P, n: over(mix(NAVY, '#7cc4e0', ss(n[:, 1], -.1, 1) * .7), '#fff6e6', soft(P[:, 1] - .0058, .0007)), b, tris=460, voxel=.0017)
    return F

# ═════════ Cún Bơ: a butter-coloured puppy who tastes everything; caramel ears, mint neckerchief, a tiny baker's hat
def cunbo():
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .078, 0)), 'head': ('spine', (0, .178, 0)), 'armA': ('spine', (.050, .160, 0)), 'armB': ('spine', (-.050, .160, 0)),
         'legA': ('root', (.029, .078, 0)), 'legB': ('root', (-.029, .078, 0)), 'mouth': ('head', (0, .2245, .122)), 'eyes': ('head', (0, .280, .094))}
    F = Fig('cunbo', J); A, A1, CR, CR1, E0, E1 = '#ffd77c', '#eeb04c', '#fff8e8', '#f0dcb8', '#c47a44', '#8e4e30'
    fur = lambda a, b, seed=2: (lambda P, n: mix(a, b, ss(nz3(P * np.array([1, .45, 1]), 150, seed, 2), .1, 1.0) * .45))
    but, cre = fur(A, A1), fur(CR, CR1, 6); fuzz = lambda P: .0008 * nz3(P * np.array([1, .5, 1]), 165, 6, 2)
    def head_c(P, n):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; c = but(P, n); w = np.maximum(ss(.0130 + .012 * ss(.270 - y, 0, .05) - np.abs(x) + .0015 * nz3(P, 150, 2), -.002, .004) * (z > .02), ss(.0440 - np.hypot(x, (y - .2360) * 1.18) + .0014 * nz3(P, 170, 3), -.002, .003) * (z > .05)); c = c * (1 - w[:, None]) + cre(P, n) * w[:, None]
        for s in (-1, 1):
            c = over(c, '#ff9c8c', np.exp(-(((x - s * .0660) / .0135) ** 2 + ((y - .2460) / .0085) ** 2)) * .85 * (z > .03)); c = over(c, '#b9743c', soft(seg2(x, y, [(s * .0270, .3130), (s * .0370, .3165), (s * .0470, .3135)], .0019, .0009), .0004) * (z > .03))
        return over(c, '#7a4a38', soft(np.minimum(seg2(x, y, [(0, .2440), (0, .2345)], .0008), np.minimum(seg2(x, y, [(0, .2345), (.0090, .2290), (.0190, .2345)], .0010), seg2(x, y, [(0, .2345), (-.0090, .2290), (-.0190, .2345)], .0010))), .0004) * (z > .09))
    F.part('head', field([ell((0, .280, 0), .099, .091, .090), ell((0, .243, .040), .066, .046, .058), (ell((.0165, .2375, .0890), .0240, .0200, .0215), .010), (ell((-.0165, .2375, .0890), .0240, .0200, .0215), .010)], k=.026, disp=fuzz), head_c, 'head', tris=1900, density=1.4, tint=(.80, .60, .52), voxel=.0021)
    F.part('nose', field([ell((0, .2525, .1115), .0135, .0095, .0085)]), lambda P, n: over(np.tile(hexrgb('#4a2c30'), (len(P), 1)), '#ffffff', soft(e2(P[:, 0], P[:, 1], -.0035, .2565, .0044, .0019), .0006) * .85), 'head', tris=220, voxel=.0012, density=1.6)
    eye_parts(F, .0390, .2800, .0158, .0198, '#38211c', '#80502c', '#ffbe64', ink='#33201f', lash=False, lift=.0014, bulge=.0012)
    F.part('tongue', field([ell((0, .2235, .1040), .0100, .0105, .0060)]), lambda P, n: mix('#f6838e', '#dc5a6c', ss(-np.abs(P[:, 0]), -.0013, 0) * .7), 'mouth', tris=150, voxel=.0011, density=1.4)
    for s in (-1, 1):
        F.part('ear', field([cap(M(s, (.066, .343, -.006)), M(s, (.099, .318, .002)), .0200, .0210), ell(M(s, (.1080, .271, .008)), .0205, .0510, .0330, (0, 0, s * 9))], k=.024, disp=lambda P: .0022 * nz3(P * np.array([110, 45, 110]), 1, 4, 2)), lambda P, n: mix(E0, E1, ss(nz3(P * np.array([150, 40, 150]), 1, 7, 2), -.1, .95) * .55), 'head', tris=760, voxel=.0019, tint=(.66, .46, .46))
    # baker's hat, small and tilted
    T = rotm((-6, 0, 12)); O = np.array([-.026, .3600, -.004]); w = lambda p: tuple(O + T @ np.array(p, float))
    F.part('hatband', field([cyl(w((0, 0, 0)), w((0, .026, 0)), .0390, .0400)]), lambda P, n: over(mix('#fffdf8', '#dfe4f0', ss(-n[:, 1], -.1, 1) * .5), '#5aa89a', soft(np.abs(((P - O) @ T)[:, 1] - .0060) - .0032, .0005)), 'head', tris=300, voxel=.0016, tint=(.72, .72, .86))
    F.part('hattop', field([ell(w((.000, .046, .000)), .0380, .0260, .0380)] + [ell(w((.0300 * math.cos(a), .043, .0300 * math.sin(a))), .0230, .0215, .0230) for a in np.linspace(0, 2 * math.pi, 7)[:-1]], k=.007), lambda P, n: mix('#ffffff', '#d8dcec', ss(-n[:, 1] + nz3(P, 40, 3) * .3, -.1, 1.1) * .6), 'head', tris=760, voxel=.0018, tint=(.72, .72, .86))
    def body_c(P, n): c = but(P, n); a = soft(e2(P[:, 0], P[:, 1], 0, .1080, .0360, .0420) + .0012 * nz3(P, 180, 4), .0015)[:, None] * (P[:, 2] > 0)[:, None]; return c * (1 - a) + cre(P, n) * a
    F.part('body', field([ell((0, .114, .001), .0620, .0560, .0540), ell((0, .150, 0), .0520, .0340, .0450), ball((0, .182, 0), .036)], k=.026, disp=fuzz), body_c, 'spine', tris=1100, tint=(.80, .60, .52), voxel=.0021)
    F.part('scarf', field([ring((0, .1775, .004), .0445, .0105), (sdf(lambda P: np.maximum(np.maximum(np.abs(P[:, 0]) - (P[:, 1] - .1330) * .95, P[:, 1] - .1790), np.abs(P[:, 2] - .0560 + (.176 - P[:, 1]) * .02) - .0052) * .8), .006)], k=.004), lambda P, n: over(mix('#5fb8a4', '#a4e0cc', ss(n[:, 1] + n[:, 2] * .3, -.1, 1) * .7), '#fffaf0', soft(np.hypot((P[:, 0] * 75 % 1 - .5) / 75, (P[:, 1] * 75 % 1 - .5) / 75) - .0021, .0004) * .95), 'spine', tris=900, voxel=.0016, density=1.2, cull=False)
    for s, b in ((1, 'armA'), (-1, 'armB')):
        F.part('arm', field([cap(M(s, (.049, .160, 0)), M(s, (.0660, .1330, .014)), .0205, .0185), cap(M(s, (.0660, .1330, .014)), M(s, (.0640, .1130, .0340)), .0185, .0190), (ell(M(s, (.0630, .1080, .0400)), .0205, .0190, .0195), .006)], k=.010, disp=fuzz), lambda P, n: (lambda t: but(P, n) * (1 - t) + cre(P, n) * t)(ss(-P[:, 1] + .0012 * nz3(P, 170, 3), -.1200, -.1160)[:, None]), b, tris=620, voxel=.0019, occl=False)
    for s, b in ((1, 'legA'), (-1, 'legB')):
        x = s * .0315
        def leg(P, n, x=x):
            t = ss(.030 - P[:, 1] + .0012 * nz3(P, 160, 3), -.002, .003)[:, None]; c = but(P, n) * (1 - t) + cre(P, n) * t; u, y, z = P[:, 0] - x, P[:, 1], P[:, 2]
            for k in (-1, 1): c = over(c, '#c89a6c', soft(np.abs(u - k * .0070) - .0007, .0004) * (z > .034) * (y < .022))
            return c
        F.part('leg', field([ell((x, .052, .000), .0275, .0400, .0290), ell((x, .0165, .0180), .0275, .0175, .0330)], k=.016, disp=fuzz, clip=lambda P: -P[:, 1]), leg, b, tris=640, voxel=.0019, occl=False)
    F.part('tail', field([[cap((0, .100, -.048), (.010, .132, -.082), .0140, .0165), cap((.010, .132, -.082), (.004, .164, -.074), .0165, .0085)]], k=.01, disp=lambda P: 1.4 * fuzz(P)), lambda P, n: (lambda t: but(P, n) * (1 - t) + cre(P, n) * t)(ss(P[:, 1] + .004 * nz3(P, 140), .144, .152)[:, None]), 'spine', tris=300, voxel=.0017)
    return F
if __name__ == '__main__':
    for nme in ONLY:
        reset(); f = globals()[nme](); a_ = f.build(f'{OUT}/{nme}.glb'); [snapshot(f'{OUT}/{nme}{az}.png', [a_], elev=6, azim=az, size=560) for az in (-18, 150)]
