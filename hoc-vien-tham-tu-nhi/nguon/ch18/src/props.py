"""Sculpted props for Chapter 18: Lời Cảm Ơn Thầm Lặng (Vụ án Bến Sạch)."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('thungrac', elev=18, azim=-24)
def thungrac():
    """Clean coastal teal-blue trash bin with a hinged cream-and-blue lid (`nap`)."""
    body_c = lambda P, n: mix(
        mix('#3c80a6', '#569cb8', ss(n[:, 1], -.3, .8) * .65),
        '#fffaf0',
        ss(-(np.abs(P[:, 1] - .265) - .022), -.003, .003),
    )
    than = sculpt('than', [
        (lathe(curve([(0, 0), (.115, 0), (.128, .02), (.138, .34), (.148, .355), (.148, .375), (.118, .375), (.110, .025), (0, .025)], 2)), body_c),
        # Cute bright leaf/clean emblem on front face
        (ell((0, .175, .133), .040, .040, .009), '#fffaf0'),
        (ell((0, .175, .139), .024, .016, .006, (0, 0, 28)), '#64b86a'),
    ], voxel=.0065, tris_max=1150, clay_amp=.0003)
    # Hinged lid pivoted cleanly at rear edge (0, .375, -.132) so turning x by -75 deg opens backward!
    nap = sculpt('nap', [
        (lathe(curve([(0, .375), (.154, .375), (.154, .398), (.136, .432), (.075, .448), (0, .452)], 2)), '#5aa8c4'),
        (box((0, .462, 0), .042, .014, .016, .007), '#f2b84c'),
        (box((0, .382, -.126), .078, .014, .020, .005), '#2e688a'),
    ], voxel=.0065, tris_max=720, clay_amp=.0003, pivot=(0, .375, -.132))
    return [than, nap]


@P('giaygoi', elev=28, azim=-18)
def giaygoi():
    """Bông's folded/crinkled pastry wrapper paper (<= 16 cm, easy to hold in FRONT)."""
    def col(P, n):
        stripe = ss(np.sin(P[:, 0] * 115.0 + P[:, 2] * 35.0), 0.35, 0.72)
        return mix('#fff4dc', '#f0826c', stripe * .82)
    parts = [
        (box((0, .022, 0), .074, .016, .056, .012, (8, 12, -6)), col),
        (box((.028, .042, -.010), .046, .012, .042, .010, (-22, 20, 18)), col),
        (ell((-.032, .036, .016), .030, .018, .026, (10, -14, 12)), '#fff4dc'),
    ]
    return [sculpt('giaygoi', parts, voxel=.0042, tris_max=580, clay_amp=.0005)]


@P('vochai', elev=22, azim=-24)
def vochai():
    """Small empty clear-blue plastic water bottle (~17 cm) for Bin to pick up."""
    body_c = lambda P, n: mix(
        mix('#b4dce8', '#e4f4fa', ss(n[:, 1] + n[:, 2] * .4, -.2, .9) * .65),
        '#f6e8c8',
        ss(-(np.abs(P[:, 1] - .068) - .022), -.003, .003),
    )
    ob = sculpt('vochai', [
        (lathe(curve([(0, 0), (.030, 0), (.034, .018), (.033, .112), (.020, .142), (.017, .158), (0, .158)], 2)), body_c),
        (lathe(curve([(0, .156), (.020, .156), (.020, .174), (0, .174)], 2)), '#3c80a6'),
    ], voxel=.0040, tris_max=640, clay_amp=.0002)
    return [ob]


@P('maugay', elev=38, azim=-20)
def maugay():
    """Crumpled cream-paper scrap (~11 cm) lying on the dock beside the bottle."""
    def col(P, n):
        return mix('#fffaf0', '#d8e4ec', ss(-n[:, 1] + np.sin(P[:, 0] * 60 + P[:, 2] * 55) * .35, .1, .8) * .55)
    parts = [
        (ell((0, .036, 0), .054, .036, .048, (12, 24, -10)), col),
        (box((.018, .052, .012), .030, .022, .028, .010, (24, -18, 22)), col),
        (box((-.022, .046, -.014), .028, .020, .024, .009, (-18, 32, -16)), '#fff4dc'),
    ]
    return [sculpt('maugay', parts, voxel=.0042, tris_max=560, clay_amp=.0006)]


@P('vetbanh', elev=58, azim=-10)
def vetbanh():
    """Pair of small damp wheel tracks on the wet planks/paving, readable from afar."""
    base = [
        (box((0, .005, -.088), .255, .006, .036, .005), '#6e8c9e'),
        (box((0, .005, .088), .255, .006, .036, .005), '#6e8c9e'),
    ]
    treads = []
    for x in (-0.18, -0.10, -0.02, 0.06, 0.14, 0.21):
        for s in (-1, 1):
            treads.append((box((x, .011, s * .088), .022, .004, .030, .003), '#d6eaf4'))
    return [sculpt('vetbanh', base + treads, voxel=.0055, tris_max=680, clay_amp=.0002, ao=.2)]


@P('somanhmoi', elev=24, azim=-20)
def somanhmoi():
    """Bông's Clue Notebook (<= 19 cm, held in FRONT socket)."""
    parts = [
        (box((0, .082, 0), .068, .084, .014, .008), '#f0826c'),
        (box((.006, .082, 0), .060, .076, .010, .004), '#fffaf0'),
        (box((-.062, .082, 0), .012, .086, .016, .006), '#c45e50'),
        (extr(star(.024, .011), .008, (.005, .092, .014)), '#ffc84a'),
    ]
    return [sculpt('somanhmoi', parts, voxel=.0040, tris_max=620, clay_amp=.0002)]


@P('thiepcam', elev=20, azim=-12)
def thiepcam():
    """Chunky cream wooden-frame greeting card (<= 24 cm wide) tilted on a small groove stand."""
    stand = [
        (box((0, .012, 0), .128, .012, .048, .007), '#c49464'),
    ]
    # Tilted card body (~23 cm wide x 17 cm tall) facing forward (+z) cleanly toward the camera
    card = [
        (box((0, .098, -.004), .120, .088, .010, .006, (-14, 0, 0)), '#fffaf0'),
        (box((0, .098, -.009), .126, .094, .005, .004, (-14, 0, 0)), '#70bee8'),
        # Subtle painted blue sea horizon line & cream sky guide on the card face
        (box((0, .062, .010), .104, .022, .004, .003, (-14, 0, 0)), '#bfe6f4'),
        (box((0, .118, -.002), .104, .036, .004, .003, (-14, 0, 0)), '#e8f4fc'),
    ]
    return [sculpt('thiepcam', stand + card, voxel=.0048, tris_max=780, clay_amp=.0002)]


@P('dan_mattroi', elev=24, azim=-10)
def dan_mattroi():
    """Bright golden sun sticker piece to drag onto the thank-you card (<= 11 cm)."""
    parts = [
        (extr(star(.056, .038, 10), .010, (0, .056, 0)), '#f2b84c'),
        (ell((0, .056, .008), .034, .034, .009), '#ffd452'),
        # tiny cheerful eyes & smile on sun
        (ball((-.011, .060, .016), .005), '#3c3038'),
        (ball((.011, .060, .016), .005), '#3c3038'),
        (ring((0, .052, .016), .010, .003, axis='z', n=12, a0=200, a1=340), '#e8604c'),
    ]
    return [sculpt('dan_mattroi', parts, voxel=.0035, tris_max=640, clay_amp=.0001, ao=.15)]


@P('dan_bensach', elev=24, azim=-10)
def dan_bensach():
    """Mini clean-dock sticker tile (blue sea + wooden pier + white-blue buoy) to drag onto the card."""
    parts = [
        (box((0, .038, 0), .062, .036, .008, .006), '#fffaf0'),
        (box((0, .022, .006), .054, .015, .006, .004), '#56a4c6'),
        (box((-.012, .034, .010), .038, .008, .006, .003), '#d8a674'),
        (ell((.032, .038, .012), .014, .014, .007), '#3c80a6'),
        (ell((.032, .038, .016), .007, .007, .004), '#fffaf0'),
        (box((-.038, .050, .008), .010, .016, .006, .003), '#f0826c'),
    ]
    return [sculpt('dan_bensach', parts, voxel=.0038, tris_max=680, clay_amp=.0001, ao=.15)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
