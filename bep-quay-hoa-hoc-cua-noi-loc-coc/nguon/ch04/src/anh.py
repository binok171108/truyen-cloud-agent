# ảnh hai chai không vỏ nhựa, chỉ để in lên tấm kính (không vào game)
import sys, shutil, os; import props as M
from claylib import *
P = Props('/home/user/book/ch04/src/_raw/anh')
def bo(names, base):
    def f():
        fn = [j for j in M.P.jobs if j[0] == base][0][1]; o = fn(); o = o if isinstance(o, list) else [o]; k = [q for q in o if q.name.split('.')[0] in names]; [bpy.data.objects.remove(q, do_unlink=True) for q in o if q not in k]; bpy.context.view_layer.objects.active = k[0]; return k
    return f
P('anhtach', elev=6)(bo(('dau', 'giam', 'nap'), 'chai1')); P('anhtron', elev=6)(bo(('tron', 'nap'), 'chai2'))
@P('anhgiot', elev=4, azim=0)
def f():
    o = [M.orb('g', (0, 0, 0), .15, lambda P_, n: mix('#e08c10', '#ffe478', ss(n[:, 1]*.7+n[:, 2]*.35-n[:, 0]*.25, -.45, .95)), 24, 16)]; o += sum([M.bn('c', (math.cos(a)*.14, math.sin(a)*.14, .02), math.degrees(a), .5) for a in np.arange(8)*math.pi/4+.2], []); return o
P.run(); [shutil.copy(f'_raw/anh/_shots/{q}.png', f'_raw/props/_shots/{q}.png') for q in ('anhtach', 'anhtron', 'anhgiot')]
