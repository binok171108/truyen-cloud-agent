# Chương 19 · Khi Bé Bị Điểm Kém (Vụ án Bài Kiểm Tra).
# a: Sườn núi chiều mát, cỏ xanh, tảng đá lớn có khe giấu bài kiểm tra (x -12)
# b: Chiếu gỗ soi bài cùng Kính Lúp, giá bảng bài kiểm tra Toán lớn (x 0)
# c: Hiên nhà Tí có giàn hoa giấy dịu dàng & bàn nhỏ đặt Sổ Thám Tử (x 12)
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
    theme='alpine',
    seed=119,
    path='stones',
    theme_over=dict(
        ground=['#98be86', '#b2ce98', '#86ae76'],
        grass=['#cce09c', '#a8cc84', '#86b478', '#68986c'],
        leaf=['#528e78', '#74a882', '#9ac28e', '#c2d8a0'],
        far=['#82b08a', '#a4c898'],
        mount=['#96b4dc', '#bed4ee', '#f4f8fc'],
        flowers=dict(blue=1.2, daisy=1.4, lavender=1.1, butter=0.7),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR = '#fffaf0'
CR_W = '#fff2dc'
BL = '#3c80a6'
TE = '#458a88'
CO = '#e8604c'
PE = '#f0826c'
YE = '#ffc84a'
BR = '#c49464'
BR_DK = '#8e6656'
ST = '#e6dcc8'
ST_HI = '#f3ece0'
ST_DK = '#94a9bc'
PU = '#7a5cb8'


def mossy_boulder(x, z):
    """Big iconic alpine hillside boulder with natural mossy crown and flat companion base stone."""
    y = W.h(W.x0 + x, z)
    rock_col = lambda P, n: mix(
        mix('#a4b2be', '#e2dcd0', ss(n[:, 1] + nz3(P, 2.2) * .28, -.45, .65)),
        '#90b872',
        ss(n[:, 1] - np.abs(n[:, 0]) * .35, .74, .94) * .50,
    )
    W.clay([
        (ell((0.0, 0.56, 0.0), 0.78, 0.60, 0.54, (0, 8, -5)), rock_col),
        (ell((-0.44, 0.36, 0.08), 0.44, 0.40, 0.38, (6, -18, 10)), rock_col),
        (ell((0.46, 0.30, -0.06), 0.42, 0.34, 0.36, (-4, 22, -12)), rock_col),
    ], at=(x, y, z), yaw=0, voxel=.055, tris=760, clay_amp=.035, prof='stone', seed=19)
    # small companion stones & flat mossy ledge beside where the paper peeks out
    for dx, dz, rr, sy in ((-0.86, 0.22, 0.20, 0.55), (0.84, 0.18, 0.18, 0.52), (-0.52, 0.46, 0.12, 0.45), (0.34, 0.52, 0.15, 0.32)):
        W.add([ell((x + dx, y + rr * sy * 0.42, z + dz), rr * 1.15, rr * sy, rr * 0.90)],
              lambda P, n: mix('#aebac4', ST_HI, ss(n[:, 1], -.3, .8)), 'stone', res=.28)
    W.block(x, z, 0.88, 0.54)
    W.clear(x - 1.35, x + 1.25, z - 0.72, z + 1.05)


def pine_cluster(pts):
    """Lightweight distant/side alpine pines."""
    for x, z, s in pts:
        W.tree(x, z, s, 'pine')


def wood_easel_paper(cx, cz):
    """Oversized readable 3D Math Test Paper standing on a wooden easel (legs strictly BEHIND board)."""
    gy = W._floor(cx, cz)
    # A-frame wooden easel legs strictly behind the paper backing board so nothing pierces the text!
    W.add([
        cap((cx - 0.52, gy, cz - 0.10), (cx - 0.46, gy + 1.42, cz - 0.08), 0.032),
        cap((cx + 0.52, gy, cz - 0.10), (cx + 0.46, gy + 1.42, cz - 0.08), 0.032),
        cap((cx, gy, cz - 0.56), (cx, gy + 1.34, cz - 0.10), 0.030),
        box((cx, gy + 0.34, cz - 0.02), 0.72, 0.032, 0.055, 0.008),
    ], BR_DK, 'wood', res=.3)
    # Big crisp cream backing board (test paper sheet)
    W.box((cx, gy + 0.88, cz - 0.02), (1.42, 1.04, 0.045), '#d8b68c', 'wood', r=.012)
    W.box((cx, gy + 0.88, cz + 0.012), (1.34, 0.96, 0.016), CR, 'trim', r=.006)
    # Subtle blue ruled margin line down the middle dividing addition (left) and subtraction (right)
    W.box((cx - 0.02, gy + 0.78, cz + 0.024), (0.012, 0.64, 0.006), '#a8c8e4', 'trim')
    # Header sign card (no tofu glyphs!)
    W.sign('TOÁN · 3 ĐIỂM', (cx, gy + 1.22, cz + 0.026), 1.16, 0.21, bg='#fff4ec', fg='#c8483c', edge='#e8a89a')
    # Left column: addition (ALL CORRECT!) with bold green clay checkmarks clearly in front
    for i, eq in enumerate(('4 + 3 = 7', '5 + 2 = 7')):
        cy = gy + 0.92 - i * 0.24
        W.sign(eq, (cx - 0.38, cy, cz + 0.026), 0.46, 0.16, bg='#eaf6ec', fg='#287850', edge='#7cc092')
        W.add([
            cap((cx - 0.12, cy + 0.00, cz + 0.042), (cx - 0.098, cy - 0.026, cz + 0.042), 0.012),
            cap((cx - 0.098, cy - 0.026, cz + 0.042), (cx - 0.064, cy + 0.028, cz + 0.042), 0.012),
        ], '#3ca064', 'prop', res=.24, bake=False)
    # Right column: subtraction with borrowing (ALL WRONG -> tapped by child!)
    for i, eq in enumerate(('12 − 5 = 8', '14 − 6 = 9', '13 − 8 = 6')):
        cy = gy + 0.96 - i * 0.21
        W.sign(eq, (cx + 0.28, cy, cz + 0.026), 0.50, 0.16, bg='#fff2ec', fg='#c2463a', edge='#e8a092')
    # Mark exact world positions at the RIGHT corner of each wrong equation card for vong_soi
    W.mark('loi1', cx + 0.58, gy + 0.96, cz + 0.046)
    W.mark('loi2', cx + 0.58, gy + 0.75, cz + 0.046)
    W.mark('loi3', cx + 0.58, gy + 0.54, cz + 0.046)
    W.block(cx, cz - 0.05, 0.74, 0.24)


def bougainvillea_trellis(cx, z_front=-1.04, z_back=-2.85, w=4.72, h=2.24):
    """Charming wooden porch pergola draped in lush soft magenta-pink bougainvillea clusters."""
    gy = 0.06
    for sx in (-1, 1):
        px = cx + sx * (w / 2)
        W.box((px, gy + 0.14, z_front), (0.20, 0.28, 0.20), ST, 'stone', r=.015)
        W.box((px, gy + h / 2, z_front), (0.12, h, 0.12), BR, 'wood', r=.012)
        W.block(px, z_front, 0.15, 0.15)
        W.box((px, gy + h, (z_front + z_back) / 2), (0.10, 0.12, abs(z_front - z_back) + 0.12), BR_DK, 'wood', r=.01)
    W.box((cx, gy + h + 0.05, z_front), (w + 0.52, 0.11, 0.14), BR_DK, 'wood', r=.012)
    for k in range(7):
        sx = cx - w / 2 + 0.15 + k * ((w - 0.30) / 6)
        W.box((sx, gy + h + 0.08, (z_front + z_back) / 2), (0.06, 0.07, abs(z_front - z_back) + 0.22), BR, 'wood', r=.008)
    for fz in (z_front + 0.08, (z_front + z_back) / 2 + 0.22, (z_front + z_back) / 2 - 0.36):
        W.box((cx, gy + h + 0.11, fz), (w + 0.42, 0.055, 0.06), BR, 'wood', r=.006)
    # Lush overlapping foliage & bougainvillea blossoms leaving a clean window for the "Nhà Tí" sign
    leaf_ell = []
    pink_a, pink_b, blush = [], [], []
    rng = random.Random(1919)
    for sx in (-1, 1):
        px = cx + sx * (w / 2)
        for k in range(13):
            t = k / 12.0
            ly = gy + 0.48 + t * (h - 0.36)
            lx = px + rng.uniform(-0.16, 0.16)
            lz = z_front + rng.uniform(0.04, 0.16)
            leaf_ell.append(ell((lx, ly, lz), rng.uniform(0.14, 0.19), rng.uniform(0.10, 0.15), rng.uniform(0.11, 0.16)))
            if k >= 2:
                for m in range(2):
                    tgt = (pink_a, pink_b, blush)[(k + m) % 3]
                    tgt.append((lx + rng.uniform(-0.10, 0.10), ly + rng.uniform(-0.08, 0.08), lz + rng.uniform(0.04, 0.09)))
    for k in range(34):
        lx = cx - w / 2 - 0.18 + k * ((w + 0.36) / 33.0)
        # Keep the center-front trellis sign area ("Nhà Tí" at x=-0.16) completely clear!
        if abs(lx - (cx - 0.16)) < 0.72:
            continue
        ly = gy + h + 0.10 + rng.uniform(-0.10, 0.18)
        lz = z_front + rng.uniform(-0.30, 0.20)
        leaf_ell.append(ell((lx, ly, lz), rng.uniform(0.16, 0.22), rng.uniform(0.11, 0.16), rng.uniform(0.12, 0.18)))
        for m in range(3):
            tgt = (pink_a, pink_b, blush)[(k + m) % 3]
            tgt.append((lx + rng.uniform(-0.15, 0.15), ly + rng.uniform(-0.12, 0.10), lz + rng.uniform(0.04, 0.14)))
    W.add(leaf_ell, lambda P, n: mix('#4c9464', '#92c478', ss(n[:, 1], -.3, .8)), 'foliage', res=.18, bake=False)
    dots(W, pink_a, 0.068, '#e87aa4')
    dots(W, pink_b, 0.064, '#f29eb6')
    dots(W, blush, 0.058, '#f8cad8')


# ═════ a · Sườn núi chiều mát, cỏ xanh, tảng đá lớn (Trang 1 & 2)
W.zone('a')
# Gentle mossy alpine slope mounds behind the boulder for layered depth (softened saturation)
W.add([
    ell((-2.8, -0.35, -5.8), 4.6, 1.35, 3.0),
    ell((2.6, -0.42, -6.2), 4.8, 1.48, 3.2),
    ell((-0.2, -0.32, -7.8), 5.6, 1.65, 3.4),
], lambda P, n: mix('#80ae72', '#a8cc86', ss(n[:, 1], -.2, .85)), 'terrain', res=.26, bake=False)

mossy_boulder(-0.20, -2.35)

# Clear flat patch right in front of boulder so grass never hides the peeking paper or actors
W.clear(-2.0, 1.8, -1.85, -0.45)

# Peeking test paper spot (right at the boulder's front-right base) & Tí's destination spot
W.mark('paper_hide', 0.16, 0.06, -1.66)
W.mark('paper_ti', -0.62, 0.36, -1.04)
W.mark('cap_ti', -1.68, 0.01, -1.58)

# Rustic wooden hilltop bench & trail signpost ("Ngọn Núi" framed nicely inside Zone A)
W.bench(-2.55, -2.35, 1.28, BR, back=True)
W.clear(-3.3, -1.8, -2.75, -1.95)
W.sign('Ngọn Núi', (1.62, 1.44, -2.84), 1.18, 0.30, bg=TE, fg=CR, edge=BR_DK, post=True)

# Cozy wooden lookout railing flanking behind the hillside
W.fence(-5.0, -3.55, -1.6, -3.55, kind='rail', col=BR)
W.fence(1.5, -3.55, 4.9, -3.55, kind='rail', col=BR)

# Small decorative stone cairn & trail lamp on sides
for k, (rr, hh) in enumerate(((0.22, 0.12), (0.16, 0.10), (0.10, 0.08))):
    W.add([ell((2.68, 0.06 + k * 0.10, -2.02), rr, hh * 0.65, rr * 0.9)],
          [ST, ST_HI, ST_DK][k], 'stone', res=.25, bake=False)
W.lamp(-3.28, -1.48, 1.82, '#4c667c')

# Flowering alpine shrubs & pots framing the clearing (outside run lane z in [0.3, 1.0])
shr(W, -3.95, -1.55, 0.48, fl='#a98ad6')
shr(W, -2.92, -3.05, 0.46, fl='#fffaf0')
shr(W, 2.95, -1.48, 0.48, fl='#7ab4ec')
shr(W, 3.85, -2.15, 0.50, fl='#f29eb6')
shr(W, 1.28, -2.95, 0.42, fl='#ffc84a')
W.rock(-3.85, -2.78, 0.32, ST)
W.rock(3.38, -2.85, 0.30, ST_HI)

# Framing alpine pines & round trees (keeping center golden sky open!)
pine_cluster([(-4.15, -3.65, 1.08), (-2.35, -4.95, 0.94), (3.55, -3.95, 1.12), (4.65, -3.15, 0.92)])
W.tree(-4.85, -2.95, 0.92, 'round')
W.tree(2.45, -5.25, 0.96, 'round')

# ═════ Connector a ↔ b (x = -7.5 to -4.5, run lane clear!)
W.zone('all', 0)
W.fence(-7.6, -2.55, -4.6, -2.55, kind='rail', col=BR)
shr(W, -6.45, -1.68, 0.46, fl='#fffaf0')
shr(W, -5.25, -1.92, 0.42, fl='#a98ad6')
W.rock(-6.85, -2.15, 0.28, ST)
W.rock(-5.65, -2.85, 0.34, ST_HI)
W.lamp(-6.05, -1.85, 1.78, '#4c667c')
pine_cluster([(-6.85, -4.25, 1.06), (-5.25, -4.65, 0.95)])
W.tree(-6.05, -3.65, 0.96, 'round')


# ═════ b · Chiếu gỗ soi bài cùng Kính Lúp (Trang 3)
W.zone('b')
# Large warm slatted bamboo/wooden mat (chiếu gỗ) raised cleanly to y=0.045
W.deck(-1.82, 1.82, -2.48, -0.78, 0.045)
W.clear(-2.05, 2.05, -2.70, -0.58)
# Mat base border + alternating warm slats
W.box((0.0, 0.022, -1.63), (3.64, 0.045, 1.72), TE, 'trim', r=.008)
for k in range(11):
    sz = -2.40 + k * 0.154
    W.box((0.0, 0.040, sz), (3.46, 0.016, 0.138), '#e6c294' if k % 2 == 0 else '#dab282', 'wood', r=.004)
# Woven accent runners on edges of mat
W.box((-1.62, 0.045, -1.63), (0.14, 0.012, 1.54), PE, 'trim', r=.004)
W.box((1.62, 0.045, -1.63), (0.14, 0.012, 1.54), PE, 'trim', r=.004)

# Low wooden mat table (`banmat`) centered nicely + marks for desk props
W.table(0.0, -1.86, 1.48, 0.58, 0.34, col=BR, leg=BR_DK, id='banmat')
W.box((0.0, 0.392, -1.86), (1.06, 0.010, 0.42), CR_W, 'trim', r=.004)
W.mark('hopbutspot', -0.56, 0.398, -1.84)
W.mark('bandospot', 0.54, 0.398, -1.84)

# Oversized readable Math Test Paper easel right behind the low desk
wood_easel_paper(0.0, -2.14)

# Timber trellis arch behind the mat (bright day sky shows right above and through!)
for sx in (-2.28, 2.28):
    W.box((sx, 1.08, -2.92), (0.11, 2.16, 0.11), BR, 'wood', r=.01)
    W.block(sx, -2.92, 0.14, 0.14)
W.box((0.0, 2.16, -2.92), (4.86, 0.10, 0.12), BR_DK, 'wood', r=.01)
W.box((0.0, 2.28, -2.92), (4.98, 0.06, 0.08), BR, 'wood', r=.008)
b_leaves, b_fl = [], []
rng_b = random.Random(1903)
for k in range(18):
    lx = -2.25 + k * (4.50 / 17.0)
    b_leaves.append((lx, 2.24 + rng_b.uniform(-0.08, 0.12), -2.92 + rng_b.uniform(-0.08, 0.08)))
    if k % 2 == 0:
        b_fl.append((lx + rng_b.uniform(-0.08, 0.08), 2.26 + rng_b.uniform(-0.04, 0.12), -2.80))
W.add([ell(p, 0.16, 0.11, 0.13) for p in b_leaves],
      lambda P, n: mix('#529468', '#92c478', ss(n[:, 1], -.3, .8)), 'foliage', res=.18, bake=False)
dots(W, b_fl, 0.060, '#7ab4ec')

# Signboard, low cushions/stools, potted flowers & framing alpine backdrop
W.sign('Chiếu Soi Bài', (-2.48, 1.48, -2.14), 1.36, 0.30, bg=TE, fg=CR, edge=BR_DK, post=True)
stool(W, -2.18, -1.52, '#f0826c', h=0.28)
stool(W, 2.18, -1.52, '#4a88a6', h=0.28)
pt(W, -3.15, -1.15, 0.18, 0.28, '#d98a5c', fl='#ffc84a')
pt(W, 3.15, -1.15, 0.18, 0.28, '#d98a5c', fl='#f29eb6')
W.fence(-5.0, -3.45, -2.7, -3.45, kind='picket', col='#f4ecde')
W.fence(2.7, -3.45, 5.0, -3.45, kind='picket', col='#f4ecde')
shr(W, -3.88, -1.85, 0.48, fl='#fffaf0')
shr(W, 3.92, -1.78, 0.46, fl='#a98ad6')
W.lamp(2.95, -2.15, 1.82, '#4c667c')
pine_cluster([(-4.35, -4.15, 1.04), (4.45, -4.25, 1.06)])
W.tree(-3.35, -4.75, 0.96, 'round')
W.tree(3.45, -4.85, 0.94, 'round')

# ═════ Connector b ↔ c (x = 4.5 to 7.5, run lane clear!)
W.zone('all', 0)
W.fence(4.6, -2.35, 7.6, -2.35, kind='picket', col='#f4ecde')
shr(W, 5.45, -1.62, 0.44, fl='#f29eb6')
shr(W, 6.65, -1.72, 0.48, fl='#ffc84a')
W.rock(5.95, -2.10, 0.24, ST_HI)
W.lamp(6.05, -1.78, 1.78, '#4c667c')
W.tree(5.45, -3.85, 0.98, 'round')
pine_cluster([(6.95, -4.35, 1.02)])


# ═════ c · Hiên nhà Tí có giàn hoa giấy (Trang 4 & 5)
W.zone('c')
# Raised cozy wooden porch deck in front of Tí's house
W.deck(-2.58, 2.58, -2.85, -0.82, 0.06)
W.clear(-2.85, 2.85, -3.00, -0.58)
# Tí's warm cream plaster house with soft terracotta curved-tile gable roof
W.house(0.0, -2.85, w=5.4, d=2.6, wh=2.40, rh=3.68, axis='x',
        wall=('plaster', '#fcf8f0'), roof=('curvedtile', '#eb967e'), ridge='#ba6c62', base=ST_HI)
# Front porch deck planks + step apron facing camera
W.box((0.0, 0.03, -1.84), (5.16, 0.06, 2.02), '#e6c69c', 'wood', tex='deck', r=.006)
W.box((0.0, 0.02, -0.78), (1.36, 0.04, 0.16), ST_HI, 'stone', r=.006)
# Warm front door & glowing dusk windows (bright #ffeaa0 windows keep dusk cheerful!)
W.door(-0.16, -2.85, 0.92, 1.88, BL, glow=True, y=0.06)
W.window(-1.72, 1.38, -2.85, 0.96, 0.88, shutters=TE, glow=True)
W.window(1.52, 1.38, -2.85, 0.96, 0.88, shutters=TE, glow=True)
W.flowerbox(-1.72, 0.86, -2.74, 1.02)
W.flowerbox(1.52, 0.86, -2.74, 1.02)
# Welcome mat right in front of the door
W.box((-0.16, 0.066, -2.38), (0.86, 0.012, 0.42), '#e0a874', 'trim', r=.004)
W.box((-0.16, 0.072, -2.38), (0.76, 0.008, 0.32), '#f6c896', 'trim', r=.004)

# Gorgeous wooden bougainvillea trellis (`giàn hoa giấy`) over the front porch
bougainvillea_trellis(0.0, z_front=-1.04, z_back=-2.85, w=4.72, h=2.24)
# Crisp Vietnamese house nameplate mounted directly on the front trellis beam (100% unobstructed!)
W.sign('Nhà Tí', (-0.16, 2.34, -0.92), 1.18, 0.30, bg=TE, fg=CR, edge=BR_DK)
# Hanging warm porch lantern (`lampL`)
hang(-0.98, 1.94, -1.78, YE, 0.28)

# Small wooden shoe rack on left porch wall
W.box((-1.72, 0.24, -2.56), (0.72, 0.36, 0.28), BR, 'wood', r=.01)
W.box((-1.72, 0.44, -2.56), (0.76, 0.04, 0.32), CR_W, 'trim', r=.008)
W.block(-1.72, -2.56, 0.40, 0.18)

# Small detective study desk on right side of porch holding Sổ Thám Tử (Scene 5)
W.table(1.66, -1.62, 0.94, 0.50, 0.48, col=BR, leg=BR_DK, id='banso')
W.box((1.66, 0.546, -1.62), (0.72, 0.010, 0.38), PU, 'trim', r=.004)
W.box((1.66, 0.550, -1.62), (0.64, 0.008, 0.30), '#ede6fa', 'trim', r=.004)
W.mark('sothamtu', 1.66, 0.556, -1.60)

# Exterior yard dressing: terracotta bougainvillea pots, mailbox, white picket fences, distant pennant for Bông's island
pt(W, -2.98, -1.00, 0.22, 0.34, '#d98a5c', fl='#e87aa4')
pt(W, 3.04, -1.00, 0.22, 0.34, '#d98a5c', fl='#f29eb6')
# Cute blue mailbox at garden edge
W.box((-3.72, 0.54, -1.42), (0.08, 1.08, 0.08), BR_DK, 'wood')
W.box((-3.72, 1.08, -1.42), (0.28, 0.22, 0.36), BL, 'prop', r=.03)
W.box((-3.72, 1.20, -1.42), (0.26, 0.05, 0.38), CR, 'trim', r=.01)
W.block(-3.72, -1.42, 0.22, 0.22)
W.lamp(-3.26, -1.72, 1.82, '#4c667c')
W.fence(-5.6, -2.05, -3.1, -2.05, kind='picket', col='#f4ecde')
W.fence(3.1, -2.05, 6.2, -2.05, kind='picket', col='#f4ecde')
shr(W, -4.45, -1.38, 0.46, fl='#fffaf0')
shr(W, 4.15, -1.38, 0.48, fl='#f29eb6')
W.tree(-4.85, -3.85, 1.04, 'round')
W.tree(5.25, -3.95, 1.02, 'round')
# Distant festive pennant marker representing "Đảo Trò Chơi nhà Bông" (t5.l7)
W.add([cap((5.85, 0, -4.25), (5.85, 1.85, -4.25), 0.035)], BR_DK, 'wood', res=.25)
W.add(extr([(0, 0), (0.58, 0.12), (0, 0.26)], 0.016, (5.88, 1.56, -4.25)), CO, res=.3)

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
