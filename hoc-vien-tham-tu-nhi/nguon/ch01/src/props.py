"""Sculpted props for Chapter 1: Lời Nói Dối Về Bình Nước."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('binhnuoc', elev=18, azim=-24)
def binhnuoc():
    """Cốm's bright sky-blue water bottle with a separate water-level node (`nuoc`)."""
    body_c = lambda P, n: mix(
        mix(mix('#4aa8dc', '#2d7db0', ss(-n[:, 1] + n[:, 0] * .2, -.1, .9) * .5),
            '#fffdf4',
            ss(-(np.abs(P[:, 1] - .055) - .006), -.002, .002)),
        '#ffd85c',
        ss(-(np.hypot(P[:, 0], P[:, 1] - .11) - .022), -.003, .003) * (P[:, 2] > .032),
    )
    than = sculpt('than', [
        (lathe(curve([(0, 0), (.048, 0), (.054, .016), (.054, .165), (.040, .185), (.038, .198), (0, .198)], 3)), body_c),
        (lathe(curve([(0, .195), (.042, .195), (.043, .222), (.035, .232), (0, .232)], 2)), '#266b8c'),
        (ring((0, .238, 0), .024, .0055, axis='z', n=18, a0=0, a1=180), '#1f5a78'),
    ], voxel=.0040, tris_max=1100, clay_amp=.0003)
    # Visible blue water column inside / front indicator so kids see full vs empty
    nuoc = sculpt('nuoc', [
        (box((0, .105, .052), .016, .062, .006, .004), '#9ce4ff'),
    ], voxel=.0035, tris_max=220, clay_amp=0, ao=.1, pivot=(0, .043, .052))
    return [than, nuoc]


@P('cap', elev=18, azim=-26)
def cap_hoc():
    """Cute coral-pink and cream school backpack with teal straps and side bottle pocket."""
    body = [
        box((0, .155, 0), .135, .150, .078, .036),
        box((0, .112, .072), .105, .074, .032, .022),
    ]
    flap = [box((0, .240, .038), .130, .048, .064, .028, (14, 0, 0))]
    pocket = [
        lathe(curve([(0, .050), (.056, .050), (.058, .135), (.052, .138), (.046, .138), (.046, .062), (0, .062)], 2), (.172, 0, .005)),
    ]
    straps = [
        cap((-.075, .275, -.072), (-.088, .060, -.092), .018, .016),
        cap((.075, .275, -.072), (.088, .060, -.092), .018, .016),
        ring((0, .312, -.018), .036, .009, axis='z', n=18, a0=0, a1=180),
    ]
    star_btn = [extr(star(.024, .011), .010, (0, .210, .100), rot=(90, 0, 0))]
    ob = sculpt('cap', [
        (body, '#f28c7c'),
        (flap, '#fff4dc'),
        (pocket, '#4a98b0'),
        (straps, '#3f869c'),
        (star_btn, '#ffd452'),
    ], voxel=.0055, tris_max=1600, clay_amp=.0004)
    return [ob]


@P('tuypkem', elev=20, azim=-22)
def tuypkem():
    """Mint & white moisturizing cream tube with a cute drop badge."""
    tube_c = lambda P, n: mix(
        mix('#82d8cc', '#4cb0a4', ss(-n[:, 1], 0, 1) * .45),
        '#fffdf4',
        ss(-(np.abs(P[:, 1] - .095) - .022), -.004, .004),
    )
    ob = sculpt('tuypkem', [
        (lathe(curve([(0, 0), (.028, 0), (.029, .026), (.020, .026), (.020, .036), (.042, .058), (.044, .148), (.046, .162), (0, .162)], 2)), tube_c),
        (box((0, .166, 0), .046, .010, .010, .004), '#fffdf4'),
        (ell((0, .095, .042), .012, .016, .005), '#4ca4d8'),
    ], voxel=.0036, tris_max=850, clay_amp=.0002)
    return [ob]


@P('dauchan', elev=55, azim=-10)
def dauchan():
    """Cluster of 3 cute muddy cat pawprints on a subtle sandy-stone pad (large enough for kids)."""
    parts = [(ell((0, .008, 0), .175, .009, .145), '#eadec2')]
    for px, pz, ang in ((-.082, .040, -18), (.008, -.035, 10), (.088, .028, -8)):
        a = math.radians(ang)
        R = lambda u, v: (px + u * math.cos(a) - v * math.sin(a), .019, pz + u * math.sin(a) + v * math.cos(a))
        parts.append((ell(R(0, .010), .024, .008, .020, (0, ang, 0)), '#6a5046'))
        for tx, tz in ((-.022, -.020), (-.008, -.030), (.009, -.030), (.023, -.020)):
            parts.append((ell(R(tx, tz), .0095, .007, .0105), '#6a5046'))
    return [sculpt('dauchan', parts, voxel=.0040, tris_max=950, clay_amp=.0002, ao=.25)]


@P('chiecla', elev=45, azim=-18)
def chiecla():
    """Bright golden-green fallen leaf with raised stem and veins."""
    body = [ell((0, .018, 0), .125, .012, .072, (0, 12, 0)), cap((-.165, .022, -.02), (.135, .018, .018), .009, .005)]
    c = lambda P, n: mix('#e8b842', '#7cc050', ss(P[:, 0], -.11, .09))
    veins = [cap((-.06 + .04 * k, .026, -.005), (-.02 + .04 * k, .025, s * .045), .0045, .003) for k in range(3) for s in (-1, 1)]
    return [sculpt('chiecla', [(body, c), (veins, '#c89030')], voxel=.0042, tris_max=720, clay_amp=.0003)]


@P('viensoi', elev=38, azim=-24)
def viensoi():
    """Smooth river pebble with a visible dark-brown mud smudge."""
    parts = [
        (ell((0, .038, 0), .110, .042, .086, (0, -15, 0)), lambda P, n: mix('#b8c6d0', '#eef2f2', ss(n[:, 1], -.2, .9))),
        (ell((.025, .072, .018), .046, .012, .034, (6, 20, -6)), '#6e4c36'),
        (ell((-.018, .070, -.016), .024, .010, .018), '#7a563e'),
    ]
    return [sculpt('viensoi', parts, voxel=.0042, tris_max=680, clay_amp=.0004)]


@P('cocnuoc', elev=20, azim=-20)
def cocnuoc():
    """Cute pale-blue glass cup filled with water."""
    cup = [lathe(curve([(0, 0), (.036, 0), (.042, .096), (.038, .096), (.033, .014), (0, .014)], 2))]
    wat = [cyl((0, .015, 0), (0, .078, 0), .035, .037, n=18)]
    return [sculpt('cocnuoc', [(cup, '#dff4ff'), (wat, '#74ccf0')], voxel=.0034, tris_max=580, clay_amp=.0001)]


@P('binhloc', elev=18, azim=-24)
def binhloc():
    """Clear sky-blue home water pitcher on the dining table."""
    body = [lathe(curve([(0, 0), (.068, 0), (.082, .072), (.072, .165), (.054, .210), (.062, .225), (0, .225)], 3))]
    handle = [ring((.078, .125, 0), .048, .011, axis='z', n=20, a0=-75, a1=75)]
    spout = [cap((-.052, .195, 0), (-.088, .222, 0), .020, .011)]
    lid = [ell((0, .230, 0), .060, .018, .060), ball((0, .250, 0), .016)]
    return [sculpt('binhloc', [
        (body, lambda P, n: mix('#8cd8f6', '#dff6ff', ss(n[:, 1], -.2, .9))),
        (handle + spout + lid, '#3c86aa'),
    ], voxel=.0045, tris_max=980, clay_amp=.0002)]


@P('khantam', elev=30, azim=-22)
def khantam():
    """Folded warm peach and blue bath towel stack."""
    return [sculpt('khantam', [
        (box((0, .024, 0), .135, .024, .095, .014), '#f6b49c'),
        (box((0, .066, 0), .122, .020, .086, .013), '#8ad0e4'),
        (box((0, .096, 0), .105, .014, .076, .010), '#fff4dc'),
    ], voxel=.0042, tris_max=760, clay_amp=.0003)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
