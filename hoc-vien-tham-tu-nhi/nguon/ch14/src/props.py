"""Sculpted props for Chapter 14: Nỗi Sợ Thuyết Trình."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('micro', elev=16, azim=-22)
def micro():
    """Cute pastel-lavender & gold standing microphone for storytelling (0.58 m tall)."""
    base = [
        lathe(curve([(0, 0), (.13, 0), (.125, .025), (.085, .042), (.028, .052), (0, .052)], 2)),
    ]
    pole = [
        cyl((0, .048, 0), (0, .48, 0), .014, .012, n=14),
        ring((0, .28, 0), .019, .006, axis='y', n=14),
        cap((0, .47, 0), (0, .51, .028), .016, .018),
    ]
    mic_body = [
        cap((0, .49, .02), (0, .545, .062), .020, .026),
    ]
    mic_head = [
        ell((0, .568, .080), .040, .044, .040),
    ]
    collar = [
        ring((0, .548, .064), .030, .007, axis='y', n=16),
    ]
    return [sculpt('micro', [
        (base, '#a98ad6'),
        (pole + collar, '#f2b84c'),
        (mic_body, '#5c6d86'),
        (mic_head, lambda P, n: mix('#c8b4e6', '#fffaf0', ss(n[:, 1], -.2, .9) * .35)),
    ], voxel=.0048, tris_max=1050, clay_amp=.0002, ao=.18)]


@P('dauchanbot', elev=55, azim=-10)
def dauchanbot():
    """Cluster of cute white flour-dusted cat pawprints on a subtle warm-wood-toned dusting pad."""
    pad = [(ell((0, .006, 0), .185, .006, .150), '#c8ae94')]
    paws = []
    for px, pz, ang in ((-.084, .036, -16), (.012, -.036, 12), (.090, .024, -10)):
        a = math.radians(ang)
        R = lambda u, v: (px + u * math.cos(a) - v * math.sin(a), .015, pz + u * math.sin(a) + v * math.cos(a))
        paws.append((ell(R(0, .010), .027, .009, .022, (0, ang, 0)), '#fffaf0'))
        for tx, tz in ((-.024, -.020), (-.008, -.032), (.010, -.032), (.025, -.020)):
            paws.append((ell(R(tx, tz), .011, .008, .012), '#fffaf0'))
    # Subtle soft cocoa-plum rim dots around toes for readability on pale deck floors
    dots = [ell((px + dx, .010, pz + dz), .011, .005, .011)
            for px, pz in ((-.084, .036), (.012, -.036), (.090, .024))
            for dx, dz in ((-.036, .015), (.038, -.018), (.0, .042))]
    return [sculpt('dauchanbot', pad + paws + [(dots, '#a88c74')], voxel=.0042, tris_max=980, clay_amp=.0002, ao=.18)]


def _card_base(border_col, numeral_parts):
    """Shared tilted cream story card frame (<= 0.24 m tall) with wooden kickstand."""
    ang = -16
    card = [box((0, .118, 0), .118, .114, .009, .006, (ang, 0, 0))]
    rim = [
        box((0, .222, -.028), .122, .012, .011, .005, (ang, 0, 0)),
        box((0, .016, .029), .122, .012, .011, .005, (ang, 0, 0)),
        box((-.112, .118, 0), .012, .112, .011, .005, (ang, 0, 0)),
        box((.112, .118, 0), .012, .112, .011, .005, (ang, 0, 0)),
    ]
    stand = [
        cap((-.055, .008, .030), (-.055, .095, -.058), .009, .008),
        cap((.055, .008, .030), (.055, .095, -.058), .009, .008),
        cap((-.070, .008, -.058), (.070, .008, -.058), .009, .009),
    ]
    badge = [ell((-.064, .180, -.005), .028, .028, .010, (ang, 0, 0))]
    return [
        (card, '#fffaf0'),
        (rim, border_col),
        (stand, '#b88a5e'),
        (badge, border_col),
        (numeral_parts, '#fffaf0'),
    ]


@P('the1', elev=18, azim=-10)
def the1():
    """Story card 1: Flour bag and golden egg (Bột và trứng)."""
    # Crisp numeral '1' on badge at (-0.064, 0.180, 0.005)
    num = [
        box((-.064, .180, .006), .006, .018, .004, .002, (-16, 0, 0)),
        box((-.070, .191, .003), .006, .004, .004, .002, (-16, 0, 0)),
        box((-.064, .163, .010), .012, .004, .004, .002, (-16, 0, 0)),
    ]
    parts = _card_base('#4a88a6', num)
    # Flour sack left + cute golden egg right
    sack = [
        ell((-.034, .092, .022), .040, .046, .018, (-16, 0, 0)),
        box((-.034, .134, .010), .028, .012, .012, .005, (-16, 0, 0)),
    ]
    ribbon = [box((-.034, .122, .015), .030, .006, .014, .003, (-16, 0, 0))]
    egg = [ell((.046, .090, .024), .029, .037, .018, (-16, 0, -10))]
    parts += [
        (sack, '#efe6d8'),
        (ribbon, '#e87a64'),
        (egg, '#f6c864'),
    ]
    return [sculpt('the1', parts, voxel=.0042, tris_max=1150, clay_amp=.0002, ao=.16)]


@P('the2', elev=18, azim=-10)
def the2():
    """Story card 2: Mixing bowl & wooden spoon (Khuấy đều)."""
    # Numeral '2' built cleanly from rounded segments
    num = [
        box((-.064, .193, .002), .011, .004, .004, .002, (-16, 0, 0)),
        box((-.055, .186, .004), .004, .007, .004, .002, (-16, 0, 0)),
        box((-.064, .179, .006), .011, .004, .004, .002, (-16, 0, 0)),
        box((-.073, .172, .008), .004, .007, .004, .002, (-16, 0, 0)),
        box((-.064, .165, .010), .012, .004, .004, .002, (-16, 0, 0)),
    ]
    parts = _card_base('#f2b84c', num)
    bowl_p = [
        ell((.004, .082, .025), .054, .034, .020, (-16, 0, 0)),
        box((.004, .106, .018), .056, .009, .019, .005, (-16, 0, 0)),
    ]
    batter = [ell((.004, .114, .016), .046, .010, .015, (-16, 0, 0))]
    spoon = [cap((.012, .114, .020), (.062, .168, .004), .008, .006)]
    parts += [
        (bowl_p, '#4a88a6'),
        (batter, '#fff0c8'),
        (spoon, '#c49464'),
    ]
    return [sculpt('the2', parts, voxel=.0042, tris_max=1180, clay_amp=.0002, ao=.16)]


@P('the3', elev=18, azim=-10)
def the3():
    """Story card 3: Cute cupcake baked in warm oven (Nhờ người lớn nướng)."""
    # Numeral '3' built cleanly
    num = [
        box((-.064, .193, .002), .011, .004, .004, .002, (-16, 0, 0)),
        box((-.055, .180, .006), .004, .015, .004, .002, (-16, 0, 0)),
        box((-.064, .179, .006), .010, .004, .004, .002, (-16, 0, 0)),
        box((-.064, .165, .010), .011, .004, .004, .002, (-16, 0, 0)),
    ]
    parts = _card_base('#e88470', num)
    # Mini oven box left + cupcake right
    oven = [box((-.042, .086, .022), .038, .036, .012, .006, (-16, 0, 0))]
    glow = [box((-.042, .080, .031), .024, .018, .005, .003, (-16, 0, 0))]
    cup = [cyl((.044, .054, .032), (.044, .096, .020), .022, .028, n=14)]
    frost = [ell((.044, .106, .018), .030, .020, .018, (-16, 0, 0))]
    cherry = [ball((.044, .128, .013), .010)]
    parts += [
        (oven, '#c49464'),
        (glow, '#ffe498'),
        (cup, '#d8a674'),
        (frost, '#f29eb6'),
        (cherry, '#e8604c'),
    ]
    return [sculpt('the3', parts, voxel=.0042, tris_max=1200, clay_amp=.0002, ao=.16)]


@P('khaybanh', elev=22, azim=-24)
def khaybanh():
    """Cute scalloped wooden tray with three pastel frosted cupcakes."""
    tray = [
        ell((0, .014, 0), .195, .014, .125),
        ring((0, .024, 0), .165, .010, axis='y', n=20),
    ]
    cups, frosts_p, frosts_c, frosts_y, cherries = [], [], [], [], []
    for cx, cz, fl in ((-.095, .012, frosts_p), (.0, -.018, frosts_c), (.095, .012, frosts_y)):
        cups.append(cyl((cx, .020, cz), (cx, .072, cz), .030, .040, n=14))
        fl.append(ell((cx, .086, cz), .042, .024, .042))
        fl.append(ell((cx, .106, cz), .028, .018, .028))
        cherries.append(ball((cx, .124, cz), .011))
    return [sculpt('khaybanh', [
        (tray, '#e2b886'),
        (cups, '#c49464'),
        (frosts_p, '#f29eb6'),
        (frosts_c, '#fff4dc'),
        (frosts_y, '#ffd872'),
        (cherries, '#e8604c'),
    ], voxel=.0052, tris_max=1250, clay_amp=.0003, ao=.18)]


@P('gianhac', elev=16, azim=-24)
def gianhac():
    """Slim wooden storytelling card / music stand (0.56 m tall) for Zone a & Zone c stage."""
    legs = [
        cap((0, .08, 0), (-.16, 0, .12), .014, .012),
        cap((0, .08, 0), (.16, 0, .12), .014, .012),
        cap((0, .08, 0), (0, 0, -.17), .014, .012),
        cyl((0, .06, 0), (0, .44, 0), .016, .014, n=12),
    ]
    board = [
        box((0, .47, .02), .36, .024, .045, .008, (-18, 0, 0)),
        box((0, .55, -.02), .36, .095, .012, .008, (-18, 0, 0)),
    ]
    trim = [
        box((0, .47, .065), .36, .010, .010, .004, (-18, 0, 0)),
    ]
    return [sculpt('gianhac', [
        (legs + board, '#b0825a'),
        (trim, '#f2b84c'),
    ], voxel=.0060, tris_max=820, clay_amp=.0002, ao=.16)]


@P('bongtho', elev=16, azim=-10)
def bongtho():
    """Calm breathing lotus-cloud orb for Nếp's breathing practice (tap x3)."""
    core = [ell((0, .13, 0), .078, .078, .052)]
    outer = [ring((0, .13, 0), .102, .014, axis='z', n=20)]
    petals = [ell((math.cos(a) * .096, .13 + math.sin(a) * .096, 0), .030, .030, .016)
              for a in (k * math.pi / 3 for k in range(6))]
    return [sculpt('bongtho', [
        (core, '#fff4dc'),
        (outer, '#7cc6d6'),
        (petals, '#c8b6e6'),
    ], voxel=.0045, tris_max=820, clay_amp=0, ao=.1)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
