# Chương 3 · Vụ Án Chiếc Áo Mưa.
# a: Cổng nhà Én có giàn hoa leo, hộp thư xanh (x -12)
# b: Con đường gạch ướt mưa phùn, mái hiên cổng trường, dù màu (x 0)
# c: Hiên nhà Cốm ấm áp, giá treo áo mưa (x 12)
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
    theme='spring',
    seed=303,
    path='paving',
    theme_over=dict(
        ground=['#90bc64', '#a6d070', '#7eb056'],
        grass=['#c4e27c', '#98cc5c', '#6ea84e', '#4c8c50'],
        leaf=['#c8729a', '#ee9cba', '#f8c2d6', '#fce0ec'],
        flowers=dict(pink=1.4, daisy=1.2, butter=0.9, blue=0.7),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR, BL, TE, CO, YE, BR, LA = '#fffaf0', '#3c80a6', '#458a88', '#e47e68', '#f2b84c', '#c49464', '#8e7cb8'


def flower_trellis_gate(cx, cz, w=3.2, h=2.28):
    """Wooden pergola gate draped with green vines and pink/lavender/cream climbing blossoms."""
    hw = w / 2
    # Two main vertical posts + side lattice bars
    W.add([box((cx + s * hw, h / 2, cz), 0.055, h / 2, 0.055, .012) for s in (-1, 1)], '#a87854', 'wood', res=.36)
    W.add([box((cx + s * (hw + 0.02), h / 2, cz - 0.56), 0.045, h / 2, 0.045, .010) for s in (-1, 1)], '#a87854', 'wood', res=.34)
    # Cross trellis slats on both sides
    for s in (-1, 1):
        for ky in (0.62, 1.12, 1.62):
            W.box((cx + s * hw, ky, cz - 0.28), (0.04, 0.05, 0.56), '#c49464', 'wood')
    # Overhead pergola beams
    for dz in (0.0, -0.28, -0.56):
        W.box((cx, h + 0.05, cz + dz), (w + 0.58, 0.10, 0.08), '#a87854', 'wood')
    for dx in np.linspace(-hw - 0.18, hw + 0.18, 7):
        W.box((cx + float(dx), h + 0.13, cz - 0.28), (0.06, 0.05, 0.72), '#c49464', 'wood')
    # Lush layered climbing foliage along posts and top beam
    rng = random.Random(311)
    leaf_prims = []
    fl_pink, fl_cream, fl_lav = [], [], []
    for s in (-1, 1):
        for i in range(16):
            yy = 0.35 + i * 0.12
            rad = rng.uniform(0.08, 0.14)
            leaf_prims.append(ell((cx + s * (hw + rng.uniform(-.13, .13)), yy, cz + rng.uniform(-.22, .14)), rad * 1.15, rad * 0.82, rad))
            if i % 2 == 0 or i % 5 == 1:
                target = [fl_pink, fl_cream, fl_lav][(i + (1 if s > 0 else 0)) % 3]
                target.append(ball((cx + s * (hw + rng.uniform(-.14, .14)), yy + rng.uniform(-.04, .05), cz + rng.uniform(.06, .15)), rng.uniform(.040, .058)))
    for i in range(24):
        xx = cx - hw - 0.22 + i * (w + 0.44) / 23.0
        rad = rng.uniform(0.11, 0.18)
        leaf_prims.append(ell((xx, h + 0.12 + rng.uniform(-.07, .09), cz - 0.14 + rng.uniform(-.26, .16)), rad * 1.25, rad * 0.72, rad * 1.1))
        if i % 2 == 0:
            target = [fl_pink, fl_cream, fl_lav][(i // 2) % 3]
            target.append(ball((xx + rng.uniform(-.08, .08), h + 0.08 + rng.uniform(-.06, .10), cz + rng.uniform(.04, .16)), rng.uniform(.046, .064)))
        if i % 3 == 1:
            fl_pink.append(ball((xx, h - rng.uniform(.01, .10), cz + .06), rng.uniform(.038, .052)))
    W.add(leaf_prims, lambda P, n: mix('#3f9454', '#7cc45e', ss(n[:, 1], -.3, .9)), 'foliage', res=.26, bake=False)
    W.add(fl_pink, '#f29eb6', 'prop', res=.24, bake=False)
    W.add(fl_cream, '#fff4dc', 'prop', res=.24, bake=False)
    W.add(fl_lav, '#b69cd8', 'prop', res=.24, bake=False)
    # Block the gate posts only, keeping the doorway completely open
    W.block(cx - hw, cz - 0.28, 0.18, 0.42)
    W.block(cx + hw, cz - 0.28, 0.18, 0.42)
    W.clear(cx - hw - 0.35, cx - hw + 0.35, cz - 0.8, cz + 0.2)
    W.clear(cx + hw - 0.35, cx + hw + 0.35, cz - 0.8, cz + 0.2)


def blue_mailbox(x, z):
    """Cute round-top blue mailbox on a cream-trimmed wooden post with a coral flag."""
    W.box((x, 0.44, z), (0.09, 0.88, 0.09), '#96725a', 'wood')
    W.box((x, 0.05, z), (0.20, 0.10, 0.20), '#d8d4c8', 'stone')
    # Mailbox body + arched top facing camera (+z)
    W.box((x, 0.94, z + 0.02), (0.26, 0.18, 0.32), BL, 'prop')
    W.add([cyl((x, 1.03, z - 0.14), (x, 1.03, z + 0.18), 0.13, n=18)], BL, 'prop', res=.36)
    W.box((x, 0.99, z + 0.185), (0.20, 0.04, 0.02), '#2f465e', 'prop')
    W.box((x, 0.92, z + 0.185), (0.14, 0.04, 0.02), CR, 'trim')
    # Little coral flag up on the right side
    W.box((x + 0.145, 1.06, z + 0.06), (0.02, 0.20, 0.025), '#e8604c', 'prop')
    W.box((x + 0.145, 1.15, z + 0.10), (0.02, 0.07, 0.09), '#e8604c', 'prop')
    W.block(x, z, 0.24, 0.24)
    W.clear(x - 0.32, x + 0.32, z - 0.32, z + 0.32)


def puddle(x, z, rx=0.58, rz=0.26, y=0.017):
    """Shallow sky-blue puddle shimmering on damp paving (flush flat disc, walkable)."""
    W.add([ell((x, y, z), rx, 0.008, rz)], '#98cce2', 'prop', res=.32, bake=False)
    W.add([ell((x - rx * 0.22, y + 0.003, z - rz * 0.18), rx * 0.45, 0.006, rz * 0.34)], '#d2edf7', 'prop', res=.24, bake=False)


def deco_umbrella_stand(x, z):
    """Teal ceramic umbrella stand holding two cheerful folded umbrellas."""
    W.add(lathe(curve([(0, 0), (.13, 0), (.15, .06), (.14, .42), (.16, .46), (.13, .46), (.12, .05), (0, .05)], 2), (x, 0, z)), TE, 'prop', res=.36)
    W.add([ring((x, 0.32, z), 0.145, 0.012, axis='y', n=18)], CR, 'trim', res=.28)
    for dx, dz, tilt, col in ((-0.04, 0.02, 10, '#e86e5c'), (0.04, -0.02, -12, '#f2b84c')):
        W.add([cyl((x + dx, 0.10, z + dz), (x + dx + tilt * 0.010, 0.68, z + dz), 0.036, 0.022, n=12)], col, 'prop', res=.28)
        W.add([cyl((x + dx + tilt * 0.010, 0.68, z + dz), (x + dx + tilt * 0.012, 0.78, z + dz), 0.011, n=8)], '#8e6656', 'wood', res=.24)
    W.block(x, z, 0.20, 0.20)
    W.clear(x - 0.26, x + 0.26, z - 0.26, z + 0.26)


def hanging_umbrella_row(x0, x1, y, z, cols=('#e86e5c', '#f2b84c', '#4a88a6', '#f29eb6')):
    """Festive decorative umbrellas suspended gently under the school walkway / awning eaves."""
    xs = np.linspace(x0, x1, len(cols))
    for i, xx in enumerate(xs):
        c = cols[i]
        xx = float(xx)
        W.add(lathe(curve([(0, .14), (.12, .12), (.24, .06), (.30, 0), (.28, -.02), (.18, .05), (0, .10)], 2), (xx, y, z), n=18), c, 'prop', res=.28, bake=False)
        W.add([cap((xx, y + .13, z), (xx, y + .28, z), .008)], '#94a9bc', 'prop', res=.20, bake=False)


def coat_rack(x, z):
    """Warm oak raincoat drying rack for Zone C porch (`giá treo áo mưa`)."""
    # Vertical side uprights + wide feet
    for s in (-1, 1):
        px = x + s * 0.44
        W.box((px, 0.56, z), (0.06, 1.12, 0.06), '#96725a', 'wood')
        W.box((px, 0.04, z), (0.08, 0.08, 0.40), '#8e6656', 'wood')
    # Top drying rod & bottom shoe bar
    W.add([cap((x - 0.48, 1.06, z), (x + 0.48, 1.06, z), 0.025)], '#c49464', 'wood', res=.30)
    W.box((x, 0.16, z), (0.88, 0.05, 0.08), '#c49464', 'wood')
    # Cute decorative tiny blue hat hook / folded scarf beside the raincoat
    W.add([ell((x - 0.25, 0.90, z), 0.07, 0.12, 0.05)], '#4a88a6', 'prop', res=.28)
    W.block(x, z, 0.52, 0.22)
    W.clear(x - 0.58, x + 0.58, z - 0.30, z + 0.30)


def garden_bush(x, z, s=0.45, fl='#f29eb6'):
    shr(W, x, z, s, fl=fl)


# ═════ a · Cổng nhà Én có giàn hoa leo, hộp thư xanh (Trang 1)
W.zone('a')
# Charming cream cottage behind the flower pergola gate
W.house(-0.25, -5.35, w=5.2, d=2.7, wh=2.12, rh=3.24, axis='x',
        wall=('clapboard', '#f7f1e6'), roof=('curvedtile', CO), ridge='#94526c', base='#e6dcc8')
W.door(-0.25, -5.35, 0.88, 1.84, BL)
W.window(-1.72, 1.28, -5.35, 0.68, 0.82, shutters=TE, glow=True)
W.window(1.22, 1.28, -5.35, 0.68, 0.82, shutters=TE, glow=True)
W.flowerbox(-1.72, 0.78, -5.22, 0.88)
W.flowerbox(1.22, 0.78, -5.22, 0.88)

# Stone front entry walkway leading from the gate up to the house
W.paving(-1.75, 1.75, -4.10, -0.05, 'paving', '#f3ece0')

# Hero flower pergola gate (`giàn hoa leo`) + crisp sign
flower_trellis_gate(0.0, -2.55, w=3.2, h=2.24)
W.sign('NHÀ ÉN', (0.0, 2.38, -2.38), 1.05, 0.28, bg=BL, fg=CR)

# Low white/cream picket fences flanking the gate
W.fence(-5.8, -2.55, -1.78, -2.55, 'picket', CR)
W.fence(1.78, -2.55, 5.8, -2.55, 'picket', CR)

# Hero blue mailbox right outside the gate post
blue_mailbox(2.42, -1.86)

# Cozy entryway garden table shifted slightly right so raincoat, mug, and backpack are all clearly visible
TX, TZ, TH = 0.22, -1.68, 0.50
W.table(TX, TZ, 1.42, 0.54, TH, id='bancong', col='#d8a878')
W.box((TX, TH + 0.006, TZ), (1.10, 0.012, 0.38), '#458a88', 'trim')
W.box((TX, TH + 0.010, TZ), (1.02, 0.012, 0.32), '#d8eef2', 'trim')
W.mark('aomuaspot', TX - 0.38, TH + 0.016, TZ + 0.04)
W.mark('capspot', TX + 0.32, TH + 0.016, TZ + 0.02)
W.mark('cafespot_a', TX - 0.04, TH + 0.016, TZ - 0.14)

# Zone A rich garden dressing (4 depth layers, leaving path z ∈ [0.3, 1.0] clear)
W.bench(-2.65, -2.02, 1.18, BL, back=True)
pt(W, -2.05, -0.78, 0.19, 0.30, BL, fl='#ffd85a')
pt(W, 2.02, -0.78, 0.19, 0.30, TE, fl='#f29eb6')
pt(W, -3.55, -0.95, 0.18, 0.28, '#d98a5c', fl='#f29eb6')
pt(W, 3.45, -1.10, 0.18, 0.28, BL, fl='#fff4dc')
garden_bush(-3.95, -1.75, 0.48, fl='#f29eb6')
garden_bush(3.85, -1.75, 0.48, fl='#fff4dc')
garden_bush(-4.85, -1.65, 0.44, fl='#ffd85a')
garden_bush(4.95, -1.60, 0.44, fl='#f29eb6')
W.lamp(-3.25, -1.45, 1.85, '#416f88')
W.lamp(3.35, -1.45, 1.85, '#416f88')
bike(W, -4.15, 0.0, -3.35, 0.85, col='#e8604c', yaw=12)
W.tree(-4.65, -3.85, 1.02, 'round')
W.tree(4.45, -3.85, 0.98, 'round')
# Neighboring mint house far left for cozy street continuity
W.house(-6.4, -5.8, w=3.1, d=2.5, wh=2.0, rh=3.15, wall=('plaster', '#d8ece6'), roof=('tiles', '#5f96aa'), ridge='#3c80a6')
W.window(-6.4, 1.15, -5.8, 0.68, 0.72, shutters=CO, glow=True)
# Connection A <-> B dressing behind the walkway
W.bench(5.9, -1.85, 1.25, '#c49464', back=True)
W.lamp(5.9, -2.55, 1.9, '#416f88')
garden_bush(6.3, -1.15, 0.42, fl='#f29eb6')


# ═════ b · Con đường gạch ướt mưa phùn, mái hiên cổng trường, dù màu (Trang 2, 3, 4)
W.zone('b')
# Damp cool-tinted brick paving plaza connecting school gate to the sidewalk
W.paving(-5.6, 5.6, -4.4, -0.05, 'paving', '#d8e4ec', y=0.012)
# Soft rain puddles shimmering on the damp brick walkway
puddle(-2.15, -0.82, 0.62, 0.25)
puddle(1.65, -0.78, 0.56, 0.24)
puddle(3.65, -0.92, 0.48, 0.22)
puddle(-3.75, -1.05, 0.46, 0.20)

# School gate building with cool slate-blue curved tile roof; two wide clean windows (zero shutter overlap with door!)
W.house(0.0, -5.40, w=6.4, d=2.8, wh=2.24, rh=3.48, axis='x',
        wall=('plaster', '#fdfaf2'), roof=('curvedtile', '#4a88a6'), ridge='#3c6882', base='#d8d4c8')
W.window(-1.84, 1.32, -5.40, 0.88, 0.88, shutters=TE, glow=True)
W.window(1.84, 1.32, -5.40, 0.88, 0.88, shutters=TE, glow=True)
W.door(0.0, -5.40, 0.92, 1.88, CO)
W.flowerbox(-1.84, 0.78, -5.26, 1.25)
W.flowerbox(1.84, 0.78, -5.26, 1.25)

# Welcoming open rain-shelter awning (`mái hiên cổng trường`) over z = -3.45..-2.18 with sign mounted cleanly on front edge
W.awning(0.0, 2.22, -2.95, 5.2, d=1.35, c0=BL, c1=CR, drop=0.28, n=10)
W.sign('CỔNG TRƯỜNG', (0.0, 2.34, -2.20), 1.68, 0.28, bg=TE, fg=CR)
for sx in (-2.42, 2.42):
    W.box((sx, 1.06, -2.35), (0.11, 2.12, 0.11), '#8e6656', 'wood')
    W.block(sx, -2.35, 0.16, 0.16)
    W.clear(sx - 0.25, sx + 0.25, -2.6, -2.1)

# Colorful suspended umbrellas hanging slightly lower so kids see them clearly beneath the striped awning
hanging_umbrella_row(-1.82, 1.82, 1.78, -2.52, cols=('#e86e5c', '#f2b84c', '#4a88a6', '#f29eb6'))

# Decorative umbrella stand tucked neatly by the left awning post (clear of duxanh)
deco_umbrella_stand(-2.18, -2.18)

# Cozy wooden bench under the school awning + clue inspection table
W.bench(1.20, -2.02, 1.36, BL, back=True)
W.clear(0.42, 1.98, -2.42, -1.62)

BX, BZ, BH = -0.78, -1.78, 0.46
W.table(BX, BZ, 1.18, 0.50, BH, id='banra', col='#c8986c')
W.box((BX, BH + 0.006, BZ), (0.90, 0.012, 0.36), '#3c80a6', 'trim')
W.box((BX, BH + 0.010, BZ), (0.82, 0.012, 0.30), '#e8f4f8', 'trim')
W.mark('capspot_b', BX - 0.32, BH + 0.016, BZ + 0.02)
W.mark('aomuaspot_b', BX + 0.08, BH + 0.016, BZ + 0.06)
W.mark('giayspot', BX + 0.40, BH + 0.016, BZ - 0.02)

# Marks for the colorful umbrellas in Scene 4 tap game (well clear of path z ∈ [0.3, 1.0])
W.mark('duhongspot', 2.08, 0.015, -1.24)
W.mark('duxanhspot', -1.88, 0.015, -1.24)

# Flanking garden fences, lamps, flower pots, spring blossom trees
W.fence(-5.8, -2.45, -2.75, -2.45, 'picket', '#eef2f6')
W.fence(2.75, -2.45, 5.8, -2.45, 'picket', '#eef2f6')
pt(W, -3.15, -0.72, 0.19, 0.30, BL, fl='#f29eb6')
pt(W, 3.15, -0.72, 0.19, 0.30, TE, fl='#ffd85a')
pt(W, -4.45, -1.18, 0.18, 0.28, '#d98a5c', fl='#fff4dc')
pt(W, 4.35, -1.18, 0.18, 0.28, BL, fl='#f29eb6')
garden_bush(-3.85, -1.85, 0.45, fl='#fff4dc')
garden_bush(3.85, -1.85, 0.46, fl='#f29eb6')
W.lamp(-3.25, -2.05, 1.92, '#416f88')
W.lamp(3.35, -2.05, 1.92, '#416f88')
W.tree(-4.9, -3.85, 1.00, 'round')
W.tree(4.95, -3.85, 1.02, 'round')
# School bulletin board far right
W.add([cap((3.85 + s * 0.38, 0, -2.85), (3.85 + s * 0.38, 1.28, -2.85), 0.036) for s in (-1, 1)], '#a8745a', 'wood', res=.30)
W.box((3.85, 0.96, -2.85), (0.88, 0.56, 0.06), BL, 'wood')
W.box((3.85, 0.96, -2.815), (0.78, 0.46, 0.02), '#fff8e8', 'trim')
W.box((3.65, 1.00, -2.802), (0.22, 0.18, 0.01), '#a8d8f0', 'trim')
W.box((4.02, 0.92, -2.802), (0.24, 0.20, 0.01), '#f8c8a0', 'trim')
W.block(3.85, -2.85, 0.48, 0.14)
# Connection B <-> C greenery & bench
W.bench(5.9, -1.85, 1.22, TE, back=True)
W.lamp(5.9, -2.55, 1.88, '#416f88')
garden_bush(6.35, -1.18, 0.44, fl='#ffd85a')


# ═════ c · Hiên nhà Cốm ấm áp, giá treo áo mưa (Trang 5)
W.zone('c')
# Cozy open warm porch with sleek shed roof so dusk sky shows wide & ZERO beam clipping
RX3, RZ3, RW3, RD3, RH3 = 0.0, -0.45, 5.6, 2.65, 2.08
ZB3 = RZ3 - RD3 + 0.04
W.room(RX3, RZ3, w=RW3, d=RD3, h=RH3,
       wall=('clapboard', '#f7efe0'),
       floor=('deck', '#f2dec2'),
       roof=('curvedtile', CO),
       rtype='shed', side=0.38, oh=0.32, beam=CR)

# Back wall rich lived-in dressing (8+ items, NO interior shutters so zero overlap with door/pictures!)
W.door(-0.08, ZB3 - 0.02, 0.86, 1.82, BL)
W.window(-1.60, 1.32, ZB3 - 0.02, 0.86, 0.80, glow=True)
W.window(1.50, 1.32, ZB3 - 0.02, 0.86, 0.80, glow=True)
W.curtain(-1.60, 1.32, ZB3 + 0.02, 0.96, 0.84, col='#f2b8a8', col2=CR)
W.curtain(1.50, 1.32, ZB3 + 0.02, 0.96, 0.84, col='#c4b6e4', col2=CR)
W.picture(-0.84, 1.48, ZB3, 0.34, 0.26, 'hill')
W.picture(0.68, 1.48, ZB3, 0.34, 0.26, 'star')
W.clock(0.68, 1.86, ZB3, 0.11, LA)
W.wallshelf(-2.30, 1.24, ZB3, 0.44, 'plants')
W.wallshelf(2.26, 1.24, ZB3, 0.44, 'books')
hangpot(W, -2.06, 1.98, -1.05, fl='#f29eb6', c='#e08a5c', r=0.13, drop=0.28)
hangpot(W, 2.06, 1.98, -1.05, fl='#ffd85a', c='#4a88a6', r=0.13, drop=0.28)

# Hero wooden raincoat drying rack on left porch (`giá treo áo mưa`)
# treospot lowered so wooden hanger hook sits right ON the y=1.06 drying rod and coat hangs cleanly down!
coat_rack(-1.92, -1.82)
W.mark('treospot', -1.92, 0.38, -1.80)

# Cozy low evening porch table (center-right) with coffee cup & Sổ Thám Tử
PX, PZ, PH = 0.78, -1.68, 0.50
W.table(PX, PZ, 1.38, 0.58, PH, id='banhien', col='#c89668')
W.box((PX, PH + 0.006, PZ), (1.00, 0.012, 0.40), LA, 'trim')
W.box((PX, PH + 0.010, PZ), (0.90, 0.012, 0.32), '#ede6fa', 'trim')
W.mark('sothamtu', PX + 0.18, PH + 0.016, PZ - 0.02)
W.mark('cafespot_c', PX - 0.36, PH + 0.016, PZ + 0.06)

# Warm glowing table lamp on porch desk corner
W.add(lathe([(.065, 0), (.038, .03), (.018, .06), (.018, .17)], (PX + 0.52, PH + 0.01, PZ - 0.16)), '#f2b84c', res=.35)
W.add(lathe([(.125, 0), (.075, .14), (0, .14)], (PX + 0.52, PH + 0.15, PZ - 0.16)), '#f2a494', res=.4)
W.add(ell((PX + 0.52, PH + 0.16, PZ - 0.16), .085, .04, .085), '#ffeaa0', 'glow', res=.3)

# Warm rugs & hanging porch lamps (soft glow for dusk!)
W.rug(-0.08, -1.08, 3.8, 1.38, '#5a80b0', '#fff4dc', '#e47e68')
hang(-1.18, 1.92, -1.52, YE, 0.24)
hang(0.92, 1.92, -1.52, '#f6cc70', 0.24)

# Right toy/shoe chest & porch steps dressing
W.box((2.32, 0.18, -1.68), (0.44, 0.34, 0.36), BL, 'wood')
W.box((2.32, 0.38, -1.68), (0.48, 0.06, 0.40), '#f6e2c0', 'trim')
W.block(2.32, -1.68, 0.25, 0.20)
pt(W, -3.20, -0.58, 0.20, 0.32, BL, fl='#ffd85a')
pt(W, 3.25, -0.58, 0.20, 0.32, LA, fl='#f29eb6')
garden_bush(-4.05, -1.48, 0.46, fl='#fff4dc')
garden_bush(4.15, -1.48, 0.46, fl='#f29eb6')
W.fence(-5.6, -2.25, -3.25, -2.25, 'picket', CR)
W.fence(3.25, -2.25, 6.0, -2.25, 'picket', CR)
# Distant supermarket signpost & cute awning pennant toward the right (foreshadowing ch04: "bay vụt về phía siêu thị")
W.house(6.8, -5.8, w=3.2, d=2.4, wh=2.0, rh=3.1, wall=('plaster', '#eef4fa'), roof=('tiles', BL), ridge='#2f5e78')
W.awning(6.8, 1.65, -4.55, 2.6, d=0.65, c0='#e8604c', c1=CR, drop=0.22, n=6)
W.sign('SIÊU THỊ', (5.45, 1.98, -3.95), 1.18, 0.30, bg='#e8604c', fg=CR, post=True)
W.tree(-4.85, -3.75, 1.02, 'round')
W.tree(4.75, -4.15, 0.96, 'round')
W.lamp(-3.45, -1.85, 1.85, '#416f88')
W.lamp(3.55, -1.85, 1.85, '#416f88')

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
