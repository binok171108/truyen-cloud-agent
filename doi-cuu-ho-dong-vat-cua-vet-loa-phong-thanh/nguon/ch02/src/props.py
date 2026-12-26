import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch02/src/_raw/props')
MAU = ['#e8503c', '#ff9a3c', '#ffd23c', '#48b45c', '#3c8fd0', '#a878d0']
@P('hopmau', elev=40, azim=-20)   # hộp màu vẽ: sáu ô còn đầy, nắp mở quanh bản lề phía sau
def f():
    than = sculpt('than', [(box((0, .028, 0), .150, .028, .092, .012), wood('#e0a868', '#b87848', 60)), (box((0, .052, .0), .136, .008, .078, .006), '#fff4e0')] + [(ell((-.088+.088*(k % 3), .062, -.036+.072*(k//3)), .034, .011, .027), c) for k, c in enumerate(MAU)], .0046, tris_max=1900, pivot=(0, 0, 0))
    nap = sculpt('nap', [(box((0, .078, 0), .152, .012, .094, .010), wood('#e8b478', '#c08850', 60)), (ell((0, .091, .0), .052, .008, .034), '#3c80a6'), (ball((0, .092, .090), .012), '#ffd45a')], .0046, tris_max=700, pivot=(0, .072, -.090))
    return [than, nap]
@P('may', elev=6, azim=0)   # đám mây che nắng
def f():
    return sculpt('may', [([ell((0, .05, 0), .20, .055, .075), ell((-.09, .095, 0), .085, .070, .066), ell((.03, .125, 0), .100, .088, .072), ell((.125, .085, 0), .075, .058, .060)], lambda P_, n: mix('#a8bcd8', '#ffffff', ss(n[:, 1]+n[:, 2]*.35, -.5, .75)))], .0075, tris_max=1300)
@P('nang', elev=4, azim=0)   # vạt nắng xiên: phần trong suốt
def f():
    return sculpt('glassnang', [(extr([(.0, .0), (-.34, .0), (-.02, .46), (.10, .46)], .012), lambda P_, n: mix('#ffd860', '#fffbe0', ss(P_[:, 1], .0, .42)))], .0085, tris_max=300)
@P('quay', elev=14, azim=30)   # máy quay phim nhỏ trên chân ba càng, ống kính hướng -z (về phía cành cây)
def f():
    g = '#3c80a6'
    may = sculpt('mayquay', [(box((0, .62, 0), .060, .050, .095, .016), g), (box((.063, .62, .02), .006, .034, .046, .004), '#a8dcf0'), (cyl((0, .62, -.09), (0, .62, -.165), .036, .044), '#fff4de'), (cyl((0, .62, -.160), (0, .62, -.170), .036), '#2c3450'), ([cyl((s, .715, q), (s+.022, .715, q), .044) for s in (-.011,) for q in (-.045, .050)], '#ffc83c'), (ball((.055, .655, .085), .010), '#e8503c')], .0062, tris_max=1900, pivot=(0, .56, 0))
    chan = sculpt('chan', [([cap((0, .56, 0), (.17*math.cos(a), .0, .17*math.sin(a)), .013, .010) for a in (.5, 2.6, 4.71)] + [cyl((0, .54, 0), (0, .575, 0), .030)], wood('#c08a58', '#8e6248', 40, 1))], .0062, tris_max=700, pivot=(0, 0, 0))
    return [chan, may]
def ten(a, b, w):   # mũi tên phẳng trong mặt xy
    a, b = np.array(a, float), np.array(b, float); d = (b-a)/np.linalg.norm(b-a); e = b-d*w*3.4; m = np.array([-d[1], d[0], 0]); return [cap(tuple(a), tuple(e), w*.55, w*.70)], [cap(tuple(e+m*w*1.55*(1-t)+d*w*3.2*t), tuple(e-m*w*1.55*(1-t)+d*w*3.2*t), w*.55) for t in np.linspace(0, .92, 7)]
@P('tia', elev=4, azim=0)   # tia nắng trắng đi vào, một màu bật ra (vẽ cùng không gian với mảnh da)
def f():
    a, b, k = (-.080, .322, .022), (-.012, .210, .022), .0085; t, h = ten(a, b, k); d = np.array(b)-np.array(a); d /= np.linalg.norm(d); m = np.array([-d[1], d[0], 0])
    vao = sculpt('vao', [(t+h, lambda P_, n: mix('#fffdf0', '#ffffff', ss(n[:, 1], -.2, 1)))] + [([cap(tuple(np.array(a)+m*(q-2)*.0048+np.array([0, 0, .0056])), tuple(np.array(a)+d*.045+m*(q-2)*.0048+np.array([0, 0, .0072])), .0027)], c) for q, c in enumerate(('#ff7a6c', '#ffb44c', '#ffe45c', '#7cd07c', '#6cb4f0'))], .0022, tris_max=1500, pivot=a)
    c, e = (.012, .210, .022), (.080, .322, .022); t, h = ten(c, e, k*1.15)
    xanh = sculpt('xanh', [(t+h, lambda P_, n: mix('#1898c8', '#62dcf0', ss(n[:, 1]*.5+n[:, 2]*.6, -.1, 1)))], .0028, tris_max=600, pivot=c)
    vang = sculpt('vang', [(t+h, lambda P_, n: mix('#ffa81c', '#ffe25a', ss(n[:, 1]*.5+n[:, 2]*.6, -.1, 1)))], .0028, tris_max=600, pivot=c)
    return [vao, xanh, vang]
@P('dasam', elev=6, azim=-12)   # lớp da sẫm phủ trùm lên dải da (cùng không gian với mảnh da)
def f():
    return sculpt('dasam', [([box((0, .2502, -.006), .1400, .0140, .0268, .009)] + [ell((x, .2632, z), .0114, .0066, .0106) for x in np.linspace(-.124, .124, 13) for z in (-.018, -.002, .012)], lambda P_, n: mix(mix('#34343c', '#5c6056', ss(nz3(P_, 30, 4, 2), -.2, .6)), '#8c907c', ss(n[:, 1]+n[:, 2]*.3, .7, 1.3)*.5))], .0034, tris_max=1100)
P.run()
