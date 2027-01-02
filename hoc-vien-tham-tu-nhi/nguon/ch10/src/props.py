"""Sculpted props for Chapter 10: Bị Trêu Chọc Ở Sân Chơi."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('quabong', elev=18, azim=-22)
def quabong():
    """Cheerful pastel Sunday playground ball (coral, sky-blue, sunny-yellow, cream stripes)."""
    r = 0.138
    def ball_c(P, n):
        x, y, z = P[:, 0], P[:, 1] - r, P[:, 2]
        ang = np.arctan2(x, z)
        lat = np.arcsin(np.clip(y / np.maximum(1e-5, np.hypot(np.hypot(x, y), z)), -1, 1))
        stripe = np.sin(ang * 3.0)
        c = mix('#4a98c0', '#e87662', ss(stripe, -0.08, 0.08))
        c = mix(c, '#f2c45a', ss(np.abs(lat) - 0.56, -0.05, 0.05) * 0.92)
        c = mix(c, '#fffaf0', ss(0.085 - np.abs(lat), -0.02, 0.02) * 0.95)
        seam = ss(0.055 - np.abs(stripe), -0.015, 0.015)
        c = mix(c, '#fffaf0', seam * 0.55)
        return c

    return [sculpt('quabong', [(ball((0, r, 0), r), ball_c)], voxel=.0048, tris_max=820, clay_amp=.0002)]


@P('tobao', elev=26, azim=-20)
def tobao():
    """Folded Sunday park newspaper with soft blue masthead and headline stripes."""
    def paper_c(P, n):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]
        top = ss(n[:, 1], 0.45, 0.85)
        c = mix('#ebe0c8', '#fff8e8', top)
        mast = top * ss(z - 0.050, -0.004, 0.004) * ss(0.082 - z, -0.004, 0.004) * ss(0.118 - np.abs(x), -0.005, 0.005)
        c = mix(c, '#4284a8', mast * 0.92)
        pic = top * ss(0.032 - z, -0.003, 0.003) * ss(z + 0.038, -0.003, 0.003) * ss(-x - 0.012, -0.004, 0.004) * ss(x + 0.112, -0.004, 0.004)
        c = mix(c, '#e8967e', pic * 0.85)
        lines = top * (np.sin(z * 190.0) > 0.35) * ss(0.030 - z, -0.003, 0.003) * ss(z + 0.068, -0.003, 0.003) * ss(x - 0.012, -0.004, 0.004) * ss(0.110 - x, -0.004, 0.004)
        c = mix(c, '#788ea0', lines * 0.72)
        crease = ss(0.008 - np.abs(x), -0.002, 0.002)
        c = mix(c, '#d8cab0', crease * 0.45)
        return c

    ob = sculpt('tobao', [
        (box((0, 0.015, 0), 0.140, 0.015, 0.100, 0.007), paper_c),
        (box((0, 0.024, -0.004), 0.132, 0.006, 0.094, 0.004), paper_c),
    ], voxel=.0040, tris_max=680, clay_amp=.0002)
    return [ob]


@P('maytreu', elev=12, azim=-12)
def maytreu():
    """Soft coral-lavender teasing speech-cloud puff that kids tap to blow away gently."""
    puffs = [
        ell((0, 0.17, 0), 0.155, 0.100, 0.068),
        ell((-0.115, 0.145, 0.004), 0.088, 0.072, 0.058),
        ell((0.115, 0.150, 0.004), 0.084, 0.070, 0.056),
        ell((-0.055, 0.235, -0.004), 0.086, 0.064, 0.054),
        ell((0.060, 0.230, -0.004), 0.080, 0.060, 0.052),
        cap((-0.060, 0.088, 0), (-0.112, 0.018, 0.006), 0.036, 0.014),
    ]
    cloud_c = lambda P, n: mix(
        mix('#c88ca8', '#e6b0c4', ss(n[:, 1], -0.4, 0.85)),
        '#f4d6dc',
        ss(n[:, 2], 0.35, 0.95) * 0.45,
    )
    # Gentle exclamation / squiggle dots on front face so kids know it's a teasing bubble
    marks = [
        cap((-0.062, 0.212, 0.066), (-0.052, 0.152, 0.068), 0.013, 0.010),
        ball((-0.050, 0.118, 0.068), 0.012),
        cap((0.002, 0.220, 0.068), (0.006, 0.152, 0.070), 0.013, 0.010),
        ball((0.007, 0.118, 0.068), 0.012),
        cap((0.062, 0.208, 0.066), (0.056, 0.152, 0.068), 0.013, 0.010),
        ball((0.054, 0.118, 0.068), 0.012),
    ]
    return [sculpt('maytreu', [(puffs, cloud_c), (marks, '#6a4a62')], voxel=.0050, tris_max=960, clay_amp=.0003)]


@P('vongluot', elev=52, azim=-10)
def vongluot():
    """Bright circular playground fair-turn hoop pad for passing the ball together."""
    return [sculpt('vongluot', [
        (cyl((0, 0.0, 0), (0, 0.020, 0), 0.275, 0.268, n=28), '#fff8e8'),
        (ring((0, 0.024, 0), 0.242, 0.030, axis='y', n=28), '#4288b0'),
        (ring((0, 0.028, 0), 0.160, 0.020, axis='y', n=24), '#f2c45a'),
        (extr(star(0.092, 0.044), 0.014, (0, 0.026, 0), rot=(90, 0, 0)), '#e87662'),
    ], voxel=.0055, tris_max=920, clay_amp=.0001, ao=.18)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing gold-and-sky-blue detective badge emblem floating above Sổ Thám Tử."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#f2c048'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#3c80a6'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
