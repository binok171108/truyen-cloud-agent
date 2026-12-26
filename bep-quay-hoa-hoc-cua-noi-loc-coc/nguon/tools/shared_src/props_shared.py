"""Shared props: kinh (the fogged glass board, node `page` carries the runtime picture), gia (its easel), khan (checked wiping cloth).  bpy311 props_shared.py"""
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/tools/shared_src/_raw')
def page():
    n, m = 2, 2; me = bpy.data.meshes.new('page'); X = [(x, y) for y in (-.151, .151) for x in (-.228, .228)]
    me.from_pydata([B((x, y, .016)) for x, y in X], [], [(0, 1, 3, 2)]); uv = me.uv_layers.new(name='UVMap'); me.update()
    for lp in me.loops: x, y = X[lp.vertex_index]; uv.data[lp.index].uv = ((28 + (x + .228) / .456 * 583) / 640, 1 - (20 + (.151 - y) / .302 * 387) / 440)
    ob = link(bpy.data.objects.new('page', me)); paint(ob, np.ones((4, 3)), ao=0, jitter=0); vmat(ob, 'page'); return ob
@P('kinh')
def f():
    cop = lambda P_, n: mix('#c9663c', mix('#ec9558', '#ffd9a4', ss(n[:, 1] + n[:, 2] * .3, .2, 1.1)), ss(n[:, 1], -.7, .4))
    fr = [box((0, s * .168, .004), .262, .0175, .020, .012) for s in (-1, 1)] + [box((s * .245, 0, .004), .0175, .185, .020, .012) for s in (-1, 1)]
    return [sculpt('khung', [(fr, cop), ([ball((a * .243, b * .166, .024), .0105) for a in (-1, 1) for b in (-1, 1)], '#f7cf6a'), ([cap((-.05, .187, .004), (-.035, .210, .004), .008), cap((-.035, .210, .004), (.035, .210, .004), .008), cap((.035, .210, .004), (.05, .187, .004), .008)], '#f0b64c')], .0058, tris_max=1700),
            sculpt('lung', [(box((0, 0, .001), .236, .160, .006, .004), '#dff1f7')], .006, tris_max=160), page()]
@P('gia')
def f():
    w = wood('#d8a468', '#a8704a')
    return sculpt('gia', [([cap((s * .20, .012, .10), (s * .10, .98, -.05), .017) for s in (-1, 1)] + [cap((0, .012, -.24), (0, .92, -.06), .015)], w), ([box((0, .425, .055), .29, .016, .040, .012), box((0, .447, .090), .29, .014, .008, .006), box((0, .86, -.028), .13, .014, .012, .008)], w), ([ball((s * .10, .985, -.05), .021) for s in (-1, 1)], '#4a94b0'), ([ball((s * .20, .014, .10), .022) for s in (-1, 1)], '#4a94b0')], .0068, tris_max=1500)
@P('khan')
def f():
    ck = lambda P_, n: (lambda u, v: np.where((u * v > 0)[:, None], hexrgb('#3f87ae'), np.where(((u > 0) | (v > 0))[:, None], hexrgb('#9ed0e4'), hexrgb('#fbfdff'))))(np.sin(P_[:, 0] * 170), np.sin(P_[:, 1] * 170))
    return sculpt('khan', [([ell((0, 0, 0), .050, .034, .014), ell((-.026, .012, .004), .030, .026, .014, (0, 0, 28)), ell((.030, -.006, .005), .028, .030, .013, (0, 0, -24)), ell((.006, .020, .008), .026, .018, .012)], ck)], .0032, tris_max=1200)
P.run()
