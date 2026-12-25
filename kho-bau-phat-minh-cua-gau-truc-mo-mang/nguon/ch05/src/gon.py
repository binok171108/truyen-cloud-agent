"""Local helper: keeps world.glb small without touching the shared tools.
Blender fills a new UV layer with default per-face UVs, so every untextured / unbaked piece was split at each face corner on export.
Here the unused layers are zeroed first; leaves and small balls also stay fully smooth (no sharp-edge splits)."""
import numpy as np
def _zero(o, name):
    u = o.data.uv_layers.get(name) or o.data.uv_layers.new(name=name, do_init=False); u.data.foreach_set('uv', np.zeros(len(o.data.loops) * 2, np.float32))
def gon(W):
    add, ball, keep, bake = W.add, W.ball, W._keep, W._bake
    def add_(prims, col, prof='prop', *a, **k):
        if prof == 'foliage': k.setdefault('smooth_', False)
        return add(prims, col, prof, *a, **k)
    def ball_(c, r, col, *a, **k): k.setdefault('smooth_', False); return ball(c, r, col, *a, **k)
    def keep_(ob, prof, tex, *a, **k):
        if (tex or 'none') == 'none' and not len(ob.data.uv_layers): _zero(ob, 'UVMap')
        return keep(ob, prof, tex, *a, **k)
    def bake_(W_, EX, *a):
        r = bake(W_, EX, *a)
        for o in EX:
            if o not in W_ and 'UV1' in o.data.uv_layers: _zero(o, 'UV1')
        return r
    W.add, W.ball, W._keep, W._bake = add_, ball_, keep_, bake_; return W
