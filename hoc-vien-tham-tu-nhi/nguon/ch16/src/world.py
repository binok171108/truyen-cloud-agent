# Chương 16 · Khói Bốc Lên Từ Bếp.
# a: Quán mì Bác Tanaka mái ngói cong, rèm vải xanh (x -12)
# b: Vỉa hè rộng có ghế đá và cây xanh bên ngoài (x 0)
# c: Góc vỉa hè an toàn có trụ nước cứu hỏa xa & bàn Sổ Thám Tử (x 12)
import sys, os, math

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))

from worldlib import *
from lite import *
from kitchen import tilewall, potrail, jars, bowl
from deco import stonelamp

W = World(
    CH_DIR,
    zones=dict(a=-12, b=0, c=12),
    theme='olive',
    seed=116,
    path='cobble',
    theme_over=dict(
        ground=['#a2b668', '#bfd07c', '#8ca45a'],
        grass=['#ccd67e', '#a4bc62', '#7ca054', '#58844c'],
        leaf=['#487e64', '#6f9c6c', '#9ec080', '#cddca4'],
        flowers=dict(lavender=1.1, butter=1.0, daisy=1.0, pink=0.5),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR = '#fffaf0'
BL = '#3c80a6'
BL_LT = '#5294b8'
TE = '#458a88'
CO = '#e06450'
PE = '#f09278'
YE = '#f2b84c'
BR = '#c49464'
BR_DK = '#8e6656'
ST = '#e6dcc8'
ST_DK = '#c6bcac'


def noren(x0, x1, y_top, z, h=0.40, n=5, c0='#3c80a6', c1='#4e92b6'):
    """Traditional blue fabric noren curtains hanging cleanly above doorway/heads."""
    span = (x1 - x0) / n
    gap = 0.045
    yc = y_top - h / 2
    for k in range(n):
        cx = x0 + (k + 0.5) * span
        pw = span - gap
        col = c0 if k % 2 == 0 else c1
        W.box((cx, yc, z), (pw, h, 0.024), col, 'trim', r=0.008)
        # Cream decorative wave stripe near lower hem
        W.box((cx, y_top - h + 0.075, z + 0.015), (pw * 0.72, 0.036, 0.010), '#fff4dc', 'trim', r=0.004)
        # Soft round emblem dot in middle
        W.add([ell((cx, yc + 0.03, z + 0.015), 0.052, 0.052, 0.008)], '#fff4dc', 'trim', res=.24)
        W.add([ell((cx, yc + 0.03, z + 0.020), 0.030, 0.030, 0.006)], col, 'trim', res=.20)
    # Horizontal bamboo mounting rod
    W.add([cap((x0 - 0.14, y_top + 0.01, z), (x1 + 0.14, y_top + 0.01, z), 0.022)], '#c49464', 'wood', res=.3)


def stone_bench(x, z, w=1.64, col=ST, leg=ST_DK):
    """Wide cream park stone bench with chunky rounded legs (solid obstacle)."""
    y = W._floor(x, z)
    W.box((x, y + 0.40, z), (w, 0.09, 0.42), col, 'stone', r=0.022)
    W.box((x, y + 0.45, z - 0.02), (w - 0.06, 0.03, 0.36), '#f3ece0', 'stone', r=0.012)
    for s in (-1, 1):
        W.box((x + s * (w / 2 - 0.24), y + 0.18, z), (0.18, 0.36, 0.34), leg, 'stone', r=0.016)
    W.clear(x - w / 2 - 0.08, x + w / 2 + 0.08, z - 0.30, z + 0.30)
    W.block(x, z, w / 2 + 0.02, 0.23)


def fire_hydrant(x, z, s=1.0):
    """Friendly distant coral-red street fire hydrant with cream valve caps."""
    y = W._floor(x, z)
    W.cyl((x, y, z), 0.20 * s, 0.07 * s, ST_DK, prof='stone', res=.35)
    W.cyl((x, y + 0.07 * s, z), 0.125 * s, 0.44 * s, CO, r2=0.118 * s, prof='prop', res=.45)
    W.add([ell((x, y + 0.52 * s, z), 0.145 * s, 0.11 * s, 0.145 * s)], CO, 'prop', res=.4)
    W.cyl((x, y + 0.61 * s, z), 0.052 * s, 0.06 * s, '#fff4dc', prof='trim', res=.3)
    W.cyl((x, y + 0.10 * s, z), 0.15 * s, 0.05 * s, '#e8826e', prof='trim', res=.35)
    for dx in (-1, 1):
        W.add([cyl((x + dx * 0.11 * s, y + 0.36 * s, z), (x + dx * 0.20 * s, y + 0.36 * s, z), 0.052 * s, 0.052 * s, n=12)], '#fff4dc', 'trim', res=.3)
    W.add([cyl((x, y + 0.34 * s, z + 0.10 * s), (x, y + 0.34 * s, z + 0.20 * s), 0.064 * s, 0.064 * s, n=14)], '#fff4dc', 'trim', res=.3)
    W.clear(x - 0.28 * s, x + 0.28 * s, z - 0.28 * s, z + 0.28 * s)
    W.block(x, z, 0.22 * s, 0.22 * s)


def planter(x, z, w=1.08, fl='#f29eb6'):
    """Low stone sidewalk planter box with lush raised shrubs and blossoms."""
    y = W._floor(x, z)
    W.box((x, y + 0.16, z), (w, 0.32, 0.42), ST, 'stone', r=0.02)
    W.box((x, y + 0.33, z), (w + 0.06, 0.06, 0.48), '#f3ece0', 'stone', r=0.014)
    W.box((x, y + 0.31, z), (w - 0.10, 0.04, 0.30), '#755846', 'prop', r=0.008)
    cols = ('#3f9454', '#64b84a', '#94d054')
    fpts = []
    for k in range(3):
        bx = x - w * 0.28 + k * w * 0.28
        W.add([
            ell((bx, y + 0.44, z), 0.18, 0.16, 0.15),
            ell((bx - 0.09, y + 0.41, z + 0.05), 0.11, 0.11, 0.10),
            ell((bx + 0.09, y + 0.42, z - 0.04), 0.12, 0.11, 0.10),
        ], lambda P, n, c0=cols[0], c1=cols[2]: mix(c0, c1, ss(n[:, 1], -.3, .8)), 'foliage', res=.28, bake=False)
        for dx, dy, dz in ((-0.07, 0.56, 0.06), (0.06, 0.55, 0.08), (0.0, 0.59, -0.02)):
            fpts.append((bx + dx, y + dy, z + dz))
    dots(W, [p for i, p in enumerate(fpts) if i % 2 == 0], 0.042, fl)
    dots(W, [p for i, p in enumerate(fpts) if i % 2 == 1], 0.038, '#ffe08a')
    W.clear(x - w / 2 - 0.06, x + w / 2 + 0.06, z - 0.28, z + 0.28)
    W.block(x, z, w / 2 + 0.03, 0.24)


# ═════ a · Quán mì Bác Tanaka (mái ngói cong, rèm vải xanh)
W.zone('a')
RX, RZ, RW, RD, RH = 0.0, -0.35, 6.2, 2.80, 2.58
ZB = RZ - RD + 0.04
W.room(RX, RZ, w=RW, d=RD, h=RH,
       wall=('plaster', '#fdf6e6'),
       floor=('floortile', '#f2e8d4'),
       roof=('curvedtile', '#4e84a2'),
       rtype='gable', rh=3.36, curve_=0.72, side=0.44,
       beam='#e6d6bc', posts=BR_DK, ridge='#3a647e', wain='#d8b080', oh=0.48)

# Blue noren curtains hanging HIGH along front beam (keeps faces & Sao clearly unobstructed!)
noren(-2.82, -0.82, 2.48, -0.28, h=0.38, n=3, c0=BL, c1=BL_LT)
noren(0.82, 2.82, 2.48, -0.28, h=0.38, n=3, c0=BL, c1=BL_LT)
# Front signboard mounted cleanly on the overhanging fascia center
W.sign('Quán Mì Tanaka', (0.0, 2.46, 0.16), 2.10, 0.30, bg='#3a7094', fg=CR, edge='#e2b886')

# Warm paper lanterns flanking front corners (high & friendly)
W.lantern(-2.82, 1.88, -0.20, r=0.14, col='#e87a64')
W.lantern(2.82, 1.88, -0.20, r=0.14, col='#f2b84c')

# Back wall kitchen splash-back, pot rail, window, clock & shelves
tilewall(W, -1.62, 0.72, ZB + 0.01, 2.25, 1.12, CR, '#cfe6ea', s=0.16)
potrail(W, -2.42, -0.84, 1.54, ZB + 0.02, 'ploh')
W.window(0.28, 1.38, ZB - 0.02, 1.06, 0.80, shutters=BL, glow=True)
W.clock(1.30, 1.82, ZB + 0.01, 0.13, TE)
W.wallshelf(2.12, 1.34, ZB + 0.01, 0.96, 'jars')
W.picture(2.12, 1.78, ZB + 0.01, 0.44, 0.34, 'flower')

# Left side kitchen counter & stove (far from dining table!)
KX, KZ, KH = -1.62, -2.46, 0.62
W.box((KX, KH / 2 + 0.03, KZ), (1.96, KH, 0.56), BR, 'wood', r=0.018)
W.box((KX, KH + 0.05, KZ), (2.02, 0.06, 0.62), '#f3ece0', 'stone', r=0.014)
# Decorative wooden front cabinet slat trim
for dx in (-0.64, -0.22, 0.22, 0.64):
    W.box((KX + dx, 0.34, KZ + 0.29), (0.34, 0.44, 0.02), '#e2b886', 'trim', r=0.006)
W.block(KX, KZ, 1.02, 0.32)
# Soft slate stove top & burner ring (no harsh flames!)
W.box((KX, KH + 0.095, KZ + 0.02), (0.56, 0.03, 0.40), '#5c6d86', 'prop', r=0.010)
W.add([ring((KX, KH + 0.114, KZ + 0.02), 0.135, 0.014, axis='y', n=18)], '#4c4658', 'prop', res=.3)
W.mark('chaospot', KX, KH + 0.12, KZ + 0.02)
# Spice jars & stacked bowls on counter wings
jars(W, KX - 0.80, KH + 0.08, KZ - 0.08, cols=('#f2b84c', '#e87a64', '#8cc26c', '#fff4dc'), r=0.042, h=0.11, gap=0.105)
bowl(W, KX + 0.66, KH + 0.08, KZ + 0.02, 0.11, '#4a88a6', '#f2c868')
bowl(W, KX + 0.44, KH + 0.08, KZ - 0.10, 0.095, '#e87a64', '#fff4dc')

# Right side low dining table (FAR from stove!)
TX, TZ, TH = 1.54, -1.96, 0.48
W.table(TX, TZ, 1.32, 0.56, TH, id='banan', col='#d8a878')
W.box((TX, TH + 0.008, TZ), (1.02, 0.012, 0.38), BL, 'trim', r=0.004)
W.box((TX, TH + 0.011, TZ), (0.94, 0.012, 0.32), '#d2ecdf', 'trim', r=0.004)
bowl(W, TX - 0.44, TH + 0.016, TZ - 0.08, 0.10, '#4a88a6', '#f2c868')
bowl(W, TX + 0.04, TH + 0.016, TZ - 0.12, 0.095, '#e8826e', '#f2c868')
W.mark('cocspot', TX - 0.24, TH + 0.016, TZ + 0.10)
W.mark('truyenspot', TX + 0.36, TH + 0.016, TZ + 0.08)

W.rug(1.54, -1.36, 2.25, 1.24, '#5a9cb4', '#fff4dc', '#e88a70')
hang(-1.62, 2.18, -1.65, YE, 0.26)
hang(1.54, 2.18, -1.65, '#f29eb6', 0.26)

# Cozy cobbled apron & olive garden outside Zone a (clear z >= 0.30!)
W.paving(-3.9, 3.9, -0.35, 0.22, 'cobble', '#ede4d2')
stonelamp(W, -3.65, -0.92, 0.85)
pt(W, 3.60, -0.78, 0.22, 0.32, BL, fl=YE)
pt(W, -3.55, -1.95, 0.20, 0.30, CO, fl='#fff0b0')
shr(W, -4.65, -1.52, 0.46, fl='#f29eb6')
shr(W, 4.65, -1.48, 0.46, fl='#ffe08a')
W.fence(-5.8, -2.25, -3.6, -2.25, kind='bamboo')
W.fence(3.6, -2.25, 5.8, -2.25, kind='bamboo')
W.lamp(-4.05, -1.08, 1.88, '#4a6e7c')
W.lamp(4.05, -1.08, 1.88, '#4a6e7c')
W.tree(-5.1, -3.9, 1.02)
W.tree(5.2, -3.8, 0.98)
W.house(-6.5, -5.8, w=3.2, d=2.6, wh=2.05, rh=3.25, wall=('plaster', '#f7efe0'), roof=('curvedtile', '#7c9eb2'), curve_=0.45, ridge='#4a6c82')
# Connector a -> b (around world x = -6)
stone_bench(5.8, -1.85, 1.18)
shr(W, 5.0, -2.48, 0.44, fl='#ffe08a')
shr(W, 6.6, -2.42, 0.44, fl='#d8b4e8')


# ═════ b · Vỉa hè rộng an toàn có ghế đá và cây xanh
W.zone('b')
W.paving(-4.8, 4.8, -2.95, 0.22, 'paving', '#f0e8d8')
# Soft flat back street strip where the fire truck pulls up in Scene 4
W.paving(-4.8, 4.8, -4.45, -3.05, 'cobble', '#dcd6cc', y=0.014)
# Decorative low sidewalk curb edge between sidewalk and back street
for cx in (-3.6, -1.2, 1.2, 3.6):
    W.box((cx, 0.06, -3.00), (2.25, 0.12, 0.14), ST_DK, 'stone', r=0.012)

# Signature cream stone bench along back of wide sidewalk
stone_bench(0.18, -2.45, 1.72)
W.mark('xecuuhoaspot', -2.32, 0.015, -3.62)

# Street address signpost (matches t3.l3: "nói rõ tên quán và địa chỉ")
W.sign('12 Phố Mì', (2.35, 1.38, -2.85), 1.36, 0.28, bg=TE, fg=CR, edge='#e2b886', post=True)

# Distant hint of Quán mì corner on left back (where thin safe smoke drifts during S3/S4-early)
W.house(-4.45, -4.85, w=3.2, d=2.5, wh=2.05, rh=3.25, axis='x',
        wall=('plaster', '#f7efe0'), roof=('curvedtile', '#4e84a2'), curve_=0.58, ridge='#3a647e')
W.window(-4.45, 1.18, -4.85, 0.78, 0.72, shutters=BL, glow=True)
W.awning(-4.45, 1.85, -4.85, 2.2, d=0.45, c0=BL, c1=CR, drop=0.18, n=6)
W.mark('khoixa', -3.65, 1.62, -4.15)

# Neighboring sunlit bakery/shop far right back (leaving center sky wide open!)
W.house(4.65, -5.25, w=3.1, d=2.5, wh=2.05, rh=3.22, axis='x',
        wall=('plaster', '#e6f2ea'), roof=('tiles', '#d88c74'), ridge='#a65e4c')
W.window(4.65, 1.22, -5.25, 0.80, 0.72, shutters='#4a88a6', glow=True)

# Sidewalk planters, flowerpots, lush trees & warm street lamps (wide gap for fire truck!)
planter(1.68, -2.56, 0.96, fl='#ffe08a')
planter(-3.55, -2.56, 0.92, fl='#f29eb6')
pt(W, -4.25, -1.72, 0.22, 0.34, BL, fl=YE)
pt(W, 3.65, -1.62, 0.22, 0.34, TE, fl='#f29eb6')
W.lamp(-3.85, -2.55, 1.98, '#4a6e7c')
W.lamp(3.15, -2.55, 1.98, '#4a6e7c')
W.fence(-5.8, -4.55, -3.5, -4.55, kind='hedge')
W.fence(3.2, -4.55, 5.8, -4.55, kind='hedge')
W.tree(-5.65, -3.85, 0.92)
W.tree(3.85, -3.55, 0.92)
W.tree(-5.8, -5.5, 1.04)
W.tree(5.8, -5.5, 1.02)
# Connector b -> c (around world x = +6)
stone_bench(5.75, -1.92, 1.15)
stonelamp(W, 6.65, -1.95, 0.80)
shr(W, 5.05, -2.52, 0.44, fl='#fff0b0')
shr(W, 6.35, -2.62, 0.44, fl='#d8b4e8')


# ═════ c · Góc vỉa hè an toàn có trụ nước cứu hỏa xa (dusk)
W.zone('c')
W.paving(-4.8, 4.8, -2.95, 0.22, 'paving', '#f0e6d4')
for cx in (-3.6, -1.2, 1.2, 3.6):
    W.box((cx, 0.06, -3.00), (2.25, 0.12, 0.14), ST_DK, 'stone', r=0.012)

# Distant coral-red street fire hydrant (signature landmark for Zone C!)
fire_hydrant(-2.98, -3.32, s=1.08)

# Quiet dusk corner stone bench on left
stone_bench(-1.72, -2.50, 1.38)

# Outdoor Sổ Thám Tử wooden table on right (with saved comic book!)
SX, SZ, SH = 2.02, -1.98, 0.52
W.table(SX, SZ, 1.14, 0.56, SH, id='banso', col=BR)
W.box((SX, SH + 0.008, SZ), (0.86, 0.012, 0.40), '#7a5cb8', 'trim', r=0.004)
W.box((SX, SH + 0.011, SZ), (0.78, 0.012, 0.34), '#ede6fa', 'trim', r=0.004)
W.mark('truyenspot_c', SX - 0.34, SH + 0.016, SZ + 0.04)
W.mark('sothamtu', SX + 0.12, SH + 0.016, SZ - 0.02)
# Small warm table lantern on back right corner
W.add(lathe([(0.06, 0), (0.04, 0.03), (0.018, 0.06), (0.018, 0.16)], (SX + 0.46, SH + 0.012, SZ - 0.18)), '#f2b84c', res=.35)
W.add(ell((SX + 0.46, SH + 0.19, SZ - 0.18), 0.075, 0.075, 0.075), '#ffeaa0', 'glow', res=.3)

W.sign('Góc An Toàn', (2.02, 1.56, -3.05), 1.56, 0.28, bg=BL, fg=CR, edge='#e2b886', post=True)

# Dusk corner shop silhouette left back (no smoke — safe!) & warm park trees
W.house(-4.85, -5.25, w=3.2, d=2.5, wh=2.05, rh=3.25, axis='x',
        wall=('plaster', '#f4ece0'), roof=('curvedtile', '#5a8ea6'), curve_=0.55, ridge='#3a647e')
W.window(-4.85, 1.22, -5.25, 0.78, 0.72, shutters=BL, glow=True)
planter(0.45, -2.62, 0.92, fl='#f29eb6')
pt(W, -4.18, -1.78, 0.22, 0.34, CO, fl=YE)
pt(W, 3.65, -1.62, 0.22, 0.34, BL, fl='#f29eb6')
W.lamp(-3.28, -2.42, 1.98, '#4a6e7c')
W.lamp(3.38, -2.42, 1.98, '#4a6e7c')
W.fence(-5.8, -3.95, -3.5, -3.95, kind='hedge')
W.fence(3.2, -3.95, 5.8, -3.95, kind='hedge')
W.tree(-4.75, -3.85, 0.98)
W.tree(4.85, -3.95, 0.96)
# Distant lantern post toward Hồ Sao Ước (where trangbay flies in t5.l7 -> teaser for Ch17!)
W.add([cap((5.2, 0, -4.3), (5.2, 1.85, -4.3), 0.032)], BR_DK, 'wood', res=.25)
W.lantern(5.2, 1.58, -4.3, r=0.14, col='#7ab4ec')

W.zone('all', 0)
skyline(W, z=-45, n=22, cols=('#b4c4dc', '#c8d6ea', '#a6bad8', '#dce6f2'), hmin=3.0, hmax=7.2)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
