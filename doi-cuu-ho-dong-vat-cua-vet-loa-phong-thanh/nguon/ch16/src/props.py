import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch16/src/_raw/props')
@P('denlong')   # đèn lồng giấy che bớt một bên, treo trên cán tre: gốc ở tay cầm
def f():
    giay = lambda P_, n: mix('#ffb84c', '#fff0b0', ss(-np.abs(P_[:, 1]+.02), -.05, .02))
    return [sculpt('can', [([cap((-.05, -.05, 0), (.13, .10, 0), .0085, .0070), cap((.13, .10, 0), (.13, .065, 0), .0030)], '#b88a4c'), ([cyl((.13, .052, 0), (.13, .066, 0), .022, .016), cyl((.13, -.100, 0), (.13, -.086, 0), .016, .022)], '#c8503c'), ([cap((.13, -.10, 0), (.13, -.145, 0), .005, .009)], '#ffd45a')], .0040, tris_max=700), sculpt('giay', [([ell((.13, -.017, 0), .052, .068, .052)], giay), ([ring((.13, y, 0), r, .0030, 'y') for y, r in ((.030, .037), (.005, .050), (-.018, .0525), (-.042, .049), (-.066, .035))], '#e8783c')], .0036, tris_max=1100)]
def la(c, r, a, b): return extr([(0, -r*1.5), (r*.62, -r*.55), (r*.70, r*.2), (0, r*1.5), (-r*.70, r*.2), (-r*.62, -r*.55)], r*.16, c, (a, b, 0))
@P('dongla', elev=30)   # đống lá khô: lá dưới nằm yên, lớp trên bay lên khi có tiếng sột soạt
def f():
    r = random.Random(4); cs = ('#f0a03c', '#d8703c', '#ffd05a', '#c88a4c'); mk = lambda n, y0, R, sd: [([la((R*math.cos(a)*q, y0+r.uniform(0, .03), R*.7*math.sin(a)*q), r.uniform(.030, .042), 90+r.uniform(-35, 35), r.uniform(-60, 60))], cs[k % 4]) for k in range(n) for a, q in ((r.uniform(0, 6.28), r.uniform(.2, 1)),)]
    return [sculpt('duoi', [([ell((0, .01, 0), .15, .035, .10)], '#b87440')]+mk(11, .035, .15, 1), .0052, tris_max=1500), sculpt('tren', mk(7, .070, .10, 2), .0052, tris_max=900, pivot=(0, .06, 0))]
@P('giot')   # giọt máu tròn chạy trong mạch
def f(): return sculpt('giot', [(ell((0, 0, 0), .024, .024, .024), lambda P_, n: mix('#ff4a4c', '#ffc8b8', ss(n[:, 1]+n[:, 2], .6, 1.5)))], .0040, tris_max=220)
@P('domdom')   # đốm sáng dẫn mắt nhìn theo (đèn lồng tí hon)
def f(): return sculpt('sang', [(ell((0, 0, 0), .040, .046, .040), lambda P_, n: mix('#ffb03c', '#fff6c0', ss(n[:, 2], -.2, 1))), ([cyl((0, .040, 0), (0, .054, 0), .018, .014), cyl((0, -.054, 0), (0, -.040, 0), .014, .018)], '#e0503c'), (ring((0, .066, 0), .012, .003, 'z'), '#b88a4c')], .0036, tris_max=700)
P.run()
