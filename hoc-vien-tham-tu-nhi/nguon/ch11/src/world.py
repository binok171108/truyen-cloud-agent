# Chương 11 · Quái Vật Trì Hoãn.
# Ba khu liền mạch (theme='autumn', path='tiles'):
#   a: Góc đọc Nhà sách nhỏ, kệ gỗ thấp, gối tròn (x -12)
#   b: Bàn xếp hình & bài tập 4 ô (x 0)
#   c: Góc nộp bài hoàn thành có chuông nhỏ (x 12)
import sys, os, math

BOOK = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CH_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.join(BOOK, 'tools/blender'))

from worldlib import *
from lite import *

W = World(
    CH_DIR,
    zones=dict(a=-12, b=0, c=12),
    theme='autumn',
    seed=111,
    path='tiles',
)
track(W)
small(W, 1.0)
hang = lambda *a: lampL(W, *a)

CR, BL, TE, CO, YE, BR, SA, PU = (
    '#fffaf0', '#3c80a6', '#4a88a6', '#e47e68', '#f2b84c', '#c49464', '#d2ecdf', '#7a5cb8'
)


def big_house_bg(x, z, w=4.4, d=2.8, wh=2.9, rh=4.4, wall='#fdf6e8', roof='#4a88a6', sign=None):
    """Distant two-story bookstore silhouette (Nhà sách lớn) beyond Zone c."""
    W.house(x, z, w=w, d=d, wh=wh, rh=rh, axis='x', wall=('plaster', wall),
            roof=('curvedtile', roof), ridge='#3c6882', base='#e6dcc8')
    for wx in (x - 1.35, x, x + 1.35):
        W.window(wx, 2.08, z, 0.72, 0.68, shutters='#e47e68', glow=True)
    for wx in (x - 1.25, x + 1.25):
        W.window(wx, 1.08, z, 0.74, 0.72, shutters='#4a88a6', glow=True)
    W.door(x, z, 0.88, 1.62, '#c49464', glow=True)
    if sign:
        W.sign(sign, (x, 2.74, z + 0.08), 2.1, 0.34, bg='#3c80a6', fg=CR, edge=BR)


# ═════ a · Góc đọc Nhà sách nhỏ (Cảnh 1 & Cảnh 2)
W.zone('a')
ZB_A = -0.45 - 2.65 + 0.04
W.room(0.0, -0.45, w=5.4, d=2.65, h=2.12,
       wall=('plaster', '#fdfaf2'),
       floor=('deck', '#dce8ee'),
       roof=('curvedtile', '#5f8fb2'),
       rtype='gable', rh=3.02, side=0.45, beam=CR, posts='#4a88a6', wain='#d4e6ec')

# Sign cleanly below eave sightline on back wall above lowered window
W.window(-0.08, 1.08, ZB_A - 0.02, 1.24, 0.66, shutters=TE, glow=True)
W.sign('Nhà Sách Nhỏ', (-0.08, 1.62, ZB_A + 0.06), 1.88, 0.26, bg=BL, fg=CR, edge=BR)
W.shelf(-1.82, -2.74, 1.20, 1.18, 0.30, 3, col='#4a88a6', fill='books')
W.block(-1.82, -2.74, 0.62, 0.20)
W.shelf(1.82, -2.74, 1.20, 1.18, 0.30, 3, col='#4a88a6', fill='books')
W.block(1.82, -2.74, 0.62, 0.20)
W.picture(-1.82, 1.50, ZB_A + 0.02, 0.44, 0.30, 'hill', frame='#4a88a6')
W.clock(1.26, 1.56, ZB_A + 0.02, 0.13, CO)
W.picture(1.88, 1.50, ZB_A + 0.02, 0.42, 0.30, 'flower', frame='#4a88a6')

# Cozy reading rug & round cushions (kept away from actor footprints and table)
W.rug(0.0, -1.36, 3.60, 1.58, '#3c80a6', '#fffaf0', '#5a9cb4', y=0.055)
cushion(W, -1.86, 0.05, -1.16, '#70bee8', 0.26)
cushion(W, -1.52, 0.05, -1.66, '#f29eb6', 0.23)
cushion(W, 1.88, 0.05, -1.18, '#5a9cb4', 0.26)
cushion(W, 1.54, 0.05, -1.68, '#ffc84a', 0.22)
wbasket(W, 2.08, -2.06, 0.19, 0.22, BR, fill=YE, y=0.05)
W.block(2.08, -2.06, 0.22, 0.22)
wbasket(W, -2.06, -2.06, 0.18, 0.20, '#d8a868', fill='#e47e68', y=0.05)
W.block(-2.06, -2.06, 0.21, 0.21)

# Low wooden reading table — W.table() returns floor(0.05) + h!
TA_X, TA_Z, TA_H = 0.0, -1.78, 0.34
TA_TOP = W.table(TA_X, TA_Z, 1.44, 0.72, TA_H, id='bandoc', col='#e2be94', leg='#3c80a6')
W.box((TA_X, TA_TOP + 0.004, TA_Z), (1.12, 0.008, 0.52), '#4a88a6', 'trim')
W.box((TA_X, TA_TOP + 0.009, TA_Z), (1.04, 0.006, 0.44), '#e8f4fa', 'trim')
W.mark('truyen_a', TA_X - 0.32, TA_TOP + 0.013, TA_Z + 0.08)
W.mark('truyen_a_aside', TA_X - 0.50, TA_TOP + 0.013, TA_Z - 0.14)
W.mark('hopxep_a', TA_X + 0.34, TA_TOP + 0.013, TA_Z + 0.08)
W.mark('giayve_a', TA_X + 0.02, TA_TOP + 0.013, TA_Z - 0.04)

hang(-1.18, 1.82, -1.52, '#5a9cb4', 0.28)
hang(1.18, 1.82, -1.52, YE, 0.28)

# Outside Zone a (autumn street + transition to b)
pt(W, -3.15, -0.58, 0.20, 0.30, TE, fl='#ffd85a')
pt(W, 3.25, -0.58, 0.20, 0.30, '#3c80a6', fl='#f29eb6')
bike(W, -3.85, 0.0, -1.35, 0.90, '#4a88a6', yaw=16)
W.clear(-4.4, -3.3, -1.8, -0.9)
shr(W, -4.65, -1.65, 0.48, fl='#fff0b0')
shr(W, 4.15, -1.42, 0.48, fl='#f8c0d0')
W.fence(-6.2, -2.05, -3.35, -2.05)
W.fence(3.35, -2.05, 6.2, -2.05)
W.bench(4.85, -1.58, 1.25, '#4a88a6', back=True)
W.clear(4.1, 5.6, -2.0, -1.1)
W.lamp(-3.50, -0.82, 1.75, '#4c6d86')
W.lamp(3.55, -0.82, 1.75, '#4c6d86')
W.tree(-4.9, -3.7, 1.02)
W.tree(4.9, -3.8, 0.98)
W.tree(-7.4, -4.2, 1.05)
W.house(-6.4, -5.8, w=3.2, d=2.6, wh=2.0, rh=3.2, wall=('plaster', '#fff2dc'), roof=('tiles', '#5a9cb4'), ridge='#45788e')
W.window(-6.4, 1.15, -5.8, 0.72, 0.70, shutters=CO, glow=True)


# ═════ b · Bàn xếp hình & bài tập 4 ô (Cảnh 3 & Cảnh 4)
W.zone('b')
ZB_B = -0.45 - 2.70 + 0.04
W.room(0.0, -0.45, w=5.6, d=2.70, h=2.16,
       wall=('clapboard', '#eef6f8'),
       floor=('deck', '#dce8ee'),
       roof=('tiles', '#5a9cb4'),
       rtype='shed', beam=CR, posts='#4a88a6', wain='#d4e6ec')

W.window(-1.72, 1.38, ZB_B - 0.02, 0.94, 0.80, shutters='#3c80a6', glow=True)
W.window(1.72, 1.38, ZB_B - 0.02, 0.94, 0.80, shutters='#4a88a6', glow=True)
W.sign('Góc Bài Tập', (0.0, 1.92, ZB_B + 0.08), 1.75, 0.28, bg=BL, fg=CR, edge='#5a9cb4')

# Soft sage pinboard on back wall behind the homework desk
W.box((0.0, 1.24, ZB_B + 0.06), (1.38, 0.56, 0.05), '#4a88a6', 'wood')
W.box((0.0, 1.24, ZB_B + 0.09), (1.26, 0.44, 0.02), SA, 'trim')
# Four tiny pinned pastel cards echoing the 4 steps!
for idx, cc in enumerate(('#dce8f6', '#fce0d4', '#d2ecdf', '#fff0c4')):
    px = -0.39 + idx * 0.26
    W.box((px, 1.24, ZB_B + 0.11), (0.20, 0.26, 0.015), cc, 'trim')
    W.ball((px, 1.35, ZB_B + 0.125), 0.016, CO if idx % 2 else BL)

W.shelf(2.14, -2.76, 0.92, 1.06, 0.28, 3, col='#4a88a6', fill='books')
W.block(2.14, -2.76, 0.48, 0.18)
stool(W, -2.14, -2.42, c='#3c80a6', h=0.34, leg='#4c6d86')
wbasket(W, -2.14, -1.96, 0.18, 0.20, '#d8a868', fill=YE, y=0.05)
W.block(-2.14, -1.96, 0.22, 0.22)

# Cozy sky-blue rug & side cushions
W.rug(0.0, -1.36, 3.85, 1.68, '#3c80a6', '#fffaf0', '#70bee8', y=0.055)
cushion(W, -1.98, 0.05, -1.16, '#70bee8', 0.24)
cushion(W, 1.98, 0.05, -1.16, '#a98ad6', 0.24)
bulbline(W, (-2.60, 1.94, -0.58), (2.60, 1.94, -0.58), n=7, sag=0.14)

# Wide low puzzle & homework desk — W.table() returns floor(0.05) + h!
TB_X, TB_Z, TB_H = 0.0, -1.78, 0.36
TB_TOP = W.table(TB_X, TB_Z, 2.12, 0.84, TB_H, id='banbai', col='#d8c4a6', leg='#3c80a6')
W.box((TB_X, TB_TOP + 0.004, TB_Z), (1.88, 0.008, 0.68), '#4a88a6', 'trim')
W.box((TB_X, TB_TOP + 0.009, TB_Z), (1.78, 0.006, 0.60), '#e8f4fa', 'trim')
W.mark('bang4o', TB_X, TB_TOP + 0.013, TB_Z - 0.16)
W.mark('the1', TB_X - 0.36, TB_TOP + 0.013, TB_Z + 0.25)
W.mark('the2', TB_X - 0.12, TB_TOP + 0.013, TB_Z + 0.25)
W.mark('the3', TB_X + 0.12, TB_TOP + 0.013, TB_Z + 0.25)
W.mark('the4', TB_X + 0.36, TB_TOP + 0.013, TB_Z + 0.25)
W.mark('truyen_b', TB_X - 0.68, TB_TOP + 0.013, TB_Z - 0.10)
W.mark('giayve_b', TB_X + 0.64, TB_TOP + 0.013, TB_Z - 0.12)
W.mark('hopxep_b', TB_X + 0.82, TB_TOP + 0.013, TB_Z + 0.25)

# Outside Zone b + transition to Zone c
pt(W, -3.35, -0.58, 0.20, 0.30, '#4a9478', fl='#ffd85a')
pt(W, 3.40, -0.58, 0.20, 0.30, BL, fl='#f8c0d0')
shr(W, -4.45, -1.45, 0.48, fl='#fff0b0')
shr(W, 4.45, -1.45, 0.48, fl='#f8c0d0')
W.fence(-6.2, -2.15, -3.45, -2.15)
W.fence(3.45, -2.15, 6.2, -2.15)
W.bench(4.85, -1.62, 1.28, '#5a9cb4', back=True)
W.clear(4.1, 5.6, -2.0, -1.1)
W.lamp(-3.55, -0.82, 1.78, '#4c6d86')
W.lamp(3.60, -0.82, 1.78, '#4c6d86')
W.tree(-4.8, -3.8, 1.00)
W.tree(5.0, -3.9, 1.02)
W.house(-6.0, -6.2, w=3.1, d=2.4, wh=1.9, rh=3.1, wall=('plaster', '#f7f1e6'), roof=('tiles', '#e48870'), ridge='#94526c')


# ═════ c · Góc nộp bài hoàn thành (Cảnh 5)
W.zone('c')
ZB_C = -0.45 - 2.65 + 0.04
W.room(0.0, -0.45, w=5.6, d=2.65, h=2.12,
       wall=('plaster', '#fff2dc'),
       floor=('floortile', '#f7efe0'),
       roof=('curvedtile', '#748cb8'),
       rtype='gable', rh=3.02, side=0.45, beam=CR, posts=BR, wain='#e8d6be')

W.window(0.0, 1.36, ZB_C - 0.02, 1.26, 0.86, shutters=CO, glow=True)
W.sign('Góc Nộp Bài', (-1.78, 1.62, ZB_C + 0.06), 1.38, 0.26, bg=BL, fg=CR, edge=BR)
W.picture(-1.78, 1.16, ZB_C + 0.04, 0.44, 0.34, 'star', frame=BR)
W.clock(1.52, 1.66, ZB_C + 0.04, 0.13, TE)
W.shelf(2.12, -2.74, 0.94, 1.18, 0.28, 3, col=BR, fill='books')
W.block(2.12, -2.74, 0.48, 0.18)
wbasket(W, -2.14, -2.12, 0.19, 0.22, BR, fill='#f29eb6', y=0.05)
W.block(-2.14, -2.12, 0.22, 0.22)

# Two distinct cozy zones: left submission rug, right play rug
W.rug(-1.16, -1.36, 2.02, 1.48, '#4a88a6', CR, YE, y=0.055)
W.rug(1.20, -1.36, 2.02, 1.48, '#e89078', CR, YE, y=0.055)
cushion(W, 2.18, 0.05, -1.14, '#70bee8', 0.24)
cushion(W, -2.18, 0.05, -1.14, '#ffc84a', 0.24)

# Left desk: submission corner with bell (chuong), schoolbag (cap), finished drawing (buctranh)
TC_X, TC_Z, TC_H = -1.16, -1.78, 0.38
TC_TOP = W.table(TC_X, TC_Z, 1.28, 0.68, TC_H, id='bannop', col='#d8a878', leg='#4a88a6')
W.box((TC_X, TC_TOP + 0.004, TC_Z), (1.06, 0.008, 0.48), '#3c80a6', 'trim')
W.box((TC_X, TC_TOP + 0.009, TC_Z), (0.98, 0.006, 0.40), '#dcecf4', 'trim')
W.mark('chuongspot', TC_X - 0.38, TC_TOP + 0.013, TC_Z + 0.02)
W.mark('buctranh_c', TC_X + 0.02, TC_TOP + 0.013, TC_Z + 0.14)
W.mark('capspot_c', TC_X + 0.36, TC_TOP + 0.013, TC_Z - 0.06)

# Right desk: assembled puzzle house with kitten + Detective Notebook (sothamtu)
SC_X, SC_Z, SC_H = 1.20, -1.78, 0.36
SC_TOP = W.table(SC_X, SC_Z, 1.32, 0.68, SC_H, id='banchoi', col='#c89668')
W.box((SC_X, SC_TOP + 0.004, SC_Z), (1.06, 0.008, 0.48), PU, 'trim')
W.box((SC_X, SC_TOP + 0.009, SC_Z), (0.98, 0.006, 0.40), '#eee8fa', 'trim')
W.mark('xepnha_c', SC_X - 0.24, SC_TOP + 0.013, SC_Z + 0.04)
W.mark('sothamtu', SC_X + 0.26, SC_TOP + 0.013, SC_Z + 0.02)

# Warm glowing desk lamp on back corner of right desk
W.add(lathe([(.065, 0), (.036, .025), (.016, .055), (.016, .16)], (SC_X + 0.50, SC_TOP + 0.01, SC_Z - 0.20)), YE, res=.35)
W.add(lathe([(.12, 0), (.072, .13), (0, .13)], (SC_X + 0.50, SC_TOP + 0.14, SC_Z - 0.20)), '#f29c8c', res=.4)
W.add(ell((SC_X + 0.50, SC_TOP + 0.15, SC_Z - 0.20), .08, .035, .08), '#ffeaa0', 'glow', res=.3)

hang(-1.16, 1.82, -1.52, YE, 0.28)
hang(1.20, 1.82, -1.52, '#f6a48e', 0.28)

# Outside Zone c + distant "Nhà sách lớn" where trangbay flies in t5.l7!
pt(W, -3.40, -0.58, 0.20, 0.30, TE, fl='#ffd85a')
pt(W, 3.45, -0.58, 0.20, 0.30, PU, fl='#f8c0d0')
shr(W, -4.35, -1.42, 0.46, fl='#fff0b0')
shr(W, 4.35, -1.35, 0.46, fl='#f8c0d0')
W.fence(-6.0, -2.15, -3.45, -2.15)
W.fence(3.45, -2.15, 6.2, -2.15)
W.lamp(3.65, -0.82, 1.78, '#4c6d86')
W.tree(-4.8, -3.8, 1.02)
W.tree(8.4, -4.8, 1.08)
big_house_bg(6.2, -5.8, sign='Nhà Sách Lớn')

# Far shared scenery
W.zone('all', 0)
forest_dry(W, 1.0, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
