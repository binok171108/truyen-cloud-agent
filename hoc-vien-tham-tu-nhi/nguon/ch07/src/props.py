"""Sculpted props for Chapter 7: Bóng Ma Trong Phòng Tối."""
import os, sys, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))
from claylib import *

P = Props(os.path.join(CH_DIR, 'src/_raw/props'))


@P('bongma', elev=12, azim=-10)
def bongma():
    """Gentle soft lavender-slate wall shadow shaped like a cat-eared egg chair under a blanket."""
    # Flat relief so it sits neatly against the bedroom wall; soft color (never pure black, never scary!)
    col = lambda P, n: mix('#70729a', '#8c8eb4', ss(P[:, 1], 0.05, 0.92) * 0.6 + ss(np.abs(P[:, 0]), 0.15, 0.34) * 0.25)
    body = [
        ell((0, 0.44, 0), 0.27, 0.36, 0.018),
        # softly draping blanket bottom lobes
        ell((-0.17, 0.14, 0), 0.12, 0.12, 0.017),
        ell((0.0, 0.10, 0), 0.14, 0.10, 0.017),
        ell((0.17, 0.15, 0), 0.12, 0.12, 0.017),
        # two unmistakable pointy cat ears (matching the egg chair!)
        cap((-0.14, 0.68, 0), (-0.23, 0.92, 0), 0.088, 0.028),
        cap((0.14, 0.68, 0), (0.23, 0.92, 0), 0.088, 0.028),
        # tiny soft blanket-fold wisps on sides
        ell((-0.25, 0.36, 0), 0.09, 0.15, 0.016, (0, 0, 18)),
        ell((0.25, 0.35, 0), 0.09, 0.15, 0.016, (0, 0, -18)),
    ]
    ob = sculpt('bongma', [(body, col)], voxel=0.010, tris_max=780, clay_amp=0.0006, ao=0.1, pivot=(0, 0, 0))
    return [ob]


@P('mayso', elev=14, azim=-16)
def mayso():
    """Cute fluffy pastel-lavender worried cloud ('Mây Sợ') floating above Khoai."""
    cloud_c = lambda P, n: mix('#9886cc', '#cabcf0', ss(n[:, 1], -0.45, 0.85))
    body = [
        ell((0, 0.16, 0), 0.18, 0.105, 0.115),
        ball((-0.13, 0.14, 0.01), 0.090),
        ball((0.13, 0.14, 0.01), 0.090),
        ball((-0.065, 0.23, 0), 0.098),
        ball((0.075, 0.22, 0.01), 0.094),
        ball((0, 0.13, 0.035), 0.085),
    ]
    eyes = [
        ball((-0.052, 0.178, 0.118), 0.017),
        ball((0.052, 0.178, 0.118), 0.017),
        # tiny worried raised inner brows
        cap((-0.078, 0.214, 0.118), (-0.034, 0.226, 0.118), 0.007, 0.006),
        cap((0.078, 0.214, 0.118), (0.034, 0.226, 0.118), 0.007, 0.006),
    ]
    cheeks = [
        ell((-0.092, 0.145, 0.112), 0.024, 0.014, 0.010),
        ell((0.092, 0.145, 0.112), 0.024, 0.014, 0.010),
    ]
    mouth = [ell((0, 0.134, 0.122), 0.018, 0.012, 0.008)]
    ob = sculpt('mayso', [
        (body, cloud_c),
        (eyes, '#3c3038'),
        (cheeks, '#f29ab4'),
        (mouth, '#5c4c70'),
    ], voxel=0.006, tris_max=1100, clay_amp=0.0004, ao=0.18, pivot=(0, 0.05, 0))
    return [ob]


@P('ghetrung', elev=16, azim=-24)
def ghetrung():
    """Cute cat-eared rocking egg chair with separate wood stand (`de`) and swinging shell (`ghe`)."""
    # Stand base sits flat at y = 0
    wood_c = lambda P, n: mix('#a87e5a', '#d8b082', ss(n[:, 1], -0.4, 0.9))
    de = sculpt('de', [(
        [ring((0, 0.028, 0), 0.34, 0.026, axis='y', n=24),
        cap((-0.26, 0.03, -0.02), (-0.18, 0.24, -0.04), 0.026, 0.022),
        cap((0.26, 0.03, -0.02), (0.18, 0.24, -0.04), 0.026, 0.022),
        # curved back arch rising to hang/cradle the egg basket
        cap((-0.02, 0.04, -0.32), (-0.02, 0.56, -0.34), 0.028, 0.025),
        cap((-0.02, 0.56, -0.34), (0.0, 1.06, -0.22), 0.025, 0.022),
        cap((0.0, 1.06, -0.22), (0.0, 1.12, -0.02), 0.022, 0.020),
        # lower cross-rail
        cap((-0.32, 0.028, 0), (0.32, 0.028, 0), 0.020, 0.020),
        cap((0, 0.028, -0.32), (0, 0.028, 0.28), 0.020, 0.020)],
        wood_c,
    )], voxel=0.011, tris_max=820, clay_amp=0.0005, pivot=(0, 0, 0))

    # Egg shell basket pivoted near the top hanger (0, 1.04, -0.02) so gentle rocking swings cleanly!
    shell_c = lambda P, n: mix('#dfd2f0', '#f6f0fa', ss(n[:, 1] + n[:, 2] * 0.2, -0.3, 0.9))
    ear_in = '#f6b8c4'
    # Build shell as back half-egg + thick rim + two pointy cat ears + warm peach seat cushion
    back = [
        ell((0, 0.54, -0.10), 0.31, 0.39, 0.16),
        # rounded bottom cradle
        ell((0, 0.26, -0.02), 0.27, 0.12, 0.21),
        # side arms curving forward
        ell((-0.26, 0.48, 0.01), 0.075, 0.24, 0.14, (0, 16, 8)),
        ell((0.26, 0.48, 0.01), 0.075, 0.24, 0.14, (0, -16, -8)),
        # cat ears on top of the egg shell!
        cap((-0.15, 0.82, -0.09), (-0.23, 1.06, -0.08), 0.082, 0.026),
        cap((0.15, 0.82, -0.09), (0.23, 1.06, -0.08), 0.082, 0.026),
    ]
    ears_inner = [
        cap((-0.16, 0.86, -0.04), (-0.22, 1.02, -0.04), 0.044, 0.016),
        cap((0.16, 0.86, -0.04), (0.22, 1.02, -0.04), 0.044, 0.016),
    ]
    rim = [ring((0, 0.54, 0.04), 0.31, 0.024, axis='z', n=24)]
    cushion = [
        ell((0, 0.31, 0.02), 0.24, 0.075, 0.18),
        ell((0, 0.50, -0.02), 0.22, 0.16, 0.075, (14, 0, 0)),
    ]
    ghe = sculpt('ghe', [
        (back, shell_c),
        (ears_inner, ear_in),
        (rim, '#c8b4e0'),
        (cushion, '#f6c2a2'),
    ], voxel=0.011, tris_max=1350, clay_amp=0.0006, pivot=(0, 1.06, -0.02))
    return [de, ghe]


@P('chantrang', elev=22, azim=-22)
def chantrang():
    """Soft folded & draped cream-white blanket Khoai left on the egg chair."""
    bl_c = lambda P, n: mix(
        mix('#eee6dc', '#fffaf0', ss(n[:, 1], -0.4, 0.8)),
        '#b8a4dc',
        ss(-(np.abs(P[:, 1] - 0.08) - 0.025), -0.004, 0.004),
    )
    parts = [
        (box((0, 0.12, 0), 0.21, 0.075, 0.15, 0.048, (8, 0, -4)), bl_c),
        (ell((-0.14, 0.07, 0.08), 0.10, 0.085, 0.09, (18, 0, 14)), '#fffaf0'),
        (ell((0.12, 0.09, 0.07), 0.12, 0.095, 0.10, (12, 0, -10)), '#faf4ec'),
        (ell((0.0, 0.20, -0.02), 0.16, 0.075, 0.11), '#fffaf0'),
        # tiny embroidered golden stars
        (extr(star(0.026, 0.012), 0.010, (-0.06, 0.16, 0.145), rot=(90, 0, 0)), '#ffd86a'),
        (extr(star(0.022, 0.010), 0.010, (0.07, 0.12, 0.155), rot=(90, 0, 18)), '#ffd86a'),
    ]
    return [sculpt('chantrang', parts, voxel=0.007, tris_max=860, clay_amp=0.0005, pivot=(0, 0, 0))]


@P('aokhoac', elev=20, azim=-24)
def aokhoac():
    """Soft pastel sky-blue draped cardigan jacket on the wooden side chair."""
    coat_c = lambda P, n: mix('#6a98c4', '#94bee4', ss(n[:, 1], -0.4, 0.9))
    parts = [
        (box((0, 0.13, 0), 0.17, 0.11, 0.13, 0.045, (10, 0, 5)), coat_c),
        (ell((-0.16, 0.10, 0.06), 0.075, 0.11, 0.08, (18, 0, 22)), coat_c),
        (ell((0.16, 0.09, 0.05), 0.075, 0.11, 0.08, (14, 0, -24)), coat_c),
        # soft cream collar fold
        (box((0, 0.22, -0.01), 0.11, 0.042, 0.08, 0.022), '#fffaf0'),
        # little warm wood buttons
        (ball((0, 0.15, 0.128), 0.016), '#d4a26c'),
        (ball((0, 0.09, 0.128), 0.016), '#d4a26c'),
    ]
    return [sculpt('aokhoac', parts, voxel=0.007, tris_max=820, clay_amp=0.0005, pivot=(0, 0, 0))]


@P('congtac', elev=10, azim=-12)
def congtac():
    """Friendly oversized bedroom light-switch wall plate with a raised coral-gold toggle."""
    plate = sculpt('de', [
        (box((0, 0.17, 0), 0.12, 0.17, 0.024, 0.018), '#fffaf0'),
        (box((0, 0.17, 0.022), 0.075, 0.105, 0.014, 0.010), '#e2d8ea'),
        (ball((-0.09, 0.30, 0.026), 0.010), '#c8b4dc'),
        (ball((0.09, 0.30, 0.026), 0.010), '#c8b4dc'),
    ], voxel=0.005, tris_max=480, clay_amp=0.0002, pivot=(0, 0, 0))
    nut = sculpt('nut', [
        (box((0, 0.17, 0.042), 0.056, 0.080, 0.022, 0.012, (-12, 0, 0)), '#f2a46c'),
        (ball((0, 0.215, 0.062), 0.014), '#ffe894'),
    ], voxel=0.004, tris_max=320, clay_amp=0.0001, pivot=(0, 0.17, 0.028))
    return [plate, nut]


@P('denngu', elev=18, azim=-22)
def denngu():
    """Cozy little cloud-and-star bedside night lamp (`de` wood stand + `chup` glowing shade)."""
    de = sculpt('de', [
        (lathe(curve([(0, 0), (0.095, 0), (0.088, 0.030), (0.036, 0.068), (0.028, 0.165), (0, 0.165)], 3)), '#d4a678'),
    ], voxel=0.005, tris_max=420, clay_amp=0.0002, pivot=(0, 0, 0))
    chup = sculpt('chup', [
        (lathe(curve([(0, 0.155), (0.135, 0.155), (0.125, 0.220), (0.095, 0.305), (0.040, 0.328), (0, 0.328)], 3)), '#ffea9c'),
        (extr(star(0.036, 0.017), 0.012, (0, 0.242, 0.118), rot=(90, 0, 0)), '#f2b84c'),
    ], voxel=0.006, tris_max=560, clay_amp=0.0002, ao=0.05, pivot=(0, 0.155, 0))
    return [de, chup]


@P('denphong', elev=12, azim=-16)
def denphong():
    """Warm bedroom wall sconce mounted above the light switch."""
    de = sculpt('de', [
        (cyl((0, 0.08, -0.04), (0, 0.08, 0.04), 0.075, 0.068, n=16), '#d4a678'),
        (cap((0, 0.08, 0.03), (0, 0.10, 0.12), 0.020, 0.018), '#c89868'),
    ], voxel=0.005, tris_max=340, clay_amp=0.0002, pivot=(0, 0, 0))
    chup = sculpt('chup', [
        (lathe(curve([(0, 0.09), (0.14, 0.09), (0.11, 0.25), (0.04, 0.28), (0, 0.28)], 2), (0, 0, 0.12)), '#ffe8a4'),
    ], voxel=0.006, tris_max=420, clay_amp=0.0002, ao=0.05, pivot=(0, 0.09, 0.12))
    return [de, chup]


@P('cuaso', elev=10, azim=-8)
def cuaso():
    """Two hinged window shutter/sash wings (`canhT`, `canhP`) for the breezy window in Zone B."""
    def wing(name, side):
        # outer hinge at x = side * 0.56; width 0.54, height 0.88
        cx = side * 0.28
        wood = [
            box((cx, 0.44, 0), 0.27, 0.44, 0.022, 0.010),
            # raised cross frame bars
            box((cx, 0.44, 0.022), 0.24, 0.032, 0.010, 0.005),
            box((cx, 0.04, 0.022), 0.26, 0.04, 0.012, 0.006),
            box((cx, 0.84, 0.022), 0.26, 0.04, 0.012, 0.006),
        ]
        # pale moonlit glass/louver inset
        pane = [
            box((cx, 0.64, 0.020), 0.20, 0.16, 0.010, 0.004),
            box((cx, 0.24, 0.020), 0.20, 0.16, 0.010, 0.004),
        ]
        return sculpt(name, [
            (wood, '#828ec0'),
            (pane, '#c8d8f6'),
        ], voxel=0.009, tris_max=460, clay_amp=0.0002, pivot=(side * 0.54, 0.44, 0))
    return [wing('canhT', 1), wing('canhP', -1)]


@P('goibong', elev=18, azim=-16)
def goibong():
    """Plump cuddly star-eared plush pillow Khoai hugs."""
    c = lambda P, n: mix('#f8d8c8', '#fff4ea', ss(n[:, 1], -0.4, 0.8))
    body = [
        box((0, 0.16, 0), 0.16, 0.15, 0.085, 0.068),
        # four cute corner pillow puffs
        ball((-0.14, 0.28, 0), 0.052),
        ball((0.14, 0.28, 0), 0.052),
        ball((-0.14, 0.05, 0), 0.045),
        ball((0.14, 0.05, 0), 0.045),
    ]
    trim = [
        ring((0, 0.16, -0.025), 0.168, 0.015, axis='z', n=20),
    ]
    eyes = [
        ell((-0.056, 0.188, 0.095), 0.017, 0.012, 0.012),
        ell((0.056, 0.188, 0.095), 0.017, 0.012, 0.012),
    ]
    cheeks = [
        ell((-0.090, 0.146, 0.090), 0.026, 0.015, 0.012),
        ell((0.090, 0.146, 0.090), 0.026, 0.015, 0.012),
    ]
    smile = [ell((0, 0.148, 0.096), 0.020, 0.010, 0.012)]
    return [sculpt('goibong', [
        (body, c),
        (trim, '#c4b0e0'),
        (eyes, '#4a3a48'),
        (cheeks, '#f29eb6'),
        (smile, '#6e4e62'),
    ], voxel=0.0055, tris_max=960, clay_amp=0.0004, pivot=(0, 0, 0))]


@P('dauan', elev=18, azim=-10)
def dauan():
    """Glowing lavender-and-gold detective badge emblem for 'Vụ án Bóng Ma'."""
    return [sculpt('dauan', [
        (extr(star(0.075, 0.036), 0.018, (0, 0.075, 0)), '#ffd452'),
        (ring((0, 0.075, 0.014), 0.032, 0.009, axis='z', n=20), '#826cc0'),
        (ball((0, 0.075, 0.018), 0.016), '#fff4dc'),
    ], voxel=0.0038, tris_max=580, clay_amp=0, ao=0.1)]


P.run()
