"""Sculpted props for Chapter 16: Khói Bốc Lên Từ Bếp."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('chao', elev=28, azim=-24)
def chao():
    """Bác Tanaka's warm slate-iron frying pan with wooden handle and noodles inside."""
    pan = [
        lathe(curve([
            (0, 0.0), (0.14, 0.0), (0.175, 0.025), (0.20, 0.072),
            (0.186, 0.075), (0.160, 0.032), (0.132, 0.014), (0, 0.014)
        ], 2), (0, 0, 0), n=24),
    ]
    handle = [
        cap((0.185, 0.058, 0), (0.37, 0.095, 0), 0.018, 0.022),
        ring((0.382, 0.098, 0), 0.016, 0.005, axis='y', n=14),
    ]
    noodles = [
        ell((0, 0.038, 0), 0.145, 0.020, 0.145),
        ring((0.02, 0.052, 0.01), 0.072, 0.012, axis='y', n=18),
        ring((-0.025, 0.056, -0.02), 0.052, 0.011, axis='y', n=16),
    ]
    scallions = [
        ell((x, 0.064, z), 0.014, 0.006, 0.012)
        for x, z in ((-0.05, 0.05), (0.04, -0.04), (0.06, 0.05), (-0.06, -0.04), (0.0, 0.0))
    ]
    naruto = [
        cyl((-0.045, 0.052, 0.015), (-0.045, 0.068, 0.015), 0.024, 0.024, n=14),
        cyl((0.055, 0.052, -0.018), (0.055, 0.068, -0.018), 0.022, 0.022, n=14),
    ]
    return [sculpt('chao', [
        (pan, '#545c70'),
        (handle, '#c49464'),
        (noodles, '#f2c868'),
        (scallions, '#64b84a'),
        (naruto, '#f29eb6'),
    ], voxel=.0075, tris_max=1100, clay_amp=.0003, ao=.20)]


@P('truyen', elev=38, azim=-18)
def truyen():
    """Tí's cheerful sky-blue & coral illustrated comic book."""
    pages = [box((0, 0.024, 0), 0.108, 0.019, 0.132, 0.006)]
    cover = [
        box((0, 0.044, 0), 0.112, 0.006, 0.136, 0.005),
        box((0, 0.006, 0), 0.112, 0.006, 0.136, 0.005),
        box((-0.108, 0.025, 0), 0.010, 0.024, 0.136, 0.005),
    ]
    badge = [
        extr(star(0.042, 0.020), 0.007, (0.008, 0.052, -0.022), rot=(90, 0, 0)),
    ]
    stripes = [
        box((0.008, 0.051, 0.068), 0.072, 0.004, 0.012, 0.003),
        box((0.008, 0.051, 0.098), 0.056, 0.004, 0.010, 0.003),
    ]
    return [sculpt('truyen', [
        (pages, '#fffaf0'),
        (cover, '#4e96c8'),
        (badge, '#ffc84a'),
        (stripes, '#f0826c'),
    ], voxel=.0055, tris_max=820, clay_amp=.0002, ao=.18)]


@P('cocnuoc', elev=20, azim=-20)
def cocnuoc():
    """Small pale-blue glass cup of water on the dining table."""
    cup = [lathe(curve([(0, 0), (0.036, 0), (0.042, 0.098), (0.037, 0.098), (0.032, 0.014), (0, 0.014)], 2), n=20)]
    wat = [cyl((0, 0.016, 0), (0, 0.078, 0), 0.034, 0.037, n=18)]
    return [sculpt('cocnuoc', [(cup, '#dff4ff'), (wat, '#74ccf0')], voxel=.0038, tris_max=560, clay_amp=.0001, ao=.10)]


@P('dienthoai', elev=18, azim=-22)
def dienthoai():
    """Friendly teal smartphone held by Bác Tanaka when calling 114 (<= 17 cm)."""
    body = [box((0, 0.082, 0), 0.044, 0.080, 0.011, 0.008)]
    screen = [box((0, 0.086, 0.011), 0.036, 0.064, 0.004, 0.004)]
    call_btn = [cyl((0, 0.058, 0.014), (0, 0.058, 0.019), 0.013, 0.013, n=14)]
    top_bar = [box((0, 0.122, 0.014), 0.024, 0.008, 0.003, 0.002)]
    return [sculpt('dienthoai', [
        (body, '#3c80a6'),
        (screen, '#d8eef8'),
        (call_btn, '#72c484'),
        (top_bar, '#ffc84a'),
    ], voxel=.0032, tris_max=540, clay_amp=0, ao=.10)]


@P('muiten', elev=32, azim=-16)
def muiten():
    """Bright green-and-cream glowing safety exit arrow marker dragged along path to sidewalk."""
    base = [cyl((0, 0, 0), (0, 0.055, 0), 0.175, 0.160, n=22)]
    shaft = [box((-0.038, 0.105, 0), 0.092, 0.040, 0.052, 0.016)]
    head = [
        extr([(0.015, -0.108), (0.175, 0.0), (0.015, 0.108)], 0.072, (0.0, 0.068, 0.0), rot=(90, 0, 0)),
    ]
    trim = [ring((0, 0.058, 0), 0.165, 0.018, axis='y', n=22)]
    return [sculpt('muiten', [
        (base, '#fffaf0'),
        (shaft + head, '#4ec46a'),
        (trim, '#ffc84a'),
    ], voxel=.008, tris_max=720, clay_amp=.0002, ao=.14)]


@P('xecuuhoa', elev=16, azim=-26)
def xecuuhoa():
    """Cute storybook coral-red fire truck with cream stripe, ladder, wheels, and beacon (`denxe`)."""
    # Chassis & body oriented along +X (length ~1.48 m, width ~0.68 m, height ~0.88 m)
    chassis = [box((0, 0.22, 0), 0.72, 0.06, 0.30, 0.02)]
    rear = [box((-0.24, 0.52, 0), 0.44, 0.26, 0.31, 0.035)]
    cab = [box((0.40, 0.50, 0), 0.24, 0.24, 0.30, 0.04)]
    stripe = [
        box((-0.24, 0.42, 0.312), 0.42, 0.042, 0.012, 0.006),
        box((-0.24, 0.42, -0.312), 0.42, 0.042, 0.012, 0.006),
        box((0.40, 0.42, 0.302), 0.22, 0.042, 0.012, 0.006),
        box((0.40, 0.42, -0.302), 0.22, 0.042, 0.012, 0.006),
    ]
    shutter = [
        box((-0.36, 0.56, 0.310), 0.14, 0.11, 0.012, 0.008),
        box((-0.08, 0.56, 0.310), 0.12, 0.11, 0.012, 0.008),
        box((-0.36, 0.56, -0.310), 0.14, 0.11, 0.012, 0.008),
        box((-0.08, 0.56, -0.310), 0.12, 0.11, 0.012, 0.008),
    ]
    glass = [
        box((0.642, 0.58, 0), 0.016, 0.11, 0.22, 0.010),
        box((0.42, 0.58, 0.302), 0.14, 0.10, 0.014, 0.010),
        box((0.42, 0.58, -0.302), 0.14, 0.10, 0.014, 0.010),
    ]
    bumper = [
        box((0.68, 0.24, 0), 0.04, 0.05, 0.32, 0.015),
        box((-0.71, 0.24, 0), 0.035, 0.05, 0.31, 0.015),
    ]
    headlights = [
        cyl((0.64, 0.33, 0.18), (0.67, 0.33, 0.18), 0.045, 0.042, n=14),
        cyl((0.64, 0.33, -0.18), (0.67, 0.33, -0.18), 0.045, 0.042, n=14),
    ]
    wheels = [
        cyl((wx, 0.16, wz - 0.045), (wx, 0.16, wz + 0.045), 0.155, 0.155, n=18)
        for wx in (-0.42, 0.38) for wz in (-0.30, 0.30)
    ]
    hubs = [
        cyl((wx, 0.16, wz - 0.055), (wx, 0.16, wz + 0.055), 0.068, 0.068, n=12)
        for wx in (-0.42, 0.38) for wz in (-0.30, 0.30)
    ]
    # Cute ladder on top of the truck
    ladder = [
        cap((-0.64, 0.84, -0.12), (0.20, 0.84, -0.12), 0.018),
        cap((-0.64, 0.84, 0.12), (0.20, 0.84, 0.12), 0.018),
    ] + [
        cap((rx, 0.84, -0.12), (rx, 0.84, 0.12), 0.013)
        for rx in (-0.54, -0.38, -0.22, -0.06, 0.10)
    ]
    than = sculpt('than', [
        (rear + cab, '#e0604c'),
        (chassis + wheels, '#4c4658'),
        (stripe + shutter, '#fff4dc'),
        (glass, '#9cd4f0'),
        (bumper + hubs, '#d8d4c8'),
        (ladder, '#e8d8be'),
        (headlights, '#ffeaa0'),
    ], voxel=.016, tris_max=1900, clay_amp=.0003, ao=.20)

    denxe = sculpt('denxe', [
        (cyl((0.40, 0.74, 0), (0.40, 0.83, 0), 0.062, 0.052, n=16), '#ffc84a'),
        (ell((0.40, 0.83, 0), 0.052, 0.028, 0.052), '#ffeaa0'),
    ], voxel=.008, tris_max=220, clay_amp=0, ao=.06, pivot=(0.40, 0.74, 0))
    return [than, denxe]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing golden-and-purple detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
