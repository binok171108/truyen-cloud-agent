"""Sculpted props for Chapter 4: Lạc Đường Trong Siêu Thị."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


def _digit_strokes(kind, z=0.022):
    """Chunky rounded 3D stroke primitives for pretend phone digits on front face (+z)."""
    r = 0.0085
    if kind == '0':
        return [ring((0, 0.072, z), 0.036, r, axis='z', n=20)]
    if kind == '9':
        return [
            ring((0, 0.088, z), 0.024, r, axis='z', n=18),
            cap((0.023, 0.088, z), (0.020, 0.050, z), r, r),
            ring((-0.002, 0.052, z), 0.022, r, axis='z', n=14, a0=195, a1=355),
        ]
    if kind == '5':
        return [
            cap((-0.022, 0.110, z), (0.024, 0.110, z), r, r),
            cap((-0.022, 0.110, z), (-0.022, 0.078, z), r, r),
            cap((-0.022, 0.078, z), (0.004, 0.078, z), r, r),
            ring((0.000, 0.056, z), 0.023, r, axis='z', n=16, a0=-155, a1=92),
        ]
    return []


def _card(name, kind, fg, bg='#fffaf0', edge='#e2d4be'):
    """Chunky rounded cream tile card standing tilted slightly back for crisp legibility."""
    body = [box((0, 0.072, 0), 0.056, 0.072, 0.015, 0.010)]
    border = [
        cap((-0.048, 0.010, 0.014), (0.048, 0.010, 0.014), 0.005, 0.005),
        cap((-0.048, 0.134, 0.014), (0.048, 0.134, 0.014), 0.005, 0.005),
        cap((-0.048, 0.010, 0.014), (-0.048, 0.134, 0.014), 0.005, 0.005),
        cap((0.048, 0.010, 0.014), (0.048, 0.134, 0.014), 0.005, 0.005),
    ]
    digits = _digit_strokes(kind, z=0.019)
    ob = sculpt(name, [
        (body, bg),
        (border, edge),
        (digits, fg),
    ], voxel=0.0038, tris_max=680, clay_amp=0.0002)
    return [ob]


@P('bongkhunglong', elev=16, azim=-24)
def bongkhunglong():
    """Cute pastel-green dinosaur foil balloon with dorsal plates, smiling cheeks, and short string."""
    body_c = lambda P, n: mix('#6ec06c', '#a8de84', ss(n[:, 1] + n[:, 2] * 0.4, -0.3, 0.9))
    belly_c = '#fff4d4'
    parts = [
        # Chubby oval torso + gentle tail sweeping left-back + cute snout facing right-front
        (ell((0, 0.34, 0), 0.145, 0.135, 0.088, (0, -8, 10)), body_c),
        (cap((-0.08, 0.28, -0.01), (-0.23, 0.21, -0.02), 0.072, 0.026), body_c),
        (cap((0.07, 0.41, 0.01), (0.14, 0.52, 0.02), 0.074, 0.068), body_c),
        (ell((0.175, 0.545, 0.02), 0.086, 0.066, 0.066, (0, 6, -8)), body_c),
        # Soft cream tummy patch & stubby cute dino legs/arms
        (ell((0.03, 0.305, 0.062), 0.085, 0.082, 0.036), belly_c),
        (ell((-0.055, 0.205, 0.025), 0.042, 0.048, 0.038), body_c),
        (ell((0.065, 0.205, 0.025), 0.042, 0.048, 0.038), body_c),
        (ell((0.125, 0.375, 0.055), 0.034, 0.024, 0.026, (0, 0, -25)), body_c),
        # Friendly dark eyes & rosy blush cheeks on both sides
        (ball((0.195, 0.562, 0.076), 0.013), '#2f2836'),
        (ball((0.200, 0.567, 0.084), 0.0045), '#fffaf0'),
        (ell((0.180, 0.530, 0.079), 0.018, 0.011, 0.007), '#f29ab4'),
        (ball((0.195, 0.562, -0.036), 0.013), '#2f2836'),
        (ell((0.180, 0.530, -0.039), 0.018, 0.011, 0.007), '#f29ab4'),
        # Four cheerful pastel coral-gold dorsal spikes along back & neck
        (ell((0.088, 0.585, 0.01), 0.028, 0.032, 0.022, (0, 0, 22)), '#f2b84c'),
        (ell((0.028, 0.510, 0.0), 0.030, 0.034, 0.022, (0, 0, 32)), '#f0826c'),
        (ell((-0.055, 0.455, -0.005), 0.032, 0.034, 0.022, (0, 0, 14)), '#f2b84c'),
        (ell((-0.140, 0.390, -0.012), 0.028, 0.028, 0.020, (0, 0, -16)), '#f0826c'),
        # Balloon knot and curved soft cream ribbon string
        (cap((0.0, 0.195, 0.0), (0.0, 0.165, 0.0), 0.016, 0.022), '#4e9e54'),
        (tube([(0.0, 0.168, 0.0), (0.018, 0.115, 0.006), (-0.014, 0.058, 0.0), (0.004, 0.008, 0.0)], 0.0055, 0.0050), '#fffaf0'),
    ]
    return [sculpt('bongkhunglong', parts, voxel=0.0055, tris_max=1350, clay_amp=0.0004)]


@P('giosua', elev=22, azim=-24)
def giosua():
    """Pastel sky-blue supermarket shopping basket carrying two milk cartons."""
    basket = [
        box((0, 0.068, 0), 0.145, 0.066, 0.105, 0.018),
        box((0, 0.132, 0), 0.156, 0.014, 0.116, 0.010),
    ]
    handles = [
        ring((0, 0.138, 0.048), 0.095, 0.011, axis='z', n=18, a0=0, a1=180),
        ring((0, 0.138, -0.048), 0.095, 0.011, axis='z', n=18, a0=0, a1=180),
    ]
    milk_blue = [
        box((-0.052, 0.145, 0.0), 0.040, 0.072, 0.036, 0.007),
        box((-0.052, 0.222, 0.0), 0.040, 0.014, 0.036, 0.005, (0, 0, 0)),
    ]
    milk_blue_band = [
        box((-0.052, 0.142, 0.035), 0.032, 0.028, 0.004, 0.002),
        cap((-0.088, 0.236, 0.0), (-0.016, 0.236, 0.0), 0.010, 0.010),
    ]
    milk_pink = [
        box((0.052, 0.140, 0.0), 0.038, 0.068, 0.034, 0.007),
        box((0.052, 0.214, 0.0), 0.038, 0.013, 0.034, 0.005),
    ]
    milk_pink_band = [
        box((0.052, 0.138, 0.033), 0.030, 0.026, 0.004, 0.002),
        cap((0.018, 0.228, 0.0), (0.086, 0.228, 0.0), 0.010, 0.010),
    ]
    ob = sculpt('giosua', [
        (basket, '#74b4d8'),
        (handles, '#fffaf0'),
        (milk_blue, '#fffaf0'),
        (milk_blue_band, '#3c80a6'),
        (milk_pink, '#fffaf0'),
        (milk_pink_band, '#f29eb6'),
    ], voxel=0.0048, tris_max=1100, clay_amp=0.0003)
    return [ob]


@P('khaybong', elev=30, azim=-24)
def khaybong():
    """Low pastel butter-yellow display tray holding three mini dinosaur balls."""
    tray = [
        box((0, 0.020, 0), 0.245, 0.020, 0.145, 0.014),
        box((0, 0.050, -0.132), 0.245, 0.028, 0.016, 0.008),
        box((0, 0.050, 0.132), 0.245, 0.028, 0.016, 0.008),
        box((-0.232, 0.050, 0), 0.016, 0.028, 0.145, 0.008),
        box((0.232, 0.050, 0), 0.016, 0.028, 0.145, 0.008),
    ]
    balls_g = [ball((-0.125, 0.095, 0.0), 0.062)]
    balls_m = [ball((0.005, 0.098, 0.010), 0.066)]
    balls_c = [ball((0.130, 0.092, -0.005), 0.058)]
    spots = [
        ell((-0.125, 0.148, 0.012), 0.020, 0.010, 0.016),
        ell((0.005, 0.156, 0.018), 0.022, 0.010, 0.016),
        ell((0.130, 0.142, 0.004), 0.018, 0.010, 0.016),
    ]
    return [sculpt('khaybong', [
        (tray, '#f6d478'),
        (balls_g, '#7cc46c'),
        (balls_m, '#64b89c'),
        (balls_c, '#f09478'),
        (spots, '#fffaf0'),
    ], voxel=0.0048, tris_max=980, clay_amp=0.0003)]


@P('dienthoai', elev=26, azim=-26)
def dienthoai():
    """Friendly pastel coral-and-cream supermarket counter telephone."""
    base = [
        box((0, 0.032, 0), 0.092, 0.030, 0.072, 0.014),
        box((0, 0.060, -0.020), 0.088, 0.024, 0.044, 0.012, (16, 0, 0)),
    ]
    keys = [box((-0.038 + 0.038 * c, 0.063, 0.022 + 0.022 * r), 0.011, 0.008, 0.008, 0.003)
            for c in range(3) for r in range(2)]
    handset = [
        cap((-0.076, 0.094, -0.026), (0.076, 0.094, -0.026), 0.020, 0.020),
        ell((-0.078, 0.082, -0.020), 0.026, 0.022, 0.024),
        ell((0.078, 0.082, -0.020), 0.026, 0.022, 0.024),
    ]
    return [sculpt('dienthoai', [
        (base, '#fff4e0'),
        (keys, '#4a88a6'),
        (handset, '#e86e5a'),
    ], voxel=0.0038, tris_max=720, clay_amp=0.0002)]


@P('bangso', elev=22, azim=-12)
def bangso():
    """Tilted pastel-teal checkout number board with 3 color-matched digit slots."""
    stand = [
        box((0, 0.014, -0.010), 0.365, 0.014, 0.090, 0.008),
        box((0, 0.115, -0.022), 0.360, 0.105, 0.018, 0.012, (-18, 0, 0)),
    ]
    # Shallow color-coded recess pads matching theso0 (coral), theso9 (sky-blue), theso5 (amber)
    slot0 = [box((-0.215, 0.116, 0.002), 0.068, 0.076, 0.008, 0.006, (-18, 0, 0))]
    slot9 = [box((0.0, 0.116, 0.002), 0.068, 0.076, 0.008, 0.006, (-18, 0, 0))]
    slot5 = [box((0.215, 0.116, 0.002), 0.068, 0.076, 0.008, 0.006, (-18, 0, 0))]
    return [sculpt('bangso', [
        (stand, '#458a88'),
        (slot0, '#f4b0a2'),
        (slot9, '#9acae6'),
        (slot5, '#f6d884'),
    ], voxel=0.0046, tris_max=780, clay_amp=0.0002)]


@P('theso0', elev=18, azim=-10)
def theso0():
    """Pretend phone card digit 0 (coral)."""
    return _card('theso0', '0', '#e8604c', '#fffaf0', '#f0a496')


@P('theso9', elev=18, azim=-10)
def theso9():
    """Pretend phone card digit 9 (sky-blue)."""
    return _card('theso9', '9', '#3c80a6', '#fffaf0', '#96c4dc')


@P('theso5', elev=18, azim=-10)
def theso5():
    """Pretend phone card digit 5 (golden-amber)."""
    return _card('theso5', '5', '#d8922c', '#fffaf0', '#f2ca70')


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(0.075, 0.036), 0.018, (0, 0.075, 0)), '#ffd04a'),
        (ring((0, 0.075, 0.014), 0.030, 0.008, axis='z', n=20), '#7a5cb8'),
    ], voxel=0.0035, tris_max=560, clay_amp=0, ao=0.1)]


P.run()
