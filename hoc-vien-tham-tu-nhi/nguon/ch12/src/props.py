"""Sculpted props for Chapter 12: Lời Hứa Bị Bỏ Quên."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


def _dolphin_emblem(cx, cy, cz, scale=1.0, rot=(90, 0, 0)):
    """Simple rounded stylized dolphin silhouette for book cover / bookmark relief."""
    s = scale
    parts = [
        ell((cx, cy, cz), .048 * s, .016 * s, .026 * s, rot),
        ell((cx + .034 * s, cy + .004 * s, cz + .006 * s), .024 * s, .014 * s, .020 * s, (rot[0], rot[1], rot[2] - 18)),
        cap((cx - .038 * s, cy + .002 * s, cz - .006 * s), (cx - .068 * s, cy + .002 * s, cz - .018 * s), .011 * s, .005 * s),
        ell((cx - .072 * s, cy + .002 * s, cz - .012 * s), .010 * s, .008 * s, .022 * s, rot),
        ell((cx + .002 * s, cy + .004 * s, cz + .026 * s), .014 * s, .008 * s, .016 * s, rot),
    ]
    return parts


@P('sachcaheo', elev=34, azim=-22)
def sachcaheo():
    """Mây's ocean-blue picture book 'Cá Heo Nhỏ' lying flat with a cream dolphin motif."""
    cover = [
        box((0, .020, 0), .118, .020, .148, .008),
        box((-.114, .020, 0), .014, .022, .150, .006),
    ]
    pages = [box((.006, .020, 0), .108, .015, .140, .004)]
    wave = [
        box((0, .042, -.072), .102, .004, .022, .003),
        ell((-.038, .042, -.048), .046, .004, .014),
        ell((.036, .042, -.048), .046, .004, .014),
    ]
    dolphin = [
        ell((-.004, .045, .020), .046, .008, .024, (0, 12, 0)),
        ell((.038, .045, .012), .022, .007, .014, (0, -14, 0)),
        ell((-.052, .045, .036), .010, .006, .024, (0, 32, 0)),
        ell((-.002, .045, -.004), .013, .006, .016, (0, -18, 0)),
    ]
    title_bar = [box((0, .043, .092), .078, .004, .016, .003)]
    return [sculpt('sachcaheo', [
        (cover, lambda P, n: mix('#3c80a6', '#5a9cb4', ss(P[:, 2], -.14, .14))),
        (pages, '#fffaf0'),
        (wave, '#8bcfec'),
        (dolphin, '#fffaf0'),
        (title_bar, '#f2c04c'),
    ], voxel=.0042, tris_max=1150, clay_amp=.0002)]


@P('sachmoi', elev=34, azim=-22)
def sachmoi():
    """Nhím's cheerful new apricot-coral storybook lying flat with a yellow star badge."""
    cover = [
        box((0, .022, 0), .118, .022, .148, .008),
        box((-.114, .022, 0), .014, .024, .150, .006),
    ]
    pages = [box((.006, .022, 0), .108, .016, .140, .004)]
    stripe = [box((0, .045, -.058), .110, .004, .026, .003)]
    badge = [extr(star(.046, .022), .008, (.004, .046, .030), rot=(90, 0, 0))]
    return [sculpt('sachmoi', [
        (cover, lambda P, n: mix('#e87e68', '#f6a48e', ss(P[:, 2], -.14, .14))),
        (pages, '#fffaf0'),
        (stripe, '#d2ecdf'),
        (badge, '#ffc84a'),
    ], voxel=.0042, tris_max=980, clay_amp=.0002)]


@P('kepsach', elev=18, azim=-16)
def kepsach():
    """Cute blue dolphin bookmark with a soft coral ribbon tassel — big enough for kids to spot and tap."""
    card = [box((0, .112, 0), .052, .105, .010, .006)]
    dolphin_head = [
        ell((0, .232, .002), .058, .045, .020),
        ell((.052, .220, .002), .028, .018, .016, (0, 0, -16)),
        ell((-.042, .252, .002), .020, .028, .012, (0, 0, 32)),
        ell((-.044, .212, .002), .022, .012, .011, (0, 0, -28)),
    ]
    belly = [ell((.005, .218, .018), .036, .020, .008)]
    eye = [ball((.025, .240, .021), .0075)]
    tassel = [
        cap((0, .225, 0), (0, .305, 0), .0075, .0075),
        cap((0, .305, 0), (.032, .326, 0), .0075, .006),
        ell((.040, .300, 0), .018, .030, .012),
    ]
    return [sculpt('kepsach', [
        (card, lambda P, n: mix('#3c80a6', '#70bee8', ss(P[:, 1], 0.01, 0.22))),
        (dolphin_head, '#4a98c0'),
        (belly, '#fffaf0'),
        (eye, '#3c3038'),
        (tassel, '#f0826c'),
    ], voxel=.0042, tris_max=980, clay_amp=.0002)]


@P('khoigo', elev=26, azim=-24)
def khoigo():
    """Stack of three pastel wooden toy blocks placed on top of Nhím's forgotten book."""
    return [sculpt('khoigo', [
        (box((-.045, .036, .012), .040, .036, .040, .008, (0, 12, 0)), '#e87e68'),
        (box((.046, .036, -.010), .040, .036, .040, .008, (0, -14, 0)), '#7ab4ec'),
        (box((.002, .102, .002), .036, .034, .036, .008, (0, 6, 0)), '#f6bc4c'),
    ], voxel=.0045, tris_max=820, clay_amp=.0003)]


@P('vitcon', elev=24, azim=-28)
def vitcon():
    """Cute round pastel-yellow wooden toy duck sitting next to the blocks."""
    body = [
        ell((0, .048, 0), .058, .044, .072),
        ell((0, .072, -.058), .024, .022, .024, (24, 0, 0)),
        ball((0, .106, .038), .038),
    ]
    wings = [
        ell((-.052, .054, -.004), .016, .026, .040, (0, 10, 14)),
        ell((.052, .054, -.004), .016, .026, .040, (0, -10, -14)),
    ]
    beak = [ell((0, .100, .078), .020, .011, .020)]
    eyes = [ball((-.018, .116, .068), .006), ball((.018, .116, .068), .006)]
    return [sculpt('vitcon', [
        (body + wings, '#f6d268'),
        (beak, '#e87e68'),
        (eyes, '#3c3038'),
    ], voxel=.0042, tris_max=920, clay_amp=.0002)]


@P('giocdo', elev=28, azim=-20)
def giocdo():
    """Warm woven toy basket on Nhím's desk for tidying up the blocks and duck."""
    shell = [lathe(curve([
        (0, 0), (.115, 0), (.142, .070), (.152, .148), (.138, .152), (.130, .144), (.118, .024), (0, .024)
    ], 2))]
    rim = [ring((0, .148, 0), .142, .015, axis='y', n=24)]
    handles = [
        ring((-.145, .158, 0), .026, .009, axis='x', n=14, a0=0, a1=180),
        ring((.145, .158, 0), .026, .009, axis='x', n=14, a0=0, a1=180),
    ]
    stripe = [ring((0, .086, 0), .139, .009, axis='y', n=24)]
    return [sculpt('giocdo', [
        (shell, lambda P, n: mix('#c49b6c', '#e0be8e', ss(np.sin(P[:, 1] * 140), -.2, .2) * .45)),
        (rim + handles, '#98704e'),
        (stripe, '#4a88a6'),
    ], voxel=.0055, tris_max=1150, clay_amp=.0003)]


@P('capnhim', elev=18, azim=-22)
def capnhim():
    """Nhím's cheerful sage-teal & butter-yellow backpack where the promise sticky note goes."""
    body = [
        box((0, .150, 0), .132, .146, .074, .034),
        box((0, .106, .070), .102, .070, .030, .020),
    ]
    flap = [box((0, .238, .034), .128, .048, .062, .026, (14, 0, 0))]
    straps = [
        cap((-.072, .270, -.068), (-.084, .058, -.088), .018, .015),
        cap((.072, .270, -.068), (.084, .058, -.088), .018, .015),
        ring((0, .308, -.016), .034, .009, axis='z', n=18, a0=0, a1=180),
    ]
    badge = [ball((0, .212, .094), .020)]
    return [sculpt('capnhim', [
        (body, '#4a9478'),
        (flap, '#f6bc4c'),
        (straps, '#fff4dc'),
        (badge, '#e87e68'),
    ], voxel=.0058, tris_max=1250, clay_amp=.0003)]


@P('giaynho', elev=20, azim=-12)
def giaynho():
    """Bright soft-yellow promise sticky note with tiny coral doodle mark and tape strip."""
    paper = [box((0, .070, 0), .070, .068, .007, .004)]
    tape = [box((0, .134, .006), .028, .012, .005, .003)]
    lines = [
        box((0, .088, .009), .044, .005, .004, .002),
        box((-.006, .066, .009), .038, .005, .004, .002),
        ell((.026, .046, .009), .014, .012, .004),
    ]
    return [sculpt('giaynho', [
        (paper, lambda P, n: mix('#f6d268', '#fff4b8', ss(P[:, 1], 0.0, 0.14))),
        (tape, '#d2ecdf'),
        (lines, '#e87e68'),
    ], voxel=.0036, tris_max=650, clay_amp=.0001)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing golden-and-teal star emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffc84a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#3c80a6'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
