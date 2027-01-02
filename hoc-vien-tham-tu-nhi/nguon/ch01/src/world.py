# Chương 1 · Lời Nói Dối Về Bình Nước.
# a: Nhà Cốm buổi sáng (x -12) · b: Sân Trường Học Viện Thám Tử Nhí (x 0) · c: Góc ăn & bàn học buổi tối nhà Cốm (x 12)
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
    seed=101,
    path='brick',
    theme_over=dict(
        ground=['#8ab468', '#a0c474', '#7ba25c'],
        grass=['#b8d47c', '#92bc68', '#6ca45c', '#4c8856'],
        leaf=['#4d8c74', '#6ea474', '#96be80', '#bfd89c'],
        flowers=dict(pink=1.0, daisy=1.2, butter=1.1, blue=0.8, lavender=0.7),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR, BL, TE, CO, YE, BR, PU = '#fffaf0', '#2e7298', '#347c8e', '#e87a64', '#f2b84c', '#a8785c', '#7a5cb8'


def big_tree(x, z, s=1.0, seed=7):
    """Shady schoolyard tree with spreading branches snugly wrapped inside the canopies."""
    y = W.h(W.x0 + x, z)
    W.add(
        [cyl((x, y - .1, z), (x + .05 * s, y + 1.38 * s, z), .22 * s, .14 * s, n=14)]
        + [cap((x + .04 * s, y + 1.25 * s, z), (x + dx * s, y + 1.98 * s, z + dz * s), .10 * s, .05 * s)
           for dx, dz in ((-.92, .12), (.92, .05), (.06, -.46), (-.42, .36), (.52, .32))],
        lambda P, n: mix('#846a62', '#bc9a80', ss(n[:, 0] * -.5 + n[:, 2] * .5, -.3, .8)),
        'wood', res=.48,
    )
    # Canopy billboards centered around dy (worldlib places billboard center at y_arg + 2.15 * scale)
    for dx, dy, dz, q in ((-1.05, 2.08, .05, .95), (1.02, 2.10, .0, .94), (0, 2.42, -.12, 1.12), (-.45, 2.22, .30, .82), (.52, 2.26, .30, .82)):
        qs = q * s * .92
        W.trees.append((W.x0 + x + dx * s, y + dy * s - 2.15 * qs, z + dz * s, qs))
    # low stone curb ring around trunk base
    for k in range(10):
        a = k * (2 * math.pi / 10)
        W.add(box((x + math.cos(a) * .46 * s, y + .09, z + math.sin(a) * .42 * s),
                  .13 * s, .09, .075 * s, .02, (0, -math.degrees(a), 0)),
              ['#e8e0d0', '#d8dcd8'][k % 2], 'stone', res=.3)
    W.block(x, z, .46 * s)
    W.clear(x - .60 * s, x + .60 * s, z - .56 * s, z + .56 * s)


# ═════ a · Nhà Cốm buổi sáng (Trang 1) — hẹp hơn, mái thấp hơn để hở trời xanh >= 12%
W.zone('a')
RX, RZ, RW, RD, RH = 0.0, -0.35, 4.9, 2.65, 2.20
ZB = RZ - RD + 0.04
W.room(RX, RZ, w=RW, d=RD, h=RH,
       wall=('clapboard', '#e6f2f6'),
       floor=('deck', '#ffffff'),
       roof=('curvedtile', '#e88a70'),
       rtype='gable', rh=3.14, side=0.45, beam=CR)

# Back wall neatly spaced with ZERO overlap: door left, wide window center, shelf right
W.door(-1.68, ZB - 0.02, 0.78, 1.82, BL)
W.window(-0.08, 1.38, ZB - 0.02, 1.12, 0.86, shutters=TE, glow=True)
W.picture(-0.96, 1.54, ZB, 0.40, 0.32, 'star')
W.clock(-0.96, 1.94, ZB, 0.12, TE)
W.wallshelf(0.88, 1.24, ZB, 0.56, 'plants')
W.picture(0.88, 1.66, ZB, 0.36, 0.30, 'flower')
W.shelf(1.74, -2.74, 0.88, 1.72, 0.30, 4, fill='books', col='#3d7d9c')
W.block(1.74, -2.74, 0.46, 0.18)

# Low morning table with plenty of room behind for Ba, Mẹ, Cốm
TX, TZ, TH = 0.10, -1.48, 0.52
W.table(TX, TZ, 1.56, 0.68, TH, id='bannha', col='#d8a878')
W.box((TX, TH + 0.006, TZ), (1.08, 0.012, 0.44), '#3b82a2', 'trim')
W.box((TX, TH + 0.010, TZ), (0.98, 0.012, 0.36), '#b8e0e8', 'trim')
W.mark('capspot', TX + 0.46, TH + 0.016, TZ + 0.02)
W.mark('binhspot', TX - 0.14, TH + 0.016, TZ + 0.08)
W.mark('tuypkem', TX - 0.54, TH + 0.016, TZ + 0.05)

# Teal runner rug & cozy living props
W.rug(0.05, -1.04, 3.2, 1.38, '#3f88aa', '#fff4e0', '#e88a70')
hang(0.10, 1.82, -1.48, YE, 0.28)

# Blue shoe bench on left wall corner & teal toy box on right
W.box((-1.92, 0.18, -1.18), (0.68, 0.34, 0.32), '#3c7f9e', 'wood')
W.box((-1.92, 0.36, -1.18), (0.72, 0.05, 0.36), '#f6e2c0', 'trim')
W.block(-1.92, -1.18, 0.38, 0.20)
W.box((1.95, 0.18, -1.28), (0.48, 0.34, 0.36), '#3c80a6', 'wood')
W.box((1.95, 0.38, -1.28), (0.52, 0.06, 0.40), '#5fa6bc', 'wood')
W.block(1.95, -1.28, 0.28, 0.20)
W.add([ell((1.95, 0.19, -1.09), 0.055, 0.055, 0.02)], CR, res=.3)

# Morning yard outside Zone a
pt(W, -2.95, -0.45, 0.20, 0.32, '#3c7fa2', fl='#ffd85a')
pt(W, 3.05, -0.45, 0.20, 0.32, '#347c94', fl='#f29eb6')
shr(W, -3.75, -1.4, 0.46, fl='#fff0b0')
shr(W, 3.95, -1.3, 0.48, fl='#f8c0d0')
W.fence(-5.6, -1.9, -3.2, -1.9)
W.fence(3.2, -1.9, 5.2, -1.9)
W.tree(-4.8, -3.6, 1.02)
W.tree(4.8, -3.8, 1.00)
W.house(-6.1, -5.8, w=3.2, d=2.6, wh=2.0, rh=3.3, wall=('plaster', '#e6f0f8'), roof=('tiles', '#5f96aa'), ridge='#45788e')
W.window(-6.1, 1.15, -5.8, 0.72, 0.72, shutters='#e0895c', glow=True)
W.lamp(-3.45, -0.82, 1.75, '#416f88')


# ═════ b · Sân Trường Học Viện Thám Tử Nhí (Trang 2 & Trang 3)
W.zone('b')
W.house(0.35, -5.45, w=6.6, d=2.9, wh=2.30, rh=3.55, axis='x',
        wall=('plaster', '#fff0cc'), roof=('curvedtile', '#e88a70'), ridge='#c05c50', base='#dcd4c4')
for x in (-2.20, -0.92, 1.62, 2.90):
    W.window(x, 1.34, -5.45, 0.78, 0.90, shutters='#347e9a')
W.door(0.35, -5.45, 0.94, 1.90, BL)
W.sign('Học Viện Thám Tử Nhí', (0.35, 2.26, -5.12), 2.55, 0.36, bg=PU)
W.paving(-3.5, 3.9, -4.6, -2.85, 'paving', '#f4e2cc')
W.flowerbox(-1.56, 0.82, -5.32, 2.1)
W.flowerbox(2.26, 0.82, -5.32, 2.1)

# School noticeboard (detective posters!) on the right paving edge
NX, NZ = 2.65, -3.35
W.add([cap((NX + s * 0.42, 0, NZ), (NX + s * 0.42, 1.35, NZ), 0.04) for s in (-1, 1)], '#a8745a', 'wood', res=.35)
W.box((NX, 1.02, NZ), (0.96, 0.62, 0.07), '#3d7d9c', 'wood')
W.box((NX, 1.02, NZ + 0.036), (0.86, 0.52, 0.02), '#fff8e8', 'trim')
W.box((NX - 0.22, 1.06, NZ + 0.048), (0.24, 0.20, 0.01), '#a8d8f0', 'trim')
W.box((NX + 0.20, 0.98, NZ + 0.048), (0.26, 0.22, 0.01), '#f8c8a0', 'trim')
W.block(NX, NZ, 0.52, 0.14)

# Big shady gathering tree on left edge so the school sign stays 100% readable (Trang 2)
big_tree(-3.38, -2.75, s=0.78, seed=12)

# Smaller garden tree right where Cốm pours water (Trang 3) — compact so sky & noticeboard stay open
GX, GZ = 3.25, -1.75
W.tree(GX, GZ, 0.56, 'round')
W.add([ell((GX, 0.04, GZ), 0.42, 0.05, 0.38)], '#80b068', 'foliage', res=.32)
W.block(GX, GZ, 0.25)
W.clear(GX - 0.46, GX + 0.46, GZ - 0.42, GZ + 0.42)
W.mark('goccay', GX - 0.42, 0.05, GZ + 0.25)

# Blue schoolyard bench
W.bench(-0.35, -3.15, 1.32, '#3d7fa2', back=True)
W.clear(-1.1, 0.4, -3.55, -2.75)

# Generously spaced ground clue marks in open schoolyard
W.mark('manhmoi2', -0.68, 0.015, -1.04)   # fallen leaf
W.mark('manhmoi1', 0.46, 0.015, -1.18)    # cat pawprints
W.mark('manhmoi3', 1.60, 0.015, -1.04)    # pebble with mud smudge
W.clear(-1.2, 2.2, -1.6, -0.5)

pt(W, -3.35, -0.75, 0.20, 0.30, '#3c7fa2', fl='#ffd85a')
pt(W, 3.68, -0.75, 0.20, 0.30, '#347c94', fl='#f29eb6')
shr(W, -4.5, -1.45, 0.46, fl='#fff0b0')
shr(W, 4.55, -1.35, 0.46, fl='#f8c0d0')
W.fence(-5.8, -2.2, -3.6, -2.2)
W.fence(3.8, -2.2, 5.8, -2.2)
# Push background trees slightly outward so bright sky shows clearly above school roof
W.tree(-5.6, -3.9, 1.05)
W.tree(5.8, -3.9, 1.08)
W.lamp(-3.2, -2.4, 1.85, '#416f88')
W.lamp(3.35, -2.4, 1.85, '#416f88')


# ═════ c · Góc ăn & bàn học tối nhà Cốm (Trang 4 & Trang 5)
W.zone('c')
RX3, RZ3, RW3, RD3, RH3 = 0.0, -0.35, 5.2, 2.65, 2.20
ZB3 = RZ3 - RD3 + 0.04
W.room(RX3, RZ3, w=RW3, d=RD3, h=RH3,
       wall=('plaster', '#e6f2f4'),
       floor=('floortile', '#fff6e6'),
       roof=('tiles', '#5f96aa'),
       rtype='gable', rh=3.18, side=0.42, beam=CR)

# Back wall dressing
W.window(-1.18, 1.40, ZB3 - 0.02, 1.02, 0.84, shutters='#3c7fa2', glow=True)
W.window(1.18, 1.40, ZB3 - 0.02, 1.02, 0.84, shutters=PU, glow=True)
W.picture(0.0, 1.50, ZB3, 0.50, 0.38, 'sea')
W.clock(0.0, 1.94, ZB3, 0.12, PU)
W.wallshelf(-2.05, 1.24, ZB3, 0.52, 'jars')
W.wallshelf(2.05, 1.24, ZB3, 0.52, 'books')

# Left dining table (Trang 4: Cốm drinks water)
DX, DZ, DH = -1.16, -1.52, 0.52
W.table(DX, DZ, 1.32, 0.64, DH, id='bancom', col='#d8a878')
W.box((DX, DH + 0.006, DZ), (0.90, 0.012, 0.42), '#e88a70', 'trim')
W.box((DX, DH + 0.010, DZ), (0.80, 0.012, 0.34), '#fff4dc', 'trim')
W.mark('binhlocspot', DX - 0.26, DH + 0.016, DZ - 0.04)
W.mark('coc1', DX + 0.12, DH + 0.016, DZ + 0.08)
W.mark('coc2', DX + 0.34, DH + 0.016, DZ - 0.02)

# Right evening study / care desk (Trang 5: lotion + Sổ Thám Tử)
SX, SZ, SH = 1.18, -1.52, 0.52
W.table(SX, SZ, 1.42, 0.66, SH, id='banso', col='#c89668')
W.box((SX, SH + 0.006, SZ), (0.98, 0.012, 0.44), PU, 'trim')
W.box((SX, SH + 0.010, SZ), (0.88, 0.012, 0.36), '#ede6fa', 'trim')
W.mark('sothamtu', SX + 0.18, SH + 0.016, SZ - 0.02)
W.mark('kemtoispot', SX - 0.44, SH + 0.016, SZ + 0.08)
W.mark('khanspot', SX - 0.20, SH + 0.016, SZ - 0.14)

# Warm glowing desk lamp on corner of study desk
W.add(lathe([(.07, 0), (.04, .03), (.018, .06), (.018, .17)], (SX + 0.56, SH + 0.01, SZ - 0.18)), '#f2b84c', res=.35)
W.add(lathe([(.13, 0), (.08, .14), (0, .14)], (SX + 0.56, SH + 0.15, SZ - 0.18)), '#f29c8c', res=.4)
W.add(ell((SX + 0.56, SH + 0.16, SZ - 0.18), .09, .04, .09), '#ffe8a8', 'glow', res=.3)

W.rug(-1.12, -1.02, 1.95, 1.12, '#3f88aa', '#fff4e0', '#e88a70')
W.rug(1.16, -1.02, 2.05, 1.12, '#8a6fc4', '#fff4e0', '#f2b84c')
hang(-1.14, 1.80, -1.52, YE, 0.26)
hang(1.18, 1.80, -1.52, '#f2c868', 0.26)

# Right yard looking toward distant evening sky & baseball field hint
pt(W, -3.15, -0.45, 0.20, 0.30, '#3c7fa2', fl='#ffd85a')
pt(W, 3.15, -0.45, 0.20, 0.30, '#7a5cb8', fl='#f8c0d0')
shr(W, -3.95, -1.35, 0.45, fl='#fff0b0')
shr(W, 4.15, -1.25, 0.46, fl='#f8c0d0')
W.fence(-5.4, -2.1, -3.2, -2.1)
W.fence(3.2, -2.1, 6.0, -2.1)
# tiny distant baseball field pennant post where flying page heads in t5.l10
W.add([cap((5.2, 0, -4.2), (5.2, 1.75, -4.2), 0.03)], '#a8745a', 'wood', res=.25)
W.add(extr([(0, 0), (0.52, 0.10), (0, 0.24)], 0.015, (5.22, 1.48, -4.2)), '#e8604c', res=.3)
W.tree(-4.8, -3.7, 1.02)
W.tree(6.2, -4.8, 1.05)
W.lamp(3.55, -1.65, 1.75, '#416f88')

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
