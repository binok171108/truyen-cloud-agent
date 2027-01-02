# Chương 2 · Vụ Án Cơn Giận Bùng Nổ.
# a: Sân bóng chày kẻ vạch phấn, băng ghế gỗ, hàng rào lưới (x -12)
# b: Lối đất dấu giày to sau hàng rào xanh (x 0)
# c: Góc hòa giải dưới cây phượng, bảng phấn, Sổ Thám Tử (x 12)
import sys, os, math, random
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
    seed=202,
    path='dirt',
    theme_over=dict(
        ground=['#8ab664', '#a4c876', '#7ba45c'],
        grass=['#bcd87e', '#94c068', '#6da65a', '#4e8a54'],
        leaf=['#4c8e6e', '#6daa70', '#96c27c', '#c0da98'],
        flowers=dict(pink=1.0, daisy=1.2, butter=1.1, blue=0.8, lavender=0.7),
    ),
)
track(W)
small(W, 1.0)

CO, YE, BL, TE, CR, BR, PU = '#e87a64', '#f2b84c', '#3c80a6', '#426c62', '#fffaf0', '#a87c54', '#7a5cb8'


def wire_fence(x0, z0, x1, z1, h=1.80, post_col='#5e7b90', mesh_col='#7e9eb2', block=True):
    """Lightweight chain-link style outfield / backstop fence with posts, rails, and crisp diagonal mesh."""
    L = math.hypot(x1 - x0, z1 - z0)
    dx, dz = (x1 - x0) / L, (z1 - z0) / L
    n_posts = max(1, int(round(L / 1.9)))
    gy = lambda x, z: W.h(W.x0 + x, z)
    prims_frame = []
    for k in range(n_posts + 1):
        t = k / n_posts
        px, pz = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t
        y = gy(px, pz)
        prims_frame.append(cyl((px, y - .05, pz), (px, y + h, pz), .038, .034, n=8))
    # Horizontal top, mid, and bottom pipe rails
    for ry in (.14, h * .52, h - .03):
        prims_frame.append(cyl((x0, gy(x0, z0) + ry, z0), (x1, gy(x1, z1) + ry, z1), .024, .024, n=6))
    W.add(prims_frame, post_col, 'wood', res=.28, bake=False)

    # Diagonal lattice bars (kept light so triangle count stays very low!)
    bars = []
    step = .36
    m = max(2, int(L / step))
    for k in range(m):
        u0, u1 = k / m, (k + 1) / m
        xa, za = x0 + (x1 - x0) * u0, z0 + (z1 - z0) * u0
        xb, zb = x0 + (x1 - x0) * u1, z0 + (z1 - z0) * u1
        ya, yb = gy(xa, za), gy(xb, zb)
        bars.append(cyl((xa, ya + .14, za), (xb, yb + h - .04, zb), .010, .010, n=4))
        bars.append(cyl((xa, ya + h - .04, za), (xb, yb + .14, zb), .010, .010, n=4))
    # Horizontal subtle wires
    for wy in (.52, .94, 1.36):
        bars.append(cyl((x0, gy(x0, z0) + wy, z0), (x1, gy(x1, z1) + wy, z1), .009, .009, n=4))
    W.add(bars, mesh_col, 'trim', res=.18, bake=False)

    if block:
        yaw = math.degrees(math.atan2(-dz, dx))
        W.block((x0 + x1) / 2, (z0 + z1) / 2, L / 2, .08, yaw=yaw)


def flamboyant_tree(x, z, s=1.0):
    """Spreading Vietnamese 'cây phượng' with smooth airy cushions and visible coral-red blossoms."""
    y = W.h(W.x0 + x, z)
    branches = [
        (-.92, 2.28, .16), (.98, 2.34, .10), (-.10, 2.52, -.42),
        (-.50, 2.38, .36), (.52, 2.40, .38), (0, 2.60, .02),
    ]
    W.add(
        [cyl((x, y - .08, z), (x + .03 * s, y + 1.62 * s, z), .21 * s, .13 * s, n=12)]
        + [cap((x + .03 * s, y + 1.50 * s, z), (x + dx * s, y + dy * s, z + dz * s), .085 * s, .038 * s)
           for dx, dy, dz in branches],
        lambda P, n: mix('#806860', '#b89882', ss(n[:, 0] * -.4 + n[:, 2] * .5, -.3, .8)),
        'wood', res=.40,
    )
    # Smooth airy umbrella canopy (higher res, smaller lateral spread so dusk sky >= 18%!)
    puffs = [
        (-1.02, 2.68, .12, .76, .34, .68),
        (1.06, 2.72, .08, .78, .35, .68),
        (0.0, 2.94, -.08, 1.02, .40, .82),
        (-.48, 2.74, .34, .64, .32, .56),
        (.52, 2.76, .34, .66, .32, .58),
    ]
    W.add(
        [ell((x + dx * s, y + dy * s, z + dz * s), rx * s, ry * s, rz * s) for dx, dy, dz, rx, ry, rz in puffs],
        lambda P, n: mix('#589c68', '#98c87e', ss(n[:, 1] + nz3(P, 2.2) * .25, -.4, .8)),
        'foliage', res=.46, smooth_=True, bake=False,
    )
    # Soft coral-red 'hoa phượng' clusters hanging clearly along front edges & crown
    blossoms = [
        (-1.12, 2.66, .56), (-.72, 2.78, .68), (-.28, 2.90, .64), (.28, 2.92, .62),
        (.78, 2.80, .66), (1.16, 2.70, .54), (-.84, 2.88, -.08), (.04, 3.16, -.02),
        (.88, 2.90, -.08), (-1.28, 2.62, .16), (1.30, 2.66, .14),
    ]
    W.add(
        [ell((x + bx * s, y + by * s, z + bz * s), .32 * s, .18 * s, .28 * s) for bx, by, bz in blossoms],
        lambda P, n: mix('#d87866', '#f2a48c', ss(n[:, 1] + nz3(P, 3.6) * .2, -.2, .85)),
        'foliage', res=.40, smooth_=True, bake=False,
    )
    # Delicate scattered fallen coral petals on the grass around base (flat, non-solid)
    rng = random.Random(2025)
    pts = []
    for _ in range(28):
        ang = rng.uniform(0, math.tau)
        rad = rng.uniform(.42, 1.85) * s
        px, pz = x + math.cos(ang) * rad, z + math.sin(ang) * rad * .55
        if pz < .22:
            pts.append((px, W.h(W.x0 + px, pz) + .018, pz))
    dots(W, pts, .048, '#ec8c76')

    for k in range(10):
        a = k * (math.tau / 10)
        W.add(box((x + math.cos(a) * .46 * s, y + .07, z + math.sin(a) * .38 * s),
                  .12 * s, .08, .07 * s, .018, (0, -math.degrees(a), 0)),
              ['#ece2d2', '#dcd8cc'][k % 2], 'stone', res=.26)
    W.block(x, z, .48 * s)
    W.clear(x - .62 * s, x + .62 * s, z - .52 * s, z + .52 * s)


def chalkboard_easel(x, z, yaw=8):
    """Charming standing wooden chalkboard with pastel chalk doodles and 'Góc Hòa Giải' header sign."""
    y = W._floor(x, z)
    a = math.radians(yaw)
    ca, sa = math.cos(a), math.sin(a)
    T = lambda lx, ly, lz: (x + lx * ca + lz * sa, y + ly, z - lx * sa + lz * ca)

    # Top title banner sign (clear readable Vietnamese header, lowered slightly away from top panel)
    W.sign('Góc Hòa Giải', T(0, 1.42, .03), 1.46, .34, bg=TE, fg=CR, edge=BR, post=False, yaw=yaw)

    # Two wooden upright posts + A-frame brace behind
    W.add([
        box(T(-.66, .82, -.03), .075, .82, .065, .01, (0, yaw, 0)),
        box(T(.66, .82, -.03), .075, .82, .065, .01, (0, yaw, 0)),
        box(T(-.66, .48, -.28), .055, .48, .055, .01, (-18, yaw, 0)),
        box(T(.66, .48, -.28), .055, .48, .055, .01, (-18, yaw, 0)),
    ], '#b8885a', 'wood', res=.30)

    # Main slate-green wooden chalkboard frame & writing panel
    W.add([
        box(T(0, .86, -.01), .72, .38, .045, .01, (0, yaw, 0)),
        box(T(0, .49, .055), .74, .032, .065, .008, (0, yaw, 0)),  # chalk ledge
    ], '#a87c54', 'wood', res=.30)
    W.add([box(T(0, .86, .030), .64, .32, .016, .006, (0, yaw, 0))], '#466a60', 'trim', res=.24, bake=False)

    # Cute pastel chalk sticks & eraser on ledge
    W.add([box(T(-.38, .535, .085), .045, .016, .016, .004, (0, yaw, 0))], '#fff4dc', 'trim', bake=False)
    W.add([box(T(-.24, .535, .085), .040, .016, .016, .004, (0, yaw, 0))], '#f29eb6', 'trim', bake=False)
    W.add([box(T(.38, .538, .082), .068, .026, .032, .006, (0, yaw, 0))], '#c89464', 'trim', bake=False)

    # Pastel chalk doodles on board face
    chalk_z = .048
    hx, hy = -.36, .89
    W.add([
        ell(T(hx - .042, hy + .030, chalk_z), .046, .046, .008),
        ell(T(hx + .042, hy + .030, chalk_z), .046, .046, .008),
        box(T(hx, hy - .015, chalk_z), .060, .060, .007, .003, (0, yaw, 45)),
    ], '#f4a8b8', 'trim', bake=False)
    W.add([ell(T(.02, .91, chalk_z), .068, .068, .008)], '#f8dc82', 'trim', bake=False)
    wave_pts = [T(.22 + k * .065, .86 + math.sin(k * 1.4) * .050, chalk_z) for k in range(6)]
    W.add(tube(wave_pts, .012), '#eef6ea', 'trim', bake=False)
    W.add([
        box(T(-.32, .69, chalk_z), .18, .015, .006, .003, (0, yaw, 0)),
        box(T(.04, .69, chalk_z), .14, .015, .006, .003, (0, yaw, 0)),
        box(T(.36, .69, chalk_z), .14, .015, .006, .003, (0, yaw, 0)),
    ], '#eef6e8', 'trim', bake=False)

    W.block(x, z, .76, .28, yaw=yaw)
    W.clear(x - .92, x + .92, z - .45, z + .25)


def soft_mat(x, z, w, d, c0, c1, y=.014):
    """Lightweight ground mat/rug that works identically in any zone offset."""
    W.box((x, y, z), (w, .016, d), c0, 'trim', bake=False)
    W.box((x, y + .004, z), (w - .24, .016, d - .20), c1, 'trim', bake=False)


# ═════ a · Sân bóng chày kẻ vạch phấn, băng ghế gỗ, hàng rào lưới (Trang 1 & 2)
W.zone('a')

# Sandy baseball infield diamond merging naturally into the front dirt path
W.paving(-4.35, 4.55, -4.75, -0.44, 'dirt', '#eee0c4', y=.012)
# Soft grassy border oval inside outfield corners for lively contrast
W.add([ell((.45, .010, -2.55), 3.1, .008, 1.55)], '#a8cc7c', 'ground', res=.22, bake=False)
# Re-top sandy infield diamond patch right over grass edge
W.paving(-3.2, 3.8, -4.15, -1.05, 'dirt', '#f2e4c8', y=.015)

# Crisp cream-white chalk foul lines & diamond basepaths
chalk_w = .085
def chalk_seg(p0, p1, w=chalk_w):
    dx, dz = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dz)
    ang = math.degrees(math.atan2(-dz, dx))
    W.box(((p0[0] + p1[0]) / 2, .022, (p0[1] + p1[1]) / 2), (L, .009, w), CR, 'trim', rot=(0, ang, 0), bake=False)

HOME, B1, B2, B3 = (.40, -1.62), (2.75, -2.92), (.40, -4.22), (-1.95, -2.92)
chalk_seg(HOME, (-3.65, -4.25), .095)
chalk_seg(HOME, (4.45, -4.25), .095)
chalk_seg(HOME, B1, .07)
chalk_seg(B1, B2, .065)
chalk_seg(B2, B3, .065)
chalk_seg(B3, HOME, .07)
# Batter box outline beside home plate
chalk_seg((-.02, -1.46), (-.02, -1.86), .055)
chalk_seg((.82, -1.46), (.82, -1.86), .055)
# Bases & home plate & pitcher's mound
for bx, bz in (B1, B2, B3):
    W.box((bx, .030, bz), (.30, .022, .30), CR, 'trim', rot=(0, 45, 0), bake=False)
W.box((HOME[0], .030, HOME[1]), (.32, .022, .26), CR, 'trim', rot=(0, 0, 0), bake=False)
W.add([ell((.40, .025, -2.98), .44, .038, .36)], '#e8d0ac', 'ground', res=.24, bake=False)
W.box((.40, .054, -2.98), (.34, .016, .09), CR, 'trim', bake=False)

# Wire-mesh backstop fence curving behind the baseball field, open on the right to B's trail
wire_fence(-3.8, -4.75, 3.8, -4.75, h=1.82)
wire_fence(-4.75, -2.95, -3.8, -4.75, h=1.82)
wire_fence(3.8, -4.75, 4.95, -3.25, h=1.68)

# Baseball field header sign high & clearly readable above the backstop
W.sign('Sân Bóng Chày', (.45, 2.34, -4.82), 2.38, .38, bg=BL, fg=CR, edge=BR, post=True)
# Cheerful pennant bunting strung along the top of backstop
W.bunting((-3.75, 1.98, -4.72), (-1.05, 1.88, -4.72), n=8, sag=.22, cols=(CO, YE, '#7ab4ec', '#88c682', '#f29eb6'))
W.bunting((1.95, 1.88, -4.72), (4.65, 1.94, -3.45), n=8, sag=.22, cols=(YE, '#7ab4ec', CO, '#f29eb6', '#88c682'))

# Wooden dugout bench on the left (clear behind Tí's standing spot)
W.bench(-1.25, -2.42, 1.68, col='#d09e6c', back=True, yaw=8)
W.mark('mubongspot', -.68, .018, -1.96)   # squashed baseball cap right under front edge of bench
W.mark('bongspot', -.32, .018, -1.86)     # missed baseball beside the cap, clear of walking lane
W.mark('gayspot', -2.02, .018, -1.86)     # bat lying horizontally safely beside bench

# Left baseball dugout corner props: score post, equipment crate & bucket of balls
W.box((-3.22, .68, -2.42), (.68, .48, .06), BR, 'wood')
W.box((-3.22, .68, -2.38), (.58, .38, .02), '#466a60', 'trim', bake=False)
W.box((-3.36, .70, -2.36), (.16, .18, .01), '#f6d884', 'trim', bake=False)
W.box((-3.08, .70, -2.36), (.16, .18, .01), '#a8d8f0', 'trim', bake=False)
W.add([cap((-3.22 + sx * .26, 0, -2.42), (-3.22 + sx * .26, .95, -2.42), .035) for sx in (-1, 1)], '#9c704e', 'wood', res=.24)
W.block(-3.22, -2.42, .38, .12)
W.crate(-2.78, -2.08, s=.38, col='#d4a672', yaw=-12)
W.barrel(-3.68, -1.76, r=.20, h=.42, col='#6a9ab4')

# Big deep footprint spots leading rightward toward Zone B trail (kept well clear of z ∈ [0.3, 1.0])
W.mark('giay1', .92, .016, -.72)
W.mark('giay2', 2.08, .016, -1.02)
W.mark('giay3', 3.24, .016, -1.32)
W.mark('corap1', 4.22, .016, -1.48)
W.mark('corap2', 5.18, .016, -1.56)
W.clear(.3, 5.5, -1.85, -.45)

# Framing plants, flowers, and warm lamps around Zone A
pt(W, -3.55, -.78, .20, .30, BL, fl='#ffd85a')
pt(W, 4.18, -.68, .20, .30, CO, fl='#f8f0c8')
shr(W, -4.35, -1.65, .48, fl='#ffe69c')
shr(W, 4.52, -2.45, .46, fl='#f29eb6')
W.lamp(-3.85, -2.25, 1.88, '#4d748c')
W.lamp(4.15, -2.40, 1.88, '#4d748c')
W.tree(-5.4, -4.2, 1.06)
W.tree(5.5, -4.4, 1.02)

# Corridor A -> B bridge scenery (x local +5.2 .. +7.8) — keep z ∈ [0.3, 1.0] open!
wire_fence(4.95, -3.25, 7.65, -2.95, h=1.42)
W.fence(5.2, -2.55, 7.2, -2.55, kind='hedge')
shr(W, 5.65, -2.25, .42, fl='#ffe89c')
W.bench(6.45, -2.18, 1.12, col='#c89462', back=False, yaw=-8)
# Cute small trail arrow post pointing behind the hedge toward Zone B
W.add([cyl((5.35, 0, -2.15), (5.35, 1.05, -2.15), .04, .035)], '#a47856', 'wood', res=.24)
W.add(extr([(-.16, -.10), (.20, -.10), (.32, 0), (.20, .10), (-.16, .10)], .03, (5.42, .94, -2.12)), '#f2b84c', 'trim', bake=False)
W.block(5.35, -2.15, .14)


# ═════ b · Lối đất dấu giày to sau hàng rào xanh (Trang 3 & 4)
W.zone('b')

# Sweeping pale warm dirt trail coming behind the hedge from Zone A and curving toward Zone C
W.paving(-6.0, 5.8, -2.25, -0.78, 'dirt', '#ece2ce', y=.012)
W.add([ell((-.05, .014, -1.68), 2.55, .009, 1.02)], '#f2ead8', 'ground', res=.22, bake=False)

# Tall lush green hedge ('hàng rào xanh') with wire-mesh outfield fence peeking behind it
wire_fence(-4.75, -3.28, 4.75, -3.28, h=1.86)
W.fence(-4.55, -2.86, 4.55, -2.86, kind='hedge')
# Curved side wing hedges sheltering the secluded nook behind the fence
W.fence(-4.55, -2.86, -3.75, -1.78, kind='hedge')
W.fence(3.75, -1.78, 4.55, -2.86, kind='hedge')

# Soft pastel wildflowers sprinkled across the green hedge face for lively storybook texture
rng_h = random.Random(2021)
hd_pink, hd_yel, hd_cr = [], [], []
for _ in range(30):
    hx = rng_h.uniform(-4.1, 4.1)
    hy = rng_h.uniform(.28, .66)
    hz = -2.56 + rng_h.uniform(-.04, .06)
    tgt = rng_h.choice((hd_pink, hd_yel, hd_cr))
    tgt.append((hx, hy, hz))
dots(W, hd_pink, .050, '#f4b4c4')
dots(W, hd_yel, .046, '#f6e4a0')
dots(W, hd_cr, .044, '#fff8ea')

# Smooth low wooden stump seat right behind Bắp's hiding spot (clear of Bắp at z=-1.70)
W.cyl((-.08, 0, -2.42), .23, .28, '#ac8468', r2=.21)
W.cyl((-.08, .275, -2.42), .20, .022, '#ead0aa')
W.block(-.08, -2.42, .25)
W.clear(-.45, .30, -2.75, -2.10)

# Big red-orange Mây Giận anchor mark beside Bắp
W.mark('maygianspot', 1.04, .70, -1.66)
# Trail clue marks entering Zone B from the left
W.mark('corap3', -2.65, .016, -1.42)
W.mark('giay4', -1.62, .016, -1.52)

# Quiet cozy corner dressing: small rocks, ferns, shrubs, flower pots, warm lamps
W.rock(-2.95, -2.18, r=.26, col='#ded8cc', sy=.65)
W.rock(2.68, -2.22, r=.28, col='#e4ded2', sy=.68)
shr(W, -3.55, -1.35, .44, fl='#f6e6b0')
shr(W, 3.45, -1.42, .45, fl='#f4bcd0')
pt(W, -3.22, -.82, .19, .28, '#5a9488', fl='#f4dc88')
pt(W, 3.18, -.82, .19, .28, '#5a90a8', fl='#f2b0c2')
W.lamp(-3.45, -2.18, 1.82, '#5a7d94')
W.lamp(3.52, -2.18, 1.82, '#5a7d94')
W.tree(-4.5, -4.5, 1.04)
W.tree(4.6, -4.6, 1.04)

# Corridor B -> C bridge scenery (x local +4.6 .. +7.8) — keep z ∈ [0.3, 1.0] open!
W.fence(4.65, -2.65, 7.65, -2.65, kind='picket', col='#f4ecdc')
shr(W, 5.45, -2.18, .44, fl='#f8e0b0')
shr(W, 6.75, -2.16, .42, fl='#f2b8c8')
W.crate(6.05, -2.02, s=.34, col='#d4a87a', yaw=16)
pt(W, 6.05, -1.58, .17, .26, '#e28876', fl='#fff2be')
W.tree(6.2, -4.6, 1.02)


# ═════ c · Góc hòa giải dưới cây phượng, bảng phấn, Sổ Thám Tử (Trang 5)
W.zone('c')

# Warm stone-and-sand patio circle under the flamboyant tree
W.add([ell((-.05, .012, -1.85), 3.6, .009, 1.75)], '#f2e4c8', 'ground', res=.22, bake=False)
W.paving(-3.4, 3.5, -3.1, -.68, 'paving', '#f4e8d4', y=.014)

# Hero Flamboyant Tree ('cây phượng') further back & lifted high so dusk sky >= 18%!
flamboyant_tree(.35, -4.42, s=.90)

# Charming low picket garden fence behind Zone C
W.fence(-4.6, -2.92, -1.9, -2.92, kind='picket', col='#f4ece0')
W.fence(1.9, -2.92, 4.6, -2.92, kind='picket', col='#f4ece0')

# Reconciliation bench beneath the flamboyant tree
W.bench(.28, -2.72, 1.48, col='#cc9866', back=True, yaw=0)

# Standing wooden chalkboard easel on the left ('Góc Hòa Giải' + calm doodles)
chalkboard_easel(-1.92, -2.52, yaw=6)

# Reconciliation desk holding Sổ Thám Tử on the right (plenty of walking space around it!)
SX, SZ, SH = 1.58, -1.72, .52
W.table(SX, SZ, 1.38, .62, SH, id='banso', col='#d29f6e')
W.box((SX, SH + .006, SZ), (.96, .012, .42), PU, 'trim', bake=False)
W.box((SX, SH + .010, SZ), (.86, .012, .34), '#ede6fa', 'trim', bake=False)
W.mark('sothamtu', SX + .20, SH + .016, SZ - .02)
W.mark('muhoagiaispot', SX - .44, SH + .016, SZ + .06)

# Soft glowing little lantern lamp on corner of reconciliation table
W.add(lathe([(.065, 0), (.038, .03), (.016, .06), (.016, .16)], (SX + .54, SH + .01, SZ - .18)), YE, res=.32)
W.add(lathe([(.12, 0), (.072, .13), (0, .13)], (SX + .54, SH + .14, SZ - .18)), '#f4a292', res=.35)
W.add(ell((SX + .54, SH + .15, SZ - .18), .08, .036, .08), '#ffeaa0', 'glow', res=.28)

# Soft ground mats (zone-safe replacement for W.rug!)
soft_mat(-.25, -1.06, 2.25, 1.02, '#4d9288', '#f6ecd8')
soft_mat(1.58, -1.06, 1.72, 1.00, '#8e74c2', '#f4ecfa')

# Two cute round stools tucked neatly beside the right side of the desk
stool(W, 2.68, -1.82, c='#4a88a6', h=.34)
stool(W, 2.86, -1.32, c=CO, h=.34)

# Warm string of fairy bulbs kept RIGHT of the chalkboard so 'Góc Hòa Giải' stays 100% clear!
bulbline(W, (.02, 1.98, -2.58), (3.12, 2.04, -2.42), n=8, sag=.22, cols=('#ffac96', '#ffe484', '#9adcf0', '#b4e49c'))

# Cozy flowers & dusk garden lamps around Zone C
pt(W, -3.18, -.78, .20, .30, BL, fl='#ffd85a')
pt(W, 3.22, -.78, .20, .30, PU, fl='#f8c0d0')
shr(W, -3.95, -1.78, .48, fl='#ffe89c')
shr(W, 4.05, -1.85, .48, fl='#f2a8bc')
W.lamp(-3.28, -2.02, 1.88, '#4d748c')
W.lamp(3.38, -2.06, 1.88, '#4d748c')
W.tree(-6.8, -6.2, .74)

# Distant miniature blue-roofed gate of Én's house (where the glowing page flies in t5.l7 -> connects to Ch03!)
EX, EZ = 5.65, -4.45
W.box((EX - .55, .75, EZ), (.18, 1.50, .18), '#ece4d4', 'stone')
W.box((EX + .55, .75, EZ), (.18, 1.50, .18), '#ece4d4', 'stone')
W.box((EX, 1.62, EZ), (1.42, .22, .24), '#4d8cb0', 'trim')
W.box((EX, 1.78, EZ), (1.56, .12, .32), '#3c7296', 'trim')
W.box((EX, .65, EZ + .04), (.94, 1.05, .06), '#88bed4', 'wood')
W.add(extr([(0, 0), (.48, .10), (0, .22)], .02, (EX + .58, 1.88, EZ)), '#68b4d8', 'trim', bake=False)
W.tree(8.0, -6.8, .74)

# Far left & right distant scenery so edges never show sky voids
W.zone('all', 0)
W.house(-19.5, -6.4, w=3.6, d=2.8, wh=2.2, rh=3.5, wall=('plaster', '#f4eee0'), roof=('curvedtile', '#e4927a'), ridge='#b46858')
W.window(-19.5, 1.25, -6.4, .8, .8, shutters=BL, glow=True)
W.house(20.5, -6.8, w=3.4, d=2.6, wh=2.1, rh=3.4, wall=('plaster', '#e6f0f4'), roof=('tiles', '#669ab0'), ridge='#46768c')
W.window(20.5, 1.20, -6.8, .75, .75, shutters=CO, glow=True)
W.fence(-20.5, -2.5, -16.8, -2.5, kind='rail')
W.fence(16.8, -2.5, 20.5, -2.5, kind='rail')

forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
