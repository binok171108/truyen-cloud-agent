"""Sculpted props for Chapter 20: Cuộc Chiến Giành Đồ Chơi (Vụ án Xe Khủng Long)."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('gheluoi', elev=20, azim=-24)
def gheluoi():
    """Cozy peach-and-cream puppy-paw beanbag chair ('ghế lười chân cún')."""
    base = [
        ell((0, .145, 0), .34, .145, .30),
        ell((0, .185, -.04), .29, .15, .24, (-12, 0, 0)),
    ]
    back = [
        ell((0, .33, -.17), .25, .17, .12, (-18, 0, 0)),
    ]
    # Puppy-paw cushion pad: large central coral-peach pad + 4 soft toe beans on backrest front
    big_pad = [ell((0, .27, -.055), .105, .078, .035, (-18, 0, 0))]
    toes = [
        ell((dx, dy, -.068), .044, .048, .030, (-18, 0, rot_z))
        for dx, dy, rot_z in ((-.125, .36, 22), (-.048, .41, 8), (.048, .41, -8), (.125, .36, -22))
    ]
    # Two cute little cream dog-paw armrests peeking out on front sides
    side_paws = [
        ell((s * .27, .16, .16), .085, .062, .085) for s in (-1, 1)
    ]
    toe_dots = [
        ell((s * .27 + dx, .17, .232), .020, .022, .016)
        for s in (-1, 1) for dx in (-.036, 0, .036)
    ]
    # Little floppy cream puppy ears flanking the top of the backrest
    ears = [
        ell((s * .23, .43, -.16), .058, .092, .046, (-14, 0, s * -28)) for s in (-1, 1)
    ]
    body_c = lambda P, n: mix('#f8e4d0', '#f4c8b4', ss(-n[:, 1] + P[:, 2] * -.4, -.2, .8) * .55)
    return [sculpt('gheluoi', [
        (base + back, body_c),
        (big_pad + toes, '#f08c78'),
        (side_paws, '#fff6e8'),
        (toe_dots, '#f09482'),
        (ears, '#f2c0a4'),
    ], voxel=.0085, tris_max=1600, clay_amp=.0008, ao=.28)]


@P('xekhunglong', elev=18, azim=-34)
def xekhunglong():
    """Chunky one-seat toy dinosaur ride-on car ('xe khủng long') facing +X."""
    # Friendly rounded mint-green dino body & tail extending -X, cute head extending +X
    body = [
        box((0, .145, 0), .20, .072, .125, .038),
        ell((-.21, .165, 0), .11, .065, .072, (0, 0, -18)),
        cap((-.26, .18, 0), (-.35, .24, 0), .040, .018),
    ]
    # Cute rounded dino snout + neck leaning forward (+X)
    neck_head = [
        cap((.14, .18, 0), (.21, .29, 0), .072, .062),
        ell((.26, .315, 0), .102, .078, .086),
        ell((.31, .285, 0), .058, .042, .068),
    ]
    # Golden-yellow dorsal spines along back & tail (instant dinosaur silhouette!)
    spines = [
        ell((-.28, .25, 0), .024, .030, .014, (0, 0, -32)),
        ell((-.20, .23, 0), .026, .032, .015, (0, 0, -18)),
        ell((.19, .36, 0), .026, .030, .015, (0, 0, 12)),
        ell((.25, .395, 0), .026, .032, .015, (0, 0, 22)),
    ]
    # Clearly ONE recessed coral-yellow seat cushion + low backrest so kids see "1 seat only!"
    seat = [
        box((-.02, .225, 0), .115, .022, .105, .016),
        box((-.135, .285, 0), .026, .068, .102, .014, (0, 0, 14)),
    ]
    # Cute mini steering bar right in front of the single seat
    steer = [
        cap((.12, .215, 0), (.10, .295, 0), .016),
        ring((.096, .302, 0), .046, .012, axis='x', n=16),
    ]
    # 4 chunky wheels with cream hubs
    wheels = [
        cyl((wx, .075, wz - .022), (wx, .075, wz + .022), .075, .075, n=16)
        for wx in (-.145, .145) for wz in (-.142, .142)
    ]
    hubs = [
        cyl((wx, .075, wz - .026), (wx, .075, wz + .026), .036, .036, n=12)
        for wx in (-.145, .145) for wz in (-.142, .142)
    ]
    # Friendly eyes on both sides of the dino head + rosy cheek spots
    eyes = [ell((.27, .335, s * .076), .022, .026, .014) for s in (-1, 1)]
    glint = [ell((.278, .344, s * .086), .008, .010, .006) for s in (-1, 1)]
    cheeks = [ell((.235, .298, s * .082), .022, .014, .010) for s in (-1, 1)]
    belly_c = lambda P, n: mix('#6ab87e', '#b8e09c', ss(-n[:, 1] + .15, -.1, .8) * .55)
    return [sculpt('xekhunglong', [
        (body + neck_head, belly_c),
        (spines, '#ffc84a'),
        (seat, '#f0826c'),
        (steer, '#3c80a6'),
        (wheels, '#4c4658'),
        (hubs, '#fff4dc'),
        (eyes, '#342c38'),
        (glint, '#fffaf0'),
        (cheeks, '#f29eb6'),
    ], voxel=.0068, tris_max=1900, clay_amp=.0004, ao=.28)]


@P('donghocat', elev=16, azim=-18)
def donghocat():
    """Blue wooden hourglass ('đồng hồ cát xanh lam') with spinning frame (`bau`) and clearly visible golden sand."""
    bau_parts = []
    # Top & bottom round sky-blue wooden end-caps
    for sy in (-.155, .155):
        bau_parts.append((cyl((0, .19 + sy - .020, 0), (0, .19 + sy + .020, 0), .105, .105, n=20), '#3c80a6'))
        bau_parts.append((cyl((0, .19 + sy - .026, 0), (0, .19 + sy + .026, 0), .088, .088, n=18), '#70bee8'))
    # 3 slender cream-wood pillars placed symmetrically (left-front, right-front, center-back) so front sand is unobstructed!
    pillars = [
        cap((math.cos(a) * .088, .042, math.sin(a) * .088),
            (math.cos(a) * .088, .338, math.sin(a) * .088), .010)
        for a in (math.radians(32), math.radians(148), math.radians(270))
    ]
    bau_parts.append((pillars, '#fff4dc'))
    # Cute brass center ring band around the glass waist
    bau_parts.append((ring((0, .19, 0), .028, .009, axis='y', n=16), '#f2b84c'))
    # Open-front sky-blue glass back-shell + left/right specular glass contour tubes so golden sand is 100% visible!
    prof = curve([
        (0, .052), (.068, .052), (.072, .085), (.052, .145),
        (.020, .190),
        (.052, .235), (.072, .295), (.068, .328), (0, .328),
    ], 2)
    # Recessed back half-shell (shifted slightly -Z, flattened in Z)
    back_shell = [
        cyl((0, y0, -.016), (0, y1, -.016), max(.012, r0), max(.012, r1), n=16)
        for (r0, y0), (r1, y1) in zip(prof[:-1], prof[1:]) if y1 > y0
    ]
    bau_parts.append((back_shell, lambda P, n: np.where(P[:, 2:3] < -.006, hexrgb('#d8f0fa'), hexrgb('#eaf6fc'))))
    # Left/right curved front glass contour ribs framing the open cavity like cartoon glass glare
    side_ribs = []
    for s in (-1, 1):
        pts = [(s * r, y, .016) for r, y in prof[1:-1]]
        side_ribs.extend(cap(a, b, .0065) for a, b in zip(pts[:-1], pts[1:]))
    bau_parts.append((side_ribs, '#fffaf0'))
    # 2 top/bottom cap pairs (4 items) + pillars (1) + waist ring (1) = 6 items before glass!
    bau_parts_clean = bau_parts[:6]
    arc_glass = []
    for (r0, y0), (r1, y1) in zip(prof[1:-2], prof[2:-1]):
        if r0 < .015 and r1 < .015:
            continue
        rm = max(.014, (r0 + r1) * 0.5)
        ym = (y0 + y1) * 0.5
        for ang_deg in range(195, 346, 25):
            ar = math.radians(ang_deg)
            arc_glass.append(ell((math.cos(ar) * rm * 0.96, ym, math.sin(ar) * rm * 0.96), .018, max(.016, abs(y1 - y0) * 0.65), .018))
    bau_parts_clean.append((arc_glass, '#cfeaf6'))
    bau_parts_clean.append((side_ribs, '#fffaf0'))
    bau = sculpt('bau', bau_parts_clean, voxel=.0048, tris_max=1500, clay_amp=.0002, ao=.18, pivot=(0, .19, 0))

    # Separate gravity-oriented bright golden sand nodes sitting cleanly inside the open-front glass cavity!
    cat_tren = sculpt('cat_tren', [
        (lathe([(0, .192), (.020, .206), (.058, .278), (.058, .300), (0, .300)]), '#f2a82e'),
    ], voxel=.0040, tris_max=340, clay_amp=0, ao=.12, pivot=(0, .192, 0))

    cat_duoi = sculpt('cat_duoi', [
        (lathe([(0, .056), (.062, .056), (.060, .078), (.030, .132), (0, .150)]), '#ffc84a'),
    ], voxel=.0040, tris_max=340, clay_amp=0, ao=.12, pivot=(0, .056, 0))

    return [bau, cat_tren, cat_duoi]


@P('bangluot', elev=42, azim=-10)
def bangluot():
    """Blue turn-order tray ('bảng xếp lượt chơi') with two recessed slots (1 gold dot left, 2 blue dots right)."""
    tray = [box((0, .014, 0), .24, .014, .115, .010)]
    rim = [
        box((0, .024, -.105), .24, .010, .012, .006),
        box((0, .024, .105), .24, .010, .012, .006),
        box((-.23, .024, 0), .012, .010, .115, .006),
        box((.23, .024, 0), .012, .010, .115, .006),
        box((0, .024, 0), .010, .010, .105, .005),
    ]
    slot1 = [box((-.115, .028, 0), .098, .003, .086, .002)]
    slot2 = [box((.115, .028, 0), .098, .003, .086, .002)]
    # Clear raised pips on front rim: 1 gold dot under slot 1, 2 sky dots under slot 2
    pip1 = [ell((-.115, .034, .088), .014, .007, .014)]
    pip2 = [ell((.095, .034, .088), .013, .007, .013), ell((.135, .034, .088), .013, .007, .013)]
    return [sculpt('bangluot', [
        (tray, '#4a88a6'),
        (rim, '#fff4dc'),
        (slot1, '#fde4dc'),
        (slot2, '#dceef8'),
        (pip1, '#ffc84a'),
        (pip2, '#45a3dc'),
    ], voxel=.0042, tris_max=880, clay_amp=.0002, ao=.20)]


@P('the_deoem', elev=44, azim=-10)
def the_deoem():
    """Turn-order card 1 representing Dẻo em (pink tile + cute mini Dẻo em face & orange scarf)."""
    base = [box((0, .012, 0), .076, .012, .068, .008)]
    face = [ell((0, .024, -.010), .030, .008, .028)]
    scarf = [box((0, .026, .024), .028, .007, .011, .005)]
    pip = [ell((0, .026, .048), .011, .006, .011)]
    return [sculpt('the_deoem', [
        (base, '#f29eb6'),
        (face, '#4c4658'),
        (scarf, '#e87a4c'),
        (pip, '#ffc84a'),
    ], voxel=.0036, tris_max=560, clay_amp=.0002, ao=.18)]


@P('the_deo', elev=44, azim=-10)
def the_deo():
    """Turn-order card 2 representing Dẻo (amber-cream tile + cute mini Dẻo silhouette & orange scarf)."""
    base = [box((0, .012, 0), .076, .012, .068, .008)]
    face = [ell((0, .024, -.012), .036, .008, .034)]
    scarf = [box((0, .026, .026), .034, .007, .012, .005)]
    pips = [ell((-.018, .026, .048), .010, .006, .010), ell((.018, .026, .048), .010, .006, .010)]
    return [sculpt('the_deo', [
        (base, '#ffc84a'),
        (face, '#4c4658'),
        (scarf, '#e8604c'),
        (pips, '#3c80a6'),
    ], voxel=.0036, tris_max=560, clay_amp=.0002, ao=.18)]


def _mini_race_car(name, body_col, stripe_col):
    body = [
        box((0, .052, 0), .115, .028, .062, .018),
        box((-.012, .088, 0), .058, .024, .050, .016),
    ]
    stripe = [box((0, .082, 0), .108, .004, .016, .002)]
    glass = [box((.032, .092, 0), .024, .018, .044, .006, (0, 0, -24))]
    spoiler = [box((-.106, .096, 0), .014, .008, .060, .004)]
    wheels = [
        cyl((wx, .032, wz - .012), (wx, .032, wz + .012), .032, .032, n=14)
        for wx in (-.068, .068) for wz in (-.064, .064)
    ]
    hubs = [
        cyl((wx, .032, wz - .015), (wx, .032, wz + .015), .015, .015, n=10)
        for wx in (-.068, .068) for wz in (-.064, .064)
    ]
    return [sculpt(name, [
        (body, body_col),
        (stripe, stripe_col),
        (glass, '#bfe6f8'),
        (spoiler, stripe_col),
        (wheels, '#4c4658'),
        (hubs, '#fffaf0'),
    ], voxel=.0040, tris_max=820, clay_amp=.0002, ao=.20)]


@P('xedo_cam', elev=20, azim=-30)
def xedo_cam():
    """Cute coral-orange miniature toy race car for the Game Island track."""
    return _mini_race_car('xedo_cam', '#f0826c', '#fff4dc')


@P('xedo_xanh', elev=20, azim=-30)
def xedo_xanh():
    """Cute sky-blue miniature toy race car for the Game Island track."""
    return _mini_race_car('xedo_xanh', '#45a3dc', '#ffc84a')


@P('so_manhmoi', elev=26, azim=-22)
def so_manhmoi():
    """Bông's tiny teal-and-cream Clue Notebook ('Sổ Manh Mối') on the desk."""
    cover = [box((0, .018, 0), .110, .016, .086, .008)]
    pages = [box((.006, .018, 0), .100, .011, .078, .004)]
    badge = [extr(star(.028, .014), .008, (0, .036, 0), rot=(90, 0, 0))]
    spine = [box((-.104, .018, 0), .014, .018, .088, .006)]
    return [sculpt('so_manhmoi', [
        (cover, '#458a88'),
        (pages, '#fffaf0'),
        (badge, '#ffc84a'),
        (spine, '#3c80a6'),
    ], voxel=.0038, tris_max=640, clay_amp=.0002, ao=.20)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
