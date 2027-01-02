"""Sculpted props for Chapter 6: Chiếc Bút Mất Tích."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('butsao', elev=18, azim=-24)
def butsao():
    """Nhím's iconic blue star pen — chunky, kid-readable, with a golden-centered blue star topper."""
    barrel_c = lambda P, n: mix(
        mix('#4a98dc', '#2e72b2', ss(-n[:, 1] + n[:, 0] * .2, -.1, .9) * .45),
        '#fffaf0',
        ss(-(np.abs(P[:, 1] - .065) - .010), -.003, .003),
    )
    parts = [
        # nib tip & barrel (pivot at bottom)
        (lathe(curve([(0, 0), (.008, .018), (.022, .052), (.024, .185), (.018, .205), (0, .205)], 3)), barrel_c),
        # small pocket clip on back-side
        (box((.026, .155, 0), .005, .038, .008, .003), '#f2b84c'),
        # chunky blue star topper facing camera (+z)
        (extr(star(.056, .027), .024, (0, .236, 0), rot=(0, 0, 0)), '#3a88e0'),
        (ell((0, .236, .013), .018, .018, .006), '#ffd452'),
        (ell((0, .236, -.013), .018, .018, .006), '#ffd452'),
    ]
    return [sculpt('butsao', parts, voxel=.0034, tris_max=980, clay_amp=.0002, ao=.2)]


@P('hopbut', elev=26, azim=-22)
def hopbut():
    """Open empty pastel-teal and coral pencil box with cream tray inside."""
    parts = [
        # bottom base
        (box((0, .012, 0), .135, .012, .072, .008), '#4a8ea6'),
        # 4 tray walls leaving a hollow interior
        (box((0, .038, .064), .135, .026, .009, .005), '#4a8ea6'),
        (box((0, .038, -.064), .135, .026, .009, .005), '#4a8ea6'),
        (box((-.126, .038, 0), .010, .026, .064, .005), '#4a8ea6'),
        (box((.126, .038, 0), .010, .026, .064, .005), '#4a8ea6'),
        # soft cream inner liner
        (box((0, .023, 0), .118, .004, .054, .003), '#fff6e4'),
        # divider bar near left end
        (box((-.062, .034, 0), .006, .016, .054, .002), '#e8e0d0'),
        # open hinged coral lid leaning back
        (box((0, .106, -.102), .136, .009, .070, .007, (-62, 0, 0)), '#e8826c'),
        (extr(star(.022, .010), .007, (0, .108, -.109), rot=(-62, 0, 0)), '#ffd452'),
    ]
    return [sculpt('hopbut', parts, voxel=.0040, tris_max=1150, clay_amp=.00025, ao=.28)]


@P('capnhim', elev=18, azim=-24)
def capnhim():
    """Nhím's soft mint-sage and cream school backpack with mustard zipper & straps."""
    body = [
        box((0, .155, 0), .132, .148, .076, .034),
        box((0, .105, .070), .104, .070, .030, .020),
    ]
    flap = [box((0, .236, .034), .128, .048, .062, .026, (14, 0, 0))]
    straps = [
        cap((-.076, .270, -.072), (-.088, .058, -.092), .018, .015),
        cap((.076, .270, -.072), (.088, .058, -.092), .018, .015),
        ring((0, .308, -.016), .035, .009, axis='z', n=18, a0=0, a1=180),
    ]
    pocket_side = [box((-.142, .092, 0), .024, .052, .042, .014)]
    badge = [ell((0, .206, .094), .022, .022, .008)]
    return [sculpt('capnhim', [
        (body, '#6aa888'),
        (flap, '#fff4dc'),
        (straps, '#4c7e68'),
        (pocket_side, '#4c869c'),
        (badge, '#f2b84c'),
    ], voxel=.0055, tris_max=1400, clay_amp=.00035, ao=.32)]


@P('tranhve', elev=42, azim=-14)
def tranhve():
    """Unfinished drawing sheet with a big half-colored blue star and blue pencil strokes."""
    sheet = [box((0, .009, 0), .178, .009, .132, .005)]
    rim = [box((0, .004, 0), .186, .005, .140, .004)]
    # Big raised blue star drawn in the center (half-filled blue, half soft pale blue sketch)
    blue_star = [extr(star(.076, .036), .007, (-.012, .018, -.006), rot=(90, 0, 0))]
    sketch_strokes = [
        cap((.078, .019, -.058), (.132, .019, -.032), .0065, .0055),
        cap((.074, .019, -.018), (.140, .019, .012), .0065, .0055),
        cap((.082, .019, .032), (.126, .019, .060), .0055, .0045),
        cap((-.132, .019, -.068), (-.092, .019, -.054), .0055, .0045),
    ]
    tape = [box((-.138, .019, -.108), .028, .003, .012, .002, (0, -24, 0)),
            box((.138, .019, -.108), .028, .003, .012, .002, (0, 24, 0))]
    return [sculpt('tranhve', [
        (rim, '#d8c4a0'),
        (sheet, '#fffaf0'),
        (blue_star, '#3c88d8'),
        (sketch_strokes, '#6eaee4'),
        (tape, '#f2c868'),
    ], voxel=.0040, tris_max=980, clay_amp=.0002, ao=.18)]


@P('aokhoac', elev=14, azim=-16)
def aokhoac():
    """Nhím's soft peach-coral hanging jacket with a big front pocket and separate blue ink dot (`chammuc`)."""
    # Hanging loop & folded collar at top (y ~ 0.44)
    coat_body = [
        box((0, .235, 0), .138, .195, .048, .030),
        # gentle shoulders
        ell((0, .395, 0), .165, .045, .048),
        # drooping sleeves on both sides
        cap((-.145, .375, 0), (-.192, .125, .012), .046, .038),
        cap((.145, .375, 0), (.192, .125, .012), .046, .038),
    ]
    trim = [
        # collar & hem
        ring((0, .425, 0), .058, .016, axis='y', n=18),
        box((0, .052, .006), .138, .018, .050, .012),
        # hanging loop
        ring((0, .472, -.005), .022, .006, axis='z', n=16, a0=0, a1=180),
        # cream buttons down front center
        ball((0, .345, .052), .012),
        ball((0, .275, .052), .012),
        ball((0, .205, .052), .012),
        ball((0, .135, .052), .012),
        # left & right cuffs
        cyl((-.196, .112, .012), (-.190, .148, .010), .042, .044, n=14),
        cyl((.196, .112, .012), (.190, .148, .010), .042, .044, n=14),
    ]
    # Prominent front-right pocket (facing camera +z)
    pockets = [
        box((.084, .162, .050), .048, .052, .016, .009),
        box((-.084, .162, .050), .044, .048, .014, .008),
    ]
    pocket_lip = [
        box((.084, .210, .054), .050, .009, .018, .005),
        box((-.084, .206, .054), .046, .008, .016, .005),
    ]
    ao = sculpt('ao', [
        (coat_body, '#f29c78'),
        (trim, '#fff4dc'),
        (pockets, '#e07d5c'),
        (pocket_lip, '#fff4dc'),
    ], voxel=.0060, tris_max=1550, clay_amp=.0003, ao=.28)
    # Crisp bright blue ink dot right on the front-right pocket (+x, +z)
    chammuc = sculpt('chammuc', [
        (ell((.084, .162, .069), .026, .024, .009), '#286cc8'),
        (ell((.106, .190, .069), .011, .010, .007), '#286cc8'),
    ], voxel=.0034, tris_max=280, clay_amp=0, ao=.1, pivot=(.084, .162, .069))
    return [ao, chammuc]


@P('sachve', elev=26, azim=-18)
def sachve():
    """Chunky warm-yellow sketchbook with cream pages & sky-blue tape spine."""
    return [sculpt('sachve', [
        (box((0, .022, 0), .122, .022, .092, .006), '#f2c858'),
        (box((.004, .022, .004), .116, .016, .086, .003), '#fffaf0'),
        (box((-.114, .022, 0), .014, .023, .092, .005), '#4a8ea6'),
        (box((.022, .045, -.010), .048, .004, .030, .002), '#fffaf0'),
    ], voxel=.0040, tris_max=680, clay_amp=.0002, ao=.25)]


@P('quyenvo', elev=26, azim=-22)
def quyenvo():
    """Mint-teal school notebook with cream pages & golden star label."""
    return [sculpt('quyenvo', [
        (box((0, .020, 0), .112, .020, .082, .006), '#5ca4a0'),
        (box((.004, .020, .004), .106, .014, .076, .003), '#fffaf0'),
        (box((-.104, .020, 0), .012, .021, .082, .004), '#3c7880'),
        (extr(star(.024, .011), .005, (.012, .042, 0), rot=(90, 0, 0)), '#ffd452'),
    ], voxel=.0038, tris_max=680, clay_amp=.0002, ao=.25)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
