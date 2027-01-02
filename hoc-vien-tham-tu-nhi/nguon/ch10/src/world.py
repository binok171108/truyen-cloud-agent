# Chương 10 · Bị Trêu Chọc Ở Sân Chơi.
# a: Sân chơi cầu trượt đỏ xanh, xích đu Chủ nhật (x -12)
# b: Băng ghế dưới tán cây bàng (x 0)
# c: Góc gặp Ba gần cổng sân chơi (x 12)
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
    seed=110,
    path='paving',
    theme_over=dict(
        ground=['#8ab664', '#a2cc72', '#7ba45a'],
        grass=['#bcd880', '#94c068', '#6ea45c', '#4e8a58'],
        leaf=['#488a62', '#6ab066', '#92ca76', '#bedc96'],
        flowers=dict(pink=1.1, daisy=1.2, butter=1.1, blue=0.8, lavender=0.7),
    ),
)
track(W)
small(W, 1.0)

CR, BL, TE, CO, YE, BR, SL = '#fffaf0', '#3e84ae', '#458a88', '#e47260', '#f0be50', '#b88b64', '#5c6d86'


def stone_bench(x, z, w=1.42, yaw=0, col='#f0eae0', leg='#cec6b8'):
    """Warm cream park stone bench with gentle backrest and rounded slabs."""
    y = W._floor(x, z)
    W.add([
        box((0, .43, 0), w / 2, .048, .22, .016),
        box((0, .74, -.19), w / 2, .16, .038, .014, (-8, 0, 0)),
        box((-w / 2 + .12, .56, -.02), .045, .045, .20, .012),
        box((w / 2 - .12, .56, -.02), .045, .045, .20, .012),
    ], col, 'stone', at=(x, y, z), yaw=yaw, res=.4)
    W.add([
        box((s * (w / 2 - .18), .20, 0), .09, .20, .18, .014) for s in (-1, 1)
    ] + [
        box((s * (w / 2 - .18), .58, -.18), .05, .18, .04, .010) for s in (-1, 1)
    ], leg, 'stone', at=(x, y, z), yaw=yaw, res=.35)
    W.clear(x - w / 2 - .10, x + w / 2 + .10, z - .32, z + .32)
    W.block(x, z, w / 2 + .04, .28, yaw)


def cay_bang(x, z, s=1.0):
    """Wide horizontal tropical almond (cây bàng) shade tree with layered leafy crown."""
    y = W.h(W.x0 + x, z)
    W.add(
        [cyl((x, y - .08, z), (x + .03 * s, y + 1.55 * s, z), .23 * s, .15 * s, n=12)]
        + [cap((x + .02 * s, y + 1.38 * s, z), (x + dx * s, y + dy * s, z + dz * s), .095 * s, .048 * s)
           for dx, dy, dz in (
               (-1.35, 2.02, .12), (1.38, 2.04, .08), (-0.75, 2.28, -.52),
               (0.82, 2.26, -.46), (0.04, 2.48, -.20), (-0.52, 2.08, .44), (0.56, 2.10, .42),
           )],
        lambda P, n: mix('#84665a', '#ba967a', ss(n[:, 0] * -.4 + n[:, 2] * .5, -.3, .8)),
        'wood', res=.45,
    )
    # Layered umbrella canopy billboards (worldlib positions billboard center at y_arg + 2.15 * scale)
    tier = [
        (-1.42, 2.28, .12, .94), (1.42, 2.30, .06, .96),
        (-.56, 2.42, -.14, 1.05), (.62, 2.44, -.12, 1.02),
        (0.0, 2.86, -.08, 1.18), (-.92, 2.74, .22, .88), (.94, 2.76, .20, .86),
    ]
    for dx, dy, dz, q in tier:
        qs = q * s * 0.90
        W.trees.append((W.x0 + x + dx * s, y + dy * s - 2.15 * qs, z + dz * s, qs))
    # Stone curb ring around trunk
    for k in range(10):
        a = k * (2 * math.pi / 10)
        W.add(box((x + math.cos(a) * .50 * s, y + .08, z + math.sin(a) * .46 * s),
                  .14 * s, .08, .08 * s, .02, (0, -math.degrees(a), 0)),
              ['#ece6d8', '#d8d4c8'][k % 2], 'stone', res=.3)
    W.block(x, z, .52 * s)
    W.clear(x - .66 * s, x + .66 * s, z - .60 * s, z + .60 * s)


def playground_slide(x, z):
    """Sunday park red-coral and sky-blue slide tower with ladder and striped awning."""
    y = W._floor(x, z)
    # 4 cream-blue painted steel posts
    for sx in (-1, 1):
        for sz in (-1, 1):
            W.add([cap((x + sx * .44, y, z + sz * .38), (x + sx * .44, y + 1.66, z + sz * .38), .045)],
                  '#e8e2d4', 'trim', res=.32)
    # Platform deck
    W.box((x, y + 1.02, z), (.96, .08, .82), '#d6a474', 'wood')
    # Guard rails on back and front edges
    W.box((x, y + 1.32, z - .38), (.92, .05, .05), BL, 'trim')
    W.box((x, y + 1.24, z + .38), (.92, .04, .04), CO, 'trim')
    # Cute striped gable awning roof
    W.mesh([(x - .56, y + 1.66, z + .48), (x + .56, y + 1.66, z + .48),
            (x + .56, y + 1.66, z - .48), (x - .56, y + 1.66, z - .48),
            (x, y + 2.02, z + .48), (x, y + 2.02, z - .48)],
           [(0, 4, 5, 3), (1, 2, 5, 4)], CO, 'roof', 'curvedtile')
    W.box((x, y + 2.02, z), (.10, .06, .98), YE, 'trim')
    # Wide coral-red chute sloping right-front
    W.add([box((0, 0, 0), .84, .045, .28, .016, (0, 0, -35))], CO, 'trim', at=(x + 1.08, y + .56, z + .02), res=.38)
    for sz in (-.27, .27):
        W.add([box((0, .075, sz), .84, .06, .032, .012, (0, 0, -35))], BL, 'trim', at=(x + 1.08, y + .56, z + .02), res=.32)
    # Landing bumper block at bottom of chute
    W.box((x + 1.72, y + .06, z + .02), (.34, .10, .62), '#e8d8bc', 'stone')
    # Ladder on left side
    for sz in (-.24, .24):
        W.add([cap((x - .94, y, z + sz), (x - .46, y + 1.02, z + sz), .036)], BL, 'trim', res=.3)
    for k in range(5):
        t = (k + 0.5) / 5.0
        W.box((x - .94 + t * .48, y + .06 + t * .94, z), (.055, .04, .48), YE, 'trim')
    W.clear(x - 1.08, x + 1.98, z - .56, z + .56)
    W.block(x + .38, z, 1.48, .50)


def swing_set(x, z):
    """Sky-blue & coral two-seat A-frame playground swing set (one seat softly forward)."""
    y = W._floor(x, z)
    hw, top_y, leg_z = 1.24, 1.88, 0.72
    # Left & right A-frames
    for sx in (-1, 1):
        bx = x + sx * hw
        for sz in (-1, 1):
            W.add([cap((bx, y, z + sz * leg_z), (bx, y + top_y, z), .045)], BL, 'trim', res=.32)
        W.add([cap((bx, y + .86, z - .38), (bx, y + .86, z + .38), .032)], CR, 'trim', res=.28)
        W.add([ball((bx, y + top_y + .02, z), .065)], YE, 'trim', res=.26)
    # Crossbar
    W.add([cap((x - hw - .08, y + top_y, z), (x + hw + .08, y + top_y, z), .052)], CO, 'trim', res=.32)
    # Swing seat 1 (left, resting)
    sx1, sy1, sz1 = x - .52, y + .48, z
    for ox in (-.20, .20):
        W.add([cap((sx1 + ox, y + top_y, z), (sx1 + ox, sy1 + .03, sz1), .015)], SL, 'trim', res=.22)
    W.box((sx1, sy1, sz1), (.44, .048, .22), YE, 'trim')
    # Swing seat 2 (right, gently swung forward!)
    sx2, sy2, sz2 = x + .52, y + .56, z + .24
    for ox in (-.20, .20):
        W.add([cap((sx2 + ox, y + top_y, z), (sx2 + ox, sy2 + .03, sz2), .015)], SL, 'trim', res=.22)
    W.add([box((0, 0, 0), .22, .025, .11, .010, (-12, 0, 0))], CO, 'trim', at=(sx2, sy2, sz2), res=.3)
    W.clear(x - hw - .18, x + hw + .18, z - leg_z - .14, z + leg_z + .14)
    W.block(x, z, hw + .12, leg_z + .08)


def seesaw(x, z):
    """Low cheerful sunny-yellow and teal seesaw between slide and swings."""
    y = W._floor(x, z)
    W.add([
        cap((x - .12, y, z - .16), (x, y + .34, z), .04),
        cap((x + .12, y, z - .16), (x, y + .34, z), .04),
        cap((x - .12, y, z + .16), (x, y + .34, z), .04),
        cap((x + .12, y, z + .16), (x, y + .34, z), .04),
    ], BL, 'trim', res=.28)
    W.add([box((0, 0, 0), .76, .035, .11, .012, (0, 0, 10))], YE, 'trim', at=(x, y + .36, z), res=.34)
    for sx, sy in ((-.62, .25), (.62, .47)):
        W.box((x + sx, y + sy + .03, z), (.24, .05, .24), CO if sx < 0 else TE, 'trim')
        W.add([ring((x + sx * .72, y + sy + .11, z), .058, .014, axis='z', n=14, a0=0, a1=180)], CR, 'trim', res=.24)
    W.clear(x - .90, x + .90, z - .34, z + .34)
    W.block(x, z, .82, .26)


def park_bin(x, z):
    """Tidy teal-and-cream cylindrical park waste bin."""
    y = W._floor(x, z)
    W.cyl((x, y, z), .16, .46, TE, r2=.18, prof='trim')
    W.cyl((x, y + .46, z), .19, .06, CR, prof='trim')
    W.cyl((x, y + .50, z), .12, .05, '#5a6c7e', prof='trim')
    W.clear(x - .22, x + .22, z - .22, z + .22)
    W.block(x, z, .20)


# ═════ a · Sân chơi cầu trượt đỏ xanh, xích đu Chủ nhật (Trang 1 & Trang 2)
W.zone('a')
# Warm Sunday park paving plaza well back of running lane z in [0.3, 1.0]
W.paving(-3.9, 3.9, -4.65, -0.45, 'paving', '#f0e2c8')
# Low decorative stone edge along the back and sides of play plaza
for bx in np.linspace(-3.6, 3.6, 13):
    W.box((bx, 0.05, -4.66), (0.50, 0.10, 0.14), '#dcd4c4', 'stone')

# Hero playground equipment: Slide left, Seesaw center-back, Swing right
playground_slide(-2.22, -3.55)
seesaw(0.18, -3.52)
swing_set(2.12, -3.58)

# Park sign behind the gap between slide & seesaw
W.sign('Sân Chơi', (-0.05, 1.98, -4.85), 1.48, 0.38, bg=BL, fg=CR, edge=CO, post=True)

# Stone bench on far right edge where Ba sits/stands reading the Sunday newspaper (t1.l1)
stone_bench(3.15, -2.02, w=1.32, yaw=-18)
W.mark('bench_a', 3.15, 0.48, -1.96)
W.mark('ball_a', 1.48, 0.015, -1.48)

# Park perimeter dressing & connecting stretch toward Zone b
W.fence(-5.6, -4.8, -1.2, -4.8, col='#e6dcc8')
W.fence(1.2, -4.8, 5.8, -4.8, col='#e6dcc8')
W.fence(4.4, -2.9, 6.2, -2.9, col='#e6dcc8')
W.lamp(-3.65, -1.95, 2.02, SL)
W.lamp(3.75, -2.65, 2.02, SL)
park_bin(3.85, -1.45)

pt(W, -3.55, -0.78, 0.20, 0.28, BL, fl='#ffd85a')
pt(W, 3.72, -0.78, 0.20, 0.28, CO, fl='#f29eb6')
shr(W, -4.45, -1.42, 0.48, fl='#fff0b0')
shr(W, -4.15, -3.35, 0.44, fl='#f8c0d0')
shr(W, 4.65, -1.52, 0.46, fl='#b8e0f0')
shr(W, 5.25, -3.55, 0.48, fl='#f8c0d0')
W.rock(-4.65, -2.45, 0.28, '#dcd6c8', 0.65)
W.rock(4.95, -2.18, 0.24, '#e0d8c8', 0.62)

# Soft far village layer (layer 4) so horizon feels alive & Vietnamese
W.tree(-5.6, -4.2, 1.04)
W.tree(-2.6, -6.4, 0.92)
W.tree(4.4, -5.8, 1.02)
W.house(-6.4, -7.2, w=3.2, d=2.6, wh=2.0, rh=3.2, wall=('plaster', '#f4ece0'), roof=('curvedtile', '#e0846c'), ridge='#b46052')
W.window(-6.4, 1.15, -7.2, 0.72, 0.72, shutters=TE, glow=True)
# Connecting stretch a<->b (world x = -7..-4.5 -> local a +5..+7.5)
W.tree(5.9, -4.4, 0.96)
bike(W, 5.55, 0, -2.25, s=0.92, col=CO, yaw=18)


# ═════ b · Băng ghế dưới tán cây bàng (Trang 3 & Trang 4)
W.zone('b')
W.paving(-3.8, 3.8, -3.95, -0.45, 'paving', '#f0e2c8')
for bx in np.linspace(-3.5, 3.5, 13):
    W.box((bx, 0.05, -3.96), (0.50, 0.10, 0.14), '#dcd4c4', 'stone')

# Hero tropical almond tree (cây bàng) shading the bench zone — offset slightly back-left for clean faces & sky
cay_bang(-0.65, -3.22, s=0.96)

# Two benches: resting bench left (near Tí in Scene 3), Ba's listening bench right (Scene 4 t4.l5)
stone_bench(-2.15, -2.35, w=1.28, yaw=14)
stone_bench(2.15, -2.18, w=1.38, yaw=-14)
W.mark('bench_b', 2.15, 0.48, -2.12)
W.mark('ba_paper_spot', 2.48, 0.48, -2.16)

# Cute park noticeboard behind left fence
NX, NZ = -3.35, -3.35
W.add([cap((NX + s * 0.42, 0, NZ), (NX + s * 0.42, 1.38, NZ), 0.038) for s in (-1, 1)], '#a87c5c', 'wood', res=.32)
W.box((NX, 1.02, NZ), (0.94, 0.60, 0.07), BL, 'wood')
W.box((NX, 1.02, NZ + 0.038), (0.84, 0.50, 0.02), '#fff8e8', 'trim')
W.box((NX - 0.20, 1.06, NZ + 0.050), (0.24, 0.20, 0.01), '#a8d8f0', 'trim')
W.box((NX + 0.20, 0.98, NZ + 0.050), (0.24, 0.22, 0.01), '#f6c8a8', 'trim')
W.block(NX, NZ, 0.52, 0.14)

# Park lamps & perimeter fences
W.fence(-5.8, -4.3, -1.6, -4.3, col='#e6dcc8')
W.fence(1.6, -4.3, 5.8, -4.3, col='#e6dcc8')
W.fence(-5.8, -2.9, -4.0, -2.9, col='#e6dcc8')
W.fence(4.2, -2.9, 6.2, -2.9, col='#e6dcc8')
W.lamp(-3.55, -2.02, 2.02, SL)
W.lamp(3.55, -2.05, 2.02, SL)
park_bin(3.75, -1.18)

# Flower beds, pots & boulders
pt(W, -3.52, -0.78, 0.20, 0.28, TE, fl='#f29eb6')
pt(W, 3.68, -0.74, 0.20, 0.28, BL, fl='#ffd85a')
shr(W, -4.42, -1.48, 0.48, fl='#f8c0d0')
shr(W, -2.65, -3.35, 0.44, fl='#fff0b0')
shr(W, 1.15, -3.48, 0.44, fl='#f8c0d0')
shr(W, 3.05, -3.42, 0.42, fl='#b8e0f0')
shr(W, 4.55, -1.55, 0.46, fl='#fff0b0')
W.rock(-4.35, -2.35, 0.26, '#e0d8c8', 0.65)
W.rock(4.78, -2.25, 0.28, '#d8d4c8', 0.60)

# Connecting stretch b<->c (world x = 4.5..7.5)
W.tree(-4.8, -4.4, 0.96)
W.tree(5.4, -4.2, 0.98)
W.house(-3.6, -7.8, w=3.2, d=2.5, wh=2.0, rh=3.2, wall=('plaster', '#eef4f6'), roof=('tiles', '#5c94aa'), ridge='#447488')
W.window(-3.6, 1.15, -7.8, 0.72, 0.72, shutters=TE, glow=True)
W.house(4.2, -7.6, w=3.0, d=2.4, wh=1.9, rh=3.1, wall=('plaster', '#f8f0e2'), roof=('curvedtile', '#e0846c'), ridge='#b46052')
W.window(4.2, 1.10, -7.6, 0.68, 0.68, shutters=BL, glow=True)
bike(W, 5.25, 0, -2.18, s=0.92, col=YE, yaw=-15)


# ═════ c · Góc gặp Ba gần cổng sân chơi (Trang 5, hoàng hôn ấm áp)
W.zone('c')
W.paving(-3.9, 3.9, -4.55, -0.45, 'paving', '#efe0c6')
for bx in np.linspace(-3.6, 3.6, 13):
    W.box((bx, 0.05, -4.56), (0.50, 0.10, 0.14), '#dcd4c4', 'stone')

# Charming Park Entrance Gate Archway centered back
GX, GZ = -0.35, -4.35
for sx in (-1, 1):
    px = GX + sx * 1.65
    W.box((px, 1.05, GZ), (0.42, 2.10, 0.42), '#f2ece0', 'stone')
    W.box((px, 0.20, GZ), (0.50, 0.40, 0.50), '#d4ccc0', 'stone')
    W.box((px, 2.18, GZ), (0.56, 0.16, 0.56), CO, 'roof')
    W.lantern(px, 2.38, GZ + 0.26, r=0.10, col='#f0be50')
    W.block(px, GZ, 0.28, 0.28)
# Gate arch crossbar & hanging lanterns
W.box((GX, 2.02, GZ), (3.42, 0.14, 0.24), '#a87c5a', 'wood')
W.box((GX, 2.18, GZ), (3.62, 0.10, 0.30), BL, 'trim')
W.sign('Công Viên', (GX, 2.40, GZ + 0.08), 1.62, 0.38, bg=CO, fg=CR, edge=YE, post=False)
# Warm hanging festoon lanterns across gate
for lx in (-0.98, 0.0, 0.98):
    W.lantern(GX + lx, 1.84, GZ + 0.14, r=0.08, col='#f48a72' if lx == 0 else '#f2c45a')
# Side fences connecting gate pillars
W.fence(-5.6, GZ, GX - 1.92, GZ, col='#e6dcc8')
W.fence(GX + 1.92, GZ, 5.8, GZ, col='#e6dcc8')

# Flat painted play-circle pad in open plaza for fair-turn ball passing (t5.l4)
W.add([cyl((-0.35, 0.012, -1.25), (-0.35, 0.022, -1.25), 1.24, 1.22, n=28)], '#f8edd8', 'stone', res=.4)
W.add([ring((-0.35, 0.024, -1.25), 1.22, 0.022, axis='y', n=28)], '#6ea8c4', 'trim', res=.36)
W.mark('luotti', -0.96, 0.022, -0.92)
W.mark('ball_c', 0.28, 0.022, -0.90)

# Cozy wooden picnic/reading table on right side holding Sổ Thám Tử (t5.l6 & t5.l7)
TX, TZ, TH = 2.48, -1.96, 0.52
W.table(TX, TZ, 1.24, 0.64, TH, id='banso', col='#c89668')
W.box((TX, TH + 0.006, TZ), (0.86, 0.012, 0.40), BL, 'trim')
W.box((TX, TH + 0.010, TZ), (0.76, 0.012, 0.32), '#f2ece0', 'trim')
W.mark('sothamtu', TX - 0.06, TH + 0.016, TZ + 0.02)
# Cute glowing dusk lantern on corner of table
W.add(lathe([(.068, 0), (.042, .03), (.020, .06), (.020, .14)], (TX + 0.44, TH + 0.01, TZ - 0.16)), YE, res=.32)
W.add(ell((TX + 0.44, TH + 0.17, TZ - 0.16), .068, .078, .068), '#ffeaa0', 'glow', res=.28)

# Left bench & warm park street lamps
stone_bench(-2.62, -2.38, w=1.28, yaw=16)
W.lamp(-3.45, -1.95, 2.02, SL)
W.lamp(3.65, -2.42, 2.02, SL)
park_bin(3.72, -1.28)

pt(W, -3.55, -0.78, 0.20, 0.28, CO, fl='#fff0b0')
pt(W, 3.68, -0.74, 0.20, 0.28, BL, fl='#f29eb6')
shr(W, -4.45, -1.48, 0.46, fl='#f8c0d0')
shr(W, -2.35, -3.45, 0.42, fl='#fff0b0')
shr(W, 1.55, -3.42, 0.44, fl='#b8e0f0')
shr(W, 4.55, -1.52, 0.48, fl='#f8c0d0')
W.rock(-4.52, -2.42, 0.26, '#e0d8c8', 0.65)
W.rock(4.85, -2.32, 0.28, '#dcd4c4', 0.62)

# Distant cozy "Nhà sách nhỏ" cottage on right back where flying page heads in t5.l7!
W.house(5.45, -6.85, w=3.4, d=2.6, wh=2.05, rh=3.25, wall=('plaster', '#fff2dc'), roof=('curvedtile', '#e47e68'), ridge='#b45e50')
W.window(5.45, 1.18, -6.85, 0.82, 0.78, shutters=TE, glow=True)
W.door(4.45, -6.85, 0.70, 1.55, BL)
W.tree(-4.9, -4.2, 1.00)
W.tree(3.8, -5.6, 0.94)
W.tree(8.2, -5.2, 1.02)

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
