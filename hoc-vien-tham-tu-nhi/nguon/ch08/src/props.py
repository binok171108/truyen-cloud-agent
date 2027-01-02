"""Sculpted props for Chapter 8: Quy Tắc Đồ Bơi An Toàn."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('doboi_ao', elev=16, azim=-18)
def doboi_ao():
    """Modest pastel ocean-blue sun-safe short-sleeve swim shirt with cream collar and golden star badge."""
    torso = [
        box((0, .145, 0), .105, .132, .026, .020),
        box((0, .028, 0), .112, .024, .027, .014),
    ]
    sleeves = [
        box((-.122, .208, 0), .054, .048, .024, .018, (0, 0, 28)),
        box((.122, .208, 0), .054, .048, .024, .018, (0, 0, -28)),
    ]
    collar = [
        ring((0, .270, .002), .050, .012, axis='z', n=20, a0=180, a1=360),
        box((-.148, .178, 0), .012, .044, .024, .008, (0, 0, 28)),
        box((.148, .178, 0), .012, .044, .024, .008, (0, 0, -28)),
    ]
    stripe = [
        box((0, .062, .002), .110, .014, .028, .008),
    ]
    star_emblem = [
        extr(star(.032, .015), .010, (0, .165, .026)),
    ]
    body_c = lambda P, n: mix('#4c9cc4', '#72b8dc', ss(n[:, 1], -.3, .8) * .45)
    return [sculpt('doboi_ao', [
        (torso + sleeves, body_c),
        (collar, '#fffaf0'),
        (stripe, '#f0926e'),
        (star_emblem, '#f4c858'),
    ], voxel=.0052, tris_max=1100, clay_amp=.0003)]


@P('doboi_quan', elev=16, azim=-18)
def doboi_quan():
    """Modest coral-orange swim shorts with sky-blue waistband and cream hem wave stripe."""
    waist = [box((0, .178, 0), .112, .024, .027, .014)]
    hips = [box((0, .128, 0), .114, .046, .028, .018)]
    legs = [
        box((-.062, .058, 0), .052, .056, .027, .018, (0, 0, -6)),
        box((.062, .058, 0), .052, .056, .027, .018, (0, 0, 6)),
    ]
    hem = [
        box((-.066, .016, .002), .052, .011, .028, .007, (0, 0, -6)),
        box((.066, .016, .002), .052, .011, .028, .007, (0, 0, 6)),
    ]
    tie = [
        ball((0, .174, .028), .012),
        cap((0, .172, .028), (-.024, .135, .030), .007, .005),
        cap((0, .172, .028), (.024, .135, .030), .007, .005),
    ]
    shorts_c = lambda P, n: mix('#ee8e6a', '#f6ab88', ss(n[:, 1], -.3, .8) * .45)
    return [sculpt('doboi_quan', [
        (hips + legs, shorts_c),
        (waist, '#4c9cc4'),
        (hem + tie, '#fffaf0'),
    ], voxel=.0048, tris_max=980, clay_amp=.0003)]


@P('mu_boi', elev=24, azim=-22)
def mu_boi():
    """Cheerful sunny-yellow swim cap with cream rim and coral wave stripe."""
    dome = [ell((0, .060, 0), .104, .072, .098)]
    rim = [ring((0, .016, 0), .100, .016, axis='y', n=24)]
    stripe = [cap((-.085, .062, .048), (.085, .062, .048), .012, .012)]
    dot = [ell((0, .088, .078), .018, .014, .010)]
    return [sculpt('mu_boi', [
        (dome, lambda P, n: mix('#f2c04e', '#fad87a', ss(n[:, 1], -.2, .9) * .5)),
        (rim, '#fffaf0'),
        (stripe + dot, '#f0926e'),
    ], voxel=.0045, tris_max=760, clay_amp=.0002)]


@P('ban_tay', elev=10, azim=-10)
def ban_tay():
    """Friendly raised open-palm emblem symbolizing 'Không! Dừng lại!' safely and warmly."""
    rim = [cyl((0, .165, -.016), (0, .165, .010), .156, .156, n=28)]
    face = [cyl((0, .165, -.004), (0, .165, .016), .136, .136, n=28)]
    palm = [box((.004, .128, .022), .054, .052, .016, .014)]
    fingers = [
        cap((-.038, .168, .022), (-.044, .244, .022), .015, .013),
        cap((-.010, .178, .022), (-.010, .268, .022), .0155, .0135),
        cap((.020, .176, .022), (.022, .264, .022), .015, .013),
        cap((.048, .164, .022), (.056, .238, .022), .0135, .012),
        cap((-.046, .112, .022), (-.092, .156, .022), .0155, .013),
    ]
    wrist = [box((.004, .072, .020), .040, .020, .014, .009)]
    sparkles = [
        ball((-.098, .236, .024), .012),
        ball((.098, .236, .024), .012),
    ]
    return [sculpt('ban_tay', [
        (rim, '#e87860'),
        (face, '#fffaf0'),
        (palm + fingers + wrist, '#f6d2b4'),
        (sparkles, '#f4c858'),
    ], voxel=.0048, tris_max=1200, clay_amp=.0002)]


@P('trai_tim', elev=10, azim=-12)
def trai_tim():
    """Warm coral-and-gold heart badge hovering near a trusted adult when tapped."""
    heart = [
        ell((-.052, .178, 0), .062, .060, .034, (0, 0, 22)),
        ell((.052, .178, 0), .062, .060, .034, (0, 0, -22)),
        box((0, .120, 0), .066, .062, .030, .020, (0, 0, 45)),
    ]
    halo = [ring((0, .152, -.016), .130, .016, axis='z', n=26)]
    return [sculpt('trai_tim', [
        (heart, lambda P, n: mix('#ea7068', '#f69e8e', ss(n[:, 1], -.2, .9) * .45)),
        (halo, '#f4c858'),
    ], voxel=.0048, tris_max=920, clay_amp=.0002, ao=.15)]


@P('sao_mieng', elev=8, azim=-10)
def sao_mieng():
    """Small golden star-sparkle ring highlighting the smiling mouth icon on the poster board."""
    return [sculpt('sao_mieng', [
        (ring((0, .065, 0), .046, .010, axis='z', n=20), '#f4c858'),
        (extr(star(.024, .011), .010, (.054, .106, .006)), '#f08c68'),
    ], voxel=.0035, tris_max=480, clay_amp=0, ao=.1)]


@P('coc_tra', elev=20, azim=-22)
def coc_tra():
    """Cozy pastel-blue ceramic mug of warm milk on the living room coffee table."""
    mug = [lathe(curve([(0, 0), (.038, 0), (.044, .088), (.038, .088), (.034, .014), (0, .014)], 2))]
    handle = [ring((.044, .048, 0), .024, .007, axis='z', n=18, a0=-85, a1=85)]
    drink = [cyl((0, .015, 0), (0, .072, 0), .035, .037, n=16)]
    return [sculpt('coc_tra', [
        (mug + handle, '#72b4d4'),
        (drink, '#fff4dc'),
    ], voxel=.0035, tris_max=600, clay_amp=.0002)]


@P('dauan', elev=18, azim=-12)
def dauan():
    """Glowing coastal-blue and gold detective star badge stamped onto Sổ Thám Tử."""
    return [sculpt('dauan', [
        (extr(star(.075, .036), .018, (0, .075, 0)), '#f6ca54'),
        (ring((0, .075, .014), .030, .008, axis='z', n=20), '#3f88a8'),
    ], voxel=.0035, tris_max=560, clay_amp=0, ao=.1)]


P.run()
