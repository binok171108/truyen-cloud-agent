# Chương 17 · Lời Mời Rủ Rê Nguy Hiểm (Vụ án Thuyền Giấy).
# a: Bờ Hồ sao ước có cầu gỗ thấp, thuyền giấy màu, ghế đá (x -12)
# b: Bờ hồ nước sâu có lan can gỗ, biển báo xanh đỏ, ghế đá (x 0)
# c: Bàn Ba dưới tán dừa gấp ba thuyền giấy mới lúc hoàng hôn (x 12)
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
    theme='tropic',
    seed=117,
    path='dirt',
    theme_over=dict(
        ground=['#98be86', '#b2ce98', '#86ae76'],
        grass=['#cce09c', '#a8cc84', '#86b478', '#68966c'],
        leaf=['#589480', '#78ac82', '#9ec68c', '#c8dc9e'],
        far=['#82b48c', '#a4c89c'],
        flowers=dict(pink=0.9, butter=0.9, blue=0.5, daisy=1.0),
        waterCol=['#669eb0', '#8ab8c6', '#52869a', '#d8eae8'],
    ),
)
track(W)
small(W, 1.0)

CR = '#fffaf0'
BL = '#3c80a6'
TE = '#458a88'
CO = '#e8604c'
PE = '#f0826c'
YE = '#ffc84a'
BR = '#c49464'
BR_DK = '#8e6656'
ST = '#e6dcc8'
ST_DK = '#94a9bc'

# Continuous murky blue-green lake ("Hồ sao ước") spanning behind Zone a and Zone b,
# ending cleanly in a sandy cove before Zone c. Run lane z in [0.3, 1.0] stays 100% dry & clear!
W.zone('all', 0)
W.water(-21.5, 5.2, -13.5, -3.6, y=-0.16, shore=1.3)
# Soft shoreline invisible navigation blocker kept behind the shore bank so walkers never cross water
for bx in np.arange(-19.0, 5.0, 2.0):
    W.block(float(bx), -3.25, 1.05, 0.35)


def stone_bench(x, z, w=1.28, yaw=0):
    """Low pale-stone park bench (ghế đá) matching t1.l2 & t4.l4."""
    y = W._floor(x, z)
    W.add([
        box((0, 0.41, 0), w / 2, 0.042, 0.21, 0.018),
        box((0, 0.67, -0.18), w / 2, 0.14, 0.032, 0.016, (-8, 0, 0)),
    ], ST, 'stone', at=(x, y, z), yaw=yaw, res=.35)
    W.add([
        box((s * (w / 2 - 0.18), 0.19, 0), 0.09, 0.19, 0.17, 0.014) for s in (-1, 1)
    ] + [
        box((s * (w / 2 - 0.18), 0.54, -0.18), 0.05, 0.15, 0.04, 0.010) for s in (-1, 1)
    ], ST_DK, 'stone', at=(x, y, z), yaw=yaw, res=.32)
    W.clear(x - w / 2 - 0.08, x + w / 2 + 0.08, z - 0.28, z + 0.28)
    W.block(x, z, w / 2 + 0.02, 0.24, yaw)


def lake_rail(x0, x1, z=-2.12, h=0.66):
    """Warm wooden lakeside safety railing with airy horizontal rails so the murky water stays visible."""
    n = max(2, int(round((x1 - x0) / 1.15)) + 1)
    xs = np.linspace(x0, x1, n)
    for x in xs:
        fx = float(x)
        y = W._floor(fx, z)
        W.box((fx, y + h / 2, z), (0.09, h, 0.09), BR, 'wood', r=.012)
        W.box((fx, y + h + 0.02, z), (0.12, 0.045, 0.12), BR_DK, 'wood', r=.01)
    for ry in (0.30, 0.56):
        W.box(((x0 + x1) / 2, ry, z), (x1 - x0, 0.065, 0.055), BR, 'wood', r=.008)
    # Block the railing span cleanly so nobody walks through it toward the water
    W.block((x0 + x1) / 2, z, (x1 - x0) / 2, 0.10)
    W.clear(x0 - 0.1, x1 + 0.1, z - 0.14, z + 0.14)


def lotus(x, z, y=-0.145, s=1.0, flower=True):
    """Floating lily pad with optional soft pink lotus blossom on calm lake edges."""
    W.add([ell((x, y, z), 0.26 * s, 0.014, 0.23 * s)], '#5aa864', 'foliage', res=.24, bake=False)
    if flower:
        for k in range(6):
            a = k * (math.pi / 3)
            W.add([ell((x + math.cos(a) * 0.065 * s, y + 0.042 * s, z + math.sin(a) * 0.065 * s),
                       0.045 * s, 0.036 * s, 0.026 * s, (12, -math.degrees(a), 0))],
                  '#f29eb6' if k % 2 else '#fcd4dc', 'prop', res=.18, bake=False)
        W.ball((x, y + 0.048 * s, z), 0.028 * s, YE, res=.16, bake=False)


def shore_rock(x, z, r=0.28, y=None):
    """Rounded pale river boulder framing the lakeside bank."""
    gy = W.h(W.x0 + x, z) if y is None else y
    W.add([ell((x, gy + r * 0.42, z), r * 1.15, r * 0.56, r * 0.88, (0, 18, 0))],
          lambda P, n: mix('#a6b4bc', '#e6dcc8', ss(n[:, 1], -0.2, 0.85)), 'stone', res=.28)
    W.clear(x - r, x + r, z - r * 0.8, z + r * 0.8)


def rope_post(x, z, h=0.58):
    """Short wooden mooring bollard with coiled cream rope."""
    y = W._floor(x, z)
    W.cyl((x, y - 0.1, z), 0.075, h + 0.1, BR_DK, prof='wood', res=.26)
    W.add([ring((x, y + h - 0.16 + k * 0.032, z), 0.088, 0.016, n=12) for k in range(2)], '#e0be8e', 'prop', res=.22, bake=False)


def gazebo(x, z, s=1.0):
    """Cute distant lakeside wooden pavilion on the far bank for depth."""
    y = W.h(W.x0 + x, z)
    W.box((x, y + 0.18 * s, z), (2.4 * s, 0.36 * s, 2.0 * s), ST, 'stone')
    for dx in (-1.0, 1.0):
        for dz in (-0.8, 0.8):
            W.cyl((x + dx * s, y + 0.34 * s, z + dz * s), 0.065 * s, 1.65 * s, BR, prof='wood')
    W.add([cyl((x, y + 1.98 * s, z), (x, y + 2.75 * s, z), 1.62 * s, 0.06 * s, n=6)], '#e47e68', 'roof', res=.35)
    W.ball((x, y + 2.80 * s, z), 0.10 * s, YE, res=.22)


def life_post(x, z, yaw=0):
    """Red-and-cream safety lifebuoy ring mounted on a wooden shore post."""
    y = W._floor(x, z)
    W.box((x, y + 0.56, z), (0.09, 1.12, 0.09), BR, 'wood', r=.012)
    W.box((x, y + 1.13, z), (0.12, 0.05, 0.12), BR_DK, 'wood', r=.01)
    lifering(W, x, y + 0.72, z + 0.09, r=0.22, c=CO, yaw=yaw)
    W.block(x, z, 0.14, 0.14)
    W.clear(x - 0.16, x + 0.16, z - 0.16, z + 0.16)


# ═════ a · Bờ Hồ sao ước thả thuyền giấy (Trang 1 & Trang 2)
W.zone('a')
# Low wooden dock jutting straight out over the murky blue-green lake
W.pier(-1.25, 1.05, -4.05, -1.85, y=0.06, col='#f0d8b8', posts=True)
# Subtle wooden deck edge trim boards & bollards on pier corners
rope_post(-1.12, -3.88, h=0.46)
rope_post(0.92, -3.88, h=0.46)
rope_post(-1.12, -2.02, h=0.44)
rope_post(0.92, -2.02, h=0.44)

# Pier side safety signs & lifebuoy
W.sign('Hồ Sao Ước', (-3.28, 1.16, -2.18), 1.34, 0.30, bg=BL, fg=CR, edge=BR, post=True)
W.mark('bienbao_a', -1.96, 0.0, -2.02)
W.block(-1.96, -2.02, 0.24, 0.14)
W.clear(-2.22, -1.70, -2.18, -1.86)
life_post(1.96, -2.14)

# Stone bench on right grassy bank where Ba Cốm keeps watch
stone_bench(3.25, -1.76, w=1.28)
W.mark('gheda_a', 3.25, 0.45, -1.76)

# Floating colorful paper boat marks right beside/off the low dock (water y = -0.16)
W.mark('boat_a1', 1.62, -0.155, -4.20)   # Bắp's coral-red boat (drifts out in t1.l4)
W.mark('boat_a2', -1.78, -0.155, -3.32)  # Cốm's yellow boat
W.mark('boat_a3', -0.05, -0.155, -4.55)  # Tí's sky-blue boat

# Shore nature: boulders, reeds, lily pads, tropical shrubs, coconut palms
shore_rock(-2.85, -2.75, 0.28)
shore_rock(2.35, -2.65, 0.30)
shore_rock(4.05, -2.72, 0.26)
reeds(W, -2.65, -2.85, n=8, h=0.72, y=-0.04)
reeds(W, 2.48, -2.78, n=8, h=0.68, y=-0.04)
reeds(W, -4.35, -2.72, n=9, h=0.76, y=-0.04)
lotus(-2.85, -3.65, s=1.05, flower=True)
lotus(2.95, -3.72, s=0.95, flower=True)
lotus(-3.65, -4.55, s=0.90, flower=False)

# Framing coconut palms & garden flowers (kept off z in [0.3, 1.0])
palm(W, -4.25, -1.65, s=0.98)
palm(W, 4.45, -1.95, s=0.94)
pt(W, -3.45, -0.68, 0.20, 0.30, CO, fl=YE)
pt(W, 3.88, -0.68, 0.20, 0.30, BL, fl='#f29eb6')
shr(W, -4.85, -1.15, 0.48, fl='#f29eb6')
shr(W, 4.95, -1.25, 0.46, fl=YE)
W.lamp(-3.85, -0.95, 1.88, '#4a7c9c')
W.lamp(4.15, -0.95, 1.88, '#4a7c9c')
# Far-shore scenery across the lake for rich 4-layer depth
palm(W, -3.8, -14.8, s=1.18)
palm(W, 1.2, -15.2, s=1.10)
palm(W, 4.6, -14.6, s=1.06)
gazebo(-1.2, -15.8, s=0.95)
reeds(W, -0.5, -13.9, n=10, h=0.78, y=-0.04)
reeds(W, 2.8, -13.9, n=9, h=0.72, y=-0.04)
buoy(W, -2.55, -7.85, y=-0.16, s=0.85, c0=CO, c1=CR)

# Connector a -> b (around zone-local x = +5.5..+6.5, keeping path clear!)
lake_rail(4.95, 7.65, z=-2.18, h=0.66)
shr(W, 5.85, -1.35, 0.44, fl='#fff0b0')
shore_rock(6.25, -2.75, 0.28)
reeds(W, 6.45, -2.88, n=8, h=0.72, y=-0.04)
palm(W, 6.45, -14.9, s=1.14)


# ═════ b · Biển báo nước sâu & lan can gỗ (Trang 3 & Trang 4)
W.zone('b')
# Long warm wooden lakeside railing separating the grassy lawn from the deep murky lake
lake_rail(-3.85, 2.05, z=-2.12, h=0.66)
W.sign('Nước Sâu', (-1.85, 1.18, -2.02), 1.12, 0.30, bg=BL, fg=CR, edge=CO, post=True)
W.mark('bienbao_b', -0.62, 0.0, -1.96)
W.block(-0.62, -1.96, 0.24, 0.14)
W.clear(-0.88, -0.36, -2.10, -1.82)
life_post(1.88, -2.02)

# Stone bench on right lawn (Tí runs here in t4.l4 to call Ba Cốm)
stone_bench(3.15, -1.72, w=1.28)
W.mark('gheda_b', 3.15, 0.45, -1.72)

# Far drifting boat mark out in the middle of the deep lake
W.mark('boat_b1', -0.55, -0.155, -4.45)
buoy(W, 1.85, -5.85, y=-0.16, s=0.88, c0=CO, c1=CR)

# Foreground / lakeside richness
shore_rock(-2.85, -2.68, 0.28)
shore_rock(0.65, -2.74, 0.26)
shore_rock(2.62, -2.68, 0.30)
reeds(W, -2.65, -2.85, n=8, h=0.72, y=-0.04)
reeds(W, 0.85, -2.86, n=7, h=0.68, y=-0.04)
reeds(W, 2.85, -2.88, n=8, h=0.70, y=-0.04)
lotus(-1.95, -3.75, s=1.0, flower=True)
lotus(2.25, -3.65, s=0.98, flower=True)
lotus(3.45, -4.35, s=0.88, flower=False)

palm(W, -4.35, -1.78, s=0.96)
palm(W, 4.35, -2.12, s=0.92)
pt(W, -3.55, -0.68, 0.20, 0.30, TE, fl=YE)
pt(W, 3.85, -0.68, 0.20, 0.30, CO, fl='#fffaf0')
shr(W, -4.75, -1.25, 0.48, fl=YE)
shr(W, 4.85, -1.35, 0.46, fl='#f29eb6')
W.lamp(-3.65, -0.92, 1.85, '#4a7c9c')
W.lamp(4.05, -0.92, 1.85, '#4a7c9c')

# Far bank trees & wooden fence silhouette across the lake
palm(W, -2.6, -15.0, s=1.16)
palm(W, 2.2, -15.4, s=1.12)
W.bench(-0.8, -14.8, 1.25, BR, back=True)
reeds(W, -1.5, -13.9, n=9, h=0.76, y=-0.04)

# Connector b -> c (sandy lake cove ends behind bamboo & palms around world x = +5.5..+7.5)
bam(W, 5.65, -2.55, s=0.92, n=5)
shr(W, 6.65, -1.48, 0.48, fl='#f29eb6')
W.fence(5.2, -3.65, 8.2, -3.65)
shore_rock(5.15, -2.42, 0.26)
palm(W, 7.15, -3.15, s=1.02)


# ═════ c · Bàn Ba dưới tán dừa gấp thuyền giấy mới (Trang 5, hoàng hôn dusk)
W.zone('c')
# Low wooden folding table under lush drooping coconut palm shade
TX, TZ, TW, TD, TH = -0.25, -1.92, 1.92, 0.86, 0.50
W.table(TX, TZ, TW, TD, TH, id='banba', col=BR, leg=BR_DK)
W.box((TX, TH + 0.006, TZ), (1.56, 0.012, 0.62), PE, 'trim')
W.box((TX, TH + 0.010, TZ), (1.46, 0.012, 0.52), '#fff4dc', 'trim')

# Start (front-left) & goal (rear-right) slots separated clearly so drag rings never overlap
W.mark('boatstart1', TX - 0.56, TH + 0.016, TZ + 0.28)
W.mark('boatstart2', TX - 0.02, TH + 0.016, TZ + 0.28)
W.mark('boatstart3', TX + 0.52, TH + 0.016, TZ + 0.28)
W.mark('boatspot1', TX - 0.56, TH + 0.016, TZ - 0.22)
W.mark('boatspot2', TX - 0.02, TH + 0.016, TZ - 0.22)
W.mark('boatspot3', TX + 0.52, TH + 0.016, TZ - 0.22)
W.mark('giaygapspot', TX - 0.82, TH + 0.016, TZ + 0.02)

# Cozy woven grass picnic mat right in front of the table (grass cleared cleanly!)
W.rug(TX, -1.04, 2.38, 0.90, '#e2be8c', CR, '#5a9cb4', y=0.018)
W.clear(TX - 1.32, TX + 1.32, -1.58, -0.50)

# Right side Detective Notebook desk (Sổ Thám Tử, trangbay, dauan)
SX, SZ, SH = 2.15, -1.86, 0.52
W.table(SX, SZ, 0.90, 0.52, SH, id='bansot', col=BR, leg=BR_DK)
W.box((SX, SH + 0.006, SZ), (0.68, 0.012, 0.36), '#7a5cb8', 'trim')
W.box((SX, SH + 0.010, SZ), (0.60, 0.012, 0.30), '#ede6fa', 'trim')
W.mark('sothamtu', SX, SH + 0.016, SZ + 0.02)

# Lush drooping coconut palms framing the dusk folding table (open center sky!)
palm(W, -3.05, -2.65, s=1.08)
palm(W, -1.55, -3.85, s=1.15)
palm(W, 2.28, -3.62, s=1.10)
palm(W, 3.85, -2.22, s=1.00)

# Warm golden string lights suspended behind the folding table between two timber posts
for px in (-2.42, 1.58):
    y = W._floor(px, -3.28)
    W.box((px, y + 1.38, -3.28), (0.10, 2.76, 0.10), BR_DK, 'wood', r=.012)
    W.block(px, -3.28, 0.10, 0.10)
    W.clear(px - 0.18, px + 0.18, -3.46, -3.10)
bulbline(W, (-2.42, 2.62, -3.28), (1.58, 2.62, -3.28), n=9, sag=0.22,
         cols=('#ff8c78', '#ffe07a', '#8cd8e8', '#a8e08c'))
W.bunting((-2.42, 2.38, -3.28), (1.58, 2.38, -3.28), n=8, sag=0.18,
          cols=('#f0826c', '#ffc84a', '#7ab4ec', '#94cc62'))

# Cozy yard details: woven basket, low stool, wooden garden fence, shrubs, lamps, distant Đảo Khởi Đầu sign
wbasket(W, -2.22, -2.18, r=0.20, h=0.24, col='#d8a868', fill='#ffc84a')
stool(W, -2.72, -1.48, c='#4a88a6', h=0.34, leg=BR_DK)
W.fence(-4.6, -3.72, -2.6, -3.72)
W.fence(2.6, -3.72, 5.4, -3.72)
bam(W, -4.35, -2.72, s=0.92, n=5)
pt(W, -3.65, -0.78, 0.20, 0.30, CO, fl=YE)
pt(W, 3.55, -0.78, 0.20, 0.30, BL, fl='#f29eb6')
shr(W, -4.35, -1.48, 0.48, fl='#fff0b0')
shr(W, 4.38, -1.48, 0.48, fl='#f8c0d0')
W.lamp(-3.65, -1.28, 1.85, '#4a7c9c')
W.lamp(3.45, -1.28, 1.85, '#4a7c9c')

# Distant lakeside lantern & pennant post marking the direction toward Đảo Khởi Đầu (t5.l7)
W.add([cap((5.2, 0, -4.2), (5.2, 1.85, -4.2), 0.035)], BR_DK, 'wood', res=.25)
W.add(extr([(0, 0), (0.56, 0.10), (0, 0.24)], 0.015, (5.22, 1.54, -4.2)), CO, res=.3)
W.lantern(5.2, 1.32, -4.2, r=0.14, col=YE)
# Cozy pastel park cottage tucked behind the palms & fence in Zone c (adds dusk glow + baked lightmap richness)
W.house(-2.6, -7.2, w=3.4, d=2.6, wh=2.05, rh=3.2, axis='x',
        wall=('plaster', '#f7f1e6'), roof=('curvedtile', '#e48870'), ridge='#94526c')
W.window(-2.6, 1.15, -5.88, 0.85, 0.72, shutters=TE, glow=True)
W.door(-3.6, -5.88, 0.72, 1.65, BL)
W.house(3.8, -7.6, w=3.2, d=2.5, wh=1.95, rh=3.05, axis='x',
        wall=('plaster', '#e6f2f4'), roof=('tiles', '#5a9cb4'), ridge='#3c80a6')
W.window(3.8, 1.12, -6.34, 0.82, 0.68, shutters=PE, glow=True)
W.tree(-5.2, -5.2, 1.04)
W.tree(6.2, -5.0, 1.04)

# Global background forest (skips lake automatically!) + gentle teal-aqua tropical mountains
W.zone('all', 0)
# Charming distant lakeside boathouse across the lake behind Zone a/b
W.house(-5.8, -17.8, w=3.6, d=2.6, wh=2.1, rh=3.3, axis='x',
        wall=('plaster', '#fff4dc'), roof=('tiles', '#5a9cb4'), ridge='#3c80a6')
W.window(-5.8, 1.18, -16.48, 0.90, 0.72, shutters=CO, glow=True)
W.house(2.8, -17.6, w=3.4, d=2.5, wh=2.0, rh=3.15, axis='x',
        wall=('plaster', '#d2ecdf'), roof=('curvedtile', '#e48870'), ridge='#94526c')
W.window(2.8, 1.12, -16.34, 0.85, 0.68, shutters=BL, glow=True)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
