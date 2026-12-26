import sys; sys.path.insert(0, '/home/user/book/tools/blender')
from claylib import *
P = Props('/home/user/book/ch34/src/_raw/props')
GO = lambda a='#8a5a40', b='#d8a06c': (lambda P_, n: mix(a, b, ss(n[:, 1]+n[:, 2]*.5+nz3(P_*np.array([2, .6, 2]), 14)*.5, -.6, .8)))
@P('chau', elev=30)   # chum sành men xanh thấp, miệng rộng .40, nước là nút riêng
def f():
    b = [(lathe(curve([(0, 0), (.24, 0), (.33, .07), (.385, .20), (.40, .31), (.425, .335), (.40, .350), (.365, .325), (.345, .20), (.28, .08), (0, .05)], 3), (0, 0, 0)), lambda P_, n: mix(mix('#2f7894', '#5ab4c4', ss(n[:, 1]+n[:, 2]*.5, -.6, .8)), '#fff0d4', (np.abs(P_[:, 1]-.205) < .022)*(np.hypot(P_[:, 0], P_[:, 2]) > .36)*1.0))]
    n = grid('nuoc', lambda U, V_: np.stack([.372*V_*np.cos(-U*2*math.pi), .270+0*U, .372*V_*np.sin(-U*2*math.pi)], 1), np.linspace(0, 1, 33), np.linspace(.02, 1, 6), lambda P_, n_: mix('#5cc0e8', '#c4f0ff', ss(np.sin(np.hypot(P_[:, 0], P_[:, 2])*62), .55, .98)*.8), flip=False)
    return [sculpt('chau', b, .0125, tris_max=1500), n]
@P('xo', elev=24)   # xô nhỏ bảy tám lít đầy nước
def f():
    b = [(lathe([(0, 0), (.10, 0), (.14, .22), (.150, .225), (.150, .240), (.132, .240), (.125, .20), (.09, .02), (0, .02)], (0, 0, 0)), lambda P_, n: mix(mix('#e0503c', '#ff8a6c', ss(n[:, 1]+n[:, 2], -.5, 1)), '#fff0d4', (np.abs(P_[:, 1]-.13) < .016)*1.0)), (cyl((0, .18, 0), (0, .212, 0), .130), '#6cc8ec'), (tube([(-.145, .225, 0), (-.13, .33, 0), (0, .385, 0), (.13, .33, 0), (.145, .225, 0)], .0075), '#d8dce4')]
    return sculpt('xo', b, .0062, tris_max=1500)
@P('goc', elev=20)   # gốc cây thấp làm bệ cho hạt đậu: mặt trên đúng y = .36
def f():
    return sculpt('goc', [([cyl((0, 0, 0), (0, .35, 0), .19, .165), ell((.12, .02, .08), .09, .05, .07), ell((-.13, .02, .06), .08, .05, .07)], GO('#6e4a44', '#b4805c')), (cyl((0, .335, 0), (0, .36, 0), .158), lambda P_, n: mix('#f4d8a4', '#d8a468', ss(np.sin(np.hypot(P_[:, 0]-.02, P_[:, 2])*150), .1, .9)))], .0085, tris_max=1100)
@P('dau', elev=24)   # hạt đậu đỏ, gốc ở giữa hạt
def f(): return sculpt('dau', [(tube(curve([(-.045, -.008, 0), (0, .012, 0), (.045, -.008, 0)], 4), .038), lambda P_, n: mix('#b8303c', '#ff7a6c', ss(n[:, 1]+n[:, 2]*.6, -.3, 1.2))), (ell((0, -.018, .034), .015, .010, .008), '#ffe8d0')], .0042, tris_max=700)
@P('gia2', elev=16, azim=-40)   # giá hai chạc đỡ cành cây (cành dọc trục z, tim cành ở y = 0)
def f():
    s = []
    for q in (-1, 1): z = q*.27; s += [([cap((0, -.78, z), (0, -.16, z), .040, .034), cap((0, -.17, z), (-.100, -.060, z), .030, .024), cap((0, -.17, z), (.100, -.060, z), .030, .024), box((0, -.765, z), .15, .022, .055, .010)], GO('#7c5648', '#c89468'))]
    return sculpt('gia2', s, .0105, tris_max=1300)
@P('canh', elev=16, azim=-40)   # cành to: thân dọc z bán kính .078, lá vàng đỏ ở hai đầu
def f():
    la = lambda c, r, k: ell(c, .070, .012, .036, r); g = lambda a, b: (lambda P_, n: mix(a, b, ss(n[:, 1]+n[:, 2]*.4, -.4, .9)))
    s = [([cap((0, 0, -.40), (0, 0, .40), .074, .078)], lambda P_, n: mix(mix('#6e4a44', '#b88464', ss(n[:, 1]+n[:, 0]*.4+nz3(P_*np.array([3, 3, .8]), 9)*.6, -.6, .8)), '#f4d8a4', (np.abs(P_[:, 2]) > .455)*1.0)), ([cap((0, .04, .30), (.05, .20, .40), .024, .012), cap((0, .04, -.32), (-.06, .19, -.42), .024, .012)], '#8a5c48')]
    s += [([la((.05+.05*math.cos(a), .21+.05*math.sin(a*1.7), .40+.05*math.sin(a)), (a*40, -a*57, 24), k) for k, a in enumerate((0, 1.3, 2.6, 3.9, 5.2))], g('#d8542c', '#ffb84c')), ([la((-.06+.05*math.cos(a), .20+.05*math.sin(a*1.7), -.42+.05*math.sin(a)), (a*40, -a*57, 24), k) for k, a in enumerate((0, 1.3, 2.6, 3.9, 5.2))], g('#e88a2c', '#ffe07c'))]
    return sculpt('canh', s, .0100, tris_max=1900)
@P('bi')   # nút ẩn cho thanh kéo
def f(): return sculpt('k', [(ball((0, 0, 0), .02), '#888888')], .006, tris_max=60)
P.run()
