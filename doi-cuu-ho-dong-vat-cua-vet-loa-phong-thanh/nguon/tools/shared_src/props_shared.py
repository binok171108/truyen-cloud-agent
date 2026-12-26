"""Shared props of the book: kinh (Bảng Tin: the news board, node `page` carries the runtime picture), gia (its easel), khan (blackboard sponge), nhom (Ống Nhòm Soi Kỹ on its tripod: nodes chan, ong), thiep (postcard from "Thính Giả Số Một").  UV=1 bpy311 props_shared.py, then quantize.run(…, keep_uv=True) for kinh"""
import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/tools/shared_src/_raw')
def page():
    me = bpy.data.meshes.new('page'); X = [(x, y) for y in (-.151, .151) for x in (-.228, .228)]
    me.from_pydata([B((x, y, .016)) for x, y in X], [], [(0, 1, 3, 2)]); uv = me.uv_layers.new(name='UVMap'); me.update()
    for lp in me.loops: x, y = X[lp.vertex_index]; uv.data[lp.index].uv = ((28 + (x + .228) / .456 * 583) / 640, 1 - (20 + (.151 - y) / .302 * 387) / 440)
    ob = link(bpy.data.objects.new('page', me)); paint(ob, np.ones((4, 3)), ao=0, jitter=0); vmat(ob, 'page'); return ob
def leaf(c, a, L=.036, w=.015): return ell(c, L, w, .006, (0, 0, a))
@P('kinh')
def f():
    w = wood('#e0a45c', '#a86a3c', 46); fr = [box((0, s * .168, .004), .262, .0175, .020, .012) for s in (-1, 1)] + [box((s * .245, 0, .004), .0175, .185, .020, .012) for s in (-1, 1)]
    horn = lathe([(.012, 0), (.014, .028), (.040, .066), (.034, .066), (.010, .030)], (.118, .206, .012), (0, 0, -68), n=22)
    return [sculpt('khung', [(fr, w), ([ball((a * .243, b * .166, .024), .0098) for a in (-1, 1) for b in (-1, 1)], '#ffd45a'), ([leaf((-.222 + .034 * k, .190 + .006 * (k % 2), .012), 35 - 60 * (k % 2)) for k in range(5)], '#4fa862')], .0056, tris_max=1700),
            sculpt('loa', [(horn, lambda P_, n: mix('#f2553e', '#ff9a6a', ss(n[:, 1], -.2, .9)))], .0036, tris_max=520), sculpt('lung', [(box((0, 0, .001), .236, .160, .006, .004), '#2f5a50')], .006, tris_max=160), page()]
@P('gia')
def f():
    w = wood('#d8a468', '#a8704a')
    return sculpt('gia', [([cap((s * .20, .012, .10), (s * .10, .98, -.05), .017) for s in (-1, 1)] + [cap((0, .012, -.24), (0, .92, -.06), .015)], w), ([box((0, .425, .055), .29, .016, .040, .012), box((0, .447, .090), .29, .014, .008, .006), box((0, .86, -.028), .13, .014, .012, .008)], w), ([ball((s * .10, .985, -.05), .021) for s in (-1, 1)], '#e8503c'), ([ball((s * .20, .014, .10), .022) for s in (-1, 1)], '#3c80a6'), ([cap((-.22, .462, .070), (-.165, .462, .074), .0085)], '#ffffff'), ([cap((-.14, .462, .068), (-.095, .462, .076), .0085)], '#ffd45a'), ([cap((-.07, .462, .074), (-.03, .462, .068), .0085)], '#ff8a7a')], .0066, tris_max=1700)
@P('khan')
def f(): return sculpt('khan', [(box((0, .010, 0), .058, .012, .030, .008), wood('#e0a45c', '#a86a3c', 60)), (box((0, -.008, 0), .056, .013, .029, .008), stripes('#3c80a6', '#8cc8e0', 260, 0)), (box((0, .024, 0), .030, .006, .012, .005), '#c8803c')], .0034, tris_max=900)
@P('nhom')
def f():
    wd = wood('#d89a58', '#94602f', 34, 2); br = metal('#e8b048', '#fff0b4', '#a8703a'); H = 1.02; ax = lambda s, z: (s * .092, H + .005, z)
    legs = [cap((0, H - .16, 0), (math.sin(a) * .34, .02, math.cos(a) * .30), .026, .020) for a in (math.radians(q) for q in (40, 160, 280))]
    chan = sculpt('chan', [(legs, wd), ([ball((math.sin(math.radians(q)) * .34, .022, math.cos(math.radians(q)) * .30), .030) for q in (40, 160, 280)], '#3c80a6'), (cyl((0, H - .20, 0), (0, H - .10, 0), .052, .044), br)], .011, tris_max=1100)
    ong = sculpt('ong', [([cap(ax(s, -.02), ax(s, .16), .066, .078) for s in (-1, 1)], wd), ([cap(ax(s, -.16), ax(s, -.04), .044, .056) for s in (-1, 1)], '#e8503c'), ([ring(ax(s, .225), .078, .013, 'z', 26) for s in (-1, 1)] + [ring(ax(s, -.05), .064, .011, 'z', 22) for s in (-1, 1)] + [ring(ax(s, -.205), .043, .009, 'z', 18) for s in (-1, 1)], br), (box((0, H + .01, .05), .060, .026, .050, .014), '#3c80a6'), (cyl((0, H + .03, .05), (0, H + .085, .05), .030), br), (cap((0, H - .10, .02), (0, H - .02, .03), .030), br)], .0085, tris_max=2300)
    kinh = [sculpt('mat' + 'ab'[i], [(ell(ax(s, .238), .072, .072, .013), lambda P_, n, s=s: mix('#3c88b8', '#e4f8ff', ss((P_[:, 1] - H) - (P_[:, 0] - s * .092) * .7, -.03, .05)))], .006, tris_max=200) for i, s in enumerate((-1, 1))]
    return [chan, fuse('ong', [ong] + kinh, (0, H - .09, 0))]
@P('thiep', elev=30)
def f():
    def col(P_, n):
        x, y = P_[:, 0] / .11, P_[:, 1] / .075; c = np.tile(hexrgb('#fff6e0'), (len(P_), 1)); b = np.maximum(np.abs(x), np.abs(y) * .97); m = b > .87; c[m] = np.where(((np.floor((x - y * .68) * 7) % 2) > 0)[m][:, None], hexrgb('#e8604c'), hexrgb('#4a94c0')); st = (np.abs(x - .56) < .24) & (np.abs(y - .40) < .34); c[st] = hexrgb('#6fbf8a'); c[np.hypot(x - .56, (y - .40) * .7) < .14] = hexrgb('#ffe08a')
        for k in range(3): c[(np.abs(y + .12 + .24 * k) < .040) & (x > -.74) & (x < .50 - .2 * k)] = hexrgb('#7a8aa8')
        c[(np.abs(x + .42) < .32) & (np.abs(y - .42) < .045)] = hexrgb('#e8604c'); return c
    fr = grid('mat', lambda U, V: np.stack([(U - .5) * .22, (V - .5) * .15, .004 + 0 * U], -1).reshape(-1, 3), np.linspace(0, 1, 45), np.linspace(0, 1, 33), col, wrap=False)
    bk = grid('lung', lambda U, V: np.stack([(.5 - U) * .22, (V - .5) * .15, -.001 + 0 * U], -1).reshape(-1, 3), np.linspace(0, 1, 3), np.linspace(0, 1, 3), solid('#f2dfb8'), wrap=False)
    def vay(P_, n):   # the signature: a round ball of scales
        x, y = (P_[:, 0] - .060) / .034, (P_[:, 1] + .028) / .034; r = np.hypot(x, y); s = y * 4.2 + 9; row = np.floor(s); u = (x * 3.4 + .5 * (row % 2)) % 1 - .5; v = s % 1; e = v - (1 - 3.2 * u * u) * .9; k = np.tile(hexrgb('#c8874c'), (len(x), 1)); k[e > -.02] = hexrgb('#8a5230'); k[e < -.45] = hexrgb('#e8b070'); k[r > .90] = hexrgb('#6a3c28'); return k
    dau = grid('dau', lambda U, V: np.stack([.060 + np.cos(U * 2 * math.pi) * V * .034, -.028 + np.sin(U * 2 * math.pi) * V * .034, .0085 + 0 * U], 1), 52, 22, vay, flip=False)
    return [fuse('thiep', [fr, bk, dau])]
def ca(name, col, col2, fin, L=.15, H=.055, vach=None):   # small reef fish, looks along +x
    @P(name)
    def f():
        def c(P_, n):
            k = mix(col2, col, ss(n[:, 1], -.7, .4)); k = np.where((vach is not None and True) & (np.sin(P_[:, 0] * 95 + .6) > .25)[:, None], hexrgb(vach or col), k) if vach else k
            e = np.hypot(P_[:, 0] - L * .32, P_[:, 1] - H * .22); k = np.where((e < .0125)[:, None], hexrgb('#fffdf4'), k); return np.where((e < .0075)[:, None], hexrgb('#2c2430'), k)
        return sculpt(name, [([ell((0, 0, 0), L * .5, H, L * .16), ell((L * .22, -.002, 0), L * .24, H * .78, L * .15)], c), ([ell((-L * .60, .022, 0), .034, .015, .005, (0, 0, -38)), ell((-L * .60, -.022, 0), .034, .015, .005, (0, 0, 38)), ell((-L * .04, H * .98, 0), L * .24, .017, .005, (0, 0, -8)), ell((-L * .04, -H * .94, 0), L * .16, .013, .005, (0, 0, 8))], fin)], .0042, tris_max=460)
ca('ca1', '#ffd23c', '#f0a02c', '#ffb030', .15, .062)
ca('ca2', '#4aa8ec', '#2c6cc0', '#ffd45a', .17, .040)
ca('ca3', '#fff6e4', '#ffd8c0', '#ff8a4c', .14, .055, '#f0703c')
@P('chim')
def f(): return sculpt('chim', [([ell((0, 0, 0), .075, .030, .028), ball((.075, .018, 0), .026)], '#ffffff'), ([ell((-.005, .022, s * .10), .036, .010, .085, (s * -14, s * 14, 0)) for s in (-1, 1)] + [ell((-.02, .030, s * .20), .024, .007, .060, (s * 10, s * 26, 0)) for s in (-1, 1)], lambda P_, n: mix('#f4f8fc', '#5c6c8c', ss(np.abs(P_[:, 2]), .17, .25))), (cap((.095, .016, 0), (.125, .012, 0), .009, .003), '#ffb03c'), (ell((-.095, 0, 0), .036, .008, .024), '#e4ecf4')], .0055, tris_max=420)
P.run()
