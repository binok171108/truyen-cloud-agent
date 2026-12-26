import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch07/src/_raw/props')
@P('phao', elev=20)   # hai dây phao của đường băng: trôi lùi khi cá lao tới
def f():
    s = []
    for k in range(17): x = -3.2+k*.5; c = ('#f0604c', '#fffaf0')[k % 2]; s += [([ell((x, .03, z), .085, .062, .062) for z in (0, -2.30)], c)]
    s += [([cap((-3.3, .02, z), (4.9, .02, z), .014, .014) for z in (0, -2.30)], '#ffd45a')]
    return sculpt('day', s, .024, tris_max=3600)
def arrow(x, z, y0, y1, w): h = (y1-y0)*.45; return [cap((x, y0, z), (x, y1-h, z), w*.42, w*.50), lathe([(0, h*1.02), (w*1.25, 0), (0, -.0004)], (x, y1-h, z), n=18)]
@P('gio', elev=16, azim=-30)   # gió nâng dưới vây: bốn mũi tên lên + hai dải gió lướt qua (cùng không gian với cachuon)
def f():
    c = lambda P_, n: mix('#38a0e0', '#d4f6ff', ss(n[:, 1]+n[:, 2]*.6, -.4, 1))
    a = [sculpt('nang', [([q for s in (1, -1) for q in arrow(-.002, s*.080, .034, .106, .015)+arrow(-.040, s*.150, .046, .118, .015)], c)], .0040, tris_max=1500, pivot=(0, .03, 0))]
    out = []
    for k, (z, y) in enumerate(((.105, .134), (.165, .142), (-.105, .134), (-.165, .142))):
        def g(U, V_, z=z, y=y): x = .095-.27*U; yy = y+.020*np.exp(-((x-.02)/.05)**2)-.030*ss(-x, .02, .17); w = .0095*np.sin(np.clip(U, 0.001, .999)*math.pi)**.6; return np.stack([x, yy, z+(V_-.5)*2*w], 1)
        out.append(grid('d%d' % k, g, np.linspace(0, 1, 30), np.linspace(0, 1, 3), lambda P_, n: mix('#58b8ea', '#f0fcff', ss(np.sin(P_[:, 0]*70), -.5, .8)), flip=False)); out.append(grid('e%d' % k, g, np.linspace(0, 1, 30), np.linspace(0, 1, 3), lambda P_, n: mix('#58b8ea', '#f0fcff', ss(np.sin(P_[:, 0]*70), -.5, .8)), flip=True))
    return a+[fuse('dai', out, (.1, .14, 0))]
@P('vetnuoc', elev=50)   # vệt ngoằn ngoèo mà thùy đuôi dưới vẽ trên mặt nước, gốc ở đuôi, kéo dài về phía sau (-x)
def f():
    def g(U, V_, k=1.0, y=0): x = -1.6*U; return np.stack([x, 0*x+y, .10*(.45+.55*U)*np.sin(U*38)+(V_-.5)*(.055+.06*U)*k], 1)
    U = np.linspace(0, 1, 130); V_ = np.linspace(0, 1, 5)
    return [fuse('zic', [grid('v', g, U, V_, lambda P_, n: '#ffffff' if 0 else mix('#ffffff', '#bfeefa', ss(-P_[:, 0], .3, 1.6)), flip=f_) for f_ in (False, True)], (0, 0, 0))]
P.run()
