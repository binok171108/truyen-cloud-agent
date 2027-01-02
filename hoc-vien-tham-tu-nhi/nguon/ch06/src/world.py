# Chương 6 · Chiếc Bút Mất Tích.
# a: Lớp học mở mái ngói xanh, bàn vẽ, hộp bút màu (x -12)
# b: Bảng treo tranh vẽ dở, ghế đá treo áo khoác & chấm mực xanh (x 0)
# c: Sân sau lớp học, băng ghế xin lỗi (x 12)
import sys, os, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))

from worldlib import *
from lite import *

W = World(
    CH_DIR,
    zones=dict(a=-12, b=0, c=12),
    theme='meadow',
    seed=106,
    path='tiles',
    theme_over=dict(
        ground=['#90ba6c', '#a8cc78', '#80a860'],
        grass=['#c0da80', '#96c26c', '#6ea65e', '#4f8c58'],
        leaf=['#4f906c', '#6ea868', '#98c47a', '#c2dc9a'],
        flowers=dict(pink=1.0, daisy=1.2, butter=1.2, blue=1.0, lavender=0.7),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR, BL, TE, CO, YE, BR, ST = '#fffaf0', '#3c80a6', '#4a9488', '#e8826c', '#f2b84c', '#a8785c', '#e8e2d4'


def stone_bench(x, z, w=1.55, back=True):
    """Pale warm stone schoolyard bench with seat top at y=0.455."""
    y = W._floor(x, z)
    W.add(
        [box((0, .42, 0), w / 2, .035, .21, .014)]
        + ([box((0, .74, -.19), w / 2, .16, .030, .014, (-6, 0, 0))] if back else []),
        ST, 'stone', at=(x, y, z),
    )
    W.add(
        [box((s * (w / 2 - .18), .20, 0), .09, .20, .17, .012) for s in (-1, 1)]
        + ([box((s * (w / 2 - .18), .58, -.19), .05, .17, .04, .01) for s in (-1, 1)] if back else []),
        '#c8c2b4', 'stone', at=(x, y, z),
    )
    W.clear(x - w / 2 - .08, x + w / 2 + .08, z - .30, z + .30)
    W.block(x, z, w / 2, .24)


def crayon_jar(x, y, z):
    """Small colorful cup filled with colored pencils/crayons on the drawing table."""
    W.add(lathe([(.044, 0), (.048, .095), (.042, .095), (.038, .012), (0, .012)], (x, y, z)), '#fff4dc', res=.35)
    cols = ['#e8604c', '#f2b84c', '#4a98dc', '#5ca478', '#a98ad6']
    for k, c in enumerate(cols):
        ang = k * 1.25
        dx, dz = math.cos(ang) * .018, math.sin(ang) * .018
        W.add([cap((x + dx * .5, y + .035, z + dz * .5), (x + dx * 1.3, y + .148 + (k % 2) * .018, z + dz * 1.3), .009, .006)], c, res=.25)


def coat_rack(x, z, h=1.24):
    """Cute wooden peg post for hanging a jacket neatly inside the classroom corner."""
    y = W._floor(x, z)
    W.add([cyl((x, y, z), (x, y + .05, z), .16, .14, n=12),
           cap((x, y + .04, z), (x, y + h, z), .036, .032),
           cap((x, y + h - .14, z), (x, y + h - .06, z + .12), .016, .012)],
          '#b8885e', 'wood', res=.35)
    W.add([ball((x, y + h - .05, z + .13), .024)], '#f2b84c', res=.3)
    W.block(x, z, .16, .16)
    W.clear(x - .22, x + .22, z - .22, z + .22)


def big_tree(x, z, s=1.0):
    """Shady schoolyard tree with spreading branches & soft leaf canopies."""
    y = W.h(W.x0 + x, z)
    W.add(
        [cyl((x, y - .1, z), (x + .05 * s, y + 1.35 * s, z), .20 * s, .13 * s, n=12)]
        + [cap((x + .04 * s, y + 1.22 * s, z), (x + dx * s, y + 1.92 * s, z + dz * s), .09 * s, .045 * s)
           for dx, dz in ((-.88, .12), (.88, .06), (.05, -.42), (-.40, .34), (.46, .28))],
        lambda P, n: mix('#846a62', '#bc9a80', ss(n[:, 0] * -.5 + n[:, 2] * .5, -.3, .8)),
        'wood', res=.45,
    )
    for dx, dy, dz, q in ((-1.00, 2.02, .05, .92), (.98, 2.04, 0, .92), (0, 2.36, -.10, 1.08), (-.42, 2.18, .28, .80), (.48, 2.22, .28, .80)):
        qs = q * s * .92
        W.trees.append((W.x0 + x + dx * s, y + dy * s - 2.15 * qs, z + dz * s, qs))
    W.block(x, z, .36 * s)
    W.clear(x - .52 * s, x + .52 * s, z - .50 * s, z + .50 * s)


# ═════ a · Lớp học mở mái ngói xanh, bàn vẽ, hộp bút màu (Trang 1 & Trang 2)
W.zone('a')
RX, RZ, RW, RD, RH = -0.10, -0.55, 5.20, 2.60, 2.18
ZB = RZ - RD + 0.04
W.room(RX, RZ, w=RW, d=RD, h=RH,
       wall=('clapboard', '#eef4ef'),
       floor=('deck', '#f8f0e2'),
       roof=('tiles', '#4f8fa8'),
       ridge='#3c7288',
       rtype='gable', rh=3.06, side=0.44, beam=CR)

# Back wall neatly spaced, zero overlap
W.door(-1.82, ZB - 0.02, 0.78, 1.80, BL)
W.window(-0.18, 1.38, ZB - 0.02, 1.18, 0.84, shutters=BL, glow=True)
W.picture(-1.05, 1.48, ZB, 0.38, 0.30, 'star')
W.picture(0.92, 1.42, ZB, 0.42, 0.34, 'flower')
W.clock(0.92, 1.88, ZB, 0.12, CO)
W.wallshelf(0.92, 1.06, ZB, 0.62, 'jars')
W.shelf(1.94, -2.90, 0.80, 1.62, 0.30, 4, fill='books', col='#c49464')
W.sign('Lớp Học Nhí', (-0.10, 2.36, -0.08), 2.10, 0.34, bg=BL, fg=CR, edge='#2d607c')

# Low drawing table (left-center inside classroom)
TX, TZ, TH = -0.86, -1.78, 0.50
W.table(TX, TZ, 1.54, 0.66, TH, id='banve', col='#d8ac78')
W.box((TX, TH + 0.006, TZ), (1.16, 0.012, 0.46), '#6aa8a0', 'trim')
W.box((TX, TH + 0.010, TZ), (1.06, 0.012, 0.38), '#fdf6e6', 'trim')
crayon_jar(TX - 0.58, TH + 0.014, TZ - 0.16)
W.mark('cap_a', TX - 0.40, TH + 0.014, TZ + 0.04)
W.mark('hopbut_a', TX + 0.18, TH + 0.014, TZ + 0.04)
W.mark('sachve_a', TX + 0.54, TH + 0.014, TZ - 0.08)

# Stone bench at sunny right side of Zone A (Nhím sat drawing here!)
GX_A, GZ_A = 1.24, -1.82
stone_bench(GX_A, GZ_A, 1.38, back=True)
W.mark('tranhve_a', GX_A - 0.08, 0.506, GZ_A + 0.04)

# Coat rack in classroom right corner holding hanging jacket (clue for t1.c2!)
coat_rack(2.14, -2.08, h=1.18)
W.mark('aokhoac_a_spot', 2.14, 0.66, -1.95)

W.rug(-0.10, -1.16, 3.60, 1.18, '#5a9cb4', '#fff4dc', '#e88a70')
hang(-0.86, 1.80, -1.78, YE, 0.25)
hang(1.10, 1.80, -1.78, '#f0a67e', 0.25)

# Outdoor plants & connector toward Zone B
pt(W, -3.22, -0.70, 0.20, 0.30, BL, fl='#ffd85a')
pt(W, 3.12, -0.70, 0.20, 0.30, TE, fl='#f29eb6')
shr(W, -4.15, -1.48, 0.46, fl='#fff0b0')
shr(W, 3.92, -1.42, 0.46, fl='#f8c0d0')
shr(W, 5.10, -1.56, 0.44, fl='#ffd85a')
W.fence(-6.4, -2.05, -3.3, -2.05)
W.fence(3.3, -2.05, 6.2, -2.05)
W.lamp(-3.55, -1.15, 1.82, '#4c6d86')
W.lamp(4.65, -1.85, 1.78, '#4c6d86')
W.tree(-5.2, -3.8, 1.05)
W.tree(5.4, -3.7, 1.02)
W.house(-6.5, -5.8, w=3.2, d=2.5, wh=2.0, rh=3.2, wall=('plaster', '#fff2dc'), roof=('curvedtile', '#e88a70'), ridge='#c05c50')
W.window(-6.5, 1.18, -5.8, 0.72, 0.70, shutters=BL, glow=True)


# ═════ b · Bảng treo tranh vẽ dở, ghế đá & chấm mực xanh (Trang 3 & Trang 4)
W.zone('b')
W.paving(-3.4, 3.6, -4.5, -0.55, 'paving', '#f2e6d4')
# Distant school building wing behind courtyard for visual depth & continuity
W.house(-0.2, -6.4, w=6.8, d=2.8, wh=2.25, rh=3.40, axis='x',
        wall=('plaster', '#fdf4e2'), roof=('tiles', '#4f8fa8'), ridge='#3c7288', base='#dcd4c4')
for wx in (-2.5, -1.1, 1.1, 2.5):
    W.window(wx, 1.32, -6.4, 0.76, 0.86, shutters=BL)
W.door(-0.2, -6.4, 0.90, 1.82, TE)
W.flowerbox(-1.8, 0.82, -6.28, 2.0)
W.flowerbox(1.8, 0.82, -6.28, 2.0)

# Wooden easel/display board (left of bench) holding the unfinished blue star drawing!
EX, EZ = -1.62, -2.26
W.add([cap((EX + s * 0.62, 0, EZ), (EX + s * 0.62, 1.72, EZ), 0.042) for s in (-1, 1)], '#a8785c', 'wood', res=.32)
W.box((EX, 1.18, EZ), (1.46, 0.96, 0.08), '#4a88a6', 'wood')
W.box((EX, 1.18, EZ + 0.042), (1.32, 0.82, 0.02), '#f2e2c6', 'trim')
# small pinned side notes flanking the big star drawing spot
W.box((EX - 0.48, 1.24, EZ + 0.056), (0.20, 0.24, 0.01), '#b8dcf0', 'trim')
W.box((EX + 0.48, 1.14, EZ + 0.056), (0.20, 0.22, 0.01), '#f8d2b2', 'trim')
W.sign('Góc Vẽ Tranh', (EX, 1.86, EZ + 0.04), 1.48, 0.28, bg=YE, fg='#4c3a30', edge='#b88636')
W.block(EX, EZ, 0.76, 0.16)
W.clear(EX - 0.85, EX + 0.85, EZ - 0.25, EZ + 0.25)
W.mark('tranh_b_spot', EX, 1.18, EZ + 0.068)

# Center pale stone bench (seat top at y = 0.455)
GX_B, GZ_B = 0.25, -2.12
stone_bench(GX_B, GZ_B, 1.66, back=True)
# Free wooden peg bar rising just behind right side of bench so Nhím's jacket hangs prominently
W.add([cap((GX_B + 0.60, 0.44, GZ_B - 0.19), (GX_B + 0.60, 1.08, GZ_B - 0.19), 0.028),
       cap((GX_B + 0.60, 1.04, GZ_B - 0.19), (GX_B + 0.60, 1.04, GZ_B - 0.04), 0.022)], '#a8785c', 'wood', res=.3)
W.mark('aokhoac_spot', GX_B + 0.60, 0.56, GZ_B - 0.04)
W.mark('butsao_pocket', GX_B + 0.684, 0.752, GZ_B + 0.018)
W.mark('chammuc_spot', GX_B + 0.684, 0.722, GZ_B + 0.032)
# Tidy target spots on left side of stone bench + backpack spot next to bench
W.mark('cap_b_spot', -0.92, 0.015, -2.16)
W.mark('sach_ok', -0.34, 0.460, -2.06)
W.mark('vo_ok', 0.14, 0.460, -2.06)

# Small wooden garden stool on left-front edge (messy sketchbook starts here!)
SX_L, SZ_L, SH_L = -0.96, -1.78, 0.34
W.add([cyl((SX_L, 0.01, SZ_L), (SX_L, SH_L - 0.04, SZ_L), 0.055, 0.055, n=10),
       cyl((SX_L, SH_L - 0.04, SZ_L), (SX_L, SH_L, SZ_L), 0.19, 0.19, n=14)], '#c89868', 'wood', res=.35)
W.block(SX_L, SZ_L, 0.22, 0.22)
W.clear(SX_L - 0.26, SX_L + 0.26, SZ_L - 0.26, SZ_L + 0.26)
W.mark('sach_mess', SX_L, SH_L + 0.002, SZ_L)

# Planter box on the right (`bồn cây` mentioned in t3.l3!) — notebook starts on its front ledge!
BX, BZ = 1.98, -2.12
W.box((BX, 0.18, BZ), (1.02, 0.36, 0.56), '#d29e70', 'wood')
W.box((BX, 0.38, BZ), (1.08, 0.06, 0.62), '#e8e0d0', 'stone')
W.box((BX, 0.34, BZ), (0.90, 0.08, 0.44), '#80644e', 'dirt')
for fx, fz, fc in ((-0.26, -0.06, '#f29eb6'), (0.04, 0.02, '#ffd85a'), (0.30, -0.04, '#8ac4ee'), (-0.08, 0.10, '#fff0d0')):
    W.add([ell((BX + fx, 0.47, BZ + fz), 0.16, 0.11, 0.14)], '#5da05a', 'foliage', res=.28)
    W.ball((BX + fx, 0.58, BZ + fz), 0.055, fc, res=.24)
W.block(BX, BZ, 0.56, 0.34)
W.clear(BX - 0.62, BX + 0.62, BZ - 0.40, BZ + 0.40)
W.mark('vo_mess', BX - 0.32, 0.412, BZ + 0.22)

# Shady trees & perimeter framing (keeping sky open above school roof & center board clear!)
big_tree(-3.35, -3.15, s=0.80)
big_tree(3.45, -3.05, s=0.78)
pt(W, -3.18, -0.78, 0.20, 0.30, BL, fl='#ffd85a')
pt(W, 3.25, -0.78, 0.20, 0.30, CO, fl='#fff4dc')
shr(W, -4.45, -1.48, 0.46, fl='#fff0b0')
shr(W, 4.45, -1.48, 0.46, fl='#f8c0d0')
shr(W, 5.65, -1.62, 0.44, fl='#ffd85a')
W.fence(-6.1, -2.05, -3.3, -2.05)
W.fence(3.3, -2.05, 6.2, -2.05)
W.lamp(-3.20, -2.30, 1.82, '#4c6d86')
W.lamp(3.22, -2.30, 1.82, '#4c6d86')


# ═════ c · Sân sau lớp học, băng ghế xin lỗi (Trang 5)
W.zone('c')
# Distinct shed-roof backyard veranda (warm cream wall, blue tiles, bunting flags!)
RX3, RZ3, RW3, RD3, RH3 = -0.10, -0.72, 5.10, 2.50, 2.18
ZB3 = RZ3 - RD3 + 0.04
W.room(RX3, RZ3, w=RW3, d=RD3, h=RH3,
       wall=('plaster', '#fcf2e2'),
       floor=('paving', '#f2e4d0'),
       roof=('tiles', '#4f8fa8'),
       rtype='shed', side=0.38, beam=CR)

W.window(-1.25, 1.38, ZB3 - 0.02, 1.02, 0.82, shutters=BL, glow=True)
W.window(1.12, 1.38, ZB3 - 0.02, 1.02, 0.82, shutters=TE, glow=True)
W.picture(-0.08, 1.48, ZB3, 0.48, 0.36, 'hill')
W.clock(-0.08, 1.92, ZB3, 0.12, TE)
W.wallshelf(-2.08, 1.18, ZB3, 0.56, 'plants')
W.wallshelf(1.94, 1.18, ZB3, 0.56, 'books')
W.bunting((-2.52, 2.10, -0.72), (2.32, 2.10, -0.72), n=10, sag=0.18,
          cols=('#f0826c', '#f2c858', '#6eb4e0', '#82c086', '#f29eb6'))
W.sign('Sân Sau Lớp', (-0.10, 2.44, -0.22), 2.04, 0.32, bg=YE, fg='#4c3a30', edge='#b88636')

# Apology bench on left side of veranda
W.bench(-1.02, -2.02, 1.42, '#d8a674', back=True)
W.box((-1.02, 0.49, -2.02), (1.16, 0.04, 0.34), '#5a9cb4', 'trim')

# Wooden writing & tidy table on right side (pencil box + star pen + Sổ Thám Tử!)
SX3, SZ3, SH3 = 1.08, -1.78, 0.52
W.table(SX3, SZ3, 1.56, 0.66, SH3, id='ban_c', col='#d2a270')
W.box((SX3, SH3 + 0.006, SZ3), (1.18, 0.012, 0.46), '#4f8fa8', 'trim')
W.box((SX3, SH3 + 0.010, SZ3), (1.08, 0.012, 0.38), '#fff4dc', 'trim')
W.mark('hopbut_c_spot', SX3 - 0.38, SH3 + 0.014, SZ3 + 0.02)
W.mark('butsao_c_spot', SX3 - 0.02, SH3 + 0.014, SZ3 + 0.12)
W.mark('sothamtu', SX3 + 0.40, SH3 + 0.014, SZ3 - 0.02)

# Warm glowing desk lamp on back-right edge of study table
W.add(lathe([(.065, 0), (.038, .03), (.016, .06), (.016, .16)], (SX3 + 0.64, SH3 + 0.014, SZ3 - 0.18)), '#f2b84c', res=.35)
W.add(lathe([(.12, 0), (.075, .13), (0, .13)], (SX3 + 0.64, SH3 + 0.15, SZ3 - 0.18)), '#f09c86', res=.35)
W.add(ell((SX3 + 0.64, SH3 + 0.16, SZ3 - 0.18), .08, .035, .08), '#ffeaa0', 'glow', res=.3)

W.rug(-0.08, -1.18, 3.60, 1.12, '#4f8fa8', '#fff4dc', '#e8826c')
hang(-1.02, 1.82, -1.96, YE, 0.25)
hang(1.08, 1.82, -1.78, '#f2c868', 0.25)

# Outdoor backyard garden & distant Nhà Én pennant post (target for flying page!)
pt(W, -3.15, -0.70, 0.20, 0.30, BL, fl='#ffd85a')
pt(W, 3.12, -0.70, 0.20, 0.30, TE, fl='#f29eb6')
shr(W, -4.15, -1.42, 0.46, fl='#fff0b0')
shr(W, 4.18, -1.36, 0.46, fl='#f8c0d0')
W.fence(-5.8, -2.05, -3.2, -2.05)
W.fence(3.2, -2.05, 6.2, -2.05)
# Pennant post toward Nhà Én
W.add([cap((5.2, 0, -4.3), (5.2, 1.78, -4.3), 0.032)], '#a8745a', 'wood', res=.25)
W.add(extr([(0, 0), (0.54, 0.10), (0, 0.24)], 0.016, (5.22, 1.50, -4.3)), '#e8826c', res=.3)
W.tree(-4.8, -3.7, 1.04)
W.tree(6.2, -4.6, 1.05)
W.lamp(3.55, -1.72, 1.78, '#4c6d86')

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
