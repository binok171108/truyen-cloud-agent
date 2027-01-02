# Chương 18 · Lời Cảm Ơn Thầm Lặng (Vụ án Bến Sạch).
# a: Bến thuyền nhỏ sạch bong "Đảo Khởi Đầu", phao xanh trắng (x -12)
# b: Đường lát có vệt bánh xe nhỏ dẫn tới nhà kho & Robot Bin cuối bến (x 0)
# c: Bàn vẽ thiệp gỗ bên bờ biển lúc hoàng hôn (x 12)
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
    seed=118,
    path='paving',
    theme_over=dict(
        ground=['#92c86e', '#b0dc80', '#80b660'],
        grass=['#cee688', '#a0cc68', '#74b05a', '#4d8f58'],
        leaf=['#3c8c72', '#5ea874', '#8cc47a', '#bcdc96'],
        mount=['#82bac8', '#a8d2dc', '#d8edf2'],
        waterCol=['#58a0ba', '#82c0d2', '#4284a2', '#d8eef2'],
        flowers=dict(pink=0.8, daisy=1.2, blue=1.2, butter=0.9),
    ),
)
track(W)
small(W, 1.0)

# Gentle coastal palette (BANG-MAU.md)
CR = '#fffaf0'     # warm cream
IV = '#f7f1e6'     # ivory wall
BL = '#3c80a6'     # coastal blue (buoys, roofs, signs)
BS = '#70bee8'     # soft sky blue
TE = '#458a88'     # coastal teal
CO = '#e8604c'     # coral accent
PE = '#f0826c'     # soft coral
YE = '#f2b84c'     # warm sunny yellow
BR = '#c49464'     # warm wood
BR_DK = '#8e6656'  # darker wood trim
ST = '#e6dcc8'     # warm stone
ST_DK = '#94a9bc'  # stone trim
WET = '#c4dce8'    # damp plank/paving sheen
TRK = '#748e9e'    # subtle wet wheel track color

# Continuous coastal bay behind all three zones; run lane z in [0.3, 1.0] stays 100% dry & clear!
W.zone('all', 0)
W.water(-26.0, 26.0, -21.5, -4.45, y=-0.16, shore=1.35)


def rope_post(x, z, h=0.50, y=None, col=BR_DK):
    """Short wooden mooring bollard with coiled cream rope."""
    gy = W._floor(x, z) if y is None else y
    W.cyl((x, gy - 0.12, z), 0.072, h + 0.12, col, prof='wood', res=.20)
    W.add([ring((x, gy + h - 0.14 + k * 0.032, z), 0.085, 0.015, n=10) for k in range(2)],
          '#e0be8e', 'prop', res=.18, bake=False)


def life_post(x, z, c=BL, yaw=0, y=None):
    """Blue-and-white safety lifebuoy ring mounted on a wooden harbor post."""
    gy = W._floor(x, z) if y is None else y
    W.box((x, gy + 0.56, z), (0.09, 1.12, 0.09), BR, 'wood', r=.012)
    W.box((x, gy + 1.13, z), (0.12, 0.05, 0.12), BR_DK, 'wood', r=.01)
    lifering(W, x, gy + 0.72, z + 0.09, r=0.22, c=c, yaw=yaw)
    W.block(x, z, 0.14, 0.14)
    W.clear(x - 0.16, x + 0.16, z - 0.16, z + 0.16)


def bw_buoy(x, z, y=-0.16, s=0.92, yaw=18):
    """Blue-and-white coastal harbor buoy floating gently in the bay."""
    buoy(W, x, z, y=y, s=s, c0=BL, c1=CR, yaw=yaw)


def shore_rock(x, z, r=0.28, y=None):
    """Rounded pale coastal boulder framing the harbor edge."""
    gy = W.h(W.x0 + x, z) if y is None else y
    W.add([ell((x, gy + r * 0.42, z), r * 1.15, r * 0.56, r * 0.88, (0, 18, 0))],
          lambda P, n: mix('#a6b4bc', ST, ss(n[:, 1], -0.2, 0.85)), 'stone', res=.20)
    W.clear(x - r, x + r, z - r * 0.8, z + r * 0.8)


def wheel_track_strip(x0, x1, z, y=0.017, half_sep=0.09, col=TRK):
    """Thin damp double wheel-track lines inlaid along the paved harbor path."""
    L = x1 - x0
    cx = (x0 + x1) / 2
    for s in (-1, 1):
        W.box((cx, y, z + s * half_sep), (L, 0.008, 0.045), col, 'stone', r=0.003, bake=False)


def crate(x, z, s=0.38, col=BR, y=None):
    """Wooden harbor storage crate."""
    gy = W._floor(x, z) if y is None else y
    W.box((x, gy + s * 0.5, z), (s * 1.12, s, s * 0.96), col, 'wood', r=0.016)
    W.box((x, gy + s * 0.5, z + s * 0.49), (s * 0.98, 0.05, 0.025), BR_DK, 'wood', r=0.005)
    W.box((x, gy + s * 0.5, z + s * 0.49), (0.05, s * 0.84, 0.025), BR_DK, 'wood', r=0.005)
    W.block(x, z, s * 0.62, s * 0.54)
    W.clear(x - s * 0.7, x + s * 0.7, z - s * 0.6, z + s * 0.6)


def stacked_buoys(x, z, y=None):
    """Decorative pair of spare blue-white buoys beside the storage shed."""
    gy = W._floor(x, z) if y is None else y
    for k, (dx, dy, c) in enumerate(((0, 0.14, BL), (0.06, 0.34, CR))):
        W.add([ring((x + dx, gy + dy, z), 0.19, 0.062, n=12)], c, 'prop', res=.20, bake=False)
    W.block(x, z, 0.25)
    W.clear(x - 0.32, x + 0.32, z - 0.30, z + 0.30)


def lighthouse_island(x, z, s=1.0):
    """Cute distant cream-and-blue coastal lighthouse on a rocky bay island."""
    W.add([ell((x, -0.10, z), 2.3 * s, 0.72 * s, 1.8 * s)],
          lambda P, n: mix('#98a8b2', '#e6dcc8', ss(n[:, 1], -0.2, 0.9)), 'stone', res=.22, bake=False)
    W.add([cyl((x, 0.32 * s, z), (x, 3.75 * s, z), 0.58 * s, 0.38 * s, n=12)],
          lambda P, n: mix(CR, BL, ss(np.sin(P[:, 1] * 4.4 / s), 0.25, 0.45) * 0.85), 'architecture', res=.22, bake=False)
    W.add([cyl((x, 3.70 * s, z), (x, 4.30 * s, z), 0.44 * s, 0.44 * s, n=10)], '#ffeaa0', 'glow', res=.20, bake=False)
    W.add([cyl((x, 4.26 * s, z), (x, 4.90 * s, z), 0.56 * s, 0.05 * s, n=10)], CO, 'roof', res=.22, bake=False)


# ═════ a · Bến thuyền nhỏ sạch bong "Đảo Khởi Đầu" (Trang 1 & Trang 2)
W.zone('a')
# Clean sunlit wooden pier deck jutting out over the bay
W.pier(-3.3, 2.7, -4.85, -1.15, y=0.06, col='#f4e4c8', posts=True)
# Wide paved shore apron tying the pier seamlessly to the continuous coastal path (z=0.44)
W.paving(-3.8, 3.6, -1.18, -0.10, 'paving', '#f3ebe0', y=0.014)
W.clear(-3.85, 3.65, -4.95, -0.05)

# Soft organic damp-wood sheen patches on the clean wooden dock ("ván gỗ còn ướt")
for wx, wz, rx, rz in ((-0.75, -2.85, 0.72, 0.30), (0.35, -2.52, 0.92, 0.34), (-0.18, -3.52, 0.80, 0.28)):
    W.add([ell((wx, 0.0615, wz), rx, 0.004, rz)], '#d8c2a0', 'wood', res=.18, bake=False)

# Clean wooden corner bollards with coiled cream rope
rope_post(-3.12, -4.65, h=0.46)
rope_post(-3.12, -1.36, h=0.44)
rope_post(2.52, -4.65, h=0.46)
rope_post(2.52, -1.36, h=0.44)
rope_post(-0.28, -4.65, h=0.42)

# Blue-and-white buoys floating around the clean dock + lifering on shore post
bw_buoy(-2.45, -6.15, s=0.92, yaw=18)
bw_buoy(1.45, -6.45, s=0.95, yaw=-22)
bw_buoy(4.55, -7.20, s=0.88, yaw=12)
life_post(-3.65, -1.55, c=BL)

# Moored blue-and-cream wooden boat ("đi thuyền tới bến Đảo Khởi Đầu")
fishboat(W, -5.05, -5.85, y=-0.16, L=2.65, hull=BL, band=CR, yaw=14, cabin='#fff4dc')
# Distant sailboat gliding across the bay for 4-layer depth
sailship(W, 2.8, -12.6, y=-0.16, s=0.90, hull='#98704e', sail='#fff6e2', yaw=-14)

# Island harbor sign positioned cleanly back-left, never blocking actors or top-left badge
W.sign('Đảo Khởi Đầu', (-2.38, 1.32, -3.72), 1.50, 0.30, bg=BL, fg=CR, edge=BR, post=True)

# Subtle wheel track leading rightward off the wet wooden pier toward Zone B's storage shed
wheel_track_strip(0.95, 2.65, -2.55, y=0.066, half_sep=0.09, col=TRK)
wheel_track_strip(2.85, 8.20, -2.10, y=0.017, half_sep=0.09, col=TRK)

# Story anchor marks on the clean pier
W.mark('vetbanh_a1', -0.25, 0.065, -2.55)
W.mark('vetbanh_a2', 0.56, 0.065, -2.55)
W.mark('thungrac_a', 1.98, 0.06, -1.96)
W.block(1.98, -1.96, 0.22)
W.clear(1.66, 2.30, -2.28, -1.64)
W.mark('giaygoi_a', -0.82, 0.066, -1.82)
W.mark('buoy_spot_a', -3.65, 0.72, -1.42)

# Foreground/side coastal plants & harbor lamps (kept off run lane z in [0.3, 1.0])
shore_rock(-4.35, -3.75, 0.28)
shore_rock(3.55, -3.85, 0.26)
palm(W, -4.55, -1.45, s=0.94)
palm(W, 4.35, -2.85, s=0.92)
pt(W, -3.95, -0.58, 0.20, 0.30, BL, fl=YE)
pt(W, 3.65, -0.58, 0.20, 0.30, PE, fl=CR)
shr(W, -5.25, -1.25, 0.46, fl='#f29eb6')
shr(W, 4.65, -1.32, 0.44, fl='#fff0b0')
W.lamp(-3.95, -1.12, 1.80, BL)
W.lamp(3.75, -1.18, 1.80, BL)
reeds(W, -4.1, -4.15, n=6, h=0.66, y=-0.04)
reeds(W, 3.9, -4.25, n=6, h=0.62, y=-0.04)

# Connector a -> b (harbor promenade with rope railing, bench & wet wheel tracks)
W.fence(2.85, -3.65, 8.20, -3.65, kind='rope', col=BR_DK)
W.paving(3.55, 8.40, -2.85, -0.10, 'paving', '#efe8da', y=0.012)
W.bench(5.85, -2.95, 1.18, BL, back=True)
shr(W, 5.15, -1.42, 0.42, fl='#a8dcf8')
shr(W, 7.15, -1.45, 0.44, fl='#f8c0d0')
shore_rock(6.45, -3.92, 0.28)
bw_buoy(7.25, -6.55, s=0.88, yaw=-15)


# ═════ b · Đường lát có vệt bánh xe nhỏ dẫn tới nhà kho & Robot Bin (Trang 3 & Trang 4)
W.zone('b')
# Wide seaside paved courtyard linking seamlessly to path z=0.44
W.paving(-4.8, 4.8, -3.95, -0.10, 'paving', '#f2ece0', y=0.012)

# Wet wheel track trail curving gently along the paving toward the shed & Bin
wheel_track_strip(-4.7, 0.45, -2.10, y=0.017, half_sep=0.09, col=TRK)

# Charming compact coastal storage shed ("Nhà Kho") at back-left — door left, one shuttered window right, ZERO overlap!
W.house(-2.05, -3.15, w=3.6, d=2.0, wh=1.96, rh=2.96, axis='x',
        wall=('clapboard', IV), roof=('tiles', BL), ridge='#2c6688', base='#dcd4c4', corner=CR, trimcol=CR)
W.door(-2.82, -3.15, 0.82, 1.66, TE)
W.window(-1.26, 1.18, -3.15, 0.66, 0.58, shutters=PE, glow=True)
W.sign('Nhà Kho', (-2.05, 1.98, -2.95), 1.16, 0.28, bg=BL, fg=CR, edge=BR)

# Cozy shed accessories beside left wall
crate(-4.15, -2.95, s=0.38, col=BR, y=0.012)
stacked_buoys(-4.10, -2.28, y=0.012)
pt(W, -3.48, -2.86, 0.16, 0.26, PE, fl=YE, y=0.012)
pt(W, -0.58, -2.86, 0.16, 0.26, BL, fl=CR, y=0.012)

# Harbor end rope railing overlooking the sea right behind Bin
W.fence(-0.18, -3.65, 4.65, -3.65, kind='rope', col=BR_DK)
rope_post(0.18, -3.65, h=0.52)
rope_post(2.95, -3.65, h=0.52)
life_post(3.55, -3.28, c=BL, y=0.012)

# Offshore buoys & gentle coral-and-cream boat for coastal contrast
bw_buoy(1.25, -6.20, s=0.92, yaw=20)
bw_buoy(4.15, -7.85, s=0.88, yaw=-18)
fishboat(W, 2.65, -10.8, y=-0.16, L=2.25, hull=PE, band=CR, yaw=-16, cabin=CR)

# Small decorative glowing harbor bollard tucked right beside shed corner (never behind Cốm!)
W.cyl((-0.44, 0.012, -3.02), 0.072, 0.54, '#4a687c', prof='prop', res=.20)
W.add([ell((-0.44, 0.60, -3.02), 0.082, 0.090, 0.082)], '#ffeaa0', 'glow', res=.20, bake=False)
W.block(-0.44, -3.02, 0.12)

# Marks for Zone B props
W.mark('vetbanh_b', -1.25, 0.016, -2.10)
W.mark('vochai_b', 0.68, 0.014, -1.52)
W.mark('maugay_b', 1.24, 0.014, -1.68)
W.mark('thungrac_b', 2.28, 0.012, -2.38)
W.block(2.28, -2.38, 0.22)
W.clear(1.96, 2.60, -2.70, -2.06)

# Side plants, rocks & lamps
palm(W, -4.75, -1.55, s=0.94)
palm(W, 4.75, -2.45, s=0.90)
pt(W, -4.25, -0.62, 0.20, 0.30, BL, fl=CR)
pt(W, 4.18, -0.62, 0.20, 0.30, TE, fl=YE)
shr(W, -5.08, -1.28, 0.44, fl='#fff0b0')
shr(W, 5.15, -1.32, 0.44, fl='#f29eb6')
W.lamp(-3.65, -1.08, 1.82, BL)
W.lamp(3.85, -1.12, 1.82, BL)
shore_rock(1.45, -3.95, 0.26)
shore_rock(3.85, -3.95, 0.28)
reeds(W, 2.15, -4.25, n=6, h=0.64, y=-0.04)

# Connector b -> c (seaside walkway with bench, shrubs, rope rail & palm)
W.fence(4.65, -3.65, 8.20, -3.65, kind='rope', col=BR_DK)
W.paving(4.65, 8.20, -2.95, -0.10, 'paving', '#efe6d4', y=0.012)
W.bench(6.15, -2.95, 1.18, BR, back=True)
shr(W, 5.45, -1.42, 0.42, fl=CR)
shr(W, 7.25, -1.42, 0.44, fl=YE)
palm(W, 6.95, -3.15, s=0.90)
bw_buoy(6.65, -6.45, s=0.86, yaw=16)


# ═════ c · Bàn vẽ thiệp gỗ bên bờ biển (Trang 5, hoàng hôn dusk)
W.zone('c')
# Wide coastal paved terrace
W.paving(-4.8, 4.8, -3.95, -0.10, 'paving', '#efe6d4', y=0.012)
# Subtle warm wooden inlay mat under the card-drawing table (flush visual layer, y=0.016)
W.box((-0.68, 0.016, -1.96), (2.48, 0.008, 1.68), '#e6d0ae', 'wood', tex='deck', r=0.003, bake=False)

# Harbor rope railing overlooking the dusk bay & distant mountains
W.fence(-4.65, -3.72, 4.65, -3.72, kind='rope', col=BR_DK)
life_post(-3.65, -3.45, c=BL, y=0.012)
rope_post(3.55, -3.72, h=0.50)

# Warm string lights arched neatly high behind the tables for cozy dusk atmosphere
for lx in (-3.42, 3.18):
    W.cyl((lx, 0.012, -3.38), 0.055, 2.24, BR_DK, prof='wood', res=.18)
    W.block(lx, -3.38, 0.10)
bulbline(W, (-3.42, 2.18, -3.38), (3.18, 2.18, -3.38), n=10, sag=0.25,
         cols=('#ffeaa0', '#ffa488', '#8cd8e8', '#b8e89c'))

# Cute harbor corner sign positioned clear of left string-light pole & top-left badge
W.sign('Góc Vẽ Thiệp', (-1.98, 1.44, -3.35), 1.38, 0.28, bg=BL, fg=CR, edge=BR, post=True)

# Low wooden card-drawing table by the sea so Cốm's smiling face shines clearly above it!
TX, TZ, TW, TD, TH = -0.68, -1.94, 1.68, 0.72, 0.45
W.table(TX, TZ, TW, TD, TH, id='banve', col=BR, leg=BR_DK, y=0.012)
W.box((TX, TH + 0.018, TZ), (1.36, 0.010, 0.50), BS, 'trim')
W.box((TX, TH + 0.022, TZ), (1.24, 0.010, 0.42), CR, 'trim')

# Decorative colored-pencil cup on the back-left corner of the card table
W.cyl((TX - 0.70, TH + 0.024, TZ - 0.20), 0.045, 0.09, PE, prof='prop', res=.18)
for px, pz, pc in ((-0.72, -0.19, CO), (-0.68, -0.21, YE), (-0.70, -0.17, BL)):
    W.cyl((TX + px, TH + 0.08, TZ + pz), 0.009, 0.08, pc, prof='prop', res=.12)

# Clear spaced marks on the card table: card left-center (clear of Cốm!), stickers right-side generously spaced
W.mark('thiep_spot', TX - 0.28, TH + 0.028, TZ - 0.02)
W.mark('mat_troi_start', TX + 0.14, TH + 0.028, TZ + 0.06)
W.mark('ben_sach_start', TX + 0.52, TH + 0.028, TZ + 0.06)

# Side detective notebook desk nudged right so Bin stays 100% outside s5b6 close-up!
SX, SZ, SH = 2.26, -1.92, 0.52
W.table(SX, SZ, 0.96, 0.62, SH, id='banso', col='#c89668', leg=BR_DK, y=0.012)
W.box((SX, SH + 0.018, SZ), (0.72, 0.010, 0.44), '#a894d2', 'trim')
W.box((SX, SH + 0.022, SZ), (0.64, 0.010, 0.36), '#ede6fa', 'trim')
W.mark('sothamtu', SX - 0.06, SH + 0.028, SZ + 0.02)

# Warm glowing dusk desk lamp on right back corner of the detective desk
W.add(lathe([(.065, 0), (.038, .03), (.016, .06), (.016, .16)], (SX + 0.32, SH + 0.022, SZ - 0.18)), YE, res=.24)
W.add(lathe([(.115, 0), (.072, .13), (0, .13)], (SX + 0.32, SH + 0.15, SZ - 0.18)), PE, res=.24)
W.add(ell((SX + 0.32, SH + 0.16, SZ - 0.18), .08, .036, .08), '#ffeaa0', 'glow', res=.20)

# Offshore buoys, distant lighthouse island (scaled so roof clears top frame!) & horizon framing
bw_buoy(-2.15, -6.20, s=0.92, yaw=-14)
bw_buoy(1.85, -6.65, s=0.94, yaw=20)
lighthouse_island(6.4, -14.2, s=0.84)
sailship(W, -3.2, -12.8, y=-0.16, s=0.86, hull='#98704e', sail='#fff6e2', yaw=16)

# Cozy seaside plants, rocks & warm dusk lamps
palm(W, -4.55, -1.65, s=0.94)
palm(W, 4.65, -2.05, s=0.92)
pt(W, -3.92, -0.62, 0.20, 0.30, CO, fl=YE)
pt(W, 3.92, -0.62, 0.20, 0.30, BL, fl=CR)
shr(W, -5.05, -1.32, 0.44, fl='#f29eb6')
shr(W, 5.05, -1.32, 0.44, fl='#fff0b0')
W.lamp(-3.65, -1.25, 1.82, BL)
W.lamp(3.65, -1.25, 1.82, BL)
shore_rock(-2.85, -4.02, 0.26)
shore_rock(2.85, -4.02, 0.28)
W.bench(-2.65, -2.92, 1.08, BR, back=True)

W.zone('all', 0)
forest_dry(W, 0.52, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
