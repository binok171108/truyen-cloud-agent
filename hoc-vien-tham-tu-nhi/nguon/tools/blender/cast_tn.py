"""Đội trưởng Kính Lúp (v2) for Học Viện Thám Tử Nhí.
Run: /tmp/bpyenv/venv311/bin/python tools/blender/cast_tn.py -- OUTDIR [kinhlup]
"""
from figlib import *

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = args[0] if args else '/tmp/look'
ONLY = args[1].split(',') if len(args) > 1 else ['kinhlup']
os.makedirs(OUT, exist_ok=True)
M = lambda s, p: (p[0] * s, p[1], p[2])


def metal_gold(a='#f6c248', b='#c8841c', hi='#fff4b8'):
    def f(P, n):
        c = mix(a, b, ss(-n[:, 1], .05, .95) * .62)
        return over(c, hi, ss(n[:, 1] * .65 + n[:, 2] * .45 - n[:, 0] * .25, .42, .96) * .88)
    return f


def kinhlup():
    # Standard 9-bone rig under root for hover character animations
    J = {b: (None if b == 'root' else 'root', (0, 0, 0)) for b in BONES}
    J['armA'] = ('root', (.118, .036, 0))
    J['armB'] = ('root', (-.118, .036, 0))
    J['mouth'] = ('root', (0, .022, .032))
    J['eyes'] = ('root', (0, .064, .032))
    F = Fig('kinhlup', J, tex=1024)
    F.reach = .16
    F.tall = .38
    CY = .056
    BOX = ((-.19, -.21, -.11), (.19, .24, .11))

    # Lens disk ('head' part so eye_parts / mouth_part decals project cleanly onto the glass face)
    def lens_c(P, n):
        x, y = P[:, 0], P[:, 1] - CY
        fr = P[:, 2] > -.002
        r = np.hypot(x, y)
        c = mix('#a8e2fc', '#e2f7ff', ss(y * .7 - x * .4 + .03, -.06, .09))
        c = mix(c, '#7dc4f0', ss(r, .065, .099) * .55)
        # crisp cartoon curved shine on upper-left of lens
        sh1 = soft(np.abs(np.hypot(x + .018, y - .016) - .062) - .0075, .0022) * (x < -.012) * (y > .012) * fr
        sh2 = soft(np.hypot(x + .056, y - .002) - .0075, .0020) * fr
        c = over(c, '#ffffff', np.maximum(sh1, sh2) * .78)
        # rosy cheeks
        for s in (-1, 1):
            c = over(c, '#ff98a8', np.exp(-(((x - s * .048) / .015) ** 2 + ((y + .016) / .0095) ** 2)) * .78 * fr)
            # cheerful rounded eyebrows
            c = over(c, '#563c88', soft(seg2(x, y, [(s * .018, .042), (s * .034, .048), (s * .048, .042)], .0032, .0014), .0008) * fr)
        return c

    F.part('head', field([ell((0, CY, 0), .098, .098, .029)]), lens_c, 'root',
           tris=1600, voxel=.0022, density=1.35, box=BOX, tint=(.82, .92, 1.0))

    # Eyes & animated smile on the lens front
    eye_parts(F, .031, CY + .012, .0165, .0205, '#2b2348', '#52469a', '#a8d4ff',
              ink='#2c2444', lash=False, rim='#ffffff', lift=.0014, bulge=.0018)
    mouth_part(F, CY - .025, .016, .010, inside='#9a3c52', tongue='#ff9aa4', ink='#58346e')

    # Outer plump golden brass rim
    F.part('rim', field([
        ring((0, CY, 0), .106, .0175, axis='z', n=40),
        ell((0, CY - .108, 0), .022, .014, .020),
    ], k=.006), metal_gold('#f6c24a', '#c9821e', '#fff2b0'), 'root',
        tris=1600, voxel=.0021, box=BOX, tint=(1.0, .86, .58))

    # Wooden handle with violet detective collar & rounded pommel
    F.part('collar', field([
        cap((0, -.054, 0), (0, -.092, 0), .0235, .0225),
        ring((0, -.052, 0), .024, .0060, n=28),
    ], k=.003), lambda P, n: over(
        mix('#8a6fc4', '#5f449c', ss(-n[:, 1], .1, 1) * .55),
        '#f6c84e',
        soft(np.abs(P[:, 1] + .052) - .0065, .0012)
    ), 'root', tris=580, voxel=.0018, box=BOX)

    F.part('handle', field([
        cap((0, -.090, 0), (0, -.162, 0), .020, .024),
        ball((0, -.165, 0), .0255),
    ], k=.006), lambda P, n: mix(
        '#c98d56', '#8d5330',
        ss(nz3(P * np.array([1.2, .25, 1.2]), 80, 5, 2), -.2, .9) * .55 + ss(-n[:, 0] * .4 - n[:, 1] * .5, .1, 1) * .3
    ), 'root', tris=780, voxel=.0019, box=BOX)

    # Jaunty purple & gold detective cap tilted slightly on top-right of the golden rim
    Rm = rotm((6, 0, -15))
    c0 = np.array([.026, .162, .002])

    def cap_sdf(P):
        q = (P - c0) @ Rm
        crown = ell((0, .016, 0), .054, .034, .052)['sdf'](q)
        band = np.maximum(np.hypot(q[:, 0], q[:, 2]) - .055, np.abs(q[:, 1] - .002) - .010)
        # cute front-curved visor
        vis = ell((0, -.004, .048), .040, .009, .028, (14, 0, 0))['sdf'](q)
        btn = ball((0, .049, 0), .010)['sdf'](q)
        return smin(smin(smin(crown, band, .004), vis, .004), btn, .003)

    def cap_col(P, n):
        q = (P - c0) @ Rm
        y = q[:, 1]
        c = mix('#8a6fc4', '#5c4296', ss(-n[:, 1], .0, .9) * .55)
        # subtle warm plaid stripe on crown
        st = (np.abs(np.sin(q[:, 0] * 110)) < .16) | (np.abs(np.sin(q[:, 2] * 110)) < .16)
        c = over(c, '#a890de', (st & (y > .011)).astype(float) * .45)
        # gold band & button
        c = over(c, '#f6c84e', soft(np.abs(y - .002) - .0095, .0014) * (q[:, 2] < .058))
        c = over(c, '#f6c84e', soft(np.hypot(q[:, 0], q[:, 2]) - .012, .002) * (y > .041))
        # darker visor
        c = over(c, '#563c88', soft(-(q[:, 2] - .040), .004) * soft(y - .006, .002))
        return c

    F.part('mu', field([sdf(cap_sdf)]), cap_col, 'root',
           tris=900, voxel=.0020, box=((-0.09, .11, -.09), (.13, .24, .11)), ao=.65)

    # Cute little mitten arms so wave / cheer / pointAt / clap animate clearly
    for s, b in ((1, 'armA'), (-1, 'armB')):
        F.part('tay', field([
            cap(M(s, (.118, .036, .002)), M(s, (.148, .022, .016)), .0105, .0095),
            ball(M(s, (.154, .019, .020)), .0155),
            ball(M(s, (.147, .030, .028)), .0070),
        ], k=.006), lambda P, n, s=s: over(
            mix('#f6c24a', '#c9821e', ss(-n[:, 1], 0, 1) * .5),
            '#fffaf0',
            ss(np.abs(P[:, 0]) - .136, -.002, .003) * .9
        ), b, tris=400, voxel=.0016, box=BOX, occl=False)

    # Keep decals & parts attached to root for hover mascot
    for p in F.parts:
        if p['bone'] == 'head':
            p['bone'] = 'root'
    return F


if __name__ == '__main__':
    for nme in ONLY:
        reset()
        f = globals()[nme]()
        arm = f.build(f'{OUT}/{nme}.glb')
        for k, az in enumerate((-20, 32, 95, 165)):
            snapshot(f'{OUT}/{nme}_{k}.png', [arm], size=420, elev=10, azim=az)
