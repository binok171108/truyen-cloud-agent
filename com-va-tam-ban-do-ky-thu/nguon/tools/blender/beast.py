"""Painted, jointed animals and other star models (one 1024 texture, your own joints).   from beast import *   in chNN/src/animals.py
    A = Beasts('/home/user/book/ch01')
    @A('chimruoi', dict(root=(None,(0,0,0)), than=('root',(0,.16,0)), dau=('than',(.05,.21,0))), tall=.34, reach=.26, tex=1024)
    def f(F): F.part('body', field([ell(...), cap(...)], k=.02), colour, 'than', tris=1400, voxel=.0021)
    A.run()                       # bpy311 animals.py [-- ten1,ten2]  -> models/props/ten.glb (already packed) + src/_raw/props/_shots/ten.png
Work in a small space (whole animal inside |x|,|z| <= reach, y 0..tall, about .3 long); the chapter gives the real size with `scale`. The animal LOOKS ALONG +x (side view for the camera), feet on y = 0.
Every joint is a node the story can move: ['turn','ten/dau',[rx,ry,rz],ms], ['flap','ten/canhA','y',60,8], ['bob',…]. A joint turns round its own point, kit axes (x forward, y up, z towards the camera).
Parts may overlap: every part keeps its own crisp paint edge. A part that must bend over two joints: weights=blend('than','dau',axis=0,a=.04,b=.07)."""
from figlib import *
def blend(j0, j1, axis=0, a=0.0, b=.03):   # soft skin between two joints along an axis
    return lambda P: (lambda t: {j0: 1 - t, j1: t})(ss(P[:, axis], a, b))
def chain(names, axis, xs):   # soft skin along a row of joints: xs = the coordinate of each joint (rising or falling)
    def f(P):
        v = P[:, axis]; s = 1 if xs[-1] > xs[0] else -1; X_ = [s * x for x in xs]; v = v * s; W = {n: np.zeros(len(P)) for n in names}; i = np.clip(np.searchsorted(X_, v) - 1, 0, len(xs) - 1); j = np.minimum(i + 1, len(xs) - 1); w = np.array(X_)
        t = np.where(j > i, np.clip((v - w[i]) / np.maximum(w[j] - w[i], 1e-6), 0, 1), 0); t = ss(t, .5, 1.0)
        for k, n in enumerate(names): W[n] = np.where(i == k, 1 - t, 0) + np.where((j == k) & (j > i), t, 0)
        return W
    return f
def eye3(F, c, r, bone, iris='#6a3c20', side=1, ring=None, look=(.35, .15), white=None, tris=260, lid=None, squash=1.0):
    """a round shiny animal eye on the side of the head (side = 1 towards the camera, -1 far side); look = where pupil and glint sit, in radii"""
    c = np.array(c, float); u = lambda P: ((P[:, 0] - c[0]) / r, (P[:, 1] - c[1]) / (r * squash))
    if ring: F.part('mi', field([ell(tuple(c - np.array([0, 0, side * r * .22])), r * 1.26, r * 1.24 * squash, r * .80)]), ring, bone, tris=int(tris * .7), voxel=r / 7, cull=False, occl=False)
    def col(P, n):
        x, y = u(P); fr = (P[:, 2] - c[2]) * side > -r * .3; k = np.tile(hexrgb('#241820'), (len(P), 1))
        if white: k = np.tile(hexrgb(white), (len(P), 1))
        dx, dy = x - look[0] * .45, y - look[1] * .3; d = np.hypot(dx, dy); q = .92 if not white else .62
        k = over(k, iris, ss(-d, -q, -q + .10) * fr); k = over(k, mix(iris, '#ffd890', np.array([.6]))[0], ss(-dy, .05, .7) * ss(-d, -q, -q + .14) * .8 * fr); k = over(k, '#140e16', ss(-d, -q * .62, -q * .62 + .08) * fr)
        k = over(k, '#ffffff', ss(-np.hypot(x - .30, (y - .42) * 1.1), -.30, -.22) * fr); return over(k, '#ffffff', ss(-np.hypot(x + .34, y + .38), -.14, -.08) * fr * .9)
    F.part('mat', field([ell(tuple(c), r, r * squash, r * .86)]), col, bone, tris=tris, voxel=r / 8, density=2.2, cull=False, occl=False)
    if lid: F.part('mimat', field([ell(tuple(c + np.array([0, r * .10, 0])), r * 1.10, r * 1.08 * squash, r * .98)], clip=lambda P: -(P[:, 1] - c[1] - r * .34 * squash)), lid, bone, tris=int(tris * .5), voxel=r / 7, cull=False, occl=False)
def plume(P, a, b, scale=62, seed=2, dirv=(-1, -.4, 0), amt=.30, hi=.14):   # rows of rounded feather tips (or scales) that lie along `dirv`
    d = np.array(dirv, float); d /= np.linalg.norm(d); up = np.cross(d, [0, 0, 1.]); up = up / max(1e-6, np.linalg.norm(up)); s = P @ d * scale; ang = np.arctan2(P[:, 2], P @ up) if 0 else P[:, 2] * scale * .9 + (P @ up) * scale * .55; row = np.floor(s); du = (ang + .5 * (row % 2)) % 1 - .5; dv = s % 1
    e = dv - (1 - 3.0 * du * du) * .92; c = mix(a, b, ss(-e, -.16, .10) * 0 + ss(e, -.16, .10) * amt); return mix(c, '#ffffff', ss(-dv, -.42, -.02) * ss(-np.abs(du), -.30, -.05) * hi)
def fur(a, b, scale=150, seed=2, dirv=(1, .35, 1), amt=.45):   # short coat: two tones broken up along the lie of the hair
    q = np.array(dirv, float); return lambda P, n: mix(a, b, ss(nz3(P * q, scale, seed, 2), .1, 1.0) * amt)
def shade(c, n, low='#4a3c5c', k=.25): return mix(c, low, ss(-n[:, 1], -.1, 1) * k)   # softly darker below
class Beasts:
    def __init__(self, ch): self.ch = ch; self.jobs = []; a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; self.only = a[0].split(',') if a else None; os.makedirs(ch + '/models/props', exist_ok=True); os.makedirs(ch + '/src/_raw/props/_shots', exist_ok=True)
    def __call__(self, name, J, tall=.4, reach=.26, tex=1024, elev=10, azim=-24, q=86):
        def deco(fn): self.jobs.append((name, J, tall, reach, tex, elev, azim, q, fn)); return fn
        return deco
    def run(self):
        for name, J, tall, reach, tex, elev, azim, q, fn in self.jobs:
            if self.only and name not in self.only: continue
            reset(); F = Fig(name, J, tex); F.bones = list(J); F.tall, F.reach = tall, reach; fn(F); out = f'{self.ch}/models/props/{name}.glb'; arm = F.build(out, q); png = out[:-4] + '.png'
            snapshot(f'{self.ch}/src/_raw/props/_shots/{name}.png', [arm], size=520, elev=elev, azim=azim); os.path.exists(png) and os.remove(png); body = [c for c in arm.children_recursive if c.type == 'MESH'][0]; P = K(V(body)); print('BEAST', name, 'joints', list(J), 'size', (P.max(0) - P.min(0)).round(3).tolist(), 'min', P.min(0).round(3).tolist(), 'max', P.max(0).round(3).tolist(), flush=True)
