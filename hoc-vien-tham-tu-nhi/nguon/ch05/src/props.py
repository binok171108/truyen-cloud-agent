"""Sculpted props for Chapter 5: Vụ Án Chai Nước Lạ."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('chaila', elev=18, azim=-22)
def chaila():
    """Small unlabeled plastic bottle with pale sky-teal mystery liquid and a closed cap."""
    body_c = lambda P, n: mix(
        mix('#d6eef6', '#9ad6ea', ss(-(P[:, 1] - .145), -.015, .015)),
        '#eaf7fc',
        ss(np.abs(n[:, 0] * .7 + n[:, 2] * .7), .65, .95) * .35,
    )
    bottle = [
        lathe(curve([
            (0, 0), (.046, 0), (.052, .018), (.050, .062), (.045, .085),
            (.051, .112), (.051, .158), (.038, .184), (.028, .200), (.028, .212), (0, .212),
        ], 3)),
    ]
    cap_ = [
        lathe(curve([(0, .208), (.033, .208), (.034, .236), (.028, .244), (0, .244)], 2)),
    ]
    ring_ = [ring((0, .206, 0), .031, .0045, n=18)]
    ob = sculpt('chaila', [
        (bottle, body_c),
        (cap_, '#eef3f6'),
        (ring_, '#c4d8e2'),
    ], voxel=.0040, tris_max=980, clay_amp=.00025, ao=.18)
    return [ob]


@P('quado', elev=26, azim=-20)
def quado():
    """Warning cluster of shiny muted-red unknown wild berries on a leafy twig."""
    twig = [
        cap((-.13, .05, -.02), (.13, .13, .01), .012, .009),
        cap((-.02, .08, -.01), (.02, .19, .02), .009, .006),
        cap((.03, .10, 0), (.09, .04, .03), .008, .006),
    ]
    leaves = [
        ell((-.10, .10, -.02), .068, .014, .038, (12, 24, -18)),
        ell((.10, .15, -.02), .064, .014, .036, (10, -28, 22)),
        ell((-.01, .18, -.04), .058, .013, .034, (-16, 8, 8)),
        ell((.04, .05, -.05), .054, .012, .032, (10, -18, -12)),
    ]
    berries = [
        ball((-.055, .078, .038), .034),
        ball((.004, .112, .046), .036),
        ball((.062, .082, .034), .033),
        ball((-.026, .148, .028), .032),
        ball((.040, .142, .020), .031),
        ball((-.014, .058, .026), .030),
        ball((.026, .044, .048), .028),
    ]
    berry_c = lambda P, n: mix('#c94842', '#e86858', ss(n[:, 1] + n[:, 2] * .4, -.3, .9))
    leaf_c = lambda P, n: mix('#4c8856', '#8ab468', ss(n[:, 1], -.2, .9))
    return [sculpt('quado', [
        (twig, '#7c5d4c'),
        (leaves, leaf_c),
        (berries, berry_c),
    ], voxel=.0042, tris_max=1150, clay_amp=.0003, ao=.24)]


@P('hopsua', elev=20, azim=-26)
def hopsua():
    """Safe store-bought milk carton with clear sky-blue label band, star badge and straw."""
    box_c = lambda P, n: mix(
        mix('#fffaf0', '#5ca8d4', ss(-(np.abs(P[:, 1] - .095) - .038), -.004, .004)),
        '#ffd45a',
        ss(-(np.hypot(P[:, 0], P[:, 1] - .095) - .020), -.003, .003) * (P[:, 2] > .034),
    )
    body = [box((0, .095, 0), .058, .094, .042, .012)]
    top = [box((0, .196, 0), .056, .012, .022, .008)]
    straw = [cap((.026, .190, .006), (.038, .258, .018), .0065, .006), cap((.038, .258, .018), (.072, .266, .026), .006, .0055)]
    cap_ = [cyl((-.022, .190, .012), (-.022, .208, .012), .015, .014, n=14)]
    return [sculpt('hopsua', [
        (body, box_c),
        (top, '#e8f4fa'),
        (straw, '#f0826c'),
        (cap_, '#4a88a6'),
    ], voxel=.0038, tris_max=920, clay_amp=.00025)]


@P('quachuoi', elev=28, azim=-20)
def quachuoi():
    """Clean bunch of three bright butter-yellow bananas resting on a cream napkin plate."""
    plate = [lathe(curve([(0, 0), (.115, 0), (.142, .018), (.138, .026), (.112, .012), (0, .012)], 2))]
    ban_pts = [
        [(-.095, .055, -.018), (-.035, .092, -.022), (.040, .096, -.018), (.105, .062, -.012)],
        [(-.090, .052, .024), (-.026, .086, .020), (.048, .088, .024), (.108, .058, .026)],
        [(-.076, .096, .004), (-.018, .128, .002), (.048, .124, .006), (.098, .086, .008)],
    ]
    bananas = [t for p in ban_pts for t in tube(p, .022)]
    tips = [
        ball((-.096, .055, -.018), .014), ball((-.091, .052, .024), .014), ball((-.077, .096, .004), .014),
        cap((.098, .078, .006), (.118, .094, .008), .014, .010),
    ]
    ban_c = lambda P, n: mix('#e6b640', '#f8dc74', ss(n[:, 1], -.2, .9))
    return [sculpt('quachuoi', [
        (plate, '#fff6e8'),
        (bananas, ban_c),
        (tips, '#7c5d4c'),
    ], voxel=.0042, tris_max=1080, clay_amp=.0003, ao=.2)]


@P('sach', elev=26, azim=-18)
def sach():
    """Mẹ's cozy hardcover reading book with teal-sage cover, cream pages, and coral bookmark."""
    cover = [
        box((0, .024, 0), .118, .020, .088, .008),
    ]
    pages = [
        box((.006, .024, 0), .108, .014, .080, .004),
    ]
    spine = [cap((-.114, .024, -.086), (-.114, .024, .086), .022, .022)]
    ribbon = [box((.042, .026, .098), .012, .005, .024, .003)]
    band = [box((0, .045, 0), .074, .004, .046, .003)]
    return [sculpt('sach', [
        (cover + spine, '#4a88a6'),
        (pages, '#fffaf0'),
        (ribbon, '#e8604c'),
        (band, '#fff2dc'),
    ], voxel=.0040, tris_max=720, clay_amp=.0002)]


@P('tuime', elev=22, azim=-18)
def tuime():
    """Mẹ's sturdy coral-and-cream canvas tote bag to safely stow the mystery bottle."""
    body = [
        box((0, .130, 0), .145, .128, .072, .032),
        box((0, .248, 0), .142, .018, .068, .012),
    ]
    pocket = [box((0, .098, .068), .098, .062, .016, .010)]
    straps = [
        ring((0, .272, .048), .068, .011, axis='z', n=20, a0=0, a1=180),
        ring((0, .272, -.048), .068, .011, axis='z', n=20, a0=0, a1=180),
    ]
    btn = [ball((0, .148, .084), .014)]
    body_c = lambda P, n: mix('#f2e6cf', '#e88a72', ss(-(P[:, 1] - .095), -.01, .01))
    return [sculpt('tuime', [
        (body, body_c),
        (pocket, '#e47e68'),
        (straps, '#458a88'),
        (btn, '#f2b84c'),
    ], voxel=.0050, tris_max=1150, clay_amp=.0004)]


@P('binhloc', elev=18, azim=-24)
def binhloc():
    """Home clean drinking-water pitcher with sky-blue glass body and teal spout/handle."""
    body = [lathe(curve([(0, 0), (.072, 0), (.088, .078), (.078, .178), (.058, .225), (.066, .242), (0, .242)], 3))]
    handle = [ring((.084, .134, 0), .052, .012, axis='z', n=20, a0=-75, a1=75)]
    spout = [cap((-.056, .210, 0), (-.096, .238, 0), .022, .012)]
    lid = [ell((0, .248, 0), .064, .018, .064), ball((0, .270, 0), .017)]
    band = [ring((0, .125, 0), .084, .0055, n=24)]
    return [sculpt('binhloc', [
        (body, lambda P, n: mix('#8ad2ee', '#e2f6fc', ss(n[:, 1], -.2, .9))),
        (handle + spout + lid, '#3c80a6'),
        (band, '#fffaf0'),
    ], voxel=.0045, tris_max=1020, clay_amp=.0002)]


@P('cocnuoc', elev=22, azim=-20)
def cocnuoc():
    """Glass cup with a separate scalable water node (`nuoc`) so pouring fills it cleanly."""
    cup = sculpt('than', [
        (lathe(curve([(0, 0), (.038, 0), (.046, .106), (.041, .106), (.034, .015), (0, .015)], 2)), '#e4f4fa'),
        (ring((0, .104, 0), .043, .0045, n=18), '#c2e4f0'),
    ], voxel=.0034, tris_max=580, clay_amp=.0001)
    nuoc = sculpt('nuoc', [
        (cyl((0, .016, 0), (0, .086, 0), .033, .038, n=18), '#74c8ee'),
    ], voxel=.0032, tris_max=280, clay_amp=0, ao=.1, pivot=(0, .016, 0))
    return [cup, nuoc]


@P('hopthuoc', elev=20, azim=-22)
def hopthuoc():
    """Closed home medicine box with medical cross badge, kept high out of kids' reach."""
    body = [box((0, .088, 0), .135, .085, .082, .016)]
    lid = [box((0, .178, 0), .142, .022, .088, .012)]
    handle = [ring((0, .206, 0), .032, .008, axis='z', n=16, a0=0, a1=180)]
    cross = [
        box((0, .092, .084), .012, .036, .006, .003),
        box((0, .092, .084), .036, .012, .006, .003),
    ]
    latch = [box((0, .158, .086), .024, .014, .008, .004)]
    return [sculpt('hopthuoc', [
        (body + lid, '#fffaf0'),
        (handle + latch, '#458a88'),
        (cross, '#e8604c'),
    ], voxel=.0042, tris_max=860, clay_amp=.00025)]


@P('dauan', elev=20, azim=-10)
def dauan():
    """Glowing purple-and-gold detective badge emblem floating over Sổ Thám Tử when recorded."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#ffd04a'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#7a5cb8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
