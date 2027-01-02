"""Sculpted props for Chapter 9: Cơn Bão Ghen Tị."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


def _egg_shell(c=(0, 0, 0), rx=.062, ry=.082, rz=.062):
    """Smooth continuous ovoid farm egg profile standing on y = c[1]."""
    pts = []
    for i in range(15):
        t = i / 14.0
        a = t * math.pi
        y = (1.0 - math.cos(a)) * ry
        r = math.sin(a) * rx * (1.0 + 0.14 * math.cos(a))
        pts.append((max(0.0, r), y))
    return lathe(curve(pts, 2), c)


def _basket_mesh(r_bot=.14, r_top=.20, h=.15, col_a='#c49b6c', col_b='#98704e', rim='#e0be8e', ribbon=None):
    """Woven wicker basket body, braided rim, arched handle, and straw nest."""
    body = [lathe(curve([
        (0, 0), (r_bot, 0), (r_bot + .035, h * .45), (r_top, h),
        (r_top - .016, h), (r_bot + .018, h * .45), (r_bot - .016, .018), (0, .018)
    ], 2))]
    rim_ring = [ring((0, h, 0), r_top - .006, .018, axis='y', n=22)]
    handle = [ring((0, h, 0), r_top - .004, .014, axis='z', n=22, a0=0, a1=180)]
    straw = [ell((0, h * .70, 0), r_top - .024, .026, r_top - .024)]
    def weave_c(P, n):
        a = np.arctan2(P[:, 2], P[:, 0])
        w = np.sin(a * 16) * np.sin(P[:, 1] * 85)
        c = mix(col_a, col_b, ss(w, -.35, .55) * .65)
        return mix(c, rim, ss(n[:, 1], .25, .95) * .25)
    parts = [
        (body, weave_c),
        (rim_ring, rim),
        (handle, '#a67c50'),
        (straw, lambda P, n: mix('#ccb06e', '#e6d290', ss(nz3(P * 24, 1, 5), -.3, .5))),
    ]
    if ribbon:
        parts.append((
            [ell((-.032, h + r_top * .96, .018), .028, .016, .010, (0, 12, 22)),
             ell((.032, h + r_top * .96, .018), .028, .016, .010, (0, -12, -22)),
             ball((0, h + r_top * .96, .022), .012)],
            ribbon,
        ))
    return parts


@P('mayghen', elev=10, azim=-10)
def mayghen():
    """Jealousy storm cloud: puffy sage-green top/cheeks shading to dusky violet-purple belly, with pouty face."""
    puffs = [
        ell((0, .02, 0), .19, .135, .13),
        ell((-.145, -.01, .01), .115, .098, .105),
        ell((.145, -.01, .01), .115, .098, .105),
        ell((-.085, .11, -.01), .115, .095, .10),
        ell((.085, .10, -.01), .105, .090, .095),
        ell((-.16, -.08, -.01), .082, .062, .078),
        ell((.16, -.08, -.01), .082, .062, .078),
        ell((0, -.07, -.01), .135, .070, .095),
        ell((-.105, -.015, .102), .048, .038, .034),
        ell((.105, -.015, .102), .048, .038, .034),
    ]
    def cloud_c(P, n):
        # Honors both locked text ("xanh lá / xanh lè") and chapter plan ("Mây Ghen tím") harmoniously
        h = ss(P[:, 1], -.10, .13)
        c = mix('#6d5a94', '#64ae66', h)
        c = mix(c, '#8ec878', ss(n[:, 1] + P[:, 1] * 2.4, .25, 1.0) * .42)
        dL = np.hypot((P[:, 0] + .105) / .055, (P[:, 1] + .018) / .042)
        dR = np.hypot((P[:, 0] - .105) / .055, (P[:, 1] + .018) / .042)
        blush = np.maximum(ss(-dL, -1.0, -.2), ss(-dR, -1.0, -.2)) * (P[:, 2] > .085)
        return mix(c, '#bc84a4', blush * .55)

    brows = [
        cap((-.092, .070, .122), (-.032, .042, .128), .012, .010),
        cap((.092, .070, .122), (.032, .042, .128), .012, .010),
    ]
    eyes = [
        ell((-.060, .018, .124), .020, .023, .012),
        ell((.060, .018, .124), .020, .023, .012),
    ]
    glints = [
        ball((-.054, .027, .135), .0065),
        ball((.066, .027, .135), .0065),
    ]
    mouth = [
        ring((0, -.068, .120), .028, .0085, axis='z', n=14, a0=20, a1=160),
    ]
    swirl = [
        cap((-.05, -.12, -.01), (-.08, -.165, 0), .015, .009),
        cap((-.08, -.165, 0), (-.04, -.190, .005), .011, .006),
    ]
    bolt = [
        extr([(-.008, .045), (.020, .045), (.002, .006), (.024, .006), (-.018, -.058), (-.004, -.010), (-.024, -.010)], .012, (.055, -.155, .025)),
    ]
    return [sculpt('mayghen', [
        (puffs, cloud_c),
        (brows + mouth, '#423450'),
        (eyes, '#2f2836'),
        (glints, '#fffaf0'),
        (swirl, '#a07ed2'),
        (bolt, '#eec050'),
    ], voxel=.0058, tris_max=1550, clay_amp=.0007, ao=.28)]


@P('giona', elev=28, azim=-22)
def giona():
    """Na's overflowing woven egg basket filled with 7 distinct colorful painted eggs."""
    parts = _basket_mesh(r_bot=.16, r_top=.225, h=.165, ribbon='#3f84a4')
    egg_specs = [
        ((-.090, .148, -.045), .050, .064, '#fff4e4', '#e0c6a4', (-14, 18, 12)),
        ((.088, .148, -.050), .049, .062, '#5ca8d6', '#fffaf0', (-10, -14, -18)),
        ((0.0, .150, -.088), .050, .064, '#f0be40', '#fffaf0', (-20, 0, 8)),
        ((-.082, .154, .068), .048, .062, '#e89eb4', '#fffaf0', (18, 16, 14)),
        ((.088, .154, .062), .048, .062, '#a684d4', '#fffaf0', (16, -22, -10)),
        ((-.004, .165, .016), .052, .068, '#e8725c', '#fff4dc', (6, 10, -8)),
        ((.010, .206, -.022), .049, .062, '#f2ca58', '#e8825e', (-6, -8, 18)),
    ]
    for (x, y, z), rx, ry, c1, c2, rot in egg_specs:
        parts.append((
            [ell((x, y, z), rx, ry, rx, rot)],
            lambda P, n, c1=c1, c2=c2, x=x, y=y, z=z: mix(
                c1, c2,
                ss(np.sin((P[:, 1] - y) * 110 + (P[:, 0] - x) * 55), .68, .92) * .72
            ),
        ))
    return [sculpt('giona', parts, voxel=.0052, tris_max=2000, clay_amp=.0004, ao=.28)]


@P('giongo', elev=28, azim=-22)
def giongo():
    """Ngô's smaller woven egg basket with coral bow and 3 pastel eggs."""
    parts = _basket_mesh(r_bot=.125, r_top=.172, h=.132, col_a='#d6b082', col_b='#a67c52', rim='#edd0a2', ribbon='#e87660')
    for (x, y, z), rx, ry, col, rot in [
        ((-.056, .122, .018), .044, .056, '#fff4e0', (10, 12, 16)),
        ((.056, .122, -.014), .044, .056, '#62aed8', (-12, -10, -14)),
        ((0.0, .130, -.056), .044, .056, '#f0be46', (-18, 0, 6)),
    ]:
        parts.append(([ell((x, y, z), rx, ry, rx, rot)], col))
    return [sculpt('giongo', parts, voxel=.0050, tris_max=1450, clay_amp=.0003, ao=.26)]


@P('trungto', elev=20, azim=-18)
def trungto():
    """Ngô's giant prize warm-gold speckled egg with a crisp coral zig-zag stripe."""
    body = [_egg_shell((0, 0, 0), rx=.076, ry=.100, rz=.076)]
    def c(P, n):
        x, y, z = P.T
        base = mix('#e4a22c', '#f6d872', ss(n[:, 1] + y * 2.2, -.2, .95))
        a = np.arctan2(z, x)
        band = ss(-(np.abs(y - .094 - .013 * np.sin(a * 6)) - .014), -.004, .004)
        base = mix(base, '#dc644e', band * .90)
        dot = ss(np.sin(x * 75) * np.sin(y * 70 + 1.0) * np.sin(z * 75), .50, .78) * (1.0 - band)
        return mix(base, '#fffaf0', dot * .88)
    return [sculpt('trungto', [(body, c)], voxel=.0040, tris_max=900, clay_amp=.0003, ao=.20)]


@P('trungdo', elev=24, azim=-18)
def trungdo():
    """Oversized coral-pink speckled farm egg easy for kids to tap on the lawn."""
    body = [_egg_shell((0, 0, 0), rx=.064, ry=.086, rz=.064)]
    def c(P, n):
        x, y, z = P.T
        base = mix('#e4705e', '#f6a89a', ss(n[:, 1], -.2, .9))
        dot = ss(np.sin(x * 80 + .4) * np.sin(y * 75) * np.sin(z * 80 - .3), .45, .72)
        return mix(base, '#fffaf0', dot * .88)
    return [sculpt('trungdo', [(body, c)], voxel=.0040, tris_max=720, clay_amp=.0003, ao=.18)]


@P('trungxanh', elev=24, azim=-18)
def trungxanh():
    """Oversized sky-blue striped farm egg for the lawn egg hunt."""
    body = [_egg_shell((0, 0, 0), rx=.064, ry=.086, rz=.064)]
    def c(P, n):
        x, y, z = P.T
        base = mix('#3c88b2', '#86c8ea', ss(n[:, 1], -.2, .9))
        a = np.arctan2(z, x)
        wave = ss(-(np.abs(y - .088 - .011 * np.sin(a * 5)) - .013), -.004, .004)
        base = mix(base, '#fffaf0', wave * .90)
        wave2 = ss(-(np.abs(y - .052) - .007), -.003, .003)
        return mix(base, '#f8d468', wave2 * .85)
    return [sculpt('trungxanh', [(body, c)], voxel=.0040, tris_max=720, clay_amp=.0003, ao=.18)]


@P('trungvang', elev=24, azim=-18)
def trungvang():
    """Oversized sunny butter-yellow egg with mint stripe for the lawn egg hunt."""
    body = [_egg_shell((0, 0, 0), rx=.064, ry=.086, rz=.064)]
    def c(P, n):
        x, y, z = P.T
        base = mix('#ebb43e', '#ffe484', ss(n[:, 1], -.2, .9))
        band = ss(-(np.abs(y - .084) - .013), -.004, .004)
        base = mix(base, '#64b29a', band * .85)
        dot = ss(np.sin(x * 78) * np.sin((y - .13) * 80) * np.sin(z * 78), .52, .78) * (1.0 - band)
        return mix(base, '#fffaf0', dot * .85)
    return [sculpt('trungvang', [(body, c)], voxel=.0040, tris_max=720, clay_amp=.0003, ao=.18)]


@P('somoi', elev=22, azim=-18)
def somoi():
    """Bông's little teal pocket Clue Notebook (Sổ Manh Mối) with a yellow pencil tucked alongside."""
    cover = [box((0, .090, 0), .078, .090, .016, .008)]
    pages = [box((.004, .090, 0), .072, .084, .011, .004)]
    spine = [cap((-.075, .008, 0), (-.075, .172, 0), .015)]
    lens = [ring((.002, .105, .018), .024, .005, axis='z', n=18), cap((.018, .088, .018), (.038, .068, .018), .0055)]
    pencil = [cap((.088, .020, .006), (.088, .172, .006), .009)]
    tip = [cap((.088, .172, .006), (.088, .192, .006), .009, .002)]
    return [sculpt('somoi', [
        (cover, '#4a98aa'),
        (pages, '#fffaf0'),
        (spine, '#346e84'),
        (lens, '#f4c652'),
        (pencil, '#f08a6c'),
        (tip, '#f6dcb8'),
    ], voxel=.0040, tris_max=820, clay_amp=.0002, ao=.26)]


P.run()
