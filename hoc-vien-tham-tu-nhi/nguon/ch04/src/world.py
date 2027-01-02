# Chương 4 · Lạc Đường Trong Siêu Thị.
# a: Quầy sữa pastel & quầy đồ chơi/bóng khủng long (x -12)
# b: Quầy thu ngân xanh ngọc & bảng số (x 0)
# c: Lối ra siêu thị & chậu cây lớn, bàn ghi Sổ Thám Tử (x 12)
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
    theme='city',
    seed=104,
    path='tiles',
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR, BL, TE, CO, YE, BR, PU = '#fffaf0', '#3c80a6', '#3d928c', '#e87a64', '#f2b84c', '#b48a6a', '#8c74b8'
FY = 0.05


def milk_cooler(x, z):
    """Pastel refrigerated milk display cabinet with open front showing rows of milk cartons."""
    w, d, h = 2.28, 0.44, 1.56
    # Outer sky-blue cabinet frame (back, sides, top, bottom base)
    W.box((x, FY + h / 2, z - d / 2 + 0.04), (w, h, 0.06), '#8cc2dc', 'wood')
    W.box((x, FY + h / 2, z - d / 2 + 0.075), (w - 0.16, h - 0.22, 0.025), '#f9f3e6', 'trim')
    for s in (-1, 1):
        W.box((x + s * (w / 2 - 0.05), FY + h / 2, z), (0.10, h, d), '#8cc2dc', 'wood')
    W.box((x, FY + h - 0.06, z), (w, 0.12, d), '#8cc2dc', 'wood')
    # Cool glowing strip tucked under the top rim
    W.box((x, FY + h - 0.14, z + 0.08), (w - 0.22, 0.04, 0.10), '#e8f8ff', 'glow')
    W.box((x, FY + 0.08, z), (w + 0.02, 0.16, d + 0.02), '#4a88a6', 'trim')
    # Three open shelves packed clearly in front with pastel milk cartons
    cols = ['#6ab4de', '#f29eb6', '#f6c858', '#7ac8a8', '#fff4dc']
    for r in range(3):
        yy = FY + 0.22 + r * 0.41
        W.box((x, yy, z + 0.02), (w - 0.20, 0.032, d - 0.08), '#bfe0ee', 'trim')
        for k in range(10):
            cx = x - (w - 0.44) / 2 + k * ((w - 0.44) / 9)
            c = cols[(k + r * 2) % len(cols)]
            W.box((cx, yy + 0.135, z + 0.08), (0.13, 0.23, 0.14), c, 'prop')
            W.box((cx, yy + 0.265, z + 0.08), (0.125, 0.032, 0.115), CR, 'prop')
            W.box((cx, yy + 0.14, z + 0.155), (0.085, 0.065, 0.014), CR, 'prop')
    W.block(x, z, w / 2 + 0.02, d / 2 + 0.04)
    W.clear(x - w / 2 - 0.1, x + w / 2 + 0.1, z - d / 2 - 0.1, z + d / 2 + 0.2)


def toy_shelf(x, z, w=2.28, h=1.58, d=0.38):
    """Colorful pastel supermarket toy & ball shelf (boxes, balls, jars — zero library books)."""
    dk = '#b88c66'
    W.box((x, FY + h / 2, z - d / 2 + 0.02), (w, h, 0.03), dk, 'wood')
    for s in (-1, 1):
        W.box((x + s * (w / 2 - 0.03), FY + h / 2, z), (0.06, h, d), '#e0b484', 'wood')
    rows = 3
    rh = (h - 0.10) / rows
    pal = ['#ee8874', '#72b8dc', '#f6ca5c', '#82c886', '#f2a4bc', '#b098d8']
    for r in range(rows + 1):
        W.box((x, FY + 0.04 + r * rh, z), (w, 0.04, d), '#e0b484', 'wood')
    for r in range(rows):
        yy = FY + 0.06 + r * rh
        for k in range(6):
            tx = x - w / 2 + 0.24 + k * ((w - 0.48) / 5)
            c = pal[(k + r * 2) % len(pal)]
            c2 = pal[(k + r * 2 + 3) % len(pal)]
            if (k + r) % 3 == 0:
                # Cute round plush ball / dino egg
                W.ball((tx, yy + 0.12, z + 0.05), 0.115, c, prof='prop', res=0.3)
                W.ball((tx, yy + 0.25, z + 0.05), 0.052, '#fff4dc', prof='prop', res=0.25)
            elif (k + r) % 3 == 1:
                # Stacked colorful toy gift box with cream ribbon band
                W.box((tx, yy + 0.14, z + 0.04), (0.24, 0.26, 0.22), c, 'prop')
                W.box((tx, yy + 0.14, z + 0.155), (0.05, 0.25, 0.014), CR, 'trim')
                W.box((tx, yy + 0.285, z + 0.04), (0.14, 0.05, 0.12), c2, 'prop')
            else:
                # Pastel block/bottle toy pair
                W.cyl((tx - 0.06, yy, z + 0.04), 0.062, 0.26, c, prof='prop', res=0.28)
                W.cyl((tx + 0.07, yy, z + 0.04), 0.052, 0.20, c2, prof='prop', res=0.28)
                W.box((tx, yy + 0.30, z + 0.04), (0.10, 0.07, 0.08), '#ffe088', 'prop')
    W.block(x, z, w / 2 + 0.02, d / 2 + 0.04)
    W.clear(x - w / 2 - 0.1, x + w / 2 + 0.1, z - d / 2 - 0.1, z + d / 2 + 0.16)


def poster(x, y, z, w=0.46, h=0.60, bg='#fff6e6', accent='#f0826c'):
    """Flat cute pastel supermarket promo poster on the back wall."""
    W.box((x, y, z), (w + 0.06, h + 0.06, 0.035), '#c49464', 'trim')
    W.box((x, y, z + 0.016), (w, h, 0.015), bg, 'trim')
    W.box((x, y + h * 0.12, z + 0.026), (w * 0.62, h * 0.36, 0.012), accent, 'prop')
    W.box((x, y - h * 0.24, z + 0.026), (w * 0.72, 0.055, 0.010), '#7ab8dc', 'trim')


def basket_stack(x, z, col='#64a6c8'):
    """Compact stack of supermarket shopping baskets."""
    for i in range(3):
        yy = FY + 0.06 + i * 0.11
        W.box((x, yy, z), (0.34, 0.10, 0.26), col if i % 2 == 0 else '#f0947e', 'prop')
        W.box((x, yy + 0.052, z), (0.37, 0.020, 0.29), CR, 'trim')
    W.block(x, z, 0.22, 0.18)


def big_pot_tree(x, z, s=1.0, pot_col='#e09274'):
    """Large lush potted indoor supermarket ficus tree for Zone C exit."""
    y = FY
    r0, r1, h = 0.24 * s, 0.33 * s, 0.48 * s
    W.add(lathe(curve([(0, 0), (r0, 0), (r1, h), (r1 + 0.04 * s, h + 0.05 * s), (r1 - 0.03 * s, h + 0.05 * s), (0, h + 0.02 * s)], 4), (x, y, z)), pot_col, 'wood', res=0.46)
    W.add([ell((x, y + h + 0.02 * s, z), r1 * 0.88, 0.04 * s, r1 * 0.88)], '#8e6c54', 'wood', res=0.35)
    W.add([
        cap((x, y + h * 0.92, z), (x + 0.03 * s, y + h + 0.62 * s, z), 0.055 * s, 0.035 * s),
        cap((x + 0.02 * s, y + h + 0.44 * s, z), (x - 0.22 * s, y + h + 0.72 * s, z + 0.04 * s), 0.032 * s, 0.020 * s),
        cap((x + 0.02 * s, y + h + 0.48 * s, z), (x + 0.24 * s, y + h + 0.74 * s, z - 0.04 * s), 0.032 * s, 0.020 * s),
    ], '#8e6656', 'wood', res=0.34)
    for dx, dy, dz, rx, ry, rz, c in (
        (0.0, 1.05, 0.0, 0.40, 0.34, 0.35, '#66b858'),
        (-0.26, 0.84, 0.06, 0.29, 0.25, 0.26, '#4e9c5c'),
        (0.27, 0.86, -0.04, 0.29, 0.26, 0.26, '#84cc64'),
        (-0.08, 1.26, 0.06, 0.25, 0.21, 0.22, '#9cd86e'),
    ):
        W.add(ell((x + dx * s, y + h + dy * s, z + dz * s), rx * s, ry * s, rz * s),
              lambda P, n, cc=c: mix(cc, '#2e7b5c', ss(-n[:, 1], 0.0, 0.9) * 0.42), 'foliage', res=0.40, bake=False)
    W.block(x, z, 0.38 * s)
    W.clear(x - 0.46 * s, x + 0.46 * s, z - 0.46 * s, z + 0.46 * s)


def checkout_counter(x, z):
    """Teal supermarket checkout counter with warm cream top, conveyor strip, and accents."""
    w, d, h = 2.48, 0.68, 0.72
    W.box((x, FY + h / 2 - 0.02, z), (w, h - 0.04, d), '#3d928c', 'wood')
    W.box((x, FY + h * 0.42, z + d / 2 + 0.01), (w - 0.14, 0.13, 0.03), '#f6d482', 'trim')
    W.box((x, FY + 0.08, z + d / 2 + 0.01), (w + 0.02, 0.14, 0.04), '#2d6864', 'trim')
    W.box((x, FY + h - 0.02, z), (w + 0.08, 0.06, d + 0.08), '#fff0d4', 'trim')
    # Subtle conveyor strip on left half & low register screen tucked left so Cô stays clear
    W.box((x - 0.68, FY + h + 0.014, z + 0.02), (0.86, 0.015, 0.40), '#5f7690', 'trim')
    W.box((x - 0.96, FY + h + 0.10, z - 0.22), (0.28, 0.18, 0.10), '#f6ead6', 'prop')
    W.box((x - 0.96, FY + h + 0.11, z - 0.165), (0.22, 0.12, 0.015), '#8cd0e4', 'glow')
    # Small coral promo bell / pastel cup on far-right corner for warm color pop in close-up
    W.cyl((x + 1.06, FY + h + 0.01, z - 0.18), 0.052, 0.11, '#f0826c', prof='prop', res=0.28)
    W.ball((x + 1.06, FY + h + 0.15, z - 0.18), 0.050, '#ffd85a', prof='prop', res=0.25)
    # Cute snack impulse rack on lower front-left edge (clear of running path)
    W.box((x - 0.85, FY + 0.30, z + d / 2 + 0.09), (0.66, 0.24, 0.16), '#f2b84c', 'prop')
    for k, c in enumerate(['#f0826c', '#7ab8dc', '#a8d884', '#f29eb6']):
        W.box((x - 1.08 + k * 0.15, FY + 0.45, z + d / 2 + 0.09), (0.11, 0.11, 0.10), c, 'prop')
    W.block(x, z, w / 2 + 0.04, d / 2 + 0.12, id='quaythungan')
    W.clear(x - w / 2 - 0.1, x + w / 2 + 0.1, z - d / 2 - 0.1, z + d / 2 + 0.22)


# ═════ a · Quầy sữa pastel & Quầy đồ chơi / khay bóng khủng long (Trang 1 & 2)
W.zone('a')
RW, RD, RH, RZ = 7.2, 3.0, 2.58, -0.25
ZB = RZ - RD + 0.04
W.room(0.0, RZ, w=RW, d=RD, h=RH,
       wall=('plaster', '#faf2e4'),
       floor=('floortile', '#fff6e4'),
       roof=('tiles', '#78b4c8'),
       rtype='flat', oh=0.35, side=0.42, beam=CR)
# Cheerful pastel mint wainscot strip across back wall for warm depth
W.box((0.0, FY + 0.40, ZB + 0.01), (RW - 0.06, 0.80, 0.025), '#d4ebe2', 'trim')

# Raised compact awnings so signs at y=1.88 stay 100% readable in EVERY camera shot
W.awning(-1.80, 2.54, RZ, 3.25, d=0.52, c0='#5aa4cc', c1=CR, drop=0.17, n=8)
W.awning(1.80, 2.54, RZ, 3.25, d=0.52, c0='#ee8874', c1=CR, drop=0.17, n=8)
W.bunting((-3.3, 2.34, RZ - 0.12), (3.3, 2.34, RZ - 0.12), n=12, sag=0.08)

milk_cooler(-1.82, -2.96)
W.sign('Quầy Sữa', (-1.82, 1.88, ZB + 0.06), 1.48, 0.30, bg=BL, fg=CR, edge='#2f6482')
poster(-3.18, 1.24, ZB + 0.03, 0.44, 0.56, bg='#eef6fa', accent='#7ab8dc')
basket_stack(-3.04, -1.62, '#64a6c8')

# Center tall aisle end-cap divider shelf framing Dairy and Toys
W.shelf(0.0, -2.98, 0.90, 1.62, 0.36, 3, col='#d8b48a', fill='boxes')
clockL(W, 0.0, 2.02, ZB + 0.04, 0.13, BL)

# Right toy shelf + low dino-ball display stand
toy_shelf(1.86, -2.98, 2.28, 1.58, 0.38)
W.sign('Đồ Chơi', (1.86, 1.88, ZB + 0.06), 1.42, 0.30, bg=CO, fg=CR, edge='#b85a4a')
poster(3.22, 1.26, ZB + 0.03, 0.44, 0.56, bg='#fff2e2', accent='#f2b84c')

W.table(2.45, -1.78, 0.88, 0.56, 0.48, col='#e6c688', leg='#b88856', id='bandokh')
W.box((2.45, FY + 0.486, -1.78), (0.80, 0.012, 0.48), '#fbe6b8', 'trim')
W.mark('khaybongspot', 2.45, FY + 0.495, -1.78)

# Soft pastel floor runners & warm pendant lamps
W.rug(-1.72, -1.45, 2.25, 1.12, '#c8e8dc', CR, '#5aa4cc')
W.rug(1.28, -1.42, 2.20, 1.10, '#fbe4c2', CR, '#ee8874')
hang(-1.82, 2.18, -1.45, YE, 0.26)
hang(1.65, 2.18, -1.45, '#f29eb6', 0.26)

# Look-around tap marks for Scene 2 (widely separated, clear of characters)
W.mark('nhin_trai', -1.82, 0.96, -2.68)
W.mark('nhin_giua', 0.0, 1.02, -2.72)
W.mark('nhin_phai', 2.45, 0.88, -1.78)

# Outside Zone A & connector toward B
pt(W, -4.08, -0.62, 0.22, 0.34, BL, fl='#ffd85a')
pt(W, 4.08, -0.62, 0.22, 0.34, CO, fl='#f29eb6')
shr(W, -4.85, -1.45, 0.46, fl='#fff0b0')
shr(W, 4.95, -1.55, 0.46, fl='#f8c0d0')
W.fence(-7.2, -2.25, -3.9, -2.25, col=CR)
W.fence(3.9, -2.25, 8.2, -2.25, col=CR)
W.bench(5.85, -1.92, 1.24, '#5a9cb4', back=True)
W.lamp(-4.15, -1.45, 1.90, '#4c6d86')
W.lamp(4.15, -1.45, 1.90, '#4c6d86')
W.tree(-5.6, -4.1, 1.02)
W.tree(5.8, -4.1, 0.98)


# ═════ b · Quầy thu ngân xanh ngọc & bảng số (Trang 3 & 4)
W.zone('b')
W.room(0.0, RZ, w=RW, d=RD, h=RH,
       wall=('plaster', '#f8efe0'),
       floor=('floortile', '#fff4e0'),
       roof=('tiles', TE),
       rtype='flat', oh=0.35, side=0.42, beam=CR)
# Soft seafoam lower wainscot band across warm cream back wall (eliminates cool greyness!)
W.box((0.0, FY + 0.42, ZB + 0.01), (RW - 0.06, 0.84, 0.025), '#cbe4dc', 'trim')

W.awning(0.0, 2.54, RZ, 6.8, d=0.52, c0=TE, c1=CR, drop=0.17, n=12)
W.bunting((-3.3, 2.34, RZ - 0.12), (3.3, 2.34, RZ - 0.12), n=12, sag=0.08)

# Checkout counter centerpiece (corridor behind: z ∈ [-3.21, -2.14] = 1.07 m clear!)
checkout_counter(0.55, -1.78)
W.sign('Quầy Thu Ngân', (0.35, 1.92, ZB + 0.06), 2.08, 0.34, bg=TE, fg=CR, edge='#2d6462')
# Hanging lane sign shifted right so 'Quầy Thu Ngân' is 100% readable in EVERY shot!
W.add([cap((1.62 + s * 0.18, 1.72, -1.78), (1.62 + s * 0.18, 2.54, -1.78), 0.012) for s in (-1, 1)], '#6a7898', 'trim', res=0.25)
W.sign('Số 1', (1.62, 1.60, -1.78), 0.56, 0.24, bg='#ffd452', fg='#3c3038', edge='#b88632')

# Countertop marks (surface y = FY + 0.72 + 0.01 = 0.78)
CT = FY + 0.72 + 0.012
W.mark('dienthoaispot', 0.06, CT, -1.68)
W.mark('bangsospot', 1.12, CT, -1.84)
W.mark('so0_home', 0.88, CT, -1.55)
W.mark('so9_home', 1.12, CT, -1.55)
W.mark('so5_home', 1.36, CT, -1.55)
W.mark('so0_goal', 0.905, CT + 0.048, -1.790)
W.mark('so9_goal', 1.12, CT + 0.048, -1.790)
W.mark('so5_goal', 1.335, CT + 0.048, -1.790)

# Tap marks for Scene 3 game (choose uniformed cashier vs aisle shelf)
W.mark('chon_co', 0.55, 1.04, -2.38)
W.mark('chon_sai_ke', -2.35, 1.06, -2.72)

# Left aisle end shelf where kids come from ("Cuối dãy kệ này có quầy thu ngân")
W.shelf(-2.35, -2.98, 1.68, 1.60, 0.36, 3, col='#d8b48a', fill='jars')
W.sign('Kệ 2', (-2.35, 1.88, ZB + 0.06), 0.92, 0.28, bg=BL, fg=CR, edge='#2f6482')
clockL(W, -1.04, 1.94, ZB + 0.04, 0.13, TE)

# Right customer info shelf (packed with warm colorful boxes/jars instead of blank box!)
W.shelf(2.78, -2.96, 1.08, 1.48, 0.34, 3, col='#d8b48a', fill='mix')
poster(2.78, 1.84, ZB + 0.03, 0.52, 0.52, bg='#eef8f4', accent='#e87a64')
basket_stack(2.72, -1.62, TE)

# Floor mat & soft warm lamps
W.rug(0.28, -0.96, 3.0, 0.88, '#c8e6dc', CR, TE)
hang(-1.55, 2.18, -1.45, YE, 0.26)
hang(2.15, 2.18, -1.45, '#ffe088', 0.26)

# Outside Zone B & connector toward C
pt(W, -4.08, -0.62, 0.22, 0.34, TE, fl='#ffd85a')
pt(W, 4.08, -0.62, 0.22, 0.34, TE, fl='#f29eb6')
shr(W, -5.05, -1.55, 0.44, fl='#fff0b0')
shr(W, 5.15, -1.50, 0.46, fl='#f8c0d0')
W.fence(3.9, -2.25, 8.2, -2.25, col=CR)
W.bench(6.0, -1.92, 1.24, '#e09a7c', back=True)
W.lamp(-4.15, -1.45, 1.90, '#4c6d86')
W.lamp(4.15, -1.45, 1.90, '#4c6d86')
W.tree(-5.9, -4.2, 0.96)
W.tree(6.1, -4.1, 1.00)


# ═════ c · Lối ra siêu thị, chậu cây lớn & bàn ghi Sổ Thám Tử (Trang 5)
W.zone('c')
RW3, RD3 = 7.0, 2.9
ZB3 = RZ - RD3 + 0.04
W.room(0.0, RZ, w=RW3, d=RD3, h=RH,
       wall=('plaster', '#fff2de'),
       floor=('floortile', '#fff6e4'),
       roof=('tiles', '#e47e68'),
       rtype='flat', oh=0.35, side=0.42, beam=CR)
W.box((0.0, FY + 0.40, ZB3 + 0.01), (RW3 - 0.06, 0.80, 0.025), '#f6dfd0', 'trim')

W.awning(0.0, 2.54, RZ, 6.6, d=0.52, c0='#e87a64', c1=CR, drop=0.17, n=12)
W.bunting((-3.2, 2.34, RZ - 0.12), (3.2, 2.34, RZ - 0.12), n=12, sag=0.08)

# Double sunlit glass exit doors on back wall
EX = -0.45
W.box((EX, FY + 0.86, ZB3 + 0.02), (1.92, 1.72, 0.10), TE, 'trim')
for s in (-1, 1):
    W.box((EX + s * 0.44, FY + 0.84, ZB3 + 0.05), (0.80, 1.60, 0.05), '#e4f6fc', 'glow')
    W.box((EX + s * 0.44, FY + 0.84, ZB3 + 0.08), (0.76, 0.05, 0.03), TE, 'trim')
    W.box((EX + s * 0.12, FY + 0.82, ZB3 + 0.09), (0.045, 0.26, 0.035), YE, 'prop')
W.sign('Lối Ra', (EX, 1.96, ZB3 + 0.10), 1.38, 0.30, bg='#4a9478', fg=CR, edge='#2d6250')

# Two big sculpted potted trees flanking the exit pavilion
big_pot_tree(-2.65, -1.78, s=1.02, pot_col='#e09274')
big_pot_tree(2.65, -2.02, s=0.98, pot_col='#d89c6c')

# Welcome mat, resting bench, wall clock & poster
W.rug(EX, -1.35, 2.6, 1.15, '#e89078', CR, '#4a9478')
W.bench(-1.82, -2.56, 1.16, '#d8a878', back=True)
clockL(W, 1.25, 1.98, ZB3 + 0.04, 0.13, CO)
poster(2.22, 1.48, ZB3 + 0.03, 0.46, 0.56, bg='#fff8e8', accent='#64b84a')

# Cozy low table on the right for Sổ Thám Tử
TX3, TZ3, TH3 = 1.48, -1.62, 0.52
W.table(TX3, TZ3, 1.02, 0.54, TH3, col='#d8a878', leg='#9a7052', id='banso')
W.box((TX3, FY + TH3 + 0.006, TZ3), (0.86, 0.012, 0.42), '#458a88', 'trim')
W.box((TX3, FY + TH3 + 0.010, TZ3), (0.76, 0.012, 0.34), '#d2ecdf', 'trim')
W.mark('sothamtu', TX3, FY + TH3 + 0.018, TZ3)

hang(-1.35, 2.18, -1.45, '#f2c868', 0.26)
hang(1.48, 2.18, -1.45, '#f2c868', 0.26)

# Outside Zone C looking gently toward Công viên 1
pt(W, -4.02, -0.62, 0.22, 0.34, CO, fl='#ffd85a')
pt(W, 4.02, -0.62, 0.22, 0.34, '#4a9478', fl='#f29eb6')
shr(W, -4.95, -1.45, 0.46, fl='#fff0b0')
shr(W, 4.95, -1.35, 0.48, fl='#f8c0d0')
W.fence(3.8, -2.25, 6.8, -2.25, col=CR)
W.lamp(-4.05, -1.45, 1.90, '#4c6d86')
W.lamp(4.10, -1.45, 1.90, '#4c6d86')
# Distant park pennant post ("Công viên 1") where flying notebook page heads in t5.l7
W.add([cap((5.2, 0, -4.2), (5.2, 1.75, -4.2), 0.03)], '#a8745a', 'wood', res=0.25)
W.add(extr([(0, 0), (0.52, 0.10), (0, 0.24)], 0.015, (5.22, 1.48, -4.2)), '#e8604c', res=0.3)
W.tree(-5.2, -4.1, 1.00)
W.tree(6.2, -4.8, 1.05)

# Global background skyline & soft hills + trees behind the supermarket plaza
W.zone('all', 0)
W.skyline(z=-42, n=30, cols=('#c8d8ee', '#dae6f4', '#b8cde6', '#e4ecf6'), hmin=3.2, hmax=8.5, kind='city')
forest_dry(W, 0.72, kinds=('round',), zmin=-24)
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
