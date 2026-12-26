import sys; sys.path.insert(0, '/home/user/book/tools/blender')
import people2
from people2 import *
def bac(name, **kw):   # bác nuôi ong: nón lá cọ rủ mạng lưới trắng sau gáy, hai bên vén gọn cho thấy mặt
    n0 = len(name); G = people2.Figure
    class Luoi(G):
        def build(self, *a, **k):
            hy, f = .425, .92
            P_ = [cap((math.sin(t)*.150*f, hy+.056*f, -.004+math.cos(t)*.146*f), (math.sin(t)*.128*f, hy-.120*f, -.010+math.cos(t)*.122*f), .013, .017) for t in np.radians(np.linspace(78, 282, 17))]
            self.part('head', P_, lambda P, n: mix(mix('#cfe0ea', '#ffffff', ss(n[:, 0]*.4+n[:, 2]*-.3+n[:, 1]*.4, -.6, .7)), '#a8c0d0', ss(np.sin(P[:, 1]*620)*np.sin(np.arctan2(P[:, 0], P[:, 2])*70), .25, .8)*.45)); self.part('head', [ring((0, hy+.052*f, -.004*f), .158*f, .010*f)], '#f4f8fa', tris=400); return super().build(*a, **k)
    people2.Figure = Luoi
    try: return human(name, **kw)
    finally: people2.Figure = G
people_run('/home/user/book/ch04/src/_raw/cast', dict(
    phanhoa=(bac, dict(age='adult', skin='#e0a880', hair='short', hair_col='#5a4a50', beard='moustache', hat='straw', hat_col='#3c80a6', top='coat', top_col='#fffaf0', top_col2='#ffc84a', bottom='pants', bottom_col='#8a9cb0', glove_col='#e8c890', extras=('scarf',)))))
