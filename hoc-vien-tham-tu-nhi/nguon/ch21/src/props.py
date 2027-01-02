"""Sculpted props for Chapter 21: Tin Đồn Thất Thiệt."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


def _toy_car(name, body_col, accent_col, glass_col='#8bcfec', stripe_col='#fffaf0'):
    """Chunky toy race car facing +X (length ~0.42 m, width ~0.24 m, height ~0.16 m)."""
    # Main rounded chassis and sloped nose
    chassis = [
        box((0.0, 0.068, 0.0), 0.175, 0.042, 0.095, 0.022),
        box((0.115, 0.056, 0.0), 0.085, 0.028, 0.082, 0.018, (0, 0, -10)),
        box((-0.145, 0.072, 0.0), 0.052, 0.036, 0.088, 0.016),
    ]
    # Center cream racing stripe along +X
    stripe = [
        box((0.015, 0.106, 0.0), 0.155, 0.008, 0.024, 0.004),
        box((0.130, 0.082, 0.0), 0.055, 0.007, 0.024, 0.004, (0, 0, -10)),
    ]
    # Cockpit cab + tinted windshield
    cab = [
        ell((-0.025, 0.112, 0.0), 0.088, 0.046, 0.068),
    ]
    glass = [
        ell((0.026, 0.118, 0.0), 0.052, 0.032, 0.056),
    ]
    # Rear spoiler wing & struts
    wing = [
        box((-0.172, 0.142, 0.0), 0.026, 0.008, 0.102, 0.005, (0, 0, 12)),
        box((-0.162, 0.114, -0.052), 0.014, 0.028, 0.008, 0.004),
        box((-0.162, 0.114, 0.052), 0.014, 0.028, 0.008, 0.004),
    ]
    # Cute round headlights & front bumper trim
    lights = [
        ell((0.188, 0.060, -0.052), 0.012, 0.014, 0.014),
        ell((0.188, 0.060, 0.052), 0.012, 0.014, 0.014),
    ]
    bumper = [
        box((0.194, 0.040, 0.0), 0.016, 0.012, 0.082, 0.008),
    ]
    # Four chunky slate tires + cream hubs
    tires = []
    hubs = []
    for wx in (-0.110, 0.105):
        for wz in (-0.098, 0.098):
            s = -1 if wz < 0 else 1
            tires.append(cyl((wx, 0.046, wz - 0.022), (wx, 0.046, wz + 0.022), 0.046, n=16))
            hubs.append(cyl((wx, 0.046, wz + s * 0.018), (wx, 0.046, wz + s * 0.027), 0.022, n=12))
    return [sculpt(name, [
        (chassis + cab, body_col),
        (stripe, stripe_col),
        (glass, glass_col),
        (wing + bumper, accent_col),
        (lights, '#ffeaa0'),
        (tires, '#4c4658'),
        (hubs, '#fffaf0'),
    ], voxel=0.0055, tris_max=1650, clay_amp=0.0003)]


@P('xe_com', elev=18, azim=-28)
def xe_com():
    """Cốm's coral-red toy race car."""
    return _toy_car('xe_com', '#e8604c', '#f2b84c', '#8bcfec', '#fffaf0')


@P('xe_nhim', elev=18, azim=-28)
def xe_nhim():
    """Nhím's sunny-yellow toy race car."""
    return _toy_car('xe_nhim', '#f2b84c', '#e8604c', '#8bcfec', '#fffaf0')


@P('xe_dau', elev=18, azim=-28)
def xe_dau():
    """Đậu's teal-blue toy race car."""
    return _toy_car('xe_dau', '#3c80a6', '#ffc84a', '#d2ecdf', '#fffaf0')


@P('coctieu', elev=18, azim=-22)
def coctieu():
    """Coral-and-cream striped mini traffic cone for the speed zone."""
    cone_c = lambda P, n: mix(
        '#e8604c',
        '#fffaf0',
        ss(-(np.abs(P[:, 1] - 0.14) - 0.026), -0.004, 0.004),
    )
    return [sculpt('coctieu', [
        (box((0, 0.016, 0), 0.095, 0.016, 0.095, 0.008), '#4c4658'),
        (lathe(curve([(0, 0.022), (0.072, 0.022), (0.056, 0.088), (0.036, 0.180), (0.020, 0.245), (0, 0.248)], 2)), cone_c),
    ], voxel=0.0048, tris_max=760, clay_amp=0.0003)]


@P('co_caro', elev=16, azim=-18)
def co_caro():
    """Checkered black-and-white (slate & cream) mini racing flag on wooden pole."""
    pole = [
        cyl((0, 0, 0), (0, 0.42, 0), 0.010, 0.009, n=12),
        ball((0, 0.428, 0), 0.016),
    ]
    base = [
        cyl((0, 0, 0), (0, 0.024, 0), 0.068, 0.056, n=16),
    ]
    flag = [box((0.098, 0.345, 0), 0.095, 0.062, 0.008, 0.003)]
    def checker(P, n):
        ix = np.floor((P[:, 0] - 0.003) / 0.038).astype(int)
        iy = np.floor((P[:, 1] - 0.283) / 0.031).astype(int)
        dark = ((ix + iy) % 2) == 0
        return np.where(dark[:, None], hexrgb('#3c3038'), hexrgb('#fffaf0'))
    return [sculpt('co_caro', [
        (base, '#4c4658'),
        (pole, '#c49464'),
        (flag, checker),
    ], voxel=0.0042, tris_max=720, clay_amp=0.0002)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(0.075, 0.036), 0.018, (0, 0.075, 0)), '#ffd04a'),
        (ring((0, 0.075, 0.014), 0.030, 0.008, axis='z', n=20), '#7a5cb8'),
    ], voxel=0.0035, tris_max=560, clay_amp=0, ao=0.1)]


P.run()
