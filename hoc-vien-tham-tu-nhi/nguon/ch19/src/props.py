"""Sculpted props for Chapter 19: Khi Bé Bị Điểm Kém (Vụ án Bài Kiểm Tra)."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('baikiemtra', elev=18, azim=-14)
def baikiemtra():
    """Small folded math test paper (<=22 cm tall) with bright coral header bar and blue ruled lines."""
    sheet = [
        box((0, .105, 0), .078, .102, .006, .004),
        # gently folded top-right dog-ear corner
        box((.060, .186, .006), .020, .020, .005, .003, (12, -14, 38)),
    ]
    sheet_c = lambda P, n: mix(
        mix('#fffaf0', '#f4ebd8', ss(-n[:, 1], -.1, .9) * .35),
        '#f28c7c',
        ss(P[:, 1], .170, .178),
    )
    # bold sculpted coral-red "3" badge on top right + ruled writing lines
    badge = [ell((.042, .148, .0085), .022, .024, .0045)]
    lines = [box((-.018, .124 - .022 * k, .007), .044 - .006 * (k % 2), .0038, .0025, .001) for k in range(5)]
    # small green tick mark bar & coral x-marks to hint right/wrong problems
    ok_bar = [cap((-.056, .130, .008), (-.044, .120, .008), .004), cap((-.044, .120, .008), (-.030, .138, .008), .004)]
    bad_x = [
        cap((.018, .062, .008), (.038, .044, .008), .004),
        cap((.038, .062, .008), (.018, .044, .008), .004),
    ]
    return [sculpt('baikiemtra', [
        (sheet, sheet_c),
        (badge, '#e8604c'),
        (lines, '#6a98c0'),
        (ok_bar, '#4a9e6e'),
        (bad_x, '#e8604c'),
    ], voxel=.0038, tris_max=980, clay_amp=.00025, ao=.28)]


@P('cap_ti', elev=18, azim=-24)
def cap_ti():
    """Tí's cute sky-blue & cream school backpack resting beside the boulder on the hillside."""
    body = [
        box((0, .148, 0), .128, .145, .074, .034),
        box((0, .106, .068), .098, .068, .030, .020),
    ]
    flap = [box((0, .232, .035), .124, .046, .060, .026, (14, 0, 0))]
    straps = [
        cap((-.072, .265, -.068), (-.084, .056, -.088), .017, .015),
        cap((.072, .265, -.068), (.084, .056, -.088), .017, .015),
        ring((0, .300, -.016), .034, .0085, axis='z', n=18, a0=0, a1=180),
    ]
    star_btn = [extr(star(.024, .011), .010, (0, .202, .094), rot=(90, 0, 0))]
    return [sculpt('cap_ti', [
        (body, '#5aa2cc'),
        (flap, '#fff6e4'),
        (straps, '#3c7a9e'),
        (star_btn, '#ffc84a'),
    ], voxel=.0055, tris_max=1350, clay_amp=.00035, ao=.3)]


@P('vong_soi', elev=10, azim=0)
def vong_soi():
    """Glowing golden-coral inspection ring + star badge placed at the right edge of wrong math rows."""
    ring_ = [ring((0, 0, 0), .054, .011, axis='z', n=22)]
    dot = [extr(star(.032, .015), .010, (0, 0, .006), rot=(0, 0, 0))]
    return [sculpt('vong_soi', [
        (ring_, '#ffc84a'),
        (dot, '#e8604c'),
    ], voxel=.0040, tris_max=520, clay_amp=0, ao=.1)]


@P('hopbut', elev=22, azim=-22)
def hopbut():
    """Cute wooden/teal pencil cup holding 3 pastel-bright pencils on the wooden mat desk."""
    cup = [lathe(curve([(0, 0), (.046, 0), (.052, .112), (.044, .114), (.041, .018), (0, .018)], 2))]
    p1 = [cap((-.018, .05, -.005), (-.032, .185, .010), .0085, .008)]
    p2 = [cap((.004, .05, -.010), (.008, .202, -.016), .0085, .008)]
    p3 = [cap((.020, .05, .008), (.038, .178, .022), .0085, .008)]
    tips = [
        ell((-.034, .194, .012), .0085, .014, .0085),
        ell((.009, .210, -.017), .0085, .014, .0085),
        ell((.040, .186, .024), .0085, .014, .0085),
    ]
    return [sculpt('hopbut', [
        (cup, '#458a88'),
        (p1, '#f0826c'),
        (p2, '#ffc84a'),
        (p3, '#7ab4ec'),
        (tips, '#f6dec0'),
    ], voxel=.0040, tris_max=760, clay_amp=.00025, ao=.28)]


@P('bando_hoc', elev=30, azim=-20)
def bando_hoc():
    """Half-unrolled cream study-map scroll with teal & gold ribbon on the mat (matches t3.l4)."""
    roll = [
        cyl((-.13, .022, -.085), (-.13, .022, .085), .022, .022, n=16),
        box((-.015, .010, 0), .120, .009, .085, .005),
        cyl((.105, .022, -.085), (.105, .022, .085), .022, .022, n=16),
    ]
    trail = [
        cap((-.09, .021, .035), (-.02, .021, -.010), .006),
        cap((-.02, .021, -.010), (.055, .021, .025), .006),
    ]
    star_pt = [extr(star(.024, .011), .008, (.058, .023, .025), rot=(0, 0, 0))]
    return [sculpt('bando_hoc', [
        (roll, '#fff4dc'),
        (trail, '#458a88'),
        (star_pt, '#ffc84a'),
    ], voxel=.0040, tris_max=760, clay_amp=.0003, ao=.28)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
