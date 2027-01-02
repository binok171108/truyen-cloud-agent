# Chương 5 · Vụ Án Chai Nước Lạ.
# a: Công viên 1 - góc sân chơi ghế đá, chai nước không nhãn (x -12)
# b: Luống cây quả đỏ cảnh báo, hàng rào thấp & ghế đá bên vườn (x 0)
# c: Bếp nhà Cốm sáng thoáng, bình nước lọc & bàn Sổ Thám Tử (x 12)
import sys, os, math
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))

from worldlib import *
from lite import *
from kitchen import fridge, tilewall, potrail, jars, bowl

W = World(
    CH_DIR,
    zones=dict(a=-12, b=0, c=12),
    theme='olive',
    seed=105,
    path='cobble',
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR, BL, TE, CO, YE, BR, PU = '#fffaf0', '#3c80a6', '#458a88', '#e8604c', '#f2b84c', '#a8785c', '#7a5cb8'


def big_tree(x, z, s=1.0, seed=15):
    """Shady park tree with spreading branches and low stone curb ring."""
    y = W.h(W.x0 + x, z)
    W.add(
        [cyl((x, y - .1, z), (x + .05 * s, y + 1.42 * s, z), .22 * s, .14 * s, n=14)]
        + [cap((x + .04 * s, y + 1.28 * s, z), (x + dx * s, y + 2.02 * s, z + dz * s), .10 * s, .05 * s)
           for dx, dz in ((-.92, .12), (.92, .05), (.06, -.46), (-.42, .36), (.52, .32))],
        lambda P, n: mix('#7c6466', '#b89a82', ss(n[:, 0] * -.5 + n[:, 2] * .5, -.3, .8)),
        'wood', res=.48,
    )
    for dx, dy, dz, q in ((-1.05, 2.12, .05, .96), (1.02, 2.14, .0, .94), (0, 2.48, -.12, 1.12), (-.46, 2.26, .28, .82), (.52, 2.30, .28, .82)):
        qs = q * s * .92
        W.trees.append((W.x0 + x + dx * s, y + dy * s - 2.15 * qs, z + dz * s, qs))
    for k in range(10):
        a = k * (2 * math.pi / 10)
        W.add(box((x + math.cos(a) * .48 * s, y + .08, z + math.sin(a) * .44 * s),
                  .13 * s, .08, .075 * s, .02, (0, -math.degrees(a), 0)),
              ['#ece6d8', '#d8d4c8'][k % 2], 'stone', res=.3)
    W.block(x, z, .48 * s)
    W.clear(x - .62 * s, x + .62 * s, z - .58 * s, z + .58 * s)


def stone_bench(x, z, w=1.42, yaw=0):
    """Park stone bench with soft cream seat slab, backrest and sculpted side legs."""
    y = W._floor(x, z)
    W.add([
        box((0, .43, 0), w / 2, .048, .22, .016),
        box((0, .74, -.19), w / 2, .16, .038, .014, (-8, 0, 0)),
        box((-w / 2 + .12, .56, -.02), .045, .045, .20, .012),
        box((w / 2 - .12, .56, -.02), .045, .045, .20, .012),
    ], '#f0eae0', 'stone', at=(x, y, z), yaw=yaw, res=.4)
    W.add([
        box((s * (w / 2 - .18), .20, 0), .09, .20, .18, .014) for s in (-1, 1)
    ] + [
        box((s * (w / 2 - .18), .58, -.18), .05, .18, .04, .010) for s in (-1, 1)
    ], '#cfc8bc', 'stone', at=(x, y, z), yaw=yaw, res=.35)
    W.clear(x - w / 2 - .08, x + w / 2 + .08, z - .30, z + .30)
    W.block(x, z, w / 2 + .02, .25, yaw)


def red_berry_bush(x, z, s=1.0, show_mark=False):
    """Garden hedge bush studded with prominent coral-red warning berries on its front face."""
    y = W._floor(x, z)
    pts = [
        (0, .38 * s, 0, .54 * s, .38 * s, .38 * s),
        (-.40 * s, .28 * s, .06 * s, .36 * s, .28 * s, .30 * s),
        (.42 * s, .30 * s, .04 * s, .38 * s, .30 * s, .32 * s),
        (-.20 * s, .52 * s, -.08 * s, .34 * s, .28 * s, .28 * s),
        (.24 * s, .50 * s, -.10 * s, .32 * s, .26 * s, .26 * s),
    ]
    W.add(
        [ell((x + dx, y + dy, z + dz), rx, ry, rz) for dx, dy, dz, rx, ry, rz in pts],
        lambda P, n: mix('#447852', '#8eb468', ss(n[:, 1], -.2, .9)),
        'foliage', res=.45,
    )
    berry_pts = [
        (x - .48 * s, y + .34 * s, z + .34 * s), (x - .34 * s, y + .48 * s, z + .34 * s),
        (x - .20 * s, y + .30 * s, z + .40 * s), (x - .04 * s, y + .56 * s, z + .32 * s),
        (x + .12 * s, y + .44 * s, z + .39 * s), (x + .26 * s, y + .56 * s, z + .26 * s),
        (x + .36 * s, y + .38 * s, z + .36 * s), (x + .50 * s, y + .28 * s, z + .32 * s),
        (x - .54 * s, y + .24 * s, z + .28 * s), (x + .14 * s, y + .68 * s, z + .14 * s),
        (x - .24 * s, y + .64 * s, z + .18 * s), (x + .42 * s, y + .48 * s, z + .24 * s),
        (x - .08 * s, y + .24 * s, z + .42 * s), (x + .22 * s, y + .26 * s, z + .40 * s),
    ]
    W.add([ball(p, .054 * s) for p in berry_pts], '#e05044', 'prop', res=.28)
    W.add([ball((px + .04 * s, py - .03 * s, pz + .02 * s), .042 * s) for px, py, pz in berry_pts[::2]], '#c83e36', 'prop', res=.26)
    W.block(x, z, .66 * s, .42 * s)
    W.clear(x - .72 * s, x + .72 * s, z - .48 * s, z + .48 * s)
    if show_mark:
        W.mark('quadospot', x + .02, y + .34 * s, z + .46 * s)


def park_slide(x, z):
    """Cute pastel playground slide set far back in Zone A for clear park silhouette."""
    y = W._floor(x, z)
    # Tower posts & platform
    for sx in (-1, 1):
        for sz in (-1, 1):
            W.add([cap((x + sx * .34, y, z + sz * .30), (x + sx * .34, y + 1.38, z + sz * .30), .04)], '#e8e0cf', 'wood', res=.3)
    W.box((x, y + .88, z), (.76, .08, .66), '#d8a878', 'wood')
    # Little gable awning
    W.mesh([(x - .46, y + 1.38, z + .40), (x + .46, y + 1.38, z + .40), (x + .46, y + 1.38, z - .40), (x - .46, y + 1.38, z - .40),
            (x, y + 1.72, z + .40), (x, y + 1.72, z - .40)],
           [(0, 4, 5, 3), (1, 2, 5, 4)], '#e48a70', 'roof', 'curvedtile')
    # Chute sloping right-front
    W.add([box((0, 0, 0), .68, .04, .22, .012, (0, 0, -34))], '#f2c45a', 'trim', at=(x + .92, y + .48, z), res=.35)
    for sz in (-.22, .22):
        W.add([box((0, .06, sz), .68, .05, .025, .008, (0, 0, -34))], '#3c80a6', 'trim', at=(x + .92, y + .48, z), res=.3)
    # Ladder on left
    for k in range(4):
        W.box((x - .46 - k * .06, y + .18 + k * .20, z), (.06, .04, .42), '#458a88', 'trim')
    W.block(x + .35, z, 1.25, .45)


# ═════ a · Công viên 1 — góc sân chơi ghế đá, chai nước không nhãn (x = -12)
W.zone('a')
# Background park pavilion / kiosk keeping sky open and sign fully visible
W.house(-0.10, -5.85, w=4.4, d=2.4, wh=1.90, rh=2.92, axis='x',
        wall=('plaster', '#fdfaf2'), roof=('curvedtile', '#e47e68'), ridge='#b86258', base='#dcd4c4')
W.window(-1.40, 1.14, -5.85, 0.72, 0.68, shutters=BL)
W.window(1.20, 1.14, -5.85, 0.72, 0.68, shutters=BL)
W.door(-0.10, -5.85, 0.86, 1.62, TE)
W.awning(-0.10, 1.76, -4.64, 2.8, 0.52, c0='#f0826c', c1='#fffaf0', drop=0.18, n=7)
W.sign('Công Viên 1', (-0.10, 2.02, -4.55), 1.68, 0.34, bg=BL)
W.paving(-3.2, 3.6, -4.65, -3.35, 'paving', '#efe4d0')

# Playground slide far left
park_slide(-3.55, -3.65)

# Big shady park tree with mystery bottle mark right beneath its front-right root
big_tree(-1.82, -2.55, s=0.86, seed=11)
W.mark('chailaspot', -0.96, 0.015, -1.70)
W.add([ell((-0.96, 0.02, -1.70), 0.30, 0.025, 0.24)], '#94ae62', 'foliage', res=.28)

# Stone bench on the right where Mẹ reads her book
stone_bench(2.12, -2.28, w=1.42, yaw=-8)
W.mark('sachspot_a', 2.48, 0.49, -2.26)

# Cozy park details: lanterns/lamps, fence, flower beds, bunting
W.fence(-5.6, -2.95, -2.4, -2.95, col='#f0e6d2')
W.fence(2.8, -2.95, 5.5, -2.95, col='#f0e6d2')
W.lamp(-3.25, -2.55, 1.95, '#4c6678')
W.lamp(3.35, -2.45, 1.95, '#4c6678')
W.bunting((-3.20, 1.92, -2.58), (-1.45, 2.15, -2.55), n=6, sag=0.18)
pt(W, -2.95, -0.82, 0.20, 0.30, BL, fl='#ffd85a')
pt(W, 3.25, -0.78, 0.20, 0.30, TE, fl='#f29eb6')
shr(W, -4.35, -1.75, 0.48, fl='#fff0b0')
shr(W, -0.32, -2.88, 0.42, fl='#e6c8f4')
shr(W, 0.72, -2.94, 0.40, fl='#ffd88a')
# Peeking red-berry bush at far right edge of Zone A connecting toward Zone B (matches t1.c2!)
red_berry_bush(3.88, -2.12, s=0.72, show_mark=False)

# Transition props A -> B (local x = 4.6..7.6)
W.tree(5.45, -3.75, 0.96, 'round')
W.fence(5.55, -2.95, 7.65, -2.95, col='#ece0c8')
shr(W, 5.65, -1.72, 0.48, fl='#ffd88a')
shr(W, 6.72, -1.95, 0.44, fl='#e8c4f4')
W.lamp(6.25, -2.65, 1.85, '#4c6678')
W.rock(5.25, -0.72, 0.20, '#d8d4c8', 0.55)
# Far left edge beyond Zone A so camera never sees world border
W.tree(-5.6, -3.9, 1.05, 'round')
W.tree(-7.4, -4.6, 1.08, 'round')
W.fence(-8.4, -3.0, -5.6, -2.95, col='#f0e6d2')


# ═════ b · Luống cây quả đỏ cảnh báo, hàng rào thấp & ghế đá bên vườn (x = 0)
W.zone('b')
# Background garden trellis & cozy park storage cottage
W.house(0.55, -5.95, w=4.6, d=2.3, wh=1.95, rh=3.02, axis='x',
        wall=('plaster', '#eef4ea'), roof=('curvedtile', '#5f96aa'), ridge='#457488', base='#dcd4c4')
W.window(-0.75, 1.20, -5.95, 0.68, 0.66, shutters=CO)
W.window(1.85, 1.20, -5.95, 0.68, 0.66, shutters=CO)
W.door(0.55, -5.95, 0.84, 1.64, BR)
W.sign('Vườn Cây', (0.55, 2.22, -4.72), 1.48, 0.34, bg=TE)
W.paving(-2.8, 3.8, -4.65, -3.45, 'paving', '#f0e6d2')

# Raised garden bed framed by stones & LOW wooden fence
W.add([box((-1.20, 0.08, -2.20), 1.26, 0.09, 0.66, 0.02)], '#8f7258', 'dirt', res=.45)
for k in range(11):
    sx = -2.38 + k * 0.235
    W.add(box((sx, 0.11, -1.54), 0.11, 0.11, 0.08, 0.02), ['#ece6d8', '#dbd6ca'][k % 2], 'stone', res=.25)
W.fence(-2.54, -2.88, 0.14, -2.88, col='#f0e4ce')
W.fence(-2.54, -2.88, -2.54, -1.60, col='#f0e4ce')
W.fence(0.14, -2.88, 0.14, -1.96, col='#f0e4ce')

# Hero red-berry warning bush on the raised bed
red_berry_bush(-1.22, -2.20, s=1.08, show_mark=True)
shr(W, -1.98, -2.30, 0.36, fl='#f8d078')
shr(W, -0.44, -2.30, 0.34, fl='#e6c8f4')
# Warning sign right beside the red-berry bed
W.sign('Không hái!', (-2.38, 0.90, -1.86), 0.96, 0.28, bg='#d86452', fg=CR, edge='#8e5248', post=True)

# Neat low wooden park/picnic display table for safe vs unsafe sorting (t3.l5)
BX, BZ, BH = 0.88, -2.02, 0.46
W.table(BX, BZ, 1.48, 0.56, BH, id='banvuon', col='#d8a878', leg='#8e6656')
W.box((BX, BH + 0.006, BZ), (1.26, 0.012, 0.40), '#4a94b4', 'trim')
W.box((BX, BH + 0.010, BZ), (1.16, 0.012, 0.32), '#fff8ec', 'trim')
W.mark('hopsuaspot', BX - 0.48, BH + 0.016, BZ + 0.04)
W.mark('quachuoispot', BX + 0.00, BH + 0.016, BZ + 0.04)
W.mark('chailabspot', BX + 0.48, BH + 0.016, BZ + 0.04)

# Shaded stone bench on the right of Zone B (Scene 4: "Cả nhóm đến ghế đá")
stone_bench(2.92, -2.22, w=1.44, yaw=-6)
W.mark('tuimespot', 3.34, 0.49, -2.20)
W.mark('sachspot_b', 2.56, 0.49, -2.22)
big_tree(4.24, -2.62, s=0.80, seed=21)

# Side garden props & bunting
W.lamp(-3.05, -2.35, 1.92, '#4c6678')
W.lamp(1.88, -2.72, 1.92, '#4c6678')
W.bunting((-3.00, 1.88, -2.35), (1.84, 1.88, -2.70), n=10, sag=0.26)
pt(W, -3.12, -0.78, 0.20, 0.30, CO, fl='#ffd85a')
pt(W, 3.84, -0.76, 0.20, 0.30, BL, fl='#f29eb6')
shr(W, -3.75, -1.75, 0.46, fl='#ffd88a')
shr(W, -2.92, -3.15, 0.42, fl='#e6c8f4')
W.rock(-2.68, -0.68, 0.18, '#dcd6ca', 0.55)
W.rock(2.04, -0.72, 0.16, '#e2dcd0', 0.52)

# Transition props B -> C (local x = 4.9..7.8)
W.fence(5.05, -2.95, 7.65, -2.95, col='#f0e6d2')
W.tree(5.85, -3.85, 0.98, 'round')
shr(W, 5.45, -1.65, 0.46, fl='#fff0b0')
shr(W, 6.75, -1.78, 0.48, fl='#f4b8cc')
W.lamp(6.55, -2.55, 1.82, '#4c6678')
W.rock(5.95, -0.75, 0.18, '#dcd6ca', 0.52)


# ═════ c · Bếp nhà Cốm sáng thoáng, bình nước lọc & bàn Sổ Thám Tử (x = 12)
W.zone('c')
RX, RZ, RW, RD, RH = 0.0, -0.25, 5.5, 2.72, 2.12
ZB = RZ - RD + 0.04
W.room(RX, RZ, w=RW, d=RD, h=RH,
       wall=('plaster', '#f7f1e6'),
       floor=('floortile', '#fff6e8'),
       roof=('tiles', '#5f96aa'),
       rtype='gable', rh=2.78, side=0.42, beam='#4e8298', ridge='#457488')

# Back wall: sunny windows, mint backsplash, hanging rail, high medicine shelf, clock
W.window(-1.32, 1.38, ZB - 0.02, 1.04, 0.78, shutters=BL, glow=True)
W.window(1.42, 1.38, ZB - 0.02, 1.04, 0.78, shutters=TE, glow=True)
tilewall(W, -0.64, 0.66, ZB + 0.02, 2.10, 0.60, '#fffaf0', '#cfe6e4', 0.14)
W.clock(0.05, 1.86, ZB, 0.12, BL)
# High upper wall shelf WELL OUT OF KIDS' REACH for closed medicine box (t5.l3)
W.box((0.05, 1.44, ZB + 0.13), (0.82, 0.045, 0.24), '#c8986c', 'wood')
W.box((-0.23, 1.38, ZB + 0.10), (0.045, 0.10, 0.18), '#9a7052', 'wood')
W.box((0.33, 1.38, ZB + 0.10), (0.045, 0.10, 0.18), '#9a7052', 'wood')
W.mark('hopthuocspot', 0.05, 1.465, ZB + 0.14)
potrail(W, -1.80, -0.84, 0.90, ZB + 0.04, items='ploc')
W.picture(1.42, 0.84, ZB + 0.02, 0.42, 0.30, 'flower')

# Mint fridge on left corner & side cabinet shelf on right corner
fridge(W, -2.18, -2.54, col='#9ed4d2', h=1.52, w=0.64, d=0.54)
W.block(-2.18, -2.54, 0.36, 0.32)
W.shelf(2.18, -2.58, 0.80, 1.62, 0.30, 4, fill='jars', col='#4a88a6')
W.block(2.18, -2.58, 0.42, 0.20)

# Main bright kitchen table (pitcher + 3 cups for t5.l1 pouring game!)
KX, KZ, KH = -0.68, -1.66, 0.56
W.table(KX, KZ, 1.68, 0.68, KH, id='bannhabep', col='#e0b684', leg='#8e6656')
W.box((KX, KH + 0.006, KZ), (1.38, 0.012, 0.46), '#4a88a6', 'trim')
W.box((KX, KH + 0.010, KZ), (1.28, 0.012, 0.38), '#fff4e0', 'trim')
W.mark('binhlocspot', KX - 0.60, KH + 0.016, KZ + 0.04)
W.mark('pourspot', KX + 0.14, KH + 0.016, KZ + 0.04)
W.mark('coc1', KX + 0.40, KH + 0.016, KZ + 0.14)
W.mark('coc2', KX + 0.56, KH + 0.016, KZ - 0.08)
W.mark('coc3', KX + 0.72, KH + 0.016, KZ + 0.14)
bowl(W, KX - 0.62, KH + 0.016, KZ - 0.20, 0.11, '#f0826c', '#ffe49c')
jars(W, KX - 0.36, KH + 0.016, KZ - 0.20, ('#f2b84c', '#82c086'), r=0.036, h=0.095, gap=0.095)

# Right cozy detective desk for Sổ Thám Tử (t5.l7 & t5.l8)
SX, SZ, SH = 1.72, -1.68, 0.52
W.table(SX, SZ, 1.12, 0.60, SH, id='banso', col='#d2a274', leg='#8e6656')
W.box((SX, SH + 0.006, SZ), (0.82, 0.012, 0.38), PU, 'trim')
W.box((SX, SH + 0.010, SZ), (0.72, 0.012, 0.30), '#ede6fa', 'trim')
W.mark('sothamtu', SX - 0.06, SH + 0.016, SZ + 0.02)
# Warm glowing table lamp on right desk corner
W.add(lathe([(.065, 0), (.038, .028), (.016, .06), (.016, .16)], (SX + 0.36, SH + 0.01, SZ - 0.16)), YE, res=.32)
W.add(lathe([(.12, 0), (.075, .13), (0, .13)], (SX + 0.36, SH + 0.14, SZ - 0.16)), '#f29c8c', res=.38)
W.add(ell((SX + 0.36, SH + 0.15, SZ - 0.16), .085, .035, .085), '#ffeaa0', 'glow', res=.28)

W.rug(-0.66, -0.96, 2.08, 1.12, '#458a88', '#fff4e0', '#f0826c')
W.rug(1.72, -0.96, 1.54, 1.08, '#8a74bc', '#fff4e0', '#f2b84c')
hang(-0.68, 1.76, -1.64, YE, 0.22)
hang(1.72, 1.76, -1.64, '#f2c868', 0.22)

# Outside Zone C yard & distant school pennant post where flying page heads in t5.l8
pt(W, -3.35, -0.58, 0.20, 0.30, BL, fl='#ffd85a')
pt(W, 3.35, -0.58, 0.20, 0.30, PU, fl='#f8c0d0')
shr(W, -4.15, -1.45, 0.46, fl='#fff0b0')
shr(W, 4.35, -1.35, 0.48, fl='#f8c0d0')
W.fence(-5.4, -2.35, -3.2, -2.35, col='#f0e6d2')
W.fence(3.2, -2.35, 6.2, -2.35, col='#f0e6d2')
W.add([cap((5.4, 0, -4.2), (5.4, 1.82, -4.2), 0.032)], '#a8745a', 'wood', res=.25)
W.add(extr([(0, 0), (0.56, 0.11), (0, 0.25)], 0.015, (5.42, 1.54, -4.2)), CO, res=.3)
W.tree(-4.9, -3.8, 1.02, 'round')
W.tree(6.2, -4.6, 1.05, 'round')
W.tree(7.8, -4.2, 1.08, 'round')
W.lamp(3.75, -1.85, 1.82, '#4c6678')

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
