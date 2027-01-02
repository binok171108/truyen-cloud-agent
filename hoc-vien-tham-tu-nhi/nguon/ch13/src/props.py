"""Sculpted clay-wood props for Chapter 13: Khi Bạn Bè Cãi Nhau."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


def _wood_block_col(base, stripe, rim='#fff6e2'):
    """Soft matte painted wooden toy block with subtle horizontal band and grain."""
    return lambda P, n: mix(
        mix(
            wood(base, '#8e6656', scale=28, amt=0.18)(P, n),
            stripe,
            ss(-(np.abs(P[:, 1] - 0.055) - 0.012), -0.003, 0.003),
        ),
        rim,
        ss(n[:, 1], 0.85, 0.99) * 0.20,
    )


@P('khoibe', elev=22, azim=-26)
def khoibe():
    """Tiny wobbly bottom wooden cube block (0.10 x 0.09 x 0.10 m) — clearly smaller than the others."""
    c = lambda P, n: mix(
        mix('#7ab4ec', '#5a88b8', ss(-n[:, 1], -0.1, 0.9) * 0.25),
        '#fffaf0',
        ss(-(np.hypot(P[:, 0], P[:, 1] - 0.045) - 0.018), -0.003, 0.003) * (np.abs(P[:, 2]) > 0.036),
    )
    ob = sculpt('khoibe', [
        (box((0, 0.045, 0), 0.048, 0.045, 0.048, 0.009), c),
    ], voxel=0.0040, tris_max=520, clay_amp=0.0003)
    return [ob]


@P('khoito', elev=22, azim=-24)
def khoito():
    """Large sturdy wide wooden base block (0.30 x 0.14 x 0.22 m) for the bottom of the tower."""
    c = lambda P, n: mix(
        mix(wood('#c49464', '#96725a', scale=24, amt=0.28)(P, n),
            '#458a88',
            ss(-(np.abs(P[:, 1] - 0.070) - 0.018), -0.004, 0.004)),
        '#fff4dc',
        ss(-(np.abs(P[:, 1] - 0.022) - 0.006), -0.003, 0.003),
    )
    ob = sculpt('khoito', [
        (box((0, 0.070, 0), 0.146, 0.070, 0.106, 0.014), c),
    ], voxel=0.0055, tris_max=680, clay_amp=0.0004)
    return [ob]


@P('khoixanh', elev=22, azim=-26)
def khoixanh():
    """Medium soft sky-blue wooden building block (0.21 x 0.12 x 0.16 m)."""
    ob = sculpt('khoixanh', [
        (box((0, 0.060, 0), 0.104, 0.060, 0.080, 0.012), _wood_block_col('#62a4cc', '#fff4dc')),
    ], voxel=0.0050, tris_max=600, clay_amp=0.0004)
    return [ob]


@P('khoivang', elev=22, azim=-26)
def khoivang():
    """Medium butter-yellow wooden building block (0.19 x 0.12 x 0.15 m)."""
    ob = sculpt('khoivang', [
        (box((0, 0.060, 0), 0.094, 0.060, 0.074, 0.012), _wood_block_col('#f2c04c', '#fffaf0')),
    ], voxel=0.0050, tris_max=600, clay_amp=0.0004)
    return [ob]


@P('khoicam', elev=22, azim=-26)
def khoicam():
    """Smaller warm coral wooden block (0.16 x 0.11 x 0.14 m)."""
    ob = sculpt('khoicam', [
        (box((0, 0.055, 0), 0.080, 0.055, 0.068, 0.011), _wood_block_col('#e8826c', '#fff4dc')),
    ], voxel=0.0046, tris_max=580, clay_amp=0.0003)
    return [ob]


@P('khoitop', elev=20, azim=-24)
def khoitop():
    """Peak wooden spire/prism cap block with golden star finial (0.15 x 0.14 x 0.14 m)."""
    roof_tri = [(-0.076, 0.0), (0.076, 0.0), (0.0, 0.102)]
    ob = sculpt('khoitop', [
        (box((0, 0.016, 0), 0.074, 0.016, 0.068, 0.007), '#fff4dc'),
        (extr(roof_tri, 0.130, (0, 0.028, 0)), '#e86854'),
        (extr(star(0.024, 0.011), 0.014, (0, 0.130, 0)), '#f2c04c'),
    ], voxel=0.0044, tris_max=820, clay_amp=0.0003)
    return [ob]


@P('somanhmoi', elev=30, azim=-20)
def somanhmoi():
    """Bông's compact Clue Notebook (Sổ Manh Mối, ~18 x 14 cm — fits held prop limit)."""
    ob = sculpt('somanhmoi', [
        (box((0, 0.016, 0), 0.090, 0.015, 0.068, 0.008), '#458a88'),
        (box((0.006, 0.018, 0), 0.082, 0.011, 0.060, 0.004), '#fffaf0'),
        (box((-0.078, 0.017, 0), 0.014, 0.018, 0.070, 0.006), '#3c7070'),
        (ring((0.010, 0.032, -0.008), 0.022, 0.0055, axis='y', n=18), '#f2c04c'),
        (cap((0.026, 0.032, 0.010), (0.048, 0.032, 0.030), 0.0055, 0.0045), '#8e6656'),
    ], voxel=0.0038, tris_max=760, clay_amp=0.0002)
    return [ob]


@P('amtra', elev=20, azim=-24)
def amtra():
    """Cozy cream and sage ceramic teapot for the listening corner."""
    body = [lathe(curve([(0, 0), (0.048, 0), (0.072, 0.042), (0.066, 0.090), (0.042, 0.112), (0, 0.112)], 3))]
    handle = [ring((0.066, 0.064, 0), 0.030, 0.008, axis='z', n=16, a0=-75, a1=75)]
    spout = [cap((-0.052, 0.058, 0), (-0.092, 0.092, 0), 0.016, 0.009)]
    lid = [ell((0, 0.116, 0), 0.042, 0.012, 0.042), ball((0, 0.132, 0), 0.012)]
    c = lambda P, n: mix(
        '#fffaf0',
        '#7cb89c',
        ss(-(np.abs(P[:, 1] - 0.056) - 0.014), -0.003, 0.003),
    )
    ob = sculpt('amtra', [
        (body, c),
        (handle + spout, '#fff4dc'),
        (lid, '#e8826c'),
    ], voxel=0.0040, tris_max=880, clay_amp=0.0002)
    return [ob]


@P('tachtra', elev=24, azim=-22)
def tachtra():
    """Small matching ceramic teacup."""
    cup = [lathe(curve([(0, 0), (0.026, 0), (0.034, 0.050), (0.030, 0.052), (0.024, 0.012), (0, 0.012)], 2))]
    handle = [ring((0.033, 0.028, 0), 0.013, 0.0045, axis='z', n=14, a0=-75, a1=75)]
    tea = [cyl((0, 0.014, 0), (0, 0.040, 0), 0.026, 0.028, n=16)]
    saucer = [lathe(curve([(0, 0), (0.044, 0), (0.052, 0.009), (0, 0.009)], 2))]
    ob = sculpt('tachtra', [
        (saucer, '#fffaf0'),
        (cup + handle, '#92c8b0'),
        (tea, '#c89260'),
    ], voxel=0.0032, tris_max=640, clay_amp=0.0001)
    return [ob]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(0.075, 0.036), 0.018, (0, 0.075, 0)), '#ffd04a'),
        (ring((0, 0.075, 0.014), 0.030, 0.008, axis='z', n=20), '#7a5cb8'),
    ], voxel=0.0035, tris_max=560, clay_amp=0, ao=0.1)]


P.run()
