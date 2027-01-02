"""Sculpted props for Chapter 11: Quái Vật Trì Hoãn."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


def _mini_cat(cx, cy, cz, s=1.0, rot=(0, 0, 0)):
    """Tiny sculpted orange kitten silhouette (body, head, pointy ears, curled tail)."""
    parts = [
        (ell((cx, cy + .042 * s, cz), .036 * s, .034 * s, .030 * s, rot), '#f29a48'),
        (ball((cx, cy + .088 * s, cz + .006 * s), .028 * s), '#f6ac62'),
        (cyl((cx - .017 * s, cy + .108 * s, cz + .006 * s), (cx - .022 * s, cy + .128 * s, cz + .006 * s), .010 * s, .003 * s), '#f29a48'),
        (cyl((cx + .017 * s, cy + .108 * s, cz + .006 * s), (cx + .022 * s, cy + .128 * s, cz + .006 * s), .010 * s, .003 * s), '#f29a48'),
        (tube([(cx + .028 * s, cy + .028 * s, cz - .014 * s), (cx + .048 * s, cy + .048 * s, cz - .018 * s), (cx + .042 * s, cy + .078 * s, cz - .016 * s)], .0065 * s), '#e88a3c'),
        (ell((cx - .010 * s, cy + .092 * s, cz + .031 * s), .0045 * s, .0055 * s, .003 * s), '#3c3038'),
        (ell((cx + .010 * s, cy + .092 * s, cz + .031 * s), .0045 * s, .0055 * s, .003 * s), '#3c3038'),
        (ell((cx, cy + .082 * s, cz + .032 * s), .0055 * s, .004 * s, .003 * s), '#f28a9a'),
    ]
    return parts


@P('truyen', elev=22, azim=-24)
def truyen():
    """Closed brand-new storybook with coral cover, cream pages, and golden star badge."""
    parts = [
        (box((0, .024, 0), .125, .022, .092, .007), '#e47e68'),
        (box((.008, .024, .004), .114, .016, .084, .004), '#fffaf0'),
        (box((-.118, .024, 0), .012, .024, .094, .005), '#3c80a6'),
        (box((0, .048, 0), .126, .006, .093, .004), '#e88872'),
        (extr(star(.030, .014), .008, (0, .056, 0), rot=(90, 0, 0)), '#ffc84a'),
        (box((0, .055, -.052), .078, .004, .010, .003), '#fff4dc'),
    ]
    return [sculpt('truyen', parts, voxel=.0045, tris_max=820, clay_amp=.0002)]


@P('truyen_mo', elev=26, azim=-16)
def truyen_mo():
    """Open storybook lying flat showing the lost orange kitten and little house illustration."""
    parts = [
        (box((0, .010, 0), .175, .010, .118, .005), '#3c80a6'),
        (box((-.082, .024, 0), .078, .012, .106, .004, (0, 0, 6)), '#fffaf0'),
        (box((.082, .024, 0), .078, .012, .106, .004, (0, 0, -6)), '#fffaf0'),
        (cap((0, .018, -.108), (0, .018, .108), .009), '#c49464'),
        # Left page: cute orange kitten picture relief
        (ell((-.082, .039, .012), .026, .006, .028), '#f29a48'),
        (ell((-.082, .041, -.026), .020, .006, .018), '#f6ac62'),
        (ell((-.094, .042, -.044), .007, .005, .009), '#f29a48'),
        (ell((-.070, .042, -.044), .007, .005, .009), '#f29a48'),
        # Right page: tiny blue house + golden bell
        (box((.074, .040, .010), .030, .006, .024, .003), '#5a9cb4'),
        (extr([(-.036, -.005), (0, .032), (.036, -.005)], .010, (.074, .040, -.018), rot=(90, 0, 0)), '#e47e68'),
        (ell((.118, .041, -.018), .012, .006, .014), '#ffc84a'),
        # Soft text lines
        (box((-.082, .038, .062), .048, .003, .005, .002), '#94a9bc'),
        (box((.082, .038, .062), .048, .003, .005, .002), '#94a9bc'),
    ]
    return [sculpt('truyen_mo', parts, voxel=.0042, tris_max=980, clay_amp=.0002, ao=.2)]


@P('hopxep', elev=24, azim=-24)
def hopxep():
    """Colorful puzzle/building-block box with removable lid (`nap`)."""
    base_parts = [
        # Four shallow walls + floor so pastel blocks peek out inside
        (box((0, .012, 0), .135, .012, .105, .006), '#f2b84c'),
        (box((0, .050, -.095), .135, .044, .012, .006), '#f2b84c'),
        (box((0, .050, .095), .135, .044, .012, .006), '#e8a84c'),
        (box((-.124, .050, 0), .012, .044, .095, .006), '#e8a84c'),
        (box((.124, .050, 0), .012, .044, .095, .006), '#e8a84c'),
        # Chunky pastel wooden blocks inside
        (box((-.062, .048, -.025), .036, .028, .032, .006, (0, 12, 0)), '#5a9cb4'),
        (box((.012, .048, .015), .034, .030, .030, .006, (0, -8, 0)), '#e87a68'),
        (box((.068, .046, -.030), .030, .026, .032, .006, (0, 18, 0)), '#88c468'),
        (box((-.045, .044, .042), .032, .024, .026, .006, (0, -14, 0)), '#f29eb6'),
        (box((.005, .084, -.022), .028, .020, .028, .005, (0, 20, 0)), '#ffc84a'),
    ]
    base = sculpt('hop', base_parts, voxel=.0045, tris_max=1050, clay_amp=.0002)
    lid_parts = [
        (box((0, .106, 0), .142, .014, .112, .007), '#5a9cb4'),
        (box((0, .120, 0), .088, .006, .058, .004), '#fffaf0'),
        (box((-.024, .126, 0), .018, .005, .018, .003), '#e47e68'),
        (box((.020, .126, 0), .018, .005, .018, .003), '#ffc84a'),
    ]
    lid = sculpt('nap', lid_parts, voxel=.0045, tris_max=520, clay_amp=.0002, pivot=(0, .106, 0))
    return [base, lid]


def _drawing_board(name, painted=False):
    """Build either the multi-layer drawing sheet (for s2 & s4 swipe) or completed picture (for s5)."""
    # Slight easel tilt so kids clearly see the artwork from front cameras
    base = sculpt('to', [
        (box((0, .010, 0), .175, .010, .135, .006), '#c49464'),
        (box((0, .022, 0), .156, .005, .118, .003), '#fffaf0'),
        (box((0, .027, -.116), .058, .007, .014, .004), '#5a9cb4'),
    ], voxel=.0042, tris_max=520, clay_amp=.0001)
    # Graphite sketch lines (visible in s4 before coloring)
    netchi = sculpt('netchi', [
        (ring((-.062, .031, .018), .024, .0035, axis='y', n=16), '#5a5668'),
        (ring((-.062, .031, -.020), .017, .0035, axis='y', n=14), '#5a5668'),
        (box((.032, .031, .016), .036, .003, .028, .002), '#6a6678'),
        (tube([(-.010, .031, -.014), (.032, .031, -.054), (.074, .031, -.014)], .0035), '#5a5668'),
        (ring((.106, .031, -.018), .014, .003, axis='y', n=14), '#6a6678'),
    ], voxel=.0038, tris_max=420, clay_amp=0, ao=.1, pivot=(0, .029, 0))
    maumeo = sculpt('maumeo', [
        (ell((-.062, .033, .018), .028, .006, .026), '#f29a48'),
        (ell((-.062, .035, -.020), .020, .006, .018), '#f6ac62'),
        (ell((-.075, .036, -.036), .007, .005, .009), '#f29a48'),
        (ell((-.049, .036, -.036), .007, .005, .009), '#f29a48'),
        (ell((-.069, .040, -.020), .0035, .003, .0035), '#3c3038'),
        (ell((-.055, .040, -.020), .0035, .003, .0035), '#3c3038'),
        (tube([(-.036, .033, .022), (-.018, .034, .008)], .0055), '#e88a3c'),
    ], voxel=.0036, tris_max=440, clay_amp=0, ao=.12, pivot=(-.062, .032, .004))
    maunha = sculpt('maunha', [
        (box((.032, .033, .018), .038, .006, .030, .003), '#4a88a6'),
        (extr([(-.046, -.004), (0, .042), (.046, -.004)], .010, (.032, .034, -.016), rot=(90, 0, 0)), '#e47e68'),
        (box((.032, .038, .030), .011, .004, .014, .002), '#fff4dc'),
        (box((.012, .038, .006), .009, .004, .009, .002), '#ffeaa0'),
    ], voxel=.0038, tris_max=460, clay_amp=0, ao=.12, pivot=(.032, .033, .002))
    mauchuong = sculpt('mauchuong', [
        (ell((.106, .034, -.016), .018, .006, .022), '#ffc84a'),
        (box((.106, .036, .005), .022, .005, .005, .002), '#f2b84c'),
        (ell((.106, .036, .013), .006, .005, .006), '#e88a3c'),
        (ell((.106, .035, -.039), .006, .005, .005), '#f2b84c'),
    ], voxel=.0036, tris_max=280, clay_amp=0, ao=.1, pivot=(.106, .034, -.012))
    if painted:
        return [fuse(name, [base, maumeo, maunha, mauchuong])]
    return [base, netchi, maumeo, maunha, mauchuong]


@P('giayve', elev=48, azim=-10)
def giayve():
    """Drawing sheet with separate sketch + colored layers (orange cat, blue house, yellow bell)."""
    return _drawing_board('giayve', painted=False)


@P('buctranh', elev=48, azim=-10)
def buctranh():
    """Completed framed picture carried into the schoolbag in Scene 5."""
    return _drawing_board('buctranh', painted=True)


@P('bang4o', elev=42, azim=-10)
def bang4o():
    """Checklist clipboard with 4 distinct recessed boxes and 4 removable checkmark badges."""
    parts = [
        (box((0, .012, 0), .280, .012, .165, .008), '#c49464'),
        (box((0, .024, 0), .258, .006, .145, .004), '#fffaf0'),
        (box((0, .030, -.144), .068, .008, .014, .004), '#3c80a6'),
        # 4 pastel box borders in a clean 2x2 grid
        (box((-.122, .031, -.058), .105, .004, .054, .003), '#d2ecdf'),
        (box((.122, .031, -.058), .105, .004, .054, .003), '#fce0d4'),
        (box((-.122, .031, .062), .105, .004, .054, .003), '#dce8f6'),
        (box((.122, .031, .062), .105, .004, .054, .003), '#fff0c4'),
    ]
    board = sculpt('bang', parts, voxel=.0048, tris_max=820, clay_amp=.0002, ao=.18)
    out = [board]
    coords = [('tich1', -.062, -.058), ('tich2', .182, -.058), ('tich3', -.062, .062), ('tich4', .182, .062)]
    for name, tx, tz in coords:
        ck = sculpt(name, [
            (ell((tx, .042, tz), .028, .007, .028), '#4a9478'),
            (cap((tx - .013, .050, tz + .001), (tx - .002, .050, tz + .011), .0055), '#fffaf0'),
            (cap((tx - .002, .050, tz + .011), (tx + .014, .050, tz - .010), .0055), '#fffaf0'),
        ], voxel=.0034, tris_max=240, clay_amp=0, ao=.08, pivot=(tx, .042, tz))
        out.append(ck)
    return out


def _task_tile(name, bg, icon_parts):
    parts = [
        (box((0, .014, 0), .088, .012, .048, .007), bg),
        (box((0, .026, 0), .074, .005, .036, .004), '#fffaf0'),
    ] + icon_parts
    return [sculpt(name, parts, voxel=.0038, tris_max=480, clay_amp=.0002, ao=.15)]


@P('the1', elev=46, azim=-10)
def the1():
    """Task tile 1: Read the story (little book icon)."""
    return _task_tile('the1', '#4a88a6', [
        (box((-.022, .033, 0), .018, .005, .020, .002), '#e47e68'),
        (box((.004, .033, 0), .018, .005, .020, .002), '#f6a48e'),
        (box((.036, .033, -.010), .014, .004, .004, .002), '#5a9cb4'),
        (box((.036, .033, .008), .014, .004, .004, .002), '#5a9cb4'),
    ])


@P('the2', elev=46, azim=-10)
def the2():
    """Task tile 2: Retell the story (speech bubble icon)."""
    return _task_tile('the2', '#e47e68', [
        (ell((0, .033, -.004), .030, .006, .020), '#ffc84a'),
        (box((-.014, .033, .016), .008, .005, .009, .002, (0, 28, 0)), '#ffc84a'),
        (ell((-.012, .038, -.004), .0045, .003, .0045), '#3c3038'),
        (ell((0, .038, -.004), .0045, .003, .0045), '#3c3038'),
        (ell((.012, .038, -.004), .0045, .003, .0045), '#3c3038'),
    ])


@P('the3', elev=46, azim=-10)
def the3():
    """Task tile 3: Pencil sketch (pencil icon)."""
    return _task_tile('the3', '#4a9478', [
        (box((-.006, .034, 0), .036, .006, .010, .003, (0, -18, 0)), '#f2b84c'),
        (box((-.040, .034, .011), .010, .006, .010, .003, (0, -18, 0)), '#f29eb6'),
        (cyl((.026, .034, -.010), (.046, .034, -.017), .010, .002), '#5a5668'),
    ])


@P('the4', elev=46, azim=-10)
def the4():
    """Task tile 4: Color the picture (palette dots icon)."""
    return _task_tile('the4', '#f2b84c', [
        (ell((0, .033, 0), .040, .005, .024), '#e2b886'),
        (ell((-.022, .038, -.005), .009, .005, .009), '#f29a48'),
        (ell((0, .038, -.009), .009, .005, .009), '#4a88a6'),
        (ell((.022, .038, -.003), .009, .005, .009), '#e47e68'),
        (ell((.008, .038, .010), .008, .005, .008), '#ffc84a'),
    ])


@P('cap', elev=18, azim=-24)
def cap_hoc():
    """Cute coral-peach & cream school backpack with teal straps and wide open top slot."""
    parts = [
        (box((0, .145, 0), .135, .142, .078, .034), '#e8826e'),
        (box((0, .105, .072), .104, .068, .030, .020), '#f6a48e'),
        (box((0, .232, .038), .130, .042, .062, .026, (14, 0, 0)), '#fff4dc'),
        (cap((-.075, .265, -.072), (-.088, .055, -.090), .018, .016), '#4a88a6'),
        (cap((.075, .265, -.072), (.088, .055, -.090), .018, .016), '#4a88a6'),
        (ring((0, .302, -.018), .036, .009, axis='z', n=18, a0=0, a1=180), '#3c80a6'),
        (extr(star(.024, .011), .010, (0, .206, .098), rot=(90, 0, 0)), '#ffc84a'),
    ]
    return [sculpt('cap', parts, voxel=.0055, tris_max=1350, clay_amp=.0004)]


@P('chuong', elev=20, azim=-22)
def chuong():
    """Cute little brass/gold submission desk bell with wooden base."""
    parts = [
        (cyl((0, 0, 0), (0, .022, 0), .088, .084, n=28), '#8e6656'),
        (lathe(curve([(0, .022), (.072, .022), (.070, .048), (.052, .078), (.022, .092), (0, .094)], 3)), '#ffc84a'),
        (cyl((0, .092, 0), (0, .108, 0), .011, .011, n=14), '#8e6656'),
        (ell((0, .112, 0), .024, .009, .024), '#e47e68'),
    ]
    return [sculpt('chuong', parts, voxel=.0036, tris_max=760, clay_amp=.0002)]


@P('xepnha', elev=22, azim=-22)
def xepnha():
    """Completed puzzle-block house with a cute orange kitten sitting on its roof."""
    parts = [
        # Puzzle block base plate
        (box((0, .012, 0), .165, .012, .135, .006), '#88c468'),
        # Blue house walls
        (box((0, .088, 0), .110, .068, .088, .010), '#5a9cb4'),
        # Cream door + warm yellow windows
        (box((-.022, .066, .089), .028, .042, .008, .004), '#fff4dc'),
        (box((.046, .096, .089), .024, .022, .008, .004), '#ffeaa0'),
        (box((-.111, .092, 0), .008, .022, .024, .004), '#ffeaa0'),
        # Coral pitched gable roof
        (extr([(-.135, -.005), (0, .102), (.135, -.005)], .205, (0, .156, 0)), '#e47e68'),
        # Cute little chimney
        (box((-.062, .225, -.035), .020, .036, .020, .004), '#f2b84c'),
    ] + _mini_cat(.018, .244, .010, s=1.08)
    return [sculpt('xepnha', parts, voxel=.0045, tris_max=1500, clay_amp=.0003)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffc84a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
