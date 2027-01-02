# Chương 12 · Lời Hứa Bị Bỏ Quên.
# a: Nhà sách lớn hai gian (x -12) · b: Góc kẹp sách cá heo xanh (x 0) · c: Phòng Nhím cạnh nhà sách (x 12)
import sys, os, math, random
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))

from worldlib import *
from lite import *
from deco import pt, shr, rug2, bike, arch, cushion, cyp

W = World(
    CH_DIR,
    zones=dict(a=-12, b=0, c=12),
    theme='city',
    seed=112,
    path='paving',
    theme_over=dict(
        ground=['#98c46c', '#b4d882', '#86b460'],
        grass=['#cce678', '#9cd05c', '#72b454', '#4e924c'],
        leaf=['#488c72', '#6eb06c', '#98cc76', '#c2e28c'],
        flowers=dict(pink=1.0, daisy=1.0, butter=1.1, blue=0.9),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR = '#fffaf0'     # warm cream
TE = '#458a88'     # bookstore teal
BL = '#3c80a6'     # dolphin ocean blue
SB = '#8bcfec'     # sky blue accent
MI = '#d2ecdf'     # pale mint
CO = '#e87e68'     # soft coral
PE = '#f6a48e'     # light peach roof
YE = '#f2c04c'     # butter yellow
WO = '#d4a678'     # light oak wood
BR = '#96725a'     # trim wood


def book_bin(x, z, w=0.58, d=0.38, col=TE):
    """Low wooden picture-book display crate along bookstore walls."""
    y = W._floor(x, z)
    W.box((x, y + 0.16, z), (w, 0.32, d), col, 'wood')
    W.box((x, y + 0.34, z), (w + 0.04, 0.05, d + 0.04), '#fff4dc', 'trim')
    for i, c in enumerate((CO, SB, YE, '#82c086', '#f29eb6')):
        bx = x - w * 0.34 + i * (w * 0.17)
        W.box((bx, y + 0.44, z + (i % 2) * 0.04 - 0.02), (0.045, 0.18, 0.22), c, 'prop', rot=(0, 8 - i * 4, 6))
    W.block(x, z, w / 2 + 0.03, d / 2 + 0.03)
    W.clear(x - w / 2 - 0.06, x + w / 2 + 0.06, z - d / 2 - 0.06, z + d / 2 + 0.06)


def dolphin_mural(x, y, z, w=1.42, h=0.82):
    """Framed cheerful pastel ocean & jumping dolphin panel on back wall."""
    W.box((x, y, z + 0.02), (w + 0.14, h + 0.14, 0.05), '#c49464', 'wood')
    W.box((x, y, z + 0.046), (w, h, 0.02), '#cfe8f4', 'trim')
    W.box((x, y - h * 0.28, z + 0.058), (w, h * 0.42, 0.015), '#7ab8dc', 'trim')
    W.box((x, y - h * 0.10, z + 0.062), (w * 0.92, 0.06, 0.012), '#d2ecdf', 'trim')
    # pastel sun
    W.add([ell((x - w * 0.30, y + h * 0.22, z + 0.062), 0.11, 0.11, 0.015)], '#ffe28a', res=.3)
    # stylized leaping blue dolphin silhouette
    W.add([
        ell((x + 0.04, y + 0.06, z + 0.068), 0.26, 0.10, 0.020, (0, 0, 18)),
        ell((x + 0.28, y + 0.12, z + 0.068), 0.11, 0.065, 0.018, (0, 0, -10)),
        ell((x - 0.24, y - 0.04, z + 0.068), 0.09, 0.055, 0.016, (0, 0, 38)),
        ell((x - 0.30, y - 0.08, z + 0.068), 0.05, 0.095, 0.015, (0, 0, 22)),
        ell((x + 0.02, y + 0.17, z + 0.068), 0.075, 0.065, 0.016, (0, 0, -16)),
    ], BL, res=.35)
    W.add([ell((x + 0.08, y + 0.02, z + 0.076), 0.17, 0.045, 0.012, (0, 0, 18))], CR, res=.3)


def street_connector(x_mid):
    """Paved pastel city stretch between two zones — never empty, clear path z in [0.3, 1.0]."""
    W.paving(x_mid - 2.6, x_mid + 2.6, -2.1, -0.15, 'paving', '#efe6d6')
    W.fence(x_mid - 2.4, -2.15, x_mid + 2.4, -2.15, col='#f7f1e6')
    W.bench(x_mid - 0.9, -1.55, 1.15, TE, back=True)
    pt(W, x_mid + 0.95, -1.35, 0.20, 0.30, CO, fl='#ffe28a')
    shr(W, x_mid - 1.9, -1.85, 0.44, fl='#f29eb6')
    shr(W, x_mid + 1.85, -1.85, 0.42, fl='#fff4dc')
    W.lamp(x_mid + 0.1, -1.85, 2.0, '#5c6d86')
    W.tree(x_mid - 1.2, -4.4, 0.98)
    W.tree(x_mid + 1.4, -4.8, 1.04)


# ═════ a · Nhà sách lớn hai gian (Trang 1 & Trang 5)
W.zone('a')
RW_A, RD_A, RH_A = 5.7, 2.8, 2.38
RZ_A = -0.35
ZB_A = RZ_A - RD_A + 0.04
W.room(0.0, RZ_A, w=RW_A, d=RD_A, h=RH_A,
       wall=('plaster', '#f7f1e6'),
       floor=('deck', '#f4e6ce'),
       roof=('curvedtile', CO),
       rtype='gable', rh=3.36, side=0.42, beam=CR, ridge='#c0645a', wain='#d2ecdf')

# Two-bay visual divider on back wall & warm cream framing
W.box((0.0, RH_A / 2, ZB_A + 0.04), (0.18, RH_A, 0.14), CR, 'trim')
W.box((0.0, RH_A + 0.02, RZ_A - 0.04), (RW_A + 0.30, 0.18, 0.22), TE, 'trim')
W.sign('Nhà Sách Lớn', (0.0, 2.24, 0.14), 2.02, 0.30, bg=TE, fg=CR, edge='#2e6462')

# Left bay: teal bookshelves + cozy window + framed art
W.shelf(-2.02, ZB_A + 0.19, 1.32, 1.88, 0.30, 4, col=TE, fill='books')
W.window(-0.82, 1.54, ZB_A - 0.01, 0.92, 0.80, shutters='#5a9cb4', glow=True)
W.clock(-0.82, 2.12, ZB_A + 0.02, 0.12, CO)

# Right bay: teal bookshelves + bright window + framed picture
W.window(0.82, 1.54, ZB_A - 0.01, 0.92, 0.80, shutters='#5a9cb4', glow=True)
W.picture(0.82, 2.10, ZB_A + 0.02, 0.42, 0.24, 'boat', frame='#c49464')
W.shelf(2.02, ZB_A + 0.19, 1.32, 1.88, 0.30, 4, col=TE, fill='books')

# Subtle bunting across high interior beam for friendly bookstore warmth
W.bunting((-2.5, 2.16, -0.78), (2.5, 2.16, -0.78), n=10, sag=0.14, cols=(CO, YE, SB, '#82c086', '#f29eb6'))
hang(-1.18, 1.98, -1.62, YE, 0.26)
hang(1.18, 1.98, -1.62, '#f6c86c', 0.26)

# Reading table centered cleanly at z=-1.78 (front -1.48, leaving clear lane in front!)
TX_A, TZ_A, TH_A = 0.0, -1.78, 0.52
W.table(TX_A, TZ_A, 1.52, 0.62, TH_A, id='bannhasach', col='#dfb688', leg='#9a7256')
W.box((TX_A, TH_A + 0.006, TZ_A), (1.28, 0.012, 0.46), TE, 'trim')
W.box((TX_A, TH_A + 0.011, TZ_A), (1.18, 0.012, 0.38), MI, 'trim')
W.mark('capnhim_spot', TX_A - 0.52, TH_A + 0.017, TZ_A - 0.02)
W.mark('sachcaheo_a', TX_A + 0.10, TH_A + 0.017, TZ_A + 0.05)
W.mark('sachmoi_a', TX_A - 0.08, TH_A + 0.017, TZ_A + 0.04)
W.mark('caheo_may', TX_A - 0.20, TH_A + 0.017, TZ_A + 0.07)
W.mark('giaynho_start', TX_A + 0.04, TH_A + 0.017, TZ_A + 0.14)
W.mark('sothamtu', TX_A + 0.46, TH_A + 0.017, TZ_A - 0.02)

# Small decorative floor book-bins & cushions at far corners
book_bin(-2.18, -1.52, col=TE)
book_bin(2.18, -1.52, col=BL)
cushion(W, -2.18, 0.05, -0.82, CO, 0.22)
cushion(W, 2.18, 0.05, -0.82, YE, 0.22)
rug2(W, 0.0, -1.04, 3.6, 1.32, '#5a9cb4', '#fff4dc', CO)

# Outside bookstore sidewalk & city backdrop
W.paving(-5.6, 5.6, -2.6, -0.15, 'paving', '#efe6d6')
pt(W, -3.35, -0.58, 0.21, 0.32, TE, fl='#ffe28a')
pt(W, 3.35, -0.58, 0.21, 0.32, CO, fl='#f29eb6')
W.lamp(-3.85, -1.55, 2.05, '#5c6d86')
W.house(-6.4, -5.6, w=3.2, d=2.6, wh=2.2, rh=3.3, wall=('plaster', '#fff2dc'), roof=('tiles', '#5f96aa'), ridge='#457688')
W.window(-6.4, 1.35, -5.6, 0.78, 0.72, shutters=CO, glow=True)
shr(W, -4.65, -1.35, 0.46, fl='#fff4dc')
W.tree(-5.2, -3.8, 1.05)

# Connector a <-> b (zone-local +6 = world -6)
street_connector(6.0)


# ═════ b · Góc kẹp sách cá heo xanh (Trang 2 & Trang 3)
W.zone('b')
RW_B, RD_B, RH_B = 4.9, 2.5, 2.30
RZ_B = -0.35
ZB_B = RZ_B - RD_B + 0.04
W.room(0.0, RZ_B, w=RW_B, d=RD_B, h=RH_B,
       wall=('plaster', '#e8f4f6'),
       floor=('floortile', '#fffaf0'),
       roof=('slate', '#4a88a6'),
       rtype='flat', side=0.40, beam=CR, wain='#cfe6e4')

# Scalloped pastel blue fascia stripe & sign
for i in range(9):
    bx = -2.0 + i * 0.5
    W.box((bx, RH_B + 0.04, RZ_B - 0.02), (0.48, 0.16, 0.16), BL if i % 2 == 0 else SB, 'trim')
W.sign('Góc Cá Heo Xanh', (0.0, 2.38, 0.06), 2.02, 0.30, bg=BL, fg=CR, edge='#2a5e7c')

# Back wall dolphin ocean mural + flanking low teal shelves
dolphin_mural(0.0, 1.66, ZB_B + 0.02, 1.62, 0.72)
W.shelf(-1.74, ZB_B + 0.18, 0.96, 1.62, 0.28, 4, col=BL, fill='books')
W.shelf(1.74, ZB_B + 0.18, 0.96, 1.62, 0.28, 4, col=TE, fill='mix')
W.wallshelf(-1.74, 1.94, ZB_B + 0.02, 0.68, 'plants')
W.wallshelf(1.74, 1.94, ZB_B + 0.02, 0.68, 'jars')
hang(-0.92, 1.92, -1.55, '#8bcfec', 0.24)
hang(0.92, 1.92, -1.55, YE, 0.24)

# Bookmark display table
TX_B, TZ_B, TH_B = 0.0, -1.66, 0.52
W.table(TX_B, TZ_B, 1.48, 0.60, TH_B, id='bankepsach', col='#e6dcc8', leg=BL)
W.box((TX_B, TH_B + 0.006, TZ_B), (1.24, 0.012, 0.44), BL, 'trim')
W.box((TX_B, TH_B + 0.011, TZ_B), (1.14, 0.012, 0.36), '#dff2fa', 'trim')
# Decorative little bookmark holder cup on right corner of table
W.cyl((TX_B + 0.50, TH_B + 0.017, TZ_B - 0.10), 0.072, 0.12, '#f2c04c')
W.box((TX_B + 0.48, TH_B + 0.15, TZ_B - 0.10), (0.026, 0.12, 0.012), CO, 'prop', rot=(0, 8, 12))
W.box((TX_B + 0.52, TH_B + 0.15, TZ_B - 0.09), (0.026, 0.11, 0.012), '#82c086', 'prop', rot=(0, -6, -10))
# Key marks for Nhím's new book and dolphin bookmark
W.mark('sachmoi_b', TX_B - 0.14, TH_B + 0.017, TZ_B + 0.02)
W.mark('kepsach_b', TX_B + 0.14, TH_B + 0.017, TZ_B + 0.06)

# Cozy reading stools & pots
cushion(W, -1.85, 0.05, -1.04, SB, 0.22)
cushion(W, 1.85, 0.05, -1.04, '#f29eb6', 0.22)
rug2(W, 0.0, -1.02, 3.3, 1.24, '#3c80a6', '#fffaf0', YE)
W.paving(-4.8, 4.8, -2.5, -0.15, 'paving', '#efe6d6')
pt(W, -2.85, -0.58, 0.20, 0.30, BL, fl='#ffe28a')
pt(W, 2.85, -0.58, 0.20, 0.30, TE, fl='#f29eb6')
shr(W, -3.55, -1.55, 0.42, fl='#f29eb6')
shr(W, 3.55, -1.55, 0.42, fl='#fff4dc')
W.tree(-4.2, -3.9, 0.96)
W.tree(4.4, -4.1, 0.98)

# Connector b <-> c (zone-local +6 = world +6)
street_connector(6.0)
bike(W, 5.2, 0.02, -1.22, s=0.92, col=CO, yaw=-12)


# ═════ c · Phòng Nhím cạnh nhà sách (Trang 4)
W.zone('c')
RW_C, RD_C, RH_C = 5.2, 2.75, 2.34
RZ_C = -0.35
ZB_C = RZ_C - RD_C + 0.04
W.room(0.0, RZ_C, w=RW_C, d=RD_C, h=RH_C,
       wall=('clapboard', '#fff4e4'),
       floor=('deck', '#f2e0c6'),
       roof=('tiles', '#5f96aa'),
       rtype='gable', rh=3.32, side=0.42, beam=CR, ridge='#457688', wain='#e6dcd0')

W.sign('Phòng Nhím', (0.0, 2.24, 0.14), 1.62, 0.30, bg=CO, fg=CR, edge='#a45a4a')

# WIDE window looking out onto the sunny street!
W.window(-0.22, 1.48, ZB_C - 0.01, 1.92, 0.96, shutters='#f2b84c', glow=True, bars=True)
W.curtain(-0.22, 1.48, ZB_C + 0.05, 1.96, 1.04, col='#8bcfec', col2=CR)
W.clock(-1.68, 1.88, ZB_C + 0.02, 0.13, TE)
W.picture(1.18, 1.72, ZB_C + 0.02, 0.44, 0.34, 'star', frame='#c49464')

# Left side: Nhím's cute cozy bed (blocked!)
BX, BZ = -1.78, -2.04
W.box((BX, 0.24, BZ), (1.06, 0.30, 1.24), WO, 'wood')
W.box((BX, 0.42, BZ), (1.00, 0.14, 1.16), '#7ab4ec', 'prop')
W.box((BX, 0.49, BZ + 0.18), (0.98, 0.06, 0.72), '#a8d4f0', 'prop')
W.box((BX, 0.56, BZ - 0.38), (0.64, 0.14, 0.30), PE, 'prop')
W.box((BX, 0.52, BZ - 0.60), (1.10, 0.64, 0.08), '#c49464', 'wood')
W.block(BX, BZ, 0.56, 0.66)
W.clear(BX - 0.60, BX + 0.60, BZ - 0.68, BZ + 0.68)

# Right side: Nhím's study desk (where Cá Heo Nhỏ hides under toy stack!)
TX_C, TZ_C, TH_C = 0.58, -1.68, 0.54
W.table(TX_C, TZ_C, 1.56, 0.64, TH_C, id='bannhim', col='#d8a878', leg='#8e6656')
W.box((TX_C, TH_C + 0.006, TZ_C), (1.30, 0.012, 0.46), '#f29eb6', 'trim')
W.box((TX_C, TH_C + 0.011, TZ_C), (1.20, 0.012, 0.38), '#fff8ee', 'trim')
# Small glowing desk lamp on far left corner of desk
W.add(lathe([(.07, 0), (.04, .03), (.018, .06), (.018, .17)], (TX_C - 0.62, TH_C + 0.014, TZ_C - 0.16)), YE, res=.35)
W.add(lathe([(.12, 0), (.07, .13), (0, .13)], (TX_C - 0.62, TH_C + 0.15, TZ_C - 0.16)), '#7ab4ec', res=.4)
W.add(ell((TX_C - 0.62, TH_C + 0.16, TZ_C - 0.16), .085, .04, .085), '#ffeaa0', 'glow', res=.3)
# Marks for Cá Heo Nhỏ + toys + toy basket on desk
W.mark('sachcaheo_c', TX_C - 0.12, TH_C + 0.017, TZ_C + 0.04)
W.mark('khoigo_c', TX_C - 0.18, TH_C + 0.059, TZ_C + 0.05)
W.mark('vitcon_c', TX_C + 0.02, TH_C + 0.059, TZ_C + 0.02)
W.mark('giocdo_c', TX_C + 0.48, TH_C + 0.017, TZ_C + 0.00)
W.mark('giaynho_c', TX_C - 0.44, TH_C + 0.017, TZ_C + 0.12)

# Right wall shelf & cute crate
W.shelf(2.02, ZB_C + 0.18, 0.84, 1.68, 0.28, 4, col=CO, fill='mix')
W.crate(1.98, -1.26, s=0.40, col='#e0be8e', yaw=-10)
rug2(W, 0.36, -1.04, 3.1, 1.24, '#e87e68', '#fff4dc', '#7ab4ec')
hang(-0.32, 1.98, -1.55, YE, 0.25)

# Outside right side of Zone c (pastel city neighborhood)
W.paving(-4.8, 5.8, -2.5, -0.15, 'paving', '#efe6d6')
pt(W, -3.15, -0.58, 0.20, 0.30, CO, fl='#ffe28a')
pt(W, 3.15, -0.58, 0.20, 0.30, TE, fl='#f29eb6')
shr(W, 4.15, -1.35, 0.45, fl='#fff4dc')
W.fence(3.3, -2.15, 6.0, -2.15, col=CR)
W.lamp(3.55, -1.55, 2.0, '#5c6d86')
W.house(6.4, -5.6, w=3.2, d=2.6, wh=2.2, rh=3.3, wall=('plaster', '#e6f2f6'), roof=('tiles', '#e47e68'), ridge='#b45c50')
W.window(6.4, 1.32, -5.6, 0.78, 0.72, shutters=TE, glow=True)
W.tree(5.4, -3.8, 1.02)
W.tree(-4.5, -4.0, 0.96)


# ═════ Far city silhouette & soft hills (all zones)
W.zone('all', 0)
W.skyline(z=-46, n=24, cols=('#b4c8e2', '#c8d8ec', '#a8bedc', '#dce6f2'), hmin=3.0, hmax=8.5)
forest_dry(W, 0.75, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
