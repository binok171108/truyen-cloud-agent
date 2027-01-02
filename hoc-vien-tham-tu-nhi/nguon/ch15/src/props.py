"""Sculpted props for Chapter 15: Chiếc Thang Máy Đột Ngột Dừng."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


def _door_leaf(name, side, w=0.66, h=1.88, d=0.055):
    """Single pastel brushed elevator door leaf with warm brass trim and small tinted window."""
    cx = side * (w * 0.5 + 0.01)
    # Soft cream-blue metallic pastel panel (no dark gray!)
    def leaf_col(P, n):
        base = mix('#d6e2ec', '#eef2f6', ss(P[:, 1], 0.0, h))
        stripe = ss(-(np.abs(P[:, 1] - 0.88) - 0.045), -0.008, 0.008)
        return mix(base, '#f2b886', stripe * 0.85)

    body = [box((cx, h * 0.5, 0), w * 0.5, h * 0.5, d * 0.5, 0.012)]
    # Narrow brass meeting-edge strip facing center seam
    edge_x = side * 0.022
    edge = [box((edge_x, h * 0.5, d * 0.45), 0.014, h * 0.49, 0.012, 0.004)]
    # Soft sky-blue narrow safety window near top
    win_x = side * (w * 0.5 + 0.01)
    win = [box((win_x, 1.38, d * 0.46), 0.14, 0.22, 0.010, 0.012)]
    win_trim = [
        box((win_x, 1.61, d * 0.50), 0.165, 0.016, 0.012, 0.004),
        box((win_x, 1.15, d * 0.50), 0.165, 0.016, 0.012, 0.004),
    ]
    return sculpt(name, [
        (body, leaf_col),
        (edge + win_trim, '#d8b068'),
        (win, '#a8daf0'),
    ], voxel=.012, tris_max=650, clay_amp=.0002, ao=.18)


@P('cuathang_a', elev=12, azim=-18)
def cuathang_a():
    """Sliding double elevator doors (`canhT` left, `canhP` right), reused in zone a and zone c."""
    return [_door_leaf('canhT', -1), _door_leaf('canhP', 1)]


@P('bangnut_a', elev=10, azim=-20)
def bangnut_a():
    """Lobby call-button panel with a prominent music-note button (`nutnhac`)."""
    than = sculpt('than', [
        (box((0, 0.21, 0), 0.115, 0.21, 0.026, 0.014), '#f3ece0'),
        (box((0, 0.21, -0.006), 0.128, 0.225, 0.018, 0.014), '#d8a862'),
        # Up/down little indicator chevrons above button
        (ell((-0.03, 0.34, 0.024), 0.022, 0.022, 0.008), '#7ab4ec'),
        (ell((0.03, 0.34, 0.024), 0.022, 0.022, 0.008), '#a8c8b8'),
        # Lower decorative island icon dots
        (ell((-0.035, 0.08, 0.024), 0.020, 0.020, 0.007), '#f29eb6'),
        (ell((0.035, 0.08, 0.024), 0.020, 0.020, 0.007), '#94cc62'),
    ], voxel=.0055, tris_max=620, clay_amp=.0002, ao=.2)

    # Raised music-note button (`nutnhac`) centered at y=0.21
    note = [
        ell((-0.012, 0.185, 0.050), 0.017, 0.013, 0.008, (0, 0, 18)),
        cap((0.002, 0.188, 0.050), (0.002, 0.242, 0.050), 0.0055),
        cap((0.002, 0.240, 0.050), (0.026, 0.228, 0.050), 0.0055),
    ]
    nutnhac = sculpt('nutnhac', [
        (cyl((0, 0.21, 0.022), (0, 0.21, 0.048), 0.052, 0.048, n=24), '#4a98b8'),
        (note, '#ffe47a'),
    ], voxel=.0035, tris_max=340, clay_amp=0, ao=.1, pivot=(0, 0.21, 0.022))
    return [than, nutnhac]


@P('bangnut', elev=10, azim=-16)
def bangnut():
    """Inside-elevator panel: island buttons (`than`), yellow bell (`nutchuong`), intercom (`loano`), lamp (`denloa`)."""
    # Panel spans roughly x in [-0.22, 0.22], y in [0, 0.72]
    island_btns = [
        ((-0.095, 0.36, 0.028), '#7ab4ec'),   # sky island
        ((0.095, 0.36, 0.028), '#f29eb6'),    # coral/pink island
        ((-0.095, 0.25, 0.028), '#84c47c'),   # green island
        ((0.095, 0.25, 0.028), '#b89ad8'),    # music lavender island
    ]
    than_parts = [
        (box((0, 0.36, 0), 0.22, 0.36, 0.030, 0.018), '#f7f1e6'),
        (box((0, 0.36, -0.008), 0.242, 0.382, 0.022, 0.020), '#c89e60'),
        # Subtle brass divider between intercom (top) and buttons (lower)
        (box((0, 0.455, 0.028), 0.19, 0.010, 0.009, 0.004), '#d8b068'),
    ]
    for c, col in island_btns:
        than_parts.append((cyl(c, (c[0], c[1], c[2] + 0.022), 0.044, 0.040, n=20), col))
        than_parts.append((ell((c[0], c[1], c[2] + 0.024), 0.018, 0.018, 0.007), '#fffaf0'))
    than = sculpt('than', than_parts, voxel=.0065, tris_max=820, clay_amp=.0002, ao=.2)

    # Prominent yellow emergency bell button centered at (0, 0.115, 0.026)
    bell = [
        lathe(curve([(0, -0.030), (0.036, -0.028), (0.032, -0.012), (0.024, 0.016), (0.010, 0.028), (0, 0.030)], 2),
              (0, 0.115, 0.064), rot=(0, 0, 0), n=16, kz=0.35),
        ball((0, 0.078, 0.064), 0.010),
        ball((0, 0.150, 0.064), 0.009),
    ]
    nutchuong = sculpt('nutchuong', [
        (cyl((0, 0.115, 0.026), (0, 0.115, 0.058), 0.074, 0.068, n=24), '#ffc84a'),
        (bell, '#8e5a30'),
    ], voxel=.0040, tris_max=420, clay_amp=0, ao=.12, pivot=(0, 0.115, 0.026))

    # Friendly rounded intercom speaker grille (`loano`) centered at (-0.045, 0.585, 0.030)
    slats = [box((-0.045, 0.535 + k * 0.026, 0.050), 0.082, 0.0075, 0.009, 0.003) for k in range(5)]
    loano = sculpt('loano', [
        (box((-0.045, 0.585, 0.034), 0.112, 0.088, 0.018, 0.014), '#458a88'),
        (slats, '#fff4dc'),
    ], voxel=.0045, tris_max=360, clay_amp=0, ao=.15, pivot=(-0.045, 0.585, 0.034))

    # Indicator light right beside the intercom speaker (`denloa`) at (0.125, 0.585, 0.034)
    denloa = sculpt('denloa', [
        (ring((0.125, 0.585, 0.034), 0.036, 0.008, axis='z', n=20), '#c89e60'),
        (ell((0.125, 0.585, 0.040), 0.030, 0.030, 0.018), '#c8e8c8'),
    ], voxel=.0035, tris_max=220, clay_amp=0, ao=.05, pivot=(0.125, 0.585, 0.036))
    return [than, nutchuong, loano, denloa]


@P('notnhac', elev=16, azim=-24)
def notnhac():
    """Cute golden music-note display stand for Đảo Âm Nhạc (Zone c)."""
    parts = [
        (cyl((0, 0, 0), (0, 0.045, 0), 0.18, 0.16, n=22), '#e8d8be'),
        (cyl((0, 0.045, 0), (0, 0.52, 0), 0.13, 0.12, n=20), '#fffaf0'),
        (cyl((0, 0.52, 0), (0, 0.56, 0), 0.16, 0.16, n=22), '#458a88'),
        # Sculpted double eighth-note beamed trophy on top
        (ell((-0.075, 0.65, 0), 0.056, 0.040, 0.028, (0, 0, 20)), '#ffc84a'),
        (ell((0.068, 0.69, 0), 0.056, 0.040, 0.028, (0, 0, 20)), '#ffc84a'),
        (cap((-0.030, 0.655, 0), (-0.030, 0.89, 0), 0.016), '#f2b84c'),
        (cap((0.112, 0.695, 0), (0.112, 0.93, 0), 0.016), '#f2b84c'),
        (cap((-0.030, 0.89, 0), (0.112, 0.93, 0), 0.020), '#f2b84c'),
    ]
    return [sculpt('notnhac', parts, voxel=.008, tris_max=720, clay_amp=.0003, ao=.2)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing golden-and-purple detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
