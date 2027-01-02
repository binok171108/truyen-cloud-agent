# Chương 9 · Cơn Bão Ghen Tị.
# a: Bãi cỏ trang trại rổ trứng màu, hàng rào trắng (x -12) · b: Góc gốc cây có Mây Ghen (x 0) · c: Băng ghế gỗ cạnh chuồng gà nhỏ (x 12)
import sys, os, math, random
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))

from worldlib import *
from lite import *
from deco import bale, hen, rosebush

W = World(
    CH_DIR,
    zones=dict(a=-12, b=0, c=12),
    theme='spring',
    seed=909,
    path='dirt',
    theme_over=dict(
        ground=['#8cc05c', '#aad46e', '#7ab052'],
        grass=['#cde67e', '#a4d062', '#78b252', '#528e4e'],
        leaf=['#b86e90', '#e09cb8', '#f6c4d4', '#fdedf2'],
        flowers=dict(pink=1.4, daisy=1.4, butter=1.0, blue=0.8),
    ),
)
track(W)
small(W, 1.0)

CR, BL, TE, CO, YE, BR, PU = '#fffaf0', '#3c80a6', '#458a88', '#e87a64', '#f2b84c', '#a8785c', '#7a5cb8'


def big_tree(x, z, s=1.0):
    """Shady spring gathering tree with spreading trunk and soft cherry-blossom canopy."""
    y = W.h(W.x0 + x, z)
    W.add(
        [cyl((x, y - .1, z), (x + .05 * s, y + 1.38 * s, z), .23 * s, .14 * s, n=14)]
        + [cap((x + .04 * s, y + 1.24 * s, z), (x + dx * s, y + 1.98 * s, z + dz * s), .10 * s, .05 * s)
           for dx, dz in ((-.95, .10), (.95, .04), (.06, -.46), (-.42, .34), (.52, .30))],
        lambda P, n: mix('#7c5e58', '#ba967c', ss(n[:, 0] * -.5 + n[:, 2] * .5, -.3, .8)),
        'wood', res=.48,
    )
    for dx, dy, dz, q in ((-1.05, 2.08, .05, .95), (1.02, 2.10, .0, .94), (0, 2.40, -.12, 1.12), (-.45, 2.22, .30, .82), (.52, 2.26, .30, .82)):
        qs = q * s * .92
        W.trees.append((W.x0 + x + dx * s, y + dy * s - 2.15 * qs, z + dz * s, qs))
    for k in range(10):
        a = k * (2 * math.pi / 10)
        W.add(box((x + math.cos(a) * .48 * s, y + .08, z + math.sin(a) * .44 * s),
                  .13 * s, .085, .075 * s, .02, (0, -math.degrees(a), 0)),
              ['#ece2d2', '#dce2de'][k % 2], 'stone', res=.3)
    W.block(x, z, .48 * s)
    W.clear(x - .64 * s, x + .64 * s, z - .58 * s, z + .58 * s)


def chicken_coop(x, z):
    """Cute miniature wooden chicken coop raised on short posts with slatted ramp, nest box, and glowing lantern."""
    # Main coop box on short legs
    legs = [box((x + sx * 0.86, 0.16, z + sz * 0.56), 0.055, 0.16, 0.055, 0.01) for sx in (-1, 1) for sz in (-1, 1)]
    W.add(legs, '#8e6656', 'wood', res=.3)
    # Coop cabin walls & gable roof
    W.box((x, 0.86, z), (1.92, 1.12, 1.28), '#fdf4e2', 'architecture', 'clapboard', r=.02)
    W.box((x, 0.32, z), (1.98, 0.08, 1.34), '#b88a5e', 'wood', r=.015)
    # Slate-blue pitched gable roof (cool palette anchor!)
    for s in (-1, 1):
        W.box((x + s * 0.58, 1.60, z), (1.36, 0.09, 1.56), '#3c80a6', 'roof', 'tiles', rot=(0, 0, -s * 24), r=.015)
    W.box((x, 1.88, z), (0.14, 0.10, 1.60), '#2d6686', 'trim', r=.01)
    # Triangle gable end fill facing camera
    W.add(extr([(-0.96, 0), (0.96, 0), (0, 0.44)], 0.08, (x, 1.41, z + 0.60)), '#fdf4e2', 'architecture', res=.3)
    # Arched dark-plum doorway & built-in storybook window on front wall
    W.box((x - 0.36, 0.72, z + 0.65), (0.50, 0.68, 0.06), '#4c3e48', 'trim', r=.02)
    W.box((x - 0.36, 0.72, z + 0.635), (0.62, 0.76, 0.03), '#458a88', 'trim', r=.02)
    W.window(x + 0.44, 0.96, z + 0.64, 0.48, 0.40, glow=True, frame='#458a88')
    # Warm glowing eaves lantern so dusk (s5) feels cozy
    W.add(ell((x - 0.80, 1.24, z + 0.74), 0.08, 0.10, 0.08), '#ffe694', 'glow', res=.28)
    W.add(cyl((x - 0.80, 1.33, z + 0.74), (x - 0.80, 1.38, z + 0.74), 0.06, 0.02), '#416f88', res=.25)
    # Side nest box with straw & tiny painted eggs peeking out
    W.box((x + 1.12, 0.62, z + 0.12), (0.40, 0.42, 0.68), '#c89668', 'wood', r=.015)
    W.box((x + 1.14, 0.86, z + 0.12), (0.48, 0.06, 0.76), '#3c80a6', 'roof', rot=(0, 0, -14), r=.01)
    # Slatted wooden chicken ramp down to the front grass
    W.box((x - 0.36, 0.18, z + 0.88), (0.34, 0.04, 0.62), '#c49464', 'wood', rot=(26, 0, 0), r=.01)
    for k in range(4):
        W.box((x - 0.36, 0.08 + k * 0.075, z + 1.07 - k * 0.14), (0.30, 0.025, 0.03), '#8e6656', 'wood', rot=(26, 0, 0), r=.005)
    # Mini picket chicken pen rail on right side
    W.fence(x + 0.92, z + 0.72, x + 1.95, z + 0.72, 'picket', CR)
    W.fence(x + 1.95, z + 0.72, x + 1.95, z - 0.52, 'picket', CR)
    W.block(x + 0.12, z + 0.08, 1.18, 0.86)
    W.clear(x - 1.15, x + 2.1, z - 0.85, z + 1.35)


def straw_mat(x, z, r=0.32):
    """Flat golden straw pad under egg baskets so baskets sit grounded."""
    W.add([ell((x, 0.015, z), r, 0.018, r * 0.86)],
          lambda P, n: mix('#cfb270', '#ead89c', ss(nz3(P * 18, 1, 7), -.4, .5)),
          'prop', bake=False, res=.3)
    W.clear(x - r * 1.15, x + r * 1.15, z - r, z + r)


def milk_can(x, z, s=1.0):
    """Cute farm galvanized milk can for cool slate-blue accent."""
    y = W._floor(x, z)
    W.add(lathe(curve([(0, 0), (.11 * s, 0), (.12 * s, .24 * s), (.075 * s, .34 * s), (.075 * s, .42 * s), (.095 * s, .44 * s), (0, .44 * s)], 2), (x, y, z)),
          '#8aa8be', 'prop', res=.35)
    W.add([ring((x, y + .28 * s, z), .12 * s, .012 * s, axis='y', n=14)], '#5c7c96', 'prop', res=.25)
    W.block(x, z, .14 * s)


# ═════ a · Bãi cỏ trang trại rổ trứng màu, hàng rào trắng (Trang 1, x -12)
W.zone('a')
# White picket fences framing the sunny farm lawn
W.fence(-5.4, -2.85, -1.35, -2.85, 'picket', CR)
W.fence(1.35, -2.85, 5.4, -2.85, 'picket', CR)
W.fence(-4.2, -2.85, -4.2, -1.15, 'picket', CR)
W.fence(4.3, -2.85, 4.3, -1.15, 'picket', CR)
# Cute white wooden entry posts flanking the open garden gap
for sx in (-1.35, 1.35):
    W.box((sx, 0.56, -2.85), (0.14, 1.12, 0.14), CR, 'trim', r=.02)
    W.add([ball((sx, 1.16, -2.85), 0.09)], TE, 'trim', res=.25)

# Na's cozy farmhouse behind the white fence — pale cream siding, slate-blue tile roof
W.house(0.15, -5.85, w=5.8, d=2.8, wh=2.12, rh=3.48, axis='x',
        wall=('clapboard', '#fdf4e2'), roof=('tiles', BL), ridge='#2d6686', base='#e0d8c8')
for wx in (-1.85, 2.15):
    W.window(wx, 1.24, -5.85, 0.80, 0.84, shutters=TE, glow=True)
W.door(0.15, -5.85, 0.92, 1.82, CO)
W.flowerbox(-1.85, 0.78, -5.72, 1.05)
W.flowerbox(2.15, 0.78, -5.72, 1.05)
W.sign('Trang Trại Na', (0.15, 2.18, -5.52), 2.15, 0.34, bg=BL)
W.paving(-1.35, 1.65, -4.45, -2.95, 'paving', '#f2e4ce')

# Low farm egg-sorting table (left-back midground) + decorative woven baskets
W.table(-2.25, -2.18, 1.12, 0.48, 0.44, id='bangio', col='#d2a472')
W.box((-2.25, 0.446, -2.18), (0.84, 0.012, 0.34), BL, 'trim')
wbasket(W, -2.50, -2.18, r=0.14, h=0.15, col='#d8a868', fill='#f4b49e', y=0.452)
wbasket(W, -1.96, -2.18, r=0.13, h=0.14, col='#c49b6c', fill='#8ecae6', y=0.452)

# Hay bales, milk can, barrel, and side baskets (right-back midground)
bale(W, 2.48, -2.22, s=0.52, col='#f0dc9c', strap='#b08858', yaw=12)
bale(W, 3.12, -2.35, s=0.46, col='#ebd28c', strap='#a87e4e', yaw=-18)
milk_can(2.05, -2.35, 0.95)
W.barrel(-3.45, -2.25, r=0.22, h=0.48, col='#b88a5e')
wbasket(W, 3.15, -1.72, r=0.16, h=0.16, col='#c89b68', fill='#f8d878')

# Cute farm hens pecking happily near the fences (well away from actors' run path)
hen(W, -2.95, -2.35, yaw=35, col='#fff6ea', s=1.0)
hen(W, 1.65, -2.35, yaw=-145, col='#f8d4a0', s=0.95)
hen(W, 2.75, -1.75, yaw=-120, col='#fff6ea', s=0.92)

# Foreground lawn flower pots & shrubs framing Zone a
pt(W, -3.45, -0.82, 0.21, 0.30, BL, fl='#ffd85a')
pt(W, 3.55, -0.82, 0.21, 0.30, TE, fl='#f29eb6')
shr(W, -4.55, -1.65, 0.48, fl='#fff0b0')
shr(W, 4.65, -1.60, 0.48, fl='#f8c0d0')
rosebush(W, -2.75, -2.65, s=0.42, cols=('#f0829e',))
rosebush(W, 3.65, -2.55, s=0.42, cols=('#ffd85a',))
W.tree(-4.95, -3.95, 1.02)
W.tree(5.05, -4.05, 0.98)
W.lamp(-3.25, -1.78, 1.78, '#416f88')
W.lamp(3.38, -1.85, 1.78, '#416f88')

# Flat straw pads & marks for baskets and 3 colorful hunt eggs on open lawn
straw_mat(-1.68, -1.52, 0.28)
straw_mat(1.88, -1.56, 0.32)
W.mark('giongospot', -1.68, 0.02, -1.52)
W.mark('gionaspot', 1.88, 0.02, -1.56)
W.mark('trung1spot', -1.35, 0.015, -0.78)
W.mark('trung2spot', 0.48, 0.015, -0.76)
W.mark('trung3spot', 1.48, 0.015, -0.70)
W.clear(-2.0, 2.3, -1.8, -0.45)

# ── Transition a <-> b (x ≈ -6)
W.fence(5.4, -2.85, 8.2, -2.85, 'picket', CR)
bale(W, 6.2, -2.35, s=0.48, col='#ebd28c', strap='#a87e4e', yaw=8)
shr(W, 6.8, -1.45, 0.44, fl='#fff0b0')
pt(W, 5.7, -1.25, 0.19, 0.28, BL, fl='#f29eb6')
W.tree(6.5, -4.4, 0.92)
W.tree(7.9, -3.8, 0.80)


# ═════ b · Góc gốc cây có Mây Ghen (Trang 3 & Trang 4, x 0)
W.zone('b')
# Background farm rail fence & pastel blue garden shed (left-back, keeps center sky open!)
W.fence(-5.4, -3.55, 5.4, -3.55, 'rail', '#f0e8da')
W.house(-3.55, -6.1, w=3.2, d=2.5, wh=1.95, rh=3.12, axis='x',
        wall=('clapboard', '#e6f2f6'), roof=('curvedtile', '#e47e68'), ridge='#b45850', base='#dfd6c4')
W.window(-3.55, 1.16, -6.1, 0.72, 0.72, shutters=TE, glow=True)
W.sign('Góc Cây Gió', (-2.42, 1.50, -3.32), 1.52, 0.30, bg=TE, post=True)

# Hero shady spring gathering tree positioned slightly right-back so center sky stays wide
big_tree(0.95, -2.95, s=0.88)

# Soft picnic blanket / mat under the gathering corner (world x = 0 so W.rug pattern renders!)
W.rug(-0.18, -1.35, 3.05, 1.32, BL, '#fff4e0', '#e88a70')

# Garden rocks, stepping stones, flowers, watering pots, low barrel & hay bales
W.rock(-2.45, -2.15, 0.26, '#e2ddd0', 0.62)
W.rock(2.55, -2.28, 0.24, '#dadcd6', 0.60)
bale(W, -2.85, -2.75, s=0.46, col='#f0dc9c', strap='#b08858', yaw=-14)
bale(W, 2.75, -2.85, s=0.48, col='#ebd28c', strap='#a87e4e', yaw=16)
wbasket(W, -2.12, -2.55, r=0.16, h=0.16, col='#d8a868', fill='#f4b49e')
milk_can(2.22, -2.55, 0.90)
hen(W, -2.55, -1.78, yaw=25, col='#fff6ea', s=0.95)
hen(W, 2.68, -1.85, yaw=-140, col='#f6d4a2', s=0.92)

pt(W, -3.35, -0.88, 0.20, 0.30, BL, fl='#ffd85a')
pt(W, 3.35, -0.88, 0.20, 0.30, TE, fl='#f29eb6')
shr(W, -4.35, -1.62, 0.46, fl='#fff0b0')
shr(W, 4.35, -1.58, 0.46, fl='#f8c0d0')
rosebush(W, -1.62, -3.15, s=0.42, cols=('#f0829e',))
rosebush(W, 2.25, -3.22, s=0.40, cols=('#ffd85a',))
W.tree(-4.85, -4.35, 0.98)
W.tree(4.85, -4.15, 0.94)
W.lamp(-3.15, -2.15, 1.82, '#416f88')
W.lamp(3.15, -2.15, 1.82, '#416f88')

# Na's basket spot in Zone b (clear behind right side of rug!)
straw_mat(1.58, -1.58, 0.30)
W.mark('gionaspot_b', 1.58, 0.02, -1.58)
W.clear(-1.9, 1.9, -1.8, -0.5)

# ── Transition b <-> c (x ≈ +6)
W.fence(5.2, -3.25, 7.6, -3.25, 'rail', '#f0e8da')
W.barrel(5.55, -2.35, r=0.22, h=0.48, col='#b88a5e')
pt(W, 6.45, -1.35, 0.19, 0.28, TE, fl='#ffd85a')
shr(W, 6.15, -2.45, 0.46, fl='#fff0b0')
W.tree(5.85, -4.55, 0.92)
W.tree(7.35, -3.95, 0.85)


# ═════ c · Băng ghế gỗ cạnh chuồng gà nhỏ (Trang 2 & Trang 5, x 12)
W.zone('c')
# Background white picket fences framing the coop yard
W.fence(-5.4, -3.25, 5.4, -3.25, 'picket', CR)
# Distant barn gable left-back for silhouette depth
W.house(-3.8, -6.35, w=3.2, d=2.45, wh=1.96, rh=3.12, axis='x',
        wall=('plaster', '#f7f1e6'), roof=('curvedtile', '#e47e68'), ridge='#b45850', base='#dfd6c4')
W.window(-3.8, 1.15, -6.35, 0.72, 0.72, shutters=BL, glow=True)

# Hero 1: Miniature wooden chicken coop + mini pen (right side)
chicken_coop(2.15, -2.55)
W.sign('Chuồng Gà', (2.15, 2.04, -1.82), 1.48, 0.30, bg=TE)
hen(W, 1.68, -1.48, yaw=35, col='#fff6ea', s=0.95)
hen(W, 2.95, -1.62, yaw=-150, col='#f8d29c', s=0.96)
hen(W, 3.35, -2.18, yaw=-110, col='#fff6ea', s=0.90)

# Hero 2: Cozy warm wooden garden bench next to the coop (center)
W.bench(-0.08, -2.02, 1.42, '#c89260', back=True)

# Hero 3: Low farm notebook desk on left for Sổ Thám Tử in Scene 5
SX, SZ, SH = -2.35, -1.92, 0.50
W.table(SX, SZ, 1.10, 0.54, SH, id='banso', col='#c89668')
W.box((SX, SH + 0.006, SZ), (0.80, 0.012, 0.38), PU, 'trim')
W.box((SX, SH + 0.010, SZ), (0.72, 0.012, 0.32), '#ede6fa', 'trim')
W.mark('sothamtu', SX + 0.06, SH + 0.016, SZ + 0.02)
# Cute glowing evening lantern on corner of study table
W.add(lathe([(.065, 0), (.038, .03), (.016, .06), (.016, .16)], (SX - 0.38, SH + 0.01, SZ - 0.14)), '#f2b84c', res=.35)
W.add(lathe([(.115, 0), (.072, .13), (0, .13)], (SX - 0.38, SH + 0.14, SZ - 0.14)), '#f29c8c', res=.4)
W.add(ell((SX - 0.38, SH + 0.15, SZ - 0.14), .08, .04, .08), '#ffe8a8', 'glow', res=.3)

# Basket mat beside bench/coop + lost egg spot for Scene 2 drag
straw_mat(1.12, -1.48, 0.30)
W.mark('gionaspot_c', 1.12, 0.02, -1.48)
W.mark('trungroispot_c', 1.56, 0.015, -0.86)
W.clear(-2.1, 2.0, -1.8, -0.45)

# Supporting farmyard details
bale(W, -1.32, -2.55, s=0.46, col='#f0dc9c', strap='#b08858', yaw=10)
wbasket(W, -1.28, -2.18, r=0.14, h=0.14, col='#d8a868', fill='#8ecae6', y=0.38)
milk_can(-3.18, -2.32, 0.96)
pt(W, -3.45, -0.82, 0.20, 0.30, BL, fl='#ffd85a')
pt(W, 3.85, -0.82, 0.20, 0.30, PU, fl='#f29eb6')
shr(W, -4.45, -1.55, 0.46, fl='#fff0b0')
shr(W, 4.75, -1.50, 0.46, fl='#f8c0d0')
rosebush(W, -3.05, -2.95, s=0.40, cols=('#f0829e',))
rosebush(W, 3.85, -2.92, s=0.40, cols=('#ffd85a',))
W.lamp(-3.08, -1.68, 1.85, '#416f88')
W.lamp(3.55, -1.65, 1.85, '#416f88')

# Tiny distant park playground silhouette (slide & pennant) hinting at ch10 (Công viên 2!)
W.box((5.65, 0.48, -4.8), (0.65, 0.96, 0.65), '#8ecae6', 'distant', r=.02, bake=False)
W.box((6.28, 0.42, -4.8), (0.95, 0.08, 0.42), '#e88a70', 'distant', rot=(0, 0, -28), r=.01, bake=False)
W.add([cap((5.05, 0, -4.6), (5.05, 1.75, -4.6), 0.03)], '#a8745a', 'wood', res=.25)
W.add(extr([(0, 0), (0.50, 0.10), (0, 0.22)], 0.015, (5.07, 1.48, -4.6)), '#f2b84c', res=.3)

W.tree(-4.85, -4.25, 1.00)
W.tree(5.45, -5.65, 1.05)

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
