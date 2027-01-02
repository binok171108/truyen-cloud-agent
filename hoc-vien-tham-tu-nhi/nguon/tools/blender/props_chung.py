"""Shared props for Cốm và Học Viện Thám Tử Nhí: sothamtu.glb, trangbay.glb.
Run: /tmp/bpyenv/venv311/bin/python tools/blender/props_chung.py -- [sothamtu,trangbay]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claylib import *

OUT = os.environ.get('PROPS_OUT', '/tmp/tn_shared_raw')
P = Props(OUT)

PURPLE = lambda P, n: mix('#7a5cb8', '#543b8c', ss(-n[:, 1] + n[:, 2] * .2, -.2, .9) * .55)
GOLD = lambda P, n: mix('#f2be44', '#c98820', ss(-n[:, 1], -.1, .9) * .55)
PAGE = lambda P, n: mix('#fdf2d6', '#fffdf6', ss(n[:, 2] + n[:, 1] * .3, .0, .9))


def tilt(ob, deg=14):
    ob.rotation_euler = (math.radians(deg), 0, 0)
    return ob


@P('sothamtu', elev=32, azim=-18)
def sothamtu():
    """Open purple-leather detective notebook resting on a desk (y=0), tilted gently toward the viewer."""
    W2, H2 = .22, .155
    cover = [box((0, .010, 0), W2 + .018, .010, H2 + .016, .008)]
    pages = [box((s * (W2 / 2 + .004), .028, 0), W2 / 2, .014, H2, .008) for s in (-1, 1)]
    corners = [box((s * (W2 + .012), .012, t * (H2 + .010)), .024, .012, .024, .006) for s in (-1, 1) for t in (-1, 1)]
    spine = [cap((0, .022, -H2), (0, .022, H2), .009)]
    # ruled lines on left & right pages
    lines = [box((-.112, .0425, -.085 + .038 * k), .078, .0018, .0032, .001) for k in range(5)]
    lines += [box((.112, .0425, -.085 + .038 * k), .078, .0018, .0032, .001) for k in range(2)]
    # cute gold mini magnifying glass emblem on top-left corner of left page
    badge = [ring((-.115, .045, -.105), .024, .0055, axis='y', n=20), cap((-.098, .045, -.088), (-.076, .045, -.068), .0055)]
    bia = sculpt('bia', [
        (cover, PURPLE),
        (pages, lambda P, n: mix('#fff8e6', '#e6d8bc', ss(np.sin(P[:, 1] * 480), -.2, 1) * (np.abs(n[:, 1]) < .6))),
        (corners, GOLD),
        (spine, '#5a4094'),
        (lines, '#8d7ec0'),
        (badge, GOLD),
    ], voxel=.0045, tris_max=2200, clay_amp=.0002, ao=.35, jitter=.01)

    # glowing gold writing bars that appear when Cốm records a case
    v1 = sculpt('viet1', [(box((.112, .0455, .005), .076, .004, .010, .002), '#ffcb46')], voxel=.0035, tris_max=260, clay_amp=0, ao=.1)
    v2 = sculpt('viet2', [(box((.112, .0455, .048), .068, .004, .010, .002), '#ffcb46')], voxel=.0035, tris_max=260, clay_amp=0, ao=.1)
    # embossed purple-gold star stamp on right page
    dauan = sculpt('dauan', [(extr(star(.026, .012), .008, (.112, .048, .105), rot=(90, 0, 0)), '#f8c844')], voxel=.0032, tris_max=320, clay_amp=0, ao=.1)
    return [bia, v1, v2, dauan]


@P('trangbay', elev=18, azim=-18)
def trangbay():
    """One glowing notebook page that flaps left/right halves like wings (matches shared/khuon.js vo())."""
    out = []
    for s, nm in ((-1, 'canhT'), (1, 'canhP')):
        out.append(sculpt(nm, [
            (box((s * .115, 0, 0), .113, .150, .0065, .006), PAGE),
            ([box((s * .112, .085 - .046 * k, .0075), .078 - .014 * (k % 2), .0052, .0035, .002) for k in range(4)], '#7a62b8'),
            ([box((s * .118, t * .132, .0070), .092, .0045, .0035, .002) for t in (-1, 1)], '#f2c048'),
        ], voxel=.0050, tris_max=620, pivot=(0, 0, 0), clay_amp=.0005))
    return out


if __name__ == '__main__':
    P.run()
