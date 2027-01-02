"""Cún (chapter 2): the long-eared country dog on four legs. Joint names and rest positions as before: arms = front legs."""
from figlib import *
def cun(path):
    J = {'root': (None, (0, 0, 0)), 'spine': ('root', (0, .128, 0)), 'head': ('spine', (0, .172, .088)), 'armA': ('spine', (.036, .126, .07)), 'armB': ('spine', (-.036, .126, .07)),
         'legA': ('root', (.038, .128, -.068)), 'legB': ('root', (-.038, .128, -.068)), 'mouth': ('head', (0, .176, .19)), 'eyes': ('head', (0, .216, .16))}
    F = Fig('cun', J); F.k = .62; A, D, C, C1 = '#dd9552', '#a35d33', '#fff3dc', '#ead0ac'
    def coat(P, n, a=A, d=D):       # combed fur: strokes run back along the body and down the legs
        s = nz3(P * np.array([230, 90, 60]), 1, 5, 2); return mix(a, d, ss(s, -.1, .9) * .42)
    def cream(P, n): return mix(C, C1, ss(nz3(P * np.array([230, 90, 90]), 1, 8, 2), 0, .9) * .5)
    def fuzz(P): return .0016 * nz3(P * np.array([150, 70, 50]), 1, 3, 2)
    def body_c(P, n):
        y, z = P[:, 1], P[:, 2]; c = coat(P, n); sad = ss(y + .012 * nz3(P, 60, 2), .150, .168) * ss(-np.abs(z + .02), -.085, -.05); c = c * (1 - sad[:, None] * .75) + mix(D, '#7c4428', ss(nz3(P * np.array([230, 90, 60]), 1, 6, 2), 0, 1) * .5) * sad[:, None] * .75
        w = np.maximum(ss(.108 - y + .004 * nz3(P, 120, 4), -.004, .006), ss(z - .078 + (y - .13) * .5 + .004 * nz3(P, 120, 9), -.003, .006) * ss(.036 - np.abs(P[:, 0]), -.004, .008)); return c * (1 - w[:, None]) + cream(P, n) * w[:, None]
    F.part('body', field([ell((0, .132, -.005), .0540, .0480, .1000), ell((0, .142, .050), .0500, .0520, .0500), ell((0, .136, -.065), .0505, .0465, .0450), ell((0, .134, .080), .0400, .0460, .0300), cap((0, .15, .070), (0, .190, .112), .0370, .0340)], k=.03, disp=fuzz), body_c, 'spine', tris=1900, voxel=.0019)
    def head_c(P, n):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; c = coat(P, n); w = np.maximum(ss(.0095 + .010 * ss(.232 - y, 0, .05) - np.abs(x) + .002 * nz3(P, 160, 2), -.002, .004) * (z > .10), ss(.0320 - np.hypot(x, (y - .186) * 1.05) + .0015 * nz3(P, 180, 3), -.002, .003) * (z > .150)); c = c * (1 - w[:, None]) + cream(P, n) * w[:, None]
        for s in (-1, 1): c = over(c, '#fff3dc', soft(e2(x, y, s * .0230, .2435, .0072, .0036, s * -14), .0008) * (z > .12)); c = over(c, '#f79a88', np.exp(-(((x - s * .0345) / .0080) ** 2 + ((y - .1960) / .0050) ** 2)) * .75 * (z > .13))
        return over(c, '#7a5244', soft(np.minimum(seg2(x, y, [(0, .191), (0, .1835)], .0006), np.minimum(seg2(x, y, [(0, .1835), (.006, .1800), (.0125, .1835)], .0007), seg2(x, y, [(0, .1835), (-.006, .1800), (-.0125, .1835)], .0007))), .0004) * (z > .18))
    F.part('head', field([ell((0, .2130, .1330), .0500, .0470, .0460), ell((0, .1905, .1720), .0275, .0225, .0330), (ell((.014, .185, .186), .0150, .0125, .0140), .01), (ell((-.014, .185, .186), .0150, .0125, .0140), .01)], k=.02, disp=lambda P: .4 * fuzz(P)), head_c, 'head', tris=1700, density=1.7, voxel=.0015)
    for s in (-1, 1):
        F.part('ear', field([cap((s * .036, .243, .122), (s * .0535, .212, .124), .0110, .0140), ell((s * .0560, .180, .126), .0125, .0350, .0265, (0, 0, s * 4))], k=.02, disp=lambda P: .0022 * nz3(P * np.array([120, 40, 170]), 1, 4, 2)), lambda P, n: mix('#a4603a', '#6e3d28', ss(nz3(P * np.array([160, 40, 200]), 1, 7, 2), -.1, .9) * .6), 'head', tris=700, voxel=.0016)
    F.part('nose', field([ell((0, .2000, .2045), .0118, .0085, .0085)]), lambda P, n: over(np.tile(hexrgb('#35262a'), (len(P), 1)), '#ffffff', soft(e2(P[:, 0], P[:, 1], -.003, .2040, .0040, .0016), .0006) * .85), 'head', tris=200, voxel=.0011, density=1.6)
    eye_parts(F, .0225, .2195, .0112, .0140, '#33201c', '#7e4a2c', '#ffb968', ink='#2c1c1c', lash=False, lift=.0012)
    F.part('tongue', field([ell((0, .1745, .1970), .0085, .0085, .0050)]), lambda P, n: mix('#f4808c', '#d9566a', ss(-np.abs(P[:, 0]), -.0012, 0) * .7), 'mouth', tris=140, voxel=.001, density=1.4)
    F.part('collar', field([[cap((.0465 * math.cos(a), .1600 + .010 * math.sin(a), .0920 + .0420 * math.sin(a)), (.0465 * math.cos(b), .1600 + .010 * math.sin(b), .0920 + .0420 * math.sin(b)), .0052) for a, b in zip(np.linspace(0, 2 * math.pi, 29)[:-1], np.linspace(0, 2 * math.pi, 29)[1:])]]), '#e4564a', 'head', tris=420, voxel=.0014)
    F.part('tag', field([ell((0, .1600, .1370), .0085, .0088, .0036)]), lambda P, n: mix('#e0a030', '#ffeaa0', ss(n[:, 1] + n[:, 2] * .4, -.1, 1)), 'head', tris=160, voxel=.001, cull=False)
    leg = lambda P, n: (lambda t: coat(P, n) * (1 - t) + cream(P, n) * t)(ss(.046 - P[:, 1] + .006 * nz3(P, 120, 3), -.004, .006)[:, None])
    for s, a, b in ((1, 'armA', 'legA'), (-1, 'armB', 'legB')):
        toes = lambda P, n, x, z0: leg(P, n) * (1 - (ss(np.sin((P[:, 0] - x) * 400 + 1.57), .90, 1.0) * ss(P[:, 2] - z0, .006, .012) * (P[:, 1] < .018) * .35)[:, None])
        F.part('fleg', field([cap((s * .034, .122, .070), (s * .036, .065, .075), .0215, .0170), cap((s * .036, .065, .075), (s * .035, .018, .079), .0170, .0155), ell((s * .035, .0130, .0890), .0195, .0130, .0235)], k=.012, disp=fuzz, clip=lambda P: -P[:, 1]), lambda P, n, x=s * .035: toes(P, n, x, .089), a, tris=620, voxel=.0017, occl=False)
        F.part('hleg', field([ell((s * .038, .118, -.066), .0290, .0360, .0330), cap((s * .040, .100, -.070), (s * .042, .070, -.090), .0230, .0170), cap((s * .042, .070, -.090), (s * .038, .020, -.080), .0170, .0150), ell((s * .038, .0130, -.0690), .0195, .0130, .0235)], k=.014, disp=fuzz, clip=lambda P: -P[:, 1]), lambda P, n, x=s * .038: toes(P, n, x, -.069), b, tris=700, voxel=.0017, occl=False)
    F.part('tail', field([[cap((0, .152, -.098), (0, .190, -.128), .0140, .0175), cap((0, .190, -.128), (0, .226, -.119), .0175, .0080)]], k=.01, disp=lambda P: 1.4 * fuzz(P)), lambda P, n: (lambda t: coat(P, n) * (1 - t) + cream(P, n) * t)(ss(P[:, 1] + .006 * nz3(P, 140), .196, .206)[:, None]), 'spine', tris=360, voxel=.0017)
    return F.build(path)
if __name__ == '__main__': reset(); cun(sys.argv[-1])
