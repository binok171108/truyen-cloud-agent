# Chương 14 · Nỗi Sợ Thuyết Trình.
# a: Phòng nhạc nhà Én (x -12) · b: Bếp nhà Nếp hồng đào (x 0) · c: Sân khấu gỗ nhỏ kể chuyện (x 12)
import sys, os, math, random
import numpy as np

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))

from worldlib import *
from lite import *
from kitchen import fridge, tilewall, potrail, hood, jars, mixbowl

W = World(
    CH_DIR,
    zones=dict(a=-12, b=0, c=12),
    theme='lavender',
    seed=114,
    path='tiles',
    theme_over=dict(
        ground=['#98c076', '#add086', '#88b068'],
        grass=['#c4dc88', '#98c46e', '#72a860', '#4c8858'],
        leaf=['#4c8e72', '#6ea872', '#94c07e', '#bcd698'],
        flowers=dict(lavender=1.3, pink=1.0, daisy=1.1, butter=0.9),
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR = '#fffaf0'
LV = '#a98ad6'
LV_SOFT = '#cab8e8'
PE = '#f0a694'
PE_WALL = '#f9eae2'
LV_WALL = '#f1ecf7'
YE = '#f2b84c'
GL = '#ffeaa0'
TE = '#4a88a6'
WD = '#b88a60'
DK = '#5c4c60'


def note_wall(x, y, z, col=LV, s=1.0):
    """Light sculptural musical eighth-note decor mounted on the music room wall."""
    W.add([ell((x - .04 * s, y - .08 * s, z + .02), .046 * s, .036 * s, .016, (0, 0, 22)),
           cap((x, y - .07 * s, z + .02), (x, y + .11 * s, z + .02), .012 * s, .011 * s),
           box((x + .035 * s, y + .095 * s, z + .02), .042 * s, .016 * s, .012, .004, (0, 0, -18))],
          col, 'trim', res=.24, bake=False)


def upright_piano(x, z):
    """Warm wooden upright piano with cream/plum keys, sheet music, and gold pedals."""
    y = W._floor(x, z)
    # Main wood cabinet
    W.box((x, y + 0.56, z), (1.16, 1.08, 0.44), '#a87654', 'wood')
    W.box((x, y + 1.12, z), (1.22, 0.08, 0.48), '#c49464', 'wood')
    W.box((x, y + 0.06, z + 0.02), (1.20, 0.12, 0.48), '#8e6246', 'wood')
    # Upper front decorative panel
    W.box((x, y + 0.86, z + 0.23), (0.98, 0.34, 0.02), '#c89a6e', 'trim')
    W.box((x, y + 0.86, z + 0.242), (0.86, 0.24, 0.012), LV_SOFT, 'trim')
    # Keyboard ledge protruding forward
    W.box((x, y + 0.58, z + 0.28), (1.14, 0.10, 0.24), '#a87654', 'wood')
    # Cream white keys bed
    W.box((x, y + 0.64, z + 0.31), (1.02, 0.04, 0.16), CR, 'trim')
    # Plum-dark black keys
    for i in range(12):
        if i in (2, 6, 10):
            continue
        kx = x - 0.44 + i * 0.080
        W.box((kx, y + 0.668, z + 0.275), (0.042, 0.036, 0.092), DK, 'trim')
    # Gold foot pedals
    for dx in (-0.12, 0.0, 0.12):
        W.box((x + dx, y + 0.09, z + 0.26), (0.045, 0.035, 0.07), YE, 'trim')
    # Open sheet music resting on music ledge
    W.box((x, y + 0.82, z + 0.26), (0.36, 0.24, 0.016), CR, 'trim', rot=(-12, 0, 0))
    W.box((x - 0.09, y + 0.82, z + 0.27), (0.12, 0.015, 0.008), DK, 'trim', rot=(-12, 0, 0))
    W.box((x + 0.09, y + 0.85, z + 0.27), (0.12, 0.015, 0.008), DK, 'trim', rot=(-12, 0, 0))
    W.block(x, z + 0.06, 0.62, 0.36)
    W.clear(x - 0.72, x + 0.72, z - 0.30, z + 0.56)


def cupcake_cabinet(x, z):
    """Cute peach-and-cream pastry cabinet displaying pastel cupcakes (Nếp's cozy hiding corner!)."""
    y = W._floor(x, z)
    # Lower wood cabinet
    W.box((x, y + 0.34, z), (0.98, 0.66, 0.44), '#e8c4b4', 'wood')
    W.box((x - 0.22, y + 0.34, z + 0.228), (0.40, 0.50, 0.02), '#fdf2ea', 'trim')
    W.box((x + 0.22, y + 0.34, z + 0.228), (0.40, 0.50, 0.02), '#fdf2ea', 'trim')
    W.add([ell((x - 0.08, y + 0.34, z + 0.248), 0.022), ell((x + 0.08, y + 0.34, z + 0.248), 0.022)], YE, res=.16)
    # Counter top
    W.box((x, y + 0.69, z + 0.02), (1.04, 0.06, 0.48), CR, 'trim')
    # Upper display hutch framing
    W.box((x, y + 1.12, z - 0.02), (0.96, 0.82, 0.40), '#f6dfd4', 'wood')
    # Pale blue glass display backing
    W.box((x, y + 1.12, z + 0.16), (0.84, 0.68, 0.03), '#d8eef4', 'trim')
    # Shelf divider & crown trim
    W.box((x, y + 1.08, z + 0.08), (0.88, 0.04, 0.26), CR, 'trim')
    W.box((x, y + 1.54, z), (1.06, 0.08, 0.46), '#e8927c', 'trim')
    # Little cupcakes neatly lined on both shelves (facing forward!)
    for sy in (y + 0.80, y + 1.18):
        for k, cx in enumerate((-0.26, 0.0, 0.26)):
            fc = ('#f29eb6', '#ffd872', '#b8d8f0')[(k + (1 if sy > 1 else 0)) % 3]
            W.add([cyl((x + cx, sy - 0.07, z + 0.185), (x + cx, sy, z + 0.185), 0.040, 0.050, n=10)], '#c49464', res=.22, bake=False)
            W.add([ell((x + cx, sy + 0.02, z + 0.185), 0.052, 0.032, 0.048)], fc, res=.20, bake=False)
            W.add([ell((x + cx, sy + 0.058, z + 0.185), 0.015)], '#e8604c', res=.16, bake=False)
    W.block(x, z, 0.56, 0.30)
    W.clear(x - 0.65, x + 0.65, z - 0.32, z + 0.38)


def cake_oven_counter(x, z, w=2.0, d=0.46, h=0.68):
    """Peach kitchen counter with a warm glowing baking oven center."""
    y = W._floor(x, z)
    W.box((x, y + h / 2, z), (w, h, d), '#f4d2c4', 'wood')
    W.box((x, y + h + 0.025, z + 0.02), (w + 0.08, 0.05, d + 0.06), CR, 'trim')
    # Oven door center
    W.box((x + 0.08, y + h * 0.44, z + d / 2 + 0.01), (0.64, 0.44, 0.028), '#e69882', 'trim')
    W.box((x + 0.08, y + h * 0.42, z + d / 2 + 0.024), (0.44, 0.24, 0.014), GL, 'glow')
    W.box((x + 0.08, y + h * 0.72, z + d / 2 + 0.030), (0.42, 0.028, 0.022), CR, 'trim')
    # Oven knobs
    for dx in (-0.18, 0.0, 0.18):
        W.add([ell((x + 0.08 + dx, y + h * 0.84, z + d / 2 + 0.026), 0.022)], DK, res=.16, bake=False)
    # Side drawers
    for sx in (-0.64, 0.72):
        W.box((x + sx, y + h * 0.66, z + d / 2 + 0.01), (0.42, 0.20, 0.02), '#fdf2ea', 'trim')
        W.box((x + sx, y + h * 0.30, z + d / 2 + 0.01), (0.42, 0.32, 0.02), '#fdf2ea', 'trim')
        W.add([ell((x + sx, y + h * 0.66, z + d / 2 + 0.028), 0.020)], YE, res=.16, bake=False)
    W.block(x, z, w / 2 + 0.04, d / 2 + 0.04)
    W.clear(x - w / 2 - 0.1, x + w / 2 + 0.1, z - d / 2 - 0.1, z + d / 2 + 0.1)


# ═════ a · Phòng nhạc nhà Én (Trang 1)
W.zone('a')
RX, RZ, RW, RD, RH = 0.0, -0.35, 5.2, 2.75, 2.22
ZB = RZ - RD + 0.04  # -3.06
W.room(RX, RZ, w=RW, d=RD, h=RH,
       wall=('plaster', LV_WALL),
       floor=('deck', '#f5e8d8'),
       roof=('tiles', '#8b8ab8'),
       rtype='gable', rh=2.92, side=0.42, beam=CR, ridge='#6a5668')

# Back wall: window center + pale lavender curtains + music notes + clear sign + shelf
W.window(0.18, 1.24, ZB - 0.02, 1.04, 0.70, shutters=LV, glow=True)
W.curtain(-0.40, 1.28, ZB + 0.08, 0.40, 1.12, col=LV_SOFT, col2='#fff6ec')
W.curtain(0.76, 1.28, ZB + 0.08, 0.40, 1.12, col=LV_SOFT, col2='#fff6ec')
W.sign('Phòng Nhạc Én', (0.18, 1.88, ZB + 0.06), 1.65, 0.28, bg='#8b76b0', fg=CR, edge='#5c4c70')
note_wall(-1.02, 1.62, ZB, LV, 0.95)
note_wall(1.26, 1.66, ZB, YE, 0.85)
W.clock(-0.98, 1.94, ZB, 0.12, LV)
W.wallshelf(1.26, 1.20, ZB, 0.54, 'plants')
W.shelf(2.02, -2.74, 0.82, 1.68, 0.28, 4, fill='books', col='#96725a')
W.block(2.02, -2.74, 0.44, 0.18)

# Wooden upright piano + bench on left
upright_piano(-1.62, -2.52)
W.bench(-1.62, -1.86, 0.76, '#b88a60', back=False)

# Cozy lavender rug under music spot & standing mic
W.rug(0.28, -1.52, 2.75, 1.48, '#c8b6e6', '#fff6ec', '#8b76b0')
hang(-1.52, 1.88, -1.52, '#f2c868', 0.24)
hang(1.52, 1.88, -1.52, '#f2c868', 0.24)
# Corner bunting swags keeping center sign 100% clear!
W.bunting((-2.48, 2.08, -0.35), (-1.18, 2.12, -0.35), n=5, sag=0.14,
          cols=(LV_SOFT, '#ffe08a', '#f6b8c4', '#fff6ec', '#a8d4e4'))
W.bunting((1.18, 2.12, -0.35), (2.48, 2.08, -0.35), n=5, sag=0.14,
          cols=('#a8d4e4', '#fff6ec', '#f6b8c4', '#ffe08a', LV_SOFT))

# Small low round lavender cushion beside piano & decorative floor vase on far right
W.add([ell((-2.22, 0.10, -1.24), 0.22, 0.08, 0.20)], '#f29eb6', res=.26, bake=False)
pt(W, 2.22, -1.04, 0.18, 0.28, LV, fl='#ffe08a')

# Marks for props in Zone a (all 3 pawprints centered clearly on wood/rug edge!)
W.mark('microspot_a', 0.86, 0.05, -1.96)
W.mark('gianhac_a', -0.26, 0.05, -2.30)
W.mark('dauchan1', 0.44, 0.054, -1.26)
W.mark('dauchan2', 1.04, 0.054, -1.20)
W.mark('dauchan3', 1.64, 0.054, -1.14)

# Yard outside Zone a & transition bridge toward Zone b (z < -0.2 to keep run lane clear!)
pt(W, -3.15, -0.58, 0.20, 0.30, '#8b76b0', fl='#f29eb6')
pt(W, 3.22, -0.58, 0.20, 0.30, '#4a88a6', fl='#ffd85a')
shr(W, -4.10, -1.55, 0.46, fl='#e6d4f8')
shr(W, 4.18, -1.55, 0.46, fl='#fff0b8')
W.fence(-6.0, -2.0, -3.4, -2.0, col=CR)
W.fence(3.4, -2.0, 6.2, -2.0, col=CR)
W.bench(5.75, -1.45, 1.18, '#c49464', back=True)
shr(W, 6.25, -2.65, 0.52, fl='#f8c8d8')
W.tree(-4.95, -3.8, 1.02)
W.tree(5.15, -3.9, 1.00)
W.house(-6.5, -5.9, w=3.2, d=2.6, wh=2.0, rh=3.1, wall=('plaster', '#f7f1e6'), roof=('tiles', '#7a9cb8'), ridge='#567890')
W.window(-6.5, 1.15, -5.9, 0.72, 0.72, shutters=LV, glow=True)
W.lamp(-3.55, -0.92, 1.75, '#5c6d86')
W.lamp(3.55, -0.92, 1.75, '#5c6d86')


# ═════ b · Bếp nhà Nếp hồng đào (Trang 2 & Trang 3)
W.zone('b')
RW2, RD2, RH2 = 5.3, 2.75, 2.22
ZB2 = RZ - RD2 + 0.04
W.room(0.0, RZ, w=RW2, d=RD2, h=RH2,
       wall=('plaster', '#f9ece6'),
       floor=('floortile', '#e8eef0'),
       roof=('curvedtile', '#e89078'),
       rtype='gable', rh=2.92, side=0.42, beam=CR, ridge='#a86058')

# Back wall kitchen fittings (neatly spaced, zero overlap!)
tilewall(W, 0.08, 0.96, ZB2, 2.75, 0.60, '#f4fafc', '#a8d4dc', 0.14)
fridge(W, -2.10, -2.70, col='#7cc2cc', h=1.62, w=0.66, d=0.54)
cupcake_cabinet(1.88, -2.72)  # Nếp's hiding corner on right side!
cake_oven_counter(-0.18, -2.78, w=2.0, d=0.46, h=0.68)
W.window(-0.82, 1.44, ZB2 - 0.02, 0.88, 0.64, shutters='#6aa8be', glow=True)
hood(W, -0.10 + 0.56, 1.40, ZB2, w=0.76, col='#f4fafc', trim_='#74a8b8')
potrail(W, -1.40, -0.18, 1.16, ZB2, items='plc')
jars(W, -0.98, 0.72, -2.74, cols=('#f2b84c', '#e88a76', '#88c4d8', '#fff4dc'), gap=0.11)
mixbowl(W, 0.42, 0.72, -2.76)
W.sign('Bếp Nhà Nếp', (0.36, 1.90, ZB2 + 0.06), 1.60, 0.28, bg='#5c98b0', fg=CR, edge='#4c6070')
W.clock(1.24, 1.76, ZB2, 0.11, '#5c98b0')

# Low central prep & card-ordering table (0.48 m tall, spacious walkway behind!)
TX, TZ, TH = -0.18, -1.46, 0.48
W.table(TX, TZ, 1.66, 0.66, TH, id='banbep', col='#d8a878', leg='#96725a')
# Soft runner mat with 3 distinct target slot frames for Cards 1, 2, 3
W.box((TX, TH + 0.008, TZ), (1.42, 0.014, 0.54), '#e6f0f4', 'trim')
for k, slot_col in enumerate(('#6cb0cc', '#f2cc6c', '#ea9e90')):
    sx = TX + (k - 1) * 0.45
    W.box((sx, TH + 0.016, TZ - 0.16), (0.30, 0.012, 0.14), slot_col, 'trim')
    W.box((sx, TH + 0.020, TZ - 0.16), (0.24, 0.010, 0.10), CR, 'trim')

# Card slots (back row) & shuffled starting positions (front row)
W.mark('slot1', TX - 0.45, TH + 0.024, TZ - 0.16)
W.mark('slot2', TX,        TH + 0.024, TZ - 0.16)
W.mark('slot3', TX + 0.45, TH + 0.024, TZ - 0.16)
# Shuffled start order: Card 2 left, Card 3 center, Card 1 right
W.mark('card_s1', TX + 0.45, TH + 0.024, TZ + 0.16)
W.mark('card_s2', TX - 0.45, TH + 0.024, TZ + 0.16)
W.mark('card_s3', TX,        TH + 0.024, TZ + 0.16)
W.mark('khaybanh_b', -0.92, 0.72, -2.72)

# Small corner stool beside cupcake cabinet holding cards 2 & 3 in Scene 2
stool(W, 1.38, -2.14, c='#f29eb6', h=0.34, leg='#96725a')
W.mark('stool_card2', 1.30, 0.35, -2.12)
W.mark('stool_card3', 1.48, 0.35, -2.10)
W.mark('bongtho_b', 0.34, 0.92, -1.78)

# Rug, warm pendant lamps, corner bunting swags (clear of center sign!)
W.rug(TX, -1.24, 2.70, 1.46, '#a8d2dc', '#f8fafc', '#5a9cb4')
hang(-1.46, 1.88, -1.52, '#f2c868', 0.24)
hang(1.42, 1.88, -1.52, '#f2c868', 0.24)
W.bunting((-2.52, 2.08, -0.35), (-1.22, 2.12, -0.35), n=5, sag=0.14,
          cols=('#f6b4a4', '#ffe08a', '#fff6ec', '#a8d8d0', '#e2c8f0'))
W.bunting((1.22, 2.12, -0.35), (2.52, 2.08, -0.35), n=5, sag=0.14,
          cols=('#e2c8f0', '#a8d8d0', '#fff6ec', '#ffe08a', '#f6b4a4'))

# Yard outside Zone b & transition bridge toward Zone c
pt(W, -3.28, -0.58, 0.20, 0.30, '#e88a76', fl='#fff0b0')
pt(W, 3.28, -0.58, 0.20, 0.30, '#4a88a6', fl='#f29eb6')
shr(W, -4.35, -1.55, 0.46, fl='#f8c0d0')
shr(W, 4.35, -1.55, 0.46, fl='#e6d4f8')
W.fence(-6.0, -2.0, -3.5, -2.0, col=CR)
W.fence(3.5, -2.0, 6.2, -2.0, col=CR)
W.bench(5.78, -1.48, 1.18, '#c49464', back=True)
shr(W, 6.32, -2.65, 0.50, fl='#ffe698')
W.tree(-5.05, -3.9, 1.00)
W.tree(5.15, -3.9, 1.02)
W.lamp(-3.65, -0.92, 1.75, '#5c6d86')
W.lamp(3.65, -0.92, 1.75, '#5c6d86')


# ═════ c · Sân khấu gỗ nhỏ có đèn dây vàng (Trang 4 & Trang 5)
W.zone('c')
SX, SZ, SW, SD, SH = 0.0, -2.42, 4.6, 1.76, 0.18
W.deck(SX - SW / 2, SX + SW / 2, SZ - SD / 2, SZ + SD / 2, SH)
W.clear(SX - SW / 2 - 0.35, SX + SW / 2 + 0.35, SZ - SD / 2 - 0.35, SZ + SD / 2 + 0.35)

# Raised warm wooden storytelling stage + wide low step in front
W.box((SX, SH / 2, SZ), (SW, SH, SD), '#c8986c', 'wood', tex='deck')
W.box((SX, SH + 0.008, SZ), (SW + 0.08, 0.016, SD + 0.08), '#e2b886', 'trim')
# Front wide decorative step (y = 0.09)
W.box((SX, 0.045, SZ + SD / 2 + 0.14), (2.2, 0.09, 0.28), '#c49464', 'wood')
W.clear(-1.3, 1.3, SZ + SD / 2, SZ + SD / 2 + 0.36)

# Cozy soft dusty-lavender backdrop behind stage (prevents golden-light blowouts & pops white bunny Nếp!)
ZB3 = SZ - SD / 2 - 0.04  # -3.34
W.box((SX, SH + 1.15, ZB3), (SW - 0.16, 2.30, 0.10), '#c8b6da', 'wood')
W.box((SX, SH + 0.38, ZB3 + 0.025), (SW - 0.18, 0.64, 0.06), '#b09cc6', 'trim')
W.box((SX, SH + 0.72, ZB3 + 0.04), (SW - 0.18, 0.05, 0.06), '#e8d8f0', 'trim')
W.box((SX, SH + 2.32, ZB3 + 0.04), (SW + 0.22, 0.16, 0.20), '#7a64a0', 'trim')
# Soft muted plum-lavender curtains flanking stage wings
W.curtain(-1.82, SH + 1.24, ZB3 + 0.12, 0.72, 1.92, col='#9b86b8', col2='#f0e6f8')
W.curtain(1.82, SH + 1.24, ZB3 + 0.12, 0.72, 1.92, col='#9b86b8', col2='#f0e6f8')
# Decorative star/music motif on stage backdrop
note_wall(-0.88, SH + 1.62, ZB3 + 0.06, '#7a64a0', 0.90)
note_wall(0.88, SH + 1.62, ZB3 + 0.06, '#f2b84c', 0.90)
W.add([extr(star(.18, .085), .024, (SX, SH + 1.56, ZB3 + 0.06))], '#f4c85c', 'trim', res=.24, bake=False)
W.sign('Buổi Kể Chuyện', (SX, SH + 2.08, ZB3 + 0.10), 2.10, 0.32, bg='#6c529e', fg=CR, edge='#4c4658')

# Stage timber posts supporting overhead golden string lights
for sx_p in (-SW / 2 + 0.08, SW / 2 - 0.08):
    W.cyl((sx_p, SH, SZ + SD / 2 - 0.08), 0.065, 2.28, '#96725a', prof='wood', res=.26)
    W.cyl((sx_p, SH, ZB3 + 0.12), 0.065, 2.28, '#96725a', prof='wood', res=.26)
    W.box((sx_p, SH + 2.24, SZ + 0.06), (0.14, 0.14, SD + 0.12), '#96725a', 'wood')
    W.lantern(sx_p, SH + 1.88, SZ + SD / 2 - 0.02, r=0.09, col='#f6c864')
    W.block(sx_p, SZ + SD / 2 - 0.08, 0.10, 0.10)

# Warm golden string lights draped gracefully across stage front & inner arch
bulbline(W, (-SW / 2 + 0.10, SH + 2.22, SZ + SD / 2 - 0.08), (SW / 2 - 0.10, SH + 2.22, SZ + SD / 2 - 0.08),
         n=10, sag=0.24, cols=('#ffe07a', '#ffd060', '#fff0b4', '#ffd872'))
bulbline(W, (-SW / 2 + 0.12, SH + 2.16, ZB3 + 0.16), (SW / 2 - 0.12, SH + 2.16, ZB3 + 0.16),
         n=9, sag=0.20, cols=('#ffe07a', '#fff0b4', '#ffd060'))

# Cozy cream-lavender rug on stage center
W.rug(SX, SZ + 0.06, 2.75, 1.18, '#a996cc', '#f8f0f8', '#e8a878', y=SH)

# Audience seating cushions on grass in front of stage (z = -0.92, well clear of run lane!)
W.rug(SX, -0.92, 3.2, 0.92, '#c8dcb6', '#fffaf0', '#7a64a0', y=0.0)
W.add([ell((-1.16, 0.055, -0.92), 0.25, 0.055, 0.23)], '#6ea8c4', res=.24, bake=False)
W.add([ell((1.16, 0.055, -0.92), 0.25, 0.055, 0.23)], '#e892ae', res=.24, bake=False)

# Low side table right of audience for Sổ Thám Tử (`sothamtu`)
DSX, DSZ, DSH = 2.08, -1.28, 0.46
W.table(DSX, DSZ, 0.72, 0.48, DSH, id='banso', col='#c89668', leg='#8e6656')
W.box((DSX, DSH + 0.008, DSZ), (0.56, 0.012, 0.36), '#a996cc', 'trim')
W.mark('sothamtu', DSX - 0.04, DSH + 0.016, DSZ)

# Marks on stage for props (y = SH = 0.18!)
W.mark('microspot_c', 0.36, SH + 0.004, -2.08)
W.mark('gianhac_c', -0.78, SH + 0.004, -2.18)
W.mark('the1_c_spot', -0.96, SH + 0.46, -2.14)
W.mark('the2_c_spot', -0.78, SH + 0.46, -2.14)
W.mark('the3_c_spot', -0.60, SH + 0.46, -2.14)
W.mark('khaybanh_c', -1.62, SH + 0.004, -2.36)
W.mark('bongtho_c', 0.46, SH + 1.04, -2.08)

# Stage wing potted flowers, yard, and distant cozy right cottage (Nhà Bông direction!)
pt(W, -2.72, -1.56, 0.20, 0.30, LV, fl='#ffe08a')
pt(W, 2.72, -1.56, 0.20, 0.30, '#e88a76', fl='#f29eb6')
shr(W, -3.75, -1.70, 0.46, fl='#e6d4f8')
shr(W, 3.85, -1.65, 0.46, fl='#fff0b0')
W.fence(-6.0, -2.0, -3.1, -2.0, col=CR)
W.fence(3.1, -2.0, 6.2, -2.0, col=CR)
W.tree(-4.85, -3.9, 1.00)
W.tree(5.45, -4.4, 1.04)
W.house(6.8, -5.8, w=3.2, d=2.6, wh=2.0, rh=3.3, wall=('plaster', '#fcece4'), roof=('tiles', '#6e9ab8'), ridge='#4a7090')
W.window(6.8, 1.15, -5.8, 0.72, 0.72, shutters='#f29eb6', glow=True)
# Cute pennant post hinting toward Nhà Bông where flying notebook page heads in t5.l7
W.add([cap((5.1, 0, -3.6), (5.1, 1.72, -3.6), 0.03)], '#a8745a', 'wood', res=.22)
W.add(extr([(0, 0), (0.48, 0.10), (0, 0.22)], 0.015, (5.12, 1.46, -3.6)), '#f29eb6', res=.24)
W.lamp(-3.35, -0.92, 1.75, '#5c6d86')
W.lamp(3.35, -0.92, 1.75, '#5c6d86')

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
