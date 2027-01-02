"""Cốm (antigravity edition — v2 Pass 3 True Sculpted 3D Portrait)
Refined directly against the 50/50 pixel overlay on leveled Photo 2 & Photo 1:
- Exact Photo 2 soft child cheek & jaw fullness (W_FACE=0.0434, smooth rounded child U-chin,
  zero gaunt V-taper, zero boxy chin, zero chibi big-head distortion).
- Innocent bright 8-year-old Vietnamese child eyes (1.96:1 soft rounded-almond aperture,
  larger deep glossy obsidian-espresso irises tucked under upper lid, clean soft-skin lower
  lid with NO harsh black lower eyeliner, delicate double-eyelid fold & smiling lower puff,
  straight soft close-set child eyebrows matching Photo 2's exact brow line).
- Cute soft plump Vietnamese child button nose (smooth rounded profile dome with zero beak,
  clearly modeled 30%-width rounded wings, gentle warm underside W-contour).
- Sweet compact natural child smile with warm scalloped continuous 3D upper teeth arch
  (natural upper-lip shadow & corner fade, anchored to head for realistic speaking).
- Smooth rounded natural forehead hairline arch (zero heavy A-frame tent rolls), airy wispy
  bangs, seamless step-free silky back-hair shell, cute full sculpted ears + pearl studs,
  plush spiral buns, flat satin bows, organic pleated polka-dot dress, exact 9 kit bones.

Run:
  SHOTS=1 /tmp/bpyenv/venv311/bin/python com_antigravity.py -- OUTDIR
"""
import sys, os, math, time, struct, json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
KBCN_BLENDER = str(REPO_ROOT / 'kho-bau-chu-nghia' / 'nguon' / 'tools' / 'blender')
if KBCN_BLENDER not in sys.path:
    sys.path.insert(0, KBCN_BLENDER)

import bpy, bmesh
import numpy as np
from mathutils import Vector
from scipy.interpolate import PchipInterpolator
from PIL import Image, ImageFilter

from figlib import squeeze, BONES, hexrgb, ss, mix, over, soft, e2, seg2, nz3
from claylib import reset, link, activate, join, shade_smooth, B, K, V, N, tris, rotm

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = ARGS[0] if ARGS else '/tmp/com_agy_v2'
os.makedirs(OUT, exist_ok=True)

# ═══════════════════════════════════════════════════════════════════════════════
# 1. OVERLAY-CALIBRATED PHOTO 2 PORTRAIT PROPORTIONS (natural ~3.45 heads tall)
# ═══════════════════════════════════════════════════════════════════════════════
C_CHIN  = 0.2830       # bottom of softly rounded petite child chin (m)
H_SKULL = 0.1180       # chin to skull top (crown 0.401, hair crown 0.408, buns 0.425)
W_FACE  = 0.0434       # half cheek width (overlay-matched to Photo 2's sweet child cheeks!)
D_SKULL = 0.0492       # front-to-back skull half-depth
Y_T = lambda t: C_CHIN + H_SKULL * t

# Overlay-verified vertical landmarks from /tmp/photo2_exact_grid.jpg & 50/50 overlay
T_EYE   = 0.454        # eye center
T_LID   = 0.506        # double eyelid fold (mí đôi)
T_BROW  = 0.528        # straight soft close-set child brow center (lowered right onto Photo 2 brow!)
T_NOSE  = 0.282        # plump rounded nasal tip center
T_NBASE = 0.250        # nose base / columella bottom
T_MOUTH = 0.172        # sweet smile center
T_HL    = 0.726        # natural rounded child forehead hairline

EY = Y_T(T_EYE)        # ~0.3366
NY = Y_T(T_NOSE)       # ~0.3163
MY = Y_T(T_MOUTH)      # ~0.3033

# Absolute feature metrics matched 1:1 to 50/50 overlay on Photo 2!
CX_EYE  = 0.01895      # inter-eye half-spacing (matches Photo 2 overlay dead-on!)
EYE_HW  = 0.00910      # soft rounded-almond eye half-width
EYE_HH  = 0.00462      # +14% taller innocent child eye opening (aspect w/h = 1.97!)
MOUTH_W = 0.01780      # slightly more compact, sweeter joyful Photo 2 smile (~41% of full cheek span)

# Warm luminous Vietnamese child daylight palette (calibrated for PlayCanvas & Cycles)
SKIN_BASE   = '#f4d0b8'    # warm creamy peach-ivory Vietnamese child skin
SKIN_SHADE  = '#d59f89'
SKIN_SOCKET = '#e5b8a0'
SKIN_WARM   = '#ee9e96'
LIP_UPPER   = '#c97880'    # natural muted dusty-rose upper lip
LIP_LOWER   = '#dc8c94'    # soft warm natural rosy lower lip
LIP_SHEEN   = '#f4c0c6'
MOUTH_CAV   = '#65212d'    # warm dark-berry mouth interior shadow
TONGUE_COL  = '#c86977'
TEETH_COL   = '#e9dfd4'    # warm natural child ivory teeth (NEVER blinding toothpaste white!)
GUM_COL     = '#c47b83'
HAIR_BASE   = '#17141a'    # natural silky Vietnamese jet-espresso hair
HAIR_DARK   = '#0b090e'
HAIR_SHEEN  = '#4d4458'
PINK        = '#fca9c0'
PINK2       = '#ffd0dc'
ROSE        = '#ef6f97'
WHITE       = '#fffaf4'

# ═══════════════════════════════════════════════════════════════════════════════
# 2. MESH BUILDER HELPERS (clean structured quad grids & spline ribbons in BMesh)
# ═══════════════════════════════════════════════════════════════════════════════
def _dense_curve(pts, m=240):
    p = np.array(pts, float)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    q = np.linspace(0, s[-1], m)
    y = PchipInterpolator(s, p[:, 0])(q)
    v = PchipInterpolator(s, p[:, 1])(q)
    o = np.argsort(y)
    return y[o], v[o]

def _catmull_rom(pts, segs_per_span=6):
    p = [np.array(q, float) for q in pts]
    out = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(0, i - 1)], p[i], p[i + 1], p[min(len(p) - 1, i + 2)]
        for k in range(segs_per_span):
            t = k / segs_per_span
            out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    out.append(p[-1])
    return np.array(out, float)

def make_grid_mesh(name, verts_k, quads, uvs_grid, weights_fn):
    """Create a smooth Blender mesh from kit-space (x,y,z) vertices, quad indices, per-vertex UVs, and bone weights."""
    me = bpy.data.meshes.new(name)
    verts_b = [B(v) for v in verts_k]
    me.from_pydata(verts_b, [], quads)
    me.validate()
    me.update()
    ob = link(bpy.data.objects.new(name, me))
    activate(ob)
    shade_smooth(ob)
    uv_layer = me.uv_layers.new(name='UVMap')
    lv = np.empty(len(me.loops), np.int64)
    me.loops.foreach_get('vertex_index', lv)
    uv_layer.data.foreach_set('uv', uvs_grid[lv].astype(np.float32).ravel())
    W = weights_fn(verts_k)
    for bname, warr in W.items():
        vg = ob.vertex_groups.new(name=bname)
        w = np.round(np.clip(warr, 0.0, 1.0), 3)
        for idx in np.nonzero(w > 0.005)[0]:
            vg.add([int(idx)], float(w[idx]), 'REPLACE')
    return ob

def make_ribbon_mesh(name, pts, w0, w1, th0, th1, uv_rect, weights_fn,
                     segs=5, n_prof=8, arch=0.35, up_hint=None, cap_ends=True, width_fn=None):
    """Build a silky tapered 3D curved ribbon from spline control points."""
    C = _catmull_rom(pts, segs)
    M_pts = len(C)
    head_ctr = np.array([0.0, Y_T(0.50), -0.004])
    T = np.zeros_like(C)
    T[0] = C[1] - C[0]
    T[-1] = C[-1] - C[-2]
    T[1:-1] = C[2:] - C[:-2]
    T /= np.maximum(1e-9, np.linalg.norm(T, axis=1, keepdims=True))

    ang = np.linspace(0, 2 * math.pi, n_prof, endpoint=False)
    cx_p = np.cos(ang)
    cy_p = np.sin(ang) + arch * (1.0 - np.cos(ang) ** 2) * 0.5

    u0, v0, u1, v1 = uv_rect
    verts, uvs = [], []
    prev_out = None
    for i in range(M_pts):
        s = i / max(1, M_pts - 1)
        if width_fn is not None:
            w, th = width_fn(s)
        else:
            root_t = min(1.0, s / 0.10) * 0.25 + 0.75 if s < 0.10 else 1.0
            w = (w0 + (w1 - w0) * (s ** 1.30)) * (1.0 + 0.10 * math.sin(math.pi * min(1.0, s * 1.1))) * root_t
            th = (th0 + (th1 - th0) * (s ** 1.25)) * root_t
            if i == 0 and cap_ends:
                w *= 0.42; th *= 0.42
            elif i == M_pts - 1 and cap_ends:
                w *= 0.18; th *= 0.18

        out = np.array(up_hint, float) if up_hint is not None else (C[i] - head_ctr)
        out = out - T[i] * np.dot(out, T[i])
        nrm = np.linalg.norm(out)
        if nrm < 1e-6:
            out = prev_out if prev_out is not None else np.array([0.0, 0.0, 1.0])
            out = out - T[i] * np.dot(out, T[i])
            nrm = np.linalg.norm(out)
        out /= max(1e-9, nrm)
        if prev_out is not None and np.dot(out, prev_out) < 0:
            out = -out
        prev_out = out
        side = np.cross(out, T[i])
        side /= max(1e-9, np.linalg.norm(side))

        ring = C[i][None, :] + side[None, :] * (cx_p * w)[:, None] + out[None, :] * (cy_p * th)[:, None]
        verts.append(ring)
        uu = u0 + (u1 - u0) * (ang / (2 * math.pi))
        vv = np.full(n_prof, v0 + (v1 - v0) * s)
        uvs.append(np.stack([uu, vv], 1))

    verts_k = np.concatenate(verts, axis=0)
    uvs_grid = np.concatenate(uvs, axis=0)
    quads = []
    for i in range(M_pts - 1):
        r0, r1 = i * n_prof, (i + 1) * n_prof
        for j in range(n_prof):
            jn = (j + 1) % n_prof
            quads.append((r0 + j, r0 + jn, r1 + jn, r1 + j))
    if cap_ends:
        c0_idx, c1_idx = len(verts_k), len(verts_k) + 1
        verts_k = np.vstack([verts_k, C[0], C[-1]])
        uvs_grid = np.vstack([uvs_grid, [(u0 + u1) * 0.5, v0], [(u0 + u1) * 0.5, v1]])
        r_end = (M_pts - 1) * n_prof
        for j in range(n_prof):
            jn = (j + 1) % n_prof
            quads.append((c0_idx, jn, j))
            quads.append((c1_idx, r_end + j, r_end + jn))
    return make_grid_mesh(name, verts_k, quads, uvs_grid, weights_fn)

def make_lathe_mesh(name, profile_rz_y, n_az, uv_rect, weights_fn,
                    x_scale=1.0, z_scale=1.0, fold_fn=None, z_shift_fn=None,
                    center=(0, 0, 0), cap_top=True, cap_bot=True):
    """Build a smooth closed quad mesh by revolving (y, radius) profile around Y."""
    prof = np.array(profile_rz_y, float)
    nr = len(prof)
    ang = np.linspace(0, 2 * math.pi, n_az, endpoint=False)
    u0, v0, u1, v1 = uv_rect
    verts, uvs = [], []
    for i in range(nr):
        yy, rr = prof[i, 0], prof[i, 1]
        s = i / max(1, nr - 1)
        dr = fold_fn(ang, yy) if fold_fn else 0.0
        dz_s = z_shift_fn(yy) if z_shift_fn else 0.0
        r_eff = np.maximum(0.0004, rr + dr)
        xx = center[0] + np.sin(ang) * r_eff * x_scale
        zz = center[2] + dz_s + np.cos(ang) * r_eff * z_scale
        y_arr = np.full(n_az, center[1] + yy)
        verts.append(np.stack([xx, y_arr, zz], 1))
        uu = u0 + (u1 - u0) * (ang / (2 * math.pi))
        vv = np.full(n_az, v0 + (v1 - v0) * s)
        uvs.append(np.stack([uu, vv], 1))
    verts_k = np.concatenate(verts, axis=0)
    uvs_grid = np.concatenate(uvs, axis=0)
    quads = []
    for i in range(nr - 1):
        r0, r1 = i * n_az, (i + 1) * n_az
        for j in range(n_az):
            jn = (j + 1) % n_az
            quads.append((r0 + j, r0 + jn, r1 + jn, r1 + j))
    if cap_bot:
        bi = len(verts_k)
        dz0 = z_shift_fn(prof[0, 0]) if z_shift_fn else 0.0
        verts_k = np.vstack([verts_k, [center[0], center[1] + prof[0, 0], center[2] + dz0]])
        uvs_grid = np.vstack([uvs_grid, [(u0 + u1) * 0.5, v0]])
        for j in range(n_az):
            jn = (j + 1) % n_az
            quads.append((bi, jn, j))
    if cap_top:
        ti = len(verts_k)
        dz1 = z_shift_fn(prof[-1, 0]) if z_shift_fn else 0.0
        verts_k = np.vstack([verts_k, [center[0], center[1] + prof[-1, 0], center[2] + dz1]])
        uvs_grid = np.vstack([uvs_grid, [(u0 + u1) * 0.5, v1]])
        re = (nr - 1) * n_az
        for j in range(n_az):
            jn = (j + 1) % n_az
            quads.append((ti, re + j, re + jn))
    return make_grid_mesh(name, verts_k, quads, uvs_grid, weights_fn)

# ═══════════════════════════════════════════════════════════════════════════════
# 3. OVERLAY-EXACT PHOTO 2 FACE ANATOMY & SHARED EYEBALL GEOMETRY
# ═══════════════════════════════════════════════════════════════════════════════
# Soft youthful 8-year-old cheek & jaw fullness tracing Photo 2's 50/50 overlay edge cleanly!
HEAD_WIDTH_PTS = [
    (-0.006, 0.14), (0.008, 0.25), (0.042, 0.42), (0.098, 0.60),
    (0.175, 0.77),  (0.265, 0.895), (0.365, 0.968), (0.475, 1.000),
    (0.590, 0.968), (0.700, 0.895), (0.800, 0.785), (0.888, 0.590),
    (0.945, 0.300), (0.968, 0.0)
]
HEAD_FRONT_PTS = [
    (-0.006, 0.42), (0.038, 0.65), (0.120, 0.79), (0.240, 0.870),
    (0.390, 0.898), (0.545, 0.908), (0.680, 0.885), (0.800, 0.765),
    (0.900, 0.465), (0.968, -0.02)
]
HEAD_BACK_PTS = [
    (-0.006, 0.10), (0.045, -0.08), (0.145, -0.38), (0.285, -0.73),
    (0.460, -0.94), (0.630, -0.98), (0.785, -0.88), (0.885, -0.62),
    (0.938, -0.34), (0.968, -0.02)
]

_HW_Y, _HW_V = _dense_curve([(Y_T(t), v * W_FACE) for t, v in HEAD_WIDTH_PTS])
_HF_Y, _HF_V = _dense_curve([(Y_T(t), v * D_SKULL) for t, v in HEAD_FRONT_PTS])
_HB_Y, _HB_V = _dense_curve([(Y_T(t), v * D_SKULL) for t, v in HEAD_BACK_PTS])

def base_head_surface(theta, y_arr):
    """Smooth parametric base skull/face + neck surface in kit coordinates (x, y, z)."""
    yc = np.clip(y_arr, _HW_Y[0], _HW_Y[-1])
    w = np.maximum(np.interp(yc, _HW_Y, _HW_V), 0.0005)
    zf = np.interp(yc, _HF_Y, _HF_V)
    zb = np.interp(yc, _HB_Y, _HB_V)
    zc = 0.5 * (zf + zb)
    hz = np.maximum(0.5 * (zf - zb), 0.0005)

    c_th = np.cos(theta)
    s_th = np.sin(theta)
    x = w * np.sign(s_th) * (np.abs(s_th) ** 0.94)
    z = zc + hz * np.sign(c_th) * (np.abs(c_th) ** 0.94)

    # Smooth slender neck strictly tucked under chin
    neck_t = ss(-y_arr, -0.287, -0.273)
    r_neck = 0.0154 + 0.0014 * ss(-y_arr, -0.270, -0.256)
    x_neck = r_neck * s_th
    z_neck = -0.0055 + r_neck * 0.96 * c_th
    x = x * (1.0 - neck_t) + x_neck * neck_t
    z = z * (1.0 - neck_t) + z_neck * neck_t
    return x, y_arr, z

def _base_front_z(x_scalar, y_scalar):
    yc = float(np.clip(y_scalar, _HW_Y[0], _HW_Y[-1]))
    w = max(0.001, float(np.interp(yc, _HW_Y, _HW_V)))
    s_th = float(np.clip(x_scalar / w, -0.99, 0.99))
    th = math.asin(s_th)
    _, _, bz = base_head_surface(np.array([th]), np.array([y_scalar]))
    return float(bz[0])

# SHARED 3D EYEBALL SPHERE PARAMETERS (mathematically guarantees ZERO outer pop-out at 0..90 deg!)
R_EYE = 0.0118
_Z_EYE_BASE = _base_front_z(CX_EYE, EY)
EYE_CX_OFF = CX_EYE - 0.0022
EYE_CZ     = _Z_EYE_BASE - R_EYE - 0.0019

def eyeball_front_z(x, y, s):
    dx = x - s * EYE_CX_OFF
    dy = y - EY
    r2 = dx * dx + dy * dy
    return EYE_CZ + np.sqrt(np.maximum(0.0, R_EYE * R_EYE - r2))

# Exact Photo 2 innocent bright 8-year-old soft rounded-almond eye opening (w/h = 1.97!)
def eye_top_y(u):
    uc = np.clip(u, -1.0, 1.0)
    skew = 1.0 - 0.06 * np.sin(uc * math.pi)
    return EYE_HH * np.maximum(0.0, 1.0 - np.abs(uc) ** 2.35) ** 0.60 * skew

def eye_bot_y(u):
    uc = np.clip(u, -1.0, 1.0)
    return -EYE_HH * 0.84 * np.maximum(0.0, 1.0 - np.abs(uc) ** 2.30) ** 0.70 + EYE_HH * 0.11 * uc

def eye_sdf_2d(x, y, s):
    x0 = s * CX_EYE
    u = (x - x0) / EYE_HW * s
    dy = y - EY - 0.00042 * u
    d_top = dy - eye_top_y(u)
    d_bot = eye_bot_y(u) - dy
    d_lr = (np.abs(u) - 1.0) * EYE_HW
    return np.maximum(np.maximum(d_top, d_bot), d_lr)

# Exact Photo 2 sweet joyful open smile (compact width, sweet U-curve open teeth reveal, balanced pillowy lower lip!)
def mouth_curves(x):
    u = np.clip(x / MOUTH_W, -1.35, 1.35)
    uc = np.clip(np.abs(x / MOUTH_W), 0.0, 1.0)
    arch = 0.0040 * (u ** 2)                    # sweet joyful upturned corners (Photo 2!)
    kp = lambda p: np.maximum(0.0, 1.0 - uc ** 2) ** p
    cupid = 1.0 - 0.24 * np.exp(-(u / 0.16) ** 2) + 0.09 * np.exp(-((np.abs(u) - 0.24) / 0.16) ** 2)
    U_out = MY + arch + 0.0028 * kp(0.72) * cupid
    wi = MOUTH_W * 0.87
    uci = np.clip(np.abs(x / wi), 0.0, 1.0)
    kpi = lambda p: np.maximum(0.0, 1.0 - uci ** 2) ** p
    U_in = MY + arch + 0.0006 * kpi(0.78)
    D_in = MY + arch - 0.0043 * kpi(0.62)
    D_out = MY + arch - 0.0085 * kp(0.56)
    return U_out, U_in, D_in, D_out

def mouth_sdfs(x, y):
    U_out, U_in, D_in, D_out = mouth_curves(x)
    wi = MOUTH_W * 0.87
    d_outer = np.maximum(np.maximum(y - U_out, D_out - y), np.abs(x) - MOUTH_W)
    d_inner = np.maximum(np.maximum(y - U_in, D_in - y), np.abs(x) - wi)
    return d_outer, d_inner, U_out, U_in, D_in, D_out

def sculpt_face_displacement(x, y, z):
    """Millimeter-precision anatomical sculpting of Cốm's exact Photo 2 face!"""
    ax = np.abs(x)
    fr = ss(z, 0.004, 0.022)
    dx = np.zeros_like(x)
    dy = np.zeros_like(y)
    dz = np.zeros_like(z)
    ao = np.zeros_like(x)

    # 1. Sweet youthful forward apple cheeks (lifted gently in smile!)
    for s in (-1, 1):
        g_ch = np.exp(-(((x - s * W_FACE * 0.50) / (W_FACE * 0.32)) ** 2 + ((y - Y_T(0.325)) / (H_SKULL * 0.125)) ** 2)) * fr
        dz += 0.0024 * g_ch
        g_br = np.exp(-(((x - s * W_FACE * 0.46) / (W_FACE * 0.34)) ** 2 + ((y - Y_T(0.535)) / (H_SKULL * 0.055)) ** 2)) * fr
        dz += 0.0008 * g_br

    # 2. TRUE 3D ORBITAL SOCKETS & WRAPPING EYELIDS (mathematically guaranteed IN FRONT of eyeballs!)
    for s in (-1, 1):
        x0 = s * CX_EYE
        u = (x - x0) / EYE_HW * s
        dy_e = y - EY - 0.00042 * u
        zb = eyeball_front_z(x, y, s)

        g_sock = np.exp(-(((x - x0) / (EYE_HW * 1.45)) ** 2 + ((y - EY) / (EYE_HH * 2.15)) ** 2)) * fr
        dz -= 0.0014 * g_sock
        ao += 0.13 * g_sock

        d_eye = eye_sdf_2d(x, y, s)
        in_eye = soft(d_eye, 0.00048) * fr

        # INSIDE eye opening: push head socket cleanly behind curved eyeball!
        cur_z = z + dz
        target_behind = zb - 0.0020
        dz += in_eye * np.minimum(0.0, target_behind - cur_z)
        ao += 0.30 * in_eye

        # OUTSIDE eye opening: smooth sculpted 3D eyelids hugging IN FRONT of eyeball!
        near_eye = np.exp(-(((x - x0) / (EYE_HW * 1.38)) ** 2 + ((y - EY) / (EYE_HH * 1.85)) ** 2)) * (1.0 - in_eye) * fr
        lid_clear = np.maximum(0.0, (zb + 0.00135) - (z + dz))
        dz += lid_clear * ss(near_eye, 0.05, 0.45)

        top_c = eye_top_y(u)
        band_u = np.exp(-((dy_e - (top_c + 0.00085)) / 0.00110) ** 2) * ss(1.14 - np.abs(u), -0.08, 0.22) * (1.0 - in_eye) * fr
        dz += 0.00130 * band_u

        # Authentic Photo 2 DOUBLE-EYELID FOLD (mí đôi) in real 3D geometry!
        crease_y = top_c + 0.00180 * (0.86 + 0.22 * np.exp(-(u / 0.65) ** 2))
        g_crease = np.exp(-((dy_e - crease_y) / 0.00050) ** 2) * ss(1.02 - np.abs(u), -0.08, 0.20) * (1.0 - in_eye) * fr
        dz -= 0.00065 * g_crease
        ao += 0.22 * g_crease
        g_hood = np.exp(-((dy_e - (crease_y + 0.00115)) / 0.00130) ** 2) * ss(1.10 - np.abs(u), -0.08, 0.22) * fr
        dz += 0.00080 * g_hood

        # Clean soft lower eyelid + signature Photo 2 SMILING LOWER-LID CUSHION (bọng mắt cười)!
        bot_c = eye_bot_y(u)
        band_b = np.exp(-((dy_e - (bot_c - 0.00065)) / 0.00085) ** 2) * ss(1.10 - np.abs(u), -0.08, 0.22) * (1.0 - in_eye) * fr
        dz += 0.00085 * band_b
        g_puff = np.exp(-((dy_e - (bot_c - 0.0020)) / 0.00130) ** 2) * ss(0.92 - np.abs(u), -0.12, 0.26) * fr
        dz += 0.00085 * g_puff
        g_puff_sh = np.exp(-((dy_e - (bot_c - 0.0035)) / 0.00085) ** 2) * ss(0.86 - np.abs(u), -0.12, 0.25) * fr
        dz -= 0.00028 * g_puff_sh
        ao += 0.10 * g_puff_sh

    # 3. CUTE PLUMP SOFT VIETNAMESE CHILD BUTTON NOSE (smooth rounded dome in profile — ZERO pointy beak!)
    # Low, soft child bridge smoothly blending into rounded nasal ball tip
    t_br = np.clip((y - (NY + 0.0012)) / (Y_T(0.455) - (NY + 0.0012)), 0.0, 1.0)
    w_br = 0.0056 - 0.0012 * t_br + 0.0014 * (t_br ** 2)
    h_br = 0.0030 * ((1.0 - t_br) ** 1.15 * 0.68 + 0.32 * (1.0 - t_br)) * ss(Y_T(0.460) - y, 0.0, 0.0060) * ss(y - (NY - 0.0035), 0.0, 0.0050)
    dz += np.exp(-((x / w_br) ** 2)) * h_br * fr

    # Broad, soft, vertically rounded child button nasal tip (smooth round profile dome — NO triangle tip!)
    g_tip = np.exp(-((x / 0.0074) ** 2 + ((y - (NY + 0.0004)) / 0.0064) ** 2)) * fr
    dz += 0.0046 * g_tip
    # Rounded underside columella curving gently back into upper lip (smooth profile under-curve!)
    g_col = np.exp(-((x / 0.0056) ** 2 + ((y - (NY - 0.0026)) / 0.0032) ** 2)) * fr
    dz += 0.0024 * g_col

    # Plump rounded Vietnamese child nasal wings (cánh mũi tròn: clearly visible & adorable ~30% face width!)
    for s in (-1, 1):
        wx = s * 0.0084
        wy = NY - 0.0012
        g_wing = np.exp(-(((x - wx) / 0.0046) ** 2 + ((y - wy) / 0.0036) ** 2)) * fr
        dz += 0.0036 * g_wing
        dx += s * 0.0008 * g_wing
        # Soft distinct curved alar crease framing each rounded nostril wing!
        g_alar = np.exp(-(((x - s * 0.0122) / 0.0016) ** 2 + ((y - (NY - 0.0010)) / 0.0034) ** 2)) * fr
        dz -= 0.00085 * g_alar
        ao += 0.28 * g_alar
        # Gentle underside nostril recess (forms Photo 2's soft natural W-curve under the nose!)
        g_nost = np.exp(-(((x - s * 0.0052) / 0.0022) ** 2 + ((y - (NY - 0.0040)) / 0.0011) ** 2)) * fr
        dz -= 0.0015 * g_nost
        dy += 0.0005 * g_nost
        ao += 0.42 * g_nost

    # Distinct soft warm under-nose shadow (makes the cute button nose pop clearly in front & PlayCanvas!)
    g_subn = np.exp(-((x / 0.0098) ** 2 + ((y - (NY - 0.0048)) / 0.0017) ** 2)) * fr
    dz -= 0.0010 * g_subn
    ao += 0.34 * g_subn

    g_phil = np.exp(-((x / 0.0025) ** 2 + ((y - Y_T(0.222)) / 0.0030) ** 2)) * fr
    dz -= 0.00048 * g_phil
    ao += 0.08 * g_phil

    # 4. TRUE 3D SCULPTED SWEET JOYFUL SMILE
    d_out, d_in, U_out, U_in, D_in, D_out = mouth_sdfs(x, y)
    in_cav = soft(d_in, 0.00048) * fr
    dz -= 0.0062 * in_cav
    ao += 0.48 * in_cav

    u_mid = 0.5 * (U_out + U_in)
    u_hw = np.maximum(0.0007, 0.5 * (U_out - U_in))
    g_ulip = np.exp(-(((y - u_mid) / (u_hw * 1.12)) ** 2)) * ss(MOUTH_W - ax, -0.0012, 0.0028) * (1.0 - in_cav) * fr
    dz += 0.0017 * g_ulip

    l_mid = 0.5 * (D_in + D_out)
    l_hw = np.maximum(0.0010, 0.5 * (D_in - D_out))
    g_llip = np.exp(-(((y - l_mid) / (l_hw * 1.08)) ** 2)) * ss(MOUTH_W * 0.96 - ax, -0.0012, 0.0032) * (1.0 - in_cav) * fr
    dz += 0.0025 * g_llip

    # Soft smile corner dimple + lifted youthful smile cheeks
    for s in (-1, 1):
        mcx = s * (MOUTH_W + 0.0012)
        mcy = MY + 0.0040
        g_mc = np.exp(-(((x - mcx) / 0.0024) ** 2 + ((y - mcy) / 0.0030) ** 2)) * fr
        dz -= 0.00085 * g_mc
        ao += 0.16 * g_mc
        g_sl = np.exp(-(((x - s * (MOUTH_W + 0.0056)) / 0.0062) ** 2 + ((y - (MY + 0.0090)) / 0.0072) ** 2)) * fr
        dz += 0.0012 * g_sl

    # Soft labiomental crease + sweet rounded U-chin cushion
    g_ment = np.exp(-((x / 0.0090) ** 2 + ((y - Y_T(0.070)) / 0.0024) ** 2)) * fr
    dz -= 0.00095 * g_ment
    ao += 0.15 * g_ment

    g_chin = np.exp(-((x / (W_FACE * 0.36)) ** 2 + ((y - Y_T(0.036)) / (H_SKULL * 0.044)) ** 2)) * fr
    dz += 0.0014 * g_chin

    return dx, dy, dz, np.clip(ao, 0.0, 1.0)

def head_surface_point(x, y):
    yc = np.clip(y, _HW_Y[0], _HW_Y[-1])
    w = max(0.001, float(np.interp(yc, _HW_Y, _HW_V)))
    s_th = np.clip(x / w, -0.99, 0.99)
    th = math.asin(s_th)
    bx, by, bz = base_head_surface(np.array([th]), np.array([y]))
    dx, dy, dz, _ = sculpt_face_displacement(bx, by, bz)
    return float(bz[0] + dz[0])

# ═══════════════════════════════════════════════════════════════════════════════
# 4. BUILD HIGH-PRECISION SCULPTED HEAD, EYES, TEETH, EARS, SILKY HAIR & BODY
# ═══════════════════════════════════════════════════════════════════════════════
UV_FACE   = (0.01, 0.43, 0.57, 0.99)
UV_EYE    = (0.59, 0.78, 0.79, 0.99)
UV_TEETH  = (0.81, 0.78, 0.99, 0.99)
UV_HAIR   = (0.59, 0.43, 0.99, 0.76)
UV_BODY   = (0.01, 0.01, 0.99, 0.41)

def _face_uv_from_xyz(x, y, z):
    u0, v0, u1, v1 = UV_FACE
    ang = np.arctan2(x, z + 0.003) / math.pi
    u_norm = 0.5 + 0.5 * np.sign(ang) * (np.abs(ang) ** 0.78)
    v_norm = np.clip((y - 0.254) / (0.405 - 0.254), 0.0, 1.0)
    return u0 + (u1 - u0) * u_norm, v0 + (v1 - v0) * v_norm

def build_sculpted_head():
    t_lin = np.linspace(-1.0, 1.0, 140, endpoint=False)
    theta = math.pi * (0.45 * t_lin + 0.55 * (t_lin ** 3))

    y_seg = np.unique(np.concatenate([
        np.linspace(0.256, 0.281, 9),
        np.linspace(0.281, Y_T(0.11), 12),
        np.linspace(Y_T(0.11), Y_T(0.23), 24),
        np.linspace(Y_T(0.23), Y_T(0.35), 20),
        np.linspace(Y_T(0.35), Y_T(0.56), 34),
        np.linspace(Y_T(0.56), Y_T(0.80), 14),
        np.linspace(Y_T(0.80), Y_T(0.966), 10),
    ]))
    NU, NV = len(theta), len(y_seg)
    TH, YY = np.meshgrid(theta, y_seg, indexing='xy')
    bx, by, bz = base_head_surface(TH.ravel(), YY.ravel())
    dx, dy, dz, _ = sculpt_face_displacement(bx, by, bz)
    X, Y, Z = bx + dx, by + dy, bz + dz
    verts_k = np.stack([X, Y, Z], 1)

    verts_3d = verts_k.reshape(NV, NU, 3)
    verts_ext = np.concatenate([verts_3d, verts_3d[:, :1, :]], axis=1)
    NU_E = NU + 1
    u0, v0, u1, v1 = UV_FACE
    ang_ext = np.concatenate([theta, [math.pi]]) / math.pi
    u_col = u0 + (u1 - u0) * (0.5 + 0.5 * np.sign(ang_ext) * (np.abs(ang_ext) ** 0.78))
    v_row = v0 + (v1 - v0) * np.clip((y_seg - 0.254) / (0.405 - 0.254), 0.0, 1.0)
    UU, VV = np.meshgrid(u_col, v_row, indexing='xy')
    uvs_grid = np.stack([UU.ravel(), VV.ravel()], 1)
    verts_flat = verts_ext.reshape(-1, 3)

    quads = []
    for r in range(NV - 1):
        r0, r1 = r * NU_E, (r + 1) * NU_E
        for c in range(NU):
            quads.append((r0 + c, r0 + c + 1, r1 + c + 1, r1 + c))
    top_idx = len(verts_flat)
    verts_flat = np.vstack([verts_flat, [0.0, Y_T(0.968), -0.002]])
    uvs_grid = np.vstack([uvs_grid, [(u0 + u1) * 0.5, v1]])
    re = (NV - 1) * NU_E
    for c in range(NU):
        quads.append((top_idx, re + c, re + c + 1))

    def head_weights(P):
        px, py, pz = P[:, 0], P[:, 1], P[:, 2]
        fr = ss(pz, 0.012, 0.026)
        d_out, d_in, U_out, U_in, D_in, D_out = mouth_sdfs(px, py)
        w_in = soft(d_in, 0.0010) * ss(U_in - py, -0.0002, 0.0018) * fr
        w_low = soft(d_out, 0.0022) * ss(U_in - py, 0.0002, 0.0024) * fr * 0.85
        w_up = soft(d_out, 0.0014) * ss(py - D_in, 0.0005, 0.0025) * fr * 0.12
        wm = np.clip(np.maximum(w_in, np.maximum(w_low, w_up)), 0.0, 1.0)
        ws = ss(-py, -0.272, -0.258) * (1.0 - wm)
        wh = np.clip(1.0 - wm - ws, 0.0, 1.0)
        return {'head': wh, 'mouth': wm, 'spine': ws}

    return make_grid_mesh('head', verts_flat, quads, uvs_grid, head_weights)

def build_3d_eyes():
    """Curved 3D eyeballs tucked strictly INSIDE sculpted eyelids + delicate natural UPPER lash arc ONLY
    (NO harsh black lower eyeliner — keeps her innocent 8-year-old Photo 2 look!)."""
    objs = []
    u0, v0, u1, v1 = UV_EYE
    uc_e = 0.5 * (u0 + u1)
    vc_e = 0.5 * (v0 + v1)
    ur_e = 0.42 * (u1 - u0)
    vr_e = 0.42 * (v1 - v0)

    for s in (-1, 1):
        x0 = s * CX_EYE
        cx_s = s * EYE_CX_OFF

        nu_e, nv_e = 24, 18
        us = np.linspace(-1.24, 1.24, nu_e)
        vs = np.linspace(-1.46, 1.46, nv_e)
        verts, uvs = [], []
        for vv in vs:
            for uu in us:
                ex = x0 + s * uu * EYE_HW
                ey_a = EY + vv * EYE_HH + 0.00042 * uu
                dx_c = ex - cx_s
                dy_c = ey_a - EY
                r2 = dx_c * dx_c + dy_c * dy_c
                ez = EYE_CZ + math.sqrt(max(1e-6, R_EYE * R_EYE - min(r2, (R_EYE * 0.94) ** 2)))
                cornea = 0.00038 * math.exp(-((uu / 0.54) ** 2 + (vv / 0.85) ** 2))
                verts.append([ex, ey_a, ez + cornea])
                uvs.append([uc_e + (uu / 1.24) * ur_e, vc_e + (vv / 1.46) * vr_e])
        verts_k = np.array(verts, float)
        uvs_grid = np.array(uvs, float)
        quads = []
        for r in range(nv_e - 1):
            for c in range(nu_e - 1):
                a = r * nu_e + c
                if s > 0:
                    quads.append((a, a + 1, a + nu_e + 1, a + nu_e))
                else:
                    quads.append((a, a + nu_e, a + nu_e + 1, a + 1))
        objs.append(make_grid_mesh(f'eyeball_{s}', verts_k, quads, uvs_grid, lambda P: {'eyes': np.ones(len(P))}))

        # Soft natural velvety 3D UPPER EYELASH RIBBON hugging the curved upper eyelid rim
        us_l = np.linspace(-0.92, 1.04, 17)
        lash_pts = []
        for uu in us_l:
            lx = x0 + s * uu * EYE_HW
            wing_y = 0.00024 * max(0.0, (uu - 0.86) / 0.18) ** 1.4
            ly = EY + eye_top_y(min(1.0, uu)) + 0.00042 * uu + 0.00014 + wing_y
            zb_l = float(eyeball_front_z(np.array([lx]), np.array([ly]), s)[0])
            zh_l = head_surface_point(lx, ly + 0.0005)
            lz = max(zb_l + 0.00080, zh_l + 0.00024)
            lash_pts.append((lx, ly, lz))
        lash_uv = (u0 + 0.006, v0 + 0.006, u0 + 0.045, v0 + 0.045)
        def lash_w(t_s):
            w = 0.00030 + 0.00044 * math.sin(math.pi * (t_s ** 0.80)) * (0.74 + 0.34 * t_s)
            th = 0.00030 + 0.00024 * math.sin(math.pi * t_s)
            return w, th
        objs.append(make_ribbon_mesh(
            f'lash_up_{s}', lash_pts, 0.00045, 0.00045, 0.00035, 0.00035,
            uv_rect=lash_uv, weights_fn=lambda P: {'eyes': np.ones(len(P))},
            segs=2, n_prof=6, arch=0.12, up_hint=(0, 0.15, 1.0), width_fn=lash_w
        ))
    return objs

def build_3d_mouth_interior():
    """Continuous sculpted warm child upper teeth arch + tucked lower teeth + tongue."""
    objs = []
    u0, v0, u1, v1 = UV_TEETH
    z_front = head_surface_point(0.0, MY + 0.0020)
    z_arch = z_front - 0.0026
    wi = MOUTH_W * 0.84

    uv_t = (u0 + 0.01, 0.5 * (v0 + v1) + 0.01, u1 - 0.01, v1 - 0.01)
    uv_g = (u0 + 0.01, v0 + 0.01, u1 - 0.01, 0.5 * (v0 + v1) - 0.01)

    nu, nv = 36, 8
    us = np.linspace(-1.0, 1.0, nu)
    vs = np.linspace(0.0, 1.0, nv)
    verts, uvs = [], []
    seam_u = np.array([-0.74, -0.50, -0.27, 0.0, 0.27, 0.50, 0.74])
    for iv, vv in enumerate(vs):
        for iu, uu in enumerate(us):
            xx = uu * wi * 0.94
            _, U_in_c, _, _ = mouth_curves(np.array([xx]))
            d_seam = float(np.min(np.abs(uu - seam_u)))
            flute = math.exp(-((d_seam / 0.044) ** 2))
            central_len = 0.00034 * math.exp(-((abs(uu) - 0.135) / 0.14) ** 2)
            edge_drop = (0.0033 + central_len) * (1.0 - 0.26 * (uu ** 2)) - 0.00038 * flute
            y_top = float(U_in_c[0]) + 0.0014
            y_bot = float(U_in_c[0]) - edge_drop
            yy = y_bot + (y_top - y_bot) * vv
            arch_z = z_arch - 0.0054 * (uu ** 2)
            crown_z = 0.00065 * math.sin(vv * math.pi * 0.82 + 0.12) - 0.00028 * flute * (1.0 - 0.35 * vv)
            zz = arch_z + crown_z
            verts.append([xx, yy, zz])
            uvs.append([uv_t[0] + (uv_t[2] - uv_t[0]) * (0.5 + 0.48 * uu),
                        uv_t[1] + (uv_t[3] - uv_t[1]) * vv])
    quads = [(iv * nu + iu, iv * nu + iu + 1, (iv + 1) * nu + iu + 1, (iv + 1) * nu + iu)
             for iv in range(nv - 1) for iu in range(nu - 1)]
    objs.append(make_grid_mesh(
        'upper_teeth_arch', np.array(verts), quads, np.array(uvs),
        lambda P: {'head': np.full(len(P), 0.86), 'mouth': np.full(len(P), 0.14)}
    ))

    nu_l, nv_l = 22, 5
    us_l, vs_l = np.linspace(-0.82, 0.82, nu_l), np.linspace(0.0, 1.0, nv_l)
    verts_l, uvs_l = [], []
    for vv in vs_l:
        for uu in us_l:
            xx = uu * wi * 0.84
            _, _, D_in_c, _ = mouth_curves(np.array([xx]))
            y_bot = float(D_in_c[0]) - 0.0014
            y_top = float(D_in_c[0]) + 0.0005 * (1.0 - 0.4 * uu ** 2)
            yy = y_bot + (y_top - y_bot) * vv
            zz = z_arch - 0.0016 - 0.0052 * (uu ** 2) + 0.00035 * math.sin(vv * math.pi)
            verts_l.append([xx, yy, zz])
            uvs_l.append([uv_t[0] + (uv_t[2] - uv_t[0]) * (0.5 + 0.46 * uu),
                          uv_t[1] + (uv_t[3] - uv_t[1]) * (0.15 + 0.55 * (1.0 - vv))])
    q_l = [(iv * nu_l + iu, iv * nu_l + iu + 1, (iv + 1) * nu_l + iu + 1, (iv + 1) * nu_l + iu)
           for iv in range(nv_l - 1) for iu in range(nu_l - 1)]
    objs.append(make_grid_mesh('lower_teeth_arch', np.array(verts_l), q_l, np.array(uvs_l),
                               lambda P: {'mouth': np.ones(len(P))}))

    nu_g, nv_g = 12, 7
    us_g, vs_g = np.linspace(-1.0, 1.0, nu_g), np.linspace(0.0, 1.0, nv_g)
    verts_g, uvs_g = [], []
    for vv in vs_g:
        for uu in us_g:
            xx = uu * wi * 0.68 * math.sqrt(max(0.15, 1.0 - (vv * 0.7) ** 2))
            yy = MY - 0.0040 + 0.0018 * math.sin(vv * math.pi) * (1.0 - 0.35 * uu ** 2)
            zz = z_arch - 0.0024 - 0.0050 * vv + 0.0008 * (1.0 - uu ** 2)
            verts_g.append([xx, yy, zz])
            uvs_g.append([uv_g[0] + (uv_g[2] - uv_g[0]) * (0.5 + 0.45 * uu), uv_g[1] + (uv_g[3] - uv_g[1]) * vv])
    q_g = [(iv * nu_g + iu, iv * nu_g + iu + 1, (iv + 1) * nu_g + iu + 1, (iv + 1) * nu_g + iu)
           for iv in range(nv_g - 1) for iu in range(nu_g - 1)]
    objs.append(make_grid_mesh('tongue', np.array(verts_g), q_g, np.array(uvs_g), lambda P: {'mouth': np.ones(len(P))}))
    return objs

def build_sculpted_ears():
    """Cute full sculpted 3D child ears cleanly tucked behind silky side hair + tiny pearl stud earrings!"""
    objs = []
    for s in (-1, 1):
        ear_h = 0.0124
        ear_w = 0.0080
        base_pos = np.array([s * (W_FACE * 0.93), Y_T(0.392), -0.0012])
        R_ear = rotm((3, s * -30, s * -8))
        nu, nv = 20, 11
        ang = np.linspace(0, 2 * math.pi, nu, endpoint=False)
        rad = np.linspace(0.0, 1.0, nv)
        verts, uvs = [], []
        for ir, rr in enumerate(rad):
            for ia, a in enumerate(ang):
                ca, sa = math.cos(a), math.sin(a)
                taper = 1.0 + 0.16 * sa - 0.14 * max(0.0, -sa)
                lx = s * (0.0018 + ear_w * rr * (0.52 + 0.48 * ca) * taper)
                ly = ear_h * rr * sa
                helix = 0.0026 * math.exp(-((rr - 0.80) / 0.18) ** 2) * (0.55 + 0.45 * ss(sa, -0.5, 0.5))
                concha = -0.0020 * math.exp(-((rr - 0.30) / 0.28) ** 2)
                back_dome = -0.0038 * (rr ** 2)
                lz = helix + concha + back_dome
                p = base_pos + R_ear @ np.array([lx, ly, lz])
                verts.append(p)
                eu, ev = _face_uv_from_xyz(np.array([p[0]]), np.array([p[1]]), np.array([p[2]]))
                uvs.append([float(eu[0]), float(ev[0])])
        verts_k = np.array(verts, float)
        uvs_grid = np.array(uvs, float)
        quads = []
        for ir in range(nv - 1):
            r0, r1 = ir * nu, (ir + 1) * nu
            for ia in range(nu):
                ian = (ia + 1) % nu
                if s > 0:
                    quads.append((r0 + ia, r0 + ian, r1 + ian, r1 + ia))
                else:
                    quads.append((r0 + ia, r1 + ia, r1 + ian, r0 + ian))
        objs.append(make_grid_mesh(f'ear_{s}', verts_k, quads, uvs_grid, lambda P: {'head': np.ones(len(P))}))

        # Tiny cute pearl stud earring on earlobe (Photo 2!)
        lobe_p = base_pos + R_ear @ np.array([s * 0.0055, -ear_h * 0.72, 0.0015])
        stud_prof = [(y, math.sqrt(max(1e-8, 0.00142 ** 2 - y ** 2))) for y in np.linspace(-0.00138, 0.00138, 7)]
        objs.append(make_lathe_mesh(
            f'earring_{s}', stud_prof, 10, (0.04, 0.34, 0.10, 0.39),
            lambda P: {'head': np.ones(len(P))}, x_scale=1.08, z_scale=0.88, center=tuple(lobe_p)
        ))
    return objs

def build_ribbon_hair():
    """Smooth, cohesive, step-free silky black hair matching Photo 2's natural rounded forehead arch:
    - Rounded dome hairline (NO heavy diagonal A-frame tent rolls!)
    - Airy delicate wispy Photo 2 forehead bangs
    - Seamless tucked back-hair shell flowing behind ears (ZERO side ledge/step in cu90!)
    - Plush sculpted spiral twin buns + flat satin ribbon pink bows!"""
    objs = []
    u0, v0, u1, v1 = UV_HAIR
    h_w = lambda P: {'head': np.ones(len(P))}

    # 1. SMOOTH ROUNDED SCALP CAP (hugs temple hairline seamlessly -> zero floating temple gap!)
    L_hair_fn = PchipInterpolator(
        [0, 22, 42, 62, 80, 96, 122, 150, 181],
        [T_HL, T_HL - 0.006, T_HL - 0.024, 0.640, 0.495, 0.375, 0.150, 0.075, 0.060]
    )
    nu_c, nv_c = 64, 24
    ang_c = np.linspace(-math.pi, math.pi, nu_c + 1)
    s_v = np.linspace(0.0, 1.0, nv_c)
    verts_c, uvs_c = [], []
    for iv, sv in enumerate(s_v):
        for ia, th in enumerate(ang_c):
            a_deg = abs(math.degrees(th))
            t_lo = float(L_hair_fn(a_deg))
            t_cur = t_lo + (0.952 - t_lo) * sv
            yy = Y_T(t_cur)
            bx, by, bz = base_head_surface(np.array([th]), np.array([yy]))
            thick = -0.0005 + 0.0056 * (sv ** 1.05) + 0.0020 * ss(t_cur, 0.72, 0.94) + 0.0028 * ss(a_deg, 90, 145)
            ridge = 0.00055 * math.sin(th * 18.0) * ss(sv, 0.15, 0.60) * (1.0 - 0.6 * ss(sv, 0.80, 1.0))
            v_pt = np.array([bx[0], by[0], bz[0]])
            out = v_pt - np.array([0.0, Y_T(0.48), -0.004])
            out /= max(1e-9, np.linalg.norm(out))
            p = v_pt + out * (thick + ridge)
            verts_c.append(p)
            uvs_c.append([u0 + (u1 - u0) * (ia / nu_c), v0 + (v1 - v0) * (1.0 - sv)])
    verts_c = np.array(verts_c)
    uvs_c = np.array(uvs_c)
    quads_c = [(r * (nu_c + 1) + c, r * (nu_c + 1) + c + 1, (r + 1) * (nu_c + 1) + c + 1, (r + 1) * (nu_c + 1) + c)
               for r in range(nv_c - 1) for c in range(nu_c)]
    top_ring = verts_c[(nv_c - 1) * (nu_c + 1):]
    crown_pt = np.array([0.0, float(top_ring[:, 1].mean()) + 0.0014, float(top_ring[:, 2].mean())])
    top_idx = len(verts_c)
    verts_c = np.vstack([verts_c, crown_pt])
    uvs_c = np.vstack([uvs_c, [0.5 * (u0 + u1), v0]])
    re_c = (nv_c - 1) * (nu_c + 1)
    for c in range(nu_c):
        quads_c.append((top_idx, re_c + c, re_c + c + 1))
    objs.append(make_grid_mesh('hair_cap', verts_c, quads_c, uvs_c, h_w))

    def snap_skull(pts_az_t, lifts):
        out = []
        for (az_deg, ty), lf in zip(pts_az_t, lifts):
            th = math.radians(az_deg)
            yy = Y_T(ty)
            bx, by, bz = base_head_surface(np.array([th]), np.array([yy]))
            v = np.array([bx[0], by[0], bz[0]])
            nrm = v - np.array([0.0, Y_T(0.48), -0.004])
            nrm /= max(1e-9, np.linalg.norm(nrm))
            out.append(tuple(v + nrm * lf))
        return out

    # 2. FLUSH SLEEK FOREHEAD SWEEPS (hugging scalp cleanly with ZERO temple sky-sliver gap!)
    side_sweeps = [
        (snap_skull([(-14, 0.84), (14, 0.78), (44, 0.72), (72, 0.61), (92, 0.49), (105, 0.34)],
                    [0.0028, 0.0028, 0.0026, 0.0024, 0.0022, 0.0022]), 0.0098, 0.0048, 0.0022, 0.0016),
        (snap_skull([(-14, 0.84), (-38, 0.78), (-62, 0.70), (-80, 0.58), (-94, 0.46), (-105, 0.34)],
                    [0.0028, 0.0028, 0.0026, 0.0024, 0.0022, 0.0022]), 0.0096, 0.0046, 0.0022, 0.0016),
    ]
    for idx, (pts, w0, w1, th0, th1) in enumerate(side_sweeps):
        sub_u = u0 + (u1 - u0) * ((idx % 4) * 0.25)
        objs.append(make_ribbon_mesh(
            f'sweep_{idx}', pts, w0, w1, th0, th1,
            (sub_u, v0, sub_u + (u1 - u0) * 0.24, v1), h_w, segs=4, n_prof=8, arch=0.18
        ))

    # 3. GRACEFUL ASYMMETRICAL PHOTO 2 AIRY WISPY BANGS (curved organically along forehead — NO rigid broom sticks!)
    wisps = [
        # Viewer-left signature curved soft sweep framing upper-left forehead (Photo 2!)
        (snap_skull([(-14, 0.75), (-32, 0.71), (-50, 0.64), (-64, 0.55)],
                    [0.0014, 0.0012, 0.0010, 0.0008]), 0.0022, 0.00040, 0.00070, 0.00024),
        (snap_skull([(-18, 0.74), (-34, 0.68), (-46, 0.62)],
                    [0.0012, 0.0010, 0.0008]), 0.0011, 0.00030, 0.00048, 0.00020),
        # Viewer-right signature delicate curved airy strand drifting toward right temple/brow (Photo 2!)
        (snap_skull([(14, 0.75), (30, 0.68), (44, 0.60), (54, 0.51)],
                    [0.0014, 0.0011, 0.0009, 0.0007]), 0.0014, 0.00032, 0.00054, 0.00022),
        (snap_skull([(26, 0.74), (44, 0.66), (58, 0.57)],
                    [0.0013, 0.0010, 0.0008]), 0.0016, 0.00036, 0.00056, 0.00022),
        # Tiny whisper-soft center baby-hair wisp near part (Photo 1 & Photo 2!)
        (snap_skull([(-6, 0.74), (4, 0.69), (14, 0.65)],
                    [0.0011, 0.0009, 0.0007]), 0.0009, 0.00026, 0.00042, 0.00018),
    ]
    for idx, (pts, w0, w1, th0, th1) in enumerate(wisps):
        sub_u = u0 + (u1 - u0) * ((idx % 4) * 0.25)
        objs.append(make_ribbon_mesh(
            f'wisp_{idx}', pts, w0, w1, th0, th1,
            (sub_u, v0, sub_u + (u1 - u0) * 0.24, v1), h_w, segs=4, n_prof=6, arch=0.12
        ))

    # 4. SEAMLESS STEP-FREE SILKY BACK-HAIR SHELL (drapes smoothly down behind ears & nape -> ZERO neck sky gap!)
    nu_b, nv_b = 56, 24
    az_b = np.linspace(math.radians(92.0), math.radians(268.0), nu_b)
    sv_b = np.linspace(0.0, 1.0, nv_b)
    verts_b, uvs_b = [], []
    for iv, sv in enumerate(sv_b):
        for ia, az in enumerate(az_b):
            edge_m = ss(min(ia, nu_b - 1 - ia) / 7.0, 0.0, 1.0)
            y_top = Y_T(0.86 - 0.16 * (1.0 - edge_m))
            y_bot = 0.258 + 0.012 * (1.0 - edge_m) + 0.0020 * math.sin(az * 7.0)
            yy = y_top + (y_bot - y_top) * sv
            if yy >= Y_T(0.18):
                bx, by, bz = base_head_surface(np.array([az]), np.array([yy]))
                rx, rz = float(bx[0]), float(bz[0])
            else:
                bx, by, bz = base_head_surface(np.array([az]), np.array([Y_T(0.18)]))
                drop = (Y_T(0.18) - yy) / (Y_T(0.18) - 0.256)
                # Curve gently inward toward neck/collar so ZERO empty sky gap peeks behind the neck in profile!
                rx = float(bx[0]) * (1.00 - 0.14 * drop + 0.03 * (drop ** 2))
                rz = float(bz[0]) * (1.00 - 0.08 * drop) + 0.0022 * drop * (1.0 - edge_m * 0.4)
            flute = (0.00085 * math.sin(az * 16.0) + 0.00045 * math.sin(az * 27.0 + sv * 2.0)) * ss(sv, 0.18, 0.55) * edge_m
            lift = (0.0012 + 0.0070 * ss(sv, 0.0, 0.42) - 0.0026 * ss(sv, 0.78, 1.0)) * (0.35 + 0.65 * edge_m) + flute
            r_xz = max(1e-6, math.hypot(rx, rz + 0.004))
            ox, oz = rx / r_xz, (rz + 0.004) / r_xz
            px_h = rx + ox * lift
            pz_h = min(rz + oz * lift, -0.0030) if (1.0 - edge_m) > 0.12 else (rz + oz * lift)
            verts_b.append([px_h, yy, pz_h])
            uvs_b.append([u0 + (u1 - u0) * (ia / (nu_b - 1)), v0 + (v1 - v0) * sv])
    verts_b = np.array(verts_b)
    uvs_b = np.array(uvs_b)
    verts_in = verts_b.copy()
    for i in range(len(verts_in)):
        iv = i // nu_b
        ia = i % nu_b
        edge_m = ss(min(ia, nu_b - 1 - ia) / 6.0, 0.0, 1.0)
        sv = sv_b[iv]
        t_in = 0.0062 * ss(sv, 0.10, 0.40) * (1.0 - 0.55 * ss(sv, 0.85, 1.0)) * (0.35 + 0.65 * edge_m)
        rx, rz = verts_in[i, 0], verts_in[i, 2] + 0.004
        r_xz = max(1e-6, math.hypot(rx, rz))
        verts_in[i, 0] -= (rx / r_xz) * t_in
        verts_in[i, 2] -= (rz / r_xz) * t_in
    N_out = len(verts_b)
    verts_all = np.vstack([verts_b, verts_in])
    uvs_all = np.vstack([uvs_b, uvs_b])
    quads_b = []
    for r in range(nv_b - 1):
        for c in range(nu_b - 1):
            a = r * nu_b + c
            quads_b.append((a, a + nu_b, a + nu_b + 1, a + 1))
            b = N_out + a
            quads_b.append((b, b + 1, b + nu_b + 1, b + nu_b))
    rb = (nv_b - 1) * nu_b
    for c in range(nu_b - 1):
        quads_b.append((rb + c, N_out + rb + c, N_out + rb + c + 1, rb + c + 1))
    for r in range(nv_b - 1):
        a0 = r * nu_b
        quads_b.append((a0, N_out + a0, N_out + a0 + nu_b, a0 + nu_b))
        a1 = r * nu_b + (nu_b - 1)
        quads_b.append((a1, a1 + nu_b, N_out + a1 + nu_b, N_out + a1))
    objs.append(make_grid_mesh('hair_back_shell', verts_all, quads_b, uvs_all, h_w))

    # 5. PLUSH SCULPTED SPIRAL TWIN BUNS + CRISP FLAT SATIN PINK RIBBON BOWS
    for s in (-1, 1):
        bc = np.array([s * 0.044, 0.398, -0.011])
        ax = np.array([s * 0.56, 0.82, -0.06]); ax /= np.linalg.norm(ax)
        u_ax = np.cross(ax, [0, 0, 1.0]); u_ax /= np.linalg.norm(u_ax)
        w_ax = np.cross(ax, u_ax)

        nu_u, nv_u = 32, 18
        ang_u = np.linspace(0, 2 * math.pi, nu_u, endpoint=False)
        ph_u = np.linspace(-0.46 * math.pi, 0.48 * math.pi, nv_u)
        verts_u, uvs_u = [], []
        for iv, ph in enumerate(ph_u):
            elev = math.sin(ph) * 0.0195
            r_base = math.cos(ph) * 0.0230 * (1.0 - 0.08 * math.sin(ph))
            for ia, a in enumerate(ang_u):
                swirl = 0.0014 * math.sin(3.0 * a + ph * 6.5) * math.cos(ph)
                micro = 0.0005 * math.sin(11.0 * a + ph * 10.0) * math.cos(ph)
                rr = max(0.0012, r_base + swirl + micro)
                pt = bc + ax * (elev + 0.0055) + (u_ax * math.cos(a) + w_ax * math.sin(a)) * rr
                verts_u.append(pt)
                uvs_u.append([u0 + (u1 - u0) * (ia / nu_u), v0 + (v1 - v0) * (iv / (nv_u - 1))])
        verts_u = np.array(verts_u)
        uvs_u = np.array(uvs_u)
        quads_u = []
        for r in range(nv_u - 1):
            r0, r1 = r * nu_u, (r + 1) * nu_u
            for c in range(nu_u):
                cn = (c + 1) % nu_u
                quads_u.append((r0 + c, r0 + cn, r1 + cn, r1 + c))
        bi_u, ti_u = len(verts_u), len(verts_u) + 1
        verts_u = np.vstack([verts_u, bc + ax * (-0.0145 + 0.0055), bc + ax * (0.0200 + 0.0055)])
        uvs_u = np.vstack([uvs_u, [u0 + 0.25 * (u1 - u0), v0], [u0 + 0.25 * (u1 - u0), v1]])
        re_u = (nv_u - 1) * nu_u
        for c in range(nu_u):
            cn = (c + 1) % nu_u
            quads_u.append((bi_u, cn, c))
            quads_u.append((ti_u, re_u + c, re_u + cn))
        objs.append(make_grid_mesh(f'bun_{s}', verts_u, quads_u, uvs_u, h_w))

        # Delicate flat satin fabric pink ribbon bow
        bow_ctr = bc + np.array([s * -0.003, -0.007, 0.0225])
        R_bow = rotm((8, s * 24, s * -16))
        bow_uv = (0.76, 0.27, 0.96, 0.39)
        for ls in (-1, 1):
            nu_l, nv_l = 16, 8
            ts_l = np.linspace(0.0, 1.0, nu_l)
            vs_l = np.linspace(-1.0, 1.0, nv_l)
            verts_l, uvs_l = [], []
            for t_u in ts_l:
                ang_l = t_u * math.pi
                s_lobe = math.sin(ang_l)
                lx = ls * (0.0020 + 0.0155 * (s_lobe ** 0.85))
                lz = 0.0025 + 0.0052 * math.sin(ang_l * 2.0) * 0.5 + 0.0022 * s_lobe
                half_h = 0.0024 + 0.0068 * (s_lobe ** 0.80)
                for v_w in vs_l:
                    ly = v_w * half_h
                    fold_z = -0.0012 * (1.0 - v_w ** 2) * (1.0 - s_lobe * 0.5)
                    p = bow_ctr + R_bow @ np.array([lx, ly, lz + fold_z])
                    verts_l.append(p)
                    uvs_l.append([bow_uv[0] + (bow_uv[2] - bow_uv[0]) * t_u,
                                  bow_uv[1] + (bow_uv[3] - bow_uv[1]) * (0.5 + 0.45 * v_w)])
            verts_l = np.array(verts_l)
            uvs_l = np.array(uvs_l)
            n_dir = R_bow @ np.array([0.0, 0.0, -0.0016])
            verts_bk = verts_l + n_dir[None, :]
            n_f = len(verts_l)
            v_comb = np.vstack([verts_l, verts_bk])
            u_comb = np.vstack([uvs_l, uvs_l])
            q_bow = []
            for r in range(nu_l - 1):
                for c in range(nv_l - 1):
                    a = r * nv_l + c
                    if ls > 0:
                        q_bow.append((a, a + nv_l, a + nv_l + 1, a + 1))
                        q_bow.append((n_f + a, n_f + a + 1, n_f + a + nv_l + 1, n_f + a + nv_l))
                    else:
                        q_bow.append((a, a + 1, a + nv_l + 1, a + nv_l))
                        q_bow.append((n_f + a, n_f + a + nv_l, n_f + a + nv_l + 1, n_f + a + 1))
            for r in range(nu_l - 1):
                for edge_c, flip in ((0, ls < 0), (nv_l - 1, ls > 0)):
                    a = r * nv_l + edge_c
                    if flip:
                        q_bow.append((a, a + nv_l, n_f + a + nv_l, n_f + a))
                    else:
                        q_bow.append((a, n_f + a, n_f + a + nv_l, a + nv_l))
            objs.append(make_grid_mesh(f'bow_loop_{s}_{ls}', v_comb, q_bow, u_comb, h_w))

            tail_pts = [
                tuple(bow_ctr + R_bow @ np.array([ls * 0.0020, -0.0025, 0.0020])),
                tuple(bow_ctr + R_bow @ np.array([ls * 0.0085, -0.0110, 0.0025])),
                tuple(bow_ctr + R_bow @ np.array([ls * 0.0125, -0.0185, 0.0010])),
            ]
            objs.append(make_ribbon_mesh(
                f'bow_tail_{s}_{ls}', tail_pts, 0.0024, 0.0044, 0.0010, 0.0009,
                bow_uv, h_w, segs=2, n_prof=6, arch=0.1, up_hint=(0, 0, 1)
            ))

        knot_prof = [(y, math.sqrt(max(1e-8, 0.0038 ** 2 - (y * 0.85) ** 2))) for y in np.linspace(-0.0042, 0.0042, 7)]
        objs.append(make_lathe_mesh(
            f'bow_knot_{s}', knot_prof, 12, bow_uv, h_w, x_scale=0.88, z_scale=0.72,
            fold_fn=lambda a, y: 0.0004 * np.cos(a * 2),
            center=tuple(bow_ctr + R_bow @ np.array([0, 0, 0.0034]))
        ))
    return objs

def build_body_and_dress():
    """Graceful non-chibi child body & Cốm's iconic pink polka-dot pinafore dress."""
    objs = []
    UV_SKIRT  = (0.02, 0.02, 0.44, 0.30)
    UV_WHITE  = (0.02, 0.32, 0.24, 0.40)
    UV_BIB    = (0.26, 0.31, 0.46, 0.40)
    UV_SKIN_B = (0.48, 0.02, 0.72, 0.24)
    UV_SOCK   = (0.48, 0.26, 0.72, 0.40)
    UV_ROSE   = (0.74, 0.26, 0.98, 0.40)
    UV_SHOE   = (0.74, 0.02, 0.98, 0.24)

    def leg_w(P):
        t = ss(-P[:, 1], -0.208, -0.125) * 0.55
        r = ss(P[:, 0], -0.024, 0.024)
        return {'spine': 1.0 - t, 'legA': t * r, 'legB': t * (1.0 - r)}

    sk_y = np.linspace(0.120, 0.216, 18)
    sk_r = np.interp(sk_y, [0.120, 0.132, 0.150, 0.174, 0.196, 0.208, 0.216],
                           [0.077, 0.075, 0.068, 0.056, 0.044, 0.039, 0.038])
    objs.append(make_lathe_mesh(
        'skirt', list(zip(sk_y, sk_r)), 56, UV_SKIRT, leg_w, x_scale=1.0, z_scale=0.88,
        fold_fn=lambda a, y: (
            np.clip((0.208 - y) / 0.088, 0, 1) ** 1.15
            * (0.0056 * np.sin(a * 12) + 0.0026 * np.sin(a * 5 + 0.7) + 0.0018 * np.cos(a * 3 - 0.4))
        ),
        z_shift_fn=lambda y: -0.0032 * np.clip((0.206 - y) / 0.086, 0, 1) ** 1.4,
        cap_bot=True, cap_top=True
    ))

    lace_pts = [(math.sin(a) * (0.0755 + 0.0046 * math.sin(a * 12) + 0.0020 * math.sin(a * 5 + 0.7)),
                 0.1195 + 0.0016 * abs(math.sin(a * 21)),
                 math.cos(a) * (0.0755 + 0.0046 * math.sin(a * 12) + 0.0020 * math.sin(a * 5 + 0.7)) * 0.88 - 0.0030)
                for a in np.linspace(0, 2 * math.pi, 57)]
    objs.append(make_ribbon_mesh('lace', lace_pts, 0.0036, 0.0036, 0.0030, 0.0030, UV_WHITE, leg_w, segs=1, n_prof=6, cap_ends=False))

    bl_prof = [(0.206, 0.0355), (0.218, 0.0380), (0.234, 0.0435), (0.248, 0.0442), (0.260, 0.0365), (0.268, 0.0255), (0.273, 0.0165)]
    objs.append(make_lathe_mesh(
        'blouse', bl_prof, 30, UV_WHITE, lambda P: {'spine': np.ones(len(P))},
        x_scale=1.02, z_scale=0.76,
        fold_fn=lambda a, y: 0.0018 * np.cos(a * 2) * ss(y, 0.220, 0.258) + 0.0012 * np.sin(a * 6) * ss(0.240 - y, 0.0, 0.030),
        z_shift_fn=lambda y: 0.0022 * math.sin((y - 0.206) / 0.067 * math.pi)
    ))

    nu_b, nv_b = 14, 10
    us_b, vs_b = np.linspace(-1.0, 1.0, nu_b), np.linspace(0.0, 1.0, nv_b)
    verts_b, uvs_b = [], []
    for vv in vs_b:
        yy = 0.214 + vv * 0.044
        hw_b = 0.0235 - vv * 0.0028
        for uu in us_b:
            xx = uu * hw_b
            zz = 0.0365 * math.sqrt(max(0.18, 1.0 - (xx / 0.046) ** 2)) + 0.0018
            verts_b.append([xx, yy, zz])
            uvs_b.append([UV_BIB[0] + (UV_BIB[2] - UV_BIB[0]) * (0.5 + 0.48 * uu), UV_BIB[1] + (UV_BIB[3] - UV_BIB[1]) * vv])
    q_b = [(r * nu_b + c, r * nu_b + c + 1, (r + 1) * nu_b + c + 1, (r + 1) * nu_b + c) for r in range(nv_b - 1) for c in range(nu_b - 1)]
    objs.append(make_grid_mesh('bib', np.array(verts_b), q_b, np.array(uvs_b), lambda P: {'spine': np.ones(len(P))}))

    for s in (-1, 1):
        st_pts = [(s * 0.0195, 0.256, 0.0315), (s * 0.0238, 0.270, 0.0060), (s * 0.0232, 0.260, -0.0255), (s * 0.0195, 0.212, -0.0345)]
        objs.append(make_ribbon_mesh(f'strap_{s}', st_pts, 0.0052, 0.0052, 0.0026, 0.0026, UV_ROSE, lambda P: {'spine': np.ones(len(P))}, segs=4, n_prof=6))

    col_ring = [(math.sin(a) * 0.0215, 0.269, math.cos(a) * 0.0205 - 0.002) for a in np.linspace(0, 2 * math.pi, 25)]
    objs.append(make_ribbon_mesh('collar_ring', col_ring, 0.0046, 0.0046, 0.0042, 0.0042, UV_WHITE, lambda P: {'spine': np.ones(len(P))}, segs=1, n_prof=6, cap_ends=False))
    for s in (-1, 1):
        flap_pts = [(s * 0.003, 0.268, 0.020), (s * 0.016, 0.265, 0.026), (s * 0.026, 0.269, 0.012)]
        objs.append(make_ribbon_mesh(f'collar_flap_{s}', flap_pts, 0.0068, 0.0046, 0.0028, 0.0024, UV_WHITE, lambda P: {'spine': np.ones(len(P))}, segs=3, n_prof=6, up_hint=(0, 1, 0.4)))

    sash_prof = [(0.202, 0.0410), (0.208, 0.0424), (0.214, 0.0405)]
    objs.append(make_lathe_mesh('sash', sash_prof, 32, UV_ROSE, lambda P: {'spine': np.ones(len(P))}, x_scale=1.0, z_scale=0.88,
                                fold_fn=lambda a, y: 0.0010 * np.cos(a * 4)))
    for ls in (-1, 1):
        bl_pts = [(ls * (0.019 * (1 - math.cos(t)) * 0.5 + 0.003), 0.208 + 0.012 * math.sin(t), -0.039 - 0.006 * math.sin(t * 0.5)) for t in np.linspace(0, 2 * math.pi, 13)]
        objs.append(make_ribbon_mesh(f'sash_bow_{ls}', bl_pts, 0.0068, 0.0068, 0.0032, 0.0032, UV_ROSE, lambda P: {'spine': np.ones(len(P))}, segs=2, n_prof=6, up_hint=(0, 0, -1)))
        tail_pts = [(ls * 0.005, 0.204, -0.040), (ls * 0.014, 0.186, -0.046), (ls * 0.018, 0.172, -0.050)]
        objs.append(make_ribbon_mesh(f'sash_tail_{ls}', tail_pts, 0.0052, 0.0062, 0.0022, 0.0020, UV_ROSE, lambda P: {'spine': np.ones(len(P))}, segs=2, n_prof=6, up_hint=(0, 0, -1)))

    for s, bone in ((1, 'armA'), (-1, 'armB')):
        aw = lambda P, bone=bone: {bone: np.ones(len(P))}
        sl_c = (s * 0.050, 0.246, -0.001)
        sl_prof = [(y, math.sqrt(max(1e-8, 0.020 ** 2 - y ** 2))) for y in np.linspace(-0.019, 0.019, 11)]
        objs.append(make_lathe_mesh(f'sleeve_{s}', sl_prof, 22, UV_WHITE, aw, fold_fn=lambda a, y: 0.0014 * np.sin(a * 11), center=sl_c))
        arm_pts = [(s * 0.045, 0.252, 0.000), (s * 0.062, 0.214, 0.006), (s * 0.070, 0.176, 0.015), (s * 0.072, 0.163, 0.019)]
        objs.append(make_ribbon_mesh(f'arm_{s}', arm_pts, 0.0110, 0.0094, 0.0108, 0.0090, UV_SKIN_B, aw, segs=4, n_prof=10, arch=0.0))
        hd = np.array([s * 0.072, 0.161, 0.020])
        hd_prof = [(y, math.sqrt(max(1e-8, 0.0115 ** 2 - (y * 0.88) ** 2))) for y in np.linspace(-0.0125, 0.0125, 9)]
        objs.append(make_lathe_mesh(f'hand_{s}', hd_prof, 12, UV_SKIN_B, aw, x_scale=0.86, z_scale=0.92,
                                    fold_fn=lambda a, y: 0.0008 * np.cos(a * 2), center=tuple(hd)))
        th_pts = [tuple(hd + np.array([-s * 0.004, 0.003, 0.007])), tuple(hd + np.array([-s * 0.008, -0.004, 0.015]))]
        objs.append(make_ribbon_mesh(f'thumb_{s}', th_pts, 0.0040, 0.0034, 0.0038, 0.0032, UV_SKIN_B, aw, segs=2, n_prof=6, arch=0.0))

    for s, bone in ((1, 'legA'), (-1, 'legB')):
        x = s * 0.022
        lw = lambda P, bone=bone: {bone: np.ones(len(P))}
        leg_prof = [(0.044, 0.0102), (0.064, 0.0114), (0.088, 0.0132), (0.108, 0.0118), (0.128, 0.0130), (0.154, 0.0145)]
        objs.append(make_lathe_mesh(
            f'leg_{s}', leg_prof, 18, UV_SKIN_B, lw, x_scale=0.95, z_scale=1.04,
            z_shift_fn=lambda y: -0.0024 * math.exp(-((y - 0.086) / 0.022) ** 2) + 0.0018 * math.exp(-((y - 0.112) / 0.016) ** 2),
            fold_fn=lambda a, y: 0.0008 * np.cos(a) * math.exp(-((y - 0.086) / 0.020) ** 2),
            center=(x, 0, 0)
        ))
        sock_prof = [(0.020, 0.0114), (0.036, 0.0116), (0.052, 0.0124), (0.056, 0.0140), (0.060, 0.0136), (0.062, 0.0112)]
        objs.append(make_lathe_mesh(f'sock_{s}', sock_prof, 18, UV_SOCK, lw,
                                    fold_fn=lambda a, y: 0.0006 * np.sin(a * 6) * ss(y, 0.050, 0.060),
                                    center=(x, 0, 0.0008)))
        shoe_prof = [(0.0002, 0.0155), (0.0038, 0.0176), (0.0052, 0.0168), (0.0120, 0.0168), (0.0195, 0.0148), (0.0245, 0.0118)]
        objs.append(make_lathe_mesh(
            f'shoe_{s}', shoe_prof, 22, UV_SHOE, lw, x_scale=0.96, z_scale=1.48,
            fold_fn=lambda a, y: 0.0018 * np.maximum(0.0, np.cos(a)) * ss(0.018 - y, 0.0, 0.012),
            center=(x, 0, 0.0072)
        ))
        str_pts = [(x - 0.0155, 0.016, 0.008), (x, 0.024, 0.010), (x + 0.0155, 0.016, 0.008)]
        objs.append(make_ribbon_mesh(f'mstrap_{s}', str_pts, 0.0028, 0.0028, 0.0022, 0.0022, UV_ROSE, lw, segs=3, n_prof=6, up_hint=(0, 1, 0.2)))

    return objs

# ═══════════════════════════════════════════════════════════════════════════════
# 5. HIGH-RESOLUTION 2048x2048 PORTRAIT TEXTURE ATLAS GENERATOR (Photo 2 Calibrated!)
# ═══════════════════════════════════════════════════════════════════════════════
def paint_portrait_atlas(size=2048):
    img = np.zeros((size, size, 3), dtype=np.float32)
    img[:, :] = hexrgb(SKIN_BASE)

    def region_grid(rect):
        u0, v0, u1, v1 = rect
        x0, x1 = max(0, int(math.floor(u0 * size)) - 6), min(size, int(math.ceil(u1 * size)) + 6)
        y0, y1 = max(0, int(math.floor(v0 * size)) - 6), min(size, int(math.ceil(v1 * size)) + 6)
        xs = (np.arange(x0, x1) + 0.5) / size
        ys = (np.arange(y0, y1) + 0.5) / size
        UU, VV = np.meshgrid(xs, ys, indexing='xy')
        un = (UU - u0) / (u1 - u0)
        vn = (VV - v0) / (v1 - v0)
        return x0, x1, y0, y1, un, vn

    # ── A. FACE, EARS & NECK (1147 x 1147 px!) ──
    x0, x1, y0, y1, un, vn = region_grid(UV_FACE)
    H_r, W_r = un.shape
    s_u = np.clip((un - 0.5) * 2.0, -1.0, 1.0)
    th = math.pi * np.sign(s_u) * (np.abs(s_u) ** (1.0 / 0.78))
    th_f = th.ravel()
    yy = 0.254 + np.clip(vn, 0.0, 1.0) * (0.405 - 0.254)
    bx, by, bz = base_head_surface(th_f, yy.ravel())
    dx, dy, dz, ao = sculpt_face_displacement(bx, by, bz)
    px, py, pz = bx + dx, by + dy, bz + dz
    ax = np.abs(px)
    fr = ss(pz, 0.004, 0.020)

    c = np.tile(hexrgb(SKIN_BASE), (len(px), 1))
    # Healthy rosy Vietnamese child cheek warmth + rosy ear tint (strictly on ear, never muddying 3/4 outer cheek!)
    for s in (-1, 1):
        bl = np.exp(-(((px - s * W_FACE * 0.48) / (W_FACE * 0.28)) ** 2 + ((py - Y_T(0.306)) / (H_SKULL * 0.115)) ** 2)) * 0.34 * fr
        c = over(c, '#ee9b96', bl)
        ear_m = ss(ax, W_FACE * 0.96, W_FACE * 1.03) * np.exp(-((py - Y_T(0.392)) / 0.016) ** 2)
        c = over(c, '#e09688', ear_m * 0.28)
    c = over(c, '#ea9d8e', np.exp(-((px / 0.0074) ** 2 + ((py - NY) / 0.0056) ** 2)) * 0.28 * fr)

    # Warm anatomical AO (eyelid folds, nose bridge sides, alar creases, underside W-contour, chin/neck!)
    am_skin = np.array([0.81, 0.62, 0.57])
    neck_sh = ss(-(py - Y_T(0.018)), -0.008, 0.010) * 0.38
    side_sh = ss(np.abs(th_f), math.radians(66), math.radians(114)) * 0.15
    nose_side = np.exp(-(((ax - 0.0068) / 0.0036) ** 2 + ((py - Y_T(0.355)) / 0.0105) ** 2)) * 0.14 * fr
    phi_d = np.degrees(np.abs(th_f))
    L_hl = PchipInterpolator([0, 22, 42, 62, 80, 96, 122, 150, 181], [T_HL, T_HL - 0.006, T_HL - 0.024, 0.640, 0.495, 0.375, 0.150, 0.075, 0.060])
    hl_y = Y_T(L_hl(phi_d))
    bang_sh = ss(py, hl_y - 0.010, hl_y + 0.003) * 0.18 * fr
    tot_ao = np.clip(ao * 0.86 + neck_sh + side_sh + bang_sh + nose_side, 0.0, 0.88)[:, None]
    c = c * (1.0 - tot_ao * (1.0 - am_skin))

    # Recessed eye socket bed + soft natural double eyelid (CLEAN lower lid — ZERO harsh black lower eyeliner!)
    for s in (-1, 1):
        d_eye = eye_sdf_2d(px, py, s)
        c = over(c, SKIN_SOCKET, soft(d_eye, 0.0005) * fr * 0.88)
        x0_e = s * CX_EYE
        u_e = (px - x0_e) / EYE_HW * s
        dy_e = py - EY - 0.00042 * u_e
        top_c = eye_top_y(u_e)
        cr_y = top_c + 0.00180 * (0.86 + 0.22 * np.exp(-(u_e / 0.65) ** 2))
        c = over(c, '#a8786a', np.exp(-((dy_e - cr_y) / 0.00042) ** 2) * ss(0.98 - np.abs(u_e), -0.05, 0.18) * 0.34 * fr)
        c = over(c, '#322220', np.exp(-((dy_e - (top_c + 0.00012)) / 0.00034) ** 2) * ss(1.02 - np.abs(u_e), -0.04, 0.16) * 0.42 * fr)
        bot_c = eye_bot_y(u_e)
        c = over(c, '#f8dccb', np.exp(-((dy_e - (bot_c - 0.0015)) / 0.00095) ** 2) * ss(0.88 - np.abs(u_e), -0.05, 0.22) * 0.24 * fr)

    # EXACT PHOTO 2 STRAIGHT, SOFT, FULLER, CLOSE-SET CHILD EYEBROWS
    brow_fade = ss(ax, 0.0092, 0.0145) * 0.48 + 0.52
    for s in (-1, 1):
        bp = [
            (s * 0.0102, Y_T(0.520)),
            (s * 0.0178, Y_T(0.528)),
            (s * 0.0258, Y_T(0.531)),
            (s * 0.0322, Y_T(0.519)),
        ]
        d_br_soft = seg2(px, py, bp, 0.00245, 0.00125)
        c = over(c, '#765b52', soft(d_br_soft, 0.00140) * 0.40 * brow_fade * fr)
        d_br_core = seg2(px, py, bp, 0.00168, 0.00078)
        fine_hair = 0.92 + 0.08 * np.sin((px * s * 9200.0 - py * 5600.0) + nz3(np.stack([px * 650, py * 650, pz * 120], 1), 1.0, 17, 2) * 1.6)
        c = over(c, '#302524', soft(d_br_core, 0.00088) * 0.78 * fine_hair * brow_fade * fr)

    # Cute soft underside nostril crescents
    for s in (-1, 1):
        g_nost = np.exp(-(((px - s * 0.0052) / 0.0020) ** 2 + ((py - (NY - 0.0040)) / 0.00090) ** 2)) * fr
        c = over(c, '#9a6458', g_nost * 0.44)

    # NATURAL SOFT ROSY CHILD LIPS & JOYFUL OPEN SMILE CAVITY
    d_out, d_in, U_out, U_in, D_in, D_out = mouth_sdfs(px, py)
    m_lip = soft(d_out, 0.00130) * fr
    m_cav = soft(d_in, 0.00038) * fr
    t_low = ss(0.5 * (U_in + D_in) - py, -0.0006, 0.0006)
    lip_c = mix(LIP_UPPER, LIP_LOWER, t_low)
    u_m = px / MOUTH_W
    corner_fade = ss(1.06 - np.abs(u_m), 0.0, 0.26)
    m_lip = m_lip * (0.42 + 0.58 * corner_fade)
    l_mid = 0.5 * (D_in + D_out)
    l_hw = np.maximum(0.0010, 0.5 * (D_in - D_out))
    lip_c = mix(lip_c, LIP_SHEEN, np.exp(-((u_m / 0.44) ** 2 + ((py - (l_mid - l_hw * 0.08)) / (l_hw * 0.48)) ** 2)) * 0.40)
    c = c * (1.0 - m_lip[:, None]) + lip_c * m_lip[:, None]
    c = over(c, MOUTH_CAV, m_cav * 0.98)

    hi = (
        np.exp(-(((ax - W_FACE * 0.46) / (W_FACE * 0.24)) ** 2 + ((py - Y_T(0.340)) / 0.0082) ** 2)) * 0.14
        + np.exp(-(((px + 0.0004) / 0.0038) ** 2 + ((py - (NY + 0.0008)) / 0.0030) ** 2)) * 0.30
        + np.exp(-((px / 0.0068) ** 2 + ((py - Y_T(0.038)) / 0.0036) ** 2)) * 0.10
    )
    c = over(c, '#fff6eb', np.clip(hi, 0, 1) * (1.0 - tot_ao[:, 0] * 0.7) * fr)

    # Clean smooth organic hairline feathering tucked seamlessly beneath hair_cap
    hl_jitter = 0.0012 * np.sin(th_f * 36.0) + 0.0006 * np.sin(th_f * 83.0 + 1.2)
    c = over(c, HAIR_BASE, ss(py, hl_y + 0.002 + hl_jitter, hl_y + 0.011 + hl_jitter) * 0.94)
    img[y0:y1, x0:x1] = c.reshape(H_r, W_r, 3)

    # ── B. HIGH-RES GLOSSY EYEBALLS (SPARKLING DEEP OBSIDIAN-BLACK PHOTO 2 IRISES!) ──
    x0, x1, y0, y1, un, vn = region_grid(UV_EYE)
    He, We = un.shape
    ul = ((un - 0.5) / 0.42).ravel() * 1.24
    vl = ((vn - 0.5) / 0.42).ravel() * 1.46

    ce = np.tile(hexrgb('#f1ebe5'), (len(ul), 1))
    ce = mix(ce, '#b6aeb6', ss(vl, 0.24, 1.05) * 0.62)
    ce = mix(ce, '#dac7c2', ss(np.abs(ul), 0.74, 1.16) * 0.42)
    ce = over(ce, '#de9b93', np.exp(-(((ul + 0.96) / 0.22) ** 2 + ((vl + 0.06) / 0.40) ** 2)) * 0.50)

    ir_x = 0.625
    ir_y = ir_x * (EYE_HW / EYE_HH) * 0.96
    qx = ul / ir_x
    qy = (vl - 0.05) / ir_y
    r = np.hypot(qx, qy)
    ang_i = np.arctan2(qy, qx)
    fib = 0.5 + 0.5 * np.sin(ang_i * 42.0 + np.sin(ang_i * 13.0) * 1.4)
    ki = mix('#22120e', '#100909', ss(qy, -0.75, 0.05))
    ki = mix(ki, '#070506', ss(qy, 0.02, 0.60))
    glow_m = np.exp(-((qx / 0.68) ** 2 + ((qy + 0.40) / 0.38) ** 2)) * (0.68 + 0.32 * fib)
    ki = over(ki, '#3c2116', glow_m * 0.44)
    ki = over(ki, '#030203', soft(r - 0.52, 0.06) * 0.96)
    ki = over(ki, '#060405', ss(r, 0.76, 0.98) * 0.92)
    ki = mix(ki, '#040203', ss(vl, 0.42, 1.02) * 0.52)

    m_ir = soft(r - 1.0, 0.042)
    ce = ce * (1.0 - m_ir[:, None]) + ki * m_ir[:, None]

    # Crisp luminous Photo 2 eye sparkle catchlights (shines warmly even at full-body view!)
    gl1 = soft(np.hypot((qx + 0.26) / 0.22, (qy - 0.24) / 0.19) - 1.0, 0.10)
    gl2 = soft(np.hypot((qx - 0.33) / 0.095, (qy + 0.29) / 0.085) - 1.0, 0.10)
    ce = over(ce, '#ffffff', gl1 * 0.98)
    ce = over(ce, '#ffffff', gl2 * 0.78)

    lash_m = ((un < 0.24) & (vn < 0.24)).ravel()
    ce[lash_m] = hexrgb('#150f12')
    img[y0:y1, x0:x1] = ce.reshape(He, We, 3)

    # ── C. WARM NATURAL CHILD TEETH ARCH & TONGUE (NOT blinding chalk veneers!) ──
    x0, x1, y0, y1, un, vn = region_grid(UV_TEETH)
    Ht, Wt = un.shape
    uu, vv = un.ravel(), vn.ravel()
    ct = np.tile(hexrgb(TONGUE_COL), (len(uu), 1))
    ct = mix(ct, '#882e40', ss(vv, 0.25, 0.48) * 0.62)
    is_t = vv >= 0.49
    vt = np.clip((vv - 0.50) / 0.48, 0.0, 1.0)
    u_arch = (uu - 0.5) / 0.48
    t_col = np.tile(hexrgb(TEETH_COL), (len(uu), 1))
    # Cute natural vertical child tooth-division shading (soft warm taupe, clear yet gentle!)
    seam_u = np.array([-0.74, -0.50, -0.27, 0.0, 0.27, 0.50, 0.74])
    d_seam = np.min(np.abs(u_arch[:, None] - seam_u[None, :]), axis=1)
    seam_sh = np.exp(-((d_seam / 0.025) ** 2)) * (0.38 + 0.16 * (1.0 - vt))
    t_col = mix(t_col, '#b89f98', seam_sh)
    # Realistic upper-lip cast shadow + warm mouth-corner depth fade!
    t_col = mix(t_col, '#ae8f89', ss(vt, 0.48, 0.96) * 0.58)
    t_col = mix(t_col, '#7d444e', ss(np.abs(u_arch), 0.52, 0.96) * 0.78)
    t_col = mix(t_col, GUM_COL, ss(vt, 0.82, 0.98) * 0.46)
    ct[is_t] = t_col[is_t]
    img[y0:y1, x0:x1] = ct.reshape(Ht, Wt, 3)

    # ── D. SILKY NATURAL BLACK HAIR STRANDS ──
    x0, x1, y0, y1, un, vn = region_grid(UV_HAIR)
    Hh, Wh = un.shape
    uu, vv = un.ravel(), vn.ravel()
    s1 = np.sin(uu * 260.0 + np.sin(vv * 9.0) * 1.1)
    s2 = np.sin(uu * 620.0 + 1.7)
    s3 = np.sin(uu * 78.0)
    ch = np.tile(hexrgb(HAIR_BASE), (len(uu), 1))
    ch = mix(ch, HAIR_DARK, ss(s1 * 0.55 + s2 * 0.30 + s3 * 0.25, -0.1, 0.9) * 0.65)
    ch = mix(ch, HAIR_DARK, (ss(0.14 - vv, 0.0, 0.14) + ss(vv - 0.82, 0.0, 0.18)) * 0.45)
    sheen = np.exp(-((vv - 0.35) / 0.14) ** 2) * (0.55 + 0.45 * ss(s1 + s2 * 0.5, -0.3, 0.7))
    ch = mix(ch, HAIR_SHEEN, sheen * 0.46)
    img[y0:y1, x0:x1] = ch.reshape(Hh, Wh, 3)

    # ── E. ICONIC CỐM BODY & PINK POLKA-DOT PINAFORE DRESS ──
    x0, x1, y0, y1, un, vn = region_grid((0.02, 0.02, 0.44, 0.30))
    Hs, Ws = un.shape
    uu, vv = un.ravel(), vn.ravel()
    cs = mix(PINK, PINK2, ss(np.sin(uu * 2 * math.pi * 12), 0.1, 1.0) * 0.45)
    cs = mix(cs, ROSE, ss(-np.sin(uu * 2 * math.pi * 12), 0.55, 1.0) * 0.26)
    du_p = ((uu * 26.0 + 0.5 * (np.floor(vv * 6.0) % 2)) % 1.0) - 0.5
    dv_p = ((vv * 6.0) % 1.0) - 0.5
    cs = over(cs, WHITE, soft(np.hypot(du_p, dv_p) - 0.15, 0.03) * (vv > 0.20) * (vv < 0.88) * 0.95)
    cs = over(cs, WHITE, soft(np.abs(vv - 0.13) - 0.022, 0.005))
    cs = over(cs, ROSE, soft(np.abs(vv - 0.18) - 0.008, 0.004))
    img[y0:y1, x0:x1] = cs.reshape(Hs, Ws, 3)

    x0, x1, y0, y1, un, vn = region_grid((0.02, 0.32, 0.24, 0.40))
    Hb, Wb = un.shape
    cb = mix(WHITE, '#f2dde5', (0.32 * (1.0 - vn.ravel()) + 0.05 * np.sin(un.ravel() * 140.0) * np.sin(vn.ravel() * 80.0)))
    img[y0:y1, x0:x1] = cb.reshape(Hb, Wb, 3)

    x0, x1, y0, y1, un, vn = region_grid((0.26, 0.31, 0.46, 0.40))
    Hi, Wi = un.shape
    uu, vv = un.ravel() - 0.5, vn.ravel() - 0.52
    ci = np.tile(hexrgb(PINK), (len(uu), 1))
    ci = over(ci, WHITE, soft(np.abs(np.maximum(np.abs(uu) - 0.41, vv - 0.38)) - 0.014, 0.006) * 0.92)
    ht = np.minimum(np.hypot(np.abs(uu) - 0.085, vv - 0.05) - 0.105, (np.abs(uu) + np.abs(vv + 0.02)) - 0.165)
    ci = over(ci, WHITE, soft(ht, 0.012))
    img[y0:y1, x0:x1] = ci.reshape(Hi, Wi, 3)

    x0, x1, y0, y1, un, vn = region_grid((0.48, 0.02, 0.72, 0.24))
    Hk, Wk = un.shape
    ck = mix(SKIN_BASE, '#e89d8b', ss(0.18 - vn.ravel(), -0.05, 0.18) * 0.22)
    img[y0:y1, x0:x1] = ck.reshape(Hk, Wk, 3)

    x0, x1, y0, y1, un, vn = region_grid((0.48, 0.26, 0.72, 0.40))
    Ho, Wo = un.shape
    co = np.tile(hexrgb('#fffdf8'), (Ho * Wo, 1))
    co = over(co, '#f799b4', soft(np.abs(vn.ravel() - 0.72) - 0.045, 0.012))
    img[y0:y1, x0:x1] = co.reshape(Ho, Wo, 3)

    x0, x1, y0, y1, un, vn = region_grid((0.74, 0.26, 0.98, 0.40))
    Hr, Wr = un.shape
    cr = mix(ROSE, '#ff9dba', ss(vn.ravel(), 0.15, 0.95) * 0.52)
    img[y0:y1, x0:x1] = cr.reshape(Hr, Wr, 3)

    x0, x1, y0, y1, un, vn = region_grid((0.74, 0.02, 0.98, 0.24))
    Hm, Wm = un.shape
    cm = mix('#e8648c', '#ff9dba', ss(vn.ravel(), 0.25, 0.95) * 0.55)
    cm = over(cm, '#fff6ea', soft(vn.ravel() - 0.22, 0.02))
    img[y0:y1, x0:x1] = cm.reshape(Hm, Wm, 3)

    im_u8 = (np.clip(img[::-1], 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8)
    return Image.fromarray(im_u8, 'RGB')

# ═══════════════════════════════════════════════════════════════════════════════
# 6. ASSEMBLE, RIG 9 KIT BONES, EXPORT WEBGPU-SAFE GLB & RENDER CYCLES CLOSE-UPS
# ═══════════════════════════════════════════════════════════════════════════════
def build_com_v2():
    t0 = time.time()
    reset()

    objs = []
    objs.append(build_sculpted_head())
    objs.extend(build_3d_eyes())
    objs.extend(build_3d_mouth_interior())
    objs.extend(build_sculpted_ears())
    objs.extend(build_ribbon_hair())
    objs.extend(build_body_and_dress())

    body = join(objs, 'com-antigravity')
    activate(body)
    body.data.validate()
    body.data.update()
    shade_smooth(body)

    img = paint_portrait_atlas(2048)
    out_glb = os.path.join(OUT, 'com-antigravity.glb')
    tmp_png = out_glb[:-4] + '.png'
    img.save(tmp_png)

    mat = bpy.data.materials.new('com-antigravity-portrait')
    nt = mat.node_tree
    bs = nt.nodes.get('Principled BSDF')
    bs.inputs['Roughness'].default_value = 0.74
    tn = nt.nodes.new('ShaderNodeTexImage')
    tn.image = bpy.data.images.load(tmp_png)
    nt.links.new(tn.outputs['Color'], bs.inputs['Base Color'])
    body.data.materials.clear()
    body.data.materials.append(mat)

    ez_eye = float(eyeball_front_z(np.array([CX_EYE]), np.array([EY]), 1)[0])
    mz_lip = head_surface_point(0.0, MY)
    J = {
        'root':  (None,    (0.0,   0.000, 0.0)),
        'spine': ('root',  (0.0,   0.150, 0.0)),
        'head':  ('spine', (0.0,   0.272, 0.0)),
        'armA':  ('spine', (0.045, 0.252, 0.0)),
        'armB':  ('spine', (-0.045, 0.252, 0.0)),
        'legA':  ('root',  (0.022, 0.150, 0.0)),
        'legB':  ('root',  (-0.022, 0.150, 0.0)),
        'mouth': ('head',  (0.0,   MY,    mz_lip)),
        'eyes':  ('head',  (0.0,   EY - 0.0004, ez_eye)),
    }
    ad = bpy.data.armatures.new('com-antigravity_rig')
    arm = link(bpy.data.objects.new('com-antigravity_rig', ad))
    activate(arm)
    bpy.ops.object.mode_set(mode='EDIT')
    eb = {}
    for j in BONES:
        par, pos = J[j]
        b = ad.edit_bones.new(j)
        b.head = B(pos)
        b.tail = B((pos[0], pos[1] + 0.03, pos[2]))
        b.roll = 0
        if par:
            b.parent = eb[par]
        eb[j] = b
    bpy.ops.object.mode_set(mode='OBJECT')
    body.parent = arm
    mod = body.modifiers.new('Armature', 'ARMATURE')
    mod.object = arm

    for o in bpy.context.view_layer.objects:
        o.select_set(o in (arm, body))
    raw = out_glb[:-4] + '.raw.glb'
    bpy.ops.export_scene.gltf(
        filepath=raw, export_format='GLB', use_selection=True, export_yup=True,
        export_vertex_color='NONE', export_materials='EXPORT', export_image_format='AUTO',
        export_skins=True, export_animations=False, export_normals=True, export_texcoords=True
    )
    kb = squeeze(raw, out_glb, img, q=86)
    os.remove(raw)

    P = K(V(body))
    print('COM_AGY_V2', 'tris', tris(body), 'KB', kb, 'min', P.min(0).round(3).tolist(),
          'max', P.max(0).round(3).tolist(), 'eye_z', round(ez_eye, 4), 'mouth_z', round(mz_lip, 4),
          f'{time.time() - t0:.1f}s', flush=True)

    # Warm, luminous portrait studio lighting (AgX tone-mapping, warm cream daylight!)
    if os.environ.get('SHOTS'):
        sc = bpy.context.scene
        sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 24; sc.cycles.use_denoising = True
        sc.render.resolution_x = sc.render.resolution_y = 640; sc.render.film_transparent = False
        sc.view_settings.view_transform = 'AgX'
        if not sc.world:
            sc.world = bpy.data.worlds.new('w')
        sc.world.node_tree.nodes['Background'].inputs[0].default_value = (0.94, 0.92, 0.90, 1)
        cd = bpy.data.cameras.new('cu'); cd.lens = 92; cd.clip_start = 0.001
        cam = link(bpy.data.objects.new('cu', cd))
        ld = bpy.data.lights.new('key', 'SUN'); ld.energy = 1.95; ld.angle = 0.45; ld.color = (1.0, 0.97, 0.93)
        key = link(bpy.data.objects.new('key', ld)); key.rotation_euler = (math.radians(46), math.radians(-16), math.radians(-26))
        lf = bpy.data.lights.new('fill', 'AREA'); lf.energy = 1.10; lf.size = 0.72; lf.color = (1.0, 0.98, 0.96)
        fill = link(bpy.data.objects.new('fill', lf)); fill.location = Vector((0.38, -0.45, 0.36))
        ctr = Vector(B((0.0, Y_T(0.49), 0.005)))
        fill.rotation_euler = (ctr - fill.location).to_track_quat('-Z', 'Y').to_euler()
        for nm, az, d in (('cu0', 0, 0.45), ('cu25', -25, 0.45), ('cu45', -45, 0.45), ('cu90', -90, 0.47)):
            ar = math.radians(az)
            pos = ctr + Vector((math.sin(ar) * d, -math.cos(ar) * d, 0.008))
            cam.location = pos
            cam.rotation_euler = (ctr - pos).to_track_quat('-Z', 'Y').to_euler()
            sc.camera = cam
            sc.render.filepath = os.path.join(OUT, f'com_agy_{nm}.png')
            bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(cam); bpy.data.objects.remove(key); bpy.data.objects.remove(fill)

    if os.path.exists(tmp_png):
        os.remove(tmp_png)
    return arm

if __name__ == '__main__':
    build_com_v2()
