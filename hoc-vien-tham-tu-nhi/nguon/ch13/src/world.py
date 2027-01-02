# Chương 13 · Khi Bạn Bè Cãi Nhau.
# a: Phòng khách nhà Én (x -12) · b: Góc lắng nghe từng bạn (x 0) · c: Bàn xếp tháp mới & Sổ Thám Tử (x 12)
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
    theme='spring',
    seed=1301,
    path='board',
    theme_over=dict(
        ground=['#8ab862', '#a4c872', '#7ba45c'],
        grass=['#b8d87a', '#92be64', '#6ca456', '#4a8652'],
        leaf=['#4d8c70', '#6ea46c', '#94c07a', '#bed896'],
        flowers=dict(pink=1.1, daisy=1.2, butter=1.1, blue=0.8, lavender=0.7),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR, BL, TE, CO, YE, BR, PU, SG = '#fffaf0', '#3c80a6', '#458a88', '#e87e68', '#f2b84c', '#c49464', '#7a5cb8', '#78a890'


# ═════ a · Phòng khách nhà Én (Trang 1 & 2) — thảm dệt màu xanh kem, tháp gỗ đổ
W.zone('a')
RX, RZ, RW, RD, RH = 0.0, -0.35, 5.2, 2.70, 2.22
ZB = RZ - RD + 0.04
W.room(RX, RZ, w=RW, d=RD, h=RH,
       wall=('clapboard', '#fff2dc'),
       floor=('deck', '#f3e4cc'),
       roof=('curvedtile', '#e88a70'),
       rtype='gable', rh=3.14, side=0.42, beam=CR, ridge='#c46c5c')

W.sign('Nhà Én', (0.0, 1.98, 0.14), 1.32, 0.26, bg=BL)

# Back wall neatly dressed with zero overlap
W.door(-2.02, ZB - 0.02, 0.74, 1.80, CO)
W.window(-0.82, 1.38, ZB - 0.02, 1.12, 0.88, shutters=BL, glow=True)
W.curtain(-0.82, 1.40, ZB + 0.03, 1.24, 0.94, '#a8cce0', '#fffaf0')
W.picture(0.32, 1.46, ZB, 0.44, 0.34, 'hill')
W.clock(0.32, 1.92, ZB, 0.12, CO)
W.wallshelf(1.22, 1.26, ZB, 0.62, 'jars')
W.picture(1.22, 1.68, ZB, 0.34, 0.28, 'flower')
W.shelf(2.04, -2.78, 0.78, 1.66, 0.28, 4, fill='books', col=BL)
W.block(2.04, -2.78, 0.42, 0.18)

# Blue-cream woven rug where Én and Khoai build their tall tower
W.rug(0.0, -1.24, 3.30, 1.56, '#4a88a6', '#fffaf0', '#d2ecdf')
hang(0.0, 1.86, -1.36, YE, 0.28)

# Cozy living room furnishings outside play center
W.box((-2.14, 0.21, -1.38), (0.62, 0.34, 0.36), '#78a890', 'wood')
W.box((-2.14, 0.40, -1.38), (0.66, 0.06, 0.40), '#f6e4c4', 'trim')
W.block(-2.14, -1.38, 0.35, 0.22)

# Soft armchair / pouf corner right side
W.box((2.08, 0.23, -1.48), (0.62, 0.38, 0.50), '#e89c84', 'wood')
W.box((2.08, 0.50, -1.68), (0.62, 0.34, 0.12), '#e89c84', 'wood')
W.box((2.08, 0.42, -1.44), (0.50, 0.08, 0.40), '#fff4dc', 'trim')
W.block(2.08, -1.48, 0.35, 0.28)

cushion(W, -1.36, 0.068, -2.28, '#f29eb6', r=0.20)
cushion(W, 1.32, 0.068, -2.28, '#f2c04c', r=0.20)
wbasket(W, -1.58, -2.26, r=0.17, h=0.19, col='#c49b6c', fill=('#e87e68', '#7ab4ec', '#f2c04c'), y=0.05)
W.pot(1.88, -2.26, r=0.15, h=0.26, col='#c49464', plant='#64b84a', fl='#f29eb6', y=0.05)
W.vase(1.22, 1.30, ZB + 0.08, '#7ab8c8', '#f29eb6', s=0.82)

# Tower & scattered marks (rug top = 0.05 + 0.014 + 0.004 = 0.068)
W.mark('thap_a', 0.0, 0.068, -1.36)
W.mark('roi1', -0.44, 0.068, -1.24)
W.mark('roi2', 0.38, 0.068, -1.16)
W.mark('roi3', -0.22, 0.068, -1.64)
W.mark('roi4', 0.28, 0.068, -1.58)
W.mark('roi5', 0.62, 0.068, -1.46)
W.mark('khoibe_a', 0.02, 0.068, -1.10)
W.mark('khoito_a', -0.78, 0.068, -1.68)

# Yard outside Zone a & connector toward b
pt(W, -3.15, -0.55, 0.19, 0.30, BL, fl='#ffd85a')
pt(W, 3.15, -0.55, 0.19, 0.30, TE, fl='#f29eb6')
shr(W, -3.95, -1.45, 0.45, fl='#fff0b0')
shr(W, 3.95, -1.35, 0.48, fl='#f8c0d0')
W.fence(-5.8, -2.0, -3.2, -2.0)
W.fence(3.2, -2.0, 5.4, -2.0)
W.bench(4.30, -2.65, 1.24, '#c49464', back=True)
W.tree(-4.9, -3.8, 0.96)
W.tree(5.0, -4.0, 0.94)
W.tree(6.2, -3.6, 0.86)
W.lamp(-3.55, -1.05, 1.78, '#4c6d88')
W.lamp(3.55, -1.15, 1.78, '#4c6d88')


# ═════ b · Góc lắng nghe từng bạn (Trang 3 & 4) — bàn gỗ, tách trà, chòi vườn mát mẻ
W.zone('b')
RX2, RZ2, RW2, RD2, RH2 = 0.0, -0.45, 4.9, 2.48, 2.24
ZB2 = RZ2 - RD2 + 0.04
FY = 0.05
W.room(RX2, RZ2, w=RW2, d=RD2, h=RH2,
       wall=('plaster', '#d2ecdf'),
       floor=('deck', '#f3e4cc'),
       roof=('tiles', '#4a88a6'),
       rtype='shed', side=0.26, beam=CR, ridge='#3c6e8a', fy=FY)

W.sign('Góc Lắng Nghe', (0.0, 2.28, 0.06), 1.84, 0.26, bg=CO)

# Back wall
W.window(0.0, 1.38, ZB2 - 0.02, 1.48, 0.90, shutters=CO, glow=True)
W.flowerbox(0.0, 0.88, ZB2 + 0.08, 1.40)
W.picture(-1.42, 1.48, ZB2, 0.42, 0.34, 'flower')
W.picture(1.42, 1.48, ZB2, 0.42, 0.34, 'boat')
W.wallshelf(-1.42, 1.06, ZB2, 0.56, 'plants')
W.wallshelf(1.42, 1.06, ZB2, 0.56, 'jars')

# Festive calm pennant bunting under beam
W.bunting((-2.15, 2.08, -0.50), (2.15, 2.08, -0.50), n=10, sag=0.16,
          cols=('#e8826c', '#f2c04c', '#7ab4ec', '#82c086', '#f29eb6'))

# Climbing blossoms along side posts
climb(W, line((-2.44, 0.25, -0.48), (-2.44, 1.95, -0.48), 6), r=0.10, fl='#f29eb6')
climb(W, line((2.44, 0.25, -0.48), (2.44, 1.95, -0.48), 6), r=0.10, fl='#ffd868')

# Woven warm coral-cream rug
W.rug(0.0, -1.18, 3.20, 1.48, '#e89c84', '#fffaf0', '#4a88a6')

# Low wooden listening table with teapot, teacups, and clue tiny block (table top = FY + TH2!)
TX2, TZ2, TH2 = 0.0, -1.80, 0.44
T2 = W.table(TX2, TZ2, 1.36, 0.64, TH2, id='bannghe', col='#d8a878')
W.box((TX2, T2 + 0.006, TZ2), (0.98, 0.012, 0.44), '#78a890', 'trim')
W.box((TX2, T2 + 0.010, TZ2), (0.88, 0.012, 0.36), '#fffaf0', 'trim')
TOP2 = T2 + 0.016
W.mark('amtraspot', TX2 - 0.34, TOP2, TZ2 - 0.04)
W.mark('tach1', TX2 - 0.08, TOP2, TZ2 + 0.02)
W.mark('tach2', TX2 + 0.24, TOP2, TZ2 + 0.00)
W.mark('tach3', TX2 + 0.46, TOP2, TZ2 - 0.08)
W.mark('khoibe_b', TX2 + 0.02, TOP2, TZ2 + 0.22)
W.mark('so_b', TX2 + 0.44, TOP2, TZ2 + 0.20)

cushion(W, -1.78, 0.068, -1.96, '#7ab4ec', r=0.20)
cushion(W, 1.78, 0.068, -1.96, '#f2c04c', r=0.20)
W.pot(-2.06, -2.42, r=0.14, h=0.24, col='#c49464', plant='#64b84a', fl='#fff4dc', y=0.05)
W.pot(2.06, -2.42, r=0.14, h=0.24, col='#c49464', plant='#64b84a', fl='#f29eb6', y=0.05)
hang(-0.82, 1.88, -1.80, YE, 0.24)
hang(0.82, 1.88, -1.80, '#f2c868', 0.24)

# Yard outside Zone b & connector toward c
pt(W, -3.05, -0.62, 0.19, 0.30, CO, fl='#ffd85a')
pt(W, 3.05, -0.62, 0.19, 0.30, BL, fl='#f29eb6')
shr(W, -3.95, -1.42, 0.46, fl='#fff0b0')
shr(W, 4.00, -1.36, 0.46, fl='#f8c0d0')
W.fence(-5.2, -2.1, -3.1, -2.1)
W.fence(3.1, -2.1, 5.4, -2.1)
W.bench(-4.15, -2.65, 1.24, '#5a9cb4', back=True)
W.bench(4.15, -2.65, 1.24, '#c49464', back=True)
W.tree(-4.9, -4.1, 0.96)
W.tree(5.0, -4.2, 0.98)
W.tree(6.4, -3.8, 0.88)
W.lamp(-3.25, -1.25, 1.82, '#4c6d88')
W.lamp(3.30, -1.25, 1.82, '#4c6d88')


# ═════ c · Góc xếp tháp mới vững chắc & Sổ Thám Tử (Trang 5)
W.zone('c')
RX3, RZ3, RW3, RD3, RH3 = 0.0, -0.35, 5.6, 2.70, 2.24
ZB3 = RZ3 - RD3 + 0.04
W.room(RX3, RZ3, w=RW3, d=RD3, h=RH3,
       wall=('clapboard', '#e6f2f4'),
       floor=('deck', '#f3e4cc'),
       roof=('curvedtile', '#5a9cb4'),
       rtype='gable', rh=3.18, side=0.40, beam=CR, ridge='#3c6e8a', fy=FY)

W.sign('Góc Xếp Tháp', (-0.88, 2.00, 0.14), 1.78, 0.26, bg=TE)

# Back wall windows glow warmly for dusk lighting
W.window(-0.92, 1.40, ZB3 - 0.02, 1.06, 0.86, shutters=CO, glow=True)
W.window(1.36, 1.40, ZB3 - 0.02, 1.02, 0.86, shutters=PU, glow=True)
W.picture(0.24, 1.50, ZB3, 0.46, 0.36, 'star')
W.clock(0.24, 1.94, ZB3, 0.12, TE)
W.wallshelf(-2.14, 1.24, ZB3, 0.56, 'plants')
W.shelf(2.26, -2.78, 0.72, 1.66, 0.28, 4, fill='books', col='#5a80b0')
W.block(2.26, -2.78, 0.40, 0.18)

# Left/center low sturdy building table (T3 = FY + 0.28 = 0.33 -> 4-tier tower top reaches ~0.86 m = Én's height!)
TX3, TZ3, TH3 = -0.92, -1.56, 0.28
T3 = W.table(TX3, TZ3, 1.60, 0.68, TH3, id='banthap', col='#c89668')
W.box((TX3, T3 + 0.006, TZ3), (1.28, 0.012, 0.48), '#4a9478', 'trim')
W.box((TX3, T3 + 0.010, TZ3), (1.18, 0.012, 0.40), '#fffaf0', 'trim')
TOP3 = T3 + 0.016

# Tower slots (centered at TX3 = -0.92, sturdy double-wide base!)
W.mark('thap_base_l', TX3 - 0.16, TOP3, TZ3)
W.mark('thap_base_r', TX3 + 0.16, TOP3, TZ3)
W.mark('thap_mid_l', TX3 - 0.12, TOP3 + 0.14, TZ3)
W.mark('thap_mid_r', TX3 + 0.12, TOP3 + 0.14, TZ3)
W.mark('thap_upper', TX3, TOP3 + 0.26, TZ3)
W.mark('thap_peak', TX3, TOP3 + 0.37, TZ3)
# Staging positions on outer wings of banthap before dragging
W.mark('stage_to', TX3 - 0.58, TOP3, TZ3 + 0.12)
W.mark('stage_nho', TX3 + 0.58, TOP3, TZ3 + 0.12)

# Right desk for Sổ Thám Tử & Bông's Sổ Manh Mối (top = FY + SH3 = 0.57!)
SX3, SZ3, SH3 = 1.36, -1.58, 0.52
S3 = W.table(SX3, SZ3, 1.18, 0.62, SH3, id='banso', col='#c89668')
W.box((SX3, S3 + 0.006, SZ3), (0.86, 0.012, 0.42), PU, 'trim')
W.box((SX3, S3 + 0.010, SZ3), (0.76, 0.012, 0.34), '#ede6fa', 'trim')
W.mark('sothamtu', SX3 + 0.12, S3 + 0.016, SZ3 + 0.02)
W.mark('somanhmoi_c', SX3 - 0.28, S3 + 0.016, SZ3 + 0.06)

# Warm glowing desk lamp on far right corner
W.add(lathe([(.065, 0), (.038, .028), (.017, .055), (.017, .16)], (SX3 + 0.44, S3 + 0.01, SZ3 - 0.16)), '#f2b84c', res=.35)
W.add(lathe([(.12, 0), (.075, .13), (0, .13)], (SX3 + 0.44, S3 + 0.14, SZ3 - 0.16)), '#f29c8c', res=.4)
W.add(ell((SX3 + 0.44, S3 + 0.15, SZ3 - 0.16), .085, .038, .085), '#ffe8a8', 'glow', res=.3)

W.rug(-0.92, -1.12, 2.38, 1.36, '#4a9478', '#fffaf0', '#f2b84c')
W.rug(1.36, -1.12, 1.78, 1.24, '#8a6fc4', '#fffaf0', '#f2b84c')
hang(-0.92, 1.84, -1.56, YE, 0.26)
hang(1.36, 1.84, -1.58, '#f2c868', 0.26)

W.pot(-2.34, -2.26, r=0.14, h=0.25, col='#c49464', plant='#64b84a', fl='#ffd868', y=0.05)

# Yard outside Zone c & distant hint of Phòng nhạc (where the glowing page flies in t5.l7!)
pt(W, -3.25, -0.58, 0.19, 0.30, BL, fl='#ffd85a')
pt(W, 3.25, -0.58, 0.19, 0.30, PU, fl='#f8c0d0')
shr(W, -4.15, -1.42, 0.45, fl='#fff0b0')
shr(W, 4.20, -1.32, 0.46, fl='#f8c0d0')
W.fence(-5.4, -2.1, -3.3, -2.1)
W.fence(3.3, -2.1, 5.8, -2.1)
# Distant cute cottage hinting Phòng nhạc + pennant post
W.house(6.0, -5.2, w=3.2, d=2.4, wh=2.0, rh=3.25, wall=('plaster', '#fff2dc'), roof=('curvedtile', '#e88a70'), ridge='#c46c5c')
W.window(6.0, 1.18, -5.2, 0.78, 0.72, shutters=PU, glow=True)
W.add([cap((4.35, 0, -3.8), (4.35, 1.80, -3.8), 0.03)], '#a8745a', 'wood', res=.25)
W.add(extr([(0, 0), (0.50, 0.10), (0, 0.24)], 0.015, (4.37, 1.52, -3.8)), '#7a5cb8', res=.3)
W.tree(-4.9, -3.8, 0.96)
W.tree(4.9, -4.1, 0.90)
W.lamp(3.55, -1.55, 1.78, '#4c6d88')

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
