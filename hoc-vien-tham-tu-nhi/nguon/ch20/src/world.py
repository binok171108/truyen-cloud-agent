# Chương 20 · Cuộc Chiến Giành Đồ Chơi (Vụ án Xe Khủng Long).
# Ba khu liền mạch (theme='tropic', path='board'):
#   a: Đảo Trò Chơi rực rỡ, ghế lười chân cún, đường đua mini (x -12)
#   b: Bàn đồng hồ cát xanh lam cạnh đường đua mini (x 0)
#   c: Góc chơi chung có thảm màu & bàn Sổ Thám Tử (x 12)
import sys, os, math

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))

from worldlib import *
from lite import *

W = World(
    CH_DIR,
    zones=dict(a=-12, b=0, c=12),
    theme='tropic',
    seed=120,
    path='board',
    theme_over=dict(
        ground=['#90c272', '#a8d484', '#7eb064'],
        grass=['#c4de88', '#98c870', '#76ae64', '#569058'],
        leaf=['#488a6c', '#6ab06e', '#94ca7c', '#c2de94'],
        far=['#78b48c', '#9cc89c'],
        flowers=dict(pink=1.1, butter=1.1, blue=0.6, daisy=1.0),
        mount=['#7eb8c0', '#a4d0d4', '#d4e8e6'],
    ),
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR = '#fffaf0'
BL = '#3c80a6'
BL_LT = '#70bee8'
TE = '#458a88'
CO = '#e8604c'
PE = '#f0826c'
YE = '#ffc84a'
PK = '#f29eb6'
BR = '#c49464'
BR_DK = '#8e6656'


def mini_track_loop(cx, cz, y=0.056, rx=1.02, rz=0.52, w=0.28):
    """Colorful flat pastel oval mini race track with start/finish checkered arch & alternating curbs."""
    n = 36
    # Flat track road surface (cream-beige so orange/blue cars pop cleanly!)
    V_ = []
    F_ = []
    for i in range(n):
        a = i * 2 * math.pi / n
        ca, sa = math.cos(a), math.sin(a)
        V_.append((cx + ca * (rx - w / 2), y, cz + sa * (rz - w / 2)))
        V_.append((cx + ca * (rx + w / 2), y, cz + sa * (rz + w / 2)))
    for i in range(n):
        j = (i + 1) % n
        F_.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
    W.mesh(V_, F_, '#f4ead6', 'prop', flip_to=(0, 1, 0), bake=False)
    # Alternating pastel coral & sky-blue outer curb dashes (light geometry!)
    curbs = []
    for i in range(0, n, 2):
        a0 = i * 2 * math.pi / n
        a1 = (i + 1.0) * 2 * math.pi / n
        curbs.append((cx + math.cos((a0 + a1) / 2) * (rx + w / 2 + 0.03),
                      y + 0.012,
                      cz + math.sin((a0 + a1) / 2) * (rz + w / 2 + 0.03)))
    for k, (px, py, pz) in enumerate(curbs):
        ang = -math.degrees(math.atan2(pz - cz, px - cx))
        W.box((px, py, pz), (0.055, 0.024, 0.135), CO if k % 2 == 0 else BL_LT, 'trim', rot=(0, ang, 0), bake=False)
    # Smooth mint inner lawn patch inside the oval loop
    W.add([ell((cx, y - 0.004, cz), rx - w / 2 + 0.02, 0.010, rz - w / 2 + 0.02)], '#b8dca0', 'foliage', res=.55, bake=False)
    # Cute mini checkered start/finish arch on back edge of oval (leaves front view 100% open!)
    gx, gz = cx, cz - rz
    for s in (-1, 1):
        W.add([cap((gx + s * 0.24, y, gz - 0.16), (gx + s * 0.24, y + 0.42, gz - 0.16), 0.018)], CR, 'trim', res=.24, bake=False)
    W.box((gx, y + 0.42, gz - 0.16), (0.56, 0.10, 0.04), BL, 'trim', bake=False)
    for k in range(5):
        W.box((gx - 0.20 + k * 0.10, y + 0.42, gz - 0.138), (0.075, 0.065, 0.012),
              CR if k % 2 == 0 else '#4c4658', 'trim', bake=False)
    W.clear(cx - rx - 0.35, cx + rx + 0.35, cz - rz - 0.35, cz + rz + 0.35)


def pennant_post(x, z, col1=CO, col2=YE, h=1.85):
    """Cheerful tropical Game Island pennant flag pole."""
    W.add([cap((x, 0, z), (x, h, z), 0.028)], BR_DK, 'wood', res=.24)
    W.add(extr([(0, 0), (0.48, 0.10), (0, 0.22)], 0.016, (x + 0.02, h - 0.26, z)), col1, 'trim', res=.28)
    W.add([ell((x, h + 0.03, z), 0.052, 0.052, 0.052)], col2, 'trim', res=.24)


def toy_blocks(x, z, y=0.05):
    """Small stack of pastel wooden toy blocks for extra play-island charm."""
    W.box((x - 0.09, y + 0.06, z), (0.12, 0.12, 0.12), '#70bee8', 'trim', bake=False)
    W.box((x + 0.06, y + 0.06, z + 0.03), (0.12, 0.12, 0.12), '#f29eb6', 'trim', rot=(0, 14, 0), bake=False)
    W.box((x - 0.02, y + 0.18, z + 0.01), (0.12, 0.12, 0.12), YE, 'trim', rot=(0, -10, 0), bake=False)


# ═════ a · Đảo Trò Chơi rực rỡ (Cảnh 1 morning · Cảnh 2 day)
W.zone('a')
ZA_W, ZA_D, ZA_H = 6.0, 2.75, 2.34
ZB_A = -0.35 - ZA_D + 0.04
W.room(0.0, -0.35, w=ZA_W, d=ZA_D, h=ZA_H,
       wall=('plaster', '#fff6e6'),
       floor=('deck', '#f5e8d4'),
       roof=('curvedtile', '#e88e74'),
       rtype='gable', rh=3.20, side=0.38, beam=CR, ridge='#b46458', wain='#d2ecdf')

# Bright back wall: sign cleanly below eave, wide sunlit window, pictures, split bunting
W.window(0.0, 1.32, ZB_A - 0.02, 1.36, 0.78, shutters=BL, glow=True)
W.sign('Đảo Trò Chơi', (0.0, 1.98, ZB_A + 0.24), 1.95, 0.28, bg=BL, fg=CR, edge=YE)
W.bunting((-2.85, 2.26, -0.44), (-1.20, 2.26, -0.44), n=4, sag=0.14, cols=(PE, YE, BL_LT, '#94cc62'))
W.bunting((1.20, 2.26, -0.44), (2.85, 2.26, -0.44), n=4, sag=0.14, cols=(PK, YE, BL_LT, PE))
W.picture(-1.82, 1.44, ZB_A + 0.02, 0.50, 0.36, 'star', frame=BL)
W.picture(1.82, 1.44, ZB_A + 0.02, 0.50, 0.36, 'boat', frame=CO)
W.clock(1.16, 1.72, ZB_A + 0.02, 0.13, TE)
W.shelf(2.26, -2.76, 0.88, 1.12, 0.28, 3, col='#4a88a6', fill='mix')
W.block(2.26, -2.76, 0.48, 0.18)

# Low blue toy chest on left-back corner + toy blocks
W.box((-2.22, 0.21, -2.58), (0.68, 0.32, 0.36), '#4a88a6', 'wood')
W.box((-2.22, 0.39, -2.58), (0.72, 0.05, 0.40), BL_LT, 'trim')
W.block(-2.22, -2.58, 0.38, 0.22)
toy_blocks(-2.12, -1.86, y=0.05)

# Wide bright cream play rug so black Dẻo & Dẻo em pop clearly!
W.rug(-0.08, -1.52, 4.35, 1.84, '#d8eef4', CR, '#f2a88c', y=0.055)
hang(-1.72, 2.08, -1.38, YE, 0.24)
hang(1.72, 2.08, -1.38, PK, 0.24)

# Puppy-paw beanbag chair anchor ('ghế lười chân cún') right beside where Dẻo & Dẻo em tug!
W.mark('gheluoi_a', -0.52, 0.05, -2.26)
W.block(-0.52, -2.26, 0.38, 0.34)
W.mark('xe_a', 0.60, 0.05, -1.48)
W.clear(-1.1, 1.3, -2.8, -0.7)

# Preview curved race corner flag on right edge of Zone A
W.add([ell((2.05, 0.058, -1.86), 0.56, 0.010, 0.38)], '#f4ead6', 'prop', res=.24, bake=False)
W.add([ell((2.05, 0.062, -1.86), 0.26, 0.010, 0.16)], '#b8dca0', 'foliage', res=.24, bake=False)

# Bright tropical yard outside Zone A (keep z in [0.3, 1.0] completely clear!)
W.paving(-3.6, 3.6, -0.35, 0.16, 'paving', '#f3ece0')
pt(W, -3.32, -0.56, 0.22, 0.34, BL, fl=YE)
pt(W, 3.36, -0.56, 0.22, 0.34, TE, fl=PK)
shr(W, -4.35, -1.42, 0.48, fl='#fff0b0')
shr(W, 4.35, -1.36, 0.48, fl='#f8c0d0')
W.fence(-6.0, -2.08, -3.55, -2.08)
W.fence(3.55, -2.08, 6.0, -2.08)
pennant_post(3.72, -1.86, CO, YE, 1.92)
palm(W, -4.85, -3.6, 0.94)
palm(W, 5.05, -3.8, 0.96)
W.lamp(-3.65, -0.92, 1.85, '#4a7c9c')
W.house(-6.3, -5.8, w=3.2, d=2.6, wh=2.0, rh=3.2, wall=('plaster', '#e6f2f8'), roof=('tiles', '#5a9cb4'), ridge=BL)
W.window(-6.3, 1.18, -5.8, 0.72, 0.72, shutters=PE, glow=True)
# Connector a -> b (around world x = -6)
W.bench(5.75, -1.80, 1.18, '#4a88a6', back=True)
W.clear(5.0, 6.5, -2.2, -1.3)
shr(W, 4.95, -2.42, 0.44, fl='#ffd85a')
shr(W, 6.45, -2.35, 0.46, fl=PK)


# ═════ b · Bàn đồng hồ cát xanh lam cạnh đường đua mini (Cảnh 3 day · Cảnh 4 golden)
W.zone('b')
ZB_W, ZB_D, ZB_H = 6.0, 2.75, 2.38
ZB_B = -0.35 - ZB_D + 0.04
W.room(0.0, -0.35, w=ZB_W, d=ZB_D, h=ZB_H,
       wall=('plaster', '#fdfaf2'),
       floor=('deck', '#f3ece0'),
       roof=('tiles', '#4a88a6'),
       rtype='flat', side=0.38, beam=CR, posts=BL, wain='#d8ecf4', ceiling='#fff6e4', oh=0.22)
# Cheerful striped tropical awning across front roof edge
W.awning(0.0, 2.38, -0.36, 5.9, 0.62, c0=BL, c1=CR, drop=0.24, n=12)

W.window(-1.42, 1.38, ZB_B - 0.02, 1.16, 0.80, shutters=TE, glow=True)
W.window(1.56, 1.38, ZB_B - 0.02, 1.16, 0.80, shutters=PE, glow=True)
W.sign('Đồng Hồ Cát', (0.04, 1.98, ZB_B + 0.14), 1.88, 0.28, bg=BL, fg=CR, edge=YE)
W.clock(-2.36, 1.66, ZB_B + 0.02, 0.13, CO)
W.wallshelf(2.42, 1.18, ZB_B + 0.02, 0.56, 'plants')

# Bright cream rug under the blue hourglass table
W.rug(-0.92, -1.62, 2.30, 1.68, '#d2ecdf', CR, BL_LT, y=0.055)

# Blue Hourglass Table ('bàn đồng hồ cát xanh lam')
TX, TZ, TH = -0.82, -1.84, 0.42
TOP = W.table(TX, TZ, 1.44, 0.72, TH, id='bandongho', col='#5aa2cc', leg=BL)
W.box((TX, TOP + 0.005, TZ), (1.22, 0.010, 0.54), '#e8f4fa', 'trim')
W.mark('dh_spot', TX - 0.36, TOP + 0.012, TZ - 0.02)
W.mark('bl_spot', TX + 0.32, TOP + 0.012, TZ - 0.10)
W.mark('the1_spot', TX + 0.18, TOP + 0.012, TZ + 0.20)
W.mark('the2_spot', TX + 0.46, TOP + 0.012, TZ + 0.20)

# Colorful oval mini race track right beside the hourglass table!
mini_track_loop(1.46, -1.96, y=0.058, rx=1.02, rz=0.52, w=0.28)
W.mark('xe_b_start', 1.44, 0.05, -1.64)
W.mark('xe_b_near_deo', 1.68, 0.05, -1.56)
W.mark('xedocam_b', 1.06, 0.06, -2.38)
W.mark('xedoxanh_b', 1.86, 0.06, -2.38)

hang(-1.05, 2.12, -1.58, BL_LT, 0.22)
hang(1.38, 2.12, -1.58, YE, 0.22)

# Outside Zone B + connector b -> c (around world x = +6)
W.paving(-3.6, 3.6, -0.35, 0.16, 'paving', '#f3ece0')
pt(W, -3.32, -0.56, 0.22, 0.34, TE, fl=YE)
pt(W, 3.36, -0.56, 0.22, 0.34, CO, fl=CR)
shr(W, -4.35, -1.45, 0.48, fl=PK)
shr(W, 4.35, -1.40, 0.48, fl='#ffd85a')
W.fence(-6.0, -2.10, -3.55, -2.10)
W.fence(3.55, -2.10, 6.0, -2.10)
palm(W, -4.95, -3.7, 0.96)
palm(W, 4.95, -3.8, 0.98)
pennant_post(-3.82, -1.86, YE, BL, 1.82)
W.lamp(-3.68, -0.92, 1.84, '#4a7c9c')
W.lamp(3.68, -0.92, 1.84, '#4a7c9c')
W.house(-6.0, -6.2, w=3.1, d=2.5, wh=2.0, rh=3.2, wall=('plaster', '#fff2dc'), roof=('tiles', '#e47e68'), ridge='#94526c')
W.bench(5.75, -1.80, 1.18, '#c49464', back=True)
W.clear(5.0, 6.5, -2.2, -1.3)
shr(W, 4.95, -2.42, 0.42, fl='#fff0b0')
shr(W, 6.45, -2.35, 0.44, fl=PK)


# ═════ c · Góc chơi chung có thảm màu (Cảnh 5 dusk)
W.zone('c')
ZC_W, ZC_D, ZC_H = 6.2, 2.75, 2.34
ZB_C = -0.35 - ZC_D + 0.04
W.room(0.0, -0.35, w=ZC_W, d=ZC_D, h=ZC_H,
       wall=('plaster', '#fdf6e6'),
       floor=('floortile', '#f3ece0'),
       roof=('curvedtile', '#5a8eb0'),
       rtype='gable', rh=3.24, side=0.38, beam=CR, ridge='#3c6882', wain='#d2ecdf')

W.window(-1.42, 1.38, ZB_C - 0.02, 1.12, 0.78, shutters=CO, glow=True)
W.window(1.42, 1.38, ZB_C - 0.02, 1.12, 0.78, shutters=TE, glow=True)
W.sign('Góc Chơi Chung', (-0.08, 1.98, ZB_C + 0.24), 2.08, 0.28, bg=TE, fg=CR, edge=YE)
W.picture(0.0, 1.44, ZB_C + 0.02, 0.50, 0.36, 'flower', frame=BR)
bulbline(W, (-2.85, 2.18, -0.52), (2.85, 2.18, -0.52), n=8, sag=0.14)

# Colorful patchwork shared play mat ('thảm màu') covering the center-left floor!
PM_X, PM_Z, PM_Y = -0.45, -1.72, 0.056
W.box((PM_X, PM_Y - 0.004, PM_Z), (3.45, 0.008, 1.72), '#fffaf0', 'trim', bake=False)
patch_cols = ['#d8eef8', '#fde4dc', '#d8f0e0', '#fff0c4']
for ix in range(4):
    for iz in range(2):
        W.box((PM_X - 1.24 + ix * 0.825, PM_Y, PM_Z - 0.40 + iz * 0.80),
              (0.76, 0.008, 0.74), patch_cols[(ix + iz) % 4], 'trim', bake=False)
W.clear(PM_X - 1.85, PM_X + 1.85, PM_Z - 0.95, PM_Z + 0.95)

# Shared mini race track loop right on the colorful play mat!
mini_track_loop(-0.42, -1.94, y=0.066, rx=1.08, rz=0.50, w=0.28)
W.mark('xe_c', -2.14, 0.05, -1.86)
W.mark('xedocam_c', -0.92, 0.068, -2.38)
W.mark('xedoxanh_c', 0.08, 0.068, -2.38)
toy_blocks(-2.42, -2.42, y=0.05)

# Cozy desk on right holding Bông's Clue Notebook, Blue Hourglass, and Detective Notebook!
SC_X, SC_Z, SC_H = 1.98, -1.88, 0.46
SC_TOP = W.table(SC_X, SC_Z, 1.32, 0.60, SC_H, id='bansot', col='#c49464', leg='#4a88a6')
W.box((SC_X, SC_TOP + 0.005, SC_Z), (1.12, 0.010, 0.44), '#7a5cb8', 'trim')
W.box((SC_X, SC_TOP + 0.010, SC_Z), (1.02, 0.008, 0.36), '#ede6fa', 'trim')
W.mark('dh_c', SC_X - 0.44, SC_TOP + 0.014, SC_Z - 0.04)
W.mark('somanhmoi_c', SC_X - 0.10, SC_TOP + 0.014, SC_Z + 0.08)
W.mark('sothamtu', SC_X + 0.28, SC_TOP + 0.014, SC_Z - 0.02)

hang(-1.35, 2.06, -1.48, YE, 0.24)
hang(1.35, 2.06, -1.48, '#f6a48e', 0.24)

# Bright exit courtyard + distant checkered speed-track arch hinting at 'Khu tốc độ nhà Én'!
W.paving(-3.6, 3.6, -0.35, 0.16, 'paving', '#f3ece0')
pt(W, -3.32, -0.56, 0.22, 0.34, CO, fl=YE)
pt(W, 3.36, -0.56, 0.22, 0.34, BL, fl=PK)
shr(W, -4.35, -1.42, 0.46, fl='#fff0b0')
shr(W, 4.35, -1.35, 0.46, fl='#f8c0d0')
W.fence(-6.0, -2.08, -3.55, -2.08)
W.fence(3.55, -2.08, 6.2, -2.08)
palm(W, -4.95, -3.7, 0.96)
palm(W, 6.65, -4.9, 1.02)
W.lamp(-3.65, -0.92, 1.84, '#4a7c9c')
W.lamp(3.52, -0.88, 1.84, '#4a7c9c')
# Distant 'Khu tốc độ nhà Én' checkered arch where trangbay flies in t5.l7!
AX, AZ = 6.05, -4.45
for s in (-1, 1):
    W.add([cap((AX + s * 0.72, 0, AZ), (AX + s * 0.72, 2.05, AZ), 0.055)], CR, 'trim', res=.26)
W.box((AX, 2.06, AZ), (1.72, 0.24, 0.12), CO, 'trim')
for k in range(7):
    W.box((AX - 0.66 + k * 0.22, 2.06, AZ + 0.068), (0.18, 0.14, 0.016),
          CR if k % 2 == 0 else '#4c4658', 'trim')
pennant_post(7.15, -4.15, YE, CO, 1.98)

W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
