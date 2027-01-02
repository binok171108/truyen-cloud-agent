# Chương 7 · Bóng Ma Trong Phòng Tối.
# a: Phòng Gối Ôm buổi tối, đèn ngủ tắt (x -12) · b: Góc ghế trứng tai mèo, cửa sổ & công tắc đèn (x 0) · c: Góc đèn ngủ vàng ấm, kệ sách nhỏ (x 12)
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
    theme='lavender',
    seed=107,
    path='board',   # 'board' maps to wooden 'deck' planks in worldlib.py
    theme_over=dict(
        ground=['#98be68', '#b0d27c', '#82a85c'],
        grass=['#cce08a', '#a2c670', '#7ca85c', '#548c58'],
        leaf=['#52887c', '#74a880', '#a0c48c', '#c8dc9e'],
        flowers=dict(lavender=4.2, daisy=1.0, pink=0.7, butter=0.5),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR = '#fffaf0'
LV = '#8a7ab8'
LV_LT = '#c8bae4'
LV_WALL = '#f4eef8'
WARM_WALL = '#faf3e8'
CREAM_WALL = '#fcf8f2'
PEACH = '#f2b8a0'
PEACH_RF = '#e4987e'
PERI_RF = '#8882b8'
BL_SOFT = '#7898c0'
WOOD = '#d6ac80'
WOOD_LT = '#e4c298'
YE_GLOW = '#ffea9c'


def mattress(x, y, z, w=1.64, d=1.12, quilt='#c8b6e4', stripe='#f6d4c4'):
    """Cozy low floor mattress with quilted blanket edge and sleeping pillows (low so actors never clip)."""
    # white cotton base mattress
    W.box((x, y + 0.055, z), (w, 0.11, d), '#fffaf0', 'trim', r=0.025)
    # pastel quilt folded over back 70%
    W.box((x, y + 0.088, z - d * 0.10), (w - 0.04, 0.068, d * 0.78), quilt, 'trim', r=0.022)
    W.box((x, y + 0.122, z + d * 0.25), (w - 0.03, 0.028, 0.18), stripe, 'trim', r=0.015)
    # two cute plump pillows along the back
    for sx in (-0.42, 0.42):
        W.add([ell((x + sx, y + 0.155, z - d * 0.34), 0.28, 0.072, 0.17)], '#fff6ec', 'prop', res=0.35)
        W.add([ell((x + sx, y + 0.155, z - d * 0.34), 0.29, 0.058, 0.14)], stripe if sx < 0 else '#dce8f8', 'prop', res=0.3)
    # soft decorative accent cushion on side
    cushion(W, x - w * 0.36, y + 0.10, z + 0.06, '#ffe4a0', 0.15)


def nightstand(x, z, h=0.46, w=0.56, d=0.46, col=WOOD):
    """Cute round-edged wooden bedside table with drawer knob."""
    y = 0.05
    W.box((x, y + h / 2, z), (w, h - 0.04, d), col, 'wood', r=0.018)
    W.box((x, y + h, z), (w + 0.05, 0.045, d + 0.05), WOOD_LT, 'wood', r=0.016)
    W.box((x, y + h * 0.64, z + d / 2 + 0.008), (w * 0.78, h * 0.36, 0.018), '#f4e6d2', 'trim', r=0.01)
    W.add([ell((x, y + h * 0.64, z + d / 2 + 0.028), 0.028, 0.028, 0.018)], '#e8a46c', res=0.3)
    W.block(x, z, w / 2 + 0.04, d / 2 + 0.04)


def moon_window(cx, cy, z, w=1.12, h=0.88):
    """Large bedroom window looking onto soft blue moonlit evening sky (bright so night scene stays luminous)."""
    d = 0.05
    for c, s in (
        ((cx, cy + h / 2 + 0.05, z + d), (w + 0.22, 0.10, 0.09)),
        ((cx, cy - h / 2 - 0.05, z + d + 0.02), (w + 0.28, 0.08, 0.15)),
        ((cx - w / 2 - 0.05, cy, z + d), (0.08, h + 0.12, 0.09)),
        ((cx + w / 2 + 0.05, cy, z + d), (0.08, h + 0.12, 0.09)),
    ):
        W.box(c, s, CR, 'trim')
    # bright lavender-blue moonlight sky pane
    W.box((cx, cy, z + 0.025), (w, h, 0.016), grad('#84a4dc', '#dce8fc', cy - h / 2, cy + h / 2), 'glow')
    # subtle glowing crescent moon & tiny star dots inside pane
    W.add([ell((cx + 0.22, cy + 0.18, z + 0.038), 0.10, 0.10, 0.008)], '#fff6d4', 'glow', res=0.3)
    W.add([ell((cx + 0.255, cy + 0.20, z + 0.042), 0.085, 0.085, 0.008)], '#a8c0e8', 'glow', res=0.28)
    for sx, sy, sr in ((-0.26, 0.22, 0.024), (-0.06, 0.12, 0.018), (0.06, 0.28, 0.020), (-0.32, -0.06, 0.016)):
        W.add([ell((cx + sx, cy + sy, z + 0.040), sr, sr, 0.006)], '#fff8dc', 'glow', res=0.2)
    # center mullions
    W.box((cx, cy, z + d), (0.04, h, 0.04), CR, 'trim')
    W.box((cx, cy + h * 0.06, z + d), (w, 0.04, 0.04), CR, 'trim')
    # soft lilac curtains flanking outer edges
    W.curtain(cx - w / 2 - 0.14, cy, z + 0.08, 0.28, h + 0.18, col='#dfd0f0', col2='#fffaf0')
    W.curtain(cx + w / 2 + 0.14, cy, z + 0.08, 0.28, h + 0.18, col='#dfd0f0', col2='#fffaf0')


# ═════ a · Phòng Gối Ôm buổi tối, nệm êm, đèn ngủ tắt (Trang 1 & Trang 2)
W.zone('a')
RX, RZ, RW, RD, RH = 0.0, -0.35, 5.5, 2.70, 2.28
ZB_A = RZ - RD + 0.04
W.room(RX, RZ, w=RW, d=RD, h=RH,
       wall=('clapboard', LV_WALL),
       floor=('deck', '#f7ecd8'),
       roof=('curvedtile', PERI_RF),
       rtype='gable', rh=3.18, side=0.40, beam=CR, ceiling='#f4eff8', wain='#e6dcf2', ridge='#6a6494')

# Cozy room plaque on front gable beam
W.sign('Phòng Gối Ôm', (0.0, 2.38, -0.22), 1.60, 0.28, bg=LV, fg=CR, edge='#5c5084')

# Back wall: moonlit window left-center, clean wall patch right-center for shadow bongma_a!
moon_window(-1.26, 1.40, ZB_A - 0.01, 1.06, 0.84)
W.picture(-2.22, 1.56, ZB_A, 0.40, 0.32, 'star', frame='#c89e72')
W.clock(-2.22, 1.96, ZB_A, 0.12, LV)
W.wallshelf(2.04, 1.40, ZB_A, 0.62, 'books', col=WOOD)
W.picture(2.04, 1.78, ZB_A, 0.36, 0.28, 'flower', frame='#c89e72')

# Gentle unlit hanging lamp shade (evening room dim/off) & soft star garland
hang(-0.20, 1.92, -1.48, '#e8ddf0', 0.26)
bulbline(W, (-2.35, 2.08, -0.52), (2.35, 2.08, -0.52), n=9, sag=0.14, cols=('#ffe8a8', '#e6d8f8', '#f8d0d8', '#d4e8f8'))

# Floor mattress & cushions (kept at z <= -1.30 so actors at z >= -0.98 stay totally clear)
mattress(-0.68, 0.05, -1.92, w=1.68, d=1.10, quilt='#cbb8e6', stripe='#f8d4c4')
W.rug(0.05, -1.25, 3.9, 1.85, '#d4c4ea', CR, '#f2c8b0')

# Beside bed: nightstand with dimmed night lamp spot (denngu_a), low storybook stool, toy chest, basket
nightstand(1.88, -2.36, h=0.44, w=0.56, d=0.46)
W.books(1.88, 0.49, -2.44, n=3, s=0.85, lying=True)
stool(W, 1.24, -2.38, c='#b8a4dc', h=0.34, leg='#9e7a60')
W.books(1.24, 0.39, -2.38, n=3, s=0.9, lying=True)
W.block(1.24, -2.38, 0.20, 0.20)

# Toy chest left & woven plush basket
W.box((-2.14, 0.22, -1.42), (0.64, 0.36, 0.38), '#9286c0', 'wood', r=0.02)
W.box((-2.14, 0.42, -1.42), (0.68, 0.06, 0.42), '#e8e0f4', 'trim', r=0.018)
W.block(-2.14, -1.42, 0.36, 0.22)
wbasket(W, -2.06, -2.18, r=0.19, h=0.22, col='#d8b07a', fill='#f8d8e0', y=0.05)
W.block(-2.06, -2.18, 0.22, 0.22)

# Marks in Zone A
W.mark('bong_a', 0.68, 0.56, ZB_A + 0.09)
W.mark('goi_a', -0.26, 0.19, -1.66)
W.mark('den_a', 1.88, 0.49, -2.30)

# Evening garden outside Zone A & transition toward Zone B
pt(W, -3.25, -0.52, 0.20, 0.30, LV, fl='#ffe28a')
pt(W, 3.25, -0.52, 0.20, 0.30, '#6a94b4', fl='#f4b8d0')
shr(W, -4.15, -1.35, 0.46, fl='#dfd0f4')
shr(W, 4.15, -1.30, 0.48, fl='#d8c8f0')
shr(W, 5.45, -1.85, 0.52, fl='#f8e8c8')
W.fence(-5.8, -2.1, -3.3, -2.1, col='#f0e8f4')
W.fence(3.3, -2.1, 6.0, -2.1, col='#f0e8f4')
W.bench(4.65, -1.45, 1.15, '#9e88c4', back=True)
W.tree(-5.0, -3.8, 1.04)
W.tree(5.2, -3.9, 1.02)
W.house(-6.6, -6.0, w=3.3, d=2.6, wh=2.05, rh=3.25, wall=('plaster', '#f2ecf8'), roof=('tiles', '#7a8ab8'), ridge='#5c6a94')
W.window(-6.6, 1.18, -6.0, 0.72, 0.72, shutters=PEACH, glow=True)
W.lamp(-3.65, -0.88, 1.78, '#626890')
W.lamp(3.70, -0.88, 1.78, '#626890')


# ═════ b · Góc ghế trứng tai mèo, cửa sổ gió & công tắc đèn (Trang 3 & Trang 4)
W.zone('b')
RX2, RZ2, RW2, RD2, RH2 = 0.0, -0.35, 5.8, 2.75, 2.28
ZB_B = RZ2 - RD2 + 0.04
W.room(RX2, RZ2, w=RW2, d=RD2, h=RH2,
       wall=('plaster', CREAM_WALL),
       floor=('deck', '#f8ebd4'),
       roof=('curvedtile', '#7e8cb8'),
       rtype='gable', rh=3.20, side=0.40, beam=CR, ceiling='#f8f4ee', wain='#e6dfec', ridge='#5e6c98')

# Back wall: doorway left (Ba enters!), switch + sconce right beside door, moon window center, clean patch behind egg chair!
W.door(-2.14, ZB_B - 0.02, 0.78, 1.82, BL_SOFT)
moon_window(0.28, 1.38, ZB_B - 0.01, 1.08, 0.86)
W.picture(-0.66, 1.56, ZB_B, 0.36, 0.28, 'cat', frame='#c89e72') if False else W.picture(-0.66, 1.56, ZB_B, 0.36, 0.28, 'star', frame='#c89e72')
W.clock(2.34, 1.88, ZB_B, 0.12, '#7888b8')

# Cozy warm-toned rugs & ceiling lamp
W.rug(0.20, -1.32, 4.2, 1.90, '#d8c8ec', CR, '#f4c8a6')
hang(0.20, 1.92, -1.48, '#ffea9c', 0.28)
bulbline(W, (-2.55, 2.08, -0.52), (2.55, 2.08, -0.52), n=9, sag=0.14, cols=('#ffe8a8', '#e6d8f8', '#f8d0d8', '#d4e8f8'))

# Small bedside table between Khoai & Cốm for night lamp denngu_b (off in s3, glowing in s4!)
nightstand(-0.82, -2.52, h=0.44, w=0.52, d=0.42)

# Low wooden blanket bench/chest (`giado`) where kids drag the white blanket & jacket off the chairs!
GX, GZ = 0.46, -1.94
W.box((GX, 0.21, GZ), (0.86, 0.30, 0.42), '#d8b288', 'wood', r=0.022)
W.box((GX, 0.37, GZ), (0.90, 0.055, 0.46), '#f6e8d4', 'trim', r=0.020)
W.box((GX, 0.20, GZ + 0.215), (0.68, 0.18, 0.015), '#e8d4bc', 'trim', r=0.008)
W.block(GX, GZ, 0.47, 0.24)

# Wooden side chair next to cat-eared egg chair (holds the draped jacket `aokhoac`!)
W.chair(2.44, -1.92, yaw=-24, col='#c89c6c', s=1.0)

# Small decorative floor basket & cozy cushions near far left corner
wbasket(W, -2.42, -1.62, r=0.18, h=0.20, col='#d8b07a', fill='#e2d4f4', y=0.05)
W.block(-2.42, -1.62, 0.22, 0.22)
cushion(W, -1.52, 0.05, -2.45, '#f6d4c4', 0.16)
cushion(W, -1.16, 0.05, -2.52, '#d8c8ec', 0.15)
W.wallshelf(2.38, 1.32, ZB_B, 0.50, 'plants', col=WOOD)

# Block for the egg chair `ghetrung` (placed as interactive/animated prop)
W.block(1.68, -2.02, 0.44, 0.38)

# Marks in Zone B
W.mark('congtac', -1.42, 0.88, ZB_B + 0.06)
W.mark('denphong', -1.42, 1.58, ZB_B + 0.06)
W.mark('den_b', -0.82, 0.49, -2.48)
W.mark('cuaso', 0.28, 0.94, ZB_B + 0.06)
W.mark('bong_b', 1.18, 0.56, ZB_B + 0.08)
W.mark('ghetrung', 1.68, 0.05, -2.02)
W.mark('chan_tren_ghe', 1.68, 0.46, -1.92)
W.mark('ao_tren_ghe', 2.44, 0.47, -1.86)
W.mark('ro_chan', GX - 0.22, 0.42, GZ + 0.02)
W.mark('ro_ao', GX + 0.22, 0.42, GZ + 0.02)

# Exterior garden on both sides linking seamlessly to Zone A & Zone C
pt(W, -3.38, -0.52, 0.20, 0.30, '#7888b8', fl='#ffe28a')
pt(W, 3.38, -0.52, 0.20, 0.30, LV, fl='#f8c0d4')
shr(W, -4.35, -1.30, 0.48, fl='#dfd0f4')
shr(W, 4.35, -1.32, 0.48, fl='#f0d8e8')
shr(W, -5.55, -1.85, 0.50, fl='#d8c8f0')
shr(W, 5.55, -1.85, 0.50, fl='#d8c8f0')
W.fence(-6.0, -2.1, -3.4, -2.1, col='#f0e8f4')
W.fence(3.4, -2.1, 6.0, -2.1, col='#f0e8f4')
W.bench(-4.85, -1.45, 1.15, '#7e90bc', back=True)
W.bench(4.85, -1.45, 1.15, '#c89e78', back=True)
W.tree(-5.6, -4.1, 1.04)
W.tree(5.6, -4.0, 1.02)
W.lamp(-3.75, -0.88, 1.78, '#626890')
W.lamp(3.75, -0.88, 1.78, '#626890')


# ═════ c · Góc đèn ngủ vàng ấm, kệ sách nhỏ & bàn Sổ Thám Tử (Trang 5)
W.zone('c')
RX3, RZ3, RW3, RD3, RH3 = 0.0, -0.35, 5.5, 2.70, 2.28
ZB_C = RZ3 - RD3 + 0.04
W.room(RX3, RZ3, w=RW3, d=RD3, h=RH3,
       wall=('clapboard', WARM_WALL),
       floor=('deck', '#f7ead0'),
       roof=('curvedtile', PEACH_RF),
       rtype='gable', rh=3.18, side=0.40, beam=CR, ceiling='#f8f0e6', wain='#ecd8c4', ridge='#b47062')

# Back wall: cozy bookshelf left, warm glowing evening window center, picture + clock + shelf right
W.shelf(-1.74, -2.72, 0.96, 1.66, 0.30, 4, fill='books', col='#a47e64')
W.block(-1.74, -2.72, 0.50, 0.20)
W.window(0.06, 1.40, ZB_C - 0.01, 1.08, 0.84, shutters='#7e88be', glow=True)
W.picture(1.48, 1.56, ZB_C, 0.42, 0.34, 'flower', frame='#c89e72')
W.clock(1.48, 1.96, ZB_C, 0.12, '#a47e64')
W.wallshelf(2.14, 1.28, ZB_C, 0.52, 'plants', col=WOOD)

# Cozy rug & warm glowing overhead lamp + fairy garland
W.rug(0.05, -1.25, 3.9, 1.85, '#f2d4b8', CR, '#c8b6e4')
hang(-0.18, 1.92, -1.48, YE_GLOW, 0.28)
bulbline(W, (-2.35, 2.08, -0.52), (2.35, 2.08, -0.52), n=9, sag=0.14, cols=('#ffe8a8', '#ffd89c', '#f8d0d8', '#e6d8f8'))

# Soft mattress left-center with plush pillows
mattress(-0.52, 0.05, -1.90, w=1.58, d=1.08, quilt='#f4ccb8', stripe='#c8b6e4')
# Nightstand with glowing warm star night lamp (`denngu`)
nightstand(0.62, -2.30, h=0.44, w=0.56, d=0.46)
# Cozy detective study desk on far right for Sổ Thám Tử!
SX, SZ, SH = 1.66, -1.72, 0.52
W.table(SX, SZ, 1.18, 0.56, SH, id='banso', col='#c8986c')
W.box((SX, SH + 0.008, SZ), (0.86, 0.012, 0.38), '#8a7ab8', 'trim')
W.box((SX, SH + 0.012, SZ), (0.76, 0.012, 0.32), '#f2ecfa', 'trim')
W.books(SX - 0.36, SH + 0.016, SZ - 0.10, n=3, s=0.80, lying=True)

# Toy basket left corner
wbasket(W, -2.26, -1.62, r=0.18, h=0.22, col='#d8b07a', fill='#f8d8c8', y=0.05)
W.block(-2.26, -1.62, 0.22, 0.22)

# Marks in Zone C
W.mark('goi_c', -0.22, 0.19, -1.64)
W.mark('den_c', 0.62, 0.49, -2.26)
W.mark('sothamtu', SX + 0.10, SH + 0.018, SZ + 0.02)

# Right yard & gentle hint of neighboring Phòng Cốm (where flying page heads in t5.l7!)
pt(W, -3.25, -0.52, 0.20, 0.30, '#c89674', fl='#ffe28a')
pt(W, 3.25, -0.52, 0.20, 0.30, LV, fl='#f8c0d0')
shr(W, -4.15, -1.32, 0.46, fl='#d8c8f0')
shr(W, 4.15, -1.30, 0.48, fl='#f8d4c8')
W.fence(-5.8, -2.1, -3.3, -2.1, col='#f0e8f4')
W.fence(3.3, -2.1, 6.2, -2.1, col='#f0e8f4')
W.house(6.8, -5.8, w=3.4, d=2.6, wh=2.05, rh=3.25, wall=('plaster', '#eef4fa'), roof=('tiles', '#6e9ec0'), ridge='#4e7898')
W.window(6.8, 1.18, -5.8, 0.72, 0.72, shutters=PEACH, glow=True)
W.tree(-4.8, -3.9, 1.02)
W.tree(5.4, -4.4, 1.05)
W.lamp(-3.65, -0.88, 1.78, '#626890')
W.lamp(3.65, -0.88, 1.78, '#626890')

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
