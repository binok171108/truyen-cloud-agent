"""Sculpted props for Chapter 3: Vụ Án Chiếc Áo Mưa (Round 2 polish)."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('cap', elev=18, azim=-26)
def cap_hoc():
    """Coral-peach & cream school backpack with teal side pocket, straps and prominent star button."""
    body = [
        box((0, .155, 0), .138, .152, .080, .038),
        box((0, .106, .074), .106, .072, .032, .022),
    ]
    flap = [box((0, .250, .034), .132, .048, .064, .030, (14, 0, 0))]
    pocket = [
        lathe(curve([(0, .052), (.054, .052), (.056, .134), (.046, .136), (.044, .064), (0, .064)], 2), (.172, 0, .005)),
    ]
    straps = [
        cap((-.075, .275, -.074), (-.088, .060, -.092), .018, .016),
        cap((.075, .275, -.074), (.088, .060, -.092), .018, .016),
        ring((0, .312, -.018), .036, .009, axis='z', n=18, a0=0, a1=180),
    ]
    star_btn = [extr(star(.028, .013), .014, (0, .196, .106))]
    ob = sculpt('cap', [
        (body, '#ec8470'),
        (flap, '#fff4dc'),
        (pocket, '#4a88a6'),
        (straps, '#3c80a6'),
        (star_btn, '#f4c04c'),
    ], voxel=.0052, tris_max=1550, clay_amp=.0004)
    return [ob]


@P('aomua', elev=22, azim=-24)
def aomua():
    """Soft, rounded folded yellow raincoat with hood peak, reflector band, teal snaps & coral pocket."""
    coat_c = lambda P, n: mix(
        mix('#f6c846', '#e4aa34', ss(-n[:, 1] + n[:, 0] * .2, -.15, .85) * .42),
        '#fff6de',
        ss(-(np.abs(P[:, 1] - .044) - .009), -.003, .003),
    )
    # Pillow-like soft folded layers using squashed ellipsoids & rounded cylinders
    lower = [
        ell((0, .042, 0), .136, .042, .104),
        cap((-.095, .042, .052), (.095, .042, .052), .040, .040),
        cap((-.095, .042, -.052), (.095, .042, -.052), .040, .040),
    ]
    upper = [
        ell((-.012, .092, -.008), .104, .030, .076, (3, 6, -3)),
        ell((.026, .122, -.016), .066, .032, .054, (14, -8, 6)),
    ]
    snaps = [
        ball((0, .092, .064), .012),
        ball((-.052, .056, .090), .011),
        ball((.052, .056, .090), .011),
    ]
    pocket = [box((.068, .046, .078), .032, .022, .016, .012)]
    ob = sculpt('aomua', [
        (lower + upper, coat_c),
        (snaps, '#458a88'),
        (pocket, '#ec8268'),
    ], voxel=.0038, tris_max=1350, clay_amp=.0004, ao=.20)
    return [ob]


@P('aomua_treo', elev=14, azim=-18)
def aomua_treo():
    """Yellow hooded raincoat hanging cleanly on a wooden coat hanger whose hook rises visibly above the hood."""
    coat_c = lambda P, n: mix(
        mix(
            mix('#f6c846', '#e0a630', ss(-n[:, 1] + n[:, 0] * .25, -.1, .85) * .42),
            '#fff6de',
            ss(-(np.abs(P[:, 1] - .20) - .016), -.004, .004),
        ),
        '#d49828',
        ss(-(np.abs(P[:, 0]) - .012), -.003, .003) * (P[:, 2] > .068) * (P[:, 1] < .50) * (P[:, 1] > .06),
    )
    # Prominent wooden hanger rising clearly above the hood so it hooks over the drying bar
    hanger = [
        ring((0, .705, 0), .032, .0085, axis='z', n=20, a0=-20, a1=210),
        cap((0, .668, 0), (0, .640, 0), .010, .010),
        cap((0, .635, 0), (-.165, .535, 0), .012, .010),
        cap((0, .635, 0), (.165, .535, 0), .012, .010),
    ]
    body = [
        lathe(curve([(0, .04), (.215, .04), (.202, .18), (.162, .38), (.142, .52), (.072, .555), (0, .555)], 3), (0, 0, 0), n=28, kz=.58),
    ]
    sleeves = [
        cap((-.122, .490, 0), (-.254, .302, .016), .062, .048),
        cap((.122, .490, 0), (.254, .302, .016), .062, .048),
    ]
    hood = [
        ell((0, .582, -.026), .088, .070, .078, (-10, 0, 0)),
        ring((0, .568, .032), .060, .015, axis='z', n=20, a0=-10, a1=190),
    ]
    buttons = [ball((0, y, .106), .016) for y in (.450, .360, .270, .180)]
    pockets = [
        box((-.102, .195, .094), .044, .038, .018, .012),
        box((.102, .195, .094), .044, .038, .018, .012),
    ]
    ob = sculpt('aomua_treo', [
        (hanger, '#a87854'),
        (body + sleeves + hood, coat_c),
        (buttons, '#3c80a6'),
        (pockets, '#ec8268'),
    ], voxel=.0052, tris_max=1900, clay_amp=.0004, ao=.20)
    return [ob]


@P('maugiay', elev=18, azim=-10)
def maugiay():
    """Detective clue note tilted slightly upward: crisp blue-pen sun, cloud, raindrops + complete brown coffee ring."""
    rot_p = (-20, 0, 0)
    card = [box((0, .105, 0), .138, .104, .007, .005, rot_p)]
    base = [box((0, .012, -.028), .086, .012, .028, .006)]

    ang = math.radians(-20)
    ca, sa = math.cos(ang), math.sin(ang)
    def fp(u, v, w=.0115):
        return (u, .105 + v * ca - w * sa, v * sa + w * ca)

    # Blue-pen sun (top-left) + rays
    sun_parts = [ell(fp(-.074, .048), .024, .024, .006, rot_p)]
    for k in range(8):
        a = k * math.pi / 4
        sun_parts.append(cap(fp(-.074 + math.cos(a) * .030, .048 + math.sin(a) * .030),
                             fp(-.074 + math.cos(a) * .042, .048 + math.sin(a) * .042), .0042, .0034))
    # Blue-pen fluffy cloud (center-right-top)
    cloud_parts = [
        ell(fp(.022, .042), .030, .020, .006, rot_p),
        ell(fp(.052, .036), .024, .017, .006, rot_p),
        ell(fp(-.008, .034), .022, .015, .006, rot_p),
        box(fp(.022, .026), .046, .012, .006, .004, rot_p),
    ]
    # Blue-pen raindrops falling underneath cloud
    drops = [
        ell(fp(u, v), .0065, .0115, .006, (rot_p[0], 0, 12))
        for u, v in ((-.012, -.005), (.014, -.018), (.038, -.002), (.002, -.042), (.028, -.046), (.054, -.028))
    ]
    # Complete brown coffee cup ring stain lifted clearly off paper plane so zero gaps
    ring_pts = [fp(.082 + math.cos(a) * .027, -.048 + math.sin(a) * .027, .0105) for a in np.linspace(0, 2 * math.pi, 22, endpoint=False)]
    coffee_ring = [cap(ring_pts[i], ring_pts[(i + 1) % len(ring_pts)], .0065) for i in range(len(ring_pts))]
    coffee_smudge = [ell(fp(.098, -.070, .010), .009, .0065, .005, rot_p)]
    wave = [cap(fp(-.105, -.016), fp(-.050, -.016), .0040, .0036)]

    ob = sculpt('maugiay', [
        (base, '#b88c64'),
        (card, '#fbf4e4'),
        (sun_parts, '#3c7eb4'),
        (cloud_parts + drops + wave, '#4584b8'),
        (coffee_ring + coffee_smudge, '#7a523c'),
    ], voxel=.0026, tris_max=2000, clay_amp=.0001, ao=.10)
    return [ob]


@P('coccafe', elev=20, azim=-24)
def coccafe():
    """Ba's morning ceramic coffee mug on a saucer with a smooth painted blue band."""
    saucer = [lathe(curve([(0, 0), (.056, 0), (.082, .016), (.078, .020), (.048, .010), (0, .010)], 2))]
    mug = [lathe(curve([(0, .010), (.040, .010), (.046, .024), (.046, .098), (.039, .098), (.039, .022), (0, .022)], 2))]
    handle = [ring((.046, .062, 0), .024, .007, axis='z', n=18, a0=-78, a1=78)]
    coffee = [cyl((0, .022, 0), (0, .086, 0), .039, .040, n=18)]
    mug_c = lambda P, n: mix('#f4e8d4', '#3c80a6', ss(-(np.abs(P[:, 1] - .058) - .009), -.003, .003) * (np.hypot(P[:, 0], P[:, 2]) > .042))
    ob = sculpt('coccafe', [
        (saucer + handle, '#f4e8d4'),
        (mug, mug_c),
        (coffee, '#6e4836'),
    ], voxel=.0034, tris_max=920, clay_amp=.00015, ao=.20)
    return [ob]


def _make_umbrella(name, c_main, c_stripe='#fff6ea', tilt=(16, 0, 10)):
    """Open cheerful striped umbrella whose shaft and hook align strictly along the exact canopy axis."""
    R = rotm(tilt)
    c0 = np.array([0.0, 0.56, 0.0])
    def wp(v):
        return tuple(c0 + R @ np.asarray(v, float))

    dom = [lathe(curve([(0, .20), (.12, .18), (.26, .12), (.36, .04), (.40, -.02), (.38, -.035), (.28, .05), (0, .14)], 3), tuple(c0), rot=tilt, n=24)]
    def canopy_c(P, n):
        # Transform points back into umbrella-local coordinates for clean even radial stripes
        local = (P - c0) @ R
        ang = np.arctan2(local[:, 2], local[:, 0]) + math.pi
        return mix(c_main, c_stripe, (np.floor(ang / (math.pi / 4)) % 2))

    shaft = [cap(wp((0, -.52, 0)), wp((0, .23, 0)), .0135, .0125), ball(wp((0, .245, 0)), .020)]
    # Curved hook aligned with shaft bottom
    h_pts = [wp((0, -.52 - math.sin(a) * .040, .038 - math.cos(a) * .038)) for a in np.linspace(0, math.pi, 10)]
    handle = [cap(h_pts[i], h_pts[i + 1], .013) for i in range(len(h_pts) - 1)]
    ob = sculpt(name, [
        (dom, canopy_c),
        (shaft, '#8e6656'),
        (handle, '#b8825a'),
    ], voxel=.0070, tris_max=1350, clay_amp=.0003, ao=.20)
    return [ob]


@P('duhong', elev=18, azim=-24)
def duhong():
    return _make_umbrella('duhong', '#e86e5c', '#fff6ea', tilt=(16, 0, 10))


@P('duxanh', elev=18, azim=-24)
def duxanh():
    return _make_umbrella('duxanh', '#3c80a6', '#eef6fc', tilt=(14, 0, -10))


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing gold-and-lavender detective badge floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#f6c846'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a68b0'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
