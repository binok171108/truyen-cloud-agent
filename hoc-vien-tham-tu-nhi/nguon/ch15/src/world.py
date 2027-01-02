# Chương 15 · Chiếc Thang Máy Đột Ngột Dừng.
# a: Sảnh thang máy sáng thoáng "Nhà Bông" (x -12)
# b: Bên trong thang máy mô hình cắt mặt trước sáng dịu (x 0)
# c: Hành lang tầng trên "Đảo Âm Nhạc" cửa mở an toàn (x 12)
import sys, os, math

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))

from worldlib import *
from lite import *

W = World(
    CH_DIR,
    zones=dict(a=-12, b=0, c=12),
    theme='city',
    seed=115,
    path='tiles',
    theme_over=dict(
        ground=['#94be6c', '#aad07e', '#80ae60'],
        grass=['#c4e07c', '#98c85e', '#6ea852', '#4c8e4e'],
        leaf=['#3f8a6c', '#66ac6c', '#94c868', '#c4e080'],
        flowers=dict(pink=1.0, daisy=1.0, butter=1.1, blue=0.6),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR = '#fffaf0'
TE = '#458a88'
BL = '#3c80a6'
CO = '#e8604c'
PE = '#f0826c'
YE = '#ffc84a'
BR = '#c49464'
BR_DK = '#8e6656'


def elevator_portal(cx, zb, col_frame='#d8b068', col_trim='#4a88a6', inner_col='#fff4dc'):
    """Recessed elevator portal frame with cozy sunlit cabin interior (open doors never show dark void)."""
    # Cozy elevator back wall behind sliding doors + thin overhead light strip + handrail
    W.box((cx, 0.90, zb + 0.03), (1.36, 1.74, 0.04), inner_col, 'trim')
    W.box((cx, 0.44, zb + 0.052), (1.32, 0.80, 0.015), '#ebd2b0', 'trim')
    W.box((cx, 1.66, zb + 0.056), (0.96, 0.09, 0.018), '#ffeaa0', 'glow')
    W.add([cap((cx - 0.54, 0.62, zb + 0.09), (cx + 0.54, 0.62, zb + 0.09), 0.022)], col_frame, 'trim', res=.28)
    # Side jambs flanking the doorway
    for s in (-1, 1):
        W.box((cx + s * 0.78, 0.92, zb + 0.14), (0.20, 1.84, 0.24), col_trim, 'trim')
        W.box((cx + s * 0.67, 0.90, zb + 0.22), (0.05, 1.78, 0.08), col_frame, 'trim')
    # Upper header lintel + floor indicator window
    W.box((cx, 1.84, zb + 0.14), (1.78, 0.18, 0.26), col_trim, 'trim')
    W.box((cx, 1.84, zb + 0.275), (0.42, 0.10, 0.025), '#3c4d66', 'trim')
    W.box((cx, 1.84, zb + 0.290), (0.34, 0.064, 0.014), '#ffeaa0', 'glow')
    # Flush brass threshold plate on floor
    W.box((cx, 0.058, zb + 0.18), (1.42, 0.020, 0.20), col_frame, 'trim')


# ═════ a · Sảnh thang máy sáng thoáng "Nhà Bông"
W.zone('a')
RX, RZ, RW, RD, RH = 0.0, -0.35, 5.6, 2.70, 2.58
ZB = RZ - RD + 0.04
W.room(RX, RZ, w=RW, d=RD, h=RH,
       wall=('plaster', '#fff2dc'),
       floor=('floortile', '#f3ece0'),
       roof=('tiles', '#e47e68'),
       rtype='gable', rh=3.22, side=0.40, beam=CR, ridge='#94526c', wain='#e2b886')

elevator_portal(-0.18, ZB - 0.04, col_frame='#d8b068', col_trim='#3c80a6', inner_col='#fff4dc')
W.mark('cuaspot_a', -0.18, 0.05, ZB + 0.14)
W.mark('bangnut_a', 1.18, 0.72, ZB + 0.14)
W.sign('Nhà Bông', (-0.18, 2.12, ZB + 0.26), 1.48, 0.28, bg=BL, fg=CR, edge='#d8b068')

# Lobby warm decor (balanced left and right)
W.bench(-1.90, -2.35, 1.02, '#4a88a6', back=True)
W.clock(-1.90, 1.88, ZB, 0.14, CO)
W.picture(-1.90, 1.38, ZB, 0.48, 0.36, 'star')
W.picture(1.98, 1.56, ZB, 0.46, 0.34, 'flower')
W.wallshelf(1.98, 1.10, ZB, 0.62, 'plants')
W.box((2.02, 0.24, -2.42), (0.62, 0.42, 0.34), '#d8b07a', 'wood')
W.box((2.02, 0.46, -2.42), (0.66, 0.05, 0.38), CR, 'trim')
W.block(2.02, -2.42, 0.35, 0.22)
W.rug(-0.18, -1.48, 2.85, 1.48, '#f0826c', CR, '#4a88a6')
hang(-1.58, 2.26, -1.35, YE, 0.22)
hang(1.38, 2.26, -1.35, YE, 0.22)

# Bright patio apron & lush city garden outside Zone a (clear z >= 0.30!)
W.paving(-3.4, 3.4, -0.35, 0.16, 'paving', '#f3ece0')
pt(W, -3.12, -0.56, 0.22, 0.34, BL, fl=YE)
pt(W, 3.16, -0.56, 0.22, 0.34, TE, fl='#f29eb6')
shr(W, -4.15, -1.42, 0.48, fl='#fff0b0')
shr(W, 4.20, -1.36, 0.46, fl='#f8c0d0')
W.fence(-5.8, -2.05, -3.4, -2.05)
W.fence(3.4, -2.05, 5.8, -2.05)
W.lamp(-3.68, -0.86, 1.85, '#4a7c9c')
W.lamp(3.72, -0.86, 1.85, '#4a7c9c')
W.tree(-4.9, -3.7, 1.02)
W.tree(5.0, -3.9, 0.96)
W.house(-6.3, -5.8, w=3.2, d=2.6, wh=2.1, rh=3.3, wall=('plaster', '#e6f0f8'), roof=('tiles', '#5f96aa'), ridge='#3c80a6')
W.window(-6.3, 1.25, -5.8, 0.72, 0.72, shutters='#f0826c', glow=True)
# Connector a -> b (around world x = -6)
W.bench(5.6, -1.78, 1.05, '#c49464', back=True)
shr(W, 5.05, -2.45, 0.44, fl='#ffd85a')
shr(W, 6.25, -2.35, 0.44, fl='#f29eb6')


# ═════ b · Bên trong thang máy mô hình cắt mặt trước sáng dịu
W.zone('b')
EX, EZ, EW, ED, EH = 0.0, -0.45, 4.4, 2.50, 2.34
EZB = EZ - ED + 0.04
W.room(EX, EZ, w=EW, d=ED, h=EH,
       wall=('plaster', '#fff6e2'),
       floor=('floortile', '#e8dfd0'),
       roof=('tiles', '#5a9cb4'),
       rtype='flat', side=0.38, beam='#d8b068', posts='#4a88a6',
       wain='#e2b886', ceiling='#fff4dc', oh=0.22)

# Soft glowing ceiling light diffuser inside cabin (friendly, NOT dark!)
W.box((0.0, EH - 0.04, -1.72), (2.55, 0.05, 1.08), '#d8b068', 'trim')
W.box((0.0, EH - 0.06, -1.72), (2.35, 0.04, 0.90), '#ffeaa0', 'glow')
# Subtle warm brass wall trim pilasters
for vx in (-1.52, -0.58, 0.46, 1.66):
    W.box((vx, 1.56, EZB + 0.02), (0.045, 1.48, 0.03), '#d8b068', 'trim')
# Safety handrail along back wall (kids stand back near the wall in t3.l5-t3.l6)
W.add([cap((-1.88, 0.64, EZB + 0.14), (0.58, 0.64, EZB + 0.14), 0.026)], '#d8b068', 'trim', res=.35)
for bx in (-1.62, -0.65, 0.34):
    W.add([cap((bx, 0.64, EZB + 0.02), (bx, 0.64, EZB + 0.14), 0.018)], '#c49464', 'trim', res=.25)

# Elevator cabin sign & framed island directory map
W.sign('Thang Máy', (-0.18, 2.02, EZB + 0.14), 1.32, 0.25, bg=TE, fg=CR, edge='#d8b068')
W.picture(-1.05, 1.44, EZB + 0.01, 0.66, 0.46, 'hill')
W.box((0.0, 1.44, EZB + 0.02), (0.52, 0.42, 0.025), '#c49464', 'trim')
W.box((0.0, 1.44, EZB + 0.036), (0.44, 0.34, 0.015), '#cfe8f4', 'trim')

# Control & intercom panel mark on back-right wall (huge & clear!)
W.mark('bangnut', 1.12, 0.64, EZB + 0.10)
W.rug(-0.08, -1.72, 2.95, 1.38, '#f0a088', CR, '#5a9cb4')
# Subtle brass doorway threshold flush at front edge (z = -0.45)
W.box((0.0, 0.056, EZ + 0.02), (4.42, 0.018, 0.12), '#d8b068', 'trim')

# Cutaway toy-tower structural shaft framing outside the cabin
for sx in (-2.55, 2.55):
    W.box((sx, 1.28, -2.35), (0.14, 2.56, 0.14), '#5a9cb4', 'trim')
    W.block(sx, -2.35, 0.10, 0.10)
    W.box((sx, 2.48, -1.70), (0.14, 0.12, 1.45), '#5a9cb4', 'trim')

# Lush bright garden & pastel city outside the cutaway shaft
W.paving(-3.2, 3.2, -0.45, 0.16, 'paving', '#f3ece0')
pt(W, -2.98, -0.68, 0.22, 0.34, TE, fl=YE)
pt(W, 2.98, -0.68, 0.22, 0.34, CO, fl='#fffaf0')
shr(W, -3.95, -1.48, 0.48, fl='#f29eb6')
shr(W, 3.95, -1.48, 0.48, fl='#ffd85a')
W.fence(-5.8, -2.18, -3.1, -2.18)
W.fence(3.1, -2.18, 5.8, -2.18)
W.lamp(-3.45, -1.15, 1.82, '#4a7c9c')
W.lamp(3.45, -1.15, 1.82, '#4a7c9c')
W.tree(-4.8, -3.8, 0.98)
W.tree(4.8, -3.8, 0.98)
W.house(-5.8, -6.2, w=3.0, d=2.5, wh=2.0, rh=3.2, wall=('plaster', '#d2ecdf'), roof=('tiles', '#e47e68'), ridge='#94526c')
W.house(5.9, -6.3, w=3.1, d=2.5, wh=2.0, rh=3.2, wall=('plaster', '#fff2dc'), roof=('tiles', '#3c80a6'), ridge='#2c6082')
# Connector b -> c (around world x = +6)
W.bench(5.5, -1.78, 1.05, '#4a88a6', back=True)
shr(W, 4.95, -2.42, 0.42, fl='#fff0b0')
shr(W, 6.25, -2.38, 0.42, fl='#f29eb6')


# ═════ c · Hành lang tầng trên "Đảo Âm Nhạc" cửa mở an toàn
W.zone('c')
CX, CZ, CW, CD, CH = 0.0, -0.35, 5.6, 2.70, 2.58
CZB = CZ - CD + 0.04
W.room(CX, CZ, w=CW, d=CD, h=CH,
       wall=('plaster', '#d2ecdf'),
       floor=('floortile', '#f3ece0'),
       roof=('tiles', '#3c80a6'),
       rtype='gable', rh=3.22, side=0.40, beam=CR, ridge='#2c6082', wain='#e2b886')

elevator_portal(-0.48, CZB - 0.04, col_frame='#d8b068', col_trim='#e8604c', inner_col='#fff4dc')
W.mark('cuaspot_c', -0.48, 0.05, CZB + 0.14)
W.sign('Đảo Âm Nhạc', (-0.48, 2.12, CZB + 0.26), 1.72, 0.28, bg=CO, fg=CR, edge='#d8b068')

# Split festive bunting flanking left and right so 'Đảo Âm Nhạc' sign stays 100% clear
W.bunting((-2.72, 2.52, -0.46), (-1.45, 2.52, -0.46), n=4, sag=0.14,
          cols=('#f0826c', '#ffc84a', '#7ab4ec', '#94cc62'))
W.bunting((0.55, 2.52, -0.46), (2.72, 2.52, -0.46), n=6, sag=0.16,
          cols=('#f29eb6', '#ffc84a', '#7ab4ec', '#f0826c', '#94cc62', '#f29eb6'))

# Music-island decor & Sổ Thám Tử desk placed safely on far right
W.picture(-1.92, 1.48, CZB, 0.50, 0.38, 'boat')
W.clock(-1.92, 1.94, CZB, 0.13, TE)
W.window(1.52, 1.46, CZB - 0.02, 0.92, 0.72, shutters='#e47e68', glow=True)
W.mark('notnhacspot', -2.02, 0.05, -2.26)
W.block(-2.02, -2.26, 0.24, 0.24)

# Detective notebook desk on right edge (clear of Chú trực standing at x = +0.78)
W.table(1.94, -1.94, 0.92, 0.52, 0.52, id='bansot', col='#c49464')
W.box((1.94, 0.526, -1.94), (0.68, 0.012, 0.36), '#7a5cb8', 'trim')
W.box((1.94, 0.530, -1.94), (0.60, 0.012, 0.30), '#ede6fa', 'trim')
W.mark('sothamtu', 1.94, 0.54, -1.92)

W.rug(-0.48, -1.48, 2.95, 1.48, '#5a9cb4', CR, '#ffc84a')
hang(-1.38, 2.02, -1.45, YE, 0.24)
hang(0.68, 2.02, -1.45, '#f29eb6', 0.24)

# Sunny exit courtyard & distant hint toward Quán mì Bác Tanaka (where trangbay flies in t5.l7)
W.paving(-3.4, 3.4, -0.35, 0.16, 'paving', '#f3ece0')
pt(W, -3.12, -0.56, 0.22, 0.34, CO, fl=YE)
pt(W, 3.12, -0.56, 0.22, 0.34, BL, fl='#f29eb6')
shr(W, -4.15, -1.42, 0.46, fl='#fff0b0')
shr(W, 4.18, -1.35, 0.46, fl='#f8c0d0')
W.fence(-5.8, -2.05, -3.4, -2.05)
W.fence(3.4, -2.05, 6.0, -2.05)
W.lamp(-3.65, -0.86, 1.85, '#4a7c9c')
W.lamp(3.65, -0.86, 1.85, '#4a7c9c')
W.tree(-4.9, -3.7, 0.98)
W.tree(6.2, -4.8, 1.02)
# Distant lantern post / signboard direction toward Quán mì Bác Tanaka
W.add([cap((5.3, 0, -4.2), (5.3, 1.82, -4.2), 0.032)], BR_DK, 'wood', res=.25)
W.lantern(5.3, 1.56, -4.2, r=0.14, col='#e8604c')

W.zone('all', 0)
skyline(W, z=-45, n=22, cols=('#b4cae8', '#c8d8ec', '#a8bedc', '#dce6f4'), hmin=3.0, hmax=7.5)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
