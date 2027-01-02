# Chương 8 · Quy Tắc Đồ Bơi An Toàn.
# a: Phòng Cốm có giá phơi đồ bơi xanh cam (x -12)
# b: Hiên nhà trưng bày poster quy tắc đồ bơi (x 0)
# c: Phòng khách sáng, ghế sofa xanh biển (x 12)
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
    theme='coast',
    seed=808,
    path='sand',
    theme_over=dict(
        ground=['#98c874', '#b4d884', '#86b664'],
        grass=['#cce28c', '#9ec86c', '#74b064', '#4e8f5a'],
        leaf=['#3e8d74', '#5fa878', '#8ec47e', '#bedc9c'],
        mount=['#84bac8', '#a8d0da', '#d8edf2'],
        flowers=dict(pink=0.9, daisy=1.2, blue=1.1, butter=0.8),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

# Soft coastal palette (BANG-MAU.md)
CR = '#fffaf0'     # warm cream
WM = '#f5efe2'     # soft warm ivory
BL = '#4a92b8'     # ocean blue accent
BS = '#7ab4d0'     # soft sky blue
TL = '#458a88'     # coastal teal
CO = '#e8886a'     # muted coral-orange accent
CS = '#f2a88e'     # soft peach-coral
YE = '#f2c458'     # soft sunny yellow
WD = '#c89e74'     # warm light wood
DK = '#6a5662'     # soft plum-brown (never pure black)
SK = '#f6d4b8'     # gentle cartoon skin tone
HR = '#72585c'     # soft brown hair
FY = 0.05          # W.room floor deck height


def cozy_bed(x, z, w=1.24, d=0.72):
    """Low pastel coastal bed tucked neatly against the left back corner of Cốm's room."""
    # Wooden frame + headboard on left (-x)
    W.box((x, FY + 0.14, z), (w, 0.22, d), WD, 'wood')
    W.box((x - w / 2 + 0.04, FY + 0.42, z), (0.08, 0.62, d + 0.04), CR, 'wood')
    W.box((x + w / 2 - 0.04, FY + 0.26, z), (0.06, 0.34, d + 0.02), CR, 'wood')
    # Mattress & folded coastal blue quilt
    W.box((x + 0.02, FY + 0.29, z), (w - 0.12, 0.10, d - 0.08), CR, 'trim')
    W.box((x + 0.14, FY + 0.35, z), (w - 0.38, 0.09, d - 0.04), BS, 'prop', r=0.025)
    W.box((x - 0.10, FY + 0.37, z), (0.14, 0.05, d - 0.02), CS, 'prop', r=0.02)
    # Soft coral pillow
    W.add([ell((x - w / 2 + 0.24, FY + 0.39, z), 0.14, 0.075, 0.23)], '#f4a890', res=.35)
    W.block(x, z, w / 2 + 0.04, d / 2 + 0.04)
    W.clear(x - w / 2 - 0.1, x + w / 2 + 0.1, z - d / 2 - 0.1, z + d / 2 + 0.1)


def drying_rack(x, z, w=1.18, h=1.20):
    """Cute blue-and-orange wooden swimsuit drying rack in Cốm's room."""
    d = 0.40
    # Left & right A-frame cream wooden legs with blue / orange foot caps
    for s, cap_col in ((-1, BL), (1, CO)):
        lx = x + s * (w / 2)
        W.add([
            cap((lx, FY + 0.02, z - d / 2), (lx, FY + h, z), 0.028, 0.024),
            cap((lx, FY + 0.02, z + d / 2), (lx, FY + h, z), 0.028, 0.024),
            cap((lx, FY + 0.50, z - d * 0.32), (lx, FY + 0.50, z + d * 0.32), 0.020, 0.020),
            ball((lx, FY + h + 0.02, z), 0.036),
            ball((lx, FY + 0.03, z - d / 2), 0.036),
            ball((lx, FY + 0.03, z + d / 2), 0.036),
        ], CR, 'wood', res=.3)
        W.add([
            ball((lx, FY + h + 0.02, z), 0.038),
        ], cap_col, 'prop', res=.3)
    # Upper two-tone bar: ocean blue left, coral-orange right!
    W.add([cap((x - w / 2, FY + h - 0.04, z), (x, FY + h - 0.04, z), 0.026, 0.026)], BL, 'prop', res=.35)
    W.add([cap((x, FY + h - 0.04, z), (x + w / 2, FY + h - 0.04, z), 0.026, 0.026)], CO, 'prop', res=.35)
    # Little cream hanging clips for shirt & shorts
    for hx, ccol in ((x - 0.28, BL), (x + 0.28, CO)):
        W.box((hx, FY + h - 0.09, z + 0.01), (0.04, 0.075, 0.035), ccol, 'prop', r=0.008)
    # Lower bar with two neatly draped pastel towels
    ly = FY + 0.50
    W.add([cap((x - w / 2, ly, z - 0.06), (x + w / 2, ly, z - 0.06), 0.018, 0.018)], WD, 'wood', res=.3)
    W.box((x - 0.24, ly - 0.12, z - 0.06), (0.28, 0.26, 0.055), '#9ad4c8', 'prop', r=0.018)
    W.box((x + 0.24, ly - 0.12, z - 0.06), (0.28, 0.26, 0.055), '#f6e4bc', 'prop', r=0.018)
    W.block(x, z, w / 2 + 0.06, d / 2 + 0.04)
    # Marks directly under clips on front side (+z) for doboi_ao & doboi_quan
    W.mark('ao_rack', x - 0.28, FY + h - 0.37, z + 0.04)
    W.mark('quan_rack', x + 0.28, FY + h - 0.30, z + 0.04)


def doll_board(x, z):
    """Gentle, modest cartoon paper-doll easel board for teaching the swimsuit rule."""
    bw, bh, cy = 0.72, 0.92, FY + 1.00
    # Wooden A-easel legs & chalk tray
    for s in (-1, 1):
        W.add([
            cap((x + s * 0.25, FY + 0.01, z + 0.06), (x + s * 0.20, FY + 1.44, z - 0.02), 0.024, 0.020),
            cap((x + s * 0.23, FY + 0.01, z - 0.20), (x + s * 0.20, FY + 1.40, z - 0.02), 0.020, 0.018),
        ], WD, 'wood', res=.3)
    W.box((x, FY + 0.52, z + 0.04), (bw + 0.08, 0.045, 0.11), WD, 'wood')
    # Framed cream illustration card
    W.box((x, cy, z), (bw, bh, 0.04), BL, 'wood', r=0.018)
    W.box((x, cy, z + 0.018), (bw - 0.08, bh - 0.08, 0.02), CR, 'trim', r=0.010)
    fz = z + 0.032
    # Cheerful coral dot accents in top corners
    W.add([ball((x - 0.26, cy + 0.37, fz), 0.022), ball((x + 0.26, cy + 0.37, fz), 0.022)], CO, res=.25)
    # Neutral cartoon paper-doll figure (head, hair cap, gentle smiling face, simple arms & legs)
    hy = cy + 0.24
    W.add([ell((x, hy + 0.04, fz - 0.002), 0.114, 0.095, 0.014)], HR, res=.32)
    W.add([ell((x, hy, fz), 0.102, 0.102, 0.016)], SK, res=.32)
    W.add([
        ball((x - 0.034, hy + 0.018, fz + 0.014), 0.011),
        ball((x + 0.034, hy + 0.018, fz + 0.014), 0.011),
    ], DK, res=.2)
    W.add([
        ell((x - 0.056, hy - 0.014, fz + 0.012), 0.018, 0.012, 0.006),
        ell((x + 0.056, hy - 0.014, fz + 0.012), 0.018, 0.012, 0.006),
        ell((x, hy - 0.038, fz + 0.013), 0.024, 0.011, 0.006),
    ], '#f09490', res=.25)
    # Neck & arms & legs (simple flat cartoon shapes, zero anatomical detail)
    W.box((x, cy + 0.12, fz), (0.048, 0.055, 0.016), SK, 'prop', r=0.008)
    for s in (-1, 1):
        W.add([cap((x + s * 0.09, cy + 0.06, fz), (x + s * 0.21, cy - 0.04, fz), 0.024, 0.020)], SK, res=.28)
        W.add([cap((x + s * 0.06, cy - 0.19, fz), (x + s * 0.06, cy - 0.35, fz), 0.028, 0.024)], SK, res=.28)
        W.add([ell((x + s * 0.065, cy - 0.365, fz + 0.006), 0.040, 0.022, 0.016)], BL, res=.25)
    # Pale dashed-zone targets showing where blue shirt & coral shorts go
    W.box((x, cy - 0.01, fz - 0.002), (0.21, 0.23, 0.012), '#dceef6', 'trim', r=0.014)
    W.box((x, cy - 0.19, fz - 0.002), (0.20, 0.15, 0.012), '#f8e4d4', 'trim', r=0.014)
    for px in (-0.11, -0.055, 0, 0.055, 0.11):
        W.add([ball((x + px, cy + 0.105, fz + 0.008), 0.009), ball((x + px, cy - 0.115, fz + 0.008), 0.009)], BS, res=.2)
        W.add([ball((x + px, cy - 0.265, fz + 0.008), 0.009)], CS, res=.2)
    W.block(x, z, 0.38, 0.20)
    # Exact drop marks in front of board (+z)
    W.mark('ao_board', x, cy - 0.14, z + 0.062)
    W.mark('quan_board', x, cy - 0.31, z + 0.062)
    W.mark('mieng_board', x + 0.09, hy - 0.10, z + 0.062)


def poster_panel(x, y, z, frame_col, kind):
    """Large cheerful illustrated rule poster mounted on the porch back wall."""
    pw, ph = 0.96, 0.88
    W.box((x, y, z), (pw, ph, 0.045), frame_col, 'wood', r=0.018)
    W.box((x, y, z + 0.022), (pw - 0.10, ph - 0.10, 0.022), CR, 'trim', r=0.010)
    fz = z + 0.036
    if kind == 'swimsuit':
        # Cute blue swim shirt + coral swim shorts icon + sunny badge
        W.box((x, y + 0.14, fz), (0.28, 0.24, 0.018), BL, 'prop', r=0.020)
        for s in (-1, 1):
            W.add([cap((x + s * 0.12, y + 0.21, fz), (x + s * 0.22, y + 0.13, fz), 0.045, 0.040)], BL, res=.25)
        W.add([ball((x, y + 0.16, fz + 0.015), 0.036)], YE, res=.22)
        W.box((x, y - 0.10, fz), (0.28, 0.15, 0.018), CO, 'prop', r=0.018)
        W.box((x, y - 0.03, fz + 0.004), (0.28, 0.038, 0.018), BL, 'prop', r=0.010)
        W.box((x - 0.075, y - 0.19, fz), (0.11, 0.10, 0.018), CO, 'prop', r=0.015)
        W.box((x + 0.075, y - 0.19, fz), (0.11, 0.10, 0.018), CO, 'prop', r=0.015)
        W.add([ball((x + 0.28, y + 0.26, fz + 0.008), 0.048)], '#f8dc88', res=.22)
    elif kind == 'say_no':
        # Friendly open raised palm + sunny rings = "Được nói Không!"
        W.add([cyl((x, y, fz - 0.006), (x, y, fz + 0.006), 0.27, 0.27, n=24)], '#fce2d4', res=.3)
        W.box((x, y - 0.06, fz + 0.012), (0.18, 0.16, 0.022), SK, 'prop', r=0.018)
        for dx, dy0, dy1 in ((-0.075, 0.01, 0.17), (-0.025, 0.02, 0.22), (0.025, 0.02, 0.21), (0.075, 0.00, 0.16), (-0.11, -0.07, 0.01)):
            W.add([cap((x + dx * 0.8, y + dy0, fz + 0.012), (x + dx * 1.15, y + dy1, fz + 0.012), 0.024, 0.020)], SK, res=.25)
        for dx, dy in ((-0.26, 0.20), (0.26, 0.20), (-0.28, -0.14), (0.28, -0.14)):
            W.add([ball((x + dx, y + dy, fz + 0.010), 0.028)], YE, res=.2)
    else:
        # Trusted grown-ups & child under a golden-coral heart = "Kể Ba Mẹ Ngay!"
        W.add([ell((x - 0.20, y + 0.08, fz + 0.008), 0.085, 0.085, 0.016)], SK, res=.28)
        W.box((x - 0.20, y - 0.12, fz + 0.006), (0.16, 0.26, 0.020), BL, 'prop', r=0.020)
        W.add([ell((x + 0.20, y + 0.08, fz + 0.008), 0.085, 0.085, 0.016)], SK, res=.28)
        W.box((x + 0.20, y - 0.12, fz + 0.006), (0.16, 0.26, 0.020), CO, 'prop', r=0.020)
        W.add([ell((x, y - 0.04, fz + 0.014), 0.068, 0.068, 0.016)], SK, res=.25)
        W.box((x, y - 0.18, fz + 0.012), (0.12, 0.18, 0.020), YE, 'prop', r=0.018)
        W.add([
            ell((x - 0.045, y + 0.24, fz + 0.014), 0.052, 0.048, 0.016, (0, 0, 22)),
            ell((x + 0.045, y + 0.24, fz + 0.014), 0.052, 0.048, 0.016, (0, 0, -22)),
            box((x, y + 0.19, fz + 0.014), 0.056, 0.052, 0.015, 0.012, (0, 0, 45)),
        ], '#ec7a70', res=.28)
    # Soft corner pegs
    for sx in (-1, 1):
        for sy in (-1, 1):
            W.add([ball((x + sx * (pw / 2 - 0.05), y + sy * (ph / 2 - 0.05), fz + 0.012), 0.016)], YE, res=.2)


def ocean_sofa(x, z, w=2.22, d=0.78):
    """Bright cozy ocean-blue sofa with cream piping and soft coral/yellow pillows."""
    # Wooden feet
    for sx in (-1, 1):
        for sz in (-1, 1):
            W.box((x + sx * (w / 2 - 0.14), FY + 0.05, z + sz * (d / 2 - 0.12)), (0.07, 0.10, 0.07), WD, 'wood')
    # Base frame & deep cushion seats
    W.box((x, FY + 0.20, z), (w, 0.20, d), BL, 'prop', r=0.03)
    for k in (-1, 0, 1):
        W.box((x + k * 0.62, FY + 0.34, z + 0.05), (0.60, 0.13, d - 0.16), '#62a8cc', 'prop', r=0.035)
    # Backrest & rolled armrests
    W.box((x, FY + 0.58, z - d / 2 + 0.12), (w, 0.54, 0.22), BL, 'prop', r=0.045)
    for k in (-1, 0, 1):
        W.box((x + k * 0.62, FY + 0.56, z - d / 2 + 0.22), (0.58, 0.38, 0.11), '#62a8cc', 'prop', r=0.035)
    for s in (-1, 1):
        W.box((x + s * (w / 2 - 0.11), FY + 0.44, z + 0.02), (0.22, 0.32, d - 0.04), '#4486ad', 'prop', r=0.045)
    # Throw pillows (coral & soft sunny yellow)
    W.add([ell((x - 0.72, FY + 0.50, z - 0.08), 0.16, 0.15, 0.08, (14, 24, 12))], '#f29a80', res=.35)
    W.add([ell((x + 0.72, FY + 0.50, z - 0.08), 0.16, 0.15, 0.08, (14, -24, -12))], '#f6cc68', res=.35)
    W.add([ell((x - 0.12, FY + 0.48, z - 0.10), 0.14, 0.13, 0.07, (12, 6, -4))], CR, res=.32)
    W.block(x, z, w / 2 + 0.04, d / 2 + 0.04)


def floor_lamp(x, z, shade='#f6cf78'):
    """Warm coastal standing lamp for soft dusk lighting in the living room."""
    W.add(lathe([(.15, 0), (.12, .03), (.024, .06), (.022, 1.18)], (x, FY, z)), WD, 'wood', res=.32)
    W.add(lathe([(.22, 0), (.14, .26), (0, .26)], (x, FY + 1.16, z)), shade, 'glow', res=.38)
    W.add(ell((x, FY + 1.18, z), .14, .045, .14), '#ffeaa0', 'glow', res=.28)
    W.block(x, z, 0.18)


# ═════ a · Phòng Cốm có giá phơi đồ bơi xanh cam (Trang 1 & 2)
W.zone('a')
RW_A, RD_A, RH_A = 5.6, 2.75, 2.16
ZB_A = -0.35 - RD_A + 0.04
W.room(0.0, -0.35, w=RW_A, d=RD_A, h=RH_A,
       wall=('clapboard', '#d4ecf4'),
       floor=('deck', '#dce4e8'),
       roof=('curvedtile', '#4e8ea0'),
       rtype='gable', rh=2.94, side=0.45, beam=CR, fy=FY)

# Back wall — zero overlap
W.window(-0.18, 1.38, ZB_A - 0.02, 1.24, 0.84, shutters='#346f8a', glow=True)
W.curtain(-0.18, 1.38, ZB_A + 0.02, 1.24, 0.84, BS, CR)
W.picture(-1.92, 1.42, ZB_A, 0.50, 0.36, 'star')
W.wallshelf(-1.92, 1.84, ZB_A, 0.56, 'books')
W.picture(1.00, 1.40, ZB_A, 0.42, 0.34, 'boat')
W.clock(1.00, 1.82, ZB_A, 0.12, BL)
W.door(1.92, ZB_A - 0.02, 0.78, 1.78, '#387696', y=FY)

# Cozy bed far-left back, blue-orange drying rack center, cartoon paper-doll board right-center
cozy_bed(-1.96, -2.30, 1.22, 0.70)
drying_rack(-0.24, -1.96, 1.18, 1.20)
doll_board(1.18, -1.78)

# Woven laundry basket beside rack (holds yellow swim cap `mu_boi`)
wbasket(W, -1.06, -1.86, r=0.19, h=0.22, col='#d8a868', y=FY)
W.add([ell((-1.06, FY + 0.21, -1.86), 0.15, 0.06, 0.14)], CR, res=.28)
W.block(-1.06, -1.86, 0.22)
W.mark('mu_spot', -1.06, FY + 0.26, -1.86)

# Small coastal toy chest & stool far right
W.box((2.18, FY + 0.18, -1.66), (0.50, 0.36, 0.34), BL, 'wood', r=0.02)
W.box((2.18, FY + 0.38, -1.66), (0.54, 0.06, 0.38), CR, 'trim', r=0.015)
W.block(2.18, -1.66, 0.28, 0.20)
W.rug(0.0, -1.06, 3.65, 1.46, BL, CR, '#68b2c8')
hang(0.0, 1.94, -1.52, '#a8d8ea', 0.30)
hang(-1.75, 1.96, -1.75, '#f2b8a0', 0.26)
bulbline(W, (-2.60, 2.06, -0.44), (2.60, 2.06, -0.44), n=7, sag=0.12)

# Outside Zone a (coastal yard + bridge left toward x=-25 and right toward Zone b)
pt(W, -3.28, -0.58, 0.20, 0.30, BL, fl='#ffd85a')
pt(W, 3.30, -0.58, 0.20, 0.30, CO, fl='#f29eb6')
shr(W, -4.15, -1.35, 0.46, fl='#fff0b0'); W.block(-4.15, -1.35, 0.44, 0.34)
shr(W, 4.25, -1.30, 0.48, fl='#f8c0d0'); W.block(4.25, -1.30, 0.46, 0.34)
palm(W, -4.75, -3.15, 0.95)
palm(W, 4.75, -3.35, 0.92)
W.fence(-6.2, -2.0, -3.3, -2.0, col=CR)
W.fence(3.3, -2.0, 5.8, -2.0, col=CR)
W.bench(5.2, -1.45, 1.15, BS, back=True); W.block(5.2, -1.45, 0.60, 0.28)
shr(W, 6.2, -1.55, 0.44, fl='#ffd88a'); W.block(6.2, -1.55, 0.42, 0.32)
W.house(-6.4, -5.8, w=3.2, d=2.6, wh=2.0, rh=3.1, wall=('plaster', '#eef4f8'), roof=('tiles', '#5f96aa'), ridge='#45788e')
W.window(-6.4, 1.18, -5.8, 0.72, 0.72, shutters=CO, glow=True)
lifering(W, -2.84, 1.24, -0.26, r=0.18, c=CO, yaw=12)
W.lamp(-3.65, -0.82, 1.80, '#416f88')
W.tree(-7.4, -4.2, 1.02)
W.tree(-10.5, -4.6, 1.06)


# ═════ b · Hiên nhà trưng bày poster quy tắc đồ bơi (Trang 3 & 4)
W.zone('b')
RW_B, RD_B, RH_B = 5.9, 2.65, 2.34
ZB_B = -0.35 - RD_B + 0.04
W.room(0.0, -0.35, w=RW_B, d=RD_B, h=RH_B,
       wall=('clapboard', '#fff8ec'),
       floor=('deck', '#e8caa4'),
       roof=('tiles', '#5c98b4'),
       rtype='shed', side=0.35, posts=CR, beam=CR, fy=FY)

# Cheerful scalloped bunting drape under porch beam
drape(W, 0.0, 2.20, -0.44, 5.4, 0.22, c=CO, c2=CR, n=6)
hangpot(W, -2.28, 2.18, -0.48, fl='#f29eb6', c=CO, r=0.14, drop=0.36)
hangpot(W, 2.28, 2.18, -0.48, fl='#ffe28a', c=BL, r=0.14, drop=0.36)

# Header sign (4 crisp words, centered away from top-left badge) + 3 large rule posters
W.sign('Quy Tắc Đồ Bơi', (0.0, 1.90, ZB_B + 0.08), 2.12, 0.34, bg=BL, fg=CR, edge=CO)
poster_panel(-1.42, 1.16, ZB_B + 0.02, BL, 'swimsuit')
poster_panel(0.0, 1.16, ZB_B + 0.02, CO, 'say_no')
poster_panel(1.42, 1.16, ZB_B + 0.02, TL, 'tell_parents')

# Side porch props (leave wide center clear for standing & reading posters)
W.flowerbox(-2.34, 0.44, ZB_B + 0.14, 0.64); W.block(-2.34, ZB_B + 0.14, 0.34, 0.18)
W.flowerbox(2.34, 0.44, ZB_B + 0.14, 0.64); W.block(2.34, ZB_B + 0.14, 0.34, 0.18)
W.bench(-2.18, -2.18, 0.92, BS, back=True)
W.table(2.26, -2.18, 0.62, 0.44, 0.50, col=WD, leg=CR)
vaseL(W, 2.26, FY + 0.50, -2.18, col=BL, fl='#f29eb6', s=0.95)
stool(W, 2.30, -1.28, c=CO, h=0.34, leg=WD)
W.block(2.30, -1.28, 0.18)
W.rug(0.0, -1.06, 3.85, 1.40, '#5a9cb4', CR, YE)
lifering(W, 2.94, 1.26, -0.26, r=0.18, c=BL, yaw=-10)
bulbline(W, (-2.80, 2.18, -0.42), (2.80, 2.18, -0.42), n=8, sag=0.13)

# Outside Zone b (coastal garden + bridge toward c)
pt(W, -3.45, -0.58, 0.20, 0.30, CO, fl='#ffd85a')
pt(W, 3.55, -0.58, 0.20, 0.30, TL, fl='#f29eb6')
shr(W, -4.35, -1.35, 0.48, fl='#f8c8d8'); W.block(-4.35, -1.35, 0.46, 0.34)
shr(W, 4.45, -1.30, 0.48, fl='#fff0b0'); W.block(4.45, -1.30, 0.46, 0.34)
palm(W, -4.85, -3.45, 0.96)
palm(W, 4.95, -3.25, 0.94)
W.fence(-5.8, -2.1, -3.3, -2.1, col=CR)
W.fence(3.3, -2.1, 6.2, -2.1, col=CR)
bike(W, 5.15, 0.0, -1.68, s=0.88, col=CO, yaw=-16)
W.block(5.15, -1.68, 0.48, 0.22)
W.lamp(-3.65, -1.95, 1.85, '#416f88')
W.lamp(3.75, -1.95, 1.85, '#416f88')
# Soft distant coastal cottage roof peeking beyond trees
W.house(-6.0, -7.2, w=3.4, d=2.6, wh=2.0, rh=3.2, wall=('plaster', '#eef6f4'), roof=('tiles', '#78aec0'), ridge='#4c8296')
W.house(6.0, -7.0, w=3.4, d=2.6, wh=2.0, rh=3.2, wall=('plaster', '#fff2dc'), roof=('curvedtile', '#e69878'), ridge='#b86c58')


# ═════ c · Phòng khách sáng, ghế sofa xanh biển (Trang 5, dusk)
W.zone('c')
RW_C, RD_C, RH_C = 5.8, 2.85, 2.12
ZB_C = -0.35 - RD_C + 0.04
W.room(0.0, -0.35, w=RW_C, d=RD_C, h=RH_C,
       wall=('plaster', '#f4efe6'),
       floor=('floortile', '#f8f2e8'),
       roof=('curvedtile', '#5a94b0'),
       rtype='gable', rh=2.90, side=0.45, beam=CR, fy=FY)

# Warm glowing windows + coastal picture + shelves
W.window(-1.58, 1.38, ZB_C - 0.02, 1.08, 0.84, shutters=BL, glow=True)
W.curtain(-1.58, 1.38, ZB_C + 0.02, 1.08, 0.84, BS, CR)
W.window(1.58, 1.38, ZB_C - 0.02, 1.08, 0.84, shutters=BL, glow=True)
W.curtain(1.58, 1.38, ZB_C + 0.02, 1.08, 0.84, CS, CR)
W.picture(0.0, 1.46, ZB_C, 0.72, 0.48, 'sea')
W.clock(0.0, 1.92, ZB_C, 0.12, CO)
W.wallshelf(-2.42, 1.32, ZB_C, 0.42, 'plants')
W.wallshelf(2.42, 1.32, ZB_C, 0.42, 'books')

# Centerpiece: bright ocean-blue sofa + glowing floor lamp + potted plant
ocean_sofa(-0.82, -2.38, 2.22, 0.78)
floor_lamp(-2.26, -2.42, '#f6d482')
pt(W, 0.56, -2.48, 0.19, 0.28, CO, plant='#5aa864', fl='#ffd85a', y=FY)
W.block(0.56, -2.48, 0.22)

# Low light oak coffee table holding Sổ Thám Tử & mug
TX_C, TZ_C, TH_C = 1.46, -1.78, 0.48
W.table(TX_C, TZ_C, 1.24, 0.62, TH_C, col=WD, leg=CR, id='banso')
W.box((TX_C, FY + TH_C + 0.006, TZ_C), (0.94, 0.012, 0.42), BL, 'trim')
W.box((TX_C, FY + TH_C + 0.010, TZ_C), (0.84, 0.012, 0.34), CR, 'trim')
W.mark('sothamtu', TX_C + 0.18, FY + TH_C + 0.018, TZ_C)
W.mark('cocspot', TX_C - 0.34, FY + TH_C + 0.018, TZ_C + 0.06)

# Cozy right-corner lamp table
W.table(2.38, -2.52, 0.46, 0.44, 0.52, col=WD, leg=CR)
W.add(lathe([(.07, 0), (.04, .03), (.018, .06), (.018, .17)], (2.38, FY + 0.52, -2.52)), YE, res=.32)
W.add(lathe([(.13, 0), (.08, .14), (0, .14)], (2.38, FY + 0.66, -2.52)), '#f4ac92', res=.35)
W.add(ell((2.38, FY + 0.68, -2.52), .09, .04, .09), '#ffeaa0', 'glow', res=.25)

W.rug(0.20, -1.24, 4.10, 1.62, BL, CR, CO)
hang(-0.82, 1.92, -1.76, YE, 0.30)
hang(1.46, 1.92, -1.68, CS, 0.30)

# Outside Zone c + gentle farm hint for ch09 ("Trang trại Na" — meadow & egg basket!)
pt(W, -3.35, -0.58, 0.20, 0.30, BL, fl='#ffd85a')
pt(W, 3.35, -0.58, 0.20, 0.30, CO, fl='#f8c0d0')
shr(W, -4.15, -1.35, 0.46, fl='#fff0b0'); W.block(-4.15, -1.35, 0.44, 0.34)
shr(W, 4.35, -1.30, 0.46, fl='#ffd88a'); W.block(4.35, -1.30, 0.44, 0.34)
W.fence(-5.4, -2.1, -3.3, -2.1, col=CR)
W.fence(3.3, -2.1, 6.8, -2.1, col=CR)
# Cute basket of eggs on the grass edge right outside hinting at Trang trại Na (ch09)
wbasket(W, 3.92, -1.48, r=0.19, h=0.20, col='#d8a868', fill='#fff4dc', fr=0.045, n=7)
W.block(3.92, -1.48, 0.22)
# Pennant post where the glowing notebook page flies toward Trang trại Na at t5.l5
W.add([cap((5.4, 0, -4.2), (5.4, 1.85, -4.2), 0.032)], WD, 'wood', res=.25)
W.add(extr([(0, 0), (0.56, 0.12), (0, 0.26)], 0.016, (5.42, 1.56, -4.2)), CO, res=.3)
palm(W, -4.85, -3.65, 0.94)
W.tree(6.5, -4.6, 1.06)
W.tree(9.8, -4.2, 1.04)
W.lamp(3.65, -1.85, 1.78, '#416f88')

# Far layer across all 3 zones (4-layer depth, zero blank edges)
W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
