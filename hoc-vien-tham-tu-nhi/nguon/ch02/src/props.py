"""Sculpted clay props for Chapter 2: Vụ Án Cơn Giận Bùng Nổ."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('mubong', elev=20, azim=-28)
def mubong():
    """Bắp's coral-and-slate baseball cap with a separate crown node (`than`) and dirt patch (`bui`)."""
    # Crown centered near y=0 so squashing Y to ~0.44 keeps the cap flat on the ground.
    crown = [
        ell((0, .062, -.01), .135, .102, .142),
        ell((0, .148, -.01), .018, .012, .018),
    ]
    front_panel = [ell((0, .072, .072), .088, .064, .078)]
    visor = [box((0, .022, .162), .118, .014, .078, .012, (6, 0, 0))]
    badge = [extr(star(.028, .013), .010, (0, .092, .144), rot=(78, 0, 0))]
    # Cut flat bottom plane with a slight trim band so cap rests crisply
    band = [ring((0, .020, -.01), .128, .012, axis='y', n=20)]
    than = sculpt('than', [
        (crown, lambda P, n: mix('#d86c52', '#f08c6e', ss(n[:, 1], -.2, .85))),
        (front_panel, '#fff6e4'),
        (visor, '#3c80a6'),
        (band, '#3c80a6'),
        (badge, '#ffc84a'),
    ], voxel=.0055, tris_max=1350, clay_amp=.0003, pivot=(0, 0, 0))

    # Removable dust / mud specks shown when the cap is flat & dirty in s1, s2, s5 start
    bui = sculpt('bui', [
        (ell((-.045, .074, .118), .036, .012, .026, (6, 18, -8)), '#9c785c'),
        (ell((.052, .052, .178), .034, .010, .024, (8, -14, 4)), '#ab886b'),
        (ell((.018, .120, .028), .038, .012, .030, (-4, 12, 6)), '#8f6c52'),
    ], voxel=.0050, tris_max=340, clay_amp=.0002, ao=.15, pivot=(0, 0, 0))
    return [than, bui]


@P('bongchay', elev=18, azim=-24)
def bongchay():
    """Slightly oversized storybook baseball with coral stitching seams."""
    r = .072
    ball_p = [ball((0, r, 0), r)]
    seams = [
        ring((0, r, 0), r * .97, .0055, axis='x', n=22, a0=-55, a1=55),
        ring((0, r, 0), r * .97, .0055, axis='x', n=22, a0=125, a1=235),
    ]
    return [sculpt('bongchay', [
        (ball_p, lambda P, n: mix('#e6dfd0', '#fffaf0', ss(n[:, 1], -.3, .85))),
        (seams, '#d96250'),
    ], voxel=.0042, tris_max=650, clay_amp=.0002)]


@P('gaybong', elev=22, azim=-18)
def gaybong():
    """Warm honey-wood baseball bat lying horizontally on the ground (along X)."""
    bat = [
        cap((-.29, .036, 0), (-.26, .036, 0), .024, .016),
        cap((-.26, .036, 0), (-.09, .036, 0), .016, .017),
        cap((-.09, .036, 0), (.06, .036, 0), .017, .025),
        cap((.06, .036, 0), (.26, .036, 0), .025, .035),
        ball((.27, .036, 0), .033),
    ]
    grip = [cap((-.255, .036, 0), (-.095, .036, 0), .0185, .019)]
    ob = sculpt('gaybong', [
        (bat, lambda P, n: mix('#a67856', '#e0b27c', ss(n[:, 1], -.3, .85))),
        (grip, '#4a7a9a'),
    ], voxel=.0048, tris_max=760, clay_amp=.0002)
    return [ob]


@P('daugiay', elev=56, azim=-10)
def daugiay():
    """Large deep muddy sneaker footprint on a bright sandy rim pad (reused 3x)."""
    # Brighter sandy rim so footprints pop crisply against the dirt field
    pad = [ell((0, .010, 0), .225, .010, .155)]
    # Dark deep sneaker sole oriented along +X (direction Bắp ran!)
    heel = [box((-.105, .018, 0), .062, .009, .068, .022)]
    fore = [ell((.058, .018, 0), .108, .010, .086)]
    treads = [
        box((-.018, .024, 0), .009, .004, .058, .004),
        box((.025, .024, 0), .009, .004, .072, .004),
        box((.068, .024, 0), .009, .004, .074, .004),
        box((.110, .024, 0), .009, .004, .056, .004),
    ]
    return [sculpt('daugiay', [
        (pad, lambda P, n: mix('#d6c09e', '#f4ead2', ss(n[:, 1], .2, 1.0))),
        (heel + fore, '#584038'),
        (treads, '#44322e'),
    ], voxel=.0055, tris_max=820, clay_amp=.0002, ao=.28)]


@P('corap', elev=44, azim=-16)
def corap():
    """Flattened trampled grass trail leaning rightward along Bắp's path."""
    base = [ell((0, .009, 0), .26, .010, .15)]
    blades = []
    for ox, oz, ang in ((-.14, -.04, 14), (-.06, .05, -8), (.03, -.06, 18), (.11, .03, -12), (.16, -.02, 8)):
        blades.append(cap((ox, .016, oz), (ox + .14, .030, oz + math.sin(math.radians(ang)) * .03), .018, .006))
    return [sculpt('corap', [
        (base, '#cbb48e'),
        (blades, lambda P, n: mix('#7aa85c', '#b4cc7a', ss(P[:, 0], -.18, .22))),
    ], voxel=.0055, tris_max=680, clay_amp=.0003, ao=.2)]


@P('maygian', elev=14, azim=-14)
def maygian():
    """Storybook red-orange Anger Cloud ('Mây Giận') — puffy, expressive, soft coral-tangerine palette."""
    puffs = [
        ell((0, .28, 0), .29, .21, .21),
        ell((-.24, .24, .02), .19, .16, .17),
        ell((.25, .24, -.01), .19, .16, .17),
        ell((-.14, .44, -.02), .18, .16, .16),
        ell((.15, .45, .01), .18, .17, .16),
        ell((0, .50, -.02), .17, .14, .15),
        ell((-.33, .17, -.02), .13, .11, .12),
        ell((.34, .18, .02), .13, .11, .12),
        ell((-.10, .15, .03), .17, .11, .15),
        ell((.12, .15, -.02), .17, .11, .15),
    ]
    # Softened coral-apricot-terracotta so golden lighting keeps saturation harmonious
    c_cloud = lambda P, n: mix(
        mix('#c26e5e', '#e28868', ss(n[:, 1] + P[:, 1] * 1.1, -.25, .75)),
        '#f2c298',
        ss(n[:, 1], .35, .95) * .68,
    )
    # Cute grumpy brows & tiny pout mouth facing +Z (playful storybook face, never scary)
    brows = [
        cap((-.145, .36, .195), (-.042, .315, .208), .022, .016),
        cap((.145, .36, .195), (.042, .315, .208), .022, .016),
    ]
    eyes = [
        ball((-.085, .29, .200), .024),
        ball((.085, .29, .200), .024),
    ]
    mouth = [
        cap((-.055, .215, .205), (0, .238, .210), .014, .014),
        cap((0, .238, .210), (.055, .215, .205), .014, .014),
    ]
    wisps = [
        ball((-.24, .58, 0), .052),
        ball((.22, .59, .01), .046),
        ell((0, .63, -.01), .062, .048, .052),
    ]
    return [sculpt('maygian', [
        (puffs, c_cloud),
        (wisps, '#f0b88c'),
        (brows + eyes + mouth, '#5a3a40'),
    ], voxel=.0090, tris_max=1550, clay_amp=.0006, ao=.20, pivot=(0, 0, 0))]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0040, tris_max=540, clay_amp=0, ao=.1)]


P.run()
