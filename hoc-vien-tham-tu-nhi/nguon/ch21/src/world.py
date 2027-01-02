# Chương 21 · Tin Đồn Thất Thiệt.
# a: Khu tốc độ nhà Én, vạch kẻ ca-rô đen trắng (x -12)
# b: Khúc cua nhỏ có chậu cây và xe kẹt (x 0)
# c: Bãi cỏ làm quen Đậu, dù sọc xanh & góc Bếp nhà Én xa (x 12)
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
    seed=221,
    path='cobble',
    theme_over=dict(
        ground=['#98c47a', '#b6d892', '#86b26c'],
        far=['#8ec4a8', '#b4dcbe'],
        leaf=['#488c7a', '#68aa7c', '#94c682', '#c0dc9a'],
        grass=['#c8e092', '#a0c878', '#74ac6e', '#528e64'],
        flowers=dict(pink=0.9, daisy=1.2, butter=1.0, blue=1.1),
    ),
)
track(W)
small(W, 1.0)

CR = '#fffaf0'
SL = '#463e4a'
SD = '#5c586a'
ASPH = '#8c98a6'
BL = '#5890ad'
BL2 = '#8ab8d2'
CO = '#e28470'
YE = '#ecc26c'
TE = '#5c9896'
WO = '#c89e72'
BR = '#967262'


def checkered_strip(cx, cz, w, d, nx=8, nz=2, y=0.022, yaw=0.0, c0=SL, c1=CR):
    """Flat checkered speedway stripe painted flush on the toy road."""
    a = math.radians(yaw)
    ca, sa = math.cos(a), math.sin(a)
    dw, dd = w / nx, d / nz
    V0, F0, V1, F1 = [], [], [], []
    for ix in range(nx):
        for iz in range(nz):
            lx0, lx1 = -w / 2 + ix * dw, -w / 2 + (ix + 1) * dw
            lz0, lz1 = -d / 2 + iz * dd, -d / 2 + (iz + 1) * dd
            pts = [
                (cx + lx * ca - lz * sa, y, cz + lx * sa + lz * ca)
                for lx, lz in ((lx0, lz1), (lx1, lz1), (lx1, lz0), (lx0, lz0))
            ]
            if (ix + iz) % 2 == 0:
                b = len(V0)
                V0 += pts
                F0.append((b, b + 1, b + 2, b + 3))
            else:
                b = len(V1)
                V1 += pts
                F1.append((b, b + 1, b + 2, b + 3))
    if F0:
        W.mesh(V0, F0, c0, 'stone', bake=False, flip_to=(0, 1, 0))
    if F1:
        W.mesh(V1, F1, c1, 'stone', bake=False, flip_to=(0, 1, 0))


def curb_blocks(pts, cols=(CO, CR), sx=0.22, sy=0.06, sz=0.14):
    """Alternating coral/cream speedway rumble curbs along a line of (x, z, yaw_deg)."""
    for i, (x, z, yaw) in enumerate(pts):
        W.box((x, sy * 0.5, z), (sx, sy, sz), cols[i % 2], 'stone', rot=(0, yaw, 0), r=0.015, bake=False)


def tire_stack(x, z, n=2, col=SD):
    """Mini bumper tire stack along the speedway."""
    for i in range(n):
        W.add([ring((x, 0.06 + i * 0.11, z), 0.16, 0.055, axis='y', n=14)], col, 'stone', res=.26, bake=False)
    W.block(x, z, 0.23)
    W.clear(x - 0.28, x + 0.28, z - 0.28, z + 0.28)


def planter_box(x, z, w=0.84, d=0.40, h=0.28, pot='#e08a5c', cols=('#f29eb6', '#ffd85a', '#fffaf0')):
    """Low garden planter box with lush greenery and bright flower dots."""
    W.box((x, h * 0.5, z), (w, h, d), pot, 'stone', r=0.025, bake=True)
    W.box((x, h + 0.02, z), (w + 0.06, 0.045, d + 0.06), CR, 'trim', r=0.016, bake=False)
    W.box((x, h - 0.01, z), (w - 0.08, 0.04, d - 0.08), '#755846', 'prop', bake=False)
    r = W.rs
    for k in range(5):
        px = x + (k - 2) * (w * 0.18)
        pz = z + r.uniform(-0.07, 0.07)
        W.add(ell((px, h + 0.14 + (k % 2) * 0.04, pz), 0.14, 0.11, 0.13),
              lambda P, nn: mix('#3f9454', '#9cd45c', ss(nn[:, 1], -0.3, 0.9)),
              'foliage', res=.24, bake=False)
    fpts = [(x + (k - 2.5) * (w * 0.13), h + 0.22 + (k % 2) * 0.05, z + r.uniform(-0.08, 0.09)) for k in range(6)]
    for i, c in enumerate(cols):
        sub = fpts[i::len(cols)]
        if sub:
            bloom(W, sub, 0.052, c)
    W.block(x, z, w * 0.5 + 0.05, d * 0.5 + 0.05)
    W.clear(x - w * 0.56, x + w * 0.56, z - d * 0.58, z + d * 0.58)


def pennants(p0, p1, n=8, sag=0.18, cols=(CO, YE, BL2, CR)):
    """Cheerful hanging flag bunting between two posts."""
    rope = line(p0, p1, n + 1)
    rope = [(p[0], p[1] - sag * math.sin(math.pi * i / n), p[2]) for i, p in enumerate(rope)]
    W.add([cap(rope[i], rope[i + 1], 0.010, 0.010) for i in range(n)], '#8e6656', 'wood', res=.18, bake=False)
    for i in range(n):
        a, b = rope[i], rope[i + 1]
        mx, my, mz = (a[0] + b[0]) * 0.5, (a[1] + b[1]) * 0.5, (a[2] + b[2]) * 0.5
        V_ = [a, b, (mx, my - 0.17, mz)]
        W.mesh(V_, [(0, 1, 2), (2, 1, 0)], cols[i % len(cols)], 'trim', bake=False)


def umbrella_blue(x, z, r=1.48, h=2.32, c0=BL, c1=CR):
    """Big blue-striped coastal garden umbrella with scalloped canopy rim."""
    # Round stone stand & thick wood pole
    W.add([cyl((x, 0, z), (x, 0.10, z), 0.30, 0.24, n=14)], '#d8d4c8', 'stone', res=.28, bake=True)
    W.add([cyl((x, 0.08, z), (x, h + 0.36, z), 0.048, 0.042, n=12)], WO, 'wood', res=.26, bake=True)
    # 12 alternating blue & cream triangular umbrella panels + scalloped drop flaps
    n = 12
    apex = (x, h + 0.42, z)
    V0, F0, V1, F1 = [], [], [], []
    for k in range(n):
        a0 = k * 2 * math.pi / n
        a1 = (k + 1) * 2 * math.pi / n
        am = 0.5 * (a0 + a1)
        p0 = (x + math.cos(a0) * r, h - 0.04, z + math.sin(a0) * r)
        p1 = (x + math.cos(a1) * r, h - 0.04, z + math.sin(a1) * r)
        pm = (x + math.cos(am) * (r * 0.56), h + 0.25, z + math.sin(am) * (r * 0.56))
        d0 = (p0[0], p0[1] - 0.14, p0[2])
        d1 = (p1[0], p1[1] - 0.14, p1[2])
        dm = ((p0[0] + p1[0]) * 0.5, h - 0.21, (p0[2] + p1[2]) * 0.5)
        V, F = (V0, F0) if k % 2 == 0 else (V1, F1)
        b = len(V)
        V += [apex, p0, p1, pm, d0, d1, dm]
        F += [(b, b + 1, b + 3), (b, b + 3, b + 2), (b + 1, b + 4, b + 6), (b + 1, b + 6, b + 3), (b + 3, b + 6, b + 5), (b + 3, b + 5, b + 2)]
    # Duplicate faces reversed so underside is visible from low camera angles (with slight offset avoided via separate meshes)
    for V, F, col in ((V0, F0, c0), (V1, F1, c1)):
        W.mesh(V, F, col, 'trim', bake=False)
        W.mesh(V, [tuple(reversed(f)) for f in F], col, 'trim', bake=False)
    W.add([ball((x, h + 0.46, z), 0.068)], YE, 'trim', res=.22, bake=False)
    W.block(x, z, 0.24)
    W.clear(x - 0.45, x + 0.45, z - 0.45, z + 0.45)


def lighthouse(x, z, s=1.0):
    """Distant pastel coral-and-cream coastal lighthouse for horizon depth."""
    zs, W.zn = W.zn, 'all'
    y0 = W.h(W.x0 + x, z)
    W.add(lathe([(.95 * s, 0), (.78 * s, 1.3 * s), (.66 * s, 2.7 * s), (.56 * s, 4.2 * s), (.48 * s, 5.2 * s), (0, 5.2 * s)], (x, y0 - 0.1, z)),
          lambda P, n: mix(CR, CO, ss(np.sin((P[:, 1] - y0) * 1.45 / s), 0.15, 0.25)),
          'stone', res=.30, bake=False)
    W.cyl((x, y0 + 5.15 * s, z), 0.62 * s, 0.18 * s, SD, prof='stone', bake=False)
    W.cyl((x, y0 + 5.33 * s, z), 0.44 * s, 0.68 * s, '#ffeaa0', prof='glow', bake=False)
    W.cyl((x, y0 + 6.0 * s, z), 0.56 * s, 0.58 * s, CO, r2=0.04 * s, prof='trim', bake=False)
    W.zn = zs


def curved_road(cx, cz, rx=2.6, rz=0.95, w=0.98, a0=190, a1=350, segs=18, y=0.016):
    """Smooth curved toy-race asphalt strip bending gently through zone b."""
    V_, F_ = [], []
    curbs_out, curbs_in = [], []
    for i in range(segs + 1):
        t = i / segs
        a = math.radians(a0 + (a1 - a0) * t)
        ca, sa = math.cos(a), math.sin(a)
        px, pz = cx + rx * ca, cz + rz * sa
        # outward normal (approx)
        nx, nz = ca / rx, sa / rz
        ln = math.hypot(nx, nz)
        nx, nz = nx / ln, nz / ln
        V_.append((px - nx * (w * 0.5), y, pz - nz * (w * 0.5)))
        V_.append((px + nx * (w * 0.5), y, pz + nz * (w * 0.5)))
        if i:
            b = 2 * (i - 1)
            F_.append((b, b + 1, b + 3, b + 2))
        if i % 2 == 0 and i < segs:
            yaw = -math.degrees(math.atan2(sa / rz, ca / rx)) + 90
            curbs_in.append((px - nx * (w * 0.5 + 0.08), pz - nz * (w * 0.5 + 0.08), yaw))
            curbs_out.append((px + nx * (w * 0.5 + 0.08), pz + nz * (w * 0.5 + 0.08), yaw))
    W.mesh(V_, F_, ASPH, 'stone', bake=False, flip_to=(0, 1, 0))
    curb_blocks(curbs_in, (CO, CR), sx=0.28, sy=0.055, sz=0.12)
    curb_blocks(curbs_out, (BL, CR), sx=0.28, sy=0.055, sz=0.12)
    # Dashed cream center line
    for i in range(0, segs, 2):
        t0, t1 = (i + 0.15) / segs, (i + 0.78) / segs
        a_0, a_1 = math.radians(a0 + (a1 - a0) * t0), math.radians(a0 + (a1 - a0) * t1)
        x_0, z_0 = cx + rx * math.cos(a_0), cz + rz * math.sin(a_0)
        x_1, z_1 = cx + rx * math.cos(a_1), cz + rz * math.sin(a_1)
        mx, mz = 0.5 * (x_0 + x_1), 0.5 * (z_0 + z_1)
        ang = math.degrees(math.atan2(-(z_1 - z_0), x_1 - x_0))
        W.box((mx, y + 0.004, mz), (math.hypot(x_1 - x_0, z_1 - z_0) * 0.5, 0.004, 0.028), CR, 'trim', rot=(0, ang, 0), bake=False)


# ═════ a · Khu tốc độ nhà Én, vạch kẻ ca-rô đen trắng (Trang 1 & 2)
W.zone('a')
# Flat toy speedway straightaway (z = -2.52 to -1.56, well behind run lane z in [0.3, 1.0])
W.paving(-3.25, 3.25, -2.52, -1.56, 'paving', '#aeb8c4', y=0.015)
W.box((0.0, 0.014, -2.04), (6.50, 0.014, 0.96), ASPH, 'stone', r=0.0, bake=False)
# Bold black/white checkered start-finish stripe across the straightaway!
checkered_strip(0.05, -2.04, 0.92, 0.94, nx=4, nz=4, y=0.025, c0=SL, c1=CR)
# Smaller checkered edge stripes along the side strip
checkered_strip(-1.95, -2.04, 0.46, 0.92, nx=2, nz=4, y=0.025, c0=SL, c1=CR)
curb_blocks([(-2.8 + i * 0.56, -1.52, 0) for i in range(11)], (CO, CR), sx=0.25, sy=0.055, sz=0.11)
curb_blocks([(-2.8 + i * 0.56, -2.56, 0) for i in range(11)], (BL, CR), sx=0.25, sy=0.055, sz=0.11)
W.clear(-3.4, 3.4, -2.75, -1.35)

# Checkered arch framing the speed zone sign (vertical front-facing black/white checker beam!)
AX, AZ = 0.05, -3.32
for s in (-1, 1):
    W.box((AX + s * 1.48, 1.10, AZ), (0.14, 2.20, 0.14), CR, 'trim', r=0.02, bake=True)
    W.box((AX + s * 1.48, 0.34, AZ), (0.18, 0.68, 0.18), CO, 'trim', r=0.02, bake=False)
    W.block(AX + s * 1.48, AZ, 0.16, 0.16)
W.box((AX, 2.18, AZ), (3.16, 0.24, 0.16), CR, 'trim', r=0.02, bake=True)
# Front-facing checkered squares along the arch beam
V0, F0, V1, F1 = [], [], [], []
nx_b, nz_b = 14, 2
bw, bh = 2.86 / nx_b, 0.20 / nz_b
for ix in range(nx_b):
    for iy in range(nz_b):
        x0 = AX - 1.43 + ix * bw
        y0 = 2.08 + iy * bh
        pts = [(x0, y0, AZ + 0.092), (x0 + bw, y0, AZ + 0.092), (x0 + bw, y0 + bh, AZ + 0.092), (x0, y0 + bh, AZ + 0.092)]
        V, F = (V0, F0) if (ix + iy) % 2 == 0 else (V1, F1)
        b = len(V)
        V += pts
        F.append((b, b + 1, b + 2, b + 3))
W.mesh(V0, F0, SL, 'trim', bake=False)
W.mesh(V1, F1, CR, 'trim', bake=False)
W.sign('Khu Tốc Độ', (AX, 1.88, AZ + 0.14), 1.84, 0.32, bg=BL, fg=CR, edge='#3c667e')

# Tire stacks flanking the straightaway
tire_stack(-2.95, -2.18, n=2)
tire_stack(2.98, -2.18, n=2)
tire_stack(2.45, -2.72, n=2)

# Bunting strung between left post and arch, arch and right post
W.box((-3.30, 0.95, -2.95), (0.10, 1.90, 0.10), WO, 'wood', bake=True)
W.box((3.35, 0.95, -2.95), (0.10, 1.90, 0.10), WO, 'wood', bake=True)
pennants((-3.25, 1.82, -2.95), (AX - 1.48, 2.02, AZ), n=6, sag=0.16)
pennants((AX + 1.48, 2.02, AZ), (3.30, 1.82, -2.95), n=6, sag=0.16)

# Spectator bench on left side behind track
W.bench(-2.35, -3.55, 1.28, BL, back=True)
W.clear(-3.05, -1.65, -3.95, -3.15)

# Planters adding bright coastal garden color
planter_box(-2.90, -1.25, w=0.68, d=0.36, h=0.24, pot='#dc9c80', cols=('#f2aebf', '#f4d682', '#fffaf0'))
planter_box(2.92, -1.28, w=0.68, d=0.36, h=0.24, pot=BL, cols=('#f4d682', '#fffaf0', '#f2aebf'))

# Én's cozy coastal cottage behind Zone A
W.house(-1.2, -5.85, w=4.4, d=2.7, wh=2.15, rh=3.35, axis='x',
        wall=('clapboard', '#fdfaf2'), roof=('curvedtile', BL), ridge='#3e6a82', base='#e6dcc8')
W.window(-2.25, 1.26, -5.85, 0.78, 0.80, shutters=CO, glow=True)
W.window(-0.15, 1.26, -5.85, 0.78, 0.80, shutters=CO, glow=True)
W.door(-1.2, -5.85, 0.82, 1.76, YE)
W.awning(-1.2, 1.88, -4.48, 1.80, d=0.62, c0=CO, c1=CR, drop=0.22, n=6)
W.flowerbox(-2.25, 0.78, -5.72, 0.92)
W.flowerbox(-0.15, 0.78, -5.72, 0.92)

# Coastal framing trees & fences & connecting greenery to Zone B
W.fence(-5.8, -2.5, -3.6, -2.5)
W.fence(3.5, -2.5, 6.2, -2.5)
palm(W, -4.6, -3.9, 1.05)
W.tree(-5.8, -4.5, 0.95, 'round')
W.tree(4.4, -4.2, 0.98, 'round')
shr(W, -3.85, -1.85, 0.44, fl='#f4d682')
shr(W, 4.15, -1.75, 0.46, fl='#f2aebf')
shr(W, 5.45, -1.85, 0.42, fl='#fffaf0')
pt(W, 3.68, -0.92, 0.18, 0.28, BL, fl='#f4d682')
W.lamp(-3.45, -1.55, 1.80, '#5a7f94')
W.lamp(4.85, -2.15, 1.80, '#5a7f94')

# Marks for Zone A cars & cones
W.mark('xe_com_a', -1.16, 0.022, -1.94)
W.mark('xe_nhim_a', -0.46, 0.022, -1.94)
W.mark('xe_dau_a', 0.96, 0.022, -1.98)
W.mark('coc1_a', 0.44, 0.018, -1.78)
W.mark('coc2_a', 1.56, 0.018, -1.82)
W.mark('coc3_a', 0.62, 0.018, -2.38)
W.mark('coc_caro_a', -1.82, 0.018, -2.18)


# ═════ b · Khúc cua nhỏ có chậu cây và xe kẹt (Trang 3 & 4)
W.zone('b')
curved_road(0.0, -1.15, rx=2.65, rz=1.35, w=1.02, a0=195, a1=345, segs=18, y=0.018)
checkered_strip(-1.82, -1.86, 0.48, 0.88, nx=2, nz=4, y=0.026, yaw=22, c0=SL, c1=CR)
W.clear(-3.3, 3.3, -3.2, -1.35)

# Planter boxes framing the small curve ("khúc cua nhỏ có chậu cây và xe kẹt")
planter_box(1.78, -2.62, w=0.88, d=0.40, h=0.28, pot='#dc9c80', cols=('#f2aebf', '#f4d682', '#fffaf0'))
planter_box(-1.68, -2.85, w=0.86, d=0.40, h=0.28, pot=BL, cols=('#f4d682', '#fffaf0', '#f2aebf'))
planter_box(0.32, -3.32, w=0.92, d=0.40, h=0.28, pot='#dc9c80', cols=('#98c8dc', '#fffaf0', '#f2aebf'))
planter_box(2.05, -1.52, w=0.62, d=0.36, h=0.26, pot=CO, cols=('#f4d682', '#fffaf0'))

# Curve chevron arrow sign shifted left behind the bend so it stays clear of Nhím & Cốm
W.box((-1.62, 0.68, -3.28), (0.07, 1.36, 0.07), WO, 'wood', bake=True)
W.box((-1.62, 1.24, -3.22), (0.56, 0.34, 0.05), YE, 'trim', r=0.02, bake=False)
W.box((-1.62, 1.24, -3.19), (0.32, 0.055, 0.02), SL, 'trim', rot=(0, 0, -24), bake=False)
W.box((-1.62, 1.12, -3.19), (0.32, 0.055, 0.02), SL, 'trim', rot=(0, 0, 24), bake=False)
W.block(-1.62, -3.28, 0.14, 0.14)

# Tire stacks marking outer bend safety barrier
tire_stack(-2.78, -2.35, n=2)
tire_stack(2.78, -2.25, n=2)
tire_stack(1.22, -3.22, n=2)

# Small coastal pit-stop awning booth behind Zone B right
W.box((2.45, 1.05, -4.55), (2.25, 2.10, 1.45), '#fff4e0', 'trim', r=0.04, bake=True)
W.box((2.45, 2.12, -4.55), (2.40, 0.16, 1.60), TE, 'trim', r=0.03, bake=True)
W.awning(2.45, 1.78, -3.82, 2.15, d=0.72, c0=BL, c1=CR, drop=0.22, n=7)
W.window(2.45, 1.08, -3.81, 1.25, 0.72, shutters=CO, glow=True)
W.block(2.45, -4.55, 1.22, 0.82)

# Spectator bench on left-back & bunting
W.bench(-2.25, -3.98, 1.28, WO, back=True)
W.clear(-3.0, -1.5, -4.35, -3.55)
W.box((-2.85, 1.0, -3.15), (0.09, 2.0, 0.09), WO, 'wood', bake=True)
W.box((2.85, 1.0, -3.15), (0.09, 2.0, 0.09), WO, 'wood', bake=True)
pennants((-2.80, 1.92, -3.15), (2.80, 1.92, -3.15), n=12, sag=0.22)

# Distant coastal lighthouse silhouette in open sky gap behind Zone B!
lighthouse(-0.20, -11.6, s=0.85)

# Connecting greenery to Zone C
W.fence(-5.8, -2.6, -3.5, -2.6)
W.fence(3.5, -2.6, 5.9, -2.6)
palm(W, -4.4, -4.3, 1.08)
palm(W, 4.6, -4.2, 1.02)
W.tree(-3.6, -5.0, 0.96, 'round')
shr(W, -4.15, -1.78, 0.44, fl='#fffaf0')
shr(W, 4.05, -1.72, 0.46, fl='#f4d682')
shr(W, 5.35, -1.82, 0.42, fl='#98c8dc')
pt(W, -3.48, -0.95, 0.18, 0.28, '#dc9c80', fl='#fffaf0')
pt(W, 3.62, -0.95, 0.18, 0.28, BL, fl='#f2aebf')
W.lamp(-3.55, -2.15, 1.80, '#5a7f94')
W.lamp(4.15, -2.15, 1.80, '#5a7f94')

# Marks for Zone B curved track & stuck car
W.mark('start_b', -1.42, 0.024, -1.96)
W.mark('mid_b', -0.62, 0.024, -2.28)
W.mark('duaspot', 0.18, 0.024, -2.38)
W.mark('cuaspot', 0.88, 0.024, -1.88)
W.mark('coc1_b', 1.48, 0.018, -1.82)
W.mark('coc2_b', -2.02, 0.018, -2.18)


# ═════ c · Bãi cỏ làm quen Đậu, dù sọc xanh (Trang 5)
W.zone('c')
# Soft coastal grass clearing + woven picnic blanket in front of blue-striped umbrella
W.rug(-0.32, -2.12, 2.75, 1.38, BL, CR, YE, y=0.018)
W.clear(-1.9, 1.2, -2.95, -1.35)

# Big iconic blue-striped umbrella raised higher so characters' heads & Sao Ước stay clear against dusk sky!
umbrella_blue(0.32, -3.08, r=1.44, h=2.52, c0='#689eb8', c1=CR)

# Low wooden detective table on the right for Sổ Thám Tử, dấu ấn, trang bay
TX, TZ, TH = 1.66, -1.68, 0.50
W.table(TX, TZ, 1.08, 0.58, TH, id='banso', col=WO)
W.box((TX, TH + 0.006, TZ), (0.76, 0.012, 0.36), TE, 'trim', bake=False)
W.box((TX, TH + 0.010, TZ), (0.68, 0.012, 0.28), '#fff4dc', 'trim', bake=False)
W.mark('sothamtu', TX + 0.02, TH + 0.016, TZ)
W.clear(TX - 0.65, TX + 0.65, TZ - 0.42, TZ + 0.42)

# Cute low wooden garden bench on the left under warm dusk light
W.bench(-2.32, -2.55, 1.22, WO, back=True)
W.clear(-3.0, -1.65, -2.95, -2.15)

# Bunting from left post to umbrella-side post
W.box((-2.95, 0.95, -3.08), (0.09, 1.90, 0.09), WO, 'wood', bake=True)
W.box((2.95, 0.95, -3.08), (0.09, 1.90, 0.09), WO, 'wood', bake=True)
pennants((-2.90, 1.82, -3.08), (0.28, 2.18, -3.08), n=6, sag=0.14)
pennants((0.36, 2.18, -3.08), (2.90, 1.82, -3.08), n=6, sag=0.14)

# Planter pots framing the cozy grass lawn
planter_box(-2.98, -1.55, w=0.68, d=0.36, h=0.25, pot=BL, cols=('#fffaf0', '#f4d682', '#f2aebf'))
planter_box(2.75, -1.58, w=0.68, d=0.36, h=0.25, pot='#dc9c80', cols=('#f2aebf', '#fffaf0', '#98c8dc'))

# Distant "Bếp nhà Én" cottage on the right-back where trangbay flies in t5.l7!
W.house(4.85, -5.25, w=3.8, d=2.6, wh=2.05, rh=3.20, axis='x',
        wall=('plaster', '#fff4e4'), roof=('curvedtile', '#de907c'), ridge='#986274', base='#e6dcc8')
W.window(4.05, 1.20, -5.25, 0.72, 0.74, shutters=BL, glow=True)
W.window(5.65, 1.20, -5.25, 0.72, 0.74, shutters=BL, glow=True)
W.door(4.85, -5.25, 0.76, 1.68, TE)
# Cute pennant pole near Bếp nhà Én
W.add([cap((5.15, 0, -3.55), (5.15, 1.85, -3.55), 0.032)], WO, 'wood', res=.20, bake=False)
W.add(extr([(0, 0), (0.50, 0.10), (0, 0.24)], 0.014, (5.17, 1.56, -3.55)), CO, 'trim', res=.22, bake=False)

# Coastal framing trees & soft flowers
W.fence(-5.4, -2.6, -3.2, -2.6)
W.fence(3.2, -2.6, 5.8, -2.6)
palm(W, -4.2, -4.3, 1.04)
W.tree(-1.9, -5.4, 0.96, 'round')
W.tree(2.2, -5.5, 0.92, 'round')
shr(W, -3.85, -1.75, 0.44, fl='#f2aebf')
shr(W, 3.85, -1.75, 0.44, fl='#f4d682')
pt(W, -3.55, -0.92, 0.18, 0.28, '#dc9c80', fl='#fffaf0')
pt(W, 3.55, -0.92, 0.18, 0.28, BL, fl='#f4d682')
W.lamp(-3.25, -1.85, 1.82, '#5a7f94')
W.lamp(3.35, -1.85, 1.82, '#5a7f94')

# Marks for parked toy cars & checkered flag in Zone C
W.mark('xe_com_c', -1.06, 0.022, -2.10)
W.mark('xe_nhim_c', -0.40, 0.022, -2.16)
W.mark('xe_dau_c', 0.26, 0.022, -2.10)
W.mark('coc_caro_c', -1.56, 0.018, -2.15)


W.zone('all', 0)
forest_dry(W, 0.95, kinds=('round',))
W.mountains('soft')
W.finish(bake='nobake' not in sys.argv)
