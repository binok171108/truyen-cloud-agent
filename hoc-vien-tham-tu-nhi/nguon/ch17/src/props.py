"""Sculpted props for Chapter 17: Lời Mời Rủ Rê Nguy Hiểm (Hồ sao ước & thuyền giấy)."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


def _paper_boat(name, hull_col, trim_col='#fffaf0', stripe_col=None):
    """Crisp folded origami paper boat: flared pointed hull, cream rim, triangular center sail."""
    # Flared boat side walls (front & back along Z), curved slightly higher at bow/stern
    hull_pts = [
        (-0.155, 0.056), (-0.115, 0.006), (0.115, 0.006), (0.155, 0.056),
        (0.115, 0.072), (0.045, 0.054), (-0.045, 0.054), (-0.115, 0.072),
    ]
    bow_l = [(-0.180, 0.078), (-0.112, 0.006), (-0.095, 0.068)]
    bow_r = [(0.112, 0.006), (0.180, 0.078), (0.095, 0.068)]
    # Iconic cream origami center peak/sail rising cleanly above the hull
    sail_pts = [(-0.078, 0.042), (0.078, 0.042), (0.0, 0.168)]
    sail_ridge = [(-0.012, 0.042), (0.012, 0.042), (0.0, 0.172)]

    parts = [
        (extr(hull_pts, 0.024, (0, 0, -0.050), rot=(-12, 0, 0)), hull_col),
        (extr(hull_pts, 0.024, (0, 0, 0.050), rot=(12, 0, 0)), hull_col),
        (box((0, 0.016, 0), 0.116, 0.012, 0.052, 0.008), hull_col),
        (extr(bow_l, 0.028, (0, 0, 0)), hull_col),
        (extr(bow_r, 0.028, (0, 0, 0)), hull_col),
        # White folded rim along the sides so the boat reads crisp against murky water
        (cap((-0.145, 0.060, 0.056), (0.145, 0.060, 0.056), 0.010, 0.010), trim_col),
        (cap((-0.145, 0.060, -0.056), (0.145, 0.060, -0.056), 0.010, 0.010), trim_col),
        (extr(sail_pts, 0.044, (0, 0, 0)), trim_col),
        (extr(sail_ridge, 0.052, (0, 0, 0)), stripe_col or hull_col),
    ]
    return [sculpt(name, parts, voxel=.0045, tris_max=820, clay_amp=.0002, ao=.14)]


@P('thuyengiay_do', elev=22, azim=-28)
def thuyengiay_do():
    """Bắp's coral-red & cream folded paper boat."""
    return _paper_boat('thuyengiay_do', '#e8604c', '#fffaf0', '#f0826c')


@P('thuyengiay_vang', elev=22, azim=-28)
def thuyengiay_vang():
    """Cốm's sunny yellow & cream folded paper boat."""
    return _paper_boat('thuyengiay_vang', '#ffc84a', '#fffaf0', '#e88a3c')


@P('thuyengiay_xanh', elev=22, azim=-28)
def thuyengiay_xanh():
    """Tí's sky-blue & cream folded paper boat."""
    return _paper_boat('thuyengiay_xanh', '#4a98c4', '#fffaf0', '#3c80a6')


@P('bienbao', elev=14, azim=-16)
def bienbao():
    """Lakeside warning sign showing a swimmer figure crossed out inside a red ring."""
    # Timber post + cream rounded board framed in blue (#3c80a6) + red top stripe (#e8604c)
    post = [
        cyl((0, 0, -0.030), (0, 0.96, -0.030), 0.036, 0.032, n=12),
        cyl((0, 0, -0.030), (0, 0.09, -0.030), 0.080, 0.068, n=12),
    ]
    board_outer = [box((0, 0.78, 0), 0.255, 0.255, 0.028, 0.032)]
    board_face = [box((0, 0.78, 0.018), 0.215, 0.215, 0.014, 0.022)]
    # Soft blue water wave bands across the bottom of the sign face
    waves = [
        box((0, 0.655, 0.032), 0.165, 0.014, 0.008, 0.006),
        box((-0.02, 0.695, 0.032), 0.155, 0.012, 0.008, 0.006),
    ]
    # Stylized dark-slate swimmer silhouette (head + torso + arms) for crisp readability
    swimmer = [
        ell((-0.072, 0.808, 0.036), 0.035, 0.035, 0.012),
        cap((-0.030, 0.742, 0.036), (0.088, 0.720, 0.036), 0.025, 0.020),
        cap((-0.018, 0.760, 0.036), (0.030, 0.840, 0.036), 0.018, 0.015),
        cap((0.030, 0.840, 0.036), (0.095, 0.790, 0.036), 0.015, 0.013),
    ]
    # Clean coral-red prohibition circle + diagonal slash over swimmer
    prohibit = [
        ring((0, 0.785, 0.044), 0.164, 0.017, axis='z', n=28),
        cap((-0.112, 0.897, 0.046), (0.112, 0.673, 0.046), 0.015, 0.015),
    ]
    return [sculpt('bienbao', [
        (post, '#96725a'),
        (board_outer, '#3c80a6'),
        (board_face, '#fffaf0'),
        (waves, '#5a9cb4'),
        (swimmer, '#3c3038'),
        (prohibit, '#e8604c'),
    ], voxel=.0048, tris_max=1400, clay_amp=.0002, ao=.12)]


@P('giaygap', elev=26, azim=-24)
def giaygap():
    """Colorful stack of square origami sheets with a neat folded triangle on top."""
    parts = [
        (box((0, 0.012, 0), 0.105, 0.012, 0.105, 0.004, (0, -6, 0)), '#4a98c4'),
        (box((0.004, 0.030, -0.004), 0.104, 0.009, 0.104, 0.004, (0, 8, 0)), '#ffc84a'),
        (box((-0.004, 0.046, 0.002), 0.102, 0.008, 0.102, 0.004, (0, -3, 0)), '#e8604c'),
        (box((0, 0.060, 0), 0.100, 0.007, 0.100, 0.004, (0, 12, 0)), '#fffaf0'),
        # Half-folded coral triangle paper waiting to become a boat
        (extr([(-0.072, 0.0), (0.072, 0.0), (0.0, 0.078)], 0.012, (0, 0.068, 0.0), rot=(72, 0, 10)), '#f0826c'),
    ]
    return [sculpt('giaygap', parts, voxel=.0045, tris_max=680, clay_amp=.0002, ao=.15)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing golden-and-purple detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
